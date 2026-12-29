# Ordinary Collision Bound for Orchard Poseidon `r = 15` (`poseidon-orchard-r15-prefix-v1`)

**Target:** `poseidon-orchard-r15-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 15` partial rounds `4..18`).  
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(15) = 216 + 21 * 15 = 531`), projected by `hashsmash-orchard-tm-v1`.  
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 56.02054` (`N_max = 38,788,063,159,360,416,516` primitive operations; raw `log2(N_max / 531) = 56.0196785`, `+0.00086` bits margin)
- `memory_log2_bytes = 54.76158` (`footprint = 30,522,442,789,158,912` bytes; raw `log2(footprint) = 54.7607199`, `+0.00086` bits margin)
- `preprocessing_log2 = 20` (offline constant derivation `<= 1,000,000` ops strictly for tiny scalars, explicitly charged inside `N_max`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39209` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `56.02054 + max(0, 54.76158 - 20) = 90.78212` (raw `time_log2` and `memory_log2_bytes` are submitted separately in `claim.json`).

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 15)`:

1. **Field:** Prime field $\mathbb{F}_p$ with Pallas modulus
   $$p = \texttt{0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001} \approx 2^{254}.$$
2. **Domain & Output:** Canonical 64-byte input encoding two field elements $(nk, \rho) \in [0, p)^2$ in 32-byte little-endian format (noncanonical encodings $\ge p$ are rejected). Initial state is $[nk, \rho, 2^{65}]$. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..18` (S-box $x^5$ on lane 0 only), and full rounds `60..63`, with pinned round constants and dense $3 \times 3$ MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of the final coordinate 0. An ordinary collision requires two distinct canonical pairs $(nk_1, \rho_1) \neq (nk_2, \rho_2)$ with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted at Runtime):**
   - $\gcd(5, p - 1) = 1$, so $x \mapsto x^5$ is a bijection on $\mathbb{F}_p$ with inverse $x \mapsto x^{d_5}$ where $d_5 = 5^{-1} \bmod (p - 1)$.
   - Exact 2-adicity of $p - 1$: **$2^{32} \parallel (p - 1)$** (specifically $(p - 1) \bmod 2^{32} = 0$ and $(p - 1) \bmod 2^{33} = 2^{32} \neq 0$). No real $\mathbb{F}_p$ transform ever uses $2^{33}$.
   - Smooth real divisors of $p - 1$: $3 \cdot 2^{32} \mid (p - 1)$ (and $463 \mid (p - 1)$).
   - Smooth divisors of $p + 1$: $2 \cdot 43 \cdot 257 \mid (p + 1)$ (specifically $(p + 1) \bmod 43 = 0$ and $(p + 1) \bmod 257 = 0$).
   - Smooth divisors of $p^2 - 1$: **$2^{33} \cdot 3 \cdot 43 \cdot 257 \mid (p^2 - 1)$**, enabling exact $1.0\times$-storage Real-to-Hermitian 1D transforms over $\mathbb{F}_{p^2} = \mathbb{F}_p[u]/(u^2 - 5)$ (since $5^{(p-1)/2} \equiv -1 \pmod p$) up to length $2^{33} \cdot 3 \cdot 43 \cdot 257 \approx 2^{48.02}$.
   - Normalization denominator: $C(15) = 216 + 21 \cdot 15 = 531$ primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let $U = (nk + c_{0,0})^5$, $V = (\rho + c_{0,1})^5$, and $C_0 = (2^{65} + c_{0,2})^5 \in \mathbb{F}_p$. Because $x \mapsto x^5$ is bijective on $\mathbb{F}_p$, $(U, V) \leftrightarrow (nk, \rho)$ is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms
$$L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}, \qquad j \in \{0, 1, 2\}.$$
The $2 \times 2$ determinant $M_{1,0} M_{2,1} - M_{2,0} M_{1,1} \neq 0 \pmod p$ defines a unique base point $(U_0, V_0)$ with $L_1(U_0, V_0) = L_2(U_0, V_0) = 0$. Setting the direction $(d_u, d_v) = (M_{0,1}, -M_{0,0})$ yields $L_0(U_0 + d_u \tau, V_0 + d_v \tau) = \kappa_0$ (constant in $\tau$), while $L_1 = \delta_1 \tau$ and $L_2 = \delta_2 \tau$ with $\delta_1, \delta_2 \neq 0 \pmod p$.

Applying the round-1 S-boxes yields $(\kappa_0^5, \delta_1^5 \tau^5, \delta_2^5 \tau^5)$. Substituting $W = \tau^5$ (bijective in $\tau$), the state after round-1 MDS is strictly affine in $W$:
$$S^{(1)}(W) = \mathbf{a} + W \cdot \mathbf{b} \in \mathbb{F}_p^3.$$
The map $\mu: \mathbb{F}_p \to [0, p)^2$ defined by $\tau = W^{d_5}$, $U = U_0 + d_u \tau$, $V = V_0 + d_v \tau$, $nk = U^{d_5} - c_{0,0}$, $\rho = V^{d_5} - c_{0,1}$ is injective: distinct $W_1 \neq W_2$ produce distinct canonical 64-byte messages $\mu(W_1) \neq \mu(W_2)$.

The remaining permutation consists of 2 full rounds (`2, 3`), $r = 15$ partial rounds (`4..18`), and 4 full rounds (`60..63`), totaling $2 + 15 + 4 = 21$ S-box layers. Thus the digest along the line is a univariate polynomial $F(W) \in \mathbb{F}_p[W]$ of degree at most $D = 5^{21} = 476,837,158,203,125$. Direct highest-power propagation on the deployed Orchard/Pallas constants confirms the leading coefficient is nonzero:
$$f_D = \texttt{0x2a738673c8ae686e8f92b92654e363a65d6c4f1e9224c0e008dbdd7bca49e332} \neq 0 \pmod p.$$

### 2.2 Odd-Part Differencing

For a uniformly random centre $c \in \mathbb{F}_p$ drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of $F(c + s)$:
$$F(c + s) - F(c - s) = 2 s \cdot g_c(s^2), \qquad \deg(g_c) = m = \frac{D - 1}{2} = 238,418,579,101,562.$$
The leading coefficient of $g_c(t)$ is $f_D \neq 0$ (independent of $c$), so $\deg(g_c) = m$ identically for every $c \in \mathbb{F}_p$. Let $\tilde{g}_c(t) = f_D^{-1} g_c(t)$ be monic. Any root $S \in \mathbb{F}_p^*$ of $\tilde{g}_c(S) = 0$ that is a quadratic residue ($S = s^2$, $s \neq 0$) gives $W_1 = c + s \neq c - s = W_2$ with $F(W_1) = F(W_2)$, hence an exact ordinary collision $(\mu(W_1), \mu(W_2))$ on `poseidon-orchard-r15-prefix-v1`.

Because $S \in \mathbb{F}_p^*$ is a nonzero quadratic residue if and only if $S^{(p-1)/2} = 1$, the usable roots of $\tilde{g}_c$ are precisely the roots of
$$\gcd\big(\tilde{g}_c(t),\; t^{(p-1)/2} - 1\big).$$
Since $p - 1 = 2^{32} Q_{\text{odd}}$ with $Q_{\text{odd}} = (p - 1)/2^{32}$ odd (223 bits, popcount 46, 128 consecutive zero bits immediately following bit 222, asserted in Appendix A), $(p - 1)/2 = 2^{31} Q_{\text{odd}}$. Applying 31 Graeffe squaring steps produces the degree-$m$ monic polynomial $g^{(31)}(Y)$ whose roots are the $2^{31}$-th powers of the roots of $\tilde{g}_c$:
$$g^{(k+1)}(t^2) = (-1)^m g^{(k)}(t) g^{(k)}(-t), \qquad k = 0, \dots, 30.$$
Then $G(Y) = \gcd\big(g^{(31)}(Y),\; Y^{Q_{\text{odd}}} - 1 \bmod g^{(31)}(Y)\big)$ is strictly square-free (since $p \nmid Q_{\text{odd}}$) and splits completely over $\mathbb{F}_p^*$ with $1 \le \deg(G) \le k(c)$ whenever $\tilde{g}_c$ has $k(c) \ge 1$ nonzero quadratic-residue roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on an explicit 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes counted inside memory footprint -- identical to accepted Orchard Poseidon entries):
- **Unit charges (weight 1 each, divided once by $C(15) = 531$ at the end):** canonical $\mathbb{F}_p$ addition, subtraction, multiplication; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw.
- **No unit-cost inversion or exponentiation:** every $x^5$ costs 3 $\mathbb{F}_p$ multiplications; batch inversion uses Montgomery's trick (`3` MULs per element plus one scalar Fermat inversion); offline tiny-scalar derivation (`<= 1,000,000` ops, `preprocessing_log2 = 20`) is explicitly summed into `N_max`.
- **Memory (`memory_log2_bytes`):** Total bytes equal peak live two-ended pool extent (`max(Stage C, Stage D)`) plus static working slab (`slab_D = 2^42` B, strictly covering all small recursion subtrees `j <= 31`, online-materialized twiddle/Rader/diagonal tables, and Stage C `VCNT` tiles) plus conservative code/register/constant allocation (`2 MiB = 2,097,152` B).
- **Register-resident radix-2 pass costs** (for $2^k$ elements across `cnt` parallel positions, $k \le 7$, fitting in $2^k + (2^k - 1) \le 255 \le 256$ field registers when all $2^k - 1$ distinct twiddles for the block are held live in registers across the `cnt` loop):
  - All widths $k \in \{1, \dots, 7\}$ follow the **single uniform conservative setup rule** $\text{OB\_CONST}[k] = 2(2^k - 1) + 15$ (charging `2` ops per distinct twiddle for load+register/address setup plus `15` control ops), with $\text{OB\_PER\_POS}[k] = 2 \cdot 2^k + 3k \cdot 2^{k-1}$ (`k = 7`: `1,600`, `269`; `k = 6`: `704`, `141`; `k = 5`: `304`, `77`; `k = 4`: `128`, `45`; `k = 3`: `52`, `29`; `k = 2`: `20`, `21`; `k = 1`: `7`, `17`; note `ob1` has `2 + 2 + 3 = 7` ops/pos). Every $k \le 7$ holds $2^k$ data words plus $2^k - 1$ twiddles inside $255 \le 256$ field registers.
  - Loop control over `cnt` positions (unrolled by 8): $F(\text{cnt}) = 1 + 3\lfloor \text{cnt}/8 \rfloor + 2 + 3(\text{cnt} \bmod 8) + 2$.
  - Per-block call cost (explicitly charging twiddle setup, register loads, and control):
    $$\texttt{col\_pass\_ops}(k, n_{\text{blk}}, \text{cnt}) = n_{\text{blk}} \cdot \big((2 \cdot 2^k + 6) + \text{OB\_CONST}[k] + \text{OB\_PER\_POS}[k] \cdot \text{cnt} + F(\text{cnt}) + 3\big) + 2.$$
  - **Derived `2.20` pass-overhead constant for `pow2_c` / `r3p2_c`:** Dividing `col_pass_ops` by total processed words $n_{\text{blk}} \cdot 2^k \cdot \text{cnt}$ and subtracting the pure butterfly arithmetic $1.5k$ leaves exact per-word pass overhead:
    $$\Delta(k, \text{cnt}) = 2.0 + \frac{F(\text{cnt})}{2^k \cdot \text{cnt}} + \frac{2 \cdot 2^k + 9 + \text{OB\_CONST}[k]}{2^k \cdot \text{cnt}} + \frac{2}{n_{\text{blk}} \cdot 2^k \cdot \text{cnt}}.$$
    In the $n_{\text{blk}} \gg 1$ limit for wide passes ($\text{cnt} \ge 32$): `k=7`: $\Delta(7, 32) = 2.13452$, $\Delta(7, 1024) = 2.00704$; `k=6`: $\Delta(6, 32) = 2.14404$, $\Delta(6, 1024) = 2.01018$; `k=5`: $\Delta(5, 32) = 2.16309$, $\Delta(5, 1024) = 2.01645$. For narrow 1D passes (`cnt < 32`), the ledger does NOT assume `2.20`; instead it charges `max(2.20 * ceil(a/7), honest_perword(a, eff_cnt) - 1.5*a)` using exact DP `col_pass_ops` at explicit legal batch widths (`cnt = 2` for Stage D 1D nodes with $Q = 1$, with intrinsic `eff_cnt = min(1024, cnt * Q)` when a Hermitian 1D node is divisible by $Q \in \{43, 257, 43 \cdot 257\}$; `cnt = 1` strictly sequential for C2N Newton `k <= 42` and 1D outer chunks; `cnt = min(B, 1024)` / `min(n2, 1024)` for 2D `j = 43..45`).

---

## 4. Stage B: `317`-Op Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`125 ADD + 192 MUL = 317` Canonical $\mathbb{F}_p$ Ops)

Using the sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021), we push all partial-round lane-1 and lane-2 round constants forward into round 60, and factor each partial round's linear matrix backwards from round `18` down to round 4 as $M_{\text{curr}} = M_{\text{sparse}}^{(k)} \cdot \text{diag}(1, \hat{M}_k)$, where $\hat{M}_k$ commutes backwards past the lane-0 S-box and absorbs into the preceding MDS matrix. Next, we propagate diagonal lane scales $(s_{0,k}, s_1, s_2)$ so that:
1. In every partial round $k \in \{0, \dots, 14\}$, the S-box output coefficient in lane 0 equals $1$ (removing 15 MULs), and at $k = 0$ both $w_{0,0}' = w_{1,0}' = 1$ (removing 2 MULs).
2. In round 2, the affine line slopes $b_j$ are absorbed into the round-2 MDS columns (removing 3 MULs).
3. In full rounds `2, 60, 61, 62`, column-0 row scales are absorbed into the subsequent round constants and MDS columns (removing 12 MULs).
4. In round 63, only row 0 of the MDS is computed, scaled by `OUTSCALE = M_63_s[0][0]` (`0x35bd55d9e434c2aef91a82f93e86c977b483897d33626e065af5dec5b5ab2eda`), removing 11 MULs + 4 ADDs; `OUTSCALE / (2 f_D)` is folded directly into Stage B's evaluation scaling.

Counting every round explicitly (`24` ops for round 2, `27` for round 3, `10` for partial round `k = 0`, `12` each for partial rounds `k = 1..14`, `72` for full rounds `60..62`, and `16` for round 63 output row), the resulting straight-line program `L(W)` executes **`125 ADD + 192 MUL = 317` core canonical $\mathbb{F}_p$ operations** (`137 + 12 * 15 = 317`), plus `1` final `OUTSCALE` multiply (`318` total in `exp_r15_probe.py:eval_L`; `Row B` and Stage F both charge `346` ops per `L` call, leaving `28` ops/call spare). Self-consistency is checked against the pinned `halo2_poseidon 0.2.0` constants in `experiments/exp_r15_probe.py:ref_digest_int`, verified `16/16` bit-exact against `verifier/poseidon.py:digest(..., 15)` locally, and checked against the real module by the organizer harness.

### 4.2 Stage B Evaluation Domain & Exact Cost

Let $H \subset \mathbb{F}_p^*$ be the subgroup of order $h = 3 \cdot 2^{32} = 12,884,901,888$ (valid since $(p - 1) \bmod h = 0$) and $H' = H^2$ the subgroup of quadratic residues of order $h' = 3 \cdot 2^{31} = 6,442,450,944$. Set
$$K = \left\lceil \frac{m + 1}{h} \right\rceil = 18,504, \qquad n_1 = K \cdot h = (2K) \cdot h' = 238,422,224,535,552.$$
Every point $x = c_i^2 (\eta^2)^j$ on the $2K$ cosets of $H'$ (domain $O_1'$, size $n_1$) has an explicit square root $s = c_i \eta^j \in \mathbb{F}_p^*$ updated in 1 MUL (`s <- s * eta`, `s_inv <- s_inv * eta_inv`). Evaluating $\tilde{g}_c(s^2) = \frac{\text{OUTSCALE}}{2 f_D} \cdot s^{-1} (L(c + s) - L(c - s))$ at all $n_1$ points charges `317 + 29 = 346` ops per `L` call (`700` ops/point including `s`/`s_inv` updates, subtraction, multiply, store), followed by one Graeffe-domain extension `EXT_GR` to populate $O_2'$ and a `2 * n1` margin:
$$\text{Row B} = 700 \cdot n_1 + \text{EXT\_GR} + 2 n_1 = \mathbf{231,621,817,432,320,726}\text{ ops}.$$

---

## 5. Stage C: Value-Domain Montgomery Exponentiation with Port A Fused Kernels

Stage C computes $R(Y) = Y^{Q_{\text{odd}}} \bmod g^{(31)}(Y)$ in three phases:
1. **31 Value-Domain Graeffe Steps:** On $2K$ cosets of $H'$, each step computes $g^{(k+1)}(x^2) = (-1)^m g^{(k)}(x) g^{(k)}(-x)$ pointwise (`6 * n1` ops) and runs one length-$2K$ Toeplitz extension `EXT_GR`, followed by interpolation of $g^{(31)}$ to $O_1$.
2. **Step-1-First Chunked C2N Newton (`v = 2^45`):** Before allocating `R_O1`/`R_O2`, we compute the Montgomery start residue $R_0(Y) = Y^{2^{45}} M_1(Y) \bmod g^{(31)}(Y)$ cleanly without any degree overflow:
   - First compute Newton reciprocal $h_k = \text{rev}(g^{(31)})^{-1} \bmod t^{2^k}$ for $k = 10 \dots 45$ (narrow 1D levels `k <= 42` strictly sequential at `cnt = 1`, 2D levels `k >= 43` zero-truncation).
   - Because $\Delta = n_1 - m \le h = 3 \cdot 2^{32} < 2^{34}$, at `k = 34` we already have $h_{34}$ and compute $q_0(Y) = \lfloor M_1(Y) / g^{(31)}(Y) \rfloor$ (degree $\Delta < 2^{34}$, charged at `3 * c_35`) and the top $2^{45}$ coefficients of $M_1^*(Y) = M_1(Y) - q_0(Y) g^{(31)}(Y)$ (`deg(M_1^*) < m`, charged via `2^11 + 1` overlap-add chunks of length $2^{35}$ at `2 * c_35 + 16 * 2^34` each).
   - Because $\deg(Y^{2^{45}} M_1^*) < m + 2^{45}$, the quotient $q(Y) = \lfloor Y^{2^{45}} M_1^*(Y) / g^{(31)}(Y) \rfloor$ has degree strictly $< 2^{45}$ and is obtained by one length-$2^{46}$ product (`2 * fq + iq`).
   - Evaluating $q(O_1)$ and $q_0(O_1)$ (conservatively charged as one full `EXT_SQ`), applying the exact identity $R_0(y) = -(y^{2^{45}} q_0(y) + q(y)) g^{(31)}(y)$ for all $y \in O_1$ (where $M_1(y) = 0$, verified bit-exact over Pallas in Appendix A Kernel Check #7) alongside Montgomery batch inversion of $G_{O_1}$ (`6 * n1` ops), and extending $R_0: O_1 \to O_2$ (`EXT_SQ`) initializes the Montgomery loop after absorbing the first `45` of the `128` leading zeros of $Q_{\text{odd}}$ (leaving `177` loop steps: `132` bit-0 and `45` bit-1) while peaking at `<= 3.0 * n1` bytes (`G_O1` + `2.0 * n1` `c2n` workspace, strictly below `4.0 * n1`).
3. **`177` Value-Domain Montgomery Squaring Steps + Exit:** Each step computes $q_{O_1} = -R_{O_1}^2 \cdot G_{\text{inv}, O_1}$, extends $q: O_1 \to O_2$ (`EXT_SQ`), updates $R_{O_2} \leftarrow (R_{O_2}^2 + q_{O_2} G_{O_2}) \cdot M_1^{-1}(O_2)$ (multiplying by $Y$ on the `45` bit-1 steps), and extends $R_{\text{new}}: O_2 \to O_1$ (`EXT_SQ`). Exit executes `Mont(A, 1)` (`1` extension) and interpolates both $R$ and $g^{(31)}$ to coefficient form for Stage D.

### 5.1 Port A Kernel Upgrades (All Strictly Inside `256`-Field-Register File, Full-`L_x` Pass 0 Charged, Bit-Exact Verified)

1. **Fused Inner `r3-ob64` Transform + `1024`-Coset Batched Middle Passes (`<= 255 <= 256` field registers):**
   - **Leaf `r3-ob64` (`226 <= 256` field registers, exact `2,467` ops per `192`-pt block):** For inner transforms of length $h = 3 \cdot 2^{32}$ (and $h' = 3 \cdot 2^{31}$), we fuse the Good-Thomas radix-3 pass directly with the leaf 6-layer radix-2 pass (`BOT6`) in a `192`-element register tile (`192` data + `34` twiddle/radix-3 constants = `226 <= 256` field registers). In each of the three `64`-point leaf DFTs, all $32 + 16 + 8 + 4 + 2 + 1 = 63$ butterflies with twiddle $w = 1$ omit the trivial multiplication (`2` ops instead of `3` ops, saving `189` MULs per `192`-point block). Exact per-block count: `192 loads + 192 stores + 512 (64 radix-3) + 1,539 (3 * 513 leaf 64-pt) + 32 ctrl = 2,467` ops (verified bit-exact over Pallas in Appendix A).
   - **Explicit `1024`-Coset Batched Middle Passes (`255 <= 256` field registers):** The remaining 26 layers (`a = 32`) split as `7 + 7 + 6 + 6`, and 25 layers (`a = 31`) split as `7 + 6 + 6 + 6`. We batch `cnt = 1024` cosets at a time (plus one exact remainder batch `n_cos mod 1024`): for each $2^k$-point block ($k \le 7$), all $2^k - 1 \le 127$ distinct block twiddles remain resident alongside the $2^k \le 128$ data elements (`128 data + 127 twiddles = 255 <= 256` field registers), charging full `col_pass_ops(k, 3 * ((1 << a) >> k), 1024)` per batch (zero uncharged twiddle loads). This gives `INNER_F_TOT = 14,277,739,650,025,880` ops across all $K$ cosets (`INNER_H_TOT = 13,920,743,864,800,040` across all $2K$ cosets).
2. **Outer `5/8` Pure Power-of-2 $V^T D V$ Truncated FFT with 100% Full-`L_x` Pass 0 Charged and `ob128m`:**
   - For squaring `geo_ext`, $2K - 1 = 37,007 \le 5 \cdot 8,192 = 40,960$ inside pure power-of-2 $L_x = 2^{16} = 65,536 = 8 \cdot 8,192$, dropping `3/8` (`37.50%`) of frequencies (`k mod 8 in {5..7}`) via $V^T D V$ with scale $1/L_x$ absorbed directly into the online-materialized diagonal $D_{\text{br}}$ (Section 7.2).
   - For Graeffe `x_conv`, $4K - 1 = 74,015 \le 5 \cdot 16,384 = 81,920$ inside pure power-of-2 $L_{2x} = 2^{17} = 131,072 = 8 \cdot 16,384$.
   - **100% Full-`L_x` Pass 0 Charged (Zero Layer-Ordering Risk, Explicit Twiddle Setup):** Because $K = 18,504 \le 32,768 = L_x / 2$ (and $2K = 37,008 \le 65,536 = L_{2x} / 2$), the upper half of every length-$L_x$ input vector is identically zero (and discarded on transpose output). Fusing the top `3` DIF layers (`pruned-ob8`, `8` data + `7` twiddles = `15 <= 256` field regs) for both squaring (`L_x = 2^16`) and Graeffe (`L_{2x} = 2^17`) separates all `Q = 8` cosets `k mod 8` completely inside registers before any store (`2^3 = 8`), confining full-`L_x` Pass 0 arithmetic strictly to the top `3` layers while all remaining `13` / `14` layers operate exclusively on `5/8` active words. On Pass 0 we charge **100% full `L_x` arithmetic** (zero output-pruning discount on Pass 0!) across all `nb_io = L_x / 2^k_io` blocks: Layer 0 at `0.5` MUL/pt (`L_x / 2` ops for `(u, 0) -> (u, u * w)`), Layers `1 .. k_io - 1` at full `1.5 * (k_io - 1) * L_x` ops, `4 * K_in` input/output + transpose Layer-0 work, `2 * M_act` active-coset tile stores/loads (discarding the `3` dropped cosets in registers on forward store and zero-filling them in registers on transpose load), PLUS full `io_setup = (L_x / 2^k_io) * (2*2^k_io + 6 + OB_CONST[k_io] + F(VCNT) + 3) + 2` on both forward and transpose passes.
   - **Fused center pass `ob128m` with streamed `D_br` (`192 <= 256` field registers, exact `3,200` ops/block/pos):** Fuses the final `7` forward DIF layers, diagonal multiplication by scale-absorbed $D_{\text{br}}$, and initial `7` transpose DIT layers into one in-register `128`-element pass. Rather than pinning all `128` diagonal entries in registers alongside `128` data elements and `63` shared 7-layer twiddles (`319 > 256`), `D_br[i]` is streamed from RAM into `1` temporary register inside the `VCNT = 3,072` loop (`128 data + 63 twiddles + 1 D temp = 192 <= 256` field registers) and explicitly charged `+128` RAM loads per position: `128 data loads + 128 D_br loads + 128 stores + 1,344 fwd + 128 D-mul + 1,344 trans = 3,200` ops/block/pos (verified bit-exact over Pallas in Appendix A). Between Pass 0 and `ob128m`, the transform executes exact middle `col_pass_ops` splits `(6,)` (`ob64`, `6` layers on `5/8 = 40,960` active words; `3 + 6 + 7 = 16` layers for `geo_ext`) and `(7,)` (`ob128`, `7` layers on `5/8 = 81,920` active words; `3 + 7 + 7 = 17` layers for `x_conv`).
   - Exact outer counts: `GEO_EXT = 34,827,796,257,849,926` ops, `X_CONV = 36,407,928,078,763,142` ops, giving `EXT_SQ = 63,383,275,557,901,686` and `EXT_GR = 64,249,415,808,363,222`.

Summing all four Stage C components yields:
- `C_GRAEFFE` (`31` steps + full `GEO_EXT` `g^(31)` interp) = `2,116,183,959,730,748,360`
- `C_STEP1_C2N` (zero-truncation Newton + `M1*` chunks + `q` + `q(O1)` + `EXT_SQ` + batch inv, `cnt=1` for 1D `k<=42`) = `258,459,580,275,417,166`
- `C_LOOP` (`132` bit-0 + `45` bit-1 squarings) = `22,965,546,352,618,908,972`
- `C_EXIT` (`Mont(A, 1)` + 2 final interpolations) = `163,978,569,619,008,818`
- **Total `Row C`** = **`25,504,168,462,244,083,316`** ops.

---

## 6. Stage D: Zero-Truncation Hybrid 1D Real-to-Hermitian (`j = 8..42`) + Exact-Fit 2D (`j = 43..45`) Half-GCD

Stage D computes $G(Y) = \gcd(g^{(31)}(Y), R(Y) - 1)$ via Moller's half-GCD recursion `node(j)` for $j = 8 \dots 45$ inside an exact `33`-step outer window-shifted loop. **Zero truncated-FFT discount is assumed anywhere in Stage D or C2N Newton:** every 1D and 2D forward and inverse transform runs at its full unpruned smooth length (`pad_ratio >= 1.0000x`).

### 6.1 Exact Half-GCD Degree Identity & `O(n)` Boundary Peeling (`Nr1 = 3n/4`, `Nr2 = n/2`)

For a degree-$n$ node ($n = 2^j$), split $a = a_{\text{hi}} t^{n/2} + a_{\text{lo}}$ and $b = b_{\text{hi}} t^{n/2} + b_{\text{lo}}$ with $\deg(a_{\text{lo}}, b_{\text{lo}}) < n/2$. Child 1 (`node(j-1)`) returns both $M_1$ ($\deg(M_1) \le n/4$) and $(c_{\text{hi}}, d_{\text{hi}}) = M_1^{-1}(a_{\text{hi}}, b_{\text{hi}})$. Thus
$$M_1^{-1} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} c_{\text{hi}} \\ d_{\text{hi}} \end{pmatrix} t^{n/2} + M_1^{-1} \begin{pmatrix} a_{\text{lo}} \\ b_{\text{lo}} \end{pmatrix},$$
whose multiplication term has degree $\le n/4 + (n/2 - 1) = 3n/4 - 1$ (at most `<= 2` boundary terms at degrees $3n/4, 3n/4+1$ if a boundary step yields $\deg(M_1) \le n/4 + 1$). Child 2 (`node(j-1)`) returns $M_2$ ($\deg(M_2) \le n/4$), and `mat_mul` computes $M_1 M_2$ of degree $\le n/2$ (at most `<= 2` boundary terms at degrees $n/2, n/2+1, n/2+2$).

**Exact `O(n)` Boundary Peeling / Cyclic Wrap Unpeeling:**
To avoid jumping from length $3n/4 + 2$ to a $1.5\times$-larger smooth length (or $n/2 + 2$ to $2\times$), we peel the top $\le 2$ boundary coefficients of `apply_inv` and `mat_mul` directly so the cyclic/2D transform executes at exact lengths
$$N_{R1} = 3 \cdot 2^{j-2}, \qquad N_{R2} = 2^{j-1}.$$
Specifically, we compute the exact cyclic product $W(t) = A(t) B(t) \bmod (t^{N_R} - 1)$ (in 2D, every input block has degree $< B$ so inner products mod $(X^{2B} - 1)$ have zero wrap) and directly evaluate the $\le 3$ top coefficients $c_{N_R}, \dots, c_{N_R + \delta}$ in $O(1)$ field ops and subtract them from $W_0, \dots, W_\delta$ (verified bit-exact over real 255-bit Pallas in Appendix A). Linear work is conservatively charged via `+22 * Nr1` in `apply_inv`, `+26 * Nr2` in `mat_mul`, `+28 * n` per node, and `+24 * 2^{w_j}` per outer chunk.

### 6.2 1D Real-to-Hermitian Nodes (`j = 8 .. 42`, `1.0x` Storage, Exact 1D Child Reuse)

For $j = 8 \dots 42$, every transform runs at full unpruned smooth 1D length $N_f \mid (p^2 - 1)$ using $\{2^a, 3, 43, 257\}$ (asserted `(P^2 - 1) % Nf == 0` and `Nf >= Nn`, zero truncation):
- **$j = 8 \dots 33$:** Purely real $\mathbb{F}_p$ power-of-2 / radix-3 NTT with leaf `BOT7` $w = 1$ MUL elimination and explicit `cnt = 2` batched `col_pass_ops` (`max(2.20 ceil(a/7), honest_perword(a, 2) - 1.5a)` ops/word). Four explicit simultaneous same-length batch groups inside each Stage D 1D node (zero cross-sibling batching): `apply_inv` forwards have pool size `m1m + 2 >= 4` (`m1m in {2, 3, 4}`), `apply_inv` inverses have pool size `2`, `mat_mul` forwards have pool size `m1r + m2r >= 4`, and `mat_mul` inverses have pool size `4`; thus `cnt = 2` is a strict lower bound on every group. First Hermitian 1D selection occurs at `j = 34` (`Nf2 = 2^33`, while `Nf1 = 3 * 2^32` is still real; asserted programmatically in Appendix A).
- **$j = 34 \dots 42$:** 1D Real-to-Hermitian over $\mathbb{F}_{p^2} = \mathbb{F}_p[u]/(u^2 - 5)$ using $2^{33}$, $3$, $43$, and $257$. Because $q \mid (p + 1)$ implies $\omega_q^p = \omega_q^{-1} = \overline{\omega_q}$ while real roots $\omega_r \in \mathbb{F}_p^*$ satisfy $\omega_r^p = \omega_r$, Frobenius conjugation acts solely by $k_h \mapsto -k_h \pmod{N_h}$, giving **exact `1.0x` real storage** ($N_r$ real bins plus $N_r(N_h - 1)/2$ conjugate pairs = $N_f$ $\mathbb{F}_p$ words).
  - **Intrinsic Parallel Real-Stream Batching on Hermitian Divisors $Q \in \{43, 257, 43 \cdot 257\}$:** By Prime-Factor Decomposition of $N_f = N_r \cdot N_h$ ($\gcd(N_r, N_h) = 1$, $N_r \mid (p - 1)$ real and $Q \mid N_h$ Hermitian), the real length-$N_r$ pass runs simultaneously across $Q$ independent purely-real $\mathbb{F}_p$ slices of length $N_r$ even for a single polynomial (verified bit-exact for $N = 516 = 12 \times 43$ in Appendix A Kernel Check #3). Thus `eff_cnt = min(1024, cnt * Q)` is valid on nodes divisible by $Q$ (`eff_cnt = cnt` whenever $Q = 1$, i.e. all pure-power-of-2 / radix-3 nodes).
  - **Real-to-Hermitian & Parity-Separated Rader-$q$ ($q \in \{43, 257\}$):** Writing $M = (q-1)/2$, the kernel $c_r = \text{Re}(\omega_q^{g^r})$ is even and $s_r = \text{Im}(\omega_q^{g^r})$ is odd, reducing a length-$q$ real transform to one length-$M$ real cyclic convolution and one length-$M$ real negacyclic convolution (`q=257`: two length-128 real NTTs, `30.0` ops/word; `q=43`: `M=21 = 3*7` exact PFA, `25.5` ops/word; verified bit-exact over Pallas in Appendix A).
  - **100% Exact 1D Cross-Level Child Reuse:** Whenever $N_{\text{child}} \mid N_{\text{parent}}$ with ratio $k \in \{2, 3, 4\}$, the sub-grid bins $k \cdot r$ of the parent 1D spectrum equal the child's 1D spectrum identically (verified bit-exact for $258 \to 516$ over Pallas in Appendix A). Across all `j = 8..42`, `4 * Nf1 <= 3.012 * n < 4.5 * n`, fitting strictly inside the `(9 * bj) // 2` `M1c` reservation in `TwoEndedArena`.

### 6.3 Exact-Fit Purely-Real 2D Nodes (`j = 43 .. 45`) & Hard C1 Guard (`r1_in_reuse_max_j == 0`)

For every $j = 43 \dots 45$, boundary peeling yields exact `1.0000x` pad ratio in purely real $\mathbb{F}_p$ 2D form with:
$$B = 2^{j - 33}, \qquad n_{2,1} = 3 \cdot 2^{31} \mid (p - 1), \qquad n_{2,2} = 2^{32} \mid (p - 1), \qquad 2B = 2^{j - 32} \mid (p - 1),$$
so **$n_{2,1} B = 3 \cdot 2^{j-2} = N_{R1}$** and **$n_{2,2} B = 2^{j-1} = N_{R2}$** identically (zero padding waste and zero unverified truncation). On every 2D call we assert `(P - 1) % n2 == 0` and `(P - 1) % (2 * B) == 0`, with `cnt = min(B, 1024)` for outer passes and `cnt = min(n2, 1024)` for inner passes:
1. **DIF Layer-0 zero-input inner pruning:** Each forward inner transform of length $2B$ has degree $< B$ (upper $B$ entries identically zero), saving `1.0` ops per word of $2B$ (`2.0` ops per word of $n_2 B$), matching Check #1 (`513` ops) minus Check #1b (`449` ops) = `64 / 64 = 1.0` ops/word (layer-0 arithmetic drops from `1.5` to `0.5` ops/word, consistent with Section 5.1 Pass 0).
2. **Hard C1 Guard (`r1_in_reuse_max_j = 0`, Zero Cross-Level 2D Inner Reuse):** A child's inner product $P(X) = L(X) + X^B H(X) \bmod (X^{2B} - 1)$ has spectrum $\hat{P}_r = \hat{L}_r + (-1)^r \hat{H}_r$, whereas the parent needs the folded residue $F(X) = L(X) + y_k H(X)$ whose spectrum $\hat{F}_r = \hat{L}_r + y_k \hat{H}_r \neq \hat{P}_r$ for $y_k \neq \pm 1$ (explicitly verified as a negative counterexample in Appendix A). We enforce `r1_in_reuse_max_j = 0`: cross-level 2D child reuse is **strictly Case-B outer-only** (saving 50% of `outer_ops` only when $n_{2,\text{child}} \mid n_2$ and $j \le 44$, with an explicit `+8 * Np` 1-step CRT butterfly charge whenever $B \neq B_{\text{child}}$; all inner forward transforms are redone in full).
3. **50% Within-Node `m1_in_cached` at Identical $B$ (`j <= 44`):** Because $n_{2,1} = 3 \cdot 2^{31}$ and $n_{2,2} = 2^{32}$ share identical inner block size $B$ and satisfy $\gcd(n_{2,1}, n_{2,2}) = 2^{31} = n_{2,2} / 2$, exactly half of the outer evaluation points of $n_{2,2}$ (the $2^{31}$ even indices $2k$, where $(\omega_{n_{2,2}})^{2k} = (\omega_{n_{2,1}})^{3k}$) are already evaluated in `apply_inv` with their exact length-$2B$ inner spectra of $M_1$ (verified bit-exact over Pallas in Appendix A). For `j = 43..44`, caching those $4 \cdot (N_{p2}/2) \cdot 2 = 2.0 \cdot 2^j$ words takes `2.0 * bj` bytes (`<< 4.5 * bj` reserved in `TwoEndedArena`), and `mat_mul` computes only the remaining half of $M_1$'s inner transforms plus outer transforms, conservatively priced at `min(4*f2 - s2, 2*f2 + 2*o2)`.
4. **Exact `33`-Step Outer Window-Shifted Loop (`dc -> dc - 2^{wj-1}` down to `2^31`):** Starting at `dc = m = 238,418,579,101,562`, each step takes `wj = 45` while `dc > 2^45` and `wj = floor(log2(dc))` once `dc <= 2^45`, executes `node(wj)` plus chunked zero-truncation `apply_inv` on $L_{\text{lo}} = dc - 2^{w_j}$ in `nch = ceil(L_lo / 2^{wj-1})` chunks of exact transform length `2^{wj}` (`cnt = 1` strictly sequential for any 1D outer chunk `wj < 42`), and advances `dc <- dc - 2^{wj-1}`. After exact `n_win = 33` windows, `dc = 1,723,275,130 <= 2^31 = 2,147,483,648`, finished by `2 * node(31) + 64 * m`.

Exact bottom-up integer recurrence (using exact `top_opt(a - 6, a, cnt)` for remaining top layers above the fused `r3-ob64` leaf and `zu = 1.0` ops/word) gives `node(45) = 862,296,992,680,049,804` and:
$$\text{Row D} = \mathbf{13,052,152,879,683,011,412}\text{ ops}.$$

**Deterministic abnormal-path cap (`F-EVAL-FAILURE-PATH`):** Every Stage D Euclidean step checks `deg(q) <= 1` (single integer comparison per node step, covered inside the per-node control charge) and every Stage E entry checks `deg(h) <= 64`. If any check fails (including Stage D encountering `deg(q) > 1` or Stage E encountering `deg(h) > 64` or hitting `T_max = 512`), the algorithm immediately halts and returns `ABORT` without exceeding `N_max` or `FOOTPRINT` (unconditional resource bound). Aborted `deg(q) > 1` runs are counted as failures and subtracted inside `delta_norm = 0.001` (`E_norm`); `deg(h) > 64` aborts are already covered by `E_root` and `T_max = 512` aborts by `eps_CZ < 2^-240` in Section 9.1.

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G

- **Stage E (Finite Cantor-Zassenhaus Root Extraction of $G$):** Under `H-ONE`, $G(Y) = \gcd(g^{(31)}(Y), Y^{Q_{\text{odd}}} - 1)$ is monic, square-free, and splits completely over $\mathbb{F}_p^*$ with $1 \le d = \deg(G) \le 64$. Maintain a LIFO worklist initialized with `[G]` (`0` trials if $d = 1$); pop $f$ of degree $d' \ge 2$, draw uniform $a \in [0, p)$ (`64`-draw rejection cap, failure $< 2^{-64}$ per trial), compute $h(Y) = (Y + a)^{(p-1)/2} - 1 \bmod f(Y)$ (`254` squarings + $\le 254$ multiplies mod $f$, $\le 5 (d')^2 \le 20,480$ ops each), and compute $u = \gcd(f, h)$ ($< 10^6$ ops); if $1 \le \deg(u) < d'$, push $u$ and $f/u$ (synthetic division), else re-push $f$. Hard cap $T_{\max} = 512$ trials (`<= 6.144e9 << 10^{14}` ops in `Row E`, scratch `< 32,768` B `<< reg_code`). Because every trial splits with probability $\ge (p-1)/(2p) > 0.4999999$ independently, $\epsilon_{\text{CZ}} \le \Pr[\text{Binomial}(512, (p-1)/(2p)) < 63] < 2^{-240}$ (exact integer assertion in Appendix A) and $\epsilon_{\text{coin},E} \le 512 \cdot 2^{-64} = 2^{-55}$.
- **Stage F (Exact $2^{32}$-th Root Lift and Scan):** Note $S = s^2$ is the root variable of $g_c(S) = 0$; offsets are $\pm s = \pm \sqrt{S}$ (NOT $\pm S$). Any root $y \in \mathbb{F}_p^*$ of $G(Y)$ satisfies $y = S^{2^{31}} = s^{2^{32}}$ and $y^{Q_{\text{odd}}} = 1$. Compute $u_{32} = (2^{32})^{-1} \bmod Q_{\text{odd}}$ and $s_0 = y^{u_{32}} \bmod p$, then scan $s_j = s_0 \xi^j$ over $j \in [0, 2^{31})$ (since $-s_j = s_{j+2^{31}}$ gives the same unordered pair), calling `L` **twice** (`L(c + s_j) == L(c - s_j)` at `2 * 346 + 40 = 732` ops/lift, $\le 2^{31} \cdot 732 < 2 \times 10^{12} \ll 10^{13}$ ops in `Row F`; verified algebraically over Pallas in Appendix A).
- **Stage G & Tiny Offline Constants (`preprocessing_log2 = 20`):** Two reference `verifier/poseidon.py:digest(..., 15)` checks (`2 * 531 = 1062` ops) plus offline derivation capped at `1,000,000` ops strictly for tiny scalars ($p, \beta, d_5, \omega_{192}, \omega_{2^{32}}, \xi, \eta, \omega_{257}, g_{257}, \omega_{43}, g_{43}$, `317`-op `L(W)` literals; the `3 x 3` Vandermonde matrix $V$ is inverted **online** in Section 7.2).

### 7.2 Online Materialization of Large Twiddle, Rader, and `D_br` Tables (`Row_SETUP_ONLINE = 10^{13}` ops)

All runtime tables and both `D_br` diagonals are computed **online** and charged inside `Row_SETUP_ONLINE = 10^{13}` ops (strictly covered inside `slab_D` itemization in Section 8.2):
1. **Twiddle & Rader Tables (`<= 10^{11}` ops):** Generated by sequential multiplication (`1` MUL + `1` store per entry, `< 2.6e10` ops total across `H_SUB`, `L_x`, and `L_{2x}`; Rader-43/257 `< 10^5` ops).
2. **Exact `3`-Coset Decoupled Vandermonde `D_br` Construction:** For length $L_x = 8 \cdot S$ ($S = 8,192$ for `geo_ext`, $S = 16,384$ for `x_conv`), dropping the `3` cosets $k \bmod 8 \in \{5, \dots, 7\}$ and placing `c_pad` at $r = s + b_r S$ ($b_r \ge 5$, strictly disjoint from $h_{\text{tgt}}[0 \dots 2K-2]$) decouples into $S$ independent `3 x 3` linear systems with the single Vandermonde matrix $V_{i,j} = \omega_{8}^{-(5+i)(5+j)}$, inverted **online** once (`<= 154` ops, `288` B inside `reg_code`). Solving all $S$ offsets costs `<= 540,672` ops (`geo_ext`) + `<= 1,081,344` ops (`x_conv`), followed by one unpruned length-$L_x$ power-of-2 FFT per table (`<= 8,192,000` + `16,384,000` ops at `125` ops/word). Total online setup work is `< 100,026,198,170 << 10^{13}` ops.

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(15) = 531`)

| Stage | Description | Exact Charged Operations (`int`) | Share |
|---|---|---:|---:|
| **`Row_SETUP_ONLINE`** | Online materialization of twiddles, Rader tables, `3x3` $V^{-1}$, and both `D_br` diagonals | `10,000,000,000,000` | `0.0000%` |
| **Row B** | `317`-op `L(W)` eval on `O1'` + `EXT_GR` + margin | `231,621,817,432,320,726` | `0.5971%` |
| **Row C** | 31 Graeffe (full `GEO_EXT` interp) + Step-1 C2N (`M1*` + `cnt=1` 1D) + `177` Port-A squarings (full-`L_x` Pass 0, `ob128m=3200`, batched inner) + exit | `25,504,168,462,244,083,316` | `65.7526%` |
| **Row D** | Zero-truncation Hybrid 1D (`j=8..42`, `cnt=2`/intrinsic `Q`, exact `top_opt`) + Exact-Fit 2D (`j = 43..45`, `r1_in=0`, `zu=1.0`) + `33`-step outer loop | `13,052,152,879,683,011,412` | `33.6499%` |
| **Row E+F+G** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,062`) + offline tiny scalars (`10^6`) | `110,000,001,001,062` | `0.0003%` |
| **`N_max`** | **Total charged primitive operations (exact sum of all 5 rows above)** | **`38,788,063,159,360,416,516`** | **`100.0000%`** |

(Display rounding note: the five independently rounded 4-dp shares sum to `99.9999%`; at 2-dp they are `0.00% / 0.60% / 65.75% / 33.65% / 0.00%` summing to `100.00%`, and at 6-dp they are `0.000026% / 0.597147% / 65.752622% / 33.649922% / 0.000284%` summing to `100.000001%`.)

Dividing by $C(15) = 531$ in 80-digit `Decimal` arithmetic (strictly rounded UP to 5 decimals with explicit engineering margin `> 0.0008` bits):
$$\log_2\left(\frac{N_{\max}}{531}\right) = 56.0196785\ldots < \mathbf{56.02054} = \texttt{time\_log2}\quad (+0.00086\text{ bits margin}).$$

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof

Both Stage C and Stage D run in a single LIFO two-ended memory pool (`low` end `L` grows up, `high` end `H` grows down, zero fragmentation, `low_ext == 0` and `high_ext == 0` verified at termination in Appendix A):
- **Stage C peak pool:** `G_O1` (`1.0 n1`) + `G_O2` (`1.0 n1`) + `R_O1` (`1.0 n1`) + `R_O2` (`1.0 n1`) = **`4.0000 * 32 * n1 = 30,518,044,740,550,656` B** (Step-1-first chunked C2N runs before `R_O1`/`R_O2` allocation with a generous `2.0 * n1` workspace `>= 4 * 32 * 2^45` B, peaking at `3.0 * n1 < 4.0 * n1`).
- **Stage D peak pool (`196,604` simulated events):** Peak occurs at event `196,501` (`45` live blocks: `outer_a` + `outer_b` = `2.0 * n1` on `L`, plus recursion stack reserving conservative `4.5 * bj` `M1c` across all cached levels `j = 32..44` on `H`) totaling **`25,954,384,290,512,896` B (`3.4018 * n1`)**, strictly below Stage C peak (`4.564e15` B headroom). Outer `apply_inv` peaks at `2.0 * n1 + 5 * B_45 = 2.7379 * n1`.
- **Static slab & code/register allocation:**
  - `slab_D = 2^42 = 4,398,046,511,104` B, asserted in Appendix A to strictly cover the sum of:
    1. Small recursion subtrees `j <= 31` exact right-spine peak (`962,072,698,880` B),
    2. Stage C `VCNT = 3,072` `x_conv` working tile (`8,053,063,680` B), and
    3. All online-materialized `D_br` diagonals + inner/outer/Rader twiddle tables (`<= 412,320,792,576` B).
    Combined static usage is `1,382,446,555,136` B (`31.43%` of `slab_D`).
  - `reg_code = 2^21 = 2,097,152` B (conservatively covers the `387`-word register file `12,384` B plus all straight-line pass code and static constants).
- **Total reviewed memory footprint:**
  $$\text{footprint} = 30,518,044,740,550,656 + 2^{42} + 2^{21} = \mathbf{30,522,442,789,158,912}\text{ B}.$$
  In 80-digit `Decimal` arithmetic (strictly rounded UP to 5 decimals with explicit engineering margin `> 0.0008` bits):
  $$\log_2(\text{footprint}) = 54.7607199\ldots < \mathbf{54.76158} = \texttt{memory\_log2\_bytes}\quad (+0.00086\text{ bits margin}).$$

---

## 9. Success Probability Bound (`>= 0.39209`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

For one uniformly random centre $c \in \mathbb{F}_p$ drawn from fresh independent algorithmic coins, the algorithm returns a valid ordinary collision whenever all four events hold:
1. $E_{\text{root}}$: $\tilde{g}_c(t)$ has $1 \le k(c) \le 64$ nonzero quadratic-residue roots in $\mathbb{F}_p^*$. Because $X^{(p-1)/2} - 1 = (X^{2^{31}})^{Q_{\text{odd}}} - 1$ splits completely into $(p-1)/2$ distinct linear factors over $\mathbb{F}_p^*$, every root $\alpha \in \overline{\mathbb{F}}_p$ of $\tilde{g}_c$ satisfying $(\alpha^{2^{31}})^{Q_{\text{odd}}} = 1$ lies in $\mathbb{F}_p^*$ and is a nonzero quadratic residue. Hence $G(Y) = \gcd(g^{(31)}(Y), Y^{Q_{\text{odd}}} - 1)$ is square-free with $1 \le \deg(G) \le k(c) \le 64$, has zero spurious extension-field roots, and Stage E + Stage F (scanning all $2^{31}$ coset lifts of a root $y$ of $G$) deterministically recover a colliding pair $(c + s, c - s)$ with zero lifting ambiguity ($\epsilon_{\text{iso}} = 0$).
2. $E_{\text{norm}}$: Every Stage D Half-GCD Euclidean step on $(g^{(31)}, R - 1)$ produces a normal quotient (`deg(q) <= 1`). Whenever this guard fails, Stage D immediately returns `ABORT` within `Row D` and `FOOTPRINT` (never exceeding `N_max` or `FOOTPRINT`); failure probability `Pr[not E_norm] <= delta_norm = 0.001` is subtracted in `p_succ` below. (The separate Stage E entry guard `deg(G) <= 64` is already accounted inside $E_{\text{root}}$, and the `T_max = 512` trial cap is already accounted inside $\epsilon_{\text{CZ}} < 2^{-240}$; neither is double-attributed to $E_{\text{norm}}$.)
3. $E_{\text{inv}}$: $g^{(31)}$ has no zero evaluation on the Stage C batch-inversion domain $O_1$ (and $g_c(0) \neq 0$). **Unconditional nonvanishing proof (not a heuristic):** Write $F(W) = f_D W^D + \sum_{i<D} f_i W^i$ with $D = 5^{21}$ odd ($m = (D-1)/2$), $\gcd(D, p) = 1$, and $f_D \neq 0 \pmod p$ (Section 3, verified in Appendix A). Expanding $(c+s)^D - (c-s)^D = 2 D c^{D-1} s + \sum_{j=1}^{m} 2\binom{D}{2j+1} c^{D-2j-1} s^{2j+1}$ and dividing by $2s$ shows that for **every** fixed $t = s^2 \in \mathbb{F}_p$, $g_c(t) = (F(c+s)-F(c-s))/(2s)$ viewed as a polynomial in $c$ has exact leading term $D f_D c^{2m}$ (independent of $t$!). Consequently, each Graeffe step $g^{(k+1)}(x^2) = (-1)^m g^{(k)}(x) g^{(k)}(-x)$ multiplies two polynomials in $c$ whose leading terms are independent of $x$ and $-x$. By induction on $k = 0 \dots 31$, for **every** fixed $y \in O_1$, $g_c^{(31)}(y)$ as a polynomial in $c$ has exact leading term $(-1)^{31 m} (D f_D)^{2^{31}} c^{2^{32} m} \neq 0 \pmod p$ (since $p$ is prime, $D f_D \not\equiv 0 \pmod p$), and similarly $g_c(0)$ has exact leading term $D f_D c^{2m} \neq 0 \pmod p$ (note: for the monicized $\tilde{g}_c = f_D^{-1} g_c$, the factor $f_D$ cancels so the leading term is $(-1)^{31m} D^{2^{31}} c^{2^{32}m} \neq 0$). Therefore **neither** polynomial can vanish identically for any $y \in O_1$ (verified algebraically in Appendix A Check #8). By Schwartz-Zippel over $c \in \mathbb{F}_p$ and a union bound over all $n_1$ evaluation points plus $g_c(0)$, the failure probability satisfies
   $$\delta_{\text{inv}} \le \frac{2^{32} \cdot m \cdot n_1 + 2m}{p} < 2^{-126} \ll 2^{-64}.$$
4. $E_{\text{coin}}$: Rejection sampling of $c \in [0, p)$ from masked 255-bit random words succeeds within the budgeted `64` draws in Stage A. Because $p > 2^{254}$, each draw accepts with probability $p / 2^{255} > 1/2$, so $\epsilon_{\text{coin}} = (1 - p / 2^{255})^{64} < 2^{-64}$ (`<= 256` ops, absorbed in Stage B margin). Stage E adds $\epsilon_{\text{coin},E} \le 2^{-55}$ and $\epsilon_{\text{CZ}} < 2^{-240}$.

By the union bound,
$$p_{\text{succ}} \ge \Pr[E_{\text{root}}] - \Pr[\neg E_{\text{norm}}] - \delta_{\text{inv}} - \epsilon_{\text{coin}} - \epsilon_{\text{coin},E} - \epsilon_{\text{CZ}}.$$

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r15-prefix-v1` bypass-line polynomial $F(W)$ and a uniformly random centre $c \in \mathbb{F}_p$, the number $k(c)$ of nonzero quadratic-residue roots of $g_c(t) = (F(c + \sqrt{t}) - F(c - \sqrt{t})) / (2\sqrt{t})$ satisfies $\Pr[1 \le k(c) \le 64] \ge q = 0.3931$.
- **Mathematical rationale & scope:** For a uniform random monic polynomial of degree $m \ge 10$ over $\mathbb{F}_p$ ($p \gg m$), the number of roots in $\mathbb{F}_p$ converges to $\text{Poisson}(1)$ (total variation error $O(1/m)$), and independently each root is a nonzero quadratic residue with probability $(p - 1)/(2p) \approx 1/2$, giving $k(c) \sim \text{Poisson}(1/2)$ with $\Pr[k(c) \ge 1] = 1 - e^{-1/2} = 0.3934693\ldots$ and $\Pr[k(c) > 64] < 2^{-350}$. Scope: fixed deployed Orchard/Pallas `r = 15` polynomial on bypass lane 0 with fresh uniform $c \in \mathbb{F}_p$.
- **Empirical evidence:**
  1. Organizer-executed `experiments/exp_r15_probe.py` (`r15-bypass-line-lowbyte-probe`) checks the bypass line and `317`-op `L(W)` against the pinned `halo2_poseidon 0.2.0` constants in `ref_digest_int` (locally verified `16/16` bit-exact against `verifier/poseidon.py:digest(..., 15)`; organizer harness validates all returned pairs against the real module) and serves strictly as a deterministic parity/implementation smoke test of the bypass line and `317`-op `L(W)` (`256/256` low-byte hits within `257` evaluations is guaranteed by the pigeonhole principle and provides **no** statistical estimate of `H-ONE`).
  2. **Organizer-executed, replay-bound** calibration inside `experiments/exp_r15_probe.py` (`t_idx < 64`, observations `deg16_qr_hit`, `deg16_qr_count`) evaluates 64 organizer-seeded random monic degree-16 Pallas polynomials via `gcd(f, X^{(p-1)/2} - 1)` (alongside our offline 120-polynomial calibration `46/120` hits, mean `0.517` vs theoretical `0.3935` and `0.500`).
- **Extrapolation, sensitivity, and limitations:** `H-ONE` is unproved for the deterministic Orchard round-15 polynomial of degree $5^{21}$; small-degree and 8-bit mask checks cannot rule out subtle algebraic structure at degree $5^{21}$. Sensitivity: if the true mean QR-root rate were $\lambda < 0.5$, then $1 - e^{-\lambda}$ drops below `0.39` once $\lambda < 0.4943$ (a `1.14%` deficit); restoring `p_succ >= 0.39` at $\lambda = 0.45$ would require 2 centres (`+1.0` bit in `time_log2`, zero memory change).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre $c \in \mathbb{F}_p$, the Stage D Half-GCD Euclidean remainder sequence of $(g^{(31)}(Y), R(Y) - 1)$ encounters an abnormal quotient (`deg(q) > 1`, triggering immediate `ABORT` in Stage D) with probability at most $\delta_{\text{norm}} = 0.001$.
- **Mathematical rationale & scope:** For independent uniform monic degree-$m$ polynomials over $\mathbb{F}_p$, the probability that any single Euclidean step has quotient degree $\ge 2$ is $1/p$, so by the union bound over $m$ steps the probability of *any* abnormal quotient is at most $m / p < 2^{-200} \ll 0.001$. Scope: Stage D Half-GCD on $(g^{(31)}, R - 1)$ at `r = 15`.
- **Empirical evidence:** **Organizer-executed, replay-bound** calibration inside `experiments/exp_r15_probe.py` (`t_idx < 32`, observations `deg64_abn_steps`, `deg64_euclid_steps`) runs 32 organizer-seeded random monic degree-`(64,63)` Pallas Euclidean pairs (`2,048` quotients, `0` abnormal on test seed), alongside our offline 64-pair calibration (`0 / 4,096` abnormal quotients).
- **Extrapolation, sensitivity, and limitations:** `H-NORMAL` assumes $(g^{(31)}, R - 1)$ behaves like a generic pair for Euclid's algorithm; it is not proved for degree $5^{21}$. Sensitivity: if $\delta_{\text{norm}}$ rose above `0.003` it would erode the `0.00209` margin above `0.39`, requiring a small Stage D fallback budget (`< +0.02` bits).

Combining `q = 0.3931` (`H-ONE`), `delta_norm = 0.001` (`H-NORMAL`), `delta_inv < 2^-126`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, and `eps_CZ < 2^-240` in exact 80-digit `Decimal` outward-rounded arithmetic gives:
$$p_{\text{succ}} \ge 0.3931 - 0.001 - 2^{-64} - 2^{-126} - 2^{-55} - 2^{-240} = 0.3920999999\ldots > \mathbf{0.39209} \ge 0.39.$$

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + Arena + All 7 Pallas Kernels)

The following archival pure-stdlib Python 3.12 reference script records the exact rational arithmetic behind every integer in Section 8 (included solely as static documentation for human inspection; zero truncated-FFT discount in Stage D/C2N, 100% full-$L_x$ Pass 0 charged in `geo_ext`/`x_conv`, streamed `D_br` `ob128m = 3200`, `1024`-coset batched inner NTT, explicit `max(2.20, col_pass_ops)` with uniform `OB_CONST[k] = 2*(2^k - 1) + 15`, exact `33`-step outer loop), asserts every Pallas divisibility invariant and `first_herm_j == 34` / `first_2D_j == 43`, simulates all `196,604` `TwoEndedArena` events and static `slab_D` budget, checks exact outward-rounded `time_log2`, `memory_log2_bytes`, and Schwartz-Zippel `p_succ >= 0.39`, and executes **all 7 bit-exact Pallas kernel checks** over real 255-bit Pallas $\mathbb{F}_p$:
1. Fused `r3-ob64` (`192`-point Good-Thomas $3 \times 64$ with exact `63` $w=1$ MUL eliminations, `2,467` ops), plus Check #1b (`dif64_pruned_l0`, `449` ops, verifying `513 - 449 = 64` ops = exact `1.0` ops/word zero-input DIF layer-0 credit),
2. Fused center pass `ob128m` (streamed `D_br`, `3,200` ops, `192 <= 256` field registers),
3. Multi-prime 1D Real-to-Hermitian `N = 516` (`1.0x` storage, explicit `43`-stream parallel real NTT + Rader-43 PFA) + exact 1D cross-level child reuse (`258 -> 516`),
4. Real-to-Hermitian Rader-`257` (`M = 128`, `1.0x` storage, real cyclic + negacyclic split),
5. Port A `5/8` pure power-of-2 multi-pass $V^T D V$ truncated FFT (`3x3` decoupled Vandermonde solve + full-$L_x$ Pass 0 `k_io=3` separating all 8 cosets in registers before store + scale folded into $D$),
6. Within-node 2D `m1_in_cached` (50% reuse at `gcd(n2_1, n2_2) = n2_2/2`, identical `B`, exact boundary-peeled degree-`n2_2 * B` product) + explicit C1 negative counterexample (`r1_in_reuse_max_j = 0`),
7. Step-1 C2N exact `M1* = M1 - q0 * g` degree-`< 2^v` quotient identity (`R_0(y) = -(y^{2^v} q_0(y) + q(y)) g(y)` on all roots of $M_1$).

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import functools
import math

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 15
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
L_OPS = 137 + 12 * R
B_PER_PT = 2 * (L_OPS + 29) + 8
J_MAX, J_CACHE_MAX, J_BASE = 45, 44, 31
SLAB_BITS, V_C2N = 42, 45

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1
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

# 2. Exact Zero-Truncation Ledger Reproduction (Full-Lx Pass 0 Charged)
H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}  # 269,141,77,45,29,21,17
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

@functools.lru_cache(maxsize=None)
def top_opt(rem, a, cnt):
    if rem == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + top_opt(rem - k, a - k, cnt) for k in range(1, min(7, rem) + 1))

def pow2_c(a, zu=False, cnt=2):
    if a == 0: return Fraction(0)
    kl = min(a, 7)
    hp = honest_perword(a, cnt) - Fraction(3 * a, 2)
    assert hp >= 0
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
    k_io = 3 if is_gr else 3
    splits = (7,) if is_gr else (6,)
    Q, m_num = 8, 5
    Lx = 1 << a_r2; assert (P - 1) % Lx == 0 and Lx >= 2 * K_in - 1 and K_in <= (1 << (a_r2 - 1))
    unit = Lx // Q
    M_act = m_num * unit; assert M_act >= 2 * K_in - 1 and M_act <= Lx and M_act % 128 == 0
    assert k_io + sum(splits) + 7 == a_r2 and (1 << k_io) + ((1 << k_io) - 1) <= 256 and (1 << k_io) >= Q
    VCNT = 3 * (1 << 10); n_grp = h_pos // VCNT
    nb_io = Lx // (1 << k_io)
    io_setup = nb_io * ((2 * (1 << k_io) + 6) + OB_CONST[k_io] + loop_ctrl(VCNT) + 3) + 2
    io_p = 4 * K_in + (Lx // 2) + (3 * (k_io - 1) * Lx) // 2 + 2 * M_act
    mid = sum(col_pass_ops(k, M_act // (1 << k), VCNT) for k in splits)
    nb128 = M_act // 128
    ctr = nb128 * (662 + 3200 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * (2 * (io_p * VCNT + io_setup) + 2 * mid + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G = geo_ext_honest(K_COS, H_SUB, False)
X_CONV, M_ACT_X = geo_ext_honest(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1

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

c_35 = best_1d_zero(1 << 35, 1)[0]
c2n_n = sum((6 * best_1d_zero(1 << (k + 1), 1)[0] if k <= 42 else (4 * best_2d_zero(1 << (k + 1))[0] + 2 * best_2d_zero(1 << (k + 1))[1])) + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq, iq = best_2d_zero(1 << (V_C2N + 1))[:2]
m1_star_ops = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 6 * N1
N_BIT0, N_BIT1 = 177 - V_C2N, 45
ROW_C = (31 * (6 * N1 + EXT_GR + 10**15) + INNER_F_TOT + GEO_EXT) + C_STEP1 + N_BIT0 * (2 * EXT_SQ + 12 * N1) + N_BIT1 * (2 * EXT_SQ + 14 * N1) + (EXT_SQ + 10 * N1 + 2 * (INNER_F_TOT + GEO_EXT))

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
assert n_win == 33 and dc <= (1 << J_BASE)
ROW_SETUP_ONLINE = 10**13
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + 10**14 + 10**13 + 2 * C_NORM + 10**6
assert ROW_B == 231_621_817_432_320_726
assert ROW_C == 25_504_168_462_244_083_316
assert ROW_D == 13_052_152_879_683_011_412
assert N_MAX == 38_788_063_159_360_416_516
assert nops[45] == 862_296_992_680_049_804
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))

# 3. Exact 80-digit outward-rounded log2 & Schwartz-Zippel p_succ checks
getcontext().prec = 80
SLAB_D = 1 << SLAB_BITS
FOOTPRINT = 4 * 32 * N1 + SLAB_D + (1 << 21)
assert FOOTPRINT == 30_522_442_789_158_912
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
delta_inv = Decimal((1 << 32) * M_DEG * N1 + 2 * M_DEG) / Decimal(P)
p_succ_lo = Decimal("0.3931") - Decimal("0.001") - (Decimal(2) ** -64) - delta_inv
assert t_raw < Decimal("56.02054") and Decimal("56.02054") - t_raw > Decimal("0.0008")
assert m_raw < Decimal("54.76158") and Decimal("54.76158") - m_raw > Decimal("0.0008")
assert delta_inv < (Decimal(2) ** -126)
# Note: exact q=(p-1)/(2p) > 1/2 - 1/(2p) differs from 1/2 by factor < (1-1/p)^-512 < 1 + 2^-244, absorbed by >2^-239 headroom!
assert sum(math.comb(512, k) for k in range(63)) * (1 << 242) < (1 << 512)
p_succ_lo = p_succ_lo - (Decimal(2) ** -55) - (Decimal(2) ** -240)
assert p_succ_lo > Decimal("0.39209") >= Decimal("0.39")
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
assert ac.low_ext == 0 and ac.high_ext == 0 and ac.peak == 4 * B_N1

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
assert ad.low_ext == 0 and ad.high_ext == 0 and ad.peak < ac.peak and ad.events == 196_604
subtree_pk = sum(7 * 32 * (1 << j) for j in range(8, J_BASE + 1)) + 2 * 32 * (1 << 8) + 16 * 32 * 128
assert SLAB_D >= subtree_pk + 3 * 1024 * M_ACT_X * 32 + (M_ACT_X + M_ACT_G + H_SUB) * 32

# 5. Kernel Check #1: Fused r3-ob64 (192-pt Good-Thomas 3x64, exact 2,467 ops)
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

# 5b. Kernel Check #1b: DIF layer-0 zero-input 64-pt pruning (exact 449 ops, 513 - 449 = 64 = 1.0 ops/word)
def dif64_pruned_l0(vec32):
    a = list(vec32) + [0] * 32
    ops = 0
    wl0 = w64
    w = 1
    for k in range(32):
        u = a[k]
        if k == 0: a[k], a[k + 32] = u, u
        else: a[k], a[k + 32] = u, (u * w) % P; ops += 1
        w = (w * wl0) % P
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
got_p0, o_p0 = dif64_pruned_l0(x192[:32])
ref_p0, o_full = dft64_counted(x192[:32] + [0] * 32)
assert got_p0 == ref_p0 and o_full == 513 and o_p0 == 449 and o_full - o_p0 == 64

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

# 9. Kernel Check #5: Port A 5/8 Pure Power-of-2 Multi-Pass V^T D V Truncated FFT
#    (3x3 decoupled Vandermonde annihilator + full-Lx Pass 0 k_io=3 separating all 8 cosets before store)
K_t, Lx_t, Q_t, S_t, Mt_t = 20, 64, 8, 8, 40
assert (P - 1) % Lx_t == 0 and Lx_t == Q_t * S_t and Mt_t == 5 * S_t and Mt_t >= 2 * K_t - 1 and K_t <= Lx_t // 2
w64_t = prim_root_fp(Lx_t); w8_t = pow(w64_t, S_t, P)
t_ker = {d: (10007*(d + 50)**2 + 313*(d + 50) + 19) % P for d in range(-(K_t - 1), K_t)}
x_in = [(8887*i*i + 1234*i + 77) % P for i in range(K_t)]
y_t_ref = [sum(t_ker[j - i] * x_in[i] for i in range(K_t)) % P for j in range(K_t)]
h_tgt = [t_ker[r - (K_t - 1)] for r in range(2*K_t - 1)] + [0] * (Mt_t - (2*K_t - 1))
# Online 3x3 decoupled Vandermonde solve (single V_ij = w8^(-(5+i)(5+j)) across all S_t=8 offsets)
dr_q = [5, 6, 7]
V_mat = [[pow(w8_t, (Q_t - (a * b) % Q_t) % Q_t, P) for b in dr_q] + [1 if i == j else 0 for j in range(3)] for i, a in enumerate(dr_q)]
for col in range(3):
    piv = next(r for r in range(col, 3) if V_mat[r][col] != 0)
    V_mat[col], V_mat[piv] = V_mat[piv], V_mat[col]
    iv = inv_mod(V_mat[col][col]); V_mat[col] = [(v * iv) % P for v in V_mat[col]]
    for r in range(3):
        if r != col: f = V_mat[r][col]; V_mat[r] = [(V_mat[r][c] - f * V_mat[col][c]) % P for c in range(6)]
V_inv = [row[3:] for row in V_mat]
c_full = list(h_tgt) + [0] * (Lx_t - Mt_t)
for s in range(S_t):
    rhs_s = [(-sum(h_tgt[s + b * S_t] * pow(w8_t, (Q_t - (a * b) % Q_t) % Q_t, P) for b in range(5))) % P for a in dr_q]
    sol_s = [sum(V_inv[i][j] * rhs_s[j] for j in range(3)) % P for i in range(3)]
    for i, b in enumerate(dr_q): c_full[s + b * S_t] = sol_s[i]
inv_Lx_t = inv_mod(Lx_t); D_w = {}
for k in range(Lx_t):
    val = (sum(c_full[r] * pow(w64_t, (Lx_t - (k*r) % Lx_t) % Lx_t, P) for r in range(Lx_t)) * inv_Lx_t) % P
    if k % Q_t in dr_q: assert val == 0
    else: D_w[k] = val
# Explicit multi-pass execution: Pass 0 full Lx_t=64 3-layer DIF (k_io=3) -> store ONLY 5 active cosets -> 3-layer sub-DFT -> D -> 3-layer sub-DIT -> Pass 0 transpose
x_pad = [x_in[K_t - 1 - i] for i in range(K_t)] + [0] * (Lx_t - K_t)
# Pass 0: top 3 DIF layers on full Lx_t=64 (produces 8 cosets of length S_t=8, coset c = bitrev3(idx))
p0 = list(x_pad)
for layer in range(3):
    stride = Lx_t >> (layer + 1); step = stride << 1
    wl = pow(w64_t, 1 << layer, P)
    for base in range(0, Lx_t, step):
        w = 1
        for i in range(stride):
            u, v = p0[base + i], p0[base + i + stride]
            p0[base + i], p0[base + i + stride] = (u + v) % P, ((u - v) * w) % P
            w = (w * wl) % P
br3 = [int(f"{c:03b}"[::-1], 2) for c in range(8)]
active_cosets = {c: list(p0[br3[c] * S_t : (br3[c] + 1) * S_t]) for c in range(5)}
# Sub-DFTs + D + Sub-DITs strictly on the 5 active cosets (cosets 5,6,7 never stored or touched!)
p0_back = [0] * Lx_t
for c in range(5):
    sub = active_cosets[c]
    sub_hat = [sum(sub[j] * pow(w8_t, (m * j) % S_t, P) for j in range(S_t)) % P for m in range(S_t)]
    sub_d = [(sub_hat[m] * D_w[c + Q_t * m]) % P for m in range(S_t)]
    sub_out = [sum(sub_d[m] * pow(w8_t, (m * j) % S_t, P) for m in range(S_t)) % P for j in range(S_t)]
    p0_back[br3[c] * S_t : (br3[c] + 1) * S_t] = sub_out
# Pass 0 Transpose: bottom 3 DIT layers on full Lx_t=64 (cosets 5,6,7 zero-initialized in registers)
for layer in (2, 1, 0):
    stride = Lx_t >> (layer + 1); step = stride << 1
    wl = pow(w64_t, 1 << layer, P)
    for base in range(0, Lx_t, step):
        w = 1
        for i in range(stride):
            u, v = p0_back[base + i], (p0_back[base + i + stride] * w) % P
            p0_back[base + i], p0_back[base + i + stride] = (u + v) % P, (u - v) % P
            w = (w * wl) % P
assert p0_back[:K_t] == y_t_ref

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


# Kernel Check #8 (R6c): Unconditional nonvanishing of g_c^(k)(y) as a polynomial in c (independent of y)
def pmul_c(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for ii, a in enumerate(u):
        if a:
            for jj, b in enumerate(v): o[ii + jj] = (o[ii + jj] + a * b) % P
    return o
def ppow_c(base, e):
    r = [1]; b = base[:]
    while e:
        if e & 1: r = pmul_c(r, b)
        e >>= 1
        if e: b = pmul_c(b, b)
    return r
def padd_c(u, v):
    n = max(len(u), len(v)); o = [0] * n
    for ii, a in enumerate(u): o[ii] = (o[ii] + a) % P
    for ii, b in enumerate(v): o[ii] = (o[ii] + b) % P
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o
def eval_gc_poly_c(coeffs_F, t_val):
    # exact g_c(t) in F_p[c]: ((F(c+s)-F(c-s))/(2s)) evaluated symbolically at t=s^2
    res = [0]
    for deg_i, f_i in enumerate(coeffs_F):
        if deg_i == 0 or f_i == 0: continue
        # sum_{j=0}^{(deg_i-1)//2} C(deg_i, 2j+1) * c^(deg_i-2j-1) * t^j
        term = [0] * deg_i
        for jj in range((deg_i - 1) // 2 + 1):
            p_c = deg_i - 2 * jj - 1
            term[p_c] = (term[p_c] + f_i * math.comb(deg_i, 2 * jj + 1) * pow(t_val, jj, P)) % P
        res = padd_c(res, term)
    return res
F_toy = [17, 23, 31, 41, 53, 97]  # degree D=5 (m=2), f_D=97 != 0
D_toy, m_toy, fD_toy = 5, 2, 97
for y_toy in (0, 1, 1234567, P - 99):
    # g_c(0) leading term in c is D*f_D * c^(2m)
    g0 = eval_gc_poly_c(F_toy, 0)
    assert len(g0) - 1 == 2 * m_toy and g0[-1] == (D_toy * fD_toy) % P
    # 1 Graeffe step: g^(1)(y) = (-1)^m * g(sqrt(y)) * g(-sqrt(y)) using two arbitrary roots x, -x mod P
    x_toy = (y_toy + 777) % P
    gx = eval_gc_poly_c(F_toy, x_toy); gmx = eval_gc_poly_c(F_toy, (-x_toy) % P)
    g1 = pmul_c(gx, gmx)
    exp_lead = (pow(P - 1, m_toy, P) * pow(D_toy * fD_toy, 2, P)) % P
    assert len(g1) - 1 == 4 * m_toy and ((pow(P - 1, m_toy, P) * g1[-1]) % P) == exp_lead

assert next(j for j in range(8, J_MAX + 1) if ninfo[j][0] == "2D") == 43

# Check #9: Deterministic ABORT guard on abnormal Euclid quotient (deg(q) > 1) or deg(h) > 64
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
def _checked_euclid_guard(a, b, max_deg_h=64):
    ops = 0
    while b:
        if len(b) == 1 and b[0] == 0:
            break
        q, r = _poly_divmod_toy(a, b)
        ops += 1
        if (len(q) - 1) > 1:
            return "ABORT", ops
        a, b = b, r
    if (len(a) - 1) > max_deg_h:
        return "ABORT", ops
    return "OK", ops
# Abnormal pair: deg(a)=4, deg(b)=2 => deg(q)=2 > 1 MUST return ABORT in 1 step
abn_res, abn_ops = _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1])
assert abn_res == "ABORT" and abn_ops == 1
# Over-cap Stage E degree: deg(h)=65 > 64 MUST return ABORT in 0 steps
cap_res, cap_ops = _checked_euclid_guard([1] + [0]*64 + [1], [0])
assert cap_res == "ABORT" and cap_ops == 0
# Normal pair: deg(a)=2, deg(b)=1 => OK with ops <= deg(a)
ok_res, ok_ops = _checked_euclid_guard([2, 3, 1], [1, 1])
assert ok_res == "OK" and ok_ops <= 2
assert next(j for j in range(8, 43) if (P - 1) % ninfo[j][1] != 0) == 34
print(f"ALL CHECKS + 7 PALLAS KERNELS PASSED (r={R}): N_max={N_MAX:,}, t={t_raw:.7f}<56.02054, mem={m_raw:.7f}<54.76158, p_succ>0.39209")
```
