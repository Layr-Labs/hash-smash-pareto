# Full 24-Round SHA3-256 Ordinary Collision via Clustered 8-Slice 2-Round Linear Structure (`CL5-Z8`), Free $D_0$ Flips, Bitwise $(C_1[0], C_1[2])$ Optimization, and Super-Batched Checkpointed Distinguished Points

## Summary & Headline Claim

- **Target Profile:** `sha3-256-r24-prefix-v1` (standard FIPS-202 24-round SHA3-256, `attack_class: ordinary-collision`, canonical complete-hash denominator $D(24) = 146{,}880$ Boolean gates under `collision-gates-v2`).
- **Core Cryptanalytic & Circuit Contribution (`CL5-Z8`):** We replace the lane-aligned 10-lane CP-kernel construction (`S10-D1[1,3,4]`, `139,007` gates/step) with a **bit-level clustered 8-slice 2-round linear structure (`CL5-Z8`)** over 271-byte FIPS-202 two-block messages:
  1. **256-Bit Bit-Level Extension of `L^5` (`win = 58`):** Starting from the 192-bit 2-round linear structure `L^5` (active columns $x \in \{0, 2\}$ of $B_0$ across all 64 slices; $B_0[1, y] = 0$, $B_0[3, 1] = B_0[3, 4] = 0$; $B_0[4, y] = 1$ via $d_0[x] = \neg S_1[20+x]$), we activate all 7 remaining rate variables $(B_0[1, 0..4][z], B_0[3, 1][z], B_0[3, 4][z])$ on the 8 contiguous slices $Z_{\mathrm{act}} = \{58,59,60,61,62,63,0,1\}$ (`+56` free bits, strictly disjoint from lane 16's padding byte at slices $\{37,\dots,44\}$) and simultaneously release the column parity $C_1[0][z]$ on those exact same 8 slices (`+8` free bits), yielding an **unconditionally injective 256-bit domain** governed by 440 constant-coefficient $\mathbb{F}_2$-linear equations of exact rank 440.
  2. **Closed-Form 513-XOR Round-0 Solver (Zero ANDs, Zero Matrix Inversion):** Solving $C_0[0..4]$ directly expresses $B_0[0, 0..4]$ as linear functions of the remaining variables; substituting into $C_1[0]$ on the 56 frozen slices $Z_{\mathrm{frz}} = \{2,\dots,57\}$ yields the $+3 \bmod 64$ linear recurrence $v_3[(z+9)\bmod 64] \oplus v_3[(z+12)\bmod 64] = \mathrm{rhs}[z]$, which decomposes into 8 acyclic chains seeded by bits `6..13` of $v_3$ and solved in 19 branchless 64-bit word steps (`56` XOR1, `0` AND1).
  3. **Free $D_0$ Flips (`100%` Block Validity & Exact Zeroing of Lane-16 Padding):** At `win = 58`, flipping $d_0[1]$ on $a_z \in \{56,\dots,63\}$ maps the resulting $c_4$ perturbations strictly inside $Z_{\mathrm{act}}$ while **identically zeroing all 8 FIPS-202 padding bits** of lane 16 (`w1_pad = 0`); flipping $d_0[2,3,4]$ on positions whose $c_4$ bit lands in $Z_{\mathrm{act}}$ eliminates 22 unprotected capacity-lane $M_3$ bits outside $Z_{\mathrm{act}}$ (reducing unprotected $M_3$ bits from 200 to 146); and a single free bit of $d_0[0]$ at $a_z = 40$ ($z_4 = 58 \in Z_{\mathrm{act}}$) guarantees even $\theta_0$-invertibility parity on **100% of first-block candidates $M_1$**.
  4. **Deterministic Bitwise $(C_1[0], C_1[2])$ Optimization & Explicit 29-Bit $B_1$ Cancellation:** On the unique first-hit seed $t^* = 799{,}683 < 2^{20}$ satisfying `wt_unp <= 42` (`wt_unp = 42/146`), a deterministic 3-pass bitwise coordinate descent (`OptimizeC1Targets`, zero nonuniform advice) selects compile-time constants `SPEC_C1_0` and `SPEC_C1_2` to minimize exact Round 1–2 gates, while explicit mask-before-XOR expressions capture all 29 single-row $M_3$ cancellations (`SPEC_CANCEL_0/2/3`) in $B_1$ column 2.
  5. **Exact Zero-CSE Gate Count:** Evaluating Rounds 0–2 takes only **`7,471` gates** (`5,524` XOR1 + `1,947` AND1), reducing the complete 24-round step circuit `EvalStepF(x)` to **`137,903` Boolean gates** (`103,700` XOR1 + `34,203` AND1) under pure single-bit $0/1$ constant propagation (zero cross-expression CSE, zero implicit cancellations) — saving **`8,977` gates/step** relative to $D(24) = 146{,}880$ and **`1,104` gates/step** relative to `S10-D1[1,3,4]` (`139,007` gates/step).
- **Algorithm & Resource Bounds:**
  - **Time:** Super-batched ($B = 16$ unrolled, $M_{\mathrm{inner}} = 128$, $2048$ steps/super-batch) serial distinguished-point (DP) search with $\theta = 13 / 2^{116}$, $L_{\max} = 2^{117}$ (512 checkpoints spaced by $2^{108}$), `HI_MAX = 9,175,520,781,247,533,841` ($Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{65}$), and checkpointed binary-search collision extraction (`P3_CAP = 340 * 2^108`, with success-bound effective trail cap `328 * 2^108`). Exact gate-ledger time cost: **`time_log2 = 127.903653656964`** (`-0.010924` bits vs live `#1` at `127.91457763754`).
  - **Memory:** Conservative peak online + offline footprint $< 840{,}000\text{ B} < 2^{20} = 1{,}048{,}576\text{ B}$ (`memory_log2_bytes = 20`), with `B = 16` unrolling halving `.text` vs `B = 32` (`> 208 KiB` safety headroom).
  - **Preprocessing & Advice:** Online deterministic `PreprocessM1` (`t < 2^20`, exact ledger charge `8,441,072,975,872` gates $= 2^{25.7763} < 2^{25.78}$ canonical complete-hash equivalents, fully included inside `totals.absolute_gate_work_bound`) with **`nonuniform_advice_log2_bytes = 0`**.
  - **Success Probability:** Elementary union bound over the single uniform `random256` algorithmic coin $S_0$, for the fixed target $F$, proves $\Pr_{S_0}[\text{valid 271-byte collision}] \ge 0.3900009 > 0.39$ under Heuristic Assumption H1 (heuristic uncertainty about H1 is separate from this algorithmic probability).

---

## 1. Target Semantics & Two-Block 271-Byte FIPS-202 Message Encoding

Under `sha3-256-r24-prefix-v1`, SHA3-256 has rate $r = 1088$ bits (136 bytes = 17 little-endian 64-bit lanes) and capacity $c = 512$ bits (8 lanes, indices `17..24`). Every candidate message $M(x) = M_1 \mathbin{\|} M_2(x)$ has fixed length **271 bytes**:
- **Block 1 ($M_1$, 136 bytes):** Little-endian 64-bit counter $t^*$ in lane 0 (bytes `0..7`) and zeros in lanes `1..16` (bytes `8..135`). Absorbing $M_1$ into the all-zero IV and applying 24-round `Keccak-f[1600]` yields the fixed post-Block-1 state $S_1[0..24] \in (\mathbb{F}_2^{64})^{25}$.
- **Block 2 ($M_2(x)$, 135 bytes):** Standard FIPS-202 SHA3-256 domain separation (`0x06`) plus `pad10*1` places the single padding byte `0x86` in byte 135 (bits `56..63` of rate lane 16). Absorbing $M_2(x)$ into $S_1$ yields the Round 0 input state $A_0[0..24]$:
  - $A_0[i] = S_1[i] \oplus M_2[i]$ for $i \in \{0, \dots, 15\}$ (full 64-bit freedom),
  - $A_0[16] = S_1[16] \oplus (M_2[16]_{0..55} \mathbin{\|} \texttt{0x86})$ (56-bit freedom; top byte fixed to $S_1[16]_{56..63} \oplus \texttt{0x86}$),
  - $A_0[i] = S_1[i]$ for capacity lanes $i \in \{17, \dots, 24\}$ (fixed by $M_1$).

We index the 25 lanes as $A[x, y] = A[5y + x]$ with $x, y \in \{0,1,2,3,4\}$. Capacity lanes are $(2,3),(3,3),(4,3),(0,4),(1,4),(2,4),(3,4),(4,4)$ (indices `17..24`), and the padding-constrained lane is $(1,3)$ (index `16`).

---

## 2. Algebraic Construction & Exact Gate-Count Theorem for `CL5-Z8`

### 2.1 Post-$(\theta_0, \rho, \pi)$ Parameterization and the Clustered 8-Slice Window $Z_{\mathrm{act}}$

Let $B_0 = (\pi \circ \rho \circ \theta_0)(A_0)$, where $B_0[y, (2x+3y)\bmod 5] = \mathrm{rol}_{64}(A_0[x, y] \oplus D_0[x], r_{x,y})$. Mapping the 8 capacity lanes and padding lane 16 through $(\rho, \pi)$ places them in columns 3 and 4 of $B_0$:
- **Column 4 of $B_0$** (all 5 lanes are capacity lanes from row $y=4$ of $A_0$):
  $$
  \begin{aligned}
  B_0[4,0] &= \mathrm{rol}_{64}(S_1[24] \oplus d_0[4], 14), &
  B_0[4,1] &= \mathrm{rol}_{64}(S_1[22] \oplus d_0[2], 61), &
  B_0[4,2] &= \mathrm{rol}_{64}(S_1[20] \oplus d_0[0], 18), \\
  B_0[4,3] &= \mathrm{rol}_{64}(S_1[23] \oplus d_0[3], 56), &
  B_0[4,4] &= \mathrm{rol}_{64}(S_1[21] \oplus d_0[1], 2).
  \end{aligned}
  $$
- **Column 3 of $B_0$:** Three capacity lanes and two rate lanes:
  $$
  \begin{aligned}
  m_{3,0} &= B_0[3,0] = \mathrm{rol}_{64}(S_1[18] \oplus d_0[3], 21), &
  m_{3,2} &= B_0[3,2] = \mathrm{rol}_{64}(S_1[19] \oplus d_0[4], 8), \\
  m_{3,3} &= B_0[3,3] = \mathrm{rol}_{64}(S_1[17] \oplus d_0[2], 15), \\
  B_0[3,1] &= w_1 = \mathrm{rol}_{64}(A_0[16] \oplus d_0[1], 45), &
  B_0[3,4] &= w_4 = \mathrm{rol}_{64}(A_0[15] \oplus d_0[0], 41).
  \end{aligned}
  $$
  Note that lane 16's fixed `0x86` byte (bits `56..63` of $A_0[16]$) rotates by $+45 \bmod 64$ into slices $\mathrm{PAD}_Z = \{37,38,39,40,41,42,43,44\}$ of $B_0[3,1] = w_1$.

Define the contiguous 8-slice active window at `win = 58`:
$$
Z_{\mathrm{act}} = \{58,59,60,61,62,63,0,1\} \quad (\texttt{Z\_ACT\_MASK} = \texttt{0xFC00000000000003}), \qquad
Z_{\mathrm{frz}} = \{2,\dots,57\} \quad (\texttt{Z\_FRZ\_MASK} = \texttt{0x03FFFFFFFFFFFFFC}).
$$
Because $Z_{\mathrm{act}} \cap \mathrm{PAD}_Z = \emptyset$, all 8 slices of $w_1$ in $Z_{\mathrm{act}}$ are unconstrained rate bits. Denote the remaining $B_0$ lanes by $b_{0,y} = B_0[0,y]$, $u_y = B_0[1,y]$, and $v_y = B_0[2,y]$ ($y \in \{0..4\}$). We constrain:
- $u_0, u_1, u_2, u_3, u_4, w_1, w_4$ are **zero on all 56 frozen slices** $Z_{\mathrm{frz}}$ and carry 8 free bits each on $Z_{\mathrm{act}}$ (`7 * 8 = 56` bits).
- $b_{0,0..4}$ and $v_{0..4}$ are active across all 64 slices (`10 * 64 = 640` bits).

Total active variables in $B_0$: $640 + 56 = 696$ bits.

### 2.2 Free $D_0$ Flips (`apply_free_d0_word64`): Zeroing `w1_pad`, Killing 22 $M_3$ Bits, and 100% $\theta_0$-Parity

Start from $d_0[x] = \neg S_1[20+x]$ ($x \in \{0..4\}$), which sets $c_{4,y} = B_0[4,y] = \texttt{0xFFFFFFFFFFFFFFFF}$ for all $y$. Any bit flip $d_0[x][a_z] \leftarrow d_0[x][a_z] \oplus 1$ whose column-4 image $z_4 = (a_z + r_{x,4}) \bmod 64$ lands **inside $Z_{\mathrm{act}}$** leaves $c_{4,y}[z] = 1$ on **every frozen slice** $z \in Z_{\mathrm{frz}}$, preserving 100% linearity of Round-0 $\chi$ on all 56 frozen slices while flipping a paired bit in column 3:
1. **$x = 1$ ($z_4 = (a_z + 2) \bmod 64 \in Z_{\mathrm{act}} \iff a_z \in \{56..63\}$):** Flipping $d_0[1]$ on mask `0xFF00000000000000ULL` wherever $(S_1[16] \oplus (\texttt{0x86} \ll 56) \oplus d_0[1])$ is 1 sets all 8 fixed padding bits of $w_1$ at $\mathrm{PAD}_Z = \{37..44\}$ to **identically zero** (`w1_pad = 0`), eliminating every padding-induced gate in Rounds 0–2!
2. **$x = 2$ ($a_z \in \{61..63, 0..4\}$, mask `0xE00000000000001FULL`):** Zeroes $m_{3,3}$ on all 8 slices $K_3 = \{12..19\} \subset Z_{\mathrm{frz}}$.
3. **$x = 3$ ($a_z \in \{2..9\}$, mask `0x00000000000003FCULL`):** Zeroes $m_{3,0}$ on all 8 slices $K_0 = \{23..30\} \subset Z_{\mathrm{frz}}$.
4. **$x = 4$ ($a_z \in \{44..49\}$, mask `0x0003F00000000000ULL`):** Zeroes $m_{3,2}$ on 6 slices $\{52..57\} \subset Z_{\mathrm{frz}}$ (leaving slices $\{58,59\} \subset Z_{\mathrm{act}}$ untouched).
5. **$x = 0$ ($a_z = 40 \implies z_4 = 58 \in Z_{\mathrm{act}}$, no capacity lane in row 3):** If $\mathrm{popcount}(d_0[0] \oplus d_0[1] \oplus d_0[2] \oplus d_0[3] \oplus d_0[4])$ is odd, flip bit 40 of $d_0[0]$. Now $\mathrm{popcount}(\bigoplus_x d_0[x])$ is **even for 100% of first-block candidates $M_1$**, so $\theta_0$ inversion $C_0[(x-1)\bmod 5] \oplus \mathrm{rol}_{64}(C_0[(x+1)\bmod 5], 1) = d_0[x]$ ALWAYS has an exact solution $C_0^{\mathrm{tgt}}[0..4]$ (obtained by solving the single cyclic $+5 \bmod 64$ recurrence for $C_0[4]$ with seed bit $C_0[4][0] = 0$).

The remaining unprotected $M_3$ bits outside $Z_{\mathrm{act}} \cup K_y$ are masked by `UNP_0 = 0x03FFFFFF807FFFFC` (48 bits), `UNP_2 = 0x000FFFFFFFFFFFFC` (50 bits), and `UNP_3 = 0x03FFFFFFFFF00FFC` (48 bits) — only **146 unprotected bits total**. `PreprocessM1` scans $t = 0, 1, \dots, 2^{20}-1$ and halts at the first block with $\mathrm{wt\_unp}(t) = \mathrm{wt}(m_{3,0} \& \texttt{UNP\_0}) + \mathrm{wt}(m_{3,2} \& \texttt{UNP\_2}) + \mathrm{wt}(m_{3,3} \& \texttt{UNP\_3}) \le 42$, uniquely finding **`t* = 799,683`** (`wt_unp = 42`).

### 2.3 Exact Linear System of Rank 440 and Closed-Form 19-Step Solver

With $d_0$ and $C_0^{\mathrm{tgt}}$ fixed, the 5 Round-0 column-parity equations $\bigoplus_{y=0}^4 A_0[x, y] = C_0^{\mathrm{tgt}}[x]$ (`320` equations) express $b_{0,0..4}$ directly as linear functions of $(u, v, w_1, w_4)$:
$$
\begin{aligned}
b_{0,0} &= \mathrm{ror}_{64}(v_1, 3) \oplus \mathrm{ror}_{64}(u_3, 36) \oplus \mathrm{ror}_{64}(w_4, 41) \oplus K_{b0,0}, \\
b_{0,1} &= \mathrm{rol}_{64}(v_2, 3) \oplus \mathrm{ror}_{64}(u_4, 27) \oplus K_{b0,1}, \\
b_{0,2} &= \mathrm{ror}_{64}(v_3, 9) \oplus \mathrm{ror}_{64}(u_0, 43) \oplus \mathrm{ror}_{64}(w_1, 44) \oplus K_{b0,2}, \\
b_{0,3} &= \mathrm{ror}_{64}(v_4, 12) \oplus \mathrm{rol}_{64}(u_1, 7) \oplus K_{b0,3}, \\
b_{0,4} &= \mathrm{ror}_{64}(v_0, 45) \oplus \mathrm{ror}_{64}(u_2, 8) \oplus K_{b0,4},
\end{aligned}
$$
where $K_{c0}[a_x] = C_0^{\mathrm{tgt}}[a_x] \oplus d_0[a_x] \oplus \bigoplus_{a_y : 5a_y + a_x \ge 17} (S_1[5a_y + a_x] \oplus d_0[a_x])$ and $K_{b0} = (K_{c0}[0], \mathrm{rol}_{64}(K_{c0}[3],28), \mathrm{rol}_{64}(K_{c0}[1],1), \mathrm{rol}_{64}(K_{c0}[4],27), \mathrm{rol}_{64}(K_{c0}[2],62))$.

Now inspect Round-0 $\chi_0$ on columns 2 and 0:
- **Column 2 of $A_1$ (`64` linear equations for $C_1[2] = \texttt{SPEC\_C1\_2}$):** For every row $y$, $A_1[2, y] = v_y \oplus (\neg B_0[3,y] \land c_{4,y})$. Since $B_0[3,0], B_0[3,2], B_0[3,3]$ and all $c_{4,y}$ are constants, and $w_1, w_4$ are linear variables, **all 64 bits of $C_1[2]$ are strictly linear**:
  $$
  C_1[2] = \bigoplus_{y=0}^4 v_y \oplus (w_1 \land c_{4,1}) \oplus (w_4 \land c_{4,4}) \oplus K_{a2,\mathrm{const}} = \texttt{SPEC\_C1\_2},
  $$
  where $K_{a2,\mathrm{const}} = (\neg m_{3,0} \land c_{4,0}) \oplus c_{4,1} \oplus (\neg m_{3,2} \land c_{4,2}) \oplus (\neg m_{3,3} \land c_{4,3}) \oplus c_{4,4}$. Letting $K_{v4} = \texttt{SPEC\_C1\_2} \oplus K_{a2,\mathrm{const}}$ and $w_{14,\mathrm{eff}} = (w_1 \land c_{4,1}) \oplus (w_4 \land c_{4,4})$ solves directly for $v_4$:
  $$
  v_4 = v_0 \oplus v_1 \oplus v_2 \oplus v_3 \oplus w_{14,\mathrm{eff}} \oplus K_{v4}.
  $$
- **Column 0 of $A_1$ on $Z_{\mathrm{frz}}$ (`56` linear equations for $C_1[0]|_{Z_{\mathrm{frz}}} = \texttt{SPEC\_C1\_0}|_{Z_{\mathrm{frz}}}$):** For every $z \in Z_{\mathrm{frz}}$, we have $u_y[z] = 0$, so $A_1[0, y][z] = b_{0,y}[z] \oplus v_y[z]$ (plus $\mathrm{RC}_0[z]$ for $y=0$). Summing over $y \in \{0..4\}$ gives $\bigoplus_y A_1[0,y][z] = \bigoplus_y b_{0,y}[z] \oplus \bigoplus_y v_y[z] \oplus \mathrm{RC}_0[z]$. Since $w_{14,\mathrm{eff}}[z] = 0$ on $Z_{\mathrm{frz}}$, we have $\bigoplus_y v_y[z] = K_{v4}[z]$, hence:
  $$
  \bigoplus_{y=0}^4 b_{0,y}[z] = (\texttt{SPEC\_C1\_0} \oplus K_{v4} \oplus \mathrm{RC}_0)[z] \qquad \forall z \in Z_{\mathrm{frz}}.
  $$
  Substituting the formulas for $b_{0,2}$ and $b_{0,3}$ (with $v_4 = t_0 \oplus v_3 \oplus w_{14,\mathrm{eff}} \oplus K_{v4}$, $t_0 = v_0 \oplus v_1 \oplus v_2$) isolates $v_3$ into the exact $+3 \bmod 64$ two-term recurrence:
  $$
  v_3[(z + 9) \bmod 64] \oplus v_3[(z + 12) \bmod 64] = \mathrm{rhs}[z] \qquad \forall z \in \{2,\dots,57\},
  $$
  where $\mathrm{rhs} = (b_{0,0} \oplus b_{0,1} \oplus b_{0,4} \oplus \mathrm{ror}_{64}(t_0, 12) \oplus \mathrm{ror}_{64}(u_0, 43) \oplus \mathrm{ror}_{64}(w_1, 44) \oplus \mathrm{rol}_{64}(u_1, 7) \oplus \mathrm{ror}_{64}(w_{14,\mathrm{eff}}, 12) \oplus K_{\mathrm{rhs}}) \land \texttt{Z\_FRZ\_MASK}$ and $K_{\mathrm{rhs}} = \texttt{SPEC\_C1\_0} \oplus K_{v4} \oplus \mathrm{RC}_0 \oplus \mathrm{ror}_{64}(K_{v4}, 12) \oplus K_{b0,2} \oplus K_{b0,3}$.

Because $\gcd(3, 64) = 1$, the 64-vertex $+3$ cycle cut at the 8 omitted edges $z \in Z_{\mathrm{act}} = \{58..63,0,1\}$ breaks into **8 disjoint acyclic directed paths** whose 8 roots are bits $\{6,7,8,9,10,11,12,13\}$ of $v_3$ (`0x3FC0ULL`): 3 paths advancing in 3-bit parallel strides through $\{14..63, 0..5\}$ (18 steps of 3 bits + 1 final step of 2 bits = **19 word steps**, `56` XOR1 gates, `0` AND1 gates, `0` OR1 gates because every mask `STEP_MASKS[0..18]` is pairwise disjoint from all previously filled bits of $v_3$!).

**Unconditional Injectivity Theorem:** Given any 256-bit state $x = (w_0, w_1, w_2, w_3) \in (\mathbb{F}_2^{64})^4$, we unpack $v_0 = w_0$, $v_1 = w_1$, $v_2 = w_2$, the 7 bytes `0..6` of $w_3$ rotated by $+58 \bmod 64$ into $(u_0, u_1, u_2, u_3, u_4, w_1, w_4)$ on $Z_{\mathrm{act}}$, and byte `7` of $w_3$ rotated by $+6 \bmod 64$ into the 8 seed bits `6..13` of $v_3$ (`0` gates, pure wiring). From any encoded 271-byte message $M_1 \mathbin{\|} M_2(x)$, computing $A_0[i] = M_2[i] \oplus S_1[i]$ ($i \in \{0..16\}$, with `0x86` in byte 135) and $B_0 = (\pi \circ \rho \circ \theta_0)(A_0)$ uniquely recovers all 256 bits of $x$:
- $w_0 = B_0[2,0]$, $w_1 = B_0[2,1]$, $w_2 = B_0[2,2]$;
- bytes `0..6` of $w_3$ from $\mathrm{ror}_{64}(B_0[1,0..4], 58)$, $\mathrm{ror}_{64}(B_0[3,1], 58)$, $\mathrm{ror}_{64}(B_0[3,4], 58)$;
- byte `7` of $w_3$ from $\mathrm{ror}_{64}(B_0[2,3], 6) \land \texttt{0xFF}$.
Hence $x \mapsto \mathrm{EncodeMessage271}(x)$ is **unconditionally strictly injective** on $\{0,1\}^{256}$!

### 2.4 Explicit 29-Bit Single-Row $M_3$ Cancellation & Deterministic `OptimizeC1Targets`

In Round 1 $\theta_1$, on any frozen slice $z \in Z_{\mathrm{frz}}$ where $(z-1) \in Z_{\mathrm{frz}}$ (so $C_1[3][(z-1)\bmod 64]$ is a compile-time constant) and **exactly one** row $y \in \{0, 2, 3\}$ has $m_{3,y}[z] = 1$:
- Since $u_{y'}[z] = 0$ and $w_1[z] = w_4[z] = 0$, the only variable bit in column 1 of $A_1$ at slice $z$ is $A_1[1,y][z] = \neg v_y[z]$, hence $C_1[1][z] = \neg v_y[z]$.
- Therefore $D_1[2][z] = C_1[1][z] \oplus C_1[3][(z-1)\bmod 64] = \neg v_y[z] \oplus c_{1,3}[(z-1)\bmod 64]$.
- Simultaneously, $A_1[2,y][z] = v_y[z] \oplus (\neg 1 \land 1) = v_y[z]$.
- Hence $A_1[2,y][z] \oplus D_1[2][z] = \neg c_{1,3}[(z-1)\bmod 64]$ — an **exact compile-time constant**!

Defining `SPEC_CANCEL_0/2/3` (12, 7, and 10 bits respectively; 29 bits total at $t^* = 799{,}683$) and `SPEC_CANCEL_VAL = ~rol64((m3_0 ^ m3_2 ^ m3_3) & Z_FRZ_MASK, 1)` makes this exact cancellation explicit in `EvalStepF` via mask-before-XOR, eliminating 29 XORs in $\theta_1$ plus downstream $\chi_1$ ANDs/XORs and Round 2 gates.

Finally, because `SPEC_C1_0` (on $Z_{\mathrm{frz}}$, 56 bits) and `SPEC_C1_2` (all 64 bits) are completely free linear targets, Phase 0 runs a deterministic 3-pass bitwise coordinate descent (`OptimizeC1Targets`, 361 calls to exact bit-parallel `EvalR1R2GateCountBP`) starting from `c0 = ~0ULL, c2 = ~0ULL`, flipping one bit at a time whenever exact Round 1 + Round 2 gate count strictly decreases. At $t^* = 799{,}683$, this deterministically produces `SPEC_C1_0 = 0xfe817d7785b97dc3ULL` and `SPEC_C1_2 = 0xfbe7beffdedfbff9ULL`.

### 2.5 Exact Zero-CSE Boolean Circuit Gate Count of `EvalStepF(x)` (`137,903` Gates)

Using exact mask-before-XOR expressions (so zero dead gates are emitted on masked-out slices), pure single-bit $0/1$ constant propagation (zero cross-expression CSE, zero implicit `a ^ a` or `a & a` cancellations) evaluates `EvalStepF(x)` in **`137,903` exact Boolean gates** (mechanically verified on every run of `experiments/verify_cl5_z8_r24.py`):

| Stage | XOR1 Gates | AND1 Gates | Total Gates | Notes |
| --- | ---: | ---: | ---: | --- |
| `R0_solver` (unpack + $b_0$ + 19-step $v_3$ + $v_4$) | `513` | `0` | `513` | Zero matrix inversion, zero ANDs |
| `R0_chi` + $\iota_0$ | `364` | `96` | `460` | Constant $c_4$, $m_{3,y}$, sparse $u_y, w_1, w_4$ |
| `R1_theta` ($\theta_1 + \rho + \pi$, explicit `SPEC_CANCEL`) | `649` | `0` | `649` | Frozen $C_1[0]|_{Z_{\mathrm{frz}}}$, $C_1[2]$, 29-bit cancel |
| `R1_chi` + $\iota_1$ | `354` | `251` | `605` | Optimized `SPEC_C1_0`, `SPEC_C1_2` |
| `R2_theta` ($\theta_2 + \rho + \pi$) | `2,044` | `0` | `2,044` | Propagated constants from sparse $A_2$ |
| `R2_chi` + $\iota_2$ | `1,600` | `1,600` | `3,200` | Full 25-lane $\chi_2$ |
| **Subtotal Rounds 0–2** | **`5,524`** | **`1,947`** | **`7,471`** | **`-1,104` gates/step vs `#1` (`8,575`)** |
| Rounds 3..22 (20 full Keccak-f rounds) | `96,000` | `32,000` | `128,000` | $20 \times (4{,}800 + 1{,}600)$ |
| Round 23 (top-row 4-lane squeeze) | `2,176` | `256` | `2,432` | $\theta_{23}$ (`1,600` + `320`) + `256` + `256` |
| **Total `EvalStepF(x)` (Exact Zero-CSE)** | **`103,700`** | **`34,203`** | **`137,903`** | **`-8,977` vs $D(24)=146{,}880$** |

---

## 3. Complete Exhibited Freestanding C99 Program

The complete program below uses freestanding C99 (`<stdint.h>` only, plus GCC/Clang `__attribute__((always_inline))` / `__attribute__((noinline))` inlining controls), zero `*`/`/`/`%`, zero variable shifts, zero floating-point, zero compiler builtins, zero heap or I/O, zero nonuniform advice, explicit checked byte-addressed memory helpers for all global/static tables, checkpoints, `KECCAK_RC`, and message buffers, and explicit gate-ledger charges for every local fixed-size array and struct-field access as well.

```c
#include <stdint.h>

#define TARGET_ROUNDS       24U
#define T_PREP_LIMIT        1048576ULL              /* 2^20 deterministic Phase 0 search cap */
#define WT_UNP_LIMIT        42U                     /* Unique hit in [0, 2^20): t* = 799,683 */

/* Super-batched Phase 2 loop parameters (2048 steps per super-batch, 16x unrolled). */
#define HI_MAX              9175520781247533841ULL  /* Q_main = HI_MAX * 2^65 ~= 0.994812 * 2^128 */
#define MID_MAX             18014398509481984ULL    /* 2^54 super-batches per outer block (2^65 steps) */
#define M_INNER             128U                    /* 128 iterations x 16 unrolled steps = 2048 steps */
#define SUPER_STEPS         2048U
#define CKPT_COUNT          512U                    /* L_max = 2^117 = 512 * 2^108 */
#define CKPT_STRIDE_BLOCKS  8796093022208ULL        /* 2^43 outer blocks = 2^108 steps */
#define CKPT_STRIDE_MASK    8796093022207ULL        /* 2^43 - 1 */
#define DP_SLOTS            65536U
#define DP_SLOT_MASK        65535U
#define DP_MAX              56320U
#define TID_MAX             65535U
#define P_MAX               4096U

/* H_MAX = (Q_MAIN >> 28) + (Q_MAIN >> 40) + (L_MAX_STEPS >> 28) + 1
 *       = 1262000823143010541074829541377
 *       = 0x0000000fedbe9d2a * 2^64 + 0x81e154c622000001
 */
#define H_MAX_W0            0x81e154c622000001ULL
#define H_MAX_W1            0x0000000fedbe9d2aULL
#define H_MAX_W2            0ULL
#define H_MAX_W3            0ULL

/* Phase 3 replay cap: 340 * 2^108 total cold-step budget (0x154 << 44 in w1). */
#define P3_CAP_W0           0ULL
#define P3_CAP_W1           0x0015400000000000ULL
#define P3_CAP_W2           0ULL
#define P3_CAP_W3           0ULL

/* CL5-Z8 structural masks (win = 58, Z_act = {58,59,60,61,62,63,0,1}). */
#define Z_ACT_MASK          0xfc00000000000003ULL
#define Z_FRZ_MASK          0x03fffffffffffffcULL
#define UNP_0               0x03ffffff807ffffcULL
#define UNP_2               0x000ffffffffffffcULL
#define UNP_3               0x03fffffffff00ffcULL

/* Compile-time SPEC constants derived from t* = 799,683 (verified online in Phase 1). */
#define SPEC_T_STAR         0x00000000000c33c3ULL
#define SPEC_M3_0           0x2d9819c500225881ULL
#define SPEC_M3_2           0xcc0002022900a900ULL
#define SPEC_M3_3           0xd09ae12822500a02ULL
#define SPEC_C4_0           0xbbffffffffffffffULL
#define SPEC_C4_1           0xebfffffffffffffdULL
#define SPEC_C4_2           0xffffffffffffffffULL
#define SPEC_C4_3           0x83ffffffffffffffULL
#define SPEC_C4_4           0x7bffffffffffffffULL
#define SPEC_C1_0           0xfe817d7785b97dc3ULL
#define SPEC_C1_2           0xfbe7beffdedfbff9ULL
#define SPEC_KB0_0          0x4a7ae26a55ea6ef7ULL
#define SPEC_KB0_1          0x63d24cd607166fcfULL
#define SPEC_KB0_2          0x19dfe3a485f7e442ULL
#define SPEC_KB0_3          0xf3b9a9ec3e114918ULL
#define SPEC_KB0_4          0x19ac730e063460c3ULL
#define SPEC_KV4            0xc91abbef2a52bb87ULL
#define SPEC_KRHS           0x65811d7baaffce34ULL
#define SPEC_CANCEL_0       0x010018c500225080ULL
#define SPEC_CANCEL_2       0x000002020900a100ULL
#define SPEC_CANCEL_3       0x0002e02802500200ULL
#define SPEC_CANCEL_VAL     0xfdfa0a21e91a08ffULL

typedef struct {
    uint64_t w0, w1, w2, w3;
} word256;

typedef struct {
    uint64_t S1[25];
    uint64_t D0[5];
    uint64_t C4[5];
    uint64_t KB0[5];
    uint64_t M3_0, M3_2, M3_3;
    uint64_t C1_0, C1_2;
    uint64_t KV4, KRHS;
    uint64_t CANCEL_0, CANCEL_2, CANCEL_3, CANCEL_VAL;
    uint64_t t_star;
    uint32_t wt_unp;
    uint32_t valid;
} PrepResult;

/* Non-overlapping Phase 2 / Phase 3 static memory (524,288 B exact). */
typedef union {
    uint64_t dp_table[DP_SLOTS];          /* 524,288 B (Phase 2) */
    word256  ckpt1[CKPT_COUNT];           /*  16,384 B (Phase 3) */
} SharedMem;

static SharedMem  g_mem;                  /* 524,288 B */
static word256    g_ckpt2[CKPT_COUNT];    /*  16,384 B */
static PrepResult g_prep;                 /*     424 B */
static uint8_t    g_Ma[271];              /*     271 B */
static uint8_t    g_Mb[271];              /*     271 B */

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

static inline __attribute__((always_inline)) uint64_t rol64(uint64_t x, unsigned r) {
    return (r == 0U) ? x : ((x << r) | (x >> (64U - r)));
}

static inline __attribute__((always_inline)) uint64_t ror64(uint64_t x, unsigned r) {
    return (r == 0U) ? x : ((x >> r) | (x << (64U - r)));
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
    z.w0 = base[idx].w0;
    z.w1 = base[idx].w1;
    z.w2 = base[idx].w2;
    z.w3 = base[idx].w3;
    return z;
}

static void store_w256_checked(word256 *base, uint64_t idx, uint64_t len, word256 val) {
    uint64_t byte_off = idx << 5U;
    uint64_t byte_lim = len << 5U;
    if ((byte_off & 31ULL) != 0ULL || byte_off >= byte_lim) { return; }
    base[idx].w0 = val.w0;
    base[idx].w1 = val.w1;
    base[idx].w2 = val.w2;
    base[idx].w3 = val.w3;
}

/* Explicit 256-bit arithmetic primitives. */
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

/* Complete 24-round Keccak-f[1600] permutation (charged at hash_caps.keccak-f1600-permutation). */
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

/* Phase 0 helper: exact bit-parallel chi gate counter (zero variable shifts). */
static uint32_t chi_bp_step(uint64_t v0, uint64_t c0, uint64_t v1, uint64_t c1,
                            uint64_t v2, uint64_t c2, uint64_t *out_v, uint64_t *out_c) {
    uint64_t nc1    = ~c1;
    uint64_t q_zero = ((~v1) & (~nc1)) | ((~v2) & (~c2));
    uint64_t q_one  = (~v1) & nc1 & (~v2) & c2;
    uint64_t and_m  = v1 & v2;
    uint64_t q_var  = (~q_zero) & (~q_one);
    uint64_t xor_m  = v0 & q_var;
    uint64_t ov     = v0 | q_var;
    *out_v = ov;
    *out_c = (c0 ^ q_one) & (~ov);
    return swar_popcount64(and_m) + swar_popcount64(xor_m);
}

/* Phase 0 helper: exact bit-parallel R1 + R2 gate count for candidate (c0_tgt, c2_tgt). */
static uint32_t EvalR1R2GateCountBP(const uint64_t a1_v[25], const uint64_t a1_c[25],
                                    uint64_t m3_0, uint64_t m3_2, uint64_t m3_3,
                                    uint64_t c0_tgt, uint64_t c2_tgt) {
    uint64_t c1_v[5], c1_c[5], d1_v[5], d1_c[5];
    uint64_t b1_v[25], b1_c[25], a2_v[25], a2_c[25];
    uint64_t c2_v[5], c2_c[5], d2_v[5], d2_c[5], b2_v[25], b2_c[25];
    uint32_t g = 0U;

    /* R1 theta column parities */
    {
        uint64_t v0 = a1_v[0] & Z_ACT_MASK, v1 = a1_v[5] & Z_ACT_MASK, v2 = a1_v[10] & Z_ACT_MASK;
        uint64_t v3 = a1_v[15] & Z_ACT_MASK, v4 = a1_v[20] & Z_ACT_MASK;
        uint64_t oa = v0 | v1 | v2 | v3 | v4;
        c1_v[0] = Z_ACT_MASK;
        c1_c[0] = c0_tgt & Z_FRZ_MASK;
        g += swar_popcount64(v0) + swar_popcount64(v1) + swar_popcount64(v2)
           + swar_popcount64(v3) + swar_popcount64(v4) - swar_popcount64(oa);
    }
    c1_v[2] = 0ULL;
    c1_c[2] = c2_tgt;
    for (uint32_t x = 1U; x < 5U; ++x) {
        if (x == 2U) { continue; }
        uint64_t v0 = a1_v[x], v1 = a1_v[x+5U], v2 = a1_v[x+10U], v3 = a1_v[x+15U], v4 = a1_v[x+20U];
        uint64_t oa = v0 | v1 | v2 | v3 | v4;
        uint64_t cc = a1_c[x] ^ a1_c[x+5U] ^ a1_c[x+10U] ^ a1_c[x+15U] ^ a1_c[x+20U];
        c1_v[x] = oa;
        c1_c[x] = cc & (~oa);
        g += swar_popcount64(v0) + swar_popcount64(v1) + swar_popcount64(v2)
           + swar_popcount64(v3) + swar_popcount64(v4) - swar_popcount64(oa);
    }
    for (uint32_t x = 0U; x < 5U; ++x) {
        uint32_t xm = (x == 0U) ? 4U : (x - 1U);
        uint32_t xp = (x == 4U) ? 0U : (x + 1U);
        uint64_t lv = c1_v[xm], lc = c1_c[xm];
        uint64_t rv = rol64(c1_v[xp], 1U), rc = rol64(c1_c[xp], 1U);
        d1_v[x] = lv | rv;
        d1_c[x] = (lc ^ rc) & (~d1_v[x]);
        g += swar_popcount64(lv & rv);
    }

    uint64_t ok_c  = Z_FRZ_MASK & (~rol64(c1_v[3], 1U));
    uint64_t can0  = ok_c & m3_0 & (~m3_2) & (~m3_3);
    uint64_t can2  = ok_c & m3_2 & (~m3_0) & (~m3_3);
    uint64_t can3  = ok_c & m3_3 & (~m3_0) & (~m3_2);
    uint64_t cval  = ~rol64(c1_c[3], 1U);

#define BP_R1_LANE0(IDX, AX, DST, CM) do { \
        uint64_t av_ = a1_v[(IDX)], ac_ = a1_c[(IDX)]; \
        uint64_t dv_ = d1_v[(AX)],  dc_ = d1_c[(AX)]; \
        uint64_t ncm_ = ~(CM); \
        g += swar_popcount64((av_ & dv_) & ncm_); \
        uint64_t sv_ = (av_ | dv_) & ncm_; \
        uint64_t sc_ = ((ac_ ^ dc_) & (~sv_) & ncm_) | (cval & (CM)); \
        b1_v[(DST)] = sv_; \
        b1_c[(DST)] = sc_; \
    } while (0)
#define BP_R1_LANE(IDX, AX, DST, ROT, CM) do { \
        uint64_t av_ = a1_v[(IDX)], ac_ = a1_c[(IDX)]; \
        uint64_t dv_ = d1_v[(AX)],  dc_ = d1_c[(AX)]; \
        uint64_t ncm_ = ~(CM); \
        g += swar_popcount64((av_ & dv_) & ncm_); \
        uint64_t sv_ = (av_ | dv_) & ncm_; \
        uint64_t sc_ = ((ac_ ^ dc_) & (~sv_) & ncm_) | (cval & (CM)); \
        b1_v[(DST)] = rol64(sv_, (ROT)); \
        b1_c[(DST)] = rol64(sc_, (ROT)); \
    } while (0)

    BP_R1_LANE0(0, 0, 0,       0ULL); BP_R1_LANE(1,  1, 10, 1U,  0ULL);
    BP_R1_LANE(2,  2, 20, 62U, can0); BP_R1_LANE(3,  3, 5,  28U, 0ULL);
    BP_R1_LANE(4,  4, 15, 27U, 0ULL); BP_R1_LANE(5,  0, 16, 36U, 0ULL);
    BP_R1_LANE(6,  1, 1,  44U, 0ULL); BP_R1_LANE(7,  2, 11, 6U,  0ULL);
    BP_R1_LANE(8,  3, 21, 55U, 0ULL); BP_R1_LANE(9,  4, 6,  20U, 0ULL);
    BP_R1_LANE(10, 0, 7,  3U,  0ULL); BP_R1_LANE(11, 1, 17, 10U, 0ULL);
    BP_R1_LANE(12, 2, 2,  43U, can2); BP_R1_LANE(13, 3, 12, 25U, 0ULL);
    BP_R1_LANE(14, 4, 22, 39U, 0ULL); BP_R1_LANE(15, 0, 23, 41U, 0ULL);
    BP_R1_LANE(16, 1, 8,  45U, 0ULL); BP_R1_LANE(17, 2, 18, 15U, can3);
    BP_R1_LANE(18, 3, 3,  21U, 0ULL); BP_R1_LANE(19, 4, 13, 8U,  0ULL);
    BP_R1_LANE(20, 0, 14, 18U, 0ULL); BP_R1_LANE(21, 1, 24, 2U,  0ULL);
    BP_R1_LANE(22, 2, 9,  61U, 0ULL); BP_R1_LANE(23, 3, 19, 56U, 0ULL);
    BP_R1_LANE(24, 4, 4,  14U, 0ULL);
#undef BP_R1_LANE0
#undef BP_R1_LANE

    for (uint32_t y = 0U; y < 25U; y += 5U) {
        g += chi_bp_step(b1_v[y+0U], b1_c[y+0U], b1_v[y+1U], b1_c[y+1U], b1_v[y+2U], b1_c[y+2U], &a2_v[y+0U], &a2_c[y+0U]);
        g += chi_bp_step(b1_v[y+1U], b1_c[y+1U], b1_v[y+2U], b1_c[y+2U], b1_v[y+3U], b1_c[y+3U], &a2_v[y+1U], &a2_c[y+1U]);
        g += chi_bp_step(b1_v[y+2U], b1_c[y+2U], b1_v[y+3U], b1_c[y+3U], b1_v[y+4U], b1_c[y+4U], &a2_v[y+2U], &a2_c[y+2U]);
        g += chi_bp_step(b1_v[y+3U], b1_c[y+3U], b1_v[y+4U], b1_c[y+4U], b1_v[y+0U], b1_c[y+0U], &a2_v[y+3U], &a2_c[y+3U]);
        g += chi_bp_step(b1_v[y+4U], b1_c[y+4U], b1_v[y+0U], b1_c[y+0U], b1_v[y+1U], b1_c[y+1U], &a2_v[y+4U], &a2_c[y+4U]);
    }
    a2_c[0] ^= (0x0000000000008082ULL & (~a2_v[0]));

    /* R2 theta + chi */
    for (uint32_t x = 0U; x < 5U; ++x) {
        uint64_t v0 = a2_v[x], v1 = a2_v[x+5U], v2 = a2_v[x+10U], v3 = a2_v[x+15U], v4 = a2_v[x+20U];
        uint64_t oa = v0 | v1 | v2 | v3 | v4;
        uint64_t cc = a2_c[x] ^ a2_c[x+5U] ^ a2_c[x+10U] ^ a2_c[x+15U] ^ a2_c[x+20U];
        c2_v[x] = oa;
        c2_c[x] = cc & (~oa);
        g += swar_popcount64(v0) + swar_popcount64(v1) + swar_popcount64(v2)
           + swar_popcount64(v3) + swar_popcount64(v4) - swar_popcount64(oa);
    }
    for (uint32_t x = 0U; x < 5U; ++x) {
        uint32_t xm = (x == 0U) ? 4U : (x - 1U);
        uint32_t xp = (x == 4U) ? 0U : (x + 1U);
        uint64_t lv = c2_v[xm], lc = c2_c[xm];
        uint64_t rv = rol64(c2_v[xp], 1U), rc = rol64(c2_c[xp], 1U);
        d2_v[x] = lv | rv;
        d2_c[x] = (lc ^ rc) & (~d2_v[x]);
        g += swar_popcount64(lv & rv);
    }

#define BP_R2_LANE0(IDX, AX, DST) do { \
        uint64_t av_ = a2_v[(IDX)], ac_ = a2_c[(IDX)]; \
        uint64_t dv_ = d2_v[(AX)],  dc_ = d2_c[(AX)]; \
        g += swar_popcount64(av_ & dv_); \
        uint64_t sv_ = av_ | dv_; \
        uint64_t sc_ = (ac_ ^ dc_) & (~sv_); \
        b2_v[(DST)] = sv_; \
        b2_c[(DST)] = sc_; \
    } while (0)
#define BP_R2_LANE(IDX, AX, DST, ROT) do { \
        uint64_t av_ = a2_v[(IDX)], ac_ = a2_c[(IDX)]; \
        uint64_t dv_ = d2_v[(AX)],  dc_ = d2_c[(AX)]; \
        g += swar_popcount64(av_ & dv_); \
        uint64_t sv_ = av_ | dv_; \
        uint64_t sc_ = (ac_ ^ dc_) & (~sv_); \
        b2_v[(DST)] = rol64(sv_, (ROT)); \
        b2_c[(DST)] = rol64(sc_, (ROT)); \
    } while (0)

    BP_R2_LANE0(0, 0, 0);       BP_R2_LANE(1,  1, 10, 1U);
    BP_R2_LANE(2,  2, 20, 62U); BP_R2_LANE(3,  3, 5,  28U);
    BP_R2_LANE(4,  4, 15, 27U); BP_R2_LANE(5,  0, 16, 36U);
    BP_R2_LANE(6,  1, 1,  44U); BP_R2_LANE(7,  2, 11, 6U);
    BP_R2_LANE(8,  3, 21, 55U); BP_R2_LANE(9,  4, 6,  20U);
    BP_R2_LANE(10, 0, 7,  3U);  BP_R2_LANE(11, 1, 17, 10U);
    BP_R2_LANE(12, 2, 2,  43U); BP_R2_LANE(13, 3, 12, 25U);
    BP_R2_LANE(14, 4, 22, 39U); BP_R2_LANE(15, 0, 23, 41U);
    BP_R2_LANE(16, 1, 8,  45U); BP_R2_LANE(17, 2, 18, 15U);
    BP_R2_LANE(18, 3, 3,  21U); BP_R2_LANE(19, 4, 13, 8U);
    BP_R2_LANE(20, 0, 14, 18U); BP_R2_LANE(21, 1, 24, 2U);
    BP_R2_LANE(22, 2, 9,  61U); BP_R2_LANE(23, 3, 19, 56U);
    BP_R2_LANE(24, 4, 4,  14U);
#undef BP_R2_LANE0
#undef BP_R2_LANE

    for (uint32_t y = 0U; y < 25U; y += 5U) {
        uint64_t tv, tc;
        g += chi_bp_step(b2_v[y+0U], b2_c[y+0U], b2_v[y+1U], b2_c[y+1U], b2_v[y+2U], b2_c[y+2U], &tv, &tc);
        g += chi_bp_step(b2_v[y+1U], b2_c[y+1U], b2_v[y+2U], b2_c[y+2U], b2_v[y+3U], b2_c[y+3U], &tv, &tc);
        g += chi_bp_step(b2_v[y+2U], b2_c[y+2U], b2_v[y+3U], b2_c[y+3U], b2_v[y+4U], b2_c[y+4U], &tv, &tc);
        g += chi_bp_step(b2_v[y+3U], b2_c[y+3U], b2_v[y+4U], b2_c[y+4U], b2_v[y+0U], b2_c[y+0U], &tv, &tc);
        g += chi_bp_step(b2_v[y+4U], b2_c[y+4U], b2_v[y+0U], b2_c[y+0U], b2_v[y+1U], b2_c[y+1U], &tv, &tc);
    }
    return g;
}

/* Phase 0 helper: deterministic 3-pass bitwise coordinate descent for (C1_0, C1_2). */
static void OptimizeC1Targets(uint64_t m3_0, uint64_t m3_2, uint64_t m3_3,
                              const uint64_t c4_m[5], uint64_t *out_c0, uint64_t *out_c2) {
    uint64_t b3_v[5] = {0ULL, Z_ACT_MASK, 0ULL, 0ULL, Z_ACT_MASK};
    uint64_t b3_c[5] = {m3_0, 0ULL, m3_2, m3_3, 0ULL};
    uint64_t a1_v[25], a1_c[25];
    for (uint32_t row = 0U; row < 5U; ++row) {
        uint32_t y = (row << 2U) + row;
        uint64_t bv[5] = {~0ULL, Z_ACT_MASK, ~0ULL, b3_v[row], 0ULL};
        uint64_t bc[5] = {0ULL, 0ULL, 0ULL, b3_c[row], c4_m[row]};
        (void)chi_bp_step(bv[0], bc[0], bv[1], bc[1], bv[2], bc[2], &a1_v[y+0U], &a1_c[y+0U]);
        (void)chi_bp_step(bv[1], bc[1], bv[2], bc[2], bv[3], bc[3], &a1_v[y+1U], &a1_c[y+1U]);
        (void)chi_bp_step(bv[2], bc[2], bv[3], bc[3], bv[4], bc[4], &a1_v[y+2U], &a1_c[y+2U]);
        (void)chi_bp_step(bv[3], bc[3], bv[4], bc[4], bv[0], bc[0], &a1_v[y+3U], &a1_c[y+3U]);
        (void)chi_bp_step(bv[4], bc[4], bv[0], bc[0], bv[1], bc[1], &a1_v[y+4U], &a1_c[y+4U]);
    }
    a1_c[0] ^= (0x0000000000000001ULL & (~a1_v[0]));

    uint64_t c0 = ~0ULL;
    uint64_t c2 = ~0ULL;
    uint32_t best_g = EvalR1R2GateCountBP(a1_v, a1_c, m3_0, m3_2, m3_3, c0, c2);
    for (uint32_t pass = 0U; pass < 3U; ++pass) {
        uint64_t bit_m = 1ULL;
        for (uint32_t z = 0U; z < 64U; ++z) {
            if ((Z_ACT_MASK & bit_m) == 0ULL) {
                uint32_t g = EvalR1R2GateCountBP(a1_v, a1_c, m3_0, m3_2, m3_3, c0 ^ bit_m, c2);
                if (g < best_g) { best_g = g; c0 ^= bit_m; }
            }
            {
                uint32_t g = EvalR1R2GateCountBP(a1_v, a1_c, m3_0, m3_2, m3_3, c0, c2 ^ bit_m);
                if (g < best_g) { best_g = g; c2 ^= bit_m; }
            }
            bit_m = rol64(bit_m, 1U);
        }
    }
    *out_c0 = c0;
    *out_c2 = c2;
}

/* Phase 0: Deterministic online preprocessing (0 B nonuniform advice). */
static uint32_t PreprocessM1(PrepResult *out, uint64_t t_start, uint64_t t_limit) {
    out->valid = 0U;
    for (uint64_t t = t_start; t < t_limit; ++t) {
        uint64_t S1[25];
        for (uint32_t i = 0U; i < 25U; ++i) { S1[i] = 0ULL; }
        S1[0] = t;
        KeccakP1600_r24(S1);

        uint64_t d2 = ~S1[22];
        uint64_t d3 = ~S1[23];
        uint64_t d4 = ~S1[24];
        uint64_t m0_u = rol64(S1[18] ^ d3, 21U) & UNP_0;
        uint64_t m2_u = rol64(S1[19] ^ d4, 8U)  & UNP_2;
        uint64_t m3_u = rol64(S1[17] ^ d2, 15U) & UNP_3;
        uint32_t wt = swar_popcount64(m0_u) + swar_popcount64(m2_u) + swar_popcount64(m3_u);
        if (wt > WT_UNP_LIMIT) { continue; }

        /* Free D0 flips (6-line exact word64 form; zero variable shifts). */
        uint64_t D0[5];
        D0[0] = ~S1[20];
        D0[1] = ~S1[21];
        D0[2] = d2;
        D0[3] = d3;
        D0[4] = d4;
        D0[1] ^= (S1[16] ^ 0x8600000000000000ULL ^ D0[1]) & 0xFF00000000000000ULL;
        D0[2] ^= (S1[17] ^ D0[2]) & 0xE00000000000001FULL;
        D0[3] ^= (S1[18] ^ D0[3]) & 0x00000000000003FCULL;
        D0[4] ^= (S1[19] ^ D0[4]) & 0x0003F00000000000ULL;
        if ((swar_popcount64(D0[0] ^ D0[1] ^ D0[2] ^ D0[3] ^ D0[4]) & 1U) != 0U) {
            D0[0] ^= (1ULL << 40U);
        }

        /* Constant-shift exact theta_0 inversion for C0_tgt[0..4]. */
        uint64_t rhs_t = D0[0] ^ rol64(D0[2], 1U) ^ rol64(D0[4], 2U)
                       ^ rol64(D0[1], 3U) ^ rol64(D0[3], 4U);
        uint64_t c4 = 0ULL;
        uint64_t pos_m = 1ULL;
        for (uint32_t k = 0U; k < 63U; ++k) {
            uint64_t nxt_m = rol64(pos_m, 5U);
            uint32_t cur_b = ((c4 & pos_m) != 0ULL) ? 1U : 0U;
            uint32_t rhs_b = ((rhs_t & nxt_m) != 0ULL) ? 1U : 0U;
            if ((cur_b ^ rhs_b) != 0U) { c4 |= nxt_m; }
            pos_m = nxt_m;
        }
        uint64_t c1 = ror64(D0[0] ^ c4, 1U);
        uint64_t c3 = ror64(D0[2] ^ c1, 1U);
        uint64_t c0 = ror64(D0[4] ^ c3, 1U);
        uint64_t c2 = ror64(D0[1] ^ c0, 1U);

        uint64_t K_c0[5];
        K_c0[0] = c0 ^ D0[0] ^ (S1[20] ^ D0[0]);
        K_c0[1] = c1 ^ D0[1] ^ (S1[21] ^ D0[1]);
        K_c0[2] = c2 ^ D0[2] ^ (S1[17] ^ D0[2]) ^ (S1[22] ^ D0[2]);
        K_c0[3] = c3 ^ D0[3] ^ (S1[18] ^ D0[3]) ^ (S1[23] ^ D0[3]);
        K_c0[4] = c4 ^ D0[4] ^ (S1[19] ^ D0[4]) ^ (S1[24] ^ D0[4]);

        uint64_t C4[5];
        C4[0] = rol64(S1[24] ^ D0[4], 14U);
        C4[1] = rol64(S1[22] ^ D0[2], 61U);
        C4[2] = rol64(S1[20] ^ D0[0], 18U);
        C4[3] = rol64(S1[23] ^ D0[3], 56U);
        C4[4] = rol64(S1[21] ^ D0[1], 2U);

        uint64_t M3_0 = rol64(S1[18] ^ D0[3], 21U);
        uint64_t M3_2 = rol64(S1[19] ^ D0[4], 8U);
        uint64_t M3_3 = rol64(S1[17] ^ D0[2], 15U);

        uint64_t C1_0 = 0ULL, C1_2 = 0ULL;
        OptimizeC1Targets(M3_0, M3_2, M3_3, C4, &C1_0, &C1_2);

        uint64_t K_a2 = ((~M3_0) & C4[0]) ^ C4[1] ^ ((~M3_2) & C4[2]) ^ ((~M3_3) & C4[3]) ^ C4[4];
        uint64_t KV4  = C1_2 ^ K_a2;
        uint64_t K_b0s = C1_0 ^ KV4 ^ 0x0000000000000001ULL;
        uint64_t KB0[5];
        KB0[0] = K_c0[0];
        KB0[1] = rol64(K_c0[3], 28U);
        KB0[2] = rol64(K_c0[1], 1U);
        KB0[3] = rol64(K_c0[4], 27U);
        KB0[4] = rol64(K_c0[2], 62U);
        uint64_t KRHS = K_b0s ^ ror64(KV4, 12U) ^ KB0[2] ^ KB0[3];

        uint64_t ok_c = Z_FRZ_MASK & (~rol64(Z_ACT_MASK, 1U));
        uint64_t CAN0 = ok_c & M3_0 & (~M3_2) & (~M3_3);
        uint64_t CAN2 = ok_c & M3_2 & (~M3_0) & (~M3_3);
        uint64_t CAN3 = ok_c & M3_3 & (~M3_0) & (~M3_2);
        uint64_t CVAL = ~rol64((M3_0 ^ M3_2 ^ M3_3) & Z_FRZ_MASK, 1U);

        for (uint32_t i = 0U; i < 25U; ++i) {
            store_u64_checked(out->S1, (uint64_t)i, 25ULL, S1[i]);
        }
        for (uint32_t x = 0U; x < 5U; ++x) {
            store_u64_checked(out->D0,  (uint64_t)x, 5ULL, D0[x]);
            store_u64_checked(out->C4,  (uint64_t)x, 5ULL, C4[x]);
            store_u64_checked(out->KB0, (uint64_t)x, 5ULL, KB0[x]);
        }
        out->M3_0 = M3_0; out->M3_2 = M3_2; out->M3_3 = M3_3;
        out->C1_0 = C1_0; out->C1_2 = C1_2;
        out->KV4 = KV4;   out->KRHS = KRHS;
        out->CANCEL_0 = CAN0; out->CANCEL_2 = CAN2; out->CANCEL_3 = CAN3;
        out->CANCEL_VAL = CVAL;
        out->t_star = t;
        out->wt_unp = wt;
        out->valid = 1U;
        return 1U;
    }
    return 0U;
}

/* Phase 1: Online verification that Phase 0 derived all 22 compile-time SPEC_* constants. */
static uint32_t VerifyOnlineSpecMatch(const PrepResult *p) {
    if (p->valid == 0U) return 0U;
    if (p->t_star != SPEC_T_STAR) return 0U;
    if (p->M3_0 != SPEC_M3_0 || p->M3_2 != SPEC_M3_2 || p->M3_3 != SPEC_M3_3) return 0U;
    if (p->C4[0] != SPEC_C4_0 || p->C4[1] != SPEC_C4_1 || p->C4[2] != SPEC_C4_2 ||
        p->C4[3] != SPEC_C4_3 || p->C4[4] != SPEC_C4_4) return 0U;
    if (p->C1_0 != SPEC_C1_0 || p->C1_2 != SPEC_C1_2) return 0U;
    if (p->KB0[0] != SPEC_KB0_0 || p->KB0[1] != SPEC_KB0_1 || p->KB0[2] != SPEC_KB0_2 ||
        p->KB0[3] != SPEC_KB0_3 || p->KB0[4] != SPEC_KB0_4) return 0U;
    if (p->KV4 != SPEC_KV4 || p->KRHS != SPEC_KRHS) return 0U;
    if (p->CANCEL_0 != SPEC_CANCEL_0 || p->CANCEL_2 != SPEC_CANCEL_2 ||
        p->CANCEL_3 != SPEC_CANCEL_3 || p->CANCEL_VAL != SPEC_CANCEL_VAL) return 0U;
    return 1U;
}

/* Standard Keccak-f round macro for Rounds 2..22 (exact 4,800 XOR1 + 1,600 AND1 when full). */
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
    uint64_t b0  = (A)[0] ^ D0;              uint64_t b10 = rol64((A)[1]  ^ D1, 1U);  \
    uint64_t b20 = rol64((A)[2]  ^ D2, 62U); uint64_t b5  = rol64((A)[3]  ^ D3, 28U); \
    uint64_t b15 = rol64((A)[4]  ^ D4, 27U); uint64_t b16 = rol64((A)[5]  ^ D0, 36U); \
    uint64_t b1  = rol64((A)[6]  ^ D1, 44U); uint64_t b11 = rol64((A)[7]  ^ D2, 6U);  \
    uint64_t b21 = rol64((A)[8]  ^ D3, 55U); uint64_t b6  = rol64((A)[9]  ^ D4, 20U); \
    uint64_t b7  = rol64((A)[10] ^ D0, 3U);  uint64_t b17 = rol64((A)[11] ^ D1, 10U); \
    uint64_t b2  = rol64((A)[12] ^ D2, 43U); uint64_t b12 = rol64((A)[13] ^ D3, 25U); \
    uint64_t b22 = rol64((A)[14] ^ D4, 39U); uint64_t b23 = rol64((A)[15] ^ D0, 41U); \
    uint64_t b8  = rol64((A)[16] ^ D1, 45U); uint64_t b18 = rol64((A)[17] ^ D2, 15U); \
    uint64_t b3  = rol64((A)[18] ^ D3, 21U); uint64_t b13 = rol64((A)[19] ^ D4, 8U);  \
    uint64_t b14 = rol64((A)[20] ^ D0, 18U); uint64_t b24 = rol64((A)[21] ^ D1, 2U);  \
    uint64_t b9  = rol64((A)[22] ^ D2, 61U); uint64_t b19 = rol64((A)[23] ^ D3, 56U); \
    uint64_t b4  = rol64((A)[24] ^ D4, 14U); \
    (A)[0]  = b0  ^ ((~b1)  & b2)  ^ (RC_VAL); \
    (A)[1]  = b1  ^ ((~b2)  & b3);  (A)[2]  = b2  ^ ((~b3)  & b4); \
    (A)[3]  = b3  ^ ((~b4)  & b0);  (A)[4]  = b4  ^ ((~b0)  & b1); \
    (A)[5]  = b5  ^ ((~b6)  & b7);  (A)[6]  = b6  ^ ((~b7)  & b8); \
    (A)[7]  = b7  ^ ((~b8)  & b9);  (A)[8]  = b8  ^ ((~b9)  & b5); \
    (A)[9]  = b9  ^ ((~b5)  & b6);  (A)[10] = b10 ^ ((~b11) & b12); \
    (A)[11] = b11 ^ ((~b12) & b13); (A)[12] = b12 ^ ((~b13) & b14); \
    (A)[13] = b13 ^ ((~b14) & b10); (A)[14] = b14 ^ ((~b10) & b11); \
    (A)[15] = b15 ^ ((~b16) & b17); (A)[16] = b16 ^ ((~b17) & b18); \
    (A)[17] = b17 ^ ((~b18) & b19); (A)[18] = b18 ^ ((~b19) & b15); \
    (A)[19] = b19 ^ ((~b15) & b16); (A)[20] = b20 ^ ((~b21) & b22); \
    (A)[21] = b21 ^ ((~b22) & b23); (A)[22] = b22 ^ ((~b23) & b24); \
    (A)[23] = b23 ^ ((~b24) & b20); (A)[24] = b24 ^ ((~b20) & b21); \
} while (0)

#define V3_CHAIN_STEP(v3, rhs12, M) do { \
    (v3) |= (rol64((v3), 3U) & (M)) ^ ((rhs12) & (M)); \
} while (0)

/* Complete straight-line 24-round CL5-Z8 step map EvalStepF(x).
 * Exact zero-CSE Boolean circuit cost: 103,700 XOR1 + 34,203 AND1 = 137,903 gates.
 */
static inline __attribute__((always_inline)) word256 EvalStepF(word256 x) {
    /* Pure wiring unpack of 256-bit state x (0 gates). */
    uint64_t v0  = x.w0;
    uint64_t v1  = x.w1;
    uint64_t v2  = x.w2;
    uint64_t u0  = rol64(x.w3 & 0xFFULL, 58U);
    uint64_t u1  = rol64((x.w3 >> 8U)  & 0xFFULL, 58U);
    uint64_t u2  = rol64((x.w3 >> 16U) & 0xFFULL, 58U);
    uint64_t u3  = rol64((x.w3 >> 24U) & 0xFFULL, 58U);
    uint64_t u4  = rol64((x.w3 >> 32U) & 0xFFULL, 58U);
    uint64_t w1v = rol64((x.w3 >> 40U) & 0xFFULL, 58U);
    uint64_t w4v = rol64((x.w3 >> 48U) & 0xFFULL, 58U);
    uint64_t v3  = rol64((x.w3 >> 56U) & 0xFFULL, 6U);

    /* R0_solver: 513 XOR1 + 0 AND1 (mask-before-XOR prevents dead gates). */
    uint64_t t0      = (v0 ^ v1) ^ v2;
    uint64_t w14_eff = (w1v & SPEC_C4_1) ^ (w4v & SPEC_C4_4);
    uint64_t r_u0 = ror64(u0, 43U);
    uint64_t r_u1 = rol64(u1, 7U);
    uint64_t r_u2 = ror64(u2, 8U);
    uint64_t r_u3 = ror64(u3, 36U);
    uint64_t r_u4 = ror64(u4, 27U);
    uint64_t r_w1 = ror64(w1v, 44U);
    uint64_t r_w4 = ror64(w4v, 41U);

    uint64_t b0_0 = ((ror64(v1, 3U) ^ r_u3) ^ r_w4) ^ SPEC_KB0_0;
    uint64_t b0_1 = (rol64(v2, 3U) ^ r_u4) ^ SPEC_KB0_1;
    uint64_t b0_4 = (ror64(v0, 45U) ^ r_u2) ^ SPEC_KB0_4;

    uint64_t rhs = (((b0_0 & Z_FRZ_MASK) ^ (b0_1 & Z_FRZ_MASK))
                 ^  ((b0_4 & Z_FRZ_MASK) ^ (ror64(t0, 12U) & Z_FRZ_MASK)))
                 ^ (((r_u0 & Z_FRZ_MASK) ^ (r_w1 & Z_FRZ_MASK))
                 ^  ((r_u1 & Z_FRZ_MASK) ^ ((ror64(w14_eff, 12U) & Z_FRZ_MASK)
                                         ^ (SPEC_KRHS & Z_FRZ_MASK))));
    uint64_t rhs_r12 = rol64(rhs, 12U);

    V3_CHAIN_STEP(v3, rhs_r12, 0x000000000001c000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x00000000000e0000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0000000000700000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0000000003800000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x000000001c000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x00000000e0000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0000000700000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0000003800000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x000001c000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x00000e0000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0000700000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0003800000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x001c000000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x00e0000000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0700000000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x3800000000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0xc000000000000001ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x000000000000000eULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0000000000000030ULL);

    uint64_t v4   = ((t0 ^ v3) ^ w14_eff) ^ SPEC_KV4;
    uint64_t b0_2 = ((ror64(v3, 9U) ^ r_u0) ^ r_w1) ^ SPEC_KB0_2;
    uint64_t b0_3 = (ror64(v4, 12U) ^ r_u1) ^ SPEC_KB0_3;

    /* R0_chi + iota_0: 364 XOR1 + 96 AND1 (compile-time constant folding on M3/C4/sparse u,w). */
    uint64_t A[25];
    A[0]  = b0_0 ^ ((~u0) & v0) ^ 0x0000000000000001ULL;
    A[1]  = u0   ^ ((~v0) & SPEC_M3_0);
    A[2]  = v0   ^ ((~SPEC_M3_0) & SPEC_C4_0);
    A[3]  = SPEC_M3_0 ^ ((~SPEC_C4_0) & b0_0);
    A[4]  = SPEC_C4_0 ^ ((~b0_0) & u0);

    A[5]  = b0_1 ^ ((~u1) & v1);
    A[6]  = u1   ^ ((~v1) & w1v);
    A[7]  = v1   ^ ((~w1v) & SPEC_C4_1);
    A[8]  = w1v  ^ ((~SPEC_C4_1) & b0_1);
    A[9]  = SPEC_C4_1 ^ ((~b0_1) & u1);

    A[10] = b0_2 ^ ((~u2) & v2);
    A[11] = u2   ^ ((~v2) & SPEC_M3_2);
    A[12] = v2   ^ ((~SPEC_M3_2) & SPEC_C4_2);
    A[13] = SPEC_M3_2 ^ ((~SPEC_C4_2) & b0_2);
    A[14] = SPEC_C4_2 ^ ((~b0_2) & u2);

    A[15] = b0_3 ^ ((~u3) & v3);
    A[16] = u3   ^ ((~v3) & SPEC_M3_3);
    A[17] = v3   ^ ((~SPEC_M3_3) & SPEC_C4_3);
    A[18] = SPEC_M3_3 ^ ((~SPEC_C4_3) & b0_3);
    A[19] = SPEC_C4_3 ^ ((~b0_3) & u3);

    A[20] = b0_4 ^ ((~u4) & v4);
    A[21] = u4   ^ ((~v4) & w4v);
    A[22] = v4   ^ ((~w4v) & SPEC_C4_4);
    A[23] = w4v  ^ ((~SPEC_C4_4) & b0_4);
    A[24] = SPEC_C4_4 ^ ((~b0_4) & u4);

    /* R1_theta (frozen C1[0]|Z_FRZ, frozen C1[2], explicit 29-bit SPEC_CANCEL): 649 XOR1. */
    {
        uint64_t C1_0 = (((A[0] & Z_ACT_MASK) ^ (A[5] & Z_ACT_MASK))
                      ^ (((A[10] & Z_ACT_MASK) ^ (A[15] & Z_ACT_MASK)) ^ (A[20] & Z_ACT_MASK)))
                      | (SPEC_C1_0 & Z_FRZ_MASK);
        uint64_t C1_1 = (A[1] ^ A[6]) ^ ((A[11] ^ A[16]) ^ A[21]);
        uint64_t C1_2 = SPEC_C1_2;
        uint64_t C1_3 = (A[3] ^ A[8]) ^ ((A[13] ^ A[18]) ^ A[23]);
        uint64_t C1_4 = (A[4] ^ A[9]) ^ ((A[14] ^ A[19]) ^ A[24]);

        uint64_t D1_0 = C1_4 ^ rol64(C1_1, 1U);
        uint64_t D1_1 = C1_0 ^ rol64(C1_2, 1U);
        uint64_t D1_2 = C1_1 ^ rol64(C1_3, 1U);
        uint64_t D1_3 = C1_2 ^ rol64(C1_4, 1U);
        uint64_t D1_4 = C1_3 ^ rol64(C1_0, 1U);

        uint64_t l2  = ((A[2]  & (~SPEC_CANCEL_0)) ^ (D1_2 & (~SPEC_CANCEL_0))) | (SPEC_CANCEL_VAL & SPEC_CANCEL_0);
        uint64_t l12 = ((A[12] & (~SPEC_CANCEL_2)) ^ (D1_2 & (~SPEC_CANCEL_2))) | (SPEC_CANCEL_VAL & SPEC_CANCEL_2);
        uint64_t l17 = ((A[17] & (~SPEC_CANCEL_3)) ^ (D1_2 & (~SPEC_CANCEL_3))) | (SPEC_CANCEL_VAL & SPEC_CANCEL_3);

        uint64_t b0  = A[0] ^ D1_0;              uint64_t b10 = rol64(A[1]  ^ D1_1, 1U);
        uint64_t b20 = rol64(l2, 62U);           uint64_t b5  = rol64(A[3]  ^ D1_3, 28U);
        uint64_t b15 = rol64(A[4]  ^ D1_4, 27U); uint64_t b16 = rol64(A[5]  ^ D1_0, 36U);
        uint64_t b1  = rol64(A[6]  ^ D1_1, 44U); uint64_t b11 = rol64(A[7]  ^ D1_2, 6U);
        uint64_t b21 = rol64(A[8]  ^ D1_3, 55U); uint64_t b6  = rol64(A[9]  ^ D1_4, 20U);
        uint64_t b7  = rol64(A[10] ^ D1_0, 3U);  uint64_t b17 = rol64(A[11] ^ D1_1, 10U);
        uint64_t b2  = rol64(l12, 43U);          uint64_t b12 = rol64(A[13] ^ D1_3, 25U);
        uint64_t b22 = rol64(A[14] ^ D1_4, 39U); uint64_t b23 = rol64(A[15] ^ D1_0, 41U);
        uint64_t b8  = rol64(A[16] ^ D1_1, 45U); uint64_t b18 = rol64(l17, 15U);
        uint64_t b3  = rol64(A[18] ^ D1_3, 21U); uint64_t b13 = rol64(A[19] ^ D1_4, 8U);
        uint64_t b14 = rol64(A[20] ^ D1_0, 18U); uint64_t b24 = rol64(A[21] ^ D1_1, 2U);
        uint64_t b9  = rol64(A[22] ^ D1_2, 61U); uint64_t b19 = rol64(A[23] ^ D1_3, 56U);
        uint64_t b4  = rol64(A[24] ^ D1_4, 14U);

        /* R1_chi + iota_1: 354 XOR1 + 251 AND1. */
        A[0]  = b0  ^ ((~b1)  & b2)  ^ 0x0000000000008082ULL;
        A[1]  = b1  ^ ((~b2)  & b3);  A[2]  = b2  ^ ((~b3)  & b4);
        A[3]  = b3  ^ ((~b4)  & b0);  A[4]  = b4  ^ ((~b0)  & b1);
        A[5]  = b5  ^ ((~b6)  & b7);  A[6]  = b6  ^ ((~b7)  & b8);
        A[7]  = b7  ^ ((~b8)  & b9);  A[8]  = b8  ^ ((~b9)  & b5);
        A[9]  = b9  ^ ((~b5)  & b6);  A[10] = b10 ^ ((~b11) & b12);
        A[11] = b11 ^ ((~b12) & b13); A[12] = b12 ^ ((~b13) & b14);
        A[13] = b13 ^ ((~b14) & b10); A[14] = b14 ^ ((~b10) & b11);
        A[15] = b15 ^ ((~b16) & b17); A[16] = b16 ^ ((~b17) & b18);
        A[17] = b17 ^ ((~b18) & b19); A[18] = b18 ^ ((~b19) & b15);
        A[19] = b19 ^ ((~b15) & b16); A[20] = b20 ^ ((~b21) & b22);
        A[21] = b21 ^ ((~b22) & b23); A[22] = b22 ^ ((~b23) & b24);
        A[23] = b23 ^ ((~b24) & b20); A[24] = b24 ^ ((~b20) & b21);
    }

    /* Round 2 (2,044 XOR1 + 1,600 XOR1 + 1,600 AND1 = 5,244 gates) + Rounds 3..22 (128,000 gates). */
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

    /* Round 23 top-row 4-lane squeeze (2,176 XOR1 + 256 AND1 = 2,432 gates). */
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
    uint64_t v0  = x.w0;
    uint64_t v1  = x.w1;
    uint64_t v2  = x.w2;
    uint64_t u0  = rol64(x.w3 & 0xFFULL, 58U);
    uint64_t u1  = rol64((x.w3 >> 8U)  & 0xFFULL, 58U);
    uint64_t u2  = rol64((x.w3 >> 16U) & 0xFFULL, 58U);
    uint64_t u3  = rol64((x.w3 >> 24U) & 0xFFULL, 58U);
    uint64_t u4  = rol64((x.w3 >> 32U) & 0xFFULL, 58U);
    uint64_t w1v = rol64((x.w3 >> 40U) & 0xFFULL, 58U);
    uint64_t w4v = rol64((x.w3 >> 48U) & 0xFFULL, 58U);
    uint64_t v3  = rol64((x.w3 >> 56U) & 0xFFULL, 6U);

    uint64_t t0      = (v0 ^ v1) ^ v2;
    uint64_t w14_eff = (w1v & p->C4[1]) ^ (w4v & p->C4[4]);
    uint64_t r_u0 = ror64(u0, 43U);
    uint64_t r_u1 = rol64(u1, 7U);
    uint64_t r_u2 = ror64(u2, 8U);
    uint64_t r_u3 = ror64(u3, 36U);
    uint64_t r_u4 = ror64(u4, 27U);
    uint64_t r_w1 = ror64(w1v, 44U);
    uint64_t r_w4 = ror64(w4v, 41U);

    uint64_t b0_0 = ((ror64(v1, 3U) ^ r_u3) ^ r_w4) ^ p->KB0[0];
    uint64_t b0_1 = (rol64(v2, 3U) ^ r_u4) ^ p->KB0[1];
    uint64_t b0_4 = (ror64(v0, 45U) ^ r_u2) ^ p->KB0[4];
    uint64_t rhs  = (((b0_0 & Z_FRZ_MASK) ^ (b0_1 & Z_FRZ_MASK))
                  ^  ((b0_4 & Z_FRZ_MASK) ^ (ror64(t0, 12U) & Z_FRZ_MASK)))
                  ^ (((r_u0 & Z_FRZ_MASK) ^ (r_w1 & Z_FRZ_MASK))
                  ^  ((r_u1 & Z_FRZ_MASK) ^ ((ror64(w14_eff, 12U) & Z_FRZ_MASK)
                                          ^ (p->KRHS & Z_FRZ_MASK))));
    uint64_t rhs_r12 = rol64(rhs, 12U);

    V3_CHAIN_STEP(v3, rhs_r12, 0x000000000001c000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x00000000000e0000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0000000000700000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0000000003800000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x000000001c000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x00000000e0000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0000000700000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0000003800000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x000001c000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x00000e0000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0000700000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0003800000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x001c000000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x00e0000000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0700000000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x3800000000000000ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0xc000000000000001ULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x000000000000000eULL);
    V3_CHAIN_STEP(v3, rhs_r12, 0x0000000000000030ULL);

    uint64_t v4   = ((t0 ^ v3) ^ w14_eff) ^ p->KV4;
    uint64_t b0_2 = ((ror64(v3, 9U) ^ r_u0) ^ r_w1) ^ p->KB0[2];
    uint64_t b0_3 = (ror64(v4, 12U) ^ r_u1) ^ p->KB0[3];

    /* Block 1 (136 bytes): t_star in lane 0, zeros in lanes 1..16. */
    uint64_t tmp_t = p->t_star;
    for (uint32_t b = 0U; b < 8U; ++b) {
        store_u8_checked(out_msg, (uint64_t)b, 271ULL, (uint8_t)(tmp_t & 0xFFULL));
        tmp_t >>= 8U;
    }
    for (uint32_t b = 8U; b < 136U; ++b) {
        store_u8_checked(out_msg, (uint64_t)b, 271ULL, 0U);
    }

    /* Block 2 (135 bytes): A0 = theta_0^-1(rho^-1(pi^-1(B0))), M2[i] = A0[i] ^ S1[i]. */
    uint64_t d0 = p->D0[0], d1 = p->D0[1], d2 = p->D0[2], d3 = p->D0[3], d4 = p->D0[4];
    uint64_t A0[17];
    A0[0]  = b0_0 ^ d0;
    A0[1]  = ror64(b0_2, 1U)  ^ d1;
    A0[2]  = ror64(b0_4, 62U) ^ d2;
    A0[3]  = ror64(b0_1, 28U) ^ d3;
    A0[4]  = ror64(b0_3, 27U) ^ d4;
    A0[5]  = ror64(u3,   36U) ^ d0;
    A0[6]  = ror64(u0,   44U) ^ d1;
    A0[7]  = ror64(u2,   6U)  ^ d2;
    A0[8]  = ror64(u4,   55U) ^ d3;
    A0[9]  = ror64(u1,   20U) ^ d4;
    A0[10] = ror64(v1,   3U)  ^ d0;
    A0[11] = ror64(v3,   10U) ^ d1;
    A0[12] = ror64(v0,   43U) ^ d2;
    A0[13] = ror64(v2,   25U) ^ d3;
    A0[14] = ror64(v4,   39U) ^ d4;
    A0[15] = ror64(w4v,  41U) ^ d0;
    A0[16] = ror64(w1v,  45U) ^ d1;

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

/* Complete IV=0 two-block FIPS-202 SHA3-256 (r=24) hash for Phase 3 verification. */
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

    /* Phase 2: Super-batched serial distinguished-point walk (B=16, M_INNER=128) */
    for (uint64_t hi = 0ULL; hi < HI_MAX && found == 0U; ++hi) {
        uint32_t trail_reset = 0U;
        for (uint64_t mid = 0ULL; mid < MID_MAX && found == 0U && trail_reset == 0U; ++mid) {
            word256 x_save = x;
            uint32_t all_nz = 1U;
            uint32_t lo = 0U;
            do {
                STEP16(x, all_nz);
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

    /* Step 3b: Binary search over 512 checkpoints */
    word256 zero256 = {0ULL, 0ULL, 0ULL, 0ULL};
    uint32_t t1_longer = (w256_lt(len2, len1) != 0U) ? 1U : 0U;
    word256 diff_len = t1_longer ? w256_sub(len1, len2) : w256_sub(len2, len1);
    word256 short_len = t1_longer ? len2 : len1;
    if (w256_eq(short_len, zero256) != 0U) { return 0U; }
    word256 short_m1 = w256_sub(short_len, one256);
    uint64_t hi_c = (short_m1.w1 >> 44U) + 1ULL;
    if (hi_c > (uint64_t)CKPT_COUNT) { hi_c = (uint64_t)CKPT_COUNT; }
    uint64_t lo_c = 0ULL;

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

## 4. Elementary Success Probability Proof ($\Pr[\text{success}] \ge 0.3900009 > 0.39$)

### 4.1 Heuristic Assumption (H1) and Separation of Proof Obligations

- **Unconditional Algebraic & Implementation Lemmas:**
  1. `PreprocessM1` deterministically finds the unique hit $t^* = 799{,}683 < 2^{20}$ with `wt_unp <= 42`, runs `OptimizeC1Targets`, and passes `VerifyOnlineSpecMatch` (matching all 22 `SPEC_*` constants) with probability $1$.
  2. For every $x \in \{0,1\}^{256}$, `EvalStepF(x)` equals the exact 24-round FIPS-202 SHA3-256 digest of the 271-byte message `EncodeMessage271(x)`, and $x \mapsto \mathrm{EncodeMessage271}(x)$ is unconditionally strictly injective.
  3. Whenever Phase 2 finds two distinct trails (`match_tid1 != match_tid2`) reaching the same DP (`match_dp`) with no tag false match, no Robin Hood seed hit, and both trail lengths $\le 328 \cdot 2^{108}$, Phase 3 (`Step 3a`, `Step 3b` binary search with `hi_c = ceil(short_len / 2^108)`, `Step 3c` dual linear scan) is guaranteed to locate $(s_{\mathrm{cur}}, l_{\mathrm{cur}})$ with $s_{\mathrm{cur}} \neq l_{\mathrm{cur}}$ and $F(s_{\mathrm{cur}}) = F(l_{\mathrm{cur}})$ within $\le 340 \cdot 2^{108}$ calls to `EvalStepF_Cold`, and `VerifyCompleteCollision` returns `1`.
- **Probability Space and Quantifiers (fixed target, algorithmic coins only):** The only algorithmic randomness is the single starting state $S_0 \xleftarrow{\$}\{0,1\}^{256}$ supplied once by the `independent-uniform-random256` oracle; `RunAttackR24` is a deterministic function of $S_0$, and every trail seed, DP arrival, prefilter hit, bucket/tag and collision event below is a deterministic function of $(F,S_0)$. The target $F(x)=\mathrm{SHA3\text{-}256}_{r24}(\mathrm{EncodeMessage271}(x))$ with $t^*=799{,}683$ is one fixed public function, **not** a random variable and **not** resampled per trial. Thus the algorithmic probability space is $\Omega=\{0,1\}^{256}$ with uniform measure, the success event is $\mathrm{Succ}=\{S_0:\texttt{RunAttackR24}(S_0)=1\text{ and }\texttt{VerifyCompleteCollision}=1\}\subseteq\Omega$, and the claimed quantity is the fixed-target algorithmic probability $p_F=\Pr_{S_0\xleftarrow{\$}\Omega}[\mathrm{Succ}]$. H1 is a heuristic assertion **about this fixed $F$**: its collision, DP-arrival, prefilter and bucket/tag statistics equal the uniform-random-mapping values used in E0–E8 to the stated precision. The random-mapping ensemble is only the model used to compute those fixed-$F$ numbers; it is not an additional algorithmic coin, and no probability over functions is part of $p_F$. Whether H1 holds for the actual fixed $F$ is heuristic uncertainty, separate from and not included in the algorithmic success probability $p_F\ge0.3900009$.
- **Heuristic Assumption H1 (Score-Critical):** Because 22 full Keccak-f[1600] rounds follow Round 1 inside `EvalStepF`, H1 asserts that the fixed target map $F:\{0,1\}^{256}\to\{0,1\}^{256}$ has the birthday-collision, DP-arrival ($\theta=13/2^{116}$), 28-bit prefilter ($2^{-28}$), and 16-bit bucket plus 47-bit tag uniformity statistics of a uniform random mapping, so that the fixed-target probabilities over $S_0$ in §4.2 take the random-mapping values used below. The submitted witness experiment `experiment:cl5-z8-r24-prefix14-witness` verifies deterministic derivation of all 22 `SPEC_*` constants, exact zero-CSE `137,903`-gate count, explicit inverse recovery (injectivity), bit-exact parity of `EvalStepF` with full 24-round SHA3-256, and 14-bit prefix birthday collisions over 256 organizer-seeded walks, while acknowledging that a 14-bit prefix witness cannot prove uniform random-oracle behavior at full 256-bit scale.

### 4.2 Explicit Failure-Event Union Bound

Let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{65} = 9{,}175{,}520{,}781{,}247{,}533{,}841 \cdot 2^{65} \approx 0.994812 \cdot 2^{128}$, $L_{\max} = 2^{117}$, $\theta = 13 / 2^{116}$, $\mathrm{DP\_MAX} = 56{,}320$, $\mathrm{TID\_MAX} = 65{,}535$, $P_{\max} = 4{,}096$, and $H_{\max} = Q_{\mathrm{main}}/2^{28} + Q_{\mathrm{main}}/2^{40} + L_{\max}/2^{28} + 1$.

Because each DP hit sets `trail_reset = 1U` and exits the current `mid` loop early (skipping at most $2^{65}$ unused step slots of that `hi` block), across at most $\mathrm{DP\_MAX} = 56{,}320$ DP hits the guaranteed number of walk steps available prior to the final $L_{\max}$ tail window is at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - L_{\max} - \mathrm{DP\_MAX} \cdot 2^{65}$. Every probability and expectation in E0–E8 below is over the uniform algorithmic coin $S_0$ alone, with the target $F$ fixed; H1 supplies the random-mapping values of those fixed-target probabilities:

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ steps):**
   $$
   \Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1} \left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)}{2N}\right) = 0.3900265123\ldots
   $$
2. **$E_1$ (Any trail truncated before hitting a DP, including the merged colliding trail):** Any non-merging trail fails to hit a DP within $L_{\max} = 2^{117}$ steps with probability $(1 - \theta)^{2^{117}} \le e^{-26} \approx 5.109 \times 10^{-12}$. For the merged colliding trail, $\Pr[\mathrm{Geom}_1(\theta) + \mathrm{Geom}_2(\theta) > 2^{117}] \le 27\,e^{-26} < 1.38 \times 10^{-10}$. Union-bounding over $\le 65{,}535$ trails plus the merged trail gives $\Pr[E_1] \le (65{,}535 + 27)\,e^{-26} < 3.35 \times 10^{-7}$.
3. **$E_2$ (Same-trail self-loop collision, `match_tid1 == match_tid2`):** $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 2.31146107\ldots \times 10^{-5} < 2.312 \times 10^{-5}$.
4. **$E_3$ (Robin Hood seed hit):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} < 2.0 \times 10^{-34}$.
5. **$E_4$ (DP table overflow `dp_count >= 56,320` or `cur_tid >= 65,535`):** With $\mu_{\mathrm{DP}} \le Q_{\mathrm{main}}\theta = 52{,}971.75$ and $\delta = 0.06321$, multiplicative Chernoff gives $\Pr[E_4] < 10^{-44}$.
6. **$E_5$ (Linear-probing window overflow, $P_{\max} = 4{,}096$ in $M = 65{,}536$ slots):** A probe sequence reaching $4{,}096$ requires some contiguous circular block of length $L \in \{4096,\dots,56320\}$ (out of $65{,}536$ starts) to receive $\ge L$ of the $n \le 56{,}320$ uniformly hashed DPs. Summing the exact KL Chernoff bound over all $L \in [4096, 56320]$ and $65{,}536$ starts gives $\Pr[E_5] \le \sum_{L=4096}^{56320} 65{,}536 \exp(-56{,}320\,D_{\mathrm{KL}}(L/56320 \,\|\, L/65536)) < 10^{-14}$.
7. **$E_6$ (Linear-probing 47-bit `tag47` false match across occupied slots):** Because `dp_table` stores only `tag47` (not the 16-bit home bucket), the $(k+1)$-st DP probe compares its independent uniform 47-bit `tag47` against every occupied slot in its contiguous linear-probing run. By Knuth's exact finite-$M$ linear-probing analysis ($M = 65{,}536$), the expected number of occupied slots inspected on probe $k$ ($k \in \{0,\dots,56320\}$) is bounded above by $\frac{1}{2}\big((1 - k/M)^{-2} - 1\big)$, summing to $\le 172{,}102$ total occupied-slot comparisons across $\le 56{,}321$ probes. By Markov's inequality (union bound over occupied-slot tag checks):
   $$
   \Pr[E_6] \le \frac{172{,}102}{2^{47}} = 1.22286\ldots \times 10^{-9} < 1.23 \times 10^{-9}.
   $$
8. **$E_7$ (Slow-path prefilter cap overflow, `hit_count >= H_MAX`):** Fresh-hit mean $\mu_H \le Q_{\mathrm{main}}/2^{28} = 1.26107397\times10^{30}$ plus replayed colliding suffix mean $\le L_{\max}/2^{28} = 6.1897\times10^{26}$ leave $> 3.07\times10^{26}$ slack below $H_{\max}$; Chernoff gives $\Pr[E_7] < 10^{-99}$.
9. **$E_8$ (Phase 3 effective-cap tail):** `P3_CAP = 340 * 2^108` suffices whenever both extracted trail lengths are $\le L_c = 328 \cdot 2^{108}$ ($x = \theta L_c = 16.65625$). Union-bounding over the two trails gives $\Pr[E_8] \le 2(1+x)e^{-x} = 2.06163131\ldots \times 10^{-6} < 2.062 \times 10^{-6}$.

Combining all bounds (with $E_3 + E_4 + E_5 + E_6 < 1.3 \times 10^{-9}$):
$$
\Pr_{S_0}[\text{valid collision}\mid F\text{ fixed}] \ge 0.390026512304 - 0.000000334963 - 0.000023114611 - 0.000002061632 - 1.3\times10^{-9} - 10^{-99} > 0.3900009 > 0.39.
$$

---

## 5. Peak Memory Footprint ($< 2^{20} = 1{,}048{,}576\text{ B}$, `memory_log2_bytes = 20`)

The DP table (`g_mem.dp_table[65536]`, `524,288` B, live only in Phase 2) and trail-1 checkpoint array (`g_mem.ckpt1[512]`, `16,384` B, live only in Phase 3) share the `SharedMem` union. Because we unroll the hot loop **`B = 16` times** (`STEP16`, `M_INNER = 128`) rather than `32` times, the inlined code footprint of `EvalStepF` is halved relative to a 32x-unrolled 24-round Keccak step body (~`14.5 KiB` per inlined instance -> ~`232 KiB` for 16x inlining, plus `EvalStepF_Cold` ~`14.5 KiB` and Phase 0/1/2/3 helpers ~`18 KiB`, conservatively bounded at `< 280,000` B):

| Component | Conservative Bound (Bytes) | Lifetime |
| --- | ---: | --- |
| Program code (`.text`: 16x-inlined `EvalStepF` + `EvalStepF_Cold` + Phase 0/1/2/3) | `< 280,000` | Phases 0–3 |
| Read-only constants (`KECCAK_RC[24]` + literals) | `<= 512` | Phases 0–3 |
| `g_mem` union (`dp_table[65536]` in Ph. 2 / `ckpt1[512]` in Ph. 3) | `524,288` | Ph. 2 / Ph. 3 |
| `g_ckpt2[512]` (trail-2 checkpoints) | `16,384` | Ph. 2–3 |
| `g_prep` (`424` B), `g_Ma[271]`, `g_Mb[271]`, alignment padding | `<= 1,024` | Phases 0–3 |
| Maximum call-frame stack (`RunAttackR24` + Phase 0 `EvalR1R2GateCountBP` arrays + `EvalStepF` locals) | `< 16,384` | Phases 0–3 |
| **Total Peak Memory (Online + Offline)** | **`< 840,000`** | **$< 1{,}048{,}576 = 2^{20}$ B (`> 208 KiB` headroom)** |

---

## 6. Complete Gate-Ledger Derivation & Coverage Proof

Every executed operation across Phase 0 (`PreprocessM1` + `OptimizeC1Targets` + `EvalR1R2GateCountBP` + `chi_bp_step`), Phase 1 (`VerifyOnlineSpecMatch` + DP-table init + initial checkpoint), Phase 2 (hot `lo`/`mid`/`hi` loops, slow path, DP handler, checkpoints, trail resets, loop-exit guards), and Phase 3 (Steps 3a/3b/3c replay/binary-search/scan, `EncodeMessage271`, `HashComplete271`, `VerifyCompleteCollision`, terminal failed guards) is bounded below using `program_enforced_limit` backed by explicit C99 loop/counter checks. All conditional branches are conservatively priced at `old_word_ram_primitive_caps.conditional-branch256 = 1,532`, all pointer/array loads and stores at `pointer_dereference_caps_by_width` (`14,010` load / `28,303` store) plus their bounds-check helper scalar ops, and all non-hot scalar aggregates at `neutral_caps.K = 6,375`. The `keccak-f1600-permutation` cap is the complete standard-permutation charge, including the permutation body's internal `A`/`B` working-array traffic; the pointer/array categories below cover the state, checkpoint, DP, Phase-0 `EvalR1R2GateCountBP`, and message arrays outside that body.

### Direct Gate Components
- `[LEDGER:D_F_MAIN]` Hot-path `EvalStepF(x)` direct Boolean gates: `Q_MAIN = HI_MAX * 2^54 * 2048 = 338516967189353560050618889051792474112` calls (program-enforced by `hi < HI_MAX`, `mid < MID_MAX`, `lo != 128`, 16x unroll), `137,903` gates/call (`103,700` XOR1 + `34,203` AND1, exact zero-CSE), total `46682505326313423991660496656909337557467136` gates.
- `[LEDGER:D_OR28]` Hot-path `OrLow28(x)` + `all_nz &= ...` direct Boolean gates: `Q_MAIN = 338516967189353560050618889051792474112` calls, `28` gates/call (`27` OR1 reduction tree + `1` AND1 accumulator), total `9478475081301899681417328893450189275136` gates.
- `[LEDGER:D_F_SLOW]` Slow-path `EvalStepF_Cold(y)` direct Boolean gates: `H_MAX * 2048 = 1262000823143010541074829541377 * 2048 = 2584577685796885588121250900740096` calls (program-enforced by `w256_lt(hit_count, h_max)` and `s < 2048`), `137,903` gates/call, total `356421016604447913258684862964761458688` gates.
- `[LEDGER:D_NDP]` Slow-path `NotDP13_116(y)` direct Boolean gates: `H_MAX * 2048 = 2584577685796885588121250900740096` calls, `115` gates/call (`113` OR1 + `2` AND1), total `297226433866641842633943853585111040` gates.
- `[LEDGER:D_F_P3]` Phase 3 `EvalStepF_Cold` direct Boolean gates: `P3_CAP = 340 * 2^108 = 110336308243865087106273046995927040` calls (program-enforced by `w256_lt(p3_steps, p3_cap)` before every call in Steps 3a, 3b, 3c), `137,903` gates/call, total `15215707915753727107216371999879326597120` gates.

### Operation-Capped Categories
- `[LEDGER:C_P0_KECCAK]` Phase 0 `PreprocessM1` `KeccakP1600_r24` permutations: `program_enforced_limit` `T_PREP_LIMIT = 2^20 = 1048576` calls at `hash_caps.keccak-f1600-permutation` (`153,600`).
- `[LEDGER:C_P0_MEM_LOADS64]` Phase 0 64-bit loads (`24` `KECCAK_RC` `load_u64_checked` + up to `16` `S1[...]` reads = `40` per `t` iter, plus `<= 524,288` loads across the single hit's `OptimizeC1Targets` 361 calls to `EvalR1R2GateCountBP`, `chi_bp_step`, `D0`/`C4`/`KB0`/`S1` reads): `program_enforced_limit` `2^20 * 40 + 524288 = 42467328` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P0_MEM_STORES64]` Phase 0 64-bit/32-bit stores (`25` `S1[i]=0` + `S1[0]=t` = `26` per `t` iter, plus `<= 524,288` stores across the single hit's `OptimizeC1Targets` 361 calls to `EvalR1R2GateCountBP`, `chi_bp_step` output pointer writes, and `out->*` / `out->S1`/`D0`/`C4`/`KB0` writes including `uint32_t` `wt_unp`/`valid` priced at the same `28,303` store cap): `program_enforced_limit` `2^20 * 26 + 524288 = 27787264` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P0_SCALAR_K]` Phase 0 `PreprocessM1` + `OptimizeC1Targets` + `EvalR1R2GateCountBP` + `chi_bp_step` non-Keccak/non-memory scalar/bitwise/popcount/bounds-check/control ops plus all Phase 0 non-inline function call/return ops (`2^20 * 1024` for the `t` scan + `8,388,608` for the single hit's free-$D_0$ flips, 63-step $\theta_0$ inversion, and 361 calls to `EvalR1R2GateCountBP`; max primitive cap `1,532 <= K`): `program_enforced_limit` `2^20 * 1024 + 8388608 = 1082130432` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_INIT_LOADS64]` Phase 1 `VerifyOnlineSpecMatch` struct-pointer dereference loads (`22` `u64` + `1` `u32` `p->*` reads, padded to `32`): `program_enforced_limit` `32` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P1_INIT_STORES]` Phase 1 DP-table zero-init (`65,536` `store_u64_checked`) + initial `g_ckpt2[0]` (`4` `store_u64_checked`): `program_enforced_limit` `65540` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P1_INIT_SCALAR_K]` Phase 1 `VerifyOnlineSpecMatch` + DP-table init loop + checked-store helper scalar & call/return control ops: `program_enforced_limit` `65536 * 24 + 512 = 1573376` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_LO_ADD32]` Phase 2 inner `lo` loop increment `lo = lo + 1U`: `program_enforced_limit` `Q_INNER = HI_MAX * 2^54 * 128 = 21157310449334597503163680565737029632` ops at `integer_caps_by_width[32].add` (`154`).
- `[LEDGER:C_P2_LO_NE32]` Phase 2 inner `lo` loop test `lo != M_INNER`: `program_enforced_limit` `Q_INNER = 21157310449334597503163680565737029632` ops at `integer_caps_by_width[32].not_equal` (`63`).
- `[LEDGER:C_P2_LO_BRANCH]` Phase 2 inner `lo` do-while conditional branch (127 taken + 1 fall-through per `mid`): `program_enforced_limit` `Q_INNER = 21157310449334597503163680565737029632` ops at `old_word_ram_primitive_caps.conditional-branch256` (`1,532`).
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
- `[LEDGER:C_P3_U64_CMP]` Phase 3 per-step 64-bit unsigned-order (`<`) comparisons (`2 w256_lt x 1` + `3 w256_add x 5` = `17` per step across `P3_CAP + 32`; the `!=`/`==` tests are excluded here and charged in `C_P3_U64_EQ`): `program_enforced_limit` `1875717240145706480806641798930760224` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P3_U64_EQ]` Phase 3 per-step 64-bit equality/inequality checks (`2 w256_lt x 3` `!=` + `2 w256_eq x 1` `== 0ULL` = `8` per step across `P3_CAP + 32`, non-overlapping partition with `C_P3_U64_CMP`): `program_enforced_limit` `882690465950920696850184375967416576` ops at `integer_caps_by_width[64].not_equal` (`127`).
- `[LEDGER:C_P3_U32_EQ]` Phase 3 per-step outer `uint32_t` `!= 0U` / `== 0U` predicate tests on `w256_lt` and `w256_eq` return values (at most 4 per step across `P3_CAP + 32`): `program_enforced_limit` `441345232975460348425092187983708288` ops at `integer_caps_by_width[32].equal` (`63`).
- `[LEDGER:C_P3_U64_BIT]` Phase 3 per-step 64-bit XOR/OR ops inside `w256_eq` (`2 x 7 = 14`) across `P3_CAP + 32`: `program_enforced_limit` `1544708315414111219487822657942979008` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P3_BRANCH]` Phase 3 conditional branches/selects (`<= 25` per step across `P3_CAP + 32`, covering ordinary 20-branch steps plus up to 512 26-branch checkpoint steps): `program_enforced_limit` `2758407706096627177656826174898176800` ops at `old_word_ram_primitive_caps.conditional-branch256` (`1,532`).
- `[LEDGER:C_P3_COLD_CALL_RET]` Phase 3 mandatory function-call and return control ops for every non-inlined `EvalStepF_Cold` invocation across Steps 3a, 3b, 3c (`2` control ops per call x `P3_CAP = 110336308243865087106273046995927040`): `program_enforced_limit` `220672616487730174212546093991854080` ops at `old_word_ram_primitive_caps.conditional-branch256` (`1,532`).
- `[LEDGER:C_P3_CKPT_STORES]` Phase 3 Step 3a `g_mem.ckpt1` writes (`<= 512` `word256` x 4 `store_u64_checked`): `program_enforced_limit` `2048` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_CKPT_LOADS]` Phase 3 Steps 3b/3c checkpoint reads (`<= 20` `word256` x 4 `load_u64_checked`): `program_enforced_limit` `80` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VERIFY_KECCAK]` Phase 3 `VerifyCompleteCollision` complete 2-block `HashComplete271` calls (2 messages x 2 `KeccakP1600_r24`): `program_enforced_limit` `4` calls at `hash_caps.keccak-f1600-permutation` (`153,600`).
- `[LEDGER:C_P3_VERIFY_LOADS64]` Phase 3 64-bit pointer/array loads (`EncodeMessage271` x2: `30` `p->*` + `34` `S1` + `34` `A0[i]`; `HashComplete271` x2: `76` `st[i]` including final digest extraction + `96` `KECCAK_RC` = `270`, padded to `384`): `program_enforced_limit` `384` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VERIFY_STORES64]` Phase 3 64-bit array stores (`EncodeMessage271` x2: `34` `A0[i]`; `HashComplete271` x2: `118` `st[i]` = `152`, padded to `256`): `program_enforced_limit` `256` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_VERIFY_LOADS8]` Phase 3 `VerifyCompleteCollision` byte diff (`2 * 271`) + `HashComplete271` byte loads (`2 * 271`): `program_enforced_limit` `1084` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VERIFY_STORES8]` Phase 3 `EncodeMessage271` byte writes (`2 * 271`): `program_enforced_limit` `542` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P3_VERIFY_SCALAR_K]` Phase 3 outer binary-search, `w256_sub`, seed XOR, checkpoint-index increment, `t1_found` test, checkpoint checked-access helper scalar & call/return ops, `EncodeMessage271`, `HashComplete271`, `KeccakP1600_r24`, and `VerifyCompleteCollision` scalar/control/call-return ops: `program_enforced_limit` `65536` ops at `neutral_caps.K` (`6,375`).

### Target Compressions
- `[LEDGER:H_ZERO]` All complete 24-round `KeccakP1600_r24` calls (`2^20` in Phase 0 and `4` in Phase 3) are explicitly charged inside `categories` via `hash_caps.keccak-f1600-permutation = 153,600`, so `target_compressions.count = 0`.
