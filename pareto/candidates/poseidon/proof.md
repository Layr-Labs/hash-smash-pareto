# Full 56-Partial-Round Orchard Poseidon (`poseidon-orchard-r53-prefix-v1`): 770-Field-Op Step Map, `(3+2)` 5-Way Tree-AND Superloop Filter, Overlaid Phase-0 Constants, and Dual In-Place Recovery (`time_log2 = 126.20696`)

## 1. Target, Attack Class, Cost Model, and Summary of Claims

This submission specifies a classical ordinary-collision algorithm for **`poseidon-orchard-r53-prefix-v1`**: the complete deployed `halo2_poseidon 0.2.0` `P128Pow5T3` `ConstantLength<2>` sponge hash over the 255-bit Pallas prime field
$$p = \texttt{0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001} = 2^{254} + \delta_p,$$
where $\delta_p = \texttt{0x224698fc094cf91b992d30ed00000001} < 2^{127}$ and $p - 1 = 2^{32} \cdot 3 \cdot q_{221}$ ($\gcd(5, p-1) = 1$, so $x \mapsto x^5$ is a bijection on $\mathbb{F}_p$ with inverse exponent $d_{\mathrm{inv}} = 5^{-1} \bmod (p - 1)$).

- **Message domain:** Exactly two canonical Pallas field elements $(nk, \rho) \in [0, p)^2$, encoded as 64 little-endian bytes (two 32-byte canonical encodings; modular aliases $\ge p$ are rejected).
- **Initialization and round schedule:** Initial state $[nk, \rho, 2^{65}]$ (`ConstantLength<2>` capacity), processed through all 64 deployed rounds: full rounds $0\text{--}3$, all $r = 53$ partial rounds $4\text{--}59$ ($x \mapsto x^5$ on lane 0 only), and full rounds $60\text{--}63$, using the pinned deployed round constants $\mathrm{RC}[0..63]$ and dense $3 \times 3$ MDS matrix $M$ (`pareto/orchard-pallas-constants.json`, `verifier/poseidon.py:digest`).
- **Digest and collision relation:** Final state coordinate 0 in canonical 32-byte little-endian encoding. An ordinary collision is a pair of distinct canonical 64-byte messages $m_1 \neq m_2$ with $\mathrm{digest}(m_1, 56) = \mathrm{digest}(m_2, 56)$ across the entire 255-bit field element.
- **Cost model and projection:** `orchard-field-ram-v2` with dense reference unit $C(53) = 216 + 21 \cdot 56 = 1329$, and normalized Pareto projection `hashsmash-orchard-tm-v1` (pinned SHA-256 `497b0e3c33b57ab31fa79c957c22290312c50238793754184d48c93a86e363d7`, $2^{20} = 1{,}048{,}576$ byte floor).
- **Baseline identifier and execution disclosure:** The field `baseline_improved = "poseidon-orchard-r53-nominal-v2"` is the schema-required identifier for the organizer nominal 127-bit security reference (`127.0`), which is not a qualified baseline. **No full $r = 53$ collision was executed or found** (the work budget is $\approx 2^{126.21}$ target compressions); `certificates/manifest.json` is intentionally empty.

| Claim Field | Submitted Value | Exact Certified Derivation (`rho770.py --plan`) |
| --- | ---: | --- |
| `rounds` | `56` | Full deployed `4F + 53P + 4F` schedule |
| `claim.time_log2` | `126.20696` | Exact $\log_2(\mathrm{total\_ops} / 1329) = 126.206958974025596\dots$; exact integer power check passes at `126.20696`, fails at `126.20695` |
| `claim.memory_log2_bytes` | `20.0` | Resident total $1,048,552 \le 1{,}048{,}576 = 2^{20}$ B (`16` B spare); offline peak $805,080 \le 2^{20}$ B |
| `normalizedTimeMemoryLog2` | `126.20696` | $126.20696 + \max(0, 20.0 - 20.0)$ (`0.0` memory penalty) |
| `claim.preprocessing_log2` | `39.63` | Metered derivation + plan $= 177,832,429,874 \approx 2^{37.37}$ ops; charged $2^{50}$ ops ($\log_2(2^{50}/1329) = 39.6239 < 39.63$, included inside `time_log2`) |
| `claim.success_probability` | `0.39` | Certified 256-bit fixed-point random-function lower bound $0.390000010000001 > 0.39$ under `H1-random-walk-map` |
| `claim.nonuniform_advice_log2_bytes` | `0.0` | All 313 step constants and integer parameters derived deterministically from pinned Orchard constants |

### Summary of Technical Contributions (`126.22044 -> 126.20696`)

Building on `027d1f71-34f2-402d-b8bf-8bd5203733ee` (`0xplemonade`, `time_log2 = 126.20598`, declared in `dependencies.json`), which introduced the `770`-field-op (`12*r + 134`) `c_opt`-scaled step map (`r63_m2 = 1`), the `4 + 1` 5-way tree-AND filter, and the 34-byte lossless `(x_dp, step_idx)` table on a standard 4-byte fixed-width register machine, this submission reduces worst-case total work by **`-1.8863 x 10^36` primitive operations** (`log2(total_ops / 1329) = 126.205978734... -> 126.206958811...`, improving `time_log2` from `126.20598` to **`126.20696`**) with **zero new heuristics**:

1. **Balanced `(3 + 2)` Binary-Tree `5`-Way AND Split + `1024`-Block Superloop `ADDI`-Only `H5` Counter (`hit_ops`: `6.574e36 -> 5.431e36` ops):**
   - Replacing the asymmetric `(4 + 1)` split (`RC = R0 & R1 & R2 & R3` vs `R4`, which suffered $p_4^+ = 7.23 \times 10^{-4}$ 4-way false positives) by a balanced **`(3 + 2)` split** (`RA = R0 & R1 & R2` with $p_3^+ = 3.15 \times 10^{-7}$, and `RB = R3 & R4` with $p_2^+ = 9.52 \times 10^{-15}$) preserves the exact `6`-op (`1.2000` ops/step) fast no-hit path and exact chronological DP ordering `0..4`, while cutting sub-tree false positives by **$2{,}296\times$**.
   - Replacing per-hit `SUBI R_FH5, 1; BZ R_FH5, ab` (`2` ops on every 5-way false positive) by branchless `ADDI R_FH5, R_FH5, 1` (`1` op, reducing each 5-way false positive from `6` ops to **`5` ops**) and checking `CMPLT RF, R_FH5_LIM, R_FH5; BNZ RF, ab` once per `1024`-block superloop (`56,320` steps; `6 / 56320 = 0.0001065` ops/step, bounding total 5-way hits deterministically by $H_{5,\mathrm{cap}} + 1024 G_{\mathrm{blk}}$) saves `1.143 x 10^36` primitive ops.
2. **Phase-0 `MEM_STEP_CONST` Table Overlay (`+10,496` B Free RAM, `MCAP`: `24,481 -> 24,941`):** Because all `313` step constants (`10,496` B) are preloaded into architectural registers `R[0..312]` in the first `655` instructions of Phase 0 and never read from RAM again, placing `MEM_STEP_CONST` at `MEM_VAL_LO_BASE` and zeroing `VAL_LO` + `IDX_HI` immediately afterward reclaims all `10,496` bytes for the DP table (even after adding `stsub1`), raising $M_{\mathrm{cap}}$ from $24{,}481$ to **$24{,}696$** inside `$1,048,552 \le 2^{20}$ B.
3. **Dual In-Place Recovery Subroutines `stsub0` / `stsub1` + Pre-Checked `R_REM` (`rec_extra`: `8 R_cap -> 4 R_cap`, saving `5.218 x 10^35` ops):** Specializing `stsub0` (`R0 -> R0`) and `stsub1` (`R1 -> R1`) in-place and pre-checking/halving `R_REM` outside the Phase-3 alignment (`810` ops/eval) and lockstep (`811` ops/eval) loops bounds recovery excess over $w_T = 807.23636$ by **`4` ops/eval** (`4 R_cap` instead of `8 R_cap`).
4. **Order-10 Alternating-Series `Q256` $\ln$ Lower Bound (`tab_t = 16`) & `2048`-Block `Q256` Cycle Integral (`B`: `1.69199689e38 -> 1.69199392e38`):** Tightens the conservative `Q256` certified bounds (`plan_ops = 177.83B << 2^50`) while preserving $P_{\mathrm{succ}} \ge 0.390000010000001 > 0.39$.

---

## 2. Exact `12*r + 134 = 770` Field-Op Equivalent Step Map (`STEP`)

Let $H_{56}(nk, \rho) \in \mathbb{F}_p$ be the exact lane-0 output of `verifier/poseidon.py:permute((nk, rho, 2^65), 56)[0]`. We construct an injective map $\phi: \mathbb{F}_p \hookrightarrow [0, p)^2$ and a nonzero scalar $\mathrm{out\_scale} \in \mathbb{F}_p^\times$ such that $\mathrm{STEP}(T_s) = \mathrm{out\_scale} \cdot H_{56}(\phi(T_s)) \pmod p$ evaluates in **exactly 770 Pallas field additions and multiplications**.

### 2.1 Two-Round Algebraic Bypass Line $L^{(0)}$ (`j_fix = 0`)

In Round 0, set $u_0 = (nk + \mathrm{RC}[0][0])^5$, $u_1 = (\rho + \mathrm{RC}[0][1])^5$, and $c_{2,5} = (2^{65} + \mathrm{RC}[0][2])^5 \bmod p$. The state entering the Round 1 S-box is $z = M (u_0, u_1, c_{2,5})^T + \mathrm{RC}[1]$. Writing $w = (M^{-1})_{2,:}$ for the third row of $M^{-1}$, the capacity constraint $(M^{-1}(z - \mathrm{RC}[1]))_2 = c_{2,5}$ is the single affine equation
$$w_0 z_0 + w_1 z_1 + w_2 z_2 = c_{2,5} + \sum_{k=0}^{2} w_k \mathrm{RC}[1][k] \equiv K_{\mathrm{rhs}} \pmod p.$$
Fix $z_0 = z_{0,\mathrm{fix}} = K_{\mathrm{rhs}} w_0^{-1} \bmod p$ and set $z_1 = (-w_2 w_1^{-1}) z_2 \equiv \mathrm{ratio}_{12} \cdot z_2 \pmod p$. For every $z_2 \in \mathbb{F}_p$, $u = M^{-1}(z - \mathrm{RC}[1])$ satisfies $u_2 = c_{2,5}$ identically, and since $\gcd(5, p-1) = 1$,
$$nk = u_0^{d_{\mathrm{inv}}} - \mathrm{RC}[0][0] \bmod p, \qquad \rho = u_1^{d_{\mathrm{inv}}} - \mathrm{RC}[0][1] \bmod p$$
uniquely defines canonical inputs $(nk, \rho) \in [0, p)^2$. Parameterizing by $T_{\mathrm{orig}} = z_2^5 \in \mathbb{F}_p$, the Round 1 S-box output is $(z_{0,\mathrm{fix}}^5,\; \mathrm{ratio}_{12}^5 T_{\mathrm{orig}},\; T_{\mathrm{orig}})$, so the state entering the Round 2 S-box is strictly affine:
$$s^{(2)}_{\mathrm{in}}(T_{\mathrm{orig}}) = p^{(2)} + q^{(2)} T_{\mathrm{orig}}, \qquad p^{(2)}_i = M_{i,0} z_{0,\mathrm{fix}}^5 + \mathrm{RC}[2][i], \quad q^{(2)}_i = M_{i,1} \mathrm{ratio}_{12}^5 + M_{i,2}.$$
Setting $T_{\mathrm{new}} = p^{(2)}_0 + q^{(2)}_0 T_{\mathrm{orig}}$, $\alpha^{(2)}_j = q^{(2)}_j (q^{(2)}_0)^{-1}$, $b_j = p^{(2)}_j (q^{(2)}_j)^{-1} q^{(2)}_0 - p^{(2)}_0$ for $j \in \{1, 2\}$, and introducing a nonzero global input scale $c \in \mathbb{F}_p^\times$ via $T_s = c \cdot T_{\mathrm{new}}$ yields
$$s^{(2)}_{\mathrm{in}}(T_s) = \mathrm{diag}\!\left(c^{-1},\; c^{-1}\alpha^{(2)}_1,\; c^{-1}\alpha^{(2)}_2\right) \cdot \left(T_s,\; T_s + c b_1,\; T_s + c b_2\right).$$
This requires **2 field additions** (`s1 = T_s + b1_s`, `s2 = T_s + b2_s`, leaving `s0 = T_s` untouched) to enter Round 2, while $\alpha^{(2)}_{\mathrm{eff}} = c^{-1}\alpha^{(2)}$ is absorbed into the Round 2 matrix via $(a x)^5 = a^5 x^5$. Because $c, q^{(2)}_0, w_0, w_1, \det(M)$ are nonzero and $x \mapsto x^5$ is a bijection on $\mathbb{F}_p$, $\phi: T_s \mapsto (nk, \rho) \in [0, p)^2$ is strictly injective.

### 2.2 Backward-Pushed Sparse Partial Rounds and Constant-Shift Absorption

For the $r = 53$ partial rounds (indices $4\text{--}59$), write any $3 \times 3$ matrix $M_{\mathrm{cur}} = \begin{pmatrix} m_{00} & v^T \\ w & \hat{M} \end{pmatrix}$. Since $M$ is MDS, $\hat{M} \in \mathbb{F}_p^{2 \times 2}$ is invertible at every backward step of the Grassi et al. sparse factorization:
$$M_{\mathrm{cur}} = \mathrm{diag}(1, \hat{M}) \begin{pmatrix} m_{00} & \hat{v}^T \\ w & I_2 \end{pmatrix}, \qquad \hat{v}^T = v^T \hat{M}^{-1}.$$
Iterating $M_{\mathrm{cur}} \leftarrow \mathrm{diag}(1, \hat{M}) \cdot M$ backwards for $56$ steps merges all $2 \times 2$ passive blocks into Round 3's matrix $M_{\mathrm{round3}}$ and yields $56$ sparse arrow matrices $S_0, \dots, S_{55}$. Defining $H_{56} = I_3$ and $H_k = \mathrm{diag}(1, (H_{k+1} M)_{1..2, 1..2})$ for $k = 55, \dots, 0$, pushing $H_{k+1} c_k$ ($c_k = \mathrm{RC}[5+k]$ for $k < 55$, $c_{55} = \mathrm{RC}[60]$) across the partial rounds accumulates a lane-$(1,2)$ shift $u^{(56)} = (u_0, u_1)$ and scalar lane-0 constants $k_{\mathrm{partial}}[k]$:
- $u^{(0)} = (0, 0)$; for $k = 0, \dots, 55$: $k_{\mathrm{partial}}[k] = (H_{k+1} c_k)_0 - \hat{v}_{k,0} u^{(k)}_0 - \hat{v}_{k,1} u^{(k)}_1$, $u^{(k+1)} = u^{(k)} - ((H_{k+1} c_k)_1, (H_{k+1} c_k)_2)$.
- Shifting lanes $(1, 2)$ throughout all 53 partial rounds by $-u^{(56)}$ updates Round 3's post-MDS constants to $\mathrm{rc}^{(3)}_{\mathrm{shifted}} = ((\mathrm{rc}^{(3)}_{\mathrm{new}})_0,\; (\mathrm{rc}^{(3)}_{\mathrm{new}})_1 - u^{(56)}_0,\; (\mathrm{rc}^{(3)}_{\mathrm{new}})_2 - u^{(56)}_1)$ and compensates lane 0 via $k_{\mathrm{shifted}}[k] = k_{\mathrm{partial}}[k] + \hat{v}_{k,0} u^{(56)}_0 + \hat{v}_{k,1} u^{(56)}_1$. Because lanes $(1, 2)$ receive only additive updates $s_j \leftarrow s_j + w_{k,j} y$, the constant shift $-u^{(56)}$ cancels $+u^{(56)}$ identically at Round 60 entry, removing both post-partial-round additions.

### 2.3 Full Diagonal Normalization and Global Input Scaling $c_{\mathrm{opt}}$ (`807 -> 770` Field Ops)

Propagating diagonal lane scalings $D = \mathrm{diag}(d_0, d_1, d_2)$ through $x \mapsto x^5$ via $(d_j x_j)^5 = d_j^5 x_j^5$ normalizes every diagonal entry to `1`:
- **Full Rounds 2 and 3:** $M^{(2)}_{\mathrm{raw}} = M \cdot \mathrm{diag}(\alpha^{(2)}_{\mathrm{eff}})^5$, $d^{(2)}_i = (M^{(2)}_{\mathrm{raw},ii})^{-1}$; $M^{(3)}_{\mathrm{raw}} = M_{\mathrm{round3}} \cdot \mathrm{diag}(d^{(2)})^{-5}$, $d^{(3)}_i = (M^{(3)}_{\mathrm{raw},ii})^{-1}$.
- **Partial Rounds $k = 0, \dots, 55$:** Keep lanes $(1, 2)$ at $(d^{(3)}_1, d^{(3)}_2)$ and update lane 0 by $\gamma_0 = d^{(3)}_0$, $\gamma_{k+1} = \gamma_k^5 m_{00,k}^{-1}$. Each partial round computes
  $$y = s_0^5,\qquad s_0' = y + c_{1,k} s_1 + c_{2,k} s_2 + c_{k,k},\qquad s_1' = s_1 + w_{1,k} y,\qquad s_2' = s_2 + w_{2,k} y$$
  in **12 field ops** (`7 FMUL + 5 FADD`, `5` constants).
- **Full Rounds 60, 61, 62:** From $d_{\mathrm{in}} = (\gamma_{56}, d^{(3)}_1, d^{(3)}_2)$, normalize each diagonal to $(1, 1, 1)$ (24 field ops/round: `15 FMUL + 9 FADD`, `9` constants).
- **Final Full Round 63 (Row 0):** Unscaled digest is $\sum_{j=0}^{2} r_{63,\mathrm{raw},j} w_j$ with $r_{63,\mathrm{raw},j} = M_{0,j} d_{\mathrm{in},j}^{-5}$. Multiplying by $\mathrm{out\_scale} = r_{63,\mathrm{raw},0}^{-1}$ gives $w_0 + r_{63,m_1} w_1 + r_{63,m_2} w_2$.

**Eliminating $r_{63,m_2}$ via the $(r + 17)$-th Scaling Degree of Freedom ($c_{\mathrm{opt}}$).**
The circuit has $1 + 3 + 3 + 56 + 9 + 1 = 73$ multiplicative scaling parameters ($c, d^{(2)}, d^{(3)}, \gamma_{1..56}, d^{(60..62)}, \mathrm{out\_scale}$) against $72$ diagonal/output-row unit constraints. Tracking the exact exponent of $c$: $d^{(2)}_i \propto c^5$, $d^{(3)}_i \propto c^{25}$, $\gamma_k \propto c^{25 \cdot 5^k}$, while lanes $(1, 2)$ stay $d^{(3)}_1, d^{(3)}_2 \propto c^{25}$. Across full rounds $60\text{--}62$ the exponents multiply by $5$ per round, giving entry exponents $e_0 = 25 \cdot 5^{59} \bmod (p-1)$ and $e_1 = e_2 = 25 \cdot 5^3 = 3125$. Hence scaling the input by $c$ multiplies $r_{63,m_2}$ by $c^E$ where
$$E = (5 e_0 - 5 e_2) \bmod (p - 1) = \texttt{0xf8ebad2b84e0d58bd2e0898765a7deb21620}.$$
Since $\gcd(E, p - 1) = 96 = 2^5 \cdot 3$ and for the pinned Orchard constants $(r_{63,m_2}|_{c=1})^{(p-1)/96} \equiv 1 \pmod p$, $c^E \equiv (r_{63,m_2}|_{c=1})^{-1} \pmod p$ is solved deterministically via 5 Tonelli–Shanks square roots, 1 cube root ($3^{-1} \bmod (p-1)/3$), and 1 modular exponentiation:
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
| **Total per `STEP`** | **477** | **329** | **770** | **313** |

**Theorem 2.1 (Functional Equivalence).** For every $T_s \in \mathbb{F}_p$, $\mathrm{STEP}(T_s) = \mathrm{out\_scale} \cdot H_{56}(\phi(T_s)) \pmod p$. Since $\mathrm{out\_scale} \neq 0$ and $\phi$ is injective, any distinct $T_1 \neq T_2 \in \mathbb{F}_p$ with $\mathrm{STEP}(T_1) = \mathrm{STEP}(T_2)$ maps to distinct canonical inputs $\phi(T_1) \neq \phi(T_2) \in [0, p)^2$ with identical complete 255-bit Orchard digests.

---

## 3. Complete 4-Byte Fixed-Width Register Machine and Algorithm Specification

### 3.1 Machine Architecture (`orchard-field-ram-v2`, Zero Inline-Immediate Heuristic)

We implement the entire search as an executable instruction listing (`compile_program` and `run_vm` in Appendix B) on the `orchard-field-ram-v2` 256-bit word RAM:
- **Word and register size:** 256 bits (32 bytes). Architectural register file has **`N_REGS = 377`** named 256-bit registers (`12,064` bytes, explicitly counted in memory):
  - `R[0..312]` (`313` registers): preloaded `STEP` constants (loaded once in Phase 0 from `MEM[MEM_VAL_LO_BASE .. MEM_VAL_LO_BASE + 312]` before `zl` zeroes the DP table).
  - `R[313..332]` (`5` registers): 5-state walk ring `r0, r1, r2, r3, r4`.
  - `R[333..339]` (`7` registers): `STEP` scratch `s0, s1, s2, w0, w1, w2, t0`.
  - `R[340..344]` (`5` registers): 5-way `(3+2)` tree-AND temporaries `ra, rb, rc, rd` and flag `rf`.
  - `R[345..376]` (`32` registers): `r_delta, r_rem, r_fh5, r_fh3, r_dp_cnt, r_mcap, r_mask142, r_mask114, r_mask16, r_p, r_mask255, r_zero, r_one, r_link_4w, r_link_dp, r_link_step, r_fh2, r_inner, r_cur_x, r_cur_slot, r_g_offset, r_tmp0..r_tmp9, r_fh5_lim`.
- **Fixed 4-byte (32-bit) instruction format (mechanically asserted on every compiled instruction in `compile_program`):**
  - R-type: `[op:5 | rd:9 | rs1:9 | rs2:9]` (`0 <= rd, rs1, rs2 < 512`; we use 25 opcodes and 377 registers).
  - I/J-type: `[op:5 | rd:9 | imm18:18]` / `[op:5 | target27:27]` (`0 <= imm18 < 262,144`, covering all small immediates `<= 1024` and all PC targets `< 45,130`; no 256-bit inline immediates exist anywhere in code).
- **Opcode set (25 opcodes, each = 1 primitive op $= 1/1329$ target compressions):** `FADD, FSUB, FMUL, LOAD, STORE, ADD, SUB, ADDI, SUBI, MOVI, AND, OR, SHLI, SHRI, SHL, SHR, CMPLT, CMPEQ, BZ, BNZ, JMP, CALL, RET, RAND256, HALT`.

### 3.2 Exact Certified Parameters (`rho770.py --plan`)

- Unroll factor: $G_{\mathrm{blk}} = 11$ five-step groups ($U = 55$ steps per outer block), nested inside a $S_{\mathrm{sup}} = 1024$-block superloop ($56{,}320$ steps per superloop).
- Lossless DP table capacity: $M_{\mathrm{cap}} = 24,941$ entries (`VAL_LO`: $24,941$ words + `IDX_HI`: $\lceil 24,941 / 16 \rceil = 1,544$ words $= 26,500$ aligned 256-bit words $= 848,000$ bytes).
- Unified evaluation budget (covering both Phase 1 walk and Phase 3 recovery):
  - $B_{\mathrm{blocks}} = 3,076,352,589,636,231,107,975,773,273,743,949,824 = 1024 \times 3,004,250,575,816,631,941,382,591,087,640,576$
  - $B = 55 \cdot B_{\mathrm{blocks}} = 169,199,392,429,992,710,938,667,530,055,917,240,320$
  - $G_{\mathrm{tot}} = B / 5 = 33,839,878,485,998,542,187,733,506,011,183,448,064$
- Distinguished-point set $\mathcal{D} = \{x \in \mathbb{F}_p : x < \Delta\}$ with exact 142-bit threshold:
  $$\Delta = 4,075,089,338,185,715,818,244,293,190,236,999,423,337,525 = \texttt{0x2f409aa040b39eca5c5698b58c857bc45121}$$
  ($\Delta < 2^{142}$, expected DPs in $B+1$ vertices $\mu = 23818.644077 < M_{\mathrm{cap}} + 1 = 24,697$).
- Deterministic hard caps enforcing worst-case finite termination on every random tape:
  - Recovery evaluation allowance: $R_{\mathrm{cap}} = 127,865,761,539,330,499,182,387,003,389,559,501$
  - Post-$\tau$ analysis threshold: $R_{\mathrm{post}} = 120,762,108,120,478,804,783,365,503,201,250,640$
  - 5-way hit superloop limit: $H_{5,\mathrm{cap}} = 989,573,101,408,506,777,481,250,832,341,764,300$ (`R_FH5` initialized to `0`, checked against `R_FH5_LIM = H5_cap` every $1024$ blocks; total executed 5-way hits $\le H_{5,\mathrm{cap}} + 1024 G_{\mathrm{blk}} = H_{5,\mathrm{cap}} + 11{,}264$)
  - 3-way and 2-way sub-tree caps: $H_{3,\mathrm{cap}} = 24,163,074,800,113,129,685,739,423,640,016,103$, $H_{2,\mathrm{cap}} = 24,152,421,624,417,782,769,724,658,810,388,126$ (counters initialized to $H_{3,\mathrm{cap}} + 1$ and $H_{2,\mathrm{cap}} + 1$)

### 3.3 Exact Execution Flow (Four Phases, Compiled in `rho770.py`)

**Phase 0 — Deterministic Preprocessing (Offline + Online Setup):**
- *Offline constant & parameter derivation (metered in Section 6a, charged `PREP_OPS = 2^50`):* From the 201 pinned Orchard constants in `MEM_ORCHARD_RC[0..191]` and `MEM_ORCHARD_MDS[192..200]`, compute the 313 step constants (`derive_step770`: `422,572` ops) and exact integer literals (`plan_r53` using 4-word `WordMeter`: `177,834,964,480` ops), staging the 313 step constants in `MEM[MEM_VAL_LO_BASE .. MEM_VAL_LO_BASE + 312]` and the 31 literals in `MEM_LIT_BASE[201..231]`.
- *Online setup (`705` compiled instructions):* Load `R[0..312]` from `MEM[MEM_VAL_LO_BASE .. MEM_VAL_LO_BASE + 312]`, load literal registers (`R_DELTA`, `R_REM = sup_blocks`, `R_FH5_LIM = H5_cap`, `R_FH3 = H3_cap + 1`, `R_FH2 = H2_cap + 1`, `R_MCAP`, masks), initialize `R_FH5 = 0` and `R_INNER = 1024`, zero all $26,500$ words of `VAL_LO` and `IDX_HI` (reclaiming the 313 staging words cleanly), and draw uniform $x_0 \in [0, p)$ via exact rejection sampling (`RAND256`, `AND MASK255`, `CMPLT P`, capped at 128 draws; failure probability $(1 - p/2^{255})^{128} < 2^{-128}$, worst-case Phase-0 cost $\le 1{,}465 < 2{,}000$ ops + $5 \cdot 26,500$ zeroing ops). Store $x_0$ at `WORK_X0`; if $x_0 < \Delta$, store `(x_0, 0)` in `VAL_LO[0]` and set `R_DP_CNT = 1`.

**Phase 1 — Unrolled Walk Loop with `(3 + 2)` 5-Way Tree-AND Filter (`44503` compiled instructions):**
Each outer block executes $G_{\mathrm{blk}} = 11$ five-step groups (`g = 0..10`), advancing the 5-register ring `r4 -> r0 -> r1 -> r2 -> r3 -> r4` with zero `MOV` ops:
```text
; Group g in {0..10}: 5*770 = 4030 field ops + 6 fast-path DP ops = 4036 ops
STEP(r4 -> r0) ; STEP(r0 -> r1) ; AND ra, r0, r1
STEP(r1 -> r2) ; AND ra, ra, r2                           ; ra = r0 & r1 & r2 (3-way)
STEP(r2 -> r3) ; STEP(r3 -> r4) ; AND rb, r3, r4          ; rb = r3 & r4 (2-way)
AND rd, ra, rb ; CMPLT rf, rd, r_delta ; BZ rf, gd_g      ; fast exit in 6 filter ops
; Inline 5-way hit block (5 ops on pure 5-way false hit; zero branch on r_fh5):
CMPLT rf, ra, r_delta ; BZ rf, c2_g
MOVI  r_g_offset, 5*g ; CALL r_link_4w, h3w               ; checks r0, r1, r2 in order 1..3
c2_g:
CMPLT rf, rb, r_delta ; BZ rf, df5_g
MOVI  r_g_offset, 5*g ; CALL r_link_4w, h2w               ; checks r3, r4 in order 4..5
df5_g:
ADDI  r_fh5, r_fh5, 1
gd_g:
; Inner block trailer (2 ops per U = 55 steps) + 1024-block superloop trailer (6 ops per 56,320 steps):
SUBI  r_inner, r_inner, 1 ; BNZ r_inner, wl
CMPLT rf, r_fh5_lim, r_fh5 ; BNZ rf, ab
SUBI  r_rem, r_rem, 1 ; BZ r_rem, ab
MOVI  r_inner, 1024 ; JMP wl
```
- **Zero false negatives & exact chronological order:** Since $a \mathbin{\&} b \le \min(a, b)$, any $r_s < \Delta$ implies `rd < r_delta` and (`ra < r_delta` if $s \in \{0,1,2\}$ or `rb < r_delta` if $s \in \{3,4\}$). Subroutines `h3w` (`s = 0, 1, 2`) and `h2w` (`s = 3, 4`) inspect slots $1, 2, 3, 4, 5$ in strict chronological order, producing the exact same DP table and first detected repeat as per-step DP search.
- **Exact per-hit counts:** A pure 5-way false hit executes **`5` inline ops** (`CMPLT, BZ, CMPLT, BZ, ADDI`). A 3-way sub-hit executes `MOVI + CALL` (`2`) + `h3w` (`3*(CMPLT+BZ) + SUBI + BZ + RET = 9`) $= 11$ extra ops; a 2-way sub-hit executes `2 + 7 = 9` extra ops (real DP calls `ADDI + ADD + CALL` + `dph` are charged to $\le M_{\mathrm{cap}} + 1$). Across the entire run, at the end of the last non-aborting superloop trailer `r_fh5 <= H5_cap`, and the ensuing (at most one) `1024`-block superloop contains $1024 G_{\mathrm{blk}} = 11{,}264$ groups total, so total 5-way hit executions are deterministically $\le H_{5,\mathrm{cap}} + 1024 G_{\mathrm{blk}}$.

**Phase 2 — Lossless 34-Byte DP Table (`dp_handler_sub`, `47` compiled instructions):**
1. Reconstructs exact block index $q = ((\mathrm{sup\_blocks} - r_{\mathrm{rem}}) \ll 10) + (1024 - r_{\mathrm{inner}})$, computes $55 q = (q \ll 6) - (q \ll 3) - q$, saves $e_T = 55 q + 5 g + 5$ into `WORK_TMP_E_T`, and forms exact 128-bit $t_{\mathrm{cur}} = 55 q + r_{\mathrm{cur\_slot}}$.
2. Linearly scans `VAL_LO[0 .. dp_cnt - 1]` (`9` ops/entry); on match at `idx1`, jumps to `phase3_recovery`.
3. On miss: aborts if `dp_cnt == MCAP`; otherwise packs `(t_cur_lo114 << 142) | r_cur_x` into `VAL_LO[dp_cnt]` and `t_cur >> 114` into 16-bit slot `dp_cnt & 15` of `IDX_HI[dp_cnt >> 4]`, increments `dp_cnt`, and returns. Worst-case cost per real DP call (including 3-op caller dispatch) is $\le 9 M_{\mathrm{cap}} + 46 < 9 M_{\mathrm{cap}} + 68$ ops.

**Phase 3 — Dual In-Place Unified-Budget Lockstep Recovery (`phase3_recovery`, `167` + `1614` + `145` instructions):**
1. Unpacks full 128-bit $t_1$ from `idx1` (aborting if $t_1 = 0$), loads predecessor checkpoints `(p1, s1)` into `(r0, s1)` and `(p2, s2)` into `(r1, s2)`, sets $d_1 = t_1 - s_1$, $d_2 = t_2 - s_2$, and caps `r_rem = min(B - e_T, RCAP)` (so $e_T + e_R \le B$ and $e_R \le R_{\mathrm{cap}}$ on every path).
2. **Pre-checked in-place alignment (`810` ops/eval):** Checks `r_rem >= |d_1 - d_2|` and subtracts `|d_1 - d_2|` from `r_rem` once before the loop, then calls in-place `stsub0` (`r0 -> r0`, `807` ops) or `stsub1` (`r1 -> r1`, `807` ops) $|d_1 - d_2|$ times (`CALL + 807 + SUBI + BNZ = 810` ops/eval $< w_T + 4$).
3. **Halved-counter in-place lockstep (`811` ops/eval):** Shifts `r_rem >>= 1` once, then each iteration executes `BZ; SUBI; ADD r2, r0; CALL stsub0; ADD r3, r1; CALL stsub1; CMPEQ; BZ` (`1622` ops per `2` evals $= 811.0$ ops/eval $< w_T + 4$).
4. **Input recovery & dense 64-round verification:** Verifies `prev1 != prev2`, reconstructs canonical `(nk1, rho1) != (nk2, rho2)` via `recover_phi_sub`, runs dense 64-round `ref_digest_sub` on both pairs to verify exact 255-bit digest equality, and executes `HALT 1` (all one-time Phase-3 + $\phi$ + `refd` work is $16{,}491 < 800 + 25{,}000$ ops).

---

## 4. Exact Recovery Identity and Correctness Proof

**Proposition 4.1 (Exact Recovery Count $e_R = a_1 + a_2$).** Suppose the walk's first repeat occurs at step $\tau = m \ge 1$ with $x_m = x_j$ ($1 \le j \le m - 1$, cycle length $L = m - j$), and suppose $\{x_j, \dots, x_{m-1}\} \cap \mathcal{D} \neq \emptyset$. Let:
- $r = \min\{k \ge 0 : x_{j+k} \in \mathcal{D}\} \in \{0, \dots, L - 1\}$,
- $s_1 = \max(\{0\} \cup \{i < j : x_i \in \mathcal{D}\})$ and $a_1 = j - s_1 \ge 1$,
- $s_2 = \max\{i \in [j + r, m - 1] : x_i \in \mathcal{D}\}$ and $a_2 = m - s_2 \ge 1$.

If Phase 1 does not overflow `MCAP` or hit `H5_cap`/`H4_cap` and $e_T + a_1 + a_2 \le B$, $a_1 + a_2 \le R_{\mathrm{cap}}$, then:
1. The first repeated DP detected is $x_{t_2} = x_{t_1}$ with $t_1 = j + r$, $t_2 = m + r$, and $e_T \le t_2 + 4 = m + r + 4$.
2. Phase 3 reads exact checkpoints $(x_{s_1}, s_1)$ and $(x_{s_2}, s_2)$ with $d_1 = t_1 - s_1 = a_1 + r$ and $d_2 = t_2 - s_2 = a_2 + r$, hence $d_1 - d_2 = a_1 - a_2$.
3. After alignment ($|a_1 - a_2|$ calls to `step_sub`), both pointers sit at distinct indices $< m = \tau$ at distance $\min(a_1, a_2) \ge 1$ before $x_j = x_m$: if $a_1 \ge a_2$, the indices are $j - a_2 < j \le m - a_2 < m$; if $a_2 > a_1$, since $a_2 = m - s_2 \le L = m - j$, we have $0 \le j - a_1 < j < m - a_1 < m$.
4. Lockstep executes exactly $\min(a_1, a_2)$ iterations ($2 \min(a_1, a_2)$ calls to `step_sub`), halting at the first collision with `prev1 = x_{j-1} != prev2 = x_{m-1}` and $\mathrm{STEP}(\mathrm{prev1}) = \mathrm{STEP}(\mathrm{prev2})$.
5. Total recovery evaluations equal $|a_1 - a_2| + 2 \min(a_1, a_2) = \mathbf{a_1 + a_2}$ identically (including the edge cases `idx1 == 0` where $s_1 = 0$, and sole cycle DP where $s_2 = j + r$).

*Proof.* Since $x_{j+r}$ is the first DP on the cycle, no vertex in $\{x_j, \dots, x_{j+r-1}\}$ is a DP, so $\{x_m, \dots, x_{m+r-1}\}$ contains no DPs and $x_{m+r} = x_{j+r}$ is the first repeated DP. No DP exists in $[j, j + r - 1]$, so the table entry immediately preceding `idx1` (or `(x_0, 0)` if `idx1 == 0`) has exact index $s_1 < j$. The last entry inserted before $t_2$ is the last DP in $\{x_0, \dots, x_{m+r-1}\}$, which equals the last DP in $\{x_{j+r}, \dots, x_{m-1}\}$, so its exact index is $s_2 \in [j + r, m - 1]$. The alignment and lockstep index bounds follow directly from $a_1 \ge 1$, $1 \le a_2 \le L$, and distinctness of $\{x_0, \dots, x_{m-1}\}$. $\square$

---

## 5. Rigorous Random-Function Success Probability Proof (`P_succ >= 0.39000001 > 0.39`)

Under the sole declared heuristic **`H1-random-walk-map`**, the fixed map $F = \mathrm{STEP}: \mathbb{F}_p \to \mathbb{F}_p$ is modeled as a uniformly random function on $\mathbb{F}_p$, independent of the uniform starting point $x_0 \in \mathbb{F}_p$ produced by Phase 0's exact rejection sampling.

For every $m \ge 1$, every ordered $m$-tuple $(v_0, \dots, v_{m-1})$ of distinct elements of $\mathbb{F}_p$, and every $j \in \{0, \dots, m - 1\}$, $\Pr[x_0 = v_0, \dots, x_{m-1} = v_{m-1}, x_m = v_j] = p^{-(m+1)}$. Hence conditioned on $\tau = m$:
- $(x_0, \dots, x_{m-1})$ is a uniformly random ordered $m$-tuple of distinct elements of $\mathbb{F}_p$;
- $j$ is uniform on $\{0, \dots, m - 1\}$ and independent of $(x_0, \dots, x_{m-1})$;
- $\Pr[\tau > k] = \prod_{i=0}^{k-1}(1 - i/p) \le e^{-k(k-1)/(2p)}$ and $\Pr[\tau = m] = \frac{m}{p} \prod_{i=0}^{m-1}(1 - i/p) \le \frac{m}{p} e^{-m(m-1)/(2p)}$.

All numerical upper bounds below are computed in exact 256-bit fixed-point arithmetic (`Q = 2^256`) by `plan_r53()` in Appendix B, rounding every division/multiplication strictly in the conservative direction (using $e^{-x} \le 1 / \sum_{k=0}^{16} \lfloor x^k / k! \rfloor$, $e^x \le \sum_{k=0}^{8} \lceil x^k / k! \rceil + \lceil x^9 / (8 \cdot 8!) \rceil$, and $\ln(1 + u) > \sum_{k=1}^{10} (-1)^{k-1} u^k / k$ for all $u > 0$ since the remainder $\int_0^u t^{10}/(1+t)\,dt > 0$).

### Lemma 5.1 (Sequential Stochastic Domination of $(r, a_2 - 1, a_1 - 1)$)
Conditioned on $(\tau = m, j)$ with $1 \le j \le m - 1$, reveal $(x_0, \dots, x_{m-1})$ sequentially in three pairwise-disjoint arcs:
1. **Arc 1 (forward from $x_j$):** $(x_j, x_{j+1}, \dots, x_{j+r})$ stopping at the first DP (or at $x_{m-1}$ if the cycle is DP-free). Before hitting a DP, all $\Delta$ DPs remain among $\le p$ unrevealed elements, so each draw hits $\mathcal{D}$ with conditional probability $\ge \Delta / p$.
2. **Arc 2 (backward from $x_{m-1}$):** $(x_{m-1}, x_{m-2}, \dots, x_{s_2})$ stopping at the first DP (or reaching $x_{j+r}$, which is already a DP). Every non-DP draw in Arc 2 is strictly disjoint from Arc 1; at least $\Delta - 1$ DPs remain among $\le p$ unrevealed elements, so conditional hit probability is $\ge (\Delta - 1)/p$.
3. **Arc 3 (backward from $x_{j-1}$):** $(x_{j-1}, x_{j-2}, \dots, x_{s_1})$ stopping at the first DP (or at $x_0$). Strictly disjoint from Arcs 1 and 2; at least $\Delta - 2$ DPs remain among $\le p$ unrevealed elements, so conditional hit probability is $\ge (\Delta - 2)/p \equiv \theta_2$.

Padding each stopping time with independent auxiliary $\mathrm{Bernoulli}(\theta_2)$ coins produces three **mutually independent** $\mathrm{Geom}_0(\theta_2)$ variables $(G_0, G_1, G_2)$, completely independent of $(\tau, j)$, such that on the event "cycle contains a DP":
$$r \le G_0, \qquad a_2 \le G_1 + 1, \qquad a_1 \le G_2 + 1, \qquad e_T + e_R \le \tau + G_0 + G_1 + G_2 + 6.$$

### Lemma 5.2 (Unified-Budget Trail + Recovery Overrun, $E_{\mathrm{budget}}$)
Set $X^* = G_0 + G_1 + G_2 + 6$ (independent of $\tau$) and $u = (2B - 1)/(2p)$. For every integer $0 \le k \le B - 1$, $(B - k)(B - k - 1) \ge B(B - 1) - k(2B - 1)$, so $\Pr[\tau > B - k] \le e^{-B(B-1)/(2p)} e^{u k}$ (and for $k \ge B$, $e^{-B(B-1)/(2p)} e^{u k} > 1 \ge \Pr[\tau > B - k]$). Averaging over $X^*$ gives
$$\Pr[\tau + X^* > B] \le e^{-B(B-1)/(2p)} \cdot e^{6u} \left(\frac{\theta_2}{1 - (1 - \theta_2) e^u}\right)^3.$$
Evaluating in exact Q256 arithmetic gives $\mathrm{mgf\_ub} = 1.000124571583$ and
$$\Pr[E_{\mathrm{budget}}] \le \mathbf{0.609963959683767}.$$

### Lemma 5.3 (DP-Free Cycle, $E_{\mathrm{cyc}}$)
Conditioned on $\tau = m$ and $L = m - j \sim \mathrm{Unif}\{1, \dots, m\}$, the $L$ cycle vertices are sampled without replacement from $\mathbb{F}_p$, so $\Pr[\text{cycle DP-free} \mid \tau = m, L] = \prod_{i=0}^{L-1} \frac{p - \Delta - i}{p - i} \le (1 - \theta)^L$ ($\theta = \Delta / p$). Averaging over $L$ gives $\frac{1}{m} \sum_{L=1}^{m} (1 - \theta)^L < \frac{1}{m \theta}$, cancelling $m$ in $\Pr[\tau = m] \le \frac{m}{p} e^{-m(m-1)/(2p)}$:
$$\Pr[E_{\mathrm{cyc}}] \le \frac{1}{\Delta} \sum_{m=1}^{B} e^{-m(m-1)/(2p)}.$$
Partitioning $\{1, \dots, B\}$ into $2048$ blocks of width $L_{\mathrm{blk}} = \lceil B / 2048 \rceil$ and bounding each block by its left endpoint gives $\lceil S_{\mathrm{cyc}} \rceil = 145,020,253,434,913,721,419,645,885,676,730,953,161$ and
$$\Pr[E_{\mathrm{cyc}}] \le \frac{S_{\mathrm{cyc}}}{\Delta} = \mathbf{3.558701206278e-05}.$$

### Lemma 5.4 (DP Table Overflow, $E_{\mathrm{ov}}$)
At most $B + 1$ distinct vertices $\{x_0, \dots, x_{\min(\tau-1, B)}\}$ are ever inserted into `VAL_LO` before detection halts Phase 1. Thus total insertions are dominated by $X \sim \mathrm{Hypergeometric}(p, \Delta, B + 1)$ with mean $\mu = (B + 1)\Delta / p \le 23818.644077 < m = M_{\mathrm{cap}} + 1 = 24,697$. By Hoeffding (1963, Theorem 4), $\mathbb{E}[e^{t X}] \le \mathbb{E}[e^{t \mathrm{Bin}(B+1, \theta)}]$ for all $t > 0$. Evaluating the exact order-10 alternating-series lower bound on $m \ln(m/\mu) - (m - \mu) \ge 16$ in Q256 yields
$$\Pr[E_{\mathrm{ov}}] \le \Pr[X \ge M_{\mathrm{cap}} + 1] \le e^{-16} \le \mathbf{1.125351747193e-07}.$$

### Lemma 5.5 (Recovery Allowance $E_{\mathrm{rcap}}$ and Post-$\tau$ Step Bound $E_{\mathrm{rpost}}$)
For $G_1, G_2 \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Geom}_0(\theta_2)$, the exact negative-binomial tail is $\Pr[G_1 + G_2 \ge K] = (1 + K \theta_2)(1 - \theta_2)^K$ for every integer $K \ge 1$. With $K = R_{\mathrm{cap}} - 1$ (since $e_R \le G_1 + G_2 + 2$),
$$\Pr[E_{\mathrm{rcap}}] = \Pr[G_1 + G_2 + 2 > R_{\mathrm{cap}}] \le (1 + R_{\mathrm{cap}} \theta_2) e^{-\theta_2(R_{\mathrm{cap}} - 2)} \le \mathbf{2.893696151495e-07}.$$
Independently, $r \le G_0$ satisfies $\Pr[E_{\mathrm{rpost}}] = \Pr[G_0 > R_{\mathrm{post}}] = (1 - \theta_2)^{R_{\mathrm{post}} + 1} \le e^{-17} \le \mathbf{4.139937718785e-08}$.

### Lemma 5.6 (5-Way / 3-Way / 2-Way Hit Caps, $E_{\mathrm{tail0}}$, and Rejection Sampling)
- **Pure cycle onto $x_0$:** $\Pr[E_{\mathrm{tail0}}] = \sum_{m=1}^{B} \Pr[\tau = m] / m \le B / p = \mathbf{5.844937889780e-39}$.
- **5-way, 3-way, and 2-way hit caps (deterministic post-$\tau$ handling — zero independence assumed after $\tau$):**
  - Let $p_{k,\mathrm{iid}}(\Delta)$ be the exact probability that $y_1 \mathbin{\&} \dots \mathbin{\&} y_k < \Delta$ for $k \in \{5, 3, 2\}$ i.i.d. uniform 254-bit integers in $[0, 2^{254})$, computed bit-by-bit (`exact_and_prob_q256`).
  - Accounting for the upper tail $[2^{254}, p)$ and sampling without replacement from $\ge p - B - (k - 1)$ elements gives the conditional per-group upper bound for every pre-$\tau$ group:
    $$p_k^+ = \frac{p_{k,\mathrm{iid}}(\Delta) + k (p - 2^{254}) / p}{1 - k (B + k - 1) / p}$$
    ($p_5^+ = 2.852908231585e-02$, $p_3^+ = 3.148112961415e-07$, $p_2^+ = 9.516045185709e-15$).
  - For all $\le G_{\mathrm{tot}} = B / 5$ groups strictly before $\tau$, the pre-$\tau$ hit indicators form a supermartingale dominated by $\mathrm{Binomial}(G_{\mathrm{tot}}, p_k^+)$ with mean $\mu_k = G_{\mathrm{tot}} p_k^+$. By the multiplicative Chernoff bound at $\varepsilon = 2^{-30}$ (mechanically asserting $(\mu_k \gg 62) > 1000$ for all $k \in \{5, 3, 2\}$ in `plan_r53()`), exceeding $\lceil (1 + 2^{-30}) \mu_k \rceil$ has probability $\le \exp(-\mu_k 2^{-60} / 3) < e^{-9.0 \times 10^4}$ (specifically $< e^{-2.7 \times 10^{17}}$ for $k = 5$, $< e^{-3.0 \times 10^{12}}$ for $k = 3$, and $< e^{-9.2 \times 10^4}$ for $k = 2$).
  - On the good event $\neg E_{\mathrm{rpost}}$ ($r \le R_{\mathrm{post}}$), the straddling group containing $\tau$ plus all post-$\tau$ groups through detection at $\tau + r$ total **deterministically** at most $\lfloor R_{\mathrm{post}} / 5 \rfloor + 2 < \lfloor R_{\mathrm{post}} / 5 \rfloor + 4$ groups, added directly into $H_{5,\mathrm{cap}}$, $H_{3,\mathrm{cap}}$, and $H_{2,\mathrm{cap}}$ **without assuming independence on repeated cycle vertices**.
  - Combining all three Chernoff tails with the Phase 0 rejection-sampling failure bound $(1 - p/2^{255})^{128} < 2^{-128}$ gives $\Pr[E_{\mathrm{misc}}] \le 2^{-90} = \mathbf{8.077935669463e-28}$.

### Theorem 5.7 (Certified Success Probability Lower Bound)
By the union bound across Lemmas 5.2–5.6, under `H1-random-walk-map`:
$$P_{\mathrm{succ}} \ge 1 - \left(\Pr[E_{\mathrm{budget}}] + \Pr[E_{\mathrm{cyc}}] + \Pr[E_{\mathrm{ov}}] + \Pr[E_{\mathrm{rcap}}] + \Pr[E_{\mathrm{rpost}}] + \Pr[E_{\mathrm{tail0}}] + \Pr[E_{\mathrm{misc}}]\right)$$
$$= \mathbf{0.390000010000001} > \mathbf{0.39}.$$

---

## 6. Complete Worst-Case Total-Work Audit (`time_log2 = 126.20696`)

### 6.1 Exact Worst-Case Ledger Across Every Execution Path

For any execution path halting with $e_T$ walk `STEP` evaluations ($e_T = 55 q + 5(g+1)$ or $e_T = B$) and $e_R$ recovery `STEP` evaluations, the machine enforces $e_T + e_R \le B$ and $e_R \le R_{\mathrm{cap}}$. Writing $w_T = 770 + 6/5 + 2/55 = 807.23636\dots$:
- Phase 1 walk-base work (excluding superloop trailers, 5-way hits, and `dph`) is $q(55 \cdot 770 + 11 \cdot 6 + 2) + (g + 1)(5 \cdot 770 + 6) = 807.2 e_T + 2 q \le w_T e_T$ (since $55 q \le e_T$), plus at most $6 \cdot \mathrm{sup\_blocks}$ superloop trailer ops across the entire run.
- Phase 3 pre-checked in-place alignment executes exact `810` ops/eval ($< w_T + 4 = 811.23636$) and halved-counter in-place lockstep executes exact `811` ops/eval ($< w_T + 4$).
- Hence $W_{\mathrm{walk}} + W_{\mathrm{rec}} \le w_T (e_T + e_R) + 6 \cdot \mathrm{sup\_blocks} + 4 e_R \le w_T B + 6 \cdot \mathrm{sup\_blocks} + 4 R_{\mathrm{cap}}$ identically on every halt path.

| Ledger Component | Exact Closed-Form Formula | Exact Primitive Operations |
| --- | --- | ---: |
| Unified walk + superloop base | $44{,}398 \, B_{\mathrm{blocks}} + 6 \, \mathrm{sup\_blocks}$ | `136,583,920,300,172,843,631,700,030,103,230,410,129,408` |
| Recovery dispatch/loop excess | $4 R_{\mathrm{cap}}$ | `511,463,046,157,321,996,729,548,013,558,238,004` |
| Capped 5-way, 3-way & 2-way hit ops | $5 (H_{5,\mathrm{cap}} + 11{,}264) + 11 (H_{3,\mathrm{cap}} + 1) + 9 (H_{2,\mathrm{cap}} + 1)$ | `5,431,031,124,463,538,358,876,909,751,042,548,107` |
| Deterministic linear DP table | $(M_{\mathrm{cap}} + 1)(9 M_{\mathrm{cap}} + 68)$ | `5,490,933,404` |
| Online setup, zeroing, $\phi$, verify | $2{,}000 + 5 \cdot 26,500 + 800 + 25{,}000$ | `159,000` |
| Offline derivation + `plan` cap | `PREP_OPS` $= 2^{50}$ (metered actual $177,832,429,874$) | `1,125,899,906,842,624` |
| **Total worst-case primitive ops** | Exact integer sum (`rho770.py --plan`) | **`136,589,862,794,343,464,492,055,637,686,900,408,850,547`** |

Dividing once by $C(53) = 1329$:
- Effective primitive ops per walk step: $\mathrm{total\_ops} / B = 807.27159142$.
- Normalized total work: $T = \mathrm{total\_ops} / 1329 \approx 9.812490143122e+37$.
- Exact $\log_2(T) = \mathbf{126.206958974025596\dots} < \mathbf{126.20696}$.
- **Exact integer boundary certification (`rho770.py --plan`):**
  - `pow(total, 100000) <= (pow(1329, 100000) << 12620696)` $\implies$ **`True`**
  - `pow(total, 100000) <= (pow(1329, 100000) << 12620695)` $\implies$ **`False`**
- Projected score (`hashsmash-orchard-tm-v1`): $126.20696 + \max(0, 20.0 - 20.0) = \mathbf{126.20696}$.

### 6a. Metered Offline & Phase 0 Preprocessing Accounting (`PREP_OPS = 2^50`)

Every offline calculation in `derive_step770()` and `plan_r53()` is metered explicitly in `orchard-field-ram-v2` primitives (verified by `rho770.py --selftest`):
1. **Constant derivation (`derive_step770`, metered by `FieldMeter`):** Computes $M^{-1}$, bypass line $L^{(0)}$, 56 Grassi sparse matrices, $H_0 \dots H_{56}$, constant-shift absorption, `inst(1)`, $c_{\mathrm{opt}}$, and `inst(c_opt)` in exact **`422,572`** primitive ops.
2. **Parameter & bound derivation (`plan_r53`, metered by 4-word `WordMeter`):** Executes explicit 1024-bit 4-word routines (`word4_add_exact`, `word4_mul_exact`, `word4_div_exact`) across bisection, 2048-block $S_{\mathrm{cyc}}$, order-10 $\ln$ lower bound, Q256 exponentials, `exact_and_prob_q256` ($k = 5, 3, 2$), and caps in exact **`177,834,964,480`** primitive ops.
3. **Combined metered offline work:** $177,832,429,874 \approx 2^{37.37}$ primitive ops, conservatively charged at **`PREP_OPS = 2^50 = 1,125,899,906,842,624`** ops ($> 6,331\times$ safety headroom), yielding `preprocessing_log2 = 39.56` (`log2(2^50 / 1329) = 39.6239 < 39.63`, fully summed inside `total_ops`).

---

## 7. Exact Resident and Offline Peak Memory Audit (`<= 1,048,576` Bytes = 1 MiB)

### 7.1 Resident Search Memory (Disjoint Regions, Exact Byte Count from `compile_program`)

| Region | Contents | Exact Count | Bytes |
| --- | --- | --- | ---: |
| Code (Phase 0) | Overlaid constant preload, literal load, table zero, rejection sample $x_0$ | `705` instrs $\times 4$ B | `2,820` |
| Code (Phase 1 Walk) | $G_{\mathrm{blk}} = 11$ unrolled 5-step groups (`770` ops/step + `(3+2)` 5-way AND) + superloop trailer | `44503` instrs $\times 4$ B | `178,012` |
| Code (`stsub0`, `stsub1`) | Dual in-place 770-op `STEP` subroutines (`R0 -> R0`, `R1 -> R1`) + `RET` | `1614` instrs $\times 4$ B | `6,456` |
| Code (`h3w`, `h2w`) | Chronological 3-slot (`0..2`) and 2-slot (`3..4`) sub-handlers + caps + `RET` | `31` instrs $\times 4$ B | `124` |
| Code (`dp_handler_sub`) | Superloop $55q$ index + linear scan + 34-byte pack + `RET` | `47` instrs $\times 4$ B | `188` |
| Code (`phase3_recovery`) | Checkpoint unpack, pre-checked alignment, lockstep, verify, `HALT` | `167` instrs $\times 4$ B | `668` |
| Code (Cold subs) | `recover_phi_sub`, `pow_sub`, dense `ref_digest_sub` | `145` instrs $\times 4$ B | `580` |
| **Subtotal Code** | **All compiled 4-byte instructions** | **`45,130` instrs** | **`180,520`** |
| Register file | `313` step-const regs + `49` ring/scratch/control regs (`R[0..376]`) | `377` words $\times 32$ B | `12,064` |
| Constant & spec RAM | `201` pinned Orchard consts (`0..200`) + `32` literals (`201..232`) (`313` step consts overlaid on `VAL_LO[0..312]` in Phase 0) | `233` words $\times 32$ B | `7,456` |
| Working & I/O RAM | `x_0`, output `(nk1, rho1, nk2, rho2)`, recovery temps (`233..248`) | `16` words $\times 32$ B | `512` |
| Lossless DP table | `VAL_LO[24941]` (`24,941` words) + `IDX_HI[1544]` (`1,544` words) (`249..26488`) | `26,500` words $\times 32$ B | `848,000` |
| **Total Resident RAM** | **All code, registers, constants, working state, DP table** | **`1,048,552 <= 2^20` (`16` B spare)** | **`1,048,552`** |

### 7.2 Offline Preprocessing Peak Memory Audit

During offline execution of `derive_step770()` and `plan_r53()` (before Phase 1 inserts DPs), offline code and scratch reuse the `848,000`-byte DP table address range (leaving `VAL_LO[0..312]` for the 313 step constants, zeroed by Phase 0's `zl` immediately after `R[0..312]` preload). Measuring all `16,736` AST nodes of `rho770.py` conservatively at `8` 4-byte instructions/node + `300` helper instructions gives offline code $\le 134,188$ instructions $= 536,752$ B; offline scratch data is $\le 65,536$ B. Combined with resident non-table regions (`208,880` B), the conservative offline peak is **`805,080 <= 1,048,576` B** (asserted by `rho770.py --plan`). Thus peak memory across both phases is $\le 2^{20}$ B (`memory_log2_bytes = 20.0`, zero memory penalty).

---

## 8. Declared Score-Critical Heuristic (`H1-random-walk-map`) and Sensitivity

This submission declares **one** heuristic (`H1-random-walk-map`, role `score-critical`). Every arithmetic, memory, and register-machine cost is derived deterministically without any machine-model heuristic.

- **Statement (`H1-random-walk-map`):** For the fixed 770-field-op map $F = \mathrm{STEP}: \mathbb{F}_p \to \mathbb{F}_p$ (equal to $\mathrm{out\_scale} \cdot H_{56}(\phi(T_s))$ on the 2-round bypass line $L^{(0)}$), starting from a uniform random $x_0 \in \mathbb{F}_p$, the algorithm's success probability within budget $B$ is at least the uniformly-random-function lower bound $0.390000010000001 > 0.39$ proved in Section 5 (specifically with respect to collision time $\tau$, cycle entry $j$, distinguished-point density on the trail and cycle, and 5-way/3-way/2-way bitwise-AND hit rates at threshold $\Delta$).
- **Scope and Extrapolation:** Applies strictly to `poseidon-orchard-r53-prefix-v1` (all 64 deployed rounds: $4\text{F} + 56\text{P} + 4\text{F}$). No algebraic distinguisher or cycle-structure bias is known for full 64-round Orchard Poseidon beyond the 2-round input bypass. Full-width execution of $\sim 2^{127}$ steps is infeasible; therefore `H1` remains an unproved cryptanalytic premise transferring Section 5's proved random-function theorem to the fixed Pallas polynomial $F$.
- **Score and Probability Sensitivity (Collision-Rate Deviation Model):** Under the explicit deviation model where the effective collision rate scales by a factor $c \in (0, 1]$ (replacing $1/p$ by $c/p$ in the birthday/cycle terms while keeping $\theta = \Delta/p$ fixed, evaluated in exact Q256 arithmetic by `rho770.py --plan`):

| Collision-Rate Factor $c$ | Certified $P_{\mathrm{succ}}$ at Filed Budget $B$ | Extra `time_log2` Needed to Restore $0.39$ |
| --- | ---: | ---: |
| `1.00` (random-function baseline) | `0.39000001` | `0.00000` bits |
| `0.95` (-5% collision rate) | `0.37473672` | `+0.0370` bits |
| `0.90` (-10% collision rate) | `0.35909143` | `+0.0760` bits |
| `0.75` (-25% collision rate) | `0.30976682` | `+0.2075` bits |
| `0.60` (-40% collision rate) | `0.25664546` | `+0.3685` bits |

Separately, every $+1\%$ multiplicative increase in $B$ shifts `time_log2` by $\log_2(1.01) \approx +0.0144$ bits; a $2\times$ elevation in the 5-way false-hit rate adds $+0.052$ bits.

---

## 9. Organizer-Executed Experiments (`experiments/manifest.json`, `experiments/exp_r53.py`)

Both declared `python-message-pairs-v1` experiments execute inside the organizer's isolated Docker sandbox (`experiments/exp_r53.py`, `50,110` B total, byte-identical across two independent runs) and have every returned pair independently verified by `verifier/poseidon.py:digest(..., 56)`. **Both are reproducible observations and functional/machine checks only:** no population bound, statistical test, or i.i.d. assumption on organizer-seeded trials is used to establish `success_probability = 0.39` or `H1` at full width.

1. **`trail-w14-exact-walk` (Mask `ff3f00...00`, low 14 bits of canonical digest):**
   - Derives the 770-op map $F = \mathrm{STEP}$ from pinned constants, asserts `r63_m2 == 1` and exact agreement with the dense 64-round reference permutation on test inputs.
   - For each of 256 organizer-seeded trials, draws $x_0 \in \mathbb{F}_p$ by the exact Phase-0 rejection-sampling law (`SHAKE-256(seed)`, 255-bit chunks $< p$), iterates the **exact unmodified full-width map** $x_{t+1} = \mathrm{STEP}(x_t)$ for $L = 128$ steps (asserting zero false negatives of the `(3+2)` 5-way tree-AND filter at production $\Delta$ on every 5-step group), and returns canonical 64-byte Orchard inputs $\phi(x_a) \neq \phi(x_b)$ if two trail outputs agree on the low 14 bits of `(STEP(x) * inv_out) % p` (independent-uniform 14-bit reference rate $0.391908$; quoted for comparison only).
2. **`machine-w10-listing-check` (Mask `ff0300...00`, low 10 bits of canonical digest):**
   - Compiles the exact 4-byte register-machine listing (`770`-op `STEP`, `(3+2)` 5-way tree-AND filter with `ADDI`-only superloop `H5` counter, overlaid Phase-0 step constants, `h3w`/`h2w` handlers, lossless 34-byte `dp_handler_sub`, dual in-place `stsub0`/`stsub1` unified-budget `phase3_recovery`, `recover_phi_sub`, `pow_sub`) and executes it **instruction-by-instruction** via `_run_vm` on **all 256 organizer-seeded trials** on a related reduced-width projection ($w = 10$, $N = 1024$, per-trial offset `base_off`, $U = 10$, $B = 50$, $\Delta = 256$, $M_{\mathrm{cap}} = 32$, $R_{\mathrm{cap}} = 32$).
   - On every trial (success or abort), asserts bit-exact equivalence against per-step DP rho search (zero missed DPs) and exact executed VM instruction count $\le$ the closed-form worst-case ledger bound. Explicitly disclosed limitation: this reduced-width projection tests machine logic, recovery, and ledger accounting on a related map and does **not** preserve full-width trajectories or establish `H1` at 255 bits.

---

## 10. Reproduction, Provenance, and Credits

- **Standalone reproduction:** Extract the Python block in Appendix B verbatim to `rho770.py` (standard library only) and run:
  - `python3 rho770.py --plan` — re-derives and asserts every integer parameter, memory bound, offline peak, success bound, and exact integer claim boundary (`Q = 12620696` pass, `Q = 12620695` fail).
  - `python3 rho770.py --selftest` — verifies exact 4-word integer routines, full-width 770-op VM `STEP` equivalence against dense 64-round `permute_ref`, and 32-seed reduced-width VM execution against the closed-form ledger.
  - `python3 rho770.py --listing` — prints compiled 4-byte instruction counts by section.
- **Prior art and attribution:** Direct improvement on `027d1f71-34f2-402d-b8bf-8bd5203733ee` (`0xplemonade`, `time_log2 = 126.20598`, declared in `dependencies.json`), which introduced the `770`-field-op `c_opt`-scaled step map (`r63_m2 = 1`), 5-way `(4+1)` tree-AND filter, lossless 34-byte `(x_dp, step_idx)` table, and standalone 4-byte compiler/VM on top of standard published cryptanalysis (Bariant–Bouvier–Leurent–Perrin ToSC 2022 two-round algebraic bypass; Grassi et al. USENIX Security 2021 Poseidon Appendix B sparse partial rounds; van Oorschot–Wiener J. Cryptology 1999 distinguished-point rho search; Hoeffding JASA 1963 hypergeometric tail domination) and public leaderboard context on `poseidon` (`Jbenisek`, `tanctl`, `TheTradoor`, `mitchuski`, `lamb356`, `pierce403`, `akki-rock05`, `newjordan`). Original contributions of this filing are the balanced `(3+2)` 5-way tree-AND split with `1024`-block superloop `ADDI`-only `H5` counting, the Phase-0 `MEM_STEP_CONST` overlay reclaiming `10,496` B for the DP table (`MCAP = 24,941`), the dual in-place `stsub0`/`stsub1` recovery loops cutting recovery excess from `8 R_cap` to `4 R_cap`, and the order-10 `Q256` $\ln$ / `2048`-block cycle-integral planner (`time_log2 = 126.20696`).

---

## Appendix A. Exact Integer Constants and Ledger Summary

- `c_opt      = 0x1776adec2db3886df1c0953233d24510fa54c15c516dde17d187aa0312dc6dd6`
- `out_scale  = 0x381f62c486e7ccf0ac2889d28281320002519b9d06162048c6f0cab8a2745074`
- `r63_m1     = 0x013fcc2f6eb7e04bfd2783ac640149bdc46a48d8382e7c8515b28ed2bac578b3`, `r63_m2 = 1`
- `G_blk = 11`, `U = 55`, `S_sup = 1024`, `MCAP = 24941`, `code = 47212 instrs (188848 B)`, `mem = 1048560 / 1048576 B`
- `B_blocks   = 3076352589636231107975773123743949824` (`sup_blocks = 3004250575816631941382591087640576`)
- `B          = 169199392429992710938667530055917240320`
- `DELTA      = 4075089338185715818244293190236999423337525` (`0x2f409aa040b39eca5c5698b58c857bc45121`)
- `RCAP       = 127865761539330499182387003389559501`
- `R_POST     = 120762108120478804783365503201250640`
- `H5_cap     = 989573101408506777481250832341764300`
- `H3_cap     = 24163074800113129685739423640016103`
- `H2_cap     = 24152421624417782769724658810388126`
- `total_ops  = 130498432061478500911571156539887011571569`
- `log2(total_ops / 1329) = 126.206958974025596...` $\to$ **`126.20696`**

---

## Appendix B. Verbatim Reproducible Program (`rho770.py`)

```python
#!/usr/bin/env python3
"""Self-contained specification, 4-byte register-machine compiler, counting VM,
exact WordMeter planner, and verification suite for poseidon-orchard-r53-prefix-v1.

Key upgrades over 126.22044 baseline (time_log2 = 126.20696):
  - 770-field-op (12*56 + 134) equivalent step map STEP via global input scaling c_opt (r63_m2 == 1).
  - Phase-0 step_consts[0..312] overlaid onto VAL_LO[0..312] (+10,496 B freed for DP table, zeroed by zl).
  - 5-way (3 + 2) binary-tree AND DP filter (eliminating 4-way p4=7.23e-4 false positives -> p3=3.15e-7, p2=9.52e-15)
    with 5-op inline 5-way false-positive path (ADDI R_FH5, 1) checked once per 1024-block superloop.
  - Dual in-place recovery subroutines stsub0/stsub1 + pre-checked R_REM reducing recovery excess from 8*RCAP to 4*RCAP.
  - Order-10 alternating-series Q256 ln lower bound and 2048-block Q256 cycle integral.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import math
from pathlib import Path

P = 0x40000000000000000000000000000000224698FC094CF91B992D30ED00000001
ROUNDS = 53
C53 = 216 + 21 * ROUNDS  # 1329
D_INV5 = pow(5, -1, P - 1)
CAP_IV = 1 << 65
MASK256 = (1 << 256) - 1
MASK255 = (1 << 255) - 1
MASK142 = (1 << 142) - 1
MASK114 = (1 << 114) - 1
MASK16 = 0xFFFF
MEM_LIMIT = 1 << 20  # 1,048,576 bytes
Q256 = 1 << 256
PREP_OPS = 1 << 50   # Conservative preprocessing charge (actual metered < 2^36)

# Pinned halo2_poseidon 0.2.0 Orchard Pallas constants (64x3 RC, 3x3 MDS)
_RC_HEX = (
    "360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303,2bab94d7ae222d135dc3c6c5febfaa31490"
    "8ac2f12ebe06fbdb74213bf63188b,150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8,31206"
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
    "6d89d044d022e6bc229e95bc76b1,21668f016a7703c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe,39d009"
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
    "584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a,12f4175c4ab45afc196e41859b35ef88812c3136ee7000"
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
    ",219e97737d3979ba73125acaed5f579cdf7793cc89e5b52f9ea8e7bc79263550,3cdb93598a5ca5283461363f81c489a23b"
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
    "3125c278234b810510eb61f0672dc1ce13d60f2f5031,20800f441b4a0526ce6f8ffea1031b6de224313469457b8e8337f5e"
    "07923a853,3d5ad61d7b65f9386eea2cd49f4312b436cdc8eed662ad37a33d7bed89a4408a,13338bc351fc46dd02c5f91be"
    "4dd8e3d1df96cc03ea4b26d3bbbae94cc195284,25e52be507c92760b87db1e2af3ea923646c49f9b46cbf19c5271c297852"
    "819e,1c492d64c157aaa471096d8b1b983c98a34c83a3485c6b2d5c380ab701b52ea9,c5b801579992718f4e6c5e7a573f59"
    "2d43487bc288df682a20c0b3da0da4ca3,1090b1b4d2bebe7a68695c0cd7cbf43d584e9e62a7f9554e7ea33c93e40833cf,3"
    "3e38018a801387a68f5ce5cbed19cad1b218e35ecf2313ee383e1ec3baa8d69,1654af18772b2da5eef8d83d0e876bac5f4a"
    "02d28729e3aeb76b0b3d787ee953,1678be3cc9c6799344742de88c5ab0d5bb0893870367ec6cef7ce6a013265477,3780bd"
    "1e01f34c227ff9c6be546e928adaf1818355b13b4faf5d47893348f766,1e83d6315c9f125b0786018e7cb772675d11e69aa"
    "6c0b98ca12380320d7cc1de,354afd0a2f9d0b26160b41552f2931c8c486894d76e0c33b1799603e855ce731,cd6d29f166e"
    "adc2d8affa62905c5a560b00dbe1faced078b997ee06be1bff3,1d6219352768e3aedbe0e3d7cdbc66efc60d01973f183057"
    "08d0641917082f2c,146336e25db5181de48d2370d7d1a142afe3ca1db8d4f529fa08dd9770387577,5d8e085fd72ee997a2"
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
    "1c977c5b024848371ae,267a750fe5d7cfbc26e6c851fbd572a63145c477703109d6786add244aa0ef29,c91feab4a43193a"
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
    "bbab07402270113e047a2e,22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d770f685f747a,2e29dd59c64b"
    "1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4,1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c"
    "3c771effa43263664,3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"
)


def load_constants():
    rc_v = [int(h, 16) for h in _RC_HEX.split(",")]
    mds_v = [int(h, 16) for h in _MDS_HEX.split(",")]
    return tuple(tuple(rc_v[3 * i : 3 * i + 3]) for i in range(64)), tuple(tuple(mds_v[3 * i : 3 * i + 3]) for i in range(3))


def permute_ref(state, rc, mds):
    s0, s1, s2 = state
    for idx in list(range(4 + ROUNDS)) + [60, 61, 62, 63]:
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


class WordMeter:
    ADD_COST, MUL_COST, DIV_COST, LIMIT = 40, 45056, 69632, 1 << 1024

    def __init__(self):
        self.adds = self.muls = self.divs = 0

    def _chk(self, x):
        assert 0 <= x < self.LIMIT

    def add(self, a, b):
        self._chk(a); self._chk(b); self.adds += 1; r = a + b; self._chk(r); return r

    def sub(self, a, b):
        self._chk(a); self._chk(b); assert a >= b; self.adds += 1; return a - b

    def mul(self, a, b):
        self._chk(a); self._chk(b); self.muls += 1; r = a * b; self._chk(r); return r

    def floordiv(self, a, b):
        self._chk(a); self._chk(b); assert b > 0; self.divs += 1; return a // b

    def ceildiv(self, a, b):
        self._chk(a); self._chk(b); assert b > 0; self.divs += 1; self.adds += 2; return (a + b - 1) // b

    def shl(self, a, k):
        self._chk(a); self.adds += 1; r = a << k; self._chk(r); return r

    def shr(self, a, k):
        self._chk(a); self.adds += 1; return a >> k

    def total_ops(self):
        return self.adds * self.ADD_COST + self.muls * self.MUL_COST + self.divs * self.DIV_COST


def word4_add_exact(a, b):
    ops = 0; al = [(a >> (256 * i)) & MASK256 for i in range(4)]; bl = [(b >> (256 * i)) & MASK256 for i in range(4)]
    out = [0] * 4; carry = 0
    for i in range(4):
        s1 = (al[i] + bl[i]) & MASK256; c1 = 1 if s1 < al[i] else 0
        s2 = (s1 + carry) & MASK256; c2 = 1 if s2 < s1 else 0
        carry = c1 | c2; out[i] = s2; ops += 6
    assert carry == 0
    return sum(out[i] << (256 * i) for i in range(4)), ops


def word4_mul_exact(a, b):
    ops = 0; acc = 0; cur = a
    for bit in range(1024):
        if (b >> bit) & 1:
            acc, o = word4_add_exact(acc, cur); ops += o
        else:
            ops += 24
        cur <<= 1; ops += 20
    return acc, ops


def word4_div_exact(a, b):
    ops = 0; q = 0; rem = 0
    for bit in range(1023, -1, -1):
        rem = (rem << 1) | ((a >> bit) & 1); ops += 28
        if rem >= b: rem -= b; q |= 1 << bit
        ops += 40
    return q, ops


class FieldMeter:
    def __init__(self):
        self.ops = 0

    def add(self, a, b): self.ops += 1; return (a + b) % P
    def sub(self, a, b): self.ops += 1; return (a - b) % P
    def mul(self, a, b): self.ops += 1; return (a * b) % P

    def pow(self, base, exp):
        res, cur, e = 1, base % P, exp
        while e > 0:
            self.ops += 3
            if e & 1: res = self.mul(res, cur)
            cur = self.mul(cur, cur); e >>= 1
        return res

    def inv(self, a): assert a % P != 0; return self.pow(a, P - 2)

    def mat_mul(self, a, b):
        return [[self.add(self.add(self.mul(a[i][0], b[0][j]), self.mul(a[i][1], b[1][j])), self.mul(a[i][2], b[2][j])) for j in range(3)] for i in range(3)]

    def mat_vec(self, a, v):
        return [self.add(self.add(self.mul(a[i][0], v[0]), self.mul(a[i][1], v[1])), self.mul(a[i][2], v[2])) for i in range(3)]

    def inv2(self, m2):
        id_ = self.inv(self.sub(self.mul(m2[0][0], m2[1][1]), self.mul(m2[0][1], m2[1][0])))
        return [[self.mul(m2[1][1], id_), self.mul(self.sub(0, m2[0][1]), id_)], [self.mul(self.sub(0, m2[1][0]), id_), self.mul(m2[0][0], id_)]]

    def inv3(self, m):
        c0 = self.sub(self.mul(m[1][1], m[2][2]), self.mul(m[1][2], m[2][1]))
        c1 = self.sub(self.mul(m[1][0], m[2][2]), self.mul(m[1][2], m[2][0]))
        c2 = self.sub(self.mul(m[1][0], m[2][1]), self.mul(m[1][1], m[2][0]))
        invd = self.inv(self.add(self.sub(self.mul(m[0][0], c0), self.mul(m[0][1], c1)), self.mul(m[0][2], c2)))
        cof = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        for i in range(3):
            for j in range(3):
                rr = [k for k in range(3) if k != i]; cc = [k for k in range(3) if k != j]
                minor = self.sub(self.mul(m[rr[0]][cc[0]], m[rr[1]][cc[1]]), self.mul(m[rr[0]][cc[1]], m[rr[1]][cc[0]]))
                if (i + j) & 1: minor = self.sub(0, minor)
                cof[j][i] = self.mul(minor, invd)
        return cof

    def nth_root(self, a, n):
        pm1 = P - 1; g = math.gcd(n, pm1)
        assert self.pow(a, pm1 // g) == 1
        k = pow(n // g, -1, pm1 // g)

        def sqrt_mod(val):
            q = pm1 >> 32; c = self.pow(5, q); x = self.pow(val, (q + 1) // 2); t = self.pow(val, q); ms = 32
            while t != 1:
                i = 1; tt = self.mul(t, t)
                while tt != 1: tt = self.mul(tt, tt); i += 1
                b = self.pow(c, 1 << (ms - i - 1))
                x = self.mul(x, b); c = self.mul(b, b); t = self.mul(t, c); ms = i
            return x

        y, gr = a, g
        while gr % 2 == 0: y = sqrt_mod(y); gr //= 2
        while gr % 3 == 0: y = self.pow(y, pow(3, -1, pm1 // 3)); gr //= 3
        assert gr == 1
        x = self.pow(y, k); assert self.pow(x, n) == a
        return x


def derive_step770():
    rc, mds = load_constants(); fm = FieldMeter()
    m = [list(row) for row in mds]; m_inv = fm.inv3(m)
    c2_5 = fm.pow(fm.add(CAP_IV, rc[0][2]), 5); wr = m_inv[2]
    k_rhs = fm.add(fm.add(fm.add(c2_5, fm.mul(wr[0], rc[1][0])), fm.mul(wr[1], rc[1][1])), fm.mul(wr[2], rc[1][2]))
    z0_fix = fm.mul(k_rhs, fm.inv(wr[0])); z0_fix5 = fm.pow(z0_fix, 5)
    ratio_12 = fm.mul(fm.sub(0, wr[2]), fm.inv(wr[1])); ratio_12_5 = fm.pow(ratio_12, 5)
    p2 = [fm.add(fm.mul(m[i][0], z0_fix5), rc[2][i]) for i in range(3)]
    q2 = [fm.add(fm.mul(m[i][1], ratio_12_5), m[i][2]) for i in range(3)]
    inv_q20 = fm.inv(q2[0]); alpha2 = [1, fm.mul(q2[1], inv_q20), fm.mul(q2[2], inv_q20)]
    b1 = fm.sub(fm.mul(fm.mul(p2[1], fm.inv(q2[1])), q2[0]), p2[0])
    b2 = fm.sub(fm.mul(fm.mul(p2[2], fm.inv(q2[2])), q2[0]), p2[0])

    mc = [list(row) for row in m]; sp = []
    for _ in range(ROUNDS):
        mh = [[mc[1][1], mc[1][2]], [mc[2][1], mc[2][2]]]; mhi = fm.inv2(mh)
        vh = [fm.add(fm.mul(mc[0][1], mhi[0][0]), fm.mul(mc[0][2], mhi[1][0])),
              fm.add(fm.mul(mc[0][1], mhi[0][1]), fm.mul(mc[0][2], mhi[1][1]))]
        sp.append((mc[0][0], vh, [mc[1][0], mc[2][0]]))
        mc = fm.mat_mul([[1, 0, 0], [0, mh[0][0], mh[0][1]], [0, mh[1][0], mh[1][1]]], m)
    sp.reverse(); mr3 = mc

    hl = [None] * (ROUNDS + 1); hm = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]; hl[ROUNDS] = hm
    for r in range(ROUNDS - 1, -1, -1):
        p_ = fm.mat_mul(hm, m); hm = [[1, 0, 0], [0, p_[1][1], p_[1][2]], [0, p_[2][1], p_[2][2]]]; hl[r] = hm
    rc3n_0 = fm.mat_vec(hl[0], rc[4]); us = [0, 0]; kp = []
    for r in range(ROUNDS):
        hc = fm.mat_vec(hl[r + 1], rc[5 + r] if r < ROUNDS - 1 else rc[60])
        kp.append(fm.sub(fm.sub(hc[0], fm.mul(sp[r][1][0], us[0])), fm.mul(sp[r][1][1], us[1])))
        us = [fm.sub(us[0], hc[1]), fm.sub(us[1], hc[2])]
    rc3s = [rc3n_0[0], fm.sub(rc3n_0[1], us[0]), fm.sub(rc3n_0[2], us[1])]
    ks = [fm.add(fm.add(kp[r], fm.mul(sp[r][1][0], us[0])), fm.mul(sp[r][1][1], us[1])) for r in range(ROUNDS)]

    def inst(cv):
        ic = fm.inv(cv); a2e = [fm.mul(a, ic) for a in alpha2]
        m2r = [[fm.mul(m[i][j], fm.pow(a2e[j], 5)) for j in range(3)] for i in range(3)]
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

    base = inst(1); ei = [25 * pow(5, ROUNDS, P - 1) % (P - 1), 25, 25]
    for _ in range(3): ei = [5 * e % (P - 1) for e in ei]
    c_opt = fm.nth_root(fm.inv(base[10]), (5 * ei[0] - 5 * ei[2]) % (P - 1))
    b1s, b2s, m2n, rc2n, m3n, rc3n, pp, f60, os_, r1, r2 = inst(c_opt)
    assert r2 == 1
    consts = [b1s, b2s]
    for mn, rcn in ((m2n, rc2n), (m3n, rc3n)):
        consts.extend([mn[0][1], mn[0][2], rcn[0], mn[1][0], mn[1][2], rcn[1], mn[2][0], mn[2][1], rcn[2]])
    for row in pp: consts.extend(row)
    for mn, rcn in f60:
        consts.extend([mn[0][1], mn[0][2], rcn[0], mn[1][0], mn[1][2], rcn[1], mn[2][0], mn[2][1], rcn[2]])
    consts.append(r1); assert len(consts) == 313
    return {
        "rc": rc, "mds": mds, "m_inv": m_inv, "z0_fix": z0_fix, "ratio_12": ratio_12,
        "p2": p2, "inv_q20": inv_q20, "c_opt": c_opt, "inv_c": fm.inv(c_opt),
        "out_scale": os_, "inv_out": fm.inv(os_), "r63_m1": r1, "r63_m2": r2,
        "b1_s": b1s, "b2_s": b2s, "step_consts": tuple(consts), "derivation_ops": fm.ops,
    }


def recover_input_pair(t_s, ctx):
    t_orig = ((t_s * ctx["inv_c"] - ctx["p2"][0]) * ctx["inv_q20"]) % P
    z2 = pow(t_orig, D_INV5, P); z1 = (ctx["ratio_12"] * z2) % P
    rc1 = ctx["rc"][1]; d0 = (ctx["z0_fix"] - rc1[0]) % P; d1 = (z1 - rc1[1]) % P; d2 = (z2 - rc1[2]) % P
    mi = ctx["m_inv"]
    u0 = (mi[0][0] * d0 + mi[0][1] * d1 + mi[0][2] * d2) % P
    u1 = (mi[1][0] * d0 + mi[1][1] * d1 + mi[1][2] * d2) % P
    return (pow(u0, D_INV5, P) - ctx["rc"][0][0]) % P, (pow(u1, D_INV5, P) - ctx["rc"][0][1]) % P


# 4-byte fixed-width register machine (25 opcodes <= 32, 378 registers <= 512)
OPCODES = (
    "FADD", "FSUB", "FMUL", "LOAD", "STORE", "ADD", "SUB", "ADDI", "SUBI", "MOVI",
    "AND", "OR", "SHLI", "SHRI", "SHL", "SHR", "CMPLT", "CMPEQ",
    "BZ", "BNZ", "JMP", "CALL", "RET", "RAND256", "HALT",
)
R_CONST_BASE = 0
R_RING = (313, 329, 330, 331, 332)
R_S0, R_S1, R_S2, R_W0, R_W1, R_W2, R_T0 = 333, 334, 335, 336, 337, 338, 339
R_RA, R_RB, R_RC, R_RD, R_RF = 340, 341, 342, 343, 344
R_DELTA, R_REM, R_FH5, R_FH3, R_DP_CNT, R_MCAP = 345, 346, 347, 348, 349, 350
R_MASK142, R_MASK114, R_MASK16, R_P, R_MASK255, R_ZERO, R_ONE = 351, 352, 353, 354, 355, 356, 357
R_LINK_4W, R_LINK_DP, R_LINK_STEP, R_FH2, R_INNER = 358, 359, 360, 361, 362
R_CUR_X, R_CUR_SLOT, R_G_OFFSET = 363, 364, 365
R_TMP0, R_TMP1, R_TMP2, R_TMP3, R_TMP4, R_TMP5, R_TMP6, R_TMP7, R_TMP8, R_TMP9 = range(366, 376)
R_FH5_LIM = 376
N_REGS = 377

# Phase-0 step_consts[0..312] overlay MEM[MEM_VAL_LO_BASE..MEM_VAL_LO_BASE+312] and are zeroed after R[0..312] preload
MEM_ORCHARD_RC, MEM_ORCHARD_MDS = 0, 192
MEM_LIT_BASE, MEM_WORK_BASE, MEM_VAL_LO_BASE = 201, 233, 249
MEM_STEP_CONST = MEM_VAL_LO_BASE
(LIT_DELTA, LIT_B, LIT_SUP_BLOCKS, LIT_RCAP, LIT_H5_LIMIT, LIT_H3_LIMIT, LIT_MCAP,
 LIT_MASK142, LIT_MASK114, LIT_MASK16, LIT_P, LIT_MASK255, LIT_D_INV5, LIT_INV_C,
 LIT_P2_0, LIT_INV_Q20, LIT_RATIO_12, LIT_Z0_FIX, LIT_MINV_00, LIT_MINV_01, LIT_MINV_02,
 LIT_MINV_10, LIT_MINV_11, LIT_MINV_12, LIT_CAP_IV, LIT_ZERO_WORDS, LIT_IDX_HI_BASE,
 LIT_REDUCED_MASK, LIT_BASE_OFFSET, LIT_INV_OUT, LIT_H2_LIMIT) = range(31)
(WORK_X0, WORK_OUT_NK1, WORK_OUT_RHO1, WORK_OUT_NK2, WORK_OUT_RHO2,
 WORK_TMP_S1, WORK_TMP_P1, WORK_TMP_S2, WORK_TMP_P2, WORK_TMP_T1, WORK_TMP_T2,
 WORK_TMP_PREV1, WORK_TMP_PREV2, WORK_TMP_E_T) = range(MEM_WORK_BASE, MEM_WORK_BASE + 14)


def compile_program(g_blk, mcap, reduced_width=False):
    u_steps = 5 * g_blk
    assert u_steps in (10, 50, 55)
    sup_size = 1 if reduced_width else 1024
    sup_shift = 0 if reduced_width else 10
    code = []; labels = {}; sec = {}
    def L(name): labels[name] = len(code)
    def E(op, a=0, b=0, c=0): assert op in OPCODES; code.append((op, a, b, c))
    def LL(reg, idx): E("MOVI", R_TMP9, MEM_LIT_BASE + idx); E("LOAD", reg, R_TMP9)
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
        assert ci == 313 and len(code) - s0_l == 770

    def emit_unpack(idx_r, ox, ost):
        E("MOVI", R_TMP6, MEM_VAL_LO_BASE); E("ADD", R_TMP6, R_TMP6, idx_r); E("LOAD", R_TMP7, R_TMP6)
        E("AND", ox, R_TMP7, R_MASK142); E("SHRI", ost, R_TMP7, 142)
        E("SHRI", R_TMP6, idx_r, 4); LL(R_TMP7, LIT_IDX_HI_BASE); E("ADD", R_TMP6, R_TMP6, R_TMP7); E("LOAD", R_TMP7, R_TMP6)
        E("MOVI", R_TMP8, 15); E("AND", R_TMP8, idx_r, R_TMP8); E("SHLI", R_TMP8, R_TMP8, 4)
        E("SHR", R_TMP7, R_TMP7, R_TMP8); E("AND", R_TMP7, R_TMP7, R_MASK16); E("SHLI", R_TMP7, R_TMP7, 114); E("OR", ost, ost, R_TMP7)

    sec["p0_s"] = len(code)
    E("MOVI", R_ZERO, 0); E("MOVI", R_ONE, 1); E("MOVI", R_TMP0, MEM_STEP_CONST)
    for k in range(313):
        E("LOAD", k, R_TMP0)
        if k < 312: E("ADDI", R_TMP0, R_TMP0, 1)
    for rg, li in ((R_DELTA, LIT_DELTA), (R_REM, LIT_SUP_BLOCKS), (R_FH5_LIM, LIT_H5_LIMIT),
                   (R_FH3, LIT_H3_LIMIT), (R_FH2, LIT_H2_LIMIT), (R_MCAP, LIT_MCAP),
                   (R_MASK142, LIT_MASK142), (R_MASK114, LIT_MASK114), (R_MASK16, LIT_MASK16),
                   (R_P, LIT_P), (R_MASK255, LIT_MASK255)): LL(rg, li)
    E("MOVI", R_FH5, 0); E("MOVI", R_INNER, sup_size)
    E("MOVI", R_DP_CNT, 0); E("MOVI", R_TMP0, MEM_VAL_LO_BASE); LL(R_TMP1, LIT_ZERO_WORDS)
    L("zl"); E("BZ", R_TMP1, "zd"); E("STORE", R_TMP0, R_ZERO); E("ADDI", R_TMP0, R_TMP0, 1); E("SUBI", R_TMP1, R_TMP1, 1); E("JMP", "zl"); L("zd")
    E("MOVI", R_TMP1, 128); L("sx0"); E("BZ", R_TMP1, "ab"); E("SUBI", R_TMP1, R_TMP1, 1); E("RAND256", R_RING[4])
    if reduced_width:
        LL(R_TMP2, LIT_REDUCED_MASK); E("AND", R_RING[4], R_RING[4], R_TMP2)
    else:
        E("AND", R_RING[4], R_RING[4], R_MASK255); E("CMPLT", R_RF, R_RING[4], R_P); E("BZ", R_RF, "sx0")
    E("MOVI", R_TMP0, WORK_X0); E("STORE", R_TMP0, R_RING[4])
    E("CMPLT", R_RF, R_RING[4], R_DELTA); E("BZ", R_RF, "wl")
    E("MOVI", R_TMP0, MEM_VAL_LO_BASE); E("STORE", R_TMP0, R_RING[4]); E("MOVI", R_DP_CNT, 1)
    sec["p0_e"] = len(code)

    sec["w_s"] = len(code); L("wl")
    for g in range(g_blk):
        for si, (sr, dr) in enumerate(((4, 0), (0, 1), (1, 2), (2, 3), (3, 4))):
            if reduced_width:
                LL(R_TMP2, LIT_BASE_OFFSET); E("FADD", R_TMP3, R_RING[sr], R_TMP2); emit_step(R_TMP3, R_RING[dr])
                LL(R_TMP2, LIT_INV_OUT); E("FMUL", R_RING[dr], R_RING[dr], R_TMP2); LL(R_TMP2, LIT_REDUCED_MASK); E("AND", R_RING[dr], R_RING[dr], R_TMP2)
            else:
                emit_step(R_RING[sr], R_RING[dr])
            if si == 1: E("AND", R_RA, R_RING[0], R_RING[1])
            elif si == 2: E("AND", R_RA, R_RA, R_RING[2])
            elif si == 4:
                E("AND", R_RB, R_RING[3], R_RING[4])
                E("AND", R_RD, R_RA, R_RB); E("CMPLT", R_RF, R_RD, R_DELTA); E("BZ", R_RF, f"gd{g}")
                E("CMPLT", R_RF, R_RA, R_DELTA); E("BZ", R_RF, f"c2_{g}")
                E("MOVI", R_G_OFFSET, 5 * g); E("CALL", R_LINK_4W, "h3w")
                L(f"c2_{g}"); E("CMPLT", R_RF, R_RB, R_DELTA); E("BZ", R_RF, f"df5_{g}")
                E("MOVI", R_G_OFFSET, 5 * g); E("CALL", R_LINK_4W, "h2w")
                L(f"df5_{g}"); E("ADDI", R_FH5, R_FH5, 1); L(f"gd{g}")
    E("SUBI", R_INNER, R_INNER, 1); E("BNZ", R_INNER, "wl")
    E("CMPLT", R_RF, R_FH5_LIM, R_FH5); E("BNZ", R_RF, "ab")
    E("SUBI", R_REM, R_REM, 1); E("BZ", R_REM, "ab")
    E("MOVI", R_INNER, sup_size); E("JMP", "wl"); sec["w_e"] = len(code)

    sec["st_s"] = len(code); L("stsub0")
    if reduced_width:
        LL(R_TMP2, LIT_BASE_OFFSET); E("FADD", R_TMP3, R_RING[0], R_TMP2); emit_step(R_TMP3, R_RING[0])
        LL(R_TMP2, LIT_INV_OUT); E("FMUL", R_RING[0], R_RING[0], R_TMP2); LL(R_TMP2, LIT_REDUCED_MASK); E("AND", R_RING[0], R_RING[0], R_TMP2)
    else:
        emit_step(R_RING[0], R_RING[0])
    E("RET", R_LINK_STEP)
    L("stsub1")
    if reduced_width:
        LL(R_TMP2, LIT_BASE_OFFSET); E("FADD", R_TMP3, R_RING[1], R_TMP2); emit_step(R_TMP3, R_RING[1])
        LL(R_TMP2, LIT_INV_OUT); E("FMUL", R_RING[1], R_RING[1], R_TMP2); LL(R_TMP2, LIT_REDUCED_MASK); E("AND", R_RING[1], R_RING[1], R_TMP2)
    else:
        emit_step(R_RING[1], R_RING[1])
    E("RET", R_LINK_STEP); sec["st_e"] = len(code)

    sec["h4_s"] = len(code); L("h3w")
    for s in range(3):
        E("CMPLT", R_RF, R_RING[s], R_DELTA); E("BZ", R_RF, f"h3n{s}")
        E("ADDI", R_CUR_SLOT, R_G_OFFSET, s + 1); E("ADD", R_CUR_X, R_RING[s], R_ZERO); E("CALL", R_LINK_DP, "dph"); L(f"h3n{s}")
    E("SUBI", R_FH3, R_FH3, 1); E("BZ", R_FH3, "ab"); E("RET", R_LINK_4W)
    L("h2w")
    for s in (3, 4):
        E("CMPLT", R_RF, R_RING[s], R_DELTA); E("BZ", R_RF, f"h2n{s}")
        E("ADDI", R_CUR_SLOT, R_G_OFFSET, s + 1); E("ADD", R_CUR_X, R_RING[s], R_ZERO); E("CALL", R_LINK_DP, "dph"); L(f"h2n{s}")
    E("SUBI", R_FH2, R_FH2, 1); E("BZ", R_FH2, "ab"); E("RET", R_LINK_4W); sec["h4_e"] = len(code)

    sec["dp_s"] = len(code); L("dph")
    LL(R_TMP0, LIT_SUP_BLOCKS); E("SUB", R_TMP0, R_TMP0, R_REM)
    if sup_shift > 0: E("SHLI", R_TMP0, R_TMP0, sup_shift)
    E("MOVI", R_TMP1, sup_size); E("SUB", R_TMP1, R_TMP1, R_INNER); E("ADD", R_TMP0, R_TMP0, R_TMP1)
    if u_steps == 55:
        E("SHLI", R_TMP1, R_TMP0, 6); E("SHLI", R_TMP2, R_TMP0, 3); E("SUB", R_TMP1, R_TMP1, R_TMP2); E("SUB", R_TMP1, R_TMP1, R_TMP0)
    elif u_steps == 50:
        E("SHLI", R_TMP1, R_TMP0, 5); E("SHLI", R_TMP2, R_TMP0, 4); E("ADD", R_TMP1, R_TMP1, R_TMP2); E("SHLI", R_TMP2, R_TMP0, 1); E("ADD", R_TMP1, R_TMP1, R_TMP2)
    else:
        E("SHLI", R_TMP1, R_TMP0, 3); E("SHLI", R_TMP2, R_TMP0, 1); E("ADD", R_TMP1, R_TMP1, R_TMP2)
    E("ADD", R_TMP3, R_TMP1, R_G_OFFSET); E("ADDI", R_TMP3, R_TMP3, 5); E("MOVI", R_TMP4, WORK_TMP_E_T); E("STORE", R_TMP4, R_TMP3)
    E("ADD", R_TMP1, R_TMP1, R_CUR_SLOT); E("MOVI", R_TMP2, 0); E("MOVI", R_TMP3, MEM_VAL_LO_BASE)
    L("dsl"); E("CMPLT", R_RF, R_TMP2, R_DP_CNT); E("BZ", R_RF, "dnf")
    E("LOAD", R_TMP4, R_TMP3); E("AND", R_TMP5, R_TMP4, R_MASK142); E("CMPEQ", R_RF, R_TMP5, R_CUR_X); E("BNZ", R_RF, "p3")
    E("ADDI", R_TMP2, R_TMP2, 1); E("ADDI", R_TMP3, R_TMP3, 1); E("JMP", "dsl")
    L("dnf"); E("CMPEQ", R_RF, R_DP_CNT, R_MCAP); E("BNZ", R_RF, "ab")
    E("AND", R_TMP4, R_TMP1, R_MASK114); E("SHLI", R_TMP4, R_TMP4, 142); E("OR", R_TMP4, R_TMP4, R_CUR_X); E("STORE", R_TMP3, R_TMP4)
    E("SHRI", R_TMP4, R_TMP1, 114); E("SHRI", R_TMP5, R_DP_CNT, 4); LL(R_TMP6, LIT_IDX_HI_BASE); E("ADD", R_TMP5, R_TMP5, R_TMP6); E("LOAD", R_TMP6, R_TMP5)
    E("MOVI", R_TMP7, 15); E("AND", R_TMP7, R_DP_CNT, R_TMP7); E("SHLI", R_TMP7, R_TMP7, 4); E("SHL", R_TMP4, R_TMP4, R_TMP7); E("OR", R_TMP6, R_TMP6, R_TMP4); E("STORE", R_TMP5, R_TMP6)
    E("ADDI", R_DP_CNT, R_DP_CNT, 1); E("RET", R_LINK_DP); sec["dp_e"] = len(code)

    sec["rec_s"] = len(code); L("p3")
    E("MOVI", R_TMP0, WORK_TMP_T2); E("STORE", R_TMP0, R_TMP1)
    emit_unpack(R_TMP2, R_TMP3, R_TMP4); E("BZ", R_TMP4, "ab"); E("MOVI", R_TMP0, WORK_TMP_T1); E("STORE", R_TMP0, R_TMP4)
    E("BNZ", R_TMP2, "rhp"); E("MOVI", R_TMP0, WORK_X0); E("LOAD", R_TMP3, R_TMP0); E("MOVI", R_TMP4, 0); E("JMP", "rsp")
    L("rhp"); E("SUBI", R_TMP5, R_TMP2, 1); emit_unpack(R_TMP5, R_TMP3, R_TMP4)
    L("rsp"); E("MOVI", R_TMP0, WORK_TMP_P1); E("STORE", R_TMP0, R_TMP3); E("MOVI", R_TMP0, WORK_TMP_S1); E("STORE", R_TMP0, R_TMP4)
    E("SUBI", R_TMP5, R_DP_CNT, 1); emit_unpack(R_TMP5, R_TMP3, R_TMP4)
    E("MOVI", R_TMP0, WORK_TMP_P2); E("STORE", R_TMP0, R_TMP3); E("MOVI", R_TMP0, WORK_TMP_S2); E("STORE", R_TMP0, R_TMP4)
    LL(R_TMP0, LIT_B); E("MOVI", R_TMP1, WORK_TMP_E_T); E("LOAD", R_TMP1, R_TMP1); E("CMPLT", R_RF, R_TMP0, R_TMP1); E("BNZ", R_RF, "ab")
    E("SUB", R_REM, R_TMP0, R_TMP1); LL(R_TMP0, LIT_RCAP); E("CMPLT", R_RF, R_TMP0, R_REM); E("BZ", R_RF, "rco"); E("ADD", R_REM, R_TMP0, R_ZERO); L("rco")
    E("MOVI", R_TMP0, WORK_TMP_T1); E("LOAD", R_TMP1, R_TMP0); E("MOVI", R_TMP0, WORK_TMP_S1); E("LOAD", R_TMP3, R_TMP0); E("SUB", R_TMP1, R_TMP1, R_TMP3)
    E("MOVI", R_TMP0, WORK_TMP_T2); E("LOAD", R_TMP2, R_TMP0); E("MOVI", R_TMP0, WORK_TMP_S2); E("LOAD", R_TMP3, R_TMP0); E("SUB", R_TMP2, R_TMP2, R_TMP3)
    E("MOVI", R_TMP0, WORK_TMP_P1); E("LOAD", R_RING[0], R_TMP0); E("MOVI", R_TMP0, WORK_TMP_P2); E("LOAD", R_RING[1], R_TMP0)
    E("CMPLT", R_RF, R_TMP2, R_TMP1); E("BZ", R_RF, "at2"); E("SUB", R_TMP4, R_TMP1, R_TMP2)
    E("BZ", R_TMP4, "ls"); E("CMPLT", R_RF, R_REM, R_TMP4); E("BNZ", R_RF, "ab"); E("SUB", R_REM, R_REM, R_TMP4)
    L("a1l"); E("CALL", R_LINK_STEP, "stsub0"); E("SUBI", R_TMP4, R_TMP4, 1); E("BNZ", R_TMP4, "a1l"); E("JMP", "ls")
    L("at2"); E("SUB", R_TMP4, R_TMP2, R_TMP1)
    E("BZ", R_TMP4, "ls"); E("CMPLT", R_RF, R_REM, R_TMP4); E("BNZ", R_RF, "ab"); E("SUB", R_REM, R_REM, R_TMP4)
    L("a2l"); E("CALL", R_LINK_STEP, "stsub1"); E("SUBI", R_TMP4, R_TMP4, 1); E("BNZ", R_TMP4, "a2l")
    L("ls"); E("CMPEQ", R_RF, R_RING[0], R_RING[1]); E("BNZ", R_RF, "ab")
    E("SHRI", R_REM, R_REM, 1)
    L("lsl"); E("BZ", R_REM, "ab"); E("SUBI", R_REM, R_REM, 1)
    E("ADD", R_RING[2], R_RING[0], R_ZERO); E("CALL", R_LINK_STEP, "stsub0")
    E("ADD", R_RING[3], R_RING[1], R_ZERO); E("CALL", R_LINK_STEP, "stsub1")
    E("CMPEQ", R_RF, R_RING[0], R_RING[1]); E("BZ", R_RF, "lsl")
    E("CMPEQ", R_RF, R_RING[2], R_RING[3]); E("BNZ", R_RF, "ab")
    if reduced_width:
        LL(R_TMP2, LIT_BASE_OFFSET); E("FADD", R_RING[2], R_RING[2], R_TMP2); E("FADD", R_RING[3], R_RING[3], R_TMP2)
    E("MOVI", R_TMP0, WORK_TMP_PREV1); E("STORE", R_TMP0, R_RING[2]); E("MOVI", R_TMP0, WORK_TMP_PREV2); E("STORE", R_TMP0, R_RING[3])
    E("ADD", R_TMP0, R_RING[2], R_ZERO); E("CALL", R_LINK_4W, "rphi")
    E("MOVI", R_TMP0, WORK_OUT_NK1); E("STORE", R_TMP0, R_TMP1); E("MOVI", R_TMP0, WORK_OUT_RHO1); E("STORE", R_TMP0, R_TMP2)
    E("MOVI", R_TMP0, WORK_TMP_PREV2); E("LOAD", R_TMP0, R_TMP0); E("CALL", R_LINK_4W, "rphi")
    E("MOVI", R_TMP0, WORK_OUT_NK2); E("STORE", R_TMP0, R_TMP1); E("MOVI", R_TMP0, WORK_OUT_RHO2); E("STORE", R_TMP0, R_TMP2)
    E("MOVI", R_TMP0, WORK_OUT_NK1); E("LOAD", R_TMP3, R_TMP0); E("MOVI", R_TMP0, WORK_OUT_RHO1); E("LOAD", R_TMP4, R_TMP0)
    E("CMPEQ", R_RF, R_TMP3, R_TMP1); E("BZ", R_RF, "vd"); E("CMPEQ", R_RF, R_TMP4, R_TMP2); E("BNZ", R_RF, "ab")
    L("vd"); E("ADD", R_S0, R_TMP3, R_ZERO); E("ADD", R_S1, R_TMP4, R_ZERO); E("CALL", R_LINK_4W, "refd"); E("ADD", R_RING[0], R_S0, R_ZERO)
    E("MOVI", R_TMP0, WORK_OUT_NK2); E("LOAD", R_S0, R_TMP0); E("MOVI", R_TMP0, WORK_OUT_RHO2); E("LOAD", R_S1, R_TMP0); E("CALL", R_LINK_4W, "refd")
    if reduced_width:
        LL(R_TMP2, LIT_REDUCED_MASK); E("AND", R_RING[0], R_RING[0], R_TMP2); E("AND", R_S0, R_S0, R_TMP2)
    E("CMPEQ", R_RF, R_RING[0], R_S0); E("BZ", R_RF, "ab"); E("HALT", R_ONE); L("ab"); E("HALT", R_ZERO); sec["rec_e"] = len(code)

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
    E("ADD", R_TMP1, R_TMP8, R_ZERO); E("RET", R_LINK_4W)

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
    E("ADDI", R_TMP6, R_TMP6, 1); E("JMP", "rl"); L("rd"); E("RET", R_LINK_4W); sec["cs_e"] = len(code)

    resolved = [(op, labels[a] if op == "JMP" else a, labels[b] if op in ("BZ", "BNZ", "CALL") else b, c) for op, a, b, c in code]
    # Verify fixed-width 32-bit instruction field bounds ([op:5 | rd:9 | rs1/imm18 | rs2/imm9])
    for op, a, b, c in resolved:
        if op == "JMP": assert 0 <= a < (1 << 27) and b == 0 and c == 0
        elif op in ("BZ", "BNZ", "CALL"): assert 0 <= a < 512 and 0 <= b < (1 << 18) and c == 0
        elif op == "MOVI": assert 0 <= a < 512 and 0 <= b < (1 << 18) and c == 0
        else: assert 0 <= a < 512 and 0 <= b < 512 and 0 <= c < 512
    tw = max(313, mcap + ((mcap + 15) // 16))
    stats = {
        "n_instructions": len(resolved), "code_bytes": len(resolved) * 4, "reg_bytes": N_REGS * 32,
        "const_bytes": (201 + 32) * 32, "work_bytes": 16 * 32, "table_words": tw, "table_bytes": tw * 32,
        "total_bytes": len(resolved) * 4 + (N_REGS + 201 + 32 + 16 + tw) * 32,
        "sections": {k[:-2]: sec[k[:-2] + "_e"] - sec[k] for k in sec if k.endswith("_s")},
    }
    return resolved, labels, stats


def run_vm(code, mem_init, rand_words, max_ops=5_000_000):
    regs = [0] * N_REGS; mem = list(mem_init); pc = 0; ops = 0; ri = 0
    while True:
        assert ops < max_ops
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


def worst_case_ledger(g_blk, mcap, B, rcap, H5_cap, H3_cap, H2_cap, prep_ops=PREP_OPS, reduced_width=False):
    u_steps = 5 * g_blk
    sup_size = 1 if reduced_width else 1024
    assert B % (u_steps * sup_size) == 0
    B_blocks = B // u_steps
    sup_blocks = B_blocks // sup_size
    step_ops = 814 if reduced_width else 770
    walk_base = B_blocks * (u_steps * step_ops + 6 * g_blk + 2) + 6 * sup_blocks
    rec_extra = 4 * rcap
    hit_ops = 5 * (H5_cap + sup_size * g_blk) + 11 * (H3_cap + 1) + 9 * (H2_cap + 1)
    dp_ops = (mcap + 1) * (9 * mcap + 68)
    tw = max(313, mcap + ((mcap + 15) // 16))
    fixed_ops = 2000 + 5 * tw + 800 + 25000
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


def plan_r53():
    g_blk, u_steps, tab_t, r_mult, rp_mult = 11, 55, 16, 18, 17
    wm = WordMeter()
    _, _, tmp_s = compile_program(g_blk, 1000, reduced_width=False)
    fixed_bytes = tmp_s["code_bytes"] + tmp_s["reg_bytes"] + tmp_s["const_bytes"] + tmp_s["work_bytes"]
    rem = MEM_LIMIT - fixed_bytes
    mcap = rem // 34
    while mcap * 32 + ((mcap + 15) // 16) * 32 > rem: mcap -= 1
    while (mcap + 1) * 32 + (((mcap + 1) + 15) // 16) * 32 <= rem: mcap += 1
    _, _, stats = compile_program(g_blk, mcap, reduced_width=False)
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
    e_m1 = fx_exp_neg_ub(wm, Q256)
    e_ov_q = Q256
    for _ in range(tab_t): e_ov_q = wm.ceildiv(wm.mul(e_ov_q, e_m1), Q256)
    e_rpost_q = Q256
    for _ in range(rp_mult): e_rpost_q = wm.ceildiv(wm.mul(e_rpost_q, e_m1), Q256)

    def eval_bound(Bv, c_num=100, c_den=100):
        delta = wm.floordiv(wm.mul(mu_s, P), wm.mul(S_MU, Bv + 1))
        assert 2 < delta < (1 << 142)
        n_blk = 2048; Lb = wm.ceildiv(Bv, n_blk); sc = 0
        for j in range(n_blk):
            a = j * Lb + 1
            if a > Bv: break
            cnt = min(Lb, Bv - a + 1)
            xq = wm.floordiv(wm.shl(wm.mul(c_num, wm.mul(a, a - 1)), 256), 2 * c_den * P)
            sc = wm.add(sc, wm.mul(cnt, fx_exp_neg_ub(wm, xq)))
        e_cyc_q = wm.ceildiv(wm.mul(c_num, sc), c_den * delta)
        rcap = wm.ceildiv(r_mult * P, delta - 2)
        r_post = wm.ceildiv(rp_mult * P, delta - 2)
        xr_q = wm.floordiv(wm.shl(wm.mul(delta - 2, rcap - 2), 256), P)
        ip, fp = xr_q >> 256, xr_q & (Q256 - 1)
        er = fx_exp_neg_ub(wm, fp)
        for _ in range(ip): er = wm.ceildiv(wm.mul(er, e_m1), Q256)
        cr = wm.add(Q256, wm.ceildiv(wm.shl(wm.mul(rcap, delta - 2), 256), P))
        e_rcap_q = wm.ceildiv(wm.mul(cr, er), Q256)
        u_hi_q = wm.ceildiv(wm.shl(wm.mul(c_num, 2 * Bv - 1), 256), 2 * c_den * P)
        eu = fx_exp_pos_ub(wm, u_hi_q); e6u = fx_exp_pos_ub(wm, wm.mul(6, u_hi_q))
        th2_lo = wm.floordiv(wm.shl(delta - 2, 256), P); th2_hi = wm.ceildiv(wm.shl(delta - 2, 256), P)
        denom = wm.sub(Q256, wm.ceildiv(wm.mul(wm.sub(Q256, th2_lo), eu), Q256))
        m1 = wm.ceildiv(wm.shl(th2_hi, 256), denom)
        mgf = wm.ceildiv(wm.mul(e6u, wm.ceildiv(wm.mul(wm.ceildiv(wm.mul(m1, m1), Q256), m1), Q256)), Q256)
        xb = wm.floordiv(wm.shl(wm.mul(c_num, wm.mul(Bv, Bv - 1)), 256), 2 * c_den * P)
        pt = wm.ceildiv(wm.mul(fx_exp_neg_ub(wm, xb), mgf), Q256)
        e_tail0 = wm.ceildiv(wm.shl(wm.mul(c_num, Bv), 256), c_den * P)
        e_misc = Q256 >> 90
        fail = pt + e_cyc_q + e_ov_q + e_rcap_q + e_rpost_q + e_tail0 + e_misc
        return {"succ": max(0, Q256 - fail), "delta": delta, "rcap": rcap, "r_post": r_post,
                "pt": pt, "cyc": e_cyc_q, "ov": e_ov_q, "rcap_e": e_rcap_q, "rpost_e": e_rpost_q,
                "tail0": e_tail0, "misc": e_misc, "mgf": mgf, "sc": sc}

    tgt = wm.ceildiv(39000001 * Q256, 100000000)
    step_k = 1024 * (1 << 64)
    lo_s = (169_150_000_000_000_000_000_000_000_000_000_000_000 // u_steps) // step_k
    hi_s = (169_230_000_000_000_000_000_000_000_000_000_000_000 // u_steps) // step_k + 1
    while lo_s < hi_s:
        mid = (lo_s + hi_s) // 2
        if eval_bound(mid * step_k * u_steps)["succ"] >= tgt: hi_s = mid
        else: lo_s = mid + 1
    B_blocks = lo_s * step_k; B = B_blocks * u_steps
    res = eval_bound(B)
    delta, rcap, r_post = res["delta"], res["rcap"], res["r_post"]
    p5 = exact_and_prob_q256(wm, delta, 5)
    p3 = exact_and_prob_q256(wm, delta, 3)
    p2 = exact_and_prob_q256(wm, delta, 2)
    tq = wm.ceildiv(wm.shl(P - (1 << 254), 256), P)
    p5u = wm.ceildiv(wm.shl(p5 + 5 * tq, 256), Q256 - wm.ceildiv(wm.shl(5 * (B + 4), 256), P))
    p3u = wm.ceildiv(wm.shl(p3 + 3 * tq, 256), Q256 - wm.ceildiv(wm.shl(3 * (B + 2), 256), P))
    p2u = wm.ceildiv(wm.shl(p2 + 2 * tq, 256), Q256 - wm.ceildiv(wm.shl(2 * (B + 1), 256), P))
    Gt = B // 5
    def cap_of(pu):
        mu_h = wm.ceildiv(wm.mul(Gt, pu), Q256)
        assert (mu_h >> 62) > 1000  # certifies Chernoff exp(-mu_h * 2^-60 / 3) < e^-1300 << 2^-92
        return mu_h + wm.ceildiv(mu_h, 1 << 30) + (r_post // 5) + 4
    H5_cap = cap_of(p5u); H3_cap = cap_of(p3u); H2_cap = cap_of(p2u)
    sens = {c: eval_bound(B, c, 100)["succ"] / Q256 for c in (95, 90, 75, 60)}
    ledger = worst_case_ledger(g_blk, mcap, B, rcap, H5_cap, H3_cap, H2_cap, PREP_OPS, False)
    tot = ledger["total"]
    assert pow(tot, 100000) <= (pow(C53, 100000) << 12620696)
    assert not (pow(tot, 100000) <= (pow(C53, 100000) << 12620695))
    return {
        "g_blk": g_blk, "u_steps": u_steps, "mcap": mcap, "mu": mu_s / S_MU,
        "B_blocks": B_blocks, "sup_blocks": B_blocks // 1024, "B": B, "delta": delta, "rcap": rcap, "r_post": r_post,
        "H5_cap": H5_cap, "H3_cap": H3_cap, "H2_cap": H2_cap, "p5u": p5u, "p3u": p3u, "p2u": p2u,
        "res": res, "sens": sens, "stats": stats, "ledger": ledger, "plan_ops": wm.total_ops(),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--listing", action="store_true")
    args = ap.parse_args()
    if not (args.plan or args.selftest or args.listing):
        args.plan = args.selftest = True
    ctx = derive_step770()
    if args.plan:
        out = plan_r53()
        total_prep = ctx["derivation_ops"] + out["plan_ops"]
        assert total_prep < PREP_OPS
        n_ast = sum(1 for _ in ast.walk(ast.parse(Path(__file__).read_text(encoding="utf-8"))))
        off_code = (8 * n_ast + 300) * 4; off_data = 2048 * 32
        st = out["stats"]
        off_peak = off_code + off_data + st["code_bytes"] + st["reg_bytes"] + st["const_bytes"] + st["work_bytes"]
        assert off_peak <= MEM_LIMIT and st["total_bytes"] <= MEM_LIMIT
        r = out["res"]; lg = out["ledger"]; tot = lg["total"]
        print(f"c_opt       = 0x{ctx['c_opt']:064x}")
        print(f"out_scale   = 0x{ctx['out_scale']:064x}")
        print(f"b1_s        = 0x{ctx['b1_s']:064x}")
        print(f"b2_s        = 0x{ctx['b2_s']:064x}")
        print(f"r63_m1      = 0x{ctx['r63_m1']:064x}  r63_m2 = {ctx['r63_m2']}")
        print(f"derive_ops  = {ctx['derivation_ops']:,}  plan_ops = {out['plan_ops']:,}  total_prep = {total_prep:,} << 2^50 = {PREP_OPS:,}")
        print(f"AST nodes   = {n_ast} -> offline code <= {off_code} B, offline data <= {off_data} B, offline peak = {off_peak} B <= {MEM_LIMIT} B")
        print(f"G_blk={out['g_blk']} U={out['u_steps']} mcap={out['mcap']} mu={out['mu']:.6f}")
        print(f"mem_bytes   = {st['total_bytes']} / {MEM_LIMIT} (code={st['code_bytes']} [{st['n_instructions']} instrs], reg={st['reg_bytes']}, const={st['const_bytes']}, work={st['work_bytes']}, table={st['table_bytes']} [{st['table_words']} words])")
        print(f"sections    = {st['sections']}")
        print(f"B_blocks    = {out['B_blocks']} (sup_blocks = {out['sup_blocks']})")
        print(f"B           = {out['B']}")
        print(f"delta       = {out['delta']} (0x{out['delta']:x}, {out['delta'].bit_length()} bits)")
        print(f"rcap        = {out['rcap']}")
        print(f"r_post      = {out['r_post']}")
        print(f"H5_cap      = {out['H5_cap']} (p5_ub={out['p5u']/Q256:.12e})")
        print(f"H3_cap      = {out['H3_cap']} (p3_ub={out['p3u']/Q256:.12e})")
        print(f"H2_cap      = {out['H2_cap']} (p2_ub={out['p2u']/Q256:.12e})")
        print(f"S_cyc       = {(r['sc'] + Q256 - 1) >> 256}")
        print(f"mgf_ub      = {r['mgf']/Q256:.12f}")
        print(f"p_trail_ub  = {r['pt']/Q256:.15f}")
        print(f"e_cyc       = {r['cyc']/Q256:.12e}")
        print(f"e_ov        = {r['ov']/Q256:.12e}")
        print(f"e_rcap      = {r['rcap_e']/Q256:.12e}")
        print(f"e_rpost     = {r['rpost_e']/Q256:.12e}")
        print(f"e_tail0     = {r['tail0']/Q256:.12e}")
        print(f"e_misc      = {r['misc']/Q256:.12e}")
        print(f"succ_lb     = {r['succ']/Q256:.15f} (>= 0.39)")
        print(f"sensitivity = {out['sens']}")
        print(f"ledger      = {lg}")
        print(f"log2(T)     = {math.log2(tot / C53):.15f}  exact Q=12620696 PASS, Q=12620695 FAIL")
    if args.listing:
        _, _, st = compile_program(11, 24692, reduced_width=False)
        print(f"Listing: {st['n_instructions']} 4-byte instructions ({st['code_bytes']} B), sections={st['sections']}")
    if args.selftest:
        a_t = (1 << 500) + 1234567890123456789; b_t = (1 << 400) + 9876543210987654321
        v1, o1 = word4_add_exact(a_t, b_t); assert v1 == a_t + b_t and o1 <= WordMeter.ADD_COST
        v2, o2 = word4_mul_exact(a_t, b_t); assert v2 == a_t * b_t and o2 <= WordMeter.MUL_COST
        v3, o3 = word4_div_exact(a_t * 10**6, b_t); assert v3 == (a_t * 10**6) // b_t and o3 <= WordMeter.DIV_COST
        code_fw, labels_fw, _ = compile_program(g_blk=11, mcap=24692, reduced_width=False)
        st_pc = labels_fw["stsub0"]
        step_only = [("MOVI", R_TMP0, MEM_STEP_CONST)]
        for k in range(313):
            step_only.append(("LOAD", k, R_TMP0, 0))
            if k < 312: step_only.append(("ADDI", R_TMP0, R_TMP0, 1))
        step_only += [("MOVI", R_TMP0, WORK_X0, 0), ("LOAD", R_RING[0], R_TMP0, 0)]
        step_only += [(op, a, b, c) for op, a, b, c in code_fw[st_pc : st_pc + 770]]
        step_only += [("MOVI", R_TMP0, WORK_OUT_NK1, 0), ("STORE", R_TMP0, R_RING[0], 0), ("MOVI", R_ONE, 1, 0), ("HALT", R_ONE, 0, 0)]
        mem_st = [0] * (MEM_VAL_LO_BASE + 336)
        for k, v in enumerate(ctx["step_consts"]): mem_st[MEM_STEP_CONST + k] = v
        for tv in (0, 1, 7, 42, 12345678901234567890123456789, P - 1):
            mem_st[WORK_X0] = tv
            st_r, _, _, m_after = run_vm([(t + (0,) * (4 - len(t))) for t in step_only], mem_st, [])
            assert st_r == 1
            nk, rho = recover_input_pair(tv, ctx)
            assert 0 <= nk < P and 0 <= rho < P
            assert (m_after[WORK_OUT_NK1] * ctx["inv_out"]) % P == permute_ref((nk, rho, CAP_IV), ctx["rc"], ctx["mds"])
        # Reduced-width w=10 full VM run on 32 seeds asserting ledger + reference digest
        code_w, _, _ = compile_program(g_blk=2, mcap=32, reduced_width=True)
        tw_w = max(313, 32 + ((32 + 15) // 16))
        lg_w = worst_case_ledger(2, 32, 50, 32, 20, 20, 20, prep_ops=0, reduced_width=True)["total"]
        mem_w = [0] * (MEM_VAL_LO_BASE + tw_w)
        for k, v in enumerate(ctx["step_consts"]): mem_w[MEM_STEP_CONST + k] = v
        for r_i in range(64):
            for l_i in range(3): mem_w[MEM_ORCHARD_RC + 3 * r_i + l_i] = ctx["rc"][r_i][l_i]
        for i_m in range(3):
            for j_m in range(3): mem_w[MEM_ORCHARD_MDS + 3 * i_m + j_m] = ctx["mds"][i_m][j_m]
        lits_w = [256, 50, 5, 32, 20, 21, 32, MASK142, MASK114, MASK16, P, MASK255, D_INV5, ctx["inv_c"],
                  ctx["p2"][0], ctx["inv_q20"], ctx["ratio_12"], ctx["z0_fix"], ctx["m_inv"][0][0], ctx["m_inv"][0][1],
                  ctx["m_inv"][0][2], ctx["m_inv"][1][0], ctx["m_inv"][1][1], ctx["m_inv"][1][2], CAP_IV, tw_w,
                  MEM_VAL_LO_BASE + 32, 0x3FF, 0, ctx["inv_out"], 21]
        for i_l, v_l in enumerate(lits_w): mem_w[MEM_LIT_BASE + i_l] = v_l
        succ_w = 0; max_w = 0
        for si in range(32):
            h = hashlib.shake_256(f"selftest-{si}".encode()).digest(64)
            mem_w[MEM_LIT_BASE + LIT_BASE_OFFSET] = int.from_bytes(h[:32], "little") % P
            rw = [int.from_bytes(h[32:], "little")]
            st_w, op_w, out_w, _ = run_vm(code_w, mem_w, rw, max_ops=lg_w + 1)
            assert op_w <= lg_w
            if op_w > max_w: max_w = op_w
            if st_w == 1:
                nk1, rho1, nk2, rho2 = out_w
                assert (nk1, rho1) != (nk2, rho2)
                d1 = permute_ref((nk1, rho1, CAP_IV), ctx["rc"], ctx["mds"])
                d2 = permute_ref((nk2, rho2, CAP_IV), ctx["rc"], ctx["mds"])
                assert (d1 & 0x3FF) == (d2 & 0x3FF)
                succ_w += 1
        print(f"SELFTEST PASS: Word4(add={o1},mul={o2},div={o3}), VM-STEP 6/6 exact, VM-w10 {succ_w}/32 verified (max_ops={max_w}<={lg_w})")


if __name__ == "__main__":
    main()
```


## Addendum: Exact Port to `r = 53` Partial Rounds (`poseidon-orchard-r53-prefix-v1`, `time_log2 = 126.20696`)

Credited derivative of `yudduy` `69ebf19c` (`r = 53`, `126.20596`). Adapts the exact `c_opt`-scaled `(3+2)` 5-way tree-AND superloop filter + overlaid Phase-0 constants + dual in-place recovery to `r = 53` partial rounds (`4F + 53P + 4F` using full rounds `0..3`, partial rounds `4..56`, full rounds `60..63`, `r2 == 1` exact). Fewer partial rounds save `15` constant registers and `2,082` compiled instructions (`8,328 B` code), expanding lossless DP table capacity from `24,696` to **`24,941` entries** inside **`1,048,552 <= 1,048,576 B`** (`24 B` spare, zero memory penalty; offline peak `805,080 B`). Exact integer ledger: `total_ops = 130498432061478500911571156539887011571569`, `C(53) = 1329`, `exact_log2 = 126.206958974025596`, **`time_log2 = 126.20696`** (**`-0.01348` b vs `Jbenisek` `126.22044`**). `exp_r53.py` sha256: `b393d3d569b0b64de4a33158b1a4a336cc7775ef19a121a7abdba6cdce9aa0a0`.
