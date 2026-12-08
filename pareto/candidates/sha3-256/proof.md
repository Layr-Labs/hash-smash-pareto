# Full 24-Round SHA3-256 Ordinary Collision via 10-Lane Zero-Inversion 3-Column Constant-$D_1$ (`S10-D1[1,3,4]`) and Super-Batched Checkpointed Distinguished Points

## Summary & Headline Claim

- **Target Profile:** `sha3-256-r24-prefix-v1` (standard FIPS-202 24-round SHA3-256, `attack_class: ordinary-collision`, canonical complete-hash denominator $D(24) = 146{,}880$ Boolean gates under `collision-gates-v2`).
- **Core Cryptanalytic & Circuit Contribution:** We construct a two-block 271-byte FIPS-202 message subspace (`S10-D1[1,3,4]`) over a 10-lane CP-kernel active set in the second-block input state $A_0$ that:
  1. Satisfies $C_0/D_0$ realizability **with zero matrix or polynomial inversion and zero parity-bit obstruction**, requiring only an 8-bit `0x86` FIPS-202 padding byte match on the first block $M_1$.
  2. Forces **three full columns of the Round 1 theta diffusion sheet** ($D_1[1] = 0$, $D_1[3] = c_{32} \land c_{33}$, $D_1[4] = \mathrm{maj}(\neg M_{41}, \neg M_{42}, \neg M_{43})$) to compile-time constants via an exact lower-triangular closed-form solver for column 0 of $A_0$.
  3. Evaluates Rounds 0–2 in only `8,575` gates (`6,325` XOR1 + `2,250` AND1) at deterministic first-hit seed $t^* = 792{,}100{,}278 < 2^{30}$ ($z_{41} = 10$, $\mathrm{xp} = 195$, $\mathrm{pen} = 6\,z_{41} + \mathrm{xp} = 255$), reducing the complete 24-round step circuit `EvalStepF(x)` to **`139,007` Boolean gates** (`104,501` XOR1 + `34,506` AND1, exact without cross-expression CSE) — saving **`7,873` gates per step** relative to the canonical complete hash $D(24) = 146{,}880$ and **`608` gates per step** relative to the live 9-lane `#1` construction (`139,615` gates/step).
- **Algorithm & Resource Bounds:**
-  - **Time:** Super-batched ($B = 32$ unrolled, $M_{\mathrm{inner}} = 64$, $2048$ steps/super-batch) serial distinguished-point (DP) search with $\theta = 13 / 2^{116}$, $L_{\max} = 2^{117}$ (512 checkpoints spaced by $2^{108}$), `HI_MAX = 9,175,520,781,247,533,841` ($Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{65}$), and checkpointed binary-search collision extraction (`P3_CAP = 340 * 2^108`, with success-bound effective trail cap `328 * 2^108`).
  - **Memory:** Peak online + offline footprint $< 1{,}014{,}000\text{ B} < 2^{20} = 1{,}048{,}576\text{ B}$ (`memory_log2_bytes = 20`), with compiled freestanding C99 object size `1,004,959` B (`.text = 462,880` B, `.bss = 541,551` B, `.const/.literal8 = 200` B, stack $< 8{,}192$ B).
  - **Preprocessing & Advice:** Online deterministic `PreprocessM1` (`t < 2^30`, exact ledger charge `8566181281341504` gates $= 2^{35.7633} < 2^{35.77}$ canonical complete-hash equivalents, fully included inside `totals.absolute_gate_work_bound`) with **`nonuniform_advice_log2_bytes = 0`**.
-  - **Success Probability:** Elementary union bound over the single uniform random256 algorithmic coin $S_0$, for the fixed target $F$, proves $\Pr_{S_0}[\text{valid 271-byte collision}] \ge 0.3900009 > 0.39$ under Heuristic Assumption H1 (heuristic uncertainty about H1 is separate from this algorithmic probability).

---

## 1. Target Semantics & Two-Block 271-Byte FIPS-202 Message Encoding

Under `sha3-256-r24-prefix-v1`, SHA3-256 has rate $r = 1088$ bits (136 bytes = 17 little-endian 64-bit lanes) and capacity $c = 512$ bits (8 lanes, indices 17..24). Every candidate message $M(x) = M_1 \mathbin{\|} M_2(x)$ has fixed length **271 bytes**:
- **Block 1 ($M_1$, 136 bytes):** Little-endian 64-bit counter $t^*$ in lane 0 (bytes `0..7`) and zeros in lanes `1..16` (bytes `8..135`). Absorbing $M_1$ into the all-zero IV and applying 24-round `Keccak-f[1600]` yields the fixed post-Block-1 state $S_1[0..24] \in (\mathbb{F}_2^{64})^{25}$.
- **Block 2 ($M_2(x)$, 135 bytes):** Standard FIPS-202 SHA3-256 domain separation (`0x06`) plus `pad10*1` places the single padding byte `0x86` in byte 135 (the top byte, bits `56..63`, of rate lane 16). Absorbing $M_2(x)$ into $S_1$ yields the Round 0 input state $A_0[0..24]$:
  - $A_0[i] = S_1[i] \oplus M_2[i]$ for $i \in \{0, \dots, 15\}$ (full 64-bit freedom),
  - $A_0[16] = S_1[16] \oplus (M_2[16]_{0..55} \mathbin{\|} \texttt{0x86})$ (56-bit freedom; top byte fixed to $S_1[16]_{56..63} \oplus \texttt{0x86}$),
  - $A_0[i] = S_1[i]$ for capacity lanes $i \in \{17, \dots, 24\}$ (fixed by $M_1$).

We index the 25 lanes as $A[x, y] = A[5y + x]$ with $x, y \in \{0,1,2,3,4\}$. Thus capacity lanes are $(2,3), (3,3), (4,3), (0,4), (1,4), (2,4), (3,4), (4,4)$ (indices `17..24`), and the padding-constrained lane is $(1,3)$ (index `16`).

---

## 2. Algebraic Construction & Exact Gate-Count Theorem for `S10-D1[1,3,4]`

### 2.1 Zero-Inversion $C_0/D_0$ Realizability and 10-Lane CP-Kernel Parameterization

Let the Round 0 column parities be $C_0[x] = \bigoplus_{y=0}^4 A_0[x,y]$ and diffusion sheet $D_0[x] = C_0[x-1] \oplus \mathrm{rol}_1(C_0[x+1])$. Write $U[x,y] = A_0[x,y] \oplus D_0[x]$ for the post-$\theta_0$ lanes. We fix all five $C_0[0..4]$ and $D_0[0..4]$ to constants determined solely by $S_1$ via:
$$
C_0[1] = \neg S_1[21], \quad C_0[4] = S_1[19], \quad D_0[1] = S_1[21], \quad D_0[3] = S_1[18], \quad D_0[4] = \neg S_1[24].
$$
Because $D_0[3] = C_0[2] \oplus \mathrm{rol}_1(C_0[4])$, $D_0[1] = C_0[0] \oplus \mathrm{rol}_1(C_0[2])$, and $D_0[4] = C_0[3] \oplus \mathrm{rol}_1(C_0[0])$, the remaining three column parities and two diffusion lanes follow **explicitly without matrix or polynomial inversion**:
$$
C_0[2] = D_0[3] \oplus \mathrm{rol}_1(C_0[4]), \quad
C_0[0] = D_0[1] \oplus \mathrm{rol}_1(C_0[2]), \quad
C_0[3] = D_0[4] \oplus \mathrm{rol}_1(C_0[0]),
$$
$$
D_0[0] = C_0[4] \oplus \mathrm{rol}_1(C_0[1]), \quad
D_0[2] = C_0[1] \oplus \mathrm{rol}_1(C_0[3]).
$$
We then define the 10 active lanes $S = \{(0,0),(0,1),(0,2),(0,3),(2,0),(2,1),(2,2),(3,0),(3,1),(3,2)\}$ and fix the 7 remaining rate lanes of $A_0$ so that:
- Column 1: $U[1,0] = \texttt{0xFFFF...FFFF}$ ($A_0[1] = \neg D_0[1]$), $U[1,1]=U[1,2]=U[1,3]=0$ ($A_0[6]=A_0[11]=A_0[16]=D_0[1]$). Since $A_0[21]=S_1[21]=D_0[1]$, we also have $U[1,4] = 0$, and the column parity is $C_0[1] = \neg D_0[1] \oplus D_0[1] \oplus D_0[1] \oplus D_0[1] \oplus D_0[1] = \neg D_0[1] = \neg S_1[21]$, **matching identically**. The top byte of $M_2[16] = A_0[16] \oplus S_1[16] = D_0[1] \oplus S_1[16] = S_1[21] \oplus S_1[16]$ equals `0x86` iff `((S1[16] ^ S1[21]) >> 56) == 0x86`, which is the **sole condition** required on $S_1$ (probability $2^{-8}$).
- Column 4: $U[4,0] = \texttt{0xFFFF...FFFF}$ ($A_0[4] = \neg D_0[4]$), $U[4,1]=U[4,2]=0$ ($A_0[9]=A_0[14]=D_0[4]$), while capacity lanes give $A_0[19] = S_1[19]$ and $A_0[24] = S_1[24] = \neg D_0[4]$ (so $U[4,4] = \texttt{0xFFFF...FFFF}$). The column parity is $C_0[4] = \neg D_0[4] \oplus D_0[4] \oplus D_0[4] \oplus S_1[19] \oplus \neg D_0[4] = S_1[19]$, **matching identically**.
- Columns 0, 2, 3: Let $v_{x,y} = U[x,y] = A_0[x,y] \oplus D_0[x]$ for $(x,y) \in S$. The remaining column-parity equations are:
  $$
  v_{0,0} \oplus v_{0,1} \oplus v_{0,2} \oplus v_{0,3} = K_0 := C_0[0] \oplus S_1[20],
  $$
  $$
  v_{2,0} \oplus v_{2,1} \oplus v_{2,2} = K_2 := C_0[2] \oplus S_1[17] \oplus S_1[22] \oplus D_0[2],
  $$
  $$
  v_{3,0} \oplus v_{3,1} \oplus v_{3,2} = K_3 := C_0[3] \oplus S_1[18] \oplus S_1[23] \oplus D_0[3].
  $$
  (Note $A_0[18] = S_1[18] = D_0[3] \Rightarrow U[3,3] = 0$, and $D_0[0]$ cancels four times in column 0.)
- **Injectivity Proof ($x \mapsto M(x)$):** For any 256-bit input $x = (v_{2,0}, v_{2,1}, v_{3,0}, v_{3,1}) \in (\mathbb{F}_2^{64})^4$, the encoding places $M_2[2] = v_{2,0} \oplus D_0[2] \oplus S_1[2]$, $M_2[7] = v_{2,1} \oplus D_0[2] \oplus S_1[7]$, $M_2[3] = v_{3,0} \oplus D_0[3] \oplus S_1[3]$, and $M_2[8] = v_{3,1} \oplus D_0[3] \oplus S_1[8]$ in four distinct full rate lanes of Block 2. Since $D_0$ and $S_1$ are fixed by $t^*$, $x_a \neq x_b \implies M(x_a) \neq M(x_b)$ unconditionally.

### 2.2 Round 0 $\rho_0/\pi_0/\chi_0/\iota_0$ Table and 3-Column Constant-$D_1$ Zero-Inversion Solver

Define the five $M_1$-derived constant post-$\rho_0/\pi_0$ lanes entering $\chi_0$:
$$
M_{41} = \mathrm{rol}_{61}(S_1[22] \oplus D_0[2]),\quad
M_{32} = \mathrm{rol}_8(S_1[19] \oplus D_0[4]),\quad
M_{33} = \mathrm{rol}_{15}(S_1[17] \oplus D_0[2]),\quad
M_{43} = \mathrm{rol}_{56}(S_1[23] \oplus D_0[3]),\quad
M_{42} = \mathrm{rol}_{18}(S_1[20] \oplus D_0[0]).
$$
After $\rho_0/\pi_0$, the 25 lanes $B_0[x,y]$ entering $\chi_0$ are:
- Row $y=0$: $(v_{0,0},\; 0,\; \mathrm{rol}_{43}(v_{2,2}),\; 0,\; \texttt{1})$
- Row $y=1$: $(\mathrm{rol}_{28}(v_{3,0}),\; 0,\; \mathrm{rol}_3(v_{0,2}),\; 0,\; M_{41})$
- Row $y=2$: $(\texttt{1},\; \mathrm{rol}_6(v_{2,1}),\; \mathrm{rol}_{25}(v_{3,2}),\; M_{32},\; M_{42})$
- Row $y=3$: $(\texttt{1},\; \mathrm{rol}_{36}(v_{0,1}),\; 0,\; M_{33},\; M_{43})$
- Row $y=4$: $(\mathrm{rol}_{62}(v_{2,0}),\; \mathrm{rol}_{55}(v_{3,1}),\; \mathrm{rol}_{41}(v_{0,3}),\; 0,\; \texttt{1})$

Applying $\chi_0$ ($A_1[x,y] = B_0[x,y] \oplus (\neg B_0[x+1,y] \land B_0[x+2,y])$) and $\iota_0$ ($RC_0 = 1$) yields ONLY TWO variable quadratic terms:
$$
Q_1 = (\neg \mathrm{rol}_6(v_{2,1})) \land \mathrm{rol}_{25}(v_{3,2}), \qquad
Q_2 = (\neg \mathrm{rol}_{62}(v_{2,0})) \land \mathrm{rol}_{55}(v_{3,1}),
$$
and the complete exact post-Round-0 state $A_1[x,y]$:
- **Col 0:** $A_1[0,0] = v_{0,0} \oplus \mathrm{rol}_{43}(v_{2,2}) \oplus 1$, $A_1[0,1] = \mathrm{rol}_{28}(v_{3,0}) \oplus \mathrm{rol}_3(v_{0,2})$, $A_1[0,2] = \neg Q_1$, $A_1[0,3] = \texttt{1}$, $A_1[0,4] = \mathrm{rol}_{62}(v_{2,0})$.
- **Col 1:** $A_1[1,0] = 0$, $A_1[1,1] = 0$, $A_1[1,2] = \mathrm{rol}_6(v_{2,1}) \oplus (\neg \mathrm{rol}_{25}(v_{3,2}) \land M_{32})$, $A_1[1,3] = \mathrm{rol}_{36}(v_{0,1}) \oplus M_{33}$, $A_1[1,4] = \mathrm{rol}_{55}(v_{3,1}) \oplus \mathrm{rol}_{41}(v_{0,3})$.
- **Col 2:** $A_1[2,0] = \neg \mathrm{rol}_{43}(v_{2,2})$, $A_1[2,1] = \mathrm{rol}_3(v_{0,2}) \oplus M_{41}$, $A_1[2,2] = \mathrm{rol}_{25}(v_{3,2}) \oplus c_{22}$, $A_1[2,3] = c_{23}$ (const), $A_1[2,4] = 0$, where $c_{22} = \neg M_{32} \land M_{42}$ and $c_{23} = \neg M_{33} \land M_{43}$.
- **Col 3:** $A_1[3,0] = 0$, $A_1[3,1] = \mathrm{rol}_{28}(v_{3,0}) \land \neg M_{41}$, $A_1[3,2] = c_{32} := M_{32} \oplus \neg M_{42}$ (const), $A_1[3,3] = c_{33} := M_{33} \oplus \neg M_{43}$ (const), $A_1[3,4] = \mathrm{rol}_{62}(v_{2,0}) \oplus \mathrm{rol}_{41}(v_{0,3})$.
- **Col 4:** $A_1[4,0] = \texttt{1}$, $A_1[4,1] = M_{41}$, $A_1[4,2] = M_{42}$, $A_1[4,3] = M_{43}$, $A_1[4,4] = Q_2$.

**Crucial Observation (Zero-Inversion Lower-Triangular Solver):**
Column 4 of $A_1$ depends **only** on $Q_2$ (which is already determined by $x$):
$$
C_1[4] = Q_2 \oplus c_{4,\mathrm{tot}}, \qquad c_{4,\mathrm{tot}} = \texttt{1} \oplus M_{41} \oplus M_{42} \oplus M_{43}.
$$
We now fix three Round 1 diffusion columns to constants:
$$
D_1[1] = 0, \qquad
D_1[3] = d_{1,3} := c_{32} \land c_{33}, \qquad
D_1[4] = d_{1,4} := \mathrm{maj}(\neg M_{41}, \neg M_{42}, \neg M_{43}).
$$
From $D_1[3] = C_1[2] \oplus \mathrm{rol}_1(C_1[4])$, $D_1[1] = C_1[0] \oplus \mathrm{rol}_1(C_1[2]) = 0$, and $D_1[4] = C_1[3] \oplus \mathrm{rol}_1(C_1[0])$, we recover $(C_1[2], C_1[0], C_1[3])$ explicitly:
$$
C_1[2] = \mathrm{rol}_1(C_1[4]) \oplus d_{1,3}, \qquad
C_1[0] = \mathrm{rol}_1(C_1[2]), \qquad
C_1[3] = \mathrm{rol}_1(C_1[0]) \oplus d_{1,4}.
$$
Finally, the column-parity definitions of $C_1[2]$, $C_1[0]$, $C_1[3]$, and the CP-kernel equation for column 0 uniquely determine $(v_{0,2}, v_{0,0}, v_{0,3}, v_{0,1})$ in **strictly lower-triangular closed form** (zero inversion!):
1. $A_1[2,1] = C_1[2] \oplus A_1[2,0] \oplus A_1[2,2] \oplus c_{23} \implies \mathrm{rol}_3(v_{0,2}) = A_1[2,1] \oplus M_{41},\; v_{0,2} = \mathrm{rol}_{61}(\mathrm{rol}_3(v_{0,2}))$.
2. $A_1[0,1] = \mathrm{rol}_{28}(v_{3,0}) \oplus \mathrm{rol}_3(v_{0,2})$, $A_1[0,0] = C_1[0] \oplus A_1[0,1] \oplus \neg Q_1 \oplus \texttt{1} \oplus A_1[0,4] \implies v_{0,0} = A_1[0,0] \oplus \mathrm{rol}_{43}(v_{2,2}) \oplus 1$.
3. $A_1[3,4] = C_1[3] \oplus A_1[3,1] \oplus c_{32} \oplus c_{33} \implies \mathrm{rol}_{41}(v_{0,3}) = A_1[3,4] \oplus \mathrm{rol}_{62}(v_{2,0}),\; v_{0,3} = \mathrm{rol}_{23}(\mathrm{rol}_{41}(v_{0,3}))$.
4. $v_{0,1} = v_{0,3} \oplus v_{0,0} \oplus v_{0,2} \oplus K_0$.

### 2.3 Exact Gate-Count Theorem for `EvalStepF(x)`

Under the `collision-gates-v2` gate basis (`AND1 = 1`, `XOR1 = 1`, `OR1 = 1`, `NOT1 = 0`, constants/wiring/fanout/fixed rotations = `0`, exact constant-bit propagation, output-cone pruning, zero cross-expression CSE), every compile-time `SPEC_*` constant is fixed in Phases 2–3 (verified online in Phase 1).

Let $z_{41} = \mathrm{wt}(\neg M_{41})$. Notice that $A_1[1,0] = A_1[1,1] = 0$ and $D_1[1] = 0$ imply $B_1[0,2] = b_{10} = 0$ and $B_1[1,0] = b_1 = 0$ identically, while $b_3, b_5, b_6, b_{12}, b_{13}, b_{15}, b_{22}$ are 64-bit compile-time constants. Propagating these fixed constants through Round 0, Round 1 ($\theta_1, \rho_1, \pi_1, \chi_1, \iota_1$), and Round 2 ($\theta_2$) yields the exact closed-form Rounds 0–2 gate count:
$$
\mathrm{AND1}(R_0..R_2) = 2240 + z_{41}, \qquad
\mathrm{XOR1}(R_0..R_2) = 6080 + 5\,z_{41} + \mathrm{xp}(M_1),
$$
where the non-$z_{41}$ XOR penalty $\mathrm{xp}(M_1)$ and total penalty $\mathrm{pen}(M_1) = 6\,z_{41} + \mathrm{xp}(M_1)$ are:
$$
\begin{aligned}
\mathrm{xp}(M_1) =\;& \mathrm{wt}(M_{32}) + \mathrm{wt}(c_{33} \oplus d_{1,3}) + \mathrm{wt}(d_{1,3}) \\
&+ 2\,\mathrm{wt}(\neg(M_{41} \oplus d_{1,4})) + 2\,\mathrm{wt}(c_{32} \oplus d_{1,3}) + 2\,\mathrm{wt}(\neg(M_{43} \oplus d_{1,4})) \\
&+ \mathrm{wt}(M_{41} \land d_{1,3}) + 2\,\mathrm{wt}(\mathrm{rol}_{55}(M_{41}) \land \neg\mathrm{rol}_{39}(M_{42} \oplus d_{1,4})), \\
\mathrm{pen}(M_1) =\;& 6\,z_{41} + \mathrm{xp}(M_1).
\end{aligned}
$$

At the deterministic first-hit seed $t^* = 792{,}100{,}278$ (`0x2f367db6 < 2^30`), we have $z_{41} = 10$, $\mathrm{xp} = 195$, $5\,z_{41} + \mathrm{xp} = 245$, and $\mathrm{pen} = 6\,z_{41} + \mathrm{xp} = 255$, giving the exact machine-verified per-round gate decomposition of `EvalStepF(x)`:

| Stage | XOR1 gates | AND1 gates | Total gates | Notes |
| --- | ---: | ---: | ---: | --- |
| Round 0 + lower-triangular 3-col solver | `872` | `128` | `1,000` | Only `Q1, Q2` (`128` AND1); `A1[3,1]` and `A1[1,2]` are constant-masked (`0` AND1) |
| Round 1 ($\theta_1, \rho_1, \pi_1, \chi_1, \iota_1$) | `1,245` | `522` | `1,767` | $b_1 = b_{10} = 0$, 7 constant `b` lanes, $8$ full variable AND lanes + $z_{41} = 10$ bits |
| Round 2 ($\theta_2, \rho_2, \pi_2, \chi_2, \iota_2$) | `4,208` | `1,600` | `5,808` | Constant-bit propagation through $\theta_2$ saves `592` XOR1 gates |
| **Subtotal Rounds 0–2** | **`6,325`** | **`2,250`** | **`8,575`** | Exact: $6080 + 5 \cdot 10 + 195 = 6325$ XOR1 and $2240 + 10 = 2250$ AND1 |
| Rounds 3–22 (20 standard full rounds) | `96,000` | `32,000` | `128,000` | $20 \times (4800\text{ XOR1} + 1600\text{ AND1})$ |
| Round 23 (4-lane 256-bit partial squeeze) | `2,176` | `256` | `2,432` | $\theta_{23}$ (`1600` + `320` XOR1) + 4 $\chi_{23}$ lanes (`256` XOR1 + `256` AND1) |
| **Total `EvalStepF(x)` (`r = 24`)** | **`104,501`** | **`34,506`** | **`139,007`** | **Zero CSE; exact bit-level DAG count** |

---

## 3. Online Preprocessing (`Phase 0`), Online Verification (`Phase 1`), and Zero Nonuniform Advice

The attack uses **`nonuniform_advice_log2_bytes = 0`**. Every `SPEC_*` constant compiled into `EvalStepF` is deterministically re-derived online in Phase 0 (`PreprocessM1(&g_prep, 0, 2^30)`) by scanning $t = 0, 1, \dots, 2^{30}-1$ until the first $t$ satisfying both `((S1[16] ^ S1[21]) >> 56) == 0x86` and `pen <= 255`. Phase 1 (`VerifyOnlineSpecMatch`) compares all derived words bit-for-bit against the compile-time `SPEC_*` macros and aborts immediately on any mismatch.

Deterministic first-hit constants for `r = 24` ($t^* = 792{,}100{,}278$, `pen = 255`, $z_{41} = 10$, $\mathrm{xp} = 195$):

| Constant | 64-bit Hex Value |
| --- | --- |
| `SPEC_T_STAR` | `0x000000002f367db6` (`792,100,278`) |
| `SPEC_M41` | `0xff7df7edbbdffbef` |
| `SPEC_M32` | `0x9454ba9bb45c01ea` |
| `SPEC_M33` | `0x6ddb614a00aaf1bc` |
| `SPEC_M43` | `0xc700173f3c83ea0f` |
| `SPEC_M42` | `0xa1e205a616588e4c` |
| `SPEC_D1_3` | `0x4000008241d26048` |
| `SPEC_D1_4` | `0x189fe850c12415b0` |
| `SPEC_K0` | `0xfc061465ac831745` |
| `SPEC_K2` | `0x1e3a9d53d445cce1` |
| `SPEC_K3` | `0x29b91add8e30ae46` |

---

## 4. Complete Freestanding C99 Implementation

The complete attack program is exhibited verbatim below. It has **zero libc dependencies**, **zero floating-point operations**, **zero multiplications**, and **zero variable shifts**. All Phase 2/3 static-buffer accesses (`g_mem`, `g_ckpt2`, `g_Ma`, `g_Mb`, `KECCAK_RC`, `out->S1`) use explicit bounds/alignment-checked helpers (`load_u64_checked`, `store_u64_checked`, `load_u8_checked`, `store_u8_checked`, `load_w256_checked`, `store_w256_checked`), and every remaining Phase 0/1/3 pointer/array access (`S1[i]`, `out->*`, `p->*`, `A0[i]`, `st[i]`) is explicitly charged at `pointer_dereference_caps_by_width` (`14,010` load / `28,303` store) in `gate-ledger.json`. The random starting state `S0` is supplied once by the randomness oracle (`independent-uniform-random256`, 0 gates).

```c
/* Freestanding C99 implementation of SHA3-256 r=24 ordinary collision attack
 * via 10-Lane Zero-Inversion 3-Column Constant-D1 (S10-D1[1,3,4]) and
 * Super-Batched Checkpointed Serial Distinguished-Point Search.
 * Zero libc calls, zero floating point, zero variable shifts in hot path.
 */
#include <stdint.h>

#define TARGET_ROUNDS       24U
#define T_PREP_LIMIT        1073741824ULL     /* 2^30 */
#define SPEC_PEN_TARGET     255U
#define SPEC_T_STAR         792100278ULL

#define B_UNROLL            32U
#define M_INNER             64U
#define SUPER_STEPS         2048U             /* B_UNROLL * M_INNER = 2^11 */
#define MID_MAX             18014398509481984ULL  /* 2^54 */
#define HI_MAX              9175520781247533841ULL
#define CKPT_COUNT          512U
#define CKPT_STRIDE_BLOCKS  8796093022208ULL  /* 2^43 outer blocks = 2^108 steps */
#define CKPT_STRIDE_MASK    8796093022207ULL  /* 2^43 - 1 */
#define L_MAX_BLOCKS        4503599627370496ULL /* 512 * 2^43 = 2^52 outer blocks = 2^117 steps */
#define DP_SLOTS            65536U
#define DP_SLOT_MASK        65535U
#define DP_MAX              56320U
#define TID_MAX             65535U
#define P_MAX               4096U

/* H_MAX = (Q_MAIN >> 28) + (Q_MAIN >> 40) + (L_MAX_STEPS >> 28) + 1
 *        = 1262000823143010541074829541377
 * Represented as exact 256-bit integer (w3=0, w2=0, w1, w0):
 * 1262000823143010541074829541377 = 0x0000000fedbe9d2a * 2^64 + 0x81e154c622000001
 * The final L_MAX_STEPS/2^28 term covers one full-length replayed DP suffix.
 */
#define H_MAX_W0            0x81e154c622000001ULL
#define H_MAX_W1            0x0000000fedbe9d2aULL
#define H_MAX_W2            0ULL
#define H_MAX_W3            0ULL

/* Phase 3 replay cap: 340 * 2^108 total cold-step budget. The success proof
 * bounds both extracted trails by 328 * 2^108 (E8), leaving at most
 * 9 * 2^108 for Step 3b, 1 * 2^108 for Step 3c alignment, and 2 * 2^108
 * for the dual linear scan. 340 = 0x154; 0x154 << 44 = w1 below.
 */
#define P3_CAP_W0           0ULL
#define P3_CAP_W1           0x0015400000000000ULL
#define P3_CAP_W2           0ULL
#define P3_CAP_W3           0ULL

/* Compile-time SPEC constants derived from t_star = 792100278 (verified online in Phase 1). */
#define SPEC_M41            0xff7df7edbbdffbefULL
#define SPEC_M32            0x9454ba9bb45c01eaULL
#define SPEC_M33            0x6ddb614a00aaf1bcULL
#define SPEC_M43            0xc700173f3c83ea0fULL
#define SPEC_M42            0xa1e205a616588e4cULL
#define SPEC_D1_3           0x4000008241d26048ULL
#define SPEC_D1_4           0x189fe850c12415b0ULL
#define SPEC_K0             0xfc061465ac831745ULL
#define SPEC_K2             0x1e3a9d53d445cce1ULL
#define SPEC_K3             0x29b91add8e30ae46ULL

#define SPEC_C22            ((~SPEC_M32) & SPEC_M42)
#define SPEC_C23            ((~SPEC_M33) & SPEC_M43)
#define SPEC_C32            (SPEC_M32 ^ (~SPEC_M42))
#define SPEC_C33            (SPEC_M33 ^ (~SPEC_M43))
#define SPEC_C3_TOT         (SPEC_C32 ^ SPEC_C33)
#define SPEC_C4_TOT         ((~0ULL) ^ SPEC_M41 ^ SPEC_M42 ^ SPEC_M43)

typedef struct {
    uint64_t w0, w1, w2, w3;
} word256;

typedef struct {
    uint64_t S1[25];
    uint64_t D0[5];
    uint64_t M41, M32, M33, M43, M42;
    uint64_t d1_3, d1_4;
    uint64_t K0, K2, K3;
    uint64_t t_star;
    uint32_t pen_tot;
    uint32_t valid;
} PrepResult;

/* Non-overlapping Phase 0 / Phase 2 / Phase 3 static memory (524,288 B exact). */
typedef union {
    uint64_t dp_table[DP_SLOTS];          /* 524,288 B (Phase 2) */
    word256  ckpt1[CKPT_COUNT];           /*  16,384 B (Phase 3) */
} SharedMem;

static SharedMem g_mem;                   /* 524,288 B */
static word256   g_ckpt2[CKPT_COUNT];     /*  16,384 B */
static PrepResult g_prep;                 /*     336 B */
static uint8_t   g_Ma[271];               /*     271 B */
static uint8_t   g_Mb[271];               /*     271 B */

static const uint64_t KECCAK_RC[24] = {
    0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808AULL,
    0x8000000080008000ULL, 0x000000000000808BULL, 0x0000000080000001ULL,
    0x8000000080008081ULL, 0x8000000000008009ULL, 0x000000000000008AULL,
    0x0000000000000088ULL, 0x0000000080008009ULL, 0x000000008000000AULL,
    0x000000008000808BULL, 0x800000000000008BULL, 0x8000000000008089ULL,
    0x8000000000008003ULL, 0x8000000000008002ULL, 0x8000000000000080ULL,
    0x000000000000800AULL, 0x800000008000000AULL, 0x8000000080008081ULL,
    0x8000000000008080ULL, 0x0000000080000001ULL, 0x8000000080008008ULL,
};

static inline uint64_t rol64(uint64_t x, unsigned r) {
    return (x << r) | (x >> (64U - r));
}

/* Explicit checked byte-addressed memory helpers (charged at K + width load/store). */
static uint64_t load_u64_checked(const uint64_t *base, uint64_t idx, uint64_t len) {
    uint64_t byte_off = idx << 3U;
    uint64_t byte_lim = len << 3U;
    if ((byte_off & 7ULL) != 0ULL || byte_off >= byte_lim) { return 0ULL; }
    return base[idx];
}

static void store_u64_checked(uint64_t *base, uint64_t idx, uint64_t len, uint64_t val) {
    uint64_t byte_off = idx << 3U;
    uint64_t byte_lim = len << 3U;
    if ((byte_off & 7ULL) != 0ULL || byte_off >= byte_lim) { return; }
    base[idx] = val;
}

static uint8_t load_u8_checked(const uint8_t *base, uint64_t idx, uint64_t len) {
    if (idx >= len) { return 0U; }
    return base[idx];
}

static void store_u8_checked(uint8_t *base, uint64_t idx, uint64_t len, uint8_t val) {
    if (idx >= len) { return; }
    base[idx] = val;
}

static word256 load_w256_checked(const word256 *base, uint64_t idx, uint64_t len) {
    word256 z = {0ULL, 0ULL, 0ULL, 0ULL};
    uint64_t byte_off = idx << 5U;
    uint64_t byte_lim = len << 5U;
    if ((byte_off & 31ULL) != 0ULL || byte_off >= byte_lim) { return z; }
    const uint64_t *p = (const uint64_t *)base;
    uint64_t base_i = idx << 2U;
    uint64_t lim_i  = len << 2U;
    z.w0 = load_u64_checked(p, base_i + 0ULL, lim_i);
    z.w1 = load_u64_checked(p, base_i + 1ULL, lim_i);
    z.w2 = load_u64_checked(p, base_i + 2ULL, lim_i);
    z.w3 = load_u64_checked(p, base_i + 3ULL, lim_i);
    return z;
}

static void store_w256_checked(word256 *base, uint64_t idx, uint64_t len, word256 val) {
    uint64_t byte_off = idx << 5U;
    uint64_t byte_lim = len << 5U;
    if ((byte_off & 31ULL) != 0ULL || byte_off >= byte_lim) { return; }
    uint64_t *p = (uint64_t *)base;
    uint64_t base_i = idx << 2U;
    uint64_t lim_i  = len << 2U;
    store_u64_checked(p, base_i + 0ULL, lim_i, val.w0);
    store_u64_checked(p, base_i + 1ULL, lim_i, val.w1);
    store_u64_checked(p, base_i + 2ULL, lim_i, val.w2);
    store_u64_checked(p, base_i + 3ULL, lim_i, val.w3);
}

/* Explicit 256-bit arithmetic primitives (old_word_ram_primitive_caps). */
static inline word256 w256_add(word256 a, word256 b) {
    word256 r;
    uint64_t c0, c1, c2;
    r.w0 = a.w0 + b.w0; c0 = (r.w0 < a.w0) ? 1ULL : 0ULL;
    r.w1 = a.w1 + b.w1; c1 = (r.w1 < a.w1) ? 1ULL : 0ULL;
    r.w1 = r.w1 + c0;   if (r.w1 < c0) { c1 = 1ULL; }
    r.w2 = a.w2 + b.w2; c2 = (r.w2 < a.w2) ? 1ULL : 0ULL;
    r.w2 = r.w2 + c1;   if (r.w2 < c1) { c2 = 1ULL; }
    r.w3 = a.w3 + b.w3 + c2;
    return r;
}

static inline word256 w256_sub(word256 a, word256 b) {
    word256 r;
    uint64_t b0, b1, b2;
    b0 = (a.w0 < b.w0) ? 1ULL : 0ULL; r.w0 = a.w0 - b.w0;
    uint64_t t1 = a.w1 - b.w1; b1 = (a.w1 < b.w1) ? 1ULL : 0ULL;
    if (t1 < b0) { b1 = 1ULL; } r.w1 = t1 - b0;
    uint64_t t2 = a.w2 - b.w2; b2 = (a.w2 < b.w2) ? 1ULL : 0ULL;
    if (t2 < b1) { b2 = 1ULL; } r.w2 = t2 - b1;
    r.w3 = a.w3 - b.w3 - b2;
    return r;
}

static inline uint32_t w256_eq(word256 a, word256 b) {
    return (uint32_t)(((a.w0 ^ b.w0) | (a.w1 ^ b.w1) | (a.w2 ^ b.w2) | (a.w3 ^ b.w3)) == 0ULL);
}

static inline uint32_t w256_lt(word256 a, word256 b) {
    if (a.w3 != b.w3) return (uint32_t)(a.w3 < b.w3);
    if (a.w2 != b.w2) return (uint32_t)(a.w2 < b.w2);
    if (a.w1 != b.w1) return (uint32_t)(a.w1 < b.w1);
    return (uint32_t)(a.w0 < b.w0);
}

/* Branch-free SWAR 64-bit popcount (freestanding, zero builtins). */
static uint32_t swar_popcount64(uint64_t x) {
    x = x - ((x >> 1U) & 0x5555555555555555ULL);
    x = (x & 0x3333333333333333ULL) + ((x >> 2U) & 0x3333333333333333ULL);
    x = (x + (x >> 4U)) & 0x0F0F0F0F0F0F0F0FULL;
    x = x + (x >> 8U);
    x = x + (x >> 16U);
    x = x + (x >> 32U);
    return (uint32_t)(x & 0x7FULL);
}

/* Complete 24-round Keccak-f[1600] permutation (charged as 1 target_compression = N(24) = 153,600g). */
static void KeccakP1600_r24(uint64_t A[25]) {
    for (uint32_t rnd = 0U; rnd < TARGET_ROUNDS; ++rnd) {
        uint64_t C0 = A[0]^A[5]^A[10]^A[15]^A[20];
        uint64_t C1 = A[1]^A[6]^A[11]^A[16]^A[21];
        uint64_t C2 = A[2]^A[7]^A[12]^A[17]^A[22];
        uint64_t C3 = A[3]^A[8]^A[13]^A[18]^A[23];
        uint64_t C4 = A[4]^A[9]^A[14]^A[19]^A[24];
        uint64_t D0 = C4 ^ rol64(C1, 1U);
        uint64_t D1 = C0 ^ rol64(C2, 1U);
        uint64_t D2 = C1 ^ rol64(C3, 1U);
        uint64_t D3 = C2 ^ rol64(C4, 1U);
        uint64_t D4 = C3 ^ rol64(C0, 1U);

        uint64_t B[25];
        B[0]  = A[0] ^ D0;              B[10] = rol64(A[1] ^ D1, 1U);
        B[20] = rol64(A[2] ^ D2, 62U);  B[5]  = rol64(A[3] ^ D3, 28U);
        B[15] = rol64(A[4] ^ D4, 27U);  B[16] = rol64(A[5] ^ D0, 36U);
        B[1]  = rol64(A[6] ^ D1, 44U);  B[11] = rol64(A[7] ^ D2, 6U);
        B[21] = rol64(A[8] ^ D3, 55U);  B[6]  = rol64(A[9] ^ D4, 20U);
        B[7]  = rol64(A[10] ^ D0, 3U);  B[17] = rol64(A[11] ^ D1, 10U);
        B[2]  = rol64(A[12] ^ D2, 43U); B[12] = rol64(A[13] ^ D3, 25U);
        B[22] = rol64(A[14] ^ D4, 39U); B[23] = rol64(A[15] ^ D0, 41U);
        B[8]  = rol64(A[16] ^ D1, 45U); B[18] = rol64(A[17] ^ D2, 15U);
        B[3]  = rol64(A[18] ^ D3, 21U); B[13] = rol64(A[19] ^ D4, 8U);
        B[14] = rol64(A[20] ^ D0, 18U); B[24] = rol64(A[21] ^ D1, 2U);
        B[9]  = rol64(A[22] ^ D2, 61U); B[19] = rol64(A[23] ^ D3, 56U);
        B[4]  = rol64(A[24] ^ D4, 14U);

        for (uint32_t y = 0U; y < 25U; y += 5U) {
            A[y+0U] = B[y+0U] ^ ((~B[y+1U]) & B[y+2U]);
            A[y+1U] = B[y+1U] ^ ((~B[y+2U]) & B[y+3U]);
            A[y+2U] = B[y+2U] ^ ((~B[y+3U]) & B[y+4U]);
            A[y+3U] = B[y+3U] ^ ((~B[y+4U]) & B[y+0U]);
            A[y+4U] = B[y+4U] ^ ((~B[y+0U]) & B[y+1U]);
        }
        A[0] ^= load_u64_checked(KECCAK_RC, (uint64_t)rnd, 24ULL);
    }
}

/* Phase 0: Deterministic zero-advice online preprocessing scan. */
static uint32_t PreprocessM1(PrepResult *out, uint64_t t_start, uint64_t t_limit) {
    out->valid = 0U;
    for (uint64_t t = t_start; t < t_limit; ++t) {
        uint64_t S1[25];
        for (uint32_t i = 0U; i < 25U; ++i) { S1[i] = 0ULL; }
        S1[0] = t;
        KeccakP1600_r24(S1);
        if (((S1[16] ^ S1[21]) >> 56U) != 0x86ULL) { continue; }

        uint64_t C0_1 = ~S1[21];
        uint64_t C0_4 = S1[19];
        uint64_t D0_1 = S1[21];
        uint64_t D0_3 = S1[18];
        uint64_t D0_4 = ~S1[24];
        uint64_t C0_2 = D0_3 ^ rol64(C0_4, 1U);
        uint64_t C0_0 = D0_1 ^ rol64(C0_2, 1U);
        uint64_t C0_3 = D0_4 ^ rol64(C0_0, 1U);
        uint64_t D0_0 = C0_4 ^ rol64(C0_1, 1U);
        uint64_t D0_2 = C0_1 ^ rol64(C0_3, 1U);

        uint64_t M41 = rol64(S1[22] ^ D0_2, 61U);
        uint64_t M32 = rol64(S1[19] ^ D0_4, 8U);
        uint64_t M33 = rol64(S1[17] ^ D0_2, 15U);
        uint64_t M43 = rol64(S1[23] ^ D0_3, 56U);
        uint64_t M42 = rol64(S1[20] ^ D0_0, 18U);

        uint64_t c32 = M32 ^ (~M42);
        uint64_t c33 = M33 ^ (~M43);
        uint64_t d1_3 = c32 & c33;
        uint64_t n41 = ~M41, n42 = ~M42, n43 = ~M43;
        uint64_t d1_4 = (n41 & n42) | (n42 & n43) | (n41 & n43);

        uint32_t z41 = swar_popcount64(n41);
        uint32_t pen = ((z41 << 2U) + (z41 << 1U))
            + swar_popcount64(M32)
            + swar_popcount64(c33 ^ d1_3)
            + swar_popcount64(d1_3)
            + (swar_popcount64(~(M41 ^ d1_4)) << 1U)
            + (swar_popcount64(c32 ^ d1_3) << 1U)
            + (swar_popcount64(~(M43 ^ d1_4)) << 1U)
            + swar_popcount64(M41 & d1_3)
            + (swar_popcount64(rol64(M41, 55U) & (~rol64(M42 ^ d1_4, 39U))) << 1U);

        if (pen <= SPEC_PEN_TARGET) {
            for (uint32_t i = 0U; i < 25U; ++i) {
                store_u64_checked(out->S1, (uint64_t)i, 25ULL, S1[i]);
            }
            out->D0[0] = D0_0; out->D0[1] = D0_1; out->D0[2] = D0_2;
            out->D0[3] = D0_3; out->D0[4] = D0_4;
            out->M41 = M41; out->M32 = M32; out->M33 = M33;
            out->M43 = M43; out->M42 = M42;
            out->d1_3 = d1_3; out->d1_4 = d1_4;
            out->K0 = C0_0 ^ S1[20];
            out->K2 = C0_2 ^ S1[17] ^ S1[22] ^ D0_2;
            out->K3 = C0_3 ^ S1[18] ^ S1[23] ^ D0_3;
            out->t_star = t;
            out->pen_tot = pen;
            out->valid = 1U;
            return 1U;
        }
    }
    return 0U;
}

/* Phase 1: Verify online-derived Phase 0 constants match compile-time SPEC_* bit-for-bit. */
static uint32_t VerifyOnlineSpecMatch(const PrepResult *p) {
    if (p->valid == 0U) return 0U;
    uint64_t diff = 0ULL;
    diff |= (p->t_star ^ SPEC_T_STAR);
    diff |= (p->M41    ^ SPEC_M41);
    diff |= (p->M32    ^ SPEC_M32);
    diff |= (p->M33    ^ SPEC_M33);
    diff |= (p->M43    ^ SPEC_M43);
    diff |= (p->M42    ^ SPEC_M42);
    diff |= (p->d1_3   ^ SPEC_D1_3);
    diff |= (p->d1_4   ^ SPEC_D1_4);
    diff |= (p->K0     ^ SPEC_K0);
    diff |= (p->K2     ^ SPEC_K2);
    diff |= (p->K3     ^ SPEC_K3);
    return (uint32_t)(diff == 0ULL);
}

#define KECCAK_FULL_ROUND(A, RC_VAL) do { \
    uint64_t C0 = (A)[0]^(A)[5]^(A)[10]^(A)[15]^(A)[20]; \
    uint64_t C1 = (A)[1]^(A)[6]^(A)[11]^(A)[16]^(A)[21]; \
    uint64_t C2 = (A)[2]^(A)[7]^(A)[12]^(A)[17]^(A)[22]; \
    uint64_t C3 = (A)[3]^(A)[8]^(A)[13]^(A)[18]^(A)[23]; \
    uint64_t C4 = (A)[4]^(A)[9]^(A)[14]^(A)[19]^(A)[24]; \
    uint64_t D0 = C4 ^ rol64(C1, 1U); \
    uint64_t D1 = C0 ^ rol64(C2, 1U); \
    uint64_t D2 = C1 ^ rol64(C3, 1U); \
    uint64_t D3 = C2 ^ rol64(C4, 1U); \
    uint64_t D4 = C3 ^ rol64(C0, 1U); \
    uint64_t b0  = (A)[0] ^ D0; \
    uint64_t b10 = rol64((A)[1] ^ D1, 1U); \
    uint64_t b20 = rol64((A)[2] ^ D2, 62U); \
    uint64_t b5  = rol64((A)[3] ^ D3, 28U); \
    uint64_t b15 = rol64((A)[4] ^ D4, 27U); \
    uint64_t b16 = rol64((A)[5] ^ D0, 36U); \
    uint64_t b1  = rol64((A)[6] ^ D1, 44U); \
    uint64_t b11 = rol64((A)[7] ^ D2, 6U); \
    uint64_t b21 = rol64((A)[8] ^ D3, 55U); \
    uint64_t b6  = rol64((A)[9] ^ D4, 20U); \
    uint64_t b7  = rol64((A)[10] ^ D0, 3U); \
    uint64_t b17 = rol64((A)[11] ^ D1, 10U); \
    uint64_t b2  = rol64((A)[12] ^ D2, 43U); \
    uint64_t b12 = rol64((A)[13] ^ D3, 25U); \
    uint64_t b22 = rol64((A)[14] ^ D4, 39U); \
    uint64_t b23 = rol64((A)[15] ^ D0, 41U); \
    uint64_t b8  = rol64((A)[16] ^ D1, 45U); \
    uint64_t b18 = rol64((A)[17] ^ D2, 15U); \
    uint64_t b3  = rol64((A)[18] ^ D3, 21U); \
    uint64_t b13 = rol64((A)[19] ^ D4, 8U); \
    uint64_t b14 = rol64((A)[20] ^ D0, 18U); \
    uint64_t b24 = rol64((A)[21] ^ D1, 2U); \
    uint64_t b9  = rol64((A)[22] ^ D2, 61U); \
    uint64_t b19 = rol64((A)[23] ^ D3, 56U); \
    uint64_t b4  = rol64((A)[24] ^ D4, 14U); \
    (A)[0]  = b0  ^ ((~b1)  & b2)  ^ (RC_VAL); \
    (A)[1]  = b1  ^ ((~b2)  & b3); \
    (A)[2]  = b2  ^ ((~b3)  & b4); \
    (A)[3]  = b3  ^ ((~b4)  & b0); \
    (A)[4]  = b4  ^ ((~b0)  & b1); \
    (A)[5]  = b5  ^ ((~b6)  & b7); \
    (A)[6]  = b6  ^ ((~b7)  & b8); \
    (A)[7]  = b7  ^ ((~b8)  & b9); \
    (A)[8]  = b8  ^ ((~b9)  & b5); \
    (A)[9]  = b9  ^ ((~b5)  & b6); \
    (A)[10] = b10 ^ ((~b11) & b12); \
    (A)[11] = b11 ^ ((~b12) & b13); \
    (A)[12] = b12 ^ ((~b13) & b14); \
    (A)[13] = b13 ^ ((~b14) & b10); \
    (A)[14] = b14 ^ ((~b10) & b11); \
    (A)[15] = b15 ^ ((~b16) & b17); \
    (A)[16] = b16 ^ ((~b17) & b18); \
    (A)[17] = b17 ^ ((~b18) & b19); \
    (A)[18] = b18 ^ ((~b19) & b15); \
    (A)[19] = b19 ^ ((~b15) & b16); \
    (A)[20] = b20 ^ ((~b21) & b22); \
    (A)[21] = b21 ^ ((~b22) & b23); \
    (A)[22] = b22 ^ ((~b23) & b24); \
    (A)[23] = b23 ^ ((~b24) & b20); \
    (A)[24] = b24 ^ ((~b20) & b21); \
} while (0)

/* Straight-line hot-path step circuit: 104,501 XOR1 + 34,506 AND1 = 139,007 gates. */
static inline __attribute__((always_inline)) word256 EvalStepF(word256 x) {
    uint64_t v2_0 = x.w0, v2_1 = x.w1, v3_0 = x.w2, v3_1 = x.w3;
    uint64_t v2_2 = v2_0 ^ v2_1 ^ SPEC_K2;
    uint64_t v3_2 = v3_0 ^ v3_1 ^ SPEC_K3;
    uint64_t r_v20_62 = rol64(v2_0, 62U);
    uint64_t r_v21_6  = rol64(v2_1, 6U);
    uint64_t r_v22_43 = rol64(v2_2, 43U);
    uint64_t r_v30_28 = rol64(v3_0, 28U);
    uint64_t r_v31_55 = rol64(v3_1, 55U);
    uint64_t r_v32_25 = rol64(v3_2, 25U);

    uint64_t Q1 = (~r_v21_6)  & r_v32_25;
    uint64_t Q2 = (~r_v20_62) & r_v31_55;

    uint64_t C4 = Q2 ^ SPEC_C4_TOT;
    uint64_t C2 = rol64(C4, 1U) ^ SPEC_D1_3;
    uint64_t C0 = rol64(C2, 1U);
    uint64_t C3 = rol64(C0, 1U) ^ SPEC_D1_4;

    uint64_t A1_20 = ~r_v22_43;
    uint64_t A1_22 = r_v32_25 ^ SPEC_C22;
    uint64_t A1_21 = C2 ^ A1_20 ^ A1_22 ^ SPEC_C23;
    uint64_t r_v02_3 = A1_21 ^ SPEC_M41;
    uint64_t v0_2 = rol64(r_v02_3, 61U);

    uint64_t A1_01 = r_v30_28 ^ r_v02_3;
    uint64_t A1_02 = ~Q1;
    uint64_t A1_04 = r_v20_62;
    uint64_t A1_00 = C0 ^ A1_01 ^ A1_02 ^ (~0ULL) ^ A1_04;
    uint64_t v0_0 = A1_00 ^ r_v22_43 ^ 0x0000000000000001ULL;

    uint64_t A1_31 = r_v30_28 & (~SPEC_M41);
    uint64_t A1_34 = C3 ^ A1_31 ^ SPEC_C3_TOT;
    uint64_t r_v03_41 = A1_34 ^ r_v20_62;
    uint64_t v0_3 = rol64(r_v03_41, 23U);
    uint64_t v0_1 = v0_3 ^ v0_0 ^ v0_2 ^ SPEC_K0;
    uint64_t r_v01_36 = rol64(v0_1, 36U);

    uint64_t A1_12 = r_v21_6 ^ ((~r_v32_25) & SPEC_M32);
    uint64_t A1_13 = r_v01_36 ^ SPEC_M33;
    uint64_t A1_14 = r_v31_55 ^ r_v03_41;

    uint64_t C1_col1 = A1_12 ^ A1_13 ^ A1_14;
    uint64_t D1_0 = C4 ^ rol64(C1_col1, 1U);
    uint64_t D1_2 = C1_col1 ^ rol64(C3, 1U);

    uint64_t b0  = A1_00 ^ D1_0;
    /* b10 = 0 (since A1[1,0] = 0 and D1[1] = 0) */
    uint64_t b20 = rol64(A1_20 ^ D1_2, 62U);
    uint64_t b5  = rol64(SPEC_D1_3, 28U);
    uint64_t b15 = rol64((~0ULL) ^ SPEC_D1_4, 27U);

    uint64_t b16 = rol64(A1_01 ^ D1_0, 36U);
    /* b1 = 0 (since A1[1,1] = 0 and D1[1] = 0) */
    uint64_t b11 = rol64(A1_21 ^ D1_2, 6U);
    uint64_t b21 = rol64(A1_31 ^ SPEC_D1_3, 55U);
    uint64_t b6  = rol64(SPEC_M41 ^ SPEC_D1_4, 20U);

    uint64_t b7  = rol64(A1_02 ^ D1_0, 3U);
    uint64_t b17 = rol64(A1_12, 10U);
    uint64_t b2  = rol64(A1_22 ^ D1_2, 43U);
    uint64_t b12 = rol64(SPEC_C32 ^ SPEC_D1_3, 25U);
    uint64_t b22 = rol64(SPEC_M42 ^ SPEC_D1_4, 39U);

    uint64_t b23 = rol64((~0ULL) ^ D1_0, 41U);
    uint64_t b8  = rol64(A1_13, 45U);
    uint64_t b18 = rol64(SPEC_C23 ^ D1_2, 15U);
    uint64_t b3  = rol64(SPEC_C33 ^ SPEC_D1_3, 21U);
    uint64_t b13 = rol64(SPEC_M43 ^ SPEC_D1_4, 8U);

    uint64_t b14 = rol64(A1_04 ^ D1_0, 18U);
    uint64_t b24 = rol64(A1_14, 2U);
    uint64_t b9  = rol64(D1_2, 61U);
    uint64_t b19 = rol64(A1_34 ^ SPEC_D1_3, 56U);
    uint64_t b4  = rol64(Q2 ^ SPEC_D1_4, 14U);

    uint64_t A[25];
    /* Explicit simplified chi_1 (b1 = 0, b10 = 0; b3,b5,b6,b12,b13,b15,b22 compile-time constant): */
    A[0]  = b0  ^ b2 ^ 0x0000000000008082ULL;
    A[1]  = (~b2) & b3;
    A[2]  = b2  ^ ((~b3)  & b4);
    A[3]  = b3  ^ ((~b4)  & b0);
    A[4]  = b4;
    A[5]  = b5  ^ ((~b6)  & b7);
    A[6]  = b6  ^ ((~b7)  & b8);
    A[7]  = b7  ^ ((~b8)  & b9);
    A[8]  = b8  ^ ((~b9)  & b5);
    A[9]  = b9  ^ ((~b5)  & b6);
    A[10] = (~b11) & b12;
    A[11] = b11 ^ ((~b12) & b13);
    A[12] = b12 ^ ((~b13) & b14);
    A[13] = b13;
    A[14] = b14 ^ b11;
    A[15] = b15 ^ ((~b16) & b17);
    A[16] = b16 ^ ((~b17) & b18);
    A[17] = b17 ^ ((~b18) & b19);
    A[18] = b18 ^ ((~b19) & b15);
    A[19] = b19 ^ ((~b15) & b16);
    A[20] = b20 ^ ((~b21) & b22);
    A[21] = b21 ^ ((~b22) & b23);
    A[22] = b22 ^ ((~b23) & b24);
    A[23] = b23 ^ ((~b24) & b20);
    A[24] = b24 ^ ((~b20) & b21);

    KECCAK_FULL_ROUND(A, 0x800000000000808AULL);
    KECCAK_FULL_ROUND(A, 0x8000000080008000ULL);
    KECCAK_FULL_ROUND(A, 0x000000000000808BULL);
    KECCAK_FULL_ROUND(A, 0x0000000080000001ULL);
    KECCAK_FULL_ROUND(A, 0x8000000080008081ULL);
    KECCAK_FULL_ROUND(A, 0x8000000000008009ULL);
    KECCAK_FULL_ROUND(A, 0x000000000000008AULL);
    KECCAK_FULL_ROUND(A, 0x0000000000000088ULL);
    KECCAK_FULL_ROUND(A, 0x0000000080008009ULL);
    KECCAK_FULL_ROUND(A, 0x000000008000000AULL);
    KECCAK_FULL_ROUND(A, 0x000000008000808BULL);
    KECCAK_FULL_ROUND(A, 0x800000000000008BULL);
    KECCAK_FULL_ROUND(A, 0x8000000000008089ULL);
    KECCAK_FULL_ROUND(A, 0x8000000000008003ULL);
    KECCAK_FULL_ROUND(A, 0x8000000000008002ULL);
    KECCAK_FULL_ROUND(A, 0x8000000000000080ULL);
    KECCAK_FULL_ROUND(A, 0x000000000000800AULL);
    KECCAK_FULL_ROUND(A, 0x800000008000000AULL);
    KECCAK_FULL_ROUND(A, 0x8000000080008081ULL);
    KECCAK_FULL_ROUND(A, 0x8000000000008080ULL);
    KECCAK_FULL_ROUND(A, 0x0000000080000001ULL);

    {
        uint64_t fC0 = A[0]^A[5]^A[10]^A[15]^A[20];
        uint64_t fC1 = A[1]^A[6]^A[11]^A[16]^A[21];
        uint64_t fC2 = A[2]^A[7]^A[12]^A[17]^A[22];
        uint64_t fC3 = A[3]^A[8]^A[13]^A[18]^A[23];
        uint64_t fC4 = A[4]^A[9]^A[14]^A[19]^A[24];
        uint64_t fD0 = fC4 ^ rol64(fC1, 1U);
        uint64_t fD1 = fC0 ^ rol64(fC2, 1U);
        uint64_t fD2 = fC1 ^ rol64(fC3, 1U);
        uint64_t fD3 = fC2 ^ rol64(fC4, 1U);
        uint64_t fD4 = fC3 ^ rol64(fC0, 1U);
        uint64_t fb0 = A[0] ^ fD0;
        uint64_t fb1 = rol64(A[6]  ^ fD1, 44U);
        uint64_t fb2 = rol64(A[12] ^ fD2, 43U);
        uint64_t fb3 = rol64(A[18] ^ fD3, 21U);
        uint64_t fb4 = rol64(A[24] ^ fD4, 14U);
        word256 out;
        out.w0 = fb0 ^ ((~fb1) & fb2) ^ 0x8000000080008008ULL;
        out.w1 = fb1 ^ ((~fb2) & fb3);
        out.w2 = fb2 ^ ((~fb3) & fb4);
        out.w3 = fb3 ^ ((~fb4) & fb0);
        return out;
    }
}

/* Single non-inlined wrapper for Phase 2 slow-path & Phase 3 replay. */
static __attribute__((noinline)) word256 EvalStepF_Cold(word256 x) {
    return EvalStepF(x);
}

/* Fast 28-bit prefilter: exact 27 OR1 reduction tree (14+7+3+2+1). Returns 0 iff bits 0..27 == 0. */
static inline __attribute__((always_inline)) uint32_t OrLow28(word256 x) {
    uint64_t v = x.w0;
    v = (v & 0x3FFFULL) | ((v >> 14U) & 0x3FFFULL);
    v = (v & 0x007FULL) | ((v >> 7U)  & 0x007FULL);
    v = (v & 0x000FULL) | ((v >> 4U)  & 0x0007ULL);
    v = (v & 0x0003ULL) | ((v >> 2U)  & 0x0003ULL);
    v = (v & 0x0001ULL) | ((v >> 1U)  & 0x0001ULL);
    return (uint32_t)v;
}

/* Exact DP predicate: theta = 13 / 2^116. Returns 0 iff DP (exact 113 OR1 + 2 AND1 = 115 gates). */
static uint32_t NotDP13_116(word256 y) {
    uint64_t a = y.w0 | (y.w1 & 0x0000FFFFFFFFFFFFULL);
    a = (a & 0xFFFFFFFFULL) | (a >> 32U);
    a = (a & 0xFFFFULL)     | (a >> 16U);
    a = (a & 0xFFULL)       | (a >> 8U);
    a = (a & 0xFULL)        | (a >> 4U);
    a = (a & 0x3ULL)        | (a >> 2U);
    a = (a & 0x1ULL)        | (a >> 1U);
    uint64_t b0 = (y.w1 >> 48U) & 1ULL;
    uint64_t b1 = (y.w1 >> 49U) & 1ULL;
    uint64_t b2 = (y.w1 >> 50U) & 1ULL;
    uint64_t b3 = (y.w1 >> 51U) & 1ULL;
    uint64_t bad_nib = b3 & b2 & (b1 | b0); /* nib in {13, 14, 15} */
    return (uint32_t)(a | bad_nib);
}

/* Encode 256-bit state x into exact 271-byte FIPS-202 two-block message. */
static void EncodeMessage271(const PrepResult *p, word256 x, uint8_t out_msg[271]) {
    uint64_t v2_0 = x.w0, v2_1 = x.w1, v3_0 = x.w2, v3_1 = x.w3;
    uint64_t v2_2 = v2_0 ^ v2_1 ^ p->K2;
    uint64_t v3_2 = v3_0 ^ v3_1 ^ p->K3;
    uint64_t r_v20_62 = rol64(v2_0, 62U);
    uint64_t r_v21_6  = rol64(v2_1, 6U);
    uint64_t r_v22_43 = rol64(v2_2, 43U);
    uint64_t r_v30_28 = rol64(v3_0, 28U);
    uint64_t r_v31_55 = rol64(v3_1, 55U);
    uint64_t r_v32_25 = rol64(v3_2, 25U);

    uint64_t Q1 = (~r_v21_6)  & r_v32_25;
    uint64_t Q2 = (~r_v20_62) & r_v31_55;

    uint64_t c22 = (~p->M32) & p->M42;
    uint64_t c23 = (~p->M33) & p->M43;
    uint64_t c32 = p->M32 ^ (~p->M42);
    uint64_t c33 = p->M33 ^ (~p->M43);
    uint64_t c3_tot = c32 ^ c33;
    uint64_t c4_tot = (~0ULL) ^ p->M41 ^ p->M42 ^ p->M43;

    uint64_t C4 = Q2 ^ c4_tot;
    uint64_t C2 = rol64(C4, 1U) ^ p->d1_3;
    uint64_t C0 = rol64(C2, 1U);
    uint64_t C3 = rol64(C0, 1U) ^ p->d1_4;

    uint64_t A1_20 = ~r_v22_43;
    uint64_t A1_22 = r_v32_25 ^ c22;
    uint64_t A1_21 = C2 ^ A1_20 ^ A1_22 ^ c23;
    uint64_t r_v02_3 = A1_21 ^ p->M41;
    uint64_t v0_2 = rol64(r_v02_3, 61U);

    uint64_t A1_01 = r_v30_28 ^ r_v02_3;
    uint64_t A1_00 = C0 ^ A1_01 ^ (~Q1) ^ (~0ULL) ^ r_v20_62;
    uint64_t v0_0 = A1_00 ^ r_v22_43 ^ 0x0000000000000001ULL;

    uint64_t A1_31 = r_v30_28 & (~p->M41);
    uint64_t A1_34 = C3 ^ A1_31 ^ c3_tot;
    uint64_t r_v03_41 = A1_34 ^ r_v20_62;
    uint64_t v0_3 = rol64(r_v03_41, 23U);
    uint64_t v0_1 = v0_3 ^ v0_0 ^ v0_2 ^ p->K0;

    /* Block 1 (136 bytes): t_star in lanes[0], zeros in lanes[1..16] (constant shifts only) */
    uint64_t tmp_t = p->t_star;
    for (uint32_t b = 0U; b < 8U; ++b) {
        store_u8_checked(out_msg, (uint64_t)b, 271ULL, (uint8_t)(tmp_t & 0xFFULL));
        tmp_t >>= 8U;
    }
    for (uint32_t b = 8U; b < 136U; ++b) {
        store_u8_checked(out_msg, (uint64_t)b, 271ULL, 0U);
    }

    /* Block 2 (135 bytes): M2[i] = A0[i] ^ S1[i] */
    uint64_t A0[17];
    A0[0]  = v0_0 ^ p->D0[0];
    A0[1]  = (~0ULL) ^ p->D0[1];
    A0[2]  = v2_0 ^ p->D0[2];
    A0[3]  = v3_0 ^ p->D0[3];
    A0[4]  = (~0ULL) ^ p->D0[4];
    A0[5]  = v0_1 ^ p->D0[0];
    A0[6]  = p->D0[1];
    A0[7]  = v2_1 ^ p->D0[2];
    A0[8]  = v3_1 ^ p->D0[3];
    A0[9]  = p->D0[4];
    A0[10] = v0_2 ^ p->D0[0];
    A0[11] = p->D0[1];
    A0[12] = v2_2 ^ p->D0[2];
    A0[13] = v3_2 ^ p->D0[3];
    A0[14] = p->D0[4];
    A0[15] = v0_3 ^ p->D0[0];
    A0[16] = p->D0[1];

    for (uint32_t i = 0U; i < 17U; ++i) {
        uint64_t m2 = A0[i] ^ load_u64_checked(p->S1, (uint64_t)i, 25ULL);
        uint32_t nbytes = (i == 16U) ? 7U : 8U;
        for (uint32_t b = 0U; b < nbytes; ++b) {
            store_u8_checked(out_msg, 136ULL + (uint64_t)((i << 3U) + b), 271ULL,
                             (uint8_t)(m2 & 0xFFULL));
            m2 >>= 8U;
        }
    }
}

/* Complete IV=0 two-block FIPS-202 SHA3-256 (r=24) hash for Phase 3 verification (constant shifts only). */
static word256 HashComplete271(const uint8_t msg[271]) {
    uint64_t st[25];
    for (uint32_t i = 0U; i < 25U; ++i) { st[i] = 0ULL; }
    for (uint32_t i = 0U; i < 17U; ++i) {
        uint64_t w = 0ULL;
        for (uint32_t b = 0U; b < 8U; ++b) {
            uint32_t rev = 7U - b;
            uint64_t byte_v = (uint64_t)load_u8_checked(msg, (uint64_t)((i << 3U) + rev), 271ULL);
            w = (w << 8U) | byte_v;
        }
        st[i] ^= w;
    }
    KeccakP1600_r24(st);
    for (uint32_t i = 0U; i < 17U; ++i) {
        uint64_t w = 0ULL;
        uint32_t nbytes = (i == 16U) ? 7U : 8U;
        if (i == 16U) { w = 0x86ULL; }
        for (uint32_t b = 0U; b < nbytes; ++b) {
            uint32_t rev = (nbytes - 1U) - b;
            uint64_t byte_v = (uint64_t)load_u8_checked(msg, 136ULL + (uint64_t)((i << 3U) + rev), 271ULL);
            w = (w << 8U) | byte_v;
        }
        st[i] ^= w;
    }
    KeccakP1600_r24(st);
    word256 d = {st[0], st[1], st[2], st[3]};
    return d;
}

static uint32_t VerifyCompleteCollision(const uint8_t ma[271], const uint8_t mb[271]) {
    uint32_t any_diff = 0U;
    for (uint32_t i = 0U; i < 271U; ++i) {
        uint8_t ba = load_u8_checked(ma, (uint64_t)i, 271ULL);
        uint8_t bb = load_u8_checked(mb, (uint64_t)i, 271ULL);
        if (ba != bb) { any_diff = 1U; }
    }
    if (any_diff == 0U) { return 0U; }
    word256 da = HashComplete271(ma);
    word256 db = HashComplete271(mb);
    return w256_eq(da, db);
}

#define STEP1(x, nz)  do { (x) = EvalStepF(x); (nz) &= OrLow28(x); } while (0)
#define STEP4(x, nz)  do { STEP1(x, nz); STEP1(x, nz); STEP1(x, nz); STEP1(x, nz); } while (0)
#define STEP16(x, nz) do { STEP4(x, nz); STEP4(x, nz); STEP4(x, nz); STEP4(x, nz); } while (0)
#define STEP32(x, nz) do { STEP16(x, nz); STEP16(x, nz); } while (0)

/* Phase 2 + Phase 3 top-level entry point (random salt S0 supplied by randomness oracle). */
uint32_t RunAttackR24(word256 S0) {
    /* Phase 0: Deterministic preprocessing (0 B nonuniform advice) */
    if (PreprocessM1(&g_prep, 0ULL, T_PREP_LIMIT) == 0U) { return 0U; }
    /* Phase 1: Verify online constants match compile-time SPEC_* */
    if (VerifyOnlineSpecMatch(&g_prep) == 0U) { return 0U; }

    /* Zero-initialize aligned 512 KiB DP table */
    for (uint32_t i = 0U; i < DP_SLOTS; ++i) {
        store_u64_checked(g_mem.dp_table, (uint64_t)i, (uint64_t)DP_SLOTS, 0ULL);
    }

    word256 h_max = {H_MAX_W0, H_MAX_W1, H_MAX_W2, H_MAX_W3};
    word256 hit_count = {0ULL, 0ULL, 0ULL, 0ULL};
    word256 one256 = {1ULL, 0ULL, 0ULL, 0ULL};

    uint32_t dp_count = 0U;
    uint32_t cur_tid = 0U;
    uint64_t cur_trail_blocks = 0ULL;
    word256 x = S0;
    store_w256_checked(g_ckpt2, 0ULL, (uint64_t)CKPT_COUNT, x);

    uint32_t found = 0U;
    uint32_t match_tid1 = 0U, match_tid2 = 0U;
    word256 match_dp = {0ULL, 0ULL, 0ULL, 0ULL};
    word256 len2 = {0ULL, 0ULL, 0ULL, 0ULL};

    /* Phase 2: Super-batched serial distinguished-point walk */
    for (uint64_t hi = 0ULL; hi < HI_MAX && found == 0U; ++hi) {
        uint32_t trail_reset = 0U;
        for (uint64_t mid = 0ULL; mid < MID_MAX && found == 0U && trail_reset == 0U; ++mid) {
            word256 x_save = x;
            uint32_t all_nz = 1U;
            uint32_t lo = 0U;
            do {
                STEP32(x, all_nz);
                lo = lo + 1U;
            } while (lo != M_INNER);

            if (all_nz == 0U) {
                if (w256_lt(hit_count, h_max) == 0U) { return 0U; }
                hit_count = w256_add(hit_count, one256);
                word256 y = x_save;
                for (uint32_t s = 0U; s < SUPER_STEPS; ++s) {
                    y = EvalStepF_Cold(y);
                    if (NotDP13_116(y) == 0U) {
                        uint32_t bucket = (uint32_t)(((y.w1 >> 52U) | ((y.w2 & 0xFULL) << 12U)) & DP_SLOT_MASK);
                        uint64_t tag47  = (y.w2 >> 4U) & 0x00007FFFFFFFFFFFULL;
                        uint32_t inserted = 0U;
                        for (uint32_t p = 0U; p < P_MAX; ++p) {
                            uint32_t slot_idx = (bucket + p) & DP_SLOT_MASK;
                            uint64_t entry = load_u64_checked(g_mem.dp_table, (uint64_t)slot_idx, (uint64_t)DP_SLOTS);
                            if ((entry >> 63U) == 0ULL) {
                                if (dp_count >= DP_MAX) { return 0U; }
                                uint64_t packed = (1ULL << 63U) | (tag47 << 16U) | ((uint64_t)cur_tid & 0xFFFFULL);
                                store_u64_checked(g_mem.dp_table, (uint64_t)slot_idx, (uint64_t)DP_SLOTS, packed);
                                dp_count = dp_count + 1U;
                                inserted = 1U;
                                break;
                            }
                            if (((entry >> 16U) & 0x00007FFFFFFFFFFFULL) == tag47) {
                                match_tid1 = (uint32_t)(entry & 0xFFFFULL);
                                match_tid2 = cur_tid;
                                match_dp = y;
                                /* Exact carry-safe len2 = cur_trail_blocks * 2^65 + mid * 2^11 + (s + 1) */
                                uint64_t lo_part = (mid << 11U);
                                uint64_t add_s   = (uint64_t)(s + 1U);
                                len2.w0 = lo_part + add_s;
                                uint64_t c0   = (len2.w0 < lo_part) ? 1ULL : 0ULL;
                                uint64_t w1_a = (cur_trail_blocks << 1U);
                                uint64_t w1_b = (mid >> 53U) + c0;
                                len2.w1 = w1_a + w1_b;
                                uint64_t c1   = (len2.w1 < w1_a) ? 1ULL : 0ULL;
                                len2.w2 = (cur_trail_blocks >> 63U) + c1;
                                len2.w3 = 0ULL;
                                found = 1U;
                                inserted = 1U;
                                break;
                            }
                        }
                        if (inserted == 0U) { return 0U; }
                        if (found != 0U) { break; }
                        /* Start new trail at next outer block */
                        cur_tid = cur_tid + 1U;
                        if (cur_tid >= TID_MAX) { return 0U; }
                        cur_trail_blocks = 0ULL;
                        x = S0; x.w0 ^= (uint64_t)cur_tid;
                        store_w256_checked(g_ckpt2, 0ULL, (uint64_t)CKPT_COUNT, x);
                        trail_reset = 1U;
                        break;
                    }
                }
            }
        }
        if (found != 0U) { break; }
        if (trail_reset == 0U) {
            cur_trail_blocks = cur_trail_blocks + 1ULL;
            if ((cur_trail_blocks & CKPT_STRIDE_MASK) == 0ULL) {
                uint64_t cidx = cur_trail_blocks >> 43U;
                if (cidx >= (uint64_t)CKPT_COUNT) {
                    cur_tid = cur_tid + 1U;
                    if (cur_tid >= TID_MAX) { return 0U; }
                    cur_trail_blocks = 0ULL;
                    x = S0; x.w0 ^= (uint64_t)cur_tid;
                    store_w256_checked(g_ckpt2, 0ULL, (uint64_t)CKPT_COUNT, x);
                } else {
                    store_w256_checked(g_ckpt2, cidx, (uint64_t)CKPT_COUNT, x);
                }
            }
        }
    }

    if (found == 0U || match_tid1 == match_tid2) { return 0U; }

    /* Phase 3: Checkpointed binary-search collision extraction (reuses g_mem.ckpt1) */
    word256 p3_cap = {P3_CAP_W0, P3_CAP_W1, P3_CAP_W2, P3_CAP_W3};
    word256 p3_steps = {0ULL, 0ULL, 0ULL, 0ULL};
    word256 lmax_256 = {0ULL, 0x0020000000000000ULL, 0ULL, 0ULL}; /* 2^117 */
    word256 stride_256 = {0ULL, 0x0000100000000000ULL, 0ULL, 0ULL}; /* 2^108 */

    /* Step 3a: Replay trail 1 from seed1 up to L_MAX, recording checkpoints in g_mem.ckpt1 */
    word256 t1 = S0; t1.w0 ^= (uint64_t)match_tid1;
    store_w256_checked(g_mem.ckpt1, 0ULL, (uint64_t)CKPT_COUNT, t1);
    word256 len1 = {0ULL, 0ULL, 0ULL, 0ULL};
    uint32_t t1_found = 0U;
    uint64_t ck1_idx = 0ULL;
    word256 ck1_next = stride_256;
    while (w256_lt(len1, lmax_256) != 0U) {
        if (w256_lt(p3_steps, p3_cap) == 0U) { return 0U; }
        t1 = EvalStepF_Cold(t1);
        p3_steps = w256_add(p3_steps, one256);
        len1 = w256_add(len1, one256);
        if (w256_eq(len1, ck1_next) != 0U) {
            ck1_idx = ck1_idx + 1ULL;
            if (ck1_idx < (uint64_t)CKPT_COUNT) {
                store_w256_checked(g_mem.ckpt1, ck1_idx, (uint64_t)CKPT_COUNT, t1);
            }
            ck1_next = w256_add(ck1_next, stride_256);
        }
        if (w256_eq(t1, match_dp) != 0U) {
            t1_found = 1U;
            break;
        }
    }
    if (t1_found == 0U) { return 0U; }

    /* Step 3b: Determine longer/shorter trail and binary search over 512 checkpoints */
    word256 zero256 = {0ULL, 0ULL, 0ULL, 0ULL};
    uint32_t t1_longer = (w256_lt(len2, len1) != 0U) ? 1U : 0U;
    word256 diff_len = t1_longer ? w256_sub(len1, len2) : w256_sub(len2, len1);
    word256 short_len = t1_longer ? len2 : len1;
    if (w256_eq(short_len, zero256) != 0U) { return 0U; }
    word256 short_m1 = w256_sub(short_len, one256);
    uint64_t hi_c = (short_m1.w1 >> 44U) + 1ULL; /* ceil(short_len / 2^108), in [1, 512] */
    if (hi_c > (uint64_t)CKPT_COUNT) { hi_c = (uint64_t)CKPT_COUNT; }
    uint64_t lo_c = 0ULL;

    /* At query index m (0 <= m < hi_c): shorter trail is at step m*2^108 (exact ckpt[m]),
     * longer trail is at step diff_len + m*2^108 (jump to ckpt_long[q], advance rem < 2^108). */
    word256 rem_diff = {diff_len.w0, diff_len.w1 & 0x00000FFFFFFFFFFFULL, 0ULL, 0ULL};
    uint64_t q_diff = (diff_len.w1 >> 44U);

    for (uint32_t bs = 0U; bs < 9U && (lo_c + 1ULL < hi_c); ++bs) {
        uint64_t mid_c = (lo_c + hi_c) >> 1U;
        word256 s_state = t1_longer
            ? load_w256_checked(g_ckpt2, mid_c, (uint64_t)CKPT_COUNT)
            : load_w256_checked(g_mem.ckpt1, mid_c, (uint64_t)CKPT_COUNT);
        uint64_t l_idx = q_diff + mid_c;
        if (l_idx >= (uint64_t)CKPT_COUNT) { return 0U; }
        word256 l_state = t1_longer
            ? load_w256_checked(g_mem.ckpt1, l_idx, (uint64_t)CKPT_COUNT)
            : load_w256_checked(g_ckpt2, l_idx, (uint64_t)CKPT_COUNT);
        word256 adv = {0ULL, 0ULL, 0ULL, 0ULL};
        while (w256_lt(adv, rem_diff) != 0U) {
            if (w256_lt(p3_steps, p3_cap) == 0U) { return 0U; }
            l_state = EvalStepF_Cold(l_state);
            p3_steps = w256_add(p3_steps, one256);
            adv = w256_add(adv, one256);
        }
        if (w256_eq(s_state, l_state) != 0U) {
            hi_c = mid_c;
        } else {
            lo_c = mid_c;
        }
    }

    /* Step 3c: Linear scan inside interval [lo_c * 2^108, (lo_c + 1) * 2^108] */
    word256 s_cur = t1_longer
        ? load_w256_checked(g_ckpt2, lo_c, (uint64_t)CKPT_COUNT)
        : load_w256_checked(g_mem.ckpt1, lo_c, (uint64_t)CKPT_COUNT);
    uint64_t l_start_idx = q_diff + lo_c;
    if (l_start_idx >= (uint64_t)CKPT_COUNT) { return 0U; }
    word256 l_cur = t1_longer
        ? load_w256_checked(g_mem.ckpt1, l_start_idx, (uint64_t)CKPT_COUNT)
        : load_w256_checked(g_ckpt2, l_start_idx, (uint64_t)CKPT_COUNT);
    word256 adv0 = {0ULL, 0ULL, 0ULL, 0ULL};
    while (w256_lt(adv0, rem_diff) != 0U) {
        if (w256_lt(p3_steps, p3_cap) == 0U) { return 0U; }
        l_cur = EvalStepF_Cold(l_cur);
        p3_steps = w256_add(p3_steps, one256);
        adv0 = w256_add(adv0, one256);
    }
    if (w256_eq(s_cur, l_cur) != 0U) { return 0U; }

    word256 scan = {0ULL, 0ULL, 0ULL, 0ULL};
    while (w256_lt(scan, stride_256) != 0U) {
        if (w256_lt(p3_steps, p3_cap) == 0U) { return 0U; }
        word256 s_nxt = EvalStepF_Cold(s_cur);
        p3_steps = w256_add(p3_steps, one256);
        if (w256_lt(p3_steps, p3_cap) == 0U) { return 0U; }
        word256 l_nxt = EvalStepF_Cold(l_cur);
        p3_steps = w256_add(p3_steps, one256);
        if (w256_eq(s_nxt, l_nxt) != 0U) {
            EncodeMessage271(&g_prep, s_cur, g_Ma);
            EncodeMessage271(&g_prep, l_cur, g_Mb);
            return VerifyCompleteCollision(g_Ma, g_Mb);
        }
        s_cur = s_nxt;
        l_cur = l_nxt;
        scan = w256_add(scan, one256);
    }
    return 0U;
}
```

---

## 5. Elementary Success Probability Proof ($\Pr[\text{success}] \ge 0.3900009 > 0.39$)

### 5.1 Heuristic Assumption (H1) and Separation of Proof Obligations

- **Unconditional Algebraic & Implementation Lemmas:**
  1. `PreprocessM1` deterministically finds $t^* = 792{,}100{,}278 < 2^{30}$ and passes `VerifyOnlineSpecMatch` with probability $1$.
  2. For every $x \in \{0,1\}^{256}$, `EvalStepF(x)` equals the exact 24-round FIPS-202 SHA3-256 digest of the 271-byte message `EncodeMessage271(x)`, and $x \mapsto \mathrm{EncodeMessage271}(x)$ is strictly injective.
  3. Whenever Phase 2 finds two distinct trails (`match_tid1 != match_tid2`) reaching the same DP (`match_dp`) with no tag false match, no Robin Hood seed hit, and both trail lengths $\le 328 \cdot 2^{108}$, Phase 3 (`Step 3a`, `Step 3b` binary search with `hi_c = ceil(short_len / 2^108)`, `Step 3c` dual linear scan) is guaranteed to locate $(s_{\mathrm{cur}}, l_{\mathrm{cur}})$ with $s_{\mathrm{cur}} \neq l_{\mathrm{cur}}$ and $F(s_{\mathrm{cur}}) = F(l_{\mathrm{cur}})$ within $\le 340 \cdot 2^{108}$ calls to `EvalStepF_Cold`, and `VerifyCompleteCollision` returns `1`. Lemma $E_1$ below supplies the unconditional-on-H1 checkpoint bound $L_{\max}=2^{117}$; event $E_8$ bounds the probability that the reduced extraction cap is insufficient.
- **Probability Space and Quantifiers (fixed target, algorithmic coins only):** The only algorithmic randomness is the single starting state $S_0 \xleftarrow{\$}\{0,1\}^{256}$ supplied once by the `independent-uniform-random256` oracle; `RunAttackR24` is a deterministic function of $S_0$, and every trail seed, DP arrival, prefilter hit, bucket/tag and collision event below is a deterministic function of $(F,S_0)$. The target $F(x)=\mathrm{SHA3\text{-}256}_{r24}(\mathrm{EncodeMessage271}(x))$ with $t^*=792{,}100{,}278$ is one fixed public function, **not** a random variable and **not** resampled per trial. Thus the algorithmic probability space is $\Omega=\{0,1\}^{256}$ with uniform measure, the success event is $\mathrm{Succ}=\{S_0:\texttt{RunAttackR24}(S_0)=1\text{ and }\texttt{VerifyCompleteCollision}=1\}\subseteq\Omega$, and the claimed quantity is the fixed-target algorithmic probability $p_F=\Pr_{S_0\xleftarrow{\$}\Omega}[\mathrm{Succ}]$. H1 is a heuristic assertion **about this fixed $F$**: its collision, DP-arrival, prefilter and bucket/tag statistics equal the uniform-random-mapping values used in E0–E8 to the stated precision. The random-mapping ensemble is only the model used to compute those fixed-$F$ numbers; it is not an additional algorithmic coin, and no probability over functions is part of $p_F$. Whether H1 holds for the actual fixed $F$ is heuristic uncertainty, separate from and not included in the algorithmic success probability $p_F\ge0.3900009$.
- **Heuristic Assumption H1 (Score-Critical):** Because 22 full Keccak-f[1600] rounds follow Round 1 inside `EvalStepF`, H1 asserts that the fixed target map $F:\{0,1\}^{256}\to\{0,1\}^{256}$ has the birthday-collision, DP-arrival ($\theta=13/2^{116}$), 28-bit prefilter ($2^{-28}$), and 63-bit bucket/tag uniformity statistics of a uniform random mapping, so that the fixed-target probabilities over $S_0$ in §5.2 take the random-mapping values used below. The random-mapping ensemble is a calculation model for those fixed-$F$ statistics only; the algorithm never samples $F$, and heuristic uncertainty about H1 is not part of the algorithmic success probability. The submitted witness experiment `experiment:s10-d1-3col-r24-prefix14-witness` is designed to test bit-exact parity of `EvalStepF` with full 24-round SHA3-256 and 14-bit prefix birthday collisions over 256 organizer-seeded walks (locally executed under the pinned Docker harness with 256/256 valid distinct pairs and byte-identical 2x replay), while acknowledging that a 14-bit prefix witness cannot prove uniform random-oracle behavior at full 256-bit scale.

### 5.2 Explicit Failure-Event Union Bound

Let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{65} = 9{,}175{,}520{,}781{,}247{,}533{,}841 \cdot 2^{65} \approx 0.994812 \cdot 2^{128}$, $L_{\max} = 2^{117}$, $\theta = 13 / 2^{116}$, $\mathrm{DP\_MAX} = 56{,}320$, $\mathrm{TID\_MAX} = 65{,}535$, $P_{\max} = 4{,}096$, and $H_{\max} = Q_{\mathrm{main}}/2^{28} + Q_{\mathrm{main}}/2^{40} + L_{\max}/2^{28} + 1$.

Because each DP hit sets `trail_reset = 1U` and exits the current `mid` loop early (skipping at most $2^{65}$ unused step slots of that `hi` block), across at most $\mathrm{DP\_MAX} = 56{,}320$ DP hits the guaranteed number of walk steps available prior to the final $L_{\max}$ tail window is at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - L_{\max} - \mathrm{DP\_MAX} \cdot 2^{65}$. The algorithm succeeds unless at least one of the following bad events occurs:

Every probability and expectation in E0–E8 below is over the uniform algorithmic coin $S_0$ alone, with the target $F$ fixed; H1 supplies the random-mapping values of those fixed-target probabilities, and the ensemble is never sampled by the algorithm.

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ steps):** Under H1, the probability that $Q_{\mathrm{eff}}$ evaluations of $F$ contain at least one collision is:
   $$
   \Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1} \left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)}{2N}\right) = 0.3900265123\ldots
   $$
2. **$E_1$ (Any trail truncated before hitting a DP, including the merged colliding trail):** Any non-merging trail fails to hit a DP within $L_{\max} = 2^{117}$ steps with probability $(1 - \theta)^{2^{117}} \le e^{-26} \approx 5.109 \times 10^{-12}$. For the second colliding trail after merging into the first trail, its total length is the sum of two independent geometric segments (prefix before merge + shared suffix to the DP), whose tail probability is $\Pr[\mathrm{Geom}_1(\theta) + \mathrm{Geom}_2(\theta) > 2^{117}] \le (1 + 26)\,e^{-26} = 27\,e^{-26} < 1.38 \times 10^{-10}$. Union-bounding over all $\le \mathrm{TID\_MAX} = 65{,}535$ trails plus the merged colliding trail yields:
   $$
   \Pr[E_1] \le (65{,}535 + 27)\cdot e^{-26} < 3.35 \times 10^{-7}.
   $$
   Under $\neg E_1$, **no trail is ever truncated**, so every colliding pair occurring within $Q_{\mathrm{eff}}$ reaches its shared DP within $Q_{\mathrm{main}}$ outer slots and both trails have length $\le L_{\max}$.
3. **$E_2$ (Same-trail self-loop collision, `match_tid1 == match_tid2`):** For an ordinary non-merging trail let $G$ be its untruncated geometric DP hitting time. Truncation at $L_{\max}$ only reduces pairs, so $\mathbb{E}[\binom{L_j}{2}] \le \mathbb{E}[\binom{G}{2}] = (1-\theta)/\theta^2$. The terminal colliding trail has at most two geometric segments, giving expectation at most $(3-2\theta)/\theta^2 \le 3/\theta^2$. There are at most $\mathrm{TID\_MAX}$ ordinary trails plus this terminal trail; Markov's inequality gives:
   $$
   \Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 2.311461070585533\ldots \times 10^{-5} < 2.312 \times 10^{-5}.
   $$
4. **$E_3$ (Robin Hood seed hit):** At most $\mathrm{TID\_MAX} = 65{,}535$ distinct trail seeds can be struck by at most $Q_{\mathrm{main}}$ steps:
   $$
   \Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} < 2.0 \times 10^{-34}.
   $$
5. **$E_4$ (DP table overflow, `dp_count >= 56,320`, or trail-ID exhaustion `cur_tid >= 65,535`):** In at most $Q_{\mathrm{main}}$ steps, the expected DP count is $\mu_{\mathrm{DP}} \le Q_{\mathrm{main}} \theta = 52{,}971.75$. By the multiplicative Chernoff bound at $(1 + \delta)\mu_{\mathrm{DP}} = 56{,}320$ ($\delta = 0.06321$):
   $$
   \Pr[\mathrm{dp\_count} \ge 56{,}320] \le \exp\!\left(-\frac{\delta^2 \mu_{\mathrm{DP}}}{2 + \delta}\right) < 10^{-44}.
   $$
   Under $\neg E_1$ (0 truncations) and $\mathrm{dp\_count} < 56{,}320$, `cur_tid` never exceeds `56,320 < 65,535`.
6. **$E_5$ (Linear-probing window overflow, $P_{\max} = 4{,}096$ in $65{,}536$ slots):** A probe sequence of length $4{,}096$ requires some contiguous block of $W = 4{,}096$ buckets (out of $65{,}536$ circular starts) to receive $\ge 4{,}096$ of the $n \le 56{,}320$ uniformly distributed DPs ($p = W / 65536 = 1/16$, $\mu = 3{,}520$). By the exact KL Chernoff bound and union bound over all $65{,}536$ blocks:
   $$
   \Pr[E_5] \le 65{,}536 \cdot \exp\!\left(-56{,}320 \cdot D_{\mathrm{KL}}\!\left(\tfrac{4096}{56320} \;\|\; \tfrac{1}{16}\right)\right) < 10^{-15}.
   $$
7. **$E_6$ (63-bit bucket+tag false match among $\le 56{,}320$ DPs):** Each stored DP hashes to a 16-bit bucket plus 47-bit tag (63 independent bits):
   $$
   \Pr[E_6] \le \frac{\binom{56320}{2}}{2^{63}} < 1.72 \times 10^{-10}.
   $$
8. **$E_7$ (Slow-path prefilter cap overflow, `hit_count >= H_MAX`):** Before the first collision, every walk step evaluates a fresh state, so each super-batch triggers `all_nz == 0` independently with probability $p_s = 1 - (1 - 2^{-28})^{2048} \le 2^{-17}$, giving fresh-hit mean $\mu_H \le Q_{\mathrm{main}}/2^{28} = 1.2610739737352489\times10^{30}$. The replayed colliding suffix occupies at most $L_{\max}/2048$ super-batches, with hit mean at most $L_{\max}/2^{28} = 6.189700196426902\times10^{26}$; Chernoff gives suffix hits $\le 6.25\times10^{26}$ except with probability $<10^{-100}$. On that event the fresh-hit allowance is $H_{\max}-6.25\times10^{26} > \mu_H + 3.018\times10^{26}$, whose Chernoff tail is also $<10^{-100}$. Both exponents exceed $2.9\times10^{22}$, hence $\Pr[E_7] < 10^{-99}$.
9. **$E_8$ (Phase 3 effective-cap tail):** `P3_CAP = 340 * 2^108` cold steps suffice whenever both extracted trail lengths are at most $L_c = 328 \cdot 2^{108}$, because Steps 3b/3c need at most $12\cdot2^{108}$ further calls. A colliding trail is bounded by two geometric segments (its pre-merge prefix and the shared DP suffix; the length-biased first-trail tail is dominated by the same bound). With $x=\theta L_c=16.65625$, a union bound over the two extracted trails gives:
   $$\Pr[E_8] \le 2(1+x)e^{-x} = 2.061631308756885\ldots\times10^{-6} < 2.062\times10^{-6}.$$

Combining all bounds, with $E_3+E_4+E_5+E_6 < 1.1\times10^{-9}$:
$$
\Pr_{S_0}[\text{valid collision}\mid F\text{ fixed}] \ge 0.390026512304 - 0.000000334963 - 0.000023114611 - 0.000002061632 - 1.1\times10^{-9} - 10^{-99} > 0.3900009 > 0.39.
$$

---

## 6. Peak Memory Footprint ($< 2^{20} = 1{,}048{,}576\text{ B}$, `memory_log2_bytes = 20`)

The DP table (`g_mem.dp_table[65536]`, 524,288 B, live only in Phase 2) and trail-1 checkpoint array (`g_mem.ckpt1[512]`, 16,384 B, live only in Phase 3) occupy the same `SharedMem` union. Compiling the verbatim C99 source with `clang -std=c99 -Wall -Wextra -Werror -O2 -c` gives exact measured section sizes (`size -m`):

| Component | Exact Bytes | Lifetime |
| --- | ---: | --- |
| Program code (`__TEXT, __text`, 32x-inlined `EvalStepF` + Phase 0/1/2/3) | `462,880` | Phases 0–3 |
| Read-only constants (`KECCAK_RC[24]` + `__const` + `__literal8`) | `200` | Phases 0–3 |
| `g_mem` union (`dp_table[65536]` in Ph. 2 / `ckpt1[512]` in Ph. 3) | `524,288` | Ph. 2 / Ph. 3 |
| `g_ckpt2[512]` (trail-2 checkpoints) | `16,384` | Ph. 2–3 |
| `g_prep` (`PrepResult`), `g_Ma[271]`, `g_Mb[271]`, alignment padding | `879` | Phases 0–3 |
| Object unwind/metadata (`__compact_unwind` + `__eh_frame`) | `328` | Static image |
| Maximum call-frame stack (`RunAttackR24` + `EvalStepF` locals) | `< 8,192` | Phases 0–3 |
| **Total Peak Memory (Online + Offline)** | **`< 1,014,000`** | **$< 1{,}048{,}576 = 2^{20}$ B** |

---

## 7. Complete Gate-Ledger Derivation & Coverage Proof

Every executed operation across Phase 0 (`PreprocessM1`), Phase 1 (`VerifyOnlineSpecMatch` + table init), Phase 2 (hot `lo`/`mid`/`hi` loops, slow path, DP handler, checkpoints, trail resets, loop-exit guards), and Phase 3 (Steps 3a/3b/3c replay/binary-search/scan, `EncodeMessage271`, `HashComplete271`, `VerifyCompleteCollision`, terminal failed guards) is bounded below using `program_enforced_limit` backed by explicit C99 loop/counter checks. All conditional branches are conservatively priced at `old_word_ram_primitive_caps.conditional-branch256 = 1,532`, all pointer/array loads and stores at `pointer_dereference_caps_by_width` (`14,010` load / `28,303` store) plus their bounds-check helper scalar ops, and all non-hot scalar aggregates at `neutral_caps.K = 6,375`. The `keccak-f1600-permutation` cap is the complete standard-permutation charge, including the permutation body's internal `A`/`B` working-array traffic; the pointer/array categories below cover the state, checkpoint, DP, and message arrays outside that body.

### Direct Gate Components
- `[LEDGER:D_F_MAIN]` Hot-path `EvalStepF(x)` direct Boolean gates: `Q_MAIN = HI_MAX * 2^54 * 2048 = 338516967189353560050618889051792474112` calls (program-enforced by `hi < HI_MAX`, `mid < MID_MAX`, `lo != 64`, 32x unroll), `139,007` gates/call (`104,501` XOR1 + `34,506` AND1), total `47056228058090470321956379910422516448886784` gates.
- `[LEDGER:D_OR28]` Hot-path `OrLow28(x)` + `all_nz &= ...` direct Boolean gates: `Q_MAIN = 338516967189353560050618889051792474112` calls, `28` gates/call (`27` OR1 reduction tree + `1` AND1 accumulator), total `9478475081301899681417328893450189275136` gates.
- `[LEDGER:D_F_SLOW]` Slow-path `EvalStepF_Cold(y)` direct Boolean gates: `H_MAX * 2048 = 1262000823143010541074829541377 * 2048 = 2584577685796885588121250900740096` calls (program-enforced by `w256_lt(hit_count, h_max)` and `s < 2048`), `139,007` gates/call, total `359274390369567674947970723959178524672` gates.
- `[LEDGER:D_NDP]` Slow-path `NotDP13_116(y)` direct Boolean gates: `H_MAX * 2048 = 2584577685796885588121250900740096` calls, `115` gates/call (`113` OR1 + `2` AND1), total `297226433866641842633943853585111040` gates.
- `[LEDGER:D_F_P3]` Phase 3 `EvalStepF_Cold` direct Boolean gates: `P3_CAP = 340 * 2^108 = 110336308243865087106273046995927040` calls (program-enforced by `w256_lt(p3_steps, p3_cap)` before every call in Steps 3a, 3b, 3c), `139,007` gates/call, total `15337519200054954163381697443762830049280` gates.

### Operation-Capped Categories
- `[LEDGER:C_P0_KECCAK]` Phase 0 `PreprocessM1` `KeccakP1600_r24` permutations: `program_enforced_limit` `T_PREP_LIMIT = 2^30 = 1073741824` calls at `hash_caps.keccak-f1600-permutation` (`153,600`).
- `[LEDGER:C_P0_MEM_LOADS64]` Phase 0 64-bit loads (`24` `KECCAK_RC` `load_u64_checked` + up to `12` `S1[...]` reads + headroom = `40` per iter + `25` `S1[i]` reads on hit + headroom): `program_enforced_limit` `2^30 * 40 + 64 = 42949673024` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P0_MEM_STORES64]` Phase 0 64-bit stores (`25` `S1[i]=0` + `S1[0]=t` = `26` per iter + `25` `out->S1` `store_u64_checked` + `19` `out->*` field stores on hit + headroom): `program_enforced_limit` `2^30 * 26 + 64 = 27917287488` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P0_SCALAR_K]` Phase 0 `PreprocessM1` non-Keccak/non-memory scalar/bitwise/popcount/bounds-check/control ops plus all Phase 0 non-inline function call/return ops (`PreprocessM1`, `KeccakP1600_r24`, `swar_popcount64`, `load_u64_checked`, `store_u64_checked`; max primitive cap `1,532 <= K`): `program_enforced_limit` `2^30 * 1024 + 512 = 1099511628288` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_INIT_LOADS64]` Phase 1 `VerifyOnlineSpecMatch` struct-pointer dereference loads (`11` `u64` + `1` `u32` `p->*` reads, padded to `16`): `program_enforced_limit` `16` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P1_INIT_STORES]` Phase 1 DP-table zero-init (`65,536` `store_u64_checked`) + initial `g_ckpt2[0]` (`4` `store_u64_checked`): `program_enforced_limit` `65540` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P1_INIT_SCALAR_K]` Phase 1 `VerifyOnlineSpecMatch` + DP-table init loop + checked-store helper scalar & call/return control ops: `program_enforced_limit` `65536 * 24 + 256 = 1573120` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_LO_ADD32]` Phase 2 inner `lo` loop increment `lo = lo + 1U`: `program_enforced_limit` `Q_INNER = HI_MAX * 2^54 * 64 = 10578655224667298751581840282868514816` ops at `integer_caps_by_width[32].add` (`154`).
- `[LEDGER:C_P2_LO_NE32]` Phase 2 inner `lo` loop test `lo != M_INNER`: `program_enforced_limit` `Q_INNER = 10578655224667298751581840282868514816` ops at `integer_caps_by_width[32].not_equal` (`63`).
- `[LEDGER:C_P2_LO_BRANCH]` Phase 2 inner `lo` do-while conditional branch (63 taken + 1 fall-through per `mid`): `program_enforced_limit` `Q_INNER = 10578655224667298751581840282868514816` ops at `old_word_ram_primitive_caps.conditional-branch256` (`1,532`).
- `[LEDGER:C_P2_MID_U64_CMP]` Phase 2 `mid` loop header `mid < MID_MAX` (bodies + at most `HI_MAX` exit checks): `program_enforced_limit` `Q_MID + HI_MAX = 165291487885426552168987035667354385` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P2_MID_U64_ADD]` Phase 2 `mid` loop increment `++mid`: `program_enforced_limit` `Q_MID = 165291487885426542993466254419820544` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P2_MID_U32_EQ]` Phase 2 `mid` loop `found == 0U`, `trail_reset == 0U` (header + exit checks) and `all_nz == 0U` (body): `program_enforced_limit` `3 * Q_MID + 2 * HI_MAX = 495874463656279647331440325754529314` ops at `integer_caps_by_width[32].equal` (`63`).
- `[LEDGER:C_P2_MID_BRANCH]` Phase 2 `mid` loop short-circuit header branches (3 per header/exit) + `if (all_nz == 0U)` branch (1 per body): `program_enforced_limit` `4 * Q_MID + 3 * HI_MAX = 661165951541706199500427361421883699` ops at `old_word_ram_primitive_caps.conditional-branch256` (`1,532`).
- `[LEDGER:C_P2_HI_SCALAR_K]` Phase 2 outer `hi` loop header/exit/checkpoint/truncation scalar ops + `store_w256_checked` helper ops: `program_enforced_limit` `(HI_MAX + 1) * 32 + HI_CKPT_MAX * 64 = 293616664999987843648` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_HI_CKPT_STORES]` Phase 2 `g_ckpt2` checkpoint writes (at most `floor(HI_MAX / 2^43) + 1 = 1043136` events x 4 `store_u64_checked`): `program_enforced_limit` `4172544` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_SLOW_GUARD_K]` Phase 2 slow-path guard `w256_lt(hit_count, h_max)` (up to `H_MAX + 1` checks) + `w256_add(hit_count, one256)` (`<= H_MAX` updates): `program_enforced_limit` `(H_MAX + 1) * 32 = 40384026340576337314394545324096` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_SLOW_LOOP_K]` Phase 2 slow-path `s` loop control (`s < 2048`, `++s`, `NotDP13_116(y) == 0U`, 2 conditional branches) plus mandatory non-inlined `EvalStepF_Cold` call/return (2 ops) and `NotDP13_116` call/return (2 ops) = `9 <= 10` ops per step/exit: `program_enforced_limit` `H_MAX * 2049 * 10 = 25858396866200285986623257302814730` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_DP_PROBE_LOADS]` Phase 2 DP-table linear-probe `load_u64_checked` accesses (`<= DP_MAX + 2 = 56322` DP handler entries x `<= P_MAX = 4096` probes): `program_enforced_limit` `230694912` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P2_DP_STORES]` Phase 2 DP-table inserts (`<= DP_MAX = 56320`) + trail-reset `g_ckpt2[0]` writes (`<= 56322 * 4`): `program_enforced_limit` `281608` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` Phase 2 DP handler bucket/tag/probe/len2-carry/trail-reset/bounds-check scalar ops: `program_enforced_limit` `56322 * (4096 * 24 + 256) = 5551096320` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P3_U64_ADD]` Phase 3 per-step 64-bit additions inside `w256_add` (at most 3 `w256_add` x 7 `u64` adds = 21 per step across `P3_CAP + 32 = 110336308243865087106273046995927072` step/exit cycles): `program_enforced_limit` `2317062473121166829231733986914468512` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P3_U64_CMP]` Phase 3 per-step 64-bit unsigned-order (`<`) comparisons: `w256_lt` executes exactly one `<` per call on every path (each of its three guarded arms returns that arm's single `a.wX < b.wX`, and the fall-through returns `a.w0 < b.w0`), so `2 w256_lt x 1 = 2`; `w256_add` executes five carry `<` comparisons, so `3 w256_add x 5 = 15`; total `2 + 15 = 17` per step across `P3_CAP + 32 = 110336308243865087106273046995927072` step/exit cycles. The up-to-three `!=` tests per `w256_lt` are not counted here; they are charged only in `C_P3_U64_EQ`: `program_enforced_limit` `1875717240145706480806641798930760224` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P3_U64_EQ]` Phase 3 per-step 64-bit equality/inequality checks: the up-to-three `!=` tests per `w256_lt` (`2 x 3`) and the one `== 0ULL` test per `w256_eq` (`2 x 1`) = `8` per step across `P3_CAP + 32`. These are exactly the `!=`/`==` events excluded from `C_P3_U64_CMP`, so the two categories form a non-overlapping coupled partition of the `w256_lt`/`w256_eq` comparison events: `program_enforced_limit` `882690465950920696850184375967416576` ops at `integer_caps_by_width[64].not_equal` (`127`).
- `[LEDGER:C_P3_U32_EQ]` Phase 3 per-step outer `uint32_t` `!= 0U` / `== 0U` predicate tests on `w256_lt` and `w256_eq` return values (at most 4 per step across `P3_CAP + 32`): `program_enforced_limit` `441345232975460348425092187983708288` ops at `integer_caps_by_width[32].equal` (`63`).
- `[LEDGER:C_P3_U64_BIT]` Phase 3 per-step 64-bit XOR/OR ops inside `w256_eq` (2 x 7 = 14) across `P3_CAP + 32`: `program_enforced_limit` `1544708315414111219487822657942979008` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P3_BRANCH]` Phase 3 conditional branches/selects: ordinary replay steps execute at most `w256_lt` (2 x 3) + `w256_add` (2 x 5) + loop/if control (4) = 20, while a checkpoint step adds one `w256_add` (5) and one checkpoint-index branch (1), so at most 26 on each of `<= 512` checkpoint steps. Over `P3_CAP + 32` step/exit cycles the total is at most `20*(P3_CAP+32) + 6*512 <= 25*(P3_CAP+32) = 2758407706096627177656826174898176800`: `program_enforced_limit` `2758407706096627177656826174898176800` ops at `old_word_ram_primitive_caps.conditional-branch256` (`1,532`).
- `[LEDGER:C_P3_COLD_CALL_RET]` Phase 3 mandatory function-call and return control ops for every non-inlined `EvalStepF_Cold` invocation across Steps 3a, 3b, 3c (`2` control ops per call x `P3_CAP = 110336308243865087106273046995927040`): `program_enforced_limit` `220672616487730174212546093991854080` ops at `old_word_ram_primitive_caps.conditional-branch256` (`1,532`).
- `[LEDGER:C_P3_CKPT_STORES]` Phase 3 Step 3a `g_mem.ckpt1` writes (`<= 512` `word256` x 4 `store_u64_checked`): `program_enforced_limit` `2048` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_CKPT_LOADS]` Phase 3 Steps 3b/3c checkpoint reads (`<= 20` `word256` x 4 `load_u64_checked`): `program_enforced_limit` `80` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VERIFY_KECCAK]` Phase 3 `VerifyCompleteCollision` complete 2-block `HashComplete271` calls (2 messages x 2 `KeccakP1600_r24`): `program_enforced_limit` `4` calls at `hash_caps.keccak-f1600-permutation` (`153,600`).
- `[LEDGER:C_P3_VERIFY_LOADS64]` Phase 3 64-bit pointer/array loads (`EncodeMessage271` x2: `32` `p->*` + `34` `S1` + `34` `A0[i]`; `HashComplete271` x2: `68` `st[i]` + `96` `KECCAK_RC` = `264`, padded to `320`): `program_enforced_limit` `320` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VERIFY_STORES64]` Phase 3 64-bit array stores (`EncodeMessage271` x2: `34` `A0[i]`; `HashComplete271` x2: `118` `st[i]` = `152`, padded to `256`): `program_enforced_limit` `256` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_VERIFY_LOADS8]` Phase 3 `VerifyCompleteCollision` byte diff (`2 * 271`) + `HashComplete271` byte loads (`2 * 271`): `program_enforced_limit` `1084` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VERIFY_STORES8]` Phase 3 `EncodeMessage271` byte writes (`2 * 271`): `program_enforced_limit` `542` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P3_VERIFY_SCALAR_K]` Phase 3 outer binary-search, `w256_sub`, seed XOR (`t1.w0 ^= match_tid1`), checkpoint-index increment (`ck1_idx + 1`; the `ck1_idx < CKPT_COUNT` branch is charged in `C_P3_BRANCH`), `t1_found` test, checkpoint checked-access helper scalar & call/return ops (`2,128 * 18 = 38,304`), `EncodeMessage271`, `HashComplete271`, `KeccakP1600_r24`, and `VerifyCompleteCollision` scalar/control/call-return ops: `program_enforced_limit` `65536` ops at `neutral_caps.K` (`6,375`).

### Target Compressions
- `[LEDGER:H_ZERO]` All complete 24-round `KeccakP1600_r24` calls (`2^30` in Phase 0 and `4` in Phase 3) are explicitly charged inside `categories` via `hash_caps.keccak-f1600-permutation = 153,600`, so `target_compressions.count = 0`.
