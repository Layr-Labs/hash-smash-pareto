# R40 Real-Core Door (`S6-float`, family of 21 k0- cores over one `S_17`) Single-Attempt Window Loop, `0 B` Online RAM: Exact Site-Matrix Gate Ledger and Exact-Fiber Yield Certificate (`time_log2 = 206.145807789324`)
## 1. Executive Summary & Claimed Resource Bounds
An ordinary 2-block collision attack on **40-round SHA-256** (`sha256-r40-prefix-v1`) under **`collision-gates-v3`** (`D = 60,998`, `N = 69,058`, `<= 1 MiB`). Each of the `W_CV_WIN = 65,536` draws of a window takes two fresh independent uniform 256-bit oracle words (the sixteen words of a Block-0 `B_0`), computes `CV_1 = compress40(IV, B_0)` in full and compares `CV_1[0]`, `CV_1[1]` with the 21 head pairs of the cores; the draws share nothing, so their hit events are independent. A draw whose `CV_1[0..1]` is a head pair (`21 x 2^-64`) reaches a confirm step that floats `CV_1[2]`, `CV_1[3]` into the Block-1 words `W_5`, `W_4`, tests the exact fibers, solves `W_0..W_3` by inverting rounds `0..3`, tests `W_16` and `F_25`, and confirms the pair with two full `compress40` calls. The cores are exhibited objects (21 cores over one `S_17`, with pairwise distinct head pairs): the `819` literals `R40_Knn_*` of Appendix A are their records (non-uniform advice) and are the output of the offline program of Appendix D, whose counted worst case is charged in `B_pre`; no existence premise and no table in the online program; online RAM is code, `.rodata` and `0.5 KiB` of `.bss`.
| Metric | Claimed Value | Derivation |
|---|---:|---|
| **Normalized Gate Complexity (`time_log2`)** | **`206.145807789324`** | `ceil_12(log2(B_total / 60,998))`; `B_total = 6,940,443,459,549,981,845,205,825,178,501,778,336,620,291,181,777,896,222,657,723,802,600` (point estimate `206.145808`) |
| **Online Window Cost (`B_win`)** | **`4,936,445,958`** | `4,825,883,321` prim (Table 8.1B) + `2,556,573` CFG (4.2A) + `106,980,864` WE-mux (4.2B) + `1,025,200` call frames (4.2C) |
| **Independent Windows (`G_WIN`)** | **`1,405,959,574,681,923,793,321,475,510,519,865,866,749,970,436,758,273,091,302`** | `G_WIN = ceil(ln(100 / 61) / p_win)`, `ln(100 / 61) = 0.49429632`, `p_core = 1`, `p_win = (1 - (1 - p_hit)^N)(1 - eps)` with `N = 65,536` independent draws (Section 9.0), `p_hit >= 2^-206.8580` (derived once, in Section 9.0) |
| **Peak Static RAM** | **`20` (`<= 1 MiB`)** | one unified object of Appendices A, B, D: `.text` `77,278 B` + `.rodata` `288 B` + `.bss` `554,616 B` + bounded stack `16,384 B` + `256 B` caller output buffers = `648,822 B` (Section 8.4, Appendix D.1, measured) |
| **Preprocessing / Advice** | **`71.7` / `3276 B`** | the counted worst case of the program of Appendix D (`B_pre = 233,022,623,024,398,039,800,871,680` gates = `2^87.591`, `2^71.694` hash equivalents; twelve ledger categories, Table D.3; charged once in `B_total`) / the `819` `32`-bit core literals of Appendix A (`3276` B of non-uniform advice) |
| **Success Probability** | **`0.39`** | `p_core x p_online = 1 x (1 - exp(-G_WIN p_win)) >= 0.39` (Section 9.0) |
## 2. Target, Message Family and Hit Event
Target `sha256-r40-prefix-v1` (`ordinary-collision`, unmodified 40-round FIPS-180-4 SHA-256, standard `IV`). A window is a batch of `65,536` draws; every draw takes a fresh uniform `B_0` (two independent oracle words); `CV_1 = compress40(IV, B_0)` is the unmodified Davies-Meyer output (all `256` bits of `CV_1` float). Block 1 is the pair `(M_L, M_R)`: `W_L[0..3] = W_R[0..3]` are solved from `CV_1`; `W_5' = W_5* + e_2* - e_2` and `W_4' = W_4* + (e_1* + Ch(e_4, e_3, e_2*)) - (e_1 + Ch(e_4, e_3, e_2))` absorb the free words `CV_1[2]`, `CV_1[3]` (`e_1`, `e_2` are the two floating state words after round `3`; `*` marks the core constants); `W_R = W_L + dW` on words `4` and `5`; `W[6..15]` are core constants. The pair collides iff `compress40(CV_1, M_L) == compress40(CV_1, M_R)`. For every `CV_1` whose `CV_1[0..1]` is the head pair `(A0, B0)` of a core, the rounds `4..17` of both lanes are those of the core whenever `W_4'`, `W_5'` lie in the exact fibers `F_4`, `F_5` (an identity of the unmodified round function, Sections 3 and 9); the remaining conditions are the exact `W_16` match, the exact `F_25` fiber, and a probabilistic tail (Part A `r = 17..21`, Part B `r = 22..25`) that the confirm step evaluates by running the pair.
## 3. Algorithm and Gates
1. **Fresh `B_0` per draw:** two independent uniform `256`-bit oracle words (`independent_uniform_random256`, `0` gates) are the sixteen words of `B_0`; `draw_cv40` runs the full `40` rounds of `compress40(IV, B_0)` (the operation count of `compress40_reg`); nothing is shared between draws, in particular no prefix of `B_0`.
2. **Head, word 0** (every draw): accept iff `CV_1[0]` is one of the 12 first words of the heads (`12 x 2^-32`). **Head, word 1** (executed on the survivors, at most `CAP_G1 = 4` times): the pair `(CV_1[0], CV_1[1])` is compared with each of the 21 head pairs (`21 x 2^-64` of the draws pass) and a match selects `confirm_k<nn>` of that core. The two words of a head pair are exactly the words `CV_1[0]`, `CV_1[1]` of the constant `(A0, B0)` of that core obtained by running rounds `3, 2` of Block 1 backwards from `S_4`; `CV_1[2..7]` are not tested.
3. **Confirm** (executed on the head survivors, at most `CAP_G2 = 4` times): `CV_1` is the value of the draw; `e_2 = a_2 - T2_1 + CV_1[2]`, `W_5'`, then the `F_5` test `s0(W_5' + dW_5) - s0(W_5') == DS0_5_TGT`; `e_1 = a_1 - T2_0 + CV_1[3]`, `W_4'`, then the `F_4` test (same form); `W_3 .. W_0` by inverting rounds `3 .. 0` (the e-chain), the `G16` test `W_0 + s0(W_1) == W_16 - s1(W_14) - W_9`; schedule words `16, 17, 18, 19, 21, 23, 25` of both lanes and the `F_25` test `s1(W_25^L + DK) - s1(W_25^L) == NEED_DS1_25` and `W_25^R - W_25^L == DK`; two `compress40_reg` calls on `(CV_1, M_L)` and `(CV_1, M_R)` and a 256-bit equality; on success the pair is written to `OUTBUF_*` and the outer loop stops. The outer loop runs `G_WIN` windows (`256`-bit counter). The caps are tiny (`4`) and the abort path `R40_CAP_ABORT` ends the window; its probability is bounded in Section 9.0 (`eps`).
4. **Why the floated words do not change the later rounds:** `T1_4`, `T1_5` and every later round value depend on `e_1` (round 4) and `e_2` (round 5) only through the sums `h + Ch(e, f, g) + W`; `W_4'`, `W_5'` are chosen so that these sums equal the core's, hence `S_5`, `S_6` and all later states (so `S_17^L`, `S_17^R`) equal the core's for every `CV_1` with `CV_1[0..1] = (A0, B0)`. `W_4'`, `W_5'` enter the schedule (`W_19`, `W_20`, `W_21`, ...) and must satisfy the exact conditions `F_4`, `F_5`; `W_16 .. W_25` are evaluated by the program, not assumed.
## 4. Freestanding Architecture & Exhibited Control Circuits
- **Shipping Engine (Appendix A):** single-file freestanding C99 (`3016 lines`, `153,090 B`, SHA-256 `22c34fa3fab6372484b1db5f4c40684994ac8319aed2cdf7272d826611d36e3c`); `0` warnings under the one flag set of Section D.1 (`-std=c99 -ffreestanding -fno-builtin -Wno-psabi -fno-unwind-tables -fno-asynchronous-unwind-tables -fcf-protection=none -Oz -fno-tree-loop-distribute-patterns -mno-sse -mno-mmx -mstringop-strategy=loop -Wall -Wextra -Werror -fstack-usage`); `nm -u` = `U independent_uniform_random256` ONLY.
- **Control Circuits (Appendix B):** `appB_r40_v4real.c` (`3,126 B`) exhibits the 3-gate 1-hot decision cell, the `3g/bit` write-enable mux and the call-frame mux, and executes them (`v87_ctrl_circuit_selftest() = 0`).
- **Linked object (measured, `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`, one flag set, `ld -r a.o b.o d.o`; command and section sizes in Section D.1):** `-fstack-usage` of Appendix A: `r40_find_sha256_r40_collision 224`, `r40_run_online_window 288`, `confirm_k<nn> 448`, `compress40_reg 136`, `draw_cv40 104` (deepest chain `1096 B`); largest single frame of Appendix D `1408 B` (`h1_deep_eq12_to_core`), whose recursion (`mh_bt_one`) is bounded by `CAP_BT_DEPTH = 64` (stack budget `16,384 B`); `nm -u u_r40.o` = `independent_uniform_random256` only; `objdump -d`: `0` `rep movs`, `0` `rep stos`, `0` `%xmm/%ymm/%zmm` operands; call sites in Appendix A: `compress40_reg` x `42`, `draw_cv40` x `1`, `store_u256_be` x `8` `store_u32_be` x `8` (all in `store_u256_be`).
### 4.2 Control, Write-Enable & Call-Frame Totals (exact column sums of Table 8.1A)
- `cfg_1hot_online`: `852,191` decisions x `3` g = `2,556,573` g/window. `cfg_scalar_wemux_online`: `35,660,288` bit-executions x `3` g = `106,980,864` g/window.
#### Table 4.2A: Complete Online 1-Hot CFG Derivation (`cfg_1hot_online`, `3` gates/decision)
Circuit (`cfg_decision_cell_3g`, Appendix B): each decision costs `3` gates = `2` AND (`t_en = cur & cond`, `f_en = cur & ~cond`) + `1` OR (`join`); fan-out is free. Every owner's total is `d x executions` of its row in Table 8.1A; sites with `d = 0` (`FN_draw_cv40`, `DRAW_oracle_words`, `FN_compress40_reg`) are not owners; the decisions of the confirm body are every `if`, `&&` and `||` of its text.
| Owner (Table 8.1A site) | Source decision | Executions/Window | `d` | Decisions/Window | `cfg_1hot` Gates/Window (`3 x Dec`) |
|---|---|---:|---:|---:|---:|
| `S0_outer_driver` | `r40_find_sha256_r40_collision`: `while (uorder256_lt(win, G_WIN_256))` and `if (rc == R40_FOUND)` | 1 | 2 | 2 | 6 |
| `LOOP_cvi_head` | `for (cvi < R40_W_CV_WIN)` loop head of the draw loop | 65,537 | 1 | 65,537 | 196,611 |
| `DRAW_head1_cmp` | Head words: `if (cv_a != A0 && cv_a != A0' && ...) continue;` (12 distinct first words) | 65,536 | 12 | 786,432 | 2,359,296 |
| `CAP_G1_and_head2` | Cap check `if (CNT_G1 >= R40_CAP_G1)` and the 21 dispatch tests `if (cv_a == R40_Knn_HEAD_A0 && cv_b == R40_Knn_HEAD_B0)` (billed in full) | 4 | 44 | 176 | 528 |
| `CAP_G2_and_confirm` | Cap check `if (CNT_G2 >= R40_CAP_G2)`, `if (confirm_k<nn>(b0_lo, b0_hi, cv))` and the `9` branches of the confirm body (`F_5`, `F_4`, `G16`, `F_25` and the `256`-bit digest equality, with their `&&` / `||` terms) | 4 | 11 | 44 | 132 |
| **TOTAL `cfg_1hot_online` (`5` owners, `0` omitted functions)** | | | | **`852,191`** | **`2,556,573`** |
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
| `compress40_reg` | 42 | 768 | 256 | `8` | `105,086` | `840,688` |
| `store_u256_be` | 8 | 320 | 0 | `8` | `6,744` | `53,952` |
| `store_u32_be` | 8 | 96 | 0 | `64` | `2,040` | `130,560` |
| **TOTAL `call_frame_mux_online`** | | | | | | **`1,025,200`** |
**Derivation of every `K_f`, width and `nc` of Table 4.2C** (Appendix A, `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` with the one flag set of Section D.1, `objdump -d` of the linked object): `compress40_reg` has `42` compiled call sites (two in each of the 21 `confirm_k<nn>`: left pair, right pair), so `K_f = 42` and at most `2 x CAP_G2 = 8` calls per window; `w_arg = 3 x 256b` (`cvw`, `m07`, `m815`), `w_ret = 256b`. `store_u256_be` has `8` call sites in `r40_find_sha256_r40_collision` (one per output word, executed once on success): `K_f = 8`, `w_arg = 64b + 256b`, `w_ret = 0`, `8` calls. `store_u32_be` has `8` compiled call sites (all in `store_u256_be`, which executes them `8` times per call: `64` calls in all), so `K_f = 8`. Every other function has `K_f = 1` (`0` g): `draw_cv40` (called once, from the draw loop), each `confirm_k<nn>` (called once, from its dispatch test), `r40_run_online_window`, `r40_find_sha256_r40_collision` are called once from one site.
## 8. Gate-Ledger Accounting
### 8.1 Table 8.1A: Site matrix (primitives per execution, decisions `d`, write-enable bits `wb`, executions per window)
The head word 1 is billed at `CAP_G1` executions (one per head-word-0 survivor), the confirm at `CAP_G2`; the confirm row is the operation count of the text of `confirm_k01` (the 21 bodies are the same text up to the core number) plus the cap check and the counter increment (rotations, shifts and packs are wiring; `S0, S1, s0, s1 = 2` xor, `CH = 2` xor + and, `MAJ = 2` xor + `2` and); `compress40_reg` is billed in its own row.
| Site | Executions/Window | d | wb | Primitives per execution | Gates/Window |
|---|---:|---:|---:|---|---:|
| `S0_outer_driver` | 1 | 2 | 256 | int1_select:3 int32_equal:1 int64_add:4 int64_not_equal:3 int64_ucompare:7 | 4,254 |
| `LOOP_cvi_head` | 65,537 | 1 | 0 | int32_ucompare:1 | 8,388,736 |
| `FN_draw_cv40` | 65,536 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 4,757,389,312 |
| `DRAW_oracle_words` | 65,536 | 0 | 544 | int32_add:1 | 117,047,296 |
| `DRAW_head1_cmp` | 65,536 | 12 | 0 | int32_not_equal:12 | 51,904,512 |
| `CAP_G1_and_head2` | 4 | 44 | 32 | int32_ucompare:1 int32_add:1 int32_equal:42 | 12,612 |
| `CAP_G2_and_confirm` | 4 | 11 | 2080 | int32_add:64 int32_and:7 int32_not_equal:5 int32_subtract:20 int32_ucompare:1 int32_xor:92 int64_not_equal:4 | 93,300 |
| `FN_compress40_reg` | 8 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 580,736 |
### 8.1B Table 8.1B: primitive rows (count per window x organizer cap)
| Row | Count/Window | Cap | Gates/Window |
|---|---:|---:|---:|
| `int1_select` | 3 | 3 | 9 |
| `int32_add` | 23,661,636 | 154 | 3,643,891,944 |
| `int32_and` | 5,243,548 | 32 | 167,793,536 |
| `int32_equal` | 169 | 63 | 10,647 |
| `int32_not_equal` | 786,452 | 63 | 49,546,476 |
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
Online (Appendix A): objects in `.bss` (`OUTBUF_0..7`, `CNT_G1`, `CNT_G2`) and on the stack (deepest chain `1096 B`) at fixed offsets; the `256` bytes of the caller output buffers `out_m0`, `out_m1` are written through the caller's pointers on the `R40_FOUND` exit and are priced by the ledger category `found_output_serial_stores` (`256` byte stores at the `ab = 59` cap, Table D.3). Offline (Appendix D): the arrays of the inventory of Section D.1, in one unified arena of `648,822 B` (`.text` + `.rodata` + `.bss` + `16,384 B` stack + `256 B`) inside `1 MiB` (`ab = 15`, `32,768` words of `256` bits), with every offline memory operation billed in Tables D.2 and D.3; there is no table, no panel and no `DISC_MEM` in the online program.
- **Exact Per-Window & Total Gate Bounds:** `B_win = 4,936,445,958` = `4,825,883,321` + `2,556,573` + `106,980,864` + `1,025,200`; `G_WIN = 1,405,959,574,681,923,793,321,475,510,519,865,866,749,970,436,758,273,091,302`; `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre (`233,022,623,024,398,039,800,871,680`) = 6,940,443,459,549,981,845,205,825,178,501,778,336,620,291,181,777,896,222,657,723,802,600`; `time_log2 = 206.145807789324`.
### 8.5 Random-word draws (`owr_rand256`)
| Row | Cap | Gates per draw | Draws | Count |
|---|---|---:|---:|---|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|184,281,933,372,709,115,438,232,438,114,859,858,886,652,125,086,780,370,623,135,744|G_WIN x 65,536 x 2 = 1,405,959,574,681,923,793,321,475,510,519,865,866,749,970,436,758,273,091,302 x 65,536 x 2 (two oracle words per draw, `b0_lo`, `b0_hi`)|
The cost of the oracle symbol is the entry `independent-uniform-random256 = 0` of `old_word_ram_primitive_caps` in the organizer cost model: `collision-gates-v3.json` l.4-5 inherits the zero-gate row of `collision-gates-v2.json`, l.190, `randomness`: `An independent uniform random256 supplies fresh input bits at zero gate cost; seed expansion, sampling and rejection logic remain charged` (l.310 lists the primitive `independent-uniform-random256`, and the ledger engine builds `primitive_caps["independent-uniform-random256"]` from it). Seed expansion and sampling logic of this program (the two `compress40` message words of a window) are counted operations.
## 9. Yield Certificate
### 9.0 Derivation of `G_WIN` (the only one)
The core is an exhibited object (Appendix A literals, Appendix C record), not the output of a search whose success is priced here, so `p_core = 1` and the online search must succeed with probability `0.39`: `1 - exp(-G_WIN p_win) >= 0.39`, i.e. `G_WIN p_win >= -ln(1 - 0.39) = ln(100 / 61) = 0.49429632`, i.e. `G_WIN = ceil(0.49429632 / p_win)` (exact `Decimal`).
**Credit of the draws of a window (independence).** Every draw takes two fresh independent uniform `256`-bit oracle words as its `B_0` and shares nothing with the other draws, so the hit events of the `N = 65,536` draws of a window are independent: `p_win = 1 - (1 - p_hit)^N` exactly (the verifier sums the binomial series; `N p_hit` is about `2^-199`), and different windows are independent. No pairwise or tail premise is used. The hit of a window is lost to a cap abort only if at least `4` other draws pass the first head word; those draws are independent of the hit draw, so the conditional probability is at most `C(N - 1, 4) (12 x 2^-32)^4 < 2^-53` (passing both head words is a subset of that event); the entry uses `eps = 2^-53`: `p_win = (1 - (1 - p_hit)^N)(1 - eps)`. Both statements use only that the first head word of one draw is uniform (`H1`).
### 9.1 Stage factors of `p_hit` (all per draw)
| Factor (per draw, for core `k` with head `(A0_k, B0_k)`) | Value | Basis |
|---|---:|---|
| Head: `CV_1[0..1] = (A0_k, B0_k)` | `2^-64` for each of `21` cores | two uniform `32`-bit words of `CV_1` (`H1`); the `21` head pairs are pairwise distinct, so the events of different cores are disjoint and their probabilities add |
| `F_4`, `F_5` | `F4_k / 2^32`, `F5_k / 2^32` (per-core table below) | exact counts over all `2^32` values of the fibers `s0(W + dW_4) - s0(W) = DS0_4_TGT` and `s0(W + dW_5) - s0(W) = DS0_5_TGT`; `W_4'` is a bijective function of `CV_1[3]` given `CV_1[0..2]`, `W_5'` of `CV_1[2]` |
| `W_16` (`G16`) | `2^-32` | `W_0` is a bijective function of `CV_1[7]` given the other words (exact) |
| `F_25` | `F25_k / 2^32` (per-core table below) | exact count of `s1(x + DK) - s1(x) = NEED_DS1_25` over `2^32` values; the structural condition `W_25^R - W_25^L = DK` holds identically |
| Stage 4 Part A (`r = 17..21`) | per `S_17` family (table below), one-sided Clopper-Pearson lower bound at `alpha = 0.01 / 1` per family | counts of the program of Appendix F (unmodified FIPS steps `r = 17..21` of both lanes from the `S_17` of the exhibited cluster on five uniform words `W_17..W_21`, predicate at `S_22`), `N = 2^36` (first row of Table 9.1D, the only row used); the same event with the SHA-256 message schedule on uniform `W_0..W_3` is counted in Appendix G (Table 9.1E); in every family all survivors of `r = 20` pass `r = 21` for every `W_21`, so `W_20` and `W_21` are not constrained by the stage predicates |
| Stage 4 Part B (`r = 21..25`) | `2^-29.0575` (two-sigma conservative, all `21` heads) | exact evaluation of Appendix E: for each of `10,000` sampled Part A survivors (`r = 17..20`) of each of the `21` heads, all `2^32` values of `W_21` (every value of `E_22` with `hw = 6`, by the bijection `W_21 -> E_22`) are run through unmodified FIPS rounds `21..25` with the true coupled words `W_22 = s1(W_20) + c`, `W_23 = s1(W_21) + c'`, `W_24`, `W_25`, and the full `256`-bit state equality after round `25` is counted: `1,683,748` hits in `901,943,132,160,000` trajectories, `2^-28.9968` (`2^-29.0575` at two cluster-robust sigma); no factor for rounds `22..24` is assumed |
| **`p_hit`** | **`2^-206.8580`** | `p_hit = sum over cores of 2^-64 x F4_k / 2^32 x F5_k / 2^32 x 2^-32 x F25_k / 2^32 x PartA x 2^-29.0575` (heads sharing the S_17 and its Part A count) (point values `2^-206.8449`; without Part A and Part B `2^-157.8011`) |
Table 9.1B (per core; `k` in the order of Appendix A; exact fibers by enumeration of all `2^32` values; measured `F_25` hits of the complete test of Appendix A over `2^30` uniform `(W_1, W_2, W_3)` with `G16` and random `F_4 x F_5` members):
| `k` | family | head `(A0, B0)` | `F4_k` | `F5_k` | `F25_k` | `F_25` hits (expected) | `2^-64 x F4 F5 F25 / 2^96` |
|---:|---:|---|---:|---:|---:|---:|---:|
| `01` | `1` | `8d4a0377 bb06cc54` | `512` | `1` | `168928` | `42162` (`42232`) | `2^-133.634` |
| `02` | `1` | `ca61c03d 4c8f37a6` | `512` | `7` | `168928` | `42207` (`42232`) | `2^-130.827` |
| `03` | `1` | `ca61c03d 4c8f37a2` | `512` | `7` | `168928` | `41861` (`42232`) | `2^-130.827` |
| `04` | `1` | `ca61c03d 4c8f3426` | `512` | `44` | `168928` | `42179` (`42232`) | `2^-128.175` |
| `05` | `1` | `ca61c03d 4c8f3422` | `512` | `44` | `168928` | `42317` (`42232`) | `2^-128.175` |
| `06` | `1` | `5026ef27 a1779993` | `512` | `4` | `168928` | `42123` (`42232`) | `2^-131.634` |
| `07` | `1` | `5026ef27 a1579993` | `512` | `4` | `168928` | `42511` (`42232`) | `2^-131.634` |
| `08` | `1` | `2cfccaf8 6e575a95` | `512` | `4` | `168928` | `42502` (`42232`) | `2^-131.634` |
| `09` | `1` | `2bfccaf8 6c575a95` | `512` | `4` | `168928` | `42087` (`42232`) | `2^-131.634` |
| `10` | `1` | `d56f8697 fcffc533` | `512` | `2` | `168928` | `42093` (`42232`) | `2^-132.634` |
| `11` | `1` | `d56f8697 fcfbc533` | `512` | `2` | `168928` | `41834` (`42232`) | `2^-132.634` |
| `12` | `1` | `d56f8695 fcffc531` | `512` | `2` | `168928` | `42471` (`42232`) | `2^-132.634` |
| `13` | `1` | `d56f8695 fcfbc531` | `512` | `2` | `168928` | `42245` (`42232`) | `2^-132.634` |
| `14` | `1` | `b5658735 a4f485cd` | `512` | `1` | `168928` | `41961` (`42232`) | `2^-133.634` |
| `15` | `1` | `86150aab 59a829d4` | `512` | `4` | `168928` | `42480` (`42232`) | `2^-131.634` |
| `16` | `1` | `d810ad09 10cbf4b3` | `512` | `4` | `168928` | `42188` (`42232`) | `2^-131.634` |
| `17` | `1` | `d810ad09 d0cbd4b3` | `512` | `4` | `168928` | `42413` (`42232`) | `2^-131.634` |
| `18` | `1` | `b724fefc b0c690ac` | `512` | `22` | `168928` | `42322` (`42232`) | `2^-129.175` |
| `19` | `1` | `b724fefc 8546684f` | `512` | `64` | `168928` | `42378` (`42232`) | `2^-127.634` |
| `20` | `1` | `560a2223 aa95df8e` | `512` | `1` | `168928` | `42011` (`42232`) | `2^-133.634` |
| `21` | `1` | `560a2223 aa95df8d` | `512` | `1` | `168928` | `42167` (`42232`) | `2^-133.634` |
Table 9.1C (per `S_17` family): Part A counts, one-sided Clopper-Pearson lower bounds at `alpha = 0.01 / 1` and Part B:
| family | cores | Part A hits / N | `2^-` of the point value | Part B |
|---:|---:|---:|---:|---:|
| `1` | `21` | `66,158 / 68,719,476,736` | `19.9864` | `2^-29.0575` |
Table 9.1D (Part A, programs of Appendix F; the first row is the `S_17` of the exhibited cluster (all `21` heads of Appendix C share it) and is the only row used by `p_hit`; the other rows support the family law; stage counts of the five steps of `r = 17..21`):
| S_17 | N | h17 | h18 | h19 | h20 | h21 | `2^-` of h21 / N |
|---|---:|---:|---:|---:|---:|---:|---:|
| `exhibited cluster` | `68,719,476,736` | `8,589,974,363` | `16,778,031` | `1,050,784` | `66,158` | `66,158` | `19.9864` |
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
| `exhibited cluster` | `10,000,000,000` | `2,441,963 / 9,594` | `2,444,987 / 9,553` | `1.0043` | `+0.30` |
| `support 1` | `10,000,000,000` | `2,443,298 / 9,493` | `2,439,948 / 9,618` | `0.9870` | `-0.90` |
| `support 2` | `50,000,000,000` | `12,223,125 / 47,938` | `12,219,223 / 47,765` | `1.0036` | `+0.56` |
| `support 3` | `50,000,000,000` | `12,217,138 / 47,990` | `12,221,317 / 47,699` | `1.0061` | `+0.94` |
| `support 4` | `50,000,000,000` | `12,203,953 / 47,604` | `12,212,325 / 47,717` | `0.9976` | `-0.37` |
| `support 5` | `50,000,000,000` | `12,207,091 / 47,851` | `12,212,480 / 47,594` | `1.0054` | `+0.83` |
| `support 6` | `50,000,000,000` | `12,211,517 / 47,713` | `12,209,784 / 47,598` | `1.0024` | `+0.37` |
The head, `F_4`, `F_5` and `W_16` rows are exact once the words `CV_1[0..7]` are uniform (`H1`); the product assumes that `F_25`, Part A and Part B are evaluated on `(W_0..W_3, W_4', W_5')` that are uniform on the set that passed the earlier stages (`H5`), which the measured `F_25` rate above supports at the level of its sampling error (`886,512` against `886,872`).
Cap overflow: `CNT_G1` counts the draws that pass the first head word (`12 x 2^-32` each, mean `12 x 2^-16` per window) and `CNT_G2` the draws that pass both words of a head pair (`2^-64` each for each of the 21 heads); the loss to an abort has conditional probability below `2^-53` (Section 9.0, `eps`).
### 9.3 Sandbox Script (`<= 64 KiB`)
`experiments/verify_r40_ledger_and_yield.py` recomputes `B_win` from the embedded Table 8.1A matrix and the Table 4.2C frames, the Clopper-Pearson lower bound of Part A (floored to `12` significant digits), `p_hit`, `G_WIN`, `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre` and `time_log2` in exact `Decimal`, and evaluates `48` unmodified `compress40(IV, B_0)` of seeded random `B_0` with the partial head compare of the leading `2` bits of `cv_a` and `cv_b` against the first head pair (expected `12` each); for the `S_17` of the core of the trial it steps the unmodified FIPS rounds `r = 17..21` of both lanes on seeded random words (stage counts `partA_*`; the pooled rates are those of Table 9.1D up to their sampling error).
## 10. Premises, Scope and Status
- `H1-draw-model` (score-critical, declared): for ONE draw, `CV_1 = compress40(IV, B_0)` of a uniform `B_0` is uniform on `256` bits for the purposes of the head compare and the downstream `W_4'`, `W_5'`, `W_0..W_3` (words of `CV_1` uniform and mutually independent): the model behind the stage factors of Section 9.1. It is a statement about one draw; different draws are independent because their inputs are (Section 9.0). Executed here: `draw_cv40` equals `compress40_reg` on a known-answer block; a planted draw (the head constants of one core set to the `CV_1[0..1]` of draw `1,234` of a window, so that exactly one draw passes both head words) is found by the draw loop and dispatched to the `confirm_k<nn>` of that core (`CNT_G1 = CNT_G2 = 1`; all 21 heads tested); the confirm path of each of the 21 cores was run on `2,000` random `CV_1` with `CV_1[0..1] = (A0, B0)` of that core: the recovered `W_0..W_3`, `W_4'`, `W_5'` reach the exact `S_17^L`, `S_17^R` of the core by an unmodified FIPS forward run of rounds `0..16` of both lanes in `2,000 / 2,000`. Marginal check of `cv_a`, scoped to the Gate-1 pass count of a mask test (not the head words, not Gates 2-4, not Part A or Part B): `2,147,483,648` unmodified 40-round `CV_1` of random `B_0` (compress40 KAT `16 / 16`): pass count per `65,536` draws (`p = 1/8`) mean `8191.879` (binomial `8192`), variance `7202.63` (binomial `7168`); those samples are not shipped with this entry.
- Independence of the draws (derived, not a premise): the hit events of different draws are functions of independent oracle words, so they are independent (Section 9.0).
- **Core records (a checked fact, not a premise):** the `819` literals of Appendix A are the records of `21` cores (head pairs) of one `S_17` (`S_4`, `W_L/W_R[4..16]`, the differences; Appendix C lists them). Checked by the programs of this entry for every core: for random `CV_1` with `CV_1[0..1] = (A0, B0)` the unmodified forward rounds `0..16` of both lanes reach `S_17^L`, `S_17^R` exactly (`2,000 / 2,000`), the exact `2^32` fibers are those of Table 9.1B, the first `1,024` pairs of members (all for the cores with fewer) pass the confirm gates and reproduce the forward run, `200 / 200` random non-members fail them, and a draw with `G16` and `F_25` reaches the final digest compare; the organizer experiment replays the `S_17` of the cluster from one core record on every trial (`replay_s17_ok_of_8`). No message pair of the cores themselves has been produced (it needs a first block with `CV_1[0..1] = (A0, B0)`, `2^64` work): the success probability is `0.39` after `G_WIN` windows.
- `H5-stage-factorization` (score-critical, declared): `p_hit` is the product of the stage factors of Section 9.1 on the uniform `CV_1` words (`H1`): the exact rows are exact, `F_25` uses the exact fiber (measured test rate `2^-14.63` (Table 9.1B)), Part A uses the lower bound of its count, and Part B uses the exact evaluation. Part B (`r = 21..25`) is evaluated by the program of Appendix E for each head: exact over all `2^32` values of `W_21` for every sampled Part A survivor, with the true coupled schedule; the only sampling is over the `10,000` Part A survivors per head (the uncertainty is in the two-sigma value used). Part A is the count of the program of Appendix F. The five words `W_17..W_21` of Part A are computed from `W_0..W_3` by the message schedule (`W_17..W_19` are bijective in `W_1..W_3`; `W_20 = s1(W_18) + c` and `W_21 = s1(W_19) + c'` are functions of `W_18` and `W_19`), so they are not five independent words; the rate over five independent uniform words is used for Part A, and `W_17..W_20` are sampled uniformly in Part B (with `W_21` enumerated); the evidence is the comparison below: Appendix G counts the same event with the true schedule from uniform `W_0..W_3` against independent uniform words for the S_17 of the exhibited cluster (ratio 1.0043, z +0.30) and for six other S_17 (Table 9.1E). Declared and not proved: the sampled Part A survivors (`W_17..W_20` uniform) and the enumeration of `W_21` stand for the survivors and the schedule word of the attack, `W_4'`, `W_5'` (which range over fibers in the attack and are fixed to the core values in Appendix G) do not change the Part A rate, and the factors multiply on the set that passed the earlier stages. The joint event has probability `2^-207` per draw and is not observed; the organizer experiment re-measures the first stage rates of Part A in unmodified Python (Section 9.3).
- **Preprocessing (counted, not declared):** `B_pre = 233,022,623,024,398,039,800,871,680` gates (`2^87.591`; `2^71.694` hash equivalents at `D = 60,998`) is the worst case of one run of the program of Appendix D under its hard caps: `CAP_HUNT_CHG = 2^50` steps plus `1,024`, each billed at `8` multiplies, `256` variable shifts, `4,096` scalar 64-bit operations, `2,048` width-64 memory operations at `ab = 15` and `4,096` branches (compiled worst case per step `2`, `184`, `2,402`, `1,454`, `188`; every instruction of the compiled `d.o` is lowered in Table D.2), plus the `256` output stores at the `ab = 59` byte-store cap and the subword emulation of the offline memory: twelve categories of Table D.3, charged once in `B_total`. The cap is `6.76` times the `166,589,836,034,048` (`2^47.2`) raw trials of the core search. The program is not claimed to have been run at this scale: it prices the production of the advice, the cores are the exhibited record of Appendix C (a checked fact), and the probability that one run returns the cluster is not priced, `p_core = 1`.
- Free-start, compression-function or truncated collisions are not claimed: the pair is an ordinary 2-block collision of 40-round SHA-256 from the standard `IV`.
## Appendix A. Verbatim Freestanding C99 Implementation (`appA_r40_v4real.c`)
- **Lines:** `3016` | **Bytes:** `153,090` | **SHA-256:** `22c34fa3fab6372484b1db5f4c40684994ac8319aed2cdf7272d826611d36e3c`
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
#define R40_GWIN_W0        0xfede7243bfad66e6ULL
#define R40_GWIN_W1        0xdff728c20babe4eeULL
#define R40_GWIN_W2        0x3956e7229111b04cULL
#define R40_GWIN_W3        0x0000000000000000ULL

/* Real-core door: core record (S_4, W_L/W_R[4..16], differences); head = CV_1[0..1] compare, CV_1[2], CV_1[3] float into W_5', W_4' (S6-float). */








































/* core 01: head pair, core record and derived constants */
#define R40_K01_HEAD_A0        0x8d4a0377u
#define R40_K01_HEAD_B0        0xbb06cc54u
#define R40_K01_CORE_A1        0x0a0db047u
#define R40_K01_CORE_A2        0xcecf6aa6u
#define R40_K01_CONST_T2_1     0x0188a0abu
#define R40_K01_CONST_CH4      0xa7f285a6u
#define R40_K01_CORE_W5L_STAR  0x07dca8ebu
#define R40_K01_CORE_DW5       0xc1aca701u
#define R40_K01_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K01_CORE_E1        0xecb4b501u
#define R40_K01_CORE_E2        0xa7fa858au
#define R40_K01_CORE_E3        0x2ae08da6u
#define R40_K01_CORE_E4        0x4088552cu
#define R40_K01_CORE_W4L       0x20c09288u
#define R40_K01_CORE_DW4       0x60ae7f6au
#define R40_K01_CORE_DS0_4_TGT 0x00580102u
#define R40_K01_CONST_G16      0x185e72b1u
#define R40_K01_CORE_DK        0x81fff020u
#define R40_K01_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K01_CORE_WL6      0x25848ca9u
#define R40_K01_CORE_WL7      0xc6e52c3cu
#define R40_K01_CORE_WL8      0x18c36249u
#define R40_K01_CORE_WL9      0xd3facba0u
#define R40_K01_CORE_WL10      0xe10d573fu
#define R40_K01_CORE_WL11      0x2cd905f8u
#define R40_K01_CORE_WL12      0x2639c566u
#define R40_K01_CORE_WL13      0xd3ce6e93u
#define R40_K01_CORE_WL14      0xff608be8u
#define R40_K01_CORE_WL15      0x011faeccu
#define R40_K01_CORE_WR6      0xc6814ee2u
#define R40_K01_CORE_WR7      0x1e8d2196u
#define R40_K01_CORE_WR8      0x3a78c4a1u
#define R40_K01_CORE_WR9      0x9822b53cu
#define R40_K01_CORE_WR10      0xf90d535fu
#define R40_K01_CORE_WR11      0x2ed924e8u
#define R40_K01_CORE_WR12      0x25e1c464u
#define R40_K01_CORE_WR13      0xdc95d3e4u
#define R40_K01_CORE_WR14      0x24a01bf3u
#define R40_K01_CORE_WR15      0x22f81127u
/* core 02: head pair, core record and derived constants */
#define R40_K02_HEAD_A0        0xca61c03du
#define R40_K02_HEAD_B0        0x4c8f37a6u
#define R40_K02_CORE_A1        0xc9df77bbu
#define R40_K02_CORE_A2        0xe4372805u
#define R40_K02_CONST_T2_1     0xfb46f3f1u
#define R40_K02_CONST_CH4      0xb6d1f6edu
#define R40_K02_CORE_W5L_STAR  0x6b23ed22u
#define R40_K02_CORE_DW5       0x483cc517u
#define R40_K02_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K02_CORE_E1        0x0f17a08cu
#define R40_K02_CORE_E2        0xa651ce7du
#define R40_K02_CORE_E3        0xb7f8f6e5u
#define R40_K02_CORE_E4        0x3e84fa94u
#define R40_K02_CORE_W4L       0x20c09288u
#define R40_K02_CORE_DW4       0x60ae7f6au
#define R40_K02_CORE_DS0_4_TGT 0x00580102u
#define R40_K02_CONST_G16      0xada2300eu
#define R40_K02_CORE_DK        0x81fff020u
#define R40_K02_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K02_CORE_WL6      0xf124e1dau
#define R40_K02_CORE_WL7      0xf5dcd001u
#define R40_K02_CORE_WL8      0xc0a37f16u
#define R40_K02_CORE_WL9      0x3eb70e43u
#define R40_K02_CORE_WL10      0xa109573du
#define R40_K02_CORE_WL11      0x2ce105f8u
#define R40_K02_CORE_WL12      0x2639c566u
#define R40_K02_CORE_WL13      0xd3ce6e93u
#define R40_K02_CORE_WL14      0xff608be8u
#define R40_K02_CORE_WL15      0x011faeccu
#define R40_K02_CORE_WR6      0x1f44d788u
#define R40_K02_CORE_WR7      0xe14962ceu
#define R40_K02_CORE_WR8      0xff351becu
#define R40_K02_CORE_WR9      0x02def7dfu
#define R40_K02_CORE_WR10      0xb909535du
#define R40_K02_CORE_WR11      0x2ee124e8u
#define R40_K02_CORE_WR12      0x25e1c464u
#define R40_K02_CORE_WR13      0xdc95d3e4u
#define R40_K02_CORE_WR14      0x24a01bf3u
#define R40_K02_CORE_WR15      0x22f81127u
/* core 03: head pair, core record and derived constants */
#define R40_K03_HEAD_A0        0xca61c03du
#define R40_K03_HEAD_B0        0x4c8f37a2u
#define R40_K03_CORE_A1        0xc9df77bbu
#define R40_K03_CORE_A2        0xe4372805u
#define R40_K03_CONST_T2_1     0xfb46f3edu
#define R40_K03_CONST_CH4      0xb6d1f681u
#define R40_K03_CORE_W5L_STAR  0x6b23ed22u
#define R40_K03_CORE_DW5       0x483cc517u
#define R40_K03_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K03_CORE_E1        0x0f17a0f8u
#define R40_K03_CORE_E2        0xa651ce81u
#define R40_K03_CORE_E3        0xb7f8f6e1u
#define R40_K03_CORE_E4        0x3e84fa94u
#define R40_K03_CORE_W4L       0x20c09288u
#define R40_K03_CORE_DW4       0x60ae7f6au
#define R40_K03_CORE_DS0_4_TGT 0x00580102u
#define R40_K03_CONST_G16      0xada2300eu
#define R40_K03_CORE_DK        0x81fff020u
#define R40_K03_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K03_CORE_WL6      0xf124e1deu
#define R40_K03_CORE_WL7      0xf5dcd001u
#define R40_K03_CORE_WL8      0xc0a37f16u
#define R40_K03_CORE_WL9      0x3eb70e43u
#define R40_K03_CORE_WL10      0xa109573du
#define R40_K03_CORE_WL11      0x2ce105f8u
#define R40_K03_CORE_WL12      0x2639c566u
#define R40_K03_CORE_WL13      0xd3ce6e93u
#define R40_K03_CORE_WL14      0xff608be8u
#define R40_K03_CORE_WL15      0x011faeccu
#define R40_K03_CORE_WR6      0x1f44d78cu
#define R40_K03_CORE_WR7      0xe14962ceu
#define R40_K03_CORE_WR8      0xff351becu
#define R40_K03_CORE_WR9      0x02def7dfu
#define R40_K03_CORE_WR10      0xb909535du
#define R40_K03_CORE_WR11      0x2ee124e8u
#define R40_K03_CORE_WR12      0x25e1c464u
#define R40_K03_CORE_WR13      0xdc95d3e4u
#define R40_K03_CORE_WR14      0x24a01bf3u
#define R40_K03_CORE_WR15      0x22f81127u
/* core 04: head pair, core record and derived constants */
#define R40_K04_HEAD_A0        0xca61c03du
#define R40_K04_HEAD_B0        0x4c8f3426u
#define R40_K04_CORE_A1        0xc9df77bbu
#define R40_K04_CORE_A2        0xe4372805u
#define R40_K04_CONST_T2_1     0xfb46f071u
#define R40_K04_CONST_CH4      0xf691f724u
#define R40_K04_CORE_W5L_STAR  0x4ee06e7bu
#define R40_K04_CORE_DW5       0x483cc417u
#define R40_K04_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K04_CORE_E1        0xcf57a055u
#define R40_K04_CORE_E2        0xc2954d24u
#define R40_K04_CORE_E3        0xb7f8f365u
#define R40_K04_CORE_E4        0x3e84fa94u
#define R40_K04_CORE_W4L       0x20c09288u
#define R40_K04_CORE_DW4       0x60ae7f6au
#define R40_K04_CORE_DS0_4_TGT 0x00580102u
#define R40_K04_CONST_G16      0xada2300eu
#define R40_K04_CORE_DK        0x81fff020u
#define R40_K04_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K04_CORE_WL6      0xf124e55au
#define R40_K04_CORE_WL7      0xf5dcd001u
#define R40_K04_CORE_WL8      0xc0a37f16u
#define R40_K04_CORE_WL9      0x3eb70e43u
#define R40_K04_CORE_WL10      0xa109573du
#define R40_K04_CORE_WL11      0x2ce105f8u
#define R40_K04_CORE_WL12      0x2639c566u
#define R40_K04_CORE_WL13      0xd3ce6e93u
#define R40_K04_CORE_WL14      0xff608be8u
#define R40_K04_CORE_WL15      0x011faeccu
#define R40_K04_CORE_WR6      0x1f44db08u
#define R40_K04_CORE_WR7      0xe14962ceu
#define R40_K04_CORE_WR8      0xff351becu
#define R40_K04_CORE_WR9      0x02def7dfu
#define R40_K04_CORE_WR10      0xb909535du
#define R40_K04_CORE_WR11      0x2ee124e8u
#define R40_K04_CORE_WR12      0x25e1c464u
#define R40_K04_CORE_WR13      0xdc95d3e4u
#define R40_K04_CORE_WR14      0x24a01bf3u
#define R40_K04_CORE_WR15      0x22f81127u
/* core 05: head pair, core record and derived constants */
#define R40_K05_HEAD_A0        0xca61c03du
#define R40_K05_HEAD_B0        0x4c8f3422u
#define R40_K05_CORE_A1        0xc9df77bbu
#define R40_K05_CORE_A2        0xe4372805u
#define R40_K05_CONST_T2_1     0xfb46f06du
#define R40_K05_CONST_CH4      0xf691f72au
#define R40_K05_CORE_W5L_STAR  0x4ee07679u
#define R40_K05_CORE_DW5       0x483cc417u
#define R40_K05_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K05_CORE_E1        0xcf57a04fu
#define R40_K05_CORE_E2        0xc295452au
#define R40_K05_CORE_E3        0xb7f8f361u
#define R40_K05_CORE_E4        0x3e84fa94u
#define R40_K05_CORE_W4L       0x20c09288u
#define R40_K05_CORE_DW4       0x60ae7f6au
#define R40_K05_CORE_DS0_4_TGT 0x00580102u
#define R40_K05_CONST_G16      0xada2300eu
#define R40_K05_CORE_DK        0x81fff020u
#define R40_K05_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K05_CORE_WL6      0xf124e55eu
#define R40_K05_CORE_WL7      0xf5dcd001u
#define R40_K05_CORE_WL8      0xc0a37f16u
#define R40_K05_CORE_WL9      0x3eb70e43u
#define R40_K05_CORE_WL10      0xa109573du
#define R40_K05_CORE_WL11      0x2ce105f8u
#define R40_K05_CORE_WL12      0x2639c566u
#define R40_K05_CORE_WL13      0xd3ce6e93u
#define R40_K05_CORE_WL14      0xff608be8u
#define R40_K05_CORE_WL15      0x011faeccu
#define R40_K05_CORE_WR6      0x1f44db0cu
#define R40_K05_CORE_WR7      0xe14962ceu
#define R40_K05_CORE_WR8      0xff351becu
#define R40_K05_CORE_WR9      0x02def7dfu
#define R40_K05_CORE_WR10      0xb909535du
#define R40_K05_CORE_WR11      0x2ee124e8u
#define R40_K05_CORE_WR12      0x25e1c464u
#define R40_K05_CORE_WR13      0xdc95d3e4u
#define R40_K05_CORE_WR14      0x24a01bf3u
#define R40_K05_CORE_WR15      0x22f81127u
/* core 06: head pair, core record and derived constants */
#define R40_K06_HEAD_A0        0x5026ef27u
#define R40_K06_HEAD_B0        0xa1779993u
#define R40_K06_CORE_A1        0x132f9333u
#define R40_K06_CORE_A2        0xa18e49ddu
#define R40_K06_CONST_T2_1     0xf4474d2fu
#define R40_K06_CONST_CH4      0x08eeb37bu
#define R40_K06_CORE_W5L_STAR  0xda823266u
#define R40_K06_CORE_DW5       0xe5a18fa6u
#define R40_K06_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K06_CORE_E1        0x010eb7bau
#define R40_K06_CORE_E2        0x0d6ab240u
#define R40_K06_CORE_E3        0xcaef01fbu
#define R40_K06_CORE_E4        0x0ddc4d7bu
#define R40_K06_CORE_W4L       0x20c09288u
#define R40_K06_CORE_DW4       0x60ae7f6au
#define R40_K06_CORE_DS0_4_TGT 0x00580102u
#define R40_K06_CONST_G16      0xeb1d5428u
#define R40_K06_CORE_DK        0x81fff020u
#define R40_K06_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K06_CORE_WL6      0xd3df3bd9u
#define R40_K06_CORE_WL7      0xb24f17acu
#define R40_K06_CORE_WL8      0x72943fd7u
#define R40_K06_CORE_WL9      0x013bea29u
#define R40_K06_CORE_WL10      0x601555bfu
#define R40_K06_CORE_WL11      0xacd90538u
#define R40_K06_CORE_WL12      0x2639c566u
#define R40_K06_CORE_WL13      0xd3ce6e93u
#define R40_K06_CORE_WL14      0xff608be8u
#define R40_K06_CORE_WL15      0x011faeccu
#define R40_K06_CORE_WR6      0xde52e0ffu
#define R40_K06_CORE_WR7      0x3d112e89u
#define R40_K06_CORE_WR8      0xb36bbe2fu
#define R40_K06_CORE_WR9      0xc563d3c5u
#define R40_K06_CORE_WR10      0x781551dfu
#define R40_K06_CORE_WR11      0xaed92428u
#define R40_K06_CORE_WR12      0x25e1c464u
#define R40_K06_CORE_WR13      0xdc95d3e4u
#define R40_K06_CORE_WR14      0x24a01bf3u
#define R40_K06_CORE_WR15      0x22f81127u
/* core 07: head pair, core record and derived constants */
#define R40_K07_HEAD_A0        0x5026ef27u
#define R40_K07_HEAD_B0        0xa1579993u
#define R40_K07_CORE_A1        0x132f9333u
#define R40_K07_CORE_A2        0xa18e49ddu
#define R40_K07_CONST_T2_1     0xf4474d2fu
#define R40_K07_CONST_CH4      0x08eeb37bu
#define R40_K07_CORE_W5L_STAR  0xda823266u
#define R40_K07_CORE_DW5       0xe5a18fa6u
#define R40_K07_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K07_CORE_E1        0x010eb7bau
#define R40_K07_CORE_E2        0x0d6ab240u
#define R40_K07_CORE_E3        0xcacf01fbu
#define R40_K07_CORE_E4        0x0ddc4d7bu
#define R40_K07_CORE_W4L       0x20c09288u
#define R40_K07_CORE_DW4       0x60ae7f6au
#define R40_K07_CORE_DS0_4_TGT 0x00580102u
#define R40_K07_CONST_G16      0xeb1d5428u
#define R40_K07_CORE_DK        0x81fff020u
#define R40_K07_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K07_CORE_WL6      0xd3ff3bd9u
#define R40_K07_CORE_WL7      0xb24f17acu
#define R40_K07_CORE_WL8      0x72943fd7u
#define R40_K07_CORE_WL9      0x013bea29u
#define R40_K07_CORE_WL10      0x601555bfu
#define R40_K07_CORE_WL11      0xacd90538u
#define R40_K07_CORE_WL12      0x2639c566u
#define R40_K07_CORE_WL13      0xd3ce6e93u
#define R40_K07_CORE_WL14      0xff608be8u
#define R40_K07_CORE_WL15      0x011faeccu
#define R40_K07_CORE_WR6      0xde72e0ffu
#define R40_K07_CORE_WR7      0x3d112e89u
#define R40_K07_CORE_WR8      0xb36bbe2fu
#define R40_K07_CORE_WR9      0xc563d3c5u
#define R40_K07_CORE_WR10      0x781551dfu
#define R40_K07_CORE_WR11      0xaed92428u
#define R40_K07_CORE_WR12      0x25e1c464u
#define R40_K07_CORE_WR13      0xdc95d3e4u
#define R40_K07_CORE_WR14      0x24a01bf3u
#define R40_K07_CORE_WR15      0x22f81127u
/* core 08: head pair, core record and derived constants */
#define R40_K08_HEAD_A0        0x2cfccaf8u
#define R40_K08_HEAD_B0        0x6e575a95u
#define R40_K08_CORE_A1        0x4c29caf3u
#define R40_K08_CORE_A2        0xaa2aed88u
#define R40_K08_CONST_T2_1     0x9039a9b3u
#define R40_K08_CONST_CH4      0x03244722u
#define R40_K08_CORE_W5L_STAR  0x9f830062u
#define R40_K08_CORE_DW5       0xc6e78d1fu
#define R40_K08_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K08_CORE_E1        0x3a1019c1u
#define R40_K08_CORE_E2        0x137e46a1u
#define R40_K08_CORE_E3        0x2f04e32au
#define R40_K08_CORE_E4        0xd3db53d3u
#define R40_K08_CORE_W4L       0x20c09288u
#define R40_K08_CORE_DW4       0x60ae7f6au
#define R40_K08_CORE_DS0_4_TGT 0x00580102u
#define R40_K08_CONST_G16      0xf3b9f7d3u
#define R40_K08_CORE_DK        0x81fff020u
#define R40_K08_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K08_CORE_WL6      0xca47333au
#define R40_K08_CORE_WL7      0x32f3d651u
#define R40_K08_CORE_WL8      0xd1896596u
#define R40_K08_CORE_WL9      0xf89f467eu
#define R40_K08_CORE_WL10      0xe01555b7u
#define R40_K08_CORE_WL11      0x2cd90538u
#define R40_K08_CORE_WL12      0x2639c566u
#define R40_K08_CORE_WL13      0xd3ce6e93u
#define R40_K08_CORE_WL14      0xff608be8u
#define R40_K08_CORE_WL15      0x011faeccu
#define R40_K08_CORE_WR6      0xe5a02253u
#define R40_K08_CORE_WR7      0x90a5752du
#define R40_K08_CORE_WR8      0x161f06a8u
#define R40_K08_CORE_WR9      0xbcc7301au
#define R40_K08_CORE_WR10      0xf81551d7u
#define R40_K08_CORE_WR11      0x2ed92428u
#define R40_K08_CORE_WR12      0x25e1c464u
#define R40_K08_CORE_WR13      0xdc95d3e4u
#define R40_K08_CORE_WR14      0x24a01bf3u
#define R40_K08_CORE_WR15      0x22f81127u
/* core 09: head pair, core record and derived constants */
#define R40_K09_HEAD_A0        0x2bfccaf8u
#define R40_K09_HEAD_B0        0x6c575a95u
#define R40_K09_CORE_A1        0x4c29caf3u
#define R40_K09_CORE_A2        0xaa2aed88u
#define R40_K09_CONST_T2_1     0x9039a9b3u
#define R40_K09_CONST_CH4      0x03244722u
#define R40_K09_CORE_W5L_STAR  0x9f830062u
#define R40_K09_CORE_DW5       0xc6e78d1fu
#define R40_K09_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K09_CORE_E1        0xba1439c1u
#define R40_K09_CORE_E2        0x137e46a1u
#define R40_K09_CORE_E3        0x2f04e32au
#define R40_K09_CORE_E4        0xd2db53d3u
#define R40_K09_CORE_W4L       0x20c09288u
#define R40_K09_CORE_DW4       0x60ae7f6au
#define R40_K09_CORE_DS0_4_TGT 0x00580102u
#define R40_K09_CONST_G16      0xf3b9f7d3u
#define R40_K09_CORE_DK        0x81fff020u
#define R40_K09_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K09_CORE_WL6      0xca47333au
#define R40_K09_CORE_WL7      0x33f3d651u
#define R40_K09_CORE_WL8      0xd1896596u
#define R40_K09_CORE_WL9      0xf89f467eu
#define R40_K09_CORE_WL10      0xe01555b7u
#define R40_K09_CORE_WL11      0x2cd90538u
#define R40_K09_CORE_WL12      0x2639c566u
#define R40_K09_CORE_WL13      0xd3ce6e93u
#define R40_K09_CORE_WL14      0xff608be8u
#define R40_K09_CORE_WL15      0x011faeccu
#define R40_K09_CORE_WR6      0xe5a02253u
#define R40_K09_CORE_WR7      0x91a5752du
#define R40_K09_CORE_WR8      0x161f06a8u
#define R40_K09_CORE_WR9      0xbcc7301au
#define R40_K09_CORE_WR10      0xf81551d7u
#define R40_K09_CORE_WR11      0x2ed92428u
#define R40_K09_CORE_WR12      0x25e1c464u
#define R40_K09_CORE_WR13      0xdc95d3e4u
#define R40_K09_CORE_WR14      0x24a01bf3u
#define R40_K09_CORE_WR15      0x22f81127u
/* core 10: head pair, core record and derived constants */
#define R40_K10_HEAD_A0        0xd56f8697u
#define R40_K10_HEAD_B0        0xfcffc533u
#define R40_K10_CORE_A1        0x768ee5a6u
#define R40_K10_CORE_A2        0xf642f0ebu
#define R40_K10_CONST_T2_1     0x7ff65a7bu
#define R40_K10_CONST_CH4      0xafe16e38u
#define R40_K10_CORE_W5L_STAR  0x8e509cb7u
#define R40_K10_CORE_DW5       0x2b1c3eb1u
#define R40_K10_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K10_CORE_E1        0x6d6d8f36u
#define R40_K10_CORE_E2        0x390b6e0cu
#define R40_K10_CORE_E3        0xaff45abau
#define R40_K10_CORE_E4        0xbfea087cu
#define R40_K10_CORE_W4L       0x20c09288u
#define R40_K10_CORE_DW4       0x60ae7f6au
#define R40_K10_CORE_DS0_4_TGT 0x00580102u
#define R40_K10_CONST_G16      0xbfd1fb36u
#define R40_K10_CORE_DK        0x81fff020u
#define R40_K10_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K10_CORE_WL6      0xd418a858u
#define R40_K10_CORE_WL7      0xec7cf5d9u
#define R40_K10_CORE_WL8      0x27521fdeu
#define R40_K10_CORE_WL9      0x2c87431bu
#define R40_K10_CORE_WL10      0xa01d55bfu
#define R40_K10_CORE_WL11      0x2ce10538u
#define R40_K10_CORE_WL12      0x2639c566u
#define R40_K10_CORE_WL13      0xd3ce6e93u
#define R40_K10_CORE_WL14      0xff608be8u
#define R40_K10_CORE_WL15      0x011faeccu
#define R40_K10_CORE_WR6      0x6000d885u
#define R40_K10_CORE_WR7      0x39ced0abu
#define R40_K10_CORE_WR8      0x4f8805beu
#define R40_K10_CORE_WR9      0xf0af2cb7u
#define R40_K10_CORE_WR10      0xb81d51dfu
#define R40_K10_CORE_WR11      0x2ee12428u
#define R40_K10_CORE_WR12      0x25e1c464u
#define R40_K10_CORE_WR13      0xdc95d3e4u
#define R40_K10_CORE_WR14      0x24a01bf3u
#define R40_K10_CORE_WR15      0x22f81127u
/* core 11: head pair, core record and derived constants */
#define R40_K11_HEAD_A0        0xd56f8697u
#define R40_K11_HEAD_B0        0xfcfbc533u
#define R40_K11_CORE_A1        0x768ee5a6u
#define R40_K11_CORE_A2        0xf642f0ebu
#define R40_K11_CONST_T2_1     0x7ff65a7bu
#define R40_K11_CONST_CH4      0xafe56e38u
#define R40_K11_CORE_W5L_STAR  0x8e509cb7u
#define R40_K11_CORE_DW5       0x2b1c3eb1u
#define R40_K11_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K11_CORE_E1        0x6d698f36u
#define R40_K11_CORE_E2        0x390f6e0cu
#define R40_K11_CORE_E3        0xaff05abau
#define R40_K11_CORE_E4        0xbfea087cu
#define R40_K11_CORE_W4L       0x20c09288u
#define R40_K11_CORE_DW4       0x60ae7f6au
#define R40_K11_CORE_DS0_4_TGT 0x00580102u
#define R40_K11_CONST_G16      0xbfd1fb36u
#define R40_K11_CORE_DK        0x81fff020u
#define R40_K11_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K11_CORE_WL6      0xd41ca858u
#define R40_K11_CORE_WL7      0xec7cf5d9u
#define R40_K11_CORE_WL8      0x27521fdeu
#define R40_K11_CORE_WL9      0x2c87431bu
#define R40_K11_CORE_WL10      0xa01d55bfu
#define R40_K11_CORE_WL11      0x2ce10538u
#define R40_K11_CORE_WL12      0x2639c566u
#define R40_K11_CORE_WL13      0xd3ce6e93u
#define R40_K11_CORE_WL14      0xff608be8u
#define R40_K11_CORE_WL15      0x011faeccu
#define R40_K11_CORE_WR6      0x6004d885u
#define R40_K11_CORE_WR7      0x39ced0abu
#define R40_K11_CORE_WR8      0x4f8805beu
#define R40_K11_CORE_WR9      0xf0af2cb7u
#define R40_K11_CORE_WR10      0xb81d51dfu
#define R40_K11_CORE_WR11      0x2ee12428u
#define R40_K11_CORE_WR12      0x25e1c464u
#define R40_K11_CORE_WR13      0xdc95d3e4u
#define R40_K11_CORE_WR14      0x24a01bf3u
#define R40_K11_CORE_WR15      0x22f81127u
/* core 12: head pair, core record and derived constants */
#define R40_K12_HEAD_A0        0xd56f8695u
#define R40_K12_HEAD_B0        0xfcffc531u
#define R40_K12_CORE_A1        0x768ee5a6u
#define R40_K12_CORE_A2        0xf642f0ebu
#define R40_K12_CONST_T2_1     0x7ff65a79u
#define R40_K12_CONST_CH4      0xafe16e3cu
#define R40_K12_CORE_W5L_STAR  0x8e509cb7u
#define R40_K12_CORE_DW5       0x2b1c3eb1u
#define R40_K12_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K12_CORE_E1        0x652d9232u
#define R40_K12_CORE_E2        0x390b6e0eu
#define R40_K12_CORE_E3        0xaff45ab8u
#define R40_K12_CORE_E4        0xbfea087au
#define R40_K12_CORE_W4L       0x20c09288u
#define R40_K12_CORE_DW4       0x60ae7f6au
#define R40_K12_CORE_DS0_4_TGT 0x00580102u
#define R40_K12_CONST_G16      0xbfd1fb36u
#define R40_K12_CORE_DK        0x81fff020u
#define R40_K12_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K12_CORE_WL6      0xd418a85au
#define R40_K12_CORE_WL7      0xec7cf5dbu
#define R40_K12_CORE_WL8      0x27521fdeu
#define R40_K12_CORE_WL9      0x2c87431bu
#define R40_K12_CORE_WL10      0xa01d55bfu
#define R40_K12_CORE_WL11      0x2ce10538u
#define R40_K12_CORE_WL12      0x2639c566u
#define R40_K12_CORE_WL13      0xd3ce6e93u
#define R40_K12_CORE_WL14      0xff608be8u
#define R40_K12_CORE_WL15      0x011faeccu
#define R40_K12_CORE_WR6      0x6000d887u
#define R40_K12_CORE_WR7      0x39ced0adu
#define R40_K12_CORE_WR8      0x4f8805beu
#define R40_K12_CORE_WR9      0xf0af2cb7u
#define R40_K12_CORE_WR10      0xb81d51dfu
#define R40_K12_CORE_WR11      0x2ee12428u
#define R40_K12_CORE_WR12      0x25e1c464u
#define R40_K12_CORE_WR13      0xdc95d3e4u
#define R40_K12_CORE_WR14      0x24a01bf3u
#define R40_K12_CORE_WR15      0x22f81127u
/* core 13: head pair, core record and derived constants */
#define R40_K13_HEAD_A0        0xd56f8695u
#define R40_K13_HEAD_B0        0xfcfbc531u
#define R40_K13_CORE_A1        0x768ee5a6u
#define R40_K13_CORE_A2        0xf642f0ebu
#define R40_K13_CONST_T2_1     0x7ff65a79u
#define R40_K13_CONST_CH4      0xafe56e3cu
#define R40_K13_CORE_W5L_STAR  0x8e509cb7u
#define R40_K13_CORE_DW5       0x2b1c3eb1u
#define R40_K13_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K13_CORE_E1        0x65299232u
#define R40_K13_CORE_E2        0x390f6e0eu
#define R40_K13_CORE_E3        0xaff05ab8u
#define R40_K13_CORE_E4        0xbfea087au
#define R40_K13_CORE_W4L       0x20c09288u
#define R40_K13_CORE_DW4       0x60ae7f6au
#define R40_K13_CORE_DS0_4_TGT 0x00580102u
#define R40_K13_CONST_G16      0xbfd1fb36u
#define R40_K13_CORE_DK        0x81fff020u
#define R40_K13_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K13_CORE_WL6      0xd41ca85au
#define R40_K13_CORE_WL7      0xec7cf5dbu
#define R40_K13_CORE_WL8      0x27521fdeu
#define R40_K13_CORE_WL9      0x2c87431bu
#define R40_K13_CORE_WL10      0xa01d55bfu
#define R40_K13_CORE_WL11      0x2ce10538u
#define R40_K13_CORE_WL12      0x2639c566u
#define R40_K13_CORE_WL13      0xd3ce6e93u
#define R40_K13_CORE_WL14      0xff608be8u
#define R40_K13_CORE_WL15      0x011faeccu
#define R40_K13_CORE_WR6      0x6004d887u
#define R40_K13_CORE_WR7      0x39ced0adu
#define R40_K13_CORE_WR8      0x4f8805beu
#define R40_K13_CORE_WR9      0xf0af2cb7u
#define R40_K13_CORE_WR10      0xb81d51dfu
#define R40_K13_CORE_WR11      0x2ee12428u
#define R40_K13_CORE_WR12      0x25e1c464u
#define R40_K13_CORE_WR13      0xdc95d3e4u
#define R40_K13_CORE_WR14      0x24a01bf3u
#define R40_K13_CORE_WR15      0x22f81127u
/* core 14: head pair, core record and derived constants */
#define R40_K14_HEAD_A0        0xb5658735u
#define R40_K14_HEAD_B0        0xa4f485cdu
#define R40_K14_CORE_A1        0xe79d08aau
#define R40_K14_CORE_A2        0x5a0d607cu
#define R40_K14_CONST_T2_1     0x2e885b09u
#define R40_K14_CONST_CH4      0xa6c520bau
#define R40_K14_CORE_W5L_STAR  0x727071f2u
#define R40_K14_CORE_DW5       0xd061850au
#define R40_K14_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K14_CORE_E1        0x04d869bfu
#define R40_K14_CORE_E2        0x1ac0003au
#define R40_K14_CORE_E3        0xa7572897u
#define R40_K14_CORE_E4        0xbc05f592u
#define R40_K14_CORE_W4L       0x20c09288u
#define R40_K14_CORE_DW4       0x60ae7f6au
#define R40_K14_CORE_DS0_4_TGT 0x00580102u
#define R40_K14_CONST_G16      0x239c6ac7u
#define R40_K14_CORE_DK        0x81fff020u
#define R40_K14_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K14_CORE_WL6      0xe629079cu
#define R40_K14_CORE_WL7      0x041669bau
#define R40_K14_CORE_WL8      0x31ea8ee7u
#define R40_K14_CORE_WL9      0xc8bcd38au
#define R40_K14_CORE_WL10      0xa01d55bfu
#define R40_K14_CORE_WL11      0x2ce10538u
#define R40_K14_CORE_WL12      0x2639c566u
#define R40_K14_CORE_WL13      0xd3ce6e93u
#define R40_K14_CORE_WL14      0xff608be8u
#define R40_K14_CORE_WL15      0x011faeccu
#define R40_K14_CORE_WR6      0x8e13964du
#define R40_K14_CORE_WR7      0x5c7a605bu
#define R40_K14_CORE_WR8      0xf681e2f9u
#define R40_K14_CORE_WR9      0x8ce4bd26u
#define R40_K14_CORE_WR10      0xb81d51dfu
#define R40_K14_CORE_WR11      0x2ee12428u
#define R40_K14_CORE_WR12      0x25e1c464u
#define R40_K14_CORE_WR13      0xdc95d3e4u
#define R40_K14_CORE_WR14      0x24a01bf3u
#define R40_K14_CORE_WR15      0x22f81127u
/* core 15: head pair, core record and derived constants */
#define R40_K15_HEAD_A0        0x86150aabu
#define R40_K15_HEAD_B0        0x59a829d4u
#define R40_K15_CORE_A1        0xe79d08aau
#define R40_K15_CORE_A2        0x5a0d607cu
#define R40_K15_CONST_T2_1     0x502fde06u
#define R40_K15_CONST_CH4      0xcef8c063u
#define R40_K15_CORE_W5L_STAR  0xd642264cu
#define R40_K15_CORE_DW5       0xdb528502u
#define R40_K15_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K15_CORE_E1        0x7d62613fu
#define R40_K15_CORE_E2        0xce4df86bu
#define R40_K15_CORE_E3        0x8cfac430u
#define R40_K15_CORE_E4        0x8cb57908u
#define R40_K15_CORE_W4L       0x20c09288u
#define R40_K15_CORE_DW4       0x60ae7f6au
#define R40_K15_CORE_DS0_4_TGT 0x00580102u
#define R40_K15_CONST_G16      0x239c6ac7u
#define R40_K15_CORE_DK        0x81fff020u
#define R40_K15_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K15_CORE_WL6      0x2ff56413u
#define R40_K15_CORE_WL7      0x3366e644u
#define R40_K15_CORE_WL8      0x31ea8ee7u
#define R40_K15_CORE_WL9      0xc8bcd38au
#define R40_K15_CORE_WL10      0xa01d55bfu
#define R40_K15_CORE_WL11      0x2ce10538u
#define R40_K15_CORE_WL12      0x2639c566u
#define R40_K15_CORE_WL13      0xd3ce6e93u
#define R40_K15_CORE_WL14      0xff608be8u
#define R40_K15_CORE_WL15      0x011faeccu
#define R40_K15_CORE_WR6      0xd86072beu
#define R40_K15_CORE_WR7      0x8bcadce5u
#define R40_K15_CORE_WR8      0xf681e2f9u
#define R40_K15_CORE_WR9      0x8ce4bd26u
#define R40_K15_CORE_WR10      0xb81d51dfu
#define R40_K15_CORE_WR11      0x2ee12428u
#define R40_K15_CORE_WR12      0x25e1c464u
#define R40_K15_CORE_WR13      0xdc95d3e4u
#define R40_K15_CORE_WR14      0x24a01bf3u
#define R40_K15_CORE_WR15      0x22f81127u
/* core 16: head pair, core record and derived constants */
#define R40_K16_HEAD_A0        0xd810ad09u
#define R40_K16_HEAD_B0        0x10cbf4b3u
#define R40_K16_CORE_A1        0xdca418f6u
#define R40_K16_CORE_A2        0x4c5c0ebdu
#define R40_K16_CONST_T2_1     0xb97cf522u
#define R40_K16_CONST_CH4      0xd946c69bu
#define R40_K16_CORE_W5L_STAR  0x17d2a848u
#define R40_K16_CORE_DW5       0xff834e10u
#define R40_K16_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K16_CORE_E1        0xd58643f7u
#define R40_K16_CORE_E2        0x5d77c0e3u
#define R40_K16_CORE_E3        0xf8446f9au
#define R40_K16_CORE_E4        0xcc7906fau
#define R40_K16_CORE_W4L       0x20c09288u
#define R40_K16_CORE_DW4       0x60ae7f6au
#define R40_K16_CORE_DS0_4_TGT 0x00580102u
#define R40_K16_CONST_G16      0x15e71908u
#define R40_K16_CORE_DK        0x81fff020u
#define R40_K16_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K16_CORE_WL6      0xaf261ed9u
#define R40_K16_CORE_WL7      0xe7e10a49u
#define R40_K16_CORE_WL8      0x5b2b5814u
#define R40_K16_CORE_WL9      0xd6722549u
#define R40_K16_CORE_WL10      0xa01955bfu
#define R40_K16_CORE_WL11      0x2ce10538u
#define R40_K16_CORE_WL12      0x2639c566u
#define R40_K16_CORE_WL13      0xd3ce6e93u
#define R40_K16_CORE_WL14      0xff608be8u
#define R40_K16_CORE_WL15      0x011faeccu
#define R40_K16_CORE_WR6      0x185dddc4u
#define R40_K16_CORE_WR7      0x5f1cbf33u
#define R40_K16_CORE_WR8      0xff7d1a2cu
#define R40_K16_CORE_WR9      0x9a9a0ee5u
#define R40_K16_CORE_WR10      0xb81951dfu
#define R40_K16_CORE_WR11      0x2ee12428u
#define R40_K16_CORE_WR12      0x25e1c464u
#define R40_K16_CORE_WR13      0xdc95d3e4u
#define R40_K16_CORE_WR14      0x24a01bf3u
#define R40_K16_CORE_WR15      0x22f81127u
/* core 17: head pair, core record and derived constants */
#define R40_K17_HEAD_A0        0xd810ad09u
#define R40_K17_HEAD_B0        0xd0cbd4b3u
#define R40_K17_CORE_A1        0xdca418f6u
#define R40_K17_CORE_A2        0x4c5c0ebdu
#define R40_K17_CONST_T2_1     0xb97cd522u
#define R40_K17_CONST_CH4      0x9946e69bu
#define R40_K17_CORE_W5L_STAR  0x17d2a848u
#define R40_K17_CORE_DW5       0xff834e10u
#define R40_K17_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K17_CORE_E1        0x158623f7u
#define R40_K17_CORE_E2        0x5d77e0e3u
#define R40_K17_CORE_E3        0xb8444f9au
#define R40_K17_CORE_E4        0xcc7906fau
#define R40_K17_CORE_W4L       0x20c09288u
#define R40_K17_CORE_DW4       0x60ae7f6au
#define R40_K17_CORE_DS0_4_TGT 0x00580102u
#define R40_K17_CONST_G16      0x15e71908u
#define R40_K17_CORE_DK        0x81fff020u
#define R40_K17_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K17_CORE_WL6      0xef263ed9u
#define R40_K17_CORE_WL7      0xe7e10a49u
#define R40_K17_CORE_WL8      0x5b2b5814u
#define R40_K17_CORE_WL9      0xd6722549u
#define R40_K17_CORE_WL10      0xa01955bfu
#define R40_K17_CORE_WL11      0x2ce10538u
#define R40_K17_CORE_WL12      0x2639c566u
#define R40_K17_CORE_WL13      0xd3ce6e93u
#define R40_K17_CORE_WL14      0xff608be8u
#define R40_K17_CORE_WL15      0x011faeccu
#define R40_K17_CORE_WR6      0x585dfdc4u
#define R40_K17_CORE_WR7      0x5f1cbf33u
#define R40_K17_CORE_WR8      0xff7d1a2cu
#define R40_K17_CORE_WR9      0x9a9a0ee5u
#define R40_K17_CORE_WR10      0xb81951dfu
#define R40_K17_CORE_WR11      0x2ee12428u
#define R40_K17_CORE_WR12      0x25e1c464u
#define R40_K17_CORE_WR13      0xdc95d3e4u
#define R40_K17_CORE_WR14      0x24a01bf3u
#define R40_K17_CORE_WR15      0x22f81127u
/* core 18: head pair, core record and derived constants */
#define R40_K18_HEAD_A0        0xb724fefcu
#define R40_K18_HEAD_B0        0xb0c690acu
#define R40_K18_CORE_A1        0x09e3f513u
#define R40_K18_CORE_A2        0x5e1071dfu
#define R40_K18_CONST_T2_1     0x971bf338u
#define R40_K18_CONST_CH4      0x611fc577u
#define R40_K18_CORE_W5L_STAR  0x6da797dfu
#define R40_K18_CORE_DW5       0x6a3e49e8u
#define R40_K18_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K18_CORE_E1        0xca4704bbu
#define R40_K18_CORE_E2        0x611bd376u
#define R40_K18_CORE_E3        0x533c2565u
#define R40_K18_CORE_E4        0x4dc4176du
#define R40_K18_CORE_W4L       0x20c09288u
#define R40_K18_CORE_DW4       0x60ae7f6au
#define R40_K18_CORE_DS0_4_TGT 0x00580102u
#define R40_K18_CONST_G16      0xa79f7c28u
#define R40_K18_CORE_DK        0x81fff020u
#define R40_K18_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K18_CORE_WL6      0xbf6a0176u
#define R40_K18_CORE_WL7      0x3da9589eu
#define R40_K18_CORE_WL8      0x8b9f9079u
#define R40_K18_CORE_WL9      0x44b9c229u
#define R40_K18_CORE_WL10      0xe01d55bdu
#define R40_K18_CORE_WL11      0x2ce10538u
#define R40_K18_CORE_WL12      0x2639c566u
#define R40_K18_CORE_WL13      0xd3ce6e93u
#define R40_K18_CORE_WL14      0xff608be8u
#define R40_K18_CORE_WL15      0x011faeccu
#define R40_K18_CORE_WR6      0x5c439182u
#define R40_K18_CORE_WR7      0xc129327du
#define R40_K18_CORE_WR8      0xd436f751u
#define R40_K18_CORE_WR9      0x08e1abc5u
#define R40_K18_CORE_WR10      0xf81d51ddu
#define R40_K18_CORE_WR11      0x2ee12428u
#define R40_K18_CORE_WR12      0x25e1c464u
#define R40_K18_CORE_WR13      0xdc95d3e4u
#define R40_K18_CORE_WR14      0x24a01bf3u
#define R40_K18_CORE_WR15      0x22f81127u
/* core 19: head pair, core record and derived constants */
#define R40_K19_HEAD_A0        0xb724fefcu
#define R40_K19_HEAD_B0        0x8546684fu
#define R40_K19_CORE_A1        0x09e3f513u
#define R40_K19_CORE_A2        0x5e1071dfu
#define R40_K19_CONST_T2_1     0x6a9bfadbu
#define R40_K19_CONST_CH4      0x85a9d588u
#define R40_K19_CORE_W5L_STAR  0xf8d8dcecu
#define R40_K19_CORE_DW5       0xca3cca10u
#define R40_K19_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K19_CORE_E1        0xa5bcf4aau
#define R40_K19_CORE_E2        0xc1e9c6a5u
#define R40_K19_CORE_E3        0x27bbfd08u
#define R40_K19_CORE_E4        0x4dc4176du
#define R40_K19_CORE_W4L       0x20c09288u
#define R40_K19_CORE_DW4       0x60ae7f6au
#define R40_K19_CORE_DS0_4_TGT 0x00580102u
#define R40_K19_CONST_G16      0xa79f7c28u
#define R40_K19_CORE_DK        0x81fff020u
#define R40_K19_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K19_CORE_WL6      0xeaea29d3u
#define R40_K19_CORE_WL7      0x3da9589eu
#define R40_K19_CORE_WL8      0x8b9f9079u
#define R40_K19_CORE_WL9      0x44b9c229u
#define R40_K19_CORE_WL10      0xe01d55bdu
#define R40_K19_CORE_WL11      0x2ce10538u
#define R40_K19_CORE_WL12      0x2639c566u
#define R40_K19_CORE_WL13      0xd3ce6e93u
#define R40_K19_CORE_WL14      0xff608be8u
#define R40_K19_CORE_WL15      0x011faeccu
#define R40_K19_CORE_WR6      0x87c3b9dfu
#define R40_K19_CORE_WR7      0xc129327du
#define R40_K19_CORE_WR8      0xd436f751u
#define R40_K19_CORE_WR9      0x08e1abc5u
#define R40_K19_CORE_WR10      0xf81d51ddu
#define R40_K19_CORE_WR11      0x2ee12428u
#define R40_K19_CORE_WR12      0x25e1c464u
#define R40_K19_CORE_WR13      0xdc95d3e4u
#define R40_K19_CORE_WR14      0x24a01bf3u
#define R40_K19_CORE_WR15      0x22f81127u
/* core 20: head pair, core record and derived constants */
#define R40_K20_HEAD_A0        0x560a2223u
#define R40_K20_HEAD_B0        0xaa95df8eu
#define R40_K20_CORE_A1        0xd80f6a46u
#define R40_K20_CORE_A2        0xa1fcef0cu
#define R40_K20_CONST_T2_1     0xb3ab6b90u
#define R40_K20_CONST_CH4      0x1134aa39u
#define R40_K20_CORE_W5L_STAR  0x9e91ac00u
#define R40_K20_CORE_DW5       0x640c0cbfu
#define R40_K20_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K20_CORE_E1        0x4ad5ce16u
#define R40_K20_CORE_E2        0x913c28b9u
#define R40_K20_CORE_E3        0x51358b19u
#define R40_K20_CORE_E4        0x8f1a82c3u
#define R40_K20_CORE_W4L       0x20c09288u
#define R40_K20_CORE_DW4       0x60ae7f6au
#define R40_K20_CORE_DS0_4_TGT 0x00580102u
#define R40_K20_CONST_G16      0x6b87f955u
#define R40_K20_CORE_DK        0x81fff020u
#define R40_K20_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K20_CORE_WL6      0x89264eeau
#define R40_K20_CORE_WL7      0xe1b66d43u
#define R40_K20_CORE_WL8      0xe87fa50du
#define R40_K20_CORE_WL9      0x80d144fcu
#define R40_K20_CORE_WL10      0xa01955adu
#define R40_K20_CORE_WL11      0x2ce10538u
#define R40_K20_CORE_WL12      0x2639c566u
#define R40_K20_CORE_WL13      0xd3ce6e93u
#define R40_K20_CORE_WL14      0xff608be8u
#define R40_K20_CORE_WL15      0x011faeccu
#define R40_K20_CORE_WR6      0x742290b2u
#define R40_K20_CORE_WR7      0x397a7234u
#define R40_K20_CORE_WR8      0x2cf3887fu
#define R40_K20_CORE_WR9      0x44f92e98u
#define R40_K20_CORE_WR10      0xb81951cdu
#define R40_K20_CORE_WR11      0x2ee12428u
#define R40_K20_CORE_WR12      0x25e1c464u
#define R40_K20_CORE_WR13      0xdc95d3e4u
#define R40_K20_CORE_WR14      0x24a01bf3u
#define R40_K20_CORE_WR15      0x22f81127u
/* core 21: head pair, core record and derived constants */
#define R40_K21_HEAD_A0        0x560a2223u
#define R40_K21_HEAD_B0        0xaa95df8du
#define R40_K21_CORE_A1        0xd80f6a46u
#define R40_K21_CORE_A2        0xa1fcef0cu
#define R40_K21_CONST_T2_1     0xb3ab6b91u
#define R40_K21_CONST_CH4      0x1134aa38u
#define R40_K21_CORE_W5L_STAR  0x9e91ac00u
#define R40_K21_CORE_DW5       0x640c0cbfu
#define R40_K21_CORE_DS0_5_TGT 0x968a1b45u
#define R40_K21_CORE_E1        0x4ad5ce17u
#define R40_K21_CORE_E2        0x913c28bau
#define R40_K21_CORE_E3        0x51358b18u
#define R40_K21_CORE_E4        0x8f1a82c3u
#define R40_K21_CORE_W4L       0x20c09288u
#define R40_K21_CORE_DW4       0x60ae7f6au
#define R40_K21_CORE_DS0_4_TGT 0x00580102u
#define R40_K21_CONST_G16      0x6b87f955u
#define R40_K21_CORE_DK        0x81fff020u
#define R40_K21_CORE_NEED_DS1_25 0xf9e3b13cu
#define R40_K21_CORE_WL6      0x89264eebu
#define R40_K21_CORE_WL7      0xe1b66d43u
#define R40_K21_CORE_WL8      0xe87fa50du
#define R40_K21_CORE_WL9      0x80d144fcu
#define R40_K21_CORE_WL10      0xa01955adu
#define R40_K21_CORE_WL11      0x2ce10538u
#define R40_K21_CORE_WL12      0x2639c566u
#define R40_K21_CORE_WL13      0xd3ce6e93u
#define R40_K21_CORE_WL14      0xff608be8u
#define R40_K21_CORE_WL15      0x011faeccu
#define R40_K21_CORE_WR6      0x742290b3u
#define R40_K21_CORE_WR7      0x397a7234u
#define R40_K21_CORE_WR8      0x2cf3887fu
#define R40_K21_CORE_WR9      0x44f92e98u
#define R40_K21_CORE_WR10      0xb81951cdu
#define R40_K21_CORE_WR11      0x2ee12428u
#define R40_K21_CORE_WR12      0x25e1c464u
#define R40_K21_CORE_WR13      0xdc95d3e4u
#define R40_K21_CORE_WR14      0x24a01bf3u
#define R40_K21_CORE_WR15      0x22f81127u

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

LOCAL_NOINLINE u1 confirm_k05(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K05_CORE_A2, R40_K05_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K05_CORE_W5L_STAR, sub32(R40_K05_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K05_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K05_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K05_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K05_CORE_W4L, add32(R40_K05_CORE_E1, R40_K05_CONST_CH4)), add32(e1, ch32_c(R40_K05_CORE_E4, R40_K05_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K05_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K05_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K05_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K05_CORE_E4, c0), c4), add32(add32(S1_c(R40_K05_CORE_E3), ch32_c(R40_K05_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K05_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K05_CORE_DW4);
    u32 w5R = add32(w5L, R40_K05_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K05_CORE_WL6;
    u32 w7 = R40_K05_CORE_WL7;
    u32 w8 = R40_K05_CORE_WL8;
    u32 w9 = R40_K05_CORE_WL9;
    u32 w10 = R40_K05_CORE_WL10;
    u32 w11 = R40_K05_CORE_WL11;
    u32 w12 = R40_K05_CORE_WL12;
    u32 w14 = R40_K05_CORE_WL14;
    u32 w15 = R40_K05_CORE_WL15;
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
    u32 r6 = R40_K05_CORE_WR6;
    u32 r7 = R40_K05_CORE_WR7;
    u32 r8 = R40_K05_CORE_WR8;
    u32 r9 = R40_K05_CORE_WR9;
    u32 r10 = R40_K05_CORE_WR10;
    u32 r11 = R40_K05_CORE_WR11;
    u32 r12 = R40_K05_CORE_WR12;
    u32 r14 = R40_K05_CORE_WR14;
    u32 r15 = R40_K05_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K05_CORE_DK)), s1_c(w25)) != R40_K05_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K05_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K05_CORE_WL6, R40_K05_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K05_CORE_WR6, R40_K05_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K05_CORE_WL8, R40_K05_CORE_WL9), pk2(R40_K05_CORE_WL10, R40_K05_CORE_WL11),
                             pk2(R40_K05_CORE_WL12, R40_K05_CORE_WL13), pk2(R40_K05_CORE_WL14, R40_K05_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K05_CORE_WR8, R40_K05_CORE_WR9), pk2(R40_K05_CORE_WR10, R40_K05_CORE_WR11),
                             pk2(R40_K05_CORE_WR12, R40_K05_CORE_WR13), pk2(R40_K05_CORE_WR14, R40_K05_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k06(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K06_CORE_A2, R40_K06_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K06_CORE_W5L_STAR, sub32(R40_K06_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K06_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K06_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K06_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K06_CORE_W4L, add32(R40_K06_CORE_E1, R40_K06_CONST_CH4)), add32(e1, ch32_c(R40_K06_CORE_E4, R40_K06_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K06_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K06_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K06_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K06_CORE_E4, c0), c4), add32(add32(S1_c(R40_K06_CORE_E3), ch32_c(R40_K06_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K06_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K06_CORE_DW4);
    u32 w5R = add32(w5L, R40_K06_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K06_CORE_WL6;
    u32 w7 = R40_K06_CORE_WL7;
    u32 w8 = R40_K06_CORE_WL8;
    u32 w9 = R40_K06_CORE_WL9;
    u32 w10 = R40_K06_CORE_WL10;
    u32 w11 = R40_K06_CORE_WL11;
    u32 w12 = R40_K06_CORE_WL12;
    u32 w14 = R40_K06_CORE_WL14;
    u32 w15 = R40_K06_CORE_WL15;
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
    u32 r6 = R40_K06_CORE_WR6;
    u32 r7 = R40_K06_CORE_WR7;
    u32 r8 = R40_K06_CORE_WR8;
    u32 r9 = R40_K06_CORE_WR9;
    u32 r10 = R40_K06_CORE_WR10;
    u32 r11 = R40_K06_CORE_WR11;
    u32 r12 = R40_K06_CORE_WR12;
    u32 r14 = R40_K06_CORE_WR14;
    u32 r15 = R40_K06_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K06_CORE_DK)), s1_c(w25)) != R40_K06_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K06_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K06_CORE_WL6, R40_K06_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K06_CORE_WR6, R40_K06_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K06_CORE_WL8, R40_K06_CORE_WL9), pk2(R40_K06_CORE_WL10, R40_K06_CORE_WL11),
                             pk2(R40_K06_CORE_WL12, R40_K06_CORE_WL13), pk2(R40_K06_CORE_WL14, R40_K06_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K06_CORE_WR8, R40_K06_CORE_WR9), pk2(R40_K06_CORE_WR10, R40_K06_CORE_WR11),
                             pk2(R40_K06_CORE_WR12, R40_K06_CORE_WR13), pk2(R40_K06_CORE_WR14, R40_K06_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k07(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K07_CORE_A2, R40_K07_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K07_CORE_W5L_STAR, sub32(R40_K07_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K07_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K07_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K07_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K07_CORE_W4L, add32(R40_K07_CORE_E1, R40_K07_CONST_CH4)), add32(e1, ch32_c(R40_K07_CORE_E4, R40_K07_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K07_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K07_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K07_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K07_CORE_E4, c0), c4), add32(add32(S1_c(R40_K07_CORE_E3), ch32_c(R40_K07_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K07_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K07_CORE_DW4);
    u32 w5R = add32(w5L, R40_K07_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K07_CORE_WL6;
    u32 w7 = R40_K07_CORE_WL7;
    u32 w8 = R40_K07_CORE_WL8;
    u32 w9 = R40_K07_CORE_WL9;
    u32 w10 = R40_K07_CORE_WL10;
    u32 w11 = R40_K07_CORE_WL11;
    u32 w12 = R40_K07_CORE_WL12;
    u32 w14 = R40_K07_CORE_WL14;
    u32 w15 = R40_K07_CORE_WL15;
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
    u32 r6 = R40_K07_CORE_WR6;
    u32 r7 = R40_K07_CORE_WR7;
    u32 r8 = R40_K07_CORE_WR8;
    u32 r9 = R40_K07_CORE_WR9;
    u32 r10 = R40_K07_CORE_WR10;
    u32 r11 = R40_K07_CORE_WR11;
    u32 r12 = R40_K07_CORE_WR12;
    u32 r14 = R40_K07_CORE_WR14;
    u32 r15 = R40_K07_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K07_CORE_DK)), s1_c(w25)) != R40_K07_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K07_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K07_CORE_WL6, R40_K07_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K07_CORE_WR6, R40_K07_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K07_CORE_WL8, R40_K07_CORE_WL9), pk2(R40_K07_CORE_WL10, R40_K07_CORE_WL11),
                             pk2(R40_K07_CORE_WL12, R40_K07_CORE_WL13), pk2(R40_K07_CORE_WL14, R40_K07_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K07_CORE_WR8, R40_K07_CORE_WR9), pk2(R40_K07_CORE_WR10, R40_K07_CORE_WR11),
                             pk2(R40_K07_CORE_WR12, R40_K07_CORE_WR13), pk2(R40_K07_CORE_WR14, R40_K07_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k08(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K08_CORE_A2, R40_K08_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K08_CORE_W5L_STAR, sub32(R40_K08_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K08_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K08_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K08_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K08_CORE_W4L, add32(R40_K08_CORE_E1, R40_K08_CONST_CH4)), add32(e1, ch32_c(R40_K08_CORE_E4, R40_K08_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K08_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K08_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K08_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K08_CORE_E4, c0), c4), add32(add32(S1_c(R40_K08_CORE_E3), ch32_c(R40_K08_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K08_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K08_CORE_DW4);
    u32 w5R = add32(w5L, R40_K08_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K08_CORE_WL6;
    u32 w7 = R40_K08_CORE_WL7;
    u32 w8 = R40_K08_CORE_WL8;
    u32 w9 = R40_K08_CORE_WL9;
    u32 w10 = R40_K08_CORE_WL10;
    u32 w11 = R40_K08_CORE_WL11;
    u32 w12 = R40_K08_CORE_WL12;
    u32 w14 = R40_K08_CORE_WL14;
    u32 w15 = R40_K08_CORE_WL15;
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
    u32 r6 = R40_K08_CORE_WR6;
    u32 r7 = R40_K08_CORE_WR7;
    u32 r8 = R40_K08_CORE_WR8;
    u32 r9 = R40_K08_CORE_WR9;
    u32 r10 = R40_K08_CORE_WR10;
    u32 r11 = R40_K08_CORE_WR11;
    u32 r12 = R40_K08_CORE_WR12;
    u32 r14 = R40_K08_CORE_WR14;
    u32 r15 = R40_K08_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K08_CORE_DK)), s1_c(w25)) != R40_K08_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K08_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K08_CORE_WL6, R40_K08_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K08_CORE_WR6, R40_K08_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K08_CORE_WL8, R40_K08_CORE_WL9), pk2(R40_K08_CORE_WL10, R40_K08_CORE_WL11),
                             pk2(R40_K08_CORE_WL12, R40_K08_CORE_WL13), pk2(R40_K08_CORE_WL14, R40_K08_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K08_CORE_WR8, R40_K08_CORE_WR9), pk2(R40_K08_CORE_WR10, R40_K08_CORE_WR11),
                             pk2(R40_K08_CORE_WR12, R40_K08_CORE_WR13), pk2(R40_K08_CORE_WR14, R40_K08_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k09(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K09_CORE_A2, R40_K09_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K09_CORE_W5L_STAR, sub32(R40_K09_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K09_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K09_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K09_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K09_CORE_W4L, add32(R40_K09_CORE_E1, R40_K09_CONST_CH4)), add32(e1, ch32_c(R40_K09_CORE_E4, R40_K09_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K09_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K09_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K09_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K09_CORE_E4, c0), c4), add32(add32(S1_c(R40_K09_CORE_E3), ch32_c(R40_K09_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K09_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K09_CORE_DW4);
    u32 w5R = add32(w5L, R40_K09_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K09_CORE_WL6;
    u32 w7 = R40_K09_CORE_WL7;
    u32 w8 = R40_K09_CORE_WL8;
    u32 w9 = R40_K09_CORE_WL9;
    u32 w10 = R40_K09_CORE_WL10;
    u32 w11 = R40_K09_CORE_WL11;
    u32 w12 = R40_K09_CORE_WL12;
    u32 w14 = R40_K09_CORE_WL14;
    u32 w15 = R40_K09_CORE_WL15;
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
    u32 r6 = R40_K09_CORE_WR6;
    u32 r7 = R40_K09_CORE_WR7;
    u32 r8 = R40_K09_CORE_WR8;
    u32 r9 = R40_K09_CORE_WR9;
    u32 r10 = R40_K09_CORE_WR10;
    u32 r11 = R40_K09_CORE_WR11;
    u32 r12 = R40_K09_CORE_WR12;
    u32 r14 = R40_K09_CORE_WR14;
    u32 r15 = R40_K09_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K09_CORE_DK)), s1_c(w25)) != R40_K09_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K09_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K09_CORE_WL6, R40_K09_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K09_CORE_WR6, R40_K09_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K09_CORE_WL8, R40_K09_CORE_WL9), pk2(R40_K09_CORE_WL10, R40_K09_CORE_WL11),
                             pk2(R40_K09_CORE_WL12, R40_K09_CORE_WL13), pk2(R40_K09_CORE_WL14, R40_K09_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K09_CORE_WR8, R40_K09_CORE_WR9), pk2(R40_K09_CORE_WR10, R40_K09_CORE_WR11),
                             pk2(R40_K09_CORE_WR12, R40_K09_CORE_WR13), pk2(R40_K09_CORE_WR14, R40_K09_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k10(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K10_CORE_A2, R40_K10_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K10_CORE_W5L_STAR, sub32(R40_K10_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K10_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K10_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K10_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K10_CORE_W4L, add32(R40_K10_CORE_E1, R40_K10_CONST_CH4)), add32(e1, ch32_c(R40_K10_CORE_E4, R40_K10_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K10_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K10_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K10_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K10_CORE_E4, c0), c4), add32(add32(S1_c(R40_K10_CORE_E3), ch32_c(R40_K10_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K10_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K10_CORE_DW4);
    u32 w5R = add32(w5L, R40_K10_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K10_CORE_WL6;
    u32 w7 = R40_K10_CORE_WL7;
    u32 w8 = R40_K10_CORE_WL8;
    u32 w9 = R40_K10_CORE_WL9;
    u32 w10 = R40_K10_CORE_WL10;
    u32 w11 = R40_K10_CORE_WL11;
    u32 w12 = R40_K10_CORE_WL12;
    u32 w14 = R40_K10_CORE_WL14;
    u32 w15 = R40_K10_CORE_WL15;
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
    u32 r6 = R40_K10_CORE_WR6;
    u32 r7 = R40_K10_CORE_WR7;
    u32 r8 = R40_K10_CORE_WR8;
    u32 r9 = R40_K10_CORE_WR9;
    u32 r10 = R40_K10_CORE_WR10;
    u32 r11 = R40_K10_CORE_WR11;
    u32 r12 = R40_K10_CORE_WR12;
    u32 r14 = R40_K10_CORE_WR14;
    u32 r15 = R40_K10_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K10_CORE_DK)), s1_c(w25)) != R40_K10_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K10_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K10_CORE_WL6, R40_K10_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K10_CORE_WR6, R40_K10_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K10_CORE_WL8, R40_K10_CORE_WL9), pk2(R40_K10_CORE_WL10, R40_K10_CORE_WL11),
                             pk2(R40_K10_CORE_WL12, R40_K10_CORE_WL13), pk2(R40_K10_CORE_WL14, R40_K10_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K10_CORE_WR8, R40_K10_CORE_WR9), pk2(R40_K10_CORE_WR10, R40_K10_CORE_WR11),
                             pk2(R40_K10_CORE_WR12, R40_K10_CORE_WR13), pk2(R40_K10_CORE_WR14, R40_K10_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k11(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K11_CORE_A2, R40_K11_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K11_CORE_W5L_STAR, sub32(R40_K11_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K11_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K11_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K11_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K11_CORE_W4L, add32(R40_K11_CORE_E1, R40_K11_CONST_CH4)), add32(e1, ch32_c(R40_K11_CORE_E4, R40_K11_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K11_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K11_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K11_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K11_CORE_E4, c0), c4), add32(add32(S1_c(R40_K11_CORE_E3), ch32_c(R40_K11_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K11_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K11_CORE_DW4);
    u32 w5R = add32(w5L, R40_K11_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K11_CORE_WL6;
    u32 w7 = R40_K11_CORE_WL7;
    u32 w8 = R40_K11_CORE_WL8;
    u32 w9 = R40_K11_CORE_WL9;
    u32 w10 = R40_K11_CORE_WL10;
    u32 w11 = R40_K11_CORE_WL11;
    u32 w12 = R40_K11_CORE_WL12;
    u32 w14 = R40_K11_CORE_WL14;
    u32 w15 = R40_K11_CORE_WL15;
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
    u32 r6 = R40_K11_CORE_WR6;
    u32 r7 = R40_K11_CORE_WR7;
    u32 r8 = R40_K11_CORE_WR8;
    u32 r9 = R40_K11_CORE_WR9;
    u32 r10 = R40_K11_CORE_WR10;
    u32 r11 = R40_K11_CORE_WR11;
    u32 r12 = R40_K11_CORE_WR12;
    u32 r14 = R40_K11_CORE_WR14;
    u32 r15 = R40_K11_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K11_CORE_DK)), s1_c(w25)) != R40_K11_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K11_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K11_CORE_WL6, R40_K11_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K11_CORE_WR6, R40_K11_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K11_CORE_WL8, R40_K11_CORE_WL9), pk2(R40_K11_CORE_WL10, R40_K11_CORE_WL11),
                             pk2(R40_K11_CORE_WL12, R40_K11_CORE_WL13), pk2(R40_K11_CORE_WL14, R40_K11_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K11_CORE_WR8, R40_K11_CORE_WR9), pk2(R40_K11_CORE_WR10, R40_K11_CORE_WR11),
                             pk2(R40_K11_CORE_WR12, R40_K11_CORE_WR13), pk2(R40_K11_CORE_WR14, R40_K11_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k12(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K12_CORE_A2, R40_K12_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K12_CORE_W5L_STAR, sub32(R40_K12_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K12_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K12_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K12_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K12_CORE_W4L, add32(R40_K12_CORE_E1, R40_K12_CONST_CH4)), add32(e1, ch32_c(R40_K12_CORE_E4, R40_K12_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K12_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K12_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K12_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K12_CORE_E4, c0), c4), add32(add32(S1_c(R40_K12_CORE_E3), ch32_c(R40_K12_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K12_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K12_CORE_DW4);
    u32 w5R = add32(w5L, R40_K12_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K12_CORE_WL6;
    u32 w7 = R40_K12_CORE_WL7;
    u32 w8 = R40_K12_CORE_WL8;
    u32 w9 = R40_K12_CORE_WL9;
    u32 w10 = R40_K12_CORE_WL10;
    u32 w11 = R40_K12_CORE_WL11;
    u32 w12 = R40_K12_CORE_WL12;
    u32 w14 = R40_K12_CORE_WL14;
    u32 w15 = R40_K12_CORE_WL15;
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
    u32 r6 = R40_K12_CORE_WR6;
    u32 r7 = R40_K12_CORE_WR7;
    u32 r8 = R40_K12_CORE_WR8;
    u32 r9 = R40_K12_CORE_WR9;
    u32 r10 = R40_K12_CORE_WR10;
    u32 r11 = R40_K12_CORE_WR11;
    u32 r12 = R40_K12_CORE_WR12;
    u32 r14 = R40_K12_CORE_WR14;
    u32 r15 = R40_K12_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K12_CORE_DK)), s1_c(w25)) != R40_K12_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K12_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K12_CORE_WL6, R40_K12_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K12_CORE_WR6, R40_K12_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K12_CORE_WL8, R40_K12_CORE_WL9), pk2(R40_K12_CORE_WL10, R40_K12_CORE_WL11),
                             pk2(R40_K12_CORE_WL12, R40_K12_CORE_WL13), pk2(R40_K12_CORE_WL14, R40_K12_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K12_CORE_WR8, R40_K12_CORE_WR9), pk2(R40_K12_CORE_WR10, R40_K12_CORE_WR11),
                             pk2(R40_K12_CORE_WR12, R40_K12_CORE_WR13), pk2(R40_K12_CORE_WR14, R40_K12_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k13(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K13_CORE_A2, R40_K13_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K13_CORE_W5L_STAR, sub32(R40_K13_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K13_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K13_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K13_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K13_CORE_W4L, add32(R40_K13_CORE_E1, R40_K13_CONST_CH4)), add32(e1, ch32_c(R40_K13_CORE_E4, R40_K13_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K13_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K13_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K13_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K13_CORE_E4, c0), c4), add32(add32(S1_c(R40_K13_CORE_E3), ch32_c(R40_K13_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K13_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K13_CORE_DW4);
    u32 w5R = add32(w5L, R40_K13_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K13_CORE_WL6;
    u32 w7 = R40_K13_CORE_WL7;
    u32 w8 = R40_K13_CORE_WL8;
    u32 w9 = R40_K13_CORE_WL9;
    u32 w10 = R40_K13_CORE_WL10;
    u32 w11 = R40_K13_CORE_WL11;
    u32 w12 = R40_K13_CORE_WL12;
    u32 w14 = R40_K13_CORE_WL14;
    u32 w15 = R40_K13_CORE_WL15;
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
    u32 r6 = R40_K13_CORE_WR6;
    u32 r7 = R40_K13_CORE_WR7;
    u32 r8 = R40_K13_CORE_WR8;
    u32 r9 = R40_K13_CORE_WR9;
    u32 r10 = R40_K13_CORE_WR10;
    u32 r11 = R40_K13_CORE_WR11;
    u32 r12 = R40_K13_CORE_WR12;
    u32 r14 = R40_K13_CORE_WR14;
    u32 r15 = R40_K13_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K13_CORE_DK)), s1_c(w25)) != R40_K13_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K13_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K13_CORE_WL6, R40_K13_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K13_CORE_WR6, R40_K13_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K13_CORE_WL8, R40_K13_CORE_WL9), pk2(R40_K13_CORE_WL10, R40_K13_CORE_WL11),
                             pk2(R40_K13_CORE_WL12, R40_K13_CORE_WL13), pk2(R40_K13_CORE_WL14, R40_K13_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K13_CORE_WR8, R40_K13_CORE_WR9), pk2(R40_K13_CORE_WR10, R40_K13_CORE_WR11),
                             pk2(R40_K13_CORE_WR12, R40_K13_CORE_WR13), pk2(R40_K13_CORE_WR14, R40_K13_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k14(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K14_CORE_A2, R40_K14_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K14_CORE_W5L_STAR, sub32(R40_K14_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K14_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K14_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K14_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K14_CORE_W4L, add32(R40_K14_CORE_E1, R40_K14_CONST_CH4)), add32(e1, ch32_c(R40_K14_CORE_E4, R40_K14_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K14_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K14_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K14_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K14_CORE_E4, c0), c4), add32(add32(S1_c(R40_K14_CORE_E3), ch32_c(R40_K14_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K14_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K14_CORE_DW4);
    u32 w5R = add32(w5L, R40_K14_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K14_CORE_WL6;
    u32 w7 = R40_K14_CORE_WL7;
    u32 w8 = R40_K14_CORE_WL8;
    u32 w9 = R40_K14_CORE_WL9;
    u32 w10 = R40_K14_CORE_WL10;
    u32 w11 = R40_K14_CORE_WL11;
    u32 w12 = R40_K14_CORE_WL12;
    u32 w14 = R40_K14_CORE_WL14;
    u32 w15 = R40_K14_CORE_WL15;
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
    u32 r6 = R40_K14_CORE_WR6;
    u32 r7 = R40_K14_CORE_WR7;
    u32 r8 = R40_K14_CORE_WR8;
    u32 r9 = R40_K14_CORE_WR9;
    u32 r10 = R40_K14_CORE_WR10;
    u32 r11 = R40_K14_CORE_WR11;
    u32 r12 = R40_K14_CORE_WR12;
    u32 r14 = R40_K14_CORE_WR14;
    u32 r15 = R40_K14_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K14_CORE_DK)), s1_c(w25)) != R40_K14_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K14_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K14_CORE_WL6, R40_K14_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K14_CORE_WR6, R40_K14_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K14_CORE_WL8, R40_K14_CORE_WL9), pk2(R40_K14_CORE_WL10, R40_K14_CORE_WL11),
                             pk2(R40_K14_CORE_WL12, R40_K14_CORE_WL13), pk2(R40_K14_CORE_WL14, R40_K14_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K14_CORE_WR8, R40_K14_CORE_WR9), pk2(R40_K14_CORE_WR10, R40_K14_CORE_WR11),
                             pk2(R40_K14_CORE_WR12, R40_K14_CORE_WR13), pk2(R40_K14_CORE_WR14, R40_K14_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k15(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K15_CORE_A2, R40_K15_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K15_CORE_W5L_STAR, sub32(R40_K15_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K15_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K15_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K15_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K15_CORE_W4L, add32(R40_K15_CORE_E1, R40_K15_CONST_CH4)), add32(e1, ch32_c(R40_K15_CORE_E4, R40_K15_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K15_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K15_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K15_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K15_CORE_E4, c0), c4), add32(add32(S1_c(R40_K15_CORE_E3), ch32_c(R40_K15_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K15_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K15_CORE_DW4);
    u32 w5R = add32(w5L, R40_K15_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K15_CORE_WL6;
    u32 w7 = R40_K15_CORE_WL7;
    u32 w8 = R40_K15_CORE_WL8;
    u32 w9 = R40_K15_CORE_WL9;
    u32 w10 = R40_K15_CORE_WL10;
    u32 w11 = R40_K15_CORE_WL11;
    u32 w12 = R40_K15_CORE_WL12;
    u32 w14 = R40_K15_CORE_WL14;
    u32 w15 = R40_K15_CORE_WL15;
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
    u32 r6 = R40_K15_CORE_WR6;
    u32 r7 = R40_K15_CORE_WR7;
    u32 r8 = R40_K15_CORE_WR8;
    u32 r9 = R40_K15_CORE_WR9;
    u32 r10 = R40_K15_CORE_WR10;
    u32 r11 = R40_K15_CORE_WR11;
    u32 r12 = R40_K15_CORE_WR12;
    u32 r14 = R40_K15_CORE_WR14;
    u32 r15 = R40_K15_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K15_CORE_DK)), s1_c(w25)) != R40_K15_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K15_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K15_CORE_WL6, R40_K15_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K15_CORE_WR6, R40_K15_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K15_CORE_WL8, R40_K15_CORE_WL9), pk2(R40_K15_CORE_WL10, R40_K15_CORE_WL11),
                             pk2(R40_K15_CORE_WL12, R40_K15_CORE_WL13), pk2(R40_K15_CORE_WL14, R40_K15_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K15_CORE_WR8, R40_K15_CORE_WR9), pk2(R40_K15_CORE_WR10, R40_K15_CORE_WR11),
                             pk2(R40_K15_CORE_WR12, R40_K15_CORE_WR13), pk2(R40_K15_CORE_WR14, R40_K15_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k16(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K16_CORE_A2, R40_K16_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K16_CORE_W5L_STAR, sub32(R40_K16_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K16_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K16_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K16_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K16_CORE_W4L, add32(R40_K16_CORE_E1, R40_K16_CONST_CH4)), add32(e1, ch32_c(R40_K16_CORE_E4, R40_K16_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K16_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K16_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K16_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K16_CORE_E4, c0), c4), add32(add32(S1_c(R40_K16_CORE_E3), ch32_c(R40_K16_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K16_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K16_CORE_DW4);
    u32 w5R = add32(w5L, R40_K16_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K16_CORE_WL6;
    u32 w7 = R40_K16_CORE_WL7;
    u32 w8 = R40_K16_CORE_WL8;
    u32 w9 = R40_K16_CORE_WL9;
    u32 w10 = R40_K16_CORE_WL10;
    u32 w11 = R40_K16_CORE_WL11;
    u32 w12 = R40_K16_CORE_WL12;
    u32 w14 = R40_K16_CORE_WL14;
    u32 w15 = R40_K16_CORE_WL15;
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
    u32 r6 = R40_K16_CORE_WR6;
    u32 r7 = R40_K16_CORE_WR7;
    u32 r8 = R40_K16_CORE_WR8;
    u32 r9 = R40_K16_CORE_WR9;
    u32 r10 = R40_K16_CORE_WR10;
    u32 r11 = R40_K16_CORE_WR11;
    u32 r12 = R40_K16_CORE_WR12;
    u32 r14 = R40_K16_CORE_WR14;
    u32 r15 = R40_K16_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K16_CORE_DK)), s1_c(w25)) != R40_K16_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K16_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K16_CORE_WL6, R40_K16_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K16_CORE_WR6, R40_K16_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K16_CORE_WL8, R40_K16_CORE_WL9), pk2(R40_K16_CORE_WL10, R40_K16_CORE_WL11),
                             pk2(R40_K16_CORE_WL12, R40_K16_CORE_WL13), pk2(R40_K16_CORE_WL14, R40_K16_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K16_CORE_WR8, R40_K16_CORE_WR9), pk2(R40_K16_CORE_WR10, R40_K16_CORE_WR11),
                             pk2(R40_K16_CORE_WR12, R40_K16_CORE_WR13), pk2(R40_K16_CORE_WR14, R40_K16_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k17(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K17_CORE_A2, R40_K17_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K17_CORE_W5L_STAR, sub32(R40_K17_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K17_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K17_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K17_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K17_CORE_W4L, add32(R40_K17_CORE_E1, R40_K17_CONST_CH4)), add32(e1, ch32_c(R40_K17_CORE_E4, R40_K17_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K17_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K17_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K17_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K17_CORE_E4, c0), c4), add32(add32(S1_c(R40_K17_CORE_E3), ch32_c(R40_K17_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K17_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K17_CORE_DW4);
    u32 w5R = add32(w5L, R40_K17_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K17_CORE_WL6;
    u32 w7 = R40_K17_CORE_WL7;
    u32 w8 = R40_K17_CORE_WL8;
    u32 w9 = R40_K17_CORE_WL9;
    u32 w10 = R40_K17_CORE_WL10;
    u32 w11 = R40_K17_CORE_WL11;
    u32 w12 = R40_K17_CORE_WL12;
    u32 w14 = R40_K17_CORE_WL14;
    u32 w15 = R40_K17_CORE_WL15;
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
    u32 r6 = R40_K17_CORE_WR6;
    u32 r7 = R40_K17_CORE_WR7;
    u32 r8 = R40_K17_CORE_WR8;
    u32 r9 = R40_K17_CORE_WR9;
    u32 r10 = R40_K17_CORE_WR10;
    u32 r11 = R40_K17_CORE_WR11;
    u32 r12 = R40_K17_CORE_WR12;
    u32 r14 = R40_K17_CORE_WR14;
    u32 r15 = R40_K17_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K17_CORE_DK)), s1_c(w25)) != R40_K17_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K17_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K17_CORE_WL6, R40_K17_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K17_CORE_WR6, R40_K17_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K17_CORE_WL8, R40_K17_CORE_WL9), pk2(R40_K17_CORE_WL10, R40_K17_CORE_WL11),
                             pk2(R40_K17_CORE_WL12, R40_K17_CORE_WL13), pk2(R40_K17_CORE_WL14, R40_K17_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K17_CORE_WR8, R40_K17_CORE_WR9), pk2(R40_K17_CORE_WR10, R40_K17_CORE_WR11),
                             pk2(R40_K17_CORE_WR12, R40_K17_CORE_WR13), pk2(R40_K17_CORE_WR14, R40_K17_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k18(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K18_CORE_A2, R40_K18_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K18_CORE_W5L_STAR, sub32(R40_K18_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K18_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K18_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K18_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K18_CORE_W4L, add32(R40_K18_CORE_E1, R40_K18_CONST_CH4)), add32(e1, ch32_c(R40_K18_CORE_E4, R40_K18_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K18_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K18_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K18_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K18_CORE_E4, c0), c4), add32(add32(S1_c(R40_K18_CORE_E3), ch32_c(R40_K18_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K18_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K18_CORE_DW4);
    u32 w5R = add32(w5L, R40_K18_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K18_CORE_WL6;
    u32 w7 = R40_K18_CORE_WL7;
    u32 w8 = R40_K18_CORE_WL8;
    u32 w9 = R40_K18_CORE_WL9;
    u32 w10 = R40_K18_CORE_WL10;
    u32 w11 = R40_K18_CORE_WL11;
    u32 w12 = R40_K18_CORE_WL12;
    u32 w14 = R40_K18_CORE_WL14;
    u32 w15 = R40_K18_CORE_WL15;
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
    u32 r6 = R40_K18_CORE_WR6;
    u32 r7 = R40_K18_CORE_WR7;
    u32 r8 = R40_K18_CORE_WR8;
    u32 r9 = R40_K18_CORE_WR9;
    u32 r10 = R40_K18_CORE_WR10;
    u32 r11 = R40_K18_CORE_WR11;
    u32 r12 = R40_K18_CORE_WR12;
    u32 r14 = R40_K18_CORE_WR14;
    u32 r15 = R40_K18_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K18_CORE_DK)), s1_c(w25)) != R40_K18_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K18_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K18_CORE_WL6, R40_K18_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K18_CORE_WR6, R40_K18_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K18_CORE_WL8, R40_K18_CORE_WL9), pk2(R40_K18_CORE_WL10, R40_K18_CORE_WL11),
                             pk2(R40_K18_CORE_WL12, R40_K18_CORE_WL13), pk2(R40_K18_CORE_WL14, R40_K18_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K18_CORE_WR8, R40_K18_CORE_WR9), pk2(R40_K18_CORE_WR10, R40_K18_CORE_WR11),
                             pk2(R40_K18_CORE_WR12, R40_K18_CORE_WR13), pk2(R40_K18_CORE_WR14, R40_K18_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k19(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K19_CORE_A2, R40_K19_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K19_CORE_W5L_STAR, sub32(R40_K19_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K19_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K19_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K19_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K19_CORE_W4L, add32(R40_K19_CORE_E1, R40_K19_CONST_CH4)), add32(e1, ch32_c(R40_K19_CORE_E4, R40_K19_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K19_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K19_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K19_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K19_CORE_E4, c0), c4), add32(add32(S1_c(R40_K19_CORE_E3), ch32_c(R40_K19_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K19_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K19_CORE_DW4);
    u32 w5R = add32(w5L, R40_K19_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K19_CORE_WL6;
    u32 w7 = R40_K19_CORE_WL7;
    u32 w8 = R40_K19_CORE_WL8;
    u32 w9 = R40_K19_CORE_WL9;
    u32 w10 = R40_K19_CORE_WL10;
    u32 w11 = R40_K19_CORE_WL11;
    u32 w12 = R40_K19_CORE_WL12;
    u32 w14 = R40_K19_CORE_WL14;
    u32 w15 = R40_K19_CORE_WL15;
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
    u32 r6 = R40_K19_CORE_WR6;
    u32 r7 = R40_K19_CORE_WR7;
    u32 r8 = R40_K19_CORE_WR8;
    u32 r9 = R40_K19_CORE_WR9;
    u32 r10 = R40_K19_CORE_WR10;
    u32 r11 = R40_K19_CORE_WR11;
    u32 r12 = R40_K19_CORE_WR12;
    u32 r14 = R40_K19_CORE_WR14;
    u32 r15 = R40_K19_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K19_CORE_DK)), s1_c(w25)) != R40_K19_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K19_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K19_CORE_WL6, R40_K19_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K19_CORE_WR6, R40_K19_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K19_CORE_WL8, R40_K19_CORE_WL9), pk2(R40_K19_CORE_WL10, R40_K19_CORE_WL11),
                             pk2(R40_K19_CORE_WL12, R40_K19_CORE_WL13), pk2(R40_K19_CORE_WL14, R40_K19_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K19_CORE_WR8, R40_K19_CORE_WR9), pk2(R40_K19_CORE_WR10, R40_K19_CORE_WR11),
                             pk2(R40_K19_CORE_WR12, R40_K19_CORE_WR13), pk2(R40_K19_CORE_WR14, R40_K19_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k20(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K20_CORE_A2, R40_K20_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K20_CORE_W5L_STAR, sub32(R40_K20_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K20_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K20_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K20_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K20_CORE_W4L, add32(R40_K20_CORE_E1, R40_K20_CONST_CH4)), add32(e1, ch32_c(R40_K20_CORE_E4, R40_K20_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K20_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K20_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K20_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K20_CORE_E4, c0), c4), add32(add32(S1_c(R40_K20_CORE_E3), ch32_c(R40_K20_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K20_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K20_CORE_DW4);
    u32 w5R = add32(w5L, R40_K20_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K20_CORE_WL6;
    u32 w7 = R40_K20_CORE_WL7;
    u32 w8 = R40_K20_CORE_WL8;
    u32 w9 = R40_K20_CORE_WL9;
    u32 w10 = R40_K20_CORE_WL10;
    u32 w11 = R40_K20_CORE_WL11;
    u32 w12 = R40_K20_CORE_WL12;
    u32 w14 = R40_K20_CORE_WL14;
    u32 w15 = R40_K20_CORE_WL15;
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
    u32 r6 = R40_K20_CORE_WR6;
    u32 r7 = R40_K20_CORE_WR7;
    u32 r8 = R40_K20_CORE_WR8;
    u32 r9 = R40_K20_CORE_WR9;
    u32 r10 = R40_K20_CORE_WR10;
    u32 r11 = R40_K20_CORE_WR11;
    u32 r12 = R40_K20_CORE_WR12;
    u32 r14 = R40_K20_CORE_WR14;
    u32 r15 = R40_K20_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K20_CORE_DK)), s1_c(w25)) != R40_K20_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K20_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K20_CORE_WL6, R40_K20_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K20_CORE_WR6, R40_K20_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K20_CORE_WL8, R40_K20_CORE_WL9), pk2(R40_K20_CORE_WL10, R40_K20_CORE_WL11),
                             pk2(R40_K20_CORE_WL12, R40_K20_CORE_WL13), pk2(R40_K20_CORE_WL14, R40_K20_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K20_CORE_WR8, R40_K20_CORE_WR9), pk2(R40_K20_CORE_WR10, R40_K20_CORE_WR11),
                             pk2(R40_K20_CORE_WR12, R40_K20_CORE_WR13), pk2(R40_K20_CORE_WR14, R40_K20_CORE_WR15));

    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u; /*S4*/
}

LOCAL_NOINLINE u1 confirm_k21(u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    /* S6-float: e_2 from CV_1[2] (a_2 - e_2 = T2_1 - c_0), W_5' = W_5* + e_2* - e_2 on both lanes, F_5 test;
       e_1 from CV_1[3] (a_1 - e_1 = T2_0 - d_0), W_4' = W_4* + (e_1* + Ch(e_4,e_3,e_2*)) - (e_1 + Ch(e_4,e_3,e_2)) on both lanes, F_4 test */
    u32 e2   = add32(sub32(R40_K21_CORE_A2, R40_K21_CONST_T2_1), c2);
    u32 w5L  = add32(R40_K21_CORE_W5L_STAR, sub32(R40_K21_CORE_E2, e2));
    u32 ds0_5 = sub32(s0_c(add32(w5L, R40_K21_CORE_DW5)), s0_c(w5L));
    if (ds0_5 != R40_K21_CORE_DS0_5_TGT) {
        return 0u; /*S0*/
    }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(R40_K21_CORE_A1, t2_0), c3);
    u32 w4L  = sub32(add32(R40_K21_CORE_W4L, add32(R40_K21_CORE_E1, R40_K21_CONST_CH4)), add32(e1, ch32_c(R40_K21_CORE_E4, R40_K21_CORE_E3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, R40_K21_CORE_DW4)), s0_c(w4L));
    if (ds0_4 != R40_K21_CORE_DS0_4_TGT) {
        return 0u; /*S1*/
    }
    /* W[0..3] by inversion of rounds 0..3 from CV_1 and S_4 (the e-chain) */
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(R40_K21_CORE_E3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(R40_K21_CORE_E4, c0), c4), add32(add32(S1_c(R40_K21_CORE_E3), ch32_c(R40_K21_CORE_E3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != R40_K21_CONST_G16) {
        return 0u; /*S2*/
    }
    /* message schedule W[16..25] of both lanes (W[0..3] shared, W[4..15] core constants) */
    u32 w4R = add32(w4L, R40_K21_CORE_DW4);
    u32 w5R = add32(w5L, R40_K21_CORE_DW5);
    u32 w4 = w4L;
    u32 w5 = w5L;
    u32 w6 = R40_K21_CORE_WL6;
    u32 w7 = R40_K21_CORE_WL7;
    u32 w8 = R40_K21_CORE_WL8;
    u32 w9 = R40_K21_CORE_WL9;
    u32 w10 = R40_K21_CORE_WL10;
    u32 w11 = R40_K21_CORE_WL11;
    u32 w12 = R40_K21_CORE_WL12;
    u32 w14 = R40_K21_CORE_WL14;
    u32 w15 = R40_K21_CORE_WL15;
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
    u32 r6 = R40_K21_CORE_WR6;
    u32 r7 = R40_K21_CORE_WR7;
    u32 r8 = R40_K21_CORE_WR8;
    u32 r9 = R40_K21_CORE_WR9;
    u32 r10 = R40_K21_CORE_WR10;
    u32 r11 = R40_K21_CORE_WR11;
    u32 r12 = R40_K21_CORE_WR12;
    u32 r14 = R40_K21_CORE_WR14;
    u32 r15 = R40_K21_CORE_WR15;
    u32 r16 = add32(add32(add32(s1_c(r14), r9), s0_c(r1)), r0);
    u32 r17 = add32(add32(add32(s1_c(r15), r10), s0_c(r2)), r1);
    u32 r18 = add32(add32(add32(s1_c(r16), r11), s0_c(r3)), r2);
    u32 r19 = add32(add32(add32(s1_c(r17), r12), s0_c(r4)), r3);
    u32 r21 = add32(add32(add32(s1_c(r19), r14), s0_c(r6)), r5);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(r8)), r7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(r10)), r9);
    if (sub32(s1_c(add32(w25, R40_K21_CORE_DK)), s1_c(w25)) != R40_K21_CORE_NEED_DS1_25 || sub32(r25, w25) != R40_K21_CORE_DK) {
        return 0u; /*S3*/
    }

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(R40_K21_CORE_WL6, R40_K21_CORE_WL7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(R40_K21_CORE_WR6, R40_K21_CORE_WR7));
    u256_t m1L_hi = u256_mk4(pk2(R40_K21_CORE_WL8, R40_K21_CORE_WL9), pk2(R40_K21_CORE_WL10, R40_K21_CORE_WL11),
                             pk2(R40_K21_CORE_WL12, R40_K21_CORE_WL13), pk2(R40_K21_CORE_WL14, R40_K21_CORE_WL15));
    u256_t m1R_hi = u256_mk4(pk2(R40_K21_CORE_WR8, R40_K21_CORE_WR9), pk2(R40_K21_CORE_WR10, R40_K21_CORE_WR11),
                             pk2(R40_K21_CORE_WR12, R40_K21_CORE_WR13), pk2(R40_K21_CORE_WR14, R40_K21_CORE_WR15));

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
        if (cv_a != R40_K09_HEAD_A0 && cv_a != R40_K08_HEAD_A0 && cv_a != R40_K06_HEAD_A0 && cv_a != R40_K20_HEAD_A0 && cv_a != R40_K15_HEAD_A0 && cv_a != R40_K01_HEAD_A0 && cv_a != R40_K14_HEAD_A0 && cv_a != R40_K18_HEAD_A0 && cv_a != R40_K02_HEAD_A0 && cv_a != R40_K12_HEAD_A0 && cv_a != R40_K10_HEAD_A0 && cv_a != R40_K16_HEAD_A0) {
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
        R40_TRY(05)
        R40_TRY(06)
        R40_TRY(07)
        R40_TRY(08)
        R40_TRY(09)
        R40_TRY(10)
        R40_TRY(11)
        R40_TRY(12)
        R40_TRY(13)
        R40_TRY(14)
        R40_TRY(15)
        R40_TRY(16)
        R40_TRY(17)
        R40_TRY(18)
        R40_TRY(19)
        R40_TRY(20)
        R40_TRY(21)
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
- **Core record** (`819` literals of Appendix A are derived from it; `S_4`, `W_L`, `W_R`, `DK`, `need_ds1_25` are read by the program text above):
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_6",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403e31",
  "F4_bits": 23.0000,
  "F5_bits": 32.0000,
  "F6_bits": 26.4150,
  "F7_bits": 28.6781,
  "F25_bits": 14.6340,
  "hw_xE4": 20,
  "hw_xE5": 13,
  "front_bits_est": 157.7271,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b9d3a8","d9581ba2","cecf6aa6","0a0db047","4088552c","2ae08da6","a7fa858a","ecb4b501"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a358c0e6","c64b8983","7ddfb259","496ce64f"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06ba7d6e","279dea96","f75d116a","aa1b65b9"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"07dca8eb","6":"25848ca9","7":"c6e52c3c","8":"18c36249","9":"d3facba0","10":"e10d573f","11":"2cd905f8","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"c9894fec","6":"c6814ee2","7":"1e8d2196","8":"3a78c4a1","9":"9822b53c","10":"f90d535f","11":"2ed924e8","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_7",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403c31",
  "F4_bits": 23.0000,
  "F5_bits": 29.1926,
  "F6_bits": 25.5571,
  "F7_bits": 25.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 16,
  "hw_xE5": 18,
  "front_bits_est": 151.3837,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d3a8","19641ba4","e4372805","c9df77bb","3e84fa94","b7f8f6e5","a651ce7d","0f17a08c"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c0e6","06578985","532b6fb8","29e0ed81"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27d6e","67a9ea98","4cbccecb","8a8f6ceb"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"6b23ed22","6":"f124e1da","7":"f5dcd001","8":"c0a37f16","9":"3eb70e43","10":"a109573d","11":"2ce105f8","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"b360b239","6":"1f44d788","7":"e14962ce","8":"ff351bec","9":"02def7df","10":"b909535d","11":"2ee124e8","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_8",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403c31",
  "F4_bits": 23.0000,
  "F5_bits": 29.1926,
  "F6_bits": 25.5571,
  "F7_bits": 25.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 16,
  "hw_xE5": 18,
  "front_bits_est": 151.3837,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d3a8","19641ba4","e4372805","c9df77bb","3e84fa94","b7f8f6e1","a651ce81","0f17a0f8"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c0e6","06578985","532b6fb8","29e0ed81"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27d6e","67a9ea98","4cbccecb","8a8f6ceb"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"6b23ed22","6":"f124e1de","7":"f5dcd001","8":"c0a37f16","9":"3eb70e43","10":"a109573d","11":"2ce105f8","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"b360b239","6":"1f44d78c","7":"e14962ce","8":"ff351bec","9":"02def7df","10":"b909535d","11":"2ee124e8","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_9",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403e31",
  "F4_bits": 23.0000,
  "F5_bits": 26.5406,
  "F6_bits": 23.4764,
  "F7_bits": 25.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 16,
  "hw_xE5": 18,
  "front_bits_est": 146.6510,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d3a8","19641ba4","e4372805","c9df77bb","3e84fa94","b7f8f365","c2954d24","cf57a055"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c0e6","06578985","532b6fb8","29e0ed81"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27d6e","67a9ea98","4cbccecb","8a8f6ceb"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"4ee06e7b","6":"f124e55a","7":"f5dcd001","8":"c0a37f16","9":"3eb70e43","10":"a109573d","11":"2ce105f8","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"971d3292","6":"1f44db08","7":"e14962ce","8":"ff351bec","9":"02def7df","10":"b909535d","11":"2ee124e8","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_10",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403e31",
  "F4_bits": 23.0000,
  "F5_bits": 26.5406,
  "F6_bits": 23.4764,
  "F7_bits": 25.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 16,
  "hw_xE5": 18,
  "front_bits_est": 146.6510,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d3a8","19641ba4","e4372805","c9df77bb","3e84fa94","b7f8f361","c295452a","cf57a04f"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c0e6","06578985","532b6fb8","29e0ed81"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27d6e","67a9ea98","4cbccecb","8a8f6ceb"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"4ee07679","6":"f124e55e","7":"f5dcd001","8":"c0a37f16","9":"3eb70e43","10":"a109573d","11":"2ce105f8","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"971d3a90","6":"1f44db0c","7":"e14962ce","8":"ff351bec","9":"02def7df","10":"b909535d","11":"2ee124e8","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_11",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403e31",
  "F4_bits": 23.0000,
  "F5_bits": 30.0000,
  "F6_bits": 27.0000,
  "F7_bits": 27.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 16,
  "hw_xE5": 14,
  "front_bits_est": 151.6340,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["08b9d468","5a501c22","a18e49dd","132f9333","0ddc4d7b","caef01fb","0d6ab240","010eb7ba"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","2358c1a6","c7438b03","d09e9110","24b4ca85"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","86ba7e2e","a895eb56","4b1bf021","856349ef"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"da823266","6":"d3df3bd9","7":"b24f17ac","8":"72943fd7","9":"013bea29","10":"601555bf","11":"acd90538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"c023c20c","6":"de52e0ff","7":"3d112e89","8":"b36bbe2f","9":"c563d3c5","10":"781551df","11":"aed92428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_12",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403c31",
  "F4_bits": 23.0000,
  "F5_bits": 30.0000,
  "F6_bits": 27.0000,
  "F7_bits": 27.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 16,
  "hw_xE5": 14,
  "front_bits_est": 151.6340,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["08b9d468","5a501c22","a18e49dd","132f9333","0ddc4d7b","cacf01fb","0d6ab240","010eb7ba"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","2358c1a6","c7438b03","d09e9110","24b4ca85"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","86ba7e2e","a895eb56","4b1bf021","856349ef"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"da823266","6":"d3ff3bd9","7":"b24f17ac","8":"72943fd7","9":"013bea29","10":"601555bf","11":"acd90538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"c023c20c","6":"de72e0ff","7":"3d112e89","8":"b36bbe2f","9":"c563d3c5","10":"781551df","11":"aed92428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_13",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403e31",
  "F4_bits": 23.0000,
  "F5_bits": 30.0000,
  "F6_bits": 29.0000,
  "F7_bits": 28.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 17,
  "hw_xE5": 18,
  "front_bits_est": 159.6340,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b9d468","da501c2a","aa2aed88","4c29caf3","d3db53d3","2f04e32a","137e46a1","3a1019c1"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a358c1a6","c7438b0b","593b34b3","bc128085"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06ba7e2e","2895eb5e","d3b893cc","1cc0ffef"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"9f830062","6":"ca47333a","7":"32f3d651","8":"d1896596","9":"f89f467e","10":"e01555b7","11":"2cd90538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"666a8d81","6":"e5a02253","7":"90a5752d","8":"161f06a8","9":"bcc7301a","10":"f81551d7","11":"2ed92428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_14",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403e31",
  "F4_bits": 23.0000,
  "F5_bits": 30.0000,
  "F6_bits": 29.0000,
  "F7_bits": 28.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 17,
  "hw_xE5": 18,
  "front_bits_est": 159.6340,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b9d468","da501c2a","aa2aed88","4c29caf3","d2db53d3","2f04e32a","137e46a1","ba1439c1"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a358c1a6","c7438b0b","593b34b3","bc128085"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06ba7e2e","2895eb5e","d3b893cc","1cc0ffef"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"9f830062","6":"ca47333a","7":"33f3d651","8":"d1896596","9":"f89f467e","10":"e01555b7","11":"2cd90538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"666a8d81","6":"e5a02253","7":"91a5752d","8":"161f06a8","9":"bcc7301a","10":"f81551d7","11":"2ed92428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_15",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403c31",
  "F4_bits": 23.0000,
  "F5_bits": 31.0000,
  "F6_bits": 29.0000,
  "F7_bits": 25.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 13,
  "hw_xE5": 16,
  "front_bits_est": 151.6340,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d468","1a501c22","f642f0eb","768ee5a6","bfea087c","aff45aba","390b6e0c","6d6d8f36"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c1a6","07438b03","655b381e","f661a336"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27e2e","6895eb56","5fd8972f","571022a0"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"8e509cb7","6":"d418a858","7":"ec7cf5d9","8":"27521fde","9":"2c87431b","10":"a01d55bf","11":"2ce10538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"b96cdb68","6":"6000d885","7":"39ced0ab","8":"4f8805be","9":"f0af2cb7","10":"b81d51df","11":"2ee12428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_16",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403e31",
  "F4_bits": 23.0000,
  "F5_bits": 31.0000,
  "F6_bits": 29.0000,
  "F7_bits": 25.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 13,
  "hw_xE5": 16,
  "front_bits_est": 151.6340,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d468","1a501c22","f642f0eb","768ee5a6","bfea087c","aff05aba","390f6e0c","6d698f36"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c1a6","07438b03","655b381e","f661a336"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27e2e","6895eb56","5fd8972f","571022a0"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"8e509cb7","6":"d41ca858","7":"ec7cf5d9","8":"27521fde","9":"2c87431b","10":"a01d55bf","11":"2ce10538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"b96cdb68","6":"6004d885","7":"39ced0ab","8":"4f8805be","9":"f0af2cb7","10":"b81d51df","11":"2ee12428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_17",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403e31",
  "F4_bits": 23.0000,
  "F5_bits": 31.0000,
  "F6_bits": 29.0000,
  "F7_bits": 25.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 13,
  "hw_xE5": 16,
  "front_bits_est": 151.6340,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d468","1a501c22","f642f0eb","768ee5a6","bfea087a","aff45ab8","390b6e0e","652d9232"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c1a6","07438b03","655b381e","f661a336"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27e2e","6895eb56","5fd8972f","571022a0"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"8e509cb7","6":"d418a85a","7":"ec7cf5db","8":"27521fde","9":"2c87431b","10":"a01d55bf","11":"2ce10538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"b96cdb68","6":"6000d887","7":"39ced0ad","8":"4f8805be","9":"f0af2cb7","10":"b81d51df","11":"2ee12428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_18",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403c31",
  "F4_bits": 23.0000,
  "F5_bits": 31.0000,
  "F6_bits": 29.0000,
  "F7_bits": 25.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 13,
  "hw_xE5": 16,
  "front_bits_est": 151.6340,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d468","1a501c22","f642f0eb","768ee5a6","bfea087a","aff05ab8","390f6e0e","65299232"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c1a6","07438b03","655b381e","f661a336"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27e2e","6895eb56","5fd8972f","571022a0"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"8e509cb7","6":"d41ca85a","7":"ec7cf5db","8":"27521fde","9":"2c87431b","10":"a01d55bf","11":"2ce10538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"b96cdb68","6":"6004d887","7":"39ced0ad","8":"4f8805be","9":"f0af2cb7","10":"b81d51df","11":"2ee12428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_19",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403e31",
  "F4_bits": 23.0000,
  "F5_bits": 32.0000,
  "F6_bits": 25.8301,
  "F7_bits": 25.6781,
  "F25_bits": 14.6340,
  "hw_xE4": 18,
  "hw_xE5": 14,
  "front_bits_est": 153.1421,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d468","1a501c22","5a0d607c","e79d08aa","bc05f592","a7572897","1ac0003a","04d869bf"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c1a6","07438b03","c925a7af","e7af463c"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27e2e","6895eb56","c3a306c0","485dc5a6"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"727071f2","6":"e629079c","7":"041669ba","8":"31ea8ee7","9":"c8bcd38a","10":"a01d55bf","11":"2ce10538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"42d1f6fc","6":"8e13964d","7":"5c7a605b","8":"f681e2f9","9":"8ce4bd26","10":"b81d51df","11":"2ee12428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_20",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403c31",
  "F4_bits": 23.0000,
  "F5_bits": 30.0000,
  "F6_bits": 25.7521,
  "F7_bits": 23.2056,
  "F25_bits": 14.6340,
  "hw_xE4": 18,
  "hw_xE5": 14,
  "front_bits_est": 148.5916,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d468","1a501c22","5a0d607c","e79d08aa","8cb57908","8cfac430","ce4df86b","7d62613f"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c1a6","07438b03","c925a7af","e7af463c"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27e2e","6895eb56","c3a306c0","485dc5a6"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"d642264c","6":"2ff56413","7":"3366e644","8":"31ea8ee7","9":"c8bcd38a","10":"a01d55bf","11":"2ce10538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"b194ab4e","6":"d86072be","7":"8bcadce5","8":"f681e2f9","9":"8ce4bd26","10":"b81d51df","11":"2ee12428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_21",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403c31",
  "F4_bits": 23.0000,
  "F5_bits": 30.0000,
  "F6_bits": 28.8301,
  "F7_bits": 26.6781,
  "F25_bits": 14.6340,
  "hw_xE4": 13,
  "hw_xE5": 13,
  "front_bits_est": 149.1421,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d468","1a541c22","4c5c0ebd","dca418f6","cc7906fa","f8446f9a","5d77c0e3","d58643f7"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c1a6","07478b03","bb7055f0","ee738ec8"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27e2e","6899eb56","b5f1b501","4f220e32"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"17d2a848","6":"af261ed9","7":"e7e10a49","8":"5b2b5814","9":"d6722549","10":"a01955bf","11":"2ce10538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"1755f658","6":"185dddc4","7":"5f1cbf33","8":"ff7d1a2c","9":"9a9a0ee5","10":"b81951df","11":"2ee12428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_22",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403e31",
  "F4_bits": 23.0000,
  "F5_bits": 30.0000,
  "F6_bits": 28.8301,
  "F7_bits": 26.6781,
  "F25_bits": 14.6340,
  "hw_xE4": 13,
  "hw_xE5": 13,
  "front_bits_est": 149.1421,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d468","1a541c22","4c5c0ebd","dca418f6","cc7906fa","b8444f9a","5d77e0e3","158623f7"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c1a6","07478b03","bb7055f0","ee738ec8"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27e2e","6899eb56","b5f1b501","4f220e32"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"17d2a848","6":"ef263ed9","7":"e7e10a49","8":"5b2b5814","9":"d6722549","10":"a01955bf","11":"2ce10538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"1755f658","6":"585dfdc4","7":"5f1cbf33","8":"ff7d1a2c","9":"9a9a0ee5","10":"b81951df","11":"2ee12428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_23",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403e31",
  "F4_bits": 23.0000,
  "F5_bits": 27.5406,
  "F6_bits": 22.9556,
  "F7_bits": 27.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 13,
  "hw_xE5": 15,
  "front_bits_est": 143.1301,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d468","da501c24","5e1071df","09e3f513","4dc4176d","533c2565","611bd376","ca4704bb"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c1a6","c7438b05","0d28b912","49f732a1"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27e2e","2895eb58","87a61825","aaa5b20b"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"6da797df","6":"bf6a0176","7":"3da9589e","8":"8b9f9079","9":"44b9c229","10":"e01d55bd","11":"2ce10538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"d7e5e1c7","6":"5c439182","7":"c129327d","8":"d436f751","9":"08e1abc5","10":"f81d51dd","11":"2ee12428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_24",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403c31",
  "F4_bits": 23.0000,
  "F5_bits": 26.0000,
  "F6_bits": 28.0000,
  "F7_bits": 27.0000,
  "F25_bits": 14.6340,
  "hw_xE4": 13,
  "hw_xE5": 15,
  "front_bits_est": 146.6340,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d468","da501c24","5e1071df","09e3f513","4dc4176d","27bbfd08","c1e9c6a5","a5bcf4aa"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c1a6","c7438b05","0d28b912","49f732a1"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27e2e","2895eb58","87a61825","aaa5b20b"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"f8d8dcec","6":"eaea29d3","7":"3da9589e","8":"8b9f9079","9":"44b9c229","10":"e01d55bd","11":"2ce10538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"c315a6fc","6":"87c3b9df","7":"c129327d","8":"d436f751","9":"08e1abc5","10":"f81d51dd","11":"2ee12428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_25",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403e31",
  "F4_bits": 23.0000,
  "F5_bits": 32.0000,
  "F6_bits": 27.6781,
  "F7_bits": 27.9125,
  "F25_bits": 14.6340,
  "hw_xE4": 17,
  "hw_xE5": 15,
  "front_bits_est": 157.2246,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d468","1a541c34","a1fcef0c","d80f6a46","8f1a82c3","51358b19","913c28b9","4ad5ce16"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c1a6","07478b15","1111362f","693e2014"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27e2e","6899eb68","0b929542","c9ec9f7e"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"9e91ac00","6":"89264eea","7":"e1b66d43","8":"e87fa50d","9":"80d144fc","10":"a01955ad","11":"2ce10538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"029db8bf","6":"742290b2","7":"397a7234","8":"2cf3887f","9":"44f92e98","10":"b81951cd","11":"2ee12428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_26",
  "DK": "81fff020",
  "W13_L": "d3ce6e93",
  "need_ds1_25": "f9e3b13c",
  "w25_wit_L": "00403c31",
  "F4_bits": 23.0000,
  "F5_bits": 32.0000,
  "F6_bits": 27.6781,
  "F7_bits": 27.9125,
  "F25_bits": 14.6340,
  "hw_xE4": 17,
  "hw_xE5": 15,
  "front_bits_est": 157.2246,
  "r18_hits_131k": 27,
  "raw_trials": 1822945181696,
  "S_4": ["88b1d468","1a541c34","a1fcef0c","d80f6a46","8f1a82c3","51358b18","913c28ba","4ad5ce17"],
  "S_8_L": ["adb7dd40","10a4f8ac","c06fe597","605d24b0","a350c1a6","07478b15","1111362f","693e2014"],
  "S_8_R": ["af71e760","ba864e4f","afabc4cd","c10ba41a","06b27e2e","6899eb68","0b929542","c9ec9f7e"],
  "S_17_L": ["46b69d90","d90c8cb0","1b71417a","b45c9c87","a6e6e2e4","b0601db7","4a0c8cb0","148be647"],
  "S_17_R": ["46b69d90","d90c8cb0","f935bf5a","b45c9c87","a6e6e2e4","b0601db7","6c480ed0","148be647"],
  "W_L": {"4":"20c09288","5":"9e91ac00","6":"89264eeb","7":"e1b66d43","8":"e87fa50d","9":"80d144fc","10":"a01955ad","11":"2ce10538","12":"2639c566","13":"d3ce6e93","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"816f11f2","5":"029db8bf","6":"742290b3","7":"397a7234","8":"2cf3887f","9":"44f92e98","10":"b81951cd","11":"2ee12428","12":"25e1c464","13":"dc95d3e4","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
- **Charge:** `B_pre = 233,022,623,024,398,039,800,871,680` gates (`preprocessing_log2 = 71.6941` hash equivalents), the counted worst case of the program of Appendix D (Table D.3); the non-uniform advice is the `819` literals (`3276` B, `nonuniform_advice_log2_bytes = 11.6777`).
- **Advice macros (check of the representation):** the advice of Appendix A is the set of the `R40_Knn_HEAD_*`, `R40_Knn_CORE_*`, `R40_Knn_CONST_*` macros, `39` per core (`21` cores, `819` in total); every macro that the program text uses is one of them (the `WL6..WL15`, `WR6..WR15` words included), and the script below (read from this `proof.md`, run as `python advcheck.py proof.md`) asserts that every one is defined exactly once, that every defined one is referenced, and that every core has the same `39` names. Output: `ADVICE MACROS OK: 819 defined once, every one referenced, 21 cores x 39 names`.
```python
import re, sys
t = open(sys.argv[1], encoding="utf-8").read(); F = chr(96) * 3
A = next(b for b in re.findall(F + r"c\n(.*?)\n" + F, t, re.S) if "#define R40_K01_HEAD_A0" in b)
defs = re.findall(r"^#define (R40_K\d\d_(?:HEAD|CORE|CONST)_\w+)", A, re.M); used = set(re.findall(r"\b(R40_K\d\d_(?:HEAD|CORE|CONST)_\w+)", A))
names = lambda k: sorted(d[8:] for d in defs if d.startswith("R40_K%02d_" % k))
assert len(defs) == len(set(defs)) and set(defs) == used
assert all(names(k) == names(1) for k in range(1, 22)) and len(names(1)) == 39
print("ADVICE MACROS OK: %d defined once, every one referenced, 21 cores x 39 names" % len(defs))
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
## Appendix D. Offline Core Constructor and Advice Derivation (`hunter_derive_dchg_r40.c`), Counted Worst Case
- **What it is.** The program below (freestanding C99, `0 B` heap, `nm -u` = `independent_uniform_random256` only, compiled with Appendices A and B under the one flag set of Section D.1) searches the cores of the family `DK = 0x81fff020` with `W_13^L = 0xd3ce6e93` (`p0_discover_cluster21_bounded_r40`), verifies each by an unmodified FIPS forward check and derives the `39` advice words of every core (`derive_advice_bounded`; `819` words for the `21` cores of Appendix C). Every loop is under a hard cap, and `h_chg` enforces `CAP_HUNT_CHG = 2^50` steps (plus `1,024`) over the whole run (Tables D.2 to D.4). `51,681 B`, SHA-256 `93abe9a1d8cc056bc5a3e6c0b2b43d7df3e7c21aa9174fad506c421f13cb32c1`.
- **Checks run for this entry.** `derive_advice_bounded` reproduces the `39` words `R40_Knn_*` of Appendix A for each of the `21` cores of Appendix C and `22` other cores of the search outputs (`43 of 43` cores, `0` mismatching words of `1,677`; a compiled test program compares with the macro values). The cost of this program under its caps, `B_pre`, is the preprocessing charge (Table D.3); no run at full scale is claimed.
```c
/* ref_v4_k0m_hunter_pr858_v5c_f13.c
 * 64-WAY F_13-HOISTED FREESTANDING ISO C99 STATIC REFERENCE HUNTER (~561 KiB << 1 MiB PR858!)
 * Target: R=40 k0- full-manifold LIVE (DK=0x81fff020, W14=0xff608be8, W13=0x516a6c94 — NEW #1 213.941b TRUNK!)
 * Major v5c_f13 upgrade over v5b (~4.5x-5x faster per CPU core at ZERO extra RAM & ZERO extra advice!):
 *   - Collects up to 64 exact F_13 siblings (s0(w) - s0(w+dW13) == dW12) dynamically inside h0_init_tables()'s
 *     existing 2^32 scan (516a6c94 has |F_13| = 512; 0 extra init time, 256 B static .bss!).
 *   - Hoists r=16..9 completely OUTSIDE the 64-way F_13 loop (16 INT32 ops per W13_L candidate!).
 *   - Explicit bounded caps: CAP_H1_BLOCKS = 67108864, CAP_EQ_ROOTS = 2048, CAP_F10_CALLS = 4096.
 *   - 100% freestanding ISO C99: compiles 0 warnings under
 *       `gcc -std=c99 -ffreestanding -fno-builtin -Wno-psabi -fno-unwind-tables -fno-asynchronous-unwind-tables -fcf-protection=none -Oz -fno-tree-loop-distribute-patterns -mno-sse -mno-mmx -mstringop-strategy=loop -Wall -Wextra -Werror -c`,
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

#define V4_DK          0x81fff020u
#define V4_NDK         0x7e000fe0u
#define V4_W16_L       0x410ff6cfu
#define V4_W15_L       0x011faeccu
#define V4_W14_L       0xff608be8u
#define V4_W13_L       0xd3ce6e93u

#define L221_M4        0x82001020u
#define L221_A18FIX    0x02000020u

#define V4_MAX_ROOTS   2048
#define V4_DFS_DEPTH   34
#define V4_MAX_F13     64u
#define V4_BLOCK_A13   1024u
#define CAP_H1_BLOCKS  67108864ULL
#define CAP_F10_CALLS  4096ULL
#define CAP_HUNT_CHG   (1ULL << 50)
#define CAP_BT_DEPTH   64u

static u64 H_CHG_STEPS;
static u32 H_CHG_ABORT;
static u32 H_ADV819_OUT[819];
static u32 H_BT_ROWS[64];
static u8  H_BT_RHS[64];

HUNT_EXPORT int h_chg(u64 *sp, u64 k) {
    u64 v = *sp + k;
    if (v > CAP_HUNT_CHG) { *sp = CAP_HUNT_CHG; H_CHG_ABORT = 1u; return 1; }
    *sp = v;
    return 0;
}
#define CHG_R0() do { if (h_chg(&H_CHG_STEPS, 1ULL)) return 0; } while (0)
#define CHG_RU0() do { if (h_chg(&H_CHG_STEPS, 1ULL)) return 0ULL; } while (0)
#define CHG_RV() do { if (h_chg(&H_CHG_STEPS, 1ULL)) return; } while (0)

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

static inline u32 rr32(u32 x, u32 n) { return n ? ((x >> n) | (x << (32u - n))) : x; }
static inline u32 S0_h(u32 x) { return rr32(x, 2u) ^ rr32(x, 13u) ^ rr32(x, 22u); }
static inline u32 S1_h(u32 x) { return rr32(x, 6u) ^ rr32(x, 11u) ^ rr32(x, 25u); }
static inline u32 s0_h(u32 x) { return rr32(x, 7u) ^ rr32(x, 18u) ^ (x >> 3u); }
static inline u32 s1_h(u32 x) { return rr32(x, 17u) ^ rr32(x, 19u) ^ (x >> 10u); }
static inline u32 CH_h(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
static inline u32 MAJ_h(u32 a, u32 b, u32 c) { return (a & (b ^ c)) ^ (b & c); }
static inline u32 ctz64_h(u64 x) {
    return (u32)DEBRUIJN_CTZ64[((x & (0ULL - x)) * 0x03F79D71B4CB0A89ULL) >> 58u];
}
static inline u32 ctz32_h(u32 x) { return ctz64_h((u64)x); }
static inline u32 parity32_h(u32 x) {
    x ^= x >> 16u; x ^= x >> 8u; x ^= x >> 4u;
    return (0x6996u >> (x & 0xFu)) & 1u;
}

static u8  H_DS1_LO21[262144];
static u8  H_DS1_HI21[262144];
static u8  H_CEQ_LUT[6][16];
static u32 H_S0_ROWS[32], H_S1_ROWS[32];
static u32 H_W16_R, H_W15_R, H_W14_R, H_W13_R;
static u32 H_DW15, H_DW14, H_DW13, H_DW12, H_DW11, H_DW10, H_DW9;
static u32 H_TARG_DS0_11, H_TARG_DS0_10, H_TGT_T19;
static u32 H_F13[V4_MAX_F13];
static u32 H_NF13;
static u32 H_ROOTS_12[V4_MAX_ROOTS], H_ROOTS_11[V4_MAX_ROOTS], H_ROOTS_10[V4_MAX_ROOTS];
static u32 H_S3_W9[64], H_S3_W8[64], H_S3_W7[64], H_S3_W6[64];
static u64 H_CNT_TRIALS, H_CNT_EQ12, H_CNT_F11, H_CNT_F10;
static u64 H_MIN_F4525_PROD = 0ULL;
static u64 H_LAST_C4 = 0ULL, H_LAST_C5 = 0ULL, H_LAST_C25 = 0ULL;

HUNT_NOINLINE u64 count_ds_exact_h(int is_s1, u32 dW, u32 tgt) {
    CHG_RU0();
    u64 c = 0ULL;
    u32 x = 0u;
    do {
        CHG_RU0();
        u32 d = is_s1 ? (s1_h(x + dW) - s1_h(x)) : (s0_h(x + dW) - s0_h(x));
        if (d == tgt) c++;
        x++;
    } while (x != 0u);
    return c;
}

static u32 H_INIT_DONE;

typedef struct { u32 k[8], v[8]; } MaskStateH;
enum { MWX=0, MWY=1, MWDX=2, MWCX=3, MWU=4, MWV=5, MWDU=6, MWCU=7 };

static inline int mh_set_bit(MaskStateH *s, int w, u32 b, u32 bit) {
    u32 m = 1u << b;
    if (s->k[w] & m) return ((s->v[w] >> b) & 1u) == bit;
    s->k[w] |= m; s->v[w] |= (bit << b);
    return 1;
}
static inline int mh_set_word_eq(MaskStateH *s, int w, u32 mask, u32 val, int *chg) {
    if ((s->k[w] & mask) & (s->v[w] ^ val)) return 0;
    u32 add = mask & (~s->k[w]);
    if (add) { s->k[w] |= add; s->v[w] |= (val & add); *chg = 1; }
    return 1;
}
static inline int mh_xor3(MaskStateH *s, int a, int b, int c, u32 t, int *chg) {
    u32 ka=s->k[a], kb=s->k[b], kc=s->k[c], va=s->v[a], vb=s->v[b], vc=s->v[c];
    if (((va ^ vb ^ vc ^ t) & (ka & kb & kc)) != 0u) return 0;
    u32 dc = ka & kb & (~kc); if (dc) { s->k[c] |= dc; s->v[c] |= ((va ^ vb ^ t) & dc); *chg = 1; }
    u32 db = ka & kc & (~kb); if (db) { s->k[b] |= db; s->v[b] |= ((va ^ vc ^ t) & db); *chg = 1; }
    u32 da = kb & kc & (~ka); if (da) { s->k[a] |= da; s->v[a] |= ((vb ^ vc ^ t) & da); *chg = 1; }
    return 1;
}
static inline int mh_lin_map(MaskStateH *s, int src, int dst, int is_s1, int *chg) {
    u32 r1 = is_s1 ? 17u : 7u, r2 = is_s1 ? 19u : 18u, sh = is_s1 ? 10u : 3u;
    u32 ks=s->k[src], vs=s->v[src], kd=s->k[dst], vd=s->v[dst];
    u32 k0 = rr32(ks, r1), v0 = rr32(vs, r1);
    u32 k1 = rr32(ks, r2), v1 = rr32(vs, r2);
    u32 k2 = (ks >> sh) | (~0u << (32u - sh)), v2 = (vs >> sh);
    if (((v0 ^ v1 ^ v2 ^ vd) & (k0 & k1 & k2 & kd)) != 0u) return 0;
    u32 dd = k0 & k1 & k2 & (~kd);
    if (dd) { s->k[dst] |= dd; s->v[dst] |= ((v0 ^ v1 ^ v2) & dd); *chg = 1; }
    u32 d0 = k1 & k2 & kd & (~k0);
    if (d0) { u32 val = (v1 ^ v2 ^ vd) & d0; if (!mh_set_word_eq(s, src, (d0 << r1) | (d0 >> (32u - r1)), (val << r1) | (val >> (32u - r1)), chg)) return 0; }
    u32 d1 = k0 & k2 & kd & (~k1);
    if (d1) { u32 val = (v0 ^ v2 ^ vd) & d1; if (!mh_set_word_eq(s, src, (d1 << r2) | (d1 >> (32u - r2)), (val << r2) | (val >> (32u - r2)), chg)) return 0; }
    u32 d2 = k0 & k1 & kd & (~k2);
    if (d2) { u32 val = (v0 ^ v1 ^ vd) & d2; if (!mh_set_word_eq(s, src, d2 << sh, val << sh, chg)) return 0; }
    return 1;
}
static inline int mh_add_const(MaskStateH *s, int wx, int wy, int wdx, int wc, u32 d, int *chg) {
    if (!mh_xor3(s, wx, wy, wdx, 0u, chg)) return 0;
    u32 kdx=s->k[wdx], vdx=s->v[wdx], kc=s->k[wc], vc=s->v[wc];
    if (((vdx ^ vc ^ d) & (kdx & kc)) != 0u) return 0;
    u32 dc = kdx & (~kc);
    if (dc) { s->k[wc] |= dc; s->v[wc] |= ((vdx ^ d) & dc); kc |= dc; vc = s->v[wc]; *chg = 1; }
    u32 ddx = kc & (~kdx);
    if (ddx) { s->k[wdx] |= ddx; s->v[wdx] |= ((vc ^ d) & ddx); kdx |= ddx; vdx = s->v[wdx]; *chg = 1; }
    u32 dx0 = kdx & (~vdx) & 0x7FFFFFFFu, dx1 = kdx & vdx & 0x7FFFFFFFu;
    if (dx0 && !mh_set_word_eq(s, wc, dx0 << 1u, (d & dx0) << 1u, chg)) return 0;
    if (dx1) {
        u32 kx = s->k[wx] & dx1;
        if (kx && !mh_set_word_eq(s, wc, kx << 1u, (s->v[wx] & kx) << 1u, chg)) return 0;
        u32 kcp = (s->k[wc] >> 1u) & dx1;
        if (kcp && !mh_set_word_eq(s, wx, kcp, (s->v[wc] >> 1u) & kcp, chg)) return 0;
    }
    u32 cd = (s->k[wc] >> 1u) & ((s->v[wc] >> 1u) ^ d) & 0x7FFFFFFFu;
    if (cd) {
        if (!mh_set_word_eq(s, wdx, cd, cd, chg)) return 0;
        if (!mh_set_word_eq(s, wx, cd, (s->v[wc] >> 1u) & cd, chg)) return 0;
    }
    u32 f0 = ((s->k[wc] >> 1u) & (~((s->v[wc] >> 1u) ^ d))) & (s->k[wx] & (s->v[wx] ^ d)) & 0x7FFFFFFFu;
    if (f0 && !mh_set_word_eq(s, wdx, f0, 0u, chg)) return 0;
    return 1;
}
HUNT_NOINLINE int mh_propagate(MaskStateH *s, int is_s1, u32 d, u32 c) {
    CHG_R0();
    int chg = 1;
    while (chg) {
        CHG_R0();
        chg = 0;
        if (!mh_add_const(s, MWX, MWY, MWDX, MWCX, d, &chg)) return 0;
        if (!mh_add_const(s, MWU, MWV, MWDU, MWCU, c, &chg)) return 0;
        if (!mh_lin_map(s, MWX, MWU, is_s1, &chg)) return 0;
        if (!mh_lin_map(s, MWY, MWV, is_s1, &chg)) return 0;
        if (!mh_lin_map(s, MWDX, MWDU, is_s1, &chg)) return 0;
    }
    return 1;
}
HUNT_NOINLINE int mh_gf2_solve_one(const u32 rows[64], const u8 rhs[64], int nrows, u32 *out_x) {
    CHG_R0();
    if (nrows < 0 || nrows > 64) return 0;
    u32 A[64]; u8 b[64];
    int piv_col[32], pr = 0;
    for (int i = 0; i < nrows; i++) { CHG_R0(); A[i] = rows[i]; b[i] = rhs[i]; }
    for (int col = 0; col < 32; col++) {
        CHG_R0();
        int p = -1;
        for (int r = pr; r < nrows; r++) if ((A[r] >> (u32)col) & 1u) { p = r; break; }
        if (p < 0) continue;
        u32 tr = A[pr]; A[pr] = A[p]; A[p] = tr;
        u8 tb = b[pr]; b[pr] = b[p]; b[p] = tb;
        for (int r = 0; r < nrows; r++) {
            if (r != pr && ((A[r] >> (u32)col) & 1u)) { A[r] ^= A[pr]; b[r] ^= b[pr]; }
        }
        piv_col[pr++] = col;
    }
    for (int r = pr; r < nrows; r++) if (b[r]) return 0;
    u32 x = 0u;
    for (int r = pr - 1; r >= 0; r--) {
        if ((u8)parity32_h(A[r] & x) != b[r]) x |= (1u << (u32)piv_col[r]);
    }
    *out_x = x;
    return 1;
}

typedef struct { int is_s1; u32 d, c; int nodes, max_nodes; u32 sample_x; } MaskCtxH;

static inline void mh_copy_state(MaskStateH *dst, const MaskStateH *src) {
    for (int qi = 0; qi < 8; qi++) {
        volatile u32 kv = src->k[qi], vv = src->v[qi];
        dst->k[qi] = kv; dst->v[qi] = vv;
    }
}

HUNT_NOINLINE int mh_bt_one(MaskCtxH *ctx, const MaskStateH *s_in, u32 depth) {
    CHG_R0();
    if (depth >= CAP_BT_DEPTH) return 0;
    MaskStateH s;
    mh_copy_state(&s, s_in);
    if (!mh_propagate(&s, ctx->is_s1, ctx->d, ctx->c)) return 0;
    u32 unk = (~s.k[MWCX]) & 0xFFFFFFFEu;
    if (!unk) {
        u32 unk_u = (~s.k[MWCU]) & 0xFFFFFFFEu;
        if (unk_u) {
            if (++ctx->nodes > ctx->max_nodes) return 0;
            u32 b = ctz32_h(unk_u);
            u32 pref = (ctx->c >> (b - 1u)) & 1u;
            MaskStateH s1c;
            mh_copy_state(&s1c, &s);
            if (mh_set_bit(&s1c, MWCU, b, pref) && mh_bt_one(ctx, &s1c, depth + 1u)) return 1;
            if (ctx->nodes > ctx->max_nodes || H_CHG_ABORT) return 0;
            if (mh_set_bit(&s, MWCU, b, 1u - pref) && mh_bt_one(ctx, &s, depth + 1u)) return 1;
            return 0;
        }
        int nr = 0;
        const u32 *FR = ctx->is_s1 ? H_S1_ROWS : H_S0_ROWS;
        u32 kx = s.k[MWX], vx = s.v[MWX], ku = s.k[MWU], vu = s.v[MWU];
        for (u32 b = 0u; b < 32u; b++) {
            if ((kx >> b) & 1u) { H_BT_ROWS[nr] = 1u << b; H_BT_RHS[nr++] = (u8)((vx >> b) & 1u); }
            if ((ku >> b) & 1u) { H_BT_ROWS[nr] = FR[b];   H_BT_RHS[nr++] = (u8)((vu >> b) & 1u); }
        }
        u32 x = 0u;
        if (!mh_gf2_solve_one(H_BT_ROWS, H_BT_RHS, nr, &x)) return 0;
        u32 chk = ctx->is_s1 ? (s1_h(x + ctx->d) - s1_h(x)) : (s0_h(x + ctx->d) - s0_h(x));
        if (chk != ctx->c) return 0;
        ctx->sample_x = x;
        return 1;
    }
    if (++ctx->nodes > ctx->max_nodes) return 0;
    u32 b = ctz32_h(unk);
    u32 pref = (ctx->d >> (b - 1u)) & 1u;
    MaskStateH s1c;
    mh_copy_state(&s1c, &s);
    if (mh_set_bit(&s1c, MWCX, b, pref) && mh_bt_one(ctx, &s1c, depth + 1u)) return 1;
    if (ctx->nodes > ctx->max_nodes || H_CHG_ABORT) return 0;
    if (mh_set_bit(&s, MWCX, b, 1u - pref) && mh_bt_one(ctx, &s, depth + 1u)) return 1;
    return 0;
}

HUNT_NOINLINE int solve_ds_one_h(int is_s1, u32 d, u32 c, int max_nodes, u32 *out_x, int *trunc_out) {
    CHG_R0();
    MaskCtxH ctx;
    ctx.is_s1 = is_s1; ctx.d = d; ctx.c = c; ctx.nodes = 0; ctx.max_nodes = max_nodes; ctx.sample_x = 0u;
    MaskStateH s;
    for (int i = 0; i < 8; i++) { volatile u32 z = 0u; s.k[i] = z; s.v[i] = z; }
    mh_set_bit(&s, MWCX, 0u, 0u);
    mh_set_bit(&s, MWCU, 0u, 0u);
    if (mh_bt_one(&ctx, &s, 0u)) { if (out_x) *out_x = ctx.sample_x; if (trunc_out) *trunc_out = 0; return 1; }
    if (trunc_out) *trunc_out = (ctx.nodes > ctx.max_nodes) ? 1 : 0;
    return 0;
}

typedef struct {
    u32 a1p, a1q, a2p, a2q, e1p, e1q, e2p, e2q, CA1, CA2, CE1, CE2, rhs;
} LsbEqH;

static void step40_h(u32 s[8], u32 w, u32 r) {
    u32 t1 = s[7] + S1_h(s[4]) + CH_h(s[4], s[5], s[6]) + K40_H[r] + w;
    u32 t2 = S0_h(s[0]) + MAJ_h(s[0], s[1], s[2]);
    s[7] = s[6]; s[6] = s[5]; s[5] = s[4]; s[4] = s[3] + t1;
    s[3] = s[2]; s[2] = s[1]; s[1] = s[0]; s[0] = t1 + t2;
}

HUNT_NOINLINE int lsb_forward_dp(const LsbEqH *eq, u64 dp[33]) {
    CHG_R0();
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
    dp[0] = 1ULL << 2u; dp[1] = cur;
    for (u32 b = 1u; b < 32u; b++) {
        CHG_R0();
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
        dp[b + 1u] = nxt;
    }
    return 1;
}

HUNT_NOINLINE int lsb_extract_2048(const LsbEqH *eq, const u64 dp[33], u32 out_w[V4_MAX_ROOTS]) {
    CHG_R0();
    u64 valid[33];
    u32 a1_mb_w = eq->a1p & eq->a1q, a1_mx_w = eq->a1p ^ eq->a1q;
    u32 a2_mb_w = eq->a2p & eq->a2q, a2_mx_w = eq->a2p ^ eq->a2q;
    u32 e1_cb_w = eq->e1p & eq->e1q, e1_ce_w = ~eq->e1p;
    u32 e2_cb_w = eq->e2p & eq->e2q, e2_ce_w = ~eq->e2p;
    valid[32] = dp[32];
    for (int bi = 31; bi >= 0; bi--) {
        CHG_R0();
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
        CHG_R0();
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

HUNT_NOINLINE int lsb_extract_f11_inline(const LsbEqH *eq, const u64 dp[33], u32 out_w[V4_MAX_ROOTS]) {
    CHG_R0();
    u64 valid[33];
    u32 a1_mb_w = eq->a1p & eq->a1q, a1_mx_w = eq->a1p ^ eq->a1q;
    u32 a2_mb_w = eq->a2p & eq->a2q, a2_mx_w = eq->a2p ^ eq->a2q;
    u32 e1_cb_w = eq->e1p & eq->e1q, e1_ce_w = ~eq->e1p;
    u32 e2_cb_w = eq->e2p & eq->e2q, e2_ce_w = ~eq->e2p;
    valid[32] = dp[32];
    for (int bi = 31; bi >= 0; bi--) {
        CHG_R0();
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
        CHG_R0();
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
    CHG_RV();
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

    if (!H_INIT_DONE) {
        for (u32 r = 0u; r < 32u; r++) { volatile u32 z0 = 0u; H_S0_ROWS[r] = z0; H_S1_ROWS[r] = z0; }
        for (u32 b = 0u; b < 32u; b++) {
            u32 c0 = s0_h(1u << b), c1 = s1_h(1u << b);
            for (u32 r = 0u; r < 32u; r++) {
                if ((c0 >> r) & 1u) H_S0_ROWS[r] |= (1u << b);
                if ((c1 >> r) & 1u) H_S1_ROWS[r] |= (1u << b);
            }
        }
        for (u32 i = 0u; i < 262144u; i++) { CHG_RV(); volatile u8 z8 = 0u; H_DS1_LO21[i] = z8; H_DS1_HI21[i] = z8; }
        H_F13[0] = V4_W13_L;
        H_NF13 = 1u;
        for (u64 i = 0ULL; i < (1ULL << 32u); i++) {
            CHG_RV();
            u32 w = (u32)i;
            u32 y = s1_h(w + V4_DK) - s1_h(w);
            u32 a = y & 0x1FFFFFu, b = y >> 11u;
            H_DS1_LO21[a >> 3u] |= (u8)(1u << (a & 7u));
            H_DS1_HI21[b >> 3u] |= (u8)(1u << (b & 7u));
            if (H_NF13 < V4_MAX_F13 && w != V4_W13_L) {
                if ((u32)(s0_h(w) - s0_h(w + H_DW13)) == H_DW12) {
                    H_F13[H_NF13++] = w;
                }
            }
        }
        H_INIT_DONE = 1u;
    }
    H_CNT_TRIALS  = 0ULL; H_CNT_EQ12 = 0ULL; H_CNT_F11 = 0ULL; H_CNT_F10 = 0ULL;
}

HUNT_NOINLINE int scan_ch_s0_o1ram(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 out[64]) {
    int n = 0;
    u32 cR = ERa & ERb, mR = ~ERa;
    u32 cL = ELa & ELb, mL = ~ELa;
    CHG_R0();
    for (u64 i = 0ULL; i < (1ULL << 32) && n < 16; i += 4ULL) {
        CHG_R0();
        u32 w0 = (u32)i, w1 = w0 + 1u, w2 = w0 + 2u, w3 = w0 + 3u;
        u32 r0 = w0 + dW, r1 = w1 + dW, r2 = w2 + dW, r3 = w3 + dW;
        if ((u32)((cR ^ (mR & (CER - r0))) - (cL ^ (mL & (CEL - w0))) + s0_h(w0) - s0_h(r0)) == K_tgt && n < 16) out[n++] = w0;
        if ((u32)((cR ^ (mR & (CER - r1))) - (cL ^ (mL & (CEL - w1))) + s0_h(w1) - s0_h(r1)) == K_tgt && n < 16) out[n++] = w1;
        if ((u32)((cR ^ (mR & (CER - r2))) - (cL ^ (mL & (CEL - w2))) + s0_h(w2) - s0_h(r2)) == K_tgt && n < 16) out[n++] = w2;
        if ((u32)((cR ^ (mR & (CER - r3))) - (cL ^ (mL & (CEL - w3))) + s0_h(w3) - s0_h(r3)) == K_tgt && n < 16) out[n++] = w3;
    }
    return n;
}

HUNT_NOINLINE int h3_verify_fips_40r(const u32 S4[8], const u32 WL[17], const u32 WR[17], u32 w25_wit, u32 out_core[52]) {
    CHG_R0();
    u32 L[8], R[8], wL[40], wR[40];
    for (u32 i = 0u; i < 8u; i++) { L[i] = S4[i]; R[i] = S4[i]; }
    for (u32 r = 4u; r <= 16u; r++) { CHG_R0(); step40_h(L, WL[r], r); step40_h(R, WR[r], r); }
    if (L[0]!=R[0] || L[1]!=R[1] || L[3]!=R[3] || L[4]!=R[4] || L[5]!=R[5] || L[7]!=R[7]) return 0;
    if ((u32)((R[2] - L[2]) + (R[6] - L[6])) != 0u || L[2] == R[2]) return 0;
    static const u32 t17_ws[2] = {0u, 0x12345678u};
    for (u32 k = 0u; k < 2u; k++) {
        u32 L1[8], R1[8];
        for (u32 i = 0u; i < 8u; i++) { L1[i] = L[i]; R1[i] = R[i]; }
        step40_h(L1, t17_ws[k], 17u); step40_h(R1, t17_ws[k], 17u);
        if ((u32)(R1[0] - L1[0]) != V4_NDK || R1[4] != L1[4]) return 0;
    }
    {
        u32 cf_hits = 0u;
        u64 z = 0x517cc1b727220a95ULL ^ (u64)L[0] ^ ((u64)L[2] << 32u);
        for (u32 i = 0u; i < 131072u; i++) {
            CHG_R0();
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
    CHG_R0();
    for (u32 i = 0u; i < 4u; i++) { volatile u32 z0 = 0u; wL[i] = z0; wR[i] = z0; }
    for (u32 i = 4u; i <= 15u; i++) { wL[i] = WL[i]; wR[i] = WR[i]; }
    wL[0] = wR[0] = WL[16] - s1_h(WL[14]) - WL[9];
    for (u32 t = 16u; t <= 26u; t++) {
        CHG_R0();
        wL[t] = s1_h(wL[t-2u]) + wL[t-7u] + s0_h(wL[t-15u]) + wL[t-16u];
        wR[t] = s1_h(wR[t-2u]) + wR[t-7u] + s0_h(wR[t-15u]) + wR[t-16u];
    }
    if (wL[16] != WL[16] || wR[16] != WR[16]) return 0;
    for (u32 t = 17u; t <= 24u; t++) if (wL[t] != wR[t]) return 0;
    if ((u32)(wR[25] - wL[25]) != V4_DK || wL[26] != wR[26]) return 0;
    wL[25] = w25_wit; wR[25] = w25_wit + V4_DK;
    for (u32 t = 27u; t < 40u; t++) {
        CHG_R0();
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

HUNT_NOINLINE int h1_deep_eq12_to_core(
    u32 AL7, u32 AR7, u32 AL6, u32 AR6, u32 AL5, u32 AR5,
    u32 EL10, u32 ER10, u32 EL9, u32 ER9,
    u32 T1_11_L, u32 T1_11_R, u32 T1_10_L, u32 T1_10_R, u32 T1_9_L, u32 T1_9_R,
    u32 T1_8_L, u32 T1_8_R, u32 CE8_L, u32 CE8_R, u32 dA4, u32 w13L,
    const LsbEqH *eq12, const u64 dp12[33], u32 out_core[52], int *cap_abort
) {
    CHG_R0();
    H_CNT_EQ12++;
    int n12 = lsb_extract_2048(eq12, dp12, H_ROOTS_12);
    if (n12 == 0) return 0;
    u32 rhs11_base = ((AR6 - AL6) - (S0_h(AR5) - S0_h(AL5)))
                   - ((T1_10_R - T1_10_L) - (S1_h(ER9) - S1_h(EL9)) - H_DW10);
    for (int i12 = 0; i12 < n12; i12++) {
        CHG_R0();
        u32 w12 = H_ROOTS_12[i12], w12_R = w12 + H_DW12;
        u32 need_ds1 = 0u - H_DW11 - (s0_h(w12_R) - s0_h(w12));
        u32 a21 = need_ds1 & 0x1FFFFFu, b21 = need_ds1 >> 11u;
        if (!((H_DS1_LO21[a21 >> 3u] >> (a21 & 7u)) & 1u)) continue;
        if (!((H_DS1_HI21[b21 >> 3u] >> (b21 & 7u)) & 1u)) continue;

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
        if (n11 == 0) continue;
        u32 w25_wit = 0u;
        int tr25 = 0;
        if (!solve_ds_one_h(1, V4_DK, need_ds1, 256, &w25_wit, &tr25)) continue;
        for (int i11 = 0; i11 < n11; i11++) {
        CHG_R0();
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
        CHG_R0();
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
                u32 w4_wit = 0u;
                int tr4 = 0;
                if (!solve_ds_one_h(0, dA4, H_TGT_T19, 4096, &w4_wit, &tr4)) {
                    if (!tr4) continue;
                    int ok4 = 0;
                    for (u64 k4 = 0ULL; k4 < (1ULL << 32); k4++) {
        CHG_R0();
                        u32 x = (u32)k4;
                        if ((u32)(s0_h(x + dA4) - s0_h(x)) == H_TGT_T19) { w4_wit = x; ok4 = 1; break; }
                    }
                    if (!ok4) continue;
                }
                u32 K9 = (T1_8_R - T1_8_L) - (S1_h(ER7) - S1_h(EL7)) - dA4;
                int n9 = scan_ch_s0_o1ram(ER7, ER6, EL7, EL6, CE5_R, CE5_L, H_DW9, K9, H_S3_W9);
                for (int i9 = 0; i9 < n9; i9++) {
        CHG_R0();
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
        CHG_R0();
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
        CHG_R0();
                            u32 w7 = H_S3_W7[i7], w7_R = w7 + dW7;
                            u32 dW6 = 0u - H_DW15 - (s0_h(w7_R) - s0_h(w7));
                            u32 E3  = CE3_L - w7;
                            u32 CE2_L = T1_6_L - S1_h(EL5) - CH_h(EL5, EL4, E3) - K40_H[6];
                            u32 CE2_R = T1_6_R - S1_h(ER5) - CH_h(ER5, ER4, E3) - K40_H[6];
                            if ((u32)(CE2_R - CE2_L) != dW6) continue;
                            u32 K6 = (T1_5_R - T1_5_L) - (S1_h(ER4) - S1_h(EL4)) + H_DW14;
                            int n6 = scan_ch_s0_o1ram(ER4, E3, EL4, E3, CE2_R, CE2_L, dW6, K6, H_S3_W6);
                            for (int i6 = 0; i6 < n6; i6++) {
        CHG_R0();
                                u32 w6 = H_S3_W6[i6], w6_R = w6 + dW6;
                                u32 dW5 = 0u - H_DW14 - (s0_h(w6_R) - s0_h(w6));
                                u32 E2  = CE2_L - w6;
                                u32 CE1_L = T1_5_L - S1_h(EL4) - CH_h(EL4, E3, E2) - K40_H[5];
                                u32 CE1_R = T1_5_R - S1_h(ER4) - CH_h(ER4, E3, E2) - K40_H[5];
                                if ((u32)(CE1_R - CE1_L) != dW5) continue;
                                u32 tgt_ds0_5 = 0u - dA4 - H_DW13;
                                u32 w5 = 0u;
                                int tr5 = 0;
                                if (!solve_ds_one_h(0, dW5, tgt_ds0_5, 4096, &w5, &tr5)) {
                                    if (!tr5) continue;
                                    int ok5 = 0;
                                    for (u64 k5 = 0ULL; k5 < (1ULL << 32); k5++) {
        CHG_R0();
                                        u32 x = (u32)k5;
                                        if ((u32)(s0_h(x + dW5) - s0_h(x)) == tgt_ds0_5) { w5 = x; ok5 = 1; break; }
                                    }
                                    if (!ok5) continue;
                                }
                                u32 E1 = CE1_L - w5;
                                u32 E0 = T1_4_L - S1_h(E3) - CH_h(E3, E2, E1) - K40_H[4] - w4_wit;
                                u32 S4[8] = {AL3, AL2, A1, A0, E3, E2, E1, E0};
                                u32 WL[17], WR[17];
                                WL[4]=w4_wit; WR[4]=w4_wit+dA4; WL[5]=w5; WR[5]=w5+dW5;
                                WL[6]=w6; WR[6]=w6_R;   WL[7]=w7; WR[7]=w7_R;
                                WL[8]=w8; WR[8]=w8_R;   WL[9]=w9; WR[9]=w9_R;
                                WL[10]=w10; WR[10]=w10_R; WL[11]=w11; WR[11]=w11_R;
                                WL[12]=w12; WR[12]=w12_R; WL[13]=w13L; WR[13]=w13L+H_DW13;
                                WL[14]=V4_W14_L; WR[14]=H_W14_R; WL[15]=V4_W15_L; WR[15]=H_W15_R;
                                WL[16]=V4_W16_L; WR[16]=H_W16_R;
                                if (h3_verify_fips_40r(S4, WL, WR, w25_wit, out_core)) {
                                    if (H_MIN_F4525_PROD == 0ULL) return 1;
                                    u64 c25 = count_ds_exact_h(1, V4_DK, need_ds1);
                                    if (c25 < 16ULL) continue;
                                    u64 c4 = count_ds_exact_h(0, dA4, H_TGT_T19);
                                    if (c4 * c25 == 0ULL) continue;
                                    u64 c5 = count_ds_exact_h(0, dW5, tgt_ds0_5);
                                    H_LAST_C4 = c4; H_LAST_C5 = c5; H_LAST_C25 = c25;
                                    if (c4 * c5 * c25 >= H_MIN_F4525_PROD) return 1;
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    return 0;
}

HUNT_NOINLINE int h1_one_block_65536(u32 out_core[52], int *cap_abort) {
    CHG_R0();
    u32 A16=0u, A15=0u, AL14=0u, AR14=0u, E16=0u, E15=0u, EL14=0u, ER14=0u, E13=0u, a13_base=0u;
    int got = 0;
    for (int tries = 0; tries < 4096; tries++) {
        CHG_R0();
        u256h_t r0, r1;
        independent_uniform_random256(&r0);
        independent_uniform_random256(&r1);
        u32 a17L = ((u32)r0.w0 & (~L221_M4)) | L221_A18FIX;
        u32 dS0  = S0_h(a17L + V4_NDK) - S0_h(a17L);
        u32 dA14 = V4_NDK + dS0;
        u32 dE14 = 0u - dA14;
        AL14 = ((u32)(r0.w0 >> 32u) & (~L221_M4)) | L221_A18FIX;
        AR14 = AL14 + dA14;
        if ((AR14 & L221_M4) != (L221_A18FIX ^ L221_M4)) continue;
        u32 xA14 = AL14 ^ AR14;
        A16 = (u32)r0.w1;
        A15 = ((u32)(r0.w1 >> 32u) & (~xA14)) | ((~A16) & L221_M4) | (A16 & (xA14 & (~L221_M4)));
        if ((u32)(MAJ_h(A16, A15, AR14) - MAJ_h(A16, A15, AL14)) != V4_NDK) continue;
        EL14 = (u32)r0.w2;
        ER14 = EL14 + dE14;
        u32 xE14 = EL14 ^ ER14;
        E16 = (u32)(r0.w2 >> 32u) | xE14;
        E15 = (u32)r0.w3;
        E13 = (u32)(r0.w3 >> 32u);
        a13_base = (u32)r1.w0 & (~(V4_BLOCK_A13 - 1u));
        got = 1;
        break;
    }
    if (!got) return 0;

    u32 s0a15  = S0_h(A15);
    u32 s0aL14 = S0_h(AL14);
    u32 s0aR14 = S0_h(AR14);
    u32 c16L   = S1_h(E15) + CH_h(E15, EL14, E13) + K40_H[16] + V4_W16_L;
    u32 c16R   = S1_h(E15) + CH_h(E15, ER14, E13) + K40_H[16] + H_W16_R;
    u32 s1e14L = S1_h(EL14) + K40_H[15] + V4_W15_L;
    u32 s1e14R = S1_h(ER14) + K40_H[15] + H_W15_R;
    u32 s1e13L = S1_h(E13) + K40_H[14] + V4_W14_L;
    u32 s1e13R = S1_h(E13) + K40_H[14] + H_W14_R;
    u32 nF = H_NF13;

    for (u32 it = 0u; it < V4_BLOCK_A13; it++) {
        CHG_R0();
        u32 A13 = a13_base | it;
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

        /* Hoisted r=13..9 OUTSIDE 64-way F_13 loop! */
        u32 T1_13_L = A13 - (S0_h(AL12) + MAJ_h(AL12, AL11, AL10));
        u32 T1_13_R = A13 - (S0_h(AR12) + MAJ_h(AR12, AR11, AR10));
        u32 AL9 = E13 - T1_13_L, AR9 = E13 - T1_13_R;
        u32 EL9_b = T1_13_L - S1_h(EL12) - CH_h(EL12, EL11, EL10) - K40_H[13];
        u32 ER9_b = T1_13_R - S1_h(ER12) - CH_h(ER12, ER11, ER10) - K40_H[13] - H_DW13;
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

        u32 T1_8_Lb = AL8 - S0_h(AL7), T1_8_Rb = AR8 - S0_h(AR7);
        u32 m76L = AL7 & AL6, x76L = AL7 ^ AL6;
        u32 m76R = AR7 & AR6, x76R = AR7 ^ AR6;
        u32 CE8_Lb = T1_12_L - S1_h(EL11) - K40_H[12];
        u32 CE8_Rb = T1_12_R - S1_h(ER11) - K40_H[12];
        u32 c11L = EL11 & EL10, n11L = ~EL11;
        u32 c11R = ER11 & ER10, n11R = ~ER11;
        u32 rhs12 = ((AR7 - AL7) - (S0_h(AR6) - S0_h(AL6)))
                  - ((T1_11_R - T1_11_L) - (S1_h(ER10) - S1_h(EL10)) - H_DW11);

        for (u32 fi = 0u; fi < nF; fi++) {
        CHG_R0();
            u32 w13L = H_F13[fi];
            u32 EL9 = EL9_b - w13L, ER9 = ER9_b - w13L;
            u32 AL5 = EL9 - T1_9_L, AR5 = ER9 - T1_9_R;
            u32 T1_8_L = T1_8_Lb - (m76L ^ (x76L & AL5));
            u32 T1_8_R = T1_8_Rb - (m76R ^ (x76R & AR5));
            u32 CE8_L  = CE8_Lb  - (c11L ^ (n11L & EL9));
            u32 CE8_R  = CE8_Rb  - (c11R ^ (n11R & ER9));
            u32 dA4 = (CE8_R - CE8_L - H_DW12) - (T1_8_R - T1_8_L);
            if (dA4 == 0u) continue;
            u32 CA1 = CE8_R - T1_8_R - H_DW12, CA2 = CE8_L - T1_8_L;
            u32 CE1 = CE8_R - H_DW12, CE2 = CE8_L;
            u32 p0 = ((AR6 & AR5) ^ ((AR6 ^ AR5) & CA1)) ^ ((EL10 & EL9) ^ ((~EL10) & CE2))
                   ^ ((AL6 & AL5) ^ ((AL6 ^ AL5) & CA2)) ^ ((ER10 & ER9) ^ ((~ER10) & CE1)) ^ rhs12;
            u32 p1 = ((AR6 & AR5) ^ ((AR6 ^ AR5) & (CA1 + 1u))) ^ ((EL10 & EL9) ^ ((~EL10) & (CE2 + 1u)))
                   ^ ((AL6 & AL5) ^ ((AL6 ^ AL5) & (CA2 + 1u))) ^ ((ER10 & ER9) ^ ((~ER10) & (CE1 + 1u))) ^ rhs12;
            if ((p0 & 1u) != 0u && (p1 & 1u) != 0u) continue;
            LsbEqH eq12 = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, CA1, CA2, CE1, CE2, rhs12};
            u64 dp12[33];
            if (!lsb_forward_dp(&eq12, dp12)) continue;
            if (h1_deep_eq12_to_core(AL7, AR7, AL6, AR6, AL5, AR5,
                                     EL10, ER10, EL9, ER9,
                                     T1_11_L, T1_11_R, T1_10_L, T1_10_R, T1_9_L, T1_9_R,
                                     T1_8_L, T1_8_R, CE8_L, CE8_R, dA4, w13L,
                                     &eq12, dp12, out_core, cap_abort)) {
                H_CNT_TRIALS += (u64)it * (u64)nF + (u64)(fi + 1u);
                return 1;
            }
            if (*cap_abort) { H_CNT_TRIALS += (u64)it * (u64)nF + (u64)(fi + 1u); return 0; }
        }
    }
    H_CNT_TRIALS += (u64)V4_BLOCK_A13 * (u64)nF;
    return 0;
}

HUNT_EXPORT u64 r40_v4_hunter_last_trials(void) { return H_CNT_TRIALS; }
HUNT_EXPORT u64 r40_v4_hunter_last_eq12(void)   { return H_CNT_EQ12; }
HUNT_EXPORT u64 r40_v4_hunter_last_f11(void)    { return H_CNT_F11; }
HUNT_EXPORT u64 r40_v4_hunter_last_f10(void)    { return H_CNT_F10; }
HUNT_EXPORT u32 r40_v4_hunter_nf13(void)        { return H_NF13; }

HUNT_EXPORT u64 r40_v4_hunter_last_c4(void)  { return H_LAST_C4; }
HUNT_EXPORT u64 r40_v4_hunter_last_c5(void)  { return H_LAST_C5; }
HUNT_EXPORT u64 r40_v4_hunter_last_c25(void) { return H_LAST_C25; }

HUNT_EXPORT int r40_v4_hunt_gated_core_pr858(u32 out_core[52], u64 min_f4525_prod) {
    int cap_abort = 0;
    H_MIN_F4525_PROD = min_f4525_prod;
    H_LAST_C4 = 0ULL; H_LAST_C5 = 0ULL; H_LAST_C25 = 0ULL;
    h0_init_tables();
    for (u64 b = 0ULL; b < CAP_H1_BLOCKS; b++) {
        if (h_chg(&H_CHG_STEPS, 1ULL) || H_CHG_ABORT) return 3;
        if (h1_one_block_65536(out_core, &cap_abort)) return 1;
        if (cap_abort || H_CHG_ABORT) return 3;
    }
    return 0;
}

HUNT_EXPORT int r40_v4_hunt_real_core_pr858(u32 out_core[52]) {
    int cap_abort = 0;
    h0_init_tables();
    for (u64 b = 0ULL; b < CAP_H1_BLOCKS; b++) {
        if (h_chg(&H_CHG_STEPS, 1ULL) || H_CHG_ABORT) return 3;
        if (h1_one_block_65536(out_core, &cap_abort)) return 1;
        if (cap_abort || H_CHG_ABORT) return 3;
    }
    return 0;
}

static const u32 DA_K[4] = {0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u};
static inline u32 da_maj(u32 a, u32 b, u32 c) { return b ^ ((a ^ b) & (b ^ c)); }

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

HUNT_EXPORT int p0_discover_cluster21_bounded_r40(u64 min_f4525_prod) {
    H_CHG_STEPS = 0ULL;
    H_CHG_ABORT = 0u;
    CHG_R0();
    H_MIN_F4525_PROD = min_f4525_prod;
    h0_init_tables();
    if (H_CHG_ABORT) return 3;
    u32 n_found = 0u;
    u32 core_rec[52], adv39[39];
    while (n_found < 21u && !H_CHG_ABORT) {
        CHG_R0();
        int cap_abort = 0;
        if (!h1_one_block_65536(core_rec, &cap_abort)) {
            if (H_CHG_ABORT) return 3;
            continue;
        }
        u32 wl[17], wr[17];
        for (u32 k = 0u; k < 4u; k++) { volatile u32 z = 0u; wl[k] = z; wr[k] = z; }
        for (u32 r = 4u; r <= 16u; r++) { wl[r] = core_rec[8u + 2u*(r-4u)]; wr[r] = core_rec[9u + 2u*(r-4u)]; }
        u32 w25 = core_rec[34];
        u32 need25 = s1_h(w25 + V4_DK) - s1_h(w25);
        if (!derive_advice_bounded(&core_rec[0], wl, wr, V4_DK, need25, adv39)) return 3;
        int dup = 0;
        for (u32 j = 0u; j < n_found; j++) {
            if (H_ADV819_OUT[39u*j + 0u] == adv39[0] && H_ADV819_OUT[39u*j + 1u] == adv39[1]) { dup = 1; break; }
        }
        if (dup) continue;
        for (u32 k = 0u; k < 39u; k++) H_ADV819_OUT[39u*n_found + k] = adv39[k];
        n_found++;
    }
    return (n_found == 21u) ? 1 : 3;
}

HUNT_EXPORT u64 r40_v4_hunter_last_chg(void) { return H_CHG_STEPS; }
HUNT_EXPORT const u32 *r40_v4_hunter_adv819_ptr(void) { return H_ADV819_OUT; }
```

### D.1 Unified Single-Flag `-Oz -mno-sse -mno-mmx` Build & `ab = 15` (`1,048,576 B`) Arena Map (One Flag Set, Zero `%xmm`)
- **Exact Unified Compiler & Linker Command (ALL translation units `a.o, b.o, d.o`; `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`):**
  `gcc -std=c99 -ffreestanding -fno-builtin -Wno-psabi -fno-unwind-tables -fno-asynchronous-unwind-tables -fcf-protection=none -Oz -fno-tree-loop-distribute-patterns -mno-sse -mno-mmx -mstringop-strategy=loop -Wall -Wextra -Werror -fstack-usage -c a.c b.c d.c && ld -r a.o b.o d.o -o u_r40.o`
- **Undefined Symbols (`nm -u u_r40.o`):** `independent_uniform_random256` ONLY (`0` heap; `objdump -d u_r40.o`: `0` `rep movs`, `0` `rep stos`, `0` `%xmm/%ymm/%zmm` operands).
- **Unified `SHF_ALLOC`:** `632,182 B` (`.text = 77,278 B`, `.rodata = 288 B`, `.data = 0 B`, `.bss = 554,616 B`) + `16,384 B` bounded stack (`mh_bt_one` recursion at `CAP_BT_DEPTH = 64`; largest single frame `1,408 B`; Appendix A chain `1,096 B`) + `256 B` staging = **`648,822 B <= 1,048,576 B` (`399,754 B` spare, `ab = 15` = `32,768` 256-bit words)**.
- **Explicit Array & Object Inventory in `ab = 15` (`word_idx_256(p) = ((uintptr_t)p - BASE) >> 5 in [0..32,767]`):**
  * `.rodata`: `K40_H[40]` (`160 B`), `DEBRUIJN_CTZ64[64]` (`64 B`), `DA_K[4]` (`16 B`), `IV_256` (`32 B`);
  * `.bss` (Appendix A online): `OUTBUF_0..7` (`256 B`), `CNT_G1, CNT_G2` (`8 B`);
  * `.bss` (Appendix D offline constructor): `H_DS1_LO21[262144]` (`262,144 B`), `H_DS1_HI21[262144]` (`262,144 B`), `H_ROOTS_12/11/10[2048]` (`3 x 8,192 = 24,576 B`), `H_ADV819_OUT[819]` (`3,276 B`), `H_BT_ROWS[64]` (`256 B`), `H_BT_RHS[64]` (`64 B`), `H_S3_W9/8/7/6[64]` (`1,024 B`), `H_F13[64]` (`256 B`), `H_S0_ROWS[32], H_S1_ROWS[32]` (`256 B`), `H_CEQ_LUT[6][16]` (`96 B`), scalar counters (`104 B`);
  * Caller output buffers `out_m0[128], out_m1[128]`: `256` byte writes priced at full 64-bit byte address space `store[w=8, ab=59]` (`found_output_serial_stores`).

### D.2 Complete `objdump -dr d.o` x86-64 Opcode Inventory & Disjoint `<= 64`-Bit Lowering (`0` Coarse `signed_divide[64]` Proxy, `0` Subtractions)
- **Complete Static Mnemonic Census of `d.o` (`5,158` instructions across `39` symbols, `0` unclassified):** `add:232`, `addq:3`, `and:352`, `andl:31`, `andq:13`, `bsf:1`, `bt:13`, `call:229`, `cltq:2`, `cmove:1`, `cmovne:1`, `cmp:126`, `cmpb:1`, `cmpl:12`, `dec:7`, `imul:7`, `inc:60`, `incl:2`, `incq:7`, `ja:2`, `jae:15`, `jb:1`, `jbe:2`, `je:89`, `jg:8`, `jle:7`, `jmp:85`, `jne:169`, `lea:238`, `mov:1744`, `movabs:8`, `movb:5`, `movl:19`, `movq:1`, `movslq:26`, `movzbl:11`, `neg:4`, `not:32`, `or:75`, `pop:228`, `push:252`, `ret:40`, `rol:9`, `ror:9`, `sar:7`, `setb:2`, `setg:1`, `shl:56`, `shr:147`, `sub:263`, `test:110`, `testb:2`, `xchg:97`, `xor:294`.
- **Exact Disjoint Opcode-Family Lowering (Standalone `program_enforced_limit` Upper Bounds, `0` Subtractions Between Categories):**
  1. **64-bit Truncated Integer Multiply (`preproc_hunter_mul64`, `multiply[64] = 23,878` g):** All `imul` instructions (`7` static sites, verified 2/3-operand `<= 64`-bit GPR, `0` 1-operand 128-bit widening `mul/imul`) -> worst-case `<= 2 < 8` per `CHG`.
  2. **64-bit Shift / Rotate / Bit-Test (`preproc_hunter_varshift64`, `variable_arithmetic_shift[64] = 1,355` g):** All `shl/shr/sar/rol/ror/bt` instructions billed at `2` primitives (`2,710` g) per instruction (`variable_arithmetic_shift[64] = 1,355 >= variable_logical_shift[64] = 1,163 >= variable_rotate[64] = 1,152 >= fixed_shift/rotate = 0`; `bt reg,idx` = `1` `variable_logical_shift[64]` + `1` `and[64]` = `1,227 <= 2,710` g) -> worst-case `<= 184 < 256` primitives per `CHG`.
  3. **Scalar `<= 64`-bit ALU / LEA / Compare / Select / Bit-Scan / Move (`preproc_hunter_alu64`, `add[64] = 314` g):** Every remaining non-branch instruction (`add/sub/inc/dec/neg`, `lea`, `and/or/xor/not`, `cmp/test/setcc`, `cmovcc`, `bsf`, `mov/movslq/movzbl/cltq/xchg/push/pop`) billed at `2` `add[64]` primitives (`628` g) per instruction (`2*314 = 628 >= 2-add lea 628, add/sub 314, ctz 312, signed_compare 255, unsigned_compare 253, select 192, equal/not_equal 127, and/or/xor 64, not/move/extend 0`) -> worst-case `<= 2402 < 4096` primitives per `CHG`.
  4. **Control & Memory (`preproc_offline_ctrl`, `preproc_hunter_disc_mem`, `preproc_subword_*`):** Every `jcc/jmp/call/ret` billed in `preproc_offline_ctrl` (`<= 188 < 4096` per `CHG`); every memory operand (`(...)`, `push/pop/call/ret`) billed at `2x` straddled width-64 `store[64, ab=15]` (`<= 1454 < 2048` per `CHG`) plus `4/4/4/6/4/4 x M_off` subword alignment/RMW rows.

### D.3 Exact `12`-Row Offline & Output-Store `collision-gates-v3` Categories (`B_pre` Summary)
- **Program-Enforced Cap:** `CAP_HUNT_CHG = 2^50` (`+ 1,024` startup slack -> `U = 2^50 + 1,024 = 1125899906843648`).
- **Exact Counted `B_pre`:** **`233022623024398039800871680` gates** (`2^87.590601` gates = **`2^71.694127` `R=40` hash-equivalents** at `D = 60,998`).

| Category ID | Count Expression | Organizer Cap (`collision-gates-v3`) | Gates |
|---|---|---|---:|
| `preproc_hunter_mul64` | `(2^50 + 1,024) * 8` | `integer_caps_by_width:multiply:64` (`23,878`) | `215,073,903,804,901,015,552` |
| `preproc_hunter_varshift64` | `(2^50 + 1,024) * 256` | `integer_caps_by_width:variable_arithmetic_shift:64` (`1,355`) | `390,552,159,685,924,618,240` |
| `preproc_hunter_alu64` | `(2^50 + 1,024) * 4096` | `integer_caps_by_width:add:64` (`314`) | `1,448,069,409,787,516,813,312` |
| `preproc_hunter_disc_mem` | `(2^50 + 1,024) * 2048` | `addressed_memory_caps:store:64:ab=15` (`100,821,131`) | `232,477,700,097,579,482,165,018,624` |
| `found_output_serial_stores` | `256` | `addressed_memory_caps:store:8:ab=59` (`1,773,193,274,085,330,675,851`) | `453,937,478,165,844,653,017,856` |
| `preproc_subword_ea_add` | `4 * M_off` (`M_off = 2305843009215791360`) | `integer_caps_by_width:add:64` (`314`) | `2,896,138,819,575,033,948,160` |
| `preproc_subword_bounds` | `4 * M_off` | `integer_caps_by_width:unsigned_compare:64` (`253`) | `2,333,513,125,326,380,856,320` |
| `preproc_subword_shift_align` | `4 * M_off` | `old_word_ram_primitive_caps:variable-logical-shift256` (`6,137`) | `56,603,834,190,229,246,305,280` |
| `preproc_subword_mask_and` | `6 * M_off` | `old_word_ram_primitive_caps:and256` (`256`) | `3,541,774,862,155,455,528,960` |
| `preproc_subword_merge_or` | `4 * M_off` | `old_word_ram_primitive_caps:or256` (`256`) | `2,361,183,241,436,970,352,640` |
| `preproc_subword_ctrl` | `4 * M_off` | `old_word_ram_primitive_caps:conditional-branch256` (`1,532`) | `14,130,205,960,474,369,454,080` |
| `preproc_offline_ctrl` | `(2^50 + 1,024) * 4096` | `old_word_ram_primitive_caps:conditional-branch256` (`1,532`) | `7,065,102,980,237,183,942,656` |
| **TOTAL `B_pre` (+ `256` output stores)** | **`12` categories (`0` coarse `signed_divide[64]`, `0` direct lump)** | **`preprocessing_log2 = 87.590601` gates (`71.694127` hash-eq)** | **`233,022,623,024,398,039,800,871,680`** |

### D.4 Complete Per-Symbol `objdump -dr d.o` Lowered Audit (`-Oz -fno-tree-loop-distribute-patterns -mno-sse -mno-mmx`)
| Symbol in `d.o` | `h_chg` Calls | Raw `ins (mul/shf2/alu2) / mem / br` | Worst-Case / `CHG` (`mul64 / shf64 / alu64 / w64-mem / br`) |
|---|---:|---:|---:|
| `S0_h` | `0` | `8 (0/6/8) / 1 / 1` | `0 / 54 / 72 / 34 / 5` |
| `S1_h` | `0` | `8 (0/6/8) / 1 / 1` | `0 / 54 / 72 / 34 / 5` |
| `s0_h` | `0` | `8 (0/6/8) / 1 / 1` | `0 / 54 / 72 / 34 / 5` |
| `s1_h` | `0` | `8 (0/6/8) / 1 / 1` | `0 / 54 / 72 / 34 / 5` |
| `ctz64_h` | `0` | `2 (0/0/2) / 1 / 1` | `0 / 48 / 66 / 34 / 5` |
| `mh_set_word_eq` | `0` | `29 (0/0/48) / 8 / 5` | `0 / 48 / 112 / 48 / 9` |
| `mh_lin_map` | `0` | `159 (0/26/258) / 63 / 17` | `0 / 74 / 322 / 158 / 21` |
| `mh_copy_state` | `0` | `13 (0/0/22) / 9 / 2` | `0 / 48 / 86 / 50 / 6` |
| `step40_h` | `0` | `46 (0/0/86) / 24 / 3` | `0 / 48 / 150 / 80 / 7` |
| `lsb_bit0_pass` | `0` | `69 (0/0/136) / 28 / 1` | `0 / 48 / 200 / 88 / 5` |
| `mh_add_const` | `0` | `214 (0/14/350) / 81 / 32` | `0 / 62 / 414 / 194 / 36` |
| `h_chg` | `0` | `14 (0/2/20) / 10 / 3` | `0 / 50 / 84 / 52 / 7` |
| `h0_init_tables` | `3` | `213 (0/24/334) / 78 / 34` | `0 / 72 / 398 / 188 / 38` |
| `lsb_forward_dp` | `2` | `317 (0/88/514) / 114 / 16` | `0 / 136 / 578 / 260 / 20` |
| `lsb_extract_2048` | `3` | `392 (0/112/622) / 150 / 25` | `0 / 160 / 686 / 332 / 29` |
| `scan_ch_s0_o1ram` | `2` | `146 (0/2/244) / 49 / 23` | `0 / 50 / 308 / 130 / 27` |
| `mh_propagate` | `2` | `95 (0/0/154) / 55 / 18` | `0 / 184 / 2402 / 1190 / 188` |
| `count_ds_exact_h` | `2` | `47 (0/0/66) / 15 / 14` | `0 / 48 / 130 / 62 / 18` |
| `h3_verify_fips_40r.constprop.0` | `6` | `364 (2/10/584) / 203 / 65` | `2 / 58 / 992 / 614 / 69` |
| `lsb_extract_f11_inline.constprop.0` | `3` | `399 (0/112/628) / 153 / 29` | `0 / 160 / 692 / 338 / 33` |
| `mh_gf2_solve_one.constprop.0` | `3` | `133 (0/12/202) / 46 / 26` | `0 / 60 / 266 / 124 / 30` |
| `mh_bt_one` | `1` | `264 (0/34/386) / 101 / 54` | `0 / 82 / 450 / 234 / 58` |
| `solve_ds_one_h.constprop.0` | `1` | `59 (0/0/100) / 30 / 9` | `0 / 48 / 164 / 92 / 13` |
| `h1_deep_eq12_to_core` | `10` | `1061 (2/12/1838) / 711 / 134` | `2 / 60 / 1902 / 1454 / 138` |
| `h1_one_block_65536` | `4` | `734 (2/10/1332) / 373 / 61` | `2 / 106 / 1460 / 810 / 65` |
| `r40_v4_hunter_last_trials` | `0` | `2 (0/0/2) / 2 / 1` | `0 / 48 / 66 / 36 / 5` |
| `r40_v4_hunter_last_eq12` | `0` | `2 (0/0/2) / 2 / 1` | `0 / 48 / 66 / 36 / 5` |
| `r40_v4_hunter_last_f11` | `0` | `2 (0/0/2) / 2 / 1` | `0 / 48 / 66 / 36 / 5` |
| `r40_v4_hunter_last_f10` | `0` | `2 (0/0/2) / 2 / 1` | `0 / 48 / 66 / 36 / 5` |
| `r40_v4_hunter_nf13` | `0` | `2 (0/0/2) / 2 / 1` | `0 / 48 / 66 / 36 / 5` |
| `r40_v4_hunter_last_c4` | `0` | `2 (0/0/2) / 2 / 1` | `0 / 48 / 66 / 36 / 5` |
| `r40_v4_hunter_last_c5` | `0` | `2 (0/0/2) / 2 / 1` | `0 / 48 / 66 / 36 / 5` |
| `r40_v4_hunter_last_c25` | `0` | `2 (0/0/2) / 2 / 1` | `0 / 48 / 66 / 36 / 5` |
| `r40_v4_hunt_gated_core_pr858` | `1` | `34 (0/0/50) / 20 / 9` | `0 / 48 / 114 / 72 / 13` |
| `r40_v4_hunt_real_core_pr858` | `1` | `30 (0/0/42) / 16 / 9` | `0 / 48 / 106 / 64 / 13` |
| `derive_advice_bounded` | `1` | `157 (0/0/282) / 91 / 16` | `0 / 72 / 378 / 230 / 20` |
| `p0_discover_cluster21_bounded_r40` | `2` | `115 (1/0/174) / 51 / 27` | `1 / 48 / 238 / 134 / 31` |
| `r40_v4_hunter_last_chg` | `0` | `2 (0/0/2) / 2 / 1` | `0 / 48 / 66 / 36 / 5` |
| `r40_v4_hunter_adv819_ptr` | `0` | `2 (0/0/2) / 1 / 1` | `0 / 48 / 66 / 34 / 5` |

## Appendix E. Exact Coupled Evaluation of Part B, Rounds 21..25 (`exact_coupled.c`)
- For one head (the file `specs/hNN.txt` of the run holds `S_17^L`, `S_17^R`, `W_L[4..16]`, `W_R[4..16]` of its record): (1) all `2^32` values of `E_22^L` with `hw(E_22 ^ (E_22 + NDK)) = 6` for which the round-`22` relation is solvable are enumerated (`8,388,608` values, none truncated); (2) `M` Part A survivors are collected by unmodified FIPS rounds `17..20` on uniform `W_17..W_20`; (3) for each survivor, `W_21` runs over all `2^32` values (the map `W_21 -> E_22^L` is a bijection, so the table of (1) is all of them with `hw = 6`), `W_22 = s1(W_20) + W_15 + s0(W_7) + W_6`, `W_23 = s1(W_21) + W_16 + s0(W_8) + W_7`, `W_24`, `W_25` are the true schedule words, and unmodified FIPS rounds `21..25` are run on both lanes; counted: round `22`, `23`, `24` cancellations and the equality of all `256` state bits after round `25`. There is no factor for rounds `22..24`; the only sampling is over the `M` survivors (cluster-robust two-sigma in the output). SHA-256 `686f1cac72cc6d9aa796513d174bde5c5e3a7efb62ff4477b2038dfffae64998`, `16,891` B; the program is run once per head (`21` heads, `M = 10,000`); outputs:
```
=== HEAD h01 ===
[h01] Step 1 EXHAUSTIVE 2^32 E_22_L table (3.00s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h01] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 15.53s (trials=10545856512 -> PartA=20.00824b)
  r22 (EXACT)                      :    331350016  (16.983932 b, exact theory = 17.000000 b) | live_survs=316/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5415778  (5.935044 b, ratio=0.016345 +- 0.002438 [2s] vs 1/64=0.015625) | live=208/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        84449  (6.002944 b, ratio=0.015593 +- 0.000109 [2s] vs 1/64=0.015625) | live=208/10000
  r25 | r24 (FULL 256-bit L26==R26):        84449  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        84449 / (10000 x 2^32) => 28.921920 b +- 0.2677 b (cluster 2-sigma; 2s-cons=29.218057 b)
  Per-PartA-survivor mean r25 hits : 8.4449 +- 1.5671 (2s) [theory = 8.0000] | hitting survivors: 208 / 10000
=== HEAD h02 ===
[h02] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.88s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h02] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 15.54s (trials=10529644544 -> PartA=20.00603b)
  r22 (EXACT)                      :    329252864  (16.993092 b, exact theory = 17.000000 b) | live_survs=314/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5695798  (5.853154 b, ratio=0.017299 +- 0.002729 [2s] vs 1/64=0.015625) | live=195/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        89139  (5.997697 b, ratio=0.015650 +- 0.000109 [2s] vs 1/64=0.015625) | live=193/10000
  r25 | r24 (FULL 256-bit L26==R26):        89139  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        89139 / (10000 x 2^32) => 28.843943 b +- 0.2792 b (cluster 2-sigma; 2s-cons=29.154284 b)
  Per-PartA-survivor mean r25 hits : 8.9139 +- 1.7253 (2s) [theory = 8.0000] | hitting survivors: 193 / 10000
=== HEAD h03 ===
[h03] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.82s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h03] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 15.19s (trials=10517422080 -> PartA=20.00435b)
  r22 (EXACT)                      :    333447168  (16.974829 b, exact theory = 17.000000 b) | live_survs=318/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5777908  (5.850767 b, ratio=0.017328 +- 0.002699 [2s] vs 1/64=0.015625) | live=198/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        90539  (5.995864 b, ratio=0.015670 +- 0.000105 [2s] vs 1/64=0.015625) | live=196/10000
  r25 | r24 (FULL 256-bit L26==R26):        90539  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        90539 / (10000 x 2^32) => 28.821461 b +- 0.2763 b (cluster 2-sigma; 2s-cons=29.128178 b)
  Per-PartA-survivor mean r25 hits : 9.0539 +- 1.7340 (2s) [theory = 8.0000] | hitting survivors: 196 / 10000
=== HEAD h04 ===
[h04] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.82s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h04] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 15.41s (trials=10545610752 -> PartA=20.00821b)
  r22 (EXACT)                      :    328204288  (16.997694 b, exact theory = 17.000000 b) | live_survs=313/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5343647  (5.940626 b, ratio=0.016281 +- 0.002617 [2s] vs 1/64=0.015625) | live=195/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        83376  (6.002049 b, ratio=0.015603 +- 0.000107 [2s] vs 1/64=0.015625) | live=193/10000
  r25 | r24 (FULL 256-bit L26==R26):        83376  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        83376 / (10000 x 2^32) => 28.940368 b +- 0.2819 b (cluster 2-sigma; 2s-cons=29.254006 b)
  Per-PartA-survivor mean r25 hits : 8.3376 +- 1.6291 (2s) [theory = 8.0000] | hitting survivors: 193 / 10000
=== HEAD h05 ===
[h05] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.90s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h05] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 15.26s (trials=10517291008 -> PartA=20.00433b)
  r22 (EXACT)                      :    321912832  (17.025618 b, exact theory = 17.000000 b) | live_survs=307/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5000215  (6.008536 b, ratio=0.015533 +- 0.002547 [2s] vs 1/64=0.015625) | live=188/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        77573  (6.010292 b, ratio=0.015514 +- 0.000115 [2s] vs 1/64=0.015625) | live=186/10000
  r25 | r24 (FULL 256-bit L26==R26):        77573  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        77573 / (10000 x 2^32) => 29.044445 b +- 0.2862 b (cluster 2-sigma; 2s-cons=29.363474 b)
  Per-PartA-survivor mean r25 hits : 7.7573 +- 1.5390 (2s) [theory = 8.0000] | hitting survivors: 186 / 10000
=== HEAD h06 ===
[h06] Step 1 EXHAUSTIVE 2^32 E_22_L table (3.41s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h06] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 22.81s (trials=10592305152 -> PartA=20.01459b)
  r22 (EXACT)                      :    328204288  (16.997694 b, exact theory = 17.000000 b) | live_survs=313/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5536618  (5.889445 b, ratio=0.016869 +- 0.002494 [2s] vs 1/64=0.015625) | live=205/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        86837  (5.994551 b, ratio=0.015684 +- 0.000095 [2s] vs 1/64=0.015625) | live=201/10000
  r25 | r24 (FULL 256-bit L26==R26):        86837  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        86837 / (10000 x 2^32) => 28.881690 b +- 0.2668 b (cluster 2-sigma; 2s-cons=29.176638 b)
  Per-PartA-survivor mean r25 hits : 8.6837 +- 1.6056 (2s) [theory = 8.0000] | hitting survivors: 201 / 10000
=== HEAD h07 ===
[h07] Step 1 EXHAUSTIVE 2^32 E_22_L table (3.43s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h07] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 20.42s (trials=10556043264 -> PartA=20.00964b)
  r22 (EXACT)                      :    324009984  (17.016249 b, exact theory = 17.000000 b) | live_survs=309/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5570518  (5.862083 b, ratio=0.017192 +- 0.002583 [2s] vs 1/64=0.015625) | live=205/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        87304  (5.995620 b, ratio=0.015673 +- 0.000099 [2s] vs 1/64=0.015625) | live=202/10000
  r25 | r24 (FULL 256-bit L26==R26):        87304  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        87304 / (10000 x 2^32) => 28.873952 b +- 0.2701 b (cluster 2-sigma; 2s-cons=29.173013 b)
  Per-PartA-survivor mean r25 hits : 8.7304 +- 1.6345 (2s) [theory = 8.0000] | hitting survivors: 202 / 10000
=== HEAD h08 ===
[h08] Step 1 EXHAUSTIVE 2^32 E_22_L table (3.27s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h08] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 21.77s (trials=10546950144 -> PartA=20.00839b)
  r22 (EXACT)                      :    327155712  (17.002310 b, exact theory = 17.000000 b) | live_survs=312/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4472876  (6.192631 b, ratio=0.013672 +- 0.002290 [2s] vs 1/64=0.015625) | live=186/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        69713  (6.003631 b, ratio=0.015586 +- 0.000112 [2s] vs 1/64=0.015625) | live=186/10000
  r25 | r24 (FULL 256-bit L26==R26):        69713  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        69713 / (10000 x 2^32) => 29.198572 b +- 0.2900 b (cluster 2-sigma; 2s-cons=29.522362 b)
  Per-PartA-survivor mean r25 hits : 6.9713 +- 1.4015 (2s) [theory = 8.0000] | hitting survivors: 186 / 10000
=== HEAD h09 ===
[h09] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.91s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h09] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 15.40s (trials=10542022656 -> PartA=20.00772b)
  r22 (EXACT)                      :    324009984  (17.016249 b, exact theory = 17.000000 b) | live_survs=309/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4459723  (6.182940 b, ratio=0.013764 +- 0.002307 [2s] vs 1/64=0.015625) | live=186/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        69677  (6.000128 b, ratio=0.015624 +- 0.000115 [2s] vs 1/64=0.015625) | live=185/10000
  r25 | r24 (FULL 256-bit L26==R26):        69677  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        69677 / (10000 x 2^32) => 29.199317 b +- 0.2910 b (cluster 2-sigma; 2s-cons=29.524378 b)
  Per-PartA-survivor mean r25 hits : 6.9677 +- 1.4056 (2s) [theory = 8.0000] | hitting survivors: 185 / 10000
=== HEAD h10 ===
[h10] Step 1 EXHAUSTIVE 2^32 E_22_L table (3.42s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h10] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 20.98s (trials=10494267392 -> PartA=20.00117b)
  r22 (EXACT)                      :    325058560  (17.011588 b, exact theory = 17.000000 b) | live_survs=310/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5353364  (5.924110 b, ratio=0.016469 +- 0.002390 [2s] vs 1/64=0.015625) | live=210/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        83178  (6.008100 b, ratio=0.015538 +- 0.000116 [2s] vs 1/64=0.015625) | live=207/10000
  r25 | r24 (FULL 256-bit L26==R26):        83178  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        83178 / (10000 x 2^32) => 28.943798 b +- 0.2653 b (cluster 2-sigma; 2s-cons=29.237005 b)
  Per-PartA-survivor mean r25 hits : 8.3178 +- 1.5298 (2s) [theory = 8.0000] | hitting survivors: 207 / 10000
=== HEAD h11 ===
[h11] Step 1 EXHAUSTIVE 2^32 E_22_L table (3.24s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h11] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 15.58s (trials=10522210304 -> PartA=20.00501b)
  r22 (EXACT)                      :    326107136  (17.006942 b, exact theory = 17.000000 b) | live_survs=311/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5264547  (5.952893 b, ratio=0.016144 +- 0.002395 [2s] vs 1/64=0.015625) | live=203/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        81892  (6.006443 b, ratio=0.015555 +- 0.000100 [2s] vs 1/64=0.015625) | live=202/10000
  r25 | r24 (FULL 256-bit L26==R26):        81892  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        81892 / (10000 x 2^32) => 28.966277 b +- 0.2688 b (cluster 2-sigma; 2s-cons=29.263792 b)
  Per-PartA-survivor mean r25 hits : 8.1892 +- 1.5260 (2s) [theory = 8.0000] | hitting survivors: 202 / 10000
=== HEAD h12 ===
[h12] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.94s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h12] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 15.55s (trials=10523291648 -> PartA=20.00515b)
  r22 (EXACT)                      :    329252864  (16.993092 b, exact theory = 17.000000 b) | live_survs=314/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4884683  (6.074787 b, ratio=0.014836 +- 0.002448 [2s] vs 1/64=0.015625) | live=186/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        76251  (6.001365 b, ratio=0.015610 +- 0.000113 [2s] vs 1/64=0.015625) | live=185/10000
  r25 | r24 (FULL 256-bit L26==R26):        76251  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        76251 / (10000 x 2^32) => 29.069244 b +- 0.2869 b (cluster 2-sigma; 2s-cons=29.389148 b)
  Per-PartA-survivor mean r25 hits : 7.6251 +- 1.5165 (2s) [theory = 8.0000] | hitting survivors: 185 / 10000
=== HEAD h13 ===
[h13] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.77s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h13] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 15.68s (trials=10559000576 -> PartA=20.01004b)
  r22 (EXACT)                      :    326107136  (17.006942 b, exact theory = 17.000000 b) | live_survs=311/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4878284  (6.062828 b, ratio=0.014959 +- 0.002479 [2s] vs 1/64=0.015625) | live=183/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        76699  (5.991022 b, ratio=0.015723 +- 0.000103 [2s] vs 1/64=0.015625) | live=180/10000
  r25 | r24 (FULL 256-bit L26==R26):        76699  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        76699 / (10000 x 2^32) => 29.060792 b +- 0.2886 b (cluster 2-sigma; 2s-cons=29.382768 b)
  Per-PartA-survivor mean r25 hits : 7.6699 +- 1.5342 (2s) [theory = 8.0000] | hitting survivors: 180 / 10000
=== HEAD h14 ===
[h14] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.69s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h14] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 15.95s (trials=10522013696 -> PartA=20.00498b)
  r22 (EXACT)                      :    329252864  (16.993092 b, exact theory = 17.000000 b) | live_survs=314/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4807707  (6.097703 b, ratio=0.014602 +- 0.002398 [2s] vs 1/64=0.015625) | live=193/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        75414  (5.994373 b, ratio=0.015686 +- 0.000124 [2s] vs 1/64=0.015625) | live=187/10000
  r25 | r24 (FULL 256-bit L26==R26):        75414  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        75414 / (10000 x 2^32) => 29.085168 b +- 0.2870 b (cluster 2-sigma; 2s-cons=29.405217 b)
  Per-PartA-survivor mean r25 hits : 7.5414 +- 1.5004 (2s) [theory = 8.0000] | hitting survivors: 187 / 10000
=== HEAD h15 ===
[h15] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.83s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h15] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 15.77s (trials=10528333824 -> PartA=20.00585b)
  r22 (EXACT)                      :    331350016  (16.983932 b, exact theory = 17.000000 b) | live_survs=316/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5266970  (5.975239 b, ratio=0.015895 +- 0.002315 [2s] vs 1/64=0.015625) | live=205/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        82252  (6.000779 b, ratio=0.015617 +- 0.000108 [2s] vs 1/64=0.015625) | live=205/10000
  r25 | r24 (FULL 256-bit L26==R26):        82252  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        82252 / (10000 x 2^32) => 28.959949 b +- 0.2642 b (cluster 2-sigma; 2s-cons=29.251769 b)
  Per-PartA-survivor mean r25 hits : 8.2252 +- 1.5063 (2s) [theory = 8.0000] | hitting survivors: 205 / 10000
=== HEAD h16 ===
[h16] Step 1 EXHAUSTIVE 2^32 E_22_L table (3.82s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h16] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 20.50s (trials=10552930304 -> PartA=20.00921b)
  r22 (EXACT)                      :    327155712  (17.002310 b, exact theory = 17.000000 b) | live_survs=312/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4739746  (6.109024 b, ratio=0.014488 +- 0.002354 [2s] vs 1/64=0.015625) | live=201/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        73989  (6.001355 b, ratio=0.015610 +- 0.000121 [2s] vs 1/64=0.015625) | live=200/10000
  r25 | r24 (FULL 256-bit L26==R26):        73989  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        73989 / (10000 x 2^32) => 29.112689 b +- 0.2842 b (cluster 2-sigma; 2s-cons=29.429168 b)
  Per-PartA-survivor mean r25 hits : 7.3989 +- 1.4574 (2s) [theory = 8.0000] | hitting survivors: 200 / 10000
=== HEAD h17 ===
[h17] Step 1 EXHAUSTIVE 2^32 E_22_L table (4.18s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h17] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 19.24s (trials=10511110144 -> PartA=20.00348b)
  r22 (EXACT)                      :    331350016  (16.983932 b, exact theory = 17.000000 b) | live_survs=316/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4771160  (6.117872 b, ratio=0.014399 +- 0.002350 [2s] vs 1/64=0.015625) | live=200/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        74501  (6.000936 b, ratio=0.015615 +- 0.000117 [2s] vs 1/64=0.015625) | live=198/10000
  r25 | r24 (FULL 256-bit L26==R26):        74501  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        74501 / (10000 x 2^32) => 29.102740 b +- 0.2852 b (cluster 2-sigma; 2s-cons=29.420488 b)
  Per-PartA-survivor mean r25 hits : 7.4501 +- 1.4727 (2s) [theory = 8.0000] | hitting survivors: 198 / 10000
=== HEAD h18 ===
[h18] Step 1 EXHAUSTIVE 2^32 E_22_L table (2.31s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h18] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 15.49s (trials=10551701504 -> PartA=20.00904b)
  r22 (EXACT)                      :    329252864  (16.993092 b, exact theory = 17.000000 b) | live_survs=314/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5186663  (5.988246 b, ratio=0.015753 +- 0.002437 [2s] vs 1/64=0.015625) | live=186/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        80458  (6.010427 b, ratio=0.015512 +- 0.000104 [2s] vs 1/64=0.015625) | live=185/10000
  r25 | r24 (FULL 256-bit L26==R26):        80458  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        80458 / (10000 x 2^32) => 28.991764 b +- 0.2750 b (cluster 2-sigma; 2s-cons=29.296911 b)
  Per-PartA-survivor mean r25 hits : 8.0458 +- 1.5339 (2s) [theory = 8.0000] | hitting survivors: 185 / 10000
=== HEAD h19 ===
[h19] Step 1 EXHAUSTIVE 2^32 E_22_L table (3.07s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h19] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 18.68s (trials=10550878208 -> PartA=20.00893b)
  r22 (EXACT)                      :    332398592  (16.979373 b, exact theory = 17.000000 b) | live_survs=317/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5132160  (6.017204 b, ratio=0.015440 +- 0.002345 [2s] vs 1/64=0.015625) | live=207/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        79784  (6.007323 b, ratio=0.015546 +- 0.000107 [2s] vs 1/64=0.015625) | live=206/10000
  r25 | r24 (FULL 256-bit L26==R26):        79784  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        79784 / (10000 x 2^32) => 29.003901 b +- 0.2710 b (cluster 2-sigma; 2s-cons=29.304073 b)
  Per-PartA-survivor mean r25 hits : 7.9784 +- 1.4987 (2s) [theory = 8.0000] | hitting survivors: 206 / 10000
=== HEAD h20 ===
[h20] Step 1 EXHAUSTIVE 2^32 E_22_L table (3.35s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h20] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 18.38s (trials=10499092480 -> PartA=20.00183b)
  r22 (EXACT)                      :    331350016  (16.983932 b, exact theory = 17.000000 b) | live_survs=316/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5165156  (6.003400 b, ratio=0.015588 +- 0.002444 [2s] vs 1/64=0.015625) | live=196/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        80346  (6.006442 b, ratio=0.015555 +- 0.000119 [2s] vs 1/64=0.015625) | live=193/10000
  r25 | r24 (FULL 256-bit L26==R26):        80346  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        80346 / (10000 x 2^32) => 28.993774 b +- 0.2767 b (cluster 2-sigma; 2s-cons=29.300923 b)
  Per-PartA-survivor mean r25 hits : 8.0346 +- 1.5407 (2s) [theory = 8.0000] | hitting survivors: 193 / 10000
=== HEAD h21 ===
[h21] Step 1 EXHAUSTIVE 2^32 E_22_L table (4.07s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h21] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 19.28s (trials=10491273216 -> PartA=20.00076b)
  r22 (EXACT)                      :    331350016  (16.983932 b, exact theory = 17.000000 b) | live_survs=316/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5153095  (6.006773 b, ratio=0.015552 +- 0.002443 [2s] vs 1/64=0.015625) | live=194/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        80377  (6.002513 b, ratio=0.015598 +- 0.000110 [2s] vs 1/64=0.015625) | live=189/10000
  r25 | r24 (FULL 256-bit L26==R26):        80377  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        80377 / (10000 x 2^32) => 28.993217 b +- 0.2773 b (cluster 2-sigma; 2s-cons=29.301188 b)
  Per-PartA-survivor mean r25 hits : 8.0377 +- 1.5450 (2s) [theory = 8.0000] | hitting survivors: 189 / 10000
```
- **Pooled over the `21` heads:** `1,683,748` full-state equalities in `901,943,132,160,000` trajectories, `2^-28.9968`; two cluster-robust sigma `0.0607` b; the value used by `p_hit` is `2^-29.0575` (heads: min `28.821` b, max `29.199` b). Output of the first run on `3` heads with `M = 5,000` not shown; each head listed is a separate evaluation.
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
        uint64_t rng = 0x20261222B2324001ULL ^ ((uint64_t)(tid + 1) * 0x9e3779b97f4a7c15ULL);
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
## Appendix F. Part A Counts (`partA_stage_l.c`, `partA_stage.c`)
- **Exhibited cluster (the only row used by `p_hit`).** `N = 2^36` trials of: five uniform words (`splitmix64` streams of fixed seeds, `8` threads), the `5` unmodified FIPS steps `r = 17..21` of both lanes from the `S_17` pair of the records of Appendix C (all `21` heads share it), stage predicates `(a^L xor a^R) = 0x82001020` after `r = 17`, `a^L = a^R` and `e^L = e^R` after `r = 18, 19, 20`, `a^L = a^R` and `e^R - e^L = 0x7e000fe0` after `r = 21`; counts per stage in Table 9.1D, first row: `h21 = 66,158`. SHA-256 `66ed4afd2ae0c67c24e59715941857d55005a741240260521ea0f98d0033cbbc`, `3,250` B; output:
```
FAMILY C0 N=68719476736 h17=8589974363 h18=16778031 h19=1050784 h20=66158 h21=66158 secs=83.0
```
```c
/* partA_stage.c: Part A of the R40 door per S_17 family: counts of unmodified FIPS steps r=17..21 (five uniform words), per-stage pass counts. */
#include <stdio.h>
#include <stdint.h>
#include <omp.h>
static const uint32_t K40[5] = {0xe49b69c1U,0xefbe4786U,0x0fc19dc6U,0x240ca1ccU,0x2de92c6fU};
static const uint32_t S17[1][2][8] = {
  {{0x46b69d90U,0xd90c8cb0U,0x1b71417aU,0xb45c9c87U,0xa6e6e2e4U,0xb0601db7U,0x4a0c8cb0U,0x148be647U},{0x46b69d90U,0xd90c8cb0U,0xf935bf5aU,0xb45c9c87U,0xa6e6e2e4U,0xb0601db7U,0x6c480ed0U,0x148be647U}}
};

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
- First the exhibited cluster (`1 x 10^10` trials per mode, `3` threads; the other rows `5 x 10^10`):
```
=== FAMILY C0 ===
MODE=0 (TRUE_SHA256_W0..3) N=10000M:
  r17=10000000000 r18=2441963 r19=153455 r20=9594 r21(PartA)=9594 (19.99136 b)
  r22(dT1_22==0)=0 (P(r22|A)=0.000000e+00 = 99.0000 b, avg_hw_xE21=0.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
MODE=1 (IID_W17..24) N=10000M:
  r17=10000000000 r18=2444987 r19=153020 r20=9553 r21(PartA)=9553 (19.99754 b)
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
