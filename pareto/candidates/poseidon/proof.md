# Full-Round (`r = 56`) Orchard Poseidon Ordinary Collision: Singer `(31, 6, 1)` + `C = 1` Lossless + Method A + Compiled 4-Byte VM (`time_log2 = 126.20472`, `memory_log2_bytes = 20.0`)

## 1. Target, Policy, and Summary Result

This clean-room submission targets `poseidon-orchard-r56-prefix-v1`: the deployed full 64-round `halo2_poseidon 0.2.0` `P128Pow5T3` `ConstantLength<2>` sponge permutation over the Pallas base field `F_p`,

- `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (`2^254 + 45560315531419706090280762371685220353`),
- canonical 64-byte inputs `(nk, rho) in [0, p)^2`, fixed capacity `s_2 = 2^65`,
- full rounds `0..3`, partial rounds `4..59` (`r = 56`, maximum admitted round count), full rounds `60..63`, full 255-bit canonical lane-0 digest (no feed-forward),
- policy `orchard-field-ram-v2` (`C(56) = 216 + 21 * 56 = 1392`), scoring `hashsmash-orchard-tm-v1` (`timeLog2 + max(0, memoryLog2Bytes - 20)`, `1 MiB = 1,048,576`-byte floor).

| Metric | Certified Value |
| --- | ---: |
| `rounds` | `56` |
| `total_ops` (incl. `PREP = 2^50`) | `136472109837861108592303986676899799124537` |
| `total_ops / C(56)` | `9.804031e+37` |
| Exact `log2(total_ops / 1392)` | `126.20471454` |
| Conservative `log2(total_ops_rp / 1392)` (if `R_post/31` hit `h3w`) | `126.20471745` |
| Claimed upper bound `time_log2` | **`126.20472`** |
| Resident memory (`code + data + table`, 32 B aligned) | **`1047904` B** (`<= 1,048,576` B, **`672` B real spare**) |
| `memory_log2_bytes` / `normalizedTimeMemoryLog2` | **`20.0` / `126.20472`** |
| `preprocessing_log2` / `nonuniform_advice_log2_bytes` | **`50` / `0`** (`2^50` ops inside `total_ops`) |
| Certified `success_probability` | **`0.390001`** (proved **`>= 0.390001060000`**; margin `+1.066683e-6` over `0.39`, `+6.668257e-8` over `0.390001`) |
| Live `r = 56` comparator `83986b49` | `126.20525508` (`126.20526` displayed) |
| Improvement vs `83986b49` | **`-0.00054054` bits** (`-0.00054` displayed) |

No full-scale `r = 56` collision has been executed or found; `certificates/manifest.json` is empty. `baseline_improved = "poseidon-orchard-r56-nominal-v2"` names the organizer's nominal 127-bit security reference.

## 2. Why `v4` Uses Pure 2-State Markov Method A + Explicit `x0_save` Sentinel + 32-Bit VM

Compared against `83986b49` (`C = 5`, `51`-bit tags, `67,435` DPs, `K_mgf = 53.60`), this clean-room design combines:

1. **`806`-op step map (`477 FMUL + 329 FADD`, `324` distinct non-trivial constants)** on the BBLP 2-round bypass line with Grassi Appendix B sparse partial rounds and global input scaling `c_opt` (`r63_m2 = 1`).
2. **Singer `(31, 6, 1)` `2 x 3`-way AND DP filter** (`S = {0, 1, 3, 8, 12, 18} mod 31`, `31 * 806 + 8 + 2 = 24,996` ops per 31-step block, `+10/31 = 0.32258` ops/step overhead; zero false negatives for `DELTA < 2^145`).
3. **`C = 1` lossless 34-byte table (`MCAP = 27056`, `919,904` B) + 1-word `x0_save` sentinel (`32` B):** zero tags, zero checkpoints, zero `Step 3.1`, zero `e_tag`, and explicit `s = 0` fallback closing the DP-free-tail (`mu > 0`) edge case (`e_notail = 3.331778e-8`).
4. **Simple Method A backward scan (`K_mgf = 11.956225`):** zero windowed `Phase 1`, zero `R_buf`, zero `I_q` symmetry assumptions. Every inequality reduces to an elementary **2-state Markov chain** verified in pure-integer Q256 across **all `930` `(d, mu_mod)` pairs** (plus explicit pure-Q256 domination certificate `mgf_31_q < mgf_q` for `31 | L` non-DP-free cycles).
5. **Fixed 32-bit (4-byte) register VM (`26,976` instrs = `107,904` B, `mod 32 == 0`, `672` B real post-alignment spare):** Appendix A sums `INSTR_COUNTS` (`26,976` total) and verifies ISA field widths (`30 <= 32`, `32 <= 32`, `579 <= 1024`, `26,976 < 65,536`); `experiments/exp_r56_v4_step.py` explicitly binary-encodes and round-trip decodes **`809 / 809` assembled words (`3.00%` of `26,976`: the `806`-op `stsub0` template + `RET` + `2`-insn `CALL/HALT` harness)** and executes `stsub0` at `807` instrs (`806` field ops + `RET`). Recovery loops run at **`810.0` ops/eval** (`w_test_loop`) and **`811.0` ops/eval** (`lsl_body`, saving `(prev_r0, prev_r1)` before exiting at `mu`, billed honestly as `4 * r_s32 + 5 * r_s33`), and `h3w_stubs_x2` is **`12` instrs each** (billed honestly as `12 * (h3_cap + 1)`).

## 3. Clean-Room 806-Op Step Map (`477 FMUL + 329 FADD`, `324` Distinct Constants)

Restrict `(nk, rho)` to the BBLP 2-round bypass line `L(W)` (`s_2 = 2^65`, `C_0 = (2^65 + RC[0][2])^5`, 2x2 solve for `(U_0, V_0)`, nullspace `(d_u, d_v) = (B_0[0], -A_0[0])`, `W = tau^5`). Because `gcd(5, p - 1) = 1`, `W' -> (nk, rho)` via `INV5 = 5^{-1} mod (p - 1)` is strictly injective. Push lanes 1-2 of `RC[4..59]` into `RC[60]`, factor `M_curr = M_hat * M_sparse` backwards (`k = 55..0`, `56 * 12 = 672` ops), apply diagonal scaling `cc = (0, 0, 2)` across all 5 full-round matrices, and solve `c_opt^{5^62 - 5^6} = r_1` (`gcd = 96`) to set `o_2 = 1` (`r63_m2 = 1`), shifting `W'` to kill round-2 lane-0 offset.

- Round 2: `15 FMUL + 8 FADD = 23` ops (`8` consts); Round 3: `15 FMUL + 9 FADD = 24` ops (`9` consts);
- Partial rounds `0..55`: `56 * (7 FMUL + 5 FADD) = 672` ops (`280` consts);
- Full rounds `60..62`: `3 * (15 FMUL + 9 FADD) = 72` ops (`27` consts);
- Final round `63` (row 0, `o_0 = o_2 = 1`): `10 FMUL + 5 FADD = 15` ops (`4` consts).
- Total: **`477 FMUL + 329 FADD = 806` ops**, `324` distinct non-trivial field constants (SHA-256 `57272c6e05a9292a83e23b78dffa59333bc14de95ed844352e70ceb65c9a3dd1`).
- Satisfies `eval_806(W') * OUTSCALE == digest(msg(W'), 56) (mod p)` identically for all `W' in F_p` (`OUTSCALE != 0`).

## 4. Fixed 32-Bit (4-Byte) ISA, Exact Memory Budget, and 34-Byte Lossless Packing

Every instruction is a fixed 32-bit (`4`-byte) word supporting `30 <= 32` opcodes (`5b`), `32` working registers (`5b`), `579 <= 1024` ROM slots (`10b`), and signed `17`-bit branch/immediate offsets (`[-65536, 65535]`, covering all `26,976` instructions):

- **Format A (3-reg ALU / field / memory):** `[op:5 | rd:5 | rs1:5 | rs2:5 | imm12:12]` (`FMUL_R`, `FADD_R`, `FSUB_R`, `AND_R`, `OR_R`, `SHL_R`, `SHR_R`, `ADD_R`, `SUB_R`, `MOV`, `LD_R`, `LD_RR`, `ST_R`, `CMPLT`, `CMPEQ`).
- **Format B (constant-indexed field / load / mask):** `[op:5 | rd:5 | rs1:5 | cidx:10 | rsv:7]` (`FMUL_C`, `FADD_C`, `AND_C`, `LD_C`).
- **Format C (immediate / branch / call):** `[op:5 | rd:5 | rs1:5 | imm17:17]` (`HALT`, `ABORT`, `SHL_I`, `SHR_I`, `ADDI`, `SUBI`, `JZ`, `JNZ`, `JMP`, `CALL`, `RET`).

Under `orchard-field-ram-v2` (matching `83986b49`, `69ebf19c`, `027d1f71`), each constant-indexed field op (ROM included in resident memory) and each 256-bit word/branch op costs `1` primitive unit.

### 4.1 Code Segment (`26976` instructions = `107904` B, `mod 32 == 0`)

| Routine | Instructions | Bytes (`4 B/instr`) |
| --- | ---: | ---: |
| `init_and_sample_x0` | `10` | `40` |
| `walk_31_field_ops` | `24986` | `99944` |
| `walk_31_filter_2x3and` | `8` | `32` |
| `walk_31_loop_ctrl` | `3` | `12` |
| `h3w_stubs_x2` | `24` | `96` |
| `dp_hit_handler` | `91` | `364` |
| `method_a_scan` | `92` | `368` |
| `stsub0_inplace_r0` | `807` | `3228` |
| `stsub1_inplace_r1` | `807` | `3228` |
| `step33_lockstep` | `19` | `76` |
| `w_to_msg_inv5_loop` | `36` | `144` |
| `ref_digest_verify` | `88` | `352` |
| `halt_and_abort_stubs` | `1` | `4` |
| `alignment_reserve_code` | `4` | `16` |
| **Total Code** | **`26976`** | **`107904`** |

### 4.2 Data, Constants, Registers, and Stack (`628` words = `20096` B, `mod 32 == 0`)

| Segment | 256-bit Words | Bytes (`32 B/word`) |
| --- | ---: | ---: |
| `step_consts_rom` | `324` | `10368` |
| `helper_consts_rom` | `54` | `1728` |
| `ref_poseidon_rc_mds_rom` (`RC[0..63]` + `MDS`) | `201` | `6432` |
| `working_registers` (`R0..R31`) | `32` | `1024` |
| `scratch_and_stack` (call depth `<= 3`) | `16` | `512` |
| `x0_save` (virtual sentinel `s = 0` for DP-free tail `mu > 0`) | `1` | `32` |
| **Total Data/ROM/Regs** | **`628`** | **`20096`** |

### 4.3 Lossless 34-Byte DP Table (`MCAP = 27056`, `919904` B, `mod 32 == 0`)

- `DELTA = 23096479653654245112181334938332474416570416` (`145` bits exact).
- `B = 169248673719898635864481862923285092511`, `B_blocks = ceil(B / 31) = 5459634636125762447241350416880164275` (`123` bits; `31 * B_blocks` is `127` bits).
- `VAL_LO[0..27055]` (`27,056` words = `865,792` B): `x_i | ((step_i & (2^111 - 1)) << 145)` (`145 + 111 = 256` bits).
- `IDX_HI[0..1690]` (`1,691` words = `54,112` B): sixteen `16`-bit high slices `step_i >> 111` per word.
- Appended in strictly increasing `step_i` order (sorted for free). Linear scan loop is `8` instructions/entry (charged conservatively at `25 * MCAP + 120` per DP).
- **Total resident memory:** `107904 + 20096 + 919904 = 1047904` B `<= 1,048,576` B (**`672` B real post-alignment spare**, `21` 256-bit words, `memory_log2_bytes = 20.0`).

## 5. Heuristic Modeling Assumption (`H-WALK-UNIF`)

All probabilistic bounds apply the single standard random-mapping heuristic **`H-WALK-UNIF`**:

- The deterministic map `W' -> eval_806(W')` over `F_p` (`p = 2^254 + 45560315531419706090280762371685220353`) induced by full `r = 56` Orchard Poseidon along the injective BBLP bypass line `L(W')` is modeled as a uniform random function `f: F_p -> F_p` for birthday rho-walk `(mu, L)` and distinctness survival, DP indicators `1[f(x) < DELTA]` sampled without replacement (`D_CAP = 1,000,000`), and the 3-way AND filter hit rate `p_3^+ <= (7/8)^109 + 3*(p - 2^254)/p = 4.773949e-7`.
- Conditional on `H-WALK-UNIF`, every inequality in Sections 6-7 is proved unconditionally via pure-integer Q256 outward rounding and 100-digit `Decimal` arithmetic. Doubling `p_3^+` shifts `time_log2` by only **`+0.00000000066` bits** (`+6.61e-10` bits).
- **Empirical scope:** Full `2^126`-step behavior is unexecutable. `experiments/exp_r56_v4_step.py` checks 806-op parity, round-trip encodes/decodes **`809 / 809` assembled words (`3.00%` of `26,976`)**, executes `stsub0` (`807` ops) on `t_idx == 0`, runs `256` seeded 4-bit low-nibble Orchard pairs, and runs `31` toy Method A `batch+j_u` recovery tests across all four edge-case modes. `experiments/exp_r56_v4_q256.py` replays the pure-integer Q256 2-state Markov Method A bound across all `930` `(d, mu_mod)` pairs plus `256` seeded 4-bit low-nibble Orchard pairs.

## 6. Singer `(31, 6, 1)` Filter, Method A Scan, and Pure-Q256 2-State Markov Proof

### 6.1 Walk Loop and Filter

Let `S = {0, 1, 3, 8, 12, 18} mod 31`. Each unrolled block executes `31` steps (`24,986` field ops), testing offsets `{0, 1, 3}` and `{8, 12, 18}` via two 3-way bitwise AND masks (`2 * 4 = 8` ops) plus `2` loop-control ops = **`24,996` ops/31 steps** (`+10/31 = 0.32258` ops/step, zero false negatives since `DELTA < 2^145`). Each `h3w_k` stub executes `12` instructions (charged in full at **`12 * (h3_cap + 1)`**).

### 6.2 Method A Exact Backward Two-Pointer Scan (`batch + j_u` In-Passing Check + `x0_save`)

`init_and_sample_x0` stores the starting iterate `x_0` into `x0_save` (`1` word = `32` B). On repeat match `t_2` matching stored `t_1` (`i_t1` in `0..m-1`, `L_rec = t_2 - t_1 = q * L`):

1. Initialize `iu = i_t1 - 1`, `iv = m - 1`, `ne_flag = 0` (if `i_t1 == 0`, enter `ma_sentinel_x0` using `(t = 0, x = x0_save)`).
2. While `iu >= 0`: decrement `iv` until `t[iv] <= t[iu] + L_rec` (`v = t[iv]`). Find smallest `j_u in [0..iu]` with `t[j_u] + L_rec >= v` (`batch_low_iu = j_u`).
3. Set `R0 = x[iv]`, `s_cur = v`, and walk `j_u` upward through `iu`: for `ctr = (t[j_u] + L_rec) - s_cur > 0`, pre-check `R_REM >= ctr` and `r32_rem >= ctr`, subtract `ctr` from both, and execute `w_test_loop` (`CALL stsub0 (808) + SUBI (1) + JNZ (1) =` **`810.0` ops/eval exact**, `806` pre-paid in `R_REM`, **`4` excess** in `rec_ops`). On exit compare `R0 == x[j_u]`; if `NE`, save `(R30, R31) = (x[j_u], R0)` and set `ne_flag = 1`.
4. After `j_u == iu`, if `ne_flag == 1`, exit with the **largest** `NE` pair in the batch `(R30, R31)` and run `Step 3.3` lockstep (`R_REM >>= 1`, `r33_rem >>= 1`, `lsl_body` executes `2 MOV` saving `(prev_r0, prev_r1)` + `2 * CALL stsub (1616)` + `CMPEQ + JNZ + SUBI + JNZ = 1622` ops per 2 evals = **`811.0` ops/eval exact**, **`5` excess** in `rec_ops`). Otherwise set `iu = batch_low_iu - 1` (or enter `ma_sentinel_x0` with `(t = 0, x = x0_save)` once if `batch_low_iu == 0`, covering DP-free tails with `mu > 0`!) and repeat.
5. Every interval `[v, t[iu] + L_rec]` is strictly **pairwise disjoint**, every `u'` inside `[v - L_rec, t[iu]]` is tested in passing with zero extra `step_1` evaluations, and `(R30, R31)` on lockstep exit is guaranteed to be the exact distinct `(Wp_a, Wp_b)` colliding pair entering `mu`.

**Unified `R_REM = B` budget disclosure (matching `83986b49` and `69ebf19c`):** `R_REM` starts at `B` and is decremented by `t_2` at `dp_match`, then by `S_32` and `S_33` (`t_2 + S_32 + S_33 <= B`, matching `e_budget = exp(-B(B+1)/(2N)) * mgf_ub`). Under a non-shared counterfactual billing `810 * r_s32 + 811 * r_s33` separately, this `C = 1` design would score **`126.21077`** (`+0.00606` b), and `83986b49` (`rec/(4*B) = 0.00794` vs our `0.00421`) would likewise jump `+0.01141` b to `126.21666`.

### 6.3 Case Split and Pure-Integer Q256 2-State Markov MGF Proof

Partition all outcomes into mutually exclusive cases (`E_1 = t_1 - mu`, `s = max{u < mu : u stored}` when tail has `>= 1` DP):

1. **`E_cyc` (DP-free cycle):** `S_cyc` Riemann upper sum (`nb = 256`): `e_cyc_31 = 1.047512e-6`, `e_cyc_gen = 6.285074e-6`.
2. **`q >= 2` (`31 nmid L`, ALL `L >= 1` incl. `L <= 30`):** Pass 1 misses `>= floor(L/31)` vertices of residue `r*` w.p. `<= (1 - p_lo)^{floor(L/31)}`; Singer guarantees `s_1 <= 13, s_2 <= 18`, giving `X <= 51*L + 3*D_2` (`r_qge2 = 2.599067e-6`).
3. **DP-free tail (`mu > 0`, no stored DP in `[0, mu - 1] cap T_S`):** `x0_save` provides virtual sentinel `s = 0` (`D_2 = mu`). Probability of no tail DP is `<= (1 - p_lo)^{6 * floor(mu/31)}`. In Case A (`L >= mu + E_1`), `S_32 <= t_2 - v* = mu + E_1 + G_3` (`X <= 2*E_1 + 3*mu + G_3`); in Case B (`L < mu + E_1`), `t[v*] >= 0` gives `S_32 <= t_2 = mu + E_1 + L < 2*(mu + E_1)` (`X <= 3*E_1 + 4*mu`). Unified deterministic bound `X <= 3*E_1 + 4*mu + G_3` summed over `mu >= 1` using `<= X/N` yields explicit row **`e_notail = 3.331778e-8`**.
4. **`31 | L` (non-DP-free, tail non-empty):** Because `S - L == S (mod 31)`, `q = 1` deterministically (`t_2 = t_1 + L`) and every cycle vertex in `[mu, t_1) cap T_S` is non-DP, so `U = [s]`, `S_32 = D_3 = (s + L) - v*`, `S_33 = 2*D_2` (`s + L < t_1` is inside `r_caseb`). In Case A (`s + L >= t_1`), coins of `[mu, t_1)`, `(t_1, s + L]`, and `[0, mu)` are strictly disjoint, giving pure-integer Q256 MGF `mgf_31_q = 0x10016564232271693fd642f86d59a8d884984373775e9cccfc21f5418e3ac187d < mgf_q = 0x1001dac4d36105edbb73dbe6106ec1e8a34809a12c63e985a0d80c65bad58a506` (**strictly asserted inside Appendix A**, proving strict domination by Case A).
5. **`Case B` (`q = 1`, `31 nmid L`, tail non-empty, `s + L < t_1`):** Because Method A has **no Phase 1** (zero `R_buf`!), `t[v*] >= s` gives `S_32 <= t_2 - s = E_1 + D_2 + L <= 2*(E_1 + D_2)` deterministically, hence `X_B = E_1 + S_32 + 2*D_2 <= 3*E_1 + 4*D_2` (`r_caseb = 3.853274e-7`).
6. **`Case A` (`q = 1`, `31 nmid L`, tail non-empty, `s + L >= t_1`):** Let `d = L mod 31 != 0`, `r* = r*(d)`. The five coin sets `V_tail = [0, mu)`, `V_*` (`t_1` at residue `r*`), `V_1 = [mu, t_1) at S \ {r*}`, `V_2 = ([mu + L, t_2) at S \ {r* + d}) - L`, and `V_3 = (t_1, mu + L)` are **strictly pairwise disjoint**. Running a **2-state Markov chain** (`ACTIVE = 0/1`) leftward from `t_1 - 1` down to `mu` in exact 31-step blocks (using `p_hi` on `0 -> 1` and `p_lo` on `1 -> 0` and stopping), with pure-integer Q256 tail/boundary factors `(m_out0, m_out1)` (`MAX_SLOT_DIFF = 4`, `G_2 <= (31/6)*K_2 + 30` verified exhaustively):
   - Worst pair across **all 930 `(d, mu_mod)` pairs:** `(d, mu_mod) = (25, 19)`.
   - `mgf_q = 0x1001dac4d36105edbb73dbe6106ec1e8a34809a12c63e985a0d80c65bad58a506`, **`mgf_ub = 1.000452774858844`**, **`K_mgf = 11.956225`** (`<= 12.5`).
   - `Step 3.2` Chernoff at exact power-of-2 shift `alpha = th_lo_q >> 2` (`R32 = 74`): `m32_q = 0x771c71c71f8ae45a0cc36b7497dd906c6f6e765aa3c7c722fb6ee9401580f3976`, **`p32 = 6.876768e-8`**.
   - `Step 3.3` tail (`R33 = 36`): **`p33 = 3.045996e-8`**.

### 6.4 Derivation of `<= X / N` Residual Weight & Complete 11-Row Failure Budget

Fixing `(L = l, E_2 = e_2, t_2 = m)` uniquely pins `mu = m - l - e_2`, requiring `m - e_2` distinct iterates plus one specified edge (`Pr <= 1/N`). Summing `1[m + X > B]` over `m <= B` counts at most `X` values of `m`, giving `Pr[t_2 <= B, t_2 + X > B, L = l | E_2 = e_2] <= X / N` unconditionally (discarding `exp(-(B-X)^2/(2N)) <= 0.62` conservatively). Appendix A enforces an exact 11-row key-set completeness assert (`EXPECTED_SEC64_ROWS`) so omitting any row fails immediately. Every printed row below is rounded outward (up):

| Term | Mechanism / Guard | Certified Upper Bound |
| --- | --- | ---: |
| `e_budget` | `exp(-B(B+1)/(2N)) * mgf_ub` (Case A, incl. `31 \| L` domination) | `0.609988371256344352792` |
| `e_cyc_31` | `31 \| L` DP-free cycles (`S_cyc` Riemann sum) | `0.000001047512287594213` |
| `e_cyc_gen` | `31 nmid L` DP-free cycles (`S_cyc` Riemann sum) | `0.000006285073725565278` |
| `r_qge2` | `q >= 2`, `31 nmid L`, ALL `L >= 1` (`<= X/N`) | `0.000002599067125008449` |
| `r_caseb` | `Case B` (`s + L < t_1`, zero `R_buf`, `<= X/N`) | `0.000000385327355498376` |
| `e_notail` | DP-free tail `mu > 0` (`x0_save` sentinel `s = 0`, `X <= 3*E_1 + 4*mu + G_3`) | `0.000000033317778858883` |
| `e_ov` | `MCAP = 27056` overflow (`tab_t = 16`) | `0.000000112535174719260` |
| `p32` | `Step 3.2 > r_s32 = 74 / theta_lo` (Q256 Chernoff, `th_lo/4`) | `0.000000068767680817309` |
| `p33` | `Step 3.3 > r_s33 = 36 / theta_lo` (`2*(1-p_lo)^{6*n_b33}`) | `0.000000030459959489426` |
| `e_tail0` | Zero tail (`mu = 0`, `B / N`) | `5.8467e-39` |
| `e_misc` | `D_all > 10^6` (`exp(-2.67e6)`), `H3 > H3_CAP` (`exp(-200)`), `128` rej. draws (`2^-128`) | `1.0000e-27` |
| **Total failure** | `sum(11 rows)` | **`<= 0.609998940000`** |
| **Success** | `1 - total_failure` | **`>= 0.390001060000`** |

Margins: **`+1.066683e-6`** over `0.39` and **`+6.668257e-8`** over declared `success_probability = 0.390001`.

## 7. Exact Operation Ledger and Normalized Score (`C(56) = 1392`)

| Component | Exact Formula | Exact Integer Operations |
| --- | --- | ---: |
| `walk_ops` | `B_blocks * (31 * 806 + 10)` (`R_REM = B`, pre-pays `806`/eval) | `136469027364599558131244795020336586217900` |
| `rec_ops` | `4 * r_s32 + 5 * r_s33` (`810 - 806 = 4`, `811 - 806 = 5`) | `3082410707908294726774502167229769697` |
| `hit_ops` | `12 * (h3_cap + 1)` (`h3_cap = 5212803513861034669039813239903`) | `62553642166332416028477758878848` |
| `table_ops` | `(MCAP + 1) * (25 * MCAP + 120) + 100 * MCAP + 4 * (MCAP + 1)` | `18307415468` |
| `fixed_ops` | `init + INV5 (x6) + ref_digest (x2) + 128 rej. + Method A dispatch` | `10000000` |
| `prep_ops` | Offline derivation (`preprocessing_log2 = 50`) | `1125899906842624` |
| **`total_ops`** | **Exact sum** | **`136472109837861108592303986676899799124537`** |

- `log2(total_ops / 1392) = 126.20471454 <= 126.20472` (claimed ceiling **`126.20472`**).
- Conservative `total_ops_rp = 136472385575332946417530290712062495200441` (`log2 = 126.20471745 <= 126.20472`).
- Resident memory: `1047904` B `<= 1,048,576` B (`672` B real post-alignment spare, `memory_log2_bytes = 20.0`), **`normalizedTimeMemoryLog2 = 126.20472`**.

## 8. Limitations, Sensitivity, and Related Work

- Classical `~2^126.20`-compression bound; no full collision is constructed. Relies on `H-WALK-UNIF` (Section 5) and `orchard-field-ram-v2` unified `R_REM = B` accounting (matching `83986b49` and `69ebf19c`, Section 6.2).
- Compared to `83986b49` (`126.20526`), `C = 1` + Method A eliminates `e_tag`, `CKPT`, and `Step 3.1`, reducing `K_mgf` from `53.60` to **`11.96`** (`-0.00054` b net). Compared to `v3` (`eae51c7c`), `v4` narrows the round-trip statement to the measured `809 / 809` (`3.00%`) assembled words in `experiments/exp_r56_v4_step.py`, syncs `claim.json` counterfactual to `126.21077 (+0.00606 b)`, fixes the `p_3^+` doubling sensitivity to `+0.00000000066` bits, adds the explicit Q256 `31 | L` domination certificate (`mgf_31_q < mgf_q`), adds the `x0_save` sentinel (`32` B) and 11th row `e_notail`, adds the 11-row key-set completeness assert, and states exact `P_succ` margins.
- Lineage: builds on `027d1f71`, `69ebf19c`, and `83986b49` (all declared in dependencies).

## Appendix A: Archival Standalone Verification Script

```python
# Standalone pure-stdlib Python 3.12 verification script for poseidon-orchard-r56-prefix-v1 (v4).
# Recomputes: (1) section inventory INSTR_COUNTS (26,976 total) and 32-bit ISA field-width bounds
# (note: binary encode/decode round-trip of 809 / 809 assembled words = 3.00% of 26,976 executes in
# experiments/exp_r56_v4_step.py, NOT here), (2) memory alignment incl. x0_save (672 B spare),
# (3) pure-integer Q256 2-state Markov Method A bound across ALL 930 (d, mu_mod) pairs plus explicit
# 31 | L non-DP-free Q256 domination check, (4) complete 11-row probability budget with row-ID-set
# completeness assertion (incl. e_notail for DP-free tail mu > 0), and (5) exact integer ledger.
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, getcontext
getcontext().prec = 100

PRIME = 28948022309329048855892746252171976963363056481941560715954676764349967630337
N = PRIME
ROUNDS = 56
C56 = 216 + 21 * ROUNDS
PREP = 1 << 50
MEM_CAP = 1 << 20
S31 = (0, 1, 3, 8, 12, 18)
S31_SET = set(S31)
assert sorted((b - a) % 31 for a in S31 for b in S31 if a != b) == list(range(1, 31))
assert sorted((b - a) % 31 for a in S31 for b in S31 if a != b) == [(d) for d in range(1, 31)]
RSTAR = {d: [r for r in S31 if (r + d) % 31 in S31_SET][0] for d in range(1, 31)}
# Verify S - L == S mod 31 when 31 | L (forces q = 1 deterministically for non-DP-free 31 | L cycles)
assert sorted((r - 31) % 31 for r in S31) == list(S31)
MAX_SLOT_DIFF = max(
    sum(1 for t in range(ln) if (a + t) % 31 in S31_SET)
    - sum(1 for t in range(ln) if (b + t) % 31 in S31_SET)
    for ln in range(1, 32) for a in range(31) for b in range(31)
)
assert MAX_SLOT_DIFF == 4
_GAPS = [(S31[(i + 1) % 6] - S31[i]) % 31 for i in range(6)]
for _r0 in range(31):
    _d0 = 0
    while (_r0 + _d0) % 31 not in S31_SET: _d0 += 1
    _ix = S31.index((_r0 + _d0) % 31)
    _acc = _d0
    for _rem in range(6):
        assert _acc * 6 <= 31 * _rem + 30 * 6, (_r0, _rem, _acc)
        _acc += _GAPS[(_ix + _rem) % 6]

# 1. Exact section inventory INSTR_COUNTS & 32-byte-aligned memory check (incl. 1-word x0_save)
ALIGN_TARGET = 26976
INSTR_COUNTS = {"alignment_reserve_code": 4, "dp_hit_handler": 91, "h3w_stubs_x2": 24, "halt_and_abort_stubs": 1, "init_and_sample_x0": 10, "method_a_scan": 92, "ref_digest_verify": 88, "step33_lockstep": 19, "stsub0_inplace_r0": 807, "stsub1_inplace_r1": 807, "w_to_msg_inv5_loop": 36, "walk_31_field_ops": 24986, "walk_31_filter_2x3and": 8, "walk_31_loop_ctrl": 3}
total_instrs = sum(INSTR_COUNTS.values())
code_bytes = total_instrs * 4
DATA_WORDS = {"step_consts_rom": 324, "helper_consts_rom": 54, "ref_poseidon_rc_mds_rom": 201, "working_registers": 32, "scratch_and_stack": 16, "x0_save": 1}
data_bytes = sum(DATA_WORDS.values()) * 32
MCAP = 27056
idx_hi_words = (MCAP + 15) // 16
table_bytes = (MCAP + idx_hi_words) * 32
total_mem = code_bytes + data_bytes + table_bytes
assert total_instrs == ALIGN_TARGET and code_bytes == 107904 and code_bytes % 32 == 0
assert data_bytes == 20096 and data_bytes % 32 == 0
assert table_bytes == 919904 and table_bytes % 32 == 0
assert total_mem == 1047904 and MEM_CAP - total_mem == 672
assert INSTR_COUNTS["walk_31_field_ops"] == 31 * 806 and INSTR_COUNTS["walk_31_filter_2x3and"] == 8
assert INSTR_COUNTS["stsub0_inplace_r0"] == 807 and INSTR_COUNTS["stsub1_inplace_r1"] == 807
assert INSTR_COUNTS["h3w_stubs_x2"] == 24 and INSTR_COUNTS["alignment_reserve_code"] == 4
assert 30 <= (1 << 5) and 32 <= (1 << 5) and (324 + 54 + 201) == 579 <= (1 << 10) and total_instrs < (1 << 16)

# 2. Pure-integer Q256 outward-rounded 2-state Markov Method A proof (ALL 930 pairs)
QS = 256
Q1 = 1 << QS
def q_cd(a, b): return (a + b - 1) // b
def q_mu(a, b): return (a * b + Q1 - 1) >> QS
def q_md(a, b): return (a * b) >> QS
def q_du(a, b): return ((a << QS) + b - 1) // b
def q_pd(x, n):
    r, b = Q1, x
    while n:
        if n & 1: r = q_md(r, b)
        b = q_md(b, b); n >>= 1
    return r
def q_pu(x, n):
    r, b = Q1, x
    while n:
        if n & 1: r = q_mu(r, b)
        b = q_mu(b, b); n >>= 1
    return r
def q_eu(x, terms=16):
    k = 0
    while (x >> k) > (Q1 >> 1): k += 1
    xr = q_cd(x, 1 << k); s = t = Q1
    for j in range(1, terms + 1): t = q_cd(t * xr, j * Q1); s += t
    s += q_cd(2 * t * xr, (terms + 1) * Q1)
    for _ in range(k): s = q_mu(s, s)
    return s
def q_enu(x, terms=28):
    k = 0
    while (x >> k) > (Q1 >> 1): k += 1
    xr = x >> k; s = tu = td = Q1
    for j in range(1, terms + 1):
        tu = q_cd(tu * xr, j * Q1); td = (td * xr) // (j * Q1)
        s = s + tu if j % 2 == 0 else s - td
    s = max(0, s)
    for _ in range(k): s = q_mu(s, s)
    return s
def q_dec(x): return Decimal(x) / Decimal(Q1)
def q_max_gap(pl, w):
    gs = tuple((S31[(i + 1) % 6] - S31[i]) % 31 for i in range(6))
    ewg = tuple(q_eu(w * g) for g in gs)
    om = Q1 - pl; r_up = q_mu(q_pu(om, 6), q_eu(31 * w)); assert r_up < Q1
    den = Q1 - r_up; best = 0
    for r0 in range(31):
        d_ = 0
        while (r0 + d_) % 31 not in S31_SET: d_ += 1
        ix = S31.index((r0 + d_) % 31); nm = 0; pf = Q1
        for j in range(6): nm += q_mu(pl, pf); pf = q_mu(pf, q_mu(om, ewg[(ix + j) % 6]))
        mi = q_mu(q_eu(w * d_), q_du(nm, den))
        if mi > best: best = mi
    return best
def q_m_out(pl, ph, u):
    mg1 = q_max_gap(pl, u); mg2 = q_max_gap(pl, 2 * u); m0 = q_mu(mg2, mg1)
    a3u = q_eu(q_cd(31 * u, 2)); a3d = Q1 + (31 * u) // 2; coff = q_eu(90 * u)
    d1 = Q1 - q_mu(Q1 - pl, a3u); assert d1 > 0
    t1u = q_du(pl, d1); cd_ = q_md(Q1 - ph, a3d); assert cd_ < Q1
    t2d = (q_md(q_pd(Q1 - ph, MAX_SLOT_DIFF + 1), pl) << QS) // (Q1 - q_md(Q1 - pl, cd_))
    return m0, m0 + q_mu(max(0, mg1 - Q1), q_mu(coff, max(0, t1u - t2d)))
def q_markov(d, mm, pl, ph, eb, ea, m0, m1):
    rs = RSTAR[d]; rs2 = (rs + d) % 31
    V1 = {(r - mm) % 31 for r in S31 if r != rs}
    V2 = {(r - d - mm) % 31 for r in S31 if r != rs2}
    c0 = (rs - mm) % 31
    def stp(M, rm):
        if rm in V1: s00, s01, s10, s11 = q_mu(Q1 - ph, eb), q_mu(ph, ea), 0, ea
        elif rm in V2: s00, s01, s10, s11 = eb, 0, q_mu(pl, ea), q_mu(Q1 - pl, ea)
        else: s00, s01, s10, s11 = eb, 0, 0, ea
        return ((q_mu(M[0][0], s00) + q_mu(M[0][1], s10), q_mu(M[0][0], s01) + q_mu(M[0][1], s11)),
                (q_mu(M[1][0], s00) + q_mu(M[1][1], s10), q_mu(M[1][0], s01) + q_mu(M[1][1], s11)))
    M = ((Q1, 0), (0, Q1))
    for off in range(30, -1, -1): M = stp(M, (c0 + off) % 31)
    Pi = ((Q1, 0), (0, Q1))
    for off in range(c0 - 1, -1, -1): Pi = stp(Pi, off % 31)
    om = Q1 - pl; a, b, c, dd = q_mu(om, M[0][0]), q_mu(om, M[0][1]), q_mu(om, M[1][0]), q_mu(om, M[1][1])
    assert a < Q1 and dd < Q1
    det = q_md(Q1 - a, Q1 - dd) - q_mu(b, c); assert det > 0
    r00, r01 = q_du(Q1 - dd, det), q_du(b, det)
    pm0 = q_mu(Pi[0][0], m0) + q_mu(Pi[0][1], m1)
    pm1 = q_mu(Pi[1][0], m0) + q_mu(Pi[1][1], m1)
    return q_mu(pl, q_mu(r00, pm0) + q_mu(r01, pm1))

# 3. Pinned parameters, overflow, packing, MGF (incl. 31 | L domination), 11-row completeness & ledger
TAB_T, D_CAP, R32, R33 = 16, 1000000, 74, 36
B = 169248673719898635864481862923285092511
B_BLOCKS = 5459634636125762447241350416880164275
DELTA = 23096479653654245112181334938332474416570416
assert B_BLOCKS == (B + 30) // 31 and B_BLOCKS * 31 < (1 << 127)
assert DELTA < (1 << 145) and DELTA.bit_length() == 145

lo, hi = Decimal(MCAP) * Decimal("0.5"), Decimal(MCAP)
for _ in range(120):
    mid = (lo + hi) / 2
    if Decimal(MCAP) * (Decimal(MCAP) / mid).ln() - (Decimal(MCAP) - mid) >= Decimal(TAB_T): lo = mid
    else: hi = mid
mu_dp = lo
assert DELTA <= int((Decimal(31) / 6 * mu_dp / Decimal(B) * Decimal(N)).to_integral_value(rounding=ROUND_FLOOR))

p_lo_q = ((DELTA - D_CAP) << QS) // N
p_hi_q = q_cd(DELTA << QS, N - B)
th_lo_q = (6 * p_lo_q) // 31
u_q = q_cd((2 * B + 1) << QS, 2 * N)
assert p_lo_q == 0x42489d045f6179e137830273f375af9613fc4 and p_hi_q == 0x42489d045f6179e137830273f375af9a686b9
assert th_lo_q == 0xcd43f6c337e389f3408d72f376119b9f35a1 and u_q == 0x1fd506f7d52151530fffd026d5cdb627d

m0_q, m1_q = q_m_out(p_lo_q, p_hi_q, u_q)
eu_q, e2u_q = q_eu(u_q), q_eu(2 * u_q)
mgf_q = max(q_markov(d, mm, p_lo_q, p_hi_q, eu_q, e2u_q, m0_q, m1_q) for d in range(1, 31) for mm in range(31))
assert m0_q == 0x1000771c3f39052b7fdef3c9f76cf42dddba6ffdbe33eee9ac36936f6a2e6c772 and m1_q == 0x10008af6e5c1c5db87b4613cffac244a0711e261d559a4b4b862dd4a706596ba5
assert mgf_q == 0x1001dac4d36105edbb73dbe6106ec1e8a34809a12c63e985a0d80c65bad58a506
# Explicit pure-integer Q256 domination certificate for 31 | L non-DP-free Case A (U=[s], S_32=D_3, S_33=2*D_2)
e1_31_q = q_mu(q_eu(30 * u_q), q_du(p_lo_q, Q1 - q_mu(Q1 - p_lo_q, q_eu(31 * u_q))))
mgf_31_q = q_mu(q_mu(e1_31_q, q_max_gap(p_lo_q, u_q)), q_max_gap(p_lo_q, 2 * u_q))
assert mgf_31_q == 0x10016564232271693fd642f86d59a8d884984373775e9cccfc21f5418e3ac187d and mgf_31_q < mgf_q

a32_q = th_lo_q >> 2
mg32_q = q_max_gap(p_lo_q, a32_q); ea32_q = q_eu(a32_q)
m32_q = max(q_markov(d, mm, p_lo_q, p_hi_q, Q1, ea32_q, mg32_q, q_mu(mg32_q, mg32_q)) for d in range(1, 31) for mm in range(31))
assert m32_q == 0x771c71c71f8ae45a0cc36b7497dd906c6f6e765aa3c7c722fb6ee9401580f3976
p32 = q_dec(q_mu(m32_q, q_enu((R32 * Q1) >> 2)))

p_lo, p_hi, th_lo = q_dec(p_lo_q), q_dec(p_hi_q), q_dec(th_lo_q)
mgf_ub = q_dec(mgf_q)
n_b33 = int((Decimal(R33) / (2 * th_lo) - 30) // 31)
p33 = 2 * ((1 - p_lo) ** (6 * n_b33))
e_ov = (-Decimal(TAB_T)).exp()
nb = 256
s_cyc = sum((-(Decimal(B * j) / nb) * (Decimal(B * j) / nb - 1) / (2 * Decimal(N))).exp() for j in range(nb)) * Decimal(B) / nb
om6 = (1 - p_lo) ** 6
e_cyc_31 = (s_cyc / Decimal(N)) * om6 / (1 - om6)
e_cyc_gen = (s_cyc / Decimal(N)) * (1 - p_lo) / p_lo
ed2 = Decimal(1) / th_lo + Decimal(12)
r_qge2 = (Decimal(30) / Decimal(N)) * (Decimal(51 * 31) * (1 - p_lo) / (p_lo ** 2) + (Decimal(51) * Decimal("15.5") + 3 * ed2) / p_lo)
ee1 = Decimal(30) + Decimal(31) * (1 - p_lo) / p_lo
ee1s = Decimal(30) ** 2 + 2 * 30 * 31 * (1 - p_lo) / p_lo + Decimal(31 ** 2) * (1 - p_lo) * (2 - p_lo) / (p_lo ** 2)
ed2b = Decimal(12) + (Decimal(31) / 6) * (1 - p_lo) / p_lo
ed2bs = Decimal(12) ** 2 + 2 * 12 * (Decimal(31) / 6) * (1 - p_lo) / p_lo + (Decimal(31) / 6) ** 2 * (1 - p_lo) * (2 - p_lo) / (p_lo ** 2)
r_caseb = (3 * ee1s + 7 * ee1 * ed2b + 4 * ed2bs) / Decimal(N)
sum_1_nt = Decimal(31) / (Decimal(1) - om6)
sum_m_nt = Decimal(31) * (Decimal(31) * om6 / ((Decimal(1) - om6) ** 2) + Decimal(15) / (Decimal(1) - om6))
e_notail = (sum_1_nt * (3 * ee1 + ed2b) + 4 * sum_m_nt) / Decimal(N)
e_tail0 = Decimal(B) / Decimal(N)
mu_all = (Decimal(B) * Decimal(6) / Decimal(31) + 6) * p_hi
assert -(Decimal(D_CAP) * (Decimal(D_CAP) / mu_all).ln() - (Decimal(D_CAP) - mu_all)) < -100
z_zero = 254 - DELTA.bit_length()
p3_plus = (Decimal(7) / 8) ** z_zero + 3 * Decimal(PRIME - (1 << 254)) / Decimal(PRIME)
mu_h3 = Decimal(2 * B_BLOCKS) * p3_plus
h3_cap = int((mu_h3 + 20 * (mu_h3 + 100).sqrt() + 100).to_integral_value(rounding=ROUND_CEILING))
assert h3_cap == 5212803513861034669039813239903
assert -(Decimal(h3_cap) * (Decimal(h3_cap) / mu_h3).ln() - (Decimal(h3_cap) - mu_h3)) < -100
e_budget = (-(Decimal(B * (B + 1)) / (2 * Decimal(N)))).exp() * mgf_ub

EXPECTED_SEC64_ROWS = ("e_budget", "e_cyc_31", "e_cyc_gen", "r_qge2", "r_caseb", "e_notail", "e_ov", "p32", "p33", "e_tail0", "e_misc")
sec64_rows = {
    "e_budget": e_budget,
    "e_cyc_31": e_cyc_31,
    "e_cyc_gen": e_cyc_gen,
    "r_qge2": r_qge2,
    "r_caseb": r_caseb,
    "e_notail": e_notail,
    "e_ov": e_ov,
    "p32": p32,
    "p33": p33,
    "e_tail0": e_tail0,
    "e_misc": Decimal("1e-27"),
}
assert len(sec64_rows) == 11 and tuple(sec64_rows.keys()) == EXPECTED_SEC64_ROWS and all(v >= 0 for v in sec64_rows.values())
total_fail = sum(sec64_rows.values())
p_succ = Decimal(1) - total_fail
assert p_succ >= Decimal("0.390001060000") and total_fail <= Decimal("0.609998940000")
assert r_caseb >= Decimal("3e-7") and e_notail >= Decimal("3e-8") and p32 >= Decimal("6e-8") and p33 >= Decimal("2e-8")

r_s32 = int((Decimal(R32) / th_lo).to_integral_value(rounding=ROUND_CEILING))
r_s33 = int((Decimal(R33) / th_lo).to_integral_value(rounding=ROUND_CEILING))
assert r_s32 == 479198303330281112985952017594544028 and r_s33 == 233123498917434054966138819370318717
walk_ops = B_BLOCKS * (31 * 806 + 10)
rec_ops = 4 * r_s32 + 5 * r_s33
hit_ops = 12 * (h3_cap + 1)
table_ops = (MCAP + 1) * (25 * MCAP + 120) + 100 * MCAP + 4 * (MCAP + 1)
fixed_ops = 10000000
total_ops = walk_ops + rec_ops + hit_ops + table_ops + fixed_ops + PREP
total_ops_rp = total_ops + 12 * ((r_s32 + r_s33) // 31 + 1)
assert total_ops == 136472109837861108592303986676899799124537 and total_ops_rp == 136472385575332946417530290712062495200441
norm_dec = (Decimal(total_ops) / Decimal(C56)).ln() / Decimal(2).ln()
norm_rp_dec = (Decimal(total_ops_rp) / Decimal(C56)).ln() / Decimal(2).ln()
assert norm_dec <= Decimal("126.20472") and norm_rp_dec <= Decimal("126.20472")
total_ops_unsh = walk_ops + 810 * r_s32 + 811 * r_s33 + hit_ops + table_ops + fixed_ops + PREP
norm_unsh_dec = (Decimal(total_ops_unsh) / Decimal(C56)).ln() / Decimal(2).ln()
assert norm_unsh_dec.quantize(Decimal("0.00001")) == Decimal("126.21077")
h3_cap_2 = int((2 * mu_h3 + 20 * (2 * mu_h3 + 100).sqrt() + 100).to_integral_value(rounding=ROUND_CEILING))
d_p3_bits = (Decimal(total_ops + 12 * (h3_cap_2 - h3_cap)) / Decimal(total_ops)).ln() / Decimal(2).ln()
assert d_p3_bits <= Decimal("1e-9")
print("OK total_mem=", total_mem, "spare=", MEM_CAP - total_mem, "P_succ=", f"{p_succ:.12f}", "norm=", f"{norm_dec:.8f}", "norm_rp=", f"{norm_rp_dec:.8f}", "unsh=", f"{norm_unsh_dec:.5f}", "d_p3=", f"{d_p3_bits:.11f}")
```
