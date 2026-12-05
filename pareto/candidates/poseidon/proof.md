# Full 56-Partial-Round Orchard Poseidon (`poseidon-orchard-r56-prefix-v1`): 806-Field-Op Equivalent Step Map and 5-Way Tree-AND Distinguished-Point Collision Search

## 1. Target, Scope, and Summary of Claims

This submission specifies a classical ordinary-collision algorithm for **`poseidon-orchard-r56-prefix-v1`**: the complete deployed `halo2_poseidon 0.2.0` `P128Pow5T3` `ConstantLength<2>` sponge hash over the 255-bit Pallas prime field
$$p = \texttt{0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001} = 2^{254} + \delta,$$
with $p - 1 = 2^{32} \cdot 3 \cdot q_{221}$ ($\gcd(5, p-1) = 1$, so $x \mapsto x^5$ is a bijection on $\mathbb{F}_p$).

- **Message domain:** Exactly two canonical Pallas field elements $(nk, \rho) \in [0, p)^2$, encoded as two 32-byte little-endian integers (64 bytes total; modular aliases $\ge p$ are rejected).
- **Initialization and schedule:** State $[nk, \rho, 2^{65}]$ processed through the exact deployed 64-round permutation: full rounds $0\text{--}3$, all $r = 56$ partial rounds $4\text{--}59$ ($x \mapsto x^5$ on lane 0 only), and full rounds $60\text{--}63$, using the pinned deployed round constants $\mathrm{RC}[0..63]$ and $3 \times 3$ MDS matrix $M$ (`pareto/orchard-pallas-constants.json`, `verifier/poseidon.py:digest`).
- **Digest and relation:** Output is final state coordinate 0 in canonical 32-byte little-endian encoding. An ordinary collision is a pair of distinct canonical 64-byte messages $m_1 \neq m_2$ with $\mathrm{digest}(m_1, 56) = \mathrm{digest}(m_2, 56)$.
- **Cost model and projection:** `orchard-field-ram-v2` with reference compression unit $C(56) = 216 + 21 \cdot 56 = 1392$, and normalized projection `hashsmash-orchard-tm-v1` (pinned SHA-256 `497b0e3c33b57ab31fa79c957c22290327c50238793754184d48c93a86e363d7`, 1 MiB $= 2^{20}$ B floor).
- **Baseline and execution disclosure:** The claim field `baseline_improved = "poseidon-orchard-r56-nominal-v2"` is the schema-required reference identifier for the organizer's nominal 127-bit security reference (`127.0`), which is not a qualified baseline. **No full $r = 56$ collision was executed or found** (the work budget is $\approx 2^{126.21}$ target compressions); therefore `certificates/manifest.json` is intentionally empty.

| Claim Field | Value | Exact Certified Derivation |
| --- | ---: | --- |
| `rounds` | `56` | Full deployed `4F + 56P + 4F` schedule |
| `claim.time_log2` | `126.20651` | Exact $\log_2(\mathrm{total\_ops} / 1392) = 126.206508365281474\dots$ (rounded up) |
| `claim.memory_log2_bytes` | `20.0` | Counted total $1{,}048{,}544 \le 1{,}048{,}576 = 2^{20}$ bytes (0 memory penalty) |
| `normalizedTimeMemoryLog2` | `126.20651` | $126.20651 + \max(0, 20.0 - 20.0)$ |
| `claim.preprocessing_log2` | `13.56` | Exact $\log_2(2^{24} / 1392) = 13.557056\dots$ (rounded up; also included in `time_log2`) |
| `claim.success_probability` | `0.39` | Proved random-function lower bound $0.390000100000 > 0.39$ under `H1-random-walk-map` |
| `claim.nonuniform_advice_log2_bytes` | `0.0` | All step constants derived deterministically from pinned target constants during Phase 0 |

### Key Technical Contributions

1. **806-Field-Op Equivalent Step Map (`12*r + 134`):** Combining a 2-round algebraic bypass line $L^{(0)}(T)$, backward-pushed sparse partial rounds with constant-shift absorption, full per-lane diagonal MDS normalization, and a newly exploited **global input-scaling degree of freedom** $c_{\mathrm{opt}} \in \mathbb{F}_p^\times$ ($r + 17$ scaling parameters eliminating $r + 17$ multiplications), we normalize the final Round 63 output row to $w_0 + r_{63,m_1} w_1 + w_2$ (with $r_{63,m_2} = 1$ identically). This reduces the exact field-operation count per permutation step from $12r + 135 = 807$ down to **$12r + 134 = 806$ field operations**, bit-exact equivalent to a nonzero scalar multiple of `verifier/poseidon.py:digest(..., 56)`.
2. **5-Way Tree-Ordered Bitwise-AND Distinguished-Point Filter:** Grouping five consecutive walk outputs $(x_1, \dots, x_5)$ in a 5-register ring and computing $a = x_1 \mathbin{\&} x_2$, $b = x_3 \mathbin{\&} x_4$, $c = a \mathbin{\&} b$, $d = c \mathbin{\&} x_5$ tests all five outputs for $x_i < \Delta$ in 6 fast-path word ops (`1.20` ops/step) with zero false negatives. Because $c$ is already materialized in a register, a 5-way false hit ($p_5 \approx 0.02764$) resolves in **6 inline ops** with zero extra jumps, achieving $\approx 1.234$ DP ops/step (including false-hit caps) while checking slots in strict chronological order `1..5`.
3. **100%-Inline Immediate RAM Layout & Unified-Budget Recovery Proof:** Every one of the $U = 20$ unrolled walk copies of `STEP` plus 1 standalone recovery copy embeds all 328 256-bit constants directly as inline instruction immediates (eliminating any shared constant-ROM indirection assumption), paired with aligned 64-byte lossless DP records and a deterministic worst-case hash-probe budget. A single unified step budget $B$ covers both walk and lockstep recovery via a 10-line sequential stochastic domination proof requiring zero unproved independence assumptions.

---

## 2. Exact `12*r + 134 = 806` Field-Op Equivalent Step Map (`STEP`)

Let $H_{56}(nk, \rho) \in \mathbb{F}_p$ denote the exact output field element of `verifier/poseidon.py:permute((nk, rho, 2^65), 56)[0]`. We construct an injective map $\phi: \mathbb{F}_p \hookrightarrow \mathbb{F}_p^2$ and a nonzero scalar $\mathrm{out\_scale} \in \mathbb{F}_p^\times$ such that $F(T_s) = \mathrm{out\_scale} \cdot H_{56}(\phi(T_s))$ is evaluated in **exactly 806 Pallas field additions and multiplications**.

### 2.1 Two-Round Algebraic Bypass Line $L^{(0)}$ (`j_fix = 0`)

In Round 0, the state entering the S-box is $(nk + \mathrm{RC}[0][0],\; \rho + \mathrm{RC}[0][1],\; 2^{65} + \mathrm{RC}[0][2])$. Setting $u_0 = (nk + \mathrm{RC}[0][0])^5$, $u_1 = (\rho + \mathrm{RC}[0][1])^5$, and $c_{2,5} = (2^{65} + \mathrm{RC}[0][2])^5 \bmod p$, the state entering the Round 1 S-box is
$$z = M \begin{pmatrix} u_0 \\ u_1 \\ c_{2,5} \end{pmatrix} + \mathrm{RC}[1] \in \mathbb{F}_p^3.$$
Because $M$ is invertible, the third row $w = (M^{-1})_{2,:}$ satisfies the single affine constraint
$$w_0 z_0 + w_1 z_1 + w_2 z_2 = c_{2,5} + \sum_{k=0}^{2} w_k \mathrm{RC}[1][k] \equiv K_{\mathrm{rhs}} \pmod p.$$
Fix $z_0 = z_{0,\mathrm{fix}} = K_{\mathrm{rhs}} w_0^{-1} \bmod p$ and set $z_1 = (-w_2 w_1^{-1}) z_2 \equiv \mathrm{ratio}_{12} \cdot z_2 \pmod p$. For every $z_2 \in \mathbb{F}_p$, this triple satisfies $(M^{-1}(z - \mathrm{RC}[1]))_2 = c_{2,5}$, and since $\gcd(5, p-1) = 1$ with $d_{\mathrm{inv}} = 5^{-1} \bmod (p-1)$, the preimage
$$u = M^{-1}(z - \mathrm{RC}[1]), \qquad nk = u_0^{d_{\mathrm{inv}}} - \mathrm{RC}[0][0], \qquad \rho = u_1^{d_{\mathrm{inv}}} - \mathrm{RC}[0][1]$$
is uniquely defined in $[0, p)^2$. Parameterizing by $T_{\mathrm{orig}} = z_2^5 \in \mathbb{F}_p$, the Round 1 S-box output is $(z_{0,\mathrm{fix}}^5,\; \mathrm{ratio}_{12}^5 T_{\mathrm{orig}},\; T_{\mathrm{orig}})$, so the state entering the Round 2 S-box is strictly affine in $T_{\mathrm{orig}}$:
$$s^{(2)}_{\mathrm{in}}(T_{\mathrm{orig}}) = p^{(2)} + q^{(2)} T_{\mathrm{orig}}, \qquad p^{(2)}_i = M_{i,0} z_{0,\mathrm{fix}}^5 + \mathrm{RC}[2][i], \quad q^{(2)}_i = M_{i,1} \mathrm{ratio}_{12}^5 + M_{i,2}.$$
Reparameterizing by $T_{\mathrm{new}} = p^{(2)}_0 + q^{(2)}_0 T_{\mathrm{orig}}$ and setting $\alpha^{(2)}_j = q^{(2)}_j (q^{(2)}_0)^{-1}$, $b_j = p^{(2)}_j (q^{(2)}_j)^{-1} q^{(2)}_0 - p^{(2)}_0$ for $j \in \{1, 2\}$, we obtain
$$s^{(2)}_{\mathrm{in}} = \mathrm{diag}(1, \alpha^{(2)}_1, \alpha^{(2)}_2) \cdot (T_{\mathrm{new}},\; T_{\mathrm{new}} + b_1,\; T_{\mathrm{new}} + b_2).$$
Finally, introducing an arbitrary nonzero global input scale $c \in \mathbb{F}_p^\times$ via $T_s = c \cdot T_{\mathrm{new}}$ yields
$$s^{(2)}_{\mathrm{in}} = \mathrm{diag}(c^{-1}, c^{-1} \alpha^{(2)}_1, c^{-1} \alpha^{(2)}_2) \cdot (T_s,\; T_s + c b_1,\; T_s + c b_2),$$
which requires **2 field additions** (`T_s + b1_s`, `T_s + b2_s`) to enter Round 2, while $\alpha^{(2)}_{\mathrm{eff}} = c^{-1} \alpha^{(2)}$ is absorbed into the Round 2 MDS matrix via $(a x)^5 = a^5 x^5$. Because $c, q^{(2)}_0, w_0, w_1, \det(M)$ are all nonzero and $x \mapsto x^5$ is a bijection on $\mathbb{F}_p$, the map $\phi: T_s \mapsto (nk, \rho) \in [0, p)^2$ is strictly injective.

### 2.2 Backward-Pushed Sparse Partial Rounds and Constant-Shift Absorption

For the $r = 56$ partial rounds (indices $4\text{--}59$), write any $3 \times 3$ matrix $M_{\mathrm{cur}}$ as
$$M_{\mathrm{cur}} = \begin{pmatrix} m_{00} & v^T \\ w & \hat{M} \end{pmatrix}, \qquad \hat{M} \in \mathbb{F}_p^{2 \times 2}.$$
Because $M$ is MDS, $\hat{M}$ is invertible at every step of the standard Grassi et al. sparse factorization:
$$M_{\mathrm{cur}} = \begin{pmatrix} 1 & 0 \\ 0 & \hat{M} \end{pmatrix} \underbrace{\begin{pmatrix} m_{00} & \hat{v}^T \\ w & I_2 \end{pmatrix}}_{S}, \qquad \hat{v}^T = v^T \hat{M}^{-1}.$$
Iterating $M_{\mathrm{cur}} \leftarrow \mathrm{diag}(1, \hat{M}) \cdot M$ backwards for $r = 56$ steps pushes all $2 \times 2$ blocks out of the partial rounds and merges their product into the Round 3 matrix $M_{\mathrm{round3}}$, leaving $r$ sparse arrow matrices $S_0, \dots, S_{55}$ of the form $(y, s_1, s_2) \mapsto (m_{00,r} y + \hat{v}_{r,0} s_1 + \hat{v}_{r,1} s_2,\; s_1 + w_{r,0} y,\; s_2 + w_{r,1} y)$.

For the round constants $\mathrm{RC}[4], \dots, \mathrm{RC}[60]$, let $H_{56} = I_3$ and recursively $H_k = \mathrm{diag}(1, (H_{k+1} M)_{1..2, 1..2})$ for $k = 55, \dots, 0$. Pushing the transformed constants $H_{k+1} c_k$ ($c_k = \mathrm{RC}[5+k]$ for $k < 55$, $c_{55} = \mathrm{RC}[60]$) across the partial-round lanes produces an accumulated shift $u = (u_0, u_1) \in \mathbb{F}_p^2$ on lanes $(1, 2)$ and scalar lane-0 constants $k_{\mathrm{partial}}[k]$:
- Starting from $u^{(0)} = (0, 0)$, for $k = 0, \dots, 55$: $k_{\mathrm{partial}}[k] = (H_{k+1} c_k)_0 - \hat{v}_{k,0} u^{(k)}_0 - \hat{v}_{k,1} u^{(k)}_1$, and $u^{(k+1)} = u^{(k)} - ((H_{k+1} c_k)_1, (H_{k+1} c_k)_2)$.
- At exit of partial round 55, lanes $(1, 2)$ are shifted by $+u^{(56)}$ relative to the true Round 60 input. **Constant-shift absorption** replaces $(s_1, s_2)$ by $(\tilde{s}_1, \tilde{s}_2) = (s_1 - u^{(56)}_0,\; s_2 - u^{(56)}_1)$ throughout all 56 partial rounds:
  1. Subtract $u^{(56)}$ from the Round 3 post-MDS constants: $\mathrm{rc}^{(3)}_{\mathrm{shifted}} = ((\mathrm{rc}^{(3)}_{\mathrm{new}})_0,\; (\mathrm{rc}^{(3)}_{\mathrm{new}})_1 - u^{(56)}_0,\; (\mathrm{rc}^{(3)}_{\mathrm{new}})_2 - u^{(56)}_1)$.
  2. Compensate the lane-0 update in each partial round $k$: $k_{\mathrm{shifted}}[k] = k_{\mathrm{partial}}[k] + \hat{v}_{k,0} u^{(56)}_0 + \hat{v}_{k,1} u^{(56)}_1$.
  3. Because lanes $(1, 2)$ undergo only additive updates $\tilde{s}_j \leftarrow \tilde{s}_j + w_{k,j} y$, the constant shift $-u^{(56)}$ passes linearly through all 56 partial rounds and cancels $+u^{(56)}$ identically at Round 60 entry, eliminating both post-partial-round additions.

### 2.3 Full Diagonal Normalization and Global Input Scaling $c_{\mathrm{opt}}$ (`807 -> 806` Field Ops)

For any diagonal matrix $D = \mathrm{diag}(d_0, d_1, d_2)$ with nonzero entries, propagating $D$ across the S-box layer obeys $(d_j x_j)^5 = d_j^5 x_j^5$, so rescaling the output of round $k$ by $D_k$ is compensated by right-multiplying round $k+1$'s linear layer by $D_k^{-5}$. We apply this across the entire permutation:
- **Full Round 2:** $M^{(2)}_{\mathrm{raw}} = M \cdot \mathrm{diag}(\alpha^{(2)}_{\mathrm{eff}})^5$, choose $d^{(2)}_i = (M^{(2)}_{\mathrm{raw},ii})^{-1}$ so $M^{(2)}_{\mathrm{norm},ii} = 1$, and $\mathrm{rc}^{(2)}_{\mathrm{norm},i} = d^{(2)}_i \mathrm{RC}[3][i]$.
- **Full Round 3:** $M^{(3)}_{\mathrm{raw}} = M_{\mathrm{round3}} \cdot \mathrm{diag}(d^{(2)})^{-5}$, choose $d^{(3)}_i = (M^{(3)}_{\mathrm{raw},ii})^{-1}$ so $M^{(3)}_{\mathrm{norm},ii} = 1$, and $\mathrm{rc}^{(3)}_{\mathrm{norm},i} = d^{(3)}_i \mathrm{rc}^{(3)}_{\mathrm{shifted},i}$.
- **Partial Rounds $k = 0, \dots, 55$:** Lanes $(1, 2)$ retain fixed scalings $(d^{(3)}_1, d^{(3)}_2)$ while lane 0 uses scaling $\gamma_0 = d^{(3)}_0$ and recursively $\gamma_{k+1} = \gamma_k^5 m_{00,k}^{-1} \bmod p$. Then the scaled lane-0 S-box output $y = (\gamma_k s_0)^5 = \gamma_k^5 s_0^5$ enters the next lane-0 state with coefficient $\gamma_{k+1} m_{00,k} \gamma_k^{-5} = 1$:
  $$s_0' = y + c_{1,k} s_1 + c_{2,k} s_2 + c_{k,k}, \qquad s_1' = s_1 + w_{1,k} y, \qquad s_2' = s_2 + w_{2,k} y,$$
  with $c_{1,k} = \gamma_{k+1} \hat{v}_{k,0} (d^{(3)}_1)^{-1}$, $c_{2,k} = \gamma_{k+1} \hat{v}_{k,1} (d^{(3)}_2)^{-1}$, $c_{k,k} = \gamma_{k+1} k_{\mathrm{shifted}}[k]$, $w_{1,k} = d^{(3)}_1 w_{k,0} \gamma_k^{-5}$, $w_{2,k} = d^{(3)}_2 w_{k,1} \gamma_k^{-5}$. Each partial round costs **12 field ops** (`3` muls for $y = s_0^5$, `2` muls + `3` adds for $s_0'$, `1` mul + `1` add for $s_1'$, `1` mul + `1` add for $s_2'$).
- **Full Rounds 60, 61, 62:** Starting from $d_{\mathrm{in}} = (\gamma_{56}, d^{(3)}_1, d^{(3)}_2)$, normalize each diagonal to $(1, 1, 1)$ via $d_{\mathrm{out},i} = (M_{\mathrm{raw},ii})^{-1}$ and absorb $d_{\mathrm{out}} \cdot \mathrm{RC}[\mathrm{idx}+1]$. Each full round costs **24 field ops** (`9` muls for three $x^5$, `6` off-diagonal muls, `6` adds, `3` RC adds).
- **Final Full Round 63 (Row 0 only):** The unscaled digest is $\sum_{j=0}^{2} r_{63,\mathrm{raw},j} w_j$ where $r_{63,\mathrm{raw},j} = M_{0,j} d_{\mathrm{in},j}^{-5}$. Multiplying the digest by $\mathrm{out\_scale} = r_{63,\mathrm{raw},0}^{-1}$ gives $w_0 + r_{63,m_1} w_1 + r_{63,m_2} w_2$.

**Eliminating $r_{63,m_2}$ via the $(r+17)$-th Scaling Degree of Freedom ($c_{\mathrm{opt}}$).**
Count all multiplicative scaling parameters across the circuit: $c$ (1), $d^{(2)}$ (3), $d^{(3)}$ (3), $\gamma_{1..56}$ (56), $d^{(60..62)}$ (9), and $\mathrm{out\_scale}$ (1) — total **$r + 17 = 73$ degrees of freedom**, whereas normalizing the diagonals of R2, R3, P0..P55, R60..R62 and $r_{63,m_0}$ uses only $r + 16 = 72$ constraints! Tracking the exact exponent of $c$ across all rounds:
- $d^{(2)}_i \propto c^5$, $d^{(3)}_i \propto c^{25}$, so $\gamma_0 \propto c^{25}$ and recursively $\gamma_k \propto c^{25 \cdot 5^k}$, whereas lanes $(1, 2)$ remain $d^{(3)}_1, d^{(3)}_2 \propto c^{25}$.
- Across full rounds 60, 61, 62, the exponents multiply by $5$ per round, giving entry exponents to Round 63 of $e_0 = 25 \cdot 5^{59} \bmod (p-1)$ on lane 0 and $e_1 = e_2 = 25 \cdot 5^3 = 3125$ on lanes $(1, 2)$.
- Therefore, scaling the input by $c$ multiplies $r_{63,m_2} = (M_{0,2} d_{\mathrm{in},2}^{-5}) / (M_{0,0} d_{\mathrm{in},0}^{-5})$ by $c^{E}$ with
  $$E = (5 e_0 - 5 e_2) \bmod (p - 1) = \texttt{0xf8ebad2b84e0d58bd2e0898765a7deb21620}.$$
- Since $\gcd(E, p - 1) = 96 = 2^5 \cdot 3$ and for the pinned Orchard constants at $c = 1$ we have $(r_{63,m_2}|_{c=1})^{(p-1)/96} \equiv 1 \pmod p$, the equation $c^E \equiv (r_{63,m_2}|_{c=1})^{-1} \pmod p$ is deterministically solvable over $\mathbb{F}_p$ via 5 Tonelli-Shanks square roots, 1 cube root ($3^{-1} \bmod (p-1)/3$), and 1 modular exponentiation! This yields the exact deterministic constants:
  - `z0_fix   = 0x2a78890d8503b228bfa6bd9b312401c7af4e02a6376ceebb003ef1138f67c72c`
  - `ratio_12 = 0x2c7faba34171da1588f7b79e77b9473833d06c5a97e743c7a3ef620ef0779ec3`
  - `c_opt    = 0x1776adec2db3886df1c0953233d24510fa54c15c516dde17d187aa0312dc6dd6`
  - `out_scale= 0x381f62c486e7ccf0ac2889d28281320002519b9d06162048c6f0cab8a2745074`
  - `b1_s     = 0x2d7a7630f8d610858762098e869eac86e752ee243b42ea96477eae73b8ccd79f`
  - `b2_s     = 0xc19707a0e1d97dc5ba1ffc2b30c437ade74444d918b146191c92efca0ca68a`
  - `r63_m1   = 0x13fcc2f6eb7e04bfd2783ac640149bdc46a48d8382e7c8515b28ed2bac578b3`
  - `r63_m2   = 1` (exact!)

### 2.4 Exact Operation and Immediate Count of `STEP`

| Component of `STEP` | Field Muls | Field Adds | Total Field Ops | Inline 256-Bit Immediates |
| --- | ---: | ---: | ---: | ---: |
| Input affine shift (`s1 = T_s + b1_s`, `s2 = T_s + b2_s`) | 0 | 2 | 2 | 2 |
| Full rounds 2, 3, 60, 61, 62 (5 rounds $\times$ `(9+6)` muls + `(6+3)` adds) | 75 | 45 | 120 | 45 |
| Partial rounds 4..59 (56 rounds $\times$ `(3+2+1+1)` muls + `(3+1+1)` adds) | 392 | 280 | 672 | 280 |
| Final Round 63 Row 0 (`3*3 + 1` muls + `2` adds; `r63_m2 = 1`) | 10 | 2 | 12 | 1 |
| **Total per `STEP`** | **477** | **329** | **806** | **328** |

**Equivalence Theorem.** For every $T_s \in \mathbb{F}_p$, $\mathrm{STEP}(T_s) = \mathrm{out\_scale} \cdot H_{56}(\phi(T_s)) \pmod p$. Since $\mathrm{out\_scale} \neq 0$ and $\phi$ is injective, any distinct pair $T_1 \neq T_2 \in \mathbb{F}_p$ with $\mathrm{STEP}(T_1) = \mathrm{STEP}(T_2)$ maps to canonical inputs $\phi(T_1) \neq \phi(T_2) \in [0, p)^2$ with identical full 255-bit Orchard digests. Functional equivalence and the exact count `806` are independently verified by the declared experiment `experiment:eval806-equivalence-and-mask-v1` (which derives all 328 constants from the pinned Orchard constants and lets the organizer's unmodified `verifier/poseidon.py:digest(..., 56)` check 256 seeded 8-bit digest-match pairs).

---

## 3. Complete Algorithm Specification and Machine Model (`orchard-field-ram-v2`)

### 3.1 Machine Convention (`H2-inline-immediate-ram`)

We work in the `orchard-field-ram-v2` classical probabilistic Pallas field RAM with 256-bit words and 24 architectural 256-bit registers (`r0..r4` 5-state ring, `ra, rb, rc, rd, rf` tree-AND temporaries, `s0, s1, s2, w0, w1, w2, t0, t1` `STEP` scratch, and `rem_blocks, fh5, fh4, fh2, dp_count, tmp_idx` control counters — all accounted in working-state memory).
- Every instruction has a fixed 4-byte header `[opcode: 8b | dst: 8b | src1: 8b | src2: 8b]`.
- Immediate instructions (`FADD_IMM`, `FMUL_IMM`, `CMPLT_IMM`, `SUB_IMM`, `CMP_IMM`) carry their 32-byte (256-bit) immediate constant **directly inline** in the code stream (total 36 bytes per immediate instruction, 4 bytes per register-register instruction). There is **no** shared constant-ROM indirection: every unrolled copy of `STEP` pays the full $806 \times 4 + 328 \times 32 = 13{,}720$ bytes in code memory, so executing an immediate field op incurs zero hidden data-RAM `256-bit load` operations.
- Every primitive operation in `orchard-cost-v2.json` (`FADD`, `FMUL`, `LOAD`, `STORE`, `ADD`, `SUB`, `AND`, `OR`, `SHL`, `SHR`, `CMPLT`, `CMP`, `BZ`, `BNZ`, `JMP`, `RAND256`) costs 1 primitive op $= 1/1392$ target compressions.

### 3.2 Explicit Parameters (Full Exact Integers)

- Unroll factor: $U = 20$ steps per outer loop block ($4$ groups of $k = 5$ steps).
- Hash index size: $T_{\mathrm{hash}} = 16{,}384 = 2^{14}$ slots (packed as $1{,}024$ aligned 256-bit words of sixteen `uint16_t` indices $= 32{,}768$ bytes).
- Lossless DP table capacity: $M_{\mathrm{cap}} = 10{,}936$ entries (each entry $= 64$ bytes $= 2$ aligned 256-bit words: full 256-bit `x_dp` and full 256-bit `step_idx`, load factor $10{,}936 / 16{,}384 = 0.6675$).
- Unified step budget:
  $$B = 169{,}240{,}267{,}517{,}003{,}520{,}588{,}226{,}585{,}012{,}002{,}925{,}880 = 20 \times B_{\mathrm{blocks}},$$
  with $B_{\mathrm{blocks}} = 8{,}462{,}013{,}375{,}850{,}176{,}029{,}411{,}329{,}250{,}600{,}146{,}294$ and $G_{\mathrm{tot}} = B / 5 = 33{,}848{,}053{,}503{,}400{,}704{,}117{,}645{,}317{,}002{,}400{,}585{,}176$.
- Distinguished-point set $\mathcal{D} = \{x \in \mathbb{F}_p : x < \Delta\}$ with exact threshold:
  $$\Delta = 1{,}777{,}040{,}404{,}086{,}252{,}175{,}633{,}377{,}797{,}902{,}816{,}503{,}382{,}803 = \texttt{0x1466409ca95cb22a40493cf4a91641dbc313}$$
  (141 bits; $\theta = \Delta / p$, expected DPs in $B$ steps $\mu = B \theta = 10{,}389.20 = 0.95 \, M_{\mathrm{cap}}$).
- Deterministic false-hit caps (forcing worst-case finite termination on every random tape):
  - $H_{5,\mathrm{cap}} = 935{,}396{,}716{,}987{,}465{,}710{,}415{,}722{,}391{,}733{,}817{,}986$
  - $H_{4,\mathrm{cap}} = 22{,}924{,}843{,}341{,}197{,}673{,}407{,}921{,}918{,}882{,}928{,}959$
  - $H_{2,\mathrm{cap}} = 100{,}469{,}299{,}154{,}906{,}826{,}298{,}557{,}287$

### 3.3 Four-Phase Execution Flow

**Phase 0 — Preprocessing and Uniform Start Sampling (`<= 2^24` ops):**
1. From the pinned 201 Orchard constants stored in Region 4 (`6,464` B), deterministically compute `z0_fix`, `ratio_12`, `p2`, `q2`, the 56 sparse partial-round matrices, `rc3_shifted`, `k_shifted`, `c_opt` (5 Tonelli-Shanks square roots + 1 cube root + 1 modular exponentiation), `out_scale`, and all 328 step constants. Temporary scratch uses Region 7 before zeroing.
2. Emit $U = 20$ inline copies of `STEP` into Region 1 and 1 standalone inline copy of `STEP` into Region 2.
3. Zero all $1{,}024$ 256-bit words of `HT[16384]` (Region 6). Initialize `rem_blocks = B_blocks`, `fh5 = H5_cap`, `fh4 = H4_cap`, `fh2 = H2_cap`, `dp_count = 0`.
4. Sample $x_0 \in \mathbb{F}_p$ uniformly via exact rejection sampling: draw `RAND256` (1 op), mask to 255 bits via `AND` with $2^{255}-1$ (1 op), test `CMPLT w, p` + `BZ retry` (2 ops), capped at 128 draws (`<= 512` ops, failure prob $(1 - p/2^{255})^{128} < 2^{-128}$). Store $x_0$ in Region 5 and load `r4 = x_0`. If $x_0 < \Delta$, insert `(x_0, 0)` into `DPs[0]` and `HT`.
5. Total actual Phase 0 work is $< 2.5 \times 10^5$ primitive ops; we charge the conservative deterministic upper bound $W_{\mathrm{pre}} = 2^{24} = 16{,}777{,}216$ ops ($\log_2(W_{\mathrm{pre}} / 1392) = 13.5571 < 13.56$).

**Phase 1 — Unrolled Walk Loop with 5-Way Tree-AND DP Filter:**
Each outer iteration executes 4 groups $g \in \{0, 1, 2, 3\}$ of 5 steps. Inside group $g$, `STEP` reads its input register without modifying it (`r4 -> r0 -> r1 -> r2 -> r3 -> r4`, zero `MOV` ops):
```text
; Group g in {0, 1, 2, 3}: 5*806 = 4030 field ops + 6 fast-path DP ops
STEP(r4 -> r0)                     ; 806 field ops
STEP(r0 -> r1)                     ; 806 field ops
AND       ra, r0, r1               ; DP op 1
STEP(r1 -> r2)                     ; 806 field ops
STEP(r2 -> r3)                     ; 806 field ops
AND       rb, r2, r3               ; DP op 2
AND       rc, ra, rb               ; DP op 3  (rc = r0 & r1 & r2 & r3)
STEP(r3 -> r4)                     ; 806 field ops
AND       rd, rc, r4               ; DP op 4  (rd = r0 & r1 & r2 & r3 & r4)
CMPLT_IMM rf, rd, DELTA            ; DP op 5
BZ        rf, group_done_g         ; DP op 6  (taken on ~97.24% of groups)
; Inline 5-way hit check (6 ops; zero extra jump on false hit!)
CMPLT_IMM rf, rc, DELTA            ; hit op 1
BNZ       rf, handle_4way_g        ; hit op 2 (rare ~0.068%; returns to next line)
CMPLT_IMM rf, r4, DELTA            ; hit op 3
BNZ       rf, dp_slot5_g           ; hit op 4 (real DP in slot 5; returns to group_done_g)
SUB_IMM   fh5, fh5, 1              ; hit op 5
BZ        fh5, abort_budget        ; hit op 6
group_done_g:
```
After group `g = 3`, the 3-op loop trailer executes:
```text
SUB_IMM   rem_blocks, rem_blocks, 1  ; trailer op 1
CMP_IMM   rf, rem_blocks, 0          ; trailer op 2
BNZ       rf, walk_loop              ; trailer op 3
JMP       abort_budget               ; step budget B exhausted without detection
```
- **Zero false negatives:** Because $(u \mathbin{\&} v) \le \min(u, v)$ for all non-negative integers $u, v$, we have $d \le \min(r_0, r_1, r_2, r_3, r_4)$. Thus $r_s < \Delta \implies d < \Delta$ deterministically.
- **Exact chronological slot verification (`handle_4way_g` and `handle_2way`):**
  - `handle_4way_g` (7 ops): `CMPLT_IMM rf, ra, DELTA; BNZ rf, handle_2way_a_g; CMPLT_IMM rf, rb, DELTA; BNZ rf, handle_2way_b_g; SUB_IMM fh4, fh4, 1; BZ fh4, abort_budget; JMP resume_slot5_g`.
  - `handle_2way_a_g` (7 ops, conservatively charged `16` ops): checks `r0 < DELTA` (calling `dp_slot1_g`), then `r1 < DELTA` (calling `dp_slot2_g`), then decrements `fh2` and returns to `rb` check. `handle_2way_b_g` identically checks `r2` then `r3`.
  - Consequently, every DP in `{r0, r1, r2, r3, r4}` is processed in **strict chronological order `1, 2, 3, 4, 5`**, producing the exact same table contents and first detected repeat as per-step testing.

**Phase 2 — Lossless Aligned DP Table and Linear-Probing Hash Index:**
When `dp_slot_s_g` fires for candidate `x_cur`:
1. Compute exact step index $t_{\mathrm{cur}} = (B_{\mathrm{blocks}} - \mathrm{rem\_blocks}) \cdot 20 + 5g + s$.
2. Compute bucket `slot = x_cur & 0x3FFF` (1 op). Probe linearly through `HT[16384]` (16 `uint16_t` entries per 256-bit word: `word_idx = slot >> 4`, `LOAD`, `shift = (slot & 15) << 4`, `SHR`, `AND 0xFFFF`, check zero, `LOAD DPs[2*(entry-1)]`, compare with `x_cur`, advance `(slot + 1) & 0x3FFF` — **16 ops/probe**, conservatively charged **32 ops/probe**).
3. If `DPs[idx].x == x_cur`: **repeated DP detected** at $(t_1 = \mathrm{DPs}[\mathrm{idx}].\mathrm{step},\; t_2 = t_{\mathrm{cur}})$! Jump immediately to Phase 3.
4. If empty slot found: if `dp_count == MCAP` abort (overflow); otherwise store `(x_cur, t_cur)` into aligned words `DPs[2*dp_count]` and `DPs[2*dp_count + 1]`, write `dp_count + 1` into `HT[slot]`, increment `dp_count`, and return to walk.
5. Because $M_{\mathrm{cap}} = 10{,}936 < 16{,}384 = T_{\mathrm{hash}}$, every lookup/insert terminates in at most $T_{\mathrm{hash}}$ probes deterministically. Worst-case total table work across all $\le M_{\mathrm{cap}} + 1$ calls is bounded deterministically by $(M_{\mathrm{cap}} + 1)(32 T_{\mathrm{hash}} + 128) = 5{,}735{,}537{,}792$ ops (zero hash-uniformity assumption needed).

**Phase 3 — Unified-Budget Lockstep Recovery and Input Reconstruction:**
Upon matching `x_cur == DPs[idx_1].x` at step $t_2$ (block $q = B_{\mathrm{blocks}} - \mathrm{rem\_blocks}$, group $g$, slot $s$):
1. If $t_1 = 0$ (collision onto $x_0$), abort (`tail = 0` failure event).
2. Read the two predecessor checkpoints:
   - Trail 1 start: `(cur1, s1) = (x_0, 0)` if `idx_1 == 0`, else `DPs[idx_1 - 1]`. Length $d_1 = t_1 - s_1$.
   - Trail 2 start: `(cur2, s2) = DPs[dp_count - 1]`. Length $d_2 = t_2 - s_2$.
3. Compute the remaining unified walk-base op budget: up to detection, the walk executed $W_{\mathrm{walk}} = q \cdot 16{,}147 + (g + 1) \cdot 4{,}036 \le 807.35 (t_2 + 4)$ walk-base ops (since $20 q + 5(g+1) \le t_2 + 4$). Set the hard recovery evaluation cap
   $$R_{\mathrm{avail}} = \left\lfloor \frac{16{,}147 \, B_{\mathrm{blocks}} - W_{\mathrm{walk}} - 100}{814} \right\rfloor.$$
   Because `walk_base_ops = 16,147 * B_blocks`, any recovery using $\le R_{\mathrm{avail}}$ evaluations (at $\le 814$ ops/eval) plus $\le 100$ setup ops keeps **walk-base + recovery ops $\le 16{,}147 \, B_{\mathrm{blocks}}$ deterministically**.
4. **Alignment loop:** Advance the trail with larger $d_i$ by $|d_1 - d_2|$ steps using Region 2's standalone `STEP` (`806` field ops + `4` loop/budget ops = `810 <= 814` ops/eval), aborting if `rem_rec == 0`.
5. **Lockstep loop:** Advance both trails in lockstep, saving `(prev1, prev2)` before each `STEP` (`2 * 806 + 8 = 1620` ops per 2 evals $= 810 \le 814$ ops/eval), until `cur1 == cur2` (aborting if `rem_rec < 2`).
6. **Input recovery & verification (`< 10,000` ops, covered by $W_{\mathrm{pre}}$):** Verify `prev1 != prev2`, apply $\phi(\mathrm{prev1}) = (nk_1, \rho_1)$ and $\phi(\mathrm{prev2}) = (nk_2, \rho_2)$ (4 modular exponentiations by $d_{\mathrm{inv}}$ plus $O(1)$ field ops), verify canonical bounds $< p$, distinctness, and exact digest equality via the reference permutation using Region 4's constants, and output the colliding 64-byte messages.

---

## 4. Complete Disjoint Memory Audit (`<= 1,048,576` Bytes = 1 MiB)

Every byte of code, inline constants, pinned specification data, working state, registers, hash index, and DP table is explicitly allocated in disjoint, 32-byte-aligned regions summing strictly below $2^{20}$ bytes:

| Region | Contents | Exact Calculation | Bytes |
| --- | --- | --- | ---: |
| 1 | Unrolled walk loop (`U = 20` inline `STEP` + 4 inline tree-AND/hit blocks + trailer) | $20 \cdot 13{,}720 + 4 \cdot 176 + 76 = 275{,}180 \to$ 32B-aligned | `275,200` |
| 2 | Standalone recovery `STEP` (100% inline 328 constants) | $13{,}720 \to$ 32B-aligned | `13,728` |
| 3 | Cold code (Phase 0 const-derivation, `handle_4way/2way`, `HT` lookup/insert, recovery, `recover_input`, ref verify) | $< 800$ instrs ($3{,}200$ B) + $< 64$ imms ($2{,}048$ B); >3$\times$ reserve | `16,384` |
| 4 | Pinned Orchard target specification constants (`192` RC + `9` MDS) | $201 \times 32 = 6{,}432 \to$ 32B-aligned | `6,464` |
| 5 | Working state: 32 registers (`1,024` B), $x_0$, messages, digests, counters, recovery pointers | Generous $>2\times$ reserve | `4,096` |
| 6 | Open-addressing hash index `HT[16384]` (1,024 aligned 256-bit words $\times$ 16 `uint16_t` slots) | $16{,}384 \times 2$ | `32,768` |
| 7 | Lossless aligned sequential DP table `DPs[10936]` (2 aligned 256-bit words/entry: `x_dp`, `step_idx`) | $10{,}936 \times 64$ | `699,904` |
| **Total** | **All code, constants, tables, working state, messages, randomness** | **$1{,}048{,}544 \le 1{,}048{,}576 = 2^{20}$ (32 bytes spare)** | **`1,048,544`** |

During Phase 0 preprocessing, temporary intermediate matrices (`H_list`, `sparse_rounds`) occupy $< 16$ KiB inside Region 7 prior to Phase 1, after which Region 7 holds `DPs[10936]` exclusively. Hence peak memory is strictly $1{,}048{,}544 \le 2^{20}$ bytes (`memory_log2_bytes = 20.0`, incurring **0.00** penalty under `hashsmash-orchard-tm-v1`).

---

## 5. Rigorous Random-Function Success Probability Proof (`P_succ >= 0.39000010 > 0.39`)

Under declared score-critical heuristic **`H1-random-walk-map`**, the fixed walk map $F = \mathrm{STEP}: \mathbb{F}_p \to \mathbb{F}_p$ is modeled as a uniformly random function $F: \mathbb{F}_p \to \mathbb{F}_p$, independent of the uniformly random starting point $x_0 \in \mathbb{F}_p$.

Let $\tau = \min \{t \ge 1 : x_t \in \{x_0, \dots, x_{t-1}\}\}$ be the first repeat step, and let $j \in \{0, \dots, \tau - 1\}$ satisfy $x_\tau = x_j$ (tail length $j$, cycle length $L = \tau - j$). For every $m \ge 1$, every sequence $(v_0, \dots, v_{m-1})$ of $m$ distinct elements of $\mathbb{F}_p$, and every $j \in \{0, \dots, m-1\}$, the event $\{x_0 = v_0, \dots, x_{m-1} = v_{m-1}, x_m = v_j\}$ has exact probability $p^{-(m+1)}$. Hence, conditioned on $\tau = m$:
- $(x_0, \dots, x_{m-1})$ is a uniformly random ordered $m$-tuple of distinct elements of $\mathbb{F}_p$ (sampled without replacement);
- $j$ is uniform on $\{0, \dots, m-1\}$ and **independent** of $(x_0, \dots, x_{m-1})$;
- $\Pr[\tau = m] = \frac{m}{p} \prod_{i=0}^{m-1} (1 - i/p) \le \frac{m}{p} e^{-m(m-1)/(2p)}$.

We now prove explicit upper bounds on every failure event for $B$, $\Delta$, $M_{\mathrm{cap}}$, $H_{5,\mathrm{cap}}, H_{4,\mathrm{cap}}, H_{2,\mathrm{cap}}$ given in Section 3.2.

### Lemma 5.1 (Birthday Collision Probability)
Using $1 - u \le e^{-u}$ for all $u \in \mathbb{R}$,
$$\Pr[\tau \le B] = 1 - \prod_{i=0}^{B-1} \left(1 - \frac{i}{p}\right) \ge 1 - \exp\!\left(-\frac{B(B-1)}{2p}\right) \ge 0.390257724988305.$$

### Lemma 5.2 (Pure Cycle onto $x_0$, $E_{\mathrm{tail0}} = \{\tau \le B,\; j = 0\}$)
Conditioned on $\tau = m$, $\Pr[j = 0 \mid \tau = m] = 1/m$, so
$$\Pr[E_{\mathrm{tail0}}] = \sum_{m=1}^{B} \Pr[\tau = m] \cdot \frac{1}{m} = \sum_{m=1}^{B} \frac{1}{p} \prod_{i=0}^{m-1} \left(1 - \frac{i}{p}\right) \le \frac{B}{p} = 5.846349906344 \times 10^{-39}.$$

### Lemma 5.3 (DP-Free Cycle, $E_{\mathrm{cyc}} = \{\tau \le B,\; \{x_j, \dots, x_{\tau-1}\} \cap \mathcal{D} = \emptyset\}$)
Conditioned on $\tau = m$ and $L = m - j$, the $L$ cycle vertices are sampled uniformly without replacement from $\mathbb{F}_p$, so
$$\Pr[\text{cycle DP-free} \mid \tau = m, L] = \prod_{i=0}^{L-1} \frac{p - \Delta - i}{p - i} \le (1 - \theta)^L.$$
Averaging over $L \sim \mathrm{Unif}\{1, \dots, m\}$ gives
$$\Pr[\text{cycle DP-free} \mid \tau = m] \le \frac{1}{m} \sum_{L=1}^{m} (1 - \theta)^L = \frac{(1 - \theta)(1 - (1 - \theta)^m)}{m \theta} < \frac{1}{m \theta}.$$
Multiplying by $\Pr[\tau = m] \le \frac{m}{p} e^{-m(m-1)/(2p)}$ cancels $m$ identically:
$$\Pr[E_{\mathrm{cyc}}] \le \frac{1}{p \theta} \sum_{m=1}^{B} e^{-m(m-1)/(2p)} = \frac{1}{\Delta} \sum_{m=1}^{B} e^{-m(m-1)/(2p)}.$$
Since $f(m) = e^{-m(m-1)/(2p)}$ is strictly decreasing for $m \ge 1$, partitioning $\{1, \dots, B\}$ into 512 equal blocks of width $L_{\mathrm{blk}} = \lceil B / 512 \rceil$ and bounding every term in block $k$ by its left endpoint $a_k = k L_{\mathrm{blk}} + 1$ yields the rigorous certified upper bound
$$\sum_{m=1}^{B} e^{-m(m-1)/(2p)} \le S_{\mathrm{cyc}} = 145{,}093{,}533{,}668{,}152{,}443{,}722{,}553{,}609{,}743{,}339{,}299{,}313,$$
giving $\Pr[E_{\mathrm{cyc}}] \le S_{\mathrm{cyc}} / \Delta = 8.164897845570 \times 10^{-5}$.

### Lemma 5.4 (DP Table Overflow, $E_{\mathrm{ov}}$)
Once the first repeated DP is encountered at $t_2 = \tau + r$, the walk halts without inserting any vertex visited after step $\tau - 1$. Thus the total number of distinct DPs ever inserted is bounded by $X = |S \cap \mathcal{D}|$ for a uniform random subset $S \subset \mathbb{F}_p$ of size $B$, i.e., $X \sim \mathrm{Hypergeometric}(p, \Delta, B)$ with mean $\mu = B \theta = 10{,}389.20 < M_{\mathrm{cap}} = 10{,}936$. By Hoeffding (1963, Theorem 4), for every convex function $\phi$, $\mathbb{E}[\phi(X)] \le \mathbb{E}[\phi(\mathrm{Binomial}(B, \theta))]$. Applying the exponential Chernoff bound at $e^t = M_{\mathrm{cap}} / \mu$ yields
$$\Pr[E_{\mathrm{ov}}] \le \Pr[X \ge M_{\mathrm{cap}}] \le \exp\!\left(-M_{\mathrm{cap}} \ln\frac{M_{\mathrm{cap}}}{\mu} + M_{\mathrm{cap}} - \mu\right) = 7.203940937470 \times 10^{-7}.$$

### Lemma 5.5 (Unified-Budget Detection + Recovery Overrun, $E_{\mathrm{overrun}}$)
Suppose $\tau = m \le B$, $j \ge 1$, and the cycle $\{x_j, \dots, x_{m-1}\}$ contains at least one DP. Let:
- $r = \min \{k \ge 0 : x_{j+k} \in \mathcal{D}\} \in \{0, \dots, L - 1\}$ (detection occurs at $t_2 = m + r$, matching $t_1 = j + r$, and since $x_{j+r}$ is the first DP on the cycle, $s_1 < j$ and $s_2 \ge j + r$);
- $a_1 = j - s_1 \ge 1$ (backward distance from $x_j$ to previous tail DP $s_1$, or $0$ if none);
- $a_2 = m - s_2 \ge 1$ (backward distance from $x_m$ to last cycle DP $s_2 \ge j + r$; note this holds even when $x_{j+r}$ is the sole DP on the cycle, where $s_2 = t_1 = j + r$ and $a_2 = L - r \ge 1$).

Because $d_1 = t_1 - s_1 = a_1 + r$ and $d_2 = t_2 - s_2 = a_2 + r$, we have $|d_1 - d_2| = |a_1 - a_2|$. After Phase 3 advances the longer trail by $|a_1 - a_2|$ steps, both trails lie at distance $\min(a_1, a_2)$ prior to $x_j = x_m$ at distinct indices $< m = \tau$ (hence distinct vertices!). Walking in lockstep for $\min(a_1, a_2)$ steps finds $x_{j-1} \neq x_{m-1}$ with $F(x_{j-1}) = F(x_{m-1})$ in **exact** evaluation count $|a_1 - a_2| + 2 \min(a_1, a_2) = a_1 + a_2$.

From Phase 3 Step 3, $R_{\mathrm{avail}} \ge \frac{807.35 (B - t_2 - 4) - 100}{814} - 1 \ge \frac{B - t_2 - 6}{\lambda}$ with $\lambda = 1.009 > 814 / 807.35 = 1.008237$. Hence recovery fits inside the unified budget $B$ whenever
$$m + r + \lambda (a_1 + a_2) + 6 \le B \iff Z \equiv \lceil r + \lambda(a_1 + a_2) \rceil + 6 \le B - m.$$
**Sequential Stochastic Domination (Zero Unproved Independence Assumptions).** Conditioned on $(\tau = m, j)$ with $1 \le j \le m - 1$, reveal the vertices of $(x_0, \dots, x_{m-1})$ sequentially in three pairwise-disjoint arcs:
1. **Arc 1 (forward from $x_j$):** $(x_j, x_{j+1}, \dots, x_{j+r})$ stopping at the first DP. At each draw before hitting a DP, $\Delta$ DPs remain among $\le p$ unrevealed elements, so each draw hits a DP with conditional probability $\ge \Delta / p = \theta_0$.
2. **Arc 2 (backward from $x_{m-1}$):** $(x_{m-1}, x_{m-2}, \dots, x_{s_2})$ stopping at the first DP (or reaching $x_{j+r}$, which is already a DP!). All non-DP vertices in Arc 2 are strictly disjoint from Arc 1; at each draw before hitting a DP, at least $\Delta - 1$ DPs remain among $\le p$ unrevealed elements, so conditional hit probability is $\ge (\Delta - 1)/p = \theta_1$.
3. **Arc 3 (backward from $x_{j-1}$):** $(x_{j-1}, x_{j-2}, \dots, x_{s_1})$ stopping at the first DP (or reaching $x_0$). Strictly disjoint from Arcs 1 and 2; at each draw before hitting a DP, at least $\Delta - 2$ DPs remain among $\le p$ unrevealed elements, so conditional hit probability is $\ge (\Delta - 2)/p = \theta_2$.

Therefore, on the event "cycle has DP", the triple $(r,\; a_2 - 1,\; a_1 - 1)$ is stochastically dominated by three **independent** $\mathrm{Geometric}_0(\theta_2)$ random variables $(G_0, G_1, G_2)$ with $\mathbb{E}[G_i] = (1 - \theta_2)/\theta_2 < 1/\theta_2$, **uniformly over all $(m, j)$**. Let $Z^* = \lceil G_0 + \lambda(G_1 + G_2 + 2) \rceil + 6$. Since $Z^*$ does not depend on $m$ and $\sum_{k=0}^{\infty} \Pr[Z^* > k] = \mathbb{E}[Z^*]$ for every non-negative integer random variable,
$$\Pr[E_{\mathrm{overrun}}] \le \sum_{m=1}^{B} \Pr[\tau = m] \cdot \Pr[Z^* > B - m] \le \left(\max_{1 \le m \le B} \Pr[\tau = m]\right) \cdot \mathbb{E}[Z^*].$$
Since $B < \sqrt{p}$ ($B^2 < p$), $m \mapsto \frac{m}{p} e^{-m(m-1)/(2p)}$ is increasing on $[1, B]$, so $\max_{1 \le m \le B} \Pr[\tau = m] \le \frac{B}{p} e^{-B(B-1)/(2p)} = 3.566518 \times 10^{-39}$. Using $\mathbb{E}[Z^*] \le (1 + 2\lambda)/\theta_2 + 2\lambda + 8$, we obtain
$$\Pr[E_{\mathrm{overrun}}] \le 1.752556157561 \times 10^{-4}.$$

### Lemma 5.6 (5-Way / 4-Way / 2-Way False-Hit Caps and Start-Sampling Failure, $E_{\mathrm{misc}}$)
For $k \in \{5, 4, 2\}$, let $p_{k,\mathrm{iid}}$ be the exact probability that $y_1 \mathbin{\&} \dots \mathbin{\&} y_k < \Delta$ for $k$ independent uniform 254-bit integers $y_i \in [0, 2^{254})$, computed exactly by dynamic programming over the 254 bits of $\Delta$ (each bit of the AND is $1$ with probability $2^{-k}$ and $0$ with probability $1 - 2^{-k}$). Accounting for the upper tail $x \in [2^{254}, p)$ (probability $(p - 2^{254})/p < 2^{-128}$) and sampling without replacement from $\ge p - B$ elements gives the exact conditional upper bound per $k$-tuple:
$$p_k^+ = \frac{p_{k,\mathrm{iid}} + k (p - 2^{254}) / p}{(1 - B / p)^k}:$$
- $p_5^+ = 2.763517012256 \times 10^{-2}$,
- $p_4^+ = 6.772869029707 \times 10^{-4}$,
- $p_2^+ = 6.932432400596 \times 10^{-15}$.

Any walk halting within $B$ steps executes at most $G_{\mathrm{tot}} = B / 5$ five-step groups, split into $G_1 = \lfloor \tau / 5 \rfloor$ groups strictly before $\tau$, at most $1$ group straddling $\tau$, and $G_2 \le G_{\mathrm{tot}} - G_1$ groups after $\tau$ (which repeat a window starting at the independent uniform index $j$ inside $\{x_0, \dots, x_{\tau-1}\}$). On each of the pre-$\tau$ and post-$\tau$ segments, the group-hit indicators form a supermartingale dominated by $\mathrm{Bernoulli}(p_k^+)$ at every step. Applying the martingale Chernoff bound to both segments (plus $\le M_{\mathrm{cap}} + 1$ real DPs and 1 boundary group) for the caps $H_{5,\mathrm{cap}}, H_{4,\mathrm{cap}}, H_{2,\mathrm{cap}}$ yields Chernoff exponents $> 1.43 \times 10^{15}$ ($H_5$), $> 8.23 \times 10^{14}$ ($H_4$), and $> 7.29 \times 10^{25}$ ($H_2$). Together with the $x_0$ rejection-sampling failure bound $(1 - p/2^{255})^{128} < 2^{-128}$,
$$\Pr[E_{\mathrm{misc}}] \le 10^{-25}.$$

### Theorem 5.7 (Certified Success Probability Lower Bound)
By the union bound across Lemmas 5.1–5.6, under `H1-random-walk-map`:
$$P_{\mathrm{succ}} \ge \Pr[\tau \le B] - \big(\Pr[E_{\mathrm{cyc}}] + \Pr[E_{\mathrm{ov}}] + \Pr[E_{\mathrm{overrun}}] + \Pr[E_{\mathrm{tail0}}] + \Pr[E_{\mathrm{misc}}]\big)$$
$$= 0.390257724988305 - (8.16490\times 10^{-5} + 7.20394\times 10^{-7} + 1.75256\times 10^{-4} + 5.846\times 10^{-39} + 10^{-25})$$
$$= \mathbf{0.390000100000000} > 0.39.$$

---

## 6. Complete Worst-Case Total-Work Audit (`time_log2 = 126.20651`)

Every possible execution path on every random tape obeys the exact deterministic worst-case operation count:

| Work Component | Exact Formula | Exact Primitive Operations |
| --- | --- | ---: |
| Unified walk + recovery base ops | $B_{\mathrm{blocks}} \times (20 \cdot 806 + 4 \cdot 6 + 3) = B_{\mathrm{blocks}} \times 16{,}147$ | `136,636,129,979,852,792,346,904,733,409,440,562,209,218` |
| Capped false-hit verification ops | $6 H_{5,\mathrm{cap}} + 7 H_{4,\mathrm{cap}} + 16 H_{2,\mathrm{cap}}$ | `5,772,854,206,920,686,762,828,297,003,360,327,221` |
| Deterministic worst-case table ops | $(M_{\mathrm{cap}} + 1) \times (32 T_{\mathrm{hash}} + 128)$ | `5,735,537,792` |
| Phase 0 preprocessing + init + verify | Deterministic over-bound $2^{24}$ (actual $< 2.5 \times 10^5$) | `16,777,216` |
| **Total worst-case primitive ops** | Exact integer sum | **`136,641,902,834,059,713,033,667,561,706,449,674,851,447`** |

Dividing once by $C(56) = 1392$ (140-digit exact arithmetic, no downward rounding):
- Effective primitive ops per walk step: $\mathrm{total\_ops} / B = 807.38411041$.
- Normalized work in target-compression units: $T = \mathrm{total\_ops} / 1392 \approx 9.816228651872 \times 10^{37}$.
- Exact $\log_2(T) = \mathbf{126.206508365281474\dots} < \mathbf{126.20651}$.
- Exact integer check at 5 decimals: $2^{126.20651} \cdot 1392 - \mathrm{total\_ops} = 1.548 \times 10^{35} > 0$.
- Preprocessing bound: $\log_2(16{,}777{,}216 / 1392) = 13.5570565\dots < \mathbf{13.56}$ (and fully summed inside `total_ops`).
- `hashsmash-orchard-tm-v1` projected score: $126.20651 + \max(0, 20.0 - 20.0) = \mathbf{126.20651}$.

---

## 7. Heuristics, Empirical Scope, Sensitivity, and Limitations

### `H1-random-walk-map` (Role: `score-critical`)
- **Statement:** The fixed iteration map $F = \mathrm{STEP}: \mathbb{F}_p \to \mathbb{F}_p$ (which equals $\mathrm{out\_scale} \cdot H_{56}(\phi(T_s))$ on the 2-round bypass line $L^{(0)}$) behaves like a uniformly random function on $\mathbb{F}_p$ with respect to (a) single-trail rho collision length $\tau$ and cycle entry $j$, (b) distinguished-point density on the cycle and pre-collision trail, and (c) 5-way / 4-way / 2-way bitwise-AND false-hit rates at threshold $\Delta$.
- **Scope and Evidence:** Full 56-partial-round Orchard Poseidon (`poseidon-orchard-r56-prefix-v1`). Supported analytically by standard cryptanalytic modeling of full-round 64-round Poseidon ($4\text{F} + 56\text{P} + 4\text{F}$) as a pseudorandom mapping on the 1D affine line $L^{(0)}$ (no structural distinguishers are known beyond the 2-round input bypass), and empirically sanity-checked by `experiment:eval806-equivalence-and-mask-v1` on organizer-seeded walks over the real $r = 56$ permutation (verifying exact functional equivalence against `verifier/poseidon.py:digest(..., 56)`, 8-bit birthday meeting lengths, and the exact production-$\Delta$ 5-way tree-AND hit rate $\approx 2.76\%$ with 0 missed DPs).
- **Extrapolation and Limitations:** The declared experiment checks exact algebraic equivalence on 256 seeded pairs and small-scale ($8$-bit) walk statistics plus $\sim 10^3$ production-$\Delta$ 5-way groups; it **cannot** execute a $2^{127}$-step walk or prove that the fixed algebraic polynomial $F$ lacks rare global cycle anomalies or short-cycle bias over $\mathbb{F}_p$. An unexpected short-cycle bias or DP-density bias on $L^{(0)}$ could degrade $P_{\mathrm{succ}}$ or alter the required step budget $B$.
- **Score Sensitivity:** Every $1\%$ multiplicative change in $B$ shifts `time_log2` by $\log_2(1.01) \approx +0.0144$ bits; a $2\times$ increase in the 5-way false-hit rate would increase `fh_ops` by $5.77 \times 10^{36}$ ops, shifting `time_log2` by $+0.060$ bits.

### `H2-inline-immediate-ram` (Role: `supporting`)
- **Statement:** Under `orchard-field-ram-v2`, encoding each instruction's 32-byte field constant inline in code memory (counted in full inside `memory_log2_bytes = 20.0`) avoids paying a separate data-RAM `256-bit load` operation per field constant.
- **Scope and Evidence:** Section 3.1 and Section 4 of this proof. All $20 \times 328 + 328 = 6{,}888$ inline 256-bit constants across Regions 1 and 2 are explicitly charged at 32 bytes each ($220{,}416$ bytes) inside the $1{,}048{,}544$-byte total.
- **Extrapolation and Limitations:** Abstract RAM accounting convention; does not model physical CPU caches or instruction-fetch bandwidth.
- **Score Sensitivity:** If a stricter interpretation additionally charged one `256-bit load` per constant operand ($+328$ ops/step, bringing the step cost from $807.38$ to $1135.38$ ops/step), `time_log2` would increase by $\log_2(1135.38 / 807.38) = +0.4919$ bits to `126.6984`, still strictly below the 127-bit nominal reference (and reducing the unroll to $U = 1$ with a shared constant array would reclaim ~260 KiB for a larger DP table).
