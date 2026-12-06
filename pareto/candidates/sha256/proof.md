# 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Double-Claw v2 Engine (`time_log2 = 87.859513124412`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

This entry is 0xplemonade's `2f959905` (`time_log2 = 88.159674331609`) with every branch on a narrow condition priced as `branch_if` (Appendix G). At **`time_log2 = 87.859513124412`** (`-40.14` bits vs `sha256-r39-nominal-v2`) it is **`-2.894` bits** (`7.43x` fewer Boolean gates) below 0xplemonade's `1580e717-a5a8-4fe3-8218-3346879514de` (`time_log2 = 90.753311806479`, `memory_log2_bytes = 20`; `2f959905`: `-2.594`, branch pricing: `-0.300`). `2f959905` presents a complete, self-contained, randomized **ordinary collision attack on 39-step SHA-256** (`sha256-r39-prefix-v1`, FIPS 180-4 Standard IV, standard Merkle-Damgard padding, full 256-bit digest equality on distinct 128-byte two-block messages) operating strictly within **`<= 2^{20}` bytes (`1 MiB`) of total memory across ALL preprocessing and online phases (`P0..P4`)** (`memory_log2_bytes = 20`, zero preprocessing memory exemption) and priced 100% in official `hashsmash-operation-gate-caps-v7` caps: `CAP_TABLES`, plus **three `direct_gate_components`** (`online_branch_if`, `online_join_branch`, `preproc_p0b_branch_if`) at the caps-v7 `wasm.control` `branch_if`/`branch` = `192` for branches on a 1-bit or narrow-width condition; branches on `256`-bit old-word-RAM compares stay at `conditional-branch256 = 1,532` (Appendix G).

| Metric | Verified Value | Basis |
| --- | ---: | --- |
| Target profile | `sha256-r39-prefix-v1` | Standard IV, FIPS 180-4 39-step prefix, full padding, 256-bit digest |
| Cost model / policy | `collision-gates-v2` / `hashsmash-gate-tm-v2` | `D = 59,073`, `N = 67,133`, `CAP_TABLES` + `3` direct components (narrow-condition branches at `192`, Appendix G) |
| **`time_log2`** | **`87.859513124412`** | Exact `ceil_{12}(log2(B_total / 59073))` from `gate-ledger.json` |
| **`memory_log2_bytes`** | **`20`** (`<= 970,252 B <= 1,048,576 B`) | Unified static `<= 1 MiB` arena (`>= 76.49 KiB` headroom) across `P0..P4` |
| **`normalizedTimeMemoryLog2`** | **`87.859513124412`** | `time_log2 + max(0, 20 - 20)` (`-40.14` bits vs `sha256-r39-nominal-v2`) |
| **`preprocessing_log2`** | **`80.086111`** | `P0a+P1..P3` (`2^{58}+2^{47}+2^{34}+2^{33}` sdiv64) + exact `P0b` (`17*2^{78}+2` branch_if + `18*2^{78}+1` add256 + `17*2^{78}+2` uorder256 + `18*2^{78}-5` cbranch256 (the `17*2^{78}+2` `uorder256`-fed branches + `2^{78}-7` headroom) + `295*2^{78}` add32 + `2^{79}+2` `H`) |
| **`success_probability`** | **`>= 0.39`** (`>= 0.394891`) | Exact unconditional 1-per-CV Theorem 4 (`>= 0.395891`) minus `eps_prep = 0.001` (`P0b` fail `<= 9.28e-06`) |
| **`nonuniform_advice_log2_bytes`** | **`9`** (`<= 512 B`) | Verified 56 B `id=351` core + 92 B witness (`CV_351`, `W0..W11`, `E5..E7`) + 144 B Table-10 `DELTA/dA/dE/L2` constants + 200 B 5-carrier specs = 492 B (field map in Appendix G.ADV) |

### 1.1 Six Self-Contained Algebraic Innovations (Double-Claw v2)

All six algebraic kernels of v2 are proved directly inline by elementary bit-vector arithmetic in Section 3 (with `certificates/manifest.json` intentionally empty; no unattached external proof certificates are relied upon), and are replayed — including exhaustive domain checks of `rec_r39_B8_b6_u6_cse` (`262,144/262,144`), `swar18x14` (`256/256`), and `Pr[F_8(W_8)] = 9/128` (`16,384/16,384`) — inside `experiments/verify_algebra_and_id351.py` and `experiments/verify_e2e_claw_kernel.py`:
1. **Exact 100%-`F_9` Zero-Borrow Surface (`r39_f9_21a_8b_exact`) + `331`-Op 256-Lane CSA Stage-1:** Replacing `(proj_A15, proj_B9)` (`70.9%` `F_9`, `b_band=5`) with `projA_21a_8b(a) = (a & 0x0003e1f8) | 0x7ffc0e07` (`11` free bits -> `2,048` `a_0`s/CV = `8` blocks/CV) and `projB_21a_8b(b)` (`24` free bits, `b_band = 6`, `0x34`) guarantees **`P(F_9(A - B)) = 1.000000` identically** (eliminating Stage `S6` completely!), folds `a0[0..2]`/`e0[0..2]` into scalar `S0`, and computes 256 lanes of `X_base[0..5]` + `0x34` band in an exact **331-op** (`157 xor256 + 124 and256 + 50 or256`, plus `6` zero-gate `not256`) CSA adder tree (`17x` fewer Stage-1 gates per good pair!).
2. **Paired `0x34` `BM1` Cosets (`K = 18` = `9` `(...b4, ...f4)` Pairs) + Zero-RAM `bit_select256` (`bit_select256_exact`):** Choosing `h1(x) = (((x << 2) >> 9) ^ ((x << 2) >> 20)) & 0x1fffff` makes `h1` independent of BOTH bit 6 and bits 30..31! Whenever `X_val[6] == 1`, `X_val - (...b4)` and `X_val - (...f4)` produce zero borrow at bit 7 and share the **exact same `h1`**, cutting `BM1` probes from `18` to **`9`** on 50% of band hits. Replacing `ONEHOT[256]` (`8 KiB`) with `bit_select256` (`select128+64+32+16+8+7*select1 = 765` gates) eliminates the second RAM load and `and256`/`not_equal256` on every Bloom probe; an orthogonal `h2` strictly inside bits `[6..29]` achieves the theoretical minimum `P(bm2|bm1) = 0.306`.
3. **`18 × 14b` 4-Op 256-Bit SWAR (`swar18x14_u6_tag7_emp_4op_exact`) + Zero-Branch `158`-Gate `6`-Bit Recovery (`rec_r39_B8_b6_u6_cse_exact`):** Packing `18` 14-bit slots (`tag7 | (empty << 7) | (u6 << 8)`) per 256-bit word in `u_tab[16384]` stores **`250,888 / 262,144` (`95.71%`)** valid `B_8` `b_band = 6` entries in `512 KiB` and tests all 18 slots simultaneously in **4 word ops** (`xor256 + 2 and256 + sub256 = 2,042` gates), followed by a 17-`select8` `u6` MUX and an exact zero-branch 1-bit circuit (`118 xor1 + 27 and1 + 13 or1 = 158` gates) recovering all 32 bits of `u` with zero error (`21.3x` cheaper `S5`!).
4. **`17`-Word `K4_Q_11` + `R_LUT[4]` (`r_lut_inc19_exact`) + `277`-Op Stage-2 CSE (`stage2_q11_cse_complete/sound`):** Across all `2,048` valid `0x2f2**` `a_3` values, ONLY `8` distinct `k11` values occur, satisfying `6` exact bit invariants (`k11[0]=1, k11[1]=0, k11[6]=0, k11[8]=1, k11[4]=~k11[5], k11[10]=~k11[9]`), compressing each `K4_Q_11` block to **`17` words** (`11 a2 + 5 free nk11 + 1 valid`, `32` blocks = `17.0 KiB`). Storing `R_LUT[4] = {0, ~csb, csb, ~0}` (`128 B`) completely eliminates the 19-bit bit-sliced incrementer in `S9` (`19` direct loads + exact `277`-op `stage2_q11_cse`, `3.6x` faster Stage 2!).
5. **`O(1)` `a3_2f2[256][8]` Direct Unpack (`8 KiB`) + `f10_ok`-First Filtering:** All `2,048` valid `0x2f2**` `a_3` values partition into **exactly `256` constant-size-`8` spans** indexed directly by an 8-bit bijection `kap_to_2f2_idx(kap)` (`k11` bits `{2,3,7}`, `hi19` bits `{12,14,15}`, `hi2` bits `{30,31}`). Checking `f10_ok(kap_req - a2)` BEFORE loading `a3_2f2[sidx]` cuts Stage-2 post-processing `8.8x`, deletes `bsearch10`, `kap_spans`, `a3_tab`, and `P1`'s heapsort, and frees `39.4 KiB` of RAM.
6. **Branch-Free Latched Bounds-Checked Loads (`load256_latched`) + Exact `P0b` Pricing + Unconditional Theorem 4 (`W_CV = 24,576`):** Every dynamic 256-bit gate-RAM read checks `in_b = (wa < 32768)`, clamps `safe_wa = select32(in_b, wa, 0)`, updates sticky latch `oob_ok &= in_b` (`222` gates, matching the branch-free bounds+trap select semantics of `reference_operation_gate_caps_v6.py:310-338`), AND executes explicit `if (!oob_ok) goto end_window;` traps at every `S1` block, `S0`, and before `S13` outputs. Stopping each CV at its 1st verified good pair (`goto done_cv;`) over `W_CV = 24,576` fresh-coin CVs yields an **exact unconditional Theorem 4** (`C(24576, 2) * S_LB^2 < 2^{-108}`).

---

## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof

The target `sha256-r39-prefix-v1` is the fixed, keyless 39-step prefix of FIPS 180-4 SHA-256:
- Standard IV: `IV = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)`.
- Compression `compress39(cv, M)`: expands `W[0..15] = M` to `W[16..38]` via `W[i] = s1(W[i-2]) + W[i-7] + s0(W[i-15]) + W[i-16] (mod 2^32)`, executes steps `r = 0..38` with standard FIPS 180-4 constants `K[0..38]`, and adds the feed-forward `cv` modulo `2^{32}` wordwise.
- Complete hash `SHA256_39(msg)`: appends `0x80`, zero bytes to `56 mod 64`, and the 64-bit big-endian bit length `8 * len(msg)`, then iterates `compress39` from `IV`.

### 2.1 Algorithmic Probability Space, Fresh Coins & Exact Padding Proof

- **Deterministic Runtime Setup + Fresh-Coin Online Probability Space (`(\Omega, \Pr)`):**
  - The 56-byte verified `id=351` fixed steps 4..15 core (`14` 32-bit words, declared explicitly as `nonuniform_advice_log2_bytes = 9`, constructed and certified by 2-stage offline `P0a + P0b` with explicit failure deduction `eps_prep = 0.001` against `P0b` failure probability `<= 9.28e-06` under `H1`, and checked at startup by `2` target compressions) initializes the deterministic table builders.
  - Preprocessing phases `P1`, `P2`, and `P3` are **100% deterministic** (`Pr[P1, P2, P3 succeed] = 1`), constructing `a3_2f2`, `COSETS[18]`, `K4_Q_11`, `CosetSched[18]`, `u_tab`, `BM1`, `BM2`, `TAG7_BCAST`, `R_LUT`, and `MASK256` identically on every run with zero failure probability.
  - During `P4` (online search), for every Super-Window `w in 0 .. G_WIN - 1` and every CV index `cvi in 0 .. 24,575`, the algorithm draws **two fresh independent uniform 256-bit words** `(R_lo, R_hi) <- independent-uniform-random256()` (`0` gates in `old_word_ram_primitive_caps`) and unpacks them via compile-time fixed shifts (`0` gates) into the 64-byte first block `B_0^{(w, cvi)} ~ U({0,1}^{512})`.
  - Thus all probabilities in `claim.success_probability` are taken **unconditionally over the algorithm's fresh uniform random coins** (`(W_3..W_8)` in `P0b` and `B_0^{(w, cvi)}` in `P4`) on the fixed keyless target `sha256-r39-prefix-v1`, deducting the explicit offline failure allowance `eps_prep = 0.001` from the online collision bound (`0.395891 - 0.001 = 0.394891 > 0.39`).
- **Two-Block Message Layout, Distinctness & Full Padding Proof:** For each candidate good pair under `CV = compress39(IV, B_0)`, `M_a = B_0 || M_x` and `M_b = B_0 || M_y` are 128-byte (1,024-bit) messages satisfying the fixed non-zero modular difference
  $$\Delta M = M_y - M_x = (0,0,0,0,0,0,0,0,\ \mathrm{0x40000000},\ \mathrm{0xf7801000},\ \mathrm{0xc0000000},\ \mathrm{0x0601dcd4},\ \mathrm{0xffefe800},\ 0,0,0) \pmod{2^{32}}.$$
  Since `(M_y[8] - M_x[8]) mod 2^{32} = 0x40000000 != 0`, `M_a != M_b` unconditionally. Both messages have exact length `128` bytes (`1,024` bits), so FIPS 180-4 appends the identical third padding block `B_2 = 0x80 || 0x00^55 || uint64_be(1024)` to both. The online verifier executes all 4 compressions (Block 1 and Block 2 for both `M_a` and `M_b`) and checks full 256-bit equality `dig_x == dig_y`, charging all 4 literal compressions per good pair in `target_compressions`.

---

## 3. Algebraic Core & Self-Contained Elementary Bit-Vector Proofs

### 3.1 Verified 56-Byte Fixed Steps 4..15 Core (`id=351`) & Intermediate Good-Pair Event

The declared 56-byte (`14 × 4 B <= 2^6 B`) fixed steps 4..15 core (`id=351`, replayed via its full 39-step SFS witness `CV_351, MP_351, M_351` in `r39-algebra-and-id351`) is:
- `A4 = 0xd491068f`, `A5 = 0x5e52d03d`, `A6 = 0x738fa869`, `A7 = 0xcaefbac9`; `E8 = 0x899478a0`, `E9 = 0xb227eff1`, `E10 = 0x9e2b27ed`, `E11 = 0xff01b8e4`;
- `W12 = 0xe81e9d82`, `W13 = 0xaa6e62c3`, `W14 = 0x43768778`, `W15 = 0x4890b65c`; `G16 = 0xbca1c321`, `G17 = 0x71e9ba98`.
Under `W16 = G16` and `W17 = G17`, the message schedule differences satisfy `dW[16] = 0xf7801000`, `dW[17] = 0xc0000000`, and `dW[18..23] = 0` whenever `F8(W8)`, `F9(W9)`, `F10(W10)`, and `F11(W11) in T11_GOOD = {0x2000be60, 0xe000be60, 0xdfff3e60}` hold alongside `R2_MASK = 0x18b81020`, `R2_VAL = 0x10080000` on `e7` and `e6[30] == e7[30]`, canceling steps 8..17 cleanly to **`dA[17] = 0`, `dE[18] = 0`, and `dA[18] = 0xc0000000`** (`dW[18..23] = 0`). Define `FIB = maj(A4, a3, a2) - ch(E8, e7, e6) (mod 2^32)`.

**Exact `F_8` Throughput Identity (`Pr[F_8(W_8)] = 9/128`):** For any $w \in [0, 2^{32})$, since $(a - b) \bmod 2^{32} = \sum_{k \in \mathrm{supp}(a \oplus b)} (a_k - b_k) 2^k \pmod{2^{32}}$:
- If $w[30] = 0$ (prob. $1/2$), $(w + 2^{30}) \oplus w = 2^{30}$, so $\sigma_0(w + 2^{30}) \oplus \sigma_0(w) = \sigma_0(2^{30}) = 2^{27} + 2^{23} + 2^{12}$. Thus $\sigma_0(w + 2^{30}) - \sigma_0(w) = \mathrm{0x087ff000} = 2^{27} + 2^{23} - 2^{12}$ iff $\sigma_0(w)[27]=0, \sigma_0(w)[23]=0, \sigma_0(w)[12]=1$, which are 3 full-rank linear equations over $\mathbb{F}_2$ (containing unique variables $w[2], w[9], w[19]$ independent of $w[30]=0$), giving exact probability $(1/2)\cdot(1/8) = 8/128$.
- If $w[30] = 1$ (prob. $1/2$), $(w + 2^{30}) \oplus w = \mathrm{0xc0000000}$, so $\sigma_0(w + 2^{30}) \oplus \sigma_0(w) = \mathrm{0x19803000}$ (support $\{12,13,23,24,27,28\}$). The unique signed decomposition giving $2^{27} + 2^{23} - 2^{12}$ is $(2^{28} - 2^{27}) + (2^{24} - 2^{23}) + (-2^{13} + 2^{12})$, requiring 6 full-rank affine equations on $\sigma_0(w)[12,13,23,24,27,28]$ independent of $w[30]=1$, giving exact probability $(1/2)\cdot(1/64) = 1/128$.
- Hence $\Pr_{w \sim U}[F_8(w)] = 9/128 = 0.0703125$ identically (also verified exhaustively over all $2^{14} = 16,384$ assignments to the 14 support bits in `r39-algebra-and-id351`: `1,152 / 16,384`, `f8_exact_9_128_ok = 1`). In $2^{82}$ independent `P0b` draws, the number of `F_8`-passing draws is $\mathrm{Bin}(2^{82}, 9/128)$ with mean $1.125 \cdot 2^{78}$, so by Hoeffding's inequality $\Pr[\mathrm{Bin}(2^{82}, 9/128) < 2^{78}] \le \exp(-2 \cdot 2^{82} / 128^2) = \exp(-2^{69})$.

### 3.2 Theorem 1 (`r39_f9_21a_8b_exact`: Exact 100% `W_9` Zero-Borrow Surface)

On the fixed steps 4..15 core, setting `W_0 = a0 + C_w0(CV)`, `W_1 = a1 + h(a0, CV) =: u`, and `W_9 = C_base - h(a0, CV) - u + FIB`, substituting into `W_16 = G_16` gives:
$$\sigma_0(u) - u = \underbrace{\big(G_{16} - \sigma_1(W_{14}) - C_{w0}(\mathrm{CV}) - C_{\mathrm{base}} - h(a_0,\mathrm{CV}) - a_0\big)}_{X_{\mathrm{base}}(a_0, \mathrm{CV})} - \mathrm{FIB} \pmod{2^{32}},$$
$$W_9 = \underbrace{\big(G_{16} - \sigma_1(W_{14}) - C_{w0}(\mathrm{CV}) - a_0\big)}_{A(a_0, \mathrm{CV})} - \underbrace{\sigma_0(u)}_{B(u)} \pmod{2^{32}}.$$
**Elementary Proof (`r39_f9_21a_8b_exact`):** Define
$$\mathrm{projA}_{21,8}(a) := (a \mathbin{\&} \mathrm{0x0003e1f8}) \mid \mathrm{0x7ffc0e07}, \qquad \mathrm{projB}_{21,8}(b) := b_0 \mid (b_0[29]\ll 1) \mid (\overline{b_0[19]}\ll 2) \mid (\overline{b_0[31]}\ll 10),$$
where $b_0 = b \mathbin{\&} \mathrm{0xf77be9f9}$ clears the 8 constrained bits $\{1, 2, 9, 10, 12, 18, 23, 27\}$, fixing $B[9]=B[12]=B[18]=B[23]=B[27]=0$ and setting $B[1]=B[29]$, $B[2]=\overline{B[19]}$, $B[10]=\overline{B[31]}$. Meanwhile $A = \mathrm{projA}_{21,8}(a)$ fixes $A[0..2]=111$, $A[9..11]=111$, $A[12]=0$, $A[18..30]=1^{13}$, $A[31]=0$ (11 free bits $\{3..8, 13..17\} \Rightarrow 2,048$ `a_0`s/CV). Let $W_9 = (A - B) \bmod 2^{32}$:
1. Since $A[0..2] = 111 \ge B[0..2]$, borrows into bits $0..3$ are all $0$, so $W_9[1] = \overline{B[1]} = \overline{B[29]}$ and $W_9[2] = \overline{B[2]} = B[19]$.
2. Since $A[9] = 1, B[9] = 0$, even with incoming borrow $br_9 \in \{0,1\}$ we have $1 - 0 - br_9 \ge 0$, forcing $br_{10} = 0$; then $A[10..11] = 11 \ge B[10..11]$ forces $br_{11} = br_{12} = 0$, giving $W_9[10] = \overline{B[10]} = B[31]$ and $W_9[12] = 0 - 0 - 0 = 0$.
3. Since $A[18] = 1, B[18] = 0$, $br_{19} = 0$; then $A[19..30] = 1^{12} \ge B[19..30]$ forces $br_{19} = \dots = br_{31} = 0$, giving $W_9[k] = \overline{B[k]}$ for all $k \in \{19..30\}$ (in particular $W_9[23] = W_9[27] = 1$, $W_9[19] = \overline{B[19]}$, $W_9[29] = \overline{B[29]}$) and $W_9[31] = (0 - B[31]) \bmod 2 = B[31]$.
4. Adding $\Delta_9 = \mathrm{0xf7801000} \equiv -2^{27} - 2^{23} + 2^{12} \pmod{2^{32}}$ to $W_9$ flips ONLY bits $12$ ($0\to 1$, zero carry), $23$ ($1\to 0$, zero borrow), and $27$ ($1\to 0$, zero borrow), so $W_9' \oplus W_9 = \mathrm{0x08801000}$ and $\sigma_0(W_9') \oplus \sigma_0(W_9) = \sigma_0(\mathrm{0x08801000}) = 2^{26} + 2^{24} + 2^{16}$.
5. Evaluating $\sigma_0(W_9)$ at bits $16, 24, 26$ from (1)–(3) yields $\sigma_0(W_9)[16] = W_9[23] \oplus W_9[2] \oplus W_9[19] = 1 \oplus B[19] \oplus \overline{B[19]} = 0$, $\sigma_0(W_9)[24] = W_9[31] \oplus W_9[10] \oplus W_9[27] = B[31] \oplus B[31] \oplus 1 = 1$, and $\sigma_0(W_9)[26] = W_9[1] \oplus W_9[12] \oplus W_9[29] = \overline{B[29]} \oplus 0 \oplus \overline{B[29]} = 0$. Hence $\sigma_0(W_9') - \sigma_0(W_9) = +2^{26} - 2^{24} + 2^{16} = \mathrm{0x03010000} = T_9$ **universally for all $(a, b) \in \{0,1\}^{32} \times \{0,1\}^{32}$** (Q.E.D.; replayed `32,768/32,768` in `r39-algebra-and-id351` and `3,840/3,840` on fresh CVs in `r39-live-std-iv-pairs`).

### 3.3 Theorem 2 (`rec_r39_B8_b6_u6_cse_exact`, `swar18x14_u6_tag7_emp_4op_exact`, `bit_select256_exact`)

1. **Zero-Branch 6-Bit Carry-Collapse Recovery (`rec_r39_B8_b6_u6_cse_exact`):** Let $B = \sigma_0(u)$ lie in the image of `projB_21a_8b` ($2^{24}$ elements) and satisfy the 6-bit zero-band $(B - u) \mathbin{\&} \mathrm{0x3f} = 0$. Since $B[0..5] = u[0..5]$ is a full-rank 6-equation linear system on the 24-dimensional affine subspace `projB_21a_8b`, the entire domain $D_{B8,b6} = \{u : \sigma_0(u) \in \mathrm{Im}(\mathrm{projB}_{21,8}) \wedge (\sigma_0(u) - u) \mathbin{\&} \mathrm{0x3f} = 0\}$ has exact cardinality $|D_{B8,b6}| = 2^{18} = 262,144$. For every $u \in D_{B8,b6}$, $Y = B - u$ satisfies $Y[0..5] = 0$, so in $B = Y + u \pmod{2^{32}}$ all low carries collapse ($c_0 = \dots = c_6 = 0$, $c_7 = y_6 \land u_6$); propagating $B[k] = y_k \oplus u_k \oplus c_k$ and $c_{k+1} = \mathrm{maj}(y_k, u_k, c_k)$ together with the 8 `projB_21a_8b` linear equations and the 6-bit seed $u_6 = (u_4, u_7, u_{13}, u_{22}, u_{28}, u_{30})$ determines all 32 bits of $u$ via the exact `158`-gate (`118 xor1 + 27 and1 + 13 or1`) circuit exhibited in Section 4.4. Because $|D_{B8,b6}| = 262,144$ is finite, `r39-e2e-claw-kernel` executes an **exhaustive 100% domain verification over ALL `262,144 / 262,144` elements of $D_{B8,b6}$** (`tables_ex_262144_ok = 1`, `0` errors) directly inside the organizer sandbox!
2. **4-Op 256-Bit `18 × 14b` SWAR (`swar18x14_u6_tag7_emp_4op_exact`):** Pack 18 lanes of 14 bits (`slot_s = tag7 | (empty << 7) | (u6 << 8)`) into `sw`, with `T = TAG7_BCAST[tag7]`, `M_SLOT8 = sum_{s=0}^{17} 2^{14s+8}`, `M_TAG_EMP = sum_{s=0}^{17} (0xff << 14s)`. *Elementary proof:* In each lane $s$, masking `(sw ^ T) & M_TAG_EMP` isolates an 8-bit integer $d_s \in [0, 255]$ placed at bits $14s \dots 14s+7$, while `M_SLOT8` places $2^8 = 256$ at bit $14s+8$ (with bits $14s+9 \dots 14s+13$ zero in both operands). Since $0 \le d_s \le 255 < 256$, $256 - d_s \in [1, 256]$ **never borrows from lane $s+1$**, and its bit 8 equals `1` **if and only if** $d_s = 0$, i.e., `tag7_slot == tag7` AND `empty == 0` (Q.E.D.; exhaustively checked over all 256 values of $d_s$ in `r39-algebra-and-id351`, `swar_ex_256_ok = 1`).
3. **Zero-RAM `bit_select256` (`bit_select256_exact`):** *Elementary proof:* The 6-level binary MUX tree `select128 -> select64 -> select32 -> select16 -> select8 -> 7*select1` uses $128+64+32+16+8+7 = 255$ bitwise 2:1 multiplexers ($255 \times 3 = 765$ gates) controlled by bits $7 \dots 0$ of `pos8`, returning `(w256 >> pos8) & 1` identically for all `(w256, pos8)` (Q.E.D.).

### 3.4 Theorem 3 (`stage2_q11_cse_complete/sound`, `r_lut_inc19_exact`, & `O(1)` `a3_2f2[256][8]`)

1. **Exact 11-Bit + 1-Branch Stage-2 Kernel (`stage2_q11_cse`) & Zero-Incrementer `R_LUT[4]` (`r_lut_inc19_exact`):** Setting $u := W_2 = a_2 + C_{w2}$ and $R := (\mathrm{const}_2 - \kappa(a_3)) \bmod 2^{30}$, $W_{17} = G_{17}$ implies $(\sigma_0(u) - u) \bmod 2^{30} = R$, i.e., $z := (u + R) \bmod 2^{30}$ satisfies $z[b] = \sigma_0(u)[b]$ for $b = 0 \dots 29$.
   - *Elementary proof of `sub30_split11_19` + `r_lut_inc19`:* Write $\mathrm{const}_2 = c_{\mathrm{hi}} 2^{11} + c_{\mathrm{lo}}$, $\kappa = k_{\mathrm{hi}} 2^{11} + k_{\mathrm{lo}}$ ($c_{\mathrm{lo}}, k_{\mathrm{lo}} \in [0, 2047]$). Then $c_{\mathrm{lo}} + (\overline{k_{\mathrm{lo}}} \mathbin{\&} \mathrm{0x7ff}) + 1 = c_{\mathrm{lo}} - k_{\mathrm{lo}} + 2^{11}$ has low 11 bits $r_{\mathrm{lo}} = (\mathrm{const}_2 - \kappa) \bmod 2^{11}$ and bit-11 carry $\mathrm{csb} = \mathbf{1}[c_{\mathrm{lo}} \ge k_{\mathrm{lo}}] \in \{0,1\}$. Thus the upper 19 bits equal $r_0 = (c_{\mathrm{hi}} - k_{\mathrm{hi}}) \bmod 2^{19}$ if $\mathrm{csb} = 1$ and $r_{m1} = (c_{\mathrm{hi}} - k_{\mathrm{hi}} - 1) \bmod 2^{19}$ if $\mathrm{csb} = 0$. For each bit $j \in \{0..18\}$, indexing `R_LUT = {0, ~csb, csb, ~0}` by the 2-bit scalar code `(r_0[j] << 1) | r_m1[j]` evaluates to $r_0[j]$ when $\mathrm{csb}=1$ and $r_{m1}[j]$ when $\mathrm{csb}=0$ identically across all 256 lanes (Q.E.D., **zero incrementer ops**!).
   - *Elementary proof of `stage2_q11_cse` completeness & soundness:* Given $u[0..10]$ and $R[0..29]$, $(z[0..10], c_{11}) = \mathrm{add11}(u[0..10], R[0..10])$ fixes $z[0..10]$ and $c_{11}$ uniquely. From $z[b] = u[b+7] \oplus u[b+18] \oplus u[b+3]$, bits $z[0..3]$ uniquely fix $u[18..21]$; branching on $u[14] \in \{0,1\}$ uniquely fixes $u[25] = u[10] \oplus z[7] \oplus u[14]$, which fixes $c_{18} = z[18] \oplus R[18] \oplus u[18]$ (since $z[18] = u[25] \oplus u[4] \oplus u[21]$), propagating carries $c_{19..22}$ and sums $z[19..21]$ and sequentially fixing $u[15..17], z[14], c_{14}, c_{15..18,t}, u[22..24], u[11..13], u[26..28], c_{12..14,t}, u[29..31]$, and $z[22..29]$. Asserting $c_{18,t} = c_{18}$, $c_{14,t} = c_{14}$, and $z[22..29] = \sigma_0(u)[22..29]$ is therefore both **necessary** (completeness: every true solution satisfies all ripple-carry and $\sigma_0$ equations) and **sufficient** (soundness: consistent carries $c_0 \dots c_{29}$ and $z[b] = \sigma_0(u)[b]$ for all $b = 0 \dots 29$ imply $(u + R) \bmod 2^{30} = \sigma_0(u) \bmod 2^{30}$) (Q.E.D.; replayed `16,384/16,384` in `r39-algebra-and-id351`).
2. **Exact `0x2f2**` `O(1)` Partition & `17`-Word `K4_Q_11` Compression:** Enumerating all `2^{24}` `R2`-valid `e7` values yields `2,048` `F_11`-passing `a3`s with `(kap >> 11) & 0x7ff00 == 0x2f200`. Every single one satisfies the `6` `k11` invariants (`k11[0]=1, k11[1]=0, k11[6]=0, k11[8]=1, k11[4]=~k11[5], k11[10]=~k11[9]`), leaving only `5` free `~k11` bits `{2, 3, 5, 7, 9}` (`17` words/block in `K4_Q_11`), and the `2,048` `a3`s partition into **exact `256` spans of constant size `8`** indexed in `O(1)` by `kap_to_2f2_idx(kap)` (`k11` bits `{2,3,7}`, `hi19` bits `{12,14,15}`, `hi2` bits `{30,31}`; verified exhaustively during table construction in `r39-e2e-claw-kernel`).
3. **Paired `0x34` `BM1` Identity:** For every `X_val` with `(X_val & 0x7f) == 0x74` (`X_val[6] == 1`) and any paired `(...b4, ...f4)` coset pair (`fib_f4 = fib_b4 + 0x40`), `X_val - fib_b4` and `X_val - fib_f4` differ ONLY in bit `6` (zero borrow into bit 7!). Because `h1(x) = (((x << 2) >> 9) ^ ((x << 2) >> 20)) & 0x1fffff` reads ONLY bits `7..29` of `x`, `h1(X_val - fib_b4) == h1(X_val - fib_f4)` identically (Q.E.D.; replayed `256/256` in `r39-e2e-claw-kernel`).

---

## 4. Complete Freestanding Architecture, Unified `<= 1 MiB` Memory Audit & Exhibited Code (`P0..P4`)

All phases execute sequentially in a single freestanding, integer-only, zero-malloc, zero-FP, zero-libc address space of **32,768 aligned 256-bit words (`0x0000..0x7fff` = `1,048,576 B = 2^{20} B = 1 MiB`)**.

### 4.1 Exact Static Memory Map (`<= 970,252 B <= 1,048,576 B = 2^{20} B`)

| Word Addr Range (`256b` words) | Resident Object | Dimensions | Bytes |
| --- | --- | --- | ---: |
| `0x0000..0x1fff` | `BM1` (Level-1 paired coset-invariant Bloom filter) | `8,192` words (`2^{21}` bits) | `262,144` |
| `0x2000..0x2fff` | `BM2` (Level-2 orthogonal bit-`[6..29]` Bloom filter) | `4,096` words (`2^{20}` bits) | `131,072` |
| `0x3000..0x307f` | `TAG7_BCAST` (`128` 18×14b broadcast `tag7` words) | `128` words | `4,096` |
| `0x3080..0x3085` | `R_LUT[4]` (`0x3080..0x3083`) + `MASK256[2]` (`0x3084..0x3085`) | `6` words | `192` |
| `0x3200..0x32ff` | `a3_2f2` (`256` constant-size-`8` `0x2f2**` spans, 1 word/span) | `256` words | `8,192` |
| `0x3400..0x361f` | `K4_Q_11` (`32` tight 17-word blocks × `17` words) | `544` words | `17,408` |
| `0x3d00..0x3d11` | `CosetSched[18]` (`18` cosets × 1 aligned word = `32 B`/coset) | `18` words | `576` |
| `0x3f80..0x3f87` | `OUTBUF[8]` (fixed-address collision output buffer) | `8` words | `256` |
| `0x4000..0x7fff` | `u_tab` (`16,384` buckets × `18` `14b` SWAR slots = 1 word/bucket) | `16,384` words | `524,288` |
| **Subtotal Static Tables** | | **`29,632` words** | **`948,224` (`926.00 KiB`)** |
| Unused gaps (`0x3086..0x31ff`, `0x3300..0x33ff`, `0x3620..0x3cff`, `0x3d12..0x3f7f`) | Online bit-sliced registers (peak `128` words = `4,096 B`) + compile-time-named scalar regs `sa2_0..31,sa3_0..31` (`256 B`), `coset_0..17` (`72 B`), `b0/cv/mx/my/ar/er` (`336 B`), 13 cap counters + `u256 win_idx` + `oob_ok` + temps (`496 B`) + RO constants incl. 56 B `id=351` advice + `M_SLOT8/M_TAG_EMP/NLANE_BIT[8]` (`860 B`) -> subtotal non-code RAM `6,116 B`; remaining arena headroom for freestanding code is **`94,236 B` (`92.03 KiB`)**, >`5.9x` our compiled C kernel (`<= 15,912 B` allowance; even a `64 KiB` resident code allowance keeps peak RAM `<= 1,019,876 B < 2^{20} B`) | `<= 689` of `3,136` free words (at `15.5 KiB` code) | `<= 22,028` (`21.51 KiB`) |
| **Total Peak Memory (`P0..P4`)** | **Tables + advice + registers + stack + constants + code** | **`<= 30,321 / 32,768` words** | **`<= 970,252 B` (`947.51 KiB`, `>= 76.49 KiB` headroom)** |

**Sequential Phase Peak Reuse (`P0..P3` — Zero Preprocessing Memory Exemption):**
- `P0` (`P0a` Table-10 flat-array iterative DFS reusing `BM1` 256 KiB scratch + `P0b` `< 4 KiB` register-only state): peak `<= 280 KiB`.
- `P1` writes `a3_2f2[256]` (`8 KiB`) directly using `span_cnt[256]` (`256 B`) + `span_kap[256]` (`1 KiB`) in `BM1`: peak `<= 40 KiB` (**zero heapsort, zero `a3_tab`, zero `kap_spans`**!).
- `P2` reuses `u_tab` (`0x4000..0x7fff`, 512 KiB) for exact `cnt[131072]` (`512 KiB` in `P2a`) and then `pairs[1024]` + `reach[33][2][2]` (`<= 8 KiB` in `P2b`): peak `<= 580 KiB`.
- `P3` initializes `TAG7_BCAST`, `R_LUT`, `MASK256`, `BM1`, `BM2`, `u_tab` in place (`insert_slot14` scans the 18 14-bit slots of `MEM[0x4000 | buck]` directly for `empty == 1` with **zero `g_ucnt` scratch RAM**): peak `<= 970,252 B <= 2^{20} B`.

### 4.2 Concrete Exhibited Preprocessing (`P0` Advice Construction + 100% Deterministic `P1..P3`)

All preprocessing is completely exhibited in freestanding integer-only operations (zero FP, zero libc/alloc/`qsort`, zero unexhibited bodies). Deterministic `P0a + P1 + P2 + P3` are charged at `integer_caps_by_width[64].signed_divide = 50,099` (dominating every integer, 256b word-RAM, and load/store cap `<= 50,099`); register-only unrolled `P0b` is charged in exact operation classes (its `17 * 2^{78} + 2` branches on `equal32` results in direct component `preproc_p0b_branch_if` at `wasm.control.branch_if = 192`, its `add256` and `uorder256` in `preproc_p0b_add256` at `add-mod-2^256 = 1,274` and `preproc_p0b_uorder256` at `unsigned-order256 = 1,021`, its `17 * 2^{78} + 2` branches on `uorder256` results and the `2^{78} - 7` headroom in `preproc_p0b_ctrl_u256` at `conditional-branch256 = 1,532`, Appendix G.P0b; `preproc_p0b_u32_ops` at `integer_caps_by_width[32].add = 154`, random draws in `owr_rand256 = 0`, compressions in `target_compressions` at `N = 67,133`):

```text
PHASE P0 (100% Exhibited 2-Stage Offline Advice Constructor P0a + P0b; <= 256 KiB RAM in BM1):
  // Fixed Table-10 differential & L2 constants (runtime advice fields per the field map of Appendix G.ADV, 492 B <= 512 B; the Table-10 masks are P0a program constants, G.ADV):
  //   DELTA[8..15], dA[8..18], dE[8..18] (Section 3.1), E8_L2 = 0x899478a0, E9_L2 = 0xb227eff1,
  //   L2_E_BASE = (0x9e2a27e9, 0xef0198e0, 0xbc4a3990, 0xa87db919), Table-10 masks (A_FM, A_FV, A_XV, E_FM, E_FV, E_XV)[8..18].
  // Stage P0a (100% Exhibited Flat-Array Iterative Bit-Serial DFS Table-10 Core Enumeration; CAP_P0a = 2^47 ops at sdiv64):
  //   Reuse BM1[0x0000..0x1fff] (256 KiB) as explicit flat iterative DFS stack stk[0..4095] (64 B/frame = 256 KiB).
  //   EVERY block is literally metered in u64 p0a_ops BEFORE execution and halts via goto p0a_done whenever p0a_ops + charge > 2^47.
  u64 p0a_ops = 64; best_score = 0; best_core = 0;
  for e_idx = 0 .. 511:
    if (p0a_ops + 512 > 2^47) goto p0a_done; p0a_ops += 512;
    (E10, E11, E12, E13) = scatter_9free_L2(e_idx);          // Section 4.4 (18 u32 ops)
    if (!cell_ok_e10_13(E10, E11, E12, E13)) continue;       // Section 4.4 (<= 40 u32 ops)
    sp = 0; stk[sp++] = zero_dfs_frame();                    // Section 4.4 (<= 44 u32/mem ops)
    while (sp > 0):
      if (p0a_ops + 4096 > 2^47) goto p0a_done;
      fr = stk[--sp]; p0a_ops += 4096;
      if (fr.b == 32):
        if (!recover_and_verify_core(fr, E10, E11, E12, E13, &cand_core)) continue; // Section 4.4 (<= 650 capped ops)
        score = count_valid_a3_prefix(cand_core, &p0a_ops);  // Section 4.4: meters +128 ops/iter inside p0a_ops <= 2^47!
        if (p0a_ops + 128 > 2^47) goto p0a_done;
        if (score > best_score): best_score = score; best_core = cand_core;
      else:
        for assign = 0 .. 255:
          if (p0a_ops + 256 > 2^47) goto p0a_done; p0a_ops += 256;
          if (step14_17_bit_transition(fr, assign, &child) && sp < 4096): stk[sp++] = child;
  p0a_done:;

  // Stage P0b (100% Register-Only Unrolled 39-Step SFS Certification; ZERO arrays, ZERO RAM loads/stores):
  //   All working words (m0..m15, mp8..mp12, a0..a7, e0..e8, cv0..cv7, d0..d7, dp0..dp7) are compile-time-named scalar u32 registers.
  //   Varying (m3..m7) uniformly and m8 in F8 leaves A[4..17], E[5..17], W[9..17], dW[16..23], dA[17]=0, dE[18]=0, dA[18]=0xc0000000 invariant.
  u256 h_p0b = 0; u256 trial = 0;
  while (trial < 2^82):                                      // 1 uorder256 (1,021) + 1 cbranch256 (1,532)
    trial = trial + 1;                                       // 1 add-mod-2^256 (1,274)
    R = independent_uniform_random256();                     // <= 2^82 rand256 draws total (0 gates; 192 bits for m3..m8)
    (m3, m4, m5, m6, m7, m8) = unpack_6x_u32(R);             // fixed bit-slice wiring = 0 gates
    if (!f8_ok(m8)) continue;                                // 7 u32 ops (1 add32, 1 sub32, 4 xor32, 1 equal32) + 1 cbranch256
    if (h_p0b + 2 > 2^79) break;                             // 1 add256 + 1 uorder256 + 1 cbranch256 (hard cap <= 2^78 pairs = 2^79 H)
    h_p0b = h_p0b + 2;                                       // 1 add256
    mp8 = m8 + 0x40000000; mp9 = m9 + 0xf7801000; mp10 = m10 + 0xc0000000; mp11 = m11 + 0x0601dcd4; mp12 = m12 + 0xffefe800; // 5 add32
    e4 = e8 - a4 - S1(e7) - ch(e7, e6, e5) - K39_8 - m8;     // 5 sub32, 3 xor32, 2 and32 = 10 u32 ops
    (a3, e3)   = invert_step_reg(a7, a6, a5, a4, e7, e6, e5, e4, m7, K39_7); // 8 unrolled calls x 19 = 152 u32 ops
    (a2, e2)   = invert_step_reg(a6, a5, a4, a3, e6, e5, e4, e3, m6, K39_6);
    (a1, e1)   = invert_step_reg(a5, a4, a3, a2, e5, e4, e3, e2, m5, K39_5);
    (a0, e0)   = invert_step_reg(a4, a3, a2, a1, e4, e3, e2, e1, m4, K39_4);
    (cv0, cv4) = invert_step_reg(a3, a2, a1, a0, e3, e2, e1, e0, m3, K39_3);
    (cv1, cv5) = invert_step_reg(a2, a1, a0, cv0, e2, e1, e0, cv4, m2, K39_2);
    (cv2, cv6) = invert_step_reg(a1, a0, cv0, cv1, e1, e0, cv4, cv5, m1, K39_1);
    (cv3, cv7) = invert_step_reg(a0, cv0, cv1, cv2, e0, cv4, cv5, cv6, m0, K39_0);
    (d0..d7)   = compress39((cv0..cv7), (m0..m15));          // +1 target compression
    (dp0..dp7) = compress39((cv0..cv7), (m0..m7, mp8..mp12, m13..m15)); // +1 target compression
    eq = (d0==dp0)&(d1==dp1)&(d2==dp2)&(d3==dp3)&(d4==dp4)&(d5==dp5)&(d6==dp6)&(d7==dp7); // 8 equal32 + 7 and32 = 15 u32 ops
    if (eq) break;                                           // 1 cbranch256
  // Exact P0b worst-case op counts (ZERO RAM loads/stores):
  //   u256/branch ops (all caps <= 1,532 = cbranch256):
  //     cbranch256: 2*2^82 + 2*2^78 + 3 = 34*2^78 + 3; add256: 2^82 + 2*2^78 + 1 = 18*2^78 + 1; uorder256: 2^82 + 2^78 + 2 = 17*2^78 + 2;
  //     total = 69*2^78 + 6 (+ 1 startup branch = 69*2^78 + 7) <= 70 * 2^78 charged at cbranch256 = 1,532!
  //   u32 ops (all caps <= 154 = int32.add):
  //     7*2^82 + 182*2^78 + 15 (startup check) = 294*2^78 + 15 <= 295 * 2^78 charged at int32.add = 154!
  // Direct Mode-3 exact-schedule SMC (p_p0b >= 2^-74.4655) gives Pr[P0b fails] <= exp(-11.588) < 9.28e-06 << eps_prep = 0.001.
  // Runtime startup: load the 56-byte id=351 core advice (Section 3.1) and verify compress39(CV_351, MP_351) == compress39(CV_351, M_351) (+2 H in target_compressions; 15 u32 + 1 cbranch256 included above; the advice and RO-constant reads, their address supply, alignment and extraction, and the derived scalars are charged in startup_adv_* and startup_derive_u32, Appendix G.ADV).

PHASE P1 (100% Deterministic O(1) a3_2f2[256][8] Direct Builder, CAP_P1 = 2^33 ops at sdiv64, <= 40 KiB RAM, ZERO sort):
  e7_base = A7 - S0(A6) - maj(A6, A5, A4); c_e6_base = A6 - S0(A5);
  for s = 0 .. 255: span_cnt[s] = 0; span_kap[s] = 0; MEM[0x3200 | s] = u256(0);
  for idx = 0 .. 2^24 - 1:                                   // 2^24 x <= 139 capped ops < 2^31.13 < CAP_P1 = 2^33 (G.ADV.1)
    e7 = scatter_24bits_with_R2(idx); a3 = e7 - e7_base;     // Section 4.4 (48 u32 ops + 1 sub32)
    w11 = E11 - A7 - e7 - S1(E10) - ch(E10, E9, E8) - K39[11];
    if (!f11_ok(w11)) continue;
    kap = kap_of(a3); if (((kap >> 11) & 0x7ff00) != 0x2f200) continue;
    sidx = kap_to_2f2_idx(kap);                              // Section 4.4 exact 8-bit bijection
    if (span_cnt[sidx] == 0) span_kap[sidx] = kap;
    if (span_cnt[sidx] < 8): store_a3_2f2(sidx, span_cnt[sidx], a3); span_cnt[sidx]++; // Section 4.4 (18 ops)
  // Exact op bound: <= 2^24 x 139 + 2,316 < 2^31.13 < CAP_P1 = 2^33 capped int/mem ops. Deterministic: Pr[P1 succeeds] = 1.

PHASE P2 (100% Deterministic Top-9 Paired 0x34 Cosets (K=18), 32 Shared 17-Word K4_Q_11 Blocks & CosetSched[18], CAP_P2 = 2^58 ops at sdiv64, <= 580 KiB RAM in u_tab):
  // P2a: Exact deterministic 128-slice enumeration over ALL 2,048 x 2^32 = 2^43 (a2, a3) pairs in a3_2f2 (cnt[131072] = 512 KiB in u_tab):
  for j = 0 .. 8: top9[j].score = 0; top9[j].pair_base = 0;
  for r = 0 .. 127:                                          // 128 x 2,048 x 2^32 = 2^50 steps x <= 48 ops <= 2^56 ops
    for k = 0 .. 131071: cnt[k] = 0;
    for sidx = 0 .. 255:
      kap = span_kap[sidx];
      for q = 0 .. 7:
        a3 = unpack_lane32(MEM[0x3200 | sidx], q); e7 = a3 + e7_base; c6 = c_e6_base - maj(A5, A4, a3);
        for a2 = 0 .. 2^32 - 1:
          e6 = a2 + c6;
          if (((e6 >> 30) & 1) != ((e7 >> 30) & 1)) continue;
          if (!f10_ok(kap - a2)) continue;
          fib = maj(A4, a3, a2) - ch(E8, e7, e6);
          if ((fib & 0x3f) != 0x34) continue;
          if (((fib >> 23) & 0x7f) == r): cnt[(fib >> 6) & 0x1ffff]++;
    for pk = 0 .. 65535:                                     // 65,536 (...b4, ...f4) pairs per r (bit 7==1: pk&1==1)
      if ((pk & 1) == 0) continue;
      sc = cnt[2 * pk] + cnt[2 * pk + 1]; pbase = (r << 23) | (pk << 7) | 0x34;
      // Linear scan over 9 entries to maintain top-9 pairs (<= 48 ops):
      mn = 0; for j = 1 .. 8: if (top9[j].score < top9[mn].score) mn = j;
      if (sc > top9[mn].score): top9[mn].score = sc; top9[mn].pair_base = pbase;
  // Concrete insertion sort of top9[0..8] descending -> COSETS[0..17] (<= 81 x 16 ops):
  for i = 1 .. 8:
    key = top9[i]; j = i;
    while (j > 0 && top9[j - 1].score < key.score): top9[j] = top9[j - 1]; j--;
    top9[j] = key;
  for p = 0 .. 8: COSETS[2*p] = top9[p].pair_base; COSETS[2*p + 1] = top9[p].pair_base | 0x40;
  // P2b: Exact deterministic K4_Q_11[32] & CosetSched[18] builder (100% concrete helper build_p2b_q11 in Section 4.4, ZERO qsort):
  nq11_blks = 0;
  for ci = 0 .. 17: build_p2b_q11(ci, COSETS[ci], &nq11_blks); // <= 18 x 2^23 x 6,200 < 2^40 ops (G.ADV.1)
  // Exact op bound: <= 2^55.21 (P2a scan) + 2^26.33 (cnt[] zeroing) + 2^28.75 (pair scan) + 2^11 (sort) + 2^40 (P2b) < 2^55.3 < CAP_P2 = 2^58 capped int/mem ops. Deterministic: Pr[P2 succeeds] = 1.

PHASE P3 (100% Deterministic u_tab[16384] 18x14b, BM1, BM2, TAG7_BCAST[128], R_LUT[4], MASK256[2], CAP_P3 = 2^34 ops at sdiv64, 0 extra scratch):
  build_s0_inv_cols(s0_inv_cols);                            // Section 4.4 concrete 32x32 GF(2) Gauss-Jordan (<= 2^14.3 ops)
  MEM[0x3080] = u256(0); MEM[0x3083] = ~u256(0);             // R_LUT[0]=0, R_LUT[3]=~0
  MEM[0x3084] = u256(0); MEM[0x3085] = ~u256(0);             // MASK256[0..1]
  for t = 0 .. 127:                                          // TAG7_BCAST[0..127] (<= 128 x 126 x 20 < 2^18.3 ops, loops not unrolled)
    w = u256(0);
    for s = 0 .. 17: for k = 0 .. 6: if ((t >> k) & 1) w = w | onehot256(14*s + k);
    MEM[0x3000 | t] = w;
  for wa = 0x0000 .. 0x1fff: MEM[wa] = u256(0);              // zero BM1 (8,192 words)
  for wa = 0x2000 .. 0x2fff: MEM[wa] = u256(0);              // zero BM2 (4,096 words)
  empty_word = u256(0); for s = 0 .. 17: empty_word = empty_word | onehot256(14*s + 7);
  for wa = 0x4000 .. 0x7fff: MEM[wa] = empty_word;           // initialize all 18 slots/bucket to empty bit 7 = 1 (<= 2^18 ops)
  for b_idx = 0 .. 2^24 - 1:                                 // 2^24 x <= 550 capped ops = 9.23e9 < CAP_P3 = 2^34 = 1.72e10 ops (G.ADV.1)
    B = projB_21a_8b_from_24bit(b_idx); u = s0_inv(B, s0_inv_cols); Y = B - u; // Section 4.4
    if ((Y & 0x3f) != 0) continue;
    buck = (Y >> 6) & 0x3fff; tag7 = (Y >> 23) & 0x7f; u6 = pack_u6(u);
    if (insert_slot14(buck, tag7 | (u6 << 8))):              // Section 4.4 (145 capped ops, zero g_ucnt RAM)
      t1 = Y << 2; h1 = ((t1 >> 9) ^ (t1 >> 20)) & 0x1fffff; set_bit(0x0000, h1);
      v24 = (Y >> 6) & 0xffffff; h2 = (v24 ^ (v24 >> 5) ^ ((v24 & 0x7f) << 13)) & 0xfffff; set_bit(0x2000, h2);
  // Exact op bound: <= 2^19 + 2^24 * 550 < 2^33.11 < CAP_P3 = 2^34 capped ops. Deterministic: Pr[P3 succeeds] = 1.
```

Total preprocessing caps charged in `gate-ledger.json` (`P0a`, `P0b`, `P1`, `P2`, `P3`, zero memory exemption, peak `<= 970,252 B <= 2^{20} B`):
- Deterministic core enum & setup (`preproc_det_ops = CAP_P2 + CAP_P0a + CAP_P3 + CAP_P1 = 2^{58} + 2^{47} + 2^{34} + 2^{33} = 288,371,139,409,870,848` ops) at `signed_divide[64] = 50,099`: `14,447,105,713,295,119,613,952` gates.
- `P0b` 100% register-only unrolled SFS certification (`70 × 2^{78}` `u256`/branch slots covering all `69 × 2^{78} + 7` `u256`/branch ops, split exactly: `17 × 2^{78} + 2` branches on `equal32` results at `branch_if = 192`, `18 × 2^{78} + 1` `add256` at `1,274`, `17 × 2^{78} + 2` `uorder256` at `1,021`, `18 × 2^{78} - 5` (`17 × 2^{78} + 2` branches on `uorder256` results + `2^{78} - 7` headroom) at `conditional-branch256 = 1,532`, Appendix G.P0b; `preproc_p0b_u32_ops = 295 × 2^{78}` at `integer_caps_by_width[32].add = 154`, covering all `294 × 2^{78} + 15` `u32` ops): `35,227,796,152,115,390,493,644,288,136` gates.
- Target compressions (`P0b` `2^{79}` + `2` runtime `id=351` witness checks = `604,462,909,807,314,587,353,090` at `N = 67,133`): `40,579,408,524,094,450,192,774,990,970` gates.
- Combined preprocessing total: `B_preproc = 75,807,219,123,315,553,981,543,572,396` gates (including the one-time startup charge of `4,679,338` gates, Appendix G.ADV) (**`preprocessing_log2 = 80.086111`**, `0.457%` of `B_total`).
- Fresh random draws (`P0b`): `2^{82}` at `independent-uniform-random256 = 0` gates.

### 4.3 Exhibited Online Attack (`P4`, `G_WIN` I.I.D. Fresh-Coin Super-Windows, `W_CV = 24,576`, `<= 1` Good Pair/CV)

Every Super-Window (`W_CV = 24,576` independent uniform random 512-bit first blocks) enforces **13 literal hard caps** with **immediate window abort (`goto end_window;`)** AND **stops each CV immediately after testing its 1st verified good pair (`goto done_cv;`)**. Every dynamic 256-bit gate-RAM read/write uses `load256_latched` / `store256_latched` (bounds comparison + clamped `select32` + sticky `oob_ok` latch, plus explicit `if (!oob_ok) goto end_window;` checks at every `S1` block, `S0`, and before `S13` output stores); `S13` collision outputs use immediate `store256_checked`.

```text
OUTER LOOP (256-bit counter win_idx = 0 .. G_WIN - 1, G_WIN = 204,123,878,291,979,567,104):
  [<= G_WIN + 1 unsigned-order256; <= G_WIN + 2 conditional-branch256 (loop header + final return); <= G_WIN add-mod-2^256]
  Zero 13 64-bit window counters c_band_odd..c_good = 0; u1 oob_ok = 1; // constant zero/one wiring on scalar registers = 0 gates
  // Preloaded compile-time-named scalar u32 registers: coset_0..coset_17 (72 B, 0 RAM reads in S2; loaded once at setup by checked reads charged in startup_adv_*, Appendix G.ADV),
  // sa2_0..sa2_31 and sa3_0..sa3_31 (256 B, 0 dynamic indexing / 0 RAM accesses in S12).
  // Compile-time immediate 256b constants (load-immediate256 = 0): NLANE_BIT_0..7, M_SLOT8, M_TAG_EMP.
  for cvi = 0 .. 24575:                                      // [S0: 24,576 bodies + 1 exit in S0_win_exit_abort]
    (R_lo, R_hi) = independent_uniform_random256() x 2;      // [owr_rand256 += 49,152/window, 0 gates; exact i.i.d. coins!]
    (b0_0..b0_15) = unpack_16x_u32(R_lo, R_hi);              // fixed 32-bit wire slices = 0 gates
    (cv0..cv7) = compress39(FIPS_IV, (b0_0..b0_15));         // [H_win += 24,576 target compressions]
    (C_e0, C_w0, C_h0, C9_star, C_X0, a0_lo3_s, cin3_s, ce3_s, c0x1, c0a1, c4x5, CX0_eff_s) = cv_setup_scalars(cv0..cv7); // Section 4.4 (4 add32, 14 sub32, 11 xor32, 19 and32; charged 13/16/12/21)
    Broadcast C9b[3..30], Ce0b[3..30], cv0x1/cv0a1/cv4x5/cv5b[3..5], CX0eff[0..5], a0_lo3[0..2], cin3_in, ce3_in via 79 bcast256_latched(v>>b, &oob_ok); nC9b[12] = ~C9b[12];
    for blk = 0 .. 7:                                        // [S1: <= 196,608 blocks/window; <= 9 tests/CV in S0]
      for unrolled k in 0..2: nab = ~((blk>>k)&1); cb = (C9_star>>(15+k))&1; t_{15+k} = bcast256_latched(cb^nab, &oob_ok); g_{15+k} = bcast256_latched(cb&nab, &oob_ok); // 9+6=15 and32, 3 xor32, 6 or32
      band_mask = s1_band_mask_bs_331(C9b, nC9b, Ce0b, cv0x1, cv0a1, cv4x5, cv5b, CX0eff, a0_lo3, cin3_in, ce3_in, t15..17, g15..17); // exact 157 xor256, 124 and256, 50 or256 (+ 6 not256)
      if (!oob_ok) goto end_window;                          // explicit per-block OOB trap check (1 equal1 + 1 cbranch256)
      for unrolled limb in {0, 1, 2, 3}:                     // compile-time unrolled; 4 limb exits per block in S1
        m = extract_u64_limb(band_mask, limb);               // fixed 64-bit wire slice = 0 gates
        while (m != 0):                                      // [S2_odd <= 399,000; S2_even <= 399,000]
          bit = ctz64(m); m &= m - 1;
          idx = pack_idx11(blk, limb, bit); A_val = pack_projA21(idx); // fixed bit-concat wiring = 0 gates
          a0_s = C9_star - A_val; e0_s = a0_s + C_e0;
          s0a_s = S0(a0_s); maja_s = maj(a0_s, cv0, cv1); s1e_s = S1(e0_s); che_s = ch(e0_s, cv4, cv5);
          X_val = C_X0 + s0a_s + maja_s + s1e_s + che_s - a0_s;
          if ((X_val >> 6) & 1):                             // [S2_odd: <= CAP_BAND_ODD = 399,000; 9 paired BM1 probes!]
            if (c_band_odd >= CAP_BAND_ODD) goto end_window; c_band_odd++;
            for unrolled p in 0 .. 8:                        // Paired BM1: hit_p covers both coset_{2p} and coset_{2p+1}!
              t1 = (X_val - coset_{2p}) << 2; h1 = ((t1 >> 9) ^ (t1 >> 20)) & 0x1fffff;
              hit_p = bit_select256(load256_latched(h1 >> 8, &oob_ok), lo8(h1));
            bm1_mask = pack_paired18(hit_0..hit_8);          // fixed 18-bit wire concat = 0 gates
          else:                                              // [S2_even: <= CAP_BAND_EVEN = 399,000; 18 BM1 probes!]
            if (c_band_even >= CAP_BAND_EVEN) goto end_window; c_band_even++;
            for unrolled ci in 0 .. 17:
              t1 = (X_val - coset_ci) << 2; h1 = ((t1 >> 9) ^ (t1 >> 20)) & 0x1fffff;
              hit_ci = bit_select256(load256_latched(h1 >> 8, &oob_ok), lo8(h1));
            bm1_mask = pack_18bits(hit_0..hit_17);           // fixed 18-bit wire concat = 0 gates
          while (bm1_mask != 0):                             // [S3: <= CAP_BM1 = 1,622,000; 1 exit in S2_odd/S2_even]
            if (c_bm1 >= CAP_BM1) goto end_window; c_bm1++;
            ci = ctz32(bm1_mask); bm1_mask &= bm1_mask - 1;
            cs_w = load256_latched(0x3d00 + ci, &oob_ok); fib0 = lo32(cs_w); x = X_val - fib0;
            v24 = (x >> 6) & 0xffffff; h2 = (v24 ^ (v24 >> 5) ^ ((v24 & 0x7f) << 13)) & 0xfffff;
            if (bit_select256(load256_latched(0x2000 | (h2 >> 8), &oob_ok), lo8(h2)) == 0) continue;
            if (c_bm2 >= CAP_BM2) goto end_window; c_bm2++;  // [S4: <= CAP_BM2 = 500,000]
            buck = (x >> 6) & 0x3fff; tag7 = (x >> 23) & 0x7f;
            sw = load256_latched(0x4000 | buck, &oob_ok); T = load256_latched(0x3000 | tag7, &oob_ok);
            r = (M_SLOT8 - ((sw ^ T) & M_TAG_EMP)) & M_SLOT8; // exact 4-op 18x14b SWAR (1 xor256, 2 and256, 1 sub256)
            slot_mask = pack_swar18_bits(r);                 // fixed 18-bit wire gather of r[14*s+8] = 0 gates
            if (slot_mask == 0) continue;
            if (c_swar >= CAP_SWAR) goto end_window; c_swar++; // [S4b: <= CAP_SWAR = 250,000]
            while (slot_mask != 0):                          // [S5: <= CAP_SLOT = 276,000; 1 exit in S4b]
              if (c_slot >= CAP_SLOT) goto end_window; c_slot++;
              s = ctz32(slot_mask); slot_mask &= slot_mask - 1;
              u6 = mux18_u6(sw, s);                          // Section 4.4 (17 select8 = 408 gates)
              u = rec_r39_B8_b6_u6_cse(x, u6);               // Section 4.4 (118 xor1, 27 and1, 13 or1 = 158 gates)
              s0u = s0(u); Yu = s0u - u; diff = Yu - x;
              if ((diff & 0xbfffffff) != 0) continue;
              // ZERO S6 F_9 CHECK: Theorem 1 (r39_f9_21a_8b_exact) guarantees F_9(A_val - s0u) == 1 identically!
              if (c_claw >= CAP_CLAW) goto end_window; c_claw++; // [S7: <= CAP_CLAW = 109,000]
              fib = fib0 | select32((diff >> 30) & 1, 0xc0000000, 0);
              h_a0 = C_h0 - s0a_s - maja_s - s1e_s - che_s; a1 = u - h_a0; e1 = cv2 + a1 - s0a_s - maja_s;
              C_w2 = -S0(a1) - maj(a1, a0_s, cv0) - cv5 - S1(e1) - ch(e1, e0_s, cv4) - K39[2];
              const2 = G17_m_s1w15 - u - C_w2; sum2 = (const2 & 3) + 3;
              Broadcast Cw2b[0..10], C2b[2..10], r_lo0, r_lo1, c_sub2 via 23 bcast256_latched(v>>b, &oob_ok); nC2b[6] = ~C2b[6];
              Unpack (hi19_0, hi19_1, blk_st, nb, nt) = unpack_coset_sched(cs_w); n_seen = 0; // fixed wire slices = 0 gates
              for bi = 0 .. nb - 1:                          // [S8: <= CAP_S2BLK = 194,000; 1 exit in S7]
                if (c_s2blk >= CAP_S2BLK) goto end_window; c_s2blk++;
                blk_id = blk_st + bi; base = 0x3400 + (blk_id << 4) + blk_id;
                Load 17 words (a2[0..10], nk_f[0..4], valid) via 17 load256_latched(base + k, &oob_ok);
                (u_lo, r_lo, z_lo, csb, c11, u18..21, t74..96, p_u15..25, p_c18, p_z14, p_s022) = s8_q11_precomp_166(...); // exact 84 xor256, 55 and256, 27 or256 (+ 7 not256)
                store256_latched(0x3081, ~csb, &oob_ok); store256_latched(0x3082, csb, &oob_ok); // R_LUT[1]=~csb, R_LUT[2]=csb
                for ti = 0 .. nt - 1:                        // [S9: <= CAP_S2EV = 291,000; 1 exit in S8]
                  if (c_s2ev >= CAP_S2EV) goto end_window; c_s2ev++;
                  hi19 = select32(ti & 1, hi19_1, hi19_0);
                  r_m1 = ((const2 >> 11) - hi19 - 1) & 0x7ffff; r_0 = (r_m1 + 1) & 0x7ffff;
                  for unrolled j in 0 .. 18:                 // 19 zero-incrementer R_LUT[4] loads!
                    code_j = (((r_0 >> j) & 1) << 1) | ((r_m1 >> j) & 1);
                    R[11 + j] = load256_latched(0x3080 | code_j, &oob_ok);
                  (hit0, ybits0, hit1, ybits1) = s9_stage2_q11_cse_277(R, u_lo, c11, ..., valid); // exact 157 xor256, 67 and256, 53 or256 (+ 4 not256)
                  for unrolled u14_b in {0, 1}:
                    if (hit_{u14_b} != 0):                   // [S10: <= CAP_S2Y = 123,000; 2 not_equal256 + 2 cbranch256 in S9]
                      for unrolled l2 in {0, 1, 2, 3}:       // 4 limb exits charged per S10 (hit!=0 => >=1 iter) + abort headroom in S0_win_exit_abort
                        hm = extract_u64_limb(hit_{u14_b}, l2);
                        while (hm != 0):
                          if (c_s2y >= CAP_S2Y) goto end_window; c_s2y++;
                          m64 = hm & (-hm); hm &= hm - 1;
                          y = extract_32bits_limb(ybits_{u14_b}, l2, m64);
                          a2 = y - C_w2; kap_req = const2 - (s0(y) - y);
                          if (!f10_ok(kap_req - a2)) continue; // f10_ok BEFORE a3_2f2 load!
                          if (c_s2f10 >= CAP_S2F10) goto end_window; c_s2f10++; // [S10b: <= CAP_S2F10 = 9,000]
                          sidx = kap_to_2f2_idx(kap_req); w_a3 = load256_latched(0x3200 | sidx, &oob_ok);
                          (a3_0..a3_7) = unpack_8x_u32(w_a3); a2_c6 = a2 + c_e6_base;
                          for unrolled q in 0 .. 7:          // 8 unrolled constant-span a3 checks!
                            e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                            if (((e6 >> 30) & 1) != ((e7 >> 30) & 1)) continue;
                            if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                            if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12: <= CAP_F10 = 1,500]
                            // 100% compile-time unrolled branch-free dedup over 64 named scalar registers (sa2_0..31, sa3_0..31):
                            dup = 0;
                            for unrolled ds in 0 .. 31:
                              active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                            if (dup != 0) continue;
                            for unrolled ds in 0 .. 31:
                              wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                            n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                            e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                            w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                            if (!f8_ok(w8)) continue;
                            if (c_good >= CAP_GOOD) goto end_window; c_good++; // [S13: <= CAP_GOOD = 128]
                            if (!oob_ok) goto end_window;    // explicit OOB trap guard before any output!
                            ((mx0..mx15), (my0..my15)) = reconstruct_pair_reg((cv0..cv7), a0_s, a1, a2, a3_q);
                            (cv1x_0..7) = compress39((cv0..cv7), (mx0..mx15)); (cv1y_0..7) = compress39((cv0..cv7), (my0..my15)); // [H_win += 2*128]
                            (dx0..dx7)  = compress39((cv1x_0..7), B_2);        (dy0..dy7)  = compress39((cv1y_0..7), B_2);        // [H_win += 2*128]
                            eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                            if (eq):
                              (out0..out7) = pack_8x_256b((b0_0..b0_15, mx0..mx15), (b0_0..b0_15, my0..my15));
                              for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                              return FOUND;                  // +1 cbranch256 explicit return control
                            goto done_cv;                    // +1 cbranch256 explicit 1-per-CV early stop!
    if (!oob_ok) goto end_window;                            // end-of-CV OOB check (S0)
    done_cv:;
  if (!oob_ok) goto end_window;                              // end-of-window OOB check (S0_win_exit_abort)
  end_window:;
return NOT_FOUND;                                            // +1 final cbranch256 (included in outer G_WIN + 2)
```

### 4.4 Complete Exhibited Helper Function Bodies (Zero Omitted Helpers, Zero Prose)

Every single helper called anywhere in `P0..P4` has the exact, self-contained, freestanding integer capped-operation body below (zero prose specifications, zero library calls):

```text
// 1. Differential s0 predicates, SHA-256 bit-wiring rotations/shifts, scalar majority, kap_of(a3) & cv_setup_scalars:
S0(x)         := ((x>>2)|(x<<30)) ^ ((x>>13)|(x<<19)) ^ ((x>>22)|(x<<10));  // fixed wire rotations + 2 xor32
S1(x)         := ((x>>6)|(x<<26)) ^ ((x>>11)|(x<<21)) ^ ((x>>25)|(x<<7));   // fixed wire rotations + 2 xor32
s0(x)         := ((x>>7)|(x<<25)) ^ ((x>>18)|(x<<14)) ^ (x>>3);             // fixed wire rotations/shift + 2 xor32
s1(x)         := ((x>>17)|(x<<15)) ^ ((x>>19)|(x<<13)) ^ (x>>10);           // fixed wire rotations/shift + 2 xor32
maj(x, y, z)  := (x & y) ^ (x & z) ^ (y & z);                // scalar u32: 3 and32, 2 xor32
ch(x, y, z)   := (x & y) ^ (~x & z);                         // scalar u32: 2 and32, 1 xor32
f8_ok(w)      := ((s0(w + 0x40000000) - s0(w)) == 0x087ff000)
f10_ok(w)     := ((s0(w + 0xc0000000) - s0(w)) == 0x087ff000)
f11_ok(w)     := { d = s0(w + 0x0601dcd4) - s0(w); return (d==0x2000be60 || d==0xe000be60 || d==0xdfff3e60); }
kap_of(a3)    := { e7 = a3 + e7_base; c6 = c_e6_base - maj(A5, A4, a3); return E10 - A6 - c6 - S1(E9) - ch(E9, E8, e7) - K39[10]; }
cv_setup_scalars(cv0..cv7): // exact 4 add32, 14 sub32, 11 xor32, 19 and32 (charged 4/16/12/21 in S0_cv_setup)
  C_e0 = cv3 - S0(cv0) - maj(cv0, cv1, cv2); C_w0 = C_e0 - cv3 - cv7 - S1(cv4) - ch(cv4, cv5, cv6) - K39[0];
  C_h0 = -cv6 - K39[1]; C9_star = G16_m_s1w14 - C_w0; C_X0 = C9_star - C_base_c - C_h0;
  diff3 = (C9_star & 7) - 7; a0_lo3_s = diff3 & 7; cin3_s = ~((diff3 >> 31) & 1);
  sum3 = a0_lo3_s + (C_e0 & 7); e0_lo3_s = sum3 & 7; ce3_s = (sum3 >> 3) & 1;
  c0x1 = cv0 ^ cv1; c0a1 = cv0 & cv1; c4x5 = cv4 ^ cv5;
  maj3 = (c0a1 & 7) ^ (a0_lo3_s & (c0x1 & 7)); ch3 = (cv5 & 7) ^ (e0_lo3_s & (c4x5 & 7));
  CX0_eff_s = (C_X0 + maj3 + ch3 - a0_lo3_s + 8) & 0x3f;
  return (C_e0, C_w0, C_h0, C9_star, C_X0, a0_lo3_s, cin3_s, ce3_s, c0x1, c0a1, c4x5, CX0_eff_s);

// 2. Latched/checked 256b gate-RAM loads & stores, bit_select256, mux18_u6 & projections:
load256_latched(wa, &oob_ok): // exact 1 ucomp32 + 1 select32 + 1 and1 + 1 one-word-load256 (222 gates)
  in_b = (wa < 32768); safe_wa = select32(in_b, wa, 0); oob_ok = oob_ok & in_b; return one_word_load256(safe_wa);
store256_latched(wa, val, &oob_ok): // exact 1 ucomp32 + 1 select32 + 1 and1 + 1 one-word-store256 (222 gates)
  in_b = (wa < 32768); safe_wa = select32(in_b, wa, 0); oob_ok = oob_ok & in_b; one_word_store256(safe_wa, val);
store256_checked(wa, val): // exact 1 ucomp32 + 1 select32 + 1 equal1 + 1 cbranch256 + 1 one-word-store256 (414 gates at `branch_if = 192`, Appendix G)
  in_b = (wa < 32768); safe_wa = select32(in_b, wa, 0); if (!in_b) goto end_window; one_word_store256(safe_wa, val);
bcast256_latched(bit, &oob_ok): // exact 1 and32 + 1 or32 + load256_latched (286 gates)
  return load256_latched(0x3084 | (bit & 1), &oob_ok);
bit_select256(w256, pos8): // exact 1 select128 + 1 select64 + 1 select32 + 1 select16 + 1 select8 + 7 select1 (765 gates; 0 RAM)
  h128 = select128(pos8[7], hi128(w256), lo128(w256)); h64 = select64(pos8[6], hi64(h128), lo64(h128));
  h32  = select32 (pos8[5], hi32 (h64),  lo32 (h64));  h16 = select16(pos8[4], hi16(h32),  lo16(h32));
  h8   = select8  (pos8[3], hi8  (h16),  lo8  (h16));
  q0 = select1(pos8[0], h8[1], h8[0]); q1 = select1(pos8[0], h8[3], h8[2]);
  q2 = select1(pos8[0], h8[5], h8[4]); q3 = select1(pos8[0], h8[7], h8[6]);
  p0 = select1(pos8[1], q1, q0); p1 = select1(pos8[1], q3, q2); return select1(pos8[2], p1, p0);
mux18_u6(sw, s): // exact 17 select8 binary tree over the 18 fixed 6-bit slices v[j] = zero_ext8(sw[14*j+8 .. 14*j+13]) (408 gates)
  for unrolled i in 0..7: L1[i] = select8(s[0], v[2*i+1], v[2*i]);
  L1_8 = select8(s[0], v[17], v[16]);
  for unrolled i in 0..3: L2[i] = select8(s[1], L1[2*i+1], L1[2*i]);
  L3_0 = select8(s[2], L2[1], L2[0]); L3_1 = select8(s[2], L2[3], L2[2]);
  L4_0 = select8(s[3], L3_1, L3_0); return select8(s[4], L1_8, L4_0);
pack_projA21(idx): // fixed bit-concat wiring = 0 gates (sets 11 free bits {3..8, 13..17} into 0x7ffc0e07)
  return concat(0#1, 1#13, idx[10..6], 0#1, 1#3, idx[5..0], 1#3);
projB_21a_8b_from_24bit(b_idx): // B8_FREE_BITS[0..23] = 24 set bits of 0xf77be9f9 (exact 54 u32 ops in P3)
  base = 0; for unrolled k in 0..23: base |= (((b_idx >> k) & 1) << B8_FREE_BITS[k]);
  return base | (((base>>29)&1)<<1) | ((((base>>19)&1)^1)<<2) | ((((base>>31)&1)^1)<<10);
pack_u6(u): return ((u>>4)&1)|(((u>>7)&1)<<1)|(((u>>13)&1)<<2)|(((u>>22)&1)<<3)|(((u>>28)&1)<<4)|(((u>>30)&1)<<5);
kap_to_2f2_idx(kap): // exact 8-bit O(1) index into a3_2f2[256] (8 and32, 7 or32 conservatively charged in S10b)
  k_idx = ((kap>>2)&1) | (((kap>>3)&1)<<1) | (((kap>>7)&1)<<2);
  h_idx = ((kap>>12)&1) | (((kap>>14)&1)<<1) | (((kap>>15)&1)<<2);
  return (((kap>>30)&3)<<6) | (h_idx<<3) | k_idx;
extract_32bits_limb(Y[0..31], limb, mask64): // exact 32 and64, 32 not_equal64, 32 or32
  v = 0; for unrolled b in 0..31: v |= (((extract_u64_limb(Y[b], limb) & mask64) != 0) << b); return v;

// 3. Exact zero-branch 6-bit recovery rec_r39_B8_b6_u6_cse (exact 118 xor1 + 27 and1 + 13 or1 = 158 gates; exhaustively checked 262,144/262,144):
rec_r39_B8_b6_u6_cse(Y, u6): // fixed 1-bit slices y6..10, y19..29 = Y[b], (u4,u7,u13,u22,u28,u30) = u6[0..5] (0 gates)
  u2 = u13^u30; u6b = u13^u28^1; u8 = u30; u11 = u22^u4^u7; u20 = u22^u30^1;
  c7 = y6&u6b; p7 = y7^u7; c8 = (y7&u7)|(c7&p7); p8 = y8^u8; c9 = (y8&u8)|(c8&p8);
  u9 = c9^y9; p9 = y9^u9; c10 = (y9&u9)|(c9&p9);
  L_a = c8^u9^u11^p8; u19 = L_a; u15 = L_a^u30; u1 = u15^u4; c19 = u15^u13^y19^1;
  u5 = u9^u13^u22^1; u24 = u9^u13^u6b^y6; u26 = u9^u30;
  p19 = y19^u19; c20 = (y19&u19)|(c19&p19); p20 = y20^u20; c21 = (y20&u20)|(c20&p20);
  L_21 = c21^u24^u28^u7^y21; u21 = L_21; u25 = L_21^u4;
  p21 = y21^u21; c22 = (y21&u21)|(c21&p21); p22 = y22^u22; c23 = (y22&u22)|(c22&p22);
  u23 = c23^u9^u26^u30^y23;
  p23 = y23^u23; c24 = (y23&u23)|(c23&p23); p24 = y24^u24; c25 = (y24&u24)|(c24&p24);
  p25 = y25^u25; c26 = (y25&u25)|(c25&p25); p26 = y26^u26; c27 = (y26&u26)|(c26&p26);
  u27 = c27^u13^u2^u30^y27;
  p27 = y27^u27; c28 = (y27&u27)|(c27&p27); p28 = y28^u28; c29 = (y28&u28)|(c28&p28);
  u29 = c29^u15^u4^y29;
  u0 = c21^c25^u11^u24^u4^u7^y21^y25;
  K_hi = c20^c23^c24^c28^u9^u20^u26^u30^u6b^y20^y23^y24^y28; K_c7 = K_hi^c7^y7;
  u3  = K_c7^c21^u4^y21; u10 = K_c7^u13^u24^u4^u7^1; u12 = c23^u13^u22^u26^y23^1;
  u14 = K_hi^c21^u13^u28^u7^y21^1; u16 = c20^u9^u13^u20^u22^u30^u6b^y20^1;
  u17 = K_c7^c10^u24^u28^u4^u7^y10^1; u18 = K_c7^c25^u11^u24^y25; u31 = c28^c7^u13^u4^u7^y28^y7^1;
  return concat32(u31,u30,u29,u28,u27,u26,u25,u24,u23,u22,u21,u20,u19,u18,u17,u16,u15,u14,u13,u12,u11,u10,u9,u8,u7,u6b,u5,u4,u3,u2,u1,u0);

// 4. Exact 331-op CSA Stage-1 (s1_band_mask_bs_331), 166-op S8 (s8_q11_precomp_166) & 277-op S9 (s9_stage2_q11_cse_277):
s1_band_mask_bs_331(C9b, nC9b, Ce0b, cv0x1, cv0a1, cv4x5, cv5b, CX0eff, a0_lo3, cin3_in, ce3_in, t15..17, g15..17):
  // Exact 157 xor256 + 124 and256 + 50 or256 (+ 6 zero-gate not256 = 337 total; mirrored bit-for-bit in r39-e2e-claw-kernel):
  a0[0..2] = a0_lo3[0..2]; cin = cin3_in;
  for unrolled b in 3..30:
    if (b == 12): a0[b] = nC9b[12]^cin; cin = C9b[12]|cin;
    elif (b in 9..11 or 18..30): a0[b] = C9b[b]^cin; if (b<30) cin = C9b[b]&cin;
    elif (b in 15..17): a0[b] = t_b^cin; cin = g_b|(t_b&cin);
    else: nAb = NLANE_BIT_(b<=8?b-3:(b==13?6:7)); t = C9b[b]^nAb; a0[b] = t^cin; cin = (C9b[b]&nAb)|(t&cin);
  ce = ce3_in;
  for unrolled b in 3..30: t = a0[b]^Ce0b[b]; e0[b] = t^ce; if (b<30) ce = (a0[b]&Ce0b[b])|(t&ce);
  for unrolled b in 0..5: s0a[b] = a0[b+2]^a0[b+13]^a0[b+22]; s1e[b] = e0[b+6]^e0[b+11]^e0[b+25];
  for unrolled b in 3..5: mj[b] = cv0a1[b]^(a0[b]&cv0x1[b]); chv[b] = cv5b[b]^(e0[b]&cv4x5[b]);
  for unrolled b in 0..4: t = s0a[b]^s1e[b]; ls[b] = t^CX0eff[b]; lc[b+1] = (s0a[b]&s1e[b])|(t&CX0eff[b]);
  ls[5] = s0a[5]^s1e[5]^CX0eff[5]; L[0] = ls[0]; L[1] = ls[1]^lc[1]; c = ls[1]&lc[1];
  for unrolled b in 2..4: t = ls[b]^lc[b]; L[b] = t^c; c = (ls[b]&lc[b])|(t&c);
  L[5] = ls[5]^lc[5]^c; na3=~a0[3]; na4=~a0[4]; na5=~a0[5];
  t=mj[3]^chv[3]; us3=t^na3; uc4=(mj[3]&chv[3])|(t&na3); t=mj[4]^chv[4]; us4=t^na4; uc5=(mj[4]&chv[4])|(t&na4); us5=mj[5]^chv[5]^na5;
  X3=L[3]^us3; c4=L[3]&us3; t4=L[4]^us4; s4=t4^uc4; c5a=(L[4]&us4)|(t4&uc4); X4=s4^c4; c5b=s4&c4; X5=L[5]^us5^uc5^c5a^c5b;
  return (~L[0])&(~L[1])&L[2]&(~X3)&X4&X5;

s8_q11_precomp_166(a2[0..10], nk_f[0..4], Cw2b[0..10], C2b[2..10], nC2b[6], r_lo0, r_lo1, c_sub2):
  // Exact 84 xor256 + 55 and256 + 27 or256 (+ 7 zero-gate not256 = 173 total):
  (nk2,nk3,nk5,nk7,nk9) = nk_f[0..4]; nk4=~nk5; nk10=~nk9;
  u_lo[0]=a2[0]^Cw2b[0]; ct=a2[0]&Cw2b[0];
  for unrolled b in 1..10: t=a2[b]^Cw2b[b]; u_lo[b]=t^ct; if (b<10) ct=(a2[b]&Cw2b[b])|(t&ct);
  r_lo[0]=r_lo0; r_lo[1]=r_lo1; csb=c_sub2;
  for unrolled b in 2..10:
    if (b==6): r_lo[6]=nC2b[6]^csb; csb=C2b[6]|csb;
    elif (b==8): r_lo[8]=C2b[8]^csb; csb=C2b[8]&csb;
    else: t=C2b[b]^nk_b; r_lo[b]=t^csb; csb=(C2b[b]&nk_b)|(t&csb);
  z_lo[0]=u_lo[0]^r_lo[0]; c11=u_lo[0]&r_lo[0];
  for unrolled b in 1..10: t=r_lo[b]^u_lo[b]; z_lo[b]=t^c11; c11=(r_lo[b]&u_lo[b])|(t&c11);
  u18=u_lo[3]^u_lo[7]^z_lo[0]; u19=u_lo[4]^u_lo[8]^z_lo[1]; u20=u_lo[5]^u_lo[9]^z_lo[2]; u21=u_lo[10]^u_lo[6]^z_lo[3];
  t74=u_lo[7]^z_lo[4]; t85=u_lo[8]^z_lo[5]; t96=u_lo[9]^z_lo[6]; p_u25=u_lo[10]^z_lo[7]; np_u25=~p_u25;
  p_u15=t74^u_lo[5]^z_lo[8]; p_u16=t85^u_lo[6]^z_lo[9]; p_u17=t96^u_lo[7]^z_lo[10];
  p_u22=u_lo[1]^u18; p_u23=u19^u_lo[2]; p_u24=u20^u_lo[3]; p_c18=u18^u21^u_lo[4]^p_u25; p_z14=u_lo[0]^u21;
  nu18=~u18; nu3=~u_lo[3]; p_s022=u_lo[8]^p_u25; np_s022=~p_s022; return all precomputed bitplanes;

s9_stage2_q11_cse_277(R[11..29], u_lo[0..10], c11, ..., valid):
  // Exact 157 xor256 + 67 and256 + 53 or256 (+ 4 zero-gate not256 = 281 total; exact complete & sound Theorem 3):
  for unrolled b in 18..21: g_b=R[b]&u_b; p_b=R[b]^u_b; c18_0=p_c18^R[18];
  for unrolled u14_b in {0, 1}:
    u25=(u14_b?np_u25:p_u25); c18=(u14_b?~c18_0:c18_0);
    c19=g18|(c18&p18); z19=c19^p19; c20=g19|(c19&p19); z20=c20^p20; c21=g20|(c20&p20); z21=c21^p21; c22=g21|(c21&p21);
    u15=p_u15^z19; u16=p_u16^z20; u17=p_u17^z21; z14=p_z14^u17; c14=(u14_b?~(R[14]^z14):(R[14]^z14));
    c15=(u14_b?(R[14]|c14):(R[14]&c14));
    for unrolled b in 15..17: p_b=R[b]^u_b; z_b=c_b^p_b; c_{b+1}=(R[b]&u_b)|(c_b&p_b); // c18_t = c_18
    u22=p_u22^z15; u23=p_u23^z16; u24=p_u24^z17; u11=u22^t74; u12=u23^t85; u13=u24^t96;
    u26=u22^u_lo[5]^z19; u27=u23^u_lo[6]^z20; u28=u24^u_lo[7]^z21;
    for unrolled b in 11..13: p_b=R[b]^u_b; z_b=c_b^p_b; c_{b+1}=(R[b]&u_b)|(c_b&p_b); // c14_t = c_14
    u29=(u14_b?nu18:u18)^z11; u30=u15^u19^z12; u31=u16^u20^z13;
    for unrolled b in 22..28: p_b=R[b]^u_b; z_b=c_b^p_b; c_{b+1}=(R[b]&u_b)|(c_b&p_b);
    z29=c29^R[29]^u29;
    bad = (c18_t^c18)|(c14_t^c14)|(z22^u29^(u14_b?np_s022:p_s022))|(z23^u30^u_lo[9]^u26)|(z24^u31^u_lo[10]^u27)
        | (z25^u_lo[0]^u11^u28)|(z26^u_lo[1]^u12^u29)|(z27^u_lo[2]^u13^u30)|(z28^(u14_b?nu3:u_lo[3])^u31)|(z29^u_lo[4]^u15);
    hit_{u14_b} = (~bad) & valid; ybits_{u14_b} = (u_lo[0..10],u11..13,u14_b?~0:0,u15..31);
  return (hit0, ybits0, hit1, ybits1);

// 5. Preprocessing helpers (P0a, P0b, P1, P2b, P3 — 100% concrete capped ops, zero prose, zero qsort):
invert_step_reg(ar, ar1, ar2, ar3, er, er1, er2, er3, wr, kr): // pure scalar regs (1 add32, 6 sub32, 7 xor32, 5 and32 = 19 u32 ops)
  t2 = S0(ar1) + maj(ar1, ar2, ar3); t1 = ar - t2;
  return (er - t1, t1 - S1(er1) - ch(er1, er2, er3) - kr - wr);
scatter_24bits_with_R2(idx): e7 = 0x10080000; for unrolled k in 0..23: e7 |= (((idx>>k)&1)<<R2_FREE24[k]); return e7;
scatter_R2_16bit(idx): e7 = 0x10080000; for unrolled k in 0..15: e7 |= (((idx>>k)&1)<<R2_FREE24[k]); return e7;
scatter_9free_L2(e_idx):
  e0 = 0x9e2a27e9|(((e_idx>>0)&1)<<2)|(((e_idx>>1)&1)<<16); e1 = 0xef0198e0|(((e_idx>>2)&1)<<2)|(((e_idx>>3)&1)<<4)|(((e_idx>>4)&1)<<13)|(((e_idx>>5)&1)<<28);
  e2 = 0xbc4a3990|(((e_idx>>6)&1)<<0)|(((e_idx>>7)&1)<<2); e3 = 0xa87db919|(((e_idx>>8)&1)<<10); return (e0,e1,e2,e3);
cell_ok_e10_13(E10,E11,E12,E13):
  for unrolled r in 10..13: ep = E_r + dE_r; if (((E_r & E_FM_r) != E_FV_r) || ((E_r ^ ep) != E_XV_r)) return 0;
  return 1;
zero_dfs_frame(): fr.b=0; fr.ca=0; fr.ce=0; for unrolled i in 0..3: fr.A[i]=0; fr.E[i]=0; return fr;
step14_17_bit_transition(fr, assign, &child):
  b = fr.b; child = fr; child.b = b + 1;
  for unrolled i in 0..3:
    ab=(assign>>i)&1; eb=(assign>>(4+i))&1;
    if (((A_FM[14+i]>>b)&1)&&(ab!=((A_FV[14+i]>>b)&1))) return 0;
    if (((E_FM[14+i]>>b)&1)&&(eb!=((E_FV[14+i]>>b)&1))) return 0;
    sa=ab+((dA[14+i]>>b)&1)+((fr.ca>>i)&1); se=eb+((dE[14+i]>>b)&1)+((fr.ce>>i)&1);
    if ((ab^(sa&1))!=((A_XV[14+i]>>b)&1) || (eb^(se&1))!=((E_XV[14+i]>>b)&1)) return 0;
    child.A[i]|=(ab<<b); child.E[i]|=(eb<<b); child.ca=(child.ca&~(1<<i))|((sa>>1)<<i); child.ce=(child.ce&~(1<<i))|((se>>1)<<i);
  return 1;
recover_and_verify_core(fr, E10, E11, E12, E13, &out):
  for unrolled i in 0..3: A[14+i]=fr.A[i]; E[14+i]=fr.E[i]; AP[14+i]=A[14+i]+dA[14+i]; EP[14+i]=E[14+i]+dE[14+i];
  E[10]=E10; E[11]=E11; E[12]=E12; E[13]=E13; E[9]=E9_L2; E[8]=E8_L2; for unrolled r in 8..13: EP[r]=E[r]+dE[r];
  for r = 17 downto 14:
    t2=S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]); t1=A[r]-t2; A[r-4]=E[r]-t1; W[r]=t1-E[r-4]-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K39[r];
    t2p=S0(AP[r-1])+maj(AP[r-1],AP[r-2],AP[r-3]); t1p=AP[r]-t2p; AP[r-4]=EP[r]-t1p; WP[r]=t1p-EP[r-4]-S1(EP[r-1])-ch(EP[r-1],EP[r-2],EP[r-3])-K39[r];
  if (AP[17]!=A[17]||(WP[16]-W[16])!=0xf7801000||(WP[17]-W[17])!=0xc0000000||WP[15]!=W[15]||WP[14]!=W[14]) return 0;
  dT1_18=dE[14]+(S1(EP[17])-S1(E[17]))+(ch(EP[17],EP[16],EP[15])-ch(E[17],E[16],E[15]));
  dT2_18=(S0(AP[17])-S0(A[17]))+(maj(AP[17],AP[16],AP[15])-maj(A[17],A[16],A[15]));
  if ((dA[14]+dT1_18)!=0 || (dT1_18+dT2_18)!=0xc0000000) return 0;
  for r = 13 downto 8:
    A[r-4]=E[r]-(A[r]-(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]))); AP[r-4]=EP[r]-(AP[r]-(S0(AP[r-1])+maj(AP[r-1],AP[r-2],AP[r-3])));
  for r = 13 downto 12:
    t1=A[r]-(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3])); W[r]=t1-E[r-4]-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K39[r];
    t1p=AP[r]-(S0(AP[r-1])+maj(AP[r-1],AP[r-2],AP[r-3])); WP[r]=t1p-EP[r-4]-S1(EP[r-1])-ch(EP[r-1],EP[r-2],EP[r-3])-K39[r];
  if (WP[13]!=W[13] || (WP[12]-W[12])!=0xffefe800) return 0;
  for r = 8 .. 17:
    if (((A[r]&A_FM[r])!=A_FV[r])||((A[r]^AP[r])!=A_XV[r])||((E[r]&E_FM[r])!=E_FV[r])||((E[r]^EP[r])!=E_XV[r])) return 0;
  out = (A[4..7], E[8..11], W[12..17]); return 1;
count_valid_a3_prefix(core, &p0a_ops):
  cnt = 0; for idx = 0 .. 65535:
    if (*p0a_ops + 128 > 2^47) return cnt; *p0a_ops += 128;
    e7 = scatter_R2_16bit(idx); w11 = core.E11 - core.A7 - e7 - S1(core.E10) - ch(core.E10, core.E9, core.E8) - K39[11];
    if (f11_ok(w11)) cnt++;
  return cnt;
reconstruct_pair_reg((cv0..cv7), a0, a1, a2, a3): // 100% unrolled scalar-reg SSA (0 RAM; exact 24 add32, 76 sub32, 68 xor32, 48 and32, charged 100/100/80/80)
  (ar0..ar11) = (cv3,cv2,cv1,cv0,a0,a1,a2,a3,A4,A5,A6,A7); (er0..er3,er12..er15) = (cv7,cv6,cv5,cv4,E8,E9,E10,E11);
  for unrolled t in 0..7:  er_{4+t} = ar_{4+t} + ar_t - S0(ar_{3+t}) - maj(ar_{3+t}, ar_{2+t}, ar_{1+t});
  for unrolled t in 0..11: mx_t = er_{4+t} - ar_t - er_t - S1(er_{3+t}) - ch(er_{3+t}, er_{2+t}, er_{1+t}) - K39_t;
  (mx12..mx15) = (W12..W15); for unrolled i in 0..15: my_i = mx_i + DELTA_i; return ((mx0..mx15), (my0..my15));
build_s0_inv_cols(cols[32]):
  for j = 0 .. 31: mat[j] = s0(u32(1) << j); cols[j] = u32(1) << j;
  for col = 0 .. 31:
    piv = col; while (piv < 32 && ((mat[piv] >> col) & 1) == 0) piv++;
    if (piv != col): tmp = mat[col]; mat[col] = mat[piv]; mat[piv] = tmp; tmp = cols[col]; cols[col] = cols[piv]; cols[piv] = tmp;
    for r = 0 .. 31: if (r != col && ((mat[r] >> col) & 1)): mat[r] ^= mat[col]; cols[r] ^= cols[col];
unpack_lane32(w256, q): (s0..s7) = unpack_8x_u32(w256); v = s0; for unrolled j in 1..7: v = select32(q == j, s_j, v); return v;
pack_coset_sched(fib0, h0, h1, blk_st, nb, nt): return pack_8x_u32(fib0, h0, h1, blk_st, nb, nt, 0, 0);
unpack_coset_sched(w256): (fib0, h0, h1, blk_st, nb, nt, _, _) = unpack_8x_u32(w256); return (h0, h1, blk_st, nb, nt);
s0_inv(B, cols[32]): u = 0; for j = 0 .. 31: if ((B >> j) & 1) u ^= cols[j]; return u;
onehot256(pos8): limb=pos8>>6; b64=u64(1)<<(pos8&63); for unrolled j in 0..3: L_j=select64(limb==j,b64,0); return pack_4x_u64(L0..L3);
set_bit(base_word, bit_idx): wa = base_word | (bit_idx >> 8); MEM[wa] = MEM[wa] | onehot256(bit_idx & 0xff);
store_a3_2f2(sidx, lane, val):
  wa = 0x3200 | sidx; (s0..s7) = unpack_8x_u32(MEM[wa]);
  for unrolled j in 0..7: s_j = select32(lane == j, val, s_j);
  MEM[wa] = pack_8x_u32(s0..s7);
insert_slot14(buck, val14): // 100% capped ops (zero g_ucnt RAM; scans 18 14-bit slots for empty bit 7 == 1)
  wa = 0x4000 | buck; w = MEM[wa]; written = 0;
  for unrolled s in 0..17:
    emp = ((w >> (14*s + 7)) & 1); do_wr = emp & (~written);
    if (do_wr):
      for unrolled k in 0..13:
        if ((val14 >> k) & 1) w = w | onehot256(14*s + k); else w = w & (~onehot256(14*s + k));
      written = 1;
  MEM[wa] = w; return written;
build_reach_dp(a3, e7, e7_b30, c6, fib, reach[33][2][2]): // 100% concrete capped bit-serial DP (32 x 8 x ~20 ops)
  for b = 0 .. 31: for ce = 0..1: for br = 0..1: reach[b][ce][br] = 0;
  for ce = 0..1: for br = 0..1: reach[32][ce][br] = 1;
  for b = 31 downto 0:
    for ce = 0..1: for br = 0..1: for v = 0..1:
      s6 = v + ((c6>>b)&1) + ce; if (b == 30 && (s6 & 1) != e7_b30) continue;
      d = (((A4>>b)&1)&((a3>>b)&1) | (v & (((A4>>b)&1)|((a3>>b)&1)))) - (((E8>>b)&1)?((e7>>b)&1):(s6&1)) - br;
      if ((d & 1) == ((fib>>b)&1) && reach[b+1][s6>>1][d<0?1:0]): reach[b][ce][br] = 1; break;
build_p2b_q11(ci, fib0, &nq11_blks): // 100% concrete capped-op builder using build_reach_dp + insertion sort (ZERO qsort!)
  for h = 0 .. 7: h_score[h] = 0; h_val[h] = (span_kap[h << 3] >> 11) & 0x7ffff;
  for sidx = 0 .. 255:
    h = (sidx >> 3) & 7; k11 = span_kap[sidx] & 0x7ff;
    for q = 0 .. 7:
      a3 = unpack_lane32(MEM[0x3200 | sidx], q); e7 = a3 + e7_base; e7_b30 = (e7 >> 30) & 1; c6 = c_e6_base - maj(A5, A4, a3);
      for fi = 0 .. 1:
        fib = fib0 | (fi ? 0xc0000000 : 0); build_reach_dp(a3, e7, e7_b30, c6, fib, reach);
        if (reach[0][0][0]) h_score[h]++;
  best0 = 0; for h = 1 .. 7: if (h_score[h] > h_score[best0]) best0 = h;
  best1 = (best0 == 0 ? 1 : 0); for h = 0 .. 7: if (h != best0 && h_score[h] > h_score[best1]) best1 = h;
  nt = (ci < 10 ? 2 : 1); h0 = h_val[best0]; h1 = (nt == 2 ? h_val[best1] : 0); np = 0;
  for sidx = 0 .. 255:
    hi19 = (span_kap[sidx] >> 11) & 0x7ffff; if (hi19 != h0 && (nt < 2 || hi19 != h1)) continue;
    k11 = span_kap[sidx] & 0x7ff;
    for q = 0 .. 7:
      a3 = unpack_lane32(MEM[0x3200 | sidx], q); e7 = a3 + e7_base; e7_b30 = (e7>>30)&1; c6 = c_e6_base - maj(A5, A4, a3);
      for fi = 0 .. 1:
        fib = fib0 | (fi ? 0xc0000000 : 0); build_reach_dp(a3, e7, e7_b30, c6, fib, reach);
        if (!reach[0][0][0]) continue;
        for a2 = 0 .. 2047:
          s6 = a2 + (c6 & 0x7ff); d = (maj(A4, a3, a2) & 0x7ff) - (ch(E8, e7, s6 & 0x7ff) & 0x7ff);
          if ((d & 0x7ff) == (fib & 0x7ff) && reach[11][s6 >> 11][(d >> 31) & 1]):
            pk = (k11 << 11) | a2; dup = 0; for z = 0 .. np - 1: if (pairs[z] == pk) { dup = 1; break; }
            if (!dup && np < 1024): pairs[np++] = pk;
  // Concrete iterative insertion sort of pairs[0..np-1] ascending (ZERO qsort!):
  for i = 1 .. np - 1:
    key = pairs[i]; j = i; while (j > 0 && pairs[j - 1] > key): pairs[j] = pairs[j - 1]; j--; pairs[j] = key;
  nb = (np + 255) >> 8; blk_st = *nq11_blks; if (blk_st + nb > 32) nb = 32 - blk_st;
  MEM[0x3d00 + ci] = pack_coset_sched(fib0, h0, h1, blk_st, nb, nt);
  for bi = 0 .. nb - 1:
    base = 0x3400 + ((*nq11_blks) << 4) + (*nq11_blks); (*nq11_blks)++;
    for w = 0 .. 16: MEM[base + w] = u256(0);
    for lane = 0 .. 255:
      pos = (bi << 8) + lane; if (pos >= np) continue;
      pk = pairs[pos]; a2 = pk & 0x7ff; nk = (~(pk >> 11)) & 0x7ff; oh = onehot256(lane);
      for b = 0 .. 10: if ((a2 >> b) & 1) MEM[base + b] |= oh;
      for k = 0 .. 4:  if ((nk >> NK11_FREE[k]) & 1) MEM[base + 11 + k] |= oh;
      MEM[base + 16] |= oh;
```

---

## 5. Exact Gate-Ledger Operation Matrix (`CAP_TABLES` + Narrow-Condition Branches at `192`, Appendix G)

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of `W_CV = 24,576` Fresh-Coin CVs, `<= 1` Good Pair/CV)

| Site | Exact / Cap Multiplier | Gates / Call | Gates / Super-Window | Share |
| --- | ---: | ---: | ---: | ---: |
| `S0_cv_setup` (`2` `rand256`, `cvi` header, CV + low-3b folding constants, `79` `bcast256_latched`, `blk` `9` tests + `oob_ok` check) | `24,576` | `31,479` | `773,627,904` | `0.96%` |
| `S0_win_exit_abort` (Final `cvi` exit, `oob_ok` check, 13 cap-abort checks + S2-prefix/S4/S10/loop-entry abort headroom) | `1` | `11,634` | `11,634` | `0.00%` |
| `S1_bitslice_band6` (Scalar `blk` bits `15..17` + `6` `bcast256_latched`, exact `331`-op CSA `X_base[0..5]` + `0x34` band, `oob_ok` + `4` limb exits) | `196,608` | `88,337` | `17,367,760,896` | `21.47%` |
| `S2_odd_bm1` (Scalar `X_val` (`X_val[6]==1`), `9` paired `BM1` `load256_latched` + `bit_select256`, `bm1_mask` exit; `+1` join jump over the `else` arm at `branch = 192`, Appendix G.BR.2) | `399,000` | `14,747` | `5,884,053,000` | `7.27%` |
| `S2_even_bm1` (Scalar `X_val` (`X_val[6]==0`), `18` `BM1` `load256_latched` + `bit_select256`, `bm1_mask` exit) | `399,000` | `25,400` | `10,134,600,000` | `12.53%` |
| `S3_bm1_to_bm2` (`ctz32`, `CosetSched` + `BM2` `load256_latched` + `bit_select256` (`h2` strictly bits `6..29`)) | `1,622,000` | `3,239` | `5,253,658,000` | `6.50%` |
| `S4_bm2_swar18x14` (`u_tab` + `TAG7_BCAST` `load256_latched`, 4-op `18×14b` SWAR (`swar18x14_u6_tag7_emp_4op`), `slot_mask` check) | `500,000` | `3,628` | `1,814,000,000` | `2.24%` |
| `S4b_swar_enter` (SWAR hit cap guard + `while (slot_mask != 0)` loop exit) | `250,000` | `1,014` | `253,500,000` | `0.31%` |
| `S5_slot_u6_cse` (`ctz32`, `17`-`select8` `mux18_u6`, zero-branch `158`-op `rec_r39_B8_b6_u6_cse`, `s0(u)-u` coset match) | `276,000` | `2,562` | `707,112,000` | `0.87%` |
| `S7_claw_s2_setup` (Scalar `fib, h_a0, a1, e1, C_w2, const2, sum2` (ZERO `S6`: `100% F_9`!), `23` `bcast256_latched`, `bi` exit) | `109,000` | `10,848` | `1,182,432,000` | `1.46%` |
| `S8_s2_q11_block` (`17` `K4_Q_11` `load256_latched`, exact `166`-op `u_lo/r_lo/z_lo`+CSE, `2` `R_LUT` `store256_latched`, `ti` exit) | `194,000` | `51,187` | `9,930,278,000` | `12.28%` |
| `S9_s2_rlut_eval` (`hi19` select, `19` `R_LUT[4]` `load256_latched` (ZERO incrementer!), exact `277`-op `stage2_q11_cse` (`u14 in {0,1}`); its `2` `hit != 0` branches stay at `conditional-branch256`, Appendix G.BR) | `291,000` | `83,532` | `24,307,812,000` | `30.05%` |
| `S10_s2_y_f10` (`4` limb exits + `32b` limb extract + `a2, kap_req` + `f10_ok(kap_req - a2)` BEFORE `a3_2f2` load) | `123,000` | `11,617` | `1,428,891,000` | `1.77%` |
| `S10b_a3_2f2_check` (`O(1)` `kap_to_2f2_idx` + ONE `a3_2f2[256]` `load256_latched` + `8` unrolled `(e6/e7 bit30, FIB)` checks) | `9,000` | `13,263` | `119,367,000` | `0.15%` |
| `S12_f10_dedup_f8` (100% unrolled branch-free 32-reg `sa2_0..31/sa3_0..31` dedup+insert + `e4, e5, w8` + `f8_ok(w8)`) | `1,500` | `23,896` | `35,844,000` | `0.04%` |
| `S13_good_pair_verify` (`oob_ok` trap check + unrolled scalar-reg `reconstruct_pair_reg` + 8-word digest + 8 `store256_checked` + `return`/`goto done_cv`) | `128` | `41,488` | `5,310,464` | `0.01%` |
| `H_win` (literal 39-step compressions: `24,576` Block-0 + `4 × 128` Block-1/2 verify) | `25,088` | `67,133` | `1,684,232,704` | `2.08%` |
| **Total per Super-Window (`B_win`)** | | | **`80,882,490,602`** | **`100.00%`** |

### 5.1b Exact Per-Site Primitive Counts (Verifiable Row Sums into Section 5.2)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0_cv_setup` | `24,576` | `add32`:13, `and1`:79, `and32`:100, `cbranch256`:11, `equal1`:1, `load256`:79, `or32`:79, `rand256`:2, `select32`:79, `sub32`:16, `ucomp32`:89, `xor32`:12 |
| `S0_win_exit_abort` | `1` | `add32`:5, `and32`:5, `and64`:1, `cbranch256`:26, `ctz64`:1, `equal1`:2, `not_equal32`:3, `not_equal64`:5, `sub32`:2, `sub64`:1, `ucomp32`:3, `ucomp64`:13, `xor32`:7 |
| `S1_bitslice_band6` | `196,608` | `and1`:6, `and256`:124, `and32`:16, `cbranch256`:5, `equal1`:1, `load256`:6, `not_equal64`:4, `or256`:50, `or32`:6, `select32`:6, `ucomp32`:6, `xor256`:157, `xor32`:3 |
| `S2_odd_bm1` | `399,000` | `add32`:5, `add64`:1, `and1`:9, `and32`:15, `and64`:1, `cbranch256`:4, `ctz64`:1, `equal1`:1, `load256`:9, `not_equal32`:1, `not_equal64`:1, `select1`:63, `select128`:9, `select16`:9, `select32`:18, `select64`:9, `select8`:9, `sub32`:11, `sub64`:1, `ucomp32`:9, `ucomp64`:1, `xor32`:16 |
| `S2_even_bm1` | `399,000` | `add32`:5, `add64`:1, `and1`:18, `and32`:24, `and64`:1, `cbranch256`:4, `ctz64`:1, `equal1`:1, `load256`:18, `not_equal32`:1, `not_equal64`:1, `select1`:126, `select128`:18, `select16`:18, `select32`:36, `select64`:18, `select8`:18, `sub32`:20, `sub64`:1, `ucomp32`:18, `ucomp64`:1, `xor32`:25 |
| `S3_bm1_to_bm2` | `1,622,000` | `add32`:1, `add64`:1, `and1`:2, `and32`:4, `cbranch256`:3, `ctz32`:1, `equal1`:1, `load256`:2, `not_equal32`:1, `or32`:1, `select1`:7, `select128`:1, `select16`:1, `select32`:3, `select64`:1, `select8`:1, `sub32`:2, `ucomp32`:2, `ucomp64`:1, `xor32`:2 |
| `S4_bm2_swar18x14` | `500,000` | `add64`:1, `and1`:2, `and256`:2, `and32`:2, `cbranch256`:2, `load256`:2, `not_equal32`:1, `or32`:2, `select32`:2, `sub256`:1, `ucomp32`:2, `ucomp64`:1, `xor256`:1 |
| `S4b_swar_enter` | `250,000` | `add64`:1, `cbranch256`:2, `not_equal32`:1, `ucomp64`:1 |
| `S5_slot_u6_cse` | `276,000` | `add64`:1, `and1`:27, `and32`:2, `cbranch256`:3, `ctz32`:1, `not_equal32`:2, `or1`:13, `select8`:17, `sub32`:3, `ucomp64`:1, `xor1`:118, `xor32`:2 |
| `S7_claw_s2_setup` | `109,000` | `add32`:2, `add64`:1, `and1`:23, `and32`:30, `cbranch256`:2, `load256`:23, `or32`:24, `select32`:24, `sub32`:15, `ucomp32`:24, `ucomp64`:1, `xor32`:7 |
| `S8_s2_q11_block` | `194,000` | `add32`:20, `add64`:1, `and1`:19, `and256`:55, `cbranch256`:3, `load256`:17, `or256`:27, `select32`:19, `store256`:2, `ucomp32`:21, `ucomp64`:1, `xor256`:84 |
| `S9_s2_rlut_eval` | `291,000` | `add32`:2, `add64`:1, `and1`:19, `and256`:67, `and32`:41, `cbranch256`:4, `load256`:19, `not_equal256`:2, `or256`:53, `or32`:38, `select32`:20, `sub32`:2, `ucomp32`:20, `ucomp64`:1, `xor256`:157 |
| `S10_s2_y_f10` | `123,000` | `add32`:1, `add64`:1, `and64`:34, `cbranch256`:7, `equal32`:1, `not_equal64`:37, `or32`:32, `sub32`:5, `sub64`:2, `ucomp64`:1, `xor32`:6 |
| `S10b_a3_2f2_check` | `9,000` | `add32`:9, `add64`:1, `and1`:1, `and32`:88, `cbranch256`:17, `load256`:1, `not_equal32`:16, `or32`:8, `select32`:1, `sub32`:16, `ucomp32`:1, `ucomp64`:1, `xor32`:40 |
| `S12_f10_dedup_f8` | `1,500` | `add32`:4, `add64`:1, `and32`:74, `cbranch256`:3, `equal32`:97, `not_equal32`:1, `or32`:32, `select32`:65, `sub32`:11, `ucomp32`:33, `ucomp64`:1, `xor32`:16 |
| `S13_good_pair_verify` | `128` | `add32`:100, `add64`:1, `and32`:87, `cbranch256`:13, `equal1`:9, `equal32`:8, `select32`:8, `store256`:8, `sub32`:100, `ucomp32`:8, `ucomp64`:1, `xor32`:80 |

### 5.2 Per-Window Primitive Totals (`win_ops`) & Global Attack Totals (`G_WIN = 204,123,878,291,979,567,104`)

Summing exact primitive multiplicities across `S0..S13` gives the per-window counts `W_i(win)` below; the full attack executes at most `G_WIN = 204,123,878,291,979,567,104` i.i.d. fresh-coin Super-Windows plus the 256-bit outer loop counter and `P0..P3`:

| Category ID (`gate-ledger.json`) | Official `caps-v7` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
| --- | --- | ---: | ---: | --- |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `93,350,456` | `G_WIN * 93,350,456` |
| `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `55,546,392` | `G_WIN * 55,546,392` |
| `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `30,491,400` | `G_WIN * 30,491,400` |
| `owr_sub256` | `old_word_ram_primitive_caps.subtract-mod-2^256` | `1274` | `500,000` | `G_WIN * 500,000` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1274` | `0` | `G_WIN` (outer 256b loop counter) |
| `owr_not_equal256` | `old_word_ram_primitive_caps.not-equal256` | `511` | `582,000` | `G_WIN * 582,000` |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1021` | `0` | `G_WIN + 1` (outer 256b loop header) |
| `owr_cbranch256` / `online_branch_if` (direct) / `online_join_branch` (direct) | `old_word_ram_primitive_caps.conditional-branch256` / `wasm.control.branch_if` (caps-v7 L7340) / `wasm.control.branch` (L7339) | `1532` / `192` / `192` | `582,000` / `14,041,566` / `399,000` | `G_WIN * 582,000 + (G_WIN + 1)` (S9 `hit != 0`, outer headers) / `G_WIN * 14,041,566 + 1` / `G_WIN * 399,000` (Appendix G.BR) |
| `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256` | `0` | `49,152` | `G_WIN * 49,152 + 2^{82}` |
| `owr_load256` | `old_word_ram_primitive_caps.one-word-load256` | `0` | `29,481,152` | `G_WIN * 29,481,152` (online `S0..S13`; startup and setup reads in `startup_adv_load256`, Appendix G.ADV) |
| `owr_store256` | `old_word_ram_primitive_caps.one-word-store256` | `0` | `389,024` | `G_WIN * 389,024` |
| `int128_select` | `integer_caps_by_width[128].select` | `384` | `12,395,000` | `G_WIN * 12,395,000` |
| `int64_add` | `integer_caps_by_width[64].add` | `314` | `4,173,628` | `G_WIN * 4,173,628` |
| `int64_sub` | `integer_caps_by_width[64].subtract` | `314` | `1,044,001` | `G_WIN * 1,044,001` |
| `int64_and` | `integer_caps_by_width[64].and` | `64` | `4,980,001` | `G_WIN * 4,980,001` |
| `int64_ctz` | `integer_caps_by_width[64].ctz` | `312` | `798,001` | `G_WIN * 798,001` |
| `int64_not_equal` | `integer_caps_by_width[64].not_equal` | `127` | `6,135,437` | `G_WIN * 6,135,437` |
| `int64_ucomp` | `integer_caps_by_width[64].unsigned_compare` | `253` | `4,173,641` | `G_WIN * 4,173,641` |
| `int64_select` | `integer_caps_by_width[64].select` | `192` | `12,395,000` | `G_WIN * 12,395,000` |
| `int32_add` | `integer_caps_by_width[32].add` | `154` | `10,834,293` | `G_WIN * 10,834,293` |
| `int32_sub` | `integer_caps_by_width[32].subtract` | `154` | `19,839,518` | `G_WIN * 19,839,518` |
| `int32_and` | `integer_caps_by_width[32].and` | `32` | `45,319,469` | `G_WIN * 45,319,469` |
| `int32_or` | `integer_caps_by_width[32].or` | `32` | `23,473,152` | `G_WIN * 23,473,152` |
| `int32_xor` | `integer_caps_by_width[32].xor` | `32` | `22,934,983` | `G_WIN * 22,934,983` |
| `int32_ctz` | `integer_caps_by_width[32].ctz` | `137` | `1,898,000` | `G_WIN * 1,898,000` |
| `int32_equal` | `integer_caps_by_width[32].equal` | `63` | `269,524` | `G_WIN * 269,524` |
| `int32_not_equal` | `integer_caps_by_width[32].not_equal` | `63` | `3,867,503` | `G_WIN * 3,867,503` |
| `int32_ucomp` | `integer_caps_by_width[32].unsigned_compare` | `125` | `30,953,439` | `G_WIN * 30,953,439` |
| `int32_select` | `integer_caps_by_width[32].select` | `96` | `42,762,676` | `G_WIN * 42,762,676` |
| `int16_select` | `integer_caps_by_width[16].select` | `48` | `12,395,000` | `G_WIN * 12,395,000` |
| `int8_select` | `integer_caps_by_width[8].select` | `24` | `17,087,000` | `G_WIN * 17,087,000` |
| `int1_xor` | `integer_caps_by_width[1].xor` | `1` | `32,568,000` | `G_WIN * 32,568,000` |
| `int1_and` | `integer_caps_by_width[1].and` | `1` | `37,321,152` | `G_WIN * 37,321,152` |
| `int1_or` | `integer_caps_by_width[1].or` | `1` | `3,588,000` | `G_WIN * 3,588,000` |
| `int1_equal` | `integer_caps_by_width[1].equal` | `1` | `2,642,338` | `G_WIN * 2,642,338` |
| `int1_select` | `integer_caps_by_width[1].select` | `3` | `86,765,000` | `G_WIN * 86,765,000` |
| `preproc_det_ops` | `integer_caps_by_width[64].signed_divide` | `50099` | `—` (one-time) | `2^{58} + 2^{47} + 2^{34} + 2^{33}` |
| `preproc_p0b_branch_if` (direct) / `preproc_p0b_add256` / `preproc_p0b_uorder256` / `preproc_p0b_ctrl_u256` | `wasm.control.branch_if` / `add-mod-2^256` / `unsigned-order256` / `conditional-branch256` | `192` / `1274` / `1021` / `1532` | `—` (one-time) | `17 * 2^{78} + 2` / `18 * 2^{78} + 1` / `17 * 2^{78} + 2` / `18 * 2^{78} - 5` (sum `70 * 2^{78}`, Appendix G.P0b) |
| `preproc_p0b_u32_ops` | `integer_caps_by_width[32].add` | `154` | `—` (one-time) | `295 * 2^{78}` |
| `target_compressions` | `N = 67,133` (`sha256-r39`) | `67133` | `25,088` | `G_WIN * 25,088 + 2^{79} + 2` |
| `startup_adv_*` / `startup_derive_u32` (ten categories) | Appendix G.ADV | see G.ADV | `—` (one-time) | `4,679,338` gates |
#### Exact Ledger Totals (all categories, including the one-time startup categories `startup_adv_*` and `startup_derive_u32` of Appendix G.ADV):
- `B_total = 16,585,855,667,900,226,925,652,655,238,757` gates (`1.6586e+31` gates).
- `B_total / D = B_total / 59,073 = 280768805848699523058802756.56...`.
- **`time_log2 = ceil_{12}(log2(B_total / 59073)) = 87.859513124412`**.

---

## 6. Empirical Evidence, Exact-Schedule SMC Audit & Unconditional Theorem 4

### 6.1 Organizer-Replayed Deterministic Executable-Consistency Suite (`experiments/manifest.json`)

Four self-contained deterministic stdlib Python 3.12 scripts are replayed by the organizer's isolated `hashsmash-experiments-v1` runner (`<= 7.6s` slowest script, two-run byte-identical). Per harness rules, the organizer checks target hashing on returned pairs and deterministic replay; internal script `observations` are participant-reported execution diagnostics rather than host-verified statistical estimators, so these scripts serve strictly as **executable consistency and bounded cross-validation checks** rather than standalone full-attack probability or cost estimators:
1. `r39-algebra-and-id351`: Replays FIPS 180-4 64-round `'abc'`, the `id=351` 39-step SFS witness and exact steps `4..18` differential trace, `P0a` `L2` 512-tuple membership + `b = 0..31` bit-serial carries + `r = 17..14` backward determinism, `P0b` `(W_3..W_7)` invariance + `s0_inv` bijection (`256/256`), **exhaustive `2^{14} = 16,384`-case verification of `Pr[F_8(W_8)] = 9/128`** (`1,152/16,384`, `f8_exact_9_128_ok = 1`), **exhaustive `256`-case verification of the 18×14-bit SWAR borrow-isolation identity** (`swar_ex_256_ok = 1`), `10/10` pairwise bit-level disjointness of the 5 signed carriers, and all v2 algebraic kernels: `r39_f9_21a_8b_exact` (`32,768/32,768` exact 100% `F_9` + borrow invariants), `rec_r39_B8_b6_u6_cse` (`0` errors), `swar18x14_u6_tag7_emp_4op` (`0` errors), `bit_select256` (`0` errors), `r_lut_inc19` (`0` errors), and `stage2_q11_cse` (`16,384/16,384`, `0` errors).
2. `r39-live-std-iv-pairs`: Replays all 11 FIPS 180-4 39-step intermediate good-pair predicates plus `B_8` and `b_band = 6` membership on 16 distinct 128-byte `(21,8)` Standard-IV 2-block good pairs (8 with `T11 = 0x2000be60`, 8 with `T11 = 0xe000be60`, 16 distinct `0x34` FIBs; submitted under a bounded 1-bit transport predicate strictly for distinctness and target hashing, NOT as full 39-step collisions) plus 240 fresh organizer-seeded Standard-IV first-block CVs checking `W_9` decoupling (`0` errors) and exact `16/16` (`100%`) `F_9` pass rates.
3. `r39-smc-tail-probe`: Executes the **100% schedule-consistent 5-carrier disjoint union** pure-Python reference of the SMC estimator (`smc39_v2_exact_sched_64.c`, zero message-schedule overwrites): checks `10/10` pairwise bit-level disjointness of all 5 signed carriers (`C0_strict`, `a18_un_e18fix`, `e22_nn_e23z`, `e22_un_e23f`, `e20_7`, `carriers_disjoint_10 = 1`) and executes **all 5 carriers independently** through stages `0..4` (`r = 18..22`, using exact bit-mask importance sampling over valid additive transitions) -> exact `s0_inv` bijection `M[3..7]` asserting `expand(M)[16..22] == W[16..22]` and `expand(M')[16..22] == W'[16..22]` bit-for-bit (`sched_exact_ok = 1`) -> strict expansion `W[16..38]` from `M[0..15]` -> row 23 carrier cell on exact `W[23]` -> rows `24..38` -> full `compress39(CV_cand, M) == compress39(CV_cand, M')` check (`verif_fail = 0`) across live `(21,8)` Standard-IV pair #0 (`trial 0`, Modes 1/2/0 with Mode 2 using `projA_21a_8b - projB_21a_8b` `b_band = 6`) and the exact `P0b` `id=351` `(W_3..W_8)` domain (`trial 1`, Mode 3), plus row-18 probes across all 8 embedded live pairs on `trials 2..255`.
4. `r39-e2e-claw-kernel`: Complete executable Python reference of the `<= 1 MiB` capped 1-per-CV `P1..P4` Double-Claw v2 engine: builds the **exact full-scale `<= 1 MiB` static tables from scratch** (`a3_2f2[256][8]`, `32` `TightBlk17` `K4_Q_11` blocks, `250,888/262,144`-entry `u_tab` in C-identical order, `BM1`, `BM2`; `948,224 B` static tables `<= 2^{20} B` peak), executes a **100% exhaustive `262,144 / 262,144` bit-sliced verification of `rec_r39_B8_b6_u6_cse`** across its entire `B_8 cap b_band=6` domain (`tables_ex_262144_ok = 1`), checks Paired `BM1` (`256/256`), 256-lane `331`-op CSA Stage-1 vs scalar (`0` mismatches), all 13 hard-cap immediate-abort checks (`cap_aborts_13 = 13`), planted recovery with `done_cv` 1-per-CV early stop, a **13/13 bit-exact cross-replay of the first `1,024` CVs of Held-Out Window `10000` from `bench_r39_v2_final.c`** (matching all 13 C counters `[16219, 16337, 65866, 20332, 10002, 10995, 4312, 7668, 11431, 4791, 341, 22, 5]` and all 5 live Standard-IV good pairs, `win10000_1024_13exact = 1`), AND an **unplanted, organizer-seeded natural-distribution live yield run** of `1,024` fresh uniform Standard-IV first-block CVs (`4` CVs/trial × `256` trials, verifying every discovered pair through full `compress39` and all 11 predicates with `nat_live_vfail = 0`).

### 6.2 Participant-Reported Held-Out Live 1-Per-CV Benchmark (`2,048` Windows = `50,331,648` Uniform 512-Bit `B_0` CVs)

After freezing all 13 hard caps, we ran the exact `<= 1 MiB` `1-good-pair-per-CV` (`goto done_cv;`) Double-Claw v2 engine (`bench_r39_v2_final.c`, `W_CV = 24,576`, `K = 18` paired cosets) with literal immediate window abort (`goto end_window;` on all 13 caps) across a **pre-declared contiguous held-out block of `n = 2,048` independent Super-Windows** (`win_id = 10000..12047`, disjoint from calibration `0..63`; `W_CV = 24,576` fresh uniform 512-bit `B_0` CVs per window = **`50,331,648` CVs**, fixed stopping rule `n = 2,048`, wall time `280.69s` on 2 threads). Across all `2,048` windows (`50,331,648` CVs), **`0 / 2,048` windows hit ANY hard cap** and **`0 / 135,384` verification failures occurred**:

| Counter | Hard Cap | Max Observed (`2,048` Held-Out Windows / `50,331,648` CVs) | Headroom |
| --- | ---: | ---: | ---: |
| `CAP_BAND_ODD` | `399,000` | `394,786` | `+1.07%` |
| `CAP_BAND_EVEN` | `399,000` | `394,475` | `+1.15%` |
| `CAP_BM1` | `1,622,000` | `1,602,562` | `+1.21%` |
| `CAP_BM2` | `500,000` | `492,501` | `+1.52%` |
| `CAP_SWAR` | `250,000` | `245,410` | `+1.87%` |
| `CAP_SLOT` | `276,000` | `270,519` | `+2.03%` |
| `CAP_CLAW` | `109,000` | `106,800` | `+2.06%` |
| `CAP_S2BLK` | `194,000` | `189,998` | `+2.11%` |
| `CAP_S2EV` | `291,000` | `284,804` | `+2.18%` |
| `CAP_S2Y` | `123,000` | `119,273` | `+3.12%` |
| `CAP_S2F10` | `9,000` | `8,572` | `+4.99%` |
| `CAP_F10` | `1,500` | `1,198` | `+25.21%` |
| `CAP_GOOD` | `128` | `97` | `+31.96%` |

- **Direct Distribution-Free Finite-Sample Lower Bound (`H4`, ZERO Gaussian/Student-t assumption):** Each Super-Window's capped 1-per-CV count $X_w \in [0, 128]$ is strictly bounded in $[0, B]$ with $B = \mathrm{CAP\_GOOD} = 128$, and windows $w = 10000 \dots 12047$ are independent and identically distributed. Across all $n = 2,048$ held-out windows (`135,384` verified 1-per-CV good pairs, raw 2,048-entry vector verbatim in **Appendix A.1**):
  - Sample mean $\bar{X} = 66.105469$, unbiased sample standard deviation $s = 8.260867$ ($V_n = s^2 = 68.24192$).
  - **Maurer-Pontil (2009) Empirical Bernstein finite-sample distribution-free LCB** at 5-way Bonferroni level $\alpha_1 = 0.01 / 5 = 0.002$ ($\ln(2/\alpha_1) = \ln(1000) = 6.907755$):
    $$\mathrm{LCB}_{\mathrm{MP}}(\alpha_1) = \bar{X} - \sqrt{\frac{2 V_n \ln(2/\alpha_1)}{n}} - \frac{7 B \ln(2/\alpha_1)}{3(n - 1)} = 66.105469 - 0.678491 - 1.007873 = \mathbf{64.419105} > 64.4.$$
  - (Distribution-free Hoeffding LCB at $\alpha_1 = 0.002$ is `60.848947`.) We price strictly conservatively below the 100% distribution-free Maurer-Pontil LCB at **`mu_cv1_LB = 64.4`** (`+0.0191` extra margin).

### 6.3 Participant-Reported 100% Schedule-Consistent 64-Replicate 5-Carrier SMC & Direct `P0b` Audit

In the SHA-256 message schedule on the `W[16] = G16, W[17] = G17` surface, $(W_3, W_4, W_5, W_6, W_7) \mapsto (W_{18}, W_{19}, W_{20}, W_{21}, W_{22})$ is an **exact 1-to-1 bijection on $(\mathbb{Z}/2^{32})^5$** via `s0_inv`. Our 64-replicate SMC (`smc39_v2_exact_sched_64.c`, mirrored line-for-line in `experiments/verify_smc_tail_sample.py`) NEVER overwrites any schedule word: it resamples stages `0..4` (`r = 18..22`, `N_PART = 512`, `0 / 1,280` zero-pool failures), recovers `M[3..7]` via `s0_inv` asserting exact schedule identity on `W[16..22]` (`sched_fail = 0` across all `655,360` particles), expands `W[16..38]` and `W'[16..38]` strictly from `M[0..15]` (`N_TRIALS = 1,048,576`), checks exact row `23` + rows `24..38`, and independently checks **`compress39(CV_cand, M) == compress39(CV_cand, M')`** from scratch on EVERY hit (**`63,787 / 63,787` independently verified 39-step SHA-256 collisions, `verif_fail = 0`, `sched_fail = 0`!**):

| Exact-Schedule SMC Mode (64 Reps × 5 Disjoint Carriers, `0` Overwrites) | Verified `compress39` Hits (`0` Fail) | 5-Carrier Union Mean | 5-Way Bonf. `99.8%` t-LCB (`df=63`) | `SE / mean` | Skew / JB `p` | `20K` Boot-t `99.8%` LCB | Dist-Free Trunc. MP LCB (`U=2^-73.7`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Mode 1:** Frozen live `mx[9]` (64 real `(21,8)` Std-IV good pairs) | `16,126` | `2^{-74.3653}` | **`2^{-74.4624}`** | `0.0218` | `+0.427` / `0.347` | `2^{-74.4567}` | `2^{-75.3274}` |
| **Mode 2:** Engine `projA_21a_8b - projB_21a_8b` (`b=6`, `100% F_9`) | `15,961` | `2^{-74.3479}` | **`2^{-74.4451}`** | `0.0218` | `+0.353` / `0.513` | `2^{-74.4418}` | `2^{-75.2966}` |
| **Mode 0:** Uniform `F_9(W_9)` control | `15,809` | `2^{-74.3427}` | **`2^{-74.4393}`** | `0.0217` | `+0.398` / `0.287` | `2^{-74.4349}` | `2^{-75.2860}` |
| **Mode 3:** Exact `P0b` `id=351` (`W_3..W_7` uniform, `W_8 ~ F_8`, frozen `MP_351[9]`) | `15,891` | `2^{-74.3744}` | **`2^{-74.4654}`** | `0.0205` | `+1.135` / `0.000` | `2^{-74.4532}` | `2^{-75.3288}` |

- **Simultaneous 5-Way Bonferroni Correction (`alpha_total = 0.01`, `alpha_i = 0.002`) & Student-t Coverage Diagnostics:** Combining the 1 distribution-free Maurer-Pontil yield bound (`64.4191 > 64.4`) with all 4 exact-schedule SMC mode bounds (`df = 63, t = 2.989660`) gives simultaneous family-wise error `<= 5 × 0.002 = 0.01`. Both Mode 1 frozen live `(21,8)` Standard-IV pairs (`2^{-74.3653}`, LCB `2^{-74.4624}`) and Mode 2 engine `projA_21a_8b - projB_21a_8b` (`b=6`, `100% F_9`: `2^{-74.3479}`, LCB `2^{-74.4451}`) match Mode 0 uniform control (`2^{-74.3427}`, LCB `2^{-74.4393}`) within `0.023` bits (`< 0.7` SE), and **Mode 3 directly measures the exact `P0b` `id=351` `(W_3..W_8)` completion probability with zero domain gap (`mean = 2^{-74.3744}`, 99.8% LCB = `2^{-74.4654}`, `15,891` verified `compress39` hits, `0` failures)**. Normality and resampling diagnostics directly support the one-sided lower Student-t interval: Modes 1, 2, and 0 have Jarque-Bera `p = 0.347, 0.513, 0.287` (all consistent with Gaussianity), ALL four modes exhibit **positive right-skewness** (`+0.427` to `+1.135`, shortening the left tail), and deterministic 20,000-resample percentile and studentized bootstrap-t 99.8% LCBs are **strictly tighter (more optimistic)** than our Student-t LCB across all four modes! Furthermore, because each SMC replicate $X_i \ge 0$ is an unbiased non-negative estimator, truncating $Y_i = \min(X_i, 2^{-73.7})$ satisfies $\mathbb{E}[Y_i] \le \mathbb{E}[X_i] = p_{\mathrm{tail}}$ unconditionally, yielding a **100% finite-sample distribution-free Maurer-Pontil LCB** (`2^{-75.3288}`) that requires ZERO normality assumption and is reported in Section 7.1 (`time_log2 = 88.7198`). We conservatively price **`p_tail_LB = 2^{-74.4655}`**, strictly below the lowest 5-way Bonferroni 99.8% Student-t LCB across all 4 modes!

### 6.4 Theorem 4 (Exact Unconditional 1-Per-CV Success Bound — Zero `H3` & Zero Upper-Bound Heuristic!)

For a single capped Super-Window over $W_{\mathrm{CV}} = 24,576$ independent uniform 512-bit first blocks $B_0^{(0)}, \dots, B_0^{(24575)} \sim \mathrm{i.i.d.}\ U({0,1}^{512})$:
- Let $Y_i \in {0, 1}$ ($i \in {0, \dots, 24575}$) be the indicator that CV $i$ inside the Super-Window emits its unique 1st verified good pair (`goto done_cv;`) before any of the 13 Super-Window hard caps fire AND that pair yields a complete 39-step SHA-256 collision.
- Let $E_i \in {0, 1}$ be the indicator that CV $i$ running **alone** from zeroed cap counters against the exact same 13 cap thresholds emits its 1st verified good pair before hitting any threshold AND yields a complete 39-step collision.

**Proof (100% Unconditional in $p_{\mathrm{cv}} \in [0, 1]$ — Zero Upper Bound Required on $p_{\mathrm{cv}}$ or $p_{\mathrm{tail}}$):**
1. **Exact i.i.d. property of $E_0, \dots, E_{24575}$:** Disjoint `independent-uniform-random256()` draws and fixed read-only `P1..P3` tables imply $E_0, \dots, E_{24575} \sim \mathrm{i.i.d.}\ \mathrm{Bernoulli}(p_{\mathrm{cv}})$ for an unknown exact probability $p_{\mathrm{cv}} \in [0, 1]$.
2. **Exact identity at $i = 0$ and pointwise monotonicity for all $i$:** When CV $0$ starts, all 13 Super-Window cap counters equal `0`, so **$Y_0 \equiv E_0$ pointwise**, hence **$\Pr[Y_0 = 1] = p_{\mathrm{cv}}$**. Because the 13 counters are monotone non-decreasing across CVs with zero other cross-CV state, **$Y_i \le E_i$ pointwise** for all $i$, so for every $0 \le i < j < 24,576$:
   $$\Pr[Y_i = 1 \wedge Y_j = 1] \le \Pr[E_i = 1 \wedge E_j = 1] = p_{\mathrm{cv}}^2.$$
3. **First-moment lower bound:** Under `H1`, `H2`, `H4`, and `H6`, $S := \sum_{i=0}^{24575} \Pr[Y_i = 1] \ge S_{\mathrm{LB}} := \mu_{\mathrm{cv1,LB}} \cdot p_{\mathrm{tail,LB}} = 64.4 \cdot 2^{-74.4655} = 2^{-68.4565112}$.
4. **Exact unconditional 2-case split on $p_{\mathrm{cv}} \in [0, 1]$:** Let $p_{\mathrm{win}} := \Pr[\exists i : Y_i = 1]$.
   - **Case 1 ($p_{\mathrm{cv}} \ge S_{\mathrm{LB}}$):** $p_{\mathrm{win}} \ge \Pr[Y_0 = 1] = p_{\mathrm{cv}} \ge S_{\mathrm{LB}}$.
   - **Case 2 ($p_{\mathrm{cv}} < S_{\mathrm{LB}}$):** By degree-2 Bonferroni inclusion-exclusion,
     $$p_{\mathrm{win}} \ge S - \binom{24,576}{2}\, p_{\mathrm{cv}}^2 > S_{\mathrm{LB}} - 301{,}977{,}600\, S_{\mathrm{LB}}^2.$$
   Combining Cases 1 and 2 holds **for every $p_{\mathrm{cv}} \in [0, 1]$**: since $301{,}977{,}600\, S_{\mathrm{LB}}^2 = 1.841e-33 < 2^{-108}$,
   $$p_{\mathrm{win}} \ge p_{\mathrm{win,LB}} := S_{\mathrm{LB}} - 2^{-108} = 64.4 \cdot 2^{-74.4655} - 2^{-108} = 2.469088889635e-21.$$
5. **Exact i.i.d. fresh-coin amplification + `P0b` offline failure deduction:** Executing $G_{\mathrm{WIN}} = \lceil 0.504 / p_{\mathrm{win,LB}} \rceil = 204,123,878,291,979,567,104$ (`2^{67.468007}`) independent fresh-coin Super-Windows yields online collision probability $1 - (1 - p_{\mathrm{win}})^{G_{\mathrm{WIN}}} \ge 1 - e^{-0.504} = 0.395891$. Deducting the explicit offline `P0b` failure allowance $\varepsilon_{\mathrm{prep}} = 0.001$ (using the exact analytical identity $\Pr[F_8(W_8)] = 9/128$ from Section 3.1, $\Pr[\mathrm{Bin}(2^{82}, 9/128) < 2^{78}] \le e^{-2^{69}}$, and under direct Mode-3 SMC `p_p0b >= 2^{-74.4655}`, actual `P0b` failure over $2^{78}$ `F_8`-passing `(W_3..W_8)` trials inside $2^{82}$ draws is $\le e^{-2^{69}} + (1 - 2^{-74.4655})^{2^{78}} \le e^{-11.588} < 9.28e-06 \ll 0.001$, while `P0a`, `P1`, `P2`, `P3` are deterministic with failure $0$):
   $$\Pr_{\mathrm{coins}}[\text{complete 39-step SHA-256 collision}] \ge 0.395891 - 0.001 = \mathbf{0.394891 > 0.39}.$$

---

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **`exploratory`** lane. All five modeling and statistical premises (`H1`, `H2`, `H4`, `H5`, `H6`) are explicitly disclosed in `claim.json` with zero undeclared implicit heuristics:

1. **`H1-tail-smc-transfer` (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v2 engine, the steps 18..38 collision probability across the 5 formally bit-disjoint signed carriers is at least `p_tail_LB = 2^{-74.4655}`. *Evidence:* Participant-reported 100% schedule-consistent 64-replicate SMC (`63,787` independently recompressed `compress39` verified 39-step SHA-256 collisions across 4 modes, `0` schedule mismatches, `0` verification failures, `0 / 1,280` zero-pool failures, raw replicate arrays in Appendix A.2) plus organizer-replayed executable-consistency scripts `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `2^{-74.5}` Standard-IV collisions cannot be observed directly in bounded organizer runs; relies on exact-schedule SMC transfer from semi-free-start `(W_3..W_8)` completions to live Standard-IV 2-block good pairs.
2. **`H2-w9-zero-borrow-transfer` (score-critical):** Restricting `W_9 = projA_21a_8b(a) - projB_21a_8b(b)` (`100% F_9`, `b_band = 6`) introduces no negative conditioning bias on the steps 18..38 tail relative to uniform `F_9(W_9)`. *Evidence:* Matched exact-schedule 64-replicate SMC comparing Mode 1 frozen live `(21,8)` `mx[9]` (`2^{-74.3653}`, 99.8% LCB `2^{-74.4624}`), Mode 2 engine `projA_21a_8b - projB_21a_8b` (`2^{-74.3479}`, 99.8% LCB `2^{-74.4451}`), and Mode 0 uniform control (`2^{-74.3427}`, 99.8% LCB `2^{-74.4393}`), priced strictly conservatively below the lowest LCB (`2^{-74.4655}`), plus executable-consistency checks in `r39-algebra-and-id351`, `r39-live-std-iv-pairs`, and `r39-smc-tail-probe`. *Limitation:* Audited across 64 live `(21,8)` pairs and engine-sampled `W_9`, not exhaustively over all `2^{512}` first blocks.
3. **`H4-superwindow-yield-stability` (score-critical):** Over fresh uniform 512-bit first blocks `B_0 ~ U({0,1}^{512})`, the expected number of distinct CVs (out of `W_CV = 24,576` per capped Super-Window, stopping at 1 good pair/CV) producing a verified 1st good pair before hitting any of the 13 hard caps is at least `mu_cv1_LB = 64.4`. *Evidence:* Pre-declared held-out 2,048-window (`w = 10000..12047`, `50,331,648` fresh uniform `B_0` CVs) live capped benchmark (`0 / 2,048` cap overflows, `135,384` verified 1-per-CV good pairs, `0` failures, mean `66.1055`, SD `8.2609`, distribution-free Maurer-Pontil Empirical Bernstein LCB at `alpha = 0.002`, `B = 128` = `64.4191 > 64.4`, raw 2,048-entry vector in Appendix A.1) plus full capped bit-sliced executable reference `r39-e2e-claw-kernel`. *Limitation:* Extrapolates `50,331,648` held-out uniform `B_0` CVs to the exact uniform expectation over `{0,1}^{512}`.
4. **`H5-advice-construction-cost` (supporting):** The 100%-exhibited 2-stage offline construction `P0a + P0b` (`P0a` flat-array iterative DFS `<= 2^{47}` ops at `sdiv64`, plus register-only unrolled `P0b` `<= 70*2^{78}` `u256`/branch ops (`17*2^{78}+2` branches on `equal32` results at `branch_if = 192`, `18*2^{78}+1` `add256` at `1,274`, `17*2^{78}+2` `uorder256` at `1,021`, `18*2^{78}-5` `uorder256`-fed branches and headroom at `cbranch256 = 1,532`; Appendix G.P0b), `<= 295*2^{78}` `u32` ops at `add32 = 154`, and `2^{79} + 2` target compressions, `preprocessing_log2 = 80.086111`) constructs and certifies the declared 56-byte `id=351` core (`nonuniform_advice_log2_bytes = 9 <= 512 B`) with `P0b` failure probability `<= 9.28e-06 << eps_prep = 0.001` (explicitly deducted from `success_probability`). *Evidence:* Direct zero-domain-gap exact-schedule Mode-3 SMC on `id=351` `(W_3..W_8)` (`15,891` verified `compress39` collisions, `0` failures, 99.8% LCB `2^{-74.4654}`), plus executable-consistency replay in `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `P0a/P0b` cannot run inside the bounded organizer container; `P0..P3` is only `0.457%` of `B_total`.
5. **`H6-statistical-lcb-validity` (score-critical):** The participant-reported `2,048`-window (`w = 10000..12047`) and `64 × 4` exact-schedule SMC datasets in Appendix A are faithful, unselected outputs of the fixed-design frozen C implementations (`bench_r39_v2_final.c`, `smc39_v2_exact_sched_64.c`) matching the exhibited `P1..P4` algorithm, AND the simultaneous 5-way Bonferroni (`alpha_i = 0.002`, family-wise `alpha = 0.01`) bounds — finite-sample distribution-free Maurer-Pontil Empirical Bernstein (`64.4191 > 64.4`) on the `2,048` bounded `[0, 128]` Super-Windows and `99.8%` one-sided Student-t (`df = 63, t = 2.989660`) across the `64` independent fixed-design exact-schedule SMC replicates (`N_PART = 512`, `0 / 1,280` zero-pool failures, `0` schedule/verification failures, unbiased multinomial resampling) — are valid conservative lower bounds on `mu_cv1`, `p_tail`, and `p_p0b`. *Evidence:* Complete raw arrays embedded verbatim in Appendix A; direct organizer-sandbox cross-validation in `r39-e2e-claw-kernel` (13/13 bit-exact replay of Held-Out Window `10000`'s first `1,024` CVs `[16219, 16337, ..., 5]` + `1,024`-CV unplanted organizer-seeded natural-distribution live yield run with `nat_live_vfail = 0`) and `r39-smc-tail-probe` (full 5-carrier disjoint union exact-schedule SMC replay on live Standard-IV and `P0b id=351` domains with `sched_exact_ok = 1, verif_fail = 0`); plus Jarque-Bera normality tests (`p = 0.347, 0.513, 0.287`), positive right-skewness, 20,000-resample studentized bootstrap-t LCBs (all tighter than Student-t), and distribution-free truncated Maurer-Pontil sensitivity bounds (`Section 7.1`). *Limitation:* Full `50.3M`-CV and `64 × 5 × 1M`-trial C runs cannot execute inside the 20s organizer sandbox and lack an organizer holdout nonce, so both faithful unselected C execution and Student-t SMC coverage are explicitly disclosed here as a single score-critical premise.

### 7.1 Sensitivity Analysis (Alternative Accounting & Statistical Assumptions)

| Scenario | Change vs Submitted Baseline (`87.859513124412`) | Resulting `time_log2` | Delta |
| --- | --- | ---: | ---: |
| **Submitted baseline** | `CAP_TABLES` + narrow-condition branches at `192`, `load256_latched` + explicit `oob_ok` traps, 5-way Bonf. (`64.4`, `2^{-74.4655}`), exact `P0a+P0b` | **`87.859513`** | `0.000` |
| Immediate per-load branch | Add `equal1 + branch_if` (`+193` gates) to EVERY dynamic `load256`/`store256_latched` | `87.958401` | `+0.099` |
| Mode-1 mean `p_tail` (`2^{-74.3653}`) | Use 64-rep Mode-1 point estimate instead of lowest 99.8% t-LCB | `87.759787` | `-0.100` |
| Distribution-free Hoeffding yield (`60.849`) | Replace Maurer-Pontil (`64.419`) with Hoeffding (`60.849`) | `87.940977` | `+0.081` |
| Distribution-free truncated MP tail (`2^{-75.3288}`) | Drop Student-t completely; use finite-sample DF Maurer-Pontil on `Y_i = min(X_i, 2^{-73.7})` (`n = 64`) | `88.719841` | `+0.860` |
| Conservative `-0.25` bit tail penalty | Suppose true `p_tail = 2^{-74.7155}` (`-0.25` bits worse than LCB) | `88.108464` | `+0.249` |
| Conservative `-1.00` bit tail penalty | Suppose true `p_tail = 2^{-75.4655}` (`-1.00` bits worse than LCB) | `88.856212` | `+0.997` |

---

## 8. Prior Art & Lineage Attribution

This entry is **`-2.894` bits** below 0xplemonade's **`1580e717-a5a8-4fe3-8218-3346879514de`** (`time_log2 = 90.753311806479`, `memory_log2_bytes = 20`; `-40.14` bits vs `sha256-r39-nominal-v2`); `2f959905`, which it re-prices, builds directly on the public `sha256-r39` research lineage on `mooselumph/hashsmash-pareto/sha256`:
1. **`1580e717` (Direct Parent, Double-Claw v1):** Unified `<= 1 MiB` Double-Claw engine (`W_9` decoupling, `BM1`/`BM2`/`u_tab`, multi-FIB `2^{30}`-coset sharing, 1-per-CV `goto done_cv;` unconditional Theorem 4, exact-schedule 64-rep 5-carrier SMC, and 100% `CAP_TABLES` accounting).
2. **`76d8a279` (`Jbenisek`) / arXiv:2611.38903:** Foundational 39-step SHA-256 `k = 4` claw-and-list framework and `W_17` decoupling.
3. **`d3a46ae6` / `af429d1e` (`seshubonam` / `Jbenisek`):** The 56-byte `id=351` fixed steps 4..15 core (`A4..A7, E8..E11, W12..W15`, `G16, G17`, `DELTA`), `STAGE1_ENUM` deterministic Table-10 enumeration, and 39-step SFS witness.
4. **`34f315ca` (`Jbenisek`), `ed3c6548` (`seshubonam`), `7178e6ba` (`soispoke`), `3a14a131` (`soispoke`), `d09c92ee` (`Jbenisek`), `38d764c9` (`mitchuski`):** `K4` prefix-table methodology, `<= 1 MiB` total-allocated memory discipline, program-enforced window-cap ledgers, Maurer-Pontil/Bonferroni statistical hygiene, and multi-carrier SMC methodology.

---

## Appendix A. Verbatim Raw Empirical Datasets (100% Plain Decimal, Auditable)

### A.1 Held-Out `2,048`-Window (`50,331,648` Uniform `B_0` CVs) Capped 1-Per-CV Counts (`win_id = 10000..12047`)

Pre-declared contiguous range `win_id = 10000..12047` (`n = 2,048` windows × `24,576` CVs = `50,331,648` fresh uniform 512-bit `B_0` CVs, `0 / 2,048` cap overflows across all 13 hard caps, `0 / 135,384` verification failures; sum = `135,384`, mean = `66.105469`, unbiased SD = `8.260867`, Maurer-Pontil Empirical Bernstein LCB at 5-way Bonferroni `alpha = 0.002, B = 128` = `64.419105`, Hoeffding LCB = `60.848947`). Values `cv_with_gp[0..2047]` (32 integers per row):

```text
65,74,76,74,73,66,62,63,67,63,67,62,59,46,67,65,61,55,57,59,63,69,69,67,74,58,57,65,60,54,63,60
58,68,55,60,58,81,51,69,61,64,74,72,61,67,57,67,73,72,65,59,73,68,58,70,74,59,57,59,82,68,72,59
80,57,59,55,65,61,65,48,63,55,67,77,76,88,80,71,71,72,71,53,44,68,70,61,63,52,79,53,62,70,68,52
63,65,69,55,71,74,69,80,70,67,73,57,86,67,71,61,65,51,67,55,93,65,74,74,71,58,53,73,73,78,71,80
52,69,55,65,65,60,66,54,57,66,80,53,62,63,55,62,60,64,63,66,76,73,62,56,62,64,66,72,52,59,72,90
65,71,74,68,66,65,74,52,71,70,62,62,78,59,86,76,57,66,65,69,65,60,59,60,57,64,72,80,63,70,66,64
59,63,67,72,82,59,81,69,70,65,57,65,70,56,47,78,49,56,63,59,75,68,66,66,67,64,73,71,66,68,65,54
63,64,56,71,74,75,72,76,73,73,74,56,71,82,71,73,68,67,74,58,72,67,49,62,78,61,70,61,69,54,63,57
57,55,71,58,54,66,57,69,67,75,85,74,65,74,67,62,60,72,72,65,71,77,51,74,56,59,57,69,73,64,52,66
71,83,67,62,68,64,71,71,68,72,73,69,71,52,58,68,69,47,68,67,61,82,81,63,70,66,70,82,74,65,71,58
70,67,53,58,57,50,65,75,67,49,62,57,54,59,61,60,62,67,70,54,70,58,74,71,74,82,60,69,71,63,62,68
74,76,56,59,56,70,79,73,70,97,61,73,74,62,81,76,66,59,70,57,61,57,67,45,56,63,59,84,71,90,61,73
63,58,55,51,79,73,62,71,66,61,70,47,54,62,72,59,63,68,68,77,73,68,51,70,73,72,63,62,74,57,62,67
69,69,51,75,64,58,67,58,84,64,77,76,59,63,63,74,70,64,66,72,63,68,79,74,60,75,73,64,63,59,65,66
84,76,73,71,58,60,73,61,65,72,70,71,66,69,69,66,57,64,65,54,55,67,80,70,59,79,75,81,68,66,64,77
58,55,62,65,70,70,61,48,68,69,75,64,68,76,55,66,68,50,76,57,67,62,81,73,74,63,64,75,68,70,62,77
74,73,74,61,70,63,65,52,73,73,66,70,68,51,62,61,70,75,72,75,64,67,77,57,72,66,58,65,78,66,58,71
60,68,55,71,65,61,59,59,76,70,67,70,70,60,60,62,65,64,65,65,63,62,69,71,65,74,63,63,59,59,70,62
57,66,64,64,64,55,67,70,67,51,63,78,68,62,78,51,56,64,69,74,81,68,68,60,75,58,75,54,61,59,56,62
66,58,65,74,78,60,74,67,70,64,72,76,66,63,55,74,52,58,54,53,60,69,65,66,70,73,59,71,70,67,80,57
72,80,67,63,75,80,57,70,74,76,63,65,59,66,69,54,71,53,56,76,56,88,53,67,61,69,68,46,53,68,79,66
74,84,64,59,53,67,69,74,77,53,69,67,63,56,73,69,65,68,52,72,50,62,68,50,77,49,62,57,53,73,71,62
56,66,80,51,58,77,58,68,61,55,77,68,67,62,52,69,69,59,67,61,72,81,61,63,66,73,68,71,59,69,74,88
82,69,64,63,69,72,51,60,65,75,65,64,55,77,62,74,65,66,60,58,71,63,70,74,70,65,59,76,68,55,65,59
86,67,52,84,46,68,52,67,69,77,77,58,72,60,83,71,73,64,69,69,64,56,68,51,65,63,64,72,59,66,74,61
67,64,71,73,67,49,58,57,69,59,68,88,75,82,65,59,73,64,66,70,67,77,55,67,69,69,76,71,68,65,63,70
59,55,52,67,81,58,70,60,64,80,66,66,66,53,69,63,82,46,69,69,66,54,53,77,79,67,62,70,60,84,71,64
71,57,61,60,91,67,71,60,79,59,59,65,56,73,68,55,69,70,67,74,72,59,62,66,66,65,68,74,58,69,65,71
58,54,75,71,76,75,80,71,62,64,73,65,65,58,75,82,68,54,58,67,64,74,61,71,73,62,74,52,51,47,56,64
60,65,60,71,64,66,64,83,74,69,57,73,63,72,64,63,68,64,70,55,70,62,76,53,73,66,55,77,61,76,81,64
57,70,68,74,69,57,70,64,73,56,57,74,78,56,48,75,77,78,72,69,57,62,69,77,79,71,76,67,74,63,68,54
63,69,67,56,56,55,58,74,71,71,61,62,64,72,59,62,66,67,67,49,68,74,68,80,62,70,67,75,54,75,69,73
62,62,56,80,71,77,70,68,75,64,68,67,69,70,66,63,69,69,83,58,64,65,67,59,52,68,48,58,65,61,70,84
68,78,62,67,61,76,67,83,60,76,75,70,67,68,70,72,50,63,68,76,60,82,59,59,64,70,65,65,57,78,64,61
64,67,83,66,56,73,81,58,66,49,71,63,66,71,69,67,45,60,62,60,69,68,86,65,67,56,72,71,62,67,70,76
67,62,71,82,69,73,67,58,54,64,78,58,68,63,68,74,39,64,63,81,71,66,66,65,58,86,65,54,69,81,73,82
72,60,57,67,76,64,59,64,68,50,73,75,60,63,67,64,57,59,63,59,58,74,69,60,67,76,85,63,72,72,59,61
55,88,73,57,69,72,78,60,72,74,66,65,66,63,66,68,46,70,54,59,69,55,65,65,62,77,77,61,69,60,80,59
58,53,71,76,55,65,64,82,78,67,67,59,74,57,57,60,69,50,60,53,61,58,66,64,61,73,66,65,52,72,69,58
75,62,76,48,56,70,66,70,71,70,84,57,64,68,71,68,97,70,80,50,73,61,66,65,79,60,69,66,74,53,67,74
64,75,69,57,72,55,66,65,62,67,48,69,88,54,68,60,56,68,76,62,77,55,69,66,94,76,68,80,57,69,54,67
75,61,59,68,56,63,60,65,57,72,64,66,51,63,81,65,74,63,64,55,57,55,68,54,60,69,61,61,75,62,79,65
65,67,62,62,60,66,75,62,53,63,56,69,55,79,82,60,69,62,61,49,58,72,56,87,63,67,57,54,69,68,64,73
58,68,67,70,67,51,82,63,66,64,65,59,65,62,77,77,71,68,55,70,55,65,61,66,69,68,60,65,68,68,83,70
70,77,83,65,71,68,69,70,70,75,72,65,68,58,69,76,74,65,60,65,61,65,64,61,61,66,51,56,67,68,68,65
66,65,66,57,79,73,74,70,68,64,59,54,78,50,58,75,66,65,59,68,72,61,79,62,65,65,65,61,57,67,56,68
66,69,71,65,62,53,59,74,74,64,70,69,64,81,67,57,78,76,64,61,71,60,80,61,65,69,60,69,57,69,67,49
64,63,66,70,69,58,69,74,70,76,60,53,65,62,73,59,66,67,53,73,62,69,52,67,66,67,66,61,66,66,58,83
56,68,59,78,58,66,78,73,60,86,62,74,69,81,70,63,77,60,55,54,71,49,63,63,53,63,61,70,54,72,66,65
61,56,71,78,65,83,75,51,65,69,69,75,71,56,70,71,55,74,66,66,72,69,64,54,68,66,72,66,93,46,74,74
56,58,66,72,68,69,70,64,62,60,70,68,77,56,73,88,69,58,65,66,66,73,67,60,58,58,76,70,62,74,77,63
73,59,64,67,79,66,68,75,69,57,61,63,51,54,59,68,62,83,74,75,64,68,64,88,73,67,70,72,80,65,70,71
53,68,56,73,68,72,59,54,71,74,73,78,67,60,63,74,63,55,62,62,75,71,54,56,79,65,52,76,68,63,50,68
76,54,61,58,54,72,56,66,59,75,74,71,56,67,65,64,81,63,67,86,68,68,61,79,64,74,57,55,83,68,53,74
61,87,67,76,52,67,74,60,83,56,60,73,55,63,61,76,69,73,68,69,59,82,63,56,67,72,57,67,52,64,62,64
59,61,54,71,66,56,66,68,67,64,73,64,76,52,67,64,72,55,62,67,70,73,57,83,87,42,61,48,67,48,49,73
67,69,65,71,66,59,65,56,69,60,66,56,76,66,69,61,47,68,69,77,67,72,70,62,68,53,54,80,66,77,65,58
55,76,57,59,78,71,77,69,60,65,73,67,63,66,71,67,59,75,52,60,62,73,52,51,61,70,65,69,77,75,71,61
51,70,84,57,60,69,85,62,59,62,70,69,72,63,63,86,54,51,64,65,70,68,62,80,57,60,54,73,53,61,69,59
58,71,62,64,62,58,80,67,75,75,75,68,56,53,72,65,64,60,61,85,62,70,65,54,74,66,72,60,65,67,60,64
74,53,70,60,64,68,68,60,80,65,76,69,66,65,64,70,48,48,71,73,74,66,65,63,67,60,56,77,74,76,80,55
71,77,48,75,65,54,75,67,62,78,67,68,67,77,58,65,74,62,71,70,65,68,78,66,72,77,74,59,68,68,69,70
80,63,62,65,79,80,70,61,67,68,62,89,89,58,58,63,56,63,69,70,67,75,60,75,67,59,80,64,59,52,49,78
59,58,57,77,61,83,60,66,79,53,61,58,63,70,63,74,72,73,71,46,72,63,59,57,73,72,78,58,63,51,67,63
```

### A.2 Raw `64`-Replicate 100% Schedule-Consistent 5-Carrier SMC Estimates & Stage Pool Diagnostics

Fixed design (`smc39_v2_exact_sched_64.c`, mirrored in `experiments/verify_smc_tail_sample.py`): `REPS = 64` independent replicates, `N_PART = 512`, `stage_l = [512, 2048, 2048, 128, 256]`, `sb = [s0b, 5, 3, 1, 1]` (`s0b = 4` for `a18_un_e18fix`, `1` otherwise), exact `s0_inv` bijection recovering `M[3..7]` from `W[18..22]` (`0` schedule mismatches across all `655,360` particles), strict forward message expansion `W[16..38]` from `M[0..15]` (`N_TRIALS = 1,048,576` draws/replicate/carrier covering exact row `23` + rows `24..38`), independent full 39-step `compress39(CV_cand, M) == compress39(CV_cand, M')` check on EVERY hit (`63,787 / 63,787` PASS, `verif_fail = 0`, `sched_fail = 0`, `zero_pool_fails = 0 / 1,280`).

#### Mode 1 (Frozen live mx[9] from 64 distinct (21,8) Standard-IV 2-block good pairs, exact schedule)
- `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0 / 320` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `16,126` independently recompressed 39-step SHA-256 collisions across 5 disjoint carriers).
- `mean = 4.10979473e-23` (`2^-74.3653`), `sd = 7.16145293e-24`, `se = 8.95181617e-25` (`se/mean = 0.0218`), one-sided 99.8% (5-way Bonferroni) Student-t LCB (`df = 63, t = 2.989660`) = `3.84216587e-23` (`2^-74.4624`).
- Distribution & resampling diagnostics: skewness = `+0.4272` (positive right-skew), excess kurtosis = `-0.2526`, Jarque-Bera = `2.117` (`p = 0.3470`); 20,000-resample 99.8% percentile bootstrap LCB = `2^-74.4543`, studentized bootstrap-t LCB = `2^-74.4567` (both tighter than Student-t); distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-73.7)`, `0/64` clipped) = `2^-75.3274`.
- `C0_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[696, 1167, 495, 1937, 922]`; mean pool size: `[768.9, 1280.3, 667.5, 2048.7, 1028.5]`; mean stage `log2` survival: `[-18.4142, -14.0001, -15.2124, -4.9998, -7.9959]`.
- Raw 64 replicate 5-carrier union values (plain decimal scientific notation, 8 per line):
```text
4.618213e-23,4.406498e-23,3.589039e-23,3.437694e-23,3.957493e-23,5.176521e-23,4.346774e-23,3.961869e-23
4.392699e-23,3.436357e-23,4.259046e-23,4.101499e-23,3.916119e-23,3.435756e-23,4.077015e-23,5.612897e-23
4.170002e-23,4.198468e-23,4.522232e-23,4.719998e-23,4.003486e-23,4.174953e-23,4.594052e-23,3.154837e-23
3.218054e-23,4.160713e-23,3.713601e-23,4.955596e-23,4.803074e-23,3.294812e-23,5.578486e-23,2.786015e-23
4.453488e-23,3.219932e-23,5.808222e-23,4.549544e-23,4.669187e-23,3.879325e-23,5.770945e-23,3.723790e-23
4.219306e-23,4.653248e-23,3.175459e-23,4.788496e-23,3.404678e-23,5.480060e-23,3.476668e-23,3.601939e-23
3.522324e-23,3.815706e-23,4.280632e-23,4.665681e-23,3.920046e-23,3.032535e-23,4.659228e-23,3.558953e-23
3.930163e-23,3.119619e-23,4.512743e-23,3.206028e-23,4.579519e-23,3.935395e-23,2.963344e-23,3.676793e-23
```
- Equivalent `log2` replicate values (16 per line):
```text
-74.1970,-74.2647,-74.5607,-74.6229,-74.4198,-74.0324,-74.2844,-74.4182,-74.2692,-74.6235,-74.3138,-74.3682,-74.4349,-74.6237,-74.3768,-73.9156
-74.3443,-74.3345,-74.2273,-74.1656,-74.4031,-74.3426,-74.2046,-74.7468,-74.7182,-74.3475,-74.5115,-74.0953,-74.1404,-74.6841,-73.9245,-74.9261
-74.2494,-74.7173,-73.8662,-74.2186,-74.1812,-74.4485,-73.8755,-74.5076,-74.3273,-74.1861,-74.7374,-74.1448,-74.6368,-73.9502,-74.6066,-74.5556
-74.5878,-74.4724,-74.3065,-74.1823,-74.4335,-74.8038,-74.1843,-74.5729,-74.4298,-74.7630,-74.2303,-74.7236,-74.2092,-74.4278,-74.8371,-74.5259
```

#### Mode 2 (Engine projA_21a_8b - projB_21a_8b b_band=6 [100% F_9] distribution, exact schedule)
- `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0 / 320` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `15,961` independently recompressed 39-step SHA-256 collisions across 5 disjoint carriers).
- `mean = 4.15963221e-23` (`2^-74.3479`), `sd = 7.25493532e-24`, `se = 9.06866916e-25` (`se/mean = 0.0218`), one-sided 99.8% (5-way Bonferroni) Student-t LCB (`df = 63, t = 2.989660`) = `3.88850984e-23` (`2^-74.4451`).
- Distribution & resampling diagnostics: skewness = `+0.3531` (positive right-skew), excess kurtosis = `+0.0379`, Jarque-Bera = `1.334` (`p = 0.5133`); 20,000-resample 99.8% percentile bootstrap LCB = `2^-74.4382`, studentized bootstrap-t LCB = `2^-74.4418` (both tighter than Student-t); distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-73.7)`, `0/64` clipped) = `2^-75.2966`.
- `C0_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[685, 1198, 465, 1942, 918]`; mean pool size: `[765.1, 1283.8, 667.8, 2040.8, 1019.2]`; mean stage `log2` survival: `[-18.4214, -13.9963, -15.2122, -5.0053, -8.0089]`.
- Raw 64 replicate 5-carrier union values (plain decimal scientific notation, 8 per line):
```text
4.644223e-23,2.897247e-23,2.897550e-23,3.213484e-23,3.195181e-23,4.030060e-23,4.244296e-23,4.684586e-23
4.090410e-23,3.597585e-23,4.402333e-23,3.114379e-23,4.233957e-23,3.621155e-23,3.327412e-23,4.910636e-23
4.537040e-23,5.488471e-23,4.017378e-23,4.103732e-23,4.736835e-23,3.373312e-23,4.775939e-23,3.146414e-23
3.376893e-23,3.409414e-23,4.152596e-23,3.890814e-23,3.640522e-23,3.674692e-23,5.434137e-23,3.987871e-23
4.147458e-23,5.375501e-23,5.272170e-23,4.293204e-23,4.248870e-23,3.722956e-23,3.817044e-23,5.478059e-23
6.155756e-23,4.590245e-23,4.950033e-23,4.080057e-23,2.641925e-23,4.250450e-23,4.677139e-23,4.405271e-23
4.388718e-23,4.170726e-23,4.593999e-23,3.706115e-23,3.790833e-23,4.463186e-23,4.239291e-23,4.355930e-23
3.748584e-23,4.360026e-23,3.658217e-23,4.449204e-23,4.557883e-23,5.696458e-23,3.777032e-23,3.303567e-23
```
- Equivalent `log2` replicate values (16 per line):
```text
-74.1889,-74.8697,-74.8695,-74.7202,-74.7284,-74.3935,-74.3188,-74.1764,-74.3721,-74.5573,-74.2661,-74.7654,-74.3223,-74.5479,-74.6699,-74.1084
-74.2226,-73.9479,-74.3981,-74.3674,-74.1604,-74.6502,-74.1486,-74.7506,-74.6486,-74.6348,-74.3503,-74.4443,-74.5402,-74.5267,-73.9623,-74.4087
-74.3521,-73.9779,-74.0059,-74.3023,-74.3173,-74.5079,-74.4719,-73.9507,-73.7824,-74.2058,-74.0969,-74.3758,-75.0028,-74.3167,-74.1787,-74.2651
-74.2705,-74.3440,-74.2046,-74.5144,-74.4818,-74.2463,-74.3205,-74.2814,-74.4980,-74.2800,-74.5332,-74.2508,-74.2160,-73.8943,-74.4871,-74.6803
```

#### Mode 0 (Uniform F_9(W_9) control, exact schedule)
- `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0 / 320` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `15,809` independently recompressed 39-step SHA-256 collisions across 5 disjoint carriers).
- `mean = 4.17467037e-23` (`2^-74.3427`), `sd = 7.23624418e-24`, `se = 9.04530522e-25` (`se/mean = 0.0217`), one-sided 99.8% (5-way Bonferroni) Student-t LCB (`df = 63, t = 2.989660`) = `3.90424650e-23` (`2^-74.4393`).
- Distribution & resampling diagnostics: skewness = `+0.3980` (positive right-skew), excess kurtosis = `-0.5497`, Jarque-Bera = `2.496` (`p = 0.2871`); 20,000-resample 99.8% percentile bootstrap LCB = `2^-74.4320`, studentized bootstrap-t LCB = `2^-74.4349` (both tighter than Student-t); distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-73.7)`, `0/64` clipped) = `2^-75.2860`.
- `C0_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[704, 1185, 526, 1968, 894]`; mean pool size: `[774.0, 1275.0, 681.0, 2049.7, 1016.0]`; mean stage `log2` survival: `[-18.405, -14.0064, -15.1811, -4.9991, -8.0139]`.
- Raw 64 replicate 5-carrier union values (plain decimal scientific notation, 8 per line):
```text
3.931989e-23,3.434015e-23,5.164004e-23,5.154367e-23,2.810993e-23,3.564524e-23,4.994722e-23,5.995115e-23
5.583636e-23,3.916545e-23,4.351444e-23,4.357088e-23,3.146726e-23,3.247880e-23,2.969109e-23,3.841495e-23
4.951597e-23,3.192174e-23,3.602865e-23,3.437816e-23,4.543766e-23,4.380168e-23,5.318895e-23,5.241496e-23
5.264601e-23,3.636484e-23,3.988345e-23,4.004816e-23,3.226441e-23,3.593424e-23,4.480949e-23,3.691310e-23
3.801942e-23,4.233447e-23,3.905209e-23,4.008876e-23,4.860010e-23,4.012909e-23,3.346164e-23,4.198857e-23
3.841427e-23,4.470424e-23,5.625539e-23,3.663550e-23,4.368862e-23,3.769594e-23,4.984347e-23,5.010512e-23
4.885804e-23,3.466683e-23,4.386751e-23,3.937307e-23,4.062044e-23,4.006656e-23,5.198468e-23,3.279082e-23
3.334805e-23,4.480114e-23,4.352204e-23,4.501802e-23,4.136284e-23,4.767039e-23,3.503195e-23,3.760196e-23
```
- Equivalent `log2` replicate values (16 per line):
```text
-74.4291,-74.6244,-74.0359,-74.0386,-74.9133,-74.5706,-74.0839,-73.8206,-73.9231,-74.4348,-74.2829,-74.2810,-74.7505,-74.7048,-74.8343,-74.4627
-74.0965,-74.7298,-74.5552,-74.6229,-74.2205,-74.2734,-73.9932,-74.0144,-74.0080,-74.5418,-74.4086,-74.4026,-74.7144,-74.5590,-74.2405,-74.5202
-74.4776,-74.3225,-74.4389,-74.4011,-74.1234,-74.3997,-74.6618,-74.3343,-74.4627,-74.2439,-73.9124,-74.5311,-74.2771,-74.4899,-74.0869,-74.0794
-74.1158,-74.6108,-74.2712,-74.4271,-74.3821,-74.4019,-74.0263,-74.6911,-74.6667,-74.2408,-74.2826,-74.2338,-74.3560,-74.1513,-74.5957,-74.4935
```

#### Mode 3 (Exact P0b id=351 domain: uniform W_3..W_7 + W_8 in F_8, frozen MP_351[9], exact schedule)
- `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0 / 320` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `15,891` independently recompressed 39-step SHA-256 collisions across 5 disjoint carriers).
- `mean = 4.08395005e-23` (`2^-74.3744`), `sd = 6.68309058e-24`, `se = 8.35386322e-25` (`se/mean = 0.0205`), one-sided 99.8% (5-way Bonferroni) Student-t LCB (`df = 63, t = 2.989660`) = `3.83419794e-23` (`2^-74.4654`).
- Distribution & resampling diagnostics: skewness = `+1.1347` (positive right-skew), excess kurtosis = `+2.3748`, Jarque-Bera = `28.773` (`p = 0.0000`); 20,000-resample 99.8% percentile bootstrap LCB = `2^-74.4561`, studentized bootstrap-t LCB = `2^-74.4532` (both tighter than Student-t); distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-73.7)`, `1/64` clipped) = `2^-75.3288`.
- `C0_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[718, 1214, 547, 1953, 903]`; mean pool size: `[768.5, 1287.7, 670.2, 2048.8, 1020.8]`; mean stage `log2` survival: `[-18.415, -13.9918, -15.205, -4.9998, -8.0064]`.
- Raw 64 replicate 5-carrier union values (plain decimal scientific notation, 8 per line):
```text
3.884371e-23,4.251143e-23,3.627005e-23,3.688088e-23,3.672989e-23,5.249494e-23,3.435722e-23,4.592307e-23
3.733818e-23,5.057857e-23,3.398016e-23,3.603816e-23,3.380485e-23,3.838929e-23,3.547567e-23,4.022548e-23
4.142896e-23,3.299143e-23,6.651802e-23,3.642959e-23,4.154750e-23,5.027658e-23,4.072144e-23,3.830909e-23
4.083174e-23,5.384994e-23,4.309445e-23,3.051659e-23,3.803501e-23,2.884253e-23,3.739803e-23,3.882098e-23
4.701933e-23,3.524483e-23,4.265418e-23,4.779743e-23,4.414575e-23,4.195296e-23,5.778371e-23,4.280415e-23
4.514716e-23,4.651521e-23,3.843842e-23,4.674043e-23,4.418610e-23,3.435848e-23,3.696232e-23,4.050699e-23
4.072480e-23,4.440501e-23,4.762753e-23,3.834297e-23,2.960094e-23,3.248507e-23,3.801588e-23,3.584644e-23
3.879485e-23,4.248936e-23,3.925263e-23,4.682605e-23,3.394520e-23,4.264390e-23,3.674589e-23,4.427065e-23
```
- Equivalent `log2` replicate values (16 per line):
```text
-74.4467,-74.3165,-74.5456,-74.5215,-74.5274,-74.0122,-74.6237,-74.2051,-74.5037,-74.0658,-74.6397,-74.5548,-74.6471,-74.4636,-74.5775,-74.3962
-74.3537,-74.6823,-73.6706,-74.5392,-74.3496,-74.0745,-74.3786,-74.4667,-74.3747,-73.9754,-74.2968,-74.7948,-74.4770,-74.8761,-74.5014,-74.4475
-74.1711,-74.5869,-74.3117,-74.1474,-74.2621,-74.3356,-73.8737,-74.3066,-74.2297,-74.1866,-74.4618,-74.1797,-74.2608,-74.6237,-74.5183,-74.3862
-74.3784,-74.2536,-74.1526,-74.4654,-74.8387,-74.7046,-74.4777,-74.5625,-74.4485,-74.3172,-74.4316,-74.1770,-74.6411,-74.3120,-74.5268,-74.2580
```

---

## Appendix G. This Entry: `2f959905` with Each Narrow-Condition Branch Priced as `branch_if`

G.0 Lineage. This entry is 0xplemonade's `2f959905` (`88.159674331609`) with one change: the price of the branches whose condition is a 1-bit or narrow-width value. Everything above Appendix G is `2f959905`'s proof as filed, including its first-person voice in its Sections 1-7 and Section 8 list, except the figures and sentences restated in place and listed in G.2. The attack, the Double-Claw v2 engine, every operation count of Sections 4 and 5, `G_WIN`, the panels, the four experiments, the premises H1, H2, H4, H5 and H6 and the success analysis are all `2f959905`'s, and its lineage (Section 8: `1580e717`, `76d8a279`, `d3a46ae6`, `af429d1e`, `34f315ca`, `ed3c6548`, `7178e6ba`, `3a14a131`, `d09c92ee`, `38d764c9`) is credited through it. The pricing is Jbenisek's `d09c92ee` G.27: a branch on the 1-bit result of a separately charged compare is the caps-v7 compare plus one `branch_if`. Our `38d764c9` applied it to `3a14a131`'s branch count (its Appendix G.BR; AI-judge verdict VALID, in review). What is ours here is only its application to `2f959905`'s online and `P0b` branch counts (G.BR, G.P0b), the `S2` join charge (G.BR.2) and the figures restated from them.

G.BR Branch price. Caps v7 publishes `wasm.control.branch_if = 192`, `branch = 192` and `return = 192` (`scoring-policies/hashsmash-operation-gate-caps-v7.json` lines 7340, 7339 and 7348); the caps generator defines `branch_if` as `integer_caps_by_width[64].select` (`scripts/reference_operation_gate_caps_v6.py` L399-L400), a program-counter select on a 1-bit selector. `2f959905` prices every control transfer as `old_word_ram_primitive_caps.conditional-branch256 = 1,532`, the branch of a 256-bit register ISA. `GATE_LEDGER.md` ("Counting the work") allows a mixed machine, 256-bit word operations at the old-primitive caps and fixed-width integer operations at `integer_caps_by_width`, and `2f959905` already prices most of its work at `integer_caps_by_width`. This entry prices each branch by the machine its condition comes from. A branch whose condition is produced at a narrow width (an `integer_caps_by_width` compare, an `equal1` on a wire bit or a 1-bit select output) is one `branch_if` (`192`), and an unconditional transfer is one `branch` or `return` (`192`). A branch whose condition comes from an old-word-RAM 256-bit compare stays at `conditional-branch256 = 1,532` (G.BR.0). The branch counts are `2f959905`'s, unchanged: online `G_WIN * 14,623,566 + (G_WIN + 2) = 2,985,019,210,502,608,762,176,339,970` (L723 as filed: the sum over L693-L708 of multiplier x `cbranch256`, plus the `G_WIN + 1` outer loop headers and the final return of L267-L268, L389), and `P0b` `34 * 2^{78} + 4` (L180-L181, L185). Online, `118,800,301,289,810,400,034,095,105` branches stay in category `owr_cbranch256` at `1,532` (`182,002,061,575,989,532,852,233,700,860` gates) and `2,866,218,909,212,798,362,142,244,865` go to the direct component `online_branch_if` at `192` (`550,314,030,568,857,285,531,311,014,080` gates); the engine's cap tables have no `wasm` table, so a branch priced from `wasm.control` is a direct component, as in `38d764c9` and `d09c92ee`. Every compare stays in its own category at its own cap.

G.BR.0 Branches kept at `conditional-branch256`. Three kinds of branch site test the result of an old-word-RAM 256-bit compare. They have the shape of the organizer's worked example (`docs/announcements/2026-12-gate-ledger-scoring.md` L101-L116: `EQ`/`LTU` at `equal256`/`unsigned-order256`, then `BNZ` at `conditional-branch256 = 1,532`), and they stay at `1,532`: (1) `S9` `if (hit_{u14_b} != 0)` (L346), two per execution, where `hit` is a 256-bit register reduced by `not-equal256` (`511`): `2 x 291,000 = 582,000` per window; (2) the outer loop header `win_idx < G_WIN` (L267-L268), a 256-bit counter compared by `unsigned-order256`: `G_WIN + 1`; (3) the `P0b` tests `while (trial < 2^82)` (L157) and `if (h_p0b + 2 > 2^79)` (L162) on `unsigned-order256`: `17 * 2^{78} + 2` (G.P0b). The `192` applies only where the branch tests a bit that is already one bit or is produced at a narrow width.

G.BR.1 Per-site argument. For each Section 5.1b row: the branches per execution (`cbranch256`), the 1-bit compare results in the same row net of those consumed by latched loads/stores (each `load256_latched`/`store256_latched` spends one `ucomp32` on its bounds bit, which feeds its `select32` and the `oob_ok` latch, not a branch), what each branch tests, and its price. In every row the net compares are at least the branches.

| Row (Section 5.1b) | Branches | Net 1-bit compares | What each branch tests (pseudocode line); price |
| --- | ---: | ---: | --- |
| `S0_cv_setup` (L693) | `11` | `11` (`ucomp32` 89 - 79 latched; `equal1` 1) | `cvi` loop header (L273) and the 9 `blk` loop tests (L279) on their counter `ucomp32`; end-of-CV `if (!oob_ok)` (L385) on `equal1`; all `192` |
| `S0_win_exit_abort` (L694) | `26` | `26` (`ucomp64` 13, `not_equal64` 5, `not_equal32` 3, `ucomp32` 3, `equal1` 2) | final `cvi` exit, end-of-window `if (!oob_ok)` (L387), the 13 cap aborts `c_* >= CAP_*` on `ucomp64`, and the S2-prefix/S4/S10/loop-entry abort headroom; all `192` |
| `S1_bitslice_band6` (L695) | `5` | `5` (`ucomp32` 6 - 6 latched; `equal1` 1, `not_equal64` 4) | `if (!oob_ok)` (L282) on `equal1`; the 4 limb exits `while (m != 0)` (L285) on `not_equal64`; all `192` |
| `S2_odd_bm1` / `S2_even_bm1` (L696, L697) | `4` (+ `1` join in `S2_odd`) | `4` (`ucomp64` 1, `equal1` 1, `not_equal32` 1, `not_equal64` 1) | `if ((X_val >> 6) & 1)` (L291) on `equal1` (G.BR.2); `c_band_odd`/`c_band_even` cap (L292, L298) on `ucomp64`; `while (m != 0)` (L285) on `not_equal64`; `bm1_mask` exit (L303) on `not_equal32`; all `192`; plus the then-arm join jump (G.BR.2) at `192` |
| `S3_bm1_to_bm2` (L698) | `3` | `3` (`ucomp32` 2 - 2 latched; `ucomp64` 1, `equal1` 1, `not_equal32` 1) | `c_bm1` cap (L304) on `ucomp64`; `bit_select256(...) == 0` (L308) on `equal1` (G.BR.2); `while (bm1_mask != 0)` (L303) on `not_equal32`; all `192` |
| `S4_bm2_swar18x14` (L699) | `2` | `2` (`ucomp32` 2 - 2 latched; `ucomp64` 1, `not_equal32` 1) | `c_bm2` cap (L309); `if (slot_mask == 0)` (L314) on the 18-bit gathered mask; both `192` |
| `S4b_swar_enter` (L700) | `2` | `2` (`ucomp64` 1, `not_equal32` 1) | `c_swar` cap (L315); `while (slot_mask != 0)` exit (L316); both `192` |
| `S5_slot_u6_cse` (L701) | `3` | `3` (`ucomp64` 1, `not_equal32` 2) | `c_slot` cap (L317); `while (slot_mask != 0)` (L316); `(diff & 0xbfffffff) != 0` (L322); all `192` |
| `S7_claw_s2_setup` (L702) | `2` | `2` (`ucomp32` 24 - 23 latched; `ucomp64` 1) | `c_claw` cap (L324); `bi` loop exit (L331); both `192` |
| `S8_s2_q11_block` (L703) | `3` | `3` (`ucomp32` 21 - 19 latched; `ucomp64` 1) | `c_s2blk` cap (L332); `bi` loop header (L331); `ti` loop exit (L337); all `192` |
| `S9_s2_rlut_eval` (L704) | `4` | `4` (`ucomp32` 20 - 19 latched; `ucomp64` 1, `not_equal256` 2) | `c_s2ev` cap (L338) and `ti` loop header (L337) at `192`; `if (hit_{u14_b} != 0)` x 2 (L346) on `not-equal256` of a 256-bit register: **`1,532`** (G.BR.0) |
| `S10_s2_y_f10` (L705) | `7` | `39` (`ucomp64` 1, `equal32` 1, `not_equal64` 37) | `c_s2y` cap (L350); `f10_ok` (L354, L405) on `equal32`; limb loops `while (hm != 0)` (L349) on `not_equal64`; all `192` |
| `S10b_a3_2f2_check` (L706) | `17` | `17` (`ucomp32` 1 - 1 latched; `ucomp64` 1, `not_equal32` 16) | `c_s2f10` cap (L355); the 8 x 2 span checks (L360-L361) on `not_equal32`; all `192` |
| `S12_f10_dedup_f8` (L707) | `3` | `132` (`ucomp64` 1, `ucomp32` 33, `equal32` 97, `not_equal32` 1) | `c_f10` cap (L362); `if (dup != 0)` (L367) on `not_equal32`; `f8_ok(w8)` (L373, L404) on `equal32`; all `192` |
| `S13_good_pair_verify` (L708) | `13` | `18` (`ucomp32` 8 - 8 checked stores; `ucomp64` 1, `equal1` 9, `equal32` 8) | 11 conditional: `c_good` cap (L374); `if (!oob_ok)` (L375) on `equal1`; 8 `store256_checked` bounds tests (L382, L423-L424) on `equal1` of their `ucomp32` bit; `if (eq)` (L379-L380) on the `8 equal32` + `and32` chain (G.BR.2). 2 unconditional: `return FOUND` (L383), `goto done_cv` (L384). All `192` |
| outer loop (L267-L268, L389) | `G_WIN + 2` | `G_WIN + 1` (`owr_uorder256`, L722) | `G_WIN + 1` headers on `win_idx < G_WIN` (`unsigned-order256` of a 256-bit counter): **`1,532`** (G.BR.0); final `return NOT_FOUND` (L389), unconditional: `192` |

G.BR.2 Single-bit conditions, the `S2` join and unconditional transfers. (a) `S2` `if ((X_val >> 6) & 1)` (L291): bit 6 of `X_val` is a fixed wire slice (0 gates); the test of that bit is the `equal1` charged in each `S2` row (L696, L697), whose four compares (`ucomp64`, `equal1`, `not_equal32`, `not_equal64`) match its four branches. As exhibited, the then-arm (L292-L296) and the else-arm (L298-L302) rejoin at the shared `while (bm1_mask != 0)` loop (L303), so the then-arm ends in one unconditional jump over the else-arm. `2f959905` does not count it; here it is charged: at most `CAP_BAND_ODD = 399,000` per window (the then-arm runs only after `c_band_odd++`, L292), `G_WIN * 399,000 = 81,445,427,438,499,847,274,496,000` jumps at caps-v7 `branch = 192` (line 7339), the direct component `online_join_branch` (`15,637,522,068,191,970,676,703,232,000` gates; without it `B` would be `16,570,218,145,832,034,309,455,247,640,507`, `time_log2 = 87.858152277085`). (b) `S3` `bit_select256(...) == 0` (L308): `bit_select256` (L427-L433) ends in a `select1` and returns one bit, charged in the row's select tree; the zero test is the row's `equal1` (L698), and its three compares match its three branches. (c) `S13` `if (eq)` (L379-L380): `eq` is the 1-bit AND of the eight `equal32` digest-word compares, charged as `equal32` and `and32` in the `S13` row (L708). (d) `return FOUND`, `goto done_cv` and the final `return NOT_FOUND` (L383, L384, L389) are unconditional transfers, priced at caps-v7 `branch`/`return = 192` (lines 7339, 7348). `store256_checked` (L423) is `414` gates at `branch_if`. The per-load sensitivity row of Section 7.1 (L850) re-prices its extra branch the same way (`equal1 + branch_if = +193` gates per dynamic `load256`/`store256_latched`).

G.P0b Preprocessing split. `2f959905` charges `P0b`'s `69 * 2^{78} + 7` `u256`/branch operations as `70 * 2^{78}` at `conditional-branch256` (L179-L181, L753). Here that bundle is split by operation class, with the total count kept exactly at `70 * 2^{78}`. Of the `34 * 2^{78} + 4` branches (L180's `34 * 2^{78} + 3` plus the startup branch of L181/L185), the slots for the branches on narrow conditions, `17 * 2^{78} + 2` (covering `2^{82} + 2^{78} + 1`: `f8_ok(m8)` on its `equal32` (`2^{82}`, L161, L404), `if (eq)` on the `8 equal32 + 7 and32` chain (`<= 2^{78}`, L176-L177) and the runtime startup check on the same chain (L185)), are at `branch_if = 192` in the direct component `preproc_p0b_branch_if`; the `17 * 2^{78} + 2` on `unsigned-order256` results, the `while (trial < 2^82)` header (`<= 2^{82} + 1`, L157) and the `h_p0b + 2 > 2^79` break (`<= 2^{78} + 1`, L162), stay at `conditional-branch256 = 1,532` (G.BR.0). `18 * 2^{78} + 1` `add256` (L158, L162-L163) are at `add-mod-2^256 = 1,274` in `preproc_p0b_add256`, and `17 * 2^{78} + 2` `uorder256` (L157, L162) at `unsigned-order256 = 1,021` in `preproc_p0b_uorder256`. `preproc_p0b_ctrl_u256` keeps the `17 * 2^{78} + 2` order-fed branches and the headroom `70 * 2^{78} - (69 * 2^{78} + 7) = 2^{78} - 7`, in all `18 * 2^{78} - 5`, at `1,532`. `P0b` gates fall from `46,141,676,220,141,359,025,597,972,480` to `35,227,796,152,115,390,493,644,288,136`, `B_preproc` from `86,721,099,191,340,876,992,792,890,490` to `75,807,219,123,314,908,460,839,206,146`, and `preprocessing_log2` from `80.280158` to `80.086111` (`0.457%` of `B_total`).

G.1 What does not change. The exhibited algorithm (Sections 2-4), every operation count of Sections 4.3, 5.1b and 5.2 and of `P0..P3` (v3 raises the caps `CAP_P1` to `2^{33}` and `CAP_P3` to `2^{34}` so that they bound the literal counts of G.ADV.1), `G_WIN = 204,123,878,291,979,567,104`, `mu_cv1_LB = 64.4`, `p_tail_LB = 2^{-74.4655}`, all panels and Appendix A, the success bound (`>= 0.394891 >= 0.39`), memory (`<= 970,252 B` plus at most `1,188 B` for the RO block of G.ADV, `<= 971,440 B`, `memory_log2_bytes = 20`), advice (`9`; `492 B` with the field map of G.ADV), the four experiments and both manifests (byte-identical), and the premises H1, H2, H4, H5 and H6 are all `2f959905`'s. No constant is selected from any panel by this change. The stated `B` is exactly `2f959905`'s minus the re-priced difference plus the join charge: `20,421,865,364,245,210,083,257,809,443,951 - 1,340 x 2,866,218,909,212,798,362,142,244,865 - (1,340 x (17 * 2^{78} + 2) + 258 x (18 * 2^{78} + 1) + 511 x (17 * 2^{78} + 2)) + 192 x 81,445,427,438,499,847,274,496,000 = 20,421,865,364,245,210,083,257,809,443,951 - 3,840,733,338,345,149,805,270,608,119,100 - 10,913,880,068,025,968,531,953,684,344 + 15,637,522,068,191,970,676,703,232,000 = 16,585,855,667,900,226,280,131,950,872,507`, plus the one-time startup and setup charge of G.ADV (`4,679,338` gates): `B = 16,585,855,667,900,226,280,131,955,551,845`; v3 adds `(2^{33} + 2^{32}) x 50,099 = 645,520,699,686,912` for the raised `P1`/`P3` caps: `B = 16,585,855,667,900,226,925,652,655,238,757`, giving `time_log2 = 87.859513124412` (`-0.300161` bits vs `2f959905`). Per Super-Window, `B_win` changes from `99,621,581,042` to `80,882,490,602`. The experiments are byte-identical to `2f959905`'s. In the organizer's Docker image (1 CPU, 128 MB) the two slowest, `r39-smc-tail-probe` and `r39-e2e-claw-kernel`, took `4.4-8.6 s` and `4.2-7.2 s` of the `20 s` limit across the v1-v3 runs (G.ADV, NOTE); an earlier run outside the container on a loaded machine used `16.8 s` CPU and up to `23.9 s` wall, so the margin depends on the host. L768's `<= 7.6s` is `2f959905`'s own measurement and is left as filed.

G.2 Restated lines (in place, same line numbers; every edited cited line re-cited in `gate-ledger.json`): L1, L5, L10, L11, L13, L14, L123, L257, L259, L423, L664, L670, L671, L672, L673, L674, L675, L676, L677, L678, L679, L680, L681, L682, L683, L684, L685, L686, L687, L723, L753, L758, L759, L760, L811, L842, L847, L849, L850, L851, L852, L853, L854, L855, L861; in v2 also L185, L259, L270, L725, L757, L758, L759 and G.1, G.2, G.3 (L1077, L1079, L1081). These are: the title and the claimed resources (L1, L10-L14), and L5 and L861, which now describe this entry in the third person with its margins against `1580e717` and `2f959905`; the `P0b` charge (L123, L257, L259); the `store256_checked` gate figure (L423, `1,754 -> 414`); the Section 5 heading (L664); the Section 5.1 Gates/Call, Gates/Super-Window and Share columns and `B_win` (L670-L687, with the `S2_odd` join and the `S9` branches at `1,532` noted in their rows); the branch row of the ledger table (L723, now the category and the two online direct components) and the `P0b` row (L753, now four entries); the ledger totals (L758-L760); the truncated Maurer-Pontil sensitivity time (L811); the `P0b` charge and share in H5 (L842); Section 7.1 (L847-L855: every scenario recomputed at the new prices; the per-load row re-priced at `+193` gates per load). In v2: L185, L270 and L725 point to the startup charge of G.ADV; L259, L757-L759 and G.1 include it in `B_preproc` and `B` (`time_log2` is unchanged at 12 decimals); G.3 checks it. In v3 also L14, L16, L127, L187, L190, L198, L230, L231, L233, L234, L237, L245, L252, L256, L259, L752, L756 (the startup row of the ledger table), L757 (heading), L758, L759 and G.1-G.3: the `P1`, `P2` and `P3` bounds of G.ADV.1 with `CAP_P1 = 2^{33}` and `CAP_P3 = 2^{34}`, `preproc_det_ops`, `B_preproc` and `B` (`time_log2` and `preprocessing_log2` unchanged), the `492 B` advice tally and the note that the Table-10 masks are `P0a` program constants (L127). The other `cbranch256` annotations in the pseudocode (Sections 4.1-4.4) and the `cbranch256` column of Section 5.1b are counts; they are priced as in G.BR and G.P0b.

G.3 Checker. The script below is standalone (Python 3 standard library). Run from the candidate directory, it reads `gate-ledger.json`, this proof's Section 5.1b rows and the published caps (`scoring-policies/hashsmash-operation-gate-caps-v7.json`, `cost-models/collision-gates-v2.json`), checks that every row has at least as many net 1-bit compares as branches, recomputes the per-window branch count and `B_win` (S9's two `hit != 0` branches at `1,532`, the `S2` join at `192`, every other branch at `branch_if`), resolves every ledger cap from the published tables, checks the online split, the three direct components, the exact `P0b` split, `preproc_det_ops` with the v3 caps and the startup categories of G.ADV, and asserts `B` and `time_log2` (`ceil_12(log2(B / 59,073))`). It prints `G.3 CHECK OK`.

```python
# Appendix G.3 checker: recomputes B and time_log2 from gate-ledger.json, proof.md (Section 5.1b) and the published caps.
# Usage: python3 g3_check.py [candidate_dir] [repo_root]   (defaults: . and candidate_dir/../../..). Stdlib only.
import json, os, re, sys
from decimal import Decimal, ROUND_CEILING, localcontext
C = sys.argv[1] if len(sys.argv) > 1 else '.'
R = sys.argv[2] if len(sys.argv) > 2 else os.path.join(C, '..', '..', '..')
rd = lambda *p: json.load(open(os.path.join(*p), encoding='utf-8'))
led = rd(C, 'gate-ledger.json')
caps = rd(R, 'scoring-policies', 'hashsmash-operation-gate-caps-v7.json')
owr = {i['id']: i['gate_cap'] for i in rd(R, 'cost-models', 'collision-gates-v2.json')['legacy_conversions'][
    'collision-frontier-v5-k6375-v1']['covered_primitives']}
ctl = caps['wasm']['control']
BR = ctl['branch_if']
assert BR == ctl['branch'] == ctl['return'] == 192 and owr['conditional-branch256'] == 1532
G, P, N, D = 204123878291979567104, 1 << 78, 67133, 59073


def ev(e):
    o = e['op']
    if o == 'literal':
        return int(e['value'])
    if o == 'ceil_power_of_two':
        return 1 << int(e['exponent'])
    a = [ev(x) for x in e['args']]
    if o == 'add':
        return sum(a)
    if o == 'subtract':
        assert a[0] >= a[1]
        return a[0] - a[1]
    assert o == 'multiply'
    r = 1
    for x in a:
        r *= x
    return r


# 1. Section 5.1b rows: branch count per window, B_win, and compares >= branches per row.
# S9 (L704): its 2 `hit != 0` branches test a not-equal256 result and stay at conditional-branch256 (G.BR.0).
# S2_odd (L696): + 1 join jump over the else-arm at wasm branch = 192 (G.BR.2).
OPS = {'add': 'add', 'sub': 'subtract', 'and': 'and', 'or': 'or', 'xor': 'xor', 'ucomp': 'unsigned_compare',
       'select': 'select', 'ctz': 'ctz', 'equal': 'equal', 'not_equal': 'not_equal'}
O256 = {'and256': 'and256', 'or256': 'or256', 'xor256': 'xor256', 'sub256': 'subtract-mod-2^256',
        'not_equal256': 'not-equal256', 'load256': 'one-word-load256', 'store256': 'one-word-store256',
        'rand256': 'independent-uniform-random256'}


def cap(p):
    if p == 'cbranch256':
        return BR
    if p in O256:
        return owr[O256[p]]
    op, w = re.fullmatch(r'([a-z_]+?)(\d+)', p).groups()
    return caps['integer_caps_by_width'][w][OPS[op]]


CMP = ('ucomp32', 'ucomp64', 'equal1', 'equal32', 'not_equal32', 'not_equal64', 'not_equal256')
L = open(os.path.join(C, 'proof.md'), encoding='utf-8').read().splitlines()
nb = bw = 0
for n in range(693, 709):
    f = [x.strip() for x in L[n - 1].strip().strip('|').split('|')]
    m = int(f[1].strip('`').replace(',', ''))
    ops = {k: int(v) for k, v in re.findall(r'`(\w+)`:(\d+)', f[2])}
    br = ops.get('cbranch256', 0)
    net = sum(ops.get(k, 0) for k in CMP) - ops.get('load256', 0) - ops.get('store256', 0)
    assert net >= br, (n, net, br)  # S13: 18 >= 13 (11 conditional + 2 unconditional)
    nb += m * br
    bw += m * (sum(cap(k) * v for k, v in ops.items()) + (2 * (owr['conditional-branch256'] - BR) if n == 704 else 0)
               + (ctl['branch'] if n == 696 else 0))
    if n == 704:
        wide = m * 2
    if n == 696:
        join = m
bw += 25088 * N
assert nb == 14623566 and wide == 582000 and join == 399000 and bw == 80882490602, (nb, wide, join, bw)
# 2. The ledger, every cap resolved from the published tables.
B = 0
for c in led['categories']:
    cp = c['cap']
    v = owr[cp['name']] if cp['table'] == 'old_word_ram_primitive_caps' else caps[cp['table']][str(cp['width'])][cp['name']]
    assert v == cp['value'], c['id']
    B += ev(c['count']) * v
B += ev(led['target_compressions']['count']) * N
dc = {d['id']: ev(d['gate_count']) for d in led['direct_gate_components']}
assert dc == {'online_branch_if': (G * (nb - wide) + 1) * BR, 'online_join_branch': G * join * ctl['branch'],
              'preproc_p0b_branch_if': (17 * P + 2) * BR}, dc
B += sum(dc.values())
cat = {c['id']: ev(c['count']) for c in led['categories']}
# online: wide (1,532) + narrow (192) = 2f959905's G_WIN * 14,623,566 + G_WIN + 2
assert cat['owr_cbranch256'] == G * wide + G + 1 and cat['owr_cbranch256'] + G * (nb - wide) + 1 == G * nb + G + 2
# P0b: 17*2^78+2 narrow branches (192) + add256 + uorder256 + (17*2^78+2 order-fed branches + 2^78-7 headroom) = 70*2^78
assert cat['preproc_p0b_ctrl_u256'] == 17 * P + 2 + P - 7
assert cat['preproc_p0b_add256'] + cat['preproc_p0b_uorder256'] + cat['preproc_p0b_ctrl_u256'] + 17 * P + 2 == 70 * P
# 3. Startup (G.ADV): 530 checked field reads + 64 checked RO-block stores, 1,024 derivation u32 ops.
RD, WR = 18 + 512, 64
SU = {'startup_adv_add32': RD + WR, 'startup_adv_ucomp32': RD + WR, 'startup_adv_select32': RD + WR,
      'startup_adv_equal1': RD + WR, 'startup_adv_cbranch256': RD + WR, 'startup_adv_load256': RD,
      'startup_adv_store256': WR, 'startup_adv_vshift256': RD, 'startup_adv_and256': RD, 'startup_derive_u32': 1024}
capof = {c['id']: c['cap']['value'] for c in led['categories']}
assert all(cat[k] == v for k, v in SU.items()), {k: cat.get(k) for k in SU}
su = sum(cat[k] * capof[k] for k in SU)
per = (cap('add32') + cap('ucomp32') + cap('select32') + cap('equal1') + owr['conditional-branch256'])
assert su == (RD + WR) * per + RD * (owr['variable-logical-shift256'] + owr['and256']) + 1024 * cap('add32') == 4679338, su
# 3b. preproc_det_ops: CAP_P2 + CAP_P0a + CAP_P3 + CAP_P1 = 2^58 + 2^47 + 2^34 + 2^33 (v3: P3 and P1 caps raised, G.ADV.1).
assert cat['preproc_det_ops'] == 2**58 + 2**47 + 2**34 + 2**33 and capof['preproc_det_ops'] == 50099, cat['preproc_det_ops']
# 4. B equals 2f959905's B minus the re-priced difference, plus the join and the startup charge; time_log2. v3 adds the raised P1/P3 caps.
OLD = 20421865364245210083257809443951
d = 1340 * (G * (nb - wide) + 1) + 1340 * (17 * P + 2) + 258 * (18 * P + 1) + 511 * (17 * P + 2) - 192 * G * join
assert B == OLD - d + su + (2**33 + 2**32) * 50099 == 16585855667900226925652655238757, B
with localcontext() as x:
    x.prec = 128
    t = format(((Decimal(B) / D).ln() / Decimal(2).ln()).quantize(Decimal('1e-12'), rounding=ROUND_CEILING), '.12f')
assert t == '87.859513124412' == led['totals']['time_log2'] and str(B) == led['totals']['absolute_gate_work_bound'], t
print('G.3 CHECK OK', 'B', B, 'time_log2', t, 'B_win', bw, 'branches/window', nb, 'startup', su)
```

G.ADV Startup advice access, setup reads and coverage (answers the coverage finding on `903dd3b5`: "Startup advice access is omitted"). `2f959905` says the runtime loads the 56-byte `id=351` advice (L185) and keeps the online constants in preloaded scalar registers (L270-L272, L112), but no ledger category counted those reads, their address supply, alignment or extraction. This entry charges them explicitly, once per run, with the lowering below. Every step is priced at a published cap for the width the program uses; nothing is free beyond the published zero-gate caps (`load-immediate256`, `one-word-load256`, `one-word-store256`, fixed wiring and register moves, all `0`).

Read set and its bound. The runtime constants live in one RO block of at most `64` words, written once by `ro_init` from compile-time immediates. Startup A is straight-line code with one `adv_read` per named register, so no field is read twice: at most `64 x 8 = 512` 32-bit field reads from `ADV_BASE`, whatever the block holds. `18` more checked reads preload `coset_0..coset_17` (L270) in Setup B. That makes `530` checked reads and `64` checked stores in all.

Field map (every startup-loaded register and its source). The block holds:
- the `56 B` `id=351` core: `A4..A7`, `E8..E11`, `W12..W15`, `G16`, `G17` (`14` words; the `P0b` registers `a4..a7`, `e8` and `m12..m15`);
- the `92 B` witness: `CV_351[0..7]`, `W0..W11` of the core-carrying message and `E5..E7` of `id=351` (`23` words; the `P0b` registers `e5..e7`, `m0..m2`, `m9..m11` and the startup check's `CV_351` and 16-word message, L185);
- the `144 B` Table-10 constants `DELTA[8..15]`, `dA`, `dE`, `E8_L2`, `E9_L2`, `L2_E_BASE` (L127-L129);
- the `200 B` carrier specs.

`56 + 92 + 144 + 200 = 492 B <= 512 B`, so `nonuniform_advice_log2_bytes = 9` holds (L16 is restated to include the witness). The Table-10 masks `(A_FM, A_FV, A_XV, E_FM, E_FV, E_XV)[8..18]` of L129 are not runtime advice: only `P0a` reads them, offline. At L545 and L552-L555 (unrolled) they are compile-time immediates. At L575 (inside the non-unrolled `for r = 8 .. 17` of L574) they are indexed reads from a `264 B` constant table (`6 x 11` words) held in the program's code allowance, and those reads are metered inside the `<= 650` capped ops that L143 counts in `p0a_ops` under `CAP_P0a`. L127 is restated accordingly. The runtime advice is the `492 B` of the field map. `NLANE_BIT_*`, `M_SLOT8` and `M_TAG_EMP` are compile-time immediates (L272), and so are `K39`, `FIPS_IV` and `B_2` (program text). Naming: in the proof's `P0b` (L154-L175) the array `m0..m15` carries the core's `W12..W15` (the experiments' `MP_351`), and `mp = m + DELTA` (L164) is the experiments' `M_351`.

Placement. `ADV_BASE = 0x3f40`: the block occupies `0x3f40..0x3f7f` (`64` words), at the top of the unused gap `0x3d12..0x3f7f` of L112. The four gaps of L112 hold `3,016` words; the other residents L112 places in them total `6,116 B` (`<= 192` words) and are placed outside `0x3f40..0x3f7f`, as is the code allowance, so nothing overlaps the block. L112 budgets `860 B` for RO constants; the full `64`-word block is `2,048 B`, so non-code RAM is at most `1,188 B` above L112's subtotal: peak `<= 970,252 + 1,188 = 971,440 B < 2^{20}`, and `memory_log2_bytes = 20` is unchanged.

Derived scalars. `derive()` executes exactly `20` `u32` operations (`6 add32`, `6 sub32`, `8 xor32`; `2,104` gates at their own caps). They are charged as `1,024` operations at `integer_caps_by_width[32].add = 154`, the largest cap among the operations `derive()` uses (add/subtract `154`, xor `32`, fixed rotations and shifts `0`): a stated over-charge. `C_base` is `C_BASE` of the base's experiment `verify_e2e_claw_kernel.py` (L56, L370), and `C_base_c = C_base`. `e7_base` and `c_e6_base` (L188) are computed inside `P1`, under `CAP_P1`. The startup check itself (`15 u32`, `1` branch, `2` compressions, L185) stays where `2f959905` charged it.

```text
// Startup A (once per run, before P0a). ADV_BASE = 0x3f40.
ro_init(j, imm):                      // j = 0 .. <= 63: write RO word j from a compile-time immediate
  v = imm;                            // load-immediate256 (0)
  wa = ADV_BASE + j;                  // add32 (154): address supply, charged although constant-foldable
  in_b = (wa < 32768);                // ucomp32 (125)
  safe = select32(in_b, wa, 0);       // select32 (96)
  if (!in_b) goto abort;              // equal1 (1) + branch, charged as conditional-branch256 (1,532)
  one_word_store256(safe, v);         // one-word-store256 (0)
adv_read(base, j, f):                 // field f (0..7) of word j: <= 512 reads from ADV_BASE (Startup A), 18 coset reads from 0x3d00 (Setup B)
  wa = base + j;                      // add32 (154)
  in_b = (wa < 32768);                // ucomp32 (125)
  safe = select32(in_b, wa, 0);       // select32 (96)
  if (!in_b) goto abort;              // equal1 (1) + branch, charged as conditional-branch256 (1,532)
  w = one_word_load256(safe);         // one-word-load256 (0)
  x = w >> (32 * f);                  // alignment/extraction charged as variable-logical-shift256 (6,137), though f is compile-time
  return lo32(x & MASK32_256);        // and256 (256); lo32 is a fixed wire slice (0)
derive():                             // exactly 20 u32 ops: 6 add32, 6 sub32, 8 xor32; charged as 1,024 at add32 (154)
  mp8 = m8 + 0x40000000; mp9 = m9 + 0xf7801000; mp10 = m10 + 0xc0000000;
  mp11 = m11 + 0x0601dcd4; mp12 = m12 + 0xffefe800;          // 5 add32 (as L164); other words are register moves (0)
  t = s1(W14); G16_m_s1w14 = G16 - t;                         // 2 xor32 + 1 sub32 (s1 rotations and shift: fixed wiring)
  t = s1(W15); G17_m_s1w15 = G17 - t;                         // 2 xor32 + 1 sub32
  c = E9 - A5; c = c - A5; c = c + S0(A4); c = c - S1(E8);    // S0, S1: 2 xor32 each; 3 sub32 + 1 add32
  C_base = c - K39[9];                                        // 1 sub32
  C_base_c = C_base;                                          // register move (0); = C_BASE of verify_e2e_claw_kernel.py L56, L370
// Setup B (once per run, after P3 and before the outer loop): coset_ci = adv_read(0x3d00, ci, 0), ci = 0..17 (CosetSched is written in P2).
// abort is the final `return NOT_FOUND` (L389). A run ends on exactly one of the two paths, so that return's single execution,
// already in the online count G_WIN + 2, covers it.
```

| Category | Count | Cap | Gates |
| --- | ---: | --- | ---: |
| `startup_adv_add32` | `594` (`530` reads + `64` stores) | `integer_caps_by_width[32].add = 154` | `91,476` |
| `startup_adv_ucomp32` | `594` | `integer_caps_by_width[32].unsigned_compare = 125` | `74,250` |
| `startup_adv_select32` | `594` | `integer_caps_by_width[32].select = 96` | `57,024` |
| `startup_adv_equal1` | `594` | `integer_caps_by_width[1].equal = 1` | `594` |
| `startup_adv_cbranch256` | `594` | `old_word_ram_primitive_caps.conditional-branch256 = 1,532` | `910,008` |
| `startup_adv_load256` | `530` | `old_word_ram_primitive_caps.one-word-load256 = 0` | `0` |
| `startup_adv_store256` | `64` | `old_word_ram_primitive_caps.one-word-store256 = 0` | `0` |
| `startup_adv_vshift256` | `530` | `old_word_ram_primitive_caps.variable-logical-shift256 = 6,137` | `3,252,610` |
| `startup_adv_and256` | `530` | `old_word_ram_primitive_caps.and256 = 256` | `135,680` |
| `startup_derive_u32` | `1,024` (`20` executed) | `integer_caps_by_width[32].add = 154` | `157,696` |
| **startup total** | | | **`4,679,338`** |

G.ADV.1 Coverage sweep. Every phase and operation of the exhibited program maps to a ledger entry. The `P1..P3` figures are literal operation counts: every `u32`/`u64`/`u256` operation, load, store, select and branch counts `1`, loop control `3` per iteration, and fixed shifts, rotations and wiring `0`.

| Phase / operation (lines) | Ledger entry |
| --- | --- |
| Startup A: RO-block writes, advice and RO-constant reads, `derive()` (L112, L185, G.ADV) | `startup_adv_*`, `startup_derive_u32` (this section) |
| Startup check: `15 u32` + 1 branch + 2 compressions (L185) | `preproc_p0b_u32_ops`, `preproc_p0b_branch_if`, `target_compressions` (L181, L183) |
| `P0a` DFS, every block metered in `p0a_ops <= 2^{47}`, including its stack loads/stores and the Table-10 mask constants (L130-L151, L545-L575) | `preproc_det_ops` (`CAP_P0a = 2^{47}` at `50,099`, the largest `integer_caps_by_width[64]` cap, above every old-word-RAM cap) |
| `P0b` invariant registers `a4..a7`, `e5..e8`, `m0..m2`, `m9..m15` (L154, L164-L175) and the startup check's `CV_351` and 16-word message (L185) | fields read by `adv_read` or computed by `derive()` (G.ADV field map) |
| `P0b` register-only certification, `2^{82}` draws (L153-L184) | `preproc_p0b_*`, `owr_rand256` (`+2^{82}`), `target_compressions` (`+2^{79}`) |
| `P1` (L187-L198): `139` ops per `idx` step (scatter `48`, `a3` `1`, `w11` `10`, `f11_ok` + branch `12`, `kap_of` `17`, kap test `3`, `kap_to_2f2_idx` `15`, `span_cnt` test `4`, `span_kap` store `2`, `<8` test `3`, `store_a3_2f2` `19`, `cnt++` `2`, loop `3`), plus `2,316` for L188-L189: `2^{24} x 139 + 2,316 < 2^{31.13}` | `preproc_det_ops` (`CAP_P1 = 2^{33}`) |
| `P2` (L200-L231): `P2a` scan `2^{50} x 37 + 2^{18} x 27 + 2^{15} x 5 < 2^{55.21}`; `cnt[]` zeroing with address and loop control `128 x 2^{17} x 5 < 2^{26.33}`; pair scan `128 x (2^{16} x 6 + 2^{15} x 95) < 2^{28.75}`; sort and `COSETS` `<= 2^{11}`; `P2b` (`build_p2b_q11`, duplicate scans over `<= 1,024` pairs and `build_reach_dp`) `<= 18 x 2^{23} x 6,200 < 2^{40}`. Sum `< 2^{55.3}` | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P3` (L233-L252): `550` ops per `b_idx` step (`projB_21a_8b_from_24bit` `54`, `s0_inv` not unrolled `32 x 9 + 1 = 289`, `Y`/zero-band `4`, `buck`/`tag7`/`pack_u6`/`val14` `14`, `insert_slot14` `145`, branch/`h1`/`v24`/`h2` `9`, `2 x set_bit` `32`, loop `3`); init `< 2^{19}` (Gauss-Jordan `< 2^{14.3}`, `TAG7_BCAST` `128 x 126 x 20 < 2^{18.3}`, zeroing and `u_tab` init `28,672 x 4 < 2^{16.8}`, `R_LUT`/`MASK256`): `2^{24} x 550 + 2^{19} < 2^{33.11}` | `preproc_det_ops` (`CAP_P3 = 2^{34}`) |
| Setup B: the `18` coset preloads from `CosetSched` (after `P3`, L270, L306) | `startup_adv_*` (this section) |
| Outer loop: counter init (immediate), `G_WIN` increments, `G_WIN + 1` header compares and branches, final return (L267-L268, L389) | `owr_add256`, `owr_uorder256`, `owr_cbranch256`, `online_branch_if` |
| Per-window counter and latch resets (L269, constant wiring) | `load_immediate = 0` (no entry needed) |
| `S0..S13` per-site primitives, latched loads/stores, `rand256` draws, compressions (L273-L384, Section 5.1b) | the `owr_*`, `int*` categories, `online_branch_if`, `online_join_branch`, `target_compressions` |
| Output: `pack_8x_256b` (fixed wiring) and the 8 `store256_checked` into `OUTBUF` (L381-L382, L423) | `S13` row: `ucomp32`, `select32`, `equal1`, branch, `owr_store256` |
| End-of-CV / end-of-window traps, `abort` and `NOT_FOUND` return (L385-L389) | `S0`, `S0_win_exit_abort` rows; `online_branch_if` |
