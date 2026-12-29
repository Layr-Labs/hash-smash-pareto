# Ordinary Collision Bound for Orchard Poseidon `r = 22` (`poseidon-orchard-r22-prefix-v1`)

**Target:** `poseidon-orchard-r22-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 22` partial rounds `4..25`).  
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(22) = 216 + 21 * 22 = 678`), projected by `hashsmash-orchard-tm-v1`.  
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 72.47936` (`N_max = 4,461,025,792,912,119,230,369,904` primitive operations; raw `log2(N_max / 678) = 72.4785083`, `+0.00085` bits margin)
- `memory_log2_bytes = 71.01500` (`footprint = 2,384,257,849,191,296,925,696` bytes; raw `log2(footprint) = 71.0140303`, `+0.00097` bits margin)
- `preprocessing_log2 = 20` (offline derivation of tiny fixed constants `<= 1,000,000` ops, charged inside `N_max`; ALL large transform twiddle tables, Rader tables, and `D_br` diagonals are materialized **online** and explicitly charged at `Row_SETUP_ONLINE = 10^13` ops inside `N_max`, Section 7.2)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39209` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `72.47936 + max(0, 71.01500 - 20) = 123.49436` (raw `time_log2` and `memory_log2_bytes` are submitted separately in `claim.json`).

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 22)`:

1. **Field:** Prime field $\mathbb{F}_p$ with Pallas modulus
   $$p = \texttt{0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001} \approx 2^{254}.$$
2. **Domain & Output:** Canonical 64-byte input encoding two field elements $(nk, \rho) \in [0, p)^2$ in 32-byte little-endian format (noncanonical encodings $\ge p$ are rejected). Initial state is $[nk, \rho, 2^{65}]$. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..25` (S-box $x^5$ on lane 0 only), and full rounds `60..63`, with pinned round constants and dense $3 \times 3$ MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of the final coordinate 0. An ordinary collision requires two distinct canonical pairs $(nk_1, \rho_1) \neq (nk_2, \rho_2)$ with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted at Runtime):**
   - $\gcd(5, p - 1) = 1$, so $x \mapsto x^5$ is a bijection on $\mathbb{F}_p$ with inverse $x \mapsto x^{d_5}$ where $d_5 = 5^{-1} \bmod (p - 1)$.
   - Exact 2-adicity of $p - 1$: **$2^{32} \parallel (p - 1)$** (specifically $(p - 1) \bmod 2^{32} = 0$ and $(p - 1) \bmod 2^{33} = 2^{32} \neq 0$). No real $\mathbb{F}_p$ transform ever uses $2^{33}$.
   - Smooth real divisors of $p - 1$: $3 \cdot 2^{32} \mid (p - 1)$ (and $463 \mid (p - 1)$).
   - Smooth divisors of $p + 1$: $2 \cdot 43 \cdot 257 \mid (p + 1)$ (specifically $(p + 1) \bmod 43 = 0$ and $(p + 1) \bmod 257 = 0$).
   - Smooth divisors of $p^2 - 1$: **$2^{33} \cdot 3 \cdot 43 \cdot 257 \mid (p^2 - 1)$**, enabling exact $1.0\times$-storage Real-to-Hermitian 1D transforms over $\mathbb{F}_{p^2} = \mathbb{F}_p[u]/(u^2 - 5)$ (since $5^{(p-1)/2} \equiv -1 \pmod p$) up to length $2^{33} \cdot 3 \cdot 43 \cdot 257 \approx 2^{48.02}$.
   - Normalization denominator: $C(22) = 216 + 21 \cdot 22 = 678$ primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let $U = (nk + c_{0,0})^5$, $V = (\rho + c_{0,1})^5$, and $C_0 = (2^{65} + c_{0,2})^5 \in \mathbb{F}_p$. Because $x \mapsto x^5$ is bijective on $\mathbb{F}_p$, $(U, V) \leftrightarrow (nk, \rho)$ is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms
$$L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}, \qquad j \in \{0, 1, 2\}.$$
The $2 \times 2$ determinant $M_{1,0} M_{2,1} - M_{2,0} M_{1,1} \neq 0 \pmod p$ defines a unique base point $(U_0, V_0)$ with $L_1(U_0, V_0) = L_2(U_0, V_0) = 0$. Setting the direction $(d_u, d_v) = (M_{0,1}, -M_{0,0})$ yields $L_0(U_0 + d_u \tau, V_0 + d_v \tau) = \kappa_0$ (constant in $\tau$), while $L_1 = \delta_1 \tau$ and $L_2 = \delta_2 \tau$ with $\delta_1, \delta_2 \neq 0 \pmod p$.

Applying the round-1 S-boxes yields $(\kappa_0^5, \delta_1^5 \tau^5, \delta_2^5 \tau^5)$. Substituting $W = \tau^5$ (bijective in $\tau$), the state after round-1 MDS is strictly affine in $W$:
$$S^{(1)}(W) = \mathbf{a} + W \cdot \mathbf{b} \in \mathbb{F}_p^3.$$
The map $\mu: \mathbb{F}_p \to [0, p)^2$ defined by $\tau = W^{d_5}$, $U = U_0 + d_u \tau$, $V = V_0 + d_v \tau$, $nk = U^{d_5} - c_{0,0}$, $\rho = V^{d_5} - c_{0,1}$ is injective: distinct $W_1 \neq W_2$ produce distinct canonical 64-byte messages $\mu(W_1) \neq \mu(W_2)$.

The remaining permutation consists of 2 full rounds (`2, 3`), $r = 22$ partial rounds (`4..25`), and 4 full rounds (`60..63`), totaling $2 + 22 + 4 = 28$ S-box layers. Thus the digest along the line is a univariate polynomial $F(W) \in \mathbb{F}_p[W]$ of degree at most $D = 5^{28} = 37,252,902,984,619,140,625$. Direct highest-power propagation on the deployed Orchard/Pallas constants confirms the leading coefficient is nonzero:
$$f_D = \texttt{0x1ebb04ce1fc6ef55e5bbc0c99a8fde1b23ccd0d8be2a3b2f068630c0a4f3f71} \neq 0 \pmod p.$$

### 2.2 Odd-Part Differencing

For a uniformly random centre $c \in \mathbb{F}_p$ drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of $F(c + s)$:
$$F(c + s) - F(c - s) = 2 s \cdot g_c(s^2), \qquad \deg(g_c) = m = \frac{D - 1}{2} = 18,626,451,492,309,570,312.$$
The leading coefficient of $g_c(t)$ is $f_D \neq 0$ (independent of $c$), so $\deg(g_c) = m$ identically for every $c \in \mathbb{F}_p$. Let $\tilde{g}_c(t) = f_D^{-1} g_c(t)$ be monic. Any root $S \in \mathbb{F}_p^*$ of $\tilde{g}_c(S) = 0$ that is a quadratic residue ($S = s^2$, $s \neq 0$) gives $W_1 = c + s \neq c - s = W_2$ with $F(W_1) = F(W_2)$, hence an exact ordinary collision $(\mu(W_1), \mu(W_2))$ on `poseidon-orchard-r22-prefix-v1`.

Because $S \in \mathbb{F}_p^*$ is a nonzero quadratic residue if and only if $S^{(p-1)/2} = 1$, the usable roots of $\tilde{g}_c$ are precisely the roots of
$$\gcd\big(\tilde{g}_c(t),\; t^{(p-1)/2} - 1\big).$$
Since $p - 1 = 2^{32} Q_{\text{odd}}$ with $Q_{\text{odd}} = (p - 1)/2^{32}$ odd (223 bits, popcount 46, 126 leading zeros after bit 222), $(p - 1)/2 = 2^{31} Q_{\text{odd}}$. Applying 31 Graeffe squaring steps produces the degree-$m$ monic polynomial $g^{(31)}(Y)$ whose roots are the $2^{31}$-th powers of the roots of $\tilde{g}_c$:
$$g^{(k+1)}(t^2) = (-1)^m g^{(k)}(t) g^{(k)}(-t), \qquad k = 0, \dots, 30.$$
Then $G(Y) = \gcd\big(g^{(31)}(Y),\; Y^{Q_{\text{odd}}} - 1 \bmod g^{(31)}(Y)\big)$ is strictly square-free (since $p \nmid Q_{\text{odd}}$) and splits completely over $\mathbb{F}_p^*$ with $1 \le \deg(G) \le k(c)$ whenever $\tilde{g}_c$ has $k(c) \ge 1$ nonzero quadratic-residue roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on an explicit 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes counted inside memory footprint -- identical to accepted Orchard Poseidon entries):
- **Unit charges (weight 1 each, divided once by $C(22) = 678$ at the end):** canonical $\mathbb{F}_p$ addition, subtraction, multiplication; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw.
- **No unit-cost inversion or exponentiation:** every $x^5$ costs 3 $\mathbb{F}_p$ multiplications; batch inversion uses Montgomery's trick (`3` MULs per element plus one scalar Fermat inversion); offline derivation of tiny fixed constants (`p, beta, w_192, w_257, g_257, w_43, g_43, eta, xi, 401-op L(W)` literals, fixed `19x19` Vandermonde inverse `V^{-1}`, `<= 1,000,000` ops, `preprocessing_log2 = 20`) and **online** materialization of ALL large tables and `D_br` diagonals (`Row_SETUP_ONLINE = 10^{13}` ops, Section 7.2) are explicitly summed into `N_max`.
- **Memory (`memory_log2_bytes`):** Total bytes equal peak live two-ended pool extent (`max(Stage C, Stage D)`) plus static working slab (`slab_D = 2^56` B, covering all small recursion subtrees `j <= 45`, twiddle/Rader tables, and Stage C `VCNT` tiles) plus conservative code/register/constant allocation (`2 MiB = 2,097,152` B).
- **Register-resident radix-2 pass costs** (for $2^k$ elements across `cnt` parallel positions, $k \le 7$, fitting in $2^k + (2^k - 1) \le 255 \le 256$ field registers when all $2^k - 1$ distinct twiddles for the block are held live in registers across the `cnt` loop):
  - All widths $k \in \{1, \dots, 7\}$ follow the **single uniform conservative setup rule** $\text{OB\_CONST}[k] = 2(2^k - 1) + 15$ (charging `2` ops per distinct twiddle for load+register/address setup plus `15` control ops), with $\text{OB\_PER\_POS}[k] = 2 \cdot 2^k + 3k \cdot 2^{k-1}$ (`k = 7`: `1,600`, `269`; `k = 6`: `704`, `141`; `k = 5`: `304`, `77`; `k = 4`: `128`, `45`; `k = 3`: `52`, `29`; `k = 2`: `20`, `21`; `k = 1`: `7`, `17`; note `ob1` has `2 + 2 + 3 = 7` ops/pos). Every $k \le 7$ holds $2^k$ data words plus $2^k - 1$ twiddles inside $255 \le 256$ field registers.
  - Loop control over `cnt` positions (unrolled by 8): $F(\text{cnt}) = 1 + 3\lfloor \text{cnt}/8 \rfloor + 2 + 3(\text{cnt} \bmod 8) + 2$.
  - Per-block call cost (explicitly charging twiddle setup, register loads, and control):
    $$\texttt{col\_pass\_ops}(k, n_{\text{blk}}, \text{cnt}) = n_{\text{blk}} \cdot \big((2 \cdot 2^k + 6) + \text{OB\_CONST}[k] + \text{OB\_PER\_POS}[k] \cdot \text{cnt} + F(\text{cnt}) + 3\big) + 2.$$
  - **Derived `2.20` pass-overhead constant for `pow2_c` / `r3p2_c`:** Dividing `col_pass_ops` by total processed words $n_{\text{blk}} \cdot 2^k \cdot \text{cnt}$ and subtracting the pure butterfly arithmetic $1.5k$ leaves exact per-word pass overhead:
    $$\Delta(k, \text{cnt}) = 2.0 + \frac{F(\text{cnt})}{2^k \cdot \text{cnt}} + \frac{2 \cdot 2^k + 9 + \text{OB\_CONST}[k]}{2^k \cdot \text{cnt}} + \frac{2}{n_{\text{blk}} \cdot 2^k \cdot \text{cnt}}.$$
    For wide passes ($n_{\text{blk}} \gg 1$, $\text{cnt} \ge 32$): `k=7`: $\Delta(7, 32) = 2.13452$, $\Delta(7, 1024) = 2.00704$; `k=6`: $\Delta(6, 32) = 2.14404$, $\Delta(6, 1024) = 2.01018$; `k=5`: $\Delta(5, 32) = 2.16309$, $\Delta(5, 1024) = 2.01645$ (at $n_{\text{blk}} = 1$: `2.13501`, `2.00706`; `2.14502`, `2.01021`; `2.16504`, `2.01651`). For narrow 1D passes (`cnt < 32`), the ledger does NOT assume `2.20`; instead it charges `max(2.20 * ceil(a/7), honest_perword(a, cnt) - 1.5*a)` using exact DP `col_pass_ops` at explicit legal batch widths (`cnt = 2` for Stage D 1D `j = 8..42` pairing independent `M1^{-1}`/`(a_lo,b_lo)`/`mat_mul` operands; `cnt = 1` strictly sequential for C2N Newton `k <= 42` and 1D outer chunks; `cnt = min(B, 1024)` / `min(n2, 1024)` = `1024` for 2D `j = 43..62`).

---

## 4. Stage B: `401`-Op Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`160 ADD + 241 MUL = 401` Canonical $\mathbb{F}_p$ Ops)

Using the sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021), we push all partial-round lane-1 and lane-2 round constants forward into round 60, and factor each partial round's linear matrix backwards from round 25 down to round 4 as $M_{\text{curr}} = M_{\text{sparse}}^{(k)} \cdot \text{diag}(1, \hat{M}_k)$, where $\hat{M}_k$ commutes backwards past the lane-0 S-box and absorbs into the preceding MDS matrix. Next, we propagate diagonal lane scales $(s_{0,k}, s_1, s_2)$ so that:
1. In every partial round $k \in \{0, \dots, 21\}$, the S-box output coefficient in lane 0 equals $1$ (removing 22 MULs), and at $k = 0$ both $w_{0,0}' = w_{1,0}' = 1$ (removing 2 MULs).
2. In round 2, the affine line slopes $b_j$ are absorbed into the round-2 MDS columns (removing 3 MULs).
3. In full rounds `2, 60, 61, 62`, column-0 row scales are absorbed into the subsequent round constants and MDS columns (removing 12 MULs).
4. In round 63, only row 0 of the MDS is computed, scaled by `OUTSCALE = M_63_s[0][0]` (`0x2165ba4e11e6586ea06fce9ad413412c1e0e01715438b46cc47b3443291e9591`), removing 11 MULs + 4 ADDs; `OUTSCALE / (2 f_D)` is folded directly into Stage B's evaluation scaling.

The resulting straight-line program `L(W)` executes **exact `160 ADD + 241 MUL = 401` canonical $\mathbb{F}_p$ operations** (self-consistency checked against the pinned `halo2_poseidon 0.2.0` constants in `experiments/exp_r22_probe.py:ref_digest_int`, verified `8/8` bit-exact against `verifier/poseidon.py:digest(..., 22)` locally, and checked against the real module by the organizer harness).

### 4.2 Stage B Evaluation Domain & Exact Cost

Let $H \subset \mathbb{F}_p^*$ be the subgroup of order $h = 3 \cdot 2^{32} = 12,884,901,888$ (valid since $(p - 1) \bmod h = 0$) and $H' = H^2$ the subgroup of quadratic residues of order $h' = 3 \cdot 2^{31} = 6,442,450,944$. Set
$$K = \left\lceil \frac{m + 1}{h} \right\rceil = 1,445,602,897, \qquad n_1 = K \cdot h = (2K) \cdot h' = 18,626,451,496,853,569,536.$$
Every point $x = c_i^2 (\eta^2)^j$ on the $2K$ cosets of $H'$ (domain $O_1'$, size $n_1$) has an explicit square root $s = c_i \eta^j \in \mathbb{F}_p^*$ updated in 1 MUL (`s <- s * eta`, `s_inv <- s_inv * eta_inv`). Evaluating $\tilde{g}_c(s^2) = \frac{\text{OUTSCALE}}{2 f_D} \cdot s^{-1} (L(c + s) - L(c - s))$ at all $n_1$ points charges `401 + 29 = 430` ops per `L` call (`868` ops/point including `s`/`s_inv` updates, subtraction, multiply, store), followed by one Graeffe-domain extension `EXT_GR` to populate $O_2'$ and a `2 * n1` margin:
$$\text{Row B} = 868 \cdot n_1 + \text{EXT\_GR} + 2 n_1 = \mathbf{22,859,821,904,907,978,451,618}\text{ ops}.$$

---

## 5. Stage C: Value-Domain Montgomery Exponentiation with Port A Fused Kernels

Stage C computes $R(Y) = Y^{Q_{\text{odd}}} \bmod g^{(31)}(Y)$ in three phases:
1. **31 Value-Domain Graeffe Steps:** On $2K$ cosets of $H'$, each step computes $g^{(k+1)}(x^2) = (-1)^m g^{(k)}(x) g^{(k)}(-x)$ pointwise (`6 * n1` ops) and runs one length-$2K$ Toeplitz extension `EXT_GR` (`L_{2x} = 3 \cdot 2^{31}`), followed by interpolation of $g^{(31)}$ to $O_1$.
2. **Step-1-First Chunked C2N Newton (`VSHIFT = 2`, $v = 2^{62}$):** Before allocating `R_O1`/`R_O2`, we compute the Montgomery start residue $R_0 = Y^{2^{62}} M_1(Y) \bmod g^{(31)}(Y)$ via Newton reciprocal $\text{rev}(g^{(31)})^{-1} \bmod t^{2^{62}}$ (geometric sum of degree-$2^k$ multiplications for $k = 10 \dots 62$ using exact zero-truncation 1D/2D transforms), one quotient product of length $2^{63}$, one extension `EXT_SQ`, and Montgomery batch inversion of $G_{O_1}$ (`6 * n1` ops). This absorbs the first 62 of the 126 leading zeros of $Q_{\text{odd}}$ (leaving `160` loop steps: `115` bit-0 and `45` bit-1) while peaking at `<= 2.0 * n1` bytes.
3. **160 Value-Domain Montgomery Squaring Steps + Exit:** Each step computes $q_{O_1} = -R_{O_1}^2 \cdot G_{\text{inv}, O_1}$, extends $q: O_1 \to O_2$ (`EXT_SQ`), updates $R_{O_2} \leftarrow (R_{O_2}^2 + q_{O_2} G_{O_2}) \cdot M_1^{-1}(O_2)$ (multiplying by $Y$ on the 45 bit-1 steps), and extends $R_{\text{new}}: O_2 \to O_1$ (`EXT_SQ`). Exit executes `Mont(A, 1)` (`1` extension) and interpolates both $R$ and $g^{(31)}$ to coefficient form for Stage D.

### 5.1 Port A Kernel Upgrades (All Strictly Inside `256`-Field-Register File, Bit-Exact Verified)

1. **Fused Inner `r3-ob64` Transform + `1024`-Coset Batched Middle Passes (`<= 255 <= 256` field registers):**
   - **Leaf `r3-ob64` (`226 <= 256` field registers, exact `2,467` ops per `192`-pt block):** For inner transforms of length $h = 3 \cdot 2^{32}$ (and $h' = 3 \cdot 2^{31}$), we fuse the Good-Thomas radix-3 pass directly with the leaf 6-layer radix-2 pass (`BOT6`) in a `192`-element register tile (`192` data + `34` twiddle/radix-3 constants = `226 <= 256` field registers). In each of the three `64`-point leaf DFTs, all $32 + 16 + 8 + 4 + 2 + 1 = 63$ butterflies with twiddle $w = 1$ omit the trivial multiplication (`2` ops instead of `3` ops, saving `189` MULs per `192`-point block). Exact per-block count: `192 loads + 192 stores + 512 (64 radix-3) + 1,539 (3 * 513 leaf 64-pt) + 32 ctrl = 2,467` ops (verified bit-exact over Pallas in Appendix A).
   - **Explicit `1024`-Coset Batched Middle Passes (`255 <= 256` field registers):** The remaining 26 layers (`a = 32`) split as `7 + 7 + 6 + 6` (4 passes; 5 total passes instead of 6), and 25 layers (`a = 31`) split as `7 + 6 + 6 + 6`. To pay every twiddle load and setup honestly without spilling registers, we batch `cnt = 1024` cosets at a time (plus one final remainder batch `n_cos mod 1024`): for each $2^k$-point block ($k \le 7$), all $2^k - 1 \le 127$ distinct block twiddles are loaded once and held in registers alongside the $2^k \le 128$ data elements (`128 data + 127 twiddles = 255 <= 256` field registers), charging the full `col_pass_ops(k, 3 * ((1 << a) >> k), 1024)` for each batch (zero uncharged twiddle loads). This gives `INNER_F_TOT = 1,115,415,197,656,535,866,992` ops across all $K$ cosets (`INNER_H_TOT = 1,087,533,927,071,828,032,736` across all $2K$ cosets).
2. **Outer `173/192` Good-Thomas $V^T D V$ Truncated FFT with Fused `pruned-r3-ob64` and `ob128m`:**
   - For squaring `geo_ext`, $2K - 1 = 2,891,205,797 \le 173 \cdot 2^{24} = 2,902,458,368$ inside $L_x = 3 \cdot 2^{30} = 192 \cdot 2^{24}$, dropping the `19` cosets $k \bmod 192 \in \{173, \dots, 191\}$ (`19/192 = 9.90%` of frequencies) via $V^T D V$ with scale $1/L_x$ absorbed directly into the **online-materialized** diagonal $D_{\text{br}}$ (Section 7.2; exact 19-coset decoupled $19 \times 19$ Vandermonde annihilator verified bit-exact over Pallas in Appendix A #11).
   - For Graeffe `x_conv`, $4K - 1 = 5,782,411,599 \le 173 \cdot 2^{25} = 5,804,916,736$ inside $L_{2x} = 3 \cdot 2^{31}$.
   - **Fused input/output + DIF Layer-0 zero-input pruning:** Because $K / 3 = 481,867,633 < 2^{29} = 536,870,912$, the upper half of every $2^{30}$ radix-2 row is identically zero on input (and discarded on transpose output). Fusing radix-3 with the top `6` layers (`pruned-r3-ob64`, `k_io = 6`, `192` data + `18` running-twiddle regs = `210 <= 256` field regs) for both squaring and Graeffe resolves all `Q = 192` cosets at 100% full `L_x` / `L_{2x}` before discarding `19/192` unused cosets, handles Layer 0 at `0.5` MUL/pt (`(u, 0) -> (u, u*w)`), and charges `io_p = 7*K_in + L_x/2 + 1.5*(k_io - 1)*L_x + 2*M_act` per position PLUS explicit per-block twiddle setup `io_setup = (L_x / (3*2^k_io)) * (2*3*2^k_io + 6 + 3*OB_CONST[k_io] + F(VCNT) + 3) + 2` on both forward and transpose passes.
   - **Fused center pass `ob128m` with streamed `D_br` (`192 <= 256` field registers, exact `3,200` ops/block/pos):** Fuses the final `7` forward DIF layers, diagonal multiplication by scale-absorbed $D_{\text{br}}$, and initial `7` transpose DIT layers into one in-register `128`-element pass. Rather than pinning all `128` diagonal entries in registers alongside `128` data elements and `63` shared 7-layer twiddles (which would require `319 > 256` field registers), `D_br[i]` is streamed from RAM into `1` temporary register inside the `VCNT = 3,072` loop (`128 data + 63 twiddles + 1 D temp = 192 <= 256` field registers) and explicitly charged `+128` RAM loads per position:
     `128 data loads + 128 D_br loads + 128 stores + 1,344 fwd + 128 D-mul + 1,344 trans = 3,200` ops/block/pos (verified bit-exact over Pallas in Appendix A). The remaining `17` (`geo_ext`) / `18` (`x_conv`) middle layers execute as exact `col_pass_ops` splits `(6, 6, 5)` / `(6, 6, 6)` (`6 + 17 + 7 = 30` layers via `(6,6,5)` for `geo_ext`, `6 + 18 + 7 = 31` layers via `(6,6,6)` for `x_conv`).
   - Exact outer counts: `GEO_EXT = 4,367,996,137,925,247,899,764` ops (`4.37e21`), `X_CONV = 4,479,741,248,501,716,889,826` ops (`4.48e21`), giving `EXT_SQ = 6,598,826,533,238,319,633,748` and `EXT_GR = 6,654,809,102,645,372,955,298`.

Summing all four Stage C components yields:
- `C_GRAEFFE` (`31` steps + `g^(31)` interp) = `213,063,046,427,040,485,364,808`
- `C_STEP1_C2N` (first-principles zero-truncation Newton + `q` + `EXT_SQ` + batch inv, `cnt=1` for 1D `k<=42`) = `30,479,453,410,519,258,810,796`
- `C_LOOP` (`115` bit-0 + `45` bit-1 squarings) = `2,149,063,658,144,937,957,566,720`
- `C_EXIT` (`Mont(A, 1)` + 2 final interpolations) = `17,751,913,719,370,422,862,620`
- **Total `Row C`** = **`2,410,358,071,701,868,124,604,944`** ops (`2,410.36e21`).

---

## 6. Stage D: Zero-Truncation Hybrid 1D Real-to-Hermitian (`j = 8..42`) + Exact-Fit 2D (`j = 43..62`) Half-GCD

Stage D computes $G(Y) = \gcd(g^{(31)}(Y), R(Y) - 1)$ via Moller's half-GCD recursion `node(j)` for $j = 8 \dots 62$ inside an exact 34-step outer window-shifted loop. **Zero truncated-FFT discount is assumed anywhere in Stage D or C2N Newton:** every 1D and 2D forward and inverse transform runs at its full unpruned smooth length (`pad_ratio >= 1.0000x`).

### 6.1 Exact Half-GCD Degree Identity & `O(n)` Boundary Peeling (`Nr1 = 3n/4`, `Nr2 = n/2`)

For a degree-$n$ node ($n = 2^j$), split $a = a_{\text{hi}} t^{n/2} + a_{\text{lo}}$ and $b = b_{\text{hi}} t^{n/2} + b_{\text{lo}}$ with $\deg(a_{\text{lo}}, b_{\text{lo}}) < n/2$. Child 1 (`node(j-1)`) returns both $M_1$ ($\deg(M_1) \le n/4$) and $(c_{\text{hi}}, d_{\text{hi}}) = M_1^{-1}(a_{\text{hi}}, b_{\text{hi}})$. Thus
$$M_1^{-1} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} c_{\text{hi}} \\ d_{\text{hi}} \end{pmatrix} t^{n/2} + M_1^{-1} \begin{pmatrix} a_{\text{lo}} \\ b_{\text{lo}} \end{pmatrix},$$
whose multiplication term has degree $\le n/4 + (n/2 - 1) = 3n/4 - 1$ (at most `<= 2` boundary terms at degrees $3n/4, 3n/4+1$ if a boundary step yields $\deg(M_1) \le n/4 + 1$). Child 2 (`node(j-1)`) returns $M_2$ ($\deg(M_2) \le n/4$), and `mat_mul` computes $M_1 M_2$ of degree $\le n/2$ (at most `<= 2` boundary terms at degrees $n/2, n/2+1, n/2+2$).

**Exact `O(n)` Boundary Peeling / Cyclic Wrap Unpeeling (Eliminating Power-of-2 Length Doubling):**
To avoid jumping from length $3n/4 + 2$ to a $1.5\times$-larger smooth length (or $n/2 + 2$ to $2\times$), we peel the top $\le 2$ boundary coefficients of `apply_inv` and `mat_mul` directly so the cyclic/2D transform executes at exact lengths
$$N_{R1} = 3 \cdot 2^{j-2}, \qquad N_{R2} = 2^{j-1}.$$
Specifically, for any polynomial product $A(t) B(t)$ whose degree exceeds $N_R - 1$ by at most $\delta \le 2$ terms, write $A(t) = \tilde{A}(t) + A_{\text{top}}(t)$ and $B(t) = \tilde{B}(t) + B_{\text{top}}(t)$ with $\deg(\tilde{A}\tilde{B}) < N_R$, OR compute the exact cyclic product $W(t) = A(t) B(t) \bmod (t^{N_R} - 1)$ (in 2D, every input block has degree $< B$ so inner products mod $(X^{2B} - 1)$ have zero wrap) and directly evaluate the $\le 3$ top coefficients $c_{N_R}, \dots, c_{N_R + \delta}$ in $O(1)$ field ops and subtract them from $W_0, \dots, W_\delta$ (verified bit-exact over real 255-bit Pallas in Appendix A). Even under full linear peeling of top $\le 2$ coefficients, the work is $O(n)$, conservatively charged via `+22 * Nr1` in `apply_inv`, `+26 * Nr2` in `mat_mul`, `+28 * n` per node, and `+24 * 2^{w_j}` per outer chunk (`+16 * n` total linear margin above recombination).

### 6.2 1D Real-to-Hermitian Nodes (`j = 8 .. 42`, `1.0x` Storage, Exact 1D Child Reuse)

For $j = 8 \dots 42$, every transform runs at full unpruned smooth 1D length $N_f \mid (p^2 - 1)$ using $\{2^a, 3, 43, 257\}$ (asserted `(P^2 - 1) % Nf == 0` and `Nf >= Nn`, zero truncation):
- **$j = 8 \dots 33$:** Purely real $\mathbb{F}_p$ power-of-2 NTT with leaf `BOT7` $w = 1$ MUL elimination and explicit `cnt = 2` batched `col_pass_ops` (`max(2.20 ceil(a/7), honest_perword(a, 2) - 1.5a)` ops/word; four explicit simultaneous same-length batch groups inside each node with zero cross-sibling batching: `apply_inv` forwards have pool size `m1m + 2 >= 5` (`m1m in {3, 4}`), `apply_inv` inverses have pool size `2`, `mat_mul` forwards have pool size `m1r + m2r >= 4`, and `mat_mul` inverses have pool size `4`; thus `cnt = 2` is a strict lower bound on every group). First Hermitian 1D selection occurs at `j = 34` (`Nf = 2^33`).
- **$j = 34 \dots 42$:** 1D Real-to-Hermitian over $\mathbb{F}_{p^2} = \mathbb{F}_p[u]/(u^2 - 5)$ using $2^{33}$, $3$, $43$, and $257$ (explicit `cnt = 2` batched `col_pass_ops` via `max(2.20 ceil(a/7), honest_perword(a, 2) - 1.5a)`). Because $q \mid (p + 1)$ implies $\omega_q^p = \omega_q^{-1} = \overline{\omega_q}$ while real roots $\omega_r \in \mathbb{F}_p^*$ satisfy $\omega_r^p = \omega_r$, Frobenius conjugation acts solely by $k_h \mapsto -k_h \pmod{N_h}$, giving **exact `1.0x` real storage** ($N_r$ real bins plus $N_r(N_h - 1)/2$ conjugate pairs = $N_f$ $\mathbb{F}_p$ words).
  - **Real-to-Hermitian & Parity-Separated Rader-$q$ ($q \in \{43, 257\}$):** Writing $M = (q-1)/2$, the kernel $c_r = \text{Re}(\omega_q^{g^r})$ is even ($c_{r+M} = c_r$) and $s_r = \text{Im}(\omega_q^{g^r})$ is odd ($s_{r+M} = -s_r$). Thus a length-$q$ real transform reduces to one length-$M$ real cyclic convolution and one length-$M$ real negacyclic convolution (`q=257`: two length-128 real NTTs, `30.0` ops/word; `q=43`: `M=21 = 3*7` exact PFA, `25.5` ops/word; verified bit-exact over Pallas in Appendix A).
  - **100% Exact 1D Cross-Level Child Reuse:** Whenever $N_{\text{child}} \mid N_{\text{parent}}$ with ratio $k \in \{2, 3, 4\}$, the sub-grid bins $k \cdot r$ of the parent 1D spectrum equal the child's 1D spectrum identically (verified bit-exact for $258 \to 516$ over Pallas in Appendix A).

### 6.3 Exact-Fit Purely-Real 2D Nodes (`j = 43 .. 62`) & Hard C1 Guard (`r1_in_reuse_max_j == 0`)

For every $j = 43 \dots 62$, boundary peeling yields exact `1.0000x` pad ratio in purely real $\mathbb{F}_p$ 2D form with:
$$B = 2^{j - 33}, \qquad n_{2,1} = 3 \cdot 2^{31} \mid (p - 1), \qquad n_{2,2} = 2^{32} \mid (p - 1), \qquad 2B = 2^{j - 32} \mid (p - 1),$$
so **$n_{2,1} B = 3 \cdot 2^{j-2} = N_{R1}$** and **$n_{2,2} B = 2^{j-1} = N_{R2}$** identically (zero padding waste and zero unverified truncation!). On every 2D call we assert `(P - 1) % n2 == 0` and `(P - 1) % (2 * B) == 0`:
1. **DIF Layer-0 zero-input inner pruning:** Each forward inner transform of length $2B$ has degree $< B$ (upper $B$ entries identically zero), saving `1.5` ops per word of $2B$ (`3.0` ops per word of $n_2 B$).
2. **Hard C1 Guard (`r1_in_reuse_max_j = 0`, Zero Cross-Level 2D Inner Reuse):** A child's inner product $P(X) = L(X) + X^B H(X) \bmod (X^{2B} - 1)$ has spectrum $\hat{P}_r = \hat{L}_r + (-1)^r \hat{H}_r$, whereas the parent needs the folded residue $F(X) = L(X) + y_k H(X)$ whose spectrum $\hat{F}_r = \hat{L}_r + y_k \hat{H}_r \neq \hat{P}_r$ for $y_k \neq \pm 1$ (explicitly verified as a negative counterexample in Appendix A). We enforce `r1_in_reuse_max_j = 0`: cross-level 2D child reuse is **strictly Case-B outer-only** (saving 50% of `outer_ops` only when $n_{2,\text{child}} \mid n_2$ and $j \le 60$, with an explicit `+8 * Np` 1-step CRT butterfly charge whenever $B \neq B_{\text{child}}$; all inner forward transforms are redone in full).
3. **50% Within-Node `m1_in_cached` at Identical $B$ (`j <= 60`):** Because $n_{2,1} = 3 \cdot 2^{31}$ and $n_{2,2} = 2^{32}$ share identical inner block size $B$ and satisfy $\gcd(n_{2,1}, n_{2,2}) = 2^{31} = n_{2,2} / 2$, exactly half of the outer evaluation points of $n_{2,2}$ (the $2^{31}$ even indices $2k$, where $(\omega_{n_{2,2}})^{2k} = (\omega_{n_{2,1}})^{3k}$) are ALREADY evaluated in `apply_inv` with their exact length-$2B$ inner spectra of $M_1$ (verified bit-exact over Pallas in Appendix A). Caching those $4 \cdot (N_{p2}/2) \cdot 2 = 2.0 \cdot 2^j$ words takes `2.0 * bj` bytes (`<< 4.5 * bj` reserved in `TwoEndedArena`), and `mat_mul` computes only the remaining half of $M_1$'s inner transforms plus outer transforms, conservatively priced at `min(4*f2 - s2, 2*f2 + 2*o2)` (`2*f2 + 2*o2`, i.e., charging the full `2*o2` outer cost for the uncached odd coset on top of `2*f2`).
4. **Exact 34-Step Outer Window-Shifted Loop (`dc -> dc - 2^{wj-1}` down to `2^45`):** Starting at `dc = m = 18,626,451,492,309,570,312`, each step takes `wj = 62` while `dc > 2^62` and `wj = floor(log2(dc))` once `dc <= 2^62`, executes `node(wj)` plus chunked zero-truncation 2D `apply_inv` on $L_{\text{lo}} = dc - 2^{w_j}$ in `nch = ceil(L_lo / 2^{wj-1})` chunks of exact transform length `2^{wj}` (`n2 = 2^32`, `B = 2^{wj-32}`, `1.0000x` exact fit), and advances `dc <- dc - 2^{wj-1}`. After exact `n_win = 34` windows, `dc = 20,830,342,353,672 <= 2^45 = 35,184,372,088,832`, finished by `2 * node(45) + 64 * m`.

Exact bottom-up integer recurrence (using exact `Fraction` rational arithmetic, zero binary floating-point rounding) gives `node(62) = 238,726,018,150,168,846,807,984` and:
$$\text{Row D} = \mathbf{2,027,807,899,185,343,126,311,986}\text{ ops}\quad (2,027.81 \times 10^{21}).$$

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G

- **Stage E (Finite Cantor-Zassenhaus Root Extraction of $G$):** Under `H-ONE`, $G(Y) = \gcd(g^{(31)}(Y), Y^{Q_{\text{odd}}} - 1)$ is monic, square-free, and splits completely over $\mathbb{F}_p^*$ with $1 \le d = \deg(G) \le 64$.
  - *Exact procedure & stopping rule:* Maintain a LIFO worklist of monic unsplit factors initialized with `[G]`. Whenever the popped factor $f$ has $\deg(f) = 1$ ($f(Y) = Y + f_0$), output root $-f_0$ (`1` inversion when normalizing `G`; `0` trials if $d = 1$). Whenever $d' = \deg(f) \ge 2$, run one split trial: draw uniform $a \in [0, p)$ via masked 255-bit draws (rejection-capped at `64` draws per trial; failure $< 2^{-64}$ per trial), compute $h(Y) = (Y + a)^{(p-1)/2} - 1 \bmod f(Y)$ via MSB-to-LSB binary square-and-multiply (`254` squarings and $\le 254$ multiplies mod $f$, since $(p-1)/2 < 2^{254}$), and compute $u(Y) = \gcd(f, h)$ by the Euclidean algorithm. If $1 \le \deg(u) < d'$, push $u$ and $f/u$ (computed by exact synthetic division); otherwise re-push $f$. Terminate when the worklist is empty (all $d$ roots extracted) or after a hard cap of **$T_{\max} = 512$ split trials** total (declaring failure $\neg E_{\text{CZ}}$).
  - *Exact worst-case cost:* Per trial, each schoolbook multiplication plus monic reduction mod $f$ ($d' \le 64$) costs $\le 5 (d')^2 \le 20,480$ ops, so $(Y + a)^{(p-1)/2} \bmod f$ costs $\le 508 \cdot 20,480 = 10,403,840$ ops; Euclidean GCD ($\le 64$ steps, $\le 1$ Fermat inversion of `<= 512` ops + `4 d'` ops/step) plus synthetic division costs $< 10^6$ ops. Total worst-case across `512` trials is $< 512 \cdot 1.2 \times 10^7 = 6.144 \times 10^9$ ops (plus $\le 512 \cdot 64 = 32,768$ coin draws), strictly covered by **`Row E = 10^{14}`** ops (`> 16,000x` headroom). Working memory is `< 64 * 16 * 32 = 32,768` B (`<< 2^{21}` B).
  - *Exact failure probability:* For any square-free completely split $f$ of degree $d' \ge 2$ and uniform $a \in \mathbb{F}_p$, any pair of distinct roots $r_1 \neq r_2$ satisfies $\chi(r_1 + a) \neq \chi(r_2 + a)$ with $\chi \in \{\pm 1\}$ on exactly $(p - 1)/2$ values of $a$ (since $\sum_{u \in \mathbb{F}_p} \chi(u(u + r_2 - r_1)) = -1$ gives $N_- = (p-1)/2$); separating $r_1$ and $r_2$ guarantees a nontrivial GCD, so every trial splits with probability $\ge (p - 1)/(2p) > 0.4999999$ independently of all prior trials. Completing all $\le d - 1 \le 63$ splits requires at least `63` successes in `512` trials, so $\epsilon_{\text{CZ}} \le \Pr[\text{Binomial}(512, (p-1)/(2p)) < 63] < 2^{-240}$ (verified by exact integer binomial sum in Appendix A). Including the `64`-draw rejection cap on $a$ across $\le 512$ trials adds $\epsilon_{\text{coin},E} \le 512 \cdot 2^{-64} = 2^{-55}$.
- **Stage F (Exact $2^{32}$-th Root Lift and Symmetric-Pair Scan):** Note carefully the variable relation from Section 2.2: a root $S$ of $g_c(S) = 0$ corresponds to **squared** offset $S = s^2$, so the collision offsets are $\pm s = \pm \sqrt{S}$ (NOT $\pm S$). After `31` Graeffe steps, a root $y \in \mathbb{F}_p^*$ of $G(Y) = 0$ satisfies $y = S^{2^{31}} = (s^2)^{2^{31}} = s^{2^{32}}$ and $y^{Q_{\text{odd}}} = 1$ (since $p - 1 = 2^{32} Q_{\text{odd}}$ with $Q_{\text{odd}}$ odd).
  - Compute $u_{32} = (2^{32})^{-1} \bmod Q_{\text{odd}}$ (`< 10^4` ops) and $s_0 = y^{u_{32}} \bmod p$ (`<= 512` ops). Because $y^{Q_{\text{odd}}} = 1$, we have $s_0^{2^{32}} = y^{2^{32} u_{32}} = y$, so $(s / s_0)^{2^{32}} = 1$. Since $2^{32} \parallel (p - 1)$, every $2^{32}$-th root of $y$ in $\mathbb{F}_p^*$ equals $s_j = s_0 \cdot \xi^j$ for some $j \in [0, 2^{32})$, where $\xi \in \mathbb{F}_p^*$ is a primitive $2^{32}$-th root of unity.
  - Because $s_{j + 2^{31}} = -s_j$ yields the exact same unordered pair $\{c + s_j, c - s_j\}$, Stage F scans **$j = 0, 1, \dots, 2^{31} - 1$**, updating $s_{j+1} = s_j \cdot \xi$ (`1` MUL) and testing `L(c + s_j) == L(c - s_j)` (**two** calls to the `401`-op scaled program `L`, charging `2 * 430 + 40 = 900` ops per lift including `s_j` update, compare, and loop control; verified algebraically over Pallas in Appendix A). Total cost is $\le 2^{31} \cdot 900 = 1.933 \times 10^{12}$ ops, strictly covered by **`Row F = 10^{13}`** ops (`> 5x` headroom).
- **Stage G & Tiny Offline Constants (`preprocessing_log2 = 20`):** Two full reference `verifier/poseidon.py:digest(..., 22)` checks (`2 * 678 = 1,356` ops), plus offline derivation capped at `1,000,000` ops (`preprocessing_log2 = 20`, `0` B advice) strictly for tiny scalar constants: $p, \beta = 5, d_5, \omega_{192}, \omega_{2^{32}}, \xi, \eta, \omega_{257}, g_{257}, \omega_{43}, g_{43}$, the `401`-op `L(W)` literals, and the single fixed `19 x 19` matrix inverse $V^{-1}$ below.

### 7.2 Online Materialization of Large Twiddle, Rader, and `D_br` Diagonal Tables (`Row_SETUP_ONLINE = 10^{13}` ops)

Zero large table is precomputed offline: all twiddle arrays, Rader tables, and both `D_br` diagonals are computed **online** at the start of execution from the tiny scalar constants above and charged in `Row_SETUP_ONLINE`:
1. **Twiddle & Rader Tables (`<= 10^{11}` ops):** Generate a single power-of-2 real $\mathbb{F}_p$ twiddle array of length $2^{32}$ by successive multiplication $w_{k} = w_{k-1} \cdot \omega_{2^{32}}$ (`1` MUL + `1` store per entry = `2 * 2^{32} = 8.59e9` ops; every shorter power-of-2 table reads it by constant stride), one Hermitian $\mathbb{F}_{p^2}$ twiddle array of length $2^{31}$ (`<= 6 * 2^{31} = 1.29e10` ops), and Rader-`257`/Rader-`43` tables (`< 10^5` ops). Total $< 2.2 \times 10^{10} < 10^{11}$ ops.
2. **Exact 19-Coset Decoupled Vandermonde Construction of `D_br` (`geo_ext` & `x_conv`):** For length $L_x = Q \cdot S$ ($Q = 192 = 3 \cdot 64$; $S = 2^{24}$ for `geo_ext`, $S = 2^{25}$ for `x_conv`), drop the `19` cosets $k \bmod 192 \in \{173, \dots, 191\}$ and place `19 * S` padding entries $c_{\text{pad}}$ at indices $r = s + b_r S$ ($b_r \in \{173, \dots, 191\}$, $0 \le s < S$), strictly disjoint from $h_{\text{tgt}}[0 \dots 2K-2]$ because $2K - 1 \le 173 \cdot S$. For every offset $s \in [0, S)$ independently, the condition $\text{DFT}_{L_x}(c_{\text{full}})[k_0 + 192 t] = 0$ for all $t \in [0, S)$ and $k_0 \in \{173, \dots, 191\}$ reduces to
   $$\sum_{b_r=173}^{191} c_{\text{pad}}[s + b_r S] \cdot \omega_{192}^{-k_0 b_r} = -\omega_{L_x}^{k_0 s} \sum_{b=0}^{172} h_{\text{tgt}}[s + bS] \cdot \omega_{L_x}^{-k_0 (s + bS)},$$
   solved by multiplying the `19`-vector RHS by the single fixed pre-inverted `19 x 19` Vandermonde matrix $V^{-1}$ (`V_{i,j} = \omega_{192}^{-(173+i)(173+j)}`, inverted once in `< 10^4` ops). Per offset $s$: `~19 * 173 * 2 + 19 * 19 * 2 = 7,296` ops (`1.22e11` ops for `geo_ext`, `2.45e11` ops for `x_conv`; verified bit-exact over Pallas in Appendix A). Then one unpruned length-$L_x$ Good-Thomas FFT of `c_full` (`<= 4.0e11` ops for `geo_ext`, `<= 9.0e11` ops for `x_conv`, charging `<= 125` ops/word) followed by scaling by $L_x^{-1}$ and bit-reversed scatter writes `D_br` (`< 2.0e10` ops). Combined total for both `D_br` tables is $< 1.7 \times 10^{12}$ ops.
3. **Total `Row_SETUP_ONLINE`:** Charging **`10^{13}` ops** covers `1.7e12 + 2.2e10 < 1.8e12` ops with **`> 5.5x` conservative headroom**. Total **`Row SETUP+E+F+G = 120,000,001,001,356`** ops.

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(22) = 678`)

| Stage | Description | Exact Charged Operations (`int`) | Share |
|---|---|---:|---:|
| **Row B** | `401`-op `L(W)` eval on `O1'` + `EXT_GR` + margin | `22,859,821,904,907,978,451,618` | `0.51%` |
| **Row SETUP_ONLINE** | Online twiddle/Rader + 19-coset Vandermonde `D_br` (`geo_ext` & `x_conv`) | `10,000,000,000,000` | `<0.01%` |
| **Row C** | 31 Graeffe + Step-1 C2N (`cnt=1` 1D) + 160 Port-A squarings (`ob128m=3200`, batched inner) + exit | `2,410,358,071,701,868,124,604,944` | `53.79%` |
| **Row D** | Zero-truncation Hybrid 1D (`j=8..42`, `cnt=2` `col_pass_ops`) + Exact-Fit 2D (`j=43..62`, `cnt=1024`, `r1_in=0`) + 34-step outer loop | `2,027,807,899,185,343,126,311,986` | `45.70%` |
| **Row E+F+G** | Stage E CZ (`10^14`) + Stage F `2^32`-root lift (`10^13`) + Stage G + tiny offline (`10^6`) | `110,000,001,001,356` | `<0.01%` |
| **`N_max`** | **Total charged primitive operations** | **`4,461,025,792,912,119,230,369,904`** | **`100.00%`** |

Dividing by $C(22) = 678$ in 80-digit `Decimal` arithmetic (strictly rounded UP to 5 decimals):
$$\log_2\left(\frac{N_{\max}}{678}\right) = 72.4785083\ldots < \mathbf{72.47936} = \texttt{time\_log2}\quad (+0.00085\text{ bits margin}).$$

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof

Both Stage C and Stage D run in a single LIFO two-ended memory pool (`low` end `L` grows up, `high` end `H` grows down, zero fragmentation, `low_ext == 0` and `high_ext == 0` verified at termination in Appendix A):
- **Stage C peak pool:** `G_O1` (`1.0 n1`) + `G_O2` (`1.0 n1`) + `R_O1` (`1.0 n1`) + `R_O2` (`1.0 n1`) = **`4.0000 * 32 * n1 = 2,384,185,791,597,256,900,608` B** (Step-1-first chunked C2N runs before `R_O1`/`R_O2` allocation and peaks at `2.0 * n1`).
- **Stage D peak pool (`1,572,856` simulated events):** Peak occurs at event `1,572,733` (`53` live blocks: `outer_a` + `outer_b` = `2.0 * n1` on `L`, plus `n62_M1/cd`, `n61_M1/cd`, and `n60..n46` reserving conservative `4.5 * bj` >= actual `2.0 * bj` 50% `M1` caches on `H`) totaling **`2,261,992,793,074,714,017,792` B (`3.7950 * n1`)**, strictly below Stage C peak (`122.19e18` B headroom). Outer `apply_inv` peaks at `2.0 * n1 + 5 * B_62 = 3.2379 * n1`.
- **Static slab & code/register allocation:**
  - `slab_D = 2^56 = 72,057,594,037,927,936` B (`72.06` PB), explicitly itemized with `> 6x` headroom (sum `= 11,830,405,275,582,464` B `= 16.42%` of `slab_D`):
    - `j <= 45` recursion subtrees: `<= 10 * 2^{45} * 32 = 11,258,999,068,426,240` B (`11.26` PB);
    - Stage C `VCNT = 3,072` outer tiles (`x_conv` peak): `3,072 * 173 * 2^{25} * 32 = 570,646,534,815,744` B (`570.65` TB; `geo_ext` uses half);
    - Online `c_full` setup scratch (`x_conv`, freed before Stage C): `3 * 2^{31} * 32 = 206,158,430,208` B (`206.16` GB);
    - Streamed `D_br` diagonals: `D_br_geo` (`173 * 2^{24} * 32 = 92,878,667,776` B) + `D_br_x` (`173 * 2^{25} * 32 = 185,757,335,552` B);
    - Twiddle tables: single stride-indexed real `2^{32}` array (`137,438,953,472` B) + Hermitian `F_{p^2}` `2^{31}` array (`137,438,953,472` B) + Rader-`43`/`257` (`< 1` MB).
  - `reg_code = 2^21 = 2,097,152` B (conservatively covers the `387`-word register file `12,384` B plus all straight-line pass code and static constants).
- **Total reviewed memory footprint:**
  $$\text{footprint} = 2,384,185,791,597,256,900,608 + 2^{56} + 2^{21} = \mathbf{2,384,257,849,191,296,925,696}\text{ B}.$$
  In 80-digit `Decimal` arithmetic (strictly rounded UP to 5 decimals):
  $$\log_2(\text{footprint}) = 71.0140303\ldots < \mathbf{71.01500} = \texttt{memory\_log2\_bytes}\quad (+0.00097\text{ bits margin}).$$

---

## 9. Success Probability Bound (`>= 0.39209`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

For one uniformly random centre $c \in \mathbb{F}_p$ drawn from fresh independent algorithmic coins, the algorithm returns a valid ordinary collision whenever all four events hold:
1. $E_{\text{root}}$: $\tilde{g}_c(t)$ has $1 \le k(c) \le 64$ nonzero quadratic-residue roots $S = s^2 \in \mathbb{F}_p^*$. Because $X^{(p-1)/2} - 1 = (X^{2^{31}})^{Q_{\text{odd}}} - 1$ splits completely into $(p-1)/2$ distinct linear factors over $\mathbb{F}_p^*$, every root $\alpha \in \overline{\mathbb{F}}_p$ of $\tilde{g}_c$ satisfying $(\alpha^{2^{31}})^{Q_{\text{odd}}} = 1$ lies in $\mathbb{F}_p^*$ and is a nonzero quadratic residue. Hence $G(Y) = \gcd(g^{(31)}(Y), Y^{Q_{\text{odd}}} - 1)$ is square-free with $1 \le \deg(G) \le k(c) \le 64$ and zero spurious extension-field roots; any root $y$ of $G$ satisfies $y = S^{2^{31}} = s^{2^{32}}$ and $y^{Q_{\text{odd}}} = 1$. Stage F computes $s_0 = y^{(2^{32})^{-1} \bmod Q_{\text{odd}}}$ and scans $s_j = s_0 \xi^j$ for $j \in [0, 2^{31})$, which deterministically hits $\pm s$ and confirms $L(c + s_j) = L(c - s_j)$ with zero lifting ambiguity ($\epsilon_{\text{iso}} = 0$).
2. $E_{\text{CZ}}$: Stage E's finite Cantor-Zassenhaus loop (Section 7.1) extracts all roots of $G$ within $T_{\max} = 512$ trials using 64-draw-capped uniform shifts $a \in \mathbb{F}_p$ ($\epsilon_{\text{CZ}} < 2^{-240}$, $\epsilon_{\text{coin},E} \le 512 \cdot 2^{-64} = 2^{-55}$).
3. $E_{\text{norm}}$: The Half-GCD Euclidean remainder sequence of $(g^{(31)}, R - 1)$ is normal (quotient degrees stay within the budgeted outer/inner boundary-peel padding, so Stage D finishes within `Row D`).
4. $E_{\text{inv}}$: **Proved unconditionally (no heuristic needed):** because $F(W)$ has leading term $f_D W^D$ ($D = 5^{28}$, $\gcd(D, p) = 1$, $f_D \neq 0$), expanding $F(c + s) - F(c - s) = 2s(D f_D c^{2m} + \dots)$ shows $g_c(t)$ has leading term $D f_D c^{2m}$ in $c$ (independent of $t$). Hence for every fixed $x \in O_1$, $g_c^{(31)}(x) = \prod_{j=0}^{2^{31}-1} g_c(\zeta_j)$ (up to nonzero sign/power-of-$f_D$) is a nonzero polynomial in $c$ of degree $2^{32} m$ (leading term $(D f_D)^{2^{31}} c^{2^{32} m}$). By Schwartz-Zippel over $\mathbb{F}_p$ and a union bound over all $n_1$ points of $O_1$ plus $g_c(0)$ (degree $2m$ in $c$):
   $$\delta_{\text{inv}} \le \frac{2^{32} m n_1 + 2m}{p} < 2^{-93}.$$
5. $E_{\text{coin},A}$: Rejection sampling of $c \in [0, p)$ from masked 255-bit random words succeeds within `64` draws in Stage A ($p / 2^{255} > 1/2 \implies \epsilon_{\text{coin},A} = (1 - p / 2^{255})^{64} < 2^{-64}$).

By the union bound,
$$p_{\text{succ}} \ge \Pr[E_{\text{root}}] - \Pr[\neg E_{\text{norm}}] - \delta_{\text{inv}} - \epsilon_{\text{coin},A} - \epsilon_{\text{CZ}} - \epsilon_{\text{coin},E}.$$

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r22-prefix-v1` bypass-line polynomial $F(W)$ and a uniformly random centre $c \in \mathbb{F}_p$, the number $k(c)$ of nonzero quadratic-residue roots of $g_c(t) = (F(c + \sqrt{t}) - F(c - \sqrt{t})) / (2\sqrt{t})$ satisfies $\Pr[1 \le k(c) \le 64] \ge q = 0.3931$.
- **Mathematical rationale & scope:** For a uniform random monic polynomial of degree $m \ge 10$ over $\mathbb{F}_p$ ($p \gg m$), the number of roots in $\mathbb{F}_p$ converges to $\text{Poisson}(1)$ (total variation error $O(1/m)$), and independently each root is a nonzero quadratic residue with probability $(p - 1)/(2p) \approx 1/2$, giving $k(c) \sim \text{Poisson}(1/2)$ with $\Pr[k(c) \ge 1] = 1 - e^{-1/2} = 0.3934693\ldots$ and $\Pr[k(c) > 64] < 2^{-350}$. Scope: fixed deployed Orchard/Pallas `r = 22` polynomial on bypass lane 0 with fresh uniform $c \in \mathbb{F}_p$.
- **Empirical evidence:**
  1. Organizer-executed `experiments/exp_r22_probe.py` (`r22-bypass-line-lowbyte-probe`) checks the bypass line and `401`-op `L(W)` against the pinned `halo2_poseidon 0.2.0` constants in `ref_digest_int` (locally verified `8/8` against `verifier/poseidon.py:digest(..., 22)`; organizer harness validates all returned pairs against the real module) and serves strictly as a deterministic correctness/parity smoke test of the bypass line and `401`-op `L(W)` (`256/256` low-byte hits within `257` evaluations is guaranteed by the pigeonhole principle and provides **no** statistical estimate of `H-ONE` or full-field collision probability).
  2. Standalone Pallas $\mathbb{F}_p$ calibration on 120 deterministic degree-16 Pallas polynomials yields `46/120` hits (`0.3833 +- 0.0444`) and mean QR root count `0.517` vs theoretical `0.3935` and `0.500`.
- **Extrapolation, sensitivity, and limitations:** `H-ONE` is unproved for the deterministic Orchard round-22 polynomial of degree $5^{28}$; small-degree and 8-bit mask checks cannot rule out subtle algebraic structure at degree $5^{28}$. Sensitivity: if the true mean QR-root rate were $\lambda < 0.5$, then $1 - e^{-\lambda}$ drops below `0.39` once $\lambda < 0.4943$ (a `1.14%` deficit); restoring `p_succ >= 0.39` at $\lambda = 0.45$ would require 2 centres (`+1.0` bit in `time_log2`, zero memory change).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre $c \in \mathbb{F}_p$, the Half-GCD remainder sequence of $(g^{(31)}(Y), R(Y) - 1)$ encounters abnormal quotients (degree $> 1$ exceeding the window/node boundary-peel padding budget) with probability at most $\delta_{\text{norm}} = 0.001$.
- **Mathematical rationale & scope:** For independent uniform monic degree-$m$ polynomials over $\mathbb{F}_p$, the probability that any single Euclidean step has quotient degree $\ge 2$ is $1/p$, so by the union bound over $m$ steps the probability of *any* abnormal quotient is at most $m / p \approx 2^{64} / 2^{254} = 2^{-190} \ll 0.001$. Scope: Stage D Half-GCD on $(g^{(31)}, R - 1)$ at `r = 22`.
- **Empirical evidence:** Standalone Pallas $\mathbb{F}_p$ calibration over 64 degree-64 polynomial pairs (`4,096` Euclidean quotients) observed `0 / 4,096` abnormal quotients (`0.00%`).
- **Extrapolation, sensitivity, and limitations:** `H-NORMAL` assumes $(g^{(31)}, R - 1)$ behaves like a generic pair for Euclid's algorithm; it is not proved for degree $5^{28}$. Sensitivity: if $\delta_{\text{norm}}$ rose above `0.003` it would erode the `0.00209` margin above `0.39`, requiring a small Stage D fallback budget (`< +0.02` bits).

Combining `q = 0.3931` (`H-ONE`), `delta_norm = 0.001` (`H-NORMAL`), `delta_inv < 2^-93`, `eps_coin_A < 2^-64`, `eps_CZ < 2^-240`, and `eps_coin_E <= 2^-55` in exact 80-digit `Decimal` outward-rounded arithmetic gives:
$$p_{\text{succ}} \ge 0.3931 - 0.001 - 2^{-55} - 2^{-64} - 2^{-93} - 2^{-240} = 0.3920999999\ldots > \mathbf{0.39209} \ge 0.39.$$

---

## Appendix A: Standalone Archival Verification Script (Ledger + Arena + 7 Pallas Kernels + Stage F Lift)

The following archival pure-stdlib Python 3.12 reference script records the exact rational arithmetic behind every integer in Section 8 (included solely as static documentation for human inspection) (zero truncated-FFT discount, streamed `D_br` `ob128m = 3200`, `1024`-coset batched inner NTT, explicit `max(2.20, col_pass_ops)` with `cnt=2` Stage D 1D / `cnt=1` C2N 1D / `cnt=1024` 2D, exact 34-step outer loop), asserts every Pallas divisibility invariant, simulates all `1,572,856` `TwoEndedArena` events, checks exact outward-rounded `time_log2`, `memory_log2_bytes`, and `p_succ >= 0.39`, and executes **all bit-exact Pallas kernel checks** over real 255-bit Pallas $\mathbb{F}_p$:
1. Fused `r3-ob64` (`192`-point Good-Thomas $3 \times 64$ with exact `63` $w=1$ MUL eliminations, `2,467` ops),
2. Fused center pass `ob128m` (streamed `D_br`, `3,200` ops, `192 <= 256` field registers),
3. Multi-prime 1D Real-to-Hermitian `N = 516` (`1.0x` storage) + exact 1D cross-level child reuse (`258 -> 516`),
4. Real-to-Hermitian Rader-`257` (`M = 128`, `1.0x` storage, real cyclic + negacyclic split),
5. Port A `45/48` $V^T D V$ truncated FFT (`3x3` annihilator solve + scale folded into $D$),
6. Within-node 2D `m1_in_cached` (50% reuse at `gcd(n2_1, n2_2) = n2_2/2`, identical `B`, exact boundary-peeled degree-`n2_2 * B` product) + explicit C1 negative counterexample (`r1_in_reuse_max_j = 0`).

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import math

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 22
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1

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

# 2. Exact Zero-Truncation Ledger Reproduction
H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}  # 17,21,29,45,77,141,269 for k=1..7
def loop_ctrl(cnt): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2
def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3) + 2

import functools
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

def pow2_c(a, zu=False, cnt=2):
    if a == 0: return Fraction(0)
    kl = min(a, 7)
    hp = honest_perword(a, cnt) - Fraction(3 * a, 2)
    fl = Fraction(22, 10) * ((a + 6) // 7)
    return Fraction(3 * a, 2) + max(fl, hp) - Fraction((1 << kl) - 1, 1 << kl) - (Fraction(3, 2) if (zu and a >= 1) else 0)

def r3p2_c(N_l, zu=False, cnt=2):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c(N_l.bit_length() - 1, zu, cnt)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = honest_perword(a, cnt) - honest_perword(6, cnt) - Fraction(3 * (a - 6), 2)
        fl = Fraction(22, 10) * ((a - 6 + 6) // 7)
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + max(fl, hp) - (Fraction(3, 2) if zu else 0)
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
    a_r2 = 31 if is_gr else 30
    Lx = 3 * (1 << a_r2); assert (P - 1) % Lx == 0
    M_act = 173 * (1 << (a_r2 - 6)); assert M_act >= 2 * K_in - 1 and M_act % 128 == 0
    VCNT = 3 * (1 << 10); n_grp = h_pos // VCNT
    k_io = 6 if is_gr else 6
    splits = (6, 6, 6) if is_gr else (6, 6, 5)
    assert k_io + sum(splits) + 7 == a_r2
    io_p = 7 * K_in + (Lx // 2) + (3 * (k_io - 1) * Lx) // 2 + 2 * M_act
    mid = sum(col_pass_ops(k, M_act // (1 << k), VCNT) for k in splits)
    nb_io = Lx // (3 * (1 << k_io))
    io_setup = nb_io * (2 * (3 * (1 << k_io)) + 6 + 3 * OB_CONST[k_io] + loop_ctrl(VCNT) + 3) + 2
    nb128 = M_act // 128
    ctr = nb128 * (662 + 3200 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * (2 * (io_p * VCNT + io_setup) + 2 * mid + ctr + 23 + (1 << 24)) + 2 * (7 * K_in + 2) + 2

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT = geo_ext_honest(K_COS, H_SUB, False)
X_CONV = geo_ext_honest(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = 868 * N1 + EXT_GR + 2 * N1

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
        r2 = (r3p2_c(3 * (1 << min(a, 32)), False, cnt) if (3 in odd and a >= 6) else (pow2_c(min(a, 32), False, cnt) + (Fraction(57, 10) if 3 in odd else 0))) + (Fraction(7, 2) if a == 33 else 0)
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
for j in range(8, 63):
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
                    c2_re = p2 is not None and j <= 60 and n2_2 % p2[0] == 0
                    s2 = max(0, 2 * o2 - (8 * Np2 if (c2_re and B != p2[1]) else 0)) if c2_re else 0
                    for n2_1 in cands_1:
                        Np1 = n2_1 * B
                        cif, cii = r3p2_c(2 * B, True, min(n2_1, 1024)), r3p2_c(2 * B, False, min(n2_1, 1024))
                        o1 = ceil_frac(Np1 * r3p2_c(n2_1, False, min(B, 1024)))
                        f1 = o1 + ceil_frac(Np1 * 2 * cif)
                        i1 = o1 + ceil_frac(Np1 * (2 * cii + 2))
                        c1_re = p2 is not None and j <= 60 and n2_1 % p2[0] == 0
                        s1 = max(0, 2 * o1 - (8 * Np1 if (c1_re and B != p2[1]) else 0)) if c1_re else 0
                        g = math.gcd(n2_1, n2_2)
                        if j <= 60 and g == n2_2 and (4 * Np2 * 2 <= (9 * n) // 2): m1_c2 = 0
                        elif j <= 60 and 2 * g == n2_2 and (4 * (Np2 // 2) * 2 <= (9 * n) // 2): m1_c2 = min(4 * f2 - s2, 2 * f2 + 2 * o2)
                        else: m1_c2 = 4 * f2 - s2
                        t1 = (4 * f1 - s1) + 2 * f1 + 2 * i1 + 22 * Nr1
                        t2 = m1_c2 + (4 * f2 - s2) + 4 * i2 + 26 * Nr2
                        if b2d is None or (t1 + t2) < b2d[0]: b2d = (t1 + t2, t1, t2, ('2D', (n2_2, B)))
    win = b1d if (b1d is not None and (b2d is None or b1d[0] <= b2d[0])) else b2d
    nops[j] = 2 * nops[j - 1] + win[1] + win[2] + 28 * n
    ninfo[j] = win[3]

c2n_n = sum((6 * best_1d_zero(1 << (k + 1), 1)[0] if k <= 42 else (4 * best_2d_zero(1 << (k + 1))[0] + 2 * best_2d_zero(1 << (k + 1))[1])) + 16 * (1 << k) for k in range(10, 63))
fq, iq = best_2d_zero(1 << 63)[:2]
C_STEP1 = c2n_n + 2 * fq + iq + 20 * (1 << 62) + EXT_SQ + 6 * N1
ROW_C = (31 * (6 * N1 + EXT_GR + 10**15) + INNER_F_TOT + GEO_EXT // 2) + C_STEP1 + 115 * (2 * EXT_SQ + 12 * N1) + 45 * (2 * EXT_SQ + 14 * N1) + (EXT_SQ + 10 * N1 + 2 * (INNER_F_TOT + GEO_EXT))

fo_cache = {}
def get_fo(sz):
    if sz not in fo_cache: fo_cache[sz] = best_2d_zero(sz)[:2]
    return fo_cache[sz]

dc, ROW_D, n_win = M_DEG, 0, 0
while dc > (1 << 45):
    if dc > (1 << 62):
        L_lo, st = dc - (1 << 62), 1 << 61
        nch = (L_lo + st - 1) // st
        fo, io = get_fo(1 << 62)
        ROW_D += nops[62] + 4 * fo + nch * (2 * fo + 2 * io + 24 * (1 << 62))
        dc -= st
    else:
        wj = dc.bit_length() - 1; L_lo, st = dc - (1 << wj), 1 << (wj - 1)
        nch = (L_lo + st - 1) // st if L_lo > 0 else 0
        fo, io = get_fo(1 << wj) if wj >= 42 else (best_1d_zero(1 << wj, 1)[0], best_1d_zero(1 << wj, 1)[0])
        ROW_D += nops[wj] + (4 * fo + nch * (2 * fo + 2 * io + 24 * (1 << wj)) if nch > 0 else 0)
        dc -= st
    n_win += 1
ROW_D += 2 * nops[45] + 64 * M_DEG
assert n_win == 34 and dc <= (1 << 45)
ROW_SETUP_ONLINE = 10**13
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + 10**14 + 10**13 + 2 * C_NORM + 10**6
assert ROW_B == 22_859_821_904_907_978_451_618
assert ROW_C == 2_410_358_071_701_868_124_604_944
assert ROW_D == 2_027_807_899_185_343_126_311_986
assert N_MAX == 4_461_025_792_912_119_230_369_904

# 3. Exact 80-digit outward-rounded log2, CZ tail, delta_inv & p_succ checks
getcontext().prec = 80
FOOTPRINT = 4 * 32 * N1 + (1 << 56) + (1 << 21)
assert FOOTPRINT == 2_384_257_849_191_296_925_696
SLAB_ITEMS = 173*(1<<24)*32 + 173*(1<<25)*32 + 3*(1<<31)*32 + (1<<32)*32 + (1<<31)*64 + 3072*173*(1<<25)*32 + 10*(1<<45)*32
assert SLAB_ITEMS == 11_830_405_275_582_464 and SLAB_ITEMS < (1 << 56)
# Note: exact q=(p-1)/(2p) > 1/2 - 1/(2p) differs from 1/2 by factor < (1-1/p)^-512 < 1 + 2^-244, covered by 4x tighter 2^-242!
assert sum(math.comb(512, k) for k in range(63)) * (1 << 242) < (1 << 512)
assert ((1 << 32) * M_DEG * N1 + 2 * M_DEG) * (1 << 93) < P
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
p_succ_lo = Decimal("0.3931") - Decimal("0.001") - (Decimal(2) ** -55) - (Decimal(2) ** -64) - (Decimal(2) ** -93) - (Decimal(2) ** -240)
assert t_raw < Decimal("72.47936") and Decimal("72.47936") - t_raw > Decimal("0.0005")
assert m_raw < Decimal("71.01500") and Decimal("71.01500") - m_raw > Decimal("0.0005")
assert p_succ_lo > Decimal("0.39209") >= Decimal("0.39")

# 4. Exact TwoEndedArena Pool Trace (Stage C peak = 4.0000*n1 > Stage D peak = 3.7950*n1)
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

B_N1 = 32 * N1; B_62 = 32 * (1 << 62)
ac = TwoEndedArena()
for e, nm, nb in [('L','G_O1',B_N1),('H','G_O2_gr',B_N1)]: ac.alloc(e,nm,nb)
ac.free('H','G_O2_gr'); ac.alloc('H','c2n',B_N1); ac.free('H','c2n')
for e, nm, nb in [('L','G_O2',B_N1),('H','R_O1',B_N1),('H','R_O2',B_N1)]: ac.alloc(e,nm,nb)
for e, nm in [('H','R_O2'),('H','R_O1'),('L','G_O2'),('L','G_O1')]: ac.free(e,nm)
assert ac.low_ext == 0 and ac.high_ext == 0 and ac.peak == 4 * B_N1

ad = TwoEndedArena()
ad.alloc('L', 'outer_a', B_N1); ad.alloc('L', 'outer_b', B_N1)
def sim_node(j):
    if j <= 45: return
    bj = 32 * (1 << j)
    sim_node(j - 1)
    ad.alloc('H', f'n{j}_M1', bj)
    if 43 <= j <= 60:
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
sim_node(62)
for nm, nb in [('Mw', B_62), ('Mw2', 2*B_62), ('ch2', 2*B_62)]: ad.alloc('H', nm, nb)
for nm in ('ch2', 'Mw2', 'Mw'): ad.free('H', nm)
ad.free('L', 'outer_b'); ad.free('L', 'outer_a')
assert ad.low_ext == 0 and ad.high_ext == 0 and ad.peak < ac.peak and ad.events == 1_572_856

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

# 7. Kernel Check #3: Multi-prime 1D Real-to-Hermitian N=516 (1.0x storage) + 258->516 Child Reuse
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

# 9. Kernel Check #5: Port A 45/48 V^T D V Truncated FFT (3x3 annihilator + scale in D)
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
for col in range(3):
    piv = next(r for r in range(col, 3) if mat[r][col] != 0)
    mat[col], mat[piv] = mat[piv], mat[col]
    iv = inv_mod(mat[col][col]); mat[col] = [(v * iv) % P for v in mat[col]]
    for r in range(3):
        if r != col: f = mat[r][col]; mat[r] = [(mat[r][c] - f * mat[col][c]) % P for c in range(4)]
c_full = h_tgt + [mat[0][3], mat[1][3], mat[2][3]]
inv_Lx_t = inv_mod(Lx_t); D_w = {}
for k in range(Lx_t):
    val = (sum(c_full[r] * pow(w48, (Lx_t - (k*r) % Lx_t) % Lx_t, P) for r in range(Lx_t)) * inv_Lx_t) % P
    if k in dropped: assert val == 0
    else: D_w[k] = val
x_rev = [x_in[K_t - 1 - i] for i in range(K_t)]
Vx_t = {k: sum(x_rev[i] * pow(w48, (k*i) % Lx_t, P) for i in range(K_t)) % P for k in D_w}
y_t_got = [sum(D_w[k] * Vx_t[k] * pow(w48, (k*j) % Lx_t, P) for k in D_w) % P for j in range(K_t)]
assert y_t_got == y_t_ref

# 10. Kernel Check #6: Within-Node 2D 50% m1_in_cached (n2_1=3*4=12, n2_2=8, gcd=4=n2_2/2, B=8)
#     + Exact Boundary-Peeled Degree-(n2_2*B) Product + Explicit C1 Negative Counterexample!
B2, n2_1t, n2_2t = 8, 12, 8
assert (P - 1) % (2*B2) == 0 and (P - 1) % n2_1t == 0 and (P - 1) % n2_2t == 0 and 2*math.gcd(n2_1t, n2_2t) == n2_2t
w24 = prim_root_fp(24); w_o1, w_o2, w_i2 = pow(w24, 2, P), pow(w24, 3, P), prim_root_fp(2*B2)
assert pow(w_o1, 3, P) == pow(w_o2, 2, P)  # exact 50% shared evaluation sub-grid!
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
# Degree 32 (= n2_2*B/2) inclusive -> product degree 64 = n2_2*B (exact 1 boundary term at t^64!)
M1t = [(19*i + 3) % P for i in range(33)]
M2t = [(23*i + 7) % P for i in range(33)]
m1_in1 = [dft_fp(row + [0]*B2, w_i2) for row in poly_eval_2d(M1t, B2, n2_1t, w_o1)]
m1_out2_full = poly_eval_2d(M1t, B2, n2_2t, w_o2)
# Even indices 2k reuse m1_in1[3k] directly (ZERO fwd transforms!); odd indices computed on demand:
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
# Exact O(1) top-term boundary unpeel at t^64 (wraps onto index 0 mod t^64 - 1):
c_top = (M1t[32] * M2t[32]) % P
C2_got = [(C2_cyc[0] - c_top) % P] + C2_cyc[1:] + [c_top]
C2_ref = [0] * (len(M1t) + len(M2t) - 1)
for i in range(len(M1t)):
    for j in range(len(M2t)): C2_ref[i + j] = (C2_ref[i + j] + M1t[i] * M2t[j]) % P
assert C2_got == C2_ref
# Explicit C1 negative counterexample (child 2B spectrum != parent folded 2B spectrum for y_1 != +-1):
yk1 = pow(w_o2, 1, P); assert yk1 != 1 and yk1 != P - 1
assert [(m1_in2[1][r] * m2_in2[1][r]) % P for r in range(2*B2)] != dft_fp(f_rows[1] + [0]*B2, w_i2)

# 11. Kernel Check #7: Decoupled 19-style Coset Vandermonde Annihilator (Q=12, S=4, drop={10,11} mod 12) + Stage F 2^32-th Root Lift
Q_b, S_b, M_b, K_b = 12, 4, 10, 20
Lx_b, R_b = Q_b * S_b, Q_b - M_b
w_b = prim_root_fp(Lx_b); wQ_bi = inv_mod(pow(w_b, S_b, P))
t_b = {d: (10007*(d + 50)**2 + 313*(d + 50) + 19) % P for d in range(-(K_b - 1), K_b)}
h_b = [t_b[r - (K_b - 1)] for r in range(2*K_b - 1)] + [0] * (M_b*S_b - (2*K_b - 1))
dr_b = list(range(M_b, Q_b)); cp_b = [0] * (R_b * S_b)
for s in range(S_b):
    rhs_b = [(-pow(w_b, (k0*s) % Lx_b, P) * (sum(h_b[s + S_b*b] * pow(w_b, (Lx_b - (k0*(s + S_b*b)) % Lx_b) % Lx_b, P) for b in range(M_b)) % P)) % P for k0 in dr_b]
    mt = [[pow(wQ_bi, (dr_b[i]*(M_b + j)) % Q_b, P) for j in range(R_b)] + [rhs_b[i]] for i in range(R_b)]
    for col in range(R_b):
        piv = next(r for r in range(col, R_b) if mt[r][col] != 0)
        mt[col], mt[piv] = mt[piv], mt[col]
        iv = inv_mod(mt[col][col]); mt[col] = [(v * iv) % P for v in mt[col]]
        for r in range(R_b):
            if r != col: f = mt[r][col]; mt[r] = [(mt[r][c] - f * mt[col][c]) % P for c in range(R_b + 1)]
    for j in range(R_b): cp_b[s + S_b*j] = mt[j][R_b]
cf_b = h_b + cp_b; iLx_b = inv_mod(Lx_b); D_b = {}
for k in range(Lx_b):
    val = (sum(cf_b[r] * pow(w_b, (Lx_b - (k*r) % Lx_b) % Lx_b, P) for r in range(Lx_b)) * iLx_b) % P
    if (k % Q_b) in dr_b: assert val == 0
    else: D_b[k] = val
xin_b = [(8887*i*i + 1234*i + 77) % P for i in range(K_b)]
yref_b = [sum(t_b[j - i] * xin_b[i] for i in range(K_b)) % P for j in range(K_b)]
xr_b = [xin_b[K_b - 1 - i] for i in range(K_b)]
Vx_b = {k: sum(xr_b[i] * pow(w_b, (k*i) % Lx_b, P) for i in range(K_b)) % P for k in D_b}
assert [sum(D_b[k] * Vx_b[k] * pow(w_b, (k*j) % Lx_b, P) for k in D_b) % P for j in range(K_b)] == yref_b

Q_ODD = (P - 1) >> 32
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_true = 987654321; S_true = (s_true * s_true) % P; y_gr = pow(S_true, 1 << 31, P)
s0 = pow(y_gr, u32, P)
assert pow(y_gr, Q_ODD, P) == 1 and pow(s0, 1 << 32, P) == y_gr and pow((s_true * inv_mod(s0)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

# Kernel Check #5b (R6): S=4, Q=16, drop=3 non-aligned cosets ({13,14,15} mod 16) decoupled Vandermonde solver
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

assert next(j for j in range(8, 63) if ninfo[j][0] == "2D") == 43
assert next(j for j in range(8, 43) if (P - 1) % ninfo[j][1] != 0) == 34
print(f"ALL CHECKS + 7 PALLAS KERNELS + STAGE F LIFT PASSED (R6b FULL-Lx + IO_SETUP): N_max={N_MAX:,}, t={t_raw:.7f}<72.47936, mem={m_raw:.7f}<71.01500, p_succ>0.39209")
```
