# R40 Real-Core Door (`S6-float`, family of 4 k0- cores over one `S_17`) Single-Attempt Window Loop, `0 B` Online RAM: Exact Site-Matrix Gate Ledger and Exact-Fiber Yield Certificate (`time_log2 = 204.904057489923`)
## 1. Executive Summary & Claimed Resource Bounds
An ordinary 2-block collision attack on **40-round SHA-256** (`sha256-r40-prefix-v1`) under **`collision-gates-v3`** (`D = 60,998`, `N = 69,058`, `<= 1 MiB`). Each of the `W_CV_WIN = 65,536` draws of a window takes two fresh independent uniform 256-bit oracle words (the sixteen words of a Block-0 `B_0`), computes `CV_1 = compress40(IV, B_0)` in full and compares `CV_1[0]`, `CV_1[1]` with the four head pairs of the core (three distinct first words); the draws share nothing, so their hit events are independent. A draw whose `CV_1[0..1]` is one of the four head pairs (`4 x 2^-64`) reaches a confirm step that floats `CV_1[2]`, `CV_1[3]` into the Block-1 words `W_5`, `W_4`, tests the exact fibers, solves `W_0..W_3` by inverting rounds `0..3`, tests `W_16` and `F_25`, and confirms the pair with two full `compress40` calls. The core is an exhibited object (the four heads of one core found by a GPU search, on one `S_17`, pairwise distinct head pairs): the `156` literals `R40_Knn_*` of Appendix A are the records of the four heads (non-uniform advice); the search that found the records and the derivation of the literals from them are charged in `B_pre` (Appendix D, Table D.3); no existence premise and no table in the online program; online RAM is code, `.rodata` and `0.5 KiB` of `.bss`.
| Metric | Claimed Value | Derivation |
|---|---:|---|
| **Normalized Gate Complexity (`time_log2`)** | **`204.904057489923`** | `ceil_12(log2(B_total / 60,998))`; `B_total = 2,934,831,240,233,798,936,004,906,604,230,181,444,814,616,362,699,662,932,347,267,241,192` (point estimate `204.904057`) |
| **Online Window Cost (`B_win`)** | **`4,922,763,718`** | `4,788,715,841` prim (Table 8.1B) + `786,693` CFG (4.2A) + `106,980,864` WE-mux (4.2B) + `26,280,320` call frames (4.2C) |
| **Independent Windows (`G_WIN`)** | **`596,175,524,228,928,457,379,377,029,899,159,065,174,979,636,838,648,013,686`** | `G_WIN = ceil(ln(100 / 61) / p_win)`, `ln(100 / 61) = 0.49429632`, `p_core = 1`, `p_win = (1 - (1 - p_hit)^N)(1 - eps)` with `N = 65,536` independent draws (Section 9.0), `p_hit >= 2^-205.6203` (derived once, in Section 9.0) |
| **Peak Static RAM** | **`20` (`<= 1 MiB`)** | one unified object of Appendices A, B, D: `.text` `22,947 B` + `.rodata` `816 B` + `.data` `0 B` + `.bss` `992 B` + bounded stack `16,384 B` + `256 B` caller output buffers = `41,395 B` (Section 8.4, Appendix D.1, measured) |
| **Preprocessing / Advice** | **`79.7` / `624 B`** | the charge of the whole search and derivation of Appendix D (`B_pre = 60,429,285,081,550,270,401,058,923,040` gates = `2^95.609`, `2^79.713` hash equivalents; seventeen ledger categories, Table D.3; charged once in `B_total`) / the `156` `32`-bit core literals of Appendix A (`624` B of non-uniform advice) |
| **Success Probability** | **`0.39`** | `p_core x p_online = 1 x (1 - exp(-G_WIN p_win)) >= 0.39` (Section 9.0) |
## 2. Target, Message Family and Hit Event
Target `sha256-r40-prefix-v1` (`ordinary-collision`, unmodified 40-round FIPS-180-4 SHA-256, standard `IV`). A window is a batch of `65,536` draws; every draw takes a fresh uniform `B_0` (two independent oracle words); `CV_1 = compress40(IV, B_0)` is the unmodified Davies-Meyer output (all `256` bits of `CV_1` float). Block 1 is the pair `(M_L, M_R)`: `W_L[0..3] = W_R[0..3]` are solved from `CV_1`; `W_5' = W_5* + e_2* - e_2` and `W_4' = W_4* + (e_1* + Ch(e_4, e_3, e_2*)) - (e_1 + Ch(e_4, e_3, e_2))` absorb the free words `CV_1[2]`, `CV_1[3]` (`e_1`, `e_2` are the two floating state words after round `3`; `*` marks the core constants); `W_R = W_L + dW` on words `4` and `5`; `W[6..15]` are core constants. The pair collides iff `compress40(CV_1, M_L) == compress40(CV_1, M_R)`. For every `CV_1` whose `CV_1[0..1]` is the head pair `(A0, B0)` of a core, the rounds `4..17` of both lanes are those of the core whenever `W_4'`, `W_5'` lie in the exact fibers `F_4`, `F_5` (an identity of the unmodified round function, Sections 3 and 9); the remaining conditions are the exact `W_16` match, the exact `F_25` fiber, and a probabilistic tail (Part A `r = 17..21`, Part B `r = 22..25`) that the confirm step evaluates by running the pair.
## 3. Algorithm and Gates
1. **Fresh `B_0` per draw:** two independent uniform `256`-bit oracle words (`independent_uniform_random256`, `0` gates) are the sixteen words of `B_0`; `draw_cv40` runs the full `40` rounds of `compress40(IV, B_0)` (the operation count of `compress40_reg`); nothing is shared between draws, in particular no prefix of `B_0`. `independent_uniform_random256` is the organizer's randomness oracle: in the cost model `collision-gates-v3` (which inherits the `old_word_ram_primitive_caps` of `collision-gates-v2.json`, l.4-5 of v3) the primitives `not256`, `move256`, `load-immediate256`, `fixed-shift256`, `fixed-rotate256`, `one-word-load256`, `one-word-store256` and `independent-uniform-random256` are capped at `0` gates (l.242-311 of v2), so the two oracle words of every draw (`2 x 65,536` per window, `G_WIN` windows) are priced as the cost model prescribes, while the surrounding comparisons, branches and arithmetic and the `K_f = 2` call frame of the oracle (Table 4.2C, row `independent_uniform_random256`) are charged.
2. **Head, word 0** (every draw): accept iff `CV_1[0]` is one of the 3 first words of the heads (`3 x 2^-32`). **Head, word 1** (executed on the survivors, at most `CAP_G1 = 4` times): the pair `(CV_1[0], CV_1[1])` is compared with each of the 4 head pairs (`4 x 2^-64` of the draws pass) and a match selects `confirm_k<nn>` of that core. The two words of a head pair are exactly the words `CV_1[0]`, `CV_1[1]` of the constant `(A0, B0)` of that core obtained by running rounds `3, 2` of Block 1 backwards from `S_4`; `CV_1[2..7]` are not tested.
3. **Confirm** (executed on the head survivors, at most `CAP_G2 = 4` times): `CV_1` is the value of the draw; `e_2 = a_2 - T2_1 + CV_1[2]`, `W_5'`, then the `F_5` test `s0(W_5' + dW_5) - s0(W_5') == DS0_5_TGT`; `e_1 = a_1 - T2_0 + CV_1[3]`, `W_4'`, then the `F_4` test (same form); `W_3 .. W_0` by inverting rounds `3 .. 0` (the e-chain), the `G16` test `W_0 + s0(W_1) == W_16 - s1(W_14) - W_9`; schedule words `16, 17, 18, 19, 21, 23, 25` of both lanes and the `F_25` test `s1(W_25^L + DK) - s1(W_25^L) == NEED_DS1_25` and `W_25^R - W_25^L == DK`; two `compress40_reg` calls on `(CV_1, M_L)` and `(CV_1, M_R)` and a 256-bit equality; on success the pair is written to `OUTBUF_*` and the outer loop stops. The outer loop runs `G_WIN` windows (`256`-bit counter). The caps are tiny (`4`) and the abort path `R40_CAP_ABORT` ends the window; its probability is bounded in Section 9.0 (`eps`).
4. **Why the floated words do not change the later rounds:** `T1_4`, `T1_5` and every later round value depend on `e_1` (round 4) and `e_2` (round 5) only through the sums `h + Ch(e, f, g) + W`; `W_4'`, `W_5'` are chosen so that these sums equal the core's, hence `S_5`, `S_6` and all later states (so `S_17^L`, `S_17^R`) equal the core's for every `CV_1` with `CV_1[0..1] = (A0, B0)`. `W_4'`, `W_5'` enter the schedule (`W_19`, `W_20`, `W_21`, ...) and must satisfy the exact conditions `F_4`, `F_5`; `W_16 .. W_25` are evaluated by the program, not assumed.
## 4. Freestanding Architecture & Exhibited Control Circuits
- **Shipping Engine (Appendix A):** single-file freestanding C99 (`806 lines`, `40,239 B`, SHA-256 `e61f3762b0d0ff46b7c387d2c6b700dc176eb39452ca3760a8cb16195be86e5a`); `0` warnings under the one flag set of Section D.1 (`-std=c99 -ffreestanding -fno-builtin -Wno-psabi -fno-unwind-tables -fno-asynchronous-unwind-tables -fcf-protection=none -Oz -fno-tree-loop-distribute-patterns -mno-sse -mno-mmx -mstringop-strategy=loop -Wall -Wextra -Werror -fstack-usage`); `nm -u` = `U independent_uniform_random256` ONLY.
- **Control Circuits (Appendix B):** `appB_r40_v4real.c` (`3,126 B`) exhibits the 3-gate 1-hot decision cell, the `3g/bit` write-enable mux and the call-frame mux, and executes them (`v87_ctrl_circuit_selftest() = 0`).
- **Linked object (measured, `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`, one flag set, `ld -r a.o b.o d.o`; command and section sizes in Section D.1):** `-fstack-usage` of Appendix A: `r40_find_sha256_r40_collision 224`, `r40_run_online_window 288`, `confirm_k<nn> 448`, `compress40_reg 136`, `draw_cv40 104` (deepest chain `1096 B`); largest single frame of Appendix D `112 B` (`derive_advice_bounded`), whose recursion (`mh_bt_one`) is bounded by `CAP_BT_DEPTH = 64` (stack budget `16,384 B`); `nm -u u_r40.o` = `independent_uniform_random256` only; `objdump -d`: `0` `rep movs`, `0` `rep stos`, `0` `%xmm/%ymm/%zmm` operands; call sites in Appendix A: `compress40_reg` x `8`, `draw_cv40` x `1`, `store_u256_be` x `8` `store_u32_be` x `8` (all in `store_u256_be`).
### 4.2 Control, Write-Enable & Call-Frame Totals (exact column sums of Table 8.1A)
- `cfg_1hot_online`: `262,231` decisions x `3` g = `786,693` g/window. `cfg_scalar_wemux_online`: `35,660,288` bit-executions x `3` g = `106,980,864` g/window.
#### Table 4.2A: Complete Online 1-Hot CFG Derivation (`cfg_1hot_online`, `3` gates/decision)
Circuit (`cfg_decision_cell_3g`, Appendix B): each decision costs `3` gates = `2` AND (`t_en = cur & cond`, `f_en = cur & ~cond`) + `1` OR (`join`); fan-out is free. Every owner's total is `d x executions` of its row in Table 8.1A; sites with `d = 0` (`FN_draw_cv40`, `DRAW_oracle_words`, `FN_compress40_reg`) are not owners; the decisions of the confirm body are every `if`, `&&` and `||` of its text.
| Owner (Table 8.1A site) | Source decision | Executions/Window | `d` | Decisions/Window | `cfg_1hot` Gates/Window (`3 x Dec`) |
|---|---|---:|---:|---:|---:|
| `S0_outer_driver` | `r40_find_sha256_r40_collision`: `while (uorder256_lt(win, G_WIN_256))` and `if (rc == R40_FOUND)` | 1 | 2 | 2 | 6 |
| `LOOP_cvi_head` | `for (cvi < R40_W_CV_WIN)` loop head of the draw loop | 65,537 | 1 | 65,537 | 196,611 |
| `DRAW_head1_cmp` | Head words: `if (cv_a != A0 && cv_a != A0' && ...) continue;` (3 distinct first words) | 65,536 | 3 | 196,608 | 589,824 |
| `CAP_G1_and_head2` | Cap check `if (CNT_G1 >= R40_CAP_G1)` and the 4 dispatch tests `if (cv_a == R40_Knn_HEAD_A0 && cv_b == R40_Knn_HEAD_B0)` (billed in full) | 4 | 10 | 40 | 120 |
| `CAP_G2_and_confirm` | Cap check `if (CNT_G2 >= R40_CAP_G2)`, `if (confirm_k<nn>(b0_lo, b0_hi, cv))` and the `9` branches of the confirm body (`F_5`, `F_4`, `G16`, `F_25` and the `256`-bit digest equality, with their `&&` / `||` terms) | 4 | 11 | 44 | 132 |
| **TOTAL `cfg_1hot_online` (`5` owners, `0` omitted functions)** | | | | **`262,231`** | **`786,693`** |
#### Table 4.2B: Complete `3g/bit` Write-Enable Mux Inventory (`cfg_scalar_wemux_online`)
Circuit (`wemux_bit_3g`, Appendix B): each bit of a file-scope register write or loop-carried merge is one 2:1 mux `(we & new) | (~we & old)` = `3` gates/bit. Locals that stay in SSA values are not write-enabled; the destinations below are the file-scope objects and loop-carried registers of Appendix A, grouped by owner:
| Owner | Destination(s) (`name(bits)`) | Executions/Window | Bits/Execution | Bit-Execs/Window | `3g/bit` Gates/Window |
|---|---|---:|---:|---:|---:|
| `r40_find_sha256_r40_collision` | `win` (`256b`, `add256` per window) | 1 | 256 | 256 | 768 |
| draw loop | `b0_lo`, `b0_hi` (`2 x 256b`, written by the oracle through the pointer) and the `cvi` loop counter (`32b`): one write set per draw | 65,536 | 544 | 35,651,584 | 106,954,752 |
| head-word-0 survivor | `CNT_G1` increment (`32b`) | 4 | 32 | 128 | 384 |
| `confirm_k<nn>` (head survivor) | `CNT_G2` increment (`32b`) + `OUTBUF_0..7` (`8 x 256b`) | 4 | 2080 | 8,320 | 24,960 |
| **TOTAL `cfg_scalar_wemux_online`** | | | | **`35,660,288`** | **`106,980,864`** |
#### Table 4.2C: `K_f > 1` call frames (`3*(K_f-1)*w_arg + (K_f-1)*w_ret + 3*K_f` g/call; compiled calls from `objdump -d` of the linked object)
| Callee | `K_f` | `w_arg` | `w_ret` | Max Calls/Window | Gates/Call | Gates/Window |
|---|---:|---:|---:|---:|---:|---:|
| `compress40_reg` | 8 | 768 | 256 | `8` | `17,944` | `143,552` |
| `store_u256_be` | 8 | 320 | 0 | `8` | `6,744` | `53,952` |
| `store_u32_be` | 8 | 96 | 0 | `64` | `2,040` | `130,560` |
| `independent_uniform_random256` | 2 | 64 | 0 | `131,072` | `198` | `25,952,256` |
| **TOTAL `call_frame_mux_online`** | | | | | | **`26,280,320`** |
**Derivation of every `K_f`, width and `nc` of Table 4.2C** (Appendix A, `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` with the one flag set of Section D.1, `objdump -d` of the linked object): `compress40_reg` has `8` compiled call sites (two in each of the 4 `confirm_k<nn>`: left pair, right pair), so `K_f = 8` and at most `2 x CAP_G2 = 8` calls per window; `w_arg = 3 x 256b` (`cvw`, `m07`, `m815`), `w_ret = 256b`. `store_u256_be` has `8` call sites in `r40_find_sha256_r40_collision` (one per output word, executed once on success): `K_f = 8`, `w_arg = 64b + 256b`, `w_ret = 0`, `8` calls. `store_u32_be` has `8` compiled call sites (all in `store_u256_be`, which executes them `8` times per call: `64` calls in all), so `K_f = 8`. `independent_uniform_random256` (the external oracle, `0` gates in its body; `extern void independent_uniform_random256(u256_t *out)`) has `2` compiled call sites in the linked object (`objdump -dr a.o`: two `R_X86_64_PLT32` relocations to it, one per output word `b0_lo`, `b0_hi`), each executed once per draw: `K_f = 2`, `w_arg = 64b` (the `out` pointer), `w_ret = 0`, `2 x 65,536 = 131,072` calls per window. Every other function has `K_f = 1` (`0` g): `draw_cv40` (called once, from the draw loop), each `confirm_k<nn>` (called once, from its dispatch test), `r40_run_online_window`, `r40_find_sha256_r40_collision` are called once from one site.
## 8. Gate-Ledger Accounting
### 8.1 Table 8.1A: Site matrix (primitives per execution, decisions `d`, write-enable bits `wb`, executions per window)
The head word 1 is billed at `CAP_G1` executions (one per head-word-0 survivor), the confirm at `CAP_G2`; the confirm row is the operation count of the text of `confirm_k01` (the 21 bodies are the same text up to the core number) plus the cap check and the counter increment (rotations, shifts and packs are wiring; `S0, S1, s0, s1 = 2` xor, `CH = 2` xor + and, `MAJ = 2` xor + `2` and); `compress40_reg` is billed in its own row.
| Site | Executions/Window | d | wb | Primitives per execution | Gates/Window |
|---|---:|---:|---:|---|---:|
| `S0_outer_driver` | 1 | 2 | 256 | int1_select:3 int32_equal:1 int64_add:4 int64_not_equal:3 int64_ucompare:7 | 4,254 |
| `LOOP_cvi_head` | 65,537 | 1 | 0 | int32_ucompare:1 | 8,388,736 |
| `FN_draw_cv40` | 65,536 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 4,757,389,312 |
| `DRAW_oracle_words` | 65,536 | 0 | 544 | int32_add:1 | 117,047,296 |
| `DRAW_head1_cmp` | 65,536 | 3 | 0 | int32_not_equal:3 | 12,976,128 |
| `CAP_G1_and_head2` | 4 | 10 | 32 | int32_ucompare:1 int32_add:1 int32_equal:8 | 3,636 |
| `CAP_G2_and_confirm` | 4 | 11 | 2080 | int32_add:64 int32_and:7 int32_not_equal:5 int32_subtract:20 int32_ucompare:1 int32_xor:92 int64_not_equal:4 | 93,300 |
| `FN_compress40_reg` | 8 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 580,736 |
### 8.1B Table 8.1B: primitive rows (count per window x organizer cap)
| Row | Count/Window | Cap | Gates/Window |
|---|---:|---:|---:|
| `int1_select` | 3 | 3 | 9 |
| `int32_add` | 23,661,636 | 154 | 3,643,891,944 |
| `int32_and` | 5,243,548 | 32 | 167,793,536 |
| `int32_equal` | 33 | 63 | 2,079 |
| `int32_not_equal` | 196,628 | 63 | 12,387,564 |
| `int32_subtract` | 80 | 154 | 12,320 |
| `int32_ucompare` | 65,545 | 125 | 8,193,125 |
| `int32_xor` | 29,888,432 | 32 | 956,429,824 |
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
Online (Appendix A): objects in `.bss` (`OUTBUF_0..7`, `CNT_G1`, `CNT_G2`) and on the stack (deepest chain `1096 B`) at fixed offsets; the `256` bytes of the caller output buffers `out_m0`, `out_m1` are written through the caller's pointers on the `R40_FOUND` exit and are priced by the ledger category `found_output_serial_stores` (`256` byte stores at the `ab = 59` cap, Table D.3). Offline (Appendix D): the arrays of the inventory of Section D.1, in one unified arena of `41,395 B` (`.text` + `.rodata` + `.bss` + `16,384 B` stack + `256 B`) inside `1 MiB` (`ab = 15`, `32,768` words of `256` bits), with every offline memory operation billed in Tables D.2 and D.3; there is no table, no panel and no `DISC_MEM` in the online program.
- **Exact Per-Window & Total Gate Bounds:** `B_win = 4,922,763,718` = `4,788,715,841` + `786,693` + `106,980,864` + `26,280,320`; `G_WIN = 596,175,524,228,928,457,379,377,029,899,159,065,174,979,636,838,648,013,686`; `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre (`60,429,285,081,550,270,401,058,923,040`) = 2,934,831,240,233,798,936,004,906,604,230,181,444,814,616,362,699,662,932,347,267,241,192`; `time_log2 = 204.904057489923`.
### 8.5 Random-word draws (`owr_rand256`)
| Row | Cap | Gates per draw | Draws | Count |
|---|---|---:|---:|---|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|78,141,918,311,734,110,765,629,706,062,942,576,990,614,930,959,715,272,449,851,392|G_WIN x 65,536 x 2 = 596,175,524,228,928,457,379,377,029,899,159,065,174,979,636,838,648,013,686 x 65,536 x 2 (two oracle words per draw, `b0_lo`, `b0_hi`)|
The cost of the oracle symbol is the entry `independent-uniform-random256 = 0` of `old_word_ram_primitive_caps` in the organizer cost model: `collision-gates-v3.json` l.4-5 inherits the zero-gate row of `collision-gates-v2.json`, l.190, `randomness`: `An independent uniform random256 supplies fresh input bits at zero gate cost; seed expansion, sampling and rejection logic remain charged` (l.310 lists the primitive `independent-uniform-random256`, and the ledger engine builds `primitive_caps["independent-uniform-random256"]` from it). Seed expansion and sampling logic of this program (the two `compress40` message words of a window) are counted operations.
## 9. Yield Certificate
### 9.0 Derivation of `G_WIN` (the only one)
The heads are an exhibited object (Appendix A literals, Appendix C record) and were found by a search whose whole recorded work is priced in `B_pre` (Appendix D, Table D.3), so `p_core = 1` for the online search and the online search must succeed with probability `0.39`: `1 - exp(-G_WIN p_win) >= 0.39`, i.e. `G_WIN p_win >= -ln(1 - 0.39) = ln(100 / 61) = 0.49429632`, i.e. `G_WIN = ceil(0.49429632 / p_win)` (exact `Decimal`).
**Credit of the draws of a window (independence).** Every draw takes two fresh independent uniform `256`-bit oracle words as its `B_0` and shares nothing with the other draws, so the hit events of the `N = 65,536` draws of a window are independent: `p_win = 1 - (1 - p_hit)^N` exactly (the verifier sums the binomial series; `N p_hit` is about `2^-199`), and different windows are independent. No pairwise or tail premise is used. The hit of a window is lost to a cap abort only if at least `4` other draws pass the first head word; those draws are independent of the hit draw, so the conditional probability is at most `C(N - 1, 4) (2 x 2^-32)^4 < 2^-53` (passing both head words is a subset of that event); the entry uses `eps = 2^-53`: `p_win = (1 - (1 - p_hit)^N)(1 - eps)`. Both statements use only that the first head word of one draw is uniform (`H1`).
### 9.1 Stage factors of `p_hit` (all per draw)
| Factor (per draw, for core `k` with head `(A0_k, B0_k)`) | Value | Basis |
|---|---:|---|
| Head: `CV_1[0..1] = (A0_k, B0_k)` | `2^-64` for each of `4` cores | two uniform `32`-bit words of `CV_1` (`H1`); the `4` head pairs are pairwise distinct, so the events of different cores are disjoint and their probabilities add |
| `F_4`, `F_5` | `F4_k / 2^32`, `F5_k / 2^32` (per-core table below) | exact counts over all `2^32` values of the fibers `s0(W + dW_4) - s0(W) = DS0_4_TGT` and `s0(W + dW_5) - s0(W) = DS0_5_TGT`; `W_4'` is a bijective function of `CV_1[3]` given `CV_1[0..2]`, `W_5'` of `CV_1[2]` |
| `W_16` (`G16`) | `2^-32` | `W_0` is a bijective function of `CV_1[7]` given the other words (exact) |
| `F_25` | `F25_k / 2^32` (per-core table below) | exact count of `s1(x + DK) - s1(x) = NEED_DS1_25` over `2^32` values; the structural condition `W_25^R - W_25^L = DK` holds identically |
| Stage 4 Part A (`r = 17..21`) | per `S_17` family (table below), one-sided Clopper-Pearson lower bound at `alpha = 0.01 / 1` per family | counts of the program of Appendix F (unmodified FIPS steps `r = 17..21` of both lanes from the `S_17` of the exhibited core on five uniform words `W_17..W_21`, predicate at `S_22`), `N = 2^36` (first row of Table 9.1D, the only row used); the same event with the SHA-256 message schedule on uniform `W_0..W_3` is counted in Appendix G (Table 9.1E); in every family all survivors of `r = 20` pass `r = 21` for every `W_21`, so `W_20` and `W_21` are not constrained by the stage predicates |
| Stage 4 Part B (`r = 21..25`) | `2^-29.1001` (two-sigma conservative, pooled over `12` independent runs on the `4` heads) | exact evaluation of Appendix E: for each of `10,000` sampled Part A survivors (`r = 17..20`) of each of the `4` heads, all `2^32` values of `W_21` (every value of `E_22` with `hw = 6`, by the bijection `W_21 -> E_22`) are run through unmodified FIPS rounds `21..25` with the true coupled words `W_22 = s1(W_20) + c`, `W_23 = s1(W_21) + c'`, `W_24`, `W_25`, and the full `256`-bit state equality after round `25` is counted: `962,153` hits in `515,396,075,520,000` trajectories, `2^-28.9968` (`2^-29.1001` at two cluster-robust sigma); no factor for rounds `22..24` is assumed; the `12` runs are independent label-seeded samples over the `4` heads (`3, 3, 3, 3` runs for heads 1 to 4, per-head pooled rates `29.04, 28.97, 28.83, 29.17` b), pooled with equal weight per run, and the spread between runs is the sampling noise of one `10,000`-survivor sample (two-sigma of one run `0.26` to `0.29` b) |
| **`p_hit`** | **`2^-205.6203`** | `p_hit = sum over cores of 2^-64 x F4_k / 2^32 x F5_k / 2^32 x 2^-32 x F25_k / 2^32 x PartA x 2^-29.1001` (heads sharing the S_17 and its Part A count) (point values `2^-205.6072`; without Part A and Part B `2^-156.5186`) |
Table 9.1B (per core; `k` in the order of Appendix A; exact fibers by enumeration of all `2^32` values; measured `F_25` hits of the complete test of Appendix A over `2^30` uniform `(W_1, W_2, W_3)` with `G16` and random `F_4 x F_5` members):
| `k` | family | head `(A0, B0)` | `F4_k` | `F5_k` | `F25_k` | `F_25` hits (expected) | `2^-64 x F4 F5 F25 / 2^96` |
|---:|---:|---|---:|---:|---:|---:|---:|
| `01` | `1` | `b1e0baaf 2f7f6b3a` | `1024` | `4` | `459264` | `114506` (`114816`) | `2^-129.191` |
| `02` | `1` | `b1e0baaf 1ea17b63` | `1024` | `2` | `459264` | `115152` (`114816`) | `2^-130.191` |
| `03` | `1` | `4b8c2152 aee98c33` | `1024` | `64` | `459264` | `115198` (`114816`) | `2^-125.191` |
| `04` | `1` | `db4f48f7 c2b2bf08` | `1024` | `32` | `459264` | `115422` (`114816`) | `2^-126.191` |
Table 9.1C (per `S_17` family): Part A counts, one-sided Clopper-Pearson lower bounds at `alpha = 0.01 / 1` and Part B:
| family | cores | Part A hits / N | `2^-` of the point value | Part B |
|---:|---:|---:|---:|---:|
| `1` | `4` | `66,062 / 68,719,476,736` | `19.9885` | `2^-29.1001` |
Table 9.1D (Part A, programs of Appendix F; the first row is the `S_17` of the exhibited core (all `4` heads of Appendix C share it) and is the only row used by `p_hit`; the other rows support the family law; stage counts of the five steps of `r = 17..21`):
| S_17 | N | h17 | h18 | h19 | h20 | h21 | `2^-` of h21 / N |
|---|---:|---:|---:|---:|---:|---:|---:|
| `exhibited core: S_17 a056385a 2a7428e1 ...` | `68,719,476,736` | `8,589,994,709` | `16,791,101` | `1,051,607` | `66,062` | `66,062` | `19.9885` |
| `support 1` | `137,438,953,472` | `17,179,526,980` | `33,546,091` | `2,102,477` | `131,860` | `131,860` | `19.9914` |
| `support 2` | `137,438,953,472` | `17,179,466,040` | `33,556,404` | `2,096,320` | `130,222` | `130,222` | `20.0094` |
| `support 3` | `137,438,953,472` | `17,180,148,133` | `33,550,839` | `2,100,182` | `132,160` | `132,160` | `19.9881` |
| `support 4` | `137,438,953,472` | `17,179,693,612` | `33,563,664` | `2,094,256` | `130,591` | `130,591` | `20.0053` |
| `support 5` | `137,438,953,472` | `17,180,039,966` | `33,547,457` | `2,097,675` | `131,411` | `131,411` | `19.9963` |
| `support 6` | `137,438,953,472` | `17,180,051,870` | `33,560,141` | `2,097,940` | `132,003` | `132,003` | `19.9898` |
For every S_17 `h20 = h21` (all survivors of `r = 20` pass `r = 21`); the pooled stage rates are `h17 / N = 2^-3.0000`, `h18 / h17 = 2^-9.000`, `h19 / h18 = 2^-4.000`, `h20 / h19 = 2^-3.998`.
Table 9.1E (Appendix G: Part A event of every family counted with the true SHA-256 message schedule from uniform `W_0..W_3`, `W_4..W_15` of the core, against five independent uniform words; `N` trials each mode):
| S_17 | N | true schedule: h18 / h21 | independent words: h18 / h21 | h21 ratio true / independent | z |
|---:|---:|---:|---:|---:|---:|
| `exhibited core: S_17 a056385a 2a7428e1 ...` | `10,000,000,000` | `2,441,983 / 9,492` | `2,442,455 / 9,600` | `0.9888` | `-0.78` |
| `support 1` | `10,000,000,000` | `2,443,298 / 9,493` | `2,439,948 / 9,618` | `0.9870` | `-0.90` |
| `support 2` | `50,000,000,000` | `12,223,125 / 47,938` | `12,219,223 / 47,765` | `1.0036` | `+0.56` |
| `support 3` | `50,000,000,000` | `12,217,138 / 47,990` | `12,221,317 / 47,699` | `1.0061` | `+0.94` |
| `support 4` | `50,000,000,000` | `12,203,953 / 47,604` | `12,212,325 / 47,717` | `0.9976` | `-0.37` |
| `support 5` | `50,000,000,000` | `12,207,091 / 47,851` | `12,212,480 / 47,594` | `1.0054` | `+0.83` |
| `support 6` | `50,000,000,000` | `12,211,517 / 47,713` | `12,209,784 / 47,598` | `1.0024` | `+0.37` |
The head, `F_4`, `F_5` and `W_16` rows are exact once the words `CV_1[0..7]` are uniform (`H1`); the product assumes that `F_25`, Part A and Part B are evaluated on `(W_0..W_3, W_4', W_5')` that are uniform on the set that passed the earlier stages (`H5`), which the measured `F_25` rate above supports at the level of its sampling error (`460,278` against `459,264`).
Cap overflow: `CNT_G1` counts the draws that pass the first head word (`2 x 2^-32` each, mean `2 x 2^-16` per window) and `CNT_G2` the draws that pass both words of a head pair (`2^-64` each for each of the 4 heads); the loss to an abort has conditional probability below `2^-53` (Section 9.0, `eps`).
### 9.3 Sandbox Script (`<= 64 KiB`)
`experiments/verify_r40_ledger_and_yield.py` recomputes `B_win` from the embedded Table 8.1A matrix and the Table 4.2C frames, the Clopper-Pearson lower bound of Part A (floored to `12` significant digits), `p_hit`, `G_WIN`, `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre` and `time_log2` in exact `Decimal`, and evaluates `48` unmodified `compress40(IV, B_0)` of seeded random `B_0` with the partial head compare of the leading `2` bits of `cv_a` and `cv_b` against the first head pair (expected `12` each); for the `S_17` of the core of the trial it steps the unmodified FIPS rounds `r = 17..21` of both lanes on seeded random words (stage counts `partA_*`; the pooled rates are those of Table 9.1D up to their sampling error).
## 10. Premises, Scope and Status
- `H1-draw-model` (score-critical, declared): for ONE draw, `CV_1 = compress40(IV, B_0)` of a uniform `B_0` is uniform on `256` bits for the purposes of the head compare and the downstream `W_4'`, `W_5'`, `W_0..W_3` (words of `CV_1` uniform and mutually independent): the model behind the stage factors of Section 9.1. It is a statement about one draw; different draws are independent because their inputs are (Section 9.0). Executed here: `draw_cv40` equals `compress40_reg` on a known-answer block; a planted draw (the head constants of one core set to the `CV_1[0..1]` of draw `1,234` of a window, so that exactly one draw passes both head words) is found by the draw loop and dispatched to the `confirm_k<nn>` of that core (`CNT_G1 = CNT_G2 = 1`; all 4 heads tested); the confirm path of each of the 4 cores was run on `2,000` random `CV_1` with `CV_1[0..1] = (A0, B0)` of that core: the recovered `W_0..W_3`, `W_4'`, `W_5'` reach the exact `S_17^L`, `S_17^R` of the core by an unmodified FIPS forward run of rounds `0..16` of both lanes in `2,000 / 2,000`. Marginal check of `cv_a`, scoped to the Gate-1 pass count of a mask test (not the head words, not Gates 2-4, not Part A or Part B): `2,147,483,648` unmodified 40-round `CV_1` of random `B_0` (compress40 KAT `16 / 16`): pass count per `65,536` draws (`p = 1/8`) mean `8191.879` (binomial `8192`), variance `7202.63` (binomial `7168`); those samples are not shipped with this entry.
- Independence of the draws (derived, not a premise): the hit events of different draws are functions of independent oracle words, so they are independent (Section 9.0).
- **Core records (a checked fact, not a premise):** the `156` literals of Appendix A are the records of the `4` heads (pairwise distinct head pairs) of the one natural core, all on one `S_17` (`S_4`, `W_L/W_R[4..16]`, the differences; Appendix C lists them). Checked by the programs of this entry for every core: for random `CV_1` with `CV_1[0..1] = (A0, B0)` the unmodified forward rounds `0..16` of both lanes reach `S_17^L`, `S_17^R` exactly (`2,000 / 2,000`), the exact `2^32` fibers are those of Table 9.1B, the first `1,024` pairs of members pass the confirm gates and reproduce the forward run, `200 / 200` random non-members fail them, and a draw with `G16` and `F_25` reaches the final digest compare; the organizer experiment replays the `S_17` of the exhibited core from the record of one head on every trial (`replay_s17_ok_of_8`). No message pair of the cores themselves has been produced (it needs a first block with `CV_1[0..1] = (A0, B0)`, `2^64` work): the success probability is `0.39` after `G_WIN` windows.
- `H5-stage-factorization` (score-critical, declared): `p_hit` is the product of the stage factors of Section 9.1 on the uniform `CV_1` words (`H1`): the exact rows are exact, `F_25` uses the exact fiber (measured test rate `2^-13.19` (Table 9.1B)), Part A uses the lower bound of its count, and Part B uses the exact evaluation. Part B (`r = 21..25`) is evaluated by the program of Appendix E for each head: exact over all `2^32` values of `W_21` for every sampled Part A survivor, with the true coupled schedule; the only sampling is over the `10,000` Part A survivors per head (the uncertainty is in the two-sigma value used). Part A is the count of the program of Appendix F. The five words `W_17..W_21` of Part A are computed from `W_0..W_3` by the message schedule (`W_17..W_19` are bijective in `W_1..W_3`; `W_20 = s1(W_18) + c` and `W_21 = s1(W_19) + c'` are functions of `W_18` and `W_19`), so they are not five independent words; the rate over five independent uniform words is used for Part A, and `W_17..W_20` are sampled uniformly in Part B (with `W_21` enumerated); the evidence is the comparison below: Appendix G counts the same event with the true schedule from uniform `W_0..W_3` against independent uniform words for the S_17 of the exhibited core (ratio 0.9888, z -0.78) and for six other S_17 (Table 9.1E). Declared and not proved: the sampled Part A survivors (`W_17..W_20` uniform) and the enumeration of `W_21` stand for the survivors and the schedule word of the attack, `W_4'`, `W_5'` (which range over fibers in the attack and are fixed to the core values in Appendix G) do not change the Part A rate, and the factors multiply on the set that passed the earlier stages. The joint event has probability `2^-206` per draw and is not observed; the organizer experiment re-measures the first stage rates of Part A in unmodified Python (Section 9.3).
- **Preprocessing (counted: the whole recorded search and the derivation):** `B_pre = 60,429,285,081,550,270,401,058,923,040` gates (`2^95.609`; `2^79.713` hash equivalents at `D = 60,998`) is the charge of (i) the whole GPU search that produced the core records, `R_TOT = 9,136,857,670,000,000` raw trials, billed at the program-enforced bound of `32` `CHG` steps per raw trial and, per step, `8` multiplies, `256` variable shifts, `4,096` scalar 64-bit operations, `2,048` width-64 memory operations at `ab = 15` and `4,096` branches (`U_CHG = 32 x R_TOT + 6 = 292,379,445,440,000,006`), plus the generator-state rows `R_TOT x {8, 32, 128}`; (ii) the derivation of the `4` x `39` advice words by the compiled `d.o` of Appendix D (`6` of those steps); (iii) the `256` output stores at the `ab = 59` byte-store cap and the subword emulation of the offline memory, as the seventeen categories of Table D.3, charged once in `B_total`.
- **How the core records were found and what is charged (MEASURED and bound):** the `4` records are cores of one family (`DK = 0x81fff020`, `need_ds1_25 = 0xf60b50c4`, `W_13^L = 0xd0297c51`, `W_14^L = 0xff6089ec`, one `S_17`) emitted by a GPU hunter (`fuse_r40_p4_k0m_v7_f45`, CUDA, not a C99 program) in one run of `21,667,040,000,000` raw trials (seed `233000001`, `10` cores emitted, `4` of them kept as the heads of this entry). MEASURED: the campaign of that hunter that contains the run has `30` runs and `1,216,857,670,000,000` raw trials (`2^50.11`, the run above included); earlier GPU waves of other hunter versions (`W04..W27`) ran at most `144` runs of at most `55 x 10^12` raw trials, `7,920,000,000,000,000` (an upper bound, not an exact count). All of it is charged: `R_TOT = 9,136,857,670,000,000` raw trials (`2^53.02`), without prorating and without discarding failed runs. BOUND (not a measurement for this kernel): each raw trial is billed at `32` `CHG` steps of the CPU reference hunter of the filed entries (the same bound as for its seed history), so `U_CHG = 32 x R_TOT + 6 = 292,379,445,440,000,006`; the CPU reference hunter itself was metered at `24.98` steps per raw trial. The GPU run is not replayed in this entry; the records are exhibited objects whose forward rounds are checked on unmodified FIPS steps (Appendix C and the core-record bullet above). The charge moves `time_log2` by less than `2^-118` bit.
- Free-start, compression-function or truncated collisions are not claimed: the pair is an ordinary 2-block collision of 40-round SHA-256 from the standard `IV`.
## Appendix A. Verbatim Freestanding C99 Implementation (`appA_r40_v4real.c`)
- **Lines:** `806` | **Bytes:** `40,239` | **SHA-256:** `e61f3762b0d0ff46b7c387d2c6b700dc176eb39452ca3760a8cb16195be86e5a`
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
#define R40_GWIN_W0        0xc05c35c9f4186376ULL
#define R40_GWIN_W1        0xd5a7650f8a2cb469ULL
#define R40_GWIN_W2        0x18505ce6f5414979ULL
#define R40_GWIN_W3        0x0000000000000000ULL

/* Real-core door: core record (S_4, W_L/W_R[4..16], differences); head = CV_1[0..1] compare, CV_1[2], CV_1[3] float into W_5', W_4' (S6-float). */








































/* core 01: head pair, core record and derived constants */
#define R40_K01_HEAD_A0        0xb1e0baafu
#define R40_K01_HEAD_B0        0x2f7f6b3au
#define R40_K01_CORE_A1        0xe0bbf2aau
#define R40_K01_CORE_A2        0xa7fc2cebu
#define R40_K01_CONST_T2_1     0x64af4da1u
#define R40_K01_CONST_CH4      0x05b4089eu
#define R40_K01_CORE_W5L_STAR  0x0ce27d28u
#define R40_K01_CORE_DW5       0xfb926b93u
#define R40_K01_CORE_DS0_5_TGT 0x7e612e74u
#define R40_K01_CORE_E1        0x00ddb9f5u
#define R40_K01_CORE_E2        0xf5b0089eu
#define R40_K01_CORE_E3        0x04f4012au
#define R40_K01_CORE_E4        0xf8272440u
#define R40_K01_CORE_W4L       0x888296b0u
#define R40_K01_CORE_DW4       0x89d56bbbu
#define R40_K01_CORE_DS0_4_TGT 0xff47ff04u
#define R40_K01_CONST_G16      0xc5e01c33u
#define R40_K01_CORE_DK        0x81fff020u
#define R40_K01_CORE_NEED_DS1_25 0xf60b50c4u
#define R40_K01_CORE_WL6      0x1ea1968fu
#define R40_K01_CORE_WL7      0x38688e0au
#define R40_K01_CORE_WL8      0x873d8a32u
#define R40_K01_CORE_WL9      0x253ba21eu
#define R40_K01_CORE_WL10      0xa28b36afu
#define R40_K01_CORE_WL11      0xfd9f239cu
#define R40_K01_CORE_WL12      0xbc84f2adu
#define R40_K01_CORE_WL13      0xd0297c51u
#define R40_K01_CORE_WL14      0xff6089ecu
#define R40_K01_CORE_WL15      0x011faeccu
#define R40_K01_CORE_WR6      0x50bcbf39u
#define R40_K01_CORE_WR7      0x35952749u
#define R40_K01_CORE_WR8      0xcd980843u
#define R40_K01_CORE_WR9      0xe9638bbau
#define R40_K01_CORE_WR10      0xba8b32cfu
#define R40_K01_CORE_WR11      0xff9f428cu
#define R40_K01_CORE_WR12      0xbd3cf3a9u
#define R40_K01_CORE_WR13      0xc7f2e222u
#define R40_K01_CORE_WR14      0x24a019f7u
#define R40_K01_CORE_WR15      0x22f81127u
/* core 02: head pair, core record and derived constants */
#define R40_K02_HEAD_A0        0xb1e0baafu
#define R40_K02_HEAD_B0        0x1ea17b63u
#define R40_K02_CORE_A1        0xe0bbf2aau
#define R40_K02_CORE_A2        0xa7fc2cebu
#define R40_K02_CONST_T2_1     0x73554da2u
#define R40_K02_CONST_CH4      0xf08e507bu
#define R40_K02_CORE_W5L_STAR  0xf26205b3u
#define R40_K02_CORE_DW5       0x7bb47b3au
#define R40_K02_CORE_DS0_5_TGT 0x7e612e74u
#define R40_K02_CORE_E1        0x16037218u
#define R40_K02_CORE_E2        0x608e703bu
#define R40_K02_CORE_E3        0xf4161153u
#define R40_K02_CORE_E4        0xf8272440u
#define R40_K02_CORE_W4L       0x888296b0u
#define R40_K02_CORE_DW4       0x89d56bbbu
#define R40_K02_CORE_DS0_4_TGT 0xff47ff04u
#define R40_K02_CONST_G16      0xc5e01c33u
#define R40_K02_CORE_DK        0x81fff020u
#define R40_K02_CORE_NEED_DS1_25 0xf60b50c4u
#define R40_K02_CORE_WL6      0x2f7f8666u
#define R40_K02_CORE_WL7      0x38688e0au
#define R40_K02_CORE_WL8      0x873d8a32u
#define R40_K02_CORE_WL9      0x253ba21eu
#define R40_K02_CORE_WL10      0xa28b36afu
#define R40_K02_CORE_WL11      0xfd9f239cu
#define R40_K02_CORE_WL12      0xbc84f2adu
#define R40_K02_CORE_WL13      0xd0297c51u
#define R40_K02_CORE_WL14      0xff6089ecu
#define R40_K02_CORE_WL15      0x011faeccu
#define R40_K02_CORE_WR6      0x619aaf10u
#define R40_K02_CORE_WR7      0x35952749u
#define R40_K02_CORE_WR8      0xcd980843u
#define R40_K02_CORE_WR9      0xe9638bbau
#define R40_K02_CORE_WR10      0xba8b32cfu
#define R40_K02_CORE_WR11      0xff9f428cu
#define R40_K02_CORE_WR12      0xbd3cf3a9u
#define R40_K02_CORE_WR13      0xc7f2e222u
#define R40_K02_CORE_WR14      0x24a019f7u
#define R40_K02_CORE_WR15      0x22f81127u
/* core 03: head pair, core record and derived constants */
#define R40_K03_HEAD_A0        0x4b8c2152u
#define R40_K03_HEAD_B0        0xaee98c33u
#define R40_K03_CORE_A1        0x77a975ceu
#define R40_K03_CORE_A2        0xa7e48cedu
#define R40_K03_CONST_T2_1     0x05f7ff38u
#define R40_K03_CONST_CH4      0xdfe6a2eeu
#define R40_K03_CORE_W5L_STAR  0x96360f2eu
#define R40_K03_CORE_DW5       0xfa120780u
#define R40_K03_CORE_DS0_5_TGT 0x7e612e74u
#define R40_K03_CORE_E1        0xfd20f3d6u
#define R40_K03_CORE_E2        0xd26a326fu
#define R40_K03_CORE_E3        0x1fe4a6c2u
#define R40_K03_CORE_E4        0x1fac9281u
#define R40_K03_CORE_W4L       0x888296b0u
#define R40_K03_CORE_DW4       0x89d56bbbu
#define R40_K03_CORE_DS0_4_TGT 0xff47ff04u
#define R40_K03_CONST_G16      0xc5e87c35u
#define R40_K03_CORE_DK        0x81fff020u
#define R40_K03_CORE_NEED_DS1_25 0xf60b50c4u
#define R40_K03_CORE_WL6      0xd5d9d418u
#define R40_K03_CORE_WL7      0xf3aa3e0au
#define R40_K03_CORE_WL8      0x988d098du
#define R40_K03_CORE_WL9      0x2533421cu
#define R40_K03_CORE_WL10      0x22ab36b1u
#define R40_K03_CORE_WL11      0xfdcf239cu
#define R40_K03_CORE_WL12      0xbc84f2adu
#define R40_K03_CORE_WL13      0xd0297c51u
#define R40_K03_CORE_WL14      0xff6089ecu
#define R40_K03_CORE_WL15      0x011faeccu
#define R40_K03_CORE_WR6      0xbc3be0e8u
#define R40_K03_CORE_WR7      0x68649828u
#define R40_K03_CORE_WR8      0xdee027a2u
#define R40_K03_CORE_WR9      0xe95b2bb8u
#define R40_K03_CORE_WR10      0x3aab32d1u
#define R40_K03_CORE_WR11      0xffcf428cu
#define R40_K03_CORE_WR12      0xbd3cf3a9u
#define R40_K03_CORE_WR13      0xc7f2e222u
#define R40_K03_CORE_WR14      0x24a019f7u
#define R40_K03_CORE_WR15      0x22f81127u
/* core 04: head pair, core record and derived constants */
#define R40_K04_HEAD_A0        0xdb4f48f7u
#define R40_K04_HEAD_B0        0xc2b2bf08u
#define R40_K04_CORE_A1        0x41cbf404u
#define R40_K04_CORE_A2        0x36da9885u
#define R40_K04_CONST_T2_1     0x634cde5du
#define R40_K04_CONST_CH4      0xaa5adfb2u
#define R40_K04_CORE_W5L_STAR  0x8da0bf27u
#define R40_K04_CORE_DW5       0x942fa7d2u
#define R40_K04_CORE_DS0_5_TGT 0x7e612e74u
#define R40_K04_CORE_E1        0x99926b05u
#define R40_K04_CORE_E2        0xfbcbd7f8u
#define R40_K04_CORE_E3        0x8038cd32u
#define R40_K04_CORE_E4        0xd195ac6eu
#define R40_K04_CORE_W4L       0x888296b0u
#define R40_K04_CORE_DW4       0x89d56bbbu
#define R40_K04_CORE_DS0_4_TGT 0xff47ff04u
#define R40_K04_CONST_G16      0x54e687cdu
#define R40_K04_CORE_DK        0x81fff020u
#define R40_K04_CORE_NEED_DS1_25 0xf60b50c4u
#define R40_K04_CORE_WL6      0xd1b5ddadu
#define R40_K04_CORE_WL7      0xd4cf453bu
#define R40_K04_CORE_WL8      0x5b466c77u
#define R40_K04_CORE_WL9      0x96353684u
#define R40_K04_CORE_WL10      0xa2ab36b1u
#define R40_K04_CORE_WL11      0xfdc7239cu
#define R40_K04_CORE_WL12      0xbc84f2adu
#define R40_K04_CORE_WL13      0xd0297c51u
#define R40_K04_CORE_WL14      0xff6089ecu
#define R40_K04_CORE_WL15      0x011faeccu
#define R40_K04_CORE_WR6      0xcbf9659eu
#define R40_K04_CORE_WR7      0x65b5587du
#define R40_K04_CORE_WR8      0xad9b4cd4u
#define R40_K04_CORE_WR9      0x5a5d2020u
#define R40_K04_CORE_WR10      0xbaab32d1u
#define R40_K04_CORE_WR11      0xffc7428cu
#define R40_K04_CORE_WR12      0xbd3cf3a9u
#define R40_K04_CORE_WR13      0xc7f2e222u
#define R40_K04_CORE_WR14      0x24a019f7u
#define R40_K04_CORE_WR15      0x22f81127u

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

static const u256_t G_WIN_256 = {
    .v = {R40_GWIN_W0, R40_GWIN_W1, R40_GWIN_W2, R40_GWIN_W3}
};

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

/* One draw: the full 40-round compression of a fresh independent B_0 (same text as compress40_reg). */
LOCAL_NOINLINE u256_t draw_cv40(u256_t m07, u256_t m815) {
    u32 a = 0x6a09e667u, b = 0xbb67ae85u, c = 0x3c6ef372u, d = 0xa54ff53au;
    u32 e = 0x510e527fu, f = 0x9b05688cu, g = 0x1f83d9abu, h = 0x5be0cd19u;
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
        pk2(add32(0x6a09e667u, a), add32(0xbb67ae85u, b)),
        pk2(add32(0x3c6ef372u, c), add32(0xa54ff53au, d)),
        pk2(add32(0x510e527fu, e), add32(0x9b05688cu, f)),
        pk2(add32(0x1f83d9abu, g), add32(0x5be0cd19u, h))
    );
}

LOCAL_NOINLINE u1 confirm_k01(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K01_CORE_A2, R40_K01_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K01_CORE_W5L_STAR, sub32(R40_K01_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K01_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K01_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K01_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K01_CORE_W4L, add32(R40_K01_CORE_E1, R40_K01_CONST_CH4)), add32(e1, ch32_c(R40_K01_CORE_E4, R40_K01_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K01_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K01_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K01_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K01_CORE_E4, c0), c4), add32(add32(S1_c(R40_K01_CORE_E3), ch32_c(R40_K01_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K01_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K01_CORE_DW4);
    u32 w5R = add32(w5L, R40_K01_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K01_CORE_WL6;
    u32 w7 = R40_K01_CORE_WL7;
    u32 w8 = R40_K01_CORE_WL8;
    u32 w9 = R40_K01_CORE_WL9;
    u32 w10 = R40_K01_CORE_WL10;
    u32 w11 = R40_K01_CORE_WL11;
    u32 w12 = R40_K01_CORE_WL12;
    u32 w14 = R40_K01_CORE_WL14;
    u32 w15 = R40_K01_CORE_WL15;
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
    u32 r6 = R40_K01_CORE_WR6;
    u32 r7 = R40_K01_CORE_WR7;
    u32 r8 = R40_K01_CORE_WR8;
    u32 r9 = R40_K01_CORE_WR9;
    u32 r10 = R40_K01_CORE_WR10;
    u32 r11 = R40_K01_CORE_WR11;
    u32 r12 = R40_K01_CORE_WR12;
    u32 r14 = R40_K01_CORE_WR14;
    u32 r15 = R40_K01_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K01_CORE_DK)), s1_c(w25)) != R40_K01_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K01_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K01_CORE_WL6, R40_K01_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K01_CORE_WR6, R40_K01_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K01_CORE_WL8, R40_K01_CORE_WL9), pk2(R40_K01_CORE_WL10, R40_K01_CORE_WL11),
                             pk2(R40_K01_CORE_WL12, R40_K01_CORE_WL13), pk2(R40_K01_CORE_WL14, R40_K01_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K01_CORE_WR8, R40_K01_CORE_WR9), pk2(R40_K01_CORE_WR10, R40_K01_CORE_WR11),
                             pk2(R40_K01_CORE_WR12, R40_K01_CORE_WR13), pk2(R40_K01_CORE_WR14, R40_K01_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k02(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K02_CORE_A2, R40_K02_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K02_CORE_W5L_STAR, sub32(R40_K02_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K02_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K02_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K02_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K02_CORE_W4L, add32(R40_K02_CORE_E1, R40_K02_CONST_CH4)), add32(e1, ch32_c(R40_K02_CORE_E4, R40_K02_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K02_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K02_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K02_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K02_CORE_E4, c0), c4), add32(add32(S1_c(R40_K02_CORE_E3), ch32_c(R40_K02_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K02_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K02_CORE_DW4);
    u32 w5R = add32(w5L, R40_K02_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K02_CORE_WL6;
    u32 w7 = R40_K02_CORE_WL7;
    u32 w8 = R40_K02_CORE_WL8;
    u32 w9 = R40_K02_CORE_WL9;
    u32 w10 = R40_K02_CORE_WL10;
    u32 w11 = R40_K02_CORE_WL11;
    u32 w12 = R40_K02_CORE_WL12;
    u32 w14 = R40_K02_CORE_WL14;
    u32 w15 = R40_K02_CORE_WL15;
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
    u32 r6 = R40_K02_CORE_WR6;
    u32 r7 = R40_K02_CORE_WR7;
    u32 r8 = R40_K02_CORE_WR8;
    u32 r9 = R40_K02_CORE_WR9;
    u32 r10 = R40_K02_CORE_WR10;
    u32 r11 = R40_K02_CORE_WR11;
    u32 r12 = R40_K02_CORE_WR12;
    u32 r14 = R40_K02_CORE_WR14;
    u32 r15 = R40_K02_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K02_CORE_DK)), s1_c(w25)) != R40_K02_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K02_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K02_CORE_WL6, R40_K02_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K02_CORE_WR6, R40_K02_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K02_CORE_WL8, R40_K02_CORE_WL9), pk2(R40_K02_CORE_WL10, R40_K02_CORE_WL11),
                             pk2(R40_K02_CORE_WL12, R40_K02_CORE_WL13), pk2(R40_K02_CORE_WL14, R40_K02_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K02_CORE_WR8, R40_K02_CORE_WR9), pk2(R40_K02_CORE_WR10, R40_K02_CORE_WR11),
                             pk2(R40_K02_CORE_WR12, R40_K02_CORE_WR13), pk2(R40_K02_CORE_WR14, R40_K02_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k03(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K03_CORE_A2, R40_K03_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K03_CORE_W5L_STAR, sub32(R40_K03_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K03_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K03_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K03_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K03_CORE_W4L, add32(R40_K03_CORE_E1, R40_K03_CONST_CH4)), add32(e1, ch32_c(R40_K03_CORE_E4, R40_K03_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K03_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K03_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K03_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K03_CORE_E4, c0), c4), add32(add32(S1_c(R40_K03_CORE_E3), ch32_c(R40_K03_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K03_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K03_CORE_DW4);
    u32 w5R = add32(w5L, R40_K03_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K03_CORE_WL6;
    u32 w7 = R40_K03_CORE_WL7;
    u32 w8 = R40_K03_CORE_WL8;
    u32 w9 = R40_K03_CORE_WL9;
    u32 w10 = R40_K03_CORE_WL10;
    u32 w11 = R40_K03_CORE_WL11;
    u32 w12 = R40_K03_CORE_WL12;
    u32 w14 = R40_K03_CORE_WL14;
    u32 w15 = R40_K03_CORE_WL15;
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
    u32 r6 = R40_K03_CORE_WR6;
    u32 r7 = R40_K03_CORE_WR7;
    u32 r8 = R40_K03_CORE_WR8;
    u32 r9 = R40_K03_CORE_WR9;
    u32 r10 = R40_K03_CORE_WR10;
    u32 r11 = R40_K03_CORE_WR11;
    u32 r12 = R40_K03_CORE_WR12;
    u32 r14 = R40_K03_CORE_WR14;
    u32 r15 = R40_K03_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K03_CORE_DK)), s1_c(w25)) != R40_K03_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K03_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K03_CORE_WL6, R40_K03_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K03_CORE_WR6, R40_K03_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K03_CORE_WL8, R40_K03_CORE_WL9), pk2(R40_K03_CORE_WL10, R40_K03_CORE_WL11),
                             pk2(R40_K03_CORE_WL12, R40_K03_CORE_WL13), pk2(R40_K03_CORE_WL14, R40_K03_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K03_CORE_WR8, R40_K03_CORE_WR9), pk2(R40_K03_CORE_WR10, R40_K03_CORE_WR11),
                             pk2(R40_K03_CORE_WR12, R40_K03_CORE_WR13), pk2(R40_K03_CORE_WR14, R40_K03_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k04(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K04_CORE_A2, R40_K04_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K04_CORE_W5L_STAR, sub32(R40_K04_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K04_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K04_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K04_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K04_CORE_W4L, add32(R40_K04_CORE_E1, R40_K04_CONST_CH4)), add32(e1, ch32_c(R40_K04_CORE_E4, R40_K04_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K04_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K04_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K04_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K04_CORE_E4, c0), c4), add32(add32(S1_c(R40_K04_CORE_E3), ch32_c(R40_K04_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K04_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K04_CORE_DW4);
    u32 w5R = add32(w5L, R40_K04_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K04_CORE_WL6;
    u32 w7 = R40_K04_CORE_WL7;
    u32 w8 = R40_K04_CORE_WL8;
    u32 w9 = R40_K04_CORE_WL9;
    u32 w10 = R40_K04_CORE_WL10;
    u32 w11 = R40_K04_CORE_WL11;
    u32 w12 = R40_K04_CORE_WL12;
    u32 w14 = R40_K04_CORE_WL14;
    u32 w15 = R40_K04_CORE_WL15;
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
    u32 r6 = R40_K04_CORE_WR6;
    u32 r7 = R40_K04_CORE_WR7;
    u32 r8 = R40_K04_CORE_WR8;
    u32 r9 = R40_K04_CORE_WR9;
    u32 r10 = R40_K04_CORE_WR10;
    u32 r11 = R40_K04_CORE_WR11;
    u32 r12 = R40_K04_CORE_WR12;
    u32 r14 = R40_K04_CORE_WR14;
    u32 r15 = R40_K04_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K04_CORE_DK)), s1_c(w25)) != R40_K04_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K04_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K04_CORE_WL6, R40_K04_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K04_CORE_WR6, R40_K04_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K04_CORE_WL8, R40_K04_CORE_WL9), pk2(R40_K04_CORE_WL10, R40_K04_CORE_WL11),
                             pk2(R40_K04_CORE_WL12, R40_K04_CORE_WL13), pk2(R40_K04_CORE_WL14, R40_K04_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K04_CORE_WR8, R40_K04_CORE_WR9), pk2(R40_K04_CORE_WR10, R40_K04_CORE_WR11),
                             pk2(R40_K04_CORE_WR12, R40_K04_CORE_WR13), pk2(R40_K04_CORE_WR14, R40_K04_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

/* Dispatch on the survivor: the pair (CV_1[0], CV_1[1]) is the head pair of at most one core; the confirm of that core runs. */
#define R40_TRY(KK) \
    if (cv_a == R40_K##KK##_HEAD_A0 && cv_b == R40_K##KK##_HEAD_B0) { \
        if (CNT_G2 >= R40_CAP_G2) { \
            return R40_CAP_ABORT; \
        } \
        CNT_G2 = add32(CNT_G2, 1u); \
        if (confirm_k##KK(b0_lo, b0_hi, cv)) { \
            return R40_FOUND; \
        } \
        continue; \
    }

NOINLINE int r40_run_online_window(void) {
    CNT_G1 = 0u; CNT_G2 = 0u;

    /* A window is a batch of R40_W_CV_WIN independent draws: every draw takes two fresh uniform 256-bit oracle words (B_0, 16 words) and runs the full 40 rounds. */
    for (u32 cvi = 0u; cvi < R40_W_CV_WIN; cvi = add32(cvi, 1u)) {
        u256_t b0_lo, b0_hi;
        independent_uniform_random256(&b0_lo);
        independent_uniform_random256(&b0_hi);
        u256_t cv = draw_cv40(b0_lo, b0_hi);

        /* Head, first word: CV_1[0] equals one of the first words of the heads (each distinct first word passes with probability 2^-32 per draw): */
        u32 cv_a = (u32)cv.w0;
        if (cv_a != R40_K03_HEAD_A0 && cv_a != R40_K01_HEAD_A0 && cv_a != R40_K04_HEAD_A0) {
            continue;
        }
        if (CNT_G1 >= R40_CAP_G1) {
            return R40_CAP_ABORT;
        }
        CNT_G1 = add32(CNT_G1, 1u);

        /* Head, word 1 (2^-63 of the draws pass both words): */
        u32 cv_b = (u32)(cv.w0 >> 32u);
        R40_TRY(01)
        R40_TRY(02)
        R40_TRY(03)
        R40_TRY(04)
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
- **Core record** (`156` literals of Appendix A are derived from it; `S_4`, `W_L`, `W_R`, `DK`, `need_ds1_25` are read by the program text above):
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_1",
  "DK": "81fff020",
  "W13_L": "d0297c51",
  "need_ds1_25": "f60b50c4",
  "w25_wit_L": "00a010bb",
  "F4_bits": 22.0000,
  "F5_bits": 30.0000,
  "F6_bits": 27.0000,
  "F7_bits": 26.7521,
  "F25_bits": 13.1910,
  "hw_xE4": 20,
  "hw_xE5": 15,
  "front_bits_est": 153.9431,
  "r18_hits_131k": 29,
  "raw_trials": 2559800508416,
  "S_4": ["7c50c311","f57eeadf","a7fc2ceb","e0bbf2aa","f8272440","04f4012a","f5b0089e","00ddb9f5"],
  "S_8_L": ["c3e3f675","9efcc07b","a4f60003","5ae95635","89d64fd0","e66ac026","8e31132d","4194c651"],
  "S_8_R": ["9dd3de2a","efbca59e","aea80240","e4bec1f0","c5d9f02f","5edc55c3","94761542","cb6a320c"],
  "S_17_L": ["a056385a","2a7428e1","176b41a4","a4dad36a","bffdea61","7379680b","0dcec691","add83697"],
  "S_17_R": ["a056385a","2a7428e1","f5aebb84","a4dad36a","bffdea61","7379680b","2f8b4cb1","add83697"],
  "W_L": {"4":"888296b0","5":"0ce27d28","6":"1ea1968f","7":"38688e0a","8":"873d8a32","9":"253ba21e","10":"a28b36af","11":"fd9f239c","12":"bc84f2ad","13":"d0297c51","14":"ff6089ec","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"1258026b","5":"0874e8bb","6":"50bcbf39","7":"35952749","8":"cd980843","9":"e9638bba","10":"ba8b32cf","11":"ff9f428c","12":"bd3cf3a9","13":"c7f2e222","14":"24a019f7","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_2",
  "DK": "81fff020",
  "W13_L": "d0297c51",
  "need_ds1_25": "f60b50c4",
  "w25_wit_L": "00a032bb",
  "F4_bits": 22.0000,
  "F5_bits": 31.0000,
  "F6_bits": 29.0000,
  "F7_bits": 26.7521,
  "F25_bits": 13.1910,
  "hw_xE4": 20,
  "hw_xE5": 15,
  "front_bits_est": 156.9431,
  "r18_hits_131k": 29,
  "raw_trials": 2559800508416,
  "S_4": ["7c50c311","f57eeadf","a7fc2ceb","e0bbf2aa","f8272440","f4161153","608e703b","16037218"],
  "S_8_L": ["c3e3f675","9efcc07b","a4f60003","5ae95635","89d64fd0","e66ac026","8e31132d","4194c651"],
  "S_8_R": ["9dd3de2a","efbca59e","aea80240","e4bec1f0","c5d9f02f","5edc55c3","94761542","cb6a320c"],
  "S_17_L": ["a056385a","2a7428e1","176b41a4","a4dad36a","bffdea61","7379680b","0dcec691","add83697"],
  "S_17_R": ["a056385a","2a7428e1","f5aebb84","a4dad36a","bffdea61","7379680b","2f8b4cb1","add83697"],
  "W_L": {"4":"888296b0","5":"f26205b3","6":"2f7f8666","7":"38688e0a","8":"873d8a32","9":"253ba21e","10":"a28b36af","11":"fd9f239c","12":"bc84f2ad","13":"d0297c51","14":"ff6089ec","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"1258026b","5":"6e1680ed","6":"619aaf10","7":"35952749","8":"cd980843","9":"e9638bba","10":"ba8b32cf","11":"ff9f428c","12":"bd3cf3a9","13":"c7f2e222","14":"24a019f7","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_3",
  "DK": "81fff020",
  "W13_L": "d0297c51",
  "need_ds1_25": "f60b50c4",
  "w25_wit_L": "00a0328b",
  "F4_bits": 22.0000,
  "F5_bits": 26.0000,
  "F6_bits": 28.0000,
  "F7_bits": 31.0000,
  "F25_bits": 13.1910,
  "hw_xE4": 20,
  "hw_xE5": 15,
  "front_bits_est": 155.1910,
  "r18_hits_131k": 29,
  "raw_trials": 2559800508416,
  "S_4": ["7c20c311","754eeadd","a7e48ced","77a975ce","1fac9281","1fe4a6c2","d26a326f","fd20f3d6"],
  "S_8_L": ["c3e3f675","9efcc07b","a4f60003","5ae95635","89a64fd0","664ac024","8e29732f","989e6cf4"],
  "S_8_R": ["9dd3de2a","efbca59e","aea80240","e4bec1f0","c5a9f02f","debc55c1","14ae7544","2273d8af"],
  "S_17_L": ["a056385a","2a7428e1","176b41a4","a4dad36a","bffdea61","7379680b","0dcec691","add83697"],
  "S_17_R": ["a056385a","2a7428e1","f5aebb84","a4dad36a","bffdea61","7379680b","2f8b4cb1","add83697"],
  "W_L": {"4":"888296b0","5":"96360f2e","6":"d5d9d418","7":"f3aa3e0a","8":"988d098d","9":"2533421c","10":"22ab36b1","11":"fdcf239c","12":"bc84f2ad","13":"d0297c51","14":"ff6089ec","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"1258026b","5":"904816ae","6":"bc3be0e8","7":"68649828","8":"dee027a2","9":"e95b2bb8","10":"3aab32d1","11":"ffcf428c","12":"bd3cf3a9","13":"c7f2e222","14":"24a019f7","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_4",
  "DK": "81fff020",
  "W13_L": "d0297c51",
  "need_ds1_25": "f60b50c4",
  "w25_wit_L": "00a0328b",
  "F4_bits": 22.0000,
  "F5_bits": 27.0000,
  "F6_bits": 26.1926,
  "F7_bits": 26.0000,
  "F25_bits": 13.1910,
  "hw_xE4": 22,
  "hw_xE5": 22,
  "front_bits_est": 158.3837,
  "r18_hits_131k": 29,
  "raw_trials": 2559800508416,
  "S_4": ["7c28c311","f54eeadd","36da9885","41cbf404","d195ac6e","8038cd32","fbcbd7f8","99926b05"],
  "S_8_L": ["c3e3f675","9efcc07b","a4f60003","5ae95635","89ae4fd0","e642c024","1d1f7ec7","43dceb32"],
  "S_8_R": ["9dd3de2a","efbca59e","aea80240","e4bec1f0","c5b1f02f","5ebc55c1","23a480dc","cdb256ed"],
  "S_17_L": ["a056385a","2a7428e1","176b41a4","a4dad36a","bffdea61","7379680b","0dcec691","add83697"],
  "S_17_R": ["a056385a","2a7428e1","f5aebb84","a4dad36a","bffdea61","7379680b","2f8b4cb1","add83697"],
  "W_L": {"4":"888296b0","5":"8da0bf27","6":"d1b5ddad","7":"d4cf453b","8":"5b466c77","9":"96353684","10":"a2ab36b1","11":"fdc7239c","12":"bc84f2ad","13":"d0297c51","14":"ff6089ec","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"1258026b","5":"21d066f9","6":"cbf9659e","7":"65b5587d","8":"ad9b4cd4","9":"5a5d2020","10":"baab32d1","11":"ffc7428c","12":"bd3cf3a9","13":"c7f2e222","14":"24a019f7","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
- **Charge:** `B_pre = 60,429,285,081,550,270,401,058,923,040` gates (`preprocessing_log2 = 79.7128` hash equivalents), the charge of the whole recorded GPU search and of the derivation of Appendix D (Table D.3); the non-uniform advice is the `156` literals of the four heads (`624` B, `nonuniform_advice_log2_bytes = 9.2854`).
- **Advice macros (check of the representation):** the advice of Appendix A is the set of the `R40_Knn_HEAD_*`, `R40_Knn_CORE_*`, `R40_Knn_CONST_*` macros, `39` per core (`4` cores, `156` in total); every macro that the program text uses is one of them (the `WL6..WL15`, `WR6..WR15` words included), and the script below (read from this `proof.md`, run as `python advcheck.py proof.md`) asserts that every one is defined exactly once, that every defined one is referenced, and that every core has the same `39` names. Output: `ADVICE MACROS OK: 156 defined once, every one referenced, 4 cores x 39 names`.
```python
import re, sys
t = open(sys.argv[1], encoding="utf-8").read(); F = chr(96) * 3
A = next(b for b in re.findall(F + r"c\n(.*?)\n" + F, t, re.S) if "#define R40_K01_HEAD_A0" in b)
defs = re.findall(r"^#define (R40_K\d\d_(?:HEAD|CORE|CONST)_\w+)", A, re.M); used = set(re.findall(r"\b(R40_K\d\d_(?:HEAD|CORE|CONST)_\w+)", A))
names = lambda k: sorted(d[8:] for d in defs if d.startswith("R40_K%02d_" % k))
assert len(defs) == len(set(defs)) and set(defs) == used
assert all(names(k) == names(1) for k in range(1, 5)) and len(names(1)) == 39
print("ADVICE MACROS OK: %d defined once, every one referenced, 4 cores x 39 names" % len(defs))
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
## Appendix D. Offline Advice Derivation (`d.c`), Counted Worst Case
- **What it is.** The program below (freestanding C99, `0 B` heap, `nm -u d.o` empty, no random oracle, compiled with Appendices A and B under the one flag set of Section D.1) is the derivation step of the offline phase: it reads the `4` core records of Appendix C (`S_4`, `W_L[0..16]`, `W_R[0..16]`, `DK`, `need_ds1_25`) and writes the `39` advice words of each head (`derive_advice_bounded`, `156` words in all, unmodified from the derivation of the filed entries). The records are the output of a GPU search that is not part of this program; the whole recorded search is priced in `B_pre` (Section 10, Table D.3). The derivation is deterministic given the records; the cap of the program aborts a longer run (`CAP_HUNT_CHG = 6`; Tables D.2 to D.4). `6,767 B`, SHA-256 `7500ecc3b5228ada0bc74dde06705ea3f558387dcf5488d1229822cecaacc1ee`.
- **Replay time (for auditors).** The derivation program of this appendix runs in milliseconds on one thread; the search that produced the core records is not replayed here and is priced in `B_pre` (Section 10).
- **Checks run for this entry.** The `4` core records were verified against unmodified FIPS-180-4 rounds (each reaches the exact `S_17` on both lanes, `2,000 / 2,000` random `CV_1`, member pairs pass and `200 / 200` non-members fail the confirm gates); their `4` head pairs are pairwise distinct (`3` distinct first words); and `derive_advice_bounded` of this appendix reproduces the `156` words `R40_Knn_*` of Appendix A (a compiled test program compares them with the macro values). These runs were made for this entry and are not part of the organizer experiment. The GPU search that produced the records was not replayed.
```c
/*
 * a056385a (4-head core found by a GPU search) -- Freestanding Appendix D Derive-Only TU (d.c)
 *
 * Unmodified derive_advice_bounded() of the derivation program of the filed entries reading the
 * 4 verified core records (S_4, W_L[0..16], W_R[0..16], DK, need_ds1_25) and writing the
 * 156 advice words (4 x 39) into H_ADV156_OUT[156].
 *
 * NOTE: a056385a was found by a GPU search (seed 233000001) that is not part of this program;
 * this TU prices ONLY the offline derive_advice_bounded()
 * expansion (CAP_HUNT_CHG = 6 = 1 driver entry + 4 heads + 1 slack, 0 PRNG calls).
 *
 * Unified single-flag compile command:
 *   gcc -std=c99 -ffreestanding -fno-builtin -Wno-psabi -fno-unwind-tables \
 *       -fno-asynchronous-unwind-tables -fcf-protection=none -Oz \
 *       -fno-tree-loop-distribute-patterns -mno-sse -mno-mmx \
 *       -mstringop-strategy=loop -Wall -Wextra -Werror -fstack-usage -c d.c
 */
#include <stdint.h>

typedef uint32_t u32;
typedef uint64_t u64;

#define HUNT_NOINLINE __attribute__((noinline))
#define HUNT_EXPORT   __attribute__((noinline))
#define CAP_HUNT_CHG  6ULL  /* 1 driver entry + 4 derive_advice_bounded() calls + 1 slack */

static u64 H_CHG_STEPS = 0ULL;
static uint8_t H_CHG_ABORT = 0u;
static u32 H_ADV156_OUT[156];
static u32 H_N_HEADS = 0u;

static inline u32 ror32_h(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
HUNT_NOINLINE static u32 S0_h(u32 x) { return ror32_h(x, 2u) ^ ror32_h(x, 13u) ^ ror32_h(x, 22u); }
HUNT_NOINLINE static u32 S1_h(u32 x) { return ror32_h(x, 6u) ^ ror32_h(x, 11u) ^ ror32_h(x, 25u); }
HUNT_NOINLINE static u32 s0_h(u32 x) { return ror32_h(x, 7u) ^ ror32_h(x, 18u) ^ (x >> 3u); }
HUNT_NOINLINE static u32 s1_h(u32 x) { return ror32_h(x, 17u) ^ ror32_h(x, 19u) ^ (x >> 10u); }
static inline u32 CH_h(u32 x, u32 y, u32 z) { return (x & y) ^ ((~x) & z); }
static inline u32 da_maj(u32 a, u32 b, u32 c) { return b ^ ((a ^ b) & (b ^ c)); }

static const u32 DA_K[4] = {0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u};

typedef struct {
    u32 s4[8];
    u32 wl[17];
    u32 wr[17];
    u32 dk;
    u32 need;
} CoreRec;

static const CoreRec CORE_RECS_4[4] = {
  { /* core_0001 */
    {0x7c50c311u, 0xf57eeadfu, 0xa7fc2cebu, 0xe0bbf2aau, 0xf8272440u, 0x04f4012au, 0xf5b0089eu, 0x00ddb9f5u},
    {0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x888296b0u, 0x0ce27d28u, 0x1ea1968fu, 0x38688e0au, 0x873d8a32u, 0x253ba21eu, 0xa28b36afu, 0xfd9f239cu, 0xbc84f2adu, 0xd0297c51u, 0xff6089ecu, 0x011faeccu, 0x410ff6cfu},
    {0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x1258026bu, 0x0874e8bbu, 0x50bcbf39u, 0x35952749u, 0xcd980843u, 0xe9638bbau, 0xba8b32cfu, 0xff9f428cu, 0xbd3cf3a9u, 0xc7f2e222u, 0x24a019f7u, 0x22f81127u, 0xbf1006afu},
    0x81fff020u, 0xf60b50c4u
  },
  { /* core_0002 */
    {0x7c50c311u, 0xf57eeadfu, 0xa7fc2cebu, 0xe0bbf2aau, 0xf8272440u, 0xf4161153u, 0x608e703bu, 0x16037218u},
    {0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x888296b0u, 0xf26205b3u, 0x2f7f8666u, 0x38688e0au, 0x873d8a32u, 0x253ba21eu, 0xa28b36afu, 0xfd9f239cu, 0xbc84f2adu, 0xd0297c51u, 0xff6089ecu, 0x011faeccu, 0x410ff6cfu},
    {0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x1258026bu, 0x6e1680edu, 0x619aaf10u, 0x35952749u, 0xcd980843u, 0xe9638bbau, 0xba8b32cfu, 0xff9f428cu, 0xbd3cf3a9u, 0xc7f2e222u, 0x24a019f7u, 0x22f81127u, 0xbf1006afu},
    0x81fff020u, 0xf60b50c4u
  },
  { /* core_0003 */
    {0x7c20c311u, 0x754eeaddu, 0xa7e48cedu, 0x77a975ceu, 0x1fac9281u, 0x1fe4a6c2u, 0xd26a326fu, 0xfd20f3d6u},
    {0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x888296b0u, 0x96360f2eu, 0xd5d9d418u, 0xf3aa3e0au, 0x988d098du, 0x2533421cu, 0x22ab36b1u, 0xfdcf239cu, 0xbc84f2adu, 0xd0297c51u, 0xff6089ecu, 0x011faeccu, 0x410ff6cfu},
    {0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x1258026bu, 0x904816aeu, 0xbc3be0e8u, 0x68649828u, 0xdee027a2u, 0xe95b2bb8u, 0x3aab32d1u, 0xffcf428cu, 0xbd3cf3a9u, 0xc7f2e222u, 0x24a019f7u, 0x22f81127u, 0xbf1006afu},
    0x81fff020u, 0xf60b50c4u
  },
  { /* core_0004 */
    {0x7c28c311u, 0xf54eeaddu, 0x36da9885u, 0x41cbf404u, 0xd195ac6eu, 0x8038cd32u, 0xfbcbd7f8u, 0x99926b05u},
    {0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x888296b0u, 0x8da0bf27u, 0xd1b5ddadu, 0xd4cf453bu, 0x5b466c77u, 0x96353684u, 0xa2ab36b1u, 0xfdc7239cu, 0xbc84f2adu, 0xd0297c51u, 0xff6089ecu, 0x011faeccu, 0x410ff6cfu},
    {0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x1258026bu, 0x21d066f9u, 0xcbf9659eu, 0x65b5587du, 0xad9b4cd4u, 0x5a5d2020u, 0xbaab32d1u, 0xffc7428cu, 0xbd3cf3a9u, 0xc7f2e222u, 0x24a019f7u, 0x22f81127u, 0xbf1006afu},
    0x81fff020u, 0xf60b50c4u
  }
};

HUNT_NOINLINE static int h_chg(u64 *sp, u64 add) {
    u64 v = *sp + add;
    *sp = v;
    if (v > CAP_HUNT_CHG) { H_CHG_ABORT = 1u; return 1; }
    return 0;
}
#define CHG_R0() do { if (h_chg(&H_CHG_STEPS, 1ULL)) return 0; } while (0)

HUNT_EXPORT int derive_advice_bounded(const u32 s4[8], const u32 wl[17], const u32 wr[17], u32 dk, u32 need, u32 out[39]) {
    CHG_R0();
    u32 st[8], i, r;
    for (i = 0u; i < 8u; i++) st[i] = s4[i];
    for (r = 4u; r-- > 0u; ) {
        u32 a = st[0], b = st[1], c = st[2], d = st[3], e = st[4], f = st[5], g = st[6], h = st[7];
        u32 t2 = S0_h(b) + da_maj(b, c, d), t1 = a - t2;
        st[0] = b; st[1] = c; st[2] = d; st[3] = e - t1; st[4] = f; st[5] = g; st[6] = h;
        st[7] = t1 - S1_h(f) - CH_h(f, g, h) - DA_K[r];
    }
    {
        u32 a2 = s4[2], a1 = s4[3], e4 = s4[4], e3 = s4[5], e2 = s4[6], e1 = s4[7];
        u32 dw4 = wr[4] - wl[4], dw5 = wr[5] - wl[5];
        out[0] = st[0]; out[1] = st[1]; out[2] = a1; out[3] = a2;
        out[4] = S0_h(a1) + da_maj(a1, st[0], st[1]); out[5] = CH_h(e4, e3, e2);
        out[6] = wl[5]; out[7] = dw5; out[8] = s0_h(wl[5] + dw5) - s0_h(wl[5]);
        out[9] = e1; out[10] = e2; out[11] = e3; out[12] = e4;
        out[13] = wl[4]; out[14] = dw4; out[15] = s0_h(wl[4] + dw4) - s0_h(wl[4]);
        out[16] = wl[16] - s1_h(wl[14]) - wl[9]; out[17] = dk; out[18] = need;
        for (i = 6u; i < 16u; i++) { out[13u + i] = wl[i]; out[23u + i] = wr[i]; }
    }
    return 1;
}

HUNT_EXPORT int p0_discover_a056385a_4head_bounded_r40(void) {
    H_CHG_STEPS = 0ULL;
    H_CHG_ABORT = 0u;
    H_N_HEADS = 0u;
    CHG_R0();
    for (u32 hi = 0u; hi < 4u; hi++) {
        if (!derive_advice_bounded(CORE_RECS_4[hi].s4, CORE_RECS_4[hi].wl, CORE_RECS_4[hi].wr,
                                   CORE_RECS_4[hi].dk, CORE_RECS_4[hi].need, &H_ADV156_OUT[hi * 39u]))
            return 3;
        H_N_HEADS++;
    }
    return H_CHG_ABORT ? 3 : 1;
}

HUNT_EXPORT u64 r40_s6g_last_chg(void) { return H_CHG_STEPS; }
HUNT_EXPORT u32 r40_s6g_n_heads(void) { return H_N_HEADS; }
HUNT_EXPORT const u32 *r40_s6g_adv156_ptr(void) { return H_ADV156_OUT; }
```
### D.1 Unified Single-Flag `-Oz -mno-sse -mno-mmx` Build of the Derivation Program (One Flag Set, Zero `%xmm`, Deterministic)
- **Exact Unified Compiler & Linker Command (ALL translation units `a.o, b.o, d.o`; `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`):**
  `gcc -std=c99 -ffreestanding -fno-builtin -Wno-psabi -fno-unwind-tables -fno-asynchronous-unwind-tables -fcf-protection=none -Oz -fno-tree-loop-distribute-patterns -mno-sse -mno-mmx -mstringop-strategy=loop -Wall -Wextra -Werror -fstack-usage -c a.c b.c d.c && ld -r a.o b.o d.o -o u_r40.o`
- **Undefined Symbols:** `nm -u d.o` = `EMPTY`; `nm -u u_r40.o` = `independent_uniform_random256` ONLY (`0` heap; `objdump -d u_r40.o`: `0` `rep movs`, `0` `rep stos`, `0` `%xmm/%ymm/%zmm` operands).
- **Unified `SHF_ALLOC`:** `24,755 B` (`.text = 22,947 B`, `.rodata = 816 B`, `.data = 0 B`, `.bss = 992 B`) + `16,384 B` bounded stack (largest single frame `112 B`; Appendix A chain `1,096 B`) + `256 B` staging = **`41,395 B <= 1,048,576 B` (`1,007,181 B` spare, `ab = 15` = `32,768` 256-bit words)**.
- **What `d.c` contains:** `derive_advice_bounded` and its helpers `S0_h`, `S1_h`, `s0_h`, `s1_h`, `h_chg` (the step counter that enforces `CAP_HUNT_CHG = 6`: `1` driver entry, `4` derivations, `1` slack), the `4` core records in `.rodata`, the output array `H_ADV156_OUT[156]` (`624 B`) in `.bss`, and three accessors. It has no random oracle, no heap and no external call. The search that produced the records is not this program; it is priced in Table D.3 (rows evaluated on `U_CHG`).
  * Caller output buffers `out_m0[128], out_m1[128]`: `256` byte writes priced at the full 64-bit byte address space `store[w=8, ab=59]` (`found_output_serial_stores`, Appendix A online output).

### D.2 Opcode Inventory of `d.o` and Disjoint `<= 64`-Bit Lowering
- **Mnemonic census of `d.o` (`objdump -dr`, `239` instructions in `10` symbols):** `add:8`, `and:6`, `andl:1`, `andq:1`, `call:11`, `cmp:5`, `cmpb:1`, `inc:1`, `incl:1`, `jbe:1`, `je:1`, `jmp:3`, `jne:7`, `lea:10`, `mov:93`, `movb:2`, `not:2`, `pop:11`, `push:11`, `ret:10`, `rol:5`, `ror:5`, `shr:2`, `sub:13`, `test:3`, `xchg:6`, `xor:19`.
- **Per-`CHG` worst case (from the per-symbol audit of Table D.4):** `mul=0`, `shf=84<=256`, `alu=412<=4096`, `mem=226<=2048`, `br=32<=4096`. Each step is billed at the caps below: `8` multiplies, `256` variable shifts, `4,096` scalar 64-bit operations, `2,048` width-64 memory operations at `ab = 15` and `4,096` branches (every worst-case value of `d.o` is below its cap). The same per-step billing is applied to every step of the search (Table D.3).
- **Subword emulation of the offline memory:** every memory operand is a width-64 `store[64, ab=15]` plus `4/4/4/6/4/4 x M_off` subword alignment/RMW rows, `M_off = U_CHG x 2,048 + 256 = 598,793,104,261,120,012,544` (`256` for the output stores).
- **Call and return selection:** `d.o` has `11` static call sites and `10` ret sites in `10` symbols; every `ret` is billed as an N-way mux over the `256` call-site slots (one `unsigned_compare[64]` and one `conditional-branch256` per slot and per `ret`, `256 x 256` per `CHG` step), rows `preproc_offline_callframe_cmp64` and `preproc_offline_callframe_br256`.

### D.3 Exact `17`-Row Offline & Output-Store `collision-gates-v3` Categories of the Whole Recorded Search and the Derivation (`B_pre` Summary)
- **Whole search charged (D.3):** `R_TOT = 7,920,000,000,000,000 + 1,216,857,670,000,000 = 9,136,857,670,000,000` raw trials of the GPU hunter (`2^53.020620`): the `v7_f45` campaign `W28..W33` (`30` runs, `1,216,857,670,000,000`, the originating run of `21,667,040,000,000` included) and the earlier waves `W04..W27` (`<= 144` runs x `<= 55 x 10^12`, an upper bound), with no prorating and no discarding of failed runs. `U_CHG = 32 x R_TOT + 6 = 292,379,445,440,000,006` (`2^58.020620` `CHG` steps): `32` steps per raw trial is a bound taken from the CPU reference hunter (metered at `24.98` per raw trial), not a measurement of the GPU kernel, plus the `6` steps of `CAP_HUNT_CHG` of the derivation. The generator-state rows `preproc_prng_*` are evaluated on `R_TOT x {8, 32, 128}`.
- **Exact Offline `B_pre` (excluding `256` online `FOUND` output byte stores):** **`60,428,831,144,072,104,556,405,905,184` gates** (`2^95.609224` gates = **`2^79.712749373583` `R=40` hash-equivalents** at `D = 60,998`).
- **Exact All-17-Row Sum (including `found_output_serial_stores` `256 x store[8, ab=59]`):** **`60,429,285,081,550,270,401,058,923,040` gates** (`2^95.609235` gates = **`2^79.712760210974` `R=40` hash-equivalents** at `D = 60,998`).

| Category ID | Count Expression | Organizer Cap (`collision-gates-v3`) | Gates |
|---|---|---|---:|
| `preproc_prng_mul64` | `R_TOT * 8` | `integer_caps_by_width:multiply:64` (`23,878`) | `1,745,359,099,554,080,000,000` |
| `preproc_prng_varshift64` | `R_TOT * 32` | `integer_caps_by_width:variable_arithmetic_shift:64` (`1,355`) | `396,174,148,571,200,000,000` |
| `preproc_prng_alu64` | `R_TOT * 128` | `integer_caps_by_width:add:64` (`314`) | `367,228,583,472,640,000,000` |
| `preproc_hunter_mul64` | `U_CHG * 8` | `integer_caps_by_width:multiply:64` (`23,878`) | `55,851,491,185,730,561,146,144` |
| `preproc_hunter_varshift64` | `U_CHG * 256` | `integer_caps_by_width:variable_arithmetic_shift:64` (`1,355`) | `101,420,582,034,227,202,081,280` |
| `preproc_hunter_alu64` | `U_CHG * 4096` | `integer_caps_by_width:add:64` (`314`) | `376,042,069,475,983,367,716,864` |
| `preproc_hunter_disc_mem` | `U_CHG * 2048` | `addressed_memory_caps:store:64:ab=15` (`100,821,131`) | `60,370,998,006,607,038,965,610,057,728` |
| `found_output_serial_stores` | `256` | `addressed_memory_caps:store:8:ab=59` (`1,773,193,274,085,330,675,851`) | `453,937,478,165,844,653,017,856` |
| `preproc_subword_ea_add` | `4 * M_off` | `integer_caps_by_width:add:64` (`314`) | `752,084,138,951,966,735,755,264` |
| `preproc_subword_bounds` | `4 * M_off` | `integer_caps_by_width:unsigned_compare:64` (`253`) | `605,978,621,512,253,452,694,528` |
| `preproc_subword_shift_align` | `4 * M_off` | `old_word_ram_primitive_caps:variable-logical-shift256` (`6,137`) | `14,699,173,123,401,974,067,930,112` |
| `preproc_subword_mask_and` | `6 * M_off` | `old_word_ram_primitive_caps:and256` (`256`) | `919,746,208,145,080,339,267,584` |
| `preproc_subword_merge_or` | `4 * M_off` | `old_word_ram_primitive_caps:or256` (`256`) | `613,164,138,763,386,892,845,056` |
| `preproc_subword_ctrl` | `4 * M_off` | `old_word_ram_primitive_caps:conditional-branch256` (`1,532`) | `3,669,404,142,912,143,436,869,632` |
| `preproc_offline_ctrl` | `U_CHG * 4096` | `old_word_ram_primitive_caps:conditional-branch256` (`1,532`) | `1,834,702,071,456,071,717,650,432` |
| `preproc_offline_callframe_cmp64` | `U_CHG * 65536` | `integer_caps_by_width:unsigned_compare:64` (`253`) | `4,847,828,972,098,027,619,483,648` |
| `preproc_offline_callframe_br256` | `U_CHG * 65536` | `old_word_ram_primitive_caps:conditional-branch256` (`1,532`) | `29,355,233,143,297,147,482,406,912` |
| **SUBTOTAL Offline `B_pre` (16 offline rows, excl. `256` online output stores)** | **whole recorded search, program-enforced bound** | **`preprocessing_log2 = 79.712749373583` hash-eq (`95.609224` gates)** | **`60,428,831,144,072,104,556,405,905,184`** |
| **TOTAL All `17` Rows (incl. `found_output_serial_stores` `ab=59 x 256`)** | **`0` `signed_divide[64]`, `0` direct lump** | **`79.712760210974` hash-eq (`95.609235` gates)** | **`60,429,285,081,550,270,401,058,923,040`** |

### D.4 Per-Symbol `objdump -dr d.o` Audit (`-Oz -fno-tree-loop-distribute-patterns -mno-sse -mno-mmx`)
| Symbol | ins | mul | shf | alu | mem | br |
|---|---:|---:|---:|---:|---:|---:|
| `S0_h` | 8 | 0 | 3 | 4 | 1 | 1 |
| `S1_h` | 8 | 0 | 3 | 4 | 1 | 1 |
| `s0_h` | 8 | 0 | 3 | 4 | 1 | 1 |
| `s1_h` | 8 | 0 | 3 | 4 | 1 | 1 |
| `h_chg.constprop.0` | 11 | 0 | 0 | 9 | 6 | 2 |
| `derive_advice_bounded` | 157 | 0 | 0 | 141 | 93 | 16 |
| `p0_discover_a056385a_4head_bounded_r40` | 33 | 0 | 0 | 25 | 21 | 8 |
| `r40_s6g_last_chg` | 2 | 0 | 0 | 1 | 2 | 1 |
| `r40_s6g_n_heads` | 2 | 0 | 0 | 1 | 2 | 1 |
| `r40_s6g_adv156_ptr` | 2 | 0 | 0 | 1 | 2 | 1 |

Section sizes (`readelf -SW d.o`):
```
There are 11 section headers, starting at offset 0xae8:

Section Headers:
  [Nr] Name              Type            Address          Off    Size   ES Flg Lk Inf Al
  [ 0]                   NULL            0000000000000000 000000 000000 00      0   0  0
  [ 1] .text             PROGBITS        0000000000000000 000040 000311 00  AX  0   0  1
  [ 2] .rela.text        RELA            0000000000000000 000910 000180 18   I  8   1  8
  [ 3] .data             PROGBITS        0000000000000000 000351 000000 00  WA  0   0  1
  [ 4] .bss              NOBITS          0000000000000000 000358 0002a0 00  WA  0   0 32
  [ 5] .rodata           PROGBITS        0000000000000000 000358 0002d0 00   A  0   0 32
  [ 6] .comment          PROGBITS        0000000000000000 000628 000027 01  MS  0   0  1
  [ 7] .note.GNU-stack   PROGBITS        0000000000000000 00064f 000000 00      0   0  1
  [ 8] .symtab           SYMTAB          0000000000000000 000650 0001e0 18      9  15  8
  [ 9] .strtab           STRTAB          0000000000000000 000830 0000dc 00      0   0  1
  [10] .shstrtab         STRTAB          0000000000000000 000a90 000052 00      0   0  1
Key to Flags:
```

## Appendix E. Exact Coupled Evaluation of Part B, Rounds 21..25 (`exact_coupled.c`)
- For each head (the file `specs/hNNN.txt` of a run holds `S_17^L`, `S_17^R`, `W_L[4..16]`, `W_R[4..16]` of its record): (1) all `2^32` values of `E_22^L` with `hw(E_22 ^ (E_22 + NDK)) = 6` for which the round-`22` relation is solvable are enumerated (`8,388,608` values, none truncated); (2) `M` Part A survivors are collected by unmodified FIPS rounds `17..20` on uniform `W_17..W_20`; (3) for each survivor, `W_21` runs over all `2^32` values (the map `W_21 -> E_22^L` is a bijection, so the table of (1) is all of them with `hw = 6`), `W_22 = s1(W_20) + W_15 + s0(W_7) + W_6`, `W_23 = s1(W_21) + W_16 + s0(W_8) + W_7`, `W_24`, `W_25` are the true schedule words, and unmodified FIPS rounds `21..25` are run on both lanes; counted: round `22`, `23`, `24` cancellations and the equality of all `256` state bits after round `25`. There is no factor for rounds `22..24`; the only sampling is over the `M` survivors (cluster-robust two-sigma in the output). SHA-256 `36702f0353e46da91dd5ef41ade90c652b8f6c7c04cd898bbdee788037d3b147`, `17,044` B; the program is run `12` times (`3, 3, 3, 3` per head, own label seed each, `M = 10,000` survivors per run); outputs:
```
=== RUN h101 ===
[h101] Step 1 EXHAUSTIVE 2^32 E_22_L table (4.29s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h101] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 22.54s (trials=10477617152 -> PartA=19.99888b)
  r22 (EXACT)                      :    278921216  (17.232430 b, exact theory = 17.000000 b) | live_survs=266/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4653212  (5.905487 b, ratio=0.016683 +- 0.002833 [2s] vs 1/64=0.015625) | live=165/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        73063  (5.992942 b, ratio=0.015702 +- 0.000109 [2s] vs 1/64=0.015625) | live=162/10000
  r25 | r24 (FULL 256-bit L26==R26):        73063  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        73063 / (10000 x 2^32) => 29.130859 b +- 0.3006 b (cluster 2-sigma; 2s-cons=29.467979 b)
  Per-PartA-survivor mean r25 hits : 7.3063 +- 1.5225 (2s) [theory = 8.0000] | hitting survivors: 162 / 10000
=== RUN h102 ===
[h102] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.15s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h102] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 12.68s (trials=10368962560 -> PartA=19.98384b)
  r22 (EXACT)                      :    322961408  (17.020926 b, exact theory = 17.000000 b) | live_survs=308/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4628651  (6.124626 b, ratio=0.014332 +- 0.002324 [2s] vs 1/64=0.015625) | live=191/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        72446  (5.997542 b, ratio=0.015652 +- 0.000121 [2s] vs 1/64=0.015625) | live=188/10000
  r25 | r24 (FULL 256-bit L26==R26):        72446  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        72446 / (10000 x 2^32) => 29.143094 b +- 0.2852 b (cluster 2-sigma; 2s-cons=29.460889 b)
  Per-PartA-survivor mean r25 hits : 7.2446 +- 1.4323 (2s) [theory = 8.0000] | hitting survivors: 188 / 10000
=== RUN h103 ===
[h103] Step 1 EXHAUSTIVE 2^32 E_22_L table (4.15s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h103] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 23.84s (trials=10629185536 -> PartA=20.01960b)
  r22 (EXACT)                      :    301989888  (17.117787 b, exact theory = 17.000000 b) | live_survs=288/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5647446  (5.740758 b, ratio=0.018701 +- 0.002898 [2s] vs 1/64=0.015625) | live=183/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        88339  (5.998404 b, ratio=0.015642 +- 0.000097 [2s] vs 1/64=0.015625) | live=181/10000
  r25 | r24 (FULL 256-bit L26==R26):        88339  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        88339 / (10000 x 2^32) => 28.856949 b +- 0.2793 b (cluster 2-sigma; 2s-cons=29.167407 b)
  Per-PartA-survivor mean r25 hits : 8.8339 +- 1.7104 (2s) [theory = 8.0000] | hitting survivors: 181 / 10000
=== RUN h201 ===
[h201] Step 1 EXHAUSTIVE 2^32 E_22_L table (4.26s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h201] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 23.11s (trials=10535694336 -> PartA=20.00685b)
  r22 (EXACT)                      :    360710144  (16.861448 b, exact theory = 17.000000 b) | live_survs=344/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5566636  (6.017890 b, ratio=0.015432 +- 0.002366 [2s] vs 1/64=0.015625) | live=218/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        86589  (6.006478 b, ratio=0.015555 +- 0.000110 [2s] vs 1/64=0.015625) | live=214/10000
  r25 | r24 (FULL 256-bit L26==R26):        86589  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        86589 / (10000 x 2^32) => 28.885816 b +- 0.2686 b (cluster 2-sigma; 2s-cons=29.183032 b)
  Per-PartA-survivor mean r25 hits : 8.6589 +- 1.6121 (2s) [theory = 8.0000] | hitting survivors: 214 / 10000
=== RUN h202 ===
[h202] Step 1 EXHAUSTIVE 2^32 E_22_L table (3.88s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h202] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 22.88s (trials=10410221568 -> PartA=19.98957b)
  r22 (EXACT)                      :    368050176  (16.832385 b, exact theory = 17.000000 b) | live_survs=351/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4907701  (6.228711 b, ratio=0.013334 +- 0.002004 [2s] vs 1/64=0.015625) | live=222/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        76702  (5.999639 b, ratio=0.015629 +- 0.000110 [2s] vs 1/64=0.015625) | live=218/10000
  r25 | r24 (FULL 256-bit L26==R26):        76702  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        76702 / (10000 x 2^32) => 29.060736 b +- 0.2648 b (cluster 2-sigma; 2s-cons=29.353260 b)
  Per-PartA-survivor mean r25 hits : 7.6702 +- 1.4077 (2s) [theory = 8.0000] | hitting survivors: 218 / 10000
=== RUN h203 ===
[h203] Step 1 EXHAUSTIVE 2^32 E_22_L table (3.71s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h203] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 19.27s (trials=10475671552 -> PartA=19.99861b)
  r22 (EXACT)                      :    336592896  (16.961283 b, exact theory = 17.000000 b) | live_survs=321/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5262214  (5.999191 b, ratio=0.015634 +- 0.002420 [2s] vs 1/64=0.015625) | live=191/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        82389  (5.997074 b, ratio=0.015657 +- 0.000117 [2s] vs 1/64=0.015625) | live=190/10000
  r25 | r24 (FULL 256-bit L26==R26):        82389  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        82389 / (10000 x 2^32) => 28.957548 b +- 0.2739 b (cluster 2-sigma; 2s-cons=29.261296 b)
  Per-PartA-survivor mean r25 hits : 8.2389 +- 1.5642 (2s) [theory = 8.0000] | hitting survivors: 190 / 10000
=== RUN h301 ===
[h301] Step 1 EXHAUSTIVE 2^32 E_22_L table (4.15s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h301] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 23.58s (trials=10431057920 -> PartA=19.99245b)
  r22 (EXACT)                      :    349175808  (16.908334 b, exact theory = 17.000000 b) | live_survs=333/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      6235389  (5.807330 b, ratio=0.017857 +- 0.002664 [2s] vs 1/64=0.015625) | live=217/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        97613  (5.997262 b, ratio=0.015655 +- 0.000084 [2s] vs 1/64=0.015625) | live=213/10000
  r25 | r24 (FULL 256-bit L26==R26):        97613  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        97613 / (10000 x 2^32) => 28.712927 b +- 0.2654 b (cluster 2-sigma; 2s-cons=29.006214 b)
  Per-PartA-survivor mean r25 hits : 9.7613 +- 1.7957 (2s) [theory = 8.0000] | hitting survivors: 213 / 10000
=== RUN h302 ===
[h302] Step 1 EXHAUSTIVE 2^32 E_22_L table (4.07s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h302] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 24.17s (trials=10637869056 -> PartA=20.02078b)
  r22 (EXACT)                      :    365953024  (16.840629 b, exact theory = 17.000000 b) | live_survs=349/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5889429  (5.957387 b, ratio=0.016093 +- 0.002445 [2s] vs 1/64=0.015625) | live=224/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        92111  (5.998611 b, ratio=0.015640 +- 0.000098 [2s] vs 1/64=0.015625) | live=219/10000
  r25 | r24 (FULL 256-bit L26==R26):        92111  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        92111 / (10000 x 2^32) => 28.796627 b +- 0.2670 b (cluster 2-sigma; 2s-cons=29.091928 b)
  Per-PartA-survivor mean r25 hits : 9.2111 +- 1.7050 (2s) [theory = 8.0000] | hitting survivors: 219 / 10000
=== RUN h303 ===
[h303] Step 1 EXHAUSTIVE 2^32 E_22_L table (3.72s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h303] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 20.01s (trials=10494058496 -> PartA=20.00114b)
  r22 (EXACT)                      :    338690048  (16.952322 b, exact theory = 17.000000 b) | live_survs=323/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5076748  (6.059917 b, ratio=0.014989 +- 0.002493 [2s] vs 1/64=0.015625) | live=190/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        79371  (5.999149 b, ratio=0.015634 +- 0.000112 [2s] vs 1/64=0.015625) | live=188/10000
  r25 | r24 (FULL 256-bit L26==R26):        79371  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        79371 / (10000 x 2^32) => 29.011388 b +- 0.2876 b (cluster 2-sigma; 2s-cons=29.332114 b)
  Per-PartA-survivor mean r25 hits : 7.9371 +- 1.5821 (2s) [theory = 8.0000] | hitting survivors: 188 / 10000
=== RUN h401 ===
[h401] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.21s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h401] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 12.51s (trials=10451845120 -> PartA=19.99533b)
  r22 (EXACT)                      :    329252864  (16.993092 b, exact theory = 17.000000 b) | live_survs=314/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4566543  (6.171950 b, ratio=0.013869 +- 0.002464 [2s] vs 1/64=0.015625) | live=184/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        71514  (5.996733 b, ratio=0.015660 +- 0.000098 [2s] vs 1/64=0.015625) | live=183/10000
  r25 | r24 (FULL 256-bit L26==R26):        71514  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        71514 / (10000 x 2^32) => 29.161774 b +- 0.3028 b (cluster 2-sigma; 2s-cons=29.501615 b)
  Per-PartA-survivor mean r25 hits : 7.1514 +- 1.5009 (2s) [theory = 8.0000] | hitting survivors: 183 / 10000
=== RUN h402 ===
[h402] Step 1 EXHAUSTIVE 2^32 E_22_L table (4.04s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h402] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 22.89s (trials=10486816768 -> PartA=20.00015b)
  r22 (EXACT)                      :    333447168  (16.974829 b, exact theory = 17.000000 b) | live_survs=318/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5129808  (6.022410 b, ratio=0.015384 +- 0.002417 [2s] vs 1/64=0.015625) | live=204/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        80054  (6.001788 b, ratio=0.015606 +- 0.000118 [2s] vs 1/64=0.015625) | live=201/10000
  r25 | r24 (FULL 256-bit L26==R26):        80054  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        80054 / (10000 x 2^32) => 28.999027 b +- 0.2781 b (cluster 2-sigma; 2s-cons=29.308021 b)
  Per-PartA-survivor mean r25 hits : 8.0054 +- 1.5434 (2s) [theory = 8.0000] | hitting survivors: 201 / 10000
=== RUN h403 ===
[h403] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.75s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h403] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 17.10s (trials=10543779840 -> PartA=20.00796b)
  r22 (EXACT)                      :    294649856  (17.153286 b, exact theory = 17.000000 b) | live_survs=281/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      3985033  (6.208266 b, ratio=0.013525 +- 0.002379 [2s] vs 1/64=0.015625) | live=168/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        61962  (6.007064 b, ratio=0.015549 +- 0.000113 [2s] vs 1/64=0.015625) | live=168/10000
  r25 | r24 (FULL 256-bit L26==R26):        61962  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        61962 / (10000 x 2^32) => 29.368616 b +- 0.3062 b (cluster 2-sigma; 2s-cons=29.712808 b)
  Per-PartA-survivor mean r25 hits : 6.1962 +- 1.3152 (2s) [theory = 8.0000] | hitting survivors: 168 / 10000
```
- **Pooled over the `12` runs on the `4` heads:** `962,153` full-state equalities in `515,396,075,520,000` trajectories, `2^-28.9968`; two cluster-robust sigma `0.1034` b; the value used by `p_hit` is `2^-29.1001` (runs: min `28.713` b, max `29.369` b). Each run listed is an independent label-seeded survivor sample of one of the four heads (the first digit of the label `hNNN` is the head).
```c
/*
 * exact_coupled_r21_25_partB_proof.c
 *
 * Freestanding C99 zero-assumption exact evaluator of Part B (rounds 21..25)
 * under the REAL coupled SHA-256 message schedule:
 *   W_22 = s1(W_20) + W_15 + s0(W_7)  + W_6
 *   W_23 = s1(W_21) + W_16 + s0(W_8)  + W_7
 *   W_24 = s1(W_22) + W_17 + s0(W_9)  + W_8
 *   W_25 = s1(W_23) + W_18 + s0(W_10) + W_9  (with W_25_R = W_25_L + DK)
 *
 * ZERO 2^-12 assumption! ZERO r23/r24 independence assumption!
 * Method:
 *   1. Exhaustively enumerate ALL E_22_L in [0, 2^32) with hw(E_22_L ^ (E_22_L + NDK)) == 6
 *      for which -(S1(E_22_R) - S1(E_22_L)) is reachable by dCh(E_22, f, g) for SOME (f, g).
 *      (Note: any E_22_L outside this exact set has 0 solutions in r=22 for ALL (E_21, E_20).)
 *   2. Collect M real unmodified FIPS-180-4 Part A survivors (r=17..20 passing L_21 == R_21
 *      on rounds 18..20 with carry-free r=17 on the exhibited core's S_17_L/R + W_L[4..16]).
 *   3. For EACH real Part A survivor (S_21_L, S_21_R, W_17..W_20):
 *      - W_22 and W_24 are FIXED by the real coupled schedule from (W_20, W_17, W_6..15).
 *      - Since E_22_L = D_21 + T1_21_base + W_21 is a 1-to-1 bijection on [0, 2^32),
 *        iterating over the ENTIRE exhaustive reachable E_22_L table evaluates ALL 2^32
 *        values of W_21 with hw(xE_22)==6 EXACTLY (zero W_21 sampling error!).
 *      - For each candidate W_21 = E_22_L - const_21, compute REAL coupled W_23 = s1(W_21) + C_23
 *        and W_25_L = s1(W_23) + C_25, then run UNMODIFIED FIPS-180-4 SHA-256 rounds 21..25
 *        directly on (L, R) and count EXACT hits at:
 *          * r22_pass: dA_23 == 0 && dE_23 == 0
 *          * r23_pass: dA_24 == 0 && dE_24 == 0 (REAL coupled W_22 = s1(W_20) + C_22!)
 *          * r24_pass: dA_25 == 0 && dE_25 == 0 (REAL coupled W_23 = s1(W_21) + C_23!)
 *          * r25_full: L_26[0..7] == R_26[0..7] (ALL 256 STATE BITS EQUAL after r=25!)
 *          * r25_f25 : r25_full AND (s1(W_25_L + DK) - s1(W_25_L) == need_ds1_25)
 *
 * Usage: gcc -O3 -fopenmp exact_coupled_r21_25_partB_proof.c -o exact_coupled_r21_25_partB_proof -lm
 *        ./exact_coupled_r21_25_partB_proof <core_spec.txt> <M_partA_survivors> [label]
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>

static const uint32_t K40[40] = {
    0x428a2f98U,0x71374491U,0xb5c0fbcfU,0xe9b5dba5U,0x3956c25bU,0x59f111f1U,0x923f82a4U,0xab1c5ed5U,
    0xd807aa98U,0x12835b01U,0x243185beU,0x550c7dc3U,0x72be5d74U,0x80deb1feU,0x9bdc06a7U,0xc19bf174U,
    0xe49b69c1U,0xefbe4786U,0x0fc19dc6U,0x240ca1ccU,0x2de92c6fU,0x4a7484aaU,0x5cb0a9dcU,0x76f988daU,
    0x983e5152U,0xa831c66dU,0xb00327c8U,0xbf597fc7U,0xc6e00bf3U,0xd5a79147U,0x06ca6351U,0x14292967U,
    0x27b70a85U,0x2e1b2138U,0x4d2c6dfcU,0x53380d13U,0x650a7354U,0x766a0abbU,0x81c2c92eU,0x92722c85U
};

static inline uint32_t rr(uint32_t x, int n){ return (x>>n)|(x<<(32-n)); }
static inline uint32_t S0(uint32_t x){ return rr(x,2)^rr(x,13)^rr(x,22); }
static inline uint32_t S1(uint32_t x){ return rr(x,6)^rr(x,11)^rr(x,25); }
static inline uint32_t s0(uint32_t x){ return rr(x,7)^rr(x,18)^(x>>3); }
static inline uint32_t s1(uint32_t x){ return rr(x,17)^rr(x,19)^(x>>10); }
static inline uint32_t Ch(uint32_t e,uint32_t f,uint32_t g){ return (e&f)^((~e)&g); }
static inline uint32_t Maj(uint32_t a,uint32_t b,uint32_t c){ return (a&b)|(c&(a|b)); }

static inline void fips_step(uint32_t st[8], uint32_t w, int r){
    uint32_t t1 = st[7] + S1(st[4]) + Ch(st[4],st[5],st[6]) + K40[r] + w;
    uint32_t t2 = S0(st[0]) + Maj(st[0],st[1],st[2]);
    st[7]=st[6]; st[6]=st[5]; st[5]=st[4]; st[4]=st[3]+t1;
    st[3]=st[2]; st[2]=st[1]; st[1]=st[0]; st[0]=t1+t2;
}

static inline uint64_t sm64(uint64_t *s){
    uint64_t z = (*s += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}

static inline int is_dch_reachable(uint32_t x, uint32_t need){
    uint8_t st = 2; /* bit0: c=-1, bit1: c=0, bit2: c=+1 */
    for(int k = 0; k < 32 && st; k++){
        int nb = (int)((need >> k) & 1U);
        int xk = (int)((x >> k) & 1U);
        uint8_t nst = 0;
        for(int ci = 0; ci < 3; ci++){
            if(!((st >> ci) & 1U)) continue;
            int c = ci - 1;
            if(!xk){
                int d = c - nb;
                if((d & 1) == 0) nst |= (uint8_t)(1U << ((d >> 1) + 1));
            } else {
                for(int s = -1; s <= 1; s++){
                    int d = c + s - nb;
                    if((d & 1) == 0){
                        int nc = d >> 1;
                        if(nc >= -1 && nc <= 1) nst |= (uint8_t)(1U << (nc + 1));
                    }
                }
            }
        }
        st = nst;
    }
    return st != 0;
}

typedef struct {
    uint32_t S21L[8], S21R[8];
    uint32_t w17, w18, w19, w20;
} PartASurv;

int main(int argc, char **argv){
    if(argc < 3){
        fprintf(stderr, "Usage: %s <spec.txt> <M_partA_survivors> [label] [need_ds1_25_hex]\n", argv[0]);
        return 1;
    }
    const char *spec_path = argv[1];
    int M_target = atoi(argv[2]);
    const char *label = (argc > 3) ? argv[3] : "CORE";
    int check_f25 = (argc > 4);
    uint32_t need_ds1_25 = check_f25 ? (uint32_t)strtoul(argv[4], NULL, 16) : 0U;

    FILE *fp = fopen(spec_path, "r");
    if(!fp){ perror("fopen"); return 1; }
    uint32_t S17L[8], S17R[8], WL[17]={0}, WR[17]={0};
    for(int i=0;i<8;i++) if(fscanf(fp, "%x", &S17L[i]) != 1) return 2;
    for(int i=0;i<8;i++) if(fscanf(fp, "%x", &S17R[i]) != 1) return 2;
    for(int r=4;r<=16;r++) if(fscanf(fp, "%x", &WL[r]) != 1) return 2;
    for(int r=4;r<=16;r++) if(fscanf(fp, "%x", &WR[r]) != 1) return 2;
    fclose(fp);

    const uint32_t DK = 0x81fff020U, NDK = 0x7e000fe0U, M4_CF = 0x82001020U;
    /* Exact schedule constants from exhibited core's W_L[6..16] */
    const uint32_t C22 = WL[15] + s0(WL[7]) + WL[6];
    const uint32_t C23 = WL[16] + s0(WL[8]) + WL[7];
    const uint32_t C24_base = s0(WL[9]) + WL[8];
    const uint32_t C25_base = s0(WL[10]) + WL[9];

    omp_set_num_threads(8);
    double t0 = omp_get_wtime();

    /* Step 1: Exhaustively enumerate ALL E_22_L in [0, 2^32) with hw(xE_22)==6 AND dCh-reachable! */
    const uint32_t MAX_LIVE = 33554432U;
    uint32_t *live_e22 = (uint32_t*)malloc((size_t)MAX_LIVE * sizeof(uint32_t));
    uint32_t *live_need = (uint32_t*)malloc((size_t)MAX_LIVE * sizeof(uint32_t));
    uint32_t n_live_e22 = 0;
    uint64_t hw6_cnt = 0, trunc_cnt = 0;

    #pragma omp parallel for reduction(+:hw6_cnt,trunc_cnt) schedule(static)
    for(uint64_t blk = 0; blk < 256; blk++){
        uint32_t base = (uint32_t)(blk << 24);
        uint32_t *lbuf_e = (uint32_t*)malloc(262144U * 4);
        uint32_t *lbuf_n = (uint32_t*)malloc(262144U * 4);
        uint32_t nl = 0;
        for(uint32_t i = 0; i < (1U << 24); i++){
            uint32_t e = base | i;
            uint32_t eR = e + NDK;
            uint32_t x = e ^ eR;
            if(__builtin_popcount(x) != 6) continue;
            hw6_cnt++;
            uint32_t need = (uint32_t)(0U - (S1(eR) - S1(e)));
            if(is_dch_reachable(x, need)){
                if(nl < 262144U){ lbuf_e[nl] = e; lbuf_n[nl] = need; nl++; }
                else trunc_cnt++;
            }
        }
        #pragma omp critical
        {
            for(uint32_t k = 0; k < nl && n_live_e22 < MAX_LIVE; k++){
                live_e22[n_live_e22] = lbuf_e[k];
                live_need[n_live_e22] = lbuf_n[k];
                n_live_e22++;
            }
        }
        free(lbuf_e); free(lbuf_n);
    }
    double t1 = omp_get_wtime();
    printf("[%s] Step 1 EXHAUSTIVE 2^32 E_22_L table (%.2fs): hw6=%llu, reachable_live_e22=%u, trunc=%llu (100%% of 2^32 hw=6!)\n",
           label, t1 - t0, (unsigned long long)hw6_cnt, n_live_e22, (unsigned long long)trunc_cnt);
    fflush(stdout);

    /* Step 2: Collect M_target REAL unmodified FIPS-180-4 Part A survivors (r=17..20) */
    PartASurv *survs = (PartASurv*)malloc((size_t)M_target * sizeof(PartASurv));
    int n_survs = 0;
    uint64_t tot_trials = 0;
    #pragma omp parallel reduction(+:tot_trials)
    {
        int tid = omp_get_thread_num();
        uint64_t lab_h = 1469598103934665603ULL; for (const char *q = label; *q; q++) { lab_h ^= (unsigned char)*q; lab_h *= 1099511628211ULL; }
        uint64_t rng = 0x20261222B2324001ULL ^ lab_h ^ ((uint64_t)(tid + 1) * 0x9e3779b97f4a7c15ULL);
        while(1){
            int cur;
            #pragma omp atomic read
            cur = n_survs;
            if(cur >= M_target) break;
            for(int batch = 0; batch < 4096; batch++){
                uint64_t r0 = sm64(&rng), r1 = sm64(&rng);
                uint32_t w17 = (uint32_t)r0, w18 = (uint32_t)(r0 >> 32);
                uint32_t L[8], R[8];
                for(int k=0;k<8;k++){ L[k]=S17L[k]; R[k]=S17R[k]; }
                fips_step(L, w17, 17); fips_step(R, w17, 17);
                tot_trials++;
                if((L[0] ^ R[0]) != M4_CF) continue;
                fips_step(L, w18, 18); fips_step(R, w18, 18);
                if(L[0] != R[0] || L[4] != R[4]) continue;
                uint32_t w19 = (uint32_t)r1, w20 = (uint32_t)(r1 >> 32);
                fips_step(L, w19, 19); fips_step(R, w19, 19);
                if(L[0] != R[0] || L[4] != R[4]) continue;
                fips_step(L, w20, 20); fips_step(R, w20, 20);
                if(L[0] != R[0] || L[4] != R[4]) continue;
                #pragma omp critical
                {
                    if(n_survs < M_target){
                        PartASurv *p = &survs[n_survs++];
                        for(int k=0;k<8;k++){ p->S21L[k]=L[k]; p->S21R[k]=R[k]; }
                        p->w17=w17; p->w18=w18; p->w19=w19; p->w20=w20;
                    }
                }
            }
        }
    }
    double t2 = omp_get_wtime();
    printf("[%s] Step 2 Collected %d REAL Part A (r=17..20) survivors in %.2fs (trials=%llu -> PartA=%.5fb)\n",
           label, n_survs, t2 - t1, (unsigned long long)tot_trials, log2((double)tot_trials / (double)n_survs));
    fflush(stdout);

    /* Step 3: For EVERY Part A survivor, evaluate ALL 2^32 W_21 values (hw=6) EXACTLY
       through UNMODIFIED FIPS-180-4 rounds 21..25 with REAL COUPLED W_22, W_23, W_24, W_25! */
    uint64_t *per_r22 = (uint64_t*)calloc((size_t)n_survs, sizeof(uint64_t));
    uint64_t *per_r23 = (uint64_t*)calloc((size_t)n_survs, sizeof(uint64_t));
    uint64_t *per_r24 = (uint64_t*)calloc((size_t)n_survs, sizeof(uint64_t));
    uint64_t *per_r25 = (uint64_t*)calloc((size_t)n_survs, sizeof(uint64_t));
    uint64_t sum_r22 = 0, sum_r23 = 0, sum_r24 = 0, sum_r25 = 0, sum_f25 = 0;
    uint64_t zero_r22 = 0, zero_r23 = 0, zero_r24 = 0, zero_r25_survs = 0;
    #pragma omp parallel for reduction(+:sum_r22,sum_r23,sum_r24,sum_r25,sum_f25,zero_r22,zero_r23,zero_r24,zero_r25_survs) schedule(dynamic, 4)
    for(int m = 0; m < n_survs; m++){
        const PartASurv *P = &survs[m];
        /* Constant offset mapping W_21 -> E_22_L in round 21 */
        uint32_t t1_21_base = P->S21L[7] + S1(P->S21L[4]) + Ch(P->S21L[4], P->S21L[5], P->S21L[6]) + K40[21];
        uint32_t const_21 = P->S21L[3] + t1_21_base;
        uint32_t E21 = P->S21L[4], E20 = P->S21L[5];
        /* REAL coupled W_22 and W_24 fixed by W_20 and W_17! */
        uint32_t w22 = s1(P->w20) + C22;
        uint32_t w24 = s1(w22) + P->w17 + C24_base;
        uint64_t lr22 = 0, lr23 = 0, lr24 = 0, lr25 = 0, lf25 = 0;

        for(uint32_t idx = 0; idx < n_live_e22; idx++){
            uint32_t e22L = live_e22[idx];
            uint32_t e22R = e22L + NDK;
            /* Fast exact r=22 filter: dCh(e22, E21, E20) == live_need[idx] */
            if((uint32_t)(Ch(e22R, E21, E20) - Ch(e22L, E21, E20)) != live_need[idx]) continue;

            /* Exact W_21 from bijection + REAL coupled W_23, W_25_L, W_25_R */
            uint32_t w21 = e22L - const_21;
            uint32_t w23 = s1(w21) + C23;
            uint32_t w25L = s1(w23) + P->w18 + C25_base;
            uint32_t w25R = w25L + DK;

            /* Run UNMODIFIED FIPS-180-4 SHA-256 rounds 21..25 directly! */
            uint32_t L[8], R[8];
            for(int k=0;k<8;k++){ L[k]=P->S21L[k]; R[k]=P->S21R[k]; }
            fips_step(L, w21, 21); fips_step(R, w21, 21);
            /* r=22 with REAL coupled w22 = s1(w20) + W15 + s0(W7) + W6 */
            fips_step(L, w22, 22); fips_step(R, w22, 22);
            if(L[0] != R[0] || L[4] != R[4]) continue;
            lr22++;
            /* r=23 with REAL coupled w23 = s1(w21) + W16 + s0(W8) + W7 */
            fips_step(L, w23, 23); fips_step(R, w23, 23);
            if(L[0] != R[0] || L[4] != R[4]) continue;
            lr23++;
            /* r=24 with REAL coupled w24 = s1(w22) + w17 + s0(W9) + W8 */
            fips_step(L, w24, 24); fips_step(R, w24, 24);
            if(L[0] != R[0] || L[4] != R[4]) continue;
            lr24++;
            /* r=25 with REAL coupled w25L = s1(w23) + w18 + s0(W10) + W9, w25R = w25L + DK */
            fips_step(L, w25L, 25); fips_step(R, w25R, 25);
            int eq_all = 1;
            for(int k=0;k<8;k++) if(L[k] != R[k]) { eq_all = 0; break; }
            if(!eq_all) continue;
            lr25++;
            if(check_f25 && (uint32_t)(s1(w25R) - s1(w25L)) == need_ds1_25) lf25++;
        }
        per_r22[m] = lr22; per_r23[m] = lr23; per_r24[m] = lr24; per_r25[m] = lr25;
        sum_r22 += lr22; sum_r23 += lr23; sum_r24 += lr24; sum_r25 += lr25; sum_f25 += lf25;
        if(lr22 == 0) zero_r22++;
        if(lr23 == 0) zero_r23++;
        if(lr24 == 0) zero_r24++;
        if(lr25 == 0) zero_r25_survs++;
    }
    double t3 = omp_get_wtime();
    double denom = (double)n_survs * 4294967296.0;
    double p22 = (double)sum_r22 / denom;
    double p23_given_22 = (double)sum_r23 / (double)sum_r22;
    double p24_given_23 = (double)sum_r24 / (double)sum_r23;
    double p25_given_24 = (double)sum_r25 / (double)sum_r24;
    double pB = (double)sum_r25 / denom;

    /* Exact cluster-robust standard error across the M independent Part A survivors! */
    double mean_r25 = (double)sum_r25 / (double)n_survs;
    double var_r25 = 0.0;
    for(int m = 0; m < n_survs; m++){
        double d = (double)per_r25[m] - mean_r25;
        var_r25 += d * d;
    }
    var_r25 /= (double)(n_survs - 1);
    double se_mean_r25 = sqrt(var_r25 / (double)n_survs);
    double se2_bits_cluster = 2.0 * (se_mean_r25 / mean_r25) / log(2.0);
    double pB_lower2s_bits = -log2((mean_r25 - 2.0 * se_mean_r25) / 4294967296.0);

    /* Ratio SE for r23|r22 and r24|r23 across r22-live / r23-live survivors */
    int n_r22_live = n_survs - (int)zero_r22;
    double var_r23_ratio = 0.0;
    for(int m = 0; m < n_survs; m++) if(per_r22[m] > 0){
        double d = (double)per_r23[m] - p23_given_22 * (double)per_r22[m];
        var_r23_ratio += d * d;
    }
    double se_p23 = sqrt(var_r23_ratio) / (double)sum_r22;
    double var_r24_ratio = 0.0;
    for(int m = 0; m < n_survs; m++) if(per_r23[m] > 0){
        double d = (double)per_r24[m] - p24_given_23 * (double)per_r23[m];
        var_r24_ratio += d * d;
    }
    double se_p24 = sqrt(var_r24_ratio) / (double)sum_r23;

    printf("\n=== [%s] EXACT COUPLED-SCHEDULE r=21..25 PART B PROOF (%.2fs, M=%d x 2^32 = %.3e trajectories) ===\n",
           label, t3 - t2, n_survs, denom);
    printf("  r22 (EXACT)                      : %12llu  (%.6f b, exact theory = 17.000000 b) | live_survs=%d/%d\n",
           (unsigned long long)sum_r22, -log2(p22), n_r22_live, n_survs);
    printf("  r23 | r22 (REAL W22=s1(W20)+C22) : %12llu  (%.6f b, ratio=%.6f +- %.6f [2s] vs 1/64=0.015625) | live=%d/%d\n",
           (unsigned long long)sum_r23, -log2(p23_given_22), p23_given_22, 2.0*se_p23, n_survs-(int)zero_r23, n_survs);
    printf("  r24 | r23 (REAL W23=s1(W21)+C23) : %12llu  (%.6f b, ratio=%.6f +- %.6f [2s] vs 1/64=0.015625) | live=%d/%d\n",
           (unsigned long long)sum_r24, -log2(p24_given_23), p24_given_23, 2.0*se_p24, n_survs-(int)zero_r24, n_survs);
    printf("  r25 | r24 (FULL 256-bit L26==R26): %12llu  (%.6f b, exact theory = 0.000000 b)\n",
           (unsigned long long)sum_r25, -log2(p25_given_24));
    printf("  EXACT COUPLED Part B (r=21..25)  : %12llu / (%d x 2^32) => %.6f b +- %.4f b (cluster 2-sigma; 2s-cons=%.6f b)\n",
           (unsigned long long)sum_r25, n_survs, -log2(pB), se2_bits_cluster, pB_lower2s_bits);
    printf("  Per-PartA-survivor mean r25 hits : %.4f +- %.4f (2s) [theory = 8.0000] | hitting survivors: %d / %d\n",
           mean_r25, 2.0 * se_mean_r25, n_survs - (int)zero_r25_survs, n_survs);
    if(check_f25){
        printf("  COUPLED r25 + F_25(%08x)    : %llu / %llu r25 hits (%.4f b) [FULL 40R COLLISIONS!]\n",
               need_ds1_25, (unsigned long long)sum_f25, (unsigned long long)sum_r25,
               sum_f25 ? -log2((double)sum_f25 / (double)sum_r25) : 99.99);
    }
    free(per_r22); free(per_r23); free(per_r24); free(per_r25);
    return 0;
}
```
## Appendix F. Part A Counts (`partA_stage_r.c`, `partA_stage.c`)
- **Exhibited core (the only row used by `p_hit`).** `N = 2^36` trials of: five uniform words (`splitmix64` streams of fixed seeds, `8` threads), the `5` unmodified FIPS steps `r = 17..21` of both lanes from the `S_17` pair of the records of Appendix C (all `4` heads share it; `S_17^L = a056385a 2a7428e1 176b41a4 a4dad36a bffdea61 7379680b 0dcec691 add83697`, `S_17^R = a056385a 2a7428e1 f5aebb84 a4dad36a bffdea61 7379680b 2f8b4cb1 add83697`), stage predicates `(a^L xor a^R) = 0x82001020` after `r = 17`, `a^L = a^R` and `e^L = e^R` after `r = 18, 19, 20`, `a^L = a^R` and `e^R - e^L = 0x7e000fe0` after `r = 21`; counts per stage in Table 9.1D, first row: `h21 = 66,062`. SHA-256 `a273d53b7ec46cc3c9880113bde95e769d0c957b8a9ce56aeb02714f091a998a`, `3,261` B; output:
```
FAMILY C0 N=68719476736 h17=8589994709 h18=16791101 h19=1051607 h20=66062 h21=66062 secs=117.0
```
```c
/* partA_stage.c: Part A of the R40 door per S_17 family: counts of unmodified FIPS steps r=17..21 (five uniform words), per-stage pass counts. */
#include <stdio.h>
#include <stdint.h>
#include <omp.h>
static const uint32_t K40[5] = {0xe49b69c1U,0xefbe4786U,0x0fc19dc6U,0x240ca1ccU,0x2de92c6fU};
static const uint32_t S17[1][2][8] = {{{0xa056385aU, 0x2a7428e1U, 0x176b41a4U, 0xa4dad36aU, 0xbffdea61U, 0x7379680bU, 0x0dcec691U, 0xadd83697U}, {0xa056385aU, 0x2a7428e1U, 0xf5aebb84U, 0xa4dad36aU, 0xbffdea61U, 0x7379680bU, 0x2f8b4cb1U, 0xadd83697U}}};

static inline uint32_t rr(uint32_t x, int n){ return (x>>n)|(x<<(32-n)); }
static inline uint32_t S0(uint32_t x){ return rr(x,2)^rr(x,13)^rr(x,22); }
static inline uint32_t S1(uint32_t x){ return rr(x,6)^rr(x,11)^rr(x,25); }
static inline uint32_t Ch(uint32_t e,uint32_t f,uint32_t g){ return (e&f)^((~e)&g); }
static inline uint32_t Maj(uint32_t a,uint32_t b,uint32_t c){ return (a&b)|(c&(a|b)); }
static inline void step(uint32_t st[8], uint32_t w, int i){
    uint32_t t1 = st[7] + S1(st[4]) + Ch(st[4],st[5],st[6]) + K40[i] + w;
    uint32_t t2 = S0(st[0]) + Maj(st[0],st[1],st[2]);
    st[7]=st[6];st[6]=st[5];st[5]=st[4];st[4]=st[3]+t1;st[3]=st[2];st[2]=st[1];st[1]=st[0];st[0]=t1+t2;
}
static inline uint64_t sm64(uint64_t *s){ uint64_t z=(*s+=0x9e3779b97f4a7c15ULL); z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL; z=(z^(z>>27))*0x94d049bb133111ebULL; return z^(z>>31); }
int main(void){
    const uint32_t NDK = 0x7e000fe0U, M4 = 0x82001020U;
    const uint64_t N = 1ULL << 36;
    for (int c = 0; c < 1; c++) {
        uint64_t h17=0,h18=0,h19=0,h20=0,h21=0; double t0 = omp_get_wtime();
        #pragma omp parallel num_threads(8) reduction(+:h17,h18,h19,h20,h21)
        {
            int tid = omp_get_thread_num();
            uint64_t rng = (0x5EED0000C7C70000ULL | ((uint64_t)c << 8) | (uint64_t)(tid + 1)) * 0x9e3779b97f4a7c15ULL;
            uint64_t per = N / 8ULL;
            for (uint64_t i = 0; i < per; i++) {
                uint64_t r0 = sm64(&rng), r1 = sm64(&rng), r2 = sm64(&rng);
                uint32_t L[8], R[8];
                for (int k = 0; k < 8; k++) { L[k] = S17[c][0][k]; R[k] = S17[c][1][k]; }
                step(L,(uint32_t)r0,0); step(R,(uint32_t)r0,0);
                if ((L[0]^R[0]) != M4) continue;
                h17++;
                step(L,(uint32_t)(r0>>32),1); step(R,(uint32_t)(r0>>32),1);
                if (L[0]!=R[0] || L[4]!=R[4]) continue;
                h18++;
                step(L,(uint32_t)r1,2); step(R,(uint32_t)r1,2);
                if (L[0]!=R[0] || L[4]!=R[4]) continue;
                h19++;
                step(L,(uint32_t)(r1>>32),3); step(R,(uint32_t)(r1>>32),3);
                if (L[0]!=R[0] || L[4]!=R[4]) continue;
                h20++;
                step(L,(uint32_t)r2,4); step(R,(uint32_t)r2,4);
                if (L[0]!=R[0] || (uint32_t)(R[4]-L[4]) != NDK) continue;
                h21++;
            }
        }
        printf("FAMILY C%d N=%llu h17=%llu h18=%llu h19=%llu h20=%llu h21=%llu secs=%.1f\n", c, (unsigned long long)N, (unsigned long long)h17, (unsigned long long)h18, (unsigned long long)h19, (unsigned long long)h20, (unsigned long long)h21, omp_get_wtime()-t0);
        fflush(stdout);
    }
    return 0;
}
```
- **Support rows (not used by `p_hit`).** The same program with the array `S17` replaced by the array below (five `S_17` pairs of other cores of the search outputs), the loop over the five pairs and another seed constant (`partA_stage.c`, SHA-256 `5d2b1b883957e3533018667200adb890ee0f1f85c7052d917d5c156508ff1218`, `4,054` B), at `2^37` trials each; output:
```
FAMILY C0 N=137438953472 h17=17179466040 h18=33556404 h19=2096320 h20=130222 h21=130222 secs=80.1
FAMILY C1 N=137438953472 h17=17180148133 h18=33550839 h19=2100182 h20=132160 h21=132160 secs=80.4
FAMILY C2 N=137438953472 h17=17179693612 h18=33563664 h19=2094256 h20=130591 h21=130591 secs=81.7
FAMILY C3 N=137438953472 h17=17180039966 h18=33547457 h19=2097675 h20=131411 h21=131411 secs=80.2
FAMILY C4 N=137438953472 h17=17180051870 h18=33560141 h19=2097940 h20=132003 h21=132003 secs=80.4
```
```c
#include <stdint.h>
static const uint32_t S17[5][2][8] = {
  {{0xe23e587cU,0x691e09cfU,0x721a22bdU,0x0e6907b0U,0xf6fca7b2U,0xf562ed74U,0xa0e16040U,0xcece98eeU},{0xe23e587cU,0x691e09cfU,0x90dd9c9dU,0x0e6907b0U,0xf6fca7b2U,0xf562ed74U,0x821de660U,0xcece98eeU}},
  {{0x9600a449U,0x15a2f5e5U,0x064120b6U,0x894e86dbU,0xee45ee73U,0xf4883d15U,0xe6af173eU,0x1a3e53c1U},{0x9600a449U,0x15a2f5e5U,0xe4049e96U,0x894e86dbU,0xee45ee73U,0xf4883d15U,0x08eb995eU,0x1a3e53c1U}},
  {{0xb0802a4eU,0x3e807b7aU,0x17262d2aU,0xff2bcd9eU,0xff7ec7f4U,0x6b3d2543U,0x43dc1ff1U,0x7c5a0714U},{0xb0802a4eU,0x3e807b7aU,0xf461b30aU,0xff2bcd9eU,0xff7ec7f4U,0x6b3d2543U,0x66a09a11U,0x7c5a0714U}},
  {{0x91be9305U,0x1ea58234U,0x7651cf2bU,0x87e29166U,0x67ffbff0U,0x6180569bU,0x4db5ea53U,0x176b3317U},{0x91be9305U,0x1ea58234U,0x9495710bU,0x87e29166U,0x67ffbff0U,0x6180569bU,0x2f724873U,0x176b3317U}},
  {{0x7f560c75U,0xe5d45cdfU,0x1ea2cf2bU,0x50ecb121U,0xfef5bfe0U,0xa457d54cU,0x7b537185U,0x2ed375e9U},{0x7f560c75U,0xe5d45cdfU,0xfcdf510bU,0x50ecb121U,0xfef5bfe0U,0xa457d54cU,0x9d16efa5U,0x2ed375e9U}}
};
```
## Appendix G. True Message Schedule against Independent Words (`ab_true_vs_iid.c`)
- For each family: `S_17` pair and `W_4^L..W_15^L` of its first core as arguments; mode 0: `W_0..W_3` uniform, `W_16..W_24` by the SHA-256 schedule; mode 1: `W_17..W_24` independent uniform; counts of the stage predicates `r = 17..25` (the `r = 17` predicate of this program, `a^R - a^L = 0x7e000fe0` and `e^R = e^L`, holds for every trial, so `r17 = N`; `r18..r21` are cumulative counts as in Appendix F; `r22..r25` are the Part B stages, reached about once per `2^17` Part A hits: counts in the output; the first run of the program stopped by its time limit during family 5, which was run alone afterwards). SHA-256 `8cdaf48a607a94825a87980d6c01480109317e60f0ccc6f99aab91576655a246`, `10,049` B; output (Table 9.1E is its summary):
- First the exhibited core (`1 x 10^10` trials per mode, `3` threads; the other rows `5 x 10^10`):
```
=== FAMILY G0 ===
MODE=0 (TRUE_SHA256_W0..3) N=10000M:
  r17=10000000000 r18=2441983 r19=152938 r20=9492 r21(PartA)=9492 (20.00678 b)
  r22(dT1_22==0)=0 (P(r22|A)=0.000000e+00 = 99.0000 b, avg_hw_xE21=0.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
MODE=1 (IID_W17..24) N=10000M:
  r17=10000000000 r18=2442455 r19=152682 r20=9600 r21(PartA)=9600 (19.99046 b)
  r22(dT1_22==0)=0 (P(r22|A)=0.000000e+00 = 99.0000 b, avg_hw_xE21=0.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
=== FAMILY C0 ===
MODE=0 (TRUE_SHA256_W0..3) N=50000M:
  r17=50000000000 r18=12223125 r19=763180 r20=47938 r21(PartA)=47938 (19.99233 b)
  r22(dT1_22==0)=0 (P(r22|A)=0.000000e+00 = 99.0000 b, avg_hw_xE21=0.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
MODE=1 (IID_W17..24) N=50000M:
  r17=50000000000 r18=12219223 r19=763272 r20=47765 r21(PartA)=47765 (19.99754 b)
  r22(dT1_22==0)=0 (P(r22|A)=0.000000e+00 = 99.0000 b, avg_hw_xE21=0.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
=== FAMILY C1 ===
MODE=0 (TRUE_SHA256_W0..3) N=50000M:
  r17=50000000000 r18=12217138 r19=762339 r20=47990 r21(PartA)=47990 (19.99076 b)
  r22(dT1_22==0)=0 (P(r22|A)=0.000000e+00 = 99.0000 b, avg_hw_xE21=0.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
MODE=1 (IID_W17..24) N=50000M:
  r17=50000000000 r18=12221317 r19=762472 r20=47699 r21(PartA)=47699 (19.99954 b)
  r22(dT1_22==0)=1 (P(r22|A)=2.096480e-05 = 15.5417 b, avg_hw_xE21=6.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
=== FAMILY C2 ===
MODE=0 (TRUE_SHA256_W0..3) N=50000M:
  r17=50000000000 r18=12203953 r19=762870 r20=47604 r21(PartA)=47604 (20.00241 b)
  r22(dT1_22==0)=0 (P(r22|A)=0.000000e+00 = 99.0000 b, avg_hw_xE21=0.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
MODE=1 (IID_W17..24) N=50000M:
  r17=50000000000 r18=12212325 r19=763490 r20=47717 r21(PartA)=47717 (19.99899 b)
  r22(dT1_22==0)=0 (P(r22|A)=0.000000e+00 = 99.0000 b, avg_hw_xE21=0.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
=== FAMILY C3 ===
MODE=0 (TRUE_SHA256_W0..3) N=50000M:
  r17=50000000000 r18=12207091 r19=762729 r20=47851 r21(PartA)=47851 (19.99495 b)
  r22(dT1_22==0)=0 (P(r22|A)=0.000000e+00 = 99.0000 b, avg_hw_xE21=0.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
MODE=1 (IID_W17..24) N=50000M:
  r17=50000000000 r18=12212480 r19=762671 r20=47594 r21(PartA)=47594 (20.00272 b)
  r22(dT1_22==0)=1 (P(r22|A)=2.101105e-05 = 15.5385 b, avg_hw_xE21=6.000)
  r23(dCh23==0)=1 (P(r23|r22)=1.000000 = -0.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
=== FAMILY C4 ===
=== FAMILY C4 ===
MODE=0 (TRUE_SHA256_W0..3) N=50000M:
  r17=50000000000 r18=12211517 r19=762982 r20=47713 r21(PartA)=47713 (19.99911 b)
  r22(dT1_22==0)=1 (P(r22|A)=2.095865e-05 = 15.5421 b, avg_hw_xE21=6.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
MODE=1 (IID_W17..24) N=50000M:
  r17=50000000000 r18=12209784 r19=763991 r20=47598 r21(PartA)=47598 (20.00260 b)
  r22(dT1_22==0)=0 (P(r22|A)=0.000000e+00 = 99.0000 b, avg_hw_xE21=0.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
```
```c
/*
 * test_w22_partB_coupling_1222.c
 * Zero-trust paired A/B verification of Consultant Crack #1 (W_22 coupling in Part B):
 * Takes S17_L[0..7], S17_R[0..7], W15, W14, W13, W12, W11, W10, W9, W8, W7, W6, W5, W4 (28 hex args).
 * Runs N_TRIALS = 200,000,000 unmodified FIPS-180-4 forward trajectories from S_17 with random W_0..3
 * (which makes W_16..W_21 uniformly random & independent via SHA-256 schedule expansion:
 *   W_16 = s1(W_14)+W_9+s0(W_1)+W_0, W_17 = s1(W_15)+W_10+s0(W_2)+W_1,
 *   W_18 = s1(W_16)+W_11+s0(W_3)+W_2, W_19 = s1(W_17)+W_12+s0(W_4)+W_3,
 *   W_20 = s1(W_18)+W_13+s0(W_5)+W_4, W_21 = s1(W_19)+W_14+s0(W_6)+W_5).
 * Wait: in S6_E / S6_G, W_0..W_3 are free 128-bit random words (from B_0 -> CV_1 -> connect_cv_to_s8 -> W_0..3)
 * and W_4, W_5 vary over F_4, F_5, while W_6..W_15 are fixed by the core!
 * So W_16..W_19 are 4 independent uniform 32-bit words (bijection with W_0..W_3!),
 * W_20 = s1(W_18) + C_20, W_21 = s1(W_19) + C_21,
 * W_22 = s1(W_20) + W_15 + s0(W_7) + W_6  (DETERMINISTICALLY linked to W_20!!),
 * W_23 = s1(W_21) + W_16 + s0(W_8) + W_7  (DETERMINISTICALLY linked to W_21 & W_16!!),
 * W_24 = s1(W_22) + W_17 + s0(W_9) + W_8  (DETERMINISTICALLY linked to W_22 & W_17!!).
 *
 * Notice what happens in S6_E / S6_G!
 * Because W_16..W_19 are 4 uniform 32-bit words (from W_0..W_3):
 *   - W_17..W_21 drive Part A (r = 17..21) -> wait: W_17, W_18, W_19, W_20, W_21 are 5 words driven by ONLY 4 free words W_0..W_3!!
 *   - WHOA!! Check BOTH:
 *     (A) Full TRUE SHA-256 schedule expansion from random W_0..W_3 (fixing W_4..W_15 from real core!)
 *         through r = 17..25!
 *     (B) Independent random W_17..W_24 (the i.i.d. model)!
 * For EVERY Part-A hit (r=17..21 passes: dA_21==0, dE_21==-DK, dA_18..20==0, dE_18..20==0):
 *   We measure:
 *     1) Exact Part A rate (TRUE schedule W_0..W_3 vs i.i.d. W_17..W_21)
 *     2) Exact r=22 survival (dA_22==0, dE_22==0, hw(xE_21)==6)
 *     3) Exact r=23 Ch survival (dT1_23 == 0, i.e., (E_22 & xE_21) == 0 on active bits, AND exact bit-by-bit balance of E_22 & xE_21!)
 *     4) Exact r=24 survival (dT1_24 == 0)
 *     5) Exact r=25 survival (dT1_25 == 0 -> full Part B!)
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>

static inline uint32_t rotr(uint32_t x, int n){ return (x>>n)|(x<<(32-n)); }
static inline uint32_t S0(uint32_t x){ return rotr(x,2)^rotr(x,13)^rotr(x,22); }
static inline uint32_t S1(uint32_t x){ return rotr(x,6)^rotr(x,11)^rotr(x,25); }
static inline uint32_t s0(uint32_t x){ return rotr(x,7)^rotr(x,18)^(x>>3); }
static inline uint32_t s1(uint32_t x){ return rotr(x,17)^rotr(x,19)^(x>>10); }
static inline uint32_t Ch(uint32_t e,uint32_t f,uint32_t g){ return (e&f)^((~e)&g); }
static inline uint32_t Maj(uint32_t a,uint32_t b,uint32_t c){ return (a&b)^(a&c)^(b&c); }

static const uint32_t K[26] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du
};

static inline uint64_t splitmix64(uint64_t *s){
    uint64_t z = (*s += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}

static inline void step1(uint32_t st[8], uint32_t w, int r){
    uint32_t t1 = st[7] + S1(st[4]) + Ch(st[4],st[5],st[6]) + K[r] + w;
    uint32_t t2 = S0(st[0]) + Maj(st[0],st[1],st[2]);
    st[7]=st[6]; st[6]=st[5]; st[5]=st[4]; st[4]=st[3]+t1;
    st[3]=st[2]; st[2]=st[1]; st[1]=st[0]; st[0]=t1+t2;
}

int main(int argc, char **argv){
    if (argc < 30) { fprintf(stderr, "Usage: %s S17L[8] S17R[8] WL[4..15] N_M\n", argv[0]); return 1; }
    uint32_t S17L[8], S17R[8], WL[16] = {0};
    for (int i = 0; i < 8; i++) S17L[i] = (uint32_t)strtoul(argv[1+i], NULL, 16);
    for (int i = 0; i < 8; i++) S17R[i] = (uint32_t)strtoul(argv[9+i], NULL, 16);
    for (int i = 4; i <= 15; i++) WL[i] = (uint32_t)strtoul(argv[17+(i-4)], NULL, 16);
    uint64_t N_TOT = (uint64_t)strtoull(argv[29], NULL, 10) * 1000000ULL;

    const uint32_t DK = 0x81fff020u;
    const uint32_t NDK = 0x7e000fe0u;

    /* Run 2 modes: mode=0 TRUE SHA-256 W_0..3 -> W_16..24; mode=1 IID W_17..24 */
    for (int mode = 0; mode < 2; mode++) {
        uint64_t cnt_r17=0, cnt_r18=0, cnt_r19=0, cnt_r20=0, cnt_r21=0;
        uint64_t cnt_r22_hw6=0, cnt_r23_ch=0, cnt_r24_ch=0, cnt_r25_ok=0;
        uint64_t e22_bit_ones[6] = {0};
        const int bits6[6] = {5, 6, 7, 8, 9, 10}; /* wait: check actual xE21 bits! */
        uint64_t xE21_pop_sum = 0, e22_and_xE21_zero = 0;

        #pragma omp parallel num_threads(8) reduction(+:cnt_r17,cnt_r18,cnt_r19,cnt_r20,cnt_r21,cnt_r22_hw6,cnt_r23_ch,cnt_r24_ch,cnt_r25_ok,xE21_pop_sum,e22_and_xE21_zero)
        {
            int tid = omp_get_thread_num();
            uint64_t rng = 0x123456789abcdef0ULL ^ ((uint64_t)(tid + 1) * 0x9e3779b97f4a7c15ULL) ^ ((uint64_t)mode << 60);
            uint64_t n_per = N_TOT / 8ULL;
            for (uint64_t it = 0; it < n_per; it++) {
                uint32_t w[26];
                if (mode == 0) {
                    uint64_t r0 = splitmix64(&rng);
                    uint64_t r1 = splitmix64(&rng);
                    w[0] = (uint32_t)r0; w[1] = (uint32_t)(r0 >> 32);
                    w[2] = (uint32_t)r1; w[3] = (uint32_t)(r1 >> 32);
                    for (int i = 4; i <= 15; i++) w[i] = WL[i];
                    for (int t = 16; t <= 24; t++)
                        w[t] = s1(w[t-2]) + w[t-7] + s0(w[t-15]) + w[t-16];
                } else {
                    uint64_t r0 = splitmix64(&rng), r1 = splitmix64(&rng), r2 = splitmix64(&rng), r3 = splitmix64(&rng);
                    w[17] = (uint32_t)r0; w[18] = (uint32_t)(r0 >> 32);
                    w[19] = (uint32_t)r1; w[20] = (uint32_t)(r1 >> 32);
                    w[21] = (uint32_t)r2; w[22] = (uint32_t)(r2 >> 32);
                    w[23] = (uint32_t)r3; w[24] = (uint32_t)(r3 >> 32);
                }
                uint32_t L[8], R[8];
                for (int i = 0; i < 8; i++) { L[i] = S17L[i]; R[i] = S17R[i]; }
                /* r = 17: dW17 = 0 -> expect dA18 = NDK, dE18 = 0 */
                step1(L, w[17], 17); step1(R, w[17], 17);
                if ((R[0] - L[0]) != NDK || R[4] != L[4]) continue;
                cnt_r17++;
                /* r = 18: dW18 = 0 -> expect dA19 = 0, dE19 = 0 */
                step1(L, w[18], 18); step1(R, w[18], 18);
                if (R[0] != L[0] || R[4] != L[4]) continue;
                cnt_r18++;
                /* r = 19 */
                step1(L, w[19], 19); step1(R, w[19], 19);
                if (R[0] != L[0] || R[4] != L[4]) continue;
                cnt_r19++;
                /* r = 20 */
                step1(L, w[20], 20); step1(R, w[20], 20);
                if (R[0] != L[0] || R[4] != L[4]) continue;
                cnt_r20++;
                /* r = 21: dA18 enters D21 -> dE21 = NDK, dA21 = 0 */
                step1(L, w[21], 21); step1(R, w[21], 21);
                if (R[0] != L[0] || (R[4] - L[4]) != NDK) continue;
                cnt_r21++;
                /* Part B check! r = 22: need dT1_22 = dS1(E21) + dCh(E21,E20,E19) == 0 */
                uint32_t xE21 = R[4] ^ L[4];
                int hw = __builtin_popcount(xE21);
                step1(L, w[22], 22); step1(R, w[22], 22);
                if (R[0] != L[0] || R[4] != L[4]) continue;
                /* Now L[4]==R[4]==E22, L[5]=E21_L, R[5]=E21_R! */
                cnt_r22_hw6++;
                xE21_pop_sum += (uint64_t)hw;
                /* r = 23: Ch(E22, E21, E20) needs dCh == 0 <=> (E22 & xE21) == 0 (since E20_L == E20_R!) */
                uint32_t dCh23 = Ch(R[4], R[5], R[6]) - Ch(L[4], L[5], L[6]);
                if (dCh23 == 0) {
                    e22_and_xE21_zero++;
                    step1(L, w[23], 23); step1(R, w[23], 23);
                    if (R[0] == L[0] && R[4] == L[4]) {
                        cnt_r23_ch++;
                        step1(L, w[24], 24); step1(R, w[24], 24);
                        if (R[0] == L[0] && R[4] == L[4]) {
                            cnt_r24_ch++;
                            /* r = 25 needs dW25 = -dH25 = -NDK = DK (already handled by F_25!) */
                            if ((R[7] - L[7]) == NDK) cnt_r25_ok++;
                        }
                    }
                }
            }
        }
        double pA = (double)cnt_r21 / (double)N_TOT;
        double bA = (cnt_r21 > 0) ? -log2(pA) : 99.0;
        double p22 = (cnt_r21 > 0) ? (double)cnt_r22_hw6 / (double)cnt_r21 : 0.0;
        double p23_given_22 = (cnt_r22_hw6 > 0) ? (double)cnt_r23_ch / (double)cnt_r22_hw6 : 0.0;
        double p24_given_23 = (cnt_r23_ch > 0) ? (double)cnt_r24_ch / (double)cnt_r23_ch : 0.0;
        printf("MODE=%d (%s) N=%lluM:\n", mode, mode==0?"TRUE_SHA256_W0..3":"IID_W17..24", (unsigned long long)(N_TOT/1000000ULL));
        printf("  r17=%llu r18=%llu r19=%llu r20=%llu r21(PartA)=%llu (%.5f b)\n",
            (unsigned long long)cnt_r17,(unsigned long long)cnt_r18,(unsigned long long)cnt_r19,
            (unsigned long long)cnt_r20,(unsigned long long)cnt_r21, bA);
        printf("  r22(dT1_22==0)=%llu (P(r22|A)=%.6e = %.4f b, avg_hw_xE21=%.3f)\n",
            (unsigned long long)cnt_r22_hw6, p22, p22>0?-log2(p22):99.0,
            cnt_r22_hw6?(double)xE21_pop_sum/cnt_r22_hw6:0.0);
        printf("  r23(dCh23==0)=%llu (P(r23|r22)=%.6f = %.4f b, theory for hw6=6.0000 b!)\n",
            (unsigned long long)cnt_r23_ch, p23_given_22, p23_given_22>0?-log2(p23_given_22):99.0);
        printf("  r24(dCh24==0)=%llu (P(r24|r23)=%.6f = %.4f b, theory for hw6=6.0000 b!) r25_dH=%llu\n",
            (unsigned long long)cnt_r24_ch, p24_given_23, p24_given_23>0?-log2(p24_given_23):99.0,
            (unsigned long long)cnt_r25_ok);
    }
    return 0;
}
```
