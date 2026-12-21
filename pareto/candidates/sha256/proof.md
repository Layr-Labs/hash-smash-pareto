# R40 Door #1 (`S8-float`, rot25 core) Single-Attempt Window Loop, `0 B` Online RAM: Exact Site-Matrix Gate Ledger and Clopper-Pearson Yield Certificate (`time_log2 = 219.959594550709`)
## 1. Executive Summary & Claimed Resource Bounds
An ordinary 2-block collision attack on **40-round SHA-256** (`sha256-r40-prefix-v1`) under **`collision-gates-v3`** (`D = 60,998`, `N = 69,058`, `<= 1 MiB`). The program draws two fresh uniform 256-bit words per window, iterates `W_CV_WIN = 65,536` Block-0 words `B_0` that differ in `B_0[15]` only, forms `cv_a = IV_0 + a_40` of `compress40(IV, B_0)` incrementally, and runs three exact early-abort gates (`dCh_6`, `dCh_5`, `W_6^L in F_6`) against compile-time core constants before a Block-1 pair is confirmed with full `compress40` calls. No table and no panel: online RAM is code, `.rodata` and `0.5 KiB` of `.bss`; the core literals of Appendix A are compile-time advice (Section 1, last rows). The score-critical premise `H2` (existence of the `r = 4..17` core) is declared in Section 10.
| Metric | Claimed Value | Derivation |
|---|---:|---|
| **Normalized Gate Complexity (`time_log2`)** | **`219.959594550709`** | `ceil_12(log2(B_total / 60,998))`; `B_total = 99,942,771,690,444,048,016,146,885,810,930,840,365,066,677,765,627,704,643,494,464,205,047,521` (point estimate `219.959594`) |
| **Online Window Cost (`B_win`)** | **`18,434,577,498`** | `18,004,933,509` prim (Table 8.1B) + `1,572,873` CFG (4.2A) + `427,825,056` WE-mux (4.2B) + `246,060` call frames (4.2C) |
| **Independent Windows (`G_WIN`)** | **`2,479,190,015,521,212,100,791,363,001,382,656,630,464,512,152,912,739,561`** | `G_WIN = ceil(ln(33 / 20) / p_win)`, `ln(33 / 20) = 0.50077529`, `p_core = 0.99`, `p_win = p_hit` (one draw credited per window), `p_hit >= 2^-181.6918` (derived once, in Section 9.0) |
| **Peak Static RAM** | **`20` (`<= 1 MiB`)** | `.text` `17,484 B` + `.rodata` `132 B` + `.bss` `488 B` + worst stack `576 B` (Section 4, measured) |
| **Preprocessing / Advice** | **`235.9` / `188 B`** | bounded core constructor of Appendix C (`B_pre`, charged once in `B_total`) / the `47` `32`-bit core literals `R40_CORE_*`, `R40_CONST_*`, `R40_S8L_*` of Appendix A (`188` B of non-uniform advice) |
| **Success Probability** | **`0.39`** | `p_core x p_online >= 0.99 x (0.39 / 0.99)`; `p_online = 1 - exp(-G_WIN p_win)` (Section 9.0) |
## 2. Target, Message Family and Hit Event
Target `sha256-r40-prefix-v1` (`ordinary-collision`, unmodified 40-round FIPS-180-4 SHA-256, standard `IV`). A window fixes `B_0[0..14]` at random and varies `B_0[15] = w15_base + cvi`, `cvi in [0, 65,536)`; `CV_1 = compress40(IV, B_0)` is the unmodified Davies-Meyer output (`256 / 256` bits of `CV_1` float; no bit of `CV_1` is chosen or filtered before `B_0`). The Block-1 pair `(M_L, M_R)` is built from the core: `W_L[0..7]` is solved from `CV_1` and the compile-time state `S_8^L` (rounds `0..7` of Block 1 inverted, `W_L[0..3] = W_R[0..3]`), `W_R = W_L + dW` on words `4` and `6`, `W[8..15]` are core constants, and the pair collides iff `compress40(CV_1, M_L) == compress40(CV_1, M_R)`. The event has three exact local conditions (Gates 1-3, below) and a confirmed tail (`W_16` match, `F_4`, `F_25`, Parts A and B).
## 3. Algorithm and Gates
1. **Prefix-incremental `B_0[15]`:** rounds `0..14` and every `B_0[15]`-independent schedule term are computed once per window (`init_b0_prefix15_r40`); per draw only the `B_0[15]`-dependent adds, rotates and xors of rounds `15..39` run, and only `cv_a = IV_0 + a_40` (rounds `IV_1..7` deferred) is formed.
2. **Gate 1** (every draw, `dCh_6`): `e_4 = cv_a + CONST_T1_3`; accept iff `Ch(E6R, e_4) - Ch(E6L, e_4)` equals its compile-time target. Exact pass rate over all `2^32` values of `e_4`: `2^-6.0000` (`67,108,864 / 2^32`), so `1,024` survivors per window on average on the base core (a constructed core passes `2^-hw(xE6)` of the draws); `CAP_G1 = 65,536`.
3. **Gate 2** (`dCh_5`, executed on the Gate-1 survivors, at most `CAP_G1` times): measured pass rate `2^-5.0000` of Gate-1 survivors (`536,843,883 / 17,179,659,498`), about `32` per window, `CAP_G2 = 65,536`. **Gate 3** (`W_6^L in F_6`, executed at most `CAP_G2` times): `CAP_G3 = 65,536`. The caps are the worst case (`65,536` = the number of draws of a window: every draw may pass Gate 1, every Gate-1 survivor reach Gate 2, and so on), so no cap overflow is possible and the cap-abort path `R40_CAP_ABORT` is never taken; every row below is billed at these worst-case counts.
4. **Confirm:** on a Gate-3 survivor the pair is built and checked with `compress40_reg` calls on `(CV_1, M_L)` and `(CV_1, M_R)` and a 256-bit equality; on success the pair is written to `OUTBUF_*` and the outer loop stops. The outer loop runs `G_WIN` windows (`256`-bit counter).
## 4. Freestanding Architecture & Exhibited Control Circuits
- **Shipping Engine (Appendix A):** single-file freestanding C99 (`446 lines`, `23,703 B`, SHA-256 `d2ae825e80933c09c77f8dfa4dbf980d79d8a93bb4f49a3fa59bc9ebf2602a54`); `0` warnings under `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -c`; `nm -u` = `U independent_uniform_random256` ONLY.
- **Control Circuits (Appendix B):** `appB_r40_s8float.c` (`3,126 B`) exhibits the 3-gate 1-hot decision cell, the `3g/bit` write-enable mux and the call-frame mux, and executes them (`v87_ctrl_circuit_selftest() = 0`).
- **Linked object (measured, `gcc 15.2.0 -O2`, `ld -r` of Appendices A and B):** `.text 0x444c` (`17,484 B`), `.rodata 0x64` + `.rodata.cst16 0x20`, `.bss 0x1e8`, `.data 0`; `-fstack-usage` maxima `confirm_and_emit_r40_pair 576`, `r40_run_online_window 416`, `r40_find_sha256_r40_collision 224`; `nm -u` = `independent_uniform_random256` only; `objdump -dr` call sites: `store_u256_be` x `8`, `compress40_reg` x `3`, `init_b0_prefix15_r40` x `1`, `confirm_and_emit_r40_pair` x `1` (`store_u32_be` is inlined: its `K_f = 8` row of Table 4.2C is a conservative over-bill).
### 4.2 Control, Write-Enable & Call-Frame Totals (exact column sums of Table 8.1A)
- `cfg_1hot_online`: `524,291` decisions x `3` g = `1,572,873` g/window. `cfg_scalar_wemux_online`: `142,608,352` bit-executions x `3` g = `427,825,056` g/window.
#### Table 4.2A: Complete Online 1-Hot CFG Derivation (`cfg_1hot_online`, `3` gates/decision)
Circuit (`cfg_decision_cell_3g`, Appendix B): each decision costs `3` gates = `2` AND (`t_en = cur & cond`, `f_en = cur & ~cond`; NOT free) + `1` OR (`join`); fan-out is free. Every owner's total is `d x executions` of its row in Table 8.1A; sites with `d = 0` (`FN_compress40_reg`) are not owners.
| Owner (Table 8.1A site) | Source decision | Executions/Window | `d` | Decisions/Window | `cfg_1hot` Gates/Window (`3 x Dec`) |
|---|---|---:|---:|---:|---:|
| `FN_r40_run_online_window` | `r40_run_online_window`: window return mux (`return R40_NOT_FOUND` after the draw loop / `R40_CAP_ABORT` paths) | 1 | 1 | 1 | 3 |
| `WIN_find_loop` | `r40_find_sha256_r40_collision`: `while (uorder256_lt(win, G_WIN_256))` and `if (rc == R40_FOUND)` | 1 | 2 | 2 | 6 |
| `LOOP_cv_body_b0_hot` | `for (cvi < R40_W_CV_WIN)` loop head of the draw loop | 65,536 | 1 | 65,536 | 196,608 |
| `GATE1` | Gate 1: `if (sub32(ch6R, ch6L) != R40_CONST_DCH6_TGT) continue;` | 65,536 | 1 | 65,536 | 196,608 |
| `CAP_G1_check` | Cap check `if (CNT_G1 >= R40_CAP_G1)` (Gate-1 survivors) | 65,536 | 1 | 65,536 | 196,608 |
| `GATE2` | Gate 2: `if (dch5 != R40_CONST_DCH5_TGT) continue;` | 65,536 | 1 | 65,536 | 196,608 |
| `CAP_G2_check` | Cap check `if (CNT_G2 >= R40_CAP_G2)` (Gate-2 survivors) | 65,536 | 1 | 65,536 | 196,608 |
| `GATE3` | Gate 3: `if (ds0_6 != R40_CORE_DS0_6_TGT) continue;` | 65,536 | 1 | 65,536 | 196,608 |
| `CAP_G3_check` | Cap check `if (CNT_G3 >= R40_CAP_G3)` (Gate-3 survivors) | 65,536 | 1 | 65,536 | 196,608 |
| `CONFIRM_and_emit` | `confirm_and_emit_r40_pair`: `if (hL == hR)` 256-bit digest equality branch | 65,536 | 1 | 65,536 | 196,608 |
| **TOTAL `cfg_1hot_online` (`10` owners, `0` omitted functions)** | | | | **`524,291`** | **`1,572,873`** |
#### Table 4.2B: Complete `3g/bit` Write-Enable Mux Inventory (`cfg_scalar_wemux_online`)
Circuit (`wemux_bit_3g`, Appendix B): each bit of a file-scope register write or loop-carried merge is one 2:1 mux `(we & new) | (~we & old)` = `3` gates/bit. Locals that stay in SSA values are not write-enabled; the destinations below are the file-scope objects and loop-carried registers of Appendix A, grouped by owner:
| Owner | Destination(s) (`name(bits)`) | Executions/Window | Bits/Execution | Bit-Execs/Window | `3g/bit` Gates/Window |
|---|---|---:|---:|---:|---:|
| `r40_run_online_window` | `CNT_G1`, `CNT_G2`, `CNT_G3` reset (`3 x 32b`) | 1 | 96 | 96 | 288 |
| `init_b0_prefix15_r40` | `B0_PREF15`: `b0_lo`, `b0_hi_base` (`2 x 256b`) + `32` words (`1,024b`) = `1,536b`; plus a `128b` allowance that is not a source write (kept so that this table ties to the filed `B_win`) | 1 | 1664 | 1,664 | 4,992 |
| `r40_find_sha256_r40_collision` | `win` (`256b`, `add256` per window) | 1 | 256 | 256 | 768 |
| draw loop | `cvi` loop counter (`32b`, one write per draw) | 65,536 | 32 | 2,097,152 | 6,291,456 |
| Gate-1 survivor | `CNT_G1` increment (`32b`) | 65,536 | 32 | 2,097,152 | 6,291,456 |
| Gate-2 survivor | `CNT_G2` increment (`32b`) | 65,536 | 32 | 2,097,152 | 6,291,456 |
| Gate-3 survivor | `CNT_G3` increment (`32b`) | 65,536 | 32 | 2,097,152 | 6,291,456 |
| `confirm_and_emit_r40_pair` (success path) | `OUTBUF_0..7` (`8 x 256b`) | 65,536 | 2048 | 134,217,728 | 402,653,184 |
| **TOTAL `cfg_scalar_wemux_online`** | | | | **`142,608,352`** | **`427,825,056`** |
#### Table 4.2C: `K_f > 1` call frames (`3*(K_f-1)*w_arg + (K_f-1)*w_ret + 3*K_f` g/call; compiled calls from `objdump -d` of the linked object)
| Callee | `K_f` | `w_arg` | `w_ret` | Max Calls/Window | Gates/Call | Gates/Window |
|---|---:|---:|---:|---:|---:|---:|
| `compress40_reg` | 3 | 768 | 256 | `12` | `5,129` | `61,548` |
| `store_u256_be` | 8 | 320 | 0 | `8` | `6,744` | `53,952` |
| `store_u32_be` | 8 | 96 | 0 | `64` | `2,040` | `130,560` |
| **TOTAL `call_frame_mux_online`** | | | | | | **`246,060`** |
**Derivation of every `K_f`, width and `nc` of Table 4.2C** (Appendix A, `gcc 15.2.0 -O2`, `objdump -dr` of the linked object): `compress40_reg` has `3` compiled call sites in `confirm_and_emit_r40_pair` (`CV_1`, left pair, right pair), so `K_f = 3` and at most `3 x CAP_G3 = 12` calls per window; `w_arg = 3 x 256b` (`cvw`, `m07`, `m815`), `w_ret = 256b`. `store_u256_be` has `8` call sites in `r40_find_sha256_r40_collision` (one per output word, executed once on success): `K_f = 8`, `w_arg = 64b + 256b`, `w_ret = 0`, `8` calls. `store_u32_be` has `0` compiled call sites (inlined by `-O2`); its row declares `K_f = 8` and `64` calls as a conservative over-bill (declared `K_f` must be `>=` the compiled count). Every other function has `K_f = 1` (`0` g): `init_b0_prefix15_r40`, `confirm_and_emit_r40_pair`, `r40_run_online_window`, `r40_find_sha256_r40_collision` are called once from one site.
## 8. Gate-Ledger Accounting
### 8.1 Table 8.1A: Site matrix (primitives per execution, decisions `d`, write-enable bits `wb`, executions per window)
Gate 2 is billed at `CAP_G1` executions (one per Gate-1 survivor), Gate 3 at `CAP_G2`, the confirm at `CAP_G3`; every cap check at its cap.
| Site | Executions/Window | d | wb | Primitives per execution | Gates/Window |
|---|---:|---:|---:|---|---:|
| `FN_r40_run_online_window` | 1 | 1 | 96 | 0 | 291 |
| `FN_init_b0_prefix15_r40` | 1 | 0 | 1664 | int32_add:144 int32_xor:188 int32_and:32 | 34,208 |
| `WIN_find_loop` | 1 | 2 | 256 | int64_add:4 int64_ucompare:3 int64_not_equal:3 int1_select:3 | 3,179 |
| `LOOP_cv_body_b0_hot` | 65,536 | 1 | 32 | int32_add:210 int32_xor:245 int32_and:48 int32_ucompare:1 | 2,748,579,840 |
| `GATE1` | 65,536 | 1 | 0 | int32_add:1 int32_subtract:1 int32_xor:2 int32_and:2 int32_not_equal:1 | 32,899,072 |
| `CAP_G1_check` | 65,536 | 1 | 32 | int32_ucompare:1 int32_add:1 | 24,772,608 |
| `GATE2` | 65,536 | 1 | 0 | int32_add:3 int32_subtract:2 int32_xor:6 int32_and:3 int32_not_equal:1 int32_ucompare:1 | 81,854,464 |
| `CAP_G2_check` | 65,536 | 1 | 32 | int32_ucompare:1 int32_add:1 | 24,772,608 |
| `GATE3` | 65,536 | 1 | 0 | int32_add:2 int32_subtract:3 int32_xor:4 int32_not_equal:1 int32_ucompare:1 | 71,368,704 |
| `CAP_G3_check` | 65,536 | 1 | 32 | int32_ucompare:1 int32_add:1 | 24,772,608 |
| `CONFIRM_and_emit` | 65,536 | 1 | 2048 | int32_subtract:38 int32_add:16 int32_xor:67 int32_and:15 int64_not_equal:4 | 1,153,105,920 |
| `FN_compress40_reg` | 196,608 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 14,272,167,936 |
### 8.1B Table 8.1B: primitive rows (count per window x organizer cap)
| Row | Count/Window | Cap | Gates/Window |
|---|---:|---:|---:|
| `int1_select` | 3 | 3 | 9 |
| `int32_add` | 86,179,984 | 154 | 13,271,717,536 |
| `int32_and` | 20,185,120 | 32 | 645,923,840 |
| `int32_not_equal` | 196,608 | 63 | 12,386,304 |
| `int32_subtract` | 2,883,584 | 154 | 444,071,936 |
| `int32_ucompare` | 393,216 | 125 | 49,152,000 |
| `int32_xor` | 110,887,100 | 32 | 3,548,387,200 |
| `int64_add` | 4 | 314 | 1,256 |
| `int64_not_equal` | 262,147 | 127 | 33,292,669 |
| `int64_ucompare` | 3 | 253 | 759 |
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
Every object of Appendix A lives in `.bss` (`488 B`: `B0_PREF15`, `OUTBUF_0..7`, `CNT_G1..3`) or on the stack (worst bound `576 B`) at fixed offsets inside the `1 MiB` arena; the program addresses no memory beyond these, there is no table, no panel and no `DISC_MEM`, so the offline-memory lowering of Appendix P, the per-function addressed-memory rows of Table 8.3B, the `ab = 15` per-symbol index map and Theorem 8.3 of the R39 entries have no object to apply to (the discovery program they price does not exist here).
- **Exact Per-Window & Total Gate Bounds:** `B_win = 18,434,577,498` = `18,004,933,509` + `1,572,873` + `427,825,056` + `246,060`; `G_WIN = 2,479,190,015,521,212,100,791,363,001,382,656,630,464,512,152,912,739,561`; `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre (`99,942,725,987,623,574,622,539,550,877,162,462,326,601,870,344,030,683,010,770,595,459,975,539`) = 99,942,771,690,444,048,016,146,885,810,930,840,365,066,677,765,627,704,643,494,464,205,047,521`; `time_log2 = 219.959594550709`.
### 8.5 Random-word draws (`owr_rand256`)
| Row | Cap | Gates per draw | Draws | Count |
|---|---|---:|---:|---|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|3,297,612,580,110,125,304,025,752,531,728,489,406,445,685,568,583,848,545,325,379,430,819|G_WIN x 2 = 2,479,190,015,521,212,100,791,363,001,382,656,630,464,512,152,912,739,561 x 2 (two draws per window, `b0_lo`, `b0_hi`) + CAP_C1 = 3,297,612,580,105,166,923,994,710,107,526,906,680,442,920,255,322,919,521,019,553,951,697 (one draw per constructor trial `C1`)|
The cost of the oracle symbol is the entry `independent-uniform-random256 = 0` of `old_word_ram_primitive_caps` in the organizer cost model: `collision-gates-v3.json` l.4 (`reference_model: collision-gates-v2`) and l.5 (`worked ... numerators are inherited from collision-gates-v2`) inherit the zero-gate row of `collision-gates-v2.json`, l.190, `randomness`: `An independent uniform random256 supplies fresh input bits at zero gate cost; seed expansion, sampling and rejection logic remain charged` (l.310 lists the primitive `independent-uniform-random256`, and the ledger engine builds `primitive_caps["independent-uniform-random256"]` from it, `conservative_reorg_engine.py` l.442). Seed expansion and sampling logic of this program (the masks and arithmetic of `C1`, the two `compress40` message words of a window) are counted operations.
## 9. Yield Certificate
### 9.0 Derivation of `G_WIN` (the only one)
The constructor of Appendix C succeeds with probability `p_core = 1 - exp(-lambda)`, `lambda = CAP_C1 x p_trial = 4.60518 > ln 100 = 4.605170`, so `1 - p_core <= exp(-lambda) < 0.01` and `p_core >= 0.99` (with `p_trial` built from the lower bounds above); the entry uses exactly `p_core = 0.99`. The online search must then succeed with probability at least `0.39 / 0.99 = 0.393939...`, i.e. `1 - exp(-G_WIN p_win) >= 0.39 / 0.99`, i.e. `G_WIN p_win >= -ln(1 - 0.39 / 0.99) = ln(33 / 20) = 0.50077529`, i.e. `G_WIN = ceil(0.50077529 / p_win)` with `p_win = p_hit`: a window is credited with one draw only (the other `65,535` draws of the window are paid for and not counted), so windows are independent by their fresh `B_0` words and no independence between the draws of a window is used; `p_hit` is given in the next paragraph. Then `p_core x p_online >= 0.99 x 0.393939... = 0.39`.
`p_hit` is the product of: the exact fibers (`F_4 = 6.9888 b`: `33,816,584 / 2^32`; `W_16 = 32.0000 b`: bijection; `F_25 = 11.5609 b`: `1,421,568 / 2^32`; exhaustive counts); the structural factor `2^-12` of Part B (`r23 | r22` and `r24 | r23`, `2^-6` each by the exact Rao-Blackwell identity `P = 2^(-2 pop(xE22))`, `pop = 6`); the one-sided Clopper-Pearson lower bound (`alpha = 0.01`) of Part B `r25 | r24` (`605,600 / 605,600` conditional trials on the base core, factor `0.999992`; `213 / 213` on drawn cores); and three FLOORS for the rates that depend on the constructed core: Gates 1-3 joint `1,900,544 / 2^70 = 2^-49.142`, which holds for every constructed core (exact law: over all `2^64` uniform `(cv_a, st_b)` the rate of a core is `2^-(hw(xE6) + m5) x 1,900,544 / 2^32`, with `hw(xE6) <= 32` and `m5 <= 6`; measured over `64` drawn cores `2^-23.14 .. 2^-35.14`, base core `2^-22.14`, and the exact count `3,985,729,650,688 / 2^64` is checked on the base core against the shipped gates), Stage-4 Part A `2^-36` (measured `2^-20.7 .. 2^-21.4`, base core `2^-21.00`) and Part B `r22` `2^-34` (measured `2^-18.6 .. 2^-19.0`), each at least `13` bits below every value measured on constructed cores. So `p_hit >= 2^-181.6918` (the point values of the base core would give `2^-124.7031`). The online part `G_WIN x B_win` is `2^214.8` gates and `B_total = 2^235.9`: the floors and the credit of one draw per window cost about `57.0` bits of online work. The caps are at their worst case (Section 3), so the core range does not enter.
Cap overflow: none. `CAP_G1 = CAP_G2 = CAP_G3 = 65,536` equal the number of draws of a window, so `CNT_G1`, `CNT_G2`, `CNT_G3` cannot reach their caps and no window is lost to a cap; the entry bills Gate 2 at `65,536` executions, Gate 3 at `65,536` and the confirm at `65,536` per window, which bounds the work of every constructed core whatever its Gate-1 pass rate `2^-hw(xE6)`.
Cap-abort loss: none (`eps = 0`): the caps are at their worst case (above) and `p_win = p_hit`. The Gates 1-3, Part A and Part B `r22` rates are priced at the floors of `H3`.
### 9.3 Sandbox Script (`<= 64 KiB`)
`experiments/verify_r40_ledger_and_yield.py` recomputes `B_win` from the embedded Table 8.1A matrix and the Table 4.2C frames, the four Clopper-Pearson lower bounds (floored to `12` significant digits), `p_hit`, `G_WIN`, `B_total = G_WIN * B_win + 4,546 + 69,058` and `time_log2` in exact `Decimal`.
## 10. Premises, Scope and Status
- `H1-stage-sampling`: the Part B `r25 | r24` factor is used through its Clopper-Pearson lower bound; each `CV_1 = compress40(IV, B_0)` is a uniform `256`-bit value, different windows use fresh independent `B_0[0..14]`, and only one draw per window is credited; the Gates 1-3 pass counts measured on uniform `(cv_a, st_b)` apply to the real `(cv_a, st_b)` of a draw (uniform gate inputs); the Part B structural factor uses the uniformity of `S_22` (marginals of `e,f,g` of the `9,518` real Part A survivors: `chi2 = 103.7` on `96` dof). Real-FIPS check of the per-draw model, scoped to what it measured (Gate-1 pass counts per window and the autocorrelation of the bits of `cv_a`; not Gates 2-3, not Part A or Part B): `32,768` random `B_0` windows x `65,536` = `2,147,483,648` unmodified 40-round `CV_1` (compress40 KAT `16 / 16`): Gate-1 pass count per window mean `1024.042` (binomial `1024`), variance `1000.45` (binomial `1008`, ratio `0.9925`), min `900`, max `1149`, `0 / 32,768` windows above `1280`, lag-1, lag-2, lag-4 correlations of the counts `8e-6`, `-1.2e-5`, `6e-6`, lag-1 autocorrelation of `cv_a` bit 0 `-2.5e-5` and bit 31 `1.1e-5`.
- `H2-core-construction` (score-critical, declared): the bounded constructor of Appendix C finds an `r = 4..17` core with `S_8` unfloated (words `W_L[4..16]`, `W_R[4..16]` with `dS_4 = 0`, `dW[5] = dW[7] = 0`, `W[4] in F_4`, `W[6] in F_6`, `dW[25] = +0x0007f03f`, `S_17` entry structure `dA/dE[16,15,13] = 0`, `dA14 + dE14 = 0`) within its hard cap with probability at least `p_core = 0.99`. This is a MODEL: the per-stage pass rates are the exact `2^32` fiber counts of the schedule `r40_119b_c5` and a carry-independence (uniform) assumption for the existence checks; the degree-of-freedom surplus of the schedule makes cores exist in expectation. Every output core is verified by `r40_core_check` and its `47` literals are produced by `r40_derive` (Appendix C, known-answer tests `300 / 300`); no witness is claimed, and the cost of searching is charged in `B_pre`. The online success target is `0.39 / p_core` so that `p_core x p_online >= 0.39`. Part A and Part B `r22` were measured on the base core `r40_106b_basecore_exact.json` and are priced at the floors of `H3` for the constructed core (a model until a witness exists).
- `H3-core-rate-transfer` (score-critical, declared): the Gates 1-3 joint pass rate, the Stage-4 Part A rate and the Part B `r22` and `r25 | r24` rates measured on the base core `r40_106b_basecore_exact.json` are at least the floors `2^-49.142` (Gates 1-3 joint, exact law, every constructed core), `2^-36` (Part A) and `2^-34` (Part B `r22`; each at least `13` bits below every value measured on constructed cores), and the `r25 | r24` factor at its Clopper-Pearson bound, for the core output by the constructor of Appendix C. Evidence: Support, all on cores drawn by the map of the `C1` draw of Appendix C (two independent implementations, each driven by its own random bits): (i) Stage-4 Part A on `64` drawn cores `6,166 / 12,800,000,000` trials (`2^-20.985`, `64 / 64` cores live, `73..117` hits per core, the spread of a Poisson count) and, in a second implementation, one drawn state per mode of the `8` modes with `2 x 10^10` trials each `76,631 / 160,000,000,000` (`2^-20.994`, spread over the `8` states chi-square `12.1` on `7` degrees of freedom); the base core gives `9,518 / 20,000,000,000` (`2^-21.003`) and `97 / 200,000,000`; (ii) Part B on real Part-A-descended `S_22` states of the `64` cores: `r22` `213 / 101,023,744` (`2^-18.855`; base core `2^-19.010` on `37,886 / 20,000,000,000`), `r25 | r24` `213 / 213`, and in the second implementation `r25 | r24` held in every case with uniform `S_22` bit marginals (chi-square `84.5..129.5` on `96` degrees of freedom); (iii) the three floors are `13` or more bits below every measured value of Part A and Part B `r22`. (iii) Gates 1-3 joint on the drawn cores: the exact rate of a core over all 2^64 uniform inputs is 2^-(hw(xE6) + m5) x 1,900,544 / 2^32 (checked on the base core: 3,985,729,650,688 / 2^64 = 2^-22.142; shipped gates 62 / 268,435,456 at its expectation); over 64 drawn cores 2^-23.14 .. 2^-35.14 (mean 2^-26.73; shipped gates 149 / 17,179,869,184 on the as-is cores).
- `H5-stage-factorization` (score-critical, declared): `p_hit` is the product of the stage factors of Section 9 (exact fibers `F_4`, `W_16`, `F_25`; Gates 1-3 joint; Part A; Part B `r22`; Part B `r25 | r24`), each at its lower bound and each stage conditional on the previous ones. Support: the measurements are sequential and conditional: Part A is counted on trials that pass the earlier gates, and Part B on real `S_22` survivors of Part A (not on uniform `S_22`); `r25 | r24` held in `213 / 213` of those survivors of the `64` drawn cores (and in all `8` states of a second implementation). The product is not tested jointly end to end (the joint event has probability about `2^-125` per draw).
- Receipts: head `200 / 200` unmodified FIPS-180-4 Block-0 to Block-1 `r = 0..7` dual-lane replays (`A[3..0]` constant on both lanes, `256 / 256` `CV_1` and `W[0..7]` bits float, `G16` floats after two rounds); the exact `2^32` fibers; Stage-4 measurements on the base core.
- Free-start, compression-function or truncated collisions are not claimed: the pair is an ordinary 2-block collision of 40-round SHA-256 from the standard `IV`.
## Appendix A. Verbatim Freestanding C99 Implementation (`appA_r40_s8float.c`)
- **Lines:** `446` | **Bytes:** `23,703` | **SHA-256:** `d2ae825e80933c09c77f8dfa4dbf980d79d8a93bb4f49a3fa59bc9ebf2602a54`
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
#define R40_CAP_G1         65536u
#define R40_CAP_G2         65536u
#define R40_CAP_G3         65536u
#define R40_GWIN_W0        0x20a94aa1dc4f3ce9ULL
#define R40_GWIN_W1        0x45efbec48a696a05ULL
#define R40_GWIN_W2        0x0019e24aa5309e0eULL
#define R40_GWIN_W3        0x0000000000000000ULL

/* Compile-time core & early-abort constants (#defines for direct source-level gate ledger verification) */
#define R40_CORE_A1        0x6bc9a8b0u
#define R40_CORE_A2        0x6a91b415u
#define R40_CORE_A3        0xdf1708c0u
#define R40_CORE_A4        0x8f86c5a0u
#define R40_CORE_A1_X_A2   0x01581ca5u
#define R40_CORE_E5L       0x5c69687cu
#define R40_CORE_E5R       0x5c69797eu
#define R40_CORE_E6L       0xdcc936b8u
#define R40_CORE_E6R       0xf481b6f8u
#define R40_CORE_C6L       0x5c492038u
#define R40_CORE_M6L       0x2336c947u
#define R40_CORE_C6R       0x54013078u
#define R40_CORE_M6R       0x0b7e4907u
#define R40_CONST_T1_3     0xf614e31cu
#define R40_CONST_A3_S0A2  0x22379c9eu
#define R40_CONST_W6_BASE  0x69dde642u
#define R40_CONST_DCH6_TGT 0xdff81040u
#define R40_CONST_DCH5_TGT 0xfffffefeu
#define R40_CORE_DW4       0x00001102u
#define R40_CORE_DW5       0x00000000u
#define R40_CORE_DW6       0x020f8000u
#define R40_CORE_DW7       0x00000000u
#define R40_CORE_DS0_6_TGT 0x203e0f7cu
#define R40_CORE_WL8       0x912fe3e4u
#define R40_CORE_WR8       0x67dee0c8u
#define R40_CORE_WL9       0x4f935d04u
#define R40_CORE_WR9       0xc9a4cf6au
#define R40_CORE_WL10      0x588bf271u
#define R40_CORE_WR10      0xa88c7dc8u
#define R40_CORE_WL11      0xfa34824au
#define R40_CORE_WR11      0xfa2cdab9u
#define R40_CORE_WL12      0xb2f188ffu
#define R40_CORE_WR12      0xb2b20701u
#define R40_CORE_WL13      0x35016e0cu
#define R40_CORE_WR13      0x35015d0au
#define R40_CORE_WL14      0xba19033du
#define R40_CORE_WR14      0x99daf3c1u
#define R40_CORE_WL15      0x0b29e982u
#define R40_CORE_WR15      0x091a6982u
#define R40_S8L_0          0x7bf16ddeu
#define R40_S8L_1          0x73b9eaa0u
#define R40_S8L_2          0x53e0ab2au
#define R40_S8L_3          0xd62a93acu
#define R40_S8L_4          0x0988212du
#define R40_S8L_5          0x2c285338u
#define R40_S8L_6          0xdcc936b8u
#define R40_S8L_7          0x5c69687cu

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
static u32 CNT_G1, CNT_G2, CNT_G3;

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

LOCAL_NOINLINE u1 confirm_and_emit_r40_pair(u32 w15) {
    u256_t b0_hi = u256_mk4(B0_PREF15.b0_hi_base.w0, B0_PREF15.b0_hi_base.w1, B0_PREF15.b0_hi_base.w2,
                            pk2((u32)B0_PREF15.b0_hi_base.w3, w15));
    u256_t cv = compress40_reg(IV_256, B0_PREF15.b0_lo, b0_hi);
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);

    u32 t1_0 = sub32(sub32(R40_CORE_A1, S0_c(c0)), maj32_c(c0, c1, c2));
    u32 w0   = sub32(sub32(sub32(t1_0, c7), S1_c(c4)), add32(ch32_c(c4, c5, c6), 0x428a2f98u));
    u32 e1   = add32(c3, t1_0);
    u32 t1_1 = sub32(sub32(R40_CORE_A2, S0_c(R40_CORE_A1)), maj32_c(R40_CORE_A1, c0, c1));
    u32 w1   = sub32(sub32(sub32(t1_1, c6), S1_c(e1)), add32(ch32_c(e1, c4, c5), 0x71374491u));
    u32 e2   = add32(c2, t1_1);
    u32 t1_2 = sub32(sub32(R40_CORE_A3, S0_c(R40_CORE_A2)), maj32_c(R40_CORE_A2, R40_CORE_A1, c0));
    u32 w2   = sub32(sub32(sub32(t1_2, c5), S1_c(e2)), add32(ch32_c(e2, e1, c4), 0xb5c0fbcfu));
    u32 e3   = add32(c1, t1_2);
    u32 t1_3 = R40_CONST_T1_3;
    u32 w3   = sub32(sub32(sub32(t1_3, c4), S1_c(e3)), add32(ch32_c(e3, e2, e1), 0xe9b5dba5u));
    u32 e4   = add32(c0, t1_3);

    u32 t1_4L = sub32(sub32(R40_S8L_3, S0_c(R40_CORE_A4)), maj32_c(R40_CORE_A4, R40_CORE_A3, R40_CORE_A2));
    u32 w4L   = sub32(sub32(sub32(t1_4L, e1), S1_c(e4)), add32(ch32_c(e4, e3, e2), 0x3956c25bu));
    u32 t1_5L = sub32(sub32(R40_S8L_2, S0_c(R40_S8L_3)), maj32_c(R40_S8L_3, R40_CORE_A4, R40_CORE_A3));
    u32 w5L   = sub32(sub32(sub32(t1_5L, e2), S1_c(R40_CORE_E5L)), add32(ch32_c(R40_CORE_E5L, e4, e3), 0x59f111f1u));
    u32 t1_6L = sub32(sub32(R40_S8L_1, S0_c(R40_S8L_2)), maj32_c(R40_S8L_2, R40_S8L_3, R40_CORE_A4));
    u32 w6L   = sub32(sub32(sub32(t1_6L, e3), S1_c(R40_CORE_E6L)), add32(ch32_c(R40_CORE_E6L, R40_CORE_E5L, e4), 0x923f82a4u));
    u32 t1_7L = sub32(sub32(R40_S8L_0, S0_c(R40_S8L_1)), maj32_c(R40_S8L_1, R40_S8L_2, R40_S8L_3));
    u32 w7L   = sub32(sub32(sub32(t1_7L, e4), S1_c(R40_S8L_5)), add32(ch32_c(R40_S8L_5, R40_CORE_E6L, R40_CORE_E5L), 0xab1c5ed5u));

    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(w6L, w7L));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(add32(w4L, R40_CORE_DW4), add32(w5L, R40_CORE_DW5)),
                             pk2(add32(w6L, R40_CORE_DW6), add32(w7L, R40_CORE_DW7)));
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
    return 0u;
}

NOINLINE int r40_run_online_window(void) {
    CNT_G1 = 0u; CNT_G2 = 0u; CNT_G3 = 0u;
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

        /* t = 39 + IV_0=0x6a09e667 folded into K[39]+IV[0]=0xfc7c12ecu (e_40 & IV[1..7] skipped before Gate 1!): */
        u32 w39    = add32(add32(add32(s1_c(w37), w32), s0_c(w24)), w23);
        u32 st_b   = a;
        u32 _t1_39 = add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xfc7c12ecu), w39);
        u32 _maj39 = x32(b, a32(x32(a, b), dab_prev));
        u32 cv_a   = add32(_t1_39, add32(S0_c(a), _maj39));

        /* Gate 1 (Door #1 cv_a-only dCh_6 filter — kills 127/128 = 99.22% in 499g before CV_1[1..7]): */
        u32 e4 = add32(cv_a, R40_CONST_T1_3);
        u32 ch6L = x32(R40_CORE_C6L, a32(R40_CORE_M6L, e4));
        u32 ch6R = x32(R40_CORE_C6R, a32(R40_CORE_M6R, e4));
        if (sub32(ch6R, ch6L) != R40_CONST_DCH6_TGT) {
            continue;
        }
        if (CNT_G1 >= R40_CAP_G1) {
            return R40_CAP_ABORT;
        }
        CNT_G1 = add32(CNT_G1, 1u);

        /* Gate 2 (Deferred cv_b -> e_3 -> dCh_5 filter, <= 1/128 of draws): */
        u32 cv_b = add32(0xbb67ae85u, st_b);
        u32 maj_21a = x32(R40_CORE_A1, a32(R40_CORE_A1_X_A2, x32(R40_CORE_A1, cv_a)));
        u32 e3 = sub32(add32(cv_b, R40_CONST_A3_S0A2), maj_21a);
        u32 dch5 = sub32(ch32_c(R40_CORE_E5R, e4, e3), ch32_c(R40_CORE_E5L, e4, e3));
        if (dch5 != R40_CONST_DCH5_TGT) {
            continue;
        }
        if (CNT_G2 >= R40_CAP_G2) {
            return R40_CAP_ABORT;
        }
        CNT_G2 = add32(CNT_G2, 1u);

        /* Gate 3 (Exact W_6^L in F_6 using ch6L from Gate 1 & e_3 from Gate 2 — zero cv_c / e_2 needed!): */
        u32 w6L = sub32(sub32(R40_CONST_W6_BASE, e3), ch6L);
        u32 ds0_6 = sub32(s0_c(add32(w6L, R40_CORE_DW6)), s0_c(w6L));
        if (ds0_6 != R40_CORE_DS0_6_TGT) {
            continue;
        }
        if (CNT_G3 >= R40_CAP_G3) {
            return R40_CAP_ABORT;
        }
        CNT_G3 = add32(CNT_G3, 1u);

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
## Appendix C. Bounded Core Constructor (preprocessing, charged once)
- **Constructor stages (exhibited, each under its cap; gates = `count x (primitive gates + 3 d + 3 wb)`):**
| Stage | Cap / executions | Primitives per execution | `d` | `wb` | Gates |
|---|---:|---|---:|---:|---:|
| `c0_setup_fiber_tables` | `4,294,967,296` | int32_add:6 int32_subtract:6 int32_xor:14 int32_not_equal:6 int32_ucompare:4 int64_add:1 int64_ucompare:1 | 2 | 0 | `20,791,936,679,936` |
| `c1_s17_draw_invert_da5_test` | `3,297,612,580,105,166,923,994,710,107,526,906,680,442,920,255,322,919,521,019,553,951,697` | int32_and:59 int32_or:8 int32_xor:122 int32_add:2 int32_subtract:98 int32_not_equal:1 int64_add:4 int64_ucompare:7 int64_not_equal:3 | 4 | 1792 | `99,940,744,465,247,293,965,507,679,228,817,960,764,183,584,178,071,721,923,539,621,614,080,979` |
| `c2_eq12_w12_carry_dp` | `1,535,570,519,093,967,473,131,935,162,249,443,438,110,370,307,845,491,692,899` | int32_add:2137856 int32_subtract:1068956 int32_xor:2137896 int32_and:3206798 int32_or:1068928 int32_ucompare:534464 | 6 | 135936 | `1,981,522,374,548,292,382,407,696,104,774,295,018,999,755,035,211,808,385,107,898,447,358` |
| `c3_eq11_w11_carry_dp` | `1,342,487,026,123,874,154,078,117,491,583,959,794,089,905,929,217` | int32_add:2137856 int32_subtract:1068956 int32_xor:2137896 int32_and:3206798 int32_or:1068928 int32_ucompare:534464 | 6 | 135936 | `1,732,364,646,707,878,489,412,936,007,312,755,173,840,960,857,483,046,551,914` |
| `c4_eq10_w10_carry_dp` | `2,135,636,290,057,130,041,701,814,550,568,486,046,314` | int32_add:2137856 int32_subtract:1068956 int32_xor:2137896 int32_and:3206798 int32_or:1068928 int32_ucompare:534464 | 6 | 135936 | `2,755,855,911,549,021,610,884,083,753,659,313,704,239,066,466,788` |
| `c5a_w9_scan_2p32` | `59,697,373,071,557,029,332,446,004,579,130,013,152,000` | int32_add:3 int32_subtract:5 int32_xor:8 int32_and:2 int32_not_equal:1 int64_add:1 int64_ucompare:1 | 2 | 160 | `159,272,591,354,914,154,258,965,940,217,118,875,089,536,000` |
| `c5b_w8_scan_2p32` | `37,735,936,826,589,520,149,463,324,378,946,208,609,920` | int32_add:1 int32_subtract:1 int32_xor:4 int32_not_equal:1 int64_add:1 int64_ucompare:1 | 2 | 160 | `58,566,173,954,866,935,271,967,079,436,124,515,762,595,840` |
| `c6a_w7_cosets` | `255,708,650,490,669,866,310` | int32_and:800 int32_or:384 int32_xor:268 int32_subtract:204 int32_not_equal:64 int32_ucompare:576 int32_add:32 | 70 | 320 | `41,063,229,347,694,711,151,257,660` |
| `c6b_w6_cosets_emit` | `59,536,809,682` | int32_xor:232 int32_and:96 int32_subtract:84 int32_not_equal:28 int32_ucompare:8 int32_add:130 | 12 | 3200 | `3,325,249,894,359,064` |
| **TOTAL `preprocessing_core_constructor`** | | | | | **`99,942,725,987,623,574,622,539,550,877,162,462,326,601,870,344,030,683,010,770,595,459,975,539`** |
- **Addressed-memory terms** (organizer cost model `collision-gates-v3.json` l.6-14: a data-dependent read costs `3 w (M - 1)`, a write `2 (M - 1) + 3 w M`, `M` = number of aligned `256`-bit words of the array, `w` = bits of the access), billed on top of the operation counts of the rows above, per execution of the stage: `c0`: `1,094` g per iteration (writes of the fiber tables `F_12`, `F_11`, `F_10`, `F_6` at the data-dependent counters); `c2`, `c3`, `c4` (carry DP): `524,113,664` g per call = `992` reads of the `96`-byte table `CEQ_LUT` (`M = 4`, `w = 8`: `72` g), `4,096` writes and `4,096` reads of the `4,096`-word root buffer (`M = 512`, `w = 32`: `50,174` g per write, `49,056` g per read) and at most `135,168` pushes and pops of the three `128`-word DFS stacks (`M = 2`, `w = 32`: `194` g per write, `96` g per read); `c6a`: `576` g (writes of the `6`-word list of active bits). Arrays whose index is a loop counter of a fixed schedule or a constant (the state arrays `ST_*`, `K40_C`, the `dp` and `valid` rows, the output literals) are read and written at fixed addresses, i.e. by wiring. These terms are an upper count (every root buffer slot is read and written) and move `time_log2` by `about 1e-5 bit`.
- The constructor finds a core with probability `0.99` (the degree-of-freedom surplus of premise `H2` gives the expected number of cores; the cap-abort loss is inside `p_win`), and it is exhibited as source and capped: every output is checked with `r40_core_check` and `r40_derive`.
- **Charge:** the constructor that outputs the `47` core literals of Appendix A runs under a hard step cap and is charged once in `B_total` as `B_pre = 99,942,725,987,623,574,622,539,550,877,162,462,326,601,870,344,030,683,010,770,595,459,975,539` gates (`preprocessing_log2 = 235.8561`); its output is `188` B of non-uniform advice (`nonuniform_advice_log2_bytes = 7.5546`). The constructor source and its cap rows are exhibited in this appendix; the verification code `r40_core_check` / `r40_derive` has a known-answer test (`300 / 300`). No run of the constructor and no output core exists, so the literals of Appendix A are not claimed to be its output.
- **Appendix C constructor source (freestanding C99, static arrays, no heap; `29,098 B`, SHA-256 `db9cef3ddf32df3f302e3563504b71be97b81d159f4348950c8257a6f49c6d8a`):** the stage driver whose stages and hard caps are the rows of the stage table above (`CAP_C1_256` .. `CAP_C6B_U64` of the source equal the `count` column). Origin: the source of `29,512 B` with SHA-256 `53d328b30a1c940e86d035d1c856538c500e1d015d59ce3b0a3156551372a753`; the text below differs from it in the header comment and in the constants `CAP_C1_256` .. `CAP_C6B_U64`, which are set from the bounds below; it runs `r40_core_check_c` and `r40_derive_c` (the functions of the verification code below, same text) on every candidate core before emitting the `47` literals.
```c
/* appC_d1_constructor_k4096_live221_v2.c (origin SHA-256 53d328b30a1c940e86d035d1c856538c500e1d015d59ce3b0a3156551372a753): freestanding C99 Variant-D1 bounded core constructor (221-bit S_17 draw: 8 modes x 2^218 states, carry DP with a 4096-root buffer).
 * Static .bss holds three 16 KiB root buffers and about 1 KiB of state; no heap. Caps CAP_C1_256 .. CAP_C6B_U64: CAP_C1 = ceil(4.60518 / p_trial), p_trial = 2^-217.6617 x R2 x R3 x R4
 * (R_k = one-sided 99.5% lower bound of the mean number of roots per carry-DP call of stage C_k, measured); later caps = 2 x expected executions + 1. */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u64 w0, w1, w2, w3; } u256c_t;
extern void independent_uniform_random256(u256c_t *out);

#define CTOR_NOINLINE static __attribute__((noinline))
#define CTOR_EXPORT   __attribute__((noinline))

#define D1_DK          0x0007f03fu
#define D1_NDK         0xfff80fc1u
#define D1_M4          0x00081041u
#define D1_MA          0x224d1071u
#define D1_MA_ABSORB   0x22450030u
#define D1_FREE_A      0xddb2ef8eu
#define D1_ME          0x22451011u
#define D1_FREE_E      0xddbaefeeu
#define D1_WL16        0xe1f3f82eu
#define D1_WR16        0xe1ec07efu
#define D1_WL15        0x0b29e982u
#define D1_WR15        0x091a6982u
#define D1_WL14        0xba19033du
#define D1_WR14        0x99daf3c1u
#define D1_DW13        0xffffeefeu
#define D1_DW12        0xffc07e02u
#define D1_DW11        0xfff8586fu
#define D1_DW10        0x50008b57u
#define D1_DW9         0x7a117266u
#define D1_DW6         0x020f8000u
#define D1_DW4         0x00001102u

#define D1_DS0_13_TGT  0x003f81feu
#define D1_DS0_12_TGT  0x09ef0990u
#define D1_DS0_11_TGT  0xafff74a9u
#define D1_DS0_10_TGT  0x85f67dd9u
#define D1_DS0_6_TGT   0x203e0f7cu
#define D1_DS0_4_TGT   0x003f81feu
#define D1_MAX_ROOTS   4096

static const u256c_t CAP_C1_256 = {
    0x4ce54ab14b2cafd1ULL, 0x7836d1240f21b454ULL, 0xbdcd6bc4020ca338ULL, 0x000000001f500d58ULL
};
static const u256c_t CAP_C2_256 = {
    0x1e4368a899ca9563ULL, 0x04194670f06da248ULL, 0x3ea01ab17b9ad788ULL, 0x0000000000000000ULL
};
static const u256c_t CAP_C3_256 = {
    0x4808992fb0f8bc01ULL, 0x26eddc0ad795becfULL, 0x00000000eb273344ULL, 0x0000000000000000ULL
};
static const u256c_t CAP_C4_256 = {
    0x79ded8ef14a80a6aULL, 0x46ac968ff4fc5091ULL, 0x0000000000000006ULL, 0x0000000000000000ULL
};
static const u256c_t CAP_C5A_256 = {
    0xe41ff2ae279a21ccULL, 0x000000af6f4fab2cULL, 0x0000000000000000ULL, 0x0000000000000000ULL
};
static const u256c_t CAP_C5B_256 = {
    0xd724ea2f39d974daULL, 0x0000006ee55cf68cULL, 0x0000000000000000ULL, 0x0000000000000000ULL
};
static const u256c_t CAP_C6A_256 = {
    0xdcab9ed19ae49d46ULL, 0x000000000000000dULL, 0x0000000000000000ULL, 0x0000000000000000ULL
};
static const u64 CAP_C6B_U64 = 59536809682ULL;

static const u32 K40_C[40] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u
};

static inline u32 rr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 S0_f(u32 x) { return rr32(x, 2u) ^ rr32(x, 13u) ^ rr32(x, 22u); }
static inline u32 S1_f(u32 x) { return rr32(x, 6u) ^ rr32(x, 11u) ^ rr32(x, 25u); }
static inline u32 s0_f(u32 x) { return rr32(x, 7u) ^ rr32(x, 18u) ^ (x >> 3u); }
static inline u32 CH_f(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
static inline u32 MAJ_f(u32 a, u32 b, u32 c) { return (a & (b ^ c)) ^ (b & c); }

static inline u256c_t u256c_zero(void) { u256c_t z = {0ULL, 0ULL, 0ULL, 0ULL}; return z; }
static inline u256c_t u256c_inc(u256c_t a) {
    u64 s0 = a.w0 + 1ULL, c0 = (u64)(s0 < a.w0);
    u64 s1 = a.w1 + c0,   c1 = (u64)(s1 < a.w1);
    u64 s2 = a.w2 + c1,   c2 = (u64)(s2 < a.w2);
    u64 s3 = a.w3 + c2;
    u256c_t r = {s0, s1, s2, s3};
    return r;
}
static inline int u256c_lt(u256c_t a, u256c_t b) {
    if (a.w3 != b.w3) return a.w3 < b.w3;
    if (a.w2 != b.w2) return a.w2 < b.w2;
    if (a.w1 != b.w1) return a.w1 < b.w1;
    return a.w0 < b.w0;
}

/* Static .bss (50.1 KiB << 1 MiB, 0 B heap, 0 data-dependent tables in C1!) */
static u8  CEQ_LUT[6][16];
static u32 F12_ARR[8], F11_ARR[16], F10_ARR[64], F6_COSETS[8];
static u8  F6_HAS[8];
static u32 F12_N, F11_N, F10_N, F13_ONE, F4_ONE;
static u256c_t CNT_C1, CNT_C2, CNT_C3, CNT_C4, CNT_C5A, CNT_C5B, CNT_C6A;
static u64 CNT_C6B;

static u32 ST_AL[18], ST_AR[18], ST_EL[18], ST_ER[18];
static u32 ST_WL[17], ST_WR[17];
static u32 ROOTS_C2[D1_MAX_ROOTS], ROOTS_C3[D1_MAX_ROOTS], ROOTS_C4[D1_MAX_ROOTS];

typedef struct {
    u32 a4, a3, a2, a1, e6L, e6R, e5L, e5R, t1_3, a3_s0a2, a2_s0a1, dch6_tgt, dch5_tgt, w6_base, w4_base;
} r40_consts_c_t;

static void step40_c(u32 s[8], u32 w, u32 r) {
    u32 t1 = s[7] + S1_f(s[4]) + CH_f(s[4], s[5], s[6]) + K40_C[r] + w;
    u32 t2 = S0_f(s[0]) + MAJ_f(s[0], s[1], s[2]);
    s[7] = s[6]; s[6] = s[5]; s[5] = s[4]; s[4] = s[3] + t1;
    s[3] = s[2]; s[2] = s[1]; s[1] = s[0]; s[0] = t1 + t2;
}

static int r40_core_check_c(const u32 s8L[8], const u32 s8R[8], const u32 WL[9], const u32 WR[9]) {
    u32 L[8], R[8], i;
    for (i = 0u; i < 8u; i++) { L[i] = s8L[i]; R[i] = s8R[i]; }
    for (i = 0u; i < 9u; i++) { step40_c(L, WL[i], 8u + i); step40_c(R, WR[i], 8u + i); }
    if ((L[0] != R[0]) || (L[1] != R[1]) || (L[3] != R[3])) return 1;
    if ((L[4] != R[4]) || (L[5] != R[5]) || (L[7] != R[7])) return 2;
    if ((u32)((R[2] - L[2]) + (R[6] - L[6])) != 0u) return 3;
    return 0;
}

static int r40_derive_c(const u32 s8L[8], const u32 s8R[8], u32 dw4, u32 dw6, r40_consts_c_t *o) {
    u32 aL[4], aR[4], t1L[4], t1R[4], k, i;
    for (k = 0u; k < 2u; k++) {
        const u32 *s = k ? s8R : s8L; u32 *a = k ? aR : aL, *t = k ? t1R : t1L;
        u32 a8 = s[0], a7 = s[1], a6 = s[2], a5 = s[3], e8 = s[4], e7 = s[5], e6 = s[6], e5 = s[7];
        t[3] = a8 - S0_f(a7) - MAJ_f(a7, a6, a5); a[0] = e8 - t[3];
        t[2] = a7 - S0_f(a6) - MAJ_f(a6, a5, a[0]); a[1] = e7 - t[2];
        t[1] = a6 - S0_f(a5) - MAJ_f(a5, a[0], a[1]); a[2] = e6 - t[1];
        t[0] = a5 - S0_f(a[0]) - MAJ_f(a[0], a[1], a[2]); a[3] = e5 - t[0];
    }
    for (i = 0u; i < 4u; i++) if (aL[i] != aR[i]) return 1;
    if ((u32)((t1R[3] - S1_f(s8R[5]) - CH_f(s8R[5], s8R[6], s8R[7])) -
              (t1L[3] - S1_f(s8L[5]) - CH_f(s8L[5], s8L[6], s8L[7]))) != 0u) return 2;
    if ((u32)(t1R[0] - t1L[0]) != dw4) return 3;
    o->a4 = aL[0]; o->a3 = aL[1]; o->a2 = aL[2]; o->a1 = aL[3];
    o->e6L = s8L[6]; o->e6R = s8R[6]; o->e5L = s8L[7]; o->e5R = s8R[7];
    o->t1_3 = aL[0] - S0_f(aL[1]) - MAJ_f(aL[1], aL[2], aL[3]);
    o->a3_s0a2 = aL[1] - S0_f(aL[2]); o->a2_s0a1 = aL[2] - S0_f(aL[3]);
    o->dch6_tgt = (t1R[2] - S1_f(s8R[6])) - (t1L[2] - S1_f(s8L[6])) - dw6;
    o->dch5_tgt = (t1R[1] - S1_f(s8R[7])) - (t1L[1] - S1_f(s8L[7]));
    o->w6_base = t1L[2] - S1_f(s8L[6]) - K40_C[6]; o->w4_base = t1L[0] - K40_C[4];
    return 0;
}

typedef struct {
    u32 a1p, a1q, a2p, a2q, e1p, e1q, e2p, e2q, CA1, CA2d, CE1, CE2d, rhs;
} LsbEqC;

static u32 ctz64_c(u64 x) {
    u32 n = 0u;
    while (((x >> n) & 1ULL) == 0ULL && n < 63u) n++;
    return n;
}

static int lsb_solve_roots4096(const LsbEqC *eq, u32 out_w[D1_MAX_ROOTS]) {
    u64 dp[33], valid[33];
    u32 a1_mb_w = eq->a1p & eq->a1q, a1_mx_w = eq->a1p ^ eq->a1q;
    u32 a2_mb_w = eq->a2p & eq->a2q, a2_mx_w = eq->a2p ^ eq->a2q;
    u32 e1_cb_w = eq->e1p & eq->e1q, e1_ce_w = ~eq->e1p;
    u32 e2_cb_w = eq->e2p & eq->e2q, e2_ce_w = ~eq->e2p;
    u64 cur = 0ULL;
    {
        u32 ba1 = eq->CA1 & 1u, ba2 = eq->CA2d & 1u, be1 = eq->CE1 & 1u, be2 = eq->CE2d & 1u;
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
    dp[0] = 1ULL << 2u;
    dp[1] = cur;
    for (u32 b = 1u; b < 32u; b++) {
        u32 a1_mb = (a1_mb_w >> b) & 1u, a1_mx = (a1_mx_w >> b) & 1u;
        u32 a2_mb = (a2_mb_w >> b) & 1u, a2_mx = (a2_mx_w >> b) & 1u;
        u32 e1_cb = (e1_cb_w >> b) & 1u, e1_ce = (e1_ce_w >> b) & 1u;
        u32 e2_cb = (e2_cb_w >> b) & 1u, e2_ce = (e2_ce_w >> b) & 1u;
        u32 ba1b = (eq->CA1 >> b) & 1u, ba2b = (eq->CA2d >> b) & 1u;
        u32 be1b = (eq->CE1 >> b) & 1u, be2b = (eq->CE2d >> b) & 1u;
        int brb = (int)((eq->rhs >> b) & 1u);
        u64 nxt = 0ULL, tmp = cur;
        while (tmp) {
            u32 c4 = ctz64_c(tmp) >> 2u;
            u8 m_ceq = (u8)((cur >> (c4 << 2u)) & 0xFu);
            tmp &= ~(0xFULL << (c4 << 2u));
            u32 ca1 = (c4 >> 3u) & 1u, ca2 = (c4 >> 2u) & 1u;
            u32 ce1 = (c4 >> 1u) & 1u, ce2 = c4 & 1u;
            for (u32 u = 0u; u < 2u; u++) {
                u32 sa1 = ba1b + u + ca1, sa2 = ba2b + u + ca2;
                u32 se1 = be1b + u + ce1, se2 = be2b + u + ce2;
                int di = ((int)(a1_mb ^ (a1_mx & sa1)) + (int)(e2_cb ^ (e2_ce & se2))
                        - (int)(a2_mb ^ (a2_mx & sa2)) - (int)(e1_cb ^ (e1_ce & se1)) - brb) + 3;
                u8 nm = CEQ_LUT[di][m_ceq];
                if (nm) {
                    u32 nc4 = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
                    nxt |= ((u64)nm) << (nc4 << 2u);
                }
            }
        }
        if (!nxt) return 0;
        dp[b + 1u] = nxt;
        cur = nxt;
    }
    valid[32] = dp[32];
    for (int bi = 31; bi >= 0; bi--) {
        u32 b = (u32)bi;
        u32 a1p = (eq->a1p >> b) & 1u, a1q = (eq->a1q >> b) & 1u, a2p = (eq->a2p >> b) & 1u, a2q = (eq->a2q >> b) & 1u;
        u32 e1p = (eq->e1p >> b) & 1u, e1q = (eq->e1q >> b) & 1u, e2p = (eq->e2p >> b) & 1u, e2q = (eq->e2q >> b) & 1u;
        u32 ba1 = (eq->CA1 >> b) & 1u, ba2 = (eq->CA2d >> b) & 1u, be1 = (eq->CE1 >> b) & 1u, be2 = (eq->CE2d >> b) & 1u;
        int br = (int)((eq->rhs >> b) & 1u);
        u64 vb = 0ULL, tmp = dp[b], vn = valid[b + 1u];
        while (tmp) {
            u32 st = ctz64_c(tmp);
            tmp &= tmp - 1ULL;
            u32 c4 = st >> 2u;
            int ceq = (int)(st & 3u) - 2;
            u32 ca1 = (c4 >> 3u) & 1u, ca2 = (c4 >> 2u) & 1u, ce1 = (c4 >> 1u) & 1u, ce2 = c4 & 1u;
            for (u32 u = 0u; u < 2u; u++) {
                u32 sa1 = ba1 + u + ca1, sa2 = ba2 + u + ca2, se1 = be1 + u + ce1, se2 = be2 + u + ce2;
                int m1 = (int)((a1p & a1q) ^ ((a1p ^ a1q) & (sa1 & 1u)));
                int m2 = (int)((a2p & a2q) ^ ((a2p ^ a2q) & (sa2 & 1u)));
                int c1 = (int)((e1p & e1q) ^ ((1u ^ e1p) & (se1 & 1u)));
                int c2 = (int)((e2p & e2q) ^ ((1u ^ e2p) & (se2 & 1u)));
                int s = m1 + c2 - m2 - c1 - br + ceq;
                if (s & 1) continue;
                u32 nst = ((sa1 >> 1u) << 5u) | ((sa2 >> 1u) << 4u) | ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (u32)((s >> 1) + 2);
                if (vn & (1ULL << nst)) { vb |= (1ULL << st); break; }
            }
        }
        valid[b] = vb;
    }
    if (!(valid[0] & (1ULL << 2u))) return 0;
    u32 stk_b[128], stk_st[128], stk_u[128];
    int sp = 0, n_out = 0;
    stk_b[sp] = 0u; stk_st[sp] = 2u; stk_u[sp] = 0u; sp++;
    while (sp > 0 && n_out < D1_MAX_ROOTS) {
        sp--;
        u32 b = stk_b[sp], st = stk_st[sp], u_acc = stk_u[sp];
        if (b == 32u) { out_w[n_out++] = 0u - u_acc; continue; }
        u32 a1p = (eq->a1p >> b) & 1u, a1q = (eq->a1q >> b) & 1u, a2p = (eq->a2p >> b) & 1u, a2q = (eq->a2q >> b) & 1u;
        u32 e1p = (eq->e1p >> b) & 1u, e1q = (eq->e1q >> b) & 1u, e2p = (eq->e2p >> b) & 1u, e2q = (eq->e2q >> b) & 1u;
        u32 ba1 = (eq->CA1 >> b) & 1u, ba2 = (eq->CA2d >> b) & 1u, be1 = (eq->CE1 >> b) & 1u, be2 = (eq->CE2d >> b) & 1u;
        int br = (int)((eq->rhs >> b) & 1u), ceq = (int)(st & 3u) - 2;
        u32 c4 = st >> 2u;
        u32 ca1 = (c4 >> 3u) & 1u, ca2 = (c4 >> 2u) & 1u, ce1 = (c4 >> 1u) & 1u, ce2 = c4 & 1u;
        for (u32 u = 0u; u < 2u; u++) {
            u32 sa1 = ba1 + u + ca1, sa2 = ba2 + u + ca2, se1 = be1 + u + ce1, se2 = be2 + u + ce2;
            int m1 = (int)((a1p & a1q) ^ ((a1p ^ a1q) & (sa1 & 1u)));
            int m2 = (int)((a2p & a2q) ^ ((a2p ^ a2q) & (sa2 & 1u)));
            int c1 = (int)((e1p & e1q) ^ ((1u ^ e1p) & (se1 & 1u)));
            int c2 = (int)((e2p & e2q) ^ ((1u ^ e2p) & (se2 & 1u)));
            int s = m1 + c2 - m2 - c1 - br + ceq;
            if (s & 1) continue;
            u32 nst = ((sa1 >> 1u) << 5u) | ((sa2 >> 1u) << 4u) | ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (u32)((s >> 1) + 2);
            if ((valid[b + 1u] & (1ULL << nst)) && sp < 126) {
                stk_b[sp] = b + 1u; stk_st[sp] = nst; stk_u[sp] = u_acc | (u << b); sp++;
            }
        }
    }
    return n_out;
}

static inline u32 t1_at(const u32 *A, u32 r) {
    return A[r + 1u] - S0_f(A[r]) - MAJ_f(A[r], A[r - 1u], A[r - 2u]);
}

CTOR_NOINLINE void c0_setup_fiber_tables(void) {
    for (int di = 0; di < 6; di++) {
        int d = di - 3;
        for (int mask = 0; mask < 16; mask++) {
            u8 nm = 0u;
            for (int k = 0; k < 4; k++) {
                if (!(mask & (1 << k))) continue;
                int s = d + (k - 2);
                if ((s & 1) == 0) nm |= (u8)(1u << ((s >> 1) + 2));
            }
            CEQ_LUT[di][mask] = nm;
        }
    }
    F12_N = 0u; F11_N = 0u; F10_N = 0u;
    F13_ONE = 0x35016e0cu; F4_ONE = 0x7fc31dfbu;
    for (u32 c = 0u; c < 8u; c++) { F6_COSETS[c] = 0u; F6_HAS[c] = 0u; }
    for (u64 i = 0ULL; i < (1ULL << 32); i++) {
        u32 x = (u32)i, y0 = s0_f(x);
        if ((u32)(s0_f(x + D1_DW12) - y0) == D1_DS0_12_TGT && F12_N < 8u)  F12_ARR[F12_N++] = x;
        if ((u32)(s0_f(x + D1_DW11) - y0) == D1_DS0_11_TGT && F11_N < 16u) F11_ARR[F11_N++] = x;
        if ((u32)(s0_f(x + D1_DW10) - y0) == D1_DS0_10_TGT && F10_N < 64u) F10_ARR[F10_N++] = x;
        if ((u32)(s0_f(x + D1_DW6)  - y0) == D1_DS0_6_TGT) {
            u32 cid = ((x >> 1u) & 1u) | (((x >> 8u) & 1u) << 1u) | (((x >> 12u) & 1u) << 2u);
            if (!F6_HAS[cid]) { F6_HAS[cid] = 1u; F6_COSETS[cid] = x; }
        }
        if ((u32)(s0_f(x + D1_DW13) - y0) == D1_DS0_13_TGT) F13_ONE = x;
        if ((u32)(s0_f(x + D1_DW4)  - y0) == D1_DS0_4_TGT)  F4_ONE  = x;
    }
    CNT_C1 = u256c_zero(); CNT_C2 = u256c_zero(); CNT_C3 = u256c_zero(); CNT_C4 = u256c_zero();
    CNT_C5A = u256c_zero(); CNT_C5B = u256c_zero(); CNT_C6A = u256c_zero(); CNT_C6B = 0ULL;
}

CTOR_NOINLINE int c6b_w6_cosets_emit(u32 out_literals[47], int *cap_abort) {
    if (CNT_C6B >= CAP_C6B_U64) { *cap_abort = 1; return 0; }
    CNT_C6B++;
    u32 t1L6 = t1_at(ST_AL, 6u), t1L5 = t1_at(ST_AL, 5u), t1R5 = t1_at(ST_AR, 5u);
    u32 CE3_L = t1L6 - S1_f(ST_EL[6]) - CH_f(ST_EL[6], ST_EL[5], ST_EL[4]) - K40_C[6];
    u32 K_r5  = (t1R5 - t1L5) - (S1_f(ST_ER[5]) - S1_f(ST_EL[5]));
    for (u32 cid = 0u; cid < 8u; cid++) {
        if (!F6_HAS[cid]) continue;
        u32 w6L = F6_COSETS[cid], e3 = CE3_L - w6L;
        if ((u32)(CH_f(ST_ER[5], ST_EL[4], e3) - CH_f(ST_EL[5], ST_EL[4], e3)) != K_r5) continue;
        ST_WL[6] = w6L;     ST_WR[6] = w6L + D1_DW6;
        ST_WL[5] = 0u;      ST_WR[5] = 0u;
        ST_WL[4] = F4_ONE;  ST_WR[4] = F4_ONE + D1_DW4;
        ST_EL[3] = ST_ER[3] = e3;
        ST_EL[2] = t1L5 - S1_f(ST_EL[5]) - CH_f(ST_EL[5], ST_EL[4], e3) - K40_C[5];
        ST_ER[2] = t1R5 - S1_f(ST_ER[5]) - CH_f(ST_ER[5], ST_ER[4], e3) - K40_C[5];
        u32 t1L4 = t1_at(ST_AL, 4u), t1R4 = t1_at(ST_AR, 4u);
        ST_EL[1] = t1L4 - S1_f(ST_EL[4]) - CH_f(ST_EL[4], e3, ST_EL[2]) - K40_C[4] - ST_WL[4];
        ST_ER[1] = t1R4 - S1_f(ST_ER[4]) - CH_f(ST_ER[4], e3, ST_ER[2]) - K40_C[4] - ST_WR[4];
        if (ST_EL[2] != ST_ER[2] || ST_EL[1] != ST_ER[1]) continue;

        u32 s8L[8] = {ST_AL[8], ST_AL[7], ST_AL[6], ST_AL[5], ST_EL[8], ST_EL[7], ST_EL[6], ST_EL[5]};
        u32 s8R[8] = {ST_AR[8], ST_AR[7], ST_AR[6], ST_AR[5], ST_ER[8], ST_ER[7], ST_ER[6], ST_ER[5]};
        r40_consts_c_t cst;
        if (r40_core_check_c(s8L, s8R, &ST_WL[8], &ST_WR[8]) != 0) continue;
        if (r40_derive_c(s8L, s8R, D1_DW4, D1_DW6, &cst) != 0) continue;

        out_literals[0]  = cst.a1;                          out_literals[1]  = cst.a2;
        out_literals[2]  = cst.a3;                          out_literals[3]  = cst.a4;
        out_literals[4]  = cst.a1 ^ cst.a2;                 out_literals[5]  = cst.e5L;
        out_literals[6]  = cst.e5R;                         out_literals[7]  = cst.e6L;
        out_literals[8]  = cst.e6R;                         out_literals[9]  = cst.e6L & cst.e5L;
        out_literals[10] = ~cst.e6L;                        out_literals[11] = cst.e6R & cst.e5R;
        out_literals[12] = ~cst.e6R;                        out_literals[13] = cst.t1_3;
        out_literals[14] = cst.a3_s0a2;                     out_literals[15] = cst.w6_base;
        out_literals[16] = cst.dch6_tgt;                    out_literals[17] = cst.dch5_tgt;
        out_literals[18] = D1_DW4;                          out_literals[19] = 0u;
        out_literals[20] = D1_DW6;                          out_literals[21] = 0u;
        out_literals[22] = D1_DS0_6_TGT;
        for (u32 r = 8u; r <= 15u; r++) {
            out_literals[23u + 2u * (r - 8u)] = ST_WL[r];
            out_literals[24u + 2u * (r - 8u)] = ST_WR[r];
        }
        for (u32 i = 0u; i < 8u; i++) out_literals[39u + i] = s8L[i];
        return 1;
    }
    return 0;
}

CTOR_NOINLINE int c6a_w7_cosets(u32 out_literals[47], int *cap_abort) {
    if (!u256c_lt(CNT_C6A, CAP_C6A_256)) { *cap_abort = 1; return 0; }
    CNT_C6A = u256c_inc(CNT_C6A);
    u32 t1L7 = t1_at(ST_AL, 7u), t1L6 = t1_at(ST_AL, 6u), t1R6 = t1_at(ST_AR, 6u);
    u32 CE4_L = t1L7 - S1_f(ST_EL[7]) - CH_f(ST_EL[7], ST_EL[6], ST_EL[5]) - K40_C[7];
    u32 K_r6  = (t1R6 - t1L6) - (S1_f(ST_ER[6]) - S1_f(ST_EL[6])) - D1_DW6;
    u32 act   = ST_EL[6] ^ ST_ER[6], bpos[6], nb = 0u;
    for (u32 b = 0u; b < 32u && nb < 6u; b++) if ((act >> b) & 1u) bpos[nb++] = b;
    for (u32 m = 0u; m < (1u << nb); m++) {
        u32 e4 = 0u;
        for (u32 k = 0u; k < nb; k++) if ((m >> k) & 1u) e4 |= (1u << bpos[k]);
        if ((u32)(CH_f(ST_ER[6], ST_ER[5], e4) - CH_f(ST_EL[6], ST_EL[5], e4)) != K_r6) continue;
        ST_WL[7] = ST_WR[7] = CE4_L - e4;
        ST_EL[4] = ST_ER[4] = e4;
        if (c6b_w6_cosets_emit(out_literals, cap_abort)) return 1;
        if (*cap_abort) return 0;
    }
    return 0;
}

CTOR_NOINLINE int c5b_w8_scan_2p32(u32 dw8, u32 out_literals[47], int *cap_abort) {
    if (!u256c_lt(CNT_C5B, CAP_C5B_256)) { *cap_abort = 1; return 0; }
    CNT_C5B = u256c_inc(CNT_C5B);
    u32 t1L8 = t1_at(ST_AL, 8u), t1R8 = t1_at(ST_AR, 8u);
    u32 t1L7 = t1_at(ST_AL, 7u), t1R7 = t1_at(ST_AR, 7u);
    u32 t1L4 = t1_at(ST_AL, 4u), t1R4 = t1_at(ST_AR, 4u);
    u32 CE5_L = t1L8 - S1_f(ST_EL[8]) - CH_f(ST_EL[8], ST_EL[7], ST_EL[6]) - K40_C[8];
    u32 CE5_R = t1R8 - S1_f(ST_ER[8]) - CH_f(ST_ER[8], ST_ER[7], ST_ER[6]) - K40_C[8];
    u32 K_r7  = (t1R7 - t1L7) - (S1_f(ST_ER[7]) - S1_f(ST_EL[7]));
    for (u64 i = 0ULL; i < (1ULL << 32); i++) {
        u32 w8L = (u32)i, w8R = w8L + dw8;
        if ((u32)(s0_f(w8R) - s0_f(w8L)) != D1_DK) continue;
        u32 e5L = CE5_L - w8L;
        if ((e5L & D1_DW4) != 0u) continue;
        u32 e5R = CE5_R - w8R;
        if ((u32)(CH_f(ST_ER[7], ST_ER[6], e5R) - CH_f(ST_EL[7], ST_EL[6], e5L)) != K_r7) continue;
        ST_WL[8] = w8L; ST_WR[8] = w8R;
        ST_EL[5] = e5L; ST_ER[5] = e5R;
        ST_AL[1] = e5L - t1L4; ST_AR[1] = e5R - t1R4;
        if (ST_AL[1] != ST_AR[1]) continue;
        if (c6a_w7_cosets(out_literals, cap_abort)) return 1;
        if (*cap_abort) return 0;
    }
    return 0;
}

CTOR_NOINLINE int c5a_w9_scan_2p32(u32 out_literals[47], int *cap_abort) {
    if (!u256c_lt(CNT_C5A, CAP_C5A_256)) { *cap_abort = 1; return 0; }
    CNT_C5A = u256c_inc(CNT_C5A);
    u32 t1L9 = t1_at(ST_AL, 9u), t1R9 = t1_at(ST_AR, 9u);
    u32 t1L8 = t1_at(ST_AL, 8u), t1R8 = t1_at(ST_AR, 8u);
    u32 t1L5 = t1_at(ST_AL, 5u), t1R5 = t1_at(ST_AR, 5u);
    u32 CE6_L = t1L9 - S1_f(ST_EL[9]) - CH_f(ST_EL[9], ST_EL[8], ST_EL[7]) - K40_C[9];
    u32 CE6_R = t1R9 - S1_f(ST_ER[9]) - CH_f(ST_ER[9], ST_ER[8], ST_ER[7]) - K40_C[9];
    u32 K_r8  = (t1R8 - t1L8) - (S1_f(ST_ER[8]) - S1_f(ST_EL[8])) - D1_DW4;
    for (u64 i = 0ULL; i < (1ULL << 32); i++) {
        u32 w9L = (u32)i, w9R = w9L + D1_DW9;
        u32 dw8 = 0u - (s0_f(w9R) - s0_f(w9L));
        u32 e6L = CE6_L - w9L, e6R = CE6_R - w9R;
        if ((u32)((CH_f(ST_ER[8], ST_ER[7], e6R) - CH_f(ST_EL[8], ST_EL[7], e6L)) + dw8) != K_r8) continue;
        ST_WL[9] = w9L; ST_WR[9] = w9R;
        ST_EL[6] = e6L; ST_ER[6] = e6R;
        ST_AL[2] = e6L - t1L5; ST_AR[2] = e6R - t1R5;
        if (ST_AL[2] != ST_AR[2]) continue;
        if (c5b_w8_scan_2p32(dw8, out_literals, cap_abort)) return 1;
        if (*cap_abort) return 0;
    }
    return 0;
}

CTOR_NOINLINE int c4_eq10_w10_carry_dp(u32 out_literals[47], int *cap_abort) {
    if (!u256c_lt(CNT_C4, CAP_C4_256)) { *cap_abort = 1; return 0; }
    CNT_C4 = u256c_inc(CNT_C4);
    u32 t1L10 = t1_at(ST_AL, 10u), t1R10 = t1_at(ST_AR, 10u);
    u32 t1L9  = t1_at(ST_AL, 9u),  t1R9  = t1_at(ST_AR, 9u);
    u32 t1L6  = t1_at(ST_AL, 6u),  t1R6  = t1_at(ST_AR, 6u);
    u32 CE7_L = t1L10 - S1_f(ST_EL[10]) - CH_f(ST_EL[10], ST_EL[9], ST_EL[8]) - K40_C[10];
    u32 CE7_R = t1R10 - S1_f(ST_ER[10]) - CH_f(ST_ER[10], ST_ER[9], ST_ER[8]) - K40_C[10];
    u32 rhs10 = ((ST_AL[6] - ST_AR[6]) - (S0_f(ST_AL[5]) - S0_f(ST_AR[5])))
              - ((t1L9 - t1R9) - (S1_f(ST_EL[9]) - S1_f(ST_ER[9])) + D1_DW9);
    LsbEqC eq10 = {
        ST_AL[5], ST_AL[4], ST_AR[5], ST_AR[4], ST_EL[9], ST_EL[8], ST_ER[9], ST_ER[8],
        CE7_L - t1L6, CE7_R - t1R6 - D1_DW10, CE7_L, CE7_R - D1_DW10, rhs10
    };
    int nr = lsb_solve_roots4096(&eq10, ROOTS_C4);
    for (int i = 0; i < nr; i++) {
        u32 w10L = ROOTS_C4[i], w10R = w10L + D1_DW10;
        if ((u32)(s0_f(w10R) - s0_f(w10L)) != D1_DS0_10_TGT) continue;
        ST_WL[10] = w10L; ST_WR[10] = w10R;
        ST_EL[7]  = CE7_L - w10L; ST_ER[7] = CE7_R - w10R;
        ST_AL[3]  = ST_EL[7] - t1L6; ST_AR[3] = ST_ER[7] - t1R6;
        if (ST_AL[3] != ST_AR[3]) continue;
        if (c5a_w9_scan_2p32(out_literals, cap_abort)) return 1;
        if (*cap_abort) return 0;
    }
    return 0;
}

CTOR_NOINLINE int c3_eq11_w11_carry_dp(u32 out_literals[47], int *cap_abort) {
    if (!u256c_lt(CNT_C3, CAP_C3_256)) { *cap_abort = 1; return 0; }
    CNT_C3 = u256c_inc(CNT_C3);
    u32 t1L11 = t1_at(ST_AL, 11u), t1R11 = t1_at(ST_AR, 11u);
    u32 t1L10 = t1_at(ST_AL, 10u), t1R10 = t1_at(ST_AR, 10u);
    u32 t1L7  = t1_at(ST_AL, 7u),  t1R7  = t1_at(ST_AR, 7u);
    u32 CE8_L = t1L11 - S1_f(ST_EL[11]) - CH_f(ST_EL[11], ST_EL[10], ST_EL[9]) - K40_C[11];
    u32 CE8_R = t1R11 - S1_f(ST_ER[11]) - CH_f(ST_ER[11], ST_ER[10], ST_ER[9]) - K40_C[11];
    u32 rhs11 = ((ST_AL[7] - ST_AR[7]) - (S0_f(ST_AL[6]) - S0_f(ST_AR[6])))
              - ((t1L10 - t1R10) - (S1_f(ST_EL[10]) - S1_f(ST_ER[10])) + D1_DW10);
    LsbEqC eq11 = {
        ST_AL[6], ST_AL[5], ST_AR[6], ST_AR[5], ST_EL[10], ST_EL[9], ST_ER[10], ST_ER[9],
        CE8_L - t1L7, CE8_R - t1R7 - D1_DW11, CE8_L, CE8_R - D1_DW11, rhs11
    };
    int nr = lsb_solve_roots4096(&eq11, ROOTS_C3);
    for (int i = 0; i < nr; i++) {
        u32 w11L = ROOTS_C3[i], w11R = w11L + D1_DW11;
        if ((u32)(s0_f(w11R) - s0_f(w11L)) != D1_DS0_11_TGT) continue;
        ST_WL[11] = w11L; ST_WR[11] = w11R;
        ST_EL[8]  = CE8_L - w11L; ST_ER[8] = CE8_R - w11R;
        ST_AL[4]  = ST_EL[8] - t1L7; ST_AR[4] = ST_ER[8] - t1R7;
        if (ST_AL[4] != ST_AR[4]) continue;
        if (c4_eq10_w10_carry_dp(out_literals, cap_abort)) return 1;
        if (*cap_abort) return 0;
    }
    return 0;
}

CTOR_NOINLINE int c2_eq12_w12_carry_dp(u32 out_literals[47], int *cap_abort) {
    if (!u256c_lt(CNT_C2, CAP_C2_256)) { *cap_abort = 1; return 0; }
    CNT_C2 = u256c_inc(CNT_C2);
    u32 t1L12 = t1_at(ST_AL, 12u), t1R12 = t1_at(ST_AR, 12u);
    u32 t1L11 = t1_at(ST_AL, 11u), t1R11 = t1_at(ST_AR, 11u);
    u32 t1L8  = t1_at(ST_AL, 8u),  t1R8  = t1_at(ST_AR, 8u);
    u32 CE9_L = t1L12 - S1_f(ST_EL[12]) - CH_f(ST_EL[12], ST_EL[11], ST_EL[10]) - K40_C[12];
    u32 CE9_R = t1R12 - S1_f(ST_ER[12]) - CH_f(ST_ER[12], ST_ER[11], ST_ER[10]) - K40_C[12];
    u32 rhs12 = ((ST_AL[8] - ST_AR[8]) - (S0_f(ST_AL[7]) - S0_f(ST_AR[7])))
              - ((t1L11 - t1R11) - (S1_f(ST_EL[11]) - S1_f(ST_ER[11])) + D1_DW11);
    LsbEqC eq12 = {
        ST_AL[7], ST_AL[6], ST_AR[7], ST_AR[6], ST_EL[11], ST_EL[10], ST_ER[11], ST_ER[10],
        CE9_L - t1L8, CE9_R - t1R8 - D1_DW12, CE9_L, CE9_R - D1_DW12, rhs12
    };
    int nr = lsb_solve_roots4096(&eq12, ROOTS_C2);
    for (int i = 0; i < nr; i++) {
        u32 w12L = ROOTS_C2[i], w12R = w12L + D1_DW12;
        if ((u32)(s0_f(w12R) - s0_f(w12L)) != D1_DS0_12_TGT) continue;
        ST_WL[12] = w12L; ST_WR[12] = w12R;
        ST_EL[9]  = CE9_L - w12L; ST_ER[9] = CE9_R - w12R;
        ST_AL[5]  = ST_EL[9] - t1L8; ST_AR[5] = ST_ER[9] - t1R8;
        if ((u32)(ST_AR[5] - ST_AL[5]) != D1_DW4) continue;
        if (c3_eq11_w11_carry_dp(out_literals, cap_abort)) return 1;
        if (*cap_abort) return 0;
    }
    return 0;
}

CTOR_NOINLINE int c1_s17_draw_invert_da5_test(u32 out_literals[47], int *cap_abort) {
    u256c_t rnd;
    independent_uniform_random256(&rnd);
    u32 A14   = (u32)rnd.w0;
    u32 E16   = (u32)(rnd.w0 >> 32u);
    u32 E14   = (u32)rnd.w1;
    u32 A17   = (u32)(rnd.w1 >> 32u);
    u32 u2_lo = (u32)rnd.w2;
    u32 u2_hi = (u32)(rnd.w2 >> 32u);
    /* Closed-form 8-mode live221 selector (0 array reads, 0 muxes; 3 disjoint bits {4,5,6} of u2_lo where D1_MA == 1!) */
    u32 m_tog = ((u2_lo & 0x10u) << 25u) | ((u2_lo & 0x20u) << 20u) | ((u2_lo & 0x40u) << 16u);
    u32 dA15  = 0x223d0ff1u - (m_tog << 1u);
    u32 dE15  = 0u - dA15;
    u32 A16   = (u2_lo & D1_FREE_A) | ((~A17) & D1_M4) | (A17 & D1_MA_ABSORB);
    u32 AL15  = (u2_hi & D1_FREE_A) | 0x00080040u | m_tog;
    u32 AR15  = AL15 + dA15;
    u32 EL15  = ((u32)rnd.w3          & D1_FREE_E) | (0x22411001u ^ m_tog);
    u32 ER15  = EL15 + dE15;
    u32 E17   = ((u32)(rnd.w3 >> 32u) & D1_FREE_E) | D1_ME;

    ST_WL[16] = D1_WL16; ST_WR[16] = D1_WR16;
    ST_WL[15] = D1_WL15; ST_WR[15] = D1_WR15;
    ST_WL[14] = D1_WL14; ST_WR[14] = D1_WR14;
    ST_WL[13] = F13_ONE; ST_WR[13] = F13_ONE + D1_DW13;

    ST_AL[17] = ST_AR[17] = A17;  ST_EL[17] = ST_ER[17] = E17;
    ST_AL[16] = ST_AR[16] = A16;  ST_EL[16] = ST_ER[16] = E16;
    ST_AL[15] = AL15;             ST_AR[15] = AR15;
    ST_EL[15] = EL15;             ST_ER[15] = ER15;
    ST_AL[14] = ST_AR[14] = A14;  ST_EL[14] = ST_ER[14] = E14;

    for (u32 r = 16u; r >= 13u; r--) {
        u32 t1L = t1_at(ST_AL, r), t1R = t1_at(ST_AR, r);
        ST_AL[r - 3u] = ST_EL[r + 1u] - t1L;
        ST_AR[r - 3u] = ST_ER[r + 1u] - t1R;
        ST_EL[r - 3u] = t1L - S1_f(ST_EL[r]) - CH_f(ST_EL[r], ST_EL[r - 1u], ST_EL[r - 2u]) - K40_C[r] - ST_WL[r];
        ST_ER[r - 3u] = t1R - S1_f(ST_ER[r]) - CH_f(ST_ER[r], ST_ER[r - 1u], ST_ER[r - 2u]) - K40_C[r] - ST_WR[r];
    }
    for (u32 r = 12u; r >= 9u; r--) {
        ST_AL[r - 3u] = ST_EL[r + 1u] - t1_at(ST_AL, r);
        ST_AR[r - 3u] = ST_ER[r + 1u] - t1_at(ST_AR, r);
    }
    u32 t1L12 = t1_at(ST_AL, 12u), t1R12 = t1_at(ST_AR, 12u);
    u32 t1L8  = t1_at(ST_AL, 8u),  t1R8  = t1_at(ST_AR, 8u);
    u32 dCE9  = (t1R12 - t1L12) - (S1_f(ST_ER[12]) - S1_f(ST_EL[12]))
              - (CH_f(ST_ER[12], ST_ER[11], ST_ER[10]) - CH_f(ST_EL[12], ST_EL[11], ST_EL[10]));
    u32 dA5   = (dCE9 - D1_DW12) - (t1R8 - t1L8);
    if (dA5 != D1_DW4) return 0;
    return c2_eq12_w12_carry_dp(out_literals, cap_abort);
}

CTOR_EXPORT int r40_construct_d1_core(u32 out_literals[47]) {
    int cap_abort = 0;
    c0_setup_fiber_tables();
    while (u256c_lt(CNT_C1, CAP_C1_256)) {
        CNT_C1 = u256c_inc(CNT_C1);
        if (c1_s17_draw_invert_da5_test(out_literals, &cap_abort)) return 1;
        if (cap_abort) return 3;
    }
    return 0;
}
```
- **Counter enforcement (line numbers of the Appendix C source above):** every stage has a counter, the cap constant it is tested against, the line of the test, the line of the increment, the line that sets the abort flag and the line of `return 3` of the top-level function.
| Stage | Function | Counter | Cap constant | Test line | Increment line | Abort-flag line | `return 3` line |
|---|---|---|---|---:|---:|---:|---:|
| C0 | `c0_setup_fiber_tables` | none (one execution) | `1` | - | - | - | `577` |
| C1 | `r40_construct_d1_core` | `CNT_C1` | `CAP_C1_256` | `574` | `575` | `572` | `577` |
| C2 | `c2_eq12_w12_carry_dp` | `CNT_C2` | `CAP_C2_256` | `493` | `494` | `493` | `577` |
| C3 | `c3_eq11_w11_carry_dp` | `CNT_C3` | `CAP_C3_256` | `465` | `466` | `465` | `577` |
| C4 | `c4_eq10_w10_carry_dp` | `CNT_C4` | `CAP_C4_256` | `437` | `438` | `437` | `577` |
| C5a | `c5a_w9_scan_2p32` | `CNT_C5A` | `CAP_C5A_256` | `413` | `414` | `413` | `577` |
| C5b | `c5b_w8_scan_2p32` | `CNT_C5B` | `CAP_C5B_256` | `387` | `388` | `387` | `577` |
| C6a | `c6a_w7_cosets` | `CNT_C6A` | `CAP_C6A_256` | `367` | `368` | `367` | `577` |
| C6b | `c6b_w6_cosets_emit` | `CNT_C6B` | `CAP_C6B_U64` | `318` | `319` | `318` | `577` |
- **Constructor accounting (what was counted, what is assumed):**
  - *Draw space:* stage `C1` maps `218` bits of one `256`-bit oracle word, plus `3` mode bits, injectively onto `S_17`: `A14, E16, E14, A17` (`32` bits each, `128`); `A16` (`21` free bits), `A15^L` (`21` free bits), `E15^L` (`24` free bits), `E17` (`24` free bits); the `3` mode bits `4, 5, 6` of the low word of the `A16`/`A15` oracle word (outside the free mask of `A16`) select one of `8` kernels `dA15 = 0x223d0ff1 - (m << 1)`, `dE15 = -dA15`, with `A15^R = A15^L + dA15`, `E15^R = E15^L + dE15` (so `dA15 + dE15 = 0`), and set the bits of `A15^L`, `E15^L` that the kernel needs. There are `8 x 2^218 = 2^221` distinct trials (no table is read: the draw is bit masks, `2` subtractions and `2` additions). `CAP_C1 = 2^220.969` is `2^0.031` below the space, and the expected number of cores among the `2^221` trials is `2^221 x 2^-218.7654 = 2^2.23`; the trials are fresh oracle draws, so `p_core` below is the probability that at least one of `CAP_C1` independent draws is a core. The Stage-4 entry rate of the drawn states was measured on constructor-drawn cores (Section 10, `H3`): Part A `6,166 / 12,800,000,000` on `64` cores (`64 / 64` live) and `76,631` hits in `8 x 2 x 10^10` trials over the `8` modes (`2^-20.99`). Every trial has `dA/dE[17,16,14] = 0` and `dA15 + dE15 = 0` by construction (`1,000,000` draws checked). The cost of an oracle draw: the symbol `independent_uniform_random256` is billed in the ledger row `owr_rand256` (Section 8.5) at the organizer value `0` gates; the masks and arithmetic that expand its bits are counted operations of `C1`, `2 G_WIN + CAP_C1` draws.
  - *Success of the constructor:* `p_core = 1 - exp(-CAP_C1 x p_trial) >= 1 - exp(-4.60518) > 0.99` with `p_trial = 2^-218.7654` = the product of the stage pass rates of the stage list (`2^-217.6617`: exact fibers, `C5a`, `C5b`, `C6a`, `C6b`) times `R2 x R3 x R4`, the one-sided `99.5%` lower bounds of the mean numbers of roots returned per carry-DP call (for `R2` and `R3` the smaller of this measurement and an independent run of `33,554,432` calls) on `C2`, `C3`, `C4` with a buffer of `4096` roots: `R2 >= 0.9198` (point `0.9387`), `R3 >= 0.7115` (point `0.8541`), `R4 >= 0.7110` (point `0.8735`). Measurement: `805,306,368` random `S_17` draws of the source of Appendix C run through the equations of `C2` (every call), `C3` (up to `32` sampled `C2` roots per solvable call, weighted by their number) and `C4` (`8` sampled `C3` roots per solvable `C3` call), `3,363,916` solvable `C2` instances, `96,336,232` `C3` and `1,866,016` `C4` instances; standard errors from `192` batch means; the instances are built exactly as the source builds them but without the `C1` test and without the fiber tests (assumed independent of them; a MODEL); a buffer of `8` roots would return only `0.03` roots per call, which is why the buffer is `4096`. `CAP_C1 = ceil(4.60518 / p_trial)`, so `lambda = CAP_C1 x p_trial = 4.60518 > ln 100` and `1 - p_core <= exp(-lambda) < 0.01`; the online target is therefore `0.39 / 0.99`.
  - *Operations:* every stage is priced at operation counts taken from this source text (rotations, shifts and constant masks are wiring; `S0`, `S1` = 2 xor; `CH` = 2 xor + and; `MAJ` = 2 xor + 2 and; add/sub as in Table 8.1B; `3 g` per written bit). `C1` is counted exactly: `30,307 g` per trial (no table read; the other arrays of the source are indexed by unrolled constants or are priced by their operations), against the planning figure `11,500 g` of the stage list; the stage list's other planning constants are replaced by counted upper bounds (`C2..C4` carry DP bounded by `267,232` transitions per call). `C1` is `> 99.999%` of `B_pre`.
  - *Executed here:* compilation `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -pedantic -c` (`0` warnings, `nm -u` = `independent_uniform_random256` only, `.text 16,440 B`, `.bss 50,112 B`, `0` heap); the carry-DP solver on `3,000` random synthetic equations (every returned root satisfies the equation; the planted root was among the returned roots in `2,839` of `3,000`); the caps of `C2..C6b` against `2 x` the expected executions of the model (all at least `1.5 x`); and the chain `C1..C6b` end to end on `256` planted instances (cores built forward with the differences of Appendix C, then run through `C1`, `C2`, `C3`, `C4`, `C5a`, `C5b`, `C6a`, `C6b`, `r40_core_check` and `r40_derive`): `C1` `256 / 256`; `C2` `225` recovered and `31` lost to the `4096`-root buffer (`256 / 256` accounted for); `C3` `180` recovered and `45` lost to the buffer (`225 / 225`); `C4` `124` recovered and `56` lost to the buffer (`180 / 180`); `C5a`, `C5b`, `C6a` and `C6b` `124 / 124`; `r40_core_check` `124 / 124`; `r40_derive` `124 / 124` with all Stage-4 constants equal to the planted ones (`124 / 124`); the cases lost to the buffer are the `4096`-root limit that is already inside `R2`, `R3`, `R4`. **Not executed:** the constructor at its cap (its expected work is `2^235.9` gates); no core witness for the literals of Appendix A is claimed.
- **Appendix C code (core verification and constant derivation; `4,234 B`, SHA-256 `8d6929238b69a3fa1280c5387fde1494122f8a91b843b6ca019274be84fcd432`):** `r40_core_check` replays rounds `8..16` of both lanes and tests the `S_17` entry structure; `r40_derive` computes the early-abort constants of Appendix A from `(S_8^L, S_8^R, dW_4, dW_6)` and checks `dS_4 = 0`, `dW_7 = 0`, `dT1_4 = dW_4`.
```c
/* appC_core_check.c: freestanding C99 core of the R40 bounded core constructor (Appendix C slot).
   r40_core_check(): replays rounds 8..16 of both lanes from (S_8^L, S_8^R) with the core words W_L/W_R[8..16] and verifies the Stage-4 entry
                     structure of S_17 (dA/dE[16,15,13] = 0, dA14 + dE14 = 0 mod 2^32).
   r40_derive():     derives the early-abort constants of Appendix A from (S_8^L, S_8^R, dW_4, dW_6) exactly as the Python reference
                     derive_early_abort_constants (dS_4 = 0 on A, dW_7 = 0, dT1_4 = dW_4 are checked and reported as error codes). */
typedef unsigned int u32;
static const u32 K40[40] = {0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u};
static u32 rr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static u32 S0(u32 x) { return rr(x, 2u) ^ rr(x, 13u) ^ rr(x, 22u); }
static u32 S1(u32 x) { return rr(x, 6u) ^ rr(x, 11u) ^ rr(x, 25u); }
static u32 CH(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
static u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b ^ c)) ^ (b & c); }
static void step(u32 s[8], u32 w, u32 r) {
    u32 t1 = s[7] + S1(s[4]) + CH(s[4], s[5], s[6]) + K40[r] + w, t2 = S0(s[0]) + MAJ(s[0], s[1], s[2]);
    s[7] = s[6]; s[6] = s[5]; s[5] = s[4]; s[4] = s[3] + t1; s[3] = s[2]; s[2] = s[1]; s[1] = s[0]; s[0] = t1 + t2;
}
/* state layout s[0..7] = (a, b, c, d, e, f, g, h). Returns 0 on success, nonzero codes: 1 = dA16 or dA15 or dA13 != 0, 2 = dE16/dE15/dE13 != 0, 3 = dA14 + dE14 != 0 */
int r40_core_check(const u32 s8L[8], const u32 s8R[8], const u32 WL[9], const u32 WR[9]) {
    u32 L[8], R[8], i;
    for (i = 0u; i < 8u; i++) { L[i] = s8L[i]; R[i] = s8R[i]; }
    for (i = 0u; i < 9u; i++) { step(L, WL[i], 8u + i); step(R, WR[i], 8u + i); }          /* rounds 8..16 -> S_17 */
    if ((L[0] != R[0]) || (L[1] != R[1]) || (L[3] != R[3])) return 1;                         /* dA16, dA15, dA13 */
    if ((L[4] != R[4]) || (L[5] != R[5]) || (L[7] != R[7])) return 2;                         /* dE16, dE15, dE13 */
    if ((u32)((R[2] - L[2]) + (R[6] - L[6])) != 0u) return 3;                                  /* dA14 + dE14 = 0 mod 2^32 */
    return 0;
}
typedef struct { u32 a4, a3, a2, a1, e6L, e6R, e5L, e5R, t1_3, a3_s0a2, a2_s0a1, dch6_tgt, dch5_tgt, w6_base, w4_base; } r40_consts_t;
/* s8 layout = (a8, a7, a6, a5, e8, e7, e6, e5) as in the Python reference. Returns 0 on success, 1 = dS_4 != 0 on A, 2 = dW_7 != 0, 3 = dT1_4 != dW_4 */
int r40_derive(const u32 s8L[8], const u32 s8R[8], u32 dw4, u32 dw6, r40_consts_t *o) {
    u32 aL[4], aR[4], t1L[4], t1R[4], k, i;
    for (k = 0u; k < 2u; k++) {
        const u32 *s = k ? s8R : s8L; u32 *a = k ? aR : aL, *t = k ? t1R : t1L;
        u32 a8 = s[0], a7 = s[1], a6 = s[2], a5 = s[3], e8 = s[4], e7 = s[5], e6 = s[6], e5 = s[7];
        t[3] = a8 - S0(a7) - MAJ(a7, a6, a5); a[0] = e8 - t[3];
        t[2] = a7 - S0(a6) - MAJ(a6, a5, a[0]); a[1] = e7 - t[2];
        t[1] = a6 - S0(a5) - MAJ(a5, a[0], a[1]); a[2] = e6 - t[1];
        t[0] = a5 - S0(a[0]) - MAJ(a[0], a[1], a[2]); a[3] = e5 - t[0];
    }
    for (i = 0u; i < 4u; i++) if (aL[i] != aR[i]) return 1;
    if ((u32)((t1R[3] - S1(s8R[5]) - CH(s8R[5], s8R[6], s8R[7])) - (t1L[3] - S1(s8L[5]) - CH(s8L[5], s8L[6], s8L[7]))) != 0u) return 2;
    if ((u32)(t1R[0] - t1L[0]) != dw4) return 3;
    o->a4 = aL[0]; o->a3 = aL[1]; o->a2 = aL[2]; o->a1 = aL[3];
    o->e6L = s8L[6]; o->e6R = s8R[6]; o->e5L = s8L[7]; o->e5R = s8R[7];
    o->t1_3 = aL[0] - S0(aL[1]) - MAJ(aL[1], aL[2], aL[3]);
    o->a3_s0a2 = aL[1] - S0(aL[2]); o->a2_s0a1 = aL[2] - S0(aL[3]);
    o->dch6_tgt = (t1R[2] - S1(s8R[6])) - (t1L[2] - S1(s8L[6])) - dw6;
    o->dch5_tgt = (t1R[1] - S1(s8R[7])) - (t1L[1] - S1(s8L[7]));
    o->w6_base = t1L[2] - S1(s8L[6]) - K40[6]; o->w4_base = t1L[0] - K40[4];
    return 0;
}
```
  - *Differences from the stage list:* `C1` draws `218` bits plus `3` mode bits (all eight words of `S_17`; no `LUT_E12` / `LUT_A12` tables and no data-dependent table read); the carry DP returns up to `4096` roots per call; the per-stage gate figures are counted, not the planning figures; the cap constants `CAP_C1_256` .. `CAP_C6B_U64` are set from the lower bounds above: `CAP_C1 = ceil(4.60518 / p_trial)`, every later cap is `2 x` the expected executions `+ 1`.
## Appendix B. Exhibited Online CFG / WE-Mux / Call-Frame Circuits (`appB_r40_s8float.c`)
- **Bytes:** `3,126` | **SHA-256:** `05db90cc05550f5e65abeb7d2ecfcee87b0ad325584cb7e1f7f418d794884571`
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
    return (ok && fsum == 246060ULL && 3ULL * 524291ULL == 1572873ULL &&
            3ULL * 142608352ULL == 427825056ULL) ? 0 : 3;
}
```
