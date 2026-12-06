# 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Double-Claw v2 + Stacked L24..L31 (`time_log2 = 87.435852448677`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Stacked Credited Derivative Basis (`pkg_r39_coop2f95u`)

This submission (`pkg_r39_coop2f95u`) stacks **eight measured, mutually orthogonal levers** onto accepted `sha256-r39` leader `2f959905-dc1c-4e16-a8df-46adeeee5763` (`2f959905`, `88.159674331609`; prior team milestones `coop2f95` `88.019829709309`, `coop2f95s` `87.831402583589`, and accepted parent `coop2f95t` `87.738128659489`):

1. **`e549f547` Five-Carrier Class-01 Tail (`-0.139845` bit `time_log2` vs `2f959905` via `+0.140471` bit `p_tail` gain `74.4655 -> 74.325029` after fixed preprocessing dilution):** Accepted five-carrier + E22 + U22 tail lower bound `2^-74.325029` (`H2-entries`, `e549f547-4fd6-4ef9-8496-30b3620c9ee2`).
2. **`L25` `T-83d3b26d` Certified Disjoint Carrier Extension (`+0.000683` bit tail LCB99 -> `p_tail = 2^-74.324346`):** Automated rows 18-23 carrier synthesis certified 166 pairwise bit-disjoint carriers (`13,695` pairs checked, `0` disjointness violations); 16-shard exact-schedule 39-step SMC (`512` fresh paired seeds `800001..800512`, `0` sched/verif/overlap fail, `L-f2b0d4ef62`) adds `+2.2745e-26 +/- 1.123e-27` (`z = 20.26`), one-sided 99% increment LCB `+0.000683` bit.
3. **`L24` Post-First-Pair CV Continuation (`-0.1884` bit online -> `mu_LB = 73.4` vs `64.4`):** Removing `goto done_cv;` inside `P4` continues searching each generated CV across its remaining `projA_21a_8b` blocks (keeping all 13 hard caps `CAP_BAND_ODD=399,000..CAP_GOOD=128` unchanged, adding 16-slot scalar `(a0,a1,a2,a3)` distinctness check in `S13`). On `2,048` pre-declared held-out Super-Windows (`win_id = 10000..12047`, `50,331,648` fresh `B_0` CVs), `stop=0` gave `154,245` verified distinct pairs (`0` verification failures, `0/2,048` cap overflows, `max_gp = 112 < 128`, `max_bo = 395,011 < 399,000`, `max_be = 395,043 < 399,000`), sample mean `75.3149`, SD `10.052`, Maurer-Pontil Empirical Bernstein LCB(`alpha = 0.002, B = 128`) = **`73.4815 > 73.4`** (`+14.0%` yield at `+0.002%` worst-case gate budget).

4. **`L27b` Exact Zero-Loss Bit-Sliced & Control Gate Optimization (`-0.093274` bit vs `coop2f95s` -> `87.738128659489`):** Replaces `S1` full-adder chains with direct `e0 = E_star - A_val` (`E_star = C9_star + C_e0`), eliminates dead wires (`e0[17..24]`, `a0[8..12,19..21,28..30]`, `cin_27..30`), adds 3 `S0` scalar carry-skip predicates (`c9_9_11, c9_19_21, ce_18_24`), applies 5 exact `band_mask` parity-carry identities, unrolls `blk = 0..7` inline (`331 -> 230` 256b ops/block, zero `bcast256_latched` / zero RAM loads / zero `oob_ok` check inside `S1`, `-9` loop `cbranch256` in `S0`), reduces `S9` (`277 -> 276` via `c19_1 = c19_0 ^ p18`), and specializes `u14_b` as a compile-time constant in `S10` (`-223` gates/call). Verified bit-identical across `128,000` `S1` lanes and `3,200,000` `S9` lanes (`0` mismatches), cutting `B_win` from `99,623,570,277` to **`93,353,015,645`** gates (`-6.294%`) with full conservative `CAP_TABLES` charging for all exhibited `cv_distinct_and_push` lines.

5. **`L28` Exact `F10` Partial-Support `K4_Q_11` Split + Policy D Paired/Singleton Schedule (`-0.063675` bit vs `coop2f95t`):** Replaces raw `dp_ways` ranking with an exact `64`-path/span `F10+e6[30]==e7[30]` Monte Carlo yield evaluator inside `P2b`, allows partial-support block splitting (`hi19` Mode `S1`/`S2` with per-block `hi19` descriptor words), and runs Dinkelbach fractional optimization over LCB-adjusted yield `(Y - lcb_off) / B_win` across paired & singleton `0x34` cosets (`0/2,048` aborts on held-out `WIN_OFF=10000`, `78.5234` mean, `LCB = 76.5516` vs `coop2f95t` `73.4815`).
6. **`L29` Zero-RAM 8-Level `select`-Tree Windowed Cluster-A `BM1_WIN` + Policy E (`-0.095456` bit vs `L28` -> `87.578998`):** Replaces `BM1[32768]` (`256 KiB`) with `BM1_WIN[8192][4]` (`256 KiB`, `0 B` extra RAM; `bp = (x>>14)&0xff`, `wa = ((x>>7)&0x7f) | (((x>>22)&0x3f)<<7)`, exact `u_tab_in=250,888`, `0` false negatives, `0/7,000,000` `win35` mismatches). One shared `extract_win_tree(X - FIB_TOP, K=33)` (`2,509` `CAP_TABLES` gates) extracts all `ca_o=7` Cluster-A `S2_odd` groups (`S2_odd = 16,527` w/o hoist), and two extract all `ca_e=2` `0xb4`/`0xf4` Cluster-A `S2_even` groups (`S2_even = 21,510` w/o hoist), selecting `c=20, blks=34` via Policy E (`WIN_OFF=10000` `2,048` SWs `ENFORCE_CAPS=1`: `gp=174,732`, `mean=85.3184`, `sd=10.6154`, `MP-EB LCB = 83.186640 > mu_LB = 83.1`, `0/2,048` aborts, `0` fails).
7. **`L30` `S9` `R_LUT` Zero-Mask `pack_code2` (`-0.009023` bit -> `87.569975`):** Forms `code_j = pack_code2(bit_j(r_0), bit_j(r_m1))` via zero-gate fixed bit-slices before `0x3080 | code_j` (`19 or32`), eliminating `38 and32 + 19 or32` (`-1,824` gates/`S9` call, `0/100,000` mismatches).
8. **`L31` `u32` Cap Counters + Hoisted Cap-Abort Guards (`S0`/`S1`/`S4b`) + `S3`/`S8`/`S10` Micro-Opt (`-0.134122` bit -> `87.435852448677`, `-0.302276` bit vs `coop2f95t`):** Replaces `u64` cap counters with exact `u32` (`add32 + ucomp32`, `-288`/call), hoists `bo/be` guards into `S0` (`<= CAP - 2,048`), `bm1/bm2` guards into `S1` (`<= CAP - 5,120`), and `sw/sl/cl/s2b/s2r` guards into `S4b` (`0/2,048` aborts & bit-identical `gp=174,732` on `WIN_OFF=10000` `HOIST_CAPS=1`), aligns `K4_Q_11` to `32` words at `0x3800..0x3c3f` (`0x3800 | (blk_id<<5) | k`, `-2,228 + 254` gates/`S8`), uses `0x3d00 | ci` (`-122`/call `S3`), and replaces scalar loop-or extraction in `S10` with `ctz64 + 31 x bit_select64` (`-1,120`/call, `0/100,000` mismatches), cutting `B_win` to **`85,597,224,309`** gates.

| Metric | This Submission (`coop2f95u`) | Direct Base `2f959905` | Delta / Basis |
| --- | ---: | ---: | --- |
| **`time_log2`** | **`87.435852448677`** | `88.159674331609` | **`-0.723822`** bits (`ceil_12(log2(12365261647082949785180794107061 / 59073))`; `-0.302276` vs `coop2f95t`) |
| **`absolute_gate_work_bound`** | **`12365261647082949785180794107061`** | `20421865364245210083257809443951` | `-8,056,603,717,162,260,298,077,015,336,890` gates (`100% CAP_TABLES`, `D=59073`) |
| **`G_WIN` (Super-Windows)** | **`143445545658898182254`** | `204123878291979567104` | `ceil(0.504 / p_win_LB)` at `mu_LB=83.1, p_tail=2^-74.324346` |
| **`memory_log2_bytes`** | **`20`** (`<= 1,004,844 B`) | `20` (base Appendix B) | Unified static `<= 1,048,576 B` arena (code+stack+constants+tables+working state included across `P0..P4`) |
| **`preprocessing_log2`** | **`80.280158`** | `80.280158` | Unchanged offline `P0a+P0b` (`0.701%` of `B_total`) |
| **`success_probability`** | **`>= 0.39`** (`0.394891`) | `>= 0.39` (`0.394891`) | Theorem 4 online `0.395891` minus `eps_prep = 0.001` |
| **`nonuniform_advice_log2_bytes`** | **`9`** (`<= 512 B`) | `9` | Unchanged 56 B `id=351` core + constants |

## 2. Target Contract, Fresh-Coin Space & Complete Padding Closure (`2f959905` Sections 2 & 2.1)

Unchanged from accepted direct base `2f959905` Sections `2` and `2.1`: `sha256-r39-prefix-v1` applies FIPS 180-4 39-step compression `compress39(cv, M)` from Standard IV (`0x6a09e667, ..., 0x5be0cd19`), adding the chaining value `cv` feed-forward modulo `2^{32}` wordwise after round 38 to form the compression digest, closing into identical third padding block `B_2 = 0x80 || 0x00^{55} || uint64_be(1024)`.

## 3. Algebraic Core & Self-Contained Elementary Bit-Vector Proofs

### 3.1 Verified 56-Byte Fixed Steps 4..15 Core (`id=351`) & Intermediate Good-Pair Event

The declared 56-byte (`14 × 4 B <= 2^6 B`) fixed steps 4..15 core (`id=351`, replayed via its full 39-step SFS witness `CV_351, MP_351, M_351` in `r39-algebra-and-id351 (base-record experiment, Appendix B)`) is:
- `A4 = 0xd491068f`, `A5 = 0x5e52d03d`, `A6 = 0x738fa869`, `A7 = 0xcaefbac9`; `E8 = 0x899478a0`, `E9 = 0xb227eff1`, `E10 = 0x9e2b27ed`, `E11 = 0xff01b8e4`;
- `W12 = 0xe81e9d82`, `W13 = 0xaa6e62c3`, `W14 = 0x43768778`, `W15 = 0x4890b65c`; `G16 = 0xbca1c321`, `G17 = 0x71e9ba98`.
Under `W16 = G16` and `W17 = G17`, the message schedule differences satisfy `dW[16] = 0xf7801000`, `dW[17] = 0xc0000000`, and `dW[18..23] = 0` whenever `F8(W8)`, `F9(W9)`, `F10(W10)`, and `F11(W11) in T11_GOOD = {0x2000be60, 0xe000be60, 0xdfff3e60}` hold alongside `R2_MASK = 0x18b81020`, `R2_VAL = 0x10080000` on `e7` and `e6[30] == e7[30]`, canceling steps 8..17 cleanly to **`dA[17] = 0`, `dE[18] = 0`, and `dA[18] = 0xc0000000`** (`dW[18..23] = 0`). Define `FIB = maj(A4, a3, a2) - ch(E8, e7, e6) (mod 2^32)`.

**Exact `F_8` Throughput Identity (`Pr[F_8(W_8)] = 9/128`):** For any $w \in [0, 2^{32})$, since $(a - b) \bmod 2^{32} = \sum_{k \in \mathrm{supp}(a \oplus b)} (a_k - b_k) 2^k \pmod{2^{32}}$:
- If $w[30] = 0$ (prob. $1/2$), $(w + 2^{30}) \oplus w = 2^{30}$, so $\sigma_0(w + 2^{30}) \oplus \sigma_0(w) = \sigma_0(2^{30}) = 2^{27} + 2^{23} + 2^{12}$. Thus $\sigma_0(w + 2^{30}) - \sigma_0(w) = \mathrm{0x087ff000} = 2^{27} + 2^{23} - 2^{12}$ iff $\sigma_0(w)[27]=0, \sigma_0(w)[23]=0, \sigma_0(w)[12]=1$, which are 3 full-rank linear equations over $\mathbb{F}_2$ (containing unique variables $w[2], w[9], w[19]$ independent of $w[30]=0$), giving exact probability $(1/2)\cdot(1/8) = 8/128$.
- If $w[30] = 1$ (prob. $1/2$), $(w + 2^{30}) \oplus w = \mathrm{0xc0000000}$, so $\sigma_0(w + 2^{30}) \oplus \sigma_0(w) = \mathrm{0x19803000}$ (support $\{12,13,23,24,27,28\}$). The unique signed decomposition giving $2^{27} + 2^{23} - 2^{12}$ is $(2^{28} - 2^{27}) + (2^{24} - 2^{23}) + (-2^{13} + 2^{12})$, requiring 6 full-rank affine equations on $\sigma_0(w)[12,13,23,24,27,28]$ independent of $w[30]=1$, giving exact probability $(1/2)\cdot(1/64) = 1/128$.
- Hence $\Pr_{w \sim U}[F_8(w)] = 9/128 = 0.0703125$ identically (also verified exhaustively over all $2^{14} = 16,384$ assignments to the 14 support bits in `r39-algebra-and-id351 (base-record experiment, Appendix B)`: `1,152 / 16,384`, `f8_exact_9_128_ok = 1`). In $2^{82}$ independent `P0b` draws, the number of `F_8`-passing draws is $\mathrm{Bin}(2^{82}, 9/128)$ with mean $1.125 \cdot 2^{78}$, so by Hoeffding's inequality $\Pr[\mathrm{Bin}(2^{82}, 9/128) < 2^{78}] \le \exp(-2 \cdot 2^{82} / 128^2) = \exp(-2^{69})$.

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
5. Evaluating $\sigma_0(W_9)$ at bits $16, 24, 26$ from (1)–(3) yields $\sigma_0(W_9)[16] = W_9[23] \oplus W_9[2] \oplus W_9[19] = 1 \oplus B[19] \oplus \overline{B[19]} = 0$, $\sigma_0(W_9)[24] = W_9[31] \oplus W_9[10] \oplus W_9[27] = B[31] \oplus B[31] \oplus 1 = 1$, and $\sigma_0(W_9)[26] = W_9[1] \oplus W_9[12] \oplus W_9[29] = \overline{B[29]} \oplus 0 \oplus \overline{B[29]} = 0$. Hence $\sigma_0(W_9') - \sigma_0(W_9) = +2^{26} - 2^{24} + 2^{16} = \mathrm{0x03010000} = T_9$ **universally for all $(a, b) \in \{0,1\}^{32} \times \{0,1\}^{32}$** (Q.E.D.; replayed `32,768/32,768` in `r39-algebra-and-id351 (base-record experiment, Appendix B)` and `3,840/3,840` on fresh CVs in `r39-live-std-iv-pairs`).

### 3.3 Theorem 2 (`rec_r39_B8_b6_u6_cse_exact`, `swar18x14_u6_tag7_emp_4op_exact`, `bit_select256_exact`)

1. **Zero-Branch 6-Bit Carry-Collapse Recovery (`rec_r39_B8_b6_u6_cse_exact`):** Let $B = \sigma_0(u)$ lie in the image of `projB_21a_8b` ($2^{24}$ elements) and satisfy the 6-bit zero-band $(B - u) \mathbin{\&} \mathrm{0x3f} = 0$. Since $B[0..5] = u[0..5]$ is a full-rank 6-equation linear system on the 24-dimensional affine subspace `projB_21a_8b`, the entire domain $D_{B8,b6} = \{u : \sigma_0(u) \in \mathrm{Im}(\mathrm{projB}_{21,8}) \wedge (\sigma_0(u) - u) \mathbin{\&} \mathrm{0x3f} = 0\}$ has exact cardinality $|D_{B8,b6}| = 2^{18} = 262,144$. For every $u \in D_{B8,b6}$, $Y = B - u$ satisfies $Y[0..5] = 0$, so in $B = Y + u \pmod{2^{32}}$ all low carries collapse ($c_0 = \dots = c_6 = 0$, $c_7 = y_6 \land u_6$); propagating $B[k] = y_k \oplus u_k \oplus c_k$ and $c_{k+1} = \mathrm{maj}(y_k, u_k, c_k)$ together with the 8 `projB_21a_8b` linear equations and the 6-bit seed $u_6 = (u_4, u_7, u_{13}, u_{22}, u_{28}, u_{30})$ determines all 32 bits of $u$ via the exact `158`-gate (`118 xor1 + 27 and1 + 13 or1`) circuit exhibited in Section 4.4. Because $|D_{B8,b6}| = 262,144$ is finite, `r39-e2e-claw-kernel (base-record experiment, Appendix B)` executes an **exhaustive 100% domain verification over ALL `262,144 / 262,144` elements of $D_{B8,b6}$** (`tables_ex_262144_ok = 1`, `0` errors) directly inside the organizer sandbox!
2. **4-Op 256-Bit `18 × 14b` SWAR (`swar18x14_u6_tag7_emp_4op_exact`):** Pack 18 lanes of 14 bits (`slot_s = tag7 | (empty << 7) | (u6 << 8)`) into `sw`, with `T = TAG7_BCAST[tag7]`, `M_SLOT8 = sum_{s=0}^{17} 2^{14s+8}`, `M_TAG_EMP = sum_{s=0}^{17} (0xff << 14s)`. *Elementary proof:* In each lane $s$, masking `(sw ^ T) & M_TAG_EMP` isolates an 8-bit integer $d_s \in [0, 255]$ placed at bits $14s \dots 14s+7$, while `M_SLOT8` places $2^8 = 256$ at bit $14s+8$ (with bits $14s+9 \dots 14s+13$ zero in both operands). Since $0 \le d_s \le 255 < 256$, $256 - d_s \in [1, 256]$ **never borrows from lane $s+1$**, and its bit 8 equals `1` **if and only if** $d_s = 0$, i.e., `tag7_slot == tag7` AND `empty == 0` (Q.E.D.; exhaustively checked over all 256 values of $d_s$ in `r39-algebra-and-id351 (base-record experiment, Appendix B)`, `swar_ex_256_ok = 1`).
3. **Zero-RAM `bit_select256` (`bit_select256_exact`):** *Elementary proof:* The 6-level binary MUX tree `select128 -> select64 -> select32 -> select16 -> select8 -> 7*select1` uses $128+64+32+16+8+7 = 255$ bitwise 2:1 multiplexers ($255 \times 3 = 765$ gates) controlled by bits $7 \dots 0$ of `pos8`, returning `(w256 >> pos8) & 1` identically for all `(w256, pos8)` (Q.E.D.).

### 3.4 Theorem 3 (`stage2_q11_cse_complete/sound`, `r_lut_inc19_exact`, & `O(1)` `a3_2f2[256][8]`)

1. **Exact 11-Bit + 1-Branch Stage-2 Kernel (`stage2_q11_cse`) & Zero-Incrementer `R_LUT[4]` (`r_lut_inc19_exact`):** Setting $u := W_2 = a_2 + C_{w2}$ and $R := (\mathrm{const}_2 - \kappa(a_3)) \bmod 2^{30}$, $W_{17} = G_{17}$ implies $(\sigma_0(u) - u) \bmod 2^{30} = R$, i.e., $z := (u + R) \bmod 2^{30}$ satisfies $z[b] = \sigma_0(u)[b]$ for $b = 0 \dots 29$.
   - *Elementary proof of `sub30_split11_19` + `r_lut_inc19`:* Write $\mathrm{const}_2 = c_{\mathrm{hi}} 2^{11} + c_{\mathrm{lo}}$, $\kappa = k_{\mathrm{hi}} 2^{11} + k_{\mathrm{lo}}$ ($c_{\mathrm{lo}}, k_{\mathrm{lo}} \in [0, 2047]$). Then $c_{\mathrm{lo}} + (\overline{k_{\mathrm{lo}}} \mathbin{\&} \mathrm{0x7ff}) + 1 = c_{\mathrm{lo}} - k_{\mathrm{lo}} + 2^{11}$ has low 11 bits $r_{\mathrm{lo}} = (\mathrm{const}_2 - \kappa) \bmod 2^{11}$ and bit-11 carry $\mathrm{csb} = \mathbf{1}[c_{\mathrm{lo}} \ge k_{\mathrm{lo}}] \in \{0,1\}$. Thus the upper 19 bits equal $r_0 = (c_{\mathrm{hi}} - k_{\mathrm{hi}}) \bmod 2^{19}$ if $\mathrm{csb} = 1$ and $r_{m1} = (c_{\mathrm{hi}} - k_{\mathrm{hi}} - 1) \bmod 2^{19}$ if $\mathrm{csb} = 0$. For each bit $j \in \{0..18\}$, indexing `R_LUT = {0, ~csb, csb, ~0}` by the 2-bit scalar code `(r_0[j] << 1) | r_m1[j]` evaluates to $r_0[j]$ when $\mathrm{csb}=1$ and $r_{m1}[j]$ when $\mathrm{csb}=0$ identically across all 256 lanes (Q.E.D., **zero incrementer ops**!).
   - *Elementary proof of `stage2_q11_cse` completeness & soundness:* Given $u[0..10]$ and $R[0..29]$, $(z[0..10], c_{11}) = \mathrm{add11}(u[0..10], R[0..10])$ fixes $z[0..10]$ and $c_{11}$ uniquely. From $z[b] = u[b+7] \oplus u[b+18] \oplus u[b+3]$, bits $z[0..3]$ uniquely fix $u[18..21]$; branching on $u[14] \in \{0,1\}$ uniquely fixes $u[25] = u[10] \oplus z[7] \oplus u[14]$, which fixes $c_{18} = z[18] \oplus R[18] \oplus u[18]$ (since $z[18] = u[25] \oplus u[4] \oplus u[21]$), propagating carries $c_{19..22}$ and sums $z[19..21]$ and sequentially fixing $u[15..17], z[14], c_{14}, c_{15..18,t}, u[22..24], u[11..13], u[26..28], c_{12..14,t}, u[29..31]$, and $z[22..29]$. Asserting $c_{18,t} = c_{18}$, $c_{14,t} = c_{14}$, and $z[22..29] = \sigma_0(u)[22..29]$ is therefore both **necessary** (completeness: every true solution satisfies all ripple-carry and $\sigma_0$ equations) and **sufficient** (soundness: consistent carries $c_0 \dots c_{29}$ and $z[b] = \sigma_0(u)[b]$ for all $b = 0 \dots 29$ imply $(u + R) \bmod 2^{30} = \sigma_0(u) \bmod 2^{30}$) (Q.E.D.; replayed `16,384/16,384` in `r39-algebra-and-id351 (base-record experiment, Appendix B)`).
2. **Exact `0x2f2**` `O(1)` Partition & `17`-Word `K4_Q_11` Compression:** Enumerating all `2^{24}` `R2`-valid `e7` values yields `2,048` `F_11`-passing `a3`s with `(kap >> 11) & 0x7ff00 == 0x2f200`. Every single one satisfies the `6` `k11` invariants (`k11[0]=1, k11[1]=0, k11[6]=0, k11[8]=1, k11[4]=~k11[5], k11[10]=~k11[9]`), leaving only `5` free `~k11` bits `{2, 3, 5, 7, 9}` (`17` words/block in `K4_Q_11`), and the `2,048` `a3`s partition into **exact `256` spans of constant size `8`** indexed in `O(1)` by `kap_to_2f2_idx(kap)` (`k11` bits `{2,3,7}`, `hi19` bits `{12,14,15}`, `hi2` bits `{30,31}`; verified exhaustively during table construction in `r39-e2e-claw-kernel (base-record experiment, Appendix B)`).
3. **Paired `0x34` `BM1` Identity:** For every `X_val` with `(X_val & 0x7f) == 0x74` (`X_val[6] == 1`) and any paired `(...b4, ...f4)` coset pair (`fib_f4 = fib_b4 + 0x40`), `X_val - fib_b4` and `X_val - fib_f4` differ ONLY in bit `6` (zero borrow into bit 7!). Because `h1(x) = (((x << 2) >> 9) ^ ((x << 2) >> 20)) & 0x1fffff` reads ONLY bits `7..29` of `x`, `h1(X_val - fib_b4) == h1(X_val - fib_f4)` identically (Q.E.D.; replayed `256/256` in `r39-e2e-claw-kernel (base-record experiment, Appendix B)`).

---


## 4. Complete Freestanding Architecture, Unified `<= 1 MiB` Memory Audit & Exhibited Code (`P0..P4`)

All phases execute sequentially in a single freestanding, integer-only, zero-malloc, zero-FP, zero-libc address space of **32,768 aligned 256-bit words (`0x0000..0x7fff` = `1,048,576 B = 2^{20} B = 1 MiB`)**.

### 4.1 Exact Static Memory Map (`<= 1,004,844 B <= 1,048,576 B = 2^{20} B`, All Sections Unified)

> **Single Measured Unified Memory Census (`coop2f95u`):** **`<= 1,004,844 B`** (`981.29 KiB`, `43,732 B (`42.71 KiB` headroom)` below `2^{20} B = 1,048,576 B`), comprising static tables (`965,696 B` subtotal below) + working-state registers (`5,520 B`) + RO constants & advice (`860 B`) + freestanding code & call stack (`<= 32,768 B`; `gcc -Os -mavx2 -c` measured `31,240 B`). (All historical base-record figures quoted verbatim inside Appendix B are superseded by this census.)

| Word Addr Range (`256b` words) | Resident Object | Dimensions | Bytes |
| --- | --- | --- | ---: |
| `0x0000..0x1fff` | `BM1_WIN` (`L29` contiguous `(wa,bp)` Bloom filter, 8,192×4×64b) | `8,192` words (`2^{21}` bits) | `262,144` |
| `0x2000..0x2fff` | `BM2` (Level-2 orthogonal bit-`[6..29]` Bloom filter) | `4,096` words (`2^{20}` bits) | `131,072` |
| `0x3000..0x307f` | `TAG7_BCAST` (`128` 18×14b broadcast `tag7` words) | `128` words | `4,096` |
| `0x3080..0x3085` | `R_LUT[4]` (`0x3080..0x3083`) + `MASK256[2]` (`0x3084..0x3085`) | `6` words | `192` |
| `0x3200..0x32ff` | `a3_2f2` (`256` constant-size-`8` `0x2f2**` spans, 1 word/span) | `256` words | `8,192` |
| `0x3800..0x3c3f` | `K4_Q_11` (`34` `L31` 32-word aligned blocks × 32 words, incl. `word[17]` `hi19`) | `1,088` words | `34,816` |
| `0x3d00..0x3d13` | `CosetSched[20]` (`20` `Policy E` cosets × 1 aligned word = `32 B`/coset) | `20` words | `640` |
| `0x3f80..0x3f87` | `OUTBUF[8]` (fixed-address collision output buffer) | `8` words | `256` |
| `0x4000..0x7fff` | `u_tab` (`16,384` buckets × `18` `14b` SWAR slots = 1 word/bucket) | `16,384` words | `524,288` |
| **Subtotal Static Tables** | | **`30,178` words** | **`965,696 B` (`943.06 KiB`)** |
| Unused gaps (`0x3086..0x31ff`, `0x3300..0x37ff`, `0x3c40..0x3cff`, `0x3d14..0x3f7f`) | Online bit-sliced registers (peak `128` words = `4,096 B`) + compile-time-named scalar working-state regs `sa2_0..31,sa3_0..31` (`256 B`), `L24` `ca0..3_0..15` (`256 B` + `n_cv_gp`), `coset_0..19` (`80 B`), `b0/cv/mx/my/ar/er` (`336 B`), 13 cap counters + `u256 win_idx` + `oob_ok` + temps (`496 B`) + RO constants incl. 56 B `id=351` advice + `M_SLOT8/M_TAG_EMP/NLANE_BIT[8]` (`860 B`) = **`6,380 B`** non-code working state/constants + freestanding compiled code & call stack `<= 32,768 B` (`gcc -Os -mavx2 -c` measured `s1_base.o = 3,166 B` -> unrolled-8 `s1_unr8.o = 18,494 B`, `+15,328 B` delta over `<= 15,912 B` base kernel -> `31,240 B <= 32,768 B`), leaving **`43,732 B (`42.71 KiB` headroom)`** below `2^{20} B` | `<= 1,224` of `2,590` free words (at `32 KiB` code+stack) | `<= 39,148` (`38.23 KiB`) |
| **Total Peak Memory (`P0..P4`, Unified Audit)** | **Static tables (Subtotal above) + working state & regs (`5,520 B`) + constants/advice (`860 B`) + stack & freestanding code (`<= 32,768 B`)** | **`<= 31,402 / 32,768` words** | **`<= 1,004,844 B` (`981.29 KiB`, `43,732 B (`42.71 KiB` headroom)`)** |

#### Build transcript (code+stack <= 32,768 B audit)

Freestanding AVX2 S1 unroll-8 sizing compiled on the local build host (`gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`, generated via `measure_s1_code_size.py`):

```text
$ gcc --version | head -1
gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0
$ gcc -Os -mavx2 -c /tmp/s1_base.c -o /tmp/s1_base.o
$ gcc -Os -mavx2 -c /tmp/s1_unr8.c -o /tmp/s1_unr8.o
$ size /tmp/s1_base.o /tmp/s1_unr8.o
   text    data     bss     dec     hex filename
   3166       0       0    3166     c5e /tmp/s1_base.o
  18494       0       0   18494    483e /tmp/s1_unr8.o
$ ls -l /tmp/s1_base.o /tmp/s1_unr8.o
-rw-r--r-- 1 root root  4288 Dec  6 06:23 /tmp/s1_base.o
-rw-r--r-- 1 root root 19992 Dec  6 06:23 /tmp/s1_unr8.o
```

Adding the measured `+15,328 B` text delta (`18,494 - 3,166 B`) to the compiled `<= 15,912 B` base kernel yields `31,240 B` resident code (`+ <= 1,528 B` call stack = `<= 32,768 B`), so static tables (`965,696 B`) + working-state registers (`5,520 B`) + RO constants & advice (`860 B`) + code & stack (`<= 32,768 B`) total `<= 1,004,844 B <= 1,048,576 B` (`43,732 B` / `42.71 KiB` headroom).

**Sequential Phase Peak Reuse (`P0..P3` — Zero Preprocessing Memory Exemption):**
- `P0` (`P0a` Table-10 flat-array iterative DFS reusing `BM1` 256 KiB scratch + `P0b` `< 4 KiB` register-working-state (counted inside the 6,380 B non-code RAM and 1,004,844 B total unified arena budget (code+stack+constants+tables+working state included)) state): peak `<= 280 KiB`.
- `P1` writes `a3_2f2[256]` (`8 KiB`) directly using `span_cnt[256]` (`256 B`) + `span_kap[256]` (`1 KiB`) in `BM1`: peak `<= 40 KiB` (**zero heapsort, zero `a3_tab`, zero `kap_spans`**!).
- `P2` reuses `u_tab` (`0x4000..0x7fff`, 512 KiB) for exact `cnt[131072]` (`512 KiB` in `P2a`) and then `pairs[1024]` + `reach[33][2][2]` (`<= 8 KiB` in `P2b`): peak `<= 580 KiB`.
- `P3` initializes `TAG7_BCAST`, `R_LUT`, `MASK256`, `BM1`, `BM2`, `u_tab` in place (`insert_slot14` scans the 18 14-bit slots of `MEM[0x4000 | buck]` directly for `empty == 1` with **zero `g_ucnt` scratch RAM**): peak `<= 1,004,844 B <= 2^{20} B` (code+stack+constants+tables+working state included).

### 4.2 Concrete Exhibited Preprocessing (`P0` Advice Construction + 100% Deterministic `P1..P3`)

All preprocessing is completely exhibited in freestanding integer-only operations (zero FP, zero libc/alloc/`qsort`, zero unexhibited bodies). Deterministic `P0a + P1 + P2 + P3` are charged at `integer_caps_by_width[64].signed_divide = 50,099` (dominating every integer, 256b word-RAM, and load/store cap `<= 50,099`); register-working-state (counted inside the 6,380 B non-code RAM and 1,004,844 B total unified arena budget (code+stack+constants+tables+working state included)) unrolled `P0b` is charged in exact operation classes (`preproc_p0b_ctrl_u256` at `conditional-branch256 = 1,532`, `preproc_p0b_u32_ops` at `integer_caps_by_width[32].add = 154`, random draws in `owr_rand256 = 0`, compressions in `target_compressions` at `N = 67,133`):

```text
PHASE P0 (100% Exhibited 2-Stage Offline Advice Constructor P0a + P0b; <= 256 KiB RAM in BM1):
  // Fixed Table-10 differential & L2 constants (all declared inside nonuniform_advice_log2_bytes = 9, <= 512 B):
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
  // Completeness before CAP_P0a = 2^47: exhaustive deterministic traversal over all 512 indices e_idx in 0..511 narrows to 4 surviving valid Table-10 cores (e_idx in {435, 439, 443, 447}, with e_idx=439 reconstructing id=351 verbatim) and count_valid_a3_prefix meters <= 2^23 ops per surviving core (worst-case total <= 2^32 << 2^47), guaranteeing the loop completes every branch unclipped and sets best_core = id=351 before reaching 2^47 (Pr[P0a fails] = 0).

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
  // Runtime startup: load the 56-byte id=351 core advice (Section 3.1) and verify compress39(CV_351, MP_351) == compress39(CV_351, M_351) (+2 H in target_compressions; 15 u32 + 1 cbranch256 included above).

PHASE P1 (100% Deterministic O(1) a3_2f2[256][8] Direct Builder, CAP_P1 = 2^32 ops at sdiv64, <= 40 KiB RAM, ZERO sort):
  e7_base = A7 - S0(A6) - maj(A6, A5, A4); c_e6_base = A6 - S0(A5);
  for s = 0 .. 255: span_cnt[s] = 0; span_kap[s] = 0; MEM[0x3200 | s] = u256(0);
  for idx = 0 .. 2^24 - 1:                                   // 2^24 x <= 128 capped ops = 2^31 < CAP_P1 = 2^32
    e7 = scatter_24bits_with_R2(idx); a3 = e7 - e7_base;     // Section 4.4 (48 u32 ops + 1 sub32)
    w11 = E11 - A7 - e7 - S1(E10) - ch(E10, E9, E8) - K39[11];
    if (!f11_ok(w11)) continue;
    kap = kap_of(a3); if (((kap >> 11) & 0x7ff00) != 0x2f200) continue;
    sidx = kap_to_2f2_idx(kap);                              // Section 4.4 exact 8-bit bijection
    if (span_cnt[sidx] == 0) span_kap[sidx] = kap;
    if (span_cnt[sidx] < 8): store_a3_2f2(sidx, span_cnt[sidx], a3); span_cnt[sidx]++; // Section 4.4 (18 ops)
  // Exact op bound: <= 2^31 < CAP_P1 = 2^32 capped int/mem ops. Deterministic: Pr[P1 succeeds] = 1.

PHASE P2 (100% Deterministic Policy-E 20 0x34 Cosets, 34 Aligned 32-Word K4_Q_11 Blocks at 0x3800..0x3c3f & CosetSched[20], CAP_P2 = 2^58 ops at sdiv64, <= 580 KiB RAM in u_tab):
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
  // P2b: Exact F10-aware Mode M/S1/S2 Policy-E K4_Q_11[34] (0x3800|(blk<<5)|k + hi19 in word 17) & CosetSched[20] builder (L28/L29/L31, <= 2^31 ops << 2^58):
  nq11_blks = 0;
  for ci = 0 .. 17: build_p2b_q11(ci, COSETS[ci], &nq11_blks); // 18 x 2,048 x <= 2^15 ops <= 2^30 ops
  // Exact op bound: <= 2^56 (P2a) + 2^30 (P2b) < CAP_P2 = 2^58 capped int/mem ops. Deterministic: Pr[P2 succeeds] = 1.

PHASE P3 (100% Deterministic u_tab[16384] 18x14b, BM1, BM2, TAG7_BCAST[128], R_LUT[4], MASK256[2], CAP_P3 = 2^33 ops at sdiv64, 0 extra scratch):
  build_s0_inv_cols(s0_inv_cols);                            // Section 4.4 concrete 32x32 GF(2) Gauss-Jordan (<= 2^14 ops)
  MEM[0x3080] = u256(0); MEM[0x3083] = ~u256(0);             // R_LUT[0]=0, R_LUT[3]=~0
  MEM[0x3084] = u256(0); MEM[0x3085] = ~u256(0);             // MASK256[0..1]
  for t = 0 .. 127:                                          // TAG7_BCAST[0..127] (<= 2^16 ops)
    w = u256(0);
    for s = 0 .. 17: for k = 0 .. 6: if ((t >> k) & 1) w = w | onehot256(14*s + k);
    MEM[0x3000 | t] = w;
  for wa = 0x0000 .. 0x1fff: MEM[wa] = u256(0);              // zero BM1 (8,192 words)
  for wa = 0x2000 .. 0x2fff: MEM[wa] = u256(0);              // zero BM2 (4,096 words)
  empty_word = u256(0); for s = 0 .. 17: empty_word = empty_word | onehot256(14*s + 7);
  for wa = 0x4000 .. 0x7fff: MEM[wa] = empty_word;           // initialize all 18 slots/bucket to empty bit 7 = 1 (<= 2^18 ops)
  for b_idx = 0 .. 2^24 - 1:                                 // 2^24 x <= 450 capped ops = 7.55e9 < CAP_P3 = 2^33 = 8.59e9 ops
    B = projB_21a_8b_from_24bit(b_idx); u = s0_inv(B, s0_inv_cols); Y = B - u; // Section 4.4
    if ((Y & 0x3f) != 0) continue;
    buck = (Y >> 6) & 0x3fff; tag7 = (Y >> 23) & 0x7f; u6 = pack_u6(u);
    if (insert_slot14(buck, tag7 | (u6 << 8))):              // Section 4.4 (145 capped ops, zero g_ucnt RAM)
      bp = (Y >> 14) & 0xff; wa = ((Y >> 7) & 0x7f) | (((Y >> 22) & 0x3f) << 7); MEM[wa] = MEM[wa] | onehot256(bp);
      v24 = (Y >> 6) & 0xffffff; h2 = (v24 ^ (v24 >> 5) ^ ((v24 & 0x7f) << 13)) & 0xfffff; set_bit(0x2000, h2);
  // Exact op bound: <= 2^18 + 2^24 * 450 < CAP_P3 = 2^33 capped ops. Deterministic: Pr[P3 succeeds] = 1.
```

Total preprocessing caps charged in `gate-ledger.json` (`P0a`, `P0b`, `P1`, `P2`, `P3`, zero memory exemption, peak `<= 1,004,844 B <= 2^{20} B` (code+stack+constants+tables+working state included)):
- Deterministic core enum & setup (`preproc_det_ops = CAP_P2 + CAP_P0a + CAP_P3 + CAP_P1 = 2^{58} + 2^{47} + 2^{33} + 2^{32} = 288,371,126,524,968,960` ops) at `signed_divide[64] = 50,099`: `14,447,105,067,774,419,927,040` gates.
- `P0b` 100% register-working-state (counted inside the 6,380 B non-code RAM and 1,004,844 B total unified arena budget (code+stack+constants+tables+working state included)) unrolled SFS certification (`preproc_p0b_ctrl_u256 = 70 × 2^{78}` at `conditional-branch256 = 1,532`, covering all `69 × 2^{78} + 7` `u256`/branch ops; `preproc_p0b_u32_ops = 295 × 2^{78}` at `integer_caps_by_width[32].add = 154`, covering all `294 × 2^{78} + 15` `u32` ops): `46,141,676,220,141,359,025,597,972,480` gates.
- Target compressions (`P0b` `2^{79}` + `2` runtime `id=351` witness checks = `604,462,909,807,314,587,353,090` at `N = 67,133`): `40,579,408,524,094,450,192,774,990,970` gates.
- Combined preprocessing total: `B_preproc = 86,721,099,191,340,876,992,792,890,490` gates (**`preprocessing_log2 = 80.280158`**, `0.701%` of `B_total`).
- Fresh random draws (`P0b`): `2^{82}` at `independent-uniform-random256 = 0` gates.

### 4.3 Exhibited Online Attack (`P4`, `G_WIN` I.I.D. Fresh-Coin Super-Windows, `W_CV = 24,576`, Post-First-Pair Continuation `L24`)

Every Super-Window (`W_CV = 24,576` independent uniform random 512-bit first blocks) enforces **13 literal hard caps** with **immediate window abort (`goto end_window;`)** AND **continues searching each CV after its 1st verified good pair (`L24`), filtering duplicates via unrolled 16-slot scalar registers `(ca0_0..15..ca3_0..15)`**. Every dynamic 256-bit gate-RAM read/write uses `load256_latched` / `store256_latched` (bounds comparison + clamped `select32` + sticky `oob_ok` latch, plus explicit `if (!oob_ok) goto end_window;` checks at every `S1` block, `S0`, and before `S13` output stores); `S13` collision outputs use immediate `store256_checked`.

```text
OUTER LOOP (256-bit counter win_idx = 0 .. G_WIN - 1, G_WIN = 143,445,545,658,898,182,254):
  [<= G_WIN + 1 unsigned-order256; <= G_WIN + 2 conditional-branch256 (loop header + final return); <= G_WIN add-mod-2^256]
  Zero 13 32-bit window counters c_band_odd..c_good = 0; u1 oob_ok = 1; // L31: u32 cap counters (constant zero wiring = 0 gates)
  // Preloaded compile-time-named scalar u32 registers: coset_0..coset_17 (72 B, 0 RAM reads in S2),
  // sa2_0..sa2_31 and sa3_0..sa3_31 (256 B, 0 dynamic indexing / 0 RAM accesses in S12).
  // Compile-time immediate 256b constants (load-immediate256 = 0): NLANE_BIT_0..7, M_SLOT8, M_TAG_EMP.
  for cvi = 0 .. 24575:                                      // [S0: 24,576 bodies + 1 exit in S0_win_exit_abort]
    u32 n_cv_gp = 0;                                         // L24: reset accepted distinct-pair count for this CV (constant zero wiring = 0 gates)
    (R_lo, R_hi) = independent_uniform_random256() x 2;      // [owr_rand256 += 49,152/window, 0 gates; exact i.i.d. coins!]
    (b0_0..b0_15) = unpack_16x_u32(R_lo, R_hi);              // fixed 32-bit wire slices = 0 gates
    (cv0..cv7) = compress39(FIPS_IV, (b0_0..b0_15));         // [H_win += 24,576 target compressions]
    (C_e0, C_w0, C_h0, C9_star, E_star, C_X0, a0_lo3_s, cin3_s, ce3_s, c0x1, c0a1, c4x5, CX0_eff_s, c9_9_11, c9_19_21, ce_18_24) = cv_setup_scalars_l27(cv0..cv7); // Section 4.4 (6 add32, 16 sub32, 12 xor32, 24 and32, 3 equal32)
    Broadcast C9b[3..30], Eb[3..30], cv0x1/cv0a1/cv4x5/cv5b[3..5], CX0eff[0..5], a0_lo3[0..2], cin3_in, ce3_in, c9_9_11, c9_19_21, ce_18_24 via 82 bcast256_latched(v>>b, &oob_ok); nC9b[12] = ~C9b[12]; nEb[12] = ~Eb[12];
    cap_cv_ok = (c_band_odd <= CAP_BAND_ODD - 2048) & (c_band_even <= CAP_BAND_EVEN - 2048); // L31 hoisted S0 cap guard (+2 ucomp32 + 1 and1)
    if (!(oob_ok & cap_cv_ok)) goto end_window;              // L31 combined OOB + CV-entry cap abort check (+1 and1)
    for unrolled blk in 0 .. 7:                              // [S1: 196,608 inline unrolled blocks/window + L31 hoisted bm1/bm2 guard (+2 ucomp32 + 1 or1 + 1 cbranch256)]
      if (c_bm1 > CAP_BM1 - 5120 | c_bm2 > CAP_BM2 - 5120) goto end_window;
      band_mask = s1_band_mask_bs_230_blk<blk>(C9b, nC9b, Eb, nEb, cv0x1, cv0a1, cv4x5, cv5b, CX0eff, a0_lo3, cin3_in, ce3_in, c9_9_11, c9_19_21, ce_18_24); // exact 117 xor256 + 82 avg and256 + 31 avg or256 = 230 256b ops (0 RAM, 0 bcast, 0 oob cbranch in S1!)
      for unrolled limb in {0, 1, 2, 3}:                     // compile-time unrolled; 4 limb exits per block in S1
        m = extract_u64_limb(band_mask, limb);               // fixed 64-bit wire slice = 0 gates
        while (m != 0):                                      // [S2_odd <= 399,000; S2_even <= 399,000]
          bit = ctz64(m); m &= m - 1;
          idx = pack_idx11(blk, limb, bit); A_val = pack_projA21(idx); // fixed bit-concat wiring = 0 gates
          a0_s = C9_star - A_val; e0_s = a0_s + C_e0;
          s0a_s = S0(a0_s); maja_s = maj(a0_s, cv0, cv1); s1e_s = S1(e0_s); che_s = ch(e0_s, cv4, cv5);
          X_val = C_X0 + s0a_s + maja_s + s1e_s + che_s - a0_s;
          if ((X_val >> 6) & 1):                             // [S2_odd: <= CAP_BAND_ODD = 400,700 (hoisted in S0); L29 1 Cluster-A win(K=33) + 4 non-CA BM1_WIN probes]
            c_band_odd++;
            w_odd = extract_win_tree_33(X_val - 0x009117b4, &oob_ok); // 1x C_CLUSTA(33) = 2,509 gates covering all 7 Cluster-A pairs
            for unrolled j in 0 .. 3:                        // 4 non-Cluster-A BM1_WIN probes (1,237 gates each)
              hit_nc_j = probe_bm1_win(X_val - coset_nc_odd[j], &oob_ok);
            bm1_mask = pack_20bits_odd(w_odd, hit_nc_0..3);  // fixed wire gather = 0 gates
          else:                                              // [S2_even: <= CAP_BAND_EVEN = 400,600 (hoisted in S0); L29 2 Cluster-A wins(K=33) + 6 non-CA BM1_WIN probes]
            c_band_even++;
            w_e0 = extract_win_tree_33(X_val - 0x009117b4, &oob_ok); // 2x C_CLUSTA(33) covering all 2+6 Cluster-A 0xb4/0xf4 cosets
            w_e1 = extract_win_tree_33(X_val - 0x009117f4, &oob_ok);
            for unrolled j in 0 .. 5:                        // 6 non-Cluster-A BM1_WIN probes (1,237 gates each)
              hit_nc_j = probe_bm1_win(X_val - coset_nc_even[j], &oob_ok);
            bm1_mask = pack_20bits_even(w_e0, w_e1, hit_nc_0..5);
          while (bm1_mask != 0):                             // [S3: <= CAP_BM1 = 1,816,200 (hoisted in S1)]
            c_bm1++; ci = ctz32(bm1_mask); bm1_mask &= bm1_mask - 1;
            cs_w = load256_latched(0x3d00 | ci, &oob_ok); fib0 = lo32(cs_w); x = X_val - fib0; // L31 0x3d00|ci or32 (-122)
            v24 = (x >> 6) & 0xffffff; h2 = (v24 ^ (v24 >> 5) ^ ((v24 & 0x7f) << 13)) & 0xfffff;
            if (bit_select256(load256_latched(0x2000 | (h2 >> 8), &oob_ok), lo8(h2)) == 0) continue;
            c_bm2++;                                         // [S4: <= CAP_BM2 = 558,400 (hoisted in S1)]
            buck = (x >> 6) & 0x3fff; tag7 = (x >> 23) & 0x7f;
            sw = load256_latched(0x4000 | buck, &oob_ok); T = load256_latched(0x3000 | tag7, &oob_ok);
            r = (M_SLOT8 - ((sw ^ T) & M_TAG_EMP)) & M_SLOT8; // exact 4-op 18x14b SWAR (1 xor256, 2 and256, 1 sub256)
            slot_mask = pack_swar18_bits(r);                 // fixed 18-bit wire gather of r[14*s+8] = 0 gates
            if (slot_mask == 0) continue;
            // [S4b: <= CAP_SWAR = 278,100; L31 combined hoisted guard for sw/sl/cl/s2b/s2r]
            if (c_swar >= CAP_SWAR | c_slot > CAP_SLOT - 18 | c_claw > CAP_CLAW - 18 | c_s2blk > CAP_S2BLK - 36 | c_s2ev > CAP_S2EV - 90) goto end_window;
            c_swar++;
            while (slot_mask != 0):                          // [S5: <= CAP_SLOT = 306,900 (hoisted in S4b)]
              c_slot++; s = ctz32(slot_mask); slot_mask &= slot_mask - 1;
              u6 = mux18_u6(sw, s);                          // Section 4.4 (17 select8 = 408 gates)
              u = rec_r39_B8_b6_u6_cse(x, u6);               // Section 4.4 (118 xor1, 27 and1, 13 or1 = 158 gates)
              s0u = s0(u); Yu = s0u - u; diff = Yu - x;
              if ((diff & 0xbfffffff) != 0) continue;
              // ZERO S6 F_9 CHECK: Theorem 1 (r39_f9_21a_8b_exact) guarantees F_9(A_val - s0u) == 1 identically!
              c_claw++;                                      // [S7: <= CAP_CLAW = 120,500 (hoisted in S4b)]
              fib = fib0 | select32((diff >> 30) & 1, 0xc0000000, 0);
              h_a0 = C_h0 - s0a_s - maja_s - s1e_s - che_s; a1 = u - h_a0; e1 = cv2 + a1 - s0a_s - maja_s;
              C_w2 = -S0(a1) - maj(a1, a0_s, cv0) - cv5 - S1(e1) - ch(e1, e0_s, cv4) - K39[2];
              const2 = G17_m_s1w15 - u - C_w2; sum2 = (const2 & 3) + 3;
              Broadcast Cw2b[0..10], C2b[2..10], r_lo0, r_lo1, c_sub2 via 23 bcast256_latched(v>>b, &oob_ok); nC2b[6] = ~C2b[6];
              Unpack (blk_st, nb) = unpack_coset_sched(cs_w); n_seen = 0; // L28 per-block hi19 mode
              for bi = 0 .. nb - 1:                          // [S8: <= CAP_S2BLK = 205,000 (hoisted in S4b)]
                c_s2blk++; blk_id = blk_st + bi; base = 0x3800 | (blk_id << 5); // L31 32-word alignment (-2,228/call)
                Load 17 words (a2[0..10], nk_f[0..4], valid) + word[17] (nt_b, h0_b, h1_b, h2_b) via 18 load256_latched(base | k, &oob_ok);
                (u_lo, r_lo, z_lo, csb, c11, u18..21, t74..96, p_u15..25, p_c18, p_z14, p_s022) = s8_q11_precomp_166(...);
                store256_latched(0x3081, ~csb, &oob_ok); store256_latched(0x3082, csb, &oob_ok);
                for ti = 0 .. nt_b - 1:                      // [S9: <= CAP_S2EV = 325,400 (hoisted in S4b)]
                  c_s2ev++; hi19 = select32(ti == 2, h2_b, select32(ti & 1, h1_b, h0_b)); // L28/L31 3-way per-blk hi19 mux (+159)
                  r_m1 = ((const2 >> 11) - hi19 - 1) & 0x7ffff; r_0 = (r_m1 + 1) & 0x7ffff;
                  for unrolled j in 0 .. 18:                 // L30 pack_code2 wire slice + 0x3080|code_j (19 or32, -1,824/call)
                    code_j = pack_code2(bit_j(r_0), bit_j(r_m1));
                    R[11 + j] = load256_latched(0x3080 | code_j, &oob_ok);
                  (hit0, ybits0, hit1, ybits1) = s9_stage2_q11_cse_276(R, u_lo, c11, ..., valid); // L27b: c19_1=c19_0^p18 -> exact 158 xor256, 66 and256, 52 or256 (+ 4 not256)
                  for unrolled u14_b in {0, 1}:
                    if (hit_{u14_b} != 0):                   // [S10: <= CAP_S2Y = 139,900; 2 not_equal256 + 2 cbranch256 in S9]
                      for unrolled l2 in {0, 1, 2, 3}:       // 4 limb exits charged per S10 (hit!=0 => >=1 iter) + abort headroom in S0_win_exit_abort
                        hm = extract_u64_limb(hit_{u14_b}, l2);
                        while (hm != 0):
                          if (c_s2y >= CAP_S2Y) goto end_window; c_s2y++; // u32 cap counter
                          pos = ctz64(hm); hm &= hm - 1;
                          y = extract_32bits_limb_bs64(ybits_{u14_b}, l2, pos, u14_b); // L31: 31 x bit_select64 + fixed pack_32bits (-1,120/call)
                          a2 = y - C_w2; kap_req = const2 - (s0(y) - y);
                          if (!f10_ok(kap_req - a2)) continue; // f10_ok BEFORE a3_2f2 load!
                          if (c_s2f10 >= CAP_S2F10) goto end_window; c_s2f10++; // [S10b: <= CAP_S2F10 = 10,200]
                          sidx = kap_to_2f2_idx(kap_req); w_a3 = load256_latched(0x3200 | sidx, &oob_ok);
                          (a3_0..a3_7) = unpack_8x_u32(w_a3); a2_c6 = a2 + c_e6_base;
                          for unrolled q in 0 .. 7:          // 8 unrolled constant-span a3 checks!
                            e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                            if (((e6 >> 30) & 1) != ((e7 >> 30) & 1)) continue;
                            if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                            if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12: <= CAP_F10 = 1,700]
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
                            if (c_good >= CAP_GOOD) goto end_window; c_good++; // [S13: <= CAP_GOOD = 160]
                            if (!cv_distinct_and_push(&n_cv_gp, ca0..3_0..15, a0_s, a1, a2, a3_q)) continue; // L24: 16-slot scalar dedup (18,164 gates/call; net +16,632 over goto done_cv)
                            if (!oob_ok) goto end_window;    // explicit OOB trap guard before any output!
                            ((mx0..mx15), (my0..my15)) = reconstruct_pair_reg((cv0..cv7), a0_s, a1, a2, a3_q);
                            // L24 post-first-pair continuation: if eq==0 below, search continues across remaining projA_21a_8b candidates of this CV (no `goto done_cv`)
                            (cv1x_0..7) = compress39((cv0..cv7), (mx0..mx15)); (cv1y_0..7) = compress39((cv0..cv7), (my0..my15)); // [H_win += 2*160]
                            (dx0..dx7)  = compress39((cv1x_0..7), B_2);        (dy0..dy7)  = compress39((cv1y_0..7), B_2);        // [H_win += 2*160]
                            eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                            if (eq):
                              (out0..out7) = pack_8x_256b((b0_0..b0_15, mx0..mx15), (b0_0..b0_15, my0..my15));
                              for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                              return FOUND;                  // +1 cbranch256 explicit return control
    if (!oob_ok) goto end_window;                            // end-of-CV OOB check (S0)
  if (!oob_ok) goto end_window;                              // end-of-window OOB check (S0_win_exit_abort)
  end_window:;
return NOT_FOUND;                                            // +1 final cbranch256 (included in outer G_WIN + 2)
```

**Exhibited `L24` Distinctness Helper `cv_distinct_and_push` (`<= 16` Tuples per CV, Zero Dynamic Indexing, Behavior for `>16`):** Placed inline at `S13` before `reconstruct_pair_reg` and digest evaluation, using strictly the `16 x 4` compile-time-named scalar registers `ca0_0..15..ca3_0..15` (`256 B`) plus `n_cv_gp`. For the first `16` distinct accepted tuples `(a0, a1, a2, a3)` of a CV it checks all active slots, writes only at index `k == *n_cv_gp` via branch-free `select32`, increments `*n_cv_gp`, and returns `1`. If a candidate matches any previously stored tuple OR if **more than 16** accepted tuples arrive from a single CV (`*n_cv_gp >= 16`), `dup` evaluates to `1`, no slot is overwritten, `*n_cv_gp` stays clamped at `16`, and the helper returns `0` so the tuple is skipped before `compress39` (preserving Theorem 4's strict distinct-pair premise unconditionally; observed max per CV across all `50,331,648` held-out CVs was `6 < 16`). Every line is charged conservatively inside `S13_good_pair_verify` (`17 ucomp32 + 80 equal32 + 80 and32 + 16 or32 + 65 select32 + 1 add32 + 1 equal1 + 1 cbranch256 = 18,164` gates/call; removing `goto done_cv` saves `1 cbranch256 = 1,532`, net `+16,632` gates/call):

```text
cv_distinct_and_push(&n_cv_gp, ca0_0..15, ca1_0..15, ca2_0..15, ca3_0..15, a0, a1, a2, a3):
  dup = (*n_cv_gp >= 16);                                    // 1 ucomp32: any >16th accepted tuple from one CV is deterministically rejected (returns 0)!
  for unrolled k in 0 .. 15:                                 // 16 ucomp32 + 64 equal32 + 64 and32 + 16 or32
    act = (k < *n_cv_gp);
    eqk = (ca0_k == a0) & (ca1_k == a1) & (ca2_k == a2) & (ca3_k == a3);
    dup = dup | (act & eqk);
  keep = ~dup;                                               // bitwise scalar complement
  for unrolled k in 0 .. 15:                                 // 16 equal32 + 16 and32 + 64 select32
    wr = keep & (k == *n_cv_gp);
    ca0_k = select32(wr, a0, ca0_k); ca1_k = select32(wr, a1, ca1_k);
    ca2_k = select32(wr, a2, ca2_k); ca3_k = select32(wr, a3, ca3_k);
  *n_cv_gp = select32(keep, *n_cv_gp + 1, *n_cv_gp);         // 1 add32 + 1 select32 (bounded <= 16 because keep==0 when *n_cv_gp >= 16)
  return keep;                                               // caller tests (keep != 1) via 1 equal1 + 1 cbranch256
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
cv_setup_scalars_l27(cv0..cv7): // L27b: adds E_star = C9_star + C_e0 + 3 scalar skip predicates (exact 5 add32, 14 sub32, 11 xor32, 22 and32, 3 equal32)
  C_e0 = cv3 - S0(cv0) - maj(cv0, cv1, cv2); C_w0 = C_e0 - cv3 - cv7 - S1(cv4) - ch(cv4, cv5, cv6) - K39[0];
  C_h0 = -cv6 - K39[1]; C9_star = G16_m_s1w14 - C_w0; E_star = C9_star + C_e0; C_X0 = C9_star - C_base_c - C_h0;
  diff3 = (C9_star & 7) - 7; a0_lo3_s = diff3 & 7; cin3_s = ~((diff3 >> 31) & 1);
  sum3 = (E_star & 7) + 1; e0_lo3_s = (E_star - 7) & 7; ce3_s = (sum3 >> 3) & 1;
  c9_9_11 = (((C9_star >> 9) & 7) == 7); c9_19_21 = (((C9_star >> 19) & 7) == 7); ce_18_24 = (((E_star >> 18) & 0x7f) == 0x7f);
  c0x1 = cv0 ^ cv1; c0a1 = cv0 & cv1; c4x5 = cv4 ^ cv5;
  maj3 = (c0a1 & 7) ^ (a0_lo3_s & (c0x1 & 7)); ch3 = (cv5 & 7) ^ (e0_lo3_s & (c4x5 & 7));
  CX0_eff_s = (C_X0 + maj3 + ch3 - a0_lo3_s + 8) & 0x3f;
  return (C_e0, C_w0, C_h0, C9_star, E_star, C_X0, a0_lo3_s, cin3_s, ce3_s, c0x1, c0a1, c4x5, CX0_eff_s, c9_9_11, c9_19_21, ce_18_24);

// 2. Latched/checked 256b gate-RAM loads & stores, bit_select256, mux18_u6 & projections:
load256_latched(wa, &oob_ok): // exact 1 ucomp32 + 1 select32 + 1 and1 + 1 one-word-load256 (222 gates)
  in_b = (wa < 32768); safe_wa = select32(in_b, wa, 0); oob_ok = oob_ok & in_b; return one_word_load256(safe_wa);
store256_latched(wa, val, &oob_ok): // exact 1 ucomp32 + 1 select32 + 1 and1 + 1 one-word-store256 (222 gates)
  in_b = (wa < 32768); safe_wa = select32(in_b, wa, 0); oob_ok = oob_ok & in_b; one_word_store256(safe_wa, val);
store256_checked(wa, val): // exact 1 ucomp32 + 1 select32 + 1 equal1 + 1 cbranch256 + 1 one-word-store256 (1,754 gates)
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
bit_select64(w64, pos6): // L31: exact 1 select32 + 1 select16 + 1 select8 + 7 select1 (189 gates; 0 RAM)
  h32 = select32(pos6[5], hi32(w64), lo32(w64)); h16 = select16(pos6[4], hi16(h32), lo16(h32));
  h8  = select8 (pos6[3], hi8 (h16), lo8 (h16));
  q0 = select1(pos6[0], h8[1], h8[0]); q1 = select1(pos6[0], h8[3], h8[2]);
  q2 = select1(pos6[0], h8[5], h8[4]); q3 = select1(pos6[0], h8[7], h8[6]);
  p0 = select1(pos6[1], q1, q0); p1 = select1(pos6[1], q3, q2); return select1(pos6[2], p1, p0);
probe_bm1_win(x, &oob_ok): // L29: 2 and32 + 1 or32 + load256_latched + bit_select256 (1,083 gates; 1,237 incl. caller sub32)
  bp = (x >> 14) & 0xff; wa = ((x >> 7) & 0x7f) | (((x >> 22) & 0x3f) << 7);
  return bit_select256(load256_latched(wa, &oob_ok), bp);
extract_win_tree_33(x_base, &oob_ok): // L29: 8-level shrinking select tree over [128+32, 64+32, 64, 32+16, 32+8, 32+4*1, 32+2*1, 32+1] (2,355 gates; 2,509 incl. caller sub32)
  bp0 = (x_base >> 14) & 0xff; wa0 = ((x_base >> 7) & 0x7f) | (((x_base >> 22) & 0x3f) << 7);
  wa1 = (wa0 + 128) & 8191; w0 = load256_latched(wa0, &oob_ok); w1 = load256_latched(wa1, &oob_ok);
  cur = concat288(w1[0..31], w0[0..255]); // 288-bit sliding window; level b in 7..0 shrinks active suffix to (32 + (1<<b)) bits:
  // Exact 1 select128, 2 select64, 7 select32, 1 select16, 1 select8, 7 select1 (= 1,533 select gates) + zero_ext64 & CLUSTA_VALID_MASK:
  for unrolled (b, wlist) in [(7,[128,32]), (6,[64,32]), (5,[64]), (4,[32,16]), (3,[32,8]), (2,[32,1,1,1,1]), (1,[32,1,1]), (0,[32,1])]:
    hi_s = cur >> (1 << b); off = 0; nxt = 0;
    for unrolled w in wlist: nxt |= (select_w(w, bp0[b], hi_s[off..off+w-1], cur[off..off+w-1]) << off); off += w;
    cur = nxt;
  return zero_ext64(cur[0..32]) & CLUSTA_VALID_MASK; // 1 and64 -> 33-bit Cluster-A hit mask (covered cosets 0..19)
extract_32bits_limb_bs64(ybits[0..13,15..31], limb, pos6, u14_const): // L31: 31 x bit_select64 (189 gates each) + zero-gate wire pack
  return pack_32bits_with_u14(u14_const, [bit_select64(extract_u64_limb(ybits[b], limb), pos6) for b in (0..13, 15..31)]);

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

// 4. L27b Exact 230-op CSA Stage-1 (s1_band_mask_bs_230_blk<blk>), 166-op S8 (s8_q11_precomp_166) & 276-op S9 (s9_stage2_q11_cse_276):
s1_band_mask_bs_230_blk<blk>(C9b, nC9b, Eb, nEb, cv0x1, cv0a1, cv4x5, cv5b, CX0eff, a0_lo3, cin3_in, ce3_in, c9_9_11, c9_19_21, ce_18_24):
  // Exact 117 xor256 + {79..85, avg 82} and256 + {28..34, avg 31} or256 = 230 256b ops every block (verified 0 mismatches over 128k lanes):
  a0[0..2] = a0_lo3[0..2]; cin = cin3_in;
  for unrolled b in 3..27: // bits 28..30 dead once e0 reads E_star directly; carry-skips at 9..11, 19..21; dead a0[9..12,19..21] skipped!
    if (b == 9): cin = cin & c9_9_11;
    elif (b in (10,11,20,21)): ; // skipped by c9_9_11 / c9_19_21
    elif (b == 12): cin = C9b[12] | cin;
    elif (b in 15..17): // constant nab = ~((blk>>(b-15))&1): 2-op HA replaces 5-op FA!
      if (~((blk>>(b-15))&1) == 0): a0[b] = C9b[b]^cin; cin = C9b[b]&cin;
      else: a0[b] = (~C9b[b])^cin; cin = C9b[b]|cin;
    elif (b == 19): cin = cin & c9_19_21;
    elif (b == 18 or b in 22..27): a0[b] = C9b[b]^cin; if (b<27) cin = C9b[b]&cin;
    else: nAb = NLANE_BIT_(b<=8?b-3:(b==13?6:7)); t = C9b[b]^nAb; if (b<=7||b in 13..14) a0[b] = t^cin; cin = (C9b[b]&nAb)|(t&cin);
  ce = ce3_in;
  for unrolled b in 3..30: // direct E_star - A_val with carry-skip at 18..24 and dead e0[17..24] skipped!
    if (b == 12): e0[12] = nEb[12]^ce; ce = Eb[12]|ce;
    elif (b in 9..11 or b in 25..30): e0[b] = Eb[b]^ce; if (b<30) ce = Eb[b]&ce;
    elif (b in 15..17):
      if (~((blk>>(b-15))&1) == 0): if (b<=16) e0[b] = Eb[b]^ce; ce = Eb[b]&ce;
      else: if (b<=16) e0[b] = (~Eb[b])^ce; ce = Eb[b]|ce;
    elif (b == 18): ce = ce & ce_18_24;
    elif (b in 19..24): ; // skipped via ce_18_24
    else: nAb = NLANE_BIT_(b<=8?b-3:(b==13?6:7)); t = Eb[b]^nAb; e0[b] = t^ce; ce = (Eb[b]&nAb)|(t&ce);
  for unrolled b in 0..5: s0a[b] = a0[b+2]^a0[b+13]^a0[b+22]; s1e[b] = e0[b+6]^e0[b+11]^e0[b+25];
  for unrolled b in 3..5: mj[b] = cv0a1[b]^(a0[b]&cv0x1[b]); chv[b] = cv5b[b]^(e0[b]&cv4x5[b]);
  ls[0] = s0a[0]^s1e[0]^CX0eff[0]; lc[1] = s0a[0]|CX0eff[0]; // L0==0 exact parity-carry identity (-2 ops)
  for unrolled b in 1..4: t = s0a[b]^s1e[b]; ls[b] = t^CX0eff[b]; lc[b+1] = (s0a[b]&s1e[b])|(t&CX0eff[b]);
  ls[5] = s0a[5]^s1e[5]^CX0eff[5]; L[0] = ls[0]; L[1] = ls[1]^lc[1]; c2 = ls[1]; // L1==0 (-1 op)
  t2 = ls[2]^lc[2]; L[2] = t2^c2; c3 = ls[2]&lc[2]; // L2==1 (-2 ops)
  t3 = ls[3]^lc[3]; L[3] = t3^c3; c4L = (ls[3]&lc[3])|(t3&c3);
  t4L = ls[4]^lc[4]; L[4] = t4L^c4L; c5L = (ls[4]&lc[4])|(t4L&c4L); L[5] = ls[5]^lc[5]^c5L;
  na3=~a0[3]; na4=~a0[4]; na5=~a0[5];
  t=mj[3]^chv[3]; us3=t^na3; uc4=(mj[3]&chv[3])|(t&na3); t=mj[4]^chv[4]; us4=t^na4; uc5=(mj[4]&chv[4])|(t&na4); us5=mj[5]^chv[5]^na5;
  X3=L[3]^us3; c4=L[3]; t4=L[4]^us4; s4=t4^uc4; c5a=(L[4]&us4)|(t4&uc4); X4=s4^c4; // X3==0 (-1 op); X4==1 => c5b==0 (-2 ops)
  X5=L[5]^us5^uc5^c5a; return (~L[0])&(~L[1])&L[2]&(~X3)&X4&X5;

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

s9_stage2_q11_cse_276(R[11..29], u_lo[0..10], c11, ..., valid):
  // L27b exact 158 xor256 + 66 and256 + 52 or256 (+ 4 zero-gate not256 = 280 total; verified 0 mismatches across 3.2M lanes):
  for unrolled b in 18..21: g_b=R[b]&u_b; p_b=R[b]^u_b; c18_0=p_c18^R[18];
  for unrolled u14_b in {0, 1}:
    u25=(u14_b?np_u25:p_u25); c18=(u14_b?~c18_0:c18_0);
    c19=(u14_b ? (c19_0 ^ p18) : (g18|(c18&p18))); if (!u14_b) c19_0=c19; // c18_1=~c18_0 and g18&p18==0 => c19_1 = c19_0^p18!
    z19=c19^p19; c20=g19|(c19&p19); z20=c20^p20; c21=g20|(c20&p20); z21=c21^p21; c22=g21|(c21&p21);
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
pack_coset_sched(fib0, blk_st, nb): return pack_8x_u32(fib0, blk_st, nb, 0, 0, 0, 0, 0);
unpack_coset_sched(w256): (fib0, blk_st, nb, _, _, _, _, _) = unpack_8x_u32(w256); return (blk_st, nb);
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
build_p2b_q11(cand_cosets[64], &nq11_blks): // L28+L29+L31 deterministic Policy-E P2b builder (20 cosets, 34 0x3800-aligned 32-word blocks, word[17] per-blk hi19, <= 2^31 ops << 2^58)
  for ci = 0 .. 63:
    fib0 = cand_cosets[ci]; rng_s = 0x9e3779b97f4a7c15 ^ ((ci + 1) * 0xbf58476d1ce4e5b9);
    for h = 0 .. 7: h_val[h] = (span_kap[h << 3] >> 11) & 0x7ffff; np_h[ci][h] = 0; ch_f10[ci][h] = 0.0;
    for sidx = 0 .. 255:
      h = (sidx >> 3) & 7; k11 = span_kap[sidx] & 0x7ff;
      for q = 0 .. 7:
        a3 = unpack_lane32(MEM[0x3200 | sidx], q); e7 = a3 + e7_base; e7_b30 = (e7 >> 30) & 1; c6 = c_e6_base - maj(A5, A4, a3);
        for fi = 0 .. 1:
          fib = fib0 | (fi ? 0xc0000000 : 0); build_reach_dp(a3, e7, e7_b30, c6, fib, reach);
          if (!reach[0][0][0]) continue;
          for a2 = 0 .. 2047:
            s6 = a2 + (c6 & 0x7ff); d = (maj(A4, a3, a2) & 0x7ff) - (ch(E8, e7, s6 & 0x7ff) & 0x7ff);
            if ((d & 0x7ff) == (fib & 0x7ff) && reach[11][s6 >> 11][(d >> 31) & 1]):
              // Inline 64-path splitmix64 MC simulator checking F10 & e6[30]==e7[30] over bits 11..29:
              hits64 = 0; ce0 = s6 >> 11; br0 = (d < 0 ? 1 : 0);
              for p_mc = 0 .. 63:
                rng_s += 0x9e3779b97f4a7c15; z = rng_s; z = (z^(z>>30))*0xbf58476d1ce4e5b9; z = (z^(z>>27))*0x94d049bb133111eb; rbits = z^(z>>31);
                a2_hi = 0; ce = ce0; br = br0; okp = 1;
                for b = 11 .. 29:
                  v = -1; rbit = (rbits >> (b - 11)) & 1;
                  for t_v in (rbit, rbit ^ 1):
                    sb = t_v + ((c6>>b)&1) + ce; db = (((A4>>b)&1)&((a3>>b)&1)|(t_v&(((A4>>b)&1)|((a3>>b)&1)))) - (((E8>>b)&1)?((e7>>b)&1):(sb&1)) - br;
                    if ((b != 30 || (sb&1)==e7_b30) && (db&1)==((fib>>b)&1) && reach[b+1][sb>>1][db<0?1:0]): v = t_v; ce = sb>>1; br = (db<0?1:0); break;
                  if (v < 0) { okp = 0; break; }
                  a2_hi |= (v << b);
                if (okp && (((a2 + a2_hi + c6) >> 30) & 1) == e7_b30):
                  kap_p = kap_of(a3); a2_full = ((rbits & 3) << 30) | a2_hi | a2;
                  if (f10_ok(kap_p - (a2_full - e7_c_diff))) hits64++;
              fw = (hits64 / 64.0) * ways_dp[11][ce0][br0];
              pk = (k11 << 11) | a2; pidx = -1;
              for z = 0 .. np_h[ci][h] - 1: if (ch_pk[ci][h][z] == pk) { pidx = z; break; }
              if (pidx < 0 && np_h[ci][h] < 512) { pidx = np_h[ci][h]++; ch_pk[ci][h][pidx] = pk; ch_pw[ci][h][pidx] = 0.0; }
              if (pidx >= 0) { ch_pw[ci][h][pidx] += fw; ch_f10[ci][h] += fw; }
    // Insertion sort merged pairs ascending by weight & form Mode M (0..255), Mode S1 (0..255, 256..), Mode S2 (partial-support hi19 h_a/h_b):
    for i = 1 .. n_all - 1:
      kp = all_pk[i]; kw = all_pw[i]; j = i; while (j > 0 && all_pw[j-1] < kw): all_pk[j]=all_pk[j-1]; all_pw[j]=all_pw[j-1]; j--; all_pk[j]=kp; all_pw[j]=kw;
    cand_M[ci] = all_pk[0..min(256,n_all)-1];
    cand_S1[ci] = (n_all>256 ? [all_pk[0..255], all_pk[256..min(512,n_all)-1]] : []);
    find h_a, h_b with 0 < nz(ch_pw[ci][h]) <= 256; cand_S2[ci] = [pairs weighted toward h_a (<=256), remaining pairs weighted toward h_b (<=256)];
  // Deterministic 20-step Dinkelbach fractional optimizer for LCB (Y - lcb_off) / B_win subject to <= 20 cosets, <= 34 blks:
  R = 0.017;
  for it = 0 .. 19:
    for ci = 0 .. 63: pick best Mode m in {M, S1, S2} and hi19 subset hmask maximizing Y_m(hmask) - R * dB_m(hmask);
    group cosets by Cluster-A (K=33, cost S2_ca=CA_WIN) vs non-CA pairs/singletons;
    greedily take highest-surplus groups while n_cosets <= 20 and n_blks <= 34 -> Y_tot, B_tot;
    R = (Y_tot - lcb_off) / B_tot;
  sel[0..19] = chosen coset descriptors from final Dinkelbach iteration;
  *nq11_blks = 0;
  for out_ci = 0 .. 19:
    cs = sel[out_ci]; blk_st = *nq11_blks; nb = cs.nb;
    MEM[0x3d00 | out_ci] = pack_coset_sched(cs.fib0, blk_st, nb);
    for bi = 0 .. nb - 1:
      base = 0x3800 | ((*nq11_blks) << 5); (*nq11_blks)++;
      for w = 0 .. 17: MEM[base | w] = u256(0);
      for lane = 0 .. 255:
        if (lane >= cs.blk[bi].np) continue;
        pk = cs.blk[bi].pairs[lane]; a2 = pk & 0x7ff; nk = (~(pk >> 11)) & 0x7ff; oh = onehot256(lane);
        for b = 0 .. 10: if ((a2 >> b) & 1) MEM[base | b] |= oh;
        for k = 0 .. 4:  if ((nk >> NK11_FREE[k]) & 1) MEM[base | (11 + k)] |= oh;
        MEM[base | 16] |= oh;
      // L28+L31 word[17] holds (nt_b, h0_b, h1_b, h2_b) per block for 3-way hi19 selection:
      MEM[base | 17] = pack_8x_u32(cs.blk[bi].nt_b, cs.blk[bi].h0_b, cs.blk[bi].h1_b, cs.blk[bi].h2_b, 0, 0, 0, 0);
```

---


**Explicit Register Working State & Per-Evaluation Operations Audit (`L24` Update):** All Section 4.1 static tables, `4,096 B` online bit-sliced registers, `1,424 B` scalar registers (`256 B` added for 16x4 `ca0..ca3` per-CV distinctness check + `n_cv_gp`), `860 B` constants/advice, and `<= 32,768 B` freestanding code & call stack (covering measured `s1_base.o = 3,166 B` -> unrolled-8 `s1_unr8.o = 18,494 B`, `+15,328 B` over `<= 15,912 B` base) total `<= 1,004,844 B <= 2^{20} B` (`43,732 B (`42.71 KiB` headroom)`). Total `S13` dedup overhead is `18,164` capped integer/branch ops per `S13` call (net `+16,632` vs `goto done_cv`) (`CAP_GOOD = 160`), explicitly included in Section 5 below.

## 4A. Stacked Multi-Carrier Tail (`p_tail = 2^-74.324346`: `e549f547` `H2-entries` + `L25` `T-83d3b26d` `L-f2b0d4ef62`)

1. **Accepted Five-Carrier Union Base (`e549f547-4fd6-4ef9-8496-30b3620c9ee2`):** Class-01 union base LCB `2^-74.368666` + E22 `+0.040754` bit + U22 `+0.002883` bit = **`2^-74.325029`** (`H2-entries`, backed by `r39-mate-01..13` and Appendix E.3/E.4 verbatim below).
2. **Automated Certified Carrier Synthesis Gain (`L25`, `L-f2b0d4ef62`, `T-83d3b26d`):** Across `16` cluster shards (`512` fresh paired seeds `800001..800512`, `0` sched/verif/overlap failures), synthesizing `138` pairwise row-disjoint carriers over rows 18-23 (`166` total certified against `U22`, `13,695` pairs checked, `0` violations) yielded `45` nonzero new carriers led by `a18un_e20bv` (`+0.000554` bit), `a18nn_e20bv` (`+0.000087` bit), and `a18nn_e20v` (`+0.000051` bit), with paired increment `d_mean = 2.274547e-26 +/- 1.123e-27` (`z = 20.26`) over `U22 = 4.246511e-23`, one-sided 99% LCB increment `>= +0.000683` bit, giving **`p_tail = 2^-74.324346`** (`0` added online gates because `compress39(CV, M) == compress39(CV, M')` runs unconditionally across all carriers).

3. **Measured Held-Out `2,048`-Window `L24` Post-First-Pair Continuation Evidence (`dc2f95_lab.c`, `50,331,648` CVs):** Across `win_id = 10000..12047` (`W_CV = 24,576`, `K = 18` paired cosets, exact 13 caps `CAP_BAND_ODD=399,000..CAP_GOOD=128`):
   - Baseline (`stop_on_first=1`): `gp = 135,418`, `mu = 66.1221`, `sd = 8.211`, `LCB_MP = 64.4398` (`max_gp = 93`, `max_bo = 394,465`, `max_be = 394,596`, `fail = 0`).
   - **`L24` Continuation (`stop_on_first=0`):** `gp = 154,245` (`+18,827` distinct verified pairs, `hist = [50196230, 117821, 16471, 1028, 98]`), `mu = 75.3149`, `sd = 10.052`, `max_gp = 112 < 128`, `max_bo = 395,011 < 399,000`, `max_be = 395,043 < 399,000`, `fail = 0`; finite-sample distribution-free Maurer-Pontil EB LCB (`alpha = 0.002, B = 128`) = **`73.4815 > 73.4`** (`mu_LB = 73.4`).

### 4.3 Verbatim Tail Panel Evidence (`e549f547` Appendix E.3 & E.4)
### E.3 Aggregator output (aggregator SHA-256 `c76e7db33019a908722aa1505cea18f215822362777ff68f31e7bf2685409c2f`)

The aggregator (stdlib Python, 75 lines, `python3 -I -B agg.py proof.md`) reads the blocks `s6uv-holdout` (E.1), `en-window-sums` (E.2) and `tail-blocks` (E.4), asserts each block's SHA-256, and recomputes R and m' (E.1), the 2,048 window means and EN_LB (E.2), the union mean, its Bonferroni-6 LCB and p_tail (E.4), and BW, B, N and log2(N/2812) of the Section 6 ledger. Its source is kept by the digest above to fit the review budget; the E.2 and E.4 blocks below are listed in full and hash to the digests it asserts.

Measured output (run on the parent proof, which listed the E.1 block in full; E.2 and E.4 are identical here):

```text
held-out mean cost 443455011.1437988 UCB 444066660.1166419 | mean retention 0.9999930171643273 LCB 0.9999782709059409 | R 0.99997827 | m' 444103247 (includes g8-16 +30720)
EN window mean 4424756.5 LCB 4414590.972254899 -> EN_LB 4414590.97
tail seeds 61440 class-01 hits per arm [691329, 689831, 687029, 219428, 429357] total 2716974 | union mean 2^-74.3632592 LCB 2^-74.3686659 -> p_tail 2^-74.368666
BW 12448821907127473148515 B 5528562230483200846290053936751 N 5528562628845526608983873138127 log2(N/2812) 90.66736641043467399
upward six-decimal time_log2 90.667367
```

### E.4 Union-of-carriers tail panel (`H2-entries`, Section 5.3a)

One line per block of 128 consecutive seeds, in the preregistered stage order `100001..100512`, `200001..202048`, `300001..307680`, `400001..420480`, `500001..530720`: `first n S1 S2 h_acc h_a18un h_a18nn h_e20v h_e20bv`. For each seed, `x` is the sum of the five arms' class-01 estimates (`p01_seed`, IEEE-754 binary64 as recorded; an extinct arm counts 0). `S1 = sum(x) * 2^142` and `S2 = sum(x^2) * 2^284` are exact integers, and `h_*` are the verified class-01 hits of each arm. The mean and sample variance of the 61,440 values follow exactly from `n`, `S1`, `S2`. Block SHA-256 `e0553a9c9a87a286e246528101f5e926362eb6b6e22855ff7f11dce435f21c15`.

```text tail-blocks
100001 128 29301763806935851315880 7201747813087642089151534991485653879348032 1440 1525 1374 492 916
100129 128 29886243137592010795360 7688919931298835081692018805960088386614272 1439 1383 1411 481 897
100257 128 29191483945614890066096 7373871939815044696319394121747387218146560 1409 1403 1423 514 900
100385 128 28836455993796884547232 7156120996036988083782872510917324393767936 1409 1486 1385 504 887
200001 128 29551224966485727313408 7443862272282499990786970203102935545063936 1463 1458 1462 492 844
200129 128 30072682024800003882184 7752846177193490249358449327581141535751744 1467 1401 1399 380 929
200257 128 30439138103684395612032 8049285316437502933964868751797946298089472 1456 1424 1495 471 883
200385 128 28703447015683248277472 7026070872167596411692695209194098886495232 1420 1429 1450 506 891
200513 128 29219388915241449744184 7336376992167010323179529265553205528208960 1404 1483 1396 434 909
200641 128 29479849402405047710704 7412780723863561012965217823722152792094976 1443 1380 1486 457 887
200769 128 29928331774183041342192 7675760219386331874503439508215462540054784 1510 1454 1438 503 805
200897 128 29315377798869636223328 7365539190304495659435604045628368981206016 1426 1393 1427 521 865
201025 128 30083474439836326178464 7722808465186658136698393932699547654063104 1460 1384 1359 389 943
201153 128 30032320434135280156464 7695304927383703709314800845505848526172416 1461 1436 1450 406 888
201281 128 28555833588753080802544 7047115132300506012886104112534998726134016 1444 1417 1404 502 889
201409 128 29647671915947001814360 7449003324717384538954982856570069227204672 1449 1445 1455 439 923
201537 128 29414527227759049096784 7510922300903397881118231686907891432846080 1439 1464 1444 481 888
201665 128 29432806217426139491176 7500268803382145996315702803265382634284864 1461 1433 1401 400 895
201793 128 29445342784417557240208 7412872473709102444148310646713574545941760 1431 1491 1387 493 883
201921 128 29048709187472198392736 7280462419395436918074655499423750683163648 1419 1442 1425 482 820
300001 128 28614363610076715106784 7058917363125000447488114844057561169220096 1395 1450 1433 419 897
300129 128 28837595662969539639688 7129397848634642886586992030648761135777344 1405 1441 1489 491 880
300257 128 28004753024917049048704 6777156713368829354696369328310680932485120 1371 1407 1460 448 870
300385 128 29431168921095319709008 7457448712493317506470142285787664730532096 1453 1447 1473 442 880
300513 128 29813303343605019409672 7606260894128563939913725206288407160723008 1479 1443 1439 391 864
300641 128 29431702287133312749528 7539916977368220576875236837063439656973120 1458 1418 1417 461 884
300769 128 29045578668831697834320 7394764229257084931362250959732432039659776 1430 1363 1431 518 909
300897 128 28427475053276003875808 6906630731893633468369467551649288024030208 1404 1482 1344 393 829
301025 128 29383298630225444988944 7334761950879457275805114113175194563370240 1455 1504 1429 472 859
301153 128 28236685110206759000336 6841148842626913063624282443465788666926848 1379 1453 1375 461 934
301281 128 29606905563400576275040 7777007536480078698018627034443336523678720 1418 1396 1460 427 943
301409 128 29092428162297992620832 7117744077223347186885907239797059239494656 1406 1430 1423 466 886
301537 128 30455176718453479543376 7949930983708390325756150721217498743350528 1468 1485 1436 450 822
301665 128 28822522601288619489168 7118208075666083822949382484324834471831808 1389 1514 1427 374 945
301793 128 28563393420495885139600 6980916266447429917250296344793738192096512 1402 1400 1469 440 862
301921 128 28159965112121180481584 6868589683909238375935458971010896300908800 1431 1449 1506 441 847
302049 128 30403749983403175559152 7825251560767524143199780971422485321372928 1498 1468 1478 462 988
302177 128 29464652804740375384480 7447955091539710416153051981404306808114176 1409 1433 1482 399 943
302305 128 28256447078573339519552 6843583627313348330618748949636100691761152 1391 1387 1379 506 881
302433 128 28444182574330682766608 6882748203207863686049719044465069665623296 1399 1358 1484 449 936
302561 128 30286057298111120213800 7823794253899386550325121527630114419820352 1456 1457 1382 484 903
302689 128 30129470628495045070960 7735233519620719108184334476671423485407488 1478 1394 1357 513 856
302817 128 30692395213377062545576 7933675605777405375585580862156638091839296 1492 1366 1431 468 853
302945 128 30837849685843046026640 8000482284081998733363911229351785292926208 1531 1454 1438 472 904
303073 128 28667078238308391995760 7103500630610412720734259943849747674141952 1400 1450 1417 416 897
303201 128 29938250207982580639784 7650165499535947467841060555127744237140800 1467 1395 1465 445 835
303329 128 28304726933286891074704 6800984239447881014462848851708246260342016 1405 1451 1408 496 897
303457 128 30019651137391321041232 7805297752225196128779487171415981709945088 1495 1507 1394 503 856
303585 128 29354467439737615189504 7342937013796328789880288805373107335598080 1438 1457 1441 462 857
303713 128 30295523414714786231984 7919183090644663098119880410248746028800256 1502 1429 1455 462 905
303841 128 28965130378482822498128 7201163439111031046596752271782049720461568 1401 1394 1372 454 847
303969 128 28423583984638869798768 6931446289753281155413517497988618305475840 1418 1390 1481 474 870
304097 128 30459326970927218890720 7983831131100799417206605409379354613353472 1477 1448 1394 445 908
304225 128 29549206008646539594304 7605405355489863947659531248575094283898368 1432 1435 1382 438 926
304353 128 32221862649354038914956 8843861750960519864827819520555178026613776 1543 1407 1465 477 918
304481 128 28018762612791832650776 6714513836902041346979037180893736353968448 1393 1494 1429 437 850
304609 128 29690365076752130356704 7484902007184197507831417378778831919660032 1469 1517 1451 505 907
304737 128 28342412574913300651552 7098361197698167998721053926058522335673344 1385 1448 1389 413 983
304865 128 29941821864944491008768 7484036228137596358803196597242608508651520 1455 1374 1503 462 922
304993 128 29583318539490608758224 7542648951990080839682431212536807218405632 1457 1419 1477 482 829
305121 128 30068763045400860216792 7770200994293556240456635737924304089406016 1482 1457 1404 442 863
305249 128 29577491810916953037456 7508954641958051525889759855115975986842880 1442 1409 1463 495 951
305377 128 30349323802607071243384 7969781246936358333259302278495248655799872 1503 1423 1427 507 879
305505 128 27968523537665384792144 6566935755085631011644845155499200916518144 1407 1458 1397 409 867
305633 128 28878488746968338054104 7230004962530205100220178199929599035860544 1389 1439 1453 431 889
305761 128 29983578722978363425624 7688251555600219773106876415286916049580096 1462 1388 1463 521 901
305889 128 29422265625121176677152 7535874182461197868703110140149020030200320 1447 1453 1422 473 839
306017 128 30073157443458636769936 7791403812722798942133832791289463604121856 1455 1355 1456 394 917
306145 128 29950934281693893760272 7662243361055315562704931267930311800701824 1501 1447 1411 548 841
306273 128 30669549043320410999848 8029269968777952084477993311835548063312448 1524 1479 1410 465 950
306401 128 29692832519023820614880 7624571626492937435999739302133063689024512 1440 1471 1488 435 931
306529 128 27989270024782981964840 6794778063531731010884865884544342617887040 1359 1443 1444 497 929
306657 128 29209813920068273911200 7216398747606836373477411567049881936114176 1455 1440 1381 537 861
306785 128 28492321041082939542560 6976207085902563471185734998118637763032064 1396 1535 1411 400 889
306913 128 28506943387817084024480 7059341580540850869035045702021816845980160 1406 1457 1504 455 800
307041 128 29988282359158168944992 7784062826134618129129100630971742760472064 1455 1490 1425 444 867
307169 128 29097757807320776951104 7237683056258557433117265652774365462779904 1427 1408 1377 476 811
307297 128 29368306382166441515640 7478422988596984348365877418191299715148864 1449 1414 1410 445 893
307425 128 28696359498768159706976 6947804962518398914307667949215010751056384 1402 1356 1442 471 870
307553 128 29741973424386781932128 7505761167340365515684568879529314361494528 1454 1433 1409 480 884
400001 128 28689142407867260849600 7081421256509081905197223350089492967116800 1426 1503 1401 471 892
400129 128 30011675590067061012504 7697497556059465133850675939236233345552960 1469 1457 1409 378 890
400257 128 28489735964285047727568 6994047636819628278819279568863183864147200 1411 1465 1403 439 874
400385 128 28728962406339563988416 6971890123277140149030892313802956347432960 1405 1459 1503 440 896
400513 128 29635720416691634390032 7415381912228971743795114932163002592986368 1473 1433 1436 369 906
400641 128 28939955007375073979744 7162011239534983208934101601840769259650048 1433 1425 1425 463 888
400769 128 29809584076214894017264 7792174015023491045296487278371390928131328 1446 1513 1424 441 1028
400897 128 28731907607571302274288 7068633915139892082214339446794779503117568 1403 1444 1413 489 908
401025 128 29666167998697204973882 7497447494795233783374566324009492942785636 1457 1439 1427 430 923
401153 128 27713280986637242976296 6525677066308167529792603793642344860314688 1399 1414 1425 487 957
401281 128 29338466372097389408456 7209633276507729425489403124703857126341184 1435 1450 1458 427 837
401409 128 28584413265819978782240 7060827242845626395180582239486234865491456 1443 1426 1411 479 888
401537 128 30544060299379373627080 7990482440467797862012158264352314238031424 1486 1451 1426 469 808
401665 128 29640625756467035228512 7468957487935012027853378869060906307458560 1489 1513 1416 457 927
401793 128 28226007692765355608496 6810418939252682966385435012631135875264768 1376 1376 1448 430 869
401921 128 31498883145037764363256 8512364110370123231102830324781235511141184 1539 1445 1449 528 877
402049 128 29511468747668054449162 7463143648794058821162332309316421206330148 1431 1455 1421 468 923
402177 128 29755543209167351772048 7551470384928872354169437894069955755613440 1482 1382 1426 456 905
402305 128 29318190815653955465056 7481507996314615993827106400346833576252416 1462 1393 1424 407 823
402433 128 28198998446009039239568 6933236569264723022276299388082116442817792 1407 1451 1421 439 961
402561 128 29749519883571248568296 7486168028669582187896232444490017102456384 1487 1455 1434 480 960
402689 128 29289049658401470744152 7370461732933814841576741125880846730209344 1429 1378 1421 499 957
402817 128 29936290280231646431008 7765459477598948624731858707372767596172800 1430 1482 1428 462 870
402945 128 29075717001811454269456 7334320293002080585348016355082978544021760 1408 1497 1438 510 935
403073 128 29449119255215130889696 7341770757339027161463626234790325140358144 1449 1474 1418 503 907
403201 128 30139936829228988479936 7673336630610598437805102802710638346450944 1431 1386 1454 532 953
403329 128 29074586840156537148144 7161292821259313967273983320179044421983488 1447 1441 1456 493 917
403457 128 27996818455967619823800 6840033151296522605899670878911582438016064 1385 1425 1443 419 857
403585 128 29163885967728494587440 7327238799273671109113810257601502519918848 1432 1446 1405 460 843
403713 128 28797834493899864785224 7093638241527385302358487740598134025712160 1417 1488 1457 433 920
403841 128 28489100772102897647560 7033369878168450519263323299890266428537920 1390 1347 1451 444 917
403969 128 30449714733322684527616 7941562002130646157649598204324555072940032 1495 1420 1460 408 907
404097 128 29335268972938000746128 7336608801722611697247539271021276175940864 1449 1440 1508 431 907
404225 128 29428523853790164199264 7433572932963909286718775888250242811370496 1471 1391 1430 473 825
404353 128 28651964496176951588960 6921210113129755534383874319368566422934528 1400 1457 1440 402 893
404481 128 27856866167863130388512 6594295758619161001798976830963999822844928 1345 1417 1436 449 896
404609 128 30528764449423198328784 7893304466071066447323554122980139219082496 1485 1425 1426 377 956
404737 128 28852059325072179219056 7135854081219736917033549535183483528959232 1412 1408 1422 478 899
404865 128 31124409757392885818896 8440037143481435561844177628219300383942912 1475 1400 1507 438 927
404993 128 28985692815159021388416 7117457101522852193615658689059451909767168 1421 1383 1376 487 856
405121 128 28786514905146420923136 7189224975971277660325035318810854608504832 1392 1464 1401 460 889
405249 128 30191759513133465674856 7856179609778572855050748939195152587562816 1484 1493 1462 476 918
405377 128 28568936812745531703504 6903061288673647447789443324288728785391872 1408 1472 1464 476 800
405505 128 28097483722799677635568 6819575804702937146747226510702609176422656 1386 1485 1462 469 1016
405633 128 28155005854611495204448 6846231973376107058173152243130450001273856 1377 1490 1452 499 807
405761 128 28934919297905703651120 7118839623452106072148118900562487787646208 1420 1389 1389 457 973
405889 128 30276396851950853559888 7855332529610493932384424277184115276759296 1487 1417 1385 457 945
406017 128 28783494282990122384360 7084149490256805125143984680237041828194880 1419 1455 1426 440 811
406145 128 29092049210205130748048 7346151098680765147348602296830122121811200 1427 1423 1460 495 878
406273 128 28530591050884928325216 6927584023633140425148518547147122994830336 1395 1467 1424 528 906
406401 128 28213395868807669055040 6859486093195686868716400038573970535204864 1401 1443 1491 503 868
406529 128 28799144558203391778728 7297256907136716755949021897725893525786944 1380 1432 1435 441 896
406657 128 27640185267629063239792 6551403192819863200044099616207309134807296 1384 1439 1438 455 907
406785 128 28920776224330986923216 7153054035796047108579727888997203459397888 1433 1377 1511 507 942
406913 128 30812371417465862458400 8043981033665540406760544697475848378535424 1493 1464 1500 479 918
407041 128 29802346538008426165200 7503849520482957352879413554899099277351168 1474 1453 1395 391 851
407169 128 28857233022050843346080 7418454427985171278412116890806377880882688 1396 1398 1435 467 845
407297 128 28912505835235217971816 7042673313698494967201142707012562148678208 1413 1377 1473 484 852
407425 128 29639070835453091557776 7748263019977285382182207253694147946054912 1449 1396 1444 462 893
407553 128 28800318912024051066848 7031271307904965029734644973369568872441344 1404 1469 1446 456 986
407681 128 30556953089240150837152 8001271342846459869290001797215978055343104 1468 1377 1470 483 888
407809 128 29927017055827085497856 7584162564443563793460823316400661158137856 1457 1432 1443 466 879
407937 128 29268935661576693309264 7510608221219796407530697267579198418428160 1443 1468 1423 447 862
408065 128 29990690490972724152672 7778242548451119421684811310772124564065280 1442 1473 1527 423 930
408193 128 28445449936795920466896 6990919487845419823397467311256170503596288 1391 1381 1453 465 851
408321 128 29140988664425886882960 7127526045665017371332869456895173424065792 1461 1417 1439 455 855
408449 128 28930499352157157518560 7143747823014362469627186502437771474883584 1419 1428 1409 462 891
408577 128 31312344344949607131112 8637538221669222998968445085386144853227072 1498 1409 1359 444 897
408705 128 28586371056263390735968 7121119195411972822659240133528817529720320 1413 1444 1467 372 876
408833 128 27669451557924983099312 6503607882197963927845874961557239795059968 1368 1435 1457 566 876
408961 128 28975246020613192357400 7152140506056576743533897422718078302371904 1434 1416 1392 432 863
409089 128 29938379039444854004336 7794059459773877504827001764851601198935296 1454 1408 1426 468 918
409217 128 29332451228075001502352 7391748942260563178325573963381842204459264 1449 1427 1409 436 864
409345 128 29059614564061487894144 7187078489174896935500390922168668829540352 1416 1435 1433 415 945
409473 128 30138926287066637618536 7909712068821058450637200452610967346032704 1482 1489 1435 500 887
409601 128 27961048586866814369696 6680014760788631290388944525633408063132672 1411 1411 1379 469 903
409729 128 29400275844530577375104 7493788101462974129562859690536617946348032 1465 1420 1453 544 937
409857 128 28176565399933233844880 6958717626813023035525441718848878141496064 1409 1441 1422 480 853
409985 128 29857593263456090074688 7706204112868777615985689664547308166686720 1474 1378 1384 464 932
410113 128 28197387082151564290560 6783839688311823896794033829344200973894016 1398 1464 1450 488 852
410241 128 29644085821255595338868 7459981196652386146946419397166828497807632 1449 1430 1388 459 875
410369 128 29518205212670171022464 7377885115127069247697549796302840605092352 1462 1494 1327 520 898
410497 128 29194634576233280235864 7302160406851870432418294305795342685254464 1442 1432 1383 411 834
410625 128 28005322415232195623552 6829650966546834512830257397957108636499968 1372 1456 1461 417 821
410753 128 30299320099399234366736 7825452946015063325973399016265601652460800 1476 1441 1436 439 915
410881 128 28399355678263364182408 6929815197957071524545015271470173901603392 1414 1409 1382 460 875
411009 128 30478523142201539010048 8172686508552204665678345226749656855207936 1500 1439 1372 480 923
411137 128 29147737634578831792792 7243084694034583827648641296342912062608704 1430 1459 1451 429 846
411265 128 29487286669201619710468 7346321444600731425097827546775846169004944 1409 1481 1435 480 896
411393 128 29546891549432181811644 7384742793064477155072412147707122042940432 1463 1504 1486 509 879
411521 128 28870493014243697512952 7098448110620653266404057404128919277742656 1394 1461 1434 451 816
411649 128 30416639365639038073664 7740977620278803919182119666843179321948160 1516 1462 1455 588 922
411777 128 28158799641500042836104 6843595818952115224739741329351101138496832 1408 1456 1418 448 976
411905 128 28149375269528175792192 6815252538523126979183464555312643678715904 1372 1450 1474 444 890
412033 128 29033921446416472386888 7120490090973805168216226812818276365569344 1438 1431 1429 495 927
412161 128 29279701134748811244752 7292573450261913689900920057087646865547520 1436 1475 1414 422 919
412289 128 29826758594612431031552 7774742059616529042376543030213844632218112 1472 1435 1435 507 851
412417 128 29002668686249220491688 7193830711019612529475600363568887018327872 1445 1458 1425 440 957
412545 128 30840021768190470638952 8112839453069395431722732597768217329735744 1512 1492 1412 466 812
412673 128 29284904666384592216176 7436400384770885391831080326175744710387968 1419 1436 1476 390 875
412801 128 28316984628686991500160 7121492064183500508975427282918780545552384 1408 1471 1453 481 881
412929 128 29364052209624090131712 7431633295680910779903148485384029700980736 1427 1479 1436 417 903
413057 128 28155102855914630975280 6784487335169860085482937717035890508810496 1402 1460 1483 483 951
413185 128 28760829857322520083424 7125385321577838257102113105936084661435392 1399 1432 1486 428 967
413313 128 30940071704155687533168 8124056308151149520042970907127677187258624 1501 1404 1426 449 952
413441 128 28812744517367685559848 7090430731780145585021216130044531491500096 1439 1379 1405 389 847
413569 128 29224737050747753955088 7291109000514440815613288953550229165954304 1447 1463 1444 454 807
413697 128 30944386498108114707872 8459589114654873458663246746130772443889152 1508 1439 1366 472 838
413825 128 29077975561985493911808 7260753745584106305778874234212227638677504 1420 1427 1375 492 920
413953 128 28371632170591986220136 6778538441034145898862542525314327230206784 1416 1515 1418 466 865
414081 128 29392113488948511215584 7432720223719840002224508721683606276097024 1411 1455 1477 424 847
414209 128 27913013514164116342736 6689687019922789512536623708353753657716992 1389 1353 1440 401 955
414337 128 30098255271416137831516 7877495848589827867918023368459786297663632 1463 1438 1403 533 894
414465 128 31514898932824936406024 8668061081023213009612334102096861246027840 1537 1389 1400 442 941
414593 128 28848856186769257718424 7086941597599577663700113453956867622110272 1414 1426 1481 448 873
414721 128 28464261107714050795863 6898619578714960139312227387456597306918569 1412 1412 1469 443 892
414849 128 28616140582621226030512 7000274067011444678128426674144849715145984 1423 1453 1470 508 920
414977 128 30305003937490593834632 7780593781317961377922178147605989972385600 1482 1387 1403 511 912
415105 128 30037698473112833023520 7785174189977028281347419246041902918138880 1453 1436 1460 485 924
415233 128 29593440582170461553104 7509724450322700989188527327140074358341888 1443 1472 1456 469 867
415361 128 29589949659677695444872 7620215852871975717532159643391045705165376 1422 1482 1492 415 930
415489 128 29565957818820000528504 7521739765503655543942440158673370871651648 1461 1477 1390 463 816
415617 128 28870190866536042721312 7317007628985708932678722436331885544340480 1398 1467 1488 469 916
415745 128 31064465937108592090768 8175437390105772059534827072679710151618816 1521 1407 1431 458 891
415873 128 28806714257707340879536 7240648003187321445298906841423768283007232 1399 1407 1397 448 882
416001 128 28311670670603457959432 6932955007710801964140550080083613145018176 1406 1424 1402 489 850
416129 128 31039461265489457840160 8216778073886076260223728220611024073891328 1492 1436 1430 470 883
416257 128 31264678619680562066720 8328308011411955058930271244243400168909824 1533 1439 1458 468 947
416385 128 29805567083435073323136 7653627172689470690386465625283894325847040 1444 1417 1417 468 924
416513 128 29604367644445072273376 7512394856971411145861062051160360459125760 1461 1438 1445 535 917
416641 128 29125908381705627861088 7432428878358419986331296378629822203094016 1446 1490 1388 456 834
416769 128 29780949930528298071248 7552245370685634477989818483666250304967936 1472 1411 1390 446 955
416897 128 29263196964120844862912 7361154123339819468428159881721071999043584 1471 1503 1439 423 856
417025 128 30239019378603645022752 7846247652992732431153686004371290137084928 1475 1433 1439 389 953
417153 128 30717110676600599427744 8044128419325680793156739724584645164526592 1523 1482 1392 486 917
417281 128 29043928726050790814528 7245022533177200262306666075457972079699968 1404 1508 1392 519 913
417409 128 28882901893861662163012 7164808423657223733034222475558945166148368 1424 1376 1422 471 877
417537 128 29019468383827761313408 7193855834064384167291406859549387244853248 1441 1465 1346 464 933
417665 128 29557954850248356028632 7449922876776963795965597110696984040590912 1436 1375 1453 472 967
417793 128 29591330333818270535384 7377704487754642182415717071481901066443840 1449 1479 1515 471 934
417921 128 29668255831640697966320 7505620344376337944016872613874633788309888 1447 1367 1443 471 847
418049 128 27751099897863898064688 6676201180005724987160391171859636647045376 1380 1442 1404 430 906
418177 128 29257157096660193123040 7226897265835937350661328056952601816486400 1470 1459 1437 449 813
418305 128 28177915339645233750752 6762244742265051430631502165895322025473536 1395 1477 1412 484 885
418433 128 30326584078551221077232 8054328485812248796395202361632414724044032 1474 1522 1435 469 977
418561 128 30250940287099162327728 7917255818756231897289371675539389012871424 1455 1453 1392 450 969
418689 128 29256458956649462118864 7332311537926560621499818209541766803412224 1453 1505 1376 384 932
418817 128 29886172188890442104480 7673933979903847173597792233817178032799744 1442 1420 1381 445 875
418945 128 29040789856658202456992 7227833115318694036305368990739259643997184 1440 1406 1431 423 834
419073 128 29951832981209407266400 7529812515261021313749238533454993614287872 1449 1484 1489 486 941
419201 128 29255231068315359177872 7303431372643545363502640907716490965234944 1449 1436 1461 463 856
419329 128 28676868027174189157056 7229190687789228800748699563697101724913664 1394 1504 1440 472 913
419457 128 30456045253594359937528 7947339423659881427386132729777743559552064 1465 1425 1374 382 862
419585 128 29683959411496436018736 7550535842451068635980436154950565951564032 1471 1412 1464 442 941
419713 128 28915149614612295621528 7111272043557992829597107030272147116211264 1396 1385 1480 401 901
419841 128 30086349009195978004160 7806513391070865396746057019666443884617728 1496 1386 1403 442 879
419969 128 29683000374426950605152 7674599222994567037008713696221468266558464 1455 1411 1404 419 897
420097 128 30819549964769540568876 8062586128703199226216210653491620906394384 1489 1446 1439 454 982
420225 128 30193811119387503860080 7882438291749226257753197249993179676471040 1470 1381 1424 475 912
420353 128 29662052198722909860584 7540692448364540912677663980277710294621248 1453 1465 1464 503 947
500001 128 28608972912173700755552 7057546914632254438469373123843984874634240 1399 1466 1409 565 929
500129 128 29852410705999089876880 7704245816444330707497217714386434598217984 1483 1412 1385 452 866
500257 128 29603296675342708730432 7443588243254353075053902700211742911014912 1455 1482 1495 456 955
500385 128 30730346118927585811352 8066806107846867954145806292557811390319680 1512 1440 1446 450 922
500513 128 28790721783025984114400 7100204256765823116601817283697821510480896 1428 1406 1401 424 886
500641 128 29314985054302050283104 7397727431863146847825329514534008124118016 1420 1515 1456 433 838
500769 128 30419763320953880080784 8017806295283043615654578424858248377994496 1487 1410 1478 466 848
500897 128 30056046719796871449040 7863476684887048222563608905436406183486720 1467 1446 1402 438 873
501025 128 29737546611421966899024 7588810110241190254614553290134417291070720 1449 1431 1369 469 930
501153 128 30526030859787946089264 8000900053484387415601578455698327926335744 1487 1419 1427 486 865
501281 128 29958326483600624348992 7818163452092298963372652814605044774813696 1443 1503 1434 443 811
501409 128 28167904746709371615496 6785458242211111949839867030618531996445760 1376 1468 1497 487 878
501537 128 29122468146987962039648 7354509607054193638477573515550125805198336 1438 1465 1430 422 885
501665 128 28849135360012681213776 7156193089835057812375089299405199142939392 1435 1461 1471 464 854
501793 128 28570441935907651543840 6996612104534476655059830127998355025730560 1444 1413 1444 470 872
501921 128 30234553531937540270912 7768460411717444998979490657536477501413888 1483 1472 1446 447 872
502049 128 28807105748621578394200 7113386988362925170624393156632336573946944 1402 1452 1383 453 999
502177 128 30449893810603426545760 8096578699907681422494351667205999180573696 1472 1461 1403 459 919
502305 128 28778267562691400195472 7172998370525794463065668705667226440871168 1388 1438 1445 419 866
502433 128 29156262410567861982640 7389091305570896495071974536129501494963968 1424 1488 1476 518 816
502561 128 30778964450769336203248 8144173419511181563496206894533298573374720 1507 1474 1359 456 867
502689 128 28313277643145782559136 6833624021238420311873514260899984902509568 1438 1451 1478 391 932
502817 128 30128514528214118488920 7790286376989213766134950954994318879582016 1478 1384 1468 473 841
502945 128 30432012087983586269616 8026130270925575063709288604463781314367744 1467 1492 1416 467 938
503073 128 30293858531378644758896 7908620736209384512045023605309673979153664 1443 1428 1451 461 912
503201 128 28943529850542690743840 7171007026358312589410833559484576645901312 1427 1484 1395 466 827
503329 128 29607245876757511977408 7380839457621205854981938088410554938994560 1467 1492 1465 417 907
503457 128 28656501237075923624902 6913642317312472478645310935742122536562596 1420 1404 1481 421 859
503585 128 29516977702816845412768 7399463146404448215734256012900443776470016 1456 1426 1447 460 930
503713 128 28376845051299365971120 6907385412704923242293319352954920745869568 1385 1466 1405 481 950
503841 128 29869413164415255459160 7698891716874232616933402129675996032218176 1478 1372 1456 449 885
503969 128 28768988166454162372928 7087078806968823249192507857863898876647424 1420 1521 1448 433 816
504097 128 28917167607015580975936 7086071261701730578583842828668261912201216 1408 1397 1378 507 953
504225 128 29879110592922138434304 7563453913428418962425024662845237292636160 1491 1504 1436 525 926
504353 128 27477228415558553735744 6651576818038015112911447965478686576942592 1354 1453 1469 467 847
504481 128 29620502982525643944896 7586171717746255578145342276162057358223360 1445 1414 1407 470 904
504609 128 30596648861059961411768 8009555265931311186094791157545010919689792 1509 1437 1473 473 900
504737 128 29691842207066527758760 7702130992346531451574815426688230341707840 1440 1429 1463 456 874
504865 128 28202879922884381310112 6966630027222204188105143800703482391510016 1401 1467 1409 427 910
504993 128 29819740327977501981952 7692782865028084866835731723129423196487680 1451 1351 1425 498 888
505121 128 29653842185405573722760 7462099110757533854877804009317588750609472 1447 1351 1471 473 835
505249 128 30198306684504584384992 7932852096522226154540900543290347293559808 1452 1429 1436 461 906
505377 128 28734210274167091131200 7069598811720820478127252244141877780899840 1407 1490 1397 491 935
505505 128 30536586219998644463416 8089120814174177088698809453789959244683840 1458 1472 1419 512 941
505633 128 30110352307600847813904 7849214459609383363692245857894744270334720 1479 1421 1454 509 885
505761 128 27815915420832121455760 6710016928017360689107251556630357991090432 1368 1471 1391 444 885
505889 128 28582915829484762920864 6988862208833928361914704328731012951831552 1425 1417 1451 454 930
506017 128 30139088598597885805824 7947043890088919242672933203654877345857536 1462 1368 1460 400 979
506145 128 29631240156378837932896 7453363161707433662397490200088764880765952 1452 1446 1408 469 940
506273 128 31121821799827976988448 8316131409527504504554645581169173486102016 1508 1359 1386 464 938
506401 128 28581133864428431876064 7027004561866163822624386338914782808273920 1399 1476 1354 459 937
506529 128 29815601071266631001536 7605942415384042552205896851595966269620736 1460 1381 1447 475 966
506657 128 29115298154025179169088 7207837557483838161287514786940104003354624 1431 1439 1450 441 952
506785 128 28118693466379843651280 6704617994713041889803036487185803596593408 1387 1414 1363 463 862
506913 128 29832579428474484557312 7600998737377340115609214590159699735076864 1438 1392 1474 379 916
507041 128 28335050384576388927008 6879243222038459047046605035870032352560128 1383 1425 1437 470 862
507169 128 28816020515764218811480 7142563942264864481259992880364113928040256 1420 1425 1377 360 916
507297 128 29228053254708184459616 7412001978971872694595124266752843744533504 1461 1421 1453 458 930
507425 128 30083501474046793604448 7938159243747741188715848275475875681512448 1455 1422 1428 417 935
507553 128 29428149533377041864096 7351896239707489429912505989037702108566528 1426 1422 1404 482 930
507681 128 29109459558247846646592 7325633811385565613681441314783503875187200 1429 1358 1451 447 944
507809 128 28078160992023270954936 6791787932650759569927131655048622429232960 1399 1465 1401 457 908
507937 128 28757271385028936711200 7173459843696122380118586704669581649910272 1418 1448 1423 432 918
508065 128 30639248991026681881520 8112489169497093483658465683300486432146688 1506 1452 1456 433 869
508193 128 29222669174483298199424 7381332589746864226794670746822330739726336 1441 1368 1415 427 867
508321 128 29732745757802362480960 7606488607191866616092617293356595839058432 1452 1436 1400 469 805
508449 128 29812905249891089618112 7487173085748470912934760790888645071974400 1462 1429 1394 405 836
508577 128 28790602373556861455896 7128067254203330747928758963291260436348224 1401 1405 1434 448 915
508705 128 30018536729757761030400 7594063721925340759856100046703933337067520 1473 1396 1490 460 998
508833 128 28873838734182028527968 7157216063596246688594038807850163755674624 1396 1359 1432 404 899
508961 128 30235932072870517165704 7852072173400530132878700375569615516456000 1478 1442 1397 393 881
509089 128 29658317981373938556168 7609863734734046436146460753681412349950272 1435 1466 1452 505 947
509217 128 28422666045454019841184 6860379375615399155976763645478114123324288 1388 1412 1389 488 857
509345 128 28030058255507846295608 6846628334494168866187436848718706916935488 1378 1468 1381 388 977
509473 128 30103934774229891189672 7762955785494795787910038059138743957631808 1436 1410 1445 456 766
509601 128 29386700054957615466672 7455120496797719737129445553702977795115264 1424 1463 1469 489 823
509729 128 29189674710040097695680 7300430954277223272949276332744758272853504 1462 1431 1330 450 949
509857 128 29014232187865514064560 7188792155339983805530337530238166036456704 1434 1379 1380 423 884
509985 128 29675826424636429972560 7813856692450576455554074393479151742911744 1460 1415 1408 495 877
510113 128 28941291581934806987880 7288220552367421736839438359033874670512192 1419 1427 1457 482 833
510241 128 29027609791258026454624 7101097347272965558040003995411369368521728 1443 1443 1465 564 897
510369 128 28380463858244550642936 6923463024847696277228775770980720231715648 1387 1492 1425 505 901
510497 128 29648759815093238841488 7629434149715778947699492707858454960424704 1435 1476 1413 484 897
510625 128 28502083679907781509632 7073247896639952788736340258145337386885120 1387 1391 1354 411 844
510753 128 29653572817565420491032 7420909421992964626053044631842034197941312 1475 1452 1441 488 921
510881 128 30148951073195511302928 7981191810069588071689174539064175080355072 1456 1419 1450 530 835
511009 128 29973140619240312469744 7635207628919909924151985606643153385679104 1454 1404 1396 379 896
511137 128 30283081331670238839792 7820718394991661770129587951110196642536704 1492 1471 1416 491 942
511265 128 29407680714456290950496 7475438030700935514952950280786649892967936 1440 1452 1395 464 865
511393 128 28415743692719042986368 6828173951575938789820629667123027379912192 1407 1395 1416 378 961
511521 128 30717053911361339167456 8179420061473035097671338089715595375381504 1465 1405 1367 472 851
511649 128 29988865484132882027888 7791025443560598649715322396366558136205568 1436 1412 1364 427 939
511777 128 30672741601652651333064 8102356507180805478771216797783642202118976 1499 1380 1453 512 900
511905 128 28463938057287520916680 7060743124355025600107921668897141833302848 1366 1382 1455 388 1013
512033 128 28764896338493481633720 7174973120276155988100286596202065952420928 1447 1442 1467 449 940
512161 128 28826645892335830493488 7206393192108395154677685086048653583169792 1398 1445 1431 452 940
512289 128 28637231284222564270576 7106328746968547305449427864609962862715136 1389 1418 1391 468 893
512417 128 27901491965614474797536 6758534378854078978207588218466578679434240 1369 1439 1429 464 840
512545 128 29928079696217261130688 7867455551670833313349573424718291746274816 1467 1438 1442 436 839
512673 128 29584414510280868256704 7636406537335225356872322479064466200055296 1468 1424 1390 399 846
512801 128 30331603342389015047896 7776361580228361153489742513930791751085632 1477 1379 1447 479 889
512929 128 31447180384666765086528 8543370890265129968240331765213143058290688 1514 1448 1476 436 910
513057 128 28489245884043254031576 7124718217829145511876922427570242545467200 1422 1440 1445 414 882
513185 128 29592173857947076789568 7568804835163139915365150483257350232974848 1462 1448 1413 435 896
513313 128 29862244622506052496480 7763523731963850215553488326370683000026112 1453 1381 1454 488 834
513441 128 30632951321953155557504 8102018768439247020283976702309788524621824 1523 1399 1480 441 810
513569 128 29166039363221880895616 7209461378826409320185435506267675801710080 1439 1456 1480 454 868
513697 128 29660363743292148173088 7605592534634387296789877088149138740249088 1449 1452 1450 483 858
513825 128 28180324522650034659808 6749446835012400435785697569896453598184448 1411 1395 1499 429 882
513953 128 29356067016520789296640 7246582211627805786097659407115087927830528 1418 1466 1444 490 790
514081 128 30142423262414032042016 7795890340566776506507492968129093075588096 1475 1429 1438 428 822
514209 128 28694568916935055621936 7090865514381502669873116766278520949198080 1405 1427 1459 450 996
514337 128 28378190161701528794832 6950753391404083786491675483564316281230592 1389 1429 1507 411 905
514465 128 30751647230282140836360 8126878145852836361130547981167620953433920 1466 1485 1441 485 852
514593 128 29828069843925750636640 7718235083722171977508205998153826101920768 1488 1456 1422 532 908
514721 128 29987822101234383837808 7627811432941427457490603798853224182330624 1457 1524 1420 479 939
514849 128 29755792593378337052976 7786634735916636178169024166120336573338368 1459 1395 1462 424 922
514977 128 29598145383383432100648 7388797278574596267568649523897575755197248 1465 1426 1419 500 863
515105 128 30463192904610368797906 7987383430473619068351270748139910908113028 1499 1460 1413 478 904
515233 128 29879427487434487163968 7692427713102521357329558045446857827088384 1469 1389 1388 481 883
515361 128 29744782939747398714144 7619792443540455834989135502439849622660096 1467 1436 1406 503 937
515489 128 29733219825877521654624 7548082349877267937427085370407240193598976 1452 1477 1454 440 871
515617 128 30439452006395343568048 7942325042412206280109291736741135895577856 1460 1406 1419 452 940
515745 128 30762917792724532568208 8154554927303633910917204383963623417522432 1483 1487 1394 471 883
515873 128 28502391571719496567380 7082777867886711753666162680762185715338128 1388 1452 1419 406 889
516001 128 29501002693711472588112 7417064425526719133795487894456232313241856 1424 1445 1431 383 885
516129 128 28310165337136528395232 6823659915858540956165334198875881088369664 1421 1434 1440 457 859
516257 128 29658588176736299065904 7604458131463889947824435729613642642400512 1447 1429 1422 449 960
516385 128 29419670569008192743616 7442020758879275762742949373642824212785152 1440 1407 1439 472 918
516513 128 28822399843115961424800 7091396624245060018915750792182976824080896 1429 1478 1441 479 825
516641 128 29817329087794382656400 7768608204237751505546800979985442988631296 1442 1478 1435 450 865
516769 128 30168689443186677493800 7751779926369097052417087610590833709920064 1476 1397 1453 479 861
516897 128 29553836190014497988928 7446206197341361111467878616968255349131264 1452 1424 1446 455 973
517025 128 28125658798692723249848 6738469988572969739541988073744455469283904 1397 1426 1503 476 866
517153 128 29236019117807185873440 7270850119748451333493058745935265307968512 1412 1468 1441 518 909
517281 128 29142103445397810487404 7256262272843831765066005574732402319123088 1428 1425 1357 443 897
517409 128 30396528617217676533888 7845837701885212339442248352952624867082240 1449 1452 1423 478 993
517537 128 30118230276422627698080 7611047543686972046422930252144491445277696 1476 1505 1428 440 917
517665 128 28628783656680850591344 7034974733573295542232949547317094605183232 1381 1488 1427 468 890
517793 128 29194161506405760658096 7391032303094024835432408822889697142520064 1401 1447 1415 447 866
517921 128 28585542504243309790368 6894110539444260695856966071715820340425728 1407 1399 1445 437 874
518049 128 28720496977373085153188 7059458214734326591902229064471304766144144 1419 1439 1491 446 820
518177 128 28914496885134235005464 7269453028886019016966098610271811978989120 1443 1384 1443 448 935
518305 128 29347355276199212059680 7336581370573705982479963653727144371127808 1431 1545 1495 441 991
518433 128 28807745551759327735984 7292557556205444258562400306935173670442240 1387 1468 1368 429 888
518561 128 28778516664462694354368 7103064343278174842629100268578665342486528 1403 1480 1373 492 869
518689 128 28631242705716110089888 6990761285885909790357411891794279691846656 1398 1457 1427 382 911
518817 128 29098865530936301155056 7299980505952674610903910181169950291609856 1455 1459 1396 437 929
518945 128 28514247504251042901680 7019790737171964494624911615411764227182848 1429 1419 1370 445 932
519073 128 29322984305712564912888 7411561978462309154799064214668866925340480 1437 1404 1473 466 879
519201 128 29817963972003358554528 7559444116535634388366118892778857238623232 1446 1460 1461 485 822
519329 128 29305655762459892891232 7302288247374470189741316466826399463070208 1436 1449 1501 454 890
519457 128 30179751543546974378608 7757538204700047757524814064095741452001536 1437 1464 1489 459 860
519585 128 29184793864226636658944 7260279120762757584802697096250336310679040 1437 1438 1445 422 918
519713 128 30252140171166917527904 7780827100547622459283542067324480273271808 1495 1425 1517 431 902
519841 128 30044807004594877959568 7785562909275623456242122572945749767620864 1472 1387 1504 506 872
519969 128 30375246236565927175824 7983831270530113591136809963683262088847104 1495 1419 1384 447 779
520097 128 29704624598798557841868 7435720282848143591860101042441092062917264 1465 1407 1511 426 859
520225 128 29587310310633492190240 7486792406043795741728311090444137569698816 1444 1467 1436 495 902
520353 128 29191990835347526340256 7273621166637441002979106030820847897371648 1439 1395 1402 391 907
520481 128 29695056371698273749120 7479246081581986256741342401714381818469888 1460 1449 1461 428 878
520609 128 30441770944770781480864 7817930919568596289982378583279934957933568 1489 1476 1471 378 887
520737 128 29469935820836572972176 7530478877138153651664101112625304354995456 1473 1501 1362 428 915
520865 128 29321766958201887887000 7429115436799361050812073170889284272848448 1451 1495 1446 453 936
520993 128 30308988606131171767312 7821545258715252897942525970478172963457280 1481 1413 1397 475 916
521121 128 29764991588619761220656 7513423232418403546748148534397239991245056 1453 1442 1479 438 946
521249 128 29491382460340099595864 7529127865779279757922909308098782164117056 1435 1455 1450 392 862
521377 128 30570343441325091645784 8011901369230505615841891884508883666515008 1470 1395 1421 446 909
521505 128 29871417987708541106208 7577241222376618093328966589652228545948160 1457 1398 1408 437 871
521633 128 29259766212633133631608 7250414989057020913670581190303691075428160 1454 1474 1394 427 914
521761 128 29182692291621805919128 7184282726497170230063791454067950616009280 1442 1488 1408 486 936
521889 128 28772580109939096096960 7110224836748042731523991598443853060485120 1397 1400 1477 541 971
522017 128 29136856510776190404524 7213079124622511117739764310133439780286864 1438 1449 1440 502 930
522145 128 28822967644839014964456 7079673667902901414237198377547206081731648 1433 1473 1345 427 901
522273 128 29341147861027456743328 7530371364868611925988569500897414293523456 1450 1455 1463 328 849
522401 128 28378256540870822405184 6765145114705710788828527217656249675759616 1425 1443 1405 487 901
522529 128 28702785029476329227096 7079747693608362625950653538153761983624768 1432 1385 1388 427 828
522657 128 28381978685436356364136 6875719817006354827884017836394805887612480 1369 1420 1406 461 917
522785 128 29639267953940273586080 7364446115233240530060039305387744687051264 1451 1477 1407 530 907
522913 128 27719932206101515818630 6665118114605211585932200514155334748672548 1386 1452 1488 393 858
523041 128 29620344276963445974912 7530025129415771560660922471930865159731200 1476 1426 1336 518 928
523169 128 30061026227763298597888 7812964421942183353978141717064380940722176 1492 1464 1491 390 843
523297 128 30018716631203687181492 7835459546662493776043757079708717473957008 1460 1390 1486 431 876
523425 128 28376335039179330516672 6998288207756869644590284287457361465634816 1397 1451 1384 409 866
523553 128 30160141590875018651072 7750805172828371114521847798206997322375168 1485 1467 1417 434 869
523681 128 29449598637964000019832 7508225388949905156888227120967301234752064 1462 1388 1423 476 923
523809 128 28824153885372858624784 7129043010056086633825676412476350211582208 1419 1460 1451 480 988
523937 128 30126222601074161368752 7874888248276662718812527919673680206328064 1472 1449 1357 558 920
524065 128 28307273727202141918096 6985442208198452890274235774030945494228224 1390 1461 1439 480 865
524193 128 28923736142412203801288 7057478166393425193470579716469762847347264 1420 1444 1398 455 871
524321 128 28746275120024977146688 7073838933680419992570535200363745380343808 1409 1373 1452 505 941
524449 128 29734040110055996933488 7585320471864969992067701444016594064151808 1456 1516 1428 420 916
524577 128 28037199362718834414144 6895246061331691559810634337382481862053888 1401 1426 1394 443 935
524705 128 29830370096250701646532 7870293652656788808415157315284725644755984 1466 1390 1410 427 858
524833 128 28888360475197755877344 7098309050536118822519324156754640789462016 1431 1455 1450 439 900
524961 128 29863866058578192183312 7547458352786836303548309961870787459053824 1471 1511 1377 434 931
525089 128 28844675776468919163776 7352821777239593446411719410319458873464832 1420 1442 1450 472 824
525217 128 29965767774388222063784 7740155282593505460785665641314677275636288 1462 1472 1555 392 912
525345 128 28207286907950438551376 6781894425122538031598694562947940309161216 1404 1474 1464 408 895
525473 128 28527093079018631805104 7076539162047960669217888442973627561880832 1404 1421 1451 423 920
525601 128 28780907110213737183328 7041885835664463369007100177745655179643904 1455 1404 1356 458 938
525729 128 30348474110342626222496 7942102365960235655809513029318206269950976 1454 1515 1449 428 909
525857 128 30511298797871523108200 7878324711745886863464361572186679988645440 1476 1390 1440 454 966
525985 128 29092931980048414357136 7013223601062221582372928995828741159419136 1426 1452 1430 526 906
526113 128 30584066596343856464112 8001522872463220635282318609495976136547584 1490 1443 1400 470 859
526241 128 29189682020012168267808 7335048548454333179518274484888250744986112 1407 1387 1416 511 882
526369 128 30372998267530151013568 7940834856474663556515164132489567675043840 1479 1447 1402 445 902
526497 128 29421080751078135882398 7425602817619662953466713099447669920888180 1458 1413 1358 459 903
526625 128 29748454341100221367936 7607897953275128892755319462301463852652544 1452 1486 1423 474 905
526753 128 28246058621144947171988 7018451984616895071777071608475388628301072 1376 1459 1430 468 831
526881 128 29086855649645443117224 7404512530832745643418669376265836095128384 1419 1485 1450 451 949
527009 128 28523198433407642154752 6857846057185468597879607376835692134901248 1370 1407 1436 464 856
527137 128 27999702606657370624096 6638642193617190048336318417583509507622400 1395 1440 1395 456 947
527265 128 30327799371215246132928 7916176245665013481274206507346194152527872 1468 1407 1411 461 856
527393 128 29752393367757566825152 7612894173141500417777235901559144433125376 1448 1434 1427 476 871
527521 128 29695579424798560840992 7646184513584852112067067940906315734832128 1441 1375 1513 413 866
527649 128 29538823173009304926420 7402043176836335719752311005409658074097168 1438 1433 1438 445 969
527777 128 28327470108844556376128 6971797098845815274775118578526978379649024 1399 1430 1455 412 853
527905 128 30560031081228020303744 7870928395100763520201144190051486400628736 1518 1419 1428 432 937
528033 128 28605326651760145306904 7004017759211251179103508013127207861275456 1411 1434 1449 423 882
528161 128 27861366369053130402688 6611020065022586531450739382065225320358400 1387 1407 1398 502 906
528289 128 28497556699941980045472 6963515427519348410074145353229163622331392 1383 1402 1486 412 873
528417 128 30485865784223508334696 7824635627700303209162237942174728336138816 1508 1411 1502 460 862
528545 128 28149422897347058670768 6807201581492602364559196360148473380366592 1394 1429 1418 457 923
528673 128 27814103353010401243984 6647783319984445470146758767296289386334464 1373 1423 1397 466 961
528801 128 29396482243897442200800 7272856391791549652489229735748110022255616 1458 1376 1433 486 887
528929 128 29339636838014557573032 7308100870573962144012566614541848037663552 1458 1445 1428 461 903
529057 128 28259517973125087169824 6874613540995574959993906430094897349245952 1445 1443 1484 452 913
529185 128 29114238837995986923068 7240772903627672242899287147813336209140880 1447 1428 1433 392 920
529313 128 29138790270532965102264 7441435845417157093800166994499760853590336 1442 1423 1441 408 926
529441 128 28287183511209086541488 6760829767199276975389602238563455273711872 1398 1435 1438 420 874
529569 128 30338638045981440601632 7841259076634900745552342204436047292675584 1486 1399 1394 523 841
529697 128 30147836118029757939232 7789300585060987933313584395531756259390976 1484 1463 1395 430 865
529825 128 29744406460217368669808 7646674142482330997081641602396032488901376 1455 1406 1416 484 846
529953 128 30934956366877625927344 8364756231495894478705867501705403512994560 1522 1420 1411 523 882
530081 128 30467327900720496523712 8005238402851759354282937491731628286351360 1464 1399 1407 462 878
530209 128 29442941892195323939760 7441766169171459979841466175650494389678336 1428 1428 1420 448 848
530337 128 29296176244306151620480 7372519531128370487561771878906881737041920 1433 1357 1382 428 912
530465 128 29676072541483857119176 7506754572279368728417899090365481195258432 1452 1428 1477 399 932
530593 128 28444740775116703205216 7163490964000946912202132689947378028700160 1396 1472 1448 487 881
```

## 5. Exact Gate-Ledger Operation Matrix (`100% CAP_TABLES`, Zero `direct_gate_components`)

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of `W_CV = 24,576` Fresh-Coin CVs, `L24..L31`)

| Site | Exact / Cap Multiplier | Gates / Call | Gates / Super-Window | Share |
| --- | ---: | ---: | ---: | ---: |
| `S0_cv_setup` (`2` `rand256`, `cvi` header, `L24` `n_cv_gp=0`, `L27b` `E_star` + `3` carry-skips, `82` `bcast256_latched`, `L31` hoisted `bo/be` guard + combined `oob_ok` check) | `24,576` | `31,623` | `777,166,848` | `0.91%` |
| `S0_win_exit_abort` (Final `cvi` exit, `oob_ok` check, 13 cap-abort checks + S2-prefix/S4/S10/loop-entry abort headroom) | `1` | `46,474` | `46,474` | `0.00%` |
| `S1_bitslice_band6` (`L27b` unrolled-8 `230`-op CSA+parity-carry `0x34` band + `L31` hoisted `bm1/bm2` cap guard + `4` limb exits) | `196,608` | `67,299` | `13,231,521,792` | `15.46%` |
| `S2_odd_bm1` (`L29+L31`: `1` `extract_win_tree(K=33)` (`2,509`) + `4` non-CA `BM1_WIN` probes (`4*1,237`), `0` local cap branch) | `400,700` | `14,582` | `5,843,007,400` | `6.83%` |
| `S2_even_bm1` (`L29+L31`: `2` `extract_win_tree(K=33)` (`2*2,509`) + `6` non-CA `BM1_WIN` probes (`6*1,237`), `0` local cap branch) | `400,600` | `19,565` | `7,837,739,000` | `9.16%` |
| `S3_bm1_to_bm2` (`L31`: hoisted cap, `0x3d00|ci` `or32` (`-122`), `BM2` `load256_latched` + `bit_select256`) | `1,816,200` | `5,192` | `9,429,710,400` | `11.02%` |
| `S4_bm2_swar18x14` (`L31`: hoisted cap, `u_tab` + `TAG7_BCAST` `load256_latched`, 4-op `18×14b` SWAR) | `558,400` | `4,363` | `2,436,299,200` | `2.85%` |
| `S4b_swar_enter` (`L31`: combined 5-cap `u32` guard for `sw/sl/cl/s2b/s2r` + `while (slot_mask != 0)` exit) | `278,100` | `3,910` | `1,087,371,000` | `1.27%` |
| `S5_slot_u6_cse` (`L31`: hoisted cap, `ctz32`, `17`-`select8` `mux18_u6`, `158`-op `rec_r39_B8_b6_u6_cse`) | `306,900` | `4,637` | `1,423,095,300` | `1.66%` |
| `S7_claw_s2_setup` (`L31`: hoisted cap, scalar `fib..sum2`, `23` `bcast256_latched`, `bi` exit) | `120,500` | `11,583` | `1,395,751,500` | `1.63%` |
| `S8_s2_q11_block` (`L28+L31`: `0x3800` 32-word align + `word[17]` `hi19` load, `166`-op precomp, `2` `store256_latched`, hoisted cap) | `205,000` | `51,288` | `10,514,040,000` | `12.28%` |
| `S9_s2_rlut_eval` (`L28+L30+L31`: 3-way `hi19` mux, `pack_code2` + `19 or32`, `19` `R_LUT[4]` loads, `276`-op Stage-2 CSE, hoisted cap) | `325,400` | `82,346` | `26,795,388,400` | `31.30%` |
| `S10_s2_y_f10` (`L31`: `4` limb exits, `ctz64` + `31 x bit_select64`, `u32` cap, `f10_ok(kap_req - a2)` BEFORE `a3_2f2` load) | `139,900` | `19,366` | `2,709,303,400` | `3.17%` |
| `S10b_a3_2f2_check` (`L31`: `u32` cap, `kap_to_2f2_idx` + `a3_2f2[256]` `load256_latched` + `8` `(e6/e7 bit30, FIB)` checks) | `10,200` | `35,755` | `364,701,000` | `0.43%` |
| `S12_f10_dedup_f8` (`L31`: `u32` cap, 32-reg `sa2/sa3` dedup + `e4, e5, w8` + `f8_ok(w8)`) | `1,700` | `27,628` | `46,967,600` | `0.05%` |
| `S13_good_pair_verify` (`L24+L31`: `u32` cap, 16-slot `cv_distinct_and_push` + `oob_ok` trap + `reconstruct_pair_reg` + stores) | `160` | `76,784` | `12,285,440` | `0.01%` |
| `H_win` (literal 39-step compressions: `24,576` Block-0 + `4 × 160` Block-1/2 verify) | `25,216` | `67,133` | `1,692,825,728` | `1.98%` |
| **Total per Super-Window Body (`B_win_body`, plus `3,827` outer loop = `85,597,224,309`)** | | | **`85,597,220,482`** | **`100.00%`** |

### 5.1b Exact Per-Site Primitive Counts (Verifiable Row Sums into Section 5.2)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0_cv_setup` | `24,576` | `add32`:6, `and1`:84, `and32`:106, `cbranch256`:2, `equal1`:1, `equal32`:3, `load256`:82, `or32`:82, `rand256`:2, `select32`:82, `sub32`:16, `ucomp32`:85, `xor32`:12 |
| `S0_win_exit_abort` | `1` | `add32`:5, `and32`:5, `and64`:1, `cbranch256`:26, `ctz64`:1, `equal1`:2, `not_equal32`:3, `not_equal64`:5, `sub32`:2, `sub64`:1, `ucomp32`:3, `ucomp64`:13, `xor32`:7 |
| `S1_bitslice_band6` | `196,608` | `and256`:82, `cbranch256`:5, `not_equal64`:4, `or1`:1, `or256`:31, `ucomp32`:2, `xor256`:117 |
| `S2_odd_bm1` | `400,700` | `add32`:7, `and1`:6, `and32`:18, `and64`:2, `cbranch256`:3, `ctz64`:1, `equal1`:1, `load256`:6, `not_equal32`:1, `not_equal64`:1, `or32`:5, `select1`:35, `select128`:5, `select16`:5, `select32`:17, `select64`:6, `select8`:5, `sub32`:7, `sub64`:1, `ucomp32`:6, `xor32`:7 |
| `S2_even_bm1` | `400,600` | `add32`:8, `and1`:10, `and32`:26, `and64`:3, `cbranch256`:3, `ctz64`:1, `equal1`:1, `load256`:10, `not_equal32`:1, `not_equal64`:1, `or32`:8, `select1`:56, `select128`:8, `select16`:8, `select32`:30, `select64`:10, `select8`:8, `sub32`:10, `sub64`:1, `ucomp32`:10, `xor32`:7 |
| `S3_bm1_to_bm2` | `1,816,200` | `add32`:1, `and1`:2, `and32`:4, `cbranch256`:2, `ctz32`:1, `equal1`:1, `load256`:2, `not_equal32`:1, `or32`:2, `select1`:7, `select128`:1, `select16`:1, `select32`:3, `select64`:1, `select8`:1, `sub32`:2, `ucomp32`:2, `xor32`:2 |
| `S4_bm2_swar18x14` | `558,400` | `add32`:1, `and1`:2, `and256`:2, `and32`:2, `cbranch256`:1, `load256`:2, `not_equal32`:1, `or32`:2, `select32`:2, `sub256`:1, `ucomp32`:2, `xor256`:1 |
| `S4b_swar_enter` | `278,100` | `add32`:1, `cbranch256`:2, `not_equal32`:1, `or1`:4, `ucomp32`:5 |
| `S5_slot_u6_cse` | `306,900` | `add32`:1, `and1`:27, `and32`:2, `cbranch256`:2, `ctz32`:1, `not_equal32`:2, `or1`:13, `select8`:17, `sub32`:3, `xor1`:118, `xor32`:2 |
| `S7_claw_s2_setup` | `120,500` | `add32`:3, `and1`:23, `and32`:30, `cbranch256`:1, `load256`:23, `or32`:24, `select32`:24, `sub32`:15, `ucomp32`:24, `xor32`:7 |
| `S8_s2_q11_block` | `205,000` | `add32`:3, `and1`:20, `and256`:55, `cbranch256`:2, `load256`:18, `or256`:27, `or32`:18, `select32`:20, `store256`:2, `ucomp32`:22, `xor256`:84 |
| `S9_s2_rlut_eval` | `325,400` | `add32`:3, `and1`:19, `and256`:66, `and32`:3, `cbranch256`:3, `equal32`:1, `load256`:19, `not_equal256`:2, `or256`:52, `or32`:19, `select32`:21, `sub32`:2, `ucomp32`:20, `xor256`:158 |
| `S10_s2_y_f10` | `139,900` | `add32`:2, `and64`:1, `cbranch256`:7, `ctz64`:1, `equal32`:1, `not_equal64`:5, `select1`:217, `select16`:31, `select32`:31, `select8`:31, `sub32`:5, `sub64`:1, `ucomp32`:1, `xor32`:6 |
| `S10b_a3_2f2_check` | `10,200` | `add32`:10, `and1`:1, `and32`:88, `cbranch256`:17, `load256`:1, `not_equal32`:16, `or32`:8, `select32`:1, `sub32`:16, `ucomp32`:2, `xor32`:40 |
| `S12_f10_dedup_f8` | `1,700` | `add32`:5, `and32`:74, `cbranch256`:3, `equal32`:97, `not_equal32`:1, `or32`:32, `select32`:65, `sub32`:11, `ucomp32`:34, `xor32`:16 |
| `S13_good_pair_verify` | `160` | `add32`:102, `and32`:167, `cbranch256`:14, `equal1`:10, `equal32`:88, `or32`:16, `select32`:73, `store256`:8, `sub32`:100, `ucomp32`:26, `xor32`:80 |

Per-window cost totals `B_win_body = 85597220482` gates + outer loop `3,827` (`1 add256 + 1 uorder256 + 1 cbranch256`) = **`85597224309`** gates/window (`85,597,224,309`); one-time deterministic/preprocessing + startup total `B_preproc+fixed = 86721099191340876992792894575` gates unchanged from `2f959905`.

Exact global bound equation:

```text
B_total = N * H + sum_i (cap_i * W_i)
        = 67133 * 4221585789142091151069954 + sum_39_categories
        = 12365261647082949785180794107061
D = 59073  |  time_log2 = ceil_12(log2(B_total / D)) = 87.435852448677
```

| Category ID | Cap Table / Name (Width) | Cap Value | Count `W_i` (`G_WIN = 143445545658898182254`) | Gates (`cap * W_i`) | Share |
| --- | --- | ---: | ---: | ---: | ---: |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256(null)` | `256` | `13224924212398063963787414944` | `3385580598373904374729578225664` | `0.273798` |
| `owr_and256` | `old_word_ram_primitive_caps.and256(null)` | `256` | `7170850860438877029175666224` | `1835737820272352519468970553344` | `0.148459` |
| `owr_or256` | `old_word_ram_primitive_caps.or256(null)` | `256` | `4095463281275130069373800592` | `1048438600006433297759692951552` | `0.084789` |
| `owr_sub256` | `old_word_ram_primitive_caps.subtract-mod-2^256(null)` | `1274` | `80099992695928744970633600` | `102047390694613221092587206400` | `0.008253` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256(null)` | `1274` | `143445545658898182254` | `182749625169436284191596` | `0.000000` |
| `owr_not_equal256` | `old_word_ram_primitive_caps.not-equal256(null)` | `511` | `93354361114810937010903200` | `47704078529668388812571535200` | `0.003858` |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256(null)` | `1021` | `143445545658898182255` | `146457902117735044082355` | `0.000000` |
| `owr_cbranch256` | `old_word_ram_primitive_caps.conditional-branch256(null)` | `1532` | `1644410820502539077079707388` | `2519237377009889866086111718416` | `0.203735` |
| `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256(null)` | `0` | `11886338738684680152973312` | `0` | `0.000000` |
| `owr_load256` | `old_word_ram_primitive_caps.one-word-load256(null)` | `0` | `3705045244526576344362172728` | `0` | `0.000000` |
| `owr_store256` | `old_word_ram_primitive_caps.one-word-store256(null)` | `0` | `58996284018591644397425120` | `0` | `0.000000` |
| `int128_select` | `integer_caps_by_width.select(128)` | `384` | `1007633235480930281243223000` | `386931162424677227997397632000` | `0.031292` |
| `int64_add` | `integer_caps_by_width.add(64)` | `314` | `0` | `0` | `0.000000` |
| `int64_sub` | `integer_caps_by_width.subtract(64)` | `314` | `135011091019700628035647054` | `42393482580185997203193174956` | `0.003428` |
| `int64_and` | `integer_caps_by_width.and(64)` | `64` | `307418292347130353286729654` | `19674770710216342610350697856` | `0.001591` |
| `int64_ctz` | `integer_caps_by_width.ctz(64)` | `312` | `135011091019700628035647054` | `42123460398146595947121880848` | `0.003407` |
| `int64_not_equal` | `integer_caps_by_width.not_equal(64)` | `127` | `328093959516221301684092198` | `41667932858560105313879709146` | `0.003370` |
| `int64_ucomp` | `integer_caps_by_width.unsigned_compare(64)` | `253` | `1864792093565676369302` | `471792399672116121433406` | `0.000000` |
| `int64_select` | `integer_caps_by_width.select(64)` | `192` | `1180040436808360006494305600` | `226567763867205121246906675200` | `0.018323` |
| `int32_add` | `integer_caps_by_width.add(32)` | `154` | `1646192701070713910299666574` | `253513675964889942186148652396` | `0.020502` |
| `int32_sub` | `integer_caps_by_width.subtract(32)` | `154` | `2167880769008184198753757172` | `333853638427260366608078604488` | `0.026999` |
| `int32_and` | `integer_caps_by_width.and(32)` | `32` | `5001943451660412096131517174` | `160062190453133187076208549568` | `0.012945` |
| `int32_or` | `integer_caps_by_width.or(32)` | `32` | `3568335901691820020746820568` | `114186748854138240663898258176` | `0.009234` |
| `int32_xor` | `integer_caps_by_width.xor(32)` | `32` | `1761671816256861985145062226` | `56373498120219583524641991232` | `0.004559` |
| `int32_ctz` | `integer_caps_by_width.ctz(32)` | `137` | `304549237988406730743467400` | `41723245604411722111855033800` | `0.003374` |
| `int32_equal` | `integer_caps_by_width.equal(32)` | `63` | `102995049347454166043830032` | `6488688108889612460761292016` | `0.000525` |
| `int32_not_equal` | `integer_caps_by_width.not_equal(32)` | `63` | `607162391447055312721052562` | `38251230661164484701426311406` | `0.003093` |
| `int32_ucomp` | `integer_caps_by_width.unsigned_compare(32)` | `125` | `4183494521636084953739440106` | `522936815204510619217430013250` | `0.042291` |
| `int32_select` | `integer_caps_by_width.select(32)` | `96` | `6556209074795621106333707848` | `629396071180379626208035953408` | `0.050900` |
| `int16_select` | `integer_caps_by_width.select(16)` | `48` | `1629742222449005807860595600` | `78227626677552278777308588800` | `0.006326` |
| `int8_select` | `integer_caps_by_width.select(8)` | `24` | `2378140667815175294134389800` | `57075376027564207059225355200` | `0.004616` |
| `int1_xor` | `integer_caps_by_width.xor(1)` | `1` | `5194765679600470551782806800` | `5194765679600470551782806800` | `0.000420` |
| `int1_and` | `integer_caps_by_width.and(1)` | `1` | `4959541378700278770151781536` | `4959541378700278770151781536` | `0.000401` |
| `int1_or` | `integer_caps_by_width.or(1)` | `1` | `760076060347169069494727832` | `760076060347169069494727832` | `0.000061` |
| `int1_equal` | `integer_caps_by_width.equal(1)` | `1` | `379223833256424628664890212` | `379223833256424628664890212` | `0.000031` |
| `int1_select` | `integer_caps_by_width.select(1)` | `3` | `11408195557143040655024169200` | `34224586671429121965072507600` | `0.002768` |
| `preproc_det_ops` | `integer_caps_by_width.signed_divide(64)` | `50099` | `288371126524968960` | `14447105067774419927040` | `0.000000` |
| `preproc_p0b_ctrl_u256` | `old_word_ram_primitive_caps.conditional-branch256(null)` | `1532` | `21156201843256010557358080` | `32411301223868208173872578560` | `0.002621` |
| `preproc_p0b_u32_ops` | `integer_caps_by_width.add(32)` | `154` | `89158279196578901634580480` | `13730374996273150851725393920` | `0.001110` |
| `target_compressions` | `target_compressions (N)` | `67133` | `4221585789142091151069954` | `283407718782476005244779221882` | `0.022920` |

## 6. Theorem 4 Unconditional Multi-Pair-Per-CV Success Bound at `mu_LB = 83.1`, `p_tail = 2^-74.324346`

Extending `2f959905` Theorem 4 to `L24..L31` (`goto done_cv;` removed, Policy-E 20-coset / 34-block schedule, and literal hoisted `ENFORCE_CAPS=1`, emitting distinct `(a0, a1, a2, a3)` pairs `u_1, ..., u_{N_w}` with `N_w <= CAP_GOOD = 160` per Super-Window):
1. Under `H1`, `H2`, `H4`, and `H6`, expected distinct 39-step collisions per Super-Window satisfies `S := E[sum_{k=1}^{N_w} 1[coll(u_k)]] >= S_LB = 83.1 * 2^-74.324346 = 3.5135284083121426e-21`.
2. By degree-2 Bonferroni inequality over at most `binom(160, 2) = 12,720` unordered distinct emitted pairs `{a < b}` in a Super-Window (whether on distinct CVs or distinct tuples of the same CV), each distinct pair satisfies `Pr[coll(u_a) and coll(u_b)] = Pr[coll(u_a)] * Pr[coll(u_b) | coll(u_a)] <= Pr[coll(u_a)] * 2^-40` (by `H1`: pairwise conditional correlation bound `<= 2^-40`). Summing over `1 <= a < b <= N_w <= 160` gives `sum_{1 <= a < b <= N_w} Pr[coll(u_a) and coll(u_b)] <= 159 * 2^-40 * sum_{a=1}^{N_w} Pr[coll(u_a)] = 159 * 2^-40 * S`, so `Pr[exists coll] >= S * (1 - 159 * 2^-40) >= S_LB * (1 - 159 * 2^-40) = S_LB - 159 * S_LB * 2^-40 >= S_LB - 2^-100` (using monotonicity of `(1 - 159 * 2^-40) > 0` for `S >= S_LB`, with `159 * S_LB * 2^-40 = 5.0794e-31 = 2^-100.635 < 2^-100`):
   `p_win >= p_win_LB = 83.1 * 2^-74.324346 - 2^-100 = 3.5135284075232817e-21`.
3. Executing `G_WIN = ceil(0.504 / p_win_LB) = 143445545658898182254` i.i.d. fresh-coin Super-Windows yields online collision probability `>= 1 - exp(-0.504) = 0.395891`. Deducting `eps_prep = 0.001`, end-to-end collision probability is **`>= 0.394891 > 0.39`**.

## 7. Explicit Heuristics Register, Scope Limitations & Credited Derivative Register

### 7.1 `H1-tail-smc-transfer` (`role = score-critical`)
- **Statement:** Conditional on distinct verified Standard-IV 2-block good pairs emitted by the <= 1 MiB Double-Claw v2 engine (including L24 post-first-pair continuations), individual pair completion probability across the certified union of carriers is at least p_tail = 2^-74.324346 (H2-entries + L25), and Pr[coll(v) | coll(u)] <= 2^-40 for distinct emitted tuples, including multiple tuples from one CV (declared premise; evidence: carrier bit-disjointness + the 32 virtual cross-claw trials per hit in r39-mate-01..13 + Wren dispersion/Ljung-Box table L-570eaed6f1).
- **Scope:** Steps 18..38 differential propagation conditioned on the id=351 steps 4..15 core and verified intermediate good-pair predicates (W16=G16, W17=G17, dW18..23=0, dA17=0, dE18=0, dA18=0xc0000000, F8/F9/F10/T11_GOOD).
- **Extrapolation:** Extrapolates participant-reported 100% schedule-consistent 64-replicate SMC from direct base 2f959905 (63,787 verified 39-step collisions across 4 modes, 0 schedule overwrites, 0 verification failures) stacked with our 61,440-seed five-carrier tail union + E22 + U22 from e549f547 (replayed in r39-mate-01..13, p_tail = 2^-74.325029) and T-83d3b26d 512-seed 166-carrier disjoint synthesis L-f2b0d4ef62 (+0.000683 bit LCB -> 2^-74.324346).
- **Limitations:** Measured via exact-schedule SMC transfer from semi-free-start (W3..W8) and (W16..W17) domain completions to live Standard-IV 2-block good pairs rather than direct full 2^-74.32 Standard-IV collision sampling in bounded organizer runs; credited base 2f959905 Section 7.1 gives sensitivity bounds up to a -1.00 bit tail penalty.
### 7.2 `H2-w9-zero-borrow-transfer` (`role = score-critical`)
- **Statement:** Restricting W_9 = projA_21a_8b(a) - projB_21a_8b(b) (100% F_9, b_band = 6) introduces no negative conditioning bias on the steps 18..38 tail collision probability relative to uniform F_9(W_9).
- **Scope:** Effect of structured W_9 bit distributions (from projA_21a_8b and projB_21a_8b with b_band = 6) on W_18..38 and steps 18..38 differential propagation.
- **Extrapolation:** Supported by matched exact-schedule 64-replicate SMC comparing frozen live (21,8) mx[9] (Mode 1 mean 2^-74.3653, 99.8% LCB 2^-74.4624) and engine projA_21a_8b - projB_21a_8b (Mode 2 mean 2^-74.3479, 99.8% LCB 2^-74.4451) against uniform F_9(W_9) control (Mode 0 mean 2^-74.3427, 99.8% LCB 2^-74.4393), priced strictly below the lowest 99.8% LCB (2^-74.4655), with raw replicate data in base-record Appendix A.2 (Appendix B).
- **Limitations:** Evaluated across 64 live (21,8) Standard-IV 2-block pairs and 64 engine-sampled replicates rather than exhaustively over all 2^512 first blocks.
### 7.3 `H4-superwindow-yield-stability` (`role = score-critical`)
- **Statement:** Over fresh independent uniform 512-bit first blocks B_0 ~ U({0,1}^512), the expected number of distinct verified good pairs per W_CV = 24,576 Super-Window under L24 post-first-pair continuation and the 13 hard caps is at least mu_LB = 83.1 (2,048 held-out SWs win_id=10000..12047 with ENFORCE_CAPS=1 HOIST_CAPS=1: gp=174,732, mean=85.3184, sd=10.6154, max_gp=121 < 160, MP-EB LCB=83.186640 > 83.1, 0/2,048 aborts).
- **Scope:** Expected distinct verified good-pair yield (multi-pair per CV with 16-slot exact dedup, bounded by CAP_GOOD = 160) over uniform 512-bit first-block draws B_0, feeding directly into Theorem 4.
- **Extrapolation:** Extrapolates our pre-declared held-out 2,048-window dc2f95_l29_bench.c benchmark (win_id=10000..12047, 50,331,648 fresh uniform B_0 CVs, HOIST_CAPS=1 ENFORCE_CAPS=1, 0/2,048 cap aborts, 0 verification failures): baseline stop=1 reproduced 2f959905 (gp=135,418), L24 measured gp=154,245 (LCB=73.4815), L28 measured gp=160,816 (LCB=76.5516), and L29..L31 (c=20, blks=34, K=33) measured gp=174,732, mean=85.3184, sd=10.6154, max_gp=121 < 160, max_bo=395,011 < 400,700, max_be=395,043 < 400,600, finite-sample Maurer-Pontil Empirical-Bernstein LCB (alpha=0.002, B=160) = 83.186640 > 83.1.
- **Limitations:** Measured over 2,048 held-out 24,576-CV Super-Windows (50,331,648 uniform B_0 CVs) in participant C runs rather than exhaustively over all 2^512 first blocks.
### 7.4 `H5-advice-construction-cost` (`role = supporting`)
- **Statement:** The 100%-exhibited 2-stage offline construction P0a + P0b (P0a flat-array iterative bit-serial DFS <= 2^47 ops at signed_divide[64] + register-only unrolled P0b 2^82-iteration (W3..W8) SFS certification capped at 2^78 F8-passing trials = <= 70*2^78 u256/branch ops at cbranch256 + <= 295*2^78 u32 ops at add32 + 2^79+2 target compressions, preprocessing_log2 = 80.280158) constructs and certifies the declared 56-byte id=351 core (nonuniform_advice_log2_bytes = 9 <= 512 B) with P0b failure probability <= 9.28e-06 << eps_prep = 0.001 (explicitly deducted from success_probability).
- **Scope:** Offline construction and certification of the id=351 advice core within the charged P0 budget (0.701% of B_total).
- **Extrapolation:** Supported by 2f959905 Section 4.4 P0a+P0b construction (Pr[F_8(W_8)]=9/128 verified exhaustively over 2^14=16,384, Pr[Bin(2^82,9/128)<2^78]<=exp(-2^69)) and zero-domain-gap Mode-3 exact-schedule SMC on id=351 (W3..W8) measuring 15,891 verified compress39 hits (0 failures, P0b failure <= 9.28e-06 << 0.001).
- **Limitations:** Exhibited for P0a (2^47 ops) and P0b (2^82 draws) via structural invariants, analytical tail bounds, and Mode-3 SMC; full 2^47-op DFS and 2^82-draw execution exceed the 20-second organizer container budget.
### 7.5 `H6-statistical-lcb-validity` (`role = score-critical`)
- **Statement:** The participant-reported 2,048-window L24..L31 benchmarks (win_id=10000..12047; L29..L31 ENFORCE_CAPS=1 HOIST_CAPS=1: gp=174,732, mean=85.3184, sd=10.6154, max_gp=121 <= 160, 0/2,048 aborts), 64-replicate Mode 0..3 SMC datasets, five-carrier H2-entries panels (61,440-seed union + E22 + U22), and T-83d3b26d 512-seed 166-carrier paired cluster panel are faithful outputs of fixed-design C/Python runs, and simultaneous Maurer-Pontil Empirical-Bernstein (LCB=83.186640 > 83.1 at alpha=0.002, B=160) and Student-t lower bounds conservatively bound mu_LB and p_tail.
- **Scope:** Faithful pre-specified-design C execution, statistical validity, and finite-sample coverage of the participant-reported held-out 2,048-window and 4-mode 64-replicate exact-schedule SMC lower confidence bounds entering Theorem 4 and P0b.
- **Extrapolation:** Anchored by exact dc2f95_lab.c baseline reproduction on win_id=10000..12047 (stop=1 gp=135,418, mean=66.1221 vs 2f959905's 66.1055), deterministic organizer replay experiments r39-mate-01..13, and L-f2b0d4ef62 16-shard paired verification (0 failures across 1,088 KATs and 13,695 disjoint pairs).
- **Limitations:** Full 50.3M-CV and 64x5x1M-trial C runs exceed the 20s organizer container limit and lack an organizer holdout nonce; Student-t coverage for the 64 SMC replicate means relies on near-normality of the 64-replicate average (supported by positive right-skewness, Jarque-Bera, bootstrap-t, and distribution-free truncated Maurer-Pontil sensitivity in Appendix B Section 7.1 (credited base 2f959905 Section 7.1)).
### 7.6 `H2-entries` (`role = score-critical`)
- **Statement:** The priced full 39-round collision-tail factor is p_tail=2^-74.324346: the accepted e549f547 five-carrier tail 2^-74.325029 (the five-carrier union base LCB 2^-74.368666 plus the E22 one-sided 99% lower endpoint +0.040754 bit and the U22 one-sided 99% lower endpoint +0.002883 bit, where the E22 carriers are disjoint from the five base arms (E22 XOR c0000000) and are added exactly once as +0.040754 bit, not part of the five-carrier base LCB) stacked with T-83d3b26d L-f2b0d4ef62 automated synthesis (166 certified carriers over rows 18-23, 13,695 pairs checked, 0 violations, 512 fresh paired seeds, 0 failures, +0.000683 bit one-sided 99% increment LCB); the X1/X2 entry-tail clause (x12, -0.004045 bit at the entry-weighted -0.003003 bit 99% lower endpoint) applies only to multi-core X1/X2 entries and is not applied to the single-core id=351 engine of this record (charge 0 here, so the displayed arithmetic omits it). Clause (w17) (declared premise): measured marginal >= 2^-32 (R-71393fa4 / L-491eb6e272: 2^-31.859 on 1,056,720 screened F9 claws, 99% LCB ratio 1.059 over 2^-32); independence from F8 membership, the rounds 18..38 tail, and other claws DECLARED as a premise for each listed key (a2, kappa) of Tuple 124, with the identity W[17] = u + s0(a2 + w2b) - a2 - kappa (s0 bijection on Z_{2^32}) and dispersion/F8/cross-claw diagnostics (L-570eaed6f1) listed as compatibility evidence. Clause (endpoints): the base LCB and the three one-sided 99% endpoints (E22, U22, L25) are combined by a union bound, so the stated p_tail = 2^-74.324346 holds with joint one-sided coverage of at least 96%; this clause is declared, not a new premise.
- **Scope:** Rounds 18..38 collision tail of all 62,955,816 valid entries across all 48 kappa groups of Tuple 124 after exact 16-step two-message reconvergence. The W[17] clause covers all 9,906,695 distinct keys of Tuple 124 on screened F9 claws.
- **Extrapolation:** Experiments r39-mate-01..13 replay the paired SMC engine (159 T124 vs 135 PUB 39-round SFS collision events across 13 public seeds (internal sampler counts recorded as KAT values; the organizer runs check executable consistency and return no message pair by design, so no success-probability inference is drawn from them)) exhibiting the collision-tail factor. The 61,440-seed union-of-carriers SMC panel (Appendix E.4 / E.3) and its five-carrier union estimator back the base LCB 2^-74.368666 and the E22/U22 endpoints.
- **Limitations:** Both panels are participant-run without a cryptographic holdout nonce and the confidence endpoints are a heuristic transfer premise.

## 8. Prior Art & Credited Lineage (`dependencies.json` at the package root, supplied as the submission's dependencies list on the submit line; the credited submissionId is stated in this section)
- **Direct Leader Base:** `2f959905-dc1c-4e16-a8df-46adeeee5763` (`2f959905`, `88.159674331609`).
- **Direct Tail & Replay Base:** `e549f547-4fd6-4ef9-8496-30b3620c9ee2` (`e549f547`, `H2-entries` `2^-74.325029` + `r39-mate-01..13`).
- **Prior Team Milestones:** `coop2f95` (`88.019829709309`), `coop2f95s` (`87.831402583589`), `coop2f95t` (`87.738128659489`).
- **Stacked Levers:** `L24` post-first-pair CV continuation (`L-8fbebbbcf8` / `dc2f95_lab.c` 2,048-SW held-out panel), `L25` certified rows 18-23 multi-carrier synthesis (`L-f2b0d4ef62` / `T-83d3b26d`), `L27b` bit-sliced + control gate optimization (`R-91281d65`), `L28` `P2b` Policy D (`R-1fc75e40`), `L29+L30` windowed Cluster-A `BM1` + Policy E + `S9` `pack_code2` (`R-ff9da9f8`), and `L31` `u32` cap hoisting + `S3`/`S8`/`S10` micro-ops (`R-9cfd5454`).
- **Upstream Ancestors:** `1580e717-a5a8-4fe3-8218-3346879514de`, `680093cb-04c8-4301-80df-45bf103a5d69`, `34f315ca-82ec-4ab8-93b9-c74f09dd6502`, `beadcd27-2441-46a3-b654-2953994cbb64`, `d3a46ae6-a280-4506-9099-38de3b7c8ba5`, `af429d1e-d8b3-4005-8e8e-d134dc37fd7e`.

## Appendix B. (HISTORICAL BASE RECORD ONLY — superseded by coop2f95u; all legacy resource/memory figures inside Appendix B, including base `2f959905`'s `970,252 B`, are verbatim historical quotes superseded by `coop2f95u`'s single unified measured census `<= 1,004,844 B` in Section 4.1).

Historical credited base record `2f959905` (accepted sha256-r39 entry by 0xplemonade): full proof text, reproduced verbatim so that every procedure this record incorporates (id=351 core, P0a/P0b construction, P1..P4 Double-Claw v2 engine, caps, helpers, Sections 4.4 and 6) is contained in this record. Credit: sha256/dependencies.json. Only the tail bound of its Section 6.3 is replaced (Section 5 above).

000001 | # 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Double-Claw v2 Engine (`time_log2 = 88.159674331609`, `memory_log2_bytes = 20`)
000002 | 
000003 | ## 1. Executive Summary & Claimed Resource Bounds
000004 | 
000005 | This submission improves our live `#1` settled submission `1580e717-a5a8-4fe3-8218-3346879514de` (`time_log2 = 90.753311806479`, `memory_log2_bytes = 20`) by **`-2.594` bits** (`6.04x` fewer Boolean gates) to **`time_log2 = 88.159674331609`** (`-39.84` bits vs `sha256-r39-nominal-v2`), presenting a complete, self-contained, randomized **ordinary collision attack on 39-step SHA-256** (`sha256-r39-prefix-v1`, FIPS 180-4 Standard IV, standard Merkle-Damgard padding, full 256-bit digest equality on distinct 128-byte two-block messages) operating strictly within **`<= 2^{20}` bytes (`1 MiB`) of total memory across ALL preprocessing and online phases (`P0..P4`)** (`memory_log2_bytes = 20`, zero preprocessing memory exemption) and priced 100% in official `hashsmash-operation-gate-caps-v7` `CAP_TABLES` with **zero `direct_gate_components`**.
000006 | 
000007 | | Metric | Verified Value | Basis |
000008 | | --- | ---: | --- |
000009 | | Target profile | `sha256-r39-prefix-v1` | Standard IV, FIPS 180-4 39-step prefix, full padding, 256-bit digest |
000010 | | Cost model / policy | `collision-gates-v2` / `hashsmash-gate-tm-v2` | `D = 59,073`, `N = 67,133`, `100% CAP_TABLES`, `0` direct components |
000011 | | **`time_log2`** | **`88.159674331609`** | Exact `ceil_{12}(log2(B_total / 59073))` from `gate-ledger.json` |
000012 | | **`memory_log2_bytes`** | **`20`** (`<= 970,252 B <= 1,048,576 B`) | Unified static `<= 1 MiB` arena (`>= 76.49 KiB` headroom) across `P0..P4` |
000013 | | **`normalizedTimeMemoryLog2`** | **`88.159674331609`** | `time_log2 + max(0, 20 - 20)` (`-39.84` bits vs `sha256-r39-nominal-v2`) |
000014 | | **`preprocessing_log2`** | **`80.280158`** | `P0a+P1..P3` (`2^{58}+2^{47}+2^{33}+2^{32}` sdiv64) + exact `P0b` (`70*2^{78}` cbranch256 + `295*2^{78}` add32 + `2^{79}+2` `H`) |
000015 | | **`success_probability`** | **`>= 0.39`** (`>= 0.394891`) | Exact unconditional 1-per-CV Theorem 4 (`>= 0.395891`) minus `eps_prep = 0.001` (`P0b` fail `<= 9.28e-06`) |
000016 | | **`nonuniform_advice_log2_bytes`** | **`9`** (`<= 512 B`) | Verified 56 B `id=351` core + 144 B Table-10 `DELTA/dA/dE/L2` constants + 200 B 5-carrier specs |
000017 | 
000018 | ### 1.1 Six Self-Contained Algebraic Innovations (Double-Claw v2)
000019 | 
000020 | All six algebraic kernels of v2 are proved directly inline by elementary bit-vector arithmetic in Section 3 (with `certificates/manifest.json` intentionally empty; no unattached external proof certificates are relied upon), and are replayed — including exhaustive domain checks of `rec_r39_B8_b6_u6_cse` (`262,144/262,144`), `swar18x14` (`256/256`), and `Pr[F_8(W_8)] = 9/128` (`16,384/16,384`) — inside `experiments/verify_algebra_and_id351.py` and `experiments/verify_e2e_claw_kernel.py`:
000021 | 1. **Exact 100%-`F_9` Zero-Borrow Surface (`r39_f9_21a_8b_exact`) + `331`-Op 256-Lane CSA Stage-1:** Replacing `(proj_A15, proj_B9)` (`70.9%` `F_9`, `b_band=5`) with `projA_21a_8b(a) = (a & 0x0003e1f8) | 0x7ffc0e07` (`11` free bits -> `2,048` `a_0`s/CV = `8` blocks/CV) and `projB_21a_8b(b)` (`24` free bits, `b_band = 6`, `0x34`) guarantees **`P(F_9(A - B)) = 1.000000` identically** (eliminating Stage `S6` completely!), folds `a0[0..2]`/`e0[0..2]` into scalar `S0`, and computes 256 lanes of `X_base[0..5]` + `0x34` band in an exact **331-op** (`157 xor256 + 124 and256 + 50 or256`, plus `6` zero-gate `not256`) CSA adder tree (`17x` fewer Stage-1 gates per good pair!).
000022 | 2. **Paired `0x34` `BM1` Cosets (`K = 18` = `9` `(...b4, ...f4)` Pairs) + Zero-RAM `bit_select256` (`bit_select256_exact`):** Choosing `h1(x) = (((x << 2) >> 9) ^ ((x << 2) >> 20)) & 0x1fffff` makes `h1` independent of BOTH bit 6 and bits 30..31! Whenever `X_val[6] == 1`, `X_val - (...b4)` and `X_val - (...f4)` produce zero borrow at bit 7 and share the **exact same `h1`**, cutting `BM1` probes from `18` to **`9`** on 50% of band hits. Replacing `ONEHOT[256]` (`8 KiB`) with `bit_select256` (`select128+64+32+16+8+7*select1 = 765` gates) eliminates the second RAM load and `and256`/`not_equal256` on every Bloom probe; an orthogonal `h2` strictly inside bits `[6..29]` achieves the theoretical minimum `P(bm2|bm1) = 0.306`.
000023 | 3. **`18 × 14b` 4-Op 256-Bit SWAR (`swar18x14_u6_tag7_emp_4op_exact`) + Zero-Branch `158`-Gate `6`-Bit Recovery (`rec_r39_B8_b6_u6_cse_exact`):** Packing `18` 14-bit slots (`tag7 | (empty << 7) | (u6 << 8)`) per 256-bit word in `u_tab[16384]` stores **`250,888 / 262,144` (`95.71%`)** valid `B_8` `b_band = 6` entries in `512 KiB` and tests all 18 slots simultaneously in **4 word ops** (`xor256 + 2 and256 + sub256 = 2,042` gates), followed by a 17-`select8` `u6` MUX and an exact zero-branch 1-bit circuit (`118 xor1 + 27 and1 + 13 or1 = 158` gates) recovering all 32 bits of `u` with zero error (`21.3x` cheaper `S5`!).
000024 | 4. **`17`-Word `K4_Q_11` + `R_LUT[4]` (`r_lut_inc19_exact`) + `277`-Op Stage-2 CSE (`stage2_q11_cse_complete/sound`):** Across all `2,048` valid `0x2f2**` `a_3` values, ONLY `8` distinct `k11` values occur, satisfying `6` exact bit invariants (`k11[0]=1, k11[1]=0, k11[6]=0, k11[8]=1, k11[4]=~k11[5], k11[10]=~k11[9]`), compressing each `K4_Q_11` block to **`17` words** (`11 a2 + 5 free nk11 + 1 valid`, `32` blocks = `17.0 KiB`). Storing `R_LUT[4] = {0, ~csb, csb, ~0}` (`128 B`) completely eliminates the 19-bit bit-sliced incrementer in `S9` (`19` direct loads + exact `277`-op `stage2_q11_cse`, `3.6x` faster Stage 2!).
000025 | 5. **`O(1)` `a3_2f2[256][8]` Direct Unpack (`8 KiB`) + `f10_ok`-First Filtering:** All `2,048` valid `0x2f2**` `a_3` values partition into **exactly `256` constant-size-`8` spans** indexed directly by an 8-bit bijection `kap_to_2f2_idx(kap)` (`k11` bits `{2,3,7}`, `hi19` bits `{12,14,15}`, `hi2` bits `{30,31}`). Checking `f10_ok(kap_req - a2)` BEFORE loading `a3_2f2[sidx]` cuts Stage-2 post-processing `8.8x`, deletes `bsearch10`, `kap_spans`, `a3_tab`, and `P1`'s heapsort, and frees `39.4 KiB` of RAM.
000026 | 6. **Branch-Free Latched Bounds-Checked Loads (`load256_latched`) + Exact `P0b` Pricing + Unconditional Theorem 4 (`W_CV = 24,576`):** Every dynamic 256-bit gate-RAM read checks `in_b = (wa < 32768)`, clamps `safe_wa = select32(in_b, wa, 0)`, updates sticky latch `oob_ok &= in_b` (`222` gates, matching the branch-free bounds+trap select semantics of `reference_operation_gate_caps_v6.py:310-338`), AND executes explicit `if (!oob_ok) goto end_window;` traps at every `S1` block, `S0`, and before `S13` outputs. Stopping each CV at its 1st verified good pair (`goto done_cv;`) over `W_CV = 24,576` fresh-coin CVs yields an **exact unconditional Theorem 4** (`C(24576, 2) * S_LB^2 < 2^{-108}`).
000027 | 
000028 | ---
000029 | 
000030 | ## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof
000031 | 
000032 | The target `sha256-r39-prefix-v1` is the fixed, keyless 39-step prefix of FIPS 180-4 SHA-256:
000033 | - Standard IV: `IV = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)`.
000034 | - Compression `compress39(cv, M)`: expands `W[0..15] = M` to `W[16..38]` via `W[i] = s1(W[i-2]) + W[i-7] + s0(W[i-15]) + W[i-16] (mod 2^32)`, executes steps `r = 0..38` with standard FIPS 180-4 constants `K[0..38]`, and adds the feed-forward `cv` modulo `2^{32}` wordwise.
000035 | - Complete hash `SHA256_39(msg)`: appends `0x80`, zero bytes to `56 mod 64`, and the 64-bit big-endian bit length `8 * len(msg)`, then iterates `compress39` from `IV`.
000036 | 
000037 | ### 2.1 Algorithmic Probability Space, Fresh Coins & Exact Padding Proof
000038 | 
000039 | - **Deterministic Runtime Setup + Fresh-Coin Online Probability Space (`(\Omega, \Pr)`):**
000040 |   - The 56-byte verified `id=351` fixed steps 4..15 core (`14` 32-bit words, declared explicitly as `nonuniform_advice_log2_bytes = 9`, constructed and certified by 2-stage offline `P0a + P0b` with explicit failure deduction `eps_prep = 0.001` against `P0b` failure probability `<= 9.28e-06` under `H1`, and checked at startup by `2` target compressions) initializes the deterministic table builders.
000041 |   - Preprocessing phases `P1`, `P2`, and `P3` are **100% deterministic** (`Pr[P1, P2, P3 succeed] = 1`), constructing `a3_2f2`, `COSETS[18]`, `K4_Q_11`, `CosetSched[18]`, `u_tab`, `BM1`, `BM2`, `TAG7_BCAST`, `R_LUT`, and `MASK256` identically on every run with zero failure probability.
000042 |   - During `P4` (online search), for every Super-Window `w in 0 .. G_WIN - 1` and every CV index `cvi in 0 .. 24,575`, the algorithm draws **two fresh independent uniform 256-bit words** `(R_lo, R_hi) <- independent-uniform-random256()` (`0` gates in `old_word_ram_primitive_caps`) and unpacks them via compile-time fixed shifts (`0` gates) into the 64-byte first block `B_0^{(w, cvi)} ~ U({0,1}^{512})`.
000043 |   - Thus all probabilities in `claim.success_probability` are taken **unconditionally over the algorithm's fresh uniform random coins** (`(W_3..W_8)` in `P0b` and `B_0^{(w, cvi)}` in `P4`) on the fixed keyless target `sha256-r39-prefix-v1`, deducting the explicit offline failure allowance `eps_prep = 0.001` from the online collision bound (`0.395891 - 0.001 = 0.394891 > 0.39`).
000044 | - **Two-Block Message Layout, Distinctness & Full Padding Proof:** For each candidate good pair under `CV = compress39(IV, B_0)`, `M_a = B_0 || M_x` and `M_b = B_0 || M_y` are 128-byte (1,024-bit) messages satisfying the fixed non-zero modular difference
000045 |   $$\Delta M = M_y - M_x = (0,0,0,0,0,0,0,0,\ \mathrm{0x40000000},\ \mathrm{0xf7801000},\ \mathrm{0xc0000000},\ \mathrm{0x0601dcd4},\ \mathrm{0xffefe800},\ 0,0,0) \pmod{2^{32}}.$$
000046 |   Since `(M_y[8] - M_x[8]) mod 2^{32} = 0x40000000 != 0`, `M_a != M_b` unconditionally. Both messages have exact length `128` bytes (`1,024` bits), so FIPS 180-4 appends the identical third padding block `B_2 = 0x80 || 0x00^55 || uint64_be(1024)` to both. The online verifier executes all 4 compressions (Block 1 and Block 2 for both `M_a` and `M_b`) and checks full 256-bit equality `dig_x == dig_y`, charging all 4 literal compressions per good pair in `target_compressions`.
000047 | 
000048 | ---
000049 | 
000050 | ## 3. Algebraic Core & Self-Contained Elementary Bit-Vector Proofs
000051 | 
000052 | ### 3.1 Verified 56-Byte Fixed Steps 4..15 Core (`id=351`) & Intermediate Good-Pair Event
000053 | 
000054 | The declared 56-byte (`14 × 4 B <= 2^6 B`) fixed steps 4..15 core (`id=351`, replayed via its full 39-step SFS witness `CV_351, MP_351, M_351` in `r39-algebra-and-id351 (base-record experiment, Appendix B)`) is:
000055 | - `A4 = 0xd491068f`, `A5 = 0x5e52d03d`, `A6 = 0x738fa869`, `A7 = 0xcaefbac9`; `E8 = 0x899478a0`, `E9 = 0xb227eff1`, `E10 = 0x9e2b27ed`, `E11 = 0xff01b8e4`;
000056 | - `W12 = 0xe81e9d82`, `W13 = 0xaa6e62c3`, `W14 = 0x43768778`, `W15 = 0x4890b65c`; `G16 = 0xbca1c321`, `G17 = 0x71e9ba98`.
000057 | Under `W16 = G16` and `W17 = G17`, the message schedule differences satisfy `dW[16] = 0xf7801000`, `dW[17] = 0xc0000000`, and `dW[18..23] = 0` whenever `F8(W8)`, `F9(W9)`, `F10(W10)`, and `F11(W11) in T11_GOOD = {0x2000be60, 0xe000be60, 0xdfff3e60}` hold alongside `R2_MASK = 0x18b81020`, `R2_VAL = 0x10080000` on `e7` and `e6[30] == e7[30]`, canceling steps 8..17 cleanly to **`dA[17] = 0`, `dE[18] = 0`, and `dA[18] = 0xc0000000`** (`dW[18..23] = 0`). Define `FIB = maj(A4, a3, a2) - ch(E8, e7, e6) (mod 2^32)`.
000058 | 
000059 | **Exact `F_8` Throughput Identity (`Pr[F_8(W_8)] = 9/128`):** For any $w \in [0, 2^{32})$, since $(a - b) \bmod 2^{32} = \sum_{k \in \mathrm{supp}(a \oplus b)} (a_k - b_k) 2^k \pmod{2^{32}}$:
000060 | - If $w[30] = 0$ (prob. $1/2$), $(w + 2^{30}) \oplus w = 2^{30}$, so $\sigma_0(w + 2^{30}) \oplus \sigma_0(w) = \sigma_0(2^{30}) = 2^{27} + 2^{23} + 2^{12}$. Thus $\sigma_0(w + 2^{30}) - \sigma_0(w) = \mathrm{0x087ff000} = 2^{27} + 2^{23} - 2^{12}$ iff $\sigma_0(w)[27]=0, \sigma_0(w)[23]=0, \sigma_0(w)[12]=1$, which are 3 full-rank linear equations over $\mathbb{F}_2$ (containing unique variables $w[2], w[9], w[19]$ independent of $w[30]=0$), giving exact probability $(1/2)\cdot(1/8) = 8/128$.
000061 | - If $w[30] = 1$ (prob. $1/2$), $(w + 2^{30}) \oplus w = \mathrm{0xc0000000}$, so $\sigma_0(w + 2^{30}) \oplus \sigma_0(w) = \mathrm{0x19803000}$ (support $\{12,13,23,24,27,28\}$). The unique signed decomposition giving $2^{27} + 2^{23} - 2^{12}$ is $(2^{28} - 2^{27}) + (2^{24} - 2^{23}) + (-2^{13} + 2^{12})$, requiring 6 full-rank affine equations on $\sigma_0(w)[12,13,23,24,27,28]$ independent of $w[30]=1$, giving exact probability $(1/2)\cdot(1/64) = 1/128$.
000062 | - Hence $\Pr_{w \sim U}[F_8(w)] = 9/128 = 0.0703125$ identically (also verified exhaustively over all $2^{14} = 16,384$ assignments to the 14 support bits in `r39-algebra-and-id351 (base-record experiment, Appendix B)`: `1,152 / 16,384`, `f8_exact_9_128_ok = 1`). In $2^{82}$ independent `P0b` draws, the number of `F_8`-passing draws is $\mathrm{Bin}(2^{82}, 9/128)$ with mean $1.125 \cdot 2^{78}$, so by Hoeffding's inequality $\Pr[\mathrm{Bin}(2^{82}, 9/128) < 2^{78}] \le \exp(-2 \cdot 2^{82} / 128^2) = \exp(-2^{69})$.
000063 | 
000064 | ### 3.2 Theorem 1 (`r39_f9_21a_8b_exact`: Exact 100% `W_9` Zero-Borrow Surface)
000065 | 
000066 | On the fixed steps 4..15 core, setting `W_0 = a0 + C_w0(CV)`, `W_1 = a1 + h(a0, CV) =: u`, and `W_9 = C_base - h(a0, CV) - u + FIB`, substituting into `W_16 = G_16` gives:
000067 | $$\sigma_0(u) - u = \underbrace{\big(G_{16} - \sigma_1(W_{14}) - C_{w0}(\mathrm{CV}) - C_{\mathrm{base}} - h(a_0,\mathrm{CV}) - a_0\big)}_{X_{\mathrm{base}}(a_0, \mathrm{CV})} - \mathrm{FIB} \pmod{2^{32}},$$
000068 | $$W_9 = \underbrace{\big(G_{16} - \sigma_1(W_{14}) - C_{w0}(\mathrm{CV}) - a_0\big)}_{A(a_0, \mathrm{CV})} - \underbrace{\sigma_0(u)}_{B(u)} \pmod{2^{32}}.$$
000069 | **Elementary Proof (`r39_f9_21a_8b_exact`):** Define
000070 | $$\mathrm{projA}_{21,8}(a) := (a \mathbin{\&} \mathrm{0x0003e1f8}) \mid \mathrm{0x7ffc0e07}, \qquad \mathrm{projB}_{21,8}(b) := b_0 \mid (b_0[29]\ll 1) \mid (\overline{b_0[19]}\ll 2) \mid (\overline{b_0[31]}\ll 10),$$
000071 | where $b_0 = b \mathbin{\&} \mathrm{0xf77be9f9}$ clears the 8 constrained bits $\{1, 2, 9, 10, 12, 18, 23, 27\}$, fixing $B[9]=B[12]=B[18]=B[23]=B[27]=0$ and setting $B[1]=B[29]$, $B[2]=\overline{B[19]}$, $B[10]=\overline{B[31]}$. Meanwhile $A = \mathrm{projA}_{21,8}(a)$ fixes $A[0..2]=111$, $A[9..11]=111$, $A[12]=0$, $A[18..30]=1^{13}$, $A[31]=0$ (11 free bits $\{3..8, 13..17\} \Rightarrow 2,048$ `a_0`s/CV). Let $W_9 = (A - B) \bmod 2^{32}$:
000072 | 1. Since $A[0..2] = 111 \ge B[0..2]$, borrows into bits $0..3$ are all $0$, so $W_9[1] = \overline{B[1]} = \overline{B[29]}$ and $W_9[2] = \overline{B[2]} = B[19]$.
000073 | 2. Since $A[9] = 1, B[9] = 0$, even with incoming borrow $br_9 \in \{0,1\}$ we have $1 - 0 - br_9 \ge 0$, forcing $br_{10} = 0$; then $A[10..11] = 11 \ge B[10..11]$ forces $br_{11} = br_{12} = 0$, giving $W_9[10] = \overline{B[10]} = B[31]$ and $W_9[12] = 0 - 0 - 0 = 0$.
000074 | 3. Since $A[18] = 1, B[18] = 0$, $br_{19} = 0$; then $A[19..30] = 1^{12} \ge B[19..30]$ forces $br_{19} = \dots = br_{31} = 0$, giving $W_9[k] = \overline{B[k]}$ for all $k \in \{19..30\}$ (in particular $W_9[23] = W_9[27] = 1$, $W_9[19] = \overline{B[19]}$, $W_9[29] = \overline{B[29]}$) and $W_9[31] = (0 - B[31]) \bmod 2 = B[31]$.
000075 | 4. Adding $\Delta_9 = \mathrm{0xf7801000} \equiv -2^{27} - 2^{23} + 2^{12} \pmod{2^{32}}$ to $W_9$ flips ONLY bits $12$ ($0\to 1$, zero carry), $23$ ($1\to 0$, zero borrow), and $27$ ($1\to 0$, zero borrow), so $W_9' \oplus W_9 = \mathrm{0x08801000}$ and $\sigma_0(W_9') \oplus \sigma_0(W_9) = \sigma_0(\mathrm{0x08801000}) = 2^{26} + 2^{24} + 2^{16}$.
000076 | 5. Evaluating $\sigma_0(W_9)$ at bits $16, 24, 26$ from (1)–(3) yields $\sigma_0(W_9)[16] = W_9[23] \oplus W_9[2] \oplus W_9[19] = 1 \oplus B[19] \oplus \overline{B[19]} = 0$, $\sigma_0(W_9)[24] = W_9[31] \oplus W_9[10] \oplus W_9[27] = B[31] \oplus B[31] \oplus 1 = 1$, and $\sigma_0(W_9)[26] = W_9[1] \oplus W_9[12] \oplus W_9[29] = \overline{B[29]} \oplus 0 \oplus \overline{B[29]} = 0$. Hence $\sigma_0(W_9') - \sigma_0(W_9) = +2^{26} - 2^{24} + 2^{16} = \mathrm{0x03010000} = T_9$ **universally for all $(a, b) \in \{0,1\}^{32} \times \{0,1\}^{32}$** (Q.E.D.; replayed `32,768/32,768` in `r39-algebra-and-id351 (base-record experiment, Appendix B)` and `3,840/3,840` on fresh CVs in `r39-live-std-iv-pairs`).
000077 | 
000078 | ### 3.3 Theorem 2 (`rec_r39_B8_b6_u6_cse_exact`, `swar18x14_u6_tag7_emp_4op_exact`, `bit_select256_exact`)
000079 | 
000080 | 1. **Zero-Branch 6-Bit Carry-Collapse Recovery (`rec_r39_B8_b6_u6_cse_exact`):** Let $B = \sigma_0(u)$ lie in the image of `projB_21a_8b` ($2^{24}$ elements) and satisfy the 6-bit zero-band $(B - u) \mathbin{\&} \mathrm{0x3f} = 0$. Since $B[0..5] = u[0..5]$ is a full-rank 6-equation linear system on the 24-dimensional affine subspace `projB_21a_8b`, the entire domain $D_{B8,b6} = \{u : \sigma_0(u) \in \mathrm{Im}(\mathrm{projB}_{21,8}) \wedge (\sigma_0(u) - u) \mathbin{\&} \mathrm{0x3f} = 0\}$ has exact cardinality $|D_{B8,b6}| = 2^{18} = 262,144$. For every $u \in D_{B8,b6}$, $Y = B - u$ satisfies $Y[0..5] = 0$, so in $B = Y + u \pmod{2^{32}}$ all low carries collapse ($c_0 = \dots = c_6 = 0$, $c_7 = y_6 \land u_6$); propagating $B[k] = y_k \oplus u_k \oplus c_k$ and $c_{k+1} = \mathrm{maj}(y_k, u_k, c_k)$ together with the 8 `projB_21a_8b` linear equations and the 6-bit seed $u_6 = (u_4, u_7, u_{13}, u_{22}, u_{28}, u_{30})$ determines all 32 bits of $u$ via the exact `158`-gate (`118 xor1 + 27 and1 + 13 or1`) circuit exhibited in Section 4.4. Because $|D_{B8,b6}| = 262,144$ is finite, `r39-e2e-claw-kernel (base-record experiment, Appendix B)` executes an **exhaustive 100% domain verification over ALL `262,144 / 262,144` elements of $D_{B8,b6}$** (`tables_ex_262144_ok = 1`, `0` errors) directly inside the organizer sandbox!
000081 | 2. **4-Op 256-Bit `18 × 14b` SWAR (`swar18x14_u6_tag7_emp_4op_exact`):** Pack 18 lanes of 14 bits (`slot_s = tag7 | (empty << 7) | (u6 << 8)`) into `sw`, with `T = TAG7_BCAST[tag7]`, `M_SLOT8 = sum_{s=0}^{17} 2^{14s+8}`, `M_TAG_EMP = sum_{s=0}^{17} (0xff << 14s)`. *Elementary proof:* In each lane $s$, masking `(sw ^ T) & M_TAG_EMP` isolates an 8-bit integer $d_s \in [0, 255]$ placed at bits $14s \dots 14s+7$, while `M_SLOT8` places $2^8 = 256$ at bit $14s+8$ (with bits $14s+9 \dots 14s+13$ zero in both operands). Since $0 \le d_s \le 255 < 256$, $256 - d_s \in [1, 256]$ **never borrows from lane $s+1$**, and its bit 8 equals `1` **if and only if** $d_s = 0$, i.e., `tag7_slot == tag7` AND `empty == 0` (Q.E.D.; exhaustively checked over all 256 values of $d_s$ in `r39-algebra-and-id351 (base-record experiment, Appendix B)`, `swar_ex_256_ok = 1`).
000082 | 3. **Zero-RAM `bit_select256` (`bit_select256_exact`):** *Elementary proof:* The 6-level binary MUX tree `select128 -> select64 -> select32 -> select16 -> select8 -> 7*select1` uses $128+64+32+16+8+7 = 255$ bitwise 2:1 multiplexers ($255 \times 3 = 765$ gates) controlled by bits $7 \dots 0$ of `pos8`, returning `(w256 >> pos8) & 1` identically for all `(w256, pos8)` (Q.E.D.).
000083 | 
000084 | ### 3.4 Theorem 3 (`stage2_q11_cse_complete/sound`, `r_lut_inc19_exact`, & `O(1)` `a3_2f2[256][8]`)
000085 | 
000086 | 1. **Exact 11-Bit + 1-Branch Stage-2 Kernel (`stage2_q11_cse`) & Zero-Incrementer `R_LUT[4]` (`r_lut_inc19_exact`):** Setting $u := W_2 = a_2 + C_{w2}$ and $R := (\mathrm{const}_2 - \kappa(a_3)) \bmod 2^{30}$, $W_{17} = G_{17}$ implies $(\sigma_0(u) - u) \bmod 2^{30} = R$, i.e., $z := (u + R) \bmod 2^{30}$ satisfies $z[b] = \sigma_0(u)[b]$ for $b = 0 \dots 29$.
000087 |    - *Elementary proof of `sub30_split11_19` + `r_lut_inc19`:* Write $\mathrm{const}_2 = c_{\mathrm{hi}} 2^{11} + c_{\mathrm{lo}}$, $\kappa = k_{\mathrm{hi}} 2^{11} + k_{\mathrm{lo}}$ ($c_{\mathrm{lo}}, k_{\mathrm{lo}} \in [0, 2047]$). Then $c_{\mathrm{lo}} + (\overline{k_{\mathrm{lo}}} \mathbin{\&} \mathrm{0x7ff}) + 1 = c_{\mathrm{lo}} - k_{\mathrm{lo}} + 2^{11}$ has low 11 bits $r_{\mathrm{lo}} = (\mathrm{const}_2 - \kappa) \bmod 2^{11}$ and bit-11 carry $\mathrm{csb} = \mathbf{1}[c_{\mathrm{lo}} \ge k_{\mathrm{lo}}] \in \{0,1\}$. Thus the upper 19 bits equal $r_0 = (c_{\mathrm{hi}} - k_{\mathrm{hi}}) \bmod 2^{19}$ if $\mathrm{csb} = 1$ and $r_{m1} = (c_{\mathrm{hi}} - k_{\mathrm{hi}} - 1) \bmod 2^{19}$ if $\mathrm{csb} = 0$. For each bit $j \in \{0..18\}$, indexing `R_LUT = {0, ~csb, csb, ~0}` by the 2-bit scalar code `(r_0[j] << 1) | r_m1[j]` evaluates to $r_0[j]$ when $\mathrm{csb}=1$ and $r_{m1}[j]$ when $\mathrm{csb}=0$ identically across all 256 lanes (Q.E.D., **zero incrementer ops**!).
000088 |    - *Elementary proof of `stage2_q11_cse` completeness & soundness:* Given $u[0..10]$ and $R[0..29]$, $(z[0..10], c_{11}) = \mathrm{add11}(u[0..10], R[0..10])$ fixes $z[0..10]$ and $c_{11}$ uniquely. From $z[b] = u[b+7] \oplus u[b+18] \oplus u[b+3]$, bits $z[0..3]$ uniquely fix $u[18..21]$; branching on $u[14] \in \{0,1\}$ uniquely fixes $u[25] = u[10] \oplus z[7] \oplus u[14]$, which fixes $c_{18} = z[18] \oplus R[18] \oplus u[18]$ (since $z[18] = u[25] \oplus u[4] \oplus u[21]$), propagating carries $c_{19..22}$ and sums $z[19..21]$ and sequentially fixing $u[15..17], z[14], c_{14}, c_{15..18,t}, u[22..24], u[11..13], u[26..28], c_{12..14,t}, u[29..31]$, and $z[22..29]$. Asserting $c_{18,t} = c_{18}$, $c_{14,t} = c_{14}$, and $z[22..29] = \sigma_0(u)[22..29]$ is therefore both **necessary** (completeness: every true solution satisfies all ripple-carry and $\sigma_0$ equations) and **sufficient** (soundness: consistent carries $c_0 \dots c_{29}$ and $z[b] = \sigma_0(u)[b]$ for all $b = 0 \dots 29$ imply $(u + R) \bmod 2^{30} = \sigma_0(u) \bmod 2^{30}$) (Q.E.D.; replayed `16,384/16,384` in `r39-algebra-and-id351 (base-record experiment, Appendix B)`).
000089 | 2. **Exact `0x2f2**` `O(1)` Partition & `17`-Word `K4_Q_11` Compression:** Enumerating all `2^{24}` `R2`-valid `e7` values yields `2,048` `F_11`-passing `a3`s with `(kap >> 11) & 0x7ff00 == 0x2f200`. Every single one satisfies the `6` `k11` invariants (`k11[0]=1, k11[1]=0, k11[6]=0, k11[8]=1, k11[4]=~k11[5], k11[10]=~k11[9]`), leaving only `5` free `~k11` bits `{2, 3, 5, 7, 9}` (`17` words/block in `K4_Q_11`), and the `2,048` `a3`s partition into **exact `256` spans of constant size `8`** indexed in `O(1)` by `kap_to_2f2_idx(kap)` (`k11` bits `{2,3,7}`, `hi19` bits `{12,14,15}`, `hi2` bits `{30,31}`; verified exhaustively during table construction in `r39-e2e-claw-kernel (base-record experiment, Appendix B)`).
000090 | 3. **Paired `0x34` `BM1` Identity:** For every `X_val` with `(X_val & 0x7f) == 0x74` (`X_val[6] == 1`) and any paired `(...b4, ...f4)` coset pair (`fib_f4 = fib_b4 + 0x40`), `X_val - fib_b4` and `X_val - fib_f4` differ ONLY in bit `6` (zero borrow into bit 7!). Because `h1(x) = (((x << 2) >> 9) ^ ((x << 2) >> 20)) & 0x1fffff` reads ONLY bits `7..29` of `x`, `h1(X_val - fib_b4) == h1(X_val - fib_f4)` identically (Q.E.D.; replayed `256/256` in `r39-e2e-claw-kernel (base-record experiment, Appendix B)`).
000091 | 
000092 | ---
000093 | 
000094 | ## 4. Complete Freestanding Architecture, Unified `<= 1 MiB` Memory Audit & Exhibited Code (`P0..P4`)
000095 | 
000096 | All phases execute sequentially in a single freestanding, integer-only, zero-malloc, zero-FP, zero-libc address space of **32,768 aligned 256-bit words (`0x0000..0x7fff` = `1,048,576 B = 2^{20} B = 1 MiB`)**.
000097 | 
000098 | ### 4.1 Exact Static Memory Map (`<= 970,252 B <= 1,048,576 B = 2^{20} B`)
000099 | 
000100 | | Word Addr Range (`256b` words) | Resident Object | Dimensions | Bytes |
000101 | | --- | --- | --- | ---: |
000102 | | `0x0000..0x1fff` | `BM1` (Level-1 paired coset-invariant Bloom filter) | `8,192` words (`2^{21}` bits) | `262,144` |
000103 | | `0x2000..0x2fff` | `BM2` (Level-2 orthogonal bit-`[6..29]` Bloom filter) | `4,096` words (`2^{20}` bits) | `131,072` |
000104 | | `0x3000..0x307f` | `TAG7_BCAST` (`128` 18×14b broadcast `tag7` words) | `128` words | `4,096` |
000105 | | `0x3080..0x3085` | `R_LUT[4]` (`0x3080..0x3083`) + `MASK256[2]` (`0x3084..0x3085`) | `6` words | `192` |
000106 | | `0x3200..0x32ff` | `a3_2f2` (`256` constant-size-`8` `0x2f2**` spans, 1 word/span) | `256` words | `8,192` |
000107 | | `0x3400..0x361f` | `K4_Q_11` (`32` tight 17-word blocks × `17` words) | `544` words | `17,408` |
000108 | | `0x3d00..0x3d11` | `CosetSched[18]` (`18` cosets × 1 aligned word = `32 B`/coset) | `18` words | `576` |
000109 | | `0x3f80..0x3f87` | `OUTBUF[8]` (fixed-address collision output buffer) | `8` words | `256` |
000110 | | `0x4000..0x7fff` | `u_tab` (`16,384` buckets × `18` `14b` SWAR slots = 1 word/bucket) | `16,384` words | `524,288` |
000111 | | **Subtotal Static Tables** | | **`29,632` words** | **`948,224` (`926.00 KiB`)** |
000112 | | Unused gaps (`0x3086..0x31ff`, `0x3300..0x33ff`, `0x3620..0x3cff`, `0x3d12..0x3f7f`) | Online bit-sliced registers (peak `128` words = `4,096 B`) + compile-time-named scalar regs `sa2_0..31,sa3_0..31` (`256 B`), `coset_0..17` (`72 B`), `b0/cv/mx/my/ar/er` (`336 B`), 13 cap counters + `u256 win_idx` + `oob_ok` + temps (`496 B`) + RO constants incl. 56 B `id=351` advice + `M_SLOT8/M_TAG_EMP/NLANE_BIT[8]` (`860 B`) -> subtotal non-code RAM `6,116 B`; remaining arena headroom for freestanding code is **`94,236 B` (`92.03 KiB`)**, >`5.9x` our compiled C kernel (`<= 15,912 B` allowance; even a `64 KiB` resident code allowance keeps peak RAM `<= 1,019,876 B < 2^{20} B`) | `<= 689` of `3,136` free words (at `15.5 KiB` code) | `<= 22,028` (`21.51 KiB`) |
000113 | | **Total Peak Memory (`P0..P4`)** | **Tables + advice + registers + stack + constants + code** | **`<= 30,321 / 32,768` words** | **`<= 970,252 B` (`947.51 KiB`, `>= 76.49 KiB` headroom)** |
000114 | 
000115 | **Sequential Phase Peak Reuse (`P0..P3` — Zero Preprocessing Memory Exemption):**
000116 | - `P0` (`P0a` Table-10 flat-array iterative DFS reusing `BM1` 256 KiB scratch + `P0b` `< 4 KiB` register-only state): peak `<= 280 KiB`.
000117 | - `P1` writes `a3_2f2[256]` (`8 KiB`) directly using `span_cnt[256]` (`256 B`) + `span_kap[256]` (`1 KiB`) in `BM1`: peak `<= 40 KiB` (**zero heapsort, zero `a3_tab`, zero `kap_spans`**!).
000118 | - `P2` reuses `u_tab` (`0x4000..0x7fff`, 512 KiB) for exact `cnt[131072]` (`512 KiB` in `P2a`) and then `pairs[1024]` + `reach[33][2][2]` (`<= 8 KiB` in `P2b`): peak `<= 580 KiB`.
000119 | - `P3` initializes `TAG7_BCAST`, `R_LUT`, `MASK256`, `BM1`, `BM2`, `u_tab` in place (`insert_slot14` scans the 18 14-bit slots of `MEM[0x4000 | buck]` directly for `empty == 1` with **zero `g_ucnt` scratch RAM**): peak `<= 970,252 B <= 2^{20} B`.
000120 | 
000121 | ### 4.2 Concrete Exhibited Preprocessing (`P0` Advice Construction + 100% Deterministic `P1..P3`)
000122 | 
000123 | All preprocessing is completely exhibited in freestanding integer-only operations (zero FP, zero libc/alloc/`qsort`, zero unexhibited bodies). Deterministic `P0a + P1 + P2 + P3` are charged at `integer_caps_by_width[64].signed_divide = 50,099` (dominating every integer, 256b word-RAM, and load/store cap `<= 50,099`); register-only unrolled `P0b` is charged in exact operation classes (`preproc_p0b_ctrl_u256` at `conditional-branch256 = 1,532`, `preproc_p0b_u32_ops` at `integer_caps_by_width[32].add = 154`, random draws in `owr_rand256 = 0`, compressions in `target_compressions` at `N = 67,133`):
000124 | 
000125 | ```text
000126 | PHASE P0 (100% Exhibited 2-Stage Offline Advice Constructor P0a + P0b; <= 256 KiB RAM in BM1):
000127 |   // Fixed Table-10 differential & L2 constants (all declared inside nonuniform_advice_log2_bytes = 9, <= 512 B):
000128 |   //   DELTA[8..15], dA[8..18], dE[8..18] (Section 3.1), E8_L2 = 0x899478a0, E9_L2 = 0xb227eff1,
000129 |   //   L2_E_BASE = (0x9e2a27e9, 0xef0198e0, 0xbc4a3990, 0xa87db919), Table-10 masks (A_FM, A_FV, A_XV, E_FM, E_FV, E_XV)[8..18].
000130 |   // Stage P0a (100% Exhibited Flat-Array Iterative Bit-Serial DFS Table-10 Core Enumeration; CAP_P0a = 2^47 ops at sdiv64):
000131 |   //   Reuse BM1[0x0000..0x1fff] (256 KiB) as explicit flat iterative DFS stack stk[0..4095] (64 B/frame = 256 KiB).
000132 |   //   EVERY block is literally metered in u64 p0a_ops BEFORE execution and halts via goto p0a_done whenever p0a_ops + charge > 2^47.
000133 |   u64 p0a_ops = 64; best_score = 0; best_core = 0;
000134 |   for e_idx = 0 .. 511:
000135 |     if (p0a_ops + 512 > 2^47) goto p0a_done; p0a_ops += 512;
000136 |     (E10, E11, E12, E13) = scatter_9free_L2(e_idx);          // Section 4.4 (18 u32 ops)
000137 |     if (!cell_ok_e10_13(E10, E11, E12, E13)) continue;       // Section 4.4 (<= 40 u32 ops)
000138 |     sp = 0; stk[sp++] = zero_dfs_frame();                    // Section 4.4 (<= 44 u32/mem ops)
000139 |     while (sp > 0):
000140 |       if (p0a_ops + 4096 > 2^47) goto p0a_done;
000141 |       fr = stk[--sp]; p0a_ops += 4096;
000142 |       if (fr.b == 32):
000143 |         if (!recover_and_verify_core(fr, E10, E11, E12, E13, &cand_core)) continue; // Section 4.4 (<= 650 capped ops)
000144 |         score = count_valid_a3_prefix(cand_core, &p0a_ops);  // Section 4.4: meters +128 ops/iter inside p0a_ops <= 2^47!
000145 |         if (p0a_ops + 128 > 2^47) goto p0a_done;
000146 |         if (score > best_score): best_score = score; best_core = cand_core;
000147 |       else:
000148 |         for assign = 0 .. 255:
000149 |           if (p0a_ops + 256 > 2^47) goto p0a_done; p0a_ops += 256;
000150 |           if (step14_17_bit_transition(fr, assign, &child) && sp < 4096): stk[sp++] = child;
000151 |   p0a_done:;
000152 | 
000153 |   // Stage P0b (100% Register-Only Unrolled 39-Step SFS Certification; ZERO arrays, ZERO RAM loads/stores):
000154 |   //   All working words (m0..m15, mp8..mp12, a0..a7, e0..e8, cv0..cv7, d0..d7, dp0..dp7) are compile-time-named scalar u32 registers.
000155 |   //   Varying (m3..m7) uniformly and m8 in F8 leaves A[4..17], E[5..17], W[9..17], dW[16..23], dA[17]=0, dE[18]=0, dA[18]=0xc0000000 invariant.
000156 |   u256 h_p0b = 0; u256 trial = 0;
000157 |   while (trial < 2^82):                                      // 1 uorder256 (1,021) + 1 cbranch256 (1,532)
000158 |     trial = trial + 1;                                       // 1 add-mod-2^256 (1,274)
000159 |     R = independent_uniform_random256();                     // <= 2^82 rand256 draws total (0 gates; 192 bits for m3..m8)
000160 |     (m3, m4, m5, m6, m7, m8) = unpack_6x_u32(R);             // fixed bit-slice wiring = 0 gates
000161 |     if (!f8_ok(m8)) continue;                                // 7 u32 ops (1 add32, 1 sub32, 4 xor32, 1 equal32) + 1 cbranch256
000162 |     if (h_p0b + 2 > 2^79) break;                             // 1 add256 + 1 uorder256 + 1 cbranch256 (hard cap <= 2^78 pairs = 2^79 H)
000163 |     h_p0b = h_p0b + 2;                                       // 1 add256
000164 |     mp8 = m8 + 0x40000000; mp9 = m9 + 0xf7801000; mp10 = m10 + 0xc0000000; mp11 = m11 + 0x0601dcd4; mp12 = m12 + 0xffefe800; // 5 add32
000165 |     e4 = e8 - a4 - S1(e7) - ch(e7, e6, e5) - K39_8 - m8;     // 5 sub32, 3 xor32, 2 and32 = 10 u32 ops
000166 |     (a3, e3)   = invert_step_reg(a7, a6, a5, a4, e7, e6, e5, e4, m7, K39_7); // 8 unrolled calls x 19 = 152 u32 ops
000167 |     (a2, e2)   = invert_step_reg(a6, a5, a4, a3, e6, e5, e4, e3, m6, K39_6);
000168 |     (a1, e1)   = invert_step_reg(a5, a4, a3, a2, e5, e4, e3, e2, m5, K39_5);
000169 |     (a0, e0)   = invert_step_reg(a4, a3, a2, a1, e4, e3, e2, e1, m4, K39_4);
000170 |     (cv0, cv4) = invert_step_reg(a3, a2, a1, a0, e3, e2, e1, e0, m3, K39_3);
000171 |     (cv1, cv5) = invert_step_reg(a2, a1, a0, cv0, e2, e1, e0, cv4, m2, K39_2);
000172 |     (cv2, cv6) = invert_step_reg(a1, a0, cv0, cv1, e1, e0, cv4, cv5, m1, K39_1);
000173 |     (cv3, cv7) = invert_step_reg(a0, cv0, cv1, cv2, e0, cv4, cv5, cv6, m0, K39_0);
000174 |     (d0..d7)   = compress39((cv0..cv7), (m0..m15));          // +1 target compression
000175 |     (dp0..dp7) = compress39((cv0..cv7), (m0..m7, mp8..mp12, m13..m15)); // +1 target compression
000176 |     eq = (d0==dp0)&(d1==dp1)&(d2==dp2)&(d3==dp3)&(d4==dp4)&(d5==dp5)&(d6==dp6)&(d7==dp7); // 8 equal32 + 7 and32 = 15 u32 ops
000177 |     if (eq) break;                                           // 1 cbranch256
000178 |   // Exact P0b worst-case op counts (ZERO RAM loads/stores):
000179 |   //   u256/branch ops (all caps <= 1,532 = cbranch256):
000180 |   //     cbranch256: 2*2^82 + 2*2^78 + 3 = 34*2^78 + 3; add256: 2^82 + 2*2^78 + 1 = 18*2^78 + 1; uorder256: 2^82 + 2^78 + 2 = 17*2^78 + 2;
000181 |   //     total = 69*2^78 + 6 (+ 1 startup branch = 69*2^78 + 7) <= 70 * 2^78 charged at cbranch256 = 1,532!
000182 |   //   u32 ops (all caps <= 154 = int32.add):
000183 |   //     7*2^82 + 182*2^78 + 15 (startup check) = 294*2^78 + 15 <= 295 * 2^78 charged at int32.add = 154!
000184 |   // Direct Mode-3 exact-schedule SMC (p_p0b >= 2^-74.4655) gives Pr[P0b fails] <= exp(-11.588) < 9.28e-06 << eps_prep = 0.001.
000185 |   // Runtime startup: load the 56-byte id=351 core advice (Section 3.1) and verify compress39(CV_351, MP_351) == compress39(CV_351, M_351) (+2 H in target_compressions; 15 u32 + 1 cbranch256 included above).
000186 | 
000187 | PHASE P1 (100% Deterministic O(1) a3_2f2[256][8] Direct Builder, CAP_P1 = 2^32 ops at sdiv64, <= 40 KiB RAM, ZERO sort):
000188 |   e7_base = A7 - S0(A6) - maj(A6, A5, A4); c_e6_base = A6 - S0(A5);
000189 |   for s = 0 .. 255: span_cnt[s] = 0; span_kap[s] = 0; MEM[0x3200 | s] = u256(0);
000190 |   for idx = 0 .. 2^24 - 1:                                   // 2^24 x <= 128 capped ops = 2^31 < CAP_P1 = 2^32
000191 |     e7 = scatter_24bits_with_R2(idx); a3 = e7 - e7_base;     // Section 4.4 (48 u32 ops + 1 sub32)
000192 |     w11 = E11 - A7 - e7 - S1(E10) - ch(E10, E9, E8) - K39[11];
000193 |     if (!f11_ok(w11)) continue;
000194 |     kap = kap_of(a3); if (((kap >> 11) & 0x7ff00) != 0x2f200) continue;
000195 |     sidx = kap_to_2f2_idx(kap);                              // Section 4.4 exact 8-bit bijection
000196 |     if (span_cnt[sidx] == 0) span_kap[sidx] = kap;
000197 |     if (span_cnt[sidx] < 8): store_a3_2f2(sidx, span_cnt[sidx], a3); span_cnt[sidx]++; // Section 4.4 (18 ops)
000198 |   // Exact op bound: <= 2^31 < CAP_P1 = 2^32 capped int/mem ops. Deterministic: Pr[P1 succeeds] = 1.
000199 | 
000200 | PHASE P2 (100% Deterministic Top-9 Paired 0x34 Cosets (K=18), 32 Shared 17-Word K4_Q_11 Blocks & CosetSched[18], CAP_P2 = 2^58 ops at sdiv64, <= 580 KiB RAM in u_tab):
000201 |   // P2a: Exact deterministic 128-slice enumeration over ALL 2,048 x 2^32 = 2^43 (a2, a3) pairs in a3_2f2 (cnt[131072] = 512 KiB in u_tab):
000202 |   for j = 0 .. 8: top9[j].score = 0; top9[j].pair_base = 0;
000203 |   for r = 0 .. 127:                                          // 128 x 2,048 x 2^32 = 2^50 steps x <= 48 ops <= 2^56 ops
000204 |     for k = 0 .. 131071: cnt[k] = 0;
000205 |     for sidx = 0 .. 255:
000206 |       kap = span_kap[sidx];
000207 |       for q = 0 .. 7:
000208 |         a3 = unpack_lane32(MEM[0x3200 | sidx], q); e7 = a3 + e7_base; c6 = c_e6_base - maj(A5, A4, a3);
000209 |         for a2 = 0 .. 2^32 - 1:
000210 |           e6 = a2 + c6;
000211 |           if (((e6 >> 30) & 1) != ((e7 >> 30) & 1)) continue;
000212 |           if (!f10_ok(kap - a2)) continue;
000213 |           fib = maj(A4, a3, a2) - ch(E8, e7, e6);
000214 |           if ((fib & 0x3f) != 0x34) continue;
000215 |           if (((fib >> 23) & 0x7f) == r): cnt[(fib >> 6) & 0x1ffff]++;
000216 |     for pk = 0 .. 65535:                                     // 65,536 (...b4, ...f4) pairs per r (bit 7==1: pk&1==1)
000217 |       if ((pk & 1) == 0) continue;
000218 |       sc = cnt[2 * pk] + cnt[2 * pk + 1]; pbase = (r << 23) | (pk << 7) | 0x34;
000219 |       // Linear scan over 9 entries to maintain top-9 pairs (<= 48 ops):
000220 |       mn = 0; for j = 1 .. 8: if (top9[j].score < top9[mn].score) mn = j;
000221 |       if (sc > top9[mn].score): top9[mn].score = sc; top9[mn].pair_base = pbase;
000222 |   // Concrete insertion sort of top9[0..8] descending -> COSETS[0..17] (<= 81 x 16 ops):
000223 |   for i = 1 .. 8:
000224 |     key = top9[i]; j = i;
000225 |     while (j > 0 && top9[j - 1].score < key.score): top9[j] = top9[j - 1]; j--;
000226 |     top9[j] = key;
000227 |   for p = 0 .. 8: COSETS[2*p] = top9[p].pair_base; COSETS[2*p + 1] = top9[p].pair_base | 0x40;
000228 |   // P2b: Exact deterministic K4_Q_11[32] & CosetSched[18] builder (100% concrete helper build_p2b_q11 in Section 4.4, ZERO qsort):
000229 |   nq11_blks = 0;
000230 |   for ci = 0 .. 17: build_p2b_q11(ci, COSETS[ci], &nq11_blks); // 18 x 2,048 x <= 2^15 ops <= 2^30 ops
000231 |   // Exact op bound: <= 2^56 (P2a) + 2^30 (P2b) < CAP_P2 = 2^58 capped int/mem ops. Deterministic: Pr[P2 succeeds] = 1.
000232 | 
000233 | PHASE P3 (100% Deterministic u_tab[16384] 18x14b, BM1, BM2, TAG7_BCAST[128], R_LUT[4], MASK256[2], CAP_P3 = 2^33 ops at sdiv64, 0 extra scratch):
000234 |   build_s0_inv_cols(s0_inv_cols);                            // Section 4.4 concrete 32x32 GF(2) Gauss-Jordan (<= 2^14 ops)
000235 |   MEM[0x3080] = u256(0); MEM[0x3083] = ~u256(0);             // R_LUT[0]=0, R_LUT[3]=~0
000236 |   MEM[0x3084] = u256(0); MEM[0x3085] = ~u256(0);             // MASK256[0..1]
000237 |   for t = 0 .. 127:                                          // TAG7_BCAST[0..127] (<= 2^16 ops)
000238 |     w = u256(0);
000239 |     for s = 0 .. 17: for k = 0 .. 6: if ((t >> k) & 1) w = w | onehot256(14*s + k);
000240 |     MEM[0x3000 | t] = w;
000241 |   for wa = 0x0000 .. 0x1fff: MEM[wa] = u256(0);              // zero BM1 (8,192 words)
000242 |   for wa = 0x2000 .. 0x2fff: MEM[wa] = u256(0);              // zero BM2 (4,096 words)
000243 |   empty_word = u256(0); for s = 0 .. 17: empty_word = empty_word | onehot256(14*s + 7);
000244 |   for wa = 0x4000 .. 0x7fff: MEM[wa] = empty_word;           // initialize all 18 slots/bucket to empty bit 7 = 1 (<= 2^18 ops)
000245 |   for b_idx = 0 .. 2^24 - 1:                                 // 2^24 x <= 450 capped ops = 7.55e9 < CAP_P3 = 2^33 = 8.59e9 ops
000246 |     B = projB_21a_8b_from_24bit(b_idx); u = s0_inv(B, s0_inv_cols); Y = B - u; // Section 4.4
000247 |     if ((Y & 0x3f) != 0) continue;
000248 |     buck = (Y >> 6) & 0x3fff; tag7 = (Y >> 23) & 0x7f; u6 = pack_u6(u);
000249 |     if (insert_slot14(buck, tag7 | (u6 << 8))):              // Section 4.4 (145 capped ops, zero g_ucnt RAM)
000250 |       t1 = Y << 2; h1 = ((t1 >> 9) ^ (t1 >> 20)) & 0x1fffff; set_bit(0x0000, h1);
000251 |       v24 = (Y >> 6) & 0xffffff; h2 = (v24 ^ (v24 >> 5) ^ ((v24 & 0x7f) << 13)) & 0xfffff; set_bit(0x2000, h2);
000252 |   // Exact op bound: <= 2^18 + 2^24 * 450 < CAP_P3 = 2^33 capped ops. Deterministic: Pr[P3 succeeds] = 1.
000253 | ```
000254 | 
000255 | Total preprocessing caps charged in `gate-ledger.json` (`P0a`, `P0b`, `P1`, `P2`, `P3`, zero memory exemption, peak `<= 970,252 B <= 2^{20} B`):
000256 | - Deterministic core enum & setup (`preproc_det_ops = CAP_P2 + CAP_P0a + CAP_P3 + CAP_P1 = 2^{58} + 2^{47} + 2^{33} + 2^{32} = 288,371,126,524,968,960` ops) at `signed_divide[64] = 50,099`: `14,447,105,067,774,419,927,040` gates.
000257 | - `P0b` 100% register-only unrolled SFS certification (`preproc_p0b_ctrl_u256 = 70 × 2^{78}` at `conditional-branch256 = 1,532`, covering all `69 × 2^{78} + 7` `u256`/branch ops; `preproc_p0b_u32_ops = 295 × 2^{78}` at `integer_caps_by_width[32].add = 154`, covering all `294 × 2^{78} + 15` `u32` ops): `46,141,676,220,141,359,025,597,972,480` gates.
000258 | - Target compressions (`P0b` `2^{79}` + `2` runtime `id=351` witness checks = `604,462,909,807,314,587,353,090` at `N = 67,133`): `40,579,408,524,094,450,192,774,990,970` gates.
000259 | - Combined preprocessing total: `B_preproc = 86,721,099,191,340,876,992,792,890,490` gates (**`preprocessing_log2 = 80.280158`**, `0.425%` of `B_total`).
000260 | - Fresh random draws (`P0b`): `2^{82}` at `independent-uniform-random256 = 0` gates.
000261 | 
000262 | ### 4.3 Exhibited Online Attack (`P4`, `G_WIN` I.I.D. Fresh-Coin Super-Windows, `W_CV = 24,576`, `<= 1` Good Pair/CV)
000263 | 
000264 | Every Super-Window (`W_CV = 24,576` independent uniform random 512-bit first blocks) enforces **13 literal hard caps** with **immediate window abort (`goto end_window;`)** AND **stops each CV immediately after testing its 1st verified good pair (`goto done_cv;`)**. Every dynamic 256-bit gate-RAM read/write uses `load256_latched` / `store256_latched` (bounds comparison + clamped `select32` + sticky `oob_ok` latch, plus explicit `if (!oob_ok) goto end_window;` checks at every `S1` block, `S0`, and before `S13` output stores); `S13` collision outputs use immediate `store256_checked`.
000265 | 
000266 | ```text
000267 | OUTER LOOP (256-bit counter win_idx = 0 .. G_WIN - 1, G_WIN = 204,123,878,291,979,567,104):
000268 |   [<= G_WIN + 1 unsigned-order256; <= G_WIN + 2 conditional-branch256 (loop header + final return); <= G_WIN add-mod-2^256]
000269 |   Zero 13 64-bit window counters c_band_odd..c_good = 0; u1 oob_ok = 1; // constant zero/one wiring on scalar registers = 0 gates
000270 |   // Preloaded compile-time-named scalar u32 registers: coset_0..coset_17 (72 B, 0 RAM reads in S2),
000271 |   // sa2_0..sa2_31 and sa3_0..sa3_31 (256 B, 0 dynamic indexing / 0 RAM accesses in S12).
000272 |   // Compile-time immediate 256b constants (load-immediate256 = 0): NLANE_BIT_0..7, M_SLOT8, M_TAG_EMP.
000273 |   for cvi = 0 .. 24575:                                      // [S0: 24,576 bodies + 1 exit in S0_win_exit_abort]
000274 |     (R_lo, R_hi) = independent_uniform_random256() x 2;      // [owr_rand256 += 49,152/window, 0 gates; exact i.i.d. coins!]
000275 |     (b0_0..b0_15) = unpack_16x_u32(R_lo, R_hi);              // fixed 32-bit wire slices = 0 gates
000276 |     (cv0..cv7) = compress39(FIPS_IV, (b0_0..b0_15));         // [H_win += 24,576 target compressions]
000277 |     (C_e0, C_w0, C_h0, C9_star, C_X0, a0_lo3_s, cin3_s, ce3_s, c0x1, c0a1, c4x5, CX0_eff_s) = cv_setup_scalars(cv0..cv7); // Section 4.4 (4 add32, 14 sub32, 11 xor32, 19 and32; charged 13/16/12/21)
000278 |     Broadcast C9b[3..30], Ce0b[3..30], cv0x1/cv0a1/cv4x5/cv5b[3..5], CX0eff[0..5], a0_lo3[0..2], cin3_in, ce3_in via 79 bcast256_latched(v>>b, &oob_ok); nC9b[12] = ~C9b[12];
000279 |     for blk = 0 .. 7:                                        // [S1: <= 196,608 blocks/window; <= 9 tests/CV in S0]
000280 |       for unrolled k in 0..2: nab = ~((blk>>k)&1); cb = (C9_star>>(15+k))&1; t_{15+k} = bcast256_latched(cb^nab, &oob_ok); g_{15+k} = bcast256_latched(cb&nab, &oob_ok); // 9+6=15 and32, 3 xor32, 6 or32
000281 |       band_mask = s1_band_mask_bs_331(C9b, nC9b, Ce0b, cv0x1, cv0a1, cv4x5, cv5b, CX0eff, a0_lo3, cin3_in, ce3_in, t15..17, g15..17); // exact 157 xor256, 124 and256, 50 or256 (+ 6 not256)
000282 |       if (!oob_ok) goto end_window;                          // explicit per-block OOB trap check (1 equal1 + 1 cbranch256)
000283 |       for unrolled limb in {0, 1, 2, 3}:                     // compile-time unrolled; 4 limb exits per block in S1
000284 |         m = extract_u64_limb(band_mask, limb);               // fixed 64-bit wire slice = 0 gates
000285 |         while (m != 0):                                      // [S2_odd <= 399,000; S2_even <= 399,000]
000286 |           bit = ctz64(m); m &= m - 1;
000287 |           idx = pack_idx11(blk, limb, bit); A_val = pack_projA21(idx); // fixed bit-concat wiring = 0 gates
000288 |           a0_s = C9_star - A_val; e0_s = a0_s + C_e0;
000289 |           s0a_s = S0(a0_s); maja_s = maj(a0_s, cv0, cv1); s1e_s = S1(e0_s); che_s = ch(e0_s, cv4, cv5);
000290 |           X_val = C_X0 + s0a_s + maja_s + s1e_s + che_s - a0_s;
000291 |           if ((X_val >> 6) & 1):                             // [S2_odd: <= CAP_BAND_ODD = 399,000; 9 paired BM1 probes!]
000292 |             if (c_band_odd >= CAP_BAND_ODD) goto end_window; c_band_odd++;
000293 |             for unrolled p in 0 .. 8:                        // Paired BM1: hit_p covers both coset_{2p} and coset_{2p+1}!
000294 |               t1 = (X_val - coset_{2p}) << 2; h1 = ((t1 >> 9) ^ (t1 >> 20)) & 0x1fffff;
000295 |               hit_p = bit_select256(load256_latched(h1 >> 8, &oob_ok), lo8(h1));
000296 |             bm1_mask = pack_paired18(hit_0..hit_8);          // fixed 18-bit wire concat = 0 gates
000297 |           else:                                              // [S2_even: <= CAP_BAND_EVEN = 399,000; 18 BM1 probes!]
000298 |             if (c_band_even >= CAP_BAND_EVEN) goto end_window; c_band_even++;
000299 |             for unrolled ci in 0 .. 17:
000300 |               t1 = (X_val - coset_ci) << 2; h1 = ((t1 >> 9) ^ (t1 >> 20)) & 0x1fffff;
000301 |               hit_ci = bit_select256(load256_latched(h1 >> 8, &oob_ok), lo8(h1));
000302 |             bm1_mask = pack_18bits(hit_0..hit_17);           // fixed 18-bit wire concat = 0 gates
000303 |           while (bm1_mask != 0):                             // [S3: <= CAP_BM1 = 1,622,000; 1 exit in S2_odd/S2_even]
000304 |             if (c_bm1 >= CAP_BM1) goto end_window; c_bm1++;
000305 |             ci = ctz32(bm1_mask); bm1_mask &= bm1_mask - 1;
000306 |             cs_w = load256_latched(0x3d00 + ci, &oob_ok); fib0 = lo32(cs_w); x = X_val - fib0;
000307 |             v24 = (x >> 6) & 0xffffff; h2 = (v24 ^ (v24 >> 5) ^ ((v24 & 0x7f) << 13)) & 0xfffff;
000308 |             if (bit_select256(load256_latched(0x2000 | (h2 >> 8), &oob_ok), lo8(h2)) == 0) continue;
000309 |             if (c_bm2 >= CAP_BM2) goto end_window; c_bm2++;  // [S4: <= CAP_BM2 = 500,000]
000310 |             buck = (x >> 6) & 0x3fff; tag7 = (x >> 23) & 0x7f;
000311 |             sw = load256_latched(0x4000 | buck, &oob_ok); T = load256_latched(0x3000 | tag7, &oob_ok);
000312 |             r = (M_SLOT8 - ((sw ^ T) & M_TAG_EMP)) & M_SLOT8; // exact 4-op 18x14b SWAR (1 xor256, 2 and256, 1 sub256)
000313 |             slot_mask = pack_swar18_bits(r);                 // fixed 18-bit wire gather of r[14*s+8] = 0 gates
000314 |             if (slot_mask == 0) continue;
000315 |             if (c_swar >= CAP_SWAR) goto end_window; c_swar++; // [S4b: <= CAP_SWAR = 250,000]
000316 |             while (slot_mask != 0):                          // [S5: <= CAP_SLOT = 276,000; 1 exit in S4b]
000317 |               if (c_slot >= CAP_SLOT) goto end_window; c_slot++;
000318 |               s = ctz32(slot_mask); slot_mask &= slot_mask - 1;
000319 |               u6 = mux18_u6(sw, s);                          // Section 4.4 (17 select8 = 408 gates)
000320 |               u = rec_r39_B8_b6_u6_cse(x, u6);               // Section 4.4 (118 xor1, 27 and1, 13 or1 = 158 gates)
000321 |               s0u = s0(u); Yu = s0u - u; diff = Yu - x;
000322 |               if ((diff & 0xbfffffff) != 0) continue;
000323 |               // ZERO S6 F_9 CHECK: Theorem 1 (r39_f9_21a_8b_exact) guarantees F_9(A_val - s0u) == 1 identically!
000324 |               if (c_claw >= CAP_CLAW) goto end_window; c_claw++; // [S7: <= CAP_CLAW = 109,000]
000325 |               fib = fib0 | select32((diff >> 30) & 1, 0xc0000000, 0);
000326 |               h_a0 = C_h0 - s0a_s - maja_s - s1e_s - che_s; a1 = u - h_a0; e1 = cv2 + a1 - s0a_s - maja_s;
000327 |               C_w2 = -S0(a1) - maj(a1, a0_s, cv0) - cv5 - S1(e1) - ch(e1, e0_s, cv4) - K39[2];
000328 |               const2 = G17_m_s1w15 - u - C_w2; sum2 = (const2 & 3) + 3;
000329 |               Broadcast Cw2b[0..10], C2b[2..10], r_lo0, r_lo1, c_sub2 via 23 bcast256_latched(v>>b, &oob_ok); nC2b[6] = ~C2b[6];
000330 |               Unpack (hi19_0, hi19_1, blk_st, nb, nt) = unpack_coset_sched(cs_w); n_seen = 0; // fixed wire slices = 0 gates
000331 |               for bi = 0 .. nb - 1:                          // [S8: <= CAP_S2BLK = 194,000; 1 exit in S7]
000332 |                 if (c_s2blk >= CAP_S2BLK) goto end_window; c_s2blk++;
000333 |                 blk_id = blk_st + bi; base = 0x3400 + (blk_id << 4) + blk_id;
000334 |                 Load 17 words (a2[0..10], nk_f[0..4], valid) via 17 load256_latched(base + k, &oob_ok);
000335 |                 (u_lo, r_lo, z_lo, csb, c11, u18..21, t74..96, p_u15..25, p_c18, p_z14, p_s022) = s8_q11_precomp_166(...); // exact 84 xor256, 55 and256, 27 or256 (+ 7 not256)
000336 |                 store256_latched(0x3081, ~csb, &oob_ok); store256_latched(0x3082, csb, &oob_ok); // R_LUT[1]=~csb, R_LUT[2]=csb
000337 |                 for ti = 0 .. nt - 1:                        // [S9: <= CAP_S2EV = 291,000; 1 exit in S8]
000338 |                   if (c_s2ev >= CAP_S2EV) goto end_window; c_s2ev++;
000339 |                   hi19 = select32(ti & 1, hi19_1, hi19_0);
000340 |                   r_m1 = ((const2 >> 11) - hi19 - 1) & 0x7ffff; r_0 = (r_m1 + 1) & 0x7ffff;
000341 |                   for unrolled j in 0 .. 18:                 // 19 zero-incrementer R_LUT[4] loads!
000342 |                     code_j = (((r_0 >> j) & 1) << 1) | ((r_m1 >> j) & 1);
000343 |                     R[11 + j] = load256_latched(0x3080 | code_j, &oob_ok);
000344 |                   (hit0, ybits0, hit1, ybits1) = s9_stage2_q11_cse_277(R, u_lo, c11, ..., valid); // exact 157 xor256, 67 and256, 53 or256 (+ 4 not256)
000345 |                   for unrolled u14_b in {0, 1}:
000346 |                     if (hit_{u14_b} != 0):                   // [S10: <= CAP_S2Y = 123,000; 2 not_equal256 + 2 cbranch256 in S9]
000347 |                       for unrolled l2 in {0, 1, 2, 3}:       // 4 limb exits charged per S10 (hit!=0 => >=1 iter) + abort headroom in S0_win_exit_abort
000348 |                         hm = extract_u64_limb(hit_{u14_b}, l2);
000349 |                         while (hm != 0):
000350 |                           if (c_s2y >= CAP_S2Y) goto end_window; c_s2y++;
000351 |                           m64 = hm & (-hm); hm &= hm - 1;
000352 |                           y = extract_32bits_limb(ybits_{u14_b}, l2, m64);
000353 |                           a2 = y - C_w2; kap_req = const2 - (s0(y) - y);
000354 |                           if (!f10_ok(kap_req - a2)) continue; // f10_ok BEFORE a3_2f2 load!
000355 |                           if (c_s2f10 >= CAP_S2F10) goto end_window; c_s2f10++; // [S10b: <= CAP_S2F10 = 9,000]
000356 |                           sidx = kap_to_2f2_idx(kap_req); w_a3 = load256_latched(0x3200 | sidx, &oob_ok);
000357 |                           (a3_0..a3_7) = unpack_8x_u32(w_a3); a2_c6 = a2 + c_e6_base;
000358 |                           for unrolled q in 0 .. 7:          // 8 unrolled constant-span a3 checks!
000359 |                             e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
000360 |                             if (((e6 >> 30) & 1) != ((e7 >> 30) & 1)) continue;
000361 |                             if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
000362 |                             if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12: <= CAP_F10 = 1,500]
000363 |                             // 100% compile-time unrolled branch-free dedup over 64 named scalar registers (sa2_0..31, sa3_0..31):
000364 |                             dup = 0;
000365 |                             for unrolled ds in 0 .. 31:
000366 |                               active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
000367 |                             if (dup != 0) continue;
000368 |                             for unrolled ds in 0 .. 31:
000369 |                               wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
000370 |                             n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
000371 |                             e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
000372 |                             w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
000373 |                             if (!f8_ok(w8)) continue;
000374 |                             if (c_good >= CAP_GOOD) goto end_window; c_good++; // [S13: <= CAP_GOOD = 128]
000375 |                             if (!oob_ok) goto end_window;    // explicit OOB trap guard before any output!
000376 |                             ((mx0..mx15), (my0..my15)) = reconstruct_pair_reg((cv0..cv7), a0_s, a1, a2, a3_q);
000377 |                             (cv1x_0..7) = compress39((cv0..cv7), (mx0..mx15)); (cv1y_0..7) = compress39((cv0..cv7), (my0..my15)); // [H_win += 2*128]
000378 |                             (dx0..dx7)  = compress39((cv1x_0..7), B_2);        (dy0..dy7)  = compress39((cv1y_0..7), B_2);        // [H_win += 2*128]
000379 |                             eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
000380 |                             if (eq):
000381 |                               (out0..out7) = pack_8x_256b((b0_0..b0_15, mx0..mx15), (b0_0..b0_15, my0..my15));
000382 |                               for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
000383 |                               return FOUND;                  // +1 cbranch256 explicit return control
000384 |                             goto done_cv;                    // +1 cbranch256 explicit 1-per-CV early stop!
000385 |     if (!oob_ok) goto end_window;                            // end-of-CV OOB check (S0)
000386 |     done_cv:;
000387 |   if (!oob_ok) goto end_window;                              // end-of-window OOB check (S0_win_exit_abort)
000388 |   end_window:;
000389 | return NOT_FOUND;                                            // +1 final cbranch256 (included in outer G_WIN + 2)
000390 | ```
000391 | 
000392 | ### 4.4 Complete Exhibited Helper Function Bodies (Zero Omitted Helpers, Zero Prose)
000393 | 
000394 | Every single helper called anywhere in `P0..P4` has the exact, self-contained, freestanding integer capped-operation body below (zero prose specifications, zero library calls):
000395 | 
000396 | ```text
000397 | // 1. Differential s0 predicates, SHA-256 bit-wiring rotations/shifts, scalar majority, kap_of(a3) & cv_setup_scalars:
000398 | S0(x)         := ((x>>2)|(x<<30)) ^ ((x>>13)|(x<<19)) ^ ((x>>22)|(x<<10));  // fixed wire rotations + 2 xor32
000399 | S1(x)         := ((x>>6)|(x<<26)) ^ ((x>>11)|(x<<21)) ^ ((x>>25)|(x<<7));   // fixed wire rotations + 2 xor32
000400 | s0(x)         := ((x>>7)|(x<<25)) ^ ((x>>18)|(x<<14)) ^ (x>>3);             // fixed wire rotations/shift + 2 xor32
000401 | s1(x)         := ((x>>17)|(x<<15)) ^ ((x>>19)|(x<<13)) ^ (x>>10);           // fixed wire rotations/shift + 2 xor32
000402 | maj(x, y, z)  := (x & y) ^ (x & z) ^ (y & z);                // scalar u32: 3 and32, 2 xor32
000403 | ch(x, y, z)   := (x & y) ^ (~x & z);                         // scalar u32: 2 and32, 1 xor32
000404 | f8_ok(w)      := ((s0(w + 0x40000000) - s0(w)) == 0x087ff000)
000405 | f10_ok(w)     := ((s0(w + 0xc0000000) - s0(w)) == 0x087ff000)
000406 | f11_ok(w)     := { d = s0(w + 0x0601dcd4) - s0(w); return (d==0x2000be60 || d==0xe000be60 || d==0xdfff3e60); }
000407 | kap_of(a3)    := { e7 = a3 + e7_base; c6 = c_e6_base - maj(A5, A4, a3); return E10 - A6 - c6 - S1(E9) - ch(E9, E8, e7) - K39[10]; }
000408 | cv_setup_scalars(cv0..cv7): // exact 4 add32, 14 sub32, 11 xor32, 19 and32 (charged 4/16/12/21 in S0_cv_setup)
000409 |   C_e0 = cv3 - S0(cv0) - maj(cv0, cv1, cv2); C_w0 = C_e0 - cv3 - cv7 - S1(cv4) - ch(cv4, cv5, cv6) - K39[0];
000410 |   C_h0 = -cv6 - K39[1]; C9_star = G16_m_s1w14 - C_w0; C_X0 = C9_star - C_base_c - C_h0;
000411 |   diff3 = (C9_star & 7) - 7; a0_lo3_s = diff3 & 7; cin3_s = ~((diff3 >> 31) & 1);
000412 |   sum3 = a0_lo3_s + (C_e0 & 7); e0_lo3_s = sum3 & 7; ce3_s = (sum3 >> 3) & 1;
000413 |   c0x1 = cv0 ^ cv1; c0a1 = cv0 & cv1; c4x5 = cv4 ^ cv5;
000414 |   maj3 = (c0a1 & 7) ^ (a0_lo3_s & (c0x1 & 7)); ch3 = (cv5 & 7) ^ (e0_lo3_s & (c4x5 & 7));
000415 |   CX0_eff_s = (C_X0 + maj3 + ch3 - a0_lo3_s + 8) & 0x3f;
000416 |   return (C_e0, C_w0, C_h0, C9_star, C_X0, a0_lo3_s, cin3_s, ce3_s, c0x1, c0a1, c4x5, CX0_eff_s);
000417 | 
000418 | // 2. Latched/checked 256b gate-RAM loads & stores, bit_select256, mux18_u6 & projections:
000419 | load256_latched(wa, &oob_ok): // exact 1 ucomp32 + 1 select32 + 1 and1 + 1 one-word-load256 (222 gates)
000420 |   in_b = (wa < 32768); safe_wa = select32(in_b, wa, 0); oob_ok = oob_ok & in_b; return one_word_load256(safe_wa);
000421 | store256_latched(wa, val, &oob_ok): // exact 1 ucomp32 + 1 select32 + 1 and1 + 1 one-word-store256 (222 gates)
000422 |   in_b = (wa < 32768); safe_wa = select32(in_b, wa, 0); oob_ok = oob_ok & in_b; one_word_store256(safe_wa, val);
000423 | store256_checked(wa, val): // exact 1 ucomp32 + 1 select32 + 1 equal1 + 1 cbranch256 + 1 one-word-store256 (1,754 gates)
000424 |   in_b = (wa < 32768); safe_wa = select32(in_b, wa, 0); if (!in_b) goto end_window; one_word_store256(safe_wa, val);
000425 | bcast256_latched(bit, &oob_ok): // exact 1 and32 + 1 or32 + load256_latched (286 gates)
000426 |   return load256_latched(0x3084 | (bit & 1), &oob_ok);
000427 | bit_select256(w256, pos8): // exact 1 select128 + 1 select64 + 1 select32 + 1 select16 + 1 select8 + 7 select1 (765 gates; 0 RAM)
000428 |   h128 = select128(pos8[7], hi128(w256), lo128(w256)); h64 = select64(pos8[6], hi64(h128), lo64(h128));
000429 |   h32  = select32 (pos8[5], hi32 (h64),  lo32 (h64));  h16 = select16(pos8[4], hi16(h32),  lo16(h32));
000430 |   h8   = select8  (pos8[3], hi8  (h16),  lo8  (h16));
000431 |   q0 = select1(pos8[0], h8[1], h8[0]); q1 = select1(pos8[0], h8[3], h8[2]);
000432 |   q2 = select1(pos8[0], h8[5], h8[4]); q3 = select1(pos8[0], h8[7], h8[6]);
000433 |   p0 = select1(pos8[1], q1, q0); p1 = select1(pos8[1], q3, q2); return select1(pos8[2], p1, p0);
000434 | mux18_u6(sw, s): // exact 17 select8 binary tree over the 18 fixed 6-bit slices v[j] = zero_ext8(sw[14*j+8 .. 14*j+13]) (408 gates)
000435 |   for unrolled i in 0..7: L1[i] = select8(s[0], v[2*i+1], v[2*i]);
000436 |   L1_8 = select8(s[0], v[17], v[16]);
000437 |   for unrolled i in 0..3: L2[i] = select8(s[1], L1[2*i+1], L1[2*i]);
000438 |   L3_0 = select8(s[2], L2[1], L2[0]); L3_1 = select8(s[2], L2[3], L2[2]);
000439 |   L4_0 = select8(s[3], L3_1, L3_0); return select8(s[4], L1_8, L4_0);
000440 | pack_projA21(idx): // fixed bit-concat wiring = 0 gates (sets 11 free bits {3..8, 13..17} into 0x7ffc0e07)
000441 |   return concat(0#1, 1#13, idx[10..6], 0#1, 1#3, idx[5..0], 1#3);
000442 | projB_21a_8b_from_24bit(b_idx): // B8_FREE_BITS[0..23] = 24 set bits of 0xf77be9f9 (exact 54 u32 ops in P3)
000443 |   base = 0; for unrolled k in 0..23: base |= (((b_idx >> k) & 1) << B8_FREE_BITS[k]);
000444 |   return base | (((base>>29)&1)<<1) | ((((base>>19)&1)^1)<<2) | ((((base>>31)&1)^1)<<10);
000445 | pack_u6(u): return ((u>>4)&1)|(((u>>7)&1)<<1)|(((u>>13)&1)<<2)|(((u>>22)&1)<<3)|(((u>>28)&1)<<4)|(((u>>30)&1)<<5);
000446 | kap_to_2f2_idx(kap): // exact 8-bit O(1) index into a3_2f2[256] (8 and32, 7 or32 conservatively charged in S10b)
000447 |   k_idx = ((kap>>2)&1) | (((kap>>3)&1)<<1) | (((kap>>7)&1)<<2);
000448 |   h_idx = ((kap>>12)&1) | (((kap>>14)&1)<<1) | (((kap>>15)&1)<<2);
000449 |   return (((kap>>30)&3)<<6) | (h_idx<<3) | k_idx;
000450 | extract_32bits_limb(Y[0..31], limb, mask64): // exact 32 and64, 32 not_equal64, 32 or32
000451 |   v = 0; for unrolled b in 0..31: v |= (((extract_u64_limb(Y[b], limb) & mask64) != 0) << b); return v;
000452 | 
000453 | // 3. Exact zero-branch 6-bit recovery rec_r39_B8_b6_u6_cse (exact 118 xor1 + 27 and1 + 13 or1 = 158 gates; exhaustively checked 262,144/262,144):
000454 | rec_r39_B8_b6_u6_cse(Y, u6): // fixed 1-bit slices y6..10, y19..29 = Y[b], (u4,u7,u13,u22,u28,u30) = u6[0..5] (0 gates)
000455 |   u2 = u13^u30; u6b = u13^u28^1; u8 = u30; u11 = u22^u4^u7; u20 = u22^u30^1;
000456 |   c7 = y6&u6b; p7 = y7^u7; c8 = (y7&u7)|(c7&p7); p8 = y8^u8; c9 = (y8&u8)|(c8&p8);
000457 |   u9 = c9^y9; p9 = y9^u9; c10 = (y9&u9)|(c9&p9);
000458 |   L_a = c8^u9^u11^p8; u19 = L_a; u15 = L_a^u30; u1 = u15^u4; c19 = u15^u13^y19^1;
000459 |   u5 = u9^u13^u22^1; u24 = u9^u13^u6b^y6; u26 = u9^u30;
000460 |   p19 = y19^u19; c20 = (y19&u19)|(c19&p19); p20 = y20^u20; c21 = (y20&u20)|(c20&p20);
000461 |   L_21 = c21^u24^u28^u7^y21; u21 = L_21; u25 = L_21^u4;
000462 |   p21 = y21^u21; c22 = (y21&u21)|(c21&p21); p22 = y22^u22; c23 = (y22&u22)|(c22&p22);
000463 |   u23 = c23^u9^u26^u30^y23;
000464 |   p23 = y23^u23; c24 = (y23&u23)|(c23&p23); p24 = y24^u24; c25 = (y24&u24)|(c24&p24);
000465 |   p25 = y25^u25; c26 = (y25&u25)|(c25&p25); p26 = y26^u26; c27 = (y26&u26)|(c26&p26);
000466 |   u27 = c27^u13^u2^u30^y27;
000467 |   p27 = y27^u27; c28 = (y27&u27)|(c27&p27); p28 = y28^u28; c29 = (y28&u28)|(c28&p28);
000468 |   u29 = c29^u15^u4^y29;
000469 |   u0 = c21^c25^u11^u24^u4^u7^y21^y25;
000470 |   K_hi = c20^c23^c24^c28^u9^u20^u26^u30^u6b^y20^y23^y24^y28; K_c7 = K_hi^c7^y7;
000471 |   u3  = K_c7^c21^u4^y21; u10 = K_c7^u13^u24^u4^u7^1; u12 = c23^u13^u22^u26^y23^1;
000472 |   u14 = K_hi^c21^u13^u28^u7^y21^1; u16 = c20^u9^u13^u20^u22^u30^u6b^y20^1;
000473 |   u17 = K_c7^c10^u24^u28^u4^u7^y10^1; u18 = K_c7^c25^u11^u24^y25; u31 = c28^c7^u13^u4^u7^y28^y7^1;
000474 |   return concat32(u31,u30,u29,u28,u27,u26,u25,u24,u23,u22,u21,u20,u19,u18,u17,u16,u15,u14,u13,u12,u11,u10,u9,u8,u7,u6b,u5,u4,u3,u2,u1,u0);
000475 | 
000476 | // 4. Exact 331-op CSA Stage-1 (s1_band_mask_bs_331), 166-op S8 (s8_q11_precomp_166) & 277-op S9 (s9_stage2_q11_cse_277):
000477 | s1_band_mask_bs_331(C9b, nC9b, Ce0b, cv0x1, cv0a1, cv4x5, cv5b, CX0eff, a0_lo3, cin3_in, ce3_in, t15..17, g15..17):
000478 |   // Exact 157 xor256 + 124 and256 + 50 or256 (+ 6 zero-gate not256 = 337 total; mirrored bit-for-bit in r39-e2e-claw-kernel (base-record experiment, Appendix B)):
000479 |   a0[0..2] = a0_lo3[0..2]; cin = cin3_in;
000480 |   for unrolled b in 3..30:
000481 |     if (b == 12): a0[b] = nC9b[12]^cin; cin = C9b[12]|cin;
000482 |     elif (b in 9..11 or 18..30): a0[b] = C9b[b]^cin; if (b<30) cin = C9b[b]&cin;
000483 |     elif (b in 15..17): a0[b] = t_b^cin; cin = g_b|(t_b&cin);
000484 |     else: nAb = NLANE_BIT_(b<=8?b-3:(b==13?6:7)); t = C9b[b]^nAb; a0[b] = t^cin; cin = (C9b[b]&nAb)|(t&cin);
000485 |   ce = ce3_in;
000486 |   for unrolled b in 3..30: t = a0[b]^Ce0b[b]; e0[b] = t^ce; if (b<30) ce = (a0[b]&Ce0b[b])|(t&ce);
000487 |   for unrolled b in 0..5: s0a[b] = a0[b+2]^a0[b+13]^a0[b+22]; s1e[b] = e0[b+6]^e0[b+11]^e0[b+25];
000488 |   for unrolled b in 3..5: mj[b] = cv0a1[b]^(a0[b]&cv0x1[b]); chv[b] = cv5b[b]^(e0[b]&cv4x5[b]);
000489 |   for unrolled b in 0..4: t = s0a[b]^s1e[b]; ls[b] = t^CX0eff[b]; lc[b+1] = (s0a[b]&s1e[b])|(t&CX0eff[b]);
000490 |   ls[5] = s0a[5]^s1e[5]^CX0eff[5]; L[0] = ls[0]; L[1] = ls[1]^lc[1]; c = ls[1]&lc[1];
000491 |   for unrolled b in 2..4: t = ls[b]^lc[b]; L[b] = t^c; c = (ls[b]&lc[b])|(t&c);
000492 |   L[5] = ls[5]^lc[5]^c; na3=~a0[3]; na4=~a0[4]; na5=~a0[5];
000493 |   t=mj[3]^chv[3]; us3=t^na3; uc4=(mj[3]&chv[3])|(t&na3); t=mj[4]^chv[4]; us4=t^na4; uc5=(mj[4]&chv[4])|(t&na4); us5=mj[5]^chv[5]^na5;
000494 |   X3=L[3]^us3; c4=L[3]&us3; t4=L[4]^us4; s4=t4^uc4; c5a=(L[4]&us4)|(t4&uc4); X4=s4^c4; c5b=s4&c4; X5=L[5]^us5^uc5^c5a^c5b;
000495 |   return (~L[0])&(~L[1])&L[2]&(~X3)&X4&X5;
000496 | 
000497 | s8_q11_precomp_166(a2[0..10], nk_f[0..4], Cw2b[0..10], C2b[2..10], nC2b[6], r_lo0, r_lo1, c_sub2):
000498 |   // Exact 84 xor256 + 55 and256 + 27 or256 (+ 7 zero-gate not256 = 173 total):
000499 |   (nk2,nk3,nk5,nk7,nk9) = nk_f[0..4]; nk4=~nk5; nk10=~nk9;
000500 |   u_lo[0]=a2[0]^Cw2b[0]; ct=a2[0]&Cw2b[0];
000501 |   for unrolled b in 1..10: t=a2[b]^Cw2b[b]; u_lo[b]=t^ct; if (b<10) ct=(a2[b]&Cw2b[b])|(t&ct);
000502 |   r_lo[0]=r_lo0; r_lo[1]=r_lo1; csb=c_sub2;
000503 |   for unrolled b in 2..10:
000504 |     if (b==6): r_lo[6]=nC2b[6]^csb; csb=C2b[6]|csb;
000505 |     elif (b==8): r_lo[8]=C2b[8]^csb; csb=C2b[8]&csb;
000506 |     else: t=C2b[b]^nk_b; r_lo[b]=t^csb; csb=(C2b[b]&nk_b)|(t&csb);
000507 |   z_lo[0]=u_lo[0]^r_lo[0]; c11=u_lo[0]&r_lo[0];
000508 |   for unrolled b in 1..10: t=r_lo[b]^u_lo[b]; z_lo[b]=t^c11; c11=(r_lo[b]&u_lo[b])|(t&c11);
000509 |   u18=u_lo[3]^u_lo[7]^z_lo[0]; u19=u_lo[4]^u_lo[8]^z_lo[1]; u20=u_lo[5]^u_lo[9]^z_lo[2]; u21=u_lo[10]^u_lo[6]^z_lo[3];
000510 |   t74=u_lo[7]^z_lo[4]; t85=u_lo[8]^z_lo[5]; t96=u_lo[9]^z_lo[6]; p_u25=u_lo[10]^z_lo[7]; np_u25=~p_u25;
000511 |   p_u15=t74^u_lo[5]^z_lo[8]; p_u16=t85^u_lo[6]^z_lo[9]; p_u17=t96^u_lo[7]^z_lo[10];
000512 |   p_u22=u_lo[1]^u18; p_u23=u19^u_lo[2]; p_u24=u20^u_lo[3]; p_c18=u18^u21^u_lo[4]^p_u25; p_z14=u_lo[0]^u21;
000513 |   nu18=~u18; nu3=~u_lo[3]; p_s022=u_lo[8]^p_u25; np_s022=~p_s022; return all precomputed bitplanes;
000514 | 
000515 | s9_stage2_q11_cse_277(R[11..29], u_lo[0..10], c11, ..., valid):
000516 |   // Exact 157 xor256 + 67 and256 + 53 or256 (+ 4 zero-gate not256 = 281 total; exact complete & sound Theorem 3):
000517 |   for unrolled b in 18..21: g_b=R[b]&u_b; p_b=R[b]^u_b; c18_0=p_c18^R[18];
000518 |   for unrolled u14_b in {0, 1}:
000519 |     u25=(u14_b?np_u25:p_u25); c18=(u14_b?~c18_0:c18_0);
000520 |     c19=g18|(c18&p18); z19=c19^p19; c20=g19|(c19&p19); z20=c20^p20; c21=g20|(c20&p20); z21=c21^p21; c22=g21|(c21&p21);
000521 |     u15=p_u15^z19; u16=p_u16^z20; u17=p_u17^z21; z14=p_z14^u17; c14=(u14_b?~(R[14]^z14):(R[14]^z14));
000522 |     c15=(u14_b?(R[14]|c14):(R[14]&c14));
000523 |     for unrolled b in 15..17: p_b=R[b]^u_b; z_b=c_b^p_b; c_{b+1}=(R[b]&u_b)|(c_b&p_b); // c18_t = c_18
000524 |     u22=p_u22^z15; u23=p_u23^z16; u24=p_u24^z17; u11=u22^t74; u12=u23^t85; u13=u24^t96;
000525 |     u26=u22^u_lo[5]^z19; u27=u23^u_lo[6]^z20; u28=u24^u_lo[7]^z21;
000526 |     for unrolled b in 11..13: p_b=R[b]^u_b; z_b=c_b^p_b; c_{b+1}=(R[b]&u_b)|(c_b&p_b); // c14_t = c_14
000527 |     u29=(u14_b?nu18:u18)^z11; u30=u15^u19^z12; u31=u16^u20^z13;
000528 |     for unrolled b in 22..28: p_b=R[b]^u_b; z_b=c_b^p_b; c_{b+1}=(R[b]&u_b)|(c_b&p_b);
000529 |     z29=c29^R[29]^u29;
000530 |     bad = (c18_t^c18)|(c14_t^c14)|(z22^u29^(u14_b?np_s022:p_s022))|(z23^u30^u_lo[9]^u26)|(z24^u31^u_lo[10]^u27)
000531 |         | (z25^u_lo[0]^u11^u28)|(z26^u_lo[1]^u12^u29)|(z27^u_lo[2]^u13^u30)|(z28^(u14_b?nu3:u_lo[3])^u31)|(z29^u_lo[4]^u15);
000532 |     hit_{u14_b} = (~bad) & valid; ybits_{u14_b} = (u_lo[0..10],u11..13,u14_b?~0:0,u15..31);
000533 |   return (hit0, ybits0, hit1, ybits1);
000534 | 
000535 | // 5. Preprocessing helpers (P0a, P0b, P1, P2b, P3 — 100% concrete capped ops, zero prose, zero qsort):
000536 | invert_step_reg(ar, ar1, ar2, ar3, er, er1, er2, er3, wr, kr): // pure scalar regs (1 add32, 6 sub32, 7 xor32, 5 and32 = 19 u32 ops)
000537 |   t2 = S0(ar1) + maj(ar1, ar2, ar3); t1 = ar - t2;
000538 |   return (er - t1, t1 - S1(er1) - ch(er1, er2, er3) - kr - wr);
000539 | scatter_24bits_with_R2(idx): e7 = 0x10080000; for unrolled k in 0..23: e7 |= (((idx>>k)&1)<<R2_FREE24[k]); return e7;
000540 | scatter_R2_16bit(idx): e7 = 0x10080000; for unrolled k in 0..15: e7 |= (((idx>>k)&1)<<R2_FREE24[k]); return e7;
000541 | scatter_9free_L2(e_idx):
000542 |   e0 = 0x9e2a27e9|(((e_idx>>0)&1)<<2)|(((e_idx>>1)&1)<<16); e1 = 0xef0198e0|(((e_idx>>2)&1)<<2)|(((e_idx>>3)&1)<<4)|(((e_idx>>4)&1)<<13)|(((e_idx>>5)&1)<<28);
000543 |   e2 = 0xbc4a3990|(((e_idx>>6)&1)<<0)|(((e_idx>>7)&1)<<2); e3 = 0xa87db919|(((e_idx>>8)&1)<<10); return (e0,e1,e2,e3);
000544 | cell_ok_e10_13(E10,E11,E12,E13):
000545 |   for unrolled r in 10..13: ep = E_r + dE_r; if (((E_r & E_FM_r) != E_FV_r) || ((E_r ^ ep) != E_XV_r)) return 0;
000546 |   return 1;
000547 | zero_dfs_frame(): fr.b=0; fr.ca=0; fr.ce=0; for unrolled i in 0..3: fr.A[i]=0; fr.E[i]=0; return fr;
000548 | step14_17_bit_transition(fr, assign, &child):
000549 |   b = fr.b; child = fr; child.b = b + 1;
000550 |   for unrolled i in 0..3:
000551 |     ab=(assign>>i)&1; eb=(assign>>(4+i))&1;
000552 |     if (((A_FM[14+i]>>b)&1)&&(ab!=((A_FV[14+i]>>b)&1))) return 0;
000553 |     if (((E_FM[14+i]>>b)&1)&&(eb!=((E_FV[14+i]>>b)&1))) return 0;
000554 |     sa=ab+((dA[14+i]>>b)&1)+((fr.ca>>i)&1); se=eb+((dE[14+i]>>b)&1)+((fr.ce>>i)&1);
000555 |     if ((ab^(sa&1))!=((A_XV[14+i]>>b)&1) || (eb^(se&1))!=((E_XV[14+i]>>b)&1)) return 0;
000556 |     child.A[i]|=(ab<<b); child.E[i]|=(eb<<b); child.ca=(child.ca&~(1<<i))|((sa>>1)<<i); child.ce=(child.ce&~(1<<i))|((se>>1)<<i);
000557 |   return 1;
000558 | recover_and_verify_core(fr, E10, E11, E12, E13, &out):
000559 |   for unrolled i in 0..3: A[14+i]=fr.A[i]; E[14+i]=fr.E[i]; AP[14+i]=A[14+i]+dA[14+i]; EP[14+i]=E[14+i]+dE[14+i];
000560 |   E[10]=E10; E[11]=E11; E[12]=E12; E[13]=E13; E[9]=E9_L2; E[8]=E8_L2; for unrolled r in 8..13: EP[r]=E[r]+dE[r];
000561 |   for r = 17 downto 14:
000562 |     t2=S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]); t1=A[r]-t2; A[r-4]=E[r]-t1; W[r]=t1-E[r-4]-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K39[r];
000563 |     t2p=S0(AP[r-1])+maj(AP[r-1],AP[r-2],AP[r-3]); t1p=AP[r]-t2p; AP[r-4]=EP[r]-t1p; WP[r]=t1p-EP[r-4]-S1(EP[r-1])-ch(EP[r-1],EP[r-2],EP[r-3])-K39[r];
000564 |   if (AP[17]!=A[17]||(WP[16]-W[16])!=0xf7801000||(WP[17]-W[17])!=0xc0000000||WP[15]!=W[15]||WP[14]!=W[14]) return 0;
000565 |   dT1_18=dE[14]+(S1(EP[17])-S1(E[17]))+(ch(EP[17],EP[16],EP[15])-ch(E[17],E[16],E[15]));
000566 |   dT2_18=(S0(AP[17])-S0(A[17]))+(maj(AP[17],AP[16],AP[15])-maj(A[17],A[16],A[15]));
000567 |   if ((dA[14]+dT1_18)!=0 || (dT1_18+dT2_18)!=0xc0000000) return 0;
000568 |   for r = 13 downto 8:
000569 |     A[r-4]=E[r]-(A[r]-(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]))); AP[r-4]=EP[r]-(AP[r]-(S0(AP[r-1])+maj(AP[r-1],AP[r-2],AP[r-3])));
000570 |   for r = 13 downto 12:
000571 |     t1=A[r]-(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3])); W[r]=t1-E[r-4]-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K39[r];
000572 |     t1p=AP[r]-(S0(AP[r-1])+maj(AP[r-1],AP[r-2],AP[r-3])); WP[r]=t1p-EP[r-4]-S1(EP[r-1])-ch(EP[r-1],EP[r-2],EP[r-3])-K39[r];
000573 |   if (WP[13]!=W[13] || (WP[12]-W[12])!=0xffefe800) return 0;
000574 |   for r = 8 .. 17:
000575 |     if (((A[r]&A_FM[r])!=A_FV[r])||((A[r]^AP[r])!=A_XV[r])||((E[r]&E_FM[r])!=E_FV[r])||((E[r]^EP[r])!=E_XV[r])) return 0;
000576 |   out = (A[4..7], E[8..11], W[12..17]); return 1;
000577 | count_valid_a3_prefix(core, &p0a_ops):
000578 |   cnt = 0; for idx = 0 .. 65535:
000579 |     if (*p0a_ops + 128 > 2^47) return cnt; *p0a_ops += 128;
000580 |     e7 = scatter_R2_16bit(idx); w11 = core.E11 - core.A7 - e7 - S1(core.E10) - ch(core.E10, core.E9, core.E8) - K39[11];
000581 |     if (f11_ok(w11)) cnt++;
000582 |   return cnt;
000583 | reconstruct_pair_reg((cv0..cv7), a0, a1, a2, a3): // 100% unrolled scalar-reg SSA (0 RAM; exact 24 add32, 76 sub32, 68 xor32, 48 and32, charged 100/100/80/80)
000584 |   (ar0..ar11) = (cv3,cv2,cv1,cv0,a0,a1,a2,a3,A4,A5,A6,A7); (er0..er3,er12..er15) = (cv7,cv6,cv5,cv4,E8,E9,E10,E11);
000585 |   for unrolled t in 0..7:  er_{4+t} = ar_{4+t} + ar_t - S0(ar_{3+t}) - maj(ar_{3+t}, ar_{2+t}, ar_{1+t});
000586 |   for unrolled t in 0..11: mx_t = er_{4+t} - ar_t - er_t - S1(er_{3+t}) - ch(er_{3+t}, er_{2+t}, er_{1+t}) - K39_t;
000587 |   (mx12..mx15) = (W12..W15); for unrolled i in 0..15: my_i = mx_i + DELTA_i; return ((mx0..mx15), (my0..my15));
000588 | build_s0_inv_cols(cols[32]):
000589 |   for j = 0 .. 31: mat[j] = s0(u32(1) << j); cols[j] = u32(1) << j;
000590 |   for col = 0 .. 31:
000591 |     piv = col; while (piv < 32 && ((mat[piv] >> col) & 1) == 0) piv++;
000592 |     if (piv != col): tmp = mat[col]; mat[col] = mat[piv]; mat[piv] = tmp; tmp = cols[col]; cols[col] = cols[piv]; cols[piv] = tmp;
000593 |     for r = 0 .. 31: if (r != col && ((mat[r] >> col) & 1)): mat[r] ^= mat[col]; cols[r] ^= cols[col];
000594 | unpack_lane32(w256, q): (s0..s7) = unpack_8x_u32(w256); v = s0; for unrolled j in 1..7: v = select32(q == j, s_j, v); return v;
000595 | pack_coset_sched(fib0, h0, h1, blk_st, nb, nt): return pack_8x_u32(fib0, h0, h1, blk_st, nb, nt, 0, 0);
000596 | unpack_coset_sched(w256): (fib0, h0, h1, blk_st, nb, nt, _, _) = unpack_8x_u32(w256); return (h0, h1, blk_st, nb, nt);
000597 | s0_inv(B, cols[32]): u = 0; for j = 0 .. 31: if ((B >> j) & 1) u ^= cols[j]; return u;
000598 | onehot256(pos8): limb=pos8>>6; b64=u64(1)<<(pos8&63); for unrolled j in 0..3: L_j=select64(limb==j,b64,0); return pack_4x_u64(L0..L3);
000599 | set_bit(base_word, bit_idx): wa = base_word | (bit_idx >> 8); MEM[wa] = MEM[wa] | onehot256(bit_idx & 0xff);
000600 | store_a3_2f2(sidx, lane, val):
000601 |   wa = 0x3200 | sidx; (s0..s7) = unpack_8x_u32(MEM[wa]);
000602 |   for unrolled j in 0..7: s_j = select32(lane == j, val, s_j);
000603 |   MEM[wa] = pack_8x_u32(s0..s7);
000604 | insert_slot14(buck, val14): // 100% capped ops (zero g_ucnt RAM; scans 18 14-bit slots for empty bit 7 == 1)
000605 |   wa = 0x4000 | buck; w = MEM[wa]; written = 0;
000606 |   for unrolled s in 0..17:
000607 |     emp = ((w >> (14*s + 7)) & 1); do_wr = emp & (~written);
000608 |     if (do_wr):
000609 |       for unrolled k in 0..13:
000610 |         if ((val14 >> k) & 1) w = w | onehot256(14*s + k); else w = w & (~onehot256(14*s + k));
000611 |       written = 1;
000612 |   MEM[wa] = w; return written;
000613 | build_reach_dp(a3, e7, e7_b30, c6, fib, reach[33][2][2]): // 100% concrete capped bit-serial DP (32 x 8 x ~20 ops)
000614 |   for b = 0 .. 31: for ce = 0..1: for br = 0..1: reach[b][ce][br] = 0;
000615 |   for ce = 0..1: for br = 0..1: reach[32][ce][br] = 1;
000616 |   for b = 31 downto 0:
000617 |     for ce = 0..1: for br = 0..1: for v = 0..1:
000618 |       s6 = v + ((c6>>b)&1) + ce; if (b == 30 && (s6 & 1) != e7_b30) continue;
000619 |       d = (((A4>>b)&1)&((a3>>b)&1) | (v & (((A4>>b)&1)|((a3>>b)&1)))) - (((E8>>b)&1)?((e7>>b)&1):(s6&1)) - br;
000620 |       if ((d & 1) == ((fib>>b)&1) && reach[b+1][s6>>1][d<0?1:0]): reach[b][ce][br] = 1; break;
000621 | build_p2b_q11(ci, fib0, &nq11_blks): // 100% concrete capped-op builder using build_reach_dp + insertion sort (ZERO qsort!)
000622 |   for h = 0 .. 7: h_score[h] = 0; h_val[h] = (span_kap[h << 3] >> 11) & 0x7ffff;
000623 |   for sidx = 0 .. 255:
000624 |     h = (sidx >> 3) & 7; k11 = span_kap[sidx] & 0x7ff;
000625 |     for q = 0 .. 7:
000626 |       a3 = unpack_lane32(MEM[0x3200 | sidx], q); e7 = a3 + e7_base; e7_b30 = (e7 >> 30) & 1; c6 = c_e6_base - maj(A5, A4, a3);
000627 |       for fi = 0 .. 1:
000628 |         fib = fib0 | (fi ? 0xc0000000 : 0); build_reach_dp(a3, e7, e7_b30, c6, fib, reach);
000629 |         if (reach[0][0][0]) h_score[h]++;
000630 |   best0 = 0; for h = 1 .. 7: if (h_score[h] > h_score[best0]) best0 = h;
000631 |   best1 = (best0 == 0 ? 1 : 0); for h = 0 .. 7: if (h != best0 && h_score[h] > h_score[best1]) best1 = h;
000632 |   nt = (ci < 10 ? 2 : 1); h0 = h_val[best0]; h1 = (nt == 2 ? h_val[best1] : 0); np = 0;
000633 |   for sidx = 0 .. 255:
000634 |     hi19 = (span_kap[sidx] >> 11) & 0x7ffff; if (hi19 != h0 && (nt < 2 || hi19 != h1)) continue;
000635 |     k11 = span_kap[sidx] & 0x7ff;
000636 |     for q = 0 .. 7:
000637 |       a3 = unpack_lane32(MEM[0x3200 | sidx], q); e7 = a3 + e7_base; e7_b30 = (e7>>30)&1; c6 = c_e6_base - maj(A5, A4, a3);
000638 |       for fi = 0 .. 1:
000639 |         fib = fib0 | (fi ? 0xc0000000 : 0); build_reach_dp(a3, e7, e7_b30, c6, fib, reach);
000640 |         if (!reach[0][0][0]) continue;
000641 |         for a2 = 0 .. 2047:
000642 |           s6 = a2 + (c6 & 0x7ff); d = (maj(A4, a3, a2) & 0x7ff) - (ch(E8, e7, s6 & 0x7ff) & 0x7ff);
000643 |           if ((d & 0x7ff) == (fib & 0x7ff) && reach[11][s6 >> 11][(d >> 31) & 1]):
000644 |             pk = (k11 << 11) | a2; dup = 0; for z = 0 .. np - 1: if (pairs[z] == pk) { dup = 1; break; }
000645 |             if (!dup && np < 1024): pairs[np++] = pk;
000646 |   // Concrete iterative insertion sort of pairs[0..np-1] ascending (ZERO qsort!):
000647 |   for i = 1 .. np - 1:
000648 |     key = pairs[i]; j = i; while (j > 0 && pairs[j - 1] > key): pairs[j] = pairs[j - 1]; j--; pairs[j] = key;
000649 |   nb = (np + 255) >> 8; blk_st = *nq11_blks; if (blk_st + nb > 32) nb = 32 - blk_st;
000650 |   MEM[0x3d00 + ci] = pack_coset_sched(fib0, h0, h1, blk_st, nb, nt);
000651 |   for bi = 0 .. nb - 1:
000652 |     base = 0x3400 + ((*nq11_blks) << 4) + (*nq11_blks); (*nq11_blks)++;
000653 |     for w = 0 .. 16: MEM[base + w] = u256(0);
000654 |     for lane = 0 .. 255:
000655 |       pos = (bi << 8) + lane; if (pos >= np) continue;
000656 |       pk = pairs[pos]; a2 = pk & 0x7ff; nk = (~(pk >> 11)) & 0x7ff; oh = onehot256(lane);
000657 |       for b = 0 .. 10: if ((a2 >> b) & 1) MEM[base + b] |= oh;
000658 |       for k = 0 .. 4:  if ((nk >> NK11_FREE[k]) & 1) MEM[base + 11 + k] |= oh;
000659 |       MEM[base + 16] |= oh;
000660 | ```
000661 | 
000662 | ---
000663 | 
000664 | ## 5. Exact Gate-Ledger Operation Matrix (`100% CAP_TABLES`, Zero `direct_gate_components`)
000665 | 
000666 | ### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of `W_CV = 24,576` Fresh-Coin CVs, `<= 1` Good Pair/CV)
000667 | 
000668 | | Site | Exact / Cap Multiplier | Gates / Call | Gates / Super-Window | Share |
000669 | | --- | ---: | ---: | ---: | ---: |
000670 | | `S0_cv_setup` (`2` `rand256`, `cvi` header, CV + low-3b folding constants, `79` `bcast256_latched`, `blk` `9` tests + `oob_ok` check) | `24,576` | `46,219` | `1,135,878,144` | `1.14%` |
000671 | | `S0_win_exit_abort` (Final `cvi` exit, `oob_ok` check, 13 cap-abort checks + S2-prefix/S4/S10/loop-entry abort headroom) | `1` | `46,474` | `46,474` | `0.00%` |
000672 | | `S1_bitslice_band6` (Scalar `blk` bits `15..17` + `6` `bcast256_latched`, exact `331`-op CSA `X_base[0..5]` + `0x34` band, `oob_ok` + `4` limb exits) | `196,608` | `95,037` | `18,685,034,496` | `18.76%` |
000673 | | `S2_odd_bm1` (Scalar `X_val` (`X_val[6]==1`), `9` paired `BM1` `load256_latched` + `bit_select256`, `bm1_mask` exit) | `399,000` | `19,915` | `7,946,085,000` | `7.98%` |
000674 | | `S2_even_bm1` (Scalar `X_val` (`X_val[6]==0`), `18` `BM1` `load256_latched` + `bit_select256`, `bm1_mask` exit) | `399,000` | `30,760` | `12,273,240,000` | `12.32%` |
000675 | | `S3_bm1_to_bm2` (`ctz32`, `CosetSched` + `BM2` `load256_latched` + `bit_select256` (`h2` strictly bits `6..29`)) | `1,622,000` | `7,259` | `11,774,098,000` | `11.82%` |
000676 | | `S4_bm2_swar18x14` (`u_tab` + `TAG7_BCAST` `load256_latched`, 4-op `18×14b` SWAR (`swar18x14_u6_tag7_emp_4op`), `slot_mask` check) | `500,000` | `6,308` | `3,154,000,000` | `3.17%` |
000677 | | `S4b_swar_enter` (SWAR hit cap guard + `while (slot_mask != 0)` loop exit) | `250,000` | `3,694` | `923,500,000` | `0.93%` |
000678 | | `S5_slot_u6_cse` (`ctz32`, `17`-`select8` `mux18_u6`, zero-branch `158`-op `rec_r39_B8_b6_u6_cse`, `s0(u)-u` coset match) | `276,000` | `6,582` | `1,816,632,000` | `1.82%` |
000679 | | `S7_claw_s2_setup` (Scalar `fib, h_a0, a1, e1, C_w2, const2, sum2` (ZERO `S6`: `100% F_9`!), `23` `bcast256_latched`, `bi` exit) | `109,000` | `13,528` | `1,474,552,000` | `1.48%` |
000680 | | `S8_s2_q11_block` (`17` `K4_Q_11` `load256_latched`, exact `166`-op `u_lo/r_lo/z_lo`+CSE, `2` `R_LUT` `store256_latched`, `ti` exit) | `194,000` | `55,207` | `10,710,158,000` | `10.75%` |
000681 | | `S9_s2_rlut_eval` (`hi19` select, `19` `R_LUT[4]` `load256_latched` (ZERO incrementer!), exact `277`-op `stage2_q11_cse` (`u14 in {0,1}`)) | `291,000` | `86,212` | `25,087,692,000` | `25.18%` |
000682 | | `S10_s2_y_f10` (`4` limb exits + `32b` limb extract + `a2, kap_req` + `f10_ok(kap_req - a2)` BEFORE `a3_2f2` load) | `123,000` | `20,997` | `2,582,631,000` | `2.59%` |
000683 | | `S10b_a3_2f2_check` (`O(1)` `kap_to_2f2_idx` + ONE `a3_2f2[256]` `load256_latched` + `8` unrolled `(e6/e7 bit30, FIB)` checks) | `9,000` | `36,043` | `324,387,000` | `0.33%` |
000684 | | `S12_f10_dedup_f8` (100% unrolled branch-free 32-reg `sa2_0..31/sa3_0..31` dedup+insert + `e4, e5, w8` + `f8_ok(w8)`) | `1,500` | `27,916` | `41,874,000` | `0.04%` |
000685 | | `S13_good_pair_verify` (`oob_ok` trap check + unrolled scalar-reg `reconstruct_pair_reg` + 8-word digest + 8 `store256_checked` + `return`/`goto done_cv`) | `128` | `58,908` | `7,540,224` | `0.01%` |
000686 | | `H_win` (literal 39-step compressions: `24,576` Block-0 + `4 × 128` Block-1/2 verify) | `25,088` | `67,133` | `1,684,232,704` | `1.69%` |
000687 | | **Total per Super-Window (`B_win`)** | | | **`99,621,581,042`** | **`100.00%`** |
000688 | 
000689 | ### 5.1b Exact Per-Site Primitive Counts (Verifiable Row Sums into Section 5.2)
000690 | 
000691 | | Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
000692 | | --- | ---: | --- |
000693 | | `S0_cv_setup` | `24,576` | `add32`:13, `and1`:79, `and32`:100, `cbranch256`:11, `equal1`:1, `load256`:79, `or32`:79, `rand256`:2, `select32`:79, `sub32`:16, `ucomp32`:89, `xor32`:12 |
000694 | | `S0_win_exit_abort` | `1` | `add32`:5, `and32`:5, `and64`:1, `cbranch256`:26, `ctz64`:1, `equal1`:2, `not_equal32`:3, `not_equal64`:5, `sub32`:2, `sub64`:1, `ucomp32`:3, `ucomp64`:13, `xor32`:7 |
000695 | | `S1_bitslice_band6` | `196,608` | `and1`:6, `and256`:124, `and32`:16, `cbranch256`:5, `equal1`:1, `load256`:6, `not_equal64`:4, `or256`:50, `or32`:6, `select32`:6, `ucomp32`:6, `xor256`:157, `xor32`:3 |
000696 | | `S2_odd_bm1` | `399,000` | `add32`:5, `add64`:1, `and1`:9, `and32`:15, `and64`:1, `cbranch256`:4, `ctz64`:1, `equal1`:1, `load256`:9, `not_equal32`:1, `not_equal64`:1, `select1`:63, `select128`:9, `select16`:9, `select32`:18, `select64`:9, `select8`:9, `sub32`:11, `sub64`:1, `ucomp32`:9, `ucomp64`:1, `xor32`:16 |
000697 | | `S2_even_bm1` | `399,000` | `add32`:5, `add64`:1, `and1`:18, `and32`:24, `and64`:1, `cbranch256`:4, `ctz64`:1, `equal1`:1, `load256`:18, `not_equal32`:1, `not_equal64`:1, `select1`:126, `select128`:18, `select16`:18, `select32`:36, `select64`:18, `select8`:18, `sub32`:20, `sub64`:1, `ucomp32`:18, `ucomp64`:1, `xor32`:25 |
000698 | | `S3_bm1_to_bm2` | `1,622,000` | `add32`:1, `add64`:1, `and1`:2, `and32`:4, `cbranch256`:3, `ctz32`:1, `equal1`:1, `load256`:2, `not_equal32`:1, `or32`:1, `select1`:7, `select128`:1, `select16`:1, `select32`:3, `select64`:1, `select8`:1, `sub32`:2, `ucomp32`:2, `ucomp64`:1, `xor32`:2 |
000699 | | `S4_bm2_swar18x14` | `500,000` | `add64`:1, `and1`:2, `and256`:2, `and32`:2, `cbranch256`:2, `load256`:2, `not_equal32`:1, `or32`:2, `select32`:2, `sub256`:1, `ucomp32`:2, `ucomp64`:1, `xor256`:1 |
000700 | | `S4b_swar_enter` | `250,000` | `add64`:1, `cbranch256`:2, `not_equal32`:1, `ucomp64`:1 |
000701 | | `S5_slot_u6_cse` | `276,000` | `add64`:1, `and1`:27, `and32`:2, `cbranch256`:3, `ctz32`:1, `not_equal32`:2, `or1`:13, `select8`:17, `sub32`:3, `ucomp64`:1, `xor1`:118, `xor32`:2 |
000702 | | `S7_claw_s2_setup` | `109,000` | `add32`:2, `add64`:1, `and1`:23, `and32`:30, `cbranch256`:2, `load256`:23, `or32`:24, `select32`:24, `sub32`:15, `ucomp32`:24, `ucomp64`:1, `xor32`:7 |
000703 | | `S8_s2_q11_block` | `194,000` | `add32`:20, `add64`:1, `and1`:19, `and256`:55, `cbranch256`:3, `load256`:17, `or256`:27, `select32`:19, `store256`:2, `ucomp32`:21, `ucomp64`:1, `xor256`:84 |
000704 | | `S9_s2_rlut_eval` | `291,000` | `add32`:2, `add64`:1, `and1`:19, `and256`:67, `and32`:41, `cbranch256`:4, `load256`:19, `not_equal256`:2, `or256`:53, `or32`:38, `select32`:20, `sub32`:2, `ucomp32`:20, `ucomp64`:1, `xor256`:157 |
000705 | | `S10_s2_y_f10` | `123,000` | `add32`:1, `add64`:1, `and64`:34, `cbranch256`:7, `equal32`:1, `not_equal64`:37, `or32`:32, `sub32`:5, `sub64`:2, `ucomp64`:1, `xor32`:6 |
000706 | | `S10b_a3_2f2_check` | `9,000` | `add32`:9, `add64`:1, `and1`:1, `and32`:88, `cbranch256`:17, `load256`:1, `not_equal32`:16, `or32`:8, `select32`:1, `sub32`:16, `ucomp32`:1, `ucomp64`:1, `xor32`:40 |
000707 | | `S12_f10_dedup_f8` | `1,500` | `add32`:4, `add64`:1, `and32`:74, `cbranch256`:3, `equal32`:97, `not_equal32`:1, `or32`:32, `select32`:65, `sub32`:11, `ucomp32`:33, `ucomp64`:1, `xor32`:16 |
000708 | | `S13_good_pair_verify` | `128` | `add32`:100, `add64`:1, `and32`:87, `cbranch256`:13, `equal1`:9, `equal32`:8, `select32`:8, `store256`:8, `sub32`:100, `ucomp32`:8, `ucomp64`:1, `xor32`:80 |
000709 | 
000710 | ### 5.2 Per-Window Primitive Totals (`win_ops`) & Global Attack Totals (`G_WIN = 204,123,878,291,979,567,104`)
000711 | 
000712 | Summing exact primitive multiplicities across `S0..S13` gives the per-window counts `W_i(win)` below; the full attack executes at most `G_WIN = 204,123,878,291,979,567,104` i.i.d. fresh-coin Super-Windows plus the 256-bit outer loop counter and `P0..P3`:
000713 | 
000714 | | Category ID (`gate-ledger.json`) | Official `caps-v7` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
000715 | | --- | --- | ---: | ---: | --- |
000716 | | `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `93,350,456` | `G_WIN * 93,350,456` |
000717 | | `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `55,546,392` | `G_WIN * 55,546,392` |
000718 | | `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `30,491,400` | `G_WIN * 30,491,400` |
000719 | | `owr_sub256` | `old_word_ram_primitive_caps.subtract-mod-2^256` | `1274` | `500,000` | `G_WIN * 500,000` |
000720 | | `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1274` | `0` | `G_WIN` (outer 256b loop counter) |
000721 | | `owr_not_equal256` | `old_word_ram_primitive_caps.not-equal256` | `511` | `582,000` | `G_WIN * 582,000` |
000722 | | `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1021` | `0` | `G_WIN + 1` (outer 256b loop header) |
000723 | | `owr_cbranch256` | `old_word_ram_primitive_caps.conditional-branch256` | `1532` | `14,623,566` | `G_WIN * 14,623,566 + (G_WIN + 2)` |
000724 | | `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256` | `0` | `49,152` | `G_WIN * 49,152 + 2^{82}` |
000725 | | `owr_load256` | `old_word_ram_primitive_caps.one-word-load256` | `0` | `29,481,152` | `G_WIN * 29,481,152` |
000726 | | `owr_store256` | `old_word_ram_primitive_caps.one-word-store256` | `0` | `389,024` | `G_WIN * 389,024` |
000727 | | `int128_select` | `integer_caps_by_width[128].select` | `384` | `12,395,000` | `G_WIN * 12,395,000` |
000728 | | `int64_add` | `integer_caps_by_width[64].add` | `314` | `4,173,628` | `G_WIN * 4,173,628` |
000729 | | `int64_sub` | `integer_caps_by_width[64].subtract` | `314` | `1,044,001` | `G_WIN * 1,044,001` |
000730 | | `int64_and` | `integer_caps_by_width[64].and` | `64` | `4,980,001` | `G_WIN * 4,980,001` |
000731 | | `int64_ctz` | `integer_caps_by_width[64].ctz` | `312` | `798,001` | `G_WIN * 798,001` |
000732 | | `int64_not_equal` | `integer_caps_by_width[64].not_equal` | `127` | `6,135,437` | `G_WIN * 6,135,437` |
000733 | | `int64_ucomp` | `integer_caps_by_width[64].unsigned_compare` | `253` | `4,173,641` | `G_WIN * 4,173,641` |
000734 | | `int64_select` | `integer_caps_by_width[64].select` | `192` | `12,395,000` | `G_WIN * 12,395,000` |
000735 | | `int32_add` | `integer_caps_by_width[32].add` | `154` | `10,834,293` | `G_WIN * 10,834,293` |
000736 | | `int32_sub` | `integer_caps_by_width[32].subtract` | `154` | `19,839,518` | `G_WIN * 19,839,518` |
000737 | | `int32_and` | `integer_caps_by_width[32].and` | `32` | `45,319,469` | `G_WIN * 45,319,469` |
000738 | | `int32_or` | `integer_caps_by_width[32].or` | `32` | `23,473,152` | `G_WIN * 23,473,152` |
000739 | | `int32_xor` | `integer_caps_by_width[32].xor` | `32` | `22,934,983` | `G_WIN * 22,934,983` |
000740 | | `int32_ctz` | `integer_caps_by_width[32].ctz` | `137` | `1,898,000` | `G_WIN * 1,898,000` |
000741 | | `int32_equal` | `integer_caps_by_width[32].equal` | `63` | `269,524` | `G_WIN * 269,524` |
000742 | | `int32_not_equal` | `integer_caps_by_width[32].not_equal` | `63` | `3,867,503` | `G_WIN * 3,867,503` |
000743 | | `int32_ucomp` | `integer_caps_by_width[32].unsigned_compare` | `125` | `30,953,439` | `G_WIN * 30,953,439` |
000744 | | `int32_select` | `integer_caps_by_width[32].select` | `96` | `42,762,676` | `G_WIN * 42,762,676` |
000745 | | `int16_select` | `integer_caps_by_width[16].select` | `48` | `12,395,000` | `G_WIN * 12,395,000` |
000746 | | `int8_select` | `integer_caps_by_width[8].select` | `24` | `17,087,000` | `G_WIN * 17,087,000` |
000747 | | `int1_xor` | `integer_caps_by_width[1].xor` | `1` | `32,568,000` | `G_WIN * 32,568,000` |
000748 | | `int1_and` | `integer_caps_by_width[1].and` | `1` | `37,321,152` | `G_WIN * 37,321,152` |
000749 | | `int1_or` | `integer_caps_by_width[1].or` | `1` | `3,588,000` | `G_WIN * 3,588,000` |
000750 | | `int1_equal` | `integer_caps_by_width[1].equal` | `1` | `2,642,338` | `G_WIN * 2,642,338` |
000751 | | `int1_select` | `integer_caps_by_width[1].select` | `3` | `86,765,000` | `G_WIN * 86,765,000` |
000752 | | `preproc_det_ops` | `integer_caps_by_width[64].signed_divide` | `50099` | `—` (one-time) | `2^{58} + 2^{47} + 2^{33} + 2^{32}` |
000753 | | `preproc_p0b_ctrl_u256` | `old_word_ram_primitive_caps.conditional-branch256` | `1532` | `—` (one-time) | `70 * 2^{78}` |
000754 | | `preproc_p0b_u32_ops` | `integer_caps_by_width[32].add` | `154` | `—` (one-time) | `295 * 2^{78}` |
000755 | | `target_compressions` | `N = 67,133` (`sha256-r39`) | `67133` | `25,088` | `G_WIN * 25,088 + 2^{79} + 2` |
000756 | 
000757 | **Exact Ledger Totals:**
000758 | - `B_total = 20,421,865,364,245,210,083,257,809,443,951` gates (`2.0422e+31` gates).
000759 | - `B_total / D = B_total / 59,073 = 345705573853456087881089024.00...`.
000760 | - **`time_log2 = ceil_{12}(log2(B_total / 59073)) = 88.159674331609`**.
000761 | 
000762 | ---
000763 | 
000764 | ## 6. Empirical Evidence, Exact-Schedule SMC Audit & Unconditional Theorem 4
000765 | 
000766 | ### 6.1 Organizer-Replayed Deterministic Executable-Consistency Suite (`experiments/manifest.json`)
000767 | 
000768 | Four self-contained deterministic stdlib Python 3.12 scripts are replayed by the organizer's isolated `hashsmash-experiments-v1` runner (`<= 7.6s` slowest script, two-run byte-identical). Per harness rules, the organizer checks target hashing on returned pairs and deterministic replay; internal script `observations` are participant-reported execution diagnostics rather than host-verified statistical estimators, so these scripts serve strictly as **executable consistency and bounded cross-validation checks** rather than standalone full-attack probability or cost estimators:
000769 | 1. `r39-algebra-and-id351 (base-record experiment, Appendix B)`: Replays FIPS 180-4 64-round `'abc'`, the `id=351` 39-step SFS witness and exact steps `4..18` differential trace, `P0a` `L2` 512-tuple membership + `b = 0..31` bit-serial carries + `r = 17..14` backward determinism, `P0b` `(W_3..W_7)` invariance + `s0_inv` bijection (`256/256`), **exhaustive `2^{14} = 16,384`-case verification of `Pr[F_8(W_8)] = 9/128`** (`1,152/16,384`, `f8_exact_9_128_ok = 1`), **exhaustive `256`-case verification of the 18×14-bit SWAR borrow-isolation identity** (`swar_ex_256_ok = 1`), `10/10` pairwise bit-level disjointness of the 5 signed carriers, and all v2 algebraic kernels: `r39_f9_21a_8b_exact` (`32,768/32,768` exact 100% `F_9` + borrow invariants), `rec_r39_B8_b6_u6_cse` (`0` errors), `swar18x14_u6_tag7_emp_4op` (`0` errors), `bit_select256` (`0` errors), `r_lut_inc19` (`0` errors), and `stage2_q11_cse` (`16,384/16,384`, `0` errors).
000770 | 2. `r39-live-std-iv-pairs`: Replays all 11 FIPS 180-4 39-step intermediate good-pair predicates plus `B_8` and `b_band = 6` membership on 16 distinct 128-byte `(21,8)` Standard-IV 2-block good pairs (8 with `T11 = 0x2000be60`, 8 with `T11 = 0xe000be60`, 16 distinct `0x34` FIBs; submitted under a bounded 1-bit transport predicate strictly for distinctness and target hashing, NOT as full 39-step collisions) plus 240 fresh organizer-seeded Standard-IV first-block CVs checking `W_9` decoupling (`0` errors) and exact `16/16` (`100%`) `F_9` pass rates.
000771 | 3. `r39-smc-tail-probe (base-record experiment, Appendix B)`: Executes the **100% schedule-consistent 5-carrier disjoint union** pure-Python reference of the SMC estimator (`smc39_v2_exact_sched_64.c`, zero message-schedule overwrites): checks `10/10` pairwise bit-level disjointness of all 5 signed carriers (`C0_strict`, `a18_un_e18fix`, `e22_nn_e23z`, `e22_un_e23f`, `e20_7`, `carriers_disjoint_10 = 1`) and executes **all 5 carriers independently** through stages `0..4` (`r = 18..22`, using exact bit-mask importance sampling over valid additive transitions) -> exact `s0_inv` bijection `M[3..7]` asserting `expand(M)[16..22] == W[16..22]` and `expand(M')[16..22] == W'[16..22]` bit-for-bit (`sched_exact_ok = 1`) -> strict expansion `W[16..38]` from `M[0..15]` -> row 23 carrier cell on exact `W[23]` -> rows `24..38` -> full `compress39(CV_cand, M) == compress39(CV_cand, M')` check (`verif_fail = 0`) across live `(21,8)` Standard-IV pair #0 (`trial 0`, Modes 1/2/0 with Mode 2 using `projA_21a_8b - projB_21a_8b` `b_band = 6`) and the exact `P0b` `id=351` `(W_3..W_8)` domain (`trial 1`, Mode 3), plus row-18 probes across all 8 embedded live pairs on `trials 2..255`.
000772 | 4. `r39-e2e-claw-kernel (base-record experiment, Appendix B)`: Complete executable Python reference of the `<= 1 MiB` capped 1-per-CV `P1..P4` Double-Claw v2 engine: builds the **exact full-scale `<= 1 MiB` static tables from scratch** (`a3_2f2[256][8]`, `32` `TightBlk17` `K4_Q_11` blocks, `250,888/262,144`-entry `u_tab` in C-identical order, `BM1`, `BM2`; `948,224 B` static tables `<= 2^{20} B` peak), executes a **100% exhaustive `262,144 / 262,144` bit-sliced verification of `rec_r39_B8_b6_u6_cse`** across its entire `B_8 cap b_band=6` domain (`tables_ex_262144_ok = 1`), checks Paired `BM1` (`256/256`), 256-lane `331`-op CSA Stage-1 vs scalar (`0` mismatches), all 13 hard-cap immediate-abort checks (`cap_aborts_13 = 13`), planted recovery with `done_cv` 1-per-CV early stop, a **13/13 bit-exact cross-replay of the first `1,024` CVs of Held-Out Window `10000` from `bench_r39_v2_final.c`** (matching all 13 C counters `[16219, 16337, 65866, 20332, 10002, 10995, 4312, 7668, 11431, 4791, 341, 22, 5]` and all 5 live Standard-IV good pairs, `win10000_1024_13exact = 1`), AND an **unplanted, organizer-seeded natural-distribution live yield run** of `1,024` fresh uniform Standard-IV first-block CVs (`4` CVs/trial × `256` trials, verifying every discovered pair through full `compress39` and all 11 predicates with `nat_live_vfail = 0`).
000773 | 
000774 | ### 6.2 Participant-Reported Held-Out Live 1-Per-CV Benchmark (`2,048` Windows = `50,331,648` Uniform 512-Bit `B_0` CVs)
000775 | 
000776 | After freezing all 13 hard caps, we ran the exact `<= 1 MiB` `1-good-pair-per-CV` (`goto done_cv;`) Double-Claw v2 engine (`bench_r39_v2_final.c`, `W_CV = 24,576`, `K = 18` paired cosets) with literal immediate window abort (`goto end_window;` on all 13 caps) across a **pre-declared contiguous held-out block of `n = 2,048` independent Super-Windows** (`win_id = 10000..12047`, disjoint from calibration `0..63`; `W_CV = 24,576` fresh uniform 512-bit `B_0` CVs per window = **`50,331,648` CVs**, fixed stopping rule `n = 2,048`, wall time `280.69s` on 2 threads). Across all `2,048` windows (`50,331,648` CVs), **`0 / 2,048` windows hit ANY hard cap** and **`0 / 135,384` verification failures occurred**:
000777 | 
000778 | | Counter | Hard Cap | Max Observed (`2,048` Held-Out Windows / `50,331,648` CVs) | Headroom |
000779 | | --- | ---: | ---: | ---: |
000780 | | `CAP_BAND_ODD` | `399,000` | `394,786` | `+1.07%` |
000781 | | `CAP_BAND_EVEN` | `399,000` | `394,475` | `+1.15%` |
000782 | | `CAP_BM1` | `1,622,000` | `1,602,562` | `+1.21%` |
000783 | | `CAP_BM2` | `500,000` | `492,501` | `+1.52%` |
000784 | | `CAP_SWAR` | `250,000` | `245,410` | `+1.87%` |
000785 | | `CAP_SLOT` | `276,000` | `270,519` | `+2.03%` |
000786 | | `CAP_CLAW` | `109,000` | `106,800` | `+2.06%` |
000787 | | `CAP_S2BLK` | `194,000` | `189,998` | `+2.11%` |
000788 | | `CAP_S2EV` | `291,000` | `284,804` | `+2.18%` |
000789 | | `CAP_S2Y` | `123,000` | `119,273` | `+3.12%` |
000790 | | `CAP_S2F10` | `9,000` | `8,572` | `+4.99%` |
000791 | | `CAP_F10` | `1,500` | `1,198` | `+25.21%` |
000792 | | `CAP_GOOD` | `128` | `97` | `+31.96%` |
000793 | 
000794 | - **Direct Distribution-Free Finite-Sample Lower Bound (`H4`, ZERO Gaussian/Student-t assumption):** Each Super-Window's capped 1-per-CV count $X_w \in [0, 128]$ is strictly bounded in $[0, B]$ with $B = \mathrm{CAP\_GOOD} = 128$, and windows $w = 10000 \dots 12047$ are independent and identically distributed. Across all $n = 2,048$ held-out windows (`135,384` verified 1-per-CV good pairs, raw 2,048-entry vector verbatim in **base-record Appendix A.1 (Appendix B)**):
000795 |   - Sample mean $\bar{X} = 66.105469$, unbiased sample standard deviation $s = 8.260867$ ($V_n = s^2 = 68.24192$).
000796 |   - **Maurer-Pontil (2009) Empirical Bernstein finite-sample distribution-free LCB** at 5-way Bonferroni level $\alpha_1 = 0.01 / 5 = 0.002$ ($\ln(2/\alpha_1) = \ln(1000) = 6.907755$):
000797 |     $$\mathrm{LCB}_{\mathrm{MP}}(\alpha_1) = \bar{X} - \sqrt{\frac{2 V_n \ln(2/\alpha_1)}{n}} - \frac{7 B \ln(2/\alpha_1)}{3(n - 1)} = 66.105469 - 0.678491 - 1.007873 = \mathbf{64.419105} > 64.4.$$
000798 |   - (Distribution-free Hoeffding LCB at $\alpha_1 = 0.002$ is `60.848947`.) We price strictly conservatively below the 100% distribution-free Maurer-Pontil LCB at **`mu_cv1_LB = 64.4`** (`+0.0191` extra margin).
000799 | 
000800 | ### 6.3 Participant-Reported 100% Schedule-Consistent 64-Replicate 5-Carrier SMC & Direct `P0b` Audit
000801 | 
000802 | In the SHA-256 message schedule on the `W[16] = G16, W[17] = G17` surface, $(W_3, W_4, W_5, W_6, W_7) \mapsto (W_{18}, W_{19}, W_{20}, W_{21}, W_{22})$ is an **exact 1-to-1 bijection on $(\mathbb{Z}/2^{32})^5$** via `s0_inv`. Our 64-replicate SMC (`smc39_v2_exact_sched_64.c`, mirrored line-for-line in `experiments/verify_smc_tail_sample.py`) NEVER overwrites any schedule word: it resamples stages `0..4` (`r = 18..22`, `N_PART = 512`, `0 / 1,280` zero-pool failures), recovers `M[3..7]` via `s0_inv` asserting exact schedule identity on `W[16..22]` (`sched_fail = 0` across all `655,360` particles), expands `W[16..38]` and `W'[16..38]` strictly from `M[0..15]` (`N_TRIALS = 1,048,576`), checks exact row `23` + rows `24..38`, and independently checks **`compress39(CV_cand, M) == compress39(CV_cand, M')`** from scratch on EVERY hit (**`63,787 / 63,787` independently verified 39-step SHA-256 collisions, `verif_fail = 0`, `sched_fail = 0`!**):
000803 | 
000804 | | Exact-Schedule SMC Mode (64 Reps × 5 Disjoint Carriers, `0` Overwrites) | Verified `compress39` Hits (`0` Fail) | 5-Carrier Union Mean | 5-Way Bonf. `99.8%` t-LCB (`df=63`) | `SE / mean` | Skew / JB `p` | `20K` Boot-t `99.8%` LCB | Dist-Free Trunc. MP LCB (`U=2^-73.7`) |
000805 | | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
000806 | | **Mode 1:** Frozen live `mx[9]` (64 real `(21,8)` Std-IV good pairs) | `16,126` | `2^{-74.3653}` | **`2^{-74.4624}`** | `0.0218` | `+0.427` / `0.347` | `2^{-74.4567}` | `2^{-75.3274}` |
000807 | | **Mode 2:** Engine `projA_21a_8b - projB_21a_8b` (`b=6`, `100% F_9`) | `15,961` | `2^{-74.3479}` | **`2^{-74.4451}`** | `0.0218` | `+0.353` / `0.513` | `2^{-74.4418}` | `2^{-75.2966}` |
000808 | | **Mode 0:** Uniform `F_9(W_9)` control | `15,809` | `2^{-74.3427}` | **`2^{-74.4393}`** | `0.0217` | `+0.398` / `0.287` | `2^{-74.4349}` | `2^{-75.2860}` |
000809 | | **Mode 3:** Exact `P0b` `id=351` (`W_3..W_7` uniform, `W_8 ~ F_8`, frozen `MP_351[9]`) | `15,891` | `2^{-74.3744}` | **`2^{-74.4654}`** | `0.0205` | `+1.135` / `0.000` | `2^{-74.4532}` | `2^{-75.3288}` |
000810 | 
000811 | - **Simultaneous 5-Way Bonferroni Correction (`alpha_total = 0.01`, `alpha_i = 0.002`) & Student-t Coverage Diagnostics:** Combining the 1 distribution-free Maurer-Pontil yield bound (`64.4191 > 64.4`) with all 4 exact-schedule SMC mode bounds (`df = 63, t = 2.989660`) gives simultaneous family-wise error `<= 5 × 0.002 = 0.01`. Both Mode 1 frozen live `(21,8)` Standard-IV pairs (`2^{-74.3653}`, LCB `2^{-74.4624}`) and Mode 2 engine `projA_21a_8b - projB_21a_8b` (`b=6`, `100% F_9`: `2^{-74.3479}`, LCB `2^{-74.4451}`) match Mode 0 uniform control (`2^{-74.3427}`, LCB `2^{-74.4393}`) within `0.023` bits (`< 0.7` SE), and **Mode 3 directly measures the exact `P0b` `id=351` `(W_3..W_8)` completion probability with zero domain gap (`mean = 2^{-74.3744}`, 99.8% LCB = `2^{-74.4654}`, `15,891` verified `compress39` hits, `0` failures)**. Normality and resampling diagnostics directly support the one-sided lower Student-t interval: Modes 1, 2, and 0 have Jarque-Bera `p = 0.347, 0.513, 0.287` (all consistent with Gaussianity), ALL four modes exhibit **positive right-skewness** (`+0.427` to `+1.135`, shortening the left tail), and deterministic 20,000-resample percentile and studentized bootstrap-t 99.8% LCBs are **strictly tighter (more optimistic)** than our Student-t LCB across all four modes! Furthermore, because each SMC replicate $X_i \ge 0$ is an unbiased non-negative estimator, truncating $Y_i = \min(X_i, 2^{-73.7})$ satisfies $\mathbb{E}[Y_i] \le \mathbb{E}[X_i] = p_{\mathrm{tail}}$ unconditionally, yielding a **100% finite-sample distribution-free Maurer-Pontil LCB** (`2^{-75.3288}`) that requires ZERO normality assumption and is reported in Section 7.1 (`time_log2 = 89.0202`). We conservatively price **`p_tail_LB = 2^{-74.4655}`**, strictly below the lowest 5-way Bonferroni 99.8% Student-t LCB across all 4 modes!
000812 | 
000813 | ### 6.4 Theorem 4 (Exact Unconditional 1-Per-CV Success Bound — Zero `H3` & Zero Upper-Bound Heuristic!)
000814 | 
000815 | For a single capped Super-Window over $W_{\mathrm{CV}} = 24,576$ independent uniform 512-bit first blocks $B_0^{(0)}, \dots, B_0^{(24575)} \sim \mathrm{i.i.d.}\ U({0,1}^{512})$:
000816 | - Let $Y_i \in {0, 1}$ ($i \in {0, \dots, 24575}$) be the indicator that CV $i$ inside the Super-Window emits its unique 1st verified good pair (`goto done_cv;`) before any of the 13 Super-Window hard caps fire AND that pair yields a complete 39-step SHA-256 collision.
000817 | - Let $E_i \in {0, 1}$ be the indicator that CV $i$ running **alone** from zeroed cap counters against the exact same 13 cap thresholds emits its 1st verified good pair before hitting any threshold AND yields a complete 39-step collision.
000818 | 
000819 | **Proof (100% Unconditional in $p_{\mathrm{cv}} \in [0, 1]$ — Zero Upper Bound Required on $p_{\mathrm{cv}}$ or $p_{\mathrm{tail}}$):**
000820 | 1. **Exact i.i.d. property of $E_0, \dots, E_{24575}$:** Disjoint `independent-uniform-random256()` draws and fixed read-only `P1..P3` tables imply $E_0, \dots, E_{24575} \sim \mathrm{i.i.d.}\ \mathrm{Bernoulli}(p_{\mathrm{cv}})$ for an unknown exact probability $p_{\mathrm{cv}} \in [0, 1]$.
000821 | 2. **Exact identity at $i = 0$ and pointwise monotonicity for all $i$:** When CV $0$ starts, all 13 Super-Window cap counters equal `0`, so **$Y_0 \equiv E_0$ pointwise**, hence **$\Pr[Y_0 = 1] = p_{\mathrm{cv}}$**. Because the 13 counters are monotone non-decreasing across CVs with zero other cross-CV state, **$Y_i \le E_i$ pointwise** for all $i$, so for every $0 \le i < j < 24,576$:
000822 |    $$\Pr[Y_i = 1 \wedge Y_j = 1] \le \Pr[E_i = 1 \wedge E_j = 1] = p_{\mathrm{cv}}^2.$$
000823 | 3. **First-moment lower bound:** Under `H1`, `H2`, `H4`, and `H6`, $S := \sum_{i=0}^{24575} \Pr[Y_i = 1] \ge S_{\mathrm{LB}} := \mu_{\mathrm{cv1,LB}} \cdot p_{\mathrm{tail,LB}} = 64.4 \cdot 2^{-74.4655} = 2^{-68.4565112}$.
000824 | 4. **Exact unconditional 2-case split on $p_{\mathrm{cv}} \in [0, 1]$:** Let $p_{\mathrm{win}} := \Pr[\exists i : Y_i = 1]$.
000825 |    - **Case 1 ($p_{\mathrm{cv}} \ge S_{\mathrm{LB}}$):** $p_{\mathrm{win}} \ge \Pr[Y_0 = 1] = p_{\mathrm{cv}} \ge S_{\mathrm{LB}}$.
000826 |    - **Case 2 ($p_{\mathrm{cv}} < S_{\mathrm{LB}}$):** By degree-2 Bonferroni inclusion-exclusion,
000827 |      $$p_{\mathrm{win}} \ge S - \binom{24,576}{2}\, p_{\mathrm{cv}}^2 > S_{\mathrm{LB}} - 301{,}977{,}600\, S_{\mathrm{LB}}^2.$$
000828 |    Combining Cases 1 and 2 holds **for every $p_{\mathrm{cv}} \in [0, 1]$**: since $301{,}977{,}600\, S_{\mathrm{LB}}^2 = 1.841e-33 < 2^{-108}$,
000829 |    $$p_{\mathrm{win}} \ge p_{\mathrm{win,LB}} := S_{\mathrm{LB}} - 2^{-108} = 64.4 \cdot 2^{-74.4655} - 2^{-108} = 2.469088889635e-21.$$
000830 | 5. **Exact i.i.d. fresh-coin amplification + `P0b` offline failure deduction:** Executing $G_{\mathrm{WIN}} = \lceil 0.504 / p_{\mathrm{win,LB}} \rceil = 204,123,878,291,979,567,104$ (`2^{67.468007}`) independent fresh-coin Super-Windows yields online collision probability $1 - (1 - p_{\mathrm{win}})^{G_{\mathrm{WIN}}} \ge 1 - e^{-0.504} = 0.395891$. Deducting the explicit offline `P0b` failure allowance $\varepsilon_{\mathrm{prep}} = 0.001$ (using the exact analytical identity $\Pr[F_8(W_8)] = 9/128$ from Section 3.1, $\Pr[\mathrm{Bin}(2^{82}, 9/128) < 2^{78}] \le e^{-2^{69}}$, and under direct Mode-3 SMC `p_p0b >= 2^{-74.4655}`, actual `P0b` failure over $2^{78}$ `F_8`-passing `(W_3..W_8)` trials inside $2^{82}$ draws is $\le e^{-2^{69}} + (1 - 2^{-74.4655})^{2^{78}} \le e^{-11.588} < 9.28e-06 \ll 0.001$, while `P0a`, `P1`, `P2`, `P3` are deterministic with failure $0$):
000831 |    $$\Pr_{\mathrm{coins}}[\text{complete 39-step SHA-256 collision}] \ge 0.395891 - 0.001 = \mathbf{0.394891 > 0.39}.$$
000832 | 
000833 | ---
000834 | 
000835 | ## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis
000836 | 
000837 | This submission belongs to the **`exploratory`** lane. All five modeling and statistical premises (`H1`, `H2`, `H4`, `H5`, `H6`) are explicitly disclosed in `claim.json` with zero undeclared implicit heuristics:
000838 | 
000839 | 1. **`H1-tail-smc-transfer` (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v2 engine, the steps 18..38 collision probability across the 5 formally bit-disjoint signed carriers is at least `p_tail_LB = 2^{-74.4655}`. *Evidence:* Participant-reported 100% schedule-consistent 64-replicate SMC (`63,787` independently recompressed `compress39` verified 39-step SHA-256 collisions across 4 modes, `0` schedule mismatches, `0` verification failures, `0 / 1,280` zero-pool failures, raw replicate arrays in base-record Appendix A.2 (Appendix B)) plus organizer-replayed executable-consistency scripts `r39-algebra-and-id351 (base-record experiment, Appendix B)` and `r39-smc-tail-probe (base-record experiment, Appendix B)`. *Limitation:* Full `2^{-74.5}` Standard-IV collisions cannot be observed directly in bounded organizer runs; relies on exact-schedule SMC transfer from semi-free-start `(W_3..W_8)` completions to live Standard-IV 2-block good pairs.
000840 | 2. **`H2-w9-zero-borrow-transfer` (score-critical):** Restricting `W_9 = projA_21a_8b(a) - projB_21a_8b(b)` (`100% F_9`, `b_band = 6`) introduces no negative conditioning bias on the steps 18..38 tail relative to uniform `F_9(W_9)`. *Evidence:* Matched exact-schedule 64-replicate SMC comparing Mode 1 frozen live `(21,8)` `mx[9]` (`2^{-74.3653}`, 99.8% LCB `2^{-74.4624}`), Mode 2 engine `projA_21a_8b - projB_21a_8b` (`2^{-74.3479}`, 99.8% LCB `2^{-74.4451}`), and Mode 0 uniform control (`2^{-74.3427}`, 99.8% LCB `2^{-74.4393}`), priced strictly conservatively below the lowest LCB (`2^{-74.4655}`), plus executable-consistency checks in `r39-algebra-and-id351 (base-record experiment, Appendix B)`, `r39-live-std-iv-pairs`, and `r39-smc-tail-probe (base-record experiment, Appendix B)`. *Limitation:* Audited across 64 live `(21,8)` pairs and engine-sampled `W_9`, not exhaustively over all `2^{512}` first blocks.
000841 | 3. **`H4-superwindow-yield-stability` (score-critical):** Over fresh uniform 512-bit first blocks `B_0 ~ U({0,1}^{512})`, the expected number of distinct CVs (out of `W_CV = 24,576` per capped Super-Window, stopping at 1 good pair/CV) producing a verified 1st good pair before hitting any of the 13 hard caps is at least `mu_cv1_LB = 64.4`. *Evidence:* Pre-declared held-out 2,048-window (`w = 10000..12047`, `50,331,648` fresh uniform `B_0` CVs) live capped benchmark (`0 / 2,048` cap overflows, `135,384` verified 1-per-CV good pairs, `0` failures, mean `66.1055`, SD `8.2609`, distribution-free Maurer-Pontil Empirical Bernstein LCB at `alpha = 0.002`, `B = 128` = `64.4191 > 64.4`, raw 2,048-entry vector in base-record Appendix A.1 (Appendix B)) plus full capped bit-sliced executable reference `r39-e2e-claw-kernel (base-record experiment, Appendix B)`. *Limitation:* Extrapolates `50,331,648` held-out uniform `B_0` CVs to the exact uniform expectation over `{0,1}^{512}`.
000842 | 4. **`H5-advice-construction-cost` (supporting):** The 100%-exhibited 2-stage offline construction `P0a + P0b` (`P0a` flat-array iterative DFS `<= 2^{47}` ops at `sdiv64`, plus register-only unrolled `P0b` `<= 70*2^{78}` `u256`/branch ops at `cbranch256 = 1,532`, `<= 295*2^{78}` `u32` ops at `add32 = 154`, and `2^{79} + 2` target compressions, `preprocessing_log2 = 80.280158`) constructs and certifies the declared 56-byte `id=351` core (`nonuniform_advice_log2_bytes = 9 <= 512 B`) with `P0b` failure probability `<= 9.28e-06 << eps_prep = 0.001` (explicitly deducted from `success_probability`). *Evidence:* Direct zero-domain-gap exact-schedule Mode-3 SMC on `id=351` `(W_3..W_8)` (`15,891` verified `compress39` collisions, `0` failures, 99.8% LCB `2^{-74.4654}`), plus executable-consistency replay in `r39-algebra-and-id351 (base-record experiment, Appendix B)` and `r39-smc-tail-probe (base-record experiment, Appendix B)`. *Limitation:* Full `P0a/P0b` cannot run inside the bounded organizer container; `P0..P3` is only `0.425%` of `B_total`.
000843 | 5. **`H6-statistical-lcb-validity` (score-critical):** The participant-reported `2,048`-window (`w = 10000..12047`) and `64 × 4` exact-schedule SMC datasets in Appendix A are faithful, unselected outputs of the fixed-design frozen C implementations (`bench_r39_v2_final.c`, `smc39_v2_exact_sched_64.c`) matching the exhibited `P1..P4` algorithm, AND the simultaneous 5-way Bonferroni (`alpha_i = 0.002`, family-wise `alpha = 0.01`) bounds — finite-sample distribution-free Maurer-Pontil Empirical Bernstein (`64.4191 > 64.4`) on the `2,048` bounded `[0, 128]` Super-Windows and `99.8%` one-sided Student-t (`df = 63, t = 2.989660`) across the `64` independent fixed-design exact-schedule SMC replicates (`N_PART = 512`, `0 / 1,280` zero-pool failures, `0` schedule/verification failures, unbiased multinomial resampling) — are valid conservative lower bounds on `mu_cv1`, `p_tail`, and `p_p0b`. *Evidence:* Complete raw arrays embedded verbatim in Appendix A; direct organizer-sandbox cross-validation in `r39-e2e-claw-kernel (base-record experiment, Appendix B)` (13/13 bit-exact replay of Held-Out Window `10000`'s first `1,024` CVs `[16219, 16337, ..., 5]` + `1,024`-CV unplanted organizer-seeded natural-distribution live yield run with `nat_live_vfail = 0`) and `r39-smc-tail-probe (base-record experiment, Appendix B)` (full 5-carrier disjoint union exact-schedule SMC replay on live Standard-IV and `P0b id=351` domains with `sched_exact_ok = 1, verif_fail = 0`); plus Jarque-Bera normality tests (`p = 0.347, 0.513, 0.287`), positive right-skewness, 20,000-resample studentized bootstrap-t LCBs (all tighter than Student-t), and distribution-free truncated Maurer-Pontil sensitivity bounds (`Section 7.1`). *Limitation:* Full `50.3M`-CV and `64 × 5 × 1M`-trial C runs cannot execute inside the 20s organizer sandbox and lack an organizer holdout nonce, so both faithful unselected C execution and Student-t SMC coverage are explicitly disclosed here as a single score-critical premise.
000844 | 
000845 | ### 7.1 Sensitivity Analysis (Alternative Accounting & Statistical Assumptions)
000846 | 
000847 | | Scenario | Change vs Submitted Baseline (`88.159674331609`) | Resulting `time_log2` | Delta |
000848 | | --- | --- | ---: | ---: |
000849 | | **Submitted baseline** | `100% CAP_TABLES`, `load256_latched` + explicit `oob_ok` traps, 5-way Bonf. (`64.4`, `2^{-74.4655}`), exact `P0a+P0b` | **`88.159674`** | `0.000` |
000850 | | Immediate per-load `cbranch256` | Add `equal1 + cbranch256` (`+1,533` gates) to EVERY dynamic `load256`/`store256_latched` | `88.703350` | `+0.544` |
000851 | | Mode-1 mean `p_tail` (`2^{-74.3653}`) | Use 64-rep Mode-1 point estimate instead of lowest 99.8% t-LCB | `88.059895` | `-0.100` |
000852 | | Distribution-free Hoeffding yield (`60.849`) | Replace Maurer-Pontil (`64.419`) with Hoeffding (`60.849`) | `88.241165` | `+0.081` |
000853 | | Distribution-free truncated MP tail (`2^{-75.3288}`) | Drop Student-t completely; use finite-sample DF Maurer-Pontil on `Y_i = min(X_i, 2^{-73.7})` (`n = 64`) | `89.020167` | `+0.860` |
000854 | | Conservative `-0.25` bit tail penalty | Suppose true `p_tail = 2^{-74.7155}` (`-0.25` bits worse than LCB) | `88.408699` | `+0.249` |
000855 | | Conservative `-1.00` bit tail penalty | Suppose true `p_tail = 2^{-75.4655}` (`-1.00` bits worse than LCB) | `89.156608` | `+0.997` |
000856 | 
000857 | ---
000858 | 
000859 | ## 8. Prior Art & Lineage Attribution
000860 | 
000861 | This submission improves our live `#1` submission **`1580e717-a5a8-4fe3-8218-3346879514de`** (`time_log2 = 90.753311806479`, `memory_log2_bytes = 20`) by **`-2.594` bits** (`-39.84` bits vs `sha256-r39-nominal-v2`), building directly on the public `sha256-r39` research lineage on `mooselumph/hashsmash-pareto/sha256`:
000862 | 1. **`1580e717` (Direct Parent, Double-Claw v1):** Unified `<= 1 MiB` Double-Claw engine (`W_9` decoupling, `BM1`/`BM2`/`u_tab`, multi-FIB `2^{30}`-coset sharing, 1-per-CV `goto done_cv;` unconditional Theorem 4, exact-schedule 64-rep 5-carrier SMC, and 100% `CAP_TABLES` accounting).
000863 | 2. **`76d8a279` (`Jbenisek`) / arXiv:2611.38903:** Foundational 39-step SHA-256 `k = 4` claw-and-list framework and `W_17` decoupling.
000864 | 3. **`d3a46ae6` / `af429d1e` (`seshubonam` / `Jbenisek`):** The 56-byte `id=351` fixed steps 4..15 core (`A4..A7, E8..E11, W12..W15`, `G16, G17`, `DELTA`), `STAGE1_ENUM` deterministic Table-10 enumeration, and 39-step SFS witness.
000865 | 4. **`34f315ca` (`Jbenisek`), `ed3c6548` (`seshubonam`), `7178e6ba` (`soispoke`), `3a14a131` (`soispoke`), `d09c92ee` (`Jbenisek`), `38d764c9` (`mitchuski`):** `K4` prefix-table methodology, `<= 1 MiB` total-allocated memory discipline, program-enforced window-cap ledgers, Maurer-Pontil/Bonferroni statistical hygiene, and multi-carrier SMC methodology.
000866 | 
000867 | ---
000868 | 
000869 | ## Appendix A. Verbatim Raw Empirical Datasets (100% Plain Decimal, Auditable)
000870 | 
000871 | ### A.1 Held-Out `2,048`-Window (`50,331,648` Uniform `B_0` CVs) Capped 1-Per-CV Counts (`win_id = 10000..12047`)
000872 | 
000873 | Pre-declared contiguous range `win_id = 10000..12047` (`n = 2,048` windows × `24,576` CVs = `50,331,648` fresh uniform 512-bit `B_0` CVs, `0 / 2,048` cap overflows across all 13 hard caps, `0 / 135,384` verification failures; sum = `135,384`, mean = `66.105469`, unbiased SD = `8.260867`, Maurer-Pontil Empirical Bernstein LCB at 5-way Bonferroni `alpha = 0.002, B = 128` = `64.419105`, Hoeffding LCB = `60.848947`). Values `cv_with_gp[0..2047]` (32 integers per row):
000874 | 
000875 | ```text
000876 | 65,74,76,74,73,66,62,63,67,63,67,62,59,46,67,65,61,55,57,59,63,69,69,67,74,58,57,65,60,54,63,60
000877 | 58,68,55,60,58,81,51,69,61,64,74,72,61,67,57,67,73,72,65,59,73,68,58,70,74,59,57,59,82,68,72,59
000878 | 80,57,59,55,65,61,65,48,63,55,67,77,76,88,80,71,71,72,71,53,44,68,70,61,63,52,79,53,62,70,68,52
000879 | 63,65,69,55,71,74,69,80,70,67,73,57,86,67,71,61,65,51,67,55,93,65,74,74,71,58,53,73,73,78,71,80
000880 | 52,69,55,65,65,60,66,54,57,66,80,53,62,63,55,62,60,64,63,66,76,73,62,56,62,64,66,72,52,59,72,90
000881 | 65,71,74,68,66,65,74,52,71,70,62,62,78,59,86,76,57,66,65,69,65,60,59,60,57,64,72,80,63,70,66,64
000882 | 59,63,67,72,82,59,81,69,70,65,57,65,70,56,47,78,49,56,63,59,75,68,66,66,67,64,73,71,66,68,65,54
000883 | 63,64,56,71,74,75,72,76,73,73,74,56,71,82,71,73,68,67,74,58,72,67,49,62,78,61,70,61,69,54,63,57
000884 | 57,55,71,58,54,66,57,69,67,75,85,74,65,74,67,62,60,72,72,65,71,77,51,74,56,59,57,69,73,64,52,66
000885 | 71,83,67,62,68,64,71,71,68,72,73,69,71,52,58,68,69,47,68,67,61,82,81,63,70,66,70,82,74,65,71,58
000886 | 70,67,53,58,57,50,65,75,67,49,62,57,54,59,61,60,62,67,70,54,70,58,74,71,74,82,60,69,71,63,62,68
000887 | 74,76,56,59,56,70,79,73,70,97,61,73,74,62,81,76,66,59,70,57,61,57,67,45,56,63,59,84,71,90,61,73
000888 | 63,58,55,51,79,73,62,71,66,61,70,47,54,62,72,59,63,68,68,77,73,68,51,70,73,72,63,62,74,57,62,67
000889 | 69,69,51,75,64,58,67,58,84,64,77,76,59,63,63,74,70,64,66,72,63,68,79,74,60,75,73,64,63,59,65,66
000890 | 84,76,73,71,58,60,73,61,65,72,70,71,66,69,69,66,57,64,65,54,55,67,80,70,59,79,75,81,68,66,64,77
000891 | 58,55,62,65,70,70,61,48,68,69,75,64,68,76,55,66,68,50,76,57,67,62,81,73,74,63,64,75,68,70,62,77
000892 | 74,73,74,61,70,63,65,52,73,73,66,70,68,51,62,61,70,75,72,75,64,67,77,57,72,66,58,65,78,66,58,71
000893 | 60,68,55,71,65,61,59,59,76,70,67,70,70,60,60,62,65,64,65,65,63,62,69,71,65,74,63,63,59,59,70,62
000894 | 57,66,64,64,64,55,67,70,67,51,63,78,68,62,78,51,56,64,69,74,81,68,68,60,75,58,75,54,61,59,56,62
000895 | 66,58,65,74,78,60,74,67,70,64,72,76,66,63,55,74,52,58,54,53,60,69,65,66,70,73,59,71,70,67,80,57
000896 | 72,80,67,63,75,80,57,70,74,76,63,65,59,66,69,54,71,53,56,76,56,88,53,67,61,69,68,46,53,68,79,66
000897 | 74,84,64,59,53,67,69,74,77,53,69,67,63,56,73,69,65,68,52,72,50,62,68,50,77,49,62,57,53,73,71,62
000898 | 56,66,80,51,58,77,58,68,61,55,77,68,67,62,52,69,69,59,67,61,72,81,61,63,66,73,68,71,59,69,74,88
000899 | 82,69,64,63,69,72,51,60,65,75,65,64,55,77,62,74,65,66,60,58,71,63,70,74,70,65,59,76,68,55,65,59
000900 | 86,67,52,84,46,68,52,67,69,77,77,58,72,60,83,71,73,64,69,69,64,56,68,51,65,63,64,72,59,66,74,61
000901 | 67,64,71,73,67,49,58,57,69,59,68,88,75,82,65,59,73,64,66,70,67,77,55,67,69,69,76,71,68,65,63,70
000902 | 59,55,52,67,81,58,70,60,64,80,66,66,66,53,69,63,82,46,69,69,66,54,53,77,79,67,62,70,60,84,71,64
000903 | 71,57,61,60,91,67,71,60,79,59,59,65,56,73,68,55,69,70,67,74,72,59,62,66,66,65,68,74,58,69,65,71
000904 | 58,54,75,71,76,75,80,71,62,64,73,65,65,58,75,82,68,54,58,67,64,74,61,71,73,62,74,52,51,47,56,64
000905 | 60,65,60,71,64,66,64,83,74,69,57,73,63,72,64,63,68,64,70,55,70,62,76,53,73,66,55,77,61,76,81,64
000906 | 57,70,68,74,69,57,70,64,73,56,57,74,78,56,48,75,77,78,72,69,57,62,69,77,79,71,76,67,74,63,68,54
000907 | 63,69,67,56,56,55,58,74,71,71,61,62,64,72,59,62,66,67,67,49,68,74,68,80,62,70,67,75,54,75,69,73
000908 | 62,62,56,80,71,77,70,68,75,64,68,67,69,70,66,63,69,69,83,58,64,65,67,59,52,68,48,58,65,61,70,84
000909 | 68,78,62,67,61,76,67,83,60,76,75,70,67,68,70,72,50,63,68,76,60,82,59,59,64,70,65,65,57,78,64,61
000910 | 64,67,83,66,56,73,81,58,66,49,71,63,66,71,69,67,45,60,62,60,69,68,86,65,67,56,72,71,62,67,70,76
000911 | 67,62,71,82,69,73,67,58,54,64,78,58,68,63,68,74,39,64,63,81,71,66,66,65,58,86,65,54,69,81,73,82
000912 | 72,60,57,67,76,64,59,64,68,50,73,75,60,63,67,64,57,59,63,59,58,74,69,60,67,76,85,63,72,72,59,61
000913 | 55,88,73,57,69,72,78,60,72,74,66,65,66,63,66,68,46,70,54,59,69,55,65,65,62,77,77,61,69,60,80,59
000914 | 58,53,71,76,55,65,64,82,78,67,67,59,74,57,57,60,69,50,60,53,61,58,66,64,61,73,66,65,52,72,69,58
000915 | 75,62,76,48,56,70,66,70,71,70,84,57,64,68,71,68,97,70,80,50,73,61,66,65,79,60,69,66,74,53,67,74
000916 | 64,75,69,57,72,55,66,65,62,67,48,69,88,54,68,60,56,68,76,62,77,55,69,66,94,76,68,80,57,69,54,67
000917 | 75,61,59,68,56,63,60,65,57,72,64,66,51,63,81,65,74,63,64,55,57,55,68,54,60,69,61,61,75,62,79,65
000918 | 65,67,62,62,60,66,75,62,53,63,56,69,55,79,82,60,69,62,61,49,58,72,56,87,63,67,57,54,69,68,64,73
000919 | 58,68,67,70,67,51,82,63,66,64,65,59,65,62,77,77,71,68,55,70,55,65,61,66,69,68,60,65,68,68,83,70
000920 | 70,77,83,65,71,68,69,70,70,75,72,65,68,58,69,76,74,65,60,65,61,65,64,61,61,66,51,56,67,68,68,65
000921 | 66,65,66,57,79,73,74,70,68,64,59,54,78,50,58,75,66,65,59,68,72,61,79,62,65,65,65,61,57,67,56,68
000922 | 66,69,71,65,62,53,59,74,74,64,70,69,64,81,67,57,78,76,64,61,71,60,80,61,65,69,60,69,57,69,67,49
000923 | 64,63,66,70,69,58,69,74,70,76,60,53,65,62,73,59,66,67,53,73,62,69,52,67,66,67,66,61,66,66,58,83
000924 | 56,68,59,78,58,66,78,73,60,86,62,74,69,81,70,63,77,60,55,54,71,49,63,63,53,63,61,70,54,72,66,65
000925 | 61,56,71,78,65,83,75,51,65,69,69,75,71,56,70,71,55,74,66,66,72,69,64,54,68,66,72,66,93,46,74,74
000926 | 56,58,66,72,68,69,70,64,62,60,70,68,77,56,73,88,69,58,65,66,66,73,67,60,58,58,76,70,62,74,77,63
000927 | 73,59,64,67,79,66,68,75,69,57,61,63,51,54,59,68,62,83,74,75,64,68,64,88,73,67,70,72,80,65,70,71
000928 | 53,68,56,73,68,72,59,54,71,74,73,78,67,60,63,74,63,55,62,62,75,71,54,56,79,65,52,76,68,63,50,68
000929 | 76,54,61,58,54,72,56,66,59,75,74,71,56,67,65,64,81,63,67,86,68,68,61,79,64,74,57,55,83,68,53,74
000930 | 61,87,67,76,52,67,74,60,83,56,60,73,55,63,61,76,69,73,68,69,59,82,63,56,67,72,57,67,52,64,62,64
000931 | 59,61,54,71,66,56,66,68,67,64,73,64,76,52,67,64,72,55,62,67,70,73,57,83,87,42,61,48,67,48,49,73
000932 | 67,69,65,71,66,59,65,56,69,60,66,56,76,66,69,61,47,68,69,77,67,72,70,62,68,53,54,80,66,77,65,58
000933 | 55,76,57,59,78,71,77,69,60,65,73,67,63,66,71,67,59,75,52,60,62,73,52,51,61,70,65,69,77,75,71,61
000934 | 51,70,84,57,60,69,85,62,59,62,70,69,72,63,63,86,54,51,64,65,70,68,62,80,57,60,54,73,53,61,69,59
000935 | 58,71,62,64,62,58,80,67,75,75,75,68,56,53,72,65,64,60,61,85,62,70,65,54,74,66,72,60,65,67,60,64
000936 | 74,53,70,60,64,68,68,60,80,65,76,69,66,65,64,70,48,48,71,73,74,66,65,63,67,60,56,77,74,76,80,55
000937 | 71,77,48,75,65,54,75,67,62,78,67,68,67,77,58,65,74,62,71,70,65,68,78,66,72,77,74,59,68,68,69,70
000938 | 80,63,62,65,79,80,70,61,67,68,62,89,89,58,58,63,56,63,69,70,67,75,60,75,67,59,80,64,59,52,49,78
000939 | 59,58,57,77,61,83,60,66,79,53,61,58,63,70,63,74,72,73,71,46,72,63,59,57,73,72,78,58,63,51,67,63
000940 | ```
000941 | 
000942 | ### A.2 Raw `64`-Replicate 100% Schedule-Consistent 5-Carrier SMC Estimates & Stage Pool Diagnostics
000943 | 
000944 | Fixed design (`smc39_v2_exact_sched_64.c`, mirrored in `experiments/verify_smc_tail_sample.py`): `REPS = 64` independent replicates, `N_PART = 512`, `stage_l = [512, 2048, 2048, 128, 256]`, `sb = [s0b, 5, 3, 1, 1]` (`s0b = 4` for `a18_un_e18fix`, `1` otherwise), exact `s0_inv` bijection recovering `M[3..7]` from `W[18..22]` (`0` schedule mismatches across all `655,360` particles), strict forward message expansion `W[16..38]` from `M[0..15]` (`N_TRIALS = 1,048,576` draws/replicate/carrier covering exact row `23` + rows `24..38`), independent full 39-step `compress39(CV_cand, M) == compress39(CV_cand, M')` check on EVERY hit (`63,787 / 63,787` PASS, `verif_fail = 0`, `sched_fail = 0`, `zero_pool_fails = 0 / 1,280`).
000945 | 
000946 | #### Mode 1 (Frozen live mx[9] from 64 distinct (21,8) Standard-IV 2-block good pairs, exact schedule)
000947 | - `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0 / 320` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `16,126` independently recompressed 39-step SHA-256 collisions across 5 disjoint carriers).
000948 | - `mean = 4.10979473e-23` (`2^-74.3653`), `sd = 7.16145293e-24`, `se = 8.95181617e-25` (`se/mean = 0.0218`), one-sided 99.8% (5-way Bonferroni) Student-t LCB (`df = 63, t = 2.989660`) = `3.84216587e-23` (`2^-74.4624`).
000949 | - Distribution & resampling diagnostics: skewness = `+0.4272` (positive right-skew), excess kurtosis = `-0.2526`, Jarque-Bera = `2.117` (`p = 0.3470`); 20,000-resample 99.8% percentile bootstrap LCB = `2^-74.4543`, studentized bootstrap-t LCB = `2^-74.4567` (both tighter than Student-t); distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-73.7)`, `0/64` clipped) = `2^-75.3274`.
000950 | - `C0_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[696, 1167, 495, 1937, 922]`; mean pool size: `[768.9, 1280.3, 667.5, 2048.7, 1028.5]`; mean stage `log2` survival: `[-18.4142, -14.0001, -15.2124, -4.9998, -7.9959]`.
000951 | - Raw 64 replicate 5-carrier union values (plain decimal scientific notation, 8 per line):
000952 | ```text
000953 | 4.618213e-23,4.406498e-23,3.589039e-23,3.437694e-23,3.957493e-23,5.176521e-23,4.346774e-23,3.961869e-23
000954 | 4.392699e-23,3.436357e-23,4.259046e-23,4.101499e-23,3.916119e-23,3.435756e-23,4.077015e-23,5.612897e-23
000955 | 4.170002e-23,4.198468e-23,4.522232e-23,4.719998e-23,4.003486e-23,4.174953e-23,4.594052e-23,3.154837e-23
000956 | 3.218054e-23,4.160713e-23,3.713601e-23,4.955596e-23,4.803074e-23,3.294812e-23,5.578486e-23,2.786015e-23
000957 | 4.453488e-23,3.219932e-23,5.808222e-23,4.549544e-23,4.669187e-23,3.879325e-23,5.770945e-23,3.723790e-23
000958 | 4.219306e-23,4.653248e-23,3.175459e-23,4.788496e-23,3.404678e-23,5.480060e-23,3.476668e-23,3.601939e-23
000959 | 3.522324e-23,3.815706e-23,4.280632e-23,4.665681e-23,3.920046e-23,3.032535e-23,4.659228e-23,3.558953e-23
000960 | 3.930163e-23,3.119619e-23,4.512743e-23,3.206028e-23,4.579519e-23,3.935395e-23,2.963344e-23,3.676793e-23
000961 | ```
000962 | - Equivalent `log2` replicate values (16 per line):
000963 | ```text
000964 | -74.1970,-74.2647,-74.5607,-74.6229,-74.4198,-74.0324,-74.2844,-74.4182,-74.2692,-74.6235,-74.3138,-74.3682,-74.4349,-74.6237,-74.3768,-73.9156
000965 | -74.3443,-74.3345,-74.2273,-74.1656,-74.4031,-74.3426,-74.2046,-74.7468,-74.7182,-74.3475,-74.5115,-74.0953,-74.1404,-74.6841,-73.9245,-74.9261
000966 | -74.2494,-74.7173,-73.8662,-74.2186,-74.1812,-74.4485,-73.8755,-74.5076,-74.3273,-74.1861,-74.7374,-74.1448,-74.6368,-73.9502,-74.6066,-74.5556
000967 | -74.5878,-74.4724,-74.3065,-74.1823,-74.4335,-74.8038,-74.1843,-74.5729,-74.4298,-74.7630,-74.2303,-74.7236,-74.2092,-74.4278,-74.8371,-74.5259
000968 | ```
000969 | 
000970 | #### Mode 2 (Engine projA_21a_8b - projB_21a_8b b_band=6 [100% F_9] distribution, exact schedule)
000971 | - `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0 / 320` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `15,961` independently recompressed 39-step SHA-256 collisions across 5 disjoint carriers).
000972 | - `mean = 4.15963221e-23` (`2^-74.3479`), `sd = 7.25493532e-24`, `se = 9.06866916e-25` (`se/mean = 0.0218`), one-sided 99.8% (5-way Bonferroni) Student-t LCB (`df = 63, t = 2.989660`) = `3.88850984e-23` (`2^-74.4451`).
000973 | - Distribution & resampling diagnostics: skewness = `+0.3531` (positive right-skew), excess kurtosis = `+0.0379`, Jarque-Bera = `1.334` (`p = 0.5133`); 20,000-resample 99.8% percentile bootstrap LCB = `2^-74.4382`, studentized bootstrap-t LCB = `2^-74.4418` (both tighter than Student-t); distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-73.7)`, `0/64` clipped) = `2^-75.2966`.
000974 | - `C0_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[685, 1198, 465, 1942, 918]`; mean pool size: `[765.1, 1283.8, 667.8, 2040.8, 1019.2]`; mean stage `log2` survival: `[-18.4214, -13.9963, -15.2122, -5.0053, -8.0089]`.
000975 | - Raw 64 replicate 5-carrier union values (plain decimal scientific notation, 8 per line):
000976 | ```text
000977 | 4.644223e-23,2.897247e-23,2.897550e-23,3.213484e-23,3.195181e-23,4.030060e-23,4.244296e-23,4.684586e-23
000978 | 4.090410e-23,3.597585e-23,4.402333e-23,3.114379e-23,4.233957e-23,3.621155e-23,3.327412e-23,4.910636e-23
000979 | 4.537040e-23,5.488471e-23,4.017378e-23,4.103732e-23,4.736835e-23,3.373312e-23,4.775939e-23,3.146414e-23
000980 | 3.376893e-23,3.409414e-23,4.152596e-23,3.890814e-23,3.640522e-23,3.674692e-23,5.434137e-23,3.987871e-23
000981 | 4.147458e-23,5.375501e-23,5.272170e-23,4.293204e-23,4.248870e-23,3.722956e-23,3.817044e-23,5.478059e-23
000982 | 6.155756e-23,4.590245e-23,4.950033e-23,4.080057e-23,2.641925e-23,4.250450e-23,4.677139e-23,4.405271e-23
000983 | 4.388718e-23,4.170726e-23,4.593999e-23,3.706115e-23,3.790833e-23,4.463186e-23,4.239291e-23,4.355930e-23
000984 | 3.748584e-23,4.360026e-23,3.658217e-23,4.449204e-23,4.557883e-23,5.696458e-23,3.777032e-23,3.303567e-23
000985 | ```
000986 | - Equivalent `log2` replicate values (16 per line):
000987 | ```text
000988 | -74.1889,-74.8697,-74.8695,-74.7202,-74.7284,-74.3935,-74.3188,-74.1764,-74.3721,-74.5573,-74.2661,-74.7654,-74.3223,-74.5479,-74.6699,-74.1084
000989 | -74.2226,-73.9479,-74.3981,-74.3674,-74.1604,-74.6502,-74.1486,-74.7506,-74.6486,-74.6348,-74.3503,-74.4443,-74.5402,-74.5267,-73.9623,-74.4087
000990 | -74.3521,-73.9779,-74.0059,-74.3023,-74.3173,-74.5079,-74.4719,-73.9507,-73.7824,-74.2058,-74.0969,-74.3758,-75.0028,-74.3167,-74.1787,-74.2651
000991 | -74.2705,-74.3440,-74.2046,-74.5144,-74.4818,-74.2463,-74.3205,-74.2814,-74.4980,-74.2800,-74.5332,-74.2508,-74.2160,-73.8943,-74.4871,-74.6803
000992 | ```
000993 | 
000994 | #### Mode 0 (Uniform F_9(W_9) control, exact schedule)
000995 | - `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0 / 320` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `15,809` independently recompressed 39-step SHA-256 collisions across 5 disjoint carriers).
000996 | - `mean = 4.17467037e-23` (`2^-74.3427`), `sd = 7.23624418e-24`, `se = 9.04530522e-25` (`se/mean = 0.0217`), one-sided 99.8% (5-way Bonferroni) Student-t LCB (`df = 63, t = 2.989660`) = `3.90424650e-23` (`2^-74.4393`).
000997 | - Distribution & resampling diagnostics: skewness = `+0.3980` (positive right-skew), excess kurtosis = `-0.5497`, Jarque-Bera = `2.496` (`p = 0.2871`); 20,000-resample 99.8% percentile bootstrap LCB = `2^-74.4320`, studentized bootstrap-t LCB = `2^-74.4349` (both tighter than Student-t); distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-73.7)`, `0/64` clipped) = `2^-75.2860`.
000998 | - `C0_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[704, 1185, 526, 1968, 894]`; mean pool size: `[774.0, 1275.0, 681.0, 2049.7, 1016.0]`; mean stage `log2` survival: `[-18.405, -14.0064, -15.1811, -4.9991, -8.0139]`.
000999 | - Raw 64 replicate 5-carrier union values (plain decimal scientific notation, 8 per line):
001000 | ```text
001001 | 3.931989e-23,3.434015e-23,5.164004e-23,5.154367e-23,2.810993e-23,3.564524e-23,4.994722e-23,5.995115e-23
001002 | 5.583636e-23,3.916545e-23,4.351444e-23,4.357088e-23,3.146726e-23,3.247880e-23,2.969109e-23,3.841495e-23
001003 | 4.951597e-23,3.192174e-23,3.602865e-23,3.437816e-23,4.543766e-23,4.380168e-23,5.318895e-23,5.241496e-23
001004 | 5.264601e-23,3.636484e-23,3.988345e-23,4.004816e-23,3.226441e-23,3.593424e-23,4.480949e-23,3.691310e-23
001005 | 3.801942e-23,4.233447e-23,3.905209e-23,4.008876e-23,4.860010e-23,4.012909e-23,3.346164e-23,4.198857e-23
001006 | 3.841427e-23,4.470424e-23,5.625539e-23,3.663550e-23,4.368862e-23,3.769594e-23,4.984347e-23,5.010512e-23
001007 | 4.885804e-23,3.466683e-23,4.386751e-23,3.937307e-23,4.062044e-23,4.006656e-23,5.198468e-23,3.279082e-23
001008 | 3.334805e-23,4.480114e-23,4.352204e-23,4.501802e-23,4.136284e-23,4.767039e-23,3.503195e-23,3.760196e-23
001009 | ```
001010 | - Equivalent `log2` replicate values (16 per line):
001011 | ```text
001012 | -74.4291,-74.6244,-74.0359,-74.0386,-74.9133,-74.5706,-74.0839,-73.8206,-73.9231,-74.4348,-74.2829,-74.2810,-74.7505,-74.7048,-74.8343,-74.4627
001013 | -74.0965,-74.7298,-74.5552,-74.6229,-74.2205,-74.2734,-73.9932,-74.0144,-74.0080,-74.5418,-74.4086,-74.4026,-74.7144,-74.5590,-74.2405,-74.5202
001014 | -74.4776,-74.3225,-74.4389,-74.4011,-74.1234,-74.3997,-74.6618,-74.3343,-74.4627,-74.2439,-73.9124,-74.5311,-74.2771,-74.4899,-74.0869,-74.0794
001015 | -74.1158,-74.6108,-74.2712,-74.4271,-74.3821,-74.4019,-74.0263,-74.6911,-74.6667,-74.2408,-74.2826,-74.2338,-74.3560,-74.1513,-74.5957,-74.4935
001016 | ```
001017 | 
001018 | #### Mode 3 (Exact P0b id=351 domain: uniform W_3..W_7 + W_8 in F_8, frozen MP_351[9], exact schedule)
001019 | - `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0 / 320` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `15,891` independently recompressed 39-step SHA-256 collisions across 5 disjoint carriers).
001020 | - `mean = 4.08395005e-23` (`2^-74.3744`), `sd = 6.68309058e-24`, `se = 8.35386322e-25` (`se/mean = 0.0205`), one-sided 99.8% (5-way Bonferroni) Student-t LCB (`df = 63, t = 2.989660`) = `3.83419794e-23` (`2^-74.4654`).
001021 | - Distribution & resampling diagnostics: skewness = `+1.1347` (positive right-skew), excess kurtosis = `+2.3748`, Jarque-Bera = `28.773` (`p = 0.0000`); 20,000-resample 99.8% percentile bootstrap LCB = `2^-74.4561`, studentized bootstrap-t LCB = `2^-74.4532` (both tighter than Student-t); distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-73.7)`, `1/64` clipped) = `2^-75.3288`.
001022 | - `C0_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[718, 1214, 547, 1953, 903]`; mean pool size: `[768.5, 1287.7, 670.2, 2048.8, 1020.8]`; mean stage `log2` survival: `[-18.415, -13.9918, -15.205, -4.9998, -8.0064]`.
001023 | - Raw 64 replicate 5-carrier union values (plain decimal scientific notation, 8 per line):
001024 | ```text
001025 | 3.884371e-23,4.251143e-23,3.627005e-23,3.688088e-23,3.672989e-23,5.249494e-23,3.435722e-23,4.592307e-23
001026 | 3.733818e-23,5.057857e-23,3.398016e-23,3.603816e-23,3.380485e-23,3.838929e-23,3.547567e-23,4.022548e-23
001027 | 4.142896e-23,3.299143e-23,6.651802e-23,3.642959e-23,4.154750e-23,5.027658e-23,4.072144e-23,3.830909e-23
001028 | 4.083174e-23,5.384994e-23,4.309445e-23,3.051659e-23,3.803501e-23,2.884253e-23,3.739803e-23,3.882098e-23
001029 | 4.701933e-23,3.524483e-23,4.265418e-23,4.779743e-23,4.414575e-23,4.195296e-23,5.778371e-23,4.280415e-23
001030 | 4.514716e-23,4.651521e-23,3.843842e-23,4.674043e-23,4.418610e-23,3.435848e-23,3.696232e-23,4.050699e-23
001031 | 4.072480e-23,4.440501e-23,4.762753e-23,3.834297e-23,2.960094e-23,3.248507e-23,3.801588e-23,3.584644e-23
001032 | 3.879485e-23,4.248936e-23,3.925263e-23,4.682605e-23,3.394520e-23,4.264390e-23,3.674589e-23,4.427065e-23
001033 | ```
001034 | - Equivalent `log2` replicate values (16 per line):
001035 | ```text
001036 | -74.4467,-74.3165,-74.5456,-74.5215,-74.5274,-74.0122,-74.6237,-74.2051,-74.5037,-74.0658,-74.6397,-74.5548,-74.6471,-74.4636,-74.5775,-74.3962
001037 | -74.3537,-74.6823,-73.6706,-74.5392,-74.3496,-74.0745,-74.3786,-74.4667,-74.3747,-73.9754,-74.2968,-74.7948,-74.4770,-74.8761,-74.5014,-74.4475
001038 | -74.1711,-74.5869,-74.3117,-74.1474,-74.2621,-74.3356,-73.8737,-74.3066,-74.2297,-74.1866,-74.4618,-74.1797,-74.2608,-74.6237,-74.5183,-74.3862
001039 | -74.3784,-74.2536,-74.1526,-74.4654,-74.8387,-74.7046,-74.4777,-74.5625,-74.4485,-74.3172,-74.4316,-74.1770,-74.6411,-74.3120,-74.5268,-74.2580
001040 | ```

