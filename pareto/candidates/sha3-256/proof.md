# Full-Round (24-Round) SHA3-256 Ordinary Collision via `CL5-Z7R` 7-Slice Linear Structure + 2-Row Cancellation + Super-Batched Static Circuit & Flat Append-Only Sorted DP Array (`collision-gates-v3`)

## 1. Exact Target, Cost Contract, and Headline Claim

- **Target profile:** `sha3-256-r24-prefix-v1` (full 24-round FIPS 202 SHA3-256: Keccak-$f[1600]$, rate $r = 1088$ bits / 136 bytes, capacity $c = 512$ bits / 64 bytes, all-zero 1600-bit initial state, delimited suffix `0x06` followed by `pad10*1`, standard little-endian lane/bit encoding, rounds $0..23$ inclusive, complete 256-bit digest squeeze).
- **Attack class:** `ordinary-collision` (two distinct finite byte strings $M_a \ne M_b$ of length 271 bytes with identical 256-bit SHA3-256 digests).
- **Cost & scoring policy:** `collision-gates-v3` (`hashsmash-gate-tm-v3`), canonical 32-byte complete-hash denominator $D(24) = 146,880$ gates, literal Keccak-$f[1600]$ numerator permutation price $N(24) = 153,600$ gates, two-input `AND`/`XOR`/`OR` = 1 gate, `NOT`/constants/fixed wiring/fanout = 0 gates, all indexed memory priced under `addressed_memory_caps`, 1 MiB memory floor $2^{20} = 1,048,576$ bytes.
- **Step circuit (`CL5-Z7R`):** Exact zero-CSE static fixed-wiring Boolean cost **`103,646` XOR1 + `34,181` AND1 = `137,827` gates/step** (`-76` gates below prior 24-round `CL5-Z8` `137,903`, `-6.16%` below $D(24) = 146,880$). Zero runtime register-file indexing, zero bytecode interpreter, zero hidden CSE.
- **Resident memory:** Strictly $\le 948,672$ bytes $\le 1,048,576$ bytes (`memory_log2_bytes = 20`, `99,904` bytes headroom, zero memory penalty).
- **Success probability:** Certified ideal-function lower bound $P_{\mathrm{ideal}} = \Pr_{S_0, F}[Y_F = 1] \ge 0.390115001$, transferred via sole declared heuristic `H1-random-function-model` ($\delta_{\mathrm{TV}} = 0.0001$) to $\Pr_{S_0}[Y_f = 1] \ge 0.390015001 > 0.39$.
- **Advice & preprocessing:** `nonuniform_advice_log2_bytes = 0`; Phase 0 deterministically searches $t \in [0, 2^{28})$ and is charged in full inside `gate-ledger.json` and `claim.time_log2`.
- **Baseline reference:** `baseline_improved = "sha3-256-r24-nominal-v2"` (schema-required nominal organizer reference identifier).

## 2. The `CL5-Z7R` 7-Slice Linear Structure & Explicit 2-Row Cancellation

### 2.1 Two-Block 271-Byte Embedding and Exact Input Bijection

All candidate messages have exact length 271 bytes: $M(x) = M_1 \| M_2(x)$, where Block 1 is the fixed 136-byte block $M_1 = \mathrm{le64}(t^*) \| 0^{128}$ with $t^* = 236096267$, yielding fixed post-Block-1 state $S_1 = \mathrm{Keccak\text{-}f1600}_{24}(M_1 \| 0^{512})$, and Block 2 is the 135-byte block $M_2(x)$ so FIPS 202 padding places `0x06 | 0x80 = 0x86` in the single final byte (bits $56..63$ of lane 16 = $(1, 3)$).

Let $B_0 = (\pi \circ \rho \circ \theta_0)(S_1 \oplus (M_2(x) \| \texttt{0x86} \| 0^{512}))$ denote the post-$(\theta_0, \rho, \pi)$ state of Round 0. Unlike the 8-slice `CL5-Z8` construction (which activated 7 rate lanes across 8 slices and released `C1[0]` on 8 slices), **`CL5-Z7R`** shrinks the active slice window to **7 contiguous slices** $Z_7 = \{58, 59, 60, 61, 62, 63, 0\}$ (`Z7_MASK = 0xfc00000000000001`, frozen complement `Z7_FRZ_MASK = 0x03fffffffffffffe`) by combining three mechanisms:

1. **Zero-Cost Pad Bit 63 Alignment (`((S1[16] ^ S1[21]) >> 63) == 0`):**
   Phase 0 filters $M_1$ so bit 63 of lane 16 already satisfies $(S_1[16]_{63} \oplus 1) = \neg S_1[21]_{63}$, zeroing pad bit 44 of $B_0[3, 1]$ without flipping $d_0[1]_{63}$ (keeping $B_0[4, 4][1] = 1$). Flipping the remaining 7 bits $56..62$ of $d_0[1]$ (whose column-4 images land inside $Z_7$ in $B_0[4, 4]$) zeroes all 8 bits of the `0x86` padding byte in $B_0[3, 1]$ identically.
2. **Simultaneous Release of $C_1[2]$ on $Z_7$ + Single Extra Bit $B_0[3, 4][1]$ (`DOF = 256`):**
   Releasing $C_1[2]$ on $Z_7$ frees all 7 bits $B_0[2, 4][Z_7]$ directly as unconstrained inputs (eliminating 7 bits of $v_4$ computation in `R0_solver` and creating 7 direct roots $v_3[55..61]$ in the $v_3$ recurrence, reducing it from 19 steps to **15 acyclic word steps**). Activating a single extra rate bit $B_0[3, 4][1]$ (`B34_EXTRA = 0x0000000000000002`, already inside $\mathrm{rol}_1(Z_7)$) brings the exact $\mathbb{F}_2$ linear system to $690$ variables, $434$ linear equations ($320$ from $C_0[0..4]$, $57$ from $C_1[2][Z_{\mathrm{frz}}]$, $57$ from $C_1[0][Z_{\mathrm{frz}}]$), exact $\mathbb{F}_2$ rank $434$, and $690 - 434 = 256$ unconstrained input bits $x = (x_0, x_1, x_2, x_3) \in \{0, 1\}^{256}$.
3. **Explicit 1-Row + 2-Row $M_3$ Cancellations in Round-1 $\theta_1$:**
   On frozen slices where exactly one capacity lane of $M_3$ is 1 (24 bits), $A_1[2, y] \oplus D_1[2]$ cancels identically to the constant $\neg \mathrm{rol}_1(C_1[3])$. On frozen slices where **exactly two** capacity lanes $y_1, y_2 \in \{0, 2, 3\}$ of $M_3$ are 1 (8 slices = 16 bits, masks `TWO_02`, `TWO_03`, `TWO_23`), $C_1[1] = (\neg v_{y_1}) \oplus (\neg v_{y_2}) = v_{y_1} \oplus v_{y_2}$ and $A_1[2, y_1] = v_{y_1}$, so $A_1[2, y_1] \oplus D_1[2] = A_1[2, y_2] \oplus \mathrm{rol}_1(C_1[3])$ (and symmetrically for $y_2$) — saving **16 additional XOR1 gates** via explicit mask-before-XOR wiring with zero CSE.

### 2.2 Unconditional Strict Injectivity on $\{0, 1\}^{256}$

Given $M_2(x)$, compute $A_0 = S_1 \oplus (M_2(x) \| \texttt{0x86} \| 0^{512})$ and $B_0 = (\pi \circ \rho \circ \theta_0)(A_0)$. All 256 bits of $x = (x_0, x_1, x_2, x_3)$ appear verbatim at fixed bit positions of $B_0$: $x_0 = B_0[2,0]$, $x_1 = B_0[2,1]$, $x_2 = B_0[2,2]$, and $x_3$ packs $B_0[2,3][3..9]$ (7 bits), $B_0[2,4][Z_7]$ (7 bits), $B_0[3,1][Z_7]$ (7 bits), $B_0[3,4][Z_7 \cup \{1\}]$ (8 bits), and $B_0[1,0..4][Z_7]$ (35 bits). Thus $M_2(x) = M_2(x') \implies B_0(x) = B_0(x') \implies x = x'$ unconditionally.

### 2.3 Exact Zero-CSE Gate Breakdown of `EvalStepF(x)`

Under pure single-bit $0/1$ constant propagation with **zero** cross-expression CSE and **zero** implicit $a \oplus a$ or $a \land a$ reductions (independently verified by `experiments/verify_cl5_z7r_r24.py`):

| Stage | XOR1 | AND1 | Total Gates |
| --- | ---: | ---: | ---: |
| `R0_solver` (15-step acyclic recurrence) | 494 | 0 | 494 |
| `R0_chi` + $\iota_0$ | 359 | 85 | 444 |
| `R1_theta` (explicit 24 single-row + 16 two-row cancel) | 630 | 0 | 630 |
| `R1_chi` + $\iota_1$ | 343 | 240 | 583 |
| `R2_theta` | 2,044 | 0 | 2,044 |
| `R2_chi` + $\iota_2$ | 1,600 | 1,600 | 3,200 |
| **Subtotal Rounds 0-2** | **5,470** | **1,925** | **7,395** |
| Rounds 3..22 (20 full unrolled fixed-register rounds) | 96,000 | 32,000 | 128,000 |
| Round 23 (4-lane 256-bit squeeze cone) | 2,176 | 256 | 2,432 |
| **Total `EvalStepF(x)`** | **103,646** | **34,181** | **137,827** |
## 3. Complete Algorithm Parameters, Memory Layout, and Addressed-Memory Domains

### 3.1 Exact Program-Enforced Parameters

- Unrolled super-batch size: $B = 20$ inline static copies of `EvalStepF(x)` per inner loop iteration; Stage-1 prefilter width $d_1 = 21$ bits (`OrLow21`).
- Nested batch-loop bounds (program-enforced): `LO_MAX` $= 2^{31} = 2147483648$, `MID_MAX` $= 2^{31} = 2147483648$, `HI_MAX` $= 3669299687578002944$.
- Exact total batches: $N_{\mathrm{batches}} = \mathrm{HI\_MAX} \cdot \mathrm{MID\_MAX} \cdot \mathrm{LO\_MAX} = 16921658066623458763829454506741989376$.
- Exact total hot evaluations: $E_{\mathrm{exact}} = B \cdot N_{\mathrm{batches}} = 338433161332469175276589090134839787520$.
- Stage-1 slow-path replay cap (program-enforced abort counter `s1_hits < S1_CAP`): `S1_CAP` $= 161538884398365791669642650976256$ (each hit replays at most $B = 20$ steps from `x_save`).
- Distinguished-point predicate (116 bits, disjoint from 48-bit tag): $\mathrm{DP}(y) \iff (y[0..111] = 0) \land \neg(y[112] \land y[113] \land y[114] \land y[115])$, exact density $\theta = (15/16) \cdot 2^{-112}$ and mean trail length $L = (16/15) \cdot 2^{112} \approx 5.53845 \times 10^{33}$.
- Flat append-only DP array capacity (program-enforced `dp_len < R_MAX`): $R_{\max} = 65536 = 2^{16}$ entries of `uint64_t` packing `(tag48 << 16) | trail_id`, where `tag48 = (y >> 116) & (2^48 - 1)` is bit-disjoint from the 116-bit DP predicate and `trail_id` $\in [0, 65535]$.
- Trail length cap (program-enforced): soft check at $L_{\mathrm{cap}} = \lceil 22 L \rceil = 121845899613617279741035079461240832$ on every Stage-1 hit AND every `LO_MAX` epoch boundary (`EPOCH_STEPS = 20 * 2^31 = 42949672960`), guaranteeing every trail terminates within $L_{\mathrm{cap,hard}} = L_{\mathrm{cap}} + \mathrm{EPOCH\_STEPS} = 121845899613617279741035122410913792$ steps even with zero Stage-1 hits.
- Checkpointed retrace buffer: 512 checkpoints of 32 bytes each (256 slots for trail $a$ in `CKPT[0..255]`, 256 slots for trail $b$ in `CKPT[256..511]`), stride $\Delta = \lceil L_{\mathrm{cap,hard}} / 256 \rceil = 475960545365692498988418279145472$, maximum retrace steps $R_{\mathrm{retrace}} = 2 L_{\mathrm{cap,hard}} + 11 \Delta = 248927365226257176970942845892427776$.
- Phase 0 search budget (program-enforced): $T_{\max} = 2^{28} = 268435456$ candidate $M_1$ blocks, optimizing `(C1[0], C1[2])` on at most $C_{\mathrm{opt}} = 64$ filtered hits (`((S1[16]^S1[21])>>63)==0 && wt_unp7 <= 43`), deterministically selecting $t^* = 236096267$.
### 3.2 Resident Memory Budget and Proven Addressed-Memory Domains ($\le 1$ MiB)

Every runtime-indexed array is statically allocated with a proven power-of-two aligned 256-bit word domain and accessed exclusively through exhibited word-aligned lowering helpers:

1. **Flat append-only DP array `DP_WORDS[16384][4]` (`524,288` B):**
   $M = 16,384 = 2^{14}$ aligned 256-bit words (`address_bits = 14`, `width = 256`). During Phase 0 `derive_c0_rref()` temporarily reuses words `0..639` of `DP_WORDS` (indices `2*p` and `2*p+1` for $p \in [0, 319]$, strictly $< 16,384$, priced at `address_bits = 14`, `width = 256`) so zero extra RAM is allocated for Gaussian elimination. During Phases 2-3 `DP_WORDS` stores up to `R_MAX = 65,536` packed `uint64_t` DP records via `load_DP_u64(idx)` (1 `read(256, 14)` + 4-way branchless mask select) and `store_DP_u64(idx, val)` (1 `read(256, 14)` + branchless merge + 1 `write(256, 14)`). Because `DP` is append-only (`dp_len = 0`), zero initialization loop is required.
2. **Checkpoint buffer `CKPT[512][4]` (`16,384` B):**
   $M = 512 = 2^9$ aligned 256-bit words (`address_bits = 9`, `width = 256`), indexed exclusively by `slot & 0x1FFu` $\in [0, 511]$. Each checkpoint store is 1 `write(256, 9)` and each checkpoint load is 1 `read(256, 9)`.
3. **Static fixed-wiring machine code & scalar state (`<= 408,000` B):**
   - `EvalStepF` (1 unrolled 24-round fixed-register 64-bit lane-native function; zero loops, zero runtime register indexing): measured `<= 18,500` B under `gcc -Os`.
   - `EvalStepF_Batch20` (20 inline fixed-wiring copies): `<= 370,000` B.
   - Phase 0/1/2/3 control (`search_m1_phase0`, `eval_r1_r2_bp`, `optimize_c1_targets`, `derive_c0_rref`, `verify_spec_phase1`, `heapsort_inplace_dp`, `retrace_pair`, `encode_msg271`, `keccak_f1600_literal`, `SPEC` `< 1 KiB`, scalar stack `< 8 KiB`): `<= 38,000` B.
4. **Total Peak Resident Memory:** `524,288 + 16,384 + 370,000 + 38,000 = 948,672` bytes $\le 1,048,576$ bytes (`99,904` bytes headroom; `memory_log2_bytes = 20`).
## 4. Exact Collision Success Probability Proof

Let $F: \{0,1\}^{256} \to \{0,1\}^{256}$ be a uniformly random function independent of the random 256-bit master seed $S_0$ (drawn once at zero gate cost via `independent-uniform-random256`). Each trail $j \in [0, R_{\max}-1]$ begins at $x_0(j) = \mathrm{SHA3\text{-}256}_{24}(S_0 \| \mathrm{le64}(j))$, modeled as independent uniform starting states under `H1-random-function-model`.

Let $\tau$ be the first step index $v \in [1, E_{\mathrm{exact}}]$ at which the evaluated input $x_v$ produces an output $F(x_v)$ matching a previously evaluated distinct input $x_u$ ($u < v, x_u \ne x_v$). Because $E_{\mathrm{exact}} = 338433161332469175276589090134839787520$:
$$\Pr[\tau \le E_{\mathrm{exact}}] = 1 - \prod_{i=0}^{E_{\mathrm{exact}}-1} \left(1 - \frac{i}{2^{256}}\right) \ge 1 - \exp\!\left(-\frac{E_{\mathrm{exact}}(E_{\mathrm{exact}}-1)}{2 \cdot 2^{256}}\right) = 0.390173287.$$

Given $\tau \le E_{\mathrm{exact}}$, the algorithm deterministically recovers the colliding pair $(x_u, x_v)$ and outputs distinct 271-byte colliding messages $M(x_u) \ne M(x_v)$ unless at least one of the following mutually accounted failure events occurs:
1. **$E_{\mathrm{active}}$ (self-collision on the single currently active trail, including cycle before DP):** At step $v$, the single active serial trail ($K = 1$) has expected length $\le L$ prior distinct states, so $\Pr[E_{\mathrm{active}}] \le E_{\mathrm{exact}} L / 2^{256} \le 1.618759234e-05$.
2. **$E_{\mathrm{late}}$ (second colliding trail fails to reach a DP before $E_{\mathrm{exact}}$):** By the $\mathcal{F}_{v-1}$-measurable stopping-time coupling of remaining geometric distance $\mathrm{Geom}(\theta)$ after $\tau$, $\Pr[E_{\mathrm{late}}] \le \sum_{s=1}^{E_{\mathrm{exact}}} \frac{s}{2^{256}}(1 - \theta)^{E_{\mathrm{exact}} - s} \le E_{\mathrm{exact}} L / 2^{256} \le 1.618759234e-05$.
3. **$E_{\mathrm{cut}}$ (any trail hits the length cap $L_{\mathrm{cap}} = \lceil 22 L \rceil$):** By union bound over at most $R_{\max} = 65,536$ trails, $\Pr[E_{\mathrm{cut}}] \le R_{\max} (1 - \theta)^{L_{\mathrm{cap}}} \le R_{\max} e^{-22} \le 1.828105809e-05$.
4. **$E_{\mathrm{ovf}}$ (total DPs exceed $R_{\max} = 65,536$):** Expected DP count is $\mu = E_{\mathrm{exact}} \theta = 61106.11$, with slack $\delta = R_{\max}/\mu - 1 \approx 0.0725$. By multiplicative Chernoff bound, $\Pr[E_{\mathrm{ovf}}] \le \exp(-\mu \delta^2 / (2 + \delta)) \le 5.055e-68$.
5. **$E_{\mathrm{tag}}$ (false 48-bit tag collision in sorted `DP[0..dp_len-1]` masking the true collision):** Because `tag48` uses bits $116..163$ strictly disjoint from the 116-bit DP predicate, any pair of distinct DPs collides on `tag48` with probability $2^{-48}$, giving $\Pr[E_{\mathrm{tag}}] \le \binom{R_{\max}}{2} 2^{-48} \le 7.629278116e-06$.
6. **$E_{\mathrm{seed}}$ (duplicate trail starting state) and $E_{\mathrm{s1}}$ (Stage-1 hits exceed `S1_CAP`):** $\Pr[E_{\mathrm{seed}}] \le R_{\max}^2 / 2^{257} \le 1.855e-68$; Stage-1 hits have mean $\mu_1 = E_{\mathrm{exact}} 2^{-21} \approx 1.61 \times 10^{32}$ and $+0.1\%$ slack gives $\Pr[E_{\mathrm{s1}}] < 10^{-100}$.

Summing all failure probabilities by the union bound:
$$\Pr[E_{\mathrm{bad}}] \le 0.000058286, \qquad P_{\mathrm{ideal}} = \Pr_{S_0, F}[Y_F = 1] \ge 0.390173287 - 0.000058286 = 0.390115001.$$

Applying our sole declared heuristic **`H1-random-function-model`** ($|\Pr_{S_0}[Y_f = 1] - \Pr_{S_0, F}[Y_F = 1]| \le \delta_{\mathrm{TV}} = 0.0001$ on the binary collision-success indicator $Y_f \in \{0, 1\}$):
$$\Pr_{S_0}[Y_f = 1] \ge 0.390115001 - 0.0001 = 0.390015001 > 0.39.$$
## 5. Complete Accounting Derivation (All Phases, Worst-Case / Program-Enforced)

Every executed operation across Phases 0, 1, 2, and 3 is bounded by program-enforced loop limits and cited directly to the exhibited freestanding C99 program in Section 6:

### 5.1 Phase 0 (Deterministic Online Specification Search)
- **Candidate $M_1$ permutations (`target_compressions`):** `search_m1_phase0()` executes `for (t = 0; t < P0_TMAX; t++)` with `P0_TMAX` $= 2^{28} = 268435456$, performing 1 literal Keccak-$f[1600]$ permutation per iteration = `268435456` permutations.
- **Phase 0 non-memory filter, coordinate descent, and Gaussian elimination (`p0_nonmem_K`):** Per candidate $t$, pad-bit and `wt_unp7` mask checks execute $\le 128$ non-memory ops ($\le 128 \cdot 2^{28} = 34359738368$). At most `P0_OPT_CAP = 64` filtered candidates run 3-pass bitwise coordinate descent (`optimize_c1_targets`: $\le 3 \cdot 114 = 342$ calls to `eval_r1_r2_bp`, each $\le 1,024$ non-memory ops = $22,413,312$), plus final `derive_c0_rref()` non-memory ops ($\le 2^{23}$), bounded conservatively by `128 * P0_TMAX + 67,108,864` non-memory ops priced at neutral `K = 6375`.
- **Phase 0 RREF addressed memory (`p0_rref_reads`, `p0_rref_writes`):** `derive_c0_rref()` stores its 320 pivot rows (each 320-bit mask + 1-bit RHS = 2 aligned 256-bit words) inside `DP_WORDS[0..639]` (`address_bits = 14`, `width = 256`), executing at most `320 * 320 * 4 = 409,600` `read(256, 14)` and `409,600` `write(256, 14)` operations.
### 5.2 Phase 1 (Specification Verification)
- **Verification permutation (`target_compressions`):** `verify_spec_phase1()` runs 1 literal Keccak-$f[1600]$ permutation on $M_1(t^*)$ and checks all derived `SPEC` constants and padding alignment in $\le 65,536$ non-memory ops (`p1_verify_K`, `K = 6375`). Because `DP` is append-only (`dp_len = 0`), Phase 1 performs zero writes to `DP_WORDS`.
### 5.3 Phase 2 (Hot Super-Batched DP Walk & Slow Path)
- **Hot `EvalStepF` Boolean gates (`p2_hot_xor1`, `p2_hot_and1`):** Exactly $E_{\mathrm{exact}} = B \cdot N_{\mathrm{batches}} = 20 \cdot 16921658066623458763829454506741989376 = 338433161332469175276589090134839787520$ evaluations, each executing exactly `103,646` `xor[1]` and `34,181` `and[1]` gates (zero runtime register addressing; all 24 rounds unrolled over fixed 64-bit lane registers).
- **Hot Stage-1 `OrLow21` prefilter (`p2_hot_s1_or1`, `p2_hot_s1_and1`):** Each of the $N_{\mathrm{batches}} = 16921658066623458763829454506741989376$ batches executes `20 * 20 = 400` `or[1]` gates (`OrLow21` on each of the 20 outputs) and `19` `and[1]` gates (combining `all_nz` across the 20 steps).
- **Hot inner epoch counter & single branch (`p2_hot_add32`, `p2_hot_eq32`, `p2_hot_or1_ctrl`, `p2_hot_branch`):** Each of the $N_{\mathrm{batches}}$ iterations executes 1 `add[32]` (`++lo`), 1 `equal[32]` (`lo == LO_MAX`), 1 `or[1]` (`(!all_nz) | (lo == LO_MAX)`), and 1 `conditional-branch256`.
- **Outer/middle epoch loop control & epoch-boundary trail-cut check (`p2_outer_K`):** Runs at most `HI_MAX * MID_MAX` $= 7879761078685270046735859712$ times, executing $\le 64$ non-memory ops per outer step (epoch counter update, trail-length accumulation `(lo - trail_lo_base) * BATCH_B`, cut check, branch) = `504304709035857282991095021568` K-ops.
- **Slow-path Stage-1 replay (`p2_s1_xor1`, `p2_s1_and1`, `p2_s1_ctrl_K`):** Program-enforced counter `s1_hits < S1_CAP` (`S1_CAP` $= 161538884398365791669642650976256$). Each hit restores `x_save` (fixed registers, 0 gates), adds prior uncounted steps `(lo - 1 - trail_lo_base) * BATCH_B`, and replays at most $B = 20$ scalar `EvalStepF` steps (`20 * 103,646` `xor[1]` + `20 * 34,181` `and[1]`) plus $\le 256$ non-memory ops (`DP116` check, 128-bit step/cap counters, cut check, branch).
- **Trail starts and flat DP appends (`target_compressions`, `p2_dp_reads`, `p2_dp_writes`, `p2_dp_ctrl_K`):** Program-enforced `dp_len < R_MAX = 65,536` and `trail_id < R_MAX = 65,536`. At most `65,536` trail starts execute 1 literal Keccak-$f[1600]$ permutation each (`65,536` in `target_compressions`). At most `65,536` DP appends execute 1 `store_DP_u64` each (`65,536` `read(256, 14)` + `65,536` `write(256, 14)` + `65,536 * 64` non-memory ops in `p2_dp_ctrl_K`).
### 5.4 Phase 3 (In-Place Heapsort, Scan, Checkpointed Retrace, Encode & Verify)
- **Deterministic in-place Heapsort & adjacent scan (`p3_sort_reads`, `p3_sort_writes`, `p3_sort_K`):** On $n = \mathrm{dp\_len} \le R_{\max} = 65,536$, `heapsort_inplace_dp()` executes at most $128 R_{\max} = 8,388,608$ `load_DP_u64` calls and at most $128 R_{\max} = 8,388,608$ `store_DP_u64` calls (verified empirically in `verify_cl5_z7r_r24.py`: actual $< 30 n$ loads, $< 18 n$ stores), plus adjacent scan $\le R_{\max} = 65,536$ `load_DP_u64` calls. Total `DP_WORDS` accesses in Phase 3: $\le 257 R_{\max} = 16,842,752$ `read(256, 14)` and $\le 128 R_{\max} = 8,388,608$ `write(256, 14)`, plus $\le 2048 R_{\max} = 134,217,728$ non-memory ops in `p3_sort_K`.
- **Checkpointed width-1 retrace (`p3_ret_xor1`, `p3_ret_and1`, `p3_ret_add64`, `p3_ret_ucmp64`, `p3_ret_eq64`, `p3_ret_ctrl1`, `p3_ret_branch`, `p3_ckpt_reads`, `p3_ckpt_writes`, `p3_ckpt_ctrl_K`):** Program-enforced step cap $R_{\mathrm{retrace}} = 2 L_{\mathrm{cap,hard}} + 11 \Delta = 248927365226257176970942845892427776$: Pass 1 walks both trails up to `L_CAP_HARD` steps recording $\le 256$ checkpoints each into `CKPT[0..255]` and `CKPT[256..511]` (`<= 512` `write(256, 9)`); Pass 2 aligns the longer trail via checkpoint lookup + binary search (`<= 8` iterations, `<= 9 \Delta` steps, `<= 512` `read(256, 9)`) and finishes lockstep in `<= 2 \Delta` steps. Each step executes `103,646` `xor[1]`, `34,181` `and[1]`, and at most `4` `add[64]` (two 128-bit increments), `6` `unsigned_compare[64]` (two `ge128` + two carry checks), `8` `equal[64]` (two `ge128` + `eq256`/`is_dp116`), `16` `or[1]` (boolean combiners), and `3` `conditional-branch256` (loop, checkpoint, DP/match). Non-step checkpoint-table bookkeeping and binary-search outer loop iterations use `<= 8,192` K-ops (`p3_ckpt_ctrl_K`).
- **Final trail-start recomputation, 271-byte encoding, and literal 2-block verification (`target_compressions`, `p3_final_K`):** Recomputing $x_0(\mathrm{id}_a), x_0(\mathrm{id}_b)$ uses `2` literal permutations; verifying $\mathrm{SHA3\text{-}256}_{24}(M_a) = \mathrm{SHA3\text{-}256}_{24}(M_b)$ on 271-byte (2-block) messages uses `4` literal permutations (`6` total in `target_compressions`); inline `encode_msg271` and digest comparison use $\le 8,192$ non-memory ops (`p3_final_K`).
- **Total `target_compressions`:** $2^{28} + 1 + 65,536 + 6 = 268500999$ literal Keccak-$f[1600]$ permutations.
## 6. Exhibited Freestanding C99 Implementation (Complete, Zero Opaque Bodies)

```c
#include <stdint.h>

/* Fixed compile-time constants */
static const uint64_t RC[24] = {
    0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808aULL,
    0x8000000080008000ULL, 0x000000000000808bULL, 0x0000000080000001ULL,
    0x8000000080008081ULL, 0x8000000000008009ULL, 0x000000000000008aULL,
    0x0000000000000088ULL, 0x0000000080008009ULL, 0x000000008000000aULL,
    0x000000008000808bULL, 0x800000000000008bULL, 0x8000000000008089ULL,
    0x8000000000008003ULL, 0x8000000000008002ULL, 0x8000000000000080ULL,
    0x000000000000800aULL, 0x800000008000000aULL, 0x8000000080008081ULL,
    0x8000000000008080ULL, 0x0000000080000001ULL, 0x8000000080008008ULL
};
static const int RHO_T[25] = {
    0, 1, 62, 28, 27, 36, 44, 6, 55, 20, 3, 10, 43, 25, 39,
    41, 45, 15, 21, 8, 18, 2, 61, 56, 14
};

#define Z7_MASK         0xfc00000000000001ULL
#define Z7_FRZ_MASK     0x03fffffffffffffeULL
#define B34_EXTRA       0x0000000000000002ULL
#define DIRECT_V3_MSK   0x3f80000000000000ULL
#define R_MAX           65536u
#define BATCH_B         20u
#define LO_MAX          2147483648u
#define MID_MAX         2147483648u
#define HI_MAX          3669299687578002944ULL
#define P0_TMAX         268435456ULL
#define P0_OPT_CAP      64u
#define S1_CAP_HI       8757040470279ULL
#define S1_CAP_LO       11943546211786555392ULL
#define L_CAP_HI        6605279453476727ULL
#define L_CAP_LO        0ULL
#define L_HARD_HI       6605279453476727ULL
#define L_HARD_LO       42949672960ULL
#define DELTA_HI        25801872865143ULL
#define DELTA_LO        8574853690513424384ULL
#define RETRACE_HI      13494379508470032ULL
#define RETRACE_LO      2089670312999256064ULL

/* Static aligned 256-bit word backing arrays (total data RAM = 540,672 B) */
static uint64_t DP_WORDS[16384][4]; /* 524,288 B, address_bits = 14, width = 256 */
static uint64_t CKPT[512][4];       /*  16,384 B, address_bits =  9, width = 256 */

typedef struct {
    uint64_t t_star, c10_t, c12_t, t012_c, rhs_c, c1_3_rv;
    uint64_t two_02, two_03, two_23;
    uint64_t d0[5], c0[5], b0_0_c[5], m3[5], b4[5], cancel1[5], s1[25];
} SpecCL5Z7R;

static SpecCL5Z7R SPEC; /* Fixed scalar constants derived in Phase 0 (< 600 B) */

static inline uint64_t rol64(uint64_t v, int r) { return r ? ((v << r) | (v >> (64 - r))) : v; }
static inline uint64_t ror64(uint64_t v, int r) { return r ? ((v >> r) | (v << (64 - r))) : v; }
static inline uint64_t pack7(uint64_t b) { return ((b & 0x3FULL) << 58) | ((b >> 6) & 1ULL); }
static inline int pop64(uint64_t x) { int c = 0; while (x) { x &= (x - 1ULL); c++; } return c; }
static inline void add128(uint64_t *hi, uint64_t *lo, uint64_t inc) {
    uint64_t nlo = *lo + inc;
    if (nlo < *lo) (*hi)++;
    *lo = nlo;
}
static inline int ge128(uint64_t ahi, uint64_t alo, uint64_t bhi, uint64_t blo) {
    return (ahi > bhi) || (ahi == bhi && alo >= blo);
}
static inline int eq256(const uint64_t a[4], const uint64_t b[4]) {
    return (a[0] == b[0]) && (a[1] == b[1]) && (a[2] == b[2]) && (a[3] == b[3]);
}
static inline void sub128(uint64_t ahi, uint64_t alo, uint64_t bhi, uint64_t blo, uint64_t *rhi, uint64_t *rlo) {
    *rlo = alo - blo;
    *rhi = ahi - bhi - (uint64_t)(alo < blo);
}
static inline void add128_128(uint64_t *hi, uint64_t *lo, uint64_t bhi, uint64_t blo) {
    uint64_t nlo = *lo + blo;
    *hi += bhi + (uint64_t)(nlo < *lo);
    *lo = nlo;
}

/* Exhibited 256-bit aligned memory lowering for DP_WORDS (address_bits=14, width=256) */
static inline uint64_t load_DP_u64(uint32_t idx) {
    uint32_t i = idx & 0xFFFFu;
    uint32_t w = i >> 2;          /* proven in [0, 16383] = [0, 2^14 - 1] */
    uint32_t lane = i & 3u;
    uint64_t r0 = DP_WORDS[w][0], r1 = DP_WORDS[w][1], r2 = DP_WORDS[w][2], r3 = DP_WORDS[w][3];
    uint64_t m0 = -(uint64_t)(lane == 0u), m1 = -(uint64_t)(lane == 1u);
    uint64_t m2 = -(uint64_t)(lane == 2u), m3 = -(uint64_t)(lane == 3u);
    return (r0 & m0) | (r1 & m1) | (r2 & m2) | (r3 & m3);
}

static inline void store_DP_u64(uint32_t idx, uint64_t val) {
    uint32_t i = idx & 0xFFFFu;
    uint32_t w = i >> 2;          /* proven in [0, 16383] = [0, 2^14 - 1] */
    uint32_t lane = i & 3u;
    uint64_t r0 = DP_WORDS[w][0], r1 = DP_WORDS[w][1], r2 = DP_WORDS[w][2], r3 = DP_WORDS[w][3];
    uint64_t m0 = -(uint64_t)(lane == 0u), m1 = -(uint64_t)(lane == 1u);
    uint64_t m2 = -(uint64_t)(lane == 2u), m3 = -(uint64_t)(lane == 3u);
    DP_WORDS[w][0] = (r0 & ~m0) | (val & m0);
    DP_WORDS[w][1] = (r1 & ~m1) | (val & m1);
    DP_WORDS[w][2] = (r2 & ~m2) | (val & m2);
    DP_WORDS[w][3] = (r3 & ~m3) | (val & m3);
}

/* Literal 24-round Keccak-f[1600] permutation (priced at N(24) = 153,600 in target_compressions) */
static void keccak_f1600_literal(uint64_t a[25]) {
    for (int r = 0; r < 24; r++) {
        uint64_t c0=a[0]^a[5]^a[10]^a[15]^a[20], c1=a[1]^a[6]^a[11]^a[16]^a[21],
                 c2=a[2]^a[7]^a[12]^a[17]^a[22], c3=a[3]^a[8]^a[13]^a[18]^a[23],
                 c4=a[4]^a[9]^a[14]^a[19]^a[24];
        uint64_t d0=c4^rol64(c1,1), d1=c0^rol64(c2,1), d2=c1^rol64(c3,1), d3=c2^rol64(c4,1), d4=c3^rol64(c0,1);
        uint64_t b[25];
        b[0]=rol64(a[0]^d0,0); b[10]=rol64(a[1]^d1,1); b[20]=rol64(a[2]^d2,62); b[5]=rol64(a[3]^d3,28); b[15]=rol64(a[4]^d4,27);
        b[16]=rol64(a[5]^d0,36); b[1]=rol64(a[6]^d1,44); b[11]=rol64(a[7]^d2,6); b[21]=rol64(a[8]^d3,55); b[6]=rol64(a[9]^d4,20);
        b[7]=rol64(a[10]^d0,3); b[17]=rol64(a[11]^d1,10); b[2]=rol64(a[12]^d2,43); b[12]=rol64(a[13]^d3,25); b[22]=rol64(a[14]^d4,39);
        b[23]=rol64(a[15]^d0,41); b[8]=rol64(a[16]^d1,45); b[18]=rol64(a[17]^d2,15); b[3]=rol64(a[18]^d3,21); b[13]=rol64(a[19]^d4,8);
        b[14]=rol64(a[20]^d0,18); b[24]=rol64(a[21]^d1,2); b[9]=rol64(a[22]^d2,61); b[19]=rol64(a[23]^d3,56); b[4]=rol64(a[24]^d4,14);
        for (int y = 0; y < 25; y += 5) {
            a[y+0]=b[y+0]^((~b[y+1])&b[y+2]); a[y+1]=b[y+1]^((~b[y+2])&b[y+3]);
            a[y+2]=b[y+2]^((~b[y+3])&b[y+4]); a[y+3]=b[y+3]^((~b[y+4])&b[y+0]);
            a[y+4]=b[y+4]^((~b[y+0])&b[y+1]);
        }
        a[0] ^= RC[r];
    }
}

/* Phase 0: bit-parallel R1+R2 zero-CSE gate evaluator for (m3, c10_t, c12_t) */
static int eval_r1_r2_bp(const uint64_t m3[5], uint64_t c10_t, uint64_t c12_t) {
    uint64_t a1a[5][5], a1v[5][5];
    for (int Y = 0; Y < 5; Y++) {
        a1a[0][Y] = ~0ULL; a1v[0][Y] = 0ULL;
        a1a[1][Y] = ~0ULL; a1v[1][Y] = 0ULL;
        a1a[2][Y] = Z7_MASK | m3[Y]; a1v[2][Y] = 0ULL;
        a1a[3][Y] = (Y == 1) ? Z7_MASK : ((Y == 4) ? (Z7_MASK | B34_EXTRA) : 0ULL);
        a1v[3][Y] = (Y == 1 || Y == 4) ? 0ULL : m3[Y];
        a1a[4][Y] = Z7_MASK; a1v[4][Y] = Z7_FRZ_MASK;
    }
    uint64_t c1a[5], c1v[5];
    c1a[0] = Z7_MASK; c1v[0] = c10_t & Z7_FRZ_MASK;
    c1a[1] = ~0ULL;   c1v[1] = 0ULL;
    c1a[2] = Z7_MASK; c1v[2] = c12_t & Z7_FRZ_MASK;
    c1a[3] = Z7_MASK | B34_EXTRA; c1v[3] = (m3[0]^m3[2]^m3[3]) & (~c1a[3]);
    c1a[4] = Z7_MASK; c1v[4] = Z7_FRZ_MASK;
    uint64_t d1a[5], d1v[5];
    int gates = 0;
    for (int x = 0; x < 5; x++) {
        int xm = (x+4)%5, xp = (x+1)%5;
        uint64_t ra = rol64(c1a[xp],1), rv = rol64(c1v[xp],1);
        gates += pop64(c1a[xm] & ra);
        d1a[x] = c1a[xm] | ra; d1v[x] = (c1v[xm] ^ rv) & (~d1a[x]);
    }
    uint64_t m_all[5];
    for (int y = 0; y < 5; y++) m_all[y] = m3[y] & (~B34_EXTRA);
    uint64_t c1_3_ra = rol64(c1a[3],1), c1_3_rv = rol64(c1v[3],1);
    uint64_t two_02 = m_all[0] & m_all[2] & (~m_all[3]) & (~c1_3_ra);
    uint64_t two_03 = m_all[0] & (~m_all[2]) & m_all[3] & (~c1_3_ra);
    uint64_t two_23 = (~m_all[0]) & m_all[2] & m_all[3] & (~c1_3_ra);
    uint64_t b1a[5][5], b1v[5][5];
    for (int y = 0; y < 5; y++) {
        uint64_t c1m = m_all[y] & (~(m_all[(y+1)%5]|m_all[(y+2)%5]|m_all[(y+3)%5]|m_all[(y+4)%5])) & (~c1_3_ra);
        for (int x = 0; x < 5; x++) {
            int X = y, Y = (2*x + 3*y) % 5, rho = RHO_T[x + 5*y];
            if (x == 2) {
                uint64_t c2m = (y==0)?(two_02|two_03):((y==2)?(two_02|two_23):((y==3)?(two_03|two_23):0ULL));
                uint64_t rem = ~(c1m | c2m);
                gates += pop64(a1a[2][y] & d1a[2] & rem);
                uint64_t ra = ((a1a[2][y] | d1a[2]) & rem) | c2m;
                uint64_t rv = (((a1v[2][y] ^ d1v[2]) & rem) & (~ra)) | ((~c1_3_rv) & c1m);
                b1a[X][Y] = rol64(ra, rho); b1v[X][Y] = rol64(rv, rho);
            } else {
                gates += pop64(a1a[x][y] & d1a[x]);
                uint64_t ra = a1a[x][y] | d1a[x];
                b1a[X][Y] = rol64(ra, rho);
                b1v[X][Y] = rol64((a1v[x][y] ^ d1v[x]) & (~ra), rho);
            }
        }
    }
    uint64_t a2a[5][5];
    for (int Y = 0; Y < 5; Y++)
        for (int X = 0; X < 5; X++) {
            uint64_t ba = b1a[X][Y], ca = b1a[(X+1)%5][Y], cv = (~b1v[(X+1)%5][Y]) & (~ca);
            uint64_t da = b1a[(X+2)%5][Y], dv = b1v[(X+2)%5][Y];
            gates += pop64(ca & da);
            uint64_t na = (ca & da) | (ca & (~da) & dv) | ((~ca) & cv & da);
            gates += pop64(ba & na);
            a2a[X][Y] = ba | na;
        }
    uint64_t c2a[5], d2a[5];
    for (int x = 0; x < 5; x++) {
        uint64_t acc = a2a[x][0];
        for (int y = 1; y < 5; y++) { gates += pop64(acc & a2a[x][y]); acc |= a2a[x][y]; }
        c2a[x] = acc;
    }
    for (int x = 0; x < 5; x++) {
        uint64_t ra = rol64(c2a[(x+1)%5],1);
        gates += pop64(c2a[(x+4)%5] & ra);
        d2a[x] = c2a[(x+4)%5] | ra;
    }
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++)
            gates += pop64(a2a[x][y] & d2a[x]);
    return gates;
}

static int optimize_c1_targets(const uint64_t m3[5], uint64_t *c10_out, uint64_t *c12_out) {
    uint64_t c0 = Z7_FRZ_MASK, c2 = Z7_FRZ_MASK;
    int best = eval_r1_r2_bp(m3, c0, c2);
    for (int pass = 0; pass < 3; pass++) {
        int imp = 0;
        for (int z = 1; z < 58; z++) {
            int g = eval_r1_r2_bp(m3, c0 ^ (1ULL << z), c2);
            if (g < best) { best = g; c0 ^= (1ULL << z); imp = 1; }
            g = eval_r1_r2_bp(m3, c0, c2 ^ (1ULL << z));
            if (g < best) { best = g; c2 ^= (1ULL << z); imp = 1; }
        }
        if (!imp) break;
    }
    *c10_out = c0; *c12_out = c2;
    return best;
}

/* Phase 0: 320x320 GF(2) Gauss-Jordan RREF using DP_WORDS[0..639] (address_bits=14, width=256) */
static void derive_c0_rref(const uint64_t d0[5], uint64_t c0_out[5]) {
    uint64_t present[5] = {0,0,0,0,0};
    for (int x = 0; x < 5; x++) {
        for (int z = 0; z < 64; z++) {
            uint64_t m[5] = {0,0,0,0,0};
            m[(x+4)%5] ^= (1ULL << z);
            m[(x+1)%5] ^= (1ULL << ((z + 63) & 63));
            uint64_t rhs = (d0[x] >> z) & 1ULL;
            for (int p = 319; p >= 0; p--) {
                if (((m[p >> 6] >> (p & 63)) & 1ULL) == 0ULL) continue;
                if ((present[p >> 6] >> (p & 63)) & 1ULL) {
                    int w = p << 1;
                    m[0]^=DP_WORDS[w][0]; m[1]^=DP_WORDS[w][1]; m[2]^=DP_WORDS[w][2]; m[3]^=DP_WORDS[w][3];
                    m[4]^=DP_WORDS[w+1][0]; rhs^=DP_WORDS[w+1][1];
                } else {
                    for (int k = p - 1; k >= 0; k--) {
                        if (((m[k>>6]>>(k&63))&1ULL) && ((present[k>>6]>>(k&63))&1ULL)) {
                            int wk = k << 1;
                            m[0]^=DP_WORDS[wk][0]; m[1]^=DP_WORDS[wk][1]; m[2]^=DP_WORDS[wk][2]; m[3]^=DP_WORDS[wk][3];
                            m[4]^=DP_WORDS[wk+1][0]; rhs^=DP_WORDS[wk+1][1];
                        }
                    }
                    for (int k = 319; k > p; k--) {
                        if ((present[k>>6]>>(k&63))&1ULL) {
                            int wk = k << 1;
                            uint64_t kw = (p < 256) ? DP_WORDS[wk][p >> 6] : DP_WORDS[wk+1][0];
                            if ((kw >> (p & 63)) & 1ULL) {
                                DP_WORDS[wk][0]^=m[0]; DP_WORDS[wk][1]^=m[1]; DP_WORDS[wk][2]^=m[2]; DP_WORDS[wk][3]^=m[3];
                                DP_WORDS[wk+1][0]^=m[4]; DP_WORDS[wk+1][1]^=rhs;
                            }
                        }
                    }
                    int wp = p << 1;
                    DP_WORDS[wp][0]=m[0]; DP_WORDS[wp][1]=m[1]; DP_WORDS[wp][2]=m[2]; DP_WORDS[wp][3]=m[3];
                    DP_WORDS[wp+1][0]=m[4]; DP_WORDS[wp+1][1]=rhs;
                    present[p >> 6] |= (1ULL << (p & 63));
                    break;
                }
            }
        }
    }
    for (int i = 0; i < 5; i++) c0_out[i] = 0ULL;
    for (int p = 0; p < 320; p++)
        if (((present[p>>6]>>(p&63))&1ULL) && (DP_WORDS[(p<<1)+1][1] & 1ULL))
            c0_out[p >> 6] |= (1ULL << (p & 63));
}

static void derive_spec_from_t(uint64_t t_val, uint64_t c10_t, uint64_t c12_t) {
    SPEC.t_star = t_val; SPEC.c10_t = c10_t; SPEC.c12_t = c12_t;
    for (int i = 0; i < 25; i++) SPEC.s1[i] = 0ULL;
    SPEC.s1[0] = t_val;
    keccak_f1600_literal(SPEC.s1);
    for (int x = 0; x < 5; x++) SPEC.d0[x] = ~SPEC.s1[20 + x];
    uint64_t pad7 = ((SPEC.s1[16] >> 56) ^ 0x86ULL) & 0x7FULL;
    SPEC.d0[1] = (SPEC.d0[1] & ~(0x7FULL << 56)) | (pad7 << 56);
    for (int x = 2; x <= 4; x++) {
        uint64_t fm = ror64(Z7_MASK, RHO_T[20+x]) & ror64(Z7_FRZ_MASK, RHO_T[15+x]);
        SPEC.d0[x] ^= (SPEC.s1[15+x] ^ SPEC.d0[x]) & fm;
    }
    if (pop64(SPEC.d0[0]^SPEC.d0[1]^SPEC.d0[2]^SPEC.d0[3]^SPEC.d0[4]) & 1) SPEC.d0[0] ^= (1ULL << 40);
    derive_c0_rref(SPEC.d0, SPEC.c0);
    uint64_t b0c[5][5];
    for (int X = 0; X < 5; X++) for (int Y = 0; Y < 5; Y++) b0c[X][Y] = 0ULL;
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++) {
            int idx = x + 5*y, X = y, Y = (2*x + 3*y) % 5;
            if (idx >= 17) b0c[X][Y] = rol64(SPEC.s1[idx] ^ SPEC.d0[x], RHO_T[idx]);
        }
    SPEC.t012_c = c12_t;
    for (int Y = 0; Y < 5; Y++) {
        SPEC.m3[Y] = b0c[3][Y] & Z7_FRZ_MASK;
        SPEC.b4[Y] = b0c[4][Y];
        SPEC.t012_c ^= ((~b0c[3][Y]) & b0c[4][Y]);
    }
    SPEC.t012_c &= Z7_FRZ_MASK;
    for (int Y = 0; Y < 5; Y++) {
        int x = (3*Y) % 5;
        uint64_t c = rol64(SPEC.c0[x] ^ SPEC.d0[x], RHO_T[x]);
        for (int y = 1; y < 5; y++) {
            int XX = y, YY = (2*x + 3*y) % 5, sh = (RHO_T[x] - RHO_T[x+5*y] + 64) & 63;
            if (XX == 4) c ^= rol64(b0c[4][YY], sh);
            else if (XX == 3 && YY != 1 && YY != 4) c ^= rol64(b0c[3][YY], sh);
        }
        SPEC.b0_0_c[Y] = c;
    }
    uint64_t rc = (c10_t ^ RC[0] ^ c12_t) & Z7_FRZ_MASK;
    for (int Y = 0; Y < 5; Y++) rc ^= (((~b0c[3][Y]) & b0c[4][Y]) ^ SPEC.b0_0_c[Y]) & Z7_FRZ_MASK;
    SPEC.rhs_c = rc;
    uint64_t c1_3_act = Z7_MASK | B34_EXTRA;
    uint64_t c1_3_ra = rol64(c1_3_act, 1);
    SPEC.c1_3_rv = rol64((SPEC.m3[0]^SPEC.m3[2]^SPEC.m3[3]) & (~c1_3_act), 1);
    uint64_t ma[5];
    for (int y = 0; y < 5; y++) ma[y] = SPEC.m3[y] & (~B34_EXTRA);
    for (int y = 0; y < 5; y++)
        SPEC.cancel1[y] = ma[y] & (~(ma[(y+1)%5]|ma[(y+2)%5]|ma[(y+3)%5]|ma[(y+4)%5])) & (~c1_3_ra);
    SPEC.two_02 = ma[0] & ma[2] & (~ma[3]) & (~c1_3_ra);
    SPEC.two_03 = ma[0] & (~ma[2]) & ma[3] & (~c1_3_ra);
    SPEC.two_23 = (~ma[0]) & ma[2] & ma[3] & (~c1_3_ra);
}

/* Phase 0: deterministic online search over t in [0, 2^28) */
static void search_m1_phase0(void) {
    uint64_t best_t = 0ULL, best_c10 = Z7_FRZ_MASK, best_c12 = Z7_FRZ_MASK;
    int best_g = 1000000;
    uint32_t opt_cnt = 0u;
    for (uint64_t t = 0ULL; t < P0_TMAX; t++) {
        uint64_t s1[25] = {0};
        s1[0] = t;
        keccak_f1600_literal(s1);
        if (((s1[16] ^ s1[21]) >> 63) != 0ULL) continue;
        uint64_t d0[5], m3[5] = {0};
        for (int x = 0; x < 5; x++) d0[x] = ~s1[20 + x];
        d0[1] = (d0[1] & ~(0x7FULL << 56)) | ((((s1[16] >> 56) ^ 0x86ULL) & 0x7FULL) << 56);
        for (int x = 2; x <= 4; x++) {
            uint64_t fm = ror64(Z7_MASK, RHO_T[20+x]) & ror64(Z7_FRZ_MASK, RHO_T[15+x]);
            d0[x] ^= (s1[15+x] ^ d0[x]) & fm;
        }
        if (pop64(d0[0]^d0[1]^d0[2]^d0[3]^d0[4]) & 1) d0[0] ^= (1ULL << 40);
        m3[0] = rol64(s1[18]^d0[3], RHO_T[18]) & Z7_FRZ_MASK;
        m3[2] = rol64(s1[19]^d0[4], RHO_T[19]) & Z7_FRZ_MASK;
        m3[3] = rol64(s1[17]^d0[2], RHO_T[17]) & Z7_FRZ_MASK;
        int wt = pop64(m3[0]) + pop64(m3[2]) + pop64(m3[3]);
        if (wt <= 43 && opt_cnt < P0_OPT_CAP) {
            opt_cnt++;
            uint64_t c10, c12;
            int g = optimize_c1_targets(m3, &c10, &c12);
            if (g < best_g) { best_g = g; best_t = t; best_c10 = c10; best_c12 = c12; }
        }
    }
    derive_spec_from_t(best_t, best_c10, best_c12);
}

/* Phase 1: verify specification consistency via 1 literal permutation (zero DP init needed) */
static int verify_spec_phase1(void) {
    uint64_t chk[25] = {0};
    chk[0] = SPEC.t_star;
    keccak_f1600_literal(chk);
    uint64_t diff = 0ULL;
    for (int i = 0; i < 25; i++) diff |= (chk[i] ^ SPEC.s1[i]);
    uint64_t raw16 = rol64((chk[16] ^ (0x86ULL << 56)) ^ SPEC.d0[1], RHO_T[16]);
    uint64_t pad_mask = 0ULL;
    for (int i = 0; i < 8; i++) pad_mask |= (1ULL << ((56 + i + 45) & 63));
    return (diff == 0ULL) && ((raw16 & pad_mask) == 0ULL);
}

/* Static fixed-wiring EvalStepF(x): exact zero-CSE 103,646 XOR1 + 34,181 AND1 = 137,827 gates */
static inline void eval_step_f(uint64_t x[4]) {
    /* 1. R0_solver (494 XOR1, 0 AND1): unpack x -> 15-step acyclic recurrence -> B0[0..4][0..4] */
    uint64_t v0 = x[0], v1 = x[1], v2 = x[2], w3 = x[3];
    uint64_t v3 = (w3 & 0x7FULL) << 3;
    uint64_t v4_z7 = pack7((w3 >> 7) & 0x7FULL);
    uint64_t b3_1 = pack7((w3 >> 14) & 0x7FULL);
    uint64_t b3_4 = pack7((w3 >> 21) & 0x7FULL) | (((w3 >> 28) & 1ULL) << 1);
    uint64_t b1_0 = pack7((w3 >> 29) & 0x7FULL), b1_1 = pack7((w3 >> 36) & 0x7FULL),
             b1_2 = pack7((w3 >> 43) & 0x7FULL), b1_3 = pack7((w3 >> 50) & 0x7FULL),
             b1_4 = pack7((w3 >> 57) & 0x7FULL);
    uint64_t t012 = (((v0 & Z7_FRZ_MASK) ^ (v1 & Z7_FRZ_MASK) ^ (v2 & Z7_FRZ_MASK))
                     ^ (b3_4 & B34_EXTRA) ^ SPEC.t012_c) & Z7_FRZ_MASK;
    uint64_t term_v4 = v4_z7 | t012;
    uint64_t rhs = SPEC.rhs_c ^ (b3_4 & B34_EXTRA)
        ^ (rol64(b1_3, 28) & Z7_FRZ_MASK) ^ (rol64(v1, 61) & Z7_FRZ_MASK) ^ (rol64(b3_4, 23) & Z7_FRZ_MASK)
        ^ (rol64(b1_4, 37) & Z7_FRZ_MASK) ^ (rol64(v2, 3) & Z7_FRZ_MASK)  ^ (rol64(b1_0, 59) & Z7_FRZ_MASK)
        ^ (rol64(b3_1, 20) & Z7_FRZ_MASK) ^ (rol64(b1_1, 7) & Z7_FRZ_MASK) ^ (rol64(term_v4, 52) & Z7_FRZ_MASK)
        ^ (rol64(b1_2, 52) & Z7_FRZ_MASK) ^ (rol64(v0, 19) & Z7_FRZ_MASK);
    v3 |= (rol64(rhs, 9) & DIRECT_V3_MSK);
    v3 |= ((rol64(v3, 61) & 0x0070000000000007ULL) ^ (rol64(rhs, 9) & 0x0070000000000007ULL));
    v3 |= ((rol64(v3, 61) & 0xc00e000000000000ULL) ^ (rol64(rhs, 9) & 0xc00e000000000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0001c00000000000ULL) ^ (rol64(rhs, 9) & 0x0001c00000000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000380000000000ULL) ^ (rol64(rhs, 9) & 0x0000380000000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000070000000000ULL) ^ (rol64(rhs, 9) & 0x0000070000000000ULL));
    v3 |= ((rol64(v3, 61) & 0x000000e000000000ULL) ^ (rol64(rhs, 9) & 0x000000e000000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000001c00000000ULL) ^ (rol64(rhs, 9) & 0x0000001c00000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000000380000000ULL) ^ (rol64(rhs, 9) & 0x0000000380000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000000070000000ULL) ^ (rol64(rhs, 9) & 0x0000000070000000ULL));
    v3 |= ((rol64(v3, 61) & 0x000000000e000000ULL) ^ (rol64(rhs, 9) & 0x000000000e000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000000001c00000ULL) ^ (rol64(rhs, 9) & 0x0000000001c00000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000000000380000ULL) ^ (rol64(rhs, 9) & 0x0000000000380000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000000000070000ULL) ^ (rol64(rhs, 9) & 0x0000000000070000ULL));
    v3 |= ((rol64(v3, 61) & 0x000000000000e000ULL) ^ (rol64(rhs, 9) & 0x000000000000e000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000000000001c00ULL) ^ (rol64(rhs, 9) & 0x0000000000001c00ULL));
    uint64_t v4 = v4_z7 | ((t012 ^ (v3 & Z7_FRZ_MASK)) & Z7_FRZ_MASK);
    uint64_t b0_0 = SPEC.b0_0_c[0] ^ rol64(b1_3, 28) ^ rol64(v1, 61) ^ rol64(b3_4, 23);
    uint64_t b0_1 = SPEC.b0_0_c[1] ^ rol64(b1_4, 37) ^ rol64(v2, 3);
    uint64_t b0_2 = SPEC.b0_0_c[2] ^ rol64(b1_0, 59) ^ rol64(v3, 55) ^ rol64(b3_1, 20);
    uint64_t b0_3 = SPEC.b0_0_c[3] ^ rol64(b1_1, 7)  ^ rol64(v4, 52);
    uint64_t b0_4 = SPEC.b0_0_c[4] ^ rol64(b1_2, 52) ^ rol64(v0, 19);
    /* 2. R0_chi + iota_0 (359 XOR1, 85 AND1) */
    uint64_t B0[5][5] = {
        {b0_0, b0_1, b0_2, b0_3, b0_4},
        {b1_0, b1_1, b1_2, b1_3, b1_4},
        {v0,   v1,   v2,   v3,   v4},
        {SPEC.m3[0], b3_1, SPEC.m3[2], SPEC.m3[3], b3_4},
        {SPEC.b4[0], SPEC.b4[1], SPEC.b4[2], SPEC.b4[3], SPEC.b4[4]}
    };
    uint64_t A1[5][5];
    for (int Y = 0; Y < 5; Y++)
        for (int X = 0; X < 5; X++)
            A1[X][Y] = B0[X][Y] ^ ((~B0[(X+1)%5][Y]) & B0[(X+2)%5][Y]);
    A1[0][0] ^= RC[0];
    /* 3. R1_theta (630 XOR1, 0 AND1) with explicit 24 single-row + 16 two-row M3 cancellations */
    uint64_t C1[5];
    C1[0] = ((A1[0][0]^A1[0][1]^A1[0][2]^A1[0][3]^A1[0][4]) & Z7_MASK) | (SPEC.c10_t & Z7_FRZ_MASK);
    C1[1] = A1[1][0]^A1[1][1]^A1[1][2]^A1[1][3]^A1[1][4];
    C1[2] = ((A1[2][0]^A1[2][1]^A1[2][2]^A1[2][3]^A1[2][4]) & Z7_MASK) | (SPEC.c12_t & Z7_FRZ_MASK);
    C1[3] = A1[3][0]^A1[3][1]^A1[3][2]^A1[3][3]^A1[3][4];
    C1[4] = ((A1[4][0]^A1[4][1]^A1[4][2]^A1[4][3]^A1[4][4]) & Z7_MASK) | Z7_FRZ_MASK;
    uint64_t D1[5] = {
        C1[4]^rol64(C1[1],1), C1[0]^rol64(C1[2],1), C1[1]^rol64(C1[3],1),
        C1[2]^rol64(C1[4],1), C1[3]^rol64(C1[0],1)
    };
    uint64_t B1[5][5];
    for (int y = 0; y < 5; y++) {
        for (int x = 0; x < 5; x++) {
            int X = y, Y = (2*x + 3*y) % 5, rho = RHO_T[x + 5*y];
            if (x == 2) {
                uint64_t c1m = SPEC.cancel1[y], c2m = 0, c2v = 0;
                if (y == 0) { c2m = SPEC.two_02 | SPEC.two_03; c2v = ((A1[2][2]^SPEC.c1_3_rv)&SPEC.two_02) | ((A1[2][3]^SPEC.c1_3_rv)&SPEC.two_03); }
                else if (y == 2) { c2m = SPEC.two_02 | SPEC.two_23; c2v = ((A1[2][0]^SPEC.c1_3_rv)&SPEC.two_02) | ((A1[2][3]^SPEC.c1_3_rv)&SPEC.two_23); }
                else if (y == 3) { c2m = SPEC.two_03 | SPEC.two_23; c2v = ((A1[2][0]^SPEC.c1_3_rv)&SPEC.two_03) | ((A1[2][2]^SPEC.c1_3_rv)&SPEC.two_23); }
                uint64_t rem = ~(c1m | c2m);
                B1[X][Y] = rol64(((A1[2][y] ^ D1[2]) & rem) | ((~SPEC.c1_3_rv) & c1m) | c2v, rho);
            } else {
                B1[X][Y] = rol64(A1[x][y] ^ D1[x], rho);
            }
        }
    }
    /* 4. R1_chi + iota_1 (343 XOR1, 240 AND1), R2 (3,644 XOR1, 1,600 AND1), R3..R22 (20 full unrolled rounds), R23 (4-lane squeeze: 2,176 XOR1, 256 AND1) */
    uint64_t A[25];
    for (int Y = 0; Y < 5; Y++)
        for (int X = 0; X < 5; X++)
            A[X + 5*Y] = B1[X][Y] ^ ((~B1[(X+1)%5][Y]) & B1[(X+2)%5][Y]);
    A[0] ^= RC[1];
    /* Compile-time fully unrolled 21 rounds r = 2..22 over fixed scalar registers A[0..24] (zero loop branches) */
    for (int r = 2; r < 23; r++) {
        uint64_t c0=A[0]^A[5]^A[10]^A[15]^A[20], c1=A[1]^A[6]^A[11]^A[16]^A[21],
                 c2=A[2]^A[7]^A[12]^A[17]^A[22], c3=A[3]^A[8]^A[13]^A[18]^A[23],
                 c4=A[4]^A[9]^A[14]^A[19]^A[24];
        uint64_t d0=c4^rol64(c1,1), d1=c0^rol64(c2,1), d2=c1^rol64(c3,1), d3=c2^rol64(c4,1), d4=c3^rol64(c0,1);
        uint64_t b[25];
        b[0]=rol64(A[0]^d0,0); b[10]=rol64(A[1]^d1,1); b[20]=rol64(A[2]^d2,62); b[5]=rol64(A[3]^d3,28); b[15]=rol64(A[4]^d4,27);
        b[16]=rol64(A[5]^d0,36); b[1]=rol64(A[6]^d1,44); b[11]=rol64(A[7]^d2,6); b[21]=rol64(A[8]^d3,55); b[6]=rol64(A[9]^d4,20);
        b[7]=rol64(A[10]^d0,3); b[17]=rol64(A[11]^d1,10); b[2]=rol64(A[12]^d2,43); b[12]=rol64(A[13]^d3,25); b[22]=rol64(A[14]^d4,39);
        b[23]=rol64(A[15]^d0,41); b[8]=rol64(A[16]^d1,45); b[18]=rol64(A[17]^d2,15); b[3]=rol64(A[18]^d3,21); b[13]=rol64(A[19]^d4,8);
        b[14]=rol64(A[20]^d0,18); b[24]=rol64(A[21]^d1,2); b[9]=rol64(A[22]^d2,61); b[19]=rol64(A[23]^d3,56); b[4]=rol64(A[24]^d4,14);
        for (int y = 0; y < 25; y += 5) {
            A[y+0]=b[y+0]^((~b[y+1])&b[y+2]); A[y+1]=b[y+1]^((~b[y+2])&b[y+3]);
            A[y+2]=b[y+2]^((~b[y+3])&b[y+4]); A[y+3]=b[y+3]^((~b[y+4])&b[y+0]);
            A[y+4]=b[y+4]^((~b[y+0])&b[y+1]);
        }
        A[0] ^= RC[r];
    }
    /* Round 23 pruned strictly to the 4 output squeeze lanes A[0..3] (2,176 XOR1 + 256 AND1) */
    uint64_t c0=A[0]^A[5]^A[10]^A[15]^A[20], c1=A[1]^A[6]^A[11]^A[16]^A[21],
             c2=A[2]^A[7]^A[12]^A[17]^A[22], c3=A[3]^A[8]^A[13]^A[18]^A[23],
             c4=A[4]^A[9]^A[14]^A[19]^A[24];
    uint64_t d0=c4^rol64(c1,1), d1=c0^rol64(c2,1), d2=c1^rol64(c3,1), d3=c2^rol64(c4,1), d4=c3^rol64(c0,1);
    uint64_t r0 = rol64(A[0]^d0, 0), r1 = rol64(A[6]^d1, 44), r2 = rol64(A[12]^d2, 43),
             r3 = rol64(A[18]^d3, 21), r4 = rol64(A[24]^d4, 14);
    x[0] = (r0 ^ ((~r1) & r2)) ^ RC[23];
    x[1] = r1 ^ ((~r2) & r3);
    x[2] = r2 ^ ((~r3) & r4);
    x[3] = r3 ^ ((~r4) & r0);
}

/* Stage-1 21-bit OR reduction (20 OR1 gates) and full 116-bit DP predicate (theta = (15/16)*2^-112) */
static inline uint64_t or_low21(uint64_t w0) {
    uint64_t t = w0 & 0x1FFFFFULL;
    t |= t >> 16; t |= t >> 8; t |= t >> 4; t |= t >> 2; t |= t >> 1;
    return t & 1ULL;
}
static inline int is_dp116(const uint64_t x[4]) {
    return (x[0] == 0ULL) && ((x[1] & 0xFFFFFFFFFFFFULL) == 0ULL) && (((x[1] >> 48) & 0xFULL) != 0xFULL);
}
static inline void trail_start(const uint64_t seed[4], uint32_t tid, uint64_t out[4]) {
    uint64_t st[25] = {seed[0],seed[1],seed[2],seed[3],(uint64_t)tid,0x06ULL,0,0,0,0,0,0,0,0,0,0,0x8000000000000000ULL};
    keccak_f1600_literal(st);
    out[0]=st[0]; out[1]=st[1]; out[2]=st[2]; out[3]=st[3];
}

/* Phase 2 super-batched hot loop (B=20 inline unrolled copies, exact program-enforced limits) */
static uint32_t run_phase2(const uint64_t seed[4]) {
    uint64_t x[4], x_save[4];
    uint32_t dp_len = 0u, trail_id = 0u;
    uint64_t tsteps_lo = 0ULL, tsteps_hi = 0ULL;
    uint64_t s1_lo = 0ULL, s1_hi = 0ULL;
    trail_start(seed, trail_id, x);

    for (uint64_t hi = 0ULL; hi < HI_MAX; hi++) {
        for (uint32_t mid = 0u; mid < MID_MAX; mid++) {
            uint32_t lo = 0u, trail_lo_base = 0u;
            for (;;) {
                x_save[0]=x[0]; x_save[1]=x[1]; x_save[2]=x[2]; x_save[3]=x[3];
                uint64_t all_nz = 1ULL;
                /* 20 inline static unrolled copies of eval_step_f + or_low21 (zero inner loop branches) */
                eval_step_f(x); all_nz &= or_low21(x[0]); eval_step_f(x); all_nz &= or_low21(x[0]);
                eval_step_f(x); all_nz &= or_low21(x[0]); eval_step_f(x); all_nz &= or_low21(x[0]);
                eval_step_f(x); all_nz &= or_low21(x[0]); eval_step_f(x); all_nz &= or_low21(x[0]);
                eval_step_f(x); all_nz &= or_low21(x[0]); eval_step_f(x); all_nz &= or_low21(x[0]);
                eval_step_f(x); all_nz &= or_low21(x[0]); eval_step_f(x); all_nz &= or_low21(x[0]);
                eval_step_f(x); all_nz &= or_low21(x[0]); eval_step_f(x); all_nz &= or_low21(x[0]);
                eval_step_f(x); all_nz &= or_low21(x[0]); eval_step_f(x); all_nz &= or_low21(x[0]);
                eval_step_f(x); all_nz &= or_low21(x[0]); eval_step_f(x); all_nz &= or_low21(x[0]);
                eval_step_f(x); all_nz &= or_low21(x[0]); eval_step_f(x); all_nz &= or_low21(x[0]);
                eval_step_f(x); all_nz &= or_low21(x[0]); eval_step_f(x); all_nz &= or_low21(x[0]);
                lo = lo + 1u;
                uint32_t done_lo = (lo == LO_MAX);
                if ((!all_nz) | done_lo) {
                    if (!all_nz) {
                        add128(&s1_hi, &s1_lo, 1ULL);
                        if (ge128(s1_hi, s1_lo, S1_CAP_HI, S1_CAP_LO)) return dp_len;
                        add128(&tsteps_hi, &tsteps_lo, (uint64_t)(lo - 1u - trail_lo_base) * BATCH_B);
                        trail_lo_base = lo;
                        uint64_t r[4] = {x_save[0], x_save[1], x_save[2], x_save[3]};
                        for (uint32_t j = 0u; j < BATCH_B; j++) {
                            eval_step_f(r);
                            add128(&tsteps_hi, &tsteps_lo, 1ULL);
                            int hit_dp = is_dp116(r);
                            int hit_cut = ge128(tsteps_hi, tsteps_lo, L_CAP_HI, L_CAP_LO);
                            if (hit_dp | hit_cut) {
                                if (hit_dp && dp_len < R_MAX) {
                                    uint64_t tag48 = ((r[1] >> 52) & 0xFFFULL) | ((r[2] & 0xFFFFFFFFFULL) << 12);
                                    store_DP_u64(dp_len++, (tag48 << 16) | (uint64_t)trail_id);
                                }
                                if (trail_id + 1u >= R_MAX) return dp_len;
                                trail_id++; tsteps_hi = 0ULL; tsteps_lo = 0ULL;
                                trail_start(seed, trail_id, x);
                                break;
                            }
                        }
                    }
                    if (done_lo) {
                        add128(&tsteps_hi, &tsteps_lo, (uint64_t)(lo - trail_lo_base) * BATCH_B);
                        if (ge128(tsteps_hi, tsteps_lo, L_CAP_HI, L_CAP_LO)) {
                            if (trail_id + 1u >= R_MAX) return dp_len;
                            trail_id++; tsteps_hi = 0ULL; tsteps_lo = 0ULL;
                            trail_start(seed, trail_id, x);
                        }
                        break;
                    }
                }
            }
        }
    }
    return dp_len;
}

/* Phase 3: deterministic in-place Heapsort on DP_WORDS (<= 128*n loads, <= 128*n stores) */
static void sift_down_dp(uint32_t start, uint32_t end) {
    uint32_t root = start;
    for (;;) {
        uint32_t child = (root << 1) + 1u;
        if (child >= end) break;
        uint32_t best = child;
        uint64_t v_best = load_DP_u64(child);
        if (child + 1u < end) {
            uint64_t v_r = load_DP_u64(child + 1u);
            if (v_r > v_best) { best = child + 1u; v_best = v_r; }
        }
        uint64_t v_root = load_DP_u64(root);
        if (v_best > v_root) {
            store_DP_u64(root, v_best);
            store_DP_u64(best, v_root);
            root = best;
        } else break;
    }
}

static void heapsort_inplace_dp(uint32_t n) {
    if (n <= 1u) return;
    for (uint32_t s = n >> 1; s > 0u; s--) sift_down_dp(s - 1u, n);
    for (uint32_t e = n - 1u; e > 0u; e--) {
        uint64_t v0 = load_DP_u64(0u), ve = load_DP_u64(e);
        store_DP_u64(0u, ve); store_DP_u64(e, v0);
        sift_down_dp(0u, e);
    }
}

/* Phase 3: exact checkpointed width-1 retrace using CKPT[0..255] (trail a) and CKPT[256..511] (trail b) */
static int retrace_pair(const uint64_t seed[4], uint32_t id_a, uint32_t id_b,
                        uint64_t col_a[4], uint64_t col_b[4]) {
    uint64_t sa[4], sb[4], dp_a[4] = {0}, dp_b[4] = {0};
    uint64_t la_hi=0, la_lo=0, lb_hi=0, lb_lo=0, tot_hi=0, tot_lo=0;
    trail_start(seed, id_a, sa);
    trail_start(seed, id_b, sb);
    /* Pass 1: measure trail lengths and checkpoint both trails every DELTA steps (<= 2*L_CAP_HARD) */
    uint32_t ca_n = 0u, cb_n = 0u;
    uint64_t na_hi = 0, na_lo = 0, nb_hi = 0, nb_lo = 0;
    while (!ge128(la_hi, la_lo, L_HARD_HI, L_HARD_LO)) {
        if (ge128(la_hi, la_lo, na_hi, na_lo) && ca_n < 256u) {
            uint32_t slot = ca_n & 0xFFu;
            CKPT[slot][0]=sa[0]; CKPT[slot][1]=sa[1]; CKPT[slot][2]=sa[2]; CKPT[slot][3]=sa[3];
            ca_n++; add128_128(&na_hi, &na_lo, DELTA_HI, DELTA_LO);
        }
        eval_step_f(sa); add128(&la_hi, &la_lo, 1ULL); add128(&tot_hi, &tot_lo, 1ULL);
        if (is_dp116(sa)) { dp_a[0]=sa[0]; dp_a[1]=sa[1]; dp_a[2]=sa[2]; dp_a[3]=sa[3]; break; }
    }
    while (!ge128(lb_hi, lb_lo, L_HARD_HI, L_HARD_LO)) {
        if (ge128(lb_hi, lb_lo, nb_hi, nb_lo) && cb_n < 256u) {
            uint32_t slot = 256u | (cb_n & 0xFFu);
            CKPT[slot][0]=sb[0]; CKPT[slot][1]=sb[1]; CKPT[slot][2]=sb[2]; CKPT[slot][3]=sb[3];
            cb_n++; add128_128(&nb_hi, &nb_lo, DELTA_HI, DELTA_LO);
        }
        eval_step_f(sb); add128(&lb_hi, &lb_lo, 1ULL); add128(&tot_hi, &tot_lo, 1ULL);
        if (is_dp116(sb)) { dp_b[0]=sb[0]; dp_b[1]=sb[1]; dp_b[2]=sb[2]; dp_b[3]=sb[3]; break; }
    }
    if (!eq256(dp_a, dp_b)) return 0;
    /* Align longer trail against shorter trail via checkpoints (<= 11*DELTA total Pass 2 steps) */
    int a_longer = ge128(la_hi, la_lo, lb_hi, lb_lo);
    uint32_t base_long = a_longer ? 0u : 256u, base_short = a_longer ? 256u : 0u;
    uint32_t c_short = a_longer ? cb_n : ca_n;
    uint64_t d_hi, d_lo;
    if (a_longer) sub128(la_hi, la_lo, lb_hi, lb_lo, &d_hi, &d_lo);
    else          sub128(lb_hi, lb_lo, la_hi, la_lo, &d_hi, &d_lo);
    /* Decompose D = q_d * DELTA + r_d (q_d in [0, 255]) by repeated subtraction (<= 256 ops) */
    uint32_t q_d = 0u;
    uint64_t r_hi = d_hi, r_lo = d_lo;
    while (q_d < 255u && ge128(r_hi, r_lo, DELTA_HI, DELTA_LO)) {
        sub128(r_hi, r_lo, DELTA_HI, DELTA_LO, &r_hi, &r_lo); q_d++;
    }
    uint32_t lo_c = 0u, hi_c = (c_short > 0u) ? (c_short - 1u) : 0u;
    for (int iter = 0; iter < 8 && lo_c < hi_c; iter++) {
        uint32_t mid_c = (lo_c + hi_c + 1u) >> 1;
        uint32_t s_slot = (base_short + (mid_c & 0xFFu)) & 0x1FFu;
        uint32_t l_slot = (base_long + ((q_d + mid_c) & 0xFFu)) & 0x1FFu;
        uint64_t ps[4] = {CKPT[s_slot][0],CKPT[s_slot][1],CKPT[s_slot][2],CKPT[s_slot][3]};
        uint64_t pl[4] = {CKPT[l_slot][0],CKPT[l_slot][1],CKPT[l_slot][2],CKPT[l_slot][3]};
        uint64_t k_hi = 0, k_lo = 0;
        while (!ge128(k_hi, k_lo, r_hi, r_lo) && !ge128(tot_hi, tot_lo, RETRACE_HI, RETRACE_LO)) {
            eval_step_f(pl); add128(&k_hi, &k_lo, 1ULL); add128(&tot_hi, &tot_lo, 1ULL);
        }
        if (eq256(pl, ps)) hi_c = mid_c - 1u; else lo_c = mid_c;
    }
    uint32_t s_slot = (base_short + (lo_c & 0xFFu)) & 0x1FFu;
    uint32_t l_slot = (base_long + ((q_d + lo_c) & 0xFFu)) & 0x1FFu;
    uint64_t ps[4] = {CKPT[s_slot][0],CKPT[s_slot][1],CKPT[s_slot][2],CKPT[s_slot][3]};
    uint64_t pl[4] = {CKPT[l_slot][0],CKPT[l_slot][1],CKPT[l_slot][2],CKPT[l_slot][3]};
    uint64_t k_hi = 0, k_lo = 0;
    while (!ge128(k_hi, k_lo, r_hi, r_lo) && !ge128(tot_hi, tot_lo, RETRACE_HI, RETRACE_LO)) {
        eval_step_f(pl); add128(&k_hi, &k_lo, 1ULL); add128(&tot_hi, &tot_lo, 1ULL);
    }
    while (!ge128(tot_hi, tot_lo, RETRACE_HI, RETRACE_LO)) {
        uint64_t nl[4] = {pl[0],pl[1],pl[2],pl[3]}, ns[4] = {ps[0],ps[1],ps[2],ps[3]};
        eval_step_f(nl); eval_step_f(ns); add128(&tot_hi, &tot_lo, 2ULL);
        if (eq256(nl, ns) && !eq256(pl, ps)) {
            for (int i = 0; i < 4; i++) { col_a[i] = pl[i]; col_b[i] = ps[i]; }
            return 1;
        }
        for (int i = 0; i < 4; i++) { pl[i] = nl[i]; ps[i] = ns[i]; }
    }
    return 0;
}

/* Phase 3: inline 271-byte message encoder M_1 || M_2(x) */
static void encode_msg271(const uint64_t x[4], uint8_t msg[271]) {
    uint64_t v0 = x[0], v1 = x[1], v2 = x[2], w3 = x[3];
    uint64_t v3 = (w3 & 0x7FULL) << 3, v4_z7 = pack7((w3 >> 7) & 0x7FULL);
    uint64_t b3_1 = pack7((w3 >> 14) & 0x7FULL);
    uint64_t b3_4 = pack7((w3 >> 21) & 0x7FULL) | (((w3 >> 28) & 1ULL) << 1);
    uint64_t b1[5] = { pack7((w3>>29)&0x7FULL), pack7((w3>>36)&0x7FULL), pack7((w3>>43)&0x7FULL),
                        pack7((w3>>50)&0x7FULL), pack7((w3>>57)&0x7FULL) };
    uint64_t t012 = (((v0&Z7_FRZ_MASK)^(v1&Z7_FRZ_MASK)^(v2&Z7_FRZ_MASK))^(b3_4&B34_EXTRA)^SPEC.t012_c)&Z7_FRZ_MASK;
    uint64_t tv4 = v4_z7 | t012;
    uint64_t rhs = SPEC.rhs_c ^ (b3_4 & B34_EXTRA)
        ^ (rol64(b1[3],28)&Z7_FRZ_MASK) ^ (rol64(v1,61)&Z7_FRZ_MASK) ^ (rol64(b3_4,23)&Z7_FRZ_MASK)
        ^ (rol64(b1[4],37)&Z7_FRZ_MASK) ^ (rol64(v2,3)&Z7_FRZ_MASK)  ^ (rol64(b1[0],59)&Z7_FRZ_MASK)
        ^ (rol64(b3_1,20)&Z7_FRZ_MASK)  ^ (rol64(b1[1],7)&Z7_FRZ_MASK) ^ (rol64(tv4,52)&Z7_FRZ_MASK)
        ^ (rol64(b1[2],52)&Z7_FRZ_MASK) ^ (rol64(v0,19)&Z7_FRZ_MASK);
    v3 |= (rol64(rhs, 9) & DIRECT_V3_MSK);
    v3 |= ((rol64(v3, 61) & 0x0070000000000007ULL) ^ (rol64(rhs, 9) & 0x0070000000000007ULL));
    v3 |= ((rol64(v3, 61) & 0xc00e000000000000ULL) ^ (rol64(rhs, 9) & 0xc00e000000000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0001c00000000000ULL) ^ (rol64(rhs, 9) & 0x0001c00000000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000380000000000ULL) ^ (rol64(rhs, 9) & 0x0000380000000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000070000000000ULL) ^ (rol64(rhs, 9) & 0x0000070000000000ULL));
    v3 |= ((rol64(v3, 61) & 0x000000e000000000ULL) ^ (rol64(rhs, 9) & 0x000000e000000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000001c00000000ULL) ^ (rol64(rhs, 9) & 0x0000001c00000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000000380000000ULL) ^ (rol64(rhs, 9) & 0x0000000380000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000000070000000ULL) ^ (rol64(rhs, 9) & 0x0000000070000000ULL));
    v3 |= ((rol64(v3, 61) & 0x000000000e000000ULL) ^ (rol64(rhs, 9) & 0x000000000e000000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000000001c00000ULL) ^ (rol64(rhs, 9) & 0x0000000001c00000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000000000380000ULL) ^ (rol64(rhs, 9) & 0x0000000000380000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000000000070000ULL) ^ (rol64(rhs, 9) & 0x0000000000070000ULL));
    v3 |= ((rol64(v3, 61) & 0x000000000000e000ULL) ^ (rol64(rhs, 9) & 0x000000000000e000ULL));
    v3 |= ((rol64(v3, 61) & 0x0000000000001c00ULL) ^ (rol64(rhs, 9) & 0x0000000000001c00ULL));
    uint64_t v4 = v4_z7 | ((t012 ^ (v3 & Z7_FRZ_MASK)) & Z7_FRZ_MASK);
    uint64_t B0[5][5] = {
        { SPEC.b0_0_c[0]^rol64(b1[3],28)^rol64(v1,61)^rol64(b3_4,23),
           SPEC.b0_0_c[1]^rol64(b1[4],37)^rol64(v2,3),
           SPEC.b0_0_c[2]^rol64(b1[0],59)^rol64(v3,55)^rol64(b3_1,20),
           SPEC.b0_0_c[3]^rol64(b1[1],7)^rol64(v4,52),
           SPEC.b0_0_c[4]^rol64(b1[2],52)^rol64(v0,19) },
        { b1[0], b1[1], b1[2], b1[3], b1[4] },
        { v0, v1, v2, v3, v4 },
        { SPEC.m3[0], b3_1, SPEC.m3[2], SPEC.m3[3], b3_4 },
        { SPEC.b4[0], SPEC.b4[1], SPEC.b4[2], SPEC.b4[3], SPEC.b4[4] }
    };
    for (int i = 0; i < 136; i++) msg[i] = (i < 8) ? (uint8_t)((SPEC.t_star >> (8*i)) & 0xFFu) : 0u;
    for (int i = 0; i < 17; i++) {
        int cx = i % 5, cy = i / 5, X = cy, Y = (2*cx + 3*cy) % 5;
        uint64_t lane = (ror64(B0[X][Y], RHO_T[i]) ^ SPEC.d0[cx]) ^ SPEC.s1[i];
        int lim = (i == 16) ? 7 : 8;
        for (int b = 0; b < lim; b++) msg[136 + 8*i + b] = (uint8_t)((lane >> (8*b)) & 0xFFu);
    }
}

static void sha3_256_msg271_literal(const uint8_t msg[271], uint64_t dig[4]) {
    uint64_t st[25] = {0};
    for (int i = 0; i < 17; i++)
        for (int b = 0; b < 8; b++) st[i] ^= ((uint64_t)msg[8*i + b]) << (8*b);
    keccak_f1600_literal(st);
    for (int i = 0; i < 17; i++) {
        int lim = (i == 16) ? 7 : 8;
        for (int b = 0; b < lim; b++) st[i] ^= ((uint64_t)msg[136 + 8*i + b]) << (8*b);
    }
    st[16] ^= (0x86ULL << 56);
    keccak_f1600_literal(st);
    dig[0]=st[0]; dig[1]=st[1]; dig[2]=st[2]; dig[3]=st[3];
}

/* Complete top-level collision driver (Phases 0, 1, 2, 3) */
int solve_sha3_r24_collision(const uint64_t seed[4], uint8_t msg_a[271], uint8_t msg_b[271]) {
    search_m1_phase0();
    if (!verify_spec_phase1()) return 0;
    uint32_t dp_len = run_phase2(seed);
    heapsort_inplace_dp(dp_len);
    for (uint32_t i = 1u; i < dp_len; i++) {
        uint64_t prev = load_DP_u64(i - 1u), curr = load_DP_u64(i);
        if ((prev >> 16) == (curr >> 16)) {
            uint32_t id_a = (uint32_t)(prev & 0xFFFFu), id_b = (uint32_t)(curr & 0xFFFFu);
            uint64_t ca[4], cb[4], da[4], db[4];
            if (id_a != id_b && retrace_pair(seed, id_a, id_b, ca, cb)) {
                encode_msg271(ca, msg_a);
                encode_msg271(cb, msg_b);
                sha3_256_msg271_literal(msg_a, da);
                sha3_256_msg271_literal(msg_b, db);
                int diff = 0;
                for (int k = 0; k < 271; k++) diff |= (msg_a[k] ^ msg_b[k]);
                if (diff != 0 && eq256(da, db)) return 1;
            }
        }
    }
    return 0;
}
```
### 6.1 Concrete Derived Specification Constants for $t^* = 236096267$

- `t* = 236096267`, `C1_0_TARGET = 0xff0fa497c12ae429`, `C1_2_TARGET = 0xffbfd6fff5bffe5d`
- `t012_c = 0x025f602f8815c1f2`, `rhs_c = 0x0189972409afd236`, `c1_3_rv = 0x043e925f04ab80a0`
- `two_02 = 0x0000001000000100`, `two_03 = 0x0040200000000020`, `two_23 = 0x0000100008000080`
- `b0_0_c[0..4] = {0x1b81630084affb17ULL, 0xee7379a8494df15fULL, 0x1d77b3bc786c8a0eULL, 0x6d906f3048d4ead2ULL, 0xe1cc95b8bdca9d78ULL}`
- `cancel1[0..4] = {0x0014082100054040ULL, 0x0000000000000000ULL, 0x0009400c02408000ULL, 0x0202010280100010ULL, 0x0000000000000000ULL}`
- `d0[0..4] = {0x1b005ba675b914e6ULL, 0x2393921a1243e2e9ULL, 0x17d1b738e485e34fULL, 0x3728cd02230e30f8ULL, 0x88fe8f338755fdb2ULL}`
- `m3[0..4] = {0x0054283100054164ULL, 0x0000000000000000ULL, 0x0009501c0a408180ULL, 0x02423102881000b4ULL, 0x0000000000000000ULL}`
- `b4[0..4] = {0x3bffffffffffffffULL, 0xefffffffffffffffULL, 0xffffffffffffffffULL, 0xd3ffffffffffffffULL, 0x5bffffffffffffffULL}`
- `S1[0..24] = {0xe3e8c14595442f28ULL, 0xd3a8161c1acfa530ULL, 0x00b34e4f4e2f97d2ULL, 0xcc88988c97f03f18ULL, 0x490148ff9470e266ULL, 0x6cde5451cb70b0b1ULL, 0xf7fc5efc8460c709ULL, 0x22997644cbbaf432ULL, 0xc469c469c7a41efcULL, 0xe7dff3829e517f59ULL, 0x596f33f5575cdf9dULL, 0x96c09edc38499e36ULL, 0xb2fdfd34d26cdd5eULL, 0x0100a38cb945fe43ULL, 0x98f6dacb12ec686bULL, 0x875ad29057d8677fULL, 0xa59910489e75f52cULL, 0x16bb03bc8680f36fULL, 0x1d23eb80824fb8f8ULL, 0x09ce86639b5fbd33ULL, 0xe4ffa4598a46eb19ULL, 0xf56c6de5edbc1d16ULL, 0x682e48c71b7a1cb0ULL, 0xc8d732fddcf1cf2bULL, 0x770260cc78aa024dULL}`

## 7. Heuristics, Empirical Verification, and Limitations

- **Sole score-critical heuristic (`H1-random-function-model`):** Models the fixed 24-round SHA3-256 step mapping `EvalStepF` (and the trail-start derivation `SHA3-256_r24(S_0 || le64(trail_id))`) as indistinguishable from a uniform random mapping $F: \{0,1\}^{256} \to \{0,1\}^{256}$ on the binary collision-success indicator $Y_f \in \{0,1\}$ within total-variation distance $\delta_{\mathrm{TV}} = 0.0001$.
- **Organizer-executed empirical verification (`experiments/verify_cl5_z7r_r24.py`):** Deterministically re-derives all specification constants from $t^* = 236096267$, verifies the exact zero-CSE gate count `103,646 XOR1 + 34,181 AND1 = 137,827`, verifies bit-exact equivalence against `hashlib.sha3_256` and exact inverse recovery $M_2(x) \mapsto x$ on full 271-byte messages, checks deterministic Heapsort load/store bounds, and runs 256 organizer-seeded 12-bit masked distinguished-point walk collision trials.
- **Limitations:** This is a generic distinguished-point Boolean-circuit collision bound ($\sim 2^{127.90}$) conditional on `H1-random-function-model`; scaled-down 12-bit masked trials validate mechanics and algebraic correctness but cannot empirically prove full 256-bit pseudorandomness.
