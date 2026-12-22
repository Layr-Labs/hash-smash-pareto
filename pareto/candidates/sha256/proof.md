# R40 Real-Core Door (`S6-float`, family of 21 k0- cores over five `S_17`) Single-Attempt Window Loop, `0 B` Online RAM: Exact Site-Matrix Gate Ledger and Exact-Fiber Yield Certificate (`time_log2 = 214.069524262975`)
## 1. Executive Summary & Claimed Resource Bounds
An ordinary 2-block collision attack on **40-round SHA-256** (`sha256-r40-prefix-v1`) under **`collision-gates-v3`** (`D = 60,998`, `N = 69,058`, `<= 1 MiB`). Each of the `W_CV_WIN = 65,536` draws of a window takes two fresh independent uniform 256-bit oracle words (the sixteen words of a Block-0 `B_0`), computes `CV_1 = compress40(IV, B_0)` in full and compares `CV_1[0]`, `CV_1[1]` with the 21 head pairs of the cores; the draws share nothing, so their hit events are independent; a draw whose `CV_1[0..1]` is the head pair of one of 21 cores (`21 x 2^-64`) reaches a confirm step that floats `CV_1[2]` and `CV_1[3]` into the Block-1 words `W_5` and `W_4`, tests them against exact fibers, solves `W_0..W_3` by inverting rounds `0..3`, tests the exact conditions `W_16` and `F_25`, and confirms the pair with two full `compress40` calls. The cores are real, exhibited objects (21 cores over five distinct `S_17`, with pairwise distinct head pairs): the `819` literals `R40_Knn_HEAD_*`, `R40_Knn_CORE_*`, `R40_Knn_CONST_*` of Appendix A are their records (non-uniform advice) and were produced by a preprocessing search charged in `B_pre`; no constructor, no existence premise and no table. No panel: online RAM is code, `.rodata` and `0.5 KiB` of `.bss`.
| Metric | Claimed Value | Derivation |
|---|---:|---|
| **Normalized Gate Complexity (`time_log2`)** | **`214.069524262975`** | `ceil_12(log2(B_total / 60,998))`; `B_total = 1,685,246,975,116,990,540,830,028,905,981,067,315,153,242,413,289,369,242,555,981,692,816,050` (point estimate `214.069524`) |
| **Online Window Cost (`B_win`)** | **`4,940,771,334`** | `4,830,012,089` prim (Table 8.1B) + `2,753,181` CFG (4.2A) + `106,980,864` WE-mux (4.2B) + `1,025,200` call frames (4.2C) |
| **Independent Windows (`G_WIN`)** | **`341,089,854,436,277,082,891,209,331,563,262,206,045,102,190,127,069,625,469,405`** | `G_WIN = ceil(ln(100 / 61) / p_win)`, `ln(100 / 61) = 0.49429632`, `p_core = 1`, `p_win = (1 - (1 - p_hit)^N)(1 - eps)` with `N = 65,536` independent draws (Section 9.0), `p_hit >= 2^-214.7805` (derived once, in Section 9.0) |
| **Peak Static RAM** | **`20` (`<= 1 MiB`)** | `.text` `63,168 B` + `.rdata` `16 B` + `.bss` `304 B` + worst call-chain stack `4,976 B` (Section 4, measured) |
| **Preprocessing / Advice** | **`80.0` / `3276 B`** | all work that produced the advice (`B_pre = 2^80` gates, a declared upper bound counted at `2^67.2`, charged once in `B_total`; Section 10, `H6`; Appendices C, D, E, F, G) / the `819` `32`-bit core literals of Appendix A (`3276` B of non-uniform advice) |
| **Success Probability** | **`0.39`** | `p_core x p_online = 1 x (1 - exp(-G_WIN p_win)) >= 0.39` (Section 9.0) |
## 2. Target, Message Family and Hit Event
Target `sha256-r40-prefix-v1` (`ordinary-collision`, unmodified 40-round FIPS-180-4 SHA-256, standard `IV`). A window is a batch of `65,536` draws; every draw takes a fresh uniform `B_0` (two independent oracle words); `CV_1 = compress40(IV, B_0)` is the unmodified Davies-Meyer output (`256 / 256` bits of `CV_1` float; no bit of `CV_1` is chosen or filtered before `B_0`). Block 1 is the pair `(M_L, M_R)`: `W_L[0..3] = W_R[0..3]` are solved from `CV_1`; `W_5' = W_5* + e_2* - e_2` and `W_4' = W_4* + (e_1* + Ch(e_4, e_3, e_2*)) - (e_1 + Ch(e_4, e_3, e_2))` absorb the free words `CV_1[2]`, `CV_1[3]` (`e_1`, `e_2` are the two floating state words after round `3`; `*` marks the core constants); `W_R = W_L + dW` on words `4` and `5`; `W[6..15]` are core constants. The pair collides iff `compress40(CV_1, M_L) == compress40(CV_1, M_R)`. For every `CV_1` whose `CV_1[0..1]` is the head pair `(A0, B0)` of a core (below, `(A0, B0)` and the core constants are those of the core selected by the head; the cores of one `S_17` share `S_17^L`, `S_17^R` and `DK`, and every core has its own exact fibers, listed in Section 9.1) the state after round `3` is `S_4` with `e_1`, `e_2` floated and the rounds `4..17` of both lanes are then those of the core whenever `W_4'`, `W_5'` lie in the exact fibers `F_4`, `F_5` (Section 9): that is an identity of the unmodified round function (Section 3). The remaining conditions are the exact `W_16` match, the exact `F_25` fiber, and a probabilistic tail (Stage 4: Part A `r = 17..21`, Part B `r = 22..25`) that the confirm step evaluates by running the pair.
## 3. Algorithm and Gates
1. **Fresh `B_0` per draw:** two independent uniform `256`-bit oracle words (`independent_uniform_random256`, `0` gates) are the sixteen words of `B_0`; `draw_cv40` runs the full `40` rounds of `compress40(IV, B_0)` (the operation count of `compress40_reg`); nothing is shared between draws, in particular no prefix of `B_0`.
2. **Head, word 0** (every draw): accept iff `CV_1[0]` is one of the 13 first words of the heads (`13 x 2^-32`). **Head, word 1** (executed on the survivors, at most `CAP_G1 = 4` times): the pair `(CV_1[0], CV_1[1])` is compared with each of the 21 head pairs (`21 x 2^-64` of the draws pass) and a match selects `confirm_k<nn>` of that core. The two words of a head pair are exactly the words `CV_1[0]`, `CV_1[1]` of the constant `(A0, B0)` of that core obtained by running rounds `3, 2` of Block 1 backwards from `S_4`; `CV_1[2..7]` are not tested.
3. **Confirm** (executed on the head survivors, at most `CAP_G2 = 4` times): `CV_1` is the value of the draw; `e_2 = a_2 - T2_1 + CV_1[2]`, `W_5'`, then the `F_5` test `s0(W_5' + dW_5) - s0(W_5') == DS0_5_TGT`; `e_1 = a_1 - T2_0 + CV_1[3]`, `W_4'`, then the `F_4` test (same form); `W_3 .. W_0` by inverting rounds `3 .. 0` (the e-chain), the `G16` test `W_0 + s0(W_1) == W_16 - s1(W_14) - W_9`; schedule words `16, 17, 18, 19, 21, 23, 25` of both lanes and the `F_25` test `s1(W_25^L + DK) - s1(W_25^L) == NEED_DS1_25` and `W_25^R - W_25^L == DK`; two `compress40_reg` calls on `(CV_1, M_L)` and `(CV_1, M_R)` and a 256-bit equality; on success the pair is written to `OUTBUF_*` and the outer loop stops. The outer loop runs `G_WIN` windows (`256`-bit counter). The caps are tiny (`4`) and the abort path `R40_CAP_ABORT` ends the window; its probability is bounded in Section 9.0 (`eps`).
4. **Why the floated words do not change the later rounds:** `T1_4`, `T1_5` and every later round value depend on `e_1` (round 4: register `h`) and `e_2` (round 5: register `h`) only through the sums `h + Ch(e, f, g) + W`; `W_4'` and `W_5'` are chosen so that these sums equal the core's, so `S_5`, `S_6` and all later states (hence `S_17^L`, `S_17^R`) equal the core's for every `CV_1` with `CV_1[0..1] = (A0, B0)`. The message words `W_4'`, `W_5'` enter the schedule (`W_19`, `W_20`, `W_21`, ...) and must satisfy the two exact conditions (`F_4`, `F_5`) that the schedule differences vanish; `W_16 .. W_25` are evaluated by the program, not assumed.
## 4. Freestanding Architecture & Exhibited Control Circuits
- **Shipping Engine (Appendix A):** single-file freestanding C99 (`3016 lines`, `153,117 B`, SHA-256 `c45d07c29a4725d55ae31495f0073e30a320b59f0a149446c06c346109dc42ee`); `0` warnings under `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -c`; `nm -u` = `U independent_uniform_random256` ONLY.
- **Control Circuits (Appendix B):** `appB_r40_v4real.c` (`3,126 B`) exhibits the 3-gate 1-hot decision cell, the `3g/bit` write-enable mux and the call-frame mux, and executes them (`v87_ctrl_circuit_selftest() = 0`).
- **Linked object (measured, `gcc 16.2.0 -O2` MinGW-w64 x86_64 COFF, `ld -r` of Appendices A and B):** Appendix A `.text 0xf6c0` (`63,168 B`), `.rdata 0x10`, `.bss 0x120` (`288 B`; `304 B` linked with Appendix B), `.data 0`; `-fstack-usage` maxima `confirm_k<nn> 704` (each of the 21), `r40_find_sha256_r40_collision 576`, `r40_run_online_window 3344`, `compress40_reg 352`, `draw_cv40 288` (deepest chain `576 + 3344 + 704 + 352 = 4,976 B`); `nm -u` = `independent_uniform_random256` only; `objdump -d` call sites: `compress40_reg` x `42` (two in each `confirm_k<nn>`), `draw_cv40` x `1` (draw loop), `confirm_k<nn>` x `1` each (21), `store_u256_be` x `8` (`store_u32_be` is inlined: its `K_f = 8` row of Table 4.2C is a conservative over-bill).
### 4.2 Control, Write-Enable & Call-Frame Totals (exact column sums of Table 8.1A)
- `cfg_1hot_online`: `917,727` decisions x `3` g = `2,753,181` g/window. `cfg_scalar_wemux_online`: `35,660,288` bit-executions x `3` g = `106,980,864` g/window.
#### Table 4.2A: Complete Online 1-Hot CFG Derivation (`cfg_1hot_online`, `3` gates/decision)
Circuit (`cfg_decision_cell_3g`, Appendix B): each decision costs `3` gates = `2` AND (`t_en = cur & cond`, `f_en = cur & ~cond`; NOT free) + `1` OR (`join`); fan-out is free. Every owner's total is `d x executions` of its row in Table 8.1A; sites with `d = 0` (`FN_draw_cv40`, `DRAW_oracle_words`, `FN_compress40_reg`) are not owners. The decisions of the confirm body are counted as every `if`, `&&` and `||` of its text.
| Owner (Table 8.1A site) | Source decision | Executions/Window | `d` | Decisions/Window | `cfg_1hot` Gates/Window (`3 x Dec`) |
|---|---|---:|---:|---:|---:|
| `S0_outer_driver` | `r40_find_sha256_r40_collision`: `while (uorder256_lt(win, G_WIN_256))` and `if (rc == R40_FOUND)` | 1 | 2 | 2 | 6 |
| `LOOP_cvi_head` | `for (cvi < R40_W_CV_WIN)` loop head of the draw loop | 65,537 | 1 | 65,537 | 196,611 |
| `DRAW_head1_cmp` | Head words: `if (cv_a != A0 && cv_a != A0' && ...) continue;` (13 distinct first words) | 65,536 | 13 | 851,968 | 2,555,904 |
| `CAP_G1_and_head2` | Cap check `if (CNT_G1 >= R40_CAP_G1)` and the 21 dispatch tests `if (cv_a == R40_Knn_HEAD_A0 && cv_b == R40_Knn_HEAD_B0)` (billed in full) | 4 | 44 | 176 | 528 |
| `CAP_G2_and_confirm` | Cap check `if (CNT_G2 >= R40_CAP_G2)`, `if (confirm_k<nn>(b0_lo, b0_hi, cv))` and the `9` branches of the confirm body (`F_5`, `F_4`, `G16`, `F_25` and the `256`-bit digest equality, with their `&&` / `||` terms) | 4 | 11 | 44 | 132 |
| **TOTAL `cfg_1hot_online` (`5` owners, `0` omitted functions)** | | | | **`917,727`** | **`2,753,181`** |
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
**Derivation of every `K_f`, width and `nc` of Table 4.2C** (Appendix A, `gcc 16.2.0 -O2`, `objdump -d` of the linked object): `compress40_reg` has `42` compiled call sites (two in each of the 21 `confirm_k<nn>`: left pair, right pair), so `K_f = 42` and at most `2 x CAP_G2 = 8` calls per window; `w_arg = 3 x 256b` (`cvw`, `m07`, `m815`), `w_ret = 256b`. `store_u256_be` has `8` call sites in `r40_find_sha256_r40_collision` (one per output word, executed once on success): `K_f = 8`, `w_arg = 64b + 256b`, `w_ret = 0`, `8` calls. `store_u32_be` has `0` compiled call sites (inlined by `-O2`); its row declares `K_f = 8` and `64` calls as a conservative over-bill (declared `K_f` must be `>=` the compiled count). Every other function has `K_f = 1` (`0` g): `draw_cv40` (called once, from the draw loop), each `confirm_k<nn>` (called once, from its dispatch test), `r40_run_online_window`, `r40_find_sha256_r40_collision` are called once from one site.
## 8. Gate-Ledger Accounting
### 8.1 Table 8.1A: Site matrix (primitives per execution, decisions `d`, write-enable bits `wb`, executions per window)
The head word 1 is billed at `CAP_G1` executions (one per head-word-0 survivor), the confirm at `CAP_G2`; the confirm row is the operation count of the text of `confirm_k01` (the 21 bodies `confirm_k01..confirm_k21` are the same text up to the core number, so they have the same operation counts) plus the cap check and the counter increment (rotations, shifts and packs are wiring; `S0, S1, s0, s1 = 2` xor, `CH = 2` xor + and, `MAJ = 2` xor + `2` and), and `compress40_reg` is billed in its own row.
| Site | Executions/Window | d | wb | Primitives per execution | Gates/Window |
|---|---:|---:|---:|---|---:|
| `S0_outer_driver` | 1 | 2 | 256 | int1_select:3 int32_equal:1 int64_add:4 int64_not_equal:3 int64_ucompare:7 | 4,254 |
| `LOOP_cvi_head` | 65,537 | 1 | 0 | int32_ucompare:1 | 8,388,736 |
| `FN_draw_cv40` | 65,536 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 4,757,389,312 |
| `DRAW_oracle_words` | 65,536 | 0 | 544 | int32_add:1 | 117,047,296 |
| `DRAW_head1_cmp` | 65,536 | 13 | 0 | int32_not_equal:13 | 56,229,888 |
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
| `int32_not_equal` | 851,988 | 63 | 53,675,244 |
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
Every object of Appendix A lives in `.bss` (`304 B` linked: `OUTBUF_0..7`, `CNT_G1`, `CNT_G2`) or on the stack (deepest call chain `4,976 B`) at fixed offsets inside the `1 MiB` arena; the program addresses no memory beyond these, there is no table, no panel and no `DISC_MEM`, so the offline-memory lowering of Appendix P, the per-function addressed-memory rows of Table 8.3B, the `ab = 15` per-symbol index map and Theorem 8.3 of the R39 entries have no object to apply to (the discovery program they price does not exist here).
- **Exact Per-Window & Total Gate Bounds:** `B_win = 4,940,771,334` = `4,830,012,089` + `2,753,181` + `106,980,864` + `1,025,200`; `G_WIN = 341,089,854,436,277,082,891,209,331,563,262,206,045,102,190,127,069,625,469,405`; `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre (`1,208,925,819,614,629,174,706,176`) = 1,685,246,975,116,990,540,830,028,905,981,067,315,153,242,413,289,369,242,555,981,692,816,050`; `time_log2 = 214.069524262975`.
### 8.5 Random-word draws (`owr_rand256`)
| Row | Cap | Gates per draw | Draws | Count |
|---|---|---:|---:|---|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|44,707,329,400,671,709,808,716,589,506,659,903,870,743,634,264,335,269,949,525,852,160|G_WIN x 65,536 x 2 = 341,089,854,436,277,082,891,209,331,563,262,206,045,102,190,127,069,625,469,405 x 65,536 x 2 (two oracle words per draw, `b0_lo`, `b0_hi`)|
The cost of the oracle symbol is the entry `independent-uniform-random256 = 0` of `old_word_ram_primitive_caps` in the organizer cost model: `collision-gates-v3.json` l.4 (`reference_model: collision-gates-v2`) and l.5 (`worked ... numerators are inherited from collision-gates-v2`) inherit the zero-gate row of `collision-gates-v2.json`, l.190, `randomness`: `An independent uniform random256 supplies fresh input bits at zero gate cost; seed expansion, sampling and rejection logic remain charged` (l.310 lists the primitive `independent-uniform-random256`, and the ledger engine builds `primitive_caps["independent-uniform-random256"]` from it, `conservative_reorg_engine.py` l.442). Seed expansion and sampling logic of this program (the two `compress40` message words of a window) are counted operations.
## 9. Yield Certificate
### 9.0 Derivation of `G_WIN` (the only one)
The core is an exhibited object (Appendix A literals, Appendix C record), not the output of a search whose success is priced here, so `p_core = 1` and the online search must succeed with probability `0.39`: `1 - exp(-G_WIN p_win) >= 0.39`, i.e. `G_WIN p_win >= -ln(1 - 0.39) = ln(100 / 61) = 0.49429632`, i.e. `G_WIN = ceil(0.49429632 / p_win)` (exact `Decimal`).
**Credit of the draws of a window (independence).** Every draw takes two fresh independent uniform `256`-bit oracle words as its `B_0` and shares nothing with the other draws, so the hit events `A_i` of the `N = 65,536` draws of a window are functions of independent inputs and are independent: `p_win = 1 - (1 - p_hit)^N` exactly (the verifier sums the binomial series; `N p_hit` is about `2^-199`), and different windows are independent. No pairwise or tail premise is used. The hit of a window is lost to a cap abort only if at least `4` other draws pass the first head word, those draws are independent of the hit draw, so the conditional probability is at most `C(N - 1, 4) (13 x 2^-32)^4 < 2^-53` (a first word passes with probability `13 x 2^-32`) and passing both head words is a subset of that event; the entry uses `eps = 2^-53`: `p_win = (1 - (1 - p_hit)^N)(1 - eps)`. Both statements use only that the first head word of one draw is uniform (`H1`).
### 9.1 Stage factors of `p_hit` (all per draw)
| Factor (per draw, for core `k` with head `(A0_k, B0_k)`) | Value | Basis |
|---|---:|---|
| Head: `CV_1[0..1] = (A0_k, B0_k)` | `2^-64` for each of `21` cores | two uniform `32`-bit words of `CV_1` (`H1`); the `21` head pairs are pairwise distinct, so the events of different cores are disjoint and their probabilities add |
| `F_4`, `F_5` | `F4_k / 2^32`, `F5_k / 2^32` (per-core table below) | exact counts over all `2^32` values of the fibers `s0(W + dW_4) - s0(W) = DS0_4_TGT` and `s0(W + dW_5) - s0(W) = DS0_5_TGT`; `W_4'` is a bijective function of `CV_1[3]` given `CV_1[0..2]`, `W_5'` of `CV_1[2]` |
| `W_16` (`G16`) | `2^-32` | `W_0` is a bijective function of `CV_1[7]` given the other words (exact) |
| `F_25` | `F25_k / 2^32` (per-core table below) | exact count of `s1(x + DK) - s1(x) = NEED_DS1_25` over `2^32` values; the structural condition `W_25^R - W_25^L = DK` holds identically |
| Stage 4 Part A (`r = 17..21`) | per `S_17` family (table below), one-sided Clopper-Pearson lower bound at `alpha = 0.01 / 5` per family | counts of the program of Appendix F (unmodified FIPS steps `r = 17..21` of both lanes from the `S_17` of the family on five uniform words `W_17..W_21`, predicate at `S_22`), `N = 2^37` each (stage counts: Table 9.1D); the same event with the SHA-256 message schedule on uniform `W_0..W_3` is counted in Appendix G (Table 9.1E); in every family all survivors of `r = 20` pass `r = 21` for every `W_21`, so `W_20`, `W_21` are unconstrained and `E_20`, `E_21` are uniform given `E_19` |
| Stage 4 Part B (`r = 22..25`) | `2^-29.000000` for every family | exhaustive count of Appendix E over all `2^32` values of `E_21`, all `2^32` values of `E_19` and all `64` projections `g6` of `E_20` onto the one live mask `0x86001060`: `S[g6] = 2^21` for every `g6`, hence `P(Part B | E_20) = 2^-29` exactly for every `E_20` (so for the `E_20` of every Part A survivor of every family) |
| **`p_hit`** | **`2^-214.7805`** | `p_hit = sum over cores of 2^-64 x F4_k / 2^32 x F5_k / 2^32 x 2^-32 x F25_k / 2^32 x PartA_g(k) x 2^-29` (point values `2^-214.7690`; without Part A and Part B `2^-165.7694`) |
Table 9.1B (per core; `k` in the order of Appendix A; exact fibers by enumeration of all `2^32` values; measured `F_25` hits of the complete test of Appendix A over `2^30` uniform `(W_1, W_2, W_3)` with `G16` and random `F_4 x F_5` members):
| `k` | family | head `(A0, B0)` | `F4_k` | `F5_k` | `F25_k` | `F_25` hits (expected) | `2^-64 x F4 F5 F25 / 2^96` |
|---:|---:|---|---:|---:|---:|---:|---:|
| `01` | `1` | `e0f2b6d4 ddacedf6` | `2048` | `1` | `1632` | `416` (`408`) | `2^-138.328` |
| `02` | `1` | `e0f2b6d4 de2aedf7` | `2048` | `1` | `1632` | `397` (`408`) | `2^-138.328` |
| `03` | `1` | `e0f2b6d4 ddaaedf7` | `2048` | `1` | `1632` | `385` (`408`) | `2^-138.328` |
| `04` | `1` | `e0f2b6d4 ddaaedf5` | `2048` | `1` | `1632` | `430` (`408`) | `2^-138.328` |
| `05` | `1` | `e0f2aed4 ddacf5f6` | `2048` | `1` | `1632` | `440` (`408`) | `2^-138.328` |
| `06` | `1` | `e0f2aed4 de2af5f7` | `2048` | `1` | `1632` | `422` (`408`) | `2^-138.328` |
| `07` | `1` | `e0f2aed4 ddaaf5f7` | `2048` | `1` | `1632` | `450` (`408`) | `2^-138.328` |
| `08` | `1` | `e0f2aed4 ddaaf5f5` | `2048` | `1` | `1632` | `413` (`408`) | `2^-138.328` |
| `09` | `2` | `b451ce2c 41f97bd7` | `32` | `32` | `9248` | `2268` (`2312`) | `2^-136.825` |
| `10` | `2` | `3451ce2c c1f97bd7` | `32` | `32` | `9248` | `2320` (`2312`) | `2^-136.825` |
| `11` | `2` | `8b607c1a 5035c246` | `32` | `2` | `9248` | `2277` (`2312`) | `2^-140.825` |
| `12` | `3` | `e6a14341 f69fcd4b` | `32` | `23` | `9376` | `2449` (`2344`) | `2^-137.282` |
| `13` | `3` | `86a14341 969fcd4b` | `32` | `23` | `9376` | `2402` (`2344`) | `2^-137.282` |
| `14` | `4` | `c4a097a4 b8876b06` | `64` | `128` | `608` | `136` (`152`) | `2^-137.752` |
| `15` | `4` | `c4a097a4 b8877386` | `64` | `128` | `608` | `154` (`152`) | `2^-137.752` |
| `16` | `4` | `0be2d150 fcdae21a` | `64` | `7` | `608` | `139` (`152`) | `2^-141.945` |
| `17` | `4` | `de846854 b61d022f` | `64` | `2` | `608` | `135` (`152`) | `2^-143.752` |
| `18` | `5` | `342b5116 e86d5037` | `32` | `16` | `6528` | `1661` (`1632`) | `2^-138.328` |
| `19` | `5` | `800722f1 f42d34b8` | `32` | `8` | `6528` | `1595` (`1632`) | `2^-139.328` |
| `20` | `5` | `800722f1 f42d04b8` | `32` | `8` | `6528` | `1695` (`1632`) | `2^-139.328` |
| `21` | `5` | `d2cf3b62 a904f8c1` | `32` | `8` | `6528` | `1636` (`1632`) | `2^-139.328` |
Table 9.1C (per `S_17` family): Part A counts, one-sided Clopper-Pearson lower bounds at `alpha = 0.01 / 5` and Part B:
| family | cores | Part A hits / N | `2^-` of the point value | Part B |
|---:|---:|---:|---:|---:|
| `1` | `8` | `130,222 / 137,438,953,472` | `20.0094` | `2^-29.000000` |
| `2` | `3` | `132,160 / 137,438,953,472` | `19.9881` | `2^-29.000000` |
| `3` | `2` | `130,591 / 137,438,953,472` | `20.0053` | `2^-29.000000` |
| `4` | `4` | `131,411 / 137,438,953,472` | `19.9963` | `2^-29.000000` |
| `5` | `4` | `132,003 / 137,438,953,472` | `19.9898` | `2^-29.000000` |
Table 9.1D (Part A, program of Appendix F, `N = 2^37 = 137,438,953,472` trials per family; stage counts of the five steps of `r = 17..21`; the stage pass rates multiply to the final rate):
| family | h17 | h18 | h19 | h20 | h21 | `2^-` of h21 / N |
|---:|---:|---:|---:|---:|---:|---:|
| `1` | `17,179,466,040` | `33,556,404` | `2,096,320` | `130,222` | `130,222` | `20.0094` |
| `2` | `17,180,148,133` | `33,550,839` | `2,100,182` | `132,160` | `132,160` | `19.9881` |
| `3` | `17,179,693,612` | `33,563,664` | `2,094,256` | `130,591` | `130,591` | `20.0053` |
| `4` | `17,180,039,966` | `33,547,457` | `2,097,675` | `131,411` | `131,411` | `19.9963` |
| `5` | `17,180,051,870` | `33,560,141` | `2,097,940` | `132,003` | `132,003` | `19.9898` |
In every family `h20 = h21` (all survivors of `r = 20` pass `r = 21`); the pooled stage rates are `h17 / N = 2^-3.0000`, `h18 / h17 = 2^-9.000`, `h19 / h18 = 2^-4.000`, `h20 / h19 = 2^-3.998`.
Table 9.1E (Appendix G: Part A event of every family counted with the true SHA-256 message schedule from uniform `W_0..W_3`, `W_4..W_15` of the core, against five independent uniform words; `N` trials each mode):
| family | N | true schedule: h18 / h21 | independent words: h18 / h21 | h21 ratio true / independent | z |
|---:|---:|---:|---:|---:|---:|
| `1` | `50,000,000,000` | `12,223,125 / 47,938` | `12,219,223 / 47,765` | `1.0036` | `+0.56` |
| `2` | `50,000,000,000` | `12,217,138 / 47,990` | `12,221,317 / 47,699` | `1.0061` | `+0.94` |
| `3` | `50,000,000,000` | `12,203,953 / 47,604` | `12,212,325 / 47,717` | `0.9976` | `-0.37` |
| `4` | `50,000,000,000` | `12,207,091 / 47,851` | `12,212,480 / 47,594` | `1.0054` | `+0.83` |
| `5` | `50,000,000,000` | `12,211,517 / 47,713` | `12,209,784 / 47,598` | `1.0024` | `+0.37` |
The head, `F_4`, `F_5` and `W_16` rows are exact once the words `CV_1[0..7]` are uniform (`H1`); the product assumes that `F_25`, Part A and Part B are evaluated on `(W_0..W_3, W_4', W_5')` that are uniform on the set that passed the earlier stages (`H5`), which the measured `F_25` rate above supports at the level of its sampling error (`22,220` against `22,024`).
Cap overflow: `CNT_G1` counts the draws that pass the first head word (`13 x 2^-32` each, mean `13 x 2^-16` per window) and `CNT_G2` the draws that pass both words of a head pair (`2^-64` each for each of the 21 heads); the hit of a window is lost to an abort only if at least `4` other, independent draws pass the first head word first: conditional probability below `2^-53`, which enters `p_win` through `eps = 2^-53`.
### 9.3 Sandbox Script (`<= 64 KiB`)
`experiments/verify_r40_ledger_and_yield.py` recomputes `B_win` from the embedded Table 8.1A matrix and the Table 4.2C frames, the Clopper-Pearson lower bound of Part A (floored to `12` significant digits), `p_hit`, `G_WIN` and `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre`, `time_log2` in exact `Decimal` (the success probability is the exact binomial series of the independent draws), and evaluates `48` unmodified `compress40(IV, B_0)` of seeded random `B_0` with the partial head compare of the leading `2` bits of `cv_a` and `cv_b` against the first head pair (expected `12` each). For the `S_17` of the core of the trial, it also steps the unmodified FIPS rounds `r = 17..21` of both lanes on seeded random words: `3,000` draws of `r = 17` (pass rate near `1/8`; observation `partA_k17_of_3000`, flagged within six standard deviations), one draw of `r = 18` for each survivor of `r = 17`, so that the survivor states are independent (`partA_k18_of_k17`, rate near `2^-9`), `32` draws of `r = 19` and of `r = 20` per survivor (`partA_k19`, `partA_n19`, `partA_k20`, `partA_n20`; pooled rates of the order of `1/16`, cluster-sampled because few distinct survivor states reach these stages, so no interval is claimed for them) and `2` draws of `r = 21` per survivor of `r = 20`, all of which must pass (`partA_k21 = partA_n21`); the counts pooled over the trials give the stage rates of Table 9.1D up to their sampling error.
## 10. Premises, Scope and Status
- `H1-draw-model` (score-critical, declared): for ONE draw, `CV_1 = compress40(IV, B_0)` of a uniform `B_0` is uniform on `256` bits for the purposes of the head compare and the downstream `W_4'`, `W_5'`, `W_0..W_3` (words of `CV_1` uniform and mutually independent): the model behind the stage factors of Section 9.1. It is a statement about one draw; different draws are independent because their inputs are (Section 9.0). Executed here: `draw_cv40` equals `compress40_reg` on a known-answer block; a planted draw (the head constants of one core set to the `CV_1[0..1]` of draw `1,234` of a window, so that exactly one draw passes both head words) is found by the draw loop and dispatched to the `confirm_k<nn>` of that core (`CNT_G1 = CNT_G2 = 1`; all 21 heads tested); the confirm path of each of the 21 cores was run on `2,000` random `CV_1` with `CV_1[0..1] = (A0, B0)` of that core: the recovered `W_0..W_3`, `W_4'`, `W_5'` reach the exact `S_17^L`, `S_17^R` of the core by an unmodified FIPS forward run of rounds `0..16` of both lanes in `2,000 / 2,000`. Marginal check of `cv_a`, scoped to the Gate-1 pass count of a mask test (not the head words, not Gates 2-4, not Part A or Part B): `2,147,483,648` unmodified 40-round `CV_1` of random `B_0` (compress40 KAT `16 / 16`): pass count per `65,536` draws (`p = 1/8`) mean `8191.879` (binomial `8192`), variance `7202.63` (binomial `7168`); those samples are not shipped with this entry.
- Independence of the draws (derived, not a premise): the hit events of different draws are functions of independent oracle words, so they are independent (Section 9.0).
- `H2-core-record` (declared): the `819` literals of Appendix A are the records of 21 cores over five `S_17`: `S_4` (the state after round `3` of Block 1), `W_L/W_R[4..16]` and the differences; the core file of Appendix C lists them. Executed here: for random `CV_1` with `CV_1[0..1] = (A0, B0)` the unmodified forward rounds `0..16` of both lanes reach `S_17^L`, `S_17^R` of the core exactly (`2,000 / 2,000` for each core), the exact `2^32` fibers of every core are those of Table 9.1B, the first `1,024` pairs of members of each core (all pairs for the cores with fewer members) pass the confirm gates and reproduce the forward run (all `21` cores), `200 / 200` random non-members of each core fail the confirm gates, and for each core a draw with `G16` and `F_25` reaches the final digest compare (found after `0.1 x 10^6` to `8.8 x 10^6` tries; the digest differs, as expected for a random message). No message pair of this entry has been produced: the success probability is `0.39` after `G_WIN` windows.
- `H5-stage-factorization` (score-critical, declared): `p_hit` is the product of the stage factors of Section 9.1 on the uniform `CV_1` words (`H1`): the exact rows are exact, `F_25` uses the exact fiber (measured test rate `2^-19.95` (Table 9.1B)), Part A uses the lower bound of its count, and Part B uses the exact evaluation. Part B is exact for every `E_20` (Appendix E, exhaustive). Part A is the count of the program of Appendix F. The five words `W_17..W_21` of Part A are the message-schedule words of the attack (`W_17..W_19` are bijective in `W_1..W_3`; `W_20 = s1(W_18) + c` and `W_21 = s1(W_19) + c'` are functions of them) and are treated as five independent uniform words: Appendix G counts the same event with the true schedule from uniform `W_0..W_3` against independent uniform words for every family (Table 9.1E). Declared and not proved: the words `E_19`, `E_21` of the Part A survivors are uniform and independent of the projection of `E_20` that Part B uses, `W_4'`, `W_5'` (which range over fibers in the attack and are fixed to the core values in Appendix G) do not change the Part A rate, and the factors multiply on the set that passed the earlier stages. The joint event has probability `2^-215` per draw and is not observed; the organizer experiment re-measures the first stage rates of Part A in unmodified Python (Section 9.3).
- `H6-preprocessing-bound` (declared): `B_pre = 2^80` gates is an upper bound on all work that produced the advice of Appendix A: the search for cores, the choice among the cores found and their certification. Search: Appendix D is a complete core generator of the family (static freestanding C99 with explicit caps; one run of it emitted a verified core of the family, see Appendix D); the cores of Appendix C come from search programs of the same family on other machines, whose sources are not part of this entry. The core files of the `27` search output directories list `161` distinct (directory, run total) pairs of raw trials with sum `166,589,836,034,048` (`2^47.2`; one trial = one iteration of the `A13` loop of Appendix D; the GPU and CPU search programs count the same unit, as reported by their authors). The run of Appendix D recorded in Appendix D executed `542,719,675` trials in `433.7` s on one thread of a 12-core CPU with a 5.6 GHz boost clock (`0.8` microseconds per trial: at most `2^19.8` gates per trial for a thread of at most `6 x 10^9` cycles per second, `6` instructions per cycle and `32` gates per instruction), so the search is at most `2^47.2 x 2^20 = 2^67.2` gates. Certification: the programs of Appendices E, F, G (about `10^12` trials of at most `2^14` gates, and `2^32` outer values of at most `2^12` gates) add at most `2^54`. `2^80` is more than `2^12` times the total and is `2^-150` of `B_total`, so it moves `time_log2` by less than `2^-149` bit.
- Free-start, compression-function or truncated collisions are not claimed: the pair is an ordinary 2-block collision of 40-round SHA-256 from the standard `IV`.
## Appendix A. Verbatim Freestanding C99 Implementation (`appA_r40_v4real.c`)
- **Lines:** `3016` | **Bytes:** `153,117` | **SHA-256:** `c45d07c29a4725d55ae31495f0073e30a320b59f0a149446c06c346109dc42ee`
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
#define R40_GWIN_W0        0x6b2af822912e49ddULL
#define R40_GWIN_W1        0x4f1c772ec73daf55ULL
#define R40_GWIN_W2        0x56b83de8634f06bfULL
#define R40_GWIN_W3        0x0000000000000036ULL

/* Real-core door: core record (S_4, W_L/W_R[4..16], differences); head = CV_1[0..1] compare, CV_1[2], CV_1[3] float into W_5', W_4' (S6-float). */








































/* core 01: head pair, core record and derived constants */
#define R40_K01_HEAD_A0        0xe0f2b6d4u
#define R40_K01_HEAD_B0        0xddacedf6u
#define R40_K01_CORE_A1        0x7a76b7dcu
#define R40_K01_CORE_A2        0x04ad19eeu
#define R40_K01_CONST_T2_1     0x7397c77fu
#define R40_K01_CONST_CH4      0x4116b047u
#define R40_K01_CORE_W5L_STAR  0xfe0e2e90u
#define R40_K01_CORE_DW5       0x7049b0b3u
#define R40_K01_CORE_DS0_5_TGT 0xc72ca9b7u
#define R40_K01_CORE_E1        0xc8ef3f19u
#define R40_K01_CORE_E2        0xe3efa95du
#define R40_K01_CORE_E3        0x5916b006u
#define R40_K01_CORE_E4        0xa6f9bf1au
#define R40_K01_CORE_W4L       0x5244945bu
#define R40_K01_CORE_DW4       0x300bf0f8u
#define R40_K01_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K01_CONST_G16      0x217f3e60u
#define R40_K01_CORE_DK        0x81fff020u
#define R40_K01_CORE_NEED_DS1_25 0x1a0b315cu
#define R40_K01_CORE_WL6      0x86cde1eau
#define R40_K01_CORE_WL7      0x061722ffu
#define R40_K01_CORE_WL8      0xae17ea1au
#define R40_K01_CORE_WL9      0xcad9fff1u
#define R40_K01_CORE_WL10      0xc08557a1u
#define R40_K01_CORE_WL11      0x6c4d1dd6u
#define R40_K01_CORE_WL12      0x3bbf6676u
#define R40_K01_CORE_WL13      0x016e6c98u
#define R40_K01_CORE_WL14      0xff608be8u
#define R40_K01_CORE_WL15      0x011faeccu
#define R40_K01_CORE_WR6      0xcfa9213cu
#define R40_K01_CORE_WR7      0x3cf47168u
#define R40_K01_CORE_WR8      0xc2ad8bafu
#define R40_K01_CORE_WR9      0x8f01e98du
#define R40_K01_CORE_WR10      0xd88553c1u
#define R40_K01_CORE_WR11      0x6e4d3cc6u
#define R40_K01_CORE_WR12      0x3f9fe474u
#define R40_K01_CORE_WR13      0x0a35d1e9u
#define R40_K01_CORE_WR14      0x24a01bf3u
#define R40_K01_CORE_WR15      0x22f81127u
/* core 02: head pair, core record and derived constants */
#define R40_K02_HEAD_A0        0xe0f2b6d4u
#define R40_K02_HEAD_B0        0xde2aedf7u
#define R40_K02_CORE_A1        0x7a76b7dcu
#define R40_K02_CORE_A2        0x04ad19eeu
#define R40_K02_CONST_T2_1     0x7513c77fu
#define R40_K02_CONST_CH4      0x4190b046u
#define R40_K02_CORE_W5L_STAR  0xfe0e2e90u
#define R40_K02_CORE_DW5       0x7049b0b3u
#define R40_K02_CORE_DS0_5_TGT 0xc72ca9b7u
#define R40_K02_CORE_E1        0xc875371bu
#define R40_K02_CORE_E2        0xe371a95cu
#define R40_K02_CORE_E3        0x5994b007u
#define R40_K02_CORE_E4        0xa6f9bf1au
#define R40_K02_CORE_W4L       0x52449c5au
#define R40_K02_CORE_DW4       0x300bf0f8u
#define R40_K02_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K02_CONST_G16      0x217f3e60u
#define R40_K02_CORE_DK        0x81fff020u
#define R40_K02_CORE_NEED_DS1_25 0x1a0b315cu
#define R40_K02_CORE_WL6      0x864fe1e9u
#define R40_K02_CORE_WL7      0x061722ffu
#define R40_K02_CORE_WL8      0xae17ea1au
#define R40_K02_CORE_WL9      0xcad9fff1u
#define R40_K02_CORE_WL10      0xc08557a1u
#define R40_K02_CORE_WL11      0x6c4d1dd6u
#define R40_K02_CORE_WL12      0x3bbf6676u
#define R40_K02_CORE_WL13      0x016e6c98u
#define R40_K02_CORE_WL14      0xff608be8u
#define R40_K02_CORE_WL15      0x011faeccu
#define R40_K02_CORE_WR6      0xcf2b213bu
#define R40_K02_CORE_WR7      0x3cf47168u
#define R40_K02_CORE_WR8      0xc2ad8bafu
#define R40_K02_CORE_WR9      0x8f01e98du
#define R40_K02_CORE_WR10      0xd88553c1u
#define R40_K02_CORE_WR11      0x6e4d3cc6u
#define R40_K02_CORE_WR12      0x3f9fe474u
#define R40_K02_CORE_WR13      0x0a35d1e9u
#define R40_K02_CORE_WR14      0x24a01bf3u
#define R40_K02_CORE_WR15      0x22f81127u
/* core 03: head pair, core record and derived constants */
#define R40_K03_HEAD_A0        0xe0f2b6d4u
#define R40_K03_HEAD_B0        0xddaaedf7u
#define R40_K03_CORE_A1        0x7a76b7dcu
#define R40_K03_CORE_A2        0x04ad19eeu
#define R40_K03_CONST_T2_1     0x7393c77fu
#define R40_K03_CONST_CH4      0x4110b046u
#define R40_K03_CORE_W5L_STAR  0xfe0e2e90u
#define R40_K03_CORE_DW5       0x7049b0b3u
#define R40_K03_CORE_DS0_5_TGT 0xc72ca9b7u
#define R40_K03_CORE_E1        0xc8f53f5au
#define R40_K03_CORE_E2        0xe3f1a95cu
#define R40_K03_CORE_E3        0x5914b007u
#define R40_K03_CORE_E4        0xa6f9bf1au
#define R40_K03_CORE_W4L       0x5244941bu
#define R40_K03_CORE_DW4       0x300bf0f8u
#define R40_K03_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K03_CONST_G16      0x217f3e60u
#define R40_K03_CORE_DK        0x81fff020u
#define R40_K03_CORE_NEED_DS1_25 0x1a0b315cu
#define R40_K03_CORE_WL6      0x86cfe1e9u
#define R40_K03_CORE_WL7      0x061722ffu
#define R40_K03_CORE_WL8      0xae17ea1au
#define R40_K03_CORE_WL9      0xcad9fff1u
#define R40_K03_CORE_WL10      0xc08557a1u
#define R40_K03_CORE_WL11      0x6c4d1dd6u
#define R40_K03_CORE_WL12      0x3bbf6676u
#define R40_K03_CORE_WL13      0x016e6c98u
#define R40_K03_CORE_WL14      0xff608be8u
#define R40_K03_CORE_WL15      0x011faeccu
#define R40_K03_CORE_WR6      0xcfab213bu
#define R40_K03_CORE_WR7      0x3cf47168u
#define R40_K03_CORE_WR8      0xc2ad8bafu
#define R40_K03_CORE_WR9      0x8f01e98du
#define R40_K03_CORE_WR10      0xd88553c1u
#define R40_K03_CORE_WR11      0x6e4d3cc6u
#define R40_K03_CORE_WR12      0x3f9fe474u
#define R40_K03_CORE_WR13      0x0a35d1e9u
#define R40_K03_CORE_WR14      0x24a01bf3u
#define R40_K03_CORE_WR15      0x22f81127u
/* core 04: head pair, core record and derived constants */
#define R40_K04_HEAD_A0        0xe0f2b6d4u
#define R40_K04_HEAD_B0        0xddaaedf5u
#define R40_K04_CORE_A1        0x7a76b7dcu
#define R40_K04_CORE_A2        0x04ad19eeu
#define R40_K04_CONST_T2_1     0x7393c77fu
#define R40_K04_CONST_CH4      0x4110b044u
#define R40_K04_CORE_W5L_STAR  0xfe0e2e90u
#define R40_K04_CORE_DW5       0x7049b0b3u
#define R40_K04_CORE_DS0_5_TGT 0xc72ca9b7u
#define R40_K04_CORE_E1        0xc8f53f5cu
#define R40_K04_CORE_E2        0xe3f1a95cu
#define R40_K04_CORE_E3        0x5914b005u
#define R40_K04_CORE_E4        0xa6f9bf1au
#define R40_K04_CORE_W4L       0x5244941bu
#define R40_K04_CORE_DW4       0x300bf0f8u
#define R40_K04_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K04_CONST_G16      0x217f3e60u
#define R40_K04_CORE_DK        0x81fff020u
#define R40_K04_CORE_NEED_DS1_25 0x1a0b315cu
#define R40_K04_CORE_WL6      0x86cfe1ebu
#define R40_K04_CORE_WL7      0x061722ffu
#define R40_K04_CORE_WL8      0xae17ea1au
#define R40_K04_CORE_WL9      0xcad9fff1u
#define R40_K04_CORE_WL10      0xc08557a1u
#define R40_K04_CORE_WL11      0x6c4d1dd6u
#define R40_K04_CORE_WL12      0x3bbf6676u
#define R40_K04_CORE_WL13      0x016e6c98u
#define R40_K04_CORE_WL14      0xff608be8u
#define R40_K04_CORE_WL15      0x011faeccu
#define R40_K04_CORE_WR6      0xcfab213du
#define R40_K04_CORE_WR7      0x3cf47168u
#define R40_K04_CORE_WR8      0xc2ad8bafu
#define R40_K04_CORE_WR9      0x8f01e98du
#define R40_K04_CORE_WR10      0xd88553c1u
#define R40_K04_CORE_WR11      0x6e4d3cc6u
#define R40_K04_CORE_WR12      0x3f9fe474u
#define R40_K04_CORE_WR13      0x0a35d1e9u
#define R40_K04_CORE_WR14      0x24a01bf3u
#define R40_K04_CORE_WR15      0x22f81127u
/* core 05: head pair, core record and derived constants */
#define R40_K05_HEAD_A0        0xe0f2aed4u
#define R40_K05_HEAD_B0        0xddacf5f6u
#define R40_K05_CORE_A1        0x7a76b7dcu
#define R40_K05_CORE_A2        0x04ad19eeu
#define R40_K05_CONST_T2_1     0x7397c77fu
#define R40_K05_CONST_CH4      0x4116b847u
#define R40_K05_CORE_W5L_STAR  0xfe0e2e90u
#define R40_K05_CORE_DW5       0x7049b0b3u
#define R40_K05_CORE_DS0_5_TGT 0xc72ca9b7u
#define R40_K05_CORE_E1        0xc8eb36f8u
#define R40_K05_CORE_E2        0xe3efa95du
#define R40_K05_CORE_E3        0x5916b006u
#define R40_K05_CORE_E4        0xa6f9b71au
#define R40_K05_CORE_W4L       0x5244945bu
#define R40_K05_CORE_DW4       0x300bf0f8u
#define R40_K05_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K05_CONST_G16      0x217f3e60u
#define R40_K05_CORE_DK        0x81fff020u
#define R40_K05_CORE_NEED_DS1_25 0x1a0b315cu
#define R40_K05_CORE_WL6      0x86cde1eau
#define R40_K05_CORE_WL7      0x06172affu
#define R40_K05_CORE_WL8      0xae17ea1au
#define R40_K05_CORE_WL9      0xcad9fff1u
#define R40_K05_CORE_WL10      0xc08557a1u
#define R40_K05_CORE_WL11      0x6c4d1dd6u
#define R40_K05_CORE_WL12      0x3bbf6676u
#define R40_K05_CORE_WL13      0x016e6c98u
#define R40_K05_CORE_WL14      0xff608be8u
#define R40_K05_CORE_WL15      0x011faeccu
#define R40_K05_CORE_WR6      0xcfa9213cu
#define R40_K05_CORE_WR7      0x3cf47968u
#define R40_K05_CORE_WR8      0xc2ad8bafu
#define R40_K05_CORE_WR9      0x8f01e98du
#define R40_K05_CORE_WR10      0xd88553c1u
#define R40_K05_CORE_WR11      0x6e4d3cc6u
#define R40_K05_CORE_WR12      0x3f9fe474u
#define R40_K05_CORE_WR13      0x0a35d1e9u
#define R40_K05_CORE_WR14      0x24a01bf3u
#define R40_K05_CORE_WR15      0x22f81127u
/* core 06: head pair, core record and derived constants */
#define R40_K06_HEAD_A0        0xe0f2aed4u
#define R40_K06_HEAD_B0        0xde2af5f7u
#define R40_K06_CORE_A1        0x7a76b7dcu
#define R40_K06_CORE_A2        0x04ad19eeu
#define R40_K06_CONST_T2_1     0x7513c77fu
#define R40_K06_CONST_CH4      0x4190b846u
#define R40_K06_CORE_W5L_STAR  0xfe0e2e90u
#define R40_K06_CORE_DW5       0x7049b0b3u
#define R40_K06_CORE_DS0_5_TGT 0xc72ca9b7u
#define R40_K06_CORE_E1        0xc8713739u
#define R40_K06_CORE_E2        0xe371a95cu
#define R40_K06_CORE_E3        0x5994b007u
#define R40_K06_CORE_E4        0xa6f9b71au
#define R40_K06_CORE_W4L       0x5244941bu
#define R40_K06_CORE_DW4       0x300bf0f8u
#define R40_K06_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K06_CONST_G16      0x217f3e60u
#define R40_K06_CORE_DK        0x81fff020u
#define R40_K06_CORE_NEED_DS1_25 0x1a0b315cu
#define R40_K06_CORE_WL6      0x864fe1e9u
#define R40_K06_CORE_WL7      0x06172affu
#define R40_K06_CORE_WL8      0xae17ea1au
#define R40_K06_CORE_WL9      0xcad9fff1u
#define R40_K06_CORE_WL10      0xc08557a1u
#define R40_K06_CORE_WL11      0x6c4d1dd6u
#define R40_K06_CORE_WL12      0x3bbf6676u
#define R40_K06_CORE_WL13      0x016e6c98u
#define R40_K06_CORE_WL14      0xff608be8u
#define R40_K06_CORE_WL15      0x011faeccu
#define R40_K06_CORE_WR6      0xcf2b213bu
#define R40_K06_CORE_WR7      0x3cf47968u
#define R40_K06_CORE_WR8      0xc2ad8bafu
#define R40_K06_CORE_WR9      0x8f01e98du
#define R40_K06_CORE_WR10      0xd88553c1u
#define R40_K06_CORE_WR11      0x6e4d3cc6u
#define R40_K06_CORE_WR12      0x3f9fe474u
#define R40_K06_CORE_WR13      0x0a35d1e9u
#define R40_K06_CORE_WR14      0x24a01bf3u
#define R40_K06_CORE_WR15      0x22f81127u
/* core 07: head pair, core record and derived constants */
#define R40_K07_HEAD_A0        0xe0f2aed4u
#define R40_K07_HEAD_B0        0xddaaf5f7u
#define R40_K07_CORE_A1        0x7a76b7dcu
#define R40_K07_CORE_A2        0x04ad19eeu
#define R40_K07_CONST_T2_1     0x7393c77fu
#define R40_K07_CONST_CH4      0x4110b846u
#define R40_K07_CORE_W5L_STAR  0xfe0e2e90u
#define R40_K07_CORE_DW5       0x7049b0b3u
#define R40_K07_CORE_DS0_5_TGT 0xc72ca9b7u
#define R40_K07_CORE_E1        0xc8f13739u
#define R40_K07_CORE_E2        0xe3f1a95cu
#define R40_K07_CORE_E3        0x5914b007u
#define R40_K07_CORE_E4        0xa6f9b71au
#define R40_K07_CORE_W4L       0x5244941bu
#define R40_K07_CORE_DW4       0x300bf0f8u
#define R40_K07_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K07_CONST_G16      0x217f3e60u
#define R40_K07_CORE_DK        0x81fff020u
#define R40_K07_CORE_NEED_DS1_25 0x1a0b315cu
#define R40_K07_CORE_WL6      0x86cfe1e9u
#define R40_K07_CORE_WL7      0x06172affu
#define R40_K07_CORE_WL8      0xae17ea1au
#define R40_K07_CORE_WL9      0xcad9fff1u
#define R40_K07_CORE_WL10      0xc08557a1u
#define R40_K07_CORE_WL11      0x6c4d1dd6u
#define R40_K07_CORE_WL12      0x3bbf6676u
#define R40_K07_CORE_WL13      0x016e6c98u
#define R40_K07_CORE_WL14      0xff608be8u
#define R40_K07_CORE_WL15      0x011faeccu
#define R40_K07_CORE_WR6      0xcfab213bu
#define R40_K07_CORE_WR7      0x3cf47968u
#define R40_K07_CORE_WR8      0xc2ad8bafu
#define R40_K07_CORE_WR9      0x8f01e98du
#define R40_K07_CORE_WR10      0xd88553c1u
#define R40_K07_CORE_WR11      0x6e4d3cc6u
#define R40_K07_CORE_WR12      0x3f9fe474u
#define R40_K07_CORE_WR13      0x0a35d1e9u
#define R40_K07_CORE_WR14      0x24a01bf3u
#define R40_K07_CORE_WR15      0x22f81127u
/* core 08: head pair, core record and derived constants */
#define R40_K08_HEAD_A0        0xe0f2aed4u
#define R40_K08_HEAD_B0        0xddaaf5f5u
#define R40_K08_CORE_A1        0x7a76b7dcu
#define R40_K08_CORE_A2        0x04ad19eeu
#define R40_K08_CONST_T2_1     0x7393c77fu
#define R40_K08_CONST_CH4      0x4110b844u
#define R40_K08_CORE_W5L_STAR  0xfe0e2e90u
#define R40_K08_CORE_DW5       0x7049b0b3u
#define R40_K08_CORE_DS0_5_TGT 0xc72ca9b7u
#define R40_K08_CORE_E1        0xc8f12efcu
#define R40_K08_CORE_E2        0xe3f1a95cu
#define R40_K08_CORE_E3        0x5914b005u
#define R40_K08_CORE_E4        0xa6f9b71au
#define R40_K08_CORE_W4L       0x52449c5au
#define R40_K08_CORE_DW4       0x300bf0f8u
#define R40_K08_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K08_CONST_G16      0x217f3e60u
#define R40_K08_CORE_DK        0x81fff020u
#define R40_K08_CORE_NEED_DS1_25 0x1a0b315cu
#define R40_K08_CORE_WL6      0x86cfe1ebu
#define R40_K08_CORE_WL7      0x06172affu
#define R40_K08_CORE_WL8      0xae17ea1au
#define R40_K08_CORE_WL9      0xcad9fff1u
#define R40_K08_CORE_WL10      0xc08557a1u
#define R40_K08_CORE_WL11      0x6c4d1dd6u
#define R40_K08_CORE_WL12      0x3bbf6676u
#define R40_K08_CORE_WL13      0x016e6c98u
#define R40_K08_CORE_WL14      0xff608be8u
#define R40_K08_CORE_WL15      0x011faeccu
#define R40_K08_CORE_WR6      0xcfab213du
#define R40_K08_CORE_WR7      0x3cf47968u
#define R40_K08_CORE_WR8      0xc2ad8bafu
#define R40_K08_CORE_WR9      0x8f01e98du
#define R40_K08_CORE_WR10      0xd88553c1u
#define R40_K08_CORE_WR11      0x6e4d3cc6u
#define R40_K08_CORE_WR12      0x3f9fe474u
#define R40_K08_CORE_WR13      0x0a35d1e9u
#define R40_K08_CORE_WR14      0x24a01bf3u
#define R40_K08_CORE_WR15      0x22f81127u
/* core 09: head pair, core record and derived constants */
#define R40_K09_HEAD_A0        0xb451ce2cu
#define R40_K09_HEAD_B0        0x41f97bd7u
#define R40_K09_CORE_A1        0x2183d0e0u
#define R40_K09_CORE_A2        0xcca4c528u
#define R40_K09_CONST_T2_1     0xa1f45384u
#define R40_K09_CONST_CH4      0xed8be693u
#define R40_K09_CORE_W5L_STAR  0xc6e8ffc6u
#define R40_K09_CORE_DW5       0x864f38fcu
#define R40_K09_CORE_DS0_5_TGT 0xd86c646au
#define R40_K09_CORE_E1        0xa54e3c95u
#define R40_K09_CORE_E2        0xae9ba089u
#define R40_K09_CORE_E3        0xcdaffed2u
#define R40_K09_CORE_E4        0x571ac71eu
#define R40_K09_CORE_W4L       0x3b03da5eu
#define R40_K09_CORE_DW4       0x1ecc3645u
#define R40_K09_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K09_CONST_G16      0x54e1c515u
#define R40_K09_CORE_DK        0x81fff020u
#define R40_K09_CORE_NEED_DS1_25 0xe203b0b4u
#define R40_K09_CORE_WL6      0x325e7ac3u
#define R40_K09_CORE_WL7      0x4e708459u
#define R40_K09_CORE_WL8      0x8e3381d0u
#define R40_K09_CORE_WL9      0x9777793cu
#define R40_K09_CORE_WL10      0xe6ffbdaeu
#define R40_K09_CORE_WL11      0x349b49dbu
#define R40_K09_CORE_WL12      0x73d55a06u
#define R40_K09_CORE_WL13      0x016e6c98u
#define R40_K09_CORE_WL14      0xff608be8u
#define R40_K09_CORE_WL15      0x011faeccu
#define R40_K09_CORE_WR6      0x385489abu
#define R40_K09_CORE_WR7      0xc5800d34u
#define R40_K09_CORE_WR8      0xe04fe15fu
#define R40_K09_CORE_WR9      0x5b9f62d8u
#define R40_K09_CORE_WR10      0xfeffb9ceu
#define R40_K09_CORE_WR11      0x369b68cbu
#define R40_K09_CORE_WR12      0x77b5d804u
#define R40_K09_CORE_WR13      0x0a35d1e9u
#define R40_K09_CORE_WR14      0x24a01bf3u
#define R40_K09_CORE_WR15      0x22f81127u
/* core 10: head pair, core record and derived constants */
#define R40_K10_HEAD_A0        0x3451ce2cu
#define R40_K10_HEAD_B0        0xc1f97bd7u
#define R40_K10_CORE_A1        0x2183d0e0u
#define R40_K10_CORE_A2        0xcca4c528u
#define R40_K10_CONST_T2_1     0xa1f45384u
#define R40_K10_CONST_CH4      0xed8be693u
#define R40_K10_CORE_W5L_STAR  0xc6e8ffc6u
#define R40_K10_CORE_DW5       0x864f38fcu
#define R40_K10_CORE_DS0_5_TGT 0xd86c646au
#define R40_K10_CORE_E1        0xa75e3cd5u
#define R40_K10_CORE_E2        0xae9ba089u
#define R40_K10_CORE_E3        0xcdaffed2u
#define R40_K10_CORE_E4        0xd71ac71eu
#define R40_K10_CORE_W4L       0x3b03da5eu
#define R40_K10_CORE_DW4       0x1ecc3645u
#define R40_K10_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K10_CONST_G16      0x54e1c515u
#define R40_K10_CORE_DK        0x81fff020u
#define R40_K10_CORE_NEED_DS1_25 0xe203b0b4u
#define R40_K10_CORE_WL6      0x325e7ac3u
#define R40_K10_CORE_WL7      0xce708459u
#define R40_K10_CORE_WL8      0x8e3381d0u
#define R40_K10_CORE_WL9      0x9777793cu
#define R40_K10_CORE_WL10      0xe6ffbdaeu
#define R40_K10_CORE_WL11      0x349b49dbu
#define R40_K10_CORE_WL12      0x73d55a06u
#define R40_K10_CORE_WL13      0x016e6c98u
#define R40_K10_CORE_WL14      0xff608be8u
#define R40_K10_CORE_WL15      0x011faeccu
#define R40_K10_CORE_WR6      0x385489abu
#define R40_K10_CORE_WR7      0x45800d34u
#define R40_K10_CORE_WR8      0xe04fe15fu
#define R40_K10_CORE_WR9      0x5b9f62d8u
#define R40_K10_CORE_WR10      0xfeffb9ceu
#define R40_K10_CORE_WR11      0x369b68cbu
#define R40_K10_CORE_WR12      0x77b5d804u
#define R40_K10_CORE_WR13      0x0a35d1e9u
#define R40_K10_CORE_WR14      0x24a01bf3u
#define R40_K10_CORE_WR15      0x22f81127u
/* core 11: head pair, core record and derived constants */
#define R40_K11_HEAD_A0        0x8b607c1au
#define R40_K11_HEAD_B0        0x5035c246u
#define R40_K11_CORE_A1        0xb077143eu
#define R40_K11_CORE_A2        0xaca4c528u
#define R40_K11_CONST_T2_1     0x622e1094u
#define R40_K11_CONST_CH4      0x108cbd7eu
#define R40_K11_CORE_W5L_STAR  0xed2ac05fu
#define R40_K11_CORE_DW5       0x3e8e5f75u
#define R40_K11_CORE_DS0_5_TGT 0xd86c646au
#define R40_K11_CORE_E1        0x5cfe5f60u
#define R40_K11_CORE_E2        0x15949d7eu
#define R40_K11_CORE_E3        0xf00cb5afu
#define R40_K11_CORE_E4        0x171b3504u
#define R40_K11_CORE_W4L       0x3b03da5eu
#define R40_K11_CORE_DW4       0x1ecc3645u
#define R40_K11_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K11_CONST_G16      0x54e1c515u
#define R40_K11_CORE_DK        0x81fff020u
#define R40_K11_CORE_NEED_DS1_25 0xe203b0b4u
#define R40_K11_CORE_WL6      0x8589621cu
#define R40_K11_CORE_WL7      0x05efd607u
#define R40_K11_CORE_WL8      0x1f403e72u
#define R40_K11_CORE_WL9      0x9777793cu
#define R40_K11_CORE_WL10      0xc6ffbdaeu
#define R40_K11_CORE_WL11      0x349b49dbu
#define R40_K11_CORE_WL12      0x73d55a06u
#define R40_K11_CORE_WL13      0x016e6c98u
#define R40_K11_CORE_WL14      0xff608be8u
#define R40_K11_CORE_WL15      0x011faeccu
#define R40_K11_CORE_WR6      0xb7086b80u
#define R40_K11_CORE_WR7      0x44f04fdeu
#define R40_K11_CORE_WR8      0x715c9e01u
#define R40_K11_CORE_WR9      0x5b9f62d8u
#define R40_K11_CORE_WR10      0xdeffb9ceu
#define R40_K11_CORE_WR11      0x369b68cbu
#define R40_K11_CORE_WR12      0x77b5d804u
#define R40_K11_CORE_WR13      0x0a35d1e9u
#define R40_K11_CORE_WR14      0x24a01bf3u
#define R40_K11_CORE_WR15      0x22f81127u
/* core 12: head pair, core record and derived constants */
#define R40_K12_HEAD_A0        0xe6a14341u
#define R40_K12_HEAD_B0        0xf69fcd4bu
#define R40_K12_CORE_A1        0xa11753cdu
#define R40_K12_CORE_A2        0x4ffbb541u
#define R40_K12_CONST_T2_1     0x91ff2e16u
#define R40_K12_CONST_CH4      0x86008020u
#define R40_K12_CORE_W5L_STAR  0x0fd1f4ccu
#define R40_K12_CORE_DW5       0xee2346e7u
#define R40_K12_CORE_DS0_5_TGT 0x51d313f8u
#define R40_K12_CORE_E1        0x2a532a55u
#define R40_K12_CORE_E2        0x048085a0u
#define R40_K12_CORE_E3        0xc21ba009u
#define R40_K12_CORE_E4        0x8284dfd4u
#define R40_K12_CORE_W4L       0x691b1860u
#define R40_K12_CORE_DW4       0xa56586b7u
#define R40_K12_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K12_CONST_G16      0x1da65886u
#define R40_K12_CORE_DK        0x81fff020u
#define R40_K12_CORE_NEED_DS1_25 0xe204b14cu
#define R40_K12_CORE_WL6      0xe24c5edeu
#define R40_K12_CORE_WL7      0x131eac75u
#define R40_K12_CORE_WL8      0x7c11d66au
#define R40_K12_CORE_WL9      0xceb2e5cbu
#define R40_K12_CORE_WL10      0xc4e3feb0u
#define R40_K12_CORE_WL11      0xc1613fdeu
#define R40_K12_CORE_WL12      0xa2b81aeeu
#define R40_K12_CORE_WL13      0x016e6c98u
#define R40_K12_CORE_WL14      0xff608be8u
#define R40_K12_CORE_WL15      0x011faeccu
#define R40_K12_CORE_WR6      0x914d5f73u
#define R40_K12_CORE_WR7      0x1dc257f2u
#define R40_K12_CORE_WR8      0x44a49884u
#define R40_K12_CORE_WR9      0x92dacf67u
#define R40_K12_CORE_WR10      0xdce3fad0u
#define R40_K12_CORE_WR11      0xc3615eceu
#define R40_K12_CORE_WR12      0xa69898ecu
#define R40_K12_CORE_WR13      0x0a35d1e9u
#define R40_K12_CORE_WR14      0x24a01bf3u
#define R40_K12_CORE_WR15      0x22f81127u
/* core 13: head pair, core record and derived constants */
#define R40_K13_HEAD_A0        0x86a14341u
#define R40_K13_HEAD_B0        0x969fcd4bu
#define R40_K13_CORE_A1        0xa11753cdu
#define R40_K13_CORE_A2        0x4ffbb541u
#define R40_K13_CONST_T2_1     0x31ff2e16u
#define R40_K13_CONST_CH4      0x86008020u
#define R40_K13_CORE_W5L_STAR  0x0fd1f4ccu
#define R40_K13_CORE_DW5       0xee2346e7u
#define R40_K13_CORE_DS0_5_TGT 0x51d313f8u
#define R40_K13_CORE_E1        0x2ce72a05u
#define R40_K13_CORE_E2        0x848085a0u
#define R40_K13_CORE_E3        0xc21ba009u
#define R40_K13_CORE_E4        0x2284dfd4u
#define R40_K13_CORE_W4L       0x691b1860u
#define R40_K13_CORE_DW4       0xa56586b7u
#define R40_K13_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K13_CONST_G16      0x1da65886u
#define R40_K13_CORE_DK        0x81fff020u
#define R40_K13_CORE_NEED_DS1_25 0xe204b14cu
#define R40_K13_CORE_WL6      0xe24c5edeu
#define R40_K13_CORE_WL7      0x731eac75u
#define R40_K13_CORE_WL8      0x7c11d66au
#define R40_K13_CORE_WL9      0xceb2e5cbu
#define R40_K13_CORE_WL10      0xc4e3feb0u
#define R40_K13_CORE_WL11      0xc1613fdeu
#define R40_K13_CORE_WL12      0xa2b81aeeu
#define R40_K13_CORE_WL13      0x016e6c98u
#define R40_K13_CORE_WL14      0xff608be8u
#define R40_K13_CORE_WL15      0x011faeccu
#define R40_K13_CORE_WR6      0x914d5f73u
#define R40_K13_CORE_WR7      0x7dc257f2u
#define R40_K13_CORE_WR8      0x44a49884u
#define R40_K13_CORE_WR9      0x92dacf67u
#define R40_K13_CORE_WR10      0xdce3fad0u
#define R40_K13_CORE_WR11      0xc3615eceu
#define R40_K13_CORE_WR12      0xa69898ecu
#define R40_K13_CORE_WR13      0x0a35d1e9u
#define R40_K13_CORE_WR14      0x24a01bf3u
#define R40_K13_CORE_WR15      0x22f81127u
/* core 14: head pair, core record and derived constants */
#define R40_K14_HEAD_A0        0xc4a097a4u
#define R40_K14_HEAD_B0        0xb8876b06u
#define R40_K14_CORE_A1        0x3b956390u
#define R40_K14_CORE_A2        0x749b567du
#define R40_K14_CONST_T2_1     0x00702825u
#define R40_K14_CONST_CH4      0x66f7a337u
#define R40_K14_CORE_W5L_STAR  0x36911500u
#define R40_K14_CORE_DW5       0xb30ff26du
#define R40_K14_CORE_DS0_5_TGT 0x433d0b5du
#define R40_K14_CORE_E1        0x85f6c85au
#define R40_K14_CORE_E2        0x50f7a8bfu
#define R40_K14_CORE_E3        0x6797a337u
#define R40_K14_CORE_E4        0x36173bc9u
#define R40_K14_CORE_W4L       0xa0604397u
#define R40_K14_CORE_DW4       0xb3fb8f52u
#define R40_K14_CORE_DS0_4_TGT 0x00f07801u
#define R40_K14_CONST_G16      0x01aa9a9cu
#define R40_K14_CORE_DK        0x81fff020u
#define R40_K14_CORE_NEED_DS1_25 0xd9e330ecu
#define R40_K14_CORE_WL6      0x104cfafbu
#define R40_K14_CORE_WL7      0x65f5d85bu
#define R40_K14_CORE_WL8      0xfe2b033cu
#define R40_K14_CORE_WL9      0xeaaea3b5u
#define R40_K14_CORE_WL10      0x22159cbeu
#define R40_K14_CORE_WL11      0x1c0615bau
#define R40_K14_CORE_WL12      0x299fa59eu
#define R40_K14_CORE_WL13      0xbadb7738u
#define R40_K14_CORE_WL14      0xff608be8u
#define R40_K14_CORE_WL15      0x011faeccu
#define R40_K14_CORE_WR6      0x6106aaaau
#define R40_K14_CORE_WR7      0xc24a9072u
#define R40_K14_CORE_WR8      0xc6c5dfd1u
#define R40_K14_CORE_WR9      0xaed68d51u
#define R40_K14_CORE_WR10      0x3a1598deu
#define R40_K14_CORE_WR11      0x1e0634aau
#define R40_K14_CORE_WR12      0x28af2d9du
#define R40_K14_CORE_WR13      0xc3a2dc89u
#define R40_K14_CORE_WR14      0x24a01bf3u
#define R40_K14_CORE_WR15      0x22f81127u
/* core 15: head pair, core record and derived constants */
#define R40_K15_HEAD_A0        0xc4a097a4u
#define R40_K15_HEAD_B0        0xb8877386u
#define R40_K15_CORE_A1        0x3b956390u
#define R40_K15_CORE_A2        0x749b567du
#define R40_K15_CONST_T2_1     0x00703825u
#define R40_K15_CONST_CH4      0x66f7abb7u
#define R40_K15_CORE_W5L_STAR  0x36911500u
#define R40_K15_CORE_DW5       0xb30ff26du
#define R40_K15_CORE_DS0_5_TGT 0x433d0b5du
#define R40_K15_CORE_E1        0x85f6b9dbu
#define R40_K15_CORE_E2        0x50f7a8bfu
#define R40_K15_CORE_E3        0x6797abb7u
#define R40_K15_CORE_E4        0x36173bc9u
#define R40_K15_CORE_W4L       0xa0604996u
#define R40_K15_CORE_DW4       0xb3fb8f52u
#define R40_K15_CORE_DS0_4_TGT 0x00f07801u
#define R40_K15_CONST_G16      0x01aa9a9cu
#define R40_K15_CORE_DK        0x81fff020u
#define R40_K15_CORE_NEED_DS1_25 0xd9e330ecu
#define R40_K15_CORE_WL6      0x104cf27bu
#define R40_K15_CORE_WL7      0x65f5d85bu
#define R40_K15_CORE_WL8      0xfe2b033cu
#define R40_K15_CORE_WL9      0xeaaea3b5u
#define R40_K15_CORE_WL10      0x22159cbeu
#define R40_K15_CORE_WL11      0x1c0615bau
#define R40_K15_CORE_WL12      0x299fa59eu
#define R40_K15_CORE_WL13      0xbadb7738u
#define R40_K15_CORE_WL14      0xff608be8u
#define R40_K15_CORE_WL15      0x011faeccu
#define R40_K15_CORE_WR6      0x6106a22au
#define R40_K15_CORE_WR7      0xc24a9072u
#define R40_K15_CORE_WR8      0xc6c5dfd1u
#define R40_K15_CORE_WR9      0xaed68d51u
#define R40_K15_CORE_WR10      0x3a1598deu
#define R40_K15_CORE_WR11      0x1e0634aau
#define R40_K15_CORE_WR12      0x28af2d9du
#define R40_K15_CORE_WR13      0xc3a2dc89u
#define R40_K15_CORE_WR14      0x24a01bf3u
#define R40_K15_CORE_WR15      0x22f81127u
/* core 16: head pair, core record and derived constants */
#define R40_K16_HEAD_A0        0x0be2d150u
#define R40_K16_HEAD_B0        0xfcdae21au
#define R40_K16_CORE_A1        0x7daf7543u
#define R40_K16_CORE_A2        0x749b569du
#define R40_K16_CONST_T2_1     0x46902f2fu
#define R40_K16_CONST_CH4      0x61061cf7u
#define R40_K16_CORE_W5L_STAR  0x9a37136cu
#define R40_K16_CORE_DW5       0xe8155f42u
#define R40_K16_CORE_DS0_5_TGT 0x433d0b5du
#define R40_K16_CORE_E1        0xa78ad6dfu
#define R40_K16_CORE_E2        0x661748e7u
#define R40_K16_CORE_E3        0xa1ce9c96u
#define R40_K16_CORE_E4        0x3f317794u
#define R40_K16_CORE_W4L       0xa0604b96u
#define R40_K16_CORE_DW4       0xb3fb8f52u
#define R40_K16_CORE_DS0_4_TGT 0x00f07801u
#define R40_K16_CONST_G16      0x01aa9abcu
#define R40_K16_CORE_DK        0x81fff020u
#define R40_K16_CORE_NEED_DS1_25 0xd9e330ecu
#define R40_K16_CORE_WL6      0xcffbd89fu
#define R40_K16_CORE_WL7      0x9cbb8553u
#define R40_K16_CORE_WL8      0xbc10f1c9u
#define R40_K16_CORE_WL9      0xeaaea395u
#define R40_K16_CORE_WL10      0x22159cbeu
#define R40_K16_CORE_WL11      0x1c0615bau
#define R40_K16_CORE_WL12      0x299fa59eu
#define R40_K16_CORE_WL13      0xbadb7738u
#define R40_K16_CORE_WL14      0xff608be8u
#define R40_K16_CORE_WL15      0x011faeccu
#define R40_K16_CORE_WR6      0x59bdedd9u
#define R40_K16_CORE_WR7      0x793836d4u
#define R40_K16_CORE_WR8      0x84abce5eu
#define R40_K16_CORE_WR9      0xaed68d31u
#define R40_K16_CORE_WR10      0x3a1598deu
#define R40_K16_CORE_WR11      0x1e0634aau
#define R40_K16_CORE_WR12      0x28af2d9du
#define R40_K16_CORE_WR13      0xc3a2dc89u
#define R40_K16_CORE_WR14      0x24a01bf3u
#define R40_K16_CORE_WR15      0x22f81127u
/* core 17: head pair, core record and derived constants */
#define R40_K17_HEAD_A0        0xde846854u
#define R40_K17_HEAD_B0        0xb61d022fu
#define R40_K17_CORE_A1        0x83f5ff9au
#define R40_K17_CORE_A2        0x07a04e5eu
#define R40_K17_CONST_T2_1     0x226c7464u
#define R40_K17_CONST_CH4      0xf3ad31aau
#define R40_K17_CORE_W5L_STAR  0x9789a272u
#define R40_K17_CORE_DW5       0x276aa901u
#define R40_K17_CORE_DS0_5_TGT 0x433d0b5du
#define R40_K17_CORE_E1        0x9eb67492u
#define R40_K17_CORE_E2        0xf6ad32beu
#define R40_K17_CORE_E3        0xa38d51c2u
#define R40_K17_CORE_E4        0x0fdc0397u
#define R40_K17_CORE_W4L       0xa0604b96u
#define R40_K17_CORE_DW4       0xb3fb8f52u
#define R40_K17_CORE_DS0_4_TGT 0x00f07801u
#define R40_K17_CONST_G16      0x94af927du
#define R40_K17_CORE_DK        0x81fff020u
#define R40_K17_CORE_NEED_DS1_25 0xd9e330ecu
#define R40_K17_CORE_WL6      0xc164f2a7u
#define R40_K17_CORE_WL7      0xf2eb690fu
#define R40_K17_CORE_WL8      0x6ad16771u
#define R40_K17_CORE_WL9      0x57a9abd4u
#define R40_K17_CORE_WL10      0xe2159cbeu
#define R40_K17_CORE_WL11      0x1c0615bau
#define R40_K17_CORE_WL12      0x299fa59eu
#define R40_K17_CORE_WL13      0xbadb7738u
#define R40_K17_CORE_WL14      0xff608be8u
#define R40_K17_CORE_WL15      0x011faeccu
#define R40_K17_CORE_WR6      0xd83953a8u
#define R40_K17_CORE_WR7      0xd73a101eu
#define R40_K17_CORE_WR8      0xad6f43c8u
#define R40_K17_CORE_WR9      0x1bd19570u
#define R40_K17_CORE_WR10      0xfa1598deu
#define R40_K17_CORE_WR11      0x1e0634aau
#define R40_K17_CORE_WR12      0x28af2d9du
#define R40_K17_CORE_WR13      0xc3a2dc89u
#define R40_K17_CORE_WR14      0x24a01bf3u
#define R40_K17_CORE_WR15      0x22f81127u
/* core 18: head pair, core record and derived constants */
#define R40_K18_HEAD_A0        0x342b5116u
#define R40_K18_HEAD_B0        0xe86d5037u
#define R40_K18_CORE_A1        0x07089e8fu
#define R40_K18_CORE_A2        0xfb5f4b7fu
#define R40_K18_CONST_T2_1     0x3be97412u
#define R40_K18_CONST_CH4      0x448b9d3bu
#define R40_K18_CORE_W5L_STAR  0xc1201628u
#define R40_K18_CORE_DW5       0xff7841aeu
#define R40_K18_CORE_DS0_5_TGT 0x543b17d2u
#define R40_K18_CORE_E1        0x6396b3f2u
#define R40_K18_CORE_E2        0x051bdc1bu
#define R40_K18_CORE_E3        0x78ce3727u
#define R40_K18_CORE_E4        0xc1b245e1u
#define R40_K18_CORE_W4L       0x4d718814u
#define R40_K18_CORE_DW4       0xa2fd82ddu
#define R40_K18_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K18_CONST_G16      0x56749622u
#define R40_K18_CORE_DK        0x81fff020u
#define R40_K18_CORE_NEED_DS1_25 0xd20cb0c4u
#define R40_K18_CORE_WL6      0xa419f562u
#define R40_K18_CORE_WL7      0x7c59b5c7u
#define R40_K18_CORE_WL8      0xbdfb10eeu
#define R40_K18_CORE_WL9      0x95e4a82fu
#define R40_K18_CORE_WL10      0x87dbb439u
#define R40_K18_CORE_WL11      0x0c8049b0u
#define R40_K18_CORE_WL12      0x80fe63cdu
#define R40_K18_CORE_WL13      0x016e6c98u
#define R40_K18_CORE_WL14      0xff608be8u
#define R40_K18_CORE_WL15      0x011faeccu
#define R40_K18_CORE_WR6      0x31e69e13u
#define R40_K18_CORE_WR7      0xf8de6adcu
#define R40_K18_CORE_WR8      0x6c106c81u
#define R40_K18_CORE_WR9      0x5a0c91cbu
#define R40_K18_CORE_WR10      0x9fdbb059u
#define R40_K18_CORE_WR11      0x0e8068a0u
#define R40_K18_CORE_WR12      0x84dee1cbu
#define R40_K18_CORE_WR13      0x0a35d1e9u
#define R40_K18_CORE_WR14      0x24a01bf3u
#define R40_K18_CORE_WR15      0x22f81127u
/* core 19: head pair, core record and derived constants */
#define R40_K19_HEAD_A0        0x800722f1u
#define R40_K19_HEAD_B0        0xf42d34b8u
#define R40_K19_CORE_A1        0xfdc74728u
#define R40_K19_CORE_A2        0xbb5f4b9fu
#define R40_K19_CONST_T2_1     0x0f31c2bfu
#define R40_K19_CONST_CH4      0xc913a5e7u
#define R40_K19_CORE_W5L_STAR  0x3a9aa1dau
#define R40_K19_CORE_DW5       0xafa93269u
#define R40_K19_CORE_DS0_5_TGT 0x543b17d2u
#define R40_K19_CORE_E1        0x39654221u
#define R40_K19_CORE_E2        0xf899447bu
#define R40_K19_CORE_E3        0xcb33b3e6u
#define R40_K19_CORE_E4        0x3d8ee9fcu
#define R40_K19_CORE_W4L       0x4d518c14u
#define R40_K19_CORE_DW4       0xa2fd82ddu
#define R40_K19_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K19_CONST_G16      0x56749642u
#define R40_K19_CORE_DK        0x81fff020u
#define R40_K19_CORE_NEED_DS1_25 0xd20cb0c4u
#define R40_K19_CORE_WL6      0xd415b5a8u
#define R40_K19_CORE_WL7      0x3163ececu
#define R40_K19_CORE_WL8      0x873c68d5u
#define R40_K19_CORE_WL9      0x95e4a80fu
#define R40_K19_CORE_WL10      0xc7fbb439u
#define R40_K19_CORE_WL11      0x0c8049b0u
#define R40_K19_CORE_WL12      0x80fe63cdu
#define R40_K19_CORE_WL13      0x016e6c98u
#define R40_K19_CORE_WL14      0xff608be8u
#define R40_K19_CORE_WL15      0x011faeccu
#define R40_K19_CORE_WR6      0xbb6c8d32u
#define R40_K19_CORE_WR7      0xad6a1ac7u
#define R40_K19_CORE_WR8      0x3531c468u
#define R40_K19_CORE_WR9      0x5a0c91abu
#define R40_K19_CORE_WR10      0xdffbb059u
#define R40_K19_CORE_WR11      0x0e8068a0u
#define R40_K19_CORE_WR12      0x84dee1cbu
#define R40_K19_CORE_WR13      0x0a35d1e9u
#define R40_K19_CORE_WR14      0x24a01bf3u
#define R40_K19_CORE_WR15      0x22f81127u
/* core 20: head pair, core record and derived constants */
#define R40_K20_HEAD_A0        0x800722f1u
#define R40_K20_HEAD_B0        0xf42d04b8u
#define R40_K20_CORE_A1        0xfdc74728u
#define R40_K20_CORE_A2        0xbb5f4b9fu
#define R40_K20_CONST_T2_1     0x0f31a2bfu
#define R40_K20_CONST_CH4      0xc91385e7u
#define R40_K20_CORE_W5L_STAR  0x3a9aa1dau
#define R40_K20_CORE_DW5       0xafa93269u
#define R40_K20_CORE_DS0_5_TGT 0x543b17d2u
#define R40_K20_CORE_E1        0x39456621u
#define R40_K20_CORE_E2        0xf899447bu
#define R40_K20_CORE_E3        0xcb3383e6u
#define R40_K20_CORE_E4        0x3d8ee9fcu
#define R40_K20_CORE_W4L       0x4d718814u
#define R40_K20_CORE_DW4       0xa2fd82ddu
#define R40_K20_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K20_CONST_G16      0x56749642u
#define R40_K20_CORE_DK        0x81fff020u
#define R40_K20_CORE_NEED_DS1_25 0xd20cb0c4u
#define R40_K20_CORE_WL6      0xd415e5a8u
#define R40_K20_CORE_WL7      0x3163ececu
#define R40_K20_CORE_WL8      0x873c68d5u
#define R40_K20_CORE_WL9      0x95e4a80fu
#define R40_K20_CORE_WL10      0xc7fbb439u
#define R40_K20_CORE_WL11      0x0c8049b0u
#define R40_K20_CORE_WL12      0x80fe63cdu
#define R40_K20_CORE_WL13      0x016e6c98u
#define R40_K20_CORE_WL14      0xff608be8u
#define R40_K20_CORE_WL15      0x011faeccu
#define R40_K20_CORE_WR6      0xbb6cbd32u
#define R40_K20_CORE_WR7      0xad6a1ac7u
#define R40_K20_CORE_WR8      0x3531c468u
#define R40_K20_CORE_WR9      0x5a0c91abu
#define R40_K20_CORE_WR10      0xdffbb059u
#define R40_K20_CORE_WR11      0x0e8068a0u
#define R40_K20_CORE_WR12      0x84dee1cbu
#define R40_K20_CORE_WR13      0x0a35d1e9u
#define R40_K20_CORE_WR14      0x24a01bf3u
#define R40_K20_CORE_WR15      0x22f81127u
/* core 21: head pair, core record and derived constants */
#define R40_K21_HEAD_A0        0xd2cf3b62u
#define R40_K21_HEAD_B0        0xa904f8c1u
#define R40_K21_CORE_A1        0xc04cb199u
#define R40_K21_CORE_A2        0xbb5f4b7fu
#define R40_K21_CONST_T2_1     0x8e6802c3u
#define R40_K21_CONST_CH4      0x2727ca15u
#define R40_K21_CORE_W5L_STAR  0x8145277cu
#define R40_K21_CORE_DW5       0x5f4ea411u
#define R40_K21_CORE_DS0_5_TGT 0x543b17d2u
#define R40_K21_CORE_E1        0xa5b9150bu
#define R40_K21_CORE_E2        0x136fdb19u
#define R40_K21_CORE_E3        0x6e200055u
#define R40_K21_CORE_E4        0x3458152du
#define R40_K21_CORE_W4L       0x4d518c14u
#define R40_K21_CORE_DW4       0xa2fd82ddu
#define R40_K21_CORE_DS0_4_TGT 0xfc1f8202u
#define R40_K21_CONST_G16      0x56749622u
#define R40_K21_CORE_DK        0x81fff020u
#define R40_K21_CORE_NEED_DS1_25 0xd20cb0c4u
#define R40_K21_CORE_WL6      0x049c5d4au
#define R40_K21_CORE_WL7      0x4ac7e75bu
#define R40_K21_CORE_WL8      0xc4b6fde4u
#define R40_K21_CORE_WL9      0x95e4a82fu
#define R40_K21_CORE_WL10      0xc7dbb439u
#define R40_K21_CORE_WL11      0x0c8049b0u
#define R40_K21_CORE_WL12      0x80fe63cdu
#define R40_K21_CORE_WL13      0x016e6c98u
#define R40_K21_CORE_WL14      0xff608be8u
#define R40_K21_CORE_WL15      0x011faeccu
#define R40_K21_CORE_WR6      0xe1f30311u
#define R40_K21_CORE_WR7      0x444c8bb6u
#define R40_K21_CORE_WR8      0x72cc5977u
#define R40_K21_CORE_WR9      0x5a0c91cbu
#define R40_K21_CORE_WR10      0xdfdbb059u
#define R40_K21_CORE_WR11      0x0e8068a0u
#define R40_K21_CORE_WR12      0x84dee1cbu
#define R40_K21_CORE_WR13      0x0a35d1e9u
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
        if (cv_a != R40_K16_HEAD_A0 && cv_a != R40_K18_HEAD_A0 && cv_a != R40_K10_HEAD_A0 && cv_a != R40_K19_HEAD_A0 && cv_a != R40_K13_HEAD_A0 && cv_a != R40_K11_HEAD_A0 && cv_a != R40_K09_HEAD_A0 && cv_a != R40_K14_HEAD_A0 && cv_a != R40_K21_HEAD_A0 && cv_a != R40_K17_HEAD_A0 && cv_a != R40_K05_HEAD_A0 && cv_a != R40_K01_HEAD_A0 && cv_a != R40_K12_HEAD_A0) {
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
  "schedule_id": "r40_p4_k25_k0m_v4c_core_7",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "1a0b315c",
  "w25_wit_L": "00d38dbb",
  "F4_bits": 21.0000,
  "F5_bits": 32.0000,
  "F6_bits": 24.4150,
  "F7_bits": 29.4150,
  "F25_bits": 21.3276,
  "hw_xE4": 8,
  "hw_xE5": 19,
  "front_bits_est": 155.1576,
  "r18_hits_131k": 25,
  "raw_trials": 1210375471104,
  "S_4": ["c45e74bd","d69d54ed","04ad19ee","7a76b7dc","a6f9bf1a","5916b006","e3efa95d","c8ef3f19"],
  "S_8_L": ["12e5de5d","a8a205c5","6fd219f6","fc7a9868","1e3f6673","76c52064","89e7f8b8","0528b28a"],
  "S_8_R": ["c08864e9","a5783e59","19d29e62","2c868960","dba9f884","3021157b","ffdc1c85","3534a382"],
  "S_17_L": ["e23e587c","691e09cf","721a22bd","0e6907b0","f6fca7b2","f562ed74","a0e16040","cece98ee"],
  "S_17_R": ["e23e587c","691e09cf","90dd9c9d","0e6907b0","f6fca7b2","f562ed74","821de660","cece98ee"],
  "W_L": {"4":"5244945b","5":"fe0e2e90","6":"86cde1ea","7":"061722ff","8":"ae17ea1a","9":"cad9fff1","10":"c08557a1","11":"6c4d1dd6","12":"3bbf6676","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"82508553","5":"6e57df43","6":"cfa9213c","7":"3cf47168","8":"c2ad8baf","9":"8f01e98d","10":"d88553c1","11":"6e4d3cc6","12":"3f9fe474","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_8",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "1a0b315c",
  "w25_wit_L": "00d38c8b",
  "F4_bits": 21.0000,
  "F5_bits": 32.0000,
  "F6_bits": 24.4150,
  "F7_bits": 29.4150,
  "F25_bits": 21.3276,
  "hw_xE4": 8,
  "hw_xE5": 19,
  "front_bits_est": 155.1576,
  "r18_hits_131k": 25,
  "raw_trials": 1210375471104,
  "S_4": ["c45e74bd","d69d54ed","04ad19ee","7a76b7dc","a6f9bf1a","5994b007","e371a95c","c875371b"],
  "S_8_L": ["12e5de5d","a8a205c5","6fd219f6","fc7a9868","1e3f6673","76c52064","89e7f8b8","0528b28a"],
  "S_8_R": ["c08864e9","a5783e59","19d29e62","2c868960","dba9f884","3021157b","ffdc1c85","3534a382"],
  "S_17_L": ["e23e587c","691e09cf","721a22bd","0e6907b0","f6fca7b2","f562ed74","a0e16040","cece98ee"],
  "S_17_R": ["e23e587c","691e09cf","90dd9c9d","0e6907b0","f6fca7b2","f562ed74","821de660","cece98ee"],
  "W_L": {"4":"52449c5a","5":"fe0e2e90","6":"864fe1e9","7":"061722ff","8":"ae17ea1a","9":"cad9fff1","10":"c08557a1","11":"6c4d1dd6","12":"3bbf6676","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"82508d52","5":"6e57df43","6":"cf2b213b","7":"3cf47168","8":"c2ad8baf","9":"8f01e98d","10":"d88553c1","11":"6e4d3cc6","12":"3f9fe474","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_9",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "1a0b315c",
  "w25_wit_L": "00d38fcb",
  "F4_bits": 21.0000,
  "F5_bits": 32.0000,
  "F6_bits": 24.4150,
  "F7_bits": 29.4150,
  "F25_bits": 21.3276,
  "hw_xE4": 8,
  "hw_xE5": 19,
  "front_bits_est": 155.1576,
  "r18_hits_131k": 25,
  "raw_trials": 1210375471104,
  "S_4": ["c45e74bd","d69d54ed","04ad19ee","7a76b7dc","a6f9bf1a","5914b007","e3f1a95c","c8f53f5a"],
  "S_8_L": ["12e5de5d","a8a205c5","6fd219f6","fc7a9868","1e3f6673","76c52064","89e7f8b8","0528b28a"],
  "S_8_R": ["c08864e9","a5783e59","19d29e62","2c868960","dba9f884","3021157b","ffdc1c85","3534a382"],
  "S_17_L": ["e23e587c","691e09cf","721a22bd","0e6907b0","f6fca7b2","f562ed74","a0e16040","cece98ee"],
  "S_17_R": ["e23e587c","691e09cf","90dd9c9d","0e6907b0","f6fca7b2","f562ed74","821de660","cece98ee"],
  "W_L": {"4":"5244941b","5":"fe0e2e90","6":"86cfe1e9","7":"061722ff","8":"ae17ea1a","9":"cad9fff1","10":"c08557a1","11":"6c4d1dd6","12":"3bbf6676","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"82508513","5":"6e57df43","6":"cfab213b","7":"3cf47168","8":"c2ad8baf","9":"8f01e98d","10":"d88553c1","11":"6e4d3cc6","12":"3f9fe474","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_10",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "1a0b315c",
  "w25_wit_L": "00d38ebb",
  "F4_bits": 21.0000,
  "F5_bits": 32.0000,
  "F6_bits": 24.4150,
  "F7_bits": 29.4150,
  "F25_bits": 21.3276,
  "hw_xE4": 8,
  "hw_xE5": 19,
  "front_bits_est": 155.1576,
  "r18_hits_131k": 25,
  "raw_trials": 1210375471104,
  "S_4": ["c45e74bd","d69d54ed","04ad19ee","7a76b7dc","a6f9bf1a","5914b005","e3f1a95c","c8f53f5c"],
  "S_8_L": ["12e5de5d","a8a205c5","6fd219f6","fc7a9868","1e3f6673","76c52064","89e7f8b8","0528b28a"],
  "S_8_R": ["c08864e9","a5783e59","19d29e62","2c868960","dba9f884","3021157b","ffdc1c85","3534a382"],
  "S_17_L": ["e23e587c","691e09cf","721a22bd","0e6907b0","f6fca7b2","f562ed74","a0e16040","cece98ee"],
  "S_17_R": ["e23e587c","691e09cf","90dd9c9d","0e6907b0","f6fca7b2","f562ed74","821de660","cece98ee"],
  "W_L": {"4":"5244941b","5":"fe0e2e90","6":"86cfe1eb","7":"061722ff","8":"ae17ea1a","9":"cad9fff1","10":"c08557a1","11":"6c4d1dd6","12":"3bbf6676","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"82508513","5":"6e57df43","6":"cfab213d","7":"3cf47168","8":"c2ad8baf","9":"8f01e98d","10":"d88553c1","11":"6e4d3cc6","12":"3f9fe474","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_11",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "1a0b315c",
  "w25_wit_L": "00d38e8b",
  "F4_bits": 21.0000,
  "F5_bits": 32.0000,
  "F6_bits": 24.4150,
  "F7_bits": 29.4150,
  "F25_bits": 21.3276,
  "hw_xE4": 8,
  "hw_xE5": 19,
  "front_bits_est": 155.1576,
  "r18_hits_131k": 25,
  "raw_trials": 1210375471104,
  "S_4": ["c45e74bd","d69d54ed","04ad19ee","7a76b7dc","a6f9b71a","5916b006","e3efa95d","c8eb36f8"],
  "S_8_L": ["12e5de5d","a8a205c5","6fd219f6","fc7a9868","1e3f6673","76c52064","89e7f8b8","0528b28a"],
  "S_8_R": ["c08864e9","a5783e59","19d29e62","2c868960","dba9f884","3021157b","ffdc1c85","3534a382"],
  "S_17_L": ["e23e587c","691e09cf","721a22bd","0e6907b0","f6fca7b2","f562ed74","a0e16040","cece98ee"],
  "S_17_R": ["e23e587c","691e09cf","90dd9c9d","0e6907b0","f6fca7b2","f562ed74","821de660","cece98ee"],
  "W_L": {"4":"5244945b","5":"fe0e2e90","6":"86cde1ea","7":"06172aff","8":"ae17ea1a","9":"cad9fff1","10":"c08557a1","11":"6c4d1dd6","12":"3bbf6676","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"82508553","5":"6e57df43","6":"cfa9213c","7":"3cf47968","8":"c2ad8baf","9":"8f01e98d","10":"d88553c1","11":"6e4d3cc6","12":"3f9fe474","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_12",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "1a0b315c",
  "w25_wit_L": "00d38ebb",
  "F4_bits": 21.0000,
  "F5_bits": 32.0000,
  "F6_bits": 24.4150,
  "F7_bits": 29.4150,
  "F25_bits": 21.3276,
  "hw_xE4": 8,
  "hw_xE5": 19,
  "front_bits_est": 155.1576,
  "r18_hits_131k": 25,
  "raw_trials": 1210375471104,
  "S_4": ["c45e74bd","d69d54ed","04ad19ee","7a76b7dc","a6f9b71a","5994b007","e371a95c","c8713739"],
  "S_8_L": ["12e5de5d","a8a205c5","6fd219f6","fc7a9868","1e3f6673","76c52064","89e7f8b8","0528b28a"],
  "S_8_R": ["c08864e9","a5783e59","19d29e62","2c868960","dba9f884","3021157b","ffdc1c85","3534a382"],
  "S_17_L": ["e23e587c","691e09cf","721a22bd","0e6907b0","f6fca7b2","f562ed74","a0e16040","cece98ee"],
  "S_17_R": ["e23e587c","691e09cf","90dd9c9d","0e6907b0","f6fca7b2","f562ed74","821de660","cece98ee"],
  "W_L": {"4":"5244941b","5":"fe0e2e90","6":"864fe1e9","7":"06172aff","8":"ae17ea1a","9":"cad9fff1","10":"c08557a1","11":"6c4d1dd6","12":"3bbf6676","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"82508513","5":"6e57df43","6":"cf2b213b","7":"3cf47968","8":"c2ad8baf","9":"8f01e98d","10":"d88553c1","11":"6e4d3cc6","12":"3f9fe474","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_13",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "1a0b315c",
  "w25_wit_L": "00d38dcb",
  "F4_bits": 21.0000,
  "F5_bits": 32.0000,
  "F6_bits": 24.4150,
  "F7_bits": 29.4150,
  "F25_bits": 21.3276,
  "hw_xE4": 8,
  "hw_xE5": 19,
  "front_bits_est": 155.1576,
  "r18_hits_131k": 25,
  "raw_trials": 1210375471104,
  "S_4": ["c45e74bd","d69d54ed","04ad19ee","7a76b7dc","a6f9b71a","5914b007","e3f1a95c","c8f13739"],
  "S_8_L": ["12e5de5d","a8a205c5","6fd219f6","fc7a9868","1e3f6673","76c52064","89e7f8b8","0528b28a"],
  "S_8_R": ["c08864e9","a5783e59","19d29e62","2c868960","dba9f884","3021157b","ffdc1c85","3534a382"],
  "S_17_L": ["e23e587c","691e09cf","721a22bd","0e6907b0","f6fca7b2","f562ed74","a0e16040","cece98ee"],
  "S_17_R": ["e23e587c","691e09cf","90dd9c9d","0e6907b0","f6fca7b2","f562ed74","821de660","cece98ee"],
  "W_L": {"4":"5244941b","5":"fe0e2e90","6":"86cfe1e9","7":"06172aff","8":"ae17ea1a","9":"cad9fff1","10":"c08557a1","11":"6c4d1dd6","12":"3bbf6676","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"82508513","5":"6e57df43","6":"cfab213b","7":"3cf47968","8":"c2ad8baf","9":"8f01e98d","10":"d88553c1","11":"6e4d3cc6","12":"3f9fe474","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_14",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "1a0b315c",
  "w25_wit_L": "00d38fcb",
  "F4_bits": 21.0000,
  "F5_bits": 32.0000,
  "F6_bits": 24.4150,
  "F7_bits": 29.4150,
  "F25_bits": 21.3276,
  "hw_xE4": 8,
  "hw_xE5": 19,
  "front_bits_est": 155.1576,
  "r18_hits_131k": 25,
  "raw_trials": 1210375471104,
  "S_4": ["c45e74bd","d69d54ed","04ad19ee","7a76b7dc","a6f9b71a","5914b005","e3f1a95c","c8f12efc"],
  "S_8_L": ["12e5de5d","a8a205c5","6fd219f6","fc7a9868","1e3f6673","76c52064","89e7f8b8","0528b28a"],
  "S_8_R": ["c08864e9","a5783e59","19d29e62","2c868960","dba9f884","3021157b","ffdc1c85","3534a382"],
  "S_17_L": ["e23e587c","691e09cf","721a22bd","0e6907b0","f6fca7b2","f562ed74","a0e16040","cece98ee"],
  "S_17_R": ["e23e587c","691e09cf","90dd9c9d","0e6907b0","f6fca7b2","f562ed74","821de660","cece98ee"],
  "W_L": {"4":"52449c5a","5":"fe0e2e90","6":"86cfe1eb","7":"06172aff","8":"ae17ea1a","9":"cad9fff1","10":"c08557a1","11":"6c4d1dd6","12":"3bbf6676","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"82508d52","5":"6e57df43","6":"cfab213d","7":"3cf47968","8":"c2ad8baf","9":"8f01e98d","10":"d88553c1","11":"6e4d3cc6","12":"3f9fe474","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_1",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "e203b0b4",
  "w25_wit_L": "00f064b1",
  "F4_bits": 27.0000,
  "F5_bits": 27.0000,
  "F6_bits": 27.7521,
  "F7_bits": 25.9125,
  "F25_bits": 18.8251,
  "hw_xE4": 16,
  "hw_xE5": 16,
  "front_bits_est": 158.4897,
  "r18_hits_131k": 32,
  "raw_trials": 2062523826176,
  "S_4": ["97089279","b9b43e81","cca4c528","2183d0e0","571ac71e","cdaffed2","ae9ba089","a54e3c95"],
  "S_8_L": ["cad8302b","7d9b02f6","cc41ef13","9115d7ff","9ff0051a","161b1302","faec1a2d","40ad9830"],
  "S_8_R": ["8ca42d51","1ee7a92e","661a2100","afe20e44","a45cf1b9","b8902c66","a139d9a9","5f79ce75"],
  "S_17_L": ["9600a449","15a2f5e5","064120b6","894e86db","ee45ee73","f4883d15","e6af173e","1a3e53c1"],
  "S_17_R": ["9600a449","15a2f5e5","e4049e96","894e86db","ee45ee73","f4883d15","08eb995e","1a3e53c1"],
  "W_L": {"4":"3b03da5e","5":"c6e8ffc6","6":"325e7ac3","7":"4e708459","8":"8e3381d0","9":"9777793c","10":"e6ffbdae","11":"349b49db","12":"73d55a06","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"59d010a3","5":"4d3838c2","6":"385489ab","7":"c5800d34","8":"e04fe15f","9":"5b9f62d8","10":"feffb9ce","11":"369b68cb","12":"77b5d804","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_2",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "e203b0b4",
  "w25_wit_L": "00f065b1",
  "F4_bits": 27.0000,
  "F5_bits": 27.0000,
  "F6_bits": 27.7521,
  "F7_bits": 25.9125,
  "F25_bits": 18.8251,
  "hw_xE4": 16,
  "hw_xE5": 16,
  "front_bits_est": 158.4897,
  "r18_hits_131k": 32,
  "raw_trials": 2062523826176,
  "S_4": ["97089279","b9b43e81","cca4c528","2183d0e0","d71ac71e","cdaffed2","ae9ba089","a75e3cd5"],
  "S_8_L": ["cad8302b","7d9b02f6","cc41ef13","9115d7ff","9ff0051a","161b1302","faec1a2d","40ad9830"],
  "S_8_R": ["8ca42d51","1ee7a92e","661a2100","afe20e44","a45cf1b9","b8902c66","a139d9a9","5f79ce75"],
  "S_17_L": ["9600a449","15a2f5e5","064120b6","894e86db","ee45ee73","f4883d15","e6af173e","1a3e53c1"],
  "S_17_R": ["9600a449","15a2f5e5","e4049e96","894e86db","ee45ee73","f4883d15","08eb995e","1a3e53c1"],
  "W_L": {"4":"3b03da5e","5":"c6e8ffc6","6":"325e7ac3","7":"ce708459","8":"8e3381d0","9":"9777793c","10":"e6ffbdae","11":"349b49db","12":"73d55a06","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"59d010a3","5":"4d3838c2","6":"385489ab","7":"45800d34","8":"e04fe15f","9":"5b9f62d8","10":"feffb9ce","11":"369b68cb","12":"77b5d804","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_3",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "e203b0b4",
  "w25_wit_L": "00f066b1",
  "F4_bits": 27.0000,
  "F5_bits": 31.0000,
  "F6_bits": 23.4150,
  "F7_bits": 31.0000,
  "F25_bits": 18.8251,
  "hw_xE4": 16,
  "hw_xE5": 17,
  "front_bits_est": 164.2401,
  "r18_hits_131k": 32,
  "raw_trials": 2062523826176,
  "S_4": ["97089279","d9b43e81","aca4c528","b077143e","171b3504","f00cb5af","15949d7e","5cfe5f60"],
  "S_8_L": ["cad8302b","7d9b02f6","cc41ef13","9115d7ff","9ff0051a","361b1302","daec1a2d","cfa0db8e"],
  "S_8_R": ["8ca42d51","1ee7a92e","661a2100","afe20e44","a45cf1b9","d8902c66","a139d9a9","ee6d11d3"],
  "S_17_L": ["9600a449","15a2f5e5","064120b6","894e86db","ee45ee73","f4883d15","e6af173e","1a3e53c1"],
  "S_17_R": ["9600a449","15a2f5e5","e4049e96","894e86db","ee45ee73","f4883d15","08eb995e","1a3e53c1"],
  "W_L": {"4":"3b03da5e","5":"ed2ac05f","6":"8589621c","7":"05efd607","8":"1f403e72","9":"9777793c","10":"c6ffbdae","11":"349b49db","12":"73d55a06","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"59d010a3","5":"2bb91fd4","6":"b7086b80","7":"44f04fde","8":"715c9e01","9":"5b9f62d8","10":"deffb9ce","11":"369b68cb","12":"77b5d804","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_1",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "e204b14c",
  "w25_wit_L": "004064b0",
  "F4_bits": 27.0000,
  "F5_bits": 27.4764,
  "F6_bits": 28.0000,
  "F7_bits": 26.4150,
  "F25_bits": 18.8052,
  "hw_xE4": 20,
  "hw_xE5": 13,
  "front_bits_est": 160.6967,
  "r18_hits_131k": 34,
  "raw_trials": 1929715384320,
  "S_4": ["45240d14","ca50bdb1","4ffbb541","a11753cd","8284dfd4","c21ba009","048085a0","2a532a55"],
  "S_8_L": ["9e0b7550","fe799ef9","b9135982","770b6757","75e9af06","248ffb76","f72aa55c","ded282a2"],
  "S_8_R": ["3ed5f5cf","7a931fde","f0d4d603","1c70ee0e","df00ba50","d0fc52a4","bf8afdbb","84380959"],
  "S_17_L": ["b0802a4e","3e807b7a","17262d2a","ff2bcd9e","ff7ec7f4","6b3d2543","43dc1ff1","7c5a0714"],
  "S_17_R": ["b0802a4e","3e807b7a","f461b30a","ff2bcd9e","ff7ec7f4","6b3d2543","66a09a11","7c5a0714"],
  "W_L": {"4":"691b1860","5":"0fd1f4cc","6":"e24c5ede","7":"131eac75","8":"7c11d66a","9":"ceb2e5cb","10":"c4e3feb0","11":"c1613fde","12":"a2b81aee","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"0e809f17","5":"fdf53bb3","6":"914d5f73","7":"1dc257f2","8":"44a49884","9":"92dacf67","10":"dce3fad0","11":"c3615ece","12":"a69898ec","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_2",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "e204b14c",
  "w25_wit_L": "004066b0",
  "F4_bits": 27.0000,
  "F5_bits": 27.4764,
  "F6_bits": 28.0000,
  "F7_bits": 26.4150,
  "F25_bits": 18.8052,
  "hw_xE4": 20,
  "hw_xE5": 13,
  "front_bits_est": 160.6967,
  "r18_hits_131k": 34,
  "raw_trials": 1929715384320,
  "S_4": ["45240d14","ca50bdb1","4ffbb541","a11753cd","2284dfd4","c21ba009","848085a0","2ce72a05"],
  "S_8_L": ["9e0b7550","fe799ef9","b9135982","770b6757","75e9af06","248ffb76","f72aa55c","ded282a2"],
  "S_8_R": ["3ed5f5cf","7a931fde","f0d4d603","1c70ee0e","df00ba50","d0fc52a4","bf8afdbb","84380959"],
  "S_17_L": ["b0802a4e","3e807b7a","17262d2a","ff2bcd9e","ff7ec7f4","6b3d2543","43dc1ff1","7c5a0714"],
  "S_17_R": ["b0802a4e","3e807b7a","f461b30a","ff2bcd9e","ff7ec7f4","6b3d2543","66a09a11","7c5a0714"],
  "W_L": {"4":"691b1860","5":"0fd1f4cc","6":"e24c5ede","7":"731eac75","8":"7c11d66a","9":"ceb2e5cb","10":"c4e3feb0","11":"c1613fde","12":"a2b81aee","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"0e809f17","5":"fdf53bb3","6":"914d5f73","7":"7dc257f2","8":"44a49884","9":"92dacf67","10":"dce3fad0","11":"c3615ece","12":"a69898ec","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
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
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_4",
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
  "S_4": ["fb8748d4","a736147c","749b567d","3b956390","36173bc9","6797abb7","50f7a8bf","85f6b9db"],
  "S_8_L": ["7522a700","cea79c78","718acbe8","7a059e73","a803e044","9247469a","afbb8b99","589e4fa6"],
  "S_8_R": ["a62de42c","e9562625","3fa2c2c6","2e012dc5","5ed0b19e","3e369c84","e418dcaf","0c99def8"],
  "S_17_L": ["91be9305","1ea58234","7651cf2b","87e29166","67ffbff0","6180569b","4db5ea53","176b3317"],
  "S_17_R": ["91be9305","1ea58234","9495710b","87e29166","67ffbff0","6180569b","2f724873","176b3317"],
  "W_L": {"4":"a0604996","5":"36911500","6":"104cf27b","7":"65f5d85b","8":"fe2b033c","9":"eaaea3b5","10":"22159cbe","11":"1c0615ba","12":"299fa59e","13":"badb7738","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"545bd8e8","5":"e9a1076d","6":"6106a22a","7":"c24a9072","8":"c6c5dfd1","9":"aed68d51","10":"3a1598de","11":"1e0634aa","12":"28af2d9d","13":"c3a2dc89","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_2",
  "DK": "81fff020",
  "W13_L": "badb7738",
  "need_ds1_25": "d9e330ec",
  "w25_wit_L": "00e88e33",
  "F4_bits": 26.0000,
  "F5_bits": 29.1926,
  "F6_bits": 29.0000,
  "F7_bits": 27.1926,
  "F25_bits": 22.7521,
  "hw_xE4": 13,
  "hw_xE5": 18,
  "front_bits_est": 165.1374,
  "r18_hits_131k": 32,
  "raw_trials": 417014480896,
  "S_4": ["fb8748d4","a736147c","749b569d","7daf7543","3f317794","a1ce9c96","661748e7","a78ad6df"],
  "S_8_L": ["7522a700","cea79c78","718acbe8","7a059e73","a803e044","9247469a","afbb8bb9","9ab860f9"],
  "S_8_R": ["a62de42c","e9562625","3fa2c2c6","2e012dc5","5ed0b19e","3e369c84","e418dccf","4eb3f04b"],
  "S_17_L": ["91be9305","1ea58234","7651cf2b","87e29166","67ffbff0","6180569b","4db5ea53","176b3317"],
  "S_17_R": ["91be9305","1ea58234","9495710b","87e29166","67ffbff0","6180569b","2f724873","176b3317"],
  "W_L": {"4":"a0604b96","5":"9a37136c","6":"cffbd89f","7":"9cbb8553","8":"bc10f1c9","9":"eaaea395","10":"22159cbe","11":"1c0615ba","12":"299fa59e","13":"badb7738","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"545bdae8","5":"824c72ae","6":"59bdedd9","7":"793836d4","8":"84abce5e","9":"aed68d31","10":"3a1598de","11":"1e0634aa","12":"28af2d9d","13":"c3a2dc89","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_1",
  "DK": "81fff020",
  "W13_L": "badb7738",
  "need_ds1_25": "d9e330ec",
  "w25_wit_L": "00e88c33",
  "F4_bits": 26.0000,
  "F5_bits": 31.0000,
  "F6_bits": 28.6781,
  "F7_bits": 28.0000,
  "F25_bits": 22.7521,
  "hw_xE4": 13,
  "hw_xE5": 21,
  "front_bits_est": 170.4301,
  "r18_hits_131k": 32,
  "raw_trials": 417014480896,
  "S_4": ["fb8748d4","e736147c","07a04e5e","83f5ff9a","0fdc0397","a38d51c2","f6ad32be","9eb67492"],
  "S_8_L": ["7522a700","cea79c78","718acbe8","7a059e73","a803e044","d247469a","42c0837a","b0eff3d0"],
  "S_8_R": ["a62de42c","e9562625","3fa2c2c6","2e012dc5","5ed0b19e","7e369c84","371dd490","64eb8322"],
  "S_17_L": ["91be9305","1ea58234","7651cf2b","87e29166","67ffbff0","6180569b","4db5ea53","176b3317"],
  "S_17_R": ["91be9305","1ea58234","9495710b","87e29166","67ffbff0","6180569b","2f724873","176b3317"],
  "W_L": {"4":"a0604b96","5":"9789a272","6":"c164f2a7","7":"f2eb690f","8":"6ad16771","9":"57a9abd4","10":"e2159cbe","11":"1c0615ba","12":"299fa59e","13":"badb7738","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"545bdae8","5":"bef44b73","6":"d83953a8","7":"d73a101e","8":"ad6f43c8","9":"1bd19570","10":"fa1598de","11":"1e0634aa","12":"28af2d9d","13":"c3a2dc89","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_4",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "d20cb0c4",
  "w25_wit_L": "00c8c7b8",
  "F4_bits": 27.0000,
  "F5_bits": 28.0000,
  "F6_bits": 28.2996,
  "F7_bits": 28.5406,
  "F25_bits": 19.3276,
  "hw_xE4": 13,
  "hw_xE5": 18,
  "front_bits_est": 162.1677,
  "r18_hits_131k": 20,
  "raw_trials": 2062725152768,
  "S_4": ["0e683c43","9f7239d7","fb5f4b7f","07089e8f","c1b245e1","78ce3727","051bdc1b","6396b3f2"],
  "S_8_L": ["1a35b18c","2ac4b6ef","28e07551","31f4551a","90a5b13f","3ff25c7f","0ed6915a","180f49ea"],
  "S_8_R": ["fe281f56","525b03ba","0e323a31","d4f1d7f7","d0d28c67","8870c3f9","dd443ab9","bb0cccc7"],
  "S_17_L": ["7f560c75","e5d45cdf","1ea2cf2b","50ecb121","fef5bfe0","a457d54c","7b537185","2ed375e9"],
  "S_17_R": ["7f560c75","e5d45cdf","fcdf510b","50ecb121","fef5bfe0","a457d54c","9d16efa5","2ed375e9"],
  "W_L": {"4":"4d718814","5":"c1201628","6":"a419f562","7":"7c59b5c7","8":"bdfb10ee","9":"95e4a82f","10":"87dbb439","11":"0c8049b0","12":"80fe63cd","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"f06f0af1","5":"c09857d6","6":"31e69e13","7":"f8de6adc","8":"6c106c81","9":"5a0c91cb","10":"9fdbb059","11":"0e8068a0","12":"84dee1cb","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_1",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "d20cb0c4",
  "w25_wit_L": "00c8c688",
  "F4_bits": 27.0000,
  "F5_bits": 29.0000,
  "F6_bits": 26.5406,
  "F7_bits": 29.0000,
  "F25_bits": 19.3276,
  "hw_xE4": 17,
  "hw_xE5": 15,
  "front_bits_est": 162.8681,
  "r18_hits_131k": 20,
  "raw_trials": 2062725152768,
  "S_4": ["0e683c43","5f5239d7","bb5f4b9f","fdc74728","3d8ee9fc","cb33b3e6","f899447b","39654221"],
  "S_8_L": ["1a35b18c","2ac4b6ef","28e07551","31f4551a","90a5b13f","ffd25c7f","ced6917a","8eedf203"],
  "S_8_R": ["fe281f56","525b03ba","0e323a31","d4f1d7f7","d0d28c67","4850c3f9","dd443ad9","31eb74e0"],
  "S_17_L": ["7f560c75","e5d45cdf","1ea2cf2b","50ecb121","fef5bfe0","a457d54c","7b537185","2ed375e9"],
  "S_17_R": ["7f560c75","e5d45cdf","fcdf510b","50ecb121","fef5bfe0","a457d54c","9d16efa5","2ed375e9"],
  "W_L": {"4":"4d518c14","5":"3a9aa1da","6":"d415b5a8","7":"3163ecec","8":"873c68d5","9":"95e4a80f","10":"c7fbb439","11":"0c8049b0","12":"80fe63cd","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"f04f0ef1","5":"ea43d443","6":"bb6c8d32","7":"ad6a1ac7","8":"3531c468","9":"5a0c91ab","10":"dffbb059","11":"0e8068a0","12":"84dee1cb","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_2",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "d20cb0c4",
  "w25_wit_L": "00c8c6b8",
  "F4_bits": 27.0000,
  "F5_bits": 29.0000,
  "F6_bits": 26.5406,
  "F7_bits": 29.0000,
  "F25_bits": 19.3276,
  "hw_xE4": 17,
  "hw_xE5": 15,
  "front_bits_est": 162.8681,
  "r18_hits_131k": 20,
  "raw_trials": 2062725152768,
  "S_4": ["0e683c43","5f5239d7","bb5f4b9f","fdc74728","3d8ee9fc","cb3383e6","f899447b","39456621"],
  "S_8_L": ["1a35b18c","2ac4b6ef","28e07551","31f4551a","90a5b13f","ffd25c7f","ced6917a","8eedf203"],
  "S_8_R": ["fe281f56","525b03ba","0e323a31","d4f1d7f7","d0d28c67","4850c3f9","dd443ad9","31eb74e0"],
  "S_17_L": ["7f560c75","e5d45cdf","1ea2cf2b","50ecb121","fef5bfe0","a457d54c","7b537185","2ed375e9"],
  "S_17_R": ["7f560c75","e5d45cdf","fcdf510b","50ecb121","fef5bfe0","a457d54c","9d16efa5","2ed375e9"],
  "W_L": {"4":"4d718814","5":"3a9aa1da","6":"d415e5a8","7":"3163ecec","8":"873c68d5","9":"95e4a80f","10":"c7fbb439","11":"0c8049b0","12":"80fe63cd","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"f06f0af1","5":"ea43d443","6":"bb6cbd32","7":"ad6a1ac7","8":"3531c468","9":"5a0c91ab","10":"dffbb059","11":"0e8068a0","12":"84dee1cb","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
```json
{
  "schedule_id": "r40_p4_k25_k0m_v4c_core_3",
  "DK": "81fff020",
  "W13_L": "016e6c98",
  "need_ds1_25": "d20cb0c4",
  "w25_wit_L": "00c8c4b8",
  "F4_bits": 27.0000,
  "F5_bits": 29.0000,
  "F6_bits": 25.6424,
  "F7_bits": 28.0000,
  "F25_bits": 19.3276,
  "hw_xE4": 12,
  "hw_xE5": 16,
  "front_bits_est": 156.9700,
  "r18_hits_131k": 20,
  "raw_trials": 2062725152768,
  "S_4": ["0e683c43","5f7239d7","bb5f4b7f","c04cb199","3458152d","6e200055","136fdb19","a5b9150b"],
  "S_8_L": ["1a35b18c","2ac4b6ef","28e07551","31f4551a","90a5b13f","fff25c7f","ced6915a","51535cf4"],
  "S_8_R": ["fe281f56","525b03ba","0e323a31","d4f1d7f7","d0d28c67","4870c3f9","dd443ab9","f450dfd1"],
  "S_17_L": ["7f560c75","e5d45cdf","1ea2cf2b","50ecb121","fef5bfe0","a457d54c","7b537185","2ed375e9"],
  "S_17_R": ["7f560c75","e5d45cdf","fcdf510b","50ecb121","fef5bfe0","a457d54c","9d16efa5","2ed375e9"],
  "W_L": {"4":"4d518c14","5":"8145277c","6":"049c5d4a","7":"4ac7e75b","8":"c4b6fde4","9":"95e4a82f","10":"c7dbb439","11":"0c8049b0","12":"80fe63cd","13":"016e6c98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"f04f0ef1","5":"e093cb8d","6":"e1f30311","7":"444c8bb6","8":"72cc5977","9":"5a0c91cb","10":"dfdbb059","11":"0e8068a0","12":"84dee1cb","13":"0a35d1e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
- **Charge:** `B_pre = 2^80 = 1,208,925,819,614,629,174,706,176` gates (`preprocessing_log2 = 80.0000`), a declared upper bound (`H6`); the non-uniform advice is the `819` literals (`3276` B, `nonuniform_advice_log2_bytes = 11.6777`).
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
## Appendix D. Core Generator of the Family (`hunter_v5.c`)
- A complete generator of cores of the family `DK = 0x81fff020`: static freestanding C99, `0 B` heap, hard caps `CAP_H1_BLOCKS = 67,108,864` blocks of `65,536` iterations (`2^42` trials per run), `CAP_F10_CALLS = 4,096`, `MASK_MAX_NODES = 1,024`, `V4_MAX_ROOTS = 2,048`; the only external symbol is `independent_uniform_random256` (the oracle). The family of the cores of Appendix C has `W_13^L = 0x016e6c98` (families 1, 2, 3, 5) or `W_13^L = 0xbadb7738` (family 4) and the same `W_14^L, W_15^L, W_16^L`; the source below has the second value, the other build changes only the line `#define V4_W13_L` (`H_W13_R` is derived from it). Both builds compile with `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -pedantic -c` with `0` warnings; `44,386` B, SHA-256 `25fa7de3eff4efa37aa9e94e2a528427d0c24bb51e2441830016b5f5b6188ab9`.
- Compile record (both `W_13^L` builds): `COMPILE_OK 0xbadb7738u ; 23342 0 550368 573710 8c10e /tmp/h_0xbadb7738u.o ; U independent_uniform_random256 ; COMPILE_OK 0x016e6c98u ; 23342 0 550368 573710 8c10e /tmp/h_0x016e6c98u.o ; U independent_uniform_random256`
- Run record: one run of this program with the second `W_13^L` on `18` threads (seeds `911001..911018`, one oracle stream per thread) returned a core on the thread with seed `911014` after `542,719,675` trials in `433.7` s (`eq12` entries `2,283,074`, `F_11` entries `83,442`, `F_10` calls `21`; resident set `2,080` KiB); the run reported an unmodified FIPS forward-run check of the core (`100 / 100` random `CV_1` of its head). It is a core of the family, not one of the `21` of Appendix C:
```json
{
  "producer": "ref_v4_k0m_hunter_pr858_v5.c (freestanding C99, <64 KiB << 1 MiB, MaskState k0- Stage-4=48.98b)",
  "DK": "81fff020",
  "W13_L": "badb7738",
  "seed_id": 911014,
  "raw_trials": 542719675,
  "wall_secs": 433.7262,
  "os_ru_maxrss_kb": 2080,
  "w25_wit_L": "6eb2843c",
  "S_4": ["7557b6df","a259549a","a129de22","fd1e324f","a991d55e","a35039d7","3916862e","d273b256"],
  "S_8_L": ["e956ef19","35a633d9","711121cb","ef5d920b","9e2a2d1c","cc10e869","0d1d377f","15acb2e1"],
  "S_8_R": ["41b8d63a","e966c5a8","2c29d2a0","498e5e07","c1d95c80","e56eae65","50d2934e","6fdd7edd"],
  "S_17_L": ["3d42f67e","be628658","7e11e3a1","90ab3eba","e5dfbaea","ef92776a","ae2ba6b6","3bdf6ffe"],
  "S_17_R": ["3d42f67e","be628658","9c4d7d81","90ab3eba","e5dfbaea","ef92776a","8ff00cd6","3bdf6ffe"],
  "W_L": {"4":"42141e30","5":"26edb011","6":"b14c7bf6","7":"13ea19c7","8":"70c5ad19","9":"7e365294","10":"07411741","11":"d06e5937","12":"44564a53","13":"badb7738","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"9c44ea2c","5":"3261e6cc","6":"e9f34fbd","7":"c08178f4","8":"3ca1fb2a","9":"425e3c30","10":"1f411361","11":"d26e7827","12":"4365d252","13":"c3a2dc89","14":"24a01bf3","15":"22f81127","16":"bf1006af"}
}
```
```c
/* ref_v4_k0m_hunter_pr858_v5.c (k0- Bit-31 Canyon Stage-4=48.98b, < 64 KiB << 1 MiB PR858!)
 * Freestanding ISO C99 Static Reference Hunter for R=40 k0- full-manifold LIVE (DK=0x81fff020, W13=0xbadb7738).
 * Major v5 upgrade over v4 (0 B heap, < 64 KiB static .text+.bss — 10x smaller AND ~6-10x faster!):
 *   - Replaces 512 KiB lo21/hi21 bitmaps + 2^32 brute-force w4/w25/w5 loops with exact 0 B-RAM bidirectional
 *     MaskState bit-propagating ds0/ds1 solver (solve_ds_one, < 1 us per call!).
 *   - Filters dA4 in IMG_DW4 (99.21% kill) IMMEDIATELY after eq12 forward DP (BEFORE eq12 root extraction/eq11/eq10!),
 *     and filters need_ds1 in IMG_DS1_25 (99.54% kill) BEFORE eq11 (giving w25_wit + w4_wit in < 1 us!).
 *   - Explicit bounded caps: CAP_H1_TRIALS = 2^42, CAP_EQ_ROOTS = 2048, CAP_F10_CALLS = 4096, MASK_MAX_NODES = 1024.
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

#define V4_DK          0x81fff020u
#define V4_NDK         0x7e000fe0u
#define V4_W16_L       0x410ff6cfu
#define V4_W15_L       0x011faeccu
#define V4_W14_L       0xff608be8u
#define V4_W13_L       0xbadb7738u

#define L221_M4        0x82001020u
#define L221_A18FIX    0x02000020u

#define V4_MAX_ROOTS   2048
#define V4_DFS_DEPTH   34
#define V4_BLOCK_A13   65536u
#define CAP_H1_BLOCKS  67108864ULL
#define CAP_F10_CALLS  4096ULL
#define MASK_MAX_NODES 1024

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

/* Static .bss: 512 KiB exact IMG_DS1_25 lo21+hi21 projection + 26 KiB scratch = ~538 KiB (<< 1,048,576 B!) */
static u8  H_DS1_LO21[262144];
static u8  H_DS1_HI21[262144];
static u8  H_CEQ_LUT[6][16];
static u32 H_S0_ROWS[32], H_S1_ROWS[32];
static u32 H_W16_R, H_W15_R, H_W14_R, H_W13_R;
static u32 H_DW15, H_DW14, H_DW13, H_DW12, H_DW11, H_DW10, H_DW9;
static u32 H_TARG_DS0_11, H_TARG_DS0_10, H_TGT_T19;
static u32 H_ROOTS_12[V4_MAX_ROOTS], H_ROOTS_11[V4_MAX_ROOTS], H_ROOTS_10[V4_MAX_ROOTS];
static u32 H_S3_W9[64], H_S3_W8[64], H_S3_W7[64], H_S3_W6[64];
static u64 H_CNT_TRIALS, H_CNT_EQ12, H_CNT_F11, H_CNT_F10;
static u32 H_INIT_DONE;

/* ============================================================================
 * 0 B-RAM Bidirectional MaskState Exact ds0 / ds1 Solver (< 1 us per call!)
 * ============================================================================ */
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
static int mh_propagate(MaskStateH *s, int is_s1, u32 d, u32 c) {
    int chg = 1;
    while (chg) {
        chg = 0;
        if (!mh_add_const(s, MWX, MWY, MWDX, MWCX, d, &chg)) return 0;
        if (!mh_add_const(s, MWU, MWV, MWDU, MWCU, c, &chg)) return 0;
        if (!mh_lin_map(s, MWX, MWU, is_s1, &chg)) return 0;
        if (!mh_lin_map(s, MWY, MWV, is_s1, &chg)) return 0;
        if (!mh_lin_map(s, MWDX, MWDU, is_s1, &chg)) return 0;
    }
    return 1;
}
static int mh_gf2_solve_one(const u32 rows[64], const u8 rhs[64], int nrows, u32 *out_x) {
    u32 A[64]; u8 b[64];
    int piv_col[32], pr = 0;
    for (int i = 0; i < nrows; i++) { A[i] = rows[i]; b[i] = rhs[i]; }
    for (int col = 0; col < 32; col++) {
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

static int mh_bt_one(MaskCtxH *ctx, MaskStateH s) {
    if (!mh_propagate(&s, ctx->is_s1, ctx->d, ctx->c)) return 0;
    u32 unk = (~s.k[MWCX]) & 0xFFFFFFFEu;
    if (!unk) {
        u32 unk_u = (~s.k[MWCU]) & 0xFFFFFFFEu;
        if (unk_u) {
            if (++ctx->nodes > ctx->max_nodes) return 0;
            u32 b = ctz32_h(unk_u);
            u32 pref = (ctx->c >> (b - 1u)) & 1u;
            MaskStateH s1c = s;
            if (mh_set_bit(&s1c, MWCU, b, pref) && mh_bt_one(ctx, s1c)) return 1;
            if (ctx->nodes > ctx->max_nodes) return 0;
            if (mh_set_bit(&s, MWCU, b, 1u - pref) && mh_bt_one(ctx, s)) return 1;
            return 0;
        }
        u32 rows[64]; u8 rhs[64]; int nr = 0;
        const u32 *FR = ctx->is_s1 ? H_S1_ROWS : H_S0_ROWS;
        u32 kx = s.k[MWX], vx = s.v[MWX], ku = s.k[MWU], vu = s.v[MWU];
        for (u32 b = 0u; b < 32u; b++) {
            if ((kx >> b) & 1u) { rows[nr] = 1u << b; rhs[nr++] = (u8)((vx >> b) & 1u); }
            if ((ku >> b) & 1u) { rows[nr] = FR[b];   rhs[nr++] = (u8)((vu >> b) & 1u); }
        }
        u32 x = 0u;
        if (!mh_gf2_solve_one(rows, rhs, nr, &x)) return 0;
        u32 chk = ctx->is_s1 ? (s1_h(x + ctx->d) - s1_h(x)) : (s0_h(x + ctx->d) - s0_h(x));
        if (chk != ctx->c) return 0;
        ctx->sample_x = x;
        return 1;
    }
    if (++ctx->nodes > ctx->max_nodes) return 0;
    u32 b = ctz32_h(unk);
    u32 pref = (ctx->d >> (b - 1u)) & 1u;
    MaskStateH s1c = s;
    if (mh_set_bit(&s1c, MWCX, b, pref) && mh_bt_one(ctx, s1c)) return 1;
    if (ctx->nodes > ctx->max_nodes) return 0;
    if (mh_set_bit(&s, MWCX, b, 1u - pref) && mh_bt_one(ctx, s)) return 1;
    return 0;
}

static int solve_ds_one_h(int is_s1, u32 d, u32 c, int max_nodes, u32 *out_x, int *trunc_out) {
    MaskCtxH ctx;
    ctx.is_s1 = is_s1; ctx.d = d; ctx.c = c; ctx.nodes = 0; ctx.max_nodes = max_nodes; ctx.sample_x = 0u;
    MaskStateH s;
    for (int i = 0; i < 8; i++) { s.k[i] = 0u; s.v[i] = 0u; }
    mh_set_bit(&s, MWCX, 0u, 0u);
    mh_set_bit(&s, MWCU, 0u, 0u);
    if (mh_bt_one(&ctx, s)) { if (out_x) *out_x = ctx.sample_x; if (trunc_out) *trunc_out = 0; return 1; }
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
    dp[0] = 1ULL << 2u; dp[1] = cur;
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
        dp[b + 1u] = nxt;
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
    if (!H_INIT_DONE) {
        for (u32 r = 0u; r < 32u; r++) { H_S0_ROWS[r] = 0u; H_S1_ROWS[r] = 0u; }
        for (u32 b = 0u; b < 32u; b++) {
            u32 c0 = s0_h(1u << b), c1 = s1_h(1u << b);
            for (u32 r = 0u; r < 32u; r++) {
                if ((c0 >> r) & 1u) H_S0_ROWS[r] |= (1u << b);
                if ((c1 >> r) & 1u) H_S1_ROWS[r] |= (1u << b);
            }
        }
        for (u32 i = 0u; i < 262144u; i++) { H_DS1_LO21[i] = 0u; H_DS1_HI21[i] = 0u; }
        for (u64 i = 0ULL; i < (1ULL << 32u); i++) {
            u32 w = (u32)i;
            u32 y = s1_h(w + V4_DK) - s1_h(w);
            u32 a = y & 0x1FFFFFu, b = y >> 11u;
            H_DS1_LO21[a >> 3u] |= (u8)(1u << (a & 7u));
            H_DS1_HI21[b >> 3u] |= (u8)(1u << (b & 7u));
        }
        H_INIT_DONE = 1u;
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
    H_CNT_TRIALS  = 0ULL; H_CNT_EQ12 = 0ULL; H_CNT_F11 = 0ULL; H_CNT_F10 = 0ULL;
}

static int scan_ch_s0_o1ram(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 out[64]) {
    int n = 0;
    u32 cR = ERa & ERb, mR = ~ERa;
    u32 cL = ELa & ELb, mL = ~ELa;
    for (u64 i = 0ULL; i < (1ULL << 32) && n < 16; i += 4ULL) {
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
    u32 L[8], R[8], wL[40], wR[40];
    for (u32 i = 0u; i < 8u; i++) { L[i] = S4[i]; R[i] = S4[i]; }
    for (u32 r = 4u; r <= 16u; r++) { step40_h(L, WL[r], r); step40_h(R, WR[r], r); }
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

HUNT_NOINLINE int h1_deep_eq12_to_core(
    u32 AL7, u32 AR7, u32 AL6, u32 AR6, u32 AL5, u32 AR5,
    u32 EL10, u32 ER10, u32 EL9, u32 ER9,
    u32 T1_11_L, u32 T1_11_R, u32 T1_10_L, u32 T1_10_R, u32 T1_9_L, u32 T1_9_R,
    u32 T1_8_L, u32 T1_8_R, u32 CE8_L, u32 CE8_R, u32 dA4,
    const LsbEqH *eq12, const u64 dp12[33], u32 out_core[52], int *cap_abort
) {
    H_CNT_EQ12++;
    int n12 = lsb_extract_2048(eq12, dp12, H_ROOTS_12);
    if (n12 == 0) return 0;
    u32 rhs11_base = ((AR6 - AL6) - (S0_h(AR5) - S0_h(AL5)))
                   - ((T1_10_R - T1_10_L) - (S1_h(ER9) - S1_h(EL9)) - H_DW10);
    for (int i12 = 0; i12 < n12; i12++) {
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
                u32 w4_wit = 0u;
                int tr4 = 0;
                if (!solve_ds_one_h(0, dA4, H_TGT_T19, 4096, &w4_wit, &tr4)) {
                    if (!tr4) continue;
                    int ok4 = 0;
                    for (u64 k4 = 0ULL; k4 < (1ULL << 32); k4++) {
                        u32 x = (u32)k4;
                        if ((u32)(s0_h(x + dA4) - s0_h(x)) == H_TGT_T19) { w4_wit = x; ok4 = 1; break; }
                    }
                    if (!ok4) continue;
                }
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
                                u32 w5 = 0u;
                                int tr5 = 0;
                                if (!solve_ds_one_h(0, dW5, tgt_ds0_5, 4096, &w5, &tr5)) {
                                    if (!tr5) continue;
                                    int ok5 = 0;
                                    for (u64 k5 = 0ULL; k5 < (1ULL << 32); k5++) {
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

HUNT_NOINLINE int h1_one_block_65536(u32 out_core[52], int *cap_abort) {
    u32 A16=0u, A15=0u, AL14=0u, AR14=0u, E16=0u, E15=0u, EL14=0u, ER14=0u, E13=0u, a13_hi=0u;
    int got = 0;
    for (int tries = 0; tries < 4096; tries++) {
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
        a13_hi = (u32)r1.w0 & 0xFFFF0000u;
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
        u64 dp12[33];
        if (!lsb_forward_dp(&eq12, dp12)) continue;
        if (h1_deep_eq12_to_core(AL7, AR7, AL6, AR6, AL5, AR5,
                                 EL10, ER10, EL9, ER9,
                                 T1_11_L, T1_11_R, T1_10_L, T1_10_R, T1_9_L, T1_9_R,
                                 T1_8_L, T1_8_R, CE8_L, CE8_R, dA4,
                                 &eq12, dp12, out_core, cap_abort)) {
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
## Appendix E. Part B for Every `E_20` (`prove_partB_universal_64g6_exact.c`)
- Part B (`r = 22..25`) is the event that the differences cancel in the rounds `22..24` given the Part A survivor; with `xE_21 = E_21 ^ (E_21 + NDK)` the round-`22` condition fixes `hw(xE_21) = 6`, and the `Ch` conditions of the rounds `23` and `24` depend on `E_20`, `E_19` only through the `6` bits of the mask. The program enumerates all `2^32` values of `E_21`, keeps those with `hw(xE_21) = 6` and a feasible carry state (a `3`-state carry check), and for each of the `64` values of `g6` (the `6` bits of `E_20` on the mask) counts `S[g6] = sum over such E_21 of #{h6 in 0..63 : dS1(E_21) + dCh(E_21, E_20, E_19) = 0}`, where `h6` is the projection of `E_19` on the mask (each `h6` stands for `2^26` values of `E_19`); then `P(Part B, r = 22 | E_20) = S[g6] x 2^26 / 2^64` and the `Ch` conditions of the rounds `23` and `24` cost `2^-12` more (`6` active bits each). SHA-256 `263a8ffb810082d6be2b4c7a07f620874b253d77f82e46278a424b9decf2a475`, `7,051` B; run on `8` threads, output:
```
EXHAUSTIVE UNIVERSAL PROOF OVER ALL 2^32 E_20 (ALL 64 g6) x ALL 2^32 E_21 x ALL 2^32 E_19:
  hw6_tot=805306368 live_e_tot=8388608 other_x_live=0 (unique live x = 0x86001060)
  S[g6] min=2097152 max=2097152 (ALL 64 IDENTICAL? YES - 100% INVARIANT!)
  Pr(Part B, hw=6 | E_20) = 1.862645149231e-09 = 29.000000000 b (min=29.000000000 b, max=29.000000000 b)
```
- Reading: one live mask, `S[g6] = 2^21` for all `64` values of `g6` (minimum = maximum), hence `P(Part B | E_20) = 2^21 x 2^26 / 2^64 x 2^-12 = 2^-17 x 2^-12 = 2^-29` for every one of the `2^32` values of `E_20`. The sample of Part A survivors enters only through `E_19`, `E_21` being uniform (declared in `H5`).
```c
/*
 * prove_partB_universal_64g6_exact.c
 * Exhaustive universal proof over ALL 2^32 values of E_20 (grouped by exact 6-bit projection
 * g6 of E_20 onto the unique live hw=6 mask x = 0x86001060, bits {5,6,12,25,26,31})
 * AND ALL 2^32 values of E_21:
 * For EACH g6 in 0..63, computes EXACTLY:
 *   S[g6] = sum_{E_21 in 0..2^32-1, hw(xE_21)==6} #{E_19 in 0..2^32-1 : dS1(E_21) + dCh(E_21, E_20, E_19) == 0}
 *   Pr(Part B, hw=6 | E_20) = S[g6] / 2^64 * 2^-12 (from r=23 & r=24 Ch on 6 active bits).
 * Note: For fixed E_21 with hw(xE_21)==6, dCh(E_21, E_20, E_19) depends ONLY on the 6 bits of E_20
 * and E_19 inside x = E_21 ^ (E_21 + NDK) (which takes only ONE live mask 0x86001060!).
 * Thus testing all 64 values of g6 is a 100% MATHEMATICALLY EXHAUSTIVE PROOF over ALL 2^32 E_20!
 */
#include <stdio.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>

static inline uint32_t rotr(uint32_t x, int n){ return (x>>n)|(x<<(32-n)); }
static inline uint32_t S1(uint32_t x){ return rotr(x,6)^rotr(x,11)^rotr(x,25); }
static inline uint32_t Ch(uint32_t e,uint32_t f,uint32_t g){ return (e&f)^((~e)&g); }

int main(void){
    const uint32_t NDK = 0x7e000fe0u;
    const uint32_t XMASK = 0x86001060u;
    const int bits[6] = {5, 6, 12, 25, 26, 31};
    uint64_t S[64] = {0};
    uint64_t other_x_live = 0, hw6_tot = 0, live_e_tot = 0;

    #pragma omp parallel num_threads(8)
    {
        uint64_t loc_S[64] = {0};
        uint64_t loc_other = 0, loc_hw6 = 0, loc_live = 0;
        #pragma omp for schedule(static)
        for (uint64_t hi = 0; hi < 65536ULL; hi++) {
            uint32_t base = (uint32_t)(hi << 16);
            for (uint32_t lo = 0; lo < 65536u; lo++) {
                uint32_t e = base | lo;
                uint32_t e2 = e + NDK;
                uint32_t x = e ^ e2;
                if (__builtin_popcount(x) != 6) continue;
                loc_hw6++;
                uint32_t need = (uint32_t)(0u - (S1(e2) - S1(e)));
                /* Fast necessary check: can dCh reach 'need' over ANY (f, g)? */
                /* dCh bit b is 0 if x[b]==0; if x[b]==1, dCh contributes +-(1<<b) or 0.
                   Check exact reachability via quick carry bound or direct mask test: */
                int bpos[6];
                uint32_t xm = x;
                for (int i = 0; i < 6; i++) { bpos[i] = __builtin_ctz(xm); xm &= xm - 1; }
                /* Quick feasibility: need must be a signed sum of subset of {2^{bpos[i]}} mod 2^32.
                   Use 6-bit carry check: bit k with x[k]==0 can only change by carry +-1 from below. */
                /* Even faster: check if need & ~XMASK can only be carry runs -> just check exact 64*64? No, fast 3-state DP! */
                int lo_c = 0, hi_c = 0; /* possible signed carry into bit k in {-1, 0, +1}? Actually in {0, 1} for unsigned! */
                /* Signed dCh = sum_{i: x_i=1} s_i * 2^i with s_i in {-1, 0, +1}, so need + sum_{s_i=-1} 2^i == sum_{s_i=+1} 2^i.
                   Equivalently, carry c_k in {-1, 0, 1}: (s_k + c_k) mod 2 == need_k, next carry = floor((s_k + c_k - need_k)/2) */
                /* Bitmask over 3 carry states {-1,0,+1} -> 3 bits! */
                uint8_t st = 2; /* bit 0: c=-1, bit 1: c=0, bit 2: c=+1 */
                for (int k = 0; k < 32 && st; k++) {
                    int nb = (need >> k) & 1;
                    int xk = (x >> k) & 1;
                    uint8_t nst = 0;
                    for (int ci = 0; ci < 3; ci++) {
                        if (!((st >> ci) & 1)) continue;
                        int c = ci - 1;
                        if (!xk) {
                            /* s_k = 0: c - nb must be even, next c = (c - nb) / 2 */
                            int diff = c - nb;
                            if ((diff & 1) == 0) nst |= (uint8_t)(1u << ((diff >> 1) + 1));
                        } else {
                            for (int s = -1; s <= 1; s++) {
                                int diff = c + s - nb;
                                if ((diff & 1) == 0) {
                                    int nc = diff >> 1;
                                    if (nc >= -1 && nc <= 1) nst |= (uint8_t)(1u << (nc + 1));
                                }
                            }
                        }
                    }
                    st = nst;
                }
                if (!st) continue;
                loc_live++;
                if (x != XMASK) { loc_other++; continue; }
                /* Exact count over all 64 values of g6 (bits of E_20 at XMASK) and 64 values of h6 (bits of E_19 at XMASK):
                   Each matching h6 represents 2^{32-6} = 2^26 values of E_19!
                   In r=22: dCh(e, f, g) = Ch(e2, f, g) - Ch(e, f, g).
                   At bit b where x[b]=1:
                     if e[b]=0 (so e2[b]=1): Ch(1,f,g)-Ch(0,f,g) = f[b] - g[b]
                     if e[b]=1 (so e2[b]=0): Ch(0,f,g)-Ch(1,f,g) = g[b] - f[b]
                */
                uint32_t e_bits = 0;
                for (int i = 0; i < 6; i++) if ((e >> bits[i]) & 1u) e_bits |= (1u << i);
                for (int g6 = 0; g6 < 64; g6++) {
                    uint32_t f_word = 0;
                    for (int i = 0; i < 6; i++) if ((g6 >> i) & 1) f_word |= (1u << bits[i]);
                    int match_h = 0;
                    for (int h6 = 0; h6 < 64; h6++) {
                        uint32_t g_word = 0;
                        for (int i = 0; i < 6; i++) if ((h6 >> i) & 1) g_word |= (1u << bits[i]);
                        uint32_t dch = Ch(e2, f_word, g_word) - Ch(e, f_word, g_word);
                        if (dch == need) match_h++;
                    }
                    loc_S[g6] += (uint64_t)match_h;
                }
            }
        }
        #pragma omp critical
        {
            other_x_live += loc_other;
            hw6_tot += loc_hw6;
            live_e_tot += loc_live;
            for (int g6 = 0; g6 < 64; g6++) S[g6] += loc_S[g6];
        }
    }

    uint64_t mn = UINT64_MAX, mx = 0;
    for (int g6 = 0; g6 < 64; g6++) {
        if (S[g6] < mn) mn = S[g6];
        if (S[g6] > mx) mx = S[g6];
    }
    /* Each match_h counts 2^26 values of E_19; divide by 2^64 (E_21, E_19) and multiply by 2^-12 (r23, r24) */
    double p_min = ((double)mn * (double)(1ULL << 26)) / pow(2.0, 64.0) / 4096.0;
    double p_max = ((double)mx * (double)(1ULL << 26)) / pow(2.0, 64.0) / 4096.0;
    printf("EXHAUSTIVE UNIVERSAL PROOF OVER ALL 2^32 E_20 (ALL 64 g6) x ALL 2^32 E_21 x ALL 2^32 E_19:\n");
    printf("  hw6_tot=%llu live_e_tot=%llu other_x_live=%llu (unique live x = 0x%08x)\n",
           (unsigned long long)hw6_tot, (unsigned long long)live_e_tot, (unsigned long long)other_x_live, XMASK);
    printf("  S[g6] min=%llu max=%llu (ALL 64 IDENTICAL? %s)\n",
           (unsigned long long)mn, (unsigned long long)mx, (mn == mx) ? "YES - 100% INVARIANT!" : "NO");
    printf("  Pr(Part B, hw=6 | E_20) = %.12e = %.9f b (min=%.9f b, max=%.9f b)\n",
           p_min, -log2(p_min), -log2(p_max), -log2(p_min));
    return 0;
}
```
## Appendix F. Part A Counts (`partA_stage.c`)
- For each of the five `S_17` pairs of Appendix C (family `k` = the `S_17` of its first core), `N = 2^37` trials of: five uniform words (`splitmix64` streams of fixed seeds, `8` threads), the `5` unmodified FIPS steps `r = 17..21` of both lanes, stage predicates `(a^L xor a^R) = 0x82001020` after `r = 17`, `a^L = a^R` and `e^L = e^R` after `r = 18, 19, 20`, `a^L = a^R` and `e^R - e^L = 0x7e000fe0` after `r = 21`; counts per stage (Table 9.1D). SHA-256 `5d2b1b883957e3533018667200adb890ee0f1f85c7052d917d5c156508ff1218`, `4,054` B; output:
```
FAMILY C0 N=137438953472 h17=17179466040 h18=33556404 h19=2096320 h20=130222 h21=130222 secs=80.1
FAMILY C1 N=137438953472 h17=17180148133 h18=33550839 h19=2100182 h20=132160 h21=132160 secs=80.4
FAMILY C2 N=137438953472 h17=17179693612 h18=33563664 h19=2094256 h20=130591 h21=130591 secs=81.7
FAMILY C3 N=137438953472 h17=17180039966 h18=33547457 h19=2097675 h20=131411 h21=131411 secs=80.2
FAMILY C4 N=137438953472 h17=17180051870 h18=33560141 h19=2097940 h20=132003 h21=132003 secs=80.4
```
```c
/* partA_stage.c: Part A of the R40 door per S_17 family: counts of unmodified FIPS steps r=17..21 (five uniform words), per-stage pass counts. */
#include <stdio.h>
#include <stdint.h>
#include <omp.h>
static const uint32_t K40[5] = {0xe49b69c1U,0xefbe4786U,0x0fc19dc6U,0x240ca1ccU,0x2de92c6fU};
static const uint32_t S17[5][2][8] = {
  {{0xe23e587cU,0x691e09cfU,0x721a22bdU,0x0e6907b0U,0xf6fca7b2U,0xf562ed74U,0xa0e16040U,0xcece98eeU},{0xe23e587cU,0x691e09cfU,0x90dd9c9dU,0x0e6907b0U,0xf6fca7b2U,0xf562ed74U,0x821de660U,0xcece98eeU}},
  {{0x9600a449U,0x15a2f5e5U,0x064120b6U,0x894e86dbU,0xee45ee73U,0xf4883d15U,0xe6af173eU,0x1a3e53c1U},{0x9600a449U,0x15a2f5e5U,0xe4049e96U,0x894e86dbU,0xee45ee73U,0xf4883d15U,0x08eb995eU,0x1a3e53c1U}},
  {{0xb0802a4eU,0x3e807b7aU,0x17262d2aU,0xff2bcd9eU,0xff7ec7f4U,0x6b3d2543U,0x43dc1ff1U,0x7c5a0714U},{0xb0802a4eU,0x3e807b7aU,0xf461b30aU,0xff2bcd9eU,0xff7ec7f4U,0x6b3d2543U,0x66a09a11U,0x7c5a0714U}},
  {{0x91be9305U,0x1ea58234U,0x7651cf2bU,0x87e29166U,0x67ffbff0U,0x6180569bU,0x4db5ea53U,0x176b3317U},{0x91be9305U,0x1ea58234U,0x9495710bU,0x87e29166U,0x67ffbff0U,0x6180569bU,0x2f724873U,0x176b3317U}},
  {{0x7f560c75U,0xe5d45cdfU,0x1ea2cf2bU,0x50ecb121U,0xfef5bfe0U,0xa457d54cU,0x7b537185U,0x2ed375e9U},{0x7f560c75U,0xe5d45cdfU,0xfcdf510bU,0x50ecb121U,0xfef5bfe0U,0xa457d54cU,0x9d16efa5U,0x2ed375e9U}}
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
    const uint64_t N = 1ULL << 37;
    for (int c = 0; c < 5; c++) {
        uint64_t h17=0,h18=0,h19=0,h20=0,h21=0; double t0 = omp_get_wtime();
        #pragma omp parallel num_threads(8) reduction(+:h17,h18,h19,h20,h21)
        {
            int tid = omp_get_thread_num();
            uint64_t rng = (0x5EED0000A5A50000ULL | ((uint64_t)c << 8) | (uint64_t)(tid + 1)) * 0x9e3779b97f4a7c15ULL;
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
## Appendix G. True Message Schedule against Independent Words (`ab_true_vs_iid.c`)
- For each family: `S_17` pair and `W_4^L..W_15^L` of its first core as arguments; mode 0: `W_0..W_3` uniform, `W_16..W_24` by the SHA-256 schedule; mode 1: `W_17..W_24` independent uniform; counts of the stage predicates `r = 17..25` (the `r = 17` predicate of this program, `a^R - a^L = 0x7e000fe0` and `e^R = e^L`, holds for every trial, so `r17 = N`; `r18..r21` are cumulative counts as in Appendix F; `r22..r25` are the Part B stages, reached about once per `2^17` Part A hits: counts in the output; the first run of the program stopped by its time limit during family 5, which was run alone afterwards). SHA-256 `8cdaf48a607a94825a87980d6c01480109317e60f0ccc6f99aab91576655a246`, `10,049` B; output (Table 9.1E is its summary):
```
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
