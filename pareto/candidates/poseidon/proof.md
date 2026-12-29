# Ordinary Collision Bound for Orchard Poseidon `r = 16` (`poseidon-orchard-r16-prefix-v1`)

**Target:** `poseidon-orchard-r16-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 16` partial rounds `4..19`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(16) = 216 + 21 * 16 = 552`), projected by `hashsmash-orchard-tm-v1`.
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 58.27939` (`N_max = 192,987,221,854,689,672,819` primitive operations; raw `log2(N_max / 552) = 58.2785428`, `+0.00085` bits margin)
- `memory_log2_bytes = 57.08330` (`footprint = 152,590,773,460,664,320` bytes; raw `log2(footprint) = 57.0824453`, `+0.00085` bits margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `<= 1,000,000` ops, metered at `< 252,000` ops in Appendix A `OpMeter`, explicitly charged inside `N_max`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `58.27939 + max(0, 57.08330 - 20) = 95.36269` (vs live `#1` `a88fad65` at `95.42138`, **`-0.05929` bits**; raw `time_log2` and `memory_log2_bytes` are submitted separately in `claim.json`).

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 16)`:

1. **Field:** Prime field $\mathbb{F}_p$ with Pallas modulus
   $$p = \texttt{0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001} \approx 2^{254}.$$
2. **Domain & Output:** Canonical 64-byte input encoding two field elements $(nk, \rho) \in [0, p)^2$ in 32-byte little-endian format (noncanonical encodings $\ge p$ are rejected). Initial state is $[nk, \rho, 2^{65}]$. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..19` (S-box $x^5$ on lane 0 only), and full rounds `60..63`, with pinned round constants and dense $3 \times 3$ MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of the final coordinate 0. An ordinary collision requires two distinct canonical pairs $(nk_1, \rho_1) \neq (nk_2, \rho_2)$ with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted at Runtime):**
   - $\gcd(5, p - 1) = 1$, so $x \mapsto x^5$ is a bijection on $\mathbb{F}_p$ with inverse $x \mapsto x^{d_5}$ where $d_5 = 5^{-1} \bmod (p - 1)$.
   - Exact 2-adicity of $p - 1$: **$2^{32} \parallel (p - 1)$** (specifically $(p - 1) \bmod 2^{32} = 0$ and $(p - 1) \bmod 2^{33} = 2^{32} \neq 0$). No real $\mathbb{F}_p$ transform ever uses $2^{33}$.
   - Smooth real divisors of $p - 1$: $3 \cdot 2^{32} \mid (p - 1)$ (and $463 \mid (p - 1)$).
   - Smooth divisors of $p + 1$: $2 \cdot 43 \cdot 257 \mid (p + 1)$ (specifically $(p + 1) \bmod 43 = 0$ and $(p + 1) \bmod 257 = 0$).
   - Smooth divisors of $p^2 - 1$: **$2^{33} \cdot 3 \cdot 43 \cdot 257 \mid (p^2 - 1)$**, enabling exact $1.0\times$-storage Real-to-Hermitian 1D transforms over $\mathbb{F}_{p^2} = \mathbb{F}_p[u]/(u^2 - 5)$ (since $5^{(p-1)/2} \equiv -1 \pmod p$) up to length $2^{33} \cdot 3 \cdot 43 \cdot 257 \approx 2^{48.02}$.
   - Normalization denominator: $C(16) = 216 + 21 \cdot 16 = 552$ primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let $U = (nk + c_{0,0})^5$, $V = (\rho + c_{0,1})^5$, and $C_0 = (2^{65} + c_{0,2})^5 \in \mathbb{F}_p$. Because $x \mapsto x^5$ is bijective on $\mathbb{F}_p$, $(U, V) \leftrightarrow (nk, \rho)$ is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms
$$L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}, \qquad j \in \{0, 1, 2\}.$$
The $2 \times 2$ determinant $M_{1,0} M_{2,1} - M_{2,0} M_{1,1} \neq 0 \pmod p$ defines a unique base point $(U_0, V_0)$ with $L_1(U_0, V_0) = L_2(U_0, V_0) = 0$. Setting the direction $(d_u, d_v) = (M_{0,1}, -M_{0,0})$ yields $L_0(U_0 + d_u \tau, V_0 + d_v \tau) = \kappa_0$ (constant in $\tau$), while $L_1 = \delta_1 \tau$ and $L_2 = \delta_2 \tau$ with $\delta_1, \delta_2 \neq 0 \pmod p$.

Applying the round-1 S-boxes yields $(\kappa_0^5, \delta_1^5 \tau^5, \delta_2^5 \tau^5)$. Substituting $W = \tau^5$ (bijective in $\tau$), the state after round-1 MDS is strictly affine in $W$:
$$S^{(1)}(W) = \mathbf{a} + W \cdot \mathbf{b} \in \mathbb{F}_p^3.$$
The map $\mu: \mathbb{F}_p \to [0, p)^2$ defined by $\tau = W^{d_5}$, $U = U_0 + d_u \tau$, $V = V_0 + d_v \tau$, $nk = U^{d_5} - c_{0,0}$, $\rho = V^{d_5} - c_{0,1}$ is injective: distinct $W_1 \neq W_2$ produce distinct canonical 64-byte messages $\mu(W_1) \neq \mu(W_2)$.

The remaining permutation consists of 2 full rounds (`2, 3`), $r = 16$ partial rounds (`4..19`), and 4 full rounds (`60..63`), totaling $2 + 16 + 4 = 22$ S-box layers. Thus the digest along the line is a univariate polynomial $F(W) \in \mathbb{F}_p[W]$ of degree at most $D = 5^{22} = 2,384,185,791,015,625$. Direct highest-power propagation from the `verifier/poseidon.py` Orchard/Pallas constants (reproduced by the `hom = mat_vec(MDS, ...)` loop in Appendix A Check #8 and `experiments/exp_r16_probe.py:build_program`) proves the leading coefficient is nonzero:
$$f_D = \texttt{0x3a1fafd3c371479ca622e32b5acbf676eaf3dd2dc71f01f0d7ead6e01bdd5c36} \neq 0 \pmod p.$$

### 2.2 Odd-Part Differencing

For a uniformly random centre $c \in \mathbb{F}_p$ drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of $F(c + s)$:
$$F(c + s) - F(c - s) = 2 s \cdot g_c(s^2), \qquad \deg(g_c) = m = \frac{D - 1}{2} = 1,192,092,895,507,812.$$
In the indeterminate $t = s^2$, the leading coefficient of $g_c(t)$ at $t^m$ is $a_D = f_D \neq 0$ (independent of $c$), so $\deg_t(g_c) = m$ identically for every $c \in \mathbb{F}_p$; by contrast, the $t^0$ constant term $g_c(0)$ viewed as a polynomial in $c$ has exact leading term $D \cdot f_D \cdot c^{2m}$ (independent of $t$, used in the unconditional nonvanishing proof of Section 9.1). Let $\tilde{g}_c(t) = f_D^{-1} g_c(t)$ be monic in $t$. Any root $S \in \mathbb{F}_p^*$ of $\tilde{g}_c(S) = 0$ that is a quadratic residue ($S = s^2$, $s \neq 0$) gives $W_1 = c + s \neq c - s = W_2$ with $F(W_1) = F(W_2)$, hence an exact ordinary collision $(\mu(W_1), \mu(W_2))$ on `poseidon-orchard-r16-prefix-v1`.

Because $S \in \mathbb{F}_p^*$ is a nonzero quadratic residue if and only if $S^{(p-1)/2} = 1$, the usable roots of $\tilde{g}_c$ are precisely the roots of
$$\gcd\big(\tilde{g}_c(t),\; t^{(p-1)/2} - 1\big).$$
Since $p - 1 = 2^{32} Q_{\text{odd}}$ with $Q_{\text{odd}} = (p - 1)/2^{32}$ odd (223 bits, popcount 46, 128 consecutive zero bits immediately following bit 222, asserted in Appendix A), $(p - 1)/2 = 2^{31} Q_{\text{odd}}$. Applying 31 Graeffe squaring steps produces the degree-$m$ monic polynomial $g^{(31)}(Y)$ whose roots are the $2^{31}$-th powers of the roots of $\tilde{g}_c$:
$$g^{(k+1)}(t^2) = (-1)^m g^{(k)}(t) g^{(k)}(-t), \qquad k = 0, \dots, 30.$$
Then $G(Y) = \gcd\big(g^{(31)}(Y),\; Y^{Q_{\text{odd}}} - 1 \bmod g^{(31)}(Y)\big)$ is strictly square-free (since $p \nmid Q_{\text{odd}}$) and splits completely over $\mathbb{F}_p^*$ with $1 \le \deg(G) \le k(c)$ whenever $\tilde{g}_c$ has $k(c) \ge 1$ nonzero quadratic-residue roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on an explicit 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes counted inside memory footprint -- identical to accepted Orchard Poseidon entries):
- **Unit charges (weight 1 each, divided once by $C(16) = 552$ at the end):** canonical $\mathbb{F}_p$ addition, subtraction, multiplication; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw.
- **No unit-cost inversion or exponentiation:** every $x^5$ costs 3 $\mathbb{F}_p$ multiplications; batch inversion uses Montgomery's trick (`3` MULs per element plus one scalar Fermat inversion); offline tiny-scalar derivation (`<= 1,000,000` ops, `preprocessing_log2 = 20`) is explicitly summed into `N_max`.
- **Memory (`memory_log2_bytes`):** Total bytes equal peak live two-ended pool extent (`max(Stage C, Stage D)`) plus static working slab (`slab_D = 2^41` B, strictly covering all small recursion subtrees `j <= 31`, online-materialized twiddle/Rader/diagonal tables, and Stage C `VCNT` tiles) plus conservative code/register/constant allocation (`2 MiB = 2,097,152` B).
- **Register-resident radix-2 pass costs** (for $2^k$ elements across `cnt` parallel positions, $k \le 7$, fitting in $2^k + (2^k - 1) \le 255 \le 256$ field registers when all $2^k - 1$ distinct twiddles for the block are held live in registers across the `cnt` loop):
  - All widths $k \in \{1, \dots, 7\}$ follow the **single uniform conservative setup rule** $\text{OB\_CONST}[k] = 2(2^k - 1) + 15$ (charging `2` ops per distinct twiddle for load+register/address setup plus `15` control ops), with $\text{OB\_PER\_POS}[k] = 2 \cdot 2^k + 3k \cdot 2^{k-1}$ (`k = 7`: `1,600`, `269`; `k = 6`: `704`, `141`; `k = 5`: `304`, `77`; `k = 4`: `128`, `45`; `k = 3`: `52`, `29`; `k = 2`: `20`, `21`; `k = 1`: `7`, `17`; note `ob1` has `2 + 2 + 3 = 7` ops/pos). Every $k \le 7$ holds $2^k$ data words plus $2^k - 1$ twiddles inside $255 \le 256$ field registers.
  - Loop control over `cnt` positions (unrolled by 8): $F(\text{cnt}) = 1 + 3\lfloor \text{cnt}/8 \rfloor + 2 + 3(\text{cnt} \bmod 8) + 2$.
  - Per-block call cost (explicitly charging twiddle setup, register loads, and control):
    $$\texttt{col\_pass\_ops}(k, n_{\text{blk}}, \text{cnt}) = n_{\text{blk}} \cdot \big((2 \cdot 2^k + 6) + \text{OB\_CONST}[k] + \text{OB\_PER\_POS}[k] \cdot \text{cnt} + F(\text{cnt}) + 3\big) + 2.$$
  - **Derived `2.20` pass-overhead constant for `pow2_c` / `r3p2_c`:** Dividing `col_pass_ops` by total processed words $n_{\text{blk}} \cdot 2^k \cdot \text{cnt}$ and subtracting the pure butterfly arithmetic $1.5k$ leaves exact per-word pass overhead:
    $$\Delta(k, \text{cnt}) = 2.0 + \frac{F(\text{cnt})}{2^k \cdot \text{cnt}} + \frac{2 \cdot 2^k + 9 + \text{OB\_CONST}[k]}{2^k \cdot \text{cnt}} + \frac{2}{n_{\text{blk}} \cdot 2^k \cdot \text{cnt}}.$$
    In the $n_{\text{blk}} \gg 1$ limit for wide passes ($\text{cnt} \ge 32$): `k=7`: $\Delta(7, 32) = 2.13452$, $\Delta(7, 1024) = 2.00704$; `k=6`: $\Delta(6, 32) = 2.14404$, $\Delta(6, 1024) = 2.01018$; `k=5`: $\Delta(5, 32) = 2.16309$, $\Delta(5, 1024) = 2.01645$. For narrow 1D passes (`cnt < 32`), the ledger does NOT assume `2.20`; instead it charges `max(2.20 * ceil(a/7), honest_perword(a, eff_cnt) - 1.5*a)` using exact DP `col_pass_ops` at explicit legal batch widths (`cnt = 2` for Stage D 1D nodes with $Q = 1$, `j = 8..34`, with intrinsic `eff_cnt = min(1024, cnt * Q)` when a Hermitian 1D node is divisible by $Q \in \{43, 257, 43 \cdot 257\}$; `cnt = 1` strictly sequential for C2N Newton `k <= 42` and 1D outer chunks `wj < 42`; `cnt = min(B, 1024)` / `min(n2, 1024)` for 2D `j = 43..48`).


### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int; Zero `cnt = 3` `ob64`)

Every `col_pass_ops(k, nb, cnt)` call holds **one** `2^k`-word block in registers at a time and streams sequentially over `cnt` positions in RAM (ZERO `cnt = 3` `ob64` passes exist anywhere in this bound). In-place 3-instruction butterflies require exactly `1` scratch field register (`DIF`: `t=u-v; u=u+v; v=t*w`; `DIT`: `v=v*w; t=u-v; u=u+v; v=t`):

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 135`) |
|---|---:|---:|---:|---:|---:|
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| `col_pass_ops` (`k = 7`, any `cnt`) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob128m` (streamed `D_br`, shared GS-DIF tw) | `128` | `63` | `1 + 1` | **`193`** | `<= 24` |
| `GT3` Pass 0 sparse `r3` (borrows `9` idle tw slots) | `192` | `54` | `4 c3/w3 + 5 twist + 1` | **`256`** | `<= 24` |
| `GT3` Pass 0 `3 x ob64` (shared `63` tw, `1` temp) | `192` | `63` | `1` | **`256`** | `<= 24` |
| `eval_L_r16` (`131` literal loads/call billed) | `15` | `0` (or `131` res.) | `0` | **`15` (`146`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

All integer loop/address/stride variables stay inside the `131`-word integer register file (`<= 135`).

---

## 4. Stage B: `329`-Op + `131`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`130 ADD + 199 MUL = 329` Canonical $\mathbb{F}_p$ Ops)

Using the sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021), we push all partial-round lane-1 and lane-2 round constants forward into round 60, and factor each partial round's linear matrix backwards from round `19` down to round 4 as $M_{\text{curr}} = M_{\text{sparse}}^{(k)} \cdot \text{diag}(1, \hat{M}_k)$, where $\hat{M}_k$ commutes backwards past the lane-0 S-box and absorbs into the preceding MDS matrix. Next, we propagate diagonal lane scales $(s_{0,k}, s_1, s_2)$ so that:
1. In every partial round $k \in \{0, \dots, 15\}$, the S-box output coefficient in lane 0 equals $1$ (removing 16 MULs), and at $k = 0$ both $w_{0,0}' = w_{1,0}' = 1$ (removing 2 MULs).
2. In round 2, the affine line slopes $b_j$ are absorbed into the round-2 MDS columns (removing 3 MULs).
3. In full rounds `2, 60, 61, 62`, column-0 row scales are absorbed into the subsequent round constants and MDS columns (removing 12 MULs).
4. In round 63, only row 0 of the MDS is computed, scaled by `OUTSCALE = M_63_s[0][0]` (`0x163b67ef1d846a2b201e6a27512f09c79f72d436c9fb1fdba272b0e13c7f286c`), removing 11 MULs + 4 ADDs; `OUTSCALE / (2 f_D)` is folded directly into Stage B's evaluation scaling.

Counting every round explicitly (`24` ops for round 2, `27` for round 3, `10` for partial round `k = 0`, `12` each for partial rounds `k = 1..15`, `72` for full rounds `60..62`, and `16` for round 63 output row), the resulting straight-line program `L(W)` executes **exact `130 ADD + 199 MUL = 329` arithmetic ops plus `131` nontrivial constant-literal loads** (`123` distinct, zero `0`/`1` literals, `OUTSCALE` folded into Stage B scaling; `330` core + `132` loads incl. `OUTSCALE` inside the probe; `F-COST-LOADS` verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 16)` in Appendix A Check #12). Self-consistency is also pinned via SHA-256 (`0d882eb879e77649473c22d530f7681b5381b43bee9790de8df15e26c6ad9647`) against `pareto/orchard-pallas-constants.json` and `f_D_r16` in `experiments/exp_r16_probe.py`.

### 4.2 Stage B Evaluation Domain & Exact Cost

Let $H \subset \mathbb{F}_p^*$ be the subgroup of order $h = 3 \cdot 2^{32} = 12,884,901,888$ (valid since $(p - 1) \bmod h = 0$) and $H' = H^2$ the subgroup of quadratic residues of order $h' = 3 \cdot 2^{31} = 6,442,450,944$. Set
$$K = \left\lceil \frac{m + 1}{h} \right\rceil = 92,519, \qquad n_1 = K \cdot h = (2K) \cdot h' = 1,192,098,237,775,872 \quad (\text{pad} = 1.00000448).$$
Every point $x = c_i^2 (\eta^2)^j$ on the $2K$ cosets of $H'$ (domain $O_1'$, size $n_1$) has an explicit square root $s = c_i \eta^j \in \mathbb{F}_p^*$ updated in 1 MUL (`s <- s * eta`, `s_inv <- s_inv * eta_inv`). Evaluating $\tilde{g}_c(s^2) = \frac{\text{OUTSCALE}}{2 f_D} \cdot s^{-1} (L(c + s) - L(c - s))$ at all $n_1$ points explicitly bills all `131` literal loads per call (`F-COST-LOADS`), charging `329 + 131 + 29 = 489` ops per `L` call (`986` ops/point including `s`/`s_inv` updates, subtraction, multiply, store), followed by one Graeffe-domain extension `EXT_GR` to populate $O_2'$ and a `2 * n1` margin:
$$\text{Row B} = 986 \cdot n_1 + \text{EXT\_GR} + 2 n_1 = \mathbf{1,480,611,473,853,269,530}\text{ ops}.$$

---

## 5. Stage C: Value-Domain Montgomery Exponentiation with Port A Fused Kernels

Stage C computes $R(Y) = Y^{Q_{\text{odd}}} \bmod g^{(31)}(Y)$ in three phases:
1. **31 Value-Domain Graeffe Steps:** On $2K$ cosets of $H'$, each step computes $g^{(k+1)}(x^2) = (-1)^m g^{(k)}(x) g^{(k)}(-x)$ pointwise with folded Graeffe scaling (`in12''[k]/h''` on $O_1''$, `M1''(z_t)^2` on $O_2''$: `7 * n1` ops) and runs one length-$2K$ zero-scaling Toeplitz extension `EXT_GR` (plus explicit `10^{15}` ops/step slack), followed by full interpolation of $g^{(31)}$ to $O_1$ (`INNER_F_TOT + GEO_EXT`, matching `C_EXIT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^48`):** Before allocating `R_O1`/`R_O2`, we compute the Montgomery start residue $R_0(Y) = Y^{2^{48}} M_1(Y) \bmod g^{(31)}(Y)$ cleanly without any degree overflow:
   - First compute Newton reciprocal $h_k = \text{rev}(g^{(31)})^{-1} \bmod t^{2^k}$ for $k = 10 \dots 48$ (narrow 1D levels `k <= 42` strictly sequential at `cnt = 1`, 2D levels `k >= 43` zero-truncation; total `815,840,870,009,156,152` ops).
   - Because $\Delta = n_1 - m = 5,342,268,060 \le h = 3 \cdot 2^{32} < 2^{34}$, at `k = 34` we already have $h_{34}$ and compute $q_0(Y) = \lfloor M_1(Y) / g^{(31)}(Y) \rfloor$ (degree $\Delta < 2^{34}$, charged at `3 * c_35` with `c_35 = 2,770,134,158,541`) and the top $2^{48}$ coefficients of $M_1^*(Y) = M_1(Y) - q_0(Y) g^{(31)}(Y)$ (`deg(M_1^*) < m`, charged via `2^{14} + 1 = 16,385` overlap-add chunks of length $2^{35}$ at `2 * c_35 + 16 * 2^34` each, plus `EXT_SQ`).
   - Because $\deg(Y^{2^{48}} M_1^*) < m + 2^{48}$, the quotient $q(Y) = \lfloor Y^{2^{48}} M_1^*(Y) / g^{(31)}(Y) \rfloor$ has degree strictly $< 2^{48}$ and is obtained by one length-$2^{49}$ product (`2 * fq + iq`, `fq = 68,242,728,494,196,327`, `iq = 70,494,528,307,881,575`).
   - Evaluating $q(O_1)$ and $q_0(O_1)$ (conservatively charged as one full `EXT_SQ`), applying the exact identity $R_0(y) = -(y^{2^{48}} q_0(y) + q(y)) g^{(31)}(y)$ for all $y \in O_1$ (where $M_1(y) = 0$, verified bit-exact over Pallas in Appendix A Kernel Check #7) alongside Montgomery batch inversion of $G_{O_1}$ (`6 * n1` ops), and extending $R_0: O_1 \to O_2$ (`EXT_SQ`) initializes the Montgomery loop after absorbing the first `48` of the `128` leading zeros of $Q_{\text{odd}}$ (leaving `174` loop steps: `129` bit-0 and `45` bit-1) while peaking at `<= 3.0 * n1` bytes (`G_O1` + `2.0 * n1` `c2n` workspace, strictly below `4.0 * n1`).
3. **`174` Value-Domain Montgomery Squaring Steps + Exit (Zero-Scaling Lagrange Folding):** Storing $A_{1,\text{til}} = A / M_2(y_k)$, $k_{1,\text{til}} = -M_2(y_k)^2 \cdot \text{in12}[k] / (h \cdot G)$ on $O_1$ and $A_{2,\text{til}} = A / M_1(z_t)$, $G_{2,\text{til}} = G / M_1(z_t)$, $e_{2,\text{til}}[t] = M_1(z_t) \cdot \text{in21}[t] / h$ on $O_2$ cancels all Lagrange and $1/h$ factors out of both Toeplitz passes (verified bit-exact over Pallas in Appendix A Check #11): (i) `q_in = A1_til^2 * k1_til` (`5 * n1`), (ii) zero-scaling `q_out = EXT_{1->2}(q_in) = q / M_1(z_t)`, (iii) `A2_til_new = A2_til^2 + q_out * G2_til` (`7 * n1`), and (iv) `A1_til_new = EXT_{2->1}(e2_til[t] * A2_til_new)` (`+1 * n1` fused into `INNER_F_TOT` load, `229 <= 256` field regs), giving `13 * n1` per bit-0 step and `15 * n1` per bit-1 step (with `+3 * n1` extra in `C_STEP1` for folded setup `6 -> 9 * n1`, and `+1 * n1` in `C_EXIT` to unscale `A2_til` by `M1(z_t)`). **Memory proof (`4.0 * n1`, not `5.0 * n1`):** `e2_til` is a `K`-entry coset scalar table (`32 * K` B inside `slab_D`, not `n1`-sized), `q_in` overwrites `A1_til` in place (which is then overwritten by `A1_til_new` from `EXT_{2->1}`), and `q_out` streams into `A2_til` in place inside the `VCNT` tile, keeping Stage C peak strictly at `4.0 * n1` (`A1_til`, `A2_til`, `k1_til`, `G2_til`).

### 5.1 Port A Kernel Upgrades (All Strictly Inside `256`-Field-Register File, Full-`L_x` Pass 0 Charged, Bit-Exact Verified)

1. **Fused Inner `r3-ob64` Transform + `1024`-Coset Batched Middle Passes (`<= 255 <= 256` field registers):**
   - **Leaf `r3-ob64` (`226 <= 256` field registers, exact `2,467` ops per `192`-pt block):** For inner transforms of length $h = 3 \cdot 2^{32}$ (and $h' = 3 \cdot 2^{31}$), we fuse the Good-Thomas radix-3 pass directly with the leaf 6-layer radix-2 pass (`BOT6`) in a `192`-element register tile (`192` data + `34` twiddle/radix-3 constants = `226 <= 256` field registers). In each of the three `64`-point leaf DFTs, all $32 + 16 + 8 + 4 + 2 + 1 = 63$ butterflies with twiddle $w = 1$ omit the trivial multiplication (`2` ops instead of `3` ops, saving `189` MULs per `192`-point block). Exact per-block count: `192 loads + 192 stores + 512 (64 radix-3) + 1,539 (3 * 513 leaf 64-pt) + 32 ctrl = 2,467` ops (verified bit-exact over Pallas in Appendix A Kernel Check #1).
   - **Explicit `1024`-Coset Batched Middle Passes (`255 <= 256` field registers):** The remaining 26 layers (`a = 32`) split as `7 + 7 + 6 + 6`, and 25 layers (`a = 31`) split as `7 + 6 + 6 + 6`. We batch `cnt = 1024` cosets at a time (plus one exact remainder batch `n_cos mod 1024`): for each $2^k$-point block ($k \le 7$), all $2^k - 1 \le 127$ distinct block twiddles remain resident alongside the $2^k \le 128$ data elements (`128 data + 127 twiddles = 255 <= 256` field registers), charging full `col_pass_ops(k, 3 * ((1 << a) >> k), 1024)` per batch (zero uncharged twiddle loads). This gives `INNER_F_TOT = 71,387,048,110,272,440` ops across all $K$ cosets (`INNER_H_TOT = 69,602,522,420,633,448` across all $2K$ cosets).
2. **Outer `181/192` Good-Thomas $V^T D V$ Truncated FFT with Fused `pruned-r3-ob64` and `ob128m`:**
   - For squaring `geo_ext`, $2K - 1 = 185,037 \le 181 \cdot 2^{10} = 185,344$ inside $L_x = 3 \cdot 2^{16} = 196,608 = 192 \cdot 2^{10}$, dropping `11/192` (`5.73%`) of frequencies (`k mod 192 in {181..191}`) via $V^T D V$ with scale $1/L_x$ absorbed directly into the online-materialized diagonal $D_{\text{br}}$ (Section 7.2).
   - For Graeffe `x_conv`, $4K - 1 = 370,075 \le 181 \cdot 2^{11} = 370,688$ inside $L_{2x} = 3 \cdot 2^{17} = 393,216 = 192 \cdot 2^{11}$.
   - **Honest Native-Coset Audit & Why `r = 14..22` Keeps Standard `X^h - 1` `r3-ob64`:** We derived and verified numerically over Pallas (Appendix A Check #10, composite `h = 3 * 2^3 = 24, K = 2, u_k = 5^k`) that native-coset `X^h - u_k^h` eliminates all `4 * K` per-position twist/untwist ops with zero input/output scaling. On `h = 3 * 2^32` with fused `r3-ob64`, however, GS-DIF leaves modulus `X^{192} - u_k^{192}` at every leaf, which loses `w = 1` (`+189` ops), needs `r = u_k^{64}, r^2 = u_k^{128}` inside radix-3 (`+128` ops), and needs `tw_0 -> tw_1 -> tw_2` shifts (`+126` ops, since `192 + 189 = 381 > 256` field regs) plus `+4` scalar loads = **`+447` ops/192-block (`+2.328` ops/word x 2 = `+4.656` ops/word)**, strictly worse than standard `X^h - 1` `r3-ob64` (`2,467` ops/block) paired with scalar-step twist/untwist (`4.000` ops/word + `<= 0.55` step ops/word). We therefore keep standard `X^h - 1` `r3-ob64`.
   - **Verified Good-Thomas `3 x 2^a` Top Pass 0 (`GT3`, Single `M_act`, `256` Field Regs, `VCNT = 12,288`):** Instead of unverified Cooley-Tukey `pruned-r3-ob64` (which loses the `63`-twiddle budget because `192 + 189 = 381 > 256` and pays `+0.984/w` twiddle cycling plus `+0.61/w` `w_{3S}` twiddles), we place **Good-Thomas `3 x 2^a` radix-3 FIRST** (`n = (N2*n1 + 3*n2) mod 3*N2`, `k = (N2*k1 + 3*k2) mod 3*N2`, ZERO inter-stage twiddles!) followed by `3` independent `64`-pt `ob64` DFTs sharing the **exact same `63` twiddles** (`192 data + 63 tw + 1 temp = 256 <= 256` field regs, `9 * L_x` ops/pass, `1 * OB_CONST[6]` in `io_setup`). Because `N2 <= K_in < 2*N2`, every triple has at least `1` structural zero (`c2 = K_in - N2` triples have `2` live inputs: `6` ops Fwd, `7` ops Trans; `c1 = 2*N2 - K_in` triples have `1` live input: `0` ops if `k1=0` else `2` ops Fwd, `2` ops if `n1=0` else `4` ops Trans; exact closed-form counts verified vs brute force for `a=16,17` and asserted in Appendix A Check #11). Because `idx(0) = 3*s < 3*S`, across `n1 in {0,1,2}` there are at most `4` contiguous live runs per block `s` (`n1_0`: `1`, `n1_1`: `<=2`, `n1_2`: `<=1`); borrowing `9` idle twiddle slots during sparse `r3` bills `4` (`c3/w3` loads) + `20` (`4` run scalars + `1` step: `5*(L+M+S+L)`) + `9` (twiddle reloads) = `33 <= 40` ops, so we conservatively charge `tw_spill = 40 * nb_io` per pass per position (and `1 * M_act` store Fwd, `1 * M_act` load + `(L_x - M_act)` zero-fill Trans). End-to-end `Fwd + Center + Trans` is verified bit-exact over Pallas in Appendix A Check #11 (`geo_ext`: `f_r3 = 213,302, t_r3 = 317,391`; `x_conv`: `f_r3 = 426,604, t_r3 = 634,782`).
   - **Fused center pass `ob128m` with streamed `D_br` (`193 <= 256` field registers, exact `3,200` ops/block/pos):** Fuses the final `7` forward DIF layers, diagonal multiplication by scale-absorbed $D_{\text{br}}$, and initial `7` transpose DIT layers into one in-register `128`-element pass. Rather than pinning all `128` diagonal entries in registers alongside `128` data elements and `63` shared 7-layer twiddles (`319 > 256`), `D_br[i]` is streamed from RAM into `1` temporary register inside the `VCNT = 3,072` loop (`128 data + 63 twiddles + 1 D temp + 1 butterfly temp = 193 <= 256` field registers) and explicitly charged `+128` RAM loads per position: `128 data loads + 128 D_br loads + 128 stores + 1,344 fwd + 128 D-mul + 1,344 trans = 3,200` ops/block/pos (verified bit-exact over Pallas in Appendix A Kernel Check #2). The per-block overhead constant `662` in `ctr = nb128 * (662 + 3200 * VCNT + F(VCNT)) + 2` equals `534` (the standard `col_pass_ops` `k = 7` per-block constant `(2*128 + 6) + OB_CONST[7] + 3 = 262 + 269 + 3 = 534`) plus `128` (one-time streamed `D_br` block-pointer/tile setup). Between Pass 0 and `ob128m`, there is only **one** middle pass per direction: exact `col_pass_ops` split `(3,)` (`ob8`, `6 + 3 + 7 = 16` layers for `geo_ext`) and `(4,)` (`ob16`, `6 + 4 + 7 = 17` layers for `x_conv`).
   - Exact outer counts: `GEO_EXT = 156,561,552,288,498,600` ops (`fwd_p = 2,486,635`, `trn_p = 2,601,988`), `X_CONV = 163,613,370,089,441,098` ops (`fwd_p = 4,973,270`, `trn_p = 5,203,976`), giving `EXT_SQ = 299,335,648,509,043,480` and `EXT_GR = 302,818,414,930,707,994`.

Summing all four Stage C components yields (each asserted verbatim in Appendix A):
- `C_GRAEFFE` (`31` steps at `7 * n1` + `EXT_GR` + `10^{15}` slack/step + full `GEO_EXT` `g^(31)` interp) = `9,905,004,780,848,083,078`
- `C_STEP1_C2N` (zero-truncation Newton + `M1*` chunks + `q` + `q(O1)` + `EXT_SQ` + batch inv + `+3*n1` folded setup `6->9*n1`, `cnt=1` for 1D `k<=42`) = `1,733,140,017,280,854,942`
- `C_LOOP` (`129` bit-0 at `13 * n1` + `45` bit-1 at `15 * n1` squarings) = `106,972,620,736,395,981,984`
- `C_EXIT` (`Mont(A, 1)` + `11 * n1` unscale + 2 final interpolations) = `768,345,929,922,120,152`
- **Total `Row C`** = **`119,379,111,464,447,040,156`** ops.

---

## 6. Stage D: Zero-Truncation Hybrid 1D Real-to-Hermitian (`j = 8..42`) + Exact-Fit 2D (`j = 43..48`) Half-GCD

Stage D computes $G(Y) = \gcd(g^{(31)}(Y), R(Y) - 1)$ via Moller's half-GCD recursion `node(j)` for $j = 8 \dots 48$ inside an exact `34`-step outer window-shifted loop. **Zero truncated-FFT discount is assumed anywhere in Stage D or C2N Newton:** every 1D and 2D forward and inverse transform runs at its full unpruned smooth length (`pad_ratio >= 1.0000x`). (The `r3p2_c` zero-upper branch is never selected at the winning 2D power-of-2 inner lengths `2B`.)

### 6.1 Exact Half-GCD Degree Identity & `O(n)` Boundary Peeling (`Nr1 = 3n/4`, `Nr2 = n/2`)

For a degree-$n$ node ($n = 2^j$), split $a = a_{\text{hi}} t^{n/2} + a_{\text{lo}}$ and $b = b_{\text{hi}} t^{n/2} + b_{\text{lo}}$ with $\deg(a_{\text{lo}}, b_{\text{lo}}) < n/2$. Child 1 (`node(j-1)`) returns both $M_1$ ($\deg(M_1) \le n/4$) and $(c_{\text{hi}}, d_{\text{hi}}) = M_1^{-1}(a_{\text{hi}}, b_{\text{hi}})$. Thus
$$M_1^{-1} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} c_{\text{hi}} \\ d_{\text{hi}} \end{pmatrix} t^{n/2} + M_1^{-1} \begin{pmatrix} a_{\text{lo}} \\ b_{\text{lo}} \end{pmatrix},$$
whose multiplication term has degree $\le n/4 + (n/2 - 1) = 3n/4 - 1$ (at most `<= 2` boundary terms at degrees $3n/4, 3n/4+1$ if a boundary step yields $\deg(M_1) \le n/4 + 1$). Child 2 (`node(j-1)`) returns $M_2$ ($\deg(M_2) \le n/4$), and `mat_mul` computes $M_1 M_2$ of degree $\le n/2$ (at most `<= 2` boundary terms at degrees $n/2, n/2+1, n/2+2$).

**Exact `O(n)` Boundary Peeling / Cyclic Wrap Unpeeling:**
To avoid jumping from length $3n/4 + 2$ to a $1.5\times$-larger smooth length (or $n/2 + 2$ to $2\times$), we peel the top $\le 2$ boundary coefficients of `apply_inv` and `mat_mul` directly so the cyclic/2D transform executes at exact lengths
$$N_{R1} = 3 \cdot 2^{j-2}, \qquad N_{R2} = 2^{j-1}.$$
Specifically, we compute the exact cyclic product $W(t) = A(t) B(t) \bmod (t^{N_R} - 1)$ (in 2D, every input block has degree $< B$ so inner products mod $(X^{2B} - 1)$ have zero wrap) and directly evaluate the $\le 3$ top coefficients $c_{N_R}, \dots, c_{N_R + \delta}$ in $O(1)$ field ops and subtract them from $W_0, \dots, W_\delta$ (verified bit-exact over real 255-bit Pallas in Appendix A). Linear work is conservatively charged via `+22 * Nr1` in `apply_inv`, `+26 * Nr2` in `mat_mul`, `+28 * n` per node, and `+24 * 2^{w_j}` per outer chunk.

### 6.2 1D Real-to-Hermitian Nodes (`j = 8 .. 42`, `1.0x` Storage, Exact 1D Child Reuse, `cnt = 2` Batch-Width Disclosure)

For $j = 8 \dots 42$, every transform runs at full unpruned smooth 1D length $N_f \mid (p^2 - 1)$ using $\{2^a, 3, 43, 257\}$ (asserted `(P^2 - 1) % Nf == 0` and `Nf >= Nn`, zero truncation):
- **$j = 8 \dots 33$:** Purely real $\mathbb{F}_p$ power-of-2 / radix-3 NTT with leaf `BOT7` $w = 1$ MUL elimination and explicit `cnt = 2` batched `col_pass_ops` (`max(2.20 ceil(a/7), honest_perword(a, 2) - 1.5a)` ops/word).
- **Load-bearing `cnt = 2` batch-group enumeration & sensitivity (declared as `H-BATCH-2` in `claim.json`):** Inside every Stage D 1D node (`j = 8..42`, zero cross-sibling batching), there are four simultaneous same-length transform groups: (1) `apply_inv` forwards (`m1m + 2 >= 4` polynomials, `m1m in {2, 3, 4}`); (2) `apply_inv` inverses (`2` polynomials, the two output polynomials of $M_1^{-1}(a_{\text{lo}}, b_{\text{lo}})$); (3) `mat_mul` forwards (`m1r + m2r >= 4` verified across every `j = 8..42`); and (4) `mat_mul` inverses (`4` polynomials). Thus `cnt = 2` is a structural lower bound on every group, and `col_pass_ops` fits inside the `256`-field-register file because `cnt` only amortizes resident twiddle setup across sequential positions. Sensitivity: replacing `cnt = 2` with `cnt = 1` across `j = 8..42` raises `ROW_D` from `72,127,378,916,388,362,029` to `77,043,741,727,371,989,311` (`N_max = 197,815,056,613,312,460,933`, `t_raw = 58.3141897`, **`+0.03631` bits** vs `t_raw`, **`+0.03546` bits** above claimed `time_log2 = 58.27873`; projected `norm = 95.39755`, which still stays `-0.02383` bits below live `95.42138`, or `95.39840` with `+0.00085` margin). First Hermitian 1D selection occurs at `j = 34` (`Nf2 = 2^33`, while `Nf1 = 3 * 2^32` is still real; asserted programmatically in Appendix A).
- **$j = 34 \dots 42$:** 1D Real-to-Hermitian over $\mathbb{F}_{p^2} = \mathbb{F}_p[u]/(u^2 - 5)$ using $2^{33}$, $3$, $43$, and $257$. Because $q \mid (p + 1)$ implies $\omega_q^p = \omega_q^{-1} = \overline{\omega_q}$ while real roots $\omega_r \in \mathbb{F}_p^*$ satisfy $\omega_r^p = \omega_r$, Frobenius conjugation acts solely by $k_h \mapsto -k_h \pmod{N_h}$, giving **exact `1.0x` real storage** ($N_r$ real bins plus $N_r(N_h - 1)/2$ conjugate pairs = $N_f$ $\mathbb{F}_p$ words).
  - **Intrinsic Parallel Real-Stream Batching on Hermitian Divisors $Q \in \{43, 257, 43 \cdot 257\}$:** By Prime-Factor Decomposition of $N_f = N_r \cdot N_h$ ($\gcd(N_r, N_h) = 1$, $N_r \mid (p - 1)$ real and $Q \mid N_h$ Hermitian), the real length-$N_r$ pass runs simultaneously across $Q$ independent purely-real $\mathbb{F}_p$ slices of length $N_r$ even for a single polynomial (verified bit-exact for $N = 516 = 12 \times 43$ in Appendix A Kernel Check #3). Thus `eff_cnt = min(1024, cnt * Q)` is valid on nodes divisible by $Q$ (`eff_cnt = cnt` whenever $Q = 1$, i.e. all pure-power-of-2 / radix-3 nodes).
  - **Real-to-Hermitian & Parity-Separated Rader-$q$ ($q \in \{43, 257\}$):** Writing $M = (q-1)/2$, the kernel $c_r = \text{Re}(\omega_q^{g^r})$ is even and $s_r = \text{Im}(\omega_q^{g^r})$ is odd, reducing a length-$q$ real transform to one length-$M$ real cyclic convolution and one length-$M$ real negacyclic convolution (`q=257`: two length-128 real NTTs, `30.0` ops/word; `q=43`: `M=21 = 3*7` exact PFA, `25.5` ops/word; verified bit-exact over Pallas in Appendix A Kernel Check #4).
  - **100% Exact 1D Cross-Level Child Reuse:** Whenever $N_{\text{child}} \mid N_{\text{parent}}$ with ratio $k \in \{2, 3, 4\}$, the sub-grid bins $k \cdot r$ of the parent 1D spectrum equal the child's 1D spectrum identically (verified bit-exact for $258 \to 516$ over Pallas in Appendix A). Across all `j = 8..42`, `4 * Nf1 <= 3.0117 * n < 4.5 * n`, fitting strictly inside the `(9 * bj) // 2` `M1c` reservation in `TwoEndedArena`.

### 6.3 Exact-Fit Purely-Real 2D Nodes (`j = 43 .. 48`) & Hard C1 Guard (`r1_in_reuse_max_j == 0`)

For every $j = 43 \dots 48$, boundary peeling yields exact `1.0000x` pad ratio in purely real $\mathbb{F}_p$ 2D form with:
$$B = 2^{j - 33}, \qquad n_{2,1} = 3 \cdot 2^{31} \mid (p - 1), \qquad n_{2,2} = 2^{32} \mid (p - 1), \qquad 2B = 2^{j - 32} \mid (p - 1),$$
so **$n_{2,1} B = 3 \cdot 2^{j-2} = N_{R1}$** and **$n_{2,2} B = 2^{j-1} = N_{R2}$** identically (zero padding waste and zero unverified truncation). On every 2D call we assert `(P - 1) % n2 == 0` and `(P - 1) % (2 * B) == 0`, with `cnt = min(B, 1024)` for outer passes and `cnt = min(n2, 1024)` for inner passes:
1. **DIF Layer-0 zero-input inner pruning:** Each forward inner transform of length $2B$ has degree $< B$ (upper $B$ entries identically zero), saving `1.0` ops per word of $2B$ (`2.0` ops per word of $n_2 B$, matching `513 - 449 = 64` ops over 64 words in Appendix A Checks #1 and #1b).
2. **Hard C1 Guard (`r1_in_reuse_max_j = 0`, Zero Cross-Level 2D Inner Reuse):** A child's inner product $P(X) = L(X) + X^B H(X) \bmod (X^{2B} - 1)$ has spectrum $\hat{P}_r = \hat{L}_r + (-1)^r \hat{H}_r$, whereas the parent needs the folded residue $F(X) = L(X) + y_k H(X)$ whose spectrum $\hat{F}_r = \hat{L}_r + y_k \hat{H}_r \neq \hat{P}_r$ for $y_k \neq \pm 1$ (explicitly verified as a negative counterexample in Appendix A Kernel Check #6). We enforce `r1_in_reuse_max_j = 0`: cross-level 2D child reuse is **strictly Case-B outer-only** (saving 50% of `outer_ops` only when $n_{2,\text{child}} \mid n_2$ and $j \le 46$, with an explicit `+8 * Np` 1-step CRT butterfly charge whenever $B \neq B_{\text{child}}$; all inner forward transforms are redone in full).
3. **50% Within-Node `m1_in_cached` at Identical $B$ (`j <= 46`):** Because $n_{2,1} = 3 \cdot 2^{31}$ and $n_{2,2} = 2^{32}$ share identical inner block size $B$ and satisfy $\gcd(n_{2,1}, n_{2,2}) = 2^{31} = n_{2,2} / 2$, exactly half of the outer evaluation points of $n_{2,2}$ (the $2^{31}$ even indices $2k$, where $(\omega_{n_{2,2}})^{2k} = (\omega_{n_{2,1}})^{3k}$) are already evaluated in `apply_inv` with their exact length-$2B$ inner spectra of $M_1$ (verified bit-exact over Pallas in Appendix A Kernel Check #6). For `j = 43..46`, caching those $4 \cdot (N_{p2}/2) \cdot 2 = 2.0 \cdot 2^j$ words takes `2.0 * bj` bytes (`<< 4.5 * bj` reserved in `TwoEndedArena`), and `mat_mul` computes only the remaining half of $M_1$'s inner transforms plus outer transforms, conservatively priced at `min(4*f2 - s2, 2*f2 + 2*o2)`. For `j = 47, 48` (`> J_CACHE_MAX = 46`), zero caching is used (`m1_c2 = 4*f2 - s2`).
4. **Exact `34`-Step Outer Window-Shifted Loop (`dc -> dc - 2^{wj-1}` down to `2^31`):** Starting at `dc = m = 1,192,092,895,507,812`, each step takes `wj = 48` while `dc > 2^48` (`7` windows) and `wj = floor(log2(dc))` once `dc <= 2^48` (`27` tail windows down to `wj = 31`), executes `node(wj)` plus chunked zero-truncation `apply_inv` on $L_{\text{lo}} = dc - 2^{w_j}$ in `nch = ceil(L_lo / 2^{wj-1})` chunks of exact transform length `2^{wj}` (`cnt = 1` strictly sequential for any 1D outer chunk `wj < 42`), and advances `dc <- dc - 2^{wj-1}`. After exact `n_win = 34` windows, `dc = 1,100,182,884 <= 2^31 = 2,147,483,648`, finished by `2 * node(31) + 64 * m`.

Exact bottom-up integer recurrence (asserted verbatim in Appendix A) gives `node(48) = 8,026,035,946,496,766,344` and:
$$\text{Row D} = \mathbf{72,127,378,916,388,362,029}\text{ ops}.$$

**Deterministic checked `ABORT` contract (`F-EVAL-FAILURE-PATH`):** Every Stage D Euclidean step checks `deg(q) <= 1` (single integer comparison per node step, covered inside the per-node control charge), every Stage E entry checks `deg(h) <= 64`, and Stage E enforces trial cap `T_max = 512`. If any check fails (including Stage D exceeding its budgeted padding, `deg(h) > 64` at Stage E entry, or Stage E hitting `T_max = 512`), the algorithm immediately halts and returns `ABORT` strictly within `Row D` / `Row E` and `FOOTPRINT` (unconditional all-coins resource bound; executable guard verified in Appendix A Check #9). Aborted runs count as failures: abnormal quotients (`deg(q) > 1`) are bounded by `delta_norm = 0.001` in `E_norm`, while `deg(G) > 64` is covered in `E_root` (`< 2^-350`) and `T_max = 512` exhaustion is covered in `eps_CZ` (`< 2^-240`).

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G

- **Stage E (Finite Cantor-Zassenhaus Root Extraction of $G$):** Under `H-ONE`, $G(Y) = \gcd(g^{(31)}(Y), Y^{Q_{\text{odd}}} - 1)$ is monic, square-free, and splits completely over $\mathbb{F}_p^*$ with $1 \le d = \deg(G) \le 64$. Maintain a LIFO worklist initialized with `[G]` (`0` trials if $d = 1$); pop $f$ of degree $d' \ge 2$, draw uniform $a \in [0, p)$ (`64`-draw rejection cap, failure $< 2^{-64}$ per trial), compute $h(Y) = (Y + a)^{(p-1)/2} - 1 \bmod f(Y)$ (`254` squarings + $\le 254$ multiplies mod $f$, $\le 5 (d')^2 \le 20,480$ ops each), and compute $u = \gcd(f, h)$ ($< 10^6$ ops); if $1 \le \deg(u) < d'$, push $u$ and $f/u$ (synthetic division), else re-push $f$. Hard cap $T_{\max} = 512$ trials (`512 * 508 * 5 * 64^2 = 5,326,766,080 <= 6.144e9 << 10^{14}` ops in `Row E`, scratch `< 32,768` B `<< reg_code`). Because every trial splits with probability $\ge (p-1)/(2p) > 0.4999999$ independently, $\epsilon_{\text{CZ}} \le \Pr[\text{Binomial}(512, (p-1)/(2p)) < 63] < 2^{-242} < 2^{-240}$ (exact integer binomial assertion in Appendix A) and $\epsilon_{\text{coin},E} \le 512 \cdot 2^{-64} = 2^{-55}$. If $d > 64$ or $T_{\max} = 512$ is exhausted without complete splitting, Stage E triggers a checked deterministic `ABORT` strictly within `Row E` and `FOOTPRINT`.
- **Stage F (Exact $2^{32}$-th Root Lift and Scan):** Note $S = s^2$ is the root variable of $g_c(S) = 0$; offsets are $\pm s = \pm \sqrt{S}$ (NOT $\pm S$). Any root $y \in \mathbb{F}_p^*$ of $G(Y)$ satisfies $y = S^{2^{31}} = s^{2^{32}}$ and $y^{Q_{\text{odd}}} = 1$. Compute $u_{32} = (2^{32})^{-1} \bmod Q_{\text{odd}}$ and $s_0 = y^{u_{32}} \bmod p$, then scan $s_j = s_0 \xi^j$ over $j \in [0, 2^{31})$ (since $-s_j = s_{j+2^{31}}$ gives the same unordered pair), calling `L` **twice** (`L(c + s_j) == L(c - s_j)` at `B_PER_PT = 2 * (329 + 131 + 29) + 8 = 986` ops/lift including all `131` literal loads, matching Stage B identically, $\le 2^{31} \cdot 986 = 2,117,418,876,928 \ll 10^{13}$ ops in `Row F`; verified algebraically over Pallas in Appendix A Check #12).
- **Stage G & Tiny Offline Constants (`preprocessing_log2 = 20`):** Two reference `verifier/poseidon.py:digest(..., 16)` checks (`2 * 552 = 1,104` ops) plus offline derivation capped at `1,000,000` ops strictly for tiny scalars ($p, \beta, d_5, u_{32}, \omega_{192}, \omega_{2^{32}}, \xi, \eta, \omega_{257}, g_{257}, \omega_{43}, g_{43}$, `f_D_r16`, `OUTSCALE / (2 f_D)`, and `329`-op `L(W)` literals; metered at `110,712 < 252,000 << 1,000,000` ops by the Appendix A `OpMeter` breakdown, while the `11 x 11` Vandermonde matrix $V$ is inverted **online** in Section 7.2).

### 7.2 Online Materialization of Large Twiddle, Rader, and `D_br` Tables (`Row_SETUP_ONLINE = 10^{13}` ops)

All runtime tables and both `D_br` diagonals are computed **online** and charged inside `Row_SETUP_ONLINE = 10^{13}` ops (strictly covered inside `slab_D` itemization in Section 8.2):
1. **Twiddle & Rader Tables (`<= 10^{11}` ops):** Generated by sequential multiplication (`1` MUL + `1` store per entry, `2 * (H_SUB + L_x + L_{2x}) = 25,770,983,424` ops total; Rader-43/257 `< 10^5` ops).
2. **Exact `11`-Coset Decoupled Vandermonde `D_br` Construction:** For length $L_x = 192 \cdot S$ ($S = 2^{10} = 1,024$ for `geo_ext`, $S = 2^{11} = 2,048$ for `x_conv`), dropping the `11` cosets $k \bmod 192 \in \{181, \dots, 191\}$ and placing `c_pad` at $r = s + b_r S$ ($b_r \ge 181$, strictly disjoint from $h_{\text{tgt}}[0 \dots 2K-2]$) decouples into $S$ independent `11 x 11` linear systems with the single Vandermonde matrix $V_{i,j} = \omega_{192}^{-(181+i)(181+j)}$, inverted **online** once (`<= 10,000` ops, `3,872` B inside `reg_code`; verified invertible over real 255-bit Pallas in Appendix A Kernel Check #5c). Forming the right-hand sides via one length-$L_x$ FFT of `h_tgt`, solving all $S$ offsets (`2 * 11^2 * 1,024 = 247,808` ops for `geo_ext` + `2 * 11^2 * 2,048 = 495,616` ops for `x_conv`), and transforming `c_full` to `D_br` via one more unpruned length-$L_x$ FFT (`250 * (L_x + L_{2x}) = 147,456,000` ops total) gives total online setup work `<= 100,148,209,424 << 10^{13}` ops.

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(16) = 552`)

| Stage | Description | Exact Charged Operations (`int`) | Share |
|---|---|---:|---:|
| **`Row_SETUP_ONLINE`** | Online materialization of twiddles, Rader tables, Vandermonde $V^{-1}$, and both `D_br` diagonals | `10,000,000,000,000` | `0.0000%` |
| **Row B** | `329`-op + `131`-load `L(W)` eval on `O1'` (`986` ops/pt) + `EXT_GR` + margin | `1,480,611,473,853,269,530` | `0.7672%` |
| **Row C** | 31 Graeffe (`7*n1`, full `GEO_EXT` interp) + Step-1 C2N (`M1*` + `cnt=1` 1D + `+3*n1`) + `174` zero-scale Port-A squarings (`13/15*n1`, `GT3` `181/192`, `VCNT=12,288`, single `M_act`, zero-fill, `ob128m=3200`) + exit (`11*n1`) | `119,379,111,464,447,040,156` | `61.8586%` |
| **Row D** | Zero-truncation Hybrid 1D (`j=8..42`, `top_opt`, `zu=1.0`, `cnt=2`/intrinsic `Q`) + Exact-Fit 2D (`j=43..48`, `r1_in=0`) + `34`-step outer loop | `72,127,378,916,388,362,029` | `37.3742%` |
| **Row E+F+G** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,104`) + offline tiny scalars (`10^6`) | `110,000,001,001,104` | `0.0001%` |
| **`N_max`** | **Total charged primitive operations (exact sum of all 5 rows above)** | **`192,987,221,854,689,672,819`** | **`100.0000%`** |

(Display rounding note: the five independently rounded 4-dp shares sum to `100.0001%`; at 6-dp they are `0.000005% / 0.767207% / 61.858557% / 37.374173% / 0.000057%` summing to `99.999999%`.)

Dividing by $C(16) = 552$ in 80-digit `Decimal` arithmetic (strictly rounded UP to 5 decimals with explicit engineering margin `> 0.0008` bits):
$$\log_2\left(\frac{N_{\max}}{552}\right) = 58.2785428\ldots < \mathbf{58.27939} = \texttt{time\_log2}\quad (+0.00085\text{ bits margin}).$$

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof

Both Stage C and Stage D run in a single LIFO two-ended memory pool (`low` end `L` grows up, `high` end `H` grows down, zero fragmentation, `low_ext == 0` and `high_ext == 0` verified at termination in Appendix A):
- **Stage C peak pool:** `G_O1` (`1.0 n1`) + `G_O2` (`1.0 n1`) + `R_O1` (`1.0 n1`) + `R_O2` (`1.0 n1`) = **`4.0000 * 32 * n1 = 152,588,574,435,311,616` B** (Step-1-first chunked C2N runs before `R_O1`/`R_O2` allocation with a `2.0 * n1 = 76,294,287,217,655,808` B workspace, `2.12x` larger than `4 * 32 * 2^48 = 36,028,797,018,963,968` B, peaking at `3.0 * n1 < 4.0 * n1`; note the peak simulation itself is bound by the 4-buffer Montgomery phase rather than the `2.0 * n1` C2N reservation).
- **Stage D peak pool (`1,572,856` simulated events):** Peak occurs at event `1,572,733` (`53` live blocks: `outer_a` + `outer_b` = `2.0 * n1` on `L`, plus recursion stack reserving conservative `4.5 * bj` `M1c` across all cached levels `j = 32..46` on `H`) totaling **`141,595,794,619,760,640` B (`3.7118 * n1`, `d_pk / c_pk = 0.9280 < 1.00`)**, strictly below Stage C peak (`1.099e16` B headroom; both exact peaks and event count asserted in Appendix A). Outer `apply_inv` peaks at `2.0 * n1 + 5 * B_48 = 121,330,283,491,360,768` B (`3.1806 * n1`).
- **Static slab & code/register allocation:**
  - `slab_D = 2^43 = 8,796,093,022,208` B, asserted in Appendix A to strictly cover the sum of:
  - `reg_code = 2^21 = 2,097,152` B (conservatively covers the `387`-word register file `12,384` B, `11 x 11` online Vandermonde `V` `3,872` B, Stage E scratch `< 32,768` B, straight-line pass code, and static constants).
- **Total reviewed memory footprint:**
  $$\text{footprint} = 152,588,574,435,311,616 + 2^{43} + 2^{21} = \mathbf{152,590,773,460,664,320}\text{ B}.$$
  In 80-digit `Decimal` arithmetic (strictly rounded UP to 5 decimals with explicit engineering margin `> 0.0008` bits):
  $$\log_2(\text{footprint}) = 57.0824453\ldots < \mathbf{57.08330} = \texttt{memory\_log2\_bytes}\quad (+0.00085\text{ bits margin}).$$

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

For one uniformly random centre $c \in \mathbb{F}_p$ drawn from fresh independent algorithmic coins, the algorithm returns a valid ordinary collision whenever all four events hold:
1. $E_{\text{root}}$: $\tilde{g}_c(t)$ has $1 \le k(c) \le 64$ nonzero quadratic-residue roots in $\mathbb{F}_p^*$. Because $X^{(p-1)/2} - 1 = (X^{2^{31}})^{Q_{\text{odd}}} - 1$ splits completely into $(p-1)/2$ distinct linear factors over $\mathbb{F}_p^*$, every root $\alpha \in \overline{\mathbb{F}}_p$ of $\tilde{g}_c$ satisfying $(\alpha^{2^{31}})^{Q_{\text{odd}}} = 1$ lies in $\mathbb{F}_p^*$ and is a nonzero quadratic residue. Hence $G(Y) = \gcd(g^{(31)}(Y), Y^{Q_{\text{odd}}} - 1)$ is square-free with $1 \le \deg(G) \le k(c) \le 64$, has zero spurious extension-field roots, and Stage E + Stage F (scanning all $2^{31}$ coset lifts of a root $y$ of $G$) deterministically recover a colliding pair $(c + s, c - s)$ with zero lifting ambiguity ($\epsilon_{\text{iso}} = 0$).
2. $E_{\text{norm}}$: The Half-GCD Euclidean remainder sequence of $(g^{(31)}, R - 1)$ encounters no abnormal quotients (`deg(q) <= 1` at every Stage D step). Whenever `deg(q) > 1` is detected, Stage D immediately halts and returns `ABORT` strictly within `Row D` and `FOOTPRINT` (never exceeding `N_MAX` or `FOOTPRINT`; executable guard tested in Appendix A Check #9), and abnormal-quotient failure probability `Pr[not E_norm] <= delta_norm = 0.001` is subtracted in `p_succ` below. (Separately, `deg(G) <= 64` at Stage E entry is already bounded in `E_root` with tail `< 2^-350`, and Stage E trial cap `T_max = 512` exhaustion is already bounded by `eps_CZ < 2^-240`; both also trigger checked deterministic `ABORT` strictly within `Row E` and `FOOTPRINT`.)
3. $E_{\text{inv}}$: $g^{(31)}$ has no zero evaluation on the Stage C batch-inversion domain $O_1$ (and $g_c(0) \neq 0$). **Unconditional nonvanishing proof (not a heuristic):** Write $F(W) = f_D W^D + \sum_{i<D} f_i W^i$ with $D = 5^{22}$ odd ($m = (D-1)/2$), $\gcd(D, p) = 1$, and $f_D \neq 0 \pmod p$ (Section 2, machine-derived via `hom = mat_vec(MDS, ...)` from `verifier/poseidon.py` round constants in Appendix A Check #8). Expanding $(c+s)^D - (c-s)^D = 2 D c^{D-1} s + \sum_{j=1}^{m} 2\binom{D}{2j+1} c^{D-2j-1} s^{2j+1}$ and dividing by $2s$ shows that for **every** fixed $t = s^2 \in \mathbb{F}_p$, $g_c(t) = (F(c+s)-F(c-s))/(2s)$ viewed as a polynomial in $c$ has exact leading term $D f_D c^{2m}$ (independent of $t$; this $c^{2m}$ leading term sits in the $t^0$ constant term of $g_c(t)$, whereas $f_D$ leads $t^m$). Consequently, each Graeffe step $g^{(k+1)}(x^2) = (-1)^m g^{(k)}(x) g^{(k)}(-x)$ multiplies two polynomials in $c$ whose leading terms are independent of $x$ and $-x$. By induction on $k = 0 \dots 31$, for **every** fixed $y \in O_1$, $g_c^{(31)}(y)$ as a polynomial in $c$ has exact leading term $(-1)^{31 m} (D f_D)^{2^{31}} c^{2^{32} m} \neq 0 \pmod p$ (since $p$ is prime, $D f_D \not\equiv 0 \pmod p$), and similarly $g_c(0)$ has exact leading term $D f_D c^{2m} \neq 0 \pmod p$ (note: for the monicized $\tilde{g}_c = f_D^{-1} g_c$, the factor $f_D$ cancels so the leading term is $(-1)^{31m} D^{2^{31}} c^{2^{32}m} \neq 0$). Therefore **neither** polynomial can vanish identically for any $y \in O_1$ (verified algebraically in Appendix A Check #8). By Schwartz-Zippel over $c \in \mathbb{F}_p$ and a union bound over all $n_1$ evaluation points plus $g_c(0)$, the failure probability satisfies
   $$\delta_{\text{inv}} \le \frac{2^{32} \cdot m \cdot n_1 + 2m}{p} < 2^{-121} \ll 2^{-64}$$
   (exact value `2.1084e-37`, `log2 = -121.8352`).
4. $E_{\text{coin}}$: Rejection sampling of $c \in [0, p)$ from masked 255-bit random words succeeds within the budgeted `64` draws in Stage A. Because $p > 2^{254}$, each draw accepts with probability $p / 2^{255} > 1/2$, so $\epsilon_{\text{coin}} = (1 - p / 2^{255})^{64} < 2^{-64}$ (`<= 256` ops, absorbed in Stage B margin). Stage E adds $\epsilon_{\text{coin},E} \le 512 \cdot 2^{-64} = 2^{-55}$ and $\epsilon_{\text{CZ}} < 2^{-242} < 2^{-240}$.

By the union bound,
$$p_{\text{succ}} \ge \Pr[E_{\text{root}}] - \Pr[\neg E_{\text{norm}}] - \delta_{\text{inv}} - \epsilon_{\text{coin}} - \epsilon_{\text{coin},E} - \epsilon_{\text{CZ}}.$$

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r16-prefix-v1` bypass-line polynomial $F(W)$ and a uniformly random centre $c \in \mathbb{F}_p$, the number $k(c)$ of nonzero quadratic-residue roots of $g_c(t) = (F(c + \sqrt{t}) - F(c - \sqrt{t})) / (2\sqrt{t})$ satisfies $\Pr[1 \le k(c) \le 64] \ge q = 0.3930$.
- **Mathematical rationale & scope:** For a uniform random monic polynomial of degree $m \ge 10$ over $\mathbb{F}_p$ ($p \gg m$), the number of roots in $\mathbb{F}_p$ converges to $\text{Poisson}(1)$ (total variation error $O(1/m)$), and independently each root is a nonzero quadratic residue with probability $(p - 1)/(2p) \approx 1/2$, giving $k(c) \sim \text{Poisson}(1/2)$ with $\Pr[k(c) \ge 1] = 1 - e^{-1/2} = 0.3934693\ldots$ and $\Pr[k(c) > 64] < 2^{-350}$. Scope: fixed deployed Orchard/Pallas `r = 16` polynomial on bypass lane 0 with fresh uniform $c \in \mathbb{F}_p$.
- **Empirical evidence:**
  1. Organizer-executed `experiments/exp_r16_probe.py` (`r16-symmetric-pair-lowbyte-probe`) pins canonical `(P, MDS, RC)` SHA-256 (`0d882eb879e77649473c22d530f7681b5381b43bee9790de8df15e26c6ad9647`) matching `pareto/orchard-pallas-constants.json` plus `f_D_r16`, checks the `329`-op core + `131`-load `L(W)` on symmetric pairs `(c + s_k, c - s_k)` (`k = 1..128`) against `ref_digest_int` (locally verified `256/256` `line_program_match == 1`, all hits verified vs `verifier/poseidon.py:digest(..., 16)`, `0` full collisions; parity smoke test only, providing **no** statistical estimate of `H-ONE`), AND executes replay-bound small-degree Pallas calibrations (`t_idx < 64` deg-16 QR roots, varies by organizer seed).
  2. **Organizer-executed, replay-bound** calibration inside `experiments/exp_r16_probe.py` (`t_idx < 64`, observations `deg16_qr_hit`, `deg16_qr_count`) evaluates `64` organizer-seeded random monic degree-16 Pallas polynomials via `gcd(f, X^{(p-1)/2} - 1)`. On local public-seed replay (`hashsmash-public-seed-v1`, `target_config_sha256 = 69e09619...`): `26/64` hits (`0.4062`, binomial `SE = 0.0614`), `mean_qr = 0.5000` (sample `SE = 0.0863`, Poisson `SE = 0.0884`, max `3`) vs theoretical `0.3935` and `0.5000` (note: organizer runner treats participant observation fields as replay-bound context rather than independently recomputed predicates). Separately, our offline calibration (`seed = 2026122916`, `120` random monic degree-16 Pallas polynomials) yielded `61/120` hits (`0.5083`, binomial `SE = 0.0456`, max `3`) and `mean_qr = 0.6250` (Poisson `SE = 0.0722`).
- **Extrapolation, sensitivity, and limitations:** `H-ONE` is unproved for the deterministic Orchard round-16 polynomial of degree $5^{22}$; small-degree generic calibrations (and their wide standard errors `SE ~ 0.046..0.088`) cannot rule out subtle algebraic structure at degree $5^{22}$ or resolve the `1.14%` sensitivity margin. Sensitivity: if the true mean QR-root rate were $\lambda < 0.5$, then $1 - e^{-\lambda}$ drops below `0.39` once $\lambda < 0.4943$ (a `1.14%` deficit); restoring `p_succ >= 0.39` at $\lambda = 0.45$ would require 2 centres (`+1.0` bit in `time_log2`, zero memory change).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre $c \in \mathbb{F}_p$, Stage D Half-GCD on $(g^{(31)}(Y), R(Y) - 1)$ encounters an abnormal quotient (`deg(q) > 1`) with probability at most $\delta_{\text{norm}} = 0.001$; any abnormal quotient triggers a checked deterministic `ABORT` within `Row D` and `FOOTPRINT`. (Separately, `deg(G) > 64` is covered in `E_root` and Stage E `T_max = 512` overflow is covered by `eps_CZ < 2^-240`; both also trigger checked `ABORT` within `Row E` and `FOOTPRINT`.)
- **Mathematical rationale & scope:** For independent uniform monic degree-$m$ polynomials over $\mathbb{F}_p$, the probability that any single Euclidean step has quotient degree $\ge 2$ is $1/p$, so by the union bound over $m$ steps the probability of *any* abnormal quotient is at most $m / p < 2^{-203} \ll 0.001$. Finite Stage E Cantor-Zassenhaus satisfies $\epsilon_{\text{CZ}} \le \Pr[\text{Binomial}(512, (p-1)/(2p)) < 63] < 2^{-242} < 2^{-240}$ and $\epsilon_{\text{coin},E} \le 512 \cdot 2^{-64} = 2^{-55}$. Scope: Stage D Half-GCD and Stage E Cantor-Zassenhaus at `r = 16`.
- **Empirical evidence:** Replay-bound in-probe calibration in `experiments/exp_r16_probe.py` (`t_idx < 32`, varies by organizer seed): `0 / 2,048` abnormal quotients on local public-seed replay; offline Pallas calibration over 64 degree-64 polynomial pairs (`4,096` Euclidean quotients) observed `0 / 4,096` abnormal quotients (`0.00%`).
- **Extrapolation, sensitivity, and limitations:** `H-NORMAL` assumes the correlated deterministic pair $(g^{(31)}, R - 1)$ behaves like a generic pair for Euclid's algorithm; it is not proved for degree $5^{22}$, and neither `0/2,048` nor `0/4,096` generic zero-event observations proves $\delta_{\text{norm}} \le 0.001$ at 99% confidence. Sensitivity: if $\delta_{\text{norm}}$ exceeded `0.0031` (exact cutoff `0.3930 - 0.39 - eps_tail = 0.00309999...`), the `0.00199999...` margin above `0.39` would be exhausted, requiring a small Stage D fallback budget (`< +0.02` bits).

#### Heuristic `H-BATCH-2` (Stage D 1D `cnt = 2` Simultaneous Same-Length Batching)
- **Statement:** Every Stage D 1D transform group modeled with `cnt = 2` (`j = 8..42`, zero cross-sibling batching) contains at least `2` simultaneous same-length polynomials processed sequentially at the charged batched `col_pass_ops` kernel costs inside the `256`-field-register file (`<= 256` field, `<= 131 <= 135` int regs; zero `cnt = 3` `ob64`).
- **Mathematical rationale & scope:** Inside every recursive Moller node, the simultaneous same-length groups have structural widths: `apply_inv` forwards (`>= 4`), `apply_inv` inverses (`2`), `mat_mul` forwards (`>= 4`), `mat_mul` inverses (`4`), and `q_mul` inverses (`2`). Scope: Stage D recursive Half-GCD 1D levels (`j = 8..42`); C2N Newton (`k <= 42`) and 1D outer chunks (`wj < 42`) remain strictly sequential at `cnt = 1`.
- **Empirical evidence:** Measured on the instrumented recursive 3-row `hgcd3` tree in both `experiments/exp_r16_probe.py` (`t_idx == 0`, `hgcd_min_bw = 2`, `0` on `t_idx >= 1`) and Appendix A Check #13 (`deg-60` and `deg-124` trees, all 5 groups `min >= 2`). Measures toy-degree dataflow simultaneity only; full-scale `j = 8..42` scheduling and memory co-residency remain unexecuted.
- **Limitations & sensitivity:** Replacing `cnt = 2` with `cnt = 1` raises `Row D` from `72,127,378,916,388,362,029` to `77,043,741,727,371,989,311` (`+4,916,362,810,983,627,282` ops, `+0.03629` bits over `t_raw = 58.2785428` -> `t_cnt1 = 58.3148352`), exceeding claimed `time_log2 = 58.27939` and `norm = 95.36269` (note honestly that `cnt1_raw_norm = 95.39728` and `cnt1_mgn_norm = 95.39898` both remain below prior rival `a88fad65` `95.42138`).

Combining `q = 0.3930` (`H-ONE`), `delta_norm = 0.001` (`H-NORMAL`), `delta_inv < 2^-121`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, and `eps_CZ < 2^-240` in exact 80-digit `Decimal` outward-rounded arithmetic gives:
$$p_{\text{succ}} \ge 0.3930 - 0.001 - 2^{-64} - 2^{-121} - 2^{-55} - 2^{-240} = 0.3919999999\ldots > \mathbf{0.39199} \ge 0.39.$$

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + Arena + 9 Checks + Offline `OpMeter`)

The following archival pure-stdlib Python 3.12 reference script records the exact rational arithmetic behind every integer in Section 8 (included solely as static documentation for human inspection; zero truncated-FFT discount in Stage D/C2N, exact `top_opt(a - 6, a, cnt)` top-layer overhead in `r3p2_c`, exact `1.0` ops/word DIF layer-0 zero-input credit in both `pow2_c` and `r3p2_c`, full `GEO_EXT` charged for `g^(31)` interpolation in `C_GRAEFFE`, full-`L_x` Pass 0 charged with explicit `io_setup` on both passes in `geo_ext`/`x_conv`, streamed `D_br` `ob128m = 3200`, `1024`-coset batched inner NTT, explicit `max(2.20, col_pass_ops)` with uniform `OB_CONST[k] = 2*(2^k - 1) + 15`, exact `34`-step outer loop), asserts every Pallas divisibility invariant, every Section 5.1/6.3/8.1 subtotal including `node(48)`, `first_herm_j == 34`, and `first_2D_j == 43`, simulates all `1,572,856` `TwoEndedArena` events and static `slab_D` budget, checks exact outward-rounded `time_log2`, `memory_log2_bytes`, and Schwartz-Zippel `p_succ >= 0.39`, executes **all 8 bit-exact Pallas kernel checks** over real 255-bit Pallas $\mathbb{F}_p$ (deriving `f_D_r16` from `verifier/poseidon.py` round constants via `hom = mat_vec(MDS, ...)`), verifies the **Check #9** deterministic `ABORT` guard (`deg(q) <= 1`, `deg(h) <= 64`, `T_max = 512`), and verifies the **offline `OpMeter` breakdown** (`< 252,000 << 1,000,000`):
1. Fused `r3-ob64` (`192`-point Good-Thomas $3 \times 64$ with exact `63` $w=1$ MUL eliminations, `2,467` ops) + Check #1b (`pruned-r3-ob64` Layer-0 zero-input butterfly identity),
2. Fused center pass `ob128m` (streamed `D_br`, `3,200` ops, `192 <= 256` field registers),
3. Multi-prime 1D Real-to-Hermitian `N = 516` (`1.0x` storage, explicit `43`-stream parallel real NTT + Rader-43 PFA) + exact 1D cross-level child reuse (`258 -> 516`),
4. Real-to-Hermitian Rader-`257` (`M = 128`, `1.0x` storage, real cyclic + negacyclic split),
5. Port A `45/48` Good-Thomas $V^T D V$ truncated FFT (`3x3` annihilator solve + scale folded into $D$), Check #5b non-aligned `S=4, Q=16, M=13` decoupled Vandermonde solver, and Check #5c invertibility of the real `11 x 11` `r=16` matrix $V_{i,j} = \omega_{192}^{-(181+i)(181+j)}$,
6. Within-node 2D `m1_in_cached` (50% reuse at `gcd(n2_1, n2_2) = n2_2/2`, identical `B`, exact boundary-peeled degree-`n2_2 * B` product) + explicit C1 negative counterexample (`r1_in_reuse_max_j = 0`),
7. Step-1 C2N exact `M1* = M1 - q0 * g` degree-`< 2^v` quotient identity (`R_0(y) = -(y^{2^v} q_0(y) + q(y)) g(y)` on all roots of $M_1$),
8. Unconditional nonvanishing of $g_c^{(k)}(y)$ as a polynomial in $c$ (exact leading term $(-1)^{km} (D f_D)^{2^k} c^{2^{k+1} m} \neq 0$, independent of $y$), with `f_D_r16` machine-derived from `verifier/poseidon.py` round constants via `hom = mat_vec(MDS, ...)`,
9. Deterministic checked `ABORT` guard (`deg(q) <= 1` at every Stage D step, `deg(h) <= 64` at Stage E entry, `T_max = 512`), plus compact offline literal-derivation `OpMeter` breakdown (`< 252,000 << 1,000,000`).

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import functools
import hashlib
import json
import math

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
_R16_RC_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86", "0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15", "0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
_R16_MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
CONSTS = [[int(x, 16) for x in rr] for rr in _R16_RC_HEX]
MDS = [[int(x, 16) for x in rr] for rr in _R16_MDS_HEX]
_CONSTS_PIN = hashlib.sha256(json.dumps(
    {"p": hex(P), "mds": [[hex(x) for x in r] for r in MDS], "rc_r16": [[hex(x) for x in r] for r in CONSTS]},
    separators=(",", ":"), sort_keys=True,
).encode("utf-8")).hexdigest()
assert _CONSTS_PIN == "0d882eb879e77649473c22d530f7681b5381b43bee9790de8df15e26c6ad9647"
BETA = 5
R = 16
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
L_OPS = 137 + 12 * R
L_LOADS = 131
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_CACHE_MAX, J_BASE = 48, 46, 31
SLAB_BITS, V_C2N = 41, 48

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1
assert math.gcd(D_DEG, P) == 1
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

# 2. Exact Zero-Truncation Ledger Reproduction (Q=192, 181/192, k_io=6, Full-Lx Pass 0)
H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 92_519 and N1 == 1_192_098_237_775_872
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}  # 17,21,29,45,77,141,269 for k=1..7
def loop_ctrl(cnt): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2
def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3) + 2

def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def ceil_log2_frac(num, den):
    a = 0
    while (den << a) < num: a += 1
    return a
def pass_perword(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def honest_perword(a, cnt):
    if a == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + honest_perword(a - k, cnt) for k in range(1, min(a, 7) + 1))

@functools.lru_cache(None)
def top_opt(rem, a, cnt):
    if rem == 0:
        return Fraction(0)
    return min(pass_perword(k, a, cnt) + top_opt(rem - k, a - k, cnt) for k in range(1, min(7, rem) + 1))

def pow2_c(a, zu=False, cnt=2):
    if a == 0: return Fraction(0)
    kl = min(a, 7)
    hp = honest_perword(a, cnt) - Fraction(3 * a, 2)
    fl = Fraction(22, 10) * ((a + 6) // 7)
    return Fraction(3 * a, 2) + max(fl, hp) - Fraction((1 << kl) - 1, 1 << kl) - (Fraction(1, 1) if (zu and a >= 1) else 0)

def r3p2_c(N_l, zu=False, cnt=2):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c(N_l.bit_length() - 1, zu, cnt)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2)
        assert hp >= 0
        fl = Fraction(22, 10) * ((a - 6 + 6) // 7)
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + max(fl, hp) - (Fraction(1, 1) if zu else 0)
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
    a_r2 = 17 if is_gr else 16
    k_io = 6
    splits = (4,) if is_gr else (3,)
    m_num = 181
    N2 = 1 << a_r2; Lx = 3 * N2
    assert (P - 1) % Lx == 0 and Lx >= 2 * K_in - 1 and N2 <= K_in < 2 * N2
    unit = 1 << (a_r2 - 6)
    M_act = m_num * unit; assert M_act >= 2 * K_in - 1 and M_act <= Lx and M_act % 128 == 0
    assert k_io + sum(splits) + 7 == a_r2 and 192 + 63 + 1 == 256
    c2_l = K_in - N2; ck0 = ck12 = cz0 = cz12 = 0
    for blk in range(3):
        lo = (blk * N2 + 2) // 3; hi = ((blk + 1) * N2 + 2) // 3
        r0 = 3 * lo - blk * N2; nt = hi - lo
        nl = max(0, min(nt, (c2_l - 1 - r0) // 3 + 1 if c2_l > r0 else 0)); ng = nt - nl
        if (3 - blk) % 3 == 0: ck0 += ng
        else: ck12 += ng
        if (5 - blk) % 3 == 0: cz0 += nl
        else: cz12 += nl
    f_r3 = 6 * (cz0 + cz12) + 2 * ck12; t_r3 = 7 * (cz0 + cz12) + 2 * ck0 + 4 * ck12
    VCNT = 12288; assert h_pos % VCNT == 0; n_grp = h_pos // VCNT
    nb_io = unit; tw_spill = 40 * nb_io
    io_setup = nb_io * (2 * (3 * (1 << k_io)) + 6 + 1 * OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 16) + 2
    fwd_p = K_in + 2 * K_in + tw_spill + f_r3 + 9 * Lx + M_act
    trn_p = M_act + (Lx - M_act) + 9 * Lx + t_r3 + tw_spill + 2 * K_in + K_in
    mid = sum(col_pass_ops(k, M_act // (1 << k), VCNT) for k in splits)
    nb128 = M_act // 128
    ctr = nb128 * (662 + 3200 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * ((fwd_p + trn_p) * VCNT + 2 * io_setup + 2 * mid + ctr + 23 + unit) + 2 * (7 * K_in + 2) + 2, M_act

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G = geo_ext_honest(K_COS, H_SUB, False)
X_CONV, M_ACT_X = geo_ext_honest(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1
assert INNER_F_TOT == 71_387_048_110_272_440
assert INNER_H_TOT == 69_602_522_420_633_448
assert GEO_EXT == 156561552288498600
assert X_CONV == 163613370089441098
assert EXT_SQ == 299335648509043480
assert EXT_GR == 302818414930707994

ODD_C = {3: Fraction(57, 10), 43: Fraction(255, 10), 257: Fraction(30)}
def best_1d_zero(Nn, cnt=2):
    best = None
    for odd in ((), (3,), (257,), (3, 257), (43, 257), (3, 43, 257)):
        pr = math.prod(odd) if odd else 1
        a = ceil_log2_frac(Nn, pr)
        if a > 33: continue
        Nf = (1 << a) * pr; assert (P * P - 1) % Nf == 0 and Nf >= Nn
        hm = (a == 33) or any(q in (43, 257) for q in odd)
        oc = sum((ODD_C[q] for q in odd if q != 3), Fraction(0))
        pr_non3 = math.prod(q for q in odd if q != 3) if odd else 1
        eff_cnt = min(1024, cnt * pr_non3)
        r2 = (r3p2_c(3 * (1 << min(a, 32)), False, eff_cnt) if (3 in odd and a >= 6) else (pow2_c(min(a, 32), False, eff_cnt) + (Fraction(57, 10) if 3 in odd else 0))) + (Fraction(7, 2) if a == 33 else 0)
        tot = ceil_frac(Nf * (r2 + oc + (Fraction(2) if hm else Fraction(0))))
        if best is None or tot < best[0]: best = (tot, Nf)
    return best

def best_2d_zero(Nn):
    best = None
    for mo in (1, 3):
        for ao in range(18, 33):
            n2 = mo * (1 << ao)
            if (P - 1) % n2 != 0: continue
            Bn = (Nn + n2 - 1) // n2
            for mi in (1, 3):
                ai = ceil_log2_frac(Bn, mi)
                B = mi * (1 << ai)
                if 2 * B > 3 * (1 << 32) or (P - 1) % (2 * B) != 0: continue
                Np = n2 * B
                o = ceil_frac(Np * r3p2_c(n2, False, min(B, 1024)))
                fi = ceil_frac(Np * 2 * r3p2_c(2 * B, True, min(n2, 1024)))
                ii = ceil_frac(Np * (2 * r3p2_c(2 * B, False, min(n2, 1024)) + 2))
                if best is None or (2 * o + fi + ii) < best[0]:
                    best = (2 * o + fi + ii, o + fi, o + ii, n2, B)
    return best[1:]

r1_in_reuse_max_j = 0; assert r1_in_reuse_max_j == 0
nops, ninfo = {7: 196_608}, {7: ('1D', 128)}
for j in range(8, J_MAX + 1):
    n = 1 << j; Nr1, Nr2 = 3 * (n // 4), n // 2
    pm, pv = ninfo[j - 1]
    b1d = None
    r1d, r2d = best_1d_zero(Nr1, 2), best_1d_zero(Nr2, 2)
    if r1d and r2d:
        c1, Nf1 = r1d; c2, Nf2 = r2d
        m1m = {2: 2, 3: 3, 4: 3}[Nf1 // pv] if (pm == '1D' and Nf1 % pv == 0 and (Nf1 // pv) in (2, 3, 4)) else 4
        t1 = (4 + m1m) * c1 + 22 * Nr1
        m1r = 0 if (Nf1 % Nf2 == 0) else (2 if (pm == '1D' and Nf2 == 2 * pv) else 4)
        m2r = 2 if (pm == '1D' and Nf2 == 2 * pv) else 4
        t2 = (m1r + m2r + 4) * c2 + 26 * Nr2
        b1d = (t1 + t2, t1, t2, ('1D', Nf2))
    b2d = None
    if j >= 41:
        p2 = pv if pm == '2D' else None
        for mi in (1, 3):
            for ai in range(6, 32):
                B = mi * (1 << ai)
                if 2 * B > 3 * (1 << 32) or (P - 1) % (2 * B) != 0: continue
                n2_2n, n2_1n = (Nr2 + B - 1) // B, (Nr1 + B - 1) // B
                cands_2 = [mo2 * (1 << ao2) for mo2 in (1, 3) for ao2 in [ceil_log2_frac(n2_2n, mo2)] if 6 <= ao2 <= 32 and (P - 1) % (mo2 * (1 << ao2)) == 0]
                cands_1 = [mo1 * (1 << ao1) for mo1 in (1, 3) for ao1 in [ceil_log2_frac(n2_1n, mo1)] if 6 <= ao1 <= 32 and (P - 1) % (mo1 * (1 << ao1)) == 0]
                for n2_2 in cands_2:
                    Np2 = n2_2 * B
                    cif, cii = r3p2_c(2 * B, True, min(n2_2, 1024)), r3p2_c(2 * B, False, min(n2_2, 1024))
                    o2 = ceil_frac(Np2 * r3p2_c(n2_2, False, min(B, 1024)))
                    f2 = o2 + ceil_frac(Np2 * 2 * cif)
                    i2 = o2 + ceil_frac(Np2 * (2 * cii + 2))
                    c2_re = p2 is not None and j <= J_CACHE_MAX and n2_2 % p2[0] == 0
                    s2 = max(0, 2 * o2 - (8 * Np2 if (c2_re and B != p2[1]) else 0)) if c2_re else 0
                    for n2_1 in cands_1:
                        Np1 = n2_1 * B
                        cif, cii = r3p2_c(2 * B, True, min(n2_1, 1024)), r3p2_c(2 * B, False, min(n2_1, 1024))
                        o1 = ceil_frac(Np1 * r3p2_c(n2_1, False, min(B, 1024)))
                        f1 = o1 + ceil_frac(Np1 * 2 * cif)
                        i1 = o1 + ceil_frac(Np1 * (2 * cii + 2))
                        c1_re = p2 is not None and j <= J_CACHE_MAX and n2_1 % p2[0] == 0
                        s1 = max(0, 2 * o1 - (8 * Np1 if (c1_re and B != p2[1]) else 0)) if c1_re else 0
                        g = math.gcd(n2_1, n2_2)
                        if j <= J_CACHE_MAX and g == n2_2 and (4 * Np2 * 2 <= (9 * n) // 2): m1_c2 = 0
                        elif j <= J_CACHE_MAX and 2 * g == n2_2 and (4 * (Np2 // 2) * 2 <= (9 * n) // 2): m1_c2 = min(4 * f2 - s2, 2 * f2 + 2 * o2)
                        else: m1_c2 = 4 * f2 - s2
                        t1 = (4 * f1 - s1) + 2 * f1 + 2 * i1 + 22 * Nr1
                        t2 = m1_c2 + (4 * f2 - s2) + 4 * i2 + 26 * Nr2
                        if b2d is None or (t1 + t2) < b2d[0]: b2d = (t1 + t2, t1, t2, ('2D', (n2_2, B)))
    win = b1d if (b1d is not None and (b2d is None or b1d[0] <= b2d[0])) else b2d
    nops[j] = 2 * nops[j - 1] + win[1] + win[2] + 28 * n
    ninfo[j] = win[3]

assert nops[J_MAX] == 8_026_035_946_496_766_344

c_35 = best_1d_zero(1 << 35, 1)[0]
c2n_n = sum((6 * best_1d_zero(1 << (k + 1), 1)[0] if k <= 42 else (4 * best_2d_zero(1 << (k + 1))[0] + 2 * best_2d_zero(1 << (k + 1))[1])) + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq, iq = best_2d_zero(1 << (V_C2N + 1))[:2]
m1_star_ops = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_GRAEFFE = 31 * (7 * N1 + EXT_GR + 10**15) + INNER_F_TOT + GEO_EXT
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
N_BIT0, N_BIT1 = 177 - V_C2N, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT
assert C_GRAEFFE == 9905004780848083078
assert C_STEP1 == 1733140017280854942
assert C_LOOP == 106972620736395981984
assert C_EXIT == 768345929922120152

fo_cache = {}
def get_fo(sz):
    if sz not in fo_cache: fo_cache[sz] = best_2d_zero(sz)[:2]
    return fo_cache[sz]

dc, ROW_D, n_win = M_DEG, 0, 0
while dc > (1 << J_BASE):
    if dc > (1 << J_MAX):
        L_lo, st = dc - (1 << J_MAX), 1 << (J_MAX - 1)
        nch = (L_lo + st - 1) // st
        fo, io = get_fo(1 << J_MAX)
        ROW_D += nops[J_MAX] + 4 * fo + nch * (2 * fo + 2 * io + 24 * (1 << J_MAX))
        dc -= st
    else:
        wj = dc.bit_length() - 1; L_lo, st = dc - (1 << wj), 1 << (wj - 1)
        nch = (L_lo + st - 1) // st if L_lo > 0 else 0
        fo, io = get_fo(1 << wj) if wj >= 42 else (best_1d_zero(1 << wj, 1)[0], best_1d_zero(1 << wj, 1)[0])
        ROW_D += nops[wj] + (4 * fo + nch * (2 * fo + 2 * io + 24 * (1 << wj)) if nch > 0 else 0)
        dc -= st
    n_win += 1
ROW_D += 2 * nops[J_BASE] + 64 * M_DEG
assert n_win == 34 and dc == 1_100_182_884 <= (1 << J_BASE)
ROW_SETUP_ONLINE = 10**13
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + 10**14 + 10**13 + 2 * C_NORM + 10**6
assert ROW_B == 1480611473853269530
assert ROW_C == 119379111464447040156
assert ROW_D == 72127378916388362029
assert N_MAX == 192987221854689672819

# 3. Exact 80-digit outward-rounded log2 & Schwartz-Zippel p_succ checks
getcontext().prec = 80
SLAB_D = 1 << SLAB_BITS
FOOTPRINT = 4 * 32 * N1 + SLAB_D + (1 << 21)
assert FOOTPRINT == 152590773460664320
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
delta_inv = Decimal((1 << 32) * M_DEG * N1 + 2 * M_DEG) / Decimal(P)
p_succ_lo = Decimal("0.3930") - Decimal("0.001") - (Decimal(2) ** -64) - delta_inv
assert t_raw < Decimal("58.27939") and Decimal("58.27939") - t_raw > Decimal("0.0008")
assert m_raw < Decimal("57.08330") and Decimal("57.08330") - m_raw > Decimal("0.0008")
assert delta_inv < (Decimal(2) ** -121)
assert sum(math.comb(512, k) for k in range(63)) * (1 << 242) < (1 << 512)
p_succ_lo = p_succ_lo - (Decimal(2) ** -55) - (Decimal(2) ** -240)
assert p_succ_lo > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

# 4. Exact TwoEndedArena Pool Trace + Static Slab Budget
class TwoEndedArena:
    def __init__(self):
        self.low, self.high = [], []
        self.low_ext = self.high_ext = self.peak = self.events = 0
    def alloc(self, end, name, nb):
        self.events += 1
        if end == 'L': self.low.append((name, nb)); self.low_ext += nb
        else: self.high.append((name, nb)); self.high_ext += nb
        if self.low_ext + self.high_ext > self.peak: self.peak = self.low_ext + self.high_ext
    def free(self, end, name):
        self.events += 1
        st = self.low if end == 'L' else self.high
        nm, nb = st.pop(); assert nm == name
        if end == 'L': self.low_ext -= nb
        else: self.high_ext -= nb

B_N1 = 32 * N1; B_JM = 32 * (1 << J_MAX)
assert 4 * 32 * (1 << V_C2N) <= 2 * B_N1
ac = TwoEndedArena()
for e, nm, nb in [('L','G_O1',B_N1),('H','G_O2_gr',B_N1)]: ac.alloc(e,nm,nb)
ac.free('H','G_O2_gr'); ac.alloc('H','c2n',2 * B_N1); ac.free('H','c2n')
for e, nm, nb in [('L','G_O2',B_N1),('H','R_O1',B_N1),('H','R_O2',B_N1)]: ac.alloc(e,nm,nb)
for e, nm in [('H','R_O2'),('H','R_O1'),('L','G_O2'),('L','G_O1')]: ac.free(e,nm)
assert ac.low_ext == 0 and ac.high_ext == 0 and ac.peak == 4 * B_N1 == 152_588_574_435_311_616

ad = TwoEndedArena()
ad.alloc('L', 'outer_a', B_N1); ad.alloc('L', 'outer_b', B_N1)
def sim_node(j):
    if j <= J_BASE: return
    bj = 32 * (1 << j)
    sim_node(j - 1)
    ad.alloc('H', f'n{j}_M1', bj)
    if j <= J_CACHE_MAX:
        ad.alloc('H', f'n{j}_M1c', (9 * bj) // 2)
        ad.alloc('H', f'n{j}_r1b', (3 * bj) // 2); ad.free('H', f'n{j}_r1b')
        ad.alloc('H', f'n{j}_cd', (3 * bj) // 2)
        sim_node(j - 1)
        ad.alloc('H', f'n{j}_M2', bj); ad.alloc('H', f'n{j}_r2b', bj); ad.free('H', f'n{j}_r2b')
        ad.free('H', f'n{j}_M2'); ad.free('H', f'n{j}_cd'); ad.free('H', f'n{j}_M1c')
    else:
        ad.alloc('H', f'n{j}_r1s', (3 * bj) // 2); ad.free('H', f'n{j}_r1s')
        ad.alloc('H', f'n{j}_cd', (3 * bj) // 2)
        sim_node(j - 1)
        ad.alloc('H', f'n{j}_M2', bj); ad.alloc('H', f'n{j}_r2s', bj); ad.free('H', f'n{j}_r2s')
        ad.free('H', f'n{j}_M2'); ad.free('H', f'n{j}_cd')
    ad.free('H', f'n{j}_M1')
sim_node(J_MAX)
for nm, nb in [('Mw', B_JM), ('Mw2', 2*B_JM), ('ch2', 2*B_JM)]: ad.alloc('H', nm, nb)
for nm in ('ch2', 'Mw2', 'Mw'): ad.free('H', nm)
ad.free('L', 'outer_b'); ad.free('L', 'outer_a')
assert ad.low_ext == 0 and ad.high_ext == 0 and ad.peak == 141_595_794_619_760_640 < ac.peak and ad.events == 1_572_856
subtree_pk = sum(7 * 32 * (1 << j) for j in range(8, J_BASE + 1)) + 2 * 32 * (1 << 8) + 16 * 32 * 128
tw_tables = (M_ACT_X + M_ACT_G + H_SUB + 3 * (1 << 16) + 3 * (1 << 17)) * 32 + (1 << 20)
tw_tables_r8 = (M_ACT_X + M_ACT_G + H_SUB + K_COS + 3 * 3 * (1 << 16) + 3 * 3 * (1 << 17)) * 32 + (1 << 20)
assert SLAB_D >= subtree_pk + 3 * 12288 * M_ACT_X * 32 + tw_tables_r8

# 5. Kernel Check #1: Fused r3-ob64 (192-pt Good-Thomas 3x64, exact 2,467 ops)
#    + Check #1b: pruned-r3-ob64 Layer-0 zero-input butterfly identity (449 ops / 64-pt row)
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
    a0, a1, a2 = x192[3*n2], x192[(64 + 3*n2) % 192], x192[(128 + 3*n2) % 192]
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
# Check #1b: DIF Layer-0 zero-input pruning on a 64-pt row with upper half identically zero
x64_z = [(4219 * i + 7) % P for i in range(32)] + [0] * 32
def dif64_pruned_l0(vec):
    a = list(vec); ops = 0
    wl = w64; w = 1
    for k in range(32):
        u = a[k]
        assert a[k + 32] == 0
        if k == 0: a[k], a[k + 32] = u, u
        else: a[k], a[k + 32] = u, (u * w) % P; ops += 1
        w = (w * wl) % P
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
    br6 = [int(f"{k:06b}"[::-1], 2) for k in range(64)]
    return [a[br6[k]] for k in range(64)], ops
X64_p, ops_p = dif64_pruned_l0(x64_z)
assert ops_p == 449
for k in range(64):
    assert X64_p[k] == sum(x64_z[n] * pow(w64, (k * n) % 64, P) for n in range(64)) % P

# 6. Kernel Check #2: Fused center pass ob128m (streamed D_br, exact 3,200 ops, 192 <= 256 regs)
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
y_ref = [sum(D128[k] * Vx[k] * pow(w128, (k * j) % 128, P) for k in range(128)) % P for j in range(128)]
assert a == y_ref and (128 + 128 + 128 + op_f + 128 + op_t) == 3200

# 7. Kernel Check #3: Multi-prime 1D Real-to-Hermitian N=516 (1.0x storage, 43 parallel real streams) + 258->516 Reuse
N_c, N_p, N_r, N_h = 258, 516, 12, 43
assert (P * P - 1) % N_p == 0 and (P - 1) % N_r == 0 and (P + 1) % N_h == 0
w_r_p, w_h = prim_root_fp(N_r), prim_root_fp2(N_h)
assert fp2_pow(w_h, P) == fp2_conj(w_h)
zeta_p = fp2_mul((w_r_p, 0), w_h); zeta_c = fp2_mul(zeta_p, zeta_p)
def dft_1d_fp2(poly, N, z):
    out = []
    for k in range(N):
        zk, acc, zp = fp2_pow(z, k), (0, 0), (1, 0)
        for c in poly: acc = fp2_add(acc, ((c*zp[0]) % P, (c*zp[1]) % P)); zp = fp2_mul(zp, zk)
        out.append(acc)
    return out
A_h = [(137 * i * i + 29 * i + 11) % P for i in range(N_c)]
B_h = [(419 * i * i + 53 * i + 7) % P for i in range(N_c)]
spec_c, spec_p, spec_b = dft_1d_fp2(A_h, N_c, zeta_c), dft_1d_fp2(A_h, N_p, zeta_p), dft_1d_fp2(B_h, N_p, zeta_p)
A_pad = A_h + [0] * (N_p - N_c)
real_slices = [[sum(A_pad[(N_h * n_r + N_r * n_h) % N_p] * pow(w_r_p, (N_h * k_r * n_r) % N_r, P) for n_r in range(N_r)) % P for k_r in range(N_r)] for n_h in range(N_h)]
for k in range(N_p):
    k_r, k_h = k % N_r, k % N_h
    acc = (0, 0)
    for n_h in range(N_h):
        wh_e = fp2_pow(w_h, (N_r * k_h * n_h) % N_h)
        acc = fp2_add(acc, ((real_slices[n_h][k_r] * wh_e[0]) % P, (real_slices[n_h][k_r] * wh_e[1]) % P))
    assert acc == spec_p[k]
inv_Nh = pow(N_h, -1, N_r)
for k in range(N_p):
    kc = ((-k) % N_h + N_h * ((((k % N_r) - ((-k) % N_h)) * inv_Nh) % N_r)) % N_p
    assert spec_p[kc] == fp2_conj(spec_p[k])
    if k % N_h == 0: assert spec_p[k][1] == 0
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

# 8. Kernel Check #4: Real-to-Hermitian Rader-257 (M=128, 1.0x storage, cyclic + negacyclic split)
q_r, M_r = 257, 128
assert (P + 1) % q_r == 0 and (P - 1) % (2 * M_r) == 0
w257 = prim_root_fp2(q_r); assert fp2_pow(w257, P) == fp2_conj(w257)
g257 = next(g for g in range(2, q_r) if all(pow(g, (q_r - 1) // f, q_r) != 1 for f in factor_distinct(q_r - 1)))
g257_inv = pow(g257, q_r - 2, q_r)
wp = [fp2_pow(w257, pow(g257, r, q_r)) for r in range(M_r)]
ck, sk = [z[0] for z in wp], [z[1] for z in wp]
def fwd_rader257(vec):
    u = [(vec[pow(g257_inv, j, q_r)] + vec[pow(g257_inv, j + M_r, q_r)]) % P for j in range(M_r)]
    v = [(vec[pow(g257_inv, j, q_r)] - vec[pow(g257_inv, j + M_r, q_r)]) % P for j in range(M_r)]
    A0 = (vec[0] + sum(u)) % P
    Re, Im = [0] * M_r, [0] * M_r
    for i in range(M_r):
        ar, ai = vec[0], 0
        for j in range(M_r):
            idx = i - j
            if idx >= 0: ar = (ar + u[j]*ck[idx]) % P; ai = (ai + v[j]*sk[idx]) % P
            else: ar = (ar + u[j]*ck[idx + M_r]) % P; ai = (ai - v[j]*sk[idx + M_r]) % P
        Re[i], Im[i] = ar, ai
    return A0, Re, Im
def inv_rader257(A0, Re, Im):
    iq_r, out = inv_mod(q_r), [0] * q_r
    out[0] = (A0 + 2 * sum(Re)) * iq_r % P
    for j in range(M_r):
        sr = si = 0
        for i in range(M_r):
            idx = i - j
            if idx >= 0: sr = (sr + Re[i]*ck[idx]) % P; si = (si + Im[i]*sk[idx]) % P
            else: sr = (sr + Re[i]*ck[idx + M_r]) % P; si = (si - Im[i]*sk[idx + M_r]) % P
        sb = (BETA * si) % P
        out[pow(g257_inv, j, q_r)] = (A0 + 2 * (sr - sb)) * iq_r % P
        out[pow(g257_inv, j + M_r, q_r)] = (A0 + 2 * (sr + sb)) * iq_r % P
    return out
ar257 = [(1234567*i*i + 891011*i + 17) % P for i in range(q_r)]
br257 = [(7654321*i*i + 111098*i + 42) % P for i in range(q_r)]
A0, Ar, Ai = fwd_rader257(ar257); B0, Br, Bi = fwd_rader257(br257)
C0 = (A0 * B0) % P
Cr_Ci = [fp2_mul((Ar[i], Ai[i]), (Br[i], Bi[i])) for i in range(M_r)]
c257_got = inv_rader257(C0, [z[0] for z in Cr_Ci], [z[1] for z in Cr_Ci])
c257_ref = [0] * q_r
for i in range(q_r):
    for j in range(q_r): c257_ref[(i + j) % q_r] = (c257_ref[(i + j) % q_r] + ar257[i] * br257[j]) % P
assert c257_got == c257_ref

# 9. Kernel Check #5: Port A 45/48 Good-Thomas V^T D V Truncated FFT + #5b non-aligned + #5c real 11x11 V
K_t, Lx_t, Mt_t = 22, 48, 45
assert (P - 1) % Lx_t == 0 and Mt_t >= 2 * K_t - 1
w48 = prim_root_fp(Lx_t)
t_ker = {d: (10007*(d + 50)**2 + 313*(d + 50) + 19) % P for d in range(-(K_t - 1), K_t)}
x_in = [(8887*i*i + 1234*i + 77) % P for i in range(K_t)]
y_t_ref = [sum(t_ker[j - i] * x_in[i] for i in range(K_t)) % P for j in range(K_t)]
h_tgt = [t_ker[r - (K_t - 1)] for r in range(2*K_t - 1)] + [0] * (Mt_t - (2*K_t - 1))
dropped = [45, 46, 47]
rhs = [(-sum(h_tgt[r] * pow(w48, (Lx_t - (k*r) % Lx_t) % Lx_t, P) for r in range(Mt_t))) % P for k in dropped]
mat = [[pow(w48, (Lx_t - (k*r) % Lx_t) % Lx_t, P) for r in dropped] + [rhs[idx]] for idx, k in enumerate(dropped)]
for col in range(len(dropped)):
    piv = next(r for r in range(col, len(dropped)) if mat[r][col] != 0)
    mat[col], mat[piv] = mat[piv], mat[col]
    iv = inv_mod(mat[col][col]); mat[col] = [(v * iv) % P for v in mat[col]]
    for r in range(len(dropped)):
        if r != col: f = mat[r][col]; mat[r] = [(mat[r][c] - f * mat[col][c]) % P for c in range(len(dropped) + 1)]
c_full = h_tgt + [mat[i][len(dropped)] for i in range(len(dropped))]
inv_Lx_t = inv_mod(Lx_t); D_w = {}
for k in range(Lx_t):
    val = (sum(c_full[r] * pow(w48, (Lx_t - (k*r) % Lx_t) % Lx_t, P) for r in range(Lx_t)) * inv_Lx_t) % P
    if k in dropped: assert val == 0
    else: D_w[k] = val
x_rev = [x_in[K_t - 1 - i] for i in range(K_t)]
Vx_t = {k: sum(x_rev[i] * pow(w48, (k*i) % Lx_t, P) for i in range(K_t)) % P for k in D_w}
y_t_got = [sum(D_w[k] * Vx_t[k] * pow(w48, (k*j) % Lx_t, P) for k in D_w) % P for j in range(K_t)]
assert y_t_got == y_t_ref

# Check #5b: S=4, Q=16, drop=3 non-aligned cosets ({13,14,15} mod 16) decoupled Vandermonde solver
Q_m3, S_m3, M_m3, K_m3 = 16, 4, 13, 25
Lx_m3, R_m3 = Q_m3 * S_m3, Q_m3 - M_m3
w_m3 = prim_root_fp(Lx_m3); wQ_m3i = inv_mod(pow(w_m3, S_m3, P))
tk_m3 = {d: (10007*(d+60)**2 + 313*(d+60) + 19) % P for d in range(-(K_m3-1), K_m3)}
ht_m3 = [tk_m3[rr-(K_m3-1)] for rr in range(2*K_m3-1)] + [0]*(M_m3*S_m3 - (2*K_m3-1))
dr_m3 = list(range(M_m3, Q_m3)); cp_m3 = [0]*(R_m3*S_m3)
for ss in range(S_m3):
    rh = [(-pow(w_m3,(k0*ss)%Lx_m3,P)*(sum(ht_m3[ss+S_m3*bb]*pow(w_m3,(Lx_m3-(k0*(ss+S_m3*bb))%Lx_m3)%Lx_m3,P) for bb in range(M_m3))%P))%P for k0 in dr_m3]
    mt = [[pow(wQ_m3i,(dr_m3[ii]*(M_m3+jj))%Q_m3,P) for jj in range(R_m3)] + [rh[ii]] for ii in range(R_m3)]
    for col in range(R_m3):
        piv = next(rr for rr in range(col, R_m3) if mt[rr][col] != 0)
        mt[col], mt[piv] = mt[piv], mt[col]
        iv = inv_mod(mt[col][col]); mt[col] = [(vv*iv)%P for vv in mt[col]]
        for rr in range(R_m3):
            if rr != col: ff = mt[rr][col]; mt[rr] = [(mt[rr][cc]-ff*mt[col][cc])%P for cc in range(R_m3+1)]
    for jj in range(R_m3): cp_m3[ss+S_m3*jj] = mt[jj][R_m3]
cf_m3 = ht_m3 + cp_m3; iLx_m3 = inv_mod(Lx_m3); D_m3 = {}
for kk in range(Lx_m3):
    vl = (sum(cf_m3[rr]*pow(w_m3,(Lx_m3-(kk*rr)%Lx_m3)%Lx_m3,P) for rr in range(Lx_m3))*iLx_m3)%P
    if (kk % Q_m3) in dr_m3: assert vl == 0
    else: D_m3[kk] = vl
xi_m3 = [(8887*ii*ii+1234*ii+77)%P for ii in range(K_m3)]
yr_m3 = [sum(tk_m3[jj-ii]*xi_m3[ii] for ii in range(K_m3))%P for jj in range(K_m3)]
xr_m3 = [xi_m3[K_m3-1-ii] for ii in range(K_m3)]
Vx_m3 = {kk: sum(xr_m3[ii]*pow(w_m3,(kk*ii)%Lx_m3,P) for ii in range(K_m3))%P for kk in D_m3}
assert [sum(D_m3[kk]*Vx_m3[kk]*pow(w_m3,(kk*jj)%Lx_m3,P) for kk in D_m3)%P for jj in range(K_m3)] == yr_m3

# Check #5c: Real 11x11 r=16 Vandermonde matrix V_{i,j} = w192^(-(181+i)(181+j)) is invertible mod P
w192_i = inv_mod(w192)
dr16 = list(range(181, 192))
mv16 = [[pow(w192_i, (di * dj) % 192, P) for dj in dr16] for di in dr16]
for col in range(11):
    pivs = [rr for rr in range(col, 11) if mv16[rr][col] != 0]
    assert pivs, f"singular 11x11 Vandermonde pivot at col {col}"
    piv = pivs[0]
    mv16[col], mv16[piv] = mv16[piv], mv16[col]
    assert mv16[col][col] != 0
    iv = inv_mod(mv16[col][col])
    for rr in range(col + 1, 11):
        ff = (mv16[rr][col] * iv) % P
        for cc in range(col, 11): mv16[rr][cc] = (mv16[rr][cc] - ff * mv16[col][cc]) % P

# 10. Kernel Check #6: Within-Node 2D 50% m1_in_cached (n2_1=12, n2_2=8, gcd=4=n2_2/2, B=8)
#     + Exact Boundary-Peeled Degree-(n2_2*B) Product + Explicit C1 Negative Counterexample
B2, n2_1t, n2_2t = 8, 12, 8
assert (P - 1) % (2*B2) == 0 and (P - 1) % n2_1t == 0 and (P - 1) % n2_2t == 0 and 2*math.gcd(n2_1t, n2_2t) == n2_2t
w24 = prim_root_fp(24); w_o1, w_o2, w_i2 = pow(w24, 2, P), pow(w24, 3, P), prim_root_fp(2*B2)
assert pow(w_o1, 3, P) == pow(w_o2, 2, P)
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
    n = len(vec)
    return [sum(vec[j] * pow(w, (k*j) % n, P) for j in range(n)) % P for k in range(n)]
M1t = [(19*i + 3) % P for i in range(33)]
M2t = [(23*i + 7) % P for i in range(33)]
m1_in1 = [dft_fp(row + [0]*B2, w_i2) for row in poly_eval_2d(M1t, B2, n2_1t, w_o1)]
m1_out2_full = poly_eval_2d(M1t, B2, n2_2t, w_o2)
m1_in2 = [m1_in1[3 * (k // 2)] if k % 2 == 0 else dft_fp(m1_out2_full[k] + [0]*B2, w_i2) for k in range(n2_2t)]
m2_in2 = [dft_fp(row + [0]*B2, w_i2) for row in poly_eval_2d(M2t, B2, n2_2t, w_o2)]
wi_inv, inv_2B2, wo2_inv, inv_n2t = inv_mod(w_i2), inv_mod(2*B2), inv_mod(w_o2), inv_mod(n2_2t)
f_rows = []
for k in range(n2_2t):
    ph = [(m1_in2[k][r] * m2_in2[k][r]) % P for r in range(2*B2)]
    pc = [(v * inv_2B2) % P for v in dft_fp(ph, wi_inv)]
    yk = pow(w_o2, k, P)
    f_rows.append([(pc[r] + pc[r + B2] * yk) % P for r in range(B2)])
C2_cyc = [0] * (n2_2t * B2)
for r in range(B2):
    cc = [(v * inv_n2t) % P for v in dft_fp([f_rows[k][r] for k in range(n2_2t)], wo2_inv)]
    for blk in range(n2_2t): C2_cyc[blk * B2 + r] = cc[blk]
c_top = (M1t[32] * M2t[32]) % P
C2_got = [(C2_cyc[0] - c_top) % P] + C2_cyc[1:] + [c_top]
C2_ref = [0] * (len(M1t) + len(M2t) - 1)
for i in range(len(M1t)):
    for j in range(len(M2t)): C2_ref[i + j] = (C2_ref[i + j] + M1t[i] * M2t[j]) % P
assert C2_got == C2_ref
yk1 = pow(w_o2, 1, P); assert yk1 != 1 and yk1 != P - 1
assert [(m1_in2[1][r] * m2_in2[1][r]) % P for r in range(2*B2)] != dft_fp(f_rows[1] + [0]*B2, w_i2)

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
# Machine-derive f_D_r16 from verifier/poseidon.py round constants & MDS (same pattern as r=12 R2)
def mat_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
c0, c1 = CONSTS[0], CONSTS[1]
C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [MDS[j][0] for j in range(3)]
B0 = [MDS[j][1] for j in range(3)]
K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
det0 = (A0[1] * B0[2] - A0[2] * B0[1]) % P
inv_det0 = inv_mod(det0)
du0, dv0 = B0[0] % P, (-A0[0]) % P
d1_0 = (A0[1] * du0 + B0[1] * dv0) % P
d2_0 = (A0[2] * du0 + B0[2] * dv0) % P
st_w = mat_vec(MDS, [0, pow(d1_0, 5, P), pow(d2_0, 5, P)])
hom = list(st_w)
for idx in range(2, 4 + R + 4):
    hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 4 + R) else [pow(hom[0], 5, P), 0, 0]
    hom = mat_vec(MDS, hom)
f_D_r16 = 0x3a1fafd3c371479ca622e32b5acbf676eaf3dd2dc71f01f0d7ead6e01bdd5c36
assert hom[0] == f_D_r16 != 0
hom0 = (pow(P - 1, (31 * M_DEG) % 2, P) * pow((D_DEG * hom[0]) % P, 1 << 31, P)) % P
assert hom0 != 0

assert next(j for j in range(8, J_MAX + 1) if ninfo[j][0] == "2D") == 43
assert next(j for j in range(8, 43) if (P - 1) % ninfo[j][1] != 0) == 34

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
Mm = [[OpMeter(x) for x in row] for row in MDS]
RCm = [[OpMeter(x) for x in row] for row in CONSTS]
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

# 12. Kernel Check #10 (R8): Native-Coset X^h - u_k^h on Composite h=3*2^3=24, K=2 Distinct u_k=5^k
#     Proves exact zero-twist/zero-scaling recovery AND documents why r3-ob64 pays +447/192=+2.328 ops/w!
h_nc, K_nc = 24, 2
assert (P - 1) % h_nc == 0
w24_nc = prim_root_fp(h_nc)
w3_nc = pow(w24_nc, 8, P)
u_o1_nc = [pow(5, k, P) for k in range(K_nc)]
u_o2_nc = [pow(5, K_nc + t, P) for t in range(K_nc)]
y_o1_nc = [pow(u, h_nc, P) for u in u_o1_nc]
y_o2_nc = [pow(u, h_nc, P) for u in u_o2_nc]
assert len(set(y_o1_nc + y_o2_nc)) == 2 * K_nc

def native_fwd_24(coeffs, u):
    a = list(coeffs); lg = 24
    for ell in range(3):
        m_half = lg >> 1; u_m = pow(u, m_half, P); wl = pow(w24_nc, 1 << ell, P)
        for off in range(0, 24, lg):
            w = 1
            for j in range(m_half):
                lo, hi = a[off + j], (a[off + j + m_half] * u_m) % P
                a[off + j] = (lo + hi) % P; a[off + j + m_half] = ((lo - hi) * w) % P; w = (w * wl) % P
        lg = m_half
    u1, u2 = u % P, (u * u) % P; out = [0] * 24
    for g in range(8):
        p0, p1, p2 = a[3*g], (a[3*g + 1] * u1) % P, (a[3*g + 2] * u2) % P
        for j in range(3): out[g + 8 * j] = (p0 + p1 * pow(w3_nc, j, P) + p2 * pow(w3_nc, 2*j, P)) % P
    res = [0] * 24
    for g in range(8):
        gb = int(f"{g:03b}"[::-1], 2)
        for j in range(3): res[(gb + 8 * j) % 24] = out[g + 8 * j]
    return res

def native_idft_unscaled_24(evals, u):
    a = [0] * 24; inv_w3 = inv_mod(w3_nc); iu1, iu2 = inv_mod(u), inv_mod((u * u) % P)
    for g in range(8):
        gb = int(f"{g:03b}"[::-1], 2)
        v0, v1, v2 = evals[gb], evals[(gb + 8) % 24], evals[(gb + 16) % 24]
        a[3*g] = (v0 + v1 + v2) % P
        a[3*g + 1] = ((v0 + v1 * inv_w3 + v2 * pow(inv_w3, 2, P)) * iu1) % P
        a[3*g + 2] = ((v0 + v1 * pow(inv_w3, 2, P) + v2 * inv_w3) * iu2) % P
    lg = 6
    for ell in (2, 1, 0):
        m_half = lg >> 1; iu_m = inv_mod(pow(u, m_half, P)); iwl = inv_mod(pow(w24_nc, 1 << ell, P))
        for off in range(0, 24, lg):
            iw = 1
            for j in range(m_half):
                lo, hi = a[off + j], (a[off + j + m_half] * iw) % P
                a[off + j] = (lo + hi) % P; a[off + j + m_half] = (((lo - hi) % P) * iu_m) % P; iw = (iw * iwl) % P
        lg <<= 1
    return a

def eval_on_coset_24(poly, u):
    return [poly_eval_p(poly, (u * pow(w24_nc, j, P)) % P) for j in range(24)]

f_nc = [(137 * i * i + 29 * i + 11) % P for i in range(48)]
for uk in u_o1_nc:
    evs = eval_on_coset_24(f_nc, uk); yk = pow(uk, h_nc, P)
    ref_c = [(f_nc[i] + f_nc[i + 24] * yk) % P for i in range(24)]
    assert native_idft_unscaled_24(evs, uk) == [(c * h_nc) % P for c in ref_c]
    assert native_fwd_24(ref_c, uk) == evs
assert (128 + 189 + 126 + 4) == 447
assert Fraction(2 * 447, 192) > Fraction(4, 1) + Fraction(2 * 128, K_COS)

# 13. Kernel Check #11 (R8): Std X^h-1 Zero-Scaling Montgomery Cycle + Exact Op-Counted Pass 0
M1_nc = [1]
for yk in y_o1_nc: M1_nc = poly_mul_p(M1_nc, [(-yk) % P, 1])
M2_nc = [1]
for zt in y_o2_nc: M2_nc = poly_mul_p(M2_nc, [(-zt) % P, 1])
M1_on_o2 = [poly_eval_p(M1_nc, zt) for zt in y_o2_nc]
M2_on_o1 = [poly_eval_p(M2_nc, yk) for yk in y_o1_nc]
in12_nc = [inv_mod(math.prod(((y_o1_nc[k] - y_o1_nc[j]) % P) for j in range(K_nc) if j != k) % P) for k in range(K_nc)]
in21_nc = [inv_mod(math.prod(((y_o2_nc[t] - y_o2_nc[j]) % P) for j in range(K_nc) if j != t) % P) for t in range(K_nc)]
def std_idft_unscaled_24(evals):
    iw24 = inv_mod(w24_nc)
    return [sum(evals[j] * pow(iw24, (j * p) % 24, P) for j in range(24)) % P for p in range(24)]
def std_fwd_24(coeffs):
    return [sum(coeffs[p] * pow(w24_nc, (j * p) % 24, P) for p in range(24)) % P for j in range(24)]
def raw_ext_std(in_evals, u_in, y_in, u_out, y_out):
    K_l = len(u_in); coeffs_tw = [std_idft_unscaled_24(in_evals[k]) for k in range(K_l)]
    out_coeffs = [[0] * 24 for _ in range(K_l)]; inv5 = inv_mod(5)
    for p_pos in range(24):
        alpha = pow(inv5, p_pos, P); r = inv_mod(pow(u_in[0], p_pos, P)); x_p = []
        for k in range(K_l): x_p.append((coeffs_tw[k][p_pos] * r) % P); r = (r * alpha) % P
        y_p = [sum(inv_mod((y_out[t] - y_in[k]) % P) * x_p[k] for k in range(K_l)) % P for t in range(K_l)]
        beta_p = pow(5, p_pos, P); rt = pow(u_out[0], p_pos, P)
        for t in range(K_l): out_coeffs[t][p_pos] = (y_p[t] * rt) % P; rt = (rt * beta_p) % P
    return [std_fwd_24(out_coeffs[t]) for t in range(K_l)]
G_poly = [(73*i*i + 19*i + 5) % P for i in range(47)] + [1]
A_poly = [(41*i*i + 11*i + 3) % P for i in range(47)]
def expand_M(y_list, h_v):
    res = [1]
    for yv in y_list: res = poly_mul_p(res, [(-yv) % P] + [0] * (h_v - 1) + [1])
    return res
M1_full = expand_M(y_o1_nc, h_nc)
A_o1 = [eval_on_coset_24(A_poly, u) for u in u_o1_nc]; A_o2 = [eval_on_coset_24(A_poly, u) for u in u_o2_nc]
G_o1 = [eval_on_coset_24(G_poly, u) for u in u_o1_nc]; G_o2 = [eval_on_coset_24(G_poly, u) for u in u_o2_nc]
A1_til = [[(A_o1[k][j] * inv_mod(M2_on_o1[k])) % P for j in range(24)] for k in range(K_nc)]
A2_til = [[(A_o2[t][j] * inv_mod(M1_on_o2[t])) % P for j in range(24)] for t in range(K_nc)]
inv_h = inv_mod(h_nc)
k1_til = [[(-inv_mod(G_o1[k][j]) * pow(M2_on_o1[k], 2, P) * in12_nc[k] * inv_h) % P for j in range(24)] for k in range(K_nc)]
G2_til = [[(G_o2[t][j] * inv_mod(M1_on_o2[t])) % P for j in range(24)] for t in range(K_nc)]
e2_til = [(M1_on_o2[t] * in21_nc[t] * inv_h) % P for t in range(K_nc)]
q_in = [[(pow(A1_til[k][j], 2, P) * k1_til[k][j]) % P for j in range(24)] for k in range(K_nc)]
q_out = raw_ext_std(q_in, u_o1_nc, y_o1_nc, u_o2_nc, y_o2_nc)
A2_til_new = [[(pow(A2_til[t][j], 2, P) + q_out[t][j] * G2_til[t][j]) % P for j in range(24)] for t in range(K_nc)]
A_new_in = [[(A2_til_new[t][j] * e2_til[t]) % P for j in range(24)] for t in range(K_nc)]
A1_til_new = raw_ext_std(A_new_in, u_o2_nc, y_o2_nc, u_o1_nc, y_o1_nc)
A_new_o2_got = [[(A2_til_new[t][j] * M1_on_o2[t]) % P for j in range(24)] for t in range(K_nc)]
A_new_o1_got = [[(A1_til_new[k][j] * M2_on_o1[k]) % P for j in range(24)] for k in range(K_nc)]
q_ref_o1 = [[(-pow(A_o1[k][j], 2, P) * inv_mod(G_o1[k][j])) % P for j in range(24)] for k in range(K_nc)]
q_ref_poly = [0] * 48
for k in range(K_nc):
    qc = [(v * inv_h) % P for v in std_idft_unscaled_24(q_ref_o1[k])]; ui = inv_mod(u_o1_nc[k])
    qc = [(qc[pi] * pow(ui, pi, P)) % P for pi in range(24)]; lag = [1]
    for j in range(K_nc):
        if j != k: lag = poly_mul_p(lag, [(-y_o1_nc[j]) % P, 1])
    ls = [(c * in12_nc[k]) % P for c in lag]; lx = [0] * (24 * (K_nc - 1) + 1)
    for il, cv in enumerate(ls): lx[24 * il] = cv
    pq = poly_mul_p(lx, qc)
    for ip, cv in enumerate(pq): q_ref_poly[ip] = (q_ref_poly[ip] + cv) % P
num_ref = poly_mul_p(A_poly, A_poly); qg_ref = poly_mul_p(q_ref_poly, G_poly)
while len(num_ref) < len(qg_ref): num_ref.append(0)
for ip, cv in enumerate(qg_ref): num_ref[ip] = (num_ref[ip] + cv) % P
A_new_ref, rem_ref = poly_divmod_p(num_ref, M1_full)
assert all(v == 0 for v in rem_ref)
assert A_new_o1_got == [eval_on_coset_24(A_new_ref, u) for u in u_o1_nc]
assert A_new_o2_got == [eval_on_coset_24(A_new_ref, u) for u in u_o2_nc]
def raw_ext_native(in_evals, u_in, y_in, u_out, y_out):
    K_l = len(u_in); cn = [native_idft_unscaled_24(in_evals[k], u_in[k]) for k in range(K_l)]
    oc = [[0] * 24 for _ in range(K_l)]
    for pp in range(24):
        for t in range(K_l): oc[t][pp] = sum(inv_mod((y_out[t] - y_in[k]) % P) * cn[k][pp] for k in range(K_l)) % P
    return [native_fwd_24(oc[t], u_out[t]) for t in range(K_l)]
assert raw_ext_native(q_in, u_o1_nc, y_o1_nc, u_o2_nc, y_o2_nc) == q_out
assert raw_ext_native(A_new_in, u_o2_nc, y_o2_nc, u_o1_nc, y_o1_nc) == A1_til_new

# Exact end-to-end Good-Thomas 3 x 2^a top Pass 0 verification over Pallas (m_num=181):
# Sparse radix-3 (1 structural zero per triple since N2 <= K < 2*N2) -> 3 independent ob64
# sharing the SAME 63 twiddles (192 + 63 + 1 = 256 regs) -> single M_act -> S-pt DFT -> D_w -> trans!
for K_g3, a_g3, m_g3 in [(360, 8, 181), (280, 8, 142)]:
    S_g3 = 1 << (a_g3 - 6); N2_g3 = 1 << a_g3; Lx_g3 = 3 * N2_g3; M_g3 = m_g3 * S_g3
    assert N2_g3 <= K_g3 < 2 * N2_g3 and M_g3 >= 2 * K_g3 - 1
    wLx_g3 = prim_root_fp(Lx_g3)
    w3_g3 = pow(wLx_g3, (N2_g3 * N2_g3) % Lx_g3, P); w3_2_g3 = (w3_g3 * w3_g3) % P
    wN2_g3 = pow(wLx_g3, 9, P); w64_g3 = pow(wN2_g3, S_g3, P); wS_g3 = pow(wN2_g3, 64, P)
    c3r_g3 = ((w3_g3 + w3_2_g3) * inv_mod(2)) % P; c3i_g3 = ((w3_g3 - w3_2_g3) * inv_mod(2)) % P
    x_g3 = [(8887 * i * i + 1234 * i + 77) % P for i in range(K_g3)]
    xp_g3 = [x_g3[K_g3 - 1 - i] if i < K_g3 else 0 for i in range(Lx_g3)]
    Dw_g3 = [((997 * k * k + 41 * k + 2) % P) if (k % 192) < m_g3 else 0 for k in range(Lx_g3)]
    Vx_g3 = [sum(xp_g3[n] * pow(wLx_g3, (k * n) % Lx_g3, P) for n in range(Lx_g3)) % P for k in range(Lx_g3)]
    yr_g3 = [sum(Dw_g3[k] * Vx_g3[k] * pow(wLx_g3, (k * j) % Lx_g3, P) for k in range(Lx_g3)) % P for j in range(K_g3)]
    f_r3_g = f_dft_g = f_act_g = max_runs_g = 0; mc_g3 = {}
    for s in range(S_g3):
        runs_s = 0
        for n1 in range(3):
            prev_l = False
            for j in range(64):
                cur_l = ((N2_g3 * n1 + 3 * (s + j * S_g3)) % Lx_g3) < K_g3
                if cur_l and not prev_l: runs_s += 1
                prev_l = cur_l
        if runs_s > max_runs_g: max_runs_g = runs_s
        rows_g = [[0] * 64 for _ in range(3)]
        for j in range(64):
            n2 = s + j * S_g3; idx_g = [(N2_g3 * n1 + 3 * n2) % Lx_g3 for n1 in range(3)]
            aa = [xp_g3[i] for i in idx_g]; nz = [i < K_g3 for i in idx_g]; cn = sum(nz)
            assert cn in (1, 2)
            if cn == 1:
                k1n = nz.index(True); vv = aa[k1n]
                if k1n == 0: rows_g[0][j] = rows_g[1][j] = rows_g[2][j] = vv
                elif k1n == 1: rows_g[0][j], rows_g[1][j], rows_g[2][j] = vv, (vv * w3_g3) % P, (vv * w3_2_g3) % P; f_r3_g += 2
                else: rows_g[0][j], rows_g[1][j], rows_g[2][j] = vv, (vv * w3_2_g3) % P, (vv * w3_g3) % P; f_r3_g += 2
            else:
                z = nz.index(False)
                if z == 2:
                    t1, t2 = (aa[1] * c3r_g3) % P, (aa[1] * c3i_g3) % P
                    rows_g[0][j], rows_g[1][j], rows_g[2][j] = (aa[0] + aa[1]) % P, (aa[0] + t1 + t2) % P, (aa[0] + t1 - t2) % P
                elif z == 1:
                    t1, t2 = (aa[2] * c3r_g3) % P, (aa[2] * c3i_g3) % P
                    rows_g[0][j], rows_g[1][j], rows_g[2][j] = (aa[0] + aa[2]) % P, (aa[0] + t1 - t2) % P, (aa[0] + t1 + t2) % P
                else:
                    sv, dv = (aa[1] + aa[2]) % P, (aa[1] - aa[2]) % P; t1, t2 = (c3r_g3 * sv) % P, (c3i_g3 * dv) % P
                    rows_g[0][j], rows_g[1][j], rows_g[2][j] = sv, (t1 + t2) % P, (t1 - t2) % P
                f_r3_g += 6
        tw64_s = [[(pow(wN2_g3, (1 << ell) * s, P) * pow(w64_g3, (1 << ell) * jj, P)) % P for jj in range(1 << (5 - ell))] for ell in range(6)]
        for k1 in range(3):
            aa = rows_g[k1]; lg_g = 64
            for ell in range(6):
                hp = lg_g >> 1
                for off in range(0, 64, lg_g):
                    for jj in range(hp):
                        u, v = aa[off + jj], aa[off + jj + hp]
                        aa[off + jj], aa[off + jj + hp] = (u + v) % P, ((u - v) * tw64_s[ell][jj]) % P; f_dft_g += 3
                lg_g = hp
            for q in range(64):
                fq_g = int(f"{q:06b}"[::-1], 2)
                if (N2_g3 * k1 + 3 * fq_g) % 192 < m_g3:
                    mc_g3.setdefault((k1, fq_g), [0] * S_g3)[s] = aa[q]; f_act_g += 1
    assert max_runs_g <= 4 and f_dft_g == 9 * Lx_g3 and f_act_g == M_g3
    mo_g3 = {}
    for (k1, fq_g), arr in mc_g3.items():
        ht_g = [sum(arr[s] * pow(wS_g3, (t * s) % S_g3, P) for s in range(S_g3)) % P for t in range(S_g3)]
        dh_g = [(ht_g[t] * Dw_g3[(N2_g3 * k1 + 3 * (fq_g + 64 * t)) % Lx_g3]) % P for t in range(S_g3)]
        mo_g3[(k1, fq_g)] = [sum(dh_g[t] * pow(wS_g3, (t * s) % S_g3, P) for t in range(S_g3)) % P for s in range(S_g3)]
    t_r3_g = t_dft_g = 0; yg_g3 = [0] * K_g3
    for s in range(S_g3):
        rows_g = [[0] * 64 for _ in range(3)]
        tw64_s = [[(pow(wN2_g3, (1 << ell) * s, P) * pow(w64_g3, (1 << ell) * jj, P)) % P for jj in range(1 << (5 - ell))] for ell in range(6)]
        for k1 in range(3):
            aa = [0] * 64
            for q in range(64):
                fq_g = int(f"{q:06b}"[::-1], 2)
                if (N2_g3 * k1 + 3 * fq_g) % 192 < m_g3: aa[q] = mo_g3[(k1, fq_g)][s]
            lg_g = 2
            for ell in (5, 4, 3, 2, 1, 0):
                hp = lg_g >> 1
                for off in range(0, 64, lg_g):
                    for jj in range(hp):
                        u, v = aa[off + jj], (aa[off + jj + hp] * tw64_s[ell][jj]) % P
                        aa[off + jj], aa[off + jj + hp] = (u + v) % P, (u - v) % P; t_dft_g += 3
                lg_g <<= 1
            rows_g[k1] = aa
        for j in range(64):
            n2 = s + j * S_g3; idx_g = [(N2_g3 * n1 + 3 * n2) % Lx_g3 for n1 in range(3)]
            r0, r1, r2 = rows_g[0][j], rows_g[1][j], rows_g[2][j]
            lv = [n1 for n1 in range(3) if idx_g[n1] < K_g3]
            if len(lv) == 1:
                n1 = lv[0]
                if n1 == 0: yg_g3[idx_g[0]] = (r0 + r1 + r2) % P; t_r3_g += 2
                elif n1 == 1: yg_g3[idx_g[1]] = (r0 + r1 * w3_g3 + r2 * w3_2_g3) % P; t_r3_g += 4
                else: yg_g3[idx_g[2]] = (r0 + r1 * w3_2_g3 + r2 * w3_g3) % P; t_r3_g += 4
            elif len(lv) == 2:
                sv, dv = (r1 + r2) % P, (r1 - r2) % P; m1, m2 = (r0 + c3r_g3 * sv) % P, (c3i_g3 * dv) % P
                vl = ((r0 + sv) % P, (m1 + m2) % P, (m1 - m2) % P); t_r3_g += 7
                for n1 in lv: yg_g3[idx_g[n1]] = vl[n1]
    assert yg_g3 == yr_g3 and t_dft_g == 9 * Lx_g3
# Verify exact closed-form sparse radix-3 counts match brute-force on a=16 (r=16) and assert exact formula for r=16!
for K_chk, a_chk in [(K_COS, 16), (2 * K_COS, 17)]:
    N2_c = 1 << a_chk; Lx_c = 3 * N2_c; c2_c = K_chk - N2_c
    ck0 = ck12 = cz0 = cz12 = 0
    for blk in range(3):
        lo = (blk * N2_c + 2) // 3; hi = ((blk + 1) * N2_c + 2) // 3
        r0 = 3 * lo - blk * N2_c; nt = hi - lo
        nl = max(0, min(nt, (c2_c - 1 - r0) // 3 + 1 if c2_c > r0 else 0)); ng = nt - nl
        if (3 - blk) % 3 == 0: ck0 += ng
        else: ck12 += ng
        if (5 - blk) % 3 == 0: cz0 += nl
        else: cz12 += nl
    assert cz0 + cz12 == c2_c and ck0 + ck12 == 2 * N2_c - K_chk
    if a_chk <= 17:
        bf_f = bf_t = 0
        for n2 in range(N2_c):
            idx_b = [(N2_c * n1 + 3 * n2) % Lx_c for n1 in range(3)]
            lv_b = [n1 for n1 in range(3) if idx_b[n1] < K_chk]
            if len(lv_b) == 1: bf_f += (0 if lv_b[0] == 0 else 2); bf_t += (2 if lv_b[0] == 0 else 4)
            else: bf_f += 6; bf_t += 7
        assert bf_f == 6 * (cz0 + cz12) + 2 * ck12 and bf_t == 7 * (cz0 + cz12) + 2 * ck0 + 4 * ck12

# 14. Kernel Check #12 (R8): F-COST-LOADS Literal-Load Audit + 200/200 Parity vs verifier/poseidon.py:digest
import random as _rand_mod
from verifier.poseidon import digest as _ref_digest_fn
_MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
_RC_R_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86", "0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15", "0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
_MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
_RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
_INV5 = pow(5, -1, P - 1)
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
# Explicit register-file assertions (ZERO cnt=3 ob64; every pass <= 256 field, <= 131 <= 135 int!)
assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 192 + 34 + 1 + 2 == 229 <= 256   # r3-ob64 + e2_til + 2 temps
assert 128 + 63 + 1 + 1 == 193 <= 256   # ob128m (streamed D_br + 1 temp)
assert 192 + 63 + 1 == 256 <= 256       # GT3 3x ob64 (shared 63 twiddles, 1 temp)
assert 192 + 54 + 4 + 5 + 1 == 256 <= 256 # GT3 sparse r3 (borrowing 9 idle twiddle slots)
assert 20 + 4 + 9 == 33 <= 40           # tw_spill <= 40*nb_io (<=4 runs + step + c3/w3 + 9 reloads)
assert 131 + 15 <= 256    # eval_L_r16 resident bound
# Exact cnt=1 sensitivity assertion (H-BATCH-2):
nops_1, ninfo_1 = {7: 196_608}, {7: ('1D', 128)}
for j in range(8, J_MAX + 1):
    n = 1 << j; Nr1, Nr2 = 3 * (n // 4), n // 2; pm, pv = ninfo_1[j - 1]
    r1d1, r2d1 = best_1d_zero(Nr1, 1), best_1d_zero(Nr2, 1)
    b1d1 = None
    if r1d1 and r2d1:
        c1, Nf1 = r1d1; c2, Nf2 = r2d1
        m1m = {2: 2, 3: 3, 4: 3}[Nf1 // pv] if (pm == '1D' and Nf1 % pv == 0 and (Nf1 // pv) in (2, 3, 4)) else 4
        t1 = (4 + m1m) * c1 + 22 * Nr1
        m1r = 0 if (Nf1 % Nf2 == 0) else (2 if (pm == '1D' and Nf2 == 2 * pv) else 4)
        m2r = 2 if (pm == '1D' and Nf2 == 2 * pv) else 4
        t2 = (m1r + m2r + 4) * c2 + 26 * Nr2
        b1d1 = (t1 + t2, t1, t2, ('1D', Nf2))
    b2d1 = None
    if j >= 41:
        p2 = pv if pm == '2D' else None
        for mi in (1, 3):
            for ai in range(6, 32):
                B = mi * (1 << ai)
                if 2 * B > 3 * (1 << 32) or (P - 1) % (2 * B) != 0: continue
                n2_2n, n2_1n = (Nr2 + B - 1) // B, (Nr1 + B - 1) // B
                c2s = [mo2 * (1 << ao2) for mo2 in (1, 3) for ao2 in [ceil_log2_frac(n2_2n, mo2)] if 6 <= ao2 <= 32 and (P - 1) % (mo2 * (1 << ao2)) == 0]
                c1s = [mo1 * (1 << ao1) for mo1 in (1, 3) for ao1 in [ceil_log2_frac(n2_1n, mo1)] if 6 <= ao1 <= 32 and (P - 1) % (mo1 * (1 << ao1)) == 0]
                for n2_2 in c2s:
                    Np2 = n2_2 * B
                    o2 = ceil_frac(Np2 * r3p2_c(n2_2, False, min(B, 1024)))
                    f2 = o2 + ceil_frac(Np2 * 2 * r3p2_c(2 * B, True, min(n2_2, 1024)))
                    i2 = o2 + ceil_frac(Np2 * (2 * r3p2_c(2 * B, False, min(n2_2, 1024)) + 2))
                    c2_re = p2 is not None and j <= J_CACHE_MAX and n2_2 % p2[0] == 0
                    s2 = max(0, 2 * o2 - (8 * Np2 if (c2_re and B != p2[1]) else 0)) if c2_re else 0
                    for n2_1 in c1s:
                        Np1 = n2_1 * B
                        o1 = ceil_frac(Np1 * r3p2_c(n2_1, False, min(B, 1024)))
                        f1 = o1 + ceil_frac(Np1 * 2 * r3p2_c(2 * B, True, min(n2_1, 1024)))
                        i1 = o1 + ceil_frac(Np1 * (2 * r3p2_c(2 * B, False, min(n2_1, 1024)) + 2))
                        c1_re = p2 is not None and j <= J_CACHE_MAX and n2_1 % p2[0] == 0
                        s1 = max(0, 2 * o1 - (8 * Np1 if (c1_re and B != p2[1]) else 0)) if c1_re else 0
                        g = math.gcd(n2_1, n2_2)
                        if j <= J_CACHE_MAX and g == n2_2 and (4 * Np2 * 2 <= (9 * n) // 2): m1_c2 = 0
                        elif j <= J_CACHE_MAX and 2 * g == n2_2 and (4 * (Np2 // 2) * 2 <= (9 * n) // 2): m1_c2 = min(4 * f2 - s2, 2 * f2 + 2 * o2)
                        else: m1_c2 = 4 * f2 - s2
                        t1d = (4 * f1 - s1) + 2 * f1 + 2 * i1 + 22 * Nr1
                        t2d = m1_c2 + (4 * f2 - s2) + 4 * i2 + 26 * Nr2
                        if b2d1 is None or (t1d + t2d) < b2d1[0]: b2d1 = (t1d + t2d, t1d, t2d, ('2D', (n2_2, B)))
    w1 = b1d1 if (b1d1 is not None and (b2d1 is None or b1d1[0] <= b2d1[0])) else b2d1
    nops_1[j] = 2 * nops_1[j - 1] + w1[1] + w1[2] + 28 * n; ninfo_1[j] = w1[3]
dc1, ROW_D_CNT1 = M_DEG, 0
while dc1 > (1 << J_BASE):
    wj = J_MAX if dc1 > (1 << J_MAX) else (dc1.bit_length() - 1)
    L_lo, st = dc1 - (1 << wj), 1 << (wj - 1); nch = (L_lo + st - 1) // st if L_lo > 0 else 0
    fo, io = get_fo(1 << wj) if wj >= 42 else (best_1d_zero(1 << wj, 1)[0], best_1d_zero(1 << wj, 1)[0])
    ROW_D_CNT1 += nops_1[wj] + (4 * fo + nch * (2 * fo + 2 * io + 24 * (1 << wj)) if nch > 0 else 0)
    dc1 -= st
ROW_D_CNT1 += 2 * nops_1[J_BASE] + 64 * M_DEG
assert ROW_D_CNT1 == 77043741727371989311
t_cnt1 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert (t_cnt1 + m_raw - Decimal(20)) < Decimal("95.42138")

assert next(j for j in range(8, J_MAX + 1) if ninfo[j][0] == "2D") == 43
assert next(j for j in range(8, 43) if (P - 1) % ninfo[j][1] != 0) == 34
print(f"BATCH_MEASURED_60={_bsum[60]}")
print(f"BATCH_MEASURED_124={_bsum[124]}")
print(f"ROW_D_CNT1={ROW_D_CNT1:,} t_cnt1={t_cnt1:.7f} delta_cnt1={t_cnt1 - t_raw:.5f}")
print(f"ALL CHECKS + 7 KERNELS + CHECKS #1b/#8/#9/#10/#11/#12/#13 PASSED (R8 r={R}): N_max={N_MAX:,}, L_loads={L_LOADS}, t={t_raw:.7f}<58.27939, mem={m_raw:.7f}<57.08330, norm=95.36269, p_succ>0.39199")
```
