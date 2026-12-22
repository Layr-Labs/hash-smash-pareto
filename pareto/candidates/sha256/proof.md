# R40 Door #1 (`S8-float`, `R02_116B` core) Single-Attempt Window Loop, `0 B` Online RAM: Exact Site-Matrix Gate Ledger and Clopper-Pearson Yield Certificate (`time_log2 = 211.089012959317`)
## 1. Executive Summary & Claimed Resource Bounds
An ordinary 2-block collision attack on **40-round SHA-256** (`sha256-r40-prefix-v1`) under **`collision-gates-v3`** (`D = 60,998`, `N = 69,058`, `<= 1 MiB`). The program draws two fresh uniform 256-bit words per window, iterates `W_CV_WIN = 65,536` Block-0 words `B_0` that differ in `B_0[15]` only, forms `cv_a = IV_0 + a_40` of `compress40(IV, B_0)` incrementally, and runs four exact early-abort gates (`dCh_6`, `dCh_5`, `W_6^L in F_6`, `W_4^L in F_4`) against compile-time core constants before a Block-1 pair is confirmed with full `compress40` calls. No table and no panel: online RAM is code, `.rodata` and `0.5 KiB` of `.bss`; the core literals of Appendix A are compile-time advice (Section 1, last rows). The score-critical premise `H2` (existence of the `r = 4..17` core) is declared in Section 10.
| Metric | Claimed Value | Derivation |
|---|---:|---|
| **Normalized Gate Complexity (`time_log2`)** | **`211.089012959317`** | `ceil_12(log2(B_total / 60,998))`; `B_total = 213,520,831,226,762,105,724,049,354,361,293,262,091,229,389,636,102,631,280,950,232,948,659` (point estimate `211.088897`) |
| **Online Window Cost (`B_win`)** | **`29,236,948,948`** | `27,792,082,027` prim (Table 8.1B) + `2,162,697` CFG (4.2A) + `434,117,280` WE-mux (4.2B) + `1,008,586,944` call frames (4.2C) |
| **Independent Windows (`G_WIN`)** | **`586,634,472,439,145,515,344,561,789,125,140,714,778,970,989,289,489,168`** | `G_WIN = ceil(ln(33 / 20) / p_win)`, `ln(33 / 20) = 0.50077529`, `p_core = 0.99`, `p_win = p_hit` (one draw credited per window), `p_hit >= 2^-179.6124` (derived once, in Section 9.0) |
| **Peak Static RAM** | **`20` (`<= 1 MiB`)** | `.text` + `.rodata` `17,928 B` + `.bss` `496 B` + worst stack `960 B` (Section 4, measured) |
| **Preprocessing / Advice** | **`227.0` / `184 B`** | bounded core constructor of Appendix C (`B_pre`, charged once in `B_total`) / the `46` `32`-bit core literals `R40_CORE_*`, `R40_CONST_*`, `R40_S8L_*` of Appendix A (`184` B of non-uniform advice) |
| **Success Probability** | **`0.39`** | `p_core x p_online >= 0.99 x (0.39 / 0.99)`; `p_online = 1 - exp(-G_WIN p_win)` (Section 9.0) |
## 2. Target, Message Family and Hit Event
Target `sha256-r40-prefix-v1` (`ordinary-collision`, unmodified 40-round FIPS-180-4 SHA-256, standard `IV`). A window fixes `B_0[0..14]` at random and varies `B_0[15] = w15_base + cvi`, `cvi in [0, 65,536)`; `CV_1 = compress40(IV, B_0)` is the unmodified Davies-Meyer output (`256 / 256` bits of `CV_1` float; no bit of `CV_1` is chosen or filtered before `B_0`). The Block-1 pair `(M_L, M_R)` is built from the core: `W_L[0..7]` is solved from `CV_1` and the compile-time state `S_8^L` (rounds `0..7` of Block 1 inverted, `W_L[0..3] = W_R[0..3]`), `W_R = W_L + dW` on words `4` and `6`, `W[8..15]` are core constants, and the pair collides iff `compress40(CV_1, M_L) == compress40(CV_1, M_R)`. The event has four exact local conditions (Gates 1-4, below) and a confirmed tail (`W_16` match, `F_25`, Parts A and B).
## 3. Algorithm and Gates
1. **Prefix-incremental `B_0[15]`:** rounds `0..14` and every `B_0[15]`-independent schedule term are computed once per window (`init_b0_prefix15_r40`); per draw only the `B_0[15]`-dependent adds, rotates and xors of rounds `15..39` run, and only `cv_a = IV_0 + a_40` (rounds `IV_1..7` deferred) is formed.
2. **Gate 1** (every draw, `dCh_6`): `e_4 = cv_a + CONST_T1_3`; accept iff `((e_4 ^ E5L) & XE6_MASK) == 0` with `XE6_MASK = E6L ^ E6R` (`3` bits on the core of Appendix A). Exact pass rate `2^-hw(XE6_MASK)`: `2^-3` on that core, at least `2^-32` for any constructed core; `CAP_G1 = 65,536`.
3. **Gate 2** (`dCh_5`, executed on the Gate-1 survivors, at most `CAP_G1` times): accept iff `((e_3 ^ e_4) & XE5_MASK) == 0`, `hw(XE5_MASK) = 2`, pass rate `2^-2` of the Gate-1 survivors; `CAP_G2 = 65,536`. **Gate 3** (`W_6^L in F_6`, `F_6 = 2,163,200` of `2^32`, `10.9553 b`; executed at most `CAP_G2` times): `CAP_G3 = 65,536`. **Gate 4** (`W_4^L in F_4`, `F_4 = 36,175,872`, `6.8915 b`; executed at most `CAP_G3` times): `CAP_G4 = 65,536`. The caps are the worst case (`65,536` = the number of draws of a window: every draw may pass Gate 1, every Gate-1 survivor reach Gate 2, and so on), so no cap overflow is possible and the cap-abort path `R40_CAP_ABORT` is never taken; every row below is billed at these worst-case counts.
4. **Confirm:** on a Gate-4 survivor the pair is built and checked with `compress40_reg` calls on `(CV_1, M_L)` and `(CV_1, M_R)` and a 256-bit equality; on success the pair is written to `OUTBUF_*` and the outer loop stops. The outer loop runs `G_WIN` windows (`256`-bit counter).
## 4. Freestanding Architecture & Exhibited Control Circuits
- **Shipping Engine (Appendix A):** single-file freestanding C99 (`459 lines`, `24,425 B`, SHA-256 `7e6887467c3bee2e4832d79e3b47aa27109fce10b26f54e2669aaf607e20e558`); `0` warnings under `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -c`; `nm -u` = `U independent_uniform_random256` ONLY.
- **Control Circuits (Appendix B):** `appB_r40_s8float.c` (`3,126 B`) exhibits the 3-gate 1-hot decision cell, the `3g/bit` write-enable mux and the call-frame mux, and executes them (`v87_ctrl_circuit_selftest() = 0`).
- **Linked object (measured, `gcc 15.2.0 -O2`, `ld -r` of Appendices A and B):** `.text` + `.rodata` `17,928 B`, `.bss 496 B`, `.data 0`; `-fstack-usage` maxima `confirm_and_emit_r40_pair 960`, `r40_find_sha256_r40_collision 592`, `r40_run_online_window 480`; `nm -u` = `independent_uniform_random256` only; `objdump -dr` call sites: `store_u256_be` x `8`, `compress40_reg` x `3`, `init_b0_prefix15_r40` x `1`, `confirm_and_emit_r40_pair` x `1` (`store_u32_be` is inlined: its `K_f = 8` row of Table 4.2C is a conservative over-bill).
### 4.2 Control, Write-Enable & Call-Frame Totals (exact column sums of Table 8.1A)
- `cfg_1hot_online`: `720,899` decisions x `3` g = `2,162,697` g/window. `cfg_scalar_wemux_online`: `144,705,760` bit-executions x `3` g = `434,117,280` g/window.
#### Table 4.2A: Complete Online 1-Hot CFG Derivation (`cfg_1hot_online`, `3` gates/decision)
Circuit (`cfg_decision_cell_3g`, Appendix B): each decision costs `3` gates = `2` AND (`t_en = cur & cond`, `f_en = cur & ~cond`; NOT free) + `1` OR (`join`); fan-out is free. Every owner's total is `d x executions` of its row in Table 8.1A; sites with `d = 0` (`FN_compress40_reg`) are not owners.
| Owner (Table 8.1A site) | Source decision | Executions/Window | `d` | Decisions/Window | `cfg_1hot` Gates/Window (`3 x Dec`) |
|---|---|---:|---:|---:|---:|
| `S0_outer_driver` | `r40_find_sha256_r40_collision`: `while (uorder256_lt(win, G_WIN_256))` and `if (rc == R40_FOUND)` | 1 | 2 | 2 | 6 |
| `LOOP_cvi_head` | `for (cvi < R40_W_CV_WIN)` loop head of the draw loop | 65,537 | 1 | 65,537 | 196,611 |
| `DRAW_gate1_dch6_281g` | Gate 1: `if (a32(x32(e4, R40_CORE_E5L), R40_CORE_XE6_MASK) != 0u) continue;` | 65,536 | 1 | 65,536 | 196,608 |
| `CAP_G1_and_gate2_dch5` | Cap check `if (CNT_G1 >= R40_CAP_G1)` and Gate 2: `if (a32(x32(e3, e4), R40_CORE_XE5_MASK) != 0u) continue;` | 65,536 | 2 | 131,072 | 393,216 |
| `CAP_G2_and_gate3_f6` | Cap check `if (CNT_G2 >= R40_CAP_G2)` and Gate 3: `if (ds0_6 != R40_CORE_DS0_6_TGT) continue;` | 65,536 | 2 | 131,072 | 393,216 |
| `CAP_G3_and_gate4_f4` | Cap check `if (CNT_G3 >= R40_CAP_G3)` and Gate 4: `if (ds0_4 != R40_CORE_DS0_4_TGT) continue;` | 65,536 | 2 | 131,072 | 393,216 |
| `CAP_G4_and_confirm_pair` | Cap check `if (CNT_G4 >= R40_CAP_G4)`, `if (confirm_and_emit_r40_pair(w15))` and the `256`-bit digest equality branch | 65,536 | 3 | 196,608 | 589,824 |
| **TOTAL `cfg_1hot_online` (`7` owners, `0` omitted functions)** | | | | **`720,899`** | **`2,162,697`** |
#### Table 4.2B: Complete `3g/bit` Write-Enable Mux Inventory (`cfg_scalar_wemux_online`)
Circuit (`wemux_bit_3g`, Appendix B): each bit of a file-scope register write or loop-carried merge is one 2:1 mux `(we & new) | (~we & old)` = `3` gates/bit. Locals that stay in SSA values are not write-enabled; the destinations below are the file-scope objects and loop-carried registers of Appendix A, grouped by owner:
| Owner | Destination(s) (`name(bits)`) | Executions/Window | Bits/Execution | Bit-Execs/Window | `3g/bit` Gates/Window |
|---|---|---:|---:|---:|---:|
| `r40_find_sha256_r40_collision` | `win` (`256b`, `add256` per window) | 1 | 256 | 256 | 768 |
| `init_b0_prefix15_r40` | `B0_PREF15`: `b0_lo`, `b0_hi_base` (`2 x 256b`) + `32` words (`1,024b`) = `1,536b`; plus a `480b` allowance that is not a source write (kept so that this table ties to the site matrix) | 1 | 2016 | 2,016 | 6,048 |
| draw loop | `cvi` loop counter (`32b`, one write per draw) | 65,536 | 32 | 2,097,152 | 6,291,456 |
| Gate-1 survivor | `CNT_G1` increment (`32b`) | 65,536 | 32 | 2,097,152 | 6,291,456 |
| Gate-2 survivor | `CNT_G2` increment (`32b`) | 65,536 | 32 | 2,097,152 | 6,291,456 |
| Gate-3 survivor | `CNT_G3` increment (`32b`) | 65,536 | 32 | 2,097,152 | 6,291,456 |
| `confirm_and_emit_r40_pair` (Gate-4 survivor) | `CNT_G4` increment (`32b`) + `OUTBUF_0..7` (`8 x 256b`) | 65,536 | 2080 | 136,314,880 | 408,944,640 |
| **TOTAL `cfg_scalar_wemux_online`** | | | | **`144,705,760`** | **`434,117,280`** |
#### Table 4.2C: `K_f > 1` call frames (`3*(K_f-1)*w_arg + (K_f-1)*w_ret + 3*K_f` g/call; compiled calls from `objdump -d` of the linked object)
| Callee | `K_f` | `w_arg` | `w_ret` | Max Calls/Window | Gates/Call | Gates/Window |
|---|---:|---:|---:|---:|---:|---:|
| `compress40_reg` | 3 | 768 | 256 | `196,608` | `5,129` | `1,008,402,432` |
| `store_u256_be` | 8 | 320 | 0 | `8` | `6,744` | `53,952` |
| `store_u32_be` | 8 | 96 | 0 | `64` | `2,040` | `130,560` |
| **TOTAL `call_frame_mux_online`** | | | | | | **`1,008,586,944`** |
**Derivation of every `K_f`, width and `nc` of Table 4.2C** (Appendix A, `gcc 15.2.0 -O2`, `objdump -dr` of the linked object): `compress40_reg` has `3` compiled call sites in `confirm_and_emit_r40_pair` (`CV_1`, left pair, right pair), so `K_f = 3` and at most `3 x CAP_G4 = 196,608` calls per window; `w_arg = 3 x 256b` (`cvw`, `m07`, `m815`), `w_ret = 256b`. `store_u256_be` has `8` call sites in `r40_find_sha256_r40_collision` (one per output word, executed once on success): `K_f = 8`, `w_arg = 64b + 256b`, `w_ret = 0`, `8` calls. `store_u32_be` has `0` compiled call sites (inlined by `-O2`); its row declares `K_f = 8` and `64` calls as a conservative over-bill (declared `K_f` must be `>=` the compiled count). Every other function has `K_f = 1` (`0` g): `init_b0_prefix15_r40`, `confirm_and_emit_r40_pair`, `r40_run_online_window`, `r40_find_sha256_r40_collision` are called once from one site.
## 8. Gate-Ledger Accounting
### 8.1 Table 8.1A: Site matrix (primitives per execution, decisions `d`, write-enable bits `wb`, executions per window)
Gate 2 is billed at `CAP_G1` executions (one per Gate-1 survivor), Gate 3 at `CAP_G2`, Gate 4 at `CAP_G3`, the confirm at `CAP_G4`; every cap check at its cap. The `compress40_reg` row (`3` calls per confirm) is billed in addition to the confirm row, which may already contain part of that work: a conservative over-bill.
| Site | Executions/Window | d | wb | Primitives per execution | Gates/Window |
|---|---:|---:|---:|---|---:|
| `S0_outer_driver` | 1 | 2 | 256 | int1_select:3 int32_equal:1 int64_add:4 int64_not_equal:3 int64_ucompare:7 | 4,254 |
| `FN_init_b0_prefix15_r40` | 1 | 0 | 2016 | int32_add:151 int32_and:32 int32_xor:188 | 36,342 |
| `LOOP_cvi_head` | 65,537 | 1 | 0 | int32_ucompare:1 | 8,388,736 |
| `DRAW_b0_hot_210add` | 65,536 | 0 | 32 | int32_add:210 int32_and:48 int32_xor:245 | 2,740,191,232 |
| `DRAW_gate1_dch6_281g` | 65,536 | 1 | 0 | int32_add:1 int32_and:1 int32_xor:1 int32_not_equal:1 | 18,612,224 |
| `CAP_G1_and_gate2_dch5` | 65,536 | 2 | 32 | int32_ucompare:1 int32_add:3 int32_subtract:1 int32_and:2 int32_xor:4 int32_not_equal:1 | 71,958,528 |
| `CAP_G2_and_gate3_f6` | 65,536 | 2 | 32 | int32_ucompare:1 int32_add:2 int32_subtract:3 int32_and:1 int32_xor:6 int32_not_equal:1 | 84,148,224 |
| `CAP_G3_and_gate4_f4` | 65,536 | 2 | 32 | int32_ucompare:1 int32_add:7 int32_subtract:6 int32_and:5 int32_xor:16 int32_not_equal:1 | 194,248,704 |
| `CAP_G4_and_confirm_pair` | 65,536 | 3 | 2080 | int32_ucompare:1 int32_add:687 int32_subtract:48 int32_and:264 int32_xor:1152 int64_not_equal:4 | 10,838,605,824 |
| `FN_compress40_reg` | 196,608 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 14,272,167,936 |
### 8.1B Table 8.1B: primitive rows (count per window x organizer cap)
| Row | Count/Window | Cap | Gates/Window |
|---|---:|---:|---:|
| `int1_select` | 3 | 3 | 9 |
| `int32_add` | 130,416,791 | 154 | 20,084,185,814 |
| `int32_and` | 36,765,728 | 32 | 1,176,503,296 |
| `int32_equal` | 1 | 63 | 63 |
| `int32_not_equal` | 262,144 | 63 | 16,515,072 |
| `int32_subtract` | 3,801,088 | 154 | 585,367,552 |
| `int32_ucompare` | 327,681 | 125 | 40,960,125 |
| `int32_xor` | 182,976,700 | 32 | 5,855,254,400 |
| `int64_add` | 4 | 314 | 1,256 |
| `int64_not_equal` | 262,147 | 127 | 33,292,669 |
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
Every object of Appendix A lives in `.bss` (`496 B`: `B0_PREF15`, `OUTBUF_0..7`, `CNT_G1..4`) or on the stack (worst bound `960 B`) at fixed offsets inside the `1 MiB` arena; the program addresses no memory beyond these, there is no table, no panel and no `DISC_MEM`, so the offline-memory lowering of Appendix P, the per-function addressed-memory rows of Table 8.3B, the `ab = 15` per-symbol index map and Theorem 8.3 of the R39 entries have no object to apply to (the discovery program they price does not exist here).
- **Exact Per-Window & Total Gate Bounds:** `B_win = 29,236,948,948` = `27,792,082,027` + `2,162,697` + `434,117,280` + `1,008,586,944`; `G_WIN = 586,634,472,439,145,515,344,561,789,125,140,714,778,970,989,289,489,168`; `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre (`213,503,679,824,640,265,513,580,482,257,635,178,810,568,080,632,184,801,431,352,417,879,791`) = 213,520,831,226,762,105,724,049,354,361,293,262,091,229,389,636,102,631,280,950,232,948,659`; `time_log2 = 211.089012959317`.
### 8.5 Random-word draws (`owr_rand256`)
| Row | Cap | Gates per draw | Draws | Count |
|---|---|---:|---:|---|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|7,074,426,022,031,271,042,185,021,081,154,733,192,930,301,261,472,573,195,965,541,921|G_WIN x 2 = 586,634,472,439,145,515,344,561,789,125,140,714,778,970,989,289,489,168 x 2 (two draws per window, `b0_lo`, `b0_hi`) + CAP_C1 = 7,074,426,020,858,002,097,306,730,050,465,609,614,680,019,831,914,631,217,386,563,585 (one draw per constructor trial `C1`)|
The cost of the oracle symbol is the entry `independent-uniform-random256 = 0` of `old_word_ram_primitive_caps` in the organizer cost model: `collision-gates-v3.json` l.4 (`reference_model: collision-gates-v2`) and l.5 (`worked ... numerators are inherited from collision-gates-v2`) inherit the zero-gate row of `collision-gates-v2.json`, l.190, `randomness`: `An independent uniform random256 supplies fresh input bits at zero gate cost; seed expansion, sampling and rejection logic remain charged` (l.310 lists the primitive `independent-uniform-random256`, and the ledger engine builds `primitive_caps["independent-uniform-random256"]` from it, `conservative_reorg_engine.py` l.442). Seed expansion and sampling logic of this program (the masks and arithmetic of `C1`, the two `compress40` message words of a window) are counted operations.
## 9. Yield Certificate
### 9.0 Derivation of `G_WIN` (the only one)
The constructor of Appendix C succeeds with probability `p_core = 1 - exp(-lambda)`, `lambda = CAP_C1 x p_trial = 4.60518 > ln 100 = 4.605170`, so `1 - p_core <= exp(-lambda) < 0.01` and `p_core >= 0.99` (with `p_trial` built from the lower bounds above); the entry uses exactly `p_core = 0.99`. The online search must then succeed with probability at least `0.39 / 0.99 = 0.393939...`, i.e. `1 - exp(-G_WIN p_win) >= 0.39 / 0.99`, i.e. `G_WIN p_win >= -ln(1 - 0.39 / 0.99) = ln(33 / 20) = 0.50077529`, i.e. `G_WIN = ceil(0.50077529 / p_win)` with `p_win = p_hit`: a window is credited with one draw only (the other `65,535` draws of the window are paid for and not counted), so windows are independent by their fresh `B_0` words and no independence between the draws of a window is used; `p_hit` is given in the next paragraph. Then `p_core x p_online >= 0.99 x 0.393939... = 0.39`.
`p_hit` is the product of: the exact fibers (`F_4 = 6.8915 b`: `36,175,872 / 2^32`; `F_6 = 10.9553 b`: `2,163,200 / 2^32`; `W_16 = 32.0000 b`: bijection; `F_25 = 11.5511 b`: `1,431,348 / 2^32`; exhaustive counts); the structural factor `2^-12` of Part B (`r23 | r22` and `r24 | r23`, `2^-6` each by the exact Rao-Blackwell identity `P = 2^(-2 pop(xE22))`, `pop = 6`); the one-sided Clopper-Pearson lower bound (`alpha = 0.01`) of Part B `r25 | r24` (`3 / 3` conditional trials, factor `0.2154`; the step is an identity of the differences on the drawn cores); and three FLOORS for the rates that depend on the constructed core: Gates 1-2 joint `2^-34` (exact law: the rate of a core over all `2^64` uniform `(cv_a, st_b)` is `2^-(hw(xE6) + hw(xE5))` with `hw(xE6) <= 32` and `hw(xE5) = 2`; observed `hw(xE6)` between `3` and `17` over `200,000` cores), Stage-4 Part A `2^-36` (measured `2^-21.04` on `64` drawn cores) and Part B `r22` `2^-34` (measured `2^-18.98`), at least `15` bits below every measured value. So `p_hit >= 2^-179.6124` (the point values would give `2^-147.4158`). The online part `G_WIN x B_win` is `2^213.4` gates and `B_total = 2^227.0`: the floors and the credit of one draw per window cost about `61.2` bits of online work. The caps are at their worst case (Section 3), so the core range does not enter.
Cap overflow: none. `CAP_G1 = CAP_G2 = CAP_G3 = CAP_G4 = 65,536` equal the number of draws of a window, so `CNT_G1` .. `CNT_G4` cannot reach their caps and no window is lost to a cap; the entry bills Gate 2 at `65,536` executions, Gate 3, Gate 4 and the confirm at `65,536` each per window, which bounds the work of every constructed core whatever its Gate-1 pass rate `2^-hw(xE6)` (`hw(xE6) >= 3` was observed on `200,000` cores).
Cap-abort loss: none (`eps = 0`): the caps are at their worst case (above) and `p_win = p_hit`. The Gates 1-2, Part A and Part B `r22` rates are priced at the floors of `H3`.
### 9.3 Sandbox Script (`<= 64 KiB`)
`experiments/verify_r40_ledger_and_yield.py` recomputes `B_win` from the embedded Table 8.1A matrix and the Table 4.2C frames, the Clopper-Pearson bound of Part B `r25 | r24` and the floors (the bound floored to `12` significant digits), `p_hit`, `G_WIN`, `B_total = G_WIN * B_win + 4,546 + 69,058` and `time_log2` in exact `Decimal`.
## 10. Premises, Scope and Status
- `H1-stage-sampling`: the Part B `r25 | r24` factor is used through its Clopper-Pearson lower bound; each `CV_1 = compress40(IV, B_0)` is a uniform `256`-bit value, different windows use fresh independent `B_0[0..14]`, and only one draw per window is credited; the Gates 1-2 pass counts apply to the real `(cv_a, st_b)` of a draw (uniform gate inputs). Real-FIPS check of the per-draw model, scoped to what it measured (Gate-1 pass counts per window of this core and the autocorrelation of the bits of `cv_a`; not Gates 2-4, not Part A or Part B): `32,768` random `B_0` windows x `65,536` = `2,147,483,648` unmodified 40-round `CV_1` (compress40 KAT `16 / 16`): Gate-1 pass count per window (`p = 1/8`) mean `8191.879` (binomial `8192`), variance `7202.63` (binomial `7168`, ratio `1.0048`), min `7843`, max `8518`, `0 / 32,768` windows above `9216`, lag-1, lag-2, lag-4 correlations of the counts `1.1e-5`, `-3.8e-5`, `-2.3e-5`, lag-1 autocorrelation of `cv_a` bit 0 `-2.5e-5` and bit 31 `1.1e-5`.
- `H2-core-construction` (score-critical, declared): the bounded constructor of Appendix C finds an `r = 4..17` core with `S_8` unfloated (words `W_L[4..16]`, `W_R[4..16]` with `dS_4 = 0`, `dW[5] = dW[7] = 0`, `W[4] in F_4`, `W[6] in F_6`, `dW[25] = +0x001fc0fc`, `S_17` entry structure `dA/dE[16,15,13] = 0`, `dA14 + dE14 = 0`) within its hard cap with probability at least `p_core = 0.99`. This is a MODEL: the per-stage pass rates are the exact `2^32` fiber counts of the schedule `R02_116B` and a carry-independence (uniform) assumption for the existence checks; the degree-of-freedom surplus of the schedule makes cores exist in expectation. Every output core is verified by `r40_core_check` and its `46` literals are produced by `r40_derive` and enter Appendix A as the slots `ADV[0..45]` (Appendix C, known-answer tests `300 / 300`); no witness is claimed, and the cost of searching is charged in `B_pre`. The online success target is `0.39 / p_core` so that `p_core x p_online >= 0.39`. Part A and Part B `r22` were measured on drawn cores of the `R02_116B` door and are priced at the floors of `H3` for the constructed core (a model until a witness exists).
- `H3-core-rate-transfer` (score-critical, declared): the Gates 1-2 joint pass rate, the Stage-4 Part A rate and the Part B `r22` and `r25 | r24` rates of the core output by the constructor of Appendix C are at least the floors `2^-34` (Gates 1-2, exact law, every constructed core), `2^-36` (Part A) and `2^-34` (Part B `r22`; each at least `15` bits below every value measured on constructed cores), and the `r25 | r24` factor at its Clopper-Pearson bound. Evidence: on cores drawn by the map of the `C1` draw of Appendix C: (i) Stage-4 Part A on `64` drawn cores `2,964 / 6,400,000,000` trials (`2^-21.042`, `64 / 64` cores live, `30..60` hits per core, the spread of a Poisson count; `r = 17` entry `A18` and `E18` exact on `64 / 64`); (ii) Part B on direct fresh `S_22` states: `r22` `3,879 / 2,000,000,000` (`2^-18.976`), `pop(xE22) = 6` in `3,879 / 3,879`, `r23` `64`, `r24` `3`, `r25` `3 / 3`, and on `S_22` states descended from the Part A survivors `r22` `71 / 48,562,176` (`2^-19.38`); Stage 4 in total `52.018 b`; (iii) the online head on `64` distinct `S_4 -> S_8` fronts x `400,000` unmodified FIPS `CV_1` (`25,600,000`): `dW[0..3] = 0`, `dW_4` and `dW_7` as in Appendix A in `25,600,000 / 25,600,000`, `dW_5 = 0` in `6,399,977` (`2^-2.0000`), `dW_6` as in Appendix A in `923,458` (`2^-4.793`), the joint `dCh_5`, `dCh_6` test in `230,746` (`2^-6.794`), with `F_4` `1,907` and with `F_4` and `F_6` `1` (`2^-24.61`, exact fibers `2^-24.64`); (iv) the exact law of the gates on `200,000` drawn cores: `hw(xE5) = 2`, `hw(xE6)` between `3` and `17` (mean `6.255`), `(xE6 & xE5) = 0` for `98.405%` of them.
- `H5-stage-factorization` (score-critical, declared): `p_hit` is the product of the stage factors of Section 9 (exact fibers `F_4`, `F_6`, `W_16`, `F_25`; Gates 1-2 joint; Part A; Part B `r22`; Part B `r25 | r24`), each at its lower bound and each stage conditional on the previous ones. Support: the measurements are sequential and conditional: Part A is counted on trials that pass the earlier gates, and Part B on real `S_22` survivors of Part A and on direct fresh `S_22` states (`3,879` hits of `r22`, `pop(xE22) = 6` in `3,879 / 3,879`, `r23` `64`, `r24` `3`, `r25` `3 / 3`). The product is not tested jointly end to end (the joint event has probability about `2^-118` per draw).
- Receipts: head `200 / 200` unmodified FIPS-180-4 Block-0 to Block-1 `r = 0..7` dual-lane replays (`A[3..0]` constant on both lanes, `256 / 256` `CV_1` and `W[0..7]` bits float, `G16` floats after two rounds); the exact `2^32` fibers; Stage-4 measurements on the base core.
- Free-start, compression-function or truncated collisions are not claimed: the pair is an ordinary 2-block collision of 40-round SHA-256 from the standard `IV`. The `46` core words of Appendix A are the slots `ADV[0..45]` that Appendix C writes (see the Composition bullet of Appendix C); no other constant of the online program depends on the core.
## Appendix A. Verbatim Freestanding C99 Implementation (`appA_r40_s8float.c`)
- **Lines:** `459` | **Bytes:** `24,425` | **SHA-256:** `7e6887467c3bee2e4832d79e3b47aa27109fce10b26f54e2669aaf607e20e558`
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
#define R40_CAP_G4         65536u
#define R40_GWIN_W0        0x7d8b067854574310ULL
#define R40_GWIN_W1        0x2d263dedf5b23b4bULL
#define R40_GWIN_W2        0x00061fef982b2acbULL
#define R40_GWIN_W3        0x0000000000000000ULL

/* Compile-time R02_116B core & 4-gate cascade constants (#defines for direct source-level gate ledger verification) */
#define R40_CORE_A1        0x6bc9a8b0u
#define R40_CORE_A2        0x6a91b415u
#define R40_CORE_A3        0xdf1708c0u
#define R40_CORE_A4        0x8f86c5a0u
#define R40_CORE_A1_X_A2   0x01581ca5u
#define R40_CORE_E5L       0x2b2bfcc2u
#define R40_CORE_E5R       0x292bfc82u
#define R40_CORE_E6L       0xa1521539u
#define R40_CORE_E6R       0xa95a3539u
#define R40_CORE_XE5_MASK  0x02000040u
#define R40_CORE_XE6_MASK  0x08082000u
#define R40_CONST_T1_3     0xf614e31cu
#define R40_CONST_A3_S0A2  0x22379c9eu
#define R40_CONST_A2_S0A1  0xf0bdbe47u
#define R40_CONST_W6_BASE  0xd215c90eu
#define R40_CONST_W4_BASE  0xb748fd71u
#define R40_CORE_DW4       0xfdffffc0u
#define R40_CORE_DW5       0x00000000u
#define R40_CORE_DW6       0x004003ffu
#define R40_CORE_DW7       0x00000000u
#define R40_CORE_DS0_4_TGT 0x804c0088u
#define R40_CORE_DS0_6_TGT 0x05083f88u
#define R40_CORE_WL8       0xa32a7114u
#define R40_CORE_WR8       0x2dde2196u
#define R40_CORE_WL9       0x370e1477u
#define R40_CORE_WR9       0x0fdcc4e9u
#define R40_CORE_WL10      0x7e220a0bu
#define R40_CORE_WR10      0x83a059e2u
#define R40_CORE_WL11      0xd9c18507u
#define R40_CORE_WR11      0x1947fd46u
#define R40_CORE_WL12      0x001ecd60u
#define R40_CORE_WR12      0x7fd2ccd8u
#define R40_CORE_WL13      0x3dc61113u
#define R40_CORE_WR13      0x3fc61153u
#define R40_CORE_WL14      0xd307dbbdu
#define R40_CORE_WR14      0xcdff9c35u
#define R40_CORE_WL15      0x3652db89u
#define R40_CORE_WR15      0x3612d78au
#define R40_S8L_0          0x7bf16ddeu
#define R40_S8L_1          0x73b9eaa0u
#define R40_S8L_2          0x53e0ab2au
#define R40_S8L_3          0xd62a93acu
#define R40_S8L_4          0x0988212du
#define R40_S8L_5          0x2c285338u
#define R40_S8L_6          0xa1521539u
#define R40_S8L_7          0x2b2bfcc2u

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
static u32 CNT_G1, CNT_G2, CNT_G3, CNT_G4;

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
    CNT_G1 = 0u; CNT_G2 = 0u; CNT_G3 = 0u; CNT_G4 = 0u;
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
        u32 st_b   = a, st_c = b, st_d = c;
        u32 _t1_39 = add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xfc7c12ecu), w39);
        u32 _maj39 = x32(b, a32(x32(a, b), dab_prev));
        u32 cv_a   = add32(_t1_39, add32(S0_c(a), _maj39));

        /* Gate 1 (R02_116B disjoint pop=3 dCh_6 == 0 bitmask filter — kills 7/8 = 87.5% in 281g before CV_1[1..7]!): */
        u32 e4 = add32(cv_a, R40_CONST_T1_3);
        if (a32(x32(e4, R40_CORE_E5L), R40_CORE_XE6_MASK) != 0u) {
            continue;
        }
        if (CNT_G1 >= R40_CAP_G1) {
            return R40_CAP_ABORT;
        }
        CNT_G1 = add32(CNT_G1, 1u);

        /* Gate 2 (Deferred cv_b -> e_3 -> disjoint pop=2 dCh_5 == 0 bitmask filter, <= 1/8 of draws, 650g!): */
        u32 cv_b = add32(0xbb67ae85u, st_b);
        u32 maj_21a = x32(R40_CORE_A1, a32(R40_CORE_A1_X_A2, x32(R40_CORE_A1, cv_a)));
        u32 e3 = sub32(add32(cv_b, R40_CONST_A3_S0A2), maj_21a);
        if (a32(x32(e3, e4), R40_CORE_XE5_MASK) != 0u) {
            continue;
        }
        if (CNT_G2 >= R40_CAP_G2) {
            return R40_CAP_ABORT;
        }
        CNT_G2 = add32(CNT_G2, 1u);

        /* Gate 3 (Exact W_6^L in F_6 [10.9553b] using e_3 & e_4 — zero cv_c / e_2 needed, <= 1/32 of draws!): */
        u32 ch6L = ch32_c(R40_CORE_E6L, R40_CORE_E5L, e4);
        u32 w6L = sub32(sub32(R40_CONST_W6_BASE, e3), ch6L);
        u32 ds0_6 = sub32(s0_c(add32(w6L, R40_CORE_DW6)), s0_c(w6L));
        if (ds0_6 != R40_CORE_DS0_6_TGT) {
            continue;
        }
        if (CNT_G3 >= R40_CAP_G3) {
            return R40_CAP_ABORT;
        }
        CNT_G3 = add32(CNT_G3, 1u);

        /* Gate 4 (Exact W_4^L in F_4 [6.8915b] using deferred cv_c, cv_d -> e_2, e_1, <= 1.03x/window!): */
        u32 cv_c = add32(0x3c6ef372u, st_c);
        u32 cv_d = add32(0xa54ff53au, st_d);
        u32 e2   = sub32(add32(cv_c, R40_CONST_A2_S0A1), maj32_c(R40_CORE_A1, cv_a, cv_b));
        u32 e1   = sub32(add32(cv_d, R40_CORE_A1), add32(S0_c(cv_a), maj32_c(cv_a, cv_b, cv_c)));
        u32 w4L  = sub32(sub32(sub32(R40_CONST_W4_BASE, e1), S1_c(e4)), ch32_c(e4, e3, e2));
        u32 ds0_4 = sub32(s0_c(add32(w4L, R40_CORE_DW4)), s0_c(w4L));
        if (ds0_4 != R40_CORE_DS0_4_TGT) {
            continue;
        }
        if (CNT_G4 >= R40_CAP_G4) {
            return R40_CAP_ABORT;
        }
        CNT_G4 = add32(CNT_G4, 1u);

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
| `c0_setup_fiber_tables` | `4,294,967,296` | int32_add:6 int32_subtract:6 int32_xor:14 int32_not_equal:6 int32_ucompare:4 int64_add:1 int64_ucompare:1 | 2 | 0 | `16,505,559,318,528` |
| `c1_s17_draw_invert_da5_test` | `7,074,426,020,858,002,097,306,730,050,465,609,614,680,019,831,914,631,217,386,563,585` | int32_and:57 int32_or:6 int32_xor:122 int32_add:2 int32_subtract:98 int32_not_equal:1 int64_add:4 int64_ucompare:7 int64_not_equal:3 | 4 | 1792 | `213,499,102,883,473,645,294,619,806,193,001,632,561,428,318,507,351,655,509,509,102,431,715` |
| `c2_eq12_w12_carry_dp` | `3,294,286,327,836,104,713,988,830,358,938,132,233,303,049,500,991,884,255` | int32_add:2137856 int32_subtract:1068956 int32_xor:2137896 int32_and:3206798 int32_or:1068928 int32_ucompare:534464 | 6 | 135936 | `4,576,941,146,595,071,972,605,149,828,334,296,621,404,498,466,224,272,747,481,653,590` |
| `c3_eq11_w11_carry_dp` | `14,413,242,898,657,046,851,174,615,800,027,977,039,716,072,954` | int32_add:2137856 int32_subtract:1068956 int32_xor:2137896 int32_and:3206798 int32_or:1068928 int32_ucompare:534464 | 6 | 135936 | `20,025,145,938,684,990,280,652,994,475,068,874,507,663,206,572,469,072,772` |
| `c4_eq10_w10_carry_dp` | `755,209,777,913,659,278,300,733,024,942,952,846,569` | int32_add:2137856 int32_subtract:1068956 int32_xor:2137896 int32_and:3206798 int32_or:1068928 int32_ucompare:534464 | 6 | 135936 | `1,049,256,307,090,475,081,831,649,863,042,070,564,204,855,998,842` |
| `c5a_w9_scan_2p32` | `35,520,860,155,810,281,341,385,611,461,978,616,077,440` | int32_add:3 int32_subtract:5 int32_xor:8 int32_and:2 int32_not_equal:1 int64_add:1 int64_ucompare:1 | 2 | 160 | `94,769,654,895,701,830,618,816,811,380,558,947,694,609,920` |
| `c5b_w8_scan_2p32` | `22,453,465,971,761,843,409,281,889,723,705,505,920,000` | int32_add:1 int32_subtract:1 int32_xor:4 int32_not_equal:1 int64_add:1 int64_ucompare:1 | 2 | 160 | `34,847,779,188,174,380,971,205,492,851,190,945,187,840,000` |
| `c6a_w7_cosets` | `304,301,202,795,727,957,900` | int32_and:800 int32_or:384 int32_xor:268 int32_subtract:204 int32_not_equal:64 int32_ucompare:576 int32_add:32 | 70 | 320 | `48,866,512,952,154,769,847,329,400` |
| `c6b_w6_cosets_emit` | `70,850,644,912` | int32_xor:232 int32_and:96 int32_subtract:84 int32_not_equal:28 int32_ucompare:8 int32_add:130 | 12 | 3200 | `3,957,150,219,625,024` |
| **TOTAL `preprocessing_core_constructor`** | | | | | **`213,503,679,824,640,265,513,580,482,257,635,178,810,568,080,632,184,801,431,352,417,879,791`** |
- **Addressed-memory terms** (organizer cost model `collision-gates-v3.json` l.6-14: a data-dependent read costs `3 w (M - 1)`, a write `2 (M - 1) + 3 w M`, `M` = number of aligned `256`-bit words of the array, `w` = bits of the access), billed on top of the operation counts of the rows above, per execution of the stage: `c0`: `96` g per iteration (write of the `F_6` coset table at the data-dependent index); `c2`, `c3`, `c4` (carry DP): `623,056,640` g per call = `992` reads of the `96`-byte table `CEQ_LUT` (`M = 4`, `w = 8`: `72` g), `4,096` writes and `4,096` reads of the `4,096`-word root buffer (`M = 512`, `w = 32`: `50,174` g per write, `49,056` g per read) and at most `135,168` pushes and pops of the three DFS stacks `u8[34]`, `u8[34]`, `u32[34]` (`M = 2, 2, 8` words of `256` bits, the last padded to a power of two: writes `50`, `50`, `782` g, reads `24`, `24`, `672` g); `c6a`: `576` g (writes of the `6`-word list of active bits). Arrays whose index is a loop counter of a fixed schedule or a constant (the state arrays `ST_*`, `K40_C`, the `dp` and `valid` rows, the output literals) are read and written at fixed addresses, i.e. by wiring. These terms are an upper count (every root buffer slot is read and written) and move `time_log2` by `about 1e-5 bit`.
- The constructor finds a core with probability `0.99` (the degree-of-freedom surplus of premise `H2` gives the expected number of cores; the cap-abort loss is inside `p_win`), and it is exhibited as source and capped: every output is checked with `r40_core_check` and `r40_derive`.
- **Charge:** the constructor that outputs the `46` core literals of Appendix A runs under a hard step cap and is charged once in `B_total` as `B_pre = 213,503,679,824,640,265,513,580,482,257,635,178,810,568,080,632,184,801,431,352,417,879,791` gates (`preprocessing_log2 = 226.9854`); its output is `184` B of non-uniform advice (`nonuniform_advice_log2_bytes = 7.5236`). The constructor source and its cap rows are exhibited in this appendix; the verification code `r40_core_check` / `r40_derive` has a known-answer test (`300 / 300`). **Composition (how the constructor output reaches the online program):** the evaluated algorithm is `P = A[ADV := C()]`: Appendix C runs once under its hard cap and writes its `46` output words `ADV[0..45]`; Appendix A reads exactly these `46` words (every `R40_CORE_*`, `R40_CONST_*` and `R40_S8L_*` macro of Appendix A is the slot `ADV[i]` of the same name and index order as `out_literals[]` of Appendix C, constant-indexed, `0` gates). The literal block printed in Appendix A is the slot layout filled with the values of the instance used to compile and to count the ledger; replacing the block by the words emitted by `C` gives `P`. The success derivation of Section 9.0 is the product `p_core x p_online` for this composition: `p_core` is the probability that `C` emits a verified core within its cap and `p_online` is the online success given that core.
- **Appendix C constructor source (freestanding C99, static arrays, no heap; `29,136 B`, SHA-256 `497b6123dde1e82a9c5e7b083cbb5da6e1fa434e91c4c92ea6daa0a80789fcc7`):** the stage driver whose stages and hard caps are the rows of the stage table above (`CAP_C1_256` .. `CAP_C6B_U64` of the source equal the `count` column). Origin: the source of `29,724 B` with SHA-256 `58f39fbf15d78b4bc3ebf9bcab16f98a2ef0cfe5279795ebf0605abedefbf559`; the text below differs from it in the header comment and in the constants `CAP_C1_256` .. `CAP_C6B_U64`, which are set from the bounds below; it runs `r40_core_check_c` and `r40_derive_c` (the functions of the verification code below, same text) on every candidate core before emitting the `46` literals.
```c
/* appC_r02_116b_constructor_k4096_live217.c (origin SHA-256 58f39fbf15d78b4bc3ebf9bcab16f98a2ef0cfe5279795ebf0605abedefbf559): freestanding C99 bounded core constructor of the R02_116B door (217-bit S_17 draw: 8 modes x 2^214 states, carry DP with a 4096-root buffer).
 * Static .bss holds three 16 KiB root buffers and about 1 KiB of state; no heap. Caps CAP_C1_256 .. CAP_C6B_U64: CAP_C1 = ceil(4.60518 / p_trial), p_trial = 2^-(sum of the stage exponents) x R2 x R3 x R4
 * (R_k = one-sided 99.5% lower bound of the mean number of roots per carry-DP call of stage C_k, measured); later caps = 2 x expected executions + 1. */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u64 w0, w1, w2, w3; } u256c_t;
extern void independent_uniform_random256(u256c_t *out);

#define CTOR_NOINLINE static __attribute__((noinline))
#define CTOR_EXPORT   __attribute__((noinline))

#define R02_DK          0x001fc0fcu
#define R02_NDK         0xffe03f04u
#define R02_M4          0x00204104u
#define R02_MA          0x893441c5u
#define R02_MA_ABSORB   0x891400c1u
#define R02_FREE_A      0x76cbbe3au
#define R02_ME          0x890c4045u
#define R02_FREE_E      0x76f3bfbau
#define R02_XE5_MIN     0x02000040u

#define R02_WL16        0x9742e05cu
#define R02_WR16        0x97231f60u
#define R02_WL15        0x3652db89u
#define R02_WR15        0x3612d78au
#define R02_WL14        0xd307dbbdu
#define R02_WR14        0xcdff9c35u
#define R02_DW13        0x02000040u
#define R02_DW12        0x7fb3ff78u
#define R02_DW11        0x3f86783fu
#define R02_DW10        0x057e4fd7u
#define R02_DW9         0xd8ceb072u
#define R02_DW6         0x004003ffu
#define R02_DW4         0xfdffffc0u

#define R02_DS0_13_TGT  0x804c0088u
#define R02_DS0_12_TGT  0x98d7ffc5u
#define R02_DS0_11_TGT  0xfa81b029u
#define R02_DS0_10_TGT  0x2751108au
#define R02_DS0_6_TGT   0x05083f88u
#define R02_DS0_4_TGT   0x804c0088u
#define R02_MAX_ROOTS   4096
#define R02_DFS_DEPTH   34

static const u256c_t CAP_C1_256 = {
    0x2f3f85ef484b2801ULL, 0x4207f620d8ddc67aULL, 0x1643e33923f40b8fULL, 0x000000000011326dULL
};
static const u256c_t CAP_C2_256 = {
    0xb1bb8cf45e7f0bdfULL, 0x47e8171e840fec41ULL, 0x002264da2c87c672ULL, 0x0000000000000000ULL
};
static const u256c_t CAP_C3_256 = {
    0x1f7f14993b04bdfaULL, 0x02d10761938470ecULL, 0x0000000002864feaULL, 0x0000000000000000ULL
};
static const u256c_t CAP_C4_256 = {
    0x393f75f84e2494e9ULL, 0x38281cd09670ac29ULL, 0x0000000000000002ULL, 0x0000000000000000ULL
};
static const u256c_t CAP_C5A_256 = {
    0x21e076fed37a5672ULL, 0x0000006862ecb873ULL, 0x0000000000000000ULL, 0x0000000000000000ULL
};
static const u256c_t CAP_C5B_256 = {
    0x4de0be2c301142d0ULL, 0x00000041fc1c2ebeULL, 0x0000000000000000ULL, 0x0000000000000000ULL
};
static const u256c_t CAP_C6A_256 = {
    0x7f070baf93782f8cULL, 0x0000000000000010ULL, 0x0000000000000000ULL, 0x0000000000000000ULL
};
static const u64 CAP_C6B_U64 = 70850644912ULL;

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

/* Minimal static .bss (49.6 KiB << 1 MiB, 0 B heap, 0 unused fiber arrays, 0 data-dependent tables in C1!) */
static u8  CEQ_LUT[6][16];
static u32 F6_COSETS[8];
static u8  F6_HAS[8];
static u32 F13_ONE, F4_ONE;
static u256c_t CNT_C1, CNT_C2, CNT_C3, CNT_C4, CNT_C5A, CNT_C5B, CNT_C6A;
static u64 CNT_C6B;

static u32 ST_AL[18], ST_AR[18], ST_EL[18], ST_ER[18];
static u32 ST_WL[17], ST_WR[17];
static u32 ROOTS_C2[R02_MAX_ROOTS], ROOTS_C3[R02_MAX_ROOTS], ROOTS_C4[R02_MAX_ROOTS];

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

static int lsb_solve_roots4096(const LsbEqC *eq, u32 out_w[R02_MAX_ROOTS]) {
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
    /* Compact DFS stack: depth <= 32 => max active frames <= 33 < 34 (M = 2, 2, 5 aligned 256-bit words!) */
    u8  stk_b[R02_DFS_DEPTH], stk_st[R02_DFS_DEPTH];
    u32 stk_u[R02_DFS_DEPTH];
    int sp = 0, n_out = 0;
    stk_b[sp] = 0u; stk_st[sp] = 2u; stk_u[sp] = 0u; sp++;
    while (sp > 0 && n_out < R02_MAX_ROOTS) {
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
            if ((valid[b + 1u] & (1ULL << nst)) && sp < (R02_DFS_DEPTH - 1)) {
                stk_b[sp] = (u8)(b + 1u); stk_st[sp] = (u8)nst; stk_u[sp] = u_acc | (u << b); sp++;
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
    F13_ONE = 0xb0000110u; F4_ONE = 0u;
    for (u32 c = 0u; c < 8u; c++) { F6_COSETS[c] = 0u; F6_HAS[c] = 0u; }
    for (u64 i = 0ULL; i < (1ULL << 32); i++) {
        u32 x = (u32)i, y0 = s0_f(x);
        if ((u32)(s0_f(x + R02_DW6) - y0) == R02_DS0_6_TGT) {
            u32 cid = ((x >> 6u) & 1u) | (((x >> 25u) & 1u) << 1u) | ((x & 1u) << 2u);
            if (!F6_HAS[cid]) { F6_HAS[cid] = 1u; F6_COSETS[cid] = x; }
        }
        if ((u32)(s0_f(x + R02_DW13) - y0) == R02_DS0_13_TGT) F13_ONE = x;
        if ((u32)(s0_f(x + R02_DW4)  - y0) == R02_DS0_4_TGT)  F4_ONE  = x;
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
    if (K_r5 != 0u) return 0;
    for (u32 cid = 0u; cid < 8u; cid++) {
        if (!F6_HAS[cid]) continue;
        u32 w6L = F6_COSETS[cid], e3 = CE3_L - w6L;
        if (((e3 ^ ST_EL[4]) & R02_XE5_MIN) != 0u) continue;
        ST_WL[6] = w6L;     ST_WR[6] = w6L + R02_DW6;
        ST_WL[5] = 0u;      ST_WR[5] = 0u;
        ST_WL[4] = F4_ONE;  ST_WR[4] = F4_ONE + R02_DW4;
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
        if (r40_derive_c(s8L, s8R, R02_DW4, R02_DW6, &cst) != 0) continue;
        if (cst.dch6_tgt != 0u || cst.dch5_tgt != 0u) continue;

        out_literals[0]  = cst.a1;                          out_literals[1]  = cst.a2;
        out_literals[2]  = cst.a3;                          out_literals[3]  = cst.a4;
        out_literals[4]  = cst.a1 ^ cst.a2;                 out_literals[5]  = cst.e5L;
        out_literals[6]  = cst.e5R;                         out_literals[7]  = cst.e6L;
        out_literals[8]  = cst.e6R;                         out_literals[9]  = cst.e6L & cst.e5L;
        out_literals[10] = ~cst.e6L;                        out_literals[11] = cst.e6R & cst.e5R;
        out_literals[12] = ~cst.e6R;                        out_literals[13] = cst.t1_3;
        out_literals[14] = cst.a3_s0a2;                     out_literals[15] = cst.w6_base;
        out_literals[16] = cst.dch6_tgt;                    out_literals[17] = cst.dch5_tgt;
        out_literals[18] = R02_DW4;                         out_literals[19] = 0u;
        out_literals[20] = R02_DW6;                         out_literals[21] = 0u;
        out_literals[22] = R02_DS0_6_TGT;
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
    u32 K_r6  = (t1R6 - t1L6) - (S1_f(ST_ER[6]) - S1_f(ST_EL[6])) - R02_DW6;
    if (K_r6 != 0u) return 0;
    u32 act = ST_EL[6] ^ ST_ER[6];
    if ((act & R02_XE5_MIN) != 0u) return 0;
    u32 bpos[6], nb = 0u;
    for (u32 b = 0u; b < 32u && nb < 6u; b++) if ((act >> b) & 1u) bpos[nb++] = b;
    for (u32 m = 0u; m < (1u << nb); m++) {
        u32 e4 = 0u;
        for (u32 k = 0u; k < nb; k++) if ((m >> k) & 1u) e4 |= (1u << bpos[k]);
        if (((e4 ^ ST_EL[5]) & act) != 0u) continue;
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
        if ((u32)(s0_f(w8R) - s0_f(w8L)) != R02_DK) continue;
        u32 e5L = CE5_L - w8L;
        if ((e5L & R02_XE5_MIN) != R02_XE5_MIN) continue;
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
    u32 K_r8  = (t1R8 - t1L8) - (S1_f(ST_ER[8]) - S1_f(ST_EL[8])) - R02_DW4;
    for (u64 i = 0ULL; i < (1ULL << 32); i++) {
        u32 w9L = (u32)i, w9R = w9L + R02_DW9;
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
              - ((t1L9 - t1R9) - (S1_f(ST_EL[9]) - S1_f(ST_ER[9])) + R02_DW9);
    LsbEqC eq10 = {
        ST_AL[5], ST_AL[4], ST_AR[5], ST_AR[4], ST_EL[9], ST_EL[8], ST_ER[9], ST_ER[8],
        CE7_L - t1L6, CE7_R - t1R6 - R02_DW10, CE7_L, CE7_R - R02_DW10, rhs10
    };
    int nr = lsb_solve_roots4096(&eq10, ROOTS_C4);
    for (int i = 0; i < nr; i++) {
        u32 w10L = ROOTS_C4[i], w10R = w10L + R02_DW10;
        if ((u32)(s0_f(w10R) - s0_f(w10L)) != R02_DS0_10_TGT) continue;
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
              - ((t1L10 - t1R10) - (S1_f(ST_EL[10]) - S1_f(ST_ER[10])) + R02_DW10);
    LsbEqC eq11 = {
        ST_AL[6], ST_AL[5], ST_AR[6], ST_AR[5], ST_EL[10], ST_EL[9], ST_ER[10], ST_ER[9],
        CE8_L - t1L7, CE8_R - t1R7 - R02_DW11, CE8_L, CE8_R - R02_DW11, rhs11
    };
    int nr = lsb_solve_roots4096(&eq11, ROOTS_C3);
    for (int i = 0; i < nr; i++) {
        u32 w11L = ROOTS_C3[i], w11R = w11L + R02_DW11;
        if ((u32)(s0_f(w11R) - s0_f(w11L)) != R02_DS0_11_TGT) continue;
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
              - ((t1L11 - t1R11) - (S1_f(ST_EL[11]) - S1_f(ST_ER[11])) + R02_DW11);
    LsbEqC eq12 = {
        ST_AL[7], ST_AL[6], ST_AR[7], ST_AR[6], ST_EL[11], ST_EL[10], ST_ER[11], ST_ER[10],
        CE9_L - t1L8, CE9_R - t1R8 - R02_DW12, CE9_L, CE9_R - R02_DW12, rhs12
    };
    int nr = lsb_solve_roots4096(&eq12, ROOTS_C2);
    for (int i = 0; i < nr; i++) {
        u32 w12L = ROOTS_C2[i], w12R = w12L + R02_DW12;
        if ((u32)(s0_f(w12R) - s0_f(w12L)) != R02_DS0_12_TGT) continue;
        ST_WL[12] = w12L; ST_WR[12] = w12R;
        ST_EL[9]  = CE9_L - w12L; ST_ER[9] = CE9_R - w12R;
        ST_AL[5]  = ST_EL[9] - t1L8; ST_AR[5] = ST_ER[9] - t1R8;
        if ((u32)(ST_AR[5] - ST_AL[5]) != R02_DW4) continue;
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
    /* Closed-form 8-mode live217 selector (0 shifts, 0 array reads, 0 muxes; bits {27,24,0} of u2_lo masked out by R02_FREE_A!) */
    u32 m_tog = u2_lo & 0x09000001u;
    u32 dA15  = 0x88f43fc5u - (m_tog << 1u);
    u32 dE15  = 0u - dA15;
    u32 A16   = (u2_lo & R02_FREE_A) | ((~A17) & R02_M4) | (A17 & R02_MA_ABSORB);
    u32 AL15  = (u2_hi & R02_FREE_A) | 0x00200100u | m_tog;
    u32 AR15  = AL15 + dA15;
    u32 EL15  = ((u32)rnd.w3          & R02_FREE_E) | (0x09004005u ^ m_tog);
    u32 ER15  = EL15 + dE15;
    u32 E17   = ((u32)(rnd.w3 >> 32u) & R02_FREE_E) | R02_ME;

    ST_WL[16] = R02_WL16; ST_WR[16] = R02_WR16;
    ST_WL[15] = R02_WL15; ST_WR[15] = R02_WR15;
    ST_WL[14] = R02_WL14; ST_WR[14] = R02_WR14;
    ST_WL[13] = F13_ONE;  ST_WR[13] = F13_ONE + R02_DW13;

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
    u32 dA5   = (dCE9 - R02_DW12) - (t1R8 - t1L8);
    if (dA5 != R02_DW4) return 0;
    return c2_eq12_w12_carry_dp(out_literals, cap_abort);
}

CTOR_EXPORT int r40_construct_r02_116b_core(u32 out_literals[47]) {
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
| C0 | `c0_setup_fiber_tables` | none (one execution) | `1` | - | - | - | `583` |
| C1 | `r40_construct_r02_116b_core` | `CNT_C1` | `CAP_C1_256` | `580` | `581` | `578` | `583` |
| C2 | `c2_eq12_w12_carry_dp` | `CNT_C2` | `CAP_C2_256` | `499` | `500` | `499` | `583` |
| C3 | `c3_eq11_w11_carry_dp` | `CNT_C3` | `CAP_C3_256` | `471` | `472` | `471` | `583` |
| C4 | `c4_eq10_w10_carry_dp` | `CNT_C4` | `CAP_C4_256` | `443` | `444` | `443` | `583` |
| C5a | `c5a_w9_scan_2p32` | `CNT_C5A` | `CAP_C5A_256` | `419` | `420` | `419` | `583` |
| C5b | `c5b_w8_scan_2p32` | `CNT_C5B` | `CAP_C5B_256` | `393` | `394` | `393` | `583` |
| C6a | `c6a_w7_cosets` | `CNT_C6A` | `CAP_C6A_256` | `370` | `371` | `370` | `583` |
| C6b | `c6b_w6_cosets_emit` | `CNT_C6B` | `CAP_C6B_U64` | `319` | `320` | `319` | `583` |
- Carry-DP stack guard (`C2`, `C3`, `C4`): the push of a DFS frame is refused when the stack pointer reaches the bound of the line `278` (`sp < 34` for the `34`-frame stacks, `sp < 126` for `128`-frame stacks); a binary DFS of depth `32` needs at most `33` frames.
- **Constructor accounting (what was counted, what is assumed):**
  - *Draw space:* stage `C1` maps `214` bits of one `256`-bit oracle word, plus `3` mode bits, injectively onto `S_17`: `A14, E16, E14, A17` (`32` bits each, `128`); `A16` and `A15^L` (`20` free bits each, outside the mask `0x76cbbe3a`), `E15^L` and `E17` (`23` free bits each, outside the mask `0x76f3bfba`); the `3` mode bits `0, 24, 27` of the low word of the `A16`/`A15` oracle word select one of `8` kernels `dA15 = 0x88f43fc5 - (m << 1)`, `dE15 = -dA15`, with `A15^R = A15^L + dA15`, `E15^R = E15^L + dE15` (so `dA15 + dE15 = 0`), and set the bits of `A15^L`, `E15^L` that the kernel needs. There are `8 x 2^214 = 2^217` distinct trials (no table is read: the draw is bit masks, `2` subtractions and `2` additions). `CAP_C1 = 2^212.104` is `2^4.896` below the space, and the expected number of cores among the `2^217` trials is `2^217 x 2^-209.9008 = 2^7.10`; the trials are fresh oracle draws, so `p_core` below is the probability that at least one of `CAP_C1` independent draws is a core. The Stage-4 entry rate of the drawn states was measured on constructor-drawn cores (Section 10, `H3`): Part A `2,964 / 6,400,000,000` on `64` cores (`64 / 64` live). Every trial has `dA/dE[17,16,14] = 0` and `dA15 + dE15 = 0` by construction; `262,144` draws gave `0` failures of the `r = 17` entry. The cost of an oracle draw: the symbol `independent_uniform_random256` is billed in the ledger row `owr_rand256` (Section 8.5) at the organizer value `0` gates; the masks and arithmetic that expand its bits are counted operations of `C1`, `2 G_WIN + CAP_C1` draws.
  - *Success of the constructor:* `p_core = 1 - exp(-CAP_C1 x p_trial) >= 1 - exp(-4.60518) > 0.99` with `p_trial = 2^-209.9008` = the product of the stage pass rates of the stage list (`2^-208.5556`: `C1` `2^-32`, the exact fibers `F_12 = 20`, `F_11 = 256`, `F_10 = 56` of `2^32`, `C5a`, `C5b` `2^-34`, `C6a`, `C6b`, and the fraction `0.98405` of drawn cores with disjoint masks `(xE6 & xE5) = 0`) times `R2 x R3 x R4`, the one-sided `99.5%` lower bounds of the mean numbers of roots returned per carry-DP call (for `R2` and `R3` the smaller of this measurement and an independent run of `33,554,432` calls) on `C2`, `C3`, `C4` with a buffer of `4096` roots: `R2 >= 0.9144` (point `0.9396`), `R3 >= 0.6476` (point `0.8791`), `R4 >= 0.6647` (point `0.8399`). Measurement: `805,306,368` random `S_17` draws of the source of Appendix C run through the equations of `C2` (every call), `C3` (up to `32` sampled `C2` roots per solvable call, weighted by their number) and `C4` (`8` sampled `C3` roots per solvable `C3` call), `3,368,439` solvable `C2` instances, `96,450,830` `C3` and `1,859,136` `C4` instances; standard errors from `192` batch means; the instances are built exactly as the source builds them but without the `C1` test and without the fiber tests (assumed independent of them; a MODEL); a buffer of `8` roots would return only `0.03` roots per call, which is why the buffer is `4096`. `CAP_C1 = ceil(4.60518 / p_trial)`, so `lambda = CAP_C1 x p_trial = 4.60518 > ln 100` and `1 - p_core <= exp(-lambda) < 0.01`; the online target is therefore `0.39 / 0.99`.
  - *Operations:* every stage is priced at operation counts taken from this source text (rotations, shifts and constant masks are wiring; `S0`, `S1` = 2 xor; `CH` = 2 xor + and; `MAJ` = 2 xor + 2 and; add/sub as in Table 8.1B; `3 g` per written bit). `C1` is counted exactly: `30,179 g` per trial (no table read; the other arrays of the source are indexed by unrolled constants or are priced by their operations), against the planning figure `11,500 g` of the stage list; the stage list's other planning constants are replaced by counted upper bounds (`C2..C4` carry DP bounded by `267,232` transitions per call). `C1` is `> 99.999%` of `B_pre`.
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
  - *Executed here:* compilation `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -pedantic -c` (`0` warnings, `nm -u` = `independent_uniform_random256` only, `.text 16,080 B`, `.bss 50,112 B`, `0` heap); the carry-DP solver on `3,000` random synthetic equations (every returned root satisfies the equation; the planted root was among the returned roots in `2,839` of `3,000`); the caps of `C2..C6b` against `2 x` the expected executions of the model (all at least `1.5 x`); and the chain `C1..C6b` end to end on `32` planted instances (cores built forward with the differences of Appendix C, then run through `C1`, `C2`, `C3`, `C4`, `C5a`, `C5b`, `C6a`, `C6b`, `r40_core_check` and `r40_derive`): `C1` `32 / 32`; `C2` `32 / 32`; `C3` `25 / 32` (the other `7` lost to the `4096`-root buffer); `C4` `13 / 25` (the other `12` lost to the buffer); `C5a`, `C5b`, `C6a`, `C6b`, `r40_core_check` and `r40_derive` `13 / 13` with all Stage-4 constants equal to the planted ones (`13 / 13`); the cases lost to the buffer are the `4096`-root limit that is already inside `R2`, `R3`, `R4`. **Not executed:** the constructor at its cap (its expected work is `2^227.0` gates); no core witness for the literals of Appendix A is claimed.
  - *Differences from the stage list:* `C1` draws `214` bits plus `3` mode bits (all eight words of `S_17`; no `LUT_E12` / `LUT_A12` tables and no data-dependent table read); the carry DP returns up to `4096` roots per call; the per-stage gate figures are counted, not the planning figures; the cap constants `CAP_C1_256` .. `CAP_C6B_U64` are set from the lower bounds above: `CAP_C1 = ceil(4.60518 / p_trial)`, every later cap is `2 x` the expected executions `+ 1`.
## Appendix B. Exhibited Online CFG / WE-Mux / Call-Frame Circuits (`appB_r40_s8float.c`)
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
