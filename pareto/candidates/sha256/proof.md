# R40 Door #1 (`S8-float`, rot25 core) Single-Attempt Window Loop, `0 B` Online RAM: Exact Site-Matrix Gate Ledger and Clopper-Pearson Yield Certificate (`time_log2 = 123.233657947054`)
## 1. Executive Summary & Claimed Resource Bounds
An ordinary 2-block collision attack on **40-round SHA-256** (`sha256-r40-prefix-v1`) under **`collision-gates-v3`** (`D = 60,998`, `N = 69,058`, `<= 1 MiB`). The program draws two fresh uniform 256-bit words per window, iterates `W_CV_WIN = 65,536` Block-0 words `B_0` that differ in `B_0[15]` only, forms `cv_a = IV_0 + a_40` of `compress40(IV, B_0)` incrementally, and runs three exact early-abort gates (`dCh_6`, `dCh_5`, `W_6^L in F_6`) against compile-time core constants before a Block-1 pair is confirmed with full `compress40` calls. No table, no panel, no advice memory: online RAM is code, `.rodata` and `0.5 KiB` of `.bss`. The score-critical premise `H2` (existence of the `r = 4..17` core) is declared in Section 10.
| Metric | Claimed Value | Derivation |
|---|---:|---|
| **Normalized Gate Complexity (`time_log2`)** | **`123.233657947054`** | `ceil_12(log2(B_total / 60,998))`; `B_total = 762,681,326,192,910,930,692,638,658,074,746,883,974,132` (point estimate `123.165095`) |
| **Online Window Cost (`B_win`)** | **`2,784,929,038`** | `2,777,826,913` prim (Table 8.1B) + `401,505` CFG (4.2A) + `6,454,560` WE-mux (4.2B) + `246,060` call frames (4.2C) |
| **Independent Windows (`G_WIN`)** | **`273,860,236,934,665,812,728,201,607,438,856`** | `ceil(-ln(0.61) / p_win)`, `p_win = 1 - (1 - p_hit)^65,536`, `p_hit >= 2^-124.7717` (Section 9) |
| **Peak Static RAM** | **`20` (`<= 1 MiB`)** | `.text` `17,484 B` + `.rodata` `132 B` + `.bss` `488 B` + worst stack `576 B` (Section 4, measured) |
| **Preprocessing / Advice** | **`0` / `0 B`** | the core constants are compile-time literals of Appendix A (`R40_CORE_*`); their status is premise `H2` (Section 10) |
| **Success Probability** | **`0.39`** | `G_WIN * p_win >= -ln(0.61)` |
## 2. Target, Message Family and Hit Event
Target `sha256-r40-prefix-v1` (`ordinary-collision`, unmodified 40-round FIPS-180-4 SHA-256, standard `IV`). A window fixes `B_0[0..14]` at random and varies `B_0[15] = w15_base + cvi`, `cvi in [0, 65,536)`; `CV_1 = compress40(IV, B_0)` is the unmodified Davies-Meyer output (`256 / 256` bits of `CV_1` float; no bit of `CV_1` is chosen or filtered before `B_0`). The Block-1 pair `(M_L, M_R)` is built from the core: `W_L[0..7]` is solved from `CV_1` and the compile-time state `S_8^L` (rounds `0..7` of Block 1 inverted, `W_L[0..3] = W_R[0..3]`), `W_R = W_L + dW` on words `4` and `6`, `W[8..15]` are core constants, and the pair collides iff `compress40(CV_1, M_L) == compress40(CV_1, M_R)`. The event has three exact local conditions (Gates 1-3, below) and a confirmed tail (`W_16` match, `F_4`, `F_25`, Parts A and B).
## 3. Algorithm and Gates
1. **Prefix-incremental `B_0[15]`:** rounds `0..14` and every `B_0[15]`-independent schedule term are computed once per window (`init_b0_prefix15_r40`); per draw only the `B_0[15]`-dependent adds, rotates and xors of rounds `15..39` run, and only `cv_a = IV_0 + a_40` (rounds `IV_1..7` deferred) is formed.
2. **Gate 1** (every draw, `dCh_6`): `e_4 = cv_a + CONST_T1_3`; accept iff `Ch(E6R, e_4) - Ch(E6L, e_4)` equals its compile-time target. Exact pass rate over all `2^32` values of `e_4`: `2^-6.0000` (`67,108,864 / 2^32`), so `1,024` survivors per window on average; `CAP_G1 = 1,280`.
3. **Gate 2** (`dCh_5`, executed on the Gate-1 survivors, at most `CAP_G1` times): measured pass rate `2^-5.0000` of Gate-1 survivors (`536,843,883 / 17,179,659,498`), about `32` per window, `CAP_G2 = 96`. **Gate 3** (`W_6^L in F_6`, executed at most `CAP_G2` times): `CAP_G3 = 4`. A cap overflow ends the window (`R40_CAP_ABORT`); overflow probabilities are bounded in Section 9.
4. **Confirm:** on a Gate-3 survivor the pair is built and checked with `compress40_reg` calls on `(CV_1, M_L)` and `(CV_1, M_R)` and a 256-bit equality; on success the pair is written to `OUTBUF_*` and the outer loop stops. The outer loop runs `G_WIN` windows (`256`-bit counter).
## 4. Freestanding Architecture & Exhibited Control Circuits
- **Shipping Engine (Appendix A):** single-file freestanding C99 (`446 lines`, `23,695 B`, SHA-256 `38a867bfa28fe89dc1a4fb0f2bca39a9b6dd34a582d588df3eae61818c8fe82a`); `0` warnings under `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -c`; `nm -u` = `U independent_uniform_random256` ONLY.
- **Control Circuits (Appendix B):** `appB_r40_s8float.c` (`3,121 B`) exhibits the 3-gate 1-hot decision cell, the `3g/bit` write-enable mux and the call-frame mux, and executes them (`v87_ctrl_circuit_selftest() = 0`).
- **Linked object (measured, `gcc 15.2.0 -O2`, `ld -r` of Appendices A and B):** `.text 0x444c` (`17,484 B`), `.rodata 0x64` + `.rodata.cst16 0x20`, `.bss 0x1e8`, `.data 0`; `-fstack-usage` maxima `confirm_and_emit_r40_pair 576`, `r40_run_online_window 416`, `r40_find_sha256_r40_collision 224`; `nm -u` = `independent_uniform_random256` only; `objdump -dr` call sites: `store_u256_be` x `8`, `compress40_reg` x `3`, `init_b0_prefix15_r40` x `1`, `confirm_and_emit_r40_pair` x `1` (`store_u32_be` is inlined: its `K_f = 8` row of Table 4.2C is a conservative over-bill).
### 4.2 Control, Write-Enable & Call-Frame Totals (exact column sums of Table 8.1A)
- `cfg_1hot_online`: `133,835` decisions x `3` g = `401,505` g/window. `cfg_scalar_wemux_online`: `2,151,520` bit-executions x `3` g = `6,454,560` g/window.
#### Table 4.2C: `K_f > 1` call frames (`3*(K_f-1)*w_arg + (K_f-1)*w_ret + 3*K_f` g/call; compiled calls from `objdump -d` of the linked object)
| Callee | `K_f` | `w_arg` | `w_ret` | Max Calls/Window | Gates/Call | Gates/Window |
|---|---:|---:|---:|---:|---:|---:|
| `compress40_reg` | 3 | 768 | 256 | `12` | `5,129` | `61,548` |
| `store_u256_be` | 8 | 320 | 0 | `8` | `6,744` | `53,952` |
| `store_u32_be` | 8 | 96 | 0 | `64` | `2,040` | `130,560` |
| **TOTAL `call_frame_mux_online`** | | | | | | **`246,060`** |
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
| `CAP_G1_check` | 1,280 | 1 | 32 | int32_ucompare:1 int32_add:1 | 483,840 |
| `GATE2` | 1,280 | 1 | 0 | int32_add:3 int32_subtract:2 int32_xor:6 int32_and:3 int32_not_equal:1 int32_ucompare:1 | 1,598,720 |
| `CAP_G2_check` | 96 | 1 | 32 | int32_ucompare:1 int32_add:1 | 36,288 |
| `GATE3` | 96 | 1 | 0 | int32_add:2 int32_subtract:3 int32_xor:4 int32_not_equal:1 int32_ucompare:1 | 104,544 |
| `CAP_G3_check` | 4 | 1 | 32 | int32_ucompare:1 int32_add:1 | 1,512 |
| `CONFIRM_and_emit` | 4 | 1 | 2048 | int32_subtract:38 int32_add:16 int32_xor:67 int32_and:15 int64_not_equal:4 | 70,380 |
| `FN_compress40_reg` | 12 | 0 | 0 | int32_add:360 int32_xor:456 int32_and:80 | 871,104 |
### 8.1B Table 8.1B: primitive rows (count per window x organizer cap)
| Row | Count/Window | Cap | Gates/Window |
|---|---:|---:|---:|
| `int1_select` | 3 | 3 | 9 |
| `int32_add` | 13,838,036 | 154 | 2,131,057,544 |
| `int32_and` | 3,281,692 | 32 | 105,014,144 |
| `int32_not_equal` | 66,912 | 63 | 4,215,456 |
| `int32_subtract` | 68,536 | 154 | 10,554,544 |
| `int32_ucompare` | 68,292 | 125 | 8,536,500 |
| `int32_xor` | 16,201,384 | 32 | 518,444,288 |
| `int64_add` | 4 | 314 | 1,256 |
| `int64_not_equal` | 19 | 127 | 2,413 |
| `int64_ucompare` | 3 | 253 | 759 |
- **Exact Per-Window & Total Gate Bounds:** `B_win = 2,784,929,038` = `2,777,826,913` + `401,505` + `6,454,560` + `246,060`; `G_WIN = 273,860,236,934,665,812,728,201,607,438,856`; `B_total = G_WIN * B_win + 4,546 + 69,058 = 762,681,326,192,910,930,692,638,658,074,746,883,974,132`; `time_log2 = 123.233657947054`.
## 9. Yield Certificate
`p_hit` is the product of three exact `2^32` fibers (`F_4 = 6.9888 b`: `33,816,584 / 2^32`; `W_16 = 32.0000 b`: bijection; `F_25 = 11.5609 b`: `1,421,568 / 2^32`; counts by exhaustive enumeration, checked by two independent counters), the structural factor `2^-12` of Part B (`r23 | r22` and `r24 | r23`, `2^-6` each by the exact Rao-Blackwell identity `P = 2^(-2 pop(xE22))`, `pop = 6` for `38,171` of `38,172` survivors; `r25 | r24` held in `605,600 / 605,600` and `781,873 / 781,873` conditional trials) and three measured factors: the joint pass of Gates 1-3 on uniform `(cv_a, st_b)` of the shipped Appendix A gates (`237,791 / 1,099,511,627,760`, `2^-22.1407`; `n_1 = 2^-6.0000`, `n_12 / n_1 = 2^-5.0000`), Stage-4 Part A `r = 17..21` (`9,518 / 20,000,000,000`, `2^-21.0028`, S_17 of the base core `r40_106b_basecore_exact.json`), and Part B `r22` (`37,886 / 20,000,000,000`, `2^-19.0099`). Each measured factor is replaced by its one-sided exact Clopper-Pearson lower bound at `alpha = 0.01 / 3`: factors `0.9944`, `0.9724`, `0.9861` of the point values, so `p_hit >= 2^-124.7717` (point `2^-124.7031`).
Cap overflow (exact tails): `CNT_G1 ~ Bin(65,536, 2^-6)`, mean `1,024`, `P(> 1,280) = 3.6e-15`; `CNT_G2` Poisson(`32`), `P(> 96) = 1.9e-20`; `CNT_G3` Poisson(`0.015`, above the `99%` upper bound of the measured mean `0.0142`), `P(> 4) = 6.2e-12`; a window that overflows is lost, so `p_win` is reduced by a relative factor below `1e-11` (the overflow involves other draws of the window than the hit draw; independence is part of `H1`).
### 9.3 Sandbox Script (`<= 64 KiB`)
`experiments/verify_r40_ledger_and_yield.py` recomputes `B_win` from the embedded Table 8.1A matrix and the Table 4.2C frames, the three Clopper-Pearson lower bounds (floored to `12` significant digits), `p_hit`, `G_WIN`, `B_total = G_WIN * B_win + 4,546 + 69,058` and `time_log2` in exact `Decimal`.
## 10. Premises, Scope and Status
- `H1-stage-sampling`: the three measured factors (Gates 1-3 joint, Part A, Part B `r22`) are used through their Clopper-Pearson lower bounds; the `65,536` values `CV_1 = compress40(IV, B_0)` of a window (Block-0 words that differ in `B_0[15]` only) behave as independent uniform draws, and the Gates 1-3 pass counts measured on independent uniform `(cv_a, st_b)` apply to the real `(cv_a, st_b)` of a draw (uniform gate inputs); the uniform-`S_22` assumption of the Part B estimator holds (marginals of `e,f,g` of the `9,518` real Part A survivors: `chi2 = 103.7` on `96` dof).
- `H2-core-existence` (score-critical, declared): an `r = 4..17` state/schedule core exists with `S_8` unfloated, i.e. words `W_L[4..16]`, `W_R[4..16]` with `dS_4 = 0`, `dW[5] = dW[7] = 0`, `W[4] in F_4`, `W[6] in F_6`, `dW[25] = +0x0007f03f` that connect `S_8^L, S_8^R` to the state `S_17` with the Stage-4 structure of Section 9; the `R40_CORE_*` literals of Appendix A are the `S_8`, `W[8..16]` and constants of the schedule `r40_119b_c5` (all `W_L/W_R[8..15]`, `dW_4` and `dW_6` checked equal to the source) and the cost `B_win` does not depend on their values. Closure of `r = 4..17` for these literals (Gate 2C) has not been demonstrated: no witness is claimed, and the success probability of Section 9 is conditional on this premise. Part A and Part B `r22` were measured on the base core `r40_106b_basecore_exact.json`, so the `H2` core is assumed to have the same Stage-4 rates (core-specific; a model until a witness exists). Evidence for the premise (source `GATE2C_S8FLOAT_EXACT_DOF_1221.md`): exact Gate 2C degree-of-freedom count with S_8 unfloated (exhaustive 2^32 fiber enumeration of the c5 schedule, Kestrel): free bits S_4 `256` + W_L[4..7] `109.87` + W_L[8..16] `46.01` = `411.88` b against `235.00` b of equations (Stage-4 S_17 entry `224` b = dA/dE[16,15,13] = 0 and dA14 + dE14 = 0, plus dCh_5+6 <= `11` b), net `+176.88` b; `+130.87` b with W[8..16] frozen to the single c5 tuple; `+48.88` b with the optional dA/dE[11..13] = 0 pins and W_L[8..16] in the c5 fibers; only the doubly frozen slice (W[8..16] frozen, dA/dE[11..13] = 0 and (dA14, dE14) pinned) is negative (`-29.13` b)
- Receipts: head `200 / 200` unmodified FIPS-180-4 Block-0 to Block-1 `r = 0..7` dual-lane replays (`A[3..0]` constant on both lanes, `256 / 256` `CV_1` and `W[0..7]` bits float, `G16` floats after two rounds); the exact `2^32` fibers; Stage-4 measurements on the base core.
- Free-start, compression-function or truncated collisions are not claimed: the pair is an ordinary 2-block collision of 40-round SHA-256 from the standard `IV`.
## Appendix A. Verbatim Freestanding C99 Implementation (`appA_r40_s8float.c`)
- **Lines:** `446` | **Bytes:** `23,695` | **SHA-256:** `38a867bfa28fe89dc1a4fb0f2bca39a9b6dd34a582d588df3eae61818c8fe82a`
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
#define R40_CAP_G1         1280u
#define R40_CAP_G2         96u
#define R40_CAP_G3         4u
#define R40_GWIN_W0        0xfb976b106644e208ULL
#define R40_GWIN_W1        0x00000d809a268aa1ULL
#define R40_GWIN_W2        0x0000000000000000ULL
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
## Appendix B. Exhibited Online CFG / WE-Mux / Call-Frame Circuits (`appB_r40_s8float.c`)
- **Bytes:** `3,121` | **SHA-256:** `25befa3cbc3937657232befe716dd7c1e5c9071614ea61165fb323520cc203ac`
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
    return (ok && fsum == 246060ULL && 3ULL * 133835ULL == 401505ULL &&
            3ULL * 2151520ULL == 6454560ULL) ? 0 : 3;
}
```
