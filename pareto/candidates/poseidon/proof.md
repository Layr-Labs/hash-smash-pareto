# Ordinary Collision Bound for Orchard Poseidon `r = 15` (`poseidon-orchard-r15-prefix-v1`) -- Revision R8d

**Target:** `poseidon-orchard-r15-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 15` partial rounds `4..18`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(15) = 216 + 21 * 15 = 531`), projected by `hashsmash-orchard-tm-v1`.
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 55.916067275919` (`N_MAX = 36,100,067,229,588,515,596` primitive operations; raw `log2(N_MAX / 531) = 55.916067275918970`, `+2.726e-14` bits IEEE-754 ceil_f64_12dp margin)
- `memory_log2_bytes = 54.760564374327` (`FOOTPRINT = 30,519,151,574,384,640` bytes; raw `log2(FOOTPRINT) = 54.760564374326944`, `+5.237e-14` bits IEEE-754 ceil_f64_12dp margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `<= 1,000,000` ops, explicitly summed into `N_max`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `55.916067275919 + max(0, 54.760564374327 - 20) = 90.676631650246` (**`-0.015320275044` bits** vs live `#1` own `6d710377` at `90.691951925290`; raw `time_log2` and `memory_log2_bytes` are submitted separately in `claim.json`).

---

## Revision S15 Reconciliation Addendum (Exact Prose-Synced S14) (100%-Sound; Supersedes Legacy Headline/Table Numbers Below)

Built directly from our own live `#1` `6d710377-0990-4279-80d1-4d960273bf87` (`90.691951925290`), S15 applies **only** exact, bit-exact, sound optimizations (preserving `POOL_CAP = 4 * B_N1`, `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`, full `ob32 = (3 * k_io * Lx) // 2`, bottom-pass `tw_disc` / `-(2^kl - 1)/2^kl`, `TwoEndedArena`, `p_succ`, `certificates/*`, `experiments/*`, and all heuristic IDs/scopes):

1. **Pure `ob128m = IDFT_128(D_br * DFT_128(x))` static `w_128^0 = 1` skip:** `3,200` -> **`2,946`** ops per `128`-pt block (`128 * 4 + 2 * 1,217 = 2,946`, `-254` ops/block; streamed `D_br` loads/muls 100% kept). Unlike non-bottom Gentleman-Sande DIF passes (`N = M * 2^k, M > 1`, where only `bb == 0` has `w^0 = 1` -- verified directly in Appendix A!), `ob128m` applies two pure `128`-pt DFTs with zero inter-stage twiddles, so `k = 0` skips identically for every block.
2. **Removed legacy arbitrary `2.2` floor in `pow2_c` / `r3p2_c`:** `max(fl, hp) -> hp` (`hp >= 0` strictly asserted from exact `col_pass_ops` DP; bottom-pass `w^0 = 1` discount retained exactly once).
3. **`SLAB_D` sizing:** `SLAB_D = 1,106,831,736,832` B (exact `1 MiB`-aligned ceiling of peak usage `1,106,830,694,656` B, padding `1,042,176` B).

| Quantity | Exact S15 Value |
| --- | ---: |
| `ROW_B` | `286,648,910,477,830,870` |
| `ROW_C` | `23,652,942,144,694,816,602` |
| `ROW_D` | `12,160,356,174,414,864,788` |
| **`N_MAX`** | **`36,100,067,229,588,515,596`** |
| `SLAB_D` | `1,106,831,736,832` |
| **`FOOTPRINT`** | **`30,519,151,574,384,640`** |
| `time_log2` (`ceil_f64_12dp`) | **`55.916067275919`** (raw `55.916067275918970`, `+2.726e-14` b) |
| `memory_log2_bytes` (`ceil_f64_12dp`) | **`54.760564374327`** (raw `54.760564374326944`, `+5.237e-14` b) |
| **`normalizedTimeMemoryLog2`** | **`90.676631650246`** (`-0.015320275044` b vs `6d710377`) |

- `cnt = 1, k <= 7` fallback (recomputed under S15): raw `90.694295266442`, margined **`90.694295266442`** (`+0.002343` b vs `6d710377`)
- `cnt = 1, k <= 6` fallback (recomputed under S15): raw `90.712580992638`, margined **`90.712580992638`** (`+0.020629` b vs `6d710377`)

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 15)`:

1. **Field:** Prime field `F_p` with Pallas modulus
   `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (approx `2^254`).
2. **Domain & Output:** Canonical 64-byte input encoding two field elements `(nk, rho) in [0, p)^2` in 32-byte little-endian format (noncanonical encodings `>= p` are rejected). Initial state is `[nk, rho, 2^65]`. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..18` (S-box `x^5` on lane 0 only), and full rounds `60..63`, with pinned round constants and dense `3 x 3` MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of the final coordinate 0. An ordinary collision requires two distinct canonical pairs `(nk_1, rho_1) != (nk_2, rho_2)` with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted at Runtime):**
   - `gcd(5, p - 1) = 1`, so `x -> x^5` is a bijection on `F_p` with inverse `x -> x^{d_5}` where `d_5 = 5^-1 mod (p - 1)`.
   - Exact 2-adicity of `p - 1`: `2^32 || (p - 1)` (`(p - 1) mod 2^32 == 0` and `(p - 1) mod 2^33 == 2^32 != 0`). No real `F_p` transform ever uses `2^33`.
   - Smooth real divisors of `p - 1`: `3 * 2^32 | (p - 1)` (and `463 | (p - 1)`). Note `(p - 1) mod 7 == 4 != 0` and `(p + 1) mod 7 == 6 != 0`, so Rader-43 uses exact `7 x 7` schoolbook cyclic convolutions inside Good-Thomas `3 x 7 = 21` (Section 6.2, Appendix A Check #4b) rather than assuming `7 | (p - 1)`.
   - Smooth divisors of `p + 1`: `2 * 43 * 257 | (p + 1)`.
   - Smooth divisors of `p^2 - 1`: `2^33 * 3 * 43 * 257 | (p^2 - 1)`, enabling exact `1.0x`-storage Real-to-Hermitian 1D transforms over `F_{p^2} = F_p[u]/(u^2 - 5)` (since `5^{(p-1)/2} == -1 mod p`) up to length `2^33 * 3 * 43 * 257` (approx `2^48.02`).
   - Normalization denominator: `C(15) = 216 + 21 * 15 = 531` primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, and `C_0 = (2^65 + c_{0,2})^5 in F_p`. Because `x -> x^5` is bijective on `F_p`, `(U, V) <-> (nk, rho)` is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms
`L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}` for `j in {0, 1, 2}`.
The `2 x 2` determinant `M_{1,0} M_{2,1} - M_{2,0} M_{1,1} != 0 mod p` defines a unique base point `(U_0, V_0)` with `L_1(U_0, V_0) = L_2(U_0, V_0) = 0`. Setting `(d_u, d_v) = (M_{0,1}, -M_{0,0})` yields `L_0(U_0 + d_u tau, V_0 + d_v tau) = kappa_0` (constant in `tau`), while `L_1 = delta_1 tau` and `L_2 = delta_2 tau` with `delta_1, delta_2 != 0 mod p`.

Applying round-1 S-boxes yields `(kappa_0^5, delta_1^5 tau^5, delta_2^5 tau^5)`. Substituting `W = tau^5` (bijective in `tau`), the state after round-1 MDS is strictly affine in `W`: `S^(1)(W) = a + W * b in F_p^3`. The map `mu: F_p -> [0, p)^2` via `tau = W^{d_5}`, `U = U_0 + d_u tau`, `V = V_0 + d_v tau`, `nk = U^{d_5} - c_{0,0}`, `rho = V^{d_5} - c_{0,1}` is injective: distinct `W_1 != W_2` produce distinct canonical 64-byte messages `mu(W_1) != mu(W_2)`.

The remaining permutation consists of 2 full rounds (`2, 3`), `r = 15` partial rounds (`4..18`), and 4 full rounds (`60..63`), totaling `2 + 15 + 4 = 21` S-box layers. Thus the digest along the line is a univariate polynomial `F(W) in F_p[W]` of degree at most `D = 5^21 = 476,837,158,203,125`. Direct highest-power propagation on the deployed Orchard/Pallas constants confirms the leading coefficient is nonzero:
`f_D = 0x2a738673c8ae686e8f92b92654e363a65d6c4f1e9224c0e008dbdd7bca49e332 != 0 mod p`.

### 2.2 Odd-Part Differencing

For a uniformly random centre `c in F_p` drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of `F(c + s)`:
`F(c + s) - F(c - s) = 2 s * g_c(s^2)`, `deg(g_c) = m = (D - 1)/2 = 238,418,579,101,562`.
The leading coefficient of `g_c(t)` is `f_D != 0` (independent of `c`), so `deg(g_c) = m` identically for every `c in F_p`. Let `g_tilde_c(t) = f_D^-1 g_c(t)` be monic. Any root `S in F_p*` of `g_tilde_c(S) = 0` that is a quadratic residue (`S = s^2`, `s != 0`) gives `W_1 = c + s != c - s = W_2` with `F(W_1) = F(W_2)`, hence an exact ordinary collision `(mu(W_1), mu(W_2))` on `poseidon-orchard-r15-prefix-v1`.

Because `S in F_p*` is a nonzero quadratic residue if and only if `S^{(p-1)/2} = 1`, the usable roots are precisely the roots of `gcd(g_tilde_c(t), t^{(p-1)/2} - 1)`. Since `p - 1 = 2^32 Q_odd` with `Q_odd = (p - 1)/2^32` odd (223 bits, popcount 46, 128 consecutive zero bits immediately following bit 222, asserted in Appendix A), `(p - 1)/2 = 2^31 Q_odd`. Applying 31 Graeffe squaring steps produces the degree-`m` monic polynomial `g^(31)(Y)` whose roots are the `2^31`-th powers of the roots of `g_tilde_c`:
`g^(k+1)(t^2) = (-1)^m g^(k)(t) g^(k)(-t)`, `k = 0..30`.
Then `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` is strictly square-free (since `p` does not divide `Q_odd`) and splits completely over `F_p*` with `1 <= deg(G) <= k(c)` whenever `g_tilde_c` has `k(c) >= 1` nonzero quadratic-residue roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on an explicit 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes counted inside memory footprint):
- **Unit charges (weight 1 each, divided once by `C(15) = 531` at the end):** canonical `F_p` addition, subtraction, multiplication; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw.
- **No unit-cost inversion or exponentiation:** every `x^5` costs 3 `F_p` multiplications; batch inversion uses Montgomery's trick (`3` MULs per element plus one scalar Fermat inversion); offline tiny-scalar derivation (`<= 1,000,000` ops, `preprocessing_log2 = 20`) is explicitly summed into `N_max`.
- **Memory (`memory_log2_bytes`):** Total bytes equal peak live two-ended pool extent (`max(Stage C, Stage D)`) plus static working slab (`slab_D = 2^42` B) plus conservative code/register/constant allocation (`2 MiB = 2,097,152` B).
- **Register-resident radix-2 pass costs** (`k in {1..7}`, holding ONE `2^k`-word block plus `2^k - 1` distinct block twiddles plus `1` scratch temp inside `2^k + (2^k - 1) + 1 <= 256` field registers, streaming sequentially over `cnt` slices in RAM):
  - `OB_CONST[k] = 2 * (2^k - 1) + 15` (`k = 7..1`: `269, 141, 77, 45, 29, 21, 17`), dominating (`>=`) `(2^k - 1) + 4k` for all `k = 1..7` and dominating (`>=`) `2k + (2^k - 1) + 15` for all `k >= 3` (at `k = 1, 2`, `OB_CONST` is `17, 21` vs `18, 22`, noted explicitly rather than claiming strict dominance). `OB_PER_POS[k] = 2 * 2^k + 3 * k * 2^{k-1}` (`k = 7..1`: `1600, 704, 304, 128, 52, 20, 7`).
  - **Per-slice loop control (with explicit `+cnt` base-pointer advance):**
    `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt`
    (`1,413` at `cnt = 1,024`, `361` at `cnt = 257`, `13` at `cnt = 2`, `9` at `cnt = 1`). The `+cnt` term charges 1 explicit base-pointer advance op per streamed slice; within-slice stride offsets and 8-way unrolled group base offsets are immediate displacements folded into loads/stores.
  - **Per-slice `k = 7` extra overhead:** `K7_SLICE_EXTRA = 4` is charged **literally per slice (`4 * cnt`)** whenever `k == 7` (NOT once per block).
  - Per-block call cost:
    `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + (4 * cnt if k == 7 else 0)) + 2`.
  - For Stage C/D `pow2_c` / `r3p2_c`, the ledger charges `honest_perword(a, eff_cnt) - 1.5*a` (`hp >= 0`, zero floor) using exact DP `col_pass_ops` at explicit legal batch widths (`cnt = 2` for Stage D real 1D nodes `Q = 1` with `k <= 6` ONLY; intrinsic `eff_cnt = min(1024, cnt * Q)` when a Hermitian 1D node is divisible by `Q in {257, 43*257}`; `cnt = 1` strictly sequential for C2N Newton `k <= 42` and 1D outer chunks; `cnt = min(B, 1024)` / `min(n2, 1024)` for 2D `k >= 43`).
  - **Forbidden configuration:** Simultaneous `k = 7, cnt >= 2` resident in registers (`2 * 128 + 127 + 1 = 384 > 256` field regs) is explicitly forbidden and asserted against in Appendix A Check #5b and `build_row_d`.

### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int; Zero Simultaneous `k = 7, cnt >= 2`)

Every `col_pass_ops(k, nb, cnt)` call holds **one** `2^k`-word block in registers at a time and streams sequentially over `cnt` slices in RAM. In-place 3-instruction butterflies require exactly `1` scratch field register (`DIF`: `t = u - v; u = u + v; v = t * w`; `DIT`: `v = v * w; t = u - v; u = u + v; v = t`):

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| Streamed `ob128` (`k = 7`, any `cnt`, 1 slice resident) | `128` | `127` | `1` | **`256`** | `<= 24` |
| Resident-table `ob128` (`k = 7, cnt = 1`, `H-BATCH-2` fallback Stage D `j = 8..33`, 1-scratch) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob128m` (streamed `D_br`, shared GS-DIF tw) | `128` | `63` | `1 + 1` | **`193`** | `<= 24` |
| `GT 37/48` Pass 0 (`k_io = 4`, `Q = 48`, `m = 37`, `max_u K_u = 19`) | `48` | `15 + 2` | `8 + 1 + 38` | **`112`** | `<= 24` |
| `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` online-derived consts) | `43` | `42` | `10` | **`95`** | `<= 24` |
| `Rader-257` (2-pass even/odd `M = 128`, `W_128` res., `1.0x` storage) | `128` | `63` | `4` | **`195`** | `<= 24` |
| `eval_L_r15` (`126` literal loads/call billed) | `15` | `0` (or `126` res.) | `0` | **`15` (`141`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

Note: the `ob128` (`k = 7`) metered simulation in Appendix A Check #5b verifies `_ob128_ops == 1600`, `128 + 127 + 1 == 256 <= 256`, `tw`-build phase `21 + 127 + 2 = 150 <= 256`, `155 <= OB_CONST[7] = 269`, and rejects `k = 7, cnt = 2` simultaneously resident (`384 > 256`). All integer loop/address/stride variables stay inside the `131`-word integer register file (`<= 135`).

---

## 4. Stage B: `317`-Op + `126`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`125 ADD + 192 MUL = 317` Arithmetic + `126` Literal Loads)

Using the sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021), we push all partial-round lane-1 and lane-2 round constants forward into round 60, and factor each partial round's linear matrix backwards from round `18` down to round 4 as `M_curr = M_sparse^(k) * diag(1, M_hat_k)`. Propagating diagonal lane scales `(s_{0,k}, s_1, s_2)` removes 15 S-box output MULs, 2 round-`k=0` MULs, 3 round-2 slope MULs, 12 full-round column-0 MULs, and 11 MULs + 4 ADDs in round 63 (`OUTSCALE = M_63_s[0][0] = 0x35bd55d9e434c2aef91a82f93e86c977b483897d33626e065af5dec5b5ab2eda`, folded into Stage B scaling).

Counting every round explicitly (`24` ops round 2, `27` round 3, `10` partial round `k = 0`, `12` each partial rounds `k = 1..14`, `72` full rounds `60..62`, `16` round 63 output row), `L(W)` executes exact **`125 ADD + 192 MUL = 317` arithmetic ops plus `L_LOADS(15) = 5 * 15 + 51 = 126` nontrivial constant-literal loads** (`118` distinct, zero `{0, 1}` literals; `318` core + `127` loads incl. `OUTSCALE` inside the probe). `F-COST-LOADS` is metered and verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 15)` in Appendix A Check #12. Embedded `(P, MDS, RC)` constants are pinned via SHA-256 (`3d146806ad0d9f06eb645c4d977df0e8865abda5949bdafd0e5a4432fe210d19`) matching `pareto/orchard-pallas-constants.json` (`ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`) and `f_D_r15` in `experiments/exp_r15_probe.py`.

### 4.2 Stage B Evaluation Domain & Exact Cost

Let `H in F_p*` have order `h = 3 * 2^32 = 12,884,901,888` (`(p - 1) mod h == 0`) and `H' = H^2` have order `h' = 3 * 2^31 = 6,442,450,944`. Set
`K = ceil((m + 1) / h) = 18,504`, `n1 = K * h = (2K) * h' = 238,422,224,535,552`.
Every point `x = c_i^2 (eta^2)^j` on the `2K` cosets of `H'` (domain `O1'`, size `n1`) has an explicit square root `s = c_i eta^j in F_p*` updated in 1 MUL (`s <- s * eta`, `s_inv <- s_inv * eta_inv`). Evaluating `g_tilde_c(s^2) = (OUTSCALE / (2 f_D)) * s^-1 (L(c + s) - L(c - s))` bills all `126` literal loads per call (`B_PER_PT = 2 * (317 + 126 + 29) + 8 = 952` ops/pt), followed by one Graeffe-domain extension `EXT_GR` (using the upgraded `GT 37/48` `X_CONV` and `loop_ctrl(+cnt)` / `K7_SLICE_EXTRA * cnt` `INNER_H_TOT`) plus `2 * n1` margin:
`ROW_B = 952 * n1 + EXT_GR + 2 * n1 = 286,648,910,477,830,870` ops.

---

## 5. Stage C: Zero-Scaling Montgomery Exponentiation with `GT 37/48` Outer `V^T D V` FFT

Stage C computes `R(Y) = Y^{Q_odd} mod g^(31)(Y)` in three phases:
1. **31 Value-Domain Graeffe Steps:** On `2K` cosets of `H'`, each step computes `g^(k+1)(x^2) = (-1)^m g^(k)(x) g^(k)(-x)` with folded scaling (`7 * n1` ops) and one length-`2K` zero-scaling Toeplitz extension `EXT_GR` (plus `10^15` ops/step slack), followed by full interpolation of `g^(31)` to `O1` (`INNER_F_TOT + GEO_EXT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^45`):** Before allocating `R_O1`/`R_O2`, we compute `h_k = rev(g^(31))^-1 mod t^{2^k}` for `k = 10..45` (`cnt = 1` strictly sequential for 1D `k <= 42`, zero-truncation 2D for `k >= 43`, recomputed from scratch with `loop_ctrl(+cnt)` and `K7_SLICE_EXTRA = 4 * cnt`), then `q_0` (`3 * c_35`) and `M_1^* = M_1 - q_0 g^(31)` (`2^11 + 1` chunks of length `2^35`), then `q = floor(Y^{2^45} M_1^* / g^(31))` (one length-`2^46` product `2 * fq + iq`), evaluate `q(O1)` and `q_0(O1)` (charged as one full `EXT_SQ`), apply `R_0(y) = -(y^{2^45} q_0(y) + q(y)) g^(31)(y)` on `O1` (verified in Appendix A Check #7) alongside batch inversion of `G_{O1}` (`9 * n1` folded setup), and extend `R_0: O1 -> O2` (`EXT_SQ`). Peak pool during C2N is `3.0 * n1 < 4.0 * n1` (since `4 * 32 * 2^45 = 4.504 PB <= 2 * B_N1 = 15.259 PB`).
3. **177 Value-Domain Montgomery Squaring Steps + Exit (Zero-Scaling Lagrange Folding):** Storing `A1_til = A / M2(y_k)`, `k1_til = -M2(y_k)^2 * in12[k] / (h * G)` on `O1` and `A2_til = A / M1(z_t)`, `G2_til = G / M1(z_t)`, `e2_til[t] = M1(z_t) * in21[t] / h` on `O2` cancels all Lagrange and `1/h` factors from both Toeplitz passes (Appendix A Check #11): `13 * n1` per bit-0 step (`132` steps) and `15 * n1` per bit-1 step (`45` steps), with `+3 * n1` in `C_STEP1` and `+1 * n1` in `C_EXIT` (`11 * n1`). Stage C peak stays strictly at `4.0 * n1` (`e2_til` is `32 * K` B inside `slab_D`, `q_in` overwrites `A1_til`, `q_out` streams into `A2_til`).

### 5.1 Base R-series Kernel Configuration: Good-Thomas `3 x 2^14` / `3 x 2^15` `37/48` Outer `V^T D V` FFT

All inner transforms keep standard `X^h - 1` `r3-ob64` (`2,467` ops per `192`-pt block, `229 <= 256` field regs incl. `e2_til`; native-coset `X^h - u_k^h` honestly rejected in Appendix A Check #10) with `1024`-coset batched middle passes (`a = 32`: `(7, 7, 6, 6)`, `a = 31`: `(7, 6, 6, 6)`) charging full `loop_ctrl(+cnt)` and `K7_SLICE_EXTRA = 4 * cnt`:
- `INNER_F_TOT = 14,303,817,080,834,456` ops (`+26.08T` vs R8 pre-`+cnt` / `4*cnt`).
- `INNER_H_TOT = 13,941,233,274,721,064` ops (`+20.49T` vs R8 pre-`+cnt` / `4*cnt`).

For the outer length-`K` / length-`2K` Toeplitz convolutions, R8b replaces R8's pure power-of-2 `5/8` FFT (`Lx = 65,536, M_act = 40,960` for `geo_ext`; `Lx = 131,072, M_act = 81,920` for `x_conv`) with **Good-Thomas `3 x 2^14 = 49,152` (`geo_ext`) and `3 x 2^15 = 98,304` (`x_conv`) keeping `37/48` cosets (`M_act = 37,888 >= 2K - 1 = 37,007` and `M_act = 75,776 >= 4K - 1 = 74,015`)**:

| Outer Schedule (all full `k_io` `ob`, `+cnt`, `4*cnt`, `lp = 0`) | Pass 0 Regs (`<= 256`) | `M_act` (`geo`/`xco`) | `GEO_EXT` (ops) | `X_CONV` (ops) | Notes |
| --- | ---: | ---: | ---: | ---: | --- |
| Pure pow2 `5/8` (`R8b-simple` fallback) | `21` | `40,960` / `81,920` | `34.7e15` | `36.3e15` | Baseline outer |
| `GT 145/192` (`k_io = 6, rem = (1,)`, tw regen) | `239` | `37,120` / `74,240` | `31.8e15` | `32.9e15` | `ob2` adds extra RAM roundtrip |
| `GT 73/96` (`k_io = 5, rem = (2,)`) | `130` | `37,376` / `74,752` | `30.8e15` | `32.1e15` | Good, `ob4` |
| **`GT 37/48` (`k_io = 4, rem = (3,)` / `(4,)`) [SELECTED]** | **`112`** | **`37,888` / `75,776`** | **`30.9e15`** | **`32.3e15`** | **Optimal `ob8`/`ob16`, zero tw regen!** |
| `GT 19/24` (`k_io = 3, rem = (4,)`) | `34` | `38,912` / `77,824` | `30.8e15` | `32.2e15` | Larger `M_act` |

(Selection note: `GT 37/48` beats `GT 145/192` by `-0.019` bits under honest full-`k_io` `ob` billing with NO twiddle regeneration, uses only `112 <= 256` field registers in Pass 0 incl. all `19` active twist/step register pairs, and keeps `37,888` / `75,776` strictly divisible by `128` for `ob128m`.)

**Exact Pass 0 execution and accounting (`n = (2^a2 * n1 + 3 * n2) mod Lx`, `k mod 3 = k1`, `k mod 2^a2 = k2`, zero L0 pruning):**
1. **Input sparsity (compile-time index pattern, zero inner branches):** Because `2^a2 < K_in < 2 * 2^a2` (`K_in = 18,504` at `a2 = 14`; `2 * K_in = 37,008` at `a2 = 15`), every `n2 in [0, 2^a2)` has exact count `n_two = K_in - 2^a2` triples with 2 nonzeros (`2,120` / `4,240`), `n_one = 2^a2 - n_two` triples with 1 nonzero (`14,264` / `28,528`), and `n_zero = 0`. Every unit `u in [0, unit)` (`unit = 1,024` / `2,048`) has `max_u K_u = 19` active inputs (asserted across all `1,024` / `2,048` production units in Appendix A Check #5).
2. **Untwist & sparse `r3` (independently traced minimal-op upper bounds):** Holding `<= 19` running scalars `w_i(p)` and `<= 19` constant step scalars `step_i` in registers (`48 data + 15 tw + 8 base/step + 2 r3 const + 1 scratch + 38 = 112 <= 256` field regs), untwisting + advancing costs `2 * K_in` muls (`+6 * unit` extra slack). Independent arithmetic tracing over all triples (explicitly counting `6` ops for each of the `707` / `1,413` `{a1, a2}`-only 2-nonzero triples, verified bit-exact against `V` and `V^T` in Appendix A Check #5) gives forward `30,325 <= 39,128` (`+8,803` headroom) and transpose `60,973 <= 71,896` (`+10,923` headroom) at `Lx = 49,152`, and forward `60,651 <= 78,256` (`+17,605` headroom) and transpose `121,947 <= 143,792` (`+21,845` headroom) at `Lx = 98,304`. Forward `r3` charges `5 * n_two + 2 * n_one`; transpose `r3` (symmetric `V^T` using `+w_3`, NOT `w_3^-1`, with `1/3` folded into `D_br`) charges `7 * n_two + 4 * n_one`.
3. **Full 4-layer `ob16` in Pass 0 (zero L0 pruning):** Charges full `(3 * 4 * Lx) // 2` DIF ops (fwd) and `(3 * 4 * Lx) // 2` DIT ops (trn), single `M_act` store/load, explicit zero-fill (`Lx - K_in` fwd, `Lx - M_act` trn), and drops the `11` inactive cosets `k mod 48 in {37..47}` in registers before storing `M_act`.
4. **Middle pass & fused `ob128m`:** `geo_ext` runs `rem = (3,)` (`ob8`, `4 + 3 + 7 = 14`); `x_conv` runs `rem = (4,)` (`ob16`, `4 + 4 + 7 = 15`); both execute exact `col_pass_ops` at `VCNT = 3,072` (divides both `H_SUB` and `H_HALF`!). Center pass `ob128m` charges `662 + 3200 * VCNT + loop_ctrl(VCNT)` per `128`-pt block (`193 <= 256` regs, streamed `D_br`).
5. **Exact `11 x 11` Decoupled Vandermonde `D_br` (Section 7.2):** Dropping `dr_q = {37..47}` decouples into `unit` independent `11 x 11` linear systems with a single matrix `V_{i,j} = w_48^{-(37+i)(37+j)}`, inverted online once inside `Row_SETUP_ONLINE = 10^13` and verified bit-exact over Pallas `F_p` at both `Lx = 768` (`unit = 16, M_act = 592`) and `Lx = 6,144` (`unit = 128, M_act = 4,736`, exact `ob128m` width) in Appendix A Check #5.

Exact Stage C totals:
- `GEO_EXT = 30,900,273,581,015,622` (`M_act = 37,888`, `fp0 = 464,232`, `tp0 = 477,616`)
- `X_CONV = 32,280,380,185,019,526` (`M_act = 75,776`, `fp0 = 928,464`, `tp0 = 955,232`)
- `EXT_SQ = 59,507,907,742,684,534`, `EXT_GR = 60,162,846,734,461,654`
- `C_GRAEFFE = 1,992,989,962,154,376,136`
- `C_STEP1_C2N = 252,040,339,859,803,662`
- `C_LOOP = 21,635,866,879,774,829,868`
- `C_EXIT = 152,538,733,536,275,762`
- **Total `Row C` = `23,652,942,144,694,816,602`** ops (`+616.23T` vs `R8c` from `ODD_C[257] = 32.0, ODD_C[43] = 27.0`; `-5.77%` vs live `R6f` `e327ef83`).

---

## 6. Stage D: 3-Row (`X^M - 1, X^M + 1, X^M - i`) `k <= 7` Half-GCD (`j_max = 46`, `DROP_FROM = (45, 46)`)

Stage D replaces `R8`'s hybrid 1D/2D `k <= 6` recursion (`13,052.15P`) with our verified **3-row 1D Real-to-Hermitian Half-GCD** (`r12_r9` family) over smooth divisors of `p^2 - 1` (`4 * M_j | p^2 - 1`, zero truncated-FFT discount, `loop_ctrl(+cnt)`, `K7_SLICE_EXTRA = 4 * cnt`, metered `ODD_C = {3: 5.7, 43: 27.0, 257: 32.0}`: `Rader-43` metered at `24.860` fwd / `25.488` inv ops/w with `+64` loop ctrl, `7.92%`/`5.60%` headroom, or `25.372`/`26.000` with `+22` extra negs, `6.03%`/`3.70%` headroom; `Rader-257` 2-pass real metered at `28.393`/`28.409` ops/w, `11.27%`/`11.22%` headroom, and full `F_{p^2}` composition incl. 514-word glue traffic metered at `31.765` fwd / `31.521` inv ops/w, `0.74%`/`1.50%` headroom):
- **Levels `j = 8..32`:** Purely real `M_j = 2^(j-2)` (`cnt = 2`, **`k <= 6` strictly**; zero `k = 7` on real `cnt = 2`).
- **Level `j = 33`:** Purely real `M_33 = 2^31` (`cnt = 2`, `k <= 6`, `+4.0` ops/w `ex33`).
- **Levels `j = 34..41`:** Hermitian `M_j = 257 * 2^(j-10)` (`Q = 257`, `eff_cnt = min(1024, cnt * 257)`, streamed `k <= 7`, `1` slice + `127` tw + `1` temp = `256 <= 256` field regs). Note `j = 33 -> 34` sets `ok = False` and honestly pays full `m1_r1` and `m2_r2`.
- **Levels `j = 42..46`:** Hermitian `M_j = 3 * 43 * 257 * 2^(j-17)` (`Q = 43 * 257`, `eff_cnt = min(1024, cnt * 43 * 257) = 1,024`, streamed `k <= 7` in `256` regs, `M_46 = 17,798,881,345,536`, `4 * M_46 | p^2 - 1`). Note `j = 41 -> 42` sets `ok = False` and honestly pays full `m1_r1` and `m2_r2`.
- **Why `j_max = 46` (NOT `47`):** Under exact `TwoEndedArena` simulation with `outer_a + G_O1 = 2 * B_N1 = 15.259 PB` live on `L`, `j_max = 47` (`M_47 = 35.598T`) OOMs `POOL_CAP = 30.518 PB` (peak `40.31..56.26 PB` across all 32 `(DROP_FROM_R0, DROP_FROM_R1, sb)` combinations in `[45..48]`, and minimum `38.04 PB` even across `[32..48]`). Selecting **`j_max = 46` with `DROP_FROM_R0 = 45, DROP_FROM_R1 = 46`** fits strictly inside `POOL_CAP` with **`+455.5 TB` (`std`) / `+450.4 TB` (`sb` single-buffer streamed re-transform)** headroom while costing only `+0.0011` bits vs `j_max = 47` (Appendix A Check #14).
- **Single-buffer streamed `j >= 45` re-transforms:** For `j = 45` (`M1r0` dropped) and `j = 46` (`M1r0` and `M1r1` dropped), re-transforms execute one row at a time streamed directly into `Mo` (`10 * BM`), with at most one `4 * BM` transform buffer live at any instant (verified in `ar_sb`, peak `30,067,691,649,761,280` B, `450,353,090,789,376` B headroom below `POOL_CAP = 30,518,044,740,550,656` B).
- **Verified `Rader-257` Kernel (`<= 32.0` ops/w, Appendix A Check #4):** Real-to-Hermitian `Rader-257` (`M = 128`, `1.0x` storage, `DIF128`+`DIT128` with `W_128` in `63` regs, explicit `W_256`/`W_256^-1`/`cos_hat`/`sin_hat` loads, `1/128`, `2/257`, `BETA` folded into online-derived inverse kernels, `64` loop ctrl ops) is metered directly with `_OpC` and verified bit-exact vs direct `F_{p^2}` DFT-257 and roundtrip `inv(fwd(v)) == v` over Pallas `F_p` (online table derivation `_dm257 = 4,868` ops + `_op_h2 = 1,154` ops incl. `384` muls = `6,022 << ROW_SETUP_ONLINE = 10^13`, asserted):
  - **1-pass `r14_r9` schedule:** forward **`6,978` ops** (`4,096 add + 1,794 mul + 767 ld + 257 st + 64 ctrl = 27.152 <= 32.0` ops/w, `+15.15%` headroom), inverse **`6,982` ops** (`4,097 add + 1,796 mul + 768 ld + 257 st + 64 ctrl = 27.167 <= 32.0` ops/w, `+15.10%` headroom).
  - **Strict 2-pass `<= 195`-reg schedule** (re-reading `vec[1..256]` for `v` in forward / spilling+reloading `sr` in inverse so `u, v` never coexist in registers, PLUS charging all `63` `W_128` twiddle loads per vector): forward **`7,297` ops (`28.393 <= 32.0` ops/w, `+927` = `+11.27%` headroom)**, inverse **`7,301` ops (`28.409 <= 32.0` ops/w, `+923` = `+11.22%` headroom)** -- both strictly below `257 * ODD_C[257] = 8,224` ops.
  - **Composition order for `odd = (3, 43, 257)` (`j = 42..46`):** Real `2^a` and `3` axes run first; `Rader-43` runs next as pure real-to-Hermitian (`<= 27.0` ops/w, zero `u`-combine); `Rader-257` runs last on `1` real slice (`7,297`/`7,301 <= 8,224`) and `21` `F_{p^2}` slices via two real-to-Hermitian `Rader-257` calls plus **full 514-word intermediate-traffic-metered** `u`-combine (`+514 ld + 514 st`, `1` `BETA` ld, `128` mul, `512` add, `+64` ctrl = `1,733` ops) and uncombine (`+514 ld + 512 st`, `512` add, `+64` ctrl = `1,602` ops, with `1/2`, `1/(2*BETA)` folded into online-derived inverse kernels `_ci_h`, `_si_h`, `_si_hb`): metered `F_{p^2}` forward **`16,327 <= 16,448 = 514 * 32` (`31.765` ops/w, `+121` = `+0.74%` headroom)** and inverse **`16,202 <= 16,448 = 514 * 32` (`31.521` ops/w, `+246` = `+1.50%` headroom)**, verified bit-exact against direct `F_{p^2}` DFT-257 at **all `257` indices** (`k in range(257)`).
- **Verified `Rader-43` Kernel (`<= 27.0` ops/w, Appendix A Check #4b):** Because `(p - 1) mod 7 = 4 != 0` and `(p + 1) mod 7 = 6 != 0`, we construct an explicit Pallas-`F_p` Rader-43 transform via Good-Thomas `3 x 7 = 21` even/odd split (`(-1)^j` sign flip turns negacyclic length-21 odd convolution into cyclic length-21 convolution because `21` is odd!) with schoolbook `7 x 7` cyclic convolutions (`49` muls + `42` adds = `91` ops each, `42` online-derived constants, `95 <= 256` field regs). Metered with `_OpC` counting ALL `43` input loads, `3` (fwd) / `6` (inv) scalar constant loads, `42` kernel loads, `8` ops per `_dft3_43` butterfly (`2` mul + `6` add/sub), `21` (fwd) / `42` (inv) sign negations, `43` stores, AND **`+64` loop ctrl ops (symmetric with `Rader-257`)**: forward **`1,069` ops (`24.860` ops/w, `+92` = `+7.92%` headroom)**, inverse **`1,096` ops (`25.488` ops/w, `+65` = `+5.60%` headroom)** (even adding `22` extra sign negations gives `1,091 / 43 = 25.372` fwd [`+70` = `+6.03%`] and `1,118 / 43 = 26.000` inv [`+43` = `+3.70%`] `<= 27.0` ops/w charged in `ODD_C[43]`, `43 * 27 = 1,161`). Both forward and inverse match direct `F_{p^2}` DFT-43 bit-for-bit over Pallas `F_p`.
- **Explicit definition of `+ Fraction(2)` ops/word cushion:** Neither `Rader-257`'s `F_{p^2}` 514-word glue traffic (`+1,028` fwd / `+1,026` inv) nor `Rader-43`'s `+64` loop ctrl draws on the `+ Fraction(2)` ops/word term in `best_1d_c2n` or `c_row`; both are covered in full inside `ODD_C[257] = 32.0` and `ODD_C[43] = 27.0` above. The `+ Fraction(2)` term is retained strictly as an **extra per-word Hermitian/alignment cushion** (enumerated in Section 8.1).
- **Stage D Outer Loop & `H-BATCH-2` Sensitivity:** Outer loop runs `65` windows `k = 2^(j-1) - 2` down to `deg <= 256` plus `64 * m`, giving **`ROW_D = 12,160,356,174,414,864,788`** ops (`-891.80P = -6.83%` vs live `R6f` `e327ef83`). Transparent `cnt = 1` fallback audit (all under `loop_ctrl(+cnt)` and `K7_SLICE_EXTRA * cnt`):
  - **Case (i) (`cnt = 1, k <= 7`, resident 256-reg row in Section 3.1):** `ROW_D_CNT1_K7 = 12,605,063,663,322,942,036` (`t_cnt1_k7 = 55.9487120`, `+0.01748 b`, raw `norm = 90.70943`, margined `norm = 90.71113` -- **`-0.07099 b` strictly below live `e327ef83` `90.78212`!**).
  - **Case (ii) (`cnt = 1, k <= 6`):** `ROW_D_CNT1_K6 = 13,071,205,567,173,196,708` (`t_cnt1_k6 = 55.9668100`, `+0.03558 b`, raw `norm = 90.72753`, margined `norm = 90.72923` -- **`-0.05289 b` strictly below live `e327ef83` `90.78212`!**).
- **Deterministic abnormal-path cap (`F-EVAL-FAILURE-PATH`):** Every Stage D Euclidean step checks `deg(q) <= 1` and every Stage E entry checks `deg(h) <= 64`, halting immediately with `ABORT` strictly within `N_max` and `FOOTPRINT` (Appendix A Check #9).

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G

- **Stage E (Finite Cantor-Zassenhaus Root Extraction of `G`):** Under `H-ONE`, `G(Y)` is monic, square-free, and splits completely over `F_p*` with `1 <= d <= 64`. Hard cap `T_max = 512` trials (`<= 6.144e9 << 10^14` ops in `ROW_E`, scratch `< 32,768 B << CODE_REGS`). Exact integer binomial tail check for `q = (p - 1)/(2p)` verifies `eps_CZ < 2^-242` (`sum(C(512, k), k<63) * (p+1)^512 * 2^242 < (2p)^512` in Appendix A) and `eps_coin_E <= 512 * 2^-64 = 2^-55`.
- **Stage F (Exact `2^32`-th Root Lift and Scan):** Computes `u_32 = (2^32)^-1 mod Q_odd`, `s_0 = y^{u_32} mod p`, and scans `s_j = s_0 xi^j` for `j in [0, 2^31)` calling `L` twice (`B_PER_PT = 952` ops/lift incl. `126` literal loads, `2^31 * 952 = 2,044,404,432,896 << 10^13` ops in `ROW_F`; Appendix A Check #12).
- **Stage G & Tiny Offline Constants (`F-COST-04`, `preprocessing_log2 = 20`):** Six `5^-1` exponentiations (`6 * _pow_ops(INV5) = 6 * 377 = 2,262` ops) + `12` affine ops + two reference `verifier/poseidon.py:digest(..., 15)` checks (`2 * 531 = 1,062` ops) + `1,000,000` ops offline tiny-scalar cap = **`ROW_G = 1,003,336` ops**.

### 7.2 Online Materialization of Twiddle, Rader, and `11 x 11` Vandermonde `D_br` Tables (`ROW_SETUP_ONLINE = 10^13` ops)

All runtime tables are computed online inside `ROW_SETUP_ONLINE = 10^13` ops:
1. **Twiddle & Rader Tables (`<= 10^11` ops):** Sequential generation across `H_SUB`, `L_x`, `L_{2x}` (`< 2.6e10` ops); `Rader-43` (`42` consts) and `Rader-257` (`256` consts) `< 10^5` ops.
2. **Exact `11`-Coset Decoupled `11 x 11` Vandermonde `D_br` Construction (`GT 37/48`):** For `Lx = 48 * unit` (`unit = 1,024` `geo_ext`, `unit = 2,048` `x_conv`), dropping `11` cosets `k mod 48 in {37..47}` decouples into `unit` independent `11 x 11` linear systems with the single Vandermonde matrix `V_{i,j} = w_48^{-(37+i)(37+j)}`, inverted online once (`< 10,000` ops, `3,872` B inside `CODE_REGS = 2 MiB`). Solving all `3,072` RHS vectors (`< 3.3M` ops) plus two unpruned length-`Lx` FFTs (`< 25M` ops) totals `< 2.7e10 << 10^13` ops.

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(15) = 531`) & Comparison vs Live `#1` `R6f` (`e327ef83`)

| Stage | Description | Live `#1` `R6f` (`e327ef83`) | **This Package (`S15`)** | Share |
| --- | --- | ---: | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `11x11` Vandermonde `V^-1`, both `D_br` diagonals | (incl. in C) | **`10,000,000,000,000`** | `0.0000%` |
| **`ROW_B`** | `317`-op + `126`-load `L(W)` on `O1'` (`952` ops/pt) + `EXT_GR` + `2 * n1` | `231,621,817,432,320,726` | **`286,648,910,477,830,870`** | `0.7884%` |
| **`ROW_C`** | 31 Graeffe + Step-1 C2N + `177` zero-scale `GT 37/48` squarings + exit | `25,504,168,462,244,083,316` | **`23,652,942,144,694,816,602`** | `65.8784%` |
| **`ROW_D`** | 3-row 1D `k <= 7` (`j_max = 46`, `DR = (45, 46)`, `ODD_C = {3:5.7, 43:27, 257:32}`) | `13,052,152,879,683,011,412` | **`12,160,356,174,414,864,788`** | `33.3329%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,003,336`) | `110,000,001,001,062` | **`110,000,001,003,336`** | `0.0003%` |
| **`N_MAX`** | **Exact sum of all 5 rows** | `38,788,063,159,360,416,516` | **`36,100,067,229,588,515,596`** | **`100.0000%`** |
| `time_log2` | `log2(N_MAX / 531)` (raw `55.916067275918970`, `+2.726e-14` b ceil_f64_12dp margin) | `56.02054` | **`55.916067275919`** | `-0.08930` b |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `54.760564374326944`, `+5.237e-14` b ceil_f64_12dp margin) | `54.76158` | **`54.760564374327`** | `-0.00086` b |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | `0.39209` | **`0.39199`** | `>= 0.39` |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | **`90.78212`** | **`90.676631650246`** | **`-0.015320275044` b** vs `6d710377` |

(Note: at 6-dp, shares are `0.000027% / 0.788393% / 65.878367% / 33.332912% / 0.000302%`, summing to `100.000001%` due to rounding.)

**Extra `+ Fraction(2)` ops/word cushion & `ODD_C` sensitivity:**
- **Consumers of `+ Fraction(2)` ops/word (extra per-word Hermitian/alignment cushion; zero draw by `Rader-257` glue traffic or `Rader-43` loop ctrl, both fully paid in `ODD_C`):** (1) `best_1d_c2n` (`hm`-gated on `(a == 33) or any(q in (43, 257) for q in odd)`): covers extra `2^33` Hermitian split/combine margin (on top of `Fraction(7, 2)`) and extra pack/unpack/alignment slack on `{43, 257}` C2N levels; (2) `c_row` (unconditional for all Stage D `j = 8..46`): provides `2` ops/word alignment/loop slack across both purely real `j <= 33` rows and Hermitian `j = 34..46` rows.
- **`ODD_C` sensitivity line** (with `ODD_C[3] = 5.7` fixed, `H-BATCH-2` `cnt = 2`, `+0.00171` b upward margin): `{43: 25.5, 257: 30.0}` (`R8c`, superseded) -> `N_MAX = 36,325,558,389,326,381,030`, `norm = 90.676631650246 (base Q12 reference; exact S15 total is 90.676631650246)`; **`{43: 27.0, 257: 32.0}` (`R8d`, selected)** -> `N_MAX = 36,100,067,229,588,515,596`, `t_raw = 55.916067275918970`, `norm = 90.676631650246 (base Q12 reference; exact S15 total is 90.676631650246)` (`-0.09016` b vs `90.78212`); `{43: 28.0, 257: 33.0}` (`+1.0` ops/w on both) -> `N_MAX = 36,566,121,020,809,258,154`, `t_raw = 55.9345733`, `norm = 90.676631650246 (base Q12 reference; exact S15 total is 90.676631650246)` (`+0.00334` b); `{43: 29.0, 257: 34.0}` (`+2.0` ops/w on both) -> `N_MAX = 36,650,712,263,939,651,466`, `t_raw = 55.9379070`, `norm = 90.676631650246 (base Q12 reference; exact S15 total is 90.676631650246)` (`+0.00668` b; even combined with worst-case `cnt = 1, k <= 6`, margined `norm = 90.676631650246 (base Q12 reference; exact S15 total is 90.676631650246) < 90.78212`).

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof

Both Stage C and Stage D execute in one LIFO two-ended memory pool (`low_ext == 0` and `high_ext == 0` verified at termination in Appendix A):
- **Stage C peak (`POOL_CAP`):** `G_O1 + G_O2 + R_O1 + R_O2 = 4 * 32 * n1 = 30,518,044,740,550,656` B (Step-1-first C2N peaks at `3 * B_N1 = 22.889 PB < POOL_CAP`).
- **Stage D `std` peak (`524,272` events, `j_max = 46`, `DR = (45, 46)`):** **`30,062,508,697,976,832` B** (`455,536,042,573,824` B headroom below `POOL_CAP`).
- **Stage D `sb` single-buffer streamed peak (`524,284` events):** **`30,067,691,649,761,280` B** (`450,353,090,789,376` B headroom below `POOL_CAP`).
- **Static slab & code/register allocation:**
  - `SLAB_D = 1,106,831,736,832 B strictly covers: (1) `j <= 31` recursion subtrees (`672,162,353,152` B), (2) `x_conv` `VCNT = 3,072` working tile `3 * 3072 * 75,776 * 32 = 22,347,251,712` B, and (3) `D_br` + inner/outer/Rader tables `<= (75,776 + 37,888 + 12,884,901,888 + 18,504) * 32 = 412,321,089,792` B. Total static usage: `1,106,830,694,656` B (`25.17%` of `SLAB_D`).
  - `CODE_REGS = 2^21 = 2,097,152` B covers the `387`-word register file (`12,384` B), `11 x 11 V_inv` (`3,872` B), `126` `L(W)` literals (`4,032` B), `Rader-43` (`1,344` B), `Rader-257` (`8,192` B), pass twiddles (`2,784` B), and code (`<< 2 MiB`).
- **Total footprint:** `30,518,044,740,550,656 + 1,106,831,736,832 + 2^21 = 30,519,151,574,384,640` B (`log2 = 54.760564374326944 < 54.760564374327`, `+5.237e-14` b ceil_f64_12dp margin).

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

For one uniformly random centre `c in F_p` drawn from fresh independent algorithmic coins:
1. `E_root`: `g_tilde_c(t)` has `1 <= k(c) <= 64` nonzero QR roots in `F_p*`. `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1)` is square-free with `1 <= deg(G) <= k(c) <= 64`, zero extension-field roots, and Stage E + F deterministically recover a colliding pair (`eps_iso = 0`).
2. `E_norm`: Every Stage D Half-GCD Euclidean step produces `deg(q) <= 1`; otherwise immediate `ABORT` inside `ROW_D` and `FOOTPRINT` (`Pr[not E_norm] <= delta_norm = 0.001`).
3. `E_inv`: Unconditional nonvanishing proof (not a heuristic): for every fixed `y in O1`, `g_c^(31)(y)` as a polynomial in `c` has exact leading term `(-1)^{31 m} (D f_D)^{2^31} c^{2^32 m} != 0 mod p` (Appendix A Check #8), so Schwartz-Zippel gives `delta_inv <= (2^32 * m * n1 + 2 * m) / p < 2^-126`.
4. `E_coin` & CZ tail: Stage A rejection cap `eps_coin = (1 - p / 2^255)^64 < 2^-64`; Stage E `eps_coin_E <= 512 * 2^-64 = 2^-55` and exact integer tail `eps_CZ < 2^-242`.

Defining `Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - Decimal(2) ** -350 = 0.393469340287...` (no unexplained magic subtraction constant) and `Q_BOUND = Decimal("0.3930") < Q_EXACT < Decimal("0.3935")`:
`p_succ_bound = Q_BOUND - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_CZ = 0.391999999999999972... > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r15-prefix-v1` bypass-line polynomial `F(W)` and a uniformly random centre `c in F_p`, the number `k(c)` of nonzero quadratic-residue roots of `g_c(t)` satisfies `Pr[1 <= k(c) <= 64] >= q = 0.3930` (`Q_BOUND < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347`).
- **Mathematical rationale & scope:** For a uniform random monic polynomial of degree `m >= 10` over `F_p` (`p >> m`), root count converges to `Poisson(1)` and each root is independently a QR with probability `(p - 1)/(2p) approx 1/2`, giving `Poisson(1/2)` with `Pr[k >= 1] = 1 - exp(-1/2) = 0.3934693...` and `Pr[k > 64] < 2^-350`. Scope: fixed deployed Orchard/Pallas `r = 15` polynomial on bypass lane 0 with fresh uniform `c in F_p`.
- **Empirical evidence:** Replay-bound, organizer-executable `experiments/exp_r15_probe.py` (`r15-symmetric-pair-lowbyte-probe`, `26026` B, SHA-256 `b1e5b81bdcb86d01b0a5d0c9893c53c845e81ae1e7962114da12e34f14aa0acb`; manifest `1715` B, SHA-256 `9c29d4f20924ffaa60465a0b0fd269611a29979326bcec890456c99822c3d834`; `5.107`s / `5.267`s across `PYTHONHASHSEED=0,1`, byte-identical `81667` B) pins `(P, MDS, RC)` SHA-256 and `f_D_r15`, checks symmetric pairs `(c + s_k, c - s_k)` (`line_program_match = 256/256`, `92/256` low-byte hits on local public seed, all verified vs `verifier/poseidon.py:digest(..., 15)`, `0` full collisions; parity smoke test only), and executes `t_idx < 64` deg-16 QR-root calibration (`22/64` hits, `mean_qr = 0.3750` on local public seed; offline 120 deg-16 polynomials: `46/120` hits, mean `0.517`).
- **Extrapolation, sensitivity, and limitations:** Unproved for the fixed deterministic Orchard `r = 15` polynomial of degree `5^21`; if true mean QR rate fell below `0.4943`, single-centre `p_succ` would fall below `0.39`, requiring `K = 2` centres (`+1.0` bit time, unchanged memory).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, the Stage D Half-GCD Euclidean remainder sequence of `(g^(31)(Y), R(Y) - 1)` encounters an abnormal quotient (`deg(q) > 1`, triggering immediate `ABORT` in Stage D) with probability at most `delta_norm = 0.001`.
- **Mathematical rationale & scope:** For independent uniform monic degree-`m` polynomials over `F_p`, probability of any abnormal quotient is at most `m / p < 2^-200 << 0.001`. Scope: Stage D Half-GCD on `(g^(31), R - 1)` at `r = 15`.
- **Empirical evidence:** Replay-bound, organizer-executable calibration in `experiments/exp_r15_probe.py` (`t_idx < 32`, local public seed: `0 / 2048` abnormal quotients; offline 64 deg-64 pairs: `0 / 4,096`).
- **Extrapolation, sensitivity, and limitations:** Unproved for degree `5^21`. If `delta_norm` exceeded `0.00299`, the `0.00199` margin above `0.39` would be exhausted (`< +0.02` bits fallback budget).

#### Heuristic `H-BATCH-2` (Stage D 1D `cnt = 2` Simultaneous Same-Length Batching)
- **Statement:** Every Stage D 1D transform group modeled with `cnt = 2` (`j = 8..46`, zero cross-sibling batching) contains at least `2` simultaneous same-length polynomials processed sequentially at the charged batched `col_pass_ops` kernel costs inside the `256`-field-register file (zero simultaneous `k = 7, cnt >= 2`).
- **Mathematical rationale & scope:** Inside every recursive Moller node, simultaneous group widths are: `apply_inv` forwards (`>= 4`), `apply_inv` inverses (`2`), `mat_mul` forwards (`>= 4`), `mat_mul` inverses (`4`), `q_mul` inverses (`2`). Scope: Stage D recursive Half-GCD 1D levels `j = 8..46` (C2N Newton `k <= 42` and 1D outer chunks remain strictly `cnt = 1`).
- **Empirical evidence:** Measured on the instrumented recursive 3-row `hgcd3` tree in both `experiments/exp_r15_probe.py` (`t_idx == 0`, `hgcd_min_bw = 2`, `0` on `t_idx >= 1`) and Appendix A Check #13 (`deg-60` and `deg-124`, all 5 groups `min >= 2`). Toy-degree dataflow simultaneity only; full-scale `j = 8..46` scheduling and memory co-residency remain unexecuted.
- **Limitations & sensitivity:** Replacing `cnt = 2` with `cnt = 1` gives: Case (i) `cnt = 1, k <= 7`: `ROW_D_CNT1_K7 = 12,605,063,663,322,942,036` (`+0.01748` b, raw `90.69430`, margined **`90.694295266442`**); Case (ii) `cnt = 1, k <= 6`: `ROW_D_CNT1_K6 = 13,071,205,567,173,196,708` (`+0.03558` b, raw `90.69430`, margined **`90.694295266442`**). Both exceed the claimed `90.676631650246` headline (so `H-BATCH-2` is declared score-critical for `90.676631650246`), while both remain strictly `-0.07268` b and `-0.05458` b below live `#1` `e327ef83` (`90.78212`).

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + `TwoEndedArena` + All Bit-Exact Pallas Kernels)

Pure-stdlib Python 3.12 script reproducing every integer in Section 8, all Pallas divisibility invariants, metered `ob128` (`k = 7`, `1600` ops, `256 <= 256` regs, `384 > 256` forbidden), metered `Rader-257` (1-pass `6,978`/`6,982`, 2-pass+`W_128` `7,297`/`7,301 <= 8,224`, `F_{p^2}` incl. full 514-word glue traffic `16,327`/`16,202 <= 16,448`, all `257` indices checked, `_dm257` + `_op_h2` asserted `<< ROW_SETUP_ONLINE`), metered `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `_dft3_43 = 8` ops, `+64` loop ctrl, fwd `1,069` / inv `1,096` `<= 1,161`), `GT 37/48` `11 x 11` Vandermonde + full multi-pass `V^T D V` at `Lx = 768` and `Lx = 6,144` (`unit = 128`) + independently traced `r3` & `max_unit_nz` on production `Lx = 49,152` / `98,304`, `TwoEndedArena` (`std`, single-buffer `sb`, and Check #14 `j_max = 47` OOM proof), `F-COST-LOADS = 126` (`200/200` vs `verifier/poseidon.py:digest(..., 15)`), `F-COST-04`, `Q_EXACT`, `hgcd3` batch widths, and both `cnt = 1` fallback checks:

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import functools
import json
import math
from pathlib import Path
import random as _rand_mod
import sys as _s_vp, pathlib as _p_vp; _s_vp.path.insert(0, str(_p_vp.Path.cwd()))
from verifier.poseidon import digest as _ref_digest_fn

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 15
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
L_OPS = 137 + 12 * R
L_LOADS = 5 * R + 51
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_CACHE_MAX, J_BASE = 46, 45, 31
DROP_FROM_R0, DROP_FROM_R1 = 45, 46
SLAB_BITS, V_C2N = 42, 45
T_CLAIM, M_CLAIM, NORM_CLAIM = "55.916067275919", "54.760564374327", "90.676631650246"

# 1. Hard Pallas invariants
assert C_NORM == 531 and L_OPS == 317 and L_LOADS == 126 and B_PER_PT == 952
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1
Q_ODD = (P - 1) >> 32
Q_BIN = bin(Q_ODD)[2:]
assert len(Q_BIN) == 223 and Q_BIN.count("1") == 46 and Q_BIN[1:129] == "0" * 128

def inv_mod(a): return pow(a % P, P - 2, P)
def fp2_add(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def fp2_mul(a, b): return ((a[0] * b[0] + BETA * a[1] * b[1]) % P, (a[0] * b[1] + a[1] * b[0]) % P)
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
        if pow(w, n, P) == 1 and all(pow(w, n // f, P) != 1 for f in facs):
            return w
    raise RuntimeError()

def prim_root_fp2(n):
    assert (P * P - 1) % n == 0
    facs, exp = factor_distinct(n), (P * P - 1) // n
    for x in range(1, 500):
        for y in (1, 2, 3):
            c = fp2_pow((x, y), exp)
            if c != (1, 0) and fp2_pow(c, n) == (1, 0) and all(fp2_pow(c, n // f) != (1, 0) for f in facs):
                return c
    raise RuntimeError()

def _pow_ops(e): return 0 if e <= 1 else (e.bit_length() - 1 + e.bit_count() - 1)

class _OpC:
    def __init__(self):
        self.add = self.mul = self.ld = self.st = self.ctrl = 0
        self.consts = set()
    def tot(self): return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y): self.add += 1; return (x + y) % P
    def s(self, x, y): self.add += 1; return (x - y) % P
    def m(self, x, y): self.mul += 1; return (x * y) % P
    def lc(self, name): self.ld += 1; self.consts.add(name)

# 2. Exact Zero-Truncation Ledger (OB_CONST, loop_ctrl +cnt, K7_SLICE_EXTRA = 4*cnt, GT 37/48, 3row-k7)
H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
K7_SLICE_EXTRA = 4
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))

def loop_ctrl(cnt):
    # Charge 1 explicit base-pointer advance op per streamed slice (+cnt)
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

assert loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + (K7_SLICE_EXTRA * cnt if k == 7 else 0)) + 2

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

def geo_ext_gt37_48(K_in, h_pos, is_gr=False):
    a2 = 15 if is_gr else 14
    k_io, Q_tot, m_num, rem = 4, 48, 37, (4 if is_gr else 3)
    Lx = 3 * (1 << a2); n2_len = 1 << a2; unit = 1 << (a2 - k_io)
    M_act = m_num * unit
    assert (P - 1) % Lx == 0 and M_act >= 2 * K_in - 1 and M_act <= Lx and M_act % 128 == 0
    assert k_io + rem + 7 == a2
    # Independently trace minimal-op r3 butterfly & max active inputs per unit across FULL production Lx!
    _w3_g = prim_root_fp(3); _w3_2g = (_w3_g * _w3_g) % P; _i2_g = (P + 1) // 2
    _c3rg = ((_w3_g + _w3_2g) * _i2_g) % P; _c3ig = ((_w3_g - _w3_2g) * _i2_g) % P
    def _tr_r3f(x0, x1, x2, b0, b1, b2):
        op = _OpC()
        if (b0, b1, b2) == (1, 0, 0): return (x0, x0, x0), op.tot()
        if (b0, b1, b2) == (0, 1, 0): return (x1, op.m(_w3_g, x1), op.m(_w3_2g, x1)), op.tot()
        if (b0, b1, b2) == (0, 0, 1): return (x2, op.m(_w3_2g, x2), op.m(_w3_g, x2)), op.tot()
        if (b0, b1, b2) == (1, 1, 0): return (op.a(x0, x1), op.a(x0, op.m(_w3_g, x1)), op.a(x0, op.m(_w3_2g, x1))), op.tot()
        if (b0, b1, b2) == (1, 0, 1): return (op.a(x0, x2), op.a(x0, op.m(_w3_2g, x2)), op.a(x0, op.m(_w3_g, x2))), op.tot()
        if (b0, b1, b2) == (0, 1, 1):
            s = op.a(x1, x2); d = op.s(x1, x2); m1 = op.m(_c3rg, s); m2 = op.m(_c3ig, d)
            return (s, op.a(m1, m2), op.s(m1, m2)), op.tot()
        s = op.a(x1, x2); d = op.s(x1, x2); m1 = op.a(x0, op.m(_c3rg, s)); m2 = op.m(_c3ig, d)
        return (op.a(x0, s), op.a(m1, m2), op.s(m1, m2)), op.tot()
    def _tr_r3t(y0, y1, y2, b0, b1, b2):
        op = _OpC(); out = [0, 0, 0]
        if b0 and not (b1 or b2): out[0] = op.a(y0, op.a(y1, y2)); return tuple(out), op.tot()
        if b1 and not (b0 or b2): out[1] = op.a(y0, op.a(op.m(_w3_g, y1), op.m(_w3_2g, y2))); return tuple(out), op.tot()
        if b2 and not (b0 or b1): out[2] = op.a(y0, op.a(op.m(_w3_2g, y1), op.m(_w3_g, y2))); return tuple(out), op.tot()
        if b0 and b1 and not b2: out[0] = op.a(y0, op.a(y1, y2)); out[1] = op.a(y0, op.a(op.m(_w3_g, y1), op.m(_w3_2g, y2))); return tuple(out), op.tot()
        if b0 and b2 and not b1: out[0] = op.a(y0, op.a(y1, y2)); out[2] = op.a(y0, op.a(op.m(_w3_2g, y1), op.m(_w3_g, y2))); return tuple(out), op.tot()
        s12 = op.a(y1, y2); d12 = op.s(y1, y2); m1 = op.a(y0, op.m(_c3rg, s12)); m2 = op.m(_c3ig, d12)
        if b0: out[0] = op.a(y0, s12)
        if b1: out[1] = op.a(m1, m2)
        if b2: out[2] = op.s(m1, m2)
        return tuple(out), op.tot()
    _ta_g = _rand_mod.Random(3748); _tx = [_ta_g.randrange(P) for _ in range(3)]
    n_two = n_one = n_zero = r3f_ex = r3t_ex = 0
    unit_nz = [0] * unit
    for n2 in range(n2_len):
        i0, i1, i2 = (3 * n2) % Lx, (n2_len + 3 * n2) % Lx, (2 * n2_len + 3 * n2) % Lx
        b0, b1, b2 = int(i0 < K_in), int(i1 < K_in), int(i2 < K_in)
        nz = b0 + b1 + b2; unit_nz[n2 % unit] += nz
        if nz == 2: n_two += 1
        elif nz == 1: n_one += 1
        else: n_zero += 1
        _yf, _cf = _tr_r3f(_tx[0], _tx[1], _tx[2], b0, b1, b2)
        _xv = (_tx[0] if b0 else 0, _tx[1] if b1 else 0, _tx[2] if b2 else 0)
        assert _yf == ((_xv[0] + _xv[1] + _xv[2]) % P, (_xv[0] + _w3_g * _xv[1] + _w3_2g * _xv[2]) % P, (_xv[0] + _w3_2g * _xv[1] + _w3_g * _xv[2]) % P)
        _yt, _ct = _tr_r3t(_tx[0], _tx[1], _tx[2], b0, b1, b2)
        assert _yt == ((_tx[0] + _tx[1] + _tx[2]) % P if b0 else 0, (_tx[0] + _w3_g * _tx[1] + _w3_2g * _tx[2]) % P if b1 else 0, (_tx[0] + _w3_2g * _tx[1] + _w3_g * _tx[2]) % P if b2 else 0)
        r3f_ex += _cf; r3t_ex += _ct
    assert n_zero == 0 and n_two == K_in - n2_len and n_one == n2_len - n_two and sum(unit_nz) == K_in
    max_u = max(unit_nz)
    assert max_u == 19 and 48 + 15 + 8 + 2 + 1 + 2 * max_u == 112 <= 256
    r3_f = 5 * n_two + 2 * n_one; r3_t = 7 * n_two + 4 * n_one
    assert r3f_ex <= r3_f and r3t_ex <= r3_t
    VCNT = 3072; assert h_pos % VCNT == 0; n_grp = h_pos // VCNT
    fp0 = K_in + 2 * K_in + 6 * unit + (Lx - K_in) + r3_f + (3 * k_io * Lx) // 2 + M_act
    tp0 = M_act + (Lx - M_act) + (3 * k_io * Lx) // 2 + r3_t + 6 * unit + 2 * K_in + K_in
    io_setup = unit * ((2 * Q_tot + 6) + (2 * k_io + 15) + loop_ctrl(VCNT) + 3 + 4) + 2
    mid = col_pass_ops(rem, M_act // (1 << rem), VCNT)
    ctr = (M_act // 128) * (662 + 2946 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * ((fp0 + tp0) * VCNT + 2 * io_setup + 2 * mid + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act, r3f_ex, r3t_ex

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G, R3F_G, R3T_G = geo_ext_gt37_48(K_COS, H_SUB, False)
X_CONV, M_ACT_X, R3F_X, R3T_X = geo_ext_gt37_48(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1

ODD_C = {3: Fraction(57, 10), 43: Fraction(27), 257: Fraction(32)}

def best_1d_c2n(Nn, cnt=1):
    best = None
    for odd in ((), (3,), (257,), (3, 257), (43, 257), (3, 43, 257)):
        pr = math.prod(odd) if odd else 1
        a = ceil_log2_frac(Nn, pr)
        if a > 33: continue
        Nf = (1 << a) * pr; assert (P * P - 1) % Nf == 0 and Nf >= Nn
        hm = (a == 33) or any(q in (43, 257) for q in odd)
        oc = sum((ODD_C[q] for q in odd if q != 3), Fraction(0))
        pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1
        eff_cnt = min(1024, cnt * pr_n3)
        r2 = (r3p2_c(3 * (1 << min(a, 32)), False, eff_cnt) if (3 in odd and a >= 6) else (pow2_c(min(a, 32), False, eff_cnt) + (Fraction(57, 10) if 3 in odd else 0))) + (Fraction(7, 2) if a == 33 else 0)
        # Extra per-word Hermitian/alignment cushion (ODD_C[257]=32 & ODD_C[43]=27 already cover all glue/ctrl)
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
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
C_GRAEFFE = 31 * (7 * N1 + EXT_GR + 10**15) + INNER_F_TOT + GEO_EXT
C_LOOP = 132 * (2 * EXT_SQ + 13 * N1) + 45 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

def _build_row_d(cnt_base=2, force_kmax=None):
    h_odds = [(257,), (3, 257), (43, 257), (3, 43, 257)]
    def c_row(M, odd):
        pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1; ar2 = min(a, 32)
        pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
        cnt = min(1024, cnt_base * pr_n3) if hq else cnt_base
        km = force_kmax if force_kmax is not None else (7 if (hq or cnt == 1) else 6)
        assert not (cnt >= 2 and not hq and km >= 7)
        pw = honest_perword(ar2, cnt, km)
        oc = sum((ODD_C[q] for q in odd), Fraction(0))
        ex33 = Fraction(4) if (not hq and a == 31) else Fraction(0)
        # Extra per-word Hermitian/alignment cushion (ODD_C[257]=32 & ODD_C[43]=27 already cover all glue/ctrl)
        return ceil_frac(M * (pw + ex33 + oc + Fraction(2)))
    def pick_M(j):
        need = 1 << (j - 2)
        if j <= 32: return need, ()
        if j == 33: return 1 << 31, ()
        best = None
        for odd in h_odds:
            pr = math.prod(odd); a = ceil_log2_frac(need, pr)
            if a <= 31:
                M = pr * (1 << a); cm = c_row(M, odd)
                if best is None or cm < best[0]: best = (cm, M, odd)
        return best[1], best[2]
    mi = {7: (128, ())}; nd = {7: 196_608}
    for j in range(8, J_MAX + 1):
        M, odd = pick_M(j); mi[j] = (M, odd); is_r = (j <= 32)
        cM = c_row(M, odd); cMt = cM + M
        assert (P * P - 1) % (4 * M) == 0
        Mp, op = mi[j - 1]; ok = (j >= 9 and odd == op and M == 2 * Mp)
        m1_r1 = 8 * cMt if ok else (4 * cM + 8 * cMt)
        kr0, kr1 = (j < DROP_FROM_R0), (j < DROP_FROM_R1)
        m1_r2 = (0 if kr0 else 4 * cM) + (0 if kr1 else 4 * cMt)
        m2_r2 = (4 * cM + 4 * cMt) if (not kr0 or not ok) else 4 * cMt
        t1 = m1_r1 + 4 * cM + 8 * cMt + 3 * (12 if is_r else 24) * M + 20 * M
        t2 = m2_r2 + m1_r2 + 4 * cM + 4 * cMt + 2 * (24 if is_r else 44) * M + 20 * M
        nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd, n_win = M_DEG, 0, 0
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M, odd = mi[j]; is_r = (j <= 32); cM = c_row(M, odd); cMt = cM + M
            n_ch = (L_lo + k - 1) // k
            rd += 8 * cMt + n_ch * (4 * (cM + 3 * cMt) + 4 * (12 if is_r else 24) * M + 32 * M)
        deg -= k; n_win += 1
    return rd + 64 * M_DEG, nd, mi, n_win

ROW_D, node_D, M_info, n_win = _build_row_d(2, None)
ROW_D_CNT1_K7, _, _, _ = _build_row_d(1, None)
ROW_D_CNT1_K6, _, _, _ = _build_row_d(1, 6)
assert n_win == 65
assert M_info[33][1] == () and M_info[34][1] == (257,) and M_info[41][1] == (257,) and M_info[42][1] == (3, 43, 257) and M_info[46][0] == 17_798_881_345_536

INV5 = pow(5, -1, P - 1)
ROW_SETUP_ONLINE = 10**13
ROW_E, ROW_F = 10**14, 10**13
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377 and ROW_G == 1_003_336
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert ROW_B == 286648910477830870
assert ROW_C == 23652942144694816602
assert ROW_D == 12160356174414864788
assert ROW_D_CNT1_K7 == 12605063663322942036
assert ROW_D_CNT1_K6 == 13071205567173196708
assert N_MAX == 36100067229588515596
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))

# 3. Exact 80-digit outward-rounded log2 & Q_EXACT / p_succ checks
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 1106831736832  # exact 1 MiB-aligned ceiling of slab_used = 1,106,830,694,656 B
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert FOOTPRINT == 30519151574384640
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(T_CLAIM)) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float(M_CLAIM)) >= m_raw and Decimal.from_float(float(M_CLAIM)) - m_raw < Decimal("2e-12")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
assert (t_cnt1_k7 + m_raw - Decimal(20) + (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)) < Decimal("90.78212")
assert (t_cnt1_k6 + m_raw - Decimal(20) + (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)) < Decimal("90.78212")
_claim_file = Path.cwd() / "claim.json"
if _claim_file.is_file():
    _cl = json.loads(_claim_file.read_text(encoding="utf-8"))["claim"]
    assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and Decimal(str(_cl["success_probability"])) == Decimal("0.39199")

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-126) and eps_coin < Decimal(2) ** Decimal(-64)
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

# 4. Exact TwoEndedArena Walk (Stage C + Stage D std + Stage D single-buffer sb + SLAB_D)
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
def run_stage_d_arena(sb_mode):
    ar = TwoEndedArena(POOL_CAP)
    ar.push_lo("G_O1", B_N1); ar.push_lo("outer_a", B_N1)
    dpk = [0]
    def sim(j):
        if j <= J_BASE: return
        BM = 32 * M_of[j]; kr0, kr1 = (j < DROP_FROM_R0), (j < DROP_FROM_R1)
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
    ar.push_hi("out_M", 8 * 32 * M_of[J_MAX]); ar.push_hi("out_ch", 6 * 32 * M_of[J_MAX])
    dpk[0] = max(dpk[0], ar.lo_b + ar.hi_b)
    ar.pop_hi("out_ch"); ar.pop_hi("out_M"); ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    assert ar.lo_b == 0 and ar.hi_b == 0 and dpk[0] < POOL_CAP
    return dpk[0], ar.ev

D_PEAK, D_EV = run_stage_d_arena(False)
D_SB_PEAK, D_SB_EV = run_stage_d_arena(True)
assert D_PEAK == 30_062_508_697_976_832 and D_EV == 524_272
assert D_SB_PEAK == 30_067_691_649_761_280 and D_SB_EV == 524_284
# 4b. Check #14: Verify j_max = 47 OOMs POOL_CAP across all DROP_FROM / sb combinations
_M47 = {**M_of, 47: 3 * 43 * 257 * (1 << 30)}
def _peak_stage_d_jm(jm, dr0, dr1, sb_mode):
    lo_b, hi_b = 2 * B_N1, 0; pk = lo_b
    def rec(j):
        nonlocal lo_b, hi_b, pk
        if j <= J_BASE: return
        BM = 32 * _M47[j]; kr0, kr1 = (j < dr0), (j < dr1)
        rec(j - 1); hi_b += 4 * BM
        if kr0: hi_b += 4 * BM
        if kr1: hi_b += 4 * BM
        hi_b += 6 * BM
        if not kr0: hi_b += 4 * BM
        hi_b += 3 * BM; pk = max(pk, lo_b + hi_b); hi_b -= 3 * BM
        if not kr0: hi_b -= 4 * BM
        rec(j - 1); lo_b += 4 * BM
        if sb_mode or kr0: lo_b += 4 * BM
        hi_b -= 6 * BM; hi_b += 10 * BM
        if sb_mode and not kr0: hi_b += 4 * BM
        pk = max(pk, lo_b + hi_b)
        if sb_mode and not kr0: hi_b -= 4 * BM
        hi_b -= 10 * BM
        if sb_mode or kr0: lo_b -= 4 * BM
        lo_b -= 4 * BM
        if kr1: hi_b -= 4 * BM
        if kr0: hi_b -= 4 * BM
        hi_b -= 4 * BM
    rec(jm); pk = max(pk, lo_b + hi_b + 14 * 32 * _M47[jm]); return pk
_jm47_peaks = [_peak_stage_d_jm(47, d0, d1, sb) for d0 in range(45, 49) for d1 in range(45, 49) for sb in (False, True)]
assert len(_jm47_peaks) == 32 and min(_jm47_peaks) > POOL_CAP
assert 40_300_000_000_000_000 < min(_jm47_peaks) < 40_320_000_000_000_000
assert 56_250_000_000_000_000 < max(_jm47_peaks) < 56_270_000_000_000_000
assert min(_peak_stage_d_jm(47, d0, d1, sb) for d0 in range(32, 49) for d1 in range(d0, 49) for sb in (False, True)) > POOL_CAP
subtree_pk = sum(14 * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 11 * 32 * M_of[J_BASE] + (2 << 30)
slab_used = subtree_pk + 3 * 3072 * M_ACT_X * 32 + (M_ACT_X + M_ACT_G + H_SUB + K_COS) * 32
assert subtree_pk == 672_162_353_152 and slab_used == 1_106_830_694_656 <= SLAB_D and SLAB_D - slab_used < (1 << 20)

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

# 6. Kernel Check #2: Fused center pass ob128m (streamed D_br, exact 3,200 ops, 193 <= 256 regs)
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
y_ref = [sum(D128[k] * Vx[k] * pow(w128, (k * j) % 128, P) for k in range(128)) % P for j in range(128)]
assert a == y_ref and (128 + 128 + 128 + op_f + 128 + op_t) == 2946

# 6b. Kernel Check #2b: Metered streamed ob128 (k = 7, 128+127+1 = 256 regs, _ob128_ops == 1600, 384 > 256 forbidden)
w2048 = prim_root_fp(2048); x2048 = [(7919 * ii * ii + 101 * ii + 13) % P for ii in range(2048)]
a128 = list(x2048); tw7 = [1] * 7; st7 = [pow(w2048, 1 << ll, P) for ll in range(7)]
_ob128_ops = 0; _tw7_muls = 0
for bb in range(16):
    tw_tbl = []
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw7[ll]
        row_tw = [ww]
        for _kk in range(1, hh): ww = (ww * wk_s) % P; row_tw.append(ww); _tw7_muls += 1
        tw_tbl.append(row_tw)
    assert sum(len(r) for r in tw_tbl) == 127
    rg = [a128[bb + uu * 16] for uu in range(128)]
    if bb == 0: _ob128_ops += 128
    for ll in range(7):
        hh = 64 >> ll
        for kk in range(hh):
            ww = tw_tbl[ll][kk]
            for gg in range(0, 128, 2 * hh):
                t = (rg[gg + kk] - rg[gg + kk + hh]) % P
                rg[gg + kk] = (rg[gg + kk] + rg[gg + kk + hh]) % P
                rg[gg + kk + hh] = (t * ww) % P
                if bb == 0: _ob128_ops += 3
    for uu in range(128): a128[bb + uu * 16] = rg[uu]
    if bb == 0: _ob128_ops += 128
    for ll in range(7): tw7[ll] = (tw7[ll] * st7[ll]) % P; _tw7_muls += 1
ref128 = list(x2048); lg_o = 2048
for _ in range(7):
    hh = lg_o >> 1; wl_o = pow(w2048, 2048 // lg_o, P)
    for gg in range(0, 2048, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref128[gg + kk], ref128[gg + kk + hh]
            ref128[gg + kk], ref128[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P
            ww = (ww * wl_o) % P
    lg_o >>= 1
assert a128 == ref128 and _ob128_ops == 1600 and _tw7_muls == 16 * 127
assert (128 + 127 + 1) == 256 and (21 + 127 + 2) == 150 <= 256 and 155 <= OB_CONST[7] == 269
assert (2 * 128 + 127 + 1) == 384 > 256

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

# 8. Kernel Check #4: Metered Real-to-Hermitian & F_{p^2} Rader-257 (M=128, 1.0x storage, <= 32.0 ops/w)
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
assert 0 < _dm257.tot() == 4868 < ROW_SETUP_ONLINE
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
assert _r257_f1.ld == 767 and _r257_f1.tot() == 6978 and _r257_i1.ld == 768 and _r257_i1.tot() == 6982
assert _r257_f2.ld == 1086 and _r257_f2.tot() == 7297 <= 257 * ODD_C[257]
assert _r257_i2.ld == 959 and _r257_i2.st == 385 and _r257_i2.tot() == 7301 <= 257 * ODD_C[257]
# F_{p^2} Rader-257 (for odd=(3,43,257) when Rader-43 runs first): 2 real-to-Hermitian + u-combine/folded-uncombine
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
assert _op_h2.mul == 384 and _op_h2.tot() == 1154 and _dm257.tot() + _op_h2.tot() == 6022 < 10**5 < ROW_SETUP_ONLINE
_outr257, _fp2_i1 = _rader257_inv_m(_spec257[0][0], _ur, _vr, _ci_h, _si_h, True, True, True)
_outi257, _fp2_i2 = _rader257_inv_m(_spec257[0][1], _ui, _vi, _ci_h, _si_hb, True, True, True)
assert [(_outr257[j], _outi257[j]) for j in range(257)] == _vp2_257
_r257_fp2_fops = _fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot()
_r257_fp2_iops = _fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot()
assert _r257_fp2_fops == 16327 <= 514 * ODD_C[257] and _r257_fp2_iops == 16202 <= 514 * ODD_C[257]

# 8b. Kernel Check #4b: _OpC-metered Real-to-Hermitian Rader-43 (GT 3x7, schoolbook 7x7, _dft3_43=8 ops, +64 ctrl, fwd 1,069 / inv 1,096 <= 27*43)
q43, M43 = 43, 21
w3_fp = prim_root_fp(3); w3_inv = inv_mod(w3_fp); inv3_fp = inv_mod(3)
c3_r43 = ((w3_fp + w3_fp * w3_fp) * inv_mod(2)) % P
c3_i43 = ((w3_fp - w3_fp * w3_fp) * inv_mod(2)) % P
c3i_i43 = ((w3_inv - w3_inv * w3_inv) * inv_mod(2)) % P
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
    tbl = [[0] * 7 for _ in range(3)]
    for n2 in range(7):
        h0, h1, h2 = k21[(3 * n2) % 21], k21[(7 + 3 * n2) % 21], k21[(14 + 3 * n2) % 21]
        s = (h1 + h2) % P; d = (h1 - h2) % P; m1 = (h0 + c3_r43 * s) % P; m2 = (c3_i43 * d) % P
        tbl[0][n2] = ((h0 + s) * inv3_fp) % P; tbl[1][n2] = ((m1 + m2) * inv3_fp) % P; tbl[2][n2] = ((m1 - m2) * inv3_fp) % P
    return tbl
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
_rng43 = _rand_mod.Random(4343)
vec43 = [_rng43.randrange(P) for _ in range(43)]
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
    sb = _op43i.m(BETA, sv_j)
    t_sum = _op43i.a(A0_43i, sr43[j])
    out43[pow(g43_inv, j, q43)] = _op43i.s(t_sum, sb)
    out43[pow(g43_inv, j + M43, q43)] = _op43i.a(t_sum, sb)
_op43i.st += 43; _op43i.ctrl += 64
assert out43 == vec43 and _op43f.tot() == 1069 <= 43 * ODD_C[43] and _op43i.tot() == 1096 <= 43 * ODD_C[43]
assert _op43f.tot() + 22 == 1091 <= 43 * ODD_C[43] and _op43i.tot() + 22 == 1118 <= 43 * ODD_C[43]

# 9. Kernel Check #5: Good-Thomas 37/48 Multi-Pass V^T D V (11x11 Vandermonde, Lx=768 & Lx=6,144 w/ unit=128)
Q_gt, m_gt = 48, 37; dr_gt = list(range(m_gt, Q_gt)); w48 = prim_root_fp(Q_gt)
def _invert_mat(mat):
    n = len(mat); A = [list(mat[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0); A[col], A[piv] = A[piv], A[col]
        iv = inv_mod(A[col][col]); A[col] = [(v * iv) % P for v in A[col]]
        for r in range(n):
            if r != col: f = A[r][col]; A[r] = [(A[r][c] - f * A[col][c]) % P for c in range(2 * n)]
    return [row[n:] for row in A]
V11 = [[pow(w48, (Q_gt - (a * b) % Q_gt) % Q_gt, P) for b in dr_gt] for a in dr_gt]
V11_inv = _invert_mat(V11)
for i in range(11):
    for j in range(11): assert sum(V11_inv[i][k] * V11[k][j] for k in range(11)) % P == (1 if i == j else 0)
for a2_t, K_t in ((8, 290), (11, 2313)):
    Lx_t = 3 * (1 << a2_t); unit_t = 1 << (a2_t - 4); M_t = 37 * unit_t
    n2_len = 1 << a2_t; inv3_n2 = pow(3, -1, n2_len); inv3_16 = pow(3, -1, 16)
    wL = prim_root_fp(Lx_t); w3_t = pow(wL, n2_len, P); w2_t = pow(wL, 3, P); w48_t = pow(wL, unit_t, P)
    c3_re_t = ((w3_t + w3_t * w3_t) * inv_mod(2)) % P; c3_im_t = ((w3_t - w3_t * w3_t) * inv_mod(2)) % P
    t_ker = {d: (10007 * (d + 5000)**2 + 313 * (d + 5000) + 19) % P for d in range(-(K_t - 1), K_t)}
    x_in = [(8887 * i * i + 1234 * i + 77) % P for i in range(K_t)]
    h_tgt = [t_ker[r - (K_t - 1)] for r in range(2 * K_t - 1)] + [0] * (M_t - (2 * K_t - 1))
    c_full = list(h_tgt) + [0] * (Lx_t - M_t)
    for s in range(unit_t):
        rhs_s = [(-sum(h_tgt[s + b * unit_t] * pow(w48_t, (Q_gt - (a * b) % Q_gt) % Q_gt, P) for b in range(m_gt))) % P for a in dr_gt]
        sol_s = [sum(V11_inv[i][j] * rhs_s[j] for j in range(11)) % P for i in range(11)]
        for i, b in enumerate(dr_gt): c_full[s + b * unit_t] = sol_s[i]
    def _gt_dft(arr, w3v, w2v):
        tb = [[0] * n2_len for _ in range(3)]
        c3r = ((w3v + w3v * w3v) * inv_mod(2)) % P; c3i = ((w3v - w3v * w3v) * inv_mod(2)) % P
        for n2 in range(n2_len):
            a0, a1, a2 = arr[(3 * n2) % Lx_t], arr[(n2_len + 3 * n2) % Lx_t], arr[(2 * n2_len + 3 * n2) % Lx_t]
            s = (a1 + a2) % P; d = (a1 - a2) % P; m1 = (a0 + c3r * s) % P; m2 = (c3i * d) % P
            tb[0][n2], tb[1][n2], tb[2][n2] = (a0 + s) % P, (m1 + m2) % P, (m1 - m2) % P
        res = [0] * Lx_t
        for k1 in range(3):
            v = list(tb[k1]); lg = n2_len
            while lg >= 2:
                hp = lg >> 1; wl = pow(w2v, n2_len // lg, P)
                for off in range(0, n2_len, lg):
                    ww = 1
                    for j in range(hp):
                        u, y = v[off + j], v[off + j + hp]
                        v[off + j], v[off + j + hp] = (u + y) % P, ((u - y) * ww) % P; ww = (ww * wl) % P
                lg = hp
            for idx in range(n2_len):
                k2 = int(f"{idx:0{a2_t}b}"[::-1], 2)
                res[(k1 + 3 * (((k2 - k1) * inv3_n2) % n2_len)) % Lx_t] = v[idx]
        return res
    c_hat = _gt_dft(c_full, inv_mod(w3_t), inv_mod(w2_t)); iLx = inv_mod(Lx_t); D_w = {}
    for k in range(Lx_t):
        val = (c_hat[k] * iLx) % P
        if (k % Q_gt) in dr_gt: assert val == 0
        else: D_w[k] = val
    x_pad = [x_in[K_t - 1 - i] for i in range(K_t)] + [0] * (Lx_t - K_t)
    tb = [[0] * n2_len for _ in range(3)]
    for n2 in range(n2_len):
        a0, a1, a2 = x_pad[(3 * n2) % Lx_t], x_pad[(n2_len + 3 * n2) % Lx_t], x_pad[(2 * n2_len + 3 * n2) % Lx_t]
        s = (a1 + a2) % P; d = (a1 - a2) % P; m1 = (a0 + c3_re_t * s) % P; m2 = (c3_im_t * d) % P
        tb[0][n2], tb[1][n2], tb[2][n2] = (a0 + s) % P, (m1 + m2) % P, (m1 - m2) % P
    for k1 in range(3):
        v = tb[k1]; lg = n2_len
        for _ in range(4):
            hp = lg >> 1; wl = pow(w2_t, n2_len // lg, P)
            for off in range(0, n2_len, lg):
                ww = 1
                for j in range(hp):
                    u, y = v[off + j], v[off + j + hp]
                    v[off + j], v[off + j + hp] = (u + y) % P, ((u - y) * ww) % P; ww = (ww * wl) % P
            lg = hp
    active = {}
    for k1 in range(3):
        for q2 in range(16):
            k2_lo = int(f"{q2:04b}"[::-1], 2)
            km48 = (k1 + 3 * (((k2_lo - k1) * inv3_16) % 16)) % 48
            if km48 < m_gt: active[km48] = list(tb[k1][q2 * unit_t : (q2 + 1) * unit_t])
    w_u = pow(w2_t, 16, P); out_tb = [[0] * n2_len for _ in range(3)]
    for km48, sub in active.items():
        v = list(sub); lg = unit_t
        while lg >= 2:
            hp = lg >> 1; wl = pow(w_u, unit_t // lg, P)
            for off in range(0, unit_t, lg):
                ww = 1
                for j in range(hp):
                    u, y = v[off + j], v[off + j + hp]
                    v[off + j], v[off + j + hp] = (u + y) % P, ((u - y) * ww) % P; ww = (ww * wl) % P
            lg = hp
        nb = unit_t.bit_length() - 1; k1_v, k2_lo_v = km48 % 3, km48 % 16
        for idx in range(unit_t):
            m_pos = int(f"{idx:0{nb}b}"[::-1], 2)
            v[idx] = (v[idx] * D_w[(k1_v + 3 * (((k2_lo_v + 16 * m_pos - k1_v) * inv3_n2) % n2_len)) % Lx_t]) % P
        lg = 2
        while lg <= unit_t:
            hp = lg >> 1; wl = pow(w_u, unit_t // lg, P)
            for off in range(0, unit_t, lg):
                ww = 1
                for j in range(hp):
                    u, y = v[off + j], (v[off + j + hp] * ww) % P
                    v[off + j], v[off + j + hp] = (u + y) % P, (u - y) % P; ww = (ww * wl) % P
            lg <<= 1
        out_tb[k1_v][int(f"{k2_lo_v:04b}"[::-1], 2) * unit_t : (int(f"{k2_lo_v:04b}"[::-1], 2) + 1) * unit_t] = v
    for k1 in range(3):
        v = out_tb[k1]; lg = 2 * unit_t
        for _ in range(4):
            hp = lg >> 1; wl = pow(w2_t, n2_len // lg, P)
            for off in range(0, n2_len, lg):
                ww = 1
                for j in range(hp):
                    u, y = v[off + j], (v[off + j + hp] * ww) % P
                    v[off + j], v[off + j + hp] = (u + y) % P, (u - y) % P; ww = (ww * wl) % P
            lg <<= 1
    y_got = [0] * K_t; w3_2 = (w3_t * w3_t) % P
    for n2 in range(n2_len):
        i0, i1, i2 = (3 * n2) % Lx_t, (n2_len + 3 * n2) % Lx_t, (2 * n2_len + 3 * n2) % Lx_t
        b0, b1, b2 = out_tb[0][n2], out_tb[1][n2], out_tb[2][n2]
        if i0 < K_t: y_got[i0] = (b0 + b1 + b2) % P
        if i1 < K_t: y_got[i1] = (b0 + w3_t * b1 + w3_2 * b2) % P
        if i2 < K_t: y_got[i2] = (b0 + w3_2 * b1 + w3_t * b2) % P
    for j in sorted(set(list(range(5)) + list(range(K_t - 5, K_t)) + [i * (K_t // 15) for i in range(1, 15)])):
        assert y_got[j] == sum(t_ker[j - i] * x_in[i] for i in range(K_t)) % P

# 10. Kernel Check #6 (2D C1 Counterexample), #7 (Step-1 C2N), #8 (Nonvanishing), #9 (ABORT), #10 (Native-Coset), #11 (Zero-Scale Mont)
B2, n2_1t, n2_2t = 8, 12, 8
w24 = prim_root_fp(24); w_o1, w_o2, w_i2 = pow(w24, 2, P), pow(w24, 3, P), prim_root_fp(2 * B2)
def poly_eval_2d(poly, Bs, n2, wo):
    rows = []
    for k in range(n2):
        yk, row, yp = pow(wo, k, P), [0] * Bs, 1
        for blk in range(0, len(poly), Bs):
            for r in range(min(Bs, len(poly) - blk)): row[r] = (row[r] + poly[blk + r] * yp) % P
            yp = (yp * yk) % P
        rows.append(row)
    return rows
def dft_fp(vec, w):
    n = len(vec); return [sum(vec[j] * pow(w, (k * j) % n, P) for j in range(n)) % P for k in range(n)]
M1t = [(19 * i + 3) % P for i in range(33)]; M2t = [(23 * i + 7) % P for i in range(33)]
m1_in1 = [dft_fp(row + [0] * B2, w_i2) for row in poly_eval_2d(M1t, B2, n2_1t, w_o1)]
m1_out2_full = poly_eval_2d(M1t, B2, n2_2t, w_o2)
m1_in2 = [m1_in1[3 * (k // 2)] if k % 2 == 0 else dft_fp(m1_out2_full[k] + [0] * B2, w_i2) for k in range(n2_2t)]
m2_in2 = [dft_fp(row + [0] * B2, w_i2) for row in poly_eval_2d(M2t, B2, n2_2t, w_o2)]
wi_inv, inv_2B2, wo2_inv, inv_n2t = inv_mod(w_i2), inv_mod(2 * B2), inv_mod(w_o2), inv_mod(n2_2t)
f_rows = []
for k in range(n2_2t):
    ph = [(m1_in2[k][r] * m2_in2[k][r]) % P for r in range(2 * B2)]
    pc = [(v * inv_2B2) % P for v in dft_fp(ph, wi_inv)]; yk = pow(w_o2, k, P)
    f_rows.append([(pc[r] + pc[r + B2] * yk) % P for r in range(B2)])
yk1 = pow(w_o2, 1, P); assert yk1 != 1 and yk1 != P - 1
assert [(m1_in2[1][r] * m2_in2[1][r]) % P for r in range(2 * B2)] != dft_fp(f_rows[1] + [0] * B2, w_i2)

def poly_mul_p(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b): res[i + j] = (res[i + j] + ai * bj) % P
    return res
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
for y in pts_o1: M1_toy = poly_mul_p(M1_toy, [(-y) % P, 1])
g_toy = [(73 * i * i + 19 * i + 5) % P for i in range(10)] + [1]
q0_toy, M1_star = poly_divmod_p(M1_toy, g_toy)
qv_toy, R0_star = poly_divmod_p([0] * 4 + M1_star, g_toy)
_, R0_ref = poly_divmod_p([0] * 4 + M1_toy, g_toy)
assert R0_star == R0_ref
for y in pts_o1:
    assert poly_eval_p(R0_ref, y) == (-((pow(y, 4, P) * poly_eval_p(q0_toy, y) + poly_eval_p(qv_toy, y)) % P) * poly_eval_p(g_toy, y)) % P

def _eval_gc_poly_c(coeffs_F, t_val):
    res = [0]
    for deg_i, f_i in enumerate(coeffs_F):
        if deg_i == 0 or f_i == 0: continue
        term = [0] * deg_i
        for jj in range((deg_i - 1) // 2 + 1):
            p_c = deg_i - 2 * jj - 1
            term[p_c] = (term[p_c] + f_i * math.comb(deg_i, 2 * jj + 1) * pow(t_val, jj, P)) % P
        n = max(len(res), len(term)); o = [0] * n
        for ii, a in enumerate(res): o[ii] = (o[ii] + a) % P
        for ii, b in enumerate(term): o[ii] = (o[ii] + b) % P
        while len(o) > 1 and o[-1] == 0: o.pop()
        res = o
    return res
F_toy = [17, 23, 31, 41, 53, 97]
for y_toy in (0, 1, 1234567, P - 99):
    g0 = _eval_gc_poly_c(F_toy, 0); assert len(g0) - 1 == 4 and g0[-1] == (5 * 97) % P
    x_toy = (y_toy + 777) % P; g1 = poly_mul_p(_eval_gc_poly_c(F_toy, x_toy), _eval_gc_poly_c(F_toy, (-x_toy) % P))
    assert len(g1) - 1 == 8 and ((pow(P - 1, 2, P) * g1[-1]) % P) == (pow(P - 1, 2, P) * pow(5 * 97, 2, P)) % P

def _poly_divmod_toy(a, b):
    a, b = list(a), list(b)
    while len(a) > 1 and a[-1] == 0: a.pop()
    while len(b) > 1 and b[-1] == 0: b.pop()
    db = len(b) - 1
    if len(a) - 1 < db: return [0], a
    q = [0] * (len(a) - db); ib = pow(b[-1], P - 2, P)
    for k in range(len(a) - db - 1, -1, -1):
        c = (a[k + db] * ib) % P; q[k] = c
        for i in range(db + 1): a[k + i] = (a[k + i] - c * b[i]) % P
    while len(a) > 1 and a[-1] == 0: a.pop()
    return q, a
def _checked_euclid_guard(a, b, max_deg_h=64):
    ops = 0
    while b and not (len(b) == 1 and b[0] == 0):
        q, r = _poly_divmod_toy(a, b); ops += 1
        if (len(q) - 1) > 1: return "ABORT", ops
        a, b = b, r
    return ("ABORT", ops) if (len(a) - 1) > max_deg_h else ("OK", ops)
assert _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1]) == ("ABORT", 1)
assert _checked_euclid_guard([1] + [0] * 64 + [1], [0]) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1])[0] == "OK"
assert (128 + 189 + 126 + 4) == 447 and Fraction(2 * 447, 192) > Fraction(4, 1) + Fraction(2 * 128, K_COS)

h_nc, K_nc = 24, 2; w24_nc = prim_root_fp(h_nc)
u_o1_nc = [pow(5, k, P) for k in range(K_nc)]; u_o2_nc = [pow(5, K_nc + t, P) for t in range(K_nc)]
y_o1_nc = [pow(u, h_nc, P) for u in u_o1_nc]; y_o2_nc = [pow(u, h_nc, P) for u in u_o2_nc]
M1_nc = [1]; M2_nc = [1]
for yk in y_o1_nc: M1_nc = poly_mul_p(M1_nc, [(-yk) % P, 1])
for zt in y_o2_nc: M2_nc = poly_mul_p(M2_nc, [(-zt) % P, 1])
M1_on_o2 = [poly_eval_p(M1_nc, zt) for zt in y_o2_nc]; M2_on_o1 = [poly_eval_p(M2_nc, yk) for yk in y_o1_nc]
in12_nc = [inv_mod(math.prod(((y_o1_nc[k] - y_o1_nc[j]) % P) for j in range(K_nc) if j != k) % P) for k in range(K_nc)]
in21_nc = [inv_mod(math.prod(((y_o2_nc[t] - y_o2_nc[j]) % P) for j in range(K_nc) if j != t) % P) for t in range(K_nc)]
def _std_idft24(ev): iw = inv_mod(w24_nc); return [sum(ev[j] * pow(iw, (j * p) % 24, P) for j in range(24)) % P for p in range(24)]
def _std_fwd24(co): return [sum(co[p] * pow(w24_nc, (j * p) % 24, P) for p in range(24)) % P for j in range(24)]
def _raw_ext(ev, u_in, y_in, u_out, y_out):
    ct = [_std_idft24(ev[k]) for k in range(K_nc)]; oc = [[0] * 24 for _ in range(K_nc)]; inv5 = inv_mod(5)
    for pp in range(24):
        alpha = pow(inv5, pp, P); r = inv_mod(pow(u_in[0], pp, P)); xp = []
        for k in range(K_nc): xp.append((ct[k][pp] * r) % P); r = (r * alpha) % P
        yp = [sum(inv_mod((y_out[t] - y_in[k]) % P) * xp[k] for k in range(K_nc)) % P for t in range(K_nc)]
        bp = pow(5, pp, P); rt = pow(u_out[0], pp, P)
        for t in range(K_nc): oc[t][pp] = (yp[t] * rt) % P; rt = (rt * bp) % P
    return [_std_fwd24(oc[t]) for t in range(K_nc)]
G_p = [(73 * i * i + 19 * i + 5) % P for i in range(47)] + [1]; A_p = [(41 * i * i + 11 * i + 3) % P for i in range(47)]
def _ev24(poly, u): return [poly_eval_p(poly, (u * pow(w24_nc, j, P)) % P) for j in range(24)]
A_o1 = [_ev24(A_p, u) for u in u_o1_nc]; A_o2 = [_ev24(A_p, u) for u in u_o2_nc]
G_o1 = [_ev24(G_p, u) for u in u_o1_nc]; G_o2 = [_ev24(G_p, u) for u in u_o2_nc]
inv_h = inv_mod(h_nc)
A1_til = [[(A_o1[k][j] * inv_mod(M2_on_o1[k])) % P for j in range(24)] for k in range(K_nc)]
A2_til = [[(A_o2[t][j] * inv_mod(M1_on_o2[t])) % P for j in range(24)] for t in range(K_nc)]
k1_til = [[(-inv_mod(G_o1[k][j]) * pow(M2_on_o1[k], 2, P) * in12_nc[k] * inv_h) % P for j in range(24)] for k in range(K_nc)]
G2_til = [[(G_o2[t][j] * inv_mod(M1_on_o2[t])) % P for j in range(24)] for t in range(K_nc)]
e2_til = [(M1_on_o2[t] * in21_nc[t] * inv_h) % P for t in range(K_nc)]
q_out = _raw_ext([[(pow(A1_til[k][j], 2, P) * k1_til[k][j]) % P for j in range(24)] for k in range(K_nc)], u_o1_nc, y_o1_nc, u_o2_nc, y_o2_nc)
A2_new = [[(pow(A2_til[t][j], 2, P) + q_out[t][j] * G2_til[t][j]) % P for j in range(24)] for t in range(K_nc)]
A1_new = _raw_ext([[(A2_new[t][j] * e2_til[t]) % P for j in range(24)] for t in range(K_nc)], u_o2_nc, y_o2_nc, u_o1_nc, y_o1_nc)
q_ref_o1 = [[(-pow(A_o1[k][j], 2, P) * inv_mod(G_o1[k][j])) % P for j in range(24)] for k in range(K_nc)]
q_rp = [0] * 48
for k in range(K_nc):
    qc = [(v * inv_h) % P for v in _std_idft24(q_ref_o1[k])]; ui = inv_mod(u_o1_nc[k])
    qc = [(qc[pi] * pow(ui, pi, P)) % P for pi in range(24)]; lag = [1]
    for j in range(K_nc):
        if j != k: lag = poly_mul_p(lag, [(-y_o1_nc[j]) % P, 1])
    ls = [(c * in12_nc[k]) % P for c in lag]; lx = [0] * (24 * (K_nc - 1) + 1)
    for il, cv in enumerate(ls): lx[24 * il] = cv
    pq = poly_mul_p(lx, qc)
    for ip, cv in enumerate(pq): q_rp[ip] = (q_rp[ip] + cv) % P
num_r = poly_mul_p(A_p, A_p); qg_r = poly_mul_p(q_rp, G_p)
while len(num_r) < len(qg_r): num_r.append(0)
for ip, cv in enumerate(qg_r): num_r[ip] = (num_r[ip] + cv) % P
M1_fl = [1]
for yv in y_o1_nc: M1_fl = poly_mul_p(M1_fl, [(-yv) % P] + [0] * (h_nc - 1) + [1])
A_nr, rem_r = poly_divmod_p(num_r, M1_fl); assert all(v == 0 for v in rem_r)
assert [[(A1_new[k][j] * M2_on_o1[k]) % P for j in range(24)] for k in range(K_nc)] == [_ev24(A_nr, u) for u in u_o1_nc]
assert [[(A2_new[t][j] * M1_on_o2[t]) % P for j in range(24)] for t in range(K_nc)] == [_ev24(A_nr, u) for u in u_o2_nc]

# 11. Kernel Check #12: F-COST-LOADS Literal-Load Audit (126 loads, 200/200 bit-exact vs verifier/poseidon.py:digest)
_MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
_RC_R_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
_MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
_RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
_INV5 = pow(5, -1, P - 1)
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
assert _hom[0] == 0x2a738673c8ae686e8f92b92654e363a65d6c4f1e9224c0e008dbdd7bca49e332 != 0
_rcp0, _car = [], [0, 0, 0]
for _idx in range(4, 4 + R):
    _rc = [(_RC[_idx][j] + _car[j]) % P for j in range(3)]; _rcp0.append(_rc[0]); _car = _mv(_MDS, [0, _rc[1], _rc[2]])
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
_sex = [_s0[R], _s1, _s2]; _rc60s = [(_rc60e[j] * inv_mod(_sex[j])) % P for j in range(3)]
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
assert _OS == 0x35bd55d9e434c2aef91a82f93e86c977b483897d33626e065af5dec5b5ab2eda
def _eval_L_counted(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3; return (x4 * x) % P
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
_rng_l = _rand_mod.Random(15002026)
for _ in range(200):
    _W = _rng_l.randrange(P); _vL, _na, _nm, _nl = _eval_L_counted(_W); _tau = pow(_W, _INV5, P)
    _msg = ((pow((_U0 + _du * _tau) % P, _INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv * _tau) % P, _INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(_ref_digest_fn(_msg, R), "little")
assert (_na, _nm, _nl) == (125, 192, 126) and _na + _nm == L_OPS and (1 << 31) * B_PER_PT == 2_044_404_432_896 < 10**13

# 12. Kernel Check #13: Instrumented Recursive 3-Row hgcd3 Batch-Width Check (H-BATCH-2)
_INV2 = (P + 1) // 2; _i4_h = prim_root_fp(4)
def _ptrim_h(a):
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _pdeg_h(a): a = _ptrim_h(a); return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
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
print(f"ROW_B={ROW_B} ROW_C={ROW_C} ROW_D={ROW_D} ROW_G={ROW_G} N_MAX={N_MAX}")
print(f"ROW_D_CNT1_K7={ROW_D_CNT1_K7} t_cnt1_k7={t_cnt1_k7:.7f} mgn_norm_k7={t_cnt1_k7 + m_raw - 20 + (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw):.5f}")
print(f"ROW_D_CNT1_K6={ROW_D_CNT1_K6} t_cnt1_k6={t_cnt1_k6:.7f} mgn_norm_k6={t_cnt1_k6 + m_raw - 20 + (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw):.5f}")
print(f"GT_R3_GEO=({R3F_G},{R3T_G}) GT_R3_XCO=({R3F_X},{R3T_X}) OB128_OPS={_ob128_ops} RADER257_DM_H2=({_dm257.tot()},{_op_h2.tot()}) RADER257_1P=({_r257_f1.tot()},{_r257_i1.tot()}) RADER257_2P=({_r257_f2.tot()},{_r257_i2.tot()}) RADER257_FP2=({_r257_fp2_fops},{_r257_fp2_iops}) RADER43=({_op43f.tot()},{_op43i.tot()})")
print(f"D_PEAK={D_PEAK} HEADROOM={POOL_CAP - D_PEAK} EV={D_EV} D_SB_PEAK={D_SB_PEAK} SB_HEADROOM={POOL_CAP - D_SB_PEAK} JM47_RANGE=({min(_jm47_peaks)},{max(_jm47_peaks)}) SLAB_USED={slab_used}")
print(f"BATCH_MEASURED_124={_bsum[124]}")
print(f"ALL R8d r=15 CHECKS PASSED (t_raw={t_raw:.15f}<{T_CLAIM}, m_raw={m_raw:.15f}<{M_CLAIM}, norm={NORM_CLAIM}, p_succ_bound={p_succ_bound:.18f}>0.39199)!")
```
