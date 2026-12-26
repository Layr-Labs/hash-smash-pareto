# Full 56-Partial-Round Orchard Poseidon (`poseidon-orchard-r56-prefix-v1`): 806-Field-Op Step Map, Singer `(31, 6, 1)` Difference-Set `3+3` DP Scheduling, Hybrid 51-Bit Tag / `C = 5` Checkpoint Table, and Disjoint-Interval Recovery (`time_log2 = 126.20526`)

## 1. Target, Attack Class, Cost Model, and Summary of Claims

This submission specifies a classical ordinary-collision algorithm for **`poseidon-orchard-r56-prefix-v1`**: the complete deployed `halo2_poseidon 0.2.0` `P128Pow5T3` `ConstantLength<2>` sponge hash over the 255-bit Pallas prime field
$$p = \texttt{0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001} = 2^{254} + \delta_p,$$
where $\delta_p = \texttt{0x224698fc094cf91b992d30ed00000001} < 2^{127}$ and $p - 1 = 2^{32} \cdot 3 \cdot q_{221}$ ($\gcd(5, p-1) = 1$, so $x \mapsto x^5$ is a bijection on $\mathbb{F}_p$ with inverse exponent $d_{\mathrm{inv}} = 5^{-1} \bmod (p - 1)$).

- **Message domain:** Exactly two canonical Pallas field elements $(nk, \rho) \in [0, p)^2$, encoded as 64 little-endian bytes (two 32-byte canonical encodings; modular aliases $\ge p$ are rejected).
- **Initialization and round schedule:** Initial state $[nk, \rho, 2^{65}]$ (`ConstantLength<2>` capacity), processed through all 64 deployed rounds: full rounds $0\text{--}3$, all $r = 56$ partial rounds $4\text{--}59$ ($x \mapsto x^5$ on lane 0 only), and full rounds $60\text{--}63$, using the pinned deployed round constants $\mathrm{RC}[0..63]$ and dense $3 \times 3$ MDS matrix $M$ (`pareto/orchard-pallas-constants.json`, `verifier/poseidon.py:digest`).
- **Digest and collision relation:** Final state coordinate 0 in canonical 32-byte little-endian encoding. An ordinary collision is a pair of distinct canonical 64-byte messages $m_1 \neq m_2$ with $\mathrm{digest}(m_1, 56) = \mathrm{digest}(m_2, 56)$ across the entire 255-bit field element.
- **Cost model and projection:** `orchard-field-ram-v2` with dense reference unit $C(56) = 216 + 21 \cdot 56 = 1392$, and normalized Pareto projection `hashsmash-orchard-tm-v1` (pinned SHA-256 `497b0e3c33b57ab31fa79c957c22290327c50238793754184d48c93a86e363d7`, $2^{20} = 1{,}048{,}576$ byte floor).
- **Baseline identifier and execution disclosure:** The field `baseline_improved = "poseidon-orchard-r56-nominal-v2"` is the schema-required identifier for the organizer nominal 127-bit security reference (`127.0`), which is not a qualified baseline. **No full $r = 56$ collision was executed or found** (the work budget is $\approx 2^{126.21}$ target compressions); `certificates/manifest.json` is intentionally empty.

| Claim Field | Submitted Value | Exact Certified Derivation (`rho806_s31.py --plan`) |
| --- | ---: | --- |
| `rounds` | `56` | Full deployed `4F + 56P + 4F` schedule |
| `claim.time_log2` | `126.20526` | Exact $\log_2(\mathrm{total\_ops} / 1392) = 126.205255078185658\dots$; exact integer power check passes at `126.20526`, fails at `126.20525` |
| `claim.memory_log2_bytes` | `20.0` | Resident total $1,048,516 \le 1{,}048{,}576 = 2^{20}$ B (`60` B spare); AST-bounded offline peak $813,108 \le 2^{20}$ B |
| `normalizedTimeMemoryLog2` | `126.20526` | $126.20526 + \max(0, 20.0 - 20.0)$ (`0.0` memory penalty) |
| `claim.preprocessing_log2` | `39.56` | Metered derivation + plan $= 240,932,961,528 \approx 2^{37.81}$ ops; charged $2^{50}$ ops ($\log_2(2^{50}/1392) = 39.5571 < 39.56$, included inside `time_log2`) |
| `claim.success_probability` | `0.39` | Certified 256-bit fixed-point random-function lower bound $0.390000010000000 > 0.39$ under `H1-random-walk-map` |
| `claim.nonuniform_advice_log2_bytes` | `0.0` | All 328 step constants and integer parameters derived deterministically from pinned Orchard constants |

### Summary of Technical Contributions (`126.20596 -> 126.20526`, `-0.00070` bits)

Building on `69ebf19c-2f00-4f0d-9fe1-c00bb8da6021` (`time_log2 = 126.20596`) and `027d1f71-34f2-402d-b8bf-8bd5203733ee` (`time_log2 = 126.20598`), which established the `806`-field-op (`12*r + 134`) `c_opt`-scaled step map (`r63_m2 = 1`), overlaid Phase-0 step constants, and dual in-place recovery subroutines on a standard 4-byte fixed-width register machine, this submission reduces worst-case total work by **`-6.6611 x 10^37` primitive operations** (`total_ops / B`: `807.27159 -> 806.35725` primitive ops/step; `log2(total_ops / 1392) = 126.205958811... -> 126.205255078...`, improving `time_log2` from `126.20596` to **`126.20526`**) with **zero new heuristics**:

1. **Singer `(31, 6, 1)` Cyclic Difference-Set DP Scheduling with `3 + 3` Two 3-Way AND Filters (`walk_base` overhead `1.2364 -> 0.3226` ops/step, `hit_ops`: `5.431e36 -> 4.918e35` ops, `code_bytes`: `188,848 -> 111,076` B):**
   - Instead of testing every step with a 5-way AND (`6/5 = 1.2000` fast ops/step + `0.0365` loop + `0.0321` hit ops $= 1.2686$ ops/step overhead), we unroll one 31-step Singer block (`31` copies of `STEP`, cutting code size by `77,772` bytes!) and test **only the 6 offsets** in the prime cyclic difference set $S = \{0, 1, 3, 8, 12, 18\} \pmod{31}$ via **two 3-way ANDs** (`{0, 1, 3}` and `{8, 12, 18}`: $2 \times 4 = 8$ filter ops + $2$ loop ops $= \mathbf{10/31 = 0.32258}$ ops/step — a **$3.8\times$ reduction** in walk overhead!).
   - Eliminates the 5-way tree split, `h2w`, and superloop `H5` counter completely: only a single 3-way hit handler `h3w` remains, with $p_3^+ = 5.35 \times 10^{-7}$ (`hit_ops` drops $11\times$, and a $2\times$ higher 3-way hit rate shifts `time_log2` by only `+0.000005` bits vs `+0.052` bits!).
   - **Prime difference-set detection guarantee:** Because $S$ is a $(31, 6, 1)$ cyclic difference set, every cycle length $L \not\equiv 0 \pmod{31}$ has $|S \cap (S - L \bmod 31)| = 1$ (an exact Pass-2 arithmetic progression of stride `31`). Moreover, because $31$ is prime, every short cycle $L \le L_0$ with $31 \nmid L$ has $\gcd(L, 31) = 1$, so every cycle vertex visits $S$ twice within at most $s_2 \le 18$ passes (mechanically verified across all $L \in \{1..30\}$ and $r \in \{0..30\}$), reducing `e_cyc` from $3.56 \times 10^{-5}$ to **$9.55 \times 10^{-6}$**.
2. **Hybrid 51-Bit Tag (`5` Tags/Word) + `C = 5` Full-Checkpoint Table (`MCAP`: `24,696 -> 67,435` DPs, `13.6` B/DP vs `34` B/DP):**
   - Reclaiming `77,772` B of code RAM and packing `5 x 51 = 255 <= 256` low tag bits per 256-bit `TAG[w]` word (zero cross-word splitting, zero division via `(R_DP_W, R_DP_SH)` tracking) alongside one full `(x_dp [146b], step_idx [128b])` checkpoint in `CKPT_LO[w]` + `CKPT_HI[w >> 3]` for slot 0 of every `TAG` word (`C = 5`) raises `MCAP` from `24,696` to **`67,435` DPs (`13,487` full checkpoints)** inside `1,048,516 <= 2^{20}` B, while keeping exact pairwise 51-bit tag false-collision probability to `e_tag = 1.01e-6`.
3. **Exact Disjoint-Interval Phase-3 Recovery + Split Phase-3 Caps:**
   - Step 3.1 walks forward from `CKPT[w]` (`<= 4` DP gaps, capped at `r_s31`, `812` ops/eval) to verify full 255-bit equality $x_{t_1} = x_{t_2}$ and recover exact $t_1$ and $L_{\mathrm{rec}} = t_2 - t_1 = q L_{\mathrm{cyc}}$ (valid for **any** positive multiple $q \ge 1$, handling multi-pass short-cycle detection identically!).
   - Step 3.2 locates the exact largest tail checkpoint $u^*$ ($t[u^*] < j$) via strictly pairwise-disjoint walks $[t[v], t[u_{\mathrm{hi}}] + L_{\mathrm{rec}}]$ (`810` ops/eval) with zero repeated evaluations.
   - Step 3.3 locksteps $(x[u^*], x_{t[u^*] + L_{\mathrm{rec}}})$ in-place via `stsub0`/`stsub1` (capped at `r_s33`, `811` ops/eval).
   - A 5-stage pairwise-disjoint reveal order bounds `e_T + e_R` and `e_R` with zero overlapping reveals and zero conditioning leaks in exact `Q256` arithmetic (`P_succ >= 0.390000010000000 > 0.39`).

---

## 2. Exact `12*r + 134 = 806` Field-Op Equivalent Step Map (`STEP`)

Let $H_{56}(nk, \rho) \in \mathbb{F}_p$ be the exact lane-0 output of `verifier/poseidon.py:permute((nk, rho, 2^65), 56)[0]`. We retain the exact `806`-field-op equivalent step map `STEP` from `027d1f71` / `69ebf19c`: an injective map $\phi: \mathbb{F}_p \hookrightarrow [0, p)^2$ and nonzero scalar $\mathrm{out\_scale} \in \mathbb{F}_p^\times$ such that $\mathrm{STEP}(T_s) = \mathrm{out\_scale} \cdot H_{56}(\phi(T_s)) \pmod p$ evaluates in **exactly 806 Pallas field additions and multiplications** (`477 FMUL + 329 FADD`, `328` precomputed constants).

### 2.1 Two-Round Algebraic Bypass Line $L^{(0)}$ (`j_fix = 0`)

In Round 0, set $u_0 = (nk + \mathrm{RC}[0][0])^5$, $u_1 = (\rho + \mathrm{RC}[0][1])^5$, and $c_{2,5} = (2^{65} + \mathrm{RC}[0][2])^5 \bmod p$. The state entering the Round 1 S-box is $z = M (u_0, u_1, c_{2,5})^T + \mathrm{RC}[1]$. Writing $w = (M^{-1})_{2,:}$ for the third row of $M^{-1}$, the capacity constraint $(M^{-1}(z - \mathrm{RC}[1]))_2 = c_{2,5}$ is
$$w_0 z_0 + w_1 z_1 + w_2 z_2 = c_{2,5} + \sum_{k=0}^{2} w_k \mathrm{RC}[1][k] \equiv K_{\mathrm{rhs}} \pmod p.$$
Fix $z_0 = z_{0,\mathrm{fix}} = K_{\mathrm{rhs}} w_0^{-1} \bmod p$ and set $z_1 = (-w_2 w_1^{-1}) z_2 \equiv \mathrm{ratio}_{12} \cdot z_2 \pmod p$. For every $z_2 \in \mathbb{F}_p$, $u = M^{-1}(z - \mathrm{RC}[1])$ satisfies $u_2 = c_{2,5}$ identically, and since $\gcd(5, p-1) = 1$,
$$nk = u_0^{d_{\mathrm{inv}}} - \mathrm{RC}[0][0] \bmod p, \qquad \rho = u_1^{d_{\mathrm{inv}}} - \mathrm{RC}[0][1] \bmod p$$
uniquely defines canonical inputs $(nk, \rho) \in [0, p)^2$. Parameterizing by $T_{\mathrm{orig}} = z_2^5 \in \mathbb{F}_p$, the state entering Round 2's S-box is affine:
$$s^{(2)}_{\mathrm{in}}(T_{\mathrm{orig}}) = p^{(2)} + q^{(2)} T_{\mathrm{orig}}, \qquad p^{(2)}_i = M_{i,0} z_{0,\mathrm{fix}}^5 + \mathrm{RC}[2][i], \quad q^{(2)}_i = M_{i,1} \mathrm{ratio}_{12}^5 + M_{i,2}.$$
Setting $T_{\mathrm{new}} = p^{(2)}_0 + q^{(2)}_0 T_{\mathrm{orig}}$, $\alpha^{(2)}_j = q^{(2)}_j (q^{(2)}_0)^{-1}$, $b_j = p^{(2)}_j (q^{(2)}_j)^{-1} q^{(2)}_0 - p^{(2)}_0$ ($j \in \{1, 2\}$), and scaling by $T_s = c \cdot T_{\mathrm{new}}$ ($c \in \mathbb{F}_p^\times$) gives
$$s^{(2)}_{\mathrm{in}}(T_s) = \mathrm{diag}\!\left(c^{-1},\; c^{-1}\alpha^{(2)}_1,\; c^{-1}\alpha^{(2)}_2\right) \cdot \left(T_s,\; T_s + c b_1,\; T_s + c b_2\right),$$
requiring **2 field additions** (`s1 = T_s + b1_s`, `s2 = T_s + b2_s`) while absorbing $\alpha^{(2)}_{\mathrm{eff}} = c^{-1}\alpha^{(2)}$ into Round 2's matrix via $(a x)^5 = a^5 x^5$. Because $c, q^{(2)}_0, w_0, w_1, \det(M)$ are nonzero and $x \mapsto x^5$ is a bijection on $\mathbb{F}_p$, $\phi: T_s \mapsto (nk, \rho) \in [0, p)^2$ is strictly injective.

### 2.2 Backward-Pushed Sparse Partial Rounds, Constant-Shift Absorption, and $c_{\mathrm{opt}}$ (`806` Field Ops)

For the $r = 56$ partial rounds (indices $4\text{--}59$), backward Grassi sparse factorization $M_{\mathrm{cur}} = \mathrm{diag}(1, \hat{M}) \begin{pmatrix} m_{00} & \hat{v}^T \\ w & I_2 \end{pmatrix}$ ($\hat{v}^T = v^T \hat{M}^{-1}$) merges all $2 \times 2$ passive blocks into Round 3's matrix $M_{\mathrm{round3}}$ and produces 56 sparse arrow matrices $S_0, \dots, S_{55}$. Pushing $H_{k+1} c_k$ backwards accumulates a lane-$(1,2)$ shift $u^{(56)} = (u_0, u_1)$ that is absorbed into Round 3's post-MDS constants $\mathrm{rc}^{(3)}_{\mathrm{shifted}}$ and lane-0 partial constants $k_{\mathrm{shifted}}[k]$, eliminating both post-partial-round additions.

Full diagonal normalization makes every full-round diagonal entry `1` (Rounds 2, 3, 60, 61, 62: `15 FMUL + 9 FADD = 24` ops, `9` constants each) and every partial round `12` ops (`7 FMUL + 5 FADD`, `5` constants each: $y = s_0^5$, $s_0' = y + c_{1,k} s_1 + c_{2,k} s_2 + c_{k,k}$, $s_1' = s_1 + w_{1,k} y$, $s_2' = s_2 + w_{2,k} y$). In final Round 63 Row 0, normalizing by $\mathrm{out\_scale} = r_{63,\mathrm{raw},0}^{-1}$ gives $w_0 + r_{63,m_1} w_1 + r_{63,m_2} w_2$, and solving $c_{\mathrm{opt}}^E \equiv (r_{63,m_2}|_{c=1})^{-1} \pmod p$ for $E = (5 e_0 - 5 e_2) \bmod (p - 1)$ (where $\gcd(E, p - 1) = 96 = 2^5 \cdot 3$ and $(r_{63,m_2}|_{c=1})^{(p-1)/96} \equiv 1 \pmod p$) sets **`r63_m2 = 1`** identically:
- `c_opt     = 0x1776adec2db3886df1c0953233d24510fa54c15c516dde17d187aa0312dc6dd6`
- `out_scale = 0x381f62c486e7ccf0ac2889d28281320002519b9d06162048c6f0cab8a2745074`
- `b1_s      = 0x2d7a7630f8d610858762098e869eac86e752ee243b42ea96477eae73b8ccd79f`
- `b2_s      = 0xc19707a0e1d97dc5ba1ffc2b30c437ade74444d918b146191c92efca0ca68a`
- `r63_m1    = 0x13fcc2f6eb7e04bfd2783ac640149bdc46a48d8382e7c8515b28ed2bac578b3`
- **`r63_m2    = 1` (exact!)**

| Component of `STEP` | `FMUL` | `FADD` | Total Field Ops | Constants |
| --- | ---: | ---: | ---: | ---: |
| Input shift (`s1 = src + b1_s`, `s2 = src + b2_s`) | 0 | 2 | 2 | 2 |
| Full rounds 2, 3, 60, 61, 62 ($5 \times (15\text{ FMUL} + 9\text{ FADD})$) | 75 | 45 | 120 | 45 |
| Partial rounds 4..59 ($56 \times (7\text{ FMUL} + 5\text{ FADD})$) | 392 | 280 | 672 | 280 |
| Final Round 63 Row 0 (`9+1` FMUL + `2` FADD; `r63_m2 = 1`) | 10 | 2 | 12 | 1 |
| **Total per `STEP`** | **477** | **329** | **806** | **328** |

**Theorem 2.1 (Functional Equivalence).** For every $T_s \in \mathbb{F}_p$, $\mathrm{STEP}(T_s) = \mathrm{out\_scale} \cdot H_{56}(\phi(T_s)) \pmod p$. Since $\mathrm{out\_scale} \neq 0$ and $\phi$ is injective, any distinct $T_1 \neq T_2 \in \mathbb{F}_p$ with $\mathrm{STEP}(T_1) = \mathrm{STEP}(T_2)$ maps to distinct canonical inputs $\phi(T_1) \neq \phi(T_2) \in [0, p)^2$ with identical complete 255-bit Orchard digests.

---

## 3. Complete 4-Byte Fixed-Width Register Machine and Algorithm Specification

### 3.1 Machine Architecture (`orchard-field-ram-v2`, Zero Inline-Immediate Heuristic)

We implement the entire search as an executable instruction listing (`compile_program` and `run_vm` in Appendix B) on the `orchard-field-ram-v2` 256-bit word RAM:
- **Word and register size:** 256 bits (32 bytes). Architectural register file has **`N_REGS = 378`** named 256-bit registers (`12,096` bytes, explicitly counted in resident memory):
  - `R[0..327]` (`328` registers): preloaded `STEP` constants (loaded once in Phase 0 from `MEM[MEM_TABLE_BASE .. MEM_TABLE_BASE + 327]` before `zl` zeroes the table region).
  - `R[328..331]` (`4` registers): Singer capture registers `R_CAP[0..2]` and walk accumulator `R_CUR` (aliased as `R_P1, R_P2, R_PR1, R_PR2` during Phase 3).
  - `R[332..338]` (`7` registers): `STEP` scratch `s0, s1, s2, w0, w1, w2, t0`.
  - `R[339..377]` (`39` registers): 3-way AND accumulator `R_RA`, flag `R_RF`, control/mask/link/recovery registers (`R_DELTA, R_REM, R_FH3, R_DP_W, R_DP_SH, R_MCAP_W, R_MASK146, R_MASK110, R_MASK51, R_MASK32, R_P, R_MASK255, R_ZERO, R_ONE, R_LINK_3W, R_LINK_DP, R_LINK_STEP, R_LINK_UNPK, R_CUR_X, R_CUR_SLOT, R_G_BASE, R_TMP0..R_TMP9, R_U_HI, R_U_LO, R_V_IDX, R_L_CYC, R_T2, R_HAS_MISS`).
- **Fixed 4-byte (32-bit) instruction format (mechanically asserted on every compiled instruction in `compile_program`):**
  - R-type: `[op:5 | rd:9 | rs1:9 | rs2:9]` (`0 <= rd, rs1, rs2 < 512`; 25 opcodes, 378 registers).
  - I/J-type: `[op:5 | rd:9 | imm18:18]` / `[op:5 | target27:27]` (`0 <= imm18 < 262,144`, covering all small immediates and all PC targets `< 27,769`; zero 256-bit inline immediates).
- **Opcode set (25 opcodes, each = 1 primitive op $= 1/1392$ target compressions):** `FADD, FSUB, FMUL, LOAD, STORE, ADD, SUB, ADDI, SUBI, MOVI, AND, OR, SHLI, SHRI, SHL, SHR, CMPLT, CMPEQ, BZ, BNZ, JMP, CALL, RET, RAND256, HALT`.

### 3.2 Exact Certified Parameters (`rho806_s31.py --plan`)

- **Singer `(31, 6, 1)` cyclic difference set:** $v = 31$ (prime), $k = 6$, $\lambda = 1$, $S = \{0, 1, 3, 8, 12, 18\} \pmod{31}$ (mechanically asserted: all $30$ nonzero residues mod $31$ occur exactly once as $a - b \bmod 31$ for $a \neq b \in S$). Within each 31-step block, the 1-indexed tested step offsets are `(1, 2, 4, 9, 13, 19)`, partitioned into Group 0 `{1, 2, 4}` and Group 1 `{9, 13, 19}`.
- **Hybrid 51-bit tag / `C = 5` checkpoint table:** `n_ckpt = 13,487` checkpoint words, `mcap = 5 * 13,487 = 67,435` distinguished points:
  - `TAG[0 .. 13486]` (`13,487` words): each 256-bit word packs `5 x 51 = 255` low tag bits (shifts `0, 51, 102, 153, 204`).
  - `CKPT_LO[0 .. 13486]` (`13,487` words): for slot 0 of word `w`, packs `(t_lo110 << 146) | x_dp`.
  - `CKPT_HI[0 .. 1685]` (`ceil(13,487 / 8) = 1,686` words): packs `8 x 32`-bit high indices `t >> 110` per word (exact 142-bit index capacity, exceeding 128-bit `B`).
  - Total table storage: $2 \cdot 13{,}487 + 1{,}686 = 28{,}660$ words $= 917{,}120$ bytes.
- **Unified evaluation budget (covering both Phase 1 walk and Phase 3 recovery):**
  - $B_{\mathrm{blocks}} = 5,461,569,108,464,597,432,297,255,190,881,370,112$
  - $B = 31 \cdot B_{\mathrm{blocks}} = 169,308,642,362,402,520,401,214,910,917,322,473,472$
  - Total 3-way filter groups: $G_{3,\mathrm{tot}} = 2 B_{\mathrm{blocks}} = 10,923,138,216,929,194,864,594,510,381,762,740,224$.
- **Distinguished-point set:** $\mathcal{D} = \{x \in \mathbb{F}_p : x < \Delta\}$ with exact 146-bit threshold:
  $$\Delta = 58,283,692,688,574,994,051,920,353,547,331,392,535,934,126 = \texttt{0x29d1060f5d6c898063f0647a20c81ad6a34ae}$$
  ($\Delta < 2^{146}$; expected tested DPs in $n_{\mathrm{tested}} = 6 B_{\mathrm{blocks}}$ vertices is $\mu = 65977.650310 < M_{\mathrm{cap}} + 1 = 67,436$).
- **Deterministic hard caps enforcing worst-case finite termination on every random tape:**
  - Post-$\tau$ analysis threshold ($\alpha_{\mathrm{mp}} = 5/2$): $L_{0,\mathrm{mp}} = 38,492,271,602,632,612,849,989,559,801,888,576$, $R_{\mathrm{post}} = 692,860,888,847,387,031,299,812,076,433,994,399$
  - Disjoint-stage caps: $A_{1,\mathrm{cap}} = 102,646,057,607,020,300,933,305,492,805,036,895$, $B_{31,\mathrm{cap}} = 123,175,269,128,424,361,119,966,591,366,044,057$, $A_{2,\mathrm{cap}} = 123,175,269,128,424,361,119,966,591,366,044,088$
  - Phase-3 recovery caps: $R_{\mathrm{cap}} = 1,180,429,662,480,733,460,733,013,167,257,921,591$, $R_{s31} = 225,821,326,735,444,662,053,272,084,171,080,952$, $R_{s33} = 205,292,115,214,040,601,866,610,985,610,073,790$
  - 3-way hit cap: $H_{3,\mathrm{cap}} = 44,706,549,871,335,576,530,518,163,003,029,468$ (`R_FH3` initialized to $H_{3,\mathrm{cap}} + 1$).

### 3.3 Exact Execution Flow (Four Phases, Compiled in `rho806_s31.py`)

**Phase 0 — Deterministic Preprocessing (Offline + Online Setup):**
- *Offline constant & parameter derivation (metered in Section 6a, charged `PREP_OPS = 2^50`):* From the 201 pinned Orchard constants in `MEM_ORCHARD_RC[0..191]` and `MEM_ORCHARD_MDS[192..200]`, compute the 328 step constants (`derive_step806`: `134,216` ops) and exact integer literals (`plan_r56` using 4-word `WordMeter`: `240,932,827,312` ops), staging the 328 step constants in `MEM[MEM_TABLE_BASE .. MEM_TABLE_BASE + 327]` and the 40 literals in `MEM_LIT_BASE[201..240]`.
- *Online setup (`699` compiled instructions):* Load `R[0..327]` from `MEM[MEM_TABLE_BASE .. MEM_TABLE_BASE + 327]`, load literal registers, initialize `R_DP_W = 0`, `R_DP_SH = 0`, `WORK_N_CKPT = 0`, zero all $28,660$ table words (`zl`, cleanly reclaiming the 328 staging words), and draw uniform $x_0 \in [0, p)$ via exact rejection sampling (`RAND256`, `AND MASK255`, `CMPLT P`, capped at 128 draws; failure probability $(1 - p/2^{255})^{128} < 2^{-128}$), storing $x_0$ at `WORK_X0`.

**Phase 1 — Singer `(31, 6, 1)` Unrolled 31-Step Walk Loop (`25,001` compiled instructions):**
Each block executes `31` unrolled `STEP` evaluations (`31 * 806 = 24,986` field ops), capturing ONLY the 6 offsets $S = \{0, 1, 3, 8, 12, 18\}$ into `R_CAP[0..2]` in two 3-way groups (`g_id = 0`: `{0, 1, 3}`; `g_id = 1`: `{8, 12, 18}`):
```text
; Group g_id in {0, 1}: 3 captured STEP outputs in R_CAP[0..2], 4 fast-path filter ops:
AND   R_RA, R_CAP[0], R_CAP[1]       ; emitted immediately after capture 1
AND   R_RA, R_RA, R_CAP[2]           ; emitted immediately after capture 2
CMPLT R_RF, R_RA, R_DELTA ; BZ R_RF, gd_{g_id}
MOVI  R_G_BASE, 3*g_id ; CALL R_LINK_3W, h3w
gd_{g_id}:
; Block trailer (2 ops per 31 steps):
SUBI  R_REM, R_REM, 1 ; BNZ R_REM, wl ; JMP ab
```
- **Zero false negatives & exact chronological order:** Because $a \mathbin{\&} b \mathbin{\&} c \le \min(a, b, c)$, any captured output $x_t < \Delta$ triggers `R_RA < R_DELTA` and invokes `h3w`, which checks `R_CAP[0], R_CAP[1], R_CAP[2]` in strict chronological order (`1, 2, 4` then `9, 13, 19`).
- **Exact per-hit count:** Each 3-way hit executes `MOVI + CALL` (`2` ops) + `h3w` (`3*(CMPLT+BZ) + SUBI + BZ + RET = 9` ops) $= \mathbf{11}$ non-DP ops (real DP calls `ADDI + LOAD + ADD + CALL` + `dph` are charged separately to $\le M_{\mathrm{cap}} + 1$).

**Phase 2 — Hybrid 51-Bit Tag (`5`/Word) + `C = 5` Checkpoint Handler (`dph`, `87` compiled instructions):**
1. Reconstructs exact block index $q = B_{\mathrm{blocks}} - R_{\mathrm{REM}}$, computes $31 q = (q \ll 5) - q$, saves group end evaluation count $e_T = 31 q + \mathrm{off}_{3 g_{\mathrm{id}} + 2}$ into `WORK_E_T`, computes $t_{\mathrm{cur}} = 31 q + R_{\mathrm{CUR\_SLOT}}$, and extracts the 51-bit tag `tag = R_CUR_X & MASK51`.
2. Scans all full tag words `w = 0 .. R_DP_W - 1` (`dsw`: `25` ops/word across all 5 slots = `5` ops/tag) and any active slots in the partial word `R_DP_W` (`dsp`, `<= 4` slots). On a tag match in word `w` (`R_TMP2 = w`), jumps directly to `p3`.
3. On miss: aborts if `R_DP_W == R_MCAP_W`; inserts `tag << R_DP_SH` into `TAG[R_DP_W]`; if `R_DP_SH == 0` (slot 0), stores the full checkpoint `(R_CUR_X, t_cur)` into `CKPT_LO[R_DP_W]` and `CKPT_HI[R_DP_W >> 3]` and updates `WORK_N_CKPT = R_DP_W + 1`; advances `(R_DP_W, R_DP_SH)` with zero division (`sh += 51; if sh == 255: sh = 0; w += 1`). Worst-case cost per real DP call (including 4-op caller dispatch) is `25 * n_ckpt + 93 < 25 * n_ckpt + 120` ops.

**Phase 3 — Exact Disjoint-Interval Recovery (`unpk` + `p3`, `202` + `1614` + `145` instructions):**
On tag match at word `w` (`R_TMP2 = w`, `R_TMP1 = t_2`, `R_CUR_X = x_{t_2}`), caps `R_REM = min(B - e_T, R_cap)` (enforcing $e_T + e_R \le B$ and $e_R \le R_{\mathrm{cap}}$ identically):
1. **Step 3.1 (Full-state tag verification & exact $t_1$ recovery, `s31_l`: `812` ops/eval, capped at `r_s31`):** Unpacks `CKPT[w]` (`c1_p1 = w + 1`) to `(p1, t[c1])`, caps temporary counter to `min(R_REM, r_s31)`, and advances `p1` in-place via `stsub0` until `p1 == x_{t_2}` (stopping at the first hit, subtracting exact elapsed steps `dt` from `R_REM`). Recovers $t_{1,\mathrm{rec}} = t[c_1] + \mathrm{dt}$, verifies $t_{1,\mathrm{rec}} < t_2$, sets $L_{\mathrm{rec}} = t_2 - t_{1,\mathrm{rec}}$, and initializes $u_{\mathrm{hi}} = c_1 + 1$ if $t[c_1] < t_{1,\mathrm{rec}}$ else $c_1$.
2. **Step 3.2 (Disjoint-interval tail-checkpoint search, `s32_out`..`s32_ud`, `s32_wl`: `810` ops/eval):** Maintains a monotonically decreasing pointer `v` initialized to `WORK_N_CKPT`. In each outer iteration with upper candidate `u_hi`:
   - Decrements `v` until $t[v] \le T_{\mathrm{hi}} = t[u_{\mathrm{hi}}] + L_{\mathrm{rec}}$ (loading `(p2, cur_t) = unpk(v)`).
   - Finds the smallest $u_{\mathrm{lo}} \le u_{\mathrm{hi}}$ with $t[u_{\mathrm{lo}}] + L_{\mathrm{rec}} \ge t[v]$.
   - Sweeps $u = u_{\mathrm{lo}}, \dots, u_{\mathrm{hi}}$ in ascending order, advancing `p2` in-place via `stsub1` by $\Delta t = (t[u] + L_{\mathrm{rec}}) - \mathrm{cur\_t}$ (pre-checked against `R_REM`), recording the largest `u` with `p2 != x[u]` (`miss = (u*, p2)`).
   - If a miss is found, exits immediately to Step 3.3 with `(u*, p2 = x_{t[u*] + L_rec})`; otherwise sets $u_{\mathrm{hi}} \leftarrow u_{\mathrm{lo}} - 1$ (aborting if $u_{\mathrm{lo}} = 0$).
3. **Step 3.3 (In-place lockstep & verification, `lsl`: `811` ops/eval, capped at `r_s33`):** Unpacks `p1 = x[u*]`, loads `p2 = x_{t[u*] + L_rec}`, verifies `p1 != p2`, caps `R_REM = min(R_REM, r_s33) >> 1`, and locksteps `(p1, p2)` via `stsub0`/`stsub1` until `p1 == p2`. Verifies `prev1 != prev2`, reconstructs canonical `(nk1, rho1) != (nk2, rho2)` via `rphi`, verifies exact 255-bit digest equality via dense 64-round `refd`, and executes `HALT 1`.

---

## 4. Exact Recovery Correctness and Disjoint-Interval Bounds

**Proposition 4.1 (Exactness for Arbitrary Multi-Pass Multiple $L_{\mathrm{rec}} = q L_{\mathrm{cyc}}$).** Suppose the walk's first repeat occurs at step $\tau = m \ge 1$ with $x_m = x_j$ ($1 \le j \le m - 1$, fundamental cycle length $L = m - j$), no false 51-bit tag collision occurs among stored DPs, and Phase 1 detects a true repeated DP $x_{t_2} = x_{t_1}$ ($j \le t_1 < t_2$) stored in word `w` (checkpoint $c_1 = w$ with $t[c_1] \le t_1$). Provided the budget caps $B, R_{\mathrm{cap}}, R_{s31}, R_{s33}$ are not exhausted:
1. Step 3.1 stops at the first step $t_{1,\mathrm{rec}} \ge t[c_1]$ with $x_{t_{1,\mathrm{rec}}} = x_{t_2}$. Since $x_0, \dots, x_{m-1}$ are distinct and $x_{t_2}$ lies on the cycle, $j \le t_{1,\mathrm{rec}} \le t_1 < t_2$, and $L_{\mathrm{rec}} = t_2 - t_{1,\mathrm{rec}} = q L$ is a strictly positive integer multiple of $L$ ($q \ge 1$).
2. For every $t \ge 0$, $x_{t + L_{\mathrm{rec}}} = x_t$ if and only if $t \ge j$. Consequently, Step 3.2's backward scan from $u_{\mathrm{hi}}$ (which starts with $t[u_{\mathrm{hi}}] < t_{1,\mathrm{rec}}$ and reaches $u = 0$ where $t[0] = 0 < j$) terminates at the **exact largest checkpoint** $u^*$ with $t[u^*] < j$, supplying $(x[u^*], x_{t[u^*] + L_{\mathrm{rec}}})$ with $x[u^*] \neq x_{t[u^*] + L_{\mathrm{rec}}}$.
3. Every outer iteration $k$ of Step 3.2 walks `p2` across $[t[v_k],\; t[u_{\mathrm{hi},k}] + L_{\mathrm{rec}}]$. Because the next iteration sets $u_{\mathrm{hi},k+1} = u_{\mathrm{lo},k} - 1$ with $t[u_{\mathrm{hi},k+1}] + L_{\mathrm{rec}} < t[v_k]$, the walked intervals are **strictly pairwise disjoint**, and every checkpoint `u` is visited at most once (while `v` decreases monotonically from `WORK_N_CKPT`).
4. Writing $a_1 = j - t[u^*] \ge 1$, Step 3.3 executes exactly $a_1$ lockstep iterations ($e_{33} = 2 a_1$ evaluations), colliding at $(x_{j-1}, x_{j-1 + L_{\mathrm{rec}}}) = (x_{j-1}, x_{m-1})$ with $x_{j-1} \neq x_{m-1}$ and $\mathrm{STEP}(x_{j-1}) = \mathrm{STEP}(x_{m-1})$.

**Proposition 4.2 (Singer `(31, 6, 1)` Prime Multi-Pass Detection & Short-Cycle Bounds).** For $S = \{0, 1, 3, 8, 12, 18\} \pmod{31}$:
- If $31 \mid L$: every offset in $S$ aligns between Pass 1 and Pass 2 ($|S \cap (S - L \bmod 31)| = 6$).
- If $31 \nmid L$: $|S \cap (S - L \bmod 31)| = 1$ (unique Pass-2 residue $r_2^* \in S \cap (S - L \bmod 31)$). Moreover, because $31$ is prime, $\gcd(L, 31) = 1$, and exhaustive verification over all $L \in \{1..30\}$ and $r \in \{0..30\}$ shows every cycle vertex $x_{j+d}$ ($0 \le d < L$) hits $S$ for the first time by pass $s_1 \le 13$ and for the second time by pass $s_2 \le 18$ (worst case $L \equiv 1, r \equiv 13$: hits at passes `5, 18, 19, 21, 26, 30`).
- Therefore, whenever a cycle of length $L$ with $31 \nmid L$ contains **any** DP $x_{j+d} \in \mathcal{D}$, Phase 1 detects a repeated DP by $t_2 \le j + d + 18 L < m + 18 L$ ($e_T < m + 18 L + 30$). Furthermore:
  - Step 3.1 hits $x_{t_2}$ within $< L$ steps once on the cycle, so $e_{31} < L + a_1$;
  - Every disjoint Step 3.2 interval lies inside $[t[u^*], t_2]$ (since $T_{\mathrm{hi}} = t[u^*] + L_{\mathrm{rec}} > t[u^*]$ forces $t[v_{\mathrm{last}}] \ge t[u^*]$), so $e_{32} \le t_2 - t[u^*] < (18 L) + L + a_1 = 19 L + a_1$;
  - $e_{33} = 2 a_1$, giving $e_R < 20 L + 4 a_1$ and $e_T + e_R < m + 38 L + 4 a_1 + 30$.

---

## 5. Rigorous Random-Function Success Probability Proof (`P_succ >= 0.39000001 > 0.39`)

Under the sole declared heuristic **`H1-random-walk-map`**, the fixed map $F = \mathrm{STEP}: \mathbb{F}_p \to \mathbb{F}_p$ is modeled as a uniformly random function on $\mathbb{F}_p$, independent of the uniform starting point $x_0 \in \mathbb{F}_p$. Conditioned on $\tau = m$, $(x_0, \dots, x_{m-1})$ is a uniform ordered $m$-tuple of distinct elements of $\mathbb{F}_p$ and $j \sim \mathrm{Unif}\{0, \dots, m - 1\}$ is independent of $(x_0, \dots, x_{m-1})$, with $\Pr[\tau > k] \le e^{-k(k-1)/(2p)}$ and $\Pr[\tau = m] \le \frac{m}{p} e^{-m(m-1)/(2p)}$.

All numerical bounds below are computed in exact 256-bit fixed-point arithmetic (`Q = 2^256`) by `plan_r56(5, 2)` in Appendix B, rounding every operation strictly conservatively (using $e^{-x} \le 1 / \sum_{k=0}^{16} \lfloor x^k / k! \rfloor$, $e^x \le \sum_{k=0}^{8} \lceil x^k / k! \rceil + \lceil x^9 / (8 \cdot 8!) \rceil$, and $\ln(1 + u) > \sum_{k=1}^{10} (-1)^{k-1} u^k / k$).

### Lemma 5.1 (Global DP-Count Guard $D_{\mathrm{all}}$ and Five Pairwise-Disjoint Reveal Stages)
Let $D_{\mathrm{all}} = |\{x_0, \dots, x_{\min(\tau-1, B)}\} \cap \mathcal{D}|$ denote all DPs (tested or untested) on the pre-collision trail. Its hypergeometric mean satisfies $\mu_{\mathrm{all}} = (B + 1)\Delta / p < 360{,}000$ (mechanically asserted in `plan_r56`), so by Hoeffding (1963) + Chernoff, $\Pr[D_{\mathrm{all}} \ge 10^6] \le \exp(-(10^6 \ln(10^6/360000) - 640000)) < e^{-381{,}000} \ll 2^{-1000}$ (subsumed in $E_{\mathrm{misc}}$). Stopping any reveal if $D_{\mathrm{all}}$ reaches $10^6$ guarantees unconditionally that at every step of every stage, at least $\Delta_{\mathrm{arc}} = \Delta - 10^6$ unrevealed DPs remain among $\le p$ unrevealed elements. Set $\theta_{\mathrm{lo}} = \lfloor \Delta_{\mathrm{arc}} / p \rfloor_{Q256}$, $p_{6,\mathrm{lo}} = 6 \theta_{\mathrm{lo}} - 15 \theta_{\mathrm{hi}}^2$ (block hit rate on all 6 offsets in $S$), and $p_{5,\mathrm{lo}} = 5 \theta_{\mathrm{lo}} - 10 \theta_{\mathrm{hi}}^2$ (block hit rate on the 5 offsets $S \setminus \{r_2^*\}$).

Conditioned on $(\tau = m, j)$ with $1 \le j \le m - 1$ ($L = m - j$) on the event that Pass 2 detects ($q = 1$, $L_{\mathrm{rec}} = L$, $t_1 = j + r_{\mathrm{both}}$, $t_2 = m + r_{\mathrm{both}}$), reveal $(x_0, \dots, x_{m-1})$ across **five strictly pairwise-disjoint vertex sets**:
1. **Stage 1 (Tail $[0, j)$):** Reveal backward from $j - 1$ to the 5th tested DP in $S$ (bounding $a_1 = j - t[u^*] \le A_1$, a sum of $C = 5$ i.i.d. $31(G_{1,i} + 1)$ with $G_{1,i} \sim \mathrm{Geom}_0(p_{6,\mathrm{lo}})$), then reveal the rest of $[0, j)$. This fixes $t[u^*]$ and $T_{\mathrm{hi}} = m - a_1$ while leaving the entire cycle $[j, m)$ 100% unrevealed.
2. **Stage 2 (Pass-2 residue class $R^* \cap [j, m)$ forward from $j$):** If $31 \nmid L$, reveal only vertices $i \in [j, m)$ with $i \equiv r_2^* \pmod{31}$ until the first DP $t_1 = j + r_{\mathrm{both}}$ ($r_{\mathrm{both}} \le R_0 = 31 G_0 + 30$, $G_0 \sim \mathrm{Geom}_0(\theta_{\mathrm{lo}})$). (If $31 \mid L$, reveal all 6 offsets in $S$ until first cycle DP $t_1$, giving $r_{\mathrm{both}} \le R_0' = 31 G_0' + 30$ with $G_0' \sim \mathrm{Geom}_0(p_{6,\mathrm{lo}})$, strictly stochastically dominated by both $R_0$ and $B_{31}$.)
3. **Stage 3 (Step 3.1 gap $(S \setminus \{r_2^*\}) \cap [j, t_1)$ backward from $t_1 - 1$):** Reveals up to $C - 1 = 4$ DPs on the 5 unrevealed offsets $S \setminus \{r_2^*\}$ (stopping at $j$), giving $B_{31} = \sum_{i=1}^{4} 31(G_{3,i} + 1)$ ($G_{3,i} \sim \mathrm{Geom}_0(p_{5,\mathrm{lo}})$). Since $t[c_1] \ge t[u^*]$ (if $t[c_1] < j$, then $t[c_1] = t[u^*]$), deterministically $e_{31} = t_1 - t[c_1] \le B_{31} + A_1$ (and for $31 \mid L$, $e_{31} = r_{\mathrm{both}} + a_1 \le R_0' + A_1$).
4. **Stage 4 (Pre-$m$ checkpoint gap $(S \setminus \{r_2^*\}) \cap (t_1, m)$ backward from $m - 1$):** Strictly disjoint from Stages 1–3; stopping at $t_1$, $A_2 = \sum_{i=1}^{5} 31(G_{4,i} + 1)$ ($G_{4,i} \sim \mathrm{Geom}_0(p_{5,\mathrm{lo}})$). Since $s_{2,\mathrm{ckpt}} \ge t[c_1]$, the portion of any Step 3.2 interval straddling $m$ below $m$ is at most $A_2$ (if $s_{2,\mathrm{ckpt}} \ge t_1$) or $A_2 + e_{31}$ (if $s_{2,\mathrm{ckpt}} = t[c_1] < t_1$).
5. **Stage 5 (Final Step 3.2 interval below $s_{2,\mathrm{ckpt}}$, only if $T_{\mathrm{hi}} = m - a_1 < s_{2,\mathrm{ckpt}}$):** If $T_{\mathrm{hi}} < j$, the last interval has length $L < a_1 \le A_1$; if $t[c_1] \le T_{\mathrm{hi}} < t_1$, no checkpoint lies in $(t[c_1], T_{\mathrm{hi}}]$ so length $< e_{31}$; otherwise $T_{\mathrm{hi}} \in [j, t[c_1]) \cup [t_1, s_{2,\mathrm{ckpt}})$ lies strictly outside Stages 3 and 4, and revealing backward from $T_{\mathrm{hi}}$ on $S \setminus \{r_2^*\}$ (stopping at $j$ or $t_1$) gives $A_3 = \sum_{i=1}^{5} 31(G_{5,i} + 1)$ ($G_{5,i} \sim \mathrm{Geom}_0(p_{5,\mathrm{lo}})$), bounding the last interval by $A_3 + A_1$ or $A_3 + e_{31}$.

Combining all disjoint intervals of Step 3.2 ($[m, t_2]$ has length $\le R_0$) and noting that the $A_1$ term in $e_{31}$ and the $A_1$ term when $T_{\mathrm{hi}} < t[c_1]$ cannot both occur simultaneously (if $t[c_1] < j$, then $t[c_1] = t[u^*]$ so $T_{\mathrm{hi}} < t[c_1]$ implies $T_{\mathrm{hi}} < j$):
$$e_{31} \le B_{31} + A_1, \qquad e_{32} \le R_0 + A_2 + A_3 + B_{31} + A_1, \qquad e_{33} \le 2 A_1,$$
$$e_R \le R_0 + 2 B_{31} + A_2 + A_3 + 4 A_1, \qquad e_T + e_R \le \tau + 2 R_0 + 2 B_{31} + A_2 + A_3 + 4 A_1 + 30,$$
where $(A_1, R_0, B_{31}, A_2, A_3)$ are **mutually independent** and independent of $(\tau, j)$!

### Lemma 5.2 (Unified-Budget Trail + Recovery Overrun, $E_{\mathrm{budget}}$)
Setting $X^* = 2 R_0 + 2 B_{31} + A_2 + A_3 + 4 A_1 + 30$ (sum of 20 independent shifted geometric variables plus constant offset $\le 1300$) and $u = (2B - 1)/(2p)$, the exact MGF bound $\Pr[\tau + X^* > B] \le e^{-B(B-1)/(2p)} \mathbb{E}[e^{u X^*}]$ evaluates in Q256 to $\mathrm{mgf\_ub} = 1.000804818413$ and
$$\Pr[E_{\mathrm{budget}}] \le \mathbf{0.609989069776393}.$$

### Lemma 5.3 (Three-Case Prime Multi-Pass Cycle Bound, $E_{\mathrm{cyc}}$)
Partition cycles $L = m - j \in \{1, \dots, m\}$ at $L_{0,\mathrm{mp}} = 31 q_{0,\mathrm{mp}}$ where $q_{0,\mathrm{mp}} = \lceil \frac{5}{2} p / \Delta_{\mathrm{arc}} \rceil$, and let $S_{\mathrm{cyc}} = \lceil \sum_{m=1}^{B} e^{-m(m-1)/(2p)} \rceil = 145,086,888,882,900,682,175,987,318,124,828,227,744$ (2048-block upper Riemann sum in Q256):
- **Case 1 ($31 \mid L$, Pass-2 miss):** All 6 offsets align; $\Pr[\text{no tested DP}] \le (1 - p_{6,\mathrm{lo}})^{L/31}$. Summing $L = 31 k$ cancels $m$: $\Pr[E_{c1}] \le S_{\mathrm{cyc}} / (p \, p_{6,\mathrm{lo}}) = \mathbf{4.148870298311e-07}$.
- **Case 2 ($31 \nmid L$, $L > L_{0,\mathrm{mp}}$, Pass-2 miss):** Since $\lfloor L/31 \rfloor \ge q_{0,\mathrm{mp}}$ and $q_{0,\mathrm{mp}} \Delta / p > 5/2$, summing over $L > L_{0,\mathrm{mp}}$ gives $\Pr[E_{c2}] \le 31 e^{-5/2} S_{\mathrm{cyc}} / (p \, \theta_{\mathrm{lo}}) = \mathbf{6.334416236733e-06}$.
- **Case 3a ($31 \nmid L$, $L \le L_{0,\mathrm{mp}}$, cycle completely DP-free):** $\Pr[E_{c3a}] \le S_{\mathrm{cyc}} / \Delta = \mathbf{2.489322178986e-06}$.
- **Case 3c ($31 \nmid L$, $L \le L_{0,\mathrm{mp}}$, cycle has a DP, Pass-2 missed):** By Proposition 4.2, on $A_1 \le A_{1,\mathrm{cap}}$, every Phase-3 cap holds deterministically ($t_2 - m < 18 L_{0,\mathrm{mp}} < R_{\mathrm{post}}$, $e_{31} < L_{0,\mathrm{mp}} + A_{1,\mathrm{cap}} \le R_{s31}$, $e_{33} \le 2 A_{1,\mathrm{cap}} = R_{s33}$, $e_R < 20 L_{0,\mathrm{mp}} + 4 A_{1,\mathrm{cap}} \le R_{\mathrm{cap}}$), so failure occurs only if $m > B - 38 L - 4 A_{1,\mathrm{cap}} - 30$. Summing $(1/p)(38 L + 4 A_{1,\mathrm{cap}} + 30)(1 - \theta_{\mathrm{lo}})^{\lfloor L/31 \rfloor}$ over $L \in [1, L_{0,\mathrm{mp}}]$ gives $\Pr[E_{c3c}] \le \frac{31}{p}(\frac{38 \cdot 31}{\theta_{\mathrm{lo}}^2} + \frac{38 \cdot 31 + 4 A_{1,\mathrm{cap}} + 30}{\theta_{\mathrm{lo}}}) = \mathbf{3.111943931915e-07}$.
- **Total cycle failure:** $\Pr[E_{\mathrm{cyc}}] = \mathbf{9.549819838742e-06}$.

### Lemma 5.4 (Table Overflow $E_{\mathrm{ov}}$, 51-Bit Tag Collision $E_{\mathrm{tag}}$, Recovery Caps $E_{\mathrm{rcap}}, E_{\mathrm{rpost}}$, and 3-Way Hit Cap)
- **Table overflow ($E_{\mathrm{ov}}$):** At most $n_{\mathrm{tested}} = 6 B_{\mathrm{blocks}}$ distinct vertices are tested before $\tau$, dominated by $\mathrm{Hypergeometric}(p, \Delta, n_{\mathrm{tested}})$ with mean $\mu = 65977.650310 < m = M_{\mathrm{cap}} + 1 = 67,436$. Order-10 Q256 $\ln$ lower bound certifies $m \ln(m/\mu) - (m - \mu) \ge 16$, giving $\Pr[E_{\mathrm{ov}}] \le e^{-16} = \mathbf{1.125351747193e-07}$.
- **51-bit tag false collision ($E_{\mathrm{tag}}$):** Any two distinct DPs in $[0, \Delta)$ share the same low 51 bits with probability $\le (\lceil \Delta / 2^{51} \rceil - 1)/(\Delta - 1) \le \lceil \Delta / 2^{51} \rceil / \Delta$. Union-bounding over all $\binom{M_{\mathrm{cap}}}{2}$ pairs of $\le M_{\mathrm{cap}}$ distinct stored DPs gives $\Pr[E_{\mathrm{tag}}] \le \mathbf{1.009728254342e-06}$.
- **Recovery caps ($E_{\mathrm{rcap}}, E_{\mathrm{rpost}}$):** For any sum of $r$ i.i.d. $\mathrm{Geom}_0(p)$ variables $H_1, \dots, H_r$, setting $e^t = (1 - p/2)^{-1}$ gives $\mathbb{E}[e^{t H_i}] = 2 - p < 2$, hence $\Pr[\sum_{i=1}^{r} H_i \ge K] < 2^r e^{-K p / 2}$. At $K = \lceil 40 / p \rceil$, this is $< 2^r e^{-20}$. Summing across $A_1$ ($r = 5$, $32$), $B_{31}$ ($r = 4$, $16$), $A_2$ ($r = 5$, $32$), $A_3$ ($r = 5$, $32$), and Case-1 $R_0'$ ($< e^{-40} < e^{-20}$) yields $\Pr[E_{\mathrm{rcap}}] \le 113 e^{-20} = \mathbf{2.329103593356e-07}$. Independently, $\Pr[R_0 > R_{\mathrm{post,p2}}] \le e^{-18} = \mathbf{1.522997974471e-08}$.
- **3-way hit cap, $E_{\mathrm{tail0}}$, and $E_{\mathrm{misc}}$:** $\Pr[E_{\mathrm{tail0}}] \le B / p = \mathbf{5.848711893104e-39}$. Computing exact 3-way AND probability $p_{3,\mathrm{iid}}(\Delta)$ bit-by-bit in Q256 yields per-group pre-$\tau$ upper bound $p_3^+ = (p_{3,\mathrm{iid}}(\Delta) + 3(p - 2^{254})/p) / (1 - 3(B + 2)/p) = 5.353191483043e-07$. With $\mu_{h3} = G_{3,\mathrm{tot}} p_3^+$ (`assert (mu_h3 >> 62) > 1000`), pre-$\tau$ multiplicative Chernoff at $\varepsilon = 2^{-30}$ fails with prob $< e^{-10^{12}}$, while on $\neg E_{\mathrm{rpost}}$ all post-$\tau$ 3-way groups total deterministically $\le 2 \lceil R_{\mathrm{post}} / 31 \rceil + 4$ (added directly into $H_{3,\mathrm{cap}}$ with zero post-$\tau$ independence assumptions). Combining with $\Pr[D_{\mathrm{all}} \ge 10^6] < e^{-381{,}000}$ and 128-draw rejection failure $< 2^{-128}$ gives $\Pr[E_{\mathrm{misc}}] \le 2^{-90} = \mathbf{8.077935669463e-28}$.

### Theorem 5.5 (Certified Success Probability Lower Bound)
By the union bound across Lemmas 5.2–5.4, under `H1-random-walk-map`:
$$P_{\mathrm{succ}} \ge 1 - \left(\Pr[E_{\mathrm{budget}}] + \Pr[E_{\mathrm{cyc}}] + \Pr[E_{\mathrm{ov}}] + \Pr[E_{\mathrm{rcap}}] + \Pr[E_{\mathrm{rpost}}] + \Pr[E_{\mathrm{tag}}] + \Pr[E_{\mathrm{tail0}}] + \Pr[E_{\mathrm{misc}}]\right) = \mathbf{0.390000010000000} > \mathbf{0.39}.$$

---

## 6. Complete Worst-Case Total-Work Audit (`time_log2 = 126.20526`)

### 6.1 Exact Worst-Case Ledger Across Every Execution Path

For any execution path halting with $e_T$ walk `STEP` evaluations and $e_R = e_{31} + e_{32} + e_{33}$ recovery `STEP` evaluations, the machine enforces $e_T + e_R \le B$, $e_R \le R_{\mathrm{cap}}$, $e_{31} \le R_{s31}$, and $e_{33} \le R_{s33}$. Writing $w_T = 806 + 10/31 = 806.32258\dots$:
- Phase 1 executes $q$ full 31-step blocks ($31 \cdot 806 + 10$ ops each) plus at most one partial block (`4 * 806 + 4` for Group 0 or `19 * 806 + 8` for Group 1, exceeding $w_T e_T$ by at most $3$ ops, absorbed in `fixed_ops`).
- Phase 3 executes exact `812` ops/eval in Step 3.1 ($< w_T + 6$), exact `810` ops/eval in Step 3.2 ($< w_T + 4$), and exact `811` ops/eval in Step 3.3 ($< w_T + 5$). Thus total Phase-3 excess above $w_T e_R$ is strictly bounded by $6 e_{31} + 4 e_{32} + 5 e_{33} = 4 e_R + 2 e_{31} + e_{33} \le 4 R_{\mathrm{cap}} + 2 R_{s31} + R_{s33}$.
- Step 3.2 non-`STEP` bookkeeping (`unpk` $= 19$ ops) executes at most `n_ckpt + 1` outer iterations (`33` ops each), at most `2(n_ckpt + 1)` iterations of `s32_fv` (`25` ops each) and `s32_ful` (`27` ops each), and at most `n_ckpt + 1` visits in `s32_u` (`37` ops each), totaling $\le 174 (n_{\mathrm{ckpt}} + 1) < 200 (n_{\mathrm{ckpt}} + 2)$ ops (charged inside `fixed_ops`).

| Ledger Component | Exact Closed-Form Formula | Exact Primitive Operations |
| --- | --- | ---: |
| Unified Singer-31 walk base | $B_{\mathrm{blocks}} (31 \cdot 806 + 10) = 24{,}996 \, B_{\mathrm{blocks}}$ | `136,517,381,435,181,077,417,702,190,751,270,727,319,552` |
| Recovery dispatch/loop excess | $4 R_{\mathrm{cap}} + 2 R_{s31} + R_{s33}$ | `5,378,653,418,607,863,768,905,207,822,983,922,058` |
| Capped 3-way hit ops | $11 (H_{3,\mathrm{cap}} + 1)$ | `491,772,048,584,691,341,835,699,793,033,324,159` |
| Deterministic linear DP scan/pack | $(M_{\mathrm{cap}} + 1)(25 \, n_{\mathrm{ckpt}} + 120)$ | `22,745,825,620` |
| Online setup, zeroing, Step 3.2, $\phi$, verify | $2{,}000 + 5 \cdot 28{,}660 + 2{,}000 + 25{,}000 + 200(n_{\mathrm{ckpt}} + 2)$ | `2,870,100` |
| Offline derivation + `plan` cap | `PREP_OPS` $= 2^{50}$ (metered actual $240,932,961,528$) | `1,125,899,906,842,624` |
| **Total worst-case primitive ops** | Exact integer sum (`rho806_s31.py --plan`) | **`136,523,251,860,648,269,972,812,932,784,809,400,104,113`** |

Dividing once by $C(56) = 1392$:
- Effective primitive ops per walk step: $\mathrm{total\_ops} / B = \mathbf{806.35725357}$.
- Normalized total work: $T = \mathrm{total\_ops} / 1392 \approx 9.807704875047e+37$.
- Exact $\log_2(T) = \mathbf{126.205255078185658\dots} < \mathbf{126.20526}$.
- **Exact integer boundary certification (`rho806_s31.py --plan`):**
  - `pow(total, 100000) <= (pow(1392, 100000) << 12620526)` $\implies$ **`True`**
  - `pow(total, 100000) <= (pow(1392, 100000) << 12620525)` $\implies$ **`False`**
- Projected score (`hashsmash-orchard-tm-v1`): $126.20526 + \max(0, 20.0 - 20.0) = \mathbf{126.20526}$.

### 6a. Metered Offline & Phase 0 Preprocessing Accounting (`PREP_OPS = 2^50`)

1. **Constant derivation (`derive_step806`, metered by `FieldMeter`):** `134,216` primitive ops.
2. **Parameter & bound derivation (`plan_r56`, metered by 4-word `WordMeter`, exact routines verified in `--selftest`):** `240,932,827,312` primitive ops.
3. **Combined metered offline work:** $240,932,961,528 \approx 2^{37.81}$ primitive ops, conservatively charged at **`PREP_OPS = 2^50 = 1,125,899,906,842,624`** ops ($> 4,673\times$ safety headroom), yielding `preprocessing_log2 = 39.56` (`log2(2^50 / 1392) = 39.5571 < 39.56`, fully summed inside `total_ops`).

---

## 7. Exact Resident and Offline Peak Memory Audit (`<= 1,048,576` Bytes = 1 MiB)

### 7.1 Resident Search Memory (Disjoint Regions, Exact Byte Count from `compile_program`)

| Region | Contents | Exact Count | Bytes |
| --- | --- | --- | ---: |
| Code (Phase 0) | Overlaid constant preload, literal load, table zero, rejection sample $x_0$ | `699` instrs $\times 4$ B | `2,796` |
| Code (Phase 1 Walk) | Singer `(31, 6, 1)` 31-step unrolled block (`31*806` + `3+3` AND + trailer) | `25,001` instrs $\times 4$ B | `100,004` |
| Code (`stsub0`, `stsub1`) | Dual in-place 806-op `STEP` subroutines (`R_P1 -> R_P1`, `R_P2 -> R_P2`) + `RET` | `1,614` instrs $\times 4$ B | `6,456` |
| Code (`h3w`) | Single chronological 3-slot sub-handler + cap + `RET` | `21` instrs $\times 4$ B | `84` |
| Code (`dph`) | `31q` index + 5-slot/word 51-bit tag scan + `C = 5` checkpoint pack + `RET` | `87` instrs $\times 4$ B | `348` |
| Code (`unpk` + `p3`) | Checkpoint unpack, Step 3.1 tag verify, Step 3.2 disjoint search, Step 3.3 lockstep, `HALT` | `202` instrs $\times 4$ B | `808` |
| Code (Cold subs) | `rphi`, `pow`, dense 64-round `refd` | `145` instrs $\times 4$ B | `580` |
| **Subtotal Code** | **All compiled 4-byte instructions** | **`27,769` instrs** | **`111,076`** |
| Register file | `328` step-const regs + `50` capture/scratch/control regs (`R[0..377]`) | `378` words $\times 32$ B | `12,096` |
| Constant & spec RAM | `201` pinned Orchard consts (`0..200`) + `40` literals (`201..240`) (`328` step consts overlaid on `MEM_TABLE_BASE[0..327]` in Phase 0) | `241` words $\times 32$ B | `7,712` |
| Working & I/O RAM | `x_0`, output `(nk1, rho1, nk2, rho2)`, recovery temps (`241..256`) | `16` words $\times 32$ B | `512` |
| Hybrid DP/Ckpt table | `TAG[13487]` + `CKPT_LO[13487]` + `CKPT_HI[1686]` (`257..28916`) | `28,660` words $\times 32$ B | `917,120` |
| **Total Resident RAM** | **All code, registers, constants, working state, DP/checkpoint table** | **`1,048,516 <= 2^20` (`60` B spare)** | **`1,048,516`** |

### 7.2 Offline Preprocessing Peak Memory Audit

During offline execution of `derive_step806()` and `plan_r56()` (before Phase 1 inserts DPs), offline code and scratch reuse the `917,120`-byte table address range (leaving `MEM_TABLE_BASE[0..327]` for the 328 step constants, zeroed by Phase 0's `zl` immediately after `R[0..327]` preload). Measuring all `19,218` AST nodes of `rho806_s31.py` conservatively at `8` 4-byte instructions/node + `300` helper instructions gives offline code $\le 154,044$ instructions $= 616,176$ B; offline scratch data is $\le 65,536$ B. Combined with resident non-table regions (`131,396` B), the conservative offline peak is **`813,108 <= 1,048,576` B** (asserted by `rho806_s31.py --plan`). Peak memory across both phases is strictly $\le 2^{20}$ B (`memory_log2_bytes = 20.0`, zero memory penalty).

---

## 8. Declared Score-Critical Heuristic (`H1-random-walk-map`) and Sensitivity

This submission declares **one** heuristic (`H1-random-walk-map`, role `score-critical`). Every arithmetic, memory, and register-machine cost is derived deterministically with zero machine-model heuristics.

- **Statement (`H1-random-walk-map`):** For the fixed 806-field-op map $F = \mathrm{STEP}: \mathbb{F}_p \to \mathbb{F}_p$ (equal to $\mathrm{out\_scale} \cdot H_{56}(\phi(T_s))$ on the 2-round bypass line $L^{(0)}$), starting from a uniform random $x_0 \in \mathbb{F}_p$, the algorithm's success probability within budget $B$ is at least the uniformly-random-function lower bound $0.390000010000000 > 0.39$ proved in Section 5 (with respect to collision time $\tau$, cycle entry $j$, distinguished-point incidence on the trail and cycle, 51-bit tag collisions, and 3-way bitwise-AND hit rates at threshold $\Delta$).
- **Scope and Extrapolation:** Applies strictly to `poseidon-orchard-r56-prefix-v1` (all 64 deployed rounds: $4\text{F} + 56\text{P} + 4\text{F}$). No algebraic distinguisher or cycle-structure bias is known for full 64-round Orchard Poseidon beyond the 2-round input bypass. Full-width execution of $\sim 2^{127}$ steps is infeasible; therefore `H1` remains an unproved cryptanalytic premise transferring Section 5's proved random-function theorem to the fixed Pallas polynomial $F$.
- **Score and Probability Sensitivity (Collision-Rate Deviation Model):** Under the explicit deviation model scaling the effective collision rate $1/p$ by $c \in (0, 1]$ while keeping $\theta = \Delta/p$ fixed (evaluated in exact Q256 arithmetic by `rho806_s31.py --plan`):

| Collision-Rate Factor $c$ | Certified $P_{\mathrm{succ}}$ at Filed Budget $B$ | Extra `time_log2` Needed to Restore $0.39$ |
| --- | ---: | ---: |
| `1.00` (random-function baseline) | `0.39000001` | `0.00000` bits |
| `0.95` (-5% collision rate) | `0.37473626` | `+0.0370` bits |
| `0.90` (-10% collision rate) | `0.35909054` | `+0.0760` bits |
| `0.75` (-25% collision rate) | `0.30976485` | `+0.2075` bits |
| `0.60` (-40% collision rate) | `0.25664276` | `+0.3685` bits |

Separately, every $+1\%$ multiplicative increase in $B$ shifts `time_log2` by $\log_2(1.01) \approx +0.0144$ bits; a $2\times$ elevation in the 3-way false-hit rate adds only `+0.000005` bits (`hit_ops` is only $0.00036\%$ of `total_ops`).

---

## 9. Organizer-Executed Experiments (`experiments/manifest.json`, `experiments/exp_r56.py`)

Both declared `python-message-pairs-v1` experiments execute inside the organizer's isolated Docker sandbox (`experiments/exp_r56.py`, `54,669` B total, byte-identical across two independent runs) and have every returned pair independently verified by `verifier/poseidon.py:digest(..., 56)`. **Both are reproducible observations and functional/machine checks only; neither establishes `H1` at full 255-bit width or makes statistical population-inference claims from organizer-seeded trials:**

1. **`trail-w14-exact-walk` (256 organizer-seeded trials, 128 unmodified full-width `STEP` evaluations):** Re-derives the 806-op `STEP` map from pinned Orchard constants, verifies bit-exact equality with dense 64-round `permute_ref`, asserts the Singer `(31, 6, 1)` `3+3` tree-AND zero-false-negative invariant at production `DELTA = 0x29d1060f5d6c898063f0647a20c81ad6a34ae`, and emits canonical 64-byte Orchard input pairs matching the low 14 digest bits (`mask_hex = ff3f00...`, uniform independent reference rate `0.391908`).
2. **`machine-w10-listing-check` (256 organizer-seeded trials on reduced-width `w = 10` projection):** Compiles and executes the exact 4-byte Singer-31 register-machine listing (806-op `STEP`, two 3-way ANDs, overlaid Phase-0 step constants, hybrid 51-bit tag `5/word` + `C = 5` checkpoint table, Step 3.1/3.2/3.3 disjoint-interval recovery with dual in-place `stsub0`/`stsub1`, `rphi` input reconstruction, and dense 64-round `refd` verification) at `B = 62, DELTA = 512, n_ckpt = 8 (MCAP = 40), RCAP = 48, RS31 = 32, RS33 = 40, H3_cap = 12`, asserting 100% bit-exact agreement with `_ref_search_w10`, `vm_ops <= ledger_max` on every trial, and emitting canonical 64-byte Orchard input pairs matching the low 10 digest bits (`mask_hex = ff0300...`).

---

## Appendix A. Reproducibility Commands

Extract the fenced Python script in Appendix B as `rho806_s31.py` and run:
```sh
python3 rho806_s31.py --plan --selftest --listing
```
This reproduces every constant, Q256 probability bound, worst-case primitive-op ledger entry, exact integer power certification (`126.20526` passes, `126.20525` fails), AST-bounded offline peak memory (`813,108 <= 2^20` B), compiled 4-byte listing (`27,769` instructions), `word4` exact bounds, 6 full-width `STEP` equivalence tests, and 64-trial bit-exact `VM == REF` check.

---

## Appendix B. Exact Executable Listing, Q256 Certifier, and Reference Simulator (`rho806_s31.py`)

```python
#!/usr/bin/env python3
"""Full 56-partial-round Orchard Poseidon (poseidon-orchard-r56-prefix-v1):
806-field-op STEP map, Singer (31, 6, 1) difference-set 3+3 tree-AND DP filter,
hybrid 51-bit tag (5/word) + C=5 full-checkpoint table, and disjoint-interval Phase-3 recovery.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import math
from pathlib import Path

P = 0x40000000000000000000000000000000224698FC094CF91B992D30ED00000001
ROUNDS = 56
C56 = 216 + 21 * ROUNDS  # 1392
D_INV5 = pow(5, -1, P - 1)
CAP_IV = 1 << 65
Q256 = 1 << 256
MASK256 = (1 << 256) - 1
MASK255 = (1 << 255) - 1
MASK146 = (1 << 146) - 1
MASK110 = (1 << 110) - 1
MASK51 = (1 << 51) - 1
MASK32 = (1 << 32) - 1
MEM_LIMIT = 1 << 20
PREP_OPS = 1 << 50

# Singer (31, 6, 1) cyclic difference set mod 31 (31 is prime)
DS_V = 31
DS_K = 6
DS_LAM = 1
DS_SET = (0, 1, 3, 8, 12, 18)  # 1-indexed step offsets within 31-step block: (1, 2, 4, 9, 13, 19)
CKPT_C = 5  # 5 x 51-bit tags per 256-bit word (255 <= 256 bits) + 1 full checkpoint per word!

# Mechanically assert cyclic (31, 6, 1) difference set property
_ds_diffs = {(a - b) % DS_V for a in DS_SET for b in DS_SET if a != b}
assert len(DS_SET) == DS_K and len(_ds_diffs) == DS_V - 1
assert sum(1 for a in DS_SET for b in DS_SET if a != b) == DS_LAM * (DS_V - 1)

_RC_HEX = (
    "360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303,2bab94d7ae222d135dc3c6c5febfaa31490"
    "8ac2f12ebe06fbdb74213bf63188b,150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8,32706"
    "61e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2,73f116f04122e25a0b7afe4e2057299b407c370f"
    "2b5a1ccce9fb9ffc345afb3,2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8,270326ee039"
    "df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead,27c6642ac633bc66dc100fe7fcfa54918af895bce012f1"
    "82a068fc37c182e274,1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9,162a14c62f9a89b8"
    "14b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea,2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79"
    "824667b5b6bec,44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94,1cbaf2b371dac6a81d0453"
    "416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af,1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610"
    "f3fede5,2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f,2de11886b18011ca8bd5bae3696"
    "9299fde40fbe26d047b05035a13661f22418b,2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a7"
    "21,f69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca,2eb1b25417fe17670d135dc639fb09a46"
    "ce5113507f96de9816c059422dc705e,115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c,26c"
    "a293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd,17bf1b93c4c7e01a2a830aa162412cd90f160b"
    "f9f71e967ff5209d14b24820ca,35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5,3b148008"
    "0523c439435927994849bea964e14d3beb2dddde72ac156af435d09e,2cc6810031dc1b0d4950856dc907d57508e286442a2"
    "d3eb2271618d874b14c6d,25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566,392a4a8758e06"
    "ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b,272a55878a08442b9aa6111f4de009485e6a6fd15db89365"
    "e7bbcef02eb5866c,2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2,16549fc6af2f3b72dd"
    "5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac,1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b712"
    "6d9b46860df,f1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8,2f313faf0d3f6187537a7497"
    "a3b43f46797fd6e3f18eb1caff457756b819bb20,3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ec"
    "b26f6,3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982,6dbfb42b979884de280d31670123f"
    "744c24b33b410fefd4368045acf2b71ae3,68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3,3"
    "66ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df,39678f65512f1ee404db3024f41d3f567ef6"
    "6d89d044d022e6bc229e95bc76b1,21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe,39d009"
    "94a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608,1f9dbdc3f84312636b203bbe12fb3425b163d4160"
    "5d39f99770c956f60d881b3,27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2,1cec0803c504"
    "b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0,123523d75e9fabc172077448ef87cc6eed5082c8dbf3136"
    "5d3872a9559a03a73,1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4,1739d180a16010bdf"
    "cc0573d7e61369421c3f776f572836d9dab1ee4dcf96622,2d4e6354da9cc554acce32391794b627fafa96fbeb0ab8937029"
    "0452042d048d,153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd,c45bfd3a69aaa65635ef7e"
    "7a430b486968ad4424af83700d258d2e2b7782172,adfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f"
    "73307,315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63,1b8472712d02eef4cfaec23d2b168"
    "83fc9bb60d1f6959879299ce44ea423d8e1,3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"
    ",136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a,16c96beef6a0a848c1bdd859a1232a1d7b"
    "3cfbb873032681676c36c24ef967dd,284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4,c599"
    "3d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86,3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad4"
    "8e17759bbf53f67b1f87b15,3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62,171f528ccf6"
    "584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a,12f4175c4ab45afc196e41859b35ef88812c3286ee7000"
    "675a0563b9b8e9f1d5,3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79,10f2a685df4a27c8"
    "1a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30,9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a1"
    "6728cc9d4918,352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea,58ee73ba9f3f293491562f"
    "af2b190d3c634debd281b76a63a758af6fa84e0e8,232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510"
    "a43904,201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213,1376dce6580030c6a1c9291d5860"
    "2f5129388842744a1210bf6b3431ba94e9bc,1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b"
    "3,22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b,3514d5e9066bb160df8ff37fe2d8edf8d"
    "be0b77fae77e1d030d6e3fd516b47a8,30cd3006931ad636f919a00dabbf5fa5ff453d6f900f144a19377427137a81c7,253"
    "d1a5c5293412741f81a5cf613c8df8f9e4b2cae2ebb515b6a74220692b506,35b461c02d79d19a35e9613e7f5fe92851b3a5"
    "9c990fafc73f666cb86a48e8e,23a9928079d175bd5bc00eedd56b93e092b1283c2d5fccde7cfbf86a3aa04780,13a7785ae"
    "134ea92f1594a0763c611abb5e2ea3436eef957f1e4ccd73fa00a82,39fce308b7d43c574962ae3c0da17e313889c5786344"
    "6d88bbf04f5252de4279,1aae18833f8e1d3ac0fdf01662f60d22bef00a08c6ed38d23b57e34489b53fad,1a761ce82400af"
    "018b2e80c064fd83ed27c1b3fd8f85d8a855513e033398513f,275a03e45adda7c316dd1a87ca22e1ccdcf6af2830a502875"
    "244ca749b73e481,2e5a10f08b5ab8bbeb08e47e5feabcf807e561453fc5648b58a253cfb6a95786,1459cb8587208473b84"
    "e9c333b2932f1c141a5b6d594bec4e033d82cefe78ce3,193ae5921d78b5de7b92ce810e14a40052f9332fbffcfbbd5cec7e"
    "7b338fbe1b,3097898a5d0011a489111fb2c4660281374384f4a072820560224be67248e82c,378d97bf8c864ae7571782fd"
    "96ce54b41979b2d1c465b4d9549980de862930f5,2eb04ea7c01d97ec88136287ce376b08dbc7f5cb4609342137ea32a971d"
    "17884,36425347ea03f6412302a1c22e49baec861cbda476804e6cead3726f1af2e7b0,26b72df47408ad42cc996cd85c98a"
    "1d83f5b5ca5a19a9701ecd627e59590d09e,130180e44e2924db1f05636c610b89aade01212ee4588f8959bece31f0a31e95"
    ",219e97737d3979ba73275acaed5f579cdf7793cc89e5b52f9ea8e7bc79263550,3cdb93598a5ca5283461363f81c489a23b"
    "0672dd7d42cbb49c12635df251d153,e59e6f332d7ed3720724b927a0ca81c4ad0447045a7c5aa2861ce16f219d5a9,1b064"
    "342d51a42753d7369467222697a172cc07b9d33fbf943b0a3fcff2036bd,30b82a998cbd8e8a2f363c55b2882e0b78fa9fb9"
    "171221b73eb310228a0e5f6c,23e4ab37183acba463df7a76e858a4aa8ad71ea715be0573e46f6d4298740107,2795d5c5fa"
    "4280225d33094e0beda75bacfe14640de044f2fca995e2b59914a1,3001ca401e89601cd765f26dd03f4c45a6687c3df16c8"
    "fe4c26d909dee8b53c0,72e45cc676b08ef7bf86e89280827fe84b5bebae4e501de7fea6bdf3471380,13de705484874bb5e"
    "2abe4c518ce599eb64829e2d40e41bdd0c54ddeb26b86c0,408a9fcf9d61abf315950f1211defe882bb18e5af1b05bb38915"
    "b432a9959a5,2780b9e75b55676ebb4e4a1400ccd2c4ae4d23b0b41be9a834070cbee26886a0,3a570d4d7c4e7ac3f80333e"
    "c85634ac9dc4d8fbefe24405a9405592098b4056f,c13cca7cb1f9d2cf347c247fcf09294e2cc1507bebdcc6278d2b247899"
    "520b4,14f59baa03cd0ca4d2614a197c6b794b0b50bb2eb82df74d2e8c88f7707470e0,307defee925dfb436f546e1704c39"
    "c60a51d54ede66167f5be52476e0a16f3be,1960cd511a91e0607a07e7674b5a2621661106836adfe5e7380b67d80473dce3"
    ",2301ef9c63ea84c5ca2ad0fb56672500b8ee335d88284cbe15aaf1f7712589dd,29a5a47da79a488d10f4cd52be97f6bc86"
    "182d1b4246b585e68478c4d6027a9,32d7b16a7f11cc962360d17d890e55cbf97fe46b6a9254282cc4f962eaae2260,26703"
    "e48c03b81ca18e857a98d498cf7a5f2404cd7b35eb0c0cab915d5363d9f,48682a35b3265bc88ac8d25a24603f1f44388bd6"
    "b89221ef691123ae112b928,6b1390441fa7030d72cddc6cf06b50791d6e1715164775e3ab7defcb8d803e2,31aa0eeb868c"
    "626d1689426dce05fcd843b360f6386a86d7bcd795414a6e2e86,239464f75bf7b6af057abad3764c104b90efd8f41b2078b"
    "2ed77f5d576b99cc3,a64d4c04fd426bda45e19ed813a54aba5cc47c59654b2a7b2cb487307c1cecf,21fbbdbb7367073457"
    "6a4ad259860fb1777c7a921a062e9d1f7315322f658735,31b86f3cf01705d4d9371ca2eb95acf35b86d29463d3156467432"
    "4003fc52146,2bfde53354377c9105ef1736d09056f613541d65157ee1ce7045f48aa4eb4f6f,1233ca936ec24671d558f36"
    "e65f8eca7f4d5239c11d0eafa5a13a58d20011e2f,27d452a43ac7dea2c437846d8e0b2b30878058d0234a576f6e70af0a7a"
    "924b3a,2699dba82184e413e816ea8da493e0fa6a30641a1c3d87b2a02576b94392f980,36c722f0efcc8803c3988baee42e"
    "4b10f18584664f8cab49608c6f7a61b56e55,2b3ff48861e339b08b0f2ec89ccaa3785c38899a7b5a8336e49ac170dbb7fcd"
    ",b70d061d58d8a7f60162f4427bc657b6fc3ff4c49eb59ada8c5ae03ad98e405,3fc2a13f127f96a4f8753adeb9d7cee2ad3"
    "de8be46ed96932e06cc4af33b0a06,c41a6e48dd23a511bd63434ac8c419f00cb3d621e171d80c12080ac117ee15f,2de807"
    "2a6bd86884ed4476537169084e72aaad7e4e75339d9685213e9692f5e1,3557a8f7b38a17f9d3496a3d9fe05ecb81cf735cc"
    "9c39c00ad01184567b027c,b5f59552f498735ee976d34282f1a37060f43363d818e5445bcb5ac00826abc,e2923a5fee7b8"
    "78fedbb18570dc7300f5d646e57507e5482f2909e17e22b0df,1d785005a7a00592c787be97020a7fddcf1cb37c3b032af6f"
    "71eed73f15b3326,1ad772c273d9c6df0ba5fedcb8f25bd2a590b88a3b0602940acfbfb223f8f00d,27bd64785fcbd2aa78f"
    "3275c278234b810510eb61f0672dc1ce13d60f2f5031,20800f441b4a0526ce6f8ffea1031b6de224313469457b8e8337f5e"
    "07923a853,3d5ad61d7b65f9386eea2cd49f4312b436cdc8eed662ad37a33d7bed89a4408a,13338bc351fc46dd02c5f91be"
    "4dd8e3d1df96cc03ea4b26d3bbbae94cc195284,25e52be507c92760b87db1e2af3ea923646c49f9b46cbf19c5271c297852"
    "819e,1c492d64c157aaa471096d8b1b983c98a34c83a3485c6b2d5c380ab701b52ea9,c5b801579992718f4e6c5e7a573f59"
    "2d43487bc288df682a20c0b3da0da4ca3,1090b1b4d2bebe7a68695c0cd7cbf43d584e9e62a7f9554e7ea33c93e40833cf,3"
    "3e38018a801387a68f5ce5cbed19cad1b218e35ecf2328ee383e1ec3baa8d69,1654af18772b2da5eef8d83d0e876bac5f4a"
    "02d28729e3aeb76b0b3d787ee953,1678be3cc9c6799344742de88c5ab0d5bb0893870367ec6cef7ce6a013265477,3780bd"
    "1e01f34c227ff9c6be546e928adaf1818355b13b4faf5d47893348f766,1e83d6315c9f125b0786018e7cb772675d11e69aa"
    "6c0b98ca12380320d7cc1de,354afd0a2f9d0b26160b41552f2931c8c486894d76e0c33b1799603e855ce731,cd6d29f166e"
    "adc2d8affa62905c5a560b00dbe1faced078b997ee06be1bff3,1d6219352768e3aedbe0e3d7cdbc66efc60d01973f183057"
    "08d0641917082f2c,146336e25db5181de48d2370d7d1a142afe3ca1db8d4f529fa08dd9806387577,5d8e085fd72ee997a2"
    "1163e2e43df022e54b49c13d907a901d3ce84de0ad4,364e97c7a38932270dd5e61c8a4e86426f8ebc1d2296021a1c36f313"
    "41964484,1189910671bc16b561c6fff15346878fa97ec80ad307a52d7a00c03d2e0baaa,162a7c80f4d2d12e5229dfaa012"
    "31a454c0f7e001df490aa63fd8ac57a95ca8c,2a0d6c09576666bb2604e4afb09f8603caff31b4fda3212432e69efb22f40b"
    "96,978e5c51e1e5649e16a4d603d5a808ef444d10d63a74e2cc0a0180f8cbfc0d2,1bdcee3aaca9cd25ebe19bbdce2510110"
    "5087d903bdacfd103f4460ebc351b6e,1862cccb70b5b885e49479140b1944fd0c947321e0075e3ff61964bf3ade7670,1f3"
    "e91d863c16922bc26cc883a1987e139ee99c1cc6e5ddac3267da6e94adc50,1af47a48a6016a49ef5c08f8478f663afa6614"
    "65c656ad990f85b4ac2c367406,3c8ee901956e3d3f009d57338c6935051c3698b0a2e3da100eabcd87e7d01b15,1660a8cd"
    "e7fec55368d0b024f591b520e10ce2b7069f4dbd8b94772189673476,f6d991929d5e4e71303936334dd11323963c2c1f558"
    "6e2f9d8d0f67fdaa79d5,2b9cea1921cd9f6cc625eaaab52b4dc4e7fda770712f3437a433091e1ce2d3a,14a323b99b90033"
    "1214f7c6784acb565d8caf468976f04723797b2d8376043b3,190476b580cb9277ec01ea79642d5760718b7fbc7788af7834"
    "7fef2c00f0953a,90a3a9d869d2eefa42463d30b442b6f9660902b60087651ff4e7e6fb268dfd7,3877a955863675670dbe8"
    "fd2270a6795e365001304f9a11ef983387ea0456203,2d894691240fe9535df39a2cc63ddc0a60118c53a218135239c0af0f"
    "e01f4a06,21b9c18292bdbc597ef71780201661895914e855eeb44aa11aca9eaf9bba9850,2fe76be7cff723e2505a05f2a6"
    "ae834c272e1cc6c36a296833f509a74ad9d39b,187aa448f391e3ca929981d7cfce253bd15bff840ddae8a50df9fa97277fa"
    "8b4,b7083ad751707bf007ab3aa3617f422663ccf7b2ffe4b5ef0c66af5ffc73736,30ddbb470493f163bc4ca9902c52acb1"
    "975b962f6cb8e0b2f9b20f1fbd49791,3130fbaffb5aa82a950b0ab18d3546df8fb8ab9d60ea17b23a1c62ca8fbf2525,337"
    "f544707c430f04f74d74bac2ee45715ce2ead2fcd051e43a876180dc382e0,349979919015394fac9d91b0930dac757d8e47"
    "1a9fb95fef26de98a8736d1d11,27cc4efe3fb35dd2305cd7a921ec5f13bf93da6fff31d95ccfcb61831d5c775,37f9f2365"
    "954c5b61b71a3698682ad267f1c6b7314764afc3fa2629635d27de,1f697cac4d07feb710f1cc6df8b4bcd760414abe362d0"
    "1c977c5b024848371ae,267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29,c91feab4a43193a"
    "678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65,1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c"
    "47c573ac410f7,29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f,1148d6ab2bd00192bf06b"
    "ae49ef853f6a79a03df833994c62f225e6366bfe390,2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8"
    "b265d15,d0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7,13943675b04aa986eee545f3fa6d"
    "3d08392dde710f1f06db9a4d532c7b6e0958,2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b"
    "5,20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7,3a8a628295121d5c5c1e3e9e27a571c3a"
    "004abe8e01528c41211b9e2190d6852"
)
_MDS_HEX = (
    "ab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63,31916628e58a5abb293f0f0d886c7954240d"
    "4a7cbf7357368eca5596e996ab5e,7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d,2331626"
    "30ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c,25cae2599892a8b0b36664548d60957d78f8365c85"
    "bbab07402270113e047a2e,22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a,2e29dd59c64b"
    "1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4,1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c"
    "3c771effa43263664,3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"
)


class FieldMeter:
    def __init__(self): self.ops = 0
    def add(self, a, b): self.ops += 1; return (a + b) % P
    def sub(self, a, b): self.ops += 1; return (a - b) % P
    def mul(self, a, b): self.ops += 1; return (a * b) % P
    def pow(self, a, e):
        r = 1; b = a % P
        while e:
            if e & 1: r = self.mul(r, b)
            e >>= 1
            if e: b = self.mul(b, b)
        return r
    def inv(self, a): return self.pow(a, P - 2)
    def mm(self, a, b):
        return [[self.add(self.add(self.mul(a[i][0], b[0][j]), self.mul(a[i][1], b[1][j])), self.mul(a[i][2], b[2][j])) for j in range(3)] for i in range(3)]
    def mv(self, a, v):
        return [self.add(self.add(self.mul(a[i][0], v[0]), self.mul(a[i][1], v[1])), self.mul(a[i][2], v[2])) for i in range(3)]
    def inv2(self, m):
        id_ = self.inv(self.sub(self.mul(m[0][0], m[1][1]), self.mul(m[0][1], m[1][0])))
        return [[self.mul(m[1][1], id_), self.mul(self.sub(0, m[0][1]), id_)], [self.mul(self.sub(0, m[1][0]), id_), self.mul(m[0][0], id_)]]
    def inv3(self, m):
        d = self.add(self.sub(self.mul(m[0][0], self.sub(self.mul(m[1][1], m[2][2]), self.mul(m[1][2], m[2][1]))),
                              self.mul(m[0][1], self.sub(self.mul(m[1][0], m[2][2]), self.mul(m[1][2], m[2][0])))),
                     self.mul(m[0][2], self.sub(self.mul(m[1][0], m[2][1]), self.mul(m[1][1], m[2][0]))))
        id_ = self.inv(d); cof = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        for i in range(3):
            for j in range(3):
                rr = [k for k in range(3) if k != i]; cc = [k for k in range(3) if k != j]
                mn = self.sub(self.mul(m[rr[0]][cc[0]], m[rr[1]][cc[1]]), self.mul(m[rr[0]][cc[1]], m[rr[1]][cc[0]]))
                cof[j][i] = self.mul(self.sub(0, mn) if (i + j) & 1 else mn, id_)
        return cof


def word4_add_exact(a, b):
    al = [(a >> (256 * i)) & MASK256 for i in range(4)]
    bl = [(b >> (256 * i)) & MASK256 for i in range(4)]
    c = 0; out = []; ops = 0
    for i in range(4):
        s1 = (al[i] + bl[i]) & MASK256; c1 = 1 if s1 < al[i] else 0; ops += 2
        s2 = (s1 + c) & MASK256; c2 = 1 if s2 < s1 else 0; ops += 2
        c = c1 | c2; ops += 2; out.append(s2)
    return sum(out[i] << (256 * i) for i in range(4)), ops


def word4_mul_exact(a, b):
    ah = [(a >> (128 * i)) & ((1 << 128) - 1) for i in range(8)]
    bh = [(b >> (128 * i)) & ((1 << 128) - 1) for i in range(8)]
    acc = 0; ops = 0
    for i in range(8):
        for j in range(8):
            if i + j >= 8: continue
            p = 0; x = ah[i]; y = bh[j]
            for _ in range(128):
                if y & 1: p = (p + x) & MASK256
                x <<= 1; y >>= 1; ops += 6
            acc += p << (128 * (i + j)); ops += 24
    return acc, ops


def word4_div_exact(a, b):
    q = 0; r = 0; ops = 0
    for bit in range(1023, -1, -1):
        r = (r << 1) | ((a >> bit) & 1); ops += 16
        if r >= b: r -= b; q |= 1 << bit; ops += 52
    return q, ops


class WordMeter:
    ADD_COST = 32; MUL_COST = 46000; DIV_COST = 72000
    def __init__(self): self.adds = 0; self.muls = 0; self.divs = 0
    def add(self, a, b): self.adds += 1; return a + b
    def sub(self, a, b): self.adds += 1; return a - b
    def shl(self, a, k): self.adds += 1; return a << k
    def mul(self, a, b): self.muls += 1; return a * b
    def floordiv(self, a, b): self.divs += 1; return a // b
    def ceildiv(self, a, b): self.divs += 1; return (a + b - 1) // b
    def total_ops(self): return self.adds * self.ADD_COST + self.muls * self.MUL_COST + self.divs * self.DIV_COST


def permute_ref(state, rc, mds):
    s0, s1, s2 = state
    for idx in range(64):
        r = rc[idx]; s0 = (s0 + r[0]) % P; s1 = (s1 + r[1]) % P; s2 = (s2 + r[2]) % P
        x2 = (s0 * s0) % P; s0 = (x2 * x2 % P * s0) % P
        if idx < 4 or idx >= 60:
            x2 = (s1 * s1) % P; s1 = (x2 * x2 % P * s1) % P
            x2 = (s2 * s2) % P; s2 = (x2 * x2 % P * s2) % P
        s0, s1, s2 = (
            (mds[0][0] * s0 + mds[0][1] * s1 + mds[0][2] * s2) % P,
            (mds[1][0] * s0 + mds[1][1] * s1 + mds[1][2] * s2) % P,
            (mds[2][0] * s0 + mds[2][1] * s1 + mds[2][2] * s2) % P,
        )
    return s0


def derive_step806():
    fm = FieldMeter()
    rc_v = [int(h, 16) for h in _RC_HEX.split(",")]
    mds_v = [int(h, 16) for h in _MDS_HEX.split(",")]
    rc = tuple(tuple(rc_v[3 * i : 3 * i + 3]) for i in range(64))
    mds = tuple(tuple(mds_v[3 * i : 3 * i + 3]) for i in range(3))
    m = [list(row) for row in mds]; m_inv = fm.inv3(m)
    c2_5 = fm.pow(fm.add(CAP_IV, rc[0][2]), 5); wr = m_inv[2]
    k_rhs = fm.add(c2_5, fm.add(fm.add(fm.mul(wr[0], rc[1][0]), fm.mul(wr[1], rc[1][1])), fm.mul(wr[2], rc[1][2])))
    z0_fix = fm.mul(k_rhs, fm.inv(wr[0])); ratio_12 = fm.mul(fm.sub(0, wr[2]), fm.inv(wr[1]))
    z0_5 = fm.pow(z0_fix, 5); r12_5 = fm.pow(ratio_12, 5)
    p2 = [fm.add(fm.mul(m[i][0], z0_5), rc[2][i]) for i in range(3)]
    q2 = [fm.add(fm.mul(m[i][1], r12_5), m[i][2]) for i in range(3)]
    inv_q20 = fm.inv(q2[0]); alpha2 = [1, fm.mul(q2[1], inv_q20), fm.mul(q2[2], inv_q20)]
    b1 = fm.sub(fm.mul(fm.mul(p2[1], fm.inv(q2[1])), q2[0]), p2[0])
    b2 = fm.sub(fm.mul(fm.mul(p2[2], fm.inv(q2[2])), q2[0]), p2[0])
    mc = [list(row) for row in m]; sp = []
    for _ in range(ROUNDS):
        mh = [[mc[1][1], mc[1][2]], [mc[2][1], mc[2][2]]]; mhi = fm.inv2(mh)
        vh = [fm.add(fm.mul(mc[0][1], mhi[0][0]), fm.mul(mc[0][2], mhi[1][0])),
              fm.add(fm.mul(mc[0][1], mhi[0][1]), fm.mul(mc[0][2], mhi[1][1]))]
        sp.append((mc[0][0], vh, [mc[1][0], mc[2][0]]))
        mc = fm.mm([[1, 0, 0], [0, mh[0][0], mh[0][1]], [0, mh[1][0], mh[1][1]]], m)
    sp.reverse(); mr3 = mc
    hl = [None] * (ROUNDS + 1); hm = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]; hl[ROUNDS] = hm
    for r in range(ROUNDS - 1, -1, -1):
        p_ = fm.mm(hm, m); hm = [[1, 0, 0], [0, p_[1][1], p_[1][2]], [0, p_[2][1], p_[2][2]]]; hl[r] = hm
    rc3n_0 = fm.mv(hl[0], rc[4]); us = [0, 0]; kp = []
    for r in range(ROUNDS):
        hc = fm.mv(hl[r + 1], rc[5 + r] if r < ROUNDS - 1 else rc[60])
        kp.append(fm.sub(fm.sub(hc[0], fm.mul(sp[r][1][0], us[0])), fm.mul(sp[r][1][1], us[1])))
        us = [fm.sub(us[0], hc[1]), fm.sub(us[1], hc[2])]
    rc3s = [rc3n_0[0], fm.sub(rc3n_0[1], us[0]), fm.sub(rc3n_0[2], us[1])]
    ks = [fm.add(fm.add(kp[r], fm.mul(sp[r][1][0], us[0])), fm.mul(sp[r][1][1], us[1])) for r in range(ROUNDS)]

    def inst(cv):
        ic = fm.inv(cv); a2e = [fm.mul(a, ic) for a in alpha2]
        a2e5 = [fm.pow(x, 5) for x in a2e]
        m2r = [[fm.mul(m[i][j], a2e5[j]) for j in range(3)] for i in range(3)]
        d2 = [fm.inv(m2r[i][i]) for i in range(3)]
        m2n = [[fm.mul(m2r[i][j], d2[i]) for j in range(3)] for i in range(3)]
        rc2n = [fm.mul(rc[3][i], d2[i]) for i in range(3)]
        d2i5 = [fm.inv(fm.pow(d2[j], 5)) for j in range(3)]
        m3r = [[fm.mul(mr3[i][j], d2i5[j]) for j in range(3)] for i in range(3)]
        d3 = [fm.inv(m3r[i][i]) for i in range(3)]
        m3n = [[fm.mul(m3r[i][j], d3[i]) for j in range(3)] for i in range(3)]
        rc3n = [fm.mul(rc3s[i], d3[i]) for i in range(3)]
        gm = [d3[0]]; pp = []; id31, id32 = fm.inv(d3[1]), fm.inv(d3[2])
        for r in range(ROUNDS):
            m00, vh, wv = sp[r]; gc = gm[-1]; gc5 = fm.pow(gc, 5); gn = fm.mul(gc5, fm.inv(m00)); gm.append(gn); ig5 = fm.inv(gc5)
            pp.append((fm.mul(fm.mul(gn, vh[0]), id31), fm.mul(fm.mul(gn, vh[1]), id32), fm.mul(gn, ks[r]),
                       fm.mul(fm.mul(d3[1], wv[0]), ig5), fm.mul(fm.mul(d3[2], wv[1]), ig5)))
        din = [gm[ROUNDS], d3[1], d3[2]]; f60 = []
        for idx in (60, 61, 62):
            di5 = [fm.inv(fm.pow(din[j], 5)) for j in range(3)]
            mr = [[fm.mul(m[i][j], di5[j]) for j in range(3)] for i in range(3)]
            do = [fm.inv(mr[i][i]) for i in range(3)]
            f60.append(([[fm.mul(mr[i][j], do[i]) for j in range(3)] for i in range(3)], [fm.mul(rc[idx + 1][i], do[i]) for i in range(3)]))
            din = do
        d63i5 = [fm.inv(fm.pow(din[j], 5)) for j in range(3)]
        r63r = [fm.mul(m[0][j], d63i5[j]) for j in range(3)]
        os_ = fm.inv(r63r[0])
        return fm.mul(cv, b1), fm.mul(cv, b2), m2n, rc2n, m3n, rc3n, tuple(pp), tuple(f60), os_, fm.mul(r63r[1], os_), fm.mul(r63r[2], os_)

    base = inst(1)
    ei = [25 * pow(5, ROUNDS, P - 1) % (P - 1), 25, 25]
    for _ in range(3): ei = [5 * e % (P - 1) for e in ei]
    n_exp = (5 * ei[0] - 5 * ei[2]) % (P - 1); pm1 = P - 1; g = math.gcd(n_exp, pm1)
    a_r = fm.inv(base[10]); assert fm.pow(a_r, pm1 // g) == 1
    def sqrt_m(val):
        q = pm1 >> 32; c = fm.pow(5, q); x = fm.pow(val, (q + 1) // 2); t = fm.pow(val, q); ms = 32
        while t != 1:
            i = 1; tt = fm.mul(t, t)
            while tt != 1: tt = fm.mul(tt, tt); i += 1
            b = fm.pow(c, 1 << (ms - i - 1)); x = fm.mul(x, b); c = fm.mul(b, b); t = fm.mul(t, c); ms = i
        return x
    y, gr = a_r, g
    while gr % 2 == 0: y = sqrt_m(y); gr //= 2
    while gr % 3 == 0: y = fm.pow(y, pow(3, -1, pm1 // 3)); gr //= 3
    c_opt = fm.pow(y, pow(n_exp // g, -1, pm1 // g)); assert fm.pow(c_opt, n_exp) == a_r
    b1s, b2s, m2n, rc2n, m3n, rc3n, pp, f60, os_, r1, r2 = inst(c_opt)
    assert r2 == 1
    consts = [b1s, b2s]
    for mn, rcn in ((m2n, rc2n), (m3n, rc3n)):
        consts.extend([mn[0][1], mn[0][2], rcn[0], mn[1][0], mn[1][2], rcn[1], mn[2][0], mn[2][1], rcn[2]])
    for row in pp: consts.extend(row)
    for mn, rcn in f60:
        consts.extend([mn[0][1], mn[0][2], rcn[0], mn[1][0], mn[1][2], rcn[1], mn[2][0], mn[2][1], rcn[2]])
    consts.append(r1); assert len(consts) == 328
    return {
        "rc": rc, "mds": mds, "m_inv": m_inv, "z0_fix": z0_fix, "ratio_12": ratio_12,
        "p2": p2, "inv_q20": inv_q20, "c_opt": c_opt, "inv_c": fm.inv(c_opt),
        "out_scale": os_, "inv_out": fm.inv(os_), "step_consts": tuple(consts),
        "b1_s": b1s, "b2_s": b2s, "r63_m1": r1, "r63_m2": r2, "derivation_ops": fm.ops,
        "f_pre": ((m2n[0][1], m2n[0][2], rc2n[0], m2n[1][0], m2n[1][2], rc2n[1], m2n[2][0], m2n[2][1], rc2n[2]),
                  (m3n[0][1], m3n[0][2], rc3n[0], m3n[1][0], m3n[1][2], rc3n[1], m3n[2][0], m3n[2][1], rc3n[2])),
        "p_params": pp,
        "f_post": tuple((mn[0][1], mn[0][2], rcn[0], mn[1][0], mn[1][2], rcn[1], mn[2][0], mn[2][1], rcn[2]) for mn, rcn in f60),
    }


def step_fast(t_s, ctx):
    _p = P
    s0 = t_s; s1 = (t_s + ctx["b1_s"]) % _p; s2 = (t_s + ctx["b2_s"]) % _p
    for m01, m02, r0, m10, m12, r1, m20, m21, r2 in ctx["f_pre"]:
        x = (s0 * s0) % _p; w0 = ((x * x) % _p * s0) % _p
        x = (s1 * s1) % _p; w1 = ((x * x) % _p * s1) % _p
        x = (s2 * s2) % _p; w2 = ((x * x) % _p * s2) % _p
        s0 = (w0 + m01 * w1 + m02 * w2 + r0) % _p; s1 = (m10 * w0 + w1 + m12 * w2 + r1) % _p; s2 = (m20 * w0 + m21 * w1 + w2 + r2) % _p
    for c1, c2, ck, w1p, w2p in ctx["p_params"]:
        x = (s0 * s0) % _p; y = ((x * x) % _p * s0) % _p
        s0 = (y + c1 * s1 + c2 * s2 + ck) % _p; s1 = (s1 + w1p * y) % _p; s2 = (s2 + w2p * y) % _p
    for m01, m02, r0, m10, m12, r1, m20, m21, r2 in ctx["f_post"]:
        x = (s0 * s0) % _p; w0 = ((x * x) % _p * s0) % _p
        x = (s1 * s1) % _p; w1 = ((x * x) % _p * s1) % _p
        x = (s2 * s2) % _p; w2 = ((x * x) % _p * s2) % _p
        s0 = (w0 + m01 * w1 + m02 * w2 + r0) % _p; s1 = (m10 * w0 + w1 + m12 * w2 + r1) % _p; s2 = (m20 * w0 + m21 * w1 + w2 + r2) % _p
    x = (s0 * s0) % _p; w0 = ((x * x) % _p * s0) % _p
    x = (s1 * s1) % _p; w1 = ((x * x) % _p * s1) % _p
    x = (s2 * s2) % _p; w2 = ((x * x) % _p * s2) % _p
    return (w0 + ctx["r63_m1"] * w1 + w2) % _p


def recover_input_pair(t_s, ctx):
    t_orig = ((t_s * ctx["inv_c"] - ctx["p2"][0]) * ctx["inv_q20"]) % P
    z2 = pow(t_orig, D_INV5, P); z1 = (ctx["ratio_12"] * z2) % P
    rc1 = ctx["rc"][1]; d0 = (ctx["z0_fix"] - rc1[0]) % P; d1 = (z1 - rc1[1]) % P; d2 = (z2 - rc1[2]) % P
    mi = ctx["m_inv"]
    u0 = (mi[0][0] * d0 + mi[0][1] * d1 + mi[0][2] * d2) % P
    u1 = (mi[1][0] * d0 + mi[1][1] * d1 + mi[1][2] * d2) % P
    return (pow(u0, D_INV5, P) - ctx["rc"][0][0]) % P, (pow(u1, D_INV5, P) - ctx["rc"][0][1]) % P


# --- 4-byte fixed-width register machine (25 opcodes, 378 registers) ---
OPCODES = {
    "FADD", "FSUB", "FMUL", "LOAD", "STORE",
    "ADD", "SUB", "ADDI", "SUBI", "MOVI",
    "AND", "OR", "SHLI", "SHRI", "SHL", "SHR",
    "CMPLT", "CMPEQ", "BZ", "BNZ", "JMP", "CALL", "RET", "RAND256", "HALT",
}

R_CAP = (328, 329, 330)
R_CUR = 331
R_P1, R_P2 = 328, 329
R_PR1, R_PR2 = 330, 331
R_S0, R_S1, R_S2, R_W0, R_W1, R_W2, R_T0 = 332, 333, 334, 335, 336, 337, 338
R_RA, R_RF = 339, 340
R_DELTA, R_REM, R_FH3, R_DP_W, R_DP_SH, R_MCAP_W = 341, 342, 343, 344, 345, 346
R_MASK146, R_MASK110, R_MASK51, R_MASK32, R_P, R_MASK255, R_ZERO, R_ONE = 347, 348, 349, 350, 351, 352, 353, 354
R_LINK_3W, R_LINK_DP, R_LINK_STEP, R_LINK_UNPK = 355, 356, 357, 358
R_CUR_X, R_CUR_SLOT, R_G_BASE = 359, 360, 361
R_TMP0, R_TMP1, R_TMP2, R_TMP3, R_TMP4, R_TMP5, R_TMP6, R_TMP7, R_TMP8, R_TMP9 = range(362, 372)
R_U_HI, R_U_LO, R_V_IDX, R_L_CYC, R_T2, R_HAS_MISS = 372, 373, 374, 375, 376, 377
N_REGS = 378

MEM_ORCHARD_RC, MEM_ORCHARD_MDS = 0, 192
MEM_LIT_BASE, MEM_WORK_BASE, MEM_TABLE_BASE = 201, 241, 257
MEM_STEP_CONST = MEM_TABLE_BASE

(LIT_DELTA, LIT_B, LIT_B_BLOCKS, LIT_RCAP, LIT_RS31_CAP, LIT_RS33_CAP, LIT_H3_LIMIT, LIT_MCAP_W,
 LIT_MASK146, LIT_MASK110, LIT_MASK51, LIT_MASK32, LIT_P, LIT_MASK255,
 LIT_D_INV5, LIT_INV_C, LIT_P2_0, LIT_INV_Q20, LIT_RATIO_12, LIT_Z0_FIX,
 LIT_MINV_00, LIT_MINV_01, LIT_MINV_02, LIT_MINV_10, LIT_MINV_11, LIT_MINV_12,
 LIT_CAP_IV, LIT_ZERO_WORDS, LIT_CKPT_LO_BASE, LIT_CKPT_HI_BASE,
 LIT_REDUCED_MASK, LIT_BASE_OFFSET, LIT_INV_OUT, LIT_DS_V,
 LIT_OFF0, LIT_OFF1, LIT_OFF2, LIT_OFF3, LIT_OFF4, LIT_OFF5) = range(40)

(WORK_X0, WORK_OUT_NK1, WORK_OUT_RHO1, WORK_OUT_NK2, WORK_OUT_RHO2,
 WORK_T1, WORK_XT2, WORK_E_T, WORK_MISS_U, WORK_MISS_P2,
 WORK_CUR_T, WORK_PREV1, WORK_PREV2, WORK_REM_SAV, WORK_S31_ST, WORK_N_CKPT) = range(MEM_WORK_BASE, MEM_WORK_BASE + 16)


def table_words_for(n_ckpt):
    hi_w = (n_ckpt + 7) // 8
    return max(328, 2 * n_ckpt + hi_w), hi_w


def compile_program(n_ckpt, reduced_width=False, ds_v=DS_V, ds_set=DS_SET):
    assert len(ds_set) == 6 and ds_v == 31
    tw, hi_w = table_words_for(n_ckpt)
    code = []; labels = {}; sec = {}
    def L(name): labels[name] = len(code)
    def E(op, a=0, b=0, c=0): assert op in OPCODES; code.append((op, a, b, c))
    def LL(reg, idx): E("MOVI", R_TMP9, MEM_LIT_BASE + idx); E("LOAD", reg, R_TMP9)
    def SW(waddr, reg): E("MOVI", R_TMP9, waddr); E("STORE", R_TMP9, reg)
    def LW(reg, waddr): E("MOVI", R_TMP9, waddr); E("LOAD", reg, R_TMP9)

    def emit_step(src_r, dst_r):
        s0_l = len(code); ci = 0
        E("FADD", R_S1, src_r, ci); ci += 1; E("FADD", R_S2, src_r, ci); ci += 1
        def ef(a0, a1, a2, ci_):
            E("FMUL", R_T0, a0, a0); E("FMUL", R_T0, R_T0, R_T0); E("FMUL", R_W0, R_T0, a0)
            E("FMUL", R_T0, a1, a1); E("FMUL", R_T0, R_T0, R_T0); E("FMUL", R_W1, R_T0, a1)
            E("FMUL", R_T0, a2, a2); E("FMUL", R_T0, R_T0, R_T0); E("FMUL", R_W2, R_T0, a2)
            E("FMUL", R_T0, ci_, R_W1); ci_ += 1; E("FADD", R_S0, R_W0, R_T0); E("FMUL", R_T0, ci_, R_W2); ci_ += 1; E("FADD", R_S0, R_S0, R_T0); E("FADD", R_S0, R_S0, ci_); ci_ += 1
            E("FMUL", R_T0, ci_, R_W0); ci_ += 1; E("FADD", R_S1, R_W1, R_T0); E("FMUL", R_T0, ci_, R_W2); ci_ += 1; E("FADD", R_S1, R_S1, R_T0); E("FADD", R_S1, R_S1, ci_); ci_ += 1
            E("FMUL", R_T0, ci_, R_W0); ci_ += 1; E("FADD", R_S2, R_W2, R_T0); E("FMUL", R_T0, ci_, R_W1); ci_ += 1; E("FADD", R_S2, R_S2, R_T0); E("FADD", R_S2, R_S2, ci_); ci_ += 1
            return ci_
        ci = ef(src_r, R_S1, R_S2, ci); ci = ef(R_S0, R_S1, R_S2, ci)
        for _ in range(ROUNDS):
            E("FMUL", R_T0, R_S0, R_S0); E("FMUL", R_T0, R_T0, R_T0); E("FMUL", R_W0, R_T0, R_S0)
            E("FMUL", R_T0, ci, R_S1); ci += 1; E("FADD", R_S0, R_W0, R_T0)
            E("FMUL", R_T0, ci, R_S2); ci += 1; E("FADD", R_S0, R_S0, R_T0); E("FADD", R_S0, R_S0, ci); ci += 1
            E("FMUL", R_T0, ci, R_W0); ci += 1; E("FADD", R_S1, R_S1, R_T0)
            E("FMUL", R_T0, ci, R_W0); ci += 1; E("FADD", R_S2, R_S2, R_T0)
        for _ in range(3): ci = ef(R_S0, R_S1, R_S2, ci)
        E("FMUL", R_T0, R_S0, R_S0); E("FMUL", R_T0, R_T0, R_T0); E("FMUL", R_W0, R_T0, R_S0)
        E("FMUL", R_T0, R_S1, R_S1); E("FMUL", R_T0, R_T0, R_T0); E("FMUL", R_W1, R_T0, R_S1)
        E("FMUL", R_T0, R_S2, R_S2); E("FMUL", R_T0, R_T0, R_T0); E("FMUL", R_W2, R_T0, R_S2)
        E("FMUL", R_T0, ci, R_W1); ci += 1; E("FADD", R_T0, R_W0, R_T0); E("FADD", dst_r, R_T0, R_W2)
        assert ci == 328 and len(code) - s0_l == 806

    def emit_step_mode(src_r, dst_r):
        if reduced_width:
            LL(R_TMP8, LIT_BASE_OFFSET); E("FADD", R_TMP7, src_r, R_TMP8); emit_step(R_TMP7, dst_r)
            LL(R_TMP8, LIT_INV_OUT); E("FMUL", dst_r, dst_r, R_TMP8); LL(R_TMP8, LIT_REDUCED_MASK); E("AND", dst_r, dst_r, R_TMP8)
        else:
            emit_step(src_r, dst_r)

    # --- Phase 0 ---
    sec["p0_s"] = len(code)
    E("MOVI", R_ZERO, 0); E("MOVI", R_ONE, 1); E("MOVI", R_TMP0, MEM_STEP_CONST)
    for k in range(328):
        E("LOAD", k, R_TMP0)
        if k < 327: E("ADDI", R_TMP0, R_TMP0, 1)
    for rg, li in ((R_DELTA, LIT_DELTA), (R_REM, LIT_B_BLOCKS), (R_FH3, LIT_H3_LIMIT), (R_MCAP_W, LIT_MCAP_W),
                   (R_MASK146, LIT_MASK146), (R_MASK110, LIT_MASK110), (R_MASK51, LIT_MASK51), (R_MASK32, LIT_MASK32),
                   (R_P, LIT_P), (R_MASK255, LIT_MASK255)):
        LL(rg, li)
    E("MOVI", R_DP_W, 0); E("MOVI", R_DP_SH, 0); SW(WORK_N_CKPT, R_ZERO)
    E("MOVI", R_TMP0, MEM_TABLE_BASE); LL(R_TMP1, LIT_ZERO_WORDS)
    L("zl"); E("BZ", R_TMP1, "zd"); E("STORE", R_TMP0, R_ZERO); E("ADDI", R_TMP0, R_TMP0, 1); E("SUBI", R_TMP1, R_TMP1, 1); E("JMP", "zl"); L("zd")
    E("MOVI", R_TMP1, 128); L("sx0"); E("BZ", R_TMP1, "ab"); E("SUBI", R_TMP1, R_TMP1, 1); E("RAND256", R_CUR)
    if reduced_width:
        LL(R_TMP2, LIT_REDUCED_MASK); E("AND", R_CUR, R_CUR, R_TMP2)
    else:
        E("AND", R_CUR, R_CUR, R_MASK255); E("CMPLT", R_RF, R_CUR, R_P); E("BZ", R_RF, "sx0")
    SW(WORK_X0, R_CUR)
    sec["p0_e"] = len(code)

    # --- Phase 1: Singer (31, 6, 1) unrolled 31-step walk with two 3-way AND filters ---
    sec["w_s"] = len(code); L("wl")
    ds_map = {pos: idx for idx, pos in enumerate(ds_set)}
    cur_r = R_CUR
    for step_i in range(ds_v):
        if step_i in ds_map:
            slot_idx = ds_map[step_i]
            g_id = slot_idx // 3; s_in_g = slot_idx % 3; dst_r = R_CAP[s_in_g]
            emit_step_mode(cur_r, dst_r); cur_r = dst_r
            if s_in_g == 1:
                E("AND", R_RA, R_CAP[0], R_CAP[1])
            elif s_in_g == 2:
                E("AND", R_RA, R_RA, R_CAP[2])
                E("CMPLT", R_RF, R_RA, R_DELTA); E("BZ", R_RF, f"gd{g_id}")
                E("MOVI", R_G_BASE, g_id * 3); E("CALL", R_LINK_3W, "h3w")
                L(f"gd{g_id}")
        else:
            emit_step_mode(cur_r, R_CUR); cur_r = R_CUR
    assert cur_r == R_CUR
    E("SUBI", R_REM, R_REM, 1); E("BNZ", R_REM, "wl"); E("JMP", "ab")
    sec["w_e"] = len(code)

    # --- Dual in-place STEP subroutines ---
    sec["st_s"] = len(code)
    L("stsub0"); emit_step_mode(R_P1, R_P1); E("RET", R_LINK_STEP)
    L("stsub1"); emit_step_mode(R_P2, R_P2); E("RET", R_LINK_STEP)
    sec["st_e"] = len(code)

    # --- 3-way hit handler h3w ---
    sec["h3_s"] = len(code); L("h3w")
    for s in range(3):
        E("CMPLT", R_RF, R_CAP[s], R_DELTA); E("BZ", R_RF, f"h3n{s}")
        E("ADDI", R_TMP0, R_G_BASE, MEM_LIT_BASE + LIT_OFF0 + s); E("LOAD", R_CUR_SLOT, R_TMP0)
        E("ADD", R_CUR_X, R_CAP[s], R_ZERO); E("CALL", R_LINK_DP, "dph"); L(f"h3n{s}")
    E("SUBI", R_FH3, R_FH3, 1); E("BZ", R_FH3, "ab"); E("RET", R_LINK_3W)
    sec["h3_e"] = len(code)

    # --- Phase 2: Hybrid 51-bit tag (5 per 256-bit word) + C=5 full checkpoint handler ---
    # Zero division! Each word w in 0..n_ckpt-1 holds 5 tags at bit shifts 0, 51, 102, 153, 204,
    # and slot 0 (shift==0) of word w is stored as full checkpoint CKPT[w]!
    sec["dp_s"] = len(code); L("dph")
    LL(R_TMP0, LIT_B_BLOCKS); E("SUB", R_TMP0, R_TMP0, R_REM)
    E("SHLI", R_TMP1, R_TMP0, 5); E("SUB", R_TMP1, R_TMP1, R_TMP0)  # q * 31
    E("ADDI", R_TMP3, R_G_BASE, MEM_LIT_BASE + LIT_OFF0 + 2); E("LOAD", R_TMP3, R_TMP3)
    E("ADD", R_TMP3, R_TMP1, R_TMP3); SW(WORK_E_T, R_TMP3)
    E("ADD", R_TMP1, R_TMP1, R_CUR_SLOT)  # R_TMP1 = t_cur
    E("AND", R_TMP6, R_CUR_X, R_MASK51)   # R_TMP6 = 51-bit tag
    # Scan full words w = 0 .. R_DP_W - 1 (all 5 slots per word!)
    E("MOVI", R_TMP2, 0)  # w = 0
    L("dsw"); E("CMPLT", R_RF, R_TMP2, R_DP_W); E("BZ", R_RF, "dsp")
    E("ADDI", R_TMP3, R_TMP2, MEM_TABLE_BASE); E("LOAD", R_TMP4, R_TMP3)
    for slot in range(5):
        E("AND", R_TMP5, R_TMP4, R_MASK51); E("CMPEQ", R_RF, R_TMP5, R_TMP6); E("BNZ", R_RF, "p3")
        if slot < 4: E("SHRI", R_TMP4, R_TMP4, 51)
    E("ADDI", R_TMP2, R_TMP2, 1); E("JMP", "dsw")
    # Scan partial last word R_DP_W (slots with shift < R_DP_SH)
    L("dsp"); E("BZ", R_DP_SH, "dnf")
    E("ADDI", R_TMP3, R_DP_W, MEM_TABLE_BASE); E("LOAD", R_TMP4, R_TMP3)
    E("MOVI", R_TMP7, 0)  # cur_sh = 0
    L("dspl"); E("CMPLT", R_RF, R_TMP7, R_DP_SH); E("BZ", R_RF, "dnf")
    E("AND", R_TMP5, R_TMP4, R_MASK51); E("CMPEQ", R_RF, R_TMP5, R_TMP6); E("BNZ", R_RF, "p3")
    E("SHRI", R_TMP4, R_TMP4, 51); E("ADDI", R_TMP7, R_TMP7, 51); E("JMP", "dspl")
    # Insert new DP at (R_DP_W, R_DP_SH)
    L("dnf"); E("CMPEQ", R_RF, R_DP_W, R_MCAP_W); E("BNZ", R_RF, "ab")
    E("ADDI", R_TMP3, R_DP_W, MEM_TABLE_BASE); E("LOAD", R_TMP4, R_TMP3)
    E("SHL", R_TMP7, R_TMP6, R_DP_SH); E("OR", R_TMP4, R_TMP4, R_TMP7); E("STORE", R_TMP3, R_TMP4)
    # If R_DP_SH == 0: store full checkpoint at CKPT[R_DP_W] and increment WORK_N_CKPT
    E("BNZ", R_DP_SH, "dadv")
    LL(R_TMP4, LIT_CKPT_LO_BASE); E("ADD", R_TMP4, R_TMP4, R_DP_W)
    E("AND", R_TMP7, R_TMP1, R_MASK110); E("SHLI", R_TMP7, R_TMP7, 146); E("OR", R_TMP7, R_TMP7, R_CUR_X)
    E("STORE", R_TMP4, R_TMP7)
    E("SHRI", R_TMP7, R_TMP1, 110)
    E("SHRI", R_TMP4, R_DP_W, 3); LL(R_TMP8, LIT_CKPT_HI_BASE); E("ADD", R_TMP4, R_TMP4, R_TMP8); E("LOAD", R_TMP8, R_TMP4)
    E("MOVI", R_TMP5, 7); E("AND", R_TMP5, R_DP_W, R_TMP5); E("SHLI", R_TMP5, R_TMP5, 5)
    E("SHL", R_TMP7, R_TMP7, R_TMP5); E("OR", R_TMP8, R_TMP8, R_TMP7); E("STORE", R_TMP4, R_TMP8)
    E("ADDI", R_TMP8, R_DP_W, 1); SW(WORK_N_CKPT, R_TMP8)
    # Advance (R_DP_W, R_DP_SH): sh += 51; if sh == 255: sh = 0; w += 1
    L("dadv"); E("ADDI", R_DP_SH, R_DP_SH, 51); E("MOVI", R_TMP5, 255); E("CMPEQ", R_RF, R_DP_SH, R_TMP5); E("BZ", R_RF, "dret")
    E("MOVI", R_DP_SH, 0); E("ADDI", R_DP_W, R_DP_W, 1)
    L("dret"); E("RET", R_LINK_DP)
    sec["dp_e"] = len(code)

    # --- Checkpoint unpack subroutine: R_TMP0 = c_p1 (0 -> (x_0, 0); k >= 1 -> CKPT[k - 1]) ---
    sec["rec_s"] = len(code)
    L("unpk")
    E("BNZ", R_TMP0, "unpk_r")
    LW(R_TMP1, WORK_X0); E("MOVI", R_TMP2, 0); E("RET", R_LINK_UNPK)
    L("unpk_r")
    E("SUBI", R_TMP3, R_TMP0, 1)
    LL(R_TMP4, LIT_CKPT_LO_BASE); E("ADD", R_TMP4, R_TMP4, R_TMP3); E("LOAD", R_TMP5, R_TMP4)
    E("AND", R_TMP1, R_TMP5, R_MASK146); E("SHRI", R_TMP2, R_TMP5, 146)
    E("SHRI", R_TMP4, R_TMP3, 3); LL(R_TMP5, LIT_CKPT_HI_BASE); E("ADD", R_TMP4, R_TMP4, R_TMP5); E("LOAD", R_TMP5, R_TMP4)
    E("MOVI", R_TMP6, 7); E("AND", R_TMP6, R_TMP3, R_TMP6); E("SHLI", R_TMP6, R_TMP6, 5)
    E("SHR", R_TMP5, R_TMP5, R_TMP6); E("AND", R_TMP5, R_TMP5, R_MASK32); E("SHLI", R_TMP5, R_TMP5, 110)
    E("OR", R_TMP2, R_TMP2, R_TMP5); E("RET", R_LINK_UNPK)

    # --- Phase 3: Exact Hybrid Tag Verification + Disjoint-Interval Tail Search + Lockstep Recovery ---
    # Entry from dph: R_TMP2 = matched word index w (so checkpoint c1 = w, c1_p1 = w + 1!), R_TMP1 = t_2, R_CUR_X = x_{t_2}
    L("p3")
    E("ADD", R_T2, R_TMP1, R_ZERO); SW(WORK_XT2, R_CUR_X)
    # Unified budget cap: R_REM = min(B - e_T, RCAP)
    LL(R_TMP0, LIT_B); LW(R_TMP3, WORK_E_T); E("CMPLT", R_RF, R_TMP0, R_TMP3); E("BNZ", R_RF, "ab")
    E("SUB", R_REM, R_TMP0, R_TMP3); LL(R_TMP0, LIT_RCAP); E("CMPLT", R_RF, R_TMP0, R_REM); E("BZ", R_RF, "rco")
    E("ADD", R_REM, R_TMP0, R_ZERO); L("rco")

    # Step 3.1: Verify full x_{t_1} == x_{t_2} and recover exact t_1 from CKPT[w], capped at RS31_CAP (<= R_REM)
    E("ADDI", R_TMP0, R_TMP2, 1)  # c1_p1 = w + 1
    E("ADD", R_U_HI, R_TMP0, R_ZERO)
    E("CALL", R_LINK_UNPK, "unpk")  # R_TMP1 = x[c1], R_TMP2 = t[c1]
    E("ADD", R_P1, R_TMP1, R_ZERO); SW(WORK_T1, R_TMP2)
    SW(WORK_REM_SAV, R_REM)
    LL(R_TMP3, LIT_RS31_CAP); E("CMPLT", R_RF, R_TMP3, R_REM); E("BZ", R_RF, "s31_c")
    E("ADD", R_REM, R_TMP3, R_ZERO); L("s31_c")
    SW(WORK_S31_ST, R_REM)
    LW(R_U_LO, WORK_XT2)
    E("CMPEQ", R_RF, R_P1, R_U_LO); E("BNZ", R_RF, "s31_ok")
    L("s31_l")
    E("BZ", R_REM, "ab"); E("SUBI", R_REM, R_REM, 1)
    E("CALL", R_LINK_STEP, "stsub0")
    E("CMPEQ", R_RF, R_P1, R_U_LO); E("BZ", R_RF, "s31_l")
    L("s31_ok")
    # dt = WORK_S31_ST - R_REM; restore R_REM = WORK_REM_SAV - dt; t_1 = t[c1] + dt
    LW(R_TMP3, WORK_S31_ST); E("SUB", R_TMP3, R_TMP3, R_REM)
    LW(R_TMP5, WORK_REM_SAV); E("SUB", R_REM, R_TMP5, R_TMP3)
    LW(R_TMP4, WORK_T1); E("ADD", R_TMP4, R_TMP4, R_TMP3)  # R_TMP4 = t_1
    E("CMPLT", R_RF, R_TMP4, R_T2); E("BZ", R_RF, "ab")
    E("SUB", R_L_CYC, R_T2, R_TMP4); SW(WORK_T1, R_TMP4)
    # If t[c1] == t_1, start u_hi = c1_p1 - 1; else keep u_hi = c1_p1
    E("ADD", R_TMP0, R_U_HI, R_ZERO); E("CALL", R_LINK_UNPK, "unpk")
    LW(R_TMP4, WORK_T1)
    E("CMPLT", R_RF, R_TMP2, R_TMP4); E("BNZ", R_RF, "s32_init")
    E("SUBI", R_U_HI, R_U_HI, 1)

    # Step 3.2: Disjoint-interval search for largest u* <= u_hi with x_{t[u*] + L} != x[u*]
    L("s32_init")
    LW(R_V_IDX, WORK_N_CKPT)  # max stored checkpoint c_p1 (0 if none, else n_ckpt_stored)
    L("s32_out")
    E("ADD", R_TMP0, R_U_HI, R_ZERO); E("CALL", R_LINK_UNPK, "unpk")
    E("ADD", R_TMP7, R_TMP2, R_L_CYC)  # T_hi = t[u_hi] + L
    L("s32_fv")
    E("ADD", R_TMP0, R_V_IDX, R_ZERO); E("CALL", R_LINK_UNPK, "unpk")
    E("CMPLT", R_RF, R_TMP7, R_TMP2); E("BZ", R_RF, "s32_fvd")
    E("SUBI", R_V_IDX, R_V_IDX, 1); E("JMP", "s32_fv")
    L("s32_fvd")
    E("ADD", R_P2, R_TMP1, R_ZERO); SW(WORK_CUR_T, R_TMP2)
    E("ADD", R_TMP8, R_TMP2, R_ZERO)  # t[v]
    E("ADD", R_U_LO, R_U_HI, R_ZERO)
    L("s32_ful")
    E("BZ", R_U_LO, "s32_fuld")
    E("SUBI", R_TMP0, R_U_LO, 1); E("CALL", R_LINK_UNPK, "unpk")
    E("ADD", R_TMP2, R_TMP2, R_L_CYC)
    E("CMPLT", R_RF, R_TMP2, R_TMP8); E("BNZ", R_RF, "s32_fuld")
    E("SUBI", R_U_LO, R_U_LO, 1); E("JMP", "s32_ful")
    L("s32_fuld")
    E("MOVI", R_HAS_MISS, 0)
    E("ADD", R_TMP0, R_U_LO, R_ZERO)
    L("s32_u")
    E("CALL", R_LINK_UNPK, "unpk")  # R_TMP1 = x[u], R_TMP2 = t[u]
    E("ADD", R_TMP7, R_TMP2, R_L_CYC)
    LW(R_TMP8, WORK_CUR_T)
    E("SUB", R_TMP4, R_TMP7, R_TMP8)
    E("BZ", R_TMP4, "s32_chk")
    E("CMPLT", R_RF, R_REM, R_TMP4); E("BNZ", R_RF, "ab"); E("SUB", R_REM, R_REM, R_TMP4)
    SW(WORK_CUR_T, R_TMP7)
    L("s32_wl")
    E("CALL", R_LINK_STEP, "stsub1"); E("SUBI", R_TMP4, R_TMP4, 1); E("BNZ", R_TMP4, "s32_wl")
    L("s32_chk")
    E("CMPEQ", R_RF, R_P2, R_TMP1); E("BNZ", R_RF, "s32_nu")
    E("MOVI", R_HAS_MISS, 1); SW(WORK_MISS_U, R_TMP0); SW(WORK_MISS_P2, R_P2)
    L("s32_nu")
    E("CMPEQ", R_RF, R_TMP0, R_U_HI); E("BNZ", R_RF, "s32_ud")
    E("ADDI", R_TMP0, R_TMP0, 1); E("JMP", "s32_u")
    L("s32_ud")
    E("BNZ", R_HAS_MISS, "s33_ls")
    E("BZ", R_U_LO, "ab")
    E("SUBI", R_U_HI, R_U_LO, 1); E("JMP", "s32_out")

    # Step 3.3: Lockstep (p1 = x[u*], p2 = x_{t[u*] + L}), capped at RS33_CAP (<= R_REM)
    L("s33_ls")
    LW(R_TMP0, WORK_MISS_U); E("CALL", R_LINK_UNPK, "unpk")
    E("ADD", R_P1, R_TMP1, R_ZERO); LW(R_P2, WORK_MISS_P2)
    E("CMPEQ", R_RF, R_P1, R_P2); E("BNZ", R_RF, "ab")
    LL(R_TMP3, LIT_RS33_CAP); E("CMPLT", R_RF, R_TMP3, R_REM); E("BZ", R_RF, "s33_c")
    E("ADD", R_REM, R_TMP3, R_ZERO); L("s33_c")
    E("SHRI", R_REM, R_REM, 1)
    L("lsl"); E("BZ", R_REM, "ab"); E("SUBI", R_REM, R_REM, 1)
    E("ADD", R_PR1, R_P1, R_ZERO); E("CALL", R_LINK_STEP, "stsub0")
    E("ADD", R_PR2, R_P2, R_ZERO); E("CALL", R_LINK_STEP, "stsub1")
    E("CMPEQ", R_RF, R_P1, R_P2); E("BZ", R_RF, "lsl")
    E("CMPEQ", R_RF, R_PR1, R_PR2); E("BNZ", R_RF, "ab")
    if reduced_width:
        LL(R_TMP2, LIT_BASE_OFFSET); E("FADD", R_PR1, R_PR1, R_TMP2); E("FADD", R_PR2, R_PR2, R_TMP2)
    SW(WORK_PREV1, R_PR1); SW(WORK_PREV2, R_PR2)
    E("ADD", R_TMP0, R_PR1, R_ZERO); E("CALL", R_LINK_3W, "rphi")
    SW(WORK_OUT_NK1, R_TMP1); SW(WORK_OUT_RHO1, R_TMP2)
    LW(R_TMP0, WORK_PREV2); E("CALL", R_LINK_3W, "rphi")
    SW(WORK_OUT_NK2, R_TMP1); SW(WORK_OUT_RHO2, R_TMP2)
    LW(R_TMP3, WORK_OUT_NK1); LW(R_TMP4, WORK_OUT_RHO1)
    E("CMPEQ", R_RF, R_TMP3, R_TMP1); E("BZ", R_RF, "vd"); E("CMPEQ", R_RF, R_TMP4, R_TMP2); E("BNZ", R_RF, "ab")
    L("vd"); E("ADD", R_S0, R_TMP3, R_ZERO); E("ADD", R_S1, R_TMP4, R_ZERO); E("CALL", R_LINK_3W, "refd"); E("ADD", R_P1, R_S0, R_ZERO)
    LW(R_S0, WORK_OUT_NK2); LW(R_S1, WORK_OUT_RHO2); E("CALL", R_LINK_3W, "refd")
    if reduced_width:
        LL(R_TMP2, LIT_REDUCED_MASK); E("AND", R_P1, R_P1, R_TMP2); E("AND", R_S0, R_S0, R_TMP2)
    E("CMPEQ", R_RF, R_P1, R_S0); E("BZ", R_RF, "ab"); E("HALT", R_ONE); L("ab"); E("HALT", R_ZERO)
    sec["rec_e"] = len(code)

    # --- Cold subroutines ---
    sec["cs_s"] = len(code); L("rphi")
    LL(R_TMP3, LIT_INV_C); E("FMUL", R_TMP1, R_TMP0, R_TMP3); LL(R_TMP3, LIT_P2_0); E("FSUB", R_TMP1, R_TMP1, R_TMP3); LL(R_TMP3, LIT_INV_Q20); E("FMUL", R_TMP1, R_TMP1, R_TMP3)
    LL(R_TMP2, LIT_D_INV5); E("CALL", R_LINK_DP, "pow"); E("ADD", R_TMP5, R_TMP3, R_ZERO); LL(R_TMP4, LIT_RATIO_12); E("FMUL", R_TMP4, R_TMP4, R_TMP5)
    LL(R_TMP6, LIT_Z0_FIX); E("MOVI", R_TMP0, MEM_ORCHARD_RC + 3); E("LOAD", R_TMP7, R_TMP0); E("FSUB", R_TMP6, R_TMP6, R_TMP7)
    E("MOVI", R_TMP0, MEM_ORCHARD_RC + 4); E("LOAD", R_TMP7, R_TMP0); E("FSUB", R_TMP4, R_TMP4, R_TMP7)
    E("MOVI", R_TMP0, MEM_ORCHARD_RC + 5); E("LOAD", R_TMP7, R_TMP0); E("FSUB", R_TMP5, R_TMP5, R_TMP7)
    LL(R_TMP7, LIT_MINV_00); E("FMUL", R_TMP8, R_TMP7, R_TMP6); LL(R_TMP7, LIT_MINV_01); E("FMUL", R_TMP0, R_TMP7, R_TMP4); E("FADD", R_TMP8, R_TMP8, R_TMP0); LL(R_TMP7, LIT_MINV_02); E("FMUL", R_TMP0, R_TMP7, R_TMP5); E("FADD", R_TMP8, R_TMP8, R_TMP0)
    LL(R_TMP7, LIT_MINV_10); E("FMUL", R_S0, R_TMP7, R_TMP6); LL(R_TMP7, LIT_MINV_11); E("FMUL", R_TMP0, R_TMP7, R_TMP4); E("FADD", R_S0, R_S0, R_TMP0); LL(R_TMP7, LIT_MINV_12); E("FMUL", R_TMP0, R_TMP7, R_TMP5); E("FADD", R_S0, R_S0, R_TMP0)
    E("ADD", R_TMP1, R_TMP8, R_ZERO); LL(R_TMP2, LIT_D_INV5); E("CALL", R_LINK_DP, "pow"); E("MOVI", R_TMP0, MEM_ORCHARD_RC); E("LOAD", R_TMP7, R_TMP0); E("FSUB", R_TMP8, R_TMP3, R_TMP7)
    E("ADD", R_TMP1, R_S0, R_ZERO); LL(R_TMP2, LIT_D_INV5); E("CALL", R_LINK_DP, "pow"); E("MOVI", R_TMP0, MEM_ORCHARD_RC + 1); E("LOAD", R_TMP7, R_TMP0); E("FSUB", R_TMP2, R_TMP3, R_TMP7)
    E("ADD", R_TMP1, R_TMP8, R_ZERO); E("RET", R_LINK_3W)

    L("pow"); E("MOVI", R_TMP3, 1)
    L("pl"); E("BZ", R_TMP2, "pd"); E("AND", R_RF, R_TMP2, R_ONE); E("BZ", R_RF, "ps"); E("FMUL", R_TMP3, R_TMP3, R_TMP1)
    L("ps"); E("FMUL", R_TMP1, R_TMP1, R_TMP1); E("SHRI", R_TMP2, R_TMP2, 1); E("JMP", "pl"); L("pd"); E("RET", R_LINK_DP)

    L("refd"); LL(R_S2, LIT_CAP_IV); E("MOVI", R_TMP6, 0); E("MOVI", R_TMP7, MEM_ORCHARD_RC)
    L("rl"); E("MOVI", R_TMP8, 64); E("CMPLT", R_RF, R_TMP6, R_TMP8); E("BZ", R_RF, "rd")
    E("LOAD", R_T0, R_TMP7); E("FADD", R_S0, R_S0, R_T0); E("ADDI", R_TMP7, R_TMP7, 1)
    E("LOAD", R_T0, R_TMP7); E("FADD", R_S1, R_S1, R_T0); E("ADDI", R_TMP7, R_TMP7, 1)
    E("LOAD", R_T0, R_TMP7); E("FADD", R_S2, R_S2, R_T0); E("ADDI", R_TMP7, R_TMP7, 1)
    E("FMUL", R_T0, R_S0, R_S0); E("FMUL", R_T0, R_T0, R_T0); E("FMUL", R_S0, R_T0, R_S0)
    E("MOVI", R_TMP8, 4); E("CMPLT", R_RF, R_TMP6, R_TMP8); E("BNZ", R_RF, "rfs")
    E("MOVI", R_TMP8, 60); E("CMPLT", R_RF, R_TMP6, R_TMP8); E("BNZ", R_RF, "rmd")
    L("rfs"); E("FMUL", R_T0, R_S1, R_S1); E("FMUL", R_T0, R_T0, R_T0); E("FMUL", R_S1, R_T0, R_S1)
    E("FMUL", R_T0, R_S2, R_S2); E("FMUL", R_T0, R_T0, R_T0); E("FMUL", R_S2, R_T0, R_S2)
    L("rmd"); E("MOVI", R_TMP8, MEM_ORCHARD_MDS)
    for out_r in (R_W0, R_W1, R_W2):
        E("LOAD", R_T0, R_TMP8); E("FMUL", out_r, R_T0, R_S0); E("ADDI", R_TMP8, R_TMP8, 1)
        E("LOAD", R_T0, R_TMP8); E("FMUL", R_T0, R_T0, R_S1); E("FADD", out_r, out_r, R_T0); E("ADDI", R_TMP8, R_TMP8, 1)
        E("LOAD", R_T0, R_TMP8); E("FMUL", R_T0, R_T0, R_S2); E("FADD", out_r, out_r, R_T0); E("ADDI", R_TMP8, R_TMP8, 1)
    E("ADD", R_S0, R_W0, R_ZERO); E("ADD", R_S1, R_W1, R_ZERO); E("ADD", R_S2, R_W2, R_ZERO)
    E("ADDI", R_TMP6, R_TMP6, 1); E("JMP", "rl"); L("rd"); E("RET", R_LINK_3W); sec["cs_e"] = len(code)

    resolved = [(op, labels[a] if op == "JMP" else a, labels[b] if op in ("BZ", "BNZ", "CALL") else b, c) for op, a, b, c in code]
    for op, a, b, c in resolved:
        if op == "JMP": assert 0 <= a < (1 << 27) and b == 0 and c == 0
        elif op in ("BZ", "BNZ", "CALL"): assert 0 <= a < 512 and 0 <= b < (1 << 18) and c == 0
        elif op == "MOVI": assert 0 <= a < 512 and 0 <= b < (1 << 18) and c == 0
        else: assert 0 <= a < 512 and 0 <= b < 512 and 0 <= c < 512
    stats = {
        "n_instructions": len(resolved), "code_bytes": len(resolved) * 4, "reg_bytes": N_REGS * 32,
        "const_bytes": (201 + 40) * 32, "work_bytes": 16 * 32, "table_words": tw, "table_bytes": tw * 32,
        "n_ckpt": n_ckpt, "mcap": n_ckpt * CKPT_C, "hi_words": hi_w,
        "total_bytes": len(resolved) * 4 + (N_REGS + 201 + 40 + 16 + tw) * 32,
        "sections": {k[:-2]: sec[k[:-2] + "_e"] - sec[k] for k in sec if k.endswith("_s")},
    }
    return resolved, labels, stats


def run_vm(code, mem_init, rand_words, max_ops=5_000_000):
    regs = [0] * N_REGS; mem = list(mem_init); pc = 0; ops = 0; ri = 0
    while True:
        assert ops < max_ops, f"Exceeded max_ops={max_ops} at pc={pc}"
        op, a, b, c = code[pc]; ops += 1; pc += 1
        if op == "FMUL": regs[a] = (regs[b] * regs[c]) % P
        elif op == "FADD": regs[a] = (regs[b] + regs[c]) % P
        elif op == "FSUB": regs[a] = (regs[b] - regs[c]) % P
        elif op == "LOAD": regs[a] = mem[regs[b]]
        elif op == "STORE": mem[regs[a]] = regs[b]
        elif op == "ADD": regs[a] = (regs[b] + regs[c]) & MASK256
        elif op == "SUB": regs[a] = (regs[b] - regs[c]) & MASK256
        elif op == "ADDI": regs[a] = (regs[b] + c) & MASK256
        elif op == "SUBI": regs[a] = (regs[b] - c) & MASK256
        elif op == "MOVI": regs[a] = b
        elif op == "AND": regs[a] = regs[b] & regs[c]
        elif op == "OR": regs[a] = regs[b] | regs[c]
        elif op == "SHLI": regs[a] = (regs[b] << c) & MASK256
        elif op == "SHRI": regs[a] = regs[b] >> c
        elif op == "SHL": regs[a] = (regs[b] << (regs[c] & 255)) & MASK256
        elif op == "SHR": regs[a] = regs[b] >> (regs[c] & 255)
        elif op == "CMPLT": regs[a] = 1 if regs[b] < regs[c] else 0
        elif op == "CMPEQ": regs[a] = 1 if regs[b] == regs[c] else 0
        elif op == "BZ":
            if regs[a] == 0: pc = b
        elif op == "BNZ":
            if regs[a] != 0: pc = b
        elif op == "JMP": pc = a
        elif op == "CALL": regs[a] = pc; pc = b
        elif op == "RET": pc = regs[a]
        elif op == "RAND256": regs[a] = rand_words[ri]; ri += 1
        elif op == "HALT":
            st = regs[a]
            return st, ops, ((mem[WORK_OUT_NK1], mem[WORK_OUT_RHO1], mem[WORK_OUT_NK2], mem[WORK_OUT_RHO2]) if st == 1 else None), mem


def worst_case_ledger(n_ckpt, B, rcap, r_s31_cap, r_s33_cap, H3_cap, prep_ops=PREP_OPS, reduced_width=False, ds_v=DS_V):
    assert B % ds_v == 0
    B_blocks = B // ds_v
    mcap = n_ckpt * CKPT_C
    step_ops = 814 if reduced_width else 806
    # Per 31-step block: 31*step_ops + 8 (two 3-way ANDs) + 2 (SUBI + BNZ)
    walk_base = B_blocks * (ds_v * step_ops + 10)
    # Phase 3 exact per-eval excess above w_T = step_ops + 10/31:
    # Step 3.1 (e_31 <= r_s31_cap): 812 (or 820 rw) < w_T + 6 -> +2 above 4
    # Step 3.2 (e_32):              810 (or 818 rw) < w_T + 4 -> +0 above 4
    # Step 3.3 (e_33 <= r_s33_cap): 811 (or 819 rw) < w_T + 5 -> +1 above 4
    # Total excess over w_T * (e_31 + e_32 + e_33) <= 4*rcap + 2*r_s31_cap + 1*r_s33_cap!
    rec_extra = 4 * rcap + 2 * r_s31_cap + r_s33_cap
    # Each 3-way hit executes: 2 (MOVI + CALL) + 9 (3*(CMPLT+BZ) + SUBI + BZ + RET) = 11 non-DP ops!
    hit_ops = 11 * (H3_cap + 1)
    # Real DP calls (<= mcap + 1): scanning n_ckpt words at 25 ops/word (5 slots/word = 5 ops/tag!) + 100 fixed
    dp_ops = (mcap + 1) * (25 * n_ckpt + 120)
    tw, _ = table_words_for(n_ckpt)
    rec_ckpt_ops = (n_ckpt + 2) * 200
    fixed_ops = 2000 + 5 * tw + 2000 + 25000 + rec_ckpt_ops
    total = walk_base + rec_extra + hit_ops + dp_ops + fixed_ops + prep_ops
    return {"walk_base": walk_base, "rec_extra": rec_extra, "hit_ops": hit_ops,
            "dp_ops": dp_ops, "fixed_ops": fixed_ops, "prep_ops": prep_ops, "total": total}


def fx_exp_neg_ub(wm, x_q):
    term = denom = Q256
    for k in range(1, 17):
        term = wm.floordiv(wm.mul(term, x_q), k * Q256)
        denom = wm.add(denom, term)
    return wm.ceildiv(wm.shl(Q256, 256), denom)


def fx_exp_pos_ub(wm, x_q):
    assert x_q < (Q256 >> 1)
    s = term = Q256
    for k in range(1, 9):
        term = wm.ceildiv(wm.mul(term, x_q), k * Q256)
        s = wm.add(s, term)
    return wm.add(s, wm.ceildiv(wm.mul(term, x_q), 8 * Q256))


def fx_ln_lb_gt1(wm, a, b):
    u_lo = wm.floordiv(wm.shl(wm.sub(a, b), 256), b)
    u_hi = wm.ceildiv(wm.shl(wm.sub(a, b), 256), b)
    assert u_hi < (Q256 >> 2)
    pos = u_lo; neg = 0; p_lo = u_lo; p_hi = u_hi
    for k in range(2, 11):
        p_lo = wm.floordiv(wm.mul(p_lo, u_lo), Q256)
        p_hi = wm.ceildiv(wm.mul(p_hi, u_hi), Q256)
        if k & 1: pos = wm.add(pos, wm.floordiv(p_lo, k))
        else: neg = wm.add(neg, wm.ceildiv(p_hi, k))
    return wm.sub(pos, neg)


def exact_and_prob_q256(wm, delta, k):
    dk = 1 << k; num0 = dk - 1; prob = 0; pref = Q256
    for bit in range(253, -1, -1):
        if (delta >> bit) & 1:
            prob = wm.add(prob, wm.ceildiv(wm.mul(pref, num0), dk))
            pref = wm.ceildiv(pref, dk)
        else:
            pref = wm.ceildiv(wm.mul(pref, num0), dk)
    return prob


def plan_r56(alpha_num=5, alpha_den=2):
    tab_t = 16
    wm = WordMeter()
    _, _, tmp_s = compile_program(1000, reduced_width=False)
    fixed_bytes = tmp_s["code_bytes"] + tmp_s["reg_bytes"] + tmp_s["const_bytes"] + tmp_s["work_bytes"]
    rem = MEM_LIMIT - fixed_bytes
    n_ckpt = int((rem // 32) / 2.125)
    while table_words_for(n_ckpt)[0] * 32 > rem: n_ckpt -= 1
    while table_words_for(n_ckpt + 1)[0] * 32 <= rem: n_ckpt += 1
    mcap = n_ckpt * CKPT_C
    _, _, stats = compile_program(n_ckpt, reduced_width=False)
    assert stats["total_bytes"] <= MEM_LIMIT

    m = mcap + 1; S_MU = 10**6
    lo_mu, hi_mu = int(0.85 * m * S_MU), m * S_MU - 1
    for _ in range(42):
        mid = (lo_mu + hi_mu + 1) // 2
        t1 = wm.mul(m, fx_ln_lb_gt1(wm, m * S_MU, mid))
        dq = wm.ceildiv(wm.shl(m * S_MU - mid, 256), S_MU)
        if t1 > dq and wm.sub(t1, dq) >= tab_t * Q256: lo_mu = mid
        else: hi_mu = mid - 1
    mu_s = lo_mu

    def q_pow(base_q, exp):
        r = Q256; b = base_q
        while exp:
            if exp & 1: r = wm.ceildiv(wm.mul(r, b), Q256)
            exp >>= 1
            if exp: b = wm.ceildiv(wm.mul(b, b), Q256)
        return r

    e_m1 = fx_exp_neg_ub(wm, Q256)
    e_ov_q = q_pow(e_m1, tab_t)
    ip = alpha_num // alpha_den; rem_n = alpha_num - ip * alpha_den
    e_a_mp_q = q_pow(e_m1, ip)
    if rem_n:
        e_a_mp_q = wm.ceildiv(wm.mul(e_a_mp_q, fx_exp_neg_ub(wm, wm.floordiv(wm.shl(rem_n, 256), alpha_den))), Q256)
    e_20 = q_pow(e_m1, 20)
    e_18 = q_pow(e_m1, 18)

    def eval_bound(Bv, c_num=100, c_den=100):
        n_tested = wm.mul(DS_K, wm.floordiv(Bv, DS_V))
        delta = wm.floordiv(wm.mul(mu_s, P), wm.mul(S_MU, n_tested))
        assert 1_000_050 < delta < (1 << 146)
        assert (Bv + 1) * delta < 360_000 * P
        pairs = (mcap * (mcap - 1)) // 2
        e_tag_ex = wm.ceildiv(wm.shl(wm.mul(pairs, wm.ceildiv(delta, 1 << 51)), 256), delta)
        n_blk = 2048; Lb = wm.ceildiv(Bv, n_blk); sc = 0
        for j in range(n_blk):
            a = j * Lb + 1
            if a > Bv: break
            cnt = min(Lb, Bv - a + 1)
            xq = wm.floordiv(wm.shl(wm.mul(c_num, wm.mul(a, a - 1)), 256), 2 * c_den * P)
            sc = wm.add(sc, wm.mul(cnt, fx_exp_neg_ub(wm, xq)))
        d_arc = delta - 1_000_000
        th_lo = wm.floordiv(wm.shl(d_arc, 256), P)
        th_hi = wm.ceildiv(wm.shl(d_arc, 256), P)
        th_hi2 = wm.ceildiv(wm.mul(th_hi, th_hi), Q256)
        p_st6_lo = wm.sub(wm.mul(6, th_lo), wm.mul(15, th_hi2))
        p_st6_hi = wm.mul(6, th_hi)
        p_st5_lo = wm.sub(wm.mul(5, th_lo), wm.mul(10, th_hi2))
        p_st5_hi = wm.mul(5, th_hi)
        u_hi_q = wm.ceildiv(wm.shl(wm.mul(c_num, 2 * Bv - 1), 256), 2 * c_den * P)
        def mgf_g(p_lo, p_hi, mult_steps):
            eu = fx_exp_pos_ub(wm, wm.mul(mult_steps, u_hi_q))
            den = wm.sub(Q256, wm.ceildiv(wm.mul(wm.sub(Q256, p_lo), eu), Q256))
            return wm.ceildiv(wm.shl(p_hi, 256), den)
        m_r0 = mgf_g(th_lo, th_hi, 2 * DS_V)
        m_b31 = q_pow(mgf_g(p_st5_lo, p_st5_hi, 2 * DS_V), CKPT_C - 1)
        m_a23 = q_pow(mgf_g(p_st5_lo, p_st5_hi, DS_V), 2 * CKPT_C)
        m_a1 = q_pow(mgf_g(p_st6_lo, p_st6_hi, 4 * DS_V), CKPT_C)
        e_const = fx_exp_pos_ub(wm, wm.mul(1300, u_hi_q))
        mgf = e_const
        for fac in (m_r0, m_b31, m_a23, m_a1):
            mgf = wm.ceildiv(wm.mul(mgf, fac), Q256)
        xb = wm.floordiv(wm.shl(wm.mul(c_num, wm.mul(Bv, Bv - 1)), 256), 2 * c_den * P)
        pt = wm.ceildiv(wm.mul(fx_exp_neg_ub(wm, xb), mgf), Q256)

        q0_mp = wm.ceildiv(alpha_num * P, alpha_den * d_arc)
        L0_mp = q0_mp * DS_V
        r_post_mp = 18 * L0_mp + DS_V
        r_post_p2 = wm.ceildiv(18 * DS_V * P, d_arc)
        r_post = max(r_post_mp, r_post_p2)

        K_a1 = wm.ceildiv(40 * Q256, p_st6_lo)
        A1_cap = DS_V * K_a1 + CKPT_C * DS_V
        K_b31 = wm.ceildiv(40 * Q256, p_st5_lo)
        B31_cap = DS_V * K_b31 + (CKPT_C - 1) * DS_V
        K_a23 = wm.ceildiv(40 * Q256, p_st5_lo)
        A2_cap = DS_V * K_a23 + CKPT_C * DS_V
        A3_cap = A2_cap

        r_s31_cap = max(B31_cap + A1_cap, L0_mp + A1_cap)
        r_s33_cap = 2 * A1_cap
        rcap = max(r_post_p2 + 2 * B31_cap + A2_cap + A3_cap + 4 * A1_cap, 20 * L0_mp + 4 * A1_cap)
        e_rcap_q = wm.mul(113, e_20)
        e_rpost_q = e_18

        e_c1 = wm.ceildiv(wm.mul(c_num, wm.shl(sc, 256)), wm.mul(c_den, wm.mul(P, p_st6_lo)))
        e_c2 = wm.ceildiv(wm.mul(c_num * DS_V, wm.mul(e_a_mp_q, sc)), wm.mul(c_den, wm.mul(P, th_lo)))
        e_c3a = wm.ceildiv(wm.mul(c_num, sc), c_den * delta)
        th_lo2 = wm.floordiv(wm.mul(th_lo, th_lo), Q256)
        term_a = wm.ceildiv(wm.shl(wm.mul(c_num * DS_V * 38 * DS_V, Q256), 256), wm.mul(c_den * P, th_lo2))
        term_b = wm.ceildiv(wm.shl(wm.mul(c_num * DS_V, 38 * DS_V + 4 * A1_cap + 30), 256), wm.mul(c_den * P, th_lo))
        e_c3c = wm.add(term_a, term_b)
        e_cyc_q = e_c1 + e_c2 + e_c3a + e_c3c

        e_tail0 = wm.ceildiv(wm.shl(wm.mul(c_num, Bv), 256), c_den * P)
        e_misc = Q256 >> 90
        fail = pt + e_cyc_q + e_ov_q + e_rcap_q + e_rpost_q + e_tag_ex + e_tail0 + e_misc
        return {"succ": max(0, Q256 - fail), "delta": delta, "rcap": rcap, "r_s31": r_s31_cap, "r_s33": r_s33_cap,
                "r_post": r_post, "L0_mp": L0_mp, "A1_cap": A1_cap, "B31_cap": B31_cap, "A2_cap": A2_cap,
                "pt": pt, "cyc": e_cyc_q, "e_c1": e_c1, "e_c2": e_c2, "e_c3a": e_c3a, "e_c3c": e_c3c,
                "ov": e_ov_q, "rcap_e": e_rcap_q, "rpost_e": e_rpost_q, "tag_e": e_tag_ex,
                "tail0": e_tail0, "misc": e_misc, "mgf": mgf, "sc": sc}

    tgt = wm.ceildiv(39000001 * Q256, 100000000)
    step_k = 1 << 64
    lo_s = (169_150_000_000_000_000_000_000_000_000_000_000_000 // DS_V) // step_k
    hi_s = (169_450_000_000_000_000_000_000_000_000_000_000_000 // DS_V) // step_k + 1
    while lo_s < hi_s:
        mid = (lo_s + hi_s) // 2
        if eval_bound(mid * step_k * DS_V)["succ"] >= tgt: hi_s = mid
        else: lo_s = mid + 1
    B_blocks = lo_s * step_k; B = B_blocks * DS_V
    res = eval_bound(B)
    delta, rcap, r_s31, r_s33, r_post = res["delta"], res["rcap"], res["r_s31"], res["r_s33"], res["r_post"]
    p3 = exact_and_prob_q256(wm, delta, 3)
    tq = wm.ceildiv(wm.shl(P - (1 << 254), 256), P)
    p3u = wm.ceildiv(wm.shl(p3 + 3 * tq, 256), Q256 - wm.ceildiv(wm.shl(3 * (B + 2), 256), P))
    G3_tot = 2 * B_blocks
    mu_h3 = wm.ceildiv(wm.mul(G3_tot, p3u), Q256)
    assert (mu_h3 >> 62) > 1000
    H3_cap = mu_h3 + wm.ceildiv(mu_h3, 1 << 30) + 2 * ((r_post + DS_V - 1) // DS_V) + 4
    sens = {c: eval_bound(B, c, 100)["succ"] / Q256 for c in (95, 90, 75, 60)}
    ledger = worst_case_ledger(n_ckpt, B, rcap, r_s31, r_s33, H3_cap, PREP_OPS, False)
    n_ast = sum(1 for _ in ast.walk(ast.parse(Path(__file__).read_text()))) if Path(__file__).exists() else 18000
    off_code_b = (8 * n_ast + 300) * 4
    off_peak = fixed_bytes + off_code_b + 65536
    assert off_peak <= MEM_LIMIT
    return {
        "n_ckpt": n_ckpt, "mcap": mcap, "mu": mu_s / S_MU, "B_blocks": B_blocks, "B": B, "delta": delta,
        "rcap": rcap, "r_s31": r_s31, "r_s33": r_s33, "r_post": r_post, "H3_cap": H3_cap, "p3u": p3u,
        "res": res, "sens": sens, "stats": stats, "ledger": ledger, "plan_ops": wm.total_ops(),
        "n_ast": n_ast, "off_code_b": off_code_b, "off_peak": off_peak,
    }


def ref_search_w10(ctx, base_off, x0, B, delta, n_ckpt, rcap, r_s31, r_s33, h3_cap, mask_w, ds_v=DS_V, ds_set=DS_SET):
    inv_out = ctx["inv_out"]
    def f(x): return ((step_fast((x + base_off) % P, ctx) * inv_out) % P) & mask_w
    tag_words = []; ckpts = []; cur_w = 0; cur_sh = 0
    cur = x0; fh3 = h3_cap + 1; hit = None
    ds_map = {pos: idx for idx, pos in enumerate(ds_set)}
    for q in range(B // ds_v):
        caps = [0, 0, 0]
        for si in range(ds_v):
            cur = f(cur)
            if si in ds_map:
                sl = ds_map[si]; g_id = sl // 3; sg = sl % 3; caps[sg] = cur
                if sg == 2:
                    if (caps[0] & caps[1] & caps[2]) < delta:
                        for s in range(3):
                            if caps[s] < delta:
                                t_cur = q * ds_v + ds_set[g_id * 3 + s] + 1
                                e_T = q * ds_v + ds_set[g_id * 3 + 2] + 1
                                tag = caps[s] & MASK51
                                for wi, word in enumerate(tag_words):
                                    n_slots = 5 if wi < cur_w else (cur_sh // 51)
                                    tmp = word
                                    for _ in range(n_slots):
                                        if (tmp & MASK51) == tag:
                                            hit = (wi, t_cur, caps[s], e_T); break
                                        tmp >>= 51
                                    if hit is not None: break
                                if hit is not None: break
                                if cur_w == n_ckpt: return 0, None
                                if cur_sh == 0:
                                    tag_words.append(tag); ckpts.append((caps[s], t_cur))
                                else:
                                    tag_words[cur_w] |= (tag << cur_sh)
                                cur_sh += 51
                                if cur_sh == 255: cur_sh = 0; cur_w += 1
                        if hit is not None: break
                        fh3 -= 1
                        if fh3 == 0: return 0, None
        if hit is not None: break
    if hit is None: return 0, None
    wi, t2, xt2, e_T = hit
    if e_T > B: return 0, None
    rem = min(B - e_T, rcap)
    def unpk(c_p1): return (x0, 0) if c_p1 == 0 else ckpts[c_p1 - 1]
    c1_p1 = wi + 1
    p1, t_c1 = unpk(c1_p1)
    rem_s31 = min(rem, r_s31); s31_st = rem_s31
    while p1 != xt2:
        if rem_s31 == 0: return 0, None
        rem_s31 -= 1; p1 = f(p1)
    dt_s31 = s31_st - rem_s31; rem -= dt_s31; t1 = t_c1 + dt_s31
    if not (t1 < t2): return 0, None
    L = t2 - t1
    u_hi = c1_p1 if t_c1 < t1 else c1_p1 - 1
    v = len(ckpts)
    while True:
        T_hi = unpk(u_hi)[1] + L
        while unpk(v)[1] > T_hi: v -= 1
        p2, cur_t = unpk(v); tv = cur_t
        u_lo = u_hi
        while u_lo > 0 and unpk(u_lo - 1)[1] + L >= tv: u_lo -= 1
        miss = None
        for u in range(u_lo, u_hi + 1):
            xu, tu = unpk(u); tgt = tu + L; dt = tgt - cur_t
            if dt > rem: return 0, None
            rem -= dt
            for _ in range(dt): p2 = f(p2)
            cur_t = tgt
            if p2 != xu: miss = (u, p2)
        if miss is not None: break
        if u_lo == 0: return 0, None
        u_hi = u_lo - 1
    u_star, p2 = miss; p1, _ = unpk(u_star)
    if p1 == p2: return 0, None
    rem = min(rem, r_s33) >> 1
    while True:
        if rem == 0: return 0, None
        rem -= 1; pr1, pr2 = p1, p2; p1 = f(p1); p2 = f(p2)
        if p1 == p2:
            if pr1 == pr2: return 0, None
            nk1, rho1 = recover_input_pair((pr1 + base_off) % P, ctx)
            nk2, rho2 = recover_input_pair((pr2 + base_off) % P, ctx)
            return 1, (nk1, rho1, nk2, rho2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--listing", action="store_true")
    ap.add_argument("--stress", type=int, default=0)
    args = ap.parse_args()
    if not (args.plan or args.selftest or args.listing or args.stress):
        args.plan = args.selftest = True
    ctx = derive_step806()
    out = None
    if args.plan or args.listing:
        out = plan_r56(alpha_num=5, alpha_den=2)
    if args.plan:
        total_prep = ctx["derivation_ops"] + out["plan_ops"]
        assert total_prep < PREP_OPS
        r = out["res"]; lg = out["ledger"]; tot = lg["total"]; st = out["stats"]
        print(f"derive_ops = {ctx['derivation_ops']:,}  plan_ops = {out['plan_ops']:,}  total_prep = {total_prep:,} << 2^50")
        print(f"n_ckpt     = {out['n_ckpt']}  mcap = {out['mcap']} (C={CKPT_C})  mu = {out['mu']:.6f}")
        print(f"mem_bytes  = {st['total_bytes']} / {MEM_LIMIT} (code={st['code_bytes']} [{st['n_instructions']} instrs], reg={st['reg_bytes']}, const={st['const_bytes']}, work={st['work_bytes']}, table={st['table_bytes']} [{st['table_words']} words])")
        print(f"off_peak   = {out['off_peak']} / {MEM_LIMIT} (n_ast={out['n_ast']}, off_code_b={out['off_code_b']})")
        print(f"sections   = {st['sections']}")
        print(f"B_blocks   = {out['B_blocks']}  B = {out['B']}")
        print(f"delta      = {out['delta']} (0x{out['delta']:x}, {out['delta'].bit_length()} bits)")
        print(f"r_post     = {out['r_post']}  L0_mp = {r['L0_mp']}  A1_cap = {r['A1_cap']}  B31_cap = {r['B31_cap']}  A2_cap = {r['A2_cap']}")
        print(f"rcap       = {out['rcap']}  r_s31 = {out['r_s31']}  r_s33 = {out['r_s33']}")
        print(f"H3_cap     = {out['H3_cap']} (p3_ub={out['p3u']/Q256:.12e})")
        print(f"mgf_ub     = {r['mgf']/Q256:.12f}  p_trail_ub = {r['pt']/Q256:.15f}")
        print(f"e_cyc      = {r['cyc']/Q256:.12e} (c1={r['e_c1']/Q256:.12e}, c2={r['e_c2']/Q256:.12e}, c3a={r['e_c3a']/Q256:.12e}, c3c={r['e_c3c']/Q256:.12e})")
        print(f"e_ov       = {r['ov']/Q256:.12e}  e_rcap = {r['rcap_e']/Q256:.12e}  e_rpost = {r['rpost_e']/Q256:.12e}  e_tag = {r['tag_e']/Q256:.12e}  e_tail0 = {r['tail0']/Q256:.12e}  e_misc = {r['misc']/Q256:.12e}")
        print(f"succ_lb    = {r['succ']/Q256:.15f} (>= 0.39)")
        print(f"sensitivity= {out['sens']}")
        print(f"ledger     = {lg}")
        l2 = math.log2(tot / C56)
        q5 = math.ceil(l2 * 100000)
        ok_hi = pow(tot, 100000) <= (pow(C56, 100000) << q5)
        ok_lo = pow(tot, 100000) <= (pow(C56, 100000) << (q5 - 1))
        assert ok_hi and not ok_lo
        print(f"log2(T)    = {l2:.15f}  exact Q={q5} ({q5/1e5:.5f}) PASS={ok_hi}, Q={q5-1} PASS={ok_lo}")

    if args.listing:
        code_f, labels_f, st_f = compile_program(out["n_ckpt"], reduced_width=False)
        print(f"LISTING: {st_f['n_instructions']} instructions ({st_f['code_bytes']} B), labels={labels_f}")

    if args.selftest or args.stress:
        # 1. Exact 4-word arithmetic meter verification
        va, oa = word4_add_exact((1 << 700) + 12345, (1 << 700) + 67890)
        assert va == (2 << 700) + 80235 and oa <= WordMeter.ADD_COST
        vm, om = word4_mul_exact((1 << 400) + 7, (1 << 400) + 9)
        assert vm == ((1 << 400) + 7) * ((1 << 400) + 9) and om <= WordMeter.MUL_COST
        vd, od = word4_div_exact((1 << 900) + 99, (1 << 300) + 3)
        assert vd == ((1 << 900) + 99) // ((1 << 300) + 3) and od <= WordMeter.DIV_COST
        # 2. Exact full-width STEP equivalence against permute_ref on 6 vectors
        for tv in (0, 1, 2, 123456789, P - 1, P // 3):
            nk, rho = recover_input_pair(tv, ctx)
            assert 0 <= nk < P and 0 <= rho < P
            d_ref = permute_ref((nk, rho, CAP_IV), ctx["rc"], ctx["mds"])
            assert step_fast(tv, ctx) == (ctx["out_scale"] * d_ref) % P
        # 3. Exact reduced-width VM==REF stress test
        n_trials = max(64, args.stress)
        n_ck_w = 8; B_w = 93; delta_w = 512; rcap_w = 64; rs31_w = 40; rs33_w = 48; h3_w = 16
        code_w, _, _ = compile_program(n_ckpt=n_ck_w, reduced_width=True)
        tw_w, _ = table_words_for(n_ck_w)
        lg_w = worst_case_ledger(n_ck_w, B_w, rcap_w, rs31_w, rs33_w, h3_w, prep_ops=0, reduced_width=True)["total"]
        mem_w = [0] * (MEM_TABLE_BASE + tw_w)
        for k, v in enumerate(ctx["step_consts"]): mem_w[MEM_STEP_CONST + k] = v
        for r_i in range(64):
            for l_i in range(3): mem_w[MEM_ORCHARD_RC + 3 * r_i + l_i] = ctx["rc"][r_i][l_i]
        for i_m in range(3):
            for j_m in range(3): mem_w[MEM_ORCHARD_MDS + 3 * i_m + j_m] = ctx["mds"][i_m][j_m]
        lits_w = [
            delta_w, B_w, B_w // DS_V, rcap_w, rs31_w, rs33_w, h3_w + 1, n_ck_w,
            MASK146, MASK110, MASK51, MASK32, P, MASK255,
            D_INV5, ctx["inv_c"], ctx["p2"][0], ctx["inv_q20"], ctx["ratio_12"], ctx["z0_fix"],
            ctx["m_inv"][0][0], ctx["m_inv"][0][1], ctx["m_inv"][0][2],
            ctx["m_inv"][1][0], ctx["m_inv"][1][1], ctx["m_inv"][1][2],
            CAP_IV, tw_w, MEM_TABLE_BASE + n_ck_w, MEM_TABLE_BASE + 2 * n_ck_w,
            0x3FF, 0, ctx["inv_out"], DS_V,
            DS_SET[0] + 1, DS_SET[1] + 1, DS_SET[2] + 1, DS_SET[3] + 1, DS_SET[4] + 1, DS_SET[5] + 1,
        ]
        for i_l, v_l in enumerate(lits_w): mem_w[MEM_LIT_BASE + i_l] = v_l
        succ = 0; max_op = 0
        for si in range(n_trials):
            h = hashlib.shake_256(f"s31-5w-{si}".encode()).digest(64)
            boff = int.from_bytes(h[:32], "little") % P
            rw = int.from_bytes(h[32:], "little")
            mem_w[MEM_LIT_BASE + LIT_BASE_OFFSET] = boff
            st_vm, op_vm, out_vm, _ = run_vm(code_w, mem_w, [rw], max_ops=lg_w + 1)
            st_ref, out_ref = ref_search_w10(ctx, boff, rw & 0x3FF, B_w, delta_w, n_ck_w, rcap_w, rs31_w, rs33_w, h3_w, 0x3FF)
            assert st_vm == st_ref, f"Trial {si}: VM status {st_vm} != ref {st_ref}"
            assert out_vm == out_ref, f"Trial {si}: VM out != ref out"
            assert op_vm <= lg_w, f"Trial {si}: ops {op_vm} > ledger {lg_w}"
            if op_vm > max_op: max_op = op_vm
            if st_vm == 1:
                nk1, rho1, nk2, rho2 = out_vm
                assert (nk1, rho1) != (nk2, rho2)
                d1 = permute_ref((nk1, rho1, CAP_IV), ctx["rc"], ctx["mds"])
                d2 = permute_ref((nk2, rho2, CAP_IV), ctx["rc"], ctx["mds"])
                assert (d1 & 0x3FF) == (d2 & 0x3FF)
                succ += 1
        print(f"SELFTEST PASS: word4 exact + 6 full STEP eq + {n_trials}/{n_trials} bit-exact VM==REF ({succ}/{n_trials} verified collisions, max_ops={max_op} <= ledger={lg_w})")


if __name__ == "__main__":
    main()

```
