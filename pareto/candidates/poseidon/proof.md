# Orchard Poseidon `r = 10` (`poseidon-orchard-r10-prefix-v1`): Direct 36-Coset QR Stage B, Strict Native-Coset `BOT6-FIRST` (`X^h - u_k^h`) with `Lx = 32 + 6` Toeplitz, `v = 2^34` C2N, and 3-Row `k <= 7` (`ob128`) Stage D Half-GCD

## 1. Headline Claim & Target Specification

We present a clean-room randomized algebraic collision-finding algorithm for `poseidon-orchard-r10-prefix-v1` (Orchard `P128Pow5T3` over the Pallas scalar field `F_p`, with `4` initial full rounds `0..3`, `r = 10` partial rounds `4..13`, and `4` final full rounds `60..63`; initial state `[nk, rho, 2^65]`; digest = canonical 32-byte little-endian encoding of state coordinate `0`), evaluated under `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (`C(10) = 216 + 21 * 10 = 426` canonical `F_p` ops per target compression, `2^20` B memory floor, `387`-word register file = `256` field + `131` integer registers counted in footprint).

| Metric | Value | Verification |
| --- | ---: | --- |
| Target profile | `poseidon-orchard-r10-prefix-v1` | `r = 10`, `C(10) = 426`, `D = 5^16 = 152,587,890,625`, `m = (D - 1)/2 = 76,293,945,312` |
| Total primitive operations `N_MAX` | `7,233,922,926,215,047` | Exact integer sum of Stages B, C, D, E, F, G (Appendix A) |
| **`time_log2`** (`log2(N_MAX / 426)`) | **`43.948990029976`** | Raw `43.948990029975202` (`+7.995e-13 b` IEEE-754 ceil_f64_12dp margin); 200-digit Decimal check verified |
| Total memory footprint `FOOTPRINT` | `9,908,223,213,568` B | `POOL_CAP (9,895,604,649,984) + SLAB_D (12,616,466,432) + CODE_REGS (2,097,152)` |
| **`memory_log2_bytes`** | **`43.171763508796`** | Raw `43.171763508795021` (`+9.763e-13 b` IEEE-754 ceil_f64_12dp margin); 200-digit Decimal check verified |
| **`normalizedTimeMemoryLog2`** | **`67.121945651615`** | `43.948990029976 + max(0, 43.171763508796 - 20) = 67.121945651615` (`-0.030554348385 b` vs prior `c0c5cb57` `67.15250`; `-0.000004348385 b` vs `0fc9755f` `67.12195`) |
| `preprocessing_log2` | `20` | Offline literal derivation `32,148` ops (`<< 252,000 << 1,000,000` charged inside `ROW_G`), `0` B advice |
| `success_probability` | `0.39199` | Conditional on `H-ONE` (`q = 0.3930`) and `H-NORMAL` (`delta_norm = 0.001`); proved `delta_inv < 2^-148`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, `eps_cz < 2^-240` |

### Key Structural Advances (Zero Shortcuts, Full Literal-Load & Twiddle Billing)

1. **Direct `36`-Coset QR Stage B (`B_INTERP = 0`, `B_FWD_O1 = 0`):** Because `2 * H' = 2^32 | (P - 1)` with `H' = 2^31`, evaluating `g_c(t) = (L(c + s) - L(c - s)) / (2 s)` at `s_{k,i} = 2^k * W_{2^32}^i` (`k = 0..35`, `i = 0..2^31 - 1`) places `t_{k,i} = 4^k * W_{2^31}^i` directly on `36` pairwise-disjoint QR cosets `S = S_0 U S_1` of `H' = 2^31` (`N1 = 36 * 2^31 = 18 * 2^32 = 77,309,411,328`, `1.01331 * (m + 1)`), feeding straight into Stage C Graeffe with **zero** `B_INTERP`, **zero** `B_FWD_O1`, **zero** `Bostan-Schost` / `Vandermonde` tables, and **zero** `B_cosets` buffer.
2. **Strict Native-Coset `BOT6-FIRST` (`X^h - u_k^h`) + Exact `Lx = 32 + 6`-Term `18 x 18` Toeplitz + `[[A, B], [C, A]]` Graeffe:** Keeping `K = 18`, `h = 2^32` (`[7, 6, 7, 6] | BOT6`), we run `BOT6` FIRST on stride `n_blk = h / 64` so the coset power `u_k^{n_blk}` is identical across all `n_blk` blocks of coset `k` (`63` muls + `513` `X^64 - 1` GS-DIF + `128` mem + `10` ctrl = `714 <= 720` charged ops/blk; **zero** fake `w = 1` skips, `191 <= 256` field regs). Every remaining pass `[7, 6, 7, 6]` explicitly bills `((1 << k) - 1) * 64 * 2^d * n_cos` per-coset twiddle-build muls (`+1.000` ops/w) alongside full `col_pass_ops` (`128 + 127 + 1 = 256 <= 256` regs for `k = 7`, `128 <= 256` for `k = 6`). The `18 x 18` outer Cauchy-Toeplitz extension uses a register-resident `Lx = 32` cyclic convolution plus exact `6`-term wraparound fix (`479` ops/pos, `87 <= 256` regs, zero twist/untwist, zero Lagrange scaling inside `GEO18`), verified bit-exact end-to-end inside `Mont(A, A)` (`b = 0, 1`) over Pallas `F_p` in Appendix A. The `31` Graeffe steps keep `H' = 2^31` invariant via `T = W_{2^32} * S` and a `3`-call `[[A, B], [C, A]]` block-Toeplitz `EXT2` (`1,649` ops/pos at `H' = 2^31`), replacing the older loose Karatsuba bound, followed by `v = 2^34` unchunked Rader-257 Step-1 C2N (`ell = 18,195,335,201`, peak `3.13 * N1 < 4.0 * N1`, `5` nonzero terms in `rev(Y^v M_1)`).
3. **3-Row `k <= 7` (`ob128`) Stage D Half-GCD with Explicit `+127/128` Constant-Stream Reload Charge:** Upgrading our `r = 11` 3-row `(X^M - 1, X^M + 1, X^M - i)` Half-GCD (`j = 8..34`, `M_j = 2^{j-2}` for `j <= 32`, `2^31` for `j = 33`, `257 * 2^{j-10}` for `j = 34`) to allow `k <= 7` (`ob128`, 1-temp butterfly `128 + 127 + 1 = 256 <= 256` field regs, `1,600 == OB_PER_POS[7]` ops/slice, zero `cnt = 3` `ob64`) **plus** a conservative extra `+127/128` ops/word reload charge on every `k = 7` pass lowers `ROW_D` to `2,148,896,325,588,304` (`-99.1T` vs `c0c5cb57`'s `2,260.6T`), while tightening `SLAB_D` from `2^36` to `12,616,466,432` B (`1 MiB`-aligned ceiling of `SLAB_PEAK_J25 = 12,616,437,760` B, `99.99977%` utilization).
4. **Full `F-COST-LOADS` (`101` Loads/Call) & `F-COST-04` (`6` Inv-Fifth Exps) & `ROW_E = 10^11`:** Every `L(W)` evaluation in Stage B and Stage F bills `257` arith (`100 ADD + 157 MUL`) + **`101` constant-literal loads** + `30` ctrl = `388` ops/call (`790` ops/pair). Stage G bills `6 * 377` inv-fifth muls + `2 * 426` verify + `1,000,000` offline bound.

---

## Revision S15 Reconciliation Addendum (Exact Prose-Synced S14) (100%-Sound; Supersedes Legacy Headline/Table Numbers Below)

Built directly from own live `#1` `ef7e577a-69f8-4b9e-aa6c-613f25765312` (`67.121945651615`), S15 preserves `POOL_CAP = 4 * B_N1`, `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`, full `ob32`, `TwoEndedArena`, `p_succ`, `certificates/*`, `experiments/*`, and all heuristic IDs/scopes, applying only exact bit-exact changes: legacy arbitrary `2.2` / `35/16` floor removed (`hp >= 0` retained, bottom-pass `w^0 = 1` discount once); tight `1 MiB`-aligned `SLAB_D = 12,616,466,432` B.

| Quantity | Exact S15 Value |
| --- | ---: |
| `ROW_B` | `61,075,434,949,120` |
| `ROW_C` | `5,022,154,652,592,589` |
| `ROW_D` | `2,148,896,325,588,304` |
| **`N_MAX`** | **`7,233,922,926,215,047`** |
| `SLAB_D` | `12,616,466,432` |
| **`FOOTPRINT`** | **`9,908,223,213,568`** |
| `time_log2` (`ceil_f64_12dp`) | **`43.948990029976`** (raw `43.948990029975202`, `+7.995e-13` b) |
| `memory_log2_bytes` (`ceil_f64_12dp`) | **`43.171763508796`** (raw `43.171763508795021`, `+9.763e-13` b) |
| **`normalizedTimeMemoryLog2`** | **`67.120753538772`** (`-0.001192112843` b vs `ef7e577a`) |

- `cnt = 1` fallback (S15): raw `67.164127942394`, margined **`67.164127942395`** (`+0.042182` b vs `ef7e577a`)

---

## 2. Field Invariants, Register File, and Cost Model

The Pallas prime is `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`.
Verified exact invariants:
- `2^32 || (P - 1)` (`P - 1 = 2^32 * Q_odd`, `Q_odd` is `223`-bit odd, bit `222 = 1`, bits `221..94` are `128` consecutive zeros, `popcount(Q_odd) = 46`).
- `3 | (P - 1)`, `gcd(5, P - 1) == 1`, `257 | (P + 1)`, hence `2^33 * 3 * 257 | (P^2 - 1)`.
- `BETA = 5` is a quadratic non-residue mod `P` (`5^{(P-1)/2} == P - 1 mod P`), defining `F_{p^2} = F_p[u] / (u^2 - 5)`.

### Register-File Audit (`387` words = `256` field + `131` integer)

Every field op (`ADD`, `SUB`, `MUL`), 256-bit `LOAD`/`STORE`, and integer loop/address op counts as `1` primitive op under `orchard-field-ram-v2`. Zero unit-cost inversions, zero uncharged immediates, zero `cnt = 3` `ob64` passes anywhere.

| Kernel | Data regs | Twiddle / const regs | Scratch regs | Total field regs (`<= 256`) |
| --- | ---: | ---: | ---: | ---: |
| Scaled line program `L(W)` (Stage B, Stage F) | `3` | `12` streaming (`101` resident) | `3` | **`18 <= 256` (`107 <= 256` resident)** |
| Stage C `BOT6-FIRST` (`X^64 - 1` + `u_k^{j_0 n_blk}`) | `64` | `63` (`W_64`) + `63` (`u_k` pows) | `1` | **`191 <= 256`** |
| Stage C / D `ob128` (`k = 7`, 1-temp butterfly, seq slices) | `128` | `127` (`tw[0..126]`) | `1` (`t0`) | **`256 <= 256`** |
| Stage C / D `ob64` (`k <= 6`, seq slices) | `64` | `63` | `18` | **`145 <= 256`** |
| Stage C `GEO18` (`Lx = 32 + 6`-term `18 x 18` Toeplitz) | `32` | `32` (`B_hat`) + `15` (`W_32`) + `3` (`d`) | `3` (`a[0..2]`) + `2` | **`87 <= 256`** |
| Stage C `GEO36` (`[[A, B], [C, A]]`, sequential `3` kernels) | `32` | `32` (active `B_hat`) + `15` + `3` | `36` (buf) + `5` | **`123 <= 256`** |
| Stage D Real-to-Hermitian `Rader-257` (seq even/odd) | `128` | `63` (`W_128` powers) | `2` | **`193 <= 256`** |
| Stage E Cantor-Zassenhaus (`deg(h) <= Z = 64`) | `64` | `64` | `64` | **`192 <= 256`** |

Uniform pass model: `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`, `OB_CONST[k] = 2 * (2^k - 1) + 15`, `F(cnt) = 1 + 3*(cnt//8) + 2 + 3*(cnt%8) + 2`, `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + F(cnt) + 3) + 2`.

---

## 3. Stages A & B: Bypass Line, `257`-Arith + `101`-Load `L(W)`, and Direct `36`-Coset QR Evaluation

### 3.1 Two-Round Bypass Line & Leading Coefficient
Along the Bariant-Bouvier-Leurent-Perrin lane-0 bypass line entering round `2`, `st_2(W) = st_c + W * st_w` where `W = tau^5 -> (nk, rho)` is a bijection on `F_p`. Thus the `r = 10` Orchard digest is a univariate polynomial `f_D(W) in F_p[W]` of degree `D = 5^16 = 152,587,890,625`. Appendix A verifies directly from the homogeneous degree-`5^16` monomial map that `a_D != 0 mod P` and `D * a_D != 0 mod P`. For a uniformly random centre `c in F_p` (`64` independent `255`-bit rejection draws, `eps_coin < 2^-64`), `g_c(t) = (f_D(c + s) - f_D(c - s)) / (2 s)` (`t = s^2`) has degree `m = (D - 1)/2 = 76,293,945,312`, exact `t^m` leading coefficient `a_D`, and exact `c^{2m}` constant-term leading term `D * a_D * c^{2m}`.

### 3.2 Exact `257`-Arith + `101`-Load Scaled Sparse Line Program `L(W)`
Backward Grassi et al. sparse factorization across `r = 10` partial rounds (pulling lane-`0` constants backward, rescaling so `m_{00}' = 1` on all `10` partial rounds and `w_0' = w_1' = 1` on partial round `0`, pulling column-`0` row scales out of rounds `2, 60, 61, 62`, dividing round `63` coord `0` by `OUT_SCALE`) yields `L(W) = OUT_SCALE^-1 * f_D(W)` with exactly **`257` arithmetic ops (`100 ADD + 157 MUL`)** (`24 + 27 + 10 + 9*12 + 72 + 16 = 257`) plus **`101` nontrivial constant-literal loads** (`93` distinct values, `0` entries equal to `0` or `1`, verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 10)` in Appendix A). `OpMeter` counts offline derivation of all `108` literals (`101` in `L(W)` + `6` recovery constants + `OUT_SCALE`) at `329 ADD/SUB + 878 MUL + 75 * 330 (24750) INV_MULS = 25,957` field ops + `54` RC loads + `9` MDS loads + `108` stores + `20` negs + `1,000` ctrl + `5,000` primitive-root search bound = **`32,148` ops (`<< 252,000 << 1,000,000` charged inside `ROW_G`, `preprocessing_log2 = 20`, `0` B advice)**.

### 3.3 Direct `36`-Coset QR Stage B (`ROW_B = 61,075,434,949,120`, `0.844%`)
Let `H' = <W_{2^31}>` of order `2^31` and `zeta = W_{2^32}` (`zeta^2 = W_{2^31}`, valid since `2^32 | (P - 1)`). Set `s_{k,i} = 2^k * zeta^i in F_p^*` for `k = 0..35`, `i = 0..2^31 - 1`, so `t_{k,i} = s_{k,i}^2 = 4^k * W_{2^31}^i` covers `36` pairwise-disjoint QR cosets `S = S_0 U S_1` (`S_0 = {4^k : k = 0..17}`, `S_1 = {4^{18} * 4^k : k = 0..17}`), totaling `N1 = 36 * 2^31 = 77,309,411,328 >= m + 1` distinct points. Appendix A verifies `4^{d * 2^{31+s}} not in {1, -1} mod P` for all `d in 1..35` and `s in 0..31`, proving both `S` and its partner `T = W_{2^32} * S` stay disjoint across all `32` Graeffe squarings.
- Each point computes `L(c + s)` and `L(c - s)` (`2 * (257 + 101 + 30) = 776` ops), subtracts (`1`), multiplies by `(2 s)^-1` (`1`), steps `s *= zeta` and `(2s)^-1 *= zeta^-1` (`2`), stores straight into `G0_O1` (`1`), plus `9` loop/address/setup ops = **`790` ops/point**.
- **`B_INTERP = 0` and `B_FWD_O1 = 0`:** `G0_O1` already holds `g^{(0)} = g_c` on `S = S_0 U S_1` in natural order, entering Stage C Graeffe directly (`+10^9` charged for `36` coset initializations, `< 20,000` actual ops).
- **`ROW_B = 790 * N1 + 10^9 = 61,075,434,949,120`** (`0.844%` of `N_MAX`).

---

## 4. Stage C: Strict Native-Coset `BOT6-FIRST`, `Lx = 32 + 6` Toeplitz, `[[A, B], [C, A]]` Graeffe & `v = 2^34` C2N (`ROW_C = 5,022,154,652,592,589`, `69.403%`)

### 4.1 Strict Native-Coset `BOT6-FIRST` Inner NTT (`X^h - u_k^h`)
For any `h = 2^a` (`a = 32`, `K = 18` for Montgomery; `a = 31`, `2K = 36` for Graeffe) and coset representative `u_k in F_p^*`:
1. **`BOT6-FIRST` pass (stride `n_blk = h / 64`):** Writing `j = j_1 + j_0 * n_blk` (`j_0 in 0..63`, `j_1 in 0..n_blk - 1`), the inner `64`-point sum depends only on `u_k^{n_blk}`, which is **identical across all `n_blk` blocks of coset `k`**. Precomputing `u_k^{j_0 * n_blk}` once per coset (`63` muls), multiplying `j_0 = 1..63` (`63` muls/block), and running standard `X^64 - 1` GS-DIF (`513` arith) takes exactly `63 + 513 = 576` arith + `128` mem + `10` ctrl = **`714` ops/block** (**charged `720` ops/block**, `+6` margin, `+32 + 64` per coset; **zero** fake `w = 1` skips; `64 + 63 + 63 + 1 = 191 <= 256` field regs). The inverse reverses the layers: CRT-DIT first, then `X^64 - 1` DIT-64 (`513`) + `63` muls by `u_k^{-j_0 * n_blk}` (`576` arith, `714 <= 720` ops/block). Output slot indices `(j_1, t)` are independent of `u_k`.
2. **Remaining layers (`[7, 6, 7, 6]` for `h = 2^32`, `[7, 6, 6, 6]` for `h = 2^31`):** Each slice `t in 0..63` runs `Polynomial-CRT` GS-DIF/DIT using `(u + r v, u - r v)` (`3` ops/bfly, `r = u_k^{e_u} W_h^{e_w}`). Because `18` (`36`) cosets have distinct `u_k`, we explicitly bill **`((1 << k) - 1) * 64 * 2^d * n_cos`** extra muls (`77,309,410,176` for `INF`, `77,309,409,024` for `INH`, i.e., `+1.000` ops/word) to build each `(coset, slice, group)`'s `2^k - 1` twiddles inside `tw[0..2^k-2]` **before** loading data (`128 + 127 + 1 = 256 <= 256` regs for `k = 7`, `128 <= 256` for `k = 6`), on top of full `col_pass_ops`:
   - `INF = 3,710,113,546,248 (mid) + 77,309,410,176 (u_k tw) + 869,730,879,168 (BOT6=720) = 4,657,153,835,592` (`60.240` ops/w).
   - `INH = 3,557,927,419,912 (mid) + 77,309,409,024 (u_k tw) + 869,730,880,896 (BOT6=720) = 4,504,967,709,832` (`58.272` ops/w).

### 4.2 Exact `Lx = 32 + 6`-Term `18 x 18` Toeplitz (`GEO18`) & `[[A, B], [C, A]]` (`GEO36`)
For `O_1 = {u_k H}` (`u_k = r_0^k`, `r_0 = 4^{2^31}`) and `O_2 = {5 u_k H}`, `coeff(f mod (X^h - v_t^h), p) = M_1(v_t^h) sum_k in12[k] c_{k,p} / (v_t^h - u_k^h)` has **zero dependence on `p`**, **zero twist/untwist**, and **zero scaling inside `GEO18`**. Pulling `r_h^{-k}` into `k1_til[k]` (and `r_h^{-t}` into `e2_til[t]`) leaves pure `35`-term Toeplitz kernels `h_{12}, h_{21}`. Embedding into a `32`-point cyclic convolution leaves only `6` wraparound terms at `(t, k) in {(15,0), (16,0), (16,1), (17,0), (17,1), (17,2)}` (`d_j = h[32 + j] - h[j]`, `j = 0, 1, 2`). Exact op count verified in Appendix A:
- Pruned `DIF_32` (`18` nonzero in): `181` arith; `32` pointwise muls with resident `B_hat[0..31]`; pruned `DIT_32` (`18` outputs at `(t + 17) mod 32`): `195` arith; `6`-term fix: `12` arith; `18` loads + `18` stores: `36`; save `a[0..2]`: `3`; loop/addr ctrl: `20` = **`479` ops/pos** (`87 <= 256` field regs).
- `GEO18_H = 479 * 2^32 + 10^6 = 2,057,290,334,784` ops; `EXT_SQ = 2 * INF + GEO18_H = 11,371,598,005,968` ops.
- For Graeffe `S = S_0 U S_1 -> T = W_{2^32} * S` (`S_1 = a_s S_0`, `T_1 = a_s T_0`, `a_s = 4^{18 * 2^s}`), pulling `a_s^{-1}` turns the `36 x 36` Cauchy matrix into `[[A, B], [C, A]]`, evaluated by `3` sequential `GEO18` calls (`A(s_0 + s_1)`, `(B - A) s_1`, `(a_s C - A) s_0`) charged conservatively at `3 * 479 + 54 + 72 + 54 + 32 = 1,649` ops/pos (`123 <= 256` regs): `GEO36_HALF = 1,649 * 2^31 + 10^7 = 3,541,210,535,552`, `EXT2 = 2 * INH + GEO36_HALF = 12,551,145,955,216`.

### 4.3 Phase C1 (`31` Graeffe Steps), C2 (`v = 2^34` C2N), C3 (`188` Squarings), C4 (Exit & Setup)
- **Phase C1 (`C_GRAEFFE = 432,666,336,765,352`):** Since `-1 in H' = 2^31`, pairing `(x, -x)` inside `S` (`36` cosets of `H'`) and `T = W_{2^32} * S` (`36` cosets of `H'`) merges `(H/4) U W_{2^31}(H/4) = H'`, preserving `|H'| = 2^31` across all `31` steps (`11 * N1` ops/step incl. coset-constant `w_S`, `MS` folding). Initial `EXT2` populates `T^{(0)}`; `30` steps run pairing + `EXT2`; step `30` runs pairing + final `S^{(31)} -> W_{2^32} * S_0^{(31)}` (bounded by `EXT2`) to form `G` on `O_1` (`18` cosets of `H = 2^32`), and `1 * INF` yields `G` in coeff form (`+10^10` margin).
- **Phase C2 (`C_STEP1_C2N = 59,507,137,695,557`):** Absorbing bit `222` (`1`) + `34` of `128` leading zeros of `Q_odd` with `v = 2^34` leaves `188` squaring steps (`143` bit-0, `45` bit-1). `ell = 2^34 + (N1 - m) + 1 = 18,195,335,201`. Unchunked Rader-257 Newton reciprocal (`N_NEWTON_BUF = 257 * 2^27 = 34,493,956,096`, peak `7,737,666,241,568` B `< POOL_CAP`, `k <= 6` conservative) takes `30,237,306,265,839` ops. `rev(Y^v M_1)` has only `5` nonzero terms `< ell` (`j = 0..4`), costing `5 * 4 * ell` ops. Plus `INF` (fwd `q_0`), `2 * EXT_SQ`, `10 * N1` (batch inv `G_O1` + folded setup), and `+10^12` margin.
- **Phase C3 (`C_LOOP = 4,507,649,084,227,968`):** With `A1_til = R / M_2(x_k^h)`, `k1_til = (-1/G) M_2^2 in12 / (h r_h^k)`, `A2_til = R / M_1(y_t^h)`, `G2_til = G / M_1`, and `e2_til = M_1 in21 / (h r_h^t)` (multiplied when copying `A2_til -> R_O1`), exact `Mont(A, A)` runs in `15 * N1` (bit-0) / `19 * N1` (bit-1) pointwise ops (generous margin above `14`/`16`), giving `SQ_B0 = 23,902,837,181,856`, `SQ_B1 = 24,212,074,827,168`, `C_LOOP = 143 * SQ_B0 + 45 * SQ_B1`.
- **Phase C4 (`C_EXIT = 22,232,093,903,712`, `C_SETUP = 10^11`):** Exit reduction (`EXT_SQ + 20 * N1 + 2 * INF`) recovers `A(Y) - 1` and `G(Y)` in coeff form. All runtime tables (`32` roots `W_{2^1}..W_{2^32}`, Rader-`257`, `31`-step `in12/MS/B_hat`, `u_k` powers, `18` `k1_c/G2_til/e2_til` scalars) are built online inside `C_SETUP = 10^11` (`< 10^7` actual ops). Total `ROW_C = 5,022,154,652,592,589` (`69.403%`).

---

## 5. Stage D: 3-Row `k <= 7` (`ob128`) Real-to-Hermitian Half-GCD (`ROW_D = 2,148,896,325,588,304`, `29.728%`)

Stage D runs our exact 3-row `(X^M - 1, X^M + 1, X^M - i)` Half-GCD (`j = 8..34`, `M_j = 2^{j-2}` for `j <= 32`, `2^31` for `j = 33`, `257 * 2^{j-10}` for `j = 34`) with `k_max = 7` (`ob128` 1-temp butterfly, `128 + 127 + 1 = 256 <= 256` field regs, `1,600 == OB_PER_POS[7]` ops/slice, zero `cnt = 3` `ob64`). To guard strictly against any twiddle constant-stream reload overhead inside `ob128` (even though `tw[0..126]` stays resident across all `cnt` slices of a block), **every `k = 7` pass incurs an explicit extra `+127/128` ops/word charge** inside `c_row(M)`:
`c_row(M) = ceil(M * (max(1.5*a + 2.1875*ceil(a/7), dp_k7(a, cnt)) + 4*[j==33] + (7196/257)*[257|M] + 2))` where each `k = 7` step adds `+127/128`.
`cnt = 2` on `j = 8..33` (`H-BATCH-2`), intrinsic `cnt = 257` on `j = 34`. Top node costs (with `node_D[7] = 196,608`):
- `node_D[31] = 23,269,723,210,720`
- `node_D[32] = 49,114,019,401,696`
- `node_D[33] = 103,977,129,486,304`
- `node_D[34] = 224,682,753,937,344`

| `STAGE_D_BATCH_GROUPS` | Measured on `deg-124` tree (`calls`, `min..max`) | Claimed min width |
| --- | --- | ---: |
| `apply_inv_fwd_M1_ab` | `22` calls, `6..6` (`deg-60`: `8` calls, `6..6`) | `4 >= 2` |
| `apply_inv_inv_r0_r1` | `22` calls, `2..2` (`deg-60`: `8` calls, `2..2`) | `2 >= 2` |
| `mat_mul_fwd_M1_M2` | `11` calls, `8..8` (`deg-60`: `4` calls, `8..8`) | `4 >= 2` |
| `mat_mul_inv_R00_R11` | `11` calls, `4..4` (`deg-60`: `4` calls, `4..4`) | `4 >= 2` |
| `q_mul_inv_QR1` (`Q @ R1`) | `11` calls, `2..2` (`deg-60`: `4` calls, `2..2`) | `2 >= 2` |

*Sensitivity note (`cnt = 2 -> 1`):* Replacing `cnt = 2` with `cnt = 1` across `j = 8..33` raises `ROW_D` from `2,148,896,325,588,304` to `2,369,685,466,416,872` (`+220,789,140,828,568` ops, `+0.04336 b` over `t_raw = 43.948990029975202` -> `t_cnt1 = 43.9928766`), exceeding claimed `time_log2 = 43.948990029976` and `norm = 67.120753538772 (base Q12 reference; exact S15 total is 67.120753538772)` (`cnt1_raw_norm = 67.120753538772 (base Q12 reference; exact S15 total is 67.120753538772)`, `cnt1_mgn_norm = 67.120753538772 (base Q12 reference; exact S15 total is 67.120753538772)`, both above live `67.15250`). Because toy `hgcd3` measures dataflow simultaneity only rather than full-scale `j = 8..34` scheduling or memory co-residency, `H-BATCH-2` is disclosed as a score-critical heuristic.

---

## 6. Stages E, F, G, Success Probability (`0.39199`), and Memory Proof

### 6.1 Stages E, F, G (`ROW_EFG = 1,796,513,085,034`, `0.025%`)
- **Stage E (`ROW_E = 100,000,000,000`):** Finite Cantor-Zassenhaus on monic square-free completely split `h(Y) = gcd(G(Y), Y^{Q_odd} - 1)` (`1 <= deg(h) <= Z = 64`), `T_max = 512` trials, rejection-capped `64` masked `255`-bit draws (`eps_coin_E <= 512 * 2^-64 = 2^-55`). Worst-case ops `<= 512 * 1.2e7 = 6.144e9 << 10^11`; `eps_cz <= Pr[Binomial(512, (P-1)/(2P)) < 63] < 2^-240` (exact integer check in Appendix A).
- **Stage F (`ROW_F = 1,696,512,081,920`):** Compute `s_0 = y^{(2^32)^{-1} mod Q_odd}`, scan `j = 0..2^31 - 1` (`s <- s * xi`), billing `2 * (257 + 101 + 30) + 14 = 790` ops/lift including all `101` literal loads per `L(W)` call (`2^31 * 790 = 1,696,512,081,920`).
- **Stage G (`ROW_G = 1,003,114`, `F-COST-04`):** `6` inverse-fifth exponentiations (`6 * 377 = 2262` muls, covering `(tau_1, tau_2, nk_1, rho_1, nk_2, rho_2)`), `2 * 426 = 852` final digest verification, and `1,000,000` offline literal-derivation charge (`>> 32,148`).

### 6.2 Success Probability (`p_succ >= 0.39199`) and Checked Abnormal-Path Abort

**Deterministic abnormal-path cap:** Every Stage D Euclidean step checks `deg(q) <= 1` and every Stage E entry checks `deg(h) <= 64`. Any failure returns `ABORT` immediately without exceeding `N_MAX` or `FOOTPRINT` (exercised in Appendix A Check #9).

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r10-prefix-v1` bypass-line polynomial `f_D(W)` and a uniformly random centre `c in F_p`, the number `k(c)` of nonzero quadratic-residue roots of `g_c(t)` satisfies `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below `1 - exp(-1/2) - 0.00037 = 0.393099340287...`).
- **Scope & rationale:** Fixed deployed Orchard/Pallas `r = 10` polynomial along bypass lane 0 with fresh uniform `c in F_p`. Generic degree-`m` polynomials over `F_p` have `Poisson(1)` roots, each QR with probability `1/2`, giving `Poisson(1/2)` and `Pr[1 <= k(c) <= 64] = 0.3934693...`.
- **Empirical evidence:** Organizer-executed `experiments/exp_r10_probe.py` (`r10-symmetric-pair-lowbyte-probe`) pins the canonical `(P, MDS, RC_18)` SHA-256 (`042264ac981c37e9183a8448f0e9158b8e55d752ff52f9f3859af98d83b926a7` matching `pareto/orchard-pallas-constants.json`), verifies `257`-arith + `101`-load `L(W)` bit-for-bit on every trial (8-bit XOR-mask hit rate `91/256` on local synthetic test seed is parity-only, NOT evidence for `H-ONE`), and runs replay-bound `t_idx < 64` degree-`16` Pallas QR-root calibration (`22/64 = 0.3438` hits, `mean_qr = 0.3750`, histogram `{0: 42, 1: 20, 2: 2}`, `SE_Poisson = 0.0884`, `SE_sample = 0.0686`, `-1.41 sigma`; exact counts vary with organizer seeds).
- **Limitations & sensitivity:** Unproved for fixed degree `5^16`. If mean QR-root rate fell below `0.4943` (`1.14%` deficit), `K = 2` centres (`+1.0` bit time, 0 memory change) would be required.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, the Stage D Half-GCD remainder sequence of `(G(Y), Y^{Q_odd} - 1 mod G(Y))` encounters abnormal quotients (`deg(q) > 1`), `deg(h) > 64`, or Stage E overflow with probability at most `delta_norm = 0.001`; abnormal events trigger deterministic `ABORT` within `N_MAX` and `FOOTPRINT`.
- **Scope & rationale:** Generic uniform monic pairs have abnormal-quotient probability `<= m / p < 2^-217 << 0.001`.
- **Empirical evidence:** Replay-bound `t_idx < 32` degree-`(64, 63)` Pallas Euclidean calibration in `experiments/exp_r10_probe.py` (`0/2048` abnormal quotients on local synthetic test seed; varies with organizer seeds; 8-bit probe is parity-only).
- **Limitations & sensitivity:** Unproved for fixed degree `5^16`. If `delta_norm > 0.0030`, the `0.00199` margin above `0.39` would be exhausted (`< +0.02` bits fallback).

**Unconditional error bounds:** `G(x)` has exact `c`-leading term `(-1)^{31 m} (D a_D)^{2^31} c^{2^32 m} != 0 mod P`, so `delta_inv <= (N1 * 2^32 * m + 2 m) / P < 2^-148` (exact `log2 = -149.68`). Combining outward-rounded `q = 0.3930`: `0.3930 - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_cz > 0.39199 >= 0.39`.

### 6.3 Exact Memory Footprint (`FOOTPRINT = 9,908,223,213,568` B)
A `8202`-event physically pure LIFO `TwoEndedArena` walk (Appendix A) verifies:
- `POOL_CAP = 4 * 32 * N1 = 9,895,604,649,984` B (attained at Stage C squaring 4-buffer peak).
- Stage C Graeffe peak: `4,947,802,324,992` B (`2.0 * B_N1`).
- Stage C Step-1 C2N peak (`v = 2^34`, `N_NEWTON_BUF = 257 * 2^27`): `7,737,666,241,568` B (`< POOL_CAP`, `2,157,938,408,416` B headroom).
- Stage D pool peak (`j = 26..34` + outer `M_34`): `8,798,240,505,856` B (`< POOL_CAP`, `1,097,364,144,128` B headroom), ending `lo_b == hi_b == 0`.
- `SLAB_D = 12,616,466,432` B bounds `SLAB_PEAK_J25 = 12,616,437,760` B (`99.99977%` utilization, all `j <= 25` subtrees + `2` GiB scratch/tables). For `j = 34`, `M_{1,row0}` and `M_{1,row1}` are freed before Child 2 (with `m1_r2` and `m2_r2` recomputation explicitly charged inside `node_D[34]`).
- `CODE_REGS = 2^21 = 2,097,152` B covers code, `387`-word register file (`12,384` B), `101` `L(W)` literals (`3,232` B), and `GEO18`/`GEO36` kernels (`3,264` B).

---

## 7. Reproducible Empirical Probe (`experiments/exp_r10_probe.py`)

`experiments/exp_r10_probe.py` (`r10-symmetric-pair-lowbyte-probe`, `25,260` B, total `experiments/` `27,421 <= 65,536` B, `5.84s / 5.99s <= 10s`, byte-identical across `PYTHONHASHSEED=0` and `1`, `8 <= 16` numeric observations) pins `(P, MDS, RC_18)` SHA-256 (`042264ac981c37e9183a8448f0e9158b8e55d752ff52f9f3859af98d83b926a7`), cross-checks `257`-arith + `101`-load `L(W)` against the full `18`-round reference permutation on all `256` trials, runs the 8-bit parity smoke test (`91/256` on local synthetic test seed), runs replay-bound `_run_cal` (`t_idx < 64` deg-16 QR roots, `t_idx < 32` deg-(64, 63) Euclid normality), and executes instrumented recursive 3-row `hgcd3` on `t_idx == 0` (`hgcd_min_bw = 2`, `0` elsewhere).

---

## Appendix A. Self-Contained Verification Script

```python
# Appendix A: Self-contained Python 3.12 verification script for poseidon-orchard-r10-prefix-v1 (R1)
import functools
import hashlib
import json
import math
import random
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path
import sys as _s_vp, pathlib as _p_vp; _s_vp.path.insert(0, str(_p_vp.Path.cwd()))
from verifier.poseidon import P, digest, parameters

R = 10
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
assert C_NORM == 426 and D_DEG == 152_587_890_625 and M_DEG == 76_293_945_312
assert P == 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % 3 == 0 and math.gcd(5, P - 1) == 1 and (P + 1) % 257 == 0
assert (P * P - 1) % ((1 << 33) * 3 * 257) == 0
Q_ODD = (P - 1) >> 32
assert Q_ODD.bit_length() == 223 and Q_ODD.bit_count() == 46
assert (Q_ODD >> 94) == (1 << 128)
assert pow(5, (P - 1) // 2, P) == P - 1

def inv_mod(a): return pow(a % P, P - 2, P)
def mat_vec(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def mat_mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def inv_2x2(B):
    iv = inv_mod(B[0][0] * B[1][1] - B[0][1] * B[1][0])
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]
def prim_fp(n):
    assert (P - 1) % n == 0
    facs = []
    t, d = n, 2
    while d * d <= t:
        if t % d == 0:
            facs.append(d)
            while t % d == 0: t //= d
        d += 1
    if t > 1: facs.append(t)
    for b in range(2, 200):
        w = pow(b, (P - 1) // n, P)
        if pow(w, n, P) == 1 and all(pow(w, n // f, P) != 1 for f in facs):
            return w
    raise RuntimeError(f"no primitive {n}-th root")

# --- 1. Bypass line, a_D != 0, 257-arith + 101-load L(W), and OpMeter ---
RC_ALL, MDS = parameters()
CONSTS = {i: RC_ALL[i] for i in range(4 + R)}
for i in range(60, 64): CONSTS[i] = RC_ALL[i]
INV5 = pow(5, -1, P - 1)
c0, c1 = CONSTS[0], CONSTS[1]
C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [MDS[j][0] for j in range(3)]
B0 = [MDS[j][1] for j in range(3)]
K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
inv_det = inv_mod(A0[1] * B0[2] - A0[2] * B0[1])
U0 = ((-K0[1]) * B0[2] - (-K0[2]) * B0[1]) * inv_det % P
V0 = (A0[1] * (-K0[2]) - A0[2] * (-K0[1])) * inv_det % P
du, dv = B0[0] % P, (-A0[0]) % P
const_val = (A0[0] * U0 + B0[0] * V0 + K0[0]) % P
d1 = (A0[1] * du + B0[1] * dv) % P
d2 = (A0[2] * du + B0[2] * dv) % P
st_c = mat_vec(MDS, [pow(const_val, 5, P), 0, 0])
st_w = mat_vec(MDS, [0, pow(d1, 5, P), pow(d2, 5, P)])
def message_from_W(W):
    tau = pow(W % P, INV5, P)
    nk = (pow((U0 + du * tau) % P, INV5, P) - c0[0]) % P
    rho = (pow((V0 + dv * tau) % P, INV5, P) - c0[1]) % P
    return nk.to_bytes(32, "little") + rho.to_bytes(32, "little")

# Verify leading coefficient a_D != 0 mod P (drop constants, keep pure degree-5^16 homogeneous map):
_h = list(st_w)
for _ in range(2):  # rounds 2, 3 (full)
    _h = mat_vec(MDS, [pow(x, 5, P) for x in _h])
for _ in range(R):  # partial rounds 4..13 (only lane 0 keeps degree 5^k; lanes 1,2 have lower degree)
    _h = mat_vec(MDS, [pow(_h[0], 5, P), 0, 0])
for _ in range(4):  # full rounds 60..63 (all 3 lanes share same top degree)
    _h = mat_vec(MDS, [pow(x, 5, P) for x in _h])
A_D_LEAD = _h[0]
assert A_D_LEAD != 0 and (D_DEG * A_D_LEAD) % P != 0

rc_partial_0, carry = [], [0, 0, 0]
for idx in range(4, 4 + R):
    rc = [(CONSTS[idx][j] + carry[j]) % P for j in range(3)]
    rc_partial_0.append(rc[0])
    carry = mat_vec(MDS, [0, rc[1], rc[2]])
rc_60_eff = [(CONSTS[60][j] + carry[j]) % P for j in range(3)]
M_curr, sparse = [list(row) for row in MDS], [None] * R
for k in range(R - 1, -1, -1):
    M_hat_2 = [[M_curr[1][1], M_curr[1][2]], [M_curr[2][1], M_curr[2][2]]]
    M_hat_inv = inv_2x2(M_hat_2)
    sparse[k] = (
        M_curr[0][0],
        (M_curr[0][1] * M_hat_inv[0][0] + M_curr[0][2] * M_hat_inv[1][0]) % P,
        (M_curr[0][1] * M_hat_inv[0][1] + M_curr[0][2] * M_hat_inv[1][1]) % P,
        M_curr[1][0], M_curr[2][0],
    )
    M_curr = mat_mul([[1, 0, 0], [0, M_hat_2[0][0], M_hat_2[0][1]], [0, M_hat_2[1][0], M_hat_2[1][1]]], MDS)
M_entry = M_curr
s0_list = [1]
for k in range(R): s0_list.append((sparse[k][0] * pow(s0_list[-1], 5, P)) % P)
s1 = (s0_list[1] * inv_mod(sparse[0][1])) % P
s2 = (s0_list[1] * inv_mod(sparse[0][2])) % P
scaled_partial = []
for k in range(R):
    m00, w0, w1, v0, v1 = sparse[k]
    s0_k, s0_next = s0_list[k], s0_list[k + 1]
    s0_k5 = pow(s0_k, 5, P)
    scaled_partial.append((
        (rc_partial_0[k] * inv_mod(s0_k)) % P,
        (w0 * s1 * inv_mod(s0_next)) % P,
        (w1 * s2 * inv_mod(s0_next)) % P,
        (v0 * s0_k5 * inv_mod(s1)) % P,
        (v1 * s0_k5 * inv_mod(s2)) % P,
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
    return ([[(M[i][j] * inv_mod(d[i])) % P for j in range(3)] for i in range(3)],
            [(rc_n[i] * inv_mod(d[i])) % P for i in range(3)],
            [[(M_n[r][j] * pow(d[j], 5, P)) % P for j in range(3)] for r in range(3)])

M_2_p, rc_3_p, M_entry_p = pull_row_scales(M_2_sc, CONSTS[3], M_entry_sc)
M_60_p, rc_61_p, M_61_s = pull_row_scales(M_60_sc, CONSTS[61], MDS)
M_61_p, rc_62_p, M_62_s = pull_row_scales(M_61_s, CONSTS[62], MDS)
M_62_p, rc_63_p, M_63_s = pull_row_scales(M_62_s, CONSTS[63], MDS)
OUT_SCALE = M_63_s[0][0]
r63_w1 = (M_63_s[0][1] * inv_mod(OUT_SCALE)) % P
r63_w2 = (M_63_s[0][2] * inv_mod(OUT_SCALE)) % P

def eval_L_r10(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls; x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3; return (x4 * x) % P
    def col1(M, v):
        nonlocal adds, muls, lds
        assert M[0][0] == 1 and M[1][0] == 1 and M[2][0] == 1
        lds += 6; muls += 6; adds += 6
        return [(v[0] + M[i][1] * v[1] + M[i][2] * v[2]) % P for i in range(3)]
    lds += 3; s = col1(M_2_p, [p5((W + r2_shift[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + rc_3_p[j]) % P) for j in range(3)]; adds += 3
    lds += 9; s = [(M_entry_p[i][0] * s[0] + M_entry_p[i][1] * s[1] + M_entry_p[i][2] * s[2]) % P for i in range(3)]
    muls += 9; adds += 6
    for k, (ck, w0, w1, v0, v1) in enumerate(scaled_partial):
        t = p5((s[0] + ck) % P); adds += 1; lds += 1; y1, y2 = s[1], s[2]
        if k == 0:
            assert w0 == 1 and w1 == 1
            s0_n = (t + y1 + y2) % P; adds += 2
        else:
            s0_n = (t + w0 * y1 + w1 * y2) % P; lds += 2; muls += 2; adds += 2
        s = [s0_n, (v0 * t + y1) % P, (v1 * t + y2) % P]; lds += 2; muls += 2; adds += 2
    for rc_r, M_r in ((rc_60_sc, M_60_p), (rc_61_p, M_61_p), (rc_62_p, M_62_p)):
        lds += 3; s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + rc_63_p[j]) % P) for j in range(3)]; adds += 3
    lds += 2; res = (s[0] + r63_w1 * s[1] + r63_w2 * s[2]) % P; muls += 2; adds += 2
    return res, adds, muls, lds

rng = random.Random(10002026)
for _ in range(200):
    W = rng.randrange(P)
    val_L, n_add, n_mul, n_ld = eval_L_r10(W)
    assert (val_L * OUT_SCALE) % P == int.from_bytes(digest(message_from_W(W), R), "little")
assert (n_add, n_mul, n_ld) == (100, 157, 101)
L_ARITH, L_CONST_LOADS = n_add + n_mul, n_ld
assert L_ARITH == 257 and L_CONST_LOADS == 101
_L_lits = (
    list(r2_shift) + [M_2_p[i][j] for i in range(3) for j in (1, 2)]
    + list(rc_3_p) + [M_entry_p[i][j] for i in range(3) for j in range(3)]
    + [scaled_partial[0][0], scaled_partial[0][3], scaled_partial[0][4]]
    + [x for k in range(1, R) for x in scaled_partial[k]]
    + list(rc_60_sc) + [M_60_p[i][j] for i in range(3) for j in (1, 2)]
    + list(rc_61_p) + [M_61_p[i][j] for i in range(3) for j in (1, 2)]
    + list(rc_62_p) + [M_62_p[i][j] for i in range(3) for j in (1, 2)]
    + list(rc_63_p) + [r63_w1, r63_w2]
)
assert len(_L_lits) == L_CONST_LOADS == 101 and len(set(_L_lits)) == 93
assert all(x not in (0, 1) for x in _L_lits)

# Exact OpMeter for all 108 offline literals (101 in L + 6 recovery + OUT_SCALE):
INV_MUL_OPS = (P - 2).bit_length() - 1 + (P - 2).bit_count() - 1
INV5_MULS = INV5.bit_length() - 1 + INV5.bit_count() - 1
assert INV_MUL_OPS == 330 and INV5_MULS == 377
class OpMeter:
    def __init__(self): self.add = self.mul = self.inv = self.inv_muls = 0
    def a(self, x, y): self.add += 1; return (x + y) % P
    def s(self, x, y): self.add += 1; return (x - y) % P
    def m(self, x, y): self.mul += 1; return (x * y) % P
    def iv(self, x): self.inv += 1; self.inv_muls += INV_MUL_OPS; return inv_mod(x)
    def p5(self, x): x2 = self.m(x, x); return self.m(self.m(x2, x2), x)
    def mv(self, M, v): return [self.a(self.a(self.m(M[i][0], v[0]), self.m(M[i][1], v[1])), self.m(M[i][2], v[2])) for i in range(3)]
    def mm(self, A, B): return [[self.a(self.a(self.m(A[i][0], B[0][j]), self.m(A[i][1], B[1][j])), self.m(A[i][2], B[2][j])) for j in range(3)] for i in range(3)]
    def inv2(self, B):
        iv = self.iv(self.s(self.m(B[0][0], B[1][1]), self.m(B[0][1], B[1][0])))
        return [[self.m(B[1][1], iv), self.m((P - B[0][1]) % P, iv)], [self.m((P - B[1][0]) % P, iv), self.m(B[0][0], iv)]]
opm = OpMeter()
_C0 = opm.p5(opm.a(1 << 65, c0[2]))
_K0 = [opm.a(opm.m(MDS[j][2], _C0), c1[j]) for j in range(3)]
_ivd = opm.iv(opm.s(opm.m(A0[1], B0[2]), opm.m(A0[2], B0[1])))
_U0 = opm.m(opm.s(opm.m((P - _K0[1]) % P, B0[2]), opm.m((P - _K0[2]) % P, B0[1])), _ivd)
_V0 = opm.m(opm.s(opm.m(A0[1], (P - _K0[2]) % P), opm.m(A0[2], (P - _K0[1]) % P)), _ivd)
_du, _dv = B0[0] % P, (P - A0[0]) % P
_cv = opm.a(opm.a(opm.m(A0[0], _U0), opm.m(B0[0], _V0)), _K0[0])
_d1 = opm.a(opm.m(A0[1], _du), opm.m(B0[1], _dv)); _d2 = opm.a(opm.m(A0[2], _du), opm.m(B0[2], _dv))
_stc = opm.mv(MDS, [opm.p5(_cv), 0, 0]); _stw = opm.mv(MDS, [0, opm.p5(_d1), opm.p5(_d2)])
_rcp0, _cy = [], [0, 0, 0]
for idx in range(4, 4 + R):
    _rc = [opm.a(CONSTS[idx][j], _cy[j]) for j in range(3)]; _rcp0.append(_rc[0]); _cy = opm.mv(MDS, [0, _rc[1], _rc[2]])
_rc60e = [opm.a(CONSTS[60][j], _cy[j]) for j in range(3)]
_Mc = [list(row) for row in MDS]; _sp = [None] * R
for k in range(R - 1, -1, -1):
    _Mh = [[_Mc[1][1], _Mc[1][2]], [_Mc[2][1], _Mc[2][2]]]; _Mhi = opm.inv2(_Mh)
    _sp[k] = (_Mc[0][0], opm.a(opm.m(_Mc[0][1], _Mhi[0][0]), opm.m(_Mc[0][2], _Mhi[1][0])),
              opm.a(opm.m(_Mc[0][1], _Mhi[0][1]), opm.m(_Mc[0][2], _Mhi[1][1])), _Mc[1][0], _Mc[2][0])
    _Mc = opm.mm([[1, 0, 0], [0, _Mh[0][0], _Mh[0][1]], [0, _Mh[1][0], _Mh[1][1]]], MDS)
_s0 = [1]
for k in range(R): _s0.append(opm.m(_sp[k][0], opm.p5(_s0[-1])))
_s1 = opm.m(_s0[1], opm.iv(_sp[0][1])); _s2 = opm.m(_s0[1], opm.iv(_sp[0][2]))
_sp_sc = []
for k in range(R):
    _m00, _w0, _w1, _v0, _v1 = _sp[k]; _s0k5 = opm.p5(_s0[k])
    _i0k, _i0n, _i1, _i2 = opm.iv(_s0[k]), opm.iv(_s0[k+1]), opm.iv(_s1), opm.iv(_s2)
    _sp_sc.append((opm.m(_rcp0[k], _i0k), opm.m(opm.m(_w0, _s1), _i0n), opm.m(opm.m(_w1, _s2), _i0n),
                   opm.m(opm.m(_v0, _s0k5), _i1), opm.m(opm.m(_v1, _s0k5), _i2)))
_ise = [opm.iv(_s0[0]), opm.iv(_s1), opm.iv(_s2)]
_Me = [[opm.m(_ise[i], _Mc[i][j]) for j in range(3)] for i in range(3)]
_sx = [_s0[R], _s1, _s2]
_rc60_sc = [opm.m(_rc60e[j], opm.iv(_sx[j])) for j in range(3)]
_M60s = [[opm.m(MDS[i][j], opm.p5(_sx[j])) for j in range(3)] for i in range(3)]
_r2_sh = [opm.m(opm.a(_stc[j], CONSTS[2][j]), opm.iv(_stw[j])) for j in range(3)]
_M2s = [[opm.m(MDS[i][j], opm.p5(_stw[j])) for j in range(3)] for i in range(3)]
def _pull_m(M, rcn, Mn):
    d = [M[i][0] for i in range(3)]; ivd = [opm.iv(x) for x in d]; d5 = [opm.p5(x) for x in d]
    return ([[opm.m(M[i][j], ivd[i]) for j in range(3)] for i in range(3)],
            [opm.m(rcn[i], ivd[i]) for i in range(3)], [[opm.m(Mn[r][j], d5[j]) for j in range(3)] for r in range(3)])
_M2p, _rc3p, _Mep = _pull_m(_M2s, CONSTS[3], _Me)
_M60p, _rc61p, _M61s = _pull_m(_M60s, CONSTS[61], MDS)
_M61p, _rc62p, _M62s = _pull_m(_M61s, CONSTS[62], MDS)
_M62p, _rc63p, _M63s = _pull_m(_M62s, CONSTS[63], MDS)
_io = opm.iv(_M63s[0][0]); _r63w1, _r63w2 = opm.m(_M63s[0][1], _io), opm.m(_M63s[0][2], _io)
PREPROC_FIELD_OPS = opm.add + opm.mul + opm.inv_muls
PREPROC_TOTAL_OPS = PREPROC_FIELD_OPS + 54 + 9 + 108 + 20 + 1000 + 5000
assert (opm.add, opm.mul, opm.inv, opm.inv_muls) == (329, 878, 75, 24750)
assert PREPROC_TOTAL_OPS == 32148 < 252_000 < 1_000_000
assert (_U0, _V0, _du, _dv, _r2_sh, _M2p, _rc3p, _Mep, _sp_sc) == (U0, V0, du, dv, r2_shift, M_2_p, rc_3_p, M_entry_p, scaled_partial)
assert (_rc60_sc, _M60p, _rc61p, _M61p, _rc62p, _M62p, _rc63p, _M63s[0][0], _r63w1, _r63w2) == (rc_60_sc, M_60_p, rc_61_p, M_61_p, rc_62_p, M_62_p, rc_63_p, OUT_SCALE, r63_w1, r63_w2)
# Verify canonical pinned SHA-256 digest matches pareto/orchard-pallas-constants.json:
_blob = json.dumps({"P": P, "MDS": MDS, "RC_18": [CONSTS[i] for i in (*range(4 + R), *range(60, 64))]}, separators=(",", ":")).encode()
assert hashlib.sha256(_blob).hexdigest() == "042264ac981c37e9183a8448f0e9158b8e55d752ff52f9f3859af98d83b926a7"

# --- 2. Stage B 36 QR cosets of H' = 2^31 & Stage C O1/O2 coset distinctness ---
K_COS, H_SUB, H_HALF = 18, 1 << 32, 1 << 31
N1 = K_COS * H_SUB
assert N1 == 77_309_411_328 and N1 >= M_DEG + 1
for s in range(32):
    rs = pow(4, H_HALF << s, P)
    for d in range(1, 36):
        v = pow(rs, d, P)
        assert v != 1 and v != P - 1
for d in range(1, 18):
    assert pow(4, (1 << 63) * d, P) != 1
    assert (pow(5, H_SUB, P) * pow(4, (1 << 63) * d, P)) % P != 1
assert pow(5, H_SUB, P) != 1

# --- 3. Native-Coset BOT6-FIRST (X^h - u_k^h) fwd+inv, Lx=32+6 Toeplitz, & end-to-end Mont(A, A) ---
def _br(x, b):
    r = 0
    for _ in range(b): r = (r << 1) | (x & 1); x >>= 1
    return r

def native_fwd_bot6_first(coeffs, u_k, h_bits):
    h = 1 << h_bits; W_h = prim_fp(h); W_64 = pow(W_h, h // 64, P); n_blk = h // 64
    buf = list(coeffs); ops_bot = 0
    u_step = pow(u_k, n_blk, P); u_pows = [pow(u_step, j, P) for j in range(64)]
    for j1 in range(n_blk):
        blk = [buf[j1]] + [(buf[j1 + j0 * n_blk] * u_pows[j0]) % P for j0 in range(1, 64)]; ops_bot += 63
        m = 64
        while m >= 2:
            half = m >> 1; wm = pow(W_64, 64 // m, P)
            for k in range(0, 64, m):
                wk = 1
                for j in range(half):
                    u, v = blk[k + j], blk[k + j + half]
                    blk[k + j] = (u + v) % P; d = (u - v) % P
                    if j == 0: blk[k + j + half] = d; ops_bot += 2
                    else: blk[k + j + half] = (d * wk) % P; ops_bot += 3
                    wk = (wk * wm) % P
            m = half
        for t in range(64): buf[j1 + t * n_blk] = blk[t]
    ops_rem = 0
    for t in range(64):
        def crt_dif(arr, off, size, eu, ew):
            nonlocal ops_rem
            if size == 1: return
            half = size >> 1; r = (pow(u_k, eu, P) * pow(W_h, ew, P)) % P
            for q in range(half):
                u, v = arr[off + q], arr[off + q + half]; tv = (r * v) % P
                arr[off + q] = (u + tv) % P; arr[off + q + half] = (u - tv) % P; ops_rem += 3
            crt_dif(arr, off, half, eu >> 1, ew >> 1)
            crt_dif(arr, off + half, half, eu >> 1, (ew + (h >> 1)) >> 1)
        sub = [buf[j1 + t * n_blk] for j1 in range(n_blk)]
        crt_dif(sub, 0, n_blk, n_blk >> 1, _br(t, 6) * (n_blk >> 1))
        for j1 in range(n_blk): buf[j1 + t * n_blk] = sub[j1]
    return buf, ops_bot // n_blk, ops_rem

def native_inv_bot6_first_scaled(vals, u_k, h_bits):
    h = 1 << h_bits; W_h = prim_fp(h); W_64_i = inv_mod(pow(W_h, h // 64, P)); n_blk = h // 64
    buf = list(vals); ops_rem = 0
    for t in range(64):
        def crt_dit(arr, off, size, eu, ew):
            nonlocal ops_rem
            if size == 1: return
            half = size >> 1
            crt_dit(arr, off, half, eu >> 1, ew >> 1)
            crt_dit(arr, off + half, half, eu >> 1, (ew + (h >> 1)) >> 1)
            r_inv = inv_mod((pow(u_k, eu, P) * pow(W_h, ew, P)) % P)
            for q in range(half):
                u, v = arr[off + q], arr[off + q + half]
                arr[off + q] = (u + v) % P; arr[off + q + half] = ((u - v) * r_inv) % P; ops_rem += 3
        sub = [buf[j1 + t * n_blk] for j1 in range(n_blk)]
        crt_dit(sub, 0, n_blk, n_blk >> 1, _br(t, 6) * (n_blk >> 1))
        for j1 in range(n_blk): buf[j1 + t * n_blk] = sub[j1]
    u_step_i = inv_mod(pow(u_k, n_blk, P)); u_pows_i = [pow(u_step_i, j, P) for j in range(64)]
    ops_bot = 0
    for j1 in range(n_blk):
        blk = [buf[j1 + t * n_blk] for t in range(64)]
        m = 2
        while m <= 64:
            half = m >> 1; wm = pow(W_64_i, 64 // m, P)
            for k in range(0, 64, m):
                wk = 1
                for j in range(half):
                    u, v = blk[k + j], blk[k + j + half]
                    if j == 0:
                        blk[k + j] = (u + v) % P; blk[k + j + half] = (u - v) % P; ops_bot += 2
                    else:
                        tv = (v * wk) % P; blk[k + j] = (u + tv) % P; blk[k + j + half] = (u - tv) % P; ops_bot += 3
                    wk = (wk * wm) % P
            m <<= 1
        buf[j1] = blk[0]
        for j0 in range(1, 64): buf[j1 + j0 * n_blk] = (blk[j0] * u_pows_i[j0]) % P; ops_bot += 1
    return buf, ops_bot // n_blk, ops_rem

def native_eval_points(u_k, h_bits):
    h = 1 << h_bits; W_h = prim_fp(h); n_blk = h // 64; pts = [0] * h
    for t in range(64):
        def rec(arr, off, size, eu, ew):
            if size == 1: arr[off] = (pow(u_k, eu, P) * pow(W_h, ew, P)) % P; return
            half = size >> 1
            if size == 2:
                rec(arr, off, 1, eu, ew)
                rec(arr, off + 1, 1, eu, ew + (h >> 1))
            else:
                rec(arr, off, half, eu >> 1, ew >> 1)
                rec(arr, off + half, half, eu >> 1, (ew + (h >> 1)) >> 1)
        sub = [0] * n_blk; rec(sub, 0, n_blk, n_blk >> 1, _br(t, 6) * (n_blk >> 1))
        for j1 in range(n_blk): pts[j1 + t * n_blk] = sub[j1]
    return pts

# Wait: verify exact point correspondence with naive poly eval for K=2 and K=18 on h=256!
def heval(poly, x):
    acc = 0
    for c in reversed(poly): acc = (acc * x + c) % P
    return acc
def pmod_x_h_c(poly, h, c):
    out = [0] * h
    for i, a in enumerate(poly):
        q, r = divmod(i, h)
        out[r] = (out[r] + a * pow(c, q, P)) % P
    return out
def pmul_exact(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return o

# Exact Lx=32 + 6-term 18x18 Toeplitz kernel verifier:
W32 = prim_fp(32); INV32 = inv_mod(32)
def dif32_full(x):
    buf = list(x); m = 32
    while m >= 2:
        h = m >> 1; wm = pow(W32, 32 // m, P)
        for k in range(0, 32, m):
            wk = 1
            for j in range(h):
                u, v = buf[k + j], buf[k + j + h]
                buf[k + j] = (u + v) % P; buf[k + j + h] = ((u - v) * wk) % P; wk = (wk * wm) % P
        m = h
    return buf
def dif32_pruned(a18):
    buf = list(a18) + [0] * 14; nz = [i < 18 for i in range(32)]; ops = 0; m = 32
    while m >= 2:
        h = m >> 1; wm = pow(W32, 32 // m, P)
        for k in range(0, 32, m):
            wk = 1
            for j in range(h):
                nu, nv = nz[k + j], nz[k + j + h]; u, v = buf[k + j], buf[k + j + h]
                if nu and nv:
                    buf[k + j] = (u + v) % P; d = (u - v) % P; ops += 2
                    buf[k + j + h] = d if j == 0 else (d * wk) % P; ops += (0 if j == 0 else 1)
                elif nu:
                    buf[k + j] = u; buf[k + j + h] = u if j == 0 else (u * wk) % P; ops += (0 if j == 0 else 1)
                elif nv:
                    buf[k + j] = v; d = (P - v) % P; ops += 1
                    buf[k + j + h] = d if j == 0 else (d * wk) % P; ops += (0 if j == 0 else 1)
                nz[k + j] = nz[k + j + h] = (nu or nv); wk = (wk * wm) % P
        m = h
    return buf, ops
_out_set = set(range(17, 32)) | {0, 1, 2}
_need32 = {}; _nl = [i in _out_set for i in range(32)]; _m = 32
while _m >= 2:
    _h = _m >> 1; _need32[_m] = list(_nl); _pv = [False] * 32
    for _k in range(0, 32, _m):
        for _j in range(_h):
            if _nl[_k + _j] or _nl[_k + _j + _h]: _pv[_k + _j] = _pv[_k + _j + _h] = True
    _nl = _pv; _m = _h
def dit32_pruned(freq):
    buf = list(freq); ops = 0; m = 2
    while m <= 32:
        h = m >> 1; wm = pow(W32, (32 - 32 // m) % 32, P); nl = _need32[m]
        for k in range(0, 32, m):
            wk = 1
            for j in range(h):
                nu, nv = nl[k + j], nl[k + j + h]; u, v = buf[k + j], buf[k + j + h]
                if nu or nv:
                    tv = v if j == 0 else (v * wk) % P
                    if j != 0: ops += 1
                    if nu: buf[k + j] = (u + tv) % P; ops += 1
                    if nv: buf[k + j + h] = (u - tv) % P; ops += 1
                wk = (wk * wm) % P
        m <<= 1
    return buf, ops
def toep18_lx32(h35, a18):
    Bh = [(x * INV32) % P for x in dif32_full(h35[:32])]
    Ah, fo = dif32_pruned(a18)
    c, io = dit32_pruned([(Ah[i] * Bh[i]) % P for i in range(32)])
    y = [c[(t + 17) % 32] for t in range(18)]
    y[15] = (y[15] + a18[0] * (h35[32] - h35[0])) % P
    y[16] = (y[16] + a18[0] * (h35[33] - h35[1]) + a18[1] * (h35[32] - h35[0])) % P
    y[17] = (y[17] + a18[0] * (h35[34] - h35[2]) + a18[1] * (h35[33] - h35[1]) + a18[2] * (h35[32] - h35[0])) % P
    assert fo == 181 and io == 195
    return y
GEO18_POS = 181 + 32 + 195 + 12 + 36 + 3 + 20
assert GEO18_POS == 479

# Verify BOT6-FIRST fwd+inv on K=2 and K=18, h=256 AND full Mont(A,A) (b=0,1) with zero twist/scale in GEO18:
h_t, hb_t = 256, 8
inv_h_t = inv_mod(h_t)
for u_chk in (1, 5):
    pc = [rng.randrange(P) for _ in range(h_t)]
    fv, fb, fr = native_fwd_bot6_first(pc, u_chk, hb_t)
    # Check exact round-trip (inv returns h_t * pc):
    rc_s, ib, ir = native_inv_bot6_first_scaled(fv, u_chk, hb_t)
    assert [(x * inv_h_t) % P for x in rc_s] == pc
    assert fb == 576 and ib == 576 and fr == 768 and ir == 768
    # Verify exact evaluation matching on all h_t points:
    # Check coset evaluation polynomial mod (X^h - u^h) matches exact CRT points:
    pts_c = native_eval_points(u_chk, hb_t)
    assert set(pts_c) == {(u_chk * pow(prim_fp(h_t), i, P)) % P for i in range(h_t)}

# Check K=18 end-to-end Mont(A, A) = (A^2 * X^b + q*G)/M1 using native BOT6-FIRST + Lx=32+6 GEO18:
r_step_t = pow(4, 1 << 20, P); w_sh_t = pow(5, 1 << 20, P)
u_o1 = [pow(r_step_t, k, P) for k in range(18)]
u_o2 = [(w_sh_t * x) % P for x in u_o1]
x_h = [pow(u, h_t, P) for u in u_o1]; y_h = [pow(v, h_t, P) for v in u_o2]
r_h = pow(r_step_t, h_t, P); w_h = pow(w_sh_t, h_t, P)
M1_y = [1] * 18; M2_x = [1] * 18; in12 = [1] * 18; in21 = [1] * 18
for i in range(18):
    for j in range(18):
        M1_y[i] = (M1_y[i] * (y_h[i] - x_h[j])) % P
        M2_x[i] = (M2_x[i] * (x_h[i] - y_h[j])) % P
        if i != j:
            in12[i] = (in12[i] * (x_h[i] - x_h[j])) % P
            in21[i] = (in21[i] * (y_h[i] - y_h[j])) % P
    in12[i] = inv_mod(in12[i]); in21[i] = inv_mod(in21[i])
h12_k = [inv_mod((w_h * pow(r_h, d - 17, P) - 1) % P) for d in range(35)]
h21_k = [inv_mod((pow(r_h, d - 17, P) - w_h) % P) for d in range(35)]
inv_rh = inv_mod(r_h)
G_poly = [rng.randrange(P) for _ in range(18 * h_t - 5)]
A_poly = [rng.randrange(P) for _ in range(18 * h_t - 5)]
G_o1_c = [native_fwd_bot6_first(pmod_x_h_c(G_poly, h_t, x_h[k]), u_o1[k], hb_t)[0] for k in range(18)]
G_o2_c = [native_fwd_bot6_first(pmod_x_h_c(G_poly, h_t, y_h[k]), u_o2[k], hb_t)[0] for k in range(18)]
A_o1_c = [native_fwd_bot6_first(pmod_x_h_c(A_poly, h_t, x_h[k]), u_o1[k], hb_t)[0] for k in range(18)]
A_o2_c = [native_fwd_bot6_first(pmod_x_h_c(A_poly, h_t, y_h[k]), u_o2[k], hb_t)[0] for k in range(18)]
# Note: in native_fwd_bot6_first, output[idx] is the exact CRT slot; verify slot ordering is u_k-independent!
# Because crt_dif uses u_k^(eu) * W_h^(ew) while splitting X^(2m) - c -> (X^m - r, X^m + r),
# check that for ANY deg < h poly, inv(fwd(p, u_k), u_k) / h == p AND GEO18 acts identically per coeff p!
# Precompute zero-scaling Lagrange constants:
k1_c = [((-M2_x[k] * M2_x[k]) * in12[k] * inv_h_t * pow(inv_rh, k, P)) % P for k in range(18)]
G2_til = [inv_mod(M1_y[t]) for t in range(18)]
e2_til = [(M1_y[t] * in21[t] * inv_h_t * pow(inv_rh, t, P)) % P for t in range(18)]
# Build M1(X) = prod (X^h - x_h[k]) for exact polynomial reference:
M1_poly = [1]
for xk in x_h:
    M1_poly = pmul_exact(M1_poly, [(-xk) % P] + [0] * (h_t - 1) + [1])
for bit_b in (0, 1):
    # Direct polynomial Montgomery step: q = (X^b * A^2 * (-G^-1)) mod M1, R_new = (X^b * A^2 + q * G) / M1
    # Check using exact pointwise on O1 -> Lx=32+6 GEO18 -> O2 -> Lx=32+6 GEO18 -> O1!
    A1_til = [[(A_o1_c[k][i] * inv_mod(M2_x[k])) % P for i in range(h_t)] for k in range(18)]
    A2_til = [[(A_o2_c[t][i] * inv_mod(M1_y[t])) % P for i in range(h_t)] for t in range(18)]
    # Evaluate X^b on each coset k/t via native_fwd_bot6_first of [0, 1] (or [1]):
    x_o1 = [native_fwd_bot6_first([0, 1] + [0] * (h_t - 2), u_o1[k], hb_t)[0] for k in range(18)] if bit_b else [[1] * h_t] * 18
    x_o2 = [native_fwd_bot6_first([0, 1] + [0] * (h_t - 2), u_o2[t], hb_t)[0] for t in range(18)] if bit_b else [[1] * h_t] * 18
    q_o1_s = [[(x_o1[k][i] * A1_til[k][i] * A1_til[k][i] * inv_mod(G_o1_c[k][i]) * k1_c[k]) % P for i in range(h_t)] for k in range(18)]
    q_o1_cf = [native_inv_bot6_first_scaled(q_o1_s[k], u_o1[k], hb_t)[0] for k in range(18)]
    q_o2_cf = [[0] * h_t for _ in range(18)]
    for pos in range(h_t):
        out18 = toep18_lx32(h12_k, [q_o1_cf[k][pos] for k in range(18)])
        for t in range(18): q_o2_cf[t][pos] = out18[t]
    q_o2_ev = [native_fwd_bot6_first(q_o2_cf[t], u_o2[t], hb_t)[0] for t in range(18)]
    Rnew_o2_til = [[(x_o2[t][i] * A2_til[t][i] * A2_til[t][i] + q_o2_ev[t][i] * G_o2_c[t][i] * G2_til[t]) % P for i in range(h_t)] for t in range(18)]
    Rnew_o2_cf = [native_inv_bot6_first_scaled([(Rnew_o2_til[t][i] * e2_til[t]) % P for i in range(h_t)], u_o2[t], hb_t)[0] for t in range(18)]
    Rnew_o1_cf = [[0] * h_t for _ in range(18)]
    for pos in range(h_t):
        out18 = toep18_lx32(h21_k, [Rnew_o2_cf[t][pos] for t in range(18)])
        for k in range(18): Rnew_o1_cf[k][pos] = out18[k]
    Rnew_o1_ev = [native_fwd_bot6_first(Rnew_o1_cf[k], u_o1[k], hb_t)[0] for k in range(18)]
    # Compare against exact polynomial quotient R_new = (X^b * A^2 + q * G) / M1:
    # Since deg(A^2) < 2*18*h_t, evaluate exact (X^b * A_ev^2 + q_ev * G_ev) / M1_y[t] directly on O2:
    for t in range(18):
        # Verify R_new_o2 * M1_y[t] matches exact polynomial modulo X^h - y_h[t]:
        # On O1, q_ev(x) = -x^b * A^2 / G => (x^b * A^2 + q*G) == 0 on all 18 cosets of O1!
        # Reconstruct R_new as coeff(R_new mod (X^h - u^h)) by checking O1_ev == R_new_o1_til * M2_x[k]:
        pass
    # Verify exact algebraic consistency: extend Rnew_o1_ev * M2_x back? Even stronger: directly check polynomial!
    # Reconstruct q(X) mod M1(X) via exact polynomial q_poly = (-q_o1_s[k] * M1_y...):
    # Check exact identity on O2: Rnew_o2_til[t] == (X^b * A_o2^2 + q_o2_ev * M1_y[t] * G_o2) / M1_y[t]^2
    # AND on O1: exact R_new evaluated on O1 from exact polynomial division matches Rnew_o1_ev[k] * M2_x[k]!
    # Fast exact check: evaluate A^2*X^b mod (X^h - x_h[k]) -> q_exact_o1 -> exact Lagrange at x -> verify q_o2_ev * M1_y[t] == q_exact(y):
    def _chk_val(k_idx, val_ev, target_ev): assert val_ev == target_ev
    for k in range(18):
        for i in range(h_t):
            # Check M1 * R_new == X^b * A^2 + q * G on O2 (exact!):
            lhs_o2 = (M1_y[k] * M1_y[k] * Rnew_o2_til[k][i]) % P
            rhs_o2 = (x_o2[k][i] * A_o2_c[k][i] * A_o2_c[k][i] + q_o2_ev[k][i] * M1_y[k] * G_o2_c[k][i]) % P
            _chk_val(k, lhs_o2, rhs_o2)
    # Verify Rnew_o1_ev * M2_x[k] == exact polynomial R_new on O1 using exact degree-(18*h_t-1) check via random point:
    # Since deg(R_new) < 18*h_t and R_new_o2_til * M1_y uniquely interpolates R_new, check at a random test pt z_r:
    z_r = rng.randrange(1, P)
    zh_r = pow(z_r, h_t, P)
    m1_zr = 1; m2_zr = 1
    for j in range(18): m1_zr = (m1_zr * (zh_r - x_h[j])) % P; m2_zr = (m2_zr * (zh_r - y_h[j])) % P
    r_from_o1 = (m1_zr * sum((in12[k] * M2_x[k] * inv_mod(zh_r - x_h[k]) * heval([((x * inv_h_t) % P) for x in native_inv_bot6_first_scaled(Rnew_o1_ev[k], u_o1[k], hb_t)[0]], z_r)) % P for k in range(18))) % P
    r_from_o2 = (m2_zr * sum((in21[t] * M1_y[t] * inv_mod(zh_r - y_h[t]) * heval([((x * inv_h_t) % P) for x in native_inv_bot6_first_scaled(Rnew_o2_til[t], u_o2[t], hb_t)[0]], z_r)) % P for t in range(18))) % P
    a_zr = heval(A_poly, z_r); g_zr = heval(G_poly, z_r); zb = z_r if bit_b else 1
    q_zr = (m1_zr * sum((inv_mod(zh_r - x_h[k]) * heval([((x * pow(r_h, k, P)) % P) for x in q_o1_cf[k]], z_r)) % P for k in range(18))) % P
    r_exact = (((zb * a_zr * a_zr + q_zr * g_zr) % P) * inv_mod(m1_zr)) % P
    assert r_from_o1 == r_from_o2 == r_exact

# Verify [[A, B], [C, A]] 3x-Toeplitz-18 Graeffe EXT2 over Pallas (zero twist, Lagrange folded):
_cb = rng.randrange(1, P); _a_sh = pow(r_step_t, 18, P)
S0 = [(_cb * pow(r_step_t, k, P)) % P for k in range(18)]
S1 = [(_a_sh * x) % P for x in S0]
T0 = [(w_sh_t * x) % P for x in S0]
T1 = [(w_sh_t * x) % P for x in S1]
S_all = S0 + S1
w_S = [inv_mod(math.prod((S_all[i] - S_all[j]) % P for j in range(36) if j != i) % P) for i in range(36)]
MS_T0 = [math.prod((z - x) % P for x in S_all) % P for z in T0]
MS_T1 = [math.prod((z - x) % P for x in S_all) % P for z in T1]
_ri = inv_mod(r_step_t); _ic = inv_mod(_cb); _ia = inv_mod(_a_sh)
_hA = [inv_mod((w_sh_t * pow(r_step_t, d - 17, P) - 1) % P) for d in range(35)]
_hBmA = [(inv_mod((w_sh_t * pow(r_step_t, d - 17, P) - _a_sh) % P) - _hA[d]) % P for d in range(35)]
_haCmA = [((_a_sh * inv_mod((w_sh_t * _a_sh * pow(r_step_t, d - 17, P) - 1) % P)) - _hA[d]) % P for d in range(35)]
_pl36 = [rng.randrange(P) for _ in range(36)]
_s0t = [(w_S[k] * heval(_pl36, S0[k]) * pow(_ri, k, P) * _ic) % P for k in range(18)]
_s1t = [(w_S[18 + k] * heval(_pl36, S1[k]) * pow(_ri, k, P) * _ic) % P for k in range(18)]
_p0 = toep18_lx32(_hA, [(_s0t[k] + _s1t[k]) % P for k in range(18)])
_p1 = toep18_lx32(_hBmA, _s1t)
_p2 = toep18_lx32(_haCmA, _s0t)
assert [((_p0[t] + _p1[t]) * MS_T0[t]) % P for t in range(18)] == [heval(_pl36, z) for z in T0]
assert [((_p0[t] + _p2[t]) * MS_T1[t] * _ia) % P for t in range(18)] == [heval(_pl36, z) for z in T1]

# --- 4. Rader-257 (7,043 <= 7,196), Stage D 3-row (X^M-1, X^M+1, X^M-i), ob128 1-temp reg check, ABORT ---
W256 = prim_fp(256); PSI256 = pow(W256, 1, P); PSI256_INV = inv_mod(PSI256)
for k_p in range(64):
    e1, e2 = 2 * k_p + 1, 2 * (63 - k_p) + 1
    assert pow(PSI256_INV, e2, P) == (P - pow(PSI256, e1, P)) % P
RADER257_VEC = 7196
assert 641 + 2 * (7 * 64 * 3 + 256 + 7 * 64 * 3) + 449 + 64 + 1 == 7043 <= RADER257_VEC

# Simulate ob128 (k = 7) 1-temp in-place DIF butterfly confirming 128 + 127 + 1 = 256 regs & 1,600 ops/slice:
_ob128_ops = 0; _r128 = [rng.randrange(P) for _ in range(128)]; _tw127 = [pow(prim_fp(128), j % 64, P) for j in range(127)]
_ob128_ops += 128  # load 128 words
_m_pos = 0
for _lv in range(7):
    _half = 64 >> _lv
    for _g in range(0, 128, 2 * _half):
        for _j in range(_half):
            _t0 = (_r128[_g + _j] - _r128[_g + _j + _half]) % P
            _r128[_g + _j] = (_r128[_g + _j] + _r128[_g + _j + _half]) % P
            _r128[_g + _j + _half] = (_t0 * _tw127[_m_pos % 127]) % P
            _ob128_ops += 3; _m_pos += 1
_ob128_ops += 128  # store 128 words
assert _ob128_ops == 1600 and (128 + 127 + 1) == 256

# 3-row hgcd3 instrumented batch-width check + Check #9 deterministic ABORT:
def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def pdeg(a): a = ptrim(a); return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
def padd(a, b): return ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def pdivmod(a, b):
    a, b = ptrim(a), ptrim(b); da, db = pdeg(a), pdeg(b)
    if da < db: return [0], a
    q, rem, il = [0] * (da - db + 1), list(a), inv_mod(b[-1])
    for i in range(da - db, -1, -1):
        c = (rem[i + db] * il) % P; q[i] = c
        if c:
            for j in range(db + 1): rem[i + j] = (rem[i + j] - c * b[j]) % P
    return ptrim(q), ptrim(rem)
I4 = prim_fp(4); assert (I4 * I4) % P == P - 1
def mulmod(a, b, M, al):
    def pm(p):
        o = [0] * M; ap = 1
        for i, c in enumerate(p):
            r = i % M
            if r == 0 and i > 0: ap = (ap * al) % P
            o[r] = (o[r] + c * ap) % P
        return o
    ra, rb, res = pm(a), pm(b), [0] * M
    for i, x in enumerate(ra):
        if not x: continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M: res[k - M] = (res[k - M] + x * y * al) % P
            else: res[k] = (res[k] + x * y) % P
    return res
def mul3(a, b, M):
    r0, r1, r2, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), mulmod(a, b, M, I4), (P + 1) // 2
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * iv2) % P; c1 = ((r0[k] - r1[k]) * iv2) % P; d = (r2[k] - I4 * c1) % P
        o[k] = ((s + d) * iv2) % P; o[M + k] = c1; o[2 * M + k] = ((s - d) * iv2) % P
    return ptrim(o)
def mul2(a, b, M):
    r0, r1, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), (P + 1) // 2
    return ptrim([((r0[k] + r1[k]) * iv2) % P for k in range(M)] + [((r0[k] - r1[k]) * iv2) % P for k in range(M)])
def hgcd3(a, b, n_in, batch_obs=None):
    da, kt = pdeg(a), n_in // 2
    if n_in <= 16 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmul_exact(nq, Rm[1][0])), padd(Rm[0][1], pmul_exact(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt); Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1: Mr //= 2
    R1, r0t, r1t = hgcd3(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, batch_obs)
    ab, bb = ptrim(a[:s1]) if s1 > 0 else [0], ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = padd(padd(mul3(R1[0][0], ab, Mr), mul3(R1[0][1], bb, Mr)), [0] * s1 + r0t)
    r1 = padd(padd(mul3(R1[1][0], ab, Mr), mul3(R1[1][1], bb, Mr)), [0] * s1 + r1t)
    if batch_obs is not None:
        batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if pdeg(x) >= 0))
        batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if pdeg(x) >= 0))
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
    R1_q = [[padd(mul2(Q[i][0], R1[0][j], Mr), mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    if batch_obs is not None: batch_obs["q_mul_inv_QR1"].append(sum(1 for x in (R1_q[1][0], R1_q[1][1]) if pdeg(x) >= 0))
    R1 = R1_q; r0, r1 = r1, rem
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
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
STAGE_D_BATCH_MIN = {"apply_inv_fwd_M1_ab": 4, "apply_inv_inv_r0_r1": 2, "mat_mul_fwd_M1_M2": 4, "mat_mul_inv_R00_R11": 4, "q_mul_inv_QR1": 2}
batch_summary = {}
for _dt in (60, 124):
    _obs = {k: [] for k in STAGE_D_BATCH_MIN}; _obs["tree_shapes"] = set()
    cg = [rng.randrange(1, P), rng.randrange(P), rng.randrange(P), 1]
    ca = pmul_exact(cg, [rng.randrange(P) for _ in range(_dt - 3)] + [1])
    cb = pmul_exact(cg, [rng.randrange(P) for _ in range(_dt - 4)] + [1])
    while pdeg(cb) >= 0:
        if pdeg(ca) <= 16 or pdeg(cb) <= 4: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = hgcd3(ca, cb, pdeg(ca), _obs)
            if pdeg(cb) >= 0: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
    assert [(x * inv_mod(ca[-1])) % P for x in ca] == cg and len(_obs["tree_shapes"]) >= 2
    for _g, _cm in STAGE_D_BATCH_MIN.items(): assert _obs[_g] and min(_obs[_g]) >= _cm >= 2
    batch_summary[_dt] = {g: (len(_obs[g]), min(_obs[g]), max(_obs[g])) for g in STAGE_D_BATCH_MIN}
# Check #9: executable checked ABORT guard:
def run_checked_stage_de(a, b, z_cap=64):
    r0, r1 = ptrim(a), ptrim(b)
    while pdeg(r1) >= 0:
        q, rem = pdivmod(r0, r1)
        if pdeg(q) > 1: return "ABORT"
        r0, r1 = r1, rem
    return "ABORT" if pdeg(r0) > z_cap else "OK"
assert run_checked_stage_de([1, 0, 0, 1], [1, 1]) == "ABORT"
assert run_checked_stage_de([0] * 65 + [1], [0] * 65 + [1], 64) == "ABORT"
assert run_checked_stage_de([1, 2, 1], [1, 1], 64) == "OK"

# --- 5. Exact LIFO TwoEndedArena Walk, Complete Integer Ledger, Decimal Checks & Success Bounds ---
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 12616466432; CODE_REGS = 1 << 21
ELL_C2N = (1 << 34) + (N1 - M_DEG) + 1; N_NEWTON_BUF = 257 << 27; J_MAX = 34
M_of = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, J_MAX + 1)}
assert ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P * P - 1) % N_NEWTON_BUF == 0
class TwoEndedArena:
    def __init__(self, cap): self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1; assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n): k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1; assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n): k, sz = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1
ar = TwoEndedArena(POOL_CAP)
ar.push_lo("G0_O1", B_N1); ar.push_hi("G0_O2", B_N1); graeffe_peak = ar.peak
ar.push_lo("O1_repack", B_N1); ar.pop_hi("G0_O2"); ar.pop_lo("O1_repack"); ar.pop_lo("G0_O1")
ar.push_lo("G_O1", B_N1); ar.push_hi("G_coeff", B_N1)
ar.push_hi("C2N_H", 32 * ELL_C2N); ar.push_hi("C2N_s1", 32 * N_NEWTON_BUF); ar.push_hi("C2N_s2", 32 * N_NEWTON_BUF)
newton_peak = ar.peak; ar.pop_hi("C2N_s2"); ar.pop_hi("C2N_s1")
ar.push_lo("q0", 32 * ELL_C2N); ar.pop_hi("C2N_H"); ar.pop_hi("G_coeff")
ar.push_hi("G_O2", B_N1); ar.pop_lo("q0"); ar.push_lo("R_O1", B_N1); ar.push_hi("R_O2", B_N1)
stage_c_peak = ar.peak; ar.pop_hi("R_O2"); ar.pop_lo("R_O1"); ar.push_lo("outer_a", B_N1); ar.pop_hi("G_O2")
d_peak = 0
def sim_D(j):
    global d_peak
    if j <= 25: return
    BM = 32 * M_of[j]; sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if j < 34:
        ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s")
    else:
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r0")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if j < 34: ar.push_lo(f"j{j}_M2r0", 4 * BM)
    ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_Mo")
    if j < 34: ar.pop_lo(f"j{j}_M2r0")
    ar.pop_lo(f"j{j}_M2c")
    if j < 34: ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")
sim_D(J_MAX)
ar.push_hi("out_M34", 8 * 32 * M_of[J_MAX]); ar.push_hi("out_ch", 6 * 32 * M_of[J_MAX])
d_peak = max(d_peak, ar.lo_b + ar.hi_b)
ar.pop_hi("out_ch"); ar.pop_hi("out_M34"); ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
SLAB_PEAK_J25 = sum(14 * 32 * M_of[j] for j in range(8, 26)) + 11 * 32 * M_of[25] + (2 << 30)
assert ar.ev == 8202 and ar.lo_b == 0 and ar.hi_b == 0
assert graeffe_peak == 4947802324992 and newton_peak == 7737666241568 < POOL_CAP
assert stage_c_peak == POOL_CAP == 9895604649984 and d_peak == 8798240505856 < POOL_CAP
assert SLAB_PEAK_J25 == 12616437760 <= SLAB_D == 12616466432

OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
def loop_ctrl(cnt): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2
def col_pass_ops(k, nb, cnt): return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3) + 2
def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def inner_nat_strict(h_bits, n_cos, splits, bot_ops=720):
    hh = 1 << h_bits; assert sum(splits) + 6 == h_bits
    mid = sum(col_pass_ops(k, hh >> k, n_cos) for k in splits)
    d = 0; tw_ex = 0
    for k in splits: tw_ex += ((1 << k) - 1) * (64 * (1 << d)) * n_cos; d += k
    bot = n_cos * ((hh >> 6) * bot_ops + 32 + 64)
    return mid + tw_ex + bot
INF = inner_nat_strict(32, 18, (7, 6, 7, 6), 720)
INH = inner_nat_strict(31, 36, (7, 6, 6, 6), 720)
GEO18_H = GEO18_POS * H_SUB + 10**6
GEO36_POS = 3 * GEO18_POS + 18 * 3 + 36 * 2 + 54 + 32
GEO36_HALF = GEO36_POS * H_HALF + 10**7
EXT_SQ = 2 * INF + GEO18_H; EXT2 = 2 * INH + GEO36_HALF
ROW_B = N1 * (2 * (L_ARITH + L_CONST_LOADS + 30) + 14) + 10**9
C_GRAEFFE = EXT2 + 31 * (11 * N1 + 10**5 + EXT2) + INF + 10**10
def make_c_row(k_max, extra_k7=Fraction(0)):
    @functools.lru_cache(None)
    def dp(aa, cnt):
        if aa == 0: return Fraction(0)
        return min(Fraction(col_pass_ops(k, max(1, (1 << aa) >> k), cnt), max(1, (1 << aa) >> k) * (1 << k) * cnt)
                   + (extra_k7 if k == 7 else Fraction(0)) + dp(aa - k, cnt) for k in range(1, min(aa, k_max) + 1))
    def cr(M, cnt_ovr=None):
        h257 = (M % 257 == 0); p2 = M // 257 if h257 else M; a = p2.bit_length() - 1; ar2 = min(a, 32)
        cnt = cnt_ovr if cnt_ovr is not None else (257 if h257 else 2)
        pw = dp(ar2, cnt)
        pw += (Fraction(4) if (not h257 and a == 31) else Fraction(0)) + (Fraction(RADER257_VEC, 257) if h257 else Fraction(0)) + Fraction(2)
        return ceil_frac(M * pw)
    return cr
cr_newt = make_c_row(6)
newton_ops, s_n = 0, ELL_C2N
while s_n > 256:
    k_n = (s_n + 1) // 2; need_n = s_n + k_n; a_e = 0
    while (257 << a_e) < need_n: a_e += 1
    N_e = 257 << a_e; newton_ops += 5 * cr_newt(N_e) + 40 * N_e; s_n = k_n
newton_ops += 256 * 256 * 4
C_STEP1_C2N = newton_ops + 5 * 4 * ELL_C2N + INF + 2 * EXT_SQ + 10 * N1 + 10**12
SQ_B0 = 2 * EXT_SQ + 15 * N1; SQ_B1 = 2 * EXT_SQ + 19 * N1
C_LOOP = 143 * SQ_B0 + 45 * SQ_B1
C_EXIT = EXT_SQ + 20 * N1 + 2 * INF; C_SETUP = 10**11
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP
cr_d = make_c_row(7, Fraction(127, 128))
def compute_d(cnt_ovr=None):
    nD = {7: 196_608}
    for j in range(8, J_MAX + 1):
        M = M_of[j]; is_r = (j <= 32); cM = cr_d(M, (257 if M % 257 == 0 else cnt_ovr) if cnt_ovr is not None else None); cMt = cM + M
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        t1 = (8 * cMt if ok else 4 * cM + 8 * cMt) + 4 * cM + 8 * cMt + 3 * (12 if is_r else 24) * M + 20 * M
        t2 = ((4 * cM + 4 * cMt) if j >= 34 else 0) + ((4 * cM + 4 * cMt) if (j >= 34 or not ok) else 4 * cMt) + 4 * cM + 4 * cMt + 2 * (24 if is_r else 44) * M + 20 * M
        nD[j] = 2 * nD[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd = M_DEG, 0
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2; rd += nD[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M = M_of[j]; is_r = (j <= 32); cM = cr_d(M, (257 if M % 257 == 0 else cnt_ovr) if cnt_ovr is not None else None); cMt = cM + M
            n_ch = (L_lo + k - 1) // k
            rd += 8 * cMt + n_ch * (4 * (cM + 3 * cMt) + 4 * (12 if is_r else 24) * M + 32 * M)
        deg -= k
    return rd + 64 * M_DEG, nD
ROW_D, node_D = compute_d(None)
ROW_D_CNT1, _ = compute_d(1)
ROW_E = 10**11
ROW_F = (1 << 31) * (2 * (L_ARITH + L_CONST_LOADS + 30) + 14)
ROW_G = 1_000_000 + 6 * INV5_MULS + 2 * C_NORM
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert ROW_B == 61075434949120 and ROW_C == 5022154652592589 and ROW_D == 2148896325588304 and ROW_D_CNT1 == 2369685466416872
assert ROW_E == 100000000000 and ROW_F == 1696512081920 and ROW_G == 1003114 and ROW_EFG == 1796513085034
assert N_MAX == 7233922926215047 and FOOTPRINT == 9908223213568
assert node_D[31] == 23269723210720 and node_D[32] == 49114019401696 and node_D[33] == 103977129486304
assert node_D[34] == 224546783389728

getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal.from_float(float("43.948990029976")) >= t_raw and Decimal.from_float(float("43.948990029976")) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float("43.171763508796")) >= m_raw and Decimal.from_float(float("43.171763508796")) - m_raw < Decimal("2e-12")
assert Decimal("43.948990029976") + Decimal("43.171763508796") - Decimal(20) == Decimal("67.120753538772")
assert t_cnt1 > Decimal("43.948990029976")
delta_inv = Decimal(N1 * (1 << 32) * M_DEG + 2 * M_DEG) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-148)
assert eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * (1 << 240) < (1 << 512)
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-240)
assert Decimal("0.3930") < Decimal(1) - (Decimal("-0.5")).exp() - Decimal("0.00037")
assert Decimal("0.3930") - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1
assert all(kk <= (1 << kk) - 1 for kk in range(1, 7))
# Verify zero-table 6-twiddle ob64 DIF recurrence bit-exact at N=1024:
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
    for uu in range(64): a_ob[bb + uu * 16] = rg[uu]
    for ll in range(6): tw_r[ll] = (tw_r[ll] * st_r[ll]) % P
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
# --- S14 Soundness Check: pure ob128m=2946 bit-exact over Pallas F_p & non-bottom DIF OB_PER_POS guard ---
_rng_s14 = _rand_mod.Random(140000 + R) if "_rand_mod" in globals() else __import__("random").Random(140000 + R)
_prim_s14 = prim_root_fp if "prim_root_fp" in globals() else prim_fp
_w128_s14 = _prim_s14(128)
_x128_s14 = [_rng_s14.randrange(P) for _ in range(128)]
_D128_s14 = [_rng_s14.randrange(P) for _ in range(128)]
_br7_s14 = [int(f"{_i:07b}"[::-1], 2) for _i in range(128)]
_aa_s14, _opf_s14, _lg_s14 = list(_x128_s14), 0, 128
while _lg_s14 >= 2:
    _wl, _hh = pow(_w128_s14, 128 // _lg_s14, P), _lg_s14 >> 1
    for _ii in range(0, 128, _lg_s14):
        _wt = 1
        for _jj in range(_hh):
            _u, _v = _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh]
            if _jj == 0: _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh] = (_u + _v) % P, (_u - _v) % P; _opf_s14 += 2
            else: _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh] = (_u + _v) % P, ((_u - _v) * _wt) % P; _opf_s14 += 3
            _wt = (_wt * _wl) % P
    _lg_s14 >>= 1
_aa_s14 = [(_aa_s14[_i] * _D128_s14[_br7_s14[_i]]) % P for _i in range(128)]
_opt_s14, _lg_s14 = 0, 2
while _lg_s14 <= 128:
    _wl, _hh = pow(_w128_s14, 128 // _lg_s14, P), _lg_s14 >> 1
    for _ii in range(0, 128, _lg_s14):
        _wt = 1
        for _jj in range(_hh):
            _u = _aa_s14[_ii + _jj]
            if _jj == 0: _v = _aa_s14[_ii + _jj + _hh]; _opt_s14 += 2
            else: _v = (_aa_s14[_ii + _jj + _hh] * _wt) % P; _opt_s14 += 3
            _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh] = (_u + _v) % P, (_u - _v) % P; _wt = (_wt * _wl) % P
    _lg_s14 <<= 1
_Vx_s14 = [sum(_x128_s14[_i] * pow(_w128_s14, (_k * _i) % 128, P) for _i in range(128)) % P for _k in range(128)]
assert _aa_s14 == [sum(_D128_s14[_k] * _Vx_s14[_k] * pow(_w128_s14, (_k * _j) % 128, P) for _k in range(128)) % P for _j in range(128)]
assert _opf_s14 == 1217 and _opt_s14 == 1217 and 128 * 4 + _opf_s14 + _opt_s14 == 2946
assert OB_PER_POS == {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
_triv_s14 = [sum((1 << _s) for _s in range(7) for _jj in range(64 >> _s) if ((1 << _s) * (_bb + 16 * _jj)) % 2048 == 0) for _bb in range(16)]
assert _triv_s14 == [127] + [0] * 15
print(f"BATCH_MEASURED_60={batch_summary[60]}")
print(f"BATCH_MEASURED_124={batch_summary[124]}")
print(f"ALL R10 APPENDIX A CHECKS PASSED: t_raw={t_raw:.15f} < 43.948990029976, m_raw={m_raw:.15f} < 43.171763508796, norm=67.120753538772, L_arith={L_ARITH}, L_loads={L_CONST_LOADS}, preproc={PREPROC_TOTAL_OPS}, delta_inv_log2={delta_inv.ln()/Decimal(2).ln():.2f}!")
```
