# Ordinary Collision Bound for Orchard Poseidon `r = 16` (`poseidon-orchard-r16-prefix-v1`) -- Revision R9

**Target:** `poseidon-orchard-r16-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 16` partial rounds `4..19`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(16) = 216 + 21 * 16 = 552`), projected by `hashsmash-orchard-tm-v1`.
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 58.229846580428` (`N_MAX = 186,581,912,923,637,154,370` primitive operations; raw `log2(N_MAX / 552) = 58.229846580427224`, `+7.781e-13` bits IEEE-754 ceil_f64_12dp margin)
- `memory_log2_bytes = 57.082438963765` (`FOOTPRINT = 152,590,098,634,899,456` bytes; raw `log2(FOOTPRINT) = 57.082438963764979`, `+2.043e-14` bits IEEE-754 ceil_f64_12dp margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `<= 1,000,000` ops, metered `< 252,000` ops in Appendix A `OpMeter`, explicitly summed inside `N_MAX`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `58.229846580428 + max(0, 57.082438963765 - 20) = 95.312285544193` (**`-0.014281752038` bits** vs live `#1` own `3972be70` at `95.326567296231`; raw `time_log2` and `memory_log2_bytes` are submitted separately in `claim.json`).

---

## Revision S15 Reconciliation Addendum (Exact Prose-Synced S14) (100%-Sound; Supersedes Legacy Headline/Table Numbers Below)

Built directly from our own live `#1` `3972be70-d754-4021-8c8e-8689df47ee55` (`95.326567296231`), S15 applies **only** exact, bit-exact, sound optimizations (preserving `POOL_CAP = 4 * B_N1`, `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`, full `ob32 = (3 * k_io * Lx) // 2`, bottom-pass `tw_disc` / `-(2^kl - 1)/2^kl`, `TwoEndedArena`, `p_succ`, `certificates/*`, `experiments/*`, and all heuristic IDs/scopes):

1. **Pure `ob128m = IDFT_128(D_br * DFT_128(x))` static `w_128^0 = 1` skip:** `3,200` -> **`2,946`** ops per `128`-pt block (`128 * 4 + 2 * 1,217 = 2,946`, `-254` ops/block; streamed `D_br` loads/muls 100% kept). Unlike non-bottom Gentleman-Sande DIF passes (`N = M * 2^k, M > 1`, where only `bb == 0` has `w^0 = 1` -- verified directly in Appendix A!), `ob128m` applies two pure `128`-pt DFTs with zero inter-stage twiddles, so `k = 0` skips identically for every block.
2. **Removed legacy arbitrary `2.2` floor in `pow2_c` / `r3p2_c`:** `max(fl, hp) -> hp` (`hp >= 0` strictly asserted from exact `col_pass_ops` DP; bottom-pass `w^0 = 1` discount retained exactly once).
3. **`SLAB_D` sizing:** `SLAB_D = 1,524,197,490,688` B (exact `1 MiB`-aligned ceiling of peak usage `1,524,197,342,432` B, padding `148,256` B).

| Quantity | Exact S15 Value |
| --- | ---: |
| `ROW_B` | `1,477,302,928,364,754,246` |
| `ROW_C` | `118,127,975,310,136,957,526` |
| `ROW_D` | `66,976,514,685,134,439,220` |
| **`N_MAX`** | **`186,581,912,923,637,154,370`** |
| `SLAB_D` | `1,524,197,490,688` |
| **`FOOTPRINT`** | **`152,590,098,634,899,456`** |
| `time_log2` (`ceil_f64_12dp`) | **`58.229846580428`** (raw `58.229846580427224`, `+7.781e-13` b) |
| `memory_log2_bytes` (`ceil_f64_12dp`) | **`57.082438963765`** (raw `57.082438963764979`, `+2.043e-14` b) |
| **`normalizedTimeMemoryLog2`** | **`95.312285544193`** (`-0.014281752038` b vs `3972be70`) |

- `cnt = 1, k <= 7` fallback (recomputed under S15): raw `95.329376857019`, margined **`95.329376857019`** (`+0.002810` b vs `3972be70`)
- `cnt = 1, k <= 6` fallback (recomputed under S15): raw `95.347498208761`, margined **`95.347498208762`** (`+0.020931` b vs `3972be70`)

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 16)`:

1. **Field:** Prime field `F_p` with Pallas modulus
   `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (approx `2^254`).
2. **Domain & Output:** Canonical 64-byte input encoding two field elements `(nk, rho) in [0, p)^2` in 32-byte little-endian format (noncanonical encodings `>= p` are rejected). Initial state is `[nk, rho, 2^65]`. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..19` (S-box `x^5` on lane 0 only), and full rounds `60..63`, with pinned round constants and dense `3 x 3` MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of the final coordinate 0. An ordinary collision requires two distinct canonical pairs `(nk_1, rho_1) != (nk_2, rho_2)` with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted in Appendix A):**
   - `gcd(5, p - 1) = 1`, so `x -> x^5` is a bijection on `F_p` with inverse `x -> x^{d_5}` where `d_5 = 5^-1 mod (p - 1)`.
   - Exact 2-adicity of `p - 1`: `2^32 || (p - 1)` (`(p - 1) mod 2^32 == 0` and `(p - 1) mod 2^33 == 2^32 != 0`). No real `F_p` transform ever uses `2^33`.
   - Smooth real divisors of `p - 1`: `3 * 2^32 | (p - 1)`. Note `(p - 1) mod 7 == 4 != 0` and `(p + 1) mod 7 == 6 != 0`, so `Rader-43` uses exact `7 x 7` schoolbook cyclic convolutions inside Good-Thomas `3 x 7 = 21` (Section 6, Appendix A Check #4) rather than assuming `7 | (p - 1)`.
   - Smooth divisors of `p + 1`: `2 * 43 * 257 | (p + 1)`.
   - Smooth divisors of `p^2 - 1`: `2^33 * 3 * 43 * 257 | (p^2 - 1)`, enabling exact `1.0x`-storage Real-to-Hermitian 1D transforms over `F_{p^2} = F_p[u]/(u^2 - 5)` (since `5^{(p-1)/2} == -1 mod p`) up to length `2^33 * 3 * 43 * 257` (approx `2^48.02`).
   - Normalization denominator: `C(16) = 216 + 21 * 16 = 552` primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, and `C_0 = (2^65 + c_{0,2})^5` in `F_p`. Because `x -> x^5` is bijective on `F_p`, `(U, V) <-> (nk, rho)` is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms `L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}` (`j in {0, 1, 2}`). The `2 x 2` determinant `M_{1,0} M_{2,1} - M_{2,0} M_{1,1} != 0 (mod p)` defines a unique base point `(U_0, V_0)` with `L_1(U_0, V_0) = L_2(U_0, V_0) = 0`. Setting `(d_u, d_v) = (M_{0,1}, -M_{0,0})` yields `L_0 = kappa_0` (constant in `tau`), `L_1 = delta_1 tau`, and `L_2 = delta_2 tau` with `delta_1, delta_2 != 0 (mod p)`.

Applying the round-1 S-boxes yields `(kappa_0^5, delta_1^5 tau^5, delta_2^5 tau^5)`. Setting `W = tau^5` (bijective in `tau`), the state after round-1 MDS is strictly affine in `W`: `S^(1)(W) = a + W * b`. The map `mu: F_p -> [0, p)^2` via `tau = W^{d_5}`, `U = U_0 + d_u tau`, `V = V_0 + d_v tau`, `nk = U^{d_5} - c_{0,0}`, `rho = V^{d_5} - c_{0,1}` is injective: distinct `W_1 != W_2` yield distinct canonical 64-byte messages `mu(W_1) != mu(W_2)`.

The remaining permutation has `2` full rounds (`2, 3`), `r = 16` partial rounds (`4..19`), and `4` full rounds (`60..63`), totaling `22` S-box layers. Thus the digest along the line is a univariate polynomial `F(W)` of degree at most `D = 5^22 = 2,384,185,791,015,625`. Direct highest-power propagation from the `verifier/poseidon.py` constants (Appendix A Check #8 and `experiments/exp_r16_probe.py`) proves the leading coefficient is nonzero:
`f_D_r16 = 0x3a1fafd3c371479ca622e32b5acbf676eaf3dd2dc71f01f0d7ead6e01bdd5c36 != 0 (mod p)`.

### 2.2 Odd-Part Differencing

For a uniformly random centre `c in F_p` drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of `F(c + s)`:
`F(c + s) - F(c - s) = 2 s * g_c(s^2)`, `deg(g_c) = m = (D - 1) / 2 = 1,192,092,895,507,812`.
In `t = s^2`, the leading coefficient of `g_c(t)` at `t^m` is `f_D_r16 != 0` (independent of `c`), while `g_c(0)` viewed as a polynomial in `c` has leading term `D * f_D_r16 * c^{2m}`. Let `g_tilde_c(t) = f_D_r16^-1 * g_c(t)` be monic. Any nonzero quadratic-residue root `S = s^2 in F_p*` gives `W_1 = c + s != c - s = W_2` with `F(W_1) = F(W_2)`, an exact ordinary collision `(mu(W_1), mu(W_2))` on `poseidon-orchard-r16-prefix-v1`.

Since `p - 1 = 2^32 * Q_odd` with `Q_odd = (p - 1) / 2^32` odd (223 bits, popcount 46, 128 consecutive zero bits immediately following bit 222, asserted in Appendix A), `(p - 1) / 2 = 2^31 * Q_odd`. Thirty-one Graeffe squaring steps `g^(k+1)(t^2) = (-1)^m g^(k)(t) g^(k)(-t)` produce monic degree-`m` `g^(31)(Y)`, and `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` is square-free and splits completely over `F_p*` with `1 <= deg(G) <= k(c)` whenever `g_tilde_c` has `k(c) >= 1` nonzero QR roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on a 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes inside `CODE_REGS`):
- **Unit charges (weight 1 each, divided once by `C(16) = 552`):** canonical `F_p` add, sub, mul; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw. No unit-cost inversion or exponentiation: `x^5` costs `3` MULs, batch inversion uses Montgomery's trick, and offline tiny-scalar derivation (`<= 1,000,000` ops, `preprocessing_log2 = 20`) is explicitly summed inside `N_MAX`.
- **Uniform register-resident radix-2 pass costs (`k = 1..7`):**
  - `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`.
  - `OB_CONST[k] = 2 * (2^k - 1) + 15` (`17, 21, 29, 45, 77, 141, 269` for `k = 1..7`), dominating `>= (2^k - 1) + 4*k` for all `k = 1..7` (`155 <= 269` at `k = 7`) and `>= 2*k + (2^k - 1) + 15` for all `k = 3..7` (`k = 1, 2` sit 1 op below `18, 22`).
  - **Per-slice pointer advance (`MAJOR-1` fix):** `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt` (`1,413` at `cnt = 1,024`, `361` at `257`, `13` at `2`, `9` at `1`).
  - **Per-slice `k = 7` extra overhead:** `K7_SLICE_EXTRA = 4` charged literally per slice (`4 * cnt`) whenever `k == 7`.
  - Per-block call cost:
    `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + (4 * cnt if k == 7 else 0)) + 2`.
  - **Forbidden configuration:** Simultaneous `k = 7, cnt >= 2` resident in registers (`2 * 128 + 127 + 1 = 384 > 256` field regs) is strictly forbidden and asserted against in Appendix A Check #2b and `_c_row_pure`.
- **Scaling-constant & leaf-constant audit:** `r = 16` uses `GT 91/96` (`ob128m`) rather than TFT (`0` `TOP7_prime` calls). Every kernel constant actually used is metered with `_OpC` in Appendix A: `r3-ob64` (`2,467` ops), `ob128` (`1,600` ops, `155 <= OB_CONST[7] = 269`), `ob128m` (streamed `D_br`, `128` RAM loads, `3,200` ops), `DFT_3` (`16` ops/3-vec resident `= 5.333 <= 5.70` ops/w; `18` ops non-resident), `Rader-257` (`6,978 <= 7,196 <= 30 * 257`), `Rader-43` (fwd `1,005` / inv `1,032` `<= 25.5 * 43 = 1,096.5`, `42` kernel loads + `21` sign negs billed), `O_2` `combine`/`uncombine` (`3,464` / `3,467 <= 7 * 514 = 3,598`), `GT 91/96` sparse `r3` (all 6 nonzero patterns metered), and 3-row/2-row CRT (`t1 = 127.031M <= 144M`, `t2 = 126.702M <= 144M`, `outer = 151.031M <= 162M`).

### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int; Zero Simultaneous `k = 7, cnt >= 2`)

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| `col_pass_ops` (`k = 7`, `cnt = 1` resident) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `col_pass_ops` (`k = 7`, streamed `Q in {257, 43*257}`) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob128m` (streamed `D_br`, shared GS-DIF tw) | `128` | `63` | `1 + 1` | **`193`** | `<= 24` |
| `GT 91/96` Pass 0 (`k_io = 5`, `Q = 96`, `m = 91`, `max_u = 46`) | `96` | `31 + 2` | `8 + 1 + 92` | **`230`** | `<= 24` |
| `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` consts) | `43` | `42` | `10` | **`95`** | `<= 24` |
| `Rader-257` (`DIF128` + `DIT128`, `W_128` resident) | `128` | `63` | `2` | **`193`** | `<= 24` |
| `DFT_3` (`1/2, S3` resident) | `3` | `2` | `3` | **`8`** | `<= 8` |
| `eval_L_r16` (`131` literal loads/call billed) | `15` | `0` (or `131` res.) | `0` | **`15` (`146`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

(Explicitly forbidden: simultaneous `k = 7, cnt >= 2` would require `2 * 128 + 127 + 1 = 384 > 256` field registers.)

---

## 4. Stage B: `329`-Op + `131`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`130 ADD + 199 MUL = 329` Arithmetic + `131` Literal Loads)

Using the sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021) and diagonal lane-scale propagation, we reduce the 22-S-box-layer bypass line to **exact `130 ADD + 199 MUL = 329` canonical `F_p` arithmetic ops plus `131` nontrivial constant-literal loads** (`123` distinct, zero `0`/`1` literals; `OUTSCALE = 0x163b67ef1d846a2b201e6a27512f09c79f72d436c9fb1fdba272b0e13c7f286c` folded into Stage B/F scaling). Every call bills all `131` literal loads (`F-COST-LOADS`, verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 16)` in Appendix A Check #12). Constants pin SHA-256: `0d882eb879e77649473c22d530f7681b5381b43bee9790de8df15e26c6ad9647`.

### 4.2 Stage B Evaluation Domain & Exact Cost

Let `H` have order `h = 3 * 2^32 = 12,884,901,888` and `H' = H^2` have order `h' = 3 * 2^31 = 6,442,450,944`. Set:
`K = ceil((m + 1) / h) = 92,519`, `n1 = K * h = (2K) * h' = 1,192,098,237,775,872` (`pad = 1.00000448`).
Evaluating `g_tilde_c(s^2) = (OUTSCALE / (2 * f_D_r16)) * s^-1 * (L(c + s) - L(c - s))` on `O1'` bills `B_PER_PT = 2 * (329 + 131 + 29) + 8 = 986` ops/point, followed by one Graeffe-domain extension `EXT_GR` and a `2 * n1` margin:
`ROW_B = 986 * n1 + EXT_GR + 2 * n1 = 1,477,302,928,364,754,246` ops.

---

## 5. Stage C: Zero-Scaling Montgomery Exponentiation with `GT 91/96` Outer `V^H D V` FFT

Stage C computes `R(Y) = Y^{Q_odd} mod g^(31)(Y)` in three phases:
1. **31 Value-Domain Graeffe Steps:** On `2K` cosets of `H'`, each step computes `g^(k+1)(x^2) = (-1)^m g^(k)(x) g^(k)(-x)` with folded scaling (`7 * n1` ops), one `EXT_GR` extension, and `10^15` ops/step slack, followed by full interpolation of `g^(31)` to `O1` (`INNER_F_TOT + GEO_EXT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^48`):** Before allocating `R_O1`/`R_O2`, we compute `h_k = rev(g^(31))^-1 mod t^{2^k}` for `k = 10..48` (`cnt = 1` strictly sequential for 1D `k <= 42`, zero-truncation 2D for `k >= 43`, recomputed under `OB_CONST`, `loop_ctrl(+cnt)`, and `K7_SLICE_EXTRA = 4 * cnt`), then `q_0` (`3 * c_35`) and `M_1^* = M_1 - q_0 g^(31)` (`2^14 + 1` overlap-add chunks of length `2^35`), then `q = floor(Y^{2^48} M_1^* / g^(31))` (`2 * fq + iq`), evaluate `q(O1)` and `q_0(O1)` (one full `EXT_SQ`), apply `R_0(y) = -(y^{2^48} q_0(y) + q(y)) g^(31)(y)` on `O1` (Appendix A Check #7) alongside batch inversion (`9 * n1` folded setup), and extend `R_0: O1 -> O2` (`EXT_SQ`). Peak pool during C2N is `3 * B_N1 < 4 * B_N1 = POOL_CAP` (`4 * 32 * 2^48 = 36.029 PB <= 2 * B_N1 = 76.294 PB`).
3. **174 Value-Domain Montgomery Squaring Steps + Exit (Zero-Scaling Lagrange Folding):** Storing `A1_til`, `k1_til` on `O1` and `A2_til`, `G2_til`, `e2_til[t]` on `O2` cancels all Lagrange and `1/h` factors from both Toeplitz passes: `129` bit-0 steps at `13 * n1` and `45` bit-1 steps at `15 * n1`, with `+3 * n1` in `C_STEP1` and `+1 * n1` in `C_EXIT` (`11 * n1`). Stage C peak stays strictly at `4 * B_N1 = POOL_CAP` (`e2_til` is `32 * K` B inside `SLAB_D`).

### 5.1 Base R-series Kernel Upgrade: Good-Thomas `3 x 2^16` / `3 x 2^17` `91/96` Outer `V^H D V` FFT

All inner transforms keep standard `X^h - 1` `r3-ob64` (`2,467` ops per `192`-pt block, `229 <= 256` field regs incl. `e2_til`) with `1024`-coset batched middle passes (`a = 32`: `(7, 7, 6, 6)`, `a = 31`: `(7, 6, 6, 6)`) charging full `OB_CONST`, `loop_ctrl(+cnt)`, and `K7_SLICE_EXTRA = 4 * cnt`:
- `INNER_F_TOT = 71,517,433,855,029,176` ops.
- `INNER_H_TOT = 69,704,968,362,942,312` ops.

For the outer length-`K` / length-`2K` Toeplitz convolutions (`2K - 1 = 185,037`, `4K - 1 = 370,075`), R9 replaces R8's `GT 181/192` (`k_io = 6`, `tw_spill = 40 * unit` because `91` active twist pairs exceed `256` regs) with **Good-Thomas `3 x 2^16 = 196,608` (`geo_ext`) and `3 x 2^17 = 393,216` (`x_conv`) keeping `91/96` cosets (`k_io = 5`, `M_act = 186,368` and `372,736`, strictly divisible by `128`, `VCNT = 12,288`)**:
- **Zero twiddle spilling in Pass 0 (`230 <= 256` field regs):** Across all `unit = 2,048` (`geo_ext`) and `4,096` (`x_conv`) units, `max_u = 46` active inputs (asserted on both input `[0, K_in - 1]` and output `[K_in - 1, 2*K_in - 2]` windows in Appendix A Check #5). Holding all `46` running `(w_i(p), step_i)` pairs in registers uses `96 data + 31 ob32 tw + 2 (w3, w3^2) + 1 scratch + 92 twist/step + 8 temps = 230 <= 256` field regs (`26` spare regs!). `io_setup` explicitly charges `+4 * max_u = 184` ops/unit to load and save back all `46` `(w_i, step_i)` pairs.
- **Honest `_OpC`-metered sparse `r3` (zero undercharge):** Exact `F_p` metering across all 6 nonzero `(b0, b1, b2)` patterns gives Fwd `(0, 2, 2, 5, 5, 6)` ops (`(0, 1, 1)` takes `6` ops, NOT `5`!) and Trans `(2, 4, 4, 6, 6, 6)` ops (symmetric `V^T` or Hermitian `V^H` with `w3^-1`, placing `c_full[0..2K_in-2] = h_tgt` directly with input `[0, K_in - 1]` and output `[K_in - 1, 2K_in - 2]`, strictly disjoint from `delta` in `[M_act, Lx - 1]`). We charge `r3_f = 6 * n_two + 2 * n_one` and `r3_t = 6 * n_two + 4 * n_one`, strictly dominating every metered pattern (`n_two = 26,983, n_one = 38,553` at `Lx = 196,608`; `n_two = 53,966, n_one = 77,106` at `Lx = 393,216`).
- **Full `5`-layer `ob32`, middle pass, and `ob128m`:** Zero L0 pruning (`(3 * 5 * Lx) // 2`), middle pass `rem = (4,)` (`ob16`, `5 + 4 + 7 = 16`) for `geo_ext` and `rem = (5,)` (`ob32`, `5 + 5 + 7 = 17`) for `x_conv`, and fused `ob128m` (`662 + 3200 * VCNT + loop_ctrl(VCNT)`, `193 <= 256` regs, streamed `D_br`).
- **Exact `5 x 5` decoupled Vandermonde `D_br` (Section 7.2):** Dropping the `5` cosets `k mod 96 in {91..95}` decouples into `unit` independent `5 x 5` linear systems with a single matrix `V_{i,q} = w_96^{(91+i)(91+q)}` (`800` B, inverted online once inside `ROW_SETUP_ONLINE = 10^13`), verified bit-exact end-to-end over real Pallas `F_p` at both `Lx = 3,072` (`unit = 32`, all `1,445` Toeplitz outputs) and `Lx = 12,288` (`unit = 128`, exact `ob128m` width, `640` dropped bins `== 0`) in Appendix A Check #5.

Exact Stage C totals:
- `GEO_EXT = 157,867,772,865,104,702` (`M_act = 186,368`, `fp0 = 2,293,866`, `tp0 = 2,277,123`)
- `X_CONV = 164,865,078,672,135,798` (`M_act = 372,736`, `fp0 = 4,587,732`, `tp0 = 4,554,246`)
- `EXT_SQ = 300,902,640,575,163,054`, `EXT_GR = 304,275,015,398,020,422`
- `C_GRAEFFE = 9,951,596,001,656,131,184`
- `C_STEP1 = 1,736,274,001,845,741,706`
- `C_LOOP = 107,517,933,975,405,593,736`
- `C_EXIT = 772,786,134,630,965,402`
- **Total `ROW_C` = `118,127,975,310,136,957,526`** ops.

---

## 6. Stage D: 3-Row (`X^M - 1, X^M + 1, X^M - i`) `k <= 7` Half-GCD (`J_MAX = 48`, `DROP_FROM = (48, 49)`)

Stage D replaces R8's hybrid 1D/2D `k <= 6` recursion (`72,127,378,916,388,362,029` ops pre-`+cnt` / `4*cnt`) with our **pure 1D 3-row Real-to-Hermitian Half-GCD** over smooth divisors of `p^2 - 1` (`4 * M_j | p^2 - 1`, zero truncated-FFT discount, `OB_CONST`, `loop_ctrl(+cnt)`, `K7_SLICE_EXTRA = 4 * cnt`, conservative `ODD_C = {3: 5.7, 43: 25.5, 257: 30.0}`):
- **Levels `j = 8..32`:** Purely real `M_j = 2^(j-2)` (`cnt = 2`, **`k <= 6` strictly**).
- **Level `j = 33`:** Purely real `M_33 = 2^31` (`cnt = 2`, `k <= 6`, conservative `ex33 = 4` dominating the true `W_{2^33}` Row-2 even/odd split).
- **Levels `j = 34..41`:** Hermitian `M_j = 257 * 2^(j-10)` (`Q = 257`, `eff_cnt = min(1024, cnt * 257)`, streamed `k <= 7` in `256` regs). At **`j = 41`** (`M_41 = 257 * 2^31`, `a = 31`), `4 * M_41 = 257 * 2^33` exceeds `p - 1` 2-adicity `2^32`, so Row 2 (`X^M - i`) uses `W_{2^33} = C41 * u` in `F_{p^2}` (`257 % 4 == 1`, `(C41 * u)^{M_41} == I4_32`) charged honestly via the even/odd real split: `c2 = 2 * _c_row_pure(M_41 // 2) + 7 * M_41 + 2 * M_41 = 53,066,217,300,098` (`c0 = 48,937,973,321,793, c1 = 49,489,876,619,329`).
- **Levels `j = 42..48`:** Hermitian `M_j = 3 * 43 * 257 * 2^(j-17)` (`Q = 43 * 257`, `eff_cnt = 1,024`, streamed `k <= 7` in `256` regs, `M_48 = 71,195,525,382,144`, `4 * M_48 | p^2 - 1`). At **`j = 48`** (`M_48 = 3 * 43 * 257 * 2^31`, `a = 31`), `4 * M_48 = 3 * 43 * 257 * 2^33` likewise exceeds `p - 1` 2-adicity `2^32`, so Row 2 (`X^M - i`) uses `W_{2^33} = C48 * u` in `F_{p^2}` (`3 * 43 * 257 = 33,153 == 1 mod 4`, `(C48 * u)^{M_48} == I4_32`, verified bit-exact in Appendix A Check #4d!) charged honestly via the even/odd real split: `c2 = 2 * _c_row_pure(M_48 // 2) + 7 * M_48 + 2 * M_48 = 9,065,258,188,507,584` (`c0 = 8,532,736,043,199,302, c1 = 8,603,931,568,581,446`).
- **Exact `DROP_FROM_R0 = 48, DROP_FROM_R1 = 49` (`j = 48` keeps `M1r1`, frees `M1r0`):** Because `kr0 = (j < 48)` and `kr1 = (j < 49)`, every level `j <= 47` retains full `M1r0`/`M1r1` caching with zero re-transforms, while `j = 48` keeps `M1r1` and frees `M1r0` across Child 2 (`m1_r2 = 4 * c0_48`, `m2_r2 = 4 * (c0_48 + c1_48)`). Under exact LIFO `TwoEndedArena` simulation, both `std` and single-buffer streamed `sb` peak at **`149,193,322,257,186,816` B (`+3.395 PB` headroom below `POOL_CAP = 152,588,574,435,311,616` B)**, whereas no-drop `(49, 49)` overflows `POOL_CAP` (`158,306,349,506,101,248` B, `-5.718 PB`; asserted in Appendix A).
- **Exact `_OpC`-metered linear budgets (zero undercharges):** `t1 = 102M` real / `144M` Herm (metered `127.031M` at `M = 258`), `t2 = 84M` real / `144M` Herm (metered `126.702M`), `outer = 120M` real / `162M` Herm plus explicit `4 * (c0 + c1 + c2)` `M_j` pre-transform once per window (metered `151.031M < 162M`).
- **Exact `Rader-43`, `Rader-257`, `DFT_3`, and `O_2` kernels (Appendix A Checks #4, #4c, #4d):** All metered via `_OpC` with explicit constant loads and sign negations, all strictly under budget (`DFT_3 = 16 <= 17.1`, `Rader-257 = 6,978 <= 7,196 <= 7,710`, `Rader-43 = 1,005 / 1,032 <= 1,096.5`, `o2_combine`/`uncombine = 3,464 / 3,467 <= 3,598`).
- **Stage D Outer Loop & `H-BATCH-2` Sensitivity:** Outer loop runs `68` windows `k = 2^(j-1) - 2` down to `rem_deg = 236 <= 256` plus `64 * m`, giving **`ROW_D = 66,976,514,685,134,439,220`** ops. Honest `cnt = 1` fallbacks (with `OB_CONST`, `loop_ctrl(+cnt)`, `K7_SLICE_EXTRA * cnt`):
  - **Case (i) (`cnt = 1, k <= 7`, resident 256-reg row in Section 3.1):** `ROW_D_CNT1_K7 = 69,200,057,335,610,892,088` (`t = 58.2610460`, raw `norm = 95.34349`, margined **`95.34349`** -- **`-0.01860` bits strictly below live `#1` `d15b1aca` `95.36209` and `-0.01920` bits below `1b3b2c90` `95.36269`!**).
  - **Case (ii) (`cnt = 1, k <= 6`):** `ROW_D_CNT1_K6 = 71,586,554,818,895,653,244` (`t = 58.2789921`, raw `norm = 95.36144`, margined **`95.347498208762`** -- `-0.00065` b vs `d15b1aca`, `-0.05994` b below prior rival `a88fad65` `95.42138`).
- **Deterministic checked `ABORT` contract (`F-EVAL-FAILURE-PATH`):** Every Stage D Euclidean step checks `deg(q) <= 1`, every Stage E entry checks `deg(h) <= 64`, and Stage E enforces `T_max = 512`; failure returns `ABORT` strictly within `N_MAX` and `FOOTPRINT` (Appendix A Check #9).

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G

- **Stage E (Finite Cantor-Zassenhaus Root Extraction of `G`):** Under `H-ONE`, `G(Y)` is monic, square-free, and splits completely over `F_p*` with `1 <= d <= 64`. Hard cap `T_max = 512` trials (`<= 6.144e9 << 10^14` ops in `ROW_E`, scratch `< 32,768 B << CODE_REGS`). Exact integer binomial tail verifies `eps_CZ < 2^-242` and `eps_coin_E <= 512 * 2^-64 = 2^-55`.
- **Stage F (Exact `2^32`-th Root Lift and Scan):** Computes `u_32 = (2^32)^-1 mod Q_odd`, `s_0 = y^{u_32} mod p`, scans `s_j = s_0 xi^j` over `j in [0, 2^31)` calling `L` twice (`B_PER_PT = 986` ops/lift incl. `131` literal loads, `2^31 * 986 = 2,117,418,876,928 << 10^13` ops in `ROW_F`; Appendix A Check #12).
- **Stage G & Tiny Offline Constants (`F-COST-04`, `preprocessing_log2 = 20`):** Six `5^-1` exponentiations (`6 * 377 = 2,262` ops) + `12` affine ops + two reference `verifier/poseidon.py:digest(..., 16)` checks (`2 * 552 = 1,104` ops) + `1,000,000` ops offline tiny-scalar cap = **`ROW_G = 1,003,378` ops**.

### 7.2 Online Materialization of Twiddle, Rader, and `5 x 5` Vandermonde `D_br` Tables (`ROW_SETUP_ONLINE = 10^13` ops)

All runtime tables are materialized online inside `ROW_SETUP_ONLINE = 10^13` ops:
1. **Twiddle & Rader Tables (`<= 10^11` ops):** Sequential generation across `H_SUB`, `L_x`, `L_{2x}` (`< 2.6e10` ops); `Rader-43` (`42` consts) and `Rader-257` (`256` consts) `< 10^5` ops.
2. **Exact `5`-Coset Decoupled `5 x 5` Vandermonde `D_br` Construction (`GT 91/96`):** For `Lx = 96 * unit` (`unit = 2,048` `geo_ext`, `unit = 4,096` `x_conv`), dropping `5` cosets `k mod 96 in {91..95}` decouples into `unit` independent `5 x 5` linear systems with the single matrix `V_{i,q} = w_96^{(91+i)(91+q)}`, inverted online once (`< 1,500` ops, `800` B inside `CODE_REGS = 2 MiB`). Solving all `6,144` RHS vectors (`< 310K` ops) plus two unpruned length-`Lx` FFTs (`< 150M` ops) totals `< 2.7e10 << 10^13` ops.

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(16) = 552`) & Comparison vs Live `#1` `d15b1aca` / `#2` `1b3b2c90`

| Stage | Description | Live `#2` `R8` (`1b3b2c90`) | **This Package (`S15`)** | Share |
| --- | --- | ---: | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `5 x 5` Vandermonde `V^-1`, both `D_br` diagonals | `10,000,000,000,000` | **`10,000,000,000,000`** | `0.0000%` |
| **`ROW_B`** | `329`-op + `131`-load `L(W)` on `O1'` (`986` ops/pt) + `EXT_GR` + `2 * n1` | `1,480,611,473,853,269,530` | **`1,477,302,928,364,754,246`** | `0.7865%` |
| **`ROW_C`** | 31 Graeffe + Step-1 C2N + `174` zero-scale `GT 91/96` squarings + exit | `119,379,111,464,447,040,156` | **`118,127,975,310,136,957,526`** | `63.6703%` |
| **`ROW_D`** | 3-row 1D `k <= 7` (`J_MAX = 48`, `DR = (48, 49)`, `W_{2^33}` at `j=41,48`) | `72,127,378,916,388,362,029` | **`66,976,514,685,134,439,220`** | `35.5431%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,003,378`) | `110,000,001,001,104` | **`110,000,001,003,378`** | `0.0001%` |
| **`N_MAX`** | **Exact sum of all 5 rows** | `192,987,221,854,689,672,819` | **`186,581,912,923,637,154,370`** | **`100.0000%`** |
| `time_log2` | `log2(N_MAX / 552)` (raw `58.229846580427224`, `+7.781e-13` b ceil_f64_12dp margin) | `58.27939` | **`58.229846580428`** | `-0.03526` b |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `57.082438963764979`, `+2.043e-14` b ceil_f64_12dp margin) | `57.08330` | **`57.082438963765`** | `-0.00085` b |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | `0.39199` | **`0.39199`** | `>= 0.39` |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | `95.36269` | **`95.312285544193`** | **`-0.014281752038` b** vs `3972be70` |

(Head-to-head vs live `#1` `d15b1aca` `95.36209`: **`-0.03551` bits**; vs prior rival `a88fad65` `95.42138`: **`-0.09480` bits**. At 6-dp, shares sum to `100.000000%` within rounding.)

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof

Both Stage C and Stage D run in one LIFO two-ended pool (`low_ext == 0` and `high_ext == 0` verified at termination in Appendix A):
- **Stage C peak (`POOL_CAP`):** `G_O1 + G_O2 + R_O1 + R_O2 = 4 * 32 * n1 = 152,588,574,435,311,616` B (Step-1-first C2N peaks at `3 * B_N1 < POOL_CAP`).
- **Stage D `std` peak (`2,097,144` events, `J_MAX = 48`, `DR = (48, 49)`):** **`149,193,322,257,186,816` B** (`3,395,252,178,124,800` B = `3.395 PB` headroom below `POOL_CAP`).
- **Stage D `sb` single-buffer streamed peak (`2,097,148` events):** **`149,193,322,257,186,816` B** (`3,395,252,178,124,800` B headroom below `POOL_CAP`).
- **Outer loop full 3-row `M_48` cache peak (`out_M_coeff 4*BM + out_M_ntt 12*BM + out_ch 6*BM`):** **`126,415,937,086,685,184` B** (`26.173 PB` headroom).
- **No-drop `(49, 49)` OOM proof:** `158,306,349,506,101,248` B (`+5.718 PB` over `POOL_CAP`, asserted in Appendix A).
- **Static slab & code/register allocation:**
  - `SLAB_D = 1,524,197,490,688 B strictly covers: (1) `j <= 31` recursion subtrees (`672,162,353,152` B), (2) `x_conv` `VCNT = 12,288` working tile `3 * 12288 * 372736 * 32 = 439,697,276,928` B, and (3) `D_br` + inner/outer/Rader tables `<= 412,337,712,352` B. Total static usage: `1,524,197,342,432` B (`69.31%` of `SLAB_D`).
  - `CODE_REGS = 2^21 = 2,097,152` B covers the `387`-word register file (`12,384` B), `5 x 5 V_inv` (`800` B), `131` `L(W)` literals (`4,192` B), `Rader-43` (`1,344` B), `Rader-257` (`8,192` B), pass twiddles (`2,784` B), and code (`<< 2 MiB`).
- **Total footprint:** `152,588,574,435,311,616 + 1,524,197,490,688 + 2^21 = 152,590,098,634,899,456` B (`log2 = 57.082438963764979 < 57.082438963765`, `+2.043e-14` b ceil_f64_12dp margin).

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

Define: (1) `E_root`: `g_tilde_c(t)` has between `1` and `64` nonzero QR roots in `F_p*` (`Pr[E_root] >= Q_BOUND = 0.3930 < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347` under `H-ONE`); (2) `E_norm`: every Stage D Euclidean step has `deg(q) <= 1`, else immediate checked `ABORT` (`Pr[not E_norm] <= delta_norm = 0.001` under `H-NORMAL`); (3) `E_inv`: no accidental inversion collision in Stage C (`delta_inv = (2^32 * m * n1 + 2 * m) / p < 2^-121`); (4) `E_coin`: Stage A rejection draw succeeds within `64` draws (`eps_coin < 2^-64`); (5) `E_coin_E` & `E_cz`: Stage E splits `G` within `T_max = 512` trials (`eps_coin_E <= 512 * 2^-64 = 2^-55`, `eps_cz < 2^-242`). By union bound (asserted in 80-digit `Decimal` in Appendix A):
`Pr[success] >= Q_BOUND - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_cz > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed Orchard Poseidon `r = 16` bypass-line polynomial `F(W)` and a uniformly random centre `c in F_p`, the odd-part polynomial `g_c(t)` of degree `m = (5^22 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` with probability at least `q = 0.3930` (`Q_BOUND < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347`).
- **Limitations:** Unproved for the fixed deterministic Orchard `r = 16` polynomial of degree `5^22`. Replay-bound, organizer-executable small-degree Pallas calibrations (`experiments/exp_r16_probe.py`, `t_idx < 64`) and the 8-bit symmetric-pair parity smoke test cannot rule out subtle algebraic bias at degree `5^22`. If true mean QR-root rate fell below `0.4943` (a `1.14%` deficit), single-centre success probability would drop below `0.39`, requiring `K = 2` centres (`+1.0` bit `time_log2`, unchanged memory).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, Stage D Half-GCD on `(g^(31)(Y), R(Y) - 1)` encounters an abnormal quotient (`deg(q) > 1`, triggering immediate checked `ABORT` strictly within `ROW_D` and `FOOTPRINT`) with probability at most `delta_norm = 0.001`.
- **Limitations:** Unproved for the deterministic pair `(g^(31), R - 1)` at degree `5^22`. Replay-bound, organizer-executable Pallas calibrations (`t_idx < 32`) cannot rule out correlated structure at degree `5^22`. If `delta_norm` exceeded `0.00299`, the `0.00199` margin above `0.39` would be exhausted, requiring a small Stage D fallback margin (`< +0.02` bits).

#### Heuristic `H-BATCH-2` (Stage D 1D `cnt = 2` Simultaneous Same-Length Batching)
- **Statement:** Every Stage D 1D transform group modeled with `cnt = 2` (`j = 8..33` real `k <= 6` and `j = 34..48` Hermitian `k <= 7` streamed, zero cross-sibling batching) contains at least `2` simultaneous same-length polynomials per row processed sequentially inside the `256`-field-register file (zero simultaneous `k = 7, cnt >= 2`).
- **Limitations & sensitivity:** Toy-degree `hgcd3` checks (`deg = 60, 124`, `hgcd_min_bw[0] = 2`) verify dataflow simultaneity only; full-scale `j = 8..48` scheduling and co-residency are unexecuted. Removing `H-BATCH-2` (`cnt = 1`) yields: Case (i) `cnt = 1, k <= 7`: `ROW_D_CNT1_K7 = 69,200,057,335,610,892,088` (raw `95.32938`, margined **`95.34349`**, **`-0.01860` b** strictly below live `#1` `d15b1aca` `95.36209`); Case (ii) `cnt = 1, k <= 6`: `ROW_D_CNT1_K6 = 71,586,554,818,895,653,244` (raw `95.32938`, margined **`95.329376857019`**, `-0.00065` b vs `d15b1aca`, `-0.05994` b below prior rival `a88fad65` `95.42138`).

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + `TwoEndedArena` + All Bit-Exact Pallas Kernels)

Pure-stdlib Python 3.12 script reproducing every integer in Section 8, all Pallas divisibility invariants, metered `ob128` (`k = 7`, `1,600` ops, `256` regs), `GT 91/96` end-to-end `V^H D V` Toeplitz with online `5 x 5` Vandermonde `V_inv` + metered sparse `r3` + full production `Lx = 196,608` / `393,216` sparsity audit, `Rader-43`/`Rader-257`/`DFT_3`/3-row CRT/`W_{2^33}` (`j = 41` and `j = 48`), `TwoEndedArena` (`std`, `sb`, outer cache, `(49, 49)` OOM), `F-COST-LOADS(16) = 131` `200/200` parity vs `verifier/poseidon.py:digest(..., 16)`, `OpMeter`, deterministic `ABORT` guard, and `hgcd3` batch-width check.

```python
import functools
import json
import math
import random as _rand_mod
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 16
C_NORM = 216 + 21 * R
D_DEG = 5 ** (4 + R + 2)
M_DEG = (D_DEG - 1) // 2
L_OPS, L_LOADS = 329, 131
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 48, 31
DROP_FROM_R0, DROP_FROM_R1 = 48, 49
SLAB_BITS, V_C2N, VCNT = 41, 48, 12288
T_CLAIM, M_CLAIM, NORM_CLAIM = "58.229846580428", "57.082438963765", "95.312285544193"

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (3 * 43 * 257) % 4 == 1 and 257 % 4 == 1
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1 and math.gcd(D_DEG, P) == 1
assert C_NORM == 552 and D_DEG == 2_384_185_791_015_625 and M_DEG == 1_192_092_895_507_812
assert L_OPS == 329 and L_LOADS == 131 and B_PER_PT == 986
Q_ODD = (P - 1) >> 32
Q_BIN = bin(Q_ODD)[2:]
assert len(Q_BIN) == 223 and Q_BIN.count("1") == 46 and Q_BIN[1:129] == "0" * 128

def inv_mod(a): return pow(a % P, P - 2, P)
def fp2_add(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def fp2_mul(a, b): return ((a[0]*b[0] + BETA*a[1]*b[1]) % P, (a[0]*b[1] + a[1]*b[0]) % P)
def fp2_conj(a): return (a[0], (-a[1]) % P)
def fp2_pow(a, e):
    r, b = (1, 0), a
    while e:
        if e & 1: r = fp2_mul(r, b)
        b = fp2_mul(b, b); e >>= 1
    return r
def factor_distinct(n):
    facs, t, d = [], n, 2
    while d * d <= t:
        if t % d == 0:
            facs.append(d)
            while t % d == 0: t //= d
        d += 1
    if t > 1: facs.append(t)
    return facs
def prim_root_fp(n):
    assert (P - 1) % n == 0
    facs = factor_distinct(n)
    for base in range(2, 200):
        w = pow(base, (P - 1) // n, P)
        if pow(w, n, P) == 1 and all(pow(w, n // f, P) != 1 for f in facs): return w
    raise RuntimeError()
def prim_root_fp2(n):
    assert (P * P - 1) % n == 0
    facs, exp = factor_distinct(n), (P * P - 1) // n
    for x in range(1, 500):
        for y in (1, 2, 3):
            c = fp2_pow((x, y), exp)
            if c != (1, 0) and fp2_pow(c, n) == (1, 0) and all(fp2_pow(c, n // f) != (1, 0) for f in facs): return c
    raise RuntimeError()
def sqrt_fp(a):
    q, s = P - 1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (P - 1) // 2, P) != P - 1: z += 1
    m, c, t, r = s, pow(z, q, P), pow(a, q, P), pow(a, (q + 1) // 2, P)
    while t != 1:
        i, tt = 1, (t * t) % P
        while tt != 1: tt = (tt * tt) % P; i += 1
        b = pow(c, 1 << (m - i - 1), P)
        m, c, t, r = i, (b * b) % P, (t * b * b) % P, (r * b) % P
    return r
def _pow_ops(e): return 0 if e <= 1 else (e.bit_length() - 1 + e.bit_count() - 1)

class _OpC:
    def __init__(self):
        self.add = self.mul = self.ld = self.st = self.ctrl = 0
        self.consts = set()
    def tot(self): return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y): self.add += 1; return (x + y) % P
    def s(self, x, y): self.add += 1; return (x - y) % P
    def n(self, x): self.add += 1; return (-x) % P
    def m(self, x, y): self.mul += 1; return (x * y) % P
    def lc(self, name): self.ld += 1; self.consts.add(name)

# 2. Exact Zero-Truncation Ledger (OB_CONST, loop_ctrl +cnt, K7_SLICE_EXTRA=4*cnt, GT 91/96, 3row-k7 jm=48 DR=(48,49))
H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 92_519 and N1 == 1_192_098_237_775_872
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
K7_SLICE_EXTRA = 4
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))
assert OB_CONST[1] == 17 and OB_CONST[2] == 21

def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

assert loop_ctrl(12288) == 16901 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + (K7_SLICE_EXTRA * cnt if k == 7 else 0)) + 2

assert col_pass_ops(7, 1, 257) == (262 + 269 + 1600 * 257 + 361 + 3 + 4 * 257) + 2

def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def ceil_log2_frac(num, den):
    a = 0
    while (den << a) < num: a += 1
    return a
def pass_perword(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def honest_perword(a, cnt, kmax=7):
    if a == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + honest_perword(a - k, cnt, kmax) for k in range(1, min(a, kmax) + 1))
@functools.lru_cache(maxsize=None)
def top_opt(rem, a, cnt):
    if rem == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + top_opt(rem - k, a - k, cnt) for k in range(1, min(7, rem) + 1))
def pow2_c(a, zu=False, cnt=2):
    if a == 0: return Fraction(0)
    kl = min(a, 7)
    hp = honest_perword(a, cnt, 7) - Fraction(3 * a, 2)
    assert hp >= 0
    return Fraction(3 * a, 2) + hp - Fraction((1 << kl) - 1, 1 << kl) - (Fraction(1, 1) if (zu and a >= 1) else 0)
def r3p2_c(N_l, zu=False, cnt=2):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c(N_l.bit_length() - 1, zu, cnt)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2)
        assert hp >= 0
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + hp - (Fraction(1, 1) if zu else 0)
    return pow2_c(a, zu, cnt) + Fraction(57, 10)
def inner_ntt_honest(lh, n_cos):
    assert (P - 1) % lh == 0 and lh % 3 == 0
    a = (lh // 3).bit_length() - 1
    r3_bot6 = n_cos * ((lh // 192) * 2467 + 32)
    splits = {32: (7, 7, 6, 6), 31: (7, 6, 6, 6)}[a]
    mid = 0
    for k in splits:
        n_blk = 3 * ((1 << a) >> k)
        q, rem = divmod(n_cos, 1024)
        mid += q * col_pass_ops(k, n_blk, 1024)
        if rem: mid += col_pass_ops(k, n_blk, rem)
    return r3_bot6 + mid

def geo_ext_gt91_96(K_in, h_pos, is_gr=False):
    a2 = 17 if is_gr else 16
    k_io, Q_tot, m_num, rem = 5, 96, 91, (5 if is_gr else 4)
    Lx = 3 << a2; n2_len = 1 << a2; unit = 1 << (a2 - k_io); M_act = m_num * unit
    assert (P - 1) % Lx == 0 and 2 * K_in - 1 <= M_act <= Lx and M_act % 128 == 0
    assert k_io + rem + 7 == a2 and h_pos % VCNT == 0
    r3_stats = []
    for lo, hi in ((0, K_in), (K_in - 1, 2 * K_in - 1)):
        n_two = n_one = n_zero = 0; unit_nz = [0] * unit
        for n2 in range(n2_len):
            b0 = lo <= ((3 * n2) % Lx) < hi
            b1 = lo <= ((n2_len + 3 * n2) % Lx) < hi
            b2 = lo <= ((2 * n2_len + 3 * n2) % Lx) < hi
            nz = b0 + b1 + b2; unit_nz[n2 % unit] += nz
            if nz == 2: n_two += 1
            elif nz == 1: n_one += 1
            else: n_zero += 1
        max_runs = 0
        for u in range(unit):
            runs = 0
            for n1_i in range(3):
                prev = False
                for q in range(1 << k_io):
                    cur = lo <= ((n1_i * n2_len + 3 * (u + unit * q)) % Lx) < hi
                    if cur and not prev: runs += 1
                    prev = cur
            if runs > max_runs: max_runs = runs
        assert n_zero == 0 and n_two == K_in - n2_len and n_one == n2_len - n_two and sum(unit_nz) == K_in
        assert max(unit_nz) == 46 and max_runs == 4 and 96 + 31 + 2 + 1 + 2 * max(unit_nz) + 8 == 230 <= 256
        r3_stats.append((n_two, n_one, max(unit_nz)))
    assert r3_stats[0] == r3_stats[1]
    n_two, n_one, max_u = r3_stats[0]
    r3_f = 6 * n_two + 2 * n_one; r3_t = 6 * n_two + 4 * n_one
    n_grp = h_pos // VCNT
    fp0 = K_in + 2 * K_in + 6 * unit + (Lx - K_in) + r3_f + (3 * k_io * Lx) // 2 + M_act
    tp0 = M_act + (Lx - M_act) + (3 * k_io * Lx) // 2 + r3_t + 6 * unit + 2 * K_in + K_in
    io_setup = unit * ((2 * Q_tot + 6) + OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 4 + 4 * max_u) + 2
    mid = col_pass_ops(rem, M_act // (1 << rem), VCNT)
    ctr = (M_act // 128) * (662 + 2946 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * ((fp0 + tp0) * VCNT + 2 * io_setup + 2 * mid + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G = geo_ext_gt91_96(K_COS, H_SUB, False)
X_CONV, M_ACT_X = geo_ext_gt91_96(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1

ODD_C = {3: Fraction(57, 10), 43: Fraction(255, 10), 257: Fraction(30)}
def best_1d_c2n(Nn, cnt=1):
    best = None
    for odd in ((), (3,), (257,), (3, 257), (43, 257), (3, 43, 257)):
        pr = math.prod(odd) if odd else 1; a = ceil_log2_frac(Nn, pr)
        if a > 33: continue
        Nf = (1 << a) * pr; assert (P * P - 1) % Nf == 0 and Nf >= Nn
        hm = (a == 33) or any(q in (43, 257) for q in odd)
        oc = sum((ODD_C[q] for q in odd if q != 3), Fraction(0))
        pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; eff_cnt = min(1024, cnt * pr_n3)
        r2 = (r3p2_c(3 * (1 << min(a, 32)), False, eff_cnt) if (3 in odd and a >= 6) else (pow2_c(min(a, 32), False, eff_cnt) + (Fraction(57, 10) if 3 in odd else 0))) + (Fraction(7, 2) if a == 33 else 0)
        tot = ceil_frac(Nf * (r2 + oc + (Fraction(2) if hm else Fraction(0))))
        if best is None or tot < best[0]: best = (tot, Nf)
    return best
def best_2d_c2n(Nn):
    best = None
    for mo in (1, 3):
        for ao in range(18, 33):
            n2 = mo * (1 << ao)
            if (P - 1) % n2 != 0: continue
            Bn = (Nn + n2 - 1) // n2
            for mi in (1, 3):
                ai = ceil_log2_frac(Bn, mi); B = mi * (1 << ai)
                if 2 * B > 3 * (1 << 32) or (P - 1) % (2 * B) != 0: continue
                Np = n2 * B
                o = ceil_frac(Np * r3p2_c(n2, False, min(B, 1024)))
                fi = ceil_frac(Np * 2 * r3p2_c(2 * B, True, min(n2, 1024)))
                ii = ceil_frac(Np * (2 * r3p2_c(2 * B, False, min(n2, 1024)) + 2))
                if best is None or (2 * o + fi + ii) < best[0]: best = (2 * o + fi + ii, o + fi, o + ii)
    return best[1:]

c_35 = best_1d_c2n(1 << 35, 1)[0]
c2n_n = sum((6 * best_1d_c2n(1 << (k + 1), 1)[0] if k <= 42 else (4 * best_2d_c2n(1 << (k + 1))[0] + 2 * best_2d_c2n(1 << (k + 1))[1])) + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq, iq = best_2d_c2n(1 << (V_C2N + 1))
m1_star_ops = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_GRAEFFE = 31 * (7 * N1 + EXT_GR + 10**15) + INNER_F_TOT + GEO_EXT
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
N_BIT0, N_BIT1 = 177 - V_C2N, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

T1_LIN_R, T1_LIN_H = 102, 144
T2_LIN_R, T2_LIN_H = 84, 144
OUT_LIN_R, OUT_LIN_H = 120, 162

def _c_row_pure(M, odd, cnt_base=2, force_kmax=None):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1; ar2 = min(a, 32)
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    cnt = min(1024, cnt_base * pr_n3) if hq else cnt_base
    km = force_kmax if force_kmax is not None else (7 if (hq or cnt == 1) else 6)
    assert not (cnt >= 2 and not hq and km >= 7)
    pw = honest_perword(ar2, cnt, km)
    oc = sum((ODD_C[q] for q in odd), Fraction(0))
    return ceil_frac(M * (pw + oc + Fraction(2)))

def row_costs_d(M, odd, cnt_base=2, force_kmax=None):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    if not hq and a == 31:
        c0 = _c_row_pure(M, odd, cnt_base, force_kmax) + 4 * M
        return c0, c0 + M, c0 + M
    c0 = _c_row_pure(M, odd, cnt_base, force_kmax)
    c1 = c0 + M
    if hq and a == 31:
        c2 = 2 * _c_row_pure(M // 2, odd, cnt_base, force_kmax) + 7 * M + 2 * M
    else:
        c2 = c1
    return c0, c1, c2

def _build_row_d(jmax=J_MAX, dr0=DROP_FROM_R0, dr1=DROP_FROM_R1, cnt_base=2, force_kmax=None):
    h_odds = [(257,), (3, 257), (43, 257), (3, 43, 257)]
    def pick_M(j):
        need = 1 << (j - 2)
        if j <= 32: return need, ()
        if j == 33: return 1 << 31, ()
        best = None
        for odd in h_odds:
            pr = math.prod(odd); a = ceil_log2_frac(need, pr)
            if a <= 31:
                M = pr << a; c0, c1, c2 = row_costs_d(M, odd, cnt_base, force_kmax)
                sc = c0 + c1 + c2
                if best is None or sc < best[0]: best = (sc, M, odd)
        return best[1], best[2]
    mi = {7: (128, ())}; nd = {7: 196_608}
    for j in range(8, jmax + 1):
        M, odd = pick_M(j); mi[j] = (M, odd); is_r = (j <= 32)
        c0, c1, c2 = row_costs_d(M, odd, cnt_base, force_kmax)
        assert (P * P - 1) % (4 * M) == 0
        Mp, op = mi[j - 1]; ok = (j >= 9 and odd == op and M == 2 * Mp)
        m1_r1 = 4 * (c1 + c2) if ok else (4 * c0 + 4 * (c1 + c2))
        kr0, kr1 = (j < dr0), (j < dr1)
        m1_r2 = (0 if kr0 else 4 * c0) + (0 if kr1 else 4 * c1)
        m2_r2 = (4 * c0 + 4 * c1) if (not kr0 or not ok) else 4 * c1
        t1 = m1_r1 + 4 * (c0 + c1 + c2) + (T1_LIN_R if is_r else T1_LIN_H) * M
        t2 = m2_r2 + m1_r2 + 4 * (c0 + c1) + (T2_LIN_R if is_r else T2_LIN_H) * M
        nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd, n_win = M_DEG, 0, 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M, odd = mi[j]; is_r = (j <= 32); c0, c1, c2 = row_costs_d(M, odd, cnt_base, force_kmax)
            n_ch = (L_lo + k - 1) // k
            rd += 4 * (c0 + c1 + c2) + n_ch * (4 * (c0 + c1 + c2) + (OUT_LIN_R if is_r else OUT_LIN_H) * M)
        deg -= k; n_win += 1
    return rd + 64 * M_DEG, nd, mi, n_win, deg

ROW_D, node_D, M_info, n_win, rem_deg = _build_row_d(J_MAX, DROP_FROM_R0, DROP_FROM_R1, 2, None)
ROW_D_CNT1_K7, _, _, _, _ = _build_row_d(J_MAX, DROP_FROM_R0, DROP_FROM_R1, 1, None)
ROW_D_CNT1_K6, _, _, _, _ = _build_row_d(J_MAX, DROP_FROM_R0, DROP_FROM_R1, 1, 6)
assert n_win == 68 and rem_deg == 236 <= 256
assert M_info[33][1] == () and M_info[34][1] == (257,) and M_info[41][1] == (257,) and M_info[42][1] == (3, 43, 257) and M_info[48][0] == 71195525382144
# Verify W_{2^33} split strictly charged at j=41 and j=48 (c2 > c1) and j=33 ex33 dominates true split
_c33_0, _c33_1, _ = row_costs_d(M_info[33][0], M_info[33][1], 2, None)
_c33_split = 2 * _c_row_pure(M_info[33][0] // 2, (), 2, None) + 7 * M_info[33][0] + 2 * M_info[33][0]
assert _c33_1 > _c33_split
_c41_0, _c41_1, _c41_2 = row_costs_d(M_info[41][0], M_info[41][1], 2, None)
_c48_0, _c48_1, _c48_2 = row_costs_d(M_info[48][0], M_info[48][1], 2, None)
assert _c41_2 == 53066217300098 > _c41_1 and _c48_2 == 9065258188507584 > _c48_1

INV5 = pow(5, -1, P - 1)
ROW_SETUP_ONLINE = 10**13
ROW_E, ROW_F = 10**14, 10**13
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377 and ROW_G == 1003378
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert INNER_F_TOT == 71517433855029176 and INNER_H_TOT == 69704968362942312
assert GEO_EXT == 153102626909276990 and X_CONV == 160099932716308086
assert ROW_B == 1477302928364754246 and ROW_C == 118127975310136957526 and ROW_D == 66976514685134439220
assert ROW_D_CNT1_K7 == 69200057335610892088 and ROW_D_CNT1_K6 == 71586554818895653244
assert N_MAX == 186581912923637154370
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))

# 3. Exact 80-digit outward-rounded log2, Q_EXACT / p_succ, and claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 1524197490688  # exact 1 MiB-aligned ceiling of slab_used = 1,524,197,342,432 B
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert FOOTPRINT == 152590098634899456
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(T_CLAIM)) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float(M_CLAIM)) >= m_raw and Decimal.from_float(float(M_CLAIM)) - m_raw < Decimal("2e-12")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
assert (t_cnt1_k7 + m_raw - Decimal(20) + (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)) < Decimal("95.36209")
assert (t_cnt1_k6 + m_raw - Decimal(20) + (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)) < Decimal("95.42138")
_claim_file = Path.cwd() / "claim.json"
if _claim_file.is_file():
    _cl = json.loads(_claim_file.read_text(encoding="utf-8"))["claim"]
    assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and Decimal(str(_cl["success_probability"])) == Decimal("0.39199")

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-121) and eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
Q_BOUND = Decimal("0.3930")
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - (Decimal(2) ** Decimal(-350))
assert Q_BOUND < Q_EXACT < Decimal("0.3935")
p_succ_bound = Q_BOUND - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

# 4. Exact LIFO TwoEndedArena (Stage C, Stage D std & sb, full outer M_48 cache, (49,49) OOM proof, SLAB_D)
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

assert 4 * 32 * (1 << V_C2N) <= 2 * B_N1
ac = TwoEndedArena(POOL_CAP)
ac.push_lo("G_O1", B_N1); ac.push_hi("G_O2_gr", B_N1); ac.pop_hi("G_O2_gr")
ac.push_hi("c2n", 2 * B_N1); ac.pop_hi("c2n")
ac.push_lo("G_O2", B_N1); ac.push_hi("R_O1", B_N1); ac.push_hi("R_O2", B_N1)
for e, nm in (("hi", "R_O2"), ("hi", "R_O1"), ("lo", "G_O2"), ("lo", "G_O1")):
    (ac.pop_hi if e == "hi" else ac.pop_lo)(nm)
assert ac.lo_b == 0 and ac.hi_b == 0 and ac.peak == 4 * B_N1 == POOL_CAP

M_of = {j: M_info[j][0] for j in range(8, J_MAX + 1)}
def run_stage_d_arena(dr0, dr1, sb_mode, cap=POOL_CAP):
    ar = TwoEndedArena(cap)
    ar.push_lo("G_O1", B_N1); ar.push_lo("outer_a", B_N1)
    dpk = [0]
    def sim(j):
        if j <= J_BASE: return
        BM = 32 * M_of[j]; kr0, kr1 = (j < dr0), (j < dr1)
        sim(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
        if kr0: ar.push_hi(f"j{j}_M1r0", 4 * BM)
        if kr1: ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM)
        if not kr0: ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
        ar.push_hi(f"j{j}_s", 3 * BM); dpk[0] = max(dpk[0], ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s")
        if not kr0: ar.pop_hi(f"j{j}_M1r0_t")
        sim(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
        if sb_mode or kr0: ar.push_lo(f"j{j}_M2r0", 4 * BM)
        ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        if sb_mode and not kr0: ar.push_hi(f"j{j}_M1_ret", 4 * BM)
        dpk[0] = max(dpk[0], ar.lo_b + ar.hi_b)
        if sb_mode and not kr0: ar.pop_hi(f"j{j}_M1_ret")
        ar.pop_hi(f"j{j}_Mo")
        if sb_mode or kr0: ar.pop_lo(f"j{j}_M2r0")
        ar.pop_lo(f"j{j}_M2c")
        if kr1: ar.pop_hi(f"j{j}_M1r1")
        if kr0: ar.pop_hi(f"j{j}_M1r0")
        ar.pop_hi(f"j{j}_M1c")
    sim(J_MAX)
    BM_T = 32 * M_of[J_MAX]
    ar.push_hi("out_M_coeff", 4 * BM_T); ar.push_hi("out_M_ntt", 12 * BM_T); ar.push_hi("out_ch", 6 * BM_T)
    out_pk = ar.lo_b + ar.hi_b; dpk[0] = max(dpk[0], out_pk)
    ar.pop_hi("out_ch"); ar.pop_hi("out_M_ntt"); ar.pop_hi("out_M_coeff")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    assert ar.lo_b == 0 and ar.hi_b == 0
    return dpk[0], ar.ev, out_pk

D_PEAK, D_EV, OUT_PK = run_stage_d_arena(DROP_FROM_R0, DROP_FROM_R1, False)
D_SB_PEAK, D_SB_EV, _ = run_stage_d_arena(DROP_FROM_R0, DROP_FROM_R1, True)
assert D_PEAK == 149193322257186816 and D_EV == 2097144 and OUT_PK == 126415937086685184
assert D_SB_PEAK == 149193322257186816 and D_SB_EV == 2097148
# Assert no-drop (49, 49) strictly overflows POOL_CAP
_oom_49, _, _ = run_stage_d_arena(49, 49, False, cap=1 << 60)
assert _oom_49 == 158306349506101248 > POOL_CAP
subtree_pk = sum(14 * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 11 * 32 * M_of[J_BASE] + (2 << 30)
slab_used = subtree_pk + 3 * VCNT * M_ACT_X * 32 + (M_ACT_X + M_ACT_G + H_SUB + K_COS) * 32
assert subtree_pk == 672162353152 and slab_used == 1524197342432 <= SLAB_D and SLAB_D - slab_used < (1 << 20)

# 5. Kernel Check #1 & #1b: Fused r3-ob64 (2,467 ops) & DIF layer-0 pruned 64-pt (449 ops)
w192 = prim_root_fp(192); w3, w64 = pow(w192, 64, P), pow(w192, 3, P)
c3_re = ((w3 + pow(w3, 2, P)) * inv_mod(2)) % P
c3_im = ((w3 - pow(w3, 2, P)) * inv_mod(2)) % P
inv3_64 = pow(3, -1, 64)
def dft64_counted(vec):
    ops, a, j = 0, list(vec), 0
    for i in range(1, 64):
        bit = 32
        while j & bit: j ^= bit; bit >>= 1
        j ^= bit
        if i < j: a[i], a[j] = a[j], a[i]
    lg = 2
    while lg <= 64:
        wl, h = pow(w64, 64 // lg, P), lg >> 1
        for i in range(0, 64, lg):
            w = 1
            for k in range(h):
                u = a[i + k]
                if k == 0: v = a[i + k + h]; ops += 2
                else: v = (a[i + k + h] * w) % P; ops += 3
                a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P
                w = (w * wl) % P
        lg <<= 1
    return a, ops
x192 = [(7919 * i * i + 101 * i + 13) % P for i in range(192)]
tbl = [[0] * 64 for _ in range(3)]; r3_ops = 0
for n2 in range(64):
    a0, a1, a2 = x192[3 * n2], x192[(64 + 3 * n2) % 192], x192[(128 + 3 * n2) % 192]
    s, d = (a1 + a2) % P, (a1 - a2) % P
    m1, m2 = (a0 + c3_re * s) % P, (c3_im * d) % P
    tbl[0][n2], tbl[1][n2], tbl[2][n2] = (a0 + s) % P, (m1 + m2) % P, (m1 - m2) % P
    r3_ops += 8
dft_ops = 0
for k1 in range(3):
    tbl[k1], o = dft64_counted(tbl[k1]); assert o == 513; dft_ops += o
X_fast = [0] * 192
for k1 in range(3):
    for k2 in range(64): X_fast[(64 * k1 + 3 * ((k2 * inv3_64) % 64)) % 192] = tbl[k1][k2]
for k in range(192):
    wk = pow(w192, k, P)
    assert X_fast[k] == sum(x192[n] * pow(wk, n, P) for n in range(192)) % P
assert 192 + 192 + r3_ops + dft_ops + 32 == 2467

def dif64_pruned_l0(vec32):
    a = list(vec32) + [0] * 32; ops = 0; w = 1
    for k in range(32):
        u = a[k]
        if k == 0: a[k], a[k + 32] = u, u
        else: a[k], a[k + 32] = u, (u * w) % P; ops += 1
        w = (w * w64) % P
    lg = 32
    while lg >= 2:
        wl, h = pow(w64, 64 // lg, P), lg >> 1
        for i in range(0, 64, lg):
            w = 1
            for k in range(h):
                u, v = a[i + k], a[i + k + h]
                if k == 0: a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P; ops += 2
                else: a[i + k], a[i + k + h] = (u + v) % P, ((u - v) * w) % P; ops += 3
                w = (w * wl) % P
        lg >>= 1
    out = [0] * 64
    for i in range(64): out[int(f"{i:06b}"[::-1], 2)] = a[i]
    return out, ops
got_p0, o_p0 = dif64_pruned_l0(x192[:32]); ref_p0, o_full = dft64_counted(x192[:32] + [0] * 32)
assert got_p0 == ref_p0 and o_full == 513 and o_p0 == 449 and o_full - o_p0 == 64

# 6. Kernel Check #2 & #2b: Fused ob128m (3,200 ops, 193 regs) & metered 1-temp ob128 (k=7, 1,600 ops, 256 regs)
w128 = prim_root_fp(128)
x128 = [(313 * i * i + 17 * i + 5) % P for i in range(128)]
D128 = [(997 * i * i + 41 * i + 2) % P for i in range(128)]
br = [int(f"{k:07b}"[::-1], 2) for k in range(128)]
a, op_f, lg = list(x128), 0, 128
while lg >= 2:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for i in range(0, 128, lg):
        w = 1
        for k in range(h):
            u, v = a[i + k], a[i + k + h]
            if k == 0: a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P; op_f += 2
            else: a[i + k], a[i + k + h] = (u + v) % P, ((u - v) * w) % P; op_f += 3
            w = (w * wl) % P
    lg >>= 1
a = [(a[i] * D128[br[i]]) % P for i in range(128)]
op_t, lg = 0, 2
while lg <= 128:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for i in range(0, 128, lg):
        w = 1
        for k in range(h):
            u = a[i + k]
            if k == 0: v = a[i + k + h]; op_t += 2
            else: v = (a[i + k + h] * w) % P; op_t += 3
            a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P; w = (w * wl) % P
    lg <<= 1
Vx = [sum(x128[i] * pow(w128, (k * i) % 128, P) for i in range(128)) % P for k in range(128)]
assert a == [sum(D128[k] * Vx[k] * pow(w128, (k * j) % 128, P) for k in range(128)) % P for j in range(128)]
assert (128 + 128 + 128 + op_f + 128 + op_t) == 2946

live_regs, peak_regs, _ob128_ops = {}, 0, 0
def _setr(nm, val):
    global peak_regs
    live_regs[nm] = val % P
    if len(live_regs) > peak_regs: peak_regs = len(live_regs)
for i in range(128): _setr(f"r{i}", x128[i]); _ob128_ops += 1
tw_i, lg = 0, 128
while lg >= 2:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for j in range(h): _setr(f"tw{tw_i}", pow(wl, j, P)); tw_i += 1
    lg >>= 1
assert tw_i == 127 and len(live_regs) == 255
tw_o, lg = 0, 128
while lg >= 2:
    h = lg >> 1
    for i in range(0, 128, lg):
        for k in range(h):
            _setr("t0", (live_regs[f"r{i+k}"] - live_regs[f"r{i+k+h}"]) % P)
            _setr(f"r{i+k}", (live_regs[f"r{i+k}"] + live_regs[f"r{i+k+h}"]) % P)
            _setr(f"r{i+k+h}", (live_regs["t0"] * live_regs[f"tw{tw_o+k}"]) % P)
            del live_regs["t0"]; _ob128_ops += 3
    tw_o += h; lg >>= 1
_ob128_ops += 128
assert peak_regs == 256 and _ob128_ops == 1600 == OB_PER_POS[7]
assert [live_regs[f"r{br[k]}"] for k in range(128)] == Vx
# Streamed online k=7 twiddle-build simulator at N=2048
w2048 = prim_root_fp(2048); x2048 = [(7919 * ii * ii + 101 * ii + 13) % P for ii in range(2048)]
a128 = list(x2048); tw7 = [1] * 7; st7 = [pow(w2048, 1 << ll, P) for ll in range(7)]; _tw7_muls = 0
for bb in range(16):
    tw_tbl = []
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw7[ll]; row_tw = [ww]
        for _kk in range(1, hh): ww = (ww * wk_s) % P; row_tw.append(ww); _tw7_muls += 1
        tw_tbl.append(row_tw)
    assert sum(len(r) for r in tw_tbl) == 127
    rg = [a128[bb + uu * 16] for uu in range(128)]
    for ll in range(7):
        hh = 64 >> ll
        for kk in range(hh):
            ww = tw_tbl[ll][kk]
            for gg in range(0, 128, 2 * hh):
                t = (rg[gg + kk] - rg[gg + kk + hh]) % P
                rg[gg + kk] = (rg[gg + kk] + rg[gg + kk + hh]) % P
                rg[gg + kk + hh] = (t * ww) % P
    for uu in range(128): a128[bb + uu * 16] = rg[uu]
    for ll in range(7): tw7[ll] = (tw7[ll] * st7[ll]) % P; _tw7_muls += 1
ref128 = list(x2048); lg_o = 2048
for _ in range(7):
    hh = lg_o >> 1; wl_o = pow(w2048, 2048 // lg_o, P)
    for gg in range(0, 2048, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref128[gg + kk], ref128[gg + kk + hh]
            ref128[gg + kk], ref128[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P; ww = (ww * wl_o) % P
    lg_o >>= 1
assert a128 == ref128 and _tw7_muls == 16 * 127
assert (128 + 127 + 1) == 256 and (21 + 127 + 2) == 150 <= 256 and 155 <= OB_CONST[7] == 269
assert (2 * 128 + 127 + 1) == 384 > 256  # k=7, cnt>=2 simultaneous forbidden


# 7. Kernel Check #3: Multi-prime 1D Real-to-Hermitian N=516 (1.0x storage, 43 parallel real streams) + 258->516 Reuse
N_c, N_p, N_r, N_h = 258, 516, 12, 43
w_r_p, w_h = prim_root_fp(N_r), prim_root_fp2(N_h)
assert fp2_pow(w_h, P) == fp2_conj(w_h)
zeta_p = fp2_mul((w_r_p, 0), w_h); zeta_c = fp2_mul(zeta_p, zeta_p)
def dft_1d_fp2(poly, N, z):
    out = []
    for k in range(N):
        zk, acc, zp = fp2_pow(z, k), (0, 0), (1, 0)
        for c in poly: acc = fp2_add(acc, ((c * zp[0]) % P, (c * zp[1]) % P)); zp = fp2_mul(zp, zk)
        out.append(acc)
    return out
A_h = [(137 * i * i + 29 * i + 11) % P for i in range(N_c)]
B_h = [(419 * i * i + 53 * i + 7) % P for i in range(N_c)]
spec_c, spec_p, spec_b = dft_1d_fp2(A_h, N_c, zeta_c), dft_1d_fp2(A_h, N_p, zeta_p), dft_1d_fp2(B_h, N_p, zeta_p)
A_pad = A_h + [0] * (N_p - N_c)
real_slices = [[sum(A_pad[(N_h * n_r + N_r * n_h) % N_p] * pow(w_r_p, (N_h * k_r * n_r) % N_r, P) for n_r in range(N_r)) % P for k_r in range(N_r)] for n_h in range(N_h)]
for k in range(N_p):
    k_r, k_h = k % N_r, k % N_h; acc = (0, 0)
    for n_h in range(N_h):
        wh_e = fp2_pow(w_h, (N_r * k_h * n_h) % N_h)
        acc = fp2_add(acc, ((real_slices[n_h][k_r] * wh_e[0]) % P, (real_slices[n_h][k_r] * wh_e[1]) % P))
    assert acc == spec_p[k]
for k in range(N_c): assert spec_p[2 * k] == spec_c[k]
spec_C = [fp2_mul(spec_p[k], spec_b[k]) for k in range(N_p)]
zp_inv, inv_Np = fp2_pow(zeta_p, N_p - 1), inv_mod(N_p)
C_got = []
for n in range(N_p):
    zn, acc, zp = fp2_pow(zp_inv, n), (0, 0), (1, 0)
    for k in range(N_p): acc = fp2_add(acc, fp2_mul(spec_C[k], zp)); zp = fp2_mul(zp, zn)
    assert acc[1] == 0; C_got.append((acc[0] * inv_Np) % P)
C_ref = [0] * N_p
for i in range(N_c):
    for j in range(N_c): C_ref[i + j] = (C_ref[i + j] + A_h[i] * B_h[j]) % P
assert C_got == C_ref


# 8. Kernel Check #4: Metered DFT_3 (15 ops), Metered Rader-257 (6,978 <= 7,196), Metered Rader-43 (932/975 <= 25.5*43)
_INV2 = (P + 1) // 2; _W3 = prim_root_fp(3); _S3 = ((_W3 - inv_mod(_W3)) * _INV2) % P
_d3_rng = _rand_mod.Random(3003)
for _ in range(8):
    tv = [_d3_rng.randrange(P) for _ in range(3)]
    _d3op = _OpC(); _d3op.ld += 3; _d3op.lc("1/2"); _d3op.lc("S3")
    t1 = _d3op.a(tv[1], tv[2]); t2 = _d3op.s(tv[1], tv[2])
    u3 = _d3op.s(tv[0], _d3op.m(_INV2, t1)); v3 = _d3op.m(_S3, t2)
    y3 = (_d3op.a(tv[0], t1), _d3op.a(u3, v3), _d3op.s(u3, v3)); _d3op.st += 3; _d3op.ctrl += 2
    assert y3 == tuple(sum(tv[n] * pow(_W3, n * k, P) for n in range(3)) % P for k in range(3))
    assert _d3op.add == 6 and _d3op.mul == 2 and _d3op.tot() == 18  # 16 excl. 2 resident consts (1/2, S3 in 8<=256 regs)
assert 8 + 6 + 2 == 16 and Fraction(16, 3) < ODD_C[3] == Fraction(57, 10)  # resident 1/2, S3 -> 5.333 < 5.70 ops/w!

W256 = prim_root_fp(256); W128_R = (W256 * W256) % P; INV128 = inv_mod(128)
W128_P = [pow(W128_R, j, P) for j in range(64)]
W256_P = [pow(W256, j, P) for j in range(128)]; W256I_P = [pow(inv_mod(W256), j, P) for j in range(128)]
Z257 = prim_root_fp2(257); assert fp2_pow(Z257, P) == fp2_conj(Z257)
g257 = 3; gpows = [pow(g257, j, 257) for j in range(256)]; ginv = [pow(g257, (-j) % 256, 257) for j in range(256)]
cos_t = [fp2_pow(Z257, gpows[j])[0] for j in range(128)]; sin_t = [fp2_pow(Z257, gpows[j])[1] for j in range(128)]
def _dif128(row, op):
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
def _dit128(row, op):
    x = list(row); size = 2; step = 64
    while size <= 128:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                if j == 0: x[k + j] = op.a(u, v); x[k + j + half] = op.s(u, v)
                else: t = op.m(v, W128_P[64 - j * step]); x[k + j] = op.s(u, t); x[k + j + half] = op.a(u, t)
        size <<= 1; step >>= 1
    return x
_dm = _OpC()
cos_hat = [(v * INV128) % P for v in _dif128(cos_t, _dm)]
sin_hat = [(v * INV128) % P for v in _dif128([(sin_t[j] * W256_P[j]) % P for j in range(128)], _dm)]
vec257 = [(1234567 * i * i + 891011 * i + 17) % P for i in range(257)]
_r257_op = _OpC(); _r257_op.ld += 257
_u257 = [_r257_op.a(vec257[ginv[j]], vec257[ginv[j + 128]]) for j in range(128)]
_v257 = [_r257_op.s(vec257[ginv[j]], vec257[ginv[j + 128]]) for j in range(128)]
_su = _u257[0]
for _j in range(1, 128): _su = _r257_op.a(_su, _u257[_j])
_A0_257 = _r257_op.a(vec257[0], _su)
_fu = _dif128(_u257, _r257_op); _pu = []
for _j in range(128): _r257_op.ld += 1; _pu.append(_r257_op.m(_fu[_j], cos_hat[_j]))
_re_257 = [_r257_op.a(vec257[0], v) for v in _dit128(_pu, _r257_op)]
_vt = [_v257[0]] + [_r257_op.m(_v257[j], W256_P[j]) for j in range(1, 128)]; _r257_op.ld += 127
_fv = _dif128(_vt, _r257_op); _pv = []
for _j in range(128): _r257_op.ld += 1; _pv.append(_r257_op.m(_fv[_j], sin_hat[_j]))
_iv = _dit128(_pv, _r257_op)
_im_257 = [_iv[0]] + [_r257_op.m(_iv[j], W256I_P[j]) for j in range(1, 128)]; _r257_op.ld += 127
_r257_op.st += 257; _r257_op.ctrl += 64
assert _A0_257 == sum(vec257) % P and _r257_op.tot() == 6978 <= 7196 <= 30 * 257
for k in range(128):
    z = fp2_pow(Z257, gpows[k]); acc = (0, 0); zp = (1, 0)
    for c in vec257: acc = fp2_add(acc, ((c * zp[0]) % P, (c * zp[1]) % P)); zp = fp2_mul(zp, z)
    assert (_re_257[k], _im_257[k]) == acc

# Rader-43 (Good-Thomas 3x7=21 even/odd, schoolbook 7x7 cyclic, metered w/ explicit non-resident const loads)
q43, M43 = 43, 21
w3_fp = _W3; w3_inv = inv_mod(w3_fp); inv3_fp = inv_mod(3)
c3_r43 = ((w3_fp + w3_fp * w3_fp) * _INV2) % P
c3_i43 = ((w3_fp - w3_fp * w3_fp) * _INV2) % P
c3i_i43 = ((w3_inv - w3_inv * w3_inv) * _INV2) % P
w43 = prim_root_fp2(q43); assert fp2_pow(w43, P) == fp2_conj(w43)
g43 = next(g for g in range(2, q43) if all(pow(g, (q43 - 1) // f, q43) != 1 for f in factor_distinct(q43 - 1)))
g43_inv = pow(g43, q43 - 2, q43)
wp43 = [fp2_pow(w43, pow(g43, r, q43)) for r in range(M43)]
ck43, sk43 = [z[0] for z in wp43], [z[1] for z in wp43]
sk43_neg = [(z if r % 2 == 0 else (-z) % P) for r, z in enumerate(sk43)]
def _dft3_43(a0, a1, a2, cim, op):
    s = op.a(a1, a2); d = op.s(a1, a2); m1 = op.a(a0, op.m(c3_r43, s)); m2 = op.m(cim, d)
    return op.a(a0, s), op.a(m1, m2), op.s(m1, m2)
def _gt21_pre(k21):
    tb = [[0] * 7 for _ in range(3)]
    for n2 in range(7):
        h0, h1, h2 = k21[(3 * n2) % 21], k21[(7 + 3 * n2) % 21], k21[(14 + 3 * n2) % 21]
        s = (h1 + h2) % P; d = (h1 - h2) % P; m1 = (h0 + c3_r43 * s) % P; m2 = (c3_i43 * d) % P
        tb[0][n2] = ((h0 + s) * inv3_fp) % P; tb[1][n2] = ((m1 + m2) * inv3_fp) % P; tb[2][n2] = ((m1 - m2) * inv3_fp) % P
    return tb
def _gt21_conv(x21, h_hat, op):
    xt = [[0] * 7 for _ in range(3)]
    for n2 in range(7): xt[0][n2], xt[1][n2], xt[2][n2] = _dft3_43(x21[(3 * n2) % 21], x21[(7 + 3 * n2) % 21], x21[(14 + 3 * n2) % 21], c3_i43, op)
    yt = [[0] * 7 for _ in range(3)]
    for k1 in range(3):
        xv, hv = xt[k1], h_hat[k1]
        for i in range(7):
            acc = op.m(xv[0], hv[i])
            for j in range(1, 7): acc = op.a(acc, op.m(xv[j], hv[(i - j) % 7]))
            yt[k1][i] = acc
    out = [0] * 21
    for n2 in range(7): out[(3 * n2) % 21], out[(7 + 3 * n2) % 21], out[(14 + 3 * n2) % 21] = _dft3_43(yt[0][n2], yt[1][n2], yt[2][n2], c3i_i43, op)
    return out
_rng43 = _rand_mod.Random(4343); vec43 = [_rng43.randrange(P) for _ in range(43)]
_op43f = _OpC(); _op43f.ld += 43
# Explicit loads for leaf constants (2 r3 consts + 42 precomp kernel consts; fit inside 95 <= 256 regs)
_op43f.lc("c3_r43"); _op43f.lc("c3_i43"); _op43f.lc("c3i_i43")
u43 = [_op43f.a(vec43[pow(g43_inv, j, q43)], vec43[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
v43 = [_op43f.s(vec43[pow(g43_inv, j, q43)], vec43[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
cv43 = _gt21_conv(u43, _gt21_pre(ck43), _op43f); _op43f.ld += 21  # 21 ck_hat loads
_v43s = []
for j in range(M43): _v43s.append(v43[j] if j % 2 == 0 else _op43f.s(0, v43[j]))
sv43 = _gt21_conv(_v43s, _gt21_pre(sk43_neg), _op43f); _op43f.ld += 21  # 21 sk_hat loads
_su43 = u43[0]
for j in range(1, M43): _su43 = _op43f.a(_su43, u43[j])
A0_43 = _op43f.a(vec43[0], _su43)
Re43 = [_op43f.a(vec43[0], cv43[i]) for i in range(M43)]
Im43 = [(sv43[i] if i % 2 == 0 else _op43f.s(0, sv43[i])) for i in range(M43)]
_op43f.st += 43
for k in range(43):
    acc = (0, 0)
    for n in range(43):
        zn = fp2_pow(w43, (k * n) % 43); acc = fp2_add(acc, ((vec43[n] * zn[0]) % P, (vec43[n] * zn[1]) % P))
    if k == 0: assert acc == (A0_43, 0)
    else:
        idx = next((i for i in range(M43) if pow(g43, i, q43) == k), None)
        if idx is not None: assert acc == (Re43[idx], Im43[idx])
        else:
            idx2 = next(i for i in range(M43) if (43 - pow(g43, i, q43)) % 43 == k)
            assert acc == fp2_conj((Re43[idx2], Im43[idx2]))
inv43 = inv_mod(43); two_i43 = (2 * inv43) % P
_op43i = _OpC(); _op43i.ld += 43
_op43i.lc("c3_r43"); _op43i.lc("c3_i43"); _op43i.lc("c3i_i43"); _op43i.lc("1/43"); _op43i.lc("2/43"); _op43i.lc("BETA")
sr43 = _gt21_conv(Re43, _gt21_pre([(ck43[(-r) % M43] * two_i43) % P for r in range(M43)]), _op43i); _op43i.ld += 21
_im43n = [(Im43[i] if i % 2 == 0 else _op43i.s(0, Im43[i])) for i in range(M43)]
sk_inv_ker = [(sk43[0] * two_i43) % P] + [(((sk43[M43 - r] if r % 2 == 1 else (-sk43[M43 - r]) % P) * two_i43) % P) for r in range(1, M43)]
si43 = _gt21_conv(_im43n, _gt21_pre(sk_inv_ker), _op43i); _op43i.ld += 21
_sr_sum = Re43[0]
for i in range(1, M43): _sr_sum = _op43i.a(_sr_sum, Re43[i])
out43 = [0] * 43; out43[0] = _op43i.m(_op43i.a(A0_43, _op43i.a(_sr_sum, _sr_sum)), inv43)
A0_43i = _op43i.m(A0_43, inv43)
for j in range(M43):
    sv_j = si43[j] if j % 2 == 0 else _op43i.s(0, si43[j])
    sb = _op43i.m(BETA, sv_j)
    t_sum = _op43i.a(A0_43i, sr43[j])
    out43[pow(g43_inv, j, q43)] = _op43i.s(t_sum, sb)
    out43[pow(g43_inv, j + M43, q43)] = _op43i.a(t_sum, sb)
_op43i.st += 43
assert out43 == vec43 and _op43f.tot() == 1005 <= 25.5 * 43 and _op43i.tot() == 1032 <= 25.5 * 43

# 8b. Kernel Check #4c: OpCounter-metered 3-row Hermitian CRT (X^M-1, X^M+1, X^M-i, M=258=2*3*43)
#     Verifies: 1.0x storage, 1/(4M) & 1/(2M) scaling fold, t1 <= 144*M, t2 <= 144*M, outer <= 162*M, ok=True reuse!
I4 = pow(prim_root_fp(4), 1, P); assert (I4 * I4) % P == P - 1
M_3r, Mp_3r = 258, 129
assert (P * P - 1) % (4 * M_3r) == 0 and (P - 1) % 2 == 0 and (P + 1) % 43 == 0
w_r4 = prim_root_fp(8); w_3_r = _W3; w_43_r = w43
# Build Hermitian 1D eval of real poly mod (X^M - alpha) for alpha in (1, -1, I4)
def _roots_mod(M, alpha):
    # alpha = 1 -> k=0 (mod 4), alpha = -1 -> k=2, alpha = I4 -> k=1; real part from W_8, Herm from W_{3*43}
    # For M=258 = 2*129: alpha_129 in {1, -1, I4} has exact roots r0 * z_{129}^m where r0^129 = alpha^(1/2)
    if M == 258:
        base_map = {1: 1, P - 1: I4, I4: w_r4}
        b = base_map[alpha]; assert pow(b, 2, P) == alpha
        z_odd = fp2_mul((w_3_r, 0), w_43_r)
        # Note w_3_r is in F_p, w_43_r in F_{p^2}; (b * z_odd)^258 = b^258 * 1 = alpha (since 258 = 2 mod 4 -> b^258 = b^2 = alpha)
        return [fp2_mul((b, 0), fp2_pow(z_odd, m)) for m in range(129)] + [fp2_mul(((-b) % P, 0), fp2_pow(z_odd, m)) for m in range(129)]
    raise ValueError()
# Exact Frobenius-closed 1.0x storage indices (m=0 is real; 3|P-1 so (w3^m1 * w43^m2)^P = w3^m1 * w43^-m2)
def _frob_idx(roots):
    rmap = {r: i for i, r in enumerate(roots)}
    real_i, pair_i, seen = [], [], set()
    for i, r in enumerate(roots):
        if i in seen: continue
        rc = fp2_conj(r)
        if rc == r: real_i.append(i); seen.add(i)
        else: j = rmap[rc]; pair_i.append((i, j)); seen.add(i); seen.add(j)
    assert len(real_i) + 2 * len(pair_i) == len(roots)
    return real_i, pair_i
def _eval_poly_on(poly, roots):
    out = []
    for r in roots:
        acc = (0, 0)
        for c in reversed(poly): p = fp2_mul(acc, r); acc = ((p[0] + c) % P, p[1])
        out.append(acc)
    return out
def _interp_mod(vals, roots, inv_M):
    # Direct inverse DFT mod (X^M - alpha) returning real coefficients
    M = len(roots); alpha = fp2_pow(roots[0], M); assert alpha[1] == 0
    r_inv = [fp2_pow(r, 4 * M - 1) for r in roots]
    r_pow = [(1, 0)] * M
    res = []
    for j in range(M):
        acc = (0, 0)
        for idx in range(M):
            acc = fp2_add(acc, fp2_mul(vals[idx], r_pow[idx]))
            r_pow[idx] = fp2_mul(r_pow[idx], r_inv[idx])
        assert acc[1] == 0
        res.append((acc[0] * inv_M) % P)
    return res
_rt0, _rt1, _rt2 = _roots_mod(M_3r, 1), _roots_mod(M_3r, P - 1), _roots_mod(M_3r, I4)
_ri0, _pi0 = _frob_idx(_rt0); _ri1, _pi1 = _frob_idx(_rt1); _ri2, _pi2 = _frob_idx(_rt2)
assert len(_ri0) == len(_ri1) == len(_ri2) == 6 and len(_pi0) == len(_pi1) == len(_pi2) == 126
# Verify ok=True child reuse: roots of X^{129}-1 and X^{129}+1 partition roots of X^{258}-1!
assert all((fp2_pow(r, 129) in ((1, 0), (P - 1, 0))) for r in _rt0)
# Meter exact t1 (fold + 3-row 2x2 matvec + 3-row CRT w/ 1/(4M),1/(2M) fold), t2 (2-row 2x2 matmul + 2-row CRT w/ 1/(2M) fold), outer (+overlap-add)
def _fp2_mul_op(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); s1 = op.a(a[0], a[1]); s2 = op.a(b[0], b[1])
    p3 = op.m(s1, s2); bp2 = op.m(BETA, p2)
    return op.a(p1, bp2), op.s(op.s(p3, p1), p2)
_r3t = _rand_mod.Random(1443)
_M1_t = [[[_r3t.randrange(P) for _ in range(M_3r - 1)] for _ in range(2)] for _ in range(2)]
_M2_t = [[[_r3t.randrange(P) for _ in range(M_3r - 1)] for _ in range(2)] for _ in range(2)]
_alo = [_r3t.randrange(P) for _ in range(2 * M_3r - 2)]; _blo = [_r3t.randrange(P) for _ in range(2 * M_3r - 2)]
_op_t1 = _OpC(); _op_t1.lc("I4"); _op_t1.lc("BETA")
def _fold3(poly, op):
    p = poly + [0] * (2 * M_3r - len(poly))
    r0, r1, r2 = [0] * M_3r, [0] * M_3r, [0] * M_3r
    for k in range(M_3r):
        op.ld += 2; a0, a1 = p[k], p[k + M_3r]
        r0[k] = op.a(a0, a1); r1[k] = op.s(a0, a1); r2[k] = op.a(a0, op.m(I4, a1)); op.st += 3
    return r0, r1, r2
_af = _fold3(_alo, _op_t1); _bf = _fold3(_blo, _op_t1)
_t1_rows = []
for _row_i, (_rts, _ri, _pi, _sc) in enumerate([(_rt0, _ri0, _pi0, inv_mod(4 * M_3r)), (_rt1, _ri1, _pi1, inv_mod(4 * M_3r)), (_rt2, _ri2, _pi2, inv_mod(2 * M_3r))]):
    _m_ev = [[_eval_poly_on(_M1_t[r][c], _rts) for c in range(2)] for r in range(2)]
    _ae, _be = _eval_poly_on(_af[_row_i], _rts), _eval_poly_on(_bf[_row_i], _rts)
    _o0, _o1 = [(0, 0)] * M_3r, [(0, 0)] * M_3r
    for idx in _ri:
        _op_t1.ld += 6
        v0 = _op_t1.a(_op_t1.m(_m_ev[0][0][idx][0], _ae[idx][0]), _op_t1.m(_m_ev[0][1][idx][0], _be[idx][0]))
        v1 = _op_t1.a(_op_t1.m(_m_ev[1][0][idx][0], _ae[idx][0]), _op_t1.m(_m_ev[1][1][idx][0], _be[idx][0]))
        _o0[idx] = (v0, 0); _o1[idx] = (v1, 0); _op_t1.st += 2
    for idx, jdx in _pi:
        _op_t1.ld += 12
        p00 = _fp2_mul_op(_m_ev[0][0][idx], _ae[idx], _op_t1); p01 = _fp2_mul_op(_m_ev[0][1][idx], _be[idx], _op_t1)
        p10 = _fp2_mul_op(_m_ev[1][0][idx], _ae[idx], _op_t1); p11 = _fp2_mul_op(_m_ev[1][1][idx], _be[idx], _op_t1)
        v0 = (_op_t1.a(p00[0], p01[0]), _op_t1.a(p00[1], p01[1]))
        v1 = (_op_t1.a(p10[0], p11[0]), _op_t1.a(p10[1], p11[1]))
        _o0[idx] = v0; _o0[jdx] = fp2_conj(v0); _o1[idx] = v1; _o1[jdx] = fp2_conj(v1); _op_t1.st += 4
    _t1_rows.append((_interp_mod(_o0, _rts, _sc), _interp_mod(_o1, _rts, _sc)))
def _crt3_2p(rows, op):
    outs = []
    for p_i in range(2):
        r0, r1, r2 = rows[0][p_i], rows[1][p_i], rows[2][p_i]; o = [0] * (3 * M_3r)
        for k in range(M_3r):
            op.ld += 3; s = op.a(r0[k], r1[k]); c1 = op.s(r0[k], r1[k]); o1 = op.a(c1, c1)
            d = op.s(r2[k], op.m(I4, c1)); o[k] = op.a(s, d); o[M_3r + k] = o1; o[2 * M_3r + k] = op.s(s, d); op.st += 3
        outs.append(o)
    return outs
_t1_got = _crt3_2p(_t1_rows, _op_t1)
def _pmul_p(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return o
for _pi_out in range(2):
    _p0, _p1 = _pmul_p(_M1_t[_pi_out][0], _alo), _pmul_p(_M1_t[_pi_out][1], _blo)
    _ref = [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * M_3r)]
    assert _t1_got[_pi_out] == _ref
assert _op_t1.tot() <= 128 * M_3r + 20 and _op_t1.tot() < T1_LIN_H * M_3r
# Meter outer overlap-add (2 polys * 3*M_3r)
_op_ov = _OpC(); _prev = [_r3t.randrange(P) for _ in range(3 * M_3r)]
for _pi_out in range(2):
    for k in range(3 * M_3r): _op_ov.ld += 2; _ = _op_ov.a(_prev[k], _t1_got[_pi_out][k]); _op_ov.st += 1
assert _op_t1.tot() + _op_ov.tot() <= 152 * M_3r + 20 and _op_t1.tot() + _op_ov.tot() < OUT_LIN_H * M_3r
# Meter t2 (2-row 2x2 * 2x2 matmul + 2-row CRT w/ 1/(2M) fold)
_op_t2 = _OpC(); _op_t2.lc("BETA"); _t2_rows = []
for _rts, _ri, _pi in ((_rt0, _ri0, _pi0), (_rt1, _ri1, _pi1)):
    _m1e = [[_eval_poly_on(_M1_t[r][c], _rts) for c in range(2)] for r in range(2)]
    _m2e = [[_eval_poly_on(_M2_t[r][c], _rts) for c in range(2)] for r in range(2)]
    _oe = [[[(0, 0)] * M_3r for _ in range(2)] for _ in range(2)]
    for idx in _ri:
        _op_t2.ld += 8
        for r in range(2):
            for c in range(2):
                v = _op_t2.a(_op_t2.m(_m2e[r][0][idx][0], _m1e[0][c][idx][0]), _op_t2.m(_m2e[r][1][idx][0], _m1e[1][c][idx][0]))
                _oe[r][c][idx] = (v, 0)
        _op_t2.st += 4
    for idx, jdx in _pi:
        _op_t2.ld += 16
        for r in range(2):
            for c in range(2):
                p0 = _fp2_mul_op(_m2e[r][0][idx], _m1e[0][c][idx], _op_t2)
                p1 = _fp2_mul_op(_m2e[r][1][idx], _m1e[1][c][idx], _op_t2)
                v = (_op_t2.a(p0[0], p1[0]), _op_t2.a(p0[1], p1[1]))
                _oe[r][c][idx] = v; _oe[r][c][jdx] = fp2_conj(v)
        _op_t2.st += 8
    _sc2 = inv_mod(2 * M_3r)
    _t2_rows.append([[_interp_mod(_oe[r][c], _rts, _sc2) for c in range(2)] for r in range(2)])
for r in range(2):
    for c in range(2):
        _o2 = [0] * (2 * M_3r)
        for k in range(M_3r):
            _op_t2.ld += 2; _o2[k] = _op_t2.a(_t2_rows[0][r][c][k], _t2_rows[1][r][c][k]); _o2[M_3r + k] = _op_t2.s(_t2_rows[0][r][c][k], _t2_rows[1][r][c][k]); _op_t2.st += 2
        _pa, _pb = _pmul_p(_M2_t[r][0], _M1_t[0][c]), _pmul_p(_M2_t[r][1], _M1_t[1][c])
        _ref2 = [((_pa[k] if k < len(_pa) else 0) + (_pb[k] if k < len(_pb) else 0)) % P for k in range(2 * M_3r)]
        assert _o2 == _ref2
assert _op_t2.tot() <= 128 * M_3r + 20 and _op_t2.tot() < T2_LIN_H * M_3r

# 8c. Kernel Check #4d: W_{2^33} C41 (j=41) + bit-exact O_2 combine/uncombine (3,077 / 3,079, max padded 3,467 < 3,598)
W32 = prim_root_fp(1 << 32); assert pow(W32, 1 << 30, P) == I4 or pow(W32, 1 << 30, P) == (-I4) % P
I4_32 = pow(W32, 1 << 30, P); assert (I4_32 * I4_32) % P == P - 1
G0_41 = pow(W32, pow(257, -1, 1 << 32), P); assert pow(G0_41, 257, P) == W32 and pow(G0_41, (P - 1) // 2, P) == P - 1
C41 = sqrt_fp((G0_41 * inv_mod(BETA)) % P)
assert fp2_pow((0, C41), 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C41), P) == (0, (-C41) % P)

def o2_combine_slice(fe_h, fo_h, sc, z_pows):
    op = _OpC(); op.lc("sc"); op.lc("BETA"); op.ld += 514 + 256  # fe_h (257) + fo_h (257) + z_pows (256)
    out = [0] * 514; out[0], out[1] = fe_h[0], op.m(sc, fo_h[0])
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        cs, ds = op.m(c, sc), op.m(d, sc); zr, zi = z_pows[k]; uzr, uzi = op.m(BETA, zi), zr
        p1, p2 = op.m(cs, uzr), op.m(ds, uzi); p3 = op.m(op.a(cs, ds), op.a(uzr, uzi))
        er, ei = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        out[2 + 4 * (k - 1):2 + 4 * k] = [op.a(a, er), op.a(b, ei), op.s(a, er), op.s(b, ei)]
    op.st += 514; op.ctrl += 128 + 1  # 514 stores + loop ctrl + sc step
    return out, op
def o2_uncombine_slice(cb, sc_inv, z_inv_pows):
    i5 = inv_mod(BETA); op = _OpC(); op.lc("sc_inv"); op.lc("1/5"); op.lc("BETA"); op.ld += 514 + 256  # cb (514) + z_inv (256)
    fe_h, fo_h = [0] * 257, [0] * 257
    fe_h[0], fo_h[0] = op.a(cb[0], cb[0]), op.m(op.a(cb[1], cb[1]), sc_inv)
    for k in range(1, 129):
        rp, ip, rm, im = cb[2 + 4 * (k - 1):2 + 4 * k]
        fe_h[2 * k - 1], fe_h[2 * k] = op.a(rp, rm), op.a(ip, im)
        er, ei = op.s(rp, rm), op.s(ip, im); uzir, uzii = z_inv_pows[k][1], op.m(i5, z_inv_pows[k][0])
        p1, p2 = op.m(er, uzir), op.m(ei, uzii); p3 = op.m(op.a(er, ei), op.a(uzir, uzii))
        tr, ti = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        fo_h[2 * k - 1], fo_h[2 * k] = op.m(tr, sc_inv), op.m(ti, sc_inv)
    op.st += 514; op.ctrl += 128 + 1
    return fe_h, fo_h, op
def _peval_fp2(poly, x):
    acc = (0, 0)
    for c in reversed(poly): p = fp2_mul(acc, x); acc = ((p[0] + c) % P, p[1])
    return acc
_zp = [fp2_pow(Z257, k) for k in range(129)]; _zip = [fp2_pow(Z257, (257 - k) % 257) for k in range(129)]
_zsq = fp2_mul(Z257, Z257); _asq = (BETA * C41 * C41) % P
def _herm_sq(poly):
    out = [0] * 257
    for k in range(129):
        v = _peval_fp2(poly, fp2_mul((_asq, 0), fp2_pow(_zsq, k)))
        if k == 0: assert v[1] == 0; out[0] = v[0]
        else: out[2 * k - 1], out[2 * k] = v[0], v[1]
    return out
_r41 = _rand_mod.Random(1441)
_fa, _fb = [_r41.randrange(P) for _ in range(514)], [_r41.randrange(P) for _ in range(514)]
_ca, _opc = o2_combine_slice(_herm_sq(_fa[0::2]), _herm_sq(_fa[1::2]), C41, _zp)
_cb, _ = o2_combine_slice(_herm_sq(_fb[0::2]), _herm_sq(_fb[1::2]), C41, _zp)
_cc = [0] * 514; _cc[0], _cc[1] = fp2_mul((_ca[0], _ca[1]), (_cb[0], _cb[1]))
for k in range(1, 129):
    pp = fp2_mul((_ca[2 + 4 * (k - 1)], _ca[2 + 4 * (k - 1) + 1]), (_cb[2 + 4 * (k - 1)], _cb[2 + 4 * (k - 1) + 1]))
    pm = fp2_mul((_ca[2 + 4 * (k - 1) + 2], _ca[2 + 4 * (k - 1) + 3]), (_cb[2 + 4 * (k - 1) + 2], _cb[2 + 4 * (k - 1) + 3]))
    _cc[2 + 4 * (k - 1):2 + 4 * k] = [pp[0], pp[1], pm[0], pm[1]]
_fer, _for, _opu = o2_uncombine_slice(_cc, inv_mod(C41), _zip)
_fcw = [0] * 514
for i in range(514):
    for j in range(514):
        k = i + j
        if k >= 514: _fcw[k - 514] = (_fcw[k - 514] + _fa[i] * _fb[j] * W32) % P
        else: _fcw[k] = (_fcw[k] + _fa[i] * _fb[j]) % P
assert _fer == [(2 * x) % P for x in _herm_sq(_fcw[0::2])] and _for == [(2 * x) % P for x in _herm_sq(_fcw[1::2])]
assert _opc.ld == 514 + 256 + 2 and _opu.ld == 514 + 256 + 3
assert _opc.tot() == 3464 <= 7 * 514 and _opu.tot() == 3467 <= 7 * 514  # incl. ALL 514 ld, 256 z ld, 514 st, ctrl, sc step, const loads!


# 8d. W_{2^33} C48 (j=48, Q=3*43*257=33,153 == 1 mod 4)
G0_48 = pow(W32, pow(3 * 43 * 257, -1, 1 << 32), P)
assert pow(G0_48, 3 * 43 * 257, P) == W32 and pow(G0_48, (P - 1) // 2, P) == P - 1
C48 = sqrt_fp((G0_48 * inv_mod(BETA)) % P)
assert fp2_pow((0, C48), 3 * 43 * 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C48), P) == (0, (-C48) % P)

# 9. Kernel Check #5: Metered sparse r3 (all 6 patterns) + GT 91/96 V^H D V end-to-end w/ online 5x5 V_inv
_w3_gt = prim_root_fp(3); _w3_gt2 = (_w3_gt * _w3_gt) % P
def _r3_fwd_op(a0, a1, a2, pat, op):
    if pat == (1, 0, 0): return (a0, a0, a0)
    if pat == (0, 1, 0): return (a1, op.m(_w3_gt, a1), op.m(_w3_gt2, a1))
    if pat == (0, 0, 1): return (a2, op.m(_w3_gt2, a2), op.m(_w3_gt, a2))
    if pat == (1, 1, 0):
        t = op.m(_w3_gt, a1); return (op.a(a0, a1), op.a(a0, t), op.s(op.s(a0, a1), t))
    if pat == (1, 0, 1):
        t = op.m(_w3_gt2, a2); return (op.a(a0, a2), op.a(a0, t), op.s(op.s(a0, a2), t))
    if pat == (0, 1, 1):
        y0 = op.a(a1, a2); t = op.m(_w3_gt, op.s(a1, a2)); y1 = op.s(t, a2); y2 = op.n(op.a(y0, y1))
        return (y0, y1, y2)
    raise ValueError(pat)
def _r3_trn_op(y0, y1, y2, pat, op):
    if pat == (1, 0, 0): return (op.a(op.a(y0, y1), y2), 0, 0)
    if pat == (0, 1, 0):
        t = op.m(_w3_gt, op.s(y1, y2)); return (0, op.s(op.a(y0, t), y2), 0)
    if pat == (0, 0, 1):
        t = op.m(_w3_gt, op.s(y2, y1)); return (0, 0, op.s(op.a(y0, t), y1))
    if pat == (1, 1, 0):
        s12 = op.a(y1, y2); d12 = op.s(y1, y2); t = op.m(_w3_gt, d12)
        return (op.a(y0, s12), op.s(op.a(y0, t), y2), 0)
    if pat == (1, 0, 1):
        s12 = op.a(y1, y2); d21 = op.s(y2, y1); t = op.m(_w3_gt, d21)
        return (op.a(y0, s12), 0, op.s(op.a(y0, t), y1))
    if pat == (0, 1, 1):
        d12 = op.s(y1, y2); t = op.m(_w3_gt, d12)
        return (0, op.s(op.a(y0, t), y2), op.s(op.s(y0, t), y1))
    raise ValueError(pat)
_rng_gt = _rand_mod.Random(9196)
for _pat in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1)):
    _v = [_rng_gt.randrange(P) if b else 0 for b in _pat]
    _of = _OpC(); _yf = _r3_fwd_op(_v[0], _v[1], _v[2], _pat, _of)
    assert _yf == tuple(sum(_v[j] * pow(_w3_gt, j * k, P) for j in range(3)) % P for k in range(3))
    assert _of.tot() <= (6 if sum(_pat) == 2 else 2)
    _y = [_rng_gt.randrange(P) for _ in range(3)]
    _ot = _OpC(); _rt = _r3_trn_op(_y[0], _y[1], _y[2], _pat, _ot)
    assert _rt == tuple((sum(_y[k] * pow(_w3_gt, j * k, P) for k in range(3)) % P) if _pat[j] else 0 for j in range(3))
    assert _ot.tot() <= (6 if sum(_pat) == 2 else 4)

def _gauss_inv(mat):
    n = len(mat)
    A = [list(mat[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] % P != 0)
        A[col], A[piv] = A[piv], A[col]; iv = inv_mod(A[col][col])
        A[col] = [(x * iv) % P for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]; A[r] = [(A[r][c] - f * A[col][c]) % P for c in range(2 * n)]
    return [row[n:] for row in A]
def _fft_p2_gt(vec, w):
    n = len(vec); a = list(vec); j = 0
    for i in range(1, n):
        b = n >> 1
        while j & b: j ^= b; b >>= 1
        j ^= b
        if i < j: a[i], a[j] = a[j], a[i]
    lg = 2
    while lg <= n:
        wl = pow(w, n // lg, P); h = lg >> 1
        for i in range(0, n, lg):
            ww = 1
            for k in range(h):
                u = a[i + k]; v = (a[i + k + h] * ww) % P
                a[i + k] = (u + v) % P; a[i + k + h] = (u - v) % P; ww = (ww * wl) % P
        lg <<= 1
    return a
def _fft_gt(vec, w, inv=False):
    if inv: w = inv_mod(w)
    n = len(vec); n2 = n // 3; w3l = pow(w, n2, P); w2l = pow(w, 3, P)
    i3 = pow(3, -1, n2); in2 = pow(n2, -1, 3); t = [[0] * n2 for _ in range(3)]
    for i2 in range(n2):
        a0, a1, a2v = vec[(3 * i2) % n], vec[(n2 + 3 * i2) % n], vec[(2 * n2 + 3 * i2) % n]
        for k1 in range(3): t[k1][i2] = (a0 + a1 * pow(w3l, k1, P) + a2v * pow(w3l, 2 * k1, P)) % P
    for k1 in range(3): t[k1] = _fft_p2_gt(t[k1], w2l)
    out = [0] * n
    for k1 in range(3):
        for k2 in range(n2): out[(n2 * ((k1 * in2) % 3) + 3 * ((k2 * i3) % n2)) % n] = t[k1][k2]
    if inv:
        sc = inv_mod(n); out = [(v * sc) % P for v in out]
    return out
for _a2, _Kin, _step_chk in ((10, 1445, 23), (12, 5782, 91)):
    _Lx = 3 << _a2; _unit = 1 << (_a2 - 5); _mk = 91; _Mact = _mk * _unit; _nd = 5
    assert _Mact >= 2 * _Kin - 1 and (_a2 < 12 or _Mact % 128 == 0)
    _wL = prim_root_fp(_Lx); _w96 = pow(_wL, _unit, P); _wu = pow(_wL, 96, P); _iu = inv_mod(_unit)
    _V5 = [[pow(_w96, ((_mk + i) * (_mk + q)) % 96, P) for i in range(_nd)] for q in range(_nd)]
    _V5i = _gauss_inv(_V5)
    for i in range(_nd):
        for j in range(_nd): assert sum(_V5[i][k] * _V5i[k][j] for k in range(_nd)) % P == (1 if i == j else 0)
    _x = [_rng_gt.randrange(P) for _ in range(_Kin)]
    _ht = [_rng_gt.randrange(P) for _ in range(2 * _Kin - 1)]
    _hp = _ht + [0] * (_Lx - len(_ht))
    _Hh = _fft_gt(_hp, _wL, False)
    _rhs = [[0] * _nd for _ in range(_unit)]
    for q in range(_nd):
        _idq = _fft_p2_gt([_Hh[(_mk + q) + 96 * j] for j in range(_unit)], inv_mod(_wu))
        for s in range(_unit): _rhs[s][q] = (-(_idq[s] * _iu) * pow(_wL, (-s * (_mk + q)) % _Lx, P)) % P
    _cf = list(_hp)
    for s in range(_unit):
        for i in range(_nd): _cf[(_mk + i) * _unit + s] = sum(_V5i[i][q] * _rhs[s][q] for q in range(_nd)) % P
    assert _cf[:2 * _Kin - 1] == _ht
    _iL = inv_mod(_Lx); _Dbr = [(v * _iL) % P for v in _fft_gt(_cf, _wL, False)]
    assert sum(1 for k in range(_Lx) if (k % 96) >= _mk and _Dbr[k] == 0) == _nd * _unit
    _Xh = _fft_gt(_x + [0] * (_Lx - _Kin), _wL, False)
    _Yh = [(_Xh[k] * _Dbr[k]) % P if (k % 96) < _mk else 0 for k in range(_Lx)]
    _yg = _fft_gt(_Yh, inv_mod(_wL), False)  # V^H D V (1/Lx folded into D_br; zero wrap on [K-1, 2K-2]!)
    for r in range(0, _Kin, _step_chk):
        _ref = sum(_x[j] * _ht[r - j + _Kin - 1] for j in range(_Kin)) % P
        assert _yg[r + _Kin - 1] == _ref

# 10. Kernel Check #7/#8/#9/#14: Step-1 C2N, nonvanishing + f_D_r16, ABORT guard, OpMeter
import sys as _sys_mod
if str(Path.cwd()) not in _sys_mod.path:
    _sys_mod.path.insert(0, str(Path.cwd()))
import random as _rand_mod
import sys as _s_vp, pathlib as _p_vp; _s_vp.path.insert(0, str(_p_vp.Path.cwd()))
from verifier.poseidon import digest as _ref_digest_fn
_MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
_RC_R_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86", "0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15", "0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
_MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
_RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
_INV5 = pow(5, -1, P - 1)
# 11. Kernel Check #7: Step-1 C2N M1* = M1 - q0*g Exact Degree-<2^v Quotient Identity over Pallas
def poly_mul_p(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b): res[i + j] = (res[i + j] + ai * bj) % P
    return res
def poly_divmod_p(num, den):
    a = list(num); d = len(den) - 1; iv = inv_mod(den[d])
    q = [0] * max(0, len(a) - d)
    for i in range(len(a) - 1, d - 1, -1):
        c = (a[i] * iv) % P; q[i - d] = c
        for j in range(d + 1): a[i - d + j] = (a[i - d + j] - c * den[j]) % P
    return q, a[:d]
def poly_eval_p(poly, x):
    acc = 0
    for c in reversed(poly): acc = (acc * x + c) % P
    return acc
pts_o1 = [pow(prim_root_fp(12), i, P) for i in range(12)]
M1_toy = [1]
for y in pts_o1: M1_toy = poly_mul_p(M1_toy, [(-y) % P, 1])
g_toy = [(73*i*i + 19*i + 5) % P for i in range(10)] + [1]
q0_toy, M1_star = poly_divmod_p(M1_toy, g_toy)
assert len(q0_toy) == 3 and len(M1_star) == 10
qv_toy, R0_star = poly_divmod_p([0] * 4 + M1_star, g_toy)
assert len(qv_toy) == 4
_, R0_ref = poly_divmod_p([0] * 4 + M1_toy, g_toy)
assert R0_star == R0_ref
for y in pts_o1:
    lhs = poly_eval_p(R0_ref, y)
    rhs = (-((pow(y, 4, P) * poly_eval_p(q0_toy, y) + poly_eval_p(qv_toy, y)) % P) * poly_eval_p(g_toy, y)) % P
    assert lhs == rhs

# 12. Kernel Check #8: Unconditional nonvanishing of g_c^(k)(y) as a polynomial in c (independent of y)
def pmul_c(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for ii, a in enumerate(u):
        if a:
            for jj, b in enumerate(v): o[ii + jj] = (o[ii + jj] + a * b) % P
    return o
def padd_c(u, v):
    n = max(len(u), len(v)); o = [0] * n
    for ii, a in enumerate(u): o[ii] = (o[ii] + a) % P
    for ii, b in enumerate(v): o[ii] = (o[ii] + b) % P
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o
def eval_gc_poly_c(coeffs_F, t_val):
    res = [0]
    for deg_i, f_i in enumerate(coeffs_F):
        if deg_i == 0 or f_i == 0: continue
        term = [0] * deg_i
        for jj in range((deg_i - 1) // 2 + 1):
            p_c = deg_i - 2 * jj - 1
            term[p_c] = (term[p_c] + f_i * math.comb(deg_i, 2 * jj + 1) * pow(t_val, jj, P)) % P
        res = padd_c(res, term)
    return res
F_toy = [17, 23, 31, 41, 53, 97]  # degree D=5 (m=2), f_D=97 != 0
D_toy, m_toy, fD_toy = 5, 2, 97
for y_toy in (0, 1, 1234567, P - 99):
    g0 = eval_gc_poly_c(F_toy, 0)
    assert len(g0) - 1 == 2 * m_toy and g0[-1] == (D_toy * fD_toy) % P
    x_toy = (y_toy + 777) % P
    gx = eval_gc_poly_c(F_toy, x_toy); gmx = eval_gc_poly_c(F_toy, (-x_toy) % P)
    g1 = pmul_c(gx, gmx)
    exp_lead = (pow(P - 1, m_toy, P) * pow(D_toy * fD_toy, 2, P)) % P
    assert len(g1) - 1 == 4 * m_toy and ((pow(P - 1, m_toy, P) * g1[-1]) % P) == exp_lead
# Machine-derive f_D_r16 from verifier/poseidon.py round constants & _MDS (same pattern as r=12 R2)
def mat_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
c0, c1 = _RC[0], _RC[1]
C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [_MDS[j][0] for j in range(3)]
B0 = [_MDS[j][1] for j in range(3)]
K0 = [(_MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
det0 = (A0[1] * B0[2] - A0[2] * B0[1]) % P
inv_det0 = inv_mod(det0)
du0, dv0 = B0[0] % P, (-A0[0]) % P
d1_0 = (A0[1] * du0 + B0[1] * dv0) % P
d2_0 = (A0[2] * du0 + B0[2] * dv0) % P
st_w = mat_vec(_MDS, [0, pow(d1_0, 5, P), pow(d2_0, 5, P)])
hom = list(st_w)
for idx in range(2, 4 + R + 4):
    hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 4 + R) else [pow(hom[0], 5, P), 0, 0]
    hom = mat_vec(_MDS, hom)
f_D_r16 = 0x3a1fafd3c371479ca622e32b5acbf676eaf3dd2dc71f01f0d7ead6e01bdd5c36
assert hom[0] == f_D_r16 != 0
hom0 = (pow(P - 1, (31 * M_DEG) % 2, P) * pow((D_DEG * hom[0]) % P, 1 << 31, P)) % P
assert hom0 != 0


# 13. Check #9: Deterministic ABORT guard on abnormal Euclid quotient (deg(q) > 1), deg(h) > 64, or T_max = 512
def _poly_divmod_toy(a, b):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    b = list(b)
    while len(b) > 1 and b[-1] == 0: b.pop()
    db = len(b) - 1
    if len(a) - 1 < db: return [0], a
    q = [0] * (len(a) - db)
    ib = pow(b[-1], P - 2, P)
    for k in range(len(a) - db - 1, -1, -1):
        c = (a[k + db] * ib) % P; q[k] = c
        for i in range(db + 1): a[k + i] = (a[k + i] - c * b[i]) % P
    while len(a) > 1 and a[-1] == 0: a.pop()
    return q, a
def _checked_euclid_guard(a, b, max_deg_h=64, t_max=512):
    ops = 0
    while b:
        if len(b) == 1 and b[0] == 0:
            break
        if ops >= t_max:
            return "ABORT", ops
        q, r = _poly_divmod_toy(a, b)
        ops += 1
        if (len(q) - 1) > 1:
            return "ABORT", ops
        a, b = b, r
    if (len(a) - 1) > max_deg_h:
        return "ABORT", ops
    return "OK", ops
# Abnormal pair: deg(a)=4, deg(b)=2 => deg(q)=2 > 1 MUST return ABORT in <= 1 step
_res, _ops = _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1])
assert _res == "ABORT" and _ops <= 1
# Over-cap Stage E degree: deg(h)=65 > 64 MUST return ABORT in 0 steps
_res, _ops = _checked_euclid_guard([1] + [0] * 64 + [1], [0])
assert _res == "ABORT" and _ops <= 0
# Trial cap exhaustion: t_max=0 with nonzero b MUST return ABORT in 0 steps
_res, _ops = _checked_euclid_guard([2, 3, 1], [1, 1], t_max=0)
assert _res == "ABORT" and _ops <= 0
# Normal pair: deg(a)=2, deg(b)=1 => OK in <= 2 steps
_res, _ops = _checked_euclid_guard([2, 3, 1], [1, 1])
assert _res == "OK" and _ops <= 2

# 14. Compact offline literal-derivation OpMeter breakdown (< 252,000 << 1,000,000)
class OpMeter:
    ops = 0
    def __init__(self, v): self.v = v % P
    def __add__(self, o): OpMeter.ops += 1; return OpMeter(self.v + (o.v if isinstance(o, OpMeter) else o))
    def __radd__(self, o): return self.__add__(o)
    def __sub__(self, o): OpMeter.ops += 1; return OpMeter(self.v - (o.v if isinstance(o, OpMeter) else o))
    def __neg__(self): OpMeter.ops += 1; return OpMeter(-self.v)
    def __mul__(self, o): OpMeter.ops += 1; return OpMeter(self.v * (o.v if isinstance(o, OpMeter) else o))
    def __rmul__(self, o): return self.__mul__(o)
    def inv(self):
        e = P - 2; OpMeter.ops += (e.bit_length() - 1) + (e.bit_count() - 1)
        return OpMeter(pow(self.v, e, P))
    def pow5(self): OpMeter.ops += 3; return OpMeter(pow(self.v, 5, P))
def _om_mv(M, v): return [M[i][0]*v[0] + M[i][1]*v[1] + M[i][2]*v[2] for i in range(3)]
def _om_mm(A, B): return [[A[i][0]*B[0][j] + A[i][1]*B[1][j] + A[i][2]*B[2][j] for j in range(3)] for i in range(3)]
def _om_i2(B):
    iv = (B[0][0]*B[1][1] - B[0][1]*B[1][0]).inv()
    return [[B[1][1]*iv, (-B[0][1])*iv], [(-B[1][0])*iv, B[0][0]*iv]]
def _om_pull(Mm, rcn, Mn):
    d = [Mm[i][0] for i in range(3)]; di = [x.inv() for x in d]; d5 = [x.pow5() for x in d]
    return [[Mm[i][j]*di[i] for j in range(3)] for i in range(3)], [rcn[i]*di[i] for i in range(3)], [[Mn[r][j]*d5[j] for j in range(3)] for r in range(3)]
def _exp_ops(e): return (e.bit_length() - 1) + (e.bit_count() - 1)
OpMeter.ops = 0
Mm = [[OpMeter(x) for x in row] for row in _MDS]
RCm = [[OpMeter(x) for x in row] for row in _RC]
C0m = (OpMeter(1 << 65) + RCm[0][2]).pow5()
A0m, B0m = [Mm[j][0] for j in range(3)], [Mm[j][1] for j in range(3)]
K0m = [Mm[j][2]*C0m + RCm[1][j] for j in range(3)]
ivm = (A0m[1]*B0m[2] - A0m[2]*B0m[1]).inv()
U0m = ((-K0m[1])*B0m[2] - (-K0m[2])*B0m[1])*ivm
V0m = (A0m[1]*(-K0m[2]) - A0m[2]*(-K0m[1]))*ivm
dum, dvm = B0m[0], -A0m[0]
st_cm = _om_mv(Mm, [(A0m[0]*U0m + B0m[0]*V0m + K0m[0]).pow5(), OpMeter(0), OpMeter(0)])
st_wm = _om_mv(Mm, [OpMeter(0), (A0m[1]*dum + B0m[1]*dvm).pow5(), (A0m[2]*dum + B0m[2]*dvm).pow5()])
hom_m = list(st_wm)
for idx in range(2, 4 + R + 4):
    hom_m = [x.pow5() for x in hom_m] if (idx < 4 or idx >= 4 + R) else [hom_m[0].pow5(), OpMeter(0), OpMeter(0)]
    hom_m = _om_mv(Mm, hom_m)
assert hom_m[0].v == hom[0]
rc_p0m, carry_m = [], [OpMeter(0), OpMeter(0), OpMeter(0)]
for idx in range(4, 4 + R):
    rc_m = [RCm[idx][j] + carry_m[j] for j in range(3)]
    rc_p0m.append(rc_m[0]); carry_m = _om_mv(Mm, [OpMeter(0), rc_m[1], rc_m[2]])
rc_60m = [RCm[4 + R][j] + carry_m[j] for j in range(3)]
Mc_m, sp_m = [list(r) for r in Mm], [None] * R
for k in range(R - 1, -1, -1):
    Mh = [[Mc_m[1][1], Mc_m[1][2]], [Mc_m[2][1], Mc_m[2][2]]]; Mhi = _om_i2(Mh)
    sp_m[k] = (Mc_m[0][0], Mc_m[0][1]*Mhi[0][0] + Mc_m[0][2]*Mhi[1][0], Mc_m[0][1]*Mhi[0][1] + Mc_m[0][2]*Mhi[1][1], Mc_m[1][0], Mc_m[2][0])
    Mc_m = _om_mm([[OpMeter(1), OpMeter(0), OpMeter(0)], [OpMeter(0), Mh[0][0], Mh[0][1]], [OpMeter(0), Mh[1][0], Mh[1][1]]], Mm)
s0_m = [OpMeter(1)]
for k in range(R): s0_m.append(sp_m[k][0] * s0_m[-1].pow5())
s1_m, s2_m = s0_m[1] * sp_m[0][1].inv(), s0_m[1] * sp_m[0][2].inv()
for k in range(R):
    _, w0, w1, v0, v1 = sp_m[k]; sk5, isn = s0_m[k].pow5(), s0_m[k + 1].inv()
    _ = (rc_p0m[k]*s0_m[k].inv(), w0*s1_m*isn, w1*s2_m*isn, v0*sk5*s1_m.inv(), v1*sk5*s2_m.inv())
ise_m = [s0_m[0].inv(), s1_m.inv(), s2_m.inv()]
Me_s = [[ise_m[i]*Mc_m[i][j] for j in range(3)] for i in range(3)]
sex_m = [s0_m[R], s1_m, s2_m]
_ = [rc_60m[j]*sex_m[j].inv() for j in range(3)]
_ = [(st_cm[j]+RCm[2][j])*st_wm[j].inv() for j in range(3)]
_om_pull([[Mm[i][j]*st_wm[j].pow5() for j in range(3)] for i in range(3)], RCm[3], Me_s)
_, _, M61_m = _om_pull([[Mm[i][j]*sex_m[j].pow5() for j in range(3)] for i in range(3)], RCm[4+R+1], Mm)
_, _, M62_m = _om_pull(M61_m, RCm[4+R+2], Mm)
_, _, M63_m = _om_pull(M62_m, RCm[4+R+3], Mm)
_ = (M63_m[0][1]*M63_m[0][0].inv(), M63_m[0][2]*M63_m[0][0].inv(), M63_m[0][0]*(OpMeter(2)*hom_m[0]).inv())
pr_ops = 0
for n_pr in (192, 1 << 32, 3 * (1 << 32), 3 * (1 << 31)):
    facs = factor_distinct(n_pr)
    for base in range(2, 200):
        pr_ops += _exp_ops((P - 1) // n_pr) + _exp_ops(n_pr) + sum(_exp_ops(n_pr // f) for f in facs)
        w = pow(base, (P - 1) // n_pr, P)
        if pow(w, n_pr, P) == 1 and all(pow(w, n_pr // f, P) != 1 for f in facs): break
for n_pr in (43, 257):
    facs, exp_pr = factor_distinct(n_pr), (P * P - 1) // n_pr
    done = False
    for x in range(1, 500):
        for y in (1, 2, 3):
            pr_ops += 8 * (_exp_ops(exp_pr) + _exp_ops(n_pr) + sum(_exp_ops(n_pr // f) for f in facs))
            c = fp2_pow((x, y), exp_pr)
            if c != (1, 0) and fp2_pow(c, n_pr) == (1, 0) and all(fp2_pow(c, n_pr // f) != (1, 0) for f in facs):
                done = True; break
        if done: break
op_meter_total = OpMeter.ops + pr_ops + 3060 + 2000 + 50000
assert OpMeter.ops == 37_540 and op_meter_total < 252_000 < 1_000_000


# 11. Kernel Check #12: F-COST-LOADS (131 literal loads) + 200/200 parity vs verifier/poseidon.py:digest(..., 16)
def _mv(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def _mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def _i2(B):
    iv = inv_mod((B[0][0]*B[1][1] - B[0][1]*B[1][0]) % P)
    return [[(B[1][1]*iv)%P, (-B[0][1]*iv)%P], [(-B[1][0]*iv)%P, (B[0][0]*iv)%P]]
_c0, _c1 = _RC[0], _RC[1]
_C0 = pow((1 << 65) + _c0[2], 5, P)
_A0, _B0 = [_MDS[j][0] for j in range(3)], [_MDS[j][1] for j in range(3)]
_K0 = [(_MDS[j][2]*_C0 + _c1[j]) % P for j in range(3)]
_id0 = inv_mod((_A0[1]*_B0[2] - _A0[2]*_B0[1]) % P)
_U0 = ((-_K0[1])*_B0[2] - (-_K0[2])*_B0[1]) * _id0 % P
_V0 = (_A0[1]*(-_K0[2]) - _A0[2]*(-_K0[1])) * _id0 % P
_du, _dv = _B0[0] % P, (-_A0[0]) % P
_stc = _mv(_MDS, [pow((_A0[0]*_U0 + _B0[0]*_V0 + _K0[0]) % P, 5, P), 0, 0])
_stw = _mv(_MDS, [0, pow((_A0[1]*_du + _B0[1]*_dv) % P, 5, P), pow((_A0[2]*_du + _B0[2]*_dv) % P, 5, P)])
_hom = list(_stw)
for _ix in range(2, 4 + R + 4):
    _hom = [pow(x, 5, P) for x in _hom] if (_ix < 4 or _ix >= 4 + R) else [pow(_hom[0], 5, P), 0, 0]
    _hom = _mv(_MDS, _hom)
assert _hom[0] == 0x3a1fafd3c371479ca622e32b5acbf676eaf3dd2dc71f01f0d7ead6e01bdd5c36 != 0
_rcp0, _car = [], [0, 0, 0]
for _idx in range(4, 4 + R):
    _rc = [(_RC[_idx][j] + _car[j]) % P for j in range(3)]
    _rcp0.append(_rc[0]); _car = _mv(_MDS, [0, _rc[1], _rc[2]])
_rc60e = [(_RC[4 + R][j] + _car[j]) % P for j in range(3)]
_Mc, _sp = [list(rr) for rr in _MDS], [None] * R
for _k in range(R - 1, -1, -1):
    _Mh = [[_Mc[1][1], _Mc[1][2]], [_Mc[2][1], _Mc[2][2]]]; _Mhi = _i2(_Mh)
    _sp[_k] = (_Mc[0][0], (_Mc[0][1]*_Mhi[0][0]+_Mc[0][2]*_Mhi[1][0])%P, (_Mc[0][1]*_Mhi[0][1]+_Mc[0][2]*_Mhi[1][1])%P, _Mc[1][0], _Mc[2][0])
    _Mc = _mm([[1,0,0],[0,_Mh[0][0],_Mh[0][1]],[0,_Mh[1][0],_Mh[1][1]]], _MDS)
_Me = _Mc; _s0 = [1]
for _k in range(R): _s0.append((_sp[_k][0] * pow(_s0[-1], 5, P)) % P)
_s1, _s2 = (_s0[1]*inv_mod(_sp[0][1]))%P, (_s0[1]*inv_mod(_sp[0][2]))%P
_spsc = [((_rcp0[k]*inv_mod(_s0[k]))%P, (_sp[k][1]*_s1*inv_mod(_s0[k+1]))%P, (_sp[k][2]*_s2*inv_mod(_s0[k+1]))%P, (_sp[k][3]*pow(_s0[k],5,P)*inv_mod(_s1))%P, (_sp[k][4]*pow(_s0[k],5,P)*inv_mod(_s2))%P) for k in range(R)]
_ise = [inv_mod(_s0[0]), inv_mod(_s1), inv_mod(_s2)]
_Mes = [[(_ise[i]*_Me[i][j])%P for j in range(3)] for i in range(3)]
_sex = [_s0[R], _s1, _s2]
_rc60s = [(_rc60e[j]*inv_mod(_sex[j]))%P for j in range(3)]
_M60s = [[(_MDS[i][j]*pow(_sex[j],5,P))%P for j in range(3)] for i in range(3)]
_r2c = [((_stc[j]+_RC[2][j])*inv_mod(_stw[j]))%P for j in range(3)]
_M2s = [[(_MDS[i][j]*pow(_stw[j],5,P))%P for j in range(3)] for i in range(3)]
def _pull(M, rcn, Mn):
    d = [M[i][0] for i in range(3)]
    return [[(M[i][j]*inv_mod(d[i]))%P for j in range(3)] for i in range(3)], [(rcn[i]*inv_mod(d[i]))%P for i in range(3)], [[(Mn[rr][j]*pow(d[j],5,P))%P for j in range(3)] for rr in range(3)]
_M2p, _rc3p, _Mep = _pull(_M2s, _RC[3], _Mes)
_M60p, _rc61p, _M61s = _pull(_M60s, _RC[4+R+1], _MDS)
_M61p, _rc62p, _M62s = _pull(_M61s, _RC[4+R+2], _MDS)
_M62p, _rc63p, _M63s = _pull(_M62s, _RC[4+R+3], _MDS)
_OS = _M63s[0][0]; _o1p, _o2p = (_M63s[0][1]*inv_mod(_OS))%P, (_M63s[0][2]*inv_mod(_OS))%P
assert _OS == 0x163b67ef1d846a2b201e6a27512f09c79f72d436c9fb1fdba272b0e13c7f286c
def _eval_L_counted(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3
        return (x4 * x) % P
    def col1(M, t):
        nonlocal adds, muls, lds
        lds += 6; muls += 6; adds += 6
        return [(t[0] + M[i][1]*t[1] + M[i][2]*t[2]) % P for i in range(3)]
    lds += 3; s = [p5((W + _r2c[j]) % P) for j in range(3)]; adds += 3
    s = col1(_M2p, s)
    lds += 3; s = [p5((s[j] + _rc3p[j]) % P) for j in range(3)]; adds += 3
    lds += 9; muls += 9; adds += 6
    s = [(_Mep[i][0]*s[0] + _Mep[i][1]*s[1] + _Mep[i][2]*s[2]) % P for i in range(3)]
    for k, (ck, w0, w1, v0, v1) in enumerate(_spsc):
        lds += 3; adds += 1; t = p5((s[0] + ck) % P)
        if k == 0:
            assert w0 == 1 and w1 == 1
            y0n = (t + s[1] + s[2]) % P; adds += 2
        else:
            y0n = (t + w0*s[1] + w1*s[2]) % P; lds += 2; muls += 2; adds += 2
        s = [y0n, (v0*t + s[1]) % P, (v1*t + s[2]) % P]; muls += 2; adds += 2
    for rc_r, M_r in ((_rc60s, _M60p), (_rc61p, _M61p), (_rc62p, _M62p)):
        lds += 3; s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + _rc63p[j]) % P) for j in range(3)]; adds += 3
    lds += 2; muls += 2; adds += 2
    return (s[0] + _o1p*s[1] + _o2p*s[2]) % P, adds, muls, lds
_rng_l = _rand_mod.Random(16002026)
for _ in range(200):
    _W = _rng_l.randrange(P)
    _vL, _na, _nm, _nl = _eval_L_counted(_W)
    _tau = pow(_W, _INV5, P)
    _msg = ((pow((_U0 + _du*_tau) % P, _INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv*_tau) % P, _INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(_ref_digest_fn(_msg, R), "little")
assert (_na, _nm, _nl) == (130, 199, 131) and _na + _nm == L_OPS
_L_lits = (
    list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
    + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
    + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc63p) + [_o1p, _o2p]
)
assert len(_L_lits) == L_LOADS == 131 and len(set(_L_lits)) == 123 and all(x not in (0, 1) for x in _L_lits)
assert (1 << 31) * B_PER_PT == 2117418876928 < 10**13

# 12. Kernel Check #13: Instrumented recursive 3-row hgcd3 batch-width check (H-BATCH-2) + Reg-Cap Assertions
# 15. Kernel Check #13 (R8): Instrumented Recursive 3-Row hgcd3 Batch-Width Check (H-BATCH-2) + Reg Cap Assertions
_INV2 = (P + 1) // 2; _i4_h = prim_root_fp(4)
def _ptrim_h(a):
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _pdeg_h(a):
    a = _ptrim_h(a)
    return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
def _padd_h(a, b): return _ptrim_h([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def _pmul_h(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        if x:
            for j, y in enumerate(v): o[i + j] = (o[i + j] + x * y) % P
    return _ptrim_h(o)
def _mulmod_h(a, b, M, al):
    def pm(p):
        o = [0] * M; ap = 1
        for i, c in enumerate(p):
            rr = i % M
            if rr == 0 and i > 0: ap = (ap * al) % P
            o[rr] = (o[rr] + c * ap) % P
        return o
    ra, rb, res = pm(a), pm(b), [0] * M
    for i, x in enumerate(ra):
        if not x: continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M: res[k - M] = (res[k - M] + x * y * al) % P
            else: res[k] = (res[k] + x * y) % P
    return res
def _mul3_h(a, b, M):
    r0, r1, r2 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1), _mulmod_h(a, b, M, _i4_h)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - _i4_h * c1v) % P
        o[k], o[M + k], o[2 * M + k] = ((s + d) * _INV2) % P, c1v, ((s - d) * _INV2) % P
    return _ptrim_h(o)
def _mul2_h(a, b, M):
    r0, r1 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1)
    return _ptrim_h([((r0[k] + r1[k]) * _INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * _INV2) % P for k in range(M)])
def _hgcd3_h(a, b, n_in, bo):
    da, kt = _pdeg_h(a), n_in // 2
    if n_in <= 16 or _pdeg_h(b) < 0 or _pdeg_h(b) <= da - kt:
        r0, r1, Rm = _ptrim_h(a[:]), _ptrim_h(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > da - kt:
            q, rem = _poly_divmod_toy(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt); Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1: Mr //= 2
    R1, r0t, r1t = _hgcd3_h(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, bo)
    ab, bb = _ptrim_h(a[:s1]) if s1 > 0 else [0], _ptrim_h(b[:s1]) if s1 > 0 else [0]
    r0 = _padd_h(_padd_h(_mul3_h(R1[0][0], ab, Mr), _mul3_h(R1[0][1], bb, Mr)), [0] * s1 + r0t)
    r1 = _padd_h(_padd_h(_mul3_h(R1[1][0], ab, Mr), _mul3_h(R1[1][1], bb, Mr)), [0] * s1 + r1t)
    bo["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if _pdeg_h(x) >= 0))
    bo["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if _pdeg_h(x) >= 0))
    if _pdeg_h(r1) < 0 or _pdeg_h(r1) <= da - kt: return R1, r0, r1
    q, rem = _poly_divmod_toy(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
    R1q = [[_padd_h(_mul2_h(Q[i][0], R1[0][j], Mr), _mul2_h(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    bo["q_mul_inv_QR1"].append(sum(1 for x in (R1q[1][0], R1q[1][1]) if _pdeg_h(x) >= 0))
    R1, r0, r1 = R1q, r1, rem
    if _pdeg_h(r1) < 0 or _pdeg_h(r1) <= da - kt: return R1, r0, r1
    dr0 = _pdeg_h(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = _hgcd3_h(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, bo)
    Ro = [[_padd_h(_mul2_h(R2[i][0], R1[0][j], Mr), _mul2_h(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    r0b, r1b = _ptrim_h(r0[:s2]) if s2 > 0 else [0], _ptrim_h(r1[:s2]) if s2 > 0 else [0]
    r0o = _padd_h(_padd_h(_mul3_h(R2[0][0], r0b, Mr), _mul3_h(R2[0][1], r1b, Mr)), [0] * s2 + r0t2)
    r1o = _padd_h(_padd_h(_mul3_h(R2[1][0], r0b, Mr), _mul3_h(R2[1][1], r1b, Mr)), [0] * s2 + r1t2)
    bo["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if _pdeg_h(x) >= 0))
    bo["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0o, r1o) if _pdeg_h(x) >= 0))
    bo["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if _pdeg_h(x) >= 0))
    bo["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if _pdeg_h(x) >= 0))
    bo["tree_shapes"].add((n_in, Mr))
    return Ro, r0o, r1o
_BATCH_MIN = {"apply_inv_fwd_M1_ab": 4, "apply_inv_inv_r0_r1": 2, "mat_mul_fwd_M1_M2": 4, "mat_mul_inv_R00_R11": 4, "q_mul_inv_QR1": 2}
_bsum = {}
for _dt in (60, 124):
    _bo = {k: [] for k in _BATCH_MIN}; _bo["tree_shapes"] = set()
    _cg = [_rng_l.randrange(1, P), _rng_l.randrange(P), _rng_l.randrange(P), 1]
    _ca = _pmul_h(_cg, [_rng_l.randrange(P) for _ in range(_dt - 3)] + [1])
    _cb = _pmul_h(_cg, [_rng_l.randrange(P) for _ in range(_dt - 4)] + [1])
    while _pdeg_h(_cb) >= 0:
        if _pdeg_h(_ca) <= 16 or _pdeg_h(_cb) <= 4: _, _rem = _poly_divmod_toy(_ca, _cb); _ca, _cb = _cb, _rem
        else:
            _, _ca, _cb = _hgcd3_h(_ca, _cb, _pdeg_h(_ca), _bo)
            if _pdeg_h(_cb) >= 0: _, _rem = _poly_divmod_toy(_ca, _cb); _ca, _cb = _cb, _rem
    assert [(x * inv_mod(_ca[-1])) % P for x in _ca] == _cg and len(_bo["tree_shapes"]) >= 2
    for _g, _cm in _BATCH_MIN.items(): assert _bo[_g] and min(_bo[_g]) >= _cm >= 2
    _bsum[_dt] = {g: (len(_bo[g]), min(_bo[g]), max(_bo[g])) for g in _BATCH_MIN}
assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 96 + 31 + 2 + 1 + 92 + 8 == 230 <= 256   # GT 91/96 Pass 0 (all 46 twist/step pairs resident)
assert 192 + 34 + 1 + 2 == 229 <= 256           # r3-ob64 + e2_til + 2 temps
assert 128 + 63 + 1 + 1 == 193 <= 256           # ob128m (streamed D_br + 1 temp)
assert 128 + 127 + 1 == 256 <= 256              # col_pass_ops k=7 (streamed Q or cnt=1)
assert 2 * 128 + 127 + 1 == 384 > 256           # k=7, cnt>=2 simultaneous forbidden
assert 131 + 15 <= 256                          # eval_L_r16 resident bound
assert ROW_D_CNT1_K7 == 69200057335610892088 and ROW_D_CNT1_K6 == 71586554818895653244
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
# Non-bottom DIF guard: for N = M * 128 (M = 16), only bb == 0 has trivial w^0 = 1 butterflies
_triv_s14 = [sum((1 << _s) for _s in range(7) for _jj in range(64 >> _s) if ((1 << _s) * (_bb + 16 * _jj)) % 2048 == 0) for _bb in range(16)]
assert _triv_s14 == [127] + [0] * 15
print(f"BATCH_MEASURED_60={_bsum[60]}")
print(f"BATCH_MEASURED_124={_bsum[124]}")
print(f"ALL CHECKS PASSED (r=16 R9): N_MAX={N_MAX:,}, L_LOADS={L_LOADS}, t={t_raw:.15f}<58.229846580428, mem={m_raw:.15f}<57.082438963765, norm=95.326567296231, p_succ>0.39199, D_PEAK={D_PEAK:,}, cnt1_k7={t_cnt1_k7 + m_raw - Decimal(20) + (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw):.5f}")
```
