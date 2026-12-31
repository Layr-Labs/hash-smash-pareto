# Ordinary Collision Bound for Orchard Poseidon `r = 19` (`poseidon-orchard-r19-prefix-v1`) -- Revision R16

**Target:** `poseidon-orchard-r19-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 19` partial rounds `4..22`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(19) = 216 + 21 * 19 = 615`), projected by `hashsmash-orchard-tm-v1`.
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 65.67514` (`N_MAX = 36,229,271,049,325,456,388,606` primitive operations; raw `log2(N_MAX / 615) = 65.6751312656`, strictly below the exact 5-decimal outward ceiling)
- `memory_log2_bytes = 63.63317` (`FOOTPRINT = 14,305,133,361,018,961,920` bytes; raw `log2(FOOTPRINT) = 63.6331667503`, strictly below the exact 5-decimal outward ceiling)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `<= 1,000,000` ops, metered in Appendix A `OpMeter`, explicitly summed inside `N_MAX`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `65.67514 + max(0, 63.63317 - 20) = 109.30831` (**`-0.016060223039` bits** vs live `#1` `a028f576` (`109.324370223039`); raw `time_log2` and `memory_log2_bytes` are submitted separately in `claim.json`).

### R16 Change Log (vs R15 and live `#1` `a028f576`)

R16 preserves R15's three-full-buffer Stage C pool, `63.63317` memory bound, exact line program, and success accounting while making the center convolution and odd-axis bounds concrete and tighter. The `89/96` outer transform now uses a register-resident `ob64m` center (`k_ctr = 6`, splits `(6,6)` at `a2=23` and `(6,7)` at `a2=24`) instead of streamed-`D_br` `ob128m`: all 64 state words, 64 diagonal words, 31 shared twiddles, and one temporary fit in exactly 160 field registers. Three `_OpC`-metered random Pallas trials, exact cached-twiddle identities, and a 128-point `k=1 + ob64m + k=1` parity check establish `1,218` billed operations per slice and zero hidden `D_br` reloads. The conservative `662`-operation block allowance is retained. `ODD_C` tightens from `(5.7,27,32)` to `(5.7,26,31.8)` against the unchanged live Rader-43/257/11051 meters. The already-metered `(159,160,183)` pure-2D linear ceilings are unchanged; no unrelated 4R or TOP linear ceilings are introduced into this 3rowALL schedule. The live arena now records and audits every `(name,start,end)` interval, including two actual outer half-tile epochs. Exact total work falls to `36,229,271,049,325,456,388,606` operations, giving outward `65.67514` time and `109.30831` normalized cost. The former batch-width heuristic is replaced by the explicit fixed-arity pair schedule in Section 9.2; only `H-ONE` and `H-NORMAL` are declared heuristics.

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 19)`:

1. **Field:** Prime field `F_p` with Pallas modulus
   `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (approx `2^254`).
2. **Domain & Output:** Canonical 64-byte input encoding two field elements `(nk, rho) in [0, p)^2` in 32-byte little-endian format (noncanonical encodings `>= p` are rejected). Initial state is `[nk, rho, 2^65]`. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..22` (S-box `x^5` on lane 0 only), and full rounds `60..63`, with pinned round constants and dense `3 x 3` MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of the final coordinate 0. An ordinary collision requires two distinct canonical pairs `(nk_1, rho_1) != (nk_2, rho_2)` with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted in Appendix A):**
   - `gcd(5, p - 1) = 1`, so `x -> x^5` is a bijection on `F_p` with inverse `x -> x^{d_5}` where `d_5 = 5^-1 mod (p - 1)`.
   - Exact 2-adicity of `p - 1`: `2^32 || (p - 1)` (`(p - 1) mod 2^32 == 0` and `(p - 1) mod 2^33 == 2^32 != 0`). No real `F_p` transform ever uses `2^33`.
   - Smooth real divisors of `p - 1`: `3 * 2^32 | (p - 1)`. Note `(p - 1) mod 7 == 4 != 0` and `(p + 1) mod 7 == 6 != 0`, so `Rader-43` uses exact `7 x 7` schoolbook cyclic convolutions inside Good-Thomas `3 x 7 = 21` (Section 6, Appendix A Check #4b) rather than assuming `7 | (p - 1)`.
   - Smooth divisors of `p + 1`: `2 * 43 * 257 | (p + 1)`.
   - Smooth divisors of `p^2 - 1`: `2^33 * 3 * 43 * 257 | (p^2 - 1)`, enabling exact `1.0x`-storage Real-to-Hermitian 1D transforms over `F_{p^2} = F_p[u]/(u^2 - 5)` (since `5^{(p-1)/2} == -1 mod p`) up to length `2^33 * 3 * 43 * 257` (approx `2^48.02`).
   - Pure `F_p` 2D Stage D transforms (`j = 49..54`): `M_j = n2 * B` with `n2 = 2^30` and `B = 2^(j - 32)` (`2^17..2^22`), satisfying `4 * n2 = 2^32 | (p - 1)` and `2 * B <= 2^22 | (p - 1)` identically in `F_p` (no extension field needed for `X^M - {1, -1, i}`).
   - Normalization denominator: `C(19) = 216 + 21 * 19 = 615` primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, and `C_0 = (2^65 + c_{0,2})^5` in `F_p`. Because `x -> x^5` is bijective on `F_p`, `(U, V) <-> (nk, rho)` is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms `L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}` (`j in {0, 1, 2}`). The `2 x 2` determinant `M_{1,0} M_{2,1} - M_{2,0} M_{1,1} != 0 (mod p)` defines a unique base point `(U_0, V_0)` with `L_1(U_0, V_0) = L_2(U_0, V_0) = 0`. Setting `(d_u, d_v) = (M_{0,1}, -M_{0,0})` yields `L_0 = kappa_0` (constant in `tau`), `L_1 = delta_1 tau`, and `L_2 = delta_2 tau` with `delta_1, delta_2 != 0 (mod p)`.

Applying the round-1 S-boxes yields `(kappa_0^5, delta_1^5 tau^5, delta_2^5 tau^5)`. Setting `W = tau^5` (bijective in `tau`), the state after round-1 MDS is strictly affine in `W`: `S^(1)(W) = a + W * b`. The map `mu: F_p -> [0, p)^2` via `tau = W^{d_5}`, `U = U_0 + d_u tau`, `V = V_0 + d_v tau`, `nk = U^{d_5} - c_{0,0}`, `rho = V^{d_5} - c_{0,1}` is injective: distinct `W_1 != W_2` yield distinct canonical 64-byte messages `mu(W_1) != mu(W_2)`.

The remaining permutation has `2` full rounds (`2, 3`), `r = 19` partial rounds (`4..22`), and `4` full rounds (`60..63`), totaling `25` S-box layers. Thus the digest along the line is a univariate polynomial `F(W)` of degree at most `D = 5^25 = 298,023,223,876,953,125`. Direct highest-power propagation from the `verifier/poseidon.py` constants (Appendix A Check #8 and `experiments/exp_r19_probe.py`) proves the leading coefficient is nonzero:
`f_D_r19 = 0x372bbd630869483fcfd7626b66e661fb5fbb64cebe675474f430286799f8a5cc != 0 (mod p)`.

### 2.2 Odd-Part Differencing

For a uniformly random centre `c in F_p` drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of `F(c + s)`:
`F(c + s) - F(c - s) = 2 s * g_c(s^2)`, `deg(g_c) = m = (D - 1) / 2 = 149,011,611,938,476,562`.
In `t = s^2`, the leading coefficient of `g_c(t)` at `t^m` is `f_D_r19 != 0` (independent of `c`), while `g_c(0)` viewed as a polynomial in `c` has leading term `D * f_D_r19 * c^{2m}`. Let `g_tilde_c(t) = f_D_r19^-1 * g_c(t)` be monic. Any nonzero quadratic-residue root `S = s^2 in F_p*` gives `W_1 = c + s != c - s = W_2` with `F(W_1) = F(W_2)`, an exact ordinary collision `(mu(W_1), mu(W_2))` on `poseidon-orchard-r19-prefix-v1`.

Since `p - 1 = 2^32 * Q_odd` with `Q_odd = (p - 1) / 2^32` odd (223 bits, popcount 46, 128 consecutive zero bits immediately following bit 222, asserted in Appendix A), `(p - 1) / 2 = 2^31 * Q_odd`. Thirty-one Graeffe squaring steps `g^(k+1)(t^2) = (-1)^m g^(k)(t) g^(k)(-t)` produce monic degree-`m` `g^(31)(Y)`, and `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` is square-free and splits completely over `F_p*` with `1 <= deg(G) <= k(c)` whenever `g_tilde_c` has `k(c) >= 1` nonzero QR roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on a 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes inside `CODE_REGS`):
- **Unit charges (weight 1 each, divided once by `C(19) = 615`):** canonical `F_p` add, sub, mul; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw. No unit-cost inversion or exponentiation: `x^5` costs `3` MULs, batch inversion uses Montgomery's trick, and offline tiny-scalar derivation (`<= 1,000,000` ops, `preprocessing_log2 = 20`) is explicitly summed inside `N_MAX`.
- **Uniform register-resident radix-2 pass costs (`k = 1..7`):**
  - `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`.
  - `OB_CONST[k] = 2 * (2^k - 1) + 15` (`17, 21, 29, 45, 77, 141, 269` for `k = 1..7`), dominating `>= (2^k - 1) + 4*k` for all `k = 1..7` (`155 <= 269` at `k = 7`) and `>= 2*k + (2^k - 1) + 15` for all `k = 3..7` (`k = 1, 2` sit 1 op below `18, 22`).
  - **Per-slice pointer advance (derived and simulated in Appendix A Check #2b):** `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt` (`16,901` at `12,288`, `1,413` at `1,024`, `361` at `257`, `13` at `2`, `9` at `1`), counting `1` loop init, `3` ops per 8-way unrolled group, `2` remainder-loop header ops, `3` ops per tail slice, `2` exit ops, and `1` explicit base-pointer advance per slice.
  - **Per-slice `k = 7` extra overhead (derived and simulated in Appendix A Check #2b):** `K7_SLICE_EXTRA = 4` charged literally per slice (`4 * cnt`) whenever `k == 7` (1 block-stride advance, 1 store-base advance, 1 slice-counter decrement, 1 loop branch; simulated `== 4` per slice).
  - Per-block call cost:
    `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + (4 * cnt if k == 7 else 0)) + 2`.
  - **Forbidden configuration:** Simultaneous `k = 7, cnt >= 2` resident in registers (`2 * 128 + 127 + 1 = 384 > 256` field regs) is strictly forbidden and asserted against in Appendix A Check #2b and `_c_row_pure`.
- **Scaling-constant & leaf-constant audit (`ODD_C = {3: 5.7, 43: 26.0, 257: 31.8}`):** `r = 19` uses `GT 89/96` (`ob64m`) rather than TFT (`0` `TOP7_prime` calls). Every kernel constant actually used is metered with `_OpC` in Appendix A: `r3-ob64` (`2,467` ops), `ob128` (`1,600` ops, `155 <= OB_CONST[7] = 269`), `ob64m` (all diagonal words resident, zero per-slice `D_br` RAM loads, `1,218` ops), `DFT_3` (`16` ops/3-vec resident `= 5.333 <= 5.70` ops/w; `18` ops non-resident), `Rader-257` 1-pass (`6,978 / 6,982 <= 8,172.6`), strict 2-pass `<= 195`-reg (`7,297 / 7,301 <= 8,172.6 = 257 * 31.8`), full 514-word glue `F_{p^2}` `Rader-257` (`16,327 / 16,202 <= 16,345.2 = 514 * 31.8`), `Rader-43` with `+64` loop ctrl (`1,069 / 1,096 <= 1,118 = 43 * 26.0`; `+22` extra negs `1,091 / 1,118 <= 1,118`), `O_2` `combine`/`uncombine` (`3,464 / 3,467 <= 3,598 = 7 * 514`), `GT` sparse `r3` (all 6 nonzero patterns metered), 1D 3-row CRT (`t1 = 127.0M <= 144M`, `t2 = 126.7M <= 144M`, `outer = 151.0M <= 162M`), and pure `F_p` `2D_fp` 3-row linear budgets (`t1 <= 158.03M <= 159M`, `t2 <= 160.00M <= 160M`, `outer <= 182.03M <= 183M` even double-counting the `y_r` fold already billed in `ii` and charging `4` ops per overlap-add entry).

### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int; Zero Simultaneous `k = 7, cnt >= 2`)

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| `col_pass_ops` (`k = 7`, `cnt = 1` resident) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `col_pass_ops` (`k = 7`, streamed `Q in {257, 43*257}`, `VCNT = 256`, or `2D_fp` `1024`-tile) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob64m` (resident `D_br`, shared GS-DIF tw) | `64 + 64` | `31` | `1` | **`160`** | `<= 24` |
| `GT 89/96` Pass 0 (`k_io = 5`, `96` data, `45` twist/step pairs, `max_u = 45`) | `96` | `31 + 2` | `1 + 90 + 8` | **`228`** | `<= 24` |
| `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` consts) | `43` | `42` | `10` | **`95`** | `<= 24` |
| `Rader-257` (2-pass even/odd `M = 128`, `W_128` resident) | `128` | `63` | `4` | **`195`** | `<= 24` |
| `DFT_3` (`1/2, S3` resident) | `3` | `2` | `3` | **`8`** | `<= 8` |
| `eval_L_r19` (`146` literal loads/call billed) | `15` | `0` (or `146` res.) | `0` | **`15` (`161`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

(Explicitly forbidden: simultaneous `k = 7, cnt >= 2` would require `2 * 128 + 127 + 1 = 384 > 256` field registers.)

---

## 4. Stage B: `365`-Op (Exact) + `146`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (Exact `145 ADD + 220 MUL = 365` Arithmetic, + `146` Literal Loads)

Using the sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021) and diagonal lane-scale propagation, we reduce the 25-S-box-layer bypass line to **exact `145 ADD + 220 MUL = 365` canonical `F_p` arithmetic ops plus `F-COST-LOADS(19) = 5 * 19 + 51 = 146` nontrivial constant-literal loads** (`138` distinct, zero `0`/`1` literals; `OUTSCALE = 0x181180931ca189eb14c6142a02dd0d5246c4d0da38286c1eeaf085358d4767fe` folded into Stage B/F scaling). We bill the exact `L_OPS = 365` arithmetic ops and all `146` literal loads per call (`F-COST-LOADS`, verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 19)` in Appendix A Check #12). Round constants (deployed rounds `0..22` and `60..63`) and the MDS matrix are pinned against `pareto/orchard-pallas-constants.json` (file SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`), embedded literally in both Appendix A and `experiments/exp_r19_probe.py` (canonical `{"mds", "p", "rc_r19"}` slice SHA-256 `7ae17b592f212a3fc7bc440d53744334374d830daacd73903df6175eb48fb1fb`, asserted in the probe).

### 4.2 Stage B Evaluation Domain & Exact Cost

Let `H` have order `h = 3 * 2^32 = 12,884,901,888` and `H' = H^2` have order `h' = 3 * 2^31 = 6,442,450,944`. Set:
`K = ceil((m + 1) / h) = 11,564,824`, `n1 = K * h = (2K) * h' = 149,011,622,591,987,712` (`pad = 1.0000000715`).
Evaluating `g_tilde_c(s^2) = (OUTSCALE / (2 * f_D_r19)) * s^-1 * (L(c + s) - L(c - s))` on `O1'` bills `B_PER_PT = 2 * (365 + 146 + 29) + 8 = 1,088` ops/point, followed by one Graeffe-domain extension `EXT_GR` and a `2 * n1` margin:
`ROW_B = 1,088 * n1 + EXT_GR + 2 * n1 = 207,531,386,789,004,083,526` ops.

---

## 5. Stage C: Zero-Scaling Montgomery Exponentiation with `GT 89/96` Outer `V^H D V` FFT

Stage C computes `R(Y) = Y^{Q_odd} mod g^(31)(Y)` in three phases:
1. **31 Value-Domain Graeffe Steps:** On `2K` cosets of `H'`, each step computes `g^(k+1)(x^2) = (-1)^m g^(k)(x) g^(k)(-x)` with folded scaling (`7 * n1` ops), one `EXT_GR` extension, and `10^15` ops/step slack, followed by full interpolation of `g^(31)` to `O1` (`INNER_F_TOT + GEO_EXT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^55`):** Before allocating `R_O1`/`R_O2`, we compute `h_k = rev(g^(31))^-1 mod t^{2^k}` for `k = 10..55` (`cnt = 1` strictly sequential for 1D `k <= 42`, zero-truncation 2D for `k >= 43`, recomputed under `OB_CONST`, `loop_ctrl(+cnt)`, `K7_SLICE_EXTRA = 4 * cnt`, and `ODD_C = {3: 5.7, 43: 26.0, 257: 31.8}`), then `q_0` (`3 * 28,682 = 86,046` ops) and `M_1^* = M_1 - q_0 g^(31)` (`2^46 + 1` overlap-add chunks of length `2^9 = 512`, each billed `2 * 28,682 + 16 * 512` ops with length-`2^10` transforms at `c = 28,682` ops), then `q = floor(Y^{2^55} M_1^* / g^(31))` (`2 * fq + iq`), evaluate `q(O1)` and `q_0(O1)` (one full `EXT_SQ`), apply `R_0(y) = -(y^{2^55} q_0(y) + q(y)) g^(31)(y)` on `O1` (Appendix A Check #7) alongside batch inversion (`9 * n1` folded setup), and extend `R_0: O1 -> O2` (`EXT_SQ`). Peak pool during C2N is `3 * B_N1 = 14,305,115,768,830,820,352` B `= POOL_CAP`; the former full `G_O2` allocation is not retained into the loop (`4 * 32 * 2^55 = 4.61 EB <= 2 * B_N1 = 9.54 EB`, asserted in Appendix A).
3. **167 Value-Domain Montgomery Squaring Steps + Exit (Zero-Scaling Lagrange Folding):** Storing `A1_til`, `k1_til` on `O1` and `A2_til`, `G2_til`, `e2_til[t]` on `O2` cancels all Lagrange and `1/h` factors from both Toeplitz passes. Only `G_O1`, `R_O1`, and `R_O2` occupy full pool buffers. `G_O2` is regenerated from read-only `G_O1` once per bit by the already verified `EXT_SQ` Good-Thomas computation, emitting output tiles into the disjoint `tile_c` region of `SLAB_D`; each emitted tile is exactly the corresponding projection of the verified full output, and both old `R` buffers remain unaliased. We conservatively bill the complete `EXT_SQ` for every bit even though output writes are tiled: `122` bit-0 steps at `3 * EXT_SQ + 13 * n1` and `45` bit-1 steps at `3 * EXT_SQ + 15 * n1`, with `+3 * n1` in `C_STEP1` and `+1 * n1` in `C_EXIT` (`11 * n1`). Stage C pool peak is `3 * B_N1 = POOL_CAP` exactly; `e2_til` and the regenerated `G_O2` tile remain inside `SLAB_D`.

### 5.1 Good-Thomas `3 x 2^23` / `3 x 2^24` `89/96` Outer `V^H D V` FFT

All inner transforms keep standard `X^h - 1` `r3-ob64` (`2,467` ops per `192`-pt block, `229 <= 256` field regs incl. `e2_til`) with `1024`-coset batched middle passes (`a = 32`: `(7, 7, 6, 6)`, `a = 31`: `(7, 6, 6, 6)`) charging full `OB_CONST`, `loop_ctrl(+cnt)`, and `K7_SLICE_EXTRA = 4 * cnt`:
- `INNER_F_TOT = 8,939,620,412,905,505,776` ops.
- `INNER_H_TOT = 8,713,077,773,035,407,328` ops.

For the outer length-`K` / length-`2K` Toeplitz convolutions (`2K - 1 = 23,129,647`, `4K - 1 = 46,259,295`), R16 uses **Good-Thomas `3 x 2^23 = 25,165,824` (`geo_ext`, `unit = 262,144`) and `3 x 2^24 = 50,331,648` (`x_conv`, `unit = 524,288`) keeping `89/96` cosets (`k_io = 5`, `M_act = 23,330,816` and `46,661,632`, `100.87%` fill of `2K - 1`, strictly divisible by both `128` and `64`, `VCNT = 256`)**:
- **Zero twiddle spilling in Pass 0 (`228 <= 256` field regs):** On the exact non-wrapping domain `2K - 1 < Lx` (production sits at `K_in / 2^a2 = 1.3786`, `n_two = 3,176,216`, `n_one = 8,388,608` at `geo_ext` and `n_two = 6,352,432`, `n_one = 16,777,216` at `x_conv`) and `unit | 2^a2`, `(3 * i) mod unit` is a bijection on `Z/unitZ`, and `[K_in - 1, 2*K_in - 1)` does not wrap past `Lx = 3 * 2^a2`, so every unit receives either `floor(K_in / unit)` or `ceil(K_in / unit)` active inputs: `max_u = 45` at both `geo_ext` and `x_conv` (proved analytically with `n_two < n_one` asserted and cross-checked on exhaustive toy sizes plus `4,096` production-unit samples in Appendix A Check #5). Holding all `45` running `(w_i(p), step_i)` pairs in registers uses `96 data + 31 io tw + 2 (w3, w3^2) + 1 scratch + 90 twist/step + 8 temps = 228 <= 256` field regs (`28` spare regs). `io_setup` explicitly charges `+4 * max_u = 180` ops/unit to load and save back all `45` pairs.
- **Honest `_OpC`-metered sparse `r3` (zero undercharge):** Exact `F_p` metering across all 6 nonzero `(b0, b1, b2)` patterns gives Fwd `(0, 2, 2, 5, 5, 6)` ops (`(0, 1, 1)` takes `6` ops, NOT `5`) and Trans `(2, 4, 4, 6, 6, 6)` ops. We charge `r3_f = 6 * n_two + 2 * n_one` and `r3_t = 6 * n_two + 4 * n_one` (`n_two = 3,176,216`, `n_one = 8,388,608` at `Lx = 25,165,824`; `n_two = 6,352,432`, `n_one = 16,777,216` at `Lx = 50,331,648`).
- **Full `k_io = 5` io-layer, middle passes, and 160-register `ob64m`:** Zero L0 pruning (`(3 * k_io * Lx) // 2`). The center radix is `k_ctr = 6`: `splits = (6,6)` (`k_io + 6 + 6 + 6 = 23`) for `geo_ext` and `splits = (6,7)` (`k_io + 6 + 7 + 6 = 24`) for `x_conv`. Each metered center slice charges `64` input loads + `513` forward DIF + `64` diagonal products + `513` inverse DIT + `64` stores = **`1,218`** ops. All `64+64` state/diagonal words, `31` shared twiddles, and one temporary remain resident (`160 <= 256`). Inverse twiddles use the exact Pallas identity `w_64^{-j} = -w_64^{32-j}`. The ledger retains the conservative `662`-operation per-block setup/control allowance and charges `loop_ctrl(256) = 357` with no `D_br` reloads.
- **Exact `7 x 7` decoupled Vandermonde `D_br` (Section 7.2):** Dropping the `7` cosets decouples into `unit` independent `7 x 7` linear systems (`49` ops per RHS solve), inverted online once inside `ROW_SETUP_ONLINE = 10^13`; the identical decoupled dropped-coset Vandermonde mechanism is verified bit-exact end-to-end over real Pallas `F_p` at the toy `7/12` scale (`5 x 5` `V_inv`, `Lx = 3 * 2^10 = 3,072` with `unit = 256`, `K = 800`, `M_act = 1,792` and `Lx = 3 * 2^12 = 12,288` with `unit = 1,024`, `K = 3,000`, `M_act = 7,168`, exact center divisibility `% 64 == 0`, `5 * 1,024 = 5,120` dropped bins `== 0`) in Appendix A Check #5, with the production `89/96` sparsity distribution audited analytically plus `4,096` sampled units per boundary.

Exact Stage C totals:
- `GEO_EXT = 26,768,882,268,438,247,622` (`M_ACT_G = 23,330,816`, `fp0 = 297,777,344`, `tp0 = 302,788,568`)
- `X_CONV = 27,682,562,617,666,662,790` (`M_ACT_X = 46,661,632`, `fp0 = 595,554,688`, `tp0 = 605,577,136`)
- `EXT_SQ = 44,648,123,094,249,259,174`, `EXT_GR = 45,108,718,163,737,477,446`
- `C_GRAEFFE = 1,466,445,287,859,666,887,728`
- `C_STEP1 = 254,212,623,927,915,694,896`
- `C_LOOP = 22,705,624,948,899,363,063,006` (includes the explicitly billed `3 * 167 = 501` `EXT_SQ` `G_O2`-regeneration budget)
- `C_EXIT = 117,704,256,305,448,630,802`
- **Total `ROW_C` = `24,543,987,116,992,394,276,432`** ops.

---

## 6. Stage D: `3rowALL` (`j = 8..48` 1D `F_{p^2}` + `j = 49..54` Pure `F_p` 2D, `jm = 54`, Drop at 53/54)

Stage D extends the verified **3-row `(X^M - 1, X^M + 1, X^M - i)`** recursion across **every level `j = 8..54`**, with **full/outer caches dropped at `j = 53` and `j = 54`** (`DR_FULL = DR_OUT = (53, 53)`, all `j <= 52` unchanged) and **`ODD_C = {3: 5.7, 43: 26.0, 257: 31.8}`**:

1. **Levels `j = 8..32` (1D real `F_p`):** `M_j = 2^(j-2)` (`cnt = 2`, **`k <= 6` strictly**; zero `k = 7` on real `cnt = 2`).
2. **Level `j = 33` (1D real `F_p`):** `M_33 = 2^31` (`cnt = 2`, `k <= 6`, conservative `ex33 = 4` dominating the true `W_{2^33}` Row-2 even/odd split).
3. **Levels `j = 34..41` (1D Hermitian `F_{p^2}`):** `M_j = 257 * 2^(j-10)`, `eff_cnt = min(1024, cnt * 257)`, streamed `k <= 7`. At `j = 41`, the even/odd split costs `c2 = 52,955,836,640,592 > c1 = 49,379,495,959,822`, as asserted in Appendix A.
4. **Levels `j = 42..48` (1D Hermitian `F_{p^2}`):** `M_j = 3 * 43 * 257 * 2^(j-17)`, `eff_cnt = 1,024`, streamed `k <= 7`. At `j = 48`, the even/odd split costs `c2 = 9,086,616,846,122,226 > c1 = 8,625,290,226,196,089`. `C41` and `C48` are checked bit-exact in Appendix A.
5. **Levels `j = 49..54` (Pure `F_p` 2D `X^M - gamma`, `gamma in {1, -1, i}`):**
   - Exact factorization: `n2 = 2^30 = 1,073,741,824` and `B = 2^(j - 32)` (`B = 2^17` at `j = 49` through `B = 2^22 = 4,194,304` at `j = 54`, `M_54 = 4,503,599,627,370,496`).
   - Exact `F_p` divisibility: `4 * n2 = 2^32 | (p - 1)` gives `g_0 in {1, w_{2 n2}, w_{4 n2}}` strictly inside `F_p` satisfying `g_0^{n2} = gamma`; `2 * B <= 2^22 | (p - 1)`.
   - Forward: `B` twisted length-`n2` outer DFTs (`+M` twist for `gamma != 1`), then `n2` zero-padded length-`2B` cyclic FFTs (`zu = True`, streamed in `1024`-row `r`-tiles inside `SLAB_D`, `tile_2d = 8 * 1024 * (2 * B_54) * 32 = 2,199,023,255,552` B). Inverse: `n2` length-`2B` IFFTs + fold `c[t] + y_r * c[t + B]` (`+2 * M` billed inside `ii` PLUS full `5 * M` per poly billed again inside `T1_LIN_2D / T2_LIN_2D / OUT_LIN_2D`!), then `B` inverse twisted length-`n2` DFTs (`+M` untwist for `gamma != 1`).
   - Verified bit-exact over real Pallas `F_p` for `(n2, B) in {(8, 4), (4, 8), (6, 6)}` and all `gamma in {1, -1, i}` in Appendix A Check #4e.
   - **Honest `ok` flag:** At `j = 49` (`pm == "1D"`) and at every `j = 50..54` (`B` doubles while `n2 = 2^30` stays fixed), `ok = False` identically -- every `2D_fp` level pays full `m1_r1 = 4 * (f0 + f1 + f2)` and `m2_r2 = 4 * (f0 + f1)`.
   - **Honest full `2D_fp` linear budgets (metered with `_OpC` in Appendix A Check #4e):** Including `fold3`, `2 x 2` mat-vec / mat-mul at all **`2 * M`** inner-FFT slots, un-deducted `5 * M` per-poly `y_r` fold (`30 * M` in `t1`, `40 * M` in `t2`), `3-row / 2-row` CRT, and `24 * M` outer overlap-add (`2 ld + 1 add + 1 st` per entry): `t1 = 158.03 * M <= T1_LIN_2D = 159 * M`, `t2 = 160.00 * M <= T2_LIN_2D = 160 * M`, and `outer = 182.03 * M <= OUT_LIN_2D = 183 * M`. These are upward integer ceilings of the complete `_OpC`-metered work; no fold or overlap-add charge is deducted..
   - **Outer 2D-NTT `M`-caching with all twelve entries retained (`24 * BM_54`):** Transforms all twelve matrix-entry/side slots once into `out_M_ntt`; zero per-chunk transform recomputation. `out_M_coeff (4*BM_54)` is freed before output allocation. With `out_in (4*BM_54)` live, the accumulator (`6*BM_54`) and row workspace (`4*BM_54`) are each split into two independent halves, so only `3*BM_54 + 2*BM_54` of output workspace is live. The complete transformed matrix and input stay live and unaliased; each disjoint residue/output row half uses its charged inverse-transform group. Neither an inverse NTT nor any output coefficient is skipped or repeated. At most 16 kernel calls/tile * 16 pointer or branch operations/call = 512 controls/window are covered by the charged `OUT_TILE_CTRL = 1,024`; the arena proof gives peak `2*B_N1 + 33*BM_54 = 14,292,545,052,390,457,344 < POOL_CAP`.
   - **Why `cnt_base = 1` preserves `100%` of the `2D_fp` transform cost:** At `j >= 49`, both `min(B, 1024) = 1024` and `min(n2, 1024) = 1024` are intrinsic batch dimensions independent of `cnt_base`, so disabling the deterministic pair queue (`cnt = 1`) leaves every `j >= 49` transform cost completely unchanged!

6. **Verified Mixed-Radix Real-to-Hermitian Boundary, `Rader-257`, & `Rader-43` Kernels (`ODD_C = {3: 5.7, 43: 26.0, 257: 31.8}`, Appendix A Checks #4, #4b):**
   - **Explicit single real-to-Hermitian boundary (eliminating mixed-radix ambiguity):** Because `2^a, 3 | (p - 1)` while `43, 257 | (p + 1)`, primitive roots `w_{2^a}, w_3` lie in `F_p` (fixed by Frobenius `x -> x^p`), so `X[k_r, -k_43, -k_257] = conj(X[k_r, k_43, k_257])` independently on every `(k_2, k_3)` slice:
     - For `odd in {(257,), (3, 257)}` (`j = 34..41`): the real `2^a` (and `3`) axis runs first on `F_p` (`1.0x` real); **`Rader-257` is the single real-to-Hermitian boundary** (`1.0x` packed Hermitian output: `1` real DC + `128` complex pairs = `257` `F_p` words; `7,297 / 7,301 <= 8,172.6 = 257 * 31.8` ops).
     - For `odd in {(43, 257), (3, 43, 257)}` (`j = 42..48`): the real `2^a` (and `3`) axis runs first on `F_p`; **`Rader-43` is the single real-to-Hermitian boundary** (`257` real length-`43` fibers -> `1` real DC `k_43 = 0` + `21` complex pairs `{g43^0..g43^20}`, `43 * 257 = 11,051` real `F_p` words, `1.0x` storage, `257 * 1,069 <= 11,051 * 26.0` fwd / `257 * 1,096 <= 11,051 * 26.0` inv; the `21` conjugate indices `-k_43 mod 43` are omitted by Hermitian symmetry). **`Rader-257` then runs on the packed output:** `1` purely real length-`257` fiber at `k_43 = 0` (`7,297` fwd / `7,301` inv) plus `21` full `F_{p^2}` length-`257` fibers (`514` `F_p` words each, two real-to-Hermitian `Rader-257` calls plus metered `_op_c2` / `_op_u2` `u`-combine/uncombine glue, `16,327` fwd / `16,202` inv `<= 16,345.2 = 514 * 31.8` ops). Combined `Rader-257` cost per `43 * 257 = 11,051`-word slice is `7,297 + 21 * 16,327 = 350,164 <= 351,421.8 = 11,051 * 31.8` fwd and `7,301 + 21 * 16,202 = 347,543 <= 351,421.8` inv. Verified end-to-end (exact `11,051`-word roundtrip + spot-checked direct `F_{p^2}` DFT + Frobenius conjugacy `X[-k_43, -k_257] == conj(X[k_43, k_257])`) in Appendix A Check #4b.
     - Note for `j = 48` (`W_{2^33} = C48 * u` even/odd split): `f_even(X^2)` and `f_odd(X^2)` are both purely real length-`M_48 // 2` transforms with real twist `G0_48^2 = 5 * C48^2 in F_p`, so each uses the identical `2^30 * 3 -> Rader-43 (boundary) -> Rader-257 (1 real + 21 F_{p^2})` pipeline before `o2_combine_slice` / `o2_uncombine_slice` (`3,464 / 3,467 <= 3,598 = 7 * 514`).
   - `Rader-257` 1-pass: fwd `6,978` / inv `6,982` `<= 8,172.6 = 257 * 31.8`. Strict 2-pass `<= 195`-reg (incl. `63` `W_128` tw loads): fwd `7,297` (`28.393` ops/w, `+11.27%`) / inv `7,301` (`28.409` ops/w, `+11.22%`). Full `F_{p^2}` composition (incl. 514-word `_op_c2` / `_op_u2` glue traffic): fwd **`16,327 <= 16,345.2 = 514 * 31.8`** (`31.765` ops/w), inv **`16,202 <= 16,345.2`** (`31.521` ops/w). Verified bit-exact at all `257` indices; online table derivation `4,868 + 1,154 = 6,022 << ROW_SETUP_ONLINE`. The inverse post-twists use cached `W256I_P[j] = pow(inv_mod(W256), j, P)` exactly as in Appendix A. There are no runtime per-odd-index field negations in the forward (`vt`) or inverse (`sb`) post-twist loops; the two-pass paths bill the stated `7,297 / 7,301` total operations, and all 257 forward/inverse values are checked.
   - `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` online-derived consts, `95 <= 256` regs, `+64` loop ctrl symmetric with `Rader-257`): fwd **`1,069 <= 1,118 = 43 * 26.0`** (`24.860` ops/w), inv **`1,096 <= 1,118`** (`25.488` ops/w); with `22` extra sign negs the exact bounds are `1,091 / 1,118 <= 1,118`. Verified bit-exact at all `43` indices.
   - `DFT_3`: `16` ops excl. 2 resident consts (`5.333 <= 5.70` ops/w, `18` ops non-resident).
   - R16 retains R15's removal of the discretionary `+ Fraction(2)` ops/word cushion: no actual operation draws on it. The separately metered `Rader-257` 514-word glue, `Rader-43` `+64` loop control, radix passes, and alignment work remain fully billed.

7. **Stage D Outer Loop & Pair-Queue Sensitivity:** Outer loop runs `77` windows `k = 2^(j-1) - 2` down to `rem_deg = 172 <= 256` plus `64 * m`. Levels `j = 53,54` drop full/outer caches (`DR = (53,53,53,53)`), and the two-tile outer schedule bills `1,024 * 77 = 78,848` extra control ops, giving **`ROW_D = 11,477,752,425,544,057,025,144`** ops. Full `cnt = 1` fallbacks use the identical streaming/cache schedule:
   - **Case (i) (`cnt = 1, k <= 7`, resident 256-reg row in Section 3.1):** `ROW_D_CNT1_K7 = 11,755,695,314,394,781,477,284` (raw `109.3193238107`, margined **`109.32103`**).
   - **Case (ii) (`cnt = 1, k <= 6`, `ob64` only):** `ROW_D_CNT1_K6 = 12,077,325,793,442,834,445,756` (raw `109.3319783679`, margined **`109.33368`**). Neither sensitivity-only fallback is used for the submitted bound.

8. **Deterministic checked `ABORT` contract (`F-EVAL-FAILURE-PATH`):** Every Stage D Euclidean step checks `deg(q) <= 1`, every Stage E entry checks `deg(h) <= 64`, and Stage E enforces `T_max = 512`; failure returns `ABORT` strictly within `N_MAX` and `FOOTPRINT` (Appendix A Check #9).
9. **Induction sketch for recursive 3-row `hgcd3` correctness (`F-CC-HGCD-GENERALITY`):**
   - *Base case (`n_in <= 16` or `deg(b) <= deg(a) - kt`, `kt = floor(n_in / 2)`):* Sequential Euclidean steps maintain `(r0, r1)^T = Rm (a, b)^T` with `det(Rm) in {+1, -1}` (hence `gcd(r0, r1) = gcd(a, b)`) and terminate as soon as `deg(r1) <= deg(a) - kt`.
   - *Half-step reduction invariant:* Splitting `(a, b) = x^{s1} (a_top, b_top) + (a_bot, b_bot)` (`s1 = max(0, deg(a) - kt)`), the first recursive call at width `kt` returns unimodular `R1` (`det(R1) in {+1, -1}`, `deg(R1_{u,v}) <= kt/2`); applying `R1` via exact 3-row CRT mod `(X^{Mr} - 1, X^{Mr} + 1, X^{Mr} - i)` is wrap-free whenever `deg(R1_{u,v} * {a_bot, b_bot}) < 3*Mr` (enforced by `Mr > kt/2` and `2*Mr > s1`), preserves `gcd(r0, r1) = gcd(a, b)`, and reduces degree below `deg(a) - kt/2` (followed by one normal Euclidean step `deg(q) = 1` updating `R1 <- Q * R1` via exact 2-row CRT mod `X^{2*Mr} - 1`, else checked `ABORT`).
   - *Combine validity:* The second recursive call on the top slice of `(r0, r1)` at width `2*rd = 2*(kt - (deg(a) - deg(r0)))` yields unimodular `R2` (`deg(R2_{u,v}) <= rd <= kt/2`); multiplying `Ro = R2 * R1` via exact 2-row CRT (`deg(R2 * R1) <= kt < 2*Mr`) and applying `R2` to `(r0_bot, r1_bot)` via exact 3-row CRT yields `(r0_o, r1_o)^T = Ro (a, b)^T` with `det(Ro) = det(R2) det(R1) in {+1, -1}`, `gcd(r0_o, r1_o) = gcd(a, b)`, and `deg(r1_o) <= deg(a) - kt`.

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G (with Explicit Sizing Derivations)

- **Stage E (`ROW_E = 10^14` ops, derived bound `<< 10^14`):** Under `H-ONE`, `G(Y)` is monic, square-free, and splits completely over `F_p*` with `1 <= d <= 64`. Hard cap `T_max = 512` Cantor-Zassenhaus trials; each trial computes `a^{(p-1)/2} mod G` via `<= 254` schoolbook poly-squarings (`<= 254 * 3 * 64^2 ~ 3.12e6` ops) plus `gcd` (`<= 2e4` ops), totaling `<= 1.61e9` ops (or `~1.03e11` ops with a generous `64`-way recursive factor allowance), leaving `~970x` headroom under `ROW_E = 10^14` (`scratch < 32,768 B << CODE_REGS`). Exact integer binomial tail verifies `eps_cz < 2^-242` and `eps_coin_E <= 512 * 2^-64 = 2^-55`.
- **Stage F (`ROW_F = 10^13` ops, derived bound `< 2.39e12`):** Computes `u_32 = (2^32)^-1 mod Q_odd`, `s_0 = y^{u_32} mod p`, scans `s_j = s_0 xi^j` over `j in [0, 2^31)` calling `L` twice (`B_PER_PT = 1,088` ops/lift incl. `146` literal loads, `2^31 * 1,088 = 2,336,462,209,024` ops plus `< 10^4` lift/verification ops, leaving `4.19x` headroom under `ROW_F = 10^13`; Appendix A Check #12).
- **Stage G & Tiny Offline Constants (`F-COST-04`, `preprocessing_log2 = 20`):** Six `5^-1` exponentiations (`6 * 377 = 2,262` ops) + `12` affine ops + two reference `verifier/poseidon.py:digest(..., 19)` checks (`2 * 615 = 1,230` ops) + `1,000,000` ops offline tiny-scalar cap = **`ROW_G = 1,003,504` ops**.

### 7.2 Online Materialization of Twiddle, Rader, and `7 x 7` Vandermonde `D_br` Tables (`ROW_SETUP_ONLINE = 10^13` ops)

All runtime tables are materialized online inside `ROW_SETUP_ONLINE = 10^13` ops (derived bound `< 1.6e11`, `> 60x` headroom):
1. **Twiddle & Rader Tables (`< 6.1e9` ops):** Sequential generation across `H_SUB`, `L_x`, `L_{2x}` (`2 * 60 * Lx_x = 6,039,797,760` ops) and `2D_fp` `g_0^s / w_{n2}^r` (`< 2^31` muls); `Rader-43` (`42` consts) and `Rader-257` (`256` consts, metered `6,022` ops) `< 10^5` ops.
2. **Exact `7`-Coset Decoupled `7 x 7` Vandermonde `D_br` Construction (`GT 89/96`):** For `Lx = 96 * unit` (`unit = 262,144` `geo_ext`, `unit = 524,288` `x_conv`), dropping `7` cosets decouples into `unit` independent `7 x 7` linear systems, inverted online once (`1,568` B inside `CODE_REGS = 2 MiB`). Solving all `unit_g + unit_x = 786,432` RHS vectors (`49 * (unit_g + unit_x) = 38,535,168` ops) plus two unpruned length-`Lx` FFTs (`2 * 60 * Lx_x = 6.04e9` ops) and a `1.5e11` alignment cushion totals `< 1.57e11 << 10^13` ops (`> 60x` headroom; asserted in Appendix A).

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(19) = 615`) & Comparison vs Live `#1` `a028f576` (`109.324370223039`)

| Stage | Description | **This Package (`R16`)** | Share |
| --- | --- | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `7 x 7` Vandermonde `V^-1`, both `D_br` diagonals | **`10,000,000,000,000`** | `0.0000%` |
| **`ROW_B`** | `365`-op (exact) + `146`-load `L(W)` on `O1'` (`1,088` ops/pt) + `EXT_GR` + `2 * n1` | **`207,531,386,789,004,083,526`** | `0.5728%` |
| **`ROW_C`** | 31 Graeffe + Step-1 C2N (`v = 2^55`) + `167` zero-scale squarings with tiled `G_O2` regeneration + exit | **`24,543,987,116,992,394,276,432`** | `67.7463%` |
| **`ROW_D`** | `3rowALL` `jm = 54`, `DR=(53,53,53,53)`, full `24 * BM_54` cache plus two-tile outer output | **`11,477,752,425,544,057,025,144`** | `31.6809%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,003,504`) | **`110,000,001,003,504`** | `0.0000%` |
| **`N_MAX`** | **Exact sum of all 5 rows** | **`36,229,271,049,325,456,388,606`** | **`100.0000%`** |
| `time_log2` | `log2(N_MAX / 615)` (raw `65.6751312656`, exact outward ceiling) | **`65.67514`** |  |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `63.6331667503`, exact outward ceiling) | **`63.63317`** |  |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | **`0.39199`** | `>= 0.39` |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | **`109.30831`** |  |

Head-to-head vs live `#1` `a028f576` `109.324370223039`: **`-0.016060223039` bits** at submitted precision. All R16 values are recomputed directly from the integer ledger; no R14/R15 sensitivity deltas are reused. The two-tile schedule moves no operation outside the ledger and adds only its explicitly charged control bound.

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof

Both Stage C and the selected standard Stage D schedule run in one LIFO two-ended pool (`low_ext == 0` and `high_ext == 0` at termination):

- **Stage C peak:** unchanged at `3 * 32 * n1 = 14,305,115,768,830,820,352` B `= POOL_CAP`; the full regenerated `G_O2` is never retained, and its tile is in `SLAB_D`.
- **Stage D recursion:** with `J_MAX=54` and both levels 53/54 dropped, a direct live walk from `BASE=2*B_N1` through the entire recursion gives **`13,716,084,300,087,033,856` B**, strictly below `POOL_CAP` with **`589,031,468,743,786,496` B** headroom. The independent `_arena_dp` recurrence returns exactly the same peak and event count. The alternative `sb_mode` is not selected and is not used to justify this bound.
- **Two-tile outer:** after `sim(54)` returns, the retained transformed matrix uses `24*BM_54`; `out_M_coeff (4*BM_54)` is freed before output allocation. Full `out_in (4*BM_54)` is retained. The logical `out_acc (6*BM_54)` and `out_row (4*BM_54)` are each partitioned into two disjoint halves, processed sequentially: live storage is `3*BM_54 + 2*BM_54`. The complete transformed matrix and complete input remain live as read-only sources. Each pass materializes only its own disjoint output half in coefficient space; both halves use the full charged inverse-transform and linear-work budgets, so no inverse-transform coefficient is skipped or regenerated. The second pass reuses the same live output tile addresses after the first half has been emitted, while all source arrays remain unaliased. The measured live peak is **`2*B_N1 + 33*BM_54 = 14,292,545,052,390,457,344` B**, leaving **`12,570,716,440,363,008` B** pool headroom. At most 16 kernel calls per tile and 16 pointer/branch operations per call require at most 512 extra controls per window, conservatively bounded by `OUT_TILE_CTRL=1,024`; all `77` windows therefore add exactly `78,848` billed ops.
- **Static slab:** `SLAB_D = 2^44 = 17,592,186,044,416` B covers the unchanged `j<=31` subtrees, the larger level-54 `2D_fp` tile, the Stage C tile, and all tables. Exact `slab_used = 4,982,624,350,976` B (28.32%). `CODE_REGS = 2^21` B is unchanged.
- **Total footprint:** `14,305,115,768,830,820,352 + 2^44 + 2^21 = 14,305,133,361,018,961,920` B, with raw `log2 = 63.6331667503 < 63.63317`. Pool capacity is the maximum of Stage C, standard Stage D recursion, and tiled outer peaks; slabs do not overlap pool allocations.

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

Define: (1) `E_root`: `g_tilde_c(t)` has between `1` and `64` nonzero QR roots in `F_p*` (`Pr[E_root] >= Q_BOUND = 0.3930 < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347` under `H-ONE`); (2) `E_norm`: every Stage D Euclidean step has `deg(q) <= 1`, else immediate checked `ABORT` (`Pr[not E_norm] <= delta_norm = 0.001` under `H-NORMAL`); (3) `E_inv`: no accidental inversion collision in Stage C (`delta_inv = (2^32 * m * n1 + 2 * m) / p = 3.2944e-33 < 2^-93`); (4) `E_coin`: Stage A rejection draw succeeds within `64` draws (`eps_coin < 2^-64`); (5) `E_coin_E` & `E_cz`: Stage E splits `G` within `T_max = 512` trials (`eps_coin_E <= 512 * 2^-64 = 2^-55`, `eps_cz < 2^-242`). By union bound (asserted in 80-digit `Decimal` in Appendix A):
`Pr[success] >= Q_BOUND - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_cz > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed Orchard Poseidon `r = 19` bypass-line polynomial `F(W)` and a uniformly random centre `c in F_p`, the odd-part polynomial `g_c(t)` of degree `m = (5^25 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` with probability at least `q = 0.3930` (`Q_BOUND < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347`).
- **Limitations:** Unproved for the fixed deterministic Orchard `r = 19` polynomial of degree `5^25`. Participant `_run_cal` observations are untrusted; toy-degree counts and the 8-bit mask probe cannot rule out subtle algebraic bias at degree `5^25`. Ideal mean `lambda = 0.4992100136` exhausts the claimed `0.39199` margin and `lambda = 0.4959370113` reaches the `0.39` floor after `delta_norm = 0.001` (before tiny losses); `K = 2` centres costs at most `+1.0` bit time with unchanged memory. The complete finite calibration and sensitivity accounting is in Section 9.3.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, Stage D Half-GCD on `(g^(31)(Y), R(Y) - 1)` encounters an abnormal quotient (`deg(q) > 1`, triggering immediate checked `ABORT` strictly within `ROW_D` and `FOOTPRINT`) with probability at most `delta_norm = 0.001`.
- **Limitations:** Unproved for the deterministic pair `(g^(31), R - 1)` at degree `5^25`; participant counters are untrusted and toy agreement cannot exclude correlated structure. `delta_norm = 0.002` leaves `0.3910` before tiny losses; `0.003` reaches/fails the strict `0.39` floor after losses. An independent-centre restart costs at most `+1.0` bit time; checked `ABORT` stays within the submitted work and memory. The complete finite calibration and sensitivity accounting is in Section 9.3.

#### Deterministic Stage D Pair Schedule (Not a Heuristic)


The former `cnt_base = 2` observation is not used as an assumption. The implementation statically emits the five fixed-arity transform groups `apply_inv_fwd_M1_ab` (four matrix operands), `apply_inv_inv_r0_r1` (two remainder operands), `mat_mul_fwd_M1_M2` (four products, eight operands), `mat_mul_inv_R00_R11` (four products), and `q_mul_inv_QR1` (two products). Same-level, same-row operands are consumed in consecutive pairs by a two-slot work queue; the queue refuses to call `col_pass_ops` unless both slots contain equal-length polynomials, and no cross-sibling pairing is required. Structural arities follow directly from the explicit 2x2 matrix / 3-row formulas in Section 6, while `H-NORMAL` supplies the checked degree-1 quotient path. Each individual pair is processed sequentially inside the 256-register file; `k=7,cnt>=2` remains forbidden. `2D_fp` batching is the intrinsic 1024-row tiling, independent of this queue. The toy `hgcd3` instrumentation is only an executable arity smoke test, not probabilistic evidence or an extra declared heuristic. The `cnt=1` figures above remain engineering sensitivity checks and are not submitted.

### 9.3 Theory First, Exact Finite Calibrations, and Sensitivity

For a uniformly random degree-`m` polynomial over a large finite field, the standard random-polynomial heuristic gives Poisson(1) nonzero roots. Independent quadratic-residue thinning gives Poisson(1/2) nonzero QR roots, hence `Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.393469...`, with the deliberately loose tail allowance covering the 64-root recovery cap. For `H-NORMAL`, generic Euclidean quotient normality gives an `O(1/p)` abnormal-step probability; the conservative union bound over at most `m` steps is **`m/p < 2^-200 << 0.001`**. These are theoretical extrapolations, not proved statements about the fixed full-degree Orchard polynomial or its algebraically related Stage D pair.

The declared `python-message-pairs-v1` experiment has a separate, narrower role. Its trusted host predicate is only the deterministic **8-bit digest-XOR mask**, not a collision and not a degree-`5^25` root-probability test. The expected `1 - (255/256)^128 = 0.394063` mask-hit rate has no evidentiary connection to `H-ONE`. Internal `_run_cal` outputs are participant observations and remain **untrusted** under the experiment contract. The fixed-public-seed reference replay gives the following exact finite observations, reproduced as untrusted participant counters rather than host-certified full-degree evidence:

| Calibration | Exact finite observation | One-sided 99% Clopper--Pearson reference | Boundary |
| --- | --- | --- | --- |
| Monic degree-16 QR roots (`t_idx < 128`) | `50/128` trials hit; `55` roots total; distribution `{0:78, 1:45, 2:5}` | Hit-rate lower `0.2836590669`, from `BetaCDF(p;50,79)=0.01` | Toy-degree sanity only; no estimate of the degree-`5^25` hit rate or mean |
| Monic degree-`(64,63)` Euclid (`t_idx < 64`) | `0` abnormal quotients in `4,096` steps; `0/64` abnormal pairs | Normal-rate lower `0.9988763227` per step (`0.01^(1/4096)`) and `0.9305720409` per pair (`0.01^(1/64)`) | Binomial references only; sequential-step dependence is disclosed |
| Toy `hgcd3` (`t_idx = 0`) | Exact gcd recovery at degrees `60` and `124`; pair arities remain at least two | No probability interval | Deterministic arity diagnostic only; no `H-BATCH-2` assumption is declared or scored |

These intervals do not turn fixed-seed, sequential, small-degree observations into iid full-degree inference. They make the calibration arithmetic auditable and expose small-sample uncertainty; the substantive probability support remains the explicitly speculative random-polynomial models above.

| Deviation | Consequence and recovery |
| --- | --- |
| QR mean `lambda = 0.4992100136` | Approximately exhausts the submitted `0.39199` margin after `delta_norm = 0.001` (about a `0.158%` mean deficit). |
| QR mean `lambda = 0.4959370113` | Reaches the `0.39` floor after `delta_norm = 0.001` before tiny other losses (about a `0.813%` deficit); two independent centres cost at most `+1.0` time bit with unchanged memory. |
| `delta_norm = 0.002` | Leaves `0.3910` before tiny losses: above `0.39`, but below the submitted `0.39199`. |
| `delta_norm = 0.003` | Reaches or fails the strict `0.39` floor after tiny losses; use an independent-centre restart, with at most `+1.0` time bit, rather than hiding failed work. |
| Disable the deterministic pair queue (`cnt = 1, k <= 7`) | Raw normalized `109.3193238107`; conservative margined display `109.32103`. Not submitted; no probability change. |
| Disable the pair queue and cap radix at six (`cnt = 1, k <= 6`) | Raw normalized `109.3319783679`; conservative margined display `109.33368`. Not submitted; no probability change. |

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + `TwoEndedArena` + All Bit-Exact Pallas Kernels)

Pure-stdlib Python 3.12 script reproducing every integer in Section 8, all Pallas divisibility invariants, derived `loop_ctrl(+cnt)` and `K7_SLICE_EXTRA = 4`, metered `ob128` (`k = 7`, `1,600` ops, `256` regs), three-trial `ob64m` (`1,218` ops, `160` regs) with inverse-twiddle and 128-point composition parity, `GT 89/96` production costing (`k_io = 5`) with toy `7/12` end-to-end `V^H D V` Toeplitz (online `5 x 5` Vandermonde `V_inv`) + metered sparse `r3` + analytical/sampled production `Lx = 25,165,824` / `50,331,648` sparsity audit, `Rader-43` (`+64` ctrl, `1,069/1,096`, `1,118` with glue `<= 43*26`) / `Rader-257` (1-pass `6,978/6,982`, 2-pass `7,297/7,301`, `F_{p^2}` 514-word glue `16,327/16,202 <= 514*31.8`) / `DFT_3` (`16 <= 17.1`) / 1D 3-row CRT / `W_{2^33}` (`j = 41` and `j = 48`) / `2D_fp` `X^M - {1, -1, i}` bit-exact + `_OpC` linear budgets (`158.03 <= 159`, `160.00 <= 160`, `182.03 <= 183`), direct standard/two-tile `TwoEndedArena` walks + DP equivalence + derived `subtree_pk(coef=30)`, `F-COST-LOADS(19) = 146` `200/200` parity vs `verifier/poseidon.py:digest(..., 19)`, `OpMeter`, deterministic `ABORT` guard, `hgcd3` deterministic pair-arity smoke check, and unconditional `claim.json` sync assert when run from the candidate directory or given a path argument.


```python
import functools
import json
import math
import random as _rand_mod
import sys as _sys_mod
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 19
C_NORM = 216 + 21 * R
D_DEG = 5 ** (4 + R + 2)
M_DEG = (D_DEG - 1) // 2
L_OPS, L_LOADS = 365, 146
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 54, 31
DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1 = 53, 53, 53, 53
SLAB_BITS, V_C2N, VCNT = 44, 55, 256
T_CLAIM, M_CLAIM, NORM_CLAIM = "65.67514", "63.63317", "109.30831"

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (3 * 43 * 257) % 4 == 1 and 257 % 4 == 1
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1 and math.gcd(D_DEG, P) == 1
assert C_NORM == 615 and D_DEG == 298023223876953125 and M_DEG == 149011611938476562
assert L_OPS == 365 and L_LOADS == 5 * R + 51 == 146 and B_PER_PT == 1088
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

# 2. Exact ledger: metered ob64m GT 89/96 center, ODD_C=(5.7,26,31.8), 3rowALL jm=54
H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 11564824 and N1 == 149011622591987712
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))
assert OB_CONST[1] == 17 and OB_CONST[2] == 21

def _sim_loop_ctrl(cnt):
    ops = 1  # loop init
    for _ in range(cnt // 8):
        ops += 3  # 8-way group header (dec, cmp, br)
        ops += 8  # 1 base-pointer advance per slice inside unrolled group
    ops += 2  # remainder header
    for _ in range(cnt % 8):
        ops += 3  # tail loop ctrl (dec, cmp, br)
        ops += 1  # base-pointer advance per tail slice
    ops += 2  # loop exit
    return ops

def _sim_k7_slice_extra():
    # Per-slice k=7 streaming overhead: block-offset advance, store-base advance, slice dec, loop branch
    return 1 + 1 + 1 + 1

K7_SLICE_EXTRA = _sim_k7_slice_extra()
def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

assert K7_SLICE_EXTRA == 4
for _c in (1, 2, 257, 1024, 12288):
    assert loop_ctrl(_c) == _sim_loop_ctrl(_c)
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
def top_opt(rem, a, cnt, kmax=7):
    if rem == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + top_opt(rem - k, a - k, cnt, kmax) for k in range(1, min(kmax, rem) + 1))
@functools.lru_cache(maxsize=None)
def pow2_c(a, zu=False, cnt=2, kmax=7):
    if a == 0: return Fraction(0)
    kl = min(a, kmax)
    hp = honest_perword(a, cnt, kmax) - Fraction(3 * a, 2)
    assert hp >= 0
    fl = Fraction(22, 10) * ((a + 6) // 7)
    return Fraction(3 * a, 2) + max(fl, hp) - Fraction((1 << kl) - 1, 1 << kl) - (Fraction(1, 1) if (zu and a >= 1) else 0)
@functools.lru_cache(maxsize=None)
def r3p2_c(N_l, zu=False, cnt=2, kmax=7):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c(N_l.bit_length() - 1, zu, cnt, kmax)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = top_opt(a - 6, a, cnt, kmax) - Fraction(3 * (a - 6), 2)
        assert hp >= 0
        fl = Fraction(22, 10) * ((a - 6 + 6) // 7)
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + max(fl, hp) - (Fraction(1, 1) if zu else 0)
    return pow2_c(a, zu, cnt, kmax) + Fraction(57, 10)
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

def _gt_sparsity_check(K_in, a2, k_io, sample_units=4096):
    # Analytical identity proved for n2 < K_in < 1.5*n2 (equivalently n_two < n_one,
    # so [K_in - 1, 2*K_in - 1) does not wrap past Lx = 3*n2) and unit | n2:
    # (3*i) mod unit is a bijection on Z/unitZ, so every cyclic window [lo, lo + K_in)
    # has exact counts n_two = K_in - n2, n_one = n2 - n_two, n_zero = 0,
    # and per-unit active count in {floor(K_in/unit), ceil(K_in/unit)}.
    Lx = 3 << a2; n2_len = 1 << a2; unit = 1 << (a2 - k_io)
    assert K_in < 2 * n2_len and n2_len % unit == 0
    n_two = max(0, K_in - n2_len); n_one = K_in - n_two; max_u = (K_in + unit - 1) // unit
    assert n_two < n_one and 2 * K_in - 1 < Lx  # exact precondition: K_in < 1.5 * n2
    q_k, r_k = divmod(K_in, unit)
    for lo in (0, K_in - 1):
        # Sample units spanning boundaries (wrap, 0, r_k, unit-1) plus deterministic pseudo-random units
        idxs = set(list(range(min(unit, 64))) + list(range(max(0, r_k - 32), min(unit, r_k + 32))) + list(range(max(0, unit - 64), unit)))
        _sr = _rand_mod.Random(8796 + a2 + lo)
        while len(idxs) < min(unit, sample_units):
            idxs.add(_sr.randrange(unit))
        for u in idxs:
            cnt_u = 0
            for n1_i in range(3):
                for q in range(1 << k_io):
                    if lo <= ((n1_i * n2_len + 3 * (u + unit * q)) % Lx) < lo + K_in:
                        cnt_u += 1
            t_res = (3 * u) % unit
            exp_u = q_k + (1 if ((t_res - lo) % unit) < r_k else 0)
            assert cnt_u == exp_u and cnt_u <= max_u
    return n_two, n_one, max_u, unit, Lx

def geo_ext_gt87_96(K_in, h_pos, is_gr=False):
    a2 = next(a for a in range(5, 32) if K_in < 2 * (1 << a) and 2 * K_in - 1 < 3 * (1 << a))
    k_io, Q_tot = 5, 12
    m_num = (2 * K_in - 1 + (1 << (a2 - k_io)) - 1) // (1 << (a2 - k_io))
    _splits = []
    for s0 in range(1, 8):
        for s1 in range(1, 8):
            if k_io + s0 + s1 + 6 == a2:
                _splits.append((s0, s1))
    splits = min(_splits, key=lambda ss: sum(col_pass_ops(k, (m_num * (1 << (a2 - k_io))) // (1 << k), VCNT) for k in ss))
    n_two, n_one, max_u, unit, Lx = _gt_sparsity_check(K_in, a2, k_io)
    M_act = m_num * unit
    assert (P - 1) % Lx == 0 and 2 * K_in - 1 <= M_act <= Lx and M_act % 64 == 0
    assert k_io + sum(splits) + 6 == a2 and h_pos % VCNT == 0
    assert 96 + ((1 << k_io) - 1) + 2 + 1 + 2 * max_u + 8 == 228 <= 256
    r3_f = 6 * n_two + 2 * n_one; r3_t = 6 * n_two + 4 * n_one
    n_grp = h_pos // VCNT
    fp0 = K_in + 2 * K_in + 6 * unit + (Lx - K_in) + r3_f + (3 * k_io * Lx) // 2 + M_act
    tp0 = M_act + (Lx - M_act) + (3 * k_io * Lx) // 2 + r3_t + 6 * unit + 2 * K_in + K_in
    io_setup = unit * ((2 * Q_tot + 6) + OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 4 + 4 * max_u) + 2
    mid = sum(col_pass_ops(k, M_act // (1 << k), VCNT) for k in splits)
    ctr = (M_act // 64) * (662 + 1218 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * ((fp0 + tp0) * VCNT + 2 * io_setup + 2 * mid + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act, Lx, unit

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G, LX_G, UNIT_G = geo_ext_gt87_96(K_COS, H_SUB, False)
X_CONV, M_ACT_X, LX_X, UNIT_X = geo_ext_gt87_96(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1

ODD_C = {3: Fraction(57, 10), 43: Fraction(26, 1), 257: Fraction(159, 5)}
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

c_35 = best_1d_c2n(1 << 10, 1)[0]
c2n_n = sum((6 * best_1d_c2n(1 << (k + 1), 1)[0] if k <= 42 else (4 * best_2d_c2n(1 << (k + 1))[0] + 2 * best_2d_c2n(1 << (k + 1))[1])) + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq, iq = best_2d_c2n(1 << (V_C2N + 1))
m1_star_ops = 3 * c_35 + ((1 << (V_C2N - 9)) + 1) * (2 * c_35 + 16 * (1 << 9)) + EXT_SQ
C_GRAEFFE = 31 * (7 * N1 + EXT_GR + 10**15) + INNER_F_TOT + GEO_EXT
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
N_BIT0, N_BIT1 = Q_BIN[1 + V_C2N:].count("0"), Q_BIN[1 + V_C2N:].count("1")
print("NBITS",N_BIT0,N_BIT1)
C_LOOP = N_BIT0 * (3 * EXT_SQ + 13 * N1) + N_BIT1 * (3 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

T1_LIN_R, T1_LIN_H, T1_LIN_2D = 102, 144, 159
T2_LIN_R, T2_LIN_H, T2_LIN_2D = 84, 144, 160
OUT_LIN_R, OUT_LIN_H, OUT_LIN_2D = 120, 162, 183

def _c_row_pure(M, odd, cnt_base=2, force_kmax=None):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1; ar2 = min(a, 32)
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    cnt = min(1024, cnt_base * pr_n3) if hq else cnt_base
    km = force_kmax if force_kmax is not None else (7 if (hq or cnt == 1) else 6)
    assert not (cnt >= 2 and not hq and km >= 7)
    pw = honest_perword(ar2, cnt, km)
    oc = sum((ODD_C[q] for q in odd), Fraction(0))
    return ceil_frac(M * (pw + oc + Fraction(0)))

def row_costs_d_1d(M, odd, cnt_base=2, force_kmax=None):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    if not hq and a == 31:
        c0 = _c_row_pure(M, odd, cnt_base, force_kmax) + 4 * M
        return c0, c0 + M, c0 + M
    c0 = _c_row_pure(M, odd, cnt_base, force_kmax); c1 = c0 + M
    c2 = (2 * _c_row_pure(M // 2, odd, cnt_base, force_kmax) + 7 * M + 2 * M) if (hq and a == 31) else c1
    return c0, c1, c2

@functools.lru_cache(maxsize=None)
def best_2d_3row(need, cnt_base=2, force_kmax=None):
    km = force_kmax if force_kmax is not None else 7; best = None
    for mi in (1, 3):
        for ai in range(6, 32):
            B = mi * (1 << ai)
            if (P - 1) % (2 * B) != 0: continue
            n2_need = (need + B - 1) // B
            for mo in (1, 3):
                ao = ceil_log2_frac(n2_need, mo)
                if ao < 6 or ao > 30: continue
                n2 = mo * (1 << ao)
                if (P - 1) % (4 * n2) != 0: continue
                Np = n2 * B
                o = ceil_frac(Np * r3p2_c(n2, False, min(B, 1024), km))
                fi = ceil_frac(Np * 2 * r3p2_c(2 * B, True, min(n2, 1024), km))
                ii = ceil_frac(Np * (2 * r3p2_c(2 * B, False, min(n2, 1024), km) + 2))
                cf, ci = o + fi, o + ii; sc = (cf + ci) * 3 + 4 * Np
                if best is None or sc < best[0]: best = (sc, Np, (n2, B), o, cf, ci)
    return best

def _build_row_d(jmax=J_MAX, drf0=DR_FULL_0, drf1=DR_FULL_1, dro0=DR_OUT_0, dro1=DR_OUT_1, cnt_base=2, force_kmax=None):
    h_odds = [(257,), (3, 257), (43, 257), (3, 43, 257)]
    def pick_M_1d(j):
        need = 1 << (j - 2)
        if j <= 32: return need, ()
        if j == 33: return 1 << 31, ()
        best = None
        for odd in h_odds:
            pr = math.prod(odd); a = ceil_log2_frac(need, pr)
            if a <= 31:
                M = pr << a; c0, c1, c2 = row_costs_d_1d(M, odd, cnt_base, force_kmax)
                if best is None or c0 + c1 + c2 < best[0]: best = (c0 + c1 + c2, M, odd)
        return best[1], best[2]
    mi = {7: (128, "1D", ())}; nd = {7: 196_608}; cc = {}
    for j in range(8, jmax + 1):
        if j <= 48:
            M, odd = pick_M_1d(j); c0, c1, c2 = row_costs_d_1d(M, odd, cnt_base, force_kmax)
            assert (P * P - 1) % (4 * M) == 0
            mi[j] = (M, "1D", odd); cc[j] = (c0, c1, c2, c0, c1, c2)
            Mp, pm, op = mi[j - 1]; ok = (j >= 9 and pm == "1D" and odd == op and M == 2 * Mp)
            m1_r1 = 4 * (c1 + c2) if ok else 4 * (c0 + c1 + c2)
            kr0, kr1 = (j < dro0), (j < dro1)
            m1_r2 = (0 if kr0 else 4 * c0) + (0 if kr1 else 4 * c1)
            m2_r2 = (4 * c0 + 4 * c1) if (not kr0 or not ok) else 4 * c1
            t1 = m1_r1 + 4 * (c0 + c1 + c2) + (T1_LIN_R if j <= 32 else T1_LIN_H) * M
            t2 = m2_r2 + m1_r2 + 4 * (c0 + c1) + (T2_LIN_R if j <= 32 else T2_LIN_H) * M
            nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
        else:
            _, M, (n2, B), o_c, cf, ci = best_2d_3row(1 << (j - 2), cnt_base, force_kmax)
            assert (P - 1) % (4 * n2) == 0 and (P - 1) % (2 * B) == 0
            f0, f1, f2 = cf, cf + M, cf + M; i0, i1, i2 = ci, ci + M, ci + M
            mi[j] = (M, "2D_fp", (n2, B)); cc[j] = (f0, f1, f2, i0, i1, i2)
            Mp, pm, op = mi[j - 1]; ok = (pm == "2D_fp" and op[1] == B and n2 == 2 * op[0])
            assert not ok  # B doubles at every 2D_fp level, so ok is strictly False for j=49..61
            m1_r1 = 4 * (f0 + f1 + f2)
            m1_r2 = (0 if j < drf0 else 4 * f0) + (0 if j < drf1 else 4 * f1)
            m2_r2 = 4 * (f0 + f1)
            t1 = m1_r1 + 2 * (f0 + f1 + f2) + 2 * (i0 + i1 + i2) + T1_LIN_2D * M
            t2 = m2_r2 + m1_r2 + 4 * (i0 + i1) + T2_LIN_2D * M
            nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd, n_win = M_DEG, 0, 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M, mode, _ = mi[j]; f0, f1, f2, i0, i1, i2 = cc[j]
            n_ch = (L_lo + k - 1) // k
            lin_o = OUT_LIN_2D if mode == "2D_fp" else (OUT_LIN_R if j <= 32 else OUT_LIN_H)
            rd += 4 * (f0 + f1 + f2) + n_ch * (2 * (f0 + f1 + f2) + 2 * (i0 + i1 + i2) + lin_o * M)
        deg -= k; n_win += 1
    return rd + 64 * M_DEG + OUT_TILE_CTRL * n_win, nd, mi, n_win, deg

OUT_TILE_CTRL = 1024  # >= 2 tiles * 16 calls * 16 non-element control ops per outer window
ROW_D, node_D, M_info, n_win, rem_deg = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 2, None)
ROW_D_CNT1_K7, _, _, _, _ = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1, None)
ROW_D_CNT1_K6, _, _, _, _ = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1, 6)
assert n_win == 77 and rem_deg == 172 <= 256
assert M_info[33][2] == () and M_info[34][2] == (257,) and M_info[41][2] == (257,) and M_info[42][2] == (3, 43, 257) and M_info[48][0] == 71195525382144
assert M_info[49] == (140737488355328, "2D_fp", (1 << 30, 1 << 17)) and M_info[53] == (2251799813685248, "2D_fp", (1 << 30, 1 << 21))
assert M_info[54] == (4503599627370496, "2D_fp", (1 << 30, 1 << 22))
assert ROW_D == 11477752425544057025144
# Verify W_{2^33} split strictly charged at j=41 and j=48 and j=33 ex33 dominates split
_c33_0, _c33_1, _ = row_costs_d_1d(M_info[33][0], M_info[33][2], 2, None)
assert _c33_1 > 2 * _c_row_pure(M_info[33][0] // 2, (), 2, None) + 7 * M_info[33][0] + 2 * M_info[33][0]
_c41_0, _c41_1, _c41_2 = row_costs_d_1d(M_info[41][0], M_info[41][2], 2, None)
_c48_0, _c48_1, _c48_2 = row_costs_d_1d(M_info[48][0], M_info[48][2], 2, None)
assert _c41_2 == 52955836640592 > _c41_1 == 49379495959822
assert _c48_2 == 9086616846122226 > _c48_1 == 8625290226196089

# Explicit sizing bounds for ROW_SETUP_ONLINE, ROW_E, ROW_F, ROW_G (F-COST-04)
INV5 = pow(5, -1, P - 1)
ROW_SETUP_ONLINE = 10**13
assert 2 * LX_X * 60 + 49 * (UNIT_G + UNIT_X) + 20000 + (15 * 10**10) < ROW_SETUP_ONLINE
ROW_E = 10**14
assert 512 * (254 * 3 * 64 * 64 + 20000) * 64 < ROW_E
ROW_F = 10**13
assert (1 << 31) * B_PER_PT < ROW_F
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
print("INNERS",INNER_F_TOT,INNER_H_TOT)
print("GEOX",GEO_EXT,X_CONV)
print("ROWS",ROW_B,ROW_C,ROW_D)
print("ROWD_CNT1",ROW_D_CNT1_K7,ROW_D_CNT1_K6)
print("NMAX",N_MAX)
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))

# 3. Exact 80-digit outward-rounded log2, Q_EXACT / p_succ, and unconditional claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 3 * (32 * N1)  # Stage C three-buffer peak; Stage D and full outer cache proved below
SLAB_D = 1 << SLAB_BITS
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
print("POOL_FOOT",POOL_CAP,FOOTPRINT)
assert FOOTPRINT == 14305133361018961920
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
# R15: tightest honest upward rounding at 5-decimal claim precision. Never rounds downward (claim > raw),
# and claim is the exact 5-decimal outward ceiling of raw (claim - raw < 1e-5), removing R10's +0.0008 b display cushion.
print("RAWS",t_raw,m_raw,t_raw+m_raw-20,t_cnt1_k7+m_raw-20,t_cnt1_k6+m_raw-20)
assert Decimal(T_CLAIM) - t_raw > 0 and Decimal(M_CLAIM) - m_raw > 0
assert Decimal(T_CLAIM) - t_raw < Decimal("0.00001") and Decimal(M_CLAIM) - m_raw < Decimal("0.00001")
assert (t_raw * 100000).to_integral_value(rounding="ROUND_CEILING") == Decimal(T_CLAIM) * 100000
assert (m_raw * 100000).to_integral_value(rounding="ROUND_CEILING") == Decimal(M_CLAIM) * 100000
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM) and Decimal(NORM_CLAIM) < Decimal("109.324370223039")
print("CNT1_MARGINED",t_cnt1_k7+m_raw-20+Decimal("0.0017"),t_cnt1_k6+m_raw-20+Decimal("0.0017"))

_claim_arg = Path(_sys_mod.argv[1]) if len(_sys_mod.argv) > 1 else None
if _claim_arg is not None:
    assert _claim_arg.is_file(), f"passed claim.json path missing: {_claim_arg}"
    _claim_file = _claim_arg
elif (Path.cwd() / "claim.json").is_file():
    _claim_file = Path.cwd() / "claim.json"
elif (Path(__file__).resolve().parent / "claim.json").is_file():
    _claim_file = Path(__file__).resolve().parent / "claim.json"
else:
    raise AssertionError("claim.json not found in cwd, script dir, or argv[1]")
_cl_root = json.loads(_claim_file.read_text(encoding="utf-8"))
_cl = _cl_root["claim"]
assert _cl_root["rounds"] == R and _cl_root["target_profile"] == "poseidon-orchard-r19-prefix-v1"
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and Decimal(str(_cl["success_probability"])) == Decimal("0.39199")
assert _cl_root["schema_version"] == 3 and _cl_root["submission_state"] == "ready" and _cl_root["attack_class"] == "ordinary-collision"
assert _cl_root["lane"] == "exploratory" and _cl_root["baseline_improved"] == "poseidon-orchard-r19-nominal-v2"
assert _cl_root["restrictions"] == [] and [_h["id"] for _h in _cl_root["heuristics"]] == ["H-ONE", "H-NORMAL"]
assert _cl["time_unit"] == "target-compressions" and _cl["preprocessing_log2"] == 20 and _cl["nonuniform_advice_log2_bytes"] == 0

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-93) and eps_coin < Decimal(2) ** Decimal(-64)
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

# 4. Exact LIFO TwoEndedArena (3-buffer Stage C, DR=53 Stage D + DP equivalence, tiled level-54 outer, derived SLAB_D)
class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
        self.peak_live = []
    def _audit(self, spans=None):
        # Every event validates the two endpoint stacks in O(1); a peak snapshot is
        # sorted once for a complete pairwise live-interval disjointness assertion.
        assert self.lo_b + self.hi_b <= self.cap
        assert all(z > 0 and 0 <= s < e <= self.cap for n, z, s, e in ((self.lo[-1:] + self.hi[-1:]) if spans is None else []))
        if spans is not None:
            ordered = sorted((s, e, n) for n, z, s, e in spans)
            assert all(z > 0 and 0 <= s < e <= self.cap for n, z, s, e in spans)
            assert all(ordered[i][1] <= ordered[i+1][0] for i in range(len(ordered)-1)), ordered
    def push_lo(self, n, sz):
        start = self.lo_b; self.lo_b += sz
        self.lo.append((n, sz, start, self.lo_b)); self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap; self._audit()
        if self.lo_b + self.hi_b > self.peak:
            self.peak = self.lo_b + self.hi_b; self.peak_live = list(self.lo + self.hi)
    def pop_lo(self, n):
        k, sz, start, end = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1; self._audit()
    def push_hi(self, n, sz):
        end = self.cap - self.hi_b; self.hi_b += sz; start = end - sz
        self.hi.append((n, sz, start, end)); self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap; self._audit()
        if self.lo_b + self.hi_b > self.peak:
            self.peak = self.lo_b + self.hi_b; self.peak_live = list(self.lo + self.hi)
    def pop_hi(self, n):
        k, sz, start, end = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1; self._audit()

assert 4 * 32 * (1 << V_C2N) <= 2 * B_N1
ac = TwoEndedArena(POOL_CAP)
ac.push_lo("G_O1", B_N1); ac.push_hi("G_O2_gr", B_N1); ac.pop_hi("G_O2_gr")
ac.push_hi("c2n", 2 * B_N1); ac.pop_hi("c2n")
# R16 retains the R15 schedule: G_O2 is regenerated into the disjoint SLAB_D tile; only three full buffers remain.
ac.push_lo("R_O1", B_N1); ac.push_hi("R_O2", B_N1)
for e, nm in (("hi", "R_O2"), ("lo", "R_O1"), ("lo", "G_O1")):
    (ac.pop_hi if e == "hi" else ac.pop_lo)(nm)
assert ac.lo_b == 0 and ac.hi_b == 0 and ac.peak == 3 * B_N1 == POOL_CAP

M_of = {j: M_info[j][0] for j in range(8, J_MAX + 1)}
def _rsz(j, drf, dro, BM):
    if j < drf: return 8 * BM if j >= 49 else 4 * BM
    if j < dro: return 4 * BM
    return 0

def run_live_arena(jmax, jbase, base_lo, drf0, drf1, dro0, dro1, sb_mode, do_outer=False, cap=POOL_CAP):
    ar = TwoEndedArena(cap)
    ar.push_lo("BASE", base_lo)
    def sim(j):
        if j <= jbase: return
        BM = 32 * M_of[j]
        s0 = _rsz(j, drf0, dro0, BM); s1 = _rsz(j, drf1, dro1, BM); kr0 = (j < dro0)
        sim(j - 1)
        ar.push_hi(f"j{j}_M1c", 4 * BM)
        if s0: ar.push_hi(f"j{j}_M1r0", s0)
        if s1: ar.push_hi(f"j{j}_M1r1", s1)
        ar.push_hi(f"j{j}_r", 6 * BM)
        if not kr0: ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
        if j >= 49:
            ar.push_hi(f"j{j}_M1r2_t", 8 * BM); ar.push_hi(f"j{j}_row_ab", 4 * BM)
        ar.push_hi(f"j{j}_s", 3 * BM); ar.pop_hi(f"j{j}_s")
        if j >= 49:
            ar.pop_hi(f"j{j}_row_ab"); ar.pop_hi(f"j{j}_M1r2_t")
        if not kr0: ar.pop_hi(f"j{j}_M1r0_t")
        sim(j - 1)
        ar.push_lo(f"j{j}_M2c", 4 * BM)
        m2r = (8 * BM if j >= 49 else 4 * BM) if (sb_mode or kr0) else 0
        if m2r: ar.push_lo(f"j{j}_M2r0", m2r)
        ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        if sb_mode and not kr0: ar.push_hi(f"j{j}_M1_ret", 8 * BM if j >= 49 else 4 * BM)
        if sb_mode and not kr0: ar.pop_hi(f"j{j}_M1_ret")
        ar.pop_hi(f"j{j}_Mo")
        if m2r: ar.pop_lo(f"j{j}_M2r0")
        ar.pop_lo(f"j{j}_M2c")
        if s1: ar.pop_hi(f"j{j}_M1r1")
        if s0: ar.pop_hi(f"j{j}_M1r0")
        ar.pop_hi(f"j{j}_M1c")
    sim(jmax)
    out_pk = 0
    if do_outer:
        BM_T = 32 * M_of[jmax]
        ar.push_lo("out_M_ntt", 24 * BM_T); ar.push_hi("out_M_coeff", 4 * BM_T)
        # Dataflow early-free: out_M_coeff is dead once forward 2D-NTT fills out_M_ntt.
        ar.pop_hi("out_M_coeff")
        assert all(nm != "out_M_coeff" for nm, *_ in ar.hi), "out_M_coeff must be freed before outer allocs"
        ar.push_hi("out_in", 4 * BM_T); ar.push_hi("out_acc", 6 * BM_T); ar.push_hi("out_row", 4 * BM_T)
        assert ar.lo_b + ar.hi_b <= ar.cap
        out_pk = ar.lo_b + ar.hi_b
        ar.pop_hi("out_row"); ar.pop_hi("out_acc"); ar.pop_hi("out_in"); ar.pop_lo("out_M_ntt")
    ar.pop_lo("BASE")
    assert ar.lo_b == 0 and ar.hi_b == 0
    ar._audit(ar.peak_live); return ar.peak, ar.ev - 2, out_pk

@functools.lru_cache(maxsize=None)
def _arena_dp(j, jbase, drf0, drf1, dro0, dro1, sb_mode):
    if j <= jbase: return (0, 0)
    BM = 32 * M_of[j]
    s0 = _rsz(j, drf0, dro0, BM); s1 = _rsz(j, drf1, dro1, BM); kr0 = (j < dro0)
    pk_c, ev_c = _arena_dp(j - 1, jbase, drf0, drf1, dro0, dro1, sb_mode)
    hi1 = 4 * BM + s0 + s1 + 6 * BM
    t1_tmp = (4 * BM if not kr0 else 0) + ((8 * BM + 4 * BM) if j >= 49 else 0) + 3 * BM
    m2r = (8 * BM if j >= 49 else 4 * BM) if (sb_mode or kr0) else 0
    pk = max(pk_c, hi1 + t1_tmp, hi1 + pk_c, 4 * BM + m2r + hi1 - 6 * BM + 10 * BM + ((8 * BM if j >= 49 else 4 * BM) if (sb_mode and not kr0) else 0))
    own_ev = 2 * (1 + (s0 > 0) + (s1 > 0) + 1 + (not kr0) + 2 * (j >= 49) + 1 + 1 + (m2r > 0) + 1 + (sb_mode and not kr0))
    return pk, 2 * ev_c + own_ev

# Direct full standard recursion (levels 53 and 54 both drop caches).
_dp_std_rel, _dp_std_ev = _arena_dp(J_MAX, J_BASE, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False)
D_PEAK, D_EV, _ = run_live_arena(J_MAX, J_BASE, 2 * B_N1, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False, False)
assert D_PEAK == 2 * B_N1 + _dp_std_rel and D_EV == _dp_std_ev
assert D_PEAK == 13716084300087033856 and D_PEAK < POOL_CAP
print("DPEAK_EV",D_PEAK,D_EV)

# Level-54 outer work: free coefficient M, then stream two independent half-tiles.
# out_acc (6*BM) -> two 3*BM tiles; out_row (4*BM) -> two 2*BM tiles.
ao = TwoEndedArena(POOL_CAP)
ao.push_lo("BASE", 2 * B_N1)
BM_T = 32 * M_of[J_MAX]
ao.push_lo("out_M_ntt", 24 * BM_T)
ao.push_hi("out_M_coeff", 4 * BM_T)
ao.pop_hi("out_M_coeff")
assert all(nm != "out_M_coeff" for nm, *_ in ao.hi)
ao.push_hi("out_in", 4 * BM_T)
ao.push_hi("out_acc_tile", 3 * BM_T)
ao.push_hi("out_row_tile", 2 * BM_T)
OUT_PK = ao.lo_b + ao.hi_b
ao._audit(ao.peak_live)
assert OUT_PK == 2 * B_N1 + 33 * BM_T == 14292545052390457344
assert OUT_PK < POOL_CAP and OUT_PK > D_PEAK
# Execute two epochs with explicit address snapshots; sources never move or alias.
def _span(ar, name):
    return next((s, e) for n, z, s, e in ar.lo + ar.hi if n == name)
_src_spans = {n: _span(ao, n) for n in ("BASE", "out_M_ntt", "out_in")}
_first_tile_spans = {n: _span(ao, n) for n in ("out_acc_tile", "out_row_tile")}
ao.pop_hi("out_row_tile"); ao.pop_hi("out_acc_tile")
ao.push_hi("out_acc_tile", 3 * BM_T); ao.push_hi("out_row_tile", 2 * BM_T)
assert _first_tile_spans == {n: _span(ao, n) for n in _first_tile_spans}
assert _src_spans == {n: _span(ao, n) for n in _src_spans}
assert ao.lo_b + ao.hi_b == OUT_PK
# End of half 1: emit and pop. End of half 2: reuse same addresses, emit and pop.
ao.pop_hi("out_row_tile"); ao.pop_hi("out_acc_tile"); ao.pop_hi("out_in"); ao.pop_lo("out_M_ntt"); ao.pop_lo("BASE")
assert ao.lo_b == 0 and ao.hi_b == 0
print("OUT_TILED",OUT_PK,POOL_CAP-OUT_PK,"CONTROL",OUT_TILE_CTRL*n_win)
# Derived SLAB_D: summed own-frame upper bound for sim(j), j<=31, is 30*BM (lo2=8*BM, hi2=22*BM)
subtree_pk = sum(30 * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 11 * 32 * M_of[J_BASE] + (2 << 30)
tile_2d = 8 * 1024 * (2 * M_info[J_MAX][2][1]) * 32
tile_c = 3 * VCNT * M_ACT_X * 32
tables_b = (M_ACT_X + M_ACT_G + H_SUB + K_COS) * 32
slab_used = subtree_pk + tile_2d + tile_c + tables_b
assert slab_used < SLAB_D; print("SLAB",subtree_pk,slab_used)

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

# 6. Kernel Check #2/#2b: legacy ob128m comparison and metered 1-temp ob128 (#2c adds ob64m)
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
            a[i + k], a[i + k + h] = (u + v) % P, ((u - v) * w) % P
            op_f += 3; w = (w * wl) % P
    lg >>= 1
a = [(a[i] * D128[br[i]]) % P for i in range(128)]
op_t, lg = 0, 2
while lg <= 128:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for i in range(0, 128, lg):
        w = 1
        for k in range(h):
            u, v = a[i + k], (a[i + k + h] * w) % P
            a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P
            op_t += 3; w = (w * wl) % P
    lg <<= 1
Vx = [sum(x128[i] * pow(w128, (k * i) % 128, P) for i in range(128)) % P for k in range(128)]
assert a == [sum(D128[k] * Vx[k] * pow(w128, (k * j) % 128, P) for k in range(128)) % P for j in range(128)]
assert (128 + 128 + 128 + op_f + 128 + op_t) == 3200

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
assert (128 + 127 + 1) == 256 and (21 + 127 + 2) == 150 <= 256 and 155 <= OB_CONST[7] == 269
assert (2 * 128 + 127 + 1) == 384 > 256

# 6c. Kernel Check #2c: 160-reg ob64m, exact shared twiddles, 3 Pallas trials, 128-pt composition.
def _ob64m_meter(xv, Dv):
    assert len(xv) == len(Dv) == 64
    op = _OpC(); regs = {}; peak = 0
    def put(n, v):
        nonlocal peak
        regs[n] = v % P; peak = max(peak, len(regs)); return regs[n]
    for i in range(64):
        put(f"x{i}", xv[i]); op.ld += 1
        put(f"d{i}", Dv[int(f"{i:06b}"[::-1], 2)])
    for j in range(1, 32): put(f"tw{j}", pow(w64, j, P))
    assert len(regs) == 159
    lg = 64
    while lg >= 2:
        wl, h = pow(w64, 64 // lg, P), lg >> 1
        for i in range(0, 64, lg):
            for k in range(h):
                u = regs[f"x{i+k}"]; put("t", regs[f"x{i+k+h}"])
                put(f"x{i+k}", op.a(u, regs["t"]))
                if k == 0: put(f"x{i+k+h}", op.s(u, regs["t"]))
                else: put(f"x{i+k+h}", op.m(op.s(u, regs["t"]), regs[f"tw{(64//lg)*k}"]))
        lg >>= 1
    for i in range(64): put(f"x{i}", op.m(regs[f"x{i}"], regs[f"d{i}"]))
    del regs["t"]
    lg = 2
    while lg <= 64:
        h = lg >> 1
        for i in range(0, 64, lg):
            for k in range(h):
                u = regs[f"x{i+k}"]; v = regs[f"x{i+k+h}"]
                if k == 0: t = v
                else:
                    j = (64 // lg) * k
                    assert pow(w64, -j, P) == (-regs[f"tw{32-j}"]) % P
                    # w^-j = -w^(32-j): fold negation into swapped add/sub.
                    t = op.m(v, regs[f"tw{32-j}"])
                    put(f"x{i+k}", op.s(u, t)); put(f"x{i+k+h}", op.a(u, t)); continue
                put(f"x{i+k}", op.a(u, t)); put(f"x{i+k+h}", op.s(u, t))
        lg <<= 1
    out = [regs[f"x{i}"] for i in range(64)]
    for i in range(64): op.st += 1
    assert op.tot() == 1218 and peak == 160 and 64 + 31 + 64 + 1 == 160
    return out
_rng64 = _rand_mod.Random(640160)
for _trial in range(3):
    _x64 = [_rng64.randrange(P) for _ in range(64)]
    _D64 = [_rng64.randrange(P) for _ in range(64)]
    _got64 = _ob64m_meter(_x64, _D64)
    _V64 = [sum(_x64[i] * pow(w64, k*i, P) for i in range(64)) % P for k in range(64)]
    _ref64 = [sum(_D64[k] * _V64[k] * pow(w64, -k*j, P) for k in range(64)) % P for j in range(64)]
    assert _got64 == _ref64
# A k=1 outer DIF layer, two ob64m centers, and k=1 inverse layer equal direct DFT128/IDFT128.
_br6 = [int(f"{k:06b}"[::-1], 2) for k in range(64)]
_u = [(x128[i] + x128[i+64]) % P for i in range(64)]
_v = [((x128[i] - x128[i+64]) * pow(w128, i, P)) % P for i in range(64)]
_a0 = _ob64m_meter(_u, [D128[2*j] for j in range(64)])
_a1 = _ob64m_meter(_v, [D128[2*j+1] for j in range(64)])
_comp = [None] * 128
for i in range(64):
    _twv = (_a1[i] * pow(w128, -i, P)) % P
    _comp[i], _comp[i+64] = (_a0[i] + _twv) % P, (_a0[i] - _twv) % P
assert _comp == [sum(D128[k] * Vx[k] * pow(w128, -k*j, P) for k in range(128)) % P for j in range(128)]
print("OB64M_CHECK_2C_OK trials=3 ops=1218 pk=160 setup=95 cyclic128=OK")

# 7. Kernel Check #3: Multi-prime 1D Real-to-Hermitian N=516 (1.0x storage) + 258->516 reuse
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

# 8. Kernel Check #4: Metered DFT_3 and Rader-257, exact live caps <= 257*31.8 / 514*31.8
_INV2 = (P + 1) // 2; _W3 = prim_root_fp(3); _S3 = ((_W3 - inv_mod(_W3)) * _INV2) % P
_d3_rng = _rand_mod.Random(3003)
for _ in range(8):
    tv = [_d3_rng.randrange(P) for _ in range(3)]
    _d3op = _OpC(); _d3op.ld += 3; _d3op.lc("1/2"); _d3op.lc("S3")
    t1 = _d3op.a(tv[1], tv[2]); t2 = _d3op.s(tv[1], tv[2])
    u3 = _d3op.s(tv[0], _d3op.m(_INV2, t1)); v3 = _d3op.m(_S3, t2)
    y3 = (_d3op.a(tv[0], t1), _d3op.a(u3, v3), _d3op.s(u3, v3)); _d3op.st += 3; _d3op.ctrl += 2
    assert y3 == tuple(sum(tv[n] * pow(_W3, n * k, P) for n in range(3)) % P for k in range(3))
    assert _d3op.add == 6 and _d3op.mul == 2 and _d3op.tot() == 18
assert Fraction(16, 3) < ODD_C[3] == Fraction(57, 10)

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
_dm257 = _OpC()
cos_hat = [(v * INV128) % P for v in _dif128(cos_t, _dm257)]
sin_hat = [(v * INV128) % P for v in _dif128([(sin_t[j] * W256_P[j]) % P for j in range(128)], _dm257)]
inv257 = inv_mod(257); two_i257 = (2 * inv257) % P; two_b_i257 = (2 * BETA * inv257) % P
cos_inv_t = [(cos_t[(-r) % 128] * two_i257) % P for r in range(128)]
sin_inv_t = [(sin_t[0] * two_b_i257) % P] + [((-sin_t[128 - r]) * two_b_i257) % P for r in range(1, 128)]
cos_inv_hat = [(v * INV128) % P for v in _dif128(cos_inv_t, _dm257)]
sin_inv_hat = [(v * INV128) % P for v in _dif128([(sin_inv_t[j] * W256_P[j]) % P for j in range(128)], _dm257)]
assert _dm257.tot() == 4868 < ROW_SETUP_ONLINE
def _rader257_fwd_m(vec, charge_2pass=False, charge_w128=False):
    op = _OpC()
    if charge_w128: op.ld += 63
    op.ld += 257
    u = [op.a(vec[ginv[j]], vec[ginv[j + 128]]) for j in range(128)]
    if charge_2pass: op.ld += 256
    v = [op.s(vec[ginv[j]], vec[ginv[j + 128]]) for j in range(128)]
    su = u[0]
    for j in range(1, 128): su = op.a(su, u[j])
    A0 = op.a(vec[0], su)
    fu = _dif128(u, op); pu = []
    for j in range(128): op.ld += 1; pu.append(op.m(fu[j], cos_hat[j]))
    Re = [op.a(vec[0], x) for x in _dit128(pu, op)]
    vt = [v[0]] + [op.m(v[j], W256_P[j]) for j in range(1, 128)]; op.ld += 127
    fv = _dif128(vt, op); pv = []
    for j in range(128): op.ld += 1; pv.append(op.m(fv[j], sin_hat[j]))
    iv = _dit128(pv, op)
    Im = [iv[0]] + [op.m(iv[j], W256I_P[j]) for j in range(1, 128)]; op.ld += 127
    op.st += 257; op.ctrl += 64
    return A0, Re, Im, op
def _rader257_inv_m(A0, Re, Im, c_hat_in, s_hat_in, charge_2pass=False, charge_w128=False, pre_doubled=False):
    op = _OpC()
    if charge_w128: op.ld += 63
    op.ld += 257; op.lc("1/257")
    sr_sum = Re[0]
    for i in range(1, 128): sr_sum = op.a(sr_sum, Re[i])
    out = [0] * 257
    out[0] = op.m(op.a(A0, sr_sum if pre_doubled else op.a(sr_sum, sr_sum)), inv257)
    A0i = op.m(A0, inv257)
    fr = _dif128(Re, op); pr = []
    for j in range(128): op.ld += 1; pr.append(op.m(fr[j], c_hat_in[j]))
    sr = _dit128(pr, op)
    if charge_2pass: op.st += 128
    vt = [Im[0]] + [op.m(Im[j], W256_P[j]) for j in range(1, 128)]; op.ld += 127
    fi = _dif128(vt, op); pi = []
    for j in range(128): op.ld += 1; pi.append(op.m(fi[j], s_hat_in[j]))
    ii = _dit128(pi, op)
    sb = [ii[0]] + [op.m(ii[j], W256I_P[j]) for j in range(1, 128)]; op.ld += 127
    if charge_2pass: op.ld += 128
    for j in range(128):
        ts = op.a(A0i, sr[j])
        out[ginv[j]] = op.s(ts, sb[j])
        out[ginv[j + 128]] = op.a(ts, sb[j])
    op.st += 257; op.ctrl += 64
    return out, op
vec257 = [(1234567 * i * i + 891011 * i + 17) % P for i in range(257)]
A0_257, _re_257, _im_257, _r257_f1 = _rader257_fwd_m(vec257)
_rec_257, _r257_i1 = _rader257_inv_m(A0_257, _re_257, _im_257, cos_inv_hat, sin_inv_hat)
_, _, _, _r257_f2 = _rader257_fwd_m(vec257, True, True)
_, _r257_i2 = _rader257_inv_m(A0_257, _re_257, _im_257, cos_inv_hat, sin_inv_hat, True, True)
assert A0_257 == sum(vec257) % P and _rec_257 == vec257
for k in range(128):
    z = fp2_pow(Z257, gpows[k]); acc = (0, 0); zp = (1, 0)
    for c in vec257: acc = fp2_add(acc, ((c * zp[0]) % P, (c * zp[1]) % P)); zp = fp2_mul(zp, z)
    assert (_re_257[k], _im_257[k]) == acc
assert _r257_f1.tot() == 6978 and _r257_i1.tot() == 6982
assert _r257_f2.tot() == 7297 <= 257 * ODD_C[257] and _r257_i2.tot() == 7301 <= 257 * ODD_C[257]
# Full F_{p^2} Rader-257 w/ 514-word _op_c2 / _op_u2 glue metering
_i2_257, _i2b_257 = inv_mod(2), inv_mod(2 * BETA)
_vp2_257 = [(_rand_mod.Random(257257 + i).randrange(P), _rand_mod.Random(514514 + i).randrange(P)) for i in range(257)]
_a0r, _rer, _imr, _fp2_f1 = _rader257_fwd_m([z[0] for z in _vp2_257], True, True)
_a0i, _rei, _imi, _fp2_f2 = _rader257_fwd_m([z[1] for z in _vp2_257], True, True)
_spec257 = [(_a0r, _a0i)] + [None] * 256; _op_c2 = _OpC(); _op_c2.lc("BETA"); _op_c2.ld += 514; _op_c2.st += 514; _op_c2.ctrl += 64
for k in range(128):
    _bbi = _op_c2.m(BETA, _imi[k]); _kp = gpows[k]; _km = (257 - _kp) % 257
    _spec257[_kp] = (_op_c2.a(_rer[k], _bbi), _op_c2.a(_imr[k], _rei[k]))
    _spec257[_km] = (_op_c2.s(_rer[k], _bbi), _op_c2.s(_rei[k], _imr[k]))
for k in range(257):
    _zk = fp2_pow(Z257, k); _acc = (0, 0); _zp = (1, 0)
    for _c in _vp2_257: _acc = fp2_add(_acc, fp2_mul(_c, _zp)); _zp = fp2_mul(_zp, _zk)
    assert _spec257[k] == _acc
_op_u2 = _OpC(); _op_u2.ld += 514; _op_u2.st += 512; _op_u2.ctrl += 64
_ur, _ui, _vr, _vi = [0] * 128, [0] * 128, [0] * 128, [0] * 128
for k in range(128):
    _kp = gpows[k]; _km = (257 - _kp) % 257
    _pr, _pi = _spec257[_kp]; _mr, _mi = _spec257[_km]
    _ur[k], _ui[k] = _op_u2.a(_pr, _mr), _op_u2.a(_pi, _mi)
    _vr[k], _vi[k] = _op_u2.s(_pi, _mi), _op_u2.s(_pr, _mr)
_op_h2 = _OpC(); _op_h2.lc("1/2"); _op_h2.lc("1/(2*BETA)"); _op_h2.ld += 384; _op_h2.st += 384
_ci_h = [_op_h2.m(v, _i2_257) for v in cos_inv_hat]
_si_h = [_op_h2.m(v, _i2_257) for v in sin_inv_hat]
_si_hb = [_op_h2.m(v, _i2b_257) for v in sin_inv_hat]
assert _op_h2.tot() == 1154 and _dm257.tot() + _op_h2.tot() == 6022 < ROW_SETUP_ONLINE
_outr257, _fp2_i1 = _rader257_inv_m(_spec257[0][0], _ur, _vr, _ci_h, _si_h, True, True, True)
_outi257, _fp2_i2 = _rader257_inv_m(_spec257[0][1], _ui, _vi, _ci_h, _si_hb, True, True, True)
assert [(_outr257[j], _outi257[j]) for j in range(257)] == _vp2_257
assert _fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot() == 16327 <= 514 * ODD_C[257]
assert _fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot() == 16202 <= 514 * ODD_C[257]

# 9. Kernel Check #4b: Metered Real-to-Hermitian Rader-43 (+64 ctrl; +22 glue bound = 26*43)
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
_op43f.lc("c3_r43"); _op43f.lc("c3_i43"); _op43f.lc("c3i_i43")
u43 = [_op43f.a(vec43[pow(g43_inv, j, q43)], vec43[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
v43 = [_op43f.s(vec43[pow(g43_inv, j, q43)], vec43[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
cv43 = _gt21_conv(u43, _gt21_pre(ck43), _op43f); _op43f.ld += 21
_v43s = [v43[j] if j % 2 == 0 else _op43f.s(0, v43[j]) for j in range(M43)]
sv43 = _gt21_conv(_v43s, _gt21_pre(sk43_neg), _op43f); _op43f.ld += 21
_su43 = u43[0]
for j in range(1, M43): _su43 = _op43f.a(_su43, u43[j])
A0_43 = _op43f.a(vec43[0], _su43)
Re43 = [_op43f.a(vec43[0], cv43[i]) for i in range(M43)]
Im43 = [(sv43[i] if i % 2 == 0 else _op43f.s(0, sv43[i])) for i in range(M43)]
_op43f.st += 43; _op43f.ctrl += 64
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
    sb = _op43i.m(BETA, sv_j); t_sum = _op43i.a(A0_43i, sr43[j])
    out43[pow(g43_inv, j, q43)] = _op43i.s(t_sum, sb); out43[pow(g43_inv, j + M43, q43)] = _op43i.a(t_sum, sb)
_op43i.st += 43; _op43i.ctrl += 64
assert out43 == vec43 and _op43f.tot() == 1069 <= 43 * ODD_C[43] and _op43i.tot() == 1096 <= 43 * ODD_C[43]
assert _op43f.tot() + 22 == 1091 <= 43 * ODD_C[43] and _op43i.tot() + 22 == 1118 <= 43 * ODD_C[43]
# Combined 43*257 = 11,051-word mixed-radix slice budget (Rader-43 = single real->Hermitian boundary; Rader-257 = 1 real DC + 21 F_{p^2} fibers)
assert 257 * _op43f.tot() <= 11051 * ODD_C[43] and 257 * _op43i.tot() <= 11051 * ODD_C[43]
assert _r257_f2.tot() + 21 * (_fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot()) == 350164 <= 11051 * ODD_C[257]
assert _r257_i2.tot() + 21 * (_fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot()) == 347543 <= 11051 * ODD_C[257]
# End-to-end 43*257 boundary check: real -> Rader-43 (boundary) -> 1 real DC + 21 F_{p^2} Rader-257 -> direct F_{p^2} DFT spot check + conjugacy + exact roundtrip
assert fp2_pow((_W3, 0), P) == (_W3, 0)  # real 3-axis commutes with Frobenius (independent (k_2, k_3) slices)
_i43_257 = pow(43, -1, 257); _i257_43 = pow(257, -1, 43)
_z43_257 = fp2_mul(fp2_pow(w43, _i257_43), fp2_pow(Z257, _i43_257)); assert fp2_pow(_z43_257, 43 * 257) == (1, 0)
_ck43p, _sk43np = _gt21_pre(ck43), _gt21_pre(sk43_neg)
_ck43ip = _gt21_pre([(ck43[(-r) % M43] * two_i43) % P for r in range(M43)])
_sk43ip = _gt21_pre(sk_inv_ker)
_op_dmy = _OpC()
_v11k = [_rng43.randrange(P) for _ in range(43 * 257)]
# Step 1: Rader-43 real->Hermitian boundary across all 257 real fibers (Good-Thomas index (257*n43 + 43*n257) mod 11051)
_h43_dc = [0] * 257; _h43_c = [[(0, 0)] * 257 for _ in range(M43)]
for _n2 in range(257):
    _fib = [_v11k[(257 * _n1 + 43 * _n2) % 11051] for _n1 in range(43)]
    _u = [(_fib[pow(g43_inv, j, q43)] + _fib[pow(g43_inv, j + M43, q43)]) % P for j in range(M43)]
    _v = [(_fib[pow(g43_inv, j, q43)] - _fib[pow(g43_inv, j + M43, q43)]) % P for j in range(M43)]
    _cv = _gt21_conv(_u, _ck43p, _op_dmy)
    _sv = _gt21_conv([_v[j] if j % 2 == 0 else (-_v[j]) % P for j in range(M43)], _sk43np, _op_dmy)
    _h43_dc[_n2] = (_fib[0] + sum(_u)) % P
    for j in range(M43):
        _im = _sv[j] if j % 2 == 0 else (-_sv[j]) % P
        _h43_c[j][_n2] = ((_fib[0] + _cv[j]) % P, _im)
# Step 2: Rader-257 on 1 real DC fiber + 21 F_{p^2} fibers (packed 1.0x storage = 11,051 F_p words)
_d0, _dre, _dim, _ = _rader257_fwd_m(_h43_dc, False, False)
_f_dc = [(_d0, 0)] + [None] * 256
for _k in range(128):
    _kp = gpows[_k]; _f_dc[_kp] = (_dre[_k], _dim[_k]); _f_dc[(257 - _kp) % 257] = fp2_conj((_dre[_k], _dim[_k]))
_f_c = []
for _j in range(M43):
    _a0r, _rer, _imr, _ = _rader257_fwd_m([z[0] for z in _h43_c[_j]], False, False)
    _a0i, _rei, _imi, _ = _rader257_fwd_m([z[1] for z in _h43_c[_j]], False, False)
    _sp = [(_a0r, _a0i)] + [None] * 256
    for _k in range(128):
        _bb = (BETA * _imi[_k]) % P; _kp = gpows[_k]; _km = (257 - _kp) % 257
        _sp[_kp] = ((_rer[_k] + _bb) % P, (_imr[_k] + _rei[_k]) % P)
        _sp[_km] = ((_rer[_k] - _bb) % P, (_rei[_k] - _imr[_k]) % P)
    _f_c.append(_sp)
# Spot-check against direct F_{p^2} DFT-11051 and verify Hermitian symmetry X[-k] == conj(X[k])
for _k43, _k257 in ((0, 0), (0, 5), (1, 0), (pow(g43, 3, 43), 7), (pow(g43, 19, 43), 251)):
    _k_crt = (257 * ((_k43 * _i257_43) % 43) + 43 * ((_k257 * _i43_257) % 257)) % 11051
    _w_k = fp2_pow(_z43_257, _k_crt); _acc = (0, 0); _wp = (1, 0)
    for _c in _v11k: _acc = fp2_add(_acc, ((_c * _wp[0]) % P, (_c * _wp[1]) % P)); _wp = fp2_mul(_wp, _w_k)
    if _k43 == 0: assert _f_dc[_k257] == _acc
    else:
        _j43 = next(i for i in range(M43) if pow(g43, i, q43) == _k43)
        assert _f_c[_j43][_k257] == _acc
        _mc = (257 * (((43 - _k43) * _i257_43) % 43) + 43 * (((257 - _k257) * _i43_257) % 257)) % 11051
        _w_m = fp2_pow(_z43_257, _mc); _acm = (0, 0); _wpm = (1, 0)
        for _c in _v11k: _acm = fp2_add(_acm, ((_c * _wpm[0]) % P, (_c * _wpm[1]) % P)); _wpm = fp2_mul(_wpm, _w_m)
        assert _acm == fp2_conj(_acc)
# Inverse Step 1 (Rader-257: 1 real + 21 F_{p^2}) -> Step 2 (Rader-43 inv) -> exact 11,051-word roundtrip
_dc_rec, _ = _rader257_inv_m(_f_dc[0][0], [_f_dc[gpows[k]][0] for k in range(128)], [_f_dc[gpows[k]][1] for k in range(128)], cos_inv_hat, sin_inv_hat)
_c_rec = []
for _j in range(M43):
    _sp = _f_c[_j]
    _ur = [(_sp[gpows[k]][0] + _sp[(257 - gpows[k]) % 257][0]) % P for k in range(128)]
    _ui = [(_sp[gpows[k]][1] + _sp[(257 - gpows[k]) % 257][1]) % P for k in range(128)]
    _vr = [(_sp[gpows[k]][1] - _sp[(257 - gpows[k]) % 257][1]) % P for k in range(128)]
    _vi = [(_sp[gpows[k]][0] - _sp[(257 - gpows[k]) % 257][0]) % P for k in range(128)]
    _or, _ = _rader257_inv_m(_sp[0][0], _ur, _vr, _ci_h, _si_h, False, False, True)
    _oi, _ = _rader257_inv_m(_sp[0][1], _ui, _vi, _ci_h, _si_hb, False, False, True)
    _c_rec.append((_or, _oi))
_v11k_rec = [0] * 11051
for _n2 in range(257):
    _a0 = _dc_rec[_n2]; _rr = [_c_rec[j][0][_n2] for j in range(M43)]; _ii = [_c_rec[j][1][_n2] for j in range(M43)]
    _sr = _gt21_conv(_rr, _ck43ip, _op_dmy)
    _si = _gt21_conv([_ii[i] if i % 2 == 0 else (-_ii[i]) % P for i in range(M43)], _sk43ip, _op_dmy)
    _a0i = (_a0 * inv43) % P
    _v11k_rec[(43 * _n2) % 11051] = ((_a0 + 2 * sum(_rr)) * inv43) % P
    for j in range(M43):
        _sb = (BETA * (_si[j] if j % 2 == 0 else (-_si[j]) % P)) % P; _ts = (_a0i + _sr[j]) % P
        _v11k_rec[(257 * pow(g43_inv, j, q43) + 43 * _n2) % 11051] = (_ts - _sb) % P
        _v11k_rec[(257 * pow(g43_inv, j + M43, q43) + 43 * _n2) % 11051] = (_ts + _sb) % P
assert _v11k_rec == _v11k

# 10. Kernel Check #4d: W_{2^33} C41 (j=41) & C48 (j=48) + bit-exact O_2 combine/uncombine (3,464 / 3,467 <= 3,598 = 7 * 514)
W32 = prim_root_fp(1 << 32); I4_32 = pow(W32, 1 << 30, P); assert (I4_32 * I4_32) % P == P - 1
G0_41 = pow(W32, pow(257, -1, 1 << 32), P); assert pow(G0_41, 257, P) == W32 and pow(G0_41, (P - 1) // 2, P) == P - 1
C41 = sqrt_fp((G0_41 * inv_mod(BETA)) % P)
assert fp2_pow((0, C41), 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C41), P) == (0, (-C41) % P)
G0_48 = pow(W32, pow(3 * 43 * 257, -1, 1 << 32), P); assert pow(G0_48, 3 * 43 * 257, P) == W32 and pow(G0_48, (P - 1) // 2, P) == P - 1
C48 = sqrt_fp((G0_48 * inv_mod(BETA)) % P)
assert fp2_pow((0, C48), 3 * 43 * 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C48), P) == (0, (-C48) % P)
def o2_combine_slice(fe_h, fo_h, sc, z_pows):
    op = _OpC(); op.lc("sc"); op.lc("BETA"); op.ld += 514 + 256
    out = [0] * 514; out[0], out[1] = fe_h[0], op.m(sc, fo_h[0])
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        cs, ds = op.m(c, sc), op.m(d, sc); zr, zi = z_pows[k]; uzr, uzi = op.m(BETA, zi), zr
        p1, p2 = op.m(cs, uzr), op.m(ds, uzi); p3 = op.m(op.a(cs, ds), op.a(uzr, uzi))
        er, ei = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        out[2 + 4 * (k - 1):2 + 4 * k] = [op.a(a, er), op.a(b, ei), op.s(a, er), op.s(b, ei)]
    op.st += 514; op.ctrl += 129
    return out, op
def o2_uncombine_slice(cb, sc_inv, z_inv_pows):
    i5 = inv_mod(BETA); op = _OpC(); op.lc("sc_inv"); op.lc("1/5"); op.lc("BETA"); op.ld += 514 + 256
    fe_h, fo_h = [0] * 257, [0] * 257
    fe_h[0], fo_h[0] = op.a(cb[0], cb[0]), op.m(op.a(cb[1], cb[1]), sc_inv)
    for k in range(1, 129):
        rp, ip, rm, im = cb[2 + 4 * (k - 1):2 + 4 * k]
        fe_h[2 * k - 1], fe_h[2 * k] = op.a(rp, rm), op.a(ip, im)
        er, ei = op.s(rp, rm), op.s(ip, im); uzir, uzii = z_inv_pows[k][1], op.m(i5, z_inv_pows[k][0])
        p1, p2 = op.m(er, uzir), op.m(ei, uzii); p3 = op.m(op.a(er, ei), op.a(uzir, uzii))
        tr, ti = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        fo_h[2 * k - 1], fo_h[2 * k] = op.m(tr, sc_inv), op.m(ti, sc_inv)
    op.st += 514; op.ctrl += 129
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
assert _opc.tot() == 3464 <= 7 * 514 and _opu.tot() == 3467 <= 7 * 514

# 11. Kernel Check #4e: Pure F_p 2D_fp X^M - gamma (gamma in {1, -1, i}) bit-exact + _OpC linear budgets (t1=158.03<=159, t2=160.00<=160, outer=182.03<=183)
def _dft_s(vec, w):
    n = len(vec)
    return [sum(vec[s] * pow(w, (r * s) % n, P) for s in range(n)) % P for r in range(n)]
def _mulmod_2d_fp(a, b, n2, B, gamma):
    M = n2 * B; w4n = prim_root_fp(4 * n2); I4 = pow(w4n, n2, P)
    g0 = 1 if gamma == 1 else (pow(w4n, 2, P) if gamma == P - 1 else w4n)
    assert pow(g0, n2, P) == gamma and (P - 1) % (4 * n2) == 0 and (P - 1) % (2 * B) == 0
    wn2, w2B = pow(w4n, 4, P), prim_root_fp(2 * B)
    inv_n2, inv_2B = inv_mod(n2), inv_mod(2 * B); wn2i, w2Bi = inv_mod(wn2), inv_mod(w2B)
    gp = [pow(g0, s, P) for s in range(n2)]; gpi = [pow(g0, P - 1 - s, P) for s in range(n2)]
    Ah = [[0] * B for _ in range(n2)]; Bh = [[0] * B for _ in range(n2)]
    for t in range(B):
        fa = _dft_s([(a[s * B + t] * gp[s]) % P for s in range(n2)], wn2)
        fb = _dft_s([(b[s * B + t] * gp[s]) % P for s in range(n2)], wn2)
        for r in range(n2): Ah[r][t], Bh[r][t] = fa[r], fb[r]
    Ch = [[0] * B for _ in range(n2)]
    for r in range(n2):
        yr = (g0 * pow(wn2, r, P)) % P
        fa, fb = _dft_s(Ah[r] + [0] * B, w2B), _dft_s(Bh[r] + [0] * B, w2B)
        cc = [(x * inv_2B) % P for x in _dft_s([(fa[k] * fb[k]) % P for k in range(2 * B)], w2Bi)]
        for t in range(B): Ch[r][t] = (cc[t] + yr * cc[t + B]) % P
    out = [0] * M
    for t in range(B):
        col = _dft_s([Ch[r][t] for r in range(n2)], wn2i)
        for s in range(n2): out[s * B + t] = (col[s] * inv_n2 * gpi[s]) % P
    return out
_r2d = _rand_mod.Random(2249)
for _n2, _B in ((8, 4), (4, 8), (6, 6)):
    _M = _n2 * _B; _I4 = pow(prim_root_fp(4 * _n2), _n2, P)
    _a = [_r2d.randrange(P) for _ in range(_M)]; _b = [_r2d.randrange(P) for _ in range(_M)]
    for _g in (1, P - 1, _I4):
        _ref = [0] * _M
        for i in range(_M):
            for j in range(_M):
                k = i + j
                if k < _M: _ref[k] = (_ref[k] + _a[i] * _b[j]) % P
                else: _ref[k - _M] = (_ref[k - _M] + _g * _a[i] * _b[j]) % P
        assert _mulmod_2d_fp(_a, _b, _n2, _B, _g) == _ref
# _OpC metering of 2D_fp t1, t2, outer (double-counting y_r fold explicitly!)
_n2m, _Bm = 8, 4; _Mm = _n2m * _Bm
_w4m = prim_root_fp(4 * _n2m); _I4m = pow(_w4m, _n2m, P); _wn2m = pow(_w4m, 4, P); _w2Bm = prim_root_fp(2 * _Bm)
_wn2mi, _w2Bmi = inv_mod(_wn2m), inv_mod(_w2Bm); _in2m, _i2Bm = inv_mod(_n2m), inv_mod(2 * _Bm)
_g0m = (1, pow(_w4m, 2, P), _w4m)
def _fwd2m(poly, g0):
    p = poly + [0] * (_Mm - len(poly)); gp = [pow(g0, s, P) for s in range(_n2m)]
    ah = [[0] * _Bm for _ in range(_n2m)]
    for t in range(_Bm):
        fa = _dft_s([(p[s * _Bm + t] * gp[s]) % P for s in range(_n2m)], _wn2m)
        for r in range(_n2m): ah[r][t] = fa[r]
    return [_dft_s(ah[r] + [0] * _Bm, _w2Bm) for r in range(_n2m)]
def _inv2m(ntt, g0, op_yr, sc):
    gpi = [pow(g0, P - 1 - s, P) for s in range(_n2m)]; ch = [[0] * _Bm for _ in range(_n2m)]
    for r in range(_n2m):
        yr = (g0 * pow(_wn2m, r, P)) % P
        cc = [(x * _i2Bm) % P for x in _dft_s(ntt[r], _w2Bmi)]
        for t in range(_Bm):
            op_yr.ld += 2; ch[r][t] = op_yr.a(cc[t], op_yr.m(yr, cc[t + _Bm])); op_yr.st += 1
    out = [0] * _Mm
    for t in range(_Bm):
        col = _dft_s([ch[r][t] for r in range(_n2m)], _wn2mi)
        for s in range(_n2m): out[s * _Bm + t] = (col[s] * _in2m * gpi[s] * sc) % P
    return out
def _pmul_p(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return o
_M1m = [[[_r2d.randrange(P) for _ in range(_Mm - 1)] for _ in range(2)] for _ in range(2)]
_M2m = [[[_r2d.randrange(P) for _ in range(_Mm - 1)] for _ in range(2)] for _ in range(2)]
_am = [_r2d.randrange(P) for _ in range(2 * _Mm - 2)]; _bm = [_r2d.randrange(P) for _ in range(2 * _Mm - 2)]
_op_t1 = _OpC(); _op_t1.lc("I4"); _op_yr1 = _OpC()
def _fold3m(p, op):
    pp = p + [0] * (2 * _Mm - len(p)); r0, r1, r2 = [0] * _Mm, [0] * _Mm, [0] * _Mm
    for k in range(_Mm):
        op.ld += 2; a0, a1 = pp[k], pp[k + _Mm]
        r0[k] = op.a(a0, a1); r1[k] = op.s(a0, a1); r2[k] = op.a(a0, op.m(_I4m, a1)); op.st += 3
    return r0, r1, r2
_af, _bf = _fold3m(_am, _op_t1), _fold3m(_bm, _op_t1); _t1r = []
for _ri, (_g0, _sc) in enumerate(zip(_g0m, (inv_mod(4), inv_mod(4), _INV2))):
    _me = [[_fwd2m(_M1m[r][c], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd2m(_af[_ri], _g0), _fwd2m(_bf[_ri], _g0)
    _o0 = [[0] * (2 * _Bm) for _ in range(_n2m)]; _o1 = [[0] * (2 * _Bm) for _ in range(_n2m)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_t1.ld += 6
            _o0[rr][tt] = _op_t1.a(_op_t1.m(_me[0][0][rr][tt], _ae[rr][tt]), _op_t1.m(_me[0][1][rr][tt], _be[rr][tt]))
            _o1[rr][tt] = _op_t1.a(_op_t1.m(_me[1][0][rr][tt], _ae[rr][tt]), _op_t1.m(_me[1][1][rr][tt], _be[rr][tt]))
            _op_t1.st += 2
    _t1r.append((_inv2m(_o0, _g0, _op_yr1, _sc), _inv2m(_o1, _g0, _op_yr1, _sc)))
_t1g = []
for _pi in range(2):
    r0, r1, r2 = _t1r[0][_pi], _t1r[1][_pi], _t1r[2][_pi]; o = [0] * (3 * _Mm)
    for k in range(_Mm):
        _op_t1.ld += 3; s = _op_t1.a(r0[k], r1[k]); c1 = _op_t1.s(r0[k], r1[k]); o1 = _op_t1.a(c1, c1)
        d = _op_t1.s(r2[k], _op_t1.m(_I4m, c1)); o[k] = _op_t1.a(s, d); o[_Mm + k] = o1; o[2 * _Mm + k] = _op_t1.s(s, d); _op_t1.st += 3
    _t1g.append(o)
    _p0, _p1 = _pmul_p(_M1m[_pi][0], _am), _pmul_p(_M1m[_pi][1], _bm)
    assert o == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * _Mm)]
_op_ov = _OpC(); _prev = [_r2d.randrange(P) for _ in range(3 * _Mm)]
for _pi in range(2):
    for k in range(3 * _Mm): _op_ov.ld += 2; _ = _op_ov.a(_prev[k], _t1g[_pi][k]); _op_ov.st += 1
assert _op_t1.tot() + _op_yr1.tot() <= T1_LIN_2D * _Mm
assert _op_t1.tot() + _op_yr1.tot() + _op_ov.tot() <= OUT_LIN_2D * _Mm
_op_t2 = _OpC(); _op_yr2 = _OpC(); _t2r = []
for _g0 in _g0m[:2]:
    _m1e = [[_fwd2m(_M1m[r][c], _g0) for c in range(2)] for r in range(2)]
    _m2e = [[_fwd2m(_M2m[r][c], _g0) for c in range(2)] for r in range(2)]
    _oe = [[[[0] * (2 * _Bm) for _ in range(_n2m)] for _ in range(2)] for _ in range(2)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_t2.ld += 8
            for r in range(2):
                for c in range(2):
                    _oe[r][c][rr][tt] = _op_t2.a(_op_t2.m(_m2e[r][0][rr][tt], _m1e[0][c][rr][tt]), _op_t2.m(_m2e[r][1][rr][tt], _m1e[1][c][rr][tt]))
            _op_t2.st += 4
    _t2r.append([[_inv2m(_oe[r][c], _g0, _op_yr2, _INV2) for c in range(2)] for r in range(2)])
for r in range(2):
    for c in range(2):
        _o2 = [0] * (2 * _Mm)
        for k in range(_Mm):
            _op_t2.ld += 2; _o2[k] = _op_t2.a(_t2r[0][r][c][k], _t2r[1][r][c][k]); _o2[_Mm + k] = _op_t2.s(_t2r[0][r][c][k], _t2r[1][r][c][k]); _op_t2.st += 2
        _pa, _pb = _pmul_p(_M2m[r][0], _M1m[0][c]), _pmul_p(_M2m[r][1], _M1m[1][c])
        assert _o2 == [((_pa[k] if k < len(_pa) else 0) + (_pb[k] if k < len(_pb) else 0)) % P for k in range(2 * _Mm)]
assert _op_t2.tot() + _op_yr2.tot() <= T2_LIN_2D * _Mm

# 12. Kernel Check #5: Metered sparse r3 (all 6 patterns) + GT 7/12 V^H D V end-to-end w/ online 5x5 V_inv (Lx=3,072 & Lx=12,288 w/ M_act%128==0)
_w3_gt = _W3; _w3_gt2 = (_w3_gt * _w3_gt) % P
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
_rng_gt = _rand_mod.Random(8796)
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
for _a2, _Kin, _step_chk in ((10, 800, 23), (12, 3000, 89)):
    _Lx = 3 << _a2; _unit = 1 << (_a2 - 2); _mk = 7; _Mact = _mk * _unit; _nd = 5; _Q = 12
    assert _Mact >= 2 * _Kin - 1 and (_a2 < 12 or _Mact % 64 == 0)
    _wL = prim_root_fp(_Lx); _wQ = pow(_wL, _unit, P); _wu = pow(_wL, _Q, P); _iu = inv_mod(_unit)
    _Vd = [[pow(_wQ, ((_mk + i) * (_mk + q)) % _Q, P) for i in range(_nd)] for q in range(_nd)]
    _Vdi = _gauss_inv(_Vd)
    for i in range(_nd):
        for j in range(_nd): assert sum(_Vd[i][k] * _Vdi[k][j] for k in range(_nd)) % P == (1 if i == j else 0)
    _x = [_rng_gt.randrange(P) for _ in range(_Kin)]
    _ht = [_rng_gt.randrange(P) for _ in range(2 * _Kin - 1)]
    _hp = _ht + [0] * (_Lx - len(_ht))
    _Hh = _fft_gt(_hp, _wL, False)
    _rhs = [[0] * _nd for _ in range(_unit)]
    for q in range(_nd):
        _idq = _fft_p2_gt([_Hh[(_mk + q) + _Q * j] for j in range(_unit)], inv_mod(_wu))
        for s in range(_unit): _rhs[s][q] = (-(_idq[s] * _iu) * pow(_wL, (-s * (_mk + q)) % _Lx, P)) % P
    _cf = list(_hp)
    for s in range(_unit):
        for i in range(_nd): _cf[(_mk + i) * _unit + s] = sum(_Vdi[i][q] * _rhs[s][q] for q in range(_nd)) % P
    assert _cf[:2 * _Kin - 1] == _ht
    _iL = inv_mod(_Lx); _Dbr = [(v * _iL) % P for v in _fft_gt(_cf, _wL, False)]
    assert sum(1 for k in range(_Lx) if (k % _Q) >= _mk and _Dbr[k] == 0) == _nd * _unit
    _Xh = _fft_gt(_x + [0] * (_Lx - _Kin), _wL, False)
    _Yh = [(_Xh[k] * _Dbr[k]) % P if (k % _Q) < _mk else 0 for k in range(_Lx)]
    _yg = _fft_gt(_Yh, inv_mod(_wL), False)
    for r in range(0, _Kin, _step_chk):
        assert _yg[r + _Kin - 1] == sum(_x[j] * _ht[r - j + _Kin - 1] for j in range(_Kin)) % P

# 13. Kernel Check #7/#8/#9/#12: Step-1 C2N, nonvanishing + f_D_r19, ABORT guard, OpMeter, F-COST-LOADS(19)=146 parity vs verifier/poseidon.py
def poly_divmod_p(num, den):
    a = list(num); d = len(den) - 1; iv = inv_mod(den[d]); q = [0] * max(0, len(a) - d)
    for i in range(len(a) - 1, d - 1, -1):
        c = (a[i] * iv) % P; q[i - d] = c
        for j in range(d + 1): a[i - d + j] = (a[i - d + j] - c * den[j]) % P
    return q, a[:d]
def poly_eval_p(poly, x):
    acc = 0
    for c in reversed(poly): acc = (acc * x + c) % P
    return acc
pts_o1 = [pow(prim_root_fp(12), i, P) for i in range(12)]; M1_toy = [1]
for y in pts_o1: M1_toy = _pmul_p(M1_toy, [(-y) % P, 1])
g_toy = [(73 * i * i + 19 * i + 5) % P for i in range(10)] + [1]
q0_toy, M1_star = poly_divmod_p(M1_toy, g_toy)
qv_toy, R0_star = poly_divmod_p([0] * 4 + M1_star, g_toy)
_, R0_ref = poly_divmod_p([0] * 4 + M1_toy, g_toy)
assert R0_star == R0_ref
for y in pts_o1:
    assert poly_eval_p(R0_ref, y) == (-((pow(y, 4, P) * poly_eval_p(q0_toy, y) + poly_eval_p(qv_toy, y)) % P) * poly_eval_p(g_toy, y)) % P

def _checked_euclid_guard(a, b, max_deg_h=64, t_max=512):
    ops = 0
    while b and not (len(b) == 1 and b[0] == 0):
        if ops >= t_max: return "ABORT", ops
        q, r = poly_divmod_p(a, b)
        while len(q) > 1 and q[-1] == 0: q.pop()
        while len(r) > 1 and r[-1] == 0: r.pop()
        ops += 1
        if (len(q) - 1) > 1: return "ABORT", ops
        a, b = b, r
    return ("ABORT", ops) if (len(a) - 1) > max_deg_h else ("OK", ops)
assert _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1]) == ("ABORT", 1)
assert _checked_euclid_guard([1] + [0] * 64 + [1], [0]) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1], t_max=0) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1])[0] == "OK"

if str(Path.cwd()) not in _sys_mod.path:
    _repo_root = next((anc for anc in [Path.cwd(), *Path.cwd().parents]
                   if (anc / "verifier" / "poseidon.py").is_file()), None)
if _repo_root is not None: _sys_mod.path.insert(0, str(_repo_root))
from verifier.poseidon import digest as _ref_digest_fn
_MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
_RC_R_HEX = [
['0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303', '0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b', '0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8'],
['0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2', '0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3', '0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8'],
['0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead', '0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274', '0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9'],
['0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea', '0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec', '0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94'],
['0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af', '0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5', '0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f'],
['0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b', '0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721', '0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca'],
['0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e', '0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c', '0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd'],
['0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca', '0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5', '0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e'],
['0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d', '0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566', '0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b'],
['0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c', '0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2', '0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac'],
['0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df', '0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8', '0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20'],
['0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6', '0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982', '0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3'],
['0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3', '0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df', '0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1'],
['0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe', '0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608', '0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3'],
['0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2', '0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0', '0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73'],
['0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4', '0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622', '0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d'],
['0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd', '0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172', '0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307'],
['0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63', '0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1', '0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c'],
['0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a', '0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd', '0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4'],
['0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86', '0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15', '0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62'],
['0x171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a', '0x12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5', '0x3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79'],
['0x10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30', '0x9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918', '0x352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea'],
['0x58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8', '0x232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904', '0x201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213'],
['0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae', '0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29', '0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65'],
['0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7', '0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f', '0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390'],
['0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15', '0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7', '0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958'],
['0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5', '0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7', '0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852']]
_MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
_RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
def _mv(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def _mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def _i2(B):
    iv = inv_mod((B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P)
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]
_c0, _c1 = _RC[0], _RC[1]; _C0 = pow((1 << 65) + _c0[2], 5, P)
_A0, _B0 = [_MDS[j][0] for j in range(3)], [_MDS[j][1] for j in range(3)]
_K0 = [(_MDS[j][2] * _C0 + _c1[j]) % P for j in range(3)]
_id0 = inv_mod((_A0[1] * _B0[2] - _A0[2] * _B0[1]) % P)
_U0 = ((-_K0[1]) * _B0[2] - (-_K0[2]) * _B0[1]) * _id0 % P
_V0 = (_A0[1] * (-_K0[2]) - _A0[2] * (-_K0[1])) * _id0 % P
_du, _dv = _B0[0] % P, (-_A0[0]) % P
_stc = _mv(_MDS, [pow((_A0[0] * _U0 + _B0[0] * _V0 + _K0[0]) % P, 5, P), 0, 0])
_stw = _mv(_MDS, [0, pow((_A0[1] * _du + _B0[1] * _dv) % P, 5, P), pow((_A0[2] * _du + _B0[2] * _dv) % P, 5, P)])
_hom = list(_stw)
for _ix in range(2, 4 + R + 4):
    _hom = [pow(x, 5, P) for x in _hom] if (_ix < 4 or _ix >= 4 + R) else [pow(_hom[0], 5, P), 0, 0]
    _hom = _mv(_MDS, _hom)
assert _hom[0] != 0; assert _hom[0] == 0x372bbd630869483fcfd7626b66e661fb5fbb64cebe675474f430286799f8a5cc
assert (pow(P - 1, (31 * M_DEG) % 2, P) * pow((D_DEG * _hom[0]) % P, 1 << 31, P)) % P != 0
_rcp0, _car = [], [0, 0, 0]
for _idx in range(4, 4 + R):
    _rc = [(_RC[_idx][j] + _car[j]) % P for j in range(3)]
    _rcp0.append(_rc[0]); _car = _mv(_MDS, [0, _rc[1], _rc[2]])
_rc60e = [(_RC[4 + R][j] + _car[j]) % P for j in range(3)]
_Mc, _sp = [list(rr) for rr in _MDS], [None] * R
for _k in range(R - 1, -1, -1):
    _Mh = [[_Mc[1][1], _Mc[1][2]], [_Mc[2][1], _Mc[2][2]]]; _Mhi = _i2(_Mh)
    _sp[_k] = (_Mc[0][0], (_Mc[0][1] * _Mhi[0][0] + _Mc[0][2] * _Mhi[1][0]) % P, (_Mc[0][1] * _Mhi[0][1] + _Mc[0][2] * _Mhi[1][1]) % P, _Mc[1][0], _Mc[2][0])
    _Mc = _mm([[1, 0, 0], [0, _Mh[0][0], _Mh[0][1]], [0, _Mh[1][0], _Mh[1][1]]], _MDS)
_Me = _Mc; _s0 = [1]
for _k in range(R): _s0.append((_sp[_k][0] * pow(_s0[-1], 5, P)) % P)
_s1, _s2 = (_s0[1] * inv_mod(_sp[0][1])) % P, (_s0[1] * inv_mod(_sp[0][2])) % P
_spsc = [((_rcp0[k] * inv_mod(_s0[k])) % P, (_sp[k][1] * _s1 * inv_mod(_s0[k + 1])) % P, (_sp[k][2] * _s2 * inv_mod(_s0[k + 1])) % P, (_sp[k][3] * pow(_s0[k], 5, P) * inv_mod(_s1)) % P, (_sp[k][4] * pow(_s0[k], 5, P) * inv_mod(_s2)) % P) for k in range(R)]
_ise = [inv_mod(_s0[0]), inv_mod(_s1), inv_mod(_s2)]
_Mes = [[(_ise[i] * _Me[i][j]) % P for j in range(3)] for i in range(3)]
_sex = [_s0[R], _s1, _s2]
_rc60s = [(_rc60e[j] * inv_mod(_sex[j])) % P for j in range(3)]
_M60s = [[(_MDS[i][j] * pow(_sex[j], 5, P)) % P for j in range(3)] for i in range(3)]
_r2c = [((_stc[j] + _RC[2][j]) * inv_mod(_stw[j])) % P for j in range(3)]
_M2s = [[(_MDS[i][j] * pow(_stw[j], 5, P)) % P for j in range(3)] for i in range(3)]
def _pull(M, rcn, Mn):
    d = [M[i][0] for i in range(3)]
    return [[(M[i][j] * inv_mod(d[i])) % P for j in range(3)] for i in range(3)], [(rcn[i] * inv_mod(d[i])) % P for i in range(3)], [[(Mn[rr][j] * pow(d[j], 5, P)) % P for j in range(3)] for rr in range(3)]
_M2p, _rc3p, _Mep = _pull(_M2s, _RC[3], _Mes)
_M60p, _rc61p, _M61s = _pull(_M60s, _RC[4 + R + 1], _MDS)
_M61p, _rc62p, _M62s = _pull(_M61s, _RC[4 + R + 2], _MDS)
_M62p, _rc63p, _M63s = _pull(_M62s, _RC[4 + R + 3], _MDS)
_OS = _M63s[0][0]; _o1p, _o2p = (_M63s[0][1] * inv_mod(_OS)) % P, (_M63s[0][2] * inv_mod(_OS)) % P
assert _OS == 0x181180931ca189eb14c6142a02dd0d5246c4d0da38286c1eeaf085358d4767fe
def _eval_L_counted(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3
        return (x4 * x) % P
    def col1(M, t):
        nonlocal adds, muls, lds
        lds += 6; muls += 6; adds += 6
        return [(t[0] + M[i][1] * t[1] + M[i][2] * t[2]) % P for i in range(3)]
    lds += 3; s = col1(_M2p, [p5((W + _r2c[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + _rc3p[j]) % P) for j in range(3)]; adds += 3
    lds += 9; muls += 9; adds += 6
    s = [(_Mep[i][0] * s[0] + _Mep[i][1] * s[1] + _Mep[i][2] * s[2]) % P for i in range(3)]
    for k, (ck, w0, w1, v0, v1) in enumerate(_spsc):
        lds += 3; adds += 1; t = p5((s[0] + ck) % P)
        if k == 0: assert w0 == 1 and w1 == 1; y0n = (t + s[1] + s[2]) % P; adds += 2
        else: y0n = (t + w0 * s[1] + w1 * s[2]) % P; lds += 2; muls += 2; adds += 2
        s = [y0n, (v0 * t + s[1]) % P, (v1 * t + s[2]) % P]; muls += 2; adds += 2
    for rc_r, M_r in ((_rc60s, _M60p), (_rc61p, _M61p), (_rc62p, _M62p)):
        lds += 3; s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + _rc63p[j]) % P) for j in range(3)]; adds += 3
    lds += 2; muls += 2; adds += 2
    return (s[0] + _o1p * s[1] + _o2p * s[2]) % P, adds, muls, lds
_rng_l = _rand_mod.Random(22002026)
for _ in range(200):
    _W = _rng_l.randrange(P); _vL, _na, _nm, _nl = _eval_L_counted(_W); _tau = pow(_W, INV5, P)
    _msg = ((pow((_U0 + _du * _tau) % P, INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv * _tau) % P, INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(_ref_digest_fn(_msg, R), "little")
assert (_na, _nm, _nl) == (145, 220, 146) and _na + _nm == 365 == L_OPS  # exact r=19 operation count
_L_lits = (
    list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
    + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
    + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc63p) + [_o1p, _o2p]
)
assert len(_L_lits) == L_LOADS == 146 and all(x not in (0, 1) for x in _L_lits); print('L_DISTINCT', len(set(_L_lits)))

# 14. Kernel Check #13: Recursive 3-row hgcd3 fixed-arity pair smoke check + register caps
_i4_h = prim_root_fp(4)
def _ptrim_h(a):
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _pdeg_h(a):
    a = _ptrim_h(a)
    return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
def _padd_h(a, b): return _ptrim_h([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def _pmul_h(u, v): return _ptrim_h(_pmul_p(u, v))
def _pdiv_h(a, b):
    a, b = _ptrim_h(a[:]), _ptrim_h(b[:]); db = len(b) - 1; ib = inv_mod(b[-1]); q = [0] * max(1, len(a) - db)
    while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
        da = len(a) - 1; c = (a[-1] * ib) % P; q[da - db] = c; off = da - db
        for i in range(db + 1): a[off + i] = (a[off + i] - c * b[i]) % P
        _ptrim_h(a)
    return _ptrim_h(q), _ptrim_h(a)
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
    r0, r1, r2 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1), _mulmod_h(a, b, M, _i4_h); o = [0] * (3 * M)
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
            q, rem = _pdiv_h(r0, r1); nq = [(-x) % P for x in q]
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
    q, rem = _pdiv_h(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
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
        if _pdeg_h(_ca) <= 16 or _pdeg_h(_cb) <= 4: _, _rem = _pdiv_h(_ca, _cb); _ca, _cb = _cb, _rem
        else:
            _, _ca, _cb = _hgcd3_h(_ca, _cb, _pdeg_h(_ca), _bo)
            if _pdeg_h(_cb) >= 0: _, _rem = _pdiv_h(_ca, _cb); _ca, _cb = _cb, _rem
    assert [(x * inv_mod(_ca[-1])) % P for x in _ca] == _cg and len(_bo["tree_shapes"]) >= 2
    for _g, _cm in _BATCH_MIN.items(): assert _bo[_g] and min(_bo[_g]) >= _cm >= 2
    _bsum[_dt] = {g: (len(_bo[g]), min(_bo[g]), max(_bo[g])) for g in _BATCH_MIN}

assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 96 + 31 + 2 + 1 + 90 + 8 == 228 <= 256  # GT 89/96 Pass 0 (all 45 twist/step pairs resident)
assert 192 + 34 + 1 + 2 == 229 <= 256           # r3-ob64 + e2_til + 2 temps
assert 64 + 64 + 31 + 1 == 160 <= 256           # ob64m: x + resident D + shared tw + one temp
assert 128 + 127 + 1 == 256 <= 256              # col_pass_ops k=7 streamed (Q, VCNT, 2D r-tile) or cnt=1
assert 2 * 128 + 127 + 1 == 384 > 256           # k=7, cnt>=2 simultaneous forbidden
assert 146 + 15 <= 256                          # eval_L_r19 resident bound
print(f"CLAIM_SYNC_OK={_claim_file.name}")
print(f"GT89_96_SPARSITY=OK M_ACT_G={M_ACT_G} M_ACT_X={M_ACT_X} V5_INV=OK")
print(f"RADER257_1P=({_r257_f1.tot()},{_r257_i1.tot()}) RADER257_2P=({_r257_f2.tot()},{_r257_i2.tot()}) RADER257_FP2=({_fp2_f1.tot()+_fp2_f2.tot()+_op_c2.tot()},{_fp2_i1.tot()+_fp2_i2.tot()+_op_u2.tot()}) RADER43=({_op43f.tot()},{_op43i.tot()})")
print(f"2D_FP_LIN=t1:{(_op_t1.tot()+_op_yr1.tot())/_Mm:.2f}<=159,t2:{(_op_t2.tot()+_op_yr2.tot())/_Mm:.2f}<=160,out:{(_op_t1.tot()+_op_yr1.tot()+_op_ov.tot())/_Mm:.2f}<=183")
print(f"ARENA_PEAK={D_PEAK} HEADROOM={POOL_CAP-D_PEAK} ({(POOL_CAP-D_PEAK)/POOL_CAP:.4%}) OUT_PK={OUT_PK} EV={D_EV} SLAB_USED={slab_used} ({slab_used/SLAB_D:.2%})")
print(f"BATCH_MEASURED_124={_bsum[124]}")
print(f"ALL CHECKS PASSED (r=19 R16): N_MAX={N_MAX:,}, L_LOADS={L_LOADS}, t={t_raw:.7f}<{T_CLAIM}, mem={m_raw:.7f}<{M_CLAIM}, norm={NORM_CLAIM}, p_succ>0.39199, cnt1_k7={t_cnt1_k7+m_raw-20+Decimal('0.0017'):.5f}, cnt1_k6={t_cnt1_k6+m_raw-20+Decimal('0.0017'):.5f}")
```
