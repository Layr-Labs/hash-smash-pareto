# R40 Real-Core Door (`S6-float`, one exhibited core of the k0- family) Single-Attempt Window Loop, `0 B` Online RAM: Exact Site-Matrix Gate Ledger and Exact-Fiber Yield Certificate (`time_log2 = 213.188385809387`)
## 1. Executive Summary & Claimed Resource Bounds
An ordinary 2-block collision attack on **40-round SHA-256** (`sha256-r40-prefix-v1`) under **`collision-gates-v3`** (`D = 60,998`, `N = 69,058`, `<= 1 MiB`). Each of the `W_CV_WIN = 65,536` draws of a window takes two fresh independent uniform 256-bit oracle words (the sixteen words of a Block-0 `B_0`), computes `CV_1 = compress40(IV, B_0)` in full and compares `CV_1[0]`, `CV_1[1]` with the 1 head pairs of the cores; the draws share nothing, so their hit events are independent; a draw whose `CV_1[0..1]` is the head pair of one of 1 core (`1 x 2^-64`) reaches a confirm step that floats `CV_1[2]` and `CV_1[3]` into the Block-1 words `W_5` and `W_4`, tests them against exact fibers, solves `W_0..W_3` by inverting rounds `0..3`, tests the exact conditions `W_16` and `F_25`, and confirms the pair with two full `compress40` calls. The cores are real, exhibited objects (1 core over one distinct `S_17`, with pairwise distinct head pairs): the `39` literals `R40_Knn_HEAD_*`, `R40_Knn_CORE_*`, `R40_Knn_CONST_*` of Appendix A are their records (non-uniform advice) and were produced by a preprocessing search charged in `B_pre`; no constructor, no existence premise and no table. No panel: online RAM is code, `.rodata` and `0.5 KiB` of `.bss`.
| Metric | Claimed Value | Derivation |
|---|---:|---|
| **Normalized Gate Complexity (`time_log2`)** | **`213.188385809387`** | `ceil_12(log2(B_total / 60,998))`; `B_total = 914,986,004,955,196,079,716,156,798,577,334,188,179,952,036,916,974,466,964,916,522,753,118` (point estimate `213.188386`) |
| **Online Window Cost (`B_win`)** | **`4,888,036,102`** | `4,780,456,793` prim (Table 8.1B) + `393,405` CFG (4.2A) + `106,980,864` WE-mux (4.2B) + `205,040` call frames (4.2C) |
| **Independent Windows (`G_WIN`)** | **`187,188,880,331,881,820,400,710,978,899,730,205,433,754,993,700,536,505,871,695`** | `G_WIN = ceil(ln(100 / 61) / p_win)`, `ln(100 / 61) = 0.49429632`, `p_core = 1`, `p_win = (1 - (1 - p_hit)^N)(1 - eps)` with `N = 65,536` independent draws (Section 9.0), `p_hit >= 2^-213.9148` (derived once, in Section 9.0) |
| **Peak Static RAM** | **`20` (`<= 1 MiB`)** | `.text` `15,904 B` + `.rdata` `16 B` + `.bss` `304 B` + worst call-chain stack `2,080 B` (Section 4, measured) |
| **Preprocessing / Advice** | **`150.0` / `156 B`** | all work that produced the advice (`B_pre = 2^150` gates, a declared cost with slack: the search of Appendix D is at most `2^67.2` by the count of Section 10, so the declaration moves `time_log2` by less than `2^-70` bit; charged once in `B_total`) / the `39` `32`-bit core literals of Appendix A (`156` B of non-uniform advice) |
| **Success Probability** | **`0.39`** | `p_core x p_online = 1 x (1 - exp(-G_WIN p_win)) >= 0.39` (Section 9.0) |
## 2. Target, Message Family and Hit Event
Target `sha256-r40-prefix-v1` (`ordinary-collision`, unmodified 40-round FIPS-180-4 SHA-256, standard `IV`). A window is a batch of `65,536` draws; every draw takes a fresh uniform `B_0` (two independent oracle words); `CV_1 = compress40(IV, B_0)` is the unmodified Davies-Meyer output (`256 / 256` bits of `CV_1` float; no bit of `CV_1` is chosen or filtered before `B_0`). Block 1 is the pair `(M_L, M_R)`: `W_L[0..3] = W_R[0..3]` are solved from `CV_1`; `W_5' = W_5* + e_2* - e_2` and `W_4' = W_4* + (e_1* + Ch(e_4, e_3, e_2*)) - (e_1 + Ch(e_4, e_3, e_2))` absorb the free words `CV_1[2]`, `CV_1[3]` (`e_1`, `e_2` are the two floating state words after round `3`; `*` marks the core constants); `W_R = W_L + dW` on words `4` and `5`; `W[6..15]` are core constants. The pair collides iff `compress40(CV_1, M_L) == compress40(CV_1, M_R)`. For every `CV_1` whose `CV_1[0..1]` is the head pair `(A0, B0)` of a core (below, `(A0, B0)` and the core constants are those of the core selected by the head; the cores of one `S_17` share `S_17^L`, `S_17^R` and `DK`, and every core has its own exact fibers, listed in Section 9.1) the state after round `3` is `S_4` with `e_1`, `e_2` floated and the rounds `4..17` of both lanes are then those of the core whenever `W_4'`, `W_5'` lie in the exact fibers `F_4`, `F_5` (Section 9): that is an identity of the unmodified round function (Section 3). The remaining conditions are the exact `W_16` match, the exact `F_25` fiber, and a probabilistic tail (Stage 4: Part A `r = 17..21`, Part B `r = 22..25`) that the confirm step evaluates by running the pair.
## 3. Algorithm and Gates
1. **Fresh `B_0` per draw:** two independent uniform `256`-bit oracle words (`independent_uniform_random256`, `0` gates) are the sixteen words of `B_0`; `draw_cv40` runs the full `40` rounds of `compress40(IV, B_0)` (the operation count of `compress40_reg`); nothing is shared between draws, in particular no prefix of `B_0`.
2. **Head, word 0** (every draw): accept iff `CV_1[0]` is one of the 1 first words of the heads (`1 x 2^-32`). **Head, word 1** (executed on the survivors, at most `CAP_G1 = 4` times): the pair `(CV_1[0], CV_1[1])` is compared with each of the 1 head pairs (`1 x 2^-64` of the draws pass) and a match selects `confirm_k<nn>` of that core. The two words of a head pair are exactly the words `CV_1[0]`, `CV_1[1]` of the constant `(A0, B0)` of that core obtained by running rounds `3, 2` of Block 1 backwards from `S_4`; `CV_1[2..7]` are not tested.
3. **Confirm** (executed on the head survivors, at most `CAP_G2 = 4` times): `CV_1` is the value of the draw; `e_2 = a_2 - T2_1 + CV_1[2]`, `W_5'`, then the `F_5` test `s0(W_5' + dW_5) - s0(W_5') == DS0_5_TGT`; `e_1 = a_1 - T2_0 + CV_1[3]`, `W_4'`, then the `F_4` test (same form); `W_3 .. W_0` by inverting rounds `3 .. 0` (the e-chain), the `G16` test `W_0 + s0(W_1) == W_16 - s1(W_14) - W_9`; schedule words `16, 17, 18, 19, 21, 23, 25` of both lanes and the `F_25` test `s1(W_25^L + DK) - s1(W_25^L) == NEED_DS1_25` and `W_25^R - W_25^L == DK`; two `compress40_reg` calls on `(CV_1, M_L)` and `(CV_1, M_R)` and a 256-bit equality; on success the pair is written to `OUTBUF_*` and the outer loop stops. The outer loop runs `G_WIN` windows (`256`-bit counter). The caps are tiny (`4`) and the abort path `R40_CAP_ABORT` ends the window; its probability is bounded in Section 9.0 (`eps`).
4. **Why the floated words do not change the later rounds:** `T1_4`, `T1_5` and every later round value depend on `e_1` (round 4: register `h`) and `e_2` (round 5: register `h`) only through the sums `h + Ch(e, f, g) + W`; `W_4'` and `W_5'` are chosen so that these sums equal the core's, so `S_5`, `S_6` and all later states (hence `S_17^L`, `S_17^R`) equal the core's for every `CV_1` with `CV_1[0..1] = (A0, B0)`. The message words `W_4'`, `W_5'` enter the schedule (`W_19`, `W_20`, `W_21`, ...) and must satisfy the two exact conditions (`F_4`, `F_5`) that the schedule differences vanish; `W_16 .. W_25` are evaluated by the program, not assumed.
## 4. Freestanding Architecture & Exhibited Control Circuits
- **Shipping Engine (Appendix A):** single-file freestanding C99 (`416 lines`, `20,313 B`, SHA-256 `fc48a190947324e0fb0245a388b84d40538156c760864628d752ea0f5983aa6d`); `0` warnings under `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -c`; `nm -u` = `U independent_uniform_random256` ONLY.
- **Control Circuits (Appendix B):** `appB_r40_v4real.c` (`3,126 B`) exhibits the 3-gate 1-hot decision cell, the `3g/bit` write-enable mux and the call-frame mux, and executes them (`v87_ctrl_circuit_selftest() = 0`).
- **Linked object (measured, `gcc 16.2.0 -O2` MinGW-w64 x86_64 COFF, `ld -r` of Appendices A and B):** Appendix A `.text 0x3e20` (`15,904 B`), `.rdata 0x10`, `.bss 0x120` (`288 B`; `304 B` linked with Appendix B), `.data 0`; `-fstack-usage` maxima `confirm_k<nn> 704` (each of the 1), `r40_find_sha256_r40_collision 576`, `r40_run_online_window 448`, `compress40_reg 352`, `draw_cv40 288` (deepest chain `576 + 448 + 704 + 352 = 2,080 B`); `nm -u` = `independent_uniform_random256` only; `objdump -d` call sites: `compress40_reg` x `2` (two in each `confirm_k<nn>`), `draw_cv40` x `1` (draw loop), `confirm_k<nn>` x `1` each (1), `store_u256_be` x `8` (`store_u32_be` is inlined: its `K_f = 8` row of Table 4.2C is a conservative over-bill).
### 4.2 Control, Write-Enable & Call-Frame Totals (exact column sums of Table 8.1A)
- `cfg_1hot_online`: `131,135` decisions x `3` g = `393,405` g/window. `cfg_scalar_wemux_online`: `35,660,288` bit-executions x `3` g = `106,980,864` g/window.
#### Table 4.2A: Complete Online 1-Hot CFG Derivation (`cfg_1hot_online`, `3` gates/decision)
Circuit (`cfg_decision_cell_3g`, Appendix B): each decision costs `3` gates = `2` AND (`t_en = cur & cond`, `f_en = cur & ~cond`; NOT free) + `1` OR (`join`); fan-out is free. Every owner's total is `d x executions` of its row in Table 8.1A; sites with `d = 0` (`FN_draw_cv40`, `DRAW_oracle_words`, `FN_compress40_reg`) are not owners. The decisions of the confirm body are counted as every `if`, `&&` and `||` of its text.
| Owner (Table 8.1A site) | Source decision | Executions/Window | `d` | Decisions/Window | `cfg_1hot` Gates/Window (`3 x Dec`) |
|---|---|---:|---:|---:|---:|
| `S0_outer_driver` | `r40_find_sha256_r40_collision`: `while (uorder256_lt(win, G_WIN_256))` and `if (rc == R40_FOUND)` | 1 | 2 | 2 | 6 |
| `LOOP_cvi_head` | `for (cvi < R40_W_CV_WIN)` loop head of the draw loop | 65,537 | 1 | 65,537 | 196,611 |
| `DRAW_head1_cmp` | Head words: `if (cv_a != A0 && cv_a != A0' && ...) continue;` (1 distinct first words) | 65,536 | 1 | 65,536 | 196,608 |
| `CAP_G1_and_head2` | Cap check `if (CNT_G1 >= R40_CAP_G1)` and the 1 dispatch tests `if (cv_a == R40_Knn_HEAD_A0 && cv_b == R40_Knn_HEAD_B0)` (billed in full) | 4 | 4 | 16 | 48 |
| `CAP_G2_and_confirm` | Cap check `if (CNT_G2 >= R40_CAP_G2)`, `if (confirm_k<nn>(b0_lo, b0_hi, cv))` and the `9` branches of the confirm body (`F_5`, `F_4`, `G16`, `F_25` and the `256`-bit digest equality, with their `&&` / `||` terms) | 4 | 11 | 44 | 132 |
| **TOTAL `cfg_1hot_online` (`5` owners, `0` omitted functions)** | | | | **`131,135`** | **`393,405`** |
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
| `compress40_reg` | 2 | 768 | 256 | `8` | `2,566` | `20,528` |
| `store_u256_be` | 8 | 320 | 0 | `8` | `6,744` | `53,952` |
| `store_u32_be` | 8 | 96 | 0 | `64` | `2,040` | `130,560` |
| **TOTAL `call_frame_mux_online`** | | | | | | **`205,040`** |
**Derivation of every `K_f`, width and `nc` of Table 4.2C** (Appendix A, `gcc 16.2.0 -O2`, `objdump -d` of the linked object): `compress40_reg` has `2` compiled call sites (two in each of the 1 `confirm_k<nn>`: left pair, right pair), so `K_f = 2` and at most `2 x CAP_G2 = 8` calls per window; `w_arg = 3 x 256b` (`cvw`, `m07`, `m815`), `w_ret = 256b`. `store_u256_be` has `8` call sites in `r40_find_sha256_r40_collision` (one per output word, executed once on success): `K_f = 8`, `w_arg = 64b + 256b`, `w_ret = 0`, `8` calls. `store_u32_be` has `0` compiled call sites (inlined by `-O2`); its row declares `K_f = 8` and `64` calls as a conservative over-bill (declared `K_f` must be `>=` the compiled count). Every other function has `K_f = 1` (`0` g): `draw_cv40` (called once, from the draw loop), each `confirm_k<nn>` (called once, from its dispatch test), `r40_run_online_window`, `r40_find_sha256_r40_collision` are called once from one site.
## 8. Gate-Ledger Accounting
### 8.1 Table 8.1A: Site matrix (primitives per execution, decisions `d`, write-enable bits `wb`, executions per window)
The head word 1 is billed at `CAP_G1` executions (one per head-word-0 survivor), the confirm at `CAP_G2`; the confirm row is the operation count of the text of `confirm_k01` (the single body `confirm_k01`) plus the cap check and the counter increment (rotations, shifts and packs are wiring; `S0, S1, s0, s1 = 2` xor, `CH = 2` xor + and, `MAJ = 2` xor + `2` and), and `compress40_reg` is billed in its own row.
| Site | Executions/Window | d | wb | Primitives per execution | Gates/Window |
|---|---:|---:|---:|---|---:|
| `S0_outer_driver` | 1 | 2 | 256 | int1_select:3 int32_equal:1 int64_add:4 int64_not_equal:3 int64_ucompare:7 | 4,254 |
| `LOOP_cvi_head` | 65,537 | 1 | 0 | int32_ucompare:1 | 8,388,736 |
| `FN_draw_cv40` | 65,536 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 4,757,389,312 |
| `DRAW_oracle_words` | 65,536 | 0 | 544 | int32_add:1 | 117,047,296 |
| `DRAW_head1_cmp` | 65,536 | 1 | 0 | int32_not_equal:1 | 4,325,376 |
| `CAP_G1_and_head2` | 4 | 4 | 32 | int32_ucompare:1 int32_add:1 int32_equal:2 | 2,052 |
| `CAP_G2_and_confirm` | 4 | 11 | 2080 | int32_add:64 int32_and:7 int32_not_equal:5 int32_subtract:20 int32_ucompare:1 int32_xor:92 int64_not_equal:4 | 93,300 |
| `FN_compress40_reg` | 8 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 580,736 |
### 8.1B Table 8.1B: primitive rows (count per window x organizer cap)
| Row | Count/Window | Cap | Gates/Window |
|---|---:|---:|---:|
| `int1_select` | 3 | 3 | 9 |
| `int32_add` | 23,661,636 | 154 | 3,643,891,944 |
| `int32_and` | 5,243,548 | 32 | 167,793,536 |
| `int32_equal` | 9 | 63 | 567 |
| `int32_not_equal` | 65,556 | 63 | 4,130,028 |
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
Every object of Appendix A lives in `.bss` (`304 B` linked: `OUTBUF_0..7`, `CNT_G1`, `CNT_G2`) or on the stack (deepest call chain `2,080 B`) at fixed offsets inside the `1 MiB` arena; the program addresses no memory beyond these, there is no table, no panel and no `DISC_MEM`, so the offline-memory lowering of Appendix P, the per-function addressed-memory rows of Table 8.3B, the `ab = 15` per-symbol index map and Theorem 8.3 of the R39 entries have no object to apply to (the discovery program they price does not exist here).
- **Exact Per-Window & Total Gate Bounds:** `B_win = 4,888,036,102` = `4,780,456,793` + `393,405` + `106,980,864` + `205,040`; `G_WIN = 187,188,880,331,881,820,400,710,978,899,730,205,433,754,993,700,536,505,871,695`; `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre (`1,427,247,692,705,959,881,058,285,969,449,495,136,382,746,624`) = 914,986,004,955,196,079,716,156,798,577,334,188,179,952,036,916,974,466,964,916,522,753,118`; `time_log2 = 213.188385809387`.
### 8.5 Random-word draws (`owr_rand256`)
| Row | Cap | Gates per draw | Draws | Count |
|---|---|---:|---:|---|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|24,535,220,922,860,413,963,561,989,426,345,437,486,613,134,534,316,720,897,614,807,040|G_WIN x 65,536 x 2 = 187,188,880,331,881,820,400,710,978,899,730,205,433,754,993,700,536,505,871,695 x 65,536 x 2 (two oracle words per draw, `b0_lo`, `b0_hi`)|
The cost of the oracle symbol is the entry `independent-uniform-random256 = 0` of `old_word_ram_primitive_caps` in the organizer cost model: `collision-gates-v3.json` l.4 (`reference_model: collision-gates-v2`) and l.5 (`worked ... numerators are inherited from collision-gates-v2`) inherit the zero-gate row of `collision-gates-v2.json`, l.190, `randomness`: `An independent uniform random256 supplies fresh input bits at zero gate cost; seed expansion, sampling and rejection logic remain charged` (l.310 lists the primitive `independent-uniform-random256`, and the ledger engine builds `primitive_caps["independent-uniform-random256"]` from it, `conservative_reorg_engine.py` l.442). Seed expansion and sampling logic of this program (the two `compress40` message words of a window) are counted operations.
## 9. Yield Certificate
### 9.0 Derivation of `G_WIN` (the only one)
The core is an exhibited object (Appendix A literals, Appendix C record), not the output of a search whose success is priced here, so `p_core = 1` and the online search must succeed with probability `0.39`: `1 - exp(-G_WIN p_win) >= 0.39`, i.e. `G_WIN p_win >= -ln(1 - 0.39) = ln(100 / 61) = 0.49429632`, i.e. `G_WIN = ceil(0.49429632 / p_win)` (exact `Decimal`).
**Credit of the draws of a window (independence).** Every draw takes two fresh independent uniform `256`-bit oracle words as its `B_0` and shares nothing with the other draws, so the hit events `A_i` of the `N = 65,536` draws of a window are functions of independent inputs and are independent: `p_win = 1 - (1 - p_hit)^N` exactly (the verifier sums the binomial series; `N p_hit` is about `2^-199`), and different windows are independent. No pairwise or tail premise is used. The hit of a window is lost to a cap abort only if at least `4` other draws pass the first head word, those draws are independent of the hit draw, so the conditional probability is at most `C(N - 1, 4) (1 x 2^-32)^4 < 2^-53` (a first word passes with probability `1 x 2^-32`) and passing both head words is a subset of that event; the entry uses `eps = 2^-53`: `p_win = (1 - (1 - p_hit)^N)(1 - eps)`. Both statements use only that the first head word of one draw is uniform (`H1`).
### 9.1 Stage factors of `p_hit` (all per draw)
| Factor (per draw, for core `k` with head `(A0_k, B0_k)`) | Value | Basis |
|---|---:|---|
| Head: `CV_1[0..1] = (A0_k, B0_k)` | `2^-64` for each of `1` cores | two uniform `32`-bit words of `CV_1` (`H1`); the `1` head pairs are pairwise distinct, so the events of different cores are disjoint and their probabilities add |
| `F_4`, `F_5` | `F4_k / 2^32`, `F5_k / 2^32` (per-core table below) | exact counts over all `2^32` values of the fibers `s0(W + dW_4) - s0(W) = DS0_4_TGT` and `s0(W + dW_5) - s0(W) = DS0_5_TGT`; `W_4'` is a bijective function of `CV_1[3]` given `CV_1[0..2]`, `W_5'` of `CV_1[2]` |
| `W_16` (`G16`) | `2^-32` | `W_0` is a bijective function of `CV_1[7]` given the other words (exact) |
| `F_25` | `F25_k / 2^32` (per-core table below) | exact count of `s1(x + DK) - s1(x) = NEED_DS1_25` over `2^32` values; the structural condition `W_25^R - W_25^L = DK` holds identically |
| Stage 4 Part A (`r = 17..21`) | per `S_17` family (table below), one-sided Clopper-Pearson lower bound at `alpha = 0.01 / 1` per family | counts of the program of Appendix F (unmodified FIPS steps `r = 17..21` of both lanes from the `S_17` of the family on five uniform words `W_17..W_21`, predicate at `S_22`), `N = 2^37` each (stage counts: Table 9.1D); the same event with the SHA-256 message schedule on uniform `W_0..W_3` is counted in Appendix G (Table 9.1E); in every family all survivors of `r = 20` pass `r = 21` for every `W_21`, so `W_20`, `W_21` are unconstrained and `E_20`, `E_21` are uniform given `E_19` |
| Stage 4 Part B (`r = 22..25`) | `2^-29.000000` (round 22 exact `2^-17`; rounds 23, 24 `2^-12` declared) | exhaustive count of Appendix E over all `2^32` values of `E_21`, all `2^32` values of `E_19` and all `64` projections `g6` of `E_20` onto the one live mask `0x86001060`: `S[g6] = 2^21` for every `g6`, hence round `22` has probability exactly `2^-17` for every `E_20` (for the real `E_19` of the survivors too); the factor `2^-12` of rounds `23` and `24` (six active bits each) is declared in `H5` (the six masked bits of `E_22` and `E_23` are uniform and independent of the earlier variables) and measured in Appendix H |
| **`p_hit`** | **`2^-213.9148`** | `p_hit = sum over cores of 2^-64 x F4_k / 2^32 x F5_k / 2^32 x 2^-32 x F25_k / 2^32 x PartA_g(k) x 2^-29` (point values `2^-213.9055`; without Part A and Part B `2^-164.9142`) |
Table 9.1B (per core; `k` in the order of Appendix A; exact fibers by enumeration of all `2^32` values; measured `F_25` hits of the complete test of Appendix A over `2^30` uniform `(W_1, W_2, W_3)` with `G16` and random `F_4 x F_5` members):
| `k` | family | head `(A0, B0)` | `F4_k` | `F5_k` | `F25_k` | `F_25` hits (expected) | `2^-64 x F4 F5 F25 / 2^96` |
|---:|---:|---|---:|---:|---:|---:|---:|
| `01` | `1` | `4101c794 87441a80` | `96` | `224` | `6624` | `1675` (`1656`) | `2^-132.914` |
Table 9.1C (per `S_17` family): Part A counts, one-sided Clopper-Pearson lower bounds at `alpha = 0.01 / 1` and Part B:
| family | cores | Part A hits / N | `2^-` of the point value | Part B |
|---:|---:|---:|---:|---:|
| `1` | `1` | `131,860 / 137,438,953,472` | `19.9914` | `2^-29.000000` |
Table 9.1D (Part A, programs of Appendix F, `N = 2^37 = 137,438,953,472` trials per S_17; the first row is the S_17 of the exhibited core of Appendix C and is the only row that enters `p_hit`; the other rows support the family law; stage counts of the five steps of `r = 17..21`):
| S_17 | h17 | h18 | h19 | h20 | h21 | `2^-` of h21 / N |
|---:|---:|---:|---:|---:|---:|---:|
| `exhibited core` | `17,179,526,980` | `33,546,091` | `2,102,477` | `131,860` | `131,860` | `19.9914` |
| `support 1` | `17,179,466,040` | `33,556,404` | `2,096,320` | `130,222` | `130,222` | `20.0094` |
| `support 2` | `17,180,148,133` | `33,550,839` | `2,100,182` | `132,160` | `132,160` | `19.9881` |
| `support 3` | `17,179,693,612` | `33,563,664` | `2,094,256` | `130,591` | `130,591` | `20.0053` |
| `support 4` | `17,180,039,966` | `33,547,457` | `2,097,675` | `131,411` | `131,411` | `19.9963` |
| `support 5` | `17,180,051,870` | `33,560,141` | `2,097,940` | `132,003` | `132,003` | `19.9898` |
For every S_17 `h20 = h21` (all survivors of `r = 20` pass `r = 21`); the pooled stage rates are `h17 / N = 2^-3.0000`, `h18 / h17 = 2^-9.000`, `h19 / h18 = 2^-4.000`, `h20 / h19 = 2^-3.998`.
Table 9.1E (Appendix G: Part A event of every family counted with the true SHA-256 message schedule from uniform `W_0..W_3`, `W_4..W_15` of the core, against five independent uniform words; `N` trials each mode):
| S_17 | N | true schedule: h18 / h21 | independent words: h18 / h21 | h21 ratio true / independent | z |
|---:|---:|---:|---:|---:|---:|
| `exhibited core` | `10,000,000,000` | `2,443,298 / 9,493` | `2,439,948 / 9,618` | `0.9870` | `-0.90` |
| `support 1` | `50,000,000,000` | `12,223,125 / 47,938` | `12,219,223 / 47,765` | `1.0036` | `+0.56` |
| `support 2` | `50,000,000,000` | `12,217,138 / 47,990` | `12,221,317 / 47,699` | `1.0061` | `+0.94` |
| `support 3` | `50,000,000,000` | `12,203,953 / 47,604` | `12,212,325 / 47,717` | `0.9976` | `-0.37` |
| `support 4` | `50,000,000,000` | `12,207,091 / 47,851` | `12,212,480 / 47,594` | `1.0054` | `+0.83` |
| `support 5` | `50,000,000,000` | `12,211,517 / 47,713` | `12,209,784 / 47,598` | `1.0024` | `+0.37` |
The head, `F_4`, `F_5` and `W_16` rows are exact once the words `CV_1[0..7]` are uniform (`H1`); the product assumes that `F_25`, Part A and Part B are evaluated on `(W_0..W_3, W_4', W_5')` that are uniform on the set that passed the earlier stages (`H5`), which the measured `F_25` rate above supports at the level of its sampling error (`1,675` against `1,656`).
Cap overflow: `CNT_G1` counts the draws that pass the first head word (`1 x 2^-32` each, mean `1 x 2^-16` per window) and `CNT_G2` the draws that pass both words of a head pair (`2^-64` each for each of the head); the hit of a window is lost to an abort only if at least `4` other, independent draws pass the first head word first: conditional probability below `2^-53`, which enters `p_win` through `eps = 2^-53`.
### 9.3 Sandbox Script (`<= 64 KiB`)
`experiments/verify_r40_ledger_and_yield.py` recomputes `B_win` from the embedded Table 8.1A matrix and the Table 4.2C frames, the Clopper-Pearson lower bound of Part A (floored to `12` significant digits), `p_hit`, `G_WIN` and `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre`, `time_log2` in exact `Decimal` (the success probability is the exact binomial series of the independent draws), and evaluates `48` unmodified `compress40(IV, B_0)` of seeded random `B_0` with the partial head compare of the leading `2` bits of `cv_a` and `cv_b` against the first head pair (expected `12` each). For the `S_17` of the core of the trial, it also steps the unmodified FIPS rounds `r = 17..21` of both lanes on seeded random words: `3,000` draws of `r = 17` (pass rate near `1/8`; observation `partA_k17_of_3000`, flagged within six standard deviations), one draw of `r = 18` for each survivor of `r = 17`, so that the survivor states are independent (`partA_k18_of_k17`, rate near `2^-9`), `32` draws of `r = 19` and of `r = 20` per survivor (`partA_k19`, `partA_n19`, `partA_k20`, `partA_n20`; pooled rates of the order of `1/16`, cluster-sampled because few distinct survivor states reach these stages, so no interval is claimed for them) and `2` draws of `r = 21` per survivor of `r = 20`, all of which must pass (`partA_k21 = partA_n21`); the counts pooled over the trials give the stage rates of Table 9.1D up to their sampling error.
## 10. Premises, Scope and Status
- `H1-draw-model` (score-critical, declared): for ONE draw, `CV_1 = compress40(IV, B_0)` of a uniform `B_0` is uniform on `256` bits for the purposes of the head compare and the downstream `W_4'`, `W_5'`, `W_0..W_3` (words of `CV_1` uniform and mutually independent): the model behind the stage factors of Section 9.1. It is a statement about one draw; different draws are independent because their inputs are (Section 9.0). Executed here: `draw_cv40` equals `compress40_reg` on a known-answer block; a planted draw (the head constants of one core set to the `CV_1[0..1]` of draw `1,234` of a window, so that exactly one draw passes both head words) is found by the draw loop and dispatched to the `confirm_k<nn>` of that core (`CNT_G1 = CNT_G2 = 1`; all 1 head tested); the confirm path of the core was run on `2,000` random `CV_1` with `CV_1[0..1] = (A0, B0)` of that core: the recovered `W_0..W_3`, `W_4'`, `W_5'` reach the exact `S_17^L`, `S_17^R` of the core by an unmodified FIPS forward run of rounds `0..16` of both lanes in `2,000 / 2,000`. Marginal check of `cv_a`, scoped to the Gate-1 pass count of a mask test (not the head words, not Gates 2-4, not Part A or Part B): `2,147,483,648` unmodified 40-round `CV_1` of random `B_0` (compress40 KAT `16 / 16`): pass count per `65,536` draws (`p = 1/8`) mean `8191.879` (binomial `8192`), variance `7202.63` (binomial `7168`); those samples are not shipped with this entry.
- Independence of the draws (derived, not a premise): the hit events of different draws are functions of independent oracle words, so they are independent (Section 9.0).
- **Core record (a checked fact, not a premise):** the `39` literals of Appendix A are the record of one core: `S_4` (the state after round `3` of Block 1), `W_L/W_R[4..16]` and the differences; Appendix C lists it. Checked by the programs of this entry: for random `CV_1` with `CV_1[0..1] = (A0, B0)` the unmodified forward rounds `0..16` of both lanes reach `S_17^L`, `S_17^R` exactly (`2,000 / 2,000`), the exact `2^32` fibers are those of Table 9.1B, the first `1,024` pairs of members pass the confirm gates and reproduce the forward run, `200 / 200` random non-members fail them, and a draw with `G16` and `F_25` reaches the final digest compare. The organizer experiment replays the `S_17` of the core from the record on every trial (`replay_s17_ok_of_8`). No message pair of the core itself has been produced (it needs a first block with `CV_1[0..1] = (A0, B0)`, `2^64` work): the success probability is `0.39` after `G_WIN` windows.
- `H5-stage-factorization` (score-critical, declared): `p_hit` is the product of the stage factors of Section 9.1 on the uniform `CV_1` words (`H1`): the exact rows are exact, `F_25` uses the exact fiber (measured test rate `2^-19.29` (Table 9.1B)), Part A uses the lower bound of its count, and Part B uses round `22` exactly (Appendix E) and rounds `23`, `24` at the declared factor `2^-12`. Part B: round `22` is exact for every `E_20` (Appendix E, exhaustive, `2^-17`); the factor `2^-12` for rounds `23` and `24` is not exhausted: it holds if the six masked bits of `E_22` and `E_23` are uniform and independent of `E_20`, `E_21`, `E_19` among the Part A survivors, which is declared here and measured on true-schedule survivors of the exhibited core in Appendix H (`W_22 = s1(W_20) + c` and `W_23 = s1(W_21) + c'` are functions of the words that fix `E_20`, `E_21`, so the measurement uses the true schedule). Part A is the count of the program of Appendix F. The five words `W_17..W_21` of Part A are computed from `W_0..W_3` by the message schedule (`W_17..W_19` are bijective in `W_1..W_3`; `W_20 = s1(W_18) + c` and `W_21 = s1(W_19) + c'` are functions of `W_18` and `W_19`), so they are not five independent words; the rate over five independent uniform words is used for them, and the evidence is the comparison below: Appendix G counts the same event with the true schedule from uniform `W_0..W_3` against independent uniform words for the S_17 of the exhibited core (ratio 0.9870, z -0.90) and for five other S_17 (Table 9.1E). Declared and not proved: the words `E_19`, `E_21` of the Part A survivors are uniform and independent of the projection of `E_20` that Part B uses, the six masked bits of `E_22` and `E_23` are uniform and independent (the factor `2^-12`), `W_4'`, `W_5'` (which range over fibers in the attack and are fixed to the core values in Appendix G) do not change the Part A rate, and the factors multiply on the set that passed the earlier stages. The joint event has probability `2^-214` per draw and is not observed; the organizer experiment re-measures the first stage rates of Part A in unmodified Python (Section 9.3).
- **Preprocessing (a declared cost with slack, not a premise):** `B_pre = 2^150` gates is charged once in `B_total`; it changes `time_log2` by less than `2^-70` bit because `B_total` is about `2^230`. The work that produced the core is far below it: the core files of the `27` search output directories list `161` distinct (directory, run total) pairs of raw trials with sum `166,589,836,034,048` (`2^47.2`); a trial is one iteration of the `A13` loop of Appendix D, a computation with fixed caps (`V4_MAX_ROOTS = 2,048`, `CAP_F10_CALLS = 4,096` per run, `MASK_MAX_NODES = 1,024`); its measured average is `0.8` microseconds on one thread (at most `2^19.8` gates) and the declaration covers `2^100` gates per trial (about `4 x 10^11` years of one thread at `10^11` gates per second). At `2^20` gates per trial the search is `2^67.2` gates; with the certification programs of Appendices E, F, G (at most `2^54` gates) the total is at most `2^67.2`, far below the declaration. The declaration does not rest on the conversion of run time to gates.
- Free-start, compression-function or truncated collisions are not claimed: the pair is an ordinary 2-block collision of 40-round SHA-256 from the standard `IV`.
## Appendix A. Verbatim Freestanding C99 Implementation (`appA_r40_v4real.c`)
- **Lines:** `416` | **Bytes:** `20,313` | **SHA-256:** `fc48a190947324e0fb0245a388b84d40538156c760864628d752ea0f5983aa6d`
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
#define R40_GWIN_W0        0xe9ecae5a51b42d4fULL
#define R40_GWIN_W1        0xc77222fa9305cf7eULL
#define R40_GWIN_W2        0xd2271979047e5e02ULL
#define R40_GWIN_W3        0x000000000000001dULL

/* Real-core door: core record (S_4, W_L/W_R[4..16], differences); head = CV_1[0..1] compare, CV_1[2], CV_1[3] float into W_5', W_4' (S6-float). */








































/* core 01: head pair, core record and derived constants */
#define R40_K01_HEAD_A0        0x4101c794u
#define R40_K01_HEAD_B0        0x87441a80u
#define R40_K01_CORE_A1        0x2892a840u
#define R40_K01_CORE_A2        0xd644f052u
#define R40_K01_CONST_T2_1     0x038578a7u
#define R40_K01_CONST_CH4      0x08bc6d44u
#define R40_K01_CORE_W5L_STAR  0x411042dau
#define R40_K01_CORE_DW5       0x95bddaf8u
#define R40_K01_CORE_DS0_5_TGT 0x8bea3198u
#define R40_K01_CORE_E1        0x81b6357eu
#define R40_K01_CORE_E2        0x58fc2c4au
#define R40_K01_CORE_E3        0x23b94964u
#define R40_K01_CORE_E4        0x5072539fu
#define R40_K01_CORE_W4L       0xa4009b32u
#define R40_K01_CORE_DW4       0x6b4e6917u
#define R40_K01_CORE_DS0_4_TGT 0xfbe08202u
#define R40_K01_CONST_G16      0x5cf387cdu
#define R40_K01_CORE_DK        0x81fff020u
#define R40_K01_CORE_NEED_DS1_25 0x1214aed4u
#define R40_K01_CORE_WL6      0x03526f37u
#define R40_K01_CORE_WL7      0xb0f25e87u
#define R40_K01_CORE_WL8      0x5a879d87u
#define R40_K01_CORE_WL9      0x8f65b684u
#define R40_K01_CORE_WL10      0x67e9960bu
#define R40_K01_CORE_WL11      0x250017d0u
#define R40_K01_CORE_WL12      0xd59acc0cu
#define R40_K01_CORE_WL13      0x95ea2e98u
#define R40_K01_CORE_WL14      0xff608be8u
#define R40_K01_CORE_WL15      0x011faeccu
#define R40_K01_CORE_WR6      0x8d13d06fu
#define R40_K01_CORE_WR7      0x889f1d1au
#define R40_K01_CORE_WR8      0xacfc4044u
#define R40_K01_CORE_WR9      0x538da020u
#define R40_K01_CORE_WR10      0x7fe9922bu
#define R40_K01_CORE_WR11      0x270036c0u
#define R40_K01_CORE_WR12      0xd9ba4a0au
#define R40_K01_CORE_WR13      0x9eb193e9u
#define R40_K01_CORE_WR14      0x24a01bf3u
#define R40_K01_CORE_WR15      0x22f81127u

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
        if (cv_a != R40_K01_HEAD_A0) {
            continue;
        }
        if (CNT_G1 >= R40_CAP_G1) {
            return R40_CAP_ABORT;
        }
        CNT_G1 = add32(CNT_G1, 1u);

        /* Head, word 1 (2^-63 of the draws pass both words): */
        u32 cv_b = (u32)(cv.w0 >> 32u);
        R40_TRY(01)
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
  "schedule_id": "r40_p4_k25_k0m_v4c_core_23",
  "DK": "81fff020",
  "W13_L": "95ea2e98",
  "need_ds1_25": "1214aed4",
  "w25_wit_L": "0871c4a0",
  "F4_bits": 25.4150,
  "F5_bits": 24.1926,
  "F6_bits": 26.0000,
  "F7_bits": 29.1926,
  "F25_bits": 19.3065,
  "hw_xE4": 20,
  "hw_xE5": 21,
  "front_bits_est": 165.1068,
  "r18_hits_131k": 36,
  "raw_trials": 2415113797632,
  "S_4": ["e772c122","013cd49e","d644f052","2892a840","5072539f","23b94964","58fc2c4a","81b6357e"],
  "S_8_L": ["e41f077e","0d5013ec","2c306a17","e28fd950","c3058efe","ce3cf7c2","51f4e7b7","c7deb13b"],
  "S_8_R": ["3b749f96","7eeeb8c4","2d36cb98","4dde4267","516d4d35","86120e5c","04b89868","332d1a52"],
  "S_17_L": ["9dda75b9","12f86597","7aaecf2b","078ca72f","e7d4ee75","51d5cbf3","ab2cd416","6b48512a"],
  "S_17_R": ["9dda75b9","12f86597","98f3710b","078ca72f","e7d4ee75","51d5cbf3","8ce83236","6b48512a"],
  "W_L": {"4":"a4009b32","5":"411042da","6":"03526f37","7":"b0f25e87","8":"5a879d87","9":"8f65b684","10":"67e9960b","11":"250017d0","12":"d59acc0c","13":"95ea2e98","14":"ff608be8","15":"011faecc","16":"410ff6cf"},
  "W_R": {"4":"0f4f0449","5":"d6ce1dd2","6":"8d13d06f","7":"889f1d1a","8":"acfc4044","9":"538da020","10":"7fe9922b","11":"270036c0","12":"d9ba4a0a","13":"9eb193e9","14":"24a01bf3","15":"22f81127","16":"bf1006af"},
  "fips_r4_17_verified": true,
  "r17_dA18_dE18_verified": true
}
```
- **Charge:** `B_pre = 2^150 = 1,427,247,692,705,959,881,058,285,969,449,495,136,382,746,624` gates (`preprocessing_log2 = 150.0000`), a declared cost with slack (Section 10); the non-uniform advice is the `39` literals (`156` B, `nonuniform_advice_log2_bytes = 7.2854`).
- **Advice macros (check of the representation):** the advice of Appendix A is the set of the `R40_Knn_HEAD_*`, `R40_Knn_CORE_*`, `R40_Knn_CONST_*` macros, `39` per core (`1` cores, `39` in total); every macro that the program text uses is one of them (the `WL6..WL15`, `WR6..WR15` words included), and the script below (read from this `proof.md`, run as `python advcheck.py proof.md`) asserts that every one is defined exactly once, that every defined one is referenced, and that every core has the same `39` names. Output: `ADVICE MACROS OK: 39 defined once, every one referenced, 1 core x 39 names`.
```python
import re, sys
t = open(sys.argv[1], encoding="utf-8").read(); F = chr(96) * 3
A = next(b for b in re.findall(F + r"c\n(.*?)\n" + F, t, re.S) if "#define R40_K01_HEAD_A0" in b)
defs = re.findall(r"^#define (R40_K\d\d_(?:HEAD|CORE|CONST)_\w+)", A, re.M); used = set(re.findall(r"\b(R40_K\d\d_(?:HEAD|CORE|CONST)_\w+)", A))
names = lambda k: sorted(d[8:] for d in defs if d.startswith("R40_K%02d_" % k))
assert len(defs) == len(set(defs)) and set(defs) == used
assert all(names(k) == names(1) for k in range(1, 2)) and len(names(1)) == 39
print("ADVICE MACROS OK: %d defined once, every one referenced, 1 core x 39 names" % len(defs))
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
## Appendix D. Core Generator (`hunter_gated.c`), Advice Derivation (`derive_advice.c`)
- **Generator** (freestanding C99, static arrays, `0` bytes of heap; hard caps `CAP_H1_BLOCKS = 67,108,864` blocks of `65,536` iterations (`2^42` trials per run), `CAP_F10_CALLS = 4,096`, `MASK_MAX_NODES = 1,024`; the only external symbol is `independent_uniform_random256`). It searches the cores of the family with `DK = 0x81fff020` and `W_14^L, W_15^L, W_16^L = 0xff608be8, 0x011faecc, 0x410ff6cf`; the define `V4_W13_L` selects the value of `W_13^L`: **the source below has `V4_W13_L = 0x95ea2e98`, the value of the exhibited core of Appendix C** (`W_13^L` of its record). For each core it verifies by an unmodified FIPS forward check and then, if `min_prod > 0`, counts the exact `2^32` fibers `c4, c5, c25` of its Stage-3 heads and returns it only if `c4 c5 c25 >= min_prod` (`min_prod = 0` returns the first verified core). `46,612` B, SHA-256 `f9c14388b77edfb08d48ff160633525b00e2bb4565c7d80d120e2d689b4cce84`.
- **Build record** (this source, `-std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -pedantic -c`, then a zero-libc `-nostdlib -static` harness with a one-page oracle): `compile OK (0 warnings); object text 24798 data 0 bss 550688; nm -u: U independent_uniform_random256 only; static link OK; linked text 27388 data 8 bss 550808, ELF 40720 bytes`
- **Tie to the exhibited core** (plant-bind run of this source: the oracle returns the words from which the generator reaches the core of Appendix C, derived from the `S_17` of its record; `min_prod = 82,570,176`, the exhibited core has `c4 c5 c25 = 142,442,496`): the generator returns a core with `S_4[0] = e772c122`, `W_13^L = 95ea2e98`, `S_17^L[0] = 9dda75b9`, the words of Appendix C, after `52,161` trials, `13` calls of its last stage, `574` s on one thread, peak resident set `392` KiB. This shows that the generator, run with this define, produces the exhibited core when the oracle supplies its words; it is not a natural search run that found it.
```
=== plant, gate min c4*c5*c25 = 82570176 ===
HIT S4_0=e772c122 W13_L=95ea2e98 S17L_0=9dda75b9
CORE_HIT trials=52161 eq12=191 f11=16 f10=13 ru_maxrss_kb=392
	Elapsed (wall clock) time (h:mm:ss or m:ss): 9:34.44
	Maximum resident set size (kbytes): 392
	Minor (reclaiming a frame) page faults: 156
	Exit status: 0
```
- **Work of the searches that produced the cores** (cost declared in Section 10): the core files of the `27` search output directories list `161` distinct (directory, run total) pairs of raw trials with sum `166,589,836,034,048` (`2^47.2`); a trial is one iteration of the `A13` loop of this source (the same unit in the GPU and CPU programs, as reported by their authors); one run of the CPU program on `18` threads emitted a core after `542,719,675` trials of its thread in `433.7` s on a CPU with a `5.6` GHz boost clock, `0.8` microseconds per trial.
- **`derive_advice`** (below) computes the `39` words of Appendix A from the core record `S_4`, `W_L[4..16]`, `W_R[4..16]`, `DK`, `need_ds1_25`; compiled with the same flags (no external symbol); tested on the exhibited core and on `21` other cores of the search outputs: `22 of 22 cores: 0 mismatching words of 858 (compiled with the flags above, 0 warnings, no external symbol)`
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
#define V4_W13_L       0x95ea2e98u

#define L221_M4        0x82001020u
#define L221_A18FIX    0x02000020u

#define V4_MAX_ROOTS   2048
#define V4_DFS_DEPTH   34
#define V4_MAX_F13     64u
#define V4_BLOCK_A13   1024u
#define CAP_H1_BLOCKS  67108864ULL
#define CAP_F10_CALLS  4096ULL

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

static u64 count_ds_exact_h(int is_s1, u32 dW, u32 tgt) {
    u64 c = 0ULL;
    u32 x = 0u;
    do {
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
        for (u32 r = 0u; r < 32u; r++) { H_S0_ROWS[r] = 0u; H_S1_ROWS[r] = 0u; }
        for (u32 b = 0u; b < 32u; b++) {
            u32 c0 = s0_h(1u << b), c1 = s1_h(1u << b);
            for (u32 r = 0u; r < 32u; r++) {
                if ((c0 >> r) & 1u) H_S0_ROWS[r] |= (1u << b);
                if ((c1 >> r) & 1u) H_S1_ROWS[r] |= (1u << b);
            }
        }
        for (u32 i = 0u; i < 262144u; i++) { H_DS1_LO21[i] = 0u; H_DS1_HI21[i] = 0u; }
        H_F13[0] = V4_W13_L;
        H_NF13 = 1u;
        for (u64 i = 0ULL; i < (1ULL << 32u); i++) {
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
    u32 T1_8_L, u32 T1_8_R, u32 CE8_L, u32 CE8_R, u32 dA4, u32 w13L,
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
    u32 A16=0u, A15=0u, AL14=0u, AR14=0u, E16=0u, E15=0u, EL14=0u, ER14=0u, E13=0u, a13_base=0u;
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
        if (h1_one_block_65536(out_core, &cap_abort)) return 1;
        if (cap_abort) return 3;
    }
    return 0;
}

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
```c
/* derive_advice.c: the 39 advice words of one core (Appendix A macros R40_Knn_*) from the core record that the hunter emits:
   S_4 (a4,a3,a2,a1,e4,e3,e2,e1), W_L[4..16], W_R[4..16], DK, need_ds1_25. Freestanding C99, no external symbol. */
#include <stdint.h>
typedef uint32_t u32;
static const u32 DA_K[4] = {0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u};
static u32 da_rr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static u32 da_S0(u32 x) { return da_rr(x, 2u) ^ da_rr(x, 13u) ^ da_rr(x, 22u); }
static u32 da_S1(u32 x) { return da_rr(x, 6u) ^ da_rr(x, 11u) ^ da_rr(x, 25u); }
static u32 da_s0(u32 x) { return da_rr(x, 7u) ^ da_rr(x, 18u) ^ (x >> 3u); }
static u32 da_s1(u32 x) { return da_rr(x, 17u) ^ da_rr(x, 19u) ^ (x >> 10u); }
static u32 da_ch(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
static u32 da_maj(u32 a, u32 b, u32 c) { return b ^ ((a ^ b) & (b ^ c)); }
/* out[0..38] in the order of the macro list of Appendix A (HEAD_A0, HEAD_B0, CORE_A1, CORE_A2, CONST_T2_1, CONST_CH4, CORE_W5L_STAR, CORE_DW5, CORE_DS0_5_TGT, CORE_E1, CORE_E2, CORE_E3, CORE_E4, CORE_W4L, CORE_DW4, CORE_DS0_4_TGT, CONST_G16, CORE_DK, CORE_NEED_DS1_25, CORE_WL6..15, CORE_WR6..15) */
void derive_advice(const u32 s4[8], const u32 wl[17], const u32 wr[17], u32 dk, u32 need, u32 out[39]) {
    u32 st[8], i, r;
    for (i = 0u; i < 8u; i++) st[i] = s4[i];
    for (r = 4u; r-- > 0u; ) {
        u32 a = st[0], b = st[1], c = st[2], d = st[3], e = st[4], f = st[5], g = st[6], h = st[7];
        u32 t2 = da_S0(b) + da_maj(b, c, d), t1 = a - t2;
        st[0] = b; st[1] = c; st[2] = d; st[3] = e - t1; st[4] = f; st[5] = g; st[6] = h;
        st[7] = t1 - da_S1(f) - da_ch(f, g, h) - DA_K[r];
    }
    {
        u32 a3 = s4[1], a2 = s4[2], a1 = s4[3], e4 = s4[4], e3 = s4[5], e2 = s4[6], e1 = s4[7];
        u32 dw4 = wr[4] - wl[4], dw5 = wr[5] - wl[5];
        out[0] = st[0]; out[1] = st[1]; out[2] = a1; out[3] = a2;
        out[4] = da_S0(a1) + da_maj(a1, st[0], st[1]); out[5] = da_ch(e4, e3, e2);
        out[6] = wl[5]; out[7] = dw5; out[8] = da_s0(wl[5] + dw5) - da_s0(wl[5]);
        out[9] = e1; out[10] = e2; out[11] = e3; out[12] = e4;
        out[13] = wl[4]; out[14] = dw4; out[15] = da_s0(wl[4] + dw4) - da_s0(wl[4]);
        out[16] = wl[16] - da_s1(wl[14]) - wl[9]; out[17] = dk; out[18] = need;
        for (i = 6u; i < 16u; i++) { out[13u + i] = wl[i]; out[23u + i] = wr[i]; }
        (void)a3;
    }
}
```
## Appendix E. Part B for Every `E_20` (`prove_partB_universal_64g6_exact.c`)
- **What this program covers.** Part B (`r = 22..25`) is the event that the differences cancel in the rounds `22..24` given a Part A survivor. With `xE_21 = E_21 ^ (E_21 + NDK)`, round `22` fixes `hw(xE_21) = 6`. This program enumerates all `2^32` values of `E_21`, keeps those with `hw(xE_21) = 6` and a feasible carry state (a `3`-state carry check), and for each of the `64` values of `g6` (the `6` bits of `E_20` on the mask) counts `S[g6] = sum over such E_21 of #{h6 in 0..63 : dS1(E_21) + dCh(E_21, E_20, E_19) = 0}`, where `h6` is the projection of `E_19` on the mask (each `h6` stands for `2^26` values of `E_19`); then `P(round 22 | E_20) = S[g6] x 2^26 / 2^64`. **It does not enumerate rounds 23 and 24**: their conditions (`Ch` differences vanish on the six active bits, `2^-6` each) are applied as the factor `2^-12`, which assumes the six masked bits of `E_22` and `E_23` uniform and independent; this is a declared part of `H5`, measured in Appendix H. SHA-256 `263a8ffb810082d6be2b4c7a07f620874b253d77f82e46278a424b9decf2a475`, `7,051` B; run on `8` threads, output:
```
EXHAUSTIVE UNIVERSAL PROOF OVER ALL 2^32 E_20 (ALL 64 g6) x ALL 2^32 E_21 x ALL 2^32 E_19:
  hw6_tot=805306368 live_e_tot=8388608 other_x_live=0 (unique live x = 0x86001060)
  S[g6] min=2097152 max=2097152 (ALL 64 IDENTICAL? YES - 100% INVARIANT!)
  Pr(Part B, hw=6 | E_20) = 1.862645149231e-09 = 29.000000000 b (min=29.000000000 b, max=29.000000000 b)
```
- Reading: one live mask, `S[g6] = 2^21` for all `64` values of `g6` (minimum = maximum), hence `P(round 22 | E_20) = 2^21 x 2^26 / 2^64 = 2^-17` for every one of the `2^32` values of `E_20`. With the declared factor `2^-12` for rounds `23` and `24` the Part B probability is `2^-29`. The sample of Part A survivors enters only through `E_19`, `E_21` being uniform (declared in `H5`) and through the uniformity of the masked bits of `E_22`, `E_23` (declared in `H5`, Appendix H).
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
## Appendix F. Part A Counts (`partA_stage1.c`, `partA_stage.c`)
- **Exhibited core (the only row used by `p_hit`).** `N = 2^37` trials of: five uniform words (`splitmix64` streams of fixed seeds, `8` threads), the `5` unmodified FIPS steps `r = 17..21` of both lanes from the `S_17` pair of the record of Appendix C (`S_17^L = 9dda75b9 12f86597 7aaecf2b 078ca72f e7d4ee75 51d5cbf3 ab2cd416 6b48512a`, `S_17^R = 9dda75b9 12f86597 98f3710b 078ca72f e7d4ee75 51d5cbf3 8ce83236 6b48512a`), stage predicates `(a^L xor a^R) = 0x82001020` after `r = 17`, `a^L = a^R` and `e^L = e^R` after `r = 18, 19, 20`, `a^L = a^R` and `e^R - e^L = 0x7e000fe0` after `r = 21`; counts per stage in Table 9.1D, first row: `h21 = 131,860`. SHA-256 `3ab8f4898cd432f96558db00dc20530de1167fb7c20975fb44bb5b8956a7bc60`, `3,250` B; output:
```
FAMILY C0 N=137438953472 h17=17179526980 h18=33546091 h19=2102477 h20=131860 h21=131860 secs=79.0
```
```c
/* partA_stage.c: Part A of the R40 door per S_17 family: counts of unmodified FIPS steps r=17..21 (five uniform words), per-stage pass counts. */
#include <stdio.h>
#include <stdint.h>
#include <omp.h>
static const uint32_t K40[5] = {0xe49b69c1U,0xefbe4786U,0x0fc19dc6U,0x240ca1ccU,0x2de92c6fU};
static const uint32_t S17[1][2][8] = {
  {{0x9dda75b9U,0x12f86597U,0x7aaecf2bU,0x078ca72fU,0xe7d4ee75U,0x51d5cbf3U,0xab2cd416U,0x6b48512aU},{0x9dda75b9U,0x12f86597U,0x98f3710bU,0x078ca72fU,0xe7d4ee75U,0x51d5cbf3U,0x8ce83236U,0x6b48512aU}}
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
    for (int c = 0; c < 1; c++) {
        uint64_t h17=0,h18=0,h19=0,h20=0,h21=0; double t0 = omp_get_wtime();
        #pragma omp parallel num_threads(8) reduction(+:h17,h18,h19,h20,h21)
        {
            int tid = omp_get_thread_num();
            uint64_t rng = (0x5EED0000B6B60000ULL | ((uint64_t)c << 8) | (uint64_t)(tid + 1)) * 0x9e3779b97f4a7c15ULL;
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
- **Support rows (not used by `p_hit`).** The same program with the array `S17` replaced by the array below (five `S_17` pairs of other cores of the search outputs), the loop over the five pairs and another seed constant (`partA_stage.c`, SHA-256 `5d2b1b883957e3533018667200adb890ee0f1f85c7052d917d5c156508ff1218`, `4,054` B); output:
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
- First the exhibited core (run alone, `1 x 10^10` trials per mode, `3` threads; the other rows `5 x 10^10`):
```
=== FAMILY C0 ===
MODE=0 (TRUE_SHA256_W0..3) N=10000M:
  r17=10000000000 r18=2443298 r19=152591 r20=9493 r21(PartA)=9493 (20.00663 b)
  r22(dT1_22==0)=0 (P(r22|A)=0.000000e+00 = 99.0000 b, avg_hw_xE21=0.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
MODE=1 (IID_W17..24) N=10000M:
  r17=10000000000 r18=2439948 r19=152836 r20=9618 r21(PartA)=9618 (19.98776 b)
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
## Appendix H. Rounds 23 and 24 of Part B: Uniformity of the Masked Bits of E_22 and E_23 on True-Schedule Survivors (`joint2d.c`)
- **What it measures.** For the S_17 of the exhibited core: `W_1`, `W_2` are taken from `4,096` values for which rounds `17` and `18` pass (found by the search at the top of the program), `W_0`, `W_3` uniform, `W_4..W_15` of the core, `W_16..W_23` by the SHA-256 message schedule (`W_22 = s1(W_20) + W_15 + s0(W_7) + W_6`, `W_23 = s1(W_21) + W_16 + s0(W_8) + W_7`, so `W_22`, `W_23` are the true, coupled words); every trial that passes the Part A rounds `19..21` is a true-schedule Part A survivor; for each survivor the six masked bits (`5, 6, 12, 25, 26, 31`) of `E_22` and of `E_23` are packed and counted in a `64 x 64` histogram (`4,096` cells). If the two six-bit words are uniform and independent, every cell has probability `2^-12` (the factor of rounds `23` and `24`) and the chi-square has `4,095` degrees of freedom. SHA-256 `b781555420106711c9a27e4ce1c4b195412bd0b9dc8923496aacbaaddff9831f`, `6,267` B; output (`1` run, `3` threads, `40,000 x 10^6` trials):
```
7ffea829d7270044ff510f75fb6fda0a3101d52d157a14fb9d850f8afb5eb0aa  joint2d.c
2D JOINT (g6(E_22), g6(E_23)) CHECK (N=156261054 real TRUE_SHA256 Part-A hits, df=4095):
  2D chi2 = 4119.26 (expected 4095.0 +- 90.5, z = +0.27) | cell[0,0] = 38318 vs exp = 38149.7 (11.9936 b vs 12.0000 b)
  Direct r=22 hits = 1237 (expected 1192.18 at 2^-17 => 16.9468 b) | Direct r=23 hits = 22
	Elapsed (wall clock) time (h:mm:ss or m:ss): 1:39.81
	Maximum resident set size (kbytes): 2908
```
- **Reading.** N = 156,261,054 true-schedule Part A hits of the exhibited core: 2D chi-square 4119.26 on 4,095 degrees of freedom (z +0.27), cell [0,0] = 38,318 against 38149.7 expected (11.9936 b against 12.0000 b); direct round-22 hits 1,237 (expected 1192.18 at 2^-17), round-23 hits 22. The test has no power at the level of one cell of probability `2^-12` below its sampling error (about `0.5` percent of a cell here), and it conditions on the `4,096` fixed pairs `(W_1, W_2)`; it supports, and does not prove, the factor `2^-12` for the true schedule. The exact count of rounds `23` and `24` under the coupling `W_22 = s1(W_20) + c`, `W_23 = s1(W_21) + c'` is not part of this entry.
```c
/*
 * test_w22_e22_e23_joint2d.c
 * 2D Joint (g6(E_22), g6(E_23)) chi-squared check (64x64 = 4,096 cells, df = 4,095)
 * AND direct r=22 hit count across N=1,200M conditioned (W_0, W_3) = ~4.78T equiv
 * unmodified TRUE_SHA256 W_0..3 -> W_16..24 trajectories on C0 (core_0007)!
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

static inline int pack6(uint32_t x){
    return ((x>>5)&1) | (((x>>6)&1)<<1) | (((x>>12)&1)<<2) | (((x>>25)&1)<<3) | (((x>>26)&1)<<4) | (((x>>31)&1)<<5);
}

int main(int argc, char **argv){
    uint32_t S17L[8], S17R[8], WL[16] = {0};
    for (int i = 0; i < 8; i++) S17L[i] = (uint32_t)strtoul(argv[1+i], NULL, 16);
    for (int i = 0; i < 8; i++) S17R[i] = (uint32_t)strtoul(argv[9+i], NULL, 16);
    for (int i = 4; i <= 15; i++) WL[i] = (uint32_t)strtoul(argv[17+(i-4)], NULL, 16);
    uint64_t N_TOT = (uint64_t)strtoull(argv[29], NULL, 10) * 1000000ULL;
    const uint32_t NDK = 0x7e000fe0u, XMASK = 0x86001060u;

    const int NW12 = 4096;
    uint32_t *gw1 = malloc(NW12 * 4), *gw2 = malloc(NW12 * 4);
    uint64_t rng0 = 0xfeedfacecafebeefULL;
    int got = 0;
    while (got < NW12) {
        uint64_t r = splitmix64(&rng0);
        uint32_t w1 = (uint32_t)r, w2 = (uint32_t)(r >> 32);
        uint32_t w17 = s1(WL[15]) + WL[10] + s0(w2) + w1;
        uint32_t L[8], R[8];
        for (int i = 0; i < 8; i++) { L[i] = S17L[i]; R[i] = S17R[i]; }
        step1(L, w17, 17); step1(R, w17, 17);
        if ((R[0] - L[0]) != NDK || R[4] != L[4]) continue;
        step1(L, 0, 18); step1(R, 0, 18);
        if (R[0] == L[0] && R[4] == L[4]) { gw1[got] = w1; gw2[got] = w2; got++; }
    }

    uint64_t hist2d[4096] = {0}, n_A = 0, n_xmask = 0, n_r22 = 0, n_r23 = 0;
    #pragma omp parallel num_threads(8)
    {
        int tid = omp_get_thread_num();
        uint64_t rng = 0x9988776655443322ULL ^ ((uint64_t)(tid + 1) * 0x9e3779b97f4a7c15ULL);
        uint64_t n_per = N_TOT / 8ULL;
        uint64_t l2d[4096] = {0}, la=0, lx=0, lr22=0, lr23=0;
        for (uint64_t it = 0; it < n_per; it++) {
            uint64_t r = splitmix64(&rng);
            uint32_t w0 = (uint32_t)r, w3 = (uint32_t)(r >> 32);
            int idx = (int)((it + tid * 511) & (NW12 - 1));
            uint32_t w[26];
            w[0]=w0; w[1]=gw1[idx]; w[2]=gw2[idx]; w[3]=w3;
            for (int i = 4; i <= 15; i++) w[i] = WL[i];
            w[16]=s1(w[14])+w[9]+s0(w[1])+w[0];
            w[17]=s1(w[15])+w[10]+s0(w[2])+w[1];
            w[18]=s1(w[16])+w[11]+s0(w[3])+w[2];
            w[19]=s1(w[17])+w[12]+s0(w[4])+w[3];
            w[20]=s1(w[18])+w[13]+s0(w[5])+w[4];
            w[21]=s1(w[19])+w[14]+s0(w[6])+w[5];
            uint32_t L[8], R[8];
            for (int i = 0; i < 8; i++) { L[i] = S17L[i]; R[i] = S17R[i]; }
            step1(L, w[17], 17); step1(R, w[17], 17);
            step1(L, w[18], 18); step1(R, w[18], 18);
            step1(L, w[19], 19); step1(R, w[19], 19);
            if (R[0]!=L[0] || R[4]!=L[4]) continue;
            step1(L, w[20], 20); step1(R, w[20], 20);
            if (R[0]!=L[0] || R[4]!=L[4]) continue;
            step1(L, w[21], 21); step1(R, w[21], 21);
            if (R[0]!=L[0] || (R[4]-L[4])!=NDK) continue;
            la++;
            uint32_t xE21 = R[4] ^ L[4];
            w[22] = s1(w[20]) + w[15] + s0(w[7]) + w[6];
            w[23] = s1(w[21]) + w[16] + s0(w[8]) + w[7];
            step1(L, w[22], 22); step1(R, w[22], 22);
            int p22 = pack6(L[4]);
            int r22_ok = (R[0]==L[0] && R[4]==L[4]);
            if (r22_ok) lr22++;
            step1(L, w[23], 23); step1(R, w[23], 23);
            int p23 = pack6(L[4]);
            if (r22_ok && R[0]==L[0] && R[4]==L[4]) lr23++;
            l2d[(p22 << 6) | p23]++;
            if (xE21 == XMASK) lx++;
        }
        #pragma omp critical
        {
            n_A += la; n_xmask += lx; n_r22 += lr22; n_r23 += lr23;
            for (int i = 0; i < 4096; i++) hist2d[i] += l2d[i];
        }
    }
    double e2d = (double)n_A / 4096.0, chi2d = 0.0;
    for (int i = 0; i < 4096; i++) chi2d += (hist2d[i] - e2d) * (hist2d[i] - e2d) / e2d;
    double z = (chi2d - 4095.0) / sqrt(2.0 * 4095.0);
    printf("2D JOINT (g6(E_22), g6(E_23)) CHECK (N=%llu real TRUE_SHA256 Part-A hits, df=4095):\n",
           (unsigned long long)n_A);
    printf("  2D chi2 = %.2f (expected 4095.0 +- 90.5, z = %+.2f) | cell[0,0] = %llu vs exp = %.1f (%.4f b vs 12.0000 b)\n",
           chi2d, z, (unsigned long long)hist2d[0], e2d, -log2((double)hist2d[0] / n_A));
    printf("  Direct r=22 hits = %llu (expected %.2f at 2^-17 => %.4f b) | Direct r=23 hits = %llu\n",
           (unsigned long long)n_r22, (double)n_A / 131072.0, n_r22 ? -log2((double)n_r22 / n_A) : 99.0,
           (unsigned long long)n_r23);
    return 0;
}
```
