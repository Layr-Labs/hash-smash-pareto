# Ordinary Collision Bound for Orchard Poseidon `r = 14` (`poseidon-orchard-r14-prefix-v1`) -- Revision R9

**Target:** `poseidon-orchard-r14-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 14` partial rounds `4..17`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(14) = 216 + 21 * 14 = 510`), projected by `hashsmash-orchard-tm-v1`.
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 53.492189868481` (`N_MAX = 6,461,358,831,703,182,466` primitive ops; raw `log2(N_MAX / 510) = 53.492189868480232`, `+7.665e-13` bits IEEE-754 ceil_f64_12dp margin)
- `memory_log2_bytes = 52.438800501000` (`FOOTPRINT = 6,104,525,151,666,176` B; raw `log2(FOOTPRINT) = 52.438800500999791`, `+2.110e-13` bits IEEE-754 ceil_f64_12dp margin)
- `preprocessing_log2 = 20` (offline constant derivation `<= 1,000,000` ops strictly for tiny scalars, explicitly summed into `N_max`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `53.492189868481 + max(0, 52.438800501000 - 20) = 85.930990369481` (**`-0.016879562193` bits** vs own live `#1` `a8ee232c` at `85.947869931674`).

---

## Revision S15 Reconciliation Addendum (Exact Prose-Synced S14) (100%-Sound; Supersedes Legacy Headline/Table Numbers Below)

Built directly from own live `#1` `a8ee232c-d183-495d-88d0-ce5ebaae1c99` (`85.947869931674`), S15 preserves `POOL_CAP = 4 * B_N1`, `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`, full `ob32`, `TwoEndedArena`, `p_succ`, `certificates/*`, `experiments/*`, and all heuristic IDs/scopes, applying only exact bit-exact changes: pure `ob128m = IDFT_128(D_br * DFT_128(x))` static `w_128^0 = 1` skip (`3,200 -> 2,946`, `-254` ops/block); legacy arbitrary `2.2` / `35/16` floor removed (`hp >= 0` retained, bottom-pass `w^0 = 1` discount once); tight `1 MiB`-aligned `SLAB_D = 586,347,970,560` B.

| Quantity | Exact S15 Value |
| --- | ---: |
| `ROW_B` | `54,255,757,908,517,462` |
| `ROW_C` | `4,217,234,147,063,763,570` |
| `ROW_D` | `2,189,748,926,729,898,140` |
| **`N_MAX`** | **`6,461,358,831,703,182,466`** |
| `SLAB_D` | `586,347,970,560` |
| **`FOOTPRINT`** | **`6,104,525,151,666,176`** |
| `time_log2` (`ceil_f64_12dp`) | **`53.492189868481`** (raw `53.492189868480232`, `+7.665e-13` b) |
| `memory_log2_bytes` (`ceil_f64_12dp`) | **`52.438800501000`** (raw `52.438800500999791`, `+2.110e-13` b) |
| **`normalizedTimeMemoryLog2`** | **`85.930990369481`** (`-0.016879562193` b vs `a8ee232c`) |

- `cnt = 1, k <= 7` fallback (S15): raw `85.950713732083`, margined **`85.950713732084`** (`+0.002844` b vs `a8ee232c`)
- `cnt = 1, k <= 6` fallback (S15): raw `85.970838955109`, margined **`85.970838955110`** (`+0.022969` b vs `a8ee232c`)

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 14)`:

1. **Field:** Prime field `F_p` with Pallas modulus
   `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (approx `2^254`).
2. **Domain & Output:** Canonical 64-byte input encoding two field elements `(nk, rho) in [0, p)^2` in 32-byte little-endian format (noncanonical encodings `>= p` are rejected). Initial state is `[nk, rho, 2^65]`. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..17` (S-box `x^5` on lane 0 only), and full rounds `60..63`, with pinned round constants and dense `3 x 3` MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of final coordinate 0. An ordinary collision requires two distinct canonical pairs `(nk_1, rho_1) != (nk_2, rho_2)` with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted in Appendix A):**
   - `gcd(5, p - 1) = 1`, so `x -> x^5` is a bijection on `F_p` with inverse `x -> x^{d_5}` where `d_5 = 5^-1 mod (p - 1)`.
   - Exact 2-adicity of `p - 1`: `2^32 || (p - 1)` (`(p - 1) mod 2^32 == 0` and `(p - 1) mod 2^33 == 2^32 != 0`). No real `F_p` transform ever uses `2^33`.
   - Smooth real divisors of `p - 1`: `3 * 2^32 | (p - 1)`. Note `(p - 1) mod 7 == 4 != 0` and `(p + 1) mod 7 == 6 != 0`, so Rader-43 uses exact `7 x 7` schoolbook cyclic convolutions inside Good-Thomas `3 x 7 = 21` (Section 6.1, Appendix A Check #4) rather than assuming `7 | (p - 1)`.
   - Smooth divisors of `p + 1`: `2 * 43 * 257 | (p + 1)`.
   - Smooth divisors of `p^2 - 1`: `2^33 * 3 * 43 * 257 | (p^2 - 1)`, enabling exact `1.0x`-storage Real-to-Hermitian 1D transforms over `F_{p^2} = F_p[u]/(u^2 - 5)` (since `5^{(p-1)/2} == -1 mod p`).
   - Normalization denominator: `C(14) = 216 + 21 * 14 = 510` primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, and `C_0 = (2^65 + c_{0,2})^5 in F_p`. Because `x -> x^5` is bijective on `F_p`, `(U, V) <-> (nk, rho)` is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms
`L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}` for `j in {0, 1, 2}`.
The `2 x 2` determinant `M_{1,0} M_{2,1} - M_{2,0} M_{1,1} != 0 mod p` defines a unique base point `(U_0, V_0)` with `L_1(U_0, V_0) = L_2(U_0, V_0) = 0`. Setting `(d_u, d_v) = (M_{0,1}, -M_{0,0})` yields `L_0(U_0 + d_u tau, V_0 + d_v tau) = kappa_0` (constant in `tau`), while `L_1 = delta_1 tau` and `L_2 = delta_2 tau` with `delta_1, delta_2 != 0 mod p`.

Applying round-1 S-boxes yields `(kappa_0^5, delta_1^5 tau^5, delta_2^5 tau^5)`. Substituting `W = tau^5` (bijective in `tau`), the state after round-1 MDS is strictly affine in `W`: `S^(1)(W) = a + W * b in F_p^3`. The map `mu: F_p -> [0, p)^2` via `tau = W^{d_5}`, `U = U_0 + d_u tau`, `V = V_0 + d_v tau`, `nk = U^{d_5} - c_{0,0}`, `rho = V^{d_5} - c_{0,1}` is injective: distinct `W_1 != W_2` produce distinct canonical 64-byte messages `mu(W_1) != mu(W_2)`.

The remaining permutation consists of 2 full rounds (`2, 3`), `r = 14` partial rounds (`4..17`), and 4 full rounds (`60..63`), totaling `2 + 14 + 4 = 20` S-box layers. Thus the digest along the line is a univariate polynomial `F(W) in F_p[W]` of degree at most `D = 5^20 = 95,367,431,640,625`. Direct highest-power propagation on the deployed Orchard/Pallas constants confirms the leading coefficient is nonzero:
`f_D = 0x1f0b7980371e1f953f50dd634243907612c3e73ccce47f1e4604a1925ced1849 != 0 mod p`.

### 2.2 Odd-Part Differencing

For a uniformly random centre `c in F_p` drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of `F(c + s)`:
`F(c + s) - F(c - s) = 2 s * g_c(s^2)`, `deg(g_c) = m = (D - 1)/2 = 47,683,715,820,312`.
The leading coefficient of `g_c(t)` is `f_D != 0` (independent of `c`), so `deg(g_c) = m` identically for every `c in F_p`. Let `g_tilde_c(t) = f_D^-1 g_c(t)` be monic. Any root `S in F_p*` of `g_tilde_c(S) = 0` that is a quadratic residue (`S = s^2`, `s != 0`) gives `W_1 = c + s != c - s = W_2` with `F(W_1) = F(W_2)`, hence an exact ordinary collision `(mu(W_1), mu(W_2))` on `poseidon-orchard-r14-prefix-v1`.

Because `S in F_p*` is a nonzero quadratic residue if and only if `S^{(p-1)/2} = 1`, the usable roots are precisely the roots of `gcd(g_tilde_c(t), t^{(p-1)/2} - 1)`. Since `p - 1 = 2^32 Q_odd` with `Q_odd = (p - 1)/2^32` odd (223 bits, popcount 46, 128 consecutive zero bits immediately following bit 222, asserted in Appendix A), `(p - 1)/2 = 2^31 Q_odd`. Applying 31 Graeffe squaring steps produces the degree-`m` monic polynomial `g^(31)(Y)` whose roots are the `2^31`-th powers of the roots of `g_tilde_c`:
`g^(k+1)(t^2) = (-1)^m g^(k)(t) g^(k)(-t)`, `k = 0..30`.
Then `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` is strictly square-free (since `p` does not divide `Q_odd`) and splits completely over `F_p*` with `1 <= deg(G) <= k(c)` whenever `g_tilde_c` has `k(c) >= 1` nonzero quadratic-residue roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on an explicit 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes counted inside memory footprint):
- **Unit charges (weight 1 each, divided once by `C(14) = 510` at the end):** canonical `F_p` addition, subtraction, multiplication; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw.
- **No unit-cost inversion or exponentiation:** every `x^5` costs 3 `F_p` multiplications; batch inversion uses Montgomery's trick (`3` MULs per element plus one scalar Fermat inversion); offline tiny-scalar derivation (`<= 1,000,000` ops, `preprocessing_log2 = 20`) is explicitly summed into `N_max`.
- **Memory (`memory_log2_bytes`):** Total bytes equal peak live two-ended pool extent (`max(Stage C, Stage D)`) plus static working slab (`SLAB_D = 586,347,970,560` B) plus conservative code/register/constant allocation (`2 MiB = 2,097,152` B).
- **Register-resident radix-2 pass costs** (`k in {1..7}`, holding ONE `2^k`-word block plus `2^k - 1` distinct block twiddles plus `1` scratch temp inside `2^k + (2^k - 1) + 1 <= 256` field registers, streaming sequentially over `cnt` slices in RAM):
  - `OB_CONST[k] = 2 * (2^k - 1) + 15` (`k = 7..1`: `269, 141, 77, 45, 29, 21, 17`), dominating (`>=`) `(2^k - 1) + 4k` for all `k = 1..7` and dominating (`>=`) `2k + (2^k - 1) + 15` for all `k >= 3` (at `k = 1, 2`, `OB_CONST` is `17, 21` vs `18, 22`, sitting 1 op below and explicitly asserted in Appendix A rather than claiming strict dominance). `OB_PER_POS[k] = 2 * 2^k + 3 * k * 2^{k-1}` (`k = 7..1`: `1600, 704, 304, 128, 52, 20, 7`).
  - **Per-slice loop control (with explicit `+cnt` base-pointer advance):**
    `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt`
    (`4,229` at `cnt = 3,072`, `1,413` at `cnt = 1,024`, `361` at `cnt = 257`, `13` at `cnt = 2`, `9` at `cnt = 1`). The `+cnt` term charges 1 explicit base-pointer advance op per streamed slice; within-slice stride offsets and 8-way unrolled group base offsets are immediate displacements folded into loads/stores.
  - **Per-slice `k = 7` extra overhead:** `K7_SLICE_EXTRA = 4` is charged **literally per slice (`4 * cnt`)** whenever `k == 7` (NOT once per block).
  - Per-block call cost:
    `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + (4 * cnt if k == 7 else 0)) + 2`.
  - For Stage C/D `pow2_c` / `r3p2_c`, the ledger charges `honest_perword(a, eff_cnt) - 1.5*a` (`hp >= 0`, zero floor) using exact DP `col_pass_ops` at explicit legal batch widths (`cnt = 2` for Stage D real 1D nodes `Q = 1` with `k <= 6` only; intrinsic `eff_cnt = min(1024, cnt * Q)` when a Hermitian 1D node is divisible by `Q in {257, 43*257}`; `cnt = 1` strictly sequential for C2N Newton `k <= 42`; `cnt = min(B, 1024)` / `min(n2, 1024)` for C2N 2D `k >= 43`).
  - **Forbidden configuration:** Simultaneous `k = 7, cnt >= 2` resident in registers (`2 * 128 + 127 + 1 = 384 > 256` field regs) is explicitly forbidden and asserted against in Appendix A Check #2b and `_c_row_pure`.
- **Scaling-constant & non-resident leaf-constant audit (`r = 14` R9):** Unlike TFT-based rungs, `r = 14` Stage C uses pure power-of-2 `58/64` (`ob128m`), so `TOP7_prime` (`1/2..1/64`) is NOT invoked (`0` calls). All scaling constants and non-resident leaf constants actually used in `r = 14` R9 are metered with real `_OpC` counters in Appendix A: `r3-ob64` (`c3_re, c3_im` in `34` const regs, `2,467` ops), `ob128` (`1,600` ops, `0` scaling consts, `155 <= OB_CONST[7] = 269`), `ob128m` (streamed `D_br`, `128` RAM loads billed, `2,946` ops), `DFT_3` (`1/2, S3` resident in `8 <= 256` regs, `16` ops/3-vec = `5.333 <= 5.70` ops/w charged; `18` ops even if non-resident), `Rader-257` (`W_256, W_256^-1, cos_hat, sin_hat` loads billed, `6,978 <= 7,196 <= 30 * 257`), `Rader-43` (`c3_r43, c3_i43, c3i_i43, 1/43, 2/43, BETA`, `42` kernel loads + `21` sign negs billed, fwd `1,005` / inv `1,032` `<= 25.5 * 43 = 1,096.5`), `O_2` `combine`/`uncombine` (`sc, sc_inv, 1/5, BETA, 256 z_pows, 514 ld, 514 st, 128 ctrl, 1 sc step` billed, `3,464` / `3,467 <= 7 * 514 = 3,598`), and 3-row/2-row CRT (`I4, BETA`, `1/(4M)` & `1/(2M)` folded into inverse `1/M` scale: `t1 = 127.031M <= 144M`, `t2 = 126.702M <= 144M`, `outer = 151.031M <= 162M`).

### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int; Zero Simultaneous `k = 7, cnt >= 2`)

Every `col_pass_ops(k, nb, cnt)` call holds **one** `2^k`-word block in registers at a time and streams sequentially over `cnt` slices in RAM. In-place 3-instruction butterflies require exactly `1` scratch field register (`DIF`: `t = u - v; u = u + v; v = t * w`; `DIT`: `v = v * w; t = u - v; u = u + v; v = t`):

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| Streamed `ob128` (`k = 7`, any `cnt`, 1 slice resident) | `128` | `127` | `1` | **`256`** | `<= 24` |
| Resident-table `ob128` (`k = 7, cnt = 1`, `H-BATCH-2` fallback Stage D `j = 8..33`, 1-scratch) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob128m` (streamed `D_br`, shared GS-DIF tw) | `128` | `63` | `1 + 1` | **`193`** | `<= 24` |
| `geo_ext` Pass 0 (`k_io = 6`, `Lx = 8,192`) | `64` | `63` | `4 twist + 2` | **`133`** | `<= 24` |
| `x_conv` Pass 0 (`k_io = 7`) load/twist (`<= 58` live) | `58` | `127` | `4 twist + 2` | **`191`** | `<= 24` |
| `x_conv` Pass 0 (`k_io = 7`) `L0..L6` (twist spilled) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `DFT_3` (`1/2, S3` resident) | `3` | `2` | `3` | **`8`** | `<= 16` |
| `Rader-257` (sequential even/odd `M = 128`) | `128` | `63` | `2` | **`193`** | `<= 24` |
| `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` consts) | `43` | `42` | `10` | **`95`** | `<= 24` |
| `O_2` `combine`/`uncombine` (streaming `257`-slice pairs) | `4` | `6` | `8` | **`18`** | `<= 24` |
| `eval_L_r14` (`121` literal loads/call billed) | `15` | `0` (or `121` res.) | `0` | **`15` (`136`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

The `ob128` (`k = 7`) metered simulation in Appendix A Check #2b verifies `_ob128_ops == 1600 == OB_PER_POS[7]`, `_tw7_muls == 16 * 127`, `128 + 127 + 1 == 256 <= 256`, `tw`-build phase `21 + 127 + 2 = 150 <= 256`, `155 <= OB_CONST[7] = 269`, and rejects simultaneous `k = 7, cnt = 2` (`384 > 256`). All integer loop/address/stride variables stay inside the `131`-word integer register file (`<= 135`).

---

## 4. Stage B: `305`-Op + `121`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`120 ADD + 185 MUL = 305` Arithmetic + `121` Literal Loads)

Using Grassi et al.'s sparse partial-round MDS factorization (USENIX Security 2021), push all partial-round lane-1 and lane-2 round constants forward into round 60 and factor each partial round backwards from round `17` down to round `4`. Propagating diagonal lane scales removes `14` S-box output MULs, `2` round-`k=0` MULs, `3` round-2 slope MULs, `12` full-round column-0 MULs, and `11` MULs + `4` ADDs in round 63 (`OUTSCALE = M_63_s[0][0] = 0x10c89f576eddb8efc02b50172dbd203188af006521374d37cad0df3a842ac8bb`, folded into Stage B scaling).

Counting every round explicitly (`24` round 2, `27` round 3, `10` partial round `k = 0`, `12` each partial rounds `k = 1..13`, `72` full rounds `60..62`, `16` round 63 output row), `L(W)` executes exact **`120 ADD + 185 MUL = 305` arithmetic ops plus `L_LOADS(14) = 5 * 14 + 51 = 121` nontrivial constant-literal loads** (`113` distinct, zero `{0, 1}` literals; `306` core + `122` loads incl. `OUTSCALE` inside the probe). `F-COST-LOADS` is metered and verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 14)` in Appendix A Check #12. Embedded `(P, MDS, RC)` constants are pinned via SHA-256 (`85dd0341a2945b064c177d58a9c981ed3a8499330eacb7bd7de721d8b45fe8d8`) matching `pareto/orchard-pallas-constants.json` and `verifier/poseidon.py:parameters()`.

### 4.2 Stage B Evaluation Domain & Exact Cost

Let `H in F_p*` have order `h = 3 * 2^32 = 12,884,901,888` and `H' = H^2` have order `h' = 3 * 2^31 = 6,442,450,944`. Set `K = ceil((m + 1) / h) = 3,701` and `n1 = K * h = (2K) * h' = 47,687,021,887,488`. Evaluating `g_tilde_c(s^2) = (OUTSCALE / (2 f_D)) * s^-1 (L(c + s) - L(c - s))` bills all `121` literal loads per call (`B_PER_PT = 2 * (305 + 121 + 29) + 8 = 918` ops/pt), followed by one Graeffe-domain extension `EXT_GR` (recomputed with `loop_ctrl(+cnt)` and `K7_SLICE_EXTRA = 4 * cnt`) plus `2 * n1` margin:
`ROW_B = 918 * n1 + EXT_GR + 2 * n1 = 54,255,757,908,517,462` ops.

---

## 5. Stage C: Value-Domain Montgomery Exponentiation (`r14_r8` Unchanged Architecture, `+cnt` & `4 * cnt` Recomputed)

Stage C retains `r14_r8`'s exact architecture unchanged (recomputed strictly under `loop_ctrl(+cnt)` and per-slice `K7_SLICE_EXTRA = 4 * cnt`):
1. **31 Value-Domain Graeffe Steps:** `7 * n1` folded Graeffe scaling + `EXT_GR` + `10^15` ops/step slack, followed by full interpolation of `g^(31)` to `O1` (`INNER_F_TOT + GEO_EXT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^43`):** Runs before allocating `R_O1`/`R_O2` (`4 * 32 * 2^43 <= 2 * B_N1`, peaking at `3.0 * n1 < 4.0 * n1`): Newton reciprocal `k = 10..43` (`cnt = 1` strictly sequential for 1D `k <= 42`, zero-truncation 2D for `k = 43`), `q_0` and `M_1^* = M_1 - q_0 g^(31)` (`2^9 + 1` overlap-add chunks of length `2^35`), `q = floor(Y^{2^43} M_1^* / g^(31))` (length `2^44`), `q(O1)` + `q_0(O1)` (`EXT_SQ`), exact `R_0(y) = -(y^{2^43} q_0(y) + q(y)) g^(31)(y)` on `O1` (Appendix A Check #7), batch inv of `G_{O1}` (`9 * n1`), and `R_0: O1 -> O2` (`EXT_SQ`).
3. **`179` Zero-Scaling Montgomery Squaring Steps + Exit:** `A1_til, k1_til` on `O1` and `A2_til, G2_til, e2_til` on `O2` cancel all Lagrange and `1/h` factors from both Toeplitz passes (Appendix A Check #11): `134` bit-0 steps at `13 * n1` and `45` bit-1 steps at `15 * n1`, plus exit (`11 * n1`).
4. **Port A Inner `r3-ob64` + Pure Power-of-2 `58/64` Outer `V^T D V` FFT:**
   - Standard `X^h - 1` `r3-ob64` (`2,467` ops per `192`-pt block, `229 <= 256` regs incl. `e2_til`; native-coset `X^h - u_k^h` honestly rejected in Check #10 with `+447/192` penalty) + `1024`-coset batched middle passes (`a = 32`: `(7, 7, 6, 6)`, `a = 31`: `(7, 6, 6, 6)`): `INNER_F_TOT = 2,860,970,393,325,248`, `INNER_H_TOT = 2,788,466,698,198,400`.
   - Outer `58/64` pure power-of-2 `V^T D V` (`geo_ext`: `Lx = 8,192, k_io = 6, M_act = 7,424`, `133 <= 256` regs; `x_conv`: `Lx = 16,384, k_io = 7, M_act = 14,848`, `191`/`256` regs; exact `Fwd L0 = K_in - 1`, exact `Trans L0 = 2 * K_in - 1`, single `M_act` store/load, explicit zero-fill & twist steps, streamed `D_br` `ob128m = 2,946`, `193 <= 256` regs, `VCNT = 3,072`): `GEO_EXT = 4,485,779,518,682,030`, `X_CONV = 4,806,764,375,631,702`.

Exact Stage C totals:
- `EXT_SQ = 10,207,720,305,332,526`, `EXT_GR = 10,383,697,772,028,502`
- `C_GRAEFFE = 370,589,464,594,475,736`
- `C_STEP1 = 51,595,503,888,075,580`
- `C_LOOP = 3,769,623,401,211,102,804`
- `C_EXIT = 25,425,777,370,109,450`
- **Total `ROW_C` = `4,217,234,147,063,763,570`** ops.

---

## 6. Stage D: Pure 1D 3-Row (`X^M - 1, X^M + 1, X^M - i`) `k <= 7` Half-GCD (`J_MAX = 43`, `DROP_FROM = (44, 44)`)

### 6.1 3-Row CRT, Why `J_MAX = 43` (Not `45` or `44`), `W_{2^33}` Split at `j = 41`, and Verified `Rader-43`

Stage D upgrades `r14_r8`'s hybrid 1D/2D `k <= 6` recursion (`2,292,598,102,677,796,742` ops) to the **pure 1D 3-row `(X^M - 1, X^M + 1, X^M - i)` `k <= 7` streamed `ob128` Half-GCD** over smooth divisors of `p^2 - 1` (`4 * M_j | p^2 - 1`, zero truncated-FFT discount, `loop_ctrl(+cnt)`, `K7_SLICE_EXTRA = 4 * cnt`, conservative `ODD_C = {3: 5.7, 43: 25.5, 257: 30.0}`):
- **Levels `j = 8..32`:** Purely real `M_j = 2^(j-2)` (`cnt = 2`, **`k <= 6` strictly**; zero `k = 7` on real `cnt = 2`).
- **Level `j = 33`:** Purely real `M_33 = 2^31` (`cnt = 2`, `k <= 6`, conservative `ex33 = 4`, asserted strictly greater than the true `W_{2^33}` Row-2 even/odd split in Appendix A).
- **Levels `j = 34..41`:** Hermitian `M_j = 257 * 2^(j-10)` (`Q = 257`, `eff_cnt = min(1024, cnt * 257)`, streamed `k <= 7` in `256` regs). At **`j = 41`** (`M_41 = 257 * 2^31 = 551,903,297,536`, `4 * M_41 = 257 * 2^33`), `W_{2^31}, W_{2^32} in F_p` give real `c0 = 48,937,973,321,793` and `c1 = 49,489,876,619,329`, while Row 2 (`X^M - i`) needs `W_{2^33} = C41 * u in F_{p^2}` (`5 * C41^2 = G0_41`, `(C41 * u)^{M_41} == I4`). We charge Row 2 honestly via the **even/odd real split**: `c2 = 2 * _c_row_pure(257 * 2^30) + 7 * M + 2 * M = 53,066,217,300,098` (`+3.58T` over `c1`), verified bit-exact over Pallas `F_{p^2}` with full `_OpC`-metered `o2_combine_slice = 3,464` and `o2_uncombine_slice = 3,467 < 3,598 = 7 * 514` in Appendix A Check #4d.
- **Levels `j = 42..43`:** Hermitian `M_42 = 3 * 43 * 257 * 2^25 = 1,112,430,084,096` and `M_43 = 3 * 43 * 257 * 2^26 = 2,224,860,168,192` (`Q = 43 * 257`, `eff_cnt = 1,024`, streamed `k <= 7` in `256` regs; `ok = True` from `42 -> 43` since `M_43 = 2 * M_42`, while `33 -> 34` and `41 -> 42` set `ok = False` and pay full `m1_r1`/`m2_r2`). Because `a = 26`, `4 * 2^26 = 2^28 <= 2^32`, so `W_{4 * M_43}` has its 2-part in `F_p` and `43 * 257` Hermitian (no `W_{2^33}` split at `j = 42` or `j = 43`; `c2 = c1 = c0 + M`).
- **Why `J_MAX = 43, DROP_FROM = (44, 44)` (NOT `45` or `44`):** Under exact `TwoEndedArena` simulation with `G_O1 + outer_a = 2 * B_N1 = 3.052 PB` live on `L`, `J_MAX = 45` (`M_45 = 8.899T`, `BM = 284.78 TB`) overflows `POOL_CAP = 6.104 PB` even when dropping (`11.021 PB` at `DR = (45, 45)`), and `J_MAX = 44` (`M_44 = 4.450T`, `BM = 142.39 TB`) overflows both with full caching (`8.173 PB`) and under single-buffer streamed `ar_sb` even at `DR = (38, 38)` (`6.754 PB`; all three OOM proofs are asserted directly in Appendix A). Selecting **`J_MAX = 43, DROP_FROM_R0 = 44, DROP_FROM_R1 = 44`** keeps full `M1r0`/`M1r1` caching with zero re-transforms, yielding `D_PEAK = D_SB_PEAK = 5,609,979,981,594,624` B (**`493.96 TB` headroom** below `POOL_CAP = 6,103,938,801,598,464` B) and full 3-row outer `M_43` cache peak `4,618,270,959,206,400` B (`1,485.67 TB` headroom).
- **Verified `Rader-43` Kernel (`<= 25.5` ops/w, Appendix A Check #4):** Good-Thomas `3 x 7 = 21` even/odd split (`(-1)^j` turns odd negacyclic length-21 into cyclic because `21` is odd) with schoolbook `7 x 7` cyclic convolutions (respecting `(p - 1) mod 7 = 4 != 0`). With ALL `42` kernel loads, `3` radix-3 constant loads, `21` sign negations, `43` loads, and `43` stores metered via `_OpC`: forward **`1,005` ops (`23.372 <= 25.5` ops/w)**, inverse **`1,032` ops (`24.000 <= 25.5` ops/w)**, `95 <= 256` field regs, bit-exact vs direct `F_{p^2}` DFT-43.
- **Verified `DFT_3` (`16` ops/3-vec `<= 5.70` ops/w) & `Rader-257` (`6,978 <= 7,196 <= 30 * 257`):** Both metered via `_OpC` and bit-exact in Appendix A Check #4.
- **Exact `_OpC`-Metered 3-Row Linear Budgets (`t1 = 102/144 * M`, `t2 = 84/144 * M`, `outer = 120/162 * M`, Zero Undercharges):** Rather than relying on an un-metered `92M`/`108M` rule or an extra `4*c2` outer term, Appendix A Check #4c executes a complete Hermitian `3`-row `(X^M - 1, X^M + 1, X^M - i)` CRT (`M_toy = 258 = 2 * 3 * 43`, `1.0x` Frobenius-closed storage: `6` real bins + `126` conjugate pairs, `1/(4M)` on rows 0/1 and `1/(2M)` on row 2 folded into the inverse `1/M` scale so `M1` remains unscaled, verifying `ok = True` child-to-parent `X^{129} - 1, X^{129} + 1 -> X^{258} - 1` partition):
  - `t1` (`apply_inv`): fold `18M` + 3-row `2x2` matvec `84M` (`42M` real) + 3-row CRT `26M` = `128M` (`86M` real; metered `32,774 / 258 = 127.031M`), plus `+16M` boundary-peel/ctrl slack -> **`144M` (`102M` real)**.
  - `t2` (`mat_mul` 2-row CRT): 2-row `2x2 x 2x2` matmul `104M` (`44M` real) + 2-row CRT `24M` = `128M` (`68M` real; metered `32,689 / 258 = 126.702M`), plus `+16M` slack -> **`144M` (`84M` real)**.
  - `outer` (`66` windows, `rem_deg = 156 <= 256`): explicit `4 * (c0 + c1 + c2)` `M_j` pre-transform once per window + per chunk `4 * (c0 + c1 + c2)` + `t1` (`128M`) + full overlap-add (`24M`, metered `6,192 / 258 = 24.000M`) + `+10M` ctrl/peel slack -> **`162M` (`120M` real)** (total metered `151.031M < 162M`).

### 6.2 Exact Level-by-Level Node Costs (`j = 31..43`)

| Level `j` | `M_j` | Factors | `node_D[j]` (exact ops) |
| ---: | ---: | --- | ---: |
| `31` | `536,870,912` | `()` | `24,765,027,351,520` |
| `32` | `1,073,741,824` | `()` | `52,173,884,030,944` |
| `33` | `2,147,483,648` | `()` (`ex33 = 4`) | `110,620,065,563,616` |
| `34` | `4,311,744,512` | `(257,)` | `235,988,853,953,000` |
| `35` | `8,623,489,024` | `(257,)` | `496,643,164,154,864` |
| `36` | `17,246,978,048` | `(257,)` | `1,043,456,143,417,344` |
| `37` | `34,493,956,096` | `(257,)` | `2,188,929,722,533,920` |
| `38` | `68,987,912,192` | `(257,)` | `4,585,249,927,438,432` |
| `39` | `137,975,824,384` | `(257,)` | `9,600,613,453,415,648` |
| `40` | `275,951,648,768` | `(257,)` | `20,074,501,409,247,712` |
| `41` | `551,903,297,536` | `(257,)` (Row-2 `W_{2^33}` split) | `41,951,006,891,159,016` |
| `42` | `1,112,430,084,096` | `(3, 43, 257)` | `89,161,803,358,643,928` |
| `43` | `2,224,860,168,192` | `(3, 43, 257)` | `187,014,487,489,685,936` |

### 6.3 `H-BATCH-2` Enumeration & Transparent `cnt = 1` Sensitivity Table

Inside every Stage D real node (`j = 8..33`, zero cross-sibling batching), five simultaneous same-length groups are verified on toy `deg-60` and `deg-124` recursive `hgcd3` trees in both Appendix A Check #13 and replay-bound, organizer-executable `experiments/exp_r14_probe.py` (`t_idx == 0`, `hgcd_min_bw = 2`, `>= 2` distinct `(n_in, Mr)` shapes, exact `gcd` recovery): `apply_inv_fwd_M1_ab` (`>= 4`, measured `6..6`), `apply_inv_inv_r0_r1` (`>= 2`, measured `2..2`), `mat_mul_fwd_M1_M2` (`>= 4`, measured `8..8`), `mat_mul_inv_R00_R11` (`>= 4`, measured `4..4`), and `q_mul_inv_QR1` (`>= 2`, measured `2..2`). Full-scale `j = 8..43` scheduling and memory co-residency remain unexecuted (`H-BATCH-2` disclosed in `claim.json`).

**Even if `H-BATCH-2` fails completely (`cnt = 1` across `j = 8..33`, `k <= 7` resident `256` regs), `r14_r9` still beats live `#1` `c197f92a` (`85.97089`) by `-0.00182` bits:**

| Stage D Schedule | `ROW_D` (ops) | `N_max` (ops) | `t_raw` | Raw `norm` | Margined `norm` (`+7.665e-13 t, +2.110e-13 m`) | Delta vs `c197f92a` (`85.97089`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Claimed (`cnt = 2`, `k <= 6` for `j <= 33`)** | **`2,189,748,926,729,898,140`** | **`6,461,358,831,703,182,466`** | `53.492189868480232` | `85.94787` | **`85.930990369481`** (claimed) | **`-0.02301 b`** |
| Fallback (i): `cnt = 1, k <= 7` (resident `256` regs) | `2,278,689,991,492,763,908` | `6,625,792,403,022,773,442` | `53.5284453` | `85.96737` | `85.96907` | **`-0.00182 b`** |
| Fallback (ii): `cnt = 1, k <= 6` (`ob64` only, `129` regs) | `2,370,705,285,086,481,080` | `6,717,807,696,616,490,614` | `53.5483428` | `85.98726` | `85.98896` | `+0.01807 b` (`-0.08275 b` vs `835866b5`) |

**Deterministic abnormal-path cap (`F-EVAL-FAILURE-PATH`):** Every Stage D Euclidean step checks `deg(q) <= 1`, Stage E entry checks `deg(h) <= 64`, and Stage E enforces `T_max = 512`. Any violation immediately halts and returns `ABORT` strictly within `N_max` and `FOOTPRINT` (Appendix A Check #9).

---

## 7. Stages E, F, G and Online Materialization of Large Tables

- **Stage E (`ROW_E = 10^14`):** Finite Cantor-Zassenhaus on square-free completely split `h(Y) = gcd(G, Y^Q_ODD - 1)` (`1 <= deg(h) <= 64`, LIFO worklist, `T_max = 512`, `64`-draw coin cap `eps_coin_E <= 512 * 2^-64 = 2^-55`, worst-case ops `<= 6.144e9 << 10^14`, scratch `< 32,768` B `<< CODE_REGS`, exact `P`-based integer binomial tail `eps_CZ < 2^-242` verified in Appendix A).
- **Stage F (`ROW_F = 10^13`):** Exact `2^32`-th root lift `s_0 = y^{u_32}` scanning `s_j = s_0 xi^j` (`j in [0, 2^31)`) and calling `L` twice (`121` literal loads billed per call: `2^31 * 2 * (305 + 121 + 30) = 1,958,505,086,976 << 10^13`).
- **Stage G (`ROW_G = 1,003,294`, `F-COST-04`):** Six `5^-1` exponentiations (`6 * _pow_ops(INV5) = 6 * 377 = 2,262` ops) + `12` affine ops + two reference `verifier/poseidon.py:digest(..., 14)` checks (`2 * 510 = 1,020` ops) + `1,000,000` offline tiny-scalar derivation cap (`preprocessing_log2 = 20`, `0` B advice).
- **Online Materialization (`ROW_SETUP_ONLINE = 10^13` ops):** Sequential twiddle generation, `Rader-43`/`Rader-257` tables, online `6 x 6` Vandermonde `V^-1` (`<= 532` ops, `1,152` B), and both `D_br` diagonals (`< 100,003,395,092 << 10^13` ops).

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(14) = 510`) & Comparison vs Live `#1` `R8` (`c197f92a`)

| Stage | Description | Live `#1` `R8` (`c197f92a`) | **This Package (`S15`)** | Share |
| --- | --- | ---: | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `6x6 V^-1`, both `D_br` diagonals | `10,000,000,000,000` | **`10,000,000,000,000`** | `0.000153%` |
| **`ROW_B`** | `305`-op + `121`-load `L(W)` on `O1'` (`918` ops/pt) + `EXT_GR` + `2*n1` | `54,434,985,484,493,398` | **`54,255,757,908,517,462`** | `0.832902%` |
| **`ROW_C`** | `r14_r8` Stage C (`+cnt` & `4*cnt` recomputed) | `4,286,954,331,495,521,418` | **`4,217,234,147,063,763,570`** | `65.666735%` |
| **`ROW_D`** | 3-row 1D `k <= 7` (`J_MAX = 43`, `DR = (44, 44)`, `W_{2^33}` split, metered `144/144/162M`) | `2,292,598,102,677,796,742` | **`2,189,748,926,729,898,140`** | `33.498527%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,003,294`, `F-COST-04`) | `110,000,001,001,020` | **`110,000,001,003,294`** | `0.001683%` |
| **`N_max`** | **Exact sum of all 5 rows** | `6,634,107,419,658,812,578` | **`6,461,358,831,703,182,466`** | **`100.000000%`** |
| `time_log2` | `log2(N_max / 510)` (raw `53.492189868480232`, `+7.665e-13` b ceil_f64_12dp margin) | `53.53110` | **`53.492189868481`** | `-0.02215 b` |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `52.438800500999791`, `+2.110e-13` b ceil_f64_12dp margin) | `52.43979` | **`52.438800501000`** | `-0.00086 b` |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | `0.39209` | **`0.39199`** | `>= 0.39` |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | **`85.97089`** | **`85.930990369481`** | **`-0.02301 b`** |

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof

Both Stage C and Stage D execute in one LIFO two-ended memory pool (`lo_b == 0` and `hi_b == 0` verified at termination in Appendix A):
- **Stage C peak (`POOL_CAP`):** `G_O1 + G_O2 + R_O1 + R_O2 = 4 * 32 * n1 = 6,103,938,801,598,464` B (Step-1-first C2N peaks at `3 * B_N1 = 4.578 PB < POOL_CAP`).
- **Stage D `std` & `sb` peak (`262,138` events, `J_MAX = 43`, `DR = (44, 44)`):** Because zero rows are dropped, `D_PEAK == D_SB_PEAK = 5,609,979,981,594,624` B (`91.91%` of `POOL_CAP`, **`493,958,820,003,840` B = `493.96 TB` headroom**). Outer loop holding ALL 3 transformed rows of `M_43` (`out_M_coeff 4*BM + out_M_ntt 12*BM + out_ch 6*BM`) peaks at `4,618,270,959,206,400` B (`1,485.67 TB` headroom). OOM proofs asserted in Appendix A: `jm = 44 DR=(38,38) sb` (`6.754 PB`), `jm = 44 DR=(45,45)` (`8.173 PB`), and `jm = 45 DR=(45,45)` (`11.021 PB`) all strictly exceed `POOL_CAP = 6.104 PB`.
- **Static slab `SLAB_D = 586,347,970,560` B:** covers `j <= 29` recursion subtrees (`169,651,179,520` B incl. `2` GiB scratch), `VCNT = 3,072` `x_conv` tile (`3 * 3072 * 14,848 * 32`), and all online `D_br` / twiddle / Rader tables (`slab_used = 586,347,724,448` B = `99.99996%` of `SLAB_D`).
- **Code/regs/constants `CODE_REGS = 2^21 = 2,097,152` B:** covers the `387`-word register file (`12,384` B), `121` `L(W)` literals (`3,872` B), `6 x 6 V_inv` (`1,152` B), `Rader-43`/`Rader-257` tables, `C41`, Stage E scratch (`< 32,768` B), and code.
- **`FOOTPRINT = 6,103,938,801,598,464 + 586,347,970,560 + 2^21 = 6,104,525,151,666,176` B** (`log2 = 52.438800500999791 < 52.438800501000`, `+2.110e-13` b ceil_f64_12dp margin).

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

For one uniformly random centre `c in F_p` drawn from fresh independent algorithmic coins:
1. `E_root`: `g_tilde_c(t)` has `1 <= k(c) <= 64` nonzero QR roots in `F_p*`. `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1)` is square-free with `1 <= deg(G) <= k(c) <= 64`, zero extension-field roots, and Stage E + F deterministically recover a colliding pair (`eps_iso = 0`).
2. `E_norm`: Every Stage D Half-GCD Euclidean step produces `deg(q) <= 1`; otherwise immediate `ABORT` inside `ROW_D` and `FOOTPRINT` (`Pr[not E_norm] <= delta_norm = 0.001`).
3. `E_inv`: Unconditional nonvanishing proof (Appendix A Check #8): for every fixed `y in O1`, `g_c^(31)(y)` as a polynomial in `c` has exact leading term `(-1)^{31 m} (D f_D)^{2^31} c^{2^32 m} != 0 mod p`, so Schwartz-Zippel gives `delta_inv <= (2^32 * m * n1 + 2 * m) / p < 2^-131` (exact `log2 = -131.12278`).
4. `E_coin` & CZ tail: Stage A rejection cap `eps_coin_A = (1 - p / 2^255)^64 < 2^-64`; Stage E `eps_coin_E <= 512 * 2^-64 = 2^-55` and exact integer tail `eps_CZ < 2^-242`.

Defining `Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - Decimal(2) ** Decimal(-350) = 0.393469340287...` (no unexplained offset constant) and `Q_BOUND = Decimal("0.3930") < Q_EXACT < Decimal("0.3935")`:
`p_succ_bound = Q_BOUND - 0.001 - delta_inv - eps_coin_A - eps_coin_E - eps_CZ = 0.391999999999999972... > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics

- **`H-ONE` (Odd-Part QR-Root Law):** For fixed `poseidon-orchard-r14-prefix-v1` and uniform `c in F_p`, `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below `Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.393469340287...`). Replay-bound, organizer-executable `experiments/exp_r14_probe.py` (`r14-symmetric-pair-lowbyte-probe`, `25,775` B, SHA-256 `fb27cc8e76ad9d83a99c738af5182c9cf62e85fd64df7a1e70d93ac685d66729`, `5.273s / 5.292s <= 10s`, byte-identical across `PYTHONHASHSEED=0,1`, output SHA-256 `5091193a5ece7a5e4b4f1d8f686cb370afee4b052e14490ab42aa58c36f63a09`) pins `(P, MDS, RC)` SHA-256 and `f_D_r14`, checks symmetric pairs (`line_program_match = 256/256`, `87/256` local public-seed hits verified vs `verifier/poseidon.py:digest(..., 14)`, `0` full collisions; parity smoke test only), and runs `t_idx < 64` deg-16 QR calibration (`22/64` hits = `0.3438`, `mean_qr = 0.3750`, hist `{0: 42, 1: 20, 2: 2}`; offline 120 deg-16 polynomials context only: `46/120`, mean `0.517`). Unproved at degree `5^20`; if true mean QR rate fell below `0.4943`, `K = 2` centres (`+1.0` b time, `0` mem change) would be required.
- **`H-NORMAL` (Half-GCD Quotient-Degree Normality):** For uniform `c in F_p`, Stage D Half-GCD encounters an abnormal quotient (`deg(q) > 1`, triggering checked `ABORT` within `ROW_D` and `FOOTPRINT`) with probability `<= delta_norm = 0.001`. Replay-bound, organizer-executable `experiments/exp_r14_probe.py` (`t_idx < 32`, local public seed): `0 / 2,048` abnormal quotients; offline 64 deg-64 pairs (context only): `0 / 4,096`. Unproved at degree `5^20`; if `delta_norm > 0.00299`, the `0.00199` margin above `0.39` would be exhausted (`< +0.02` b fallback).
- **`H-BATCH-2` (Stage D `cnt = 2` Simultaneous Same-Length Batching):** Every Stage D real 1D group modeled at `cnt = 2` (`j = 8..33`, `k <= 6`, zero cross-sibling batching) holds `>= 2` simultaneous same-length polynomials (`j = 34..43` use intrinsic `257` parallel slices streamed one slice at a time at `k <= 7`, `256 <= 256` regs). Measured on the instrumented recursive 3-row `hgcd3` tree in both Appendix A Check #13 and replay-bound, organizer-executable `experiments/exp_r14_probe.py` (`t_idx == 0`, `hgcd_min_bw = 2`, `0` on `t_idx >= 1`). Toy-degree dataflow simultaneity only; full-scale `j = 8..43` memory co-residency is not executed. Sensitivity (all under `loop_ctrl(+cnt)` and `K7_SLICE_EXTRA * cnt`): Fallback (i) `cnt = 1, k <= 7` (`256` regs): `ROW_D = 2,278,689,991,492,763,908`, `t = 53.5284453`, raw `85.96737`, margined `85.96907` (still `-0.00182 b` below live `#1` `c197f92a` `85.97089`); Fallback (ii) `cnt = 1, k <= 6` (`129` regs): `ROW_D = 2,370,705,285,086,481,080`, `t = 53.5483428`, raw `85.98726`, margined `85.98896` (still `-0.08275 b` below prior rival `#1` `835866b5` `86.07171`).

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + `TwoEndedArena` + All Bit-Exact Pallas Kernels)

Pure-stdlib Python 3.12 script reproducing every integer in Section 8, all Pallas divisibility invariants, canonical constants SHA-256 pin, `TwoEndedArena` (`std`, `sb`, full `M_43` outer cache, and `jm=44/45` OOM proofs), metered `r3-ob64` / `dif64_pruned_l0` / `ob128m` / `ob128` (`1,600` ops, `256` regs, `384 > 256` forbidden), `N = 516` multi-prime Hermitian + `258 -> 516` reuse, metered `DFT_3` (`16 <= 17.1`) / `Rader-257` (`6,978 <= 7,196`) / `Rader-43` (`1,005 / 1,032 <= 1,096.5`), metered Hermitian 3-row CRT (`M = 258`, `t1 = 127.031M`, `ovadd = 24.000M`, `t2 = 126.702M`, `ok = True` partition), `W_{2^33}` `C41` `O_2` `combine`/`uncombine` (`3,464 / 3,467 < 3,598`), Port A `58/64` `V^T D V` (`k_io = 6, 7`), Step-1 C2N, nonvanishing leading coefficient, deterministic `ABORT` guard, native-coset `+447/192` proof, zero-scaling Lagrange folding, `F-COST-LOADS = 121` (`200/200` vs `verifier/poseidon.py:digest(..., 14)`), `F-COST-04`, `Q_EXACT`, `hgcd3` batch widths, and both `cnt = 1` fallbacks:

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import functools
import hashlib
import json
import math
from pathlib import Path
import random as _rand_mod
import sys as _s_vp, pathlib as _p_vp; _s_vp.path.insert(0, str(_p_vp.Path.cwd()))
from verifier import poseidon as vp

P = vp.P
assert P == 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 14
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
L_OPS = 137 + 12 * R
L_LOADS = 5 * R + 51
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 43, 29
DROP_FROM_R0, DROP_FROM_R1 = 44, 44
SLAB_BITS, V_C2N = 40, 43
T_CLAIM, M_CLAIM, NORM_CLAIM = "53.492189868481", "52.438800501000", "85.930990369481"

# 1. Hard Pallas invariants and canonical constants pin
assert C_NORM == 510 and L_OPS == 305 and L_LOADS == 121 and B_PER_PT == 918
assert D_DEG == 95_367_431_640_625 and M_DEG == 47_683_715_820_312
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

_RC_ALL, _MDS_RAW = vp.parameters()
_MDS = [[int(x) for x in row] for row in _MDS_RAW]
_RC = [[int(x) for x in row] for row in (list(_RC_ALL[:4 + R]) + list(_RC_ALL[60:64]))]
assert len(_RC) == 4 + R + 4
_pin_payload = json.dumps(
    {"p": hex(P), "mds": [[hex(x) for x in r] for r in _MDS], "rc_r14": [[hex(x) for x in r] for r in _RC]},
    separators=(",", ":"),
    sort_keys=True,
).encode("utf-8")
assert hashlib.sha256(_pin_payload).hexdigest() == "85dd0341a2945b064c177d58a9c981ed3a8499330eacb7bd7de721d8b45fe8d8"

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
    def m(self, x, y): self.mul += 1; return (x * y) % P
    def lc(self, name): self.ld += 1; self.consts.add(name)

# 2. Exact Zero-Truncation Ledger (r14_r8 Stage C + OB_CONST + loop_ctrl +cnt + K7_SLICE_EXTRA*cnt + 3row-k7 jm=43)
H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 3701 and N1 == 47_687_021_887_488
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
K7_SLICE_EXTRA = 4
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))
assert OB_CONST[1] == 17 and OB_CONST[2] == 21  # 1 op below 2k+2^k-1+15 = 18, 22 (documented)

def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

assert loop_ctrl(3072) == 4229 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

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

def geo_ext_honest(K_in, h_pos, is_gr=False):
    a_r2 = 14 if is_gr else 13
    k_io = 7 if is_gr else 6
    Lx = 1 << a_r2; assert (P - 1) % Lx == 0 and Lx >= 2 * K_in - 1 and K_in <= (1 << (a_r2 - 1))
    unit = Lx // 64; M_act = 58 * unit
    assert M_act >= 2 * K_in - 1 and M_act <= Lx and M_act % 128 == 0
    assert k_io + 7 == a_r2 and (1 << k_io) + ((1 << k_io) - 1) + 1 <= 256 and (1 << k_io) >= 64
    VCNT = 3072; assert h_pos % VCNT == 0; n_grp = h_pos // VCNT
    nb_io = Lx // (1 << k_io)
    tw_step = 8 * nb_io if k_io == 7 else 2 * nb_io
    io_setup = nb_io * ((2 * (1 << k_io) + 6) + OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 4) + 2
    fwd_p = K_in + 2 * K_in + tw_step + (Lx - K_in) + (K_in - 1) + (3 * (k_io - 1) * Lx) // 2 + M_act
    trn_p = M_act + (Lx - M_act) + (3 * (k_io - 1) * Lx) // 2 + (2 * K_in - 1) + tw_step + 2 * K_in + K_in
    ctr = (M_act // 128) * (662 + 2946 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * ((fwd_p + trn_p) * VCNT + 2 * io_setup + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G = geo_ext_honest(K_COS, H_SUB, False)
X_CONV, M_ACT_X = geo_ext_honest(2 * K_COS, H_HALF, True)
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
        pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1
        eff_cnt = min(1024, cnt * pr_n3)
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
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
N_BIT0, N_BIT1 = 177 - V_C2N, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_GRAEFFE = 31 * (7 * N1 + EXT_GR + 10**15) + INNER_F_TOT + GEO_EXT
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

# Stage D: 3-row (X^M-1, X^M+1, X^M-i) k<=7 streamed ob128 (jm=43, DR=(44,44), honest W_{2^33} split at j=41,
# exact metered linear budgets: t1=102/144*M, t2=84/144*M, outer=120/162*M + 4*(c0+c1+c2) M pre-transform)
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
        # j=33 (M=2^31): ex33=4 dominates true W_{2^33} Row-2 even/odd split
        c0 = _c_row_pure(M, odd, cnt_base, force_kmax) + 4 * M
        return c0, c0 + M, c0 + M
    c0 = _c_row_pure(M, odd, cnt_base, force_kmax)
    c1 = c0 + M
    if hq and a == 31:
        # j=41 (M=257*2^31): Row 2 (X^M-i) needs W_{2^33} = C41*u in F_{p^2} -> real even/odd split + 7*M + 2*M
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
        t1 = m1_r1 + 4 * c0 + 4 * (c1 + c2) + (T1_LIN_R if is_r else T1_LIN_H) * M
        t2 = m2_r2 + m1_r2 + 4 * c0 + 4 * c1 + (T2_LIN_R if is_r else T2_LIN_H) * M
        nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd, n_win = M_DEG, 0, 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M, odd = mi[j]; is_r = (j <= 32); c0, c1, c2 = row_costs_d(M, odd, cnt_base, force_kmax)
            assert k <= 2 * M - 2 and 3 * k // 2 < 3 * M
            n_ch = (L_lo + k - 1) // k
            rd += 4 * (c0 + c1 + c2) + n_ch * (4 * (c0 + c1 + c2) + (OUT_LIN_R if is_r else OUT_LIN_H) * M)
        deg -= k; n_win += 1
    return rd + 64 * M_DEG, nd, mi, n_win, deg

ROW_D, node_D, M_info, n_win, rem_deg = _build_row_d(J_MAX, DROP_FROM_R0, DROP_FROM_R1, 2, None)
ROW_D_CNT1_K7, _, _, _, _ = _build_row_d(J_MAX, DROP_FROM_R0, DROP_FROM_R1, 1, None)
ROW_D_CNT1_K6, _, _, _, _ = _build_row_d(J_MAX, DROP_FROM_R0, DROP_FROM_R1, 1, 6)
assert M_info[33] == (1 << 31, ()) and M_info[34][1] == (257,) and M_info[41] == (257 * (1 << 31), (257,))
assert M_info[42] == (3 * 43 * 257 * (1 << 25), (3, 43, 257)) and M_info[43] == (3 * 43 * 257 * (1 << 26), (3, 43, 257))
# Verify j=33 ex33=4 dominates true W_{2^33} split; verify j=41 Row-2 split strictly exceeds c1
assert row_costs_d(1 << 31, ())[0] > 2 * _c_row_pure(1 << 30, ()) + 9 * (1 << 31)
_c0_41, _c1_41, _c2_41 = row_costs_d(M_info[41][0], (257,))
assert _c2_41 > _c1_41 and _c2_41 == 2 * _c_row_pure(257 * (1 << 30), (257,)) + 9 * M_info[41][0]
assert (4 * (1 << 26)) <= (1 << 32)  # j=43 W_{4*M_43} 2-part is in F_p (NO W_{2^33} split at j=43)

INV5 = pow(5, -1, P - 1)
ROW_SETUP_ONLINE = 10**13
ROW_E, ROW_F = 10**14, 10**13
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6  # F-COST-04
assert _pow_ops(INV5) == 377 and ROW_G == 1_003_294
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
# Exact pinned ledger assertions (kills any undercharge/drop of loop_ctrl +cnt, K7_SLICE_EXTRA*cnt, F-COST-LOADS, W_{2^33} split)
assert INNER_F_TOT == 2860970393325248 and INNER_H_TOT == 2788466698198400
assert GEO_EXT == 4485779518682030 and X_CONV == 4806764375631702
assert EXT_SQ == 10207720305332526 and EXT_GR == 10383697772028502
assert ROW_B == 54255757908517462
assert C_GRAEFFE == 370589464594475736 and C_STEP1 == 51595503888075580
assert C_LOOP == 3769623401211102804 and C_EXIT == 25425777370109450
assert ROW_C == 4217234147063763570 and C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT == ROW_C
assert n_win == 66 and rem_deg == 156 and ROW_D == 2189748926729898140
assert ROW_D_CNT1_K7 == 2278689991492763908 and ROW_D_CNT1_K6 == 2370705285086481080
assert N_MAX == 6461358831703182466
assert node_D[33] == 110_620_065_563_616 and node_D[41] == 41_951_006_891_159_016 and node_D[42] == 89_161_803_358_643_928 and node_D[43] == 187_014_487_489_685_936
assert (_c0_41, _c1_41, _c2_41) == (48_937_973_321_793, 49_489_876_619_329, 53_066_217_300_098)
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))

# 3. Exact 80-digit outward-rounded log2, Q_EXACT / p_succ, and claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 586347970560
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert FOOTPRINT == 6104525151666176
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(T_CLAIM)) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float(M_CLAIM)) >= m_raw and Decimal.from_float(float(M_CLAIM)) - m_raw < Decimal("2e-12")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
assert Decimal(NORM_CLAIM) < Decimal("85.97089")
assert (t_cnt1_k7 + m_raw - Decimal(20) + (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)) < Decimal("85.97089")
assert (t_cnt1_k6 + m_raw - Decimal(20) + (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)) < Decimal("86.07171")

_claim_file = Path.cwd() / "claim.json"
if _claim_file.is_file():
    _cl = json.loads(_claim_file.read_text(encoding="utf-8"))["claim"]
    assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM)
    assert Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM)
    assert str(_cl["success_probability"]) == "0.39199"

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin_A = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < (Decimal(2) ** Decimal(-131)) and eps_coin_A < (Decimal(2) ** Decimal(-64))
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
Q_BOUND = Decimal("0.3930")
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - (Decimal(2) ** Decimal(-350))
assert Q_BOUND < Q_EXACT < Decimal("0.3935")
p_succ_bound = Q_BOUND - Decimal("0.001") - eps_coin_A - delta_inv - eps_coin_E - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

# 4. Exact LIFO TwoEndedArena (Stage C, Stage D std & sb, jm=44/jm=45 OOM proofs, full outer M_43 cache, SLAB_D)
class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1
        if self.cap is not None: assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n):
        k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1
        if self.cap is not None: assert self.lo_b + self.hi_b <= self.cap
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
assert ac.lo_b == 0 and ac.hi_b == 0 and ac.peak == POOL_CAP

def run_stage_d_arena(cap, jmax, dr0, dr1, mi_map, sb_mode=False):
    ar = TwoEndedArena(cap)
    ar.push_lo("G_O1", B_N1); ar.push_lo("outer_a", B_N1)
    def sim(j):
        if j <= J_BASE: return
        BM = 32 * mi_map[j][0]; kr0, kr1 = (j < dr0), (j < dr1)
        sim(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
        if kr0: ar.push_hi(f"j{j}_M1r0", 4 * BM)
        if kr1: ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM)
        if not kr0: ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
        ar.push_hi(f"j{j}_s", 3 * BM); ar.pop_hi(f"j{j}_s")
        if not kr0: ar.pop_hi(f"j{j}_M1r0_t")
        sim(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
        if sb_mode or kr0: ar.push_lo(f"j{j}_M2r0", 4 * BM)
        ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        if sb_mode and not kr0: ar.push_hi(f"j{j}_M1_ret", 4 * BM); ar.pop_hi(f"j{j}_M1_ret")
        ar.pop_hi(f"j{j}_Mo")
        if sb_mode or kr0: ar.pop_lo(f"j{j}_M2r0")
        ar.pop_lo(f"j{j}_M2c")
        if kr1: ar.pop_hi(f"j{j}_M1r1")
        if kr0: ar.pop_hi(f"j{j}_M1r0")
        ar.pop_hi(f"j{j}_M1c")
    sim(jmax)
    BMm = 32 * mi_map[jmax][0]
    ar.push_hi("out_M_coeff", 4 * BMm); ar.push_hi("out_M_ntt", 12 * BMm); ar.push_hi("out_ch", 6 * BMm)
    out_pk = ar.lo_b + ar.hi_b
    ar.pop_hi("out_ch"); ar.pop_hi("out_M_ntt"); ar.pop_hi("out_M_coeff")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    assert ar.lo_b == 0 and ar.hi_b == 0
    return ar.peak, ar.ev, out_pk

D_PEAK, D_EV, D_OUT_PK = run_stage_d_arena(POOL_CAP, J_MAX, DROP_FROM_R0, DROP_FROM_R1, M_info, False)
D_SB_PEAK, D_SB_EV, _ = run_stage_d_arena(POOL_CAP, J_MAX, DROP_FROM_R0, DROP_FROM_R1, M_info, True)
assert D_PEAK == D_SB_PEAK == 5_609_979_981_594_624 < POOL_CAP and D_EV == 262_138
assert D_OUT_PK == 4_618_270_959_206_400 < POOL_CAP
# Verify jm=44 (even DR=(38,38) in sb mode) and jm=45 (even DR=(45,45)) strictly OOM POOL_CAP!
_, _, _mi45, _, _ = _build_row_d(45, 45, 45, 2, None)
_pk44_sb, _, _ = run_stage_d_arena(None, 44, 38, 38, _mi45, True)
_pk44_fc, _, _ = run_stage_d_arena(None, 44, 45, 45, _mi45, False)
_pk45_dr, _, _ = run_stage_d_arena(None, 45, 45, 45, _mi45, False)
assert _pk44_sb > POOL_CAP and _pk44_fc > POOL_CAP and _pk45_dr > POOL_CAP

subtree_pk = sum(14 * 32 * M_info[j][0] for j in range(8, J_BASE + 1)) + 11 * 32 * M_info[J_BASE][0] + (2 << 30)
slab_used = subtree_pk + 3 * 3072 * M_ACT_X * 32 + (M_ACT_X + M_ACT_G + H_SUB + K_COS) * 32
assert subtree_pk == 169_651_179_520 and slab_used == 586_347_724_448 <= SLAB_D and SLAB_D - slab_used < (1 << 20)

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

# 6. Kernel Check #2 & #2b: Fused ob128m (2,946 ops, 193 regs) & metered 1-temp ob128 (k=7, 1,600 ops, 256 regs)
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

# 9. Kernel Check #5: Port A 58/64 Pure Power-of-2 V^T D V (k_io=6 Lx=64 & k_io=7 Lx=128, Fwd L0=K-1, Trans L0=2K-1)
for K_p0, Lx_p0, k_io_p0, M_p0 in [(29, 64, 6, 58), (29, 128, 7, 116)]:
    w_p0 = prim_root_fp(Lx_p0)
    x_p0 = [(8887 * i * i + 1234 * i + 77) % P for i in range(K_p0)]
    t_p0 = {d: (10007 * (d + 50) ** 2 + 313 * (d + 50) + 19) % P for d in range(-(K_p0 - 1), K_p0)}
    y_p0_ref = [sum(t_p0[j - i] * x_p0[i] for i in range(K_p0)) % P for j in range(K_p0)]
    unit_p = Lx_p0 // 64
    ht = [t_p0[r - (K_p0 - 1)] for r in range(2 * K_p0 - 1)] + [0] * (58 * unit_p - (2 * K_p0 - 1))
    drp = [k for k in range(Lx_p0) if (k % 64) >= 58]
    r_idx = list(range(58 * unit_p, Lx_p0)); n_drp = len(drp)
    rhs_p = [(-sum(ht[r] * pow(w_p0, (Lx_p0 - (k * r) % Lx_p0) % Lx_p0, P) for r in range(58 * unit_p))) % P for k in drp]
    mat_p = [[pow(w_p0, (Lx_p0 - (k * r) % Lx_p0) % Lx_p0, P) for r in r_idx] + [rhs_p[ii]] for ii, k in enumerate(drp)]
    for col in range(n_drp):
        piv = next(r for r in range(col, n_drp) if mat_p[r][col] != 0)
        mat_p[col], mat_p[piv] = mat_p[piv], mat_p[col]
        ivm = inv_mod(mat_p[col][col]); mat_p[col] = [(v * ivm) % P for v in mat_p[col]]
        for r in range(n_drp):
            if r != col: fm = mat_p[r][col]; mat_p[r] = [(mat_p[r][c] - fm * mat_p[col][c]) % P for c in range(n_drp + 1)]
    cf_p = ht + [mat_p[i][n_drp] for i in range(n_drp)]
    iLx_p = inv_mod(Lx_p0); Dw_p = {}
    for k in range(Lx_p0):
        val = (sum(cf_p[r] * pow(w_p0, (Lx_p0 - (k * r) % Lx_p0) % Lx_p0, P) for r in range(Lx_p0)) * iLx_p) % P
        if (k % 64) >= 58: assert val == 0
        else: Dw_p[k] = val
    buf_f = [x_p0[K_p0 - 1 - i] if i < K_p0 else 0 for i in range(Lx_p0)]
    l0_f_ops = 0; half_p = Lx_p0 >> 1
    for j in range(half_p):
        if buf_f[j] != 0 and j > 0: buf_f[j + half_p] = (buf_f[j] * pow(w_p0, j, P)) % P; l0_f_ops += 1
        elif j == 0: buf_f[half_p] = buf_f[0]
    assert l0_f_ops == K_p0 - 1
    lg_p = half_p
    for _ in range(k_io_p0 - 1):
        hp = lg_p >> 1; wl = pow(w_p0, Lx_p0 // lg_p, P)
        for off in range(0, Lx_p0, lg_p):
            ww = 1
            for j in range(hp):
                u, v = buf_f[off + j], buf_f[off + j + hp]
                buf_f[off + j], buf_f[off + j + hp] = (u + v) % P, ((u - v) * ww) % P; ww = (ww * wl) % P
        lg_p = hp
    active_cnt = 0; buf_t = [0] * Lx_p0
    for q in range(Lx_p0):
        fq_idx = int(f"{q:0{k_io_p0}b}"[::-1], 2)
        if (fq_idx % 64) < 58: buf_t[q] = (buf_f[q] * Dw_p[fq_idx]) % P; active_cnt += 1
    assert active_cnt == M_p0
    lg_p = 2
    for _ in range(k_io_p0 - 1):
        hp = lg_p >> 1; wl = pow(w_p0, Lx_p0 // lg_p, P)
        for off in range(0, Lx_p0, lg_p):
            ww = 1
            for j in range(hp):
                u, v = buf_t[off + j], (buf_t[off + j + hp] * ww) % P
                buf_t[off + j], buf_t[off + j + hp] = (u + v) % P, (u - v) % P; ww = (ww * wl) % P
        lg_p <<= 1
    l0_t_ops = 0; y_p0_got = [0] * K_p0
    for j in range(K_p0):
        if j == 0: y_p0_got[0] = (buf_t[0] + buf_t[half_p]) % P; l0_t_ops += 1
        else: y_p0_got[j] = (buf_t[j] + buf_t[j + half_p] * pow(w_p0, j, P)) % P; l0_t_ops += 2
    assert l0_t_ops == 2 * K_p0 - 1 and y_p0_got == y_p0_ref

# 10. Kernel Check #6/#7/#8/#9/#10/#11 (C1, Step-1 C2N, nonvanishing, ABORT, Native-Coset +447, Zero-Scale Mont)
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
    q = [0] * (len(a) - db); ib = inv_mod(b[-1])
    for k in range(len(a) - db - 1, -1, -1):
        c = (a[k + db] * ib) % P; q[k] = c
        for i in range(db + 1): a[k + i] = (a[k + i] - c * b[i]) % P
    while len(a) > 1 and a[-1] == 0: a.pop()
    return q, a
def _checked_euclid_guard(a, b, max_deg_h=64, t_max=512):
    ops = 0
    while b and not (len(b) == 1 and b[0] == 0):
        if ops >= t_max: return "ABORT", ops
        q, r = _poly_divmod_toy(a, b); ops += 1
        if (len(q) - 1) > 1: return "ABORT", ops
        a, b = b, r
    return ("ABORT", ops) if (len(a) - 1) > max_deg_h else ("OK", ops)
assert _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1]) == ("ABORT", 1)
assert _checked_euclid_guard([1] + [0] * 64 + [1], [0]) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1], t_max=0) == ("ABORT", 0)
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
A_o1, A_o2 = [_ev24(A_p, u) for u in u_o1_nc], [_ev24(A_p, u) for u in u_o2_nc]
G_o1, G_o2 = [_ev24(G_p, u) for u in u_o1_nc], [_ev24(G_p, u) for u in u_o2_nc]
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

# 11. Kernel Check #12: F-COST-LOADS (121 literal loads) + OpMeter + 200/200 vs vp.digest(..., 14)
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
assert _hom[0] == 0x1f0b7980371e1f953f50dd634243907612c3e73ccce47f1e4604a1925ced1849 != 0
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
assert _OS == 0x10c89f576eddb8efc02b50172dbd203188af006521374d37cad0df3a842ac8bb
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
_rng_l = _rand_mod.Random(14002026)
for _ in range(200):
    _W = _rng_l.randrange(P); _vL, _na, _nm, _nl = _eval_L_counted(_W); _tau = pow(_W, INV5, P)
    _msg = ((pow((_U0 + _du * _tau) % P, INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv * _tau) % P, INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(vp.digest(_msg, R), "little")
assert (_na, _nm, _nl) == (120, 185, 121) and _na + _nm == L_OPS and _nl == L_LOADS
_L_lits = (
    list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
    + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
    + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc63p) + [_o1p, _o2p]
)
assert len(_L_lits) == L_LOADS == 121 and len(set(_L_lits)) == 113 and all(x not in (0, 1) for x in _L_lits)
assert (1 << 31) * (2 * (L_OPS + L_LOADS + 30)) == 1_958_505_086_976 < ROW_F

# 12. Kernel Check #13: Instrumented Recursive 3-Row hgcd3 Batch-Width Check (H-BATCH-2) + Reg-Cap Assertions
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
    r0, r1, r2 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1), _mulmod_h(a, b, M, I4); o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - I4 * c1v) % P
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
assert 192 + 34 + 1 + 2 == 229 <= 256
assert 128 + 63 + 1 + 1 == 193 <= 256
assert 64 + 63 + 4 + 2 == 133 <= 256
assert 58 + 127 + 4 + 2 == 191 <= 256
assert 128 + 127 + 1 == 256 <= 256
assert 43 + 42 + 10 == 95 <= 256
assert 121 + 15 == 136 <= 256

print(f"INF={INNER_F_TOT} INH={INNER_H_TOT} GEO={GEO_EXT} XCO={X_CONV}")
print(f"EXT_SQ={EXT_SQ} EXT_GR={EXT_GR}")
print(f"ROW_B={ROW_B} ROW_C={ROW_C} ROW_D={ROW_D} ROW_G={ROW_G} N_MAX={N_MAX}")
print(f"C_GRAEFFE={C_GRAEFFE} C_STEP1={C_STEP1} C_LOOP={C_LOOP} C_EXIT={C_EXIT}")
print(f"ROW_D_CNT1_K7={ROW_D_CNT1_K7} t_cnt1_k7={t_cnt1_k7:.7f} mgn_k7={t_cnt1_k7 + m_raw - 20 + (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw):.5f}")
print(f"ROW_D_CNT1_K6={ROW_D_CNT1_K6} t_cnt1_k6={t_cnt1_k6:.7f} mgn_k6={t_cnt1_k6 + m_raw - 20 + (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw):.5f}")
print(f"n_win={n_win} rem_deg={rem_deg}")
for _j in range(31, 44):
    print(f"node_D[{_j}]={node_D[_j]} M={M_info[_j]}")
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
print(f"c0_41={_c0_41} c1_41={_c1_41} c2_41={_c2_41}")
print(f"D_PEAK={D_PEAK} D_SB_PEAK={D_SB_PEAK} HEADROOM={POOL_CAP - D_PEAK} EV={D_EV} OUT_PK={D_OUT_PK} SLAB_USED={slab_used} SUB_PK={subtree_pk}")
print(f"OOM_PROOFS: pk44_sb={_pk44_sb} pk44_fc={_pk44_fc} pk45_dr={_pk45_dr} POOL_CAP={POOL_CAP}")
print(f"RADER257={_r257_op.tot()} RADER43_FWD={_op43f.tot()} RADER43_INV={_op43i.tot()}")
print(f"T1_METERED={_op_t1.tot()}/{M_3r}={_op_t1.tot()/M_3r:.3f}M OVADD={_op_ov.tot()}/{M_3r}={_op_ov.tot()/M_3r:.3f}M T2_METERED={_op_t2.tot()}/{M_3r}={_op_t2.tot()/M_3r:.3f}M")
print(f"O2_COMB={_opc.tot()} O2_UNCOMB={_opu.tot()} OB128_OPS={_ob128_ops} TW7_MULS={_tw7_muls}")
print(f"BATCH_60={_bsum[60]}")
print(f"BATCH_124={_bsum[124]}")
print(f"t_raw={t_raw:.7f} m_raw={m_raw:.7f} p_succ_bound={p_succ_bound:.18f} delta_inv_log2={float(delta_inv.ln()/Decimal(2).ln()):.5f}")
print("ALL r=14 R9 APPENDIX A CHECKS PASSED!")
```
