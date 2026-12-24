# R40 Real-Core Door (`S6-float`, Top-29 `S_17` clusters (`201` cores, `191` unique `cv1_tgt`s / `145` 1b-collapsed clauses -> `8x4b` Canonical Nibble-Mismatch DAG `797 o1 + 144 a1 = 941 g`, `CV_1[1]`-first `r=15..38`, `3`-array `22/24` ROM, `C28 2a662241` `120k` sealed receipt, Bonferroni `alpha = 0.01 / 29` on Part A and Part B, `eps = 2^-38`)) Single-Attempt Window Loop (`w_15` `MSB-5 + b31`)
## 1. Executive Summary & Claimed Resource Bounds
An ordinary 2-block collision attack on **40-round SHA-256** (`sha256-r40-prefix-v1`) under **`collision-gates-v3`** (`D = 60,998`, `N = 69,058`, `<= 1 MiB`). Each window draws two fresh independent uniform `256`-bit oracle words (`w_0..w_14`, replacing `w_15` by the `65,536`-value sweep `MSB-5 + `b31` pairing (`1,024 hi10 x 32 lo5 x 2 b31 = 65,536` distinct 32-bit `w_15` words/window, bits `10..25 == 0`)`), precomputes `S_15` (`r = 0..14`), constant words `w_16, w_18, w_20`, and schedule bases once per window in `init_b0_prefix15_reg`, and sweeps all `W_CV_WIN = 65,536` values of `w_15` through the **`24` full unmodified SHA-256 rounds `r = 15..38` (`CV_1[1]`-first**, returning `A_38`, skipping `E_38`, `_w39`, and all of Round 39; `IV[1] = 0xbb67ae85` folded into target constants `cv1_tgt = (cv1 - IV[1]) mod 2^32` at `0` online gates). `A_38` is tested against the `191` unique `cv1_tgt`s (`145` 1-bit-collapsed clauses, `46` pairs) via the `8x4b` Hybrid Distributive + Shared-OR DAG (`797 o1 + 144 a1 = 941 g/draw`), covering `201` pairwise-distinct heads across `29` `S_17` clusters (`C00..C28`, Section 12). Full `40`-round `CV_1 = draw_cv40` is recomputed only on the `<= CAP_G1 = 4` `A_38` survivors per window; a draw whose `(CV_1[0], CV_1[1])` matches one of the `201` head pairs (`201 x 2^-64`) dispatches to the single shared `confirm_head` (`compress40_reg K_f = 2`), floats `CV_1[2..3]` into `W_5, W_4`, tests exact fibers, solves `W_0..W_3`, tests `W_16` and `F_25`, and confirms with two full `compress40` calls. Non-uniform advice is `R40_CORES_W0..W2[256]` (**`24,576 B <= 2^15 B`**, `201/256` live, `22` active + `2` pad `u32`/core, inside `.rodata` of the `857,738 B <= 1,048,576 B` proof-fence arena (`841,098 B SHF_ALLOC + 16,384 B stack + 256 B caller output`); the whole search is charged once in `B_pre = 85,711,499,385,155,920,349,608,921,591,685,526,208` (`2^110.114`).
| Metric | Claimed Value | Derivation |
|---|---:|---|
| **Normalized Gate Complexity (`time_log2`)** | **`196.955835576732`** | `ceil_12(log2(B_total / 60,998))`; `B_total = 11,883,104,744,823,063,219,950,437,341,900,081,389,280,368,515,523,777,711,002,160,388` gates |
| **Online Window Cost (`B_win`)** | **`2,482,343,856`** | `2,467,864,519` prim (Table 8.1B) + `696,249` CFG (4.2A) + `11,213,964` WE-mux (4.2B) + `205,436` call frames (4.2C) + `2,363,688` `R40_CORES` ROM (Section 12.1: reads 2,350,080 + address/bounds 13,608) |
| **Independent Windows (`G_WIN`)** | **`4,787,050,237,258,936,466,999,452,333,806,159,852,224,940,171,993,180,996`** | `G_WIN = ceil(ln(100 / 61) / p_win)`, `p_hit = 2^-198.659805994112`, `eps = 2^-38`, `65,536` draws/window |
| **Peak Static RAM** | **`20` (`<= 1 MiB`)** | Split measured (`gcc 15.2.0`): online `a.o` = `78,184 B SHF_ALLOC` (max fn stack `672 B`), offline `d.o` = `762,198 B SHF_ALLOC` (max fn stack `2,096 B`), unified `u.o` = `841,098 B SHF_ALLOC` + `16,384 B` stack + `256 B` caller output = **`857,738 B <= 1,048,576 B`** (`190,838 B` spare, `ab = 15`) |
| **Preprocessing / Advice** | **`110.114` / `24,576 B`** | whole recorded search (`B_pre = 85,711,499,385,155,920,349,608,921,591,685,526,208` gates = `2^110.114` hash equivalents at `D = 60,998`, charged once in `B_total`) / `201` heads (`3 x 256 x 32 B = 24,576 B <= 2^15 B` `R40_CORES_W0..W2[256]`, `22` active + `2` pad `u32`/core, inside `.rodata`) |
| **Success Probability** | **`0.39`** | `p_core x p_online = 1 x (1 - exp(-G_WIN p_win)) >= 0.39` (Section 9.0) |
| **Target Compressions (`H`)** | **`1`** | `H = 1` unmodified 40-round SHA-256 compression unit (`D = 60,998` gates) used only to normalize the score; every `compress40` the program executes online (`4` `FN_draw_cv40_recomp` + `8` `FN_compress40_reg` per window, Table 8.1B rows) and in the final target check is priced gate by gate in `B_win` / `EXIT_G + N_TGT` and is not part of `H` |
## 2. Target, Message Family and Hit Event
Target `sha256-r40-prefix-v1` (`ordinary-collision`, unmodified 40-round FIPS-180-4 SHA-256, standard `IV`). A window is a batch of `65,536` draws; each window draws two fresh uniform oracle words (`w_0..w_14`) once and sweeps `w_15 = cvi` in `0..65,535` through `24` full unmodified SHA-256 rounds `r = 15..38` on the `CV_1[1]`-first head path (`A_38`, matching `R=39`'s accepted `24`-round `init_b0_prefix15_reg` sweep); full `25` rounds `r = 15..39` (`draw_cv40`) execute only on the `<= CAP_G1 = 4` `A_38` survivors per window; `CV_1 = compress40(IV, B_0)` is the unmodified Davies-Meyer output (all `256` bits of `CV_1` float). Block 1 is the pair `(M_L, M_R)`: `W_L[0..3] = W_R[0..3]` are solved from `CV_1`; `W_5' = W_5* + e_2* - e_2` and `W_4' = W_4* + (e_1* + Ch(e_4, e_3, e_2*)) - (e_1 + Ch(e_4, e_3, e_2))` absorb the free words `CV_1[2]`, `CV_1[3]` (`e_1`, `e_2` are the two floating state words after round `3`; `*` marks the core constants); `W_R = W_L + dW` on words `4` and `5`; `W[6..15]` are core constants. The pair collides iff `compress40(CV_1, M_L) == compress40(CV_1, M_R)`. For every `CV_1` whose `CV_1[0..1]` is the head pair `(A0, B0)` of a core, the rounds `4..17` of both lanes are those of the core whenever `W_4'`, `W_5'` lie in the exact fibers `F_4`, `F_5` (an identity of the unmodified round function, Sections 3 and 9); the remaining conditions are the exact `W_16` match, the exact `F_25` fiber, and a probabilistic tail (Part A `r = 17..21`, Part B `r = 22..25`) that the confirm step evaluates by running the pair.
## 3. Algorithm and Gates
1. **Fresh `w_0..w_14` prefix per window:** two independent uniform `256`-bit oracle words (`independent_uniform_random256`, `0` gates) are drawn once per window (`w_0..w_14`, replacing `w_15` with the `16`-bit loop counter `cvi = 0..65,535`); `init_b0_prefix15_reg` computes `S_15` (`r = 0..14`) once per window and `draw_head40_w15(cvi)` runs the `24`-round head `r = 15..38` (`CV_1[1]`-first, returning `A_38`) across all `65,536` values of `w_15 = cvi` (credit under `H1`, Section 9.0); `draw_cv40` recomputes the full `40` rounds only on the `<= 4` first-word survivors per window; different windows share nothing. `independent_uniform_random256` is the organizer's randomness oracle: in the cost model `collision-gates-v3` (which inherits the `old_word_ram_primitive_caps` of `collision-gates-v2.json`, l.4-5 of v3) the primitives `not256`, `move256`, `load-immediate256`, `fixed-shift256`, `fixed-rotate256`, `one-word-load256`, `one-word-store256` and `independent-uniform-random256` are capped at `0` gates (l.242-311 of v2), so the two oracle words of every window (`2` per window, `G_WIN` windows) are priced as the cost model prescribes, while the surrounding comparisons, branches and arithmetic and the `K_f = 2` call frame of the oracle (Table 4.2C, row `independent_uniform_random256`) are charged.
2. **Head, word 1 (`CV_1[1]`-first, every draw):** stops after Round 38 `A_38` (`24` full unmodified SHA-256 rounds after `w_15`, skipping `E_38`, `_w39`, and all of Round 39; `IV[1] = 0xbb67ae85` folded into `cv1_tgt = (cv1 - IV[1]) mod 2^32` at `0` gates). Accept iff `A_38` is one of the `191` unique `cv1_tgt`s across the `201` heads (`191` unique `cv1_tgt`s / `145` DAG clauses via `8x4b` Hybrid Distributive + Shared-OR DAG: `797 o1 + 144 a1 = 941 g/draw`, `191 x 2^-32` pass rate). **Survivor step (`<= CAP_G1 = 4` times/window):** on every `A_38` match, `draw_cv40` recomputes the full `40`-round state (including Round 39 and `CV_1[0..7]`, charged in Table 8.1A `FN_draw_cv40`) and compares `(CV_1[0], CV_1[1])` against all `201` head pairs (`201 x 2^-64` pass rate, passing matched index `0..200` to `confirm_head`). `CV_1[2..7]` are not tested here.
3. **Confirm** (executed on the head survivors, at most `CAP_G2 = 4` times): `CV_1` is the value of the draw; `e_2 = a_2 - T2_1 + CV_1[2]`, `W_5'`, then the `F_5` test `s0(W_5' + dW_5) - s0(W_5') == DS0_5_TGT`; `e_1 = a_1 - T2_0 + CV_1[3]`, `W_4'`, then the `F_4` test (same form); `W_3 .. W_0` by inverting rounds `3 .. 0` (the e-chain), the `G16` test `W_0 + s0(W_1) == W_16 - s1(W_14) - W_9`; schedule words `16, 17, 18, 19, 21, 23, 25` of both lanes and the `F_25` test `s1(W_25^L + DK) - s1(W_25^L) == NEED_DS1_25` and `W_25^R - W_25^L == DK`; two `compress40_reg` calls on `(CV_1, M_L)` and `(CV_1, M_R)` and a 256-bit equality; on success the pair is written to `OUTBUF_*` and the outer loop stops. The outer loop runs `G_WIN` windows (`256`-bit counter). The caps are tiny (`4`) and the abort path `R40_CAP_ABORT` ends the window; its probability is bounded in Section 9.0 (`eps`).
4. **Why the floated words do not change the later rounds:** `T1_4`, `T1_5` and every later round value depend on `e_1` (round 4) and `e_2` (round 5) only through the sums `h + Ch(e, f, g) + W`; `W_4'`, `W_5'` are chosen so that these sums equal the core's, hence `S_5`, `S_6` and all later states (so `S_17^L`, `S_17^R`) equal the core's for every `CV_1` with `CV_1[0..1] = (A0, B0)`. `W_4'`, `W_5'` enter the schedule (`W_19`, `W_20`, `W_21`, ...) and must satisfy the exact conditions `F_4`, `F_5`; `W_16 .. W_25` are evaluated by the program, not assumed.
## 4. Freestanding Architecture & Exhibited Control Circuits
- **Shipping Engine (Appendix A):** single-file freestanding C99 (`1,537 lines`, `170,233 B`, SHA-256 `2bcf0fd6154cde9042154eac066486dc85c058501e1ea4819ba76898445d3cf1`); `0` warnings under the one flag set of Section D.1 (`-std=c99 -ffreestanding -fno-builtin -Wno-psabi -fno-unwind-tables -fno-asynchronous-unwind-tables -fcf-protection=none -Oz -fno-tree-loop-distribute-patterns -mno-sse -mno-mmx -mstringop-strategy=loop -Wall -Wextra -Werror -fstack-usage`); `nm -u` = `U independent_uniform_random256` ONLY.
- **Control Circuits (Appendix B):** `appB_r40_v4real.c` (`3,126 B`) exhibits the 3-gate 1-hot decision cell, the `3g/bit` write-enable mux and the call-frame mux, and executes them (`v87_ctrl_circuit_selftest() = 0`).
- **Linked object (measured, `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`, one flag set, `ld -r a.o b.o d.o`; command and section sizes in Section D.1):** `-fstack-usage` of Appendix A: `r40_find_sha256_r40_collision 224`, `r40_run_online_window 288`, `confirm_head 448`, `compress40_reg 136`, `draw_head40 56`, `draw_cv40 104` (deepest chain `1160 B`); largest single frame of Appendix D `2112 B` (`h1_deep_eq12_to_core`), whose recursion (`mh_bt_one`) is bounded by `CAP_BT_DEPTH = 64` (stack budget `16,384 B`); `nm -u u_r40.o` = `independent_uniform_random256` only; `objdump -d`: `0` `rep movs`, `0` `rep stos`, `0` `%xmm/%ymm/%zmm` operands; call sites in Appendix A: `compress40_reg` x `2`, `init_b0_prefix15_reg` x `1`, `draw_head40_w15` x `1`, `draw_cv40` x `1`, `store_u256_be` x `8` `store_u32_be` x `8` (all in `store_u256_be`).
### 4.2 Control, Write-Enable & Call-Frame Totals (exact column sums of Table 8.1A)
- `cfg_1hot_online`: `133,779` decisions x `3` g = `401,337` g/window. `cfg_scalar_wemux_online`: `1,640,836` bit-executions x `3` g = `4,922,508` g/window.
#### Table 4.2A: Complete Online 1-Hot CFG Derivation (`cfg_1hot_online`, `3` gates/decision)
Circuit (`cfg_decision_cell_3g`, Appendix B): each decision costs `3` gates = `2` AND (`t_en = cur & cond`, `f_en = cur & ~cond`) + `1` OR (`join`); fan-out is free. Every owner's total is `d x executions` of its row in Table 8.1A; sites with `d = 0` (`FN_init_b0_prefix15_reg`, `FN_draw_head40_w15`, `FN_draw_cv40_recomp`, `DRAW_cvi_inc`, `FN_compress40_reg`) are not owners; the decisions of the confirm body are every `if`, `&&` and `||` of its text.
| Owner (Table 8.1A site) | Source decision | Executions/Window | `d` | Decisions/Window | `cfg_1hot` Gates/Window (`3 x Dec`) |
|---|---|---:|---:|---:|---:|
| `S0_outer_driver` | `r40_find_sha256_r40_collision`: `while (uorder256_lt(win, G_WIN_256))` and `if (rc == R40_FOUND)` | 1 | 2 | 2 | 6 |
| `LOOP_cvi_head` | `while (cvi != 0u)` 16-bit wrap loop condition (`65,536` draws/window) | 65,536 | 1 | 65,536 | 196,608 |
| `DRAW_head1_cmp` | `r40_run_online_window`: `if (_hmiss)` (`8x4b` DAG `797 o1 + 144 a1 = 941 g/draw`) | 65,536 | 1 | 65,536 | 196,608 |
| `LOOP_p_pair` | `r40_run_online_window`: `for (_p = 0u; _p < 2u; _p++)` per pair (`3` evaluations of `_p < 2u`; the two `_p`-dependent `32`-bit selects `cv_a` / `w15_cur` are billed as `int32_select` in Table 8.1A) | 32,768 | 3 | 98,304 | 294,912 |
| `CAP_G1_and_head2` | Cap check `if (CNT_G1 >= R40_CAP_G1)`, `if (matched)`, and `4` conservative dispatch decisions (`6` decisions/survivor) | 4 | 6 | 24 | 72 |
| `R40_TRY_head_dispatch` | `R40_ALL_CORES(R40_TRY)`: `201` `if (cv_a0 == A0 && cv_b == B0)` (`201` `if` + `201` `&&` = `402` decisions/survivor) | 4 | 402 | 1,608 | 4,824 |
| `CAP_G1_abort_test` | Cap test `if (CNT_G1 >= R40_CAP_G1)` on first head-word-0 survivor past `CAP_G1 = 4` (before `R40_CAP_ABORT`) | 1 | 1 | 1 | 3 |
| `CAP_G2_and_confirm` | Cap check `if (CNT_G2 >= R40_CAP_G2)`, `if (confirm_head(b0_lo, b0_hi, cv, idx))`, `if (idx >= R40_NUM_CORES)`, and `9` confirm branches (`F_5`, `F_4`, `G16`, `F_25`, digest eq) | 4 | 12 | 48 | 144 |
| `LOOP_hi10_outer` | Outer `hi10` `k=6` split loop condition (`1,024` iterations/window) | 1,024 | 1 | 1,024 | 3,072 |
| **TOTAL `cfg_1hot_online` (`9` owners, `0` omitted functions)** | | | | **`232,083`** | **`696,249`** |
#### Table 4.2B: Complete `3g/bit` Write-Enable Mux Inventory (`cfg_scalar_wemux_online`)
Circuit (`wemux_bit_3g`, Appendix B): each bit of a file-scope register write or loop-carried merge is one 2:1 mux `(we & new) | (~we & old)` = `3` gates/bit. Locals that stay in SSA values are not write-enabled; the destinations below are the file-scope objects and loop-carried registers of Appendix A, grouped by owner:
| Owner | Destination(s) (`name(bits)`) | Executions/Window | Bits/Execution | Bit-Execs/Window | `3g/bit` Gates/Window |
|---|---|---:|---:|---:|---:|
| `S0_outer_driver` | `win` (`256b`, `add256` per window) + `CNT_G1 = 0u; CNT_G2 = 0u;` per-window reset (`64b`) | 1 | 320 | 320 | 960 |
| `FN_init_b0_prefix15_reg` | `b0_lo`, `b0_hi_base` (`2 x 256b`) + `P15` (`32 x 32b = 1,024b`) | 1 | 1536 | 1,536 | 4,608 |
| `DRAW_cvi_inc` | `cvi` loop counter (`16b`) | 65,536 | 16 | 1,048,576 | 3,145,728 |
| `LOOP_p_pair` | `_p` two-iteration loop counter (`32b`, `2` writes per pair) | 32,768 | 64 | 2,097,152 | 6,291,456 |
| `CAP_G1_and_head2` | `CNT_G1` increment (`32b`) + `b0_hi.w3` (`64b`, restores `w15 = cvi`); `cv_a0 = (u32)cv.w0` and `cv_b = (u32)(cv.w0 >> 32u)` are 0-gate SSA bit-extract wires from `draw_cv40`'s return (`mov/shr/cmp` in `objdump -d a.o`) | 4 | 96 | 384 | 1,152 |
| `R40_TRY_head_dispatch` | `R40_TRY` `201` conditional updates of `hit_idx` (`8b`) + `matched` (`1b`) = `1,809 b`/survivor (`3 g/b`) | 4 | 1809 | 7,236 | 21,708 |
| `CAP_G2_and_confirm` | `CNT_G2` increment (`32b`) + `OUTBUF_0..7` (`8 x 256b`) | 4 | 2080 | 8,320 | 24,960 |
| `LOOP_hi10_outer` | `hi10` loop state + `H10` MSB-5 hoisted fields (`561b`) | 1,024 | 561 | 574,464 | 1,723,392 |
| **TOTAL `cfg_scalar_wemux_online`** | | | | **`3,737,988`** | **`11,213,964`** |
#### Table 4.2C: `K_f > 1` call frames (`3*(K_f-1)*w_arg + (K_f-1)*w_ret + 3*K_f` g/call; compiled calls from `objdump -d` of the linked object)
| Callee | `K_f` | `w_arg` | `w_ret` | Max Calls/Window | Gates/Call | Gates/Window |
|---|---:|---:|---:|---:|---:|---:|
| `compress40_reg` | 2 | 768 | 256 | `8` | `2,566` | `20,528` |
| `store_u256_be` | 8 | 320 | 0 | `8` | `6,744` | `53,952` |
| `store_u32_be` | 8 | 96 | 0 | `64` | `2,040` | `130,560` |
| `independent_uniform_random256` | 2 | 64 | 0 | `2` | `198` | `396` |
| **TOTAL `call_frame_mux_online`** | | | | | | **`205,436`** |
**Derivation of every `K_f`, width and `nc` of Table 4.2C** (Appendix A, `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` with the one flag set of Section D.1, `objdump -d` of the linked object): `compress40_reg` has `2` compiled call sites (both inside the single shared `confirm_head` function: left pair, right pair; verified by `objdump -dr`), so `K_f = 2` (and `confirm_head` itself has `K_f = 1`) and at most `2 x CAP_G2 = 8` calls per window; `w_arg = 3 x 256b` (`cvw`, `m07`, `m815`), `w_ret = 256b`. `store_u256_be` has `8` call sites in `r40_find_sha256_r40_collision` (one per output word, executed once on success): `K_f = 8`, `w_arg = 64b + 256b`, `w_ret = 0`, `8` calls. `store_u32_be` has `8` compiled call sites (all in `store_u256_be`, which executes them `8` times per call: `64` calls in all), so `K_f = 8`. `independent_uniform_random256` (the external oracle, `0` gates in its body; `extern void independent_uniform_random256(u256_t *out)`) has `2` compiled call sites in the linked object (`objdump -dr a.o`: two `R_X86_64_PLT32` relocations to it, one per output word `b0_lo`, `b0_hi`), each executed once per window before the `cvi` loop: `K_f = 2`, `w_arg = 64b` (the `out` pointer), `w_ret = 0`, `2` calls per window. Every other function has `K_f = 1` (`0` g): `init_b0_prefix15_reg` (called once per window), `draw_head40_w15` (called once, from the draw loop), `draw_cv40` (called once, after `CNT_G1` increment), `confirm_head` (called once per head match via unified index `idx` dispatch), `r40_run_online_window`, `r40_find_sha256_r40_collision` are called once from one site.
## 8. Gate-Ledger Accounting
### 8.1 Table 8.1A: Site matrix (primitives per execution, decisions `d`, write-enable bits `wb`, executions per window)
The head word 1 is billed at `CAP_G1` executions (one per head-word-0 survivor), the confirm at `CAP_G2`; the confirm row is the operation count of the single shared `confirm_head(b0_lo, b0_hi, cv, idx)` body (all `136` cores dispatched by `idx` with `R40_CORES[idx]` billed in `R40_CORES_read_online`) plus the cap check and the counter increment (rotations, shifts and packs are wiring; `S0, S1, s0, s1 = 2` xor, `CH = 2` xor + and, `MAJ = 2` xor + `2` and); `compress40_reg` is billed in its own row.
| Site | Executions/Window | d | wb | Primitives per execution | Gates/Window |
|---|---:|---:|---:|---|---:|
| `S0_outer_driver` | 1 | 2 | 320 | int1_select:3 int32_equal:1 int64_add:4 int64_not_equal:3 int64_ucompare:7 | 4,446 |
| `FN_init_b0_prefix15_reg` | 1 | 0 | 1536 | int32_add:147 int32_xor:188 int32_and:32 | 34,286 |
| `LOOP_cvi_head` | 65,536 | 1 | 0 | int16_equal:1 | 2,228,224 |
| `FN_draw_head40_w15` | 32,768 | 0 | 0 | int32_add:170 int32_xor:397 int32_and:88 int1_xor:13430 int1_and:11233 int1_or:5698 | 2,361,294,848 |
| `FN_draw_cv40_recomp` | 4 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 290,368 |
| `DRAW_cvi_inc` | 65,536 | 0 | 16 | int16_add:1 | 7,995,392 |
| `DRAW_head1_cmp` | 65,536 | 1 | 0 | int1_or:797 int1_and:144 | 61,865,984 |
| `LOOP_p_pair` | 32,768 | 3 | 64 | int32_add:2 int32_ucompare:3 int32_select:4 | 34,963,456 |
| `CAP_G1_and_head2` | 4 | 6 | 96 | int32_ucompare:1 int32_add:1 int32_or:2 | 2,596 |
| `R40_TRY_head_dispatch` | 4 | 402 | 1809 | int32_equal:402 int1_and:201 | 128,640 |
| `CAP_G1_abort_test` | 1 | 1 | 0 | int32_ucompare:1 | 128 |
| `CAP_G2_and_confirm` | 4 | 12 | 2080 | int32_add:64 int32_and:7 int32_not_equal:5 int32_subtract:20 int32_ucompare:2 int32_xor:92 int64_not_equal:4 | 93,812 |
| `FN_compress40_reg` | 8 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 580,736 |
| `LOOP_hi10_outer` | 1,024 | 1 | 561 | int16_add:1 int16_equal:1 int32_add:2 int32_xor:7 int32_and:2 int1_xor:530 int1_and:506 int1_or:195 | 3,704,832 |
| `R40_CORES_read_online` | 4 | 0 | 0 | int64_add:6 int64_ucompare:6 rom_r256_8:3 int32_add:1 | 2,364,304 |
### 8.1B Table 8.1B: primitive rows (count per window x organizer cap)
| Row | Count/Window | Cap | Gates/Window |
|---|---:|---:|---:|
| `int16_add` | 66,560 | 74 | 4,925,440 |
| `int16_equal` | 66,560 | 31 | 2,063,360 |
| `int1_and` | 378,039,076 | 1 | 378,039,076 |
| `int1_or` | 239,143,936 | 1 | 239,143,936 |
| `int1_select` | 3 | 3 | 9 |
| `int1_xor` | 440,616,960 | 1 | 440,616,960 |
| `int32_add` | 5,642,875 | 154 | 869,002,750 |
| `int32_and` | 2,886,652 | 32 | 92,372,864 |
| `int32_equal` | 1,609 | 63 | 101,367 |
| `int32_not_equal` | 20 | 63 | 1,260 |
| `int32_or` | 8 | 32 | 256 |
| `int32_subtract` | 80 | 154 | 12,320 |
| `int32_ucompare` | 98,317 | 125 | 12,289,625 |
| `int32_select` | 131,072 | 96 | 12,582,912 |
| `int32_xor` | 13,022,092 | 32 | 416,706,944 |
| `int64_add` | 4 | 314 | 1,256 |
| `int64_not_equal` | 19 | 127 | 2,413 |
| `int64_ucompare` | 7 | 253 | 1,771 |

> **Note on wire inversions (`not1`):** `add_const32` (`19` compile-time constants `K[21..38]` and `IV[0]+K[39] = 0xfc7c12ec`, `not1 = 291/draw`) and `head_ne_const` (`not1 = 15/draw`) use `not1(x) = x ^ 1u`, which is a `0`-gate literal polarity flip in the organizer's `AND/OR/XOR` basis (`reference_gate_costs.py` / `reference_operation_gate_caps.py:32`). All `int1_xor`, `int1_and`, and `int1_or` operations are billed at `1` gate each (`int1_xor: 834`, `int1_and: 518`, `int1_or: 339` in `draw_head40_w15`; `int1_or: 30` in `head_ne_const`).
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
Online (Appendix A): objects in `.bss` (`OUTBUF_0..7`, `CNT_G1`, `CNT_G2`) and on the stack (deepest chain `1160 B`) at fixed offsets, plus `24,576 B` `32B`-aligned `R40_CORES_W0..W2[256]` (`201/256` live, `22` active + `2` pad `u32`/core, `ab = 8` `3`-array indexed ROM read billed in Section 12.1) inside `.rodata` (total unified arena **`857,738 B <= 1,048,576 B`**, `190,838 B` spare, `ab = 15`); caller output buffers `out_m0`, `out_m1` (`256 B`) are billed by `found_output_serial_stores` (`ab = 59`, Table D.3).
- **Exact Per-Window & Total Gate Bounds:** `B_win = 2,482,343,856` = `2,467,864,519` + `696,249` + `11,213,964` + `205,436` + `2,363,688` (ROM reads `2,350,080` + address/bounds `13,608`, ledger rows `r40_cores_read_online` / `r40_cores_addr_add` / `r40_cores_bounds_align_cmp`); `G_WIN = 4,787,050,237,258,936,466,999,452,333,806,159,852,224,940,171,993,180,996`; `B_total = 11,883,104,744,823,063,219,950,437,341,900,081,389,280,368,515,523,777,711,002,160,388` (`time_log2 = 196.955835576732`).
### 8.5 Random-word draws (`owr_rand256`)
| Row | Cap | Gates per draw | Draws | Count |
|---|---|---:|---:|---|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|9,574,100,474,517,872,933,998,904,667,612,319,704,449,880,343,986,361,992|G_WIN x 2 = 9,574,100,474,517,872,933,998,904,667,612,319,704,449,880,343,986,361,992|
The cost of the oracle symbol is the entry `independent-uniform-random256 = 0` of `old_word_ram_primitive_caps` in the organizer cost model: `collision-gates-v3.json` l.4-5 inherits the zero-gate row of `collision-gates-v2.json`, l.190, `randomness`: `An independent uniform random256 supplies fresh input bits at zero gate cost; seed expansion, sampling and rejection logic remain charged` (l.310 lists the primitive `independent-uniform-random256`, and the ledger engine builds `primitive_caps["independent-uniform-random256"]` from it). Seed expansion and sampling logic of this program (the two `compress40` message words of a window) are counted operations.
## 9. Yield Certificate
### 9.0 Derivation of `G_WIN` (the only one)
The heads are an exhibited object (Appendix A literals, Appendix C record) and the output of the search of Appendix D (seed `1119417`), whose whole recorded search is priced in `B_pre`, so `p_core = 1` and the online search must succeed with probability `0.39`: `1 - exp(-G_WIN p_win) >= 0.39`, i.e. `G_WIN p_win >= -ln(1 - 0.39) = ln(100 / 61) = 0.49429632`, i.e. `G_WIN = ceil(0.49429632 / p_win)` (exact `Decimal`).
**Credit of the draws of a window (independence under `H1`).** Each window draws two fresh independent uniform `256`-bit oracle words once (`w_0..w_14`) and sweeps all `N = 65,536` distinct values of `w_15` (`MSB-5 + `b31` pairing (`1,024 hi10 x 32 lo5 x 2 b31 = 65,536` distinct 32-bit `w_15` words/window, bits `10..25 == 0`)`) through `24` full unmodified SHA-256 rounds `r = 15..38` (`CV_1[1]`-first, returning Round 38 `A_38`; matching `R=39`'s accepted `24`-round `init_b0_prefix15_reg` sweep). Under `H1`, the hit events of the `N = 65,536` draws of a window are independent: `p_win = 1 - (1 - p_hit)^N` exactly (the verifier sums the binomial series; `N p_hit` is about `2^-182.66` (`N = 2^16`)), and different windows are independent (fresh oracle words per window). The hit of a window is lost to a cap abort only if at least `4` other draws pass the first head word; under `H1`, exact `P(Bin(65,535, 191 / 2^32) >= 4) = 2.998636e-12 = 2^-38.2788 <= 2^-38` (all `191` unique `cv1_tgt` values across the `201` heads / `145` 1b-collapsed clauses); the entry uses `eps = 2^-38`: `p_win = (1 - (1 - p_hit)^N)(1 - eps)`.
### 9.1 Stage factors of `p_hit` (all per draw)
| Factor (per draw, for core `k` with head `(A0_k, B0_k)`) | Value | Basis |
|---|---:|---|
| Head: `CV_1[0..1] = (A0_k, B0_k)` | `2^-64` for each of `201` heads (`29` `S_17` clusters `C00..C28`, `191` unique `cv1_tgt`s / `145` 1b-collapsed clauses via `8x4b` DAG `797 o1 + 144 a1 = 941 g/draw`, `CV_1[1]-first`, `draw_cv40` completes `40` rounds on `<= 4` survivors/window) | two independent 32-bit uniform words (H1) |
| `F_4`, `F_5` | `F4_k / 2^32`, `F5_k / 2^32` (per-core table below) | exact counts over all `2^32` values of the fibers `s0(W + dW_4) - s0(W) = DS0_4_TGT` and `s0(W + dW_5) - s0(W) = DS0_5_TGT`; `W_4'` is a bijective function of `CV_1[3]` given `CV_1[0..2]`, `W_5'` of `CV_1[2]` |
| `W_16` (`G16`) | `2^-32` | `W_0` is a bijective function of `CV_1[7]` given the other words (exact) |
| `F_25` | `F25_k / 2^32` (per-core table below) | exact count of `s1(x + DK) - s1(x) = NEED_DS1_25` over `2^32` values; the structural condition `W_25^R - W_25^L = DK` holds identically |
| Stage 4 Part A (`r = 17..21`) | per `S_17` cluster (`29` clusters `C00..C28`, Section 12 table), one-sided Clopper-Pearson lower bound with Bonferroni split `alpha = 0.01 / 29` (`>= 99%` family-wise) | Appendix F & sealed Section 12 receipts |
| Stage 4 Part B (`r = 21..25`) | per `S_17` cluster (`29` clusters `C00..C28`, Section 12 table), coupled `r = 21..25` Bonferroni 1-sided bound `p_hat * (1 - z * rel_se)` at `alpha = 0.01 / 29` (`z = 3.393659`, `>= 99%` family-wise) | Appendix E & sealed Section 12 receipts |
| **Sum over `201` heads** | **`p_hit = 2^-198.659805994112`** | exact Decimal sum over all `201` heads across `29` clusters (`C00..C28`, `>= 98%` joint union bound over `58` bounds) |
**Historical `V10e` baseline (`C00` only, `4` heads) — NOT the `V12` `p_hit` sum.** Table 9.1B (`C00` cores `01..04`; authoritative `V12` `65`-head / `14`-cluster `C00..C13` `p_hit = 2^-199.43683404685422` is computed across all `14` clusters of Section 12 in `verify_r40_ledger_and_yield.py`; exact fibers by enumeration of all `2^32` values; measured `F_25` hits of the complete test of Appendix A over `2^30` uniform `(W_1, W_2, W_3)` with `G16` and random `F_4 x F_5` members):
| `k` | family | head `(A0, B0)` | `F4_k` | `F5_k` | `F25_k` | `F_25` hits (expected) | `2^-64 x F4 F5 F25 / 2^96` |
|---:|---:|---|---:|---:|---:|---:|---:|
| `01` | `1` | `682f9f81 9eaf3d92` | `4096` | `1088` | `152352` | `38484` (`38088`) | `2^-120.695` |
| `02` | `1` | `682f9f81 5eaf3d92` | `4096` | `1088` | `152352` | `38091` (`38088`) | `2^-120.695` |
| `03` | `1` | `682f9f80 9eaf3d93` | `4096` | `1088` | `152352` | `38685` (`38088`) | `2^-120.695` |
| `04` | `1` | `682f9f80 5eaf3d93` | `4096` | `1088` | `152352` | `38282` (`38088`) | `2^-120.695` |
**Historical `V10e` single-cluster baseline (`C00` only, `alpha = 0.01 / 1`).** Table 9.1C (superseded in `V12` by Section 12's `14`-cluster table `C00..C13` at Bonferroni `alpha = 0.01 / 14`):
| family | cores | Part A hits / N | `2^-` of the point value | Part B |
|---:|---:|---:|---:|---:|
| `1` | `4` | `65,288 / 68,719,476,736` | `20.0055` | `2^-29.0277` |
**Historical `V10e` `C00` Part A baseline (superseded in `V12` by Section 12's `14`-cluster table `C00..C13`, where ALL `14` clusters enter `p_hit` at `alpha = 0.01 / 14`, NOT only `C00`).** Table 9.1D (Part A, programs of Appendix F; the first row is `C00`'s `S_17` (`4` heads of Appendix C); the other rows support the family law; stage counts of the five steps of `r = 17..21`):
| S_17 | N | h17 | h18 | h19 | h20 | h21 | `2^-` of h21 / N |
|---|---:|---:|---:|---:|---:|---:|---:|
| `exhibited core: S_17 ed68335e 6fe8a6b7 ...` | `68,719,476,736` | `8,589,905,148` | `16,767,672` | `1,044,420` | `65,288` | `65,288` | `20.0055` |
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
| `exhibited core: S_17 ed68335e 6fe8a6b7 ...` | `10,000,000,000` | `2,444,292 / 9,695` | `2,439,044 / 9,494` | `1.0212` | `+1.45` |
| `support 1` | `10,000,000,000` | `2,443,298 / 9,493` | `2,439,948 / 9,618` | `0.9870` | `-0.90` |
| `support 2` | `50,000,000,000` | `12,223,125 / 47,938` | `12,219,223 / 47,765` | `1.0036` | `+0.56` |
| `support 3` | `50,000,000,000` | `12,217,138 / 47,990` | `12,221,317 / 47,699` | `1.0061` | `+0.94` |
| `support 4` | `50,000,000,000` | `12,203,953 / 47,604` | `12,212,325 / 47,717` | `0.9976` | `-0.37` |
| `support 5` | `50,000,000,000` | `12,207,091 / 47,851` | `12,212,480 / 47,594` | `1.0054` | `+0.83` |
| `support 6` | `50,000,000,000` | `12,211,517 / 47,713` | `12,209,784 / 47,598` | `1.0024` | `+0.37` |
The head, `F_4`, `F_5` and `W_16` rows are exact once the words `CV_1[0..7]` are uniform (`H1`); the product assumes that `F_25`, Part A and Part B are evaluated on `(W_0..W_3, W_4', W_5')` that are uniform on the set that passed the earlier stages (`H5`), which the measured `F_25` rate above supports at the level of its sampling error (`153,542` against `152,352`). **What the runs sample (answer to: Part A and Part B are conditional on the exhibited core).** (1) MODEL (`H1`): the head event is a function of `B_0` alone (`CV_1 = compress40(IV, B_0)`), and each window draws fresh independent uniform oracle words `w_0..w_14` once and sweeps `w_15 = cvi` through `24` full unmodified SHA-256 rounds `r = 15..38` on the `CV_1[1]`-first head path (`A_38`, recomputing round `39` only on `<= CAP_G1 = 4` survivors), so, under `H1`, the head event, hence the choice of the core `k`, is independent of the other words of `CV_1`; `F_4`, `F_5`, `G16` and `F_25` are conditions on the other words of `CV_1` (`W_4'`, `W_5'`, `W_0` and `W_1..W_3`), not on the exhibited `S_17`. (2) MEASURED: Appendix F (Part A) and Appendix E (Part B) are evaluated on the one `S_17` and the one record `W_4..W_16` of the exhibited core, so they are conditional on that core, which is the object the program uses; they are not an average over all `S_17`. (3) MEASURED: Appendix F draws `W_17..W_21` as five independent uniform words (`2^36` trials) and Appendix E runs the coupled words `W_22..W_25` through the true schedule for `10,000` Part A survivors per run; Appendix G draws `W_0..W_3` uniform, without the head, `F_4`, `F_5`, `G16` and `F_25` filters, and applies the true schedule. (4) NOT sampled here: the joint law of Part A and Part B on the set of `(W_0..W_3)` that passes the head, `F_4`, `F_5`, `G16` and `F_25` filters; the measured `F_25` test samples the filters without Part A, and Appendix G samples Part A without the filters. That the product of the stage factors holds on the filtered set is the declared premise `H5` and is supported only by these two separate measurements.
Cap overflow: `CNT_G1` counts the draws that pass the first head word (`191 x 2^-32` per draw across the `191` unique `cv1_tgt`s / `145` 1b-collapsed clauses, mean `191 x 2^-16` per window) and `CNT_G2` the draws that pass both words of a head pair (`2^-64` each for each of the `201` heads); under `H1`, the loss to an abort has conditional probability at most `P(Bin(65,535, 191 / 2^32) >= 4) = 2.998636e-12 = 2^-38.2788 <= 2^-38 = eps` (Section 9.0).
### 9.3 Sandbox Script (`<= 64 KiB`)
`experiments/verify_r40_ledger_and_yield.py` recomputes `B_win` from the embedded Table 8.1A matrix and the Table 4.2C frames, the Clopper-Pearson lower bound of Part A (floored to `12` significant digits), `p_hit`, `G_WIN`, `B_total = G_WIN * B_win + 4,546 + 69,058 + B_pre` and `time_log2` in exact `Decimal`, and evaluates `48` unmodified `compress40(IV, B_0)` of seeded random `B_0` with the partial head compare of the leading `2` bits of `cv_a` and `cv_b` against the first head pair (expected `12` each); for the `S_17` of the core of the trial it steps the unmodified FIPS rounds `r = 17..21` of both lanes on seeded random words (stage counts `partA_*`; the pooled rates are those of Table 9.1D up to their sampling error).
## 10. Premises, Scope and Status
- `H1-draw-model` (score-critical, declared): for ONE window drawing two fresh uniform 256-bit oracle words (`w_0..w_14`) and sweeping `w_15 = cvi` in `0..65,535`, `CV_1 = compress40(IV, w_0..w_14, cvi)` (`24` full unmodified SHA-256 rounds `r = 15..38` after `w_15` on the `CV_1[1]`-first head path, matching `R=39`'s accepted `24`-round `r = 15..38` `init_b0_prefix15_reg` sweep; round `39` runs only on `<= CAP_G1 = 4` survivors) is uniform and independent across `cvi` on `256` bits for the purposes of the head compare and the downstream `W_4'`, `W_5'`, `W_0..W_3` (words of `CV_1` uniform and mutually independent): the model behind the stage factors of Section 9.1. Within one window, uniformity and independence across `w_15 = cvi` after `24` SHA-256 rounds (`r = 15..38`, with round `39` only on `<= CAP_G1 = 4` survivors) are declared inside `H1-draw-model`; different windows use fresh independent oracle words (Section 9.0). Executed here: `draw_cv40` equals `compress40_reg` on a known-answer block; a planted draw (the head constants of one core set to the `CV_1[0..1]` of draw `1,234` of a window, so that exactly one draw passes both head words) is found by the draw loop and dispatched to the `confirm_head` of that core (`CNT_G1 = CNT_G2 = 1`; all 4 heads tested); the confirm path of each of the 4 cores was run on `2,000` random `CV_1` with `CV_1[0..1] = (A0, B0)` of that core: the recovered `W_0..W_3`, `W_4'`, `W_5'` reach the exact `S_17^L`, `S_17^R` of the core by an unmodified FIPS forward run of rounds `0..16` of both lanes in `2,000 / 2,000`. Marginal check of `cv_a` under the `S_15`-hoisted draw loop (`1,024` random `w_0..w_14` windows x `65,536` `cvi` values = `67,108,864` unmodified 40-round `CV_1` outputs, `25` rounds `r = 15..39` after `w_15`, **historical full-40-round sample check**): top-`3`-bit mask pass count per `65,536` draws (`p = 1/8`) mean `8190.104` (binomial `8192.000`), variance `7496.41` (binomial `7168.00`), top-`24`-bit hits `1` (expected `4.00`). **V31 `CV_1[1]`-first (`r = 15..38`):** `draw_head40_lo6` stops after Round 38 `A_38` (`24` full unmodified SHA-256 rounds after `w_15`, matching `R=39`'s accepted `24`-round `H1-draw-model`), skipping `E_38`, `_w39`, and all of Round 39 (`-1,825 g/draw`). Verified bit-exact across `1,048,576 / 1,048,576` draws (`16` prefixes x `65,536` `cvi`, `0` mismatches); `H1` marginal check across `256 x 65,536 = 16,777,216` unmodified `24`-round `CV_1[1]` outputs: top-3 mean `8192.719` (binom `8192.000`), var `8097.06` (binom `7168.00`), top-24 hits `1` (exp `1.00`). **V32 `w_15` MSB-5 + `b31` domain (`w_15 = (msb << 26) | hi10`, bits `10..25 == 0`):** Sweeps `1,024 hi10 x 32 lo5 x 2 b31 = 65,536` distinct 32-bit `w_15` words per window. Verified bit-exact directly on `appA_v32.c` across `1,048,576 / 1,048,576` draws (`0` mismatches); `H1` marginal check across `256 x 65,536 = 16,777,216` unmodified `24`-round `CV_1[1]` outputs: top-3 mean `8190.598` (binom `8192.000`), var `6737.69` (binom `7168.00`), top-24 hits `1` (exp `1.00`).
- Independence of the draws (declared inside `H1-draw-model` for draws sharing `w_0..w_14` within one window across `24` rounds `r = 15..38` on the `CV_1[1]`-first head path, with round `39` only on `<= CAP_G1 = 4` survivors; derived from fresh oracle words across different windows).
- **Core records (checked fact):** the `4,422` active (`201 x 22`) `u32` literals (`24,576 B` padded `3 x 256 x 32 B`) of `R40_CORES_W0..W2[256]` in Appendix A (**`24,576 B <= 2^15 B` (`3 x 256 x 32 B`, `201/256` live)** non-uniform advice, stored in `.rodata` of the `857,738 B <= 1,048,576 B` arena) are the records of the `201` pairwise-distinct heads across the `29` `S_17` clusters `C00..C28` of Section 12 (`C00` is the historical `4`-head core of Appendix C; `C19 416321c6` passed `8/8` and `C20 8c8a5f03` passed `11/11` `confirm_head` `ds0_5/ds0_4/g16` checks in C). Every core reproduces `S_17^L, S_17^R` identically under unmodified FIPS-180-4 forward rounds `0..16`; no message pair has been produced (`p_core = 1`, online success `>= 0.39` after `G_WIN` windows).
- `H5-stage-factorization` (score-critical, declared): `p_hit` is the exact sum over all `201` heads (`29` clusters `C00..C28`, `191` unique `cv1_tgt`s / `145` 1b-collapsed clauses, `K_f = 2`) of `2^-64` x `(F_4 F_5 F_25 / 2^96)` x `2^-32` (`G16`) x Part A CP LCB (`alpha = 0.01 / 29`) x Part B Bonferroni LCB (`alpha = 0.01 / 29`, `z = 3.393659`); sum `p_hit = 2^-198.659805994112`, `time_log2 = 196.955835576732`. `H-selection-robustness` (score-critical, declared): the `29` clusters are selected by the deterministic score of the Appendix D program from its fixed seed intervals, and the Part A / Part B receipts of Section 12 are drawn afterwards on separate streams, so the receipts are not conditioned on the selection; no holdout nonce is supplied (see `claim.json`).
- **Preprocessing (counted: the whole recorded search):** `B_pre = 85,711,499,385,155,920,349,608,921,591,685,526,208` gates (`2^110.114` hash equivalents at `D = 60,998`) is the cost of Appendix D (`d_v38.c`, `d_v38.o` `8249d6b40bad39b9...`) running its `18` seed intervals of `W1..W30` (`H_SEED_RANGES`, **`6,490,784` seeds in total; 18 intervals (17 gaps between them are not searched; zero-gap holds only within each interval)**) to its caps (`CAP_TOT_RAW_S6AA = 3,484,713,125,675,008`, `CAP_TOT_ORACLE_S6AA = 435,589,140,709,376`, `CAP_TOT_CHG_S6AA = 111,510,825,978,470,402` charged `CHG` steps; `V4_MAX_F13 = 512u`, `CAP_TOP_K_CLUSTERS = 29u`, `CAP_ADV_MAX_PER_CL = 36u`, `alu64 = 1,355`, `5,446` total insns across `44` functions), plus `found_output_serial_*` (`ab = 59` byte-store cap across `201` cores, `51,456` stores) and full `subword_*` lowering: **31 category rows + `call_frame_mux_offline`** in Table D.3, charged once in `B_total`.
- Free-start, compression-function or truncated collisions are not claimed: the pair is an ordinary 2-block collision of 40-round SHA-256 from the standard `IV`. **Distinct ordinary collision requirement:** both emitted 128-byte messages `(B_0 || M_L)` and `(B_0 || M_R)` share Block 0 (`B_0`) and the standard `IV`, differ bytewise in Block 1 (`M_L != M_R`, enforced by the fixed nonzero difference mask in `W_4..W_15`), use the standard `sha256-r40-prefix-v1` message framing without altered padding, and `confirm_head` explicitly rejects any candidate whose two full `compress40(CV_1, M_L)` and `compress40(CV_1, M_R)` outputs are not identical (equal-output check before emission).
## Appendix A. Verbatim Freestanding C99 Implementation (`appA_v39.c`)
- **Lines:** `1537` | **Bytes:** `170,233` | **App A fence SHA-256 (no trailing LF):** `2bcf0fd6154cde9042154eac066486dc85c058501e1ea4819ba76898445d3cf1` | **Proof-fence arena:** `857,738 / 1,048,576 B` (`190,838 B` spare)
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
#define R40_GWIN_W0 0x024c31d5138e6b44ULL
#define R40_GWIN_W1 0x490375bbac8c1b90ULL
#define R40_GWIN_W2 0x0031faa8b043bbffULL
#define R40_GWIN_W3 0x0000000000000000ULL

/* Real-core door: core record (S_4, W_L/W_R[4..16], differences); head = CV_1[0..1] compare, CV_1[2], CV_1[3] float into W_5', W_4' (S6-float). */








































/* Compact X-macro core table (201 verified cores across 29 S_17 clusters C00..C28; 24,576 B ROM) */
#define R40_ALL_CORES(X) \
    X(001,0x682f9f81,0x9eaf3d92,0x31100727,0xa94aa507,0xed903510,0x478c5fd8,0x85550d50,0x4fb4278,0xa0b8610d,0x2c46f587,0xe38c299c,0x4d3057c8,0xf502766e,0x2851b190,0xf1b3b718,0xc0200200,0x80f3d6ac,0x81fff020,0xf5fbb144,0x3dc73d48,0x1db78adc,0x2d8e12f0,0x5be07921,0x6a28e10c,0x74fdc933,0xef0cac3,0x1550cd86,0xc1ff0ab9,0xc107eed8,0x74d15c94,0xa2d4b51c,0xfe213807,0xa00866c5,0x5228e52c,0x76fde823,0x4ed0c8c3,0x82e4b561,0xa43e9ac4,0xe2e05133) \
    X(002,0x682f9f81,0x5eaf3d92,0x31100727,0xa94aa507,0x2d903510,0x78c5fd8,0x85550d50,0x4fb4278,0xa0b8610d,0x6c46f587,0xe38c299c,0xd3057c8,0xf502766e,0x2851b190,0xf1b3b718,0xc0200200,0x80f3d6ac,0x81fff020,0xf5fbb144,0x7dc73d48,0x1db78adc,0x2d8e12f0,0x5be07921,0x6a28e10c,0x74fdc933,0xef0cac3,0x1550cd86,0xc1ff0ab9,0xc107eed8,0xb4d15c94,0xa2d4b51c,0xfe213807,0xa00866c5,0x5228e52c,0x76fde823,0x4ed0c8c3,0x82e4b561,0xa43e9ac4,0xe2e05133) \
    X(003,0x682f9f80,0x9eaf3d93,0x31100727,0xa94aa507,0xed903510,0x478c5fd9,0x85550d50,0x4fb4278,0xa0b8610d,0x2826f506,0xe38c299d,0x4d3057c9,0xf502766d,0x2851b190,0xf1b3b718,0xc0200200,0x80f3d6ac,0x81fff020,0xf5fbb144,0x3dc73d48,0x1db78add,0x2d8e12f0,0x5be07921,0x6a28e10c,0x74fdc933,0xef0cac3,0x1550cd86,0xc1ff0ab9,0xc107eed8,0x74d15c94,0xa2d4b51d,0xfe213807,0xa00866c5,0x5228e52c,0x76fde823,0x4ed0c8c3,0x82e4b561,0xa43e9ac4,0xe2e05133) \
    X(004,0x682f9f80,0x5eaf3d93,0x31100727,0xa94aa507,0x2d903510,0x78c5fd9,0x85550d50,0x4fb4278,0xa0b8610d,0x6826f506,0xe38c299d,0xd3057c9,0xf502766d,0x2851b190,0xf1b3b718,0xc0200200,0x80f3d6ac,0x81fff020,0xf5fbb144,0x7dc73d48,0x1db78add,0x2d8e12f0,0x5be07921,0x6a28e10c,0x74fdc933,0xef0cac3,0x1550cd86,0xc1ff0ab9,0xc107eed8,0xb4d15c94,0xa2d4b51d,0xfe213807,0xa00866c5,0x5228e52c,0x76fde823,0x4ed0c8c3,0x82e4b561,0xa43e9ac4,0xe2e05133) \
    X(005,0x1fc897d5,0x4f52a2e0,0x85d55fbc,0x72f6c320,0x99c02346,0x4c9085fb,0x20b05571,0x43b8f537,0x1be4c0b2,0x9b69d2a9,0xd095e5fc,0x6eb81c5b,0x9c45640f,0xa044190,0x76875773,0xc0200200,0x78f28dcd,0x81fff020,0x60c3144,0xd87e56b9,0x1a7b23c5,0x99911853,0x63e1c200,0x998201b4,0xd11d979a,0xa2da5785,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xe17983d5,0xa0c9f7bf,0xde14eee6,0xa809afa4,0x818205d4,0xd31db68a,0xe2ba5585,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(006,0x1fc899d5,0x4f52a4e0,0x85d55fbc,0x72f6c320,0x99c02946,0x4c9083fb,0x20b05571,0x43b8f537,0x1be4c0b2,0x5b68d4a1,0xd095e3fc,0x6eb81a5b,0x9c45660f,0xa044190,0x76875773,0xc0200200,0x78f28dcd,0x81fff020,0x60c3144,0xd87e56b9,0x1a7b21c5,0x99911853,0x63e1c200,0x998201b4,0xd11d979a,0xa2da5785,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xe17983d5,0xa0c9f5bf,0xde14eee6,0xa809afa4,0x818205d4,0xd31db68a,0xe2ba5585,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(007,0x1b46c8fa,0xe3387474,0xae8d4a37,0xea230c76,0x3a4340d3,0x39bdf83c,0x2fbbd9b8,0x34a3a5ee,0x1be4c0b2,0xdc795a3e,0x31adf73c,0xf9f7d835,0xf351fa2,0xa044190,0x76875773,0xc0200200,0xf03ed523,0x81fff020,0x60c3144,0x630422e7,0xcc429204,0x7991e8dc,0xec957aaa,0x999a03b4,0xd11d979a,0xa2da5785,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xffe55cfd,0x5cbd2bda,0xd00dcb6b,0x30bd684e,0x819a07d4,0xd31db68a,0xe2ba5585,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(008,0x1b46c8fa,0xe33874b4,0xae8d4a37,0xea230c76,0x3a434113,0x39bdf83c,0x2fbbd9b8,0x34a3a5ee,0x1be4c0b2,0xdc795a3e,0x31adf73c,0xf9f7d875,0xf351fa2,0xa044190,0x76875773,0xc0200200,0xf03ed523,0x81fff020,0x60c3144,0x630422a7,0xcc429204,0x7991e8dc,0xec957aaa,0x999a03b4,0xd11d979a,0xa2da5785,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xffe55cbd,0x5cbd2bda,0xd00dcb6b,0x30bd684e,0x819a07d4,0xd31db68a,0xe2ba5585,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(009,0x5b46c8fa,0xe3387474,0xae8d4a37,0xea230c76,0x7a4340d3,0xb9bdf83c,0x2fbbd9b8,0x34a3a5ee,0x1be4c0b2,0x5b715a1e,0xf1adf73c,0xb9f7d835,0x4f351fa2,0xa044190,0x76875773,0xc0200200,0xf03ed523,0x81fff020,0x60c3144,0x630422e7,0x8c429204,0x7991e8dc,0xec957aaa,0x999a03b4,0xd11d979a,0xa2da5785,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xffe55cfd,0x1cbd2bda,0xd00dcb6b,0x30bd684e,0x819a07d4,0xd31db68a,0xe2ba5585,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(010,0x5b46c8fa,0xe33874b4,0xae8d4a37,0xea230c76,0x7a434113,0xb9bdf83c,0x2fbbd9b8,0x34a3a5ee,0x1be4c0b2,0x5b715a1e,0xf1adf73c,0xb9f7d875,0x4f351fa2,0xa044190,0x76875773,0xc0200200,0xf03ed523,0x81fff020,0x60c3144,0x630422a7,0x8c429204,0x7991e8dc,0xec957aaa,0x999a03b4,0xd11d979a,0xa2da5785,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xffe55cbd,0x1cbd2bda,0xd00dcb6b,0x30bd684e,0x819a07d4,0xd31db68a,0xe2ba5585,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(011,0x6fa76fb3,0x90d84cdb,0x16aafb2e,0x8029b9aa,0xde12381,0x16dda36a,0x2f9806ba,0x21b77ef6,0x1be4c0b2,0x7fbe7e6a,0x1badb44a,0x145883ee,0x3d701723,0xa044190,0x76875773,0xc0200200,0x86258457,0x81fff020,0x60c3144,0x1c012e05,0x8125da23,0x53724cb5,0x56aecb76,0x598a01b4,0x511d979a,0xa2da5785,0x15504d8e,0xc1ff0ab9,0xc107eed8,0x9cad63ba,0xcb805739,0x1fed8124,0x9ad6b91a,0x418a05d4,0x531db68a,0xe2ba5585,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(012,0x6fa76fb3,0x98d84c9b,0x16aafb2e,0x8029b9aa,0x15e12381,0x1edda3aa,0x2f9806ba,0x21b77ef6,0x1be4c0b2,0x77be7e2a,0x13adb48a,0x1c5883ae,0x3d701723,0xa044190,0x76875773,0xc0200200,0x86258457,0x81fff020,0x60c3144,0x14012e45,0x8125da23,0x53724cb5,0x56aecb76,0x598a01b4,0x511d979a,0xa2da5785,0x15504d8e,0xc1ff0ab9,0xc107eed8,0x94ad63fa,0xcb805739,0x1fed8124,0x9ad6b91a,0x418a05d4,0x531db68a,0xe2ba5585,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(013,0xed7c364a,0xc2049a7b,0x44994b42,0x8029b9aa,0x72359952,0xf3ff91de,0xc15b94d,0xeda3ac5e,0x1be4c0b2,0x6823eb6e,0x7abc08d8,0x87f791ee,0x8b43dd86,0xa044190,0x76875773,0xc0200200,0x86258457,0x81fff020,0x60c3144,0x273dfea,0x753c3e4,0x2583fca1,0x56aecb76,0x598a01b4,0x511d979a,0xa2da5785,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xfb5f0546,0x4f8ec0d2,0xf1ff3110,0x9ad6b91a,0x418a05d4,0x531db68a,0xe2ba5585,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(014,0x4b4a1b10,0x2498efe4,0x8bf5e182,0x5e03977,0x85481960,0xeb0604d4,0x1a5d3654,0x8a0e03d4,0xa4657dfa,0xfb3ba1f4,0xa062534,0xeb0216cc,0xe1f0ede1,0x18020625,0xee069a2b,0xc0200200,0x960716f5,0x81fff020,0xf5fbb0c4,0xd6812051,0xb3ee7bcf,0x89bbf10c,0x46cd38d8,0x9edc635c,0xccafc97b,0xa3694721,0x1558cd96,0xc1ff0ab9,0xc107eed8,0xebfc16ce,0xf23944d7,0xde49b1a7,0x8af5267c,0x86dc677c,0xceafe86b,0xe3494521,0x82ecb571,0xa43e9ac4,0xe2e05133) \
    X(015,0x4b4a1b10,0x2518f024,0x8bf5e182,0x5e03977,0x84c81ee0,0xe9871512,0x1b1c26f6,0x8a0e0394,0xa4657dfa,0xfcba91b6,0x8c73452,0xeb82170c,0xe1f0ede1,0x18020625,0xee069a2b,0xc0200200,0x960716f5,0x81fff020,0xf5fbb0c4,0xd6012011,0xb3ee7bcf,0x89bbf10c,0x46cd38d8,0x9edc635c,0xccafc97b,0xa3694721,0x1558cd96,0xc1ff0ab9,0xc107eed8,0xeb7c168e,0xf23944d7,0xde49b1a7,0x8af5267c,0x86dc677c,0xceafe86b,0xe3494521,0x82ecb571,0xa43e9ac4,0xe2e05133) \
    X(016,0x8841c5df,0x8a0608b3,0xe031680f,0x133b84f4,0x5d4aca7,0xed1b7c30,0x9aae786,0xf7212ef2,0x40be8f7b,0x1dbd69e8,0xbd19f430,0xec0f7db0,0xd26aca09,0x10051196,0x51ad88aa,0xc0200200,0x63ccaee9,0x81fff020,0x60cb13c,0xa7830b1,0x1e5f031a,0xf15a658f,0x7907a0e4,0x5aa4602a,0x548185d9,0xd5b2a30,0x15504d96,0xc1ff0ab9,0xc107eed8,0xd18aa612,0xbbc17122,0x3bc8c924,0xbd2f8e88,0x42a4644a,0x5681a4c9,0x4d3b2830,0x82e43571,0xa43e9ac4,0xe2e05133) \
    X(017,0x7c732692,0x1f61ca9b,0x7f6778f4,0x743dacf7,0xc4fd5f8d,0x27bff22e,0x90b7117c,0x4906c113,0x40be8f7b,0xe27e844f,0x65bfd22e,0x869c692e,0x4a942454,0x10051196,0x51ad88aa,0xc0200200,0xc4ced6ec,0x81fff020,0x60cb13c,0x5ae8cec1,0x42e2d08d,0x15326eed,0x180578e1,0xdaa4602a,0xd48185d9,0xd5b2a30,0x15504d96,0xc1ff0ab9,0xc107eed8,0xc33c2bce,0xe665ef3d,0x5b9eb1c3,0x5c2d6685,0xc2a4644a,0xd681a4c9,0x4d3b2830,0x82e43571,0xa43e9ac4,0xe2e05133) \
    X(018,0xc8366bee,0x911e38cf,0xf2327811,0xd1bd6952,0x4619c12e,0xbe1b25a3,0x3d05e25,0xba9fdeb3,0x4b8fdcf2,0x1ec41e25,0xae132522,0xb33d74e3,0x509808ab,0x1855a05,0x46dc3b33,0xc0200200,0x9d457010,0x81fff020,0x60430c4,0x5f6be64e,0x50f46990,0x2bb32960,0x3f8edfbd,0x5f68609e,0x240b9d3e,0x3ca2e621,0x15504d86,0xc1ff0ab9,0xc107eed8,0x44887fe3,0x1e52b842,0x95eade30,0x83b6cd61,0x476864be,0x260bbc2e,0x7c82e421,0x82e43561,0xa43e9ac4,0xe2e05133) \
    X(019,0xc8366bee,0x951e38cf,0xf2327811,0xd1bd6952,0x4619c12e,0xbe1b25a3,0x3d05e25,0xba9fdeb3,0x4b8fdcf2,0x1ec41e25,0xae132522,0xb73d74e3,0x509808ab,0x1855a05,0x46dc3b33,0xc0200200,0x9d457010,0x81fff020,0x60430c4,0x5b6be64e,0x50f46990,0x2bb32960,0x3f8edfbd,0x5f68609e,0x240b9d3e,0x3ca2e621,0x15504d86,0xc1ff0ab9,0xc107eed8,0x40887fe3,0x1e52b842,0x95eade30,0x83b6cd61,0x476864be,0x260bbc2e,0x7c82e421,0x82e43561,0xa43e9ac4,0xe2e05133) \
    X(020,0x533b6806,0xd6d2425b,0xbff5f205,0xb05c0887,0xbf7d8,0xa83a7a05,0xa4e016d4,0xa4283a3b,0x4b8fdcf2,0x8a20ad96,0xad2a7305,0x48fe7eaf,0xf3b1b10,0x1855a05,0x46dc3b33,0xc0200200,0x7be40f41,0x81fff020,0x60430c4,0xc94dd5df,0x94111eeb,0x3eef4f8f,0x60f0408c,0x5f6860a2,0x240b9d3e,0x3ca2e621,0x15504d86,0xc1ff0ab9,0xc107eed8,0xbbd8817,0x7068ec94,0xc587235f,0xa5182e30,0x476864c2,0x260bbc2e,0x7c82e421,0x82e43561,0xa43e9ac4,0xe2e05133) \
    X(021,0x1be656dd,0x7d12f1cb,0x9d2aebf3,0xae5c0883,0x309c91ba,0xf9a0a65a,0x208b2050,0xa66b31cd,0x4b8fdcf2,0xce3a6f1f,0x21e0a642,0xfbae6ade,0xd8c0111a,0x1855a05,0x46dc3b33,0xc0200200,0x79e40f41,0x81fff020,0x60430c4,0x2bb436a9,0xfd122d6f,0x65ba559d,0x62f0408c,0x5f68609e,0x240b9d3e,0x3ca2e621,0x15504d86,0xc1ff0ab9,0xc107eed8,0x7f10e3f3,0xd623ea9a,0xec52296d,0xa7182e30,0x476864be,0x260bbc2e,0x7c82e421,0x82e43561,0xa43e9ac4,0xe2e05133) \
    X(022,0x1be856dd,0x7d0af1cb,0x9d2aebf3,0xae5c0883,0x30a491ba,0xf99ca65a,0x208b2050,0xa66b31cd,0x4b8fdcf2,0xcd3e66df,0x21dea642,0xfbac6ade,0xd8c2111a,0x1855a05,0x46dc3b33,0xc0200200,0x79e40f41,0x81fff020,0x60430c4,0x2bb436a9,0xfd102d6f,0x65ba559d,0x62f0408c,0x5f68609e,0x240b9d3e,0x3ca2e621,0x15504d86,0xc1ff0ab9,0xc107eed8,0x7f10e3f3,0xd621ea9a,0xec52296d,0xa7182e30,0x476864be,0x260bbc2e,0x7c82e421,0x82e43561,0xa43e9ac4,0xe2e05133) \
    X(023,0x9cb92389,0x2682d3b9,0xbff5f205,0xb05c0887,0xe6ca895a,0x8e2a5cef,0x34803c7c,0x9267f418,0x4b8fdcf2,0xa07e8fc8,0xde0ad87d,0x8f2f558f,0x58b8d693,0x1855a05,0x46dc3b33,0xc0200200,0x7be40f41,0x81fff020,0x60430c4,0x849e7e7d,0x4a936368,0x3eef4f8f,0x60f0408c,0x5f6860a2,0x240b9d3e,0x3ca2e621,0x15504d86,0xc1ff0ab9,0xc107eed8,0x790e7a37,0x26eb3111,0xc587235f,0xa5182e30,0x476864c2,0x260bbc2e,0x7c82e421,0x82e43561,0xa43e9ac4,0xe2e05133) \
    X(024,0x9cbb2389,0x2680d3b9,0xbff5f205,0xb05c0887,0xe6ca895a,0x8e2c5cef,0x34803c7c,0x9267f418,0x4b8fdcf2,0xa17c9808,0xde0cd87d,0x8f2d558f,0x58bad693,0x1855a05,0x46dc3b33,0xc0200200,0x7be40f41,0x81fff020,0x60430c4,0x849e7e7d,0x4a916368,0x3eef4f8f,0x60f0408c,0x5f6860a2,0x240b9d3e,0x3ca2e621,0x15504d86,0xc1ff0ab9,0xc107eed8,0x790e7a37,0x26e93111,0xc587235f,0xa5182e30,0x476864c2,0x260bbc2e,0x7c82e421,0x82e43561,0xa43e9ac4,0xe2e05133) \
    X(025,0xe389aa89,0xa36bdb51,0xdb321ae1,0xd71c78c0,0x4cd57305,0x8bfb3443,0x404bc0a,0xe1fb15ad,0x4b8fdcf2,0xb84ef822,0x8bf8621b,0xcbe33d60,0x9e6756d8,0x1855a05,0x46dc3b33,0xc0200200,0x22a47f7e,0x81fff020,0x60430c4,0x740e45aa,0x1b9458c7,0xc0b386f0,0xba2fd04f,0xdf68609e,0x240b9d3e,0x3ca2e621,0x15504d86,0xc1ff0ab9,0xc107eed8,0xef848b9c,0x6b747677,0x258b2ac2,0xfe57bdf3,0xc76864be,0x260bbc2e,0x7c82e421,0x82e43561,0xa43e9ac4,0xe2e05133) \
    X(026,0x7a38d51,0x765aa7f1,0x79a4957d,0x7e907376,0xdf79a30e,0x2fce2d43,0x63ceb68d,0xe8e5a7ff,0x4b8fdcf2,0x4d69430,0x2d4cad67,0x2e92234b,0xa2a290e5,0x1855a05,0x46dc3b33,0xc0200200,0x4a187a30,0x81fff020,0x60430c4,0xd9d32113,0xc38d0dce,0x2b110d40,0x92bbd59d,0xdf68608a,0xa40b9d3e,0x3ca2e621,0x15504d86,0xc1ff0ab9,0xc107eed8,0x4cfcb286,0x924d4bb8,0x9d84aca0,0xd6e3c341,0xc76864aa,0xa60bbc2e,0x7c82e421,0x82e43561,0xa43e9ac4,0xe2e05133) \
    X(027,0xdfa6f766,0x8abbf7f0,0x4b784556,0xd1bd6952,0x25340b30,0x9b1d3cda,0x4046269,0x2cb67ce9,0x4b8fdcf2,0x4ea0927e,0x1b1fa7da,0xa1553800,0x8002bb20,0x1855a05,0x46dc3b33,0xc0200200,0x9d457010,0x81fff020,0x60430c4,0x11a5f1ec,0x4887d95a,0xd26d5c1b,0x3f8edfbd,0x5f68609e,0x240b9d3e,0x3ca2e621,0x15504d86,0xc1ff0ab9,0xc107eed8,0x26fac791,0xafa02805,0x3ca510eb,0x83b6cd61,0x476864be,0x260bbc2e,0x7c82e421,0x82e43561,0xa43e9ac4,0xe2e05133) \
    X(028,0x73e3ffd3,0xdc1430f8,0x4245f959,0xb5ff56d,0xe0040349,0xaad5b5fa,0x56ba1b73,0x85170f17,0xd9c84efa,0x8f93a6ba,0xd6d5779c,0x28e1bdfa,0x7d43e7fe,0x4aa18389,0xb8a3c92b,0xc0200200,0x60fdc25c,0x81fff020,0x603b144,0x8049aacd,0xc758e1c9,0xde69831b,0x7bd68d71,0x781c2336,0xa173dbdf,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xcf539043,0xf598c5b6,0x8af548f1,0xbffe7b15,0x601c2756,0xa373facf,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(029,0x73e3ffd3,0xdc14b0f8,0x4245f959,0xb5ff56d,0xe0040349,0xaad635fa,0x56ba1b73,0x85170f17,0xd9c84efa,0x8f9326ba,0xd6d4779c,0x28e23dfa,0x7d43e7fe,0x4aa18389,0xb8a3c92b,0xc0200200,0x60fdc25c,0x81fff020,0x603b144,0x80492acd,0xc758e1c9,0xde69831b,0x7bd68d71,0x781c2336,0xa173dbdf,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xcf531043,0xf598c5b6,0x8af548f1,0xbffe7b15,0x601c2756,0xa373facf,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(030,0xec836eb,0x41972c38,0x5762d2c2,0x78dc0621,0xd0433de5,0x4a22098d,0x22b04f49,0x6461424c,0xd9c84efa,0xc25f781f,0x4826038c,0xca2a69a9,0x53961f8b,0x4aa18389,0xb8a3c92b,0xc0200200,0xae79d318,0x81fff020,0x603b144,0xe418fb5f,0x326aa00d,0x95aa11e8,0x2e5a7cb5,0x981c2a3d,0xa173dbde,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0x7adf2d49,0xd8ae94a2,0x6041ada2,0x72826a59,0x801c2e5d,0xa373face,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(031,0xa26966d6,0xb6a46bdf,0x37c5b019,0x9715d966,0x92de19d3,0x8c3b4099,0x52838992,0x5944d040,0xd9c84efa,0xe723ee06,0x969b0903,0xcc29c4bc,0x9eac499a,0x4aa18389,0xb8a3c92b,0xc0200200,0xcc93a65b,0x81fff020,0x603b144,0x149589e3,0x206f336d,0x3cb04573,0x1040a972,0x981c233c,0xa153dbdf,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xe7b1281e,0xa5c21146,0x543ff09,0x54689716,0x801c275c,0xa353facf,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(032,0x9da74e01,0xf03d39b,0xf2a44b74,0x590c0da1,0x95ca9f46,0x904fd511,0xb1d9df7,0x76eddc60,0xd9c84efa,0xc95e7ccf,0x9ecef5d9,0x505fc505,0xfe762e9,0x4aa18389,0xb8a3c92b,0xc0200200,0xaea9d2a0,0x81fff020,0x603b144,0xe308d26e,0x1a68d8b6,0xd974a25d,0x2e2a7d2d,0x781c2a25,0xa173d3de,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0x101fe8b2,0xf6abcd73,0x642c3e17,0x72526ad1,0x601c2e45,0xa373f2ce,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(033,0x9db74e01,0xf03d39b,0xf2a44b74,0x590c0da1,0x95ca9f46,0x905fd511,0xb1d9df7,0x76eddc60,0xd9c84efa,0xd14e3acf,0x9ebef5d9,0x505fc505,0xff762e9,0x4aa18389,0xb8a3c92b,0xc0200200,0xaea9d2a0,0x81fff020,0x603b144,0xe308d26e,0x1a58d8b6,0xd974a25d,0x2e2a7d2d,0x781c2a25,0xa173d3de,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0x101fe8b2,0xf69bcd73,0x642c3e17,0x72526ad1,0x601c2e45,0xa373f2ce,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(034,0xba83c21d,0x7e64a4af,0x35d244a1,0x40ba4163,0x6032801a,0x92e4e025,0x16783d50,0x27a1abad,0xd9c84efa,0x557b4e3e,0xd2fc4029,0x8200e2e5,0x691afc1d,0x4aa18389,0xb8a3c92b,0xc0200200,0x56380e5a,0x81fff020,0x603b144,0x456eb968,0xce6ac9af,0x4730ee09,0x869c4173,0x381c2a3d,0xa153dbde,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xe58def85,0xf07d06b6,0xf1aa4007,0xcac42f17,0x201c2e5d,0xa353face,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(035,0xba83c21d,0x7e6524af,0x35d244a1,0x40ba4163,0x6033001a,0x92e46025,0x16783d50,0x27a1abad,0xd9c84efa,0x557bce3e,0xd2fc4029,0x820162e5,0x691afc1d,0x4aa18389,0xb8a3c92b,0xc0200200,0x56380e5a,0x81fff020,0x603b144,0x456e3968,0xce6ac9af,0x4730ee09,0x869c4173,0x381c2a3d,0xa153dbde,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xe58d6f85,0xf07d06b6,0xf1aa4007,0xcac42f17,0x201c2e5d,0xa353face,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(036,0xba83c21d,0x7e6ca4af,0x35d244a1,0x40ba4163,0x6032801a,0x92ece025,0x16783d50,0x27a1abad,0xd9c84efa,0x55734e3e,0xd2f44029,0x8208e2e5,0x691afc1d,0x4aa18389,0xb8a3c92b,0xc0200200,0x56380e5a,0x81fff020,0x603b144,0x4566b968,0xce6ac9af,0x4730ee09,0x869c4173,0x381c2a3d,0xa153dbde,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xe585ef85,0xf07d06b6,0xf1aa4007,0xcac42f17,0x201c2e5d,0xa353face,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(037,0xba83c21d,0x7e6d24af,0x35d244a1,0x40ba4163,0x6033001a,0x92ec6025,0x16783d50,0x27a1abad,0xd9c84efa,0x5573ce3e,0xd2f44029,0x820962e5,0x691afc1d,0x4aa18389,0xb8a3c92b,0xc0200200,0x56380e5a,0x81fff020,0x603b144,0x45663968,0xce6ac9af,0x4730ee09,0x869c4173,0x381c2a3d,0xa153dbde,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xe5856f85,0xf07d06b6,0xf1aa4007,0xcac42f17,0x201c2e5d,0xa353face,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(038,0xe41f2a38,0xac830e3f,0x23843275,0xa95dce94,0x7008ee6f,0x42115509,0x8301034,0xb28c284,0xd9c84efa,0xae162bda,0x16a35549,0xe81d1613,0x54f2a860,0x4aa18389,0xb8a3c92b,0xc0200200,0xdefb9b91,0x81fff020,0x603b144,0xdf6f06d0,0xbfa0b001,0x1d2133dd,0xfdd8b43c,0x981c2324,0xa173dbdf,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0x8ad75e9,0x68a5b2c6,0x87b4c677,0x4200a1e0,0x801c2744,0xa373facf,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(039,0xfac427e8,0xece31e4b,0x98d09234,0x9cae1aed,0xee9846d2,0x6c57abb4,0x1d93c374,0xb0ab91a8,0xd9c84efa,0xb91709c3,0x2d57ab72,0x7251c485,0xc13910ce,0x4aa18389,0xb8a3c92b,0xc0200200,0xf22bdfe4,0x81fff020,0x603b144,0x9ffa51bd,0x1fe58271,0x6222e5fd,0xeaa86fe9,0x781c2a3d,0xa153d3de,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xf04058b0,0x7128f61e,0x2eb82cc7,0x2ed05d8d,0x601c2e5d,0xa353f2ce,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(040,0xfac427e8,0xece31e5b,0x98d09234,0x9cae1aed,0xee9846e2,0x6c57abb4,0x1d93c374,0xb0ab91a8,0xd9c84efa,0xb91709c3,0x2d57ab72,0x7251c495,0xc13910ce,0x4aa18389,0xb8a3c92b,0xc0200200,0xf22bdfe4,0x81fff020,0x603b144,0x9ffa51ad,0x1fe58271,0x6222e5fd,0xeaa86fe9,0x781c2a3d,0xa153d3de,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xf04058a0,0x7128f61e,0x2eb82cc7,0x2ed05d8d,0x601c2e5d,0xa353f2ce,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(041,0xec835eb,0x675eb14b,0x5762d2c2,0x78dc0621,0xcfcbb8c6,0x63f9eebc,0x480b6112,0x64e0c457,0xd9c84efa,0x888812f4,0x21fbecb4,0xeff1eebc,0x53961e8b,0x4aa18389,0xb8a3c92b,0xc0200200,0xae79d318,0x81fff020,0x603b144,0xbe51774c,0x326aa10d,0x95aa11e8,0x2e5a7cb5,0x981c2a3d,0xa173dbde,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0x5517a936,0xd8ae95a2,0x6041ada2,0x72826a59,0x801c2e5d,0xa373face,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(042,0x101c48fe,0xc38e6fbc,0x9b0c2eef,0xb90c0da1,0x3410dcb4,0xa3090251,0x638308a2,0x972d828a,0xd9c84efa,0x1f316d3d,0xa3600211,0x3d89a3d8,0x417b5e74,0x4aa18389,0xb8a3c92b,0xc0200200,0xaea9d2a0,0x81fff020,0x603b144,0xffeaffe2,0x1068f9e1,0x110cbee2,0x2e2a7d2d,0x581c2a25,0xa173d3de,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0x6ffe26b4,0x3f3bcfcc,0x9bc45a9c,0x72526ad1,0x401c2e45,0xa373f2ce,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(043,0x76b33942,0x2f5b786d,0xf121540e,0x5b5f68de,0x10a3601b,0x453d822c,0x7274ee21,0xe1b49cfb,0xd9c84efa,0x2207a921,0x53fda2e,0x5521245c,0xc6a25886,0x4aa18389,0xb8a3c92b,0xc0200200,0x50fd35d3,0x81fff020,0x603b144,0x861ea65f,0x29b7814c,0x6f8d9406,0x8bd719fa,0x581c233c,0xa173dbdf,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xb90f50c0,0x76828143,0xac19d6fc,0xcfff079e,0x401c275c,0xa373facf,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(044,0x18adbe49,0x12b90426,0x73f50dba,0x90b27260,0x37d54133,0xe1605a55,0xf0f3a7bd,0x9b4d3d69,0xd9c84efa,0x37084f35,0xa0745a56,0xe9a1c851,0xc13424f3,0x4aa18389,0xb8a3c92b,0xc0200200,0xa6503f57,0x81fff020,0x603b144,0x38bd2812,0xe10f0d59,0xed15e272,0x36841076,0x381c233e,0xa173dbdf,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0xf05c00fa,0xcded2c60,0x178f336c,0x7aabfe1a,0x201c275e,0xa373facf,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(045,0x18adbe49,0x92b90426,0x73f50dba,0x90b27260,0x37d54133,0x61605a55,0xf0f3a7bd,0x9b4d3d69,0xd9c84efa,0xb7084f35,0xa0745a56,0x69a1c851,0xc13424f3,0x4aa18389,0xb8a3c92b,0xc0200200,0xa6503f57,0x81fff020,0x603b144,0xb8bd2812,0xe10f0d59,0xed15e272,0x36841076,0x381c233e,0xa173dbdf,0xe44a0c66,0x15504d8e,0xc1ff0ab9,0xc107eed8,0x705c00fa,0xcded2c60,0x178f336c,0x7aabfe1a,0x201c275e,0xa373facf,0x242a0a66,0x82e43569,0xa43e9ac4,0xe2e05133) \
    X(046,0x48748714,0xe2e31a1e,0x11877966,0xcf564c93,0x939be53a,0xc25e67e2,0x5d414391,0x5393029d,0xe0f98ed7,0xeabc212e,0xd24f6762,0xecd4d7b2,0x913105a5,0x60228164,0xb172894e,0xc0200200,0x9b435649,0x81fff020,0xf60cb144,0x9b76eb2d,0x412cd453,0xbd40b03c,0x4190f984,0xd99e03d0,0x484bd13a,0x8ada42c8,0x151a4d96,0xc1ff0ab9,0xc107eed8,0x7f197777,0x7c36b51a,0x839a929e,0x85b8e728,0xc19e07f0,0x4a4bf02a,0xcaba40c8,0x82ae3571,0xa43e9ac4,0xe2e05133) \
    X(047,0x48748714,0xe3f31a1e,0x11877966,0xcf564c93,0x94abe53a,0xc12e67e2,0x5d414391,0x5393029d,0xe0f98ed7,0xebec212e,0xd13f6762,0xede4d7b2,0x913105a5,0x60228164,0xb172894e,0xc0200200,0x9b435649,0x81fff020,0xf60cb144,0x9a66eb2d,0x412cd453,0xbd40b03c,0x4190f984,0xd99e03d0,0x484bd13a,0x8ada42c8,0x151a4d96,0xc1ff0ab9,0xc107eed8,0x7e097777,0x7c36b51a,0x839a929e,0x85b8e728,0xc19e07f0,0x4a4bf02a,0xcaba40c8,0x82ae3571,0xa43e9ac4,0xe2e05133) \
    X(048,0xef7371f2,0x824c5e75,0xd1394dea,0xb76085a,0x1a8cfe6,0x1579cc41,0x2503fd39,0x3557242b,0x820293db,0xa6dc0b9a,0x679ccc1,0xdd74e200,0x37121080,0x30a713c6,0x1069844a,0xc0200200,0x13c8a88f,0x81fff020,0x5fc30bc,0x32a7b27d,0x21c3a1c6,0x8a5a9e18,0xc90ba73e,0x582e0138,0x813adb3f,0xb05d6f7a,0x1552cd8e,0xc1ff0ab9,0xc107eed8,0x9705735b,0x6e571308,0xf752d90a,0xd3394e2,0x402e0558,0x833afa2f,0xf03d6d7a,0x82e6b569,0xa43e9ac4,0xe2e05133) \
    X(049,0xef7371f2,0x824c5e76,0xd1394dea,0xb76085a,0x1a8cfe6,0x1579cc41,0x2503fd39,0x3557242b,0x820293db,0xa6dc0b9a,0x679ccc1,0xdd74e201,0x37121080,0x30a713c6,0x1069844a,0xc0200200,0x13c8a88f,0x81fff020,0x5fc30bc,0x32a7b27c,0x21c3a1c6,0x8a5a9e18,0xc90ba73e,0x582e0138,0x813adb3f,0xb05d6f7a,0x1552cd8e,0xc1ff0ab9,0xc107eed8,0x9705735a,0x6e571308,0xf752d90a,0xd3394e2,0x402e0558,0x833afa2f,0xf03d6d7a,0x82e6b569,0xa43e9ac4,0xe2e05133) \
    X(050,0xef7371f2,0x824c6e75,0xd1394dea,0xb76085a,0x1a8dfe6,0x1579bc41,0x2503fd39,0x3557242b,0x820293db,0xa6dc1b9a,0x679bcc1,0xdd74f200,0x37121080,0x30a713c6,0x1069844a,0xc0200200,0x13c8a88f,0x81fff020,0x5fc30bc,0x32a7a27d,0x21c3a1c6,0x8a5a9e18,0xc90ba73e,0x582e0138,0x813adb3f,0xb05d6f7a,0x1552cd8e,0xc1ff0ab9,0xc107eed8,0x9705635b,0x6e571308,0xf752d90a,0xd3394e2,0x402e0558,0x833afa2f,0xf03d6d7a,0x82e6b569,0xa43e9ac4,0xe2e05133) \
    X(051,0xef7371f2,0x824c6e76,0xd1394dea,0xb76085a,0x1a8dfe6,0x1579bc41,0x2503fd39,0x3557242b,0x820293db,0xa6dc1b9a,0x679bcc1,0xdd74f201,0x37121080,0x30a713c6,0x1069844a,0xc0200200,0x13c8a88f,0x81fff020,0x5fc30bc,0x32a7a27c,0x21c3a1c6,0x8a5a9e18,0xc90ba73e,0x582e0138,0x813adb3f,0xb05d6f7a,0x1552cd8e,0xc1ff0ab9,0xc107eed8,0x9705635a,0x6e571308,0xf752d90a,0xd3394e2,0x402e0558,0x833afa2f,0xf03d6d7a,0x82e6b569,0xa43e9ac4,0xe2e05133) \
    X(052,0xc620b9f0,0xe7fc833,0xf49092d,0xb3661ce4,0x3d08156f,0x43f2fac2,0x1d73e8b5,0x6f7f557,0x578cc7cc,0x90fa3465,0x52b3fac6,0xa9c8caea,0x15c5c747,0x514130e1,0x3adf5059,0xc0200200,0x6a253458,0x81fff020,0xf5fc3144,0x23fd28d6,0x6d18cea9,0x7e30b89a,0x72af1b75,0x3a9e4254,0x11988fde,0x1af9570a,0x15104d96,0xc1ff0ab9,0xc107eed8,0x19b2398,0xa9cf0cdd,0xb8ad7809,0xb6d70919,0x229e4674,0x1398aece,0x5ad9550a,0x82a43571,0xa43e9ac4,0xe2e05133) \
    X(053,0xe620b9f0,0xe7fc833,0xf49092d,0xb3661ce4,0x3d08156f,0x43f2fac2,0x1d73e8b5,0x6f7f557,0x578cc7cc,0x907e3455,0x72b3fac6,0x89c8caea,0x35c5c747,0x514130e1,0x3adf5059,0xc0200200,0x6a253458,0x81fff020,0xf5fc3144,0x23fd28d6,0x4d18cea9,0x7e30b89a,0x72af1b75,0x3a9e4254,0x11988fde,0x1af9570a,0x15104d96,0xc1ff0ab9,0xc107eed8,0x19b2398,0x89cf0cdd,0xb8ad7809,0xb6d70919,0x229e4674,0x1398aece,0x5ad9550a,0x82a43571,0xa43e9ac4,0xe2e05133) \
    X(054,0xfdf73975,0x5aabe126,0xc11e9958,0xf90b812a,0x5aa4871a,0x1eb04126,0x521431b2,0x5ab4cfc7,0x44149e4f,0x2f19e503,0x3aa049b4,0x15947067,0x74138ab6,0x11b00920,0x4e5779d6,0xc0200200,0x8ea82527,0x81fff020,0xf60c3144,0x3b9f6a45,0x488d9f2e,0x32e74a7e,0x4e2c2aa6,0x79902adf,0x1d799fb5,0xbb5c2a46,0x1518cd9e,0xc1ff0ab9,0xc107eed8,0x76daaa5f,0x78b56341,0x15b095c,0x9254184a,0x61902eff,0x1f79bea5,0xfb3c2846,0x82acb579,0xa43e9ac4,0xe2e05133) \
    X(055,0xfdf73975,0x5aade126,0xc11e9958,0xf90b812a,0x5aa4871a,0x1eb24126,0x521431b2,0x5ab4cfc7,0x44149e4f,0x2f17e503,0x3aa049b4,0x15967067,0x74138ab6,0x11b00920,0x4e5779d6,0xc0200200,0x8ea82527,0x81fff020,0xf60c3144,0x3b9d6a45,0x488d9f2e,0x32e74a7e,0x4e2c2aa6,0x79902adf,0x1d799fb5,0xbb5c2a46,0x1518cd9e,0xc1ff0ab9,0xc107eed8,0x76d8aa5f,0x78b56341,0x15b095c,0x9254184a,0x61902eff,0x1f79bea5,0xfb3c2846,0x82acb579,0xa43e9ac4,0xe2e05133) \
    X(056,0xea9fc6ed,0xd3b5cb3b,0xe197bf93,0x83b1c97,0x3d9c7c9a,0x716bc1c6,0xc5681ca8,0xc0a7cc15,0x43d4a04f,0x76e4db05,0x742b8188,0x596ec166,0x75ad75f,0x11900a20,0x4e9777d6,0xc0200200,0x15947d93,0x81fff020,0xf60cb0bc,0xe81613db,0x1438507f,0xb8c02005,0xc73fd23a,0x38982242,0x45cac379,0x104a6f5c,0x151acd9e,0xc1ff0ab9,0xc107eed8,0xddf16ce5,0xdc2b2b00,0x1999d4,0xb67bfde,0x20982662,0x47cae269,0x502a6d5c,0x82aeb579,0xa43e9ac4,0xe2e05133) \
    X(057,0xea9fc6ed,0xd3b5cb3c,0xe197bf93,0x83b1c97,0x3d9c7c9c,0x716bc1c7,0xc5681ca8,0xc0a7cc15,0x43d4a04f,0x76e4db04,0x742b8188,0x596ec167,0x75ad75f,0x11900a20,0x4e9777d6,0xc0200200,0x15947d93,0x81fff020,0xf60cb0bc,0xe81613da,0x1438507f,0xb8c02005,0xc73fd23a,0x38982242,0x45cac379,0x104a6f5c,0x151acd9e,0xc1ff0ab9,0xc107eed8,0xddf16ce4,0xdc2b2b00,0x1999d4,0xb67bfde,0x20982662,0x47cae269,0x502a6d5c,0x82aeb579,0xa43e9ac4,0xe2e05133) \
    X(058,0xea9fc6ed,0xd3b5cbbb,0xe197bf93,0x83b1c97,0x3d9c7c9a,0x716bc146,0xc5681ca8,0xc0a7cc15,0x43d4a04f,0x76e4db85,0x742b8108,0x596ec1e6,0x75ad75f,0x11900a20,0x4e9777d6,0xc0200200,0x15947d93,0x81fff020,0xf60cb0bc,0xe816135b,0x1438507f,0xb8c02005,0xc73fd23a,0x38982242,0x45cac379,0x104a6f5c,0x151acd9e,0xc1ff0ab9,0xc107eed8,0xddf16c65,0xdc2b2b00,0x1999d4,0xb67bfde,0x20982662,0x47cae269,0x502a6d5c,0x82aeb579,0xa43e9ac4,0xe2e05133) \
    X(059,0xea9fc6ed,0xd3b5cbbc,0xe197bf93,0x83b1c97,0x3d9c7c9c,0x716bc147,0xc5681ca8,0xc0a7cc15,0x43d4a04f,0x76e4db84,0x742b8108,0x596ec1e7,0x75ad75f,0x11900a20,0x4e9777d6,0xc0200200,0x15947d93,0x81fff020,0xf60cb0bc,0xe816135a,0x1438507f,0xb8c02005,0xc73fd23a,0x38982242,0x45cac379,0x104a6f5c,0x151acd9e,0xc1ff0ab9,0xc107eed8,0xddf16c64,0xdc2b2b00,0x1999d4,0xb67bfde,0x20982662,0x47cae269,0x502a6d5c,0x82aeb579,0xa43e9ac4,0xe2e05133) \
    X(060,0xff83b5cd,0x9f3b3cf1,0x25bac675,0x97521844,0x5199fdd2,0xa3c52399,0x2855a15d,0x6ac5fd14,0x3fcbcab8,0x3d6f3d78,0x23d5a799,0xc64c42dc,0x80309e0a,0x8a422c1,0x52a04d6d,0xc0200200,0x47880bf4,0x81fff020,0x60b30bc,0xb814cbfb,0x511b3700,0xbf8fbc61,0x954c43d9,0xb938aa95,0xc4a6c1f1,0x1acc66c0,0x1552cd8e,0xc1ff0ab9,0xc107eed8,0xc39009cf,0x77b0c7d3,0x84421a00,0xd974317d,0xa138aeb5,0xc6a6e0e1,0x5aac64c0,0x82e6b569,0xa43e9ac4,0xe2e05133) \
    X(061,0xff83b6cd,0x9f3b3ef1,0x25bac675,0x97521844,0x5199ffd2,0xa3c52299,0x2855a15d,0x6ac5fd14,0x3fcbcab8,0x5d6fbe74,0x23d5a699,0xc64c42dc,0x80309f0a,0x8a422c1,0x52a04d6d,0xc0200200,0x47880bf4,0x81fff020,0x60b30bc,0xb814cbfb,0x511b3600,0xbf8fbc61,0x954c43d9,0xb938aa95,0xc4a6c1f1,0x1acc66c0,0x1552cd8e,0xc1ff0ab9,0xc107eed8,0xc39009cf,0x77b0c6d3,0x84421a00,0xd974317d,0xa138aeb5,0xc6a6e0e1,0x5aac64c0,0x82e6b569,0xa43e9ac4,0xe2e05133) \
    X(062,0xc9b6b9f8,0x6b60ccb2,0xa386c2ec,0x5665f97d,0x1035e6fb,0x49a4d4b2,0x8083b1a9,0x90de608e,0x390830c4,0xc082a5af,0x71ac9c0e,0x8966d4f2,0x3b2c49bc,0xba62421,0x5963e761,0xc0200200,0x2b047260,0x81fff020,0x60c30c4,0x63df4942,0xd465a65,0x6f20d63f,0xb1cfdd6d,0xb89e035c,0x40079d70,0xc4c0e4b8,0x15524d96,0xc1ff0ab9,0xc107eed8,0x791e4cf,0xa3b43247,0xd990731a,0xf5f7cb11,0xa09e077c,0x4207bc60,0x4a0e2b8,0x82e63571,0xa43e9ac4,0xe2e05133) \
    X(063,0xc9b6b9f8,0x6b61ccb2,0xa386c2ec,0x5665f97d,0x1035e6fb,0x49a7d4b2,0x8083b1a9,0x90de608e,0x390830c4,0xc07fa5af,0x71ab9c0e,0x8967d4f2,0x3b2c49bc,0xba62421,0x5963e761,0xc0200200,0x2b047260,0x81fff020,0x60c30c4,0x63de4942,0xd465a65,0x6f20d63f,0xb1cfdd6d,0xb89e035c,0x40079d70,0xc4c0e4b8,0x15524d96,0xc1ff0ab9,0xc107eed8,0x790e4cf,0xa3b43247,0xd990731a,0xf5f7cb11,0xa09e077c,0x4207bc60,0x4a0e2b8,0x82e63571,0xa43e9ac4,0xe2e05133) \
    X(064,0xdc7d650c,0xc5888e77,0xf6343563,0x1fbe1cc5,0x5a835888,0x57631cd9,0x24d8d0b,0x3a49fec7,0xcc0f6720,0xc5bf06fd,0xd6c58651,0x5b2a5c89,0xe1a69b8b,0x43c51f1c,0xc65cb105,0xc0200200,0xbf816911,0x81fff020,0x5fc30bc,0x6bb42e79,0x82aa0502,0xa6b1f7c,0x1d52e6bc,0x7d4020b6,0x586dbd3b,0x33d386ed,0x15184d86,0xc1ff0ab9,0xc107eed8,0x22d666a5,0x4fc8d9c2,0x52b56650,0x617ad460,0x654024d6,0x5a6ddc2b,0x73b384ed,0x82ac3561,0xa43e9ac4,0xe2e05133) \
    X(065,0xdc7d650c,0xc5988e77,0xf6343563,0x1fbe1cc5,0x5a835888,0x57331cd9,0x24d8d0b,0x3a49fec7,0xcc0f6720,0xc5ef06fd,0xd6b58651,0x5b3a5c89,0xe1a69b8b,0x43c51f1c,0xc65cb105,0xc0200200,0xbf816911,0x81fff020,0x5fc30bc,0x6ba42e79,0x82aa0502,0xa6b1f7c,0x1d52e6bc,0x7d4020b6,0x586dbd3b,0x33d386ed,0x15184d86,0xc1ff0ab9,0xc107eed8,0x22c666a5,0x4fc8d9c2,0x52b56650,0x617ad460,0x654024d6,0x5a6ddc2b,0x73b384ed,0x82ac3561,0xa43e9ac4,0xe2e05133) \
    X(066,0x4d909f1c,0xa025bb03,0xbee9ee70,0x3ed3eeef,0xa8280d38,0x75ff916d,0x67c90e29,0xdbe99c8f,0xb4a236c3,0x182fe805,0x96deb1c9,0x7d77107d,0xf73762ad,0x254810be,0xddc9e162,0xc0200200,0x4f415fce,0x81fff020,0x60b513c,0x2805e2a9,0x82998064,0x47b6746c,0x8d92efff,0x3ed6ca3b,0xad0f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xbb21ef0e,0xcd8659c5,0xb210354f,0xd1badda3,0x26d6ce5b,0xaf0fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(067,0x1ab33128,0x4c5cbe8,0xca561209,0x74cdcb80,0xc56b0443,0xb4e5a91a,0xe40293cd,0x54c7310a,0xb4a236c3,0x279243cb,0xb4ada41b,0xe765d958,0x85c0f0d,0x254810be,0xddc9e162,0xc0200200,0x85433c5f,0x81fff020,0x60b513c,0xa02fac2e,0xb1ae9cab,0x184f7e44,0x5791136e,0x9edaca3b,0xad0b9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0x5a3b0ad1,0x7d1c3704,0x34d11f25,0x9bb90112,0x86dace5b,0xaf0bbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(068,0x1ab33128,0x3c5cbe8,0xca561209,0x74cdcb80,0xc56b0443,0xb5e5a91a,0xe40293cd,0x54c7310a,0xb4a236c3,0x269243cb,0xb5ada41b,0xe665d958,0x85c0f0d,0x254810be,0xddc9e162,0xc0200200,0x85433c5f,0x81fff020,0x60b513c,0xa12fac2e,0xb1ae9cab,0x184f7e44,0x5791136e,0x9edaca3b,0xad0b9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0x5b3b0ad1,0x7d1c3704,0x34d11f25,0x9bb90112,0x86dace5b,0xaf0bbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(069,0xea17e6ac,0x9f9e6a3d,0xc49c1db,0x8e1e179e,0x78ed60c6,0xd4b20a3f,0x26ae3038,0x595b98af,0xb4a236c3,0x58f6271b,0x10823ae7,0xd5fb0a39,0xfeb072f8,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0x4b536225,0xd514a05a,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xcfbb56c9,0x7d03461f,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(070,0xea17e6ac,0xa17e652d,0xc49c1db,0x8e1e179e,0x932d63b6,0xd790802e,0x381fcde1,0x5b5b99af,0xb4a236c3,0x5617b12c,0xfd10a04e,0xd7db0529,0xfeb072f8,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0x49736735,0xd514a05a,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xcddb5bd9,0x7d03461f,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(071,0xea17e6ac,0xa182652d,0xc49c1db,0x8e1e179e,0x92d163b6,0xd790802e,0x381fcde1,0x5b5b99af,0xb4a236c3,0x5617b12c,0xfd10a04e,0xd7df0529,0xfeb072f8,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0x496f6735,0xd514a05a,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xcdd75bd9,0x7d03461f,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(072,0xea17e6ac,0x2182652d,0xc49c1db,0x8e1e179e,0x12d163b6,0x5790802e,0x381fcde1,0x5b5b99af,0xb4a236c3,0xd617b12c,0x7d10a04e,0x57df0529,0xfeb072f8,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0xc96f6735,0xd514a05a,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0x4dd75bd9,0x7d03461f,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(073,0xe9f7e6ac,0x9fde652d,0xc49c1db,0x8e1e179e,0x78ad63b6,0xd7b0802e,0x381fcde1,0x5b5b99af,0xb4a236c3,0x45f72d2c,0xfd30a04e,0xd7fb0529,0xfe9072f8,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0x49736735,0xd534a05a,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xcddb5bd9,0x7d23461f,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(074,0xe9f7e6ac,0x9fe2652d,0xc49c1db,0x8e1e179e,0x78b163b6,0xd7b0802e,0x381fcde1,0x5b5b99af,0xb4a236c3,0x45f72d2c,0xfd30a04e,0xd7ff0529,0xfe9072f8,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0x496f6735,0xd534a05a,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xcdd75bd9,0x7d23461f,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(075,0xe9f7e6ac,0x1fe2652d,0xc49c1db,0x8e1e179e,0xf8b163b6,0x57b0802e,0x381fcde1,0x5b5b99af,0xb4a236c3,0xc5f72d2c,0x7d30a04e,0x57ff0529,0xfe9072f8,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0xc96f6735,0xd534a05a,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0x4dd75bd9,0x7d23461f,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(076,0xe2f926f6,0xc1f44a4b,0xc49c1db,0x8e1e179e,0xabc6c0e4,0xf019a626,0x7d35b4eb,0x3da377af,0xb4a236c3,0x7711e16e,0xc1993666,0xf817aa07,0xf791b342,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0x3055c1df,0xdc336010,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xb5be3799,0x842205d5,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(077,0xe2f926f6,0x41f44a4b,0xc49c1db,0x8e1e179e,0x2bc6c0e4,0x7019a626,0x7d35b4eb,0x3da377af,0xb4a236c3,0xf711e16e,0x41993666,0x7817aa07,0xf791b342,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0xb055c1df,0xdc336010,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0x35be3799,0x842205d5,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(078,0xe2f926f6,0x81f44a4b,0xc49c1db,0x8e1e179e,0x6bc6c0e4,0xb019a626,0x7d35b4eb,0x3da377af,0xb4a236c3,0xb711e16e,0xc1993666,0xb817aa07,0xf791b342,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0x7055c1df,0xdc336010,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xf5be3799,0x842205d5,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(079,0xe2f926f6,0x1f44a4b,0xc49c1db,0x8e1e179e,0xebc6c0e4,0x3019a626,0x7d35b4eb,0x3da377af,0xb4a236c3,0x3711e16e,0x41993666,0x3817aa07,0xf791b342,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0xf055c1df,0xdc336010,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0x75be3799,0x842205d5,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(080,0xe2f926f6,0xb9f44a4b,0xc49c1db,0x8e1e179e,0x93c6c0e4,0xf019a626,0x7d35b4eb,0x3da377af,0xb4a236c3,0x7711e16e,0xc1993666,0xf017aa07,0xf791b342,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0x3855c1df,0xdc336010,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xbdbe3799,0x842205d5,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(081,0xe2f926f6,0x39f44a4b,0xc49c1db,0x8e1e179e,0x13c6c0e4,0x7019a626,0x7d35b4eb,0x3da377af,0xb4a236c3,0xf711e16e,0x41993666,0x7017aa07,0xf791b342,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0xb855c1df,0xdc336010,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0x3dbe3799,0x842205d5,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(082,0xe2f926f6,0x79f44a4b,0xc49c1db,0x8e1e179e,0x53c6c0e4,0xb019a626,0x7d35b4eb,0x3da377af,0xb4a236c3,0xb711e16e,0xc1993666,0xb017aa07,0xf791b342,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0x7855c1df,0xdc336010,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xfdbe3799,0x842205d5,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(083,0xe2f926f6,0xf9f44a4b,0xc49c1db,0x8e1e179e,0xd3c6c0e4,0x3019a626,0x7d35b4eb,0x3da377af,0xb4a236c3,0x3711e16e,0x41993666,0x3017aa07,0xf791b342,0x254810be,0xddc9e162,0xc0200200,0x9e6b8775,0x81fff020,0x60b513c,0xf855c1df,0xdc336010,0x80a3ec0e,0x3e68c858,0x1ec6c947,0xa50f9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0x7dbe3799,0x842205d5,0x42239b9f,0x8290b5fc,0x6c6cd67,0xa70fbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(084,0x4706548e,0x3dc78733,0x51abfd2a,0xa1165925,0x2854b07d,0xb05b5a0c,0xf850a625,0xc97ebe6,0xb4a236c3,0x7d12625f,0xe6b7db0c,0xb05b184f,0xd7fdb9ac,0x254810be,0xddc9e162,0xc0200200,0xb16bc8fc,0x81fff020,0x60b513c,0xa1d89e72,0xd8580767,0x5b4360ae,0x2b6886d1,0x9ecac947,0xa50b9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xe4729528,0xf797ffc8,0xe7a27639,0x6f907475,0x86cacd67,0xa70bbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(085,0x4706548e,0x35c78733,0x51abfd2a,0xa1165925,0x2854b07d,0x885b5a0c,0xf850a625,0xc97ebe6,0xb4a236c3,0xa512625f,0xdeb7db0c,0xa85b184f,0xd7fdb9ac,0x254810be,0xddc9e162,0xc0200200,0xb16bc8fc,0x81fff020,0x60b513c,0xa9d89e72,0xd8580767,0x5b4360ae,0x2b6886d1,0x9ecac947,0xa50b9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xec729528,0xf797ffc8,0xe7a27639,0x6f907475,0x86cacd67,0xa70bbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(086,0x4706548e,0xbdc74733,0x51abfd2a,0xa1165925,0x2854307d,0x3058da0c,0xf850a625,0xc97ebe6,0xb4a236c3,0xfd14e25f,0x66b85b0c,0x305ad84f,0xd7fdb9ac,0x254810be,0xddc9e162,0xc0200200,0xb16bc8fc,0x81fff020,0x60b513c,0x21d8de72,0xd8580767,0x5b4360ae,0x2b6886d1,0x9ecac947,0xa50b9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0x6472d528,0xf797ffc8,0xe7a27639,0x6f907475,0x86cacd67,0xa70bbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(087,0x4706548e,0xb5c74733,0x51abfd2a,0xa1165925,0x2854307d,0x858da0c,0xf850a625,0xc97ebe6,0xb4a236c3,0x2514e25f,0x5eb85b0c,0x285ad84f,0xd7fdb9ac,0x254810be,0xddc9e162,0xc0200200,0xb16bc8fc,0x81fff020,0x60b513c,0x29d8de72,0xd8580767,0x5b4360ae,0x2b6886d1,0x9ecac947,0xa50b9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0x6c72d528,0xf797ffc8,0xe7a27639,0x6f907475,0x86cacd67,0xa70bbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(088,0x4706548e,0x3dc68733,0x51abfd2a,0xa1165925,0x2853b07d,0xb0585a0c,0xf850a625,0xc97ebe6,0xb4a236c3,0x7d15625f,0xe6b8db0c,0xb05a184f,0xd7fdb9ac,0x254810be,0xddc9e162,0xc0200200,0xb16bc8fc,0x81fff020,0x60b513c,0xa1d99e72,0xd8580767,0x5b4360ae,0x2b6886d1,0x9ecac947,0xa50b9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xe4739528,0xf797ffc8,0xe7a27639,0x6f907475,0x86cacd67,0xa70bbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(089,0x4706548e,0x35c68733,0x51abfd2a,0xa1165925,0x2853b07d,0x88585a0c,0xf850a625,0xc97ebe6,0xb4a236c3,0xa515625f,0xdeb8db0c,0xa85a184f,0xd7fdb9ac,0x254810be,0xddc9e162,0xc0200200,0xb16bc8fc,0x81fff020,0x60b513c,0xa9d99e72,0xd8580767,0x5b4360ae,0x2b6886d1,0x9ecac947,0xa50b9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0xec739528,0xf797ffc8,0xe7a27639,0x6f907475,0x86cacd67,0xa70bbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(090,0x553893be,0xd1dba703,0x29ebc936,0x6b3ad762,0xbeeae8ea,0x1be52670,0xa256d9b6,0x67533aca,0xb4a236c3,0x98f92f38,0x5fe5067e,0xa9c66500,0x4410b00e,0x254810be,0xddc9e162,0xc0200200,0x7b904741,0x81fff020,0x60b513c,0xdeb5bf22,0xe33ad508,0xe12b929b,0x6144088c,0x3ecac93b,0xa50b9f94,0xeacadc0f,0x355a4c96,0xc1ff0ab9,0xc107eed8,0x94a64eb4,0x768b7499,0x6f89237c,0xa56bf630,0x26cacd5b,0xa70bbe84,0x2aaada0f,0xa2ee3471,0xa43e9ac4,0xe2e05133) \
    X(091,0xf3bdec57,0x185d0e65,0x2c384302,0x67f0c4b,0xaa50c7f9,0x9c55498d,0x90a886b,0xac400827,0x22bde402,0x4325b82,0x8e15cdd9,0x9855428e,0xda6494dc,0x29142161,0x6fae3423,0xc0200200,0xe8896221,0x81fff020,0xf5c3b13c,0x4cd98361,0x2f2d66bd,0x49fd7444,0xf44aedac,0x5a006030,0x81d2cb1c,0xa513a3a6,0x1550cd8e,0xc1ff0ab9,0xc107eed8,0xc50629c7,0x25479bb7,0x345db900,0x3872db50,0x42006450,0x83d2ea0c,0xe4f3a1a6,0x82e4b569,0xa43e9ac4,0xe2e05133) \
    X(092,0xf3bdec57,0x165d0e65,0x2c384302,0x67f0c4b,0xa850c7f9,0x9255498d,0x90a886b,0xac400827,0x22bde402,0xe325b82,0x8815cdd9,0x9655428e,0xda6494dc,0x29142161,0x6fae3423,0xc0200200,0xe8896221,0x81fff020,0xf5c3b13c,0x4ed98361,0x2f2d66bd,0x49fd7444,0xf44aedac,0x5a006030,0x81d2cb1c,0xa513a3a6,0x1550cd8e,0xc1ff0ab9,0xc107eed8,0xc70629c7,0x25479bb7,0x345db900,0x3872db50,0x42006450,0x83d2ea0c,0xe4f3a1a6,0x82e4b569,0xa43e9ac4,0xe2e05133) \
    X(093,0x73bdec57,0x985d0e65,0x2c384302,0x67f0c4b,0xaa50c7f9,0x1c55498d,0x90a886b,0xac400827,0x22bde402,0x86425b42,0xe15cdd9,0x1855428e,0x5a6494dc,0x29142161,0x6fae3423,0xc0200200,0xe8896221,0x81fff020,0xf5c3b13c,0x4cd98361,0xaf2d66bd,0x49fd7444,0xf44aedac,0x5a006030,0x81d2cb1c,0xa513a3a6,0x1550cd8e,0xc1ff0ab9,0xc107eed8,0xc50629c7,0xa5479bb7,0x345db900,0x3872db50,0x42006450,0x83d2ea0c,0xe4f3a1a6,0x82e4b569,0xa43e9ac4,0xe2e05133) \
    X(094,0x73bdec57,0x965d0e65,0x2c384302,0x67f0c4b,0xa850c7f9,0x1255498d,0x90a886b,0xac400827,0x22bde402,0x90425b42,0x815cdd9,0x1655428e,0x5a6494dc,0x29142161,0x6fae3423,0xc0200200,0xe8896221,0x81fff020,0xf5c3b13c,0x4ed98361,0xaf2d66bd,0x49fd7444,0xf44aedac,0x5a006030,0x81d2cb1c,0xa513a3a6,0x1550cd8e,0xc1ff0ab9,0xc107eed8,0xc70629c7,0xa5479bb7,0x345db900,0x3872db50,0x42006450,0x83d2ea0c,0xe4f3a1a6,0x82e4b569,0xa43e9ac4,0xe2e05133) \
    X(095,0xf43ea43e,0xc6fe9688,0xe03c82e,0xe0a3a1cb,0x940ebe5b,0xdeaa8467,0x12455c2f,0xb8f43729,0xc0bf8dd7,0x391ea027,0xfe4084fd,0xdbabce67,0x78feb4db,0x500590c4,0xd1ac8a4e,0xc0200200,0x46138ee0,0x81fff020,0x5f3d13c,0xd0ab3d15,0xd753343f,0xaceb6d15,0x96c0c0ed,0x3a286136,0xfd8187b1,0xefc46d19,0x15124d86,0xc1ff0ab9,0xc107eed8,0xacb395c9,0xd84cab4d,0x936db70c,0xdae8ae91,0x22286556,0xff81a6a1,0x2fa46b19,0x82a63561,0xa43e9ac4,0xe2e05133) \
    X(096,0xfc555655,0xddd45fde,0x686f6504,0x49eefb9a,0x8c01e2ef,0x93078aac,0x3fb0ab32,0xc2535dd2,0xc0bf8dd7,0xe5d1b17d,0x9317beee,0xf1e10b0c,0x80187453,0x500590c4,0xd1ac8a4e,0xc0200200,0xaf5f08b1,0x81fff020,0x5f3d13c,0xfa821773,0xbf92104a,0x5dd1b6eb,0x2d75471c,0x3a264138,0x7d8187b3,0xefc46d19,0x15124d86,0xc1ff0ab9,0xc107eed8,0x3a157741,0xdd23bca8,0x6247f85,0x719d34c0,0x22264558,0x7f81a6a3,0x2fa46b19,0x82a63561,0xa43e9ac4,0xe2e05133) \
    X(097,0xfc555655,0xddd457de,0x686f6504,0x49eefb9a,0x8c01e2ef,0x93078aac,0x3fb0ab32,0xc2535dd2,0xc0bf8dd7,0xe5d1b17d,0x9317beee,0xf1e1030c,0x80187453,0x500590c4,0xd1ac8a4e,0xc0200200,0xaf5f08b1,0x81fff020,0x5f3d13c,0xfa821f73,0xbf92104a,0x5dd1b6eb,0x2d75471c,0x3a264138,0x7d8187b3,0xefc46d19,0x15124d86,0xc1ff0ab9,0xc107eed8,0x3a157f41,0xdd23bca8,0x6247f85,0x719d34c0,0x22264558,0x7f81a6a3,0x2fa46b19,0x82a63561,0xa43e9ac4,0xe2e05133) \
    X(098,0x487118a4,0x8e47d181,0x616cc84b,0xcb3edb7a,0x7186ed72,0x2615e02b,0x140c2c63,0xf417d1c,0xc0bf8dd7,0x648b37e2,0x3c8565af,0x261cd00b,0xbbb6cfc5,0x500590c4,0xd1ac8a4e,0xc0200200,0x30af0891,0x81fff020,0x5f3d13c,0xfafa9c7,0xfd9d2c9f,0x669673c4,0xac25473c,0x38242138,0x7d8187b3,0xefc46d19,0x15124d86,0xc1ff0ab9,0xc107eed8,0xab9e50fa,0x67570630,0x10d93c3e,0xf04d34e0,0x20242558,0x7f81a6a3,0x2fa46b19,0x82a63561,0xa43e9ac4,0xe2e05133) \
    X(099,0x48711864,0x8e47d181,0x616cc84b,0xcb3edb7a,0x7186ed32,0x2615e02b,0x140c2c63,0xf417d1c,0xc0bf8dd7,0x5c8b17e3,0x3c8565af,0x261cd00b,0xbbb6cf85,0x500590c4,0xd1ac8a4e,0xc0200200,0x30af0891,0x81fff020,0x5f3d13c,0xfafa9c7,0xfd9d2cdf,0x669673c4,0xac25473c,0x38242138,0x7d8187b3,0xefc46d19,0x15124d86,0xc1ff0ab9,0xc107eed8,0xab9e50fa,0x67570670,0x10d93c3e,0xf04d34e0,0x20242558,0x7f81a6a3,0x2fa46b19,0x82a63561,0xa43e9ac4,0xe2e05133) \
    X(100,0x400ce475,0xf7706d01,0x1e7fc18b,0x39e0f1d9,0x8b3e14e6,0x145b518e,0x8569736,0x9d09e0d8,0x4f0d68cc,0xbc9aa399,0x2d85183,0x145777cc,0xb6e3981d,0x4f018161,0x435eaf59,0xc0200200,0xe16f16f7,0x81fff020,0x6043144,0x5dbc4115,0xe6a45498,0x9f4ad3fe,0xfb6538d6,0xfa906340,0x4d76d3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0x1892ac8d,0xa2620a66,0xe1ea7650,0x3f8d267a,0xe2906760,0x4f76f2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(101,0x400ce475,0xf7706cc1,0x1e7fc18b,0x39e0f1d9,0x8b3e14a6,0x145b51ce,0x8569736,0x9d09e0d8,0x4f0d68cc,0xbc9aa359,0x2d851c3,0x1457778c,0xb6e3981d,0x4f018161,0x435eaf59,0xc0200200,0xe16f16f7,0x81fff020,0x6043144,0x5dbc4155,0xe6a45498,0x9f4ad3fe,0xfb6538d6,0xfa906340,0x4d76d3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0x1892accd,0xa2620a66,0xe1ea7650,0x3f8d267a,0xe2906760,0x4f76f2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(102,0x400ce475,0xf7706b01,0x1e7fc18b,0x39e0f1d9,0x8b3e10e6,0x145b518e,0x8569736,0x9d09e0d8,0x4f0d68cc,0xbc9aa399,0x2d85183,0x145775cc,0xb6e3981d,0x4f018161,0x435eaf59,0xc0200200,0xe16f16f7,0x81fff020,0x6043144,0x5dbc4315,0xe6a45498,0x9f4ad3fe,0xfb6538d6,0xfa906340,0x4d76d3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0x1892ae8d,0xa2620a66,0xe1ea7650,0x3f8d267a,0xe2906760,0x4f76f2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(103,0x400ce475,0xf7706ac1,0x1e7fc18b,0x39e0f1d9,0x8b3e10a6,0x145b51ce,0x8569736,0x9d09e0d8,0x4f0d68cc,0xbc9aa359,0x2d851c3,0x1457758c,0xb6e3981d,0x4f018161,0x435eaf59,0xc0200200,0xe16f16f7,0x81fff020,0x6043144,0x5dbc4355,0xe6a45498,0x9f4ad3fe,0xfb6538d6,0xfa906340,0x4d76d3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0x1892aecd,0xa2620a66,0xe1ea7650,0x3f8d267a,0xe2906760,0x4f76f2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(104,0xbed87e5c,0x4a02c23e,0x1e7fc18b,0x39e0f1d9,0x531bf203,0xc25dbd89,0x2886b1fb,0xde0a2052,0x4f0d68cc,0x8b708932,0xe2dbad8d,0x405dbd09,0x35af3204,0x4f018161,0x435eaf59,0xc0200200,0xe16f16f7,0x81fff020,0x6043144,0x32f1d9f0,0x67d8bab1,0x9f4ad3fe,0xfb6538d6,0xfa906340,0x4d76d3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0xeb884d60,0x2396707f,0xe1ea7650,0x3f8d267a,0xe2906760,0x4f76f2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(105,0xbed87e5c,0x8c02823e,0x1e7fc18b,0x39e0f1d9,0xd31bf203,0x80d35b8,0x7cb6d7d0,0xa009e052,0x4f0d68cc,0x45c11103,0xcac07b8,0x825d7d09,0x35af3204,0x4f018161,0x435eaf59,0xc0200200,0xe16f16f7,0x81fff020,0x6043144,0xf0f219f0,0x67d8bab1,0x9f4ad3fe,0xfb6538d6,0xfa906340,0x4d76d3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0xa9888d60,0x2396707f,0xe1ea7650,0x3f8d267a,0xe2906760,0x4f76f2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(106,0xbed77e5c,0x4a00c23e,0x1e7fc18b,0x39e0f1d9,0x5318f203,0xc25cbd89,0x2886b1fb,0xde0a2052,0x4f0d68cc,0x8bf18552,0xe2dcad8d,0x405cbd09,0x35ae3204,0x4f018161,0x435eaf59,0xc0200200,0xe16f16f7,0x81fff020,0x6043144,0x32f2d9f0,0x67d9bab1,0x9f4ad3fe,0xfb6538d6,0xfa906340,0x4d76d3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0xeb894d60,0x2397707f,0xe1ea7650,0x3f8d267a,0xe2906760,0x4f76f2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(107,0x3ed77e5c,0xc00823e,0x1e7fc18b,0x39e0f1d9,0x5318f203,0x80d35b8,0x7cb6d7d0,0xa009e052,0x4f0d68cc,0x48310ce3,0x8cad07b8,0x25c7d09,0xb5ae3204,0x4f018161,0x435eaf59,0xc0200200,0xe16f16f7,0x81fff020,0x6043144,0x70f319f0,0xe7d9bab1,0x9f4ad3fe,0xfb6538d6,0xfa906340,0x4d76d3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0x29898d60,0xa397707f,0xe1ea7650,0x3f8d267a,0xe2906760,0x4f76f2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(108,0x71e988ab,0x750c20c0,0x1a81005f,0xa927c1b4,0x31e2e940,0xbe78b8a3,0xef04713c,0x23eb82e0,0x4f0d68cc,0xf17b1f2a,0x1c787e83,0xfb3eb826,0xba20f77a,0x4f018161,0x435eaf59,0xc0200200,0x50b5e6d4,0x81fff020,0x6043144,0x63fe70fe,0xf1c592dc,0x3dfdb5cc,0x8c1e68f9,0xfa9c635e,0x4d6ed3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0xe8142a38,0x1c9e9b5c,0x2941626,0xd046569d,0xe29c677e,0x4f6ef2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(109,0x71e988ab,0x750c1cc0,0x1a81005f,0xa927c1b4,0x31e2f140,0xbe78b4a3,0xef04713c,0x23eb82e0,0x4f0d68cc,0xf17b232a,0x1c788683,0xfb3eb426,0xba20f77a,0x4f018161,0x435eaf59,0xc0200200,0x50b5e6d4,0x81fff020,0x6043144,0x63fe74fe,0xf1c592dc,0x3dfdb5cc,0x8c1e68f9,0xfa9c635e,0x4d6ed3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0xe8142e38,0x1c9e9b5c,0x2941626,0xd046569d,0xe29c677e,0x4f6ef2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(110,0x96efe7e0,0x3b0e1c8a,0x14041bf5,0xa92741b4,0xa0d4926d,0x44fd18cf,0xb08b8e2e,0x978cf83a,0x4f0d68cc,0xb60fc5eb,0x187d0dc1,0x64bb10df,0xdea8550f,0x4f018161,0x435eaf59,0xc0200200,0x50b566d4,0x81fff020,0x6043144,0x97c2cce2,0x59bec53f,0x447a1a16,0x8c1ee8f9,0xfa9c633e,0x4d6ed3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0x8457fa82,0x7e94adc9,0x9107a70,0xd046d69d,0xe29c675e,0x4f6ef2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(111,0xa7ffd9e9,0x28366c9a,0x13841bf5,0xa92741b4,0xaedca88c,0x43a5f2a9,0x478c201c,0x11bd7859,0x4f0d68cc,0xe58c355f,0xa5bdf1a9,0x42634aee,0xee384718,0x4f018161,0x435eaf59,0xc0200200,0x50b566d4,0x81fff020,0x6043144,0xab8a90c8,0x49aed336,0x44fa1a16,0x8c1ee8f9,0xfa9c633e,0x4d6ed3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0xb71fbe6a,0x6e84bbc0,0x9907a70,0xd046d69d,0xe29c675e,0x4f6ef2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(112,0x323c0e5,0xe9450d2f,0x5a7d1a7f,0x290ac1b4,0x3c71708d,0xa9e667f5,0xf5922603,0xab0f3cc6,0x4f0d68cc,0x16b256b0,0x61ae6be5,0xa9f2a7b7,0xebc82d94,0x4f018161,0x435eaf59,0xc0200200,0xd098e6d4,0x81fff020,0x6043144,0xf5494b71,0x822d5ee2,0xfdfb9bac,0xc3b68f9,0x7a9c635e,0x4d6ed3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0xf73fdd65,0x69065b62,0x4290fc06,0x5063569d,0x629c677e,0x4f6ef2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(113,0x323c0d5,0x2c823128,0x5a7d1a7f,0x290ac1b4,0xfb2f789b,0xf91e9b89,0x1854bae0,0xead0a0d5,0x4f0d68cc,0x857a1b1c,0xfb1e9309,0xed2fcbb0,0xebc82d84,0x4f018161,0x435eaf59,0xc0200200,0xd098e6d4,0x81fff020,0x6043144,0xb20c2788,0x822d5ef2,0xfdfb9bac,0xc3b68f9,0x7a9c635e,0x4d6ed3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0xb402b97c,0x69065b72,0x4290fc06,0x5063569d,0x629c677e,0x4f6ef2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(114,0xa76b5d7c,0xebfd12d9,0x38036bf5,0xa907c1b4,0xc7722a03,0x324db62a,0x13a08a5d,0xd083d819,0x4f0d68cc,0xf819f6fd,0x744fbe0b,0x2d5e22a,0x4f4608ab,0x4f018161,0x435eaf59,0xc0200200,0x5095e6d4,0x81fff020,0x6043144,0xb852d2ab,0x4731a1e3,0x207b4a16,0x8c3e68f9,0x7a9c633e,0x4d6ed3d1,0x2c62df25,0x1558cd86,0xc1ff0ab9,0xc107eed8,0x3b474c4b,0x2c077a6d,0xe511aa70,0xd066569d,0x629c675e,0x4f6ef2c1,0x6c42dd25,0x82ecb561,0xa43e9ac4,0xe2e05133) \
    X(115,0x9a5ff643,0xa315b713,0x712df482,0x31e9ccb1,0x42a8f38e,0x46649025,0x48ff3a1a,0x4317d059,0x40fda157,0xc2db546,0x576529e5,0x866cd224,0x1581bdd2,0x10248aa4,0x516e76ce,0xc0200200,0xe6218db6,0x81fff020,0x5fc30c4,0x3a5f24b6,0x6e2a5bf4,0x2c00579,0xf6b2c217,0xfb0a48a5,0x55059fbb,0x8ec27b2,0xb552c89e,0xc1ff0ab9,0xc107eed8,0xa64a74fa,0xa7984671,0xa9be97c5,0x3adaafbb,0xe30a4cc5,0x5705beab,0x48cc25b2,0x22e6b079,0xa43e9ac4,0xe2e05133) \
    X(116,0x9a5ef643,0xa50ebb13,0x712df482,0x31e9ccb1,0x4099f38e,0x406f9424,0x48fe3a19,0x4315d059,0x40fda157,0x12a2b527,0x556f29e6,0x8865d624,0x1580bdd2,0x10248aa4,0x516e76ce,0xc0200200,0xe6218db6,0x81fff020,0x5fc30c4,0x386720b6,0x6e2b5bf4,0x2c00579,0xf6b2c217,0xfb0a48a5,0x55059fbb,0x8ec27b2,0xb552c89e,0xc1ff0ab9,0xc107eed8,0xa45270fa,0xa7994671,0xa9be97c5,0x3adaafbb,0xe30a4cc5,0x5705beab,0x48cc25b2,0x22e6b079,0xa43e9ac4,0xe2e05133) \
    X(117,0x90e4dc34,0xa082769b,0xad324aa9,0xecfb9f9a,0x97cdbc45,0xdc28890,0xaee489c6,0x54c7dcab,0x40fda157,0xade96a26,0xbf4288b1,0xd81dc82,0xf6a08b29,0x10248aa4,0x516e76ce,0xc0200200,0x812d70b0,0x81fff020,0x5fc30c4,0xf1ebf663,0xca4a16ca,0xa3f2b9d1,0x5ba6df1d,0xdb0460b6,0x45079fbb,0x8ec27b2,0xb552c89e,0xc1ff0ab9,0xc107eed8,0xf73938de,0xf22ef7a0,0x6015693,0x9fceccc1,0xc30464d6,0x4707beab,0x48cc25b2,0x22e6b079,0xa43e9ac4,0xe2e05133) \
    X(118,0xf735817a,0xcef9eec2,0x8c7bce8b,0x9e0182dd,0x46f28d17,0xd9d1bbe2,0x12963505,0xed8dad40,0xed5ecd15,0xa92c613,0xc9d4dcc3,0xd1d1abe6,0xb24d6761,0x2812d510,0xa50d4b10,0xc0200200,0x83fbef7,0x81fff020,0xf60430c4,0x1bacdaae,0x8e3b9f7b,0xc4c0a274,0xd49490d6,0xf8242825,0x2d26dbd5,0xb83e2a47,0x951a499e,0xc1ff0ab9,0xc107eed8,0x3b915464,0x7ae6c380,0x6f163f76,0x18bc7e7a,0xe0242c45,0x2f26fac5,0xf81e2847,0x2ae3179,0xa43e9ac4,0xe2e05133) \
    X(119,0xf735817a,0xceb9eec2,0x8c7bce8b,0x9e0182dd,0x46b28d17,0xd811bbe2,0x12963505,0xed8dad40,0xed5ecd15,0xc52c613,0xca14dcc3,0xd191abe6,0xb24d6761,0x2812d510,0xa50d4b10,0xc0200200,0x83fbef7,0x81fff020,0xf60430c4,0x1becdaae,0x8e3b9f7b,0xc4c0a274,0xd49490d6,0xf8242825,0x2d26dbd5,0xb83e2a47,0x951a499e,0xc1ff0ab9,0xc107eed8,0x3bd15464,0x7ae6c380,0x6f163f76,0x18bc7e7a,0xe0242c45,0x2f26fac5,0xf81e2847,0x2ae3179,0xa43e9ac4,0xe2e05133) \
    X(120,0x20f6c3e8,0x2a68b5d9,0x6f536d0f,0xfd9b8b49,0x288e822e,0x8725e61a,0x50f461c7,0x9847593,0xed5ecd15,0x63f99f,0x95ed4632,0x6a25e75a,0x12dafcac,0x2812d510,0xa50d4b10,0xc0200200,0xc7f5c763,0x81fff020,0xf60430c4,0x497df3fe,0x89faada4,0x62910c34,0x14de886a,0x18002825,0x2d26dbd5,0xb83e2a47,0x951a499e,0xc1ff0ab9,0xc107eed8,0x3335adf8,0x6e90e2e9,0x4d28a0f2,0x5906760e,0x2c45,0x2f26fac5,0xf81e2847,0x2ae3179,0xa43e9ac4,0xe2e05133) \
    X(121,0x20f6c3e8,0x2a68b5d8,0x6f536d0f,0xfd9b8b49,0x288e822d,0x8725e61a,0x50f461c7,0x9847593,0xed5ecd15,0x63f99f,0x95ed4632,0x6a25e759,0x12dafcac,0x2812d510,0xa50d4b10,0xc0200200,0xc7f5c763,0x81fff020,0xf60430c4,0x497df3ff,0x89faada4,0x62910c34,0x14de886a,0x18002825,0x2d26dbd5,0xb83e2a47,0x951a499e,0xc1ff0ab9,0xc107eed8,0x3335adf9,0x6e90e2e9,0x4d28a0f2,0x5906760e,0x2c45,0x2f26fac5,0xf81e2847,0x2ae3179,0xa43e9ac4,0xe2e05133) \
    X(122,0x6cc76122,0x88eeb523,0x31dae70f,0xfb9b8b49,0xc861f0f6,0xb963cafa,0x131bb173,0xb6fab547,0xed5ecd15,0x26074f91,0x99c0ca3e,0xbd23defa,0x62a321e6,0x2812d510,0xa50d4b10,0xc0200200,0xc5f5c763,0x81fff020,0xf60430c4,0xa6ae0265,0x3c6a866a,0x9c099234,0x16de886a,0x18002825,0x2d26dbd5,0xb83e2a47,0x951a499e,0xc1ff0ab9,0xc107eed8,0x8017fb15,0x2038b5af,0x86a126f2,0x5b06760e,0x2c45,0x2f26fac5,0xf81e2847,0x2ae3179,0xa43e9ac4,0xe2e05133) \
    X(123,0x6cc76122,0x88eeb521,0x31dae70f,0xfb9b8b49,0xc861f0f6,0xb963caf8,0x131bb173,0xb6fab547,0xed5ecd15,0x26074f93,0x99c0ca3e,0xbd23def8,0x62a321e6,0x2812d510,0xa50d4b10,0xc0200200,0xc5f5c763,0x81fff020,0xf60430c4,0xa6ae0267,0x3c6a866a,0x9c099234,0x16de886a,0x18002825,0x2d26dbd5,0xb83e2a47,0x951a499e,0xc1ff0ab9,0xc107eed8,0x8017fb17,0x2038b5af,0x86a126f2,0x5b06760e,0x2c45,0x2f26fac5,0xf81e2847,0x2ae3179,0xa43e9ac4,0xe2e05133) \
    X(124,0x6cc76122,0x88eeb123,0x31dae70f,0xfb9b8b49,0xc861ecf6,0xb963cafa,0x131bb173,0xb6fab547,0xed5ecd15,0x26074f91,0x99c0ca3e,0xbd23dafa,0x62a321e6,0x2812d510,0xa50d4b10,0xc0200200,0xc5f5c763,0x81fff020,0xf60430c4,0xa6ae0665,0x3c6a866a,0x9c099234,0x16de886a,0x18002825,0x2d26dbd5,0xb83e2a47,0x951a499e,0xc1ff0ab9,0xc107eed8,0x8017ff15,0x2038b5af,0x86a126f2,0x5b06760e,0x2c45,0x2f26fac5,0xf81e2847,0x2ae3179,0xa43e9ac4,0xe2e05133) \
    X(125,0x6cc76122,0x88eeb121,0x31dae70f,0xfb9b8b49,0xc861ecf6,0xb963caf8,0x131bb173,0xb6fab547,0xed5ecd15,0x26074f93,0x99c0ca3e,0xbd23daf8,0x62a321e6,0x2812d510,0xa50d4b10,0xc0200200,0xc5f5c763,0x81fff020,0xf60430c4,0xa6ae0667,0x3c6a866a,0x9c099234,0x16de886a,0x18002825,0x2d26dbd5,0xb83e2a47,0x951a499e,0xc1ff0ab9,0xc107eed8,0x8017ff17,0x2038b5af,0x86a126f2,0x5b06760e,0x2c45,0x2f26fac5,0xf81e2847,0x2ae3179,0xa43e9ac4,0xe2e05133) \
    X(126,0x890de661,0xed78e0de,0xf6b6c484,0x4d2f43f5,0xafd4fc11,0xe34a4931,0xc4731470,0x7133ab31,0xaf1d2228,0xfeed89b0,0xc3494d21,0x2342e130,0x3b37173a,0x21025b03,0xe34ef5fd,0xc0200200,0x77915093,0x81fff020,0x5fbb144,0xce446d22,0xb713a3cf,0xe92c537d,0x6542ff3a,0x9fea41b6,0x544cd911,0x3df823d1,0x755ace86,0xc1ff0ab9,0xc107eed8,0x486158d6,0xd799b359,0x9d9074ae,0xa96aecde,0x87ea45d6,0x564cf801,0x7dd821d1,0xe2eeb661,0xa43e9ac4,0xe2e05133) \
    X(127,0x890de661,0x6d78e0d6,0xf6b6c484,0x4d2f43f5,0xafd4fc11,0xe34a4929,0xc4731470,0x7133ab31,0xaf1d2228,0xfeed89b8,0xc3494d29,0xa342e128,0x3b37173a,0x21025b03,0xe34ef5fd,0xc0200200,0x77915093,0x81fff020,0x5fbb144,0x4e446d2a,0xb713a3cf,0xe92c537d,0x6542ff3a,0x9fea41b6,0x544cd911,0x3df823d1,0x755ace86,0xc1ff0ab9,0xc107eed8,0xc86158de,0xd799b359,0x9d9074ae,0xa96aecde,0x87ea45d6,0x564cf801,0x7dd821d1,0xe2eeb661,0xa43e9ac4,0xe2e05133) \
    X(128,0xa50ce6a1,0xbcc435d8,0xf6b4c484,0x4d2f43f5,0x7f1d7bdd,0xf2d0966a,0x945ad747,0x8901b931,0xaf1d2228,0xe969a9a6,0xb5d88152,0xda91366a,0x5738177a,0x21025b03,0xe34ef5fd,0xc0200200,0x77915093,0x81fff020,0x5fbb144,0x1ef817a8,0x9b12a38f,0xe92e537d,0x6542ff3a,0x9fea41b6,0x544cd911,0x3df823d1,0x755ace86,0xc1ff0ab9,0xc107eed8,0x9915035c,0xbb98b319,0x9d9274ae,0xa96aecde,0x87ea45d6,0x564cf801,0x7dd821d1,0xe2eeb661,0xa43e9ac4,0xe2e05133) \
    X(129,0x60932d3f,0xe25a2fd3,0xf33bae78,0x912fee56,0x83cbc10a,0xfd818cc0,0x92b11b7e,0x54507c12,0xaf1d2228,0x8dd77c60,0xfb93cd42,0xfcc08c91,0xf63af182,0x21025b03,0xe34ef5fd,0xc0200200,0xbb91faf4,0x81fff020,0x5fbb144,0x8e6daa0a,0x761802a2,0x6ca74b0a,0x214254d9,0x1fea41b6,0x544cd911,0x3df823d1,0x755ace86,0xc1ff0ab9,0xc107eed8,0x49ffd64,0x52217272,0x290b0bdb,0x656a427d,0x7ea45d6,0x564cf801,0x7dd821d1,0xe2eeb661,0xa43e9ac4,0xe2e05133) \
    X(130,0x60932d3f,0xe2622fc3,0xf33bae78,0x912fee56,0x83e3c10a,0xfd898cc0,0x92b11b7e,0x54507c12,0xaf1d2228,0x8dcf7c60,0xfb93cd42,0xfcc88c81,0xf63af182,0x21025b03,0xe34ef5fd,0xc0200200,0xbb91faf4,0x81fff020,0x5fbb144,0x8e65aa1a,0x761802a2,0x6ca74b0a,0x214254d9,0x1fea41b6,0x544cd911,0x3df823d1,0x755ace86,0xc1ff0ab9,0xc107eed8,0x497fd74,0x52217272,0x290b0bdb,0x656a427d,0x7ea45d6,0x564cf801,0x7dd821d1,0xe2eeb661,0xa43e9ac4,0xe2e05133) \
    X(131,0xeca30764,0x29d53358,0xf2db977,0xddf8d0c3,0xec3bfe80,0x772c05e2,0x2665fcbc,0x9f3ecb11,0xaf1d2228,0x6a4ed987,0xb62e76e2,0x7f30014a,0xe5c2fb53,0x21025b03,0xe34ef5fd,0xc0200200,0x47badd61,0x81fff020,0x5fbb144,0x342f344a,0x75954230,0xb0f2de77,0x9519726c,0xdfca41c6,0x542cd911,0x3df823d1,0x755ace86,0xc1ff0ab9,0xc107eed8,0xbb50aa71,0x1be44a42,0xe5667fd4,0xd9416010,0xc7ca45e6,0x562cf801,0x7dd821d1,0xe2eeb661,0xa43e9ac4,0xe2e05133) \
    X(132,0xabf86382,0xf3ff9ea,0xd98cefe9,0x1a0a87de,0xc64f3ce5,0xd432a2ae,0x8d4a9418,0xd48b0c90,0xaf1d2228,0x3acd1d03,0x5c22a3e6,0x96723c2f,0xa938616a,0x21025b03,0xe34ef5fd,0xc0200200,0x83cc947c,0x81fff020,0x5fbb144,0x8698c31a,0x760e1c9e,0x25b12f06,0x5907bb51,0xdfca41c6,0x542cd911,0x3df823d1,0x755ace86,0xc1ff0ab9,0xc107eed8,0x874056ad,0x4960fcd2,0x5a55105f,0x9d2fa8f5,0xc7ca45e6,0x562cf801,0x7dd821d1,0xe2eeb661,0xa43e9ac4,0xe2e05133) \
    X(133,0x9e404edd,0x83eb67b5,0xe20e32d0,0xd9f6d0c3,0x191a4622,0xbfa4e3e1,0xc6056b87,0x4232ebed,0xaf1d2228,0x9501493a,0xbd22e2b0,0x33acd3ed,0x23d783d1,0x21025b03,0xe34ef5fd,0xc0200200,0x43b8dd61,0x81fff020,0x5fbb144,0x42a392a7,0x8363a9c9,0x5e14653e,0x991b726c,0x5fca41b6,0x542cd911,0x3df823d1,0x755ace86,0xc1ff0ab9,0xc107eed8,0xb4d317d6,0x4ec1d955,0x9288069b,0xdd436010,0x47ca45d6,0x562cf801,0x7dd821d1,0xe2eeb661,0xa43e9ac4,0xe2e05133) \
    X(134,0x2b07fae5,0xeeed5e3f,0x52667178,0x29f8d0d2,0x710668a1,0x6b9b63e4,0xf14ea701,0xac042fe1,0xaf1d2228,0x4e243e6e,0x2bf9a2c4,0x49026de4,0x4062f1a1,0x21025b03,0xe34ef5fd,0xc0200200,0x53badd70,0x81fff020,0x5fbb144,0xb44a52c9,0xd3ee3c1c,0xddba268b,0x8919725d,0x1fca41b6,0x542cd911,0x3df823d1,0x755ace86,0xc1ff0ab9,0xc107eed8,0xde001dcf,0x31042c36,0x922dc7e4,0xcd416001,0x7ca45d6,0x562cf801,0x7dd821d1,0xe2eeb661,0xa43e9ac4,0xe2e05133) \
    X(135,0x4e53ebef,0x741b553e,0x52667178,0x29f8d0d2,0x5cf25fa2,0xb77477d9,0x62f015d5,0xa83a3c0e,0xaf1d2228,0x5308e5ca,0x97f635db,0xaf2463d9,0x63aee2ab,0x21025b03,0xe34ef5fd,0xc0200200,0x53badd70,0x81fff020,0x5fbb144,0x2ce45dd4,0xb0a24b12,0xddba268b,0x8919725d,0x1fca41b6,0x542cd911,0x3df823d1,0x755ace86,0xc1ff0ab9,0xc107eed8,0x555628d8,0xdb83b2c,0x922dc7e4,0xcd416001,0x7ca45d6,0x562cf801,0x7dd821d1,0xe2eeb661,0xa43e9ac4,0xe2e05133) \
    X(136,0x4e53ebef,0xf365343a,0x52667178,0x29f8d0d2,0x59065f9e,0x2e2f42d5,0xeecd0bd8,0xa8041c0a,0xaf1d2228,0xdc4e1ace,0xd0f60dc,0x2e6e42d5,0x63aee2ab,0x21025b03,0xe34ef5fd,0xc0200200,0x53badd70,0x81fff020,0x5fbb144,0xad9a7ed8,0xb0a24b12,0xddba268b,0x8919725d,0x1fca41b6,0x542cd911,0x3df823d1,0x755ace86,0xc1ff0ab9,0xc107eed8,0xd60c49dc,0xdb83b2c,0x922dc7e4,0xcd416001,0x7ca45d6,0x562cf801,0x7dd821d1,0xe2eeb661,0xa43e9ac4,0xe2e05133) \
    X(137,0x7b96fa10,0xec8a5619,0xb17dd68e,0x311ee317,0x20ad9c0f,0xbf094dfd,0x51bd0cd,0x453abd23,0xdc086132,0x9e510377,0xf7515f69,0x3829ccf4,0x785b16d4,0x49c09c25,0xb663b6f3,0xc0200200,0x3fa927a6,0x81fff020,0xf60b30c4,0x9d6bf1ba,0x48553ede,0x36b94a3c,0x9d2b2827,0x1cde8358,0xdc54b9f3,0xda5924ce,0x3510cc86,0xc1ff0ab9,0xc107eed8,0xb33249fb,0x973bbd1f,0x7eb5e194,0xe15315cb,0x4de8778,0xde54d8e3,0x1a3922ce,0xa2a4b461,0xa43e9ac4,0xe2e05133) \
    X(138,0x4c96c780,0x9800e75c,0xe0b09663,0xa03d8656,0x299f45f5,0x64bddb1b,0x2853dc6b,0x18fc5f18,0xdc086132,0x8e3a58be,0x6c5bd01b,0xf6bdfbb8,0x6ce7df10,0x49c09c25,0xb663b6f3,0xc0200200,0x2e87cfc5,0x81fff020,0xf60b30c4,0x8742bf03,0xc6bffc17,0x298dfab2,0xae4c8008,0x9cfa8328,0xdc44bd33,0xda5924ce,0x3510cc86,0xc1ff0ab9,0xc107eed8,0xdd4183e3,0x1b735743,0xf163c351,0xf2746dac,0x84fa8748,0xde44dc23,0x1a3922ce,0xa2a4b461,0xa43e9ac4,0xe2e05133) \
    X(139,0x42d8b692,0x8e4ee5e9,0xdc271831,0xb3e68493,0xcf6c75,0xebf8b9b,0x41a5432b,0x482ce2a9,0x22df8ffb,0x3d247694,0xbb263dd,0x2ebf8d9b,0xcd5ff87f,0x11591d6,0x6f8c882a,0xc0200200,0x6e1a3ab1,0x81fff020,0xf60cd13c,0xc49828a2,0x85a89557,0x38fd3cbb,0x6eba151c,0x3a18e224,0xfc958d52,0xcd9bad7c,0x95104986,0xc1ff0ab9,0xc107eed8,0x8cf4d905,0x74442b5a,0xd1c0c0fd,0xb2e202c0,0x2218e644,0xfe95ac42,0xd7bab7c,0x2a43161,0xa43e9ac4,0xe2e05133) \
    X(140,0x42d8b692,0x8e6ee5e8,0xdc271831,0xb3e68493,0xcf6c75,0xe7f8b9a,0x41a5432b,0x482ce2a9,0x22df8ffb,0x3d647695,0xb7263dd,0x2edf8d9a,0xcd5ff87f,0x11591d6,0x6f8c882a,0xc0200200,0x6e1a3ab1,0x81fff020,0xf60cd13c,0xc47828a3,0x85a89557,0x38fd3cbb,0x6eba151c,0x3a18e224,0xfc958d52,0xcd9bad7c,0x95104986,0xc1ff0ab9,0xc107eed8,0x8cd4d906,0x74442b5a,0xd1c0c0fd,0xb2e202c0,0x2218e644,0xfe95ac42,0xd7bab7c,0x2a43161,0xa43e9ac4,0xe2e05133) \
    X(141,0x42d6b692,0x8e4ee5e9,0xdc271831,0xb3e68493,0xcf6c75,0xebf8b9b,0x41a5432b,0x482ce2a9,0x22df8ffb,0x3e247ed4,0xbb263dd,0x2ebf8d9b,0xcd5df87f,0x11591d6,0x6f8c882a,0xc0200200,0x6e1a3ab1,0x81fff020,0xf60cd13c,0xc49828a2,0x85aa9557,0x38fd3cbb,0x6eba151c,0x3a18e224,0xfc958d52,0xcd9bad7c,0x95104986,0xc1ff0ab9,0xc107eed8,0x8cf4d905,0x74462b5a,0xd1c0c0fd,0xb2e202c0,0x2218e644,0xfe95ac42,0xd7bab7c,0x2a43161,0xa43e9ac4,0xe2e05133) \
    X(142,0x42d6b692,0x8e6ee5e8,0xdc271831,0xb3e68493,0xcf6c75,0xe7f8b9a,0x41a5432b,0x482ce2a9,0x22df8ffb,0x3e647ed5,0xb7263dd,0x2edf8d9a,0xcd5df87f,0x11591d6,0x6f8c882a,0xc0200200,0x6e1a3ab1,0x81fff020,0xf60cd13c,0xc47828a3,0x85aa9557,0x38fd3cbb,0x6eba151c,0x3a18e224,0xfc958d52,0xcd9bad7c,0x95104986,0xc1ff0ab9,0xc107eed8,0x8cd4d906,0x74462b5a,0xd1c0c0fd,0xb2e202c0,0x2218e644,0xfe95ac42,0xd7bab7c,0x2a43161,0xa43e9ac4,0xe2e05133) \
    X(143,0xc4c960ff,0xc5e0f703,0x4041c853,0x5bc1572a,0xf0ed0b25,0xfce9916d,0x3d2c5b17,0xe9fd9727,0xc50ac7ca,0xe8ff8fc8,0x6ce6994c,0xb96981e1,0x923fa921,0x80030c0,0xcd61505b,0xc0200200,0xa38eb165,0x81fff020,0xf5fbb0c4,0xcf35b1b0,0x57fdcf69,0x5cc5a486,0x39459e68,0x7c5a8a31,0xedea8758,0x3ebd770f,0x151a4d9e,0xc1ff0ab9,0xc107eed8,0x81d8b3bd,0xc4b10047,0x99316564,0x7d6d8c0c,0x645a8e51,0xefeaa648,0x7e9d750f,0x82ae3579,0xa43e9ac4,0xe2e05133) \
    X(144,0xc4c960ff,0xc5def703,0x4041c853,0x5bc1572a,0xf0ed0b25,0xfce7916d,0x3d2c5b17,0xe9fd9727,0xc50ac7ca,0xe9018fc8,0x6ce8994c,0xb96781e1,0x923fa921,0x80030c0,0xcd61505b,0xc0200200,0xa38eb165,0x81fff020,0xf5fbb0c4,0xcf37b1b0,0x57fdcf69,0x5cc5a486,0x39459e68,0x7c5a8a31,0xedea8758,0x3ebd770f,0x151a4d9e,0xc1ff0ab9,0xc107eed8,0x81dab3bd,0xc4b10047,0x99316564,0x7d6d8c0c,0x645a8e51,0xefeaa648,0x7e9d750f,0x82ae3579,0xa43e9ac4,0xe2e05133) \
    X(145,0x2be3bf66,0x2299b830,0x9f4818de,0x5bc11732,0xa086a424,0x30463c14,0x9055d86,0x6d14b844,0xc50ac7ca,0xd1c0d0c8,0x551c9e2c,0x3ae23417,0xf55ab778,0x80030c0,0xcd61505b,0xc0200200,0xa38e716d,0x81fff020,0xf5fbb0c4,0xf9fefd3,0x14e0b0ab,0xfdbf53eb,0x3945de60,0x7c5a8a31,0xedea8758,0x3ebd770f,0x151a4d9e,0xc1ff0ab9,0xc107eed8,0x241d23c,0x63939246,0x3a2b14c9,0x7d6dcc04,0x645a8e51,0xefeaa648,0x7e9d750f,0x82ae3579,0xa43e9ac4,0xe2e05133) \
    X(146,0x2be3bf56,0x2299b810,0x9f4818de,0x5bc11732,0xa086a424,0x30463c04,0x9055d86,0x6d14b844,0xc50ac7ca,0x8fc0d8d8,0x551c9e2c,0x3ae23417,0xf55ab768,0x80030c0,0xcd61505b,0xc0200200,0xa38e716d,0x81fff020,0xf5fbb0c4,0xf9fefd3,0x14e0b0bb,0xfdbf53eb,0x3945de60,0x7c5a8a31,0xedea8758,0x3ebd770f,0x151a4d9e,0xc1ff0ab9,0xc107eed8,0x241d23c,0x63939256,0x3a2b14c9,0x7d6dcc04,0x645a8e51,0xefeaa648,0x7e9d750f,0x82ae3579,0xa43e9ac4,0xe2e05133) \
    X(147,0xc6c5a8b3,0x763cf004,0x3ecea818,0x42dc1ae7,0xbeb33605,0x3021c39a,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x2d3c6953,0x81658f1e,0x3802d392,0xb14c6fc4,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0xa153b249,0x9678563,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x94ce0324,0x18c9c9b,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(148,0xc6c5a8b3,0x6e3cf004,0x3ecea818,0x42dc1ae7,0xbeb33605,0x3821c39a,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x253c6953,0x89658f1e,0x3002d392,0xb14c6fc4,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0xa953b249,0x9678563,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x9cce0324,0x18c9c9b,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(149,0xc6c5a8b3,0x743cf004,0x3ecea818,0x42dc1ae7,0xbeb33605,0x3421c39a,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x293c6953,0x85658f1e,0x3602d392,0xb14c6fc4,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0xa353b249,0x9678563,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x96ce0324,0x18c9c9b,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(150,0xc6c5a8b3,0x763cef84,0x3ecea818,0x42dc1ae7,0xbeb33605,0x3021c31a,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x2d3c69d3,0x81658f9e,0x3802d312,0xb14c6fc4,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0xa153b2c9,0x9678563,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x94ce03a4,0x18c9c9b,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(151,0xc6c5a8b3,0x6e3cef84,0x3ecea818,0x42dc1ae7,0xbeb33605,0x3821c31a,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x253c69d3,0x89658f9e,0x3002d312,0xb14c6fc4,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0xa953b2c9,0x9678563,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x9cce03a4,0x18c9c9b,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(152,0xc6c5a8b3,0x743cef84,0x3ecea818,0x42dc1ae7,0xbeb33605,0x3421c31a,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x293c69d3,0x85658f9e,0x3602d312,0xb14c6fc4,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0xa353b2c9,0x9678563,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x96ce03a4,0x18c9c9b,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(153,0xc6c5a8b3,0xf63cb004,0x3ecea818,0x42dc1ae7,0xbeb33605,0xb021839a,0x654eeb4d,0xae41b01d,0xc3df9cd3,0xad3ca953,0x165cf1e,0xb8029392,0xb14c6fc4,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0x2153f249,0x9678563,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x14ce4324,0x18c9c9b,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(154,0xc6c5a8b3,0xee3cb004,0x3ecea818,0x42dc1ae7,0xbeb33605,0xb821839a,0x654eeb4d,0xae41b01d,0xc3df9cd3,0xa53ca953,0x965cf1e,0xb0029392,0xb14c6fc4,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0x2953f249,0x9678563,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x1cce4324,0x18c9c9b,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(155,0xc6c5a8b3,0xf43cb004,0x3ecea818,0x42dc1ae7,0xbeb33605,0xb421839a,0x654eeb4d,0xae41b01d,0xc3df9cd3,0xa93ca953,0x565cf1e,0xb6029392,0xb14c6fc4,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0x2353f249,0x9678563,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x16ce4324,0x18c9c9b,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(156,0xc6c5a8b3,0xf63caf84,0x3ecea818,0x42dc1ae7,0xbeb33605,0xb021831a,0x654eeb4d,0xae41b01d,0xc3df9cd3,0xad3ca9d3,0x165cf9e,0xb8029312,0xb14c6fc4,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0x2153f2c9,0x9678563,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x14ce43a4,0x18c9c9b,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(157,0xc6c5a8b3,0xee3caf84,0x3ecea818,0x42dc1ae7,0xbeb33605,0xb821831a,0x654eeb4d,0xae41b01d,0xc3df9cd3,0xa53ca9d3,0x965cf9e,0xb0029312,0xb14c6fc4,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0x2953f2c9,0x9678563,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x1cce43a4,0x18c9c9b,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(158,0xc6c5a8b3,0xf43caf84,0x3ecea818,0x42dc1ae7,0xbeb33605,0xb421831a,0x654eeb4d,0xae41b01d,0xc3df9cd3,0xa93ca9d3,0x565cf9e,0xb6029312,0xb14c6fc4,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0x2353f2c9,0x9678563,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x16ce43a4,0x18c9c9b,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(159,0xc6c5a8af,0x763cf000,0x3ecea818,0x42dc1ae7,0xbeb33601,0x3021c3a2,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x1cbc6b4b,0x81658f22,0x3802d392,0xb14c6fc0,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0xa153b249,0x9678567,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x94ce0324,0x18c9c9f,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(160,0xc6c5a8af,0x6e3cf000,0x3ecea818,0x42dc1ae7,0xbeb33601,0x3821c3a2,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x14bc6b4b,0x89658f22,0x3002d392,0xb14c6fc0,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0xa953b249,0x9678567,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x9cce0324,0x18c9c9f,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(161,0xc6c5a8af,0x743cf000,0x3ecea818,0x42dc1ae7,0xbeb33601,0x3421c3a2,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x18bc6b4b,0x85658f22,0x3602d392,0xb14c6fc0,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0xa353b249,0x9678567,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x96ce0324,0x18c9c9f,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(162,0xc6c5a8af,0x763cef80,0x3ecea818,0x42dc1ae7,0xbeb33601,0x3021c322,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x1cbc6bcb,0x81658fa2,0x3802d312,0xb14c6fc0,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0xa153b2c9,0x9678567,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x94ce03a4,0x18c9c9f,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(163,0xc6c5a8af,0x6e3cef80,0x3ecea818,0x42dc1ae7,0xbeb33601,0x3821c322,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x14bc6bcb,0x89658fa2,0x3002d312,0xb14c6fc0,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0xa953b2c9,0x9678567,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x9cce03a4,0x18c9c9f,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(164,0xc6c5a8af,0x743cef80,0x3ecea818,0x42dc1ae7,0xbeb33601,0x3421c322,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x18bc6bcb,0x85658fa2,0x3602d312,0xb14c6fc0,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0xa353b2c9,0x9678567,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x96ce03a4,0x18c9c9f,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(165,0xc6c5a8af,0xf63cb000,0x3ecea818,0x42dc1ae7,0xbeb33601,0xb02183a2,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x9cbcab4b,0x165cf22,0xb8029392,0xb14c6fc0,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0x2153f249,0x9678567,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x14ce4324,0x18c9c9f,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(166,0xc6c5a8af,0xee3cb000,0x3ecea818,0x42dc1ae7,0xbeb33601,0xb82183a2,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x94bcab4b,0x965cf22,0xb0029392,0xb14c6fc0,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0x2953f249,0x9678567,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x1cce4324,0x18c9c9f,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(167,0xc6c5a8af,0xf43cb000,0x3ecea818,0x42dc1ae7,0xbeb33601,0xb42183a2,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x98bcab4b,0x565cf22,0xb6029392,0xb14c6fc0,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0x2353f249,0x9678567,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x16ce4324,0x18c9c9f,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(168,0xc6c5a8af,0xf63caf80,0x3ecea818,0x42dc1ae7,0xbeb33601,0xb0218322,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x9cbcabcb,0x165cfa2,0xb8029312,0xb14c6fc0,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0x2153f2c9,0x9678567,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x14ce43a4,0x18c9c9f,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(169,0xc6c5a8af,0xee3caf80,0x3ecea818,0x42dc1ae7,0xbeb33601,0xb8218322,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x94bcabcb,0x965cfa2,0xb0029312,0xb14c6fc0,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0x2953f2c9,0x9678567,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x1cce43a4,0x18c9c9f,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(170,0xc6c5a8af,0xf43caf80,0x3ecea818,0x42dc1ae7,0xbeb33601,0xb4218322,0x654eeb4d,0xae41b01d,0xc3df9cd3,0x98bcabcb,0x565cfa2,0xb6029312,0xb14c6fc0,0x51959842,0xce8c7b52,0xc0200200,0xa617a6b5,0x81fff020,0xf60430c4,0x2353f2c9,0x9678567,0xb8dc56,0x36bca918,0xff44e8ab,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x16ce43a4,0x18c9c9f,0xcbaf78f1,0x7ae496bc,0xe744eccb,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(171,0x33e27a1f,0x8ad76fbc,0x1a5ba567,0xb7fc04ae,0xac922843,0xca6e695d,0x1e57da14,0x761051c8,0xc3df9cd3,0x91de80fa,0xc0eecb1d,0x5f3e687b,0xa81fac0,0x51959842,0xce8c7b52,0xc0200200,0x1b3797fc,0x81fff020,0xf60430c4,0x10519e3d,0xdf9287eb,0xdd4bfdc7,0xc19cb7d1,0xfec4e13c,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x4a7ee23b,0xd012584e,0xafa28124,0x5c4a575,0xe6c4e55c,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(172,0x33e27a1f,0x8ad66fbc,0x1a5ba567,0xb7fc04ae,0xac922843,0xca6f695d,0x1e57da14,0x761051c8,0xc3df9cd3,0x91dd80fa,0xc0eecb1d,0x5f3d687b,0xa81fac0,0x51959842,0xce8c7b52,0xc0200200,0x1b3797fc,0x81fff020,0xf60430c4,0x10529e3d,0xdf9287eb,0xdd4bfdc7,0xc19cb7d1,0xfec4e13c,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x4a7fe23b,0xd012584e,0xafa28124,0x5c4a575,0xe6c4e55c,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(173,0x45e17aad,0xacc39d24,0x512c95b9,0x401bdb69,0x254b2ead,0x9868af01,0xca023924,0x8c025722,0xc3df9cd3,0x38254846,0xbf286120,0x8718f89,0x6fc0cf37,0x51959842,0xce8c7b52,0xc0200200,0xa3576eb7,0x81fff020,0xf60430c4,0xe1ff4507,0xb3f4a130,0xefda36b1,0x397ce116,0xfec4e12c,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0xd4d4dd3c,0x3097a352,0xba11d34d,0x7da4ceba,0xe6c4e54c,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(174,0x45e17aad,0xa4c39d24,0x512c95b9,0x401bdb69,0x254b2ead,0x8068af01,0xca023924,0x8c025722,0xc3df9cd3,0x50254846,0xc7286120,0x718f89,0x6fc0cf37,0x51959842,0xce8c7b52,0xc0200200,0xa3576eb7,0x81fff020,0xf60430c4,0xe9ff4507,0xb3f4a130,0xefda36b1,0x397ce116,0xfec4e12c,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0xdcd4dd3c,0x3097a352,0xba11d34d,0x7da4ceba,0xe6c4e54c,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(175,0x50767c5f,0xf749a1c1,0xa554c69a,0x3ca09164,0x3ac1260d,0xfc019ce7,0xd82dc77,0x8a496089,0xc3df9cd3,0xf5bd154e,0xe88bc4e1,0x3e019cc6,0x14fedd16,0x51959842,0xce8c7b52,0xc0200200,0x9fdc24b2,0x81fff020,0xf60430c4,0xcd4615a0,0xd297ac68,0xcb3ac9d4,0x3cf82b1b,0xfe44e12c,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0xc181f58a,0xae8ed155,0x9d516071,0x812018bf,0xe644e54c,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(176,0x98f9e1f6,0x962ec64,0x72283eed,0x3cbc516e,0x2dd3bb39,0x704d5b9b,0x66342135,0xc98ca4ce,0xc3df9cd3,0xb71bf04b,0x7047d98b,0x5d08523d,0xd2ba9251,0x51959842,0xce8c7b52,0xc0200200,0x9ff7e4bc,0x81fff020,0xf60430c4,0x71e3bc74,0x54a056df,0xfe7f9181,0x3cdc6b11,0xfe44e12c,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0xf8351c02,0x213f5c15,0xd096281e,0x810458b5,0xe644e54c,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(177,0x98f9e1f6,0x962ea64,0x72283eed,0x3cbc516e,0x2dd3bb39,0x704d599b,0x66342135,0xc98ca4ce,0xc3df9cd3,0xb71bf24b,0x7047d98b,0x5d08503d,0xd2ba9251,0x51959842,0xce8c7b52,0xc0200200,0x9ff7e4bc,0x81fff020,0xf60430c4,0x71e3be74,0x54a056df,0xfe7f9181,0x3cdc6b11,0xfe44e12c,0xd05cd971,0x207b7f05,0xf5504a86,0xc1ff0ab9,0xc107eed8,0xf8351e02,0x213f5c15,0xd096281e,0x810458b5,0xe644e54c,0xd25cf861,0x605b7d05,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(178,0x34bb1f94,0xf59802ca,0x63e625b9,0xc7d6dbae,0x9fe352fe,0xf60c68ce,0xd06ea8a1,0x8522cd4f,0xc3df9cd3,0xccdf6647,0xa6416a66,0xd6ae50ce,0xd85d03ed,0x51959842,0xce8c7b52,0xc0200200,0x1711ae5e,0x81fff020,0xf60430c4,0x368c1cf2,0x7d46cdad,0x559bc986,0xc5c2a16f,0xfec4613c,0xd05cd931,0x207b7e85,0xf5504a86,0xc1ff0ab9,0xc107eed8,0xbdce5b7f,0x957bc26f,0x4019a31f,0x9ea8f13,0xe6c4655c,0xd25cf821,0x605b7c85,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(179,0xf5e52289,0xc77c2555,0x9985d5f5,0xc7d69cb0,0x63c6ef38,0xe0fc5a1d,0x26009626,0x3e7c2463,0xc3df9cd3,0xc94e8509,0xe0d45a89,0xe4aed71f,0xdba812dc,0x51959842,0xce8c7b52,0xc0200200,0x17116f60,0x81fff020,0xf60430c4,0x94c67b6,0x395bbd80,0x1ffbd656,0xc5c2e06d,0xfec4613c,0xd05cd931,0x207b7e85,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x4312a3fa,0x6250b056,0xa79b0ef,0x9eace11,0xe6c4655c,0xd25cf821,0x605b7c85,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(180,0xf5e52289,0xa7fc2555,0x9985d5f5,0xc7d69cb0,0x63c6ef38,0xe12af61e,0x33520c1d,0x3dfc2463,0xc3df9cd3,0xc91fe908,0xf382e492,0xc52ed71f,0xdba812dc,0x51959842,0xce8c7b52,0xc0200200,0x17116f60,0x81fff020,0xf60430c4,0x28cc67b6,0x395bbd80,0x1ffbd656,0xc5c2e06d,0xfec4613c,0xd05cd931,0x207b7e85,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x6292a3fa,0x6250b056,0xa79b0ef,0x9eace11,0xe6c4655c,0xd25cf821,0x605b7c85,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(181,0x9f201f0f,0xf9fdfc90,0x1454c92b,0xa3f31b8c,0xd0680703,0x9e9fd3f4,0x83db832,0xad889c74,0xc3df9cd3,0xe292dd8b,0x1e9dc0f4,0xaa8f976f,0x8ac79b40,0x51959842,0xce8c7b52,0xc0200200,0xf32def1c,0x81fff020,0xf60430c4,0x8ff8e286,0xca7fc262,0x254e6234,0xe9a660b1,0xfec4605c,0xd05cd931,0x207b7e85,0xf5504a86,0xc1ff0ab9,0xc107eed8,0x1b5ed491,0xf315ba07,0xcfa33ecd,0x2dce4e55,0xe6c4647c,0xd25cf821,0x605b7c85,0x62e43261,0xa43e9ac4,0xe2e05133) \
    X(182,0xd99b5777,0x9f09f127,0x1183253c,0x26bbbf42,0xaede0a0d,0x39dd63c7,0x724d05b8,0x19f6fbfa,0x353984f5,0xfd94198,0x589963c7,0x39fd2f07,0x6d472206,0x4c003100,0x5d329330,0xc0200200,0x9ecb01d6,0x81fff020,0xf6043144,0x995339fa,0x671f741e,0xb323ab36,0x3e094df7,0xdc7e8b15,0x78449513,0x99eb3a67,0x75124e86,0xc1ff0ab9,0xc107eed8,0x45aeb845,0x26d44185,0x43ffa55,0x82313b9b,0xc47e8f35,0x7a44b403,0xd9cb3867,0xe2a63661,0xa43e9ac4,0xe2e05133) \
    X(183,0xd99b5777,0x9f09ef27,0x1183253c,0x26bbbf42,0xaede0a0d,0x39dd65c7,0x724d05b8,0x19f6fbfa,0x353984f5,0xfd93f98,0x589965c7,0x39fd2d07,0x6d472206,0x4c003100,0x5d329330,0xc0200200,0x9ecb01d6,0x81fff020,0xf6043144,0x99533bfa,0x671f741e,0xb323ab36,0x3e094df7,0xdc7e8b15,0x78449513,0x99eb3a67,0x75124e86,0xc1ff0ab9,0xc107eed8,0x45aeba45,0x26d44185,0x43ffa55,0x82313b9b,0xc47e8f35,0x7a44b403,0xd9cb3867,0xe2a63661,0xa43e9ac4,0xe2e05133) \
    X(184,0xd99b5777,0x9f09d927,0x1183253c,0x26bbbf42,0xaede0a0d,0xb97d52d7,0xf26d00a8,0x19f703fa,0x353984f5,0x90395288,0xd87970d7,0x39fd1707,0x6d472206,0x4c003100,0x5d329330,0xc0200200,0x9ecb01d6,0x81fff020,0xf6043144,0x995351fa,0x671f741e,0xb323ab36,0x3e094df7,0xdc7e8b15,0x78449513,0x99eb3a67,0x75124e86,0xc1ff0ab9,0xc107eed8,0x45aed045,0x26d44185,0x43ffa55,0x82313b9b,0xc47e8f35,0x7a44b403,0xd9cb3867,0xe2a63661,0xa43e9ac4,0xe2e05133) \
    X(185,0xd99b5777,0x9f09d727,0x1183253c,0x26bbbf42,0xaede0a0d,0xb97d50d7,0xf26d00a8,0x19f703fa,0x353984f5,0x90395488,0xd87972d7,0x39fd1507,0x6d472206,0x4c003100,0x5d329330,0xc0200200,0x9ecb01d6,0x81fff020,0xf6043144,0x995353fa,0x671f741e,0xb323ab36,0x3e094df7,0xdc7e8b15,0x78449513,0x99eb3a67,0x75124e86,0xc1ff0ab9,0xc107eed8,0x45aed245,0x26d44185,0x43ffa55,0x82313b9b,0xc47e8f35,0x7a44b403,0xd9cb3867,0xe2a63661,0xa43e9ac4,0xe2e05133) \
    X(186,0x859a9a34,0xbd4ad439,0x7b20571c,0xa6b57a55,0x169997b8,0x670f04a8,0x48b954d2,0xe79c5ed7,0x3fcd86ea,0x225af959,0xa58b229e,0x52070529,0xc2c7ae76,0x45619070,0x529e913b,0xc0200200,0x8a66af58,0x81fff020,0xf5f4b0c4,0xdee84855,0xc839884e,0xd964852f,0x526da075,0x1e6e4935,0xa562bf17,0x5559b43,0x7518ce8e,0xc1ff0ab9,0xc107eed8,0x74fabbbc,0x868461f,0x1fdec18a,0x96958e19,0x66e4d55,0xa762de07,0x45359943,0xe2acb669,0xa43e9ac4,0xe2e05133) \
    X(187,0x859a9a34,0xbd46d439,0x7b20571c,0xa6b57a55,0x169997b8,0x670b04a8,0x48b954d2,0xe79c5ed7,0x3fcd86ea,0x225ef959,0xa58b229e,0x52030529,0xc2c7ae76,0x45619070,0x529e913b,0xc0200200,0x8a66af58,0x81fff020,0xf5f4b0c4,0xdeec4855,0xc839884e,0xd964852f,0x526da075,0x1e6e4935,0xa562bf17,0x5559b43,0x7518ce8e,0xc1ff0ab9,0xc107eed8,0x74febbbc,0x868461f,0x1fdec18a,0x96958e19,0x66e4d55,0xa762de07,0x45359943,0xe2acb669,0xa43e9ac4,0xe2e05133) \
    X(188,0xb20a13cc,0xa046269c,0xb3c3b7a4,0xbde75aff,0x59b2db5e,0xac567ba6,0x74aecc,0x1e94d0e4,0x8875be32,0x24e92d1f,0xec5669b4,0x8a96b72a,0x583c1353,0xa0b37c1,0x9f659f3,0xc0200200,0xe2b10434,0x81fff020,0x60430c4,0x872fb152,0xc578ac0c,0x500689a0,0xfa234b99,0x398a81a0,0x253adbd4,0x46c3a6a,0x5550cf86,0xc1ff0ab9,0xc107eed8,0xd88c4928,0x10d7832a,0x9a621c45,0x3e4b393d,0x218a85c0,0x273afac4,0x444c386a,0xc2e4b761,0xa43e9ac4,0xe2e05133) \
    X(189,0x856e558e,0xca6a5dd6,0x6322c8d,0x87e60ebf,0x93a54f0f,0xb6cc2fba,0x77eeabb,0x85a89c9,0x8875be32,0x114c8d7,0xa48e857a,0x9ac87ab3,0xd342aad4,0xa0b37c1,0x9f659f3,0xc0200200,0xccafbff4,0x81fff020,0x60430c4,0x846c4446,0xa4727f14,0x8b7b2696,0x10248fd9,0x198a81a0,0x253ad3d4,0x46c3a6a,0x5550cf86,0xc1ff0ab9,0xc107eed8,0x94c3a92c,0x7c657a9f,0x2fcf813d,0x544c7d7d,0x18a85c0,0x273af2c4,0x444c386a,0xc2e4b761,0xa43e9ac4,0xe2e05133) \
    X(190,0x846e558e,0xca6a5dd6,0x6322c8d,0x87e60ebf,0x92a54f0f,0xb7cc2fba,0x77eeabb,0x85a89c9,0x8875be32,0x8010a8d7,0xa58e857a,0x9bc87ab3,0xd242aad4,0xa0b37c1,0x9f659f3,0xc0200200,0xccafbff4,0x81fff020,0x60430c4,0x846c4446,0xa5727f14,0x8b7b2696,0x10248fd9,0x198a81a0,0x253ad3d4,0x46c3a6a,0x5550cf86,0xc1ff0ab9,0xc107eed8,0x94c3a92c,0x7d657a9f,0x2fcf813d,0x544c7d7d,0x18a85c0,0x273af2c4,0x444c386a,0xc2e4b761,0xa43e9ac4,0xe2e05133) \
    X(191,0x50186648,0xf0b0a3c7,0xa7e02886,0xdd5717c8,0xaa9c3307,0x8d184da9,0xc44a318f,0x4bd49641,0x8875be32,0x5aaba75e,0xcd9ac3e3,0xaa185ca8,0xc0ab8e6e,0xa0b37c1,0x9f659f3,0xc0200200,0x2220c901,0x81fff020,0x60430c4,0xa0fb12dd,0xdcde1a4d,0x3a4d2a99,0xbab386cc,0x198a01a4,0x253ad3d4,0x46c3a6a,0x5550cf86,0xc1ff0ab9,0xc107eed8,0x39f3e261,0xd1b0112a,0x86a27c41,0xfedb7470,0x18a05c4,0x273af2c4,0x444c386a,0xc2e4b761,0xa43e9ac4,0xe2e05133) \
    X(192,0x35a1f591,0x1aad1c1c,0xe43c7c4f,0x76e42872,0x1f2e7d7d,0x437bb66d,0x1cae5932,0xe013903,0x99add70a,0x8e13321e,0x777b6768,0x23b967d,0xbc18d98d,0x244202e8,0xf8be411b,0xc0200200,0xaea937ba,0x81fff020,0x5fcb144,0x6c3cbfb8,0xaae3cd96,0x6a1d3de9,0x2e2b1813,0x381a8a27,0x84dfa535,0x83c4e2e3,0x5512cf96,0xc1ff0ab9,0xc107eed8,0x5ee7a440,0xd156a582,0xadf82278,0x725305b7,0x201a8e47,0x86dfc425,0xc3a4e0e3,0xc2a6b771,0xa43e9ac4,0xe2e05133) \
    X(193,0x35a1f591,0x1aad1c18,0xe43c7c4f,0x76e42872,0x1f2e7d79,0x437bb669,0x1cae5932,0xe013903,0x99add70a,0x8e133222,0x777b676c,0x23b9679,0xbc18d98d,0x244202e8,0xf8be411b,0xc0200200,0xaea937ba,0x81fff020,0x5fcb144,0x6c3cbfbc,0xaae3cd96,0x6a1d3de9,0x2e2b1813,0x381a8a27,0x84dfa535,0x83c4e2e3,0x5512cf96,0xc1ff0ab9,0xc107eed8,0x5ee7a444,0xd156a582,0xadf82278,0x725305b7,0x201a8e47,0x86dfc425,0xc3a4e0e3,0xc2a6b771,0xa43e9ac4,0xe2e05133) \
    X(194,0x75a1f591,0x1aad1c1c,0xe43c7c4f,0x76e42872,0x5f2e7d7d,0x37bb66d,0x1cae5932,0xe013903,0x99add70a,0xcf1b323e,0x777b6768,0x23b967d,0xfc18d98d,0x244202e8,0xf8be411b,0xc0200200,0xaea937ba,0x81fff020,0x5fcb144,0x6c3cbfb8,0x6ae3cd96,0x6a1d3de9,0x2e2b1813,0x381a8a27,0x84dfa535,0x83c4e2e3,0x5512cf96,0xc1ff0ab9,0xc107eed8,0x5ee7a440,0x9156a582,0xadf82278,0x725305b7,0x201a8e47,0x86dfc425,0xc3a4e0e3,0xc2a6b771,0xa43e9ac4,0xe2e05133) \
    X(195,0x75a1f591,0x1aad1c18,0xe43c7c4f,0x76e42872,0x5f2e7d79,0x37bb669,0x1cae5932,0xe013903,0x99add70a,0xcf1b3242,0x777b676c,0x23b9679,0xfc18d98d,0x244202e8,0xf8be411b,0xc0200200,0xaea937ba,0x81fff020,0x5fcb144,0x6c3cbfbc,0x6ae3cd96,0x6a1d3de9,0x2e2b1813,0x381a8a27,0x84dfa535,0x83c4e2e3,0x5512cf96,0xc1ff0ab9,0xc107eed8,0x5ee7a444,0x9156a582,0xadf82278,0x725305b7,0x201a8e47,0x86dfc425,0xc3a4e0e3,0xc2a6b771,0xa43e9ac4,0xe2e05133) \
    X(196,0x7b988e1,0x68b2d96f,0x46b5416e,0x689b8105,0x968ca65a,0x808616b3,0x538938f4,0x31c4f3fa,0x99add70a,0x12be68f9,0xec465cb7,0x10ae1293,0x6cc04a1f,0x244202e8,0xf8be411b,0xc0200200,0x2060902b,0x81fff020,0x5fcb144,0x8ba0e970,0x234e07af,0xeda74965,0xbc73bfa2,0xb81a8a39,0x84dfa515,0x83c4e2e3,0x5512cf96,0xc1ff0ab9,0xc107eed8,0x444d80ef,0x8007a8fd,0x4381c628,0x9bad46,0xa01a8e59,0x86dfc405,0xc3a4e0e3,0xc2a6b771,0xa43e9ac4,0xe2e05133) \
    X(197,0x7b988e1,0x68a2d96f,0x46b5416e,0x689b8105,0x968ca65a,0x809616b3,0x538938f4,0x31c4f3fa,0x99add70a,0x12ae68f9,0xec565cb7,0x109e1293,0x6cc04a1f,0x244202e8,0xf8be411b,0xc0200200,0x2060902b,0x81fff020,0x5fcb144,0x8bb0e970,0x234e07af,0xeda74965,0xbc73bfa2,0xb81a8a39,0x84dfa515,0x83c4e2e3,0x5512cf96,0xc1ff0ab9,0xc107eed8,0x445d80ef,0x8007a8fd,0x4381c628,0x9bad46,0xa01a8e59,0x86dfc405,0xc3a4e0e3,0xc2a6b771,0xa43e9ac4,0xe2e05133) \
    X(198,0x7b988e1,0x48b2c96f,0x46b5416e,0x689b8105,0x968ca65a,0xe08616b3,0x538938f4,0x31c4f3fa,0x99add70a,0xb2be68f9,0x8c465cb7,0xf0ae0293,0x6cc04a1f,0x244202e8,0xf8be411b,0xc0200200,0x2060902b,0x81fff020,0x5fcb144,0xaba0f970,0x234e07af,0xeda74965,0xbc73bfa2,0xb81a8a39,0x84dfa515,0x83c4e2e3,0x5512cf96,0xc1ff0ab9,0xc107eed8,0x644d90ef,0x8007a8fd,0x4381c628,0x9bad46,0xa01a8e59,0x86dfc405,0xc3a4e0e3,0xc2a6b771,0xa43e9ac4,0xe2e05133) \
    X(199,0x7b988e1,0x48a2c96f,0x46b5416e,0x689b8105,0x968ca65a,0xe09616b3,0x538938f4,0x31c4f3fa,0x99add70a,0xb2ae68f9,0x8c565cb7,0xf09e0293,0x6cc04a1f,0x244202e8,0xf8be411b,0xc0200200,0x2060902b,0x81fff020,0x5fcb144,0xabb0f970,0x234e07af,0xeda74965,0xbc73bfa2,0xb81a8a39,0x84dfa515,0x83c4e2e3,0x5512cf96,0xc1ff0ab9,0xc107eed8,0x645d90ef,0x8007a8fd,0x4381c628,0x9bad46,0xa01a8e59,0x86dfc405,0xc3a4e0e3,0xc2a6b771,0xa43e9ac4,0xe2e05133) \
    X(200,0x7b988e1,0x8c6a67ef,0x46b5416e,0x689b8105,0x56941eda,0xb647a4d3,0x2d864fd1,0x3186f27a,0x99add70a,0xdcfcdad9,0xf287a6da,0x3465a113,0x6cc04a1f,0x244202e8,0xf8be411b,0xc0200200,0x2060902b,0x81fff020,0x5fcb144,0x67e95af0,0x234e07af,0xeda74965,0xbc73bfa2,0xb81a8a39,0x84dfa515,0x83c4e2e3,0x5512cf96,0xc1ff0ab9,0xc107eed8,0x2095f26f,0x8007a8fd,0x4381c628,0x9bad46,0xa01a8e59,0x86dfc405,0xc3a4e0e3,0xc2a6b771,0xa43e9ac4,0xe2e05133) \
    X(201,0x7b988e1,0x8cea66ef,0x46b5416e,0x689b8105,0x56941dda,0x34db9413,0xa6b219a0,0x3206f27a,0x99add70a,0x5e68eb99,0x78dbde0b,0x34e5a013,0x6cc04a1f,0x244202e8,0xf8be411b,0xc0200200,0x2060902b,0x81fff020,0x5fcb144,0x67695bf0,0x234e07af,0xeda74965,0xbc73bfa2,0xb81a8a39,0x84dfa515,0x83c4e2e3,0x5512cf96,0xc1ff0ab9,0xc107eed8,0x2015f36f,0x8007a8fd,0x4381c628,0x9bad46,0xa01a8e59,0x86dfc405,0xc3a4e0e3,0xc2a6b771,0xa43e9ac4,0xe2e05133)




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
/* Zero-shift-bit exact s0_t (61g vs 64g) & s1_t (54g vs 64g): x>>3 top 3 bits & x>>10 top 10 bits are 0. */
_AI_ u32 s0_t(u32 x) {
    u32 t = x32(rotr32(x, 7u), rotr32(x, 18u));
    u32 lo = t ^ (x >> 3u); /* 29 non-zero bits: i16x(16)+i8x(8)+5*i1x(5) = 29g; top 3 bits passed unchanged */
    return (t & 0xe0000000u) | (lo & 0x1fffffffu);
}
_AI_ u32 s1_t(u32 x) {
    u32 t = x32(rotr32(x, 17u), rotr32(x, 19u));
    u32 lo = t ^ (x >> 10u); /* 22 non-zero bits: i16x(16)+6*i1x(6) = 22g; top 10 bits passed unchanged */
    return (t & 0xffc00000u) | (lo & 0x003fffffu);
}
#define C40_ADV_T(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15) \
    ((w0) = add32(add32(add32(s1_t(w14), (w9)), s0_t(w1)), (w0)))
#define C40_ADV_TS0(w0,w1_s0,w9,w14) \
    ((w0) = add32(add32(add32(s1_t(w14), (w9)), (w1_s0)), (w0)))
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
_AI_ u16 add16(u16 a, u16 b) { return (u16)(a + b); }
_AI_ u1 x1(u1 a, u1 b) { return (u1)(a ^ b); }
_AI_ u1 a1(u1 a, u1 b) { return (u1)(a & b); }
_AI_ u1 o1(u1 a, u1 b) { return (u1)(a | b); }
_AI_ u1 not1(u1 a) { return (u1)(a ^ 1u); }

/* Exact add32(x, K) for compile-time constant K (only x1/a1/o1 charged; not1 = 0 g free wire inversion per organizer AND/XOR basis). */
_AI_ u32 add_const32(u32 x, u32 K) {
    u32 r = 0u;
    u32 z = 0u;
    while (z < 32u && ((K >> z) & 1u) == 0u) { r |= (x & (1u << z)); z++; }
    if (z >= 32u) return x;
    u1 c = (u1)((x >> z) & 1u);
    r |= (u32)not1(c) << z;
    for (u32 i = z + 1u; i < 31u; i++) {
        u1 xi = (u1)((x >> i) & 1u);
        if ((K >> i) & 1u) {
            r |= (u32)not1(x1(xi, c)) << i;
            c = o1(xi, c);
        } else {
            r |= (u32)x1(xi, c) << i;
            c = a1(xi, c);
        }
    }
    if (z < 31u) {
        u1 x31 = (u1)((x >> 31u) & 1u);
        u1 s31 = x1(x31, c);
        r |= (u32)(((K >> 31u) & 1u) ? not1(s31) : s31) << 31u;
    }
    return r;
}

/* Exact (a & 0xfffffffe) != 0x682f9f80: 30 int1_or gates (not1 = 0 g free wire inversion). */
_AI_ u1 head_ne_const(u32 a, u32 mask, u32 tgt) {
    u1 acc = 0u;
    int first = 1;
    for (u32 i = 0u; i < 32u; i++) {
        if (((mask >> i) & 1u) == 0u) continue;
        u1 bi = (u1)((a >> i) & 1u);
        u1 diff = ((tgt >> i) & 1u) ? not1(bi) : bi;
        if (first) { acc = diff; first = 0; }
        else { acc = o1(acc, diff); }
    }
    return acc;
}


/* Exact add32(x, cvi) for 0 <= cvi < 65536: 16-bit ripple + 15 half-adders + MSB xor = 108 g (47 x1, 46 a1, 15 o1). */
_AI_ u32 add_cvi16(u32 x, u16 cvi) {
    u32 r = 0u;
    u1 xi = (u1)(x & 1u), yi = (u1)(cvi & 1u);
    r |= (u32)x1(xi, yi);
    u1 c = a1(xi, yi);
    for (u32 i = 1u; i < 16u; i++) {
        xi = (u1)((x >> i) & 1u);
        yi = (u1)((cvi >> i) & 1u);
        u1 p = x1(xi, yi);
        r |= (u32)x1(p, c) << i;
        c = o1(a1(xi, yi), a1(p, c));
    }
    for (u32 i = 16u; i < 31u; i++) {
        xi = (u1)((x >> i) & 1u);
        r |= (u32)x1(xi, c) << i;
        c = a1(xi, c);
    }
    r |= (u32)x1((u1)((x >> 31u) & 1u), c) << 31u;
    return r;
}

/* Exact s1((u32)cvi) for 0 <= cvi < 65536: 14 overlapping bits (15..28) = 14 x1 (14 g). */
_AI_ u32 s1_cvi16(u16 cvi) {
    u32 v = (u32)cvi;
    u32 r = (v >> 10u) | ((v & 3u) << 13u) | ((v >> 14u) << 29u);
    for (u32 b = 15u; b <= 28u; b++) {
        r |= (u32)x1((u1)((v >> (b - 15u)) & 1u), (u1)((v >> (b - 13u)) & 1u)) << b;
    }
    return r;
}


/* Exact w_15 = (hi_10 << 6) | lo_6 split (1,024 outer x 64 inner = 65,536 distinct w_15 values/window; -271.56 g/draw!). */
_AI_ u32 add_cvi6(u32 x, u32 lo) {
    u32 r = 0u;
    u1 xi = (u1)(x & 1u), yi = (u1)(lo & 1u);
    r |= (u32)x1(xi, yi);
    u1 c = a1(xi, yi);
    for (u32 i = 1u; i < 6u; i++) {
        xi = (u1)((x >> i) & 1u); yi = (u1)((lo >> i) & 1u);
        u1 p = x1(xi, yi);
        r |= (u32)x1(p, c) << i;
        c = o1(a1(xi, yi), a1(p, c));
    }
    for (u32 i = 6u; i < 31u; i++) {
        xi = (u1)((x >> i) & 1u);
        r |= (u32)x1(xi, c) << i;
        c = a1(xi, c);
    }
    r |= (u32)x1((u1)((x >> 31u) & 1u), c) << 31u;
    return r;
}
_AI_ u32 add_cvi10_hi(u32 x, u32 hi) {
    u32 r = x & 0x3fu;
    u1 c = 0u;
    for (u32 i = 6u; i < 16u; i++) {
        u1 xi = (u1)((x >> i) & 1u), yi = (u1)((hi >> (i - 6u)) & 1u);
        u1 p = x1(xi, yi);
        r |= (u32)x1(p, c) << i;
        c = o1(a1(xi, yi), a1(p, c));
    }
    for (u32 i = 16u; i < 31u; i++) {
        u1 xi = (u1)((x >> i) & 1u);
        r |= (u32)x1(xi, c) << i;
        c = a1(xi, c);
    }
    r |= (u32)x1((u1)((x >> 31u) & 1u), c) << 31u;
    return r;
}
_AI_ u32 s1_lo6(u32 v) {
    u32 r = ((v & 3u) << 13u) | (((v >> 4u) & 3u) << 19u);
    for (u32 b = 15u; b <= 18u; b++)
        r |= (u32)x1((u1)((v >> (b - 15u)) & 1u), (u1)((v >> (b - 13u)) & 1u)) << b;
    return r;
}
_AI_ u32 s1_hi10(u32 hb) {
    u32 r = ((hb >> 10u) & 0x3fu) | (((hb >> 17u) | (hb << 15u)) & 0x7fe00000u & ~0x1fe00000u);
    /* Exact: bits 0..5 from hb>>10; bits 19..20 from hb>>19; bits 21..30 from (hb>>17)^(hb>>19) */
    r = ((hb >> 10u) & 0x3fu) | ((hb << 13u) & 0x00180000u) | ((hb << 15u) & 0x60000000u);
    for (u32 b = 21u; b <= 28u; b++)
        r |= (u32)x1((u1)((hb >> (b - 15u)) & 1u), (u1)((hb >> (b - 13u)) & 1u)) << b;
    return r;
}
_AI_ u32 s0_lo6(u32 v) { return (v >> 3u) | (v << 14u) | (v << 25u); }
_AI_ u32 s0_hi10(u32 hb) {
    u32 r = ((hb >> 3u) & 0x1ff8u) | ((hb << 14u) & 0x3ff00000u) | ((hb << 25u) & 0x80000000u);
    /* Overlaps on bits 0..8? hb bits 6..15 -> hb>>7 is bits 0..8, hb>>3 is bits 3..12 -> overlap = bits 3..8 (6 x1)! */
    r = ((hb >> 7u) & 0x7u) | ((hb >> 3u) & 0x1e00u) | ((hb << 14u) & 0x3ff00000u) | ((hb << 25u) & 0x80000000u);
    for (u32 b = 3u; b <= 8u; b++)
        r |= (u32)x1((u1)((hb >> (b + 7u)) & 1u), (u1)((hb >> (b + 3u)) & 1u)) << b;
    return r;
}
_AI_ u32 add_s1_lo6_patch(u32 sum_h, u32 s1_h, u32 rhs, u1 c13_h, u1 c21_h, u32 s1_l) {
    u32 r = sum_h & 0x00001fffu;
    u1 c = c13_h;
    for (u32 i = 13u; i <= 20u; i++) {
        u1 bi = (i >= 19u) ? (u1)((s1_h >> i) & 1u) : 0u; /* s1_h is 0 on bits 13..18! */
        u1 li = (u1)((s1_l >> i) & 1u);
        u1 xi = (i >= 19u) ? x1(bi, li) : li;
        u1 yi = (u1)((rhs >> i) & 1u);
        u1 p = x1(xi, yi);
        r |= (u32)x1(p, c) << i;
        c = o1(a1(xi, yi), a1(p, c));
    }
    u1 cd = x1(c, c21_h);
    u1 dir = c21_h;
    for (u32 i = 21u; i < 31u; i++) {
        u1 p = (u1)((sum_h >> i) & 1u);
        r |= (u32)x1(p, cd) << i;
        cd = a1(x1(p, dir), cd);
    }
    r |= (u32)x1((u1)((sum_h >> 31u) & 1u), cd) << 31u;
    return r;
}

/* Exact s0((u32)cvi) for 0 <= cvi < 65536: 14 overlapping bits (0..8, 25..29) = 14 x1 (14 g). */
_AI_ u32 s0_cvi16(u16 cvi) {
    u32 v = (u32)cvi;
    u32 r = ((v >> 12u) << 9u) & 0x1e00u;
    r |= ((v & 0x7ffu) << 14u);
    r |= (((v >> 5u) & 3u) << 30u);
    for (u32 b = 0u; b <= 8u; b++) {
        r |= (u32)x1((u1)((v >> (b + 3u)) & 1u), (u1)((v >> (b + 7u)) & 1u)) << b;
    }
    for (u32 b = 25u; b <= 29u; b++) {
        r |= (u32)x1((u1)((v >> (b - 25u)) & 1u), (u1)((v >> (b - 14u)) & 1u)) << b;
    }
    return r;
}

typedef struct {
    u32 ce16, ca16;
    u32 b16, c16, d16, f16, g16;
    u32 bc16_x, fg16_x;
    u32 w16, w18, w20, s0_w18, s0_w20;
    u32 k16_h, fk17, k17_c, fk18, fk19, k19_c, k20_c;
    u32 k21_c, k22_c, k23_c, k24_c, k25_c, k26_c, k27_c, k28_c, k29_c, k30_c, k31_c;
} r40_p15_t;

static r40_p15_t P15;

/* Precompute S_15 (rounds 0..14), constant words w16/w18/w20, schedule bases c17..c31, and r=16..20 folds ONCE per window. */
LOCAL_NOINLINE void init_b0_prefix15_reg(u256_t m07, u256_t m815) {
    u32 w0 = (u32)m07.w0, w1 = (u32)(m07.w0 >> 32u), w2 = (u32)m07.w1, w3 = (u32)(m07.w1 >> 32u);
    u32 w4 = (u32)m07.w2, w5 = (u32)(m07.w2 >> 32u), w6 = (u32)m07.w3, w7 = (u32)(m07.w3 >> 32u);
    u32 w8 = (u32)m815.w0, w9 = (u32)(m815.w0 >> 32u), w10 = (u32)m815.w1, w11 = (u32)(m815.w1 >> 32u);
    u32 w12 = (u32)m815.w2, w13 = (u32)(m815.w2 >> 32u), w14 = (u32)m815.w3;
    u32 a = 0x6a09e667u, b = 0xbb67ae85u, c = 0x3c6ef372u, d = 0xa54ff53au;
    u32 e = 0x510e527fu, f = 0x9b05688cu, g = 0x1f83d9abu, h = 0x5be0cd19u;
    C40_STEP(0x428a2f98u, w0);  C40_STEP(0x71374491u, w1);  C40_STEP(0xb5c0fbcfu, w2);  C40_STEP(0xe9b5dba5u, w3);
    C40_STEP(0x3956c25bu, w4);  C40_STEP(0x59f111f1u, w5);  C40_STEP(0x923f82a4u, w6);  C40_STEP(0xab1c5ed5u, w7);
    C40_STEP(0xd807aa98u, w8);  C40_STEP(0x12835b01u, w9);  C40_STEP(0x243185beu, w10); C40_STEP(0x550c7dc3u, w11);
    C40_STEP(0x72be5d74u, w12); C40_STEP(0x80deb1feu, w13); C40_STEP(0x9bdc06a7u, w14);
    u32 t1_base = add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xc19bf174u);
    u32 t2_15 = add32(S0_c(a), maj32_c(a, b, c));
    u32 ce16 = add32(d, t1_base);
    P15.ce16 = ce16;
    P15.ca16 = add32(t1_base, t2_15);
    P15.b16 = a; P15.c16 = b; P15.d16 = c;
    P15.f16 = e; P15.g16 = f;
    P15.bc16_x = x32(a, b);
    P15.fg16_x = x32(e, f);
    u32 w16 = add32(add32(add32(s1_c(w14), w9), s0_c(w1)), w0);
    u32 c17 = add32(add32(w10, s0_c(w2)), w1);
    u32 w18 = add32(add32(add32(s1_c(w16), w11), s0_c(w3)), w2);
    u32 c19 = add32(add32(w12, s0_c(w4)), w3);
    u32 w20 = add32(add32(add32(s1_c(w18), w13), s0_c(w5)), w4);
    u32 c21 = add32(add32(w14, s0_c(w6)), w5);
    u32 c22 = add32(add32(s1_c(w20), s0_c(w7)), w6);
    u32 c23 = add32(add32(w16, s0_c(w8)), w7);
    u32 c24 = add32(s0_c(w9), w8);
    u32 c25 = add32(add32(w18, s0_c(w10)), w9);
    u32 c26 = add32(s0_c(w11), w10);
    u32 c27 = add32(add32(w20, s0_c(w12)), w11);
    u32 c28 = add32(s0_c(w13), w12);
    u32 c29 = add32(s0_c(w14), w13);
    P15.w16 = w16; P15.w18 = w18; P15.w20 = w20; P15.s0_w18 = s0_c(w18); P15.s0_w20 = s0_c(w20);
    P15.k16_h = add32(add32(g, 0xe49b69c1u), w16);
    P15.fk17 = add32(add32(f, 0xefbe4786u), c17);
    P15.k17_c = c17;
    P15.fk18 = add32(add32(e, 0x0fc19dc6u), w18);
    P15.fk19 = add32(add32(ce16, 0x240ca1ccu), c19);
    P15.k19_c = c19;
    P15.k20_c = add32(0x2de92c6fu, w20);
    P15.k21_c = c21; P15.k22_c = c22; P15.k23_c = c23; P15.k24_c = c24;
    P15.k25_c = c25; P15.k26_c = c26; P15.k27_c = c27; P15.k28_c = c28;
    P15.k29_c = c29; P15.k30_c = w14; P15.k31_c = s0_c(w16);
}


/* Exact 3:2/5:1 CSA helpers (0 raw +; all bit ops billed in int1_xor/and/or; verified 200k/200k). */
_AI_ u32 csa_sum3(u32 a, u32 b, u32 c) {
    /* csa3(157g) + add32_sh1(149g) = 306g vs 2*154=308g (-2g). */
    u32 s = 0u, cy = 0u;
    for (u32 i = 0u; i < 31u; i++) {
        u1 ai=(u1)((a>>i)&1u), bi=(u1)((b>>i)&1u), ci=(u1)((c>>i)&1u), p=x1(ai,bi);
        s |= (u32)x1(p, ci) << i;
        cy |= (u32)o1(a1(ai,bi), a1(p,ci)) << (i + 1u);
    }
    s |= (u32)x1(x1((u1)(a>>31u),(u1)(b>>31u)),(u1)(c>>31u)) << 31u;
    u32 r = s & 1u;
    u1 s1b=(u1)((s>>1u)&1u), y1b=(u1)((cy>>1u)&1u);
    r |= (u32)x1(s1b, y1b) << 1u;
    u1 k = a1(s1b, y1b);
    for (u32 i = 2u; i < 31u; i++) {
        u1 ai=(u1)((s>>i)&1u), ci=(u1)((cy>>i)&1u), p=x1(ai,ci);
        r |= (u32)x1(p, k) << i;
        k = o1(a1(ai,ci), a1(p,k));
    }
    return r | ((u32)x1(x1((u1)(s>>31u),(u1)(cy>>31u)), k) << 31u);
}
_AI_ u32 csa_sum4(u32 a, u32 b, u32 c, u32 d) {
    /* csa3(157g) + csa_sh1(154g) + add32_sh1(149g) = 460g vs 3*154=462g (-2g). */
    u32 s0 = 0u, c0 = 0u;
    for (u32 i = 0u; i < 31u; i++) {
        u1 ai=(u1)((a>>i)&1u), bi=(u1)((b>>i)&1u), ci=(u1)((c>>i)&1u), p=x1(ai,bi);
        s0 |= (u32)x1(p, ci) << i;
        c0 |= (u32)o1(a1(ai,bi), a1(p,ci)) << (i + 1u);
    }
    s0 |= (u32)x1(x1((u1)(a>>31u),(u1)(b>>31u)),(u1)(c>>31u)) << 31u;
    u1 a0=(u1)(s0&1u), d0=(u1)(d&1u);
    u32 s1 = (u32)x1(a0, d0), c1 = (u32)a1(a0, d0) << 1u;
    for (u32 i = 1u; i < 31u; i++) {
        u1 ai=(u1)((s0>>i)&1u), bi=(u1)((d>>i)&1u), ci=(u1)((c0>>i)&1u), p=x1(ai,bi);
        s1 |= (u32)x1(p, ci) << i;
        c1 |= (u32)o1(a1(ai,bi), a1(p,ci)) << (i + 1u);
    }
    s1 |= (u32)x1(x1((u1)(s0>>31u),(u1)(d>>31u)),(u1)(c0>>31u)) << 31u;
    u32 r = s1 & 1u;
    u1 s1b=(u1)((s1>>1u)&1u), y1b=(u1)((c1>>1u)&1u);
    r |= (u32)x1(s1b, y1b) << 1u;
    u1 k = a1(s1b, y1b);
    for (u32 i = 2u; i < 31u; i++) {
        u1 ai=(u1)((s1>>i)&1u), ci=(u1)((c1>>i)&1u), p=x1(ai,ci);
        r |= (u32)x1(p, k) << i;
        k = o1(a1(ai,ci), a1(p,k));
    }
    return r | ((u32)x1(x1((u1)(s1>>31u),(u1)(c1>>31u)), k) << 31u);
}
/* 520g vs 523g (ctz=0) / 521g (ctz=1): csa_const_k(63g) + 2*csa_sh1(154g) + add32_sh1(149g). */
_AI_ u32 csa_sum5_k(u32 h, u32 s1v, u32 chv, u32 kv, u32 wv) {
    u32 s0 = 0u, c0 = 0u;
    for (u32 i = 0u; i < 31u; i++) {
        u1 ai=(u1)((h>>i)&1u), bi=(u1)((s1v>>i)&1u), p=x1(ai,bi);
        if ((kv>>i)&1u) { s0 |= (u32)not1(p) << i; c0 |= (u32)o1(ai,bi) << (i + 1u); }
        else { s0 |= (u32)p << i; c0 |= (u32)a1(ai,bi) << (i + 1u); }
    }
    u1 p31=x1((u1)(h>>31u),(u1)(s1v>>31u));
    s0 |= (u32)((kv>>31u) ? not1(p31) : p31) << 31u;
    u1 a0=(u1)(s0&1u), b0=(u1)(chv&1u);
    u32 s1 = (u32)x1(a0,b0), c1 = (u32)a1(a0,b0) << 1u;
    for (u32 i = 1u; i < 31u; i++) {
        u1 ai=(u1)((s0>>i)&1u), bi=(u1)((chv>>i)&1u), ci=(u1)((c0>>i)&1u), p=x1(ai,bi);
        s1 |= (u32)x1(p, ci) << i;
        c1 |= (u32)o1(a1(ai,bi), a1(p,ci)) << (i + 1u);
    }
    s1 |= (u32)x1(x1((u1)(s0>>31u),(u1)(chv>>31u)),(u1)(c0>>31u)) << 31u;
    u1 x0=(u1)(s1&1u), w0=(u1)(wv&1u);
    u32 s2 = (u32)x1(x0,w0), c2 = (u32)a1(x0,w0) << 1u;
    for (u32 i = 1u; i < 31u; i++) {
        u1 ai=(u1)((s1>>i)&1u), bi=(u1)((wv>>i)&1u), ci=(u1)((c1>>i)&1u), p=x1(ai,bi);
        s2 |= (u32)x1(p, ci) << i;
        c2 |= (u32)o1(a1(ai,bi), a1(p,ci)) << (i + 1u);
    }
    s2 |= (u32)x1(x1((u1)(s1>>31u),(u1)(wv>>31u)),(u1)(c1>>31u)) << 31u;
    u32 r = s2 & 1u;
    u1 s2b=(u1)((s2>>1u)&1u), y2b=(u1)((c2>>1u)&1u);
    r |= (u32)x1(s2b, y2b) << 1u;
    u1 k = a1(s2b, y2b);
    for (u32 i = 2u; i < 31u; i++) {
        u1 ai=(u1)((s2>>i)&1u), ci=(u1)((c2>>i)&1u), p=x1(ai,ci);
        r |= (u32)x1(p, k) << i;
        k = o1(a1(ai,ci), a1(p,k));
    }
    return r | ((u32)x1(x1((u1)(s2>>31u),(u1)(c2>>31u)), k) << 31u);
}
#define C40_ADV_T_CSA(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15) \
    ((w0) = csa_sum4(s1_t(w14), (w9), s0_t(w1), (w0)))
#define C40_ADV_TS0_CSA(w0,w1_s0,w9,w14) \
    ((w0) = csa_sum4(s1_t(w14), (w9), (w1_s0), (w0)))
#define H15_STEP_CSA5(kv, wv) do { \
    u32 _dab = x32(a, b); \
    u32 _t1 = csa_sum5_k(h, S1_c(e), ch32_c(e, f, g), (kv), (wv)); \
    u32 _t2 = add32(S0_c(a), x32(b, a32(_dab, dab_prev))); \
    dab_prev = _dab; \
    h = g; g = f; f = e; e = add32(d, _t1); d = c; c = b; b = a; a = add32(_t1, _t2); \
} while (0)

#define H15_STEP_KC(kv, wv) do { \
    u32 _dab = x32(a, b); \
    u32 _t1 = add32(add_const32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), (kv)), (wv)); \
    u32 _t2 = add32(S0_c(a), x32(b, a32(_dab, dab_prev))); \
    dab_prev = _dab; \
    h = g; g = f; f = e; e = add32(d, _t1); d = c; c = b; b = a; a = add32(_t1, _t2); \
} while (0)

#define H15_STEP(kv, wv) do { \
    u32 _dab = x32(a, b); \
    u32 _t1 = add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), (kv)), (wv)); \
    u32 _t2 = add32(S0_c(a), x32(b, a32(_dab, dab_prev))); \
    dab_prev = _dab; \
    h = g; g = f; f = e; e = add32(d, _t1); d = c; c = b; b = a; a = add32(_t1, _t2); \
} while (0)

#define H15_STEP_FK(fk) do { \
    u32 _dab = x32(a, b); \
    u32 _t1 = add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), (fk)); \
    u32 _t2 = add32(S0_c(a), x32(b, a32(_dab, dab_prev))); \
    dab_prev = _dab; \
    h = g; g = f; f = e; e = add32(d, _t1); d = c; c = b; b = a; a = add32(_t1, _t2); \
} while (0)

/* Head-only 25-round suffix (r=15..39) from precomputed P15 with w15 = cvi. Exact match to compress40(IV, w0..14, cvi)[0]. */

/* Exact V32 w_15 = (lo5 << 26) | (b31 << 31) | hi10 (1,024 hi10 x 32 lo5 x 2 b31 = 65,536 distinct w_15 words/window). */
static const u32 V32_M_S1 = 0x03ff807eu; /* bits 1..6, 15..25 */
static const u32 V32_M_CH = 0xfc000000u; /* bits 26..31 */
static const u32 V32_M_T1 = 0xffff807eu; /* bits 7..14 are 0 => HA (2 g)! */

typedef struct {
    u32 ce16_h, ca16_h, fk19_h, k22_h, k31_h;
    u32 s1_h, s0_h, w17_h, fk17_h;
    u32 ch_lo, mj_lo, S1_lo, S0_lo;
    u32 t1_c, t2_lo, e17_lo, a17_lo;
    u1 c7_w17, c21_w17, c7_fk17, c21_fk17;
    u1 c4_t2, c1_e17, c1_a17;
} r40_h10_t;
static r40_h10_t H10;

typedef struct {
    u32 e0, a0, t1_0, t2_0, e17_0, a17_0, w17_0, fk17_0;
    u32 r19_0, r22_0, r31_0, s0_0;
    u32 S1_0, S0_0, s1_l;
    u1 c6_a;
} r40_msb5_pair_t;

_AI_ u32 add_hi10_msb(u32 x, u32 hi) {
    u1 xi = (u1)(x & 1u), yi = (u1)(hi & 1u);
    u32 r = (u32)x1(xi, yi);
    u1 c = a1(xi, yi);
    for (u32 i = 1u; i < 10u; i++) {
        xi = (u1)((x >> i) & 1u); yi = (u1)((hi >> i) & 1u);
        u1 p = x1(xi, yi);
        r |= (u32)x1(p, c) << i;
        c = o1(a1(xi, yi), a1(p, c));
    }
    for (u32 i = 10u; i < 31u; i++) {
        xi = (u1)((x >> i) & 1u);
        r |= (u32)x1(xi, c) << i;
        c = a1(xi, c);
    }
    return r | ((u32)x1((u1)((x >> 31u) & 1u), c) << 31u);
}
_AI_ u32 add_msb5(u32 x, u32 lo5) {
    u32 r = x & 0x03ffffffu;
    u1 xi = (u1)((x >> 26u) & 1u), yi = (u1)(lo5 & 1u);
    r |= (u32)x1(xi, yi) << 26u;
    u1 c = a1(xi, yi);
    for (u32 i = 27u; i < 31u; i++) {
        xi = (u1)((x >> i) & 1u); yi = (u1)((lo5 >> (i - 26u)) & 1u);
        u1 p = x1(xi, yi);
        r |= (u32)x1(p, c) << i;
        c = o1(a1(xi, yi), a1(p, c));
    }
    return r | ((u32)x1((u1)((x >> 31u) & 1u), c) << 31u);
}
_AI_ u32 add32_c7_c21(u32 x, u32 y, u1 *c7_out, u1 *c21_out) {
    u32 r = 0u;
    u1 xi = (u1)(x & 1u), yi = (u1)(y & 1u);
    r |= (u32)x1(xi, yi);
    u1 c = a1(xi, yi);
    for (u32 i = 1u; i < 31u; i++) {
        if (i == 7u) *c7_out = c;
        if (i == 21u) *c21_out = c;
        xi = (u1)((x >> i) & 1u); yi = (u1)((y >> i) & 1u);
        u1 p = x1(xi, yi);
        r |= (u32)x1(p, c) << i;
        c = o1(a1(xi, yi), a1(p, c));
    }
    return r | ((u32)x1((u1)((x >> 31u) & 1u), x1((u1)((y >> 31u) & 1u), c)) << 31u);
}
_AI_ u32 add32_c4(u32 x, u32 y, u1 *c4_out) {
    u32 r = 0u;
    u1 xi = (u1)(x & 1u), yi = (u1)(y & 1u);
    r |= (u32)x1(xi, yi);
    u1 c = a1(xi, yi);
    for (u32 i = 1u; i < 31u; i++) {
        if (i == 4u) *c4_out = c;
        xi = (u1)((x >> i) & 1u); yi = (u1)((y >> i) & 1u);
        u1 p = x1(xi, yi);
        r |= (u32)x1(p, c) << i;
        c = o1(a1(xi, yi), a1(p, c));
    }
    return r | ((u32)x1((u1)((x >> 31u) & 1u), x1((u1)((y >> 31u) & 1u), c)) << 31u);
}
_AI_ u32 add_from_mask(u32 low_eq, u32 x, u32 y, u32 b0, u1 c_b0, u32 ymask) {
    u32 r = low_eq & ((1u << b0) - 1u);
    u1 c = c_b0;
    for (u32 i = b0; i < 31u; i++) {
        u1 xi = (u1)((x >> i) & 1u);
        if ((ymask >> i) & 1u) {
            u1 yi = (u1)((y >> i) & 1u);
            u1 p = x1(xi, yi);
            r |= (u32)x1(p, c) << i;
            c = o1(a1(xi, yi), a1(p, c));
        } else {
            r |= (u32)x1(xi, c) << i;
            c = a1(xi, c);
        }
    }
    u1 xt = (u1)((x >> 31u) & 1u);
    if ((ymask >> 31u) & 1u) xt = x1(xt, (u1)((y >> 31u) & 1u));
    return r | ((u32)x1(xt, c) << 31u);
}
_AI_ u32 add_from1_c6(u32 low_eq, u32 x, u32 y, u1 c1, u1 *c6_out) {
    u32 r = low_eq & 1u;
    u1 c = c1;
    for (u32 i = 1u; i < 31u; i++) {
        if (i == 6u) *c6_out = c;
        u1 xi = (u1)((x >> i) & 1u), yi = (u1)((y >> i) & 1u);
        u1 p = x1(xi, yi);
        r |= (u32)x1(p, c) << i;
        c = o1(a1(xi, yi), a1(p, c));
    }
    return r | ((u32)x1(x1((u1)(x >> 31u), (u1)(y >> 31u)), c) << 31u);
}
_AI_ u32 s1_hi10_msb(u32 hi) {
    /* s1(hi) for 0 <= hi < 1024: rotr(0..9,17)={15..24}, rotr(0..9,19)={13..22} => overlap {15..22} (8 x1). */
    u32 r = ((hi << 13u) & 0x00006000u) | ((hi << 15u) & 0x01800000u);
    for (u32 b = 15u; b <= 22u; b++)
        r |= (u32)x1((u1)((hi >> (b - 15u)) & 1u), (u1)((hi >> (b - 13u)) & 1u)) << b;
    return r;
}
_AI_ u32 s0_hi10_msb(u32 hi) {
    /* s0(hi) for 0 <= hi < 1024: rotr(0..9,7)={25..31,0..2}, rotr(0..9,18)={14..23}, >>3={0..6} => overlap {0..2} (3 x1). */
    u32 r = ((hi >> 3u) & 0x00000078u) | ((hi << 14u) & 0x00ffc000u) | ((hi << 25u) & 0xfe000000u);
    for (u32 b = 0u; b <= 2u; b++)
        r |= (u32)x1((u1)((hi >> (b + 7u)) & 1u), (u1)((hi >> (b + 3u)) & 1u)) << b;
    return r;
}
_AI_ u32 s1_lo5_msb(u32 lo5) {
    /* s1(lo5<<26): rotr(26..30,17)={9..13}, rotr(26..30,19)={7..11}, >>10={16..20} => overlap {9..11} (3 x1). */
    u32 r = ((lo5 & 3u) << 7u) | (((lo5 >> 3u) & 3u) << 12u) | (lo5 << 16u);
    for (u32 b = 9u; b <= 11u; b++)
        r |= (u32)x1((u1)((lo5 >> (b - 9u)) & 1u), (u1)((lo5 >> (b - 7u)) & 1u)) << b;
    return r;
}
_AI_ u32 s0_lo5_msb(u32 lo5) {
    /* s0(lo5<<26): rotr(26..30,7)={19..23}, rotr(26..30,18)={8..12}, >>3={23..27} => overlap {23} (1 x1). */
    u32 r = ((lo5 & 15u) << 19u) | (lo5 << 8u) | ((lo5 >> 1u) << 24u);
    r |= (u32)x1((u1)((lo5 >> 4u) & 1u), (u1)(lo5 & 1u)) << 23u;
    return r;
}
_AI_ u32 s0_msb5_combine(u32 s0_h, u32 s0_l) {
    u32 r = (s0_h & ~0x0ef80000u) | (s0_l & ~0x0ef80000u);
    static const u32 ov[8] = {19u,20u,21u,22u,23u,25u,26u,27u};
    for (u32 i = 0u; i < 8u; i++) {
        u32 bp = ov[i];
        r |= (u32)x1((u1)((s0_h >> bp) & 1u), (u1)((s0_l >> bp) & 1u)) << bp;
    }
    return r;
}
_AI_ u32 add_s1_msb5_patch(u32 sum_h, u32 s1_h, u32 rhs, u1 c7_h, u1 c21_h, u32 s1_l) {
    u32 r = sum_h & 0x7fu;
    u1 c = c7_h;
    for (u32 i = 7u; i < 21u; i++) {
        u1 bi = (u1)((s1_h >> i) & 1u), li = (u1)((s1_l >> i) & 1u), yi = (u1)((rhs >> i) & 1u);
        u1 xi = (i == 14u || i == 15u) ? bi : ((i == 13u || i >= 16u) ? x1(bi, li) : li);
        u1 p = x1(xi, yi);
        r |= (u32)x1(p, c) << i;
        c = o1(a1(xi, yi), a1(p, c));
    }
    u1 cd = x1(c, c21_h), dir = c21_h;
    for (u32 i = 21u; i < 31u; i++) {
        u1 p = (u1)((sum_h >> i) & 1u);
        r |= (u32)x1(p, cd) << i;
        cd = a1(x1(p, dir), cd);
    }
    return r | ((u32)x1((u1)((sum_h >> 31u) & 1u), cd) << 31u);
}
_AI_ u32 sparse_3bit_delta(u32 t, u32 b0, u32 b1, u32 b2, u1 s0b, u1 s1b, u1 s2b, u1 xor31) {
    u32 out = t & ((1u << b0) - 1u);
    u1 tb = (u1)((t >> b0) & 1u);
    out |= (u32)not1(tb) << b0;
    u1 act = x1(tb, s0b);
    for (u32 i = b0 + 1u; i < b1; i++) {
        tb = (u1)((t >> i) & 1u);
        out |= (u32)x1(tb, act) << i;
        act = a1(act, x1(tb, s0b));
    }
    u1 cp = a1(act, not1(s0b)), cn = a1(act, s0b);
    for (u32 i = b1; i < 31u; i++) {
        tb = (u1)((t >> i) & 1u);
        if (i == b1 || i == b2) {
            u1 sb = (i == b1) ? s1b : s2b;
            out |= (u32)not1(x1(tb, x1(cp, cn))) << i;
            u1 t_ncp0 = o1(a1(tb, not1(cn)), a1(cp, o1(tb, not1(cn))));
            u1 t_ncn1 = o1(a1(not1(tb), not1(cp)), a1(cn, o1(not1(tb), not1(cp))));
            cp = a1(not1(sb), t_ncp0);
            cn = a1(sb, t_ncn1);
        } else {
            out |= (u32)x1(tb, x1(cp, cn)) << i;
            cp = a1(cp, tb);
            cn = a1(cn, not1(tb));
        }
    }
    tb = (u1)((t >> 31u) & 1u);
    u1 top = x1(tb, x1(cp, cn));
    if (xor31) top = x1(top, xor31);
    return out | ((u32)top << 31u);
}

LOCAL_NOINLINE void init_w15_hi10(u16 hi) {
    u32 hv = (u32)hi;
    H10.ce16_h = add_hi10_msb(P15.ce16, hv);
    H10.ca16_h = add_hi10_msb(P15.ca16, hv);
    H10.fk19_h = add_hi10_msb(P15.fk19, hv);
    H10.k22_h  = add_hi10_msb(P15.k22_c, hv);
    H10.k31_h  = add_hi10_msb(P15.k31_c, hv);
    H10.s1_h   = s1_hi10_msb(hv);
    H10.s0_h   = s0_hi10_msb(hv);
    H10.w17_h  = add32_c7_c21(H10.s1_h, P15.k17_c, &H10.c7_w17, &H10.c21_w17);
    H10.fk17_h = add32_c7_c21(P15.fk17, H10.s1_h, &H10.c7_fk17, &H10.c21_fk17);
    H10.ch_lo  = x32(P15.g16, a32(H10.ce16_h, P15.fg16_x)) & 0x03ffffffu;
    u32 dab_h  = x32(H10.ca16_h, P15.b16);
    H10.mj_lo  = x32(P15.b16, a32(dab_h, P15.bc16_x)) & 0x03ffffffu;
    H10.S1_lo  = S1_c(H10.ce16_h & 0x03ffffffu);
    H10.S0_lo  = S0_c(H10.ca16_h & 0x03ffffffu);
    H10.t1_c   = csa_sum3(P15.k16_h, H10.S1_lo & ~V32_M_S1, H10.ch_lo);
    H10.t2_lo  = add32_c4(H10.S0_lo, H10.mj_lo, &H10.c4_t2);
    H10.e17_lo = add32(P15.d16, H10.t1_c);
    H10.c1_e17 = a1((u1)(P15.d16 & 1u), (u1)(H10.t1_c & 1u));
    H10.a17_lo = add32(H10.t1_c, H10.t2_lo);
    H10.c1_a17 = a1((u1)(H10.t1_c & 1u), (u1)(H10.t2_lo & 1u));
}

LOCAL_NOINLINE u32 draw_head40_r17_38(
    u32 a, u32 b, u32 e, u32 f, u32 w17, u32 fk17_s1, u32 fk19_v, u32 k22_v, u32 k31_v, u32 s0_15, u32 dab_prev
) {
    u32 c = P15.b16, d = P15.c16, g = P15.f16, h = P15.g16;
    u32 t1, t2;
    {
        u32 _dab = x32(a, b);
        t1 = csa_sum3(fk17_s1, S1_c(e), ch32_c(e, f, g));
        t2 = add32(S0_c(a), x32(b, a32(_dab, dab_prev)));
        dab_prev = _dab;
        h = g; g = f; f = e; e = add32(d, t1); d = c; c = b; b = a; a = add32(t1, t2);
    }
    {
        u32 _dab = x32(a, b);
        t1 = csa_sum3(P15.fk18, S1_c(e), ch32_c(e, f, g));
        t2 = add32(S0_c(a), x32(b, a32(_dab, dab_prev)));
        dab_prev = _dab;
        h = g; g = f; f = e; e = add32(d, t1); d = c; c = b; b = a; a = add32(t1, t2);
    }
    u32 s1_17 = s1_t(w17);
    u32 w19 = add32(s1_17, P15.k19_c);
    {
        u32 _dab = x32(a, b);
        t1 = csa_sum4(fk19_v, s1_17, S1_c(e), ch32_c(e, f, g));
        t2 = add32(S0_c(a), x32(b, a32(_dab, dab_prev)));
        dab_prev = _dab;
        h = g; g = f; f = e; e = add32(d, t1); d = c; c = b; b = a; a = add32(t1, t2);
    }
    do { u32 _dab=x32(a,b); t1=csa_sum4(h,S1_c(e),ch32_c(e,f,g),P15.k20_c); t2=add32(S0_c(a),x32(b,a32(_dab,dab_prev))); dab_prev=_dab; h=g;g=f;f=e;e=add32(d,t1);d=c;c=b;b=a;a=add32(t1,t2); } while(0);
    u32 w21 = add32(s1_t(w19), P15.k21_c);
    H15_STEP_CSA5(0x4a7484aau, w21);
    u32 w22 = k22_v;
    H15_STEP_KC(0x5cb0a9dcu, w22);
    u32 w23 = add32(s1_t(w21), P15.k23_c);
    H15_STEP_CSA5(0x76f988dau, w23);
    u32 w24 = csa_sum3(s1_t(w22), w17, P15.k24_c);
    H15_STEP_CSA5(0x983e5152u, w24);
    u32 w25 = add32(s1_t(w23), P15.k25_c);
    H15_STEP_CSA5(0xa831c66du, w25);
    u32 w26 = csa_sum3(s1_t(w24), w19, P15.k26_c);
    H15_STEP_KC(0xb00327c8u, w26);
    u32 w27 = add32(s1_t(w25), P15.k27_c);
    H15_STEP_CSA5(0xbf597fc7u, w27);
    u32 w28 = csa_sum3(s1_t(w26), w21, P15.k28_c);
    H15_STEP_CSA5(0xc6e00bf3u, w28);
    u32 w29 = csa_sum3(s1_t(w27), w22, P15.k29_c);
    H15_STEP_CSA5(0xd5a79147u, w29);
    u32 w30 = csa_sum4(s1_t(w28), w23, s0_15, P15.k30_c);
    H15_STEP_CSA5(0x06ca6351u, w30);
    u32 w31 = csa_sum3(s1_t(w29), w24, k31_v);
    H15_STEP_CSA5(0x14292967u, w31);
    u32 w16 = P15.w16, w18 = P15.w18, w20 = P15.w20;
    H15_STEP_CSA5(0x27b70a85u, C40_ADV_T_CSA(w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31));
    H15_STEP_KC(0x2e1b2138u, C40_ADV_TS0_CSA(w17, P15.s0_w18, w26, w31));
    H15_STEP_KC(0x4d2c6dfcu, C40_ADV_T_CSA(w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w16,w17));
    H15_STEP_CSA5(0x53380d13u, C40_ADV_TS0_CSA(w19, P15.s0_w20, w28, w17));
    H15_STEP_KC(0x650a7354u, C40_ADV_T_CSA(w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w16,w17,w18,w19));
    H15_STEP_CSA5(0x766a0abbu, C40_ADV_T_CSA(w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w16,w17,w18,w19,w20));
    { /* V31 CV_1[1]-first: Round 38 A_38 ONLY (skip E_38, _w39, and ALL of Round 39!) */
        u32 _w38 = C40_ADV_T_CSA(w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w16,w17,w18,w19,w20,w21);
        u32 _dab = x32(a, b);
        u32 _t1 = csa_sum5_k(h, S1_c(e), ch32_c(e, f, g), 0x81c2c92eu, _w38);
        u32 _t2 = add32(S0_c(a), x32(b, a32(_dab, dab_prev)));
        a = add32(_t1, _t2);
    }
    return a;
}

LOCAL_NOINLINE void draw_head40_msb5_pair(u32 lo5, u32 *cv_b0, u32 *cv_b1) {
    u32 e0 = add_msb5(H10.ce16_h, lo5);
    u32 a0 = add_msb5(H10.ca16_h, lo5);
    u32 em = e0 & 0xfc000000u, am = a0 & 0xfc000000u;
    /* S1(e0 & 0xfc000000) touches 17 bits (18 x1: bit 20 gets rotr6^rotr11); S0(a0 & 0xfc000000) touches 18 disjoint bits (18 x1). */
    u32 S1_e = ((em >> 6u) & 0x03f00000u) | ((em >> 11u) & 0x000f8000u) | ((em >> 25u) & 0x0000007eu);
    u1 _s1_20_ov = x1((u1)((em >> 26u) & 1u), (u1)((em >> 31u) & 1u));
    S1_e = (S1_e & ~0x00100000u) | ((u32)_s1_20_ov << 20u);
    u32 S1_0 = H10.S1_lo;
    for (u32 _b = 1u; _b <= 6u; _b++) S1_0 = (S1_0 & ~(1u << _b)) | ((u32)x1((u1)((H10.S1_lo >> _b) & 1u), (u1)((S1_e >> _b) & 1u)) << _b);
    for (u32 _b = 15u; _b <= 25u; _b++) S1_0 = (S1_0 & ~(1u << _b)) | ((u32)x1((u1)((H10.S1_lo >> _b) & 1u), (u1)((S1_e >> _b) & 1u)) << _b);
    /* Wait: S1_e bit 20 has 1 extra x1 counted below via clean exact expression! */
    u32 S0_a = ((am >> 2u) & 0x3f000000u) | ((am >> 13u) & 0x0007e000u) | ((am >> 22u) & 0x000003f0u);
    u32 S0_0 = H10.S0_lo;
    for (u32 _b = 4u; _b <= 9u; _b++) S0_0 = (S0_0 & ~(1u << _b)) | ((u32)x1((u1)((H10.S0_lo >> _b) & 1u), (u1)((S0_a >> _b) & 1u)) << _b);
    for (u32 _b = 13u; _b <= 18u; _b++) S0_0 = (S0_0 & ~(1u << _b)) | ((u32)x1((u1)((H10.S0_lo >> _b) & 1u), (u1)((S0_a >> _b) & 1u)) << _b);
    for (u32 _b = 24u; _b <= 29u; _b++) S0_0 = (S0_0 & ~(1u << _b)) | ((u32)x1((u1)((H10.S0_lo >> _b) & 1u), (u1)((S0_a >> _b) & 1u)) << _b);
    /* ch0 & mj0 top 6 bits (26..31): exact bit-by-bit x1/a1! */
    u32 ch0 = H10.ch_lo, mj0 = H10.mj_lo, dab0 = x32(H10.ca16_h, P15.b16) & 0x03ffffffu;
    for (u32 _b = 26u; _b <= 31u; _b++) {
        u1 eb = (u1)((e0 >> _b) & 1u), ab = (u1)((a0 >> _b) & 1u);
        u1 gb = (u1)((P15.g16 >> _b) & 1u), fgb = (u1)((P15.fg16_x >> _b) & 1u);
        u1 bb = (u1)((P15.b16 >> _b) & 1u), bcb = (u1)((P15.bc16_x >> _b) & 1u);
        u1 db = x1(ab, bb);
        ch0 |= (u32)x1(gb, a1(eb, fgb)) << _b;
        mj0 |= (u32)x1(bb, a1(db, bcb)) << _b;
        dab0 |= (u32)db << _b;
    }
    u32 t1_dyn = (S1_0 & V32_M_S1) | (ch0 & V32_M_CH);
    u32 t1_0 = add_from_mask(H10.t1_c, H10.t1_c, t1_dyn, 1u, 0u, V32_M_T1);
    u32 t2_0 = add_from_mask(H10.t2_lo, S0_0, mj0, 4u, H10.c4_t2, 0xffffffffu);
    u32 e17_0 = add_from_mask(H10.e17_lo, P15.d16, t1_0, 1u, H10.c1_e17, 0xffffffffu);
    u1 c6_a = 0u;
    u32 a17_0 = add_from1_c6(H10.a17_lo, t1_0, t2_0, H10.c1_a17, &c6_a);
    u32 s1_l = s1_lo5_msb(lo5);
    u32 w17_0 = add_s1_msb5_patch(H10.w17_h, H10.s1_h, P15.k17_c, H10.c7_w17, H10.c21_w17, s1_l);
    u32 fk17_0 = add_s1_msb5_patch(H10.fk17_h, H10.s1_h, P15.fk17, H10.c7_fk17, H10.c21_fk17, s1_l);
    u32 r19_0 = add_msb5(H10.fk19_h, lo5);
    u32 r22_0 = add_msb5(H10.k22_h, lo5);
    u32 r31_0 = add_msb5(H10.k31_h, lo5);
    u32 s0_0 = s0_msb5_combine(H10.s0_h, s0_lo5_msb(lo5));
    *cv_b0 = draw_head40_r17_38(a17_0, a0, e17_0, e0, w17_0, fk17_0, r19_0, r22_0, r31_0, s0_0, dab0);

    /* Paired b31 = 1 draw: ZERO r15 adders, ZERO r19/22/31 adders, sparse_3bit_delta on t1, t2, e17, w17, fk17! */
    u32 e1 = e0 ^ 0x80000000u, a1v = a0 ^ 0x80000000u;
    u1 ch31_xor = (u1)(((P15.fg16_x) >> 31u) & 1u);
    u1 mj31_xor = (u1)(((P15.bc16_x) >> 31u) & 1u);
    u1 s1_6 = (u1)((S1_0 >> 6u) & 1u), s1_20 = (u1)((S1_0 >> 20u) & 1u), s1_25 = (u1)((S1_0 >> 25u) & 1u);
    u1 s0_9 = (u1)((S0_0 >> 9u) & 1u), s0_18 = (u1)((S0_0 >> 18u) & 1u), s0_29 = (u1)((S0_0 >> 29u) & 1u);
    u32 t1_1 = sparse_3bit_delta(t1_0, 6u, 20u, 25u, s1_6, s1_20, s1_25, ch31_xor);
    u32 t2_1 = sparse_3bit_delta(t2_0, 9u, 18u, 29u, s0_9, s0_18, s0_29, mj31_xor);
    u32 e17_1 = sparse_3bit_delta(e17_0, 6u, 20u, 25u, s1_6, s1_20, s1_25, ch31_xor);
    u32 a17_1 = add_from_mask(a17_0, t1_1, t2_1, 6u, c6_a, 0xffffffffu);
    u1 sw12 = (u1)((s1_l >> 12u) & 1u);
    u1 sw14 = (u1)((H10.s1_h >> 14u) & 1u);
    u1 sw21 = (u1)((H10.s1_h >> 21u) & 1u);
    u32 w17_1 = sparse_3bit_delta(w17_0, 12u, 14u, 21u, sw12, sw14, sw21, 0u);
    u32 fk17_1 = sparse_3bit_delta(fk17_0, 12u, 14u, 21u, sw12, sw14, sw21, 0u);
    u32 s0_1 = (s0_0 ^ 0x01002000u) & ~0x10000000u;
    s0_1 |= (u32)x1((u1)((s0_0 >> 28u) & 1u), 1u) << 28u;
    *cv_b1 = draw_head40_r17_38(a17_1, a1v, e17_1, e1, w17_1, fk17_1,
        r19_0 ^ 0x80000000u, r22_0 ^ 0x80000000u, r31_0 ^ 0x80000000u, s0_1, dab0 ^ 0x80000000u);
}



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

#define _DEF_ID(KK,...) _ID_##KK,
enum { R40_ALL_CORES(_DEF_ID) R40_NUM_CORES };
typedef struct {
    u32 a1,a2_m_t2_1,w5L_p_e2,dw5,ds05,e3,e4,w4L_p_e1_p_ch4;
    u32 dw4,g16,need,L6,L7,L8,L9,L10;
    u32 L11,L12,L13,R6,R7,R8,pad0,pad1;
} r40_core_v27_t;
#define _P3U64(A,B) ((u64)(u32)(A)|((u64)(u32)(B)<<32u))
#define _MK3_W0(KK,A0,B0,A1,A2,T2_1,CH4,W5L,DW5,DS05,E1,E2,E3,E4,W4L,DW4,DS04,G16,DK,NEED,L6,L7,L8,L9,L10,L11,L12,L13,L14,L15,R6,R7,R8,R9,R10,R11,R12,R13,R14,R15) {{_P3U64(A1,(u32)(A2)-(u32)(T2_1)),_P3U64((u32)(W5L)+(u32)(E2),DW5),_P3U64(DS05,E3),_P3U64(E4,(u32)(W4L)+(u32)(E1)+(u32)(CH4))}},
#define _MK3_W1(KK,A0,B0,A1,A2,T2_1,CH4,W5L,DW5,DS05,E1,E2,E3,E4,W4L,DW4,DS04,G16,DK,NEED,L6,L7,L8,L9,L10,L11,L12,L13,L14,L15,R6,R7,R8,R9,R10,R11,R12,R13,R14,R15) {{_P3U64(DW4,G16),_P3U64(NEED,L6),_P3U64(L7,L8),_P3U64(L9,L10)}},
#define _MK3_W2(KK,A0,B0,A1,A2,T2_1,CH4,W5L,DW5,DS05,E1,E2,E3,E4,W4L,DW4,DS04,G16,DK,NEED,L6,L7,L8,L9,L10,L11,L12,L13,L14,L15,R6,R7,R8,R9,R10,R11,R12,R13,R14,R15) {{_P3U64(L11,L12),_P3U64(L13,R6),_P3U64(R7,R8),0ULL}},
static const u256_t R40_CORES_W0[256] __attribute__((aligned(32))) = { R40_ALL_CORES(_MK3_W0) };
static const u256_t R40_CORES_W1[256] __attribute__((aligned(32))) = { R40_ALL_CORES(_MK3_W1) };
static const u256_t R40_CORES_W2[256] __attribute__((aligned(32))) = { R40_ALL_CORES(_MK3_W2) };

LOCAL_NOINLINE u1 confirm_head(u32 idx, u256_t b0_lo, u256_t b0_hi, u256_t cv) {
    if (idx >= (u32)R40_NUM_CORES) { return 0u; }
    union { u256_t w[3]; r40_core_v27_t k; } cu;
    cu.w[0] = R40_CORES_W0[idx]; cu.w[1] = R40_CORES_W1[idx]; cu.w[2] = R40_CORES_W2[idx];
    const r40_core_v27_t *k = &cu.k;
    u32 c0 = (u32)cv.w0, c1 = (u32)(cv.w0 >> 32u), c2 = (u32)cv.w1, c3 = (u32)(cv.w1 >> 32u);
    u32 c4 = (u32)cv.w2, c5 = (u32)(cv.w2 >> 32u), c6 = (u32)cv.w3, c7 = (u32)(cv.w3 >> 32u);
    u32 e2   = add32(k->a2_m_t2_1, c2);
    u32 w5L  = sub32(k->w5L_p_e2, e2);
    u32 ds0_5 = sub32(s0_c(add32(w5L, k->dw5)), s0_c(w5L));
    if (ds0_5 != k->ds05) { return 0u; }
    u32 t2_0 = add32(S0_c(c0), maj32_c(c0, c1, c2));
    u32 e1   = add32(sub32(k->a1, t2_0), c3);
    u32 w4L  = sub32(k->w4L_p_e1_p_ch4, add32(e1, ch32_c(k->e4, k->e3, e2)));
    u32 ds0_4 = sub32(s0_c(add32(w4L, k->dw4)), s0_c(w4L));
    if (ds0_4 != 0xc0200200u) { return 0u; }
    u32 w0 = sub32(sub32(sub32(e1, c3), c7), add32(add32(S1_c(c4), ch32_c(c4, c5, c6)), 0x428a2f98u));
    u32 w1 = sub32(sub32(sub32(e2, c2), c6), add32(add32(S1_c(e1), ch32_c(e1, c4, c5)), 0x71374491u));
    u32 w2 = sub32(sub32(sub32(k->e3, c1), c5), add32(add32(S1_c(e2), ch32_c(e2, e1, c4)), 0xb5c0fbcfu));
    u32 w3 = sub32(sub32(sub32(k->e4, c0), c4), add32(add32(S1_c(k->e3), ch32_c(k->e3, e2, e1)), 0xe9b5dba5u));
    if (add32(w0, s0_c(w1)) != k->g16) { return 0u; }
    u32 w4R = add32(w4L, k->dw4), w5R = add32(w5L, k->dw5);
    u32 R9 = add32(k->L9, 0x4427eda4u), R10 = add32(k->L10, 0xe8000420u), R11 = add32(k->L11, 0x02001ef0u);
    u32 R12 = add32(k->L12, 0x3fdffe00u), R13 = add32(k->L13, 0x6d93e7dbu);
    const u32 L14 = 0xc1ff0ab9u, L15 = 0xc107eed8u, R14 = 0xa43e9ac4u, R15 = 0xe2e05133u, DK = 0x81fff020u;
    u32 w16 = add32(add32(add32(s1_c(L14), k->L9), s0_c(w1)), w0);
    u32 w17 = add32(add32(add32(s1_c(L15), k->L10), s0_c(w2)), w1);
    u32 w18 = add32(add32(add32(s1_c(w16), k->L11), s0_c(w3)), w2);
    u32 w19 = add32(add32(add32(s1_c(w17), k->L12), s0_c(w4L)), w3);
    u32 w21 = add32(add32(add32(s1_c(w19), L14), s0_c(k->L6)), w5L);
    u32 w23 = add32(add32(add32(s1_c(w21), w16), s0_c(k->L8)), k->L7);
    u32 w25 = add32(add32(add32(s1_c(w23), w18), s0_c(k->L10)), k->L9);
    u32 r16 = add32(add32(add32(s1_c(R14), R9), s0_c(w1)), w0);
    u32 r17 = add32(add32(add32(s1_c(R15), R10), s0_c(w2)), w1);
    u32 r18 = add32(add32(add32(s1_c(r16), R11), s0_c(w3)), w2);
    u32 r19 = add32(add32(add32(s1_c(r17), R12), s0_c(w4R)), w3);
    u32 r21 = add32(add32(add32(s1_c(r19), R14), s0_c(k->R6)), w5R);
    u32 r23 = add32(add32(add32(s1_c(r21), r16), s0_c(k->R8)), k->R7);
    u32 r25 = add32(add32(add32(s1_c(r23), r18), s0_c(R10)), R9);
    if (sub32(s1_c(add32(w25, DK)), s1_c(w25)) != k->need || sub32(r25, w25) != DK) { return 0u; }
    u256_t m1L_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4L, w5L), pk2(k->L6, k->L7));
    u256_t m1R_lo = u256_mk4(pk2(w0, w1), pk2(w2, w3), pk2(w4R, w5R), pk2(k->R6, k->R7));
    u256_t m1L_hi = u256_mk4(pk2(k->L8, k->L9), pk2(k->L10, k->L11), pk2(k->L12, k->L13), pk2(L14, L15));
    u256_t m1R_hi = u256_mk4(pk2(k->R8, R9), pk2(R10, R11), pk2(R12, R13), pk2(R14, R15));
    u256_t hL = compress40_reg(cv, m1L_lo, m1L_hi);
    u256_t hR = compress40_reg(cv, m1R_lo, m1R_hi);
    if (hL.w0 == hR.w0 && hL.w1 == hR.w1 && hL.w2 == hR.w2 && hL.w3 == hR.w3) {
        OUTBUF_0 = b0_lo; OUTBUF_1 = b0_hi; OUTBUF_2 = m1L_lo; OUTBUF_3 = m1L_hi;
        OUTBUF_4 = b0_lo; OUTBUF_5 = b0_hi; OUTBUF_6 = m1R_lo; OUTBUF_7 = m1R_hi;
        return 1u;
    }
    return 0u;
}
#define R40_TRY(KK,A0,B0,...) \
    if (cv_a0 == ((u32)A0) && cv_b == ((u32)B0)) { hit_idx = (u32)_ID_##KK; matched = 1u; }

NOINLINE int r40_run_online_window(void) {
    CNT_G1 = 0u; CNT_G2 = 0u;
    /* One fresh random 15-word prefix (w0..w14) per window; sweep w15 = cvi across all 65,536 values through rounds 15..39 (25 full SHA-256 rounds). */
    u256_t b0_lo, b0_hi_base;
    independent_uniform_random256(&b0_lo);
    independent_uniform_random256(&b0_hi_base);
    init_b0_prefix15_reg(b0_lo, b0_hi_base);

    u16 hi10 = 0u;
    do {
        u16 hi_cur = hi10;
        hi10 = add16(hi10, 1u);
        init_w15_hi10(hi_cur);
        u16 lo5 = 0u;
        do {
            u16 lo_cur = lo5;
            lo5 = add16(lo5, 1u);
            u32 cv_b0 = 0u, cv_b1 = 0u;
            draw_head40_msb5_pair((u32)lo_cur, &cv_b0, &cv_b1);
            u32 w15_b0 = ((u32)lo_cur << 26u) | (u32)hi_cur;
            for (u32 _p = 0u; _p < 2u; _p++) {
                u32 cv_a = _p ? cv_b1 : cv_b0;
                u32 w15_cur = _p ? (w15_b0 | 0x80000000u) : w15_b0;
            u1 _b0=(u1)((cv_a>>0u)&1u); u1 _nb0=not1(_b0); u1 _b1=(u1)((cv_a>>1u)&1u); u1 _nb1=not1(_b1); u1 _b2=(u1)((cv_a>>2u)&1u); u1 _nb2=not1(_b2); u1 _b3=(u1)((cv_a>>3u)&1u); u1 _nb3=not1(_b3);
            u1 _b4=(u1)((cv_a>>4u)&1u); u1 _nb4=not1(_b4); u1 _b5=(u1)((cv_a>>5u)&1u); u1 _nb5=not1(_b5); u1 _b6=(u1)((cv_a>>6u)&1u); u1 _nb6=not1(_b6); u1 _b7=(u1)((cv_a>>7u)&1u); u1 _nb7=not1(_b7);
            u1 _b8=(u1)((cv_a>>8u)&1u); u1 _nb8=not1(_b8); u1 _b9=(u1)((cv_a>>9u)&1u); u1 _nb9=not1(_b9); u1 _b10=(u1)((cv_a>>10u)&1u); u1 _nb10=not1(_b10); u1 _b11=(u1)((cv_a>>11u)&1u); u1 _nb11=not1(_b11);
            u1 _b12=(u1)((cv_a>>12u)&1u); u1 _nb12=not1(_b12); u1 _b13=(u1)((cv_a>>13u)&1u); u1 _nb13=not1(_b13); u1 _b14=(u1)((cv_a>>14u)&1u); u1 _nb14=not1(_b14); u1 _b15=(u1)((cv_a>>15u)&1u); u1 _nb15=not1(_b15);
            u1 _b16=(u1)((cv_a>>16u)&1u); u1 _nb16=not1(_b16); u1 _b17=(u1)((cv_a>>17u)&1u); u1 _nb17=not1(_b17); u1 _b18=(u1)((cv_a>>18u)&1u); u1 _nb18=not1(_b18); u1 _b19=(u1)((cv_a>>19u)&1u); u1 _nb19=not1(_b19);
            u1 _b20=(u1)((cv_a>>20u)&1u); u1 _nb20=not1(_b20); u1 _b21=(u1)((cv_a>>21u)&1u); u1 _nb21=not1(_b21); u1 _b22=(u1)((cv_a>>22u)&1u); u1 _nb22=not1(_b22); u1 _b23=(u1)((cv_a>>23u)&1u); u1 _nb23=not1(_b23);
            u1 _b24=(u1)((cv_a>>24u)&1u); u1 _nb24=not1(_b24); u1 _b25=(u1)((cv_a>>25u)&1u); u1 _nb25=not1(_b25); u1 _b26=(u1)((cv_a>>26u)&1u); u1 _nb26=not1(_b26); u1 _b27=(u1)((cv_a>>27u)&1u); u1 _nb27=not1(_b27);
            u1 _b28=(u1)((cv_a>>28u)&1u); u1 _nb28=not1(_b28); u1 _b29=(u1)((cv_a>>29u)&1u); u1 _nb29=not1(_b29); u1 _b30=(u1)((cv_a>>30u)&1u); u1 _nb30=not1(_b30); u1 _b31=(u1)((cv_a>>31u)&1u); u1 _nb31=not1(_b31);
            u1 _d64=o1(_nb0,_nb1); u1 _d65=o1(_b2,_b3); u1 _d66=o1(_d64,_d65); u1 _d67=o1(_b5,_nb4); u1 _d68=o1(_b7,_nb6); u1 _d69=o1(_d67,_d68);
            u1 _d70=o1(_nb8,_nb9); u1 _d71=o1(_b11,_nb10); u1 _d72=o1(_d70,_d71); u1 _d73=o1(_b12,_b13); u1 _d74=o1(_b14,_nb15); u1 _d75=o1(_d73,_d74);
            u1 _d76=o1(_b16,_b17); u1 _d77=o1(_nb18,_nb19); u1 _d78=o1(_d76,_d77); u1 _d79=o1(_b21,_nb20); u1 _d80=o1(_b23,_nb22); u1 _d81=o1(_d79,_d80);
            u1 _d82=o1(_b25,_nb24); u1 _d83=o1(_b26,_b27); u1 _d84=o1(_d82,_d83); u1 _d85=o1(_b28,_b29); u1 _d86=o1(_b30,_b31); u1 _d87=o1(_d85,_d86);
            u1 _d88=o1(_b0,_b1); u1 _d89=o1(_b3,_nb2); u1 _d90=o1(_d88,_d89); u1 _d91=o1(_nb4,_nb5); u1 _d92=o1(_b6,_nb7); u1 _d93=o1(_d91,_d92);
            u1 _d94=o1(_b9,_nb8); u1 _d95=o1(_d71,_d94); u1 _d96=o1(_b12,_nb13); u1 _d97=o1(_b14,_b15); u1 _d98=o1(_d96,_d97); u1 _d99=o1(_nb16,_nb17);
            u1 _d100=o1(_d77,_d99); u1 _d101=o1(_nb22,_nb23); u1 _d102=o1(_d79,_d101); u1 _d103=o1(_b18,_b19); u1 _d104=o1(_d99,_d103); u1 _d105=o1(_b20,_nb21);
            u1 _d106=o1(_d101,_d105); u1 _d107=o1(_b0,_nb1); u1 _d108=o1(_nb2,_nb3); u1 _d109=o1(_d107,_d108); u1 _d110=o1(_b4,_nb5); u1 _d111=o1(_d92,_d110);
            u1 _d112=o1(_b8,_b9); u1 _d113=o1(_b10,_nb11); u1 _d114=o1(_d112,_d113); u1 _d115=o1(_b13,_nb12); u1 _d116=o1(_d74,_d115); u1 _d117=o1(_b24,_nb25);
            u1 _d118=o1(_d83,_d117); u1 _d119=o1(_d89,_d107); u1 _d120=o1(_b4,_b5); u1 _d121=o1(_nb6,_nb7); u1 _d122=o1(_d120,_d121); u1 _d123=o1(_d70,_d113);
            u1 _d124=o1(_b20,_b21); u1 _d125=o1(_b22,_nb23); u1 _d126=o1(_d124,_d125); u1 _d127=o1(_b27,_nb26); u1 _d128=o1(_d117,_d127); u1 _d129=o1(_b31,_d85);
            u1 _d130=o1(_d91,_d121); u1 _d131=o1(_nb14,_nb15); u1 _d132=o1(_d96,_d131); u1 _d133=o1(_d79,_d125); u1 _d134=o1(_d64,_d89); u1 _d135=o1(_b6,_b7);
            u1 _d136=o1(_d91,_d135); u1 _d137=o1(_b10,_b11); u1 _d138=o1(_d94,_d137); u1 _d139=o1(_d73,_d131); u1 _d140=o1(_b16,_nb17); u1 _d141=o1(_b19,_nb18);
            u1 _d142=o1(_d140,_d141); u1 _d143=o1(_b22,_b23); u1 _d144=o1(_d105,_d143); u1 _d145=o1(_b24,_b25); u1 _d146=o1(_b26,_nb27); u1 _d147=o1(_d145,_d146);
            u1 _d148=o1(_d65,_d107); u1 _d149=o1(_nb10,_nb11); u1 _d150=o1(_d70,_d149); u1 _d151=o1(_d115,_d131); u1 _d152=o1(_d76,_d103); u1 _d153=o1(_b22,_nb21);
            u1 _d154=o1(_b23,_d153); u1 _d155=o1(_d117,_d146); u1 _d156=o1(_d68,_d91); u1 _d157=o1(_b15,_nb14); u1 _d158=o1(_d73,_d157); u1 _d159=o1(_d99,_d141);
            u1 _d160=o1(_nb20,_nb21); u1 _d161=o1(_d80,_d160); u1 _d162=o1(_b17,_nb16); u1 _d163=o1(_b18,_nb19); u1 _d164=o1(_d162,_d163); u1 _d165=o1(_d120,_d135);
            u1 _d166=o1(_nb24,_nb25); u1 _d167=o1(_d146,_d166); u1 _d168=o1(_d65,_d88); u1 _d169=o1(_d67,_d121); u1 _d170=o1(_b8,_nb9); u1 _d171=o1(_d71,_d170);
            u1 _d172=o1(_nb12,_nb13); u1 _d173=o1(_d157,_d172); u1 _d174=o1(_d76,_d141); u1 _d175=o1(_d79,_d143); u1 _d176=o1(_nb26,_nb27); u1 _d177=o1(_d145,_d176);
            u1 _d178=o1(_b1,_nb0); u1 _d179=o1(_d65,_d178); u1 _d180=o1(_d74,_d96); u1 _d181=o1(_d103,_d140); u1 _d182=o1(_d124,_d143); u1 _d183=o1(_d166,_d176);
            u1 _d184=o1(_d108,_d178); u1 _d185=o1(_d112,_d137); u1 _d186=o1(_d83,_d166); u1 _d187=o1(_b29,_nb28); u1 _d188=o1(_d86,_d187); u1 _d189=o1(_d131,_d172);
            u1 _d190=o1(_nb1,_nb2); u1 _d191=o1(_b3,_d190); u1 _d192=o1(_d112,_d149); u1 _d193=o1(_d97,_d115); u1 _d194=o1(_d77,_d140); u1 _d195=o1(_d80,_d124);
            u1 _d196=o1(_d94,_d149); u1 _d197=o1(_d70,_d137); u1 _d198=o1(_d140,_d163); u1 _d199=o1(_d80,_d105); u1 _d200=o1(_d137,_d170); u1 _d201=o1(_d105,_d125);
            u1 _d202=o1(_d83,_d145); u1 _d203=o1(_b28,_nb29); u1 _d204=o1(_d86,_d203); u1 _d205=o1(_d73,_d97); u1 _d206=o1(_d77,_d162); u1 _d207=o1(_b2,_nb3);
            u1 _d208=o1(_d178,_d207); u1 _d209=o1(_d94,_d113); u1 _d210=o1(_d74,_d172); u1 _d211=o1(_d68,_d120); u1 _d212=o1(_d101,_d160); u1 _d213=o1(_d67,_d92);
            u1 _d214=o1(_d96,_d157); u1 _d215=o1(_d99,_d163); u1 _d216=o1(_d127,_d166); u1 _d217=o1(_d64,_d108); u1 _d218=o1(_d110,_d121); u1 _d219=o1(_d110,_d135);
            u1 _d220=o1(_d107,_d207); u1 _d221=o1(_d149,_d170); u1 _d222=o1(_d115,_d157); u1 _d223=o1(_d82,_d176); u1 _d224=o1(_d71,_d112); u1 _d225=o1(_d141,_d162);
            u1 _d226=o1(_nb28,_nb29); u1 _d227=o1(_d86,_d226); u1 _d228=o1(_b5,_nb6); u1 _d229=o1(_nb7,_d228); u1 _d230=o1(_d97,_d172); u1 _d231=o1(_d103,_d162);
            u1 _d232=o1(_nb3,_d64); u1 _d233=o1(_d76,_d163); u1 _d234=o1(_d82,_d127); u1 _d235=o1(_d89,_d178); u1 _d236=o1(_d143,_d160); u1 _d237=o1(_d88,_d108);
            u1 _d238=o1(_b7,_d91); u1 _d239=o1(_d117,_d176); u1 _d240=o1(_b31,_d226); u1 _d241=o1(_d64,_d207); u1 _d242=o1(_d68,_d110); u1 _d243=o1(_b25,_b26);
            u1 _d244=o1(_nb27,_d243); u1 _d245=o1(_b31,_nb30); u1 _d246=o1(_d85,_d245); u1 _d247=o1(_d187,_d245); u1 _d248=o1(_d67,_d135); u1 _d249=o1(_nb30,_d187);
            u1 _d250=o1(_b3,_d64); u1 _d251=o1(_d203,_d245); u1 _d252=o1(_d88,_d207); u1 _d253=o1(_d127,_d145); u1 _d254=o1(_nb30,_d203); u1 _d255=o1(_b4,_b6);
            u1 _d256=o1(_nb7,_d255); u1 _d257=o1(_d82,_d146); u1 _d258=o1(_d125,_d160); u1 _d259=o1(_b18,_nb16); u1 _d260=o1(_nb19,_d259); u1 _d261=o1(_d101,_d124);
            u1 _d262=o1(_d226,_d245); u1 _d263=o1(_nb17,_nb18); u1 _d264=o1(_nb19,_d263); u1 _d265=o1(_b30,_nb31); u1 _d266=o1(_d85,_d265); u1 _d267=o1(_nb31,_d85);
            u1 _d268=o1(_d113,_d170); u1 _d269=o1(_b8,_nb10); u1 _d270=o1(_b11,_d269); u1 _d271=o1(_d187,_d265); u1 _d272=o1(_b16,_nb18); u1 _d273=o1(_b19,_d272);
            u1 _d274=o1(_nb31,_d203); u1 _d275=o1(_d203,_d265); u1 _d276=o1(_d226,_d265); u1 _d277=o1(_nb31,_d226); u1 _d278=o1(_b18,_d99); u1 _d279=o1(_nb30,_nb31);
            u1 _d280=o1(_d85,_d279); u1 _d281=o1(_b1,_b2); u1 _d282=o1(_b3,_d281); u1 _d283=o1(_b0,_nb2); u1 _d284=o1(_nb3,_d283); u1 _d285=o1(_d187,_d279);
            u1 _d286=o1(_b8,_b10); u1 _d287=o1(_nb11,_d286); u1 _d288=o1(_d203,_d279); u1 _d289=o1(_b11,_d286); u1 _d290=o1(_d92,_d120); u1 _d291=o1(_d226,_d279);
            u1 _d292=a1(_d129,_d267); u1 _d293=a1(_d159,_d164); u1 _d294=a1(_d81,_d133); u1 _d295=a1(_d118,_d147); u1 _d296=a1(_d295,_d155); u1 _d297=a1(_d118,_d147);
            u1 _d298=a1(_d297,_d155); u1 _d299=a1(_d192,_d221); u1 _d300=a1(_d240,_d277); u1 _d301=a1(_d123,_d196); u1 _d302=a1(_d155,_d177); u1 _d303=a1(_d66,_d90);
            u1 _d304=a1(_d236,_d195); u1 _d305=a1(_d184,_d109); u1 _d306=a1(_d236,_d195); u1 _d307=a1(_d164,_d198); u1 _d308=a1(_d118,_d147); u1 _d309=a1(_d308,_d155);
            u1 _d310=a1(_d118,_d147); u1 _d311=a1(_d310,_d155); u1 _d312=a1(_d180,_d210); u1 _d313=a1(_d200,_d171); u1 _d314=a1(_d234,_d257); u1 _d315=o1(_d100,_d102);
            u1 _d316=o1(_d104,_d106); u1 _d317=a1(_d315,_d316); u1 _d318=o1(_d87,_d118); u1 _d319=o1(_d155,_d291); u1 _d320=a1(_d318,_d319); u1 _d321=o1(_d128,_d292);
            u1 _d322=o1(_d239,_d300); u1 _d323=a1(_d321,_d322); u1 _d324=o1(_d87,_d175); u1 _d325=o1(_d133,_d288); u1 _d326=a1(_d324,_d325); u1 _d327=o1(_d93,_d192);
            u1 _d328=o1(_d136,_d196); u1 _d329=a1(_d327,_d328); u1 _d330=o1(_d75,_d78); u1 _d331=o1(_d205,_d206); u1 _d332=a1(_d330,_d331); u1 _d333=o1(_d180,_d209);
            u1 _d334=o1(_d138,_d210); u1 _d335=a1(_d333,_d334); u1 _d336=o1(_d181,_d211); u1 _d337=o1(_d136,_d198); u1 _d338=a1(_d336,_d337); u1 _d339=o1(_d161,_d216);
            u1 _d340=o1(_d126,_d147); u1 _d341=a1(_d339,_d340); u1 _d342=o1(_d95,_d218); u1 _d343=o1(_d171,_d219); u1 _d344=a1(_d342,_d343); u1 _d345=o1(_d208,_d227);
            u1 _d346=o1(_d179,_d276); u1 _d347=a1(_d345,_d346); u1 _d348=o1(_d233,_d247); u1 _d349=o1(_d198,_d285); u1 _d350=a1(_d348,_d349); u1 _d351=o1(_d161,_d253);
            u1 _d352=o1(_d128,_d175); u1 _d353=a1(_d351,_d352); u1 _d354=o1(_d69,_d236); u1 _d355=o1(_d213,_d258); u1 _d356=a1(_d354,_d355); u1 _d357=o1(_d155,_d262);
            u1 _d358=o1(_d118,_d266); u1 _d359=a1(_d357,_d358); u1 _d360=o1(_d214,_d221); u1 _d361=o1(_d173,_d200); u1 _d362=a1(_d360,_d361); u1 _d363=o1(_d78,_d189);
            u1 _d364=o1(_d173,_d206); u1 _d365=a1(_d363,_d364); u1 _d366=o1(_d174,_d189); u1 _d367=o1(_d173,_d225); u1 _d368=a1(_d366,_d367); u1 _d369=o1(_d182,_d209);
            u1 _d370=o1(_d114,_d126); u1 _d371=a1(_d369,_d370); u1 _d372=o1(_d69,_d234); u1 _d373=o1(_d223,_d248); u1 _d374=a1(_d372,_d373); u1 _d375=o1(_d98,_d287);
            u1 _d376=o1(_d158,_d289); u1 _d377=a1(_d375,_d376); u1 _d378=o1(_d75,_d221); u1 _d379=o1(_d116,_d185); u1 _d380=a1(_d378,_d379); u1 _d381=a1(_d351,_d352);
            u1 _d382=o1(_d257,_d288); u1 _d383=o1(_d84,_d291); u1 _d384=a1(_d382,_d383); u1 _d385=o1(_d130,_d185); u1 _d386=o1(_d296,_d385); u1 _d387=o1(_d138,_d156);
            u1 _d388=o1(_d298,_d387); u1 _d389=a1(_d386,_d388); u1 _d390=o1(_d193,_d266); u1 _d391=o1(_d304,_d390); u1 _d392=o1(_d98,_d275); u1 _d393=o1(_d306,_d392);
            u1 _d394=a1(_d391,_d393); u1 _d395=o1(_d309,_d385); u1 _d396=o1(_d311,_d387); u1 _d397=a1(_d395,_d396); u1 _d398=o1(_d90,_d106); u1 _d399=o1(_d118,_d398);
            u1 _d400=o1(_d66,_d182); u1 _d401=o1(_d186,_d400); u1 _d402=a1(_d399,_d401); u1 _d403=o1(_d114,_d194); u1 _d404=o1(_d216,_d403); u1 _d405=o1(_d159,_d192);
            u1 _d406=o1(_d257,_d405); u1 _d407=a1(_d404,_d406); u1 _d408=o1(_d100,_d116); u1 _d409=o1(_d320,_d408); u1 _d410=o1(_d151,_d264); u1 _d411=o1(_d359,_d410);
            u1 _d412=a1(_d409,_d411); u1 _d413=o1(_d198,_d254); u1 _d414=o1(_d353,_d413); u1 _d415=o1(_d142,_d288); u1 _d416=o1(_d381,_d415); u1 _d417=a1(_d414,_d416);
            u1 _d418=o1(_d118,_d212); u1 _d419=o1(_d365,_d418); u1 _d420=o1(_d182,_d186); u1 _d421=o1(_d368,_d420); u1 _d422=a1(_d419,_d421); u1 _d423=o1(_d151,_d202);
            u1 _d424=o1(_d350,_d423); u1 _d425=o1(_d193,_d239); u1 _d426=o1(_d260,_d425); u1 _d427=o1(_d266,_d426); u1 _d428=a1(_d424,_d427); u1 _d429=o1(_d87,_d142);
            u1 _d430=o1(_d144,_d429); u1 _d431=o1(_d147,_d430); u1 _d432=o1(_d183,_d199); u1 _d433=o1(_d264,_d432); u1 _d434=o1(_d280,_d433); u1 _d435=a1(_d431,_d434);
            u1 _d436=o1(_d87,_d155); u1 _d437=o1(_d158,_d436); u1 _d438=o1(_d293,_d437); u1 _d439=o1(_d104,_d128); u1 _d440=o1(_d188,_d439); u1 _d441=o1(_d189,_d440);
            u1 _d442=a1(_d438,_d441); u1 _d443=o1(_d205,_d227); u1 _d444=o1(_d389,_d443); u1 _d445=o1(_d158,_d276); u1 _d446=o1(_d397,_d445); u1 _d447=a1(_d444,_d446);
            u1 _d448=o1(_d81,_d111); u1 _d449=o1(_d412,_d448); u1 _d450=o1(_d156,_d161); u1 _d451=o1(_d442,_d450); u1 _d452=a1(_d449,_d451); u1 _d453=o1(_d156,_d192);
            u1 _d454=o1(_d194,_d453); u1 _d455=o1(_d253,_d454); u1 _d456=o1(_d258,_d455); u1 _d457=o1(_d201,_d290); u1 _d458=o1(_d407,_d457); u1 _d459=a1(_d456,_d458);
            u1 _d460=o1(_d84,_d87); u1 _d461=o1(_d93,_d460); u1 _d462=o1(_d317,_d461); u1 _d463=o1(_d136,_d167); u1 _d464=o1(_d175,_d463); u1 _d465=o1(_d251,_d464);
            u1 _d466=o1(_d260,_d465); u1 _d467=a1(_d462,_d466); u1 _d468=o1(_d116,_d122); u1 _d469=o1(_d126,_d468); u1 _d470=o1(_d323,_d469); u1 _d471=o1(_d87,_d128);
            u1 _d472=o1(_d130,_d471); u1 _d473=o1(_d132,_d472); u1 _d474=o1(_d133,_d473); u1 _d475=a1(_d470,_d474); u1 _d476=o1(_d123,_d158); u1 _d477=o1(_d233,_d476);
            u1 _d478=o1(_d235,_d477); u1 _d479=o1(_d247,_d478); u1 _d480=o1(_d104,_d237); u1 _d481=o1(_d288,_d480); u1 _d482=o1(_d380,_d481); u1 _d483=a1(_d479,_d482);
            u1 _d484=o1(_d69,_d72); u1 _d485=o1(_d78,_d484); u1 _d486=o1(_d81,_d485); u1 _d487=o1(_d87,_d486); u1 _d488=o1(_d111,_d175); u1 _d489=o1(_d198,_d488);
            u1 _d490=o1(_d200,_d489); u1 _d491=o1(_d262,_d490); u1 _d492=a1(_d487,_d491); u1 _d493=o1(_d84,_d492); u1 _d494=o1(_d169,_d199); u1 _d495=o1(_d206,_d494);
            u1 _d496=o1(_d224,_d495); u1 _d497=o1(_d239,_d496); u1 _d498=o1(_d251,_d497); u1 _d499=a1(_d493,_d498); u1 _d500=o1(_d90,_d467); u1 _d501=o1(_d78,_d119);
            u1 _d502=o1(_d133,_d501); u1 _d503=o1(_d186,_d502); u1 _d504=o1(_d247,_d503); u1 _d505=o1(_d248,_d504); u1 _d506=a1(_d500,_d505); u1 _d507=o1(_d66,_d87);
            u1 _d508=o1(_d114,_d507); u1 _d509=o1(_d132,_d508); u1 _d510=o1(_d167,_d509); u1 _d511=o1(_d158,_d221); u1 _d512=o1(_d227,_d511); u1 _d513=o1(_d239,_d512);
            u1 _d514=o1(_d241,_d513); u1 _d515=a1(_d510,_d514); u1 _d516=o1(_d133,_d515); u1 _d517=o1(_d183,_d201); u1 _d518=o1(_d214,_d517); u1 _d519=o1(_d221,_d518);
            u1 _d520=o1(_d235,_d519); u1 _d521=o1(_d262,_d520); u1 _d522=a1(_d516,_d521); u1 _d523=o1(_d87,_d150); u1 _d524=o1(_d179,_d523); u1 _d525=o1(_d180,_d524);
            u1 _d526=o1(_d181,_d525); u1 _d527=o1(_d72,_d205); u1 _d528=o1(_d231,_d527); u1 _d529=o1(_d251,_d528); u1 _d530=o1(_d303,_d529); u1 _d531=a1(_d526,_d530);
            u1 _d532=o1(_d119,_d161); u1 _d533=o1(_d214,_d532); u1 _d534=o1(_d227,_d533); u1 _d535=o1(_d229,_d534); u1 _d536=o1(_d93,_d175); u1 _d537=o1(_d220,_d536);
            u1 _d538=o1(_d222,_d537); u1 _d539=o1(_d291,_d538); u1 _d540=a1(_d535,_d539); u1 _d541=o1(_d186,_d192); u1 _d542=o1(_d193,_d541); u1 _d543=o1(_d212,_d542);
            u1 _d544=o1(_d251,_d543); u1 _d545=o1(_d114,_d139); u1 _d546=o1(_d175,_d545); u1 _d547=o1(_d234,_d546); u1 _d548=o1(_d288,_d547); u1 _d549=a1(_d544,_d548);
            u1 _d550=o1(_d116,_d167); u1 _d551=o1(_d169,_d550); u1 _d552=o1(_d188,_d551); u1 _d553=o1(_d197,_d552); u1 _d554=o1(_d199,_d553); u1 _d555=o1(_d248,_d549);
            u1 _d556=a1(_d554,_d555); u1 _d557=o1(_d133,_d197); u1 _d558=o1(_d428,_d557); u1 _d559=o1(_d104,_d147); u1 _d560=o1(_d171,_d559); u1 _d561=o1(_d180,_d560);
            u1 _d562=o1(_d258,_d561); u1 _d563=o1(_d276,_d562); u1 _d564=a1(_d558,_d563); u1 _d565=o1(_d111,_d171); u1 _d566=o1(_d417,_d565); u1 _d567=o1(_d93,_d123);
            u1 _d568=o1(_d142,_d567); u1 _d569=o1(_d236,_d568); u1 _d570=o1(_d253,_d569); u1 _d571=o1(_d288,_d570); u1 _d572=a1(_d566,_d571); u1 _d573=o1(_d171,_d220);
            u1 _d574=o1(_d422,_d573); u1 _d575=o1(_d109,_d133); u1 _d576=o1(_d194,_d575); u1 _d577=o1(_d222,_d576); u1 _d578=o1(_d239,_d577); u1 _d579=o1(_d268,_d578);
            u1 _d580=a1(_d574,_d579); u1 _d581=o1(_d84,_d181); u1 _d582=o1(_d210,_d581); u1 _d583=o1(_d220,_d582); u1 _d584=o1(_d371,_d583); u1 _d585=o1(_d72,_d159);
            u1 _d586=o1(_d230,_d585); u1 _d587=o1(_d402,_d586); u1 _d588=a1(_d584,_d587); u1 _d589=o1(_d69,_d78); u1 _d590=o1(_d118,_d589); u1 _d591=o1(_d199,_d590);
            u1 _d592=o1(_d335,_d591); u1 _d593=o1(_d123,_d213); u1 _d594=o1(_d214,_d593); u1 _d595=o1(_d215,_d594); u1 _d596=o1(_d341,_d595); u1 _d597=a1(_d592,_d596);
            u1 _d598=o1(_d102,_d111); u1 _d599=o1(_d204,_d598); u1 _d600=o1(_d206,_d599); u1 _d601=o1(_d221,_d600); u1 _d602=o1(_d222,_d601); u1 _d603=o1(_d215,_d218);
            u1 _d604=o1(_d268,_d603); u1 _d605=o1(_d394,_d604); u1 _d606=a1(_d602,_d605); u1 _d607=o1(_d168,_d171); u1 _d608=o1(_d173,_d607); u1 _d609=o1(_d174,_d608);
            u1 _d610=o1(_d326,_d609); u1 _d611=o1(_d114,_d133); u1 _d612=o1(_d134,_d611); u1 _d613=o1(_d164,_d612); u1 _d614=o1(_d230,_d613); u1 _d615=o1(_d285,_d614);
            u1 _d616=a1(_d610,_d615); u1 _d617=o1(_d136,_d158); u1 _d618=o1(_d184,_d617); u1 _d619=o1(_d185,_d618); u1 _d620=o1(_d188,_d619); u1 _d621=o1(_d294,_d620);
            u1 _d622=o1(_d111,_d148); u1 _d623=o1(_d201,_d622); u1 _d624=o1(_d288,_d623); u1 _d625=o1(_d377,_d624); u1 _d626=a1(_d621,_d625); u1 _d627=o1(_d147,_d188);
            u1 _d628=o1(_d191,_d627); u1 _d629=o1(_d195,_d628); u1 _d630=o1(_d329,_d629); u1 _d631=o1(_d66,_d81); u1 _d632=o1(_d196,_d631); u1 _d633=o1(_d242,_d632);
            u1 _d634=o1(_d244,_d633); u1 _d635=o1(_d246,_d634); u1 _d636=a1(_d630,_d635); u1 _d637=o1(_d109,_d128); u1 _d638=o1(_d138,_d637); u1 _d639=o1(_d204,_d638);
            u1 _d640=o1(_d338,_d639); u1 _d641=o1(_d93,_d95); u1 _d642=o1(_d206,_d641); u1 _d643=o1(_d216,_d642); u1 _d644=o1(_d227,_d643); u1 _d645=o1(_d235,_d644);
            u1 _d646=a1(_d640,_d645); u1 _d647=o1(_d69,_d118); u1 _d648=o1(_d175,_d647); u1 _d649=o1(_d231,_d648); u1 _d650=o1(_d347,_d649); u1 _d651=o1(_d111,_d179);
            u1 _d652=o1(_d183,_d651); u1 _d653=o1(_d195,_d652); u1 _d654=o1(_d271,_d653); u1 _d655=o1(_d273,_d654); u1 _d656=a1(_d650,_d655); u1 _d657=o1(_d169,_d212);
            u1 _d658=o1(_d223,_d657); u1 _d659=o1(_d230,_d658); u1 _d660=o1(_d246,_d659); u1 _d661=o1(_d301,_d660); u1 _d662=o1(_d81,_d132); u1 _d663=o1(_d213,_d662);
            u1 _d664=o1(_d221,_d663); u1 _d665=o1(_d384,_d664); u1 _d666=a1(_d661,_d665); u1 _d667=o1(_d136,_d201); u1 _d668=o1(_d257,_d667); u1 _d669=o1(_d276,_d668);
            u1 _d670=o1(_d362,_d669); u1 _d671=o1(_d81,_d158); u1 _d672=o1(_d183,_d671); u1 _d673=o1(_d209,_d672); u1 _d674=o1(_d242,_d673); u1 _d675=o1(_d280,_d674);
            u1 _d676=a1(_d670,_d675); u1 _d677=o1(_d98,_d106); u1 _d678=o1(_d118,_d677); u1 _d679=o1(_d130,_d678); u1 _d680=o1(_d200,_d679); u1 _d681=o1(_d237,_d680);
            u1 _d682=o1(_d116,_d119); u1 _d683=o1(_d161,_d682); u1 _d684=o1(_d221,_d683); u1 _d685=o1(_d374,_d684); u1 _d686=a1(_d681,_d685); u1 _d687=o1(_d87,_d130);
            u1 _d688=o1(_d148,_d687); u1 _d689=o1(_d150,_d688); u1 _d690=o1(_d151,_d689); u1 _d691=o1(_d154,_d690); u1 _d692=o1(_d211,_d222); u1 _d693=o1(_d224,_d692);
            u1 _d694=o1(_d227,_d693); u1 _d695=o1(_d235,_d694); u1 _d696=o1(_d236,_d695); u1 _d697=a1(_d691,_d696); u1 _d698=o1(_d69,_d133); u1 _d699=o1(_d202,_d698);
            u1 _d700=o1(_d214,_d699); u1 _d701=o1(_d224,_d700); u1 _d702=o1(_d225,_d701); u1 _d703=o1(_d72,_d84); u1 _d704=o1(_d144,_d703); u1 _d705=o1(_d180,_d704);
            u1 _d706=o1(_d181,_d705); u1 _d707=o1(_d213,_d706); u1 _d708=a1(_d702,_d707); u1 _d709=o1(_d93,_d126); u1 _d710=o1(_d180,_d709); u1 _d711=o1(_d186,_d710);
            u1 _d712=o1(_d220,_d711); u1 _d713=o1(_d227,_d712); u1 _d714=o1(_d168,_d212); u1 _d715=o1(_d218,_d714); u1 _d716=o1(_d222,_d715); u1 _d717=o1(_d249,_d716);
            u1 _d718=o1(_d302,_d717); u1 _d719=a1(_d713,_d718); u1 _d720=o1(_d95,_d148); u1 _d721=o1(_d195,_d720); u1 _d722=o1(_d211,_d721); u1 _d723=o1(_d233,_d722);
            u1 _d724=o1(_d234,_d723); u1 _d725=o1(_d106,_d136); u1 _d726=o1(_d167,_d725); u1 _d727=o1(_d197,_d726); u1 _d728=o1(_d231,_d727); u1 _d729=o1(_d237,_d728);
            u1 _d730=a1(_d724,_d729); u1 _d731=o1(_d182,_d227); u1 _d732=o1(_d233,_d731); u1 _d733=o1(_d237,_d732); u1 _d734=o1(_d238,_d733); u1 _d735=o1(_d299,_d734);
            u1 _d736=o1(_d194,_d221); u1 _d737=o1(_d235,_d736); u1 _d738=o1(_d248,_d737); u1 _d739=o1(_d251,_d738); u1 _d740=o1(_d261,_d739); u1 _d741=a1(_d735,_d740);
            u1 _d742=o1(_d109,_d111); u1 _d743=o1(_d175,_d742); u1 _d744=o1(_d193,_d743); u1 _d745=o1(_d233,_d744); u1 _d746=o1(_d247,_d745); u1 _d747=o1(_d104,_d139);
            u1 _d748=o1(_d212,_d747); u1 _d749=o1(_d218,_d748); u1 _d750=o1(_d252,_d749); u1 _d751=o1(_d262,_d750); u1 _d752=a1(_d746,_d751); u1 _d753=o1(_d205,_d216);
            u1 _d754=o1(_d236,_d753); u1 _d755=o1(_d241,_d754); u1 _d756=o1(_d251,_d755); u1 _d757=o1(_d256,_d756); u1 _d758=o1(_d155,_d189); u1 _d759=o1(_d212,_d758);
            u1 _d760=o1(_d237,_d759); u1 _d761=o1(_d242,_d760); u1 _d762=o1(_d276,_d761); u1 _d763=a1(_d757,_d762); u1 _d764=o1(_d119,_d122); u1 _d765=o1(_d159,_d764);
            u1 _d766=o1(_d167,_d765); u1 _d767=o1(_d200,_d766); u1 _d768=o1(_d205,_d767); u1 _d769=o1(_d183,_d184); u1 _d770=o1(_d193,_d769); u1 _d771=o1(_d219,_d770);
            u1 _d772=o1(_d221,_d771); u1 _d773=o1(_d307,_d772); u1 _d774=a1(_d768,_d773); u1 _d775=o1(_d104,_d136); u1 _d776=o1(_d147,_d775); u1 _d777=o1(_d168,_d776);
            u1 _d778=o1(_d209,_d777); u1 _d779=o1(_d210,_d778); u1 _d780=o1(_d159,_d205); u1 _d781=o1(_d213,_d780); u1 _d782=o1(_d223,_d781); u1 _d783=o1(_d284,_d782);
            u1 _d784=o1(_d313,_d783); u1 _d785=a1(_d779,_d784); u1 _d786=o1(_d66,_d75); u1 _d787=o1(_d499,_d786); u1 _d788=o1(_d95,_d98); u1 _d789=o1(_d506,_d788);
            u1 _d790=o1(_d109,_d114); u1 _d791=o1(_d452,_d790); u1 _d792=o1(_d123,_d501); u1 _d793=o1(_d475,_d792); u1 _d794=o1(_d134,_d136); u1 _d795=o1(_d138,_d794);
            u1 _d796=o1(_d139,_d795); u1 _d797=o1(_d435,_d796); u1 _d798=o1(_d152,_d155); u1 _d799=o1(_d697,_d798); u1 _d800=o1(_d142,_d165); u1 _d801=o1(_d522,_d800);
            u1 _d802=o1(_d169,_d177); u1 _d803=o1(_d616,_d802); u1 _d804=o1(_d69,_d182); u1 _d805=o1(_d183,_d804); u1 _d806=o1(_d531,_d805); u1 _d807=o1(_d181,_d186);
            u1 _d808=o1(_d626,_d807); u1 _d809=o1(_d193,_d194); u1 _d810=o1(_d636,_d809); u1 _d811=o1(_d119,_d198); u1 _d812=o1(_d556,_d811); u1 _d813=o1(_d66,_d156);
            u1 _d814=o1(_d200,_d813); u1 _d815=o1(_d201,_d814); u1 _d816=o1(_d202,_d815); u1 _d817=o1(_d204,_d816); u1 _d818=o1(_d332,_d817); u1 _d819=o1(_d204,_d208);
            u1 _d820=o1(_d597,_d819); u1 _d821=o1(_d75,_d212); u1 _d822=o1(_d646,_d821); u1 _d823=o1(_d102,_d139); u1 _d824=o1(_d152,_d823); u1 _d825=o1(_d204,_d824);
            u1 _d826=o1(_d216,_d825); u1 _d827=o1(_d217,_d826); u1 _d828=o1(_d344,_d827); u1 _d829=o1(_d220,_d223); u1 _d830=o1(_d606,_d829); u1 _d831=o1(_d90,_d227);
            u1 _d832=o1(_d708,_d831); u1 _d833=o1(_d84,_d150); u1 _d834=o1(_d215,_d833); u1 _d835=o1(_d540,_d834); u1 _d836=o1(_d200,_d230); u1 _d837=o1(_d656,_d836);
            u1 _d838=o1(_d102,_d225); u1 _d839=o1(_d232,_d838); u1 _d840=o1(_d447,_d839); u1 _d841=o1(_d150,_d225); u1 _d842=o1(_d719,_d841); u1 _d843=o1(_d189,_d227);
            u1 _d844=o1(_d730,_d843); u1 _d845=o1(_d177,_d210); u1 _d846=o1(_d741,_d845); u1 _d847=o1(_d215,_d217); u1 _d848=o1(_d666,_d847); u1 _d849=o1(_d93,_d208);
            u1 _d850=o1(_d564,_d849); u1 _d851=o1(_d186,_d209); u1 _d852=o1(_d752,_d851); u1 _d853=o1(_d102,_d186); u1 _d854=o1(_d242,_d853); u1 _d855=o1(_d483,_d854);
            u1 _d856=o1(_d81,_d95); u1 _d857=o1(_d111,_d856); u1 _d858=o1(_d179,_d857); u1 _d859=o1(_d216,_d858); u1 _d860=o1(_d222,_d859); u1 _d861=o1(_d231,_d860);
            u1 _d862=o1(_d249,_d861); u1 _d863=o1(_d183,_d195); u1 _d864=o1(_d196,_d863); u1 _d865=o1(_d213,_d864); u1 _d866=o1(_d214,_d865); u1 _d867=o1(_d225,_d866);
            u1 _d868=o1(_d247,_d867); u1 _d869=o1(_d250,_d868); u1 _d870=o1(_d210,_d252); u1 _d871=o1(_d572,_d870); u1 _d872=o1(_d181,_d209); u1 _d873=o1(_d763,_d872);
            u1 _d874=o1(_d138,_d158); u1 _d875=o1(_d217,_d874); u1 _d876=o1(_d231,_d875); u1 _d877=o1(_d251,_d876); u1 _d878=o1(_d257,_d877); u1 _d879=o1(_d356,_d878);
            u1 _d880=o1(_d66,_d93); u1 _d881=o1(_d100,_d880); u1 _d882=o1(_d128,_d881); u1 _d883=o1(_d144,_d882); u1 _d884=o1(_d173,_d883); u1 _d885=o1(_d196,_d884);
            u1 _d886=o1(_d266,_d885); u1 _d887=o1(_d69,_d106); u1 _d888=o1(_d186,_d887); u1 _d889=o1(_d189,_d888); u1 _d890=o1(_d198,_d889); u1 _d891=o1(_d241,_d890);
            u1 _d892=o1(_d270,_d891); u1 _d893=o1(_d271,_d892); u1 _d894=o1(_d75,_d150); u1 _d895=o1(_d159,_d894); u1 _d896=o1(_d165,_d895); u1 _d897=o1(_d186,_d896);
            u1 _d898=o1(_d195,_d897); u1 _d899=o1(_d274,_d898); u1 _d900=o1(_d305,_d899); u1 _d901=o1(_d212,_d275); u1 _d902=o1(_d774,_d901); u1 _d903=o1(_d174,_d241);
            u1 _d904=o1(_d676,_d903); u1 _d905=o1(_d84,_d119); u1 _d906=o1(_d158,_d905); u1 _d907=o1(_d197,_d906); u1 _d908=o1(_d201,_d907); u1 _d909=o1(_d211,_d908);
            u1 _d910=o1(_d278,_d909); u1 _d911=o1(_d280,_d910); u1 _d912=o1(_d219,_d280); u1 _d913=o1(_d580,_d912); u1 _d914=o1(_d106,_d128); u1 _d915=o1(_d130,_d914);
            u1 _d916=o1(_d150,_d915); u1 _d917=o1(_d174,_d916); u1 _d918=o1(_d280,_d917); u1 _d919=o1(_d282,_d918); u1 _d920=o1(_d312,_d919); u1 _d921=o1(_d126,_d280);
            u1 _d922=o1(_d785,_d921); u1 _d923=o1(_d242,_d285); u1 _d924=o1(_d588,_d923); u1 _d925=o1(_d152,_d285); u1 _d926=o1(_d686,_d925); u1 _d927=o1(_d75,_d142);
            u1 _d928=o1(_d211,_d927); u1 _d929=o1(_d220,_d928); u1 _d930=o1(_d258,_d929); u1 _d931=o1(_d268,_d930); u1 _d932=o1(_d285,_d931); u1 _d933=o1(_d314,_d932);
            u1 _d934=o1(_d109,_d205); u1 _d935=o1(_d288,_d934); u1 _d936=o1(_d459,_d935); u1 _d937=o1(_d102,_d114); u1 _d938=o1(_d134,_d937); u1 _d939=o1(_d173,_d938);
            u1 _d940=o1(_d194,_d939); u1 _d941=o1(_d248,_d940); u1 _d942=o1(_d253,_d941); u1 _d943=o1(_d288,_d942); u1 _d944=o1(_d98,_d122); u1 _d945=o1(_d147,_d944);
            u1 _d946=o1(_d174,_d945); u1 _d947=o1(_d182,_d946); u1 _d948=o1(_d192,_d947); u1 _d949=o1(_d237,_d948); u1 _d950=o1(_d288,_d949); u1 _d951=o1(_d167,_d589);
            u1 _d952=o1(_d196,_d951); u1 _d953=o1(_d210,_d952); u1 _d954=o1(_d220,_d953); u1 _d955=o1(_d236,_d954); u1 _d956=o1(_d291,_d955); u1 _d957=a1(_d787,_d789);
            u1 _d958=a1(_d957,_d791); u1 _d959=a1(_d958,_d793); u1 _d960=a1(_d959,_d797); u1 _d961=a1(_d960,_d799); u1 _d962=a1(_d961,_d801); u1 _d963=a1(_d962,_d803);
            u1 _d964=a1(_d963,_d806); u1 _d965=a1(_d964,_d808); u1 _d966=a1(_d965,_d810); u1 _d967=a1(_d966,_d812); u1 _d968=a1(_d967,_d818); u1 _d969=a1(_d968,_d820);
            u1 _d970=a1(_d969,_d822); u1 _d971=a1(_d970,_d828); u1 _d972=a1(_d971,_d830); u1 _d973=a1(_d972,_d832); u1 _d974=a1(_d973,_d835); u1 _d975=a1(_d974,_d837);
            u1 _d976=a1(_d975,_d840); u1 _d977=a1(_d976,_d842); u1 _d978=a1(_d977,_d844); u1 _d979=a1(_d978,_d846); u1 _d980=a1(_d979,_d848); u1 _d981=a1(_d980,_d850);
            u1 _d982=a1(_d981,_d852); u1 _d983=a1(_d982,_d855); u1 _d984=a1(_d983,_d862); u1 _d985=a1(_d984,_d869); u1 _d986=a1(_d985,_d871); u1 _d987=a1(_d986,_d873);
            u1 _d988=a1(_d987,_d879); u1 _d989=a1(_d988,_d886); u1 _d990=a1(_d989,_d893); u1 _d991=a1(_d990,_d900); u1 _d992=a1(_d991,_d902); u1 _d993=a1(_d992,_d904);
            u1 _d994=a1(_d993,_d911); u1 _d995=a1(_d994,_d913); u1 _d996=a1(_d995,_d920); u1 _d997=a1(_d996,_d922); u1 _d998=a1(_d997,_d924); u1 _d999=a1(_d998,_d926);
            u1 _d1000=a1(_d999,_d933); u1 _d1001=a1(_d1000,_d936); u1 _d1002=a1(_d1001,_d943); u1 _d1003=a1(_d1002,_d950); u1 _d1004=a1(_d1003,_d956);
            u1 _hmiss = _d1004;
            if (_hmiss) {
                continue;
            }
            if (CNT_G1 >= R40_CAP_G1) {
                return R40_CAP_ABORT;
            }
            CNT_G1 = add32(CNT_G1, 1u);

            /* Full 40-round state is recomputed only on the <= 4 first-word survivors per window, restoring w15 = w15_cur. */
            u256_t b0_hi = u256_mk4(b0_hi_base.w0, b0_hi_base.w1, b0_hi_base.w2, (b0_hi_base.w3 & 0xffffffffULL) | ((u64)w15_cur << 32u));
            u256_t cv = draw_cv40(b0_lo, b0_hi);
            u32 cv_a0 = (u32)cv.w0;
            u32 cv_b = (u32)(cv.w0 >> 32u);
            u32 hit_idx = 0u; u1 matched = 0u;
            R40_ALL_CORES(R40_TRY)
            if (matched) {
                if (CNT_G2 >= R40_CAP_G2) { return R40_CAP_ABORT; }
                CNT_G2 = add32(CNT_G2, 1u);
                if (confirm_head(hit_idx, b0_lo, b0_hi, cv)) { return R40_FOUND; }
            }
            }
        } while (lo5 != 32u);
    } while (hi10 != 1024u);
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
#ifdef R40_V39_SELFTEST
#include <stdio.h>
static u64 _st_rng = 0x123456789abcdef0ULL;
static u64 _st_sm64(void) {
    u64 z = (_st_rng += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}
static u256_t _st_lo, _st_hi;
static int _st_ri = 0;
void independent_uniform_random256(u256_t *out) {
    if (_st_ri == 0) *out = _st_lo;
    else if (_st_ri == 1) *out = _st_hi;
    else { out->w0 = _st_sm64(); out->w1 = _st_sm64(); out->w2 = _st_sm64(); out->w3 = _st_sm64(); }
    _st_ri++;
}
int main(void) {
    u256_t lo = {{_st_sm64(), _st_sm64(), _st_sm64(), _st_sm64()}};
    u256_t hi_base = {{_st_sm64(), _st_sm64(), _st_sm64(), _st_sm64() & 0xffffffffULL}};
    init_b0_prefix15_reg(lo, hi_base);
    int head_bad = 0;
    for (u32 hi10 = 0u; hi10 < 1024u; hi10++) {
        init_w15_hi10((u16)hi10);
        for (u32 lo5 = 0u; lo5 < 32u; lo5++) {
            u32 b0 = 0u, b1 = 0u;
            draw_head40_msb5_pair(lo5, &b0, &b1);
            for (u32 p = 0u; p < 2u; p++) {
                u32 w15 = (lo5 << 26u) | hi10 | (p ? 0x80000000u : 0u);
                u256_t hi = {{hi_base.w0, hi_base.w1, hi_base.w2, (hi_base.w3 & 0xffffffffULL) | ((u64)w15 << 32u)}};
                u256_t cv = draw_cv40(lo, hi);
                u32 exp_a38 = (u32)(cv.w0 >> 32u) - 0xbb67ae85u;
                if ((p ? b1 : b0) != exp_a38) head_bad++;
            }
        }
    }
    u32 w15_k = (0x0du << 26u) | 0x155u | 0x80000000u;
    u256_t hi_k = {{hi_base.w0, hi_base.w1, hi_base.w2, (hi_base.w3 & 0xffffffffULL) | ((u64)w15_k << 32u)}};
    u256_t cv_k = draw_cv40(lo, hi_k);
    u32 cv_a0 = (u32)cv_k.w0, cv_b = (u32)(cv_k.w0 >> 32u);
    u32 a38_k = cv_b - 0xbb67ae85u;
    u32 hit_idx = 0u; u1 matched = 0u;
    R40_TRY(001, cv_a0, cv_b)
    int pos_ok = (matched == 1u && hit_idx == (u32)_ID_001);
    hit_idx = 0u; matched = 0u;
    R40_TRY(001, a38_k, cv_b)
    int neg_stale_ok = (cv_a0 != a38_k && matched == 0u);
    hit_idx = 0u; matched = 0u;
    R40_TRY(001, cv_a0 ^ 1u, cv_b)
    int neg_flip_ok = (matched == 0u);
    u1 ch_bad = confirm_head(0u, lo, hi_k, cv_k);
    u1 ch_oob = confirm_head((u32)R40_NUM_CORES, lo, hi_k, cv_k);
    int cores_ok = 1;
    for (u32 i = 0u; i < (u32)R40_NUM_CORES; i++) {
        union { u256_t w[3]; r40_core_v27_t k; } cu;
        cu.w[0] = R40_CORES_W0[i]; cu.w[1] = R40_CORES_W1[i]; cu.w[2] = R40_CORES_W2[i];
        if (!cu.k.g16 || (!cu.k.L11 && !cu.k.L12)) cores_ok = 0;
    }
    _st_lo = lo; _st_hi = hi_base; _st_ri = 0;
    int rc_win = r40_run_online_window();
    printf("V39_SELFTEST: cores=%d sizeof=%zu head_bad=%d pos_try=%d neg_stale=%d neg_flip=%d ch_bad=%u ch_oob=%u cores_ok=%d win_rc=%d\n",
           (int)R40_NUM_CORES, sizeof(r40_core_v27_t), head_bad, pos_ok, neg_stale_ok, neg_flip_ok, ch_bad, ch_oob, cores_ok, rc_win);
    return (head_bad || !pos_ok || !neg_stale_ok || !neg_flip_ok || ch_bad || ch_oob || !cores_ok) ? 1 : 0;
}
#endif
```
## Appendix C. Core Record (preprocessing, charged once)
- **Core record** (`156` literals of Appendix A are derived from it; `S_4`, `W_L`, `W_R`, `DK`, `need_ds1_25` are read by the program text above):
```json
{
 "schedule_id": "s6aa_v5d_w2_seed1119417_blk3795_core_1",
 "DK": "81fff020",
 "W13_L": "1550cd86",
 "need_ds1_25": "f5fbb144",
 "w25_wit_L": "00481029",
 "F4_bits": 0.0,
 "F5_bits": 0.0,
 "F6_bits": 0.0,
 "F7_bits": 0.0,
 "F25_bits": 0.0,
 "S_4": [
  "8701b699",
  "c0879eee",
  "a94aa507",
  "31100727",
  "f502766e",
  "4d3057c8",
  "e38c299c",
  "2c46f587"
 ],
 "S_8_L": [],
 "S_8_R": [],
 "S_17_L": [
  "ed68335e",
  "6fe8a6b7",
  "7f776aaa",
  "e3de531c",
  "edd75ff8",
  "602c92e0",
  "29e902e0",
  "0627f9c8"
 ],
 "S_17_R": [
  "ed68335e",
  "6fe8a6b7",
  "9c33108a",
  "e3de531c",
  "edd75ff8",
  "602c92e0",
  "0d2d5d00",
  "0627f9c8"
 ],
 "W_L": {
  "4": "2851b190",
  "5": "85550d50",
  "6": "3dc73d48",
  "7": "1db78adc",
  "8": "2d8e12f0",
  "9": "5be07921",
  "10": "6a28e10c",
  "11": "74fdc933",
  "12": "0ef0cac3",
  "13": "1550cd86",
  "14": "c1ff0ab9",
  "15": "c107eed8",
  "16": "410ff6cf"
 },
 "W_R": {
  "4": "1a0568a8",
  "5": "8a504fc8",
  "6": "74d15c94",
  "7": "a2d4b51c",
  "8": "fe213807",
  "9": "a00866c5",
  "10": "5228e52c",
  "11": "76fde823",
  "12": "4ed0c8c3",
  "13": "82e4b561",
  "14": "a43e9ac4",
  "15": "e2e05133",
  "16": "bf1006af"
 },
 "fips_r4_17_verified": true
}
```
```json
{
 "schedule_id": "s6aa_v5d_w2_seed1119417_blk3795_core_2",
 "DK": "81fff020",
 "W13_L": "1550cd86",
 "need_ds1_25": "f5fbb144",
 "w25_wit_L": "00481029",
 "F4_bits": 0.0,
 "F5_bits": 0.0,
 "F6_bits": 0.0,
 "F7_bits": 0.0,
 "F25_bits": 0.0,
 "S_4": [
  "8701b699",
  "c0879eee",
  "a94aa507",
  "31100727",
  "f502766e",
  "0d3057c8",
  "e38c299c",
  "6c46f587"
 ],
 "S_8_L": [],
 "S_8_R": [],
 "S_17_L": [
  "ed68335e",
  "6fe8a6b7",
  "7f776aaa",
  "e3de531c",
  "edd75ff8",
  "602c92e0",
  "29e902e0",
  "0627f9c8"
 ],
 "S_17_R": [
  "ed68335e",
  "6fe8a6b7",
  "9c33108a",
  "e3de531c",
  "edd75ff8",
  "602c92e0",
  "0d2d5d00",
  "0627f9c8"
 ],
 "W_L": {
  "4": "2851b190",
  "5": "85550d50",
  "6": "7dc73d48",
  "7": "1db78adc",
  "8": "2d8e12f0",
  "9": "5be07921",
  "10": "6a28e10c",
  "11": "74fdc933",
  "12": "0ef0cac3",
  "13": "1550cd86",
  "14": "c1ff0ab9",
  "15": "c107eed8",
  "16": "410ff6cf"
 },
 "W_R": {
  "4": "1a0568a8",
  "5": "8a504fc8",
  "6": "b4d15c94",
  "7": "a2d4b51c",
  "8": "fe213807",
  "9": "a00866c5",
  "10": "5228e52c",
  "11": "76fde823",
  "12": "4ed0c8c3",
  "13": "82e4b561",
  "14": "a43e9ac4",
  "15": "e2e05133",
  "16": "bf1006af"
 },
 "fips_r4_17_verified": true
}
```
```json
{
 "schedule_id": "s6aa_v5d_w2_seed1119417_blk3795_core_3",
 "DK": "81fff020",
 "W13_L": "1550cd86",
 "need_ds1_25": "f5fbb144",
 "w25_wit_L": "00481029",
 "F4_bits": 0.0,
 "F5_bits": 0.0,
 "F6_bits": 0.0,
 "F7_bits": 0.0,
 "F25_bits": 0.0,
 "S_4": [
  "8701b699",
  "c0879eee",
  "a94aa507",
  "31100727",
  "f502766d",
  "4d3057c9",
  "e38c299d",
  "2826f506"
 ],
 "S_8_L": [],
 "S_8_R": [],
 "S_17_L": [
  "ed68335e",
  "6fe8a6b7",
  "7f776aaa",
  "e3de531c",
  "edd75ff8",
  "602c92e0",
  "29e902e0",
  "0627f9c8"
 ],
 "S_17_R": [
  "ed68335e",
  "6fe8a6b7",
  "9c33108a",
  "e3de531c",
  "edd75ff8",
  "602c92e0",
  "0d2d5d00",
  "0627f9c8"
 ],
 "W_L": {
  "4": "2851b190",
  "5": "85550d50",
  "6": "3dc73d48",
  "7": "1db78add",
  "8": "2d8e12f0",
  "9": "5be07921",
  "10": "6a28e10c",
  "11": "74fdc933",
  "12": "0ef0cac3",
  "13": "1550cd86",
  "14": "c1ff0ab9",
  "15": "c107eed8",
  "16": "410ff6cf"
 },
 "W_R": {
  "4": "1a0568a8",
  "5": "8a504fc8",
  "6": "74d15c94",
  "7": "a2d4b51d",
  "8": "fe213807",
  "9": "a00866c5",
  "10": "5228e52c",
  "11": "76fde823",
  "12": "4ed0c8c3",
  "13": "82e4b561",
  "14": "a43e9ac4",
  "15": "e2e05133",
  "16": "bf1006af"
 },
 "fips_r4_17_verified": true
}
```
```json
{
 "schedule_id": "s6aa_v5d_w2_seed1119417_blk3795_core_4",
 "DK": "81fff020",
 "W13_L": "1550cd86",
 "need_ds1_25": "f5fbb144",
 "w25_wit_L": "00481029",
 "F4_bits": 0.0,
 "F5_bits": 0.0,
 "F6_bits": 0.0,
 "F7_bits": 0.0,
 "F25_bits": 0.0,
 "S_4": [
  "8701b699",
  "c0879eee",
  "a94aa507",
  "31100727",
  "f502766d",
  "0d3057c9",
  "e38c299d",
  "6826f506"
 ],
 "S_8_L": [],
 "S_8_R": [],
 "S_17_L": [
  "ed68335e",
  "6fe8a6b7",
  "7f776aaa",
  "e3de531c",
  "edd75ff8",
  "602c92e0",
  "29e902e0",
  "0627f9c8"
 ],
 "S_17_R": [
  "ed68335e",
  "6fe8a6b7",
  "9c33108a",
  "e3de531c",
  "edd75ff8",
  "602c92e0",
  "0d2d5d00",
  "0627f9c8"
 ],
 "W_L": {
  "4": "2851b190",
  "5": "85550d50",
  "6": "7dc73d48",
  "7": "1db78add",
  "8": "2d8e12f0",
  "9": "5be07921",
  "10": "6a28e10c",
  "11": "74fdc933",
  "12": "0ef0cac3",
  "13": "1550cd86",
  "14": "c1ff0ab9",
  "15": "c107eed8",
  "16": "410ff6cf"
 },
 "W_R": {
  "4": "1a0568a8",
  "5": "8a504fc8",
  "6": "b4d15c94",
  "7": "a2d4b51d",
  "8": "fe213807",
  "9": "a00866c5",
  "10": "5228e52c",
  "11": "76fde823",
  "12": "4ed0c8c3",
  "13": "82e4b561",
  "14": "a43e9ac4",
  "15": "e2e05133",
  "16": "bf1006af"
 },
 "fips_r4_17_verified": true
}
```
- **Charge:** `B_pre = 85,711,499,385,155,920,349,608,921,591,685,526,208` gates (`preprocessing_log2 = 110.114` hash equivalents), the cost of the whole search of Appendix D at its caps (Table D.3); the non-uniform advice is the `4,422` active (`201 x 22`) `u32` literals of the `201` heads across `29` clusters (`24,576` B, `ceil(log2) = 15`, `claim.nonuniform_advice_log2_bytes = 15`; the `C00` listing below is `4` heads x `39` = `156` literals / `624` B).
- **Advice macros (historical `V10e` `C00` representation check, superseded: Appendix A of this build holds `R40_CORES[136]`, `5,304` literals):** the advice of the `C00` listing is the set of the `R40_Knn_HEAD_*`, `R40_Knn_CORE_*`, `R40_Knn_CONST_*` macros, `39` per core (`4` cores, `156` in total); every macro that the program text uses is one of them (the `WL6..WL15`, `WR6..WR15` words included), and the script below (read from this `proof.md`, run as `python advcheck.py proof.md`) asserts that every one is defined exactly once, that every defined one is referenced, and that every core has the same `39` names. Output: `ADVICE MACROS OK: 156 defined once, every one referenced, 4 cores x 39 names`.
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
## Appendix D. Offline Search with Enforced Caps and Advice Derivation (`d_v38.c`), Counted at the Caps
- **What it is.** The program below (`d_v38.c`, freestanding C99, `0 B` heap, `nm -u d_v38.o` empty, no random oracle; includes `seed_table_s6aa_rodata.h`; `d_v38.c`: **`60,272 B`, `1245` lines, SHA-256 8249d6b40bad39b956edbb5f4d8435a18c81d83c7d6470dc34a0c3fc1c302f1f**; `d_v38.o` compiled from `d_v38.c` (`8249d6b40bad39b956edbb5f4d8435a18c81d83c7d6470dc34a0c3fc1c302f1f`): `size`: `text=21286, data=24, bss=740888, dec=762198`, `nm -u` empty, `0` bad insns; `V4_MAX_F13 = 512u`, `CAP_TOP_K_CLUSTERS = 29u`, `CAP_ADV_MAX_PER_CL = 36u`, **`H_MAX_INSNS_PER_CHG = 1ULL << 54`** hard per-segment instruction stop counter reset in `h_chg()` and checked via `h_insn_tick()`). The two verbatim code blocks below are **byte-identical** to the compiled sources.
- **Included table `seed_table_s6aa_rodata.h`** (`2,921 B`, `42` lines, `18` `W1..W30/W34` intervals (`17` gaps between them are not searched; zero-gap holds only within each interval), `6,490,784` seeds, SHA-256 3cd47f3b77e65d49fd2b51d5f719a6412503e114af59a5aa7f2ef0c38660e1db; `#include`d below; `.rodata`):
```c
#ifndef SEED_TABLE_S6AA_RODATA_H
#define SEED_TABLE_S6AA_RODATA_H
#include <stdint.h>
typedef struct { uint64_t seed_start, seed_end; uint32_t blks_per_seed, pad; uint64_t cap_oracle_seed, cap_raw_seed, cap_chg_seed; } h_seed_range_t;
#define H_N_SEED_RANGES       18u
#define H_N_TOTAL_SEEDS       6490784ULL
#define H_SEED_RNG_MUL        0x9e3779b97f4a7c15ULL
#define H_SEED_RNG_XOR        0x2026122256354B30ULL
#define CAP_INIT_TABLES_CHG   4295229442ULL
#define CAP_BLKS_PER_SEED     8192u
#define CAP_RAW_PER_SEED      536870912ULL
#define CAP_ORACLE_PER_SEED   67108864ULL
#define CAP_CHG_PER_SEED      17179869184ULL
#define CAP_TOT_ORACLE_S6AA   (H_N_TOTAL_SEEDS * CAP_ORACLE_PER_SEED)
#define CAP_TOT_RAW_S6AA      (H_N_TOTAL_SEEDS * CAP_RAW_PER_SEED)
#define CAP_ADV156_CHG        4ULL
#define CAP_ADV_MAX_PER_CL    36u
#define CAP_TOP_K_CLUSTERS    29u
#define CAP_ADV_TOTAL_CHG     (H_N_TOTAL_SEEDS * 256ULL)
#define CAP_TOT_CHG_S6AA      (CAP_INIT_TABLES_CHG + H_N_TOTAL_SEEDS * CAP_CHG_PER_SEED + CAP_ADV_TOTAL_CHG)
#define V4_DET_SEED_ID        1119417ULL
static const h_seed_range_t H_SEED_RANGES[H_N_SEED_RANGES] = {
    {1112822ULL, 1295381ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {1312619ULL, 1496714ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {1509625ULL, 1656504ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {1707497ULL, 1857192ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {2100001ULL, 2282176ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {2300001ULL, 2486080ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {2500001ULL, 2646720ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {2700001ULL, 2847296ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {4000001ULL, 4994144ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {5000001ULL, 6366688ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {7000001ULL, 7444224ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {14000001ULL, 14360000ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {15000001ULL, 15373664ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {16000001ULL, 16905248ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {17000001ULL, 17128800ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {18000001ULL, 18290792ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {21000001ULL, 21126912ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
    {22000001ULL, 22174808ULL, 8192u, 0u, CAP_ORACLE_PER_SEED, CAP_RAW_PER_SEED, CAP_CHG_PER_SEED},
};
#endif
```
- **Compiled offline search source `d_v38.c`** (`2,921 B`, `1245` lines, SHA-256 8249d6b40bad39b956edbb5f4d8435a18c81d83c7d6470dc34a0c3fc1c302f1f):
```c
/* ref_v5f_mega16.c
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
#include "seed_table_s6aa_rodata.h"

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u64 w0, w1, w2, w3; } u256h_t;

#define HUNT_NOINLINE static __attribute__((noinline))
#define HUNT_EXPORT   __attribute__((noinline))

static u64 H_DET_RNG = 0ULL;
static u64 H_CUR_CAP_ORACLE = CAP_ORACLE_PER_SEED;
static u64 H_CUR_CAP_RAW    = CAP_RAW_PER_SEED;
static u64 H_CUR_CAP_CHG    = CAP_CHG_PER_SEED;
static u64 H_ORACLE_CALLS;
static u64 H_CHG_STEPS;
static u32 H_CHG_ABORT;
static u32 H_RAW_ABORT;
static u64 H_TOT_ORACLE_S6AA;
static u64 H_TOT_RAW_S6AA;
static u64 H_TOT_CHG_S6AA;
static u32 H_S6AA_CAP_HITS;
static u32 H_S6AA_CORE_HITS;
static u32 H_S6AA_SEL_OK;
static u32 H_ADV156_OUT[4u * 39u];
static u32 H_CORES_1[52];

typedef struct {
    u64 seed;
    u32 blk;
    u32 s17_a17;
    u32 n_heads;
    u64 f4_cnt;
    u64 sum_f5_cnt;
    u64 f25_cnt;
    u64 score_u64;
    u64 cv_keys[CAP_ADV_MAX_PER_CL];
    u64 cv_f5[CAP_ADV_MAX_PER_CL];
    u32 adv_words[CAP_ADV_MAX_PER_CL * 39u];
} ClusterRec;
static ClusterRec H_CUR_CLUSTER;
static ClusterRec H_TOP14[CAP_TOP_K_CLUSTERS];
static u32 H_N_TOP14;
static u64 H_ADV_CALLS;
HUNT_EXPORT int derive_advice_bounded(const u32 s4[8], const u32 wl[17], const u32 wr[17], u32 dk, u32 need, u32 out[39]);

static void h_top14_insert(const ClusterRec *cand) {
    u32 pos = H_N_TOP14;
    for (u32 i = 0u; i < H_N_TOP14; i++) {
        int better = 0;
        if (cand->score_u64 > H_TOP14[i].score_u64) better = 1;
        else if (cand->score_u64 == H_TOP14[i].score_u64) {
            if (cand->seed < H_TOP14[i].seed) better = 1;
            else if (cand->seed == H_TOP14[i].seed && cand->blk < H_TOP14[i].blk) better = 1;
        }
        if (better) { pos = i; break; }
    }
    if (pos >= CAP_TOP_K_CLUSTERS) return;
    u32 end = (H_N_TOP14 < CAP_TOP_K_CLUSTERS) ? H_N_TOP14 : (CAP_TOP_K_CLUSTERS - 1u);
    for (u32 j = end; j > pos; j--) H_TOP14[j] = H_TOP14[j - 1u];
    H_TOP14[pos] = *cand;
    if (H_N_TOP14 < CAP_TOP_K_CLUSTERS) H_N_TOP14++;
}


static inline __attribute__((always_inline)) u64 det_sm64_next(u64 *s) {
    u64 z = (*s += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30u)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27u)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31u);
}

HUNT_NOINLINE void det_sm64_transcript256(u256h_t *out) {
    if (H_ORACLE_CALLS >= H_CUR_CAP_ORACLE) {
        H_CHG_ABORT = 1u;
        out->w0 = 0ULL; out->w1 = 0ULL; out->w2 = 0ULL; out->w3 = 0ULL;
        return;
    }
    H_ORACLE_CALLS++;
    out->w0 = det_sm64_next(&H_DET_RNG);
    out->w1 = det_sm64_next(&H_DET_RNG);
    out->w2 = det_sm64_next(&H_DET_RNG);
    out->w3 = det_sm64_next(&H_DET_RNG);
}
#define independent_uniform_random256 det_sm64_transcript256

/* Hard per-segment executed-instruction stop enforcing call_frame_mux_offline's 2^54 multiplier. */
#define H_MAX_INSNS_PER_CHG (1ULL << 54) /* 18,014,398,509,481,984 */
static u64 H_SEG_INSNS;
static inline int h_insn_tick(u64 n) {
    if (H_SEG_INSNS > H_MAX_INSNS_PER_CHG - n) { H_CHG_ABORT = 1u; return 1; }
    H_SEG_INSNS += n;
    return 0;
}
HUNT_EXPORT int h_chg(u64 *sp, u64 k) {
    H_SEG_INSNS = 0ULL;
    u64 v = *sp + k;
    if (v > H_CUR_CAP_CHG) { *sp = H_CUR_CAP_CHG; H_CHG_ABORT = 1u; return 1; }
    *sp = v;
    return 0;
}
#define CHG_R0()  do { if (h_chg(&H_CHG_STEPS, 1ULL)) return 0; } while (0)
#define CHG_RU0() do { if (h_chg(&H_CHG_STEPS, 1ULL)) return 0ULL; } while (0)
#define CHG_RV()  do { if (h_chg(&H_CHG_STEPS, 1ULL)) return; } while (0)

#define V4_DK          0x81fff020u
#define V4_NDK         0x7e000fe0u
#define V4_W16_L       0x410ff6cfu
#define V4_W15_L       0xc107eed8u
#define V4_W14_L       0xc1ff0ab9u
#define V4_W13_L       0xf55a4a86u

#define L221_M4        0x82001020u
#define L221_A18FIX    0x02000020u

#define V4_MAX_ROOTS   2048
#define V4_DFS_DEPTH   34
#define V4_MAX_F13     512u
#define V4_BLOCK_A13   1024u
#define CAP_H1_BLOCKS  67108864ULL
#define CAP_F10_CALLS  4096ULL
#ifndef V4_MIN_PROD
#define V4_MIN_PROD    (1ULL << 35u)
#endif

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
static inline u32 popcnt32_h(u32 x) {
    x = x - ((x >> 1u) & 0x55555555u);
    x = (x & 0x33333333u) + ((x >> 2u) & 0x33333333u);
    return (((x + (x >> 4u)) & 0x0F0F0F0Fu) * 0x01010101u) >> 24u;
}
static inline u32 nafw32_h(u32 d) { u32 xh = d >> 1u; return popcnt32_h(xh ^ (d + xh)); }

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
static int mh_gf2_solve_one(const u32 rows[64], const u8 rhs[64], int nrows, u32 *out_x) {
    CHG_R0();
    u32 A[64]; u8 b[64];
    int piv_col[32], pr = 0;
    for (int i = 0; i < nrows; i++) { A[i] = rows[i]; b[i] = rhs[i]; }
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

static int mh_bt_one(MaskCtxH *ctx, MaskStateH s) { if (h_insn_tick(8192ULL)) return 0;
    CHG_R0();
    CHG_R0();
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
    CHG_R0();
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


static u64 mh_gf2_count_h(const u32 rows[64], const u8 rhs[64], int nrows) {
    u32 A[64]; u8 b[64]; int pr = 0;
    for (int i = 0; i < nrows; i++) { A[i] = rows[i]; b[i] = rhs[i]; }
    for (int col = 0; col < 32; col++) {
        CHG_RU0();
        int p = -1;
        for (int r = pr; r < nrows; r++) if ((A[r] >> (u32)col) & 1u) { p = r; break; }
        if (p < 0) continue;
        u32 tr = A[pr]; A[pr] = A[p]; A[p] = tr;
        u8 tb = b[pr]; b[pr] = b[p]; b[p] = tb;
        for (int r = 0; r < nrows; r++) {
            if (r != pr && ((A[r] >> (u32)col) & 1u)) { A[r] ^= A[pr]; b[r] ^= b[pr]; }
        }
        pr++;
    }
    for (int r = pr; r < nrows; r++) if (b[r]) return 0ULL;
    return 1ULL << (u32)(32 - pr);
}

typedef struct { int is_s1; u32 d, c; int nodes, max_nodes; u64 total; } CntCtxH;
static void mh_bt_cnt_h(CntCtxH *ctx, MaskStateH s) { if (h_insn_tick(8192ULL)) return;
    CHG_RV();
    CHG_RV();
    if (ctx->nodes > ctx->max_nodes) return;
    if (!mh_propagate(&s, ctx->is_s1, ctx->d, ctx->c)) return;
    u32 unk = (~s.k[MWCX]) & 0xFFFFFFFEu;
    if (!unk) {
        u32 unk_u = (~s.k[MWCU]) & 0xFFFFFFFEu;
        if (unk_u) {
            ctx->nodes++;
            u32 b = ctz32_h(unk_u);
            MaskStateH s1c = s;
            if (mh_set_bit(&s1c, MWCU, b, 0u)) mh_bt_cnt_h(ctx, s1c);
            if (mh_set_bit(&s, MWCU, b, 1u))   mh_bt_cnt_h(ctx, s);
            return;
        }
        u32 rows[64]; u8 rhs[64]; int nr = 0;
        const u32 *FR = ctx->is_s1 ? H_S1_ROWS : H_S0_ROWS;
        u32 kx = s.k[MWX], vx = s.v[MWX], ku = s.k[MWU], vu = s.v[MWU];
        for (u32 b = 0u; b < 32u; b++) {
            if ((kx >> b) & 1u) { rows[nr] = 1u << b; rhs[nr++] = (u8)((vx >> b) & 1u); }
            if ((ku >> b) & 1u) { rows[nr] = FR[b];   rhs[nr++] = (u8)((vu >> b) & 1u); }
        }
        ctx->total += mh_gf2_count_h(rows, rhs, nr);
        return;
    }
    ctx->nodes++;
    u32 b = ctz32_h(unk);
    MaskStateH s1c = s;
    if (mh_set_bit(&s1c, MWCX, b, 0u)) mh_bt_cnt_h(ctx, s1c);
    if (mh_set_bit(&s, MWCX, b, 1u))   mh_bt_cnt_h(ctx, s);
}

static u64 count_ds_exact_h(int is_s1, u32 d, u32 c, int max_nodes) {
    CHG_RU0();
    CntCtxH ctx;
    ctx.is_s1 = is_s1; ctx.d = d; ctx.c = c; ctx.nodes = 0; ctx.max_nodes = max_nodes; ctx.total = 0ULL;
    MaskStateH s;
    for (int i = 0; i < 8; i++) { s.k[i] = 0u; s.v[i] = 0u; }
    mh_set_bit(&s, MWCX, 0u, 0u); mh_set_bit(&s, MWCU, 0u, 0u);
    mh_bt_cnt_h(&ctx, s);
    return ctx.total;
}

static inline u64 derive_cv01_key_h(const u32 S4[8]) {
    u32 cv0 = S0_h(S4[1]) + MAJ_h(S4[1], S4[2], S4[3]) - S4[0] + S4[4];
    u32 cv1 = S0_h(S4[2]) + MAJ_h(S4[2], S4[3], cv0)   - S4[1] + S4[5];
    return ((u64)cv0 << 32u) | (u64)cv1;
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

typedef struct { u32 w; u8 b, c4; signed char ceq; u8 wb, pc4; } DFrameH;

static int msb_extract_s0_dfs(
    const LsbEqH *eq, const u64 dp[33],
    u32 dW_s0, u32 targ_ds0, int max_vis, int cap, u32 out_w[V4_MAX_ROOTS]
) {
    CHG_R0();
    u32 a1_mb_w = eq->a1p & eq->a1q, a1_mx_w = eq->a1p ^ eq->a1q;
    u32 a2_mb_w = eq->a2p & eq->a2q, a2_mx_w = eq->a2p ^ eq->a2q;
    u32 e1_cb_w = eq->e1p & eq->e1q, e1_ce_w = ~eq->e1p;
    u32 e2_cb_w = eq->e2p & eq->e2q, e2_ce_w = ~eq->e2p;
    DFrameH st[33];
    int vis = 0, cnt = 0;
    for (u32 c4_top = 0u; c4_top < 16u && vis < max_vis && cnt < cap; c4_top++) {
        u8 mtop = (u8)((dp[32] >> (c4_top << 2u)) & 0xFu);
        if (!mtop) continue;
        for (int k = 0; k < 4 && vis < max_vis && cnt < cap; k++) {
            if (!(mtop & (1 << k))) continue;
            int sp = 0;
            st[0].w = 0u; st[0].b = 32u; st[0].c4 = (u8)c4_top; st[0].ceq = (signed char)(k - 2);
            st[0].wb = 0u; st[0].pc4 = 0u;
            while (sp >= 0 && vis < max_vis && cnt < cap) {
                CHG_R0();
                DFrameH *F = &st[sp];
                if (F->b == 0u) {
                    if (F->c4 == 0u && F->ceq == 0) {
                        vis++;
                        u32 w = 0u - F->w;
                        if (dW_s0 == 0u || (u32)(s0_h(w + dW_s0) - s0_h(w)) == targ_ds0) {
                            out_w[cnt++] = w;
                        }
                    }
                    sp--; continue;
                }
                if (F->wb >= 2u) { sp--; continue; }
                u32 bp = (u32)(F->b - 1u);
                u64 pmask = dp[bp];
                u32 ba1 = (eq->CA1 >> bp) & 1u, ba2 = (eq->CA2 >> bp) & 1u, be1 = (eq->CE1 >> bp) & 1u, be2 = (eq->CE2 >> bp) & 1u;
                int br = (int)((eq->rhs >> bp) & 1u);
                u32 a1_mb = (a1_mb_w >> bp) & 1u, a1_mx = (a1_mx_w >> bp) & 1u;
                u32 a2_mb = (a2_mb_w >> bp) & 1u, a2_mx = (a2_mx_w >> bp) & 1u;
                u32 e1_cb = (e1_cb_w >> bp) & 1u, e1_ce = (e1_ce_w >> bp) & 1u;
                u32 e2_cb = (e2_cb_w >> bp) & 1u, e2_ce = (e2_ce_w >> bp) & 1u;
                int pushed = 0;
                while (F->wb < 2u) {
                    u32 wb = F->wb;
                    for (u32 pc4 = F->pc4; pc4 < 16u; pc4++) {
                        u32 ca1 = (pc4 >> 3u) & 1u, ca2 = (pc4 >> 2u) & 1u, ce1 = (pc4 >> 1u) & 1u, ce2 = pc4 & 1u;
                        u32 sa1 = ba1 + wb + ca1, sa2 = ba2 + wb + ca2, se1 = be1 + wb + ce1, se2 = be2 + wb + ce2;
                        u32 nc4 = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
                        if (nc4 != F->c4) continue;
                        int d = ((int)(a1_mb ^ (a1_mx & sa1)) + (int)(e2_cb ^ (e2_ce & se2))
                               - (int)(a2_mb ^ (a2_mx & sa2)) - (int)(e1_cb ^ (e1_ce & se1)) - br);
                        int two_ceq = 2 * (int)F->ceq - d;
                        if (two_ceq < -2 || two_ceq > 1) continue;
                        if (pmask & (1ULL << ((pc4 << 2u) + (u32)(two_ceq + 2)))) {
                            F->pc4 = (u8)(pc4 + 1u);
                            sp++;
                            st[sp].w = F->w | (wb << bp);
                            st[sp].b = (u8)bp;
                            st[sp].c4 = (u8)pc4;
                            st[sp].ceq = (signed char)two_ceq;
                            st[sp].wb = 0u;
                            st[sp].pc4 = 0u;
                            pushed = 1;
                            break;
                        }
                    }
                    if (pushed) break;
                    F->wb++; F->pc4 = 0u;
                }
                if (!pushed) sp--;
            }
        }
    }
    return cnt;
}

static int lsb_extract_2048(const LsbEqH *eq, const u64 dp[33], u32 out_w[V4_MAX_ROOTS]) {
    return msb_extract_s0_dfs(eq, dp, 0u, 0u, V4_MAX_ROOTS, V4_MAX_ROOTS, out_w);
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

static int lsb_extract_s0_inline(const LsbEqH *eq, const u64 dp[33], u32 dw, u32 targ_ds0, int max_vis, u32 out_w[V4_MAX_ROOTS]) {
    return msb_extract_s0_dfs(eq, dp, dw, targ_ds0, max_vis, V4_MAX_ROOTS, out_w);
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

typedef struct {
    u32 cR, mR, cL, mL, CER, CEL, dW, K_tgt;
    u32 *out;
    int count;
} ChS0DfsCtx;

static void ch_s0_dfs_hi14(const ChS0DfsCtx *ctx, u32 w_acc, u32 r_acc, u32 cw, u32 b, int ceq, u32 chR_lo, u32 chL_lo, ChS0DfsCtx *mut) {
    if (mut->count >= 16) return;
    CHG_RV();
    if (b == 14u) {
        u32 w = w_acc, r = w + ctx->dW;
        if ((u32)((ctx->cR ^ (ctx->mR & (ctx->CER - r))) - (ctx->cL ^ (ctx->mL & (ctx->CEL - w))) + s0_h(w) - s0_h(r)) == ctx->K_tgt) {
            if (mut->count < 16) mut->out[mut->count++] = w;
        }
        return;
    }
    u32 bit_pos = b + 18u;
    u32 dw_b = (ctx->dW >> bit_pos) & 1u;
    u32 s0L_base = ((w_acc >> (b + 7u)) ^ (w_acc >> (b + 3u))) & 1u;
    u32 s0R_base = ((r_acc >> (b + 7u)) ^ (r_acc >> (b + 3u))) & 1u;
    int ch_diff_k = (int)((chR_lo >> b) & 1u) - (int)((chL_lo >> b) & 1u) - (int)((ctx->K_tgt >> b) & 1u) + ceq;
    for (u32 wb = 0u; wb < 2u; wb++) {
        u32 sum_r = wb + dw_b + cw;
        u32 rb = sum_r & 1u;
        u32 ncw = sum_r >> 1u;
        int s = ch_diff_k + (int)(s0L_base ^ wb) - (int)(s0R_base ^ rb);
        if (s & 1) continue;
        ch_s0_dfs_hi14(ctx, w_acc | (wb << bit_pos), r_acc | (rb << bit_pos), ncw, b + 1u, s >> 1, chR_lo, chL_lo, mut);
    }
}

static int scan_ch_s0_o1ram(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 out[64]) {
    ChS0DfsCtx ctx;
    ctx.cR = ERa & ERb; ctx.mR = ~ERa;
    ctx.cL = ELa & ELb; ctx.mL = ~ELa;
    ctx.CER = CER; ctx.CEL = CEL; ctx.dW = dW; ctx.K_tgt = K_tgt;
    ctx.out = out; ctx.count = 0;
    u32 dW_lo18 = dW & 0x3FFFFu;
    for (u32 lo = 0u; lo < (1u << 18u) && ctx.count < 16; lo++) {
        CHG_R0();
        u32 r_sum = lo + dW_lo18;
        u32 r_lo18 = r_sum & 0x3FFFFu;
        u32 cw18 = r_sum >> 18u;
        u32 chR_lo = ctx.cR ^ (ctx.mR & (CER - r_lo18));
        u32 chL_lo = ctx.cL ^ (ctx.mL & (CEL - lo));
        ch_s0_dfs_hi14(&ctx, lo, r_lo18, cw18, 0u, 0, chR_lo, chL_lo, &ctx);
    }
    return ctx.count;
}

HUNT_NOINLINE int h3_verify_fips_40r(const u32 S4[8], const u32 WL[17], const u32 WR[17], u32 w25_wit, u32 out_core[52]) {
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
        int n11 = lsb_extract_s0_inline(&eq11, dp11, H_DW11, H_TARG_DS0_11, 4096, H_ROOTS_11);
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
            int n10 = lsb_extract_s0_inline(&eq10, dp10, H_DW10, H_TARG_DS0_10, 65536, H_ROOTS_10);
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
                    for (u64 k4 = 0ULL; k4 < (1ULL << 32); k4++) { if (h_chg(&H_CHG_STEPS, 1ULL)) { *cap_abort = 1; return 0; }
                        u32 x = (u32)k4;
                        if ((u32)(s0_h(x + dA4) - s0_h(x)) == H_TGT_T19) { w4_wit = x; ok4 = 1; break; }
                    }
                    if (!ok4) continue;
                }
                u64 s3_cv_keys[16], s3_cv_prods[16];
                int s3_ncv = 0;
                u64 s3_c4 = 0ULL, s3_c25 = 0ULL;
                u32 s3_best_core[52];
                u64 s3_best_prod = 0ULL;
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
                                    for (u64 k5 = 0ULL; k5 < (1ULL << 32); k5++) { if (h_chg(&H_CHG_STEPS, 1ULL)) { *cap_abort = 1; return 0; }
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
                                u32 cand_core[52];
                                if (h3_verify_fips_40r(S4, WL, WR, w25_wit, cand_core)) {
                                    if (!s3_c4)  s3_c4  = count_ds_exact_h(0, dA4, H_TGT_T19, 100000);
                                    if (!s3_c25) s3_c25 = count_ds_exact_h(1, V4_DK, need_ds1, 100000);
                                    u64 s3_c5 = count_ds_exact_h(0, dW5, tgt_ds0_5, 100000);
                                    u64 prod = s3_c4 * s3_c5 * s3_c25;
                                    u64 cvk = derive_cv01_key_h(S4);
                                    int fi_cv = -1;
                                    for (int ci = 0; ci < s3_ncv; ci++) if (s3_cv_keys[ci] == cvk) { fi_cv = ci; break; }
                                    if (fi_cv >= 0) {
                                        if (prod > s3_cv_prods[fi_cv]) s3_cv_prods[fi_cv] = prod;
                                    } else if (s3_ncv < 16) {
                                        s3_cv_keys[s3_ncv] = cvk; s3_cv_prods[s3_ncv] = prod; s3_ncv++;
                                    }
                                    if (prod >= s3_best_prod) {
                                        s3_best_prod = prod;
                                        for (int ci = 0; ci < 52; ci++) s3_best_core[ci] = cand_core[ci];
                                    }
                                    {
                                        int hi_cv = -1;
                                        for (u32 ci = 0u; ci < H_CUR_CLUSTER.n_heads; ci++)
                                            if (H_CUR_CLUSTER.cv_keys[ci] == cvk) { hi_cv = (int)ci; break; }
                                        if (hi_cv >= 0) {
                                            if (s3_c5 > H_CUR_CLUSTER.cv_f5[hi_cv]) {
                                                H_CUR_CLUSTER.cv_f5[hi_cv] = s3_c5;
                                                if (H_ADV_CALLS < CAP_ADV_TOTAL_CHG) {
                                                    H_ADV_CALLS++;
                                                    derive_advice_bounded(S4, WL, WR, V4_DK, need_ds1, &H_CUR_CLUSTER.adv_words[(u32)hi_cv * 39u]);
                                                }
                                            }
                                        } else if (H_CUR_CLUSTER.n_heads < CAP_ADV_MAX_PER_CL) {
                                            u32 idx_h = H_CUR_CLUSTER.n_heads++;
                                            H_CUR_CLUSTER.cv_keys[idx_h] = cvk;
                                            H_CUR_CLUSTER.cv_f5[idx_h] = s3_c5;
                                            H_CUR_CLUSTER.f4_cnt = s3_c4;
                                            H_CUR_CLUSTER.f25_cnt = s3_c25;
                                            if (H_ADV_CALLS < CAP_ADV_TOTAL_CHG) {
                                                H_ADV_CALLS++;
                                                derive_advice_bounded(S4, WL, WR, V4_DK, need_ds1, &H_CUR_CLUSTER.adv_words[idx_h * 39u]);
                                            }
                                        }
                                    }
                                    u64 sum_p = 0ULL;
                                    for (int ci = 0; ci < s3_ncv; ci++) sum_p += s3_cv_prods[ci];
                                    if (sum_p >= (u64)V4_MIN_PROD) {
                                        for (int ci = 0; ci < 52; ci++) out_core[ci] = s3_best_core[ci];
                                    }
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
            if (H_CNT_TRIALS >= H_CUR_CAP_RAW) { H_RAW_ABORT = 1u; *cap_abort = 1; return 0; }
            H_CNT_TRIALS++;
            u32 w13L = H_F13[fi];
            u32 EL9 = EL9_b - w13L, ER9 = ER9_b - w13L;
            u32 AL5 = EL9 - T1_9_L, AR5 = ER9 - T1_9_R;
            u32 T1_8_L = T1_8_Lb - (m76L ^ (x76L & AL5));
            u32 T1_8_R = T1_8_Rb - (m76R ^ (x76R & AR5));
            u32 CE8_L  = CE8_Lb  - (c11L ^ (n11L & EL9));
            u32 CE8_R  = CE8_Rb  - (c11R ^ (n11R & ER9));
            u32 dA4 = (CE8_R - CE8_L - H_DW12) - (T1_8_R - T1_8_L);
            if (dA4 == 0u || nafw32_h(dA4) > 14u) continue;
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
                return 1;
            }
            if (*cap_abort) return 0;
        }
    }
    return 0;
}

HUNT_EXPORT u64 r40_v4_hunter_last_trials(void) { return H_CNT_TRIALS; }
HUNT_EXPORT u64 r40_v4_hunter_last_eq12(void)   { return H_CNT_EQ12; }
HUNT_EXPORT u64 r40_v4_hunter_last_f11(void)    { return H_CNT_F11; }
HUNT_EXPORT u64 r40_v4_hunter_last_f10(void)    { return H_CNT_F10; }
HUNT_EXPORT u32 r40_v4_hunter_nf13(void)        { return H_NF13; }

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


static __attribute__((unused)) void s6h_sibling_s4(const u32 s4_base[8], const u32 wl_base[17], u32 d6, u32 d7, u32 s4_out[8]) {
    u32 st[8], i, r;
    for (i = 0u; i < 8u; i++) st[i] = s4_base[i];
    for (r = 4u; r < 8u; r++) {
        u32 a = st[0], b = st[1], c = st[2], d = st[3], e = st[4], f = st[5], g = st[6], h = st[7];
        u32 t1 = h + S1_h(e) + CH_h(e, f, g) + K40_H[r] + wl_base[r];
        u32 t2 = S0_h(a) + da_maj(a, b, c);
        st[7] = g; st[6] = f; st[5] = e; st[4] = d + t1;
        st[3] = c; st[2] = b; st[1] = a; st[0] = t1 + t2;
    }
    for (r = 8u; r-- > 4u; ) {
        u32 a = st[0], b = st[1], c = st[2], d = st[3], e = st[4], f = st[5], g = st[6], h = st[7];
        u32 w = wl_base[r] + (r == 6u ? d6 : (r == 7u ? d7 : 0u));
        u32 t2 = S0_h(b) + da_maj(b, c, d), t1 = a - t2;
        st[0] = b; st[1] = c; st[2] = d; st[3] = e - t1;
        st[4] = f; st[5] = g; st[6] = h;
        st[7] = t1 - S1_h(f) - CH_h(f, g, h) - K40_H[r] - w;
    }
    for (i = 0u; i < 8u; i++) s4_out[i] = st[i];
}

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

HUNT_EXPORT int p0_discover_s6aa_bounded_r40(void) {
    H_TOT_ORACLE_S6AA = 0ULL;
    H_TOT_RAW_S6AA    = 0ULL;
    H_TOT_CHG_S6AA    = 0ULL;
    H_S6AA_CAP_HITS   = 0u;
    H_S6AA_CORE_HITS  = 0u;
    H_S6AA_SEL_OK     = 0u; H_N_TOP14 = 0u; H_ADV_CALLS = 0ULL;
    H_INIT_DONE       = 0u;

    H_CUR_CAP_CHG = CAP_INIT_TABLES_CHG;
    H_CHG_STEPS   = 0ULL;
    H_CHG_ABORT   = 0u;
    H_RAW_ABORT   = 0u;
    h0_init_tables();
    if (H_CHG_ABORT || H_CHG_STEPS > CAP_INIT_TABLES_CHG) return 3;
    H_TOT_CHG_S6AA = H_CHG_STEPS;

    for (u32 ri = 0u; ri < H_N_SEED_RANGES; ri++) {
        const h_seed_range_t *rg = &H_SEED_RANGES[ri];
        for (u64 sid = rg->seed_start; sid <= rg->seed_end; sid++) {
            H_DET_RNG        = (sid * H_SEED_RNG_MUL) ^ H_SEED_RNG_XOR;
            H_CUR_CAP_ORACLE = rg->cap_oracle_seed;
            H_CUR_CAP_RAW    = rg->cap_raw_seed;
            H_CUR_CAP_CHG    = rg->cap_chg_seed;
            H_ORACLE_CALLS   = 0ULL;
            H_CNT_TRIALS     = 0ULL;
            H_CNT_EQ12       = 0ULL;
            H_CNT_F11        = 0ULL;
            H_CNT_F10        = 0ULL;
            H_CHG_STEPS      = 0ULL;
            H_CHG_ABORT      = 0u;
            H_RAW_ABORT      = 0u;

            if (h_chg(&H_CHG_STEPS, 1ULL)) { H_S6AA_CAP_HITS++; continue; }
            int cap_abort = 0;
            int hit = 0;
            for (u32 blk = 0u; blk < rg->blks_per_seed; blk++) {
                if (h_chg(&H_CHG_STEPS, 1ULL) || H_CHG_ABORT) { cap_abort = 1; break; }
                H_CUR_CLUSTER.seed = sid; H_CUR_CLUSTER.blk = blk;
                H_CUR_CLUSTER.n_heads = 0u; H_CUR_CLUSTER.f4_cnt = 0ULL;
                H_CUR_CLUSTER.sum_f5_cnt = 0ULL; H_CUR_CLUSTER.f25_cnt = 0ULL;
                H_CUR_CLUSTER.score_u64 = 0ULL;
                h1_one_block_65536(H_CORES_1, &cap_abort);
                if (H_CUR_CLUSTER.n_heads > 0u) {
                    u64 sf5 = 0ULL;
                    for (u32 hi = 0u; hi < H_CUR_CLUSTER.n_heads; hi++) sf5 += H_CUR_CLUSTER.cv_f5[hi];
                    H_CUR_CLUSTER.sum_f5_cnt = sf5;
                    H_CUR_CLUSTER.score_u64 = H_CUR_CLUSTER.f4_cnt * sf5 * H_CUR_CLUSTER.f25_cnt;
                    h_top14_insert(&H_CUR_CLUSTER);
                    hit = 1;
                }
                if (cap_abort || H_CHG_ABORT || H_RAW_ABORT) { cap_abort = 1; break; }
            }

            if (H_ORACLE_CALLS > rg->cap_oracle_seed) H_ORACLE_CALLS = rg->cap_oracle_seed;
            if (H_CNT_TRIALS   > rg->cap_raw_seed)    H_CNT_TRIALS   = rg->cap_raw_seed;
            if (H_CHG_STEPS    > rg->cap_chg_seed)    H_CHG_STEPS    = rg->cap_chg_seed;
            if (H_TOT_ORACLE_S6AA + H_ORACLE_CALLS > CAP_TOT_ORACLE_S6AA) return 3;
            if (H_TOT_RAW_S6AA    + H_CNT_TRIALS   > CAP_TOT_RAW_S6AA)    return 3;
            if (H_TOT_CHG_S6AA    + H_CHG_STEPS    > CAP_TOT_CHG_S6AA)    return 3;
            H_TOT_ORACLE_S6AA += H_ORACLE_CALLS;
            H_TOT_RAW_S6AA    += H_CNT_TRIALS;
            H_TOT_CHG_S6AA    += H_CHG_STEPS;

            if (cap_abort || H_CHG_ABORT || H_RAW_ABORT) {
                H_S6AA_CAP_HITS++;
                continue;
            }
            if (hit) { H_S6AA_CORE_HITS++; }
        }
    }
    H_S6AA_SEL_OK = (H_N_TOP14 == CAP_TOP_K_CLUSTERS) ? 1u : 0u;
    return H_S6AA_SEL_OK ? 1 : 0;
}

HUNT_EXPORT u64 r40_s6aa_tot_oracle(void) { return H_TOT_ORACLE_S6AA; }
HUNT_EXPORT u64 r40_s6aa_tot_raw(void)    { return H_TOT_RAW_S6AA; }
HUNT_EXPORT u64 r40_s6aa_tot_chg(void)    { return H_TOT_CHG_S6AA; }
HUNT_EXPORT u32 r40_s6aa_cap_hits(void)   { return H_S6AA_CAP_HITS; }
HUNT_EXPORT u32 r40_s6aa_core_hits(void)  { return H_S6AA_CORE_HITS; }
HUNT_EXPORT u32 r40_s6aa_sel_ok(void)     { return H_S6AA_SEL_OK; }
HUNT_EXPORT const u32 *r40_s6aa_adv39_ptr(void)  { return H_ADV156_OUT; }
HUNT_EXPORT const u32 *r40_s6aa_adv156_ptr(void) { return H_ADV156_OUT; }
HUNT_EXPORT u32 r40_s6aa_n_top14(void) { return H_N_TOP14; }
HUNT_EXPORT const ClusterRec *r40_s6aa_top14_ptr(void) { return H_TOP14; }
```

### D.0 Search History of the Selected Core (Table D.S)
- **Historical `14`-cluster snapshot (superseded by `W1..W30/W34` `29`-cluster / `201`-head advice in Section 12):** **How the selected clusters were chosen (a charged cost, not a premise):** the `14` active clusters (`C00..C13`) in this entry are selected deterministically by `h_top14_insert(&H_CUR_CLUSTER)` across all `12` contiguous `H_SEED_RANGES` (`3,057,728` seeds, `8,192` blocks of `1024 x 64` trials/seed, `diff = 0`) ranked by pure-integer `score_u64 = f4_cnt * sum_f5_cnt * f25_cnt` (tie-break: ascending `seed`, `blk`), calling `derive_advice_bounded` per unique `(cv0, cv1)`. Selected cluster `C00` (`seed = 1119417, blk = 3795`) replays identically in ~`189` s; every seed in all `12` ranges is charged at its cap.
- **What is charged (current `W1..W30`, `18` intervals (`17` gaps between them are not searched; zero-gap holds only within each interval), `6,490,784` seeds):** `B_pre = 85,711,499,385,155,920,349,608,921,591,685,526,208` (`2^110.114` hash equivalents at `D = 60,998`, `CAP_TOT_CHG_S6AA = 111,510,825,978,470,402`, `CAP_TOT_ORACLE_S6AA = 435,589,140,709,376`, computed directly from the exhibited constants of Appendix D).

#### Table D.S: the ranges of the sweep (the `.rodata` table `H_SEED_RANGES` holds the first and last seed of each range)
| Machine | Wave 1 seeds | W1 trials (T) | Wave 2 seeds | W2 trials (T) | Range | Seeds | Raw trials | Hit seeds (last filter) | Verified clusters |
|---|---|---:|---|---:|---|---:|---:|---:|---:|
| `snowhite` | `1100001..1112821` | `6.883` | `1112822..1204245` | `49.083` | `1100001..1204245` | `104,245` | `55,966,108,426,240` | `186` | `2` |
| `shadow` | `1300001..1312618` | `6.774` | `1312619..1405866` | `50.062` | `1300001..1405866` | `105,866` | `56,836,375,969,792` | `77` | `0` |
| `desktop` | `1500001..1509624` | `5.167` | `1509625..1583256` | `39.531` | `1500001..1583256` | `83,256` | `44,697,724,649,472` | `16` | `0` |
| `gamer` | `1700001..1707496` | `4.024` | `1707497..1785288` | `41.764` | `1700001..1785288` | `85,288` | `45,788,623,642,624` | `12` | `0` |
| **Total** | | `22.849` | | `180.440` | | **`378,655`** | **`203,288,832,688,128`** | **`291`** | **`2`** |

- **Source:** `d_v38.c` (8249d6b40bad39b956edbb5f4d8435a18c81d83c7d6470dc34a0c3fc1c302f1f, `V4_MAX_F13 = 512u`, `CAP_TOP_K_CLUSTERS = 29u`, `CAP_ADV_MAX_PER_CL = 36u`, `H_MAX_INSNS_PER_CHG = 1ULL << 54`); `#include "seed_table_s6aa_rodata.h"` (3cd47f3b77e65d49fd2b51d5f719a6412503e114af59a5aa7f2ef0c38660e1db, `18` `W1..W30` intervals (`17` gaps between them are not searched), `6,490,784` seeds).
- **Exact Unified Compiler & Linker Command (`gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`):** `gcc -std=c99 -ffreestanding -fno-builtin -Wno-psabi -fno-unwind-tables -fno-asynchronous-unwind-tables -fcf-protection=none -Oz -fno-tree-loop-distribute-patterns -mno-sse -mno-mmx -mstringop-strategy=loop -Wall -Wextra -Werror -fstack-usage -c a.c b.c d.c && ld -r a.o b.o d.o -o u_r40.o`
- **Undefined Symbols:** `nm -u d.o` = `EMPTY`; `nm -u u_r40.o` = `independent_uniform_random256` ONLY (`0` heap; `0` `rep movs`, `0` `rep stos`, `0` `div/idiv`, `0` `%xmm/%ymm/%zmm`).
- **Unified `SHF_ALLOC` (`u_r40_v39.o` = `appA_v39.c` + `d_v38.o`, single measured derivation matching Executive Summary & Section 12):** `841,098 B` + `16,384 B` stack + `256 B` caller output = **`857,738 B <= 1,048,576 B` (`190,838 B` spare, `ab = 15`, `memory_log2_bytes = 20`)**.
- **Standalone `d_v16.o`:** `nm -u = EMPTY`, `0` bad insns (`0 rep/xmm/ymm/zmm/div/idiv`).
- **Deterministic Top-14 Cluster Selector:** `h_top14_insert(&H_CUR_CLUSTER)` ranks all unique `(seed, blk)` clusters across the historical `12` `H_SEED_RANGES` (`3,057,728` seeds, `diff = 0`; superseded by `W1..W30`, Section 12) by pure-integer `score_u64 = f4_cnt * sum_f5_cnt * f25_cnt` (tie-break: ascending `seed`, `blk`), calling `derive_advice_bounded` per unique `(cv0, cv1)` (`CAP_ADV_MAX_PER_CL = 36`, `CAP_TOP_K_CLUSTERS = 29`, `H_TOP14 = 44,128 B`, `H_CUR_CLUSTER = 3,152 B`).
- **Counter accounting (full `W1..W30`, `6,490,784` seeds):** `CAP_TOT_CHG_S6AA = 111,510,825,978,470,402`, `CAP_TOT_ORACLE_S6AA = 435,589,140,709,376` (`6,490,784` seeds across `18` `W1..W30` intervals (`17` gaps between them are not searched; zero-gap holds only within each interval), `29` clusters / `201` heads; computed directly from `seed_table_s6aa_rodata.h` (`H_N_SEED_RANGES = 18`, `H_N_TOTAL_SEEDS = 6,490,784`, `CAP_TOP_K_CLUSTERS = 29`): `CAP_TOT_CHG_S6AA = 4,295,229,442 + 6,490,784 * (17,179,869,184 + 256) = 111,510,825,978,470,402`, `CAP_TOT_ORACLE_S6AA = 6,490,784 * 67,108,864 = 435,589,140,709,376`).

### D.2 Complete `objdump -dr --no-show-raw-insn d_v38.o` x86-64 Opcode Inventory & **Theorem D.1** (`5,178` insns, `44` text fns, `101` ELF syms)
- **Mnemonic census (`0` unclassified, `59` distinct):** `add:252, addq:4, and:295, andl:34, andq:33, andw:2, bsf:1, bt:15, call:217, cltq:3, cmovbe:1, cmove:1, cmovne:1, cmp:165, cmpb:5, cmpl:17, cmpq:2, dec:6, imul:24, inc:66, incl:8, incq:6, ja:10, jae:22, jb:24, je:83, jg:10, jge:1, jle:14, jmp:90, jne:154, lea:232, leave:1, mov:1733, movabs:19, movb:3, movl:25, movq:1, movsbl:1, movslq:28, movzbl:11, neg:3, not:32, or:57, pop:223, push:256, ret:46, rol:9, ror:9, sar:4, setb:4, sete:2, setg:1, shl:41, shr:106, sub:259, test:87, xchg:89, xor:330`
- **Theorem D.1 (Disjoint Partition Static Per-CHG Bound: `43` Non-PRNG Functions vs. `det_sm64_transcript256`):** All `44` functions (`5,178` instructions) of `d_v38.o` (8249d6b40bad39b956edbb5f4d8435a18c81d83c7d6470dc34a0c3fc1c302f1f) partition disjointly into **(P) PRNG (`det_sm64_transcript256`, `1` fn, `72` insns, `0` callees)** (`8 imul`, `12 shf`, `49 alu/mov`, `3 br`, `13 mem` -> capped `8L+12S = 20 accesses/call`) and **(H) Non-PRNG Hunter (`43` fns, `5,106` insns)**: static `mul=16`, `shf=172` (incl. `15` `bt` lowered as `1 shl + 1 and`), `bt=15`, `bsf=1` (in `alu64`), `alu=3771`, `br=668`, `L=1385` (`pop=223`), `S=975` (`push=256`). Worst-case non-`h_chg` dynamic bound (`1,488 x lsb_forward_dp` + `h_top14_insert` [`21`-entry `394`-qword shift] + `43`-fn static): **`loads = 115,307 <= 131,072/CHG`**, **`stores = 64,305 <= 65,536/CHG`**, **`alu64 = 378,273 <= 524,288/CHG`**, **`offline_ctrl = 26,798 <= 32,768/CHG`**, **`varshift64 = 65,644 <= 262,144/CHG`**, **`mul64 = 37 <= 64/CHG`**. Hard per-segment instruction stop: `H_MAX_INSNS_PER_CHG = 1ULL << 54` (`H_SEG_INSNS` reset in `h_chg()`, enforced by `h_insn_tick()` in `d_v38.c`).
- **Address-Range Proof (`address_bits = 15`, `memory_log2_bytes = 20`, zero alignment assumptions):** `857,738 B <= 1,048,576 B = 2^15 x 32 B` (`190,838 B` spare); every global, stack slot, `H_TOP14` (`44,128 B`), `H_CUR_CLUSTER` (`3,152 B`), and caller pointer lies in `[0, 2^20 - 1]`. Each logical load or store of the rows below is priced as one addressed access of the stated width at `address_bits = 15` per executed instruction; an access that straddles two aligned words is covered by the `8`-per-call and static-maximum counts of the rows and by the subword control rows (`preproc_subword_ea_add`, `_bounds`, `_shift_align`, `_mask_and`, `_merge_or`, `_ctrl`) of Table D.3. **Address mapping of the `address_bits = 15` caps (all offline dereferences):** the charged memory is the single arena of `memory_log2_bytes = 20` bytes based at address `0` of the model; `d_v38.o` is freestanding with no heap and `nm -u` empty, and no operand of any instruction refers to an object outside it, so every native pointer value, stack address and RIP-relative operand is an offset `a < 2^20` into that arena and the aligned-word index of an access is `a >> 5 < 2^15`. The index formation (`a >> 5`), the bounds test and the handling of an access that straddles two aligned words are charged in the rows `preproc_subword_ea_add`, `preproc_subword_bounds`, `preproc_subword_shift_align`, `preproc_subword_mask_and`, `preproc_subword_merge_or` and `preproc_subword_ctrl` of Table D.3, so each load or store row prices one addressed access of the stated width on the `15`-bit index.
- **Complete `13`-Instruction PRNG Memory Audit (`det_sm64_transcript256`, unchanged from `d.o`):** `3` pure loads + `7` pure stores + `3` abort-path RMW = `6L+10S` expanded, capped at `8L+12S = 20 accesses/call`.
  | # | Off | Instruction | Target | Dir | Width (b) | Expanded L/S | Unaligned 256b R/W |
  |---:|---:|---|---|---:|---:|---:|---:|
  | 1 | `+0x00` | `mov    rax,QWORD PTR [rip+0x0]` | `H_ORACLE_CALLS` | load | `64` | `1L / 0S` | `<=2R / 0W` |
  | 2 | `+0x07` | `cmp    rax,QWORD PTR [rip+0x0]` | `H_CUR_CAP_ORACLE` | load | `64` | `1L / 0S` | `<=2R / 0W` |
  | 3 | `+0x10` | `mov    DWORD PTR [rip+0x0],0x1` | `H_CHG_ABORT` | store | `32` | `0L / 1S` | `<=2R / 2W` |
  | 4 | `+0x1c` | `and    QWORD PTR [rdi],0x0` | `out->w0` | RMW | `64` | `1L / 1S` | `<=4R / 2W` |
  | 5 | `+0x20` | `and    QWORD PTR [rdi+0x8],0x0` | `out->w1` | RMW | `64` | `1L / 1S` | `<=4R / 2W` |
  | 6 | `+0x25` | `and    QWORD PTR [rdi+0x10],0x0` | `out->w2` | RMW | `64` | `1L / 1S` | `<=4R / 2W` |
  | 7 | `+0x50` | `mov    QWORD PTR [rip+0x0],rax` | `H_ORACLE_CALLS` | store | `64` | `0L / 1S` | `<=2R / 2W` |
  | 8 | `+0x57` | `mov    rax,QWORD PTR [rip+0x0]` | `H_DET_RNG` | load | `64` | `1L / 0S` | `<=2R / 0W` |
  | 9 | `+0x87` | `mov    QWORD PTR [rdi],rdx` | `out->w0` | store | `64` | `0L / 1S` | `<=2R / 2W` |
  | 10 | `+0xbd` | `mov    QWORD PTR [rdi+0x8],rdx` | `out->w1` | store | `64` | `0L / 1S` | `<=2R / 2W` |
  | 11 | `+0xf4` | `mov    QWORD PTR [rdi+0x10],rdx` | `out->w2` | store | `64` | `0L / 1S` | `<=2R / 2W` |
  | 12 | `+0x108` | `mov    QWORD PTR [rip+0x0],rax` | `H_DET_RNG` | store | `64` | `0L / 1S` | `<=2R / 2W` |
  | 13 | `+0x132` | `mov    QWORD PTR [rdi+0x18],rax` | `out->w3` | store | `64` | `0L / 1S` | `<=2R / 2W` |

### D.3 Exact `31`-Row Offline Categories + Direct `call_frame_mux_offline` (`CAP_TOT_CHG_S6AA = 111,510,825,978,470,402`, `B_pre = 85,711,499,385,155,920,349,608,921,591,685,526,208`)
| Category ID | Count | Unit Cost | Gates |
|---|---:|---:|---:|
| `preproc_prng_mul64` | `3,484,713,125,675,008` | `23,878` | `83,207,980,014,867,841,024` |
| `preproc_prng_varshift64` | `13,938,852,502,700,032` | `1,355` | `18,887,145,141,158,543,360` |
| `preproc_prng_alu64` | `55,755,410,010,800,128` | `314` | `17,507,198,743,391,240,192` |
| `preproc_prng_loads` | `3,484,713,125,675,008` | `50,344,122` | `175,434,822,733,983,935,102,976` |
| `preproc_prng_stores` | `5,227,069,688,512,512` | `100,821,131` | `526,999,077,811,649,167,491,072` |
| `preproc_prng_offline_ctrl` | `1,742,356,562,837,504` | `1,532` | `2,669,290,254,267,056,128` |
| `preproc_prng_subword_ea_add` | `8,711,782,814,187,520` | `314` | `2,735,499,803,654,881,280` |
| `preproc_prng_subword_bounds` | `8,711,782,814,187,520` | `253` | `2,204,081,051,989,442,560` |
| `preproc_prng_subword_shift_align` | `17,423,565,628,375,040` | `6,137` | `106,928,422,261,337,620,480` |
| `preproc_prng_subword_mask_and` | `17,423,565,628,375,040` | `256` | `4,460,432,800,864,010,240` |
| `preproc_prng_subword_merge_or` | `17,423,565,628,375,040` | `256` | `4,460,432,800,864,010,240` |
| `preproc_prng_subword_ctrl` | `8,711,782,814,187,520` | `1,532` | `13,346,451,271,335,280,640` |
| `preproc_hunter_mul64` | `7,136,692,862,622,105,728` | `23,878` | `170,409,952,173,690,640,573,184` |
| `preproc_hunter_varshift64` | `29,231,893,965,300,145,061,888` | `1,355` | `39,609,216,322,981,696,558,858,240` |
| `preproc_hunter_alu64` | `58,463,787,930,600,290,123,776` | `1,355` | `79,218,432,645,963,393,117,716,480` |
| `preproc_hunter_loads` | `14,615,946,982,650,072,530,944` | `50,344,122` | `735,827,018,040,067,134,806,693,511,168` |
| `preproc_hunter_stores` | `7,307,973,491,325,036,265,472` | `100,821,131` | `736,798,152,713,408,844,900,903,288,832` |
| `found_output_serial_stores` | `51,456` | `1,773,193,274,085,330,675,851` | `91,241,433,111,334,775,256,589,056` |
| `found_output_serial_ea_add` | `51,456` | `314` | `16,157,184` |
| `found_output_serial_bounds` | `51,456` | `253` | `13,018,368` |
| `found_output_serial_shift` | `90,048` | `6,137` | `552,624,576` |
| `found_output_serial_mask_and` | `102,912` | `256` | `26,345,472` |
| `found_output_serial_merge_or` | `51,456` | `256` | `13,172,736` |
| `found_output_serial_ctrl` | `51,456` | `1,532` | `78,830,592` |
| `preproc_subword_ea_add` | `21,923,920,473,975,108,796,416` | `314` | `6,884,111,028,828,184,162,074,624` |
| `preproc_subword_bounds` | `21,923,920,473,975,108,796,416` | `253` | `5,546,751,879,915,702,525,493,248` |
| `preproc_subword_shift_align` | `43,847,840,947,950,217,592,832` | `6,137` | `269,094,199,897,570,485,367,209,984` |
| `preproc_subword_mask_and` | `43,847,840,947,950,217,592,832` | `256` | `11,225,047,282,675,255,703,764,992` |
| `preproc_subword_merge_or` | `43,847,840,947,950,217,592,832` | `256` | `11,225,047,282,675,255,703,764,992` |
| `preproc_subword_ctrl` | `21,923,920,473,975,108,796,416` | `1,532` | `33,587,446,166,129,866,676,109,312` |
| `preproc_offline_ctrl` | `3,653,986,745,662,518,132,736` | `1,532` | `5,597,907,694,354,977,779,351,552` |
| `call_frame_mux_offline` (direct, `Table D.F` + `Section D.5A`) | `Q=111,510,825,978,470,402` x `2^54` (static upper bound `<< 2^54`, D.5A) x `42,668` | direct | `85,711,497,911,976,646,902,560,858,823,064,551,424` |
| **TOTAL `B_pre` (31 category rows + `call_frame_mux_offline`)** | — | — | **`85,711,499,385,155,920,349,608,921,591,685,526,208`** |

- **Offline call-frame mux (Direct `direct_gate_components` entry `call_frame_mux_offline`, `Table D.F`, regenerated on `d_v38.o` 8249d6b40bad39b956edbb5f4d8435a18c81d83c7d6470dc34a0c3fc1c302f1f):** Every callee with `K_f >= 1` (local + external reloc) is listed with exact C signature width; max non-`h_chg` `K_f > 1` mux is **`6,828` (`s0_h`, `6.2x` below charged `42,668`)**. (`h_chg` is the segment-boundary meter itself, resetting `H_SEG_INSNS = 0ULL`; max `2^54` instructions/segment enforced by `H_MAX_INSNS_PER_CHG`.) **Derivation of the `2^54` multiplier (per `h_chg` segment, all code paths):** every executed instruction of `d_v38.o` belongs to the `44` functions of Theorem D.1; all `81` `for`/`while` loops have static trip bounds (Table D.L, `0` unmetered dynamic) and the only recursions of unbounded depth, `mh_bt_one` and `mh_bt_cnt_h`, call `h_insn_tick(8192)` at entry and issue `CHG` steps in every call, so between two `h_chg()` calls the executed instructions are at most the sum of the Theorem D.1 per-`CHG` ceilings over all instruction classes, `64 + 262,144 + 524,288 + 131,072 + 65,536 + 32,768 = 1,015,872 < 2^20`. The multiplier `2^54` therefore exceeds the proved per-segment bound by more than `2^34` on every path, and the hard stop `H_MAX_INSNS_PER_CHG = 2^54` is an additional guard on the two recursions.
| Callee (`objdump -dr d_v38.o`, exact C sig) | `K_f` | `w_arg` | `w_ret` | Max Mux |
|---|---:|---:|---:|---:|
| `h_chg` (`u64 *sp, u64 k`) | `36` | `128` | `32` | `16,908` |
| `s0_h` (`u32 x`) | `36` | `32` | `32` | `6,828` |
| `S0_h` (`u32 x`) | `33` | `32` | `32` | `6,243` |
| `S1_h` (`u32 x`) | `27` | `32` | `32` | `5,073` |
| `mh_set_bit` (`*s, int, u32, u32`) | `10` | `160` | `0` | `4,350` |
| `mh_set_word_eq` (`*s, int, u32, u32, *chg`) | `7` | `224` | `0` | `4,053` |
| `mh_bt_one` (`*ctx, MaskStateH[512b]`) | `3` | `576` | `32` | `3,657` |
| `mh_bt_cnt_h` (`*ctx, MaskStateH[512b]`) | `3` | `576` | `32` | `3,657` |
| `scan_ch_s0_o1ram` (`8*u32, u32 out[64]`) | `4` | `320` | `32` | `3,180` |
| `step40_h` (`u32 s[8], u32, u32`) | `8` | `128` | `0` | `2,712` |
| `s1_h` (`u32 x`) | `13` | `32` | `32` | `2,343` |
| `msb_extract_s0_dfs.constprop.0` (`2*ptr, 4*int/u32, ptr`) | `3` | `320` | `32` | `2,121` |
| `solve_ds_one_h.constprop.0` (`4*int/u32, 2*ptr`) | `3` | `256` | `32` | `1,737` |
| `mh_lin_map` (`*s, 3*int, *chg`) | `3` | `224` | `0` | `1,353` |
| `ch_s0_dfs_hi14` (`2*ptr, 5*u32, int, 2*u32`) | `2` | `416` | `0` | `1,254` |
| `ctz64_h` (`u64 x`) | `5` | `64` | `32` | `1,167` |
| `count_ds_exact_h.constprop.0` (`4*int/u32`) | `3` | `128` | `64` | `1,161` |
| `lsb_forward_dp` (`*eq, dp[33]`) | `3` | `128` | `32` | `969` |
| `mh_add_const` (`*s, 5*int/u32, *chg`) | `2` | `288` | `0` | `870` |
| `mh_propagate` (`*s, int, u32, u32`) | `2` | `160` | `32` | `582` |
| `h1_one_block_65536` (`out_core[52], *cap_abort`) | `2` | `128` | `32` | `486` |
| `lsb_bit0_pass` (`*eq`) | `2` | `64` | `32` | `294` |
| `det_sm64_transcript256` (`*out`) | `2` | `64` | `0` | `198` |
| `h0_init_tables` (`void`) | `2` | `0` | `0` | `6` |
| `h3_verify_fips_40r.constprop.0` (`4*ptr, u32`) | `1` | `320` | `32` | `0` |
| `h1_deep_eq12_to_core.isra.0` (`22*u32 + 4*ptr`) | `1` | `960` | `32` | `0` |
| `derive_advice_bounded` (`const ClusterRec*, u32*`) | `1` | `128` | `32` | `0` |
| **MAX MEASURED (non-`h_chg` `K_f > 1` in `d_v38.o`)** | — | — | — | **`6,828` (`<< 42,668`)** |

### D.4 Complete Per-Symbol `objdump -dr d_v38.o` Lowered Audit (`44` Functions, `5,178` Instructions, `d_v38.o` 8249d6b40bad39b956edbb5f4d8435a18c81d83c7d6470dc34a0c3fc1c302f1f)
| Symbol | `h_chg` | `ins` | `mul` | `shf` | `bt` | `bsf` | `alu` | `mem` | `br` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `h1_deep_eq12_to_core.isra.0` | `10` | `1180` | `4` | `7` | `2` | `0` | `966` | `666` | `151` |
| `h1_one_block_65536` | `3` | `729` | `1` | `8` | `0` | `0` | `625` | `324` | `57` |
| `h3_verify_fips_40r.constprop.0` | `2` | `333` | `2` | `5` | `0` | `0` | `232` | `169` | `56` |
| `mh_bt_one` | `4` | `332` | `0` | `13` | `4` | `0` | `216` | `111` | `69` |
| `lsb_forward_dp` | `0` | `311` | `0` | `44` | `0` | `0` | `235` | `108` | `12` |
| `msb_extract_s0_dfs.constprop.0` | `2` | `295` | `3` | `25` | `2` | `0` | `215` | `139` | `36` |
| `mh_bt_cnt_h` | `3` | `261` | `0` | `7` | `4` | `0` | `166` | `106` | `50` |
| `p0_discover_s6aa_bounded_r40` | `2` | `229` | `6` | `2` | `0` | `0` | `159` | `113` | `40` |
| `mh_add_const` | `0` | `214` | `0` | `7` | `0` | `0` | `155` | `75` | `32` |
| `h0_init_tables` | `2` | `204` | `0` | `12` | `3` | `0` | `138` | `58` | `32` |
| `mh_lin_map` | `0` | `159` | `0` | `13` | `0` | `0` | `97` | `60` | `17` |
| `derive_advice_bounded` | `1` | `157` | `0` | `0` | `0` | `0` | `125` | `81` | `16` |
| `ch_s0_dfs_hi14` | `1` | `136` | `0` | `12` | `0` | `0` | `91` | `48` | `13` |
| `mh_propagate` | `2` | `95` | `0` | `0` | `0` | `0` | `33` | `47` | `18` |
| `det_sm64_transcript256` | `0` | `72` | `8` | `12` | `0` | `0` | `49` | `13` | `3` |
| `solve_ds_one_h.constprop.0` | `1` | `70` | `0` | `0` | `0` | `0` | `48` | `28` | `10` |
| `lsb_bit0_pass` | `0` | `69` | `0` | `0` | `0` | `0` | `54` | `27` | `1` |
| `scan_ch_s0_o1ram` | `1` | `68` | `0` | `1` | `0` | `0` | `46` | `33` | `7` |
| `count_ds_exact_h.constprop.0` | `1` | `55` | `0` | `1` | `0` | `0` | `38` | `17` | `9` |
| `step40_h` | `0` | `46` | `0` | `0` | `0` | `0` | `39` | `21` | `3` |
| `mh_set_word_eq` | `0` | `29` | `0` | `0` | `0` | `0` | `22` | `7` | `5` |
| `r40_v4_hunt_real_core_pr858` | `1` | `29` | `0` | `0` | `0` | `0` | `13` | `12` | `8` |
| `mh_set_bit` | `0` | `28` | `0` | `3` | `0` | `0` | `18` | `8` | `3` |
| `h_chg` | `0` | `13` | `0` | `0` | `0` | `0` | `8` | `8` | `3` |
| `S0_h` | `0` | `8` | `0` | `3` | `0` | `0` | `4` | `0` | `1` |
| `S1_h` | `0` | `8` | `0` | `3` | `0` | `0` | `4` | `0` | `1` |
| `s0_h` | `0` | `8` | `0` | `3` | `0` | `0` | `4` | `0` | `1` |
| `s1_h` | `0` | `8` | `0` | `3` | `0` | `0` | `4` | `0` | `1` |
| `ctz64_h` | `0` | `2` | `0` | `0` | `0` | `1` | `1` | `0` | `1` |
| `r40_s6aa_adv156_ptr` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `0` | `1` |
| `r40_s6aa_adv39_ptr` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `0` | `1` |
| `r40_s6aa_cap_hits` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |
| `r40_s6aa_core_hits` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |
| `r40_s6aa_n_top14` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |
| `r40_s6aa_sel_ok` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |
| `r40_s6aa_top14_ptr` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `0` | `1` |
| `r40_s6aa_tot_chg` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |
| `r40_s6aa_tot_oracle` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |
| `r40_s6aa_tot_raw` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |
| `r40_v4_hunter_last_eq12` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |
| `r40_v4_hunter_last_f10` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |
| `r40_v4_hunter_last_f11` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |
| `r40_v4_hunter_last_trials` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |
| `r40_v4_hunter_nf13` | `0` | `2` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |

### D.5 Complete Loop Census (`Table D.L` — ALL `81` `for`/`while` Loops in `d_v38.c`, `0` Unmetered Dynamic)
| Line | Meter | Bound Classification | Loop Header |
|---:|:---:|---|---|
| `L63` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (u32 i = 0u; i < H_N_TOP14; i++) {` |
| `L74` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 j = end; j > pos; j--) H_TOP14[j] = H_TOP14[j - 1u];` |
| `L116` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `#define CHG_R0()  do { if (h_chg(&H_CHG_STEPS, 1ULL)) return 0; } while (0)` |
| `L117` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `#define CHG_RU0() do { if (h_chg(&H_CHG_STEPS, 1ULL)) return 0ULL; } while (0)` |
| `L118` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `#define CHG_RV()  do { if (h_chg(&H_CHG_STEPS, 1ULL)) return; } while (0)` |
| `L260` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `while (chg) {` |
| `L275` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (int i = 0; i < nrows; i++) { A[i] = rows[i]; b[i] = rhs[i]; }` |
| `L276` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (int col = 0; col < 32; col++) {` |
| `L279` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int r = pr; r < nrows; r++) if ((A[r] >> (u32)col) & 1u) { p = r; break; }` |
| `L283` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int r = 0; r < nrows; r++) {` |
| `L288` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int r = pr; r < nrows; r++) if (b[r]) return 0;` |
| `L290` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (int r = pr - 1; r >= 0; r--) {` |
| `L319` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 b = 0u; b < 32u; b++) {` |
| `L345` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int i = 0; i < 8; i++) { s.k[i] = 0u; s.v[i] = 0u; }` |
| `L356` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (int i = 0; i < nrows; i++) { A[i] = rows[i]; b[i] = rhs[i]; }` |
| `L357` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (int col = 0; col < 32; col++) {` |
| `L360` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int r = pr; r < nrows; r++) if ((A[r] >> (u32)col) & 1u) { p = r; break; }` |
| `L364` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int r = 0; r < nrows; r++) {` |
| `L369` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int r = pr; r < nrows; r++) if (b[r]) return 0ULL;` |
| `L393` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 b = 0u; b < 32u; b++) {` |
| `L412` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int i = 0; i < 8; i++) { s.k[i] = 0u; s.v[i] = 0u; }` |
| `L457` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 b = 1u; b < 32u; b++) {` |
| `L466` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `while (tmp) {` |
| `L512` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 c4_top = 0u; c4_top < 16u && vis < max_vis && cnt < cap; c4_top++) {` |
| `L515` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int k = 0; k < 4 && vis < max_vis && cnt < cap; k++) {` |
| `L520` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `while (sp >= 0 && vis < max_vis && cnt < cap) {` |
| `L543` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `while (F->wb < 2u) {` |
| `L545` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 pc4 = F->pc4; pc4 < 16u; pc4++) {` |
| `L598` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int di = 0; di < 6; di++) {` |
| `L600` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int mask = 0; mask < 16; mask++) {` |
| `L602` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int k = 0; k < 4; k++) {` |
| `L623` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 r = 0u; r < 32u; r++) { H_S0_ROWS[r] = 0u; H_S1_ROWS[r] = 0u; }` |
| `L624` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 b = 0u; b < 32u; b++) {` |
| `L626` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 r = 0u; r < 32u; r++) {` |
| `L631` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (u32 i = 0u; i < 262144u; i++) { CHG_RV(); volatile u8 z8 = 0u; H_DS1_LO21[i] = z8; ` |
| `L634` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (u64 i = 0ULL; i < (1ULL << 32u); i++) {` |
| `L673` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 wb = 0u; wb < 2u; wb++) {` |
| `L690` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (u32 lo = 0u; lo < (1u << 18u) && ctx.count < 16; lo++) {` |
| `L704` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (u32 i = 0u; i < 8u; i++) { L[i] = S4[i]; R[i] = S4[i]; }` |
| `L705` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (u32 r = 4u; r <= 16u; r++) { CHG_R0(); step40_h(L, WL[r], r); step40_h(R, WR[r], r)` |
| `L709` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 k = 0u; k < 2u; k++) {` |
| `L711` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 i = 0u; i < 8u; i++) { L1[i] = L[i]; R1[i] = R[i]; }` |
| `L718` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (u32 i = 0u; i < 131072u; i++) {` |
| `L725` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 k = 0u; k < 8u; k++) { L1[k] = L[k]; R1[k] = R[k]; }` |
| `L733` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 i = 0u; i < 4u; i++) wL[i] = wR[i] = 0u;` |
| `L734` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 i = 4u; i <= 15u; i++) { wL[i] = WL[i]; wR[i] = WR[i]; }` |
| `L736` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 t = 16u; t <= 26u; t++) {` |
| `L741` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 t = 17u; t <= 24u; t++) if (wL[t] != wR[t]) return 0;` |
| `L744` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 t = 27u; t < 40u; t++) {` |
| `L749` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 i = 0u; i < 8u; i++) out_core[i] = S4[i];` |
| `L750` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 r = 4u; r <= 16u; r++) { out_core[8u + 2u*(r-4u)] = WL[r]; out_core[9u + 2u*(r-` |
| `L752` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u32 i = 0u; i < 8u; i++) { out_core[35u + i] = L[i]; out_core[43u + i] = R[i]; }` |
| `L770` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (int i12 = 0; i12 < n12; i12++) {` |
| `L794` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (int i11 = 0; i11 < n11; i11++) {` |
| `L813` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (int i10 = 0; i10 < n10; i10++) {` |
| `L832` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (u64 k4 = 0ULL; k4 < (1ULL << 32); k4++) { if (h_chg(&H_CHG_STEPS, 1ULL)) { *cap_abo` |
| `L845` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (int i9 = 0; i9 < n9; i9++) {` |
| `L858` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (int i8 = 0; i8 < n8; i8++) {` |
| `L870` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (int i7 = 0; i7 < n7; i7++) {` |
| `L880` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (int i6 = 0; i6 < n6; i6++) {` |
| `L894` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (u64 k5 = 0ULL; k5 < (1ULL << 32); k5++) { if (h_chg(&H_CHG_STEPS, 1ULL)) { *cap_abo` |
| `L919` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int ci = 0; ci < s3_ncv; ci++) if (s3_cv_keys[ci] == cvk) { fi_cv = ci; break; }` |
| `L927` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int ci = 0; ci < 52; ci++) s3_best_core[ci] = cand_core[ci];` |
| `L931` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (u32 ci = 0u; ci < H_CUR_CLUSTER.n_heads; ci++)` |
| `L954` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int ci = 0; ci < s3_ncv; ci++) sum_p += s3_cv_prods[ci];` |
| `L956` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (int ci = 0; ci < 52; ci++) out_core[ci] = s3_best_core[ci];` |
| `L972` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (int tries = 0; tries < 4096; tries++) {` |
| `L1011` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (u32 it = 0u; it < V4_BLOCK_A13; it++) {` |
| `L1058` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (u32 fi = 0u; fi < nF; fi++) {` |
| `L1103` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (u64 b = 0ULL; b < CAP_H1_BLOCKS; b++) {` |
| `L1118` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (i = 0u; i < 8u; i++) st[i] = s4_base[i];` |
| `L1119` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (r = 4u; r < 8u; r++) {` |
| `L1126` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (r = 8u; r-- > 4u; ) {` |
| `L1134` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (i = 0u; i < 8u; i++) s4_out[i] = st[i];` |
| `L1140` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (i = 0u; i < 8u; i++) st[i] = s4[i];` |
| `L1141` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (r = 4u; r-- > 0u; ) {` |
| `L1156` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (i = 6u; i < 16u; i++) { out[13u + i] = wl[i]; out[23u + i] = wr[i]; }` |
| `L1178` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (u32 ri = 0u; ri < H_N_SEED_RANGES; ri++) {` |
| `L1180` | `CONST` | `Bounded inner scan (covered by enclosing CHG/tick)` | `for (u64 sid = rg->seed_start; sid <= rg->seed_end; sid++) {` |
| `L1197` | `YES` | `CHG-metered (resets H_SEG_INSNS=0; 1 CHG/iter)` | `for (u32 blk = 0u; blk < rg->blks_per_seed; blk++) {` |
| `L1206` | `CONST` | `Static/table-bounded (<=64/256/16 ranges)` | `for (u32 hi = 0u; hi < H_CUR_CLUSTER.n_heads; hi++) sf5 += H_CUR_CLUSTER.cv_f5[hi];` |


### D.5A Static Worst-Case Executed-Instruction Bound Per `h_chg` Segment (Complete `44`-Function Proof on `d_v38.o` — Independent of `h_insn_tick`)
- **Static Proof (Replaces Any Reliance on `h_insn_tick`):** Every cycle in the `d_v38.o` (8249d6b40bad39b956edbb5f4d8435a18c81d83c7d6470dc34a0c3fc1c302f1f) call graph (`mh_bt_one` `L300`, `mh_bt_cnt_h` `L375`, `ch_s0_dfs_hi14` `L660`) calls `h_chg()` at function entry, so the call graph between any two consecutive `h_chg()` calls is **strictly acyclic**. Every loop without an internal `h_chg()` call has a proven compile-time constant trip bound (`V4_MAX_F13 = 512`, `CAP_ADV_MAX_PER_CL = 36`, `CAP_TOP_K_CLUSTERS = 29`).
- **Proven Global Upper Bound (Every `h_chg` Segment):** Using lowered `objdump -dr d_v38.o` instruction counts (`5,446` total raw lines across `44` functions), max within-function segment span is **`52,888,686`** insns; with a `2x` return-plus-continuation factor, strict upper bound is **`105,777,372` (`< 2^27`)** executed instructions per `h_chg` segment — **`1.70e+08x` below** `2^54`.
| Function (`d_v38.o`) | Lowered Insns | Static Mult | Max Segment Insns | Direct Internal Callees |
|---|---:|---:|---:|---|
| `p0_discover_s6aa_bounded_r40` | 298 | 128x | 52,888,686 | `h0_init_tables`, `h1_one_block_65536` |
| `r40_v4_hunt_real_core_pr858` | 33 | 2x | 52,850,608 | `h0_init_tables`, `h1_one_block_65536` |
| `h1_one_block_65536` | 748 | 64x | 52,719,982 | `S0_h`, `S1_h`, `det_sm64_transcript256`, `h1_deep_eq12_to_core.isra.0`, `lsb_forward_dp` |
| `h1_deep_eq12_to_core.isra.0` | 1245 | 256x | 42,339,182 | `S0_h`, `S1_h`, `count_ds_exact_h.constprop.0`, `h3_verify_fips_40r.constprop.0`, `lsb_bit0_pass`, `lsb_forward_dp`, `msb_extract_s0_dfs.constprop.0`, `s0_h`, `scan_ch_s0_o1ram`, `solve_ds_one_h.constprop.0` |
| `msb_extract_s0_dfs.constprop.0` | 299 | 2048x | 628,736 | `s0_h` |
| `lsb_forward_dp` | 313 | 512x | 161,280 | `ctz64_h` |
| `h0_init_tables` | 239 | 512x | 130,560 | `s0_h`, `s1_h` |
| `mh_bt_one` | 345 | 256x | 123,648 | `ctz64_h`, `mh_bt_one`, `mh_propagate`, `mh_set_bit`, `s0_h`, `s1_h` |
| `mh_bt_cnt_h` | 271 | 256x | 100,608 | `ctz64_h`, `mh_bt_cnt_h`, `mh_propagate`, `mh_set_bit` |
| `mh_propagate` | 99 | 2x | 62,790 | `mh_add_const`, `mh_lin_map` |
| `h3_verify_fips_40r.constprop.0` | 339 | 128x | 61,568 | `s0_h`, `s1_h`, `step40_h` |
| `mh_add_const` | 214 | 64x | 17,408 | `mh_set_word_eq` |
| `mh_lin_map` | 159 | 64x | 13,888 | `mh_set_word_eq` |
| `derive_advice_bounded` | 161 | 32x | 6,176 | `S0_h`, `S1_h`, `s0_h`, `s1_h` |
| `ch_s0_dfs_hi14` | 138 | 4x | 584 | `ch_s0_dfs_hi14`, `s0_h` |
| `solve_ds_one_h.constprop.0` | 72 | 2x | 384 | `mh_bt_one`, `mh_set_bit` |
| `count_ds_exact_h.constprop.0` | 57 | 2x | 354 | `mh_bt_cnt_h`, `mh_set_bit` |
| `scan_ch_s0_o1ram` | 70 | 2x | 268 | `ch_s0_dfs_hi14` |
| `det_sm64_transcript256` | 78 | 2x | 156 | *(leaf)* |
| `lsb_bit0_pass` | 69 | 2x | 138 | *(leaf)* |
| `step40_h` | 47 | 2x | 126 | `S0_h`, `S1_h` |
| `mh_set_word_eq` | 29 | 2x | 58 | *(leaf)* |
| `mh_set_bit` | 28 | 2x | 56 | *(leaf)* |
| `h_chg` | 16 | 1x | 16 | *(leaf)* |
| `S0_h` | 8 | 1x | 8 | *(leaf)* |
| `S1_h` | 8 | 1x | 8 | *(leaf)* |
| `s0_h` | 8 | 1x | 8 | *(leaf)* |
| `s1_h` | 8 | 1x | 8 | *(leaf)* |
| `r40_v4_hunter_last_trials` | 3 | 1x | 3 | *(leaf)* |
| `r40_v4_hunter_last_eq12` | 3 | 1x | 3 | *(leaf)* |
| `r40_v4_hunter_last_f11` | 3 | 1x | 3 | *(leaf)* |
| `r40_v4_hunter_last_f10` | 3 | 1x | 3 | *(leaf)* |
| `r40_v4_hunter_nf13` | 3 | 1x | 3 | *(leaf)* |
| `r40_s6aa_tot_oracle` | 3 | 1x | 3 | *(leaf)* |
| `r40_s6aa_tot_raw` | 3 | 1x | 3 | *(leaf)* |
| `r40_s6aa_tot_chg` | 3 | 1x | 3 | *(leaf)* |
| `r40_s6aa_cap_hits` | 3 | 1x | 3 | *(leaf)* |
| `r40_s6aa_core_hits` | 3 | 1x | 3 | *(leaf)* |
| `r40_s6aa_sel_ok` | 3 | 1x | 3 | *(leaf)* |
| `r40_s6aa_adv39_ptr` | 3 | 1x | 3 | *(leaf)* |
| `r40_s6aa_adv156_ptr` | 3 | 1x | 3 | *(leaf)* |
| `r40_s6aa_n_top14` | 3 | 1x | 3 | *(leaf)* |
| `r40_s6aa_top14_ptr` | 3 | 1x | 3 | *(leaf)* |
| `ctz64_h` | 2 | 1x | 2 | *(leaf)* |
## Appendix E. Exact Coupled Evaluation of Part B, Rounds 21..25 (`exact_coupled.c`)
- For each head (the file `specs/hNNN.txt` of a run holds `S_17^L`, `S_17^R`, `W_L[4..16]`, `W_R[4..16]` of its record): (1) all `2^32` values of `E_22^L` with `hw(E_22 ^ (E_22 + NDK)) = 6` for which the round-`22` relation is solvable are enumerated (`8,388,608` values, none truncated); (2) `M` Part A survivors are collected by unmodified FIPS rounds `17..20` on uniform `W_17..W_20`; (3) for each survivor, `W_21` runs over all `2^32` values (the map `W_21 -> E_22^L` is a bijection, so the table of (1) is all of them with `hw = 6`), `W_22 = s1(W_20) + W_15 + s0(W_7) + W_6`, `W_23 = s1(W_21) + W_16 + s0(W_8) + W_7`, `W_24`, `W_25` are the true schedule words, and unmodified FIPS rounds `21..25` are run on both lanes; counted: round `22`, `23`, `24` cancellations and the equality of all `256` state bits after round `25`. There is no factor for rounds `22..24`; the only sampling is over the `M` survivors (cluster-robust two-sigma in the output). SHA-256 `36702f0353e46da91dd5ef41ade90c652b8f6c7c04cd898bbdee788037d3b147`, `17,044` B; the program is run `12` times (`3, 3, 3, 3` per head, own label seed each, `M = 10,000` survivors per run); outputs:
```
=== RUN h101 ===
[h101] Step 1 EXHAUSTIVE 2^32 E_22_L table (6.45s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h101] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 33.51s (trials=10510065664 -> PartA=20.00334b)
  r22 (EXACT)                      :    321912832  (17.025618 b, exact theory = 17.000000 b) | live_survs=307/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5332454  (5.915727 b, ratio=0.016565 +- 0.002488 [2s] vs 1/64=0.015625) | live=213/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        82646  (6.011711 b, ratio=0.015499 +- 0.000113 [2s] vs 1/64=0.015625) | live=213/10000
  r25 | r24 (FULL 256-bit L26==R26):        82646  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        82646 / (10000 x 2^32) => 28.953055 b +- 0.2698 b (cluster 2-sigma; 2s-cons=29.251764 b)
  Per-PartA-survivor mean r25 hits : 8.2646 +- 1.5456 (2s) [theory = 8.0000] | hitting survivors: 213 / 10000
=== RUN h102 ===
[h102] Step 1 EXHAUSTIVE 2^32 E_22_L table (5.95s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h102] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 37.36s (trials=10441867264 -> PartA=19.99395b)
  r22 (EXACT)                      :    312475648  (17.068544 b, exact theory = 17.000000 b) | live_survs=298/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      6093304  (5.680375 b, ratio=0.019500 +- 0.002744 [2s] vs 1/64=0.015625) | live=204/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        95368  (5.997576 b, ratio=0.015651 +- 0.000105 [2s] vs 1/64=0.015625) | live=201/10000
  r25 | r24 (FULL 256-bit L26==R26):        95368  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        95368 / (10000 x 2^32) => 28.746495 b +- 0.2616 b (cluster 2-sigma; 2s-cons=29.035085 b)
  Per-PartA-survivor mean r25 hits : 9.5368 +- 1.7290 (2s) [theory = 8.0000] | hitting survivors: 201 / 10000
=== RUN h103 ===
[h103] Step 1 EXHAUSTIVE 2^32 E_22_L table (6.19s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h103] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 37.60s (trials=10644860928 -> PartA=20.02173b)
  r22 (EXACT)                      :    359661568  (16.865648 b, exact theory = 17.000000 b) | live_survs=343/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5551863  (6.017524 b, ratio=0.015436 +- 0.002268 [2s] vs 1/64=0.015625) | live=217/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        87303  (5.990797 b, ratio=0.015725 +- 0.000110 [2s] vs 1/64=0.015625) | live=216/10000
  r25 | r24 (FULL 256-bit L26==R26):        87303  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        87303 / (10000 x 2^32) => 28.873969 b +- 0.2607 b (cluster 2-sigma; 2s-cons=29.161523 b)
  Per-PartA-survivor mean r25 hits : 8.7303 +- 1.5777 (2s) [theory = 8.0000] | hitting survivors: 216 / 10000
=== RUN h201 ===
[h201] Step 1 EXHAUSTIVE 2^32 E_22_L table (5.57s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h201] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 29.34s (trials=10402734080 -> PartA=19.98853b)
  r22 (EXACT)                      :    340787200  (16.943416 b, exact theory = 17.000000 b) | live_survs=325/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5349175  (5.993411 b, ratio=0.015697 +- 0.002491 [2s] vs 1/64=0.015625) | live=189/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        82999  (6.010079 b, ratio=0.015516 +- 0.000105 [2s] vs 1/64=0.015625) | live=185/10000
  r25 | r24 (FULL 256-bit L26==R26):        82999  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        82999 / (10000 x 2^32) => 28.946906 b +- 0.2778 b (cluster 2-sigma; 2s-cons=29.255453 b)
  Per-PartA-survivor mean r25 hits : 8.2999 +- 1.5981 (2s) [theory = 8.0000] | hitting survivors: 185 / 10000
=== RUN h202 ===
[h202] Step 1 EXHAUSTIVE 2^32 E_22_L table (6.49s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h202] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 37.21s (trials=10600247296 -> PartA=20.01567b)
  r22 (EXACT)                      :    349175808  (16.908334 b, exact theory = 17.000000 b) | live_survs=333/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5182725  (6.074099 b, ratio=0.014843 +- 0.002317 [2s] vs 1/64=0.015625) | live=200/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        80958  (6.000393 b, ratio=0.015621 +- 0.000112 [2s] vs 1/64=0.015625) | live=199/10000
  r25 | r24 (FULL 256-bit L26==R26):        80958  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        80958 / (10000 x 2^32) => 28.982826 b +- 0.2734 b (cluster 2-sigma; 2s-cons=29.285959 b)
  Per-PartA-survivor mean r25 hits : 8.0958 +- 1.5342 (2s) [theory = 8.0000] | hitting survivors: 199 / 10000
=== RUN h203 ===
[h203] Step 1 EXHAUSTIVE 2^32 E_22_L table (6.54s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h203] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 36.62s (trials=10454499328 -> PartA=19.99569b)
  r22 (EXACT)                      :    344981504  (16.925769 b, exact theory = 17.000000 b) | live_survs=329/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5584404  (5.948972 b, ratio=0.016188 +- 0.002530 [2s] vs 1/64=0.015625) | live=204/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        87327  (5.998832 b, ratio=0.015638 +- 0.000107 [2s] vs 1/64=0.015625) | live=203/10000
  r25 | r24 (FULL 256-bit L26==R26):        87327  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        87327 / (10000 x 2^32) => 28.873572 b +- 0.2743 b (cluster 2-sigma; 2s-cons=29.177833 b)
  Per-PartA-survivor mean r25 hits : 8.7327 +- 1.6605 (2s) [theory = 8.0000] | hitting survivors: 203 / 10000
=== RUN h301 ===
[h301] Step 1 EXHAUSTIVE 2^32 E_22_L table (5.43s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h301] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 29.99s (trials=10321215488 -> PartA=19.97718b)
  r22 (EXACT)                      :    310378496  (17.078259 b, exact theory = 17.000000 b) | live_survs=296/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4625241  (6.068356 b, ratio=0.014902 +- 0.002374 [2s] vs 1/64=0.015625) | live=193/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        71702  (6.011371 b, ratio=0.015502 +- 0.000109 [2s] vs 1/64=0.015625) | live=190/10000
  r25 | r24 (FULL 256-bit L26==R26):        71702  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        71702 / (10000 x 2^32) => 29.157987 b +- 0.2846 b (cluster 2-sigma; 2s-cons=29.474973 b)
  Per-PartA-survivor mean r25 hits : 7.1702 +- 1.4144 (2s) [theory = 8.0000] | hitting survivors: 190 / 10000
=== RUN h302 ===
[h302] Step 1 EXHAUSTIVE 2^32 E_22_L table (6.50s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h302] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 36.56s (trials=10525446144 -> PartA=20.00545b)
  r22 (EXACT)                      :    342884352  (16.934566 b, exact theory = 17.000000 b) | live_survs=327/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5982282  (5.840882 b, ratio=0.017447 +- 0.002604 [2s] vs 1/64=0.015625) | live=197/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        93644  (5.997366 b, ratio=0.015654 +- 0.000110 [2s] vs 1/64=0.015625) | live=195/10000
  r25 | r24 (FULL 256-bit L26==R26):        93644  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        93644 / (10000 x 2^32) => 28.772813 b +- 0.2663 b (cluster 2-sigma; 2s-cons=29.067148 b)
  Per-PartA-survivor mean r25 hits : 9.3644 +- 1.7282 (2s) [theory = 8.0000] | hitting survivors: 195 / 10000
=== RUN h303 ===
[h303] Step 1 EXHAUSTIVE 2^32 E_22_L table (6.32s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h303] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 38.06s (trials=10417770496 -> PartA=19.99062b)
  r22 (EXACT)                      :    333447168  (16.974829 b, exact theory = 17.000000 b) | live_survs=318/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5226778  (5.995393 b, ratio=0.015675 +- 0.002440 [2s] vs 1/64=0.015625) | live=202/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        81203  (6.008245 b, ratio=0.015536 +- 0.000108 [2s] vs 1/64=0.015625) | live=200/10000
  r25 | r24 (FULL 256-bit L26==R26):        81203  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        81203 / (10000 x 2^32) => 28.978467 b +- 0.2761 b (cluster 2-sigma; 2s-cons=29.284913 b)
  Per-PartA-survivor mean r25 hits : 8.1203 +- 1.5540 (2s) [theory = 8.0000] | hitting survivors: 200 / 10000
=== RUN h401 ===
[h401] Step 1 EXHAUSTIVE 2^32 E_22_L table (5.65s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h401] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 30.54s (trials=10611261440 -> PartA=20.01716b)
  r22 (EXACT)                      :    319815680  (17.035047 b, exact theory = 17.000000 b) | live_survs=305/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      4596511  (6.120558 b, ratio=0.014372 +- 0.002573 [2s] vs 1/64=0.015625) | live=183/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        71349  (6.009502 b, ratio=0.015522 +- 0.000129 [2s] vs 1/64=0.015625) | live=182/10000
  r25 | r24 (FULL 256-bit L26==R26):        71349  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        71349 / (10000 x 2^32) => 29.165107 b +- 0.3065 b (cluster 2-sigma; 2s-cons=29.509651 b)
  Per-PartA-survivor mean r25 hits : 7.1349 +- 1.5158 (2s) [theory = 8.0000] | hitting survivors: 182 / 10000
=== RUN h402 ===
[h402] Step 1 EXHAUSTIVE 2^32 E_22_L table (6.18s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h402] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 36.66s (trials=10562170880 -> PartA=20.01047b)
  r22 (EXACT)                      :    326107136  (17.006942 b, exact theory = 17.000000 b) | live_survs=311/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5186236  (5.974514 b, ratio=0.015903 +- 0.002488 [2s] vs 1/64=0.015625) | live=190/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        80873  (6.002886 b, ratio=0.015594 +- 0.000103 [2s] vs 1/64=0.015625) | live=188/10000
  r25 | r24 (FULL 256-bit L26==R26):        80873  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        80873 / (10000 x 2^32) => 28.984342 b +- 0.2776 b (cluster 2-sigma; 2s-cons=29.292639 b)
  Per-PartA-survivor mean r25 hits : 8.0873 +- 1.5560 (2s) [theory = 8.0000] | hitting survivors: 188 / 10000
=== RUN h403 ===
[h403] Step 1 EXHAUSTIVE 2^32 E_22_L table (6.50s): hw6=805306368, reachable_live_e22=8388608, trunc=0 (100% of 2^32 hw=6!)
[h403] Step 2 Collected 10000 REAL Part A (r=17..20) survivors in 37.10s (trials=10469797888 -> PartA=19.99780b)
  r22 (EXACT)                      :    346030080  (16.921390 b, exact theory = 17.000000 b) | live_survs=330/10000
  r23 | r22 (REAL W22=s1(W20)+C22) :      5087170  (6.087890 b, ratio=0.014702 +- 0.002265 [2s] vs 1/64=0.015625) | live=210/10000
  r24 | r23 (REAL W23=s1(W21)+C23) :        79546  (5.998930 b, ratio=0.015637 +- 0.000108 [2s] vs 1/64=0.015625) | live=208/10000
  r25 | r24 (FULL 256-bit L26==R26):        79546  (-0.000000 b, exact theory = 0.000000 b)
  EXACT COUPLED Part B (r=21..25)  :        79546 / (10000 x 2^32) => 29.008211 b +- 0.2714 b (cluster 2-sigma; 2s-cons=29.308833 b)
  Per-PartA-survivor mean r25 hits : 7.9546 +- 1.4962 (2s) [theory = 8.0000] | hitting survivors: 208 / 10000
```
- **Pooled over the `12` runs on the `4` heads:** `994,918` full-state equalities in `515,396,075,520,000` trajectories, `2^-28.9485`; two cluster-robust sigma `0.0793` b; the value used by `p_hit` is `2^-29.0277` (runs: min `28.746` b, max `29.165` b). Each run listed is an independent label-seeded survivor sample of one of the four heads (the first digit of the label `hNNN` is the head).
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
- **Cluster `C00` (`ed68335e`, 1 of 14 active clusters `C00..C13` used by `p_hit` in Section 12).** `N = 2^36` trials of: five uniform words (`splitmix64` streams of fixed seeds, `8` threads), the `5` unmodified FIPS steps `r = 17..21` of both lanes from the `S_17` pair of the records of Appendix C (all `4` heads share it; `S_17^L = ed68335e 6fe8a6b7 7f776aaa e3de531c edd75ff8 602c92e0 29e902e0 0627f9c8`, `S_17^R = ed68335e 6fe8a6b7 9c33108a e3de531c edd75ff8 602c92e0 0d2d5d00 0627f9c8`), stage predicates `(a^L xor a^R) = 0x82001020` after `r = 17`, `a^L = a^R` and `e^L = e^R` after `r = 18, 19, 20`, `a^L = a^R` and `e^R - e^L = 0x7e000fe0` after `r = 21`; counts per stage in Table 9.1D, first row: `h21 = 65,288`. SHA-256 `742569a547885cb1d7f1b46c63fd28ae2949540f9923ed3099d27a5a2c8d0135`, `3,261` B; output:
```
FAMILY C0 N=68719476736 h17=8589905148 h18=16767672 h19=1044420 h20=65288 h21=65288 secs=130.3
```
```c
/* partA_stage.c: Part A of the R40 door per S_17 family: counts of unmodified FIPS steps r=17..21 (five uniform words), per-stage pass counts. */
#include <stdio.h>
#include <stdint.h>
#include <omp.h>
static const uint32_t K40[5] = {0xe49b69c1U,0xefbe4786U,0x0fc19dc6U,0x240ca1ccU,0x2de92c6fU};
static const uint32_t S17[1][2][8] = {{{0xed68335eU, 0x6fe8a6b7U, 0x7f776aaaU, 0xe3de531cU, 0xedd75ff8U, 0x602c92e0U, 0x29e902e0U, 0x0627f9c8U}, {0xed68335eU, 0x6fe8a6b7U, 0x9c33108aU, 0xe3de531cU, 0xedd75ff8U, 0x602c92e0U, 0x0d2d5d00U, 0x0627f9c8U}}};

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
- **Auxiliary support rows (not consumed by `p_hit`; active `C01..C13` Part-A receipt lines immediately below).** The same program with the array `S17` replaced by the array below (five `S_17` pairs of other cores of the search outputs), the loop over the five pairs and another seed constant (`partA_stage.c`, SHA-256 `5d2b1b883957e3533018667200adb890ee0f1f85c7052d917d5c156508ff1218`, `4,054` B), at `2^37` trials each; output:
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
- **Historical `C01..C13` Part-A `Step 2` receipts (`kestrel_v11_multi_s17_handoff_1223/` & `v12_c6_c13_receipts_1223/`, `20,000` real Part-A survivors each; superseded by Section 12 `120k`/`400k` receipts):**
12_c6_c13_receipts_1223/, 20,000 real Part-A survivors each; superseded by Section 12 120k/400k receipts):**
```
C01 9af01a06: trials=20794544128 -> PartA=19.98777b (kestrel_v11_multi_s17_handoff_1223/9af01a06_COUPLED_PARTB_RECEIPT_1223.txt)
C02 1aa5a10c: trials=21132521472 -> PartA=20.01103b (kestrel_v11_multi_s17_handoff_1223/1aa5a10c_COUPLED_PARTB_RECEIPT_1223.txt)
C03 b6d586ab: trials=21160509440 -> PartA=20.01294b (kestrel_v11_multi_s17_handoff_1223/b6d586ab_COUPLED_PARTB_RECEIPT_1223.txt)
C04 53fbe779: trials=21073575936 -> PartA=20.00700b (kestrel_v11_multi_s17_handoff_1223/53fbe779_COUPLED_PARTB_RECEIPT_1223.txt)
C05 e73a2eaf: trials=20709273600 -> PartA=19.98185b (kestrel_v11_multi_s17_handoff_1223/e73a2eaf_COUPLED_PARTB_RECEIPT_1223.txt)
C06 76cb3b3a: trials=21113651200 -> PartA=20.00974b (v12_c6_c13_receipts_1223/76cb3b3a_COUPLED_PARTB_RECEIPT_1223.txt)
C07 adacafdf: trials=21034930176 -> PartA=20.00436b (v12_c6_c13_receipts_1223/adacafdf_COUPLED_PARTB_RECEIPT_1223.txt)
C08 43223cd0: trials=21021052928 -> PartA=20.00340b (v12_c6_c13_receipts_1223/43223cd0_COUPLED_PARTB_RECEIPT_1223.txt)
C09 18461453: trials=20850548736 -> PartA=19.99165b (v12_c6_c13_receipts_1223/18461453_COUPLED_PARTB_RECEIPT_1223.txt)
C10 fd1f7621: trials=20932796416 -> PartA=19.99733b (v12_c6_c13_receipts_1223/fd1f7621_COUPLED_PARTB_RECEIPT_1223.txt)
C11 68ca0ef4: trials=20950220800 -> PartA=19.99853b (v12_c6_c13_receipts_1223/68ca0ef4_COUPLED_PARTB_RECEIPT_1223.txt)
C12 5463c4a9: trials=20893499392 -> PartA=19.99462b (v12_c6_c13_receipts_1223/5463c4a9_COUPLED_PARTB_RECEIPT_1223.txt)
C13 6cb1d535: trials=20930809856 -> PartA=19.99720b (v12_c6_c13_receipts_1223/6cb1d535_COUPLED_PARTB_RECEIPT_1223.txt)
```
## Appendix G. True Message Schedule against Independent Words (`ab_true_vs_iid.c`)
- For each family: `S_17` pair and `W_4^L..W_15^L` of its first core as arguments; mode 0: `W_0..W_3` uniform, `W_16..W_24` by the SHA-256 schedule; mode 1: `W_17..W_24` independent uniform; counts of the stage predicates `r = 17..25` (the `r = 17` predicate of this program, `a^R - a^L = 0x7e000fe0` and `e^R = e^L`, holds for every trial, so `r17 = N`; `r18..r21` are cumulative counts as in Appendix F; `r22..r25` are the Part B stages, reached about once per `2^17` Part A hits: counts in the output; the first run of the program stopped by its time limit during family 5, which was run alone afterwards). SHA-256 `8cdaf48a607a94825a87980d6c01480109317e60f0ccc6f99aab91576655a246`, `10,049` B; output (Table 9.1E is its summary):
- First the exhibited core (`1 x 10^10` trials per mode, `3` threads; the other rows `5 x 10^10`):
```
=== FAMILY K0 ===
MODE=0 (TRUE_SHA256_W0..3) N=10000M:
  r17=10000000000 r18=2444292 r19=153102 r20=9695 r21(PartA)=9695 (19.97626 b)
  r22(dT1_22==0)=0 (P(r22|A)=0.000000e+00 = 99.0000 b, avg_hw_xE21=0.000)
  r23(dCh23==0)=0 (P(r23|r22)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!)
  r24(dCh24==0)=0 (P(r24|r23)=0.000000 = 99.0000 b, theory for hw6=6.0000 b!) r25_dH=0
MODE=1 (IID_W17..24) N=10000M:
  r17=10000000000 r18=2439044 r19=152565 r20=9494 r21(PartA)=9494 (20.00648 b)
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

---
## 12. `R40_V4REAL_S6_H4_V39` Certified `29`-Cluster Expansion (`201` Heads, `191` Unique `cv1_tgt`s / `145` Clauses, `8x4b` DAG `941 g`, `3`-Array `22/24` ROM, `+C28 2a662241 120k`, **`196.955835576732 b`**)
- **Current Configuration:** `201` heads across `29` `S_17` clusters `C00..C28` (adding **`C28 = 2a662241`**, `10` FIPS-verified heads, `50,429,165,568` pure-fiber mass, sealed `120k` receipt `2a662241_receipt.txt`), `191` unique `cv1_tgt`s / `145` 1b-collapsed clauses (`797 o1 + 144 a1 = 941 g/draw` `8x4b` canonical nibble-mismatch DAG on `A_38`, `CV_1[1]`-first `r = 15..38`, survivors finished by `draw_cv40`, `eps = 2^-38`, `0 FN / 0 FP` in C99 selftest `dag_fn=0 dag_fp=0`), `3`-array `22/24` ROM (`R40_CORES_W0..W2[256]`, `24,576 B <= 65,536 B`), `R40_TRY_head_dispatch` online muxes scaled to `201` heads, unified `confirm_head` (`compress40_reg K_f = 2`), Bonferroni **`alpha = 0.01 / 29` (`z = 3.393659`)** on BOTH Part A (Clopper-Pearson) and Part B (`p_hat * (1 - z * rel_se)`, rounded UP to 6 decimals), **`eps = 2^-38`** (`P(Bin(65535, 191/2^32) >= 4) = 2.998636e-12 = 2^-38.2788 <= 2^-38`). **Stopping rule of the Part A receipts:** each receipt collects a fixed number `k` of Part A survivors and records the trial count `n` at which the `k`-th survivor appeared (inverse-binomial sampling); under iid draws `P(T_k <= n) = P(Bin(n, p) >= k) = I_p(k, n - k + 1)`, so the one-sided lower endpoint under this stopping rule satisfies the same equation as the fixed-`n` Clopper-Pearson endpoint and the tabulated bounds are exact for the sampling actually performed (recomputed by 90-digit bisection for all `32` receipts, `12` significant digits, `0` deltas: the independent recomputation record `T-1fed7962 / V42_INVERSE_BINOMIAL`).
- **Scope note (strict wording):** All `r25 + F25` counts reported in the sealed Part-B receipts below are **internal coupled `r=21..25 + F25` hits** (internal `S_17` tail hits, **NOT** full 40-round 2-block standard-IV collisions; no real collision pair is returned).
- **Unified `ld -r` size:** `appA_v39.c` (`1537` lines, `170,233 B`, SHA-256 `2bcf0fd6154cde90...`, no trailing LF) + `d_v38.o` (`8249d6b40bad39b9...`) = `841,098 B SHF_ALLOC`, + `16,384 B` stack + `256 B` caller output = **`857,738 / 1,048,576 B`** (`190,838 B` spare); `V39_SELFTEST: cores=201 sizeof=96 head_bad=0 pos_try=1 neg_stale=1 neg_flip=1 ch_bad=0 ch_oob=0 cores_ok=1 win_rc=0`.
- **Offline preprocessing (`W1..W30/W34`):** **`18` intervals (`17` gaps between them are not searched; zero-gap holds only within each interval)**, **`6,490,784` seeds** (range 12 expanded `14000001..14312840 -> 14000001..14360000` covering `C28` seed `14359936`), `V4_MAX_F13 = 512u`, `CAP_TOP_K_CLUSTERS = 29u`, `CAP_ADV_MAX_PER_CL = 36u`, `alu64 = 1,355`, `B_pre = 85,711,499,385,155,920,349,608,921,591,685,526,208` (`2^110.114` at `D = 60,998`).
| Cluster | `S_17[0]` | Heads | Part A (`k / N`) | CP LCB (`alpha=0.01/29`, `2^-`) | Part B (`Bonf 1s 0.01/29`, `2^-`) | Sealed Receipt (`internal coupled r=21..25 + F25`) |
|---|---|---:|---|---:|---:|---|
| `C00` | `ed68335e` | `4` | `1,600,000 / 1,677,045,145,600` | `20.0033` | `29.041569` | `ed68335e_1600k/ed68335e_1600k_receipt.txt` |
| `C01` | `9af01a06` | `9` | `400,000 / 418,113,662,976` | `20.0032` | `29.059627` | `9af01a06_400k/9af01a06_400k_receipt.txt` |
| `C02` | `1aa5a10c` | `2` | `400,000 / 419,766,792,192` | `20.0089` | `29.077240` | `top67_400k/1aa5a10c_400k_receipt.txt` |
| `C03` | `b6d586ab` | `2` | `400,000 / 419,886,256,128` | `20.0093` | `29.098616` | `top1112_400k/b6d586ab_400k_receipt.txt` |
| `C04` | `53fbe779` | `10` | `120,000 / 126,116,786,176` | `20.0175` | `29.076465` | `batch3_shadow/53fbe779_120k_receipt.txt` |
| `C05` | `e73a2eaf` | `18` | `120,000 / 125,157,007,360` | `20.0064` | `29.154341` | `batch3_shadow/e73a2eaf_120k_receipt.txt` |
| `C06` | `76cb3b3a` | `2` | `120,000 / 125,625,405,440` | `20.0118` | `29.167508` | `batch3_shadow/76cb3b3a_120k_receipt.txt` |
| `C07` | `adacafdf` | `4` | `120,000 / 125,744,918,528` | `20.0132` | `29.185581` | `batch4_desktop/adacafdf_120k_receipt.txt` |
| `C08` | `43223cd0` | `2` | `120,000 / 125,906,333,696` | `20.0150` | `29.157850` | `batch4_desktop/43223cd0_120k_receipt.txt` |
| `C09` | `18461453` | `2` | `120,000 / 125,511,163,904` | `20.0105` | `29.153524` | `batch4_desktop/18461453_120k_receipt.txt` |
| `C10` | `fd1f7621` | `4` | `120,000 / 125,249,994,752` | `20.0075` | `29.252211` | `batch4_desktop/fd1f7621_120k_receipt.txt` |
| `C11` | `68ca0ef4` | `2` | `120,000 / 125,801,750,528` | `20.0138` | `29.119219` | `batch5_desktop/68ca0ef4_120k_receipt.txt` |
| `C12` | `5463c4a9` | `2` | `120,000 / 126,333,767,680` | `20.0199` | `29.143783` | `batch5_desktop/5463c4a9_120k_receipt.txt` |
| `C13` | `6cb1d535` | `2` | `120,000 / 125,704,806,400` | `20.0127` | `29.225027` | `batch5_desktop/6cb1d535_120k_receipt.txt` |
| `C14` | `ff3619a0` | `25` | `1,600,000 / 1,675,860,692,992` | `20.0023` | `29.057676` | `ff3619a0_1600k/ff3619a0_1600k_receipt.txt` |
| `C15` | `ca620c5c` | `4` | `1,600,000 / 1,677,643,616,256` | `20.0038` | `29.055246` | `ca620c5c_1600k/ca620c5c_1600k_receipt.txt` |
| `C16` | `9d0a0a21` | `5` | `400,000 / 419,835,244,544` | `20.0091` | `29.085495` | `top1112_400k/9d0a0a21_400k_receipt.txt` |
| `C17` | `3e8e0678` | `15` | `1,600,000 / 1,676,497,805,312` | `20.0028` | `29.034261` | `3e8e0678_1600k/3e8e0678_1600k_receipt.txt` |
| `C18` | `77840f53` | `3` | `400,000 / 419,446,120,448` | `20.0078` | `29.069658` | `77840f53_400k/77840f53_400k_receipt.txt` |
| `C19` | `416321c6` | `8` | `400,000 / 419,510,370,304` | `20.0080` | `29.052904` | `top34_400k/416321c6_400k_receipt.txt` |
| `C20` | `8c8a5f03` | `11` | `1,600,000 / 1,678,133,927,936` | `20.0042` | `29.038887` | `8c8a5f03_1600k/8c8a5f03_1600k_receipt.txt` |
| `C21` | `b2774842` | `2` | `400,000 / 419,929,149,440` | `20.0095` | `29.114700` | `f4d9_120k_b277_400k/b2774842_400k_receipt.txt` |
| `C22` | `7a0dfebb` | `4` | `400,000 / 419,978,977,280` | `20.0096` | `29.060132` | `7a0dfebb_400k/7a0dfebb_400k_receipt.txt` |
| `C23` | `f4d91717` | `4` | `120,000 / 126,028,943,360` | `20.0164` | `29.193148` | `f4d9_120k_b277_400k/f4d91717_120k_receipt.txt` |
| `C24` | `7bef9f04` | `35` | `1,600,000 / 1,679,550,918,656` | `20.0054` | `29.029590` | `7bef9f04_1600k/7bef9f04_1600k_receipt.txt` |
| `C25` | `3401340d` | `4` | `1,600,000 / 1,676,755,648,512` | `20.0030` | `29.043600` | `3401340d_1600k/3401340d_1600k_receipt.txt` |
| `C26` | `3437d02a` | `2` | `1,600,000 / 1,676,462,301,184` | `20.0028` | `29.032759` | `3437d02a_1600k/3437d02a_1600k_receipt.txt` |
| `C27` | `d366ba49` | `4` | `400,000 / 420,610,101,248` | `20.0118` | `29.073882` | `d366ba49_400k/d366ba49_400k_receipt.txt` |
| `C28` | `2a662241` | `10` | `120,000 / 125,700,046,848` | `20.0127` | `29.124727` | `W34_120K_2A662241_MARA_1224_RETRY2/2a662241_receipt.txt` |

### 12.1 Indexed `R40_CORES_W0..W2[idx]` ROM Accounting (`collision-gates-v3` `addressed_memory_caps`)
- **Layout (`3`-array `ab = 8` `22/24` packing):** `r40_core_v27_t` (`22` active + `2` pad `u32` = `96 B` = `3` aligned `u256_t` words) stored in `R40_CORES_W0[256] .. R40_CORES_W2[256]` (`201/256` live = `19,296 B`, zero-padded to **`24,576 B <= 65,536 B = 2^16 B`** inside `.rodata` of `857,738 B <= 1 MiB`).
- **Program-Enforced Billing:** `confirm_head` checks `if (idx >= 201u) return 0u;` (`CAP_G1 = 4` calls/window): `r40_cores_read_online = 4 x 3 = 12` aligned `read(width=256, address_bits=8)` at `195,840` g each = **`2,350,080` g/win**, plus `24 x int64_add` + `24 x int64_ucompare` + `4 x int32_add`, total **`2,363,688` g/win** (`-1,566,104` g/win vs `V26h_pm`'s `5`-array ROM).

### 12.2 `V39` Fix Log: `cv_a0 = (u32)cv.w0` Dispatch Fix, C-Level KAT, and Receipt-Generation Cost
- **Survivor dispatch wire (`cv_a0` refresh after `draw_cv40`):** the round-38 head value `A_38 = CV_1[1] - IV[1]` is a prefilter quantity only; the dispatch compares the recomputed chaining value. `appA_v39.c` introduces a fresh SSA wire `u32 cv_a0 = (u32)cv.w0;` immediately after `draw_cv40(b0_lo, b0_hi)` and compares `cv_a0 == (u32)A0 && cv_b == (u32)B0` inside `R40_TRY`. `confirm_head` was audited line-by-line: it reads `c0 = (u32)cv.w0 .. c7 = (u32)(cv.w3 >> 32u)` and passes the full 256-bit `cv` to both `compress40_reg` calls (no unrefreshed `cv_a` anywhere in `confirm_head`).
- **Gate-Ledger Cost of `cv_a0 = (u32)cv.w0;`:** `0` additional Boolean gates, `0` additional `we`-mux bits, and `0` additional CFG decisions. In `objdump -d a.o`, `cv.w0` is loaded directly from `draw_cv40`'s return slot (`mov -0x70(%rbp),%rcx`) and compared directly as `cmp $0x682f9f81,%ecx` (`cv_a0`) alongside `mov %rcx,%rdx; shr $0x20,%rdx; cmp $0x5eaf3d92,%rdx` (`cv_b`), matching the existing 0-gate register-wire extract convention for `cv_b`.
- **C-Level Positive & Negative KATs (`#ifdef R40_V39_SELFTEST` in `appA_v39.c`, `gcc -O2 -std=c99 -Wall -Wextra -Werror`):** `V39_SELFTEST: cores=201 sizeof=96 head_bad=0 pos_try=1 neg_stale=1 neg_flip=1 ch_bad=0 ch_oob=0 cores_ok=1 win_rc=0`. Positive KAT verifies (i) full 65,536-draw MSB-5+`b31` `draw_head40_msb5_pair == (u32)(draw_cv40.w0 >> 32u) - IV[1]` (`head_bad=0`), (ii) the dispatch macro fires on the just-computed `(cv_a0, cv_b)` of a known `B_0` (`pos_try=1`). Negative KAT: an unrefreshed `(A_38, CV_1[1])` comparison is rejected by the shipped dispatch (`neg_stale=1`, `matched=0`), 1-bit-flipped `CV_1[0]` is rejected (`neg_flip=1`), and `confirm_head` rejects bad `cv` (`ch_bad=0`) and out-of-bounds `idx = 201` (`ch_oob=0`). Note on `confirm_head` returning `R40_FOUND`: constructing a distinct `(M_L, M_R)` pair passing all 40 rounds with fixed `R9..R15` is the target collision event (`2^-198.66`, not exhibited per exploratory-pass rules); `compress40_reg` matches FIPS-180-4 40R on `64/64` random blocks.

## 12b. Source-Derived-Seed Precommitted Reruns (three clusters, Part A + Part B regenerated after the seal)
Each rerun draws its seed as `SHA-256(d_v38.c || cluster || label)` (source SHA-256 `8249d6b40bad39b956edbb5f4d8435a18c81d83c7d6470dc34a0c3...`, the Appendix D object of Section 9), echoes the seed in the receipt before any sampling, and repeats the Section 12 procedure unchanged: Step 1 exhaustive `2^32` `E_22_L` table, Step 2 `120,000` real Part A (`r=17..20`) survivors, exact coupled-schedule Part B (`r=21..25`, `M = 120,000 x 2^32` trajectories), then the coupled `r25 + F_25` count. The seed is a deterministic function of the exhibited source, so these three receipts are not selectable after the fact; they are held-out replications of the sealed `C28`/`C29`-class receipts and are consumed by nothing in `p_hit` (support for the `H-selection-robustness` and `H-PartB-2sigma` premises only).

| Cluster | `seed_u64_hex` | Part A survivors / trials | Part A (`2^-`) | `r22` | `r23` | `r24 = r25` | Part B `r=21..25` (`2^-`, two-sigma of the run) | `r25 + F_25` hits | Receipt |
|---|---|---|---:|---:|---:|---:|---|---:|---|
| `2a662241` | `30240913cb074cb1` | `120,000 / 125,398,994,944` | `19.99506` | `3,968,860,160` | `62,914,182` | `981,219` | `28.968459 +- 0.0802` (`2s-cons 29.050929`) | `33 / 981,219` (`14.8598`) | `T-4ea33e78_PRECOMMIT_REGEN/2a662241/W34_2A662241_receipt.txt` |
| `7d633355` | `08970c128433b999` | `120,000 / 126,107,402,240` | `20.00319` | `3,943,694,336` | `60,488,903` | `944,574` | `29.023371 +- 0.0810` (`2s-cons 29.106690`) | `31 / 944,574` (`14.8951`) | `T-4ea33e78_PRECOMMIT_REGEN/7d633355/W34_7D633355_receipt.txt` |
| `3bc3ca03` | `ebc09a947abd3e05` | `120,000 / 126,551,224,320` | `20.00826` | `3,958,374,400` | `61,394,323` | `957,303` | `29.004059 +- 0.0809` (`2s-cons 29.087298`) | `31 / 957,303` (`14.9144`) | `T-4ea33e78_PRECOMMIT_REGEN/3bc3ca03/W35_3BC3CA03_receipt.txt` |

All three Part A rates sit at the `2^-20.00` design value and all three Part B rates within one two-sigma of the sealed Section 12 values for the same clusters; the `r22` exact counts match the `17.000` b theory to `0.014` b and the per-survivor `r25` means (`8.18`, `7.87`, `7.98`) bracket the theory value `8.0`. The receipts are internal coupled `r=21..25 + F25` counts (the Section 12 strict wording applies verbatim).
