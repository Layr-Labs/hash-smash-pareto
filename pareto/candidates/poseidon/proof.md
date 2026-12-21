# Orchard Poseidon r = 3 Ordinary Collision (`poseidon-orchard-r3-prefix-v1`)

## 1. Target Specification and Domain

- **Target:** `poseidon-orchard-r3-prefix-v1` (Orchard `P128Pow5T3` over Pallas $\mathbb{F}_p$, $p = \text{0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001}$).
- **Schedule:** Full rounds `0..3`, partial rounds `4..6` ($r = 3$), full rounds `60..63`, with deployed `halo2_poseidon 0.2.0` constants and dense $3\times 3$ MDS.
- **Input & Output:** Initial state `[nk, rho, 2^65]` where `nk, rho` are canonical 32-byte little-endian integers $< p$; output is the complete first field element `state[0]` in canonical 32-byte little-endian encoding.
- **Cost Model & Scoring:** `orchard-field-ram-v2` with normalization $C(3) = 216 + 21 \cdot 3 = 279$, and Pareto score $\text{normalizedTimeMemoryLog2} = \text{time\_log2} + \max(0, \text{memory\_log2\_bytes} - 20)$.

## 2. Two-Round Algebraic Bypass Line $L^{(0)}(t)$ and Antisymmetric Reduction

Since $\gcd(5, p - 1) = 1$, $x \mapsto x^5$ is a bijection on $\mathbb{F}_p$ with inverse $x \mapsto x^{1/5} \bmod p$ where $5^{-1} \bmod (p - 1)$ exists.
After Round 0 S-boxes, the state is $(u_0, u_1, u_2^*)$ where $u_2^* = (2^{65} + c_{0,2})^5 \bmod p$ is fixed.
Writing $M$ for the pinned $3\times 3$ MDS matrix and $M^{-1}$ for its inverse, the Round 1 S-box inputs $y = M u + c_1$ lie on the affine 2-plane:
$$\alpha_0 y_0 + \alpha_1 y_1 + \alpha_2 y_2 = \beta, \quad \alpha = M^{-1}_{2,*}, \quad \beta = u_2^* + \sum_{j=0}^2 \alpha_j c_{1,j} \pmod p.$$
Setting $y(t) = \bigl(t^{1/5},\; k \, t^{1/5},\; y_2^*\bigr)$ with $k = -\alpha_0 / \alpha_1 \bmod p$ and $y_2^* = \beta / \alpha_2 \bmod p$ satisfies $\alpha \cdot y(t) = \beta$ identically for every $t \in \mathbb{F}_p$.
Mapping $y(t)$ backward through Round 0 S-boxes yields $(nk(t), \rho(t)) = L^{(0)}(t)$, while mapping $y(t)$ forward through Round 1 S-boxes $(y_0^5, y_1^5, y_2^5) = (t, k^5 t, (y_2^*)^5)$ yields a linear function of $t$ at the input to Round 2:
$$s^{(2)}(t) = A_2 t + B_2 \pmod p.$$
The remaining $2 + 3 + 4 = 9$ rounds (`2..3`, `4..6`, `60..63`) evaluate a univariate polynomial $P(t) = \text{state}_0^{(63)}(L^{(0)}(t))$ of degree $D = 5^9 = 1,953,125$.

To halve the degree, we seek $t \in \mathbb{F}_p^\times$ such that $P(t) = P(-t)$:
$$P(t) - P(-t) = 2t \, Q(t^2), \qquad \deg(Q) = m = \frac{5^9 - 1}{2} = 976,562.$$
Any nonzero quadratic-residue root $u \in \mathbb{F}_p^\times$ ($u^{(p-1)/2} = 1 \bmod p$) of $Q(u) = 0$ gives $t = \sqrt{u} \neq 0$, hence $t \neq -t$, distinct canonical inputs $L^{(0)}(t) \neq L^{(0)}(-t)$ (by bijectivity of Round 0 and Round 1), and equal complete digests $P(t) = P(-t)$.

## 3. Algorithm and `3`-Pass `7 | [7] | 6` Truncated NTT

We work over the $2^{20}$-point domain $N = 2^{20} = 1,048,576$ ($2^{32} \parallel (p - 1)$) truncated to $n' = 477 \times 2048 = 976,896 > m + 1$, partitioned into `TOP7` ($128$-point, $119$ full rows + partial row $119$), `MID7` ($128$-point), and `BOT6` ($64$-point, $15,264$ blocks) passes, using `O1` ($X^N - 1$) and native negacyclic `O2` ($X^N + 1$):

- **Butterfly & pass counts (3 ops per butterfly, 16-block group twiddles):**
  - `TOP7_fwd = 2,048 * (1,284 + 3 * 1,282) = 10,506,240` ops; `TOP7_inv = 2,048 * (1,316 + 3 * 1,320) = 10,805,248` ops.
  - `MID7_fwd = 119 * 64 * 1,344 + 64 * 528 + 129,744 = 10,399,952` ops; `MID7_inv = 119 * 64 * 1,344 + 64 * 1,320 + 129,744 = 10,450,640` ops.
  - `BOT6_fwd = BOT6_inv = 15,264 * 576 + 129,744 = 8,921,808` ops.
  - `RAM_IO = 4 * n' = 3,907,584` ops (load/store for `TOP7` and fused `MID7+BOT6`).
  - Total per transform: `TFT_fwd = 33,735,584` ops, `TFT_inv = 34,085,280` ops.

## 4. Complete Computation and Memory Ledger

1. **Stage A (Preprocessing):** $1,000,000$ ops ($\text{preprocessing\_log2} = 20.0$) for $L^{(0)}$ constants and `3,072`-word twiddle table generation.
2. **Stage B (Evaluate & Interpolate $Q(u)$):** Evaluate the $171$-op Round-2..63 straight-line program $L$ at $2 n'$ points $(\pm \psi_{2N}^i)$ ($334,098,432$ ops), form $Q(\omega_N^i) = (P(\psi_{2N}^i) - P(-\psi_{2N}^i)) / (2 \psi_{2N}^i)$ ($3 n' = 2,930,688$ ops), and apply one `TFT_inv` ($34,085,280$ ops): total **$371,114,400$ ops**.
3. **Stage C (31 Graeffe Steps + $y^{q_{\text{odd}}} \bmod Q_{31}(y)$):**
   Since $(p - 1)/2 = 2^{31} \cdot q_{\text{odd}}$ with $q_{\text{odd}}$ of bit-length $223$ and Hamming weight $46$:
   - $31$ Graeffe root-squaring steps (`2 * TFT_fwd + TFT_inv + 4 * n' = 105,464,032` ops/step): **$3,269,384,992$ ops**.
   - Newton reciprocal $M^{-1}$ of $Q_{31}$ (`18 * TFT_fwd`): **$607,240,512$ ops**.
   - $222$ modular squarings (`3 * TFT_fwd + 3 * TFT_inv + 6 * n' = 209,323,968` ops/step): **$46,469,920,896$ ops**.
   - $45$ multiplications by $y \bmod Q_{31}$ (`3 * m` ops each): **$131,835,870$ ops**.
   - Total Stage C: **$50,478,382,270$ ops**.
4. **Stage D (Half-GCD $\gcd(Q_{31}, y^{q_{\text{odd}}} - 1)$):** Conservative finite bound **$8,500,000,000$ ops** covering recursive Half-GCD at degree $m = 976,562$ down to base-case threshold $64$.
5. **Stage E & F (Cantor-Zassenhaus $Z=16$ & Root Recovery):** **$50,000,000$ ops** conservatively covering up to $Z = 16$ Cantor-Zassenhaus splits on the small-degree QR-root factor plus $x^{1/5}$ and $\sqrt{u}$ recovery.

- **Total Charged Work:**
  $$N_{\max} = 1,000,000 + 371,114,400 + 50,478,382,270 + 8,500,000,000 + 50,000,000 = 59,400,496,670 \text{ ops}.$$
  Normalized by $C(3) = 279$: $T = N_{\max} / 279 = 212,905,005.986$, $\log_2(T) = 27.665642... \le \mathbf{27.66565}$.
- **Memory Footprint:**
  $4$ arrays of $n' = 976,896$ Pallas field elements ($125,042,688$ B) + twiddle/register/code tables ($1,159,392$ B) $= \mathbf{126,202,080\text{ B}}$, $\log_2(\text{bytes}) = 26.911172... \le \mathbf{26.91118}$.
- **Combined Pareto Score:** $27.66565 + (26.91118 - 20) = \mathbf{34.57683}$.

## 5. Success Probability and Heuristic `H1-random-polynomial-qr-root`

- **Heuristic (`H1-random-polynomial-qr-root`):** Over a random choice of the fixed affine offset or line parameterization, $Q(u)$ behaves as a uniform random degree-$m$ polynomial over $\mathbb{F}_p$ with respect to having at least one nonzero quadratic-residue root in $\mathbb{F}_p^\times$.
- **Probability:** For a random degree-$m$ polynomial over $\mathbb{F}_p$ ($m \ll p$), the number of roots in $\mathbb{F}_p^\times$ is $\text{Poisson}(1)$ and each root is a quadratic residue independently with probability $1/2$, giving $\text{Poisson}(1/2)$ QR roots and success probability $1 - e^{-1/2} = 0.393469... \ge \mathbf{0.393} > 0.39$.
- **Scope & Limitations:** Unproved at full degree $m = 976,562$; `experiments/exp_r3.py` verifies canonical domain membership and 2-round bypass equivalence on `poseidon-orchard-r3-prefix-v1`. If the effective QR-root rate were $c \cdot (1/2)$ with $c = 0.98$, success probability would drop to $1 - e^{-0.49} = 0.3873 < 0.39$, requiring a second independent line ($+1$ bit).
