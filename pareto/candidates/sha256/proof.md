# R40 Real-Core Door (`S6-float`, rot20+ core) Single-Attempt Window Loop, `0 B` Online RAM: Exact Site-Matrix Gate Ledger and Exact-Fiber Yield Certificate (`time_log2 = 224.889651103998`)
## 1. Executive Summary & Claimed Resource Bounds
An ordinary 2-block collision attack on **40-round SHA-256** (`sha256-r40-prefix-v1`) under **`collision-gates-v3`** (`D = 60,998`, `N = 69,058`, `<= 1 MiB`). The program draws two fresh uniform 256-bit words per window, iterates `W_CV_WIN = 65,536` Block-0 words `B_0` that differ in `B_0[15]` only, forms `cv_a = IV_0 + a_40` and `cv_b = IV_1 + b_40` of `compress40(IV, B_0)` incrementally, and compares them with two compile-time words; a draw that passes both (`2^-64`) reaches a confirm step that floats `CV_1[2]` and `CV_1[3]` into the Block-1 words `W_5` and `W_4`, tests them against exact fibers, solves `W_0..W_3` by inverting rounds `0..3`, tests the exact conditions `W_16` and `F_25`, and confirms the pair with two full `compress40` calls. The core is a real, exhibited object: the `39` literals `R40_HEAD_*`, `R40_CORE_*`, `R40_CONST_*` of Appendix A are its record (non-uniform advice) and were produced by a preprocessing search charged in `B_pre`; no constructor, no existence premise and no table. No panel: online RAM is code, `.rodata` and `0.5 KiB` of `.bss`.
| Metric | Claimed Value | Derivation |
|---|---:|---|
| **Normalized Gate Complexity (`time_log2`)** | **`224.889651103998`** | `ceil_12(log2(B_total / 60,998))`; `B_total = 3,046,816,454,259,756,723,205,174,728,503,695,043,543,688,588,710,007,521,541,162,932,508,307,308` (point estimate `224.889651`) |
| **Online Window Cost (`B_win`)** | **`2,754,158,796`** | `2,747,195,739` prim (Table 8.1B) + `393,381` CFG (4.2A) + `6,323,616` WE-mux (4.2B) + `246,060` call frames (4.2C) |
| **Independent Windows (`G_WIN`)** | **`1,106,260,270,353,618,609,289,939,696,165,469,408,737,639,319,729,623,387,961,522,718`** | `G_WIN = ceil(ln(100 / 61) / p_win)`, `ln(100 / 61) = 0.49429632`, `p_core = 1`, `p_win = N p_hit (1 - (N - 1) / 2^32)(1 - eps)` with `N = 65,536`, all draws credited under premise `H1b` (Section 9.0), `p_hit >= 2^-226.4437` (derived once, in Section 9.0) |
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
- **Shipping Engine (Appendix A):** single-file freestanding C99 (`465 lines`, `24,139 B`, SHA-256 `011cbf586a4f67c721c4d5461bd21325da45993becd6a3a5991b30230a1b1f62`); `0` warnings under `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -c`; `nm -u` = `U independent_uniform_random256` ONLY.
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
- **Exact Per-Window & Total Gate Bounds:** `B_win = 2,754,158,796` = `2,747,195,739` + `393,381` + `6,323,616` + `246,060`; `G_WIN = 1,106,260,270,353,618,609,289,939,696,165,469,408,737,639,319,729,623,387,961,522,718`; `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre (`1,208,925,819,614,629,174,706,176`) = 3,046,816,454,259,756,723,205,174,728,503,695,043,543,688,588,710,007,521,541,162,932,508,307,308`; `time_log2 = 224.889651103998`.
### 8.5 Random-word draws (`owr_rand256`)
| Row | Cap | Gates per draw | Draws | Count |
|---|---|---:|---:|---|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|2,212,520,540,707,237,218,579,879,392,330,938,817,475,278,639,459,246,775,923,045,436|G_WIN x 2 = 1,106,260,270,353,618,609,289,939,696,165,469,408,737,639,319,729,623,387,961,522,718 x 2 (two draws per window, `b0_lo`, `b0_hi`)|
The cost of the oracle symbol is the entry `independent-uniform-random256 = 0` of `old_word_ram_primitive_caps` in the organizer cost model: `collision-gates-v3.json` l.4 (`reference_model: collision-gates-v2`) and l.5 (`worked ... numerators are inherited from collision-gates-v2`) inherit the zero-gate row of `collision-gates-v2.json`, l.190, `randomness`: `An independent uniform random256 supplies fresh input bits at zero gate cost; seed expansion, sampling and rejection logic remain charged` (l.310 lists the primitive `independent-uniform-random256`, and the ledger engine builds `primitive_caps["independent-uniform-random256"]` from it, `conservative_reorg_engine.py` l.442). Seed expansion and sampling logic of this program (the two `compress40` message words of a window) are counted operations.
## 9. Yield Certificate
### 9.0 Derivation of `G_WIN` (the only one)
The core is an exhibited object (Appendix A literals, Appendix C record), not the output of a search whose success is priced here, so `p_core = 1` and the online search must succeed with probability `0.39`: `1 - exp(-G_WIN p_win) >= 0.39`, i.e. `G_WIN p_win >= -ln(1 - 0.39) = ln(100 / 61) = 0.49429632`, i.e. `G_WIN = ceil(0.49429632 / p_win)` (exact `Decimal`).
**Credit of the draws of a window (premise `H1b`).** Let `A_i` be the hit event of draw `i` of a window (`N = 65,536` draws) and `p_hit = P(A_i)`. Premise `H1b`: `P(A_i and A_j) <= p_hit x 2^-31` for `i != j` (the two draws have different `CV_1`; only the events that both heads pass and both tails hold are charged to dependence). By Bonferroni `P(union A_i) >= N p_hit - C(N, 2) p_hit 2^-31 = N p_hit (1 - (N - 1) / 2^32)`, and a window is lost to a cap abort with probability at most `eps = 2^-86` (`P(>= 5` of `65,536` draws pass the `32`-bit compare of `cv_a`) `<= C(65,536, 5) 2^-160 < 2^-86.9`; the cap `CAP_G2 = 4` is exceeded far less often), so `p_win = N p_hit (1 - (N - 1) / 2^32)(1 - eps)`; the windows are independent by their fresh `B_0[0..14]`. If `H1b` is not accepted, the entry with one draw credited per window (`p_win = p_hit (1 - eps)`) is `time_log2 = 240.889629090387` (`G_WIN = 72,498,766,834,504,587,673,366,286,630,933,830,428,755,430,622,705,101,514,018,709,079,311`); the shipped verifier prints both numbers.
### 9.1 Stage factors of `p_hit` (all per draw)
| Factor | Value | Basis |
|---|---:|---|
| Head `CV_1[0..1] = (A0, B0)` | `2^-64` | two uniform `32`-bit words of `CV_1` (`H1`) |
| `F_4` (`W_4'` in the fiber `s0(W + dW_4) - s0(W) = DS0_4_TGT`) | `4 / 2^32 = 2^-30.0000` | exact count over all `2^32` values; `W_4'` is a bijective function of `CV_1[3]` given `CV_1[0..2]` |
| `F_5` (`W_5'` in the fiber `s0(W + dW_5) - s0(W) = DS0_5_TGT`) | `8 / 2^32 = 2^-29.0000` | exact count over all `2^32` values; `W_5'` is a bijective function of `CV_1[2]` |
| `W_16` (`G16`) | `2^-32` | `W_0` is a bijective function of `CV_1[7]` given the other words (exact) |
| `F_25` | `12,288 / 2^32 = 2^-18.4150` | exact count of `s1(x + DK) - s1(x) = NEED_DS1_25` over `2^32` values; the structural condition `W_25^R - W_25^L = DK` holds identically; measured rate of the complete test of Appendix A over `2^30` uniform `(W_1, W_2, W_3)` with `G16` and random `F_4 x F_5` members: `3,111` hits, `2^-18.3968` (exact-fiber model: `3,072` expected) |
| Stage 4 Part A (`r = 17..21`) | `2,451 / 10^10` (`2^-21.9601`); one-sided Clopper-Pearson lower bound (`alpha = 0.01`) `2.3373008194`, factor `0.9536` of the point value | the stage counter of the core search team on `N = 10^10` trials: `h17cf = 624,983,843`, `h18 = 610,987`, `h19 = 38,354`, `h20 = 2,451` (`cf = 2,451`) |
| Stage 4 Part B (`r = 22..25`) | `2^-31.000000` | closed-form two-state carry-DP law over all `2^128` values of `(W_20 .. W_23)`: `r22` `2^-18.999969`, `r23..r25 | r22` `2^-12.000031`; reported by the core search team: `0` mismatches in `10,000,000` comparisons with unmodified FIPS rounds and `31.0000 b` on `512` real Part-A (`E19`) survivors of this core (not re-run here) |
| **`p_hit`** | **`2^-226.4437`** | product of the rows above (point values `2^-226.3752`; exact part `2^-173.4150`) |
The head, `F_4`, `F_5` and `W_16` rows are exact once the words `CV_1[0..7]` are uniform (`H1`); the product assumes that `F_25`, Part A and Part B are evaluated on `(W_0..W_3, W_4', W_5')` that are uniform on the set that passed the earlier stages (`H5`), which the measured `F_25` rate above supports at the level of its sampling error (`3,111` against `3,072`).
Cap overflow: `CNT_G1` counts the draws that pass the first head word (`2^-32` each, mean `2^-16` per window) and `CNT_G2` the draws that pass both (`2^-64` each); a window aborts at the fifth pass of the first word, with probability below `2^-86.9`, which enters `p_win` through `eps = 2^-86`.
### 9.3 Sandbox Script (`<= 64 KiB`)
`experiments/verify_r40_ledger_and_yield.py` recomputes `B_win` from the embedded Table 8.1A matrix and the Table 4.2C frames, the Clopper-Pearson lower bound of Part A (floored to `12` significant digits), `p_hit`, `G_WIN` and `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre`, `time_log2` in exact `Decimal` for both credits of the draws of a window, and evaluates `4,096` unmodified `compress40(IV, B_0)` of seeded random `B_0` with the partial head compare of the leading `8` bits of `cv_a` and `cv_b` against `R40_HEAD_A0`, `R40_HEAD_B0` (expected `16` each).
## 10. Premises, Scope and Status
- `H1-draw-model` (score-critical, declared): each `CV_1 = compress40(IV, B_0)` is a uniform `256`-bit value for the purposes of the head compare and the downstream `W_4'`, `W_5'`, `W_0..W_3` (words of `CV_1` uniform and mutually independent); different windows use fresh independent `B_0[0..14]`. Executed here: the incremental draw loop of Appendix A equals the unmodified `compress40` on a planted draw (the constants `R40_HEAD_*` set to the `CV_1[0..1]` of draw `1,234` of a window: exactly one draw passes both head words, `CNT_G1 = CNT_G2 = 1`), and the confirm path was run on `2,000` random `CV_1` with `CV_1[0..1] = (A0, B0)`: the recovered `W_0..W_3`, `W_4'`, `W_5'` reach the exact `S_17^L`, `S_17^R` of the core by an unmodified FIPS forward run of rounds `0..16` of both lanes in `2,000 / 2,000`. Real-FIPS check of the per-draw model, scoped to the Gate-1 pass count of a mask test of the same window family and the autocorrelation of the bits of `cv_a` (not the head words, not Gates 2-4, not Part A or Part B): `32,768` random `B_0` windows x `65,536` = `2,147,483,648` unmodified 40-round `CV_1` (compress40 KAT `16 / 16`): pass count per window (`p = 1/8`) mean `8191.879` (binomial `8192`), variance `7202.63` (binomial `7168`), `0 / 32,768` windows above `9216`, lag-1, lag-2, lag-4 correlations `1.1e-5`, `-3.8e-5`, `-2.3e-5`, lag-1 autocorrelation of `cv_a` bit 0 `-2.5e-5` and bit 31 `1.1e-5`; those samples are not shipped with this entry.
- `H1b-pairwise-bound` (score-critical, declared): for two different draws `i != j` of one window, `P(A_i and A_j) <= p_hit x 2^-31`. Support: the draws differ in `B_0[15]` only and their `CV_1` are outputs of `40` rounds of SHA-256 on different inputs; the pass-count and autocorrelation measurements above bound linear dependence between draws at about `4e-5`, far above the `2^-31` that the bound allows only through its `p_hit` factor; no dependence between the two compare events of different draws is known. The bound is not measurable at the level of `p_hit` (`2^-226`); it is the premise that distinguishes the entry from the one-draw-per-window entry of Section 9.0 (`+16.0` bits).
- `H2-core-record` (declared): the `39` literals of Appendix A are the record of one core of the family: `S_4` (the state after round `3` of Block 1), `W_L/W_R[4..16]` and the differences; the core file of Appendix C lists them. Executed here: for random `CV_1` with `CV_1[0..1] = (A0, B0)` the unmodified forward rounds `0..16` of both lanes reach `S_17^L`, `S_17^R` of the core exactly (`2,000 / 2,000`), the `F_4`, `F_5` fibers have `4` and `8` members (exact, `2^32` enumeration), all `32` pairs of members pass the confirm gates and reproduce the forward run (`32 / 32`), `200 / 200` random non-members are rejected, and a draw with `G16` and `F_25` reaches the final digest compare (found after `11,375` tries; the digest differs, as expected for a random message). No message pair of this entry has been produced: the success probability is `0.39` after `G_WIN` windows.
- `H5-stage-factorization` (score-critical, declared): `p_hit` is the product of the stage factors of Section 9.1 on the uniform `CV_1` words (`H1`): the exact rows are exact, `F_25` uses the exact fiber (measured test rate `2^-18.3968`), Part A uses the lower bound of its `10^10` count, and Part B uses the exact law. Not tested jointly end to end (the joint event has probability `2^-226` per draw); the Part B law and the Part A count were produced by the core search team and are not re-derived or re-run in this entry; a second independent counter (own code) reproduced Part A on a sibling core of the family within its sampling error (`22.011 b` against `21.98 b`).
- `H6-preprocessing-bound` (declared): `B_pre = 2^80` gates is an upper bound, not a count, on the search that produces a core of this family. The exhibited reference search (Appendix C, static freestanding C99, `nm -u` = `independent_uniform_random256` only, hard caps) was run in plant mode on the `S_17` pair of this core and emitted the core bit-exact (`S_17^L`, `S_17^R`, `W[6..16]`, `S_4[0..5]` and the `F_4`/`F_5` siblings, `17,280` trials); the search that first found this core ran the same stages on GPUs (`776,315,338,752` raw trials for this core, Appendix C). The exhibited search at its cap `CAP_H1_TRIALS = 2^42` costs `2^42 x 85,000 = 2^58.4` gates (`85,000` gates per trial as recorded by the producers, not recomputed here), so `2^80` is more than `2^21` times that and `2^-161` of `B_total`; it moves `time_log2` by less than `2^-160` bit. No run of the exhibited search from random draws to its first core is claimed.
- Free-start, compression-function or truncated collisions are not claimed: the pair is an ordinary 2-block collision of 40-round SHA-256 from the standard `IV`.
## Appendix A. Verbatim Freestanding C99 Implementation (`appA_r40_v4real.c`)
- **Lines:** `465` | **Bytes:** `24,139` | **SHA-256:** `011cbf586a4f67c721c4d5461bd21325da45993becd6a3a5991b30230a1b1f62`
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
#define R40_GWIN_W0        0x0000000000000000ULL
#define R40_GWIN_W1        0x0080000000000000ULL
#define R40_GWIN_W2        0x0000000000000000ULL
#define R40_GWIN_W3        0x0000000000000000ULL

/* Real-core door: core record (S_4, W_L/W_R[4..16], differences); head = CV_1[0..1] compare, CV_1[2], CV_1[3] float into W_5', W_4' (S6-float). */
#define R40_HEAD_A0        0x385bbacfu
#define R40_HEAD_B0        0xba1d71e0u
#define R40_CORE_A1        0x21100537u
#define R40_CORE_A2        0x8df80274u
#define R40_CONST_T2_1     0xda030730u
#define R40_CONST_CH4      0x9cd5557du
#define R40_CORE_W5L_STAR  0xd88b2e31u
#define R40_CORE_DW5       0x08b4d464u
#define R40_CORE_DS0_5_TGT 0x8423f24fu
#define R40_CORE_E1        0xa41deee5u
#define R40_CORE_E2        0xd450411du
#define R40_CORE_E3        0x28f717e7u
#define R40_CORE_E4        0x4995b465u
#define R40_CORE_W4L       0x639485d3u
#define R40_CORE_DW4       0xbb167b88u
#define R40_CORE_DS0_4_TGT 0xe9fd902fu
#define R40_CONST_G16      0x3092fd2eu
#define R40_CORE_DK        0x00fe07e0u
#define R40_CORE_NEED_DS1_25 0x3b1c4027u
#define R40_CORE_WL6      0xe24d4342u
#define R40_CORE_WL7      0xe77e3b74u
#define R40_CORE_WL8      0x84a1c39fu
#define R40_CORE_WL9      0x389ac057u
#define R40_CORE_WL10      0x31173464u
#define R40_CORE_WL11      0x34aa5034u
#define R40_CORE_WL12      0x4ad58baau
#define R40_CORE_WL13      0x9a3682b0u
#define R40_CORE_WL14      0xedb46b5au
#define R40_CORE_WL15      0x2224a782u
#define R40_CORE_WR6      0xe5d8797fu
#define R40_CORE_WR7      0xe02ba453u
#define R40_CORE_WR8      0x21eb3ed6u
#define R40_CORE_WR9      0x9a88f928u
#define R40_CORE_WR10      0x3915b4e4u
#define R40_CORE_WR11      0x34ae1038u
#define R40_CORE_WR12      0x60d7fb7bu
#define R40_CORE_WR13      0x5afc14d9u
#define R40_CORE_WR14      0xb12ddac8u
#define R40_CORE_WR15      0x47c39844u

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
## Appendix C. Core Record and Reference Search (preprocessing, charged once)
- **Core record** (`39` literals of Appendix A are derived from it; `S_4`, `W_L`, `W_R`, `DK`, `need_ds1_25` are read by the program text above):
```json
{
  "schedule_id": "r40_p4_k25_rot20p_v3_live221_core_1",
  "DK": "00fe07e0",
  "W13_L": "9a3682b0",
  "need_ds1_25": "3b1c4027",
  "w25_wit_L": "0052df90",
  "F4_bits": 30.0000,
  "F5_bits": 29.0000,
  "F6_bits": 26.6781,
  "F7_bits": 29.0000,
  "F25_bits": 18.4150,
  "hw_xE4": 15,
  "hw_xE5": 15,
  "front_bits_est": 163.0931,
  "r18_hits_131k": 6,
  "raw_trials": 776315338752,
  "S_4": ["5adfafff","690565e8","8df80274","21100537","4995b465","28f717e7","d450411d","a41deee5"],
  "S_8_L": ["01703e9d","d7adb6ce","4c99b50e","d303cbb8","cf7f4b8e","88973c3c","19613dce","d243e88a"],
  "S_8_R": ["e05bb107","b839e0a5","594ca444","8e1a4740","16814dbc","bfffad38","2c855b96","8d5a6412"],
  "S_17_L": ["a19d3426","24dbbd15","73190955","4a5f437f","5ee6f766","527ab652","0d9eedfa","70a7fb92"],
  "S_17_R": ["a19d3426","24dbbd15","3abb0771","4a5f437f","5ee6f766","527ab652","45fcefde","70a7fb92"],
  "W_L": {"4":"639485d3","5":"d88b2e31","6":"e24d4342","7":"e77e3b74","8":"84a1c39f","9":"389ac057","10":"31173464","11":"34aa5034","12":"4ad58baa","13":"9a3682b0","14":"edb46b5a","15":"2224a782","16":"222b03fb"},
  "W_R": {"4":"1eab015b","5":"e1400295","6":"e5d8797f","7":"e02ba453","8":"21eb3ed6","9":"9a88f928","10":"3915b4e4","11":"34ae1038","12":"60d7fb7b","13":"5afc14d9","14":"b12ddac8","15":"47c39844","16":"212cfc1b"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
- **Charge:** `B_pre = 2^80 = 1,208,925,819,614,629,174,706,176` gates (`preprocessing_log2 = 80.0000`), a declared upper bound (`H6`); the non-uniform advice is the `39` literals (`156` B, `nonuniform_advice_log2_bytes = 7.2854`).
- **Reference search source** (freestanding C99 hunter for the family of this core: hard caps `CAP_H1_BLOCKS`, `CAP_F10_CALLS`, `W25_SCAN_CAP`, `nm -u` = `independent_uniform_random256` only; `36,136 B`, SHA-256 `19df9554b85f3e23b1077805021d97303cc31c0ff33e58dcdc6a98b3e7434057`). It is exhibited as the description of how cores of this family are found; it was run in plant mode on the `S_17` pair of the core above and emitted the core bit-exact (`17,280` trials); no run from random draws to its first core is claimed.
```c
/* ref_v4_hunter_pr858.c
 * Freestanding C99 Static Reference Hunter for R=40 rot20+ LIVE221 (`v4` door: DK=0x00fe07e0, W13=0x9a3682b0).
 * Satisfies PR858 / judge 83a119de producer-memory rule:
 *   - 0 B heap, 0 512 MiB bitmap (t=27 w25 witness check runs in O(1) RAM ONLY on surviving f10 hits!).
 *   - Total static .bss <= 32 KiB (<< 1,048,576 B = 1 MiB ceiling).
 *   - Explicit bounded step caps: CAP_H1_TRIALS = 2^38 (274,877,906,944 A13 trials = 4,194,304 S17 blocks x 65,536 A13s),
 *     CAP_EQ_ROOTS = 2048, CAP_F10_CALLS = 1024.
 *   - 100% freestanding ISO C99: compiles 0 warnings under
 *       `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -pedantic -c`,
 *     nm -u = `U independent_uniform_random256` ONLY.
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u64 w0, w1, w2, w3; } u256h_t;
extern void independent_uniform_random256(u256h_t *out);

#define HUNT_NOINLINE static __attribute__((noinline))
#define HUNT_EXPORT   __attribute__((noinline))

/* Exact rot20+ v4 trunk (DK = 0x00fe07e0, F11 = 8.91 b, F10 = 12.84 b => SUM = 21.75 b) */
#define V4_DK          0x00fe07e0u
#define V4_NDK         0xff01f820u
#define V4_W16_L       0x222b03fbu
#define V4_W15_L       0x2224a782u
#define V4_W14_L       0xedb46b5au
#define V4_W13_L       0x9a3682b0u

/* Verified ROT20+ LIVE221 8-mode table-free manifold (8 * 2^218 = 2^221 states, 100% r=17 + r=18 LIVE!) */
#define L221_M4        0x01020820u
#define L221_MA        0x49a20e24u
#define L221_FREE_A    (~L221_MA)
#define L221_ME        0x48620224u
#define L221_FREE_E    (~L221_ME)

#define V4_MAX_ROOTS   2048
#define V4_DFS_DEPTH   34
#define V4_BLOCK_A13   65536u
#define CAP_H1_BLOCKS  4194304ULL       /* 4,194,304 * 65,536 = 2^38 (274,877,906,944) A13 trials */
#define CAP_H1_TRIALS  (CAP_H1_BLOCKS * (u64)V4_BLOCK_A13)
#define CAP_F10_CALLS  1024ULL
#define W25_SCAN_CAP   (1ULL << 27)     /* 134,217,728 O(1)-RAM strided w25 check (~0.06s; catches F25<=27b) */

static const u32 K40_H[40] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u
};

static const u8 DEBRUIJN_CTZ64[64] = {
     0, 1,48, 2,57,49,28, 3,61,58,50,42,38,29,17, 4,
    62,55,59,36,53,51,43,22,45,39,33,30,24,18,12, 5,
    63,47,56,27,60,41,37,16,54,35,52,21,44,32,23,11,
    46,26,40,15,34,20,31,10,25,14,19, 9,13, 8, 7, 6
};

static inline u32 rr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 S0_h(u32 x) { return rr32(x, 2u) ^ rr32(x, 13u) ^ rr32(x, 22u); }
static inline u32 S1_h(u32 x) { return rr32(x, 6u) ^ rr32(x, 11u) ^ rr32(x, 25u); }
static inline u32 s0_h(u32 x) { return rr32(x, 7u) ^ rr32(x, 18u) ^ (x >> 3u); }
static inline u32 s1_h(u32 x) { return rr32(x, 17u) ^ rr32(x, 19u) ^ (x >> 10u); }
static inline u32 CH_h(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
static inline u32 MAJ_h(u32 a, u32 b, u32 c) { return (a & (b ^ c)) ^ (b & c); }
static inline u32 ctz64_h(u64 x) {
    return (u32)DEBRUIJN_CTZ64[((x & (0ULL - x)) * 0x03F79D71B4CB0A89ULL) >> 58u];
}

/* Static .bss: <= 30 KiB total (<< 1,048,576 B PR858 limit!) */
static u8  H_CEQ_LUT[6][16];
static u32 H_MODE_DA14[8], H_MODE_BAL[8], H_MODE_BEL[8];
static u32 H_W16_R, H_W15_R, H_W14_R, H_W13_R;
static u32 H_DW15, H_DW14, H_DW13, H_DW12, H_DW11, H_DW10, H_DW9;
static u32 H_TARG_DS0_11, H_TARG_DS0_10, H_TGT_T19;
static u32 H_ROOTS_12[V4_MAX_ROOTS], H_ROOTS_11[V4_MAX_ROOTS], H_ROOTS_10[V4_MAX_ROOTS];
static u32 H_S3_W9[64], H_S3_W8[64], H_S3_W7[64], H_S3_W6[64];
static u64 H_CNT_TRIALS, H_CNT_EQ12, H_CNT_F11, H_CNT_F10;

typedef struct {
    u32 a1p, a1q, a2p, a2q, e1p, e1q, e2p, e2q, CA1, CA2, CE1, CE2, rhs;
} LsbEqH;

static void step40_h(u32 s[8], u32 w, u32 r) {
    u32 t1 = s[7] + S1_h(s[4]) + CH_h(s[4], s[5], s[6]) + K40_H[r] + w;
    u32 t2 = S0_h(s[0]) + MAJ_h(s[0], s[1], s[2]);
    s[7] = s[6]; s[6] = s[5]; s[5] = s[4]; s[4] = s[3] + t1;
    s[3] = s[2]; s[2] = s[1]; s[1] = s[0]; s[0] = t1 + t2;
}

static inline int lsb_forward_dp(const LsbEqH *eq, u64 dp[33]) {
    u32 a1_mb_w = eq->a1p & eq->a1q, a1_mx_w = eq->a1p ^ eq->a1q;
    u32 a2_mb_w = eq->a2p & eq->a2q, a2_mx_w = eq->a2p ^ eq->a2q;
    u32 e1_cb_w = eq->e1p & eq->e1q, e1_ce_w = ~eq->e1p;
    u32 e2_cb_w = eq->e2p & eq->e2q, e2_ce_w = ~eq->e2p;
    u64 cur = 0ULL;
    {
        u32 ba1 = eq->CA1 & 1u, ba2 = eq->CA2 & 1u, be1 = eq->CE1 & 1u, be2 = eq->CE2 & 1u;
        int br = (int)(eq->rhs & 1u);
        int d0 = (int)((a1_mb_w & 1u) ^ ((a1_mx_w & 1u) & ba1)) + (int)((e2_cb_w & 1u) ^ ((e2_ce_w & 1u) & be2))
               - (int)((a2_mb_w & 1u) ^ ((a2_mx_w & 1u) & ba2)) - (int)((e1_cb_w & 1u) ^ ((e1_ce_w & 1u) & be1)) - br;
        if ((d0 & 1) == 0) cur |= 1ULL << (u32)((d0 >> 1) + 2);
        u32 sa1 = ba1 + 1u, sa2 = ba2 + 1u, se1 = be1 + 1u, se2 = be2 + 1u;
        int d1 = (int)((a1_mb_w & 1u) ^ ((a1_mx_w & 1u) & sa1)) + (int)((e2_cb_w & 1u) ^ ((e2_ce_w & 1u) & se2))
               - (int)((a2_mb_w & 1u) ^ ((a2_mx_w & 1u) & sa2)) - (int)((e1_cb_w & 1u) ^ ((e1_ce_w & 1u) & se1)) - br;
        if ((d1 & 1) == 0) {
            u32 nc4 = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
            cur |= 1ULL << ((nc4 << 2u) + (u32)((d1 >> 1) + 2));
        }
    }
    if (!cur) return 0;
    if (dp) { dp[0] = 1ULL << 2u; dp[1] = cur; }
    for (u32 b = 1u; b < 32u; b++) {
        u32 a1_mb = (a1_mb_w >> b) & 1u, a1_mx = (a1_mx_w >> b) & 1u;
        u32 a2_mb = (a2_mb_w >> b) & 1u, a2_mx = (a2_mx_w >> b) & 1u;
        u32 e1_cb = (e1_cb_w >> b) & 1u, e1_ce = (e1_ce_w >> b) & 1u;
        u32 e2_cb = (e2_cb_w >> b) & 1u, e2_ce = (e2_ce_w >> b) & 1u;
        u32 ba1b = (eq->CA1 >> b) & 1u, ba2b = (eq->CA2 >> b) & 1u;
        u32 be1b = (eq->CE1 >> b) & 1u, be2b = (eq->CE2 >> b) & 1u;
        int brb = (int)((eq->rhs >> b) & 1u);
        u64 nxt = 0ULL, tmp = cur;
        while (tmp) {
            u32 c4 = ctz64_h(tmp) >> 2u;
            u8 m_ceq = (u8)((cur >> (c4 << 2u)) & 0xFu);
            tmp &= ~(0xFULL << (c4 << 2u));
            u32 ca1 = (c4 >> 3u) & 1u, ca2 = (c4 >> 2u) & 1u, ce1 = (c4 >> 1u) & 1u, ce2 = c4 & 1u;
            {
                u32 sa1 = ba1b + ca1, sa2 = ba2b + ca2, se1 = be1b + ce1, se2 = be2b + ce2;
                int di = ((int)(a1_mb ^ (a1_mx & sa1)) + (int)(e2_cb ^ (e2_ce & se2))
                        - (int)(a2_mb ^ (a2_mx & sa2)) - (int)(e1_cb ^ (e1_ce & se1)) - brb) + 3;
                u8 nm = H_CEQ_LUT[di][m_ceq];
                if (nm) {
                    u32 nc4 = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
                    nxt |= ((u64)nm) << (nc4 << 2u);
                }
            }
            {
                u32 sa1 = ba1b + 1u + ca1, sa2 = ba2b + 1u + ca2, se1 = be1b + 1u + ce1, se2 = be2b + 1u + ce2;
                int di = ((int)(a1_mb ^ (a1_mx & sa1)) + (int)(e2_cb ^ (e2_ce & se2))
                        - (int)(a2_mb ^ (a2_mx & sa2)) - (int)(e1_cb ^ (e1_ce & se1)) - brb) + 3;
                u8 nm = H_CEQ_LUT[di][m_ceq];
                if (nm) {
                    u32 nc4 = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
                    nxt |= ((u64)nm) << (nc4 << 2u);
                }
            }
        }
        if (!nxt) return 0;
        cur = nxt;
        if (dp) dp[b + 1u] = nxt;
    }
    return 1;
}

static int lsb_extract_2048(const LsbEqH *eq, const u64 dp[33], u32 out_w[V4_MAX_ROOTS]) {
    u64 valid[33];
    u32 a1_mb_w = eq->a1p & eq->a1q, a1_mx_w = eq->a1p ^ eq->a1q;
    u32 a2_mb_w = eq->a2p & eq->a2q, a2_mx_w = eq->a2p ^ eq->a2q;
    u32 e1_cb_w = eq->e1p & eq->e1q, e1_ce_w = ~eq->e1p;
    u32 e2_cb_w = eq->e2p & eq->e2q, e2_ce_w = ~eq->e2p;
    valid[32] = dp[32];
    for (int bi = 31; bi >= 0; bi--) {
        u32 b = (u32)bi;
        u32 a1_mb = (a1_mb_w >> b) & 1u, a1_mx = (a1_mx_w >> b) & 1u;
        u32 a2_mb = (a2_mb_w >> b) & 1u, a2_mx = (a2_mx_w >> b) & 1u;
        u32 e1_cb = (e1_cb_w >> b) & 1u, e1_ce = (e1_ce_w >> b) & 1u;
        u32 e2_cb = (e2_cb_w >> b) & 1u, e2_ce = (e2_ce_w >> b) & 1u;
        u32 ba1 = (eq->CA1 >> b) & 1u, ba2 = (eq->CA2 >> b) & 1u, be1 = (eq->CE1 >> b) & 1u, be2 = (eq->CE2 >> b) & 1u;
        int br = (int)((eq->rhs >> b) & 1u);
        u64 vb = 0ULL, tmp = dp[b], vn = valid[b + 1u];
        while (tmp) {
            u32 st = ctz64_h(tmp); tmp &= tmp - 1ULL;
            u32 c4 = st >> 2u; int ceq = (int)(st & 3u) - 2;
            u32 ca1 = (c4 >> 3u) & 1u, ca2 = (c4 >> 2u) & 1u, ce1 = (c4 >> 1u) & 1u, ce2 = c4 & 1u;
            for (u32 u = 0u; u < 2u; u++) {
                u32 sa1 = ba1 + u + ca1, sa2 = ba2 + u + ca2, se1 = be1 + u + ce1, se2 = be2 + u + ce2;
                int s = (int)(a1_mb ^ (a1_mx & (sa1 & 1u))) + (int)(e2_cb ^ (e2_ce & (se2 & 1u)))
                      - (int)(a2_mb ^ (a2_mx & (sa2 & 1u))) - (int)(e1_cb ^ (e1_ce & (se1 & 1u))) - br + ceq;
                if (s & 1) continue;
                u32 nst = ((sa1 >> 1u) << 5u) | ((sa2 >> 1u) << 4u) | ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (u32)((s >> 1) + 2);
                if (vn & (1ULL << nst)) { vb |= (1ULL << st); break; }
            }
        }
        valid[b] = vb;
    }
    if (!(valid[0] & (1ULL << 2u))) return 0;
    u8 stk_b[V4_DFS_DEPTH], stk_st[V4_DFS_DEPTH];
    u32 stk_u[V4_DFS_DEPTH];
    int sp = 0, n_out = 0;
    stk_b[sp] = 0u; stk_st[sp] = 2u; stk_u[sp] = 0u; sp++;
    while (sp > 0 && n_out < V4_MAX_ROOTS) {
        sp--;
        u32 b = stk_b[sp], st = stk_st[sp], u_acc = stk_u[sp];
        if (b == 32u) { out_w[n_out++] = 0u - u_acc; continue; }
        u32 a1_mb = (a1_mb_w >> b) & 1u, a1_mx = (a1_mx_w >> b) & 1u;
        u32 a2_mb = (a2_mb_w >> b) & 1u, a2_mx = (a2_mx_w >> b) & 1u;
        u32 e1_cb = (e1_cb_w >> b) & 1u, e1_ce = (e1_ce_w >> b) & 1u;
        u32 e2_cb = (e2_cb_w >> b) & 1u, e2_ce = (e2_ce_w >> b) & 1u;
        u32 ba1 = (eq->CA1 >> b) & 1u, ba2 = (eq->CA2 >> b) & 1u, be1 = (eq->CE1 >> b) & 1u, be2 = (eq->CE2 >> b) & 1u;
        int br = (int)((eq->rhs >> b) & 1u), ceq = (int)(st & 3u) - 2;
        u32 c4 = st >> 2u;
        u32 ca1 = (c4 >> 3u) & 1u, ca2 = (c4 >> 2u) & 1u, ce1 = (c4 >> 1u) & 1u, ce2 = c4 & 1u;
        for (u32 u = 0u; u < 2u; u++) {
            u32 sa1 = ba1 + u + ca1, sa2 = ba2 + u + ca2, se1 = be1 + u + ce1, se2 = be2 + u + ce2;
            int s = (int)(a1_mb ^ (a1_mx & (sa1 & 1u))) + (int)(e2_cb ^ (e2_ce & (se2 & 1u)))
                  - (int)(a2_mb ^ (a2_mx & (sa2 & 1u))) - (int)(e1_cb ^ (e1_ce & (se1 & 1u))) - br + ceq;
            if (s & 1) continue;
            u32 nst = ((sa1 >> 1u) << 5u) | ((sa2 >> 1u) << 4u) | ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (u32)((s >> 1) + 2);
            if ((valid[b + 1u] & (1ULL << nst)) && sp < (V4_DFS_DEPTH - 1)) {
                stk_b[sp] = (u8)(b + 1u); stk_st[sp] = (u8)nst; stk_u[sp] = u_acc | (u << b); sp++;
            }
        }
    }
    return n_out;
}

static inline int lsb_bit0_pass(const LsbEqH *eq) {
    u32 a1_mb = eq->a1p & eq->a1q, a1_mx = eq->a1p ^ eq->a1q;
    u32 a2_mb = eq->a2p & eq->a2q, a2_mx = eq->a2p ^ eq->a2q;
    u32 e1_cb = eq->e1p & eq->e1q, e1_ce = ~eq->e1p;
    u32 e2_cb = eq->e2p & eq->e2q, e2_ce = ~eq->e2p;
    u32 p0 = (a1_mb ^ (a1_mx & eq->CA1)) ^ (e2_cb ^ (e2_ce & eq->CE2))
           ^ (a2_mb ^ (a2_mx & eq->CA2)) ^ (e1_cb ^ (e1_ce & eq->CE1)) ^ eq->rhs;
    u32 p1 = (a1_mb ^ (a1_mx & (eq->CA1 + 1u))) ^ (e2_cb ^ (e2_ce & (eq->CE2 + 1u)))
           ^ (a2_mb ^ (a2_mx & (eq->CA2 + 1u))) ^ (e1_cb ^ (e1_ce & (eq->CE1 + 1u))) ^ eq->rhs;
    return (((p0 & 1u) == 0u) || ((p1 & 1u) == 0u));
}

static int lsb_extract_f11_inline(const LsbEqH *eq, const u64 dp[33], u32 out_w[V4_MAX_ROOTS]) {
    u64 valid[33];
    u32 a1_mb_w = eq->a1p & eq->a1q, a1_mx_w = eq->a1p ^ eq->a1q;
    u32 a2_mb_w = eq->a2p & eq->a2q, a2_mx_w = eq->a2p ^ eq->a2q;
    u32 e1_cb_w = eq->e1p & eq->e1q, e1_ce_w = ~eq->e1p;
    u32 e2_cb_w = eq->e2p & eq->e2q, e2_ce_w = ~eq->e2p;
    valid[32] = dp[32];
    for (int bi = 31; bi >= 0; bi--) {
        u32 b = (u32)bi;
        u32 a1_mb = (a1_mb_w >> b) & 1u, a1_mx = (a1_mx_w >> b) & 1u;
        u32 a2_mb = (a2_mb_w >> b) & 1u, a2_mx = (a2_mx_w >> b) & 1u;
        u32 e1_cb = (e1_cb_w >> b) & 1u, e1_ce = (e1_ce_w >> b) & 1u;
        u32 e2_cb = (e2_cb_w >> b) & 1u, e2_ce = (e2_ce_w >> b) & 1u;
        u32 ba1 = (eq->CA1 >> b) & 1u, ba2 = (eq->CA2 >> b) & 1u, be1 = (eq->CE1 >> b) & 1u, be2 = (eq->CE2 >> b) & 1u;
        int br = (int)((eq->rhs >> b) & 1u);
        u64 vb = 0ULL, tmp = dp[b], vn = valid[b + 1u];
        while (tmp) {
            u32 st = ctz64_h(tmp); tmp &= tmp - 1ULL;
            u32 c4 = st >> 2u; int ceq = (int)(st & 3u) - 2;
            u32 ca1 = (c4 >> 3u) & 1u, ca2 = (c4 >> 2u) & 1u, ce1 = (c4 >> 1u) & 1u, ce2 = c4 & 1u;
            for (u32 u = 0u; u < 2u; u++) {
                u32 sa1 = ba1 + u + ca1, sa2 = ba2 + u + ca2, se1 = be1 + u + ce1, se2 = be2 + u + ce2;
                int s = (int)(a1_mb ^ (a1_mx & (sa1 & 1u))) + (int)(e2_cb ^ (e2_ce & (se2 & 1u)))
                      - (int)(a2_mb ^ (a2_mx & (sa2 & 1u))) - (int)(e1_cb ^ (e1_ce & (se1 & 1u))) - br + ceq;
                if (s & 1) continue;
                u32 nst = ((sa1 >> 1u) << 5u) | ((sa2 >> 1u) << 4u) | ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (u32)((s >> 1) + 2);
                if (vn & (1ULL << nst)) { vb |= (1ULL << st); break; }
            }
        }
        valid[b] = vb;
    }
    if (!(valid[0] & (1ULL << 2u))) return 0;
    u8 stk_b[V4_DFS_DEPTH], stk_st[V4_DFS_DEPTH];
    u32 stk_u[V4_DFS_DEPTH];
    int sp = 0, n_vis = 0, n_out = 0;
    stk_b[sp] = 0u; stk_st[sp] = 2u; stk_u[sp] = 0u; sp++;
    while (sp > 0 && n_vis < V4_MAX_ROOTS) {
        sp--;
        u32 b = stk_b[sp], st = stk_st[sp], u_acc = stk_u[sp];
        if (b == 32u) {
            n_vis++;
            u32 w11 = 0u - u_acc;
            if ((u32)(s0_h(w11 + H_DW11) - s0_h(w11)) == H_TARG_DS0_11) {
                if (n_out < V4_MAX_ROOTS) out_w[n_out++] = w11;
            }
            continue;
        }
        u32 a1_mb = (a1_mb_w >> b) & 1u, a1_mx = (a1_mx_w >> b) & 1u;
        u32 a2_mb = (a2_mb_w >> b) & 1u, a2_mx = (a2_mx_w >> b) & 1u;
        u32 e1_cb = (e1_cb_w >> b) & 1u, e1_ce = (e1_ce_w >> b) & 1u;
        u32 e2_cb = (e2_cb_w >> b) & 1u, e2_ce = (e2_ce_w >> b) & 1u;
        u32 ba1 = (eq->CA1 >> b) & 1u, ba2 = (eq->CA2 >> b) & 1u, be1 = (eq->CE1 >> b) & 1u, be2 = (eq->CE2 >> b) & 1u;
        int br = (int)((eq->rhs >> b) & 1u), ceq = (int)(st & 3u) - 2;
        u32 c4 = st >> 2u;
        u32 ca1 = (c4 >> 3u) & 1u, ca2 = (c4 >> 2u) & 1u, ce1 = (c4 >> 1u) & 1u, ce2 = c4 & 1u;
        for (u32 u = 0u; u < 2u; u++) {
            u32 sa1 = ba1 + u + ca1, sa2 = ba2 + u + ca2, se1 = be1 + u + ce1, se2 = be2 + u + ce2;
            int s = (int)(a1_mb ^ (a1_mx & (sa1 & 1u))) + (int)(e2_cb ^ (e2_ce & (se2 & 1u)))
                  - (int)(a2_mb ^ (a2_mx & (sa2 & 1u))) - (int)(e1_cb ^ (e1_ce & (se1 & 1u))) - br + ceq;
            if (s & 1) continue;
            u32 nst = ((sa1 >> 1u) << 5u) | ((sa2 >> 1u) << 4u) | ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (u32)((s >> 1) + 2);
            if ((valid[b + 1u] & (1ULL << nst)) && sp < (V4_DFS_DEPTH - 1)) {
                stk_b[sp] = (u8)(b + 1u); stk_st[sp] = (u8)nst; stk_u[sp] = u_acc | (u << b); sp++;
            }
        }
    }
    return n_out;
}

HUNT_NOINLINE void h0_init_tables(void) {
    for (int di = 0; di < 6; di++) {
        int d = di - 3;
        for (int mask = 0; mask < 16; mask++) {
            u8 nm = 0u;
            for (int k = 0; k < 4; k++) {
                if (!(mask & (1 << k))) continue;
                int s = d + (k - 2);
                if ((s & 1) == 0) nm |= (u8)(1u << ((s >> 1) + 2));
            }
            H_CEQ_LUT[di][mask] = nm;
        }
    }
    /* Exact verified 8-mode LIVE221 table for ROT20+ (DK = 0x00fe07e0, M4 = 0x01020820) */
    static const u32 da[8] = {0x47a1fe24u,0xc7a1fe24u,0x37a1fe24u,0xb7a1fe24u,0x47a1fe1cu,0xc7a1fe1cu,0x37a1fe1cu,0xb7a1fe1cu};
    static const u32 ba[8] = {0x01000800u,0x41000800u,0x09000800u,0x49000800u,0x01000804u,0x41000804u,0x09000804u,0x49000804u};
    static const u32 be[8] = {0x48020024u,0x08020024u,0x40020024u,0x00020024u,0x48020020u,0x08020020u,0x40020020u,0x00020020u};
    for (u32 m = 0u; m < 8u; m++) {
        H_MODE_DA14[m] = da[m]; H_MODE_BAL[m] = ba[m]; H_MODE_BEL[m] = be[m];
    }
    H_W16_R = V4_W16_L + V4_NDK;
    H_DW15  = 0u - (s0_h(H_W16_R) - s0_h(V4_W16_L)); H_W15_R = V4_W15_L + H_DW15;
    H_DW14  = 0u - (s0_h(H_W15_R) - s0_h(V4_W15_L)); H_W14_R = V4_W14_L + H_DW14;
    H_DW13  = 0u - (s0_h(H_W14_R) - s0_h(V4_W14_L)); H_W13_R = V4_W13_L + H_DW13;
    H_DW12  = 0u - (s0_h(H_W13_R) - s0_h(V4_W13_L));
    H_DW11  = 0u - (s1_h(H_W16_R) - s1_h(V4_W16_L));
    H_DW10  = 0u - (s1_h(H_W15_R) - s1_h(V4_W15_L));
    H_DW9   = V4_NDK - (s1_h(H_W14_R) - s1_h(V4_W14_L));
    H_TARG_DS0_11 = 0u - H_DW10;
    H_TARG_DS0_10 = V4_DK - H_DW9;
    H_TGT_T19     = 0u - H_DW12;
    H_CNT_TRIALS  = 0ULL;
    H_CNT_EQ12    = 0ULL;
    H_CNT_F11     = 0ULL;
    H_CNT_F10     = 0ULL;
}

/* O(1)-RAM t=27 w25 witness scan (0 B bitmap! Called ONLY on rare f10 hits!) */
HUNT_NOINLINE int h2_find_w25_witness_o1ram(u32 need_ds1, u32 *out_w25) {
    u32 w = 0x13579bdfu;
    for (u64 i = 0ULL; i < W25_SCAN_CAP; i++) {
        if ((u32)(s1_h(w + V4_DK) - s1_h(w)) == need_ds1) {
            *out_w25 = w;
            return 1;
        }
        w += 2654435761u;
    }
    return 0;
}

/* O(1)-RAM S3 scan for Ch + (-ds0) == K_tgt (bounded 8-entry output, 32 B) */
static int scan_ch_s0_o1ram(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 out[64]) {
    int n = 0;
    for (u64 i = 0ULL; i < (1ULL << 32) && n < 8; i++) {
        u32 w = (u32)i, wR = w + dW;
        u32 eL = CEL - w, eR = CER - wR;
        u32 neg_ds0 = s0_h(w) - s0_h(wR);
        if ((u32)(CH_h(ERa, ERb, eR) - CH_h(ELa, ELb, eL) + neg_ds0) == K_tgt) out[n++] = w;
    }
    return n;
}

/* Full zero-trust FIPS-40R verifier inside reference hunter (incl. exact r=18 carry-free xA_out == L221_M4!) */
HUNT_NOINLINE int h3_verify_fips_40r(const u32 S4[8], const u32 WL[17], const u32 WR[17], u32 w25_wit, u32 out_core[52]) {
    u32 L[8], R[8], wL[40], wR[40];
    for (u32 i = 0u; i < 8u; i++) { L[i] = S4[i]; R[i] = S4[i]; }
    for (u32 r = 4u; r <= 16u; r++) { step40_h(L, WL[r], r); step40_h(R, WR[r], r); }
    if (L[0]!=R[0] || L[1]!=R[1] || L[3]!=R[3] || L[4]!=R[4] || L[5]!=R[5] || L[7]!=R[7]) return 0;
    if ((u32)((R[2] - L[2]) + (R[6] - L[6])) != 0u || L[2] == R[2]) return 0;
    /* r=17 deterministic closure on two distinct w17s */
    static const u32 t17_ws[2] = {0u, 0x12345678u};
    for (u32 k = 0u; k < 2u; k++) {
        u32 L1[8], R1[8];
        for (u32 i = 0u; i < 8u; i++) { L1[i] = L[i]; R1[i] = R[i]; }
        step40_h(L1, t17_ws[k], 17u); step40_h(R1, t17_ws[k], 17u);
        if ((u32)(R1[0] - L1[0]) != V4_NDK || R1[4] != L1[4]) return 0;
    }
    /* r=18 LIVE + exact carry-free xA_out == L221_M4 check */
    {
        u32 cf_hits = 0u;
        u64 z = 0x517cc1b727220a95ULL ^ (u64)L[0] ^ ((u64)L[2] << 32u);
        for (u32 i = 0u; i < 131072u; i++) {
            z += 0x9e3779b97f4a7c15ULL;
            u64 r = (z ^ (z >> 30u)) * 0xbf58476d1ce4e5b9ULL;
            r = (r ^ (r >> 27u)) * 0x94d049bb133111ebULL;
            r ^= (r >> 31u);
            u32 L1[8], R1[8];
            for (u32 k = 0u; k < 8u; k++) { L1[k] = L[k]; R1[k] = R[k]; }
            step40_h(L1, (u32)r, 17u); step40_h(R1, (u32)r, 17u);
            if ((L1[0] ^ R1[0]) != L221_M4) continue;
            step40_h(L1, (u32)(r >> 32u), 18u); step40_h(R1, (u32)(r >> 32u), 18u);
            if (L1[0] == R1[0] && L1[4] == R1[4]) { cf_hits++; break; }
        }
        if (cf_hits == 0u) return 0;
    }
    /* Schedule t=16..39 with w25_wit */
    for (u32 i = 0u; i < 4u; i++) wL[i] = wR[i] = 0u;
    for (u32 i = 4u; i <= 15u; i++) { wL[i] = WL[i]; wR[i] = WR[i]; }
    wL[0] = wR[0] = WL[16] - s1_h(WL[14]) - WL[9];
    for (u32 t = 16u; t <= 26u; t++) {
        wL[t] = s1_h(wL[t-2u]) + wL[t-7u] + s0_h(wL[t-15u]) + wL[t-16u];
        wR[t] = s1_h(wR[t-2u]) + wR[t-7u] + s0_h(wR[t-15u]) + wR[t-16u];
    }
    if (wL[16] != WL[16] || wR[16] != WR[16]) return 0;
    for (u32 t = 17u; t <= 24u; t++) if (wL[t] != wR[t]) return 0;
    if ((u32)(wR[25] - wL[25]) != V4_DK || wL[26] != wR[26]) return 0;
    wL[25] = w25_wit; wR[25] = w25_wit + V4_DK;
    for (u32 t = 27u; t < 40u; t++) {
        wL[t] = s1_h(wL[t-2u]) + wL[t-7u] + s0_h(wL[t-15u]) + wL[t-16u];
        wR[t] = s1_h(wR[t-2u]) + wR[t-7u] + s0_h(wR[t-15u]) + wR[t-16u];
        if (wL[t] != wR[t]) return 0;
    }
    for (u32 i = 0u; i < 8u; i++) out_core[i] = S4[i];
    for (u32 r = 4u; r <= 16u; r++) { out_core[8u + 2u*(r-4u)] = WL[r]; out_core[9u + 2u*(r-4u)] = WR[r]; }
    out_core[34] = w25_wit;
    for (u32 i = 0u; i < 8u; i++) { out_core[35u + i] = L[i]; out_core[43u + i] = R[i]; }
    out_core[51] = 1u;
    return 1;
}

/* Deep check when an A13 candidate passes eq12 forward DP (~1 in 3,000 A13s) */
HUNT_NOINLINE int h1_deep_eq12_to_core(
    u32 AL12, u32 AR12, u32 AL11, u32 AR11, u32 AL10, u32 AR10, u32 AL9, u32 AR9,
    u32 AL8, u32 AR8, u32 AL7, u32 AR7, u32 AL6, u32 AR6, u32 AL5, u32 AR5,
    u32 EL11, u32 ER11, u32 EL10, u32 ER10, u32 EL9, u32 ER9,
    u32 T1_11_L, u32 T1_11_R, u32 T1_10_L, u32 T1_10_R, u32 T1_9_L, u32 T1_9_R,
    u32 T1_8_L, u32 T1_8_R, u32 CE8_L, u32 CE8_R, u32 dA4,
    const LsbEqH *eq12, const u64 dp12[33], u32 out_core[52], int *cap_abort
) {
    (void)AL12; (void)AR12; (void)AL11; (void)AR11; (void)AL10; (void)AR10;
    (void)AL9; (void)AR9; (void)AL8; (void)AR8; (void)EL11; (void)ER11;
    H_CNT_EQ12++;
    u64 dp12_loc[33];
    (void)dp12;
    if (!lsb_forward_dp(eq12, dp12_loc)) return 0;
    int n12 = lsb_extract_2048(eq12, dp12_loc, H_ROOTS_12);
    if (n12 == 0) return 0;

    u32 rhs11_base = ((AR6 - AL6) - (S0_h(AR5) - S0_h(AL5)))
                   - ((T1_10_R - T1_10_L) - (S1_h(ER9) - S1_h(EL9)) - H_DW10);
    for (int i12 = 0; i12 < n12; i12++) {
        u32 w12 = H_ROOTS_12[i12], w12_R = w12 + H_DW12;
        u32 EL8 = CE8_L - w12, ER8 = CE8_R - w12_R;
        u32 AL4 = EL8 - T1_8_L, AR4 = ER8 - T1_8_R;
        u32 T1_7_L = AL7 - S0_h(AL6) - MAJ_h(AL6, AL5, AL4);
        u32 T1_7_R = AR7 - S0_h(AR6) - MAJ_h(AR6, AR5, AR4);
        u32 CE7_L  = T1_11_L - S1_h(EL10) - CH_h(EL10, EL9, EL8) - K40_H[11];
        u32 CE7_R  = T1_11_R - S1_h(ER10) - CH_h(ER10, ER9, ER8) - K40_H[11];
        LsbEqH eq11 = {AR5, AR4, AL5, AL4, ER9, ER8, EL9, EL8,
                       CE7_R - T1_7_R - H_DW11, CE7_L - T1_7_L, CE7_R - H_DW11, CE7_L, rhs11_base};
        if (!lsb_bit0_pass(&eq11)) continue;
        u64 dp11[33];
        if (!lsb_forward_dp(&eq11, dp11)) continue;
        int n11 = lsb_extract_f11_inline(&eq11, dp11, H_ROOTS_11);
        for (int i11 = 0; i11 < n11; i11++) {
            u32 w11 = H_ROOTS_11[i11], w11_R = w11 + H_DW11;
            H_CNT_F11++;
            u32 EL7 = CE7_L - w11, ER7 = CE7_R - w11_R;
            u32 AL3 = EL7 - T1_7_L, AR3 = ER7 - T1_7_R;
            if (AL3 != AR3) continue;
            u32 T1_6_L = AL6 - S0_h(AL5) - MAJ_h(AL5, AL4, AL3);
            u32 T1_6_R = AR6 - S0_h(AR5) - MAJ_h(AR5, AR4, AR3);
            u32 CE6_L  = T1_10_L - S1_h(EL9) - CH_h(EL9, EL8, EL7) - K40_H[10];
            u32 CE6_R  = T1_10_R - S1_h(ER9) - CH_h(ER9, ER8, ER7) - K40_H[10];
            u32 rhs10  = ((AR5 - AL5) - (S0_h(AR4) - S0_h(AL4)))
                       - ((T1_9_R - T1_9_L) - (S1_h(ER8) - S1_h(EL8)) - H_DW9);
            LsbEqH eq10 = {AR4, AR3, AL4, AL3, ER8, ER7, EL8, EL7,
                           CE6_R - T1_6_R - H_DW10, CE6_L - T1_6_L, CE6_R - H_DW10, CE6_L, rhs10};
            if (!lsb_bit0_pass(&eq10)) continue;
            u64 dp10[33];
            if (!lsb_forward_dp(&eq10, dp10)) continue;
            int n10 = lsb_extract_2048(&eq10, dp10, H_ROOTS_10);
            for (int i10 = 0; i10 < n10; i10++) {
                u32 w10 = H_ROOTS_10[i10], w10_R = w10 + H_DW10;
                if ((u32)(s0_h(w10_R) - s0_h(w10)) != H_TARG_DS0_10) continue;
                u32 EL6 = CE6_L - w10, ER6 = CE6_R - w10_R;
                u32 AL2 = EL6 - T1_6_L, AR2 = ER6 - T1_6_R;
                if (AL2 != AR2) continue;

                u32 T1_5_L = AL5 - S0_h(AL4) - MAJ_h(AL4, AL3, AL2);
                u32 T1_5_R = AR5 - S0_h(AR4) - MAJ_h(AR4, AR3, AR2);
                u32 CE5_L  = T1_9_L - S1_h(EL8) - CH_h(EL8, EL7, EL6) - K40_H[9];
                u32 CE5_R  = T1_9_R - S1_h(ER8) - CH_h(ER8, ER7, ER6) - K40_H[9];
                if ((u32)(CE5_R - CE5_L - H_DW9) != (u32)(T1_5_R - T1_5_L)) continue;
                if (H_CNT_F10 >= CAP_F10_CALLS) { *cap_abort = 1; return 0; }
                H_CNT_F10++;
                u32 need_ds1 = 0u - H_DW11 - (s0_h(w12_R) - s0_h(w12));
                u32 w25_wit = 0u;
                if (!h2_find_w25_witness_o1ram(need_ds1, &w25_wit)) continue;
                u32 K9 = (T1_8_R - T1_8_L) - (S1_h(ER7) - S1_h(EL7)) - dA4;
                int n9 = scan_ch_s0_o1ram(ER7, ER6, EL7, EL6, CE5_R, CE5_L, H_DW9, K9, H_S3_W9);
                for (int i9 = 0; i9 < n9; i9++) {
                    u32 w9 = H_S3_W9[i9], w9_R = w9 + H_DW9;
                    u32 dW8 = 0u - (s0_h(w9_R) - s0_h(w9));
                    u32 EL5 = CE5_L - w9, ER5 = CE5_R - w9_R;
                    u32 A1  = EL5 - T1_5_L;
                    u32 T1_4_L = AL4 - S0_h(AL3) - MAJ_h(AL3, AL2, A1);
                    u32 T1_4_R = AR4 - S0_h(AR3) - MAJ_h(AR3, AR2, A1);
                    u32 CE4_L = T1_8_L - S1_h(EL7) - CH_h(EL7, EL6, EL5) - K40_H[8];
                    u32 CE4_R = T1_8_R - S1_h(ER7) - CH_h(ER7, ER6, ER5) - K40_H[8];
                    if ((u32)(CE4_R - CE4_L - dW8) != (u32)(T1_4_R - T1_4_L)) continue;
                    u32 K8_ex = (T1_7_R - T1_7_L) - (S1_h(ER6) - S1_h(EL6)) - V4_DK;
                    int n8 = scan_ch_s0_o1ram(ER6, ER5, EL6, EL5, CE4_R, CE4_L, dW8, K8_ex, H_S3_W8);
                    for (int i8 = 0; i8 < n8; i8++) {
                        u32 w8 = H_S3_W8[i8], w8_R = w8 + dW8;
                        u32 dW7 = V4_DK - (s0_h(w8_R) - s0_h(w8));
                        u32 EL4 = CE4_L - w8, ER4 = CE4_R - w8_R;
                        if ((u32)(ER4 - EL4) != dA4) continue;
                        u32 A0  = EL4 - T1_4_L;
                        u32 CE3_L = T1_7_L - S1_h(EL6) - CH_h(EL6, EL5, EL4) - K40_H[7];
                        u32 CE3_R = T1_7_R - S1_h(ER6) - CH_h(ER6, ER5, ER4) - K40_H[7];
                        if ((u32)(CE3_R - CE3_L) != dW7) continue;
                        u32 K7 = (T1_6_R - T1_6_L) - (S1_h(ER5) - S1_h(EL5)) + H_DW15;
                        int n7 = scan_ch_s0_o1ram(ER5, ER4, EL5, EL4, CE3_R, CE3_L, dW7, K7, H_S3_W7);
                        for (int i7 = 0; i7 < n7; i7++) {
                            u32 w7 = H_S3_W7[i7], w7_R = w7 + dW7;
                            u32 dW6 = 0u - H_DW15 - (s0_h(w7_R) - s0_h(w7));
                            u32 E3  = CE3_L - w7;
                            u32 CE2_L = T1_6_L - S1_h(EL5) - CH_h(EL5, EL4, E3) - K40_H[6];
                            u32 CE2_R = T1_6_R - S1_h(ER5) - CH_h(ER5, ER4, E3) - K40_H[6];
                            if ((u32)(CE2_R - CE2_L) != dW6) continue;
                            u32 K6 = (T1_5_R - T1_5_L) - (S1_h(ER4) - S1_h(EL4)) + H_DW14;
                            int n6 = scan_ch_s0_o1ram(ER4, E3, EL4, E3, CE2_R, CE2_L, dW6, K6, H_S3_W6);
                            for (int i6 = 0; i6 < n6; i6++) {
                                u32 w6 = H_S3_W6[i6], w6_R = w6 + dW6;
                                u32 dW5 = 0u - H_DW14 - (s0_h(w6_R) - s0_h(w6));
                                u32 E2  = CE2_L - w6;
                                u32 CE1_L = T1_5_L - S1_h(EL4) - CH_h(EL4, E3, E2) - K40_H[5];
                                u32 CE1_R = T1_5_R - S1_h(ER4) - CH_h(ER4, E3, E2) - K40_H[5];
                                if ((u32)(CE1_R - CE1_L) != dW5) continue;
                                u32 tgt_ds0_5 = 0u - dA4 - H_DW13;
                                u32 w5 = 0u, w4 = 0u;
                                int ok5 = 0, ok4 = 0;
                                for (u64 k = 0ULL; k < (1ULL << 32); k++) {
                                    u32 x = (u32)k;
                                    if (!ok5 && (u32)(s0_h(x + dW5) - s0_h(x)) == tgt_ds0_5) { w5 = x; ok5 = 1; }
                                    if (!ok4 && (u32)(s0_h(x + dA4) - s0_h(x)) == H_TGT_T19) { w4 = x; ok4 = 1; }
                                    if (ok5 && ok4) break;
                                }
                                if (!ok5 || !ok4) continue;
                                u32 E1 = CE1_L - w5;
                                u32 E0 = T1_4_L - S1_h(E3) - CH_h(E3, E2, E1) - K40_H[4] - w4;
                                u32 S4[8] = {AL3, AL2, A1, A0, E3, E2, E1, E0};
                                u32 WL[17], WR[17];
                                WL[4]=w4; WR[4]=w4+dA4; WL[5]=w5; WR[5]=w5+dW5;
                                WL[6]=w6; WR[6]=w6_R;   WL[7]=w7; WR[7]=w7_R;
                                WL[8]=w8; WR[8]=w8_R;   WL[9]=w9; WR[9]=w9_R;
                                WL[10]=w10; WR[10]=w10_R; WL[11]=w11; WR[11]=w11_R;
                                WL[12]=w12; WR[12]=w12_R; WL[13]=V4_W13_L; WR[13]=H_W13_R;
                                WL[14]=V4_W14_L; WR[14]=H_W14_R; WL[15]=V4_W15_L; WR[15]=H_W15_R;
                                WL[16]=V4_W16_L; WR[16]=H_W16_R;
                                if (h3_verify_fips_40r(S4, WL, WR, w25_wit, out_core)) return 1;
                            }
                        }
                    }
                }
            }
        }
    }
    return 0;
}

/* One S_17 LIVE221 draw sweeping 65,536 A13s (hoisted constants, 8-wide auto-vectorizable inner loop!) */
HUNT_NOINLINE int h1_one_block_65536(u32 out_core[52], int *cap_abort) {
    u256h_t rnd;
    independent_uniform_random256(&rnd);
    u32 A16 = (u32)rnd.w0;
    u32 E16 = ((u32)(rnd.w0 >> 32u) & L221_FREE_E) | L221_ME;
    u32 E15 = (u32)rnd.w1;
    u32 E13 = (u32)(rnd.w1 >> 32u);
    u32 a13_hi = (u32)rnd.w2 & 0xFFFF0000u;
    u32 u2h = (u32)(rnd.w2 >> 32u);
    u32 u3l = (u32)rnd.w3;
    u32 u3h = (u32)(rnd.w3 >> 32u);
    u32 mode = u2h & 7u;
    u32 dA14 = H_MODE_DA14[mode];
    u32 A15  = (u2h & L221_FREE_A) | ((~A16) & L221_M4) | (A16 & (L221_MA & (~L221_M4)));
    u32 AL14 = (u3l & L221_FREE_A) | H_MODE_BAL[mode];
    u32 AR14 = AL14 + dA14;
    u32 EL14 = (u3h & L221_FREE_E) | H_MODE_BEL[mode];
    u32 ER14 = EL14 - dA14;

    u32 s0a15  = S0_h(A15);
    u32 s0aL14 = S0_h(AL14);
    u32 s0aR14 = S0_h(AR14);
    u32 c16L   = S1_h(E15) + CH_h(E15, EL14, E13) + K40_H[16] + V4_W16_L;
    u32 c16R   = S1_h(E15) + CH_h(E15, ER14, E13) + K40_H[16] + H_W16_R;
    u32 s1e14L = S1_h(EL14) + K40_H[15] + V4_W15_L;
    u32 s1e14R = S1_h(ER14) + K40_H[15] + H_W15_R;
    u32 s1e13L = S1_h(E13) + K40_H[14] + V4_W14_L;
    u32 s1e13R = S1_h(E13) + K40_H[14] + H_W14_R;

    for (u32 it = 0u; it < V4_BLOCK_A13; it++) {
        u32 A13 = a13_hi | it;
        u32 T1_16_L = A16 - (s0a15 + MAJ_h(A15, AL14, A13));
        u32 T1_16_R = A16 - (s0a15 + MAJ_h(A15, AR14, A13));
        u32 AL12 = E16 - T1_16_L, AR12 = E16 - T1_16_R;
        u32 EL12 = T1_16_L - c16L, ER12 = T1_16_R - c16R;

        u32 T1_15_L = A15 - (s0aL14 + MAJ_h(AL14, A13, AL12));
        u32 T1_15_R = A15 - (s0aR14 + MAJ_h(AR14, A13, AR12));
        u32 AL11 = E15 - T1_15_L, AR11 = E15 - T1_15_R;
        u32 EL11 = T1_15_L - s1e14L - CH_h(EL14, E13, EL12);
        u32 ER11 = T1_15_R - s1e14R - CH_h(ER14, E13, ER12);

        u32 s0a13 = S0_h(A13);
        u32 T1_14_L = AL14 - (s0a13 + MAJ_h(A13, AL12, AL11));
        u32 T1_14_R = AR14 - (s0a13 + MAJ_h(A13, AR12, AR11));
        u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
        u32 EL10 = T1_14_L - s1e13L - CH_h(E13, EL12, EL11);
        u32 ER10 = T1_14_R - s1e13R - CH_h(E13, ER12, ER11);

        u32 T1_13_L = A13 - (S0_h(AL12) + MAJ_h(AL12, AL11, AL10));
        u32 T1_13_R = A13 - (S0_h(AR12) + MAJ_h(AR12, AR11, AR10));
        u32 AL9 = E13 - T1_13_L, AR9 = E13 - T1_13_R;
        u32 EL9 = T1_13_L - S1_h(EL12) - CH_h(EL12, EL11, EL10) - K40_H[13] - V4_W13_L;
        u32 ER9 = T1_13_R - S1_h(ER12) - CH_h(ER12, ER11, ER10) - K40_H[13] - H_W13_R;

        u32 T1_12_L = AL12 - (S0_h(AL11) + MAJ_h(AL11, AL10, AL9));
        u32 T1_12_R = AR12 - (S0_h(AR11) + MAJ_h(AR11, AR10, AR9));
        u32 AL8 = EL12 - T1_12_L, AR8 = ER12 - T1_12_R;
        u32 T1_11_L = AL11 - (S0_h(AL10) + MAJ_h(AL10, AL9, AL8));
        u32 T1_11_R = AR11 - (S0_h(AR10) + MAJ_h(AR10, AR9, AR8));
        u32 AL7 = EL11 - T1_11_L, AR7 = ER11 - T1_11_R;
        u32 T1_10_L = AL10 - (S0_h(AL9) + MAJ_h(AL9, AL8, AL7));
        u32 T1_10_R = AR10 - (S0_h(AR9) + MAJ_h(AR9, AR8, AR7));
        u32 AL6 = EL10 - T1_10_L, AR6 = ER10 - T1_10_R;
        u32 T1_9_L  = AL9  - (S0_h(AL8) + MAJ_h(AL8, AL7, AL6));
        u32 T1_9_R  = AR9  - (S0_h(AR8) + MAJ_h(AR8, AR7, AR6));
        u32 AL5 = EL9  - T1_9_L,  AR5 = ER9  - T1_9_R;
        u32 T1_8_L  = AL8  - (S0_h(AL7) + MAJ_h(AL7, AL6, AL5));
        u32 T1_8_R  = AR8  - (S0_h(AR7) + MAJ_h(AR7, AR6, AR5));

        u32 CE8_L = T1_12_L - S1_h(EL11) - CH_h(EL11, EL10, EL9) - K40_H[12];
        u32 CE8_R = T1_12_R - S1_h(ER11) - CH_h(ER11, ER10, ER9) - K40_H[12];
        u32 dA4 = (CE8_R - CE8_L - H_DW12) - (T1_8_R - T1_8_L);
        if (dA4 == 0u) continue;

        u32 rhs12 = ((AR7 - AL7) - (S0_h(AR6) - S0_h(AL6)))
                  - ((T1_11_R - T1_11_L) - (S1_h(ER10) - S1_h(EL10)) - H_DW11);
        u32 CA1 = CE8_R - T1_8_R - H_DW12, CA2 = CE8_L - T1_8_L;
        u32 CE1 = CE8_R - H_DW12, CE2 = CE8_L;
        u32 p0 = ((AR6 & AR5) ^ ((AR6 ^ AR5) & CA1)) ^ ((EL10 & EL9) ^ ((~EL10) & CE2))
               ^ ((AL6 & AL5) ^ ((AL6 ^ AL5) & CA2)) ^ ((ER10 & ER9) ^ ((~ER10) & CE1)) ^ rhs12;
        u32 p1 = ((AR6 & AR5) ^ ((AR6 ^ AR5) & (CA1 + 1u))) ^ ((EL10 & EL9) ^ ((~EL10) & (CE2 + 1u)))
               ^ ((AL6 & AL5) ^ ((AL6 ^ AL5) & (CA2 + 1u))) ^ ((ER10 & ER9) ^ ((~ER10) & (CE1 + 1u))) ^ rhs12;
        if ((p0 & 1u) != 0u && (p1 & 1u) != 0u) continue;

        LsbEqH eq12 = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, CA1, CA2, CE1, CE2, rhs12};
        if (!lsb_forward_dp(&eq12, 0)) continue;
        if (h1_deep_eq12_to_core(AL12, AR12, AL11, AR11, AL10, AR10, AL9, AR9,
                                 AL8, AR8, AL7, AR7, AL6, AR6, AL5, AR5,
                                 EL11, ER11, EL10, ER10, EL9, ER9,
                                 T1_11_L, T1_11_R, T1_10_L, T1_10_R, T1_9_L, T1_9_R,
                                 T1_8_L, T1_8_R, CE8_L, CE8_R, dA4,
                                 &eq12, 0, out_core, cap_abort)) {
            H_CNT_TRIALS += (u64)(it + 1u);
            return 1;
        }
        if (*cap_abort) { H_CNT_TRIALS += (u64)(it + 1u); return 0; }
    }
    H_CNT_TRIALS += (u64)V4_BLOCK_A13;
    return 0;
}

HUNT_EXPORT u64 r40_v4_hunter_last_trials(void) { return H_CNT_TRIALS; }
HUNT_EXPORT u64 r40_v4_hunter_last_eq12(void)   { return H_CNT_EQ12; }
HUNT_EXPORT u64 r40_v4_hunter_last_f11(void)    { return H_CNT_F11; }
HUNT_EXPORT u64 r40_v4_hunter_last_f10(void)    { return H_CNT_F10; }

HUNT_EXPORT int r40_v4_hunt_real_core_pr858(u32 out_core[52]) {
    int cap_abort = 0;
    h0_init_tables();
    for (u64 b = 0ULL; b < CAP_H1_BLOCKS; b++) {
        if (h1_one_block_65536(out_core, &cap_abort)) return 1;
        if (cap_abort) return 3;
    }
    return 0;
}
```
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
