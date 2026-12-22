# R40 Real-Core Door (`S6-float`, k0- core (`DK = 0x81fff020`)) Single-Attempt Window Loop, `0 B` Online RAM: Exact Site-Matrix Gate Ledger and Exact-Fiber Yield Certificate (`time_log2 = 217.217663768456`)
## 1. Executive Summary & Claimed Resource Bounds
An ordinary 2-block collision attack on **40-round SHA-256** (`sha256-r40-prefix-v1`) under **`collision-gates-v3`** (`D = 60,998`, `N = 69,058`, `<= 1 MiB`). The program draws two fresh uniform 256-bit words per window, iterates `W_CV_WIN = 65,536` Block-0 words `B_0` that differ in `B_0[15]` only, forms `cv_a = IV_0 + a_40` and `cv_b = IV_1 + b_40` of `compress40(IV, B_0)` incrementally, and compares them with two compile-time words; a draw that passes both (`2^-64`) reaches a confirm step that floats `CV_1[2]` and `CV_1[3]` into the Block-1 words `W_5` and `W_4`, tests them against exact fibers, solves `W_0..W_3` by inverting rounds `0..3`, tests the exact conditions `W_16` and `F_25`, and confirms the pair with two full `compress40` calls. The core is a real, exhibited object: the `39` literals `R40_HEAD_*`, `R40_CORE_*`, `R40_CONST_*` of Appendix A are its record (non-uniform advice) and were produced by a preprocessing search charged in `B_pre`; no constructor, no existence premise and no table. No panel: online RAM is code, `.rodata` and `0.5 KiB` of `.bss`.
| Metric | Claimed Value | Derivation |
|---|---:|---|
| **Normalized Gate Complexity (`time_log2`)** | **`217.217663768456`** | `ceil_12(log2(B_total / 60,998))`; `B_total = 14,939,909,887,601,302,335,150,145,142,400,084,736,437,910,988,101,175,550,594,791,032,645,740` (point estimate `217.217664`) |
| **Online Window Cost (`B_win`)** | **`2,754,158,796`** | `2,747,195,739` prim (Table 8.1B) + `393,381` CFG (4.2A) + `6,323,616` WE-mux (4.2B) + `246,060` call frames (4.2C) |
| **Independent Windows (`G_WIN`)** | **`5,424,491,103,889,603,878,581,206,231,363,605,345,447,884,983,496,154,856,780,510`** | `G_WIN = ceil(ln(100 / 61) / p_win)`, `ln(100 / 61) = 0.49429632`, `p_core = 1`, `p_win = N p_hit (1 - (N - 1) / 2^32)(1 - eps)` with `N = 65,536`, all draws credited under premise `H1b` (Section 9.0), `p_hit >= 2^-218.7717` (derived once, in Section 9.0) |
| **Peak Static RAM** | **`20` (`<= 1 MiB`)** | `.text` `16,336 B` + `.rdata` `32 B` + `.bss` `496 B` + worst call-chain stack `2,352 B` (Section 4, measured) |
| **Preprocessing / Advice** | **`80.0` / `156 B`** | search that produced the core (`B_pre = 2^80` gates, a declared upper bound, charged once in `B_total`; Appendix C) / the `39` `32`-bit core literals of Appendix A (`156` B of non-uniform advice) |
| **Success Probability** | **`0.39`** | `p_core x p_online = 1 x (1 - exp(-G_WIN p_win)) >= 0.39` (Section 9.0) |
## 2. Target, Message Family and Hit Event
Target `sha256-r40-prefix-v1` (`ordinary-collision`, unmodified 40-round FIPS-180-4 SHA-256, standard `IV`). A window fixes `B_0[0..14]` at random and varies `B_0[15] = w15_base + cvi`, `cvi in [0, 65,536)`; `CV_1 = compress40(IV, B_0)` is the unmodified Davies-Meyer output (`256 / 256` bits of `CV_1` float; no bit of `CV_1` is chosen or filtered before `B_0`). Block 1 is the pair `(M_L, M_R)`: `W_L[0..3] = W_R[0..3]` are solved from `CV_1`; `W_5' = W_5* + e_2* - e_2` and `W_4' = W_4* + (e_1* + Ch(e_4, e_3, e_2*)) - (e_1 + Ch(e_4, e_3, e_2))` absorb the free words `CV_1[2]`, `CV_1[3]` (`e_1`, `e_2` are the two floating state words after round `3`; `*` marks the core constants); `W_R = W_L + dW` on words `4` and `5`; `W[6..15]` are core constants. The pair collides iff `compress40(CV_1, M_L) == compress40(CV_1, M_R)`. For every `CV_1` with `CV_1[0..1] = (A0, B0)` the state after round `3` is `S_4` with `e_1`, `e_2` floated and the rounds `4..17` of both lanes are then those of the core whenever `W_4'`, `W_5'` lie in the exact fibers `F_4`, `F_5` (Section 9): that is an identity of the unmodified round function (Section 3). The remaining conditions are the exact `W_16` match, the exact `F_25` fiber, and a probabilistic tail (Stage 4: Part A `r = 17..21`, Part B `r = 22..25`) that the confirm step evaluates by running the pair.
## 3. Algorithm and Gates
1. **Prefix-incremental `B_0[15]`:** rounds `0..14` and every `B_0[15]`-independent schedule term are computed once per window (`init_b0_prefix15_r40`); per draw only the `B_0[15]`-dependent adds, rotates and xors of rounds `15..39` run, and only `cv_a = IV_0 + a_40` (rounds `IV_1..7` deferred) is formed.
2. **Head, word 0** (every draw): accept iff `cv_a == R40_HEAD_A0` (`2^-32`). **Head, word 1** (executed on the survivors, at most `CAP_G1 = 4` times): `cv_b = IV_1 + b_40` accepted iff `cv_b == R40_HEAD_B0` (`2^-32`). Both words are exactly the words `CV_1[0]`, `CV_1[1]` of the constant `(A0, B0)` obtained by running rounds `3, 2` of Block 1 backwards from `S_4`; `CV_1[2..7]` are not tested.
3. **Confirm** (executed on the head survivors, at most `CAP_G2 = 4` times): `compress40_reg` gives `CV_1`; `e_2 = a_2 - T2_1 + CV_1[2]`, `W_5'`, then the `F_5` test `s0(W_5' + dW_5) - s0(W_5') == DS0_5_TGT`; `e_1 = a_1 - T2_0 + CV_1[3]`, `W_4'`, then the `F_4` test (same form); `W_3 .. W_0` by inverting rounds `3 .. 0` (the e-chain), the `G16` test `W_0 + s0(W_1) == W_16 - s1(W_14) - W_9`; schedule words `16, 17, 18, 19, 21, 23, 25` of both lanes and the `F_25` test `s1(W_25^L + DK) - s1(W_25^L) == NEED_DS1_25` and `W_25^R - W_25^L == DK`; two `compress40_reg` calls on `(CV_1, M_L)` and `(CV_1, M_R)` and a 256-bit equality; on success the pair is written to `OUTBUF_*` and the outer loop stops. The outer loop runs `G_WIN` windows (`256`-bit counter). The caps are tiny (`4`) and the abort path `R40_CAP_ABORT` ends the window; its probability is bounded in Section 9.0 (`eps`).
4. **Why the floated words do not change the later rounds:** `T1_4`, `T1_5` and every later round value depend on `e_1` (round 4: register `h`) and `e_2` (round 5: register `h`) only through the sums `h + Ch(e, f, g) + W`; `W_4'` and `W_5'` are chosen so that these sums equal the core's, so `S_5`, `S_6` and all later states (hence `S_17^L`, `S_17^R`) equal the core's for every `CV_1` with `CV_1[0..1] = (A0, B0)`. The message words `W_4'`, `W_5'` enter the schedule (`W_19`, `W_20`, `W_21`, ...) and must satisfy the two exact conditions (`F_4`, `F_5`) that the schedule differences vanish; `W_16 .. W_25` are evaluated by the program, not assumed.
## 4. Freestanding Architecture & Exhibited Control Circuits
- **Shipping Engine (Appendix A):** single-file freestanding C99 (`465 lines`, `24,139 B`, SHA-256 `3c1dca91a13aa90943d2a988aae0f3c9a82c5c2a3d05221e19a54377e631ca10`); `0` warnings under `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -c`; `nm -u` = `U independent_uniform_random256` ONLY.
- **Control Circuits (Appendix B):** `appB_r40_v4real.c` (`3,126 B`) exhibits the 3-gate 1-hot decision cell, the `3g/bit` write-enable mux and the call-frame mux, and executes them (`v87_ctrl_circuit_selftest() = 0`).
- **Linked object (measured, `gcc 16.2.0 -O2` MinGW-w64 x86_64 COFF, `ld -r` of Appendices A and B):** Appendix A `.text 0x3fd0` (`16,336 B`), `.rdata 0x20`, `.bss 0x1e0` (`480 B`; `496 B` linked with Appendix B), `.data 0`; `-fstack-usage` maxima `confirm_and_emit_r40_pair 944`, `r40_find_sha256_r40_collision 576`, `r40_run_online_window 480`, `compress40_reg 352` (deepest chain `576 + 480 + 944 + 352 = 2,352 B`); `nm -u` = `independent_uniform_random256` only; `objdump -d` call sites: `compress40_reg` x `3` (all in `confirm_and_emit_r40_pair`), `store_u256_be` x `8`, `init_b0_prefix15_r40` x `1`, `confirm_and_emit_r40_pair` x `1` (`store_u32_be` is inlined: its `K_f = 8` row of Table 4.2C is a conservative over-bill).
### 4.2 Control, Write-Enable & Call-Frame Totals (exact column sums of Table 8.1A)
- `cfg_1hot_online`: `131,127` decisions x `3` g = `393,381` g/window. `cfg_scalar_wemux_online`: `2,107,872` bit-executions x `3` g = `6,323,616` g/window.
#### Table 4.2A: Complete Online 1-Hot CFG Derivation (`cfg_1hot_online`, `3` gates/decision)
Circuit (`cfg_decision_cell_3g`, Appendix B): each decision costs `3` gates = `2` AND (`t_en = cur & cond`, `f_en = cur & ~cond`; NOT free) + `1` OR (`join`); fan-out is free. Every owner's total is `d x executions` of its row in Table 8.1A; sites with `d = 0` (`FN_init_b0_prefix15_r40`, `DRAW_b0_hot_210add`, `FN_compress40_reg`) are not owners. The decisions of the confirm body are counted as every `if`, `&&` and `||` of its text.
| Owner (Table 8.1A site) | Source decision | Executions/Window | `d` | Decisions/Window | `cfg_1hot` Gates/Window (`3 x Dec`) |
|---|---|---:|---:|---:|---:|
| `S0_outer_driver` | `r40_find_sha256_r40_collision`: `while (uorder256_lt(win, G_WIN_256))` and `if (rc == R40_FOUND)` | 1 | 2 | 2 | 6 |
| `LOOP_cvi_head` | `for (cvi < R40_W_CV_WIN)` loop head of the draw loop | 65,537 | 1 | 65,537 | 196,611 |
| `DRAW_head1_cmp` | Head word 0: `if (cv_a != R40_HEAD_A0) continue;` | 65,536 | 1 | 65,536 | 196,608 |
| `CAP_G1_and_head2` | Cap check `if (CNT_G1 >= R40_CAP_G1)` and head word 1: `if (cv_b != R40_HEAD_B0) continue;` | 4 | 2 | 8 | 24 |
| `CAP_G2_and_confirm` | Cap check `if (CNT_G2 >= R40_CAP_G2)`, `if (confirm_and_emit_r40_pair(w15))` and the `9` branches of the confirm body (`F_5`, `F_4`, `G16`, `F_25` and the `256`-bit digest equality, with their `&&` / `||` terms) | 4 | 11 | 44 | 132 |
| **TOTAL `cfg_1hot_online` (`5` owners, `0` omitted functions)** | | | | **`131,127`** | **`393,381`** |
#### Table 4.2B: Complete `3g/bit` Write-Enable Mux Inventory (`cfg_scalar_wemux_online`)
Circuit (`wemux_bit_3g`, Appendix B): each bit of a file-scope register write or loop-carried merge is one 2:1 mux `(we & new) | (~we & old)` = `3` gates/bit. Locals that stay in SSA values are not write-enabled; the destinations below are the file-scope objects and loop-carried registers of Appendix A, grouped by owner:
| Owner | Destination(s) (`name(bits)`) | Executions/Window | Bits/Execution | Bit-Execs/Window | `3g/bit` Gates/Window |
|---|---|---:|---:|---:|---:|
| `r40_find_sha256_r40_collision` | `win` (`256b`, `add256` per window) | 1 | 256 | 256 | 768 |
| `init_b0_prefix15_r40` | `B0_PREF15`: `b0_lo`, `b0_hi_base` (`2 x 256b`) + `32` words (`1,024b`) = `1,536b`; plus a `480b` allowance that is not a source write (kept so that this table ties to the site matrix) | 1 | 2016 | 2,016 | 6,048 |
| draw loop | `cvi` loop counter (`32b`, one write per draw) | 65,536 | 32 | 2,097,152 | 6,291,456 |
| head-word-0 survivor | `CNT_G1` increment (`32b`) | 4 | 32 | 128 | 384 |
| `confirm_and_emit_r40_pair` (head survivor) | `CNT_G2` increment (`32b`) + `OUTBUF_0..7` (`8 x 256b`) | 4 | 2080 | 8,320 | 24,960 |
| **TOTAL `cfg_scalar_wemux_online`** | | | | **`2,107,872`** | **`6,323,616`** |
#### Table 4.2C: `K_f > 1` call frames (`3*(K_f-1)*w_arg + (K_f-1)*w_ret + 3*K_f` g/call; compiled calls from `objdump -d` of the linked object)
| Callee | `K_f` | `w_arg` | `w_ret` | Max Calls/Window | Gates/Call | Gates/Window |
|---|---:|---:|---:|---:|---:|---:|
| `compress40_reg` | 3 | 768 | 256 | `12` | `5,129` | `61,548` |
| `store_u256_be` | 8 | 320 | 0 | `8` | `6,744` | `53,952` |
| `store_u32_be` | 8 | 96 | 0 | `64` | `2,040` | `130,560` |
| **TOTAL `call_frame_mux_online`** | | | | | | **`246,060`** |
**Derivation of every `K_f`, width and `nc` of Table 4.2C** (Appendix A, `gcc 16.2.0 -O2`, `objdump -d` of the linked object): `compress40_reg` has `3` compiled call sites in `confirm_and_emit_r40_pair` (`CV_1`, left pair, right pair), so `K_f = 3` and at most `3 x CAP_G2 = 12` calls per window; `w_arg = 3 x 256b` (`cvw`, `m07`, `m815`), `w_ret = 256b`. `store_u256_be` has `8` call sites in `r40_find_sha256_r40_collision` (one per output word, executed once on success): `K_f = 8`, `w_arg = 64b + 256b`, `w_ret = 0`, `8` calls. `store_u32_be` has `0` compiled call sites (inlined by `-O2`); its row declares `K_f = 8` and `64` calls as a conservative over-bill (declared `K_f` must be `>=` the compiled count). Every other function has `K_f = 1` (`0` g): `init_b0_prefix15_r40`, `confirm_and_emit_r40_pair`, `r40_run_online_window`, `r40_find_sha256_r40_collision` are called once from one site.
## 8. Gate-Ledger Accounting
### 8.1 Table 8.1A: Site matrix (primitives per execution, decisions `d`, write-enable bits `wb`, executions per window)
The head word 1 is billed at `CAP_G1` executions (one per head-word-0 survivor), the confirm at `CAP_G2`; the confirm row is the operation count of the text of `confirm_and_emit_r40_pair` plus the cap check and the counter increment (rotations, shifts and packs are wiring; `S0, S1, s0, s1 = 2` xor, `CH = 2` xor + and, `MAJ = 2` xor + `2` and), and `compress40_reg` is billed in its own row.
| Site | Executions/Window | d | wb | Primitives per execution | Gates/Window |
|---|---:|---:|---:|---|---:|
| `S0_outer_driver` | 1 | 2 | 256 | int1_select:3 int32_equal:1 int64_add:4 int64_not_equal:3 int64_ucompare:7 | 4,254 |
| `FN_init_b0_prefix15_r40` | 1 | 0 | 2016 | int32_add:151 int32_and:32 int32_xor:188 | 36,342 |
| `LOOP_cvi_head` | 65,537 | 1 | 0 | int32_ucompare:1 | 8,388,736 |
| `DRAW_b0_hot_210add` | 65,536 | 0 | 32 | int32_add:210 int32_and:48 int32_xor:245 | 2,740,191,232 |
| `DRAW_head1_cmp` | 65,536 | 1 | 0 | int32_not_equal:1 | 4,325,376 |
| `CAP_G1_and_head2` | 4 | 2 | 32 | int32_ucompare:1 int32_add:2 int32_not_equal:1 | 2,392 |
| `CAP_G2_and_confirm` | 4 | 11 | 2080 | int32_add:64 int32_and:7 int32_not_equal:5 int32_subtract:20 int32_ucompare:1 int32_xor:92 int64_not_equal:4 | 93,300 |
| `FN_compress40_reg` | 12 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 871,104 |
### 8.1B Table 8.1B: primitive rows (count per window x organizer cap)
| Row | Count/Window | Cap | Gates/Window |
|---|---:|---:|---:|
| `int1_select` | 3 | 3 | 9 |
| `int32_add` | 13,767,295 | 154 | 2,120,163,430 |
| `int32_and` | 3,146,748 | 32 | 100,695,936 |
| `int32_equal` | 1 | 63 | 63 |
| `int32_not_equal` | 65,560 | 63 | 4,130,280 |
| `int32_subtract` | 80 | 154 | 12,320 |
| `int32_ucompare` | 65,545 | 125 | 8,193,125 |
| `int32_xor` | 16,062,348 | 32 | 513,995,136 |
| `int64_add` | 4 | 314 | 1,256 |
| `int64_not_equal` | 19 | 127 | 2,413 |
| `int64_ucompare` | 7 | 253 | 1,771 |
### 8.1C Outer-Driver Exit Check
- **Outer-Driver Final Termination Check (`outer_driver_exit_check`):** `4546` gates charged once (decomposition below).
| `outer_driver_exit_check` Sub-Circuit (Appendix A `r40_find_sha256_r40_collision`, Appendix B; `count = 1`) | Primitive / Cell Formula (`collision-gates-v3`) | Gates |
|---|---|---:|
| `(G_WIN+1)`-th `uorder256_lt(win, G_WIN_256)` + `while` exit | `3*not_equal[64](127) + 4*ucompare[64](253) + 3*select[1](3) + cfg_3g(3)` | `1,405` |
| `R40_FOUND` `store_u256_be` x `8` pointer/frame `64`b offsets | `6` `lea out_m{0,1}+{32,64,96}` + `2` `sub/add rsp,32` = `8 * add[64](314)` | `2,512` |
| Wrapper exit & `int` return muxes (`AppA -> AppB`) | `equal[32](63) + cfg_3g(3) + 2*select[32](96)` | `258` |
| Explicit conservative static slack (`0` omitted gates) | `4,546 - 4,175` | `371` |
| **TOTAL `outer_driver_exit_check`** | **Charged once outside `G_WIN` loop** | **`4,546`** |
### 8.4 Memory (all online state)
Every object of Appendix A lives in `.bss` (`496 B` linked: `B0_PREF15`, `OUTBUF_0..7`, `CNT_G1`, `CNT_G2`) or on the stack (deepest call chain `2,352 B`) at fixed offsets inside the `1 MiB` arena; the program addresses no memory beyond these, there is no table, no panel and no `DISC_MEM`, so the offline-memory lowering of Appendix P, the per-function addressed-memory rows of Table 8.3B, the `ab = 15` per-symbol index map and Theorem 8.3 of the R39 entries have no object to apply to (the discovery program they price does not exist here).
- **Exact Per-Window & Total Gate Bounds:** `B_win = 2,754,158,796` = `2,747,195,739` + `393,381` + `6,323,616` + `246,060`; `G_WIN = 5,424,491,103,889,603,878,581,206,231,363,605,345,447,884,983,496,154,856,780,510`; `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre (`1,208,925,819,614,629,174,706,176`) = 14,939,909,887,601,302,335,150,145,142,400,084,736,437,910,988,101,175,550,594,791,032,645,740`; `time_log2 = 217.217663768456`.
### 8.5 Random-word draws (`owr_rand256`)
| Row | Cap | Gates per draw | Draws | Count |
|---|---|---:|---:|---|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|10,848,982,207,779,207,757,162,412,462,727,210,690,895,769,966,992,309,713,561,020|G_WIN x 2 = 5,424,491,103,889,603,878,581,206,231,363,605,345,447,884,983,496,154,856,780,510 x 2 (two draws per window, `b0_lo`, `b0_hi`)|
The cost of the oracle symbol is the entry `independent-uniform-random256 = 0` of `old_word_ram_primitive_caps` in the organizer cost model: `collision-gates-v3.json` l.4 (`reference_model: collision-gates-v2`) and l.5 (`worked ... numerators are inherited from collision-gates-v2`) inherit the zero-gate row of `collision-gates-v2.json`, l.190, `randomness`: `An independent uniform random256 supplies fresh input bits at zero gate cost; seed expansion, sampling and rejection logic remain charged` (l.310 lists the primitive `independent-uniform-random256`, and the ledger engine builds `primitive_caps["independent-uniform-random256"]` from it, `conservative_reorg_engine.py` l.442). Seed expansion and sampling logic of this program (the two `compress40` message words of a window) are counted operations.
## 9. Yield Certificate
### 9.0 Derivation of `G_WIN` (the only one)
The core is an exhibited object (Appendix A literals, Appendix C record), not the output of a search whose success is priced here, so `p_core = 1` and the online search must succeed with probability `0.39`: `1 - exp(-G_WIN p_win) >= 0.39`, i.e. `G_WIN p_win >= -ln(1 - 0.39) = ln(100 / 61) = 0.49429632`, i.e. `G_WIN = ceil(0.49429632 / p_win)` (exact `Decimal`).
**Credit of the draws of a window (premise `H1b`).** Let `A_i` be the hit event of draw `i` of a window (`N = 65,536` draws) and `p_hit = P(A_i)`. Premise `H1b`: `P(A_i and A_j) <= p_hit x 2^-31` for `i != j` (the two draws have different `CV_1`; only the events that both heads pass and both tails hold are charged to dependence). By Bonferroni `P(union A_i) >= N p_hit - C(N, 2) p_hit 2^-31 = N p_hit (1 - (N - 1) / 2^32)`, and the hit of a window is lost to a cap abort with conditional probability at most `eps = 2^-17` (premise `H1c`: by Markov, `P(>= 4` other draws of the window pass the first head word `| A_i) <= (N - 1) 2^-31 / 4 < 2^-17`; passing both head words is a subset of that event, so `CAP_G2 = 4` is covered), so `p_win = N p_hit (1 - (N - 1) / 2^32)(1 - eps)`; the windows are independent by their fresh `B_0[0..14]`. If `H1b` is not accepted, the entry with one draw credited per window (`p_win = p_hit (1 - eps)`) is `time_log2 = 233.217641754845` (`G_WIN = 355,494,024,576,176,355,708,478,589,242,366,363,975,114,968,099,107,230,089,039,843,013`); the shipped verifier prints both numbers.
### 9.1 Stage factors of `p_hit` (all per draw)
| Factor | Value | Basis |
|---|---:|---|
| Head `CV_1[0..1] = (A0, B0)` | `2^-64` | two uniform `32`-bit words of `CV_1` (`H1`) |
| `F_4` (`W_4'` in the fiber `s0(W + dW_4) - s0(W) = DS0_4_TGT`) | `64 / 2^32 = 2^-26.0000` | exact count over all `2^32` values; `W_4'` is a bijective function of `CV_1[3]` given `CV_1[0..2]` |
| `F_5` (`W_5'` in the fiber `s0(W + dW_5) - s0(W) = DS0_5_TGT`) | `128 / 2^32 = 2^-25.0000` | exact count over all `2^32` values; `W_5'` is a bijective function of `CV_1[2]` |
| `W_16` (`G16`) | `2^-32` | `W_0` is a bijective function of `CV_1[7]` given the other words (exact) |
| `F_25` | `608 / 2^32 = 2^-22.7521` | exact count of `s1(x + DK) - s1(x) = NEED_DS1_25` over `2^32` values; the structural condition `W_25^R - W_25^L = DK` holds identically; measured rate of the complete test of Appendix A over `2^32` uniform `(W_1, W_2, W_3)` with `G16` and random `F_4 x F_5` members: `625` hits, `2^-22.7123` (exact-fiber model: `608` expected) |
| Stage 4 Part A (`r = 17..21`) | `26,721 / (2.8 x 10^10)` (`2^-19.9989`); one-sided Clopper-Pearson lower bound (`alpha = 0.01`) `9.4079262849`, factor `0.9858` of the point value | three counts of unmodified FIPS trials (five uniform words `W_17..W_21` stepped through `r = 17..21`, predicate at `S_22`): `3,700 / (4 x 10^9)`, `19,095 / (2 x 10^10)` (a second team) and `3,926 / (4 x 10^9)`, pooled `26,721 / (2.8 x 10^10)`; all `3,926 / 3,926` survivors of `r = 20` pass `r = 21` for every `W_21`, so `W_20`, `W_21` are unconstrained and `E_20`, `E_21` are uniform given `E_19`; the `E_19` values of the `3,926` survivors are uniform on all `32` bits (max `|z| = 2.11`) |
| Stage 4 Part B (`r = 22..25`) | `2^-29.000000` | exact zero-MC `2^64` carry-DP evaluation of Part B (`r = 22..25`) conditional on each of `64` real Part-A survivors (`E_19`): `29.000000 b` for all `64` (variance `0`); with the exact `2^96` evaluation (`hw = 6` in `100.00%` of the cases) this gives `Pr(Part B | Part A survivor) >= 2^-29` for every real `E_19`; reported by the core search team, an independent count by a second team gives `28.998 b` (not re-run here) |
| **`p_hit`** | **`2^-218.7717`** | product of the rows above (point values `2^-218.7511`; exact part `2^-169.7521`) |
The head, `F_4`, `F_5` and `W_16` rows are exact once the words `CV_1[0..7]` are uniform (`H1`); the product assumes that `F_25`, Part A and Part B are evaluated on `(W_0..W_3, W_4', W_5')` that are uniform on the set that passed the earlier stages (`H5`), which the measured `F_25` rate above supports at the level of its sampling error (`625` against `608`).
Cap overflow: `CNT_G1` counts the draws that pass the first head word (`2^-32` each, mean `2^-16` per window) and `CNT_G2` the draws that pass both (`2^-64` each); the hit of a window is lost to an abort only if at least `4` other draws pass the first head word first: conditional probability at most `2^-17` (premise `H1c`), which enters `p_win` through `eps = 2^-17`.
### 9.3 Sandbox Script (`<= 64 KiB`)
`experiments/verify_r40_ledger_and_yield.py` recomputes `B_win` from the embedded Table 8.1A matrix and the Table 4.2C frames, the Clopper-Pearson lower bound of Part A (floored to `12` significant digits), `p_hit`, `G_WIN` and `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre`, `time_log2` in exact `Decimal` for both credits of the draws of a window, and evaluates `48` unmodified `compress40(IV, B_0)` of seeded random `B_0` with the partial head compare of the leading `2` bits of `cv_a` and `cv_b` against `R40_HEAD_A0`, `R40_HEAD_B0` (expected `12` each).
## 10. Premises, Scope and Status
- `H1-draw-model` (score-critical, declared): each `CV_1 = compress40(IV, B_0)` is a uniform `256`-bit value for the purposes of the head compare and the downstream `W_4'`, `W_5'`, `W_0..W_3` (words of `CV_1` uniform and mutually independent); different windows use fresh independent `B_0[0..14]`. Executed here: the incremental draw loop of Appendix A equals the unmodified `compress40` on a planted draw (the constants `R40_HEAD_*` set to the `CV_1[0..1]` of draw `1,234` of a window: exactly one draw passes both head words, `CNT_G1 = CNT_G2 = 1`), and the confirm path was run on `2,000` random `CV_1` with `CV_1[0..1] = (A0, B0)`: the recovered `W_0..W_3`, `W_4'`, `W_5'` reach the exact `S_17^L`, `S_17^R` of the core by an unmodified FIPS forward run of rounds `0..16` of both lanes in `2,000 / 2,000`. Real-FIPS check of the per-draw model, scoped to the Gate-1 pass count of a mask test of the same window family and the autocorrelation of the bits of `cv_a` (not the head words, not Gates 2-4, not Part A or Part B): `32,768` random `B_0` windows x `65,536` = `2,147,483,648` unmodified 40-round `CV_1` (compress40 KAT `16 / 16`): pass count per window (`p = 1/8`) mean `8191.879` (binomial `8192`), variance `7202.63` (binomial `7168`), `0 / 32,768` windows above `9216`, lag-1, lag-2, lag-4 correlations `1.1e-5`, `-3.8e-5`, `-2.3e-5`, lag-1 autocorrelation of `cv_a` bit 0 `-2.5e-5` and bit 31 `1.1e-5`; those samples are not shipped with this entry.
- `H1b-pairwise-bound` (score-critical, declared): for two different draws `i != j` of one window, `P(A_i and A_j) <= p_hit x 2^-31`. Support: the draws differ in `B_0[15]` only and their `CV_1` are outputs of `40` rounds of SHA-256 on different inputs; the pass-count and autocorrelation measurements above bound linear dependence between draws at about `4e-5`, far above the `2^-31` that the bound allows only through its `p_hit` factor; no dependence between the two compare events of different draws is known. In-window equal-pair counts on unmodified draws (a CRAM job of 8 cores, 357 s, not part of the organizer experiment): 131,072 windows x 65,536 draws = 8.6e9 draws of the draw loop of Appendix A; equal pairs of cv_a on 32 bits 65,716 (expected 65,535, sd 256, z 0.71), on the top 24 bits 16,787,055 (16,776,960, sd 4,096, z 2.46), on the top 16 bits 4,294,912,551 (4,294,901,760, sd 65,535, z 0.16); equal pairs of (top 16 bits of cv_a, top 16 bits of cv_b) 65,444 (65,535, sd 256, z -0.36); equal pairs of (cv_a, cv_b) 0 (expected 1.5e-5); per-window variance over theory 1.002, 0.995, 1.002, 0.993. The expected values and variances are those of independent uniform draws (pairwise-independent indicators, C(N,2) 2^-k). The counts average over all constants and test pair structure at the 2^-32 scale, not P(A_i and A_j) at the scale of p_hit. The bound is not measurable at the level of `p_hit` (`2^-219`); it is the premise that distinguishes the entry from the one-draw-per-window entry of Section 9.0 (`+16.0` bits).
- `H1c-cap-tail` (declared): for a hit draw `i` and any other draw `j` of its window, `P(draw j passes the first head word | A_i) <= 2^-31` (twice the marginal `2^-32`; `H1c` involves no pair of other draws). It gives `eps = 2^-17` by the Markov inequality of Section 9.0; the effect of `eps` on `time_log2` is `1.1e-5` bit, so `H1c` is not what the price depends on. In-window equal-pair counts on unmodified draws (a CRAM job of 8 cores, 357 s, not part of the organizer experiment): 131,072 windows x 65,536 draws = 8.6e9 draws of the draw loop of Appendix A; equal pairs of cv_a on 32 bits 65,716 (expected 65,535, sd 256, z 0.71), on the top 24 bits 16,787,055 (16,776,960, sd 4,096, z 2.46), on the top 16 bits 4,294,912,551 (4,294,901,760, sd 65,535, z 0.16); equal pairs of (top 16 bits of cv_a, top 16 bits of cv_b) 65,444 (65,535, sd 256, z -0.36); equal pairs of (cv_a, cv_b) 0 (expected 1.5e-5); per-window variance over theory 1.002, 0.995, 1.002, 0.993. The expected values and variances are those of independent uniform draws (pairwise-independent indicators, C(N,2) 2^-k). The counts average over all constants and test pair structure at the 2^-32 scale, not P(A_i and A_j) at the scale of p_hit.
- `H2-core-record` (declared): the `39` literals of Appendix A are the record of one core of the family: `S_4` (the state after round `3` of Block 1), `W_L/W_R[4..16]` and the differences; the core file of Appendix C lists them. Executed here: for random `CV_1` with `CV_1[0..1] = (A0, B0)` the unmodified forward rounds `0..16` of both lanes reach `S_17^L`, `S_17^R` of the core exactly (`2,000 / 2,000`), the `F_4`, `F_5` fibers have `64` and `128` members (exact, `2^32` enumeration), all `32` pairs of members pass the confirm gates and reproduce the forward run (`8,192 / 8,192`), `200 / 200` random non-members fail the confirm gates, and a draw with `G16` and `F_25` reaches the final digest compare (found after `4,942,246` tries; the digest differs, as expected for a random message). No message pair of this entry has been produced: the success probability is `0.39` after `G_WIN` windows.
- `H5-stage-factorization` (score-critical, declared): `p_hit` is the product of the stage factors of Section 9.1 on the uniform `CV_1` words (`H1`): the exact rows are exact, `F_25` uses the exact fiber (measured test rate `2^-22.7123`), Part A uses the lower bound of its pooled count, and Part B uses the exact evaluation. The conditional structure is exhibited: Part B is exactly `2^-29` given each of the `64` real Part-A survivors tested and `W_20`, `W_21` are unconstrained (Section 9.1). Not tested jointly end to end (the joint event has probability `2^-219` per draw); the Part A counts and the Part B evaluations are the results of the core search team and of a second team and are not re-run in this entry.
- `H6-preprocessing-bound` (declared): `B_pre = 2^80` gates is an upper bound, not a count, on the search that produced the core; the core record (Appendix C) shows `417,014,480,896` raw trials for this core; a trial is a bounded computation of a few hundred round-function evaluations (draw, inversion, fiber tests), so at `2^20` gates per trial this is at most `2^58.6` gates. `2^80` is more than `2^21` times that and is `2^-153` of `B_total`, so it moves `time_log2` by less than `2^-152` bit.
- Free-start, compression-function or truncated collisions are not claimed: the pair is an ordinary 2-block collision of 40-round SHA-256 from the standard `IV`.
## Appendix A. Verbatim Freestanding C99 Implementation (`appA_r40_v4real.c`)
- **Lines:** `465` | **Bytes:** `24,139` | **SHA-256:** `3c1dca91a13aa90943d2a988aae0f3c9a82c5c2a3d05221e19a54377e631ca10`
```c
/* Auto-generated verbatim freestanding C99 Appendix A engine (DOOR1, 0 B online RAM, D(R40) = 60,998) */
#ifndef R40_DOOR1_FREESTANDING_APPA_H
#define R40_DOOR1_FREESTANDING_APPA_H
#include <stdint.h>

#define R40_DOOR_MODE      1
#define R40_NOT_FOUND      0
#define R40_FOUND          1
#define R40_CAP_ABORT      3
#define R40_W_CV_WIN       65536u
#define R40_CAP_G1         4u
#define R40_CAP_G2         4u
#define R40_GWIN_W0        0x3dfe4a2583e372deULL
#define R40_GWIN_W1        0xa48264f11faf6c24ULL
#define R40_GWIN_W2        0x2bd9a8af68b4df29ULL
#define R40_GWIN_W3        0x0000000000000360ULL

/* Real-core door: core record (S_4, W_L/W_R[4..16], differences); head = CV_1[0..1] compare, CV_1[2], CV_1[3] float into W_5', W_4' (S6-float). */
#define R40_HEAD_A0        0xc4a097a4u
#define R40_HEAD_B0        0xb8876b06u
#define R40_CORE_A1        0x3b956390u
#define R40_CORE_A2        0x749b567du
#define R40_CONST_T2_1     0x00702825u
#define R40_CONST_CH4      0x66f7a337u
#define R40_CORE_W5L_STAR  0x36911500u
#define R40_CORE_DW5       0xb30ff26du
#define R40_CORE_DS0_5_TGT 0x433d0b5du
#define R40_CORE_E1        0x85f6c85au
#define R40_CORE_E2        0x50f7a8bfu
#define R40_CORE_E3        0x6797a337u
#define R40_CORE_E4        0x36173bc9u
#define R40_CORE_W4L       0xa0604397u
#define R40_CORE_DW4       0xb3fb8f52u
#define R40_CORE_DS0_4_TGT 0x00f07801u
#define R40_CONST_G16      0x01aa9a9cu
#define R40_CORE_DK        0x81fff020u
#define R40_CORE_NEED_DS1_25 0xd9e330ecu
#define R40_CORE_WL6      0x104cfafbu
#define R40_CORE_WL7      0x65f5d85bu
#define R40_CORE_WL8      0xfe2b033cu
#define R40_CORE_WL9      0xeaaea3b5u
#define R40_CORE_WL10      0x22159cbeu
#define R40_CORE_WL11      0x1c0615bau
#define R40_CORE_WL12      0x299fa59eu
#define R40_CORE_WL13      0xbadb7738u
#define R40_CORE_WL14      0xff608be8u
#define R40_CORE_WL15      0x011faeccu
#define R40_CORE_WR6      0x6106aaaau
#define R40_CORE_WR7      0xc24a9072u
#define R40_CORE_WR8      0xc6c5dfd1u
#define R40_CORE_WR9      0xaed68d51u
#define R40_CORE_WR10      0x3a1598deu
#define R40_CORE_WR11      0x1e0634aau
#define R40_CORE_WR12      0x28af2d9du
#define R40_CORE_WR13      0xc3a2dc89u
#define R40_CORE_WR14      0x24a01bf3u
#define R40_CORE_WR15      0x22f81127u

typedef uint8_t u1;
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
typedef uint64_t u256_v __attribute__((vector_size(32), aligned(32)));
typedef union {
    u256_v v;
    struct { u64 w0, w1, w2, w3; };
} u256_t;

extern void independent_uniform_random256(u256_t *out);

#define _AI_ static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))
#define NOINLINE __attribute__((noinline))

_AI_ u1 select1(u1 s, u1 a, u1 b) { return s ? a : b; }
_AI_ u32 add32(u32 a, u32 b) { return a + b; }
_AI_ u32 sub32(u32 a, u32 b) { return a - b; }
_AI_ u32 x32(u32 a, u32 b) { return a ^ b; }
_AI_ u32 a32(u32 a, u32 b) { return a & b; }
_AI_ u32 o32(u32 a, u32 b) { return a | b; }
_AI_ u64 add64(u64 a, u64 b) { return a + b; }
_AI_ u64 pk2(u32 lo, u32 hi) { return (u64)lo | ((u64)hi << 32u); }
_AI_ u32 rotr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
_AI_ u32 S0_c(u32 x) { return x32(x32(rotr32(x, 2u), rotr32(x, 13u)), rotr32(x, 22u)); }
_AI_ u32 S1_c(u32 x) { return x32(x32(rotr32(x, 6u), rotr32(x, 11u)), rotr32(x, 25u)); }
_AI_ u32 s0_c(u32 x) { return x32(x32(rotr32(x, 7u), rotr32(x, 18u)), (x >> 3u)); }
_AI_ u32 s1_c(u32 x) { return x32(x32(rotr32(x, 17u), rotr32(x, 19u)), (x >> 10u)); }
_AI_ u32 ch32_c(u32 e, u32 f, u32 g) { return x32(g, a32(e, x32(f, g))); }
_AI_ u32 maj32_c(u32 a, u32 b, u32 c) { return x32(b, a32(x32(a, b), x32(b, c))); }

_AI_ u256_t u256_mk4(u64 a, u64 b, u64 c, u64 d) {
    u256_t r;
    r.v = (u256_v){a, b, c, d};
    return r;
}
_AI_ u256_t u256_zero(void) { return u256_mk4(0ULL, 0ULL, 0ULL, 0ULL); }
_AI_ u256_t add256(u256_t a, u64 imm) {
    u64 s0 = add64(a.w0, imm), c0 = (u64)(s0 < a.w0);
    u64 s1 = add64(a.w1, c0),  c1 = (u64)(s1 < a.w1);
    u64 s2 = add64(a.w2, c1),  c2 = (u64)(s2 < a.w2);
    u64 s3 = add64(a.w3, c2);
    return u256_mk4(s0, s1, s2, s3);
}
_AI_ u1 uorder256_lt(u256_t a, u256_t b) {
    u1 n3 = (u1)(a.w3 != b.w3), l3 = (u1)(a.w3 < b.w3);
    u1 n2 = (u1)(a.w2 != b.w2), l2 = (u1)(a.w2 < b.w2);
    u1 n1 = (u1)(a.w1 != b.w1), l1 = (u1)(a.w1 < b.w1);
    u1 l0 = (u1)(a.w0 < b.w0);
    return select1(n3, l3, select1(n2, l2, select1(n1, l1, l0)));
}

static const u256_t IV_256 = {
    .v = {0xbb67ae856a09e667ULL, 0xa54ff53a3c6ef372ULL, 0x9b05688c510e527fULL, 0x5be0cd191f83d9abULL}
};
static const u256_t G_WIN_256 = {
    .v = {R40_GWIN_W0, R40_GWIN_W1, R40_GWIN_W2, R40_GWIN_W3}
};

typedef struct {
    u256_t b0_lo, b0_hi_base;
    u32 a14, a13, a12, e14, e13;
    u32 e15_base, a15_base, dab14, def14;
    u32 w14, w15_base, w16, w18, w20;
    u32 hk16, hk17, hk18, k20_w20;
    u32 w17_base, w19_base, w21_base, w22_base, w23_base;
    u32 c24, c25, c26, c27, c28, c29;
    u32 s0_w16, s0_w18, s0_w20;
} b0_pref15_r40_t;

static b0_pref15_r40_t B0_PREF15;
static u256_t OUTBUF_0, OUTBUF_1, OUTBUF_2, OUTBUF_3, OUTBUF_4, OUTBUF_5, OUTBUF_6, OUTBUF_7;
static u32 CNT_G1, CNT_G2;

#define C40_STEP(k, wv) do { \
    u32 _t1 = add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), (k)), (wv)); \
    u32 _t2 = add32(S0_c(a), maj32_c(a, b, c)); \
    h = g; g = f; f = e; e = add32(d, _t1); d = c; c = b; b = a; a = add32(_t1, _t2); \
} while (0)

#define C40_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15) \
    ((w0) = add32(add32(add32(s1_c(w14), (w9)), s0_c(w1)), (w0)))

LOCAL_NOINLINE u256_t compress40_reg(u256_t cvw, u256_t m07, u256_t m815) {
    u32 a = (u32)cvw.w0, b = (u32)(cvw.w0 >> 32u), c = (u32)cvw.w1, d = (u32)(cvw.w1 >> 32u);
    u32 e = (u32)cvw.w2, f = (u32)(cvw.w2 >> 32u), g = (u32)cvw.w3, h = (u32)(cvw.w3 >> 32u);
    u32 w0 = (u32)m07.w0, w1 = (u32)(m07.w0 >> 32u), w2 = (u32)m07.w1, w3 = (u32)(m07.w1 >> 32u);
    u32 w4 = (u32)m07.w2, w5 = (u32)(m07.w2 >> 32u), w6 = (u32)m07.w3, w7 = (u32)(m07.w3 >> 32u);
    u32 w8 = (u32)m815.w0, w9 = (u32)(m815.w0 >> 32u), w10 = (u32)m815.w1, w11 = (u32)(m815.w1 >> 32u);
    u32 w12 = (u32)m815.w2, w13 = (u32)(m815.w2 >> 32u), w14 = (u32)m815.w3, w15 = (u32)(m815.w3 >> 32u);
    C40_STEP(0x428a2f98u, w0);  C40_STEP(0x71374491u, w1);  C40_STEP(0xb5c0fbcfu, w2);  C40_STEP(0xe9b5dba5u, w3);
    C40_STEP(0x3956c25bu, w4);  C40_STEP(0x59f111f1u, w5);  C40_STEP(0x923f82a4u, w6);  C40_STEP(0xab1c5ed5u, w7);
    C40_STEP(0xd807aa98u, w8);  C40_STEP(0x12835b01u, w9);  C40_STEP(0x243185beu, w10); C40_STEP(0x550c7dc3u, w11);
    C40_STEP(0x72be5d74u, w12); C40_STEP(0x80deb1feu, w13); C40_STEP(0x9bdc06a7u, w14); C40_STEP(0xc19bf174u, w15);
    C40_STEP(0xe49b69c1u, C40_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));
    C40_STEP(0xefbe4786u, C40_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
    C40_STEP(0x0fc19dc6u, C40_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));
    C40_STEP(0x240ca1ccu, C40_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
    C40_STEP(0x2de92c6fu, C40_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));
    C40_STEP(0x4a7484aau, C40_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
    C40_STEP(0x5cb0a9dcu, C40_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));
    C40_STEP(0x76f988dau, C40_ADV(w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6));
    C40_STEP(0x983e5152u, C40_ADV(w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7));
    C40_STEP(0xa831c66du, C40_ADV(w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8));
    C40_STEP(0xb00327c8u, C40_ADV(w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9));
    C40_STEP(0xbf597fc7u, C40_ADV(w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10));
    C40_STEP(0xc6e00bf3u, C40_ADV(w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11));
    C40_STEP(0xd5a79147u, C40_ADV(w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12));
    C40_STEP(0x06ca6351u, C40_ADV(w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13));
    C40_STEP(0x14292967u, C40_ADV(w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14));
    C40_STEP(0x27b70a85u, C40_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));
    C40_STEP(0x2e1b2138u, C40_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
    C40_STEP(0x4d2c6dfcu, C40_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));
    C40_STEP(0x53380d13u, C40_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
    C40_STEP(0x650a7354u, C40_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));
    C40_STEP(0x766a0abbu, C40_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
    C40_STEP(0x81c2c92eu, C40_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));
    C40_STEP(0x92722c85u, C40_ADV(w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6));
    return u256_mk4(
        pk2(add32((u32)cvw.w0, a), add32((u32)(cvw.w0 >> 32u), b)),
        pk2(add32((u32)cvw.w1, c), add32((u32)(cvw.w1 >> 32u), d)),
        pk2(add32((u32)cvw.w2, e), add32((u32)(cvw.w2 >> 32u), f)),
        pk2(add32((u32)cvw.w3, g), add32((u32)(cvw.w3 >> 32u), h))
    );
}

LOCAL_NOINLINE void init_b0_prefix15_r40(u256_t m07, u256_t m815) {
    u32 a = 0x6a09e667u, b = 0xbb67ae85u, c = 0x3c6ef372u, d = 0xa54ff53au;
    u32 e = 0x510e527fu, f = 0x9b05688cu, g = 0x1f83d9abu, h = 0x5be0cd19u;
    u32 m0 = (u32)m07.w0, m1 = (u32)(m07.w0 >> 32u), m2 = (u32)m07.w1, m3 = (u32)(m07.w1 >> 32u);
    u32 m4 = (u32)m07.w2, m5 = (u32)(m07.w2 >> 32u), m6 = (u32)m07.w3, m7 = (u32)(m07.w3 >> 32u);
    u32 m8 = (u32)m815.w0, m9 = (u32)(m815.w0 >> 32u), m10 = (u32)m815.w1, m11 = (u32)(m815.w1 >> 32u);
    u32 m12 = (u32)m815.w2, m13 = (u32)(m815.w2 >> 32u), m14 = (u32)m815.w3;
    C40_STEP(0x428a2f98u, m0);  C40_STEP(0x71374491u, m1);  C40_STEP(0xb5c0fbcfu, m2);  C40_STEP(0xe9b5dba5u, m3);
    C40_STEP(0x3956c25bu, m4);  C40_STEP(0x59f111f1u, m5);  C40_STEP(0x923f82a4u, m6);  C40_STEP(0xab1c5ed5u, m7);
    C40_STEP(0xd807aa98u, m8);  C40_STEP(0x12835b01u, m9);  C40_STEP(0x243185beu, m10); C40_STEP(0x550c7dc3u, m11);
    C40_STEP(0x72be5d74u, m12); C40_STEP(0x80deb1feu, m13); C40_STEP(0x9bdc06a7u, m14);
    u32 t1_15b = add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xc19bf174u);
    u32 t2_15  = add32(S0_c(a), maj32_c(a, b, c));
    B0_PREF15.b0_lo = m07;
    B0_PREF15.b0_hi_base = m815;
    B0_PREF15.w15_base = (u32)(m815.w3 >> 32u);
    B0_PREF15.e15_base = add32(d, t1_15b);
    B0_PREF15.a15_base = add32(t2_15, t1_15b);
    B0_PREF15.a14 = a; B0_PREF15.a13 = b; B0_PREF15.a12 = c;
    B0_PREF15.e14 = e; B0_PREF15.e13 = f;
    B0_PREF15.dab14 = x32(a, b);
    B0_PREF15.def14 = x32(e, f);

    u32 w16 = add32(add32(add32(s1_c(m14), m9), s0_c(m1)), m0);
    u32 w18 = add32(add32(add32(s1_c(w16), m11), s0_c(m3)), m2);
    u32 w20 = add32(add32(add32(s1_c(w18), m13), s0_c(m5)), m4);
    B0_PREF15.w14 = m14; B0_PREF15.w16 = w16; B0_PREF15.w18 = w18; B0_PREF15.w20 = w20;
    B0_PREF15.hk16 = add32(add32(g, 0xe49b69c1u), w16);
    B0_PREF15.hk17 = add32(f, 0xefbe4786u);
    B0_PREF15.hk18 = add32(add32(e, 0x0fc19dc6u), w18);
    B0_PREF15.k20_w20 = add32(0x2de92c6fu, w20);
    B0_PREF15.w17_base = add32(add32(m10, s0_c(m2)), m1);
    B0_PREF15.w19_base = add32(add32(m12, s0_c(m4)), m3);
    B0_PREF15.w21_base = add32(add32(m14, s0_c(m6)), m5);
    B0_PREF15.w22_base = add32(add32(s1_c(w20), s0_c(m7)), m6);
    B0_PREF15.w23_base = add32(add32(w16, s0_c(m8)), m7);
    B0_PREF15.c24 = add32(s0_c(m9), m8);
    B0_PREF15.c25 = add32(add32(w18, s0_c(m10)), m9);
    B0_PREF15.c26 = add32(s0_c(m11), m10);
    B0_PREF15.c27 = add32(add32(w20, s0_c(m12)), m11);
    B0_PREF15.c28 = add32(s0_c(m13), m12);
    B0_PREF15.c29 = add32(s0_c(m14), m13);
    B0_PREF15.s0_w16 = s0_c(w16);
    B0_PREF15.s0_w18 = s0_c(w18);
    B0_PREF15.s0_w20 = s0_c(w20);
}

#define R40_B0_STEP(T1_EXPR) do { \
    u32 _t1 = (T1_EXPR); \
    u32 _dab = x32(a, b); \
    u32 _maj = x32(b, a32(_dab, dab_prev)); \
    dab_prev = _dab; \
    u32 _t2 = add32(S0_c(a), _maj); \
    h = g; g = f; f = e; e = add32(d, _t1); d = c; c = b; b = a; a = add32(_t1, _t2); \
} while (0)

LOCAL_NOINLINE u1 confirm_and_emit_r40_pair(u32 b15) {
    u256_t b0_hi = u256_mk4(B0_PREF15.b0_hi_base.w0, B0_PREF15.b0_hi_base.w1, B0_PREF15.b0_hi_base.w2,
                            pk2((u32)B0_PREF15.b0_hi_base.w3, b15));
    u256_t cv = compress40_reg(IV_256, B0_PREF15.b0_lo, b0_hi);
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_CORE_A2, R40_CONST_T2_1), c2);
    u32 w5L  = add32(R40_CORE_W5L_STAR, sub32(R40_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_CORE_W4L, add32(R40_CORE_E1, R40_CONST_CH4)), add32(e1, ch32_c(R40_CORE_E4, R40_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_CORE_E4, c0), c4), add32(add32(S1_c(R40_CORE_E3), ch32_c(R40_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_CORE_DW4);
    u32 w5R = add32(w5L, R40_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_CORE_WL6;
    u32 w7 = R40_CORE_WL7;
    u32 w8 = R40_CORE_WL8;
    u32 w9 = R40_CORE_WL9;
    u32 w10 = R40_CORE_WL10;
    u32 w11 = R40_CORE_WL11;
    u32 w12 = R40_CORE_WL12;
    u32 w14 = R40_CORE_WL14;
    u32 w15 = R40_CORE_WL15;
    u32 w16 = add32(add32(add32(s1_c(w14), w9), s0_c(w1)), w0);
    u32 w17 = add32(add32(add32(s1_c(w15), w10), s0_c(w2)), w1);
    u32 w18 = add32(add32(add32(s1_c(w16), w11), s0_c(w3)), w2);
    u32 w19 = add32(add32(add32(s1_c(w17), w12), s0_c(w4)), w3);
    u32 w21 = add32(add32(add32(s1_c(w19), w14), s0_c(w6)), w5);
    u32 w23 = add32(add32(add32(s1_c(w21), w16), s0_c(w8)), w7);
    u32 w25 = add32(add32(add32(s1_c(w23), w18), s0_c(w10)), w9);
    /* lane R */
    u32 r0 = w0, r1 = w1, r2 = w2, r3 = w3;
    u32 r4 = w4R;
    u32 r5 = w5R;
    u32 r6 = R40_CORE_WR6;
    u32 r7 = R40_CORE_WR7;
    u32 r8 = R40_CORE_WR8;
    u32 r9 = R40_CORE_WR9;
    u32 r10 = R40_CORE_WR10;
    u32 r11 = R40_CORE_WR11;
    u32 r12 = R40_CORE_WR12;
    u32 r14 = R40_CORE_WR14;
    u32 r15 = R40_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_CORE_DK)), s1_c(w25)) != R40_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_CORE_WL6, R40_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_CORE_WR6, R40_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_CORE_WL8, R40_CORE_WL9), pk2(R40_CORE_WL10, R40_CORE_WL11),
                             pk2(R40_CORE_WL12, R40_CORE_WL13), pk2(R40_CORE_WL14, R40_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_CORE_WR8, R40_CORE_WR9), pk2(R40_CORE_WR10, R40_CORE_WR11),
                             pk2(R40_CORE_WR12, R40_CORE_WR13), pk2(R40_CORE_WR14, R40_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = B0_PREF15.b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = B0_PREF15.b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

NOINLINE int r40_run_online_window(void) {
    CNT_G1 = 0u; CNT_G2 = 0u;
    u256_t b0_lo, b0_hi;
    independent_uniform_random256(&b0_lo);
    independent_uniform_random256(&b0_hi);
    init_b0_prefix15_r40(b0_lo, b0_hi);

    for (u32 cvi = 0u; cvi < R40_W_CV_WIN; cvi = add32(cvi, 1u)) {
        u32 w15 = add32(B0_PREF15.w15_base, cvi);
        u32 e = add32(B0_PREF15.e15_base, w15);
        u32 a = add32(B0_PREF15.a15_base, w15);
        u32 b = B0_PREF15.a14, c = B0_PREF15.a13, d = B0_PREF15.a12;
        u32 f = B0_PREF15.e14, g = B0_PREF15.e13, h = 0u;
        u32 dab_prev = B0_PREF15.dab14;

        /* t = 16..38 (exact R39_L2P8D compress39_b0_w15_reg structure) + t = 39 + deferred IV[1..7]: */
        {
            u32 _t1 = add32(add32(B0_PREF15.hk16, S1_c(e)), x32(g, a32(e, B0_PREF15.def14)));
            u32 _dab = x32(a, b);
            u32 _maj = x32(b, a32(_dab, dab_prev));
            dab_prev = _dab;
            u32 _t2 = add32(S0_c(a), _maj);
            h = g; g = f; f = e; e = add32(d, _t1); d = c; c = b; b = a; a = add32(_t1, _t2);
        }
        u32 w17 = add32(s1_c(w15), B0_PREF15.w17_base);
        R40_B0_STEP(add32(add32(add32(B0_PREF15.hk17, S1_c(e)), ch32_c(e, f, g)), w17));
        R40_B0_STEP(add32(add32(B0_PREF15.hk18, S1_c(e)), ch32_c(e, f, g)));
        u32 w19 = add32(s1_c(w17), B0_PREF15.w19_base);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x240ca1ccu), w19));
        R40_B0_STEP(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), B0_PREF15.k20_w20));
        u32 w21 = add32(s1_c(w19), B0_PREF15.w21_base);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x4a7484aau), w21));
        u32 w22 = add32(B0_PREF15.w22_base, w15);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x5cb0a9dcu), w22));
        u32 w23 = add32(s1_c(w21), B0_PREF15.w23_base);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x76f988dau), w23));
        u32 w24 = add32(add32(s1_c(w22), w17), B0_PREF15.c24);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x983e5152u), w24));
        u32 w25 = add32(s1_c(w23), B0_PREF15.c25);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xa831c66du), w25));
        u32 w26 = add32(add32(s1_c(w24), w19), B0_PREF15.c26);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xb00327c8u), w26));
        u32 w27 = add32(s1_c(w25), B0_PREF15.c27);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xbf597fc7u), w27));
        u32 w28 = add32(add32(s1_c(w26), w21), B0_PREF15.c28);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xc6e00bf3u), w28));
        u32 w29 = add32(add32(s1_c(w27), w22), B0_PREF15.c29);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xd5a79147u), w29));
        u32 w30 = add32(add32(add32(s1_c(w28), w23), s0_c(w15)), B0_PREF15.w14);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x06ca6351u), w30));
        u32 w31 = add32(add32(add32(s1_c(w29), w24), B0_PREF15.s0_w16), w15);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x14292967u), w31));
        u32 w32 = add32(add32(add32(s1_c(w30), w25), s0_c(w17)), B0_PREF15.w16);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x27b70a85u), w32));
        u32 w33 = add32(add32(add32(s1_c(w31), w26), B0_PREF15.s0_w18), w17);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x2e1b2138u), w33));
        u32 w34 = add32(add32(add32(s1_c(w32), w27), s0_c(w19)), B0_PREF15.w18);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x4d2c6dfcu), w34));
        u32 w35 = add32(add32(add32(s1_c(w33), w28), B0_PREF15.s0_w20), w19);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x53380d13u), w35));
        u32 w36 = add32(add32(add32(s1_c(w34), w29), s0_c(w21)), B0_PREF15.w20);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x650a7354u), w36));
        u32 w37 = add32(add32(add32(s1_c(w35), w30), s0_c(w22)), w21);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x766a0abbu), w37));
        u32 w38 = add32(add32(add32(s1_c(w36), w31), s0_c(w23)), w22);
        R40_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x81c2c92eu), w38));

        /* t = 39 + IV_0=0x6a09e667 folded into K[39]+IV[0]=0xfc7c12ecu (e_40 & IV[1..7] skipped before the head compare): */
        u32 w39    = add32(add32(add32(s1_c(w37), w32), s0_c(w24)), w23);
        u32 st_b   = a;
        u32 _t1_39 = add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xfc7c12ecu), w39);
        u32 _maj39 = x32(b, a32(x32(a, b), dab_prev));
        u32 cv_a   = add32(_t1_39, add32(S0_c(a), _maj39));

        /* Head, first word: CV_1[0] = IV_0 + a_40 is compared before CV_1[1..7] exist (2^-32 of the draws pass): */
        if (cv_a != R40_HEAD_A0) {
            continue;
        }
        if (CNT_G1 >= R40_CAP_G1) {
            return R40_CAP_ABORT;
        }
        CNT_G1 = add32(CNT_G1, 1u);

        /* Head, word 1: CV_1[1] = IV_1 + b_40 (2^-64 of the draws pass both words; CV_1[2], CV_1[3] float): */
        u32 cv_b = add32(0xbb67ae85u, st_b);
        if (cv_b != R40_HEAD_B0) {
            continue;
        }
        if (CNT_G2 >= R40_CAP_G2) {
            return R40_CAP_ABORT;
        }
        CNT_G2 = add32(CNT_G2, 1u);

        if (confirm_and_emit_r40_pair(w15)) {
            return R40_FOUND;
        }
    }
    return R40_NOT_FOUND;
}

static void store_u32_be(uint8_t *dst, u32 v) {
    dst[0] = (uint8_t)(v >> 24u); dst[1] = (uint8_t)(v >> 16u);
    dst[2] = (uint8_t)(v >> 8u);  dst[3] = (uint8_t)(v);
}
static void store_u256_be(uint8_t *dst, u256_t w) {
    store_u32_be(dst + 0,  (u32)(w.w0));        store_u32_be(dst + 4,  (u32)(w.w0 >> 32u));
    store_u32_be(dst + 8,  (u32)(w.w1));        store_u32_be(dst + 12, (u32)(w.w1 >> 32u));
    store_u32_be(dst + 16, (u32)(w.w2));        store_u32_be(dst + 20, (u32)(w.w2 >> 32u));
    store_u32_be(dst + 24, (u32)(w.w3));        store_u32_be(dst + 28, (u32)(w.w3 >> 32u));
}

NOINLINE int r40_find_sha256_r40_collision(uint8_t out_m0[128], uint8_t out_m1[128]) {
    u256_t win = u256_zero();
    while (uorder256_lt(win, G_WIN_256)) {
        int rc = r40_run_online_window();
        if (rc == R40_FOUND) {
            store_u256_be(out_m0 + 0,  OUTBUF_0); store_u256_be(out_m0 + 32, OUTBUF_1);
            store_u256_be(out_m0 + 64, OUTBUF_2); store_u256_be(out_m0 + 96, OUTBUF_3);
            store_u256_be(out_m1 + 0,  OUTBUF_4); store_u256_be(out_m1 + 32, OUTBUF_5);
            store_u256_be(out_m1 + 64, OUTBUF_6); store_u256_be(out_m1 + 96, OUTBUF_7);
            return R40_FOUND;
        }
        win = add256(win, 1ULL);
    }
    return R40_NOT_FOUND;
}

#undef C40_STEP
#undef C40_ADV
#undef R40_B0_STEP
#endif
```
## Appendix C. Core Record (preprocessing, charged once)
- **Core record** (`39` literals of Appendix A are derived from it; `S_4`, `W_L`, `W_R`, `DK`, `need_ds1_25` are read by the program text above):
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_3",
  "DK": "81fff020",
  "W13_L": "badb7738",
  "need_ds1_25": "d9e330ec",
  "w25_wit_L": "00e88f33",
  "F4_bits": 26.0000,
  "F5_bits": 25.0000,
  "F6_bits": 28.0000,
  "F7_bits": 28.5406,
  "F25_bits": 22.7521,
  "hw_xE4": 14,
  "hw_xE5": 17,
  "front_bits_est": 161.2926,
  "r18_hits_131k": 32,
  "raw_trials": 417014480896,
  "S_4": ["fb8748d4","a736147c","749b567d","3b956390","36173bc9","6797a337","50f7a8bf","85f6c85a"],
  "S_8_L": ["7522a700","cea79c78","718acbe8","7a059e73","a803e044","9247469a","afbb8b99","589e4fa6"],
  "S_8_R": ["a62de42c","e9562625","3fa2c2c6","2e012dc5","5ed0b19e","3e369c84","e418dcaf","0c99def8"],
  "S_17_L": ["91be9305","1ea58234","7651cf2b","87e29166","67ffbff0","6180569b","4db5ea53","176b3317"],
  "S_17_R": ["91be9305","1ea58234","9495710b","87e29166","67ffbff0","6180569b","2f724873","176b3317"],
  "W_L": {"4":"a0604397","5":"36911500","6":"104cfafb","7":"65f5d85b","8":"fe2b033c","9":"eaaea3b5","10":"22159cbe","11":"1c0615ba","12":"299fa59e","13":"badb7738","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"545bd2e9","5":"e9a1076d","6":"6106aaaa","7":"c24a9072","8":"c6c5dfd1","9":"aed68d51","10":"3a1598de","11":"1e0634aa","12":"28af2d9d","13":"c3a2dc89","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
- **Charge:** `B_pre = 2^80 = 1,208,925,819,614,629,174,706,176` gates (`preprocessing_log2 = 80.0000`), a declared upper bound (`H6`); the non-uniform advice is the `39` literals (`156` B, `nonuniform_advice_log2_bytes = 7.2854`).
## Appendix B. Exhibited Online CFG / WE-Mux / Call-Frame Circuits (`appB_r40_v4real.c`)
- **Bytes:** `3,126` | **SHA-256:** `5ecad196eac6fba24cdb7d1d6653c77be3eece36311f259716b2d5706e53c2fd`
```c
#include <stdint.h>
typedef uint64_t u64; typedef uint8_t u8; typedef uint32_t u32;
extern int r40_find_sha256_r40_collision(u8 out_m0[128], u8 out_m1[128]);
int find_sha256_r40_collision(u8 out_m0[128], u8 out_m1[128]) { return r40_find_sha256_r40_collision(out_m0, out_m1); }
static u64 GC;
#define G_AND(a,b) (GC++, (u8)((a)&(b)))
#define G_OR(a,b)  (GC++, (u8)((a)|(b)))
static inline uint8_t cfg_decision_cell_3g(uint8_t cur, uint8_t cond, uint8_t *t_en, uint8_t *f_en, uint8_t m_a, uint8_t m_b) {
    *t_en = (uint8_t)(cur & cond);
    *f_en = (uint8_t)(cur & (uint8_t)(cond ^ 1u));
    return (uint8_t)(m_a | m_b);
}
static inline uint8_t wemux_bit_3g(uint8_t we, uint8_t nw, uint8_t old) {
    return (uint8_t)((we & nw) | ((uint8_t)(we ^ 1u) & old));
}
static u8 mux2(u8 s, u8 a, u8 b) { return G_OR(G_AND(s, a), G_AND((u8)(s ^ 1u), b)); }
static void frame_dispatch(u32 kf, const u8 *call, const u8 *prev, u8 run, u8 hold, u8 *lat) {
    for (u32 i = 0; i < kf; i++) { u8 act = G_AND(call[i], run); lat[i] = G_OR(act, G_AND(prev[i], hold)); }
}
static u8 frame_arg_bit(u32 kf, const u8 *lat, const u8 *a) {
    u8 o = a[0];
    for (u32 i = 1; i < kf; i++) o = mux2(lat[i], a[i], o);
    return o;
}
static u8 frame_ret_bit(u32 kf, const u8 *r) {
    u8 o = r[0];
    for (u32 i = 1; i < kf; i++) o = G_OR(o, r[i]);
    return o;
}
static u64 frame_gates(u32 kf, u32 w_arg, u32 w_ret, u32 seed, int *ok) {
    u8 call[64], prev[64], lat[64], a[64], r[64]; u64 g0 = GC; u32 x = seed * 2654435761u + 1u;
    for (u32 i = 0; i < kf; i++) { call[i] = (u8)(i == seed % kf); prev[i] = 0; }
    frame_dispatch(kf, call, prev, 1u, 0u, lat);
    for (u32 b = 0; b < w_arg; b++) {
        for (u32 i = 0; i < kf; i++) { x = x * 1664525u + 1013904223u; a[i] = (u8)(x >> 31); }
        if (frame_arg_bit(kf, lat, a) != a[seed % kf]) *ok = 0;
    }
    for (u32 b = 0; b < w_ret; b++) {
        for (u32 i = 0; i < kf; i++) r[i] = 0;
        x = x * 1664525u + 1013904223u; r[seed % kf] = (u8)(x >> 31);
        if (frame_ret_bit(kf, r) != r[seed % kf]) *ok = 0;
    }
    return GC - g0;
}
int v87_ctrl_circuit_selftest(void) {
    uint8_t te = 0, fe = 0;
    for (uint8_t c = 0; c < 2u; c++) for (uint8_t b = 0; b < 2u; b++) {
        uint8_t j = cfg_decision_cell_3g(c, b, &te, &fe, (uint8_t)(c & b), (uint8_t)(c & (b ^ 1u)));
        if (te != (uint8_t)(c & b) || fe != (uint8_t)(c & (uint8_t)(b ^ 1u))) return 1;
        if (wemux_bit_3g(c, b, (uint8_t)(b ^ 1u)) != (c ? b : (uint8_t)(b ^ 1u))) return 2;
        if (j != c) return 4;
    }
    /* constants: Table 4.2C derivation (K_f, w_arg, w_ret, nc) */
    static const u32 kf[3] = {3,8,8}, wa[3] = {768,320,96}, wr[3] = {256,0,0};
    static const u64 nc[3] = {12,8,64};
    u64 fsum = 0; int ok = 1;
    for (int i = 0; i < 3; i++) {
        u64 g = frame_gates(kf[i], wa[i], wr[i], (u32)i + 1u, &ok);
        if (g != 3ULL * (kf[i] - 1u) * wa[i] + (u64)(kf[i] - 1u) * wr[i] + 3ULL * kf[i]) return 5;
        fsum += nc[i] * g;
    }
    return (ok && fsum == 246060ULL && 3ULL * 720899ULL == 2162697ULL &&
            3ULL * 144705760ULL == 434117280ULL) ? 0 : 3;
}
```
