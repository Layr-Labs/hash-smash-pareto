# Zero-Advice 2-Phase `sha256-r40` Collision Submission (`v5a`, `M=1`, `B_pre=0`, `advice=0`, `ctrl192`)

- **Target:** `sha256-r40` (`sha256-r40-prefix-v1`, ordinary collision, `D_40 = 60998`, `N_40 = 69058`, `--addressed-memory`, `memory_log2_bytes = 16 <= 20`).
- **Headline result:** `time_log2 = 113.397981476720` (`-3.654` vs `b0e1e85` = `117.052313`), `success_probability >= 0.3905` (exact simultaneous 4-way Bonferroni bound `0.390500`), `preprocessing_log2 = 0.0`, `nonuniform_advice_log2_bytes = 0`.
- **Accounting hygiene:** 100% `categories[]`-only `hashsmash-gate-ledger-v3` (`direct_gate_components = []`), strict 32/64-bit promoted widths (zero 8/16-bit caps), `ctrl192` (`select[64] = 192 g` per branch/join/call), `P1 = 18598.43 g/W14`, `P2 hot = 46439 g/lane`, exact `total_gates = 834659744114002603059406475416993084759`.

# Formal Mathematical Proofs & Statistical Foundations for Zero-Advice 2-Phase `sha256-r40` (`v5a`)

This companion section supplies complete, self-contained derivations for all six core proof obligations of the zero-advice (`B_pre = 0`, `advice = 0`, `M = 1`, `mem_log2 = 16 <= 20`) 2-phase `sha256-r40` collision construction on the public `R3_MAX_0G` schedule manifold (`v4_d7z_sib`, `b = 28`, `dW[16] = +2^{28}`, `dW[25] = -2^{28}`) at the frozen `v5a` operating point (`k = 27`, `n_{45} \in [2^{27}, 2^{38}]`, `f6_thr = 4` hits of `512`, `d = 5.0`, `R40D_COLD_CAP = 256`, strict 32-bit/64-bit promoted width with `ctrl192` = `192 g` per branch/join/call). Every algebraic claim below is independently cross-checked inside the organizer-executed sandbox scripts `experiments/verify_r40_algebra_and_schedule.py` and `experiments/verify_r40_e2e_and_stats.py` (declared in `experiments/manifest.json`).

---

## Proof Edge 1: Complete 40-Round Message-Schedule Equations (`t = 16..39`) & Exact `100`-Equation `GF(2)` Decomposition (`dim = 156`, `d_outer = 17`, `D_rem = 83`)

### 1.1 Exact 40-Round Schedule Target
For two distinct 16-word second blocks `B_1^L = (W^L[0..15])` and `B_1^R = (W^R[0..15])`, let `dW[t] = (W^R[t] - W^L[t]) mod 2^{32}` and `x[t] = W^L[t] ^ W^R[t]`. Unmodified FIPS-180-4 message expansion satisfies, for every `t = 16..39`:
$$dW[t] \;=\; dW[t-16] \;+\; d\sigma_0(W[t-15]) \;+\; dW[t-7] \;+\; d\sigma_1(W[t-2]) \pmod{2^{32}},$$
where `d\sigma_i(W[u]) = \sigma_i(W^R[u]) - \sigma_i(W^L[u]) \pmod{2^{32}}`.

The public `R3_MAX_0G` manifold (`v4_d7z_sib`, `b = 28`, `dk = 2^{28} = 0x10000000`, `-dk = 0xf0000000`) sets:
- Equal prefix: `dW[0] = dW[1] = dW[2] = dW[3] = 0`, `dW[5] = dW[7] = 0`.
- Active words `W[8..15]` constrained to carry-free XOR differences `W^R[t] = W^L[t] ^ X_0[t]`:
  - `X_0[8]  = 0x8c2ba274` (`hw=14`), `X_0[9]  = 0x8803d0a8` (`hw=10`), `X_0[10] = 0x02808955` (`hw=9`), `X_0[11] = 0x00040a00` (`hw=3`),
  - `X_0[12] = 0x442a8054` (`hw=9`),  `X_0[13] = 0x107b9810` (`hw=11`), `X_0[14] = 0x01c0c000` (`hw=5`), `X_0[15] = 0x02200400` (`hw=3`).
- Front mirror words: `dW[4] = -dW[13]` (`X_0[4] = X_0[13]`), `dW[6] = -dW[15]` (`X_0[6] = X_0[15]`).
- Desired expanded differential (`t = 16..39`):
  $$dW[16] = +2^{28}, \quad dW[17..24] = 0, \quad dW[25] = -2^{28}, \quad dW[26..39] = 0.$$

### 1.2 Necessary & Sufficient Reduction to `t = 16..31`
Observe that once `dW[16] = +dk`, `dW[17..24] = 0`, `dW[25] = -dk`, and `dW[26..31] = 0`:
- At `t = 32`: `dW[32] = dW[16] (+dk) + d\sigma_0(W[17]) (0) + dW[25] (-dk) + d\sigma_1(W[30]) (0) = 0` **identically**.
- By induction for every `t = 33..39`: all four inputs `(t-16, t-15, t-7, t-2)` lie in `{17..24, 26..38}` where `dW = 0`, so `dW[33..39] = 0` **identically**.

The remaining 16 equations `t = 16..31` split cleanly into **11 core equations on `W[8..16, 25]`** plus **5 front/rear equations (`F_4, F_6, F_{16}, F_{25}`):**

| `t` | Exact Schedule Equation (`mod 2^{32}`) | Where Enforced |
|---:|---|---|
| `16` | `dW[9] + d\sigma_1(W[14]) = +dk` (`dW[0]=dW[1]=0`) | Phase 1 `A3`/`A4` |
| `17` | `dW[10] + d\sigma_1(W[15]) = 0` (`dW[1]=dW[2]=0`) | Phase 1 Outer (`W[15] -> pin10`) |
| `18` | `dW[11] + d\sigma_1(W[16]) = 0` (`dW[2]=dW[3]=0`) | Phase 2 `F_{16}` (`d\sigma_1(W[16]) = -dW[11]`) |
| `19` | `d\sigma_0(W[4]) + dW[12] = 0` (`dW[3]=dW[17]=0`) | Phase 2 `F_4` (`d\sigma_0(W[4]) = -dW[12]`) |
| `20` | `dW[4] + dW[13] = 0` (`dW[5]=dW[18]=0`) | Phase 1 `A0` + Phase 2 `dW[4] = -dW[13]` |
| `21` | `d\sigma_0(W[6]) + dW[14] = 0` (`dW[5]=dW[19]=0`) | Phase 2 `F_6` (`d\sigma_0(W[6]) = -dW[14]`) |
| `22` | `dW[6] + dW[15] = 0` (`dW[7]=dW[20]=0`) | Phase 1 `A6` + Phase 2 `dW[6] = -dW[15]` |
| `23` | `d\sigma_0(W[8]) = -dk` (`dW[7]=0, dW[16]=+dk, dW[21]=0`) | Phase 1 `A5` |
| `24` | `dW[8] + d\sigma_0(W[9]) = 0` | Phase 1 `A4` (`256` `dW[8]` patterns) |
| `25` | `dW[9] + d\sigma_0(W[10]) = -dk` (`dW[25] = -dk`) | Phase 1 `A3` |
| `26` | `dW[10] + d\sigma_0(W[11]) = 0` | Phase 1 `A2` |
| `27` | `dW[11] + d\sigma_0(W[12]) + d\sigma_1(W[25]) = 0` | Phase 1 `A1` (`3` `F_{25}` eqs) + Phase 2 `F_{25}` |
| `28` | `dW[12] + d\sigma_0(W[13]) = 0` | Phase 1 `A0` |
| `29` | `dW[13] + d\sigma_0(W[14]) = 0` | Phase 1 `A0` (`W[14] -> pin13`) |
| `30` | `dW[14] + d\sigma_0(W[15]) = 0` | Phase 1 Outer (`r40p_build_w14_s0`) |
| `31` | `dW[15] + d\sigma_0(W[16]) = 0` | Phase 2 `F_{16}` (`d\sigma_0(W[16]) = -dW[15]`) |

### 1.3 Exact `100`-Equation `GF(2)` System & Why `A0 = 14`, `D_rem = 83`, `d_outer = 17`
Writing each carry-free signed term `f(W^R) - f(W^L) = \sum_{j \in \mathrm{supp}(f(X_0))} (1 - 2 f(W^L)[j]) \cdot 2^j \pmod{2^{32}}` over the `256` bits of `W^L[8..15]` produces the exact `100` linear `GF(2)` equations enforced by `r40_p1_ladder_v5a.c`:

1. **Outer (`W[14], W[15]` — `17` independent equations, `d_outer = 17`):**
   - `12` single-word parities on `W[14]`: `parity(W[14] & m) = 1` for `m ∈ {0x03c18000, 0xe0c00001, 0x0000a000, 0x00014000, 0x00028000, 0x04408080, 0x04809900, 0x0500aa00, 0x0600cc00, 0x8000c018, 0x0000c000, 0x00c00000}` (ensuring `W[14]` lies in the carry-free `d\sigma_0(W[15]) = -dW[14]` and `t=16/29` image).
   - `3` `(W[14], W[15])` couplings (`t = 30`): `s0(W[15])[14] ^ W[14][15] = 1`, `s0(W[15])[22] ^ W[14][23] = 1`, `s0(W[15])[24] ^ W[14][24] = 1`.
   - `2` `\sigma_1(W[14])` constraints (`t = 16`): `s1(W[14])[27] = 0` (`W[14][12] ^ W[14][14] = 0`) and `s1(W[14])[3] ^ s1(W[14])[6] = 1` (`parity(W[14] & 0x02d12000) = 1`).
   - `r40p_build_w14_s0` solves these `17` pivots in closed form, leaving `15` free bits `{0..8, 18, 19, 21, 27, 28, 29}` on `W[14]`.
2. **Rung `A0` (`W[13]` + `6` branch bits of `W[12]` — `14` net equations):**
   - `11` `(W[13], W[14])` pins on `X_0[13] = 0x107b9810` (`t = 29`), plus `1` `W[13]` parity `parity(W[13] & 0x00cc0006) = 1`, plus `9` `(s0(W[13]), W[12])` checks (`t = 28`) on `{2, 3, 5, 16, 17, 19, 21, 26, 30}`.
   - **Exact Tautology Proof for `s30`:** Since `\sigma_0(x)[30] = x[(30+7) \bmod 32] \oplus x[(30+18) \bmod 32] = x[5] \oplus x[16]` (the `x >> 3` term vanishes at bit `30`), setting `s30 = (W[13][5] ^ W[13][16])` fixes `W[12][30]` deterministically and satisfies `s0(W[13])[30] == W[12][30]` identically (`0` extra filter bits!). Branching over the `6` free `W[12]` signs `(s6, s15, s17, s19, s21, s26)` (with `W[12][2] = W[12][4] = ~s6`) leaves `11 + 1 + 8 - 6 = 14` exact net constraints.
3. **Rung `A1` (`W[12]` + `3` branch bits of `W[11]` — `10` net equations):** `9` pins on `X_0[12]` (passed from `A0`), `1` parity `parity(W[12] & 0x0cc00060) = 1`, `3` `(s0(W[12]), W[11])` `F_{25}` constraints (`t = 27`, `{10, 12, 20}`), minus `3` enumerated `W[11][9, 11, 18]` branch bits: `9 + 1 + 3 - 3 = 10`.
4. **Rung `A2` (`W[11]` — `12` net equations):** `3` pins on `X_0[11]` (from `A1`) + `9` `(s0(W[11]), s1(W[15]))` equations on `X_0[10]` (`t = 17, 26`): `3 + 9 = 12`.
5. **Rung `A3` (`W[10]` — `15` net equations):** `9` pins on `X_0[10]` (`~s1(W[15]) & X_0[10]`, `t = 17`) + `1` parity `0x40002004` + `5` `(s0(W[10]), s1(W[14]))` equations (`0x00005098`, `t = 16, 25`): `9 + 1 + 5 = 15`.
6. **Rung `A4` (`W[9]` + `8` branch bits of `W[8]` — `18` net equations):** `9` pins on `0x0803d0a8` (from `s1(W[14])`) + `5` `W[9]` parities + `12` `(s0(W[9]), W[8])` equations (`0x20325f14`, `t = 24`) minus `8` enumerated `W[8]` branch bits (`256` valid `p8` vectors enforcing `W8[5]=W8[6]`, `W8[9]=W8[13]=W8[15]=~W8[16]`, `W8[26]=W8[27]`): `9 + 5 + 12 - 8 = 18`.
7. **Rung `A5` (`W[8]` — `14` net equations):** `13` pins on `0x0c2ba274` (from `A4`) + `1` parity `0x80004008` (`t = 23: d\sigma_0(W[8]) = -dk`): `13 + 1 = 14`.

Gauss-Jordan elimination over `GF(2)^{256}` (verified in `verify_r40_algebra_and_schedule.py`, `rank_100_ok = 1`) confirms all `100` equations are linearly independent: **`rank = 100`**, **`dim(W[8..15]) = 156`**, **`d_outer = 17`**, and **`D_rem = 14 + 10 + 12 + 15 + 18 + 14 = 83`**.

---

## Proof Edge 2: Theorem 1 (Zero-Rotation Bit-Local Bijection `A0..A5`, `err0 ^ deriv`, & `64`-Way `W[14]_hi` Exact Algebraic Tree Sharing)

### 2.1 Exact Backward Round Inversion (`A0..A5`)
From the FIPS-180-4 round recurrence at step `r` (`0 <= r <= 15`):
$$T_{1,r} = E_{r-4} + \Sigma_1(E_{r-1}) + \mathrm{Ch}(E_{r-1}, E_{r-2}, E_{r-3}) + K_r + W_r, \qquad T_{2,r} = \Sigma_0(A_{r-1}) + \mathrm{Maj}(A_{r-1}, A_{r-2}, A_{r-3}),$$
$$E_r = A_{r-4} + T_{1,r}, \qquad A_r = T_{1,r} + T_{2,r},$$
subtracting yields the exact backward state formulas (independent of `W_r` for `A_{r-4}`!):
$$A_{r-4} = E_r - A_r + \Sigma_0(A_{r-1}) + \mathrm{Maj}(A_{r-1}, A_{r-2}, A_{r-3}), \qquad E_{r-4} = c_{E,r-4} - W_r,$$
where `c_{E,r-4} = E_r - A_{r-4} - \Sigma_1(E_{r-1}) - \mathrm{Ch}(E_{r-1}, E_{r-2}, E_{r-3}) - K_r`.

Fixing `S_{16}^{L/R} = (A_{15..12}, E_{15..12})^{L/R}`, `W_{15}^L`, and `W_{14}^L` deterministically fixes `A_{11..6}^{L/R}` and `E_{11..10}^{L/R}`. For each subsequent rung `j \in \{0, 1, 2, 3\}` solving `u = W^L[13-j]` (with `u^R = u \oplus X_0[13-j]`):
- `E_{9-j}^{L/R} = c_{E,9-j}^{L/R} - u^{L/R}` and `A_{5-j}^{L/R} = c_{A,5-j}^{L/R} - u^{L/R}` depend **linearly (`-u`)** on `u` with **zero rotations**.
- Substituting `E_{9-j}^{L/R}` and `A_{5-j}^{L/R}` into the next backward step `r = 12 - j` gives `A_{4-j}^{L/R} = E_{8-j}^{L/R} - A_{8-j}^{L/R} + \Sigma_0(A_{7-j}^{L/R}) + \mathrm{Maj}(A_{7-j}^{L/R}, A_{6-j}^{L/R}, A_{5-j}^{L/R})`.
- Expanding `\mathrm{Maj}(x, y, z) = (x \land y) + ((x \oplus y) \land z)` and `\mathrm{Ch}(x, y, z) = (x \land y) + ((\neg x) \land z)` (bitwise disjoint sums, hence exact in `\mathbb{Z}/2^{32}\mathbb{Z}`!) eliminates every rotation on `u`:
  $$\mathrm{err}_j(u) \;:=\; \Big[\big((ax_R \land (c_{A,R} - u^R)) - (ax_L \land (c_{A,L} - u))\big) - \big((ne_R \land (c_{E,R} - u^R)) - (ne_L \land (c_{E,L} - u))\big)\Big] - \mathrm{tgt}_j \;\equiv\; 0 \pmod{2^{32}},$$
  enforcing `dA_4 = -dW[13] = dW[4]` (`j=0`), `dA_3 = 0` (`j=1`), `dA_2 = 0` (`j=2`), and `dA_1 = 0` (`j=3`).
- At `j = 4` (`W[9]`, enforcing `dE_4 = dA_4`) and `j = 5` (`W[8]`, enforcing `dW[7] = 0` given `dA_3 = dE_3 = 0`), `A_{3..1}^R = A_{3..1}^L` eliminates `d\mathrm{Maj}` identically, leaving the pure-`Ch` equation `((ne_R \land (c_{E,R} - u^R)) - (ne_L \land (c_{E,L} - u))) - \mathrm{tgt}_j \equiv 0 \pmod{2^{32}}`.

Because every operation in `\mathrm{err}_j(u)` is bitwise (`\land, \oplus`) or right-to-left modular addition/subtraction, `\mathrm{err}_j(u) \bmod 2^{k+1}` depends **strictly** on bits `0..k` of `u`, making every rung 2-adically triangular.

### 2.2 Algebraic Proof of the Single-Evaluation Derivative Identity (`err0 ^ deriv`)
**Lemma 1.** *Let `u_0` have bit `k` equal to `0`, and let `u_1 = u_0 + 2^k`. Then `\mathrm{err}_j(u_1) \equiv \mathrm{err}_j(u_0) \pmod{2^k}` and bit `k` satisfies*
$$\mathrm{err}_j(u_1)[k] \;=\; \mathrm{err}_j(u_0)[k] \;\oplus\; \mathrm{deriv}_j[k], \qquad \mathrm{deriv}_j = \begin{cases} ax_R \oplus ax_L \oplus ne_R \oplus ne_L & (j \in \{0,1,2,3\}), \\ ne_R \oplus ne_L & (j \in \{4,5\}). \end{cases}$$
*Proof.* Since `u_1 - u_0 = 2^k`, all terms agree modulo `2^k` and carry into bit `k` is identical for `u_0` and `u_1`. On the `L` lane, `(c_{A,L} - u_1) = (c_{A,L} - u_0) - 2^k`, flipping bit `k` of `a_L` and toggling `(ax_L \land a_L)[k]` by `ax_L[k]`. On the `R` lane, `u_1^R = u_0^R + (1 - 2 X_0[k]) \cdot 2^k \equiv u_0^R + 2^k \pmod{2^{k+1}}` for **both** `X_0[k] = 0` and `X_0[k] = 1` (since `+2^k \equiv -2^k \pmod{2^{k+1}}`), so `(ax_R \land a_R)[k]` toggles by `ax_R[k]` in both cases. Identical reasoning applies to `ne_L, ne_R`; since subtraction and addition agree modulo `2` at bit `k`, XORing the four toggles yields `\mathrm{deriv}_j[k]`. `\square`

### 2.3 Exact `64`-Way `W[14]_hi` Algebraic Tree Sharing (`B_hi`) & Bonferroni Bound (`<= 2^{-90}`)
**Theorem 1b (`v5a` `W[14]_hi` Factorization).** *Define the 6 vectors*
$$B_{\mathrm{hi}} = \big\{ b_{18}=\texttt{0x00040000},\; b_{19}=\texttt{0x00080000},\; b_{21}=\texttt{0x00200000},\; b_{27}=\texttt{0x08000000},\; b_{28}=\texttt{0x10000000},\; b_{29}=\texttt{0x60000000} \big\}.$$
1. *Exact `W[14]` nullspace:* Every `v \in B_{\mathrm{hi}}` has even parity (`0`) against all `12` `W[14]` single-word masks (note `b_{29} = \{29, 30\}` hits `2` bits of `0xe0c00001` and `0` of the other `11`), zero support on `{15, 23, 24}`, and satisfies `s1(v)[27] = 0`, `s1(v)[3] ^ s1(v)[6] = 0`. Hence `w_{14} \mapsto w_{14} \oplus \delta` (`\delta \in \mathrm{span}(B_{\mathrm{hi}})`) is a bijection on the `2^{15}` valid `W[14]` affine subspace yielding `64` pairwise-distinct valid `W[14]` words with **exact uniform marginals**.
2. *Exact `64`-way invariance on `bits 0..10` and `8`-way invariance on `bits 11..19`:* Every `\delta \in \mathrm{span}(B_{\mathrm{hi}})` vanishes on `bits 0..17`, so `w_{14}^L, w_{14}^R, E_{10}^{L/R}, A_6^{L/R}, c_{E,9}^{L/R}, c_{A,5}^{L/R}, ax_{L/R}, dA_{76}, dE_{11,10}` are identical modulo `2^{18}` across all `64` elements. Checking the `\sigma_0(W[14])` taps feeding `p_{13}` (`\sigma_0(x)[m] = x[(m+7)\bmod 32] \oplus x[(m+18)\bmod 32] \oplus x[m+3]`):
   - `m = 8` (`p_{13}[4]`): taps `{11, 15, 26}` -> **zero intersection with `B_{\mathrm{hi}}`** => `p_{13}[0..10]` and `dW_{13} \bmod 2^{11}` are **100% constant across all `64` vectors** (`64×` sharing of prologue + `bits 0..10`!).
   - `m = 11` (`p_{13}[11]`): taps `{14, 18, 29}` -> depends only on `b_{18} \oplus b_{29}` (`32×` shared).
   - `m = 12` (`p_{13}[12]`): taps `{15, 19, 30}` -> depends only on `b_{19} \oplus b_{29}` (`16×` shared).
   - `m = 15` (`p_{13}[15]`): taps `{1, 18, 22}` -> depends only on `b_{18}` (`8×` shared across `span(b_{21}, b_{27}, b_{28})`).
   - `m \in \{16, 17, 19\}` (`p_{13}[16, 17, 19]`): taps `{2, 19, 23}`, `{3, 20, 24}`, `{5, 22, 26}` -> **zero intersection with `{b_{21}, b_{27}, b_{28}}`** => `s15` (`bits 16..17`) and `s17 + b18` (`bits 18..19`) are **100% invariant across all `8` elements of `span(b_{21}, b_{27}, b_{28})`** (`8×` sharing!).
   - `m = 20` (`p_{13}[20]`): depends only on `b_{27}` (`4×` shared across `{b_{21}, b_{28}}` at bit `20`).
3. *Linearity of expectation & Bonferroni bound:* By uniform marginals, `\mathbb{E}[\sum_{i=0}^{63} I_i] = 64 q` holds identically. Even for two elements differing only in `b_{21}` (sharing `W[13] \bmod 2^{21}`), they diverge across `W[13][21..31]`, `s0(W[13])`, `s1(W[14])`, and all `69` constraints in `A1..A5` plus `A6` (`~105` bits of independent randomizing rounds `r = 8..13`), giving `\Pr[E_j \mid E_i] \le 2^{-95}` and relative Bonferroni overlap error `\le 32 \cdot 2^{-95} = 2^{-90}`. `\square`

---

## Proof Edge 3: Theorems 2 & 3 (`E[N_k] = 1`, `E[n_{45}] = 1`) & Exact 9-State Shifted-by-2 Carry-DP

### 3.1 Theorem 2 (Expected Root-to-Leaf Multiplicity `E[N_j] = 1` per Rung)
For each rung `j \in \{0..5\}`, fixing the preceding state and iterating over `W^L[13-j] \in \{0,1\}^{32}` (with `p_j` pinned bits -> `2^{32-p_j}` candidates) tests one 32-bit modular equation `\mathrm{err}_j(u) \equiv 0 \pmod{2^{32}}`. Averaging uniformly over the independent target offset `\mathrm{tgt}_j \in \mathbb{Z}/2^{32}\mathbb{Z}` (equivalently over the free upstream state words), each fixed `u` hits `\mathrm{err}_j(u) = 0` with exact probability `2^{-32}`. By linearity of expectation, the expected number of unconstrained 32-bit solutions is `2^{32} \cdot 2^{-32} = 1` (`2^{-p_j}` after `p_j` pins, and `2^{-r_j}` after all `r_j` linear leaf checks, summing over rungs `0..5` to `2^{-\sum r_j} = 2^{-83} = 2^{-D_{\mathrm{rem}}}`).

### 3.2 Theorem 3 (Front Conservation Law `E[n_{45}] = 1` & Exact 9-State Carry-DP)
At Rung `A6`, `(E_6, E_5, E_4)^{L/R}` and `dW[6] = -dW[15]` are fixed; the unknowns are `(x, y) = (E_3, E_2) \in (\mathbb{Z}/2^{32}\mathbb{Z})^2` (identical on `L` and `R` since `dW[0..3] = 0 \Rightarrow dS_4 = 0`), constrained by:
$$\mathrm{Ch}(E_5^R, E_4^R, x) - \mathrm{Ch}(E_5^L, E_4^L, x) \equiv t_6 \pmod{2^{32}}, \qquad \mathrm{Ch}(E_4^R, x, y) - \mathrm{Ch}(E_4^L, x, y) \equiv t_5 \pmod{2^{32}},$$
where `t_6 = (E_6^R - E_6^L) - (\Sigma_1(E_5^R) - \Sigma_1(E_5^L)) + dW_{15}` and `t_5 = (E_5^R - E_5^L) - (\Sigma_1(E_4^R) - \Sigma_1(E_4^L))`. Let `n_{45}(t_6, t_5)` denote the number of pairs `(x, y) \in \{0..2^{32}-1\}^2` solving both equations.
- **Conservation Identity (`E[n_{45}] = 1`):** For any fixed `(E_5^{L/R}, E_4^{L/R})`, each of the `2^{64}` pairs `(x, y)` determines a unique pair `(t_6(x), t_5(x, y)) \in (\mathbb{Z}/2^{32}\mathbb{Z})^2`. Summing over all `2^{64}` targets `(t_6, t_5)` therefore gives `\sum_{t_6, t_5} n_{45}(t_6, t_5) = 2^{64}`, so under uniform `(t_6, t_5)`:
  $$\mathbb{E}[n_{45}] \;=\; 2^{-64} \sum_{t_6, t_5} n_{45}(t_6, t_5) \;=\; 1.000 \quad (\text{exact}).$$
- **Exact Closure of the 9-State Shifted-by-2 Carry-DP (`r40p_rung6_count_from`):** Write bit `i` of the first equation as `c_{6,R}^{(i)} - c_{6,L}^{(i)} - t_6^{(i)} + r_6^{(i)} = 2 r_6^{(i+1)}`, where `c_{6,R}^{(i)}, c_{6,L}^{(i)}, t_6^{(i)} \in \{0, 1\}` and `r_6^{(0)} = 0`. Since `c_{6,R}^{(i)} - c_{6,L}^{(i)} - t_6^{(i)} \in \{-2, -1, 0, +1\}`, if `r_6^{(i)} \in \{-2, -1, 0\}` then `s = r_6^{(i)} + c_{6,R}^{(i)} - c_{6,L}^{(i)} - t_6^{(i)} \in \{-4, \dots, +1\}`. Whenever `s` is even, `s \in \{-4, -2, 0\}`, so `r_6^{(i+1)} = s / 2 \in \{-2, -1, 0\}` — hence `\{-2, -1, 0\}` is **strictly invariant**! Defining the unsigned shifted state `u_6 = r_6 + 2 \in \{0, 1, 2\}` (initial `u_6^{(0)} = 2`) yields the exact unsigned transition
  $$s_6 \;=\; u_6 + (c_{6,R}^{(i)} + 2) - c_{6,L}^{(i)} - t_6^{(i)} \;\in\; \{0, 1, 2, 3, 4, 5\}, \qquad s_6 \text{ even} \implies u_6^{(i+1)} = s_6 / 2 \in \{0, 1, 2\},$$
  and identically for `u_5 = r_5 + 2 \in \{0, 1, 2\}` (`3 \times 3 = 9` states). Modulo `2^{32}`, the final carry-out `(r_6^{(32)}, r_5^{(32)})` is discarded, so summing counts over all `9` states at `i = 32` equals `n_{45}` **identically** (exhaustively verified against brute force in `verify_r40_algebra_and_schedule.py`, `dp9_exact_ok = 1`).

---

## Proof Edge 4: Exact Deterministic Worst-Case Bounds on `F_4`, `F_{16}`, `F_{25}` & Phase-2 `CV_1` Register Independence

### 4.1 Deterministic Worst-Case `F_4 <= 21.0000 b` (Explicit `10 \times 10` Lower-Triangular Pivot Matrix)
Phase 2 requires `W[4]^R - W[4]^L = dW[4] = -dW[13]` and `d\sigma_0(W[4]) = -dW[12] = +d\sigma_0(W[13])`. Restrict to the `k = 0` carry-free branch `W[4]^L[j] = \neg W[13]^L[j]` for all `11` bits `j \in X_0[13] = \{4, 11, 12, 15, 16, 17, 19, 20, 21, 22, 28\}` (fixing `11` bits so `W[4]^R = W[4]^L \oplus X_0[13]` and `W[4]^R - W[4]^L = -dW[13]` identically). Direct evaluation gives `\sigma_0(X_0[13]) = \texttt{0xc42b802c} = \{2, 3, 5, 15, 16, 17, 19, 21, 26, 30, 31\}`. Bit `31` is signless modulo `2^{32}`; setting `\sigma_0(W[4]^L)[m] = \sigma_0(W[13]^L)[m]` on the `10` non-MSB bits `m` forces `d\sigma_0(W[4]) = d\sigma_0(W[13]) = -dW[12]` identically. Restricting the `10` `\sigma_0` rows to the `21` free bits outside `X_0[13]` yields an explicit `10 \times 10` strictly lower-triangular system:

| Row `m` | `\sigma_0(W[4])[m]` full taps | Free taps outside `X_0[13]` | Unique Triangular Pivot |
|---:|---|---|---:|
| `30` | `{5, 16}` | `{5}` | **`5`** |
| `2` | `{5, 9, 20}` | `{5, 9}` | **`9`** |
| `19` | `{5, 22, 26}` | `{5, 26}` | **`26`** |
| `3` | `{6, 10, 21}` | `{6, 10}` | **`6`** |
| `5` | `{8, 12, 23}` | `{8, 23}` | **`8`** |
| `16` | `{2, 19, 23}` | `{2, 23}` | **`2`** |
| `15` | `{1, 18, 22}` | `{1, 18}` | **`18`** |
| `26` | `{1, 12, 29}` | `{1, 29}` | **`29`** |
| `17` | `{3, 20, 24}` | `{3, 24}` | **`3`** |
| `21` | `{7, 24, 28}` | `{7, 24}` | **`7`** |

Each pivot appears in **zero** preceding rows, so the `21 \times 32` affine system has exact full rank `21` for **100%** of dynamic `(dW[13], dW[12])` emitted by Phase 1 (`\ge 2^{11}` exact solutions, **`\Pr[F_4] \ge 2^{-21.0000}`**, zero dead cores).

### 4.2 Deterministic Worst-Case `F_{16} <= 7.0000 b` (7 Pairwise-Disjoint Supports)
With `dW[16] = +2^{28}`, restricting to `k = 0` (`W[16]^L[28] = 0`) gives `\sigma_0(2^{28}) = \{10, 21, 25\} = X_0[15]` and `\sigma_1(2^{28}) = \{9, 11, 18\} = X_0[11]`. Given `W[16]^L[28] = 0`, the `6` sign constraints `d\sigma_0(W[16]) = -dW[15]` and `d\sigma_1(W[16]) = -dW[11]` reduce to:
- `W[16][13] \oplus W[16][17] = \neg W[15][10] = 0` (`\sigma_0[10]`, locked `0` by `W[15][10] = 1`),
- `W[16][7] \oplus W[16][24] = \neg W[15][21]` (`\sigma_0[21]`), `W[16][0] \oplus W[16][11] = \neg W[15][25]` (`\sigma_0[25]`),
- `W[16][19] \oplus W[16][26] = \neg W[11][9]` (`\sigma_1[9]`), `W[16][21] \oplus W[16][30] = \neg W[11][11]` (`\sigma_1[11]`), `W[16][3] \oplus W[16][5] = \neg W[11][18]` (`\sigma_1[18]`).

The seven bit supports `{28}, \{13, 17\}, \{7, 24\}, \{0, 11\}, \{19, 26\}, \{21, 30\}, \{3, 5\}` are **pairwise disjoint**, so the rank is identically `7` across all `32` dynamic sign patterns (**`\Pr[F_{16}] \ge 2^{-7.0000}`**, zero dead cores).

### 4.3 Deterministic Worst-Case `F_{25} <= 3.9126 b` (`17/256` Exact Carry-Chain Proof)
With `dW[25] = -2^{28}` and dynamic target `t_{25} = s_9 \cdot 2^9 + s_{11} \cdot 2^{11} + s_{18} \cdot 2^{18}` (`s_9, s_{11}, s_{18} \in \{-1, +1\}`), partitioning `W[25]^L` by borrow-chain length `k` of `W[25]^L - 2^{28}` gives:
- **`k = 0` (`W[25][28] = 1`, `x = \{28\}`):** `3` disjoint constraints `{19, 26}, \{21, 30\}, \{3, 5\}` disjoint from `{28}` -> exact rank `4` -> **`2^{28}`** solutions for all `8` sign patterns.
- **`k = 1` (`W[25][28] = 0, W[25][29] = 1`, `x = \{28, 29\}`):** `\sigma_1(x) = \{9, 10, 11, 12, 18, 19\}` decomposes into three unique carry pairs `s_j \cdot 2^j = (-s_j) \cdot 2^j + s_j \cdot 2^{j+1}` on six pairwise-disjoint bit supports `{19, 26}, \{20, 27\}, \{21, 30\}, \{22, 31\}, \{3, 5\}, \{4, 6\}` disjoint from `{28, 29}` -> exact rank `8` -> **`2^{24}`** solutions for all `8` sign patterns.
- **`k = 2` (`W[25][28..29] = 0, W[25][30] = 1`):** Bit `11` cancels (`\sigma_1(x) = \{9, 10, 12, 13, 18, 19, 20\}`), yielding `2^{22}` solutions iff `s_9 = s_{11}` (via `s_9(-1 - 2 - 8 + 16) = 5 s_9`) and `0` when `s_9 = -s_{11}` (`|\pm 8 \pm 16 \pm 1 \pm 2| \ge 5 > 3`).
- Summing disjoint `k = 0, 1` branches gives **`\Pr[F_{25}] \ge (2^{28} + 2^{24})/2^{32} = 17/256 = 2^{-3.912537} > 2^{-3.9126}`** for **100%** of dynamic Phase-1 cores!

### 4.4 Phase-2 `CV_1` Register-Independence Factorization
In `r40d_invert8_s(CV_1, S_8)`, `CV_1 = (A_3, A_2, A_1, A_0, E_3, E_2, E_1, E_0)` (8 independent 32-bit uniform words under 40-round `Compress40(IV, B_0)`) maps bijectively onto `(W[0..7]^L)`:
1. **`Ch_4 & Ch_5 & F_6` (`r40d_word_hot_eval1`):** Depends **strictly** on `(CV_1[0], CV_1[1])` via `E_3 = CV_1[0] + c_{e3}` and `E_2 = CV_1[1] + c_{e2} - \mathrm{Maj}(a_1, a_0, CV_1[0])`.
2. **`F_4` (`W[4]^L`):** From `r = 4`, `W[4]^L = (E_8^L - A_4^L) - E_4 - \Sigma_1(E_7) - \mathrm{Ch}(E_7, E_6, E_5) - K_4` where `E_4 = A_0 + (A_4 - T_{2,0})` depends linearly (`-CV_1[3]`) on `CV_1[3]` (with `E_5` linear in `CV_1[2]`), completely independent of `(CV_1[0], CV_1[1])`!
3. **`F_{16}` (`W[16]^L`) & `r = 17..25`:** `W[16]^L = W[0]^L + \sigma_0(W[1]^L) + W[9]^L + \sigma_1(W[14]^L)` depends linearly (`-CV_1[7]`) on `CV_1[7]` (via `W[0] = t_{1,0} - E_0 - \dots`) and `CV_1[6]` (via `W[1]`), independent of `CV_1[0..5]`.
4. **`F_{25}` (`W[25]^L`):** As verified in `verify_r40_algebra_and_schedule.py`, `W[25]^L = W[2]^L + \text{const}(W[3..15], W[16], W[17])` depends linearly (`-CV_1[5]`) on `CV_1[5]` (via `W[2] = t_{1,2} - E_2 - \dots`), independent of `CV_1[0..4, 6..7]`.

Hence, conditioned on `S_8` and `(Ch_4 & Ch_5 & F_6)`, the words `(W[4]^L, W[16]^L, W[25]^L)` remain uniform and mutually independent across the remaining `6` registers `CV_1[2..7]`, justifying the exact factorization `P_{\mathrm{core}} = P(Ch_{45} \land F_6 \mid S_8) \cdot P(F_4) \cdot P(F_{16}) \cdot P(F_{25}) \cdot P(r=17..25 \mid S_{16}, F_{16}, F_{25})`.

### 4.5 Deterministic Cold-Cap Overflow Bound (`n_{45} <= 2^{38}`, `R40D_COLD_CAP = 256` -> Chernoff `< 2^{-235}`/epoch)
Because `E_3 = CV_1[0] + c_{e3}` and `E_2 = CV_1[1] + c_{e2} - \mathrm{Maj}(a_1, a_0, CV_1[0])` define an exact bijection `(CV_1[0], CV_1[1]) \leftrightarrow (E_3, E_2)` on `(\mathbb{Z}/2^{32}\mathbb{Z})^2`, every Phase-1 core accepted under the hard upper cap `n_{45} \le \texttt{R40P\_MAX\_N45} = 2^{38}` triggers `r40d_word_hot_eval1 == 1` with per-trial probability `p_{\mathrm{cold}} = (n_{45}/2^{64}) \cdot p_6 \le 2^{38}/2^{64} = 2^{-26}` (even unconditionally setting `p_6 = 1`). Across each `2^{32}`-trial Phase-2 epoch (`R40D_BATCHES = 2^{26}` × `64` lanes), the cold-entry count `X \sim \mathrm{Binomial}(2^{32}, p_{\mathrm{cold}})` has mean `\mu \le 2^{32} \cdot 2^{-26} = 64`. Applying the exact multiplicative Chernoff bound at `R40D_COLD_CAP = 256 = (1 + 3) \cdot 64` (`\delta = 3`):
$$\Pr[X \ge 256] \;\le\; \left(\frac{e^3}{4^4}\right)^{64} \;=\; \exp\!\big(64(3 - 8\ln 2)\big) \;=\; 1.81 \times 10^{-71} \;<\; 2^{-235}$$
per epoch. By the union bound over all `\le 2^{70}` Phase-2 epochs (`\le 2^{102}` total `B_0` trials), the probability of even a single cold-cap drop across the entire attack is `< 2^{70} \cdot 2^{-235} = 2^{-165} < 10^{-49}` (strictly zero effective loss in `\Pr[\text{collision}]`; for typical accepted cores with `p_6 \le 2^{-8}`, `\mu \le 0.25` and `\Pr[X \ge 256] < 10^{-500}`).

---

## Proof Edge 5: Exact Derivation of `r40p_sample_s16_r1l0` (`dA_{16} = dE_{16} = 0`, `dAE = 0`, `S_{17}` Closure, & Carry-Cliff Locks)

`r40p_sample_s16_r1l0` draws `(a_{15}^L, a_{14}^L, e_{14}^L, e_{15}^L, a_{13}^L, e_{13}^L, c_A, a_{16})` and applies five exact deterministic algebraic locks at `0.000 b` Phase-1 cost:
1. **`r = 16` zero output difference (`dA_{16} = dE_{16} = 0`):** Setting `a_{12}^R = a_{12}^L + dT_{2,16}` and `e_{12}^R = e_{12}^L - dT_{2,16} - dT_{1,rs}` forces `dT_{1,16} = e_{12}^R - e_{12}^L + dT_{1,rs} = -dT_{2,16}`, so `dA_{16} = dT_{1,16} + dT_{2,16} = 0` and `dE_{16} = (a_{12}^R - a_{12}^L) + dT_{1,16} = dT_{2,16} - dT_{2,16} = 0` **identically for every `W[16]`**.
2. **`dAE = 0` lock (`A_{16} == E_{16}` identically for every `W[16]`):** Setting `a_{12}^L = T_{2,16}^L` gives `E_{16}^L = a_{12}^L + T_{1,16}^L = T_{2,16}^L + T_{1,16}^L = A_{16}^L` identically, eliminating `2.0 b` of `r = 17` `\mathrm{Maj}/\mathrm{Ch}` mismatch across `A_{16}, E_{16}`.
3. **`S_{17}` closure (`dA_{17} = +dk`, `dE_{17} = 0` at target `a_{16}`):** Choosing `a_{15}^R = a_{15}^L`, `a_{14}^R = a_{14}^L \oplus \texttt{0x04428048}`, `e_{14}^R = e_{14}^L \oplus \texttt{0x04008040}`, `e_{15}^R = e_{15}^L \oplus \texttt{0x00010440}` with `a_{14}^L = \neg e_{14}^L` on `S_0(p) = \texttt{0x04008040}`, `e_{15}^L[6] = e_{14}^L[6]`, `dA_{13} = d\mathrm{Maj}_{17} - dk`, `dE_{13} = -dA_{13} - d\mathrm{Ch}_{17}` guarantees exact `r = 17` differential closure (`dT_{1,17} = -dA_{13} = dk - d\mathrm{Maj}_{17}`, hence `dA_{17} = +dk` and `dE_{17} = 0`, feeding `dE_{21} = +dk` to cancel `dW[25] = -dk` at `r = 25`) whenever `A_{16} = c_A + W[16]` agrees with `a_{16}` on the active bits.
4. **Carry-cliff killer locks (`C_A[10..17, 26..28]` & `b17`):** Setting `e_{12}^L = c_A - (S_1(e_{15}^L) + \mathrm{Ch}(e_{15}^L, e_{14}^L, e_{13}^L) + K_{16} + T_{2,16}^L)` makes `A_{16}^L = c_A + W[16]^L`. Locking `c_A[10..12] = \neg a_{16}[10]`, `c_A[13] = a_{16}[10]`, `c_A[15..17] = a_{16}[15..17]`, `c_A[26..27] = \neg a_{16}[26]`, `c_A[28] = a_{15}^L[28] \oplus c_A[26]`, and `a_{16}[17] = a_{14}^L[17] \oplus e_{15}^L[16] \oplus 1` suppresses carry-chain cliffs in `r = 18..20`, keeping `r = 17..25` tightly concentrated (`< 0.5 b` spread across all 32 `(tF16s0, tF16s1)` sign patterns).
5. **`W[15][10] = 1` reverse lock (`0.000 b`):** Forces `s0(W[16])[10] = 0 \iff W[16][13] = W[16][17]` on 100% of cores.

---

## Proof Edge 6: Exact Unbiased `1/n_{45}`-Reweighted Horvitz-Thompson IS, Jensen Concavity, Disjoint Design/Holdout Split, & 4-Way Bonferroni Maurer-Pontil Simultaneous LCB

To eliminate **both** the dropped `F_6`-guard pass-rate factor, any size bias from planting `(x, y)`, and any post-hoc hyperparameter selection bias, Phase 1 and Phase 2 are calibrated **jointly** under a strictly disjoint two-stage protocol at the frozen `v5a` operating point (`k = 27`, `n_{45} \in [2^{27}, 2^{38}]`, `f6_thr = 4` of `512`, `d = 5.0`, `R40D_COLD_CAP = 256`, `ctrl192`):

0. **Strictly Disjoint Design vs. Held-Out Scoring Protocol (Zero Selection Bias):**
   - **Design Run (`seed = 426901`):** Sweeps `(k, f6_thr, d)` once to select and freeze `(k = 27, n_{45} \in [2^{27}, 2^{38}], f6_thr = 4, d = 5.0, R40D_COLD_CAP = 256)` under strict 32-bit `ctrl192` costing. No estimate from `seed = 426901` enters `claim.json` or the final success-probability certificate.
   - **Held-Out Scoring Runs (`seed = 694202` for stats, `seed = 694203` for Phase 1):** Evaluate **only** the pre-frozen `(27, [2^{27}, 2^{38}], 4, 5.0)` operating point on completely fresh independent draws (`v5a_stats_calib_holdout.json` on `seed = 694202`, and `v5a_p1_calib_holdout.json` on `seed = 694203` after locking the two final `s0_11_15` chunk caps so all 11 chunk caps clear `z >= 6.94`) with **zero** post-hoc hyperparameter search, using a **4-way simultaneous Bonferroni budget `\delta = 0.01 / 4 = 0.0025`** (`\mathrm{FWER} \le 0.01`, exact 99% simultaneous confidence across `a_{\mathrm{UCB}}`, `b_{\mathrm{LCB}}`, `\mathrm{surv}_{\mathrm{tree,LCB}}`, and `P_{\mathrm{tail,LCB}}`).

1. **Exact Unbiased HT Measure:** Draw `N` i.i.d. instances `(E_4^{L/R}, E_5^{L/R}, x, y)` uniformly, set `(t_6, t_5)` from `(x, y)`, and compute `n_{45} = |(Ch_5 \land Ch_6)| \ge 1` via the exact 9-state DP. Because the planting density satisfies `q(t_6, t_5) = n_{45}(t_6, t_5) \cdot 2^{-64}`, for **every** measurable function `\phi(C)` of a core `C` with `\phi(C) = 0` whenever `n_{45}(C) = 0`:
   $$\mathbb{E}_q\!\left[\frac{\phi(C)}{n_{45}(C)}\right] \;=\; \sum_{C:\, n_{45}(C) > 0} \frac{n_{45}(C)}{2^{64}} \cdot \frac{\phi(C)}{n_{45}(C)} \;=\; \mathbb{E}_{\mathrm{unif}}[\phi(C)] \qquad (\text{EXACT!}).$$
2. **Exact Joint Acceptance & Concave Jensen Lower Bound:** Let `I_{\mathrm{band},i} := \mathbf{1}\{2^{27} \le n_{45,i} \le 2^{38}\}`. For each trial `i = 1, \dots, N` with `I_{\mathrm{band},i} = 1`, run the exact online guard `G_i \in \{0, 1\}` (`r40p_rung6_guard_f6`: `>= 4` `F_6` hits out of `512` uniform `Ch_{45}` draws, `rr < 32` rejection), then draw `N_{\mathrm{eval}} = 16,384` **independent** uniform `(x', y')` samples from `Ch_{45}` to form the unbiased estimator `\hat{p}_{6,i} = H_{\mathrm{eval},i} / N_{\mathrm{eval}}` with `\mathbb{E}[\hat{p}_{6,i} \mid C_i, G_i] = p_{6,\mathrm{true}}(C_i)`. Define the two strictly bounded random variables in `[0, U]` with `U = 2^{-k} = 2^{-27}`:
   $$A_i := \frac{I_{\mathrm{band},i} \cdot \mathbf{1}\{G_i = 1\}}{n_{45,i}} \in [0, 2^{-27}], \qquad B_i := A_i \cdot \Big(1 - \exp\!\big(-c_i \cdot \hat{p}_{6,i}\big)\Big) \in [0, 2^{-27}],$$
   where `c_i = N_2 \cdot (n_{45,i} / 2^{64}) \cdot 2^{-21} \cdot 2^{-7} \cdot (17/256) \cdot P_{\mathrm{tail,LCB}}` is a deterministic worst-case lower bound on `N_2 \cdot P_{\mathrm{core}}(C_i) / p_{6,\mathrm{true}}(C_i)` (with `d = 5.0` calibrating `N_2` relative to `2^{27}`).
   - **Jensen Concavity Lemma:** Because `g(p) = 1 - e^{-c_i p}` has `g''(p) = -c_i^2 e^{-c_i p} < 0`, Jensen's inequality gives
     $$\mathbb{E}[B_i \mid C_i, G_i] \;=\; A_i \cdot \mathbb{E}\!\big[1 - e^{-c_i \hat{p}_{6,i}} \mid C_i, G_i\big] \;\le\; A_i \cdot \Big(1 - e^{-c_i p_{6,\mathrm{true}}(C_i)}\Big).$$
   - Taking outer expectation over `q`, `a := \mathbb{E}[A_i] = P_{\mathrm{acc}} = \Pr[2^{27} \le n_{45} \le 2^{38} \land G = 1]` and `b := \mathbb{E}[B_i] \le Y_{\mathrm{joint}}(N_2) = \mathbb{E}[I_{\mathrm{band}} \mathbf{1}\{G = 1\}(1 - e^{-N_2 P_{\mathrm{core}}})]` **without any size bias, proxy threshold error, or normality assumption**.
3. **Exact Simultaneous Composite Collision Probability Bound (Monotonicity Proof):** Let `r = N_1 \cdot 2^{-D_{\mathrm{rem}}} \cdot \mathrm{surv}_{\mathrm{tree,LCB}}`. The exact composite 2-phase collision probability satisfies (modulo `< 2^{-165}` cold-cap overflow and `\le 2^{-90}` `B_{\mathrm{hi}}` Bonferroni overlap):
   $$\Pr[\text{collision}] \;\ge\; \big(1 - e^{-r a}\big) \cdot \frac{Y_{\mathrm{joint}}}{a} \;\ge\; \frac{1 - e^{-r a}}{a} \cdot b \;=:\; F(a, b).$$
   - Differentiating `h(x) = (1 - e^{-x})/x` for `x > 0` yields `h'(x) = (e^{-x}(1 + x) - 1)/x^2 < 0`, so `F(a, b)` is **strictly decreasing in `a`** and **strictly increasing in `b`**.
   - By Maurer–Pontil (2009) empirical-Bernstein for i.i.d. random variables in `[0, U]` with `U = 2^{-27}`, sample mean `\bar{X}`, and unbiased sample variance `V_N`:
     $$\Pr\!\left[\mu > \bar{X} + \sqrt{\frac{2 V_N \ln(2/\delta)}{N}} + \frac{7 U \ln(2/\delta)}{3(N - 1)}\right] \le \delta, \qquad \Pr\!\left[\mu < \bar{X} - \sqrt{\frac{2 V_N \ln(2/\delta)}{N}} - \frac{7 U \ln(2/\delta)}{3(N - 1)}\right] \le \delta.$$
   - Applying the 4-way simultaneous Bonferroni budget `\delta = 0.0025` to each of the 4 held-out bounds (`a_{\mathrm{UCB}}`, `b_{\mathrm{LCB}}`, `\mathrm{surv}_{\mathrm{tree,LCB}}`, and worst-case exact Chernoff–KL binomial `P_{\mathrm{tail,LCB}}` across all 32 dynamic `(tF16s0, tF16s1)` sign patterns; `\mathrm{FWER} \le 4 \times 0.0025 = 0.01`, exact **99% simultaneous distribution-free confidence**) yields the airtight final lower bound:
     $$\Pr[\text{collision}] \;\ge\; \frac{1 - \exp(-r \cdot a_{\mathrm{UCB}})}{a_{\mathrm{UCB}}} \cdot b_{\mathrm{LCB}} \;-\; 2^{-89} \;-\; 2^{-165} \;\ge\; 0.3905 \;\ge\; 0.3901.$$

---

## Calibration & Verification Receipts (DISJOINT HELD-OUT SCORING RUN (4-way Bonferroni, FWER <= 0.01))

- **Frozen operating point:** `k = 27` (`n45 in [2^27, 2^38]`), `f6_thr = 4` of `512`, `d = 5.0`, `R40D_COLD_CAP = 256`, strict 32/64-bit promoted width, `ctrl192` (`192 g` per branch/join/call).
- **Bonferroni budget:** `delta = 0.002500` per bound across 4 held-out bounds (`a_UCB`, `b_LCB`, `surv_tree_LCB`, `P_tail_LCB`).
- **Phase-1 holdout calibration (`seed = 694203`, `N_planted = 32768`, `N_chunks = 32 x 2^20`):**
  - `tree_surv_pt = 0.956116`, `tree_surv_LCB = 0.952828`, `trunc_pt = 0.0647 b`, `trunc_UB = 0.0697 b`, **billed `total_trunc_UB = 0.0797 b`** (incl. `+0.0100 b` margin).
  - Live chunk caps: `w14_frac = 1.000000`, `0` cap hits, minimum `z_margin = 6.94`.

| Rung | Found | Hit | Cap | Mean steps | Max steps |
|---|---:|---:|---:|---:|---:|
| `A0_02` | 32768 | 32768 | 8 | 3.757 | 7 |
| `A0_3_10` | 32768 | 32768 | 130 | 13.919 | 108 |
| `A0_11_15` | 32768 | 32768 | 16 | 5.754 | 9 |
| `A0_S2` | 32768 | 32768 | 256 | 14.415 | 100 |
| `A1` | 32768 | 32565 | 4096 | 391.200 | 25869 |
| `A2` | 32767 | 32011 | 16384 | 2542.947 | 242894 |
| `A3` | 32768 | 32688 | 8192 | 484.961 | 64062 |
| `A4` | 32768 | 32500 | 16384 | 1475.052 | 143513 |
| `A5` | 32768 | 32612 | 8192 | 616.541 | 49004 |

| Chunk Counter | Cap | Mean | Mean/`W14` | Std % | Max | `z` margin | Hits |
|---|---:|---:|---:|---:|---:|---:|---:|
| `s0_02` | 56000 | 49259.3 | 0.046977 | 0.696% | 49848 | 19.67 | 0 |
| `s0_3_10_c` | 38000 | 32901.3 | 0.031377 | 1.413% | 33836 | 10.97 | 0 |
| `s0_3_10` | 196608 | 164510.3 | 0.156889 | 1.658% | 170352 | 11.77 | 0 |
| `s0_11_15_c` | 180224 | 132092.2 | 0.125973 | 3.588% | 142632 | 10.15 | 0 |
| `s0_11_15` | 393216 | 296074.2 | 0.282358 | 3.948% | 323250 | 8.31 | 0 |
| `s1_lo_c` | 22528 | 16341.2 | 0.015584 | 5.458% | 18061 | 6.94 | 0 |
| `s1_lo` | 81920 | 57226.2 | 0.054575 | 5.560% | 62894 | 7.76 | 0 |
| `s1_hi_c` | 13312 | 8220.5 | 0.007840 | 7.005% | 9227 | 8.84 | 0 |
| `s1_hi` | 303104 | 197246.6 | 0.188109 | 6.965% | 222412 | 7.71 | 0 |
| `s2_c` | 1792 | 1037.5 | 0.000989 | 9.716% | 1284 | 7.49 | 0 |
| `s2` | 32768 | 13366.4 | 0.012747 | 11.956% | 16790 | 12.14 | 0 |

- **Unbiased `1/n45`-reweighted HT IS & Jensen-exact `Y_joint` (`seed = 694202`, `N_ht = 65536`, `N_guard = 512`, `N_eval = 16384`):**
  - `P(n45 > 0) = 2^-29.0035`, `n_acc_raw = 45415`, `guard_pass_rate_ht = 0.77920`.
  - `a_mean = 2.876255199575e-10`, `a_LCB = 2.727284399041e-10`, **`a_UCB = 3.025226000109e-10`** (`rad_var = 1.312383e-11`, `rad_rng = 1.773249e-12`).
  - `b_mean = 2.214056961388e-10`, **`b_LCB = 2.114572678839e-10`** (`rad_var = 8.175179e-12`, `rad_rng = 1.773249e-12`).
  - Conditional yield: `q_cond_pt = 0.76977`, **`q_cond_LCB = b_LCB / a_UCB = 0.69898`**.

- **All-32-pattern `S_16` `r=17..25` unmodified-40R MC (`64/64` cores, `all_32_f16_ge_2m7 = True`):**
  - `F_16` worst `total_w = 33816576` (`6.98877 b <= 7.0000 b` on all 32 patterns).
  - `min_tot = 37.1261 b`, `median_tot = 37.3982 b`, `max_tot = 37.8499 b`; single-core `z=3.29` max `= 38.2348 b`, Wilson bonf `= 38.3637 b`, exact 4-way Bonferroni Chernoff-KL binomial UB (`alpha_stage = 5.58e-06`, zero normal approx) **billed `max_tot_UB = 38.4383 b`** (`+1.0401 b` above 64-core median `37.3982 b`).

| Pat | Rep | `tF16s0` | `tF16s1` | `F_16 w` | `r=17` | `r=18` | `r=19..20` | `r=21..25` | Total | `tot_UB(z=3.29)` | `tot_UB_KL` |
|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | `0xfde00400` | `0xfffbf600` | 33824768 | 8.3712 | 9.0317 | 9.8476 | 10.0172 | 37.2676 | 37.6508 | 37.8526 |
| 0 | 1 | `0xfde00400` | `0xfffbf600` | 33824768 | 8.3797 | 8.9345 | 9.9897 | 9.8699 | 37.1738 | 37.5499 | 37.7477 |
| 1 | 0 | `0xfde00400` | `0xfffbfa00` | 33816576 | 8.4200 | 9.0293 | 9.9929 | 9.9144 | 37.3566 | 37.7124 | 37.8987 |
| 1 | 1 | `0xfde00400` | `0xfffbfa00` | 33816576 | 8.3939 | 9.0154 | 9.9680 | 10.0685 | 37.4458 | 37.8359 | 38.0417 |
| 2 | 0 | `0xfde00400` | `0xfffc0600` | 33816576 | 8.3879 | 8.9910 | 10.0753 | 9.8715 | 37.3258 | 37.6799 | 37.8652 |
| 2 | 1 | `0xfde00400` | `0xfffc0600` | 33816576 | 8.4129 | 9.0171 | 10.1237 | 9.7377 | 37.2914 | 37.6411 | 37.8237 |
| 3 | 0 | `0xfde00400` | `0xfffc0a00` | 33824768 | 8.4363 | 8.9908 | 10.1155 | 9.9894 | 37.5321 | 37.9245 | 38.1314 |
| 3 | 1 | `0xfde00400` | `0xfffc0a00` | 33824768 | 8.4206 | 9.0178 | 10.1134 | 9.8732 | 37.4251 | 37.8116 | 38.0151 |
| 4 | 0 | `0xfde00400` | `0x0003f600` | 33824768 | 8.3788 | 9.0744 | 10.2098 | 10.0999 | 37.7629 | 38.1682 | 38.3828 |
| 4 | 1 | `0xfde00400` | `0x0003f600` | 33824768 | 8.4128 | 9.0121 | 10.0493 | 9.9748 | 37.4491 | 37.8093 | 37.9982 |
| 5 | 0 | `0xfde00400` | `0x0003fa00` | 33816576 | 8.4144 | 8.9758 | 9.9431 | 10.0512 | 37.3845 | 37.7718 | 37.9760 |
| 5 | 1 | `0xfde00400` | `0x0003fa00` | 33816576 | 8.4112 | 9.0005 | 9.8812 | 9.8332 | 37.1261 | 37.4733 | 37.6547 |
| 6 | 0 | `0xfde00400` | `0x00040600` | 33816576 | 8.4178 | 9.0105 | 9.9895 | 9.9127 | 37.3306 | 37.6857 | 37.8717 |
| 6 | 1 | `0xfde00400` | `0x00040600` | 33816576 | 8.4164 | 9.0147 | 9.9405 | 9.7927 | 37.1643 | 37.5113 | 37.6926 |
| 7 | 0 | `0xfde00400` | `0x00040a00` | 33824768 | 8.4390 | 8.9946 | 9.9893 | 9.7316 | 37.1545 | 37.4996 | 37.6797 |
| 7 | 1 | `0xfde00400` | `0x00040a00` | 33824768 | 8.4072 | 9.0298 | 10.0053 | 9.8834 | 37.3257 | 37.6794 | 37.8646 |
| 8 | 0 | `0xfe200400` | `0xfffbf600` | 33824768 | 8.4225 | 9.0747 | 9.8742 | 9.8448 | 37.2162 | 37.5929 | 37.7908 |
| 8 | 1 | `0xfe200400` | `0xfffbf600` | 33824768 | 8.4052 | 9.0285 | 9.8518 | 9.9266 | 37.2121 | 37.5640 | 37.7483 |
| 9 | 0 | `0xfe200400` | `0xfffbfa00` | 33816576 | 8.4005 | 9.0020 | 9.9117 | 9.9196 | 37.2339 | 37.6135 | 37.8132 |
| 9 | 1 | `0xfe200400` | `0xfffbfa00` | 33816576 | 8.4465 | 8.9831 | 9.9629 | 9.9766 | 37.3691 | 37.7273 | 37.9151 |
| 10 | 0 | `0xfe200400` | `0xfffc0600` | 33816576 | 8.4052 | 9.0640 | 9.9225 | 10.0531 | 37.4449 | 37.8352 | 38.0410 |
| 10 | 1 | `0xfe200400` | `0xfffc0600` | 33816576 | 8.3837 | 9.0077 | 10.0516 | 10.0724 | 37.5154 | 37.8808 | 38.0728 |
| 11 | 0 | `0xfe200400` | `0xfffc0a00` | 33824768 | 8.4538 | 9.0204 | 10.0115 | 10.2565 | 37.7422 | 38.1200 | 38.3194 |
| 11 | 1 | `0xfe200400` | `0xfffc0a00` | 33824768 | 8.4189 | 9.0248 | 10.0259 | 9.7975 | 37.2671 | 37.6171 | 37.8001 |
| 12 | 0 | `0xfe200400` | `0x0003f600` | 33824768 | 8.4066 | 8.9858 | 10.0191 | 10.0247 | 37.4362 | 37.8255 | 38.0308 |
| 12 | 1 | `0xfe200400` | `0x0003f600` | 33824768 | 8.4176 | 9.0020 | 10.0757 | 10.3546 | 37.8499 | 38.2348 | 38.4383 |
| 13 | 0 | `0xfe200400` | `0x0003fa00` | 33816576 | 8.4248 | 9.0254 | 9.9895 | 10.2810 | 37.7206 | 38.1266 | 38.3418 |
| 13 | 1 | `0xfe200400` | `0x0003fa00` | 33816576 | 8.4052 | 9.0236 | 9.9613 | 10.0474 | 37.4375 | 37.7996 | 37.9896 |
| 14 | 0 | `0xfe200400` | `0x00040600` | 33816576 | 8.4385 | 9.0413 | 9.9855 | 9.9109 | 37.3762 | 37.7603 | 37.9625 |
| 14 | 1 | `0xfe200400` | `0x00040600` | 33816576 | 8.4250 | 9.0208 | 10.0466 | 10.0436 | 37.5361 | 37.9298 | 38.1376 |
| 15 | 0 | `0xfe200400` | `0x00040a00` | 33824768 | 8.4681 | 9.0038 | 10.1754 | 9.9568 | 37.6041 | 37.9989 | 38.2072 |
| 15 | 1 | `0xfe200400` | `0x00040a00` | 33824768 | 8.4102 | 9.0142 | 9.9427 | 9.8581 | 37.2252 | 37.5756 | 37.7588 |
| 16 | 0 | `0x01e00400` | `0xfffbf600` | 33824768 | 8.4211 | 9.0030 | 10.0713 | 10.0247 | 37.5202 | 37.9123 | 38.1193 |
| 16 | 1 | `0x01e00400` | `0xfffbf600` | 33824768 | 8.4062 | 9.0202 | 10.0344 | 10.2216 | 37.6825 | 38.0858 | 38.2994 |
| 17 | 0 | `0x01e00400` | `0xfffbfa00` | 33816576 | 8.4209 | 9.0094 | 9.9751 | 10.0303 | 37.4357 | 37.7973 | 37.9870 |
| 17 | 1 | `0x01e00400` | `0xfffbfa00` | 33816576 | 8.4632 | 9.0046 | 10.0167 | 10.0531 | 37.5376 | 37.9029 | 38.0947 |
| 18 | 0 | `0x01e00400` | `0xfffc0600` | 33816576 | 8.3788 | 8.9987 | 10.0689 | 9.8732 | 37.3198 | 37.6737 | 37.8590 |
| 18 | 1 | `0x01e00400` | `0xfffc0600` | 33816576 | 8.3939 | 8.9768 | 9.9446 | 10.0551 | 37.3703 | 37.7576 | 37.9618 |
| 19 | 0 | `0x01e00400` | `0xfffc0a00` | 33824768 | 8.4215 | 9.0260 | 10.0727 | 9.9408 | 37.4610 | 37.8203 | 38.0086 |
| 19 | 1 | `0x01e00400` | `0xfffc0a00` | 33824768 | 8.4163 | 9.0564 | 9.9685 | 10.0360 | 37.4772 | 37.8679 | 38.0740 |
| 20 | 0 | `0x01e00400` | `0x0003f600` | 33824768 | 8.4170 | 8.9768 | 10.0402 | 10.0685 | 37.5025 | 37.8958 | 38.1034 |
| 20 | 1 | `0x01e00400` | `0x0003f600` | 33824768 | 8.3801 | 9.0229 | 10.0101 | 9.9622 | 37.3753 | 37.7327 | 37.9201 |
| 21 | 0 | `0x01e00400` | `0x0003fa00` | 33816576 | 8.4250 | 9.0049 | 9.9896 | 9.9514 | 37.3709 | 37.7283 | 37.9156 |
| 21 | 1 | `0x01e00400` | `0x0003fa00` | 33816576 | 8.4302 | 9.0463 | 9.9996 | 9.9968 | 37.4729 | 37.8627 | 38.0683 |
| 22 | 0 | `0x01e00400` | `0x00040600` | 33816576 | 8.4030 | 8.9846 | 9.8688 | 10.0647 | 37.3211 | 37.7061 | 37.9091 |
| 22 | 1 | `0x01e00400` | `0x00040600` | 33816576 | 8.3659 | 9.0111 | 10.0557 | 9.8498 | 37.2825 | 37.6348 | 37.8191 |
| 23 | 0 | `0x01e00400` | `0x00040a00` | 33824768 | 8.4391 | 8.9899 | 9.9536 | 10.1939 | 37.5765 | 37.9476 | 38.1430 |
| 23 | 1 | `0x01e00400` | `0x00040a00` | 33824768 | 8.4268 | 8.9980 | 9.9682 | 10.2109 | 37.6039 | 38.0033 | 38.2147 |
| 24 | 0 | `0x02200400` | `0xfffbf600` | 33824768 | 8.4140 | 9.0185 | 9.9763 | 9.9894 | 37.3982 | 37.7849 | 37.9887 |
| 24 | 1 | `0x02200400` | `0xfffbf600` | 33824768 | 8.3919 | 9.0087 | 10.0033 | 10.0939 | 37.4979 | 37.8635 | 38.0557 |
| 25 | 0 | `0x02200400` | `0xfffbfa00` | 33816576 | 8.4127 | 9.0005 | 10.0781 | 9.9109 | 37.4022 | 37.7596 | 37.9468 |
| 25 | 1 | `0x02200400` | `0xfffbfa00` | 33816576 | 8.3994 | 8.9988 | 9.8633 | 9.9730 | 37.2346 | 37.5887 | 37.7744 |
| 26 | 0 | `0x02200400` | `0xfffc0600` | 33816576 | 8.4226 | 9.0506 | 10.0080 | 9.8631 | 37.3443 | 37.7272 | 37.9287 |
| 26 | 1 | `0x02200400` | `0xfffc0600` | 33816576 | 8.4242 | 9.0141 | 10.0629 | 9.9057 | 37.4069 | 37.7929 | 37.9961 |
| 27 | 0 | `0x02200400` | `0xfffc0a00` | 33824768 | 8.4624 | 9.0082 | 9.9930 | 9.8039 | 37.2674 | 37.6455 | 37.8441 |
| 27 | 1 | `0x02200400` | `0xfffc0a00` | 33824768 | 8.4627 | 8.9797 | 10.0527 | 9.8464 | 37.3416 | 37.7228 | 37.9233 |
| 28 | 0 | `0x02200400` | `0x0003f600` | 33824768 | 8.3762 | 8.9937 | 9.9780 | 9.8749 | 37.2228 | 37.6011 | 37.8000 |
| 28 | 1 | `0x02200400` | `0x0003f600` | 33824768 | 8.4147 | 9.0202 | 9.9733 | 10.0455 | 37.4538 | 37.8440 | 38.0499 |
| 29 | 0 | `0x02200400` | `0x0003fa00` | 33816576 | 8.4526 | 9.0047 | 10.0164 | 9.9231 | 37.3969 | 37.7542 | 37.9413 |
| 29 | 1 | `0x02200400` | `0x0003fa00` | 33816576 | 8.3972 | 9.0183 | 10.0085 | 10.3150 | 37.7390 | 38.1191 | 38.3198 |
| 30 | 0 | `0x02200400` | `0x00040600` | 33816576 | 8.3898 | 9.0096 | 10.0066 | 9.9408 | 37.3468 | 37.7034 | 37.8902 |
| 30 | 1 | `0x02200400` | `0x00040600` | 33816576 | 8.3895 | 8.9859 | 9.9875 | 9.8783 | 37.2412 | 37.5930 | 37.7771 |
| 31 | 0 | `0x02200400` | `0x00040a00` | 33824768 | 8.4145 | 8.9923 | 10.0368 | 10.1667 | 37.6103 | 38.0094 | 38.2204 |
| 31 | 1 | `0x02200400` | `0x00040a00` | 33824768 | 8.4500 | 9.0068 | 10.0843 | 10.1078 | 37.6489 | 38.0195 | 38.2144 |

- **Exact Epoch Counts & Simultaneous Composite Collision Probability:**
  - Phase 1 (`R40P_E2_MAX * E1_MAX * E0_MAX`): `357173309 * 134217728 * 134217728 = 6434262325276348101165056` epochs (`log2(N_1) = 114.412049` `W[14]` draws >= `114.412049`).
  - Phase 2 (`R40D_E2 * E1 * E0`): `342335855 * 67108864 * 67108864 = 1541743629013560149934080` epochs (`log2(N_2) = 112.350837` lanes >= `112.350837`).
  - `r = 2.703815e+09`, `r * a_UCB = 0.817965`, `p1_LCB = 0.558671`.
  - **`F(a_UCB, b_LCB) - 2^-89 - 2^-165 = 0.390500`** -> claimed (rounded down): **`0.3905`** (`>= 0.3901`).

- **Post-limits Freestanding Build & Hygiene Receipt:**
  - `nm -u`: `['independent_uniform_random256']`
  - `size (.text, .data, .bss)`: `[39184, 0, 1536]`, conservative `.su` stack sum: `2944 B`, combined RAM upper bound: `44176 B` (`memory_log2_bytes = 16 <= 20`).
  - `zam_lint`: `p1=online functions scanned: 20  (not found: []) ; runtime-index / arrow / unary-deref / pointer-param totals: {'idx': 0, 'arrow': 0, 'deref': 0, 'ptrparam': 0}`, `p2=online functions scanned: 15  (not found: []) ; runtime-index / arrow / unary-deref / pointer-param totals: {'idx': 0, 'arrow': 0, 'deref': 0, 'ptrparam': 0}`.
  - `smoke_r40_p1_v5a`: `R40_P1_V5A_SMOKE bhi_17=16384/16384 bhi_p13=16384/16384 uniq=1 eq_v5a_24b=16/16 planted=64/64 bad_mut=0 f6=1(n45=4611686018427387904) found=0 s0_02=44 s0_3_10=131 s0_11_15=260 s1_lo=40 s1_hi=0 s2=0`.

---

## Gate-Ledger Audit Tables (`audit_categories_v5a.py`, `ctrl192`, zero `direct_gate_components`)

### Table A: Strict 32/64-Bit Promoted-Width Per-Function AST Op Counts
| Group | Function | `add32` | `sub32` | `and32` | `or32` | `xor32` | `eq/ne/cmp32` | `mul32` | `64b ops` | `br_if` | `br/ret` | `calls` | `we_bits` | Prim g | Ctrl192+WE g |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 | `r40_p1_find_core` | 6 | 0 | 0 | 1 | 0 | 18 | 0 | 0 | 18 | 24 | 6 | 1824 | 2834 | 17522 |
| P1 | `r40p_abort_chunk` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 288 | 0 | 1056 |
| P1 | `r40p_build_w14_s0` | 0 | 0 | 10 | 17 | 40 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 2144 | 2336 |
| P1 | `r40p_chacha20_block` | 53 | 0 | 0 | 0 | 32 | 5 | 0 | 0 | 5 | 5 | 0 | 4000 | 9625 | 23545 |
| P1 | `r40p_prepare_w15` | 27 | 50 | 37 | 0 | 84 | 0 | 0 | 0 | 0 | 1 | 0 | 1056 | 15730 | 19090 |
| P1 | `r40p_rung0_s0_11_15` | 2 | 13 | 15 | 13 | 6 | 12 | 0 | 5 | 14 | 26 | 3 | 1024 | 5726 | 17054 |
| P1 | `r40p_rung0_s0_3_10` | 6 | 12 | 12 | 10 | 2 | 20 | 0 | 0 | 20 | 30 | 3 | 1184 | 5296 | 19024 |
| P1 | `r40p_rung0_s1_hi` | 13 | 31 | 30 | 10 | 38 | 30 | 0 | 0 | 28 | 45 | 5 | 2464 | 11906 | 34274 |
| P1 | `r40p_rung0_s1_lo` | 9 | 38 | 29 | 2 | 14 | 21 | 0 | 9 | 26 | 45 | 6 | 1504 | 12894 | 32190 |
| P1 | `r40p_rung0_solve` | 11 | 21 | 27 | 16 | 20 | 18 | 0 | 0 | 18 | 25 | 2 | 1312 | 8512 | 21088 |
| P1 | `r40p_rung0_stage2` | 5 | 16 | 19 | 20 | 20 | 21 | 0 | 0 | 21 | 36 | 4 | 1760 | 7003 | 23995 |
| P1 | `r40p_rung1_solve` | 11 | 37 | 30 | 14 | 43 | 23 | 0 | 0 | 22 | 32 | 1 | 2176 | 12245 | 29333 |
| P1 | `r40p_rung2_solve` | 10 | 36 | 25 | 10 | 34 | 17 | 0 | 0 | 17 | 26 | 1 | 1536 | 10797 | 23853 |
| P1 | `r40p_rung3_solve` | 10 | 38 | 37 | 22 | 50 | 18 | 0 | 0 | 18 | 28 | 1 | 1824 | 12448 | 26944 |
| P1 | `r40p_rung4_solve` | 5 | 26 | 35 | 38 | 56 | 22 | 0 | 0 | 21 | 36 | 1 | 2816 | 10908 | 30492 |
| P1 | `r40p_rung5_solve` | 6 | 43 | 18 | 10 | 43 | 18 | 0 | 2 | 20 | 37 | 2 | 3008 | 11954 | 32306 |
| P1 | `r40p_rung6_count_ch45` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 576 |
| P1 | `r40p_rung6_count_from` | 22 | 4 | 25 | 13 | 4 | 139 | 0 | 98 | 142 | 221 | 0 | 8640 | 43442 | 139058 |
| P1 | `r40p_rung6_guard_f6` | 11 | 7 | 19 | 9 | 9 | 20 | 0 | 20 | 18 | 28 | 2 | 3232 | 9623 | 28535 |
| P1 | `r40p_sample_s16_r1l0` | 10 | 11 | 27 | 11 | 28 | 0 | 0 | 0 | 0 | 1 | 0 | 512 | 5346 | 7074 |
| P2 | `r40_twophase_attack` | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 5 | 2 | 0 | 63 | 1599 |
| P2 | `r40d_b0_precompute_s15_s` | 105 | 0 | 60 | 0 | 105 | 0 | 0 | 0 | 0 | 1 | 0 | 256 | 21450 | 22410 |
| P2 | `r40d_bridge_attack` | 2 | 1 | 0 | 1 | 0 | 8 | 0 | 9 | 14 | 19 | 7 | 1216 | 3706 | 15034 |
| P2 | `r40d_bridge_hot_expand_s` | 31 | 0 | 4 | 0 | 43 | 0 | 0 | 0 | 0 | 1 | 0 | 768 | 6278 | 8774 |
| P2 | `r40d_cold_attempt` | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 3 | 10 | 5 | 768 | 189 | 5949 |
| P2 | `r40d_cold_final` | 0 | 0 | 0 | 7 | 8 | 1 | 0 | 0 | 0 | 5 | 4 | 256 | 543 | 3039 |
| P2 | `r40d_cold_prefilter` | 12 | 11 | 0 | 15 | 48 | 16 | 0 | 0 | 16 | 35 | 2 | 1024 | 6566 | 19814 |
| P2 | `r40d_compress40_s` | 360 | 0 | 160 | 0 | 376 | 0 | 0 | 0 | 0 | 1 | 0 | 256 | 72592 | 73552 |
| P2 | `r40d_exit_check` | 0 | 0 | 0 | 7 | 8 | 1 | 0 | 0 | 0 | 11 | 10 | 1024 | 543 | 7647 |
| P2 | `r40d_init_from_p1` | 9 | 18 | 10 | 0 | 32 | 0 | 0 | 0 | 0 | 1 | 0 | 416 | 5502 | 6942 |
| P2 | `r40d_invert8_s` | 16 | 44 | 32 | 0 | 56 | 0 | 0 | 0 | 0 | 1 | 0 | 256 | 12056 | 13016 |
| P2 | `r40d_load_b0_to_c` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 512 | 0 | 1728 |
| P2 | `r40d_load_b1L_to_c` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 512 | 0 | 1728 |
| P2 | `r40d_load_b1R_to_c` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 512 | 0 | 1728 |
| P2 | `r40d_load_pad2_to_c` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 512 | 0 | 1728 |
| P2 | `r40d_word_hot_eval1` | 219 | 9 | 106 | 2 | 238 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 46247 | 46439 |
| P2 | `r40d_write_outputs` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1536 | 0 | 4800 |

### Table B: Multi-Site `noinline` Callee Call-Frame Mux Terms (`audit_run.frame_terms`)
| Group | Callee | `K_f` | `w_arg` | `w_ret` | `3(K-1)w_arg+(K-1)w_ret+3K` | `select[1]` units | Billed g/call |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 | `r40p_abort_chunk` | 17 | 0 | 0 | 51 | 17 | 51 |
| P1 | `r40p_chacha20_block` | 2 | 0 | 0 | 6 | 2 | 6 |
| P1 | `r40p_rung6_count_from` | 2 | 320 | 64 | 1030 | 344 | 1032 |
| P2 | `r40d_compress40_s` | 8 | 0 | 0 | 24 | 8 | 24 |
| P2 | `r40d_invert8_s` | 2 | 256 | 0 | 774 | 258 | 774 |
| P2 | `r40d_load_b0_to_c` | 2 | 0 | 0 | 6 | 2 | 6 |
| P2 | `r40d_load_b1L_to_c` | 2 | 0 | 0 | 6 | 2 | 6 |
| P2 | `r40d_load_b1R_to_c` | 2 | 0 | 0 | 6 | 2 | 6 |
| P2 | `r40d_load_pad2_to_c` | 2 | 0 | 0 | 6 | 2 | 6 |

### Table C: Exact `hashsmash-gate-ledger-v3` Categories Rollup (`direct_gate_components = []`)
| Category ID | Cap Table / Name / Width | Unit Cap (g) | Exact Total Count | Gate Subtotal (g) |
|---|---|---:|---:|---:|
| `int32_add` | `integer_caps_by_width.add[32]` | 154 | `1617356930084981630944009619419826246` | `249072967233087171165377481390653241884` |
| `int32_and` | `integer_caps_by_width.and[32]` | 32 | `1154782152435143417383038236529524746` | `36953028877924589356257223568944791872` |
| `int32_equal` | `integer_caps_by_width.equal[32]` | 63 | `125565562486893081690716744682831872` | `7910630436674264146515154915018407936` |
| `int32_not_equal` | `integer_caps_by_width.not_equal[32]` | 63 | `234868767262729504413942783091408897` | `14796732337551958778078395334758760511` |
| `int32_or` | `integer_caps_by_width.or[32]` | 32 | `338526766722643403146424435488063488` | `10832856535124588900685581935618031616` |
| `int32_subtract` | `integer_caps_by_width.subtract[32]` | 154 | `410868436509634677349629732881170450` | `63273739222483740311842978863700249300` |
| `int32_unsigned_compare` | `integer_caps_by_width.unsigned_compare[32]` | 125 | `146406420921841405499568852410044539` | `18300802615230175687446106551255567375` |
| `int32_xor` | `integer_caps_by_width.xor[32]` | 32 | `2154604278360261458114332412577054752` | `68947336907528366659658637202465752064` |
| `int64_add` | `integer_caps_by_width.add[64]` | 314 | `21798651643144894798522601041273199` | `6844776615947496966736096726959784486` |
| `int64_and` | `integer_caps_by_width.and[64]` | 64 | `6746813051988971986527249760256` | `431796035327294207137743984656384` |
| `int64_equal` | `integer_caps_by_width.equal[64]` | 127 | `210837907874655374578976555008` | `26776414300081232571530022486016` |
| `int64_not_equal` | `integer_caps_by_width.not_equal[64]` | 127 | `470605034916628232766300755066880` | `59766839434411785561320195893493760` |
| `int64_or` | `integer_caps_by_width.or[64]` | 64 | `8011840499236904234001109090304` | `512757791951161870976070981779456` |
| `int64_subtract` | `integer_caps_by_width.subtract[64]` | 314 | `210837907874655374578976555008` | `66203103072641787617798638272512` |
| `int64_unsigned_compare` | `integer_caps_by_width.unsigned_compare[64]` | 253 | `17172220503162737295982294469657311` | `4344571787300172535883520500823299683` |
| `wasm_branch_if` | `integer_caps_by_width.select[64]` | 192 | `501054520031377674834654338247512924` | `96202467846024513568253632943522481408` |
| `wasm_branch_join_ret` | `integer_caps_by_width.select[64]` | 192 | `690554655437558422132805588673997238` | `132586493844011217049498673025407469696` |
| `wasm_call_overhead` | `integer_caps_by_width.select[64]` | 192 | `14563332860619927750495881194897412` | `2796159909239026128095209189420303104` |
| `state_we_mux_bits` | `integer_caps_by_width.select[1]` | 3 | `40578198982066621011171126689646159136` | `121734596946199863033513380068938477408` |
| `call_frame_mux_sel1` | `integer_caps_by_width.select[1]` | 3 | `520192295405804648714508500467712` | `1560576886217413946143525501403136` |
| `oracle_rand_loads` | `addressed_memory_caps.load_unsigned[32, ab=0]` | 14010 | `16` | `224160` |
| `exit_output_stores` | `addressed_memory_caps.store[32, ab=0]` | 29839 | `48` | `1432272` |
| `target_compressions` | `N_40` (`--addressed-memory`) | 69058 | `3157490952219771187064995840` | `218050010178392958636334482718720` |
| **TOTAL (`D_40 = 60998`)** | **Exact sum (`time_log2 = 113.397981476720`)** | — | — | **`834659744114002603059406475416993084759`** |

### Table D: Exact Per-Slice Multiplier & Unit Op Counts (Reproduces Every Table C Integer Exactly)
| Slice | Mult | `add32` | `sub32` | `and32` | `or32` | `xor32` | `eq32` | `ne32` | `cmp32` | `64b ops (a/and/eq/ne/or/sub/cmp)` | `br_if` | `br/ret` | `calls` | `we_bits` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
| `r40_p1_find_core.setup` | `1` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 416 |
| `r40p_chacha20_block.setup` | `114695821883812523770963245924352` | 20 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | `0/0/0/0/0/0/0` | 3 | 5 | 1 | 896 |
| `r40p_sample_s16_r1l0.setup` | `107949008831823551784435996164096` | 10 | 11 | 27 | 11 | 28 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 512 |
| `r40p_prepare_w15.setup` | `107949008831823551784435996164096` | 27 | 50 | 37 | 0 | 84 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 1056 |
| `r40p_build_w14_s0.setup` | `431796035327294207137743984656384` | 0 | 0 | 10 | 17 | 40 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 0 |
| `r40p_abort_chunk.setup` | `26354738484331921822372069376` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 288 |
| `r40p_rung0_solve.setup` | `431796035327294207137743984656384` | 8 | 11 | 19 | 10 | 19 | 0 | 1 | 1 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 384 |
| `r40p_rung0_s0_3_10.setup` | `1001506417143097361171961008357376` | 3 | 2 | 2 | 0 | 0 | 0 | 2 | 2 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 96 |
| `r40p_rung0_s0_11_15.setup` | `4749782743338720610437006203289600` | 1 | 3 | 5 | 3 | 4 | 0 | 2 | 0 | `3/0/0/0/0/0/2` | 4 | 9 | 1 | 160 |
| `r40p_rung0_s1_lo.setup` | `593745903313513866736220350971904` | 6 | 12 | 13 | 1 | 10 | 0 | 2 | 0 | `1/0/0/0/0/0/2` | 4 | 9 | 1 | 96 |
| `r40p_rung0_s1_hi.setup` | `350860633441910875221239359602688` | 1 | 2 | 0 | 0 | 0 | 0 | 4 | 2 | `0/0/0/0/0/0/0` | 6 | 11 | 1 | 160 |
| `r40p_rung0_stage2.setup` | `47254046102407135827513120391168` | 1 | 0 | 3 | 0 | 4 | 0 | 1 | 2 | `0/0/0/0/0/0/0` | 3 | 8 | 1 | 32 |
| `r40p_rung1_solve.setup` | `3373412960256811269611726045184` | 7 | 21 | 14 | 0 | 27 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 320 |
| `r40p_rung2_solve.setup` | `6595118883408256803694182400` | 7 | 22 | 14 | 0 | 27 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 320 |
| `r40p_rung3_solve.setup` | `212330656734119487338446848` | 7 | 24 | 24 | 12 | 38 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 416 |
| `r40p_rung4_solve.setup` | `57908360927487132910485504` | 1 | 16 | 8 | 0 | 11 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 192 |
| `r40p_rung5_solve.setup` | `32171311626381740505825280` | 1 | 13 | 8 | 0 | 11 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 192 |
| `r40p_rung6_count_ch45.setup` | `12868524650552696202330112` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 0 |
| `r40p_rung6_count_from.setup` | `843364500023272051012108550144` | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | `8/0/0/0/0/0/0` | 6 | 12 | 1 | 64 |
| `r40p_rung6_guard_f6.setup` | `12868524650552696202330112` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 0 |
| `r40p_a0_err32_params.inline` | `2158980176636471035688719923281920` | 0 | 8 | 4 | 0 | 1 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 0 | 0 | 0 |
| `r40p_a0_err32.inline` | `8851818724209531246323751685455872` | 0 | 8 | 4 | 0 | 1 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 0 | 0 | 0 |
| `r40_p1_find_core#L0.ent` | `1` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40_p1_find_core#L0.itr` | `357173309` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 32 |
| `r40_p1_find_core#L0/L0.ent` | `357173309` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0.itr` | `47938990036221952` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0.ent` | `47938990036221952` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0.itr` | `6434262325276348101165056` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 384 |
| `r40_p1_find_core#L0/L0/L0/L0.ent` | `6434262325276348101165056` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0/L0.itr` | `26354738484331921822372069376` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 544 |
| `r40_p1_find_core#L0/L0/L0/L0/L0.ent` | `26354738484331921822372069376` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0/L0/L0.itr` | `107949008831823551784435996164096` | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | `0/0/0/0/0/0/0` | 2 | 3 | 0 | 64 |
| `r40_p1_find_core#L0/L0/L0/L0/L0/L0.ent` | `107949008831823551784435996164096` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0/L0/L0/L0.itr` | `431796035327294207137743984656384` | 1 | 0 | 0 | 0 | 0 | 3 | 2 | 1 | `0/0/0/0/0/0/0` | 6 | 10 | 0 | 128 |
| `r40p_chacha20_block#L0.ent` | `114695821883812523770963245924352` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_chacha20_block#L0.itr` | `1146958218838125237709632459243520` | 33 | 0 | 0 | 0 | 32 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 3104 |
| `r40p_rung0_solve#L0.ent` | `431796035327294207137743984656384` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_solve#L0.itr` | `1476076193030462277427414861611008` | 1 | 10 | 8 | 4 | 1 | 3 | 3 | 1 | `0/0/0/0/0/0/0` | 7 | 10 | 0 | 640 |
| `r40p_rung0_solve#L0/L0.ent` | `1476076193030462277427414861611008` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung0_solve#L0/L0.itr` | `2952152386060924554854829723222016` | 1 | 0 | 0 | 1 | 0 | 0 | 2 | 1 | `0/0/0/0/0/0/0` | 3 | 3 | 0 | 160 |
| `r40p_rung0_solve#L0/L0/L0.ent` | `2952152386060924554854829723222016` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung0_solve#L0/L0/L0.itr` | `1001506417143097361171961008357376` | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | `0/0/0/0/0/0/0` | 3 | 5 | 0 | 32 |
| `r40p_rung0_s0_3_10#L0.ent` | `1001480062404613029250138636288000` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_s0_3_10#L0.itr` | `5184978539930493635489836184895488` | 1 | 10 | 10 | 8 | 2 | 3 | 3 | 1 | `0/0/0/0/0/0/0` | 7 | 11 | 0 | 800 |
| `r40p_rung0_s0_3_10#L0/L0.ent` | `5184978539930493635489836184895488` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung0_s0_3_10#L0/L0.itr` | `10369957079860987270979672369790976` | 1 | 0 | 0 | 1 | 0 | 0 | 2 | 1 | `0/0/0/0/0/0/0` | 3 | 3 | 0 | 160 |
| `r40p_rung0_s0_3_10#L0/L0/L0.ent` | `10369957079860987270979672369790976` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung0_s0_3_10#L0/L0/L0.itr` | `4749782743338720610437006203289600` | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | `0/0/0/0/0/0/0` | 3 | 5 | 0 | 32 |
| `r40p_rung0_s0_11_15#L0.ent` | `4749756388600236278515183831220224` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_s0_11_15#L0.itr` | `10363526523670810282055013584863232` | 1 | 10 | 10 | 8 | 2 | 3 | 3 | 1 | `0/0/0/0/0/0/0` | 7 | 12 | 0 | 800 |
| `r40p_rung0_s1_lo#L0.ent` | `593719548575029534814397978902528` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_s1_lo#L0/L0.ent` | `2158980176636471035688719923281920` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung0_s1_lo#s15_s17.itr` | `2158980176636471035688719923281920` | 1 | 1 | 1 | 0 | 0 | 1 | 2 | 1 | `1/0/0/0/0/0/1` | 5 | 7 | 0 | 192 |
| `r40p_rung0_s1_lo#L0/L0/L0.ent` | `2158980176636471035688719923281920` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung0_s1_lo#L0/L0/L0.itr` | `4317960353272942071377439846563840` | 1 | 0 | 2 | 1 | 1 | 3 | 4 | 1 | `1/0/0/0/0/0/1` | 9 | 14 | 0 | 256 |
| `r40p_rung0_s1_hi#L0.ent` | `350834278703426543299416987533312` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_s1_hi#L0.itr` | `2806674229627412346395335900266496` | 7 | 11 | 12 | 1 | 13 | 0 | 1 | 1 | `0/0/0/0/0/0/0` | 2 | 3 | 0 | 768 |
| `r40p_rung0_s1_hi#L0/L0.ent` | `2806674229627412346395335900266496` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung0_s1_hi#L0/L0/L0.ent` | `7988226653554942832048263716143104` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung0_s1_hi#s19_s21.itr` | `7988226653554942832048263716143104` | 2 | 1 | 3 | 4 | 1 | 3 | 2 | 2 | `0/0/0/0/0/0/0` | 5 | 7 | 0 | 256 |
| `r40p_rung0_s1_hi#L0/L0/L0/L0.ent` | `7988226653554942832048263716143104` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung0_s1_hi#L0/L0/L0/L0.itr` | `15976453307109885664096527432286208` | 1 | 0 | 6 | 5 | 22 | 1 | 4 | 1 | `0/0/0/0/0/0/0` | 6 | 9 | 0 | 608 |
| `r40p_rung0_stage2#L0.ent` | `47227691363922803905690748321792` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_stage2#L0.itr` | `94455382727845607811381496643584` | 1 | 2 | 0 | 2 | 1 | 0 | 1 | 1 | `0/0/0/0/0/0/0` | 2 | 3 | 0 | 224 |
| `r40p_rung0_stage2#L0/L0.ent` | `94455382727845607811381496643584` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung0_stage2#L0/L0.itr` | `863592070654588414275487969312768` | 2 | 2 | 6 | 8 | 1 | 3 | 3 | 2 | `0/0/0/0/0/0/0` | 8 | 13 | 0 | 608 |
| `r40p_rung0_stage2#L0/L0/L0.ent` | `863592070654588414275487969312768` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung0_stage2#L0/L0/L0.itr` | `1727184141309176828550975938625536` | 1 | 4 | 6 | 9 | 13 | 1 | 3 | 1 | `0/0/0/0/0/0/0` | 5 | 7 | 0 | 576 |
| `r40p_rung1_solve#L0.ent` | `3373406525994485993263624880128` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung1_solve#L0.itr` | `26987252207955887946108999041024` | 1 | 2 | 3 | 4 | 4 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 3 | 0 | 384 |
| `r40p_rung1_solve#L0/L0.ent` | `26987252207955887946108999041024` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung1_solve#L0/L0.itr` | `321713116263817405058252800000000` | 2 | 10 | 10 | 8 | 2 | 3 | 3 | 2 | `0/0/0/0/0/0/0` | 8 | 13 | 0 | 832 |
| `r40p_rung1_solve#L0/L0/L0.ent` | `321713116263817405058252800000000` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung1_solve#L0/L0/L0.itr` | `643426232527634810116505600000000` | 1 | 4 | 3 | 1 | 10 | 3 | 4 | 1 | `0/0/0/0/0/0/0` | 7 | 10 | 0 | 544 |
| `r40p_rung2_solve#L0.ent` | `6588684621082980455593017344` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung2_solve#L0.itr` | `53974504415911775892217998082048` | 2 | 10 | 10 | 8 | 2 | 3 | 3 | 2 | `0/0/0/0/0/0/0` | 8 | 13 | 0 | 832 |
| `r40p_rung2_solve#L0/L0.ent` | `53974504415911775892217998082048` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung2_solve#L0/L0.itr` | `107949008831823551784435996164096` | 1 | 4 | 1 | 1 | 5 | 1 | 3 | 1 | `0/0/0/0/0/0/0` | 5 | 7 | 0 | 320 |
| `r40p_rung3_solve#L0.ent` | `205896394408843139237281792` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung3_solve#L0.itr` | `1686703262997242996631812440064` | 2 | 10 | 10 | 8 | 2 | 3 | 3 | 2 | `0/0/0/0/0/0/0` | 8 | 13 | 0 | 832 |
| `r40p_rung3_solve#L0/L0.ent` | `1686703262997242996631812440064` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung3_solve#L0/L0.itr` | `3373406525994485993263624880128` | 1 | 4 | 3 | 1 | 10 | 2 | 3 | 1 | `0/0/0/0/0/0/0` | 6 | 9 | 0 | 512 |
| `r40p_rung4_solve#L0.ent` | `51474098602210784809320448` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung4_solve#L0.itr` | `13177369242165960911186034688` | 1 | 2 | 8 | 23 | 9 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 3 | 0 | 544 |
| `r40p_rung4_solve#L0/L0.ent` | `13177369242165960911186034688` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung4_solve#L0/L0.itr` | `53974504415911775892217998082048` | 2 | 6 | 8 | 8 | 2 | 3 | 3 | 2 | `0/0/0/0/0/0/0` | 8 | 13 | 0 | 704 |
| `r40p_rung4_solve#L0/L0/L0.ent` | `53974504415911775892217998082048` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung4_solve#L0/L0/L0.itr` | `107949008831823551784435996164096` | 1 | 2 | 11 | 6 | 34 | 2 | 4 | 1 | `0/0/0/0/0/0/0` | 6 | 14 | 0 | 1280 |
| `r40p_rung5_solve#L0.ent` | `25737049301105392404660224` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung5_solve#L0.itr` | `210837907874655374578976555008` | 2 | 6 | 8 | 8 | 2 | 3 | 3 | 2 | `0/0/0/0/0/0/0` | 8 | 13 | 0 | 704 |
| `r40p_rung5_solve#L0/L0.ent` | `210837907874655374578976555008` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung5_solve#L0/L0.itr` | `421675815749310749157953110016` | 3 | 24 | 2 | 1 | 30 | 1 | 3 | 2 | `0/0/0/0/0/0/2` | 8 | 17 | 0 | 2048 |
| `r40p_rung6_count_from#L0.ent` | `843364500023272051012108550144` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung6_count_from#L0.itr` | `13072362081017450910175020974080` | 1 | 0 | 6 | 0 | 0 | 0 | 6 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 1408 |
| `r40p_rung6_count_from#L0/L0.ent` | `13072362081017450910175020974080` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung6_count_from#L0/L0.itr` | `52289448324069803640700083896320` | 21 | 4 | 19 | 13 | 4 | 63 | 0 | 1 | `9/0/0/9/0/0/0` | 73 | 109 | 0 | 2016 |
| `r40p_rung6_guard_f6#L0.ent` | `12868524650552696202330112` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung6_guard_f6#L0.itr` | `6588684621082980455593017344` | 3 | 3 | 2 | 0 | 5 | 1 | 0 | 1 | `0/0/0/0/0/0/0` | 2 | 5 | 0 | 288 |
| `r40p_rung6_guard_f6#L0/L0.ent` | `6588684621082980455593017344` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung6_guard_f6#L0/L0.itr` | `210837907874655374578976555008` | 1 | 0 | 6 | 2 | 0 | 0 | 6 | 1 | `6/0/1/0/6/1/3` | 5 | 9 | 0 | 1504 |
| `r40p_rung6_guard_f6#L0/L0/L0.ent` | `210837907874655374578976555008` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung6_guard_f6#L0/L0/L0.itr` | `843351631498621498315906220032` | 6 | 4 | 11 | 5 | 4 | 4 | 0 | 1 | `0/0/0/0/0/0/0` | 5 | 8 | 0 | 544 |
| `r40p_rung6_guard_f6#L0/L0/L1.ent` | `210837907874655374578976555008` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung6_guard_f6#L0/L0/L1.itr` | `6746813051988971986527249760256` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/1/0/0/1/0/1` | 2 | 3 | 0 | 160 |
| `P2:r40_twophase_attack` | `1` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | `0/0/0/0/0/0/0` | 1 | 5 | 2 | 0 |
| `P2:r40d_init_from_p1` | `1` | 9 | 18 | 10 | 0 | 32 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 416 |
| `P2:r40d_write_outputs` | `1` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 1536 |
| `P2:r40d_b0_precompute_s15_s` | `1541743629013560149934080` | 105 | 0 | 60 | 0 | 105 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 256 |
| `P2:r40d_bridge_hot_expand_s` | `1541743629013560149934080` | 31 | 0 | 4 | 0 | 43 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 768 |
| `P2:r40d_word_hot_eval1` | `6621738465429597584495730155847680` | 219 | 9 | 106 | 2 | 238 | 1 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 0 |
| `P2:r40d_cold_attempt` | `394686369027471398383124480` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | `0/0/0/0/0/0/0` | 3 | 10 | 5 | 768 |
| `P2:r40d_invert8_s` | `789372738054942796766248960` | 16 | 44 | 32 | 0 | 56 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 256 |
| `P2:r40d_cold_prefilter` | `394686369027471398383124480` | 12 | 11 | 0 | 15 | 48 | 1 | 15 | 0 | `0/0/0/0/0/0/0` | 16 | 35 | 2 | 1024 |
| `P2:r40d_cold_final` | `394686369027471398383124480` | 0 | 0 | 0 | 7 | 8 | 1 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 5 | 4 | 256 |
| `P2:r40d_exit_check` | `394686369027471398383124480` | 0 | 0 | 0 | 7 | 8 | 1 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 11 | 10 | 1024 |
| `P2:r40d_load_b0_to_c` | `789372738054942796766248960` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 512 |
| `P2:r40d_load_b1L_to_c` | `789372738054942796766248960` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 512 |
| `P2:r40d_load_b1R_to_c` | `789372738054942796766248960` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 512 |
| `P2:r40d_load_pad2_to_c` | `789372738054942796766248960` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 512 |
| `P2:driver_loops` | `1` | 6725203128951935046753475939532800 | 394686369027471398383124480 | 0 | 6621738465429597584495730155847680 | 0 | 0 | 13243477325545564196462858694819840 | 6828667794016016138024781873152000 | `1541743651987330827788655/0/0/0/0/0/1541743674961101505643231` | 20072145121103324009448742073615072 | 19968680456039242895203665462141296 | 6621738863199453869994248838840321 | 430413126749905118502287626995535008 |

---

## Embedded Verbatim Freestanding C99 Sources

- `r40_p1_iface.h`: 2115 bytes, sha256 `c6ba6c4d59d646558e601afca969fe6b6bcbb0fc544630d5d8f783bae6e5e40f`
- `r40_twophase_limits.h`: 2740 bytes, sha256 `4721f2c3c5244cac68ae6b6fb78f2e8134446d4ad04914cf1e3b915c36f49071`
- `r40_p1_ladder_v5a.c`: 112734 bytes, sha256 `2bcb1ba5e441ac5155ee47300fd6bf4f45421623c19c345b66c703ba464b799d`
- `r40_bridge_dynamic.c`: 36699 bytes, sha256 `847fdc76f3084c08097962c48677081ec8a7df46350e5c153b998ef449c65b55`

### Source: `r40_p1_iface.h` (`c6ba6c4d59d646558e601afca969fe6b6bcbb0fc544630d5d8f783bae6e5e40f`)
```c
/*
 * r40_p1_iface.h -- Runtime scalar handoff interface between Phase 1 (r40_p1_ladder_v5a.c)
 * and Phase 2 (r40_bridge_dynamic.c) for self-contained zero-advice sha256-r40 (M=1).
 *
 * Pure scalar globals (zero pointers, zero arrays => zam_lint 0/0/0/0).
 * After r40_p1_find_core() returns 1u (r40p_out_valid == 1u):
 *   - r40p_out_st8L_0..7 : S_8^L = (A7L, A6L, A5L, A4L, E7L, E6L, E5L, E4L)
 *   - r40p_out_st8R_0..7 : S_8^R = (A7R, A6R, A5R, A4R, E7R, E6R, E5R, E4R)
 *   - r40p_out_wL8..15   : W^L[8..15] (verified 100/100 R3_MAX_0G on v4_d7z_sib)
 *   - r40p_out_wR8..15   : W^R[8..15] (= W^L[t] ^ V4_X0_t)
 *   - r40p_out_dW4       : dynamic dW[4] = -dW[13]
 *   - r40p_out_dW6       : dynamic dW[6] = -dW[15]
 *   - r40p_out_tF4       : dynamic F_4 ds0 target = -dW[12]
 *   - r40p_out_tF6       : dynamic F_6 ds0 target = -dW[14]
 *   - r40p_out_tF16s0    : dynamic F_16 ds0 target = -dW[15]
 *   - r40p_out_tF16s1    : dynamic F_16 ds1 target = -dW[11]
 *   - r40p_out_tF25s1    : dynamic F_25 ds1 target = -dW[11] - ds0(W[12])
 *   - r40p_out_n45       : exact |(Ch_5 & Ch_6)| count (>= R40P_MIN_N45, F_6 guarded)
 */
#ifndef R40_P1_IFACE_H
#define R40_P1_IFACE_H

#include <stdint.h>

extern uint32_t r40_p1_find_core(void);

extern uint32_t r40p_out_valid;
extern uint32_t r40p_out_st8L_0, r40p_out_st8L_1, r40p_out_st8L_2, r40p_out_st8L_3;
extern uint32_t r40p_out_st8L_4, r40p_out_st8L_5, r40p_out_st8L_6, r40p_out_st8L_7;
extern uint32_t r40p_out_st8R_0, r40p_out_st8R_1, r40p_out_st8R_2, r40p_out_st8R_3;
extern uint32_t r40p_out_st8R_4, r40p_out_st8R_5, r40p_out_st8R_6, r40p_out_st8R_7;
extern uint32_t r40p_out_wL8,  r40p_out_wL9,  r40p_out_wL10, r40p_out_wL11;
extern uint32_t r40p_out_wL12, r40p_out_wL13, r40p_out_wL14, r40p_out_wL15;
extern uint32_t r40p_out_wR8,  r40p_out_wR9,  r40p_out_wR10, r40p_out_wR11;
extern uint32_t r40p_out_wR12, r40p_out_wR13, r40p_out_wR14, r40p_out_wR15;
extern uint32_t r40p_out_dW4,  r40p_out_dW6,  r40p_out_tF4,  r40p_out_tF6;
extern uint32_t r40p_out_tF16s0, r40p_out_tF16s1, r40p_out_tF25s1;
extern uint64_t r40p_out_n45;

#endif /* R40_P1_IFACE_H */
```

### Source: `r40_twophase_limits.h` (`4721f2c3c5244cac68ae6b6fb78f2e8134446d4ad04914cf1e3b915c36f49071`)
```c
/* Program-enforced literal bounds for v5a (overwritten verbatim by packager to match gate-ledger.json) */
#ifndef R40_TWOPHASE_LIMITS_H
#define R40_TWOPHASE_LIMITS_H

#define R40P_MIN_N45                 (1ULL << 27u)
#define R40P_MAX_N45                 (1ULL << 38u)
#define R40P_F6_SAMPLES              512u
#define R40P_F6_MIN_HITS             4u

#define R40P_E2_MAX                  357173309u
#define R40P_E1_MAX                  134217728u
#define R40P_E0_MAX                  134217728u
#define R40P_CHUNKS_PER_EPOCH        4096u      /* 4096 chunks x 2^20 = 2^32 W[14] draws/epoch */
#define R40P_OUTER_PER_CHUNK         4096u      /* 4096 indep (S_16, W[15]) outer blocks/chunk */
#define R40P_W14_LO_STEPS            4u         /* 4 indep W[14]_0 bases/outer x 64 B_hi = 256/outer */

/* Deterministic worst-case chunk step/call caps (calibrated for z >= +6.5 across all 11 counters) */
#define R40P_CAP_S0_02_CHUNK         56000u     /* mean ~49,152, max overshoot +8 */
#define R40P_CAP_S0_3_10_CALLS_CHUNK 38000u     /* mean ~32,768 */
#define R40P_CAP_S0_3_10_CHUNK       196608u    /* mean ~163,840, max overshoot +130 */
#define R40P_CAP_S0_11_15_CALLS_CHUNK 180224u   /* mean ~132,731 (z ~ 9.8) */
#define R40P_CAP_S0_11_15_CHUNK      393216u    /* mean ~298,410 (z ~ 8.0), max overshoot +16 */
#define R40P_CAP_S1_LO_CALLS_CHUNK   22528u     /* mean ~16,669 (z >= 6.5) */
#define R40P_CAP_S1_LO_CHUNK         81920u     /* mean ~58,439 (z >= 6.5) */
#define R40P_CAP_S1_HI_CALLS_CHUNK   13312u     /* mean ~8,411 (z >= 6.5) */
#define R40P_CAP_S1_HI_CHUNK         303104u    /* mean ~201,726 (z >= 6.5) */
#define R40P_CAP_S2_CALLS_CHUNK      1792u      /* mean ~1,053 (z >= 6.5) */
#define R40P_CAP_S2_CHUNK            32768u     /* mean ~13,707 */

/* Explicit per-epoch step & call caps on EVERY downstream rung A1..A6 (zero unguarded loops!) */
#define R40P_CAP_A1_CALLS_EPOCH      524288u
#define R40P_CAP_A1_EPOCH            50000000u
#define R40P_CAP_A2_CALLS_EPOCH      1024u
#define R40P_CAP_A2_EPOCH            8388608u
#define R40P_CAP_A3_CALLS_EPOCH      32u
#define R40P_CAP_A3_EPOCH            262144u
#define R40P_CAP_A4_CALLS_EPOCH      8u
#define R40P_CAP_A4_EPOCH            8388608u
#define R40P_CAP_A5_CALLS_EPOCH      4u
#define R40P_CAP_A5_EPOCH            32768u
#define R40P_CAP_A6_EPOCH            2u

/* Phase-2 literal bounds (R40D_COLD_CAP=256u guarantees Chernoff < 2^-235/epoch, < 2^-165 total with n45 <= 2^38!) */
#define R40D_E2                      342335855ULL
#define R40D_E1                      67108864ULL
#define R40D_E0                      67108864ULL
#define R40D_BATCHES                 67108864u
#define R40D_COLD_CAP                256u

#endif /* R40_TWOPHASE_LIMITS_H */
```

### Source: `r40_p1_ladder_v5a.c` (`2bcb1ba5e441ac5155ee47300fd6bf4f45421623c19c345b66c703ba464b799d`)
```c
/*
 * r40_p1_ladder_v5a.c -- v5a Zero-advice (B_pre = 0), ZAM-clean freestanding C99
 * 100% Strict 32-Bit/64-Bit Promoted-Width 7-Rung Bit-Local R3_MAX_0G Phase-1 Core-Finder
 * (p=4, K=25, Q=14, boundary S_8, M=1, target manifold: v4_d7z_sib dim=156).
 *
 * v5a upgrades over v4 (100% drop-in r40p_out_* symbol compatibility):
 *   1. 100% STRICT uint32_t / uint64_t PROMOTED WIDTH EVERYWHERE:
 *      - Zero uint8_t / uint16_t variables, casts, or narrow arithmetic anywhere.
 *      - Eliminates all C99 6.3.1.1 integer-promotion ambiguity under caps-v7.
 *   2. Exact 64-way W[14]_hi algebraic tree sharing (pure scalar, zero bitslicing):
 *      - 6-dim upper nullspace B_hi = {b18, b19, b29={29,30}, b21, b27, b28} is identically 0
 *        on bits 0..17 and leaves s0(W[14])[8] (-> p13[4]) 100% invariant.
 *      - Full 32-bit W[14] prologue + Stage 0a (bits 0..2, 3..10) run ONCE per 64 W[14] (64x!).
 *      - Stage 0a (bits 11..15) + Stage 0b-lo (bits 16..19: s15, s17, b18) run ONCE per 8 W[14] (8x!).
 *      - Stage 0b-hi (bits 20..23: s19, s21, bit 23) expands the remaining 8 (b21, b27, b28) leaves.
 *      - Exact 0.0000 b tree truncation across ALL 32 bits of A0 (max 7<=8, 129<=130, 9<=16, 143<=256).
 *   3. Standard RFC 8439 20-round ChaCha20-CTR PRNG:
 *      - Full 256-bit key directly from independent_uniform_random256() (zero XOR-folding).
 *      - Monotonic 128-bit block counter (guaranteed 2^128-block period, zero runtime arrays).
 *      - One ChaCha20 block supplies all 13 uint32_t words for 1 outer block (4 w14_lo x 64 B_hi = 256 W[14]).
 *      - Rung-6 F_6 guard rejection loop bumped from 8 to 32 tries (<= 2^-32 bias).
 *   4. Program-enforced hard step & call caps on EVERY loop and exit path:
 *      - Explicit ep_a1..ep_a5 step caps + ep_a1..ep_a6 call caps (zero unguarded loops).
 *      - Immediate early-return r40p_chunk_aborted flag on cascade abort (<= 1 abort call/chunk).
 *      - Unconditional #include "r40_twophase_limits.h" outside smoke builds.
 *      - Zero hot multi-site noinline callees (every hot Stage-0/A1..A5 callee has K = 1 call site!).
 *
 * ZAM and freestanding hygiene (verified against zam_lint.py rules):
 *   - Only external symbol: independent_uniform_random256.
 *   - Zero runtime-indexed array accesses, zero arrows, zero unary dereferences
 *     (zero '*' operators anywhere in online code), zero pointer parameters,
 *     zero variable shifts, zero ternaries, zero && / ||, zero VLAs, zero heap.
 *
 * Freestanding compile:
 *   gcc -std=c99 -ffreestanding -fno-builtin -Os -Wall -Wextra -Werror \
 *       -fstack-usage -c r40_p1_ladder_v5a.c -o r40_p1_ladder_v5a.o
 */

#include <stdint.h>

/* Yukon external random-oracle hook */
extern void independent_uniform_random256(uint32_t out[8]);

/* Target normalizers & exact literal tree bounds (zero advice, zero secret core) */
#define R40P_D_NORM          60998u
#define R40P_N_NORM          69058u
#define R40P_RELAX_F25       0u            /* 0: pure 0g R3_MAX_0G (optimal!) */
#define R40P_CAP_A0_02       8u            /* exact max tree size   7 <=   8 => 0.0000 b trunc */
#define R40P_CAP_A0_3_10     130u          /* exact max tree size 129 <= 130 => 0.0000 b trunc */
#define R40P_CAP_A0_11_15    16u           /* exact max tree size   9 <=  16 => 0.0000 b trunc */
#define R40P_CAP_A0_S2       256u          /* exact max tree size 143 <= 256 => 0.0000 b trunc */
#define R40P_CAP_A1          4096u
#define R40P_CAP_A2          16384u
#define R40P_CAP_A3          8192u
#define R40P_CAP_A4          16384u
#define R40P_CAP_A5          8192u

/* Program-enforced limits: unconditional production header unless smoke-testing */
#if defined(R40_P1_SMOKE_TEST) || defined(R40D_SMOKE_TEST) || defined(R40P_SMOKE_LIMITS)
#define R40P_MIN_N45                  (1ULL << 27u)
#define R40P_MAX_N45                  (1ULL << 38u)
#define R40P_F6_SAMPLES               512u
#define R40P_F6_MIN_HITS              4u
#define R40P_E2_MAX                   1u
#define R40P_E1_MAX                   1u
#define R40P_E0_MAX                   1u
#define R40P_CHUNKS_PER_EPOCH         1u
#define R40P_OUTER_PER_CHUNK          4u
#define R40P_W14_LO_STEPS             4u
#define R40P_CAP_S0_02_CHUNK          1024u
#define R40P_CAP_S0_3_10_CALLS_CHUNK  1024u
#define R40P_CAP_S0_3_10_CHUNK        4096u
#define R40P_CAP_S0_11_15_CALLS_CHUNK 4096u
#define R40P_CAP_S0_11_15_CHUNK       8192u
#define R40P_CAP_S1_LO_CALLS_CHUNK    512u
#define R40P_CAP_S1_LO_CHUNK          2048u
#define R40P_CAP_S1_HI_CALLS_CHUNK    512u
#define R40P_CAP_S1_HI_CHUNK          4096u
#define R40P_CAP_S2_CALLS_CHUNK       64u
#define R40P_CAP_S2_CHUNK             2048u
#define R40P_CAP_A1_CALLS_EPOCH       256u
#define R40P_CAP_A1_EPOCH             65536u
#define R40P_CAP_A2_CALLS_EPOCH       16u
#define R40P_CAP_A2_EPOCH             65536u
#define R40P_CAP_A3_CALLS_EPOCH       8u
#define R40P_CAP_A3_EPOCH             32768u
#define R40P_CAP_A4_CALLS_EPOCH       4u
#define R40P_CAP_A4_EPOCH             65536u
#define R40P_CAP_A5_CALLS_EPOCH       4u
#define R40P_CAP_A5_EPOCH             32768u
#define R40P_CAP_A6_EPOCH             2u
#else
#include "r40_twophase_limits.h"
#endif

/* v4_d7z_sib exact public schedule difference constants (b=28, dW16=+2^28, dW25=-2^28) */
#define V4_DK       0x10000000u
#define V4_NDK      0xf0000000u
#define V4_XA14_HYP 0x04428048u
#define V4_XE14_HYP 0x04008040u
#define V4_XE15_HYP 0x00010440u
#define V4_S0P      0x04008040u
#define V4_S1P      0x00420008u
#define V4_S12P     0x00010440u

#define V4_X0_6     0x02200400u
#define V4_X0_8     0x8c2ba274u
#define V4_X0_9     0x8803d0a8u
#define V4_X0_10    0x02808955u
#define V4_X0_11    0x00040a00u
#define V4_X0_12    0x442a8054u
#define V4_X0_13    0x107b9810u
#define V4_X0_14    0x01c0c000u
#define V4_X0_15    0x02200400u

/* Standard FIPS-180-4 round constants K6, K8..K16 */
#define R40P_K6     0x923f82a4u
#define R40P_K8     0xd807aa98u
#define R40P_K9     0x12835b01u
#define R40P_K10    0x243185beu
#define R40P_K11    0x550c7dc3u
#define R40P_K12    0x72be5d74u
#define R40P_K13    0x80deb1feu
#define R40P_K14    0x9bdc06a7u
#define R40P_K15    0xc19bf174u
#define R40P_K16    0xe49b69c1u

/* Pure constant-shift 32-bit SHA-256 primitives */
static inline __attribute__((always_inline)) uint32_t r40p_s0(uint32_t x) {
    return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u);
}
static inline __attribute__((always_inline)) uint32_t r40p_s1(uint32_t x) {
    return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u);
}
static inline __attribute__((always_inline)) uint32_t r40p_S0(uint32_t x) {
    return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u));
}
static inline __attribute__((always_inline)) uint32_t r40p_S1(uint32_t x) {
    return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u));
}
static inline __attribute__((always_inline)) uint32_t r40p_ch(uint32_t e, uint32_t f, uint32_t g) {
    return (e & f) ^ ((~e) & g);
}
static inline __attribute__((always_inline)) uint32_t r40p_maj(uint32_t a, uint32_t b, uint32_t c) {
    return (a & b) ^ ((a ^ b) & c);
}
static inline __attribute__((always_inline)) uint32_t r40p_parity32(uint32_t x) {
    x = x ^ (x >> 16u);
    x = x ^ (x >> 8u);
    x = x ^ (x >> 4u);
    x = x ^ (x >> 2u);
    x = x ^ (x >> 1u);
    return x & 1u;
}
static inline __attribute__((always_inline)) uint32_t r40p_msb32(uint32_t x) {
    x = x | (x >> 1u);
    x = x | (x >> 2u);
    x = x | (x >> 4u);
    x = x | (x >> 8u);
    x = x | (x >> 16u);
    return x - (x >> 1u);
}

/* Standard RFC 8439 20-round ChaCha20-CTR PRNG (256-bit key, 128-bit monotonic counter, zero arrays). */
static uint32_t r40p_rnd[8];
static uint32_t r40p_cc_k0, r40p_cc_k1, r40p_cc_k2, r40p_cc_k3;
static uint32_t r40p_cc_k4, r40p_cc_k5, r40p_cc_k6, r40p_cc_k7;
static uint32_t r40p_cc_c0, r40p_cc_c1, r40p_cc_c2, r40p_cc_c3;
static uint32_t r40p_ks0,  r40p_ks1,  r40p_ks2,  r40p_ks3;
static uint32_t r40p_ks4,  r40p_ks5,  r40p_ks6,  r40p_ks7;
static uint32_t r40p_ks8,  r40p_ks9,  r40p_ks10, r40p_ks11;
static uint32_t r40p_ks12, r40p_ks13, r40p_ks14, r40p_ks15;

#define R40P_CC_QR(a, b, c, d) \
    do { \
        a = a + b; d = d ^ a; d = (d << 16u) | (d >> 16u); \
        c = c + d; b = b ^ c; b = (b << 12u) | (b >> 20u); \
        a = a + b; d = d ^ a; d = (d << 8u)  | (d >> 24u); \
        c = c + d; b = b ^ c; b = (b << 7u)  | (b >> 25u); \
    } while (0)

__attribute__((noinline))
void r40p_chacha20_block(void) {
    uint32_t x0  = 0x61707865u, x1  = 0x3320646eu, x2  = 0x79622d32u, x3  = 0x6b206574u;
    uint32_t x4  = r40p_cc_k0,  x5  = r40p_cc_k1,  x6  = r40p_cc_k2,  x7  = r40p_cc_k3;
    uint32_t x8  = r40p_cc_k4,  x9  = r40p_cc_k5,  x10 = r40p_cc_k6,  x11 = r40p_cc_k7;
    uint32_t x12 = r40p_cc_c0,  x13 = r40p_cc_c1,  x14 = r40p_cc_c2,  x15 = r40p_cc_c3;

    for (uint32_t dr = 0u; dr < 10u; dr = dr + 1u) {
        R40P_CC_QR(x0, x4, x8,  x12);
        R40P_CC_QR(x1, x5, x9,  x13);
        R40P_CC_QR(x2, x6, x10, x14);
        R40P_CC_QR(x3, x7, x11, x15);
        R40P_CC_QR(x0, x5, x10, x15);
        R40P_CC_QR(x1, x6, x11, x12);
        R40P_CC_QR(x2, x7, x8,  x13);
        R40P_CC_QR(x3, x4, x9,  x14);
    }

    r40p_ks0  = x0  + 0x61707865u; r40p_ks1  = x1  + 0x3320646eu;
    r40p_ks2  = x2  + 0x79622d32u; r40p_ks3  = x3  + 0x6b206574u;
    r40p_ks4  = x4  + r40p_cc_k0;  r40p_ks5  = x5  + r40p_cc_k1;
    r40p_ks6  = x6  + r40p_cc_k2;  r40p_ks7  = x7  + r40p_cc_k3;
    r40p_ks8  = x8  + r40p_cc_k4;  r40p_ks9  = x9  + r40p_cc_k5;
    r40p_ks10 = x10 + r40p_cc_k6;  r40p_ks11 = x11 + r40p_cc_k7;
    r40p_ks12 = x12 + r40p_cc_c0;  r40p_ks13 = x13 + r40p_cc_c1;
    r40p_ks14 = x14 + r40p_cc_c2;  r40p_ks15 = x15 + r40p_cc_c3;

    r40p_cc_c0 = r40p_cc_c0 + 1u;
    if (r40p_cc_c0 == 0u) {
        r40p_cc_c1 = r40p_cc_c1 + 1u;
        if (r40p_cc_c1 == 0u) {
            r40p_cc_c2 = r40p_cc_c2 + 1u;
            if (r40p_cc_c2 == 0u) {
                r40p_cc_c3 = r40p_cc_c3 + 1u;
            }
        }
    }
}

/* File-scope scalar state registers across S_16 -> S_8 (zero arrays, zero heap). */
static uint32_t st_A15L, st_A14L, st_A13L, st_A12L, st_E15L, st_E14L, st_E13L, st_E12L;
static uint32_t st_A15R, st_A14R, st_A13R, st_A12R, st_E15R, st_E14R, st_E13R, st_E12R;
static uint32_t st_A11L, st_A10L, st_A9L,  st_A8L,  st_A11R, st_A10R, st_A9R,  st_A8R;
static uint32_t st_E11L, st_E10L, st_E9L,  st_E8L,  st_E11R, st_E10R, st_E9R,  st_E8R;
static uint32_t st_A7L,  st_A6L,  st_A5L,  st_A4L,  st_A7R,  st_A6R,  st_A5R,  st_A4R;
static uint32_t st_E7L,  st_E6L,  st_E5L,  st_E4L,  st_E7R,  st_E6R,  st_E5R,  st_E4R;
static uint32_t st_A3L,  st_A3R,  st_A2L,  st_A2R;

/* Schedule words W^L[8..15] and cached s0/s1/pin vectors */
static uint32_t st_W15L, st_W14L, st_W13L, st_W12L, st_W11L, st_W10L, st_W9L, st_W8L;
static uint32_t st_s1W15, st_s1W14, st_dW15, st_dW13, st_dW12, st_dW11, st_dW10, st_dW9;
static uint32_t st_pin13_val, st_pin10_val, st_pin9_val;

/* W[15]-hoisted constants (amortized across all 256 W[14] draws per outer block!) */
static uint32_t w15_s0W15;
static uint32_t w15_cE10L, w15_cE10R, w15_cA6L, w15_cA6R;
static uint32_t w15_ne12L, w15_ne12R, w15_bE9L, w15_bE9R;
static uint32_t w15_a87xL, w15_a87xR, w15_bA5L, w15_bA5R, w15_bB0;

/* v5a 64-way W[14]_0 shared base registers (strictly read-only below r40p_rung0_solve!) */
static uint32_t s0_w14_0, s0_p13_0;
static uint32_t s0_cE9L_0, s0_cE9R_0, s0_cA5L_0, s0_cA5R_0;
static uint32_t s0_a76xL_0, s0_a76xR_0, s0_b0_base_0, s0_b0_0, s0_deriv_0;

/* Program-enforced per-chunk & per-epoch step/call budget counters (all uint32_t!) */
static uint32_t r40p_chunk_aborted;
static uint32_t chk_s0_02_steps;
static uint32_t chk_s0_3_10_calls, chk_s0_3_10_steps;
static uint32_t chk_s0_11_15_calls, chk_s0_11_15_steps;
static uint32_t chk_s1_lo_calls, chk_s1_lo_steps;
static uint32_t chk_s1_hi_calls, chk_s1_hi_steps;
static uint32_t chk_s2_calls, chk_s2_steps;
static uint32_t ep_a1_calls, ep_a1_steps;
static uint32_t ep_a2_calls, ep_a2_steps;
static uint32_t ep_a3_calls, ep_a3_steps;
static uint32_t ep_a4_calls, ep_a4_steps;
static uint32_t ep_a5_calls, ep_a5_steps;
static uint32_t ep_a6_calls;

/* Hoisted per-rung bit-local equation parameters */
static uint32_t r0_cE9L, r0_cE9R, r0_cA5L, r0_cA5R, r0_a76xL, r0_a76xR, r0_ne11L, r0_ne11R, r0_B0;
static uint32_t r1_cE8L, r1_cE8R, r1_cA4L, r1_cA4R, r1_a65xL, r1_a65xR, r1_ne10L, r1_ne10R, r1_B1;
static uint32_t r2_cE7L, r2_cE7R, r2_cA3L, r2_cA3R, r2_a54xL, r2_a54xR, r2_ne9L,  r2_ne9R,  r2_tgt;
static uint32_t r3_cE6L, r3_cE6R, r3_cA2L, r3_cA2R, r3_a43xL, r3_a43xR, r3_ne8L,  r3_ne8R,  r3_tgt;
static uint32_t r4_cE5L, r4_cE5R, r4_ne7L, r4_ne7R, r4_B4;
static uint32_t r5_cE4L, r5_cE4R, r5_ne6L, r5_ne6R, r5_tgt;

/* Verified M=1 core output globals (non-static for direct link to r40_bridge_dynamic.c) */
uint32_t r40p_out_valid;
uint32_t r40p_out_st8L_0, r40p_out_st8L_1, r40p_out_st8L_2, r40p_out_st8L_3;
uint32_t r40p_out_st8L_4, r40p_out_st8L_5, r40p_out_st8L_6, r40p_out_st8L_7;
uint32_t r40p_out_st8R_0, r40p_out_st8R_1, r40p_out_st8R_2, r40p_out_st8R_3;
uint32_t r40p_out_st8R_4, r40p_out_st8R_5, r40p_out_st8R_6, r40p_out_st8R_7;
uint32_t r40p_out_wL8,  r40p_out_wL9,  r40p_out_wL10, r40p_out_wL11, r40p_out_wL12, r40p_out_wL13, r40p_out_wL14, r40p_out_wL15;
uint32_t r40p_out_wR8,  r40p_out_wR9,  r40p_out_wR10, r40p_out_wR11, r40p_out_wR12, r40p_out_wR13, r40p_out_wR14, r40p_out_wR15;
uint32_t r40p_out_dW4,  r40p_out_dW6,  r40p_out_tF4,  r40p_out_tF6,  r40p_out_tF16s0, r40p_out_tF16s1, r40p_out_tF25s1;
uint64_t r40p_out_n45;

/* Closed-form exact 17-pivot W[14]^L constructor given hoisted s0(W[15]^L) and free bits.
 * Guarantees ALL 12 W[14] singles + 3 (14,15) pairs + s1(14)[27]=0 + s1(14)[3]^s1(14)[6]=1! */
__attribute__((noinline))
uint32_t r40p_build_w14_s0(uint32_t s0w15, uint32_t free_raw) {
    /* Keep the 15 truly free bits: {0,1,2,3,4,5,6,7,8,18,19,21,27,28,29} (mask 0x382c01ffu). */
    uint32_t w = free_raw & 0x382c01ffu;
    uint32_t b0  = (w >> 0u)  & 1u;
    uint32_t b3  = (w >> 3u)  & 1u;
    uint32_t b4  = (w >> 4u)  & 1u;
    uint32_t b7  = (w >> 7u)  & 1u;
    uint32_t b8  = (w >> 8u)  & 1u;
    uint32_t b29 = (w >> 29u) & 1u;

    uint32_t b15 = 1u ^ ((s0w15 >> 14u) & 1u);
    uint32_t b23 = 1u ^ ((s0w15 >> 22u) & 1u);
    uint32_t b24 = 1u ^ ((s0w15 >> 24u) & 1u);
    uint32_t b14 = b15 ^ 1u;
    uint32_t b13 = b15 ^ 1u;
    uint32_t b16 = b14 ^ 1u;
    uint32_t b17 = b15 ^ 1u;
    uint32_t b12 = b14;
    uint32_t b22 = b23 ^ 1u;
    uint32_t b25 = b24;
    uint32_t b26 = 1u ^ b7 ^ b15 ^ b22;
    uint32_t b11 = 1u ^ b8 ^ b12 ^ b15 ^ b23 ^ b26;
    uint32_t b9  = 1u ^ b11 ^ b13 ^ b15 ^ b24 ^ b26;
    uint32_t b10 = 1u ^ b11 ^ b14 ^ b15 ^ b25 ^ b26;
    uint32_t b31 = 1u ^ b3 ^ b4 ^ b14 ^ b15;
    uint32_t b30 = 1u ^ b0 ^ b22 ^ b23 ^ b29 ^ b31;
    uint32_t b20 = 1u ^ b13 ^ b16 ^ b22 ^ b23 ^ b25;

    w = w | (b9  << 9u)  | (b10 << 10u) | (b11 << 11u) | (b12 << 12u)
          | (b13 << 13u) | (b14 << 14u) | (b15 << 15u) | (b16 << 16u)
          | (b17 << 17u) | (b20 << 20u) | (b22 << 22u) | (b23 << 23u)
          | (b24 << 24u) | (b25 << 25u) | (b26 << 26u) | (b30 << 30u)
          | (b31 << 31u);
    return w;
}

/* Immediate chunk-abort cascade: executed AT MOST ONCE per 2^20 chunk (0g hot path!).
 * Because every caller checks r40p_chunk_aborted immediately, zero further downstream
 * calls occur after any cap trip (exact match to worst-case LP & w14_before_cap!). */
__attribute__((noinline))
void r40p_abort_chunk(void) {
    r40p_chunk_aborted = 1u;
    chk_s0_02_steps    = R40P_CAP_S0_02_CHUNK;
    chk_s0_3_10_steps  = R40P_CAP_S0_3_10_CHUNK;
    chk_s0_11_15_steps = R40P_CAP_S0_11_15_CHUNK;
    chk_s1_lo_steps    = R40P_CAP_S1_LO_CHUNK;
    chk_s1_hi_steps    = R40P_CAP_S1_HI_CHUNK;
    chk_s2_steps       = R40P_CAP_S2_CHUNK;
}

/* Construct valid R1_L0 S_16^{L/R} from ChaCha20 keystream words ks0..ks7
 * satisfying dA_16=0, dE_16=0, dAE=0, S_17 closure, and C_A/b17 locks (0.000 b P1 cost!). */
__attribute__((noinline))
void r40p_sample_s16_r1l0(void) {
    uint32_t a15L = r40p_ks0;
    uint32_t a14L = r40p_ks1;
    uint32_t e14L = r40p_ks2;
    uint32_t e15L = r40p_ks3;
    uint32_t a13L = r40p_ks4;
    uint32_t e13L = r40p_ks5;
    uint32_t cA   = r40p_ks6;
    uint32_t a16  = r40p_ks7;

    a14L = (a14L & (~V4_S0P)) | ((~e14L) & V4_S0P);
    e15L = (e15L & (~0x00000040u)) | (e14L & 0x00000040u);

    uint32_t b17_want = (((a14L >> 17u) ^ (e15L >> 16u) ^ 1u) & 1u) << 17u;
    a16 = (a16 & (~0x00020000u)) | b17_want;

    uint32_t e16  = a16;
    uint32_t a15R = a15L;
    uint32_t a14R = a14L ^ V4_XA14_HYP;
    uint32_t e14R = e14L ^ V4_XE14_HYP;
    uint32_t e15R = e15L ^ V4_XE15_HYP;

    uint32_t dMaj17 = r40p_maj(a16, a15R, a14R) - r40p_maj(a16, a15L, a14L);
    uint32_t dCh17  = r40p_ch(e16, e15R, e14R)  - r40p_ch(e16, e15L, e14L);
    uint32_t dA13   = dMaj17 - V4_DK;
    uint32_t dE13   = (0u - dA13) - dCh17;
    uint32_t a13R   = a13L + dA13;
    uint32_t e13R   = e13L + dE13;

    uint32_t t2_16L = r40p_S0(a15L) + r40p_maj(a15L, a14L, a13L);
    uint32_t t2_16R = r40p_S0(a15R) + r40p_maj(a15R, a14R, a13R);
    uint32_t dT2_16 = t2_16R - t2_16L;
    uint32_t s1e15L = r40p_S1(e15L);
    uint32_t che15L = r40p_ch(e15L, e14L, e13L);
    uint32_t dT1_rs = (r40p_S1(e15R) - s1e15L)
                    + (r40p_ch(e15R, e14R, e13R) - che15L) + V4_DK;

    uint32_t b10   = (a16 >> 10u) & 1u;
    uint32_t inv10 = b10 ^ 1u;
    uint32_t ca_lo = (inv10 << 10u) | (inv10 << 11u) | (inv10 << 12u)
                   | (b10 << 13u) | (a16 & 0x00038000u);
    uint32_t inv26 = ((a16 >> 26u) & 1u) ^ 1u;
    uint32_t b28   = ((a15L >> 28u) & 1u) ^ inv26;
    uint32_t ca_hi = (inv26 << 26u) | (inv26 << 27u) | (b28 << 28u);
    cA = (cA & (~0x1c03fc00u)) | ca_lo | ca_hi;

    uint32_t t1_16_no_e12 = s1e15L + che15L + R40P_K16 + t2_16L;
    uint32_t e12L = cA - t1_16_no_e12;
    uint32_t a12L = t2_16L;
    uint32_t a12R = a12L + dT2_16;
    uint32_t e12R = (e12L - dT2_16) - dT1_rs;

    st_A15L = a15L; st_A14L = a14L; st_A13L = a13L; st_A12L = a12L;
    st_E15L = e15L; st_E14L = e14L; st_E13L = e13L; st_E12L = e12L;
    st_A15R = a15R; st_A14R = a14R; st_A13R = a13R; st_A12R = a12R;
    st_E15R = e15R; st_E14R = e14R; st_E13R = e13R; st_E12R = e12R;
}

/* Precompute A[11..8], E[11], A[7], s0(W[15]) from (S_16, W[15]) (amortized across 256 W[14] draws!). */
__attribute__((noinline))
void r40p_prepare_w15(uint32_t w15L) {
    st_W15L   = w15L;
    w15_s0W15 = r40p_s0(w15L);
    st_s1W15  = r40p_s1(w15L);
    uint32_t w15R = w15L ^ V4_X0_15;
    st_dW15 = w15R - w15L;

    st_pin10_val = (~st_s1W15) & V4_X0_10;
    st_dW10      = (st_pin10_val ^ V4_X0_10) - st_pin10_val;

    st_A11L = st_E15L - st_A15L + r40p_S0(st_A14L) + r40p_maj(st_A14L, st_A13L, st_A12L);
    st_A10L = st_E14L - st_A14L + r40p_S0(st_A13L) + r40p_maj(st_A13L, st_A12L, st_A11L);
    st_A9L  = st_E13L - st_A13L + r40p_S0(st_A12L) + r40p_maj(st_A12L, st_A11L, st_A10L);
    st_A8L  = st_E12L - st_A12L + r40p_S0(st_A11L) + r40p_maj(st_A11L, st_A10L, st_A9L);

    st_A11R = st_E15R - st_A15R + r40p_S0(st_A14R) + r40p_maj(st_A14R, st_A13R, st_A12R);
    st_A10R = st_E14R - st_A14R + r40p_S0(st_A13R) + r40p_maj(st_A13R, st_A12R, st_A11R);
    st_A9R  = st_E13R - st_A13R + r40p_S0(st_A12R) + r40p_maj(st_A12R, st_A11R, st_A10R);
    st_A8R  = st_E12R - st_A12R + r40p_S0(st_A11R) + r40p_maj(st_A11R, st_A10R, st_A9R);

    st_E11L = st_E15L - st_A11L - r40p_S1(st_E14L) - r40p_ch(st_E14L, st_E13L, st_E12L) - R40P_K15 - w15L;
    st_E11R = st_E15R - st_A11R - r40p_S1(st_E14R) - r40p_ch(st_E14R, st_E13R, st_E12R) - R40P_K15 - w15R;

    st_A7L  = st_E11L - st_A11L + r40p_S0(st_A10L) + r40p_maj(st_A10L, st_A9L, st_A8L);
    st_A7R  = st_E11R - st_A11R + r40p_S0(st_A10R) + r40p_maj(st_A10R, st_A9R, st_A8R);

    r0_ne11L = ~st_E11L;
    r0_ne11R = ~st_E11R;

    w15_cE10L = st_E14L - st_A10L - r40p_S1(st_E13L) - r40p_ch(st_E13L, st_E12L, st_E11L) - R40P_K14;
    w15_cE10R = st_E14R - st_A10R - r40p_S1(st_E13R) - r40p_ch(st_E13R, st_E12R, st_E11R) - R40P_K14;
    w15_cA6L  = w15_cE10L - st_A10L + r40p_S0(st_A9L) + r40p_maj(st_A9L, st_A8L, st_A7L);
    w15_cA6R  = w15_cE10R - st_A10R + r40p_S0(st_A9R) + r40p_maj(st_A9R, st_A8R, st_A7R);
    w15_ne12L = ~st_E12L;
    w15_ne12R = ~st_E12R;
    w15_bE9L  = st_E13L - st_A9L - r40p_S1(st_E12L) - (st_E12L & st_E11L) - R40P_K13;
    w15_bE9R  = st_E13R - st_A9R - r40p_S1(st_E12R) - (st_E12R & st_E11R) - R40P_K13;
    w15_a87xL = st_A8L ^ st_A7L;
    w15_a87xR = st_A8R ^ st_A7R;
    w15_bA5L  = r40p_S0(st_A8L) + (st_A8L & st_A7L) - st_A9L;
    w15_bA5R  = r40p_S0(st_A8R) + (st_A8R & st_A7R) - st_A9R;
    w15_bB0   = (st_E12R - st_E12L) - (st_A8R - st_A8L) - (st_A8R - st_A8L)
              - (r40p_S1(st_E11R) - r40p_S1(st_E11L)) + (r40p_S0(st_A7R) - r40p_S0(st_A7L));
}

/* ============================================================================
 * RUNG 6 (A6): Exact 9-State Scalar Carry-DP for Ch_5 & Ch_6 + F_6|Ch_45 Guard
 * Pure unsigned shifted-by-2 encoding u6 = r6 + 2 in {0,1,2} (ZERO arrays, ZERO '*')!
 * ============================================================================ */
__attribute__((noinline))
uint64_t r40p_rung6_count_from(
    uint32_t e5L, uint32_t e5R, uint32_t e4L, uint32_t e4R,
    uint32_t t_ch6, uint32_t t_ch5,
    uint32_t start_i, uint32_t start_bit, uint32_t start_u6, uint32_t start_u5
) {
    uint64_t c0 = 0ULL, c1 = 0ULL, c2 = 0ULL;
    uint64_t c3 = 0ULL, c4 = 0ULL, c5 = 0ULL;
    uint64_t c6 = 0ULL, c7 = 0ULL, c8 = 0ULL;
    if (start_u6 == 0u) {
        if (start_u5 == 0u)      { c0 = 1ULL; }
        else if (start_u5 == 1u) { c1 = 1ULL; }
        else if (start_u5 == 2u) { c2 = 1ULL; }
    } else if (start_u6 == 1u) {
        if (start_u5 == 0u)      { c3 = 1ULL; }
        else if (start_u5 == 1u) { c4 = 1ULL; }
        else if (start_u5 == 2u) { c5 = 1ULL; }
    } else if (start_u6 == 2u) {
        if (start_u5 == 0u)      { c6 = 1ULL; }
        else if (start_u5 == 1u) { c7 = 1ULL; }
        else if (start_u5 == 2u) { c8 = 1ULL; }
    }
    uint32_t bit = start_bit;

    for (uint32_t i = start_i; i < 32u; i = i + 1u) {
        uint32_t e5l = (uint32_t)((e5L & bit) != 0u);
        uint32_t e5r = (uint32_t)((e5R & bit) != 0u);
        uint32_t e4l = (uint32_t)((e4L & bit) != 0u);
        uint32_t e4r = (uint32_t)((e4R & bit) != 0u);
        uint32_t t6  = (uint32_t)((t_ch6 & bit) != 0u);
        uint32_t t5  = (uint32_t)((t_ch5 & bit) != 0u);

        uint64_t n0 = 0ULL, n1 = 0ULL, n2 = 0ULL;
        uint64_t n3 = 0ULL, n4 = 0ULL, n5 = 0ULL;
        uint64_t n6 = 0ULL, n7 = 0ULL, n8 = 0ULL;

        for (uint32_t xy = 0u; xy < 4u; xy = xy + 1u) {
            uint32_t x = xy & 1u;
            uint32_t y = (xy >> 1u) & 1u;
            uint32_t c6r = (e5r & e4r) | ((1u ^ e5r) & x);
            uint32_t c6l = (e5l & e4l) | ((1u ^ e5l) & x);
            uint32_t dd6 = (c6r + 2u) - c6l - t6;
            uint32_t c5r = (e4r & x) | ((1u ^ e4r) & y);
            uint32_t c5l = (e4l & x) | ((1u ^ e4l) & y);
            uint32_t dd5 = (c5r + 2u) - c5l - t5;

            #define R40P_DP_STEP(U6, U5, CVAL) \
                do { \
                    if ((CVAL) != 0ULL) { \
                        uint32_t s6 = (U6) + dd6; \
                        uint32_t s5 = (U5) + dd5; \
                        if (((s6 | s5) & 1u) == 0u) { \
                            uint32_t nu6 = s6 >> 1u; \
                            uint32_t nu5 = s5 >> 1u; \
                            if (nu6 == 0u) { \
                                if (nu5 == 0u)      { n0 = n0 + (CVAL); } \
                                else if (nu5 == 1u) { n1 = n1 + (CVAL); } \
                                else if (nu5 == 2u) { n2 = n2 + (CVAL); } \
                            } else if (nu6 == 1u) { \
                                if (nu5 == 0u)      { n3 = n3 + (CVAL); } \
                                else if (nu5 == 1u) { n4 = n4 + (CVAL); } \
                                else if (nu5 == 2u) { n5 = n5 + (CVAL); } \
                            } else if (nu6 == 2u) { \
                                if (nu5 == 0u)      { n6 = n6 + (CVAL); } \
                                else if (nu5 == 1u) { n7 = n7 + (CVAL); } \
                                else if (nu5 == 2u) { n8 = n8 + (CVAL); } \
                            } \
                        } \
                    } \
                } while (0)

            R40P_DP_STEP(0u, 0u, c0); R40P_DP_STEP(0u, 1u, c1); R40P_DP_STEP(0u, 2u, c2);
            R40P_DP_STEP(1u, 0u, c3); R40P_DP_STEP(1u, 1u, c4); R40P_DP_STEP(1u, 2u, c5);
            R40P_DP_STEP(2u, 0u, c6); R40P_DP_STEP(2u, 1u, c7); R40P_DP_STEP(2u, 2u, c8);
            #undef R40P_DP_STEP
        }
        c0 = n0; c1 = n1; c2 = n2; c3 = n3; c4 = n4; c5 = n5; c6 = n6; c7 = n7; c8 = n8;
        bit = bit << 1u;
    }
    return c0 + c1 + c2 + c3 + c4 + c5 + c6 + c7 + c8;
}

__attribute__((noinline))
uint64_t r40p_rung6_count_ch45(
    uint32_t e5L, uint32_t e5R, uint32_t e4L, uint32_t e4R,
    uint32_t t_ch6, uint32_t t_ch5
) {
    return r40p_rung6_count_from(e5L, e5R, e4L, e4R, t_ch6, t_ch5, 0u, 1u, 2u, 2u);
}

/* Pure-scalar array-free uniform Ch_45 sampler + F_6|Ch_45 dead-core guard (rr < 32 => <= 2^-32 bias)! */
__attribute__((noinline))
uint32_t r40p_rung6_guard_f6(
    uint32_t e5L, uint32_t e5R, uint32_t e4L, uint32_t e4R,
    uint32_t t_ch6, uint32_t t_ch5,
    uint32_t c_w6, uint32_t dW6, uint32_t t_f6
) {
    uint32_t f6_hits = 0u;
    for (uint32_t s = 0u; s < R40P_F6_SAMPLES; s = s + 1u) {
        uint32_t u6 = 2u, u5 = 2u;
        uint32_t x_val = 0u, y_val = 0u;
        uint32_t bit = 1u;
        for (uint32_t i = 0u; i < 32u; i = i + 1u) {
            uint32_t e5l = (uint32_t)((e5L & bit) != 0u);
            uint32_t e5r = (uint32_t)((e5R & bit) != 0u);
            uint32_t e4l = (uint32_t)((e4L & bit) != 0u);
            uint32_t e4r = (uint32_t)((e4R & bit) != 0u);
            uint32_t t6  = (uint32_t)((t_ch6 & bit) != 0u);
            uint32_t t5  = (uint32_t)((t_ch5 & bit) != 0u);
            uint32_t nbit = bit << 1u;

            uint64_t w0 = 0ULL, w1 = 0ULL, w2 = 0ULL, w3 = 0ULL;
            uint32_t nu6_0 = 0u, nu5_0 = 0u, nu6_1 = 0u, nu5_1 = 0u;
            uint32_t nu6_2 = 0u, nu5_2 = 0u, nu6_3 = 0u, nu5_3 = 0u;

            for (uint32_t xy = 0u; xy < 4u; xy = xy + 1u) {
                uint32_t x = xy & 1u;
                uint32_t y = (xy >> 1u) & 1u;
                uint32_t c6r = (e5r & e4r) | ((1u ^ e5r) & x);
                uint32_t c6l = (e5l & e4l) | ((1u ^ e5l) & x);
                uint32_t s6  = u6 + (c6r + 2u) - c6l - t6;
                uint32_t c5r = (e4r & x) | ((1u ^ e4r) & y);
                uint32_t c5l = (e4l & x) | ((1u ^ e4l) & y);
                uint32_t s5  = u5 + (c5r + 2u) - c5l - t5;
                if (((s6 | s5) & 1u) == 0u) {
                    uint32_t nu6 = s6 >> 1u;
                    uint32_t nu5 = s5 >> 1u;
                    uint64_t cnt = r40p_rung6_count_from(
                        e5L, e5R, e4L, e4R, t_ch6, t_ch5, i + 1u, nbit, nu6, nu5
                    );
                    if (xy == 0u)      { w0 = cnt; nu6_0 = nu6; nu5_0 = nu5; }
                    else if (xy == 1u) { w1 = cnt; nu6_1 = nu6; nu5_1 = nu5; }
                    else if (xy == 2u) { w2 = cnt; nu6_2 = nu6; nu5_2 = nu5; }
                    else               { w3 = cnt; nu6_3 = nu6; nu5_3 = nu5; }
                }
            }
            uint64_t tot = w0 + w1 + w2 + w3;
            if (tot == 0ULL) { break; }
            uint64_t mask = tot - 1ULL;
            mask = mask | (mask >> 1u);
            mask = mask | (mask >> 2u);
            mask = mask | (mask >> 4u);
            mask = mask | (mask >> 8u);
            mask = mask | (mask >> 16u);
            mask = mask | (mask >> 32u);
            uint64_t r = 0ULL;
            for (uint32_t rr = 0u; rr < 32u; rr = rr + 1u) {
                r40p_chacha20_block();
                uint64_t cand_r = ((((uint64_t)r40p_ks0) << 32u) | ((uint64_t)r40p_ks1)) & mask;
                if (cand_r < tot) { r = cand_r; break; }
            }
            if (r < w0) {
                u6 = nu6_0; u5 = nu5_0;
            } else if (r < (w0 + w1)) {
                x_val = x_val | bit; u6 = nu6_1; u5 = nu5_1;
            } else if (r < (w0 + w1 + w2)) {
                y_val = y_val | bit; u6 = nu6_2; u5 = nu5_2;
            } else {
                x_val = x_val | bit; y_val = y_val | bit; u6 = nu6_3; u5 = nu5_3;
            }
            bit = nbit;
        }
        uint32_t w6L = c_w6 - y_val - r40p_ch(e5L, e4L, x_val);
        uint32_t w6R = w6L + dW6;
        if ((r40p_s0(w6R) - r40p_s0(w6L)) == t_f6) {
            f6_hits = f6_hits + 1u;
        }
    }
    return (uint32_t)(f6_hits >= R40P_F6_MIN_HITS);
}

static inline __attribute__((always_inline)) void r40p_store_verified_core(uint64_t n45) {
    uint32_t dW14 = (st_W14L ^ V4_X0_14) - st_W14L;
    r40p_out_st8L_0 = st_A7L; r40p_out_st8L_1 = st_A6L; r40p_out_st8L_2 = st_A5L; r40p_out_st8L_3 = st_A4L;
    r40p_out_st8L_4 = st_E7L; r40p_out_st8L_5 = st_E6L; r40p_out_st8L_6 = st_E5L; r40p_out_st8L_7 = st_E4L;
    r40p_out_st8R_0 = st_A7R; r40p_out_st8R_1 = st_A6R; r40p_out_st8R_2 = st_A5R; r40p_out_st8R_3 = st_A4R;
    r40p_out_st8R_4 = st_E7R; r40p_out_st8R_5 = st_E6R; r40p_out_st8R_6 = st_E5R; r40p_out_st8R_7 = st_E4R;

    r40p_out_wL8  = st_W8L;  r40p_out_wL9  = st_W9L;  r40p_out_wL10 = st_W10L; r40p_out_wL11 = st_W11L;
    r40p_out_wL12 = st_W12L; r40p_out_wL13 = st_W13L; r40p_out_wL14 = st_W14L; r40p_out_wL15 = st_W15L;
    r40p_out_wR8  = st_W8L  ^ V4_X0_8;  r40p_out_wR9  = st_W9L  ^ V4_X0_9;
    r40p_out_wR10 = st_W10L ^ V4_X0_10; r40p_out_wR11 = st_W11L ^ V4_X0_11;
    r40p_out_wR12 = st_W12L ^ V4_X0_12; r40p_out_wR13 = st_W13L ^ V4_X0_13;
    r40p_out_wR14 = st_W14L ^ V4_X0_14; r40p_out_wR15 = st_W15L ^ V4_X0_15;

    r40p_out_dW4    = 0u - st_dW13;
    r40p_out_dW6    = 0u - st_dW15;
    r40p_out_tF4    = 0u - st_dW12;
    r40p_out_tF6    = 0u - dW14;
    r40p_out_tF16s0 = 0u - st_dW15;
    r40p_out_tF16s1 = 0u - st_dW11;
    r40p_out_tF25s1 = (0u - st_dW11) - (r40p_s0(r40p_out_wR12) - r40p_s0(r40p_out_wL12));
    r40p_out_n45    = n45;
    r40p_out_valid  = 1u;
}

/* ============================================================================
 * RUNG 5 (A5): Solve W[8]^L for r=7 (dW_7 == 0), then invoke Rung 6 (Ch_5 & Ch_6).
 * ============================================================================ */
__attribute__((noinline))
uint32_t r40p_rung5_solve(uint32_t pin8_val) {
    if (ep_a5_calls >= R40P_CAP_A5_CALLS_EPOCH) { return 0u; }
    if (ep_a5_steps >= R40P_CAP_A5_EPOCH) { return 0u; }
    ep_a5_calls = ep_a5_calls + 1u;
    uint32_t pin8_mask = 0x0c2ba274u;

    r5_cE4L = st_E8L - st_A4L - r40p_S1(st_E7L) - r40p_ch(st_E7L, st_E6L, st_E5L) - R40P_K8;
    r5_cE4R = st_E8R - st_A4R - r40p_S1(st_E7R) - r40p_ch(st_E7R, st_E6R, st_E5R) - R40P_K8;
    r5_ne6L = ~st_E6L;
    r5_ne6R = ~st_E6R;
    r5_tgt  = (st_E7R - st_E7L) - (r40p_S1(st_E6R) - r40p_S1(st_E6L))
            - ((st_E6R & st_E5R) - (st_E6L & st_E5L));
    uint32_t deriv5 = r5_ne6R ^ r5_ne6L;
    uint32_t allow0 = ~(pin8_mask & pin8_val);
    uint32_t allow1 = ~(pin8_mask & (~pin8_val));

    uint32_t u = 0u, alt = 0u, bit = 1u;
    for (uint32_t step = 0u; step < R40P_CAP_A5; step = step + 1u) {
        if (ep_a5_steps >= R40P_CAP_A5_EPOCH) { return 0u; }
        ep_a5_steps = ep_a5_steps + 1u;
        uint32_t uR   = u ^ V4_X0_8;
        uint32_t e4L  = r5_cE4L - u;
        uint32_t e4R  = r5_cE4R - uR;
        uint32_t err0 = ((r5_ne6R & e4R) - (r5_ne6L & e4L)) - r5_tgt;
        uint32_t ok0  = ((~err0) & allow0) & bit;
        uint32_t ok1  = ((~(err0 ^ deriv5)) & allow1) & bit;
        uint32_t adv  = 0u;
        if ((ok0 | ok1) != 0u) {
            if (bit == 0x80000000u) {
                for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                    uint32_t cand = u;
                    uint32_t okc  = ok0;
                    if (ch != 0u) { cand = u | bit; okc = ok1; }
                    if (okc != 0u) {
                        if (r40p_parity32(cand & 0x80004008u) == 1u) {
                            if (ep_a6_calls < R40P_CAP_A6_EPOCH) {
                                ep_a6_calls = ep_a6_calls + 1u;
                                st_W8L = cand;
                                st_E4L = r5_cE4L - cand;
                                st_E4R = r5_cE4R - (cand ^ V4_X0_8);
                                uint32_t t_ch6 = (st_E6R - st_E6L) - (r40p_S1(st_E5R) - r40p_S1(st_E5L)) + st_dW15;
                                uint32_t t_ch5 = (st_E5R - st_E5L) - (r40p_S1(st_E4R) - r40p_S1(st_E4L));
                                uint64_t n45 = r40p_rung6_count_ch45(st_E5L, st_E5R, st_E4L, st_E4R, t_ch6, t_ch5);
                                if (n45 >= R40P_MIN_N45) {
                                    if (n45 <= R40P_MAX_N45) {
                                        uint32_t c_w6 = st_E6L - st_A2L - r40p_S1(st_E5L) - R40P_K6;
                                        uint32_t dW6  = 0u - st_dW15;
                                        uint32_t t_f6 = 0u - ((st_W14L ^ V4_X0_14) - st_W14L);
                                        if (r40p_rung6_guard_f6(st_E5L, st_E5R, st_E4L, st_E4R, t_ch6, t_ch5, c_w6, dW6, t_f6) != 0u) {
                                            r40p_store_verified_core(n45);
                                            return 1u;
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            } else {
                if (ok0 != 0u) {
                    if (ok1 != 0u) { alt = alt | bit; }
                } else {
                    u = u | bit;
                }
                bit = bit << 1u;
                adv = 1u;
            }
        }
        if (adv == 0u) {
            if (alt == 0u) { break; }
            uint32_t msb = r40p_msb32(alt);
            uint32_t mlo = msb - 1u;
            alt = alt & mlo;
            u   = (u & mlo) | msb;
            bit = msb << 1u;
        }
    }
    return 0u;
}

/* ============================================================================
 * RUNG 4 (A4): Solve W[9]^L for dE_4 = dA_4 over all 256 valid R3_MAX_0G dW[8]!
 * Explicitly step-capped via ep_a4_steps <= R40P_CAP_A4_EPOCH!
 * ============================================================================ */
static inline __attribute__((always_inline)) uint32_t r40p_check_w9_singles(uint32_t w9) {
    uint32_t bad = 0u;
    bad = bad | (r40p_parity32(w9 & 0x04809900u) ^ 1u);
    bad = bad | (r40p_parity32(w9 & 0x0600cc00u) ^ 1u);
    bad = bad | (r40p_parity32(w9 & 0x0cc00060u) ^ 1u);
    bad = bad | (r40p_parity32(w9 & 0x20009012u) ^ 1u);
    bad = bad | (r40p_parity32(w9 & 0x8000c018u) ^ 1u);
    return (uint32_t)(bad == 0u);
}

__attribute__((noinline))
uint32_t r40p_rung4_solve(void) {
    if (ep_a4_calls >= R40P_CAP_A4_CALLS_EPOCH) { return 0u; }
    if (ep_a4_steps >= R40P_CAP_A4_EPOCH) { return 0u; }
    ep_a4_calls = ep_a4_calls + 1u;
    uint32_t pin9_mask = 0x0803d0a8u;
    uint32_t pin9_val  = st_pin9_val;

    r4_cE5L = st_E9L - st_A5L - r40p_S1(st_E8L) - r40p_ch(st_E8L, st_E7L, st_E6L) - R40P_K9;
    r4_cE5R = st_E9R - st_A5R - r40p_S1(st_E8R) - r40p_ch(st_E8R, st_E7R, st_E6R) - R40P_K9;
    r4_ne7L = ~st_E7L;
    r4_ne7R = ~st_E7R;
    uint32_t dA4 = st_A4R - st_A4L;
    r4_B4 = (st_E8R - st_E8L) - dA4 - dA4 - (r40p_S1(st_E7R) - r40p_S1(st_E7L))
          - ((st_E7R & st_E6R) - (st_E7L & st_E6L));
    uint32_t deriv4 = r4_ne7R ^ r4_ne7L;
    uint32_t allow0 = ~(pin9_mask & pin9_val);
    uint32_t allow1 = ~(pin9_mask & (~pin9_val));

    for (uint32_t m8 = 0u; m8 < 256u; m8 = m8 + 1u) {
        if (ep_a4_steps >= R40P_CAP_A4_EPOCH) { return 0u; }
        uint32_t b2    = (m8 >> 0u) & 1u;
        uint32_t b4    = (m8 >> 1u) & 1u;
        uint32_t b56   = (m8 >> 2u) & 1u;
        uint32_t b16   = (m8 >> 3u) & 1u;
        uint32_t b17   = (m8 >> 4u) & 1u;
        uint32_t b19   = (m8 >> 5u) & 1u;
        uint32_t b21   = (m8 >> 6u) & 1u;
        uint32_t b2627 = (m8 >> 7u) & 1u;
        uint32_t nb16  = b16 ^ 1u;

        uint32_t p8 = (b2 << 2u) | (b4 << 4u) | (b56 << 5u) | (b56 << 6u)
                    | (nb16 << 9u) | (nb16 << 13u) | (nb16 << 15u)
                    | (b16 << 16u) | (b17 << 17u) | (b19 << 19u) | (b21 << 21u)
                    | (b2627 << 26u) | (b2627 << 27u);
        uint32_t dW8 = (p8 ^ V4_X0_8) - p8;
        uint32_t tgt = r4_B4 - dW8;

        uint32_t exp_s0 = ((b2 ^ 1u) << 2u) | ((b4 ^ 1u) << 4u) | ((b56 ^ 1u) << 8u)
                        | (nb16 << 9u) | (nb16 << 10u) | (nb16 << 11u) | (nb16 << 12u) | (nb16 << 14u)
                        | ((b17 ^ 1u) << 17u) | ((b19 ^ 1u) << 20u) | ((b21 ^ 1u) << 21u)
                        | ((b2627 ^ 1u) << 29u);

        uint32_t u = 0u, alt = 0u, bit = 1u;
        for (uint32_t step = 0u; step < R40P_CAP_A4; step = step + 1u) {
            if (ep_a4_steps >= R40P_CAP_A4_EPOCH) { return 0u; }
            ep_a4_steps = ep_a4_steps + 1u;
            uint32_t uR   = u ^ V4_X0_9;
            uint32_t e5L  = r4_cE5L - u;
            uint32_t e5R  = r4_cE5R - uR;
            uint32_t err0 = ((r4_ne7R & e5R) - (r4_ne7L & e5L)) - tgt;
            uint32_t ok0  = ((~err0) & allow0) & bit;
            uint32_t ok1  = ((~(err0 ^ deriv4)) & allow1) & bit;
            uint32_t adv  = 0u;
            if ((ok0 | ok1) != 0u) {
                if (bit == 0x80000000u) {
                    for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                        uint32_t cand = u;
                        uint32_t okc  = ok0;
                        if (ch != 0u) { cand = u | bit; okc = ok1; }
                        if (okc != 0u) {
                            if (r40p_check_w9_singles(cand) != 0u) {
                                uint32_t s0w9 = r40p_s0(cand);
                                if (((s0w9 ^ exp_s0) & 0x20325f14u) == 0u) {
                                    st_W9L = cand;
                                    st_E5L = r4_cE5L - cand;
                                    st_E5R = r4_cE5R - (cand ^ V4_X0_9);
                                    if (r40p_rung5_solve(p8) != 0u) {
                                        return 1u;
                                    }
                                }
                            }
                        }
                    }
                } else {
                    if (ok0 != 0u) {
                        if (ok1 != 0u) { alt = alt | bit; }
                    } else {
                        u = u | bit;
                    }
                    bit = bit << 1u;
                    adv = 1u;
                }
            }
            if (adv == 0u) {
                if (alt == 0u) { break; }
                uint32_t msb = r40p_msb32(alt);
                uint32_t mlo = msb - 1u;
                alt = alt & mlo;
                u   = (u & mlo) | msb;
                bit = msb << 1u;
            }
        }
    }
    return 0u;
}

/* ============================================================================
 * RUNG 3 (A3): Solve W[10]^L for dA_1 == 0 (9 inline pins + 1 single + 5 (9,10) eqs).
 * ============================================================================ */
__attribute__((noinline))
uint32_t r40p_rung3_solve(void) {
    if (ep_a3_calls >= R40P_CAP_A3_CALLS_EPOCH) { return 0u; }
    if (ep_a3_steps >= R40P_CAP_A3_EPOCH) { return 0u; }
    ep_a3_calls = ep_a3_calls + 1u;
    uint32_t pin10_mask = V4_X0_10;
    uint32_t pin10_val  = st_pin10_val;

    uint32_t w14R   = st_W14L ^ V4_X0_14;
    st_s1W14        = r40p_s1(st_W14L);
    st_dW9          = V4_DK - (r40p_s1(w14R) - st_s1W14);
    uint32_t u14    = st_s1W14;
    uint32_t w9_17  = 1u ^ ((u14 >> 14u) & 1u);
    uint32_t nw9_17 = w9_17 ^ 1u;
    st_pin9_val     = ((1u ^ ((u14 >> 3u)  & 1u)) << 3u)
                    | ((1u ^ ((u14 >> 6u)  & 1u)) << 5u)
                    | ((1u ^ ((u14 >> 7u)  & 1u)) << 7u)
                    | ((1u ^ ((u14 >> 13u) & 1u)) << 12u)
                    | (nw9_17 << 14u) | (nw9_17 << 15u) | (nw9_17 << 16u)
                    | (w9_17 << 17u)  | (1u << 27u);

    r3_cE6L  = st_E10L - st_A6L - r40p_S1(st_E9L) - r40p_ch(st_E9L, st_E8L, st_E7L) - R40P_K10;
    r3_cE6R  = st_E10R - st_A6R - r40p_S1(st_E9R) - r40p_ch(st_E9R, st_E8R, st_E7R) - R40P_K10;
    r3_cA2L  = r3_cE6L - st_A6L + r40p_S0(st_A5L) + r40p_maj(st_A5L, st_A4L, st_A3L);
    r3_cA2R  = r3_cE6R - st_A6R + r40p_S0(st_A5R) + r40p_maj(st_A5R, st_A4R, st_A3R);
    r3_a43xL = st_A4L ^ st_A3L;
    r3_a43xR = st_A4R ^ st_A3R;
    r3_ne8L  = ~st_E8L;
    r3_ne8R  = ~st_E8R;
    uint32_t B3 = (st_E9R - st_E9L) - (st_A5R - st_A5L) - (st_A5R - st_A5L)
                - (r40p_S1(st_E8R) - r40p_S1(st_E8L)) + (r40p_S0(st_A4R) - r40p_S0(st_A4L))
                + ((st_A4R & st_A3R) - (st_A4L & st_A3L))
                - ((st_E8R & st_E7R) - (st_E8L & st_E7L));
    r3_tgt = st_dW9 - B3;
    uint32_t deriv3 = r3_a43xR ^ r3_a43xL ^ r3_ne8R ^ r3_ne8L;
    uint32_t allow0 = ~(pin10_mask & pin10_val);
    uint32_t allow1 = ~(pin10_mask & (~pin10_val));

    uint32_t exp_s0_10 = (((u14 >> 6u) & 1u) << 3u) | (((u14 >> 6u) & 1u) << 4u)
                       | (((u14 >> 7u) & 1u) << 7u) | (((u14 >> 13u) & 1u) << 12u)
                       | (((u14 >> 14u) & 1u) << 14u);

    uint32_t u = 0u, alt = 0u, bit = 1u;
    for (uint32_t step = 0u; step < R40P_CAP_A3; step = step + 1u) {
        if (ep_a3_steps >= R40P_CAP_A3_EPOCH) { return 0u; }
        ep_a3_steps = ep_a3_steps + 1u;
        uint32_t uR   = u ^ V4_X0_10;
        uint32_t e6L  = r3_cE6L - u;
        uint32_t e6R  = r3_cE6R - uR;
        uint32_t a2L  = r3_cA2L - u;
        uint32_t a2R  = r3_cA2R - uR;
        uint32_t d1   = (r3_a43xR & a2R) - (r3_a43xL & a2L);
        uint32_t d2   = (r3_ne8R  & e6R) - (r3_ne8L  & e6L);
        uint32_t err0 = (d1 - d2) - r3_tgt;
        uint32_t ok0  = ((~err0) & allow0) & bit;
        uint32_t ok1  = ((~(err0 ^ deriv3)) & allow1) & bit;
        uint32_t adv  = 0u;
        if ((ok0 | ok1) != 0u) {
            if (bit == 0x80000000u) {
                for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                    uint32_t cand = u;
                    uint32_t okc  = ok0;
                    if (ch != 0u) { cand = u | bit; okc = ok1; }
                    if (okc != 0u) {
                        if (r40p_parity32(cand & 0x40002004u) == 1u) {
                            uint32_t s0w10 = r40p_s0(cand);
                            if (((s0w10 ^ exp_s0_10) & 0x00005098u) == 0u) {
                                st_W10L = cand;
                                st_E6L  = r3_cE6L - cand;
                                st_E6R  = r3_cE6R - (cand ^ V4_X0_10);
                                st_A2L  = r3_cA2L - cand;
                                st_A2R  = r3_cA2R - (cand ^ V4_X0_10);
                                if (r40p_rung4_solve() != 0u) {
                                    return 1u;
                                }
                            }
                        }
                    }
                }
            } else {
                if (ok0 != 0u) {
                    if (ok1 != 0u) { alt = alt | bit; }
                } else {
                    u = u | bit;
                }
                bit = bit << 1u;
                adv = 1u;
            }
        }
        if (adv == 0u) {
            if (alt == 0u) { break; }
            uint32_t msb = r40p_msb32(alt);
            uint32_t mlo = msb - 1u;
            alt = alt & mlo;
            u   = (u & mlo) | msb;
            bit = msb << 1u;
        }
    }
    return 0u;
}

/* ============================================================================
 * RUNG 2 (A2): Solve W[11]^L for dA_2 == 0 (3 inline pins + 9 s0(11)==s1(15) checks).
 * ============================================================================ */
__attribute__((noinline))
uint32_t r40p_rung2_solve(uint32_t pin11_val) {
    if (ep_a2_calls >= R40P_CAP_A2_CALLS_EPOCH) { return 0u; }
    if (ep_a2_steps >= R40P_CAP_A2_EPOCH) { return 0u; }
    ep_a2_calls = ep_a2_calls + 1u;
    uint32_t pin11_mask = V4_X0_11;

    r2_cE7L  = st_E11L - st_A7L - r40p_S1(st_E10L) - r40p_ch(st_E10L, st_E9L, st_E8L) - R40P_K11;
    r2_cE7R  = st_E11R - st_A7R - r40p_S1(st_E10R) - r40p_ch(st_E10R, st_E9R, st_E8R) - R40P_K11;
    r2_cA3L  = r2_cE7L - st_A7L + r40p_S0(st_A6L) + r40p_maj(st_A6L, st_A5L, st_A4L);
    r2_cA3R  = r2_cE7R - st_A7R + r40p_S0(st_A6R) + r40p_maj(st_A6R, st_A5R, st_A4R);
    r2_a54xL = st_A5L ^ st_A4L;
    r2_a54xR = st_A5R ^ st_A4R;
    r2_ne9L  = ~st_E9L;
    r2_ne9R  = ~st_E9R;
    uint32_t B2 = (st_E10R - st_E10L) - (st_A6R - st_A6L) - (st_A6R - st_A6L)
                - (r40p_S1(st_E9R) - r40p_S1(st_E9L)) + (r40p_S0(st_A5R) - r40p_S0(st_A5L))
                + ((st_A5R & st_A4R) - (st_A5L & st_A4L))
                - ((st_E9R & st_E8R) - (st_E9L & st_E8L));
    r2_tgt = st_dW10 - B2;
    uint32_t deriv2 = r2_a54xR ^ r2_a54xL ^ r2_ne9R ^ r2_ne9L;
    uint32_t allow0 = ~(pin11_mask & pin11_val);
    uint32_t allow1 = ~(pin11_mask & (~pin11_val));

    uint32_t u = 0u, alt = 0u, bit = 1u;
    for (uint32_t step = 0u; step < R40P_CAP_A2; step = step + 1u) {
        if (ep_a2_steps >= R40P_CAP_A2_EPOCH) { return 0u; }
        ep_a2_steps = ep_a2_steps + 1u;
        uint32_t uR   = u ^ V4_X0_11;
        uint32_t e7L  = r2_cE7L - u;
        uint32_t e7R  = r2_cE7R - uR;
        uint32_t a3L  = r2_cA3L - u;
        uint32_t a3R  = r2_cA3R - uR;
        uint32_t d1   = (r2_a54xR & a3R) - (r2_a54xL & a3L);
        uint32_t d2   = (r2_ne9R  & e7R) - (r2_ne9L  & e7L);
        uint32_t err0 = (d1 - d2) - r2_tgt;
        uint32_t ok0  = ((~err0) & allow0) & bit;
        uint32_t ok1  = ((~(err0 ^ deriv2)) & allow1) & bit;
        uint32_t adv  = 0u;
        if ((ok0 | ok1) != 0u) {
            if (bit == 0x80000000u) {
                for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                    uint32_t cand = u;
                    uint32_t okc  = ok0;
                    if (ch != 0u) { cand = u | bit; okc = ok1; }
                    if (okc != 0u) {
                        if (((r40p_s0(cand) ^ st_s1W15) & V4_X0_10) == 0u) {
                            st_W11L = cand;
                            st_E7L  = r2_cE7L - cand;
                            st_E7R  = r2_cE7R - (cand ^ V4_X0_11);
                            st_A3L  = r2_cA3L - cand;
                            st_A3R  = r2_cA3R - (cand ^ V4_X0_11);
                            if (r40p_rung3_solve() != 0u) {
                                return 1u;
                            }
                        }
                    }
                }
            } else {
                if (ok0 != 0u) {
                    if (ok1 != 0u) { alt = alt | bit; }
                } else {
                    u = u | bit;
                }
                bit = bit << 1u;
                adv = 1u;
            }
        }
        if (adv == 0u) {
            if (alt == 0u) { break; }
            uint32_t msb = r40p_msb32(alt);
            uint32_t mlo = msb - 1u;
            alt = alt & mlo;
            u   = (u & mlo) | msb;
            bit = msb << 1u;
        }
    }
    return 0u;
}

/* ============================================================================
 * RUNG 1 (A1): Solve W[12]^L for dA_3 == 0 over all 8 valid dW[11] values!
 * ============================================================================ */
__attribute__((noinline))
uint32_t r40p_rung1_solve(uint32_t pin12_val) {
    if (ep_a1_calls >= R40P_CAP_A1_CALLS_EPOCH) { return 0u; }
    if (ep_a1_steps >= R40P_CAP_A1_EPOCH) { return 0u; }
    ep_a1_calls = ep_a1_calls + 1u;

    r1_cE8L  = st_E12L - st_A8L - r40p_S1(st_E11L) - r40p_ch(st_E11L, st_E10L, st_E9L) - R40P_K12;
    r1_cE8R  = st_E12R - st_A8R - r40p_S1(st_E11R) - r40p_ch(st_E11R, st_E10R, st_E9R) - R40P_K12;
    r1_cA4L  = r1_cE8L - st_A8L + r40p_S0(st_A7L) + r40p_maj(st_A7L, st_A6L, st_A5L);
    r1_cA4R  = r1_cE8R - st_A8R + r40p_S0(st_A7R) + r40p_maj(st_A7R, st_A6R, st_A5R);
    r1_a65xL = st_A6L ^ st_A5L;
    r1_a65xR = st_A6R ^ st_A5R;
    r1_ne10L = ~st_E10L;
    r1_ne10R = ~st_E10R;
    r1_B1 = (st_E11R - st_E11L) - (st_A7R - st_A7L) - (st_A7R - st_A7L)
          - (r40p_S1(st_E10R) - r40p_S1(st_E10L)) + (r40p_S0(st_A6R) - r40p_S0(st_A6L))
          + ((st_A6R & st_A5R) - (st_A6L & st_A5L))
          - ((st_E10R & st_E9R) - (st_E10L & st_E9L));
    uint32_t deriv1 = r1_a65xR ^ r1_a65xL ^ r1_ne10R ^ r1_ne10L;
    uint32_t allow0 = ~(V4_X0_12 & pin12_val);
    uint32_t allow1 = ~(V4_X0_12 & (~pin12_val));

    for (uint32_t m11 = 0u; m11 < 8u; m11 = m11 + 1u) {
        if (ep_a1_steps >= R40P_CAP_A1_EPOCH) { return 0u; }
        uint32_t b9  = (m11 >> 0u) & 1u;
        uint32_t b11 = (m11 >> 1u) & 1u;
        uint32_t b18 = (m11 >> 2u) & 1u;
        uint32_t p11 = (b9 << 9u) | (b11 << 11u) | (b18 << 18u);
        uint32_t dW11 = (p11 ^ V4_X0_11) - p11;
        st_dW11 = dW11;
        uint32_t tgt = dW11 - r1_B1;
        uint32_t exp_f25 = ((b9 ^ 1u) << 10u) | ((b11 ^ 1u) << 12u) | ((b18 ^ 1u) << 20u);

        uint32_t u = 0u, alt = 0u, bit = 1u;
        for (uint32_t step = 0u; step < R40P_CAP_A1; step = step + 1u) {
            if (ep_a1_steps >= R40P_CAP_A1_EPOCH) { return 0u; }
            ep_a1_steps = ep_a1_steps + 1u;
            uint32_t uR   = u ^ V4_X0_12;
            uint32_t e8L  = r1_cE8L - u;
            uint32_t e8R  = r1_cE8R - uR;
            uint32_t a4L  = r1_cA4L - u;
            uint32_t a4R  = r1_cA4R - uR;
            uint32_t d1   = (r1_a65xR & a4R) - (r1_a65xL & a4L);
            uint32_t d2   = (r1_ne10R & e8R) - (r1_ne10L & e8L);
            uint32_t err0 = (d1 - d2) - tgt;
            uint32_t ok0  = ((~err0) & allow0) & bit;
            uint32_t ok1  = ((~(err0 ^ deriv1)) & allow1) & bit;
            uint32_t adv  = 0u;
            if ((ok0 | ok1) != 0u) {
                if (bit == 0x80000000u) {
                    for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                        uint32_t cand = u;
                        uint32_t okc  = ok0;
                        if (ch != 0u) { cand = u | bit; okc = ok1; }
                        if (okc != 0u) {
                            if (r40p_parity32(cand & 0x0cc00060u) == 1u) {
                                uint32_t f25_ok = 1u;
                                if (R40P_RELAX_F25 == 0u) {
                                    f25_ok = (uint32_t)(((r40p_s0(cand) ^ exp_f25) & 0x00101400u) == 0u);
                                }
                                if (f25_ok != 0u) {
                                    st_W12L = cand;
                                    st_E8L  = r1_cE8L - cand;
                                    st_E8R  = r1_cE8R - (cand ^ V4_X0_12);
                                    st_A4L  = r1_cA4L - cand;
                                    st_A4R  = r1_cA4R - (cand ^ V4_X0_12);
                                    if (r40p_rung2_solve(p11) != 0u) {
                                        return 1u;
                                    }
                                }
                            }
                        }
                    }
                } else {
                    if (ok0 != 0u) {
                        if (ok1 != 0u) { alt = alt | bit; }
                    } else {
                        u = u | bit;
                    }
                    bit = bit << 1u;
                    adv = 1u;
                }
            }
            if (adv == 0u) {
                if (alt == 0u) { break; }
                uint32_t msb = r40p_msb32(alt);
                uint32_t mlo = msb - 1u;
                alt = alt & mlo;
                u   = (u & mlo) | msb;
                bit = msb << 1u;
            }
        }
    }
    return 0u;
}

/* ============================================================================
 * RUNG 0 (A0): v5a Strict 32-Bit 64-Way W[14]_hi Exact Tree-Sharing Ladder
 *   Stage 0a-02    (bits  0..2 ): s6-shared, 64x amortized, max   7 <=   8
 *   Stage 0a-3_10  (bits  3..10): s6-split,  64x amortized, max 129 <= 130
 *   Stage 0a-11_15 (bits 11..15): ha=0..7,    8x amortized, max   9 <=  16
 *   Stage 0b-lo    (bits 16..19): s15/s17/b18, 8x amortized (w14_a)
 *   Stage 0b-hi    (bits 20..23): hb=0..7, s19/s21/b23 + 5 early s0(w13) checks
 *   Stage 0c       (bits 24..31): s26 in {0,1}, max 143 <= 256
 * ============================================================================ */
static inline __attribute__((always_inline)) uint32_t r40p_a0_err32_params(
    uint32_t u, uint32_t tgt,
    uint32_t cE9L, uint32_t cE9R, uint32_t cA5L, uint32_t cA5R,
    uint32_t a76xL, uint32_t a76xR
) {
    uint32_t uR  = u ^ V4_X0_13;
    uint32_t e9L = cE9L - u;
    uint32_t e9R = cE9R - uR;
    uint32_t a5L = cA5L - u;
    uint32_t a5R = cA5R - uR;
    uint32_t d1  = (a76xR & a5R) - (a76xL & a5L);
    uint32_t d2  = (r0_ne11R & e9R) - (r0_ne11L & e9L);
    return (d1 - d2) - tgt;
}

static inline __attribute__((always_inline)) uint32_t r40p_a0_err32(uint32_t u, uint32_t tgt) {
    return r40p_a0_err32_params(u, tgt, r0_cE9L, r0_cE9R, r0_cA5L, r0_cA5R, r0_a76xL, r0_a76xR);
}

/* Stage 0c (bits 24..31): single-eval err0^deriv32 DFS, branch s_26 in {0,1} (K = 1 call site!). */
__attribute__((noinline))
uint32_t r40p_rung0_stage2(uint32_t u_pre24, uint32_t p12_lo) {
    if (r40p_chunk_aborted != 0u) { return 0u; }
    if (chk_s2_calls >= R40P_CAP_S2_CALLS_CHUNK) { r40p_abort_chunk(); return 0u; }
    if (chk_s2_steps >= R40P_CAP_S2_CHUNK) { r40p_abort_chunk(); return 0u; }
    chk_s2_calls = chk_s2_calls + 1u;

    uint32_t pin13_val = st_pin13_val;
    uint32_t deriv32   = r0_a76xR ^ r0_a76xL ^ r0_ne11R ^ r0_ne11L;
    uint32_t allow0    = ~(V4_X0_13 & pin13_val);
    uint32_t allow1    = ~(V4_X0_13 & (~pin13_val));
    uint32_t s30       = ((u_pre24 >> 5u) ^ (u_pre24 >> 16u)) & 1u;

    for (uint32_t s26 = 0u; s26 < 2u; s26 = s26 + 1u) {
        if (r40p_chunk_aborted != 0u) { return 0u; }
        uint32_t p12  = p12_lo | (s26 << 26u) | (s30 << 30u);
        uint32_t dW12 = (p12 ^ V4_X0_12) - p12;
        uint32_t tgt  = dW12 - r0_B0;

        uint32_t u = u_pre24, alt = 0u, bit = 0x01000000u;
        for (uint32_t step = 0u; step < R40P_CAP_A0_S2; step = step + 1u) {
            if (chk_s2_steps >= R40P_CAP_S2_CHUNK) { r40p_abort_chunk(); return 0u; }
            chk_s2_steps = chk_s2_steps + 1u;
            uint32_t err0 = r40p_a0_err32(u, tgt);
            uint32_t ok0  = ((~err0) & allow0) & bit;
            uint32_t ok1  = ((~(err0 ^ deriv32)) & allow1) & bit;
            uint32_t adv  = 0u;
            if ((ok0 | ok1) != 0u) {
                if (bit == 0x80000000u) {
                    for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                        uint32_t cand = u;
                        uint32_t okc  = ok0;
                        if (ch != 0u) { cand = u | bit; okc = ok1; }
                        if (okc != 0u) {
                            uint32_t s0w13 = r40p_s0(cand);
                            uint32_t b6  = (p12 >> 6u)  & 1u;
                            uint32_t b15 = (p12 >> 15u) & 1u;
                            uint32_t b17 = (p12 >> 17u) & 1u;
                            uint32_t b19 = (p12 >> 19u) & 1u;
                            uint32_t b21 = (p12 >> 21u) & 1u;
                            uint32_t exp_s = ((b6 ^ 1u) << 2u) | ((b6 ^ 1u) << 3u) | ((b6 ^ 1u) << 5u)
                                           | ((b15 ^ 1u) << 16u) | ((b17 ^ 1u) << 17u)
                                           | ((b19 ^ 1u) << 19u) | ((b21 ^ 1u) << 21u)
                                           | ((s26 ^ 1u) << 26u) | (s30 << 30u);
                            if (((s0w13 ^ exp_s) & 0x442b002cu) == 0u) {
                                st_W13L = cand;
                                st_dW12 = dW12;
                                st_E9L  = r0_cE9L - cand;
                                st_E9R  = r0_cE9R - (cand ^ V4_X0_13);
                                st_A5L  = r0_cA5L - cand;
                                st_A5R  = r0_cA5R - (cand ^ V4_X0_13);
                                if (r40p_rung1_solve(p12) != 0u) {
                                    return 1u;
                                }
                            }
                        }
                    }
                } else {
                    if (ok0 != 0u) {
                        if (ok1 != 0u) { alt = alt | bit; }
                    } else {
                        u = u | bit;
                    }
                    bit = bit << 1u;
                    adv = 1u;
                }
            }
            if (adv == 0u) {
                if (alt == 0u) { break; }
                uint32_t msb = r40p_msb32(alt);
                uint32_t mlo = msb - 1u;
                alt = alt & mlo;
                u   = (u & mlo) | msb;
                bit = msb << 1u;
            }
        }
    }
    return 0u;
}

/* Stage 0b-hi (bits 20..23): expands the 8 upper B_hi vectors hb=(b21,b27,b28) (K = 1 call site!). */
__attribute__((noinline))
uint32_t r40p_rung0_s1_hi(
    uint32_t u_pre20, uint32_t s6, uint32_t s15, uint32_t s17,
    uint32_t w14_a, uint32_t p13_a
) {
    if (r40p_chunk_aborted != 0u) { return 0u; }
    if (chk_s1_hi_calls >= R40P_CAP_S1_HI_CALLS_CHUNK) { r40p_abort_chunk(); return 0u; }
    if (chk_s1_hi_steps >= R40P_CAP_S1_HI_CHUNK) { r40p_abort_chunk(); return 0u; }
    chk_s1_hi_calls = chk_s1_hi_calls + 1u;

    uint32_t p12_s6    = 0x00000014u;
    uint32_t dW12_base = 0x442a802cu;
    if (s6 != 0u) { p12_s6 = 0x00000040u; dW12_base = 0x442a7fd4u; }
    uint32_t dW12_17 = dW12_base;
    if (s15 != 0u) { dW12_17 = dW12_17 - 0x00010000u; }
    if (s17 != 0u) { dW12_17 = dW12_17 - 0x00040000u; }

    for (uint32_t hb = 0u; hb < 8u; hb = hb + 1u) {
        if (r40p_chunk_aborted != 0u) { return 0u; }
        uint32_t b21  = (hb >> 0u) & 1u;
        uint32_t b27  = (hb >> 1u) & 1u;
        uint32_t b28  = (hb >> 2u) & 1u;
        uint32_t w14L = w14_a ^ (b21 << 21u) ^ (b27 << 27u) ^ (b28 << 28u);
        uint32_t w14R = w14L ^ V4_X0_14;
        uint32_t p13  = p13_a ^ (b27 << 20u) ^ (b28 << 21u) ^ (b28 << 22u);

        st_W14L      = w14L;
        st_pin13_val = p13;
        st_dW13      = (p13 ^ V4_X0_13) - p13;
        st_E10L      = w15_cE10L - w14L;
        st_E10R      = w15_cE10R - w14R;
        st_A6L       = w15_cA6L  - w14L;
        st_A6R       = w15_cA6R  - w14R;
        r0_cE9L      = w15_bE9L - (w15_ne12L & st_E10L);
        r0_cE9R      = w15_bE9R - (w15_ne12R & st_E10R);
        r0_cA5L      = r0_cE9L + w15_bA5L + (w15_a87xL & st_A6L);
        r0_cA5R      = r0_cE9R + w15_bA5R + (w15_a87xR & st_A6R);
        r0_a76xL     = st_A7L ^ st_A6L;
        r0_a76xR     = st_A7R ^ st_A6R;
        r0_B0        = w15_bB0 + ((st_A7R & st_A6R) - (st_A7L & st_A6L))
                     - ((st_E11R & st_E10R) - (st_E11L & st_E10L)) + st_dW13;

        uint32_t deriv32 = r0_a76xR ^ r0_a76xL ^ r0_ne11R ^ r0_ne11L;
        uint32_t u_20    = u_pre20 | (p13 & 0x00700000u);
        uint32_t t17     = dW12_17 - r0_B0;

        for (uint32_t s19 = 0u; s19 < 2u; s19 = s19 + 1u) {
            if (r40p_chunk_aborted != 0u) { return 0u; }
            if (chk_s1_hi_steps >= R40P_CAP_S1_HI_CHUNK) { r40p_abort_chunk(); return 0u; }
            chk_s1_hi_steps = chk_s1_hi_steps + 1u;
            uint32_t t19 = t17;
            if (s19 != 0u) { t19 = t17 - 0x00100000u; }
            if ((r40p_a0_err32(u_20, t19) & 0x003fffffu) == 0u) {
                for (uint32_t s21 = 0u; s21 < 2u; s21 = s21 + 1u) {
                    if (r40p_chunk_aborted != 0u) { return 0u; }
                    if (chk_s1_hi_steps >= R40P_CAP_S1_HI_CHUNK) { r40p_abort_chunk(); return 0u; }
                    chk_s1_hi_steps = chk_s1_hi_steps + 1u;
                    uint32_t t21 = t19;
                    if (s21 != 0u) { t21 = t19 - 0x00400000u; }
                    uint32_t e22 = r40p_a0_err32(u_20, t21);
                    if ((e22 & 0x007fffffu) == 0u) {
                        uint32_t p12_lo = p12_s6 | (s15 << 15u) | (s17 << 17u) | (s19 << 19u) | (s21 << 21u);
                        uint32_t ok23_0 = (uint32_t)((e22 & 0x00800000u) == 0u);
                        uint32_t ok23_1 = (uint32_t)(((e22 ^ deriv32) & 0x00800000u) == 0u);
                        for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                            uint32_t cand = u_20;
                            uint32_t okc  = ok23_0;
                            if (ch != 0u) { cand = u_20 | 0x00800000u; okc = ok23_1; }
                            if (okc != 0u) {
                                uint32_t bad = r40p_parity32(cand & 0x00cc0006u) ^ 1u;
                                uint32_t s2  = ((cand >> 9u)  ^ (cand >> 20u) ^ (cand >> 5u))  & 1u;
                                uint32_t s3  = ((cand >> 10u) ^ (cand >> 21u) ^ (cand >> 6u))  & 1u;
                                uint32_t s5  = ((cand >> 12u) ^ (cand >> 23u) ^ (cand >> 8u))  & 1u;
                                uint32_t s16 = ((cand >> 23u) ^ (cand >> 2u)  ^ (cand >> 19u)) & 1u;
                                bad = bad | (s2  ^ (s6  ^ 1u));
                                bad = bad | (s3  ^ (s6  ^ 1u));
                                bad = bad | (s5  ^ (s6  ^ 1u));
                                bad = bad | (s16 ^ (s15 ^ 1u));
                                if (bad == 0u) {
                                    if (r40p_rung0_stage2(cand, p12_lo) != 0u) {
                                        return 1u;
                                    }
                                    if (r40p_chunk_aborted != 0u) { return 0u; }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    return 0u;
}

/* Stage 0b-lo (bits 16..19): 8x-shared across all 8 hb=(b21,b27,b28) (K = 1 call site!).
 * Uses strictly local cE9L_a..B0_a so r40p_rung0_s1_hi can never alias its state! */
__attribute__((noinline))
uint32_t r40p_rung0_s1_lo(uint32_t u_pre16, uint32_t s6, uint32_t ha, uint32_t p13_a) {
    if (r40p_chunk_aborted != 0u) { return 0u; }
    if (chk_s1_lo_calls >= R40P_CAP_S1_LO_CALLS_CHUNK) { r40p_abort_chunk(); return 0u; }
    if (chk_s1_lo_steps >= R40P_CAP_S1_LO_CHUNK) { r40p_abort_chunk(); return 0u; }
    chk_s1_lo_calls = chk_s1_lo_calls + 1u;

    uint32_t b18   = (ha >> 0u) & 1u;
    uint32_t b19   = (ha >> 1u) & 1u;
    uint32_t b29   = (ha >> 2u) & 1u;
    uint32_t w14_a = s0_w14_0 ^ (b18 << 18u) ^ (b19 << 19u) ^ ((0u - b29) & 0x60000000u);
    uint32_t w14R_a = w14_a ^ V4_X0_14;

    uint32_t e10L_a  = w15_cE10L - w14_a;
    uint32_t e10R_a  = w15_cE10R - w14R_a;
    uint32_t a6L_a   = w15_cA6L  - w14_a;
    uint32_t a6R_a   = w15_cA6R  - w14R_a;
    uint32_t cE9L_a  = w15_bE9L - (w15_ne12L & e10L_a);
    uint32_t cE9R_a  = w15_bE9R - (w15_ne12R & e10R_a);
    uint32_t cA5L_a  = cE9L_a + w15_bA5L + (w15_a87xL & a6L_a);
    uint32_t cA5R_a  = cE9R_a + w15_bA5R + (w15_a87xR & a6R_a);
    uint32_t a76xL_a = st_A7L ^ a6L_a;
    uint32_t a76xR_a = st_A7R ^ a6R_a;
    uint32_t dW13_a  = (p13_a ^ V4_X0_13) - p13_a;
    uint32_t B0_a    = w15_bB0 + ((st_A7R & a6R_a) - (st_A7L & a6L_a))
                     - ((st_E11R & e10R_a) - (st_E11L & e10L_a)) + dW13_a;

    uint32_t dW12_base = 0x442a802cu;
    if (s6 != 0u) { dW12_base = 0x442a7fd4u; }
    uint32_t tgt_base = dW12_base - B0_a;
    uint32_t deriv_a  = a76xR_a ^ a76xL_a ^ r0_ne11R ^ r0_ne11L;
    uint32_t u_fix    = u_pre16 | (p13_a & 0x000b0000u);

    for (uint32_t s15 = 0u; s15 < 2u; s15 = s15 + 1u) {
        if (r40p_chunk_aborted != 0u) { return 0u; }
        if (chk_s1_lo_steps >= R40P_CAP_S1_LO_CHUNK) { r40p_abort_chunk(); return 0u; }
        chk_s1_lo_steps = chk_s1_lo_steps + 1u;
        uint32_t t15 = tgt_base;
        if (s15 != 0u) { t15 = tgt_base - 0x00010000u; }
        uint32_t e16 = r40p_a0_err32_params(u_fix, t15, cE9L_a, cE9R_a, cA5L_a, cA5R_a, a76xL_a, a76xR_a);
        if ((e16 & 0x0003ffffu) == 0u) {
            for (uint32_t s17 = 0u; s17 < 2u; s17 = s17 + 1u) {
                if (r40p_chunk_aborted != 0u) { return 0u; }
                if (chk_s1_lo_steps >= R40P_CAP_S1_LO_CHUNK) { r40p_abort_chunk(); return 0u; }
                chk_s1_lo_steps = chk_s1_lo_steps + 1u;
                uint32_t t17 = t15;
                if (s17 != 0u) { t17 = t15 - 0x00040000u; }
                uint32_t e18_0 = r40p_a0_err32_params(u_fix, t17, cE9L_a, cE9R_a, cA5L_a, cA5R_a, a76xL_a, a76xR_a);
                for (uint32_t b18_u = 0u; b18_u < 2u; b18_u = b18_u + 1u) {
                    if (r40p_chunk_aborted != 0u) { return 0u; }
                    uint32_t u_18 = u_fix;
                    uint32_t ok19 = 0u;
                    if (b18_u == 0u) {
                        if ((e18_0 & 0x000fffffu) == 0u) { ok19 = 1u; }
                    } else {
                        if (((e18_0 ^ deriv_a) & 0x00040000u) == 0u) {
                            if (chk_s1_lo_steps >= R40P_CAP_S1_LO_CHUNK) { r40p_abort_chunk(); return 0u; }
                            chk_s1_lo_steps = chk_s1_lo_steps + 1u;
                            u_18 = u_fix | 0x00040000u;
                            uint32_t e18_1 = r40p_a0_err32_params(u_18, t17, cE9L_a, cE9R_a, cA5L_a, cA5R_a, a76xL_a, a76xR_a);
                            if ((e18_1 & 0x000fffffu) == 0u) { ok19 = 1u; }
                        }
                    }
                    if (ok19 != 0u) {
                        if (r40p_rung0_s1_hi(u_18, s6, s15, s17, w14_a, p13_a) != 0u) {
                            return 1u;
                        }
                        if (r40p_chunk_aborted != 0u) { return 0u; }
                    }
                }
            }
        }
    }
    return 0u;
}

/* Stage 0a-11_15 (bits 11..15): 8x-shared across hb for fixed ha=(b18,b19,b29) (K = 1 call site!).
 * Exact mod 2^18 invariance lets us reuse s0_cE9L_0..s0_b0_base_0 directly! Max tree 9 <= 16.
 * Deterministic chunk bound: total steps <= R40P_CAP_S0_11_15_CHUNK + R40P_CAP_A0_11_15. */
__attribute__((noinline))
uint32_t r40p_rung0_s0_11_15(uint32_t u_pre11, uint32_t s6, uint32_t ha) {
    if (r40p_chunk_aborted != 0u) { return 0u; }
    if (chk_s0_11_15_calls >= R40P_CAP_S0_11_15_CALLS_CHUNK) { r40p_abort_chunk(); return 0u; }
    if (chk_s0_11_15_steps >= R40P_CAP_S0_11_15_CHUNK) { r40p_abort_chunk(); return 0u; }
    chk_s0_11_15_calls = chk_s0_11_15_calls + 1u;

    uint32_t b18    = (ha >> 0u) & 1u;
    uint32_t b19    = (ha >> 1u) & 1u;
    uint32_t b29    = (ha >> 2u) & 1u;
    uint32_t dp13_a = ((b18 ^ b29) << 11u) | ((b19 ^ b29) << 12u)
                    | (b18 << 15u)         | (b19 << 16u);
    uint32_t p13_a  = s0_p13_0 ^ dp13_a;
    uint32_t dW13_a = (p13_a ^ V4_X0_13) - p13_a;
    uint32_t b0_a   = s0_b0_base_0 + dW13_a;
    uint32_t tg     = 0x442a802cu - b0_a;
    if (s6 != 0u) { tg = 0x442a7fd4u - b0_a; }

    uint32_t cEL    = s0_cE9L_0;
    uint32_t cER    = s0_cE9R_0;
    uint32_t cAL    = s0_cA5L_0;
    uint32_t cAR    = s0_cA5R_0;
    uint32_t axL    = s0_a76xL_0;
    uint32_t axR    = s0_a76xR_0;
    uint32_t neL    = r0_ne11L;
    uint32_t neR    = r0_ne11R;
    uint32_t deriv  = s0_deriv_0;
    uint32_t allow0 = ~(V4_X0_13 & p13_a);
    uint32_t allow1 = ~(V4_X0_13 & (~p13_a));

    uint32_t u = u_pre11, alt = 0u, bit = 0x00000800u; /* bits 11..15 */
    uint32_t step = 0u;
    for (step = 0u; step < R40P_CAP_A0_11_15; step = step + 1u) {
        uint32_t uR   = u ^ V4_X0_13;
        uint32_t e9L  = cEL - u;
        uint32_t e9R  = cER - uR;
        uint32_t a5L  = cAL - u;
        uint32_t a5R  = cAR - uR;
        uint32_t d1   = (axR & a5R) - (axL & a5L);
        uint32_t d2   = (neR & e9R) - (neL & e9L);
        uint32_t err0 = (d1 - d2) - tg;
        uint32_t ok0  = ((~err0) & allow0) & bit;
        uint32_t ok1  = ((~(err0 ^ deriv)) & allow1) & bit;

        uint32_t adv = 0u;
        if ((ok0 | ok1) != 0u) {
            if (bit == 0x00008000u) {
                /* Bit 15 is pinned in V4_X0_13 => at most one of ok0, ok1 is non-zero! */
                uint32_t leaf = u | ok1;
                if (r40p_rung0_s1_lo(leaf, s6, ha, p13_a) != 0u) { return 1u; }
                if (r40p_chunk_aborted != 0u) { return 0u; }
            } else {
                if (ok0 != 0u) {
                    if (ok1 != 0u) { alt = alt | bit; }
                } else {
                    u = u | bit;
                }
                bit = bit << 1u;
                adv = 1u;
            }
        }
        if (adv == 0u) {
            if (alt == 0u) { break; }
            uint32_t msb = r40p_msb32(alt);
            uint32_t mlo = msb - 1u;
            alt = alt & mlo;
            u   = (u & mlo) | msb;
            bit = msb << 1u;
        }
    }
    chk_s0_11_15_steps = chk_s0_11_15_steps + step + 1u;
    return 0u;
}

/* Stage 0a-3_10 (bits 3..10): 64x-shared across ALL 64 (ha, hb) (K = 1 call site!).
 * Exact max tree size 129 <= 130 => 0.0000 b truncation!
 * Deterministic chunk bound: total steps <= R40P_CAP_S0_3_10_CHUNK + R40P_CAP_A0_3_10. */
__attribute__((noinline))
uint32_t r40p_rung0_s0_3_10(uint32_t u_pre3, uint32_t s6) {
    if (r40p_chunk_aborted != 0u) { return 0u; }
    if (chk_s0_3_10_calls >= R40P_CAP_S0_3_10_CALLS_CHUNK) { r40p_abort_chunk(); return 0u; }
    if (chk_s0_3_10_steps >= R40P_CAP_S0_3_10_CHUNK) { r40p_abort_chunk(); return 0u; }
    chk_s0_3_10_calls = chk_s0_3_10_calls + 1u;

    uint32_t cEL    = s0_cE9L_0;
    uint32_t cER    = s0_cE9R_0;
    uint32_t cAL    = s0_cA5L_0;
    uint32_t cAR    = s0_cA5R_0;
    uint32_t axL    = s0_a76xL_0;
    uint32_t axR    = s0_a76xR_0;
    uint32_t neL    = r0_ne11L;
    uint32_t neR    = r0_ne11R;
    uint32_t deriv  = s0_deriv_0;
    uint32_t allow0 = ~(0x00000010u & s0_p13_0);
    uint32_t allow1 = ~(0x00000010u & (~s0_p13_0));
    uint32_t tg     = 0x442a802cu - s0_b0_0;
    if (s6 != 0u) { tg = 0x442a7fd4u - s0_b0_0; }

    uint32_t u = u_pre3, alt = 0u, bit = 0x00000008u; /* bits 3..10 */
    uint32_t step = 0u;
    for (step = 0u; step < R40P_CAP_A0_3_10; step = step + 1u) {
        uint32_t uR   = u ^ 0x00000010u; /* V4_X0_13 & 0x7ff == 0x10 (bit 4 only!) */
        uint32_t e9L  = cEL - u;
        uint32_t e9R  = cER - uR;
        uint32_t a5L  = cAL - u;
        uint32_t a5R  = cAR - uR;
        uint32_t d1   = (axR & a5R) - (axL & a5L);
        uint32_t d2   = (neR & e9R) - (neL & e9L);
        uint32_t err0 = (d1 - d2) - tg;
        uint32_t ok0  = ((~err0) & allow0) & bit;
        uint32_t ok1  = ((~(err0 ^ deriv)) & allow1) & bit;

        uint32_t adv = 0u;
        if ((ok0 | ok1) != 0u) {
            if (bit == 0x00000400u) {
                for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                    uint32_t u11 = u;
                    uint32_t okc = ok0;
                    if (ch != 0u) { u11 = u | 0x00000400u; okc = ok1; }
                    if (okc != 0u) {
                        for (uint32_t ha = 0u; ha < 8u; ha = ha + 1u) {
                            if (r40p_rung0_s0_11_15(u11, s6, ha) != 0u) { return 1u; }
                            if (r40p_chunk_aborted != 0u) { return 0u; }
                        }
                    }
                }
            } else {
                if (ok0 != 0u) {
                    if (ok1 != 0u) { alt = alt | bit; }
                } else {
                    u = u | bit;
                }
                bit = bit << 1u;
                adv = 1u;
            }
        }
        if (adv == 0u) {
            if (alt == 0u) { break; }
            uint32_t msb = r40p_msb32(alt);
            uint32_t mlo = msb - 1u;
            alt = alt & mlo;
            u   = (u & mlo) | msb;
            bit = msb << 1u;
        }
    }
    chk_s0_3_10_steps = chk_s0_3_10_steps + step + 1u;
    return 0u;
}

/* Full 32-bit W[14]_0 prologue + s6-shared Stage 0a-02 (bits 0..2), 64x-shared across B_hi!
 * Exact max tree size 7 <= 8 => 0.0000 b truncation!
 * Deterministic chunk bound: total steps <= R40P_CAP_S0_02_CHUNK + R40P_CAP_A0_02. */
__attribute__((noinline))
uint32_t r40p_rung0_solve(uint32_t w14_0) {
    if (r40p_chunk_aborted != 0u) { return 0u; }
    if (chk_s0_02_steps >= R40P_CAP_S0_02_CHUNK) { r40p_abort_chunk(); return 0u; }

    s0_w14_0 = w14_0;
    uint32_t w14R_0 = w14_0 ^ V4_X0_14;
    uint32_t s14_0  = r40p_s0(w14_0);
    uint32_t p13_0  = ((1u ^ ((s14_0 >> 8u)  & 1u)) << 4u)
                    | ((1u ^ ((s14_0 >> 11u) & 1u)) << 11u)
                    | ((1u ^ ((s14_0 >> 12u) & 1u)) << 12u)
                    | ((1u ^ ((s14_0 >> 15u) & 1u)) << 15u)
                    | ((1u ^ ((s14_0 >> 16u) & 1u)) << 16u)
                    | ((1u ^ ((s14_0 >> 17u) & 1u)) << 17u)
                    | ((1u ^ ((s14_0 >> 19u) & 1u)) << 19u)
                    | ((1u ^ ((s14_0 >> 20u) & 1u)) << 20u)
                    | (((s14_0 >> 21u) & 1u) << 21u)
                    | ((1u ^ ((s14_0 >> 21u) & 1u)) << 22u)
                    | ((1u ^ ((s14_0 >> 29u) & 1u)) << 28u);
    s0_p13_0 = p13_0;
    uint32_t dW13_0 = (p13_0 ^ V4_X0_13) - p13_0;

    uint32_t e10L_0 = w15_cE10L - w14_0;
    uint32_t e10R_0 = w15_cE10R - w14R_0;
    uint32_t a6L_0  = w15_cA6L  - w14_0;
    uint32_t a6R_0  = w15_cA6R  - w14R_0;
    uint32_t cEL    = w15_bE9L - (w15_ne12L & e10L_0);
    uint32_t cER    = w15_bE9R - (w15_ne12R & e10R_0);
    uint32_t cAL    = cEL + w15_bA5L + (w15_a87xL & a6L_0);
    uint32_t cAR    = cER + w15_bA5R + (w15_a87xR & a6R_0);
    uint32_t axL    = st_A7L ^ a6L_0;
    uint32_t axR    = st_A7R ^ a6R_0;
    uint32_t neL    = r0_ne11L;
    uint32_t neR    = r0_ne11R;
    uint32_t b0_bs  = w15_bB0 + ((st_A7R & a6R_0) - (st_A7L & a6L_0))
                    - ((st_E11R & e10R_0) - (st_E11L & e10L_0));
    uint32_t b0_0   = b0_bs + dW13_0;
    uint32_t deriv  = axR ^ axL ^ neR ^ neL;

    s0_cE9L_0    = cEL;
    s0_cE9R_0    = cER;
    s0_cA5L_0    = cAL;
    s0_cA5R_0    = cAR;
    s0_a76xL_0   = axL;
    s0_a76xR_0   = axR;
    s0_b0_base_0 = b0_bs;
    s0_b0_0      = b0_0;
    s0_deriv_0   = deriv;

    /* 0x442a802c == 0x442a7fd4 (mod 8) & V4_X0_13 & 7 == 0 => s6-shared bits 0..2! */
    uint32_t tg0 = 0x442a802cu - b0_0;
    uint32_t u = 0u, alt = 0u, bit = 1u;
    uint32_t step = 0u;
    for (step = 0u; step < R40P_CAP_A0_02; step = step + 1u) {
        uint32_t e9L  = cEL - u;
        uint32_t e9R  = cER - u;
        uint32_t a5L  = cAL - u;
        uint32_t a5R  = cAR - u;
        uint32_t d1   = (axR & a5R) - (axL & a5L);
        uint32_t d2   = (neR & e9R) - (neL & e9L);
        uint32_t err0 = (d1 - d2) - tg0;
        uint32_t ok0  = (~err0) & bit;
        uint32_t ok1  = (~(err0 ^ deriv)) & bit;

        uint32_t adv = 0u;
        if ((ok0 | ok1) != 0u) {
            if (bit == 0x00000004u) {
                for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                    uint32_t u3  = u;
                    uint32_t okc = ok0;
                    if (ch != 0u) { u3 = u | 0x00000004u; okc = ok1; }
                    if (okc != 0u) {
                        for (uint32_t s6 = 0u; s6 < 2u; s6 = s6 + 1u) {
                            if (r40p_rung0_s0_3_10(u3, s6) != 0u) { return 1u; }
                            if (r40p_chunk_aborted != 0u) { return 0u; }
                        }
                    }
                }
            } else {
                if (ok0 != 0u) {
                    if (ok1 != 0u) { alt = alt | bit; }
                } else {
                    u = u | bit;
                }
                bit = bit << 1u;
                adv = 1u;
            }
        }
        if (adv == 0u) {
            if (alt == 0u) { break; }
            uint32_t at  = alt | (alt >> 1u);
            uint32_t msb = at - (at >> 1u);
            uint32_t mlo = msb - 1u;
            alt = alt & mlo;
            u   = (u & mlo) | msb;
            bit = msb << 1u;
        }
    }
    chk_s0_02_steps = chk_s0_02_steps + step + 1u;
    return 0u;
}

/* Top-level bounded R=40 v5a Phase-1 entry point (3-word epochs + strict 32-bit chunk/epoch caps).
 * Returns 1 iff a verified S_8 core with n45 >= R40P_MIN_N45 & F_6 guard is stored in r40p_out_*. */
__attribute__((noinline))
uint32_t r40_p1_find_core(void) {
    independent_uniform_random256(r40p_rnd);
    r40p_cc_k0 = r40p_rnd[0]; r40p_cc_k1 = r40p_rnd[1];
    r40p_cc_k2 = r40p_rnd[2]; r40p_cc_k3 = r40p_rnd[3];
    r40p_cc_k4 = r40p_rnd[4]; r40p_cc_k5 = r40p_rnd[5];
    r40p_cc_k6 = r40p_rnd[6]; r40p_cc_k7 = r40p_rnd[7];
    r40p_cc_c0 = 0u; r40p_cc_c1 = 0u; r40p_cc_c2 = 0u; r40p_cc_c3 = 0u;
    r40p_out_valid = 0u;

    for (uint32_t e2 = 0u; e2 < R40P_E2_MAX; e2 = e2 + 1u) {
        for (uint32_t e1 = 0u; e1 < R40P_E1_MAX; e1 = e1 + 1u) {
            for (uint32_t e0 = 0u; e0 < R40P_E0_MAX; e0 = e0 + 1u) {
                ep_a1_calls = 0u; ep_a1_steps = 0u;
                ep_a2_calls = 0u; ep_a2_steps = 0u;
                ep_a3_calls = 0u; ep_a3_steps = 0u;
                ep_a4_calls = 0u; ep_a4_steps = 0u;
                ep_a5_calls = 0u; ep_a5_steps = 0u;
                ep_a6_calls = 0u;

                for (uint32_t ck = 0u; ck < R40P_CHUNKS_PER_EPOCH; ck = ck + 1u) {
                    r40p_chunk_aborted = 0u;
                    chk_s0_02_steps    = 0u;
                    chk_s0_3_10_calls  = 0u; chk_s0_3_10_steps  = 0u;
                    chk_s0_11_15_calls = 0u; chk_s0_11_15_steps = 0u;
                    chk_s1_lo_calls    = 0u; chk_s1_lo_steps    = 0u;
                    chk_s1_hi_calls    = 0u; chk_s1_hi_steps    = 0u;
                    chk_s2_calls       = 0u; chk_s2_steps       = 0u;

                    for (uint32_t os = 0u; os < R40P_OUTER_PER_CHUNK; os = os + 1u) {
                        if (r40p_chunk_aborted != 0u) { break; }
                        /* One 20-round ChaCha20 block supplies all 13 words for 1 outer block (256 W[14])! */
                        r40p_chacha20_block();
                        r40p_sample_s16_r1l0();
                        /* Pin W15[10]=1 (0.000 b) => s0(W16)[10]=0 => W16[13]==W16[17] on 100% of cores! */
                        uint32_t w15 = r40p_ks8 | 0x00000400u;
                        r40p_prepare_w15(w15);

                        for (uint32_t il = 0u; il < R40P_W14_LO_STEPS; il = il + 1u) {
                            if (r40p_chunk_aborted != 0u) { break; }
                            uint32_t raw_w14 = r40p_ks9;
                            if (il == 1u)      { raw_w14 = r40p_ks10; }
                            else if (il == 2u) { raw_w14 = r40p_ks11; }
                            else if (il == 3u) { raw_w14 = r40p_ks12; }
                            uint32_t w14_0 = r40p_build_w14_s0(w15_s0W15, raw_w14);
                            if (r40p_rung0_solve(w14_0) != 0u) {
                                return 1u;
                            }
                        }
                    }
                }
            }
        }
    }
    return r40p_out_valid;
}

/* ============================================================================
 * HOST-ONLY SMOKE TEST & EXACT 64-WAY B_hi + PLANTED UNMODIFIED-40R VERIFIER
 * (Never compiled into freestanding .o or zam_lint .i!)
 * ============================================================================ */
#ifdef R40_P1_SMOKE_TEST
#include <stdio.h>

void independent_uniform_random256(uint32_t out[8]) {
    out[0] = 0x42690001u; out[1] = 0x69420002u; out[2] = 0x42690003u; out[3] = 0x69420004u;
    out[4] = 0x42690005u; out[5] = 0x69420006u; out[6] = 0x42690007u; out[7] = 0x69420008u;
}

static uint32_t sm_pred_a0(uint32_t u, uint32_t mask, uint32_t tgt) {
    return (uint32_t)((r40p_a0_err32(u, tgt) & mask) == 0u);
}

static uint32_t sm_build_w14(uint32_t w15, uint32_t free_raw) {
    return r40p_build_w14_s0(r40p_s0(w15), free_raw);
}

static uint32_t sm_p13_from_w14(uint32_t w14L) {
    uint32_t s14 = r40p_s0(w14L);
    return ((1u ^ ((s14 >> 8u)  & 1u)) << 4u)
         | ((1u ^ ((s14 >> 11u) & 1u)) << 11u)
         | ((1u ^ ((s14 >> 12u) & 1u)) << 12u)
         | ((1u ^ ((s14 >> 15u) & 1u)) << 15u)
         | ((1u ^ ((s14 >> 16u) & 1u)) << 16u)
         | ((1u ^ ((s14 >> 17u) & 1u)) << 17u)
         | ((1u ^ ((s14 >> 19u) & 1u)) << 19u)
         | ((1u ^ ((s14 >> 20u) & 1u)) << 20u)
         | (((s14 >> 21u) & 1u) << 21u)
         | ((1u ^ ((s14 >> 21u) & 1u)) << 22u)
         | ((1u ^ ((s14 >> 29u) & 1u)) << 28u);
}

static const uint32_t SM_K40[40] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
};

static void sm_step_fwd(uint32_t s[8], uint32_t w, uint32_t r) {
    uint32_t t1 = s[7] + r40p_S1(s[4]) + r40p_ch(s[4], s[5], s[6]) + SM_K40[r] + w;
    uint32_t t2 = r40p_S0(s[0]) + r40p_maj(s[0], s[1], s[2]);
    s[7] = s[6]; s[6] = s[5]; s[5] = s[4]; s[4] = s[3] + t1;
    s[3] = s[2]; s[2] = s[1]; s[1] = s[0]; s[0] = t1 + t2;
}

static uint32_t sm_verify_w14_all17(uint32_t w15, uint32_t w14) {
    static const uint32_t s14_m[12] = {
        0x03c18000u,0xe0c00001u,0x0000a000u,0x00014000u,0x00028000u,0x04408080u,
        0x04809900u,0x0500aa00u,0x0600cc00u,0x8000c018u,0x0000c000u,0x00c00000u
    };
    for (int i = 0; i < 12; i = i + 1) {
        if (r40p_parity32(w14 & s14_m[i]) != 1u) { return 0u; }
    }
    uint32_t s0w15 = r40p_s0(w15);
    if ((((s0w15 >> 14u) ^ (w14 >> 15u)) & 1u) != 1u) { return 0u; }
    if ((((s0w15 >> 22u) ^ (w14 >> 23u)) & 1u) != 1u) { return 0u; }
    if ((((s0w15 >> 24u) ^ (w14 >> 24u)) & 1u) != 1u) { return 0u; }
    uint32_t s1w14 = r40p_s1(w14);
    if (((s1w14 >> 27u) & 1u) != 0u) { return 0u; }
    if ((((s1w14 >> 3u) ^ (s1w14 >> 6u)) & 1u) != 1u) { return 0u; }
    return 1u;
}

static uint32_t sm_prng_idx = 16u;
static uint32_t sm_next32(void) {
    if (sm_prng_idx >= 16u) {
        r40p_chacha20_block();
        sm_prng_idx = 0u;
    }
    uint32_t v = r40p_ks0;
    if (sm_prng_idx == 1u)  { v = r40p_ks1; }
    else if (sm_prng_idx == 2u)  { v = r40p_ks2; }
    else if (sm_prng_idx == 3u)  { v = r40p_ks3; }
    else if (sm_prng_idx == 4u)  { v = r40p_ks4; }
    else if (sm_prng_idx == 5u)  { v = r40p_ks5; }
    else if (sm_prng_idx == 6u)  { v = r40p_ks6; }
    else if (sm_prng_idx == 7u)  { v = r40p_ks7; }
    else if (sm_prng_idx == 8u)  { v = r40p_ks8; }
    else if (sm_prng_idx == 9u)  { v = r40p_ks9; }
    else if (sm_prng_idx == 10u) { v = r40p_ks10; }
    else if (sm_prng_idx == 11u) { v = r40p_ks11; }
    else if (sm_prng_idx == 12u) { v = r40p_ks12; }
    else if (sm_prng_idx == 13u) { v = r40p_ks13; }
    else if (sm_prng_idx == 14u) { v = r40p_ks14; }
    else if (sm_prng_idx == 15u) { v = r40p_ks15; }
    sm_prng_idx = sm_prng_idx + 1u;
    return v;
}

int main(void) {
    r40p_cc_k0 = 0x42690001u; r40p_cc_k1 = 0x69420002u; r40p_cc_k2 = 0x42690003u; r40p_cc_k3 = 0x69420004u;
    r40p_cc_k4 = 0x42690005u; r40p_cc_k5 = 0x69420006u; r40p_cc_k6 = 0x42690007u; r40p_cc_k7 = 0x69420008u;
    r40p_cc_c0 = 0u; r40p_cc_c1 = 0u; r40p_cc_c2 = 0u; r40p_cc_c3 = 0u;

    /* 1. Verify 64-way B_hi nullspace + exact p13 XOR-delta formula across 256 x 64 = 16,384 words! */
    int ok_bhi_17 = 0, ok_bhi_p13 = 0, ok_bhi_uniq = 1;
    for (int t = 0; t < 256; t = t + 1) {
        uint32_t w15   = sm_next32() | 0x00000400u;
        uint32_t w14_0 = sm_build_w14(w15, sm_next32());
        uint32_t p13_0 = sm_p13_from_w14(w14_0);
        uint32_t seen[64];
        int idx = 0;
        for (uint32_t ha = 0u; ha < 8u; ha = ha + 1u) {
            uint32_t b18 = (ha >> 0u) & 1u, b19 = (ha >> 1u) & 1u, b29 = (ha >> 2u) & 1u;
            uint32_t w14_a  = w14_0 ^ (b18 << 18u) ^ (b19 << 19u) ^ ((0u - b29) & 0x60000000u);
            uint32_t dp13_a = ((b18 ^ b29) << 11u) | ((b19 ^ b29) << 12u) | (b18 << 15u) | (b19 << 16u);
            uint32_t p13_a  = p13_0 ^ dp13_a;
            for (uint32_t hb = 0u; hb < 8u; hb = hb + 1u) {
                uint32_t b21 = (hb >> 0u) & 1u, b27 = (hb >> 1u) & 1u, b28 = (hb >> 2u) & 1u;
                uint32_t w14 = w14_a ^ (b21 << 21u) ^ (b27 << 27u) ^ (b28 << 28u);
                uint32_t p13_fast = p13_a ^ (b27 << 20u) ^ (b28 << 21u) ^ (b28 << 22u);
                uint32_t p13_ref  = sm_p13_from_w14(w14);
                if (sm_verify_w14_all17(w15, w14) != 0u) { ok_bhi_17 = ok_bhi_17 + 1; }
                if (p13_fast == p13_ref) { ok_bhi_p13 = ok_bhi_p13 + 1; }
                for (int j = 0; j < idx; j = j + 1) {
                    if (seen[j] == w14) { ok_bhi_uniq = 0; }
                }
                seen[idx] = w14;
                idx = idx + 1;
            }
        }
    }

    /* 2. Exact bit-for-bit full 24-bit leaf-set equivalence:
     *    v5a 64-way shared (0..2 -> 3..10 -> 11..15 -> s1_lo -> s1_hi)
     *    vs 64 independent brute-force full-word A0 solvers across 16 random (S_16, W[15], w14_0)! */
    int ok_v5a_eq = 0;
    for (int t = 0; t < 16; t = t + 1) {
        r40p_chacha20_block();
        r40p_sample_s16_r1l0();
        uint32_t w15   = r40p_ks8 | 0x00000400u;
        r40p_prepare_w15(w15);
        uint32_t w14_0 = r40p_build_w14_s0(w15_s0W15, r40p_ks9);

        /* Reference: 64 independent full-word A0 bits 0..23 scans */
        uint32_t ref_cnt = 0u, ref_xor = 0u;
        uint32_t p13_0 = sm_p13_from_w14(w14_0);
        for (uint32_t ha = 0u; ha < 8u; ha = ha + 1u) {
            uint32_t b18 = ha & 1u, b19 = (ha >> 1u) & 1u, b29 = (ha >> 2u) & 1u;
            uint32_t w14_a = w14_0 ^ (b18 << 18u) ^ (b19 << 19u) ^ ((0u - b29) & 0x60000000u);
            for (uint32_t hb = 0u; hb < 8u; hb = hb + 1u) {
                uint32_t b21 = hb & 1u, b27 = (hb >> 1u) & 1u, b28 = (hb >> 2u) & 1u;
                uint32_t w14L = w14_a ^ (b21 << 21u) ^ (b27 << 27u) ^ (b28 << 28u);
                uint32_t w14R = w14L ^ V4_X0_14;
                uint32_t p13  = sm_p13_from_w14(w14L);
                uint32_t dW13 = (p13 ^ V4_X0_13) - p13;
                uint32_t e10L = w15_cE10L - w14L, e10R = w15_cE10R - w14R;
                uint32_t a6L  = w15_cA6L  - w14L, a6R  = w15_cA6R  - w14R;
                r0_cE9L  = w15_bE9L - (w15_ne12L & e10L);
                r0_cE9R  = w15_bE9R - (w15_ne12R & e10R);
                r0_cA5L  = r0_cE9L + w15_bA5L + (w15_a87xL & a6L);
                r0_cA5R  = r0_cE9R + w15_bA5R + (w15_a87xR & a6R);
                r0_a76xL = st_A7L ^ a6L;
                r0_a76xR = st_A7R ^ a6R;
                r0_B0    = w15_bB0 + ((st_A7R & a6R) - (st_A7L & a6L))
                         - ((st_E11R & e10R) - (st_E11L & e10L)) + dW13;

                for (uint32_t s6 = 0u; s6 < 2u; s6 = s6 + 1u) {
                    uint32_t dW12_base = (s6 == 0u) ? 0x442a802cu : 0x442a7fd4u;
                    uint32_t p12_s6    = (s6 == 0u) ? 0x00000014u : 0x00000040u;
                    uint32_t tgt0 = dW12_base - r0_B0;
                    uint32_t u = 0u, alt = 0u, bit = 1u;
                    for (uint32_t step = 0u; step < 65536u; step = step + 1u) {
                        uint32_t low = bit - 1u, mask = bit | low, u0 = u & low, u1 = u0 | bit;
                        uint32_t ok0 = 0u, ok1 = 0u;
                        if ((V4_X0_13 & bit) == 0u) {
                            ok0 = sm_pred_a0(u0, mask, tgt0);
                            ok1 = sm_pred_a0(u1, mask, tgt0);
                        } else if ((p13 & bit) == 0u) {
                            ok0 = sm_pred_a0(u0, mask, tgt0);
                        } else {
                            ok1 = sm_pred_a0(u1, mask, tgt0);
                        }
                        uint32_t adv = 0u;
                        if ((ok0 | ok1) != 0u) {
                            if (bit == 0x8000u) {
                                uint32_t leaf = (ok1 != 0u) ? u1 : u0;
                                uint32_t ufix = leaf | (p13 & 0x007b0000u);
                                for (uint32_t s15 = 0u; s15 < 2u; s15 = s15 + 1u) {
                                    uint32_t t15 = tgt0 - (s15 << 16u);
                                    if ((r40p_a0_err32(ufix, t15) & 0x0003ffffu) == 0u) {
                                        for (uint32_t s17 = 0u; s17 < 2u; s17 = s17 + 1u) {
                                            uint32_t t17 = t15 - (s17 << 18u);
                                            for (uint32_t b18u = 0u; b18u < 2u; b18u = b18u + 1u) {
                                                uint32_t u18 = ufix | (b18u << 18u);
                                                if ((r40p_a0_err32(u18, t17) & 0x000fffffu) == 0u) {
                                                    for (uint32_t s19 = 0u; s19 < 2u; s19 = s19 + 1u) {
                                                        uint32_t t19 = t17 - (s19 << 20u);
                                                        if ((r40p_a0_err32(u18, t19) & 0x003fffffu) == 0u) {
                                                            for (uint32_t s21 = 0u; s21 < 2u; s21 = s21 + 1u) {
                                                                uint32_t t21 = t19 - (s21 << 22u);
                                                                for (uint32_t b23 = 0u; b23 < 2u; b23 = b23 + 1u) {
                                                                    uint32_t cand = u18 | (b23 << 23u);
                                                                    if ((r40p_a0_err32(cand, t21) & 0x00ffffffu) == 0u) {
                                                                        uint32_t p12_lo = p12_s6 | (s15 << 15u) | (s17 << 17u) | (s19 << 19u) | (s21 << 21u);
                                                                        ref_cnt = ref_cnt + 1u;
                                                                        ref_xor = ref_xor ^ cand ^ (p12_lo * 0x9e3779b1u) ^ ((ha * 8u + hb) * 0x85ebca6bu);
                                                                    }
                                                                }
                                                            }
                                                        }
                                                    }
                                                }
                                            }
                                        }
                                    }
                                }
                            } else {
                                if (ok0 != 0u) { u = u0; if (ok1 != 0u) { alt = alt | bit; } }
                                else { u = u1; }
                                bit = bit << 1u; adv = 1u;
                            }
                        }
                        if (adv == 0u) {
                            if (alt == 0u) { break; }
                            uint32_t msb = r40p_msb32(alt), mlo = msb - 1u;
                            alt = alt & mlo; u = (u & mlo) | msb; bit = msb << 1u;
                        }
                    }
                }
            }
        }

        /* v5a 64-way shared mirror using exact v5a stages 0..2 -> 3..10 -> 11..15 -> s1_lo -> s1_hi! */
        uint32_t v5_cnt = 0u, v5_xor = 0u;
        {
            uint32_t w14R_0 = w14_0 ^ V4_X0_14;
            uint32_t dW13_0 = (p13_0 ^ V4_X0_13) - p13_0;
            uint32_t e10L_0 = w15_cE10L - w14_0, e10R_0 = w15_cE10R - w14R_0;
            uint32_t a6L_0  = w15_cA6L  - w14_0, a6R_0  = w15_cA6R  - w14R_0;
            uint32_t cEL = w15_bE9L - (w15_ne12L & e10L_0), cER = w15_bE9R - (w15_ne12R & e10R_0);
            uint32_t cAL = cEL + w15_bA5L + (w15_a87xL & a6L_0), cAR = cER + w15_bA5R + (w15_a87xR & a6R_0);
            uint32_t axL = st_A7L ^ a6L_0, axR = st_A7R ^ a6R_0;
            uint32_t b0_bs = w15_bB0 + ((st_A7R & a6R_0) - (st_A7L & a6L_0)) - ((st_E11R & e10R_0) - (st_E11L & e10L_0));
            uint32_t b0_0  = b0_bs + dW13_0;
            uint32_t deriv = axR ^ axL ^ r0_ne11R ^ r0_ne11L;
            uint32_t tg0   = 0x442a802cu - b0_0;

            uint32_t u02 = 0u, alt02 = 0u, bit02 = 1u;
            for (uint32_t s02 = 0u; s02 < R40P_CAP_A0_02; s02 = s02 + 1u) {
                uint32_t err0 = r40p_a0_err32_params(u02, tg0, cEL, cER, cAL, cAR, axL, axR);
                uint32_t k0 = (~err0) & bit02, k1 = (~(err0 ^ deriv)) & bit02;
                uint32_t adv02 = 0u;
                if ((k0 | k1) != 0u) {
                    if (bit02 == 4u) {
                        for (uint32_t ch02 = 0u; ch02 < 2u; ch02 = ch02 + 1u) {
                            uint32_t u3 = (ch02 == 0u) ? u02 : (u02 | 4u);
                            uint32_t ok3 = (ch02 == 0u) ? k0 : k1;
                            if (ok3 != 0u) {
                                for (uint32_t s6 = 0u; s6 < 2u; s6 = s6 + 1u) {
                                    uint32_t tg3 = ((s6 == 0u) ? 0x442a802cu : 0x442a7fd4u) - b0_0;
                                    uint32_t a0_3 = ~(0x10u & p13_0), a1_3 = ~(0x10u & (~p13_0));
                                    uint32_t u310 = u3, alt310 = 0u, bit310 = 8u;
                                    for (uint32_t s310 = 0u; s310 < R40P_CAP_A0_3_10; s310 = s310 + 1u) {
                                        uint32_t e310 = r40p_a0_err32_params(u310, tg3, cEL, cER, cAL, cAR, axL, axR);
                                        uint32_t k03 = ((~e310) & a0_3) & bit310;
                                        uint32_t k13 = ((~(e310 ^ deriv)) & a1_3) & bit310;
                                        uint32_t adv3 = 0u;
                                        if ((k03 | k13) != 0u) {
                                            if (bit310 == 0x400u) {
                                                for (uint32_t ch3 = 0u; ch3 < 2u; ch3 = ch3 + 1u) {
                                                    uint32_t u11 = (ch3 == 0u) ? u310 : (u310 | 0x400u);
                                                    uint32_t ok11 = (ch3 == 0u) ? k03 : k13;
                                                    if (ok11 != 0u) {
                                                        for (uint32_t ha = 0u; ha < 8u; ha = ha + 1u) {
                                                            uint32_t b18 = ha & 1u, b19 = (ha >> 1u) & 1u, b29 = (ha >> 2u) & 1u;
                                                            uint32_t dp13_a = ((b18 ^ b29) << 11u) | ((b19 ^ b29) << 12u) | (b18 << 15u) | (b19 << 16u);
                                                            uint32_t p13_a = p13_0 ^ dp13_a;
                                                            uint32_t dW13_a = (p13_a ^ V4_X0_13) - p13_a;
                                                            uint32_t tg11 = ((s6 == 0u) ? 0x442a802cu : 0x442a7fd4u) - (b0_bs + dW13_a);
                                                            uint32_t a0_11 = ~(V4_X0_13 & p13_a), a1_11 = ~(V4_X0_13 & (~p13_a));
                                                            uint32_t u1115 = u11, alt1115 = 0u, bit1115 = 0x800u;
                                                            for (uint32_t s1115 = 0u; s1115 < R40P_CAP_A0_11_15; s1115 = s1115 + 1u) {
                                                                uint32_t e11 = r40p_a0_err32_params(u1115, tg11, cEL, cER, cAL, cAR, axL, axR);
                                                                uint32_t k011 = ((~e11) & a0_11) & bit1115;
                                                                uint32_t k111 = ((~(e11 ^ deriv)) & a1_11) & bit1115;
                                                                uint32_t adv11 = 0u;
                                                                if ((k011 | k111) != 0u) {
                                                                    if (bit1115 == 0x8000u) {
                                                                        uint32_t leaf16 = u1115 | k111;
                                                                        uint32_t w14_a = w14_0 ^ (b18 << 18u) ^ (b19 << 19u) ^ ((0u - b29) & 0x60000000u);
                                                                        uint32_t w14R_a = w14_a ^ V4_X0_14;
                                                                        uint32_t e10La = w15_cE10L - w14_a, e10Ra = w15_cE10R - w14R_a;
                                                                        uint32_t a6La = w15_cA6L - w14_a, a6Ra = w15_cA6R - w14R_a;
                                                                        uint32_t cELa = w15_bE9L - (w15_ne12L & e10La), cERa = w15_bE9R - (w15_ne12R & e10Ra);
                                                                        uint32_t cALa = cELa + w15_bA5L + (w15_a87xL & a6La), cARa = cERa + w15_bA5R + (w15_a87xR & a6Ra);
                                                                        uint32_t axLa = st_A7L ^ a6La, axRa = st_A7R ^ a6Ra;
                                                                        uint32_t B0_a = w15_bB0 + ((st_A7R & a6Ra) - (st_A7L & a6La)) - ((st_E11R & e10Ra) - (st_E11L & e10La)) + dW13_a;
                                                                        uint32_t da = axRa ^ axLa ^ r0_ne11R ^ r0_ne11L;
                                                                        uint32_t dW12_b = (s6 == 0u) ? 0x442a802cu : 0x442a7fd4u;
                                                                        uint32_t p12_s6 = (s6 == 0u) ? 0x00000014u : 0x00000040u;
                                                                        uint32_t ufix = leaf16 | (p13_a & 0x000b0000u);
                                                                        for (uint32_t s15 = 0u; s15 < 2u; s15 = s15 + 1u) {
                                                                            uint32_t t15 = (dW12_b - B0_a) - (s15 << 16u);
                                                                            if ((r40p_a0_err32_params(ufix, t15, cELa, cERa, cALa, cARa, axLa, axRa) & 0x0003ffffu) == 0u) {
                                                                                for (uint32_t s17 = 0u; s17 < 2u; s17 = s17 + 1u) {
                                                                                    uint32_t t17a = t15 - (s17 << 18u);
                                                                                    uint32_t e18_0 = r40p_a0_err32_params(ufix, t17a, cELa, cERa, cALa, cARa, axLa, axRa);
                                                                                    for (uint32_t b18u = 0u; b18u < 2u; b18u = b18u + 1u) {
                                                                                        uint32_t u18 = ufix | (b18u << 18u);
                                                                                        uint32_t ok19 = 0u;
                                                                                        if (b18u == 0u) { if ((e18_0 & 0x000fffffu) == 0u) { ok19 = 1u; } }
                                                                                        else if (((e18_0 ^ da) & 0x00040000u) == 0u) {
                                                                                            if ((r40p_a0_err32_params(u18, t17a, cELa, cERa, cALa, cARa, axLa, axRa) & 0x000fffffu) == 0u) { ok19 = 1u; }
                                                                                        }
                                                                                        if (ok19 != 0u) {
                                                                                            for (uint32_t hb = 0u; hb < 8u; hb = hb + 1u) {
                                                                                                uint32_t b21 = hb & 1u, b27 = (hb >> 1u) & 1u, b28 = (hb >> 2u) & 1u;
                                                                                                uint32_t w14L = w14_a ^ (b21 << 21u) ^ (b27 << 27u) ^ (b28 << 28u);
                                                                                                uint32_t w14R = w14L ^ V4_X0_14;
                                                                                                uint32_t p13 = p13_a ^ (b27 << 20u) ^ (b28 << 21u) ^ (b28 << 22u);
                                                                                                uint32_t dW13 = (p13 ^ V4_X0_13) - p13;
                                                                                                uint32_t e10Lb = w15_cE10L - w14L, e10Rb = w15_cE10R - w14R;
                                                                                                uint32_t a6Lb = w15_cA6L - w14L, a6Rb = w15_cA6R - w14R;
                                                                                                r0_cE9L = w15_bE9L - (w15_ne12L & e10Lb); r0_cE9R = w15_bE9R - (w15_ne12R & e10Rb);
                                                                                                r0_cA5L = r0_cE9L + w15_bA5L + (w15_a87xL & a6Lb); r0_cA5R = r0_cE9R + w15_bA5R + (w15_a87xR & a6Rb);
                                                                                                r0_a76xL = st_A7L ^ a6Lb; r0_a76xR = st_A7R ^ a6Rb;
                                                                                                r0_B0 = w15_bB0 + ((st_A7R & a6Rb) - (st_A7L & a6Lb)) - ((st_E11R & e10Rb) - (st_E11L & e10Lb)) + dW13;
                                                                                                uint32_t d32 = r0_a76xR ^ r0_a76xL ^ r0_ne11R ^ r0_ne11L;
                                                                                                uint32_t u20 = u18 | (p13 & 0x00700000u);
                                                                                                uint32_t t17b = (dW12_b - (s15 << 16u) - (s17 << 18u)) - r0_B0;
                                                                                                for (uint32_t s19 = 0u; s19 < 2u; s19 = s19 + 1u) {
                                                                                                    uint32_t t19 = t17b - (s19 << 20u);
                                                                                                    if ((r40p_a0_err32(u20, t19) & 0x003fffffu) == 0u) {
                                                                                                        for (uint32_t s21 = 0u; s21 < 2u; s21 = s21 + 1u) {
                                                                                                            uint32_t t21 = t19 - (s21 << 22u);
                                                                                                            uint32_t e22 = r40p_a0_err32(u20, t21);
                                                                                                            if ((e22 & 0x007fffffu) == 0u) {
                                                                                                                uint32_t p12_lo = p12_s6 | (s15 << 15u) | (s17 << 17u) | (s19 << 19u) | (s21 << 21u);
                                                                                                                if ((e22 & 0x00800000u) == 0u) {
                                                                                                                    v5_cnt = v5_cnt + 1u;
                                                                                                                    v5_xor = v5_xor ^ u20 ^ (p12_lo * 0x9e3779b1u) ^ ((ha * 8u + hb) * 0x85ebca6bu);
                                                                                                                }
                                                                                                                if (((e22 ^ d32) & 0x00800000u) == 0u) {
                                                                                                                    uint32_t c2 = u20 | 0x00800000u;
                                                                                                                    v5_cnt = v5_cnt + 1u;
                                                                                                                    v5_xor = v5_xor ^ c2 ^ (p12_lo * 0x9e3779b1u) ^ ((ha * 8u + hb) * 0x85ebca6bu);
                                                                                                                }
                                                                                                            }
                                                                                                        }
                                                                                                    }
                                                                                                }
                                                                                            }
                                                                                        }
                                                                                    }
                                                                                }
                                                                            }
                                                                        }
                                                                    } else {
                                                                        if (k011 != 0u) { if (k111 != 0u) { alt1115 = alt1115 | bit1115; } }
                                                                        else { u1115 = u1115 | bit1115; }
                                                                        bit1115 = bit1115 << 1u; adv11 = 1u;
                                                                    }
                                                                }
                                                                if (adv11 == 0u) {
                                                                    if (alt1115 == 0u) { break; }
                                                                    uint32_t msb = r40p_msb32(alt1115), mlo = msb - 1u;
                                                                    alt1115 = alt1115 & mlo; u1115 = (u1115 & mlo) | msb; bit1115 = msb << 1u;
                                                                }
                                                            }
                                                        }
                                                    }
                                                }
                                            } else {
                                                if (k03 != 0u) { if (k13 != 0u) { alt310 = alt310 | bit310; } }
                                                else { u310 = u310 | bit310; }
                                                bit310 = bit310 << 1u; adv3 = 1u;
                                            }
                                        }
                                        if (adv3 == 0u) {
                                            if (alt310 == 0u) { break; }
                                            uint32_t msb = r40p_msb32(alt310), mlo = msb - 1u;
                                            alt310 = alt310 & mlo; u310 = (u310 & mlo) | msb; bit310 = msb << 1u;
                                        }
                                    }
                                }
                            }
                        }
                    } else {
                        if (k0 != 0u) { if (k1 != 0u) { alt02 = alt02 | bit02; } }
                        else { u02 = u02 | bit02; }
                        bit02 = bit02 << 1u; adv02 = 1u;
                    }
                }
                if (adv02 == 0u) {
                    if (alt02 == 0u) { break; }
                    uint32_t at = alt02 | (alt02 >> 1u), msb = at - (at >> 1u), mlo = msb - 1u;
                    alt02 = alt02 & mlo; u02 = (u02 & mlo) | msb; bit02 = msb << 1u;
                }
            }
        }
        if (ref_cnt == v5_cnt && ref_xor == v5_xor) { ok_v5a_eq = ok_v5a_eq + 1; }
    }

    /* 3. Planted unmodified-40R round-trip check across A0..A5 + A6 + bounded r40_p1_find_core! */
    int ok_plant = 0, bad_mut = 0;
    for (int t = 0; t < 64; t = t + 1) {
        uint32_t s4[8], wL[16], wR[16];
        for (int j = 0; j < 8; j = j + 1)  { s4[j] = sm_next32(); }
        for (int j = 0; j < 16; j = j + 1) { wL[j] = sm_next32(); }
        wR[8]  = wL[8]  ^ V4_X0_8;  wR[9]  = wL[9]  ^ V4_X0_9;
        wR[10] = wL[10] ^ V4_X0_10; wR[11] = wL[11] ^ V4_X0_11;
        wR[12] = wL[12] ^ V4_X0_12; wR[13] = wL[13] ^ V4_X0_13;
        wR[14] = wL[14] ^ V4_X0_14; wR[15] = wL[15] ^ V4_X0_15;
        wR[4]  = wL[4]  - (wR[13] - wL[13]);
        wR[5]  = wL[5];
        wR[6]  = wL[6]  - (wR[15] - wL[15]);
        wR[7]  = wL[7];

        uint32_t stL[8], stR[8], s8L[8], s8R[8];
        for (int j = 0; j < 8; j = j + 1) { stL[j] = s4[j]; stR[j] = s4[j]; }
        for (uint32_t r = 4u; r < 16u; r = r + 1u) {
            sm_step_fwd(stL, wL[r], r);
            sm_step_fwd(stR, wR[r], r);
            if (r == 7u) {
                for (int j = 0; j < 8; j = j + 1) { s8L[j] = stL[j]; s8R[j] = stR[j]; }
            }
        }
        st_A15L = stL[0]; st_A14L = stL[1]; st_A13L = stL[2]; st_A12L = stL[3];
        st_E15L = stL[4]; st_E14L = stL[5]; st_E13L = stL[6]; st_E12L = stL[7];
        st_A15R = stR[0]; st_A14R = stR[1]; st_A13R = stR[2]; st_A12R = stR[3];
        st_E15R = stR[4]; st_E14R = stR[5]; st_E13R = stR[6]; st_E12R = stR[7];
        r40p_prepare_w15(wL[15]);
        st_E10L = w15_cE10L - wL[14]; st_E10R = w15_cE10R - wR[14];
        st_A6L  = w15_cA6L  - wL[14]; st_A6R  = w15_cA6R  - wR[14];
        r0_cE9L = w15_bE9L - (w15_ne12L & st_E10L); r0_cE9R = w15_bE9R - (w15_ne12R & st_E10R);
        r0_cA5L = r0_cE9L + w15_bA5L + (w15_a87xL & st_A6L); r0_cA5R = r0_cE9R + w15_bA5R + (w15_a87xR & st_A6R);
        r0_a76xL = st_A7L ^ st_A6L; r0_a76xR = st_A7R ^ st_A6R;
        uint32_t d13 = wR[13] - wL[13], d12 = wR[12] - wL[12];
        r0_B0 = w15_bB0 + ((st_A7R & st_A6R) - (st_A7L & st_A6L)) - ((st_E11R & st_E10R) - (st_E11L & st_E10L)) + d13;
        uint32_t p0 = sm_pred_a0(wL[13], 0xffffffffu, d12 - r0_B0);

        uint32_t t_ch6 = (s8R[5] - s8L[5]) - (r40p_S1(s8R[6]) - r40p_S1(s8L[6])) + (wR[15] - wL[15]);
        uint32_t t_ch5 = (s8R[6] - s8L[6]) - (r40p_S1(s8R[7]) - r40p_S1(s8L[7]));
        uint64_t n45   = r40p_rung6_count_ch45(s8L[6], s8R[6], s8L[7], s8R[7], t_ch6, t_ch5);
        if (p0 != 0u && n45 >= 1ULL) { ok_plant = ok_plant + 1; }
        if (sm_pred_a0(wL[13], 0xffffffffu, (d12 - r0_B0) ^ 1u) != 0u) { bad_mut = bad_mut + 1; }
    }

    uint32_t f6_e5L = 0x42694268u, f6_e5R = f6_e5L;
    uint32_t f6_e4L = 0x69426942u, f6_e4R = f6_e4L ^ 0x00000005u;
    uint64_t f6_n45 = r40p_rung6_count_ch45(f6_e5L, f6_e5R, f6_e4L, f6_e4R, 0u, 0u);
    uint32_t f6_w15 = 0x42694269u;
    uint32_t f6_w14 = sm_build_w14(f6_w15, 0x69426942u);
    uint32_t f6_dW6 = 0u - ((f6_w15 ^ V4_X0_15) - f6_w15);
    uint32_t f6_tF6 = 0u - ((f6_w14 ^ V4_X0_14) - f6_w14);
    uint32_t f6_ok  = r40p_rung6_guard_f6(f6_e5L, f6_e5R, f6_e4L, f6_e4R, 0u, 0u, 0x12345678u, f6_dW6, f6_tF6);
    uint32_t found  = r40_p1_find_core();

    printf("R40_P1_V5A_SMOKE bhi_17=%d/16384 bhi_p13=%d/16384 uniq=%d eq_v5a_24b=%d/16 planted=%d/64 bad_mut=%d f6=%u(n45=%llu) found=%u s0_02=%u s0_3_10=%u s0_11_15=%u s1_lo=%u s1_hi=%u s2=%u\n",
           ok_bhi_17, ok_bhi_p13, ok_bhi_uniq, ok_v5a_eq, ok_plant, bad_mut,
           f6_ok, (unsigned long long)f6_n45, found,
           chk_s0_02_steps, chk_s0_3_10_steps, chk_s0_11_15_steps, chk_s1_lo_steps, chk_s1_hi_steps, chk_s2_steps);
    if (ok_bhi_17 != 16384 || ok_bhi_p13 != 16384 || ok_bhi_uniq != 1 || ok_v5a_eq != 16 || ok_plant != 64 || bad_mut != 0 || f6_n45 != (1ULL << 62u) || f6_ok != 1u) {
        return 1;
    }
    return 0;
}
#endif /* R40_P1_SMOKE_TEST */
```

### Source: `r40_bridge_dynamic.c` (`847fdc76f3084c08097962c48677081ec8a7df46350e5c153b998ef449c65b55`)
```c
/*
 * r40_bridge_dynamic.c -- Self-contained, zero-advice (B_pre=0, advice=0), ZAM-clean freestanding C99
 * runtime-parameterized Phase-2 S_8 bridge for sha256-r40 (D_40=60,998, N_40=69,058, M=1).
 * 100% strict 32-bit/64-bit promoted width (zero uint8_t/uint16_t arithmetic).
 *
 * Reads Phase 1's verified M=1 core directly from r40p_out_* scalar registers (r40_p1_ladder_v5a.c).
 *
 * ZAM and freestanding hygiene:
 *   - Only external symbol (besides r40_p1_ladder_v5a.c): independent_uniform_random256.
 *   - Zero runtime-indexed array accesses, zero arrows, zero unary dereferences (zero '*'),
 *     zero variable shifts, zero ternaries, zero && / ||, zero continue, zero ++ / --,
 *     zero VLAs, zero heap.
 *
 * Combined freestanding compile & link:
 *   gcc -std=c99 -ffreestanding -fno-builtin -Os -Wall -Wextra -Werror -fstack-usage \
 *       -I. -c r40_p1_ladder_v5a.c -o r40_p1_ladder_v5a.o
 *   gcc -std=c99 -ffreestanding -fno-builtin -Os -Wall -Wextra -Werror -fstack-usage \
 *       -I. -c r40_bridge_dynamic.c -o r40_bridge_dynamic.o
 *   ld -r r40_p1_ladder_v5a.o r40_bridge_dynamic.o -o r40_twophase_v5a.o
 */

#include <stdint.h>
#ifdef R40D_SMOKE_TEST
#define R40D_E2       1ULL
#define R40D_E1       1ULL
#define R40D_E0       1ULL
#define R40D_BATCHES  4u
#define R40D_COLD_CAP 256u
#else
#include "r40_twophase_limits.h"
#endif

/* Standard FIPS-180-4 IV words 0..7 */
#define R40D_IV0 0x6a09e667u
#define R40D_IV1 0xbb67ae85u
#define R40D_IV2 0x3c6ef372u
#define R40D_IV3 0xa54ff53au
#define R40D_IV4 0x510e527fu
#define R40D_IV5 0x9b05688cu
#define R40D_IV6 0x1f83d9abu
#define R40D_IV7 0x5be0cd19u

/* Standard FIPS-180-4 round constants K0..K39 */
#define R40D_K0  0x428a2f98u
#define R40D_K1  0x71374491u
#define R40D_K2  0xb5c0fbcfu
#define R40D_K3  0xe9b5dba5u
#define R40D_K4  0x3956c25bu
#define R40D_K5  0x59f111f1u
#define R40D_K6  0x923f82a4u
#define R40D_K7  0xab1c5ed5u
#define R40D_K8  0xd807aa98u
#define R40D_K9  0x12835b01u
#define R40D_K10 0x243185beu
#define R40D_K11 0x550c7dc3u
#define R40D_K12 0x72be5d74u
#define R40D_K13 0x80deb1feu
#define R40D_K14 0x9bdc06a7u
#define R40D_K15 0xc19bf174u
#define R40D_K16 0xe49b69c1u
#define R40D_K17 0xefbe4786u
#define R40D_K18 0x0fc19dc6u
#define R40D_K19 0x240ca1ccu
#define R40D_K20 0x2de92c6fu
#define R40D_K21 0x4a7484aau
#define R40D_K22 0x5cb0a9dcu
#define R40D_K23 0x76f988dau
#define R40D_K24 0x983e5152u
#define R40D_K25 0xa831c66du
#define R40D_K26 0xb00327c8u
#define R40D_K27 0xbf597fc7u
#define R40D_K28 0xc6e00bf3u
#define R40D_K29 0xd5a79147u
#define R40D_K30 0x06ca6351u
#define R40D_K31 0x14292967u
#define R40D_K32 0x27b70a85u
#define R40D_K33 0x2e1b2138u
#define R40D_K34 0x4d2c6dfcu
#define R40D_K35 0x53380d13u
#define R40D_K36 0x650a7354u
#define R40D_K37 0x766a0abbu
#define R40D_K38 0x81c2c92eu
#define R40D_K39 0x92722c85u

/* Fixed v4_d7z_sib public trail constants */
#define R40D_DW5   0u
#define R40D_DW7   0u
#define R40D_DW16  0x10000000u
#define R40D_TF5   0u
#define R40D_TF7   0u

/* Yukon external random-oracle hook */
extern void independent_uniform_random256(uint32_t out[8]);

/* Phase-1 entry point and M=1 scalar core output interface */
#include "r40_p1_iface.h"

static inline __attribute__((always_inline)) uint32_t r40d_s0(uint32_t x) {
    return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u);
}
static inline __attribute__((always_inline)) uint32_t r40d_s1(uint32_t x) {
    return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u);
}
static inline __attribute__((always_inline)) uint32_t r40d_S0(uint32_t x) {
    return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u));
}
static inline __attribute__((always_inline)) uint32_t r40d_S1(uint32_t x) {
    return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u));
}
static inline __attribute__((always_inline)) uint32_t r40d_ch(uint32_t e, uint32_t f, uint32_t g) {
    return (e & f) ^ ((~e) & g);
}
static inline __attribute__((always_inline)) uint32_t r40d_maj(uint32_t a, uint32_t b, uint32_t c) {
    return (a & b) ^ ((a ^ b) & c);
}

/* File-scope scalar registers (zero arrays, zero pointers, zero heap). */
static uint32_t r40d_rnd[8];
static uint32_t r40d_b0_0,  r40d_b0_1,  r40d_b0_2,  r40d_b0_3;
static uint32_t r40d_b0_4,  r40d_b0_5,  r40d_b0_6,  r40d_b0_7;
static uint32_t r40d_b0_8,  r40d_b0_9,  r40d_b0_10, r40d_b0_11;
static uint32_t r40d_b0_12, r40d_b0_13, r40d_b0_14, r40d_b0_15;

static uint32_t r40d_s15_0, r40d_s15_1, r40d_s15_2, r40d_s15_3;
static uint32_t r40d_s15_4, r40d_s15_5, r40d_s15_6, r40d_s15_7;

static uint32_t r40d_cv1_0, r40d_cv1_1, r40d_cv1_2, r40d_cv1_3;
static uint32_t r40d_cv1_4, r40d_cv1_5, r40d_cv1_6, r40d_cv1_7;

static uint32_t r40d_b1L_0,  r40d_b1L_1,  r40d_b1L_2,  r40d_b1L_3;
static uint32_t r40d_b1L_4,  r40d_b1L_5,  r40d_b1L_6,  r40d_b1L_7;
static uint32_t r40d_b1L_8,  r40d_b1L_9,  r40d_b1L_10, r40d_b1L_11;
static uint32_t r40d_b1L_12, r40d_b1L_13, r40d_b1L_14, r40d_b1L_15;

static uint32_t r40d_b1R_0,  r40d_b1R_1,  r40d_b1R_2,  r40d_b1R_3;
static uint32_t r40d_b1R_4,  r40d_b1R_5,  r40d_b1R_6,  r40d_b1R_7;
static uint32_t r40d_b1R_8,  r40d_b1R_9,  r40d_b1R_10, r40d_b1R_11;
static uint32_t r40d_b1R_12, r40d_b1R_13, r40d_b1R_14, r40d_b1R_15;

static uint32_t r40d_c_cv0, r40d_c_cv1, r40d_c_cv2, r40d_c_cv3;
static uint32_t r40d_c_cv4, r40d_c_cv5, r40d_c_cv6, r40d_c_cv7;
static uint32_t r40d_c_w0,  r40d_c_w1,  r40d_c_w2,  r40d_c_w3;
static uint32_t r40d_c_w4,  r40d_c_w5,  r40d_c_w6,  r40d_c_w7;
static uint32_t r40d_c_w8,  r40d_c_w9,  r40d_c_w10, r40d_c_w11;
static uint32_t r40d_c_w12, r40d_c_w13, r40d_c_w14, r40d_c_w15;
static uint32_t r40d_c_out0, r40d_c_out1, r40d_c_out2, r40d_c_out3;
static uint32_t r40d_c_out4, r40d_c_out5, r40d_c_out6, r40d_c_out7;

static uint32_t r40d_iw0, r40d_iw1, r40d_iw2, r40d_iw3;
static uint32_t r40d_iw4, r40d_iw5, r40d_iw6, r40d_iw7;

/* Runtime core-derived hot-filter scalar registers (written once by r40d_init_from_p1). */
static uint32_t r40d_hot_a1, r40d_hot_a0, r40d_hot_c_e3, r40d_hot_c_e2_iv1, r40d_hot_c_w6;
static uint32_t r40d_hot_t4, r40d_hot_t5, r40d_hot_t6, r40d_hot_dW6;
static uint32_t r40d_hot_e4L, r40d_hot_e4R, r40d_hot_e5L, r40d_hot_e5R;

/* Epoch-invariant schedule & round-15 hoisted registers (written once per 2^32 epoch). */
static uint32_t whd_a15, whd_b15, whd_c15, whd_d15, whd_e15, whd_f15, whd_g15;
static uint32_t whd_t1_15, whd_t2_15;
static uint32_t whd_w16, whd_w18, whd_w20;
static uint32_t whd_p17, whd_p19, whd_p21, whd_p22, whd_p23, whd_p24, whd_p25;
static uint32_t whd_p26, whd_p27, whd_p28, whd_p29, whd_p30;

/* Derive the 13 hot-filter scalars ONCE from Phase-1's runtime r40p_out_* registers. */
__attribute__((noinline))
void r40d_init_from_p1(void) {
    uint32_t a7L = r40p_out_st8L_0, a6L = r40p_out_st8L_1, a5L = r40p_out_st8L_2, a4L = r40p_out_st8L_3;
    uint32_t e7L = r40p_out_st8L_4, e6L = r40p_out_st8L_5, e5L = r40p_out_st8L_6, e4L = r40p_out_st8L_7;
    uint32_t e5R = r40p_out_st8R_6, e4R = r40p_out_st8R_7;

    uint32_t a3 = e7L - a7L + r40d_S0(a6L) + r40d_maj(a6L, a5L, a4L);
    uint32_t a2 = e6L - a6L + r40d_S0(a5L) + r40d_maj(a5L, a4L, a3);
    uint32_t a1 = e5L - a5L + r40d_S0(a4L) + r40d_maj(a4L, a3, a2);
    uint32_t a0 = e4L - a4L + r40d_S0(a3)  + r40d_maj(a3, a2, a1);

    r40d_hot_a1       = a1;
    r40d_hot_a0       = a0;
    r40d_hot_c_e3     = a3 - r40d_S0(a2) - r40d_maj(a2, a1, a0);
    r40d_hot_c_e2_iv1 = R40D_IV1 + a2 - r40d_S0(a1);
    r40d_hot_c_w6     = e6L - a2 - r40d_S1(e5L) - R40D_K6;
    r40d_hot_t4       = (e5R - e5L) - (r40d_S1(e4R) - r40d_S1(e4L)) - R40D_DW5;
    r40d_hot_t5       = (r40p_out_st8R_5 - e6L) - (r40d_S1(e5R) - r40d_S1(e5L)) - r40p_out_dW6;
    r40d_hot_t6       = r40p_out_tF6;
    r40d_hot_dW6      = r40p_out_dW6;
    r40d_hot_e4L      = e4L;
    r40d_hot_e4R      = e4R;
    r40d_hot_e5L      = e5L;
    r40d_hot_e5R      = e5R;
}

/* Epoch-invariant B_0 schedule hoisting (once per 2^32 epoch). */
__attribute__((noinline))
void r40d_bridge_hot_expand_s(
    uint32_t w0, uint32_t w1, uint32_t w2, uint32_t w3,
    uint32_t w4, uint32_t w5, uint32_t w6, uint32_t w7,
    uint32_t w8, uint32_t w9, uint32_t w10, uint32_t w11,
    uint32_t w12, uint32_t w13, uint32_t w14,
    uint32_t s0, uint32_t s1, uint32_t s2, uint32_t s3,
    uint32_t s4, uint32_t s5, uint32_t s6, uint32_t s7
) {
    whd_a15 = s0; whd_b15 = s1; whd_c15 = s2; whd_d15 = s3;
    whd_e15 = s4; whd_f15 = s5; whd_g15 = s6;
    whd_t1_15 = s7 + r40d_S1(whd_e15) + r40d_ch(whd_e15, whd_f15, whd_g15) + R40D_K15;
    whd_t2_15 = r40d_S0(whd_a15) + r40d_maj(whd_a15, whd_b15, whd_c15);

    uint32_t w16 = w0 + r40d_s0(w1) + w9 + r40d_s1(w14);
    uint32_t w18 = w2 + r40d_s0(w3) + w11 + r40d_s1(w16);
    uint32_t w20 = w4 + r40d_s0(w5) + w13 + r40d_s1(w18);
    whd_w16 = w16; whd_w18 = w18; whd_w20 = w20;
    whd_p17 = w1 + r40d_s0(w2) + w10;
    whd_p19 = w3 + r40d_s0(w4) + w12;
    whd_p21 = w5 + r40d_s0(w6) + w14;
    whd_p22 = w6 + r40d_s0(w7) + r40d_s1(w20);
    whd_p23 = w7 + r40d_s0(w8) + w16;
    whd_p24 = w8 + r40d_s0(w9);
    whd_p25 = w9 + r40d_s0(w10) + w18;
    whd_p26 = w10 + r40d_s0(w11);
    whd_p27 = w11 + r40d_s0(w12) + w20;
    whd_p28 = w12 + r40d_s0(w13);
    whd_p29 = w13 + r40d_s0(w14);
    whd_p30 = w14;
}

#define R40D_HSTEP(KVAL, WVAL) \
    t1 = h + r40d_S1(e) + r40d_ch(e, f, g) + (KVAL) + (WVAL); \
    t2 = r40d_S0(a) + r40d_maj(a, b, c); \
    h = g; g = f; f = e; e = d + t1; \
    d = c; c = b; b = a; a = t1 + t2

/* Straight-line 1-lane runtime-parameterized hot evaluator (zero ternaries, zero arrays).
 * Returns 1u iff Ch5 & Ch6 & F6 hold for B_0 word 15 = w15, else 0u. */
__attribute__((noinline))
uint32_t r40d_word_hot_eval1(uint32_t w15) {
    uint32_t w16 = whd_w16;
    uint32_t w17 = whd_p17 + r40d_s1(w15);
    uint32_t w18 = whd_w18;
    uint32_t w19 = whd_p19 + r40d_s1(w17);
    uint32_t w20 = whd_w20;
    uint32_t w21 = whd_p21 + r40d_s1(w19);
    uint32_t w22 = whd_p22 + w15;
    uint32_t w23 = whd_p23 + r40d_s1(w21);
    uint32_t w24 = whd_p24 + w17 + r40d_s1(w22);
    uint32_t w25 = whd_p25 + r40d_s1(w23);
    uint32_t w26 = whd_p26 + w19 + r40d_s1(w24);
    uint32_t w27 = whd_p27 + r40d_s1(w25);
    uint32_t w28 = whd_p28 + w21 + r40d_s1(w26);
    uint32_t w29 = whd_p29 + w22 + r40d_s1(w27);
    uint32_t w30 = whd_p30 + r40d_s0(w15) + w23 + r40d_s1(w28);
    uint32_t w31 = w15 + r40d_s0(w16) + w24 + r40d_s1(w29);
    uint32_t w32 = w16 + r40d_s0(w17) + w25 + r40d_s1(w30);
    uint32_t w33 = w17 + r40d_s0(w18) + w26 + r40d_s1(w31);
    uint32_t w34 = w18 + r40d_s0(w19) + w27 + r40d_s1(w32);
    uint32_t w35 = w19 + r40d_s0(w20) + w28 + r40d_s1(w33);
    uint32_t w36 = w20 + r40d_s0(w21) + w29 + r40d_s1(w34);
    uint32_t w37 = w21 + r40d_s0(w22) + w30 + r40d_s1(w35);
    uint32_t w38 = w22 + r40d_s0(w23) + w31 + r40d_s1(w36);
    uint32_t w39 = w23 + r40d_s0(w24) + w32 + r40d_s1(w37);

    uint32_t a = whd_a15, b = whd_b15, c = whd_c15, d = whd_d15;
    uint32_t e = whd_e15, f = whd_f15, g = whd_g15, h = 0u;
    uint32_t t1, t2;

    t1 = whd_t1_15 + w15;
    h = g; g = f; f = e; e = d + t1;
    d = c; c = b; b = a; a = t1 + whd_t2_15;

    R40D_HSTEP(R40D_K16, w16); R40D_HSTEP(R40D_K17, w17); R40D_HSTEP(R40D_K18, w18);
    R40D_HSTEP(R40D_K19, w19); R40D_HSTEP(R40D_K20, w20); R40D_HSTEP(R40D_K21, w21);
    R40D_HSTEP(R40D_K22, w22); R40D_HSTEP(R40D_K23, w23); R40D_HSTEP(R40D_K24, w24);
    R40D_HSTEP(R40D_K25, w25); R40D_HSTEP(R40D_K26, w26); R40D_HSTEP(R40D_K27, w27);
    R40D_HSTEP(R40D_K28, w28); R40D_HSTEP(R40D_K29, w29); R40D_HSTEP(R40D_K30, w30);
    R40D_HSTEP(R40D_K31, w31); R40D_HSTEP(R40D_K32, w32); R40D_HSTEP(R40D_K33, w33);
    R40D_HSTEP(R40D_K34, w34); R40D_HSTEP(R40D_K35, w35); R40D_HSTEP(R40D_K36, w36);
    R40D_HSTEP(R40D_K37, w37); R40D_HSTEP(R40D_K38, w38);
    /* r = 39 folds IV[0] and omits unused e40 */
    t1 = h + r40d_S1(e) + r40d_ch(e, f, g) + (R40D_K39 + R40D_IV0) + w39;
    t2 = r40d_S0(a) + r40d_maj(a, b, c);
    b = a; a = t1 + t2;

    uint32_t E3   = a + r40d_hot_c_e3;
    uint32_t E2   = b + r40d_hot_c_e2_iv1 - r40d_maj(r40d_hot_a1, r40d_hot_a0, a);
    uint32_t ch4L = r40d_ch(r40d_hot_e4L, E3, E2);
    uint32_t ch4R = r40d_ch(r40d_hot_e4R, E3, E2);
    uint32_t d4   = (ch4R - ch4L) - r40d_hot_t4;
    uint32_t ch5L = r40d_ch(r40d_hot_e5L, r40d_hot_e4L, E3);
    uint32_t ch5R = r40d_ch(r40d_hot_e5R, r40d_hot_e4R, E3);
    uint32_t d5   = (ch5R - ch5L) - r40d_hot_t5;
    uint32_t w6L  = r40d_hot_c_w6 - E2 - ch5L;
    uint32_t w6R  = w6L + r40d_hot_dW6;
    uint32_t d6   = (r40d_s0(w6R) - r40d_s0(w6L)) - r40d_hot_t6;
    return (uint32_t)((d4 | d5 | d6) == 0u);
}

#define R40D_C_STEP(KVAL, WVAL) \
    t1 = h + r40d_S1(e) + r40d_ch(e, f, g) + (KVAL) + (WVAL); \
    t2 = r40d_S0(a) + r40d_maj(a, b, c); \
    h = g; g = f; f = e; e = d + t1; \
    d = c; c = b; b = a; a = t1 + t2

#define R40D_C_EXSTEP(KVAL, W0, W1, W9, W14) \
    W0 = (W0) + r40d_s0(W1) + (W9) + r40d_s1(W14); \
    R40D_C_STEP(KVAL, W0)

/* Fully unrolled scalar 40-round FIPS-180-4 compression function. */
__attribute__((noinline))
void r40d_compress40_s(void) {
    uint32_t w0  = r40d_c_w0,  w1  = r40d_c_w1,  w2  = r40d_c_w2,  w3  = r40d_c_w3;
    uint32_t w4  = r40d_c_w4,  w5  = r40d_c_w5,  w6  = r40d_c_w6,  w7  = r40d_c_w7;
    uint32_t w8  = r40d_c_w8,  w9  = r40d_c_w9,  w10 = r40d_c_w10, w11 = r40d_c_w11;
    uint32_t w12 = r40d_c_w12, w13 = r40d_c_w13, w14 = r40d_c_w14, w15 = r40d_c_w15;
    uint32_t a = r40d_c_cv0, b = r40d_c_cv1, c = r40d_c_cv2, d = r40d_c_cv3;
    uint32_t e = r40d_c_cv4, f = r40d_c_cv5, g = r40d_c_cv6, h = r40d_c_cv7;
    uint32_t t1, t2;

    R40D_C_STEP(R40D_K0,  w0);  R40D_C_STEP(R40D_K1,  w1);
    R40D_C_STEP(R40D_K2,  w2);  R40D_C_STEP(R40D_K3,  w3);
    R40D_C_STEP(R40D_K4,  w4);  R40D_C_STEP(R40D_K5,  w5);
    R40D_C_STEP(R40D_K6,  w6);  R40D_C_STEP(R40D_K7,  w7);
    R40D_C_STEP(R40D_K8,  w8);  R40D_C_STEP(R40D_K9,  w9);
    R40D_C_STEP(R40D_K10, w10); R40D_C_STEP(R40D_K11, w11);
    R40D_C_STEP(R40D_K12, w12); R40D_C_STEP(R40D_K13, w13);
    R40D_C_STEP(R40D_K14, w14); R40D_C_STEP(R40D_K15, w15);

    R40D_C_EXSTEP(R40D_K16, w0,  w1,  w9,  w14); R40D_C_EXSTEP(R40D_K17, w1,  w2,  w10, w15);
    R40D_C_EXSTEP(R40D_K18, w2,  w3,  w11, w0);  R40D_C_EXSTEP(R40D_K19, w3,  w4,  w12, w1);
    R40D_C_EXSTEP(R40D_K20, w4,  w5,  w13, w2);  R40D_C_EXSTEP(R40D_K21, w5,  w6,  w14, w3);
    R40D_C_EXSTEP(R40D_K22, w6,  w7,  w15, w4);  R40D_C_EXSTEP(R40D_K23, w7,  w8,  w0,  w5);
    R40D_C_EXSTEP(R40D_K24, w8,  w9,  w1,  w6);  R40D_C_EXSTEP(R40D_K25, w9,  w10, w2,  w7);
    R40D_C_EXSTEP(R40D_K26, w10, w11, w3,  w8);  R40D_C_EXSTEP(R40D_K27, w11, w12, w4,  w9);
    R40D_C_EXSTEP(R40D_K28, w12, w13, w5,  w10); R40D_C_EXSTEP(R40D_K29, w13, w14, w6,  w11);
    R40D_C_EXSTEP(R40D_K30, w14, w15, w7,  w12); R40D_C_EXSTEP(R40D_K31, w15, w0,  w8,  w13);
    R40D_C_EXSTEP(R40D_K32, w0,  w1,  w9,  w14); R40D_C_EXSTEP(R40D_K33, w1,  w2,  w10, w15);
    R40D_C_EXSTEP(R40D_K34, w2,  w3,  w11, w0);  R40D_C_EXSTEP(R40D_K35, w3,  w4,  w12, w1);
    R40D_C_EXSTEP(R40D_K36, w4,  w5,  w13, w2);  R40D_C_EXSTEP(R40D_K37, w5,  w6,  w14, w3);
    R40D_C_EXSTEP(R40D_K38, w6,  w7,  w15, w4);  R40D_C_EXSTEP(R40D_K39, w7,  w8,  w0,  w5);

    r40d_c_out0 = r40d_c_cv0 + a; r40d_c_out1 = r40d_c_cv1 + b;
    r40d_c_out2 = r40d_c_cv2 + c; r40d_c_out3 = r40d_c_cv3 + d;
    r40d_c_out4 = r40d_c_cv4 + e; r40d_c_out5 = r40d_c_cv5 + f;
    r40d_c_out6 = r40d_c_cv6 + g; r40d_c_out7 = r40d_c_cv7 + h;
}

/* Fully unrolled scalar 8-round front-end inversion: (r40d_cv1, S_8) -> r40d_iw0..7. */
__attribute__((noinline))
void r40d_invert8_s(
    uint32_t a7, uint32_t a6, uint32_t a5, uint32_t a4,
    uint32_t e7, uint32_t e6, uint32_t e5, uint32_t e4
) {
    uint32_t A0 = r40d_cv1_3, A1 = r40d_cv1_2, A2 = r40d_cv1_1, A3 = r40d_cv1_0;
    uint32_t E0 = r40d_cv1_7, E1 = r40d_cv1_6, E2 = r40d_cv1_5, E3 = r40d_cv1_4;
    uint32_t E8 = e4, E9 = e5, E10 = e6, E11 = e7;
    uint32_t A7 = e7 - a7 + r40d_S0(a6) + r40d_maj(a6, a5, a4);
    uint32_t A6 = e6 - a6 + r40d_S0(a5) + r40d_maj(a5, a4, A7);
    uint32_t A5 = e5 - a5 + r40d_S0(a4) + r40d_maj(a4, A7, A6);
    uint32_t A4 = e4 - a4 + r40d_S0(A7) + r40d_maj(A7, A6, A5);
    uint32_t t1, t2;

    t2 = r40d_S0(A3) + r40d_maj(A3, A2, A1); t1 = A4 - t2; uint32_t E4 = A0 + t1;
    r40d_iw0 = t1 - E0 - r40d_S1(E3) - r40d_ch(E3, E2, E1) - R40D_K0;
    t2 = r40d_S0(A4) + r40d_maj(A4, A3, A2); t1 = A5 - t2; uint32_t E5 = A1 + t1;
    r40d_iw1 = t1 - E1 - r40d_S1(E4) - r40d_ch(E4, E3, E2) - R40D_K1;
    t2 = r40d_S0(A5) + r40d_maj(A5, A4, A3); t1 = A6 - t2; uint32_t E6 = A2 + t1;
    r40d_iw2 = t1 - E2 - r40d_S1(E5) - r40d_ch(E5, E4, E3) - R40D_K2;
    t2 = r40d_S0(A6) + r40d_maj(A6, A5, A4); t1 = A7 - t2; uint32_t E7 = A3 + t1;
    r40d_iw3 = t1 - E3 - r40d_S1(E6) - r40d_ch(E6, E5, E4) - R40D_K3;

    t1 = E8  - A4; r40d_iw4 = t1 - E4 - r40d_S1(E7)  - r40d_ch(E7,  E6, E5) - R40D_K4;
    t1 = E9  - A5; r40d_iw5 = t1 - E5 - r40d_S1(E8)  - r40d_ch(E8,  E7, E6) - R40D_K5;
    t1 = E10 - A6; r40d_iw6 = t1 - E6 - r40d_S1(E9)  - r40d_ch(E9,  E8, E7) - R40D_K6;
    t1 = E11 - A7; r40d_iw7 = t1 - E7 - r40d_S1(E10) - r40d_ch(E10, E9, E8) - R40D_K7;
}

/* Fully unrolled scalar 15-round B_0 prefix precompute (once per 2^32 epoch). */
__attribute__((noinline))
void r40d_b0_precompute_s15_s(void) {
    uint32_t a = R40D_IV0, b = R40D_IV1, c = R40D_IV2, d = R40D_IV3;
    uint32_t e = R40D_IV4, f = R40D_IV5, g = R40D_IV6, h = R40D_IV7;
    uint32_t t1, t2;

    R40D_C_STEP(R40D_K0,  r40d_b0_0);  R40D_C_STEP(R40D_K1,  r40d_b0_1);
    R40D_C_STEP(R40D_K2,  r40d_b0_2);  R40D_C_STEP(R40D_K3,  r40d_b0_3);
    R40D_C_STEP(R40D_K4,  r40d_b0_4);  R40D_C_STEP(R40D_K5,  r40d_b0_5);
    R40D_C_STEP(R40D_K6,  r40d_b0_6);  R40D_C_STEP(R40D_K7,  r40d_b0_7);
    R40D_C_STEP(R40D_K8,  r40d_b0_8);  R40D_C_STEP(R40D_K9,  r40d_b0_9);
    R40D_C_STEP(R40D_K10, r40d_b0_10); R40D_C_STEP(R40D_K11, r40d_b0_11);
    R40D_C_STEP(R40D_K12, r40d_b0_12); R40D_C_STEP(R40D_K13, r40d_b0_13);
    R40D_C_STEP(R40D_K14, r40d_b0_14);

    r40d_s15_0 = a; r40d_s15_1 = b; r40d_s15_2 = c; r40d_s15_3 = d;
    r40d_s15_4 = e; r40d_s15_5 = f; r40d_s15_6 = g; r40d_s15_7 = h;
}

static inline void r40d_load_b0_to_c(void) {
    r40d_c_w0  = r40d_b0_0;  r40d_c_w1  = r40d_b0_1;  r40d_c_w2  = r40d_b0_2;  r40d_c_w3  = r40d_b0_3;
    r40d_c_w4  = r40d_b0_4;  r40d_c_w5  = r40d_b0_5;  r40d_c_w6  = r40d_b0_6;  r40d_c_w7  = r40d_b0_7;
    r40d_c_w8  = r40d_b0_8;  r40d_c_w9  = r40d_b0_9;  r40d_c_w10 = r40d_b0_10; r40d_c_w11 = r40d_b0_11;
    r40d_c_w12 = r40d_b0_12; r40d_c_w13 = r40d_b0_13; r40d_c_w14 = r40d_b0_14; r40d_c_w15 = r40d_b0_15;
}
static inline void r40d_load_b1L_to_c(void) {
    r40d_c_w0  = r40d_b1L_0;  r40d_c_w1  = r40d_b1L_1;  r40d_c_w2  = r40d_b1L_2;  r40d_c_w3  = r40d_b1L_3;
    r40d_c_w4  = r40d_b1L_4;  r40d_c_w5  = r40d_b1L_5;  r40d_c_w6  = r40d_b1L_6;  r40d_c_w7  = r40d_b1L_7;
    r40d_c_w8  = r40d_b1L_8;  r40d_c_w9  = r40d_b1L_9;  r40d_c_w10 = r40d_b1L_10; r40d_c_w11 = r40d_b1L_11;
    r40d_c_w12 = r40d_b1L_12; r40d_c_w13 = r40d_b1L_13; r40d_c_w14 = r40d_b1L_14; r40d_c_w15 = r40d_b1L_15;
}
static inline void r40d_load_b1R_to_c(void) {
    r40d_c_w0  = r40d_b1R_0;  r40d_c_w1  = r40d_b1R_1;  r40d_c_w2  = r40d_b1R_2;  r40d_c_w3  = r40d_b1R_3;
    r40d_c_w4  = r40d_b1R_4;  r40d_c_w5  = r40d_b1R_5;  r40d_c_w6  = r40d_b1R_6;  r40d_c_w7  = r40d_b1R_7;
    r40d_c_w8  = r40d_b1R_8;  r40d_c_w9  = r40d_b1R_9;  r40d_c_w10 = r40d_b1R_10; r40d_c_w11 = r40d_b1R_11;
    r40d_c_w12 = r40d_b1R_12; r40d_c_w13 = r40d_b1R_13; r40d_c_w14 = r40d_b1R_14; r40d_c_w15 = r40d_b1R_15;
}
static inline void r40d_load_pad2_to_c(void) {
    r40d_c_w0  = 0x80000000u; r40d_c_w1  = 0u; r40d_c_w2  = 0u; r40d_c_w3  = 0u;
    r40d_c_w4  = 0u;          r40d_c_w5  = 0u; r40d_c_w6  = 0u; r40d_c_w7  = 0u;
    r40d_c_w8  = 0u;          r40d_c_w9  = 0u; r40d_c_w10 = 0u; r40d_c_w11 = 0u;
    r40d_c_w12 = 0u;          r40d_c_w13 = 0u; r40d_c_w14 = 0u; r40d_c_w15 = 1024u;
}

/* Cold-path prefilter: checks W0..3 equality, dynamic dW4..7, exact F4..F7 ds0, joint F16, and non-trivial diff. */
__attribute__((noinline))
int r40d_cold_prefilter(void) {
    r40d_invert8_s(
        r40p_out_st8L_0, r40p_out_st8L_1, r40p_out_st8L_2, r40p_out_st8L_3,
        r40p_out_st8L_4, r40p_out_st8L_5, r40p_out_st8L_6, r40p_out_st8L_7
    );
    uint32_t wL0 = r40d_iw0, wL1 = r40d_iw1, wL2 = r40d_iw2, wL3 = r40d_iw3;
    uint32_t wL4 = r40d_iw4, wL5 = r40d_iw5, wL6 = r40d_iw6, wL7 = r40d_iw7;

    r40d_invert8_s(
        r40p_out_st8R_0, r40p_out_st8R_1, r40p_out_st8R_2, r40p_out_st8R_3,
        r40p_out_st8R_4, r40p_out_st8R_5, r40p_out_st8R_6, r40p_out_st8R_7
    );
    uint32_t wR0 = r40d_iw0, wR1 = r40d_iw1, wR2 = r40d_iw2, wR3 = r40d_iw3;
    uint32_t wR4 = r40d_iw4, wR5 = r40d_iw5, wR6 = r40d_iw6, wR7 = r40d_iw7;

    if (wL0 != wR0) { return 0; }
    if (wL1 != wR1) { return 0; }
    if (wL2 != wR2) { return 0; }
    if (wL3 != wR3) { return 0; }
    if ((wR4 - wL4) != r40p_out_dW4) { return 0; }
    if ((wR5 - wL5) != R40D_DW5)     { return 0; }
    if ((wR6 - wL6) != r40p_out_dW6) { return 0; }
    if ((wR7 - wL7) != R40D_DW7)     { return 0; }

    if ((r40d_s0(wL4 + r40p_out_dW4) - r40d_s0(wL4)) != r40p_out_tF4) { return 0; }
    if ((r40d_s0(wL5 + R40D_DW5)     - r40d_s0(wL5)) != R40D_TF5)     { return 0; }
    if ((r40d_s0(wL6 + r40p_out_dW6) - r40d_s0(wL6)) != r40p_out_tF6) { return 0; }
    if ((r40d_s0(wL7 + R40D_DW7)     - r40d_s0(wL7)) != R40D_TF7)     { return 0; }

    r40d_b1L_0  = wL0; r40d_b1L_1  = wL1; r40d_b1L_2  = wL2; r40d_b1L_3  = wL3;
    r40d_b1L_4  = wL4; r40d_b1L_5  = wL5; r40d_b1L_6  = wL6; r40d_b1L_7  = wL7;
    r40d_b1L_8  = r40p_out_wL8;  r40d_b1L_9  = r40p_out_wL9;
    r40d_b1L_10 = r40p_out_wL10; r40d_b1L_11 = r40p_out_wL11;
    r40d_b1L_12 = r40p_out_wL12; r40d_b1L_13 = r40p_out_wL13;
    r40d_b1L_14 = r40p_out_wL14; r40d_b1L_15 = r40p_out_wL15;

    r40d_b1R_0  = wR0; r40d_b1R_1  = wR1; r40d_b1R_2  = wR2; r40d_b1R_3  = wR3;
    r40d_b1R_4  = wR4; r40d_b1R_5  = wR5; r40d_b1R_6  = wR6; r40d_b1R_7  = wR7;
    r40d_b1R_8  = r40p_out_wR8;  r40d_b1R_9  = r40p_out_wR9;
    r40d_b1R_10 = r40p_out_wR10; r40d_b1R_11 = r40p_out_wR11;
    r40d_b1R_12 = r40p_out_wR12; r40d_b1R_13 = r40p_out_wR13;
    r40d_b1R_14 = r40p_out_wR14; r40d_b1R_15 = r40p_out_wR15;

    uint32_t w16L = r40d_b1L_0 + r40d_s0(r40d_b1L_1) + r40d_b1L_9 + r40d_s1(r40d_b1L_14);
    uint32_t w16R = r40d_b1R_0 + r40d_s0(r40d_b1R_1) + r40d_b1R_9 + r40d_s1(r40d_b1R_14);
    if ((w16R - w16L) != R40D_DW16) { return 0; }
    if ((r40d_s0(w16L + R40D_DW16) - r40d_s0(w16L)) != r40p_out_tF16s0) { return 0; }
    if ((r40d_s1(w16L + R40D_DW16) - r40d_s1(w16L)) != r40p_out_tF16s1) { return 0; }

    uint32_t any_diff =
        (r40d_b1L_0  ^ r40d_b1R_0)  | (r40d_b1L_1  ^ r40d_b1R_1)  |
        (r40d_b1L_2  ^ r40d_b1R_2)  | (r40d_b1L_3  ^ r40d_b1R_3)  |
        (r40d_b1L_4  ^ r40d_b1R_4)  | (r40d_b1L_5  ^ r40d_b1R_5)  |
        (r40d_b1L_6  ^ r40d_b1R_6)  | (r40d_b1L_7  ^ r40d_b1R_7)  |
        (r40d_b1L_8  ^ r40d_b1R_8)  | (r40d_b1L_9  ^ r40d_b1R_9)  |
        (r40d_b1L_10 ^ r40d_b1R_10) | (r40d_b1L_11 ^ r40d_b1R_11) |
        (r40d_b1L_12 ^ r40d_b1R_12) | (r40d_b1L_13 ^ r40d_b1R_13) |
        (r40d_b1L_14 ^ r40d_b1R_14) | (r40d_b1L_15 ^ r40d_b1R_15);
    if (any_diff == 0u) { return 0; }
    return 1;
}

/* Final 40R compare of the two B_1 lanes under r40d_cv1. */
__attribute__((noinline))
int r40d_cold_final(void) {
    r40d_c_cv0 = r40d_cv1_0; r40d_c_cv1 = r40d_cv1_1; r40d_c_cv2 = r40d_cv1_2; r40d_c_cv3 = r40d_cv1_3;
    r40d_c_cv4 = r40d_cv1_4; r40d_c_cv5 = r40d_cv1_5; r40d_c_cv6 = r40d_cv1_6; r40d_c_cv7 = r40d_cv1_7;
    r40d_load_b1L_to_c();
    r40d_compress40_s();
    uint32_t hL0 = r40d_c_out0, hL1 = r40d_c_out1, hL2 = r40d_c_out2, hL3 = r40d_c_out3;
    uint32_t hL4 = r40d_c_out4, hL5 = r40d_c_out5, hL6 = r40d_c_out6, hL7 = r40d_c_out7;

    r40d_load_b1R_to_c();
    r40d_compress40_s();
    uint32_t diff =
        (hL0 ^ r40d_c_out0) | (hL1 ^ r40d_c_out1) | (hL2 ^ r40d_c_out2) | (hL3 ^ r40d_c_out3) |
        (hL4 ^ r40d_c_out4) | (hL5 ^ r40d_c_out5) | (hL6 ^ r40d_c_out6) | (hL7 ^ r40d_c_out7);
    return (int)(diff == 0u);
}

/* Complete 3-block SHA256_40(IV, B_0 || B_1 || PAD_2) equality check (exit path only). */
__attribute__((noinline))
int r40d_exit_check(void) {
    r40d_c_cv0 = R40D_IV0; r40d_c_cv1 = R40D_IV1; r40d_c_cv2 = R40D_IV2; r40d_c_cv3 = R40D_IV3;
    r40d_c_cv4 = R40D_IV4; r40d_c_cv5 = R40D_IV5; r40d_c_cv6 = R40D_IV6; r40d_c_cv7 = R40D_IV7;
    r40d_load_b0_to_c();
    r40d_compress40_s();
    uint32_t c0 = r40d_c_out0, c1 = r40d_c_out1, c2 = r40d_c_out2, c3 = r40d_c_out3;
    uint32_t c4 = r40d_c_out4, c5 = r40d_c_out5, c6 = r40d_c_out6, c7 = r40d_c_out7;

    r40d_c_cv0 = c0; r40d_c_cv1 = c1; r40d_c_cv2 = c2; r40d_c_cv3 = c3;
    r40d_c_cv4 = c4; r40d_c_cv5 = c5; r40d_c_cv6 = c6; r40d_c_cv7 = c7;
    r40d_load_b1L_to_c();
    r40d_compress40_s();
    uint32_t hL0 = r40d_c_out0, hL1 = r40d_c_out1, hL2 = r40d_c_out2, hL3 = r40d_c_out3;
    uint32_t hL4 = r40d_c_out4, hL5 = r40d_c_out5, hL6 = r40d_c_out6, hL7 = r40d_c_out7;

    r40d_load_b1R_to_c();
    r40d_compress40_s();
    uint32_t hR0 = r40d_c_out0, hR1 = r40d_c_out1, hR2 = r40d_c_out2, hR3 = r40d_c_out3;
    uint32_t hR4 = r40d_c_out4, hR5 = r40d_c_out5, hR6 = r40d_c_out6, hR7 = r40d_c_out7;

    r40d_c_cv0 = hL0; r40d_c_cv1 = hL1; r40d_c_cv2 = hL2; r40d_c_cv3 = hL3;
    r40d_c_cv4 = hL4; r40d_c_cv5 = hL5; r40d_c_cv6 = hL6; r40d_c_cv7 = hL7;
    r40d_load_pad2_to_c();
    r40d_compress40_s();
    uint32_t fL0 = r40d_c_out0, fL1 = r40d_c_out1, fL2 = r40d_c_out2, fL3 = r40d_c_out3;
    uint32_t fL4 = r40d_c_out4, fL5 = r40d_c_out5, fL6 = r40d_c_out6, fL7 = r40d_c_out7;

    r40d_c_cv0 = hR0; r40d_c_cv1 = hR1; r40d_c_cv2 = hR2; r40d_c_cv3 = hR3;
    r40d_c_cv4 = hR4; r40d_c_cv5 = hR5; r40d_c_cv6 = hR6; r40d_c_cv7 = hR7;
    r40d_load_pad2_to_c();
    r40d_compress40_s();
    uint32_t diff =
        (fL0 ^ r40d_c_out0) | (fL1 ^ r40d_c_out1) | (fL2 ^ r40d_c_out2) | (fL3 ^ r40d_c_out3) |
        (fL4 ^ r40d_c_out4) | (fL5 ^ r40d_c_out5) | (fL6 ^ r40d_c_out6) | (fL7 ^ r40d_c_out7);
    return (int)(diff == 0u);
}

static inline int r40d_cold_attempt(void) {
    r40d_c_cv0 = R40D_IV0; r40d_c_cv1 = R40D_IV1; r40d_c_cv2 = R40D_IV2; r40d_c_cv3 = R40D_IV3;
    r40d_c_cv4 = R40D_IV4; r40d_c_cv5 = R40D_IV5; r40d_c_cv6 = R40D_IV6; r40d_c_cv7 = R40D_IV7;
    r40d_load_b0_to_c();
    r40d_compress40_s();
    r40d_cv1_0 = r40d_c_out0; r40d_cv1_1 = r40d_c_out1; r40d_cv1_2 = r40d_c_out2; r40d_cv1_3 = r40d_c_out3;
    r40d_cv1_4 = r40d_c_out4; r40d_cv1_5 = r40d_c_out5; r40d_cv1_6 = r40d_c_out6; r40d_cv1_7 = r40d_c_out7;
    if (r40d_cold_prefilter() != 0) {
        if (r40d_cold_final() != 0) {
            if (r40d_exit_check() != 0) {
                return 1;
            }
        }
    }
    return 0;
}

static inline void r40d_write_outputs(uint32_t b0_out[16], uint32_t b1L_out[16], uint32_t b1R_out[16]) {
    b0_out[0]  = r40d_b0_0;  b0_out[1]  = r40d_b0_1;  b0_out[2]  = r40d_b0_2;  b0_out[3]  = r40d_b0_3;
    b0_out[4]  = r40d_b0_4;  b0_out[5]  = r40d_b0_5;  b0_out[6]  = r40d_b0_6;  b0_out[7]  = r40d_b0_7;
    b0_out[8]  = r40d_b0_8;  b0_out[9]  = r40d_b0_9;  b0_out[10] = r40d_b0_10; b0_out[11] = r40d_b0_11;
    b0_out[12] = r40d_b0_12; b0_out[13] = r40d_b0_13; b0_out[14] = r40d_b0_14; b0_out[15] = r40d_b0_15;
    b1L_out[0]  = r40d_b1L_0;  b1L_out[1]  = r40d_b1L_1;  b1L_out[2]  = r40d_b1L_2;  b1L_out[3]  = r40d_b1L_3;
    b1L_out[4]  = r40d_b1L_4;  b1L_out[5]  = r40d_b1L_5;  b1L_out[6]  = r40d_b1L_6;  b1L_out[7]  = r40d_b1L_7;
    b1L_out[8]  = r40d_b1L_8;  b1L_out[9]  = r40d_b1L_9;  b1L_out[10] = r40d_b1L_10; b1L_out[11] = r40d_b1L_11;
    b1L_out[12] = r40d_b1L_12; b1L_out[13] = r40d_b1L_13; b1L_out[14] = r40d_b1L_14; b1L_out[15] = r40d_b1L_15;
    b1R_out[0]  = r40d_b1R_0;  b1R_out[1]  = r40d_b1R_1;  b1R_out[2]  = r40d_b1R_2;  b1R_out[3]  = r40d_b1R_3;
    b1R_out[4]  = r40d_b1R_4;  b1R_out[5]  = r40d_b1R_5;  b1R_out[6]  = r40d_b1R_6;  b1R_out[7]  = r40d_b1R_7;
    b1R_out[8]  = r40d_b1R_8;  b1R_out[9]  = r40d_b1R_9;  b1R_out[10] = r40d_b1R_10; b1R_out[11] = r40d_b1R_11;
    b1R_out[12] = r40d_b1R_12; b1R_out[13] = r40d_b1R_13; b1R_out[14] = r40d_b1R_14; b1R_out[15] = r40d_b1R_15;
}

/* Bounded runtime-parameterized Phase-2 attack consuming r40p_out_* from Phase 1. */
__attribute__((noinline))
int r40d_bridge_attack(
    uint32_t b0_out[16],
    uint32_t b1L_out[16],
    uint32_t b1R_out[16]
) {
    if (r40p_out_valid == 0u) {
        return 0;
    }
    r40d_init_from_p1();
    independent_uniform_random256(r40d_rnd);

    r40d_b0_0 = r40d_rnd[0]; r40d_b0_1 = r40d_rnd[1]; r40d_b0_2 = r40d_rnd[2]; r40d_b0_3 = r40d_rnd[3];
    r40d_b0_4 = r40d_rnd[4]; r40d_b0_5 = r40d_rnd[5]; r40d_b0_6 = r40d_rnd[6]; r40d_b0_7 = r40d_rnd[7];
    r40d_b0_8 = 0u;  r40d_b0_9 = 0u;  r40d_b0_10 = 0u; r40d_b0_11 = 0u;
    r40d_b0_12 = 0u; r40d_b0_13 = 0u; r40d_b0_14 = 0u; r40d_b0_15 = 0u;

    for (uint64_t e2 = 0ULL; e2 < R40D_E2; e2 = e2 + 1ULL) {
        r40d_b0_10 = (uint32_t)e2;
        for (uint64_t e1 = 0ULL; e1 < R40D_E1; e1 = e1 + 1ULL) {
            r40d_b0_9 = (uint32_t)e1;
            for (uint64_t e0 = 0ULL; e0 < R40D_E0; e0 = e0 + 1ULL) {
                r40d_b0_8 = (uint32_t)e0;
                r40d_b0_precompute_s15_s();
                r40d_bridge_hot_expand_s(
                    r40d_b0_0, r40d_b0_1, r40d_b0_2, r40d_b0_3,
                    r40d_b0_4, r40d_b0_5, r40d_b0_6, r40d_b0_7,
                    r40d_b0_8, r40d_b0_9, r40d_b0_10, r40d_b0_11,
                    r40d_b0_12, r40d_b0_13, r40d_b0_14,
                    r40d_s15_0, r40d_s15_1, r40d_s15_2, r40d_s15_3,
                    r40d_s15_4, r40d_s15_5, r40d_s15_6, r40d_s15_7
                );
                uint32_t cold_left = R40D_COLD_CAP;
                for (uint32_t batch = 0u; batch < R40D_BATCHES; batch = batch + 1u) {
                    uint32_t base_w15 = batch << 6u;
                    for (uint32_t lane = 0u; lane < 64u; lane = lane + 1u) {
                        uint32_t w15 = base_w15 | lane;
                        if (r40d_word_hot_eval1(w15) != 0u) {
                            if (cold_left != 0u) {
                                cold_left = cold_left - 1u;
                                r40d_b0_15 = w15;
                                if (r40d_cold_attempt() != 0) {
                                    r40d_write_outputs(b0_out, b1L_out, b1R_out);
                                    return 1;
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    return 0;
}

/* Complete self-contained zero-advice 2-phase R=40 collision entry point (M=1, B_pre=0, advice=0). */
__attribute__((noinline))
int r40_twophase_attack(
    uint32_t b0_out[16],
    uint32_t b1L_out[16],
    uint32_t b1R_out[16]
) {
    if (r40_p1_find_core() != 0u) {
        return r40d_bridge_attack(b0_out, b1L_out, b1R_out);
    }
    return 0;
}

/* ============================================================================
 * HOST-ONLY SMOKE TEST (Positive + Negative Control on Dynamic Hot Predicate)
 * ============================================================================ */
#ifdef R40D_SMOKE_TEST
#include <stdio.h>

void independent_uniform_random256(uint32_t out[8]) {
    out[0] = 0x42690001u; out[1] = 0x69420002u; out[2] = 0x42690003u; out[3] = 0x69420004u;
    out[4] = 0x42690005u; out[5] = 0x69420006u; out[6] = 0x42690007u; out[7] = 0x69420008u;
}

static void sm_fwd40(const uint32_t cv[8], const uint32_t m[16], uint32_t out[8]) {
    r40d_c_cv0 = cv[0]; r40d_c_cv1 = cv[1]; r40d_c_cv2 = cv[2]; r40d_c_cv3 = cv[3];
    r40d_c_cv4 = cv[4]; r40d_c_cv5 = cv[5]; r40d_c_cv6 = cv[6]; r40d_c_cv7 = cv[7];
    r40d_c_w0  = m[0];  r40d_c_w1  = m[1];  r40d_c_w2  = m[2];  r40d_c_w3  = m[3];
    r40d_c_w4  = m[4];  r40d_c_w5  = m[5];  r40d_c_w6  = m[6];  r40d_c_w7  = m[7];
    r40d_c_w8  = m[8];  r40d_c_w9  = m[9];  r40d_c_w10 = m[10]; r40d_c_w11 = m[11];
    r40d_c_w12 = m[12]; r40d_c_w13 = m[13]; r40d_c_w14 = m[14]; r40d_c_w15 = m[15];
    r40d_compress40_s();
    out[0] = r40d_c_out0; out[1] = r40d_c_out1; out[2] = r40d_c_out2; out[3] = r40d_c_out3;
    out[4] = r40d_c_out4; out[5] = r40d_c_out5; out[6] = r40d_c_out6; out[7] = r40d_c_out7;
}

static void sm_step_r(uint32_t s[8], uint32_t w, uint32_t k) {
    uint32_t t1 = s[7] + r40d_S1(s[4]) + r40d_ch(s[4], s[5], s[6]) + k + w;
    uint32_t t2 = r40d_S0(s[0]) + r40d_maj(s[0], s[1], s[2]);
    s[7] = s[6]; s[6] = s[5]; s[5] = s[4]; s[4] = s[3] + t1;
    s[3] = s[2]; s[2] = s[1]; s[1] = s[0]; s[0] = t1 + t2;
}

int main(void) {
    static const uint32_t iv[8] = {
        R40D_IV0, R40D_IV1, R40D_IV2, R40D_IV3, R40D_IV4, R40D_IV5, R40D_IV6, R40D_IV7
    };
    static const uint32_t k8[8] = {
        R40D_K0, R40D_K1, R40D_K2, R40D_K3, R40D_K4, R40D_K5, R40D_K6, R40D_K7
    };
    uint32_t b0[16] = {
        0x42690001u, 0x69420002u, 0x42690003u, 0x69420004u,
        0x42690005u, 0x69420006u, 0x42690007u, 0x69420008u,
        0x00000001u, 0x00000002u, 0x00000003u, 0u, 0u, 0u, 0u, 0x42694269u
    };
    uint32_t cv1[8] = {0u};
    sm_fwd40(iv, b0, cv1);

    /* Build a synthetic valid B_1^{L/R} front-end trajectory (r=0..7) matching v4_d7z_sib dW4..7 */
    uint32_t wL[8] = {0x11111111u, 0x22222222u, 0x33333333u, 0x44444444u,
                      0x55555555u, 0x66666666u, 0x77777777u, 0x88888888u};
    uint32_t dW4 = 0xf00b87f0u, dW6 = 0x02200400u;
    uint32_t wR[8] = {wL[0], wL[1], wL[2], wL[3], wL[4] + dW4, wL[5], wL[6] + dW6, wL[7]};
    uint32_t sL[8] = {0u}, sR[8] = {0u};
    for (int i = 0; i < 8; i = i + 1) { sL[i] = cv1[i]; sR[i] = cv1[i]; }
    for (int r = 0; r < 8; r = r + 1) {
        sm_step_r(sL, wL[r], k8[r]);
        sm_step_r(sR, wR[r], k8[r]);
    }
    r40p_out_st8L_0 = sL[0]; r40p_out_st8L_1 = sL[1]; r40p_out_st8L_2 = sL[2]; r40p_out_st8L_3 = sL[3];
    r40p_out_st8L_4 = sL[4]; r40p_out_st8L_5 = sL[5]; r40p_out_st8L_6 = sL[6]; r40p_out_st8L_7 = sL[7];
    r40p_out_st8R_0 = sR[0]; r40p_out_st8R_1 = sR[1]; r40p_out_st8R_2 = sR[2]; r40p_out_st8R_3 = sR[3];
    r40p_out_st8R_4 = sR[4]; r40p_out_st8R_5 = sR[5]; r40p_out_st8R_6 = sR[6]; r40p_out_st8R_7 = sR[7];
    r40p_out_dW4 = dW4; r40p_out_dW6 = dW6;
    r40p_out_tF4 = r40d_s0(wL[4] + dW4) - r40d_s0(wL[4]);
    r40p_out_tF6 = r40d_s0(wL[6] + dW6) - r40d_s0(wL[6]);
    r40p_out_valid = 1u;

    r40d_init_from_p1();
    r40d_b0_0 = b0[0]; r40d_b0_1 = b0[1]; r40d_b0_2 = b0[2]; r40d_b0_3 = b0[3];
    r40d_b0_4 = b0[4]; r40d_b0_5 = b0[5]; r40d_b0_6 = b0[6]; r40d_b0_7 = b0[7];
    r40d_b0_8 = b0[8]; r40d_b0_9 = b0[9]; r40d_b0_10 = b0[10]; r40d_b0_11 = b0[11];
    r40d_b0_12 = b0[12]; r40d_b0_13 = b0[13]; r40d_b0_14 = b0[14];
    r40d_b0_precompute_s15_s();
    r40d_bridge_hot_expand_s(
        r40d_b0_0, r40d_b0_1, r40d_b0_2, r40d_b0_3,
        r40d_b0_4, r40d_b0_5, r40d_b0_6, r40d_b0_7,
        r40d_b0_8, r40d_b0_9, r40d_b0_10, r40d_b0_11,
        r40d_b0_12, r40d_b0_13, r40d_b0_14,
        r40d_s15_0, r40d_s15_1, r40d_s15_2, r40d_s15_3,
        r40d_s15_4, r40d_s15_5, r40d_s15_6, r40d_s15_7
    );
    uint32_t pos = r40d_word_hot_eval1(b0[15]);
    uint32_t neg = r40d_word_hot_eval1(b0[15] ^ 1u);

    /* Verify r40d_invert8_s round-trip on BOTH L and R lanes */
    r40d_cv1_0 = cv1[0]; r40d_cv1_1 = cv1[1]; r40d_cv1_2 = cv1[2]; r40d_cv1_3 = cv1[3];
    r40d_cv1_4 = cv1[4]; r40d_cv1_5 = cv1[5]; r40d_cv1_6 = cv1[6]; r40d_cv1_7 = cv1[7];
    r40d_invert8_s(sL[0], sL[1], sL[2], sL[3], sL[4], sL[5], sL[6], sL[7]);
    int invL_ok = (r40d_iw0 == wL[0] && r40d_iw1 == wL[1] && r40d_iw2 == wL[2] && r40d_iw3 == wL[3] &&
                   r40d_iw4 == wL[4] && r40d_iw5 == wL[5] && r40d_iw6 == wL[6] && r40d_iw7 == wL[7]);
    r40d_invert8_s(sR[0], sR[1], sR[2], sR[3], sR[4], sR[5], sR[6], sR[7]);
    int invR_ok = (r40d_iw0 == wR[0] && r40d_iw1 == wR[1] && r40d_iw2 == wR[2] && r40d_iw3 == wR[3] &&
                   r40d_iw4 == wR[4] && r40d_iw5 == wR[5] && r40d_iw6 == wR[6] && r40d_iw7 == wR[7]);

    /* Verify combined r40_twophase_attack links and runs cleanly (smoke-bounded) */
    uint32_t out_b0[16] = {0u}, out_b1L[16] = {0u}, out_b1R[16] = {0u};
    int tw_ret = r40_twophase_attack(out_b0, out_b1L, out_b1R);
    printf("R40_DYNAMIC_BRIDGE_V5A_SMOKE hot_pos=%u hot_neg=%u inv8L=%d inv8R=%d cold_cap=%u twophase_ret=%d\n",
           pos, neg, invL_ok, invR_ok, (unsigned)R40D_COLD_CAP, tw_ret);
    if (pos != 1u || neg != 0u || invL_ok != 1 || invR_ok != 1 || R40D_COLD_CAP != 256u) { return 1; }
    return 0;
}
#endif /* R40D_SMOKE_TEST */
```
