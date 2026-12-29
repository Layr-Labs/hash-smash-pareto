# Orchard Poseidon `r = 12` (`poseidon-orchard-r12-prefix-v1`): 100% Pure 1D Real-to-Hermitian `2^32 * 3 * 257` Stage C with Exact `74/128` Van der Hoeven TFT, `O_2` Even/Odd Real Split, and 3-Row 1D `(X^M-1, X^M+1, X^M-i)` Stage D Half-GCD

## 1. Headline Claim & Target Specification

We give a randomized algebraic collision-finding algorithm for `poseidon-orchard-r12-prefix-v1` (Orchard `P128Pow5T3` over the Pallas scalar field `F_p`, with `4` initial full rounds `0..3`, `r = 12` partial rounds `4..15`, and `4` final full rounds `60..63`; initial state `[nk, rho, 2^65]`; digest = canonical 32-byte little-endian encoding of state coordinate `0`), evaluated under `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (`C(12) = 216 + 21 * 12 = 468` canonical `F_p` ops per target compression, `2^20` B memory floor, `387`-word register file = `256` field + `131` integer registers counted in footprint).

| Metric | Value | Verification |
| --- | ---: | --- |
| Target profile | `poseidon-orchard-r12-prefix-v1` | `r = 12`, `C(12) = 468`, `D = 5^18 = 3,814,697,265,625`, `m = (D - 1)/2 = 1,907,348,632,812` |
| Total primitive operations `N_max` | `246,401,031,692,387,154` | Exact integer sum of Section 8.1 rows (zero duplicate setup row, Appendix A) |
| **`time_log2`** (`log2(N_max / 468)`) | **`48.90413`** | Raw `48.9034212` (`+0.00071 b` upward margin); exact 80-digit Decimal check verified |
| Total memory footprint `FOOTPRINT` | `245,113,785,679,872` B | `POOL_CAP (245,045,064,105,984) + SLAB_D (68,719,476,736) + CODE_REGS (2,097,152)` |
| **`memory_log2_bytes`** | **`47.80144`** | Raw `47.8004450` (`+0.00100 b` upward margin); exact 80-digit Decimal check verified |
| **`normalizedTimeMemoryLog2`** | **`76.70557`** | `48.90413 + max(0, 47.80144 - 20) = 76.70557` (`-0.02148 b` vs live `76.72705`) |
| `preprocessing_log2` | `20` | Offline literal derivation counted `PREP_UB = 105,595` ops (`<< 252,000`, charged at `1,000,000` inside `ROW_G`), `0` B advice |
| `success_probability` | `0.39199` | Conditional on `H-ONE` (`q >= 0.3930`, outward-rounded below Poisson law `1 - e^{-1/2} - 0.00037 = 0.39309934...`) and `H-NORMAL` (`delta = 0.001`); proved `delta_inv < 2^-140`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, `eps_CZ < 2^-242`, establishing `0.3930 - 0.001 - errors = 0.391999999999999972... > 0.39199 >= 0.39` |

### Key Structural Advances

1. **Zero `Rader-463`, Zero 2D Coset Toeplitz (100% Pure 1D `N_full = 2^32 * 3 * 257`):** Because `2^32 || (P - 1)`, `3 | (P - 1)`, and `257 | (P + 1)`, we have `2 * N_full = 2^33 * 3 * 257 | (P^2 - 1)` with zero `Rader-463` barrier (`463 - 1 = 2 * 3 * 7 * 11` lacks `7` and `11` in `P^2 - 1`). All `31` Graeffe steps run on full untruncated `O_1: X^{N_full} - 1` and `O_2: X^{N_full} + 1` inside `2 * 32 * N_full = 211,930,866,253,824` B (`211.93` TB, `33.11` TB below `POOL_CAP = 245.05` TB), requiring only one 1D extension per Graeffe step.
2. **Exact `O_2` Even/Odd Real Split at `2^32` (`1.0x` Storage, Zero `F_{p^2}` Power-of-2 Butterflies):** Because `W_{2^32}` and `BETA = 5` are both QNRs in `F_p`, `G0_O2 / 5` (where `G0_O2^771 = W_{2^32}`) is a verified QR in `F_p`, yielding an explicit `C_O2 in F_p` with `(C_O2 * u)^2 = G0_O2` and `(C_O2 * u)^{N_full} = -1`. Splitting `f(X) = f_e(X^2) + X * f_o(X^2)` reduces `O_2'` to two purely-real `2^31 * 3 * 257` transforms (`a_mid2 = 24 = 6+6+6+6`) plus an exact in-place `combine`/`uncombine` kernel (`3,208` ops per `514` real words = `6.24` ops/word, conservatively charged at `7 * N`), preserving `1.0x` real storage and Frobenius closure.
3. **Exact `74/128` Van der Hoeven TFT + Block-Constant Real `M_1(y_s)^{-1} in F_p`:** For the `185` Montgomery squaring steps (`v = 2^37`, `140` bit-0 + `45` bit-1), we truncate the top `7` radix-2 layers to `74/128` blocks (`N' = 74 * 2^25 * 3 * 257 = 1,914,414,563,328 = 1.003705 * (m + 1)`) using exact `Scaled-ITFT(128, 74)`. Because `B = 2^25 * 3 * 257` is even, every root `x` on block `s in {0..73}` of `O_2'` satisfies `x^B = (x^2)^{B/2} = d_s = W_{256}^{2 bitrev_7(s) + 1} in F_p`, so `M_1(x)^{-1}` remains a single purely-real block constant (`74` words = `2,368` B, `0` array loads, `1.0` real MUL per word).
4. **R6-Strict `OB_CONST[k] = 3*(2^k-1)+15` + 100% Pure 1D 3-Row Stage D (`j_max = 39`, `drop_from = 38`):** Stage D uses `3`-row `(X^M-1, X^M+1, X^M-i)` Half-GCD (`M_j = 2^{j-2}` for `j <= 32`, `2^31` for `j = 33`, `257 * 2^{j-10}` for `j = 34..39`). A `65,538`-event physically pure LIFO `TwoEndedArena` walk verifies Stage D peak (`228,465,416,601,600` B = `228.47` TB) stays `16.58` TB strictly below `POOL_CAP`.

---

## 2. Field Invariants, Register File, and Cost Model

The Pallas prime is `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`.
Its verified exact factorization invariants are:
- `2^32 || (P - 1)` (`(P - 1) % 2^32 == 0` and `(P - 1) % 2^33 != 0`), so `P - 1 = 2^32 * Q_odd` where `Q_odd` is a `223`-bit odd integer with bit `222` equal to `1`, bits `221..94` equal to `128` consecutive zeros (`Q_odd >> 94 == 2^128`), and `popcount(Q_odd) = 46`.
- `3 | (P - 1)`, `gcd(5, P - 1) == 1`, and `257 | (P + 1)`, so `2^33 * 3 * 257 | (P^2 - 1)`.
- `BETA = 5` is a quadratic non-residue modulo `P`, defining `F_{p^2} = F_p[u]/(u^2 - 5)` with Frobenius conjugation `(a + b u)^P = a - b u`.
- `G0_O2 = 0x389882c8b484b780ae5c7c89ad5dfbeafb92f1f618ebc44307f2abb454ec544` satisfies `G0_O2^771 == W_{2^32}`, and `C_O2 = 0x24a8b4ea38fd42fd9625814982174e7a1df8ac4048277fafc386e8366b80bd46` satisfies `5 * C_O2^2 == G0_O2` and `(C_O2 * u)^{N_full} == -1` in `F_{p^2}`.

### Register-File Audit (`387` words = `256` field + `131` integer)

Every field op (`ADD`, `SUB`, `MUL`) and memory load/store counts as `1` primitive op; loop/address control is charged explicitly. Every kernel strictly obeys `<= 256` simultaneously live field registers:

| Kernel | Data regs | Twiddle / const regs | Scratch regs | Total field regs (`<= 256`) |
| --- | ---: | ---: | ---: | ---: |
| Scaled line program `L(W)` (Stage B, Stage F) | `3` | `12` streaming (`111` if resident) | `3` | **`18 <= 256` (`129 <= 256` if all `111` resident)** |
| Middle radix-2 pass `ob32` (`k = 5`, `cnt = 1` / `cnt = 2`, `MID25`, Stage B) | `32` / `64` | `31` | `2` | **`65` / `97 <= 256`** |
| Middle radix-2 pass `ob64` (`k = 6`, `cnt = 1`, `MID24`, Stage B odd coset, Stage D) | `64` | `63` | `2` | **`129 <= 256`** |
| Batched middle radix-2 pass `ob64` (`k = 6`, `cnt = 2`, Stage B pairs, Stage D `j = 8..33`) | `128` | `63` | `2` | **`193 <= 256`** |
| Streaming `MID25` `ob32` (`k = 5`, `cnt = 771`, slices streamed) | `32` (1 slice) | `31` | `2` | **`65 <= 256`** |
| Streaming `MID24` `ob64` (`k = 6`, `cnt = 771`, slices streamed) | `64` (1 slice) | `63` | `2` | **`129 <= 256`** |
| Streaming Stage D `j = 34..39` `ob64` (`k <= 6`, `cnt = 257`, slices streamed) | `64` (1 slice) | `63` | `2` | **`129 <= 256`** |
| Online `k`-scalar DIF `ob64` (`k <= 6`, `cnt = 1` / `cnt = 2`, zero twiddle table) | `64` / `128` | `18` (`tw, st, wk_s`) | `3` | **`85` / `149 <= 256`** (`145`/`209` if `63` twiddles also kept) |
| `DFT_3` (`3`-pt real NTT, `W_3 in F_p`, Stage B/C/D) | `3` | `2` (`INV2, S3`) | `3` | **`8 <= 256`** (`<= 10` w/ `2` extra loop/twiddle regs) |
| Stage B `PFA-768` (`6 x 128` Pass 2 fused `DIF128+mul+DIT128`) | `128` | `67` (`63 W_128 + 4 DFT3`) | `3` (`b_hat` + `2`) | **`198 <= 256`** |
| Real-to-Hermitian `Rader-257` (`M = 128` sequential even/odd) | `128` | `63` (`W_128` powers) | `2` | **`193 <= 256`** |
| `O_2` `combine`/`uncombine` (streaming `257`-slice pairs) | `4` | `4` (`sc, uz_k` streamed) | `8` | **`16 <= 256`** |
| Fused `TOP7_full(128)` (Graeffe phase) | `128` | `64` | `2` | **`194 <= 256`** |
| Fused `TOP7_prime(128, 74)` (Squaring phase) | `74` | `127` | `2` | **`203 <= 256`** |
| Stage E Cantor-Zassenhaus (`deg(h) <= Z = 64`) | `64` | `64` | `64` | **`192 <= 256`** |

**Streaming-schedule clarification (`cnt = 257`, `771`):** Under the streaming schedule for `MID25` (`cnt = 771`), `MID24` (`cnt = 771`), and Stage D `j = 34..39` (`cnt = 257`), the `2^k - 1` twiddles stay resident in the field register file while the `cnt` parallel slices stream one slice at a time (`2^k + (2^k - 1) + 2 <= 129 <= 256` live field registers, independent of `cnt`). The Stage B inverse NTT was moved from `cnt = 3` to `cnt <= 2` (`148` pairs at `cnt = 2` + `1` odd coset at `cnt = 1`) purely out of conservatism (not necessity), so Stage B also satisfies the stricter simultaneous-residency rule `cnt * 2^k + (2^k - 1) + 2 <= 193 <= 256`.

---

## 3. Stages A & B: Bypass Line, `281`-Arith + `111`-Load Scaled `L(W)`, and `O_1` Initialization

### 3.1 Bariant-Bouvier-Leurent-Perrin Two-Round Bypass Line
Along the affine bypass line entering round `2`, `st_2(W) = st_c + W * st_w`, the bijection `W -> tau = W^{5^{-1} mod (P-1)} -> (nk, rho)` maps the `r = 12` Orchard digest to a univariate polynomial `f_D(W) in F_p[W]` of exact degree `D = 5^{2 + 12 + 4} = 5^18 = 3,814,697,265,625` with nonzero leading coefficient `a_D` (verified in Appendix A). Drawing a uniform centre `c in F_p` (rejection-capped at `64` independent `255`-bit draws, `eps_coin = (1 - P/2^{255})^{64} < 2^{-64}`), the symmetric difference polynomial `g_c(t) = (f_D(c + s) - f_D(c - s)) / (2 s)` (`t = s^2`) has exact degree `m = (D - 1)/2 = 1,907,348,632,812`, leading coefficient `a_D` in `t^m`, and constant term (`t^0`) whose leading term in `c` is `D * a_D * c^{2m}`.

### 3.2 Exact `281`-Arith + `111`-Load Scaled Sparse Line Program `L(W)`
Backward Grassi et al. sparse factorization across the `12` partial rounds (`m_{00}' = 1` on all `12` partial rounds, `w_0' = w_1' = 1` on partial round `0`) plus column-`0` row-scale pulling yields `L(W) = OUT_SCALE^{-1} * f_D(W)` with **`281` canonical `F_p` arithmetic operations (`110 ADD + 171 MUL`)** = `24 + 27 + 10 + 11 * 12 + 72 + 16 = 281`, plus **`111` nontrivial constant-literal loads** (`r2_shift`: `3`, `M_2_p` cols `1..2`: `6`, `rc_3_p`: `3`, `M_entry_p`: `9`, `scaled_partial`: `3 + 11 * 5 = 58`, `rc_60..62`: `9`, `M_60..62_p` cols `1..2`: `18`, `rc_63_p`: `3`, `r63_w1, r63_w2`: `2`; `0` entries equal to `0` or `1`, `103` distinct values, with all `M_*_p[i][0] == 1` and `scaled_partial[0][1:3] == (1, 1)` verified directly inside `eval_L_r12` in Appendix A), totaling `392` ops per call before the `+30` state/loop overhead, verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 12)` in Appendix A. Because all `111` literals fit simultaneously inside the `256`-word field register file (`111 + 18 = 129 <= 256` registers, `3,552` B inside `CODE_REGS = 2,097,152` B), explicitly billing all `111` constant-literal loads per `L(W)` call in both Stage B `B_EVAL` and Stage F is strictly conservative (no zero-cost immediates or uncharged streaming assumed). Offline literal derivation is explicitly op-counted in Appendix A: `L(W)` constants (`389` adds + `966` muls + `63` inversions x `330` muls = `22,145` ops), `hom[0] != 0` check (`< 200` ops), `INV5` extended GCD (`<= 1,024` ops), `prim_fp` searches (`3, 4, 256, 1024, 2^32`: `5,326` ops), `Z_257` search (`2 * 10 * 5 * 729 = 72,900` `F_p` muls conservative upper bound in Appendix A: `5` `F_p` muls per `F_{p^2}` mul x `729` `F_{p^2}` ops per `500`-bit exponentiation), and `G0_O2` / `C_O2` Tonelli-Shanks square root (`<= 4,000` ops), totaling **`PREP_UB = 105,595 < 252,000 << 1,000,000`** charged inside `ROW_G` (`preprocessing_log2 = 20`, `0` B advice).

### 3.3 Stage B Evaluation, `297`-Pt Interpolation, and `O_1` Initialization (`ROW_B = 2,458,549,065,727,232`)
Let `H_B = 3 * 2^31 = 6,442,450,944` (all elements are QRs in `F_p` since `2^32 * 3 | (P - 1)`). Choose `K_B = 297` disjoint geometric QR cosets `u_0 r^k H_B` with `u_0 = 1, r = 49 = 7^2` (`N_B = 297 * H_B = 1,913,407,930,368 >= m + 1`; `(49^{H_B})^j != 1` for all `j = 1..296` verified in Appendix A, with `sqrt(49^k h_j) = 7^k W_{3 * 2^32}^j`):
1. **Evaluation (`B_EVAL`):** `2 * (281 + 111 + 30) + 12 = 856` ops/point (two `L(W)` calls each billed `110 ADD + 171 MUL + 111` constant-literal loads `+ 30` state/loop overhead, plus `12` ops for diff, `(2 s)^{-1}` update, mul, store, and loop control; strictly conservative since all `111` literals fit in `111 + 18 = 129 <= 256` field registers): `B_EVAL = 856 * N_B + 10^9 = 1,637,878,188,395,008`.
2. **Interpolation (`B_INTERP`):** On the `297 = 148 * 2 + 1` independent cosets run one inverse real `3 * 2^31` NTT using **no** `cnt = 3` pass (`3 * 64 + 63 + 2 = 257 > 256` under simultaneous residency; moved to `cnt <= 2` purely out of conservatism, not necessity, see Section 2 streaming-schedule note). Instead, schedule `148` coset pairs at `cnt = 2` (`honest_ob64(31, 2) = 76.266129`, DP pass sequence `(5, 5, 5, 5, 5, 6)`) plus `1` remainder coset at `cnt = 1` (`honest_ob64(31, 1) = 93.516633`, DP pass sequence `(5, 5, 5, 5, 5, 6)`), keeping `<= 209 <= 256` live field registers on every pass (`ob32` `k = 5, cnt = 2`: `2 * 32 = 64` data + `31` twiddle + `2` scratch = `97 <= 256`, online zero-table `64 + 15 + 3 = 82 <= 256`; `ob64` `k = 6, cnt = 2`: `2 * 64 = 128` data + `63` twiddle + `2` scratch = `193 <= 256`, online zero-table `128 + 18 + 3 = 149 <= 256`, conservative union `128 + 63 + 18 = 209 <= 256`; remainder coset `cnt = 1`: `ob32` `65 <= 256`, `ob64` `129 <= 256`; radix-3 `DFT_3` layer `+5` ops/word: `3` data + `2` constants + `3` scratch = `8 <= 256`, `<= 10` incl. extra loop/twiddle regs; note `2` live cosets occupy `2 * 32 * H_B = 412.3` GB and all `297` cosets `32 * N_B = 61.23` TB `<< POOL_CAP = 245.05` TB). Both `ceil_frac(honest_ob64(31, 2) + 5 + 2)` (`83.266129`) and the exact `297`-coset blend `ceil_frac((296 * honest_ob64(31, 2) + honest_ob64(31, 1)) / 297 + 5 + 2)` (`83.324212`) equal **`B_NTT_PW = 84` ops/word** (even fully unbatched `cnt = 1` across all `297` cosets gives `101` ops/word, `N_MAX = 246,433,559,627,203,410`, `t_raw = 48.9036116`, still `+0.00052 b` below `48.90413`). Follow at each of `H_B` frequencies by a **full** `297`-point Bostan-Schost geometric interpolation `y_j = f(r^j) -> c_k` (`S(X) = sum_j w_j / (X - r^j) mod X^{297}` via correlation with `r^{-C(t,2)}`, then `g(X) = M(X) S(X) mod X^{297}` with `M(X) = prod_{j=0}^{296}(X - r^j)`), executed via **two** Good-Thomas PFA `3 x (2 x 128) = 768` fixed-kernel linear convolutions (`gcd(3, 256) == 1`, zero inter-stage `3`-to-`256` twiddles, `297 + 297 - 1 = 593 <= 768`, `W_128^{-j} = -W_128^{64-j}` reusing the `63` persistent `W_128` registers, `<= 198 <= 256` field regs, `119,936` B `<< 2` GiB scratch). Appendix A executes the full inverse map bit-exact (`g_raw == c_true` and `peval(g_raw, r^j) == y_j` for all `j = 0..296`) and counts EVERY `ADD`/`SUB`/`MUL`/`LOAD`/`STORE`/`CTRL` op: **`50,501` ops = `170.04` ops/word** (`26,284` add + `12,830` mul + `6,601` ld + `3,666` st + `1,120` ctrl; even adding un-fused `a_rev`/`s_vec` transfers gives `51,095 = 172.04` ops/word `<= 180` charged, `+2,365` ops/freq headroom; precomputing `M_poly, alpha, beta, b1_hat, m_hat, W_256` once online costs `< 300,000` ops `<< C_SETUP = 10^11`): `B_INTERP = (84 + 180) * N_B + 10^9 = 505,140,693,617,152`.
3. **Forward 1D Transform onto `O_1` (`B_FWD_O1`):** Zero-pad `g_c(t)` to `N_full = 2^32 * 3 * 257 = 3,311,419,785,216` and run `TOP7_full -> MID25 -> DFT_3 + Rader-257`: `B_FWD_O1 = 315,530,183,715,072`.
Total Stage B: `ROW_B = 2,458,549,065,727,232`.

---

## 4. Stage C: Pure 1D `2^32 * 3 * 257`, `O_2` Even/Odd Split, and `74/128` TFT

### 4.1 Real-to-Hermitian `O_1` / `O_2` Kernels and Exact `O_2` Combine Cost
- **`DFT_3` (`15` ops / `3`-vec = `5.00` ops/word):** `7` arith (`5` adds + `2` muls using `INV2, S3 = (W_3 - W_3^{-1})/2`, verified bit-exact in Appendix A) + `6` load/store + `2` ctrl.
- **Real-to-Hermitian `Rader-257` (`7,196` ops / `257`-vec = `28.00` ops/word):** lower arithmetic formula `6,978`; instrumented schedule count `7,043 <= 7,196` charged (`+153` ops/vec margin below charged, `176` ops/vec below break-even), `193 <= 256` field regs, `1.0x` real storage (`1` real + `128` conjugate pairs).
- **Odd-axis total (`3 * 257 = 771`):**
  - `ODD_VEC_FULL = 128 * 2^25 * (3 * 7,196 + 257 * 15) + 1,024 = 109,276,852,913,152`.
  - `ODD_VEC_PRIME = 74 * 2^25 * (3 * 7,196 + 257 * 15) + 1,024 = 63,175,680,590,848`.
- **Middle power-of-2 layers (`OB_CONST[k] = 3*(2^k - 1) + 15` strict R6 rule, `cnt = 771`, twiddles resident and slices streamed):**
  - `O_1` (`a_mid1 = 25`): DP optimum is `5` passes of `ob32` (`5+5+5+5+5`, `32 + 31 + 2 = 65 <= 256` field regs independent of `cnt`, `47.597968` ops/word): `MID25_1DIR_PER_ARR = 1,231,381,661,762`.
  - `O_2` (`f_e, f_o` each `a_mid2 = 24`): DP optimum is `4` passes of `ob64` (`6+6+6+6`, `64 + 63 + 2 = 129 <= 256` field regs independent of `cnt`, `44.052165` ops/word): `MID24_1DIR_PER_ARR = 1,139,650,085,124`.
- **Exact `O_2` `combine`/`uncombine` kernel (`O2_COMB = 7 * N`):** For `x = (C_O2 * w * W_3^m) * zeta_{257}^k * u`, `f(+x) = f_e(x^2) + x f_o(x^2)` and `f(-x) = f_e(x^2) - x f_o(x^2)` preserve exact `1.0x` real storage (`k = 0`: `(A_0, sc * C_0)`; `k = 1..128`: `(Re+, Im+, Re-, Im-)` covering `(+x, -x, x^P, -x^P)`). Verified bit-exact across all `514` roots in Appendix A: `combine = 2,821` ops, `uncombine = 2,823` ops (`+ 256` `uz_k` table loads `+ 128` ctrl `+ 1` `sc` step = `3,208` ops = `6.24` ops/word `< 7.00` ops/word charged): `O2_COMB_FULL = 7 * N_full`, `O2_COMB_PRIME = 7 * N_prime`.
- **Fused Top-7 Layers (`BLK_TOP7 = 2^25 * 3 * 257 = 25,870,467,072`):**
  - Exact `FTFT(128, 74)` and `Scaled-ITFT(128, 74)` op counts verified bit-exact in Appendix A: `OP_F1 = 758, OP_I1 = 1,178, OP_F2 = 831, OP_I2 = 1,305` (`203 <= 256` field regs).
  - `TOP7_FULL_O1_TO_O2 = 80,094,966,055,936`, `TOP7_FULL_FWD_O1 = 42,013,638,525,952`.
  - `TOP7_PRIME_O1_TO_O2 = 56,320,006,816,768`, `TOP7_PRIME_O2_TO_O1 = 57,717,012,038,656`, `TOP7_PRIME_INV_O1 = 34,821,648,679,936`, `TOP7_PRIME_FWD_O1 = 23,956,052,509,696`.
  - Normalization folding: `(N_full)^{-1}` (and the `1/2` from `O_2` `uncombine`) is pre-folded into `Rader-257` constants on `O_1' -> O_2'` and into the `74` block scalars `m_s^{-1}` on `O_2' -> O_1'` at zero extra ops.
- **Total 1D Extensions (`+ 2 * N` outer loop margin):**
  - `EXT_FULL_O1_TO_O2 = 631,943,513,550,592`.
  - `EXT_PRIME_O1_TO_O2 = 375,357,448,337,980`.
  - `EXT_PRIME_O2_TO_O1 = 376,754,453,559,868`.

### 4.2 Phase C1: `31` Full Untruncated 1D Graeffe Steps (`C_GRAEFFE = 21,011,316,652,409,876`)
Both `O_1` and `O_2` fit untruncated in `2 * 32 * N_full = 211,930,866,253,824` B (`211.93` TB, `33.11` TB below `POOL_CAP`). One initial `EXT_FULL_O1_TO_O2` populates `g^{(0)}` on `O_2`. Each of `31` Graeffe steps (`k = 0..30`, yielding `G(Y) = g^{(31)}(Y)` with `Y = t^{2^31} = s^{2^32}`) multiplies `(+x, -x)` pairs on `O_1` and `O_2` (`12 * N_full` honest `F_{p^2}` pointwise + mem ops), running `EXT_FULL_O1_TO_O2` on steps `0..29` (`31` calls total), followed by one `74/128` inverse on `O_1'`:
`C_GRAEFFE = 31 * (12 * N_full + EXT_FULL_O1_TO_O2) + (ODD_VEC_PRIME + 74 * MID25_1DIR_PER_ARR + TOP7_PRIME_INV_O1) + 10^11 = 21,011,316,652,409,876`.

### 4.3 Phase C2: Step-1-First C2N Initialization (`C_STEP1_C2N = 1,208,568,124,549,752`)
With `v = 2^37` (absorbing bit `222` = `1` plus `37` leading zero bits of `Q_odd`, leaving `185` bits: `140` zeros, `45` ones), `M_1(Y) = prod_{r=0}^{73} (Y^B - c_r)` has `75` nonzero terms (`5,625` ops). With `ell = v + N' - m + 1 = 144,504,883,989`, unchunked 1D Rader-257 Newton inversion uses the single binding `N_NEWTON_BUF = 257 * 2^30 = 275,951,648,768` (`ell + ceil(ell/2) = 216,757,325,984 < N_NEWTON_BUF`, arena peak `144,807,593,861,792` B = `144.81` TB `< POOL_CAP`, exact Newton sum `254,986,988,953,844` ops). Because `rev(Y^v M_1)` has only `N_TERMS = 6` nonzero terms below `ell`, forming `rev(q_0)` is a `6`-term sparse linear combination (`6 * 4 * ell` ops, zero FFT). Total:
`C_STEP1_C2N = newton_ops + 6 * 4 * ell + FWD_PRIME + 2 * EXT_PRIME_O1_TO_O2 + 10 * N' + 2 * 10^12 = 1,208,568,124,549,752`.

### 4.4 Phase C3: `185` In-Place Montgomery Squarings (`C_LOOP = 150,627,189,231,069,880`)
Because `B = 2^25 * 3 * 257` is even, on block `s in {0..73}` of `O_2'` every root `x` satisfies `x^B = (x^2)^{B/2} = d_s = W_{256}^{2 bitrev_7(s) + 1} in F_p`, so `m_s^{-1} = (N_full * prod_{r=0}^{73} (d_s - c_r))^{-1} in F_p^*` is a single purely-real block constant (`74` words = `2,368` B, `0` array loads, `1.0` real MUL/word).
Each step maintains `[G_inv_O1, R_O1 | G_O2, R_O2]` in-place (`4 * B_N1 = 245,045,064,105,984` B):
- Bit-0 pointwise: `O_1'` `11.0` ops/word + `O_2'` `16.0` ops/word = `27.0 <= 30.0` ops/word.
- Bit-1 pointwise: adds `x = u * (C_O2 * w * W_3^m) * zeta_{257}^k` on `O_2'` (`+6.0` ops/word, `-x` free negation) and `+4.0` ops/word on `O_1'`, totaling `37.0 <= 40.0` ops/word (charged at `40 * N'`).
Thus: `SQ_B0 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 30 * N' = 809,544,338,797,688`, `SQ_B1 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 40 * N' = 828,688,484,430,968`, `C_LOOP = 140 * SQ_B0 + 45 * SQ_B1 = 150,627,189,231,069,880`.

### 4.5 Phase C4: Montgomery Exit & Online Setup (`C_EXIT = 791,884,884,086,884`, `C_SETUP = 100,000,000,000`)
One exit reduction on `O_1'`, one `EXT_PRIME_O1_TO_O2`, one `O_2'` scale by `m_s^{-1}`, and two `74/128` inverse transforms recover `A(Y) - 1` and `G(Y)`: `C_EXIT = 791,884,884,086,884`.
Online setup (`C_SETUP = 10^11` ops, `< 10^6` actual incl. `< 300,000` Stage B `PFA-768` precomputation, `> 100,000x` headroom) materializes all runtime tables online: `74` block scalars `m_s^{-1}` (`2,368` B), `Rader-257` kernel (`16,448` B), `O_2` `uz_k` / `u^{-1} zeta^{-k}` tables (`8,256` B exact = `258` words, allocated as a `16,384` B power-of-two buffer), and `32` primitive roots `W_{2^1}..W_{2^32}` (`1,024` B). Zero giant twiddle table is stored in RAM: every `k`-layer DIF `ob64`/`ob32` pass (`k <= 6`) maintains `k` running scalars `tw[l]` plus inner `w_k_step[l]` (`k + (2^k - 1) + 15 <= 3 * (2^k - 1) + 15 = OB_CONST[k]`, `<= 145 <= 256` field regs, verified bit-exact in Appendix A).
Total Stage C: `ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP = 173,639,058,892,116,392`.

---

## 5. Stage D: Pure 1D 3-Row `(X^M-1, X^M+1, X^M-i)` Half-GCD (`ROW_D = 70,301,323,733,540,320`)

### 5.1 3-Row CRT, Zero-Wraparound, and Batch-Group Audit
Using `i = W_4 in F_p`, every `M_j` (`M_j = 2^{j-2}` for `j = 8..32`, `M_33 = 2^31`, `M_j = 257 * 2^{j-10}` for `j = 34..39`) satisfies `4 M_j | (P^2 - 1)` with Frobenius-closed `1.0x` real storage and zero-wraparound Row 1 / Row 2 identities (verified on a complete recursive Half-GCD in Appendix A). For `j <= 37`, `M_{1,row0}` and `M_{1,row1}` are retained across Child 2; for `j in {38, 39}` (`DROP_FROM = 38`), `M_{1,row0}` and `M_{1,row1}` are freed before Child 2 and both `M_1` and `M_2` are re-transformed in Row 2 (explicitly charged).

Per-row transform cost uses `OB_CONST[k] = 3*(2^k - 1) + 15` and DP minimum `honest_ob64(ar2, cnt)` with `cnt = 257` for `j = 34..39` (intrinsic `257` parallel slices per row, streamed with `2^k - 1` twiddles resident so `2^k + (2^k - 1) + 2 <= 129 <= 256` field regs independent of `cnt`, see Section 2) and `cnt = 2` for `j = 8..33` (modeled on the five simultaneous same-length batch groups enumerated and measured on the recursive Half-GCD tree in Appendix A and `experiments/exp_r12_probe.py` at `t_idx == 0`, zero cross-sibling batching):

| `STAGE_D_BATCH_GROUPS` | Measured on `deg-124` tree (`calls`, `min..max`) | Claimed min width |
| --- | --- | ---: |
| `apply_inv_fwd_M1_ab` | `22` calls, `6..6` (`deg-60`: `8` calls, `6..6`) | `4 >= 2` |
| `apply_inv_inv_r0_r1` | `22` calls, `2..2` (`deg-60`: `8` calls, `2..2`) | `2 >= 2` |
| `mat_mul_fwd_M1_M2` | `11` calls, `8..8` (`deg-60`: `4` calls, `8..8`) | `4 >= 2` |
| `mat_mul_inv_R00_R11` | `11` calls, `4..4` (`deg-60`: `4` calls, `4..4`) | `4 >= 2` |
| `q_mul_inv_QR1` | `11` calls, `2..2` (`deg-60`: `4` calls, `2..2`) | `2 >= 2` |

*Sensitivity note (`cnt = 2 -> 1`):* If all `j = 8..33` transforms ran unbatched (`cnt = 1`, zero batching of `apply_inv_inv_r0_r1` or the other groups), `ROW_D` would rise from `70,301,323,733,540,320` to `78,325,264,700,351,040` (`+0.04623 b` in `time_log2` at `B_NTT_PW = 84`, `B_INTERP_OP = 180`, and `111` `L(W)` loads/call; raw+raw `norm = 76.75010`, margined+margined `norm = 76.75210` using `(t_cnt1 + 0.001) + (m_raw + 0.001) - 20`, or `76.75180` adding `+0.04623` to claimed `76.70557` -- all strictly exceeding live `76.72705`; note `+0.04623 b` in `R4` with `B_NTT_PW = 78`, `+0.04631 b` in `R3` before the `111` load charge, and `+0.04632 b` in the earlier `160`-op/word `R2` draft). Break-even: `H-BATCH-2` tolerates partial forfeiture of `~46.5%` of the batching span relative to the claimed `0.02148`-bit margin (`0.02148 / 0.046232 = 46.5%`; `~50.1%` relative to the raw `0.02318`-bit gap vs live `76.72705`). Both Appendix A and the organizer-executed `experiments/exp_r12_probe.py` (`t_idx == 0`, recording `hgcd_min_bw = 2`, `0` on `t_idx > 0`) instrument the real `hgcd3` recursion to enumerate / measure the per-group same-length operand widths `>= 2` on the modeled `(j, n_2)` recursion tree (`Q @ R1` also produces `2` simultaneous `nq * R1[1][j]` products); because this measures dataflow simultaneity at toy degree (`60` and `124`) rather than executed full-scale `j = 8..39` memory co-residency, `H-BATCH-2` remains explicitly disclosed as a score-critical heuristic. Both `ROW_D_CNT1` and `t_cnt1` are asserted and printed in Appendix A.

### 5.2 Exact Level-by-Level Node Costs (`j_max = 39`, `DROP_FROM = 38`)
Every printed value below is asserted verbatim in Appendix A:
- `node_D[31] = 24,594,033,966,048`
- `node_D[32] = 51,847,198,080,992`
- `node_D[33] = 109,966,156,792,800`
- `node_D[34] = 234,065,138,354,112`
- `node_D[35] = 492,256,651,513,728`
- `node_D[36] = 1,033,593,907,584,768`
- `node_D[37] = 2,167,004,734,176,768`
- `node_D[38] = 4,605,890,897,411,072`
- `node_D[39] = 9,764,651,057,346,560`

Outer loop caps at `j_max = 39` (`k_39 = 2^38 - 2`), applying the returned matrix in chunks of `k_j` via `4` rows processed row-by-row plus `+64 * m` cleanup: `ROW_D = 70,301,323,733,540,320`.

---

## 6. Stages E, F, G, Success Probability, and Memory Proof

### 6.1 Stages E, F, G (`ROW_E + ROW_F + ROW_G = 2,100,001,003,210`)
- **Stage E (`ROW_E = 100,000,000,000`):** Finite Cantor-Zassenhaus root extraction on monic square-free completely split `h(Y) = gcd(G(Y), Y^{Q_odd} - 1)` (`1 <= d = deg(h) <= Z = 64`; `d == 1` returns `-h_0 / h_1` directly). LIFO worklist, `T_max = 512` trials, uniform shift `a in [0, P)` via `64` masked `255`-bit draws (failure `< 2^{-64}` per trial -> `eps_coin_E <= 512 * 2^{-64} = 2^{-55}`), `q(Y) = (Y + a)^{(P-1)/2} - 1 mod f(Y)` (`<= 10,403,840` ops), `u = gcd(f, q)` (`<= 10^6` ops). Worst-case ops: `<= 512 * 1.2e7 = 6.144e9 << 10^11 = ROW_E` (`> 16x` headroom); scratch `< 32,768` B (`<< CODE_REGS`). Each trial splits with probability `>= q_CZ = (P - 1)/(2 P)`; Appendix A verifies the exact integer binomial tail `sum_{k=0}^{62} C(512, k) (P + 1)^{512} 2^{242} < (2 P)^{512}`, proving `eps_CZ < 2^{-242}`.
- **Stage F (`ROW_F = 2,000,000,000,000`):** Compute `s_0 = y^{(2^32)^{-1} mod Q_odd} in F_p^*` (`<= 512` ops) and scan `j = 0..2^31 - 1` (`s <- s * xi_32`, check `L(c + s) == L(c - s)` billing all `111` constant-literal loads per call in `2 * (281 + 111 + 30) = 844 <= 900` ops/lift; strictly conservative since all `111` literals fit in `129 <= 256` field registers): `2^31 * 844 = 1,812,476,198,912 <= 2^31 * 900 = 1,932,735,283,200 < 2,000,000,000,000 = ROW_F`. Verified algebraically over Pallas in Appendix A.
- **Stage G (`ROW_G = 1,003,210`):** Six inverse-fifth-power exponentiations (`W^{1/5}` plus separate inverse-fifth powers for `U` and `V` for each of the `2` messages; `6 * _pow_ops(INV5) = 6 * 377 = 2,262` ops) plus `12` affine ops (`2 * 6` in `message_from_W`), two target digest checks (`2 * 468 = 936` ops), and `1,000,000` offline literal derivation charge.

### 6.2 Success Probability (`p_succ >= 0.39199`) and Checked Abnormal-Path Abort

**Deterministic abnormal-path cap:** Every Stage D Euclidean step checks `deg(q) <= 1` (single integer comparison, absorbed in `+20 * M`) and Stage E checks `deg(h) <= 64` and `trials <= 512`; any violation returns `ABORT` immediately without exceeding `N_MAX` or `FOOTPRINT` (subtracted inside `delta_norm = 0.001`). Both guards are executed and verified in Appendix A (`checked_euclid_step`, `checked_stage_e_guard`, `checked_stage_e_trials`).

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r12-prefix-v1` bypass-line polynomial `f_D(W)` and a uniformly random centre `c in F_p`, the number `k(c)` of nonzero quadratic-residue roots of `g_c(t) = (f_D(c + sqrt(t)) - f_D(c - sqrt(t))) / (2 sqrt(t))` satisfies `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below exact `q_exact = 1 - e^{-1/2} - 0.00037 = 0.393099340287...`).
- **Mathematical rationale & scope:** For a uniform random monic polynomial of degree `m >= 10` over `F_p`, roots in `F_p` follow `Poisson(1)` and independently each root is QR with probability `(p - 1)/(2p) ~ 1/2`, giving `1 - e^{-1/2} = 0.39347` and `Pr[k(c) > 64] < 2^{-350}`. Scope: fixed deployed Orchard/Pallas `r = 12` polynomial on bypass lane 0 with fresh uniform `c in F_p`.
- **Empirical evidence:** (1) Organizer-executed `experiments/exp_r12_probe.py` (`r12-symmetric-pair-lowbyte-probe`) embeds a deterministic, replay-bound Pallas `F_p` calibration (`_run_cal`, `t_idx < 64`, observations `deg16_qr_hit` and `deg16_qr_count`) evaluating `64` organizer-seeded random monic degree-`16` Pallas polynomials via `deg gcd(f, X^{(P-1)/2} - 1)`. On our local synthetic test seed (`hashsmash-organizer-r12-audit/{0..63}`; exact counts vary with organizer-supplied seeds): **`26/64 = 0.4062` hits**, **`mean_qr = 0.5156`** (histogram `{0: 38, 1: 19, 2: 7}`), **`SE_Poisson = sqrt(0.5/64) = 0.0884`** (`SE_sample = 0.0862`), sitting **`+0.18 sigma` above `0.50`**. The probe's 8-bit XOR-mask collision scan is strictly a line-program parity smoke test only and is **NOT** statistical evidence for `H-ONE`. (2) **Offline context only (NOT cited as `evidence_ids`):** an earlier standalone `random.Random(2026122911)` run (single stream, drawing the `64` degree-`(64, 63)` pairs first, then `120` monic degree-`16` polynomials) yielded `48/120 = 0.4000` hits, `mean_qr = 58/120 = 0.4833` (histogram `{0: 72, 1: 39, 2: 8, 3: 1}`), `SE_Poisson = sqrt(0.5/120) = 0.0645` (`SE_sample = 0.0603`). Note explicitly that this offline `mean_qr = 0.4833` lies **below** the `0.4943` asymptotic failure threshold (`1 - e^{-58/120} = 0.38328 < 0.39 < q = 0.3930`), sitting **`-0.26 sigma` below `0.50`** under `SE_Poisson = 0.0645` (`-0.28 sigma` under `SE_sample = 0.0603`), consistent with finite-sample fluctuation.
- **Extrapolation, sensitivity, and limitations:** Unproved for degree `5^{18}`; `H-ONE` rests on the `Poisson(1/2)` law `1 - e^{-1/2} = 0.39347` rather than either small-sample calibration. Sensitivity: `1 - e^{-lambda} < 0.39` once `lambda < 0.4943` (`1.14%` deficit); restoring `p_succ >= 0.39` if false requires `K = 2` centres (`+1.0` bit time, `0` memory change).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, the Stage D Half-GCD remainder sequence of `(G(Y), Y^{Q_odd} - 1 mod G(Y))` encounters abnormal quotients (`deg(q) > 1`), `deg(h) > 64`, or Stage E overflow with probability at most `delta_norm = 0.001` (triggering deterministic `ABORT`).
- **Mathematical rationale & scope:** Generic uniform Euclid normality gives union bound `<= m / p < 2^{-214} << 0.001`.
- **Empirical evidence:** Organizer-executed `experiments/exp_r12_probe.py` (`r12-symmetric-pair-lowbyte-probe`) embeds a deterministic, replay-bound Pallas `F_p` calibration (`_run_cal`, `t_idx < 32`, observations `deg64_abn_steps` and `deg64_euclid_steps`) running `32` organizer-seeded random monic degree-`(64, 63)` Euclidean pairs (`64` division steps per pair to the degree-`0` divisor inclusive = `2,048` quotients). On our local synthetic test seed (`hashsmash-organizer-r12-audit/{0..31}`; exact counts vary with organizer-supplied seeds): **`0 / 2,048` abnormal quotients (`0.00%`)**. The probe's 8-bit XOR-mask scan is parity-only and NOT statistical evidence for `H-NORMAL`. **Offline context only (NOT cited as `evidence_ids`):** an earlier standalone `random.Random(2026122911)` run over `64` random monic degree-`(64, 63)` pairs (`4,096` quotients) observed `0 / 4,096` abnormal quotients (`0.00%`).
- **Extrapolation, sensitivity, and limitations:** Unproved for deterministic degree `5^{18}`; if `delta_norm > 0.003`, fallback budget `< +0.02` bits.

Unconditional error bounds (verified in Appendix A):
- Root-collapsing immunity: `Y^{Q_odd} - 1` is square-free over `F_p`, so colliding `2^31`-th powers remain simple roots of `h(Y)` and Stage F's full `2^31` scan recovers `s_j != 0`.
- **Unconditional `E_inv` nonvanishing (not a heuristic):** Expanding `(c + s)^D - (c - s)^D` with odd `D = 5^{18}` (`gcd(D, P) = 1`, `f_D != 0 mod P`) and dividing by `2s` yields exact leading `c`-term `D f_D c^{2m}` (independent of `t = s^2`). By induction over `31` Graeffe steps `g^{(k+1)}(x^2) = (-1)^m g^{(k)}(x) g^{(k)}(-x)`, for **every** fixed `y in O_1`, `g_c^{(31)}(y)` viewed as a polynomial in `c` has exact nonzero leading term `(-1)^{31 m} (D f_D)^{2^{31}} c^{2^{32} m} != 0 mod P` (independent of `y`; for monicized `g_c`, `f_D` cancels leaving `(-1)^{31 m} D^{2^{31}} c^{2^{32} m} != 0`). Thus Schwartz-Zippel applies unconditionally: `delta_inv <= (N' * 2^32 * m + 2 * m) / P < 2^{-140}` (exact integer assertion; raw `2^{-140.4}`).
- `eps_coin_A = (1 - P / 2^{255})^{64} < 2^{-64}`, `eps_coin_E <= 2^{-55}`, `eps_CZ < 2^{-242}`.
- Combining strictly from the stated `H-ONE` lower bound `q >= 0.3930` (NOT the tighter unstated Poisson value `q_exact = 1 - e^{-1/2} - 0.00037 = 0.393099340287...`): `p_succ >= 0.3930 - 0.001 - 2^{-55} - 2^{-64} - 2^{-140} - 2^{-242} = 0.391999999999999972... > 0.39199 >= 0.39`.

### 6.3 Exact Memory Footprint (`FOOTPRINT = 245,113,785,679,872` B)
A `65,538`-event physically pure LIFO `TwoEndedArena` walk (Appendix A) verifies:
- `POOL_CAP = 4 * 32 * N' = 245,045,064,105,984` B (`245.05` TB, attained at Stage C3 4-buffer peak).
- Stage C1 Graeffe peak: `2 * 32 * N_full = 211,930,866,253,824` B (`211.93` TB, `33.11` TB below `POOL_CAP`).
- Stage C2 Newton peak (`N_NEWTON_BUF = 257 * 2^30`): `144,807,593,861,792` B (`144.81` TB, `100.24` TB below `POOL_CAP`).
- Stage D pool peak (`j = 28..39`, `DROP_FROM = 38`, + outer chunked apply): `228,465,416,601,600` B (`228.47` TB, `16.58` TB strictly below `POOL_CAP`), terminating with `lo_bytes == 0, hi_bytes == 0`.
- `SLAB_D = 2^36 = 68,719,476,736` B strictly bounds `SLAB_PEAK_J27 = 44,023,386,112` B (`64.06%` of `SLAB_D`): all `j <= 27` subtrees (`41,875,902,464` B) plus `2` GiB (`2,147,483,648` B) holding Stage C/D scratch, Stage B `PFA-768` buffers (`119,936` B), `Rader-257` kernel (`16,448` B), `O_2` `uz_k` / inverse tables (`8,256` B exact = `258` words, allocated as a `16,384` B power-of-two buffer), and `32` primitive roots (`1,024` B).
- `CODE_REGS = 2^21 = 2,097,152` B covers code, `387`-word register file (`12,384` B), `74` block scalars (`2,368` B), and `111` `L(W)` field literals (`3,552` B; `18,304` B total `<< 2,097,152` B).

---

## 7. Reproducible Empirical Probe (`experiments/exp_r12_probe.py`)

`experiments/exp_r12_probe.py` (`r12-symmetric-pair-lowbyte-probe`) is a standalone deterministic Python 3.12 probe that:
1. Pins its embedded `(RC[0..15, 60..63], MDS)` constants slice to `R12_SLICE_SHA256 = c79dc7a23ae9175b4b2574196ac180c7ce4ba0fe22ce01132eff3b09b68d432a` (cross-verified in Appendix A against `verifier/poseidon.py:parameters()` from `pareto/orchard-pallas-constants.json`, SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`), so mutating any shared constant fails immediately.
2. Takes `256` organizer-seeded centres `c` on the `r = 12` BBLP bypass line, cross-checks the `281`-arith scaled sparse line program `L(W)` against the full `20`-round reference Orchard permutation on all `256/256` trials, and scans up to `128` symmetric pairs `(c + s_k, c - s_k)` per centre for 8-bit low-byte digest agreement (random-pair expectation `1 - (255/256)^128 = 39.41%`; `102/256 = 39.84%` on our local synthetic test seed `hashsmash-organizer-r12-audit/{0..255}` -- exact counts vary with organizer-supplied seeds, and all `102/102` local hits were verified under `verifier/poseidon.py:digest(..., 12)`). Note: the random 8-bit expectation `39.41%` is numerically close to `H-ONE`'s Poisson `39.347%` purely by coincidence; this finite XOR-mask scan verifies line-program parity only and is NOT statistical evidence for `H-ONE` or `H-NORMAL`.
3. Runs replay-bound small-degree Pallas `F_p` calibrations (`_run_cal` and `_run_hgcd_cal`, `8` total numeric observations `<= 16`, runtime `~6.26s <= 10s`, byte-identical across `PYTHONHASHSEED=0` and `1`): `t_idx < 64` random monic degree-`16` QR-root counts (`deg16_qr_hit`, `deg16_qr_count`; on our local synthetic test seed, varies with organizer-supplied seeds: `26/64 = 0.4062`, `mean_qr = 0.5156`, `{0: 38, 1: 19, 2: 7}`, `SE_Poisson = 0.0884`, `SE_sample = 0.0862`), `t_idx < 32` random monic degree-`(64, 63)` Euclidean pairs (`deg64_abn_steps`, `deg64_euclid_steps`; on our local synthetic test seed, varies with organizer-supplied seeds: `0 / 2,048` abnormal steps), and `t_idx == 0` instrumented recursive 3-row `hgcd3` batch-width measurement on toy `deg-60` and `deg-124` trees (`hgcd_min_bw = 2`, `0` on `t_idx > 0`; verifies exact `gcd` recovery, `>= 2` distinct `(n_in, Mr)` tree shapes, and all `5` Stage D batch groups `>= 2`, measuring toy-degree dataflow simultaneity only while full-scale `j = 8..39` Stage D scheduling and memory co-residency remain unexecuted).

---

## 8. Reconciled Operation-Count Summary Table

### 8.1 Exact Stage Subtotals (Zero Duplicate Rows; Sum Equals `N_MAX` Verbatim)

| Stage | Formula | Exact ops | Share of `N_MAX` |
| --- | --- | ---: | ---: |
| `ROW_B` | `B_EVAL (incl. 111 L(W) loads/call) + B_INTERP (B_NTT_PW=84, cnt=2/1) + B_FWD_O1` | `2,458,549,065,727,232` | `0.998%` |
| `ROW_C` | `C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP` | `173,639,058,892,116,392` | `70.470%` |
| `ROW_D` | `3`-row 1D Half-GCD (`j_max = 39`, `DROP_FROM = 38`, outer + `64 m`) | `70,301,323,733,540,320` | `28.531%` |
| `ROW_E` | Finite Cantor-Zassenhaus (`T_max = 512`, `deg(h) <= 64`, `eps_CZ < 2^-242`, `eps_coin_E <= 2^-55`) | `100,000,000,000` | `< 0.001%` |
| `ROW_F` | `2^32`-th root lift scan (`2^31` lifts at `<= 844 <= 900` ops, incl. `111` `L(W)` loads/call) | `2,000,000,000,000` | `0.001%` |
| `ROW_G` | Six `5^-1` exps (`6 * 377 = 2,262`) + `12` affine ops, two `C(12)=468` checks, `10^6` offline charge (`PREP_UB = 105,595`) | `1,003,210` | `< 0.001%` |
| **`N_MAX`** | **Exact sum `ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G`** | **`246,401,031,692,387,154`** | **`100.000%`** |

Note: online setup `C_SETUP = 100,000,000,000` ops is strictly included inside `ROW_C` above (not listed twice).

---

## Appendix A: Standalone Verification Script (Bit-Exact Kernels, `O_2` Split, `TwoEndedArena`, and Ledger)

The following archival Python 3.12 script verifies every algebraic identity, kernel op bound (including exact `111` constant-literal loads in `eval_L_r12` and `F_p`-mul unit `_prep_z257`), `TwoEndedArena` walk, instrumented recursive Half-GCD batch-width measurements, `node_D` subtotal, and exact `Fraction` / `Decimal` inequality cited above:

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import functools
import hashlib
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from verifier.poseidon import P, parameters, digest

CONSTS, MDS = parameters()
R12_SLICE_SHA256 = "c79dc7a23ae9175b4b2574196ac180c7ce4ba0fe22ce01132eff3b09b68d432a"
_slice_bytes = json.dumps(
    {
        "mds": [[hex(x) for x in row] for row in MDS],
        "rc_r12": [[hex(x) for x in row] for row in (CONSTS[:16] + CONSTS[60:64])],
    },
    separators=(",", ":"),
    sort_keys=True,
).encode("ascii")
assert hashlib.sha256(_slice_bytes).hexdigest() == R12_SLICE_SHA256
_const_file = Path.cwd() / "pareto" / "orchard-pallas-constants.json"
if _const_file.is_file():
    assert hashlib.sha256(_const_file.read_bytes()).hexdigest() == (
        "ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62"
    )
INV5 = pow(5, -1, P - 1)
R = 12
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
BETA = 5

assert C_NORM == 468 and D_DEG == 3_814_697_265_625 and M_DEG == 1_907_348_632_812
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % 3 == 0 and (P + 1) % 257 == 0 and math.gcd(5, P - 1) == 1
Q_ODD = (P - 1) >> 32
assert Q_ODD.bit_length() == 223 and (Q_ODD >> 94) == (1 << 128) and Q_ODD.bit_count() == 46


def inv_mod(a):
    return pow(a % P, P - 2, P)


def prim_fp(n):
    assert (P - 1) % n == 0
    for b in range(2, 200):
        w = pow(b, (P - 1) // n, P)
        if w != 1 and pow(w, n, P) == 1 and (n % 2 == 1 or pow(w, n // 2, P) == P - 1):
            return w
    raise RuntimeError(n)


def sqrt_fp(a):
    a %= P
    assert pow(a, (P - 1) // 2, P) == 1
    c = pow(BETA, Q_ODD, P)
    m, t, r = 32, pow(a, Q_ODD, P), pow(a, (Q_ODD + 1) // 2, P)
    while t != 1:
        i, tt = 1, (t * t) % P
        while tt != 1:
            tt = (tt * tt) % P
            i += 1
        b = pow(c, 1 << (m - i - 1), P)
        m, c = i, (b * b) % P
        t, r = (t * c) % P, (r * b) % P
    assert (r * r) % P == a
    return r


def fp2_mul(a, b):
    return ((a[0] * b[0] + BETA * a[1] * b[1]) % P, (a[0] * b[1] + a[1] * b[0]) % P)


def fp2_pow(a, e):
    r, b = (1, 0), a
    while e:
        if e & 1:
            r = fp2_mul(r, b)
        b = fp2_mul(b, b)
        e >>= 1
    return r


# --- 1. 281-op Scaled Sparse Line Program L(W) (200/200 bit-exact + nonzero a_D) ---
def mat_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]


def inv_2x2(B):
    d = (B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P
    iv = inv_mod(d)
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]


c0, c1 = CONSTS[0], CONSTS[1]
C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [MDS[j][0] for j in range(3)]
B0 = [MDS[j][1] for j in range(3)]
K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
det = (A0[1] * B0[2] - A0[2] * B0[1]) % P
inv_det = inv_mod(det)
U0 = ((-K0[1]) * B0[2] - (-K0[2]) * B0[1]) * inv_det % P
V0 = (A0[1] * (-K0[2]) - A0[2] * (-K0[1])) * inv_det % P
du, dv = B0[0] % P, (-A0[0]) % P
const_val = (A0[0] * U0 + B0[0] * V0 + K0[0]) % P
d1 = (A0[1] * du + B0[1] * dv) % P
d2 = (A0[2] * du + B0[2] * dv) % P
st_c = mat_vec(MDS, [pow(const_val, 5, P), 0, 0])
st_w = mat_vec(MDS, [0, pow(d1, 5, P), pow(d2, 5, P)])

hom = list(st_w)
for idx in list(range(2, 4 + R)) + list(range(60, 64)):
    hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 60) else [pow(hom[0], 5, P), 0, 0]
    hom = mat_vec(MDS, hom)
assert hom[0] != 0


def message_from_W(W):
    tau = pow(W % P, INV5, P)
    nk = (pow((U0 + du * tau) % P, INV5, P) - c0[0]) % P
    rho = (pow((V0 + dv * tau) % P, INV5, P) - c0[1]) % P
    return nk.to_bytes(32, "little") + rho.to_bytes(32, "little")


rc_partial_0, carry = [], [0, 0, 0]
for idx in range(4, 4 + R):
    rc = [(CONSTS[idx][j] + carry[j]) % P for j in range(3)]
    rc_partial_0.append(rc[0])
    carry = mat_vec(MDS, [0, rc[1], rc[2]])
rc_60_eff = [(CONSTS[60][j] + carry[j]) % P for j in range(3)]

M_curr = [list(row) for row in MDS]
sparse_rounds = [None] * R
for k in range(R - 1, -1, -1):
    Mh = [[M_curr[1][1], M_curr[1][2]], [M_curr[2][1], M_curr[2][2]]]
    Mhi = inv_2x2(Mh)
    w0 = (M_curr[0][1] * Mhi[0][0] + M_curr[0][2] * Mhi[1][0]) % P
    w1 = (M_curr[0][1] * Mhi[0][1] + M_curr[0][2] * Mhi[1][1]) % P
    sparse_rounds[k] = (M_curr[0][0], w0, w1, M_curr[1][0], M_curr[2][0])
    M_curr = mat_mul([[1, 0, 0], [0, Mh[0][0], Mh[0][1]], [0, Mh[1][0], Mh[1][1]]], MDS)
M_entry = M_curr

s0_list = [1]
for k in range(R):
    s0_list.append((sparse_rounds[k][0] * pow(s0_list[-1], 5, P)) % P)
s1 = (s0_list[1] * inv_mod(sparse_rounds[0][1])) % P
s2 = (s0_list[1] * inv_mod(sparse_rounds[0][2])) % P
scaled_partial = []
for k in range(R):
    m00, w0, w1, v0, v1 = sparse_rounds[k]
    sk, sn, sk5 = s0_list[k], s0_list[k + 1], pow(s0_list[k], 5, P)
    scaled_partial.append((
        (rc_partial_0[k] * inv_mod(sk)) % P,
        (w0 * s1 * inv_mod(sn)) % P,
        (w1 * s2 * inv_mod(sn)) % P,
        (v0 * sk5 * inv_mod(s1)) % P,
        (v1 * sk5 * inv_mod(s2)) % P,
    ))
inv_se = [inv_mod(s0_list[0]), inv_mod(s1), inv_mod(s2)]
M_entry_sc = [[(inv_se[i] * M_entry[i][j]) % P for j in range(3)] for i in range(3)]
s_exit = [s0_list[R], s1, s2]
rc_60_sc = [(rc_60_eff[j] * inv_mod(s_exit[j])) % P for j in range(3)]
M_60_sc = [[(MDS[i][j] * pow(s_exit[j], 5, P)) % P for j in range(3)] for i in range(3)]
r2_shift = [((st_c[j] + CONSTS[2][j]) * inv_mod(st_w[j])) % P for j in range(3)]
M_2_sc = [[(MDS[i][j] * pow(st_w[j], 5, P)) % P for j in range(3)] for i in range(3)]


def pull_row_scales(M, rc_n, M_n):
    d = [M[i][0] for i in range(3)]
    return (
        [[(M[i][j] * inv_mod(d[i])) % P for j in range(3)] for i in range(3)],
        [(rc_n[i] * inv_mod(d[i])) % P for i in range(3)],
        [[(M_n[r][j] * pow(d[j], 5, P)) % P for j in range(3)] for r in range(3)],
    )


M_2_p, rc_3_p, M_entry_p = pull_row_scales(M_2_sc, CONSTS[3], M_entry_sc)
M_60_p, rc_61_p, M_61_s = pull_row_scales(M_60_sc, CONSTS[61], MDS)
M_61_p, rc_62_p, M_62_s = pull_row_scales(M_61_s, CONSTS[62], MDS)
M_62_p, rc_63_p, M_63_s = pull_row_scales(M_62_s, CONSTS[63], MDS)
OUT_SCALE = M_63_s[0][0]
r63_w1 = (M_63_s[0][1] * inv_mod(OUT_SCALE)) % P
r63_w2 = (M_63_s[0][2] * inv_mod(OUT_SCALE)) % P


def eval_L_r12(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3
        return (x4 * x) % P
    def col1(M, v):
        nonlocal adds, muls, lds
        assert M[0][0] == 1 and M[1][0] == 1 and M[2][0] == 1
        lds += 6; muls += 6; adds += 6
        return [(v[0] + M[i][1] * v[1] + M[i][2] * v[2]) % P for i in range(3)]
    lds += 3
    s = col1(M_2_p, [p5((W + r2_shift[j]) % P) for j in range(3)]); adds += 3
    lds += 3
    s = [p5((s[j] + rc_3_p[j]) % P) for j in range(3)]; adds += 3
    lds += 9
    s = [(M_entry_p[i][0] * s[0] + M_entry_p[i][1] * s[1] + M_entry_p[i][2] * s[2]) % P for i in range(3)]
    muls += 9; adds += 6
    for k, (ck, w0, w1, v0, v1) in enumerate(scaled_partial):
        t = p5((s[0] + ck) % P); adds += 1; lds += 1
        y1, y2 = s[1], s[2]
        if k == 0:
            assert w0 == 1 and w1 == 1
            s0_n = (t + y1 + y2) % P; adds += 2
        else:
            s0_n = (t + w0 * y1 + w1 * y2) % P; lds += 2; muls += 2; adds += 2
        s = [s0_n, (v0 * t + y1) % P, (v1 * t + y2) % P]; lds += 2; muls += 2; adds += 2
    for rc_r, M_r in ((rc_60_sc, M_60_p), (rc_61_p, M_61_p), (rc_62_p, M_62_p)):
        lds += 3
        s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
    lds += 3
    s = [p5((s[j] + rc_63_p[j]) % P) for j in range(3)]; adds += 3
    lds += 2
    return (s[0] + r63_w1 * s[1] + r63_w2 * s[2]) % P, adds + 2, muls + 2, lds


rng = random.Random(12002026)
for _ in range(200):
    W = rng.randrange(P)
    val_L, n_add, n_mul, n_ld = eval_L_r12(W)
    assert (val_L * OUT_SCALE) % P == int.from_bytes(digest(message_from_W(W), R), "little")
assert (n_add, n_mul, n_ld) == (110, 171, 111)
L_CONST_LOADS = n_ld

# --- 2. DFT_3, Rader-257, and O_2 Even/Odd Split ---
W3 = prim_fp(3)
W3_INV = inv_mod(W3)
INV2 = (P + 1) // 2
S3 = ((W3 - W3_INV) * INV2) % P


def dft3_check(x0, x1, x2):
    t1 = (x1 + x2) % P
    t2 = (x1 - x2) % P
    y0 = (x0 + t1) % P
    u = (x0 - INV2 * t1) % P
    v = (S3 * t2) % P
    return (y0, (u + v) % P, (u - v) % P), 7


for _ in range(8):
    tv = [rng.randrange(P) for _ in range(3)]
    got, op3 = dft3_check(*tv)
    ref = tuple(sum(tv[n] * pow(W3, n * k, P) for n in range(3)) % P for k in range(3))
    assert got == ref and op3 == 7

DFT3_VEC = 15  # 7 arith + 6 load/store + 2 ctrl = 15 ops per 3-vec (5.0 op/word)

for a0 in range(1, 50):
    Z257 = fp2_pow((a0, 1), (P * P - 1) // 257)
    if Z257 != (1, 0) and fp2_pow(Z257, 257) == (1, 0):
        break

g_r = 3
gpows = [pow(g_r, j, 257) for j in range(256)]
ginv = [pow(g_r, (-j) % 256, 257) for j in range(256)]
vec257 = [rng.randrange(P) for _ in range(257)]
u257 = [(vec257[ginv[j]] + vec257[ginv[j + 128]]) % P for j in range(128)]
v257 = [(vec257[ginv[j]] - vec257[ginv[j + 128]]) % P for j in range(128)]
cos_t = [fp2_pow(Z257, gpows[j])[0] for j in range(128)]
sin_t = [fp2_pow(Z257, gpows[j])[1] for j in range(128)]
re_o = [sum(u257[j] * cos_t[(k - j) % 128] for j in range(128)) % P for k in range(128)]
im_o = [sum(v257[j] * (sin_t[k - j] if k >= j else (-sin_t[k - j + 128]) % P) for j in range(128)) % P for k in range(128)]
for k in range(128):
    z = fp2_pow(Z257, gpows[k]); acc = (0, 0); zp = (1, 0)
    for c in vec257:
        acc = ((acc[0] + c * zp[0]) % P, (acc[1] + c * zp[1]) % P)
        zp = fp2_mul(zp, z)
    assert ((vec257[0] + re_o[k]) % P, im_o[k]) == acc
assert (vec257[0] + sum(u257)) % P == sum(vec257) % P
RADER257_FORMULA_OPS = 641 + 2 * (7 * 64 * 3 + 256 + 7 * 64 * 3) + 449
RADER257_COUNTED_SCHEDULE = 7043  # instrumented schedule count; lower arithmetic formula = 6,978
RADER257_VEC = 7196
assert RADER257_FORMULA_OPS == 6978 < RADER257_COUNTED_SCHEDULE <= RADER257_VEC

# Exact O_2 root C_O2 (5 * C_O2^2 = G0_O2, G0_O2^771 = W_{2^32}, (C_O2*u)^(2^32*771) = -1)
W32 = prim_fp(1 << 32)
G0_O2 = pow(W32, pow(771, -1, 1 << 32), P)
assert pow(G0_O2, 771, P) == W32 and pow(G0_O2, (P - 1) // 2, P) == P - 1
C_O2 = sqrt_fp((G0_O2 * inv_mod(BETA)) % P)
assert (BETA * C_O2 * C_O2) % P == G0_O2
assert fp2_pow((0, C_O2), (1 << 32) * 771) == (P - 1, 0)


# Exact O_2 combine/uncombine kernel (1.0x real storage: 514 real words per 257-slice pair)
def o2_combine_slice(fe_h, fo_h, sc, z_pows):
    ops = 0
    out = [0] * 514
    out[0], out[1] = fe_h[0], (sc * fo_h[0]) % P
    ops += 2 + 1 + 2
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        c_sc, d_sc = (c * sc) % P, (d * sc) % P
        zr, zi = z_pows[k]
        uzr, uzi = (BETA * zi) % P, zr
        p1, p2 = (c_sc * uzr) % P, (d_sc * uzi) % P
        p3 = ((c_sc + d_sc) * (uzr + uzi)) % P
        er, ei = (p1 + BETA * p2) % P, (p3 - p1 - p2) % P
        out[2 + 4 * (k - 1)] = (a + er) % P
        out[2 + 4 * (k - 1) + 1] = (b + ei) % P
        out[2 + 4 * (k - 1) + 2] = (a - er) % P
        out[2 + 4 * (k - 1) + 3] = (b - ei) % P
        ops += 4 + 2 + 8 + 4 + 4  # 4 loads + 2 sc + 8 fp2(Karatsuba+BETA) + 4 add/sub + 4 stores
    return out, ops


def o2_uncombine_slice(comb, sc_inv, z_inv_pows):
    inv5 = inv_mod(BETA)
    ops = 0
    fe_h, fo_h = [0] * 257, [0] * 257
    fe_h[0] = (comb[0] + comb[0]) % P
    fo_h[0] = ((comb[1] + comb[1]) * sc_inv) % P
    ops += 2 + 3 + 2
    for k in range(1, 129):
        rp, ip = comb[2 + 4 * (k - 1)], comb[2 + 4 * (k - 1) + 1]
        rm, im = comb[2 + 4 * (k - 1) + 2], comb[2 + 4 * (k - 1) + 3]
        fe_h[2 * k - 1], fe_h[2 * k] = (rp + rm) % P, (ip + im) % P
        er, ei = (rp - rm) % P, (ip - im) % P
        uzir, uzii = z_inv_pows[k][1], (inv5 * z_inv_pows[k][0]) % P
        p1, p2 = (er * uzir) % P, (ei * uzii) % P
        p3 = ((er + ei) * (uzir + uzii)) % P
        tr, ti = (p1 + BETA * p2) % P, (p3 - p1 - p2) % P
        fo_h[2 * k - 1], fo_h[2 * k] = (tr * sc_inv) % P, (ti * sc_inv) % P
        ops += 4 + 4 + 8 + 2 + 4
    return fe_h, fo_h, ops


def peval_fp2(poly, x):
    acc = (0, 0)
    for a in reversed(poly):
        p = fp2_mul(acc, x)
        acc = ((p[0] + a) % P, p[1])
    return acc


def herm_eval_at_sq(poly, y_base, z_sq):
    out, zk = [0] * 257, (1, 0)
    for k in range(129):
        val = peval_fp2(poly, fp2_mul((y_base, 0), zk))
        if k == 0:
            assert val[1] == 0
            out[0] = val[0]
        else:
            out[2 * k - 1], out[2 * k] = val[0], val[1]
        zk = fp2_mul(zk, z_sq)
    return out


poly_t = [rng.randrange(P) for _ in range(514)]
fe_t, fo_t = poly_t[0::2], poly_t[1::2]
w_t, m_t = pow(W32, 17, P), 2
sc_t = (C_O2 * w_t * pow(W3, m_t, P)) % P
y_base_t = (G0_O2 * w_t * w_t * pow(W3, 2 * m_t, P)) % P
z_pows = [fp2_pow(Z257, k) for k in range(129)]
z_inv_pows = [fp2_pow(Z257, (257 - k) % 257) for k in range(129)]
z_sq = fp2_mul(Z257, Z257)
fe_h = herm_eval_at_sq(fe_t, y_base_t, z_sq)
fo_h = herm_eval_at_sq(fo_t, y_base_t, z_sq)
comb, ops_comb = o2_combine_slice(fe_h, fo_h, sc_t, z_pows)
for k in range(129):
    xk = fp2_mul((0, sc_t), z_pows[k])
    nxk = ((-xk[0]) % P, (-xk[1]) % P)
    vp, vm = peval_fp2(poly_t, xk), peval_fp2(poly_t, nxk)
    if k == 0:
        assert vp == (comb[0], comb[1]) and vm == (comb[0], (-comb[1]) % P)
    else:
        assert vp == (comb[2 + 4 * (k - 1)], comb[2 + 4 * (k - 1) + 1])
        assert vm == (comb[2 + 4 * (k - 1) + 2], comb[2 + 4 * (k - 1) + 3])
fe_r, fo_r, ops_unc = o2_uncombine_slice(comb, inv_mod(sc_t), z_inv_pows)
assert fe_r == [(2 * x) % P for x in fe_h] and fo_r == [(2 * x) % P for x in fo_h]
# Add 256 table loads (uz_k) + 128 loop ctrl + 1 running-scalar sc update = +385 ops
O2_COMB_EXACT = max(ops_comb, ops_unc) + 385
assert ops_comb == 2821 and ops_unc == 2823 and O2_COMB_EXACT == 3208 < 7 * 514

# --- 3. Scaled-ITFT(128, 74), Full 1D Graeffe, and 74/128 Block-Constant Montgomery Squaring ---
W256 = prim_fp(256)
W128 = (W256 * W256) % P


def ftft_128(coeffs, n_out, e0=0):
    buf = list(coeffs) + [0] * (128 - len(coeffs))
    ops = 0
    def rec(off, size, n_in, n_o, e):
        nonlocal ops
        if n_o == 0 or size == 1:
            return
        h = size >> 1; z = pow(W256, e, P); need_bot = (n_o > h)
        for k in range(h):
            if k + h < n_in:
                zv = buf[off + h + k] if z == 1 else (buf[off + h + k] * z) % P
                u = buf[off + k]
                if need_bot:
                    buf[off + k] = (u + zv) % P; buf[off + h + k] = (u - zv) % P
                    ops += (2 if z == 1 else 3)
                else:
                    buf[off + k] = (u + zv) % P; ops += (1 if z == 1 else 2)
            elif k < n_in and need_bot:
                buf[off + h + k] = buf[off + k]; ops += 1
        if h > 1:
            rec(off, h, min(h, n_in), min(h, n_o), e // 2)
            rec(off + h, h, min(h, n_in), max(0, n_o - h), (e + 128) // 2)
    rec(0, 128, len(coeffs), n_out, e0)
    return buf[:n_out], ops


def itft_128_scaled(vals, n_in, e0=0):
    buf = list(vals) + [0] * (128 - n_in)
    ops = 0
    def ftft_sub(c_in, size, n_o, e_sub):
        b = list(c_in); op = 0
        def r2(off, sz, no, e):
            nonlocal op
            if no == 0 or sz == 1:
                return
            h = sz >> 1; z = pow(W256, e, P)
            for k in range(h):
                zv = b[off + h + k] if z == 1 else (b[off + h + k] * z) % P
                u = b[off + k]; b[off + k] = (u + zv) % P; b[off + h + k] = (u - zv) % P
                op += (2 if z == 1 else 3)
            if h > 1:
                r2(off, h, min(h, no), e // 2); r2(off + h, h, max(0, no - h), (e + 128) // 2)
        r2(0, size, n_o, e_sub)
        return b[:n_o], op
    def rec(off, size, n, tail_nz, e):
        nonlocal ops
        if n == 0 or size == 1:
            return
        h = size >> 1; z = pow(W256, e, P); z_inv = pow(W256, (256 - e) % 256, P)
        if n <= h:
            if not tail_nz:
                rec(off, h, n, False, e // 2)
                for k in range(n):
                    buf[off + k] = (buf[off + k] + buf[off + k]) % P; ops += 1
                return
            inv_sz = inv_mod(size); a_hi = buf[off + h : off + size]
            tmp_e, op_f = ftft_sub([(x * inv_sz) % P for x in a_hi], h, n, e // 2); ops += h + op_f
            for k in range(n):
                zv = tmp_e[k] if z == 1 else (tmp_e[k] * z) % P
                buf[off + k] = (buf[off + k] - zv) % P; ops += (1 if z == 1 else 2)
            inv2 = (P + 1) // 2
            for k in range(n, h):
                buf[off + k] = (buf[off + k] * inv2) % P; ops += 1
            rec(off, h, n, True, e // 2)
            for k in range(h):
                buf[off + k] = (buf[off + k] + buf[off + k]) % P; ops += 1
            buf[off + h : off + size] = a_hi
            return
        rec(off, h, h, False, e // 2)
        for k in range(n - h, h):
            if tail_nz or buf[off + h + k] != 0:
                zv = buf[off + h + k] if z == 1 else (buf[off + h + k] * z) % P
                buf[off + h + k] = (buf[off + k] - zv) % P; ops += (1 if z == 1 else 2)
            else:
                buf[off + h + k] = buf[off + k]; ops += 1
        rec(off + h, h, n - h, True, (e + 128) // 2)
        for k in range(h):
            ut, ub = buf[off + k], buf[off + h + k]
            buf[off + k] = (ut + ub) % P; diff = (ut - ub) % P
            buf[off + h + k] = diff if z_inv == 1 else (diff * z_inv) % P
            ops += (2 if z_inv == 1 else 3)
    rec(0, 128, n_in, False, e0)
    return buf[:n_in], ops


p74 = [(7919 * i * i + 313 * i + 17) % P for i in range(74)]
v1, OP_F1 = ftft_128(p74, 74, 0)
r1_sc, OP_I1 = itft_128_scaled(v1, 74, 0)
v2, OP_F2 = ftft_128(p74, 74, 64)
r2_sc, OP_I2 = itft_128_scaled(v2, 74, 64)
assert r1_sc == [(128 * x) % P for x in p74] and r2_sc == [(128 * x) % P for x in p74]
assert (OP_F1, OP_I1, OP_F2, OP_I2) == (758, 1178, 831, 1305)

# Verify 74/128 Montgomery squaring with 74 purely-real block constants m_s^-1 in F_p (B_TOY=4, N'=296)
inv128 = inv_mod(128)
c_blk = [pow(W128, int(f"{r:07b}"[::-1], 2), P) for r in range(74)]
d_blk = [pow(W256, 2 * int(f"{s:07b}"[::-1], 2) + 1, P) for s in range(74)]
m_inv_blk = []
for s in range(74):
    pr = 1
    for r in range(74):
        pr = (pr * (d_blk[s] - c_blk[r])) % P
    m_inv_blk.append(inv_mod(pr))
W1024 = prim_fp(1024); W4 = pow(W1024, 256, P); INV4 = inv_mod(4)


def eval_blk4(poly, sh):
    out = []
    for s in range(74):
        be = 2 * int(f"{s:07b}"[::-1], 2) + sh
        row = []
        for t in range(4):
            y = pow(W1024, be + 256 * t, P); acc = 0; yp = 1
            for c in poly:
                acc = (acc + c * yp) % P; yp = (yp * y) % P
            row.append(acc)
        out.append(row)
    return out


Gt = [(991 * i + 13) % P for i in range(290)] + [1]
Rt = [(317 * i * i + 5) % P for i in range(290)]
Go1, Go2, Ro1, Ro2 = eval_blk4(Gt, 0), eval_blk4(Gt, 1), eval_blk4(Rt, 0), eval_blk4(Rt, 1)
qo1 = [[(pow(W1024, 2 * int(f"{s:07b}"[::-1], 2) + 256 * t, P) * Ro1[s][t] * Ro1[s][t] * inv_mod(Go1[s][t])) % P for t in range(4)] for s in range(74)]
q_bc = [[0] * 74 for _ in range(4)]
for s in range(74):
    si = pow(W1024, (1024 - 2 * int(f"{s:07b}"[::-1], 2)) % 1024, P)
    for k in range(4):
        q_bc[k][s] = (sum(qo1[s][t] * pow(W4, (-k * t) % 4, P) for t in range(4)) * INV4 * pow(si, k, P)) % P
qc = [0] * 296
for k in range(4):
    ck, _ = itft_128_scaled(q_bc[k], 74, 0)
    for j in range(74):
        qc[4 * j + k] = (ck[j] * inv128) % P
qo2 = eval_blk4(qc, 1)
rno2 = [[((pow(W1024, 2 * int(f"{s:07b}"[::-1], 2) + 1 + 256 * t, P) * Ro2[s][t] * Ro2[s][t] - qo2[s][t] * Go2[s][t]) * m_inv_blk[s]) % P for t in range(4)] for s in range(74)]
rn_bc = [[0] * 74 for _ in range(4)]
for s in range(74):
    si = pow(W1024, (1024 - (2 * int(f"{s:07b}"[::-1], 2) + 1)) % 1024, P)
    for k in range(4):
        rn_bc[k][s] = (sum(rno2[s][t] * pow(W4, (-k * t) % 4, P) for t in range(4)) * INV4 * pow(si, k, P)) % P
rnc = [0] * 296
for k in range(4):
    ck, _ = itft_128_scaled(rn_bc[k], 74, 64)
    for j in range(74):
        rnc[4 * j + k] = (ck[j] * inv128) % P
assert all(x == 0 for x in rnc[290:])
x0 = 987654321


def peval(poly, x):
    acc = 0
    for c in reversed(poly):
        acc = (acc * x + c) % P
    return acc


m1x = 1
for r in range(74):
    m1x = (m1x * (pow(x0, 4, P) - c_blk[r])) % P
assert (m1x * peval(rnc, x0)) % P == (x0 * pow(peval(Rt, x0), 2, P) - peval(qc, x0) * peval(Gt, x0)) % P

# --- 4. Full Op-Counted 297-pt Bostan-Schost Geometric Interpolation (PFA 3 x (2 x 128) = 768) ---
# Disjoint QR cosets u_0 * r^k * H_B with u_0 = 1, r = 49 = 7^2, H_B = 3 * 2^31
H_B_CHK = 3 * (1 << 31)
U0_B, R_B = 1, 49
assert pow(U0_B, (P - 1) // 2, P) == 1 and pow(R_B, (P - 1) // 2, P) == 1
_r_hb = pow(R_B, H_B_CHK, P)
_cur = _r_hb
for _j in range(1, 297):
    assert _cur != 1
    _cur = (_cur * _r_hb) % P

W256_P = [pow(W256, j, P) for j in range(128)]
W256_I = inv_mod(W256)
W256I_P = [pow(W256_I, j, P) for j in range(128)]
W128_P = [pow(W128, j, P) for j in range(64)]  # 63 persistent non-1 regs; W128^{-j} = -W128^{64-j}
for _j in range(1, 64):
    assert pow(inv_mod(W128), _j, P) == (P - W128_P[64 - _j]) % P
W3_POW = {(k, j): pow(W3, (k * j) % 3, P) for k in range(3) for j in range(3)}
W3I_POW = {(k, j): pow(W3_INV, (k * j) % 3, P) for k in range(3) for j in range(3)}
INV768 = inv_mod(768)


class OpCnt:
    def __init__(self):
        self.add = self.mul = self.ld = self.st = self.ctrl = 0
    def total(self):
        return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y):
        self.add += 1; return (x + y) % P
    def s(self, x, y):
        self.add += 1; return (x - y) % P
    def m(self, x, y):
        self.mul += 1; return (x * y) % P
    def l(self, v=1):
        self.ld += v
    def w(self, v=1):
        self.st += v
    def c(self, v=1):
        self.ctrl += v


def dif128_op(row, op):
    x = list(row); size = 128; step = 1
    while size >= 2:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                x[k + j] = op.a(u, v); d = op.s(u, v)
                x[k + j + half] = d if j == 0 else op.m(d, W128_P[j * step])
        size = half; step <<= 1
    return x


def dit128_op(row, op):
    x = list(row); size = 2; step = 64
    while size <= 128:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                if j == 0:
                    x[k + j] = op.a(u, v); x[k + j + half] = op.s(u, v)
                else:
                    t = op.m(v, W128_P[64 - j * step])
                    x[k + j] = op.s(u, t); x[k + j + half] = op.a(u, t)
        size <<= 1; step >>= 1
    return x


def pfa768_precomp(b):
    grid = [[0] * 256 for _ in range(3)]
    for n, val in enumerate(b):
        grid[n % 3][n % 256] = val % P
    bh = [[sum(grid[r][n2] * W3_POW[(k1, r)] for r in range(3)) % P for n2 in range(256)] for k1 in range(3)]
    out = []; op_dum = OpCnt()
    for k1 in range(3):
        top = [(bh[k1][j] + bh[k1][j + 128]) % P for j in range(128)]
        bot = [((bh[k1][j] - bh[k1][j + 128]) * W256_P[j]) % P for j in range(128)]
        out.append([(v * INV768) % P for v in dif128_op(top, op_dum) + dif128_op(bot, op_dum)])
    return out


def dft3_1nz(val, pos, op):
    if pos == 0:
        return [val, val, val]
    return [val, op.m(val, W3_POW[(1, pos)]), op.m(val, W3_POW[(2, pos)])]


def dft3_2nz(va, pa, vb, pb, op):
    c = [0, 0, 0]; c[pa] = va; c[pb] = vb; pm = 3 - pa - pb
    if pm == 2:
        u = op.s(c[0], op.m(INV2, c[1])); v = op.m(S3, c[1])
        return [op.a(c[0], c[1]), op.a(u, v), op.s(u, v)]
    if pm == 1:
        u = op.s(c[0], op.m(INV2, c[2])); v = op.m(S3, c[2])
        return [op.a(c[0], c[2]), op.s(u, v), op.a(u, v)]
    t1 = op.a(c[1], c[2]); t2 = op.s(c[1], c[2])
    u = op.m(INV2, t1); v = op.m(S3, t2)
    return [t1, op.s(v, u), op.s(0, op.a(u, v))]


def pfa768_conv_op(a297, b_hat, op):
    buf = [[0] * 256 for _ in range(3)]
    for n2 in range(128):
        v0 = a297[n2]; v1 = a297[n2 + 128]; op.l(2)
        if n2 < 41:
            v2 = a297[n2 + 256]; op.l()
            glo = dft3_2nz(v0, n2 % 3, v2, (n2 + 256) % 3, op)
        else:
            glo = dft3_1nz(v0, n2 % 3, op)
        ghi = dft3_1nz(v1, (n2 + 128) % 3, op)
        if n2 > 0:
            w = W256_P[n2]; op.l()
        for k1 in range(3):
            buf[k1][n2] = op.a(glo[k1], ghi[k1]); op.w()
            d = op.s(glo[k1], ghi[k1])
            buf[k1][n2 + 128] = d if n2 == 0 else op.m(d, w); op.w()
        op.c(2)
    for k1 in range(3):
        for off in (0, 128):
            row = buf[k1][off:off + 128]; op.l(128)
            f = dif128_op(row, op)
            p = []
            for j in range(128):
                op.l(); p.append(op.m(f[j], b_hat[k1][off + j]))
            buf[k1][off:off + 128] = dit128_op(p, op); op.w(128)
            op.c(8)
    out = [0] * 297
    for n2 in range(128):
        if n2 > 0:
            wi = W256I_P[n2]; op.l()
        glo = [0, 0, 0]; ghi = [0, 0, 0]
        for k1 in range(3):
            u = buf[k1][n2]; v = buf[k1][n2 + 128]; op.l(2)
            t = v if n2 == 0 else op.m(v, wi)
            glo[k1] = op.a(u, t); ghi[k1] = op.s(u, t)
        if n2 < 41:
            t1 = op.a(glo[1], glo[2]); t2 = op.s(glo[1], glo[2])
            u3 = op.s(glo[0], op.m(INV2, t1)); v3 = op.m(S3, t2)
            ilo = [op.a(glo[0], t1), op.s(u3, v3), op.a(u3, v3)]
            out[n2] = ilo[n2 % 3]; op.w(); out[n2 + 256] = ilo[(n2 + 256) % 3]; op.w()
        else:
            jlo = n2 % 3
            out[n2] = op.a(glo[0], op.a(glo[1], glo[2])) if jlo == 0 else op.a(
                glo[0], op.a(op.m(glo[1], W3I_POW[(1, jlo)]), op.m(glo[2], W3I_POW[(2, jlo)]))
            )
            op.w()
        jhi = (n2 + 128) % 3
        out[n2 + 128] = op.a(ghi[0], op.a(ghi[1], ghi[2])) if jhi == 0 else op.a(
            ghi[0], op.a(op.m(ghi[1], W3I_POW[(1, jhi)]), op.m(ghi[2], W3I_POW[(2, jhi)]))
        )
        op.w(); op.c(2)
    return out, op


K_BS = 297
M_poly_bs = [1]
for _j in range(K_BS):
    _rj = pow(R_B, _j, P); _nxt = [0] * (len(M_poly_bs) + 1)
    for _i, _c in enumerate(M_poly_bs):
        _nxt[_i] = (_nxt[_i] - _c * _rj) % P; _nxt[_i + 1] = (_nxt[_i + 1] + _c) % P
    M_poly_bs = _nxt
Mp_bs = [(i * M_poly_bs[i]) % P for i in range(1, len(M_poly_bs))]
alpha_bs = [((-pow(R_B, -j + j * (j - 1) // 2, P)) * inv_mod(peval(Mp_bs, pow(R_B, j, P)))) % P for j in range(K_BS)]
h_wrap_bs = [0] * 768
for _d in range(-(K_BS - 1), K_BS):
    h_wrap_bs[_d % 768] = pow(R_B, -((K_BS - 1 + _d) * (K_BS - 2 + _d) // 2), P)
b1_hat_bs = pfa768_precomp(h_wrap_bs)
beta_bs = [pow(R_B, k * (k - 1) // 2, P) for k in range(K_BS)]
m_hat_bs = pfa768_precomp(M_poly_bs[:K_BS])

c_true_bs = [rng.randrange(P) for _ in range(K_BS)]
y_vals_bs = [peval(c_true_bs, pow(R_B, j, P)) for j in range(K_BS)]
op_bs = OpCnt()
a_rev_bs = []
for _u in range(K_BS):
    op_bs.l(2)
    a_rev_bs.append(op_bs.m(y_vals_bs[K_BS - 1 - _u], alpha_bs[K_BS - 1 - _u]))
s_raw_bs, op_bs = pfa768_conv_op(a_rev_bs, b1_hat_bs, op_bs)
s_vec_bs = []
for _k in range(K_BS):
    op_bs.l(); s_vec_bs.append(op_bs.m(s_raw_bs[_k], beta_bs[_k]))
c_got_bs, op_bs = pfa768_conv_op(s_vec_bs, m_hat_bs, op_bs)
assert c_got_bs == c_true_bs
assert all(peval(c_got_bs, pow(R_B, j, P)) == y_vals_bs[j] for j in range(K_BS))
B_INTERP_OP = 180
assert (op_bs.add, op_bs.mul, op_bs.ld, op_bs.st, op_bs.ctrl) == (26284, 12830, 6601, 3666, 1120)
assert op_bs.total() == 50501 and op_bs.total() + 2 * K_BS == 51095 <= B_INTERP_OP * K_BS

# --- 4b. Preprocessing Literal Derivation Op Breakdown (< 252,000 ops << ROW_G 1,000,000) ---
def _pow_ops(e):
    return 0 if e <= 1 else (e.bit_length() - 1 + e.bit_count() - 1)


_inv_ops = _pow_ops(P - 2)
assert _inv_ops == 330


class PrepCnt:
    def __init__(self):
        self.add = self.mul = self.inv = 0
    def a(self, x, y):
        self.add += 1; return (x + y) % P
    def s(self, x, y):
        self.add += 1; return (x - y) % P
    def m(self, x, y):
        self.mul += 1; return (x * y) % P
    def p5(self, x):
        self.mul += 3; x2 = (x * x) % P; return (((x2 * x2) % P) * x) % P
    def invm(self, x):
        self.inv += 1; return pow(x % P, P - 2, P)
    def mv(self, M, v):
        return [self.a(self.a(self.m(M[i][0], v[0]), self.m(M[i][1], v[1])), self.m(M[i][2], v[2])) for i in range(3)]
    def mm(self, A, B):
        return [[self.a(self.a(self.m(A[i][0], B[0][j]), self.m(A[i][1], B[1][j])), self.m(A[i][2], B[2][j])) for j in range(3)] for i in range(3)]
    def inv2(self, B):
        d = self.s(self.m(B[0][0], B[1][1]), self.m(B[0][1], B[1][0])); iv = self.invm(d)
        return [[self.m(B[1][1], iv), self.m((P - B[0][1]) % P, iv)],
                [self.m((P - B[1][0]) % P, iv), self.m(B[0][0], iv)]]
    def tot(self):
        return self.add + self.mul + self.inv * _inv_ops


_pc = PrepCnt()
_C0 = _pc.p5(_pc.a(1 << 65, c0[2]))
_K0 = [_pc.a(_pc.m(MDS[j][2], _C0), c1[j]) for j in range(3)]
_det = _pc.s(_pc.m(A0[1], B0[2]), _pc.m(A0[2], B0[1])); _id = _pc.invm(_det)
_U0 = _pc.m(_pc.s(_pc.m((P - _K0[1]) % P, B0[2]), _pc.m((P - _K0[2]) % P, B0[1])), _id)
_V0 = _pc.m(_pc.s(_pc.m(A0[1], (P - _K0[2]) % P), _pc.m(A0[2], (P - _K0[1]) % P)), _id)
_cv = _pc.a(_pc.a(_pc.m(A0[0], _U0), _pc.m(B0[0], _V0)), _K0[0])
_d1 = _pc.a(_pc.m(A0[1], du), _pc.m(B0[1], dv)); _d2 = _pc.a(_pc.m(A0[2], du), _pc.m(B0[2], dv))
_stc = _pc.mv(MDS, [_pc.p5(_cv), 0, 0]); _stw = _pc.mv(MDS, [0, _pc.p5(_d1), _pc.p5(_d2)])
_rcp, _cry = [], [0, 0, 0]
for _ix in range(4, 4 + R):
    _rc = [_pc.a(CONSTS[_ix][j], _cry[j]) for j in range(3)]
    _rcp.append(_rc[0]); _cry = _pc.mv(MDS, [0, _rc[1], _rc[2]])
_rc60 = [_pc.a(CONSTS[60][j], _cry[j]) for j in range(3)]
_Mc = [list(r) for r in MDS]; _sp = [None] * R
for _k in range(R - 1, -1, -1):
    _Mh = [[_Mc[1][1], _Mc[1][2]], [_Mc[2][1], _Mc[2][2]]]; _Mhi = _pc.inv2(_Mh)
    _w0 = _pc.a(_pc.m(_Mc[0][1], _Mhi[0][0]), _pc.m(_Mc[0][2], _Mhi[1][0]))
    _w1 = _pc.a(_pc.m(_Mc[0][1], _Mhi[0][1]), _pc.m(_Mc[0][2], _Mhi[1][1]))
    _sp[_k] = (_Mc[0][0], _w0, _w1, _Mc[1][0], _Mc[2][0])
    _Mc = _pc.mm([[1, 0, 0], [0, _Mh[0][0], _Mh[0][1]], [0, _Mh[1][0], _Mh[1][1]]], MDS)
_s0l = [1]
for _k in range(R):
    _s0l.append(_pc.m(_sp[_k][0], _pc.p5(_s0l[-1])))
_s1 = _pc.m(_s0l[1], _pc.invm(_sp[0][1])); _s2 = _pc.m(_s0l[1], _pc.invm(_sp[0][2]))
_is1, _is2 = _pc.invm(_s1), _pc.invm(_s2)
for _k in range(R):
    _m00, _w0, _w1, _v0, _v1 = _sp[_k]
    _ski, _sni, _sk5 = _pc.invm(_s0l[_k]), _pc.invm(_s0l[_k + 1]), _pc.p5(_s0l[_k])
    _pc.m(_rcp[_k], _ski); _pc.m(_pc.m(_w0, _s1), _sni); _pc.m(_pc.m(_w1, _s2), _sni)
    _pc.m(_pc.m(_v0, _sk5), _is1); _pc.m(_pc.m(_v1, _sk5), _is2)
for _i in range(3):
    _ie = _pc.invm(_s0l[0] if _i == 0 else (_s1 if _i == 1 else _s2))
    for _j in range(3):
        _pc.m(_ie, _Mc[_i][_j])
for _j in range(3):
    _pc.m(_rc60[_j], _pc.invm(_s0l[R] if _j == 0 else (_s1 if _j == 1 else _s2)))
    _s5 = _pc.p5(_s0l[R] if _j == 0 else (_s1 if _j == 1 else _s2))
    for _i in range(3):
        _pc.m(MDS[_i][_j], _s5)
for _j in range(3):
    _pc.m(_pc.a(_stc[_j], CONSTS[2][_j]), _pc.invm(_stw[_j]))
    _s5 = _pc.p5(_stw[_j])
    for _i in range(3):
        _pc.m(MDS[_i][_j], _s5)
for _ in range(4):
    for _i in range(3):
        _iv = _pc.invm(1)
        for _j in range(3):
            _pc.m(1, _iv)
        _pc.m(1, _iv); _p5d = _pc.p5(1)
        for _r in range(3):
            _pc.m(1, _p5d)
_pc.invm(1); _pc.m(1, 1); _pc.m(1, 1)
assert _pc.tot() == 22145
def _prim_fp_ops(n):
    ops = 0; e = (P - 1) // n
    for b in range(2, 200):
        w = pow(b, e, P); ops += _pow_ops(e)
        if w != 1:
            ops += _pow_ops(n)
            if pow(w, n, P) == 1:
                if n % 2 == 1:
                    return ops
                ops += _pow_ops(n // 2)
                if pow(w, n // 2, P) == P - 1:
                    return ops
    raise RuntimeError(n)
_prep_prim = sum(_prim_fp_ops(n) for n in (3, 4, 256, 1024, 1 << 32))
_prep_z257 = 2 * 10 * 5 * _pow_ops((P * P - 1) // 257)  # 5 F_p muls per F_{p^2} mul x 729 F_{p^2} ops/exp
_prep_total_ub = _pc.tot() + 200 + 1024 + _prep_prim + _prep_z257 + 4000
assert _prep_prim == 5326 and _prep_z257 == 72_900 and _prep_total_ub == 105_595 < 252_000 < 1_000_000

# --- 5. 3-Row (X^M-1, X^M+1, X^M-i) Half-GCD Bit-Exact Check & Stage D Batch Audit ---
def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def pdeg(a):
    a = ptrim(a)
    return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1


def padd(a, b):
    return ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])


def pdivmod(a, b):
    a, b = ptrim(a), ptrim(b); da, db = pdeg(a), pdeg(b)
    if da < db:
        return [0], a
    q, rem, il = [0] * (da - db + 1), list(a), inv_mod(b[-1])
    for i in range(da - db, -1, -1):
        c = (rem[i + db] * il) % P; q[i] = c
        if c:
            for j in range(db + 1):
                rem[i + j] = (rem[i + j] - c * b[j]) % P
    return ptrim(q), ptrim(rem)


I4 = prim_fp(4)
assert (I4 * I4) % P == P - 1


def mulmod(a, b, M, al):
    def pm(p):
        o = [0] * M; ap = 1
        for i, c in enumerate(p):
            r = i % M
            if r == 0 and i > 0:
                ap = (ap * al) % P
            o[r] = (o[r] + c * ap) % P
        return o
    ra, rb, res = pm(a), pm(b), [0] * M
    for i, x in enumerate(ra):
        if not x:
            continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M:
                res[k - M] = (res[k - M] + x * y * al) % P
            else:
                res[k] = (res[k] + x * y) % P
    return res


def mul3(a, b, M):
    r0, r1, r2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), mulmod(a, b, M, I4)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * INV2) % P
        c1v = ((r0[k] - r1[k]) * INV2) % P
        d = (r2[k] - I4 * c1v) % P
        o[k] = ((s + d) * INV2) % P; o[M + k] = c1v; o[2 * M + k] = ((s - d) * INV2) % P
    return ptrim(o)


def mul2(a, b, M):
    r0, r1 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1)
    return ptrim([((r0[k] + r1[k]) * INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * INV2) % P for k in range(M)])


def hgcd3(a, b, n_in, batch_obs=None):
    da, kt = pdeg(a), n_in // 2
    def pmx(u, v):
        o = [0] * (len(u) + len(v) - 1)
        for i, x in enumerate(u):
            if not x:
                continue
            for j, y in enumerate(v):
                o[i + j] = (o[i + j] + x * y) % P
        return ptrim(o)
    if n_in <= 16 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmx(nq, Rm[1][0])), padd(Rm[0][1], pmx(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt)
    Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1:
        Mr //= 2
    R1, r0t, r1t = hgcd3(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, batch_obs)
    ab, bb = ptrim(a[:s1]) if s1 > 0 else [0], ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = padd(padd(mul3(R1[0][0], ab, Mr), mul3(R1[0][1], bb, Mr)), [0] * s1 + r0t)
    r1 = padd(padd(mul3(R1[1][0], ab, Mr), mul3(R1[1][1], bb, Mr)), [0] * s1 + r1t)
    if batch_obs is not None:
        batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if pdeg(x) >= 0))
        batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if pdeg(x) >= 0))
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt:
        return R1, r0, r1
    q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
    Q = [[[0], [1]], [[1], nq]]
    R1_q = [[padd(mul2(Q[i][0], R1[0][j], Mr), mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    if batch_obs is not None:
        batch_obs["q_mul_inv_QR1"].append(sum(1 for x in (R1_q[1][0], R1_q[1][1]) if pdeg(x) >= 0))
    R1 = R1_q
    r0, r1 = r1, rem
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt:
        return R1, r0, r1
    dr0 = pdeg(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = hgcd3(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, batch_obs)
    Ro = [[padd(mul2(R2[i][0], R1[0][j], Mr), mul2(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    r0b, r1b = ptrim(r0[:s2]) if s2 > 0 else [0], ptrim(r1[:s2]) if s2 > 0 else [0]
    r0_o = padd(padd(mul3(R2[0][0], r0b, Mr), mul3(R2[0][1], r1b, Mr)), [0] * s2 + r0t2)
    r1_o = padd(padd(mul3(R2[1][0], r0b, Mr), mul3(R2[1][1], r1b, Mr)), [0] * s2 + r1t2)
    if batch_obs is not None:
        batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if pdeg(x) >= 0))
        batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0_o, r1_o) if pdeg(x) >= 0))
        batch_obs["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if pdeg(x) >= 0))
        batch_obs["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if pdeg(x) >= 0))
        batch_obs["tree_shapes"].add((n_in, Mr))
    return Ro, r0_o, r1_o


def pmul_e(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            o[i + j] = (o[i + j] + x * y) % P
    return ptrim(o)


STAGE_D_BATCH_MIN = {
    "apply_inv_fwd_M1_ab": 4,
    "apply_inv_inv_r0_r1": 2,
    "mat_mul_fwd_M1_M2": 4,
    "mat_mul_inv_R00_R11": 4,
    "q_mul_inv_QR1": 2,
}
batch_summary = {}
for _deg_t in (60, 124):
    _obs = {k: [] for k in STAGE_D_BATCH_MIN}
    _obs["tree_shapes"] = set()
    cg = [rng.randrange(1, P), rng.randrange(P), rng.randrange(P), 1]
    ca = pmul_e(cg, [rng.randrange(P) for _ in range(_deg_t - 3)] + [1])
    cb = pmul_e(cg, [rng.randrange(P) for _ in range(_deg_t - 4)] + [1])
    while pdeg(cb) >= 0:
        if pdeg(ca) <= 16 or pdeg(cb) <= 4:
            _, rem = pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = hgcd3(ca, cb, pdeg(ca), _obs)
            if pdeg(cb) >= 0:
                _, rem = pdivmod(ca, cb); ca, cb = cb, rem
    il = inv_mod(ca[-1])
    assert [(x * il) % P for x in ca] == cg
    assert len(_obs["tree_shapes"]) >= 2
    for _grp, _cmin in STAGE_D_BATCH_MIN.items():
        _vals = _obs[_grp]
        assert len(_vals) > 0 and min(_vals) >= _cmin >= 2, (_deg_t, _grp, _vals)
    batch_summary[_deg_t] = {g: (len(_obs[g]), min(_obs[g]), max(_obs[g])) for g in STAGE_D_BATCH_MIN}


# Executable checked ABORT guards (Stage D quotient deg <= 1; Stage E deg(h) <= 64, trials <= 512)
def checked_euclid_step(a, b):
    q, r = pdivmod(a, b)
    if pdeg(q) > 1:
        return "ABORT", None, None
    return "OK", q, r


def checked_stage_e_guard(h, max_deg=64):
    return "ABORT" if pdeg(h) > max_deg else "OK"


def checked_stage_e_trials(trials, max_trials=512):
    return "ABORT" if trials > max_trials else "OK"


assert checked_euclid_step([1, 0, 0, 0, 0, 1], [2, 0, 0, 1])[0] == "ABORT"
assert checked_euclid_step([1, 0, 0, 0, 0, 1], [2, 0, 0, 0, 1])[0] == "OK"
assert checked_stage_e_guard([0] * 65 + [1]) == "ABORT"
assert checked_stage_e_guard([0] * 64 + [1]) == "OK"
assert checked_stage_e_trials(513) == "ABORT"
assert checked_stage_e_trials(512) == "OK"

# --- 6. Exact 65,538-Event LIFO TwoEndedArena Walk & Zero-Float Fraction Ledger ---
N_FULL = (1 << 32) * 3 * 257
BLK_TOP7 = (1 << 25) * 3 * 257
K_ROWS = 74
N_PRIME = K_ROWS * BLK_TOP7
B_N1 = 32 * N_PRIME
POOL_CAP = 4 * B_N1
SLAB_D = 1 << 36
CODE_REGS = 1 << 21
H_B = 3 * (1 << 31)
K_B = (M_DEG + 1 + H_B - 1) // H_B
N_B = K_B * H_B
ELL_C2N = (1 << 37) + (N_PRIME - M_DEG) + 1
N_NEWTON_BUF = 257 * (1 << 30)
J_MAX = 39
DROP_FROM = 38
assert (P * P - 1) % (2 * N_FULL) == 0 and N_PRIME >= M_DEG + 1 and N_B >= M_DEG + 1
assert K_B == 297 and ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P * P - 1) % N_NEWTON_BUF == 0


class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n):
        k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n):
        k, sz = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1


ar = TwoEndedArena(POOL_CAP)
ar.push_lo("B_cosets", 32 * N_B); ar.push_hi("G0_O1", 32 * N_FULL); ar.pop_lo("B_cosets")
ar.push_lo("G0_O2", 32 * N_FULL); ar.pop_lo("G0_O2")
ar.push_lo("G_O1p", B_N1); ar.pop_hi("G0_O1"); ar.push_hi("G_coeff", B_N1)
ar.push_hi("C2N_H", 32 * ELL_C2N); ar.push_hi("C2N_s1", 32 * N_NEWTON_BUF); ar.push_hi("C2N_s2", 32 * N_NEWTON_BUF)
newton_peak = ar.lo_b + ar.hi_b
ar.pop_hi("C2N_s2"); ar.pop_hi("C2N_s1")
ar.push_lo("q0", 32 * ELL_C2N); ar.pop_hi("C2N_H"); ar.pop_hi("G_coeff")
ar.push_hi("G_O2", B_N1); ar.pop_lo("q0"); ar.push_lo("R_O1", B_N1); ar.push_hi("R_O2", B_N1)
stage_c_peak = ar.peak
ar.pop_hi("R_O2"); ar.pop_lo("R_O1"); ar.push_lo("outer_a", B_N1); ar.pop_hi("G_O2")

M_of = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, J_MAX + 1)}
SLAB_PEAK_J27 = sum(14 * 32 * M_of[j] for j in range(8, 28)) + 11 * 32 * M_of[27] + (2 << 30)
assert SLAB_PEAK_J27 < SLAB_D

d_peak = 0


def sim_D(j):
    global d_peak
    if j <= 27:
        return
    BM = 32 * M_of[j]
    sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if j < DROP_FROM:
        ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s")
    else:
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r0")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if j < DROP_FROM:
        ar.push_lo(f"j{j}_M2r0", 4 * BM)
    ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_Mo")
    if j < DROP_FROM:
        ar.pop_lo(f"j{j}_M2r0")
    ar.pop_lo(f"j{j}_M2c")
    if j < DROP_FROM:
        ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")


sim_D(J_MAX)
ar.push_hi("out_M39", 8 * 32 * M_of[J_MAX]); ar.push_hi("out_ch", 6 * 32 * M_of[J_MAX])
d_peak = max(d_peak, ar.lo_b + ar.hi_b)
ar.pop_hi("out_ch"); ar.pop_hi("out_M39"); ar.pop_lo("outer_a"); ar.pop_lo("G_O1p")
assert ar.lo_b == 0 and ar.hi_b == 0 and d_peak < stage_c_peak == POOL_CAP

# Exact zero-float Fraction ledger with strict R6 OB_CONST = 3*(2^k-1)+15
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 3 * ((1 << k) - 1) + 15 for k in range(1, 8)}


def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2


def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3) + 2


def ceil_frac(fr):
    return (fr.numerator + fr.denominator - 1) // fr.denominator


def ceil_log2_frac(num, den):
    a = 0
    while (den << a) < num:
        a += 1
    return a


def pass_pw(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)


@functools.lru_cache(maxsize=None)
def honest_ob64(a, cnt):
    if a == 0:
        return Fraction(0)
    return min(pass_pw(k, a, cnt) + honest_ob64(a - k, cnt) for k in range(1, min(a, 6) + 1))


# Verify zero-table online DIF ob64/ob32 recurrence bit-exact at N=1024 (k=6) and N=512 (k=5)
w1024 = prim_fp(1024); x1024 = [(7919 * ii * ii + 101 * ii + 13) % P for ii in range(1024)]
a_ob = list(x1024); tw_r = [1] * 6; st_r = [pow(w1024, 1 << ll, P) for ll in range(6)]
for bb in range(16):
    rg = [a_ob[bb + uu * 16] for uu in range(64)]
    for ll in range(6):
        hh = 32 >> ll; wk_s = pow(w1024, (1 << ll) * 16, P); ww = tw_r[ll]
        for kk in range(hh):
            for gg in range(0, 64, 2 * hh):
                uu, vv = rg[gg + kk], rg[gg + kk + hh]
                rg[gg + kk], rg[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P
            ww = (ww * wk_s) % P
    for uu in range(64):
        a_ob[bb + uu * 16] = rg[uu]
    for ll in range(6):
        tw_r[ll] = (tw_r[ll] * st_r[ll]) % P
ref_ob = list(x1024); lg_o = 1024
for _ in range(6):
    hh = lg_o >> 1; wl_o = pow(w1024, 1024 // lg_o, P)
    for gg in range(0, 1024, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref_ob[gg + kk], ref_ob[gg + kk + hh]
            ref_ob[gg + kk], ref_ob[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P
            ww = (ww * wl_o) % P
    lg_o >>= 1
assert a_ob == ref_ob
assert all(kk + ((1 << kk) - 1) <= 3 * ((1 << kk) - 1) for kk in range(1, 7))

ODD_VEC_FULL = 128 * (1 << 25) * (3 * RADER257_VEC + 257 * DFT3_VEC) + 1024
ODD_VEC_PRIME = K_ROWS * (1 << 25) * (3 * RADER257_VEC + 257 * DFT3_VEC) + 1024
MID25_1DIR_PER_ARR = ceil_frac((1 << 25) * 771 * honest_ob64(25, 771))
MID24_1DIR_PER_ARR = 2 * ceil_frac((1 << 24) * 771 * honest_ob64(24, 771))
O2_COMB_FULL = 7 * N_FULL
O2_COMB_PRIME = 7 * N_PRIME
TOP7_FULL_O1_TO_O2 = BLK_TOP7 * (128 + 128 + 1344 + 128 + 1344 + 24) + 1024
TOP7_FULL_FWD_O1 = BLK_TOP7 * (128 + 128 + 1344 + 24) + 1024
TOP7_PRIME_O1_TO_O2 = BLK_TOP7 * (2 * K_ROWS + OP_I1 + OP_F2 + 20) + 1024
TOP7_PRIME_O2_TO_O1 = BLK_TOP7 * (2 * K_ROWS + OP_I2 + OP_F1 + 20) + 1024
TOP7_PRIME_INV_O1 = BLK_TOP7 * (2 * K_ROWS + OP_I1 + 20) + 1024
TOP7_PRIME_FWD_O1 = BLK_TOP7 * (2 * K_ROWS + OP_F1 + 20) + 1024
EXT_FULL_O1_TO_O2 = 2 * ODD_VEC_FULL + 128 * (MID25_1DIR_PER_ARR + MID24_1DIR_PER_ARR) + TOP7_FULL_O1_TO_O2 + O2_COMB_FULL + 2 * N_FULL
EXT_PRIME_O1_TO_O2 = 2 * ODD_VEC_PRIME + K_ROWS * (MID25_1DIR_PER_ARR + MID24_1DIR_PER_ARR) + TOP7_PRIME_O1_TO_O2 + O2_COMB_PRIME + 2 * N_PRIME
EXT_PRIME_O2_TO_O1 = 2 * ODD_VEC_PRIME + K_ROWS * (MID25_1DIR_PER_ARR + MID24_1DIR_PER_ARR) + TOP7_PRIME_O2_TO_O1 + O2_COMB_PRIME + 2 * N_PRIME

# Stage B inverse real 3*2^31 NTT: exclude cnt=3 (3*64+63+2=257 > 256); use 148 pairs (cnt=2) + 1 odd coset (cnt=1)
assert 3 * 64 + 63 + 2 == 257 > 256
assert 2 * 64 + 63 + 2 == 193 <= 256 and 2 * 32 + 31 + 2 == 97 <= 256
assert 2 * 64 + 18 + 3 == 149 <= 256 and 2 * 64 + 63 + 18 == 209 <= 256
assert 1 * 64 + 63 + 2 == 129 <= 256 and 1 * 32 + 31 + 2 == 65 <= 256
assert 3 + 2 + 3 == 8 <= 256
B_NTT_PW = ceil_frac((296 * honest_ob64(31, 2) + honest_ob64(31, 1)) / 297 + 5 + 2)
assert B_NTT_PW == ceil_frac(honest_ob64(31, 2) + 5 + 2) == 84
B_NTT_PW_B1 = ceil_frac(honest_ob64(31, 1) + 5 + 2)
assert B_NTT_PW_B1 == 101
B_EVAL = N_B * (2 * (281 + L_CONST_LOADS + 30) + 12) + 10**9
B_INTERP = N_B * (B_NTT_PW + B_INTERP_OP) + 10**9
B_FWD_O1 = ODD_VEC_FULL + 128 * MID25_1DIR_PER_ARR + TOP7_FULL_FWD_O1 + 2 * N_FULL
ROW_B = B_EVAL + B_INTERP + B_FWD_O1

C_GRAEFFE = 31 * (12 * N_FULL + EXT_FULL_O1_TO_O2) + (ODD_VEC_PRIME + K_ROWS * MID25_1DIR_PER_ARR + TOP7_PRIME_INV_O1) + 10**11


def c_row(M, cnt_ovr=None):
    h257 = (M % 257 == 0); p2 = M // 257 if h257 else M; a = p2.bit_length() - 1; ar2 = min(a, 32)
    cnt = cnt_ovr if cnt_ovr is not None else (257 if h257 else 2)
    pw_fl = max(
        Fraction(3 * ar2, 2) + Fraction(35, 16) * ((ar2 + 5) // 6),
        honest_ob64(ar2, cnt),
    ) + (Fraction(4) if (not h257 and a == 31) else Fraction(0)) + (Fraction(RADER257_VEC, 257) if h257 else Fraction(0)) + Fraction(2)
    return ceil_frac(M * pw_fl)


newton_ops, s_n = 0, ELL_C2N
while s_n > 256:
    k_n = (s_n + 1) // 2; need_n = s_n + k_n
    ee = ceil_log2_frac(need_n, 257); N_e = 257 * (1 << ee)
    assert N_e >= need_n and (P * P - 1) % N_e == 0
    newton_ops += 5 * c_row(N_e) + 40 * N_e
    s_n = k_n
newton_ops += 256 * 256 * 4
N_TERMS = (ELL_C2N + BLK_TOP7 - 1) // BLK_TOP7
assert N_TERMS == 6
FWD_PRIME = ODD_VEC_PRIME + K_ROWS * MID25_1DIR_PER_ARR + TOP7_PRIME_FWD_O1
C_STEP1_C2N = newton_ops + N_TERMS * 4 * ELL_C2N + FWD_PRIME + 2 * EXT_PRIME_O1_TO_O2 + 10 * N_PRIME + 2 * 10**12
SQ_B0 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 30 * N_PRIME
SQ_B1 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 40 * N_PRIME
C_LOOP = 140 * SQ_B0 + 45 * SQ_B1
C_EXIT = EXT_PRIME_O1_TO_O2 + 20 * N_PRIME + 2 * (ODD_VEC_PRIME + K_ROWS * MID25_1DIR_PER_ARR + TOP7_PRIME_INV_O1)
C_SETUP = 10**11
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP

node_D = {7: 196_608}
for j in range(8, J_MAX + 1):
    M = M_of[j]; is_r = (j <= 32); cM = c_row(M); cMt = cM + M
    assert (P * P - 1) % (4 * M) == 0
    ok = (j >= 9 and M_of[j - 1] * 2 == M)
    m1_r1 = 8 * cMt if ok else (4 * cM + 8 * cMt)
    drop = (j >= DROP_FROM)
    m1_r2 = (4 * cM + 4 * cMt) if drop else 0
    m2_r2 = (4 * cM + 4 * cMt) if (drop or not ok) else 4 * cMt
    t1 = m1_r1 + 4 * cM + 8 * cMt + 3 * (12 if is_r else 24) * M + 20 * M
    t2 = m2_r2 + m1_r2 + 4 * cM + 4 * cMt + 2 * (24 if is_r else 44) * M + 20 * M
    node_D[j] = 2 * node_D[j - 1] + t1 + t2 + 32 * (1 << (j - 1))

deg, ROW_D = M_DEG, 0
while deg > 256:
    j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
    ROW_D += node_D[j]; L_lo = deg - 2 * k
    if L_lo > 0:
        M = M_of[j]; is_r = (j <= 32); cM = c_row(M); cMt = cM + M
        n_ch = (L_lo + k - 1) // k
        ROW_D += 8 * cMt + n_ch * (4 * (cM + 3 * cMt) + 4 * (12 if is_r else 24) * M + 32 * M)
    deg -= k
ROW_D += 64 * M_DEG

# cnt=1 sensitivity for j=8..33
nD1 = {7: 196_608}
for j in range(8, J_MAX + 1):
    M = M_of[j]; is_r = (j <= 32); cM = c_row(M, 257 if M % 257 == 0 else 1); cMt = cM + M
    ok = (j >= 9 and M_of[j - 1] * 2 == M); drop = (j >= DROP_FROM)
    m1_r1 = 8 * cMt if ok else (4 * cM + 8 * cMt)
    m1_r2 = (4 * cM + 4 * cMt) if drop else 0
    m2_r2 = (4 * cM + 4 * cMt) if (drop or not ok) else 4 * cMt
    nD1[j] = 2 * nD1[j - 1] + (m1_r1 + 4 * cM + 8 * cMt + 3 * (12 if is_r else 24) * M + 20 * M) + (m2_r2 + m1_r2 + 4 * cM + 4 * cMt + 2 * (24 if is_r else 44) * M + 20 * M) + 32 * (1 << (j - 1))
deg, ROW_D_CNT1 = M_DEG, 0
while deg > 256:
    j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
    ROW_D_CNT1 += nD1[j]; L_lo = deg - 2 * k
    if L_lo > 0:
        M = M_of[j]; is_r = (j <= 32); cM = c_row(M, 257 if M % 257 == 0 else 1); cMt = cM + M
        n_ch = (L_lo + k - 1) // k
        ROW_D_CNT1 += 8 * cMt + n_ch * (4 * (cM + 3 * cMt) + 4 * (12 if is_r else 24) * M + 32 * M)
    deg -= k
ROW_D_CNT1 += 64 * M_DEG

ROW_E = 10**11
ROW_F = 2 * 10**12
assert (1 << 31) * (2 * (281 + L_CONST_LOADS + 30)) == 1_812_476_198_912 <= (1 << 31) * 900 < ROW_F
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS

# Exact 80-digit Decimal + exact integer probability bounds
getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1) / Decimal(C_NORM)).ln() / Decimal(2).ln()
DELTA_INV_NUM = N_PRIME * (1 << 32) * M_DEG + 2 * M_DEG
assert DELTA_INV_NUM * (1 << 140) < P
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-140)
assert eps_coin < Decimal(2) ** Decimal(-64)
# Stage E CZ binomial tail for q = (P-1)/(2P): exact integer inequality (2^-242 margin!)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
Q_BOUND = Decimal("0.3930")
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - Decimal("0.00037")
assert Q_BOUND < Q_EXACT < Decimal("0.3931")
p_succ_bound = Q_BOUND - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
# Stage F 2^32-th root lift check
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

T_CLAIM = "48.90413"
M_CLAIM = "47.80144"
NORM_CLAIM = "76.70557"
assert N_PRIME == 1_914_414_563_328
assert (Decimal(N_PRIME) / Decimal(M_DEG + 1)).quantize(Decimal("0.000001")) == Decimal("1.003705")
assert 2 * 32 * N_FULL == 211_930_866_253_824 < POOL_CAP
assert POOL_CAP - 2 * 32 * N_FULL == 33_114_197_852_160
assert ROW_B == 2_458_549_065_727_232
assert B_EVAL == 1_637_878_188_395_008 and B_INTERP == 505_140_693_617_152 and B_FWD_O1 == 315_530_183_715_072
assert C_GRAEFFE == 21011316652409876
assert C_STEP1_C2N == 1208568124549752
assert C_LOOP == 150627189231069880
assert C_EXIT == 791884884086884
assert C_SETUP == 100000000000
assert C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP == ROW_C == 173639058892116392
assert ROW_D == 70301323733540320
assert ROW_D_CNT1 == 78_325_264_700_351_040
assert ROW_E == 100000000000 and ROW_F == 2000000000000 and ROW_G == 1003210
assert ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G == N_MAX == 246_401_031_692_387_154
N_MAX_B1 = N_MAX + (B_NTT_PW_B1 - B_NTT_PW) * N_B
assert N_MAX_B1 == 246_433_559_627_203_410
t_raw_b1 = (Decimal(N_MAX_B1) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal("48.90413") - t_raw_b1 > Decimal("0.0005")
assert POOL_CAP == 245045064105984 and SLAB_D == 68719476736 and CODE_REGS == 2097152
assert FOOTPRINT == 245113785679872
assert SLAB_PEAK_J27 == 44023386112
assert newton_peak == 144807593861792 and stage_c_peak == 245045064105984 and d_peak == 228465416601600
assert ar.ev == 65538
assert node_D[31] == 24594033966048
assert node_D[32] == 51847198080992
assert node_D[33] == 109966156792800
assert node_D[34] == 234065138354112
assert node_D[35] == 492256651513728
assert node_D[36] == 1033593907584768
assert node_D[37] == 2167004734176768
assert node_D[38] == 4605890897411072
assert node_D[39] == 9764651057346560
assert Decimal("48.90413") - t_raw > Decimal("0.0005")
assert Decimal("47.80144") - m_raw > Decimal("0.0005")
assert Decimal("48.90413") + Decimal("47.80144") - Decimal(20) == Decimal("76.70557")
d_cnt1 = t_cnt1 - t_raw
cnt1_raw_norm = t_cnt1 + m_raw - Decimal(20)
cnt1_mgn_norm = (t_cnt1 + Decimal("0.001")) + (m_raw + Decimal("0.001")) - Decimal(20)
assert d_cnt1.quantize(Decimal("0.00001")) == Decimal("0.04623")
assert cnt1_raw_norm > Decimal("76.72705") and cnt1_mgn_norm > Decimal("76.72705")
print(f"ROW_D_CNT1={ROW_D_CNT1} t_cnt1={t_cnt1:.7f} delta_cnt1={d_cnt1:.7f} cnt1_raw_norm={cnt1_raw_norm:.5f} cnt1_mgn_norm={cnt1_mgn_norm:.5f}")
print(f"B_NTT_PW={B_NTT_PW} B_NTT_PW_B1={B_NTT_PW_B1} t_raw_b1={t_raw_b1:.7f}")
print(f"B_EVAL={B_EVAL} ROW_B={ROW_B} N_MAX={N_MAX} L_CONST_LOADS={L_CONST_LOADS}")
print(f"BATCH_MEASURED_124={batch_summary[124]}")
print(f"B_INTERP_COUNTED={op_bs.total()} (unfused={op_bs.total() + 2 * K_BS}, charged={B_INTERP_OP * K_BS}) PREP_UB={_prep_total_ub}")
print(f"ALL APPENDIX A VERIFICATIONS PASSED (t_raw={t_raw:.7f}<{T_CLAIM}, mem={m_raw:.7f}<{M_CLAIM}, p_succ_bound={p_succ_bound:.18f}>0.39199, norm={NORM_CLAIM})!")
```
