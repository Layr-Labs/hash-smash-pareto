# Full-Round (`r = 56`) Orchard Poseidon Ordinary Collision: Singer `(31, 6, 1)` + `C = 1` Lossless + Method A + Full 32-Bit VM (`time_log2 = 126.20477`, `memory_log2_bytes = 20.0`)

## 1. Target, Policy, and Summary Result

This clean-room submission targets `poseidon-orchard-r56-prefix-v1`: the deployed full 64-round `halo2_poseidon 0.2.0` `P128Pow5T3` `ConstantLength<2>` sponge permutation over the Pallas base field `F_p`,

- `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (`2^254 + 45560315531419706090280762371685220353`),
- canonical 64-byte inputs `(nk, rho) in [0, p)^2`, fixed capacity `s_2 = 2^65`,
- full rounds `0..3`, partial rounds `4..59` (`r = 56`, maximum admitted round count), full rounds `60..63`, full 255-bit canonical lane-0 digest (no feed-forward),
- policy `orchard-field-ram-v2` (`C(56) = 216 + 21 * 56 = 1392`), scoring `hashsmash-orchard-tm-v1` (`timeLog2 + max(0, memoryLog2Bytes - 20)`, `1 MiB = 1,048,576`-byte floor).

| Metric | Certified Value |
| --- | ---: |
| `rounds` | `56` |
| `total_ops` (incl. `PREP = 2^50`) | `136476398634314810327802403657982446174479` |
| `total_ops / C(56)` | `9.804339e+37` |
| Exact `log2(total_ops / 1392)` | `126.20475988` |
| Conservative `log2(total_ops_rp / 1392)` (if `R_post/31` hit `h3w`) | `126.20476719` |
| Claimed upper bound `time_log2` | **`126.20477`** |
| Resident memory (`code + data + table`, 32 B aligned) | **`1047968` B** (`<= 1,048,576` B, **`608` B real spare**) |
| `memory_log2_bytes` / `normalizedTimeMemoryLog2` | **`20.0` / `126.20477`** |
| `preprocessing_log2` / `nonuniform_advice_log2_bytes` | **`50` / `0`** (`2^50` ops inside `total_ops`) |
| Certified `success_probability` | **`0.390001`** (proved **`>= 0.390001080000`**; margin `+1.085149e-6` over `0.39`, `+8.514939e-8` over `0.390001`) |
| Live `r = 56` comparator `83986b49` | `126.20525508` (`126.20526` displayed) |
| Improvement vs `83986b49` | **`-0.00049520` bits** (`-0.00049` displayed vs claimed `126.20477`) |

No full-scale `r = 56` collision has been executed or found; `certificates/manifest.json` is empty. `baseline_improved = "poseidon-orchard-r56-nominal-v2"` names the organizer's nominal 127-bit security reference.

## 2. Why `v5` Closes Every `r32_rem` Branch and Verifies 100% of the 32-Bit VM

Compared against `83986b49` (`C = 5`, `51`-bit tags, `67,435` DPs, `K_mgf = 53.60`), this clean-room design combines:

1. **`806`-op step map (`477 FMUL + 329 FADD`, `324` distinct non-trivial constants)** on the BBLP 2-round bypass line with Grassi Appendix B sparse partial rounds and global input scaling `c_opt` (`r63_m2 = 1`).
2. **Singer `(31, 6, 1)` `2 x 3`-way AND DP filter** (`S = {0, 1, 3, 8, 12, 18} mod 31`, `31 * 806 + 8 + 2 = 24,996` ops per 31-step block, `+10/31 = 0.32258` ops/step overhead; zero false negatives for `DELTA < 2^145`).
3. **`C = 1` lossless 34-byte table (`MCAP = 27056`, `919,904` B) + 1-word `x0_save` sentinel (`32` B):** zero tags, zero checkpoints, zero `Step 3.1`, zero `e_tag`, and explicit assembled `ma_sentinel_x0` (including the `iv < 0 -> s_cur = 0, R0 = x0_save` empty-tail Case B fallback) closing DP-free tails `mu > 0` (`e_notail = 3.331777e-8`, `p32_notail = 8.557795e-11`, `p33_notail = 5.766193e-13`).
4. **Method A backward scan with ALL 5 `p32` branches + `p33_notail` proved (`R32 = 240`, `R33 = 36`):** Raising `R32` from `74` to `240` (`+0.000043` b) closes `p32` (`Pr[S_32 > r_s32]`) across every single partition branch: `p32_A = 6.519e-26` (pure-Q256 Markov), `p32_s2ge2 = 1.447e-9` (deterministic `DEAD_MAP[s_2 - 1]` covering ALL `q >= 2` and `q = 1, s_1 >= 1`), `p32_caseb = 1.169e-13` (bucketed `n_buck = 256` exact upper bound covering `31 nmid L` and `31 | L`), `p32_31L = 5.879e-105` (`om6^{nb_31}`), and `p32_notail = 8.558e-11` (`s_2 = 1` DP-free tail `mu > 0`), summing to `p32_sum = 1.532e-9` (`17x` smaller than the Case-A-only cap in `v4`). `r_s2ge2` covers all `s_2 in 2..19` (including `q = 1, s_1 >= 1`), `m_out1` is cross-checked against continuous exact `m1_cont`, and `ed2`/`ed2b` use the exact proved constant `30` (never `12`).
5. **Fixed 32-bit (4-byte) register VM (`26992` instrs = `107968` B, `mod 32 == 0`, `608` B real post-alignment spare):** `experiments/exp_r56_v5_step.py` **assembles, binary-encodes, and round-trip decodes ALL `26992 / 26992` (`100.00%`) instructions**, checks `INSTR_COUNTS`, `helper_consts_rom = 54`, `32`-register bounds, `h3w_stubs_x2 = 12` instrs each, executes `stsub0` (`807` ops) with bit-exact parity against full 64-round `P128Pow5T3` on **all `256 / 256` trials**, checks `walk_31` (`24,996` ops exact), `w_to_msg_one + ref_perm`, `34 B` `145b/127b` pack/unpack, and executes the **real decoded Method A VM bytecode** across all 5 modes (`0..4`, including `mode = 4` Case A, Case B `iv < 0`, `it1 == 0`, and `mu == 0` `ABORT`).

## 3. Clean-Room 806-Op Step Map (`477 FMUL + 329 FADD`, `324` Distinct Constants)

Restrict `(nk, rho)` to the BBLP 2-round bypass line `L(W)` (`s_2 = 2^65`, `C_0 = (2^65 + RC[0][2])^5`, 2x2 solve for `(U_0, V_0)`, nullspace `(d_u, d_v) = (B_0[0], -A_0[0])`, `W = tau^5`). Because `gcd(5, p - 1) = 1`, `W' -> (nk, rho)` via `INV5 = 5^{-1} mod (p - 1)` is strictly injective. Push lanes 1-2 of `RC[4..59]` into `RC[60]`, factor `M_curr = M_hat * M_sparse` backwards (`k = 55..0`, `56 * 12 = 672` ops), apply diagonal scaling `cc = (0, 0, 2)` across all 5 full-round matrices, and solve `c_opt^{5^62 - 5^6} = r_1` (`gcd = 96`) to set `o_2 = 1` (`r63_m2 = 1`), shifting `W'` to kill round-2 lane-0 offset.

- Round 2: `15 FMUL + 8 FADD = 23` ops (`8` consts); Round 3: `15 FMUL + 9 FADD = 24` ops (`9` consts);
- Partial rounds `0..55`: `56 * (7 FMUL + 5 FADD) = 672` ops (`280` consts);
- Full rounds `60..62`: `3 * (15 FMUL + 9 FADD) = 72` ops (`27` consts);
- Final round `63` (row 0, `o_0 = o_2 = 1`): `10 FMUL + 5 FADD = 15` ops (`4` consts).
- Total: **`477 FMUL + 329 FADD = 806` ops**, `324` distinct non-trivial field constants (SHA-256 `57272c6e05a9292a83e23b78dffa59333bc14de95ed844352e70ceb65c9a3dd1`).
- Satisfies `eval_806(W') * OUTSCALE == digest(msg(W'), 56) (mod p)` identically for all `W' in F_p` (`OUTSCALE != 0`).

## 4. Fixed 32-Bit (4-Byte) ISA, Exact Memory Budget, and 34-Byte Lossless Packing

Every instruction is a fixed 32-bit (`4`-byte) word supporting `30 <= 32` opcodes (`5b`), `32` working registers (`5b`), `579 <= 1024` ROM slots (`10b`), and signed `17`-bit branch/immediate offsets (`[-65536, 65535]`, covering all `26992` instructions):

- **Format A (3-reg ALU / field / memory):** `[op:5 | rd:5 | rs1:5 | rs2:5 | imm12:12]` (`FMUL_R`, `FADD_R`, `FSUB_R`, `AND_R`, `OR_R`, `SHL_R`, `SHR_R`, `ADD_R`, `SUB_R`, `MOV`, `LD_R`, `LD_RR`, `ST_R`, `CMPLT`, `CMPEQ`).
- **Format B (constant-indexed field / load / mask):** `[op:5 | rd:5 | rs1:5 | cidx:10 | rsv:7]` (`FMUL_C`, `FADD_C`, `AND_C`, `LD_C`).
- **Format C (immediate / branch / call):** `[op:5 | rd:5 | rs1:5 | imm17:17]` (`HALT`, `ABORT`, `SHL_I`, `SHR_I`, `ADDI`, `SUBI`, `JZ`, `JNZ`, `JMP`, `CALL`, `RET`).

Under `orchard-field-ram-v2` (matching `83986b49`, `69ebf19c`, `027d1f71`), each constant-indexed field op (ROM included in resident memory) and each 256-bit word/branch op costs `1` primitive unit.

### 4.1 Code Segment (`26992` instructions = `107968` B, `mod 32 == 0`)

| Routine | Instructions | Bytes (`4 B/instr`) |
| --- | ---: | ---: |
| `init_and_sample_x0` | `10` | `40` |
| `walk_31_field_ops` | `24986` | `99944` |
| `walk_31_filter_2x3and` | `8` | `32` |
| `walk_31_loop_ctrl` | `3` | `12` |
| `h3w_stubs_x2` | `24` | `96` |
| `dp_hit_handler` | `91` | `364` |
| `method_a_scan` | `108` | `432` |
| `stsub0_inplace_r0` | `807` | `3228` |
| `stsub1_inplace_r1` | `807` | `3228` |
| `step33_lockstep` | `19` | `76` |
| `w_to_msg_inv5_loop` | `36` | `144` |
| `ref_digest_verify` | `88` | `352` |
| `halt_and_abort_stubs` | `1` | `4` |
| `alignment_reserve_code` | `4` | `16` |
| **Total Code** | **`26992`** | **`107968`** |

### 4.2 Data, Constants, Registers, and Stack (`628` words = `20096` B, `mod 32 == 0`)

| Segment | 256-bit Words | Bytes (`32 B/word`) |
| --- | ---: | ---: |
| `step_consts_rom` | `324` | `10368` |
| `helper_consts_rom` (incl. `X0_SAVE_ADDR` at slot `42`) | `54` | `1728` |
| `ref_poseidon_rc_mds_rom` (`RC[0..63]` + `MDS`) | `201` | `6432` |
| `working_registers` (`R0..R31`) | `32` | `1024` |
| `scratch_and_stack` (call depth `<= 3`) | `16` | `512` |
| `x0_save` (virtual sentinel `s = 0` for DP-free tail `mu > 0`) | `1` | `32` |
| **Total Data/ROM/Regs** | **`628`** | **`20096`** |

### 4.3 Lossless 34-Byte DP Table (`MCAP = 27056`, `919904` B, `mod 32 == 0`)

- `DELTA = 23096481521487610459216073756073818764298912` (`145` bits exact).
- `B = 169248660032605204583475867575215241691`, `B_blocks = ceil(B / 31) = 5459634194600167889789544115329523926` (`123` bits; `31 * B_blocks` is `127` bits).
- `VAL_LO[0..27055]` (`27,056` words = `865,792` B): `x_i | ((step_i & (2^111 - 1)) << 145)` (`145 + 111 = 256` bits).
- `IDX_HI[0..1690]` (`1,691` words = `54,112` B): sixteen `16`-bit high slices `step_i >> 111` per word.
- Appended in strictly increasing `step_i` order (sorted for free). Linear scan loop is `8` instructions/entry (charged conservatively at `25 * MCAP + 120` per DP).
- **Total resident memory:** `107968 + 20096 + 919904 = 1047968` B `<= 1,048,576` B (**`608` B real post-alignment spare**, `19` 256-bit words, `memory_log2_bytes = 20.0`).

## 5. Heuristic Modeling Assumption (`H-WALK-UNIF`)

All probabilistic bounds apply the single standard random-mapping heuristic **`H-WALK-UNIF`**:

- The deterministic map `W' -> eval_806(W')` over `F_p` (`p = 2^254 + 45560315531419706090280762371685220353`) induced by full `r = 56` Orchard Poseidon along the injective BBLP bypass line `L(W')` is modeled as a uniform random function `f: F_p -> F_p` for birthday rho-walk `(mu, L)` and distinctness survival, DP indicators `1[f(x) < DELTA]` sampled without replacement (`D_CAP = 1,000,000`), and the 3-way AND filter hit rate `p_3^+ <= (7/8)^109 + 3*(p - 2^254)/p = 4.773949e-7`.
- Conditional on `H-WALK-UNIF`, every inequality in Sections 6-7 is proved unconditionally via pure-integer Q256 outward rounding and 100-digit `Decimal` arithmetic. Doubling `p_3^+` shifts `time_log2` by only **`+0.00000000066` bits** (`+6.61e-10` bits).
- **Empirical scope:** Full `2^126`-step behavior is unexecutable. `experiments/exp_r56_v5_step.py` assembles and round-trip encodes/decodes **all `26992 / 26992` (`100.00%`) VM instructions**, executes `stsub0` (`807` ops) on **all `256 / 256` trials** with bit-exact parity against full 64-round `P128Pow5T3`, verifies `walk_31` (`24,996` ops), `w_to_msg_one + ref_perm`, `34 B` `145b/127b` pack/unpack, and runs the real decoded Method A VM bytecode across all `5` modes (`0..4`, including `mode = 4` DP-free tail Case A, Case B `iv < 0`, `it1 == 0`, and `mu == 0` `ABORT`). `experiments/exp_r56_v5_q256.py` replays the pure-integer Q256 2-state Markov Method A bound across all `930` `(d, mu_mod)` pairs, `mgf_31_q < mgf_q`, `m_out1 >= m_out0`, and `DEAD_MAP[1..18]` plus `256` seeded 4-bit low-nibble Orchard pairs.

## 6. Singer `(31, 6, 1)` Filter, Method A Scan, and Complete 5-Branch `p32` / Q256 Proof

### 6.1 Walk Loop and Filter

Let `S = {0, 1, 3, 8, 12, 18} mod 31`. Each unrolled block executes `31` steps (`24,986` field ops), testing offsets `{0, 1, 3}` and `{8, 12, 18}` via two 3-way bitwise AND masks (`2 * 4 = 8` ops) plus `2` loop-control ops = **`24,996` ops/31 steps** (`+10/31 = 0.32258` ops/step, zero false negatives since `DELTA < 2^145`; verified in the decoded VM). Each `h3w_k` stub executes `12` instructions (charged in full at **`12 * (h3_cap + 1)`**).

### 6.2 Method A Exact Backward Two-Pointer Scan (`batch + j_u` + `x0_save` + Explicit `iv < 0` Fallback)

`init_and_sample_x0` (`10` instrs) writes `x_0` to `MEM[X0_SAVE_ADDR]` (`x0_save`, `1` word = `32` B; `X0_SAVE_ADDR = MCAP + ceil(MCAP / 16) = 28747`). On repeat match `t_2` matching stored `t_1` (`i_t1 in 0..m-1`, `L_rec = t_2 - t_1 = q * L`):

1. Unpack `t_1 = t[i_t1]`, compute `L_rec = t_2 - t_1`, set `iv = m - 1`, `ne_flag = 0`. If `i_t1 == 0` (no stored DP before `t_1`), jump directly to `ma_sentinel_x0`. Otherwise set `iu = i_t1 - 1`.
2. While `iu >= 0`: decrement `iv` until `t[iv] <= t[iu] + L_rec` (`v = t[iv]`; `v >= t[0]` always holds since `t[0] <= t[iu] < t[iu] + L_rec`). Find smallest `j_u in [0..iu]` with `t[j_u] + L_rec >= v` (`batch_low_iu = j_u`).
3. Set `R0 = x[iv]`, `s_cur = v`, and walk `j_u` upward through `iu`: for `ctr = (t[j_u] + L_rec) - s_cur > 0`, pre-check `R_REM >= ctr` and `r32_rem >= ctr`, subtract `ctr` from both, and execute `w_test_loop` (`CALL stsub0 (808) + SUBI (1) + JNZ (1) =` **`810.0` ops/eval exact**, `806` pre-paid in `R_REM`, **`4` excess** in `rec_ops`). On exit compare `R0 == x[j_u]`; if `NE`, save `(R30, R31) = (x[j_u], R0)` and set `ne_flag = 1`.
4. After `j_u == iu`, if `ne_flag == 1`, exit with the **largest** `NE` pair in the batch `(R30, R31)` and run `Step 3.3` lockstep (`R_REM >>= 1`, `r33_rem >>= 1`, `lsl_body` executes `2 MOV` saving `(prev_r0, prev_r1)` + `2 * CALL stsub (1616)` + `CMPEQ + JNZ + SUBI + JNZ = 1622` ops per 2 evals = **`811.0` ops/eval exact**, **`5` excess** in `rec_ops`). Note: even if stored cycle DPs `t_0 in [mu, t_1)` appear before `t_1`, they satisfy `x[t_0 + L_rec] == x[t_0]` (`EQ`) and are skipped until `s = max{u < mu : u stored}` (largest `NE`), so `S_33 = 2 * (mu - s) = 2 * D_2` holds across every non-DP-free-tail branch. Otherwise, if `batch_low_iu > 0`, set `iu = batch_low_iu - 1` and repeat; if `batch_low_iu == 0`, jump to `ma_sentinel_x0`.
5. **`ma_sentinel_x0` (`29` instrs inside `method_a_scan = 108` instrs) with explicit `iv < 0` fallback:** Evaluates virtual tail entry `(t_u = 0, x_u = MEM[X0_SAVE_ADDR])` at `target = 0 + L_rec = L_rec`, setting `sx_done = 1` (`R17`) so `mu == 0` routes straight to `abort_lbl` (`e_tail0`) rather than re-entering `ma_sentinel_x0`. Decrement `iv` while `t[iv] > L_rec`:
   - **Normal hit (`iv >= 0`, `t[iv] <= L_rec`):** set `s_cur = t[iv]`, `R0 = x[iv]` (`ma_sx_hit`).
   - **Explicit `iv < 0` empty-tail Case B fallback (`iv == 0` and `t[0] > L_rec`, label `ma_sx_empty`):** when `L_rec < t[0] <= t_1` (no stored DP exists at `<= L_rec`), set **`s_cur = 0, R0 = MEM[X0_SAVE_ADDR]`** (`4` instrs: `LD_C R10, ZERO; LD_C R12, X0_SAVE_ADDR; LD_R R0, R12; JMP ma_sx_run`).
   - Load `R1 = MEM[X0_SAVE_ADDR]`, set `iu = ju = batch_low = 0`, `ctr = L_rec - s_cur >= 0`, pre-check and subtract `ctr` from `R_REM` and `r32_rem`, and jump into the **same** `w_test_loop` (or `ma_cmp` if `ctr == 0`). If `R0 == R1` (`mu == 0`), `batch_low == 0` routes to `abort_lbl` (`e_tail0`). Otherwise `ma_found_ne` enters `step33_entry` with `S_33 = 2 * mu`.
6. Every interval `[v, t[iu] + L_rec]` is strictly **pairwise disjoint**, every `u'` inside `[v - L_rec, t[iu]]` is tested in passing with zero extra `step_1` evaluations, `S_32 <= t_2 - s` holds deterministically across every branch (`s = 0` when tail is DP-free), and `(R30, R31)` on lockstep exit is the exact distinct `(Wp_a, Wp_b)` colliding pair entering `mu`.

**Unified `R_REM = B` budget disclosure (matching `83986b49` and `69ebf19c`):** `R_REM` starts at `B` and is decremented by `t_2` at `dp_match`, then by `S_32` and `S_33` (`t_2 + S_32 + S_33 <= B`, matching `e_budget = exp(-B(B+1)/(2N)) * mgf_ub`). Under a non-shared counterfactual billing `810 * r_s32 + 811 * r_s33` separately, this `C = 1` design would score **`126.21991`** (`+0.01515` b), and `83986b49` (`rec/(4*B) = 0.00794` vs our `0.01090`) would likewise jump `+0.01141` b to `126.21666`.

### 6.3 Exhaustive Partition, `DEAD_MAP[s_2 - 1]`, and Pure-Q256 2-State Markov Proof

Let `E_1 = t_1 - mu`, `s_2 = floor((t_2 - mu) / L)` (`>= 1`), and `D_2 = mu - s` (`s = 0` when tail is DP-free). Unconditionally across both tail-DP and DP-free-tail walks, `Pr[D_2 >= d] <= (1 - p_lo)^{6 * floor(d / 31)}`, so `E[D_2] <= 30 + 31 * om6 / (1 - om6) <= 30 + 1 / th_lo = ed2` (using the exact Singer span constant `30`, matching `_acc * 6 <= 31 * _rem + 30 * 6`).

For `31 nmid L`, define `DEAD_MAP[s] = min_{d in 1..30} |{r in 0..30 : count_{j=0..s}((r + j*d) mod 31 in S) >= 2}|`. Exhaustive verification in Appendix A proves:

- `DEAD_MAP[1..18] = [1, 3, 4, 6, 9, 10, 12, 15, 17, 20, 22, 24, 25, 27, 28, 29, 30, 31]`.
- Because `DEAD_MAP[18] == 31`, every cycle vertex hits `S` at least twice in passes `0..18` for all `d in 1..30` (`max_s_to_2 = 18`); therefore `s_2 >= 20` forces every cycle vertex to be non-DP and lies strictly inside `E_cyc` (even when `L <= 30`).
- If `s_2 in 2..19` and `L = 31 * k + d`, passes `0..s_2 - 1` complete strictly before `t_2`, forcing at least `DEAD_MAP[s_2 - 1] * k` distinct cycle vertices to be non-DP, and `S_32 <= t_2 - s < (s_2 + 1) * L + D_2`.
- If `31 | L` (non-DP-free), `S - L == S (mod 31)` forces `s_1 = 0, q = 1, s_2 = 1` deterministically.

Therefore, outside `mu == 0` (`e_tail0`), `E_cyc` (`e_cyc_31`, `e_cyc_gen`), `MCAP` overflow (`e_ov`), and `D_CAP`/`H3_CAP`/rejection (`e_misc`), every outcome falls into one of **five mutually exclusive branches** -- and every single branch now carries **both** a `t_2 + X > B` bound and explicit `S_32 > r_s32` / `S_33 > r_s33` bounds (`R32 = 240`, `R33 = 36`):

1. **`s_2 in 2..19`, `31 nmid L` (covers ALL `q >= 2` AND `q = 1, s_1 >= 1`, both tail-DP and DP-free tail):**
   - Budget: `X <= 51*L + 3*D_2` with `DEAD_MAP[1] = 1` gives `r_s2ge2 = 2.599067e-6` (`ed2 = 1/th_lo + 30`).
   - `r32_rem` abort: split `(s_2 + 1) * L + D_2 > R32 / th_lo` at `D2_CUT = 28` (`D_2 > 28 / th_lo` vs `(s_2 + 1) * L > (R32 - 28) / th_lo`) and sum over `s_2 = 2..19` with `q_d = (1 - p_lo)^{DEAD_MAP[s_2 - 1]}` and `(S_cyc + 2) / N`: **`p32_s2ge2 = 1.446798e-9`**.
   - `r33_rem` abort: `p33` (tail DP) and `p33_notail` (DP-free tail).
2. **`Case B`, `s_2 = 1`, tail non-empty, `s + L < t_1` (both `31 nmid L` and `31 | L`):**
   - Budget: `S_32 <= E_1 + D_2 + L <= 2*(E_1 + D_2)`, `X_B <= 3*E_1 + 4*D_2` (`ed2b = 30 + (31/6)*(1 - p_lo)/p_lo`), giving `r_caseb = 3.853273e-7`.
   - `r32_rem` abort: because `s_2 = 1`, `E_1 < L < E_1 + D_2` leaves at most `D_2` values of `L` (`<= floor(D_2/31) + 1` per residue `d`), and `S_32 < 2*(E_1 + D_2)`. Partitioning `K_1` into `n_buck = 256` monotone buckets over `[0, k1_hi)` with exact `Geom_0` truncated expectation for `D_2` (plus `6*p_hi/om6_p` and 6-residue decay for `31 | L`) yields **`p32_caseb = 1.168807e-13`**.
   - `r33_rem` abort: `p33`.
3. **`31 | L`, `s_2 = 1`, non-DP-free, tail non-empty, Case A (`s + L >= t_1`):**
   - Budget: `U = [s]`, `S_32 = D_3`, `S_33 = 2*D_2`; pure-integer Q256 MGF `mgf_31_q = 0x100165641f5862b66a491093ad6075023f42ef7c39d7314c5395e91139e927159 < mgf_q = 0x1001dac4ce53824c468c3cccca44107840f7d91920cc72080de656cf15fba0375` (strictly dominated by `e_budget`).
   - `r32_rem` abort: `S_32 = D_3 <= 30 + 31*K_3` gives **`p32_31L = 5.879283e-105`**.
   - `r33_rem` abort: `p33`.
4. **DP-free tail (`mu > 0`), `s_2 = 1` (both `31 nmid L` and `31 | L`):**
   - Budget: `x0_save` sets `s = 0` (`D_2 = mu`), `X <= 3*E_1 + 4*mu + G_3`, giving `e_notail = 3.331777e-8` (`ed2b` const `30`).
   - `r32_rem` abort: `S_32 <= 2*E_1 + 2*mu + G_3` across disjoint coin sets `[0, mu)`, `[mu, t_1)`, `(t_1, L]`; 3-way split (`mu > 28/th_lo`, `G_3 > 28/th_lo`, `2*E_1 > (R32 - 84)/th_lo`) with exact `L`-count `floor(B/31) + 1` per residue gives **`p32_notail = 8.557795e-11`**.
   - `r33_rem` abort: `S_33 = 2*mu > R33 / th_lo` gives **`p33_notail = 5.766193e-13`**.
5. **`Case A`, `s_2 = 1` (`q = 1, s_1 = 0`), `31 nmid L`, tail non-empty, `s + L >= t_1`:**
   - Pure-integer Q256 2-state Markov chain across **all 930 `(d, mu_mod)` pairs** (with `m_out1` cross-checked against continuous exact `m1_cont`): worst pair `(25, 19)`, `mgf_q = 0x1001dac4ce53824c468c3cccca44107840f7d91920cc72080de656cf15fba0375`, **`mgf_ub = 1.000452774785317`**, **`K_mgf = 11.956225`** (`<= 12.5`).
   - `r32_rem` abort: pure-integer Q256 Chernoff at exact power-of-2 shift `alpha = th_lo_q >> 2` (`R32 = 240`): `m32_q = 0x771c71c720ab066638e3d9d108fbb32f2bea626aafe17f11abe591cb3b96e1de4`, **`p32_A = 6.518736e-26`**.
   - `r33_rem` abort: **`p33 = 3.045996e-8`**.

### 6.4 Derivation of `<= X / N` Residual Weight & Complete 16-Row Failure Budget

Fixing `(L = l, E_2 = e_2, t_2 = m)` uniquely pins `mu = m - l - e_2`, requiring `m - e_2` distinct iterates plus one specified edge (`Pr <= 1/N`). Summing `1[m + X > B]` over `m <= B` counts at most `X` values of `m`, giving `Pr[t_2 <= B, t_2 + X > B, L = l | E_2 = e_2] <= X / N` unconditionally. Appendix A enforces an exact 16-row key-set completeness assert (`EXPECTED_SEC64_ROWS`) so omitting any row (including any of the 5 `p32_*` rows or `p33_notail`) fails immediately. Every printed row below is rounded outward (up):

| Term | Mechanism / Guard | Certified Upper Bound |
| --- | --- | ---: |
| `e_budget` | `exp(-B(B+1)/(2N)) * mgf_ub` (Case A `t_2+X>B`, incl. `31 \| L` Q256 dom.) | `0.609988420025638559892` |
| `e_cyc_31` | `31 \| L` DP-free cycles (`(S_cyc+2)/N` Riemann sum) | `0.000001047512142468765` |
| `e_cyc_gen` | `31 nmid L` DP-free cycles (`(S_cyc+2)/N` Riemann sum) | `0.000006285072854812590` |
| `r_s2ge2` | `s_2 in 2..19`, `31 nmid L` (all `q>=2` & `q=1,s_1>=1`, `ed2` const `30`) | `0.000002599066704630645` |
| `r_caseb` | `Case B` (`s+L<t_1`, zero `R_buf`, `ed2b` const `30`) | `0.000000385327293174835` |
| `e_notail` | DP-free tail `mu>0` (`x0_save` `s=0`, `t_2+X>B`, `ed2b` const `30`) | `0.000000033317773470005` |
| `e_ov` | `MCAP = 27056` overflow (`tab_t = 16`) | `0.000000112535174719260` |
| `p32_A` | `Case A` `S_32 > r_s32` (`R32=240`, Q256 `m32_q * exp(-60)`) | `0.000000000000000000001` |
| `p32_s2ge2` | `s_2 in 2..19`, `31 nmid L`, `S_32 > r_s32` (`DEAD_MAP[s_2-1]`, `D2_CUT=28`) | `0.000000001446797792984` |
| `p32_caseb` | `Case B` `s_2=1`, `31 nmid L` & `31 \| L`, `S_32 > r_s32` (`n_buck=256` UB) | `0.000000000000116880700` |
| `p32_31L` | `31 \| L` non-DP-free Case A, `S_32 = D_3 > r_s32` (`om6^{nb_31}`) | `0.000000000000000000001` |
| `p32_notail` | DP-free tail `mu>0`, `s_2=1`, `31 nmid L` & `31 \| L`, `S_32 > r_s32` | `0.000000000085577945923` |
| `p33` | All non-DP-free-tail branches, `S_33 = 2*D_2 > r_s33` (`R33=36`) | `0.000000030459959489426` |
| `p33_notail` | DP-free tail `mu>0`, `S_33 = 2*mu > r_s33` (`R33=36`) | `0.000000000000576619312` |
| `e_tail0` | Zero tail (`mu = 0`, `B / N`) | `5.8467e-39` |
| `e_misc` | `D_all > 10^6` (`exp(-2.67e6)`), `H3 > H3_CAP` (`exp(-200)`), `128` rej. draws (`2^-128`) | `1.0000e-27` |
| **Total failure** | `sum(16 rows)` | **`<= 0.609998920000`** |
| **Success** | `1 - total_failure` | **`>= 0.390001080000`** |

Margins: **`+1.085149e-6`** over `0.39` and **`+8.514939e-8`** over declared `success_probability = 0.390001`.

## 7. Exact Operation Ledger and Normalized Score (`C(56) = 1392`)

| Component | Exact Formula | Exact Integer Operations |
| --- | --- | ---: |
| `walk_ops` | `B_blocks * (31 * 806 + 10)` (`R_REM = B`, pre-pays `806`/eval) | `136469016328225796573179444706776780054296` |
| `rec_ops` | `4 * r_s32 + 5 * r_s33` (`R32=240, R33=36`) | `7382243535376647060201303322379182187` |
| `hit_ops` | `12 * (h3_cap + 1)` (`h3_cap = 5212803092296896376830421889991`) | `62553637107562756521965062679904` |
| `table_ops` | `(MCAP + 1) * (25 * MCAP + 120) + 100 * MCAP + 4 * (MCAP + 1)` | `18307415468` |
| `fixed_ops` | `init + INV5 (x6) + ref_digest (x2) + 128 rej. + Method A dispatch` | `10000000` |
| `prep_ops` | Offline derivation (`preprocessing_log2 = 50`) | `1125899906842624` |
| **`total_ops`** | **Exact sum** | **`136476398634314810327802403657982446174479`** |

- `log2(total_ops / 1392) = 126.20475988 <= 126.20477` (claimed ceiling **`126.20477`**).
- Conservative `total_ops_rp = 136477090484642743758902103338701283748099` (`log2 = 126.20476719 <= 126.20477`).
- Resident memory: `1047968` B `<= 1,048,576` B (`608` B real post-alignment spare, `memory_log2_bytes = 20.0`), **`normalizedTimeMemoryLog2 = 126.20477`**.

## 8. Limitations, Sensitivity, and Related Work

- Classical `~2^126.20`-compression bound; no full collision is constructed. Relies on `H-WALK-UNIF` (Section 5) and `orchard-field-ram-v2` unified `R_REM = B` accounting (matching `83986b49` and `69ebf19c`, Section 6.2).
- Compared to `83986b49` (`126.20526`), `C = 1` + Method A eliminates `e_tag`, `CKPT`, and `Step 3.1`, reducing `K_mgf` from `53.60` to **`11.96`** (`-0.00050` b exact, `-0.00049` b claimed ceiling even after raising `R32` from `74` to `240`).
- Compared to `v4`, `v5` closes all four identified gaps: (1) closes `p32` across all five partition branches (`p32_A`, `p32_s2ge2`, `p32_caseb`, `p32_31L`, `p32_notail`) plus `p33_notail` and `r_s2ge2` with `R32 = 240`, `DEAD_MAP[1..18]`, bucketed `Case B`, and 16-row `EXPECTED_SEC64_ROWS`; (2) assembles, round-trip decodes, and executes **all `26992 / 26992` (`100.00%`) VM instructions** with `256 / 256` `VM == REF` `stsub0` parity inside `experiments/exp_r56_v5_step.py`; (3) documents and executes `x0_save` + `ma_sentinel_x0` including the explicit `iv < 0 -> (s_cur = 0, R0 = x0_save)` fallback on `mode = 4` (Case A, Case B `iv < 0`, `it1 == 0`, and `mu == 0` `ABORT`); and (4) replaces `12 -> 30` in `ed2` and `ed2b`.
- Lineage: builds on `027d1f71`, `69ebf19c`, and `83986b49` (all declared in dependencies).

## Appendix A: Archival Standalone Verification Script

```python
# Standalone pure-stdlib Python 3.12 verification script for poseidon-orchard-r56-prefix-v1 (v5).
# Recomputes: (1) full section inventory INSTR_COUNTS (26992 total) and 32-bit ISA field widths
# (full 26992/26992 = 100% binary encode/decode round-trip and 256/256 VM==REF parity run in
# experiments/exp_r56_v5_step.py), (2) memory alignment incl. x0_save (608 B spare), (3) pure-integer
# Q256 2-state Markov Method A bound across ALL 930 (d, mu_mod) pairs + 31|L domination + m_out1
# continuous guard, (4) exhaustive DEAD_MAP[1..18] (max_s_to_2==18), (5) complete 16-row probability
# budget covering p32 across ALL 5 partition branches (p32_A, p32_s2ge2, p32_caseb, p32_31L, p32_notail)
# plus p33_notail and r_s2ge2 with exact key-set assert, and (6) exact integer ledger & counterfactual.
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
RSTAR = {d: [r for r in S31 if (r + d) % 31 in S31_SET][0] for d in range(1, 31)}
assert sorted((r - 31) % 31 for r in S31) == list(S31)
DEAD_MAP = {
    s: min(sum(1 for r0 in range(31) if sum(1 for j in range(s + 1) if (r0 + j * d) % 31 in S31_SET) >= 2)
           for d in range(1, 31))
    for s in range(1, 19)
}
assert [DEAD_MAP[s] for s in range(1, 19)] == [1, 3, 4, 6, 9, 10, 12, 15, 17, 20, 22, 24, 25, 27, 28, 29, 30, 31]
for _d in range(1, 31):
    for _r in range(31):
        assert sum(1 for _j in range(19) if (_r + _j * _d) % 31 in S31_SET) >= 2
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
ALIGN_TARGET = 26992
INSTR_COUNTS = {"alignment_reserve_code": 4, "dp_hit_handler": 91, "h3w_stubs_x2": 24, "halt_and_abort_stubs": 1, "init_and_sample_x0": 10, "method_a_scan": 108, "ref_digest_verify": 88, "step33_lockstep": 19, "stsub0_inplace_r0": 807, "stsub1_inplace_r1": 807, "w_to_msg_inv5_loop": 36, "walk_31_field_ops": 24986, "walk_31_filter_2x3and": 8, "walk_31_loop_ctrl": 3}
total_instrs = sum(INSTR_COUNTS.values())
code_bytes = total_instrs * 4
DATA_WORDS = {"step_consts_rom": 324, "helper_consts_rom": 54, "ref_poseidon_rc_mds_rom": 201, "working_registers": 32, "scratch_and_stack": 16, "x0_save": 1}
data_bytes = sum(DATA_WORDS.values()) * 32
MCAP = 27056
idx_hi_words = (MCAP + 15) // 16
table_bytes = (MCAP + idx_hi_words) * 32
total_mem = code_bytes + data_bytes + table_bytes
assert total_instrs == ALIGN_TARGET and code_bytes == 107968 and code_bytes % 32 == 0
assert data_bytes == 20096 and data_bytes % 32 == 0
assert table_bytes == 919904 and table_bytes % 32 == 0
assert total_mem == 1047968 and MEM_CAP - total_mem == 608
assert INSTR_COUNTS["walk_31_field_ops"] == 31 * 806 and INSTR_COUNTS["walk_31_filter_2x3and"] == 8
assert INSTR_COUNTS["stsub0_inplace_r0"] == 807 and INSTR_COUNTS["stsub1_inplace_r1"] == 807
assert INSTR_COUNTS["h3w_stubs_x2"] == 24 and INSTR_COUNTS["method_a_scan"] == 108
assert INSTR_COUNTS["init_and_sample_x0"] == 10 and INSTR_COUNTS["alignment_reserve_code"] == 4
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
def geom0_tail(p, k):
    om_ = Decimal(1) - p; pr_ = om_ ** k
    return pr_, (Decimal(k) + om_ / p) * pr_

# 3. Pinned parameters, overflow, packing, MGF, m_out1 guard, 16-row completeness & ledger
TAB_T, D_CAP, R32, R33, D2_CUT = 16, 1000000, 240, 36, 28
B = 169248660032605204583475867575215241691
B_BLOCKS = 5459634194600167889789544115329523926
DELTA = 23096481521487610459216073756073818764298912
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
assert p_lo_q == 0x42489d5e4e345a88e715bd7d1f62ab37de984 and p_hi_q == 0x42489d5e4e345a88e715bd7d1f62ab3c33079
assert th_lo_q == 0xcd43f7d9b860101b91cfb628a34212396700 and u_q == 0x1fd506cca49f60628b63450e3b842e76d

m0_q, m1_q = q_m_out(p_lo_q, p_hi_q, u_q)
eu_q, e2u_q = q_eu(u_q), q_eu(2 * u_q)
mgf_q = max(q_markov(d, mm, p_lo_q, p_hi_q, eu_q, e2u_q, m0_q, m1_q) for d in range(1, 31) for mm in range(31))
assert m0_q == 0x1000771c3df5c6cb5642e0878588c5dd275c189a24933f5bf9fc50579502a1fe3 and m1_q == 0x10008af6e448a471f8b147ee28ee33c8e6cc8073928f96f48756f8466b46aec47 and mgf_q == 0x1001dac4ce53824c468c3cccca44107840f7d91920cc72080de656cf15fba0375
# Explicit pure-integer Q256 domination certificate for 31 | L non-DP-free Case A
e1_31_q = q_mu(q_eu(30 * u_q), q_du(p_lo_q, Q1 - q_mu(Q1 - p_lo_q, q_eu(31 * u_q))))
mgf_31_q = q_mu(q_mu(e1_31_q, q_max_gap(p_lo_q, u_q)), q_max_gap(p_lo_q, 2 * u_q))
assert mgf_31_q == 0x100165641f5862b66a491093ad6075023f42ef7c39d7314c5395e91139e927159 and mgf_31_q < mgf_q

# Case A p32_A in pure-integer Q256
a32_q = th_lo_q >> 2
mg32_q = q_max_gap(p_lo_q, a32_q); ea32_q = q_eu(a32_q)
m32_q = max(q_markov(d, mm, p_lo_q, p_hi_q, Q1, ea32_q, mg32_q, q_mu(mg32_q, mg32_q)) for d in range(1, 31) for mm in range(31))
assert m32_q == 0x771c71c720ab066638e3d9d108fbb32f2bea626aafe17f11abe591cb3b96e1de4
p32_A = q_dec(q_mu(m32_q, q_enu((R32 * Q1) >> 2)))

p_lo, p_hi, th_lo = q_dec(p_lo_q), q_dec(p_hi_q), q_dec(th_lo_q)
# m_out1 continuous exact cross-check
_u_d = q_dec(u_q); _a3 = (Decimal(31) * _u_d / 2).exp(); _cf = (Decimal(90) * _u_d).exp()
_t1c = p_lo / (Decimal(1) - (Decimal(1) - p_lo) * _a3)
_t2c = ((Decimal(1) - p_hi) ** 5) * p_lo / (Decimal(1) - (Decimal(1) - p_lo) * (Decimal(1) - p_hi) * _a3)
_m1c = q_dec(m0_q) + (q_dec(q_max_gap(p_lo_q, u_q)) - Decimal(1)) * _cf * (_t1c - _t2c)
assert q_dec(m1_q) >= _m1c and m1_q >= m0_q

om = Decimal(1) - p_lo
om6 = om ** 6
om6_p = Decimal(1) - om6
assert om6 / om6_p <= Decimal(1) / (6 * p_lo)
mgf_ub = q_dec(mgf_q)
n_b33 = int((Decimal(R33) / (2 * th_lo) - 30) // 31)
p33 = 2 * (om ** (6 * n_b33))
e_ov = (-Decimal(TAB_T)).exp()
nb = 256
s_cyc = sum((-(Decimal(B * j) / nb) * (Decimal(B * j) / nb - 1) / (2 * Decimal(N))).exp() for j in range(nb)) * Decimal(B) / nb + Decimal(2)
e_cyc_31 = (s_cyc / Decimal(N)) * om6 / om6_p
e_cyc_gen = (s_cyc / Decimal(N)) * om / p_lo

# RANK 4: exact constant 30 in ed2 and ed2b (matching _acc * 6 <= 31 * _rem + 30 * 6)
ed2 = Decimal(1) / th_lo + Decimal(30)
r_s2ge2 = (Decimal(30) / Decimal(N)) * (Decimal(51 * 31) * om / (p_lo ** 2) + (Decimal(51) * Decimal("15.5") + 3 * ed2) / p_lo)
ee1 = Decimal(30) + Decimal(31) * om / p_lo
ee1s = Decimal(30) ** 2 + 2 * 30 * 31 * om / p_lo + Decimal(31 ** 2) * om * (2 - p_lo) / (p_lo ** 2)
ed2b = Decimal(30) + (Decimal(31) / 6) * om / p_lo
ed2bs = Decimal(30) ** 2 + 2 * 30 * (Decimal(31) / 6) * om / p_lo + (Decimal(31) / 6) ** 2 * om * (2 - p_lo) / (p_lo ** 2)
r_caseb = (3 * ee1s + 7 * ee1 * ed2b + 4 * ed2bs) / Decimal(N)
sum_1 = Decimal(31) / om6_p
sum_m = Decimal(31) * (Decimal(31) * om6 / (om6_p ** 2) + Decimal(15) / om6_p)
e_notail = (sum_1 * (3 * ee1 + ed2b) + 4 * sum_m) / Decimal(N)

# Remaining 4 p32 branches + p33_notail (RANK 1)
c_d2 = Decimal(D2_CUT) / th_lo
pr_d2_cut = om6 ** int(c_d2 // 31)
p32_s2ge2 = Decimal(0)
for _s2 in range(2, 20):
    _qd = om ** DEAD_MAP[_s2 - 1]
    p32_s2ge2 += (Decimal(30) * s_cyc / Decimal(N)) * pr_d2_cut / (Decimal(1) - _qd)
    _thr = Decimal(R32 - D2_CUT) / (Decimal(_s2 + 1) * th_lo)
    _kr = max(0, int(((_thr - 30) / 31).to_integral_value(rounding=ROUND_CEILING)))
    p32_s2ge2 += (Decimal(30) * s_cyc / Decimal(N)) * (_qd ** _kr) / (Decimal(1) - _qd)

c_tot = Decimal(R32) / (2 * th_lo)
k1_hi = max(0, int(((c_tot - 30) / 31).to_integral_value(rounding=ROUND_CEILING)))
ed2_mean = Decimal(30) + Decimal(31) * om6 / om6_p
n_buck = 256
cb_gen = (p_hi / p_lo) * (ed2_mean + 30) * (om ** k1_hi)
f31 = Decimal(6) * p_hi / om6_p
cb_31 = f31 * (ed2_mean / 31 + 1) * (om6 ** k1_hi)
for _j in range(n_buck):
    _ka = (k1_hi * _j) // n_buck; _kb = (k1_hi * (_j + 1)) // n_buck
    if _kb <= _ka: continue
    _dn = max(Decimal(0), c_tot - Decimal(31) * (_kb + 1))
    _k2r = max(0, int(((_dn - 30) / 31).to_integral_value(rounding=ROUND_FLOOR)))
    _pd2, _ek2 = geom0_tail(om6_p, _k2r)
    cb_gen += (p_hi / p_lo) * ((om ** _ka) - (om ** _kb)) * (60 * _pd2 + 31 * _ek2)
    cb_31 += f31 * ((om6 ** _ka) - (om6 ** _kb)) * ((30 * _pd2 + 31 * _ek2) / 31 + _pd2)
p32_caseb = (Decimal(B) / Decimal(N)) * (cb_gen + cb_31)

nb_31 = max(0, int(((Decimal(R32) / th_lo - 30) / 31).to_integral_value(rounding=ROUND_FLOOR)))
p32_31L = om6 ** nb_31
l_cnt = Decimal(B // 31 + 1)
wt_nt = (sum_1 / Decimal(N)) * (Decimal(30) * l_cnt * (p_hi / p_lo) + l_cnt * f31)
nb_mu = int((Decimal(28) / th_lo) // 31)
k1_nt = max(0, int(((Decimal(R32 - 84) / (2 * th_lo) - 30) / 31).to_integral_value(rounding=ROUND_FLOOR)))
p32_notail = wt_nt * (om6 ** nb_mu + om6 ** nb_mu + om ** k1_nt)
p33_notail = wt_nt * (om6 ** max(0, int((Decimal(R33) / (2 * th_lo)) // 31)))

e_tail0 = Decimal(B) / Decimal(N)
mu_all = (Decimal(B) * Decimal(6) / Decimal(31) + 6) * p_hi
assert -(Decimal(D_CAP) * (Decimal(D_CAP) / mu_all).ln() - (Decimal(D_CAP) - mu_all)) < -100
z_zero = 254 - DELTA.bit_length()
p3_plus = (Decimal(7) / Decimal(8)) ** z_zero + 3 * Decimal(PRIME - (1 << 254)) / Decimal(PRIME)
mu_h3 = Decimal(2 * B_BLOCKS) * p3_plus
h3_cap = int((mu_h3 + 20 * (mu_h3 + 100).sqrt() + 100).to_integral_value(rounding=ROUND_CEILING))
assert h3_cap == 5212803092296896376830421889991
assert -(Decimal(h3_cap) * (Decimal(h3_cap) / mu_h3).ln() - (Decimal(h3_cap) - mu_h3)) < -100
e_budget = (-(Decimal(B * (B + 1)) / (2 * Decimal(N)))).exp() * mgf_ub

EXPECTED_SEC64_ROWS = (
    "e_budget", "e_cyc_31", "e_cyc_gen", "r_s2ge2", "r_caseb", "e_notail", "e_ov",
    "p32_A", "p32_s2ge2", "p32_caseb", "p32_31L", "p32_notail",
    "p33", "p33_notail", "e_tail0", "e_misc",
)
sec64_rows = {
    "e_budget": e_budget, "e_cyc_31": e_cyc_31, "e_cyc_gen": e_cyc_gen,
    "r_s2ge2": r_s2ge2, "r_caseb": r_caseb, "e_notail": e_notail, "e_ov": e_ov,
    "p32_A": p32_A, "p32_s2ge2": p32_s2ge2, "p32_caseb": p32_caseb, "p32_31L": p32_31L, "p32_notail": p32_notail,
    "p33": p33, "p33_notail": p33_notail, "e_tail0": e_tail0, "e_misc": Decimal("1e-27"),
}
assert len(sec64_rows) == 16 and tuple(sec64_rows.keys()) == EXPECTED_SEC64_ROWS and all(v >= 0 for v in sec64_rows.values())
total_fail = sum(sec64_rows.values())
p_succ = Decimal(1) - total_fail
assert p_succ >= Decimal("0.390001080000") and total_fail <= Decimal("0.609998920000")
assert p32_s2ge2 >= Decimal("1e-9") and p32_notail >= Decimal("1e-11") and p32_caseb >= Decimal("1e-13") and p33_notail >= Decimal("1e-13")
assert ed2 - Decimal(1) / th_lo == Decimal(30) and ed2b - (Decimal(31) / 6) * om / p_lo == Decimal(30)

r_s32 = int((Decimal(R32) / th_lo).to_integral_value(rounding=ROUND_CEILING))
r_s33 = int((Decimal(R33) / th_lo).to_integral_value(rounding=ROUND_CEILING))
assert r_s32 == 1554156533763504644252905962606143618 and r_s33 == 233123480064525696637935894390921543
walk_ops = B_BLOCKS * (31 * 806 + 10)
rec_ops = 4 * r_s32 + 5 * r_s33
hit_ops = 12 * (h3_cap + 1)
table_ops = (MCAP + 1) * (25 * MCAP + 120) + 100 * MCAP + 4 * (MCAP + 1)
fixed_ops = 10000000
total_ops = walk_ops + rec_ops + hit_ops + table_ops + fixed_ops + PREP
total_ops_rp = total_ops + 12 * ((r_s32 + r_s33) // 31 + 1)
assert total_ops == 136476398634314810327802403657982446174479 and total_ops_rp == 136477090484642743758902103338701283748099
norm_dec = (Decimal(total_ops) / Decimal(C56)).ln() / Decimal(2).ln()
norm_rp_dec = (Decimal(total_ops_rp) / Decimal(C56)).ln() / Decimal(2).ln()
assert norm_dec <= Decimal("126.20477") and norm_rp_dec <= Decimal("126.20477")
total_ops_unsh = walk_ops + 810 * r_s32 + 811 * r_s33 + hit_ops + table_ops + fixed_ops + PREP
norm_unsh_dec = (Decimal(total_ops_unsh) / Decimal(C56)).ln() / Decimal(2).ln()
assert norm_unsh_dec.quantize(Decimal("0.00001")) == Decimal("126.21991")
h3_cap_2 = int((2 * mu_h3 + 20 * (2 * mu_h3 + 100).sqrt() + 100).to_integral_value(rounding=ROUND_CEILING))
d_p3_bits = (Decimal(total_ops + 12 * (h3_cap_2 - h3_cap)) / Decimal(total_ops)).ln() / Decimal(2).ln()
assert d_p3_bits <= Decimal("1e-9")
print("OK total_mem=", total_mem, "spare=", MEM_CAP - total_mem, "P_succ=", f"{p_succ:.12f}", "p32_sum=", f"{p32_A+p32_s2ge2+p32_caseb+p32_31L+p32_notail:.3e}", "norm=", f"{norm_dec:.8f}", "unsh=", f"{norm_unsh_dec:.5f}", "d_p3=", f"{d_p3_bits:.11f}")
```
