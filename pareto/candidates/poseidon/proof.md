# Orchard Poseidon `r = 11` Ordinary Collision (`poseidon-orchard-r11-prefix-v1`): Good-Thomas `257 * 3 * 2^29` Real-to-Hermitian Rader-257 (`1.0x` Storage), `4.0 * N` RNS-Montgomery (`R_1(O2) = -2`), Purely-1D Half-GCD with `M_1` Spectrum Reuse, and `2^31` Direct Root Recovery (`72.12183`)

## 1. Executive Summary & Claimed Metrics

- **Track / Target Profile:** `poseidon` / `poseidon-orchard-r11-prefix-v1` (Orchard `P128Pow5T3` over Pallas: full rounds `0..3`, first `r = 11` partial rounds `4..14`, full rounds `60..63`, state `[nk, rho, 2^65]`, digest = canonical 32-byte little-endian `state[0]`).
- **Field & Instance Parameters:**
  - $p = \text{0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001}$ (255-bit prime).
  - $p - 1 = 2^{32} \cdot q_{\text{odd}}$ where $q_{\text{odd}} = 2^{222} + \text{0x224698fc094cf91b992d30ed}$ (223 bits, Hamming weight 46, 45 one-bits below bit 222).
  - $p + 1$ is divisible by $2 \cdot 43 \cdot 257$, so $p^2 - 1$ is divisible by $2^{33} \cdot 3 \cdot 43 \cdot 257$.
  - Attack degree $D = 5^{r+6} = 5^{17}$, antisymmetric polynomial degree $m = (5^{17} - 1) / 2 = 381{,}469{,}726{,}562$.
  - Transform size $N = 257 \cdot 3 \cdot 2^{29} = 413{,}927{,}473{,}152$ (`92.1586%` fill of $m$; `(p - 1) % (3 * 2^30) == 0` and `(p^2 - 1) % (2 * N) == 0`).
- **Cost Policy:** `orchard-field-ram-v2` (`C(11) = 216 + 21 * 11 = 447` primitive ops per target compression; every field add/sub/mul/neg and 256-bit word load/store/control op costs `1/447`). Scoring policy: `hashsmash-orchard-tm-v1` (`normalizedTimeMemoryLog2 = timeLog2 + max(0, memoryLog2Bytes - 20)`).
- **Attack Class / Lane:** `ordinary-collision` / `exploratory` (`certificates/manifest.json` is empty; no full `r = 11` collision is claimed).

| Metric | Value | Exact Basis (verified by 100,000th-power integer check) |
| --- | ---: | --- |
| `rounds` | `11` | `poseidon-orchard-r11-prefix-v1` |
| `time_log2` | **`46.53124`** | $\lceil \log_2(45{,}457{,}389{,}934{,}202{,}842 / 447) \rceil_{5\text{dp}}$ |
| `memory_log2_bytes` | **`45.59059`** | $\lceil \log_2(52{,}982{,}717{,}087{,}744) \rceil_{5\text{dp}}$ |
| `normalizedTimeMemoryLog2` | **`72.12183`** | `46.53124 + (45.59059 - 20)` (**-0.02335 bits** vs `#1 accepted` `0c5e9659` `72.14518`, **-0.00202 bits** vs `#2` `bce48511` `72.12385`, `+0.05372` above `#1 review` `19a955ea` `72.06811`) |
| `preprocessing_log2` | `11.12744` | $\lceil \log_2(1{,}000{,}000 / 447) \rceil_{5\text{dp}}$ (included in `N_max`) |
| `success_probability` | `0.3922` | Under declared `H1-random-polynomial-qr-root` and `H2-normal-degree-sequence` |
| `nonuniform_advice_log2_bytes` | `0.0` | All constants derived online within `1,000,000`-op preprocessing budget |

### Architecture Overview

1. **Good-Thomas $N = 257 \cdot 3 \cdot 2^{29}$ Real-to-Hermitian `F_{p^2}` Transform (`1.0x` Exact Storage, Zero Cross-Twiddles):** Because $257 \mid (p + 1)$ and $256 = 2^8 \mid (p - 1)$ with $\gcd(257, 3 \cdot 2^{29}) = 1$, a primitive 257th root of unity $\zeta_{257} \in \mathbb{F}_{p^2}$ satisfies $\zeta_{257}^p = \zeta_{257}^{-1}$. Packing $F(1) \in \mathbb{F}_p$ (the DC term $F(\zeta_{257}^0) = \sum x_j$) with the 128 conjugate-pair evaluations $F(\zeta_{257}^{g^k}) \in \mathbb{F}_{p^2}$ ($0 \le k < 128$, $g = 3$) takes **exact** $257$ $\mathbb{F}_p$ words (`1.0000x` storage). With explicit inter-pass twiddle advancement (`2.0` ops/pt/pass across passes 2–4) and explicit static-RAM loads for `k_cos_inv`/`k_sin_inv` on `INV`, `X_OPT = 87.575227` ops/pt avg.
2. **Harvey Fused Negacyclic + `w = 1` Cyclic `ntt_128` Inside Rader-257:** Using `alpha = 5` (QNR mod $p$), Rader-257 splits into one 128-pt cyclic convolution (cosine/real part, exact `w = 1` FMUL elimination saving 127 FMULs per `ntt_128`) and one 128-pt negacyclic convolution (sine/imag part, Harvey CT-DIT / GS-DIF fusing $\psi_{256}$ twists into butterflies with zero external twist loops). Verified bit-exact against naive $O(257^2)$ $\mathbb{F}_{p^2}$ DFT in Appendix A.2: **6,017** FWD arithmetic (+ `769` data RAM = `6,786` ops) and **6,020** INV arithmetic (+ `769` data RAM + `256` static-RAM kernel loads = `7,045` ops), avg **`26.908560`** ops/pt.
3. **Exact `4.0 * N` RNS-Montgomery with $R_1(\mathcal{O}_2) = -2$ and `A_tilde = A * R_1` Invariant:** Setting $\mathcal{O}_1 = \{\text{roots of } X^N - 1\}$ and $\mathcal{O}_2 = \psi \cdot \mathcal{O}_1 = \{\text{roots of } X^N + 1\}$ ($\psi \in \mathbb{F}_p$ of order $2^{30}$), the vanishing polynomial $R_1(X) = X^N - 1$ evaluates identically to $-2 \in \mathbb{F}_p$ at every point of $\mathcal{O}_2$ (zero `R_inv` table). Every iteration maps $\mathcal{O}_1 \to \mathcal{O}_2$ with invariant $\tilde{A} = A \cdot R_1 \bmod Q_{31}$. All pointwise $\mathbb{F}_{p^2}$ Karatsuba ops, additions, the `B2 -> B1` copy, RAM loads (`J_1, M_2, T_2`), and the 45 `bit = 1` $\mathbb{F}_{p^2}$ multiplies by $y$ on both $\mathcal{O}_1$ and $\mathcal{O}_2$ are explicitly charged (`25.0 * N/step + 45 * 9.0 * N`). A single Montgomery multiply by `1` in `C_EXIT` recovers exact $y^{q_{\text{odd}}} \bmod Q_{31}$.
4. **Purely-1D Stage D Half-GCD with Depth-$\ge 1$ `M_1` Spectrum Reuse Inside `4.0 * N`:** All Stage D transforms are 1D with strict Pallas divisor checks (`(p - 1) % n == 0` or `(p^2 - 1) % n == 0` Hermitian `1.0x`), coupled so time and memory use the exact same transform size `n` at every recursion level, and summed over all 31 outer levels `k = 0..30` until `(M >> k) <= 256`. Exact $\mathbb{F}_{p^2}$ pointwise matrix costs (`20 * xs_n` for $2\times 2 \cdot 2\times 1$ and `40 * xs_n` for $2\times 2 \cdot 2\times 2$) give `Row D = 12,281,427,427,509,162` ops with peak memory `1,399,656,882,711` words (`44.789 TB` $\le$ `52.983 TB`, **`+8.194 TB` headroom**).
5. **31-Step Graeffe Reduction + `O(1)`-RAM $2^{31}$ Direct Root Recovery:** Using $p - 1 = 2^{32} q_{\text{odd}}$, we prove that $u_0 \in \mathbb{F}_p^\times$ is a QR root of $Q_0(u)$ iff $y_0 = u_0^{2^{31}} \in \mathbb{F}_p^\times$ is a root of $Q_{31}(y)$ satisfying $y_0^{q_{\text{odd}}} = 1$. Stage F computes $t_0 = y_0^{(2^{32})^{-1} \bmod q_{\text{odd}}}$ and scans $j \in [0, 2^{31})$ testing $L(t_0 \omega_{2^{32}}^j) = L(-t_0 \omega_{2^{32}}^j)$ in $O(1)$ registers (`1.282T` ops including the $2^{31}$ `t_j` advancement FMULs).

---

## 2. Machine Model & Explicit Register / Static Memory Budget

Under `orchard-field-ram-v2`, we use a Pallas field RAM with a **1,025-word field register file** plus **135 integer/control registers**:

| Component | Words | Bytes (`32 B/word`) | Purpose |
| --- | ---: | ---: | --- |
| Working data + temps | `260` | `8,320` | `256` data regs for `4`-pass `8|8|8|(5+3)` `h = 3*2^29` NTT + `4` temp/twid/step regs (also holds `B = 64` $\mathbb{F}_{p^2}$ batch-inv block) |
| Pass-1 fixed twiddles | `255` | `8,160` | Fixed twiddles for the top `8`-layer `256`-pt radix-2 pass (`0` reloads across all `257 * 3 * 2^21` blocks) |
| Rader-257 constants (resident) | `510` | `16,320` | `128` `k_cos_hat` + `128` `k_sin_hat` + `127` cyclic `ntt_128` twiddles + `127` negacyclic `ntt_128` twiddles (resident across all `3 * 2^29` fibers) |
| Integer/control regs | `135` | `4,320` | Loop counters, addresses, exponent bit index, PRNG state |
| Rader-257 INV tables & scalars (static RAM) | `258` | `8,256` | `128` `k_cos_inv` + `128` `k_sin_inv` + `2` scalars (`2*INV257`, `-2*ALPHA*INV257`); loaded explicitly on every `INV` fiber (`+256` LOADs) |
| Code + remaining static | — | `478,912` | Line constants, round metadata, small-power roots, program text |
| **Static/reg subtotal** | — | **`524,288`** | Exact `512 KiB` allowance added to pool memory |
| **4-array pool (`4 * N`)** | `1,655,709,892,608` | **`52,982,716,563,456`** | `B0 = J_1`, `B1 = A_1`, `B2 = A_2`, `B3 = M_2` (each `N = 413,927,473,152` words) |
| **Grand Total Footprint** | — | **`52,982,717,087,744`** | $\log_2(\text{bytes}) = 45.590585\ldots \le \mathbf{45.59059}$ |

Note: `4 * N` bytes equals `52,982,716,563,456` B (`52.98 TB`). During Stage C, all four arrays live concurrently and occupy `100%` of the pool; during Stage D, peak live memory is `1,399,656,882,711` words (`44.789 TB`, verified in Appendix A.1), leaving `8.194 TB` unused.

---

## 3. Stage B: 2-Round BBLP Bypass & Unnormalized 298-Op Sparse Line Program `L(t)`

### 3.1 Canonical 2-Round Bypass Line $L^{(0)}(t)$

In Orchard/Pallas `P128Pow5T3`, round 0 acts on `[nk, rho, 2^65]` with capacity coordinate `x_2 = 2^65 + c_{0,2}` fixed. Let $M$ be the deployed $3 \times 3$ MDS matrix and $M^{-1}$ its inverse over $\mathbb{F}_p$. After round 0 S-box and MDS plus round 1 constant addition, the state $y = (y_0, y_1, y_2)$ satisfies:
$$\alpha_0 y_0 + \alpha_1 y_1 + \alpha_2 y_2 = \beta, \qquad \alpha = (M^{-1})_{\text{row }2}, \quad \beta = (2^{65} + c_{0,2})^5 + \langle \alpha, c_1 \rangle.$$
Here $\alpha_1 \ne 0$ and $\alpha_2 \ne 0$ (verified directly against `verifier/poseidon.py` in Appendix A.3). Setting $y_0 = t^{1/5}$, $y_1 = k t^{1/5}$ with $k = -\alpha_0 / \alpha_1$, and $y_2 = \beta / \alpha_2$ yields a linear round-2 input state:
$$s_2(t) = A_2 t + B_2, \qquad A_2[i] = M_{i,0} + M_{i,1} k^5, \quad B_2[i] = M_{i,2} y_2^5.$$
For any $t \in \mathbb{F}_p$, inverting round 1 and round 0 maps $t$ uniquely to canonical $(nk(t), \rho(t)) \in [0, p-1]^2$ via two $x^{1/5}$ calls (`inv5 = 5^{-1} mod (p - 1)`). Since $\gcd(5, p-1) = 1$, $t \mapsto (nk(t), \rho(t))$ is injective.

### 3.2 Exact Grassi Sparse Partial Rounds (`298` Literal $\mathbb{F}_p$ Ops / `1,031` $\mathbb{F}_{p^2}$ Real Ops)

Backward-pushing the lower-right $2 \times 2$ blocks $M'_i = \operatorname{diag}(1, \text{lr}_{2\times 2})$ and non-zero-lane round constants across the 11 partial rounds `4..14` yields sparse matrices $\hat{M}_i$ with lower-right $2\times 2 = I_2$ and only a single lane-0 constant addition per round (all lane-1/2 constants absorbed into round 3's output `e_r3`). To keep the cost bound literal with **zero** unverified diagonal-scaling tricks, we charge the **unnormalized** operation count:

| Sub-stage of `L(t)` | FMUL ($\mathbb{F}_p$) | FADD ($\mathbb{F}_p$) | Total $\mathbb{F}_p$ Ops |
| --- | ---: | ---: | ---: |
| Round 2 affine input `A2*t + B2 + c2` | 3 | 3 | 6 |
| Round 2 full S-box (`3 x x^5`) | 9 | 0 | 9 |
| Round 2 MDS + `c3` | 9 | 9 | 18 |
| Round 3 full S-box (`3 x x^5`) | 9 | 0 | 9 |
| Round 3 `M_r3` + `e_r3` | 9 | 9 | 18 |
| 11 sparse partial rounds (`3 pow5 + 5 FMUL + 5 FADD` each) | 88 | 55 | 143 |
| Round 60 full S-box (constants absorbed into `sparse[-1]`) | 9 | 0 | 9 |
| Round 60 MDS + `c61` | 9 | 9 | 18 |
| Round 61 full S-box + MDS + `c62` | 18 | 9 | 27 |
| Round 62 full S-box + MDS + `c63` | 18 | 9 | 27 |
| Round 63 full S-box + Row-0 dot product | 12 | 2 | 14 |
| **Total `L(t)` in $\mathbb{F}_p$** | **193** | **105** | **`298`** |

For $\mathbb{F}_{p^2} \setminus \mathbb{F}_p$ points on $\mathcal{O}_1$, each general $\mathbb{F}_{p^2}$ multiply by a curve value costs 4 $\mathbb{F}_p$ muls + 5 adds (9 ops) or 3 muls + 5 adds for squaring, each constant-by-$\mathbb{F}_{p^2}$ multiply costs 2 FMULs, and each $\mathbb{F}_{p^2}$ addition costs 2 FADDs; conservatively pricing `L(t)` in $\mathbb{F}_{p^2}$ gives `1,031` $\mathbb{F}_p$ ops per evaluation (29 S-boxes + 106 linear muls + 105 adds). Verified `100/100` random $t \in \mathbb{F}_p$ bit-exact against `verifier/poseidon.py:digest(..., 11)` in Appendix A.3.

### 3.3 Antisymmetric Polynomial $Q_0(u)$ and Row B Cost

The output polynomial $P(t) = L^{(0)}(t)$ has degree $D = 5^{17} = 2m + 1$ ($m = 381{,}469{,}726{,}562$). Define
$$Q_0(t^2) = \frac{P(t) - P(-t)}{2t}, \qquad \deg Q_0 = m < N = 413{,}927{,}473{,}152,$$
assuming no accidental leading-term cancellation in $P(t) - P(-t)$ (even if leading cancellation occurred, $\deg Q_0 < m < N$ only reduces the polynomial degree and leaves all bounds valid). Every nonzero root $u_0 = t_0^2 \in \mathbb{F}_p^\times$ that is a quadratic residue yields a distinct pair $(t_0, -t_0)$ with $L^{(0)}(t_0) = L^{(0)}(-t_0)$, hence a canonical collision $(nk(t_0), \rho(t_0)) \ne (nk(-t_0), \rho(-t_0))$.

Because $257 \mid (p + 1)$, `1/257` of packed points on $\mathcal{O}_1$ lie in $\mathbb{F}_p$ (`2 * 298` ops per pair) and `128/257` conjugate pairs lie in $\mathbb{F}_{p^2} \setminus \mathbb{F}_p$ (`2 * 1,031` ops per pair). Adding `10 * N` ops for subtraction, batch inversion of $2t$, and polynomial assembly, plus one inverse transform `INV_N` to place $Q_0(u)$ in coefficient domain:
$$\text{Row B} = \left\lceil N \cdot \frac{2(298 + 128 \cdot 1031)}{257} \right\rceil + 10 N + X_{\text{cost}} = 466{,}447{,}675{,}424{,}768 \text{ ops.}$$

---

## 4. Transform Architecture: Good-Thomas $257 \cdot 3 \cdot 2^{29}$ Real-to-Hermitian `F_{p^2}`

Since $\gcd(257, 3 \cdot 2^{29}) = 1$, there are **zero** mixed-radix cross-twiddles between the $257$ axis and the $h = 3 \cdot 2^{29}$ axis.

### 4.1 The $h = 3 \cdot 2^{29}$ Pure Real $\mathbb{F}_p$ NTT (`59.667` ops/pt)

- Executed in **4 passes** (`8 | 8 | 8 | (5 + 3)`), keeping every block $\le 256$ data words in the `260`-word working/temp register slice:
  - 29 radix-2 butterfly layers: $29 \times 1.5 - 1.0 = 42.500$ ops/pt (exact `w = 1` FMUL omission saves $\sum_{\ell=0}^{28} 2^{28-\ell} = 2^{29} - 1 \approx 1.0$ FMUL/pt).
  - Fused 3-pt DFT over $\mathbb{F}_p$ ($3 \mid p - 1$, `2 FMUL + 6 FADD/FSUB = 8` ops per triple): $8/3 = 2.667$ ops/pt.
  - 4 passes RAM `LOAD + STORE`: $4 \times 2.0 = 8.000$ ops/pt.
  - Inter-pass twiddle multiplication: Pass 1 uses the `255` resident register twiddles (`0` reloads); Passes 2–4 each charge `2.0` ops/pt (`1.0` FMUL to apply + `1.0` FMUL to advance `w *= w_step`, totaling **`6.000` ops/pt** across the 3 boundaries).
  - Loop/addressing/block-root overhead: `0.500` ops/pt.
  - **Subtotal:** `h_opt = 59.666667` ops/pt. (For the half-size `N/2 = 257 * 3 * 2^28` transform used in Graeffe, `h_opt_half = 58.166667` ops/pt.)

### 4.2 Real-to-Hermitian Rader-257 (`1.0x` Exact Storage, `26.909` ops/pt avg)

Represent $\mathbb{F}_{p^2} = \mathbb{F}_p[u]/(u^2 - 5)$ (5 is a QNR mod $p$). Since $257 \mid (p + 1)$, a primitive 257th root $\zeta_{257} \in \mathbb{F}_{p^2}$ satisfies $\zeta_{257}^p = \zeta_{257}^{-1} = \overline{\zeta_{257}}$. With primitive root $g = 3 \bmod 257$, $\operatorname{perm}[i] = g^i \bmod 257$ satisfies $\operatorname{perm}[i+128] = 257 - \operatorname{perm}[i]$. For any real input $x[0..256] \in \mathbb{F}_p^{257}$, the DC term $F(1) = F(\zeta_{257}^0) = \sum_{j=0}^{256} x_j \in \mathbb{F}_p$ and $F(\operatorname{perm}[k+128]) = \overline{F(\operatorname{perm}[k])}$, so packing `[F(1), re_0, im_0, ..., re_127, im_127]` uses **exact 257 $\mathbb{F}_p$ words (`1.0x` storage)**.

Splitting into even ($x[g^i] + x[-g^i]$) and odd ($x[g^i] - x[-g^i]$) parts yields:
- **Cosine (real) part:** length-128 cyclic convolution mod $X^{128} - 1$ using two pure real $\mathbb{F}_p$ cyclic `ntt_128` calls (`w = 1` FMULs omitted: `1,217` ops each).
- **Sine (imag) part:** length-128 negacyclic convolution mod $X^{128} + 1$ using Harvey's fused CT-DIT / GS-DIF `ntt_128` with $\psi_{256}$ roots (zero external twist/untwist loops: `1,344` ops each).
- The `510` forward/shared constants (`k_cos_hat`, `k_sin_hat`, cyclic & negacyclic twiddles) stay resident in the register file (`0` reloads per fiber). The `256` inverse-kernel words (`k_cos_inv`, `k_sin_inv`) and `2` scalars (`2*INV257`, `-2*ALPHA*INV257`) live in the `487,168 B` static region, incurring **`+256` explicit LOADs per `INV` fiber**.
- **Exact counted ops** (verified bit-exact in Appendix A.2, including both FMUL and FADD on `x[0]` in `rader257_inv`):
  - `FWD`: `6,017` arithmetic + `769` data RAM (`257` load + `128` store `em` + `128` store `re` + `128` load `em` + `128` store `im`) = **`6,786` ops** (`26.404669` ops/pt).
  - `INV`: `6,020` arithmetic + `769` data RAM + `256` static-RAM kernel loads = **`7,045` ops** (`27.412451` ops/pt).
  - **Average:** `r_opt_avg = 26.908560` ops/pt.

### 4.3 `O2` Negacyclic Twist & Single-Transform Totals

With $\psi \in \mathbb{F}_p$ of order $2^{30}$ ($\psi^{2^{29}} = -1$), since both $3$ and $257$ are odd, $\psi^N = (-1)^{3 \cdot 257} = -1$. Thus $\mathcal{O}_2 = \psi \cdot \mathcal{O}_1$ satisfies $x^N = -1$ at every point. Multiplying by $\psi^j$ on `FWD_O2` / $\psi^{-j}$ on `INV_O2` (half of transforms) adds **`1.000` op/pt avg**:
$$X_{\text{opt}} = 59.666667 + 26.908560 + 1.000 = 87.575227\text{ ops/pt}, \qquad X_{\text{cost}} = \lceil N \cdot X_{\text{opt}} \rceil = 36{,}249{,}792{,}413{,}696.$$
$$X_{\text{half}} = \lceil (N/2) \cdot (58.166667 + 26.908560 + 1.000) \rceil = 17{,}814{,}450{,}601{,}984.$$

---

## 5. Stage C: 31-Step Graeffe Reduction & Exact `4.0 * N` RNS-Montgomery

### 5.1 Root Correspondence Lemma ($Q_0 \to Q_{31}$)

Since $p - 1 = 2^{32} q_{\text{odd}}$ with $q_{\text{odd}}$ odd, define $Q_{k+1}(y) = \operatorname{Res}_u(Q_k(u), u^2 - y) = (-1)^m Q_k(\sqrt{y}) Q_k(-\sqrt{y})$ for $k = 0, \dots, 30$.

**Lemma (QR Root Correspondence):** $u_0 \in \mathbb{F}_p^\times$ is a quadratic-residue root of $Q_0$ if and only if $y_0 = u_0^{2^{31}} \in \mathbb{F}_p^\times$ is a root of $Q_{31}$ satisfying $y_0^{q_{\text{odd}}} = 1$.

*Proof:* $(\Rightarrow)$ If $Q_0(u_0) = 0$ and $u_0^{(p-1)/2} = 1$, then $y_0 = u_0^{2^{31}}$ is a root of $Q_{31}$ and $y_0^{q_{\text{odd}}} = u_0^{2^{31} q_{\text{odd}}} = u_0^{(p-1)/2} = 1$. $(\Leftarrow)$ If $Q_{31}(y_0) = 0$ and $y_0^{q_{\text{odd}}} = 1$, then some root $u_0 \in \overline{\mathbb{F}}_p^\times$ of $Q_0$ satisfies $u_0^{2^{31}} = y_0$, hence $u_0^{(p-1)/2} = y_0^{q_{\text{odd}}} = 1$. Because $X^{(p-1)/2} - 1$ splits completely in $\mathbb{F}_p$ (its roots are precisely the quadratic residues of $\mathbb{F}_p^\times$), necessarily $u_0 \in \mathbb{F}_p^\times$ and $u_0$ is a QR. Note that the map $u_0 \mapsto u_0^{2^{31}}$ is surjective onto $\{y_0 \in \mathbb{F}_p^\times : Q_{31}(y_0) = 0,\ y_0^{q_{\text{odd}}} = 1\}$; Stage F scans all $2^{31}$ paired preimages of any recovered $y_0$. $\square$

Each Graeffe step evaluates $Q_k(u) = E(u^2) + u O(u^2)$ ($\deg E, \deg O \le m/2 < N/2$) on $\mathcal{O}_1^2$ and $\mathcal{O}_2^2$ via 4 half-size transforms (`4 * X_half`), computes $E^2 - y O^2$ in Hermitian `1.0x` $\mathbb{F}_{p^2}$ storage (`ceil(10.5 * N)` ops covering two squarings, one general $\mathbb{F}_{p^2}$ multiply by $y$, and one subtraction), and interpolates monic $Q_{k+1}$ (`X_cost`):
$$C_{\text{Graeffe}} = 31 \cdot (4 X_{\text{half}} + X_{\text{cost}} + \lceil 10.5 N \rceil) = 3{,}467{,}468{,}831{,}981{,}568 \text{ ops.}$$

### 5.2 Exact `4.0 * N` RNS-Montgomery Loop (`A_tilde = A * R_1 mod Q_31`)

Let $R_1(y) = y^N - 1$ (vanishing on $\mathcal{O}_1$) and $R_2(y) = y^N + 1$ (vanishing on $\mathcal{O}_2$). At every point $\beta \in \mathcal{O}_2$, $R_1(\beta) = \beta^N - 1 = -2 \in \mathbb{F}_p$, so $R_1(\beta)^{-1} = -1/2 \in \mathbb{F}_p$ is a single constant. With buffers `B0 = J_1 = -M_1^{-1}`, `B1 = A_1`, `B2 = A_2`, `B3 = M_2`:

1. **`C_INIT` (`9 * X_cost + 38 * 8 * N` = `452,082,083,561,472` ops):** Compute $M_1 = \operatorname{FWD}_1(Q_{31})$, $J_1 = -1/M_1$, $M_2 = \operatorname{FWD}_2(Q_{31})$, form $y^{2^{38}}$ on $\mathcal{O}_1, \mathcal{O}_2$ via `38` $\mathbb{F}_{p^2}$ squarings (`38 * 8 * N` ops), and compute $A_0 = y^{2^{38}} R_1(y) \bmod Q_{31}$. Since $\deg(y^{2^{38}} R_1(y)) = 2^{38} + N = 688{,}805{,}380{,}096$, the excess over $m = 381{,}469{,}726{,}562$ is $2^{38} + (N - m) = 307{,}335{,}653{,}534 \approx 0.80566 m$; we conservatively charge **`8 * X_cost`** for the one-time Newton inversion and Barrett reduction of $A_0$, plus `X_cost` for the forward/inverse setup.
2. **Squaring Loop (`184` steps, `k_free = 38`, `222 - 38 = 184`, `45` steps with `bit = 1`):** Maintain $\tilde{A} = A \cdot R_1 \bmod Q_{31}$ on $\mathcal{O}_1$ and $\mathcal{O}_2$:
   - $T_1 = y^b \tilde{A}_1^2 \cdot J_1$ in `B1` (`A_1^2`: `4.5*N`; `* J_1`: `4.5*N`).
   - $T_2 = \operatorname{FWD}_2(\operatorname{INV}_1(T_1))$ (`2 * X_cost`).
   - $\tilde{A}_2 \leftarrow (y^b \tilde{A}_2^2 + T_2 \cdot M_2) \cdot (-1/2)$ in `B2` (`A_2^2`: `4.5*N`; `T_2 * M_2`: `4.5*N`; add: `1.0*N`; `* (-1/2)`: `1.0*N`).
   - Copy `B2 -> B1` (`2.0 * N` RAM ops) to preserve $\tilde{A}_2$ in `B2` before transforming `B1`.
   - $\tilde{A}_1 \leftarrow \operatorname{FWD}_1(\operatorname{INV}_2(\tilde{A}_2))$ (`2 * X_cost`).
   - Explicit RAM loads for `J_1, M_2, T_2`: `3.0 * N` ops/step.
   - Total per step = `4 * X_cost + 25.0 * N`, plus **`9.0 * N`** on each of the 45 `bit = 1` steps (full $\mathbb{F}_{p^2}$ multiply by $y$ on both $\mathcal{O}_1$ and $\mathcal{O}_2$):
     $$C_{\text{sq}} = 184 \cdot (4 X_{\text{cost}} + 25 N) + 45 \cdot 9 N = 28{,}751{,}554{,}219{,}606{,}016 \text{ ops.}$$
   - Degree check: $\deg(y^b \tilde{A}^2 + T \cdot M) \le (N - 1) + m < 2N$, dividing by $R_1$ (deg $N$) yields $\deg(C) \le m - 1 < m < N$ identically.
3. **`C_EXIT` (`X_cost + 2 * N` = `37,077,647,360,000` ops):** One Montgomery multiply by `1` computes $\tilde{A}_{184} \cdot 1 \cdot R_1^{-1} = y^{q_{\text{odd}}} \bmod Q_{31}$ exactly (verified bit-exact in Appendix A.2).

$$\text{Row C} = C_{\text{init}} + C_{\text{Graeffe}} + C_{\text{sq}} + C_{\text{exit}} = 32{,}708{,}182{,}782{,}509{,}056 \text{ ops.}$$

---

## 6. Stage D: Purely-1D Half-GCD, Stage E, and Stage F

### 6.1 Stage D: 1D Half-GCD with Coupled Sizes & Depth-$\ge 1$ `M_1` Spectrum Reuse (`12.281P`)

Stage D computes $g(y) = \gcd(Q_{31}(y), y^{q_{\text{odd}}} - 1 \bmod Q_{31})$ via Möller / Thull–Yap recursive Half-GCD (`need_M = True` on **both** recursive calls whenever the parent requires `M`). A single memoized selector `xd_spec(L)` picks the minimum-cost strictly valid 1D size `n` from $\{2^a, 3\cdot 2^a \ (a\le 32), \text{Hermitian } 2^{33}, 257\cdot 2^a, 3\cdot 257\cdot 2^a\}$ enforcing `(p^2 - 1) % n == 0` (and `(p - 1) % n == 0` for real sizes), with inter-pass twiddle advancement at `2.0` ops/pt/pass. **Both** `hgcd_opt` (time) and `sim_stage_d` (memory) call `xd_spec(s + 1)`, guaranteeing identical transform sizes for both bounds.

- At $d = m$, $s = m/2 = 190{,}734{,}863{,}281$ selects $n = 3 \cdot 257 \cdot 2^{28} = 206{,}963{,}736{,}576$ (`92.2%` fill, `85.075227` ops/pt).
- Applying $M_1 \cdot (A_{\text{lo}}, B_{\text{lo}})$ is a $2\times 2 \cdot 2\times 1$ product (`4` $\mathbb{F}_{p^2}$ muls + `2` adds = `20 * xs_n` real-word ops) plus `12 * xs_tot` transform ops.
- Computing $M = M_2 \cdot M_1$ is a $2\times 2 \cdot 2\times 2$ product (`8` $\mathbb{F}_{p^2}$ muls + `4` adds = `40 * xs_n` real-word ops). At `depth >= 1` (`need_M = True`), `M_1`'s 4 forward spectra remain live across `hgcd(s)` and are reused directly inside `M_2 * M_1` (`8 * xs_tot` instead of `12 * xs_tot`).
- The outer loop sums **all 31 levels `k = 0..30`** until `(M >> k) <= 256` (minimum evaluated degree `M >> 30 = 355 > 256`).
- Relative peak simulation `sim_stage_d(m, need_M=False, depth=0)` (Appendix A.1) proves exact peak memory **`1,399,656,882,711` words (`44.789 TB`)** $\le$ **`52.983 TB`** (`+8.194 TB` headroom; zero `slab_D`).
- Total: **`Row D = 12,281,427,427,509,162` ops**.
- Any Euclidean step with $\deg(q) > 1$ triggers an unconditional `ABORT` (bounded by `H2`).

### 6.2 Stage E: Cantor–Zassenhaus (`Z_tot = 32`)

For $d = \deg g(y) \in [1, 8]$ (if $d > 8$, `ABORT` with Poisson tail $< 3.44 \times 10^{-9}$), we split $g(y)$ using fresh random shifts $z \in \mathbb{F}_p$ via $\gcd(g(y), (y + z)^{(p-1)/2} - 1)$. Each pair of distinct roots separates with probability $\ge 1/2$ per trial (independent across fresh $z$). With at most $d \le 8$ distinct roots, at most `7` nontrivial splits are required; modeling each split as a geometric trial with success probability $\ge 1/2$, the failure probability within $Z_{\text{tot}} = 32$ trials is bounded by:
$$\Pr[\text{NB}(7, 1/2) > 32] = 2^{-32} \sum_{k=0}^{6} \binom{32}{k} = \frac{1{,}149{,}017}{4{,}294{,}967{,}296} = 0.0002675\ldots \le 0.000268.$$
Total Stage E ops are conservatively capped at **`Row E = 50,000,000,000` ops**.

### 6.3 Stage F: `O(1)`-RAM $2^{31}$ Direct Root Recovery (`1.282T`)

Given a root $y_0 \in \mathbb{F}_p^\times$ of $g(y)$ (so $y_0^{q_{\text{odd}}} = 1$):
1. Since $\gcd(2^{32}, q_{\text{odd}}) = 1$, compute $e = (2^{32})^{-1} \bmod q_{\text{odd}}$ and $t_0 = y_0^e \in \mathbb{F}_p^\times$, so $t_0^{2^{32}} = y_0$.
2. Because $2^{32} \mid (p - 1)$, all $2^{32}$ roots of $t^{2^{32}} = y_0$ in $\mathbb{F}_p$ are $\{t_0 \omega_{2^{32}}^j : 0 \le j < 2^{32}\}$, paired as $\pm t_j$ since $-(t_0 \omega_{2^{32}}^j) = t_0 \omega_{2^{32}}^{j + 2^{31}}$.
3. Loop $j = 0, \dots, 2^{31} - 1$ in $O(1)$ registers, evaluating the `298`-op `L(t_j)` and `L(-t_j)` (`2 * 298 * 2^{31} = 1,279,900,254,208` ops) and advancing $t_j = t_{j-1} \cdot \omega_{2^{32}}$ (`2^{31} = 2,147,483,648` FMULs) until `L(t_j) == L(-t_j)`.
4. Map $(t_j, -t_j)$ to canonical `(nk_1, rho_1)` and `(nk_2, rho_2)` (`5` `INV5` calls = `5 * 400 = 2,000` ops + `20,000`-op allowance covering $y_0^e$ exponentiation, $\omega_{2^{32}}$ derivation, distinctness/canonical checks, and exact Orchard `r = 11` compression check = `+22,000` ops).
- **`Row F = 1,282,047,759,856` ops** (zero `Q_0` storage, zero `sqrt`, zero second GCD).

---

## 7. Complete Operation Ledger, Ceiling Checks, & Probability Bound

| Stage | Primitive Operations | Share of `N_max` |
| --- | ---: | ---: |
| Preprocessing cap | `1,000,000` | `0.000%` |
| Stage B (`F_{p^2}` eval + `10*N` + `X_cost`) | `466,447,675,424,768` | `1.026%` |
| Stage C (`C_init + Graeffe + 184 sq + C_exit`) | `32,708,182,782,509,056` | `71.953%` |
| Stage D (1D Half-GCD, `k=0..30`, `M_1` reuse `depth >= 1`) | `12,281,427,427,509,162` | `27.017%` |
| Stage E (CZ, `Z_tot = 32`, `d <= 8`) | `50,000,000,000` | `0.000%` |
| Stage F (`2^31` scan + `2^31` `t_j` step + `5 INV5` + `20k` setup/verify) | `1,282,047,759,856` | `0.003%` |
| **`N_max` Total** | **`45,457,389,934,202,842`** | **`100.000%`** |

- **`time_log2`:** Exact integer check confirms $(N_{\max})^{100000} \le 447^{100000} \cdot 2^{4653124}$ and $(N_{\max})^{100000} > 447^{100000} \cdot 2^{4653123}$, so `time_log2 = 46.53124`.
- **`memory_log2_bytes`:** Exact integer check confirms $(52{,}982{,}717{,}087{,}744)^{100000} \le 2^{4559059}$ and $> 2^{4559058}$, so `memory_log2_bytes = 45.59059`.
- **Normalized Score:** `46.53124 + (45.59059 - 20) = 72.12183` (**`-0.02335` bits** below `#1 accepted` `0c5e9659` `72.14518`, **`-0.00202` bits** below `#2` `bce48511` `72.12385`, `+0.05372` above `#1 review` `19a955ea` `72.06811`).

### Success Probability (`>= 0.3922 > 0.39`)

Under declared heuristics `H1-random-polynomial-qr-root` and `H2-normal-degree-sequence`:
- Baseline probability that a random degree-$m$ polynomial has at least one nonzero QR root: $1 - e^{-1/2} \ge 0.393469$.
- Deduct `P(Poisson(1/2) > 8) < 3.44e-9` (abort when $d > 8$).
- Deduct singularity probability ($M_1(x) = 0$ at any of $N$ evaluation points; $M_2$ is never inverted): $\le 2N / p < 2^{-214}$.
- Deduct Cantor–Zassenhaus failure ($Z_{\text{tot}} = 32$, $d \le 8$): $\le 0.000268$.
- Deduct `H2` non-normal Euclidean step abort: $\delta_{\text{normal}} = 0.001$.
- **Lower bound:** $p_{\text{succ}} \ge 0.393469 - 0.001 - 0.000268 - 10^{-8} = 0.392201 > \mathbf{0.3922} > 0.39$.

### Limitations & Sensitivity

- `H1` and `H2` are unproved for the fixed algebraic line $L^{(0)}$ at degree $m = 381{,}469{,}726{,}562$. The organizer experiment `experiments/exp_r11.py` only emits canonical $(L^{(0)}(t), L^{(0)}(-t))$ pairs for single-bit parity null-checking (plus a round-1 capacity invariant assertion) and does **not** test `H1` or `H2`.
- Appendix A scripts are analytical self-verification scripts embedded in this document; they are not declared as organizer-executed experiments.
- If the effective QR-root rate were $0.98\times$ nominal, $p_{\text{succ}}$ would fall to $\approx 0.386 < 0.39$, requiring a second line (`+1.0` bit time).
- `time_log2` and `memory_log2_bytes` hold **unconditionally** (no reliance on `H1` or `H2`) because Stage D aborts on any $\deg(q) > 1$ step and Stage E runs a fixed budget $Z_{\text{tot}} = 32$.

---

## Appendix A. Self-Contained Executable Verification Scripts

Every script below is pure Python standard library (A.3 searches upward for `verifier/poseidon.py` from the extraction path, or accepts an optional repo-root CLI argument) and reproduces every number and bit-exact claim in this document verbatim.

### Appendix A.1: `verify_r11_ledger.py` — Exact Op Ledger, Coupled Stage D Arena Peak & Ceiling Checks

```python
import math
from functools import lru_cache

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
R = 11
C_R = 216 + 21 * R
M = (5 ** (R + 6) - 1) // 2
N = 257 * 3 * (1 << 29)
Q_ODD = (P - 1) >> 32

assert P - 1 == (1 << 32) * Q_ODD
assert Q_ODD.bit_length() == 223 and Q_ODD.bit_count() == 46
assert (P - 1) % (3 * (1 << 30)) == 0
assert (P ** 2 - 1) % (2 * N) == 0
assert M < N

# 4-pass 8|8|8|(5+3) h = 3 * 2^29 with explicit 2.0 ops/pt/pass inter-pass twiddles
h_opt = 29 * 1.5 - 1.0 + 8 / 3 + 8.0 + 3 * 2.0 + 0.5
h_opt_half = 28 * 1.5 - 1.0 + 8 / 3 + 8.0 + 3 * 2.0 + 0.5
# Rader-257: FWD=6017+769, INV=6020+769+256 static-RAM kernel loads
r_opt_f = (6017 + 769) / 257.0
r_opt_i = (6020 + 769 + 256) / 257.0
r_opt_avg = 0.5 * (r_opt_f + r_opt_i)
tw_o2 = 1.00

X_OPT = h_opt + r_opt_avg + tw_o2
X_COST = int(math.ceil(N * X_OPT))
X_HALF = int(math.ceil((N // 2) * (h_opt_half + r_opt_avg + tw_o2)))

@lru_cache(maxsize=None)
def xd_spec(L):
    best = None
    for a in range(1, 34):
        for mult, extra in [(1, 0.0), (3, 8 / 3), (257, r_opt_avg), (771, r_opt_avg + 8 / 3)]:
            if mult % 3 == 0 and a > 32:
                continue
            if mult == 1 and a == 33:
                extra = 4.0
            n = mult << a
            if n < L or (P ** 2 - 1) % n != 0:
                continue
            if mult == 1 and a <= 32 and (P - 1) % n != 0:
                continue
            ps = math.ceil(a / 8)
            opt = a * 1.5 - 1.0 + ps * 2.0 + max(0, ps - 1) * 2.0 + extra + 0.5
            tot = int(math.ceil(n * opt))
            if best is None or tot < best[0]:
                best = (tot, n, opt)
    return best

@lru_cache(maxsize=None)
def hgcd_opt(d, need_M=True, depth=0):
    if d <= 256:
        return 3 * d * d
    s = d // 2
    ops = hgcd_opt(s, True, depth + 1)
    xs_tot, xs_n, _ = xd_spec(s + 1)
    ops += 12 * xs_tot + 20 * xs_n + 8 * s
    ops += hgcd_opt(s, True, depth + 1)
    if need_M:
        ops += (8 * xs_tot if depth >= 1 else 12 * xs_tot) + 40 * xs_n
    else:
        ops += 12 * xs_tot + 20 * xs_n
    return ops

@lru_cache(maxsize=None)
def sim_stage_d(d, need_M=True, depth=0):
    if d <= 256:
        return 4 * d
    s = d // 2
    s2 = s // 2
    _, xs_n, _ = xd_spec(s + 1)
    cache = need_M and (depth >= 1)
    p1 = 2 * s + sim_stage_d(s, True, depth + 1)
    p2 = 3 * s + (5 * xs_n if cache else 4 * s2 + xs_n)
    m1_live = 4 * xs_n if cache else (4 * s2 if need_M else 0)
    p3 = (s + m1_live) + sim_stage_d(s, True, depth + 1)
    p4 = (m1_live + 4 * s2 + 2 * xs_n) if need_M else p2
    return max(p1, p2, p3, p4)

L_OPS = 298
L_OPS_FP2 = 1031
row_b = int(math.ceil(N * (2 * (L_OPS + 128 * L_OPS_FP2) / 257.0))) + 10 * N + X_COST
c_init = X_COST + 38 * 8 * N + 8 * X_COST
graeffe = 31 * (4 * X_HALF + X_COST + int(math.ceil(10.5 * N)))
sq_4 = 184 * (4 * X_COST + 25 * N) + 45 * 9 * N
c_exit = X_COST + 2 * N
row_c = c_init + graeffe + sq_4 + c_exit
row_d = sum(hgcd_opt(M >> k, False, 0 if k == 0 else 1) for k in range(32) if (M >> k) > 256)
peak_d_words = sim_stage_d(M, False, 0)
row_e = 50_000_000_000
row_f = 2 * L_OPS * (1 << 31) + (1 << 31) + 5 * 400 + 20_000
row_prep = 1_000_000
nmax = row_b + row_c + row_d + row_e + row_f + row_prep
mem_bytes = 4 * N * 32 + 524_288

assert peak_d_words == 1_399_656_882_711 and peak_d_words <= 4 * N
assert row_b == 466_447_675_424_768
assert row_c == 32_708_182_782_509_056
assert row_d == 12_281_427_427_509_162
assert row_f == 1_282_047_759_856
assert nmax == 45_457_389_934_202_842
assert mem_bytes == 52_982_717_087_744

def check_ceil_log2(num, den, target_k):
    assert (num ** 100000) <= (den ** 100000) * (1 << target_k)
    assert (num ** 100000) > (den ** 100000) * (1 << (target_k - 1))

check_ceil_log2(nmax, C_R, 4653124)
check_ceil_log2(mem_bytes, 1, 4559059)
check_ceil_log2(row_prep, C_R, 1112744)
print("PASS verify_r11_ledger.py: all exact sums, coupled Stage D peak, and 100,000th-power ceilings verified!")
```

### Appendix A.2: `verify_rader257_and_mont.py` — Fused Real-to-Hermitian Rader-257 & Exact `4.0 * N` RNS-Montgomery

```python
import random

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
G_PALLAS = 5
ALPHA = 5
assert pow(ALPHA, (P - 1) // 2, P) == P - 1

def fp2_add(x, y): return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)
def fp2_mul(x, y):
    a, b = x; c, d = y
    ac = (a * c) % P; bd = (b * d) % P
    return ((ac + ALPHA * bd) % P, ((a + b) * (c + d) - ac - bd) % P)
def fp2_pow(x, e):
    r = (1, 0); b = x
    while e > 0:
        if e & 1: r = fp2_mul(r, b)
        b = fp2_mul(b, b); e >>= 1
    return r
def fp2_inv(x):
    a, b = x
    d = pow((a * a - ALPHA * b * b) % P, -1, P)
    return ((a * d) % P, (-b * d) % P)

Z257 = next(fp2_pow((c0, 1), (P * P - 1) // 257) for c0 in range(1, 50)
            if fp2_pow((c0, 1), (P * P - 1) // 257) != (1, 0))
assert fp2_pow(Z257, 257) == (1, 0) and fp2_pow(Z257, P) == fp2_inv(Z257)
G257 = 3
perm = [pow(G257, i, 257) for i in range(256)]
W128 = pow(G_PALLAS, (P - 1) // 128, P)
PSI256 = pow(G_PALLAS, (P - 1) // 256, P)
INV128 = pow(128, -1, P)
INV257 = pow(257, -1, P)

BR128 = [int(f"{i:07b}"[::-1], 2) for i in range(128)]

def ntt128_cyc(a, inv=False):
    a = list(a); ops = 0
    if not inv:
        length = 2
        while length <= 128:
            half = length >> 1; step = pow(W128, 128 // length, P)
            for s in range(0, 128, length):
                u = a[s]; v = a[s + half]
                a[s] = (u + v) % P; a[s + half] = (u - v) % P; ops += 2
                w = step
                for k in range(1, half):
                    u = a[s + k]; v = (a[s + k + half] * w) % P
                    a[s + k] = (u + v) % P; a[s + k + half] = (u - v) % P; ops += 3
                    w = (w * step) % P
            length <<= 1
    else:
        wi = pow(W128, -1, P); length = 128
        while length >= 2:
            half = length >> 1; step = pow(wi, 128 // length, P)
            for s in range(0, 128, length):
                u = a[s]; v = a[s + half]
                a[s] = (u + v) % P; a[s + half] = (u - v) % P; ops += 2
                w = step
                for k in range(1, half):
                    u = a[s + k]; v = a[s + k + half]
                    a[s + k] = (u + v) % P; a[s + k + half] = ((u - v) * w) % P; ops += 3
                    w = (w * step) % P
            length >>= 1
    return a, ops

def ntt128_nega_ct(a):
    a = list(a); ops = 0; m = 1; t = 128
    while m < 128:
        t >>= 1
        for i in range(m):
            j1 = 2 * i * t; s = pow(PSI256, BR128[m + i], P)
            for j in range(j1, j1 + t):
                u = a[j]; v = (a[j + t] * s) % P
                a[j] = (u + v) % P; a[j + t] = (u - v) % P; ops += 3
        m <<= 1
    return a, ops

def ntt128_nega_gs(a):
    psi_inv = pow(PSI256, -1, P); a = list(a); ops = 0; t = 1; m = 128
    while m > 1:
        h = m >> 1; j1 = 0
        for i in range(h):
            s = pow(psi_inv, BR128[h + i], P)
            for j in range(j1, j1 + t):
                u = a[j]; v = a[j + t]
                a[j] = (u + v) % P; a[j + t] = ((u - v) * s) % P; ops += 3
            j1 += 2 * t
        t <<= 1; m = h
    return a, ops

cos_vals = [fp2_pow(Z257, perm[j])[0] for j in range(128)]
sin_vals = [fp2_pow(Z257, perm[j])[1] for j in range(128)]
k_cos_hat = [(v * INV128) % P for v in ntt128_cyc([cos_vals[BR128[i]] for i in range(128)])[0]]
k_sin_hat = [(v * INV128) % P for v in ntt128_nega_ct(sin_vals)[0]]
k_cos_inv = [(v * 2 * INV257) % P for v in k_cos_hat]
k_sin_inv = [(v * (-2 * ALPHA) * INV257) % P for v in k_sin_hat]

def rader257_fwd(x):
    ops = 0; s = x[0]; ep = [0] * 128; em = [0] * 128
    for i in range(128):
        a = x[perm[i]]; b = x[perm[i + 128]]
        ev = (a + b) % P; od = (a - b) % P; s = (s + ev) % P; ops += 3
        ep[BR128[(-i) % 128]] = ev
        if i == 0: em[0] = od
        else: em[128 - i] = (-od) % P; ops += 1
    eh, o1 = ntt128_cyc(ep, False)
    re_br, o2 = ntt128_cyc([(eh[i] * k_cos_hat[i]) % P for i in range(128)], True); ops += 128
    re = [(x[0] + re_br[BR128[k]]) % P for k in range(128)]; ops += 128
    sh, o3 = ntt128_nega_ct(em)
    im, o4 = ntt128_nega_gs([(sh[i] * k_sin_hat[i]) % P for i in range(128)]); ops += 128
    return s, re, im, ops + o1 + o2 + o3 + o4

def rader257_inv(y0, re, im):
    ops = 0; s_re = 0; ep = [0] * 128; em = [0] * 128
    for k in range(128):
        s_re = (s_re + re[k]) % P; ops += 1
        ep[BR128[(-k) % 128]] = re[k]
        if k == 0: em[0] = im[0]
        else: em[128 - k] = (-im[k]) % P; ops += 1
    eh, o1 = ntt128_cyc(ep, False)
    ev_br, o2 = ntt128_cyc([(eh[i] * k_cos_inv[i]) % P for i in range(128)], True); ops += 128
    sh, o3 = ntt128_nega_ct(em)
    od, o4 = ntt128_nega_gs([(sh[i] * k_sin_inv[i]) % P for i in range(128)]); ops += 128
    y0_s = (y0 * INV257) % P; ops += 1
    x = [0] * 257; x[0] = (y0_s + (2 * INV257) * s_re) % P; ops += 2  # 1 FMUL + 1 FADD
    for i in range(128):
        e_i = (y0_s + ev_br[BR128[i]]) % P; o_i = od[i]
        x[perm[i]] = (e_i + o_i) % P; x[perm[i + 128]] = (e_i - o_i) % P; ops += 3
    return x, ops + o1 + o2 + o3 + o4

rng = random.Random(11)
xr = [rng.randrange(P) for _ in range(257)]
y0, re, im, op_f = rader257_fwd(xr)
xrec, op_i = rader257_inv(y0, re, im)
assert y0 == sum(xr) % P and xrec == xr
assert op_f == 6017 and op_i == 6020
for k in (0, 1, 63, 127):
    e = perm[k]; acc = (0, 0)
    for j in range(257):
        zj = fp2_pow(Z257, (j * e) % 257)
        acc = fp2_add(acc, ((xr[j] * zj[0]) % P, (xr[j] * zj[1]) % P))
    assert (re[k], im[k]) == acc

def poly_mul_mod(a, b, mod):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b): res[i + j] = (res[i + j] + ai * bj) % P
    while len(res) >= len(mod):
        c = res.pop()
        if c:
            off = len(res) - len(mod) + 1
            for i in range(len(mod) - 1): res[off + i] = (res[off + i] - c * mod[i]) % P
    return res + [0] * (len(mod) - 1 - len(res))

def pack_fwd(poly, neg=False):
    xp = poly + [0] * (257 - len(poly))
    if neg: xp = [((-v) % P if (j & 1) else v) for j, v in enumerate(xp)]
    s, re, im, _ = rader257_fwd(xp)
    out = [s]
    for k in range(128): out += [re[k], im[k]]
    return out

def pack_inv(pk, neg=False):
    x, _ = rader257_inv(pk[0], pk[1::2], pk[2::2])
    if neg: x = [((-v) % P if (j & 1) else v) for j, v in enumerate(x)]
    return x

M_poly = [rng.randrange(P) for _ in range(236)] + [1]
M1 = pack_fwd(M_poly, False); M2 = pack_fwd(M_poly, True)
J1 = [(-pow(M1[0], -1, P)) % P] + [0] * 256
for k in range(128):
    iv = fp2_inv((M1[1 + 2 * k], M1[2 + 2 * k]))
    J1[1 + 2 * k], J1[2 + 2 * k] = (-iv[0]) % P, (-iv[1]) % P
R1 = [P - 1] + [0] * 256 + [1]
y_init = [0, 1] + [0] * 234
A0 = poly_mul_mod(y_init, R1, M_poly)
A1 = pack_fwd(A0, False); A2 = pack_fwd(A0, True)
R1_inv_O2 = pow(P - 2, -1, P)
Z_P = [fp2_pow(Z257, i) for i in range(257)]
exp_val = 1
for b in (0, 1, 0, 1):
    T1 = [(A1[0] * A1[0] * J1[0]) % P] + [0] * 256
    for k in range(128):
        sq = fp2_mul((A1[1 + 2 * k], A1[2 + 2 * k]), (A1[1 + 2 * k], A1[2 + 2 * k]))
        if b: sq = fp2_mul(sq, Z_P[perm[k]])
        T1[1 + 2 * k], T1[2 + 2 * k] = fp2_mul(sq, (J1[1 + 2 * k], J1[2 + 2 * k]))
    T2 = pack_fwd(pack_inv(T1, False), True)
    sq0 = (A2[0] * A2[0] * (P - 1 if b else 1)) % P
    C2 = [((sq0 + T2[0] * M2[0]) * R1_inv_O2) % P] + [0] * 256
    for k in range(128):
        sq = fp2_mul((A2[1 + 2 * k], A2[2 + 2 * k]), (A2[1 + 2 * k], A2[2 + 2 * k]))
        if b:
            zr, zi = Z_P[perm[k]]
            sq = fp2_mul(sq, ((-zr) % P, (-zi) % P))
        num = fp2_add(sq, fp2_mul((T2[1 + 2 * k], T2[2 + 2 * k]), (M2[1 + 2 * k], M2[2 + 2 * k])))
        C2[1 + 2 * k], C2[2 + 2 * k] = (num[0] * R1_inv_O2) % P, (num[1] * R1_inv_O2) % P
    Cp = pack_inv(C2, True)
    assert all(c == 0 for c in Cp[236:])
    A1 = pack_fwd(Cp, False); A2 = C2
    exp_val = 2 * exp_val + b
T1 = [(A1[0] * J1[0]) % P] + [0] * 256
for k in range(128):
    T1[1 + 2 * k], T1[2 + 2 * k] = fp2_mul((A1[1 + 2 * k], A1[2 + 2 * k]), (J1[1 + 2 * k], J1[2 + 2 * k]))
T2 = pack_fwd(pack_inv(T1, False), True)
out2 = [((A2[0] + T2[0] * M2[0]) * R1_inv_O2) % P] + [0] * 256
for k in range(128):
    num = fp2_add((A2[1 + 2 * k], A2[2 + 2 * k]), fp2_mul((T2[1 + 2 * k], T2[2 + 2 * k]), (M2[1 + 2 * k], M2[2 + 2 * k])))
    out2[1 + 2 * k], out2[2 + 2 * k] = (num[0] * R1_inv_O2) % P, (num[1] * R1_inv_O2) % P
out_poly = pack_inv(out2, True)
assert all(c == 0 for c in out_poly[236:])
ref = [1] + [0] * 235; base = y_init; e = exp_val
while e:
    if e & 1: ref = poly_mul_mod(ref, base, M_poly)
    base = poly_mul_mod(base, base, M_poly); e >>= 1
assert out_poly[:236] == ref
print("PASS verify_rader257_and_mont.py: Rader-257 (6017/6020) and 4.0*N RNS-Montgomery y^21 mod M exact!")
```

### Appendix A.3: `verify_graeffe_and_line.py` — Non-Vacuous Graeffe Correspondence & `r = 11` `298`-Op Line Program

```python
import random, sys
from pathlib import Path

def find_repo_root():
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).resolve()
    cur = Path(__file__).resolve().parent
    for parent in (cur, *cur.parents):
        if (parent / "verifier" / "poseidon.py").is_file():
            return parent
    raise FileNotFoundError("Could not locate verifier/poseidon.py; pass repo root as argv[1]")

sys.path.insert(0, str(find_repo_root()))
from verifier.poseidon import P, digest, parameters

# 1. Non-vacuous Graeffe Q_0 -> Q_3 root correspondence over F_337 (337 - 1 = 2^4 * 21)
p_t, k_t, q_t = 337, 4, 21
def pmul(a, b, mod):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % mod
    return r
def peval(poly, x, mod):
    a = 0
    for c in reversed(poly): a = (a * x + c) % mod
    return a
qnrs = [x for x in range(2, 50) if pow(x, (p_t - 1) // 2, p_t) == p_t - 1][:2]
q0 = [1]
for rt in (4, 9, qnrs[0], qnrs[1]): q0 = pmul(q0, [(-rt) % p_t, 1], p_t)
q0 = pmul(q0, [(-qnrs[0]) % p_t, 0, 1], p_t)
qi = q0
for _ in range(k_t - 1):
    d = len(qi) - 1
    pm = [c if i % 2 == 0 else (-c) % p_t for i, c in enumerate(qi)]
    prod = pmul(qi, pm, p_t)
    sg = 1 if d % 2 == 0 else p_t - 1
    qi = [(prod[2 * i] * sg) % p_t for i in range(d + 1)]
y_roots = {y for y in range(1, p_t) if peval(qi, y, p_t) == 0 and pow(y, q_t, p_t) == 1}
assert y_roots == {pow(4, 8, p_t), pow(9, 8, p_t)}
e_inv = pow(8, -1, q_t)
w16 = pow(10, q_t, p_t)
rec = set()
for y0 in y_roots:
    u0 = pow(y0, e_inv, p_t)
    for j in range(8):
        cand = (u0 * pow(w16, 2 * j, p_t)) % p_t
        if peval(q0, cand, p_t) == 0: rec.add(cand)
assert rec == {4, 9}

# 2. Exact r=11 298-op bypass + Grassi sparse line program vs verifier/poseidon.py:digest(..., 11)
constants, mds = parameters()
R = 11
INV5 = pow(5, -1, P - 1)
def mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def mv(A, v): return [sum(A[i][j] * v[j] for j in range(3)) % P for i in range(3)]
a00,a01,a02=mds[0]; a10,a11,a12=mds[1]; a20,a21,a22=mds[2]
det = (a00*(a11*a22-a12*a21)-a01*(a10*a22-a12*a20)+a02*(a10*a21-a11*a20)) % P
id_ = pow(det, -1, P)
M_inv = [[(a11*a22-a12*a21)*id_%P,(a02*a21-a01*a22)*id_%P,(a01*a12-a02*a11)*id_%P],
         [(a12*a20-a10*a22)*id_%P,(a00*a22-a02*a20)*id_%P,(a02*a10-a00*a12)*id_%P],
         [(a10*a21-a11*a20)*id_%P,(a01*a20-a00*a21)*id_%P,(a00*a11-a01*a10)*id_%P]]
al = M_inv[2]
assert al[1] != 0 and al[2] != 0
be = (pow((1 << 65) + constants[0][2], 5, P) + sum(al[j] * constants[1][j] for j in range(3))) % P
k_sl = (-al[0] * pow(al[1], -1, P)) % P
y2c = (be * pow(al[2], -1, P)) % P
A2 = [(mds[i][0] + mds[i][1] * pow(k_sl, 5, P)) % P for i in range(3)]
B2 = [(mds[i][2] * pow(y2c, 5, P)) % P for i in range(3)]
P_mat = [[1,0,0],[0,1,0],[0,0,1]]; e_tr = list(constants[60]); sparse = []
for idx in range(4 + R - 1, 3, -1):
    Mc = mm(P_mat, mds); a,b,c,d = Mc[1][1],Mc[1][2],Mc[2][1],Mc[2][2]
    i2 = pow((a*d - b*c) % P, -1, P)
    Mpi = [[1,0,0],[0,d*i2%P,-b*i2%P],[0,-c*i2%P,a*i2%P]]
    Mp = [[1,0,0],[0,a,b],[0,c,d]]; Mh = mm(Mc, Mpi)
    rc0 = (e_tr[0] - Mh[0][1]*e_tr[1] - Mh[0][2]*e_tr[2]) % P
    cp = mv(Mp, constants[idx]); cp[1] = (cp[1] + e_tr[1]) % P; cp[2] = (cp[2] + e_tr[2]) % P
    sparse.append((rc0, Mh)); e_tr = cp; P_mat = Mp
sparse.reverse(); M_r3 = mm(P_mat, mds)
rng = random.Random(202612)
for _ in range(100):
    t = rng.randrange(P); t15 = pow(t, INV5, P)
    u = mv(M_inv, [(t15 - constants[1][0]) % P, (k_sl*t15 - constants[1][1]) % P, (y2c - constants[1][2]) % P])
    nk = (pow(u[0], INV5, P) - constants[0][0]) % P
    rho = (pow(u[1], INV5, P) - constants[0][1]) % P
    d_ref = int.from_bytes(digest(nk.to_bytes(32, "little") + rho.to_bytes(32, "little"), R), "little")
    st = [(A2[i]*t + B2[i] + constants[2][i]) % P for i in range(3)]
    st = [(x + constants[3][j]) % P for j, x in enumerate(mv(mds, [pow(x, 5, P) for x in st]))]
    st = [(x + e_tr[j]) % P for j, x in enumerate(mv(M_r3, [pow(x, 5, P) for x in st]))]
    for rc0, Mh in sparse:
        x0 = pow(st[0], 5, P)
        st = [(Mh[0][0]*x0 + Mh[0][1]*st[1] + Mh[0][2]*st[2] + rc0) % P,
              (Mh[1][0]*x0 + st[1]) % P, (Mh[2][0]*x0 + st[2]) % P]
    for idx in range(60, 64):
        if idx > 60: st = [(st[j] + constants[idx][j]) % P for j in range(3)]
        st = [pow(x, 5, P) for x in st]
        if idx < 63: st = mv(mds, st)
    assert d_ref == sum(mds[0][j] * st[j] for j in range(3)) % P
print("PASS verify_graeffe_and_line.py: non-vacuous Graeffe correspondence + 100/100 r=11 digest parity!")
```
