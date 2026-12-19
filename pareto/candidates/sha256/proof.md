# Classical Ordinary Collision Construction for 39-Round SHA-256 (`sha256-r39-prefix-v1`) Under `collision-gates-v3` (`83.9707g`, Zero Online Addressed Memory, `< 487 KiB` Peak RAM)

## 1. Executive Summary and `collision-gates-v3` Resource Contract

This document specifies, analyzes, and exhibits a complete freestanding C implementation of a classical ordinary collision algorithm for 39-round SHA-256 (`sha256-r39-prefix-v1`, FIPS 180-4 standard IV, standard 512-bit padding, steps `0..38`, full 256-bit feed-forward output) scored under `hashsmash-gate-tm-v3` / `collision-gates-v3` (`D = 59,073` gates per canonical 39-round complete hash, `N = 67,133` gates per two-block/one-block compression reference, one-MiB memory floor `2^{20}` bytes).

| Resource / Metric | Exact Value | Notes |
| :--- | :--- | :--- |
| Target profile | `sha256-r39-prefix-v1` | Standard IV, standard FIPS 180-4 padding, 128-byte (2-block + identical pad block) messages |
| Cost model / policy | `collision-gates-v3` / `hashsmash-gate-tm-v3` | `D = 59,073`, `N = 67,133`, `time_unit = canonical-complete-hash-equivalents` |
| Online `B_win` (per Super-Window) | `52,025,801,396` gates (`52.026B`) | All 25 online sites at `CAP+1`, `H_win = 49,170`, exact `G.STK.2` + `G.STK.3`, `0` online addressed memory |
| Super-Windows `G_WIN` | `21,520,735,814,908,770,036` | `ceil(0.4960 / (263.98 * 2^-73.278234 - 2^-94))`, `Pr_coins >= 0.391038 > 0.39` |
| Offline preprocessing (`ab=15`) | `1,021,353,948,601,476,412,609,416` gates | `preprocessing_log2 = 63.91` (all 4 offline phases `D0+D1..D3a+D3b+P0a/P1P2`), `< 2e-6` bit impact on `time_log2` |
| Total `time_log2` | `83.970659496728` | Exact upward-rounded 12-digit engine score (`-0.3451` bits below `da1014a` at `84.315742g`) |
| Peak memory (`memory_log2_bytes`) | `20` (`485,635 B` ELF + `<= 736 B` stack + `256 B` output `< 476 KiB`) | `562 KiB` headroom under `1 MiB`; zero memory penalty (`max(0, 20 - 20) = 0`) |
| Non-uniform advice | `400` bytes (`nonuniform_advice_log2_bytes = 9`) | `256 B` online `ADV_MEM[8]` (SHA-256 `ea3ac01995dba32a23909c29da8526217a3e134b1b6cc656045407f33dd1559b`) + `144 B` offline `D_PROF[36]` trail seed `<= 512 B` (all discovery/synthesis fully charged in `preprocessing_log2`) |
| Success probability | `>= 0.39` (analytic bound `>= 0.391038`) | Double-conservative `ln(300)` Maurer-Pontil EB 99% LCB on both `Z_w` (`n = 2,048`) and Wave-19C tail (`n = 512`) |

### Architectural Gains Over Prior Zero-RAM Constructions

Relative to the `ef0e26f8` zero-RAM v5.1 architecture (`86.3641g`) and the `da1014a` frontier (`84.3157g`), the present monolithic engine (`r39_v20_freestanding.c`, SHA-256 `33ca7a47de8aadacc12f7a09e8929f0575c3731010ff653eef71187a11dcb242`) combines six verified architectural improvements while keeping 100% fresh 512-bit block-0 sampling per chaining value (no `B_0[15]` reuse heuristic) and zero online addressed-memory operations:

1. **Neutral gauge shift `delta = 0x3f0001b8` on `190324_W12_E18Z` (`190324_lean_base`):** Preserves Steps `13..38` bit-for-bit (`S17L`, `S17R`, and the entire Wave-19C tail are invariant), aligns `4` top `F_0` cosets (`0x211fd776, 0x211fc776, 0x211f5776, 0x211f4776`) onto an identical `756`-row Stage-2 table (`252` active `(a2_0, f1)` pairs x `3` ways), and collapses `mid11` to a single bucket `0x3de` with `K_4` fitting in `10` `u256` planes (`320 B` total, shared across all `4` cosets).
2. **Exact `u128` (`2 x u64`) 8-block Stage-1 `11A_d18` filter:** Evaluates `1,024` `A` candidates (`2,048` including the Stage-1-invisible `A[31]` bit) in `156 int64_xor + 164 int64_and` fast-path operations with `p_F9 = 113/128` (`88.28%` vs `97/128` in `v5.1`).
3. **Topologically scheduled `2,044`-op `S3b` Stage-1.5 filter + unique-`u` `ru5` oracle:** Screens `256` lanes in parallel with `1,418 xor256 + 403 and256 + 223 or256` (`0` branches, `0` stack spills across `322` named volatile `.bss` registers), followed by a `191`-gate (`157 xor1 + 24 and1 + 10 or1`, plus `26` `not1` conservatively charged as `int1_xor` for `183` total) phase-1 oracle and `81`-gate (`81 xor1`, plus `11` `not1` conservatively charged as `int1_xor` for `92` total) phase-2 unique-`u` reconstruction (`1` candidate per branch, eliminating the `2x` ambiguity).
4. **Lockstep 6-stream DeMorgan `3-Way u252` Stage-2 engine:** Solves `X = cn2 - (s0(Y) - Y) == kap` directly with `320 B` shared `K4`, an exact 5-equation `kap_hi10p` predicate (`(hi10p & 0x0e4) == 0` and `hi10p[3] ^ hi10p[4] == 1`, `0` FP / `0` FN across all `128` valid `kap` values), `s2_vo(a,b) = ~((~a)&(~b))` DeMorgan lowering (`0` `or256` in Stage-2) giving an **exhaustively verified exact per-category worst-case bound** of `525 xor256 + 168 and256 + 0 or256 = 693 vec256` on `fast6`, `+20 xor256 + 1 and256` on `mid42` (unconditionally covering `S2_SC_R18_0 != S2_SC_R18_2`), and `+517 xor256 + 162 and256` on `fb` (unconditionally covering `S2_SC_R18_0 != S2_SC_R18_2` and the 6-stream DeMorgan mux) across `6` simultaneous streams (`0` stack spills), followed by direct scalar `reconstruct_y` + 3-bit `f10_ok` (`6 xor1 + 2 and1 = 8g` in `B_2`, conservatively charged `10g` = `8 int1_xor + 2 int1_and` by pricing the `2 not1` at `1g` each).
5. **Zero-table closed-form `u8`/`u16`/`u32` prefix-pruned Stage-3 with 1-per-CV best-tier selection and `r18_s18_ok` pre-filter:** Eliminates all Stage-3 lookup tables (`0` RAM), evaluates Level-0 (`<= 4*(CAP_F10_HIT+1)`) in `u8` arithmetic, Level-1 (`<= CAP_S3_L1+1`) in `u16` arithmetic, and Levels 2..6 (`<= CAP_S3_NODE+1`) in `u32` arithmetic, selects the single highest-tier `W_11` (`T1 > T2 > T3`) per CV strictly before inspecting Step 18, and gates the `2x` 39-round FIPS verifier behind exact `r18_s18_ok(W_18)` (`Pr = 2^-17`, cutting `H_win` to `49,170`).
6. **10-slot shift-register CV buffer (`CV_SLOT_0..9`):** Eliminates indexed CV lookup (`0` online addressed memory), maintains `>= 99.9%` full 256-lane batch utilization (`fl mean = 6,144.25` across `2,048` windows), and reduces `load_cv_slot` from `135` to `81` `select32` gates.

## 2. Target Specification and Fresh-Coin 2-Block Standard-IV Padding

The target `sha256-r39-prefix-v1` applies FIPS 180-4 padding (`0x80`, zeros to `56 mod 64`, 64-bit big-endian bit length) and runs rounds `0..38` of the SHA-256 compression function `F_39` starting from the standard IV `IV_256 = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)`.

Each candidate pair `(M_0, M_1)` consists of two 128-byte (two-block) messages sharing an identical fresh uniform 512-bit first block `B_0` drawn from two calls to `independent_uniform_random256`:
- `M_0 = B_0 || B_1^L` and `M_1 = B_0 || B_1^R`, where `B_1^R - B_1^L = dW[0..15] = (0,0,0,0,0,0,0,0, 0x80000000, 0xef002000, 0x80000000, 0xebfbcaa8, 0xffdfb000, 0, 0, 0) != 0`, so `M_0 != M_1` deterministically.
- Both messages have identical bit length `1024`, so FIPS 180-4 appends the identical third padding block `P = 0x80000000 || 0^13 || 0x00000000 || 0x00000400` to both.
- If `CV = F_39(IV_256, B_0)` and `F_39(CV, B_1^L) == F_39(CV, B_1^R)`, then the third compression `F_39(., P)` receives identical chaining state and identical block `P` on both branches, yielding an exact 256-bit ordinary collision `SHA256_39(M_0) == SHA256_39(M_1)`.
- Because every CV in every Super-Window uses a fresh independent 512-bit `B_0` (`49,152` full `F_39` evaluations per window charged at `N = 67,133`), the `49,152` CVs per Super-Window are mutually independent and identically distributed, with no `B_0[15]` prefix-caching heuristic.

## 3. Algebraic Core (`190324_lean_base`) and Theorems 1–3

### 3.1 Shifted Semi-Free-Start Core and Neutral Gauge Shift

Starting from the `190324_W12_E18Z` core (`b = 31`, `E18[17] = 0`) and applying the neutral gauge shift `delta = 0x3f0001b8` to `(A_4, E_8, F_8, W_12) -> (A_4 + delta, E_8 + delta, F_8 + delta, W_12 - delta)` leaves Steps `13..38` bit-identical (`S17L`, `S17R`, `dW[13..38]`, and the full Wave-19C tail are invariant):

- Shifted core words: `A4 = 0xef14219c`, `A5 = 0x20eaee07`, `A6 = 0xd736b916`, `A7 = 0xf0b4f3e8`, `E8 = 0xd2b083b0`, `E9 = 0xb2d3f140`, `E10 = 0x78c59f89`, `E11 = 0xd1bddb6a`, `F8 = 0x52b083b0`, `F9 = 0xa3c41100`, `F10 = 0xe636123e`, `F11 = 0xae95ddea`, `W12 = 0xf2a6d7e0`, `W13 = 0xe4051674`, `W14 = 0xc9a01073`, `W15 = 0xa720efdc`, `G16 = 0x51b403db`, `G17 = 0x4034517d`.
- Exact Step-17 states: `S17L = (0xc23b42b3, 0xcd420365, 0x16dfa319, 0x305a4209, 0xa43dfa5c, 0x64ada895, 0x2d879805, 0xab3e0ba8)` and `S17R = (0xc23b42b3, 0xc7400365, 0x36d3a159, 0xb0524249, 0xa538c25f, 0x64adaa95, 0x0d879805, 0xab3e0ba9)`.
- Derived online constants: `C_W11 = 0x23070e1e`, `E7_BASE = 0x61defe26`, `C_E6_BASE = 0xc37b18c1`, `R2_MASK = 0x1117e040`, `R2_VAL = 0x0012c000`, `W_FIX_M = 0x14044aa8`, `W_FIX_V = 0x14044000`.

### 3.2 Theorem 1 (Stage-1 `11A_d18` Exact `u128` Filter and 3-Bit `F_8`/`F_10` Identity)

For any 32-bit word `w`, `(s0(w + 0x80000000) - s0(w)) mod 2^32 == 0x10ffe000` holds if and only if `(s0(w)[13], s0(w)[24], s0(w)[28]) == (1, 0, 0)`, i.e., `b13 = w[20]^w[31]^w[16] = 1`, `b24 = w[31]^w[10]^w[27] = 0`, `b28 = w[3]^w[14]^w[31] = 0` (`6 xor1 + 2 and1 = 8g` in `B_2`, conservatively charged as `10g` = `8 int1_xor + 2 int1_and` by pricing the `2 not1` at `1g` each). Because `A[31]` flips `a0s[31]` and `e0s[31]` simultaneously without affecting bits `0..5` of `X_32 = X_v - F_0`, the Stage-1 `11A_d18` filter checks all `8` blocks x `128` lanes in `u128` bitsliced form and emits both `A[31] = 0` and `A[31] = 1` (`2,048` candidates per CV) using `S1_XV1 = _bt + (_s0a ^ 0x20040200) + (_s1e ^ 0x02100040)`. Fixing `A[18] = 1` lifts `F_9(W_9)` pass rate from `97/128` to `113/128` (exact over `14,464 / 16,384` carry-coupled `(A, B)` states). Verified exhaustive parity: `0 / 2,097,152` random and `0 / 2,359,296` corner mismatches.

### 3.3 Theorem 2 (Stage-1.5 Gray-Code 4-Coset `S3b` + Unique-`u` `ru5` and Stage-2 `3-Way u252`)

The four aligned `F_0` cosets `{0x211fd776, 0x211fc776, 0x211f5776, 0x211f4776}` share identical low 6 bits `0x36` and differ only at bits `12` (`0x1000`, shifted right 6 = `0x40`) and `15` (`0x8000`, shifted right 6 = `0x200`). Traversing them in Gray order `C0 -> C1 (+0x40) -> C3 (+0x200) -> C2 (-0x40)` uses `75 xor256 + 71 and256` gates across all four cosets (plus `4` `and256` validity masks). On each coset, `s15_filter_256` evaluates `32` 5-bit guess branches (`g = 4`, `msk = 0x70f`) in `1,418 xor256 + 403 and256 + 223 or256 = 2,044` B2 gates (`0` FN across `524,288` trials), and `ru5_phase1`/`ru5_phase2` uniquely recovers `u` (`0` FP across `2,097,152` trials).

In Stage-2, all `32,768` carry-locked `W_11` / `e_7` pairs under `190324_lean_base` map onto exactly `128` valid `kap` values characterized by:
- single middle bucket `mid11 = 0x3de`,
- four low-11 residues `{0x28c, 0x38c}` (Group 0, `f1 = 0`, `116` lanes) and `{0x290, 0x390}` (Group 1, `f1 = 1`, `136` lanes),
- `32` high-10 residues `hi10p = ((X - 0x00400000) >> 22) & 0x3ff` characterized exactly by `(hi10p & 0x0e4) == 0` and `hi10p[3] ^ hi10p[4] == 1` (`0` FP / `0` FN across all `1,024` `hi10p` values),
- `252` base rows `a2_0` (all satisfying `a8 = a9 = 0`, stored in `10` shared `u256` planes = `320 B` across all `4` cosets) replicated across `3` lockstep ways `(Way 0, Way 1 = a2_0|0x100, Way 2 = k0+0x100)` x `2` `u14` parities = `6` streams. Verified parity: `0` FP / `0` FN / `0` pad leakage across `1,814,400` lane checks.

### 3.4 Theorem 3 (Closed-Form `u8`/`u16`/`u32` Stage-3 Prefix Tree and Exact `r18_s18_ok`)

Given `(S3_Y, S3_CW2, S3_CN2, S3_FIB)` passing `f10_ok(W_10)`, `S3_KAP = S3_CN2 - (s0(S3_Y) - S3_Y)` fixes `e_7` up to `4 * 2^6 = 256` candidate positions generated by `S3_BASE` plus offsets `{d0, 0x10, 0x400, 0x80000, 0x200000, 0x8000000, 0x40000000}`:
- Level 0 (`4` iterations, algebraically `<= 4*(CAP_F10_HIT+1)`) tests bits `0..3` of `maj(A4, a3, A2) - ch(E8, e7, e6) == FIB` in narrow `u8` (`s3_pfx4_ok`),
- Level 1 (`<= CAP_S3_L1+1`) tests bits `0..9` in narrow `u16` (`s3_pfx10_ok`),
- Levels 2..6 (`<= CAP_S3_NODE+1`) test bits `0..18, 0..20, 0..26, 0..29, 0..31` in `u32` (`s3_pfx_ok`) plus `(e6^e7)[31] == 0`, `f8_ok(W_8)`, and `f11_tier(W_11)`.
- Among all valid `(e_7, W_8, W_11)` leaves for a CV, `stage3_check_y` emits at most ONE good pair per CV, deterministically preferring `T1 > T2 > T3` strictly as a function of `W_11` (before evaluating `W_18` or Steps `18..38`), then sets `CV_SLOT.done = 1` and `HTC_DONE = 1` so no second pair is ever emitted for that CV.
- The single emitted pair computes `W_18 = s1(CORE_G16) + W_11 + s0(W_3) + S3_Y` and checks `r18_s18_ok(W_18)` (bit-identical to Wave-19C `kernel_exact_r18_scan`: `E18L & 0x01153a43 == 0x00140040`, `A18R - A18L == 0x80000000`, `E18R == E18L`, `A19L == A19R`, `E19R - E19L == 0xfff00040`), invoking `test_verified_good_pair()` (`2 x compress39_ver_reg`) only on survivors (`<= CAP_G_R18 + 1 = 9`).

## 4. Exact `< 500 KiB` Static Memory Map and Complete Freestanding Engine

Compiling `r39_v20_freestanding.c` with:
```sh
gcc -std=c11 -ffreestanding -Os -mavx2 -fno-builtin -fno-tree-loop-distribute-patterns     -fstack-usage -Wall -Wextra -Werror -Wuninitialized -c r39_v20_freestanding.c
```
succeeds with `0` warnings and `nm -u` containing ONLY `U independent_uniform_random256`.

| Region | Exact Size (bytes) | Notes |
| :--- | ---: | :--- |
| ELF `.text` | `441,477` | `< 2^19` bytes (validates 32-bit PC in Appendix `G.BR`) |
| ELF `.data` (`ADV_MEM[8]`) | `256` | Exact 256-byte online advice (+ `144 B` offline `D_PROF[36]` -> `400 B <= 2^9 B`, `nonuniform_advice_log2_bytes = 9`) |
| ELF `.bss` (fixed online regs + offline scratch) | `42,960` | Online `.bss` + `OFF_SCRATCH` (`<= 2^15` words, offline-only) |
| ELF `.rodata` + `.rodata.cst16` + `.comment` + `.note` + `.eh_frame` | `942` | Read-only constants and metadata |
| Peak call-chain stack (`.su` static/bounded) | `<= 736` | Offline peak `160 + 576 = 736 B`; online peak `160 + 96 + 32 + 16 + 32 + 16 + 56 + 32 + 64 = 504 B` |
| Caller output buffers (`out_m0[128], out_m1[128]`) | `256` | Written once on `FOUND` |
| **Total peak RAM** | **`<= 486,627 B`** | **`< 476 KiB`, headroom `561,949 B` below `1 MiB` (`memory_log2_bytes = 20`)** |

Static P4 syntax verification over the entire online engine (`@@ONLINE_P4_START@@` through `run_r39_v20_online_window`): `'[' = 0`, `']' = 0`, `'->' = 0`, `'*' = 0`, variable shifts `= 0`, and `objdump -dr` confirms `indexed_mem = 0` across all `14` online functions.

### Complete Verbatim Freestanding Engine (`r39_v20_freestanding.c`, SHA-256 `33ca7a47de8aadacc12f7a09e8929f0575c3731010ff653eef71187a11dcb242`)

```c
/* ============================================================================
 * r39_v20_freestanding.c -- Zero-Addressed-Memory 190324_lean_base SHA-256 R39 Engine
 *   - collision-gates-v3 / hashsmash-gate-tm-v3 compliant (<= 1 MiB RAM, M_log2=20)
 *   - ZERO pointer dereferences (*, ->), ZERO array indexing ([...]),
 *     ZERO variable shifts, ZERO online addressed-memory ops across ALL of online P4!
 *   - Core: 190324_W12_E18Z (b=31, E18[17]=0, best_delta=0x3f0001b8, 4 aligned F0 cosets)
 *   - Stage-1:  11A_d18 exact u128 (2 x u64) 8-block filter (p_F9 = 113/128, A[31] 2x free)
 *   - Stage-1.5: 2,044-op topologically-ordered S3b filter + 191g/81g unique-u ru5 oracle
 *   - Stage-2:  6-stream lockstep 3-Way u252 (320 B shared K4, exact 5-eq kap_hi10p)
 *   - Stage-3:  Zero-table closed-form bit-prefix pruned e7 + 1-per-CV best-tier + R18 filter
 *   - Compiles cleanly with:
 *       gcc -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage \
 *           -Wall -Wextra -Werror -Wuninitialized -c r39_v20_freestanding.c
 * ============================================================================ */
#include <stdint.h>

#ifndef FREESTANDING_PRIMS_DEFINED
#define FREESTANDING_PRIMS_DEFINED
typedef uint8_t  u1;
typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

typedef uint64_t u128_v __attribute__((vector_size(16)));
typedef union { u128_v v; struct { u64 w0, w1; }; } u128_t;
typedef uint64_t u256_v __attribute__((vector_size(32)));
typedef union { u256_v v; struct { u64 w0, w1, w2, w3; }; } u256_t;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define NOINLINE      static __attribute__((noinline))
#endif

#define FOUND     1
#define NOT_FOUND 0
#define CAP_ABORT 3

/* Narrow & integer primitives (explicitly typed for collision-gates-v3 accounting) */
ALWAYS_INLINE u1  not1(u1 a)               { return (u1)(a ^ 1u); }
ALWAYS_INLINE u1  x1(u1 a, u1 b)           { return (u1)((a ^ b) & 1u); }
ALWAYS_INLINE u1  a1(u1 a, u1 b)           { return (u1)((a & b) & 1u); }
ALWAYS_INLINE u1  o1(u1 a, u1 b)           { return (u1)((a | b) & 1u); }
ALWAYS_INLINE u1  eq1(u1 a, u1 b)          { return (u1)(((a ^ b) & 1u) ^ 1u); }
ALWAYS_INLINE u1  select1(u1 s, u1 a, u1 b)     { return s ? a : b; }
ALWAYS_INLINE u8  add8(u8 a, u8 b)         { return (u8)(a + b); }
ALWAYS_INLINE u8  sub8(u8 a, u8 b)         { return (u8)(a - b); }
ALWAYS_INLINE u8  and8(u8 a, u8 b)         { return (u8)(a & b); }
ALWAYS_INLINE u8  xor8(u8 a, u8 b)         { return (u8)(a ^ b); }
ALWAYS_INLINE u8  or8(u8 a, u8 b)          { return (u8)(a | b); }
ALWAYS_INLINE u16 add16(u16 a, u16 b)      { return (u16)(a + b); }
ALWAYS_INLINE u16 sub16(u16 a, u16 b)      { return (u16)(a - b); }
ALWAYS_INLINE u16 and16(u16 a, u16 b)      { return (u16)(a & b); }
ALWAYS_INLINE u16 or16(u16 a, u16 b)       { return (u16)(a | b); }
ALWAYS_INLINE u16 xor16(u16 a, u16 b)      { return (u16)(a ^ b); }
ALWAYS_INLINE u8  select8(u1 s, u8 a, u8 b)     { return s ? a : b; }
ALWAYS_INLINE u16 select16(u1 s, u16 a, u16 b)  { return s ? a : b; }
ALWAYS_INLINE u32 select32(u1 s, u32 a, u32 b)  { return s ? a : b; }
ALWAYS_INLINE u64 select64(u1 s, u64 a, u64 b)  { return s ? a : b; }

ALWAYS_INLINE u1 pick16_b(u16 w, u1 b0, u1 b1, u1 b2, u1 b3) {
    u8 x8 = select8(b3, (u8)(w >> 8u), (u8)w);
    u1 q0 = select1(b2, (u1)((x8 >> 4u) & 1u), (u1)((x8 >> 0u) & 1u));
    u1 q1 = select1(b2, (u1)((x8 >> 5u) & 1u), (u1)((x8 >> 1u) & 1u));
    u1 q2 = select1(b2, (u1)((x8 >> 6u) & 1u), (u1)((x8 >> 2u) & 1u));
    u1 q3 = select1(b2, (u1)((x8 >> 7u) & 1u), (u1)((x8 >> 3u) & 1u));
    return select1(b1, select1(b0, q3, q2), select1(b0, q1, q0));
}

ALWAYS_INLINE u16 ctz16(u16 x)        { return (u16)__builtin_ctz((u32)x); }
ALWAYS_INLINE u32 ctz32(u32 x)        { return (u32)__builtin_ctz(x); }
ALWAYS_INLINE u64 or64(u64 a, u64 b)  { return a | b; }
ALWAYS_INLINE u64 pk2(u32 lo, u32 hi) { return (u64)lo | ((u64)hi << 32u); }

ALWAYS_INLINE u128_v vn128(u128_v a)            { return ~a; }
ALWAYS_INLINE u128_v vx128(u128_v a, u128_v b)  { return a ^ b; }
ALWAYS_INLINE u128_v vxn128(u128_v a, u128_v b) { return ~(a ^ b); }
ALWAYS_INLINE u128_v va128(u128_v a, u128_v b)  { return a & b; }
ALWAYS_INLINE u128_v vd128(u128_v a, u128_v b)  { return ~((~a) & (~b)); }

ALWAYS_INLINE u256_t u256_mk4(u64 a, u64 b, u64 c, u64 d) { u256_t r; r.v = (u256_v){a, b, c, d}; return r; }
ALWAYS_INLINE u256_t u256_zero(void) { return u256_mk4(0ULL, 0ULL, 0ULL, 0ULL); }
ALWAYS_INLINE u256_t u256_ones(void) { return u256_mk4(~0ULL, ~0ULL, ~0ULL, ~0ULL); }
ALWAYS_INLINE u256_v vn(u256_v a)            { return ~a; }
ALWAYS_INLINE u256_v vx(u256_v a, u256_v b)  { return a ^ b; }
ALWAYS_INLINE u256_v vxn(u256_v a, u256_v b) { return ~(a ^ b); }
ALWAYS_INLINE u256_v va(u256_v a, u256_v b)  { return a & b; }
ALWAYS_INLINE u256_v vo(u256_v a, u256_v b)  { return a | b; }
ALWAYS_INLINE u256_v vd(u256_v a, u256_v b)  { return ~((~a) & (~b)); }
ALWAYS_INLINE u1 u256_nz(u256_t v) { return (u1)(or64(or64(v.w0, v.w1), or64(v.w2, v.w3)) != 0ULL); }

ALWAYS_INLINE u256_t add256(u256_t a, u64 imm) {
    u64 s0 = a.w0 + imm, c0 = (s0 < a.w0) ? 1ULL : 0ULL;
    u64 s1 = a.w1 + c0,  c1 = (s1 < a.w1) ? 1ULL : 0ULL;
    u64 s2 = a.w2 + c1,  c2 = (s2 < a.w2) ? 1ULL : 0ULL;
    u64 s3 = a.w3 + c2;
    return u256_mk4(s0, s1, s2, s3);
}
ALWAYS_INLINE u1 uorder256_lt(u256_t a, u256_t b) {
    if (a.w3 != b.w3) { return (a.w3 < b.w3) ? 1u : 0u; }
    if (a.w2 != b.w2) { return (a.w2 < b.w2) ? 1u : 0u; }
    if (a.w1 != b.w1) { return (a.w1 < b.w1) ? 1u : 0u; }
    return (a.w0 < b.w0) ? 1u : 0u;
}

ALWAYS_INLINE u32 rotr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
ALWAYS_INLINE u32 S0(u32 x) { return rotr32(x, 2u) ^ rotr32(x, 13u) ^ rotr32(x, 22u); }
ALWAYS_INLINE u32 S1(u32 x) { return rotr32(x, 6u) ^ rotr32(x, 11u) ^ rotr32(x, 25u); }
ALWAYS_INLINE u32 s0(u32 x) { return rotr32(x, 7u) ^ rotr32(x, 18u) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return rotr32(x, 17u) ^ rotr32(x, 19u) ^ (x >> 10u); }
ALWAYS_INLINE u32 ch32(u32 x, u32 y, u32 z)  { return (x & y) ^ ((~x) & z); }
ALWAYS_INLINE u32 maj32(u32 x, u32 y, u32 z) { return (x & y) ^ (x & z) ^ (y & z); }

/* Exact b=31 F_8, F_10 (3-bit exact identity: 6 xor1 + 2 and1 = 8g in B2, conservatively charged 10g via 2 not1 as int1_xor) and F_9 */
ALWAYS_INLINE u1 f8_ok(u32 w) {
    u1 b13 = x1(x1((u1)((w >> 20u) & 1u), (u1)((w >> 31u) & 1u)), (u1)((w >> 16u) & 1u));
    u1 b24 = x1(x1((u1)((w >> 31u) & 1u), (u1)((w >> 10u) & 1u)), (u1)((w >> 27u) & 1u));
    u1 b28 = x1(x1((u1)((w >> 3u)  & 1u), (u1)((w >> 14u) & 1u)), (u1)((w >> 31u) & 1u));
    return a1(a1(b13, not1(b24)), not1(b28));
}
ALWAYS_INLINE u1 f10_ok(u32 w) { return f8_ok(w); }
ALWAYS_INLINE u1 f9_ok(u32 w)  { return (u1)((s0(w + 0xef002000u) - s0(w)) == 0x06020000u); }

ALWAYS_INLINE u8 f11_tier(u32 w11) {
    u32 d = s0(w11 + 0xebfbcaa8u) - s0(w11);
    if (d == 0x3ffe7cbfu || d == 0x40017cbfu) { return 1u; }
    if (d == 0x3ffd7cbfu || d == 0x40027cbfu) { return 2u; }
    return 3u;
}

extern void independent_uniform_random256(u256_t *out);

/* ============================================================================
 * Compact Non-Uniform Advice ADV_MEM[8] (256 B = 2^8 B online; + 144 B offline D_PROF[36] = 400 B <= 2^9 B)
 * Byte-for-byte identical to DISC_MEM.out_adv[8][4] produced by freestanding
 * p0_discover_advice_bounded_v20.c (Appendix G.ADV, SHA-256 = ea3ac019...559b):
 *   Words [0..13] : shifted 190324_lean_base core (A4..A7, E8..E11, W12..W15, G16, G17)
 *   Words [14..18]: sparse 5-word differential dW[8..12]
 *   Words [19..22]: shifted right-branch E8..E11 (F8..F11); Word [23]: best_delta=0x3f0001b8
 *   Words [24..27]: top-4 aligned F0 cosets (0x211fd776, 0x211fc776, 0x211f5776, 0x211f4776)
 *   Words [28..43]: S17L[0..7] & S17R[0..7] (re-verified live in phase_P0a_find_core)
 *   Words [44..62]: r2m/r2v, w_fix_m/v, kap_lo11, mid11, n_rows, S18_E_MASK/VAL, invariant S3b/ru5 params, FNV-1a
 * ============================================================================ */
u256_t ADV_MEM[8] = {
    { .v = { 0x20eaee07ef14219cULL, 0xf0b4f3e8d736b916ULL, 0xb2d3f140d2b083b0ULL, 0xd1bddb6a78c59f89ULL } },
    { .v = { 0xe4051674f2a6d7e0ULL, 0xa720efdcc9a01073ULL, 0x4034517d51b403dbULL, 0xef00200080000000ULL } },
    { .v = { 0xebfbcaa880000000ULL, 0x52b083b0ffdfb000ULL, 0xe636123ea3c41100ULL, 0x3f0001b8ae95ddeaULL } },
    { .v = { 0x211fc776211fd776ULL, 0x211f4776211f5776ULL, 0xcd420365c23b42b3ULL, 0x305a420916dfa319ULL } },
    { .v = { 0x64ada895a43dfa5cULL, 0xab3e0ba82d879805ULL, 0xc7400365c23b42b3ULL, 0xb052424936d3a159ULL } },
    { .v = { 0x64adaa95a538c25fULL, 0xab3e0ba90d879805ULL, 0x0012c0001117e040ULL, 0x1404400014044aa8ULL } },
    { .v = { 0x000002900000028cULL, 0x000003900000038cULL, 0x000002f4000003deULL, 0x0014004001153a43ULL } },
    { .v = { 0x0000019300000004ULL, 0x00000018000000dfULL, 0x000080000000000aULL, 0x00000000319770dbULL } }
};

static const u256_t IV_256 = { .v = { 0xbb67ae856a09e667ULL, 0xa54ff53a3c6ef372ULL, 0x9b05688c510e527fULL, 0x5be0cd191f83d9abULL } };
/* Exact G_WIN = 21,520,735,814,908,770,036 (MP-EB ln300 Z_LB=263.98, Wave-19C -73.278234, Pr_coins >= 0.391038) */
static const u256_t G_WIN_256 = { .v = { 0x2aa90333b0a9f6f4ULL, 1ULL, 0ULL, 0ULL } };

/* Derived runtime core constants (written once in P0a/P1P2, read-only in P4) */
static volatile u32 CORE_A4, CORE_A5, CORE_A6, CORE_A7, CORE_E8, CORE_E9, CORE_E10, CORE_E11;
static volatile u32 CORE_W12, CORE_W13, CORE_W14, CORE_W15, CORE_G16, CORE_G17;
static volatile u32 S1_W14, S1_W15, C_W9_BASE, E7_BASE, C_E6_BASE, C_W11;
static volatile u32 R2_MASK_R, R2_VAL_R, W_FIX_M_R, W_FIX_V_R;
static volatile u32 R18_T1B_L, R18_T2_L, R18_T1B_R, R18_T2_R;
static volatile u32 S17L_0, S17L_1, S17L_2, S17L_3, S17L_4, S17L_5, S17L_6, S17L_7;
static volatile u32 S17R_0, S17R_1, S17R_2, S17R_3, S17R_4, S17R_5, S17R_6, S17R_7;
static u32 F0_0_R, F0_1_R, F0_2_R, F0_3_R;

/* ============================================================================
 * OFFLINE SCRATCH (.bss, NEVER read or written during online P4)
 * ============================================================================ */
typedef struct {
    u32 adv[64];
    u32 kap_list[128];
    u8  seen_a2[4][2048];
    u16 g0_a2[256];
    u16 g1_a2[256];
    u32 w11_stk_w[40];
    u8  w11_stk_b[40];
    u8  w11_stk_br[40];
    u64 dp_up[4];
    u64 dp_nup[4];
    u16 a2_stk_v[64];
    u8  a2_stk_b[64];
    u8  a2_stk_s[64];
} off_scratch_t;

static off_scratch_t OFF_SCRATCH;
_Static_assert(sizeof(off_scratch_t) <= 32768u * 32u, "OFF_SCRATCH <= 2^15 u256 words (ab=15)");

static const u32 K39_OFF[20] = {
    0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u,
    0x3956c25bu, 0x59f111f1u, 0x923f82a4u, 0xab1c5ed5u,
    0xd807aa98u, 0x12835b01u, 0x243185beu, 0x550c7dc3u,
    0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u,
    0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu
};

static void off_u256_setbit(u256_t *v, u32 lane) {
    u32 limb = lane >> 6u, bit = lane & 63u;
    if (limb == 0u) { v->w0 |= (1ULL << bit); }
    else if (limb == 1u) { v->w1 |= (1ULL << bit); }
    else if (limb == 2u) { v->w2 |= (1ULL << bit); }
    else { v->w3 |= (1ULL << bit); }
}

/* Forward declaration of K4 fixed .bss globals (defined in stage2_3way_u252_leanbase.inc) */
static volatile u256_t K4_A2_0, K4_A2_1, K4_A2_2, K4_A2_3, K4_A2_4, K4_A2_5;
static volatile u256_t K4_A2_6, K4_A2_7, K4_A2_10, K4_MF1;

/* ============================================================================
 * PHASE P0a: Unpack ADV_MEM, verify Steps 8..17 L/R core & apply best_delta
 * ============================================================================ */
NOINLINE int phase_P0a_find_core(void) {
    off_scratch_t *s = &OFF_SCRATCH;
    for (u32 i = 0u; i < 8u; i++) {
        u256_t v = ADV_MEM[i];
        s->adv[i * 8u + 0u] = (u32)(v.w0);
        s->adv[i * 8u + 1u] = (u32)(v.w0 >> 32u);
        s->adv[i * 8u + 2u] = (u32)(v.w1);
        s->adv[i * 8u + 3u] = (u32)(v.w1 >> 32u);
        s->adv[i * 8u + 4u] = (u32)(v.w2);
        s->adv[i * 8u + 5u] = (u32)(v.w2 >> 32u);
        s->adv[i * 8u + 6u] = (u32)(v.w3);
        s->adv[i * 8u + 7u] = (u32)(v.w3 >> 32u);
    }
    /* Verify FNV-1a integrity checksum over words 0..61 */
    u32 ck = 0x811c9dc5u;
    for (u32 i = 0u; i < 62u; i++) { ck ^= s->adv[i]; ck *= 0x01000193u; }
    if (ck != s->adv[62]) { return 0; }
    u32 a4 = s->adv[0], a5 = s->adv[1], a6 = s->adv[2], a7 = s->adv[3];
    u32 e8 = s->adv[4], e9 = s->adv[5], e10 = s->adv[6], e11 = s->adv[7];
    u32 w12 = s->adv[8], w13 = s->adv[9], w14 = s->adv[10], w15 = s->adv[11];
    u32 g16 = s->adv[12], g17 = s->adv[13];
    u32 dw8 = s->adv[14], dw9 = s->adv[15], dw10 = s->adv[16], dw11 = s->adv[17], dw12 = s->adv[18];
    u32 f8 = s->adv[19], f9 = s->adv[20], f10 = s->adv[21], f11 = s->adv[22];
    if (dw8 != 0x80000000u || dw9 != 0xef002000u || dw10 != 0x80000000u ||
        dw11 != 0xebfbcaa8u || dw12 != 0xffdfb000u) { return 0; }
    if ((f8 - e8) != 0x80000000u) { return 0; }

    /* Derive exact Step-10 Ch differential constraints on e7 (r2m, r2v) */
    u32 e7_ref = 0x0012c000u;
    u32 dch10 = ch32(f9, f8, e7_ref) - ch32(e9, e8, e7_ref);
    /* Verify dCh10 matches Step-10 state equation: dE10 = dA6 + dE6 + dS1(E9) + dCh10 + dW10 */
    u32 r2m = e9 ^ f9, r2v = 0u;
    int br = 0;
    for (u32 b = 0u; b < 32u; b++) {
        u32 c0 = (e9 >> b) & 1u, c1 = (f9 >> b) & 1u;
        u32 e8b = (e8 >> b) & 1u, f8b = (f8 >> b) & 1u, tb = (dch10 >> b) & 1u;
        if (c0 != c1) {
            for (u32 e7b = 0u; e7b < 2u; e7b++) {
                int df = (int)(c1 ? f8b : e7b) - (int)(c0 ? e8b : e7b) - br;
                if ((u32)(df & 1) == tb) {
                    if (e7b) { r2v |= (1u << b); }
                    br = (df < 0) ? 1 : 0;
                    break;
                }
            }
        } else {
            int df = (c0 ? ((int)f8b - (int)e8b) : 0) - br;
            br = (df < 0) ? 1 : 0;
        }
    }
    /* Derive exact W11 carry-lock mask for dW11 = 0xebfbcaa8 */
    u32 canon_dx = s1(s0(0x80000000u));
    u32 carry = canon_dx ^ dw11;
    u32 w_fix_m = (dw11 ^ carry) & 0x7fffffffu;
    u32 w_fix_v = (carry >> 1u) & w_fix_m;

    /* Commit shifted core constants */
    CORE_A4 = a4; CORE_A5 = a5; CORE_A6 = a6; CORE_A7 = a7;
    CORE_E8 = e8; CORE_E9 = e9; CORE_E10 = e10; CORE_E11 = e11;
    CORE_W12 = w12; CORE_W13 = w13; CORE_W14 = w14; CORE_W15 = w15;
    CORE_G16 = g16; CORE_G17 = g17;
    S1_W14 = s1(w14); S1_W15 = s1(w15);
    C_W9_BASE = e9 - a5 - a5 + S0(a4) - S1(e8) - K39_OFF[9];
    E7_BASE = a7 - S0(a6) - maj32(a6, a5, a4);
    C_E6_BASE = a6 - S0(a5);
    C_W11 = e11 - a7 - S1(e10) - ch32(e10, e9, e8) - K39_OFF[11];
    R2_MASK_R = r2m; R2_VAL_R = r2v;
    W_FIX_M_R = w_fix_m; W_FIX_V_R = w_fix_v;

    /* Commit & verify S17L/S17R + precompute R18 constants (words [28..43]) */
    if (r2m != s->adv[44] || r2v != s->adv[45] || w_fix_m != s->adv[46] || w_fix_v != s->adv[47]) { return 0; }
    S17L_0 = s->adv[28]; S17L_1 = s->adv[29]; S17L_2 = s->adv[30]; S17L_3 = s->adv[31];
    S17L_4 = s->adv[32]; S17L_5 = s->adv[33]; S17L_6 = s->adv[34]; S17L_7 = s->adv[35];
    S17R_0 = s->adv[36]; S17R_1 = s->adv[37]; S17R_2 = s->adv[38]; S17R_3 = s->adv[39];
    S17R_4 = s->adv[40]; S17R_5 = s->adv[41]; S17R_6 = s->adv[42]; S17R_7 = s->adv[43];

    /* Verify Steps 12..17 forward consistency from shifted (A4..A7, E8..E11, W12..G17) -> S17L/R */
    /* Recover A8..A11 from Steps 8..11: A_r = E_r - A_{r-4} + S0(A_{r-1}) + maj(A_{r-1..r-3}) */
    u32 a8L  = e8  - a4 + S0(a7) + maj32(a7, a6, a5);
    u32 a9L  = e9  - a5 + S0(a8L) + maj32(a8L, a7, a6);
    u32 a10L = e10 - a6 + S0(a9L) + maj32(a9L, a8L, a7);
    u32 a11L = e11 - a7 + S0(a10L) + maj32(a10L, a9L, a8L);
    u32 a8R  = f8  - a4 + S0(a7) + maj32(a7, a6, a5);
    u32 a9R  = f9  - a5 + S0(a8R) + maj32(a8R, a7, a6);
    u32 a10R = f10 - a6 + S0(a9R) + maj32(a9R, a8R, a7);
    u32 a11R = f11 - a7 + S0(a10R) + maj32(a10R, a9R, a8R);
    u32 stL[8] = { a11L, a10L, a9L, a8L, e11, e10, e9, e8 };
    u32 stR[8] = { a11R, a10R, a9R, a8R, f11, f10, f9, f8 };
    u32 wL[6]  = { w12, w13, w14, w15, g16, g17 };
    u32 wR[6]  = { w12 + dw12, w13, w14, w15, g16 + 0xef002000u, g17 + 0x80000000u };
    for (u32 r = 0u; r < 6u; r++) {
        u32 t1L = stL[7] + S1(stL[4]) + ch32(stL[4], stL[5], stL[6]) + K39_OFF[12u + r] + wL[r];
        u32 t2L = S0(stL[0]) + maj32(stL[0], stL[1], stL[2]);
        stL[7]=stL[6]; stL[6]=stL[5]; stL[5]=stL[4]; stL[4]=stL[3]+t1L;
        stL[3]=stL[2]; stL[2]=stL[1]; stL[1]=stL[0]; stL[0]=t1L+t2L;
        u32 t1R = stR[7] + S1(stR[4]) + ch32(stR[4], stR[5], stR[6]) + K39_OFF[12u + r] + wR[r];
        u32 t2R = S0(stR[0]) + maj32(stR[0], stR[1], stR[2]);
        stR[7]=stR[6]; stR[6]=stR[5]; stR[5]=stR[4]; stR[4]=stR[3]+t1R;
        stR[3]=stR[2]; stR[2]=stR[1]; stR[1]=stR[0]; stR[0]=t1R+t2R;
    }
    if (stL[0] != S17L_0 || stL[1] != S17L_1 || stL[2] != S17L_2 || stL[3] != S17L_3 ||
        stL[4] != S17L_4 || stL[5] != S17L_5 || stL[6] != S17L_6 || stL[7] != S17L_7) { return 0; }
    if (stR[0] != S17R_0 || stR[1] != S17R_1 || stR[2] != S17R_2 || stR[3] != S17R_3 ||
        stR[4] != S17R_4 || stR[5] != S17R_5 || stR[6] != S17R_6 || stR[7] != S17R_7) { return 0; }

    /* Precompute R18 constants for scalar r18_s18_ok(w18) */
    R18_T1B_L = S17L_7 + S1(S17L_4) + ch32(S17L_4, S17L_5, S17L_6) + K39_OFF[18];
    R18_T2_L  = S0(S17L_0) + maj32(S17L_0, S17L_1, S17L_2);
    R18_T1B_R = S17R_7 + S1(S17R_4) + ch32(S17R_4, S17R_5, S17R_6) + K39_OFF[18];
    R18_T2_R  = S0(S17R_0) + maj32(S17R_0, S17R_1, S17R_2);

    /* Commit top-4 aligned F0 cosets from ADV_MEM[24..27] */
    F0_0_R = s->adv[24];
    F0_1_R = s->adv[25];
    F0_2_R = s->adv[26];
    F0_3_R = s->adv[27];
    return 1;
}

/* ============================================================================
 * PHASE P1/P2: Enumerate all 32,768 valid W11/e7 and build shared 320 B K4 table
 * ============================================================================ */
static void p12_mark_a2lo(off_scratch_t *s, u32 a3, u32 c6, u32 e7, u32 eta, u32 ki) {
    u32 a4 = CORE_A4, e8 = CORE_E8, e7_31 = (e7 >> 31u) & 1u;
    for (u32 st = 0u; st < 4u; st++) { s->dp_up[st] = 1ULL; }
    for (int b = 31; b >= 11; b--) {
        u32 ub = (u32)b;
        u32 a4b = (a4 >> ub) & 1u, a3b = (a3 >> ub) & 1u, c6b = (c6 >> ub) & 1u;
        u32 e8b = (e8 >> ub) & 1u, e7b = (e7 >> ub) & 1u, tb = (eta >> ub) & 1u;
        u32 m0 = a4b & a3b, m1 = a4b | a3b;
        for (u32 st = 0u; st < 4u; st++) {
            int ce = (int)(st >> 1u), br = (int)(st & 1u);
            u64 acc = 0ULL;
            for (u32 v = 0u; v < 2u; v++) {
                int s6 = (int)v + (int)c6b + ce;
                u32 e6b = (u32)(s6 & 1);
                if (b == 31 && e6b != e7_31) { continue; }
                int df = (int)(v ? m1 : m0) - (int)(e8b ? e7b : e6b) - br;
                if (b < 31 && ((u32)(df & 1) != tb)) { continue; }
                acc += s->dp_up[((u32)(s6 >> 1) << 1u) | (u32)(df < 0 ? 1 : 0)];
            }
            s->dp_nup[st] = acc;
        }
        for (u32 st = 0u; st < 4u; st++) { s->dp_up[st] = s->dp_nup[st]; }
    }
    if ((s->dp_up[0] | s->dp_up[1] | s->dp_up[2] | s->dp_up[3]) == 0ULL) { return; }
    u32 sp = 0u;
    s->a2_stk_b[sp] = 0u; s->a2_stk_s[sp] = 0u; s->a2_stk_v[sp] = 0u; sp++;
    while (sp > 0u) {
        sp--;
        u32 b = s->a2_stk_b[sp], st = s->a2_stk_s[sp];
        u16 a2 = s->a2_stk_v[sp];
        if (b == 11u) {
            if (s->dp_up[st] != 0ULL) { s->seen_a2[ki][a2] = 1u; }
            continue;
        }
        u32 a4b = (a4 >> b) & 1u, a3b = (a3 >> b) & 1u, c6b = (c6 >> b) & 1u;
        u32 e8b = (e8 >> b) & 1u, e7b = (e7 >> b) & 1u, tb = (eta >> b) & 1u;
        u32 m0 = a4b & a3b, m1 = a4b | a3b;
        int ce = (int)(st >> 1u), br = (int)(st & 1u);
        for (u32 v = 0u; v < 2u; v++) {
            int s6 = (int)v + (int)c6b + ce;
            u32 e6b = (u32)(s6 & 1);
            int df = (int)(v ? m1 : m0) - (int)(e8b ? e7b : e6b) - br;
            if ((u32)(df & 1) != tb) { continue; }
            s->a2_stk_b[sp] = (u8)(b + 1u);
            s->a2_stk_s[sp] = (u8)(((u32)(s6 >> 1) << 1u) | (u32)(df < 0 ? 1 : 0));
            s->a2_stk_v[sp] = (u16)(a2 | (u16)(v << b));
            sp++;
        }
    }
}

NOINLINE int phase_P1_P2_build_k4(void) {
    off_scratch_t *s = &OFF_SCRATCH;
    u32 a4 = CORE_A4, a5 = CORE_A5, a6 = CORE_A6;
    u32 e8 = CORE_E8, e9 = CORE_E9, e10 = CORE_E10;
    u32 cw11 = C_W11, e7b = E7_BASE, c6b = C_E6_BASE, s1e9 = S1(e9);
    u32 r2m = R2_MASK_R, r2v = R2_VAL_R, wfm = W_FIX_M_R, wfv = W_FIX_V_R;
    for (u32 ki = 0u; ki < 4u; ki++) {
        for (u32 a2 = 0u; a2 < 2048u; a2++) { s->seen_a2[ki][a2] = 0u; }
    }
    u32 sp = 0u, n_va3 = 0u;
    s->w11_stk_b[sp] = 0u; s->w11_stk_br[sp] = 0u; s->w11_stk_w[sp] = 0u; sp++;
    while (sp > 0u) {
        sp--;
        u32 b = s->w11_stk_b[sp], br = s->w11_stk_br[sp], w = s->w11_stk_w[sp];
        if (b == 32u) {
            n_va3++;
            u32 e7 = cw11 - w, a3 = e7 - e7b;
            u32 c6 = c6b - maj32(a5, a4, a3);
            u32 kap = e10 - a6 - c6 - s1e9 - ch32(e9, e8, e7) - K39_OFF[10];
            if (((kap >> 11u) & 0x7ffu) != 0x3deu) { return 0; }
            u32 hi10p = ((kap - 0x00400000u) >> 22u) & 0x3ffu;
            if ((hi10p & 0x0e4u) != 0u || (((hi10p >> 3u) ^ (hi10p >> 4u)) & 1u) != 1u) { return 0; }
            u32 klo = kap & 0x7ffu;
            u32 ki = (klo == 0x28cu) ? 0u : (klo == 0x38cu) ? 1u : (klo == 0x290u) ? 2u : (klo == 0x390u) ? 3u : 4u;
            if (ki == 4u) { return 0; }
            p12_mark_a2lo(s, a3, c6, e7, F0_0_R, ki);
            continue;
        }
        for (u32 wb = 0u; wb < 2u; wb++) {
            if (((wfm >> b) & 1u) && wb != ((wfv >> b) & 1u)) { continue; }
            int df = (int)((cw11 >> b) & 1u) - (int)wb - (int)br;
            u32 e7bit = (u32)(df & 1);
            if (((r2m >> b) & 1u) && e7bit != ((r2v >> b) & 1u)) { continue; }
            s->w11_stk_b[sp] = (u8)(b + 1u);
            s->w11_stk_br[sp] = (u8)(df < 0 ? 1 : 0);
            s->w11_stk_w[sp] = w | (wb << b);
            sp++;
        }
    }
    if (n_va3 != 32768u) { return 0; }
    /* Verify exact 3-way twin structure (116 Group-0 + 136 Group-1 = 252 active lanes, a8=a9=0) */
    u32 n0 = 0u, n1 = 0u;
    for (u32 a2 = 0u; a2 < 2048u; a2++) {
        if ((a2 & 0x300u) == 0u) {
            if (s->seen_a2[0][a2]) {
                if (!s->seen_a2[0][a2 | 0x100u] || !s->seen_a2[1][a2]) { return 0; }
                if (n0 < 256u) { s->g0_a2[n0++] = (u16)a2; }
            }
            if (s->seen_a2[2][a2]) {
                if (!s->seen_a2[2][a2 | 0x100u] || !s->seen_a2[3][a2]) { return 0; }
                if (n1 < 256u) { s->g1_a2[n1++] = (u16)a2; }
            }
        }
    }
    if (n0 != 116u || n1 != 136u) { return 0; }

    /* Pack 252 lanes (0..115 Group 0 f1=0, 116..251 Group 1 f1=1, 252..255 pad=0) into 10 u256_t */
    u256_t a2b[11], mf1 = u256_zero();
    for (u32 b = 0u; b < 11u; b++) { a2b[b] = u256_zero(); }
    for (u32 ln = 0u; ln < 252u; ln++) {
        u16 a2 = (ln < 116u) ? s->g0_a2[ln] : s->g1_a2[ln - 116u];
        if (ln >= 116u) { off_u256_setbit(&mf1, ln); }
        for (u32 b = 0u; b < 11u; b++) {
            if ((a2 >> b) & 1u) { off_u256_setbit(&a2b[b], ln); }
        }
    }
    K4_A2_0 = a2b[0]; K4_A2_1 = a2b[1]; K4_A2_2 = a2b[2]; K4_A2_3 = a2b[3];
    K4_A2_4 = a2b[4]; K4_A2_5 = a2b[5]; K4_A2_6 = a2b[6]; K4_A2_7 = a2b[7];
    K4_A2_10 = a2b[10]; K4_MF1 = mf1;
    return 1;
}

/* @@ONLINE_P4_START@@ */
/* ============================================================================
 * ONLINE ENGINE (P4) — 100% ZERO POINTERS, ZERO ARRAYS, ZERO VARIABLE SHIFTS,
 * ZERO ONLINE ADDRESSED-MEMORY OPS, FIXED .BSS REGISTERS!
 * ============================================================================ */

#define W_CV_WIN     49152u
#define CAP_S1_SLW   10208u
#define CAP_FLUSH    6208u
#define CAP_S15_U5   1596000u
#define CAP_S15_D19  102000u
#define CAP_CLAW     89600u
#define CAP_S2_MID   11840u
#define CAP_S2_FB    520u
#define CAP_S2_STR   465000u
#define CAP_S2_LIMB  842000u
#define CAP_S2Y      1056000u
#define CAP_F10_HIT  132500u
#define CAP_S3_L1    266000u
#define CAP_S3_NODE  638000u
#define CAP_S3_F8    5000u
#define CAP_G1       272u
#define CAP_G2       208u
#define CAP_G3       208u
#define CAP_G_R18    8u

static const u256_t VZ_C = { .v = { 0ULL, 0ULL, 0ULL, 0ULL } };
#define VZ VZ_C.v

/* Fixed .bss online counters */
static volatile u32 CNT_S1_SLW, CNT_FLUSH, CNT_S15_U5, CNT_S15_D19, CNT_CLAW;
static volatile u32 CNT_S2_MID, CNT_S2_FB, CNT_S2_STR, CNT_S2_LIMB, CNT_S2Y;
static volatile u32 CNT_F10_HIT, CNT_S3_L1, CNT_S3_NODE, CNT_S3_F8, CNT_G1, CNT_G2, CNT_G3, CNT_G_R18;
static volatile u8  BATCH_ACTIVE, BATCH_SLOT;

/* Fixed .bss Stage-1.5 batch buffer (25 Xv[6..30] + 11 A0 + 4 CV + 1 VAL = 41 planes) */
static u256_t BP_XV_0, BP_XV_1, BP_XV_2, BP_XV_3, BP_XV_4, BP_XV_5, BP_XV_6, BP_XV_7;
static u256_t BP_XV_8, BP_XV_9, BP_XV_10, BP_XV_11, BP_XV_12, BP_XV_13, BP_XV_14, BP_XV_15;
static u256_t BP_XV_16, BP_XV_17, BP_XV_18, BP_XV_19, BP_XV_20, BP_XV_21, BP_XV_22, BP_XV_23, BP_XV_24;
static volatile u256_t BP_A0_0, BP_A0_1, BP_A0_2, BP_A0_3, BP_A0_4, BP_A0_5, BP_A0_6, BP_A0_7, BP_A0_8, BP_A0_9, BP_A0_10;
static volatile u256_t BP_CV_0, BP_CV_1, BP_CV_2, BP_CV_3, BP_VAL;

/* Fixed .bss Stage-1.5 filter I/O (volatile to guarantee 0 stack spills in s15_filter_256) */
static volatile u256_t S15_Y0, S15_Y1, S15_Y2, S15_Y3, S15_Y4, S15_Y5, S15_Y6, S15_Y7;
static volatile u256_t S15_Y8, S15_Y9, S15_Y10, S15_Y11, S15_Y12, S15_Y13, S15_Y14, S15_Y15;
static volatile u256_t S15_Y16, S15_Y17, S15_Y18, S15_Y19, S15_Y20, S15_Y21, S15_Y22, S15_Y23, S15_Y24;
static volatile u256_t S15_M0, S15_M1, S15_M2, S15_M3, S15_M4, S15_M5, S15_M6, S15_M7;
static volatile u256_t S15_M8, S15_M9, S15_M10, S15_M11, S15_M12, S15_M13, S15_M14, S15_M15;
static volatile u256_t S15_M16, S15_M17, S15_M18, S15_M19, S15_M20, S15_M21, S15_M22, S15_M23;
static volatile u256_t S15_M24, S15_M25, S15_M26, S15_M27, S15_M28, S15_M29, S15_M30, S15_M31;
static u256_t S15_ANY;

/* 322 volatile vector scratch registers for s15_filter_256 (0 stack spills) */
static volatile u256_v
    V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,V11,V12,V13,V14,V15,
    V16,V17,V18,V19,V20,V21,V22,V23,V24,V25,V26,V27,V28,V29,V30,V31,
    V32,V33,V34,V35,V36,V37,V38,V39,V40,V41,V42,V43,V44,V45,V46,V47,
    V48,V49,V50,V51,V52,V53,V54,V55,V56,V57,V58,V59,V60,V61,V62,V63,
    V64,V65,V66,V67,V68,V69,V70,V71,V72,V73,V74,V75,V76,V77,V78,V79,
    V80,V81,V82,V83,V84,V85,V86,V87,V88,V89,V90,V91,V92,V93,V94,V95,
    V96,V97,V98,V99,V100,V101,V102,V103,V104,V105,V106,V107,V108,V109,V110,V111,
    V112,V113,V114,V115,V116,V117,V118,V119,V120,V121,V122,V123,V124,V125,V126,V127,
    V128,V129,V130,V131,V132,V133,V134,V135,V136,V137,V138,V139,V140,V141,V142,V143,
    V144,V145,V146,V147,V148,V149,V150,V151,V152,V153,V154,V155,V156,V157,V158,V159,
    V160,V161,V162,V163,V164,V165,V166,V167,V168,V169,V170,V171,V172,V173,V174,V175,
    V176,V177,V178,V179,V180,V181,V182,V183,V184,V185,V186,V187,V188,V189,V190,V191,
    V192,V193,V194,V195,V196,V197,V198,V199,V200,V201,V202,V203,V204,V205,V206,V207,
    V208,V209,V210,V211,V212,V213,V214,V215,V216,V217,V218,V219,V220,V221,V222,V223,
    V224,V225,V226,V227,V228,V229,V230,V231,V232,V233,V234,V235,V236,V237,V238,V239,
    V240,V241,V242,V243,V244,V245,V246,V247,V248,V249,V250,V251,V252,V253,V254,V255,
    V256,V257,V258,V259,V260,V261,V262,V263,V264,V265,V266,V267,V268,V269,V270,V271,
    V272,V273,V274,V275,V276,V277,V278,V279,V280,V281,V282,V283,V284,V285,V286,V287,
    V288,V289,V290,V291,V292,V293,V294,V295,V296,V297,V298,V299,V300,V301,V302,V303,
    V304,V305,V306,V307,V308,V309,V310,V311,V312,V313,V314,V315,V316,V317,V318,V319,
    V320,V321;

/* 10-slot shift-register CV state (0-gate fixed wiring; 10 CVs = 320 avg pushes -> ~100% full 256-hit batches!) */
typedef struct { u32 cv0, cv1, cv2, cv4, cv5, ce0, ch0, c9, cx0; u1 done; } cv_slot_t;
typedef struct { u256_t b0_lo, b0_hi; u32 cv3, cv6, cv7; } cv_b0_t;
static cv_slot_t CV_SLOT_0, CV_SLOT_1, CV_SLOT_2, CV_SLOT_3, CV_SLOT_4, CV_SLOT_5, CV_SLOT_6, CV_SLOT_7, CV_SLOT_8, CV_SLOT_9, CV_CUR;
static cv_b0_t   CV_B0_0, CV_B0_1, CV_B0_2, CV_B0_3, CV_B0_4, CV_B0_5, CV_B0_6, CV_B0_7, CV_B0_8, CV_B0_9, CV_B0_CUR;

static u256_t OUTBUF_0, OUTBUF_1, OUTBUF_2, OUTBUF_3, OUTBUF_4, OUTBUF_5, OUTBUF_6, OUTBUF_7;
static u256_t C39_CV_IN0, C39_CV_IN1, C39_CV_OUT, C39_VER_CVW, C39_VER_M07, C39_VER_M815, C39_VER_OUT;
static u256_t TV_CVW, TV_M07, TV_MX8, TV_MY8, TV_DX, TV_DY, S2S_HMASK;
static volatile u32 C39_W0, C39_W1, C39_W2, C39_W3, C39_W4, C39_W5, C39_W6, C39_W7;
static volatile u32 C39_W8, C39_W9, C39_W10, C39_W11, C39_W12, C39_W13, C39_W14, C39_W15;

/* Fixed .bss scalar & bit registers for Stage-1.5 / Stage-2 drain / Stage-3 / Verifier */
static volatile u1 Y0,Y1,Y2,Y3,Y4,Y5,Y6,Y7,Y8,Y9,Y10,Y11,Y12,Y13,Y14,Y15,Y16,Y17,Y18,Y19,Y20,Y21,Y22,Y23,Y24;
static volatile u1 SRY_B0,SRY_B1,SRY_B2,SRY_B3,SRY_B4,SRY_B5,SRY_B6,SRY_B7,SRY_B8,SRY_B9,SRY_B10;
static volatile u1 SRY_B11,SRY_B12,SRY_B13,SRY_B14,SRY_B15,SRY_B16,SRY_B17,SRY_B18,SRY_B19,SRY_B20,SRY_B21;
static volatile u1 SRY_B22,SRY_B23,SRY_B24,SRY_B25,SRY_B26,SRY_B27,SRY_B28,SRY_B29,SRY_B30,SRY_B31;
static volatile u1 SRY_Z0,SRY_Z1,SRY_Z2,SRY_Z3,SRY_Z4,SRY_Z5,SRY_Z6,SRY_Z7,SRY_Z8,SRY_Z9,SRY_Z10;
static volatile u1 SRY_Z11,SRY_Z12,SRY_Z13,SRY_Z14,SRY_Z15,SRY_Z16,SRY_Z17,SRY_Z18,SRY_Z19,SRY_Z20,SRY_Z21;
static volatile u1 SRY_C11,SRY_C12,SRY_C13,SRY_C14,SRY_C15,SRY_C16,SRY_C17,SRY_C18,SRY_C19,SRY_C20,SRY_C21;
static volatile u1 SRY_R11,SRY_R12,SRY_R13,SRY_R14,SRY_R15,SRY_R16,SRY_R17,SRY_R18,SRY_R19,SRY_R20,SRY_R21;
static volatile u1 S1_LASTCV, S1_BI0, S1_BI1, S1_BI2, S2S_U14, S2S_F1, S2S_WAY1, S2S_L4B0, S2S_L4B1, S2S_L4B2, S2S_L4B3, HTC_DONE, TV_HIT;
static volatile u8 PK_Y0, PK_Y1, PK_Y2, PK_Y3, S1_BI, DL_I, DL_CVACTM1, DL_U5, DL_CVSL, DL_CVTAG, HTC_CVTAG, S2S_CVTAG, S3_CVTAG, S3_BEST_TR, TV_CVTAG;
static volatile u8 S3_I0, S3_I4, S3_I10, S3_I19, S3_I21, S3_I27, S3_I30;
static volatile u16 PK_H0, PK_H1, DL_U5M_LO, DL_U5M_HI, HTC_A0IDX, S2S_HQ, S2S_L4, S2S_A2LO, SRY_ULO, SRY_ZF, SRY_ZLO, S1_PW, S1_PLN;
static volatile u16 S2S_QA0, S2S_QA1, S2S_QA2, S2S_QA3, S2S_QA4, S2S_QA5, S2S_QA6, S2S_QA7, S2S_QA10, S2S_QMF1;
static volatile u32 S0_REM, S0_CW0, S0_C01, S0_CA1, S0_C45, S0_G16_W14, S0_G17_W15, DL_F0;
static volatile u32 S1_C9A, S1_NC01, S1_CX0CA1, S1_C45_ARG, S1_XV0, S1_XV1;
static volatile u32 HTC_F0, HTC_A, HTC_A0S, HTC_E0S, HTC_S0A, HTC_MJA, HTC_S1E, HTC_CHE, HTC_XV, HTC_X32, HTC_DF32;
static volatile u32 HTC_W9, HTC_FIB, HTC_A1, HTC_E1, HTC_CW2, HTC_CN2, HTC_R0LO;
static volatile u32 S2S_RG0, S2S_RG1, SRY_RLO, SRY_OUT, S2S_W10;
static volatile u32 HTC_R0_G1, HTC_R2_G1;
static volatile u32 S3_Y, S3_CN2CW2, S3_CW2, S3_CN2, S3_FIB, S3_A0S, S3_A1, S3_A2, S3_KAP;
static volatile u32 S3_BASE, S3_D0_3, S3_E0, S3_E4, S3_E10, S3_E19, S3_E21, S3_E27, S3_E7;
static volatile u32 S3_A3, S3_E6, S3_E4V, S3_E5V, S3_W8, S3_W11;
static volatile u32 S3_B_E7, S3_B_A3, S3_B_E6, S3_B_E4, S3_B_E5, S3_B_W8, S3_B_W11;
static volatile u32 TV_A0, TV_A1, TV_A2, TV_A3, TV_CV0, TV_CV1, TV_CV2, TV_CV3, TV_CV4, TV_CV5, TV_CV6, TV_CV7;
static volatile u32 TV_E0, TV_E1, TV_E2, TV_E3, TV_E4, TV_E5, TV_E6, TV_E7;
static volatile u32 TV_M0, TV_M1, TV_M2, TV_M3, TV_M4, TV_M5, TV_M6, TV_M7, TV_M8, TV_M9, TV_M10, TV_M11;
static volatile u64 S1_BM0, S1_BM1, S2S_HM;
static volatile u64 DL_ANY, DL_Y0, DL_Y1, DL_Y2, DL_Y3, DL_Y4, DL_Y5, DL_Y6, DL_Y7, DL_Y8, DL_Y9, DL_Y10, DL_Y11, DL_Y12;
static volatile u64 DL_Y13, DL_Y14, DL_Y15, DL_Y16, DL_Y17, DL_Y18, DL_Y19, DL_Y20, DL_Y21, DL_Y22, DL_Y23, DL_Y24;
static volatile u64 DL_M0, DL_M1, DL_M2, DL_M3, DL_M4, DL_M5, DL_M6, DL_M7, DL_M8, DL_M9, DL_M10, DL_M11, DL_M12, DL_M13, DL_M14, DL_M15;
static volatile u64 DL_M16, DL_M17, DL_M18, DL_M19, DL_M20, DL_M21, DL_M22, DL_M23, DL_M24, DL_M25, DL_M26, DL_M27, DL_M28, DL_M29, DL_M30, DL_M31;
static volatile u64 DL_A0, DL_A1, DL_A2, DL_A3, DL_A4, DL_A5, DL_A6, DL_A7, DL_A8, DL_A9, DL_A10, DL_C0, DL_C1, DL_C2, DL_C3;
static volatile int S0_RC, S1_RC, FL_RC, DL_RC, S2S_RC, HTC_RC, S3_RC;

#define PACK8_SEQ(DST, B0, B1, B2, B3, B4, B5, B6, B7) do { \
    DST = (u8)(B0); \
    DST = or8(DST, (u8)((u8)(B1) << 1u)); DST = or8(DST, (u8)((u8)(B2) << 2u)); \
    DST = or8(DST, (u8)((u8)(B3) << 3u)); DST = or8(DST, (u8)((u8)(B4) << 4u)); \
    DST = or8(DST, (u8)((u8)(B5) << 5u)); DST = or8(DST, (u8)((u8)(B6) << 6u)); \
    DST = or8(DST, (u8)((u8)(B7) << 7u)); \
} while (0)

/* 10-slot fixed-register CV helpers (ZERO pointers, ZERO arrays, branch-free select) */
ALWAYS_INLINE void load_cv_slot(u8 idx) {
    u1 s0_ = (u1)(idx == 0u), s1_ = (u1)(idx == 1u), s2_ = (u1)(idx == 2u), s3_ = (u1)(idx == 3u);
    u1 s4_ = (u1)(idx == 4u), s5_ = (u1)(idx == 5u), s6_ = (u1)(idx == 6u), s7_ = (u1)(idx == 7u), s8_ = (u1)(idx == 8u);
#define SEL10(F) \
    select32(s0_, CV_SLOT_0.F, select32(s1_, CV_SLOT_1.F, select32(s2_, CV_SLOT_2.F, select32(s3_, CV_SLOT_3.F, \
    select32(s4_, CV_SLOT_4.F, select32(s5_, CV_SLOT_5.F, select32(s6_, CV_SLOT_6.F, select32(s7_, CV_SLOT_7.F, \
    select32(s8_, CV_SLOT_8.F, CV_SLOT_9.F)))))))))
    CV_CUR.cv0 = SEL10(cv0); CV_CUR.cv1 = SEL10(cv1); CV_CUR.cv2 = SEL10(cv2);
    CV_CUR.cv4 = SEL10(cv4); CV_CUR.cv5 = SEL10(cv5); CV_CUR.ce0 = SEL10(ce0);
    CV_CUR.ch0 = SEL10(ch0); CV_CUR.c9  = SEL10(c9);  CV_CUR.cx0 = SEL10(cx0);
#undef SEL10
}

ALWAYS_INLINE void load_cv_b0(u8 idx) {
    u1 s0_ = (u1)(idx == 0u), s1_ = (u1)(idx == 1u), s2_ = (u1)(idx == 2u), s3_ = (u1)(idx == 3u);
    u1 s4_ = (u1)(idx == 4u), s5_ = (u1)(idx == 5u), s6_ = (u1)(idx == 6u), s7_ = (u1)(idx == 7u), s8_ = (u1)(idx == 8u);
#define SELB32(F) \
    select32(s0_, CV_B0_0.F, select32(s1_, CV_B0_1.F, select32(s2_, CV_B0_2.F, select32(s3_, CV_B0_3.F, \
    select32(s4_, CV_B0_4.F, select32(s5_, CV_B0_5.F, select32(s6_, CV_B0_6.F, select32(s7_, CV_B0_7.F, \
    select32(s8_, CV_B0_8.F, CV_B0_9.F)))))))))
#define SELB64(F) \
    select64(s0_, CV_B0_0.F, select64(s1_, CV_B0_1.F, select64(s2_, CV_B0_2.F, select64(s3_, CV_B0_3.F, \
    select64(s4_, CV_B0_4.F, select64(s5_, CV_B0_5.F, select64(s6_, CV_B0_6.F, select64(s7_, CV_B0_7.F, \
    select64(s8_, CV_B0_8.F, CV_B0_9.F)))))))))
    CV_B0_CUR.cv3 = SELB32(cv3); CV_B0_CUR.cv6 = SELB32(cv6); CV_B0_CUR.cv7 = SELB32(cv7);
    CV_B0_CUR.b0_lo.w0 = SELB64(b0_lo.w0); CV_B0_CUR.b0_lo.w1 = SELB64(b0_lo.w1);
    CV_B0_CUR.b0_lo.w2 = SELB64(b0_lo.w2); CV_B0_CUR.b0_lo.w3 = SELB64(b0_lo.w3);
    CV_B0_CUR.b0_hi.w0 = SELB64(b0_hi.w0); CV_B0_CUR.b0_hi.w1 = SELB64(b0_hi.w1);
    CV_B0_CUR.b0_hi.w2 = SELB64(b0_hi.w2); CV_B0_CUR.b0_hi.w3 = SELB64(b0_hi.w3);
#undef SELB32
#undef SELB64
}

ALWAYS_INLINE u1 get_cv_done(u8 idx) {
    u1 s0_ = (u1)(idx == 0u), s1_ = (u1)(idx == 1u), s2_ = (u1)(idx == 2u), s3_ = (u1)(idx == 3u);
    u1 s4_ = (u1)(idx == 4u), s5_ = (u1)(idx == 5u), s6_ = (u1)(idx == 6u), s7_ = (u1)(idx == 7u), s8_ = (u1)(idx == 8u);
    return select1(s0_, CV_SLOT_0.done, select1(s1_, CV_SLOT_1.done, select1(s2_, CV_SLOT_2.done, select1(s3_, CV_SLOT_3.done,
           select1(s4_, CV_SLOT_4.done, select1(s5_, CV_SLOT_5.done, select1(s6_, CV_SLOT_6.done, select1(s7_, CV_SLOT_7.done,
           select1(s8_, CV_SLOT_8.done, CV_SLOT_9.done)))))))));
}

ALWAYS_INLINE void set_cv_done(u8 idx) {
    CV_SLOT_0.done = o1(CV_SLOT_0.done, (u1)(idx == 0u));
    CV_SLOT_1.done = o1(CV_SLOT_1.done, (u1)(idx == 1u));
    CV_SLOT_2.done = o1(CV_SLOT_2.done, (u1)(idx == 2u));
    CV_SLOT_3.done = o1(CV_SLOT_3.done, (u1)(idx == 3u));
    CV_SLOT_4.done = o1(CV_SLOT_4.done, (u1)(idx == 4u));
    CV_SLOT_5.done = o1(CV_SLOT_5.done, (u1)(idx == 5u));
    CV_SLOT_6.done = o1(CV_SLOT_6.done, (u1)(idx == 6u));
    CV_SLOT_7.done = o1(CV_SLOT_7.done, (u1)(idx == 7u));
    CV_SLOT_8.done = o1(CV_SLOT_8.done, (u1)(idx == 8u));
    CV_SLOT_9.done = o1(CV_SLOT_9.done, (u1)(idx == 9u));
}

/* Fixed-register unmodified FIPS-180-4 39-step SHA-256 compression */
#define C39_STEP(K, W) do { \
    u32 _t1 = h + S1(e) + ch32(e, f, g) + (K) + (W); \
    u32 _t2 = S0(a) + maj32(a, b, c); \
    h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; \
} while (0)
#define C39_ADV(W0,W1,W2,W3,W4,W5,W6,W7,W8,W9,W10,W11,W12,W13,W14,W15) \
    ((W0) = s1(W14) + (W9) + s0(W1) + (W0))

ALWAYS_INLINE u256_t compress39_online_body(u256_t cvw, u256_t m07, u256_t m815) {
    u32 a = (u32)cvw.w0, b = (u32)(cvw.w0 >> 32u), c = (u32)cvw.w1, d = (u32)(cvw.w1 >> 32u);
    u32 e = (u32)cvw.w2, f = (u32)(cvw.w2 >> 32u), g = (u32)cvw.w3, h = (u32)(cvw.w3 >> 32u);
    C39_W0  = (u32)m07.w0;  C39_W1  = (u32)(m07.w0 >> 32u);  C39_W2  = (u32)m07.w1;  C39_W3  = (u32)(m07.w1 >> 32u);
    C39_W4  = (u32)m07.w2;  C39_W5  = (u32)(m07.w2 >> 32u);  C39_W6  = (u32)m07.w3;  C39_W7  = (u32)(m07.w3 >> 32u);
    C39_W8  = (u32)m815.w0; C39_W9  = (u32)(m815.w0 >> 32u); C39_W10 = (u32)m815.w1; C39_W11 = (u32)(m815.w1 >> 32u);
    C39_W12 = (u32)m815.w2; C39_W13 = (u32)(m815.w2 >> 32u); C39_W14 = (u32)m815.w3; C39_W15 = (u32)(m815.w3 >> 32u);
    C39_STEP(0x428a2f98u, C39_W0);  C39_STEP(0x71374491u, C39_W1);  C39_STEP(0xb5c0fbcfu, C39_W2);  C39_STEP(0xe9b5dba5u, C39_W3);
    C39_STEP(0x3956c25bu, C39_W4);  C39_STEP(0x59f111f1u, C39_W5);  C39_STEP(0x923f82a4u, C39_W6);  C39_STEP(0xab1c5ed5u, C39_W7);
    C39_STEP(0xd807aa98u, C39_W8);  C39_STEP(0x12835b01u, C39_W9);  C39_STEP(0x243185beu, C39_W10); C39_STEP(0x550c7dc3u, C39_W11);
    C39_STEP(0x72be5d74u, C39_W12); C39_STEP(0x80deb1feu, C39_W13); C39_STEP(0x9bdc06a7u, C39_W14); C39_STEP(0xc19bf174u, C39_W15);
    C39_STEP(0xe49b69c1u, C39_ADV(C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15));
    C39_STEP(0xefbe4786u, C39_ADV(C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0));
    C39_STEP(0x0fc19dc6u, C39_ADV(C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1));
    C39_STEP(0x240ca1ccu, C39_ADV(C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2));
    C39_STEP(0x2de92c6fu, C39_ADV(C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3));
    C39_STEP(0x4a7484aau, C39_ADV(C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4));
    C39_STEP(0x5cb0a9dcu, C39_ADV(C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5));
    C39_STEP(0x76f988dau, C39_ADV(C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6));
    C39_STEP(0x983e5152u, C39_ADV(C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7));
    C39_STEP(0xa831c66du, C39_ADV(C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8));
    C39_STEP(0xb00327c8u, C39_ADV(C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9));
    C39_STEP(0xbf597fc7u, C39_ADV(C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10));
    C39_STEP(0xc6e00bf3u, C39_ADV(C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11));
    C39_STEP(0xd5a79147u, C39_ADV(C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12));
    C39_STEP(0x06ca6351u, C39_ADV(C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13));
    C39_STEP(0x14292967u, C39_ADV(C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14));
    C39_STEP(0x27b70a85u, C39_ADV(C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15));
    C39_STEP(0x2e1b2138u, C39_ADV(C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0));
    C39_STEP(0x4d2c6dfcu, C39_ADV(C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1));
    C39_STEP(0x53380d13u, C39_ADV(C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2));
    C39_STEP(0x650a7354u, C39_ADV(C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3));
    C39_STEP(0x766a0abbu, C39_ADV(C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4));
    C39_STEP(0x81c2c92eu, C39_ADV(C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5));
    return u256_mk4(
        pk2((u32)cvw.w0 + a, (u32)(cvw.w0 >> 32u) + b),
        pk2((u32)cvw.w1 + c, (u32)(cvw.w1 >> 32u) + d),
        pk2((u32)cvw.w2 + e, (u32)(cvw.w2 >> 32u) + f),
        pk2((u32)cvw.w3 + g, (u32)(cvw.w3 >> 32u) + h)
    );
}
#undef C39_STEP
#undef C39_ADV

ALWAYS_INLINE void compress39_cv_reg(void) { C39_CV_OUT = compress39_online_body(IV_256, C39_CV_IN0, C39_CV_IN1); }
NOINLINE void compress39_ver_reg(void)     { C39_VER_OUT = compress39_online_body(C39_VER_CVW, C39_VER_M07, C39_VER_M815); }

/* s1_u128_leanbase.inc -- Freestanding zero-pointer, zero-array Stage-1 u128 8-block filter
 * Target: 190324_lean_base (b=31, 11A_d18, b_band=6, F0 & 0x3f == 0x36)
 *   fixedA = 0x7ffc1c0fu
 *   freeA  = 0x8003c3f0u:
 *     blk in 0..7   -> A[4..6]
 *     lane in 0..127 (u128_t { u64 w0, w1; }):
 *       lane[0..2]  -> A[7..9]
 *       lane[3..6]  -> A[14..17]
 *       A[18] = 1 fixed in fixedA; A[31] is 100% Stage-1-invisible!
 *
 * Checks exact (X32 & 0x3fu) == 0u for all 8 blocks x 128 lanes = 1,024 A values (+ A[31] => 2,048).
 *
 * Expected types/helpers from host (or defined below if S1_DEFINE_TYPES is set):
 *   u1, u8, u16, u32, u64, u128_v, u128_t { u128_v v; struct { u64 w0, w1; }; }
 *   vn128, vx128, vxn128, va128, vd128
 *   x1, o1, not1, add8, sub8, and8, xor8, add16
 *
 * Inputs (set via s1_v20_u128_prep() or directly before calling s1_v20_u128_8blk()):
 *   S1P_C9, S1P_CE0, S1P_CX0, S1P_CV5, S1P_C0X1, S1P_C0A1, S1P_C4X5
 *   (and S1P_F0LO6 if S1_F0_LO6_DYNAMIC is defined, else compile-time S1_F0_LO6 = 0x36u)
 * Outputs:
 *   S1_OUT_0 .. S1_OUT_7 (u128_t, bit l of block b == 1 iff (X32(A(b, l)) & 0x3f) == 0)
 */

#ifndef S1_F0_LO6
#define S1_F0_LO6 0x36u
#endif

static const u128_t V128Z_C = { .v = { 0ULL, 0ULL } };
static const u128_t V128O_C = { .v = { ~0ULL, ~0ULL } };
#define V128Z V128Z_C.v
#define V128O V128O_C.v

static const u128_t NLANE128_0 = { .v = { 0x5555555555555555ULL, 0x5555555555555555ULL } };
static const u128_t NLANE128_1 = { .v = { 0x3333333333333333ULL, 0x3333333333333333ULL } };
static const u128_t NLANE128_2 = { .v = { 0x0f0f0f0f0f0f0f0fULL, 0x0f0f0f0f0f0f0f0fULL } };
static const u128_t NLANE128_3 = { .v = { 0x00ff00ff00ff00ffULL, 0x00ff00ff00ff00ffULL } };
static const u128_t NLANE128_4 = { .v = { 0x0000ffff0000ffffULL, 0x0000ffff0000ffffULL } };
static const u128_t NLANE128_5 = { .v = { 0x00000000ffffffffULL, 0x00000000ffffffffULL } };
static const u128_t NLANE128_6 = { .v = { 0xffffffffffffffffULL, 0x0000000000000000ULL } };

static u128_t S1_OUT_0, S1_OUT_1, S1_OUT_2, S1_OUT_3, S1_OUT_4, S1_OUT_5, S1_OUT_6, S1_OUT_7;

static volatile u32 S1P_CV5, S1P_C0X1, S1P_C0A1, S1P_C4X5, S1P_CE0, S1P_C9, S1P_CX0;
static volatile u16 S1P_SH;
static volatile u8  S1P_A10B, S1P_S10S, S1P_LO7, S1P_HI6;
static volatile u1  S1P_P10, S1P_A10E, S1P_P18, S1P_PG, S1P_SLW;

static volatile u8  S1_C9LO7, S1_CE0LO7, S1_AF, S1_EF;
static volatile u8  S1_A0L0, S1_A0L1, S1_A0L2, S1_A0L3, S1_A0L4, S1_A0L5, S1_A0L6, S1_A0L7;
static volatile u8  S1_E0L0, S1_E0L1, S1_E0L2, S1_E0L3, S1_E0L4, S1_E0L5, S1_E0L6, S1_E0L7;
static volatile u8  S1_X6, S1_A6, S1_46, S1_V6, S1_K54, S1_SL2;
static volatile u8  S1_TSC0, S1_TSC1, S1_TSC2, S1_TSC3;
static volatile u1  S1_C9B7, S1_CE0B7, S1_C7, S1_E7, S1_HI, S1_P0SC, S1_T0, S1_T1, S1_T2, S1_T3, S1_C1SC;
static volatile u1  S1_TC0, S1_TE0, S1_TC1, S1_TE1, S1_TC2, S1_TE2, S1_TC3, S1_TE3;
static volatile u1  S1_TC4, S1_TE4, S1_TC5, S1_TE5, S1_TC6, S1_TE6, S1_TC7, S1_TE7;

static volatile u128_v
    W_A7_0, W_A7_1, W_A8_0, W_A8_1, W_A9_0, W_A9_1, W_CA10_0, W_CA10_1,
    W_A14_0, W_A15_0, W_A16_0, W_A17_0, W_A18_0, W_CA18_0,
    W_A14_1, W_A15_1, W_A16_1, W_A17_1, W_A18_1, W_CA18_1,
    W_P0_0, W_P1_0, W_P2_0, W_P3_0, W_P4_0, W_P5_0,
    W_P0_1, W_P1_1, W_P2_1, W_P3_1, W_P4_1, W_P5_1,
    W_T0_P0, W_T0_P1, W_T0_P2, W_T0_P3, W_T0_P4, W_T0_P5,
    W_T1_P0, W_T1_P1, W_T1_P2, W_T1_P3, W_T1_P4, W_T1_P5,
    W_T2_P0, W_T2_P1, W_T2_P2, W_T2_P3, W_T2_P4, W_T2_P5,
    W_T0_Q0, W_T0_Q1, W_T0_Q2, W_T0_Q3, W_T0_Q4, W_T0_Q5, W_T0_CE, W_T0_CA, W_T0_C12,
    W_T1_Q0, W_T1_Q1, W_T1_Q2, W_T1_Q3, W_T1_Q4, W_T1_Q5, W_T1_CE, W_T1_CA, W_T1_C12,
    W_T2_Q0, W_T2_Q1, W_T2_Q2, W_T2_Q3, W_T2_Q4, W_T2_Q5, W_T2_CE, W_T2_CA, W_T2_C12,
    W_T0_Q01_0, W_T0_Q01_1, W_T0_EQ2, W_T0_EQ3_0, W_T0_EQ3_1, W_T0_EQ4_0, W_T0_EQ4_1, W_T0_X5,
    W_T1_Q01_0, W_T1_Q01_1, W_T1_EQ2, W_T1_EQ3_0, W_T1_EQ3_1, W_T1_EQ4_0, W_T1_EQ4_1, W_T1_X5,
    W_T2_Q01_0, W_T2_Q01_1, W_T2_EQ2, W_T2_EQ3_0, W_T2_EQ3_1, W_T2_EQ4_0, W_T2_EQ4_1, W_T2_X5;

ALWAYS_INLINE void s1_v20_u128_prep(void) {
    S1P_P10  = (u1)(((S1P_C9 >> 10) & (S1P_C9 >> 11) & (S1P_C9 >> 12)) & 1u);
    S1P_A10B = xor8((u8)((S1P_C9 >> 10) & 0xfu), 8u);
    S1P_A10E = (u1)(S1P_A10B == 15u);
    S1P_S10S = add8(S1P_A10B, (u8)((S1P_CE0 >> 10) & 0xfu));
    S1P_P18  = (u1)(((S1P_C9 >> 18) & (S1P_C9 >> 19) & (S1P_C9 >> 20) & (S1P_C9 >> 21)) & 1u);
    S1P_SH   = add16((u16)((S1P_C9 >> 18) & 0x1fffu), (u16)((S1P_CE0 >> 18) & 0x1fffu));
    S1P_LO7  = (u8)(S1P_SH & 0x7fu);
    S1P_HI6  = (u8)((S1P_SH >> 7) & 0x3fu);
    S1P_PG   = (u1)(S1P_LO7 >= 126u);
    S1P_SLW  = o1(o1(S1P_P10, S1P_P18), S1P_PG);
}

ALWAYS_INLINE u128_v s1_epil_u128_1blk(
    u8 a0_lo, u8 e0_lo, u8 T_sc,
    u128_v p4, u128_v q4, u128_v x5,
    u128_v q01_0, u128_v q01_1,
    u128_v eq2_0, u128_v eq3_0, u128_v eq3_1,
    u128_v eq4_0, u128_v eq4_1
) {
    u128_v q, e3, e4, c5, eq5;
    if ((e0_lo >> 6) & 1u) { q = q01_1; } else { q = q01_0; }
    if ((a0_lo >> 4) & 1u) { q = va128(q, vn128(eq2_0)); e3 = eq3_1; }
    else                   { q = va128(q, eq2_0);        e3 = eq3_0; }
    if ((a0_lo >> 5) & 1u) { q = va128(q, vn128(e3)); e4 = eq4_1; }
    else                   { q = va128(q, e3);        e4 = eq4_0; }
    if ((a0_lo >> 6) & 1u) {
        if ((T_sc >> 4) & 1u) { q = va128(q, vn128(e4)); c5 = va128(vn128(p4), q4); }
        else                  { q = va128(q, e4);        c5 = vd128(vn128(p4), q4); }
    } else {
        if ((T_sc >> 4) & 1u) { q = va128(q, e4);        c5 = va128(p4, q4); }
        else                  { q = va128(q, vn128(e4)); c5 = vd128(p4, q4); }
    }
    if ((T_sc >> 5) & 1u) { eq5 = vx128(x5, c5); } else { eq5 = vxn128(x5, c5); }
    return va128(q, eq5);
}

NOINLINE void s1_v20_u128_8blk(void) {
    u128_v R0, R1, R2, R3, R4, R5, R6, R7;
    u128_v C8_0, C8_1, C9_0, C9_1, C_A, C_B;

    S1_C9LO7  = (u8)(S1P_C9 & 0x7fu);
    S1_CE0LO7 = (u8)(S1P_CE0 & 0x7fu);
    S1_C9B7   = (u1)((S1P_C9 >> 7) & 1u);
    S1_CE0B7  = (u1)((S1P_CE0 >> 7) & 1u);
    R0 = S1_CE0B7 ? V128O : V128Z;

    /* 1. Bits 7..9 of a0s for c7=0 and c7=1 */
    if (S1_C9B7) {
        W_A7_0 = vn128(NLANE128_0.v); W_A7_1 = NLANE128_0.v;
        if ((u1)((S1P_C9 >> 8) & 1u)) {
            W_A8_0 = vxn128(NLANE128_1.v, NLANE128_0.v); C9_0 = vd128(NLANE128_1.v, NLANE128_0.v);
            W_A8_1 = NLANE128_1.v;                        C9_1 = V128O;
        } else {
            W_A8_0 = vx128(NLANE128_1.v, NLANE128_0.v);  C9_0 = va128(NLANE128_1.v, NLANE128_0.v);
            W_A8_1 = vn128(NLANE128_1.v);                 C9_1 = NLANE128_1.v;
        }
    } else {
        W_A7_0 = NLANE128_0.v; W_A7_1 = vn128(NLANE128_0.v);
        if ((u1)((S1P_C9 >> 8) & 1u)) {
            W_A8_0 = vn128(NLANE128_1.v);                 C9_0 = NLANE128_1.v;
            W_A8_1 = vxn128(NLANE128_1.v, NLANE128_0.v); C9_1 = vd128(NLANE128_1.v, NLANE128_0.v);
        } else {
            W_A8_0 = NLANE128_1.v;                        C9_0 = V128Z;
            W_A8_1 = vx128(NLANE128_1.v, NLANE128_0.v);  C9_1 = va128(NLANE128_1.v, NLANE128_0.v);
        }
    }
    if ((u1)((S1P_C9 >> 9) & 1u)) {
        W_A9_0 = vxn128(NLANE128_2.v, C9_0); W_CA10_0 = vd128(NLANE128_2.v, C9_0);
        W_A9_1 = vxn128(NLANE128_2.v, C9_1); W_CA10_1 = vd128(NLANE128_2.v, C9_1);
    } else {
        W_A9_0 = vx128(NLANE128_2.v, C9_0);  W_CA10_0 = va128(NLANE128_2.v, C9_0);
        W_A9_1 = vx128(NLANE128_2.v, C9_1);  W_CA10_1 = va128(NLANE128_2.v, C9_1);
    }

    /* 2. Scalar low 7 bits (a0s[0..6], e0s[0..6]) and 3-track (c7, e7) classification */
    S1_HI = (u1)(add8(S1_C9LO7, S1_CE0LO7) >> 7);
    S1_AF = add8(S1_C9LO7, 0x71u); S1_A0L0 = and8(S1_AF, 0x7fu); S1_C7 = (u1)(S1_AF >> 7); S1_EF = add8(S1_A0L0, S1_CE0LO7); S1_E0L0 = and8(S1_EF, 0x7fu); S1_E7 = (u1)(S1_EF >> 7); S1_TC0 = S1_C7; S1_TE0 = x1(S1_C7, S1_E7);
    S1_AF = add8(S1_C9LO7, 0x61u); S1_A0L1 = and8(S1_AF, 0x7fu); S1_C7 = (u1)(S1_AF >> 7); S1_EF = add8(S1_A0L1, S1_CE0LO7); S1_E0L1 = and8(S1_EF, 0x7fu); S1_E7 = (u1)(S1_EF >> 7); S1_TC1 = S1_C7; S1_TE1 = x1(S1_C7, S1_E7);
    S1_AF = add8(S1_C9LO7, 0x51u); S1_A0L2 = and8(S1_AF, 0x7fu); S1_C7 = (u1)(S1_AF >> 7); S1_EF = add8(S1_A0L2, S1_CE0LO7); S1_E0L2 = and8(S1_EF, 0x7fu); S1_E7 = (u1)(S1_EF >> 7); S1_TC2 = S1_C7; S1_TE2 = x1(S1_C7, S1_E7);
    S1_AF = add8(S1_C9LO7, 0x41u); S1_A0L3 = and8(S1_AF, 0x7fu); S1_C7 = (u1)(S1_AF >> 7); S1_EF = add8(S1_A0L3, S1_CE0LO7); S1_E0L3 = and8(S1_EF, 0x7fu); S1_E7 = (u1)(S1_EF >> 7); S1_TC3 = S1_C7; S1_TE3 = x1(S1_C7, S1_E7);
    S1_AF = add8(S1_C9LO7, 0x31u); S1_A0L4 = and8(S1_AF, 0x7fu); S1_C7 = (u1)(S1_AF >> 7); S1_EF = add8(S1_A0L4, S1_CE0LO7); S1_E0L4 = and8(S1_EF, 0x7fu); S1_E7 = (u1)(S1_EF >> 7); S1_TC4 = S1_C7; S1_TE4 = x1(S1_C7, S1_E7);
    S1_AF = add8(S1_C9LO7, 0x21u); S1_A0L5 = and8(S1_AF, 0x7fu); S1_C7 = (u1)(S1_AF >> 7); S1_EF = add8(S1_A0L5, S1_CE0LO7); S1_E0L5 = and8(S1_EF, 0x7fu); S1_E7 = (u1)(S1_EF >> 7); S1_TC5 = S1_C7; S1_TE5 = x1(S1_C7, S1_E7);
    S1_AF = add8(S1_C9LO7, 0x11u); S1_A0L6 = and8(S1_AF, 0x7fu); S1_C7 = (u1)(S1_AF >> 7); S1_EF = add8(S1_A0L6, S1_CE0LO7); S1_E0L6 = and8(S1_EF, 0x7fu); S1_E7 = (u1)(S1_EF >> 7); S1_TC6 = S1_C7; S1_TE6 = x1(S1_C7, S1_E7);
    S1_AF = add8(S1_C9LO7, 0x01u); S1_A0L7 = and8(S1_AF, 0x7fu); S1_C7 = (u1)(S1_AF >> 7); S1_EF = add8(S1_A0L7, S1_CE0LO7); S1_E0L7 = and8(S1_EF, 0x7fu); S1_E7 = (u1)(S1_EF >> 7); S1_TC7 = S1_C7; S1_TE7 = x1(S1_C7, S1_E7);

    /* 3. Bits 7..9 of e0s for 3 tracks: tr0=(HI,HI), tr1=(0,1), tr2=(1,0) */
    /* Store e0s[7] -> Q1, e0s[8] -> Q2, e0s[9] -> Q3, carry -> CE */
    if (S1_HI) { R1 = W_A7_1; R2 = W_A8_1; R3 = W_A9_1; W_T0_CA = W_CA10_1; }
    else       { R1 = W_A7_0; R2 = W_A8_0; R3 = W_A9_0; W_T0_CA = W_CA10_0; }
    if (x1(S1_CE0B7, S1_HI)) { W_T0_Q1 = vn128(R1); W_T0_CE = R1; }
    else                     { W_T0_Q1 = R1;        W_T0_CE = R0; }

    W_T1_CA = W_CA10_0;
    if (not1(S1_CE0B7)) { W_T1_Q1 = vn128(W_A7_0); W_T1_CE = W_A7_0; }
    else                { W_T1_Q1 = W_A7_0;        W_T1_CE = V128O; }

    W_T2_CA = W_CA10_1;
    if (S1_CE0B7) { W_T2_Q1 = vn128(W_A7_1); W_T2_CE = W_A7_1; }
    else          { W_T2_Q1 = W_A7_1;        W_T2_CE = V128Z; }

    if ((u1)((S1P_CE0 >> 8) & 1u)) {
        W_T0_Q2 = vxn128(R2, W_T0_CE);     W_T0_CE = vd128(R2, W_T0_CE);
        W_T1_Q2 = vxn128(W_A8_0, W_T1_CE); W_T1_CE = vd128(W_A8_0, W_T1_CE);
        W_T2_Q2 = vxn128(W_A8_1, W_T2_CE); W_T2_CE = vd128(W_A8_1, W_T2_CE);
    } else {
        W_T0_Q2 = vx128(R2, W_T0_CE);      W_T0_CE = va128(R2, W_T0_CE);
        W_T1_Q2 = vx128(W_A8_0, W_T1_CE);  W_T1_CE = va128(W_A8_0, W_T1_CE);
        W_T2_Q2 = vx128(W_A8_1, W_T2_CE);  W_T2_CE = va128(W_A8_1, W_T2_CE);
    }
    if ((u1)((S1P_CE0 >> 9) & 1u)) {
        W_T0_Q3 = vxn128(R3, W_T0_CE);     W_T0_CE = vd128(R3, W_T0_CE);
        W_T1_Q3 = vxn128(W_A9_0, W_T1_CE); W_T1_CE = vd128(W_A9_0, W_T1_CE);
        W_T2_Q3 = vxn128(W_A9_1, W_T2_CE); W_T2_CE = vd128(W_A9_1, W_T2_CE);
    } else {
        W_T0_Q3 = vx128(R3, W_T0_CE);      W_T0_CE = va128(R3, W_T0_CE);
        W_T1_Q3 = vx128(W_A9_0, W_T1_CE);  W_T1_CE = va128(W_A9_0, W_T1_CE);
        W_T2_Q3 = vx128(W_A9_1, W_T2_CE);  W_T2_CE = va128(W_A9_1, W_T2_CE);
    }

    /* 4. Bits 10..13 of e0s -> Q4=e10, Q0=Q5=e11, Q1^=e12, Q2^=e13, CE=ce14 */
    if (!S1P_SLW || !S1P_A10E) {
        S1_SL2 = and8(S1P_S10S, 3u);
        if (S1_SL2 & 2u) {
            if (S1_SL2 & 1u) {
                R4 = vd128(W_T0_CA, W_T0_CE); R5 = vx128(W_T0_CA, W_T0_CE); W_T0_Q4 = vn128(R5); W_T0_Q0 = vn128(R4); W_T0_C12 = R4;
                R4 = vd128(W_T1_CA, W_T1_CE); R5 = vx128(W_T1_CA, W_T1_CE); W_T1_Q4 = vn128(R5); W_T1_Q0 = vn128(R4); W_T1_C12 = R4;
                R4 = vd128(W_T2_CA, W_T2_CE); R5 = vx128(W_T2_CA, W_T2_CE); W_T2_Q4 = vn128(R5); W_T2_Q0 = vn128(R4); W_T2_C12 = R4;
            } else {
                R6 = va128(W_T0_CA, W_T0_CE); R5 = vx128(W_T0_CA, W_T0_CE); W_T0_Q4 = R5; W_T0_Q0 = vn128(R6); W_T0_C12 = R6;
                R6 = va128(W_T1_CA, W_T1_CE); R5 = vx128(W_T1_CA, W_T1_CE); W_T1_Q4 = R5; W_T1_Q0 = vn128(R6); W_T1_C12 = R6;
                R6 = va128(W_T2_CA, W_T2_CE); R5 = vx128(W_T2_CA, W_T2_CE); W_T2_Q4 = R5; W_T2_Q0 = vn128(R6); W_T2_C12 = R6;
            }
        } else {
            if (S1_SL2 & 1u) {
                R4 = vd128(W_T0_CA, W_T0_CE); R5 = vx128(W_T0_CA, W_T0_CE); W_T0_Q4 = vn128(R5); W_T0_Q0 = R4; W_T0_C12 = V128Z;
                R4 = vd128(W_T1_CA, W_T1_CE); R5 = vx128(W_T1_CA, W_T1_CE); W_T1_Q4 = vn128(R5); W_T1_Q0 = R4; W_T1_C12 = V128Z;
                R4 = vd128(W_T2_CA, W_T2_CE); R5 = vx128(W_T2_CA, W_T2_CE); W_T2_Q4 = vn128(R5); W_T2_Q0 = R4; W_T2_C12 = V128Z;
            } else {
                R6 = va128(W_T0_CA, W_T0_CE); R5 = vx128(W_T0_CA, W_T0_CE); W_T0_Q4 = R5; W_T0_Q0 = R6; W_T0_C12 = V128Z;
                R6 = va128(W_T1_CA, W_T1_CE); R5 = vx128(W_T1_CA, W_T1_CE); W_T1_Q4 = R5; W_T1_Q0 = R6; W_T1_C12 = V128Z;
                R6 = va128(W_T2_CA, W_T2_CE); R5 = vx128(W_T2_CA, W_T2_CE); W_T2_Q4 = R5; W_T2_Q0 = R6; W_T2_C12 = V128Z;
            }
        }
        W_T0_Q5 = W_T0_Q0; W_T1_Q5 = W_T1_Q0; W_T2_Q5 = W_T2_Q0;
        if ((S1P_S10S >> 2) & 1u) {
            W_T0_Q1 = vxn128(W_T0_Q1, W_T0_C12); W_T1_Q1 = vxn128(W_T1_Q1, W_T1_C12); W_T2_Q1 = vxn128(W_T2_Q1, W_T2_C12);
        } else {
            W_T0_Q1 = vx128(W_T0_Q1, W_T0_C12); W_T0_C12 = V128Z;
            W_T1_Q1 = vx128(W_T1_Q1, W_T1_C12); W_T1_C12 = V128Z;
            W_T2_Q1 = vx128(W_T2_Q1, W_T2_C12); W_T2_C12 = V128Z;
        }
        if ((S1P_S10S >> 3) & 1u) {
            W_T0_Q2 = vxn128(W_T0_Q2, W_T0_C12); W_T1_Q2 = vxn128(W_T1_Q2, W_T1_C12); W_T2_Q2 = vxn128(W_T2_Q2, W_T2_C12);
        } else {
            W_T0_Q2 = vx128(W_T0_Q2, W_T0_C12); W_T0_C12 = V128Z;
            W_T1_Q2 = vx128(W_T1_Q2, W_T1_C12); W_T1_C12 = V128Z;
            W_T2_Q2 = vx128(W_T2_Q2, W_T2_C12); W_T2_C12 = V128Z;
        }
        if ((S1P_S10S >> 4) & 1u) { W_T0_CE = V128O; W_T1_CE = V128O; W_T2_CE = V128O; }
        else                      { W_T0_CE = W_T0_C12; W_T1_CE = W_T1_C12; W_T2_CE = W_T2_C12; }
    } else {
        /* Slow path A10E: c9[10..13] == 0b0111 => a0s[10..13] = ~c_a10, c_a14 = c_a10 */
        R1 = vn128(W_T0_CA); R2 = vn128(W_T1_CA); R3 = vn128(W_T2_CA);
        if ((u1)((S1P_CE0 >> 10) & 1u)) {
            W_T0_Q4 = vxn128(R1, W_T0_CE); W_T0_CE = vd128(R1, W_T0_CE);
            W_T1_Q4 = vxn128(R2, W_T1_CE); W_T1_CE = vd128(R2, W_T1_CE);
            W_T2_Q4 = vxn128(R3, W_T2_CE); W_T2_CE = vd128(R3, W_T2_CE);
        } else {
            W_T0_Q4 = vx128(R1, W_T0_CE);  W_T0_CE = va128(R1, W_T0_CE);
            W_T1_Q4 = vx128(R2, W_T1_CE);  W_T1_CE = va128(R2, W_T1_CE);
            W_T2_Q4 = vx128(R3, W_T2_CE);  W_T2_CE = va128(R3, W_T2_CE);
        }
        if ((u1)((S1P_CE0 >> 11) & 1u)) {
            W_T0_Q0 = vxn128(R1, W_T0_CE); W_T0_CE = vd128(R1, W_T0_CE);
            W_T1_Q0 = vxn128(R2, W_T1_CE); W_T1_CE = vd128(R2, W_T1_CE);
            W_T2_Q0 = vxn128(R3, W_T2_CE); W_T2_CE = vd128(R3, W_T2_CE);
        } else {
            W_T0_Q0 = vx128(R1, W_T0_CE);  W_T0_CE = va128(R1, W_T0_CE);
            W_T1_Q0 = vx128(R2, W_T1_CE);  W_T1_CE = va128(R2, W_T1_CE);
            W_T2_Q0 = vx128(R3, W_T2_CE);  W_T2_CE = va128(R3, W_T2_CE);
        }
        W_T0_Q5 = W_T0_Q0; W_T1_Q5 = W_T1_Q0; W_T2_Q5 = W_T2_Q0;
        if ((u1)((S1P_CE0 >> 12) & 1u)) {
            R4 = vxn128(R1, W_T0_CE); W_T0_CE = vd128(R1, W_T0_CE);
            R5 = vxn128(R2, W_T1_CE); W_T1_CE = vd128(R2, W_T1_CE);
            R6 = vxn128(R3, W_T2_CE); W_T2_CE = vd128(R3, W_T2_CE);
        } else {
            R4 = vx128(R1, W_T0_CE);  W_T0_CE = va128(R1, W_T0_CE);
            R5 = vx128(R2, W_T1_CE);  W_T1_CE = va128(R2, W_T1_CE);
            R6 = vx128(R3, W_T2_CE);  W_T2_CE = va128(R3, W_T2_CE);
        }
        W_T0_Q1 = vx128(W_T0_Q1, R4); W_T1_Q1 = vx128(W_T1_Q1, R5); W_T2_Q1 = vx128(W_T2_Q1, R6);
        if ((u1)((S1P_CE0 >> 13) & 1u)) {
            R4 = vxn128(R1, W_T0_CE); W_T0_CE = vd128(R1, W_T0_CE);
            R5 = vxn128(R2, W_T1_CE); W_T1_CE = vd128(R2, W_T1_CE);
            R6 = vxn128(R3, W_T2_CE); W_T2_CE = vd128(R3, W_T2_CE);
        } else {
            R4 = vx128(R1, W_T0_CE);  W_T0_CE = va128(R1, W_T0_CE);
            R5 = vx128(R2, W_T1_CE);  W_T1_CE = va128(R2, W_T1_CE);
            R6 = vx128(R3, W_T2_CE);  W_T2_CE = va128(R3, W_T2_CE);
        }
        W_T0_Q2 = vx128(W_T0_Q2, R4); W_T1_Q2 = vx128(W_T1_Q2, R5); W_T2_Q2 = vx128(W_T2_Q2, R6);
    }

    /* 5. Bits 14..18 of a0s (only 4 lane bits NLANE128_3..6; A[18]=1 fixed => ~A[18]=0!) */
    if (!S1P_SLW || !S1P_A10E) {
        if ((S1P_C9 >> 13) & 1u) {
            if ((u1)((S1P_C9 >> 14) & 1u)) { R4 = NLANE128_3.v;        R5 = V128O; }
            else                           { R4 = vn128(NLANE128_3.v); R5 = NLANE128_3.v; }
        } else {
            if ((u1)((S1P_C9 >> 14) & 1u)) { R4 = vn128(NLANE128_3.v); R5 = NLANE128_3.v; }
            else                           { R4 = NLANE128_3.v;        R5 = V128Z; }
        }
        W_A14_0 = R4; W_A14_1 = R4;
        if ((u1)((S1P_C9 >> 15) & 1u)) { R4 = vxn128(NLANE128_4.v, R5); R5 = vd128(NLANE128_4.v, R5); }
        else                           { R4 = vx128(NLANE128_4.v, R5);  R5 = va128(NLANE128_4.v, R5); }
        W_A15_0 = R4; W_A15_1 = R4;
        if ((u1)((S1P_C9 >> 16) & 1u)) { R4 = vxn128(NLANE128_5.v, R5); R5 = vd128(NLANE128_5.v, R5); }
        else                           { R4 = vx128(NLANE128_5.v, R5);  R5 = va128(NLANE128_5.v, R5); }
        W_A16_0 = R4; W_A16_1 = R4;
        if ((u1)((S1P_C9 >> 17) & 1u)) { R4 = vxn128(NLANE128_6.v, R5); R5 = vd128(NLANE128_6.v, R5); }
        else                           { R4 = vx128(NLANE128_6.v, R5);  R5 = va128(NLANE128_6.v, R5); }
        W_A17_0 = R4; W_A17_1 = R4;
        W_CA18_0 = R5; W_CA18_1 = R5;
        R6 = ((S1P_C9 >> 18) & 1u) ? vn128(R5) : R5;
        W_A18_0 = R6; W_A18_1 = R6;
    } else {
        C_A = W_CA10_0; C_B = W_CA10_1;
        if ((u1)((S1P_C9 >> 14) & 1u)) {
            W_A14_0 = vxn128(NLANE128_3.v, C_A); C_A = vd128(NLANE128_3.v, C_A);
            W_A14_1 = vxn128(NLANE128_3.v, C_B); C_B = vd128(NLANE128_3.v, C_B);
        } else {
            W_A14_0 = vx128(NLANE128_3.v, C_A);  C_A = va128(NLANE128_3.v, C_A);
            W_A14_1 = vx128(NLANE128_3.v, C_B);  C_B = va128(NLANE128_3.v, C_B);
        }
        if ((u1)((S1P_C9 >> 15) & 1u)) {
            W_A15_0 = vxn128(NLANE128_4.v, C_A); C_A = vd128(NLANE128_4.v, C_A);
            W_A15_1 = vxn128(NLANE128_4.v, C_B); C_B = vd128(NLANE128_4.v, C_B);
        } else {
            W_A15_0 = vx128(NLANE128_4.v, C_A);  C_A = va128(NLANE128_4.v, C_A);
            W_A15_1 = vx128(NLANE128_4.v, C_B);  C_B = va128(NLANE128_4.v, C_B);
        }
        if ((u1)((S1P_C9 >> 16) & 1u)) {
            W_A16_0 = vxn128(NLANE128_5.v, C_A); C_A = vd128(NLANE128_5.v, C_A);
            W_A16_1 = vxn128(NLANE128_5.v, C_B); C_B = vd128(NLANE128_5.v, C_B);
        } else {
            W_A16_0 = vx128(NLANE128_5.v, C_A);  C_A = va128(NLANE128_5.v, C_A);
            W_A16_1 = vx128(NLANE128_5.v, C_B);  C_B = va128(NLANE128_5.v, C_B);
        }
        if ((u1)((S1P_C9 >> 17) & 1u)) {
            W_A17_0 = vxn128(NLANE128_6.v, C_A); C_A = vd128(NLANE128_6.v, C_A);
            W_A17_1 = vxn128(NLANE128_6.v, C_B); C_B = vd128(NLANE128_6.v, C_B);
        } else {
            W_A17_0 = vx128(NLANE128_6.v, C_A);  C_A = va128(NLANE128_6.v, C_A);
            W_A17_1 = vx128(NLANE128_6.v, C_B);  C_B = va128(NLANE128_6.v, C_B);
        }
        W_CA18_0 = C_A; W_CA18_1 = C_B;
        if ((S1P_C9 >> 18) & 1u) { W_A18_0 = vn128(C_A); W_A18_1 = vn128(C_B); }
        else                     { W_A18_0 = C_A;        W_A18_1 = C_B; }
    }

    /* Route a0s[14..17] + c_a18 to the 3 e0s tracks */
    if (S1_HI) {
        W_T0_P1 = W_A14_1; W_T0_P2 = W_A15_1; W_T0_P3 = W_A16_1; W_T0_P4 = W_A17_1; W_T0_CA = W_CA18_1;
    } else {
        W_T0_P1 = W_A14_0; W_T0_P2 = W_A15_0; W_T0_P3 = W_A16_0; W_T0_P4 = W_A17_0; W_T0_CA = W_CA18_0;
    }
    W_T1_P1 = W_A14_0; W_T1_P2 = W_A15_0; W_T1_P3 = W_A16_0; W_T1_P4 = W_A17_0; W_T1_CA = W_CA18_0;
    W_T2_P1 = W_A14_1; W_T2_P2 = W_A15_1; W_T2_P3 = W_A16_1; W_T2_P4 = W_A17_1; W_T2_CA = W_CA18_1;

    /* 6. Bits 14..16 of e0s -> Q3^=e14, Q4^=e15, Q5^=e16; bit 17 carry only if PG */
    if ((u1)((S1P_CE0 >> 14) & 1u)) {
        R4 = vxn128(W_T0_P1, W_T0_CE); W_T0_CE = vd128(W_T0_P1, W_T0_CE);
        R5 = vxn128(W_T1_P1, W_T1_CE); W_T1_CE = vd128(W_T1_P1, W_T1_CE);
        R6 = vxn128(W_T2_P1, W_T2_CE); W_T2_CE = vd128(W_T2_P1, W_T2_CE);
    } else {
        R4 = vx128(W_T0_P1, W_T0_CE);  W_T0_CE = va128(W_T0_P1, W_T0_CE);
        R5 = vx128(W_T1_P1, W_T1_CE);  W_T1_CE = va128(W_T1_P1, W_T1_CE);
        R6 = vx128(W_T2_P1, W_T2_CE);  W_T2_CE = va128(W_T2_P1, W_T2_CE);
    }
    W_T0_Q3 = vx128(W_T0_Q3, R4); W_T1_Q3 = vx128(W_T1_Q3, R5); W_T2_Q3 = vx128(W_T2_Q3, R6);

    if ((u1)((S1P_CE0 >> 15) & 1u)) {
        R4 = vxn128(W_T0_P2, W_T0_CE); W_T0_CE = vd128(W_T0_P2, W_T0_CE);
        R5 = vxn128(W_T1_P2, W_T1_CE); W_T1_CE = vd128(W_T1_P2, W_T1_CE);
        R6 = vxn128(W_T2_P2, W_T2_CE); W_T2_CE = vd128(W_T2_P2, W_T2_CE);
    } else {
        R4 = vx128(W_T0_P2, W_T0_CE);  W_T0_CE = va128(W_T0_P2, W_T0_CE);
        R5 = vx128(W_T1_P2, W_T1_CE);  W_T1_CE = va128(W_T1_P2, W_T1_CE);
        R6 = vx128(W_T2_P2, W_T2_CE);  W_T2_CE = va128(W_T2_P2, W_T2_CE);
    }
    W_T0_Q4 = vx128(W_T0_Q4, R4); W_T1_Q4 = vx128(W_T1_Q4, R5); W_T2_Q4 = vx128(W_T2_Q4, R6);

    if ((u1)((S1P_CE0 >> 16) & 1u)) {
        R4 = vxn128(W_T0_P3, W_T0_CE);
        R5 = vxn128(W_T1_P3, W_T1_CE);
        R6 = vxn128(W_T2_P3, W_T2_CE);
    } else {
        R4 = vx128(W_T0_P3, W_T0_CE);
        R5 = vx128(W_T1_P3, W_T1_CE);
        R6 = vx128(W_T2_P3, W_T2_CE);
    }
    W_T0_Q5 = vx128(W_T0_Q5, R4); W_T1_Q5 = vx128(W_T1_Q5, R5); W_T2_Q5 = vx128(W_T2_Q5, R6);

    if (S1P_SLW && S1P_PG) {
        if ((u1)((S1P_CE0 >> 16) & 1u)) {
            W_T0_CE = vd128(W_T0_P3, W_T0_CE); W_T1_CE = vd128(W_T1_P3, W_T1_CE); W_T2_CE = vd128(W_T2_P3, W_T2_CE);
        } else {
            W_T0_CE = va128(W_T0_P3, W_T0_CE); W_T1_CE = va128(W_T1_P3, W_T1_CE); W_T2_CE = va128(W_T2_P3, W_T2_CE);
        }
        if ((u1)((S1P_CE0 >> 17) & 1u)) {
            W_T0_CE = vd128(W_T0_P4, W_T0_CE); W_T1_CE = vd128(W_T1_P4, W_T1_CE); W_T2_CE = vd128(W_T2_P4, W_T2_CE);
        } else {
            W_T0_CE = va128(W_T0_P4, W_T0_CE); W_T1_CE = va128(W_T1_P4, W_T1_CE); W_T2_CE = va128(W_T2_P4, W_T2_CE);
        }
    }

    /* 7. High bits: a0s[22..27] into P0..P5, and e0s[25..30] into Q0..Q5 */
    /* P5 base = a0s[7] ^ a0s[18] (Note: when !A10E, A18_0==A18_1 and A7_1==~A7_0 => P5_1 = ~P5_0!) */
    if (!S1P_SLW || !S1P_A10E) {
        W_P5_0 = vx128(W_A7_0, W_A18_0);
        W_P5_1 = vn128(W_P5_0);
    } else {
        W_P5_0 = vx128(W_A7_0, W_A18_0);
        W_P5_1 = vx128(W_A7_1, W_A18_1);
    }
    W_P1_0 = W_A14_0; W_P2_0 = W_A15_0; W_P3_0 = W_A16_0; W_P4_0 = W_A17_0;
    W_P1_1 = W_A14_1; W_P2_1 = W_A15_1; W_P3_1 = W_A16_1; W_P4_1 = W_A17_1;

    if (S1P_SLW && S1P_P18) {
        C8_0 = W_CA18_0; C8_1 = W_CA18_1;
        /* Bit 22 -> P0_a22 saved in R2/R3 */
        if ((S1P_C9 >> 22) & 1u) { R2 = vn128(C8_0); R3 = vn128(C8_1); }
        else                     { R2 = C8_0; C8_0 = V128Z; R3 = C8_1; C8_1 = V128Z; }
        if ((S1P_C9 >> 23) & 1u) { W_P1_0 = vxn128(W_P1_0, C8_0); W_P1_1 = vxn128(W_P1_1, C8_1); }
        else                     { W_P1_0 = vx128(W_P1_0, C8_0); C8_0 = V128Z; W_P1_1 = vx128(W_P1_1, C8_1); C8_1 = V128Z; }
        if ((S1P_C9 >> 24) & 1u) { W_P2_0 = vxn128(W_P2_0, C8_0); W_P2_1 = vxn128(W_P2_1, C8_1); }
        else                     { W_P2_0 = vx128(W_P2_0, C8_0); C8_0 = V128Z; W_P2_1 = vx128(W_P2_1, C8_1); C8_1 = V128Z; }
        if ((S1P_C9 >> 25) & 1u) { W_P3_0 = vxn128(W_P3_0, C8_0); W_P3_1 = vxn128(W_P3_1, C8_1); }
        else                     { W_P3_0 = vx128(W_P3_0, C8_0); C8_0 = V128Z; W_P3_1 = vx128(W_P3_1, C8_1); C8_1 = V128Z; }
        if ((S1P_C9 >> 26) & 1u) { W_P4_0 = vxn128(W_P4_0, C8_0); W_P4_1 = vxn128(W_P4_1, C8_1); }
        else                     { W_P4_0 = vx128(W_P4_0, C8_0); C8_0 = V128Z; W_P4_1 = vx128(W_P4_1, C8_1); C8_1 = V128Z; }
        if ((S1P_C9 >> 27) & 1u) { W_P5_0 = vxn128(W_P5_0, C8_0); W_P5_1 = vxn128(W_P5_1, C8_1); }
        else                     { W_P5_0 = vx128(W_P5_0, C8_0); W_P5_1 = vx128(W_P5_1, C8_1); }
        /* Assemble P0 = a0s[2] ^ a0s[13] ^ a0s[22] */
        if (S1P_P10) {
            if ((S1P_C9 >> 13) & 1u) { W_P0_0 = vx128(W_CA10_0, R2);  W_P0_1 = vx128(W_CA10_1, R3); }
            else                     { W_P0_0 = vxn128(W_CA10_0, R2); W_P0_1 = vxn128(W_CA10_1, R3); }
        } else {
            if ((S1P_C9 >> 13) & 1u) { W_P0_0 = R2;        W_P0_1 = R3; }
            else                     { W_P0_0 = vn128(R2); W_P0_1 = vn128(R3); }
        }
        if ((S1_A0L0 >> 2) & 1u) { W_P0_0 = vn128(W_P0_0); W_P0_1 = vn128(W_P0_1); }
    } else {
        if ((S1P_C9 >> 23) & 1u) { W_P1_0 = vn128(W_P1_0); W_P1_1 = vn128(W_P1_1); }
        if ((S1P_C9 >> 24) & 1u) { W_P2_0 = vn128(W_P2_0); W_P2_1 = vn128(W_P2_1); }
        if ((S1P_C9 >> 25) & 1u) { W_P3_0 = vn128(W_P3_0); W_P3_1 = vn128(W_P3_1); }
        if ((S1P_C9 >> 26) & 1u) { W_P4_0 = vn128(W_P4_0); W_P4_1 = vn128(W_P4_1); }
        if ((S1P_C9 >> 27) & 1u) { W_P5_0 = vn128(W_P5_0); W_P5_1 = vn128(W_P5_1); }
        if (S1P_SLW && S1P_P10) {
            S1_P0SC = (u1)(((S1_A0L0 >> 2) ^ (S1P_C9 >> 13) ^ (S1P_C9 >> 22)) & 1u);
            if (S1_P0SC) { W_P0_0 = W_CA10_0;        W_P0_1 = W_CA10_1; }
            else         { W_P0_0 = vn128(W_CA10_0); W_P0_1 = vn128(W_CA10_1); }
        } else {
            S1_P0SC = (u1)(((S1_A0L0 >> 2) ^ (S1P_C9 >> 13) ^ 1u ^ (S1P_C9 >> 22)) & 1u);
        }
    }

    /* Fold a0_lo[3] into P1 */
    if ((S1_A0L0 >> 3) & 1u) { W_P1_0 = vn128(W_P1_0); W_P1_1 = vn128(W_P1_1); }

    /* High e0s[25..30] into Q0..Q5 */
    if (S1P_SLW && S1P_PG) {
        if ((u1)(S1P_LO7 & 1u)) {
            W_T0_C12 = vd128(W_T0_CA, W_T0_CE); W_T1_C12 = vd128(W_T1_CA, W_T1_CE); W_T2_C12 = vd128(W_T2_CA, W_T2_CE);
        } else {
            W_T0_C12 = va128(W_T0_CA, W_T0_CE); W_T1_C12 = va128(W_T1_CA, W_T1_CE); W_T2_C12 = va128(W_T2_CA, W_T2_CE);
        }
        if ((S1P_HI6 >> 0) & 1u) { W_T0_Q0 = vxn128(W_T0_Q0, W_T0_C12); W_T1_Q0 = vxn128(W_T1_Q0, W_T1_C12); W_T2_Q0 = vxn128(W_T2_Q0, W_T2_C12); }
        else                     { W_T0_Q0 = vx128(W_T0_Q0, W_T0_C12); W_T0_C12 = V128Z; W_T1_Q0 = vx128(W_T1_Q0, W_T1_C12); W_T1_C12 = V128Z; W_T2_Q0 = vx128(W_T2_Q0, W_T2_C12); W_T2_C12 = V128Z; }
        if ((S1P_HI6 >> 1) & 1u) { W_T0_Q1 = vxn128(W_T0_Q1, W_T0_C12); W_T1_Q1 = vxn128(W_T1_Q1, W_T1_C12); W_T2_Q1 = vxn128(W_T2_Q1, W_T2_C12); }
        else                     { W_T0_Q1 = vx128(W_T0_Q1, W_T0_C12); W_T0_C12 = V128Z; W_T1_Q1 = vx128(W_T1_Q1, W_T1_C12); W_T1_C12 = V128Z; W_T2_Q1 = vx128(W_T2_Q1, W_T2_C12); W_T2_C12 = V128Z; }
        if ((S1P_HI6 >> 2) & 1u) { W_T0_Q2 = vxn128(W_T0_Q2, W_T0_C12); W_T1_Q2 = vxn128(W_T1_Q2, W_T1_C12); W_T2_Q2 = vxn128(W_T2_Q2, W_T2_C12); }
        else                     { W_T0_Q2 = vx128(W_T0_Q2, W_T0_C12); W_T0_C12 = V128Z; W_T1_Q2 = vx128(W_T1_Q2, W_T1_C12); W_T1_C12 = V128Z; W_T2_Q2 = vx128(W_T2_Q2, W_T2_C12); W_T2_C12 = V128Z; }
        if ((S1P_HI6 >> 3) & 1u) { W_T0_Q3 = vxn128(W_T0_Q3, W_T0_C12); W_T1_Q3 = vxn128(W_T1_Q3, W_T1_C12); W_T2_Q3 = vxn128(W_T2_Q3, W_T2_C12); }
        else                     { W_T0_Q3 = vx128(W_T0_Q3, W_T0_C12); W_T0_C12 = V128Z; W_T1_Q3 = vx128(W_T1_Q3, W_T1_C12); W_T1_C12 = V128Z; W_T2_Q3 = vx128(W_T2_Q3, W_T2_C12); W_T2_C12 = V128Z; }
        if ((S1P_HI6 >> 4) & 1u) { W_T0_Q4 = vxn128(W_T0_Q4, W_T0_C12); W_T1_Q4 = vxn128(W_T1_Q4, W_T1_C12); W_T2_Q4 = vxn128(W_T2_Q4, W_T2_C12); }
        else                     { W_T0_Q4 = vx128(W_T0_Q4, W_T0_C12); W_T0_C12 = V128Z; W_T1_Q4 = vx128(W_T1_Q4, W_T1_C12); W_T1_C12 = V128Z; W_T2_Q4 = vx128(W_T2_Q4, W_T2_C12); W_T2_C12 = V128Z; }
        if ((S1P_HI6 >> 5) & 1u) { W_T0_Q5 = vxn128(W_T0_Q5, W_T0_C12); W_T1_Q5 = vxn128(W_T1_Q5, W_T1_C12); W_T2_Q5 = vxn128(W_T2_Q5, W_T2_C12); }
        else                     { W_T0_Q5 = vx128(W_T0_Q5, W_T0_C12); W_T1_Q5 = vx128(W_T1_Q5, W_T1_C12); W_T2_Q5 = vx128(W_T2_Q5, W_T2_C12); }
    } else {
        if ((S1P_HI6 >> 0) & 1u) { W_T0_Q0 = vn128(W_T0_Q0); W_T1_Q0 = vn128(W_T1_Q0); W_T2_Q0 = vn128(W_T2_Q0); }
        if ((S1P_HI6 >> 1) & 1u) { W_T0_Q1 = vn128(W_T0_Q1); W_T1_Q1 = vn128(W_T1_Q1); W_T2_Q1 = vn128(W_T2_Q1); }
        if ((S1P_HI6 >> 2) & 1u) { W_T0_Q2 = vn128(W_T0_Q2); W_T1_Q2 = vn128(W_T1_Q2); W_T2_Q2 = vn128(W_T2_Q2); }
        if ((S1P_HI6 >> 3) & 1u) { W_T0_Q3 = vn128(W_T0_Q3); W_T1_Q3 = vn128(W_T1_Q3); W_T2_Q3 = vn128(W_T2_Q3); }
        if ((S1P_HI6 >> 4) & 1u) { W_T0_Q4 = vn128(W_T0_Q4); W_T1_Q4 = vn128(W_T1_Q4); W_T2_Q4 = vn128(W_T2_Q4); }
        if ((S1P_HI6 >> 5) & 1u) { W_T0_Q5 = vn128(W_T0_Q5); W_T1_Q5 = vn128(W_T1_Q5); W_T2_Q5 = vn128(W_T2_Q5); }
    }

    /* Route final P0..P5 to the 3 tracks */
    if (S1_HI) {
        W_T0_P0 = W_P0_1; W_T0_P1 = W_P1_1; W_T0_P2 = W_P2_1; W_T0_P3 = W_P3_1; W_T0_P4 = W_P4_1; W_T0_P5 = W_P5_1;
    } else {
        W_T0_P0 = W_P0_0; W_T0_P1 = W_P1_0; W_T0_P2 = W_P2_0; W_T0_P3 = W_P3_0; W_T0_P4 = W_P4_0; W_T0_P5 = W_P5_0;
    }
    W_T1_P0 = W_P0_0; W_T1_P1 = W_P1_0; W_T1_P2 = W_P2_0; W_T1_P3 = W_P3_0; W_T1_P4 = W_P4_0; W_T1_P5 = W_P5_0;
    W_T2_P0 = W_P0_1; W_T2_P1 = W_P1_1; W_T2_P2 = W_P2_1; W_T2_P3 = W_P3_1; W_T2_P4 = W_P4_1; W_T2_P5 = W_P5_1;

    /* 8. Scalar 6-bit targets T_sc0..3 (identical in bits 0..3 across all 8 blocks!) */
    S1_X6  = (u8)(S1P_C0X1 & 0x3fu);
    S1_A6  = (u8)(S1P_C0A1 & 0x3fu);
    S1_46  = (u8)(S1P_C4X5 & 0x3fu);
    S1_V6  = (u8)(S1P_CV5  & 0x3fu);
    S1_K54 = sub8((u8)S1_F0_LO6, (u8)(S1P_CX0 & 0x3fu));
    S1_TSC0 = and8(sub8(add8(S1_K54, S1_A0L0), add8(xor8(S1_A6, and8(S1_A0L0, S1_X6)), xor8(S1_V6, and8(S1_E0L0, S1_46)))), 0x3fu);
    S1_TSC1 = and8(sub8(add8(S1_K54, S1_A0L1), add8(xor8(S1_A6, and8(S1_A0L1, S1_X6)), xor8(S1_V6, and8(S1_E0L1, S1_46)))), 0x3fu);
    S1_TSC2 = and8(sub8(add8(S1_K54, S1_A0L2), add8(xor8(S1_A6, and8(S1_A0L2, S1_X6)), xor8(S1_V6, and8(S1_E0L2, S1_46)))), 0x3fu);
    S1_TSC3 = and8(sub8(add8(S1_K54, S1_A0L3), add8(xor8(S1_A6, and8(S1_A0L3, S1_X6)), xor8(S1_V6, and8(S1_E0L3, S1_46)))), 0x3fu);
    S1_T0 = (u1)(S1_TSC0 & 1u);
    S1_T1 = (u1)((S1_TSC0 >> 1) & 1u);
    S1_T2 = (u1)((S1_TSC0 >> 2) & 1u);
    S1_T3 = (u1)((S1_TSC0 >> 3) & 1u);

    /* 9. Shared 3-track bits 0..4 equality & carry precomputation */
    if (!S1P_SLW || (!S1P_P10 && !S1P_P18)) {
        /* P0 is scalar S1_P0SC -> zero xor128 for EQ0 and zero extra xor128 for c1! */
        if (x1(S1_P0SC, S1_T0)) { R0 = W_T0_Q0;        R1 = W_T1_Q0;        R2 = W_T2_Q0; }
        else                    { R0 = vn128(W_T0_Q0); R1 = vn128(W_T1_Q0); R2 = vn128(W_T2_Q0); }
        S1_C1SC = (u1)(not1(S1_T0) & S1_P0SC);
        if (x1(S1_T1, S1_C1SC)) {
            R3 = vx128(W_T0_P1, W_T0_Q1);  R4 = vx128(W_T1_P1, W_T1_Q1);  R5 = vx128(W_T2_P1, W_T2_Q1);
        } else {
            R3 = vxn128(W_T0_P1, W_T0_Q1); R4 = vxn128(W_T1_P1, W_T1_Q1); R5 = vxn128(W_T2_P1, W_T2_Q1);
        }
    } else {
        R3 = vx128(W_T0_P1, W_T0_Q1); R4 = vx128(W_T1_P1, W_T1_Q1); R5 = vx128(W_T2_P1, W_T2_Q1);
        if (S1_T0) {
            R0 = vx128(W_T0_P0, W_T0_Q0); R1 = vx128(W_T1_P0, W_T1_Q0); R2 = vx128(W_T2_P0, W_T2_Q0);
            if (!S1_T1) { R3 = vn128(R3); R4 = vn128(R4); R5 = vn128(R5); }
        } else {
            R0 = vxn128(W_T0_P0, W_T0_Q0); R1 = vxn128(W_T1_P0, W_T1_Q0); R2 = vxn128(W_T2_P0, W_T2_Q0);
            if (S1_T1) { R3 = vx128(R3, W_T0_P0);  R4 = vx128(R4, W_T1_P0);  R5 = vx128(R5, W_T2_P0); }
            else       { R3 = vxn128(R3, W_T0_P0); R4 = vxn128(R4, W_T1_P0); R5 = vxn128(R5, W_T2_P0); }
        }
    }
    W_T0_Q01_0 = va128(R0, R3); W_T0_Q01_1 = va128(vn128(R0), R3);
    W_T1_Q01_0 = va128(R1, R4); W_T1_Q01_1 = va128(vn128(R1), R4);
    W_T2_Q01_0 = va128(R2, R5); W_T2_Q01_1 = va128(vn128(R2), R5);

    /* c2 and EQ2_0 */
    if (S1_T1) {
        R0 = va128(W_T0_P1, W_T0_Q1); R1 = va128(W_T1_P1, W_T1_Q1); R2 = va128(W_T2_P1, W_T2_Q1);
    } else {
        R0 = vd128(W_T0_P1, W_T0_Q1); R1 = vd128(W_T1_P1, W_T1_Q1); R2 = vd128(W_T2_P1, W_T2_Q1);
    }
    R3 = vx128(W_T0_P2, W_T0_Q2); R4 = vx128(W_T1_P2, W_T1_Q2); R5 = vx128(W_T2_P2, W_T2_Q2);
    if (S1_T2) {
        W_T0_EQ2 = vx128(R3, R0);  W_T1_EQ2 = vx128(R4, R1);  W_T2_EQ2 = vx128(R5, R2);
        R0 = va128(W_T0_P2, W_T0_Q2); R3 = va128(vn128(W_T0_P2), W_T0_Q2);
        R1 = va128(W_T1_P2, W_T1_Q2); R4 = va128(vn128(W_T1_P2), W_T1_Q2);
        R2 = va128(W_T2_P2, W_T2_Q2); R5 = va128(vn128(W_T2_P2), W_T2_Q2);
    } else {
        W_T0_EQ2 = vxn128(R3, R0); W_T1_EQ2 = vxn128(R4, R1); W_T2_EQ2 = vxn128(R5, R2);
        R0 = vd128(W_T0_P2, W_T0_Q2); R3 = vd128(vn128(W_T0_P2), W_T0_Q2);
        R1 = vd128(W_T1_P2, W_T1_Q2); R4 = vd128(vn128(W_T1_P2), W_T1_Q2);
        R2 = vd128(W_T2_P2, W_T2_Q2); R5 = vd128(vn128(W_T2_P2), W_T2_Q2);
    }

    /* EQ3_0, EQ3_1, c4_0, c4_1 */
    if (S1_T3) {
        R6 = vx128(W_T0_P3, W_T0_Q3); W_T0_EQ3_0 = vx128(R6, R0);  W_T0_EQ3_1 = vx128(R6, R3);  R0 = va128(W_T0_P3, W_T0_Q3); R3 = va128(vn128(W_T0_P3), W_T0_Q3);
        R6 = vx128(W_T1_P3, W_T1_Q3); W_T1_EQ3_0 = vx128(R6, R1);  W_T1_EQ3_1 = vx128(R6, R4);  R1 = va128(W_T1_P3, W_T1_Q3); R4 = va128(vn128(W_T1_P3), W_T1_Q3);
        R6 = vx128(W_T2_P3, W_T2_Q3); W_T2_EQ3_0 = vx128(R6, R2);  W_T2_EQ3_1 = vx128(R6, R5);  R2 = va128(W_T2_P3, W_T2_Q3); R5 = va128(vn128(W_T2_P3), W_T2_Q3);
    } else {
        R6 = vx128(W_T0_P3, W_T0_Q3); W_T0_EQ3_0 = vxn128(R6, R0); W_T0_EQ3_1 = vxn128(R6, R3); R0 = vd128(W_T0_P3, W_T0_Q3); R3 = vd128(vn128(W_T0_P3), W_T0_Q3);
        R6 = vx128(W_T1_P3, W_T1_Q3); W_T1_EQ3_0 = vxn128(R6, R1); W_T1_EQ3_1 = vxn128(R6, R4); R1 = vd128(W_T1_P3, W_T1_Q3); R4 = vd128(vn128(W_T1_P3), W_T1_Q3);
        R6 = vx128(W_T2_P3, W_T2_Q3); W_T2_EQ3_0 = vxn128(R6, R2); W_T2_EQ3_1 = vxn128(R6, R5); R2 = vd128(W_T2_P3, W_T2_Q3); R5 = vd128(vn128(W_T2_P3), W_T2_Q3);
    }

    /* EQ4_0, EQ4_1, and X5 */
    R7 = vx128(W_T0_P4, W_T0_Q4); W_T0_EQ4_0 = vx128(R7, R0); W_T0_EQ4_1 = vx128(R7, R3); W_T0_X5 = vx128(W_T0_P5, W_T0_Q5);
    R7 = vx128(W_T1_P4, W_T1_Q4); W_T1_EQ4_0 = vx128(R7, R1); W_T1_EQ4_1 = vx128(R7, R4); W_T1_X5 = vx128(W_T1_P5, W_T1_Q5);
    R7 = vx128(W_T2_P4, W_T2_Q4); W_T2_EQ4_0 = vx128(R7, R2); W_T2_EQ4_1 = vx128(R7, R5); W_T2_X5 = vx128(W_T2_P5, W_T2_Q5);

    /* 10. 8-block epilogue dispatch (blk = 0..7) */
#define S1_DO_BLK(B, TSC) do { \
    if (!S1_TE##B) { \
        S1_OUT_##B.v = s1_epil_u128_1blk(S1_A0L##B, S1_E0L##B, TSC, W_T0_P4, W_T0_Q4, W_T0_X5, W_T0_Q01_0, W_T0_Q01_1, W_T0_EQ2, W_T0_EQ3_0, W_T0_EQ3_1, W_T0_EQ4_0, W_T0_EQ4_1); \
    } else if (S1_TC##B) { \
        S1_OUT_##B.v = s1_epil_u128_1blk(S1_A0L##B, S1_E0L##B, TSC, W_T2_P4, W_T2_Q4, W_T2_X5, W_T2_Q01_0, W_T2_Q01_1, W_T2_EQ2, W_T2_EQ3_0, W_T2_EQ3_1, W_T2_EQ4_0, W_T2_EQ4_1); \
    } else { \
        S1_OUT_##B.v = s1_epil_u128_1blk(S1_A0L##B, S1_E0L##B, TSC, W_T1_P4, W_T1_Q4, W_T1_X5, W_T1_Q01_0, W_T1_Q01_1, W_T1_EQ2, W_T1_EQ3_0, W_T1_EQ3_1, W_T1_EQ4_0, W_T1_EQ4_1); \
    } \
} while (0)
    S1_DO_BLK(0, S1_TSC0);
    S1_DO_BLK(1, S1_TSC1);
    S1_DO_BLK(2, S1_TSC2);
    S1_DO_BLK(3, S1_TSC3);
    S1_DO_BLK(4, S1_TSC0);
    S1_DO_BLK(5, S1_TSC1);
    S1_DO_BLK(6, S1_TSC2);
    S1_DO_BLK(7, S1_TSC3);
#undef S1_DO_BLK
}

/* s15_filter_256_leanbase.inc -- Auto-generated freestanding Stage-1.5 S3b filter */
/* Target: 190324_lean_base sgn=6 (b=31, g10, bb6, c0=0, c1=0, c2=1, g=4, msk=0x70f) */
/* Guesses (d=0..4 -> bm bit d): g0=c27 g1=u27 g2=u29 g3=c10 g4=c24 */
/* Exact ops: xor256=1418 and256=403 or256=223 total_b2=2044 dedup_not256=391 peak_vregs=322 (V0..V321) */
/* Inputs:  S15_Y0..S15_Y24 (u256_t, Y[6..30]) */
/* Outputs: S15_M0..S15_M31 (u256_t, 1=branch survives), S15_ANY (u256_t, OR of M0..M31) */
/* Note: Caller may mask S15_ANY.v = va(S15_ANY.v, BP_VAL.v) on partial batches. */
#define S15_PEAK_VREGS 322
#define X(d,a,b) d=vx(a,b)
#define A(d,a,b) d=va(a,b)
#define Al(d,a,b) d=va(vn(a),b)
#define Ar(d,a,b) d=va(a,vn(b))
#define An(d,a,b) d=va(vn(a),vn(b))
#define O(d,a,b) d=vo(a,b)
#define Ol(d,a,b) d=vo(vn(a),b)
#define Or(d,a,b) d=vo(a,vn(b))
#define On(d,a,b) d=vo(vn(a),vn(b))
NOINLINE void s15_filter_256(void) {
u256_v R0;
X(V0,S15_Y16.v,S15_Y17.v);X(V1,S15_Y23.v,S15_Y17.v);X(V2,S15_Y15.v,S15_Y14.v);X(V3,S15_Y6.v,S15_Y20.v);X(V4,S15_Y15.v,V3);X(V5,S15_Y4.v,S15_Y3.v);X(V6,S15_Y2.v,S15_Y3.v);X(V7,S15_Y1.v,S15_Y2.v);
X(V8,S15_Y15.v,S15_Y16.v);X(V9,S15_Y3.v,V8);X(V3,V3,V9);X(V9,S15_Y2.v,V8);X(V10,S15_Y20.v,V9);X(V11,S15_Y6.v,V10);X(V12,S15_Y5.v,V10);X(V10,S15_Y23.v,V10);
X(V13,S15_Y18.v,V10);X(V14,S15_Y11.v,S15_Y12.v);X(V1,V14,V1);X(V1,V1,V4);X(V4,S15_Y24.v,V14);X(V9,V9,V4);X(V14,S15_Y18.v,V1);X(V14,S15_Y1.v,V14);
X(V15,S15_Y4.v,V14);X(V16,S15_Y5.v,V15);X(V17,S15_Y8.v,S15_Y9.v);X(V17,S15_Y6.v,V17);X(V18,V17,V12);X(V19,S15_Y4.v,V17);X(V12,V19,V12);X(V20,S15_Y0.v,V19);
X(V21,S15_Y5.v,S15_Y6.v);X(V22,S15_Y22.v,S15_Y11.v);X(V22,S15_Y24.v,V22);X(V23,S15_Y21.v,V22);X(V24,S15_Y23.v,V23);X(V25,S15_Y4.v,S15_Y1.v);X(V26,S15_Y19.v,S15_Y1.v);X(V27,V26,V1);
X(V27,S15_Y4.v,V27);X(V28,S15_Y24.v,V26);X(V28,V20,V28);X(V29,S15_Y5.v,V26);X(V30,V29,V10);X(V31,S15_Y4.v,V29);X(V32,V10,V31);X(V33,V13,V31);
X(V31,V1,V31);X(V34,S15_Y22.v,V29);X(V35,V10,V34);X(V36,V34,V13);X(V37,S15_Y22.v,V36);X(V38,S15_Y8.v,V34);X(V39,S15_Y18.v,V38);X(V40,S15_Y24.v,V29);
X(V20,V40,V20);X(V41,S15_Y17.v,V40);X(V42,S15_Y22.v,V41);X(V43,S15_Y15.v,V40);X(V44,S15_Y22.v,V43);X(V45,S15_Y14.v,V43);X(V46,S15_Y18.v,S15_Y0.v);X(V47,S15_Y8.v,V46);
X(V48,S15_Y22.v,V47);X(V49,V19,V46);X(V49,V40,V49);X(V50,S15_Y5.v,V49);X(V51,S15_Y21.v,S15_Y0.v);X(V52,V51,V42);X(V53,V51,V44);X(V54,V51,V45);
X(V55,S15_Y4.v,V54);X(V56,V51,V40);X(V57,S15_Y4.v,V56);X(V58,S15_Y18.v,V51);X(V44,V58,V44);X(V3,V58,V3);X(V19,V58,V19);X(V19,S15_Y14.v,V19);
X(V59,V58,V45);X(V60,V58,V40);X(V61,V58,V11);X(V62,V61,V18);X(V63,V58,V42);X(V64,S15_Y22.v,V58);X(V65,S15_Y4.v,V58);X(V40,V40,V65);
X(V45,V45,V65);X(V65,S15_Y24.v,V65);Ar(V66,S15_Y0.v,V65);X(V67,V66,V57);X(V68,V66,V52);X(V69,V66,V19);X(V70,V66,V44);A(V67,V67,V70);
X(V70,V67,V8);X(V71,V66,V39);X(V72,V66,V60);X(V73,S15_Y1.v,V66);A(V74,V73,V25);Ar(V73,V73,V25);X(V75,V73,V7);X(V76,V74,V7);
A(V77,S15_Y0.v,V65);X(V78,V77,V40);X(V79,V77,V38);X(V80,V77,V53);Al(V78,V78,V80);X(V80,V78,V8);X(V81,S15_Y1.v,V77);Ar(V82,V81,V25);
A(V81,V81,V25);X(V83,V81,V7);X(V81,V78,V81);X(V84,V81,V36);X(V85,V82,V7);X(V86,V77,V63);X(V87,V77,V56);X(V88,S15_Y23.v,V65);
A(V89,S15_Y0.v,V88);Ar(V88,S15_Y0.v,V88);X(V90,V88,V38);X(V91,S15_Y1.v,V88);A(V92,V91,V25);Ar(V91,V91,V25);X(V93,V91,V7);X(V94,V92,V7);
X(V95,S15_Y23.v,V88);X(V96,V95,V49);X(V97,V56,V95);X(V98,V95,V40);X(V99,V95,V63);X(V100,V95,V53);A(V98,V98,V100);X(V91,V98,V91);
X(V36,V91,V36);X(V100,V98,V8);X(V101,V95,V28);X(V102,V89,V39);X(V103,S15_Y23.v,V89);X(V104,V60,V103);X(V105,V103,V44);X(V106,V103,V52);
X(V107,V57,V103);Al(V105,V107,V105);X(V108,V105,V8);X(V109,V89,V105);X(V110,V103,V20);X(V111,S15_Y1.v,V89);Ar(V112,V111,V25);A(V111,V111,V25);
X(V113,V111,V7);X(V114,V112,V7);X(V115,V105,V112);X(V115,V115,V35);X(V116,S15_Y5.v,V58);X(V11,V116,V11);X(V9,V116,V9);X(V117,S15_Y23.v,V9);
X(V118,S15_Y4.v,V9);X(V119,S15_Y23.v,V118);X(V120,S15_Y14.v,V116);X(V120,V17,V120);X(V121,V77,V120);X(V122,V66,V120);X(V123,S15_Y22.v,S15_Y4.v);X(V116,V123,V116);
X(V41,V123,V41);X(V43,V123,V43);X(V26,V26,V123);X(V29,V29,V123);X(V124,V29,V10);X(V125,S15_Y18.v,V124);X(V126,S15_Y8.v,V29);X(V127,V89,V126);
X(V128,V66,V126);X(V129,S15_Y18.v,V126);X(V130,V88,V129);X(V131,V77,V129);X(V132,V17,V29);X(V17,V17,V26);X(V26,V1,V26);X(V133,S15_Y5.v,V26);
X(V134,V46,V17);X(V135,V58,V17);X(V17,V51,V17);X(V136,V89,V17);X(V137,S15_Y0.v,V132);X(V138,V58,V132);X(V139,V89,V138);X(V140,V110,V139);
X(V141,V51,V132);X(V132,V46,V132);X(V142,V51,V41);X(V143,V77,V142);X(V144,V95,V142);X(V145,S15_Y5.v,V123);X(V47,V145,V47);X(V146,S15_Y19.v,V145);
An(V147,S15_Y19.v,V146);X(V109,V147,V109);X(V148,S15_Y20.v,V147);Al(V115,V148,V115);X(V115,S15_Y20.v,V115);X(V149,V147,V67);X(V149,V74,V149);X(V147,V147,V149);
X(V35,V147,V35);An(V35,V148,V35);X(V35,S15_Y20.v,V35);Al(V147,S15_Y19.v,V146);X(V148,S15_Y20.v,V147);X(V150,S15_Y4.v,V146);X(V146,S15_Y21.v,V146);Al(V146,S15_Y19.v,V146);
X(V151,S15_Y20.v,V146);X(V152,V146,V12);An(V153,S15_Y19.v,V150);X(V154,S15_Y20.v,V153);X(V155,S15_Y21.v,V150);An(V155,S15_Y19.v,V155);X(V156,S15_Y20.v,V155);X(V157,V155,V18);
Al(V158,S15_Y19.v,V150);X(V159,S15_Y20.v,V158);X(V160,S15_Y22.v,V145);X(V161,V123,V14);X(V162,V58,V41);X(V163,V103,V162);X(V164,V66,V162);X(V165,V58,V43);
X(V166,V95,V165);A(V97,V97,V166);X(V166,V97,V8);X(V167,V97,V92);X(V168,V167,V124);Al(V168,V159,V168);X(V168,S15_Y20.v,V168);X(V167,V158,V167);
X(V169,V77,V165);Al(V87,V87,V169);X(V82,V82,V87);X(V124,V124,V82);An(V124,V159,V124);X(V124,S15_Y20.v,V124);X(V82,V158,V82);X(V159,V87,V8);
X(V169,V51,V43);X(V170,V66,V169);A(V72,V72,V170);X(V73,V72,V73);X(V170,V73,V125);X(V171,V72,V8);X(V172,V103,V169);Al(V104,V104,V172);
X(V172,V104,V8);X(V173,V89,V104);X(V111,V111,V173);X(V89,V89,V111);X(V89,V89,V125);X(V125,S15_Y18.v,S15_Y19.v);X(V150,V125,V150);A(V174,V125,V150);
X(V161,V174,V161);X(V174,S15_Y19.v,V174);X(V111,V174,V111);X(V73,V174,V73);X(V174,S15_Y20.v,V174);A(V170,V174,V170);Ar(V89,V174,V89);X(V89,S15_Y20.v,V89);
X(V170,S15_Y20.v,V170);Ar(V174,V125,V150);X(V15,V174,V15);X(V174,S15_Y19.v,V174);X(V150,S15_Y21.v,V150);Ar(V175,V125,V150);X(V150,S15_Y4.v,V150);A(V176,V125,V150);
X(V150,S15_Y21.v,V150);Ar(V177,V125,V150);A(V125,V125,V150);X(V16,V125,V16);X(V125,S15_Y19.v,V125);X(V150,S15_Y20.v,V125);X(V178,S15_Y19.v,V177);X(V81,V178,V81);
X(V91,V178,V91);X(V178,S15_Y20.v,V178);A(V84,V178,V84);Ar(V36,V178,V36);X(V36,S15_Y20.v,V36);X(V84,S15_Y20.v,V84);X(V177,V177,V145);X(V177,V14,V177);
X(V178,S15_Y19.v,V176);X(V179,S15_Y20.v,V178);X(V180,V11,V178);X(V178,V12,V178);X(V181,S15_Y19.v,V175);X(V182,S15_Y20.v,V181);X(V183,V18,V181);X(V184,S15_Y20.v,V174);
X(V185,S15_Y22.v,S15_Y19.v);X(V185,S15_Y16.v,V185);X(V4,V4,V185);X(V51,V51,V4);X(V58,V58,V4);X(V185,S15_Y23.v,V58);X(V186,V46,V4);X(V4,S15_Y0.v,V4);
X(V187,S15_Y21.v,S15_Y18.v);X(V187,V38,V187);An(V188,S15_Y21.v,S15_Y22.v);Al(V189,S15_Y23.v,V188);X(V190,V189,V22);X(V191,V189,V65);Ar(V192,S15_Y0.v,V191);A(V191,S15_Y0.v,V191);
X(V137,V191,V137);X(V193,V191,V134);X(V194,S15_Y1.v,V191);A(V195,V194,V25);Ar(V194,V194,V25);X(V196,V194,V7);X(V197,V191,V194);X(V198,V191,V195);
X(V199,V195,V7);X(V200,V191,V187);X(V201,S15_Y4.v,V200);X(V202,S15_Y18.v,V200);X(V203,S15_Y4.v,V202);X(V204,V189,V191);X(V205,V204,V28);X(V206,V204,V60);
X(V207,S15_Y4.v,V206);X(V208,S15_Y18.v,V207);X(V209,S15_Y18.v,V206);X(V210,V204,V49);X(V211,V46,V204);X(V212,V43,V211);Ar(V209,V209,V212);X(V212,S15_Y18.v,V212);
Al(V206,V206,V212);X(V212,S15_Y4.v,V212);X(V211,V41,V211);X(V213,S15_Y18.v,V211);X(V214,S15_Y4.v,V213);X(V215,S15_Y18.v,V214);X(V216,S15_Y18.v,V212);Al(V208,V208,V216);
Ar(V212,V207,V212);X(V194,V212,V194);X(V216,V212,V8);X(V217,V208,V198);X(V198,V209,V198);X(V218,V206,V8);X(V219,V206,V197);X(V220,V209,V8);
X(V221,V208,V8);X(V222,S15_Y1.v,V192);Ar(V223,V222,V25);A(V222,V222,V25);X(V224,V222,V7);X(V225,V192,V222);X(V226,V192,V223);X(V227,V61,V226);
X(V228,V223,V7);X(V229,V192,V134);X(V230,V192,V132);X(V231,V189,V192);X(V46,V46,V231);X(V41,V41,V46);X(V46,V43,V46);X(V232,S15_Y18.v,V46);
X(V233,S15_Y4.v,V232);X(V234,S15_Y18.v,V233);X(V235,S15_Y18.v,V41);X(V236,S15_Y4.v,V41);X(V237,S15_Y18.v,V236);X(V238,V231,V28);X(V239,V231,V20);X(V240,V231,V56);
A(V46,V240,V46);X(V223,V223,V46);X(V241,V46,V8);X(V242,S15_Y4.v,V240);An(V234,V242,V234);X(V242,S15_Y18.v,V242);A(V233,V242,V233);X(V222,V233,V222);
X(V240,S15_Y18.v,V240);An(V232,V240,V232);X(V242,V232,V8);X(V243,V232,V225);X(V244,V234,V226);X(V245,V234,V8);X(V246,V233,V8);X(V247,V192,V187);
X(V248,S15_Y18.v,V247);X(V249,S15_Y4.v,V247);X(V250,S15_Y18.v,V249);X(V251,V189,V9);X(V252,V189,V4);X(V253,V189,V186);X(V254,V189,V118);Ar(V255,S15_Y23.v,V188);
X(V22,V255,V22);X(V186,V255,V186);X(V4,V255,V4);X(V188,S15_Y21.v,V188);X(V14,V188,V14);X(V123,V123,V14);X(V123,V175,V123);X(V14,V176,V14);
X(V14,V145,V14);X(V34,V188,V34);X(V29,V29,V188);X(V1,V1,V29);X(V145,V188,V26);X(V175,V10,V29);X(V176,V223,V175);Al(V176,V156,V176);
X(V176,S15_Y20.v,V176);X(V29,V13,V29);X(V13,V13,V34);X(V10,V10,V34);X(V34,V222,V13);Al(V34,V34,V179);X(V34,S15_Y20.v,V34);X(V188,V194,V13);
A(V188,V188,V179);X(V188,S15_Y20.v,V188);X(V194,V192,V10);X(V194,V194,V244);An(V194,V151,V194);X(V194,S15_Y20.v,V194);X(V222,V191,V29);X(V222,V222,V219);
Ar(V222,V182,V222);X(V222,S15_Y20.v,V222);X(V223,V192,V29);X(V223,V223,V243);A(V223,V182,V223);X(V223,S15_Y20.v,V223);X(V256,V191,V175);X(V256,V256,V198);
An(V256,V156,V256);X(V256,S15_Y20.v,V256);X(V257,V191,V10);X(V257,V257,V217);Al(V257,V151,V257);X(V257,S15_Y20.v,V257);X(V258,V255,V9);X(V259,V255,V118);
X(V260,V255,V65);A(V261,S15_Y0.v,V260);Ar(V260,S15_Y0.v,V260);X(V262,V260,V29);X(V29,V261,V29);X(V263,V260,V13);X(V13,V261,V13);X(V264,S15_Y1.v,V260);
Al(V265,V25,V264);A(V264,V25,V264);X(V266,V264,V7);X(V264,V260,V264);X(V267,V260,V265);X(V268,V61,V267);X(V269,V265,V7);X(V270,V260,V261);
X(V271,V260,V132);X(V132,V261,V132);X(V272,V255,V260);X(V273,V272,V60);X(V274,S15_Y18.v,V273);X(V275,S15_Y4.v,V274);X(V276,S15_Y18.v,V275);X(V277,V272,V20);
X(V278,S15_Y5.v,V277);X(V279,S15_Y0.v,V272);X(V43,V43,V279);X(V42,V42,V279);A(V273,V273,V43);X(V279,V273,V8);X(V280,V273,V264);X(V262,V262,V280);
A(V262,V182,V262);X(V262,S15_Y20.v,V262);X(V281,S15_Y18.v,V42);X(V282,S15_Y18.v,V43);An(V274,V274,V282);X(V265,V265,V274);X(V265,V265,V175);Al(V265,V156,V265);
X(V265,S15_Y20.v,V265);X(V175,V261,V175);X(V282,V270,V43);X(V43,S15_Y4.v,V43);An(V276,V276,V43);X(V264,V276,V264);X(V263,V263,V264);Ar(V263,V179,V263);
X(V263,S15_Y20.v,V263);X(V43,S15_Y18.v,V43);A(V43,V275,V43);X(V283,V43,V8);X(V284,V43,V267);X(V285,V276,V8);X(V286,S15_Y18.v,V282);X(V287,S15_Y4.v,V282);
X(V288,S15_Y18.v,V287);X(V289,S15_Y4.v,V42);X(V270,V270,V289);X(V290,S15_Y4.v,V270);X(V291,S15_Y18.v,V290);X(V292,S15_Y18.v,V270);X(V293,S15_Y18.v,V289);X(V294,V274,V8);
X(V295,V261,V10);X(V10,V260,V10);X(V10,V10,V284);An(V10,V151,V10);X(V10,S15_Y20.v,V10);X(V296,S15_Y1.v,V261);A(V297,V296,V25);Ar(V296,V296,V25);
X(V298,V296,V7);X(V296,V261,V296);X(V299,V261,V297);X(V300,V297,V7);X(V301,V261,V187);X(V187,V260,V187);X(V302,S15_Y18.v,V187);X(V303,S15_Y4.v,V302);
X(V304,S15_Y18.v,V303);X(V305,V260,V134);X(V134,V261,V134);X(V306,V255,V261);X(V307,V306,V56);Al(V286,V307,V286);X(V308,V286,V8);X(V309,V286,V299);
X(V175,V175,V309);An(V156,V156,V175);X(V156,S15_Y20.v,V156);X(V175,S15_Y18.v,V307);Ar(V175,V175,V282);X(V282,S15_Y4.v,V307);Ar(V288,V282,V288);X(V299,V288,V299);
X(V295,V295,V299);Al(V151,V151,V295);X(V151,S15_Y20.v,V151);X(V282,S15_Y18.v,V282);Al(V282,V282,V287);X(V287,V282,V8);X(V295,V282,V296);X(V13,V13,V295);
A(V13,V13,V179);X(V13,S15_Y20.v,V13);X(V179,V175,V296);X(V29,V29,V179);Ar(V29,V182,V29);X(V29,S15_Y20.v,V29);X(V182,V288,V8);X(V296,V175,V8);
X(V307,V306,V28);X(V310,V306,V20);X(V311,S15_Y18.v,V301);X(V312,S15_Y4.v,V311);X(V313,S15_Y18.v,V312);X(V314,S15_Y7.v,S15_Y21.v);X(V314,V314,S15_Y24.v);Al(V315,S15_Y7.v,V314);
X(V316,S15_Y8.v,V315);An(V79,V316,V79);Al(V128,V316,V128);Al(V71,V316,V71);An(V131,V316,V131);X(V316,V77,V79);X(V316,V316,V18);X(V316,V316,V82);
X(V317,V66,V128);X(V317,V317,V12);X(V317,V317,V149);X(V318,V66,V71);X(V318,V318,V18);X(V318,V318,V73);X(V319,V315,V48);X(V315,V315,V47);
Al(V320,S15_Y5.v,V315);An(V315,S15_Y5.v,V315);X(V321,S15_Y6.v,V315);Al(V318,V321,V318);X(V315,V66,V315);X(V71,V71,V315);X(V122,V122,V71);X(V50,V50,V71);
A(V50,V50,V23);X(V72,V72,V50);X(V50,V50,V51);Ar(V50,V171,V50);X(V71,V17,V71);Ar(V71,V122,V71);X(V71,V66,V71);X(V71,V71,V59);
X(V122,V50,V315);X(V122,V122,V72);X(V122,V122,V161);X(V72,V9,V72);A(V72,V75,V72);X(V72,V72,V6);X(V50,V50,V0);Ar(V50,V50,V68);
X(V50,S15_Y17.v,V50);X(V68,V61,V315);X(V68,V68,V73);X(V72,V72,V68);On(V72,V122,V72);Ar(V68,V5,V68);X(V68,S15_Y3.v,V68);Or(V68,V72,V68);
X(V72,V77,V320);X(V73,V79,V72);X(V75,V121,V73);X(V79,S15_Y6.v,V320);An(V79,V79,V316);X(V121,V28,V73);Al(V121,V121,V23);X(V87,V87,V121);
X(V121,V121,V58);Ar(V121,V159,V121);X(V122,V158,V121);X(V122,V122,V26);X(V122,V122,V72);X(V122,V122,V87);X(V121,V121,V0);Ar(V86,V121,V86);
X(V86,S15_Y17.v,V86);X(V87,V9,V87);Ar(V85,V85,V87);X(V85,V85,V6);X(V72,V61,V72);X(V72,V72,V82);X(V82,V85,V72);On(V82,V122,V82);
Ar(V72,V5,V72);X(V72,S15_Y3.v,V72);Or(V72,V82,V72);X(V73,V135,V73);An(V73,V75,V73);X(V73,V77,V73);X(V73,V73,V54);A(V75,V160,V319);
X(V82,V75,V131);Ar(V85,V160,V319);X(V87,V85,V21);A(V87,V87,V317);X(V85,V66,V85);X(V121,V128,V85);X(V85,V85,V149);X(V69,V69,V121);
X(V122,V11,V85);Al(V128,V5,V122);X(V128,S15_Y3.v,V128);X(V131,V138,V121);An(V69,V69,V131);X(V66,V66,V69);X(V66,V66,V55);X(V69,V20,V121);
Al(V69,V69,V23);X(V67,V67,V69);X(V67,V67,V118);A(V67,V76,V67);X(V67,V67,V6);X(V67,V67,V122);X(V74,V69,V74);X(V69,V69,V58);
Ar(V69,V70,V69);X(V70,V74,V69);X(V70,V70,V85);X(V70,V70,V133);Ol(V67,V70,V67);O(V67,V67,V128);X(V69,V69,V0);A(V69,V69,V164);
X(V69,S15_Y17.v,V69);X(V70,V19,V82);X(V74,V75,V21);X(V75,V77,V75);X(V76,V75,V81);X(V81,V11,V76);X(V76,V12,V76);X(V76,V76,V82);
Ar(V74,V74,V76);X(V76,V77,V82);X(V49,V49,V76);A(V49,V49,V23);X(V78,V78,V49);X(V49,V49,V51);Ar(V49,V80,V49);X(V75,V49,V75);
X(V75,V75,V177);X(V75,V75,V78);X(V49,V49,V0);A(V49,V49,V143);X(V49,S15_Y17.v,V49);X(V78,V118,V78);Ar(V78,V83,V78);X(V78,V78,V6);
X(V78,V78,V81);Ol(V75,V75,V78);X(V76,V141,V76);Ar(V70,V70,V76);X(V70,V77,V70);X(V70,V70,V45);Al(V76,V5,V81);X(V76,S15_Y3.v,V76);
O(V75,V75,V76);X(V76,S15_Y23.v,V314);An(V76,S15_Y7.v,V76);X(V77,S15_Y8.v,V76);Al(V78,V77,V90);An(V80,V77,V127);An(V81,V77,V102);Al(V77,V77,V130);
X(V82,V81,V18);X(V82,V82,V111);X(V83,V76,V48);X(V76,V76,V47);Al(V85,S15_Y5.v,V76);X(V78,V85,V78);X(V90,V101,V78);An(V76,S15_Y5.v,V76);
X(V81,V76,V81);X(V101,V136,V81);X(V81,V120,V81);A(V81,V81,V101);X(V81,V81,V103);X(V81,V81,V59);X(V101,V140,V101);Ar(V101,V101,V24);
X(V102,V104,V101);X(V102,V102,V117);A(V102,V113,V102);X(V102,V102,V6);X(V103,V76,V101);X(V101,S15_Y23.v,V101);X(V101,V101,V51);A(V101,V172,V101);
X(V103,V103,V101);X(V103,V103,V173);X(V103,V103,V161);X(V101,V101,V0);Ar(V101,V101,V106);X(V101,S15_Y17.v,V101);X(V104,S15_Y6.v,V76);Al(V82,V104,V82);
X(V76,V76,V61);X(V76,V76,V111);X(V102,V102,V76);On(V102,V103,V102);Ar(V76,V5,V76);X(V76,S15_Y3.v,V76);Or(V76,V102,V76);X(V102,V140,V90);
An(V90,V90,V24);X(V92,V90,V92);X(V97,V97,V90);X(V97,V97,V117);Ar(V94,V94,V97);X(V94,V94,V6);X(V90,V90,V185);A(V90,V166,V90);
X(V92,V92,V90);X(V26,V92,V26);X(V90,V90,V0);Ar(V90,V90,V99);X(V90,S15_Y17.v,V90);X(V92,V18,V78);X(V78,V120,V78);Al(V78,V78,V102);
X(V78,V78,V54);X(V78,V78,V95);X(V97,V88,V85);X(V97,V97,V167);X(V26,V26,V97);X(V92,V92,V97);X(V97,V61,V97);X(V94,V94,V97);
On(V26,V26,V94);Ar(V94,V5,V97);X(V94,S15_Y3.v,V94);Or(V26,V26,V94);X(V85,S15_Y6.v,V85);An(V85,V85,V92);A(V92,V160,V83);X(V77,V92,V77);
X(V94,V96,V77);X(V96,V140,V94);Ar(V94,V94,V24);X(V97,V98,V94);X(V94,S15_Y23.v,V94);X(V94,V94,V51);A(V94,V100,V94);X(V88,V88,V92);
X(V91,V88,V91);X(V88,V94,V88);X(V88,V88,V177);X(V88,V88,V97);X(V97,V119,V97);Ar(V93,V93,V97);X(V93,V93,V6);X(V92,V92,V21);
X(V94,V94,V0);A(V94,V94,V144);X(V94,S15_Y17.v,V94);Ar(V83,V160,V83);X(V97,V83,V109);X(V98,V112,V97);X(V80,V83,V80);X(V99,V80,V139);
X(V100,V80,V110);An(V24,V100,V24);X(V100,V24,V185);A(V100,V108,V100);X(V102,V105,V24);X(V102,V102,V119);A(V102,V114,V102);X(V102,V102,V6);
X(V24,V24,V100);X(V24,V24,V97);X(V24,V24,V133);X(V97,V100,V0);A(V97,V97,V163);X(V97,S15_Y17.v,V97);X(V83,V83,V21);X(V100,V12,V80);
X(V100,V100,V98);A(V83,V83,V100);X(V80,V19,V80);Al(V80,V80,V99);X(V80,V80,V2);X(V80,V80,V107);X(V98,V11,V98);X(V99,V102,V98);
Ol(V24,V24,V99);Al(V98,V5,V98);X(V98,S15_Y3.v,V98);O(V24,V24,V98);X(V98,V12,V91);X(V98,V98,V77);Ar(V92,V92,V98);X(V91,V11,V91);
X(V93,V93,V91);Ol(V88,V88,V93);Al(V91,V5,V91);X(V91,S15_Y3.v,V91);O(V88,V88,V91);X(V77,V19,V77);A(V77,V77,V96);X(V77,V77,V95);
X(V77,V77,V45);X(V91,S15_Y6.v,V314);X(V74,V74,V91);Or(V74,V75,V74);Or(V70,V74,V70);O(V49,V70,V49);Or(R0,V49,V84);S15_M7.v=vn(R0);X(V49,V79,V91);
Or(V49,V72,V49);Or(V49,V49,V73);Or(V49,V49,V86);Or(R0,V49,V124);S15_M31.v=vn(R0);X(V49,V87,V91);Or(V49,V67,V49);O(V49,V49,V66);Or(V49,V49,V69);
Or(R0,V49,V35);S15_M23.v=vn(R0);X(V35,V318,V91);Or(V35,V68,V35);O(V35,V35,V71);O(V35,V35,V50);Or(R0,V35,V170);S15_M15.v=vn(R0);X(V35,V255,V91);X(V49,V189,V91);
X(V50,S15_Y6.v,V49);An(V50,S15_Y7.v,V50);X(V50,S15_Y8.v,V50);Al(V66,V50,V248);An(V67,V50,V202);An(V68,V50,V203);Al(V69,V50,V250);An(V70,V50,V200);
Al(V71,V50,V247);Al(V72,V50,V249);An(V73,V50,V201);X(V74,V67,V157);X(V74,V74,V198);X(V75,V68,V152);X(V75,V75,V217);X(V79,V69,V152);
X(V79,V79,V244);X(V84,V70,V183);X(V84,V84,V219);X(V86,V71,V183);X(V86,V86,V243);X(V87,V66,V46);X(V87,V87,V226);X(V87,V87,V157);
X(V93,V64,V50);X(V50,V116,V50);An(V95,S15_Y5.v,V50);X(V66,V95,V66);X(V67,V95,V67);X(V96,V205,V67);A(V96,V96,V190);X(V98,V195,V96);
X(V99,V209,V96);X(V99,V99,V251);Ar(V99,V199,V99);X(V99,V99,V6);X(V96,V96,V253);A(V96,V220,V96);X(V98,V98,V96);X(V98,V98,V145);
X(V96,V96,V0);Ar(V96,V96,V215);X(V96,S15_Y17.v,V96);X(V100,V193,V67);X(V67,V120,V67);Al(V67,V67,V100);X(V67,V67,V204);X(V67,V67,V54);
Al(V50,S15_Y5.v,V50);X(V70,V50,V70);X(V71,V50,V71);X(V100,S15_Y18.v,V71);X(V71,V120,V71);X(V102,V229,V100);A(V71,V71,V102);X(V71,V71,V2);
X(V71,V71,V240);X(V100,V238,V100);Al(V100,V100,V190);X(V100,V100,V252);A(V102,V242,V100);X(V100,V232,V100);X(V100,V252,V100);X(V103,V66,V229);
X(V104,V66,V238);Al(V104,V104,V190);X(V66,V120,V66);Ar(V66,V66,V103);X(V66,V66,V231);X(V66,V66,V54);X(V103,V192,V104);X(V105,V104,V253);
Ar(V105,V241,V105);X(V103,V103,V105);X(V103,V103,V145);X(V105,V105,V0);Ar(V105,V105,V236);X(V105,S15_Y17.v,V105);X(V104,V46,V104);X(V104,V104,V251);
A(V104,V228,V104);X(V104,V104,V6);X(V106,S15_Y5.v,V70);X(V70,V120,V70);X(V107,V137,V106);An(V70,V70,V107);X(V70,V70,V204);X(V70,V70,V59);
X(V106,V210,V106);A(V106,V106,V190);X(V107,V206,V106);X(V106,V106,V252);Ar(V106,V218,V106);X(V108,V106,V0);Ar(V108,V108,V214);X(V108,S15_Y17.v,V108);
X(V106,V191,V106);X(V109,V251,V107);Ar(V109,V196,V109);X(V109,V109,V3);X(V110,V251,V100);A(V110,V224,V110);X(V111,V50,V123);X(V106,V106,V111);
X(V106,V106,V107);X(V107,V50,V181);X(V112,V107,V243);X(V107,V107,V219);X(V109,V109,V107);O(V106,V106,V109);X(V107,V61,V107);A(V107,V5,V107);
X(V107,S15_Y3.v,V107);Or(V106,V106,V107);X(V107,V61,V112);X(V109,V110,V107);X(V109,V109,V6);An(V107,V5,V107);X(V107,S15_Y3.v,V107);X(V50,S15_Y6.v,V50);
Al(V84,V50,V84);An(V50,V50,V86);X(V50,V50,V49);X(V84,V84,V49);O(V84,V106,V84);Or(V70,V84,V70);O(V70,V70,V108);O(R0,V70,V222);S15_M14.v=vn(R0);
X(V70,S15_Y6.v,V95);An(V84,V70,V87);Al(V70,V70,V74);X(V70,V70,V49);X(V74,V84,V49);X(V84,V155,V95);X(V46,V46,V84);X(V84,V84,V198);
X(V86,V98,V84);X(V84,V61,V84);X(V87,V99,V84);Or(V86,V86,V87);An(V84,V5,V84);X(V84,S15_Y3.v,V84);Or(V84,V86,V84);O(V70,V84,V70);
O(V67,V70,V67);Or(V67,V67,V96);Or(R0,V67,V256);S15_M29.v=vn(R0);X(V67,V103,V46);X(V46,V227,V46);X(V70,V104,V46);O(V67,V67,V70);A(V46,V5,V46);
X(V46,S15_Y3.v,V46);Or(V46,V67,V46);O(V46,V46,V74);O(V46,V46,V66);Or(V46,V46,V105);O(R0,V46,V176);S15_M30.v=vn(R0);X(V46,V102,V0);Ar(V46,V46,V237);
X(V46,S15_Y17.v,V46);X(V66,V192,V102);X(V66,V66,V111);X(V66,V66,V100);Or(V66,V66,V109);Or(V66,V66,V107);O(V50,V66,V50);Or(V50,V50,V71);
O(V46,V50,V46);Or(R0,V46,V223);S15_M13.v=vn(R0);Ar(V46,V160,V93);X(V50,V46,V73);X(V66,V46,V72);A(V67,V160,V93);X(V69,V67,V69);X(V68,V67,V68);
X(V70,S15_Y18.v,V68);X(V68,V19,V68);X(V71,V70,V210);Al(V71,V71,V190);X(V72,V208,V71);X(V71,V71,V253);Ar(V71,V221,V71);X(V70,V137,V70);
Ar(V68,V68,V70);X(V68,V68,V204);X(V68,V68,V55);X(V70,V50,V137);X(V73,V50,V210);Al(V73,V73,V190);X(V74,V73,V252);A(V74,V216,V74);
X(V84,V74,V0);A(V84,V84,V213);X(V84,S15_Y17.v,V84);X(V86,V191,V73);X(V74,V86,V74);X(V74,V74,V14);X(V73,V212,V73);X(V73,V73,V254);
Ar(V73,V196,V73);X(V73,V73,V6);X(V86,V191,V71);X(V71,V71,V0);A(V71,V71,V211);X(V71,S15_Y17.v,V71);X(V87,V46,V212);X(V74,V74,V87);
X(V87,V197,V87);X(V93,V180,V87);X(V73,V73,V93);O(V73,V74,V73);A(V74,V5,V93);X(V74,S15_Y3.v,V74);O(V73,V73,V74);X(V74,V67,V21);
A(V75,V74,V75);Ar(V74,V74,V79);X(V74,V74,V49);X(V75,V75,V49);X(V67,V146,V67);X(V79,V11,V67);X(V93,V244,V79);X(V79,V217,V79);
X(V67,V67,V1);X(V86,V86,V67);X(V86,V86,V72);X(V72,V254,V72);Ar(V72,V199,V72);X(V72,V72,V6);X(V72,V72,V79);Or(V72,V86,V72);
An(V79,V5,V79);X(V79,S15_Y3.v,V79);O(V72,V72,V79);O(V72,V72,V75);Or(V68,V72,V68);Or(V68,V68,V71);O(R0,V68,V257);S15_M22.v=vn(R0);X(V68,V69,V230);
X(V71,V178,V66);X(V72,S15_Y18.v,V66);X(V75,V230,V72);X(V72,V239,V72);A(V72,V72,V190);X(V79,V72,V252);Ar(V79,V246,V79);X(V86,V69,V239);
A(V86,V86,V190);X(V95,V86,V253);A(V95,V245,V95);X(V86,V234,V86);X(V69,V19,V69);Al(V68,V69,V68);X(V68,V68,V231);X(V68,V68,V55);
X(V66,V19,V66);An(V66,V66,V75);X(V66,V66,V231);X(V66,V66,V45);X(V69,V95,V0);A(V41,V69,V41);X(V41,S15_Y17.v,V41);X(V69,V192,V95);
X(V69,V69,V86);X(V67,V69,V67);X(V69,V254,V86);A(V69,V228,V69);X(V69,V69,V6);X(V69,V69,V93);O(V67,V67,V69);A(V69,V5,V93);
X(V69,S15_Y3.v,V69);O(V67,V67,V69);O(V67,V67,V74);Or(V67,V67,V68);Or(V41,V67,V41);Or(R0,V41,V194);S15_M21.v=vn(R0);X(V41,V192,V72);X(V41,V41,V79);
X(V41,V41,V14);X(V67,V233,V72);X(V67,V67,V254);A(V67,V224,V67);X(V67,V67,V6);X(V68,V46,V233);X(V41,V41,V68);X(V68,V225,V68);
X(V69,V71,V68);X(V68,V180,V68);X(V67,V67,V68);Or(V41,V41,V67);An(V67,V5,V68);X(V67,S15_Y3.v,V67);O(V41,V41,V67);X(V46,V46,V21);
Ar(V67,V46,V69);X(V67,V67,V49);O(V41,V41,V67);O(V41,V41,V66);X(V66,V79,V0);A(V66,V66,V235);X(V66,S15_Y17.v,V66);O(V41,V41,V66);
O(R0,V41,V34);S15_M6.v=vn(R0);X(V34,V19,V50);A(V34,V34,V70);X(V34,V34,V2);X(V34,V34,V207);X(V41,V178,V50);X(V41,V41,V87);A(V41,V46,V41);
X(V41,V41,V49);O(V41,V73,V41);O(V34,V41,V34);O(V34,V34,V84);Or(R0,V34,V188);S15_M5.v=vn(R0);X(V34,S15_Y23.v,V91);X(V41,V82,V34);O(V41,V76,V41);
Or(V41,V41,V81);O(V41,V41,V101);Or(R0,V41,V89);S15_M11.v=vn(R0);X(V41,V85,V34);O(V26,V26,V41);O(V26,V26,V78);Or(V26,V26,V90);Or(R0,V26,V168);S15_M27.v=vn(R0);
X(V26,V83,V34);O(V24,V24,V26);Or(V24,V24,V80);Or(V24,V24,V97);Or(R0,V24,V115);S15_M19.v=vn(R0);X(V24,V92,V34);O(V24,V88,V24);O(V24,V24,V77);
O(V24,V24,V94);Or(R0,V24,V36);S15_M3.v=vn(R0);X(V24,S15_Y6.v,V35);Al(V24,S15_Y7.v,V24);X(V24,S15_Y8.v,V24);An(V26,V311,V24);Al(V34,V24,V302);Al(V36,V24,V303);
An(V41,V312,V24);Al(V46,V24,V187);An(V49,V301,V24);An(V50,V313,V24);Al(V66,V24,V304);X(V67,V116,V24);X(V24,V64,V24);A(V64,V160,V24);
X(V68,V64,V146);X(V1,V68,V1);X(V68,V11,V68);Ar(V24,V160,V24);X(V69,V24,V180);X(V14,V24,V14);X(V70,V295,V69);X(V69,V264,V69);
A(V71,V5,V69);X(V71,S15_Y3.v,V71);X(V72,V24,V21);An(V73,V5,V70);X(V73,S15_Y3.v,V73);X(V74,V24,V66);X(V24,V24,V50);X(V50,V50,V178);
X(V50,V50,V295);X(V66,V66,V178);X(V66,V66,V264);A(V66,V72,V66);Al(V50,V50,V72);X(V50,V50,V35);X(V66,V66,V35);X(V72,S15_Y18.v,V74);
X(V74,V19,V74);X(V75,V277,V72);An(V75,V22,V75);X(V76,V75,V276);X(V75,V75,V4);Al(V75,V75,V285);X(V72,V72,V271);Ar(V72,V74,V72);
X(V72,V72,V272);X(V72,V72,V45);X(V74,V260,V75);X(V74,V74,V14);X(V74,V74,V76);X(V76,V259,V76);Ar(V76,V266,V76);X(V76,V76,V6);
X(V69,V76,V69);O(V69,V74,V69);O(V69,V69,V71);Or(V66,V69,V66);Or(V66,V66,V72);X(V69,V75,V0);A(V69,V289,V69);X(V69,S15_Y17.v,V69);
O(V66,V66,V69);Or(R0,V66,V263);S15_M1.v=vn(R0);X(V66,V299,V68);X(V68,V284,V68);An(V69,V5,V68);X(V69,S15_Y3.v,V69);X(V71,V64,V36);X(V72,V71,V277);
An(V72,V22,V72);X(V43,V43,V72);X(V72,V72,V186);A(V72,V283,V72);X(V74,V71,V271);X(V71,V19,V71);A(V71,V71,V74);X(V2,V71,V2);
X(V2,V2,V275);X(V36,V36,V152);X(V36,V36,V284);X(V71,V41,V152);X(V71,V71,V299);X(V41,V64,V41);X(V64,V64,V21);A(V36,V64,V36);
Ar(V64,V64,V71);X(V64,V64,V35);X(V36,V36,V35);X(V71,V19,V41);X(V74,V41,V132);An(V71,V71,V74);X(V71,V71,V306);X(V71,V71,V55);
X(V41,V41,V310);Ar(V41,V41,V22);X(V74,V288,V41);X(V41,V41,V186);Ar(V41,V182,V41);X(V75,V41,V0);A(V75,V75,V292);X(V75,S15_Y17.v,V75);
X(V41,V261,V41);X(V41,V41,V74);X(V41,V41,V1);X(V74,V259,V74);A(V74,V300,V74);X(V74,V74,V6);X(V74,V74,V66);O(V41,V41,V74);
A(V66,V5,V66);X(V66,S15_Y3.v,V66);O(V41,V41,V66);Or(V41,V41,V64);O(V41,V41,V71);Or(V41,V41,V75);Or(R0,V41,V151);S15_M17.v=vn(R0);X(V41,V260,V72);
X(V41,V41,V43);X(V1,V41,V1);X(V41,V259,V43);Ar(V41,V269,V41);X(V41,V41,V6);X(V41,V41,V68);Or(V1,V1,V41);O(V1,V1,V69);
Or(V1,V1,V36);O(V1,V1,V2);X(V2,V72,V0);A(V2,V2,V293);X(V2,S15_Y17.v,V2);Or(V1,V1,V2);O(R0,V1,V10);S15_M18.v=vn(R0);X(V1,V34,V274);
X(V1,V1,V267);X(V1,V1,V157);X(V2,V26,V157);X(V2,V2,V309);Al(V10,S15_Y5.v,V67);X(V36,V10,V123);X(V41,V10,V181);X(V41,V61,V41);
An(V43,S15_Y5.v,V67);X(V26,V43,V26);X(V34,V43,V34);X(V64,V43,V155);X(V66,V64,V309);X(V64,V274,V64);X(V67,V268,V64);X(V43,S15_Y6.v,V43);
An(V2,V43,V2);Al(V1,V43,V1);X(V1,V1,V35);X(V2,V2,V35);X(V43,V61,V66);A(V68,V5,V43);X(V68,S15_Y3.v,V68);X(V69,V34,V305);
X(V71,V34,V278);Al(V71,V22,V71);X(V72,V274,V71);X(V72,V72,V258);Ar(V72,V269,V72);X(V72,V72,V6);X(V72,V72,V67);An(V67,V5,V67);
X(V67,S15_Y3.v,V67);X(V34,V120,V34);An(V34,V34,V69);X(V34,V34,V272);X(V34,V34,V54);X(V69,V120,V26);X(V74,V26,V134);A(V69,V69,V74);
X(V69,V69,V306);X(V69,V69,V54);X(V26,V26,V307);An(V26,V26,V22);X(V74,V297,V26);X(V75,V286,V26);X(V75,V75,V258);A(V75,V300,V75);
X(V75,V75,V6);X(V43,V75,V43);X(V26,V26,V186);A(V26,V308,V26);X(V74,V74,V26);X(V74,V74,V145);X(V66,V74,V66);O(V43,V66,V43);
Or(V43,V43,V68);Or(V2,V43,V2);Or(V2,V2,V69);X(V26,V26,V0);Ar(V26,V26,V291);X(V26,S15_Y17.v,V26);Or(V2,V2,V26);O(R0,V2,V156);S15_M26.v=vn(R0);
X(V2,V71,V186);Ar(V2,V294,V2);X(V26,V260,V71);X(V26,V26,V2);X(V26,V26,V145);X(V26,V26,V64);Or(V26,V26,V72);Or(V26,V26,V67);
Or(V1,V26,V1);Or(V1,V1,V34);X(V2,V2,V0);Ar(V2,V2,V281);X(V2,S15_Y17.v,V2);Or(V1,V1,V2);Or(R0,V1,V265);S15_M25.v=vn(R0);X(V1,V179,V41);
X(V2,V280,V41);A(V26,V5,V2);X(V26,S15_Y3.v,V26);X(V34,V10,V49);X(V41,V49,V183);X(V41,V41,V179);X(V43,V46,V183);X(V43,V43,V280);
X(V46,V10,V46);X(V10,S15_Y6.v,V10);Al(V43,V10,V43);An(V10,V10,V41);X(V10,V10,V35);X(V35,V43,V35);X(V41,S15_Y18.v,V46);X(V43,V41,V278);
X(V41,V305,V41);Al(V43,V22,V43);X(V49,V273,V43);X(V43,V43,V4);A(V43,V279,V43);X(V64,V260,V43);X(V64,V64,V36);X(V64,V64,V49);
X(V43,V43,V0);Ar(V42,V43,V42);X(V42,S15_Y17.v,V42);X(V43,V258,V49);Al(V43,V43,V266);X(V43,V43,V6);X(V2,V43,V2);O(V2,V64,V2);
Or(V2,V2,V26);Or(V2,V2,V35);X(V26,V120,V46);Al(V26,V26,V41);X(V26,V26,V272);X(V26,V26,V59);O(V2,V2,V26);O(V2,V2,V42);
O(R0,V2,V262);S15_M10.v=vn(R0);X(V2,S15_Y18.v,V34);X(V26,V307,V2);X(V2,V134,V2);An(V26,V26,V22);X(V35,V175,V26);X(V41,V258,V35);A(V41,V298,V41);
X(V41,V41,V6);X(V41,V41,V1);X(V26,V26,V4);Ar(V26,V296,V26);X(V34,V120,V34);Ar(V2,V34,V2);X(V2,V2,V306);X(V2,V2,V59);
An(V1,V5,V1);X(V1,S15_Y3.v,V1);X(V34,V26,V0);Ar(V34,V34,V290);X(V34,S15_Y17.v,V34);X(V26,V261,V26);X(V26,V26,V35);X(V26,V26,V36);
Or(V26,V26,V41);Or(V1,V26,V1);Or(V1,V1,V10);O(V1,V1,V2);O(V1,V1,V34);Or(R0,V1,V29);S15_M9.v=vn(R0);X(V1,S15_Y18.v,V24);X(V2,V132,V1);
X(V1,V310,V1);Al(V1,V22,V1);X(V4,V1,V4);A(V4,V287,V4);X(V1,V282,V1);X(V10,V259,V1);A(V10,V298,V10);X(V10,V10,V6);
X(V10,V10,V70);X(V22,V261,V4);X(V14,V22,V14);X(V1,V14,V1);Or(V1,V1,V10);O(V1,V1,V73);Or(V1,V1,V50);X(V4,V4,V0);
A(V4,V4,V270);X(V4,S15_Y17.v,V4);X(V10,V19,V24);Al(V2,V10,V2);X(V2,V2,V306);X(V2,V2,V45);Or(V1,V1,V2);O(V1,V1,V4);
O(R0,V1,V13);S15_M2.v=vn(R0);An(V1,S15_Y22.v,S15_Y23.v);X(V2,V1,V65);A(V4,S15_Y0.v,V2);Ar(V2,S15_Y0.v,V2);X(V10,V2,V38);X(V13,V2,V129);X(V14,S15_Y1.v,V2);
A(V22,V14,V25);Ar(V14,V14,V25);X(V24,V14,V7);X(V26,V22,V7);X(V29,V2,V135);X(V34,V1,V2);X(V35,V34,V165);X(V36,V34,V142);
X(V41,V34,V63);X(V42,V34,V53);X(V43,V56,V34);Al(V35,V43,V35);X(V22,V35,V22);X(V43,V22,V32);Al(V43,V154,V43);X(V43,S15_Y20.v,V43);
X(V22,V18,V22);X(V46,V35,V8);X(V49,V34,V40);Al(V42,V49,V42);X(V14,V42,V14);X(V49,V14,V37);Al(V49,V49,V150);X(V49,S15_Y20.v,V49);
X(V14,V125,V14);X(V50,V11,V14);X(V14,V12,V14);X(V64,V42,V8);X(V66,V34,V28);X(V67,V29,V66);X(V68,V4,V17);X(V69,V4,V126);
X(V70,S15_Y1.v,V4);Ar(V71,V70,V25);A(V70,V70,V25);X(V72,V70,V7);X(V73,V71,V7);X(V74,V1,V4);X(V20,V74,V20);X(V75,V74,V57);
X(V76,V74,V162);X(V77,V74,V44);A(V75,V75,V77);X(V77,V75,V8);X(V78,V75,V71);X(V78,V78,V30);Al(V78,V148,V78);X(V78,S15_Y20.v,V78);
X(V79,V4,V75);X(V79,V147,V79);X(V71,V71,V79);X(V80,V60,V74);X(V81,V74,V52);X(V82,V74,V169);A(V80,V80,V82);X(V70,V80,V70);
X(V82,V70,V33);Ar(V82,V184,V82);X(V82,S15_Y20.v,V82);X(V70,V174,V70);X(V83,V80,V8);X(V84,V4,V39);X(V85,V1,V91);X(V86,S15_Y6.v,V85);
Al(V86,S15_Y7.v,V86);X(V87,S15_Y8.v,V86);An(V10,V87,V10);Al(V69,V87,V69);Al(V84,V87,V84);An(V13,V87,V13);X(V87,V2,V13);X(V14,V14,V87);
X(V88,V69,V12);X(V88,V88,V71);X(V89,V86,V47);X(V86,V86,V48);A(V90,V160,V86);X(V69,V90,V69);X(V20,V20,V69);X(V69,V19,V69);
Ar(V86,V160,V86);X(V13,V86,V13);X(V13,V13,V19);X(V92,V86,V141);X(V87,V92,V87);An(V13,V13,V87);X(V13,V13,V34);X(V13,V13,V45);
X(V87,V67,V87);X(V92,V86,V21);A(V14,V92,V14);X(V14,V14,V85);X(V86,V2,V86);X(V50,V50,V86);Ar(V92,V5,V50);X(V92,S15_Y3.v,V92);
X(V93,V90,V21);Ar(V88,V93,V88);X(V88,V88,V85);X(V93,V90,V11);X(V71,V93,V71);Ar(V93,V5,V71);X(V93,S15_Y3.v,V93);X(V94,V67,V20);
Ar(V69,V69,V94);X(V69,V69,V74);X(V69,V69,V55);Al(V94,S15_Y5.v,V89);X(V84,V94,V84);X(V68,V68,V84);X(V67,V67,V68);X(V4,V4,V94);
X(V70,V4,V70);X(V94,S15_Y6.v,V94);An(V89,S15_Y5.v,V89);X(V10,V89,V10);X(V66,V10,V66);X(V29,V10,V29);X(V2,V2,V89);X(V2,V153,V2);
X(V22,V22,V2);X(V62,V62,V22);X(V22,V10,V22);X(V89,S15_Y6.v,V89);Al(V22,V89,V22);X(V22,V22,V85);X(V10,V120,V10);Ar(V10,V10,V29);
X(V10,V10,V54);X(V10,V10,V34);Al(V29,V5,V62);X(V29,S15_Y3.v,V29);X(V34,V61,V70);Al(V34,V5,V34);X(V34,S15_Y3.v,V34);X(V89,V18,V84);
X(V89,V89,V70);An(V89,V94,V89);X(V85,V89,V85);X(V84,V120,V84);An(V68,V84,V68);X(V68,V68,V74);X(V68,V68,V59);X(V74,V1,V23);
Ar(V66,V66,V74);X(V35,V35,V66);X(V66,V1,V66);X(V66,V66,V58);Ar(V46,V46,V66);X(V2,V46,V2);X(V2,V2,V27);X(V2,V2,V35);
X(V46,V46,V0);A(V41,V46,V41);X(V41,S15_Y17.v,V41);Ar(V20,V20,V74);X(V46,V75,V20);X(V66,V90,V20);X(V20,V1,V20);X(V20,V20,V58);
Ar(V20,V77,V20);X(V66,V66,V20);X(V66,V66,V79);X(V66,V66,V31);X(V20,V20,V0);Ar(V20,V20,V76);X(V20,S15_Y17.v,V20);An(V67,V67,V74);
An(V74,V87,V74);X(V42,V42,V74);X(V75,V80,V67);X(V76,V1,V9);X(V35,V35,V76);A(V26,V26,V35);X(V26,V26,V6);X(V26,V26,V62);
Ol(V2,V2,V26);Or(V2,V2,V29);Or(V2,V2,V22);Or(V2,V2,V10);Or(V2,V2,V41);O(R0,V2,V43);S15_M28.v=vn(R0);X(V2,V75,V76);Ar(V2,V72,V2);
X(V2,V2,V3);X(V2,V2,V70);X(V3,V1,V51);X(V10,V67,V3);Ar(V10,V83,V10);X(V3,V74,V3);Ar(V3,V64,V3);X(V4,V10,V4);
X(V4,V4,V15);X(V4,V4,V75);Ol(V2,V4,V2);Or(V2,V2,V34);Or(V2,V2,V85);O(V2,V2,V68);X(V4,V10,V0);A(V4,V4,V81);
X(V4,S15_Y17.v,V4);O(V2,V2,V4);O(R0,V2,V82);S15_M12.v=vn(R0);X(V1,V1,V118);X(V2,V46,V1);Ar(V2,V73,V2);X(V2,V2,V6);X(V2,V2,V71);
On(V2,V66,V2);O(V2,V2,V93);Or(V2,V2,V88);O(V2,V2,V69);Or(V2,V2,V20);O(R0,V2,V78);S15_M20.v=vn(R0);X(V1,V42,V1);A(V1,V24,V1);
X(V1,V1,V6);X(V1,V1,V50);X(V2,V3,V42);X(V2,V2,V16);X(V2,V2,V86);On(V1,V2,V1);O(V1,V1,V92);Or(V1,V1,V14);
Or(V1,V1,V13);X(V2,V3,V0);Ar(V2,V2,V36);X(V2,S15_Y17.v,V2);O(V1,V1,V2);O(R0,V1,V49);S15_M4.v=vn(R0);A(V1,S15_Y22.v,S15_Y23.v);X(V2,V1,V314);
An(V2,S15_Y7.v,V2);X(V3,V2,V48);X(V4,V2,V47);X(V2,S15_Y8.v,V2);X(V10,V1,V23);X(V13,V1,V65);X(V14,V1,V91);X(V20,V1,V118);
X(V22,V1,V58);X(V9,V1,V9);Al(V23,S15_Y5.v,V4);An(V4,S15_Y5.v,V4);X(V24,S15_Y6.v,V4);Ar(V26,V160,V3);A(V3,V160,V3);X(V29,V3,V21);
X(V21,V26,V21);Ar(V34,S15_Y0.v,V13);X(V17,V34,V17);X(V35,V34,V39);An(V35,V35,V2);X(V35,V23,V35);X(V17,V17,V35);X(V36,V34,V138);
X(V39,V34,V126);An(V39,V39,V2);A(V13,S15_Y0.v,V13);X(V41,V13,V129);Al(V41,V2,V41);X(V41,V26,V41);X(V38,V13,V38);Al(V2,V2,V38);
X(V38,V13,V141);X(V38,V38,V41);X(V42,V13,V135);X(V26,V13,V26);X(V43,V13,V153);X(V46,V19,V41);Al(V46,V46,V38);X(V41,V12,V41);
X(V12,V39,V12);X(V39,V3,V39);X(V36,V36,V39);X(V19,V19,V39);A(V19,V19,V36);X(V39,V120,V42);X(V47,V120,V35);Al(V47,V47,V17);
X(V35,V18,V35);X(V18,V2,V18);X(V2,V4,V2);X(V48,V1,V13);X(V40,V48,V40);X(V49,V48,V53);A(V40,V40,V49);X(V49,V48,V142);
X(V50,V48,V165);X(V53,V48,V63);X(V56,V56,V48);A(V50,V56,V50);X(V46,V46,V48);X(V45,V46,V45);X(V28,V48,V28);X(V42,V42,V28);
X(V2,V28,V2);X(V28,V42,V36);A(V28,V28,V10);X(V36,V42,V38);Ar(V36,V10,V36);X(V17,V42,V17);Al(V17,V17,V10);X(V38,V2,V42);
A(V2,V10,V2);X(V10,V39,V38);A(V10,V10,V38);X(V10,V10,V54);X(V10,V10,V48);X(V13,S15_Y1.v,V13);Al(V38,V25,V13);A(V13,V25,V13);
X(V39,V13,V7);X(V13,V40,V13);X(V37,V13,V37);A(V37,V150,V37);X(V13,V125,V13);X(V13,V26,V13);X(V41,V41,V13);A(V21,V21,V41);
X(V21,V21,V14);X(V13,V11,V13);X(V37,S15_Y20.v,V37);X(V11,V3,V11);X(V3,V3,V28);X(V41,V50,V38);X(V32,V41,V32);An(V32,V154,V32);
X(V41,V41,V43);X(V18,V18,V41);Al(V18,V24,V18);X(V4,V4,V41);X(V18,V18,V14);X(V24,S15_Y20.v,V32);X(V32,V50,V2);X(V41,V9,V32);
X(V42,V38,V7);A(V41,V42,V41);X(V41,V41,V6);X(V38,V2,V38);X(V42,V36,V40);X(V36,V1,V36);X(V36,V36,V51);X(V40,V40,V8);
A(V36,V36,V40);X(V26,V36,V26);X(V26,V26,V42);X(V16,V26,V16);X(V26,V36,V0);Al(V26,V49,V26);X(V26,S15_Y17.v,V26);X(V36,V42,V20);
A(V36,V39,V36);X(V36,V36,V6);X(V36,V36,V13);On(V16,V16,V36);Ar(V13,V5,V13);X(V13,S15_Y3.v,V13);O(V13,V16,V13);O(V13,V13,V21);
O(V13,V13,V45);O(V13,V13,V26);O(R0,V13,V37);S15_M0.v=vn(R0);X(V13,V61,V4);X(V16,V41,V13);Al(V13,V5,V13);X(V13,S15_Y3.v,V13);X(V21,V1,V17);
X(V21,V21,V51);X(V1,V1,V34);X(V26,V1,V60);X(V36,V47,V1);X(V36,V36,V59);X(V37,V1,V44);X(V19,V19,V1);X(V19,V19,V55);
X(V39,V1,V162);X(V40,V1,V52);X(V41,V1,V169);Al(V26,V26,V41);X(V1,V1,V57);Al(V1,V1,V37);X(V17,V26,V17);X(V9,V9,V17);
X(V37,V1,V28);X(V20,V37,V20);X(V28,V28,V22);X(V22,V2,V22);X(V2,V2,V8);X(V2,V2,V32);A(V2,V2,V22);X(V22,V38,V2);
X(V4,V22,V4);X(V4,V4,V27);Ol(V4,V4,V16);Or(V4,V4,V13);O(V4,V4,V18);O(V4,V4,V10);X(V2,V2,V0);A(V2,V2,V53);
X(V2,S15_Y17.v,V2);Or(V2,V4,V2);O(R0,V2,V24);S15_M24.v=vn(R0);X(V2,S15_Y1.v,V34);A(V4,V2,V25);Ar(V2,V2,V25);X(V10,V2,V7);Ar(V9,V10,V9);
X(V9,V9,V6);X(V2,V26,V2);X(V10,V2,V33);A(V10,V184,V10);X(V2,V174,V2);X(V10,S15_Y20.v,V10);X(V7,V4,V7);Ar(V7,V7,V20);
X(V6,V7,V6);X(V7,V26,V8);A(V7,V7,V21);X(V8,V1,V8);A(V8,V8,V28);X(V3,V3,V8);X(V8,V8,V0);Ar(V8,V8,V39);
X(V8,S15_Y17.v,V8);X(V0,V7,V0);A(V0,V0,V40);X(V0,S15_Y17.v,V0);X(V13,V34,V1);X(V13,V147,V13);X(V3,V3,V13);X(V3,V3,V31);
X(V13,V4,V13);X(V1,V1,V4);X(V1,V1,V30);An(V1,V148,V1);X(V1,S15_Y20.v,V1);X(V4,V12,V13);Ar(V4,V29,V4);X(V11,V11,V13);
X(V6,V6,V11);On(V3,V3,V6);Ar(V6,V5,V11);X(V6,S15_Y3.v,V6);O(V3,V3,V6);X(V4,V4,V14);O(V3,V3,V4);Or(V3,V3,V19);
Or(V3,V3,V8);O(R0,V3,V1);S15_M16.v=vn(R0);X(V1,V34,V23);X(V3,V7,V1);X(V3,V3,V15);X(V3,V3,V17);X(V1,V1,V2);X(V2,V61,V1);
X(V1,V35,V1);X(V4,V9,V2);Ol(V3,V3,V4);Al(V2,V5,V2);X(V2,S15_Y3.v,V2);Or(V2,V3,V2);X(V3,S15_Y6.v,V23);An(V1,V3,V1);
X(V1,V1,V14);O(V1,V2,V1);Or(V1,V1,V36);O(V0,V1,V0);O(R0,V0,V10);S15_M8.v=vn(R0);O(V0,S15_M0.v,S15_M1.v);O(V1,S15_M2.v,S15_M3.v);O(V2,S15_M4.v,S15_M5.v);
O(V3,S15_M6.v,S15_M7.v);O(V4,S15_M8.v,S15_M9.v);O(V5,S15_M10.v,S15_M11.v);O(V6,S15_M12.v,S15_M13.v);O(V7,S15_M14.v,S15_M15.v);O(V8,S15_M16.v,S15_M17.v);O(V9,S15_M18.v,S15_M19.v);O(V10,S15_M20.v,S15_M21.v);
O(V11,S15_M22.v,S15_M23.v);O(V12,S15_M24.v,S15_M25.v);O(V13,S15_M26.v,S15_M27.v);O(V14,S15_M28.v,S15_M29.v);O(V15,S15_M30.v,S15_M31.v);O(V0,V0,V1);O(V1,V2,V3);O(V2,V4,V5);
O(V3,V6,V7);O(V4,V8,V9);O(V5,V10,V11);O(V6,V12,V13);O(V7,V14,V15);O(V0,V0,V1);O(V1,V2,V3);O(V2,V4,V5);
O(V3,V6,V7);O(V0,V0,V1);O(V1,V2,V3);S15_ANY.v=vo(V0,V1);
}
#undef X
#undef A
#undef Al
#undef Ar
#undef An
#undef O
#undef Ol
#undef Or
#undef On

/* ru5_leanbase.inc -- Auto-generated freestanding Stage-1.5 exact local oracle ru5 */
/* Target: 190324_lean_base sgn=6 (b=31, g10, bb6, c0=0, c1=0, c2=1, g=4) */
/* Guesses (d=0..4 -> DL_U5 bit d): g0=c27 g1=u27 g2=u29 g3=c10 g4=c24 */
/* Unique 32-bit u per (Y[6..30], DL_U5 in 0..31): YES (1 candidate, NOT 2!) */
/* Phase 1 (all 11 checks -> RU5_OK): xor1=157 and1=24 or1=10 total=191 (paar_xor=169) */
/* Phase 2 (reconstruct RU5_U when RU5_OK==1): xor1=81 and1=0 or1=0 total=81 (paar_xor=101, saved_p1_ands=13) */
/* Peak u1 scratch regs: RB0..RB57 (58 bytes) + RU5_A0..RU5_A12 (13 bytes) */
/* Inputs:  Y0..Y24 (u1, Y[6..30]), DL_U5 (u8, br5 in 0..31) */
/* Outputs: RU5_OK (u1, 1 iff exact D_{B8,bb6}(sgn=6) hit), RU5_U (u32, exact recovered u) */
static volatile u1 RU5_OK;
static volatile u32 RU5_U;
static volatile u1 RU5_A0,RU5_A1,RU5_A2,RU5_A3,RU5_A4,RU5_A5,RU5_A6,RU5_A7,RU5_A8,RU5_A9,RU5_A10,RU5_A11,RU5_A12;
static volatile u1 RB0,RB1,RB2,RB3,RB4,RB5,RB6,RB7,RB8,RB9,RB10,RB11,RB12,RB13,RB14,RB15,RB16,RB17,RB18,RB19,RB20,RB21,RB22,RB23,RB24,RB25,RB26,RB27,RB28,RB29,RB30,RB31,RB32,RB33,RB34,RB35,RB36,RB37,RB38,RB39,RB40,RB41,RB42,RB43,RB44,RB45,RB46,RB47,RB48,RB49,RB50,RB51,RB52,RB53,RB54,RB55,RB56,RB57;

ALWAYS_INLINE void ru5_phase1(void) {
RB0=x1(Y21,((u1)(DL_U5&1u)));RB1=x1(Y21,((u1)((DL_U5>>1)&1u)));RB2=x1(Y21,Y23);RB3=x1(Y23,((u1)((DL_U5>>2)&1u)));RB4=x1(Y21,Y7);RB5=x1(Y4,((u1)((DL_U5>>3)&1u)));RB6=a1(not1(Y4),not1(((u1)((DL_U5>>3)&1u))));RU5_A10=RB6;RB7=a1(not1(Y18),not1(((u1)((DL_U5>>4)&1u))));RU5_A3=RB7;RB8=x1(Y19,Y5);RB9=x1(((u1)((DL_U5>>4)&1u)),Y0);
RB10=x1(((u1)((DL_U5>>2)&1u)),Y1);RB11=x1(((u1)((DL_U5>>1)&1u)),Y8);RB12=x1(((u1)((DL_U5>>1)&1u)),Y6);RB13=x1(Y8,Y9);RB14=x1(Y11,Y12);RB15=x1(Y15,Y16);RB16=x1(Y19,Y16);RB17=x1(Y1,Y2);RB18=x1(((u1)((DL_U5>>3)&1u)),Y3);RB19=x1(Y2,Y3);
RB20=x1(((u1)(DL_U5&1u)),Y20);RB21=x1(Y9,Y10);RB22=x1(Y12,Y13);RB23=x1(Y13,Y14);RB24=x1(Y15,Y14);RB25=x1(Y15,Y17);RB26=x1(((u1)((DL_U5>>4)&1u)),Y17);RB0=a1(RB0,RB1);RU5_A0=RB0;RB1=x1(((u1)((DL_U5>>1)&1u)),RB5);RB27=x1(Y21,RB6);
RB2=x1(RB7,RB2);RB28=x1(Y19,RB7);RB8=x1(((u1)((DL_U5>>1)&1u)),RB8);RB9=x1(Y18,RB9);RB29=x1(Y22,RB0);RB30=x1(Y21,RB0);RB31=x1(RB10,RB1);RB32=x1(Y10,RB1);RB33=x1(RB1,RB25);RB1=x1(Y3,RB1);
RB34=x1(Y5,RB27);RB8=x1(RB27,RB8);RB35=x1(((u1)(DL_U5&1u)),RB9);RB27=x1(RB9,RB27);RB36=x1(RB5,RB29);RB37=x1(RB7,RB29);RB30=a1(not1(Y22),not1(RB30));RU5_A2=RB30;RB38=x1(((u1)((DL_U5>>2)&1u)),RB34);RB39=x1(Y21,RB34);RB40=x1(Y8,RB8);
RB41=x1(RB7,RB36);RB27=x1(RB36,RB27);RB16=x1(RB16,RB37);RB34=x1(RB34,RB37);RB36=x1(RB30,RB36);RB37=x1(Y23,RB30);RB40=x1(RB40,RB41);RB28=a1(not1(RB28),RB34);RU5_A6=RB28;RB34=x1(Y8,RB37);RB3=a1(RB3,not1(RB37));RU5_A11=RB3;
RB41=x1(Y20,RB40);RB42=x1(Y20,RB28);RB43=x1(Y24,RB3);RB2=x1(RB42,RB2);RB42=x1(Y19,RB42);RB43=x1(((u1)(DL_U5&1u)),RB43);RB44=x1(Y23,RB43);RB9=x1(RB9,RB44);RB45=x1(((u1)((DL_U5>>1)&1u)),RB44);RB46=x1(Y21,RB9);
RB29=x1(RB29,RB45);RB4=x1(RB4,RB45);RB45=x1(Y15,RB46);RB46=x1(RB5,RB46);RB47=x1(Y11,RB29);RB48=a1(not1(Y7),not1(RB4));RU5_A1=RB48;RB46=a1(Y0,RB46);RU5_A4=RB46;RB49=x1(RB6,RB48);RB50=x1(Y8,RB48);RB51=x1(RB46,RB10);
RB49=x1(RB49,Y12);RB43=x1(RB43,RB50);RB52=x1(RB27,RB50);RB53=x1(Y5,RB51);RB54=x1(RB51,RB40);RB2=x1(RB51,RB2);RB51=x1(((u1)((DL_U5>>2)&1u)),RB51);RB27=x1(RB49,RB27);RB39=a1(not1(RB39),RB52);RU5_A8=RB39;RB49=x1(RB11,RB54);
RB5=x1(RB5,RB54);RB52=x1(RB2,RB43);RB44=x1(RB44,RB51);RB31=a1(RB31,RB51);RU5_A7=RB31;RB54=x1(((u1)((DL_U5>>2)&1u)),RB27);RB27=x1(RB27,RB22);RB55=x1(Y6,RB39);RB45=x1(RB45,RB49);RB50=a1(not1(RB50),RB5);RU5_A5=RB50;RB44=x1(Y0,RB44);
RB17=x1(RB17,RB31);RB5=x1(RB54,RB5);RB11=x1(RB27,RB11);RB27=x1(RB55,RB35);RB35=x1(Y5,RB55);RB33=x1(RB33,RB45);RB54=x1(RB50,RB13);RB8=x1(RB8,RB44);RB27=x1(Y21,RB27);RB44=x1(RB6,RB54);
RB8=x1(RB7,RB8);RB55=x1(RB27,RB44);RB45=a1(RB8,RB45);RU5_A12=RB45;RB56=x1(Y14,RB55);RB49=x1(RB49,RB55);RB32=x1(RB32,RB55);RB15=x1(RB15,RB45);RB55=x1(((u1)((DL_U5>>4)&1u)),RB49);RB56=a1(RB56,not1(RB49));RB57=x1(Y2,RB15);
RB11=x1(RB11,RB15);RB55=x1(Y18,RB55);RB24=x1(RB24,RB56);RB56=x1(RB31,RB57);RB38=x1(RB38,RB57);RB11=x1(RB11,RB54);RB29=x1(RB29,RB55);RB8=x1(RB24,RB8);RB10=x1(RB56,RB10);RB11=x1(RB11,RB51);
RB24=a1(RB47,RB29);RU5_A9=RB24;RB29=x1(RB41,RB10);RB10=x1(RB42,RB10);RB11=x1(RB11,RB37);RB14=x1(RB14,RB24);RB29=x1(RB29,RB34);RB34=x1(RB10,RB53);RB11=a1(not1(RB52),RB11);RB36=x1(RB14,RB36);RB9=x1(RB9,RB14);
RB5=a1(not1(RB5),RB14);RB14=a1(RB42,not1(RB29));RB27=x1(RB27,RB34);RB12=x1(RB12,RB34);RB11=x1(RB23,RB11);RB23=x1(RB36,RB43);RB16=x1(RB16,RB9);RB9=x1(RB38,RB9);RB5=x1(RB5,RB22);RB14=x1(RB20,RB14);
RB1=a1(RB1,not1(RB27));RB12=x1(RB12,RB44);RB11=x1(RB11,RB49);RB20=x1(RB40,RB23);RB10=x1(RB10,RB23);RB16=a1(not1(RB16),RB15);RB9=a1(RB17,not1(RB9));RB5=x1(RB5,RB52);RB1=x1(RB18,RB1);RB12=a1(RB35,not1(RB12));
RB13=x1(RB20,RB13);RB17=a1(RB32,RB10);RB16=x1(RB45,RB16);RB9=x1(RB19,RB9);RB12=x1(Y6,RB12);RB13=a1(RB54,RB13);RB17=x1(Y10,RB17);RB16=x1(RB16,RB25);RB9=x1(RB9,RB27);RB4=x1(RB12,RB4);
RB12=x1(RB21,RB13);RB13=x1(RB17,RB47);RB15=x1(RB16,RB15);RB16=x1(((u1)((DL_U5>>2)&1u)),RB16);RB10=x1(RB12,RB10);RB12=x1(RB13,RB55);RB13=a1(not1(RB33),RB15);RB2=x1(RB16,RB2);RB13=x1(RB26,RB13);RB2=x1(RB2,RB35);
RB2=x1(RB2,RB36);RB2=o1(not1(RB2),not1(RB9));RB1=o1(RB2,RB1);RB1=o1(RB1,RB4);RB1=o1(RB1,RB10);RB1=o1(RB1,RB12);RB1=o1(RB1,not1(RB5));RB1=o1(RB1,not1(RB11));RB1=o1(RB1,RB8);RB1=o1(RB1,RB13);
RB1=o1(RB1,RB14);
RU5_OK=not1(RB1);
}

ALWAYS_INLINE void ru5_phase2(void) {
RB0=x1(Y4,((u1)((DL_U5>>3)&1u)));RB1=x1(Y18,((u1)((DL_U5>>4)&1u)));RB2=x1(Y22,RU5_A0);RB3=x1(Y8,RU5_A1);RB4=x1(Y23,RU5_A2);RB5=x1(Y19,RU5_A3);RB6=x1(Y1,RU5_A4);RB7=x1(Y9,RU5_A5);RB8=x1(Y11,Y12);RB9=x1(Y19,Y20);
RB10=x1(Y2,RU5_A7);RB11=x1(Y6,RU5_A8);RB12=x1(Y5,RU5_A10);RB13=x1(((u1)(DL_U5&1u)),RU5_A11);RB14=x1(Y15,RU5_A12);RB15=x1(((u1)((DL_U5>>1)&1u)),RB0);RB16=x1(Y0,RB1);RB17=x1(Y21,RB2);RB8=x1(RU5_A9,RB8);RB9=x1(RU5_A6,RB9);
RB10=x1(((u1)((DL_U5>>1)&1u)),RB10);RB11=x1(Y5,RB11);RB5=x1(RB12,RB5);RB18=x1(Y8,RB12);RB19=x1(RB12,RB0);RB13=x1(Y24,RB13);RB14=x1(Y16,RB14);RB20=x1(((u1)((DL_U5>>2)&1u)),RB15);RB21=x1(RB0,RB16);RB22=x1(RB3,RB17);
RB23=x1(RU5_A4,RB10);RB10=x1(Y1,RB10);RB24=x1(RB5,RB3);RB5=x1(RB5,RB17);RB7=x1(RB18,RB7);RB13=x1(Y23,RB13);RB18=x1(((u1)((DL_U5>>1)&1u)),RB21);RB21=x1(RB22,RB21);RB22=x1(RB14,RB23);RB10=x1(RB10,RB11);
RB23=x1(RB5,RB6);RB25=x1(Y21,RB7);RB26=x1(((u1)((DL_U5>>2)&1u)),RB7);RB27=x1(((u1)((DL_U5>>1)&1u)),RB13);RB13=x1(((u1)(DL_U5&1u)),RB13);RB28=x1(RB24,RB18);RB12=x1(RB12,RB21);RB7=x1(RB7,RB22);RB10=x1(RB10,RB0);RB23=x1(((u1)((DL_U5>>2)&1u)),RB23);
RB25=x1(((u1)(DL_U5&1u)),RB25);RB29=x1(Y21,RB27);RB2=x1(RB2,RB27);RB19=x1(RB19,RB28);RB6=x1(RB28,RB6);RB7=x1(RB7,RB9);RB9=x1(RB10,RB9);RB10=x1(((u1)((DL_U5>>1)&1u)),RB23);RB27=x1(RB0,RB23);RB11=x1(RB11,RB25);
RB24=x1(RB24,RB29);RB25=x1(RB18,RB29);RB14=x1(RB14,RB19);RB3=x1(RB3,RB19);RB19=x1(RB4,RB27);RB18=x1(RB11,RB18);RB11=x1(RB11,RB16);RB16=x1(RB8,RB24);RB23=x1(RB23,RB25);RB3=x1(RB3,RB8);
RB8=x1(RB22,RB19);RB19=x1(RB26,RB19);RB22=x1(((u1)((DL_U5>>2)&1u)),RB16);RB4=x1(RB4,RB16);RB16=x1(RB15,RB23);RB3=x1(RB3,RB2);RB24=x1(RB14,RB19);RB14=x1(RB14,RB22);RB9=x1(RB9,RB3);RB13=x1(RB13,RB9);
RB26=x1(RB18,RB13);
PACK8_SEQ(PK_Y0,not1(RB21),RB19,not1(RB13),RB27,not1(RB22),not1(RB26),RB25,RB20);
PACK8_SEQ(PK_Y1,not1(RB14),RB15,RB0,RB12,not1(RB7),RB29,RB10,RB4);
PACK8_SEQ(PK_Y2,RB18,RB2,not1(RB6),RB24,RB11,RB23,not1(RB3),not1(RB16));
PACK8_SEQ(PK_Y3,RB1,RB5,not1(RB8),((u1)((DL_U5>>1)&1u)),RB17,((u1)((DL_U5>>2)&1u)),not1(RB9),RB15);
PK_H0=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));PK_H1=or16((u16)PK_Y2,(u16)((u16)PK_Y3<<8u));
RU5_U=(u32)PK_H0 | ((u32)PK_H1<<16u);
}

// stage2_3way_u252_leanbase.inc
// Freestanding zero-addressed-memory, ZERO-STACK-SPILL Stage-2 3-Way u252 engine for 190324_lean_base:
//   - Solves X = cn2 - (s0(Y) - Y) == kap directly!
//   - Single bucket mid11 = 0x3de across all 128 kaps.
//   - 3-way twin structure across ALL 4 cosets (756 rows = 252 (a2_0, f1) x 3 ways):
//       Group 0 (f1 = 0, 116 lanes, K4_MF1 = 0): k0 = 0x28c, k2 = 0x38c
//       Group 1 (f1 = 1, 136 lanes, K4_MF1 = 1): k0 = 0x290, k2 = 0x390
//       Way 0 (S2_HIT0_0/1): (a2_0,         kap_lo11 = k0)
//       Way 1 (S2_HIT1_0/1): (a2_0 | 0x100, kap_lo11 = k0)
//       Way 2 (S2_HIT2_0/1): (a2_0,         kap_lo11 = k2 = k0 + 0x100)
//       Padding lanes 252..255 cleared explicitly by S2_PAD_MASK_W3 on all 6 outputs.
//   - All 252 active a2_0 rows satisfy a8 = a9 = 0, so ONLY 10 fixed-.bss planes
//     (K4_A2_0..K4_A2_7, K4_A2_10, K4_MF1 = 320 B total) suffice for ALL 4 cosets!
//   - Exact 5 linear kap_hi10p equations on hi10p = ((X - 0x00400000u) >> 22) & 0x3ffu
//     (ALL 32 valid hi10p values, 0 FP / 0 FN against the exact 128-kap set):
//       (hi10p & 0x0e4u) == 0u  (bits 2,5,6,7 == 0)  AND  hi10p[3] ^ hi10p[4] == 1u.
//   - 6-stream lockstep on R0_lo >= 0x100 (87.5% of claws), 4s(W0+W1)+2s(W2) lockstep on R0_lo < 0x100.
//   - ALL live vector & scalar temporaries in named static volatile .bss globals -> 0 %ymm stack spills!
//   - ZERO arrays, ZERO pointers, ZERO variable shifts, ZERO online RAM, ZERO FP.




// Exact verified X = kap constants for 190324_lean_base
#define S2_MID11       0x3deu
#define S2_K0_G0       0x28cu
#define S2_K2_G0       0x38cu
#define S2_K0_G1       0x290u
#define S2_K2_G1       0x390u
#define S2_T0_G0       (((u32)S2_MID11 << 11u) | (u32)S2_K0_G0)
#define S2_T2_G0       (((u32)S2_MID11 << 11u) | (u32)S2_K2_G0)
#define S2_T0_G1       (((u32)S2_MID11 << 11u) | (u32)S2_K0_G1)
#define S2_T2_G1       (((u32)S2_MID11 << 11u) | (u32)S2_K2_G1)
#define S2_PAD_MASK_W3 0x0fffffffffffffffULL

static const u256_t S2_VZ_C = { .v = { 0ULL, 0ULL, 0ULL, 0ULL } };
static const u256_t S2_VO_C = { .v = { ~0ULL, ~0ULL, ~0ULL, ~0ULL } };
#define S2_VZ (S2_VZ_C.v)
#define S2_VO (S2_VO_C.v)

// Optional exact primitive/branch instrumentation (compiles out to nothing in freestanding mode)

ALWAYS_INLINE u256_v s2_vx(u256_v a, u256_v b)  { return a ^ b; }
ALWAYS_INLINE u256_v s2_va(u256_v a, u256_v b)  { return a & b; }
ALWAYS_INLINE u256_v s2_vn(u256_v a)            { return ~a; }
/* DeMorgan OR via 0-gate NOT + 1 and256 -> exact per-category (xor256, and256, 0 or256) tightness! */
ALWAYS_INLINE u256_v s2_vo(u256_v a, u256_v b)  { return s2_vn(s2_va(s2_vn(a), s2_vn(b))); }
ALWAYS_INLINE u256_v s2_vxn(u256_v a, u256_v b) { return s2_vn(s2_vx(a, b)); }
ALWAYS_INLINE u256_v s2_van(u256_v a, u256_v b) { return s2_va(a, s2_vn(b)); }

// Fixed .bss Stage-2 K4 table (10 x 32 B = 320 B, shared across ALL 4 cosets! a8=a9=0 omitted)

// Stage-2 Inputs & Outputs (fixed named .bss globals, zero pointers)
static volatile u32 S2_IN_CW2, S2_IN_CN2;
static volatile u32 S2_OUT_R0_G0, S2_OUT_R2_G0;
static volatile u256_t S2_U0, S2_U1, S2_U2, S2_U3, S2_U4, S2_U5, S2_U6, S2_U7, S2_U8, S2_U9, S2_U10;
static u256_t S2_HIT0_0, S2_HIT0_1, S2_HIT1_0, S2_HIT1_1, S2_HIT2_0, S2_HIT2_1;

// Internal fixed .bss scalar registers (zero register saves / zero stack pushes!)
static volatile u32 S2_SC_CN2, S2_SC_CN2LO, S2_SC_CW2;
static volatile u32 S2_ARG_R0, S2_ARG_R2, S2_ARG_RLO22;
static volatile u16 S2_ARG_RLO, S2_ARG_CHIP, S2_SC_R0LO;
static volatile u8  S2_ARG_R18, S2_SC_R18_0, S2_SC_R18_2, S2_SC_BRST;
static volatile u1  S2_ARG_B22_0, S2_ARG_B22_2, S2_ARG_B22, S2_SC_GE100;
static volatile u1  S2_SC_R11, S2_SC_R12, S2_SC_R13, S2_SC_R14, S2_SC_R15, S2_SC_R16, S2_SC_R17;
static volatile u1  S2_SC_CH0, S2_SC_CH1, S2_SC_CH2, S2_SC_CH3, S2_SC_CH4, S2_SC_CH5, S2_SC_CH6, S2_SC_CH7;

// Internal fixed .bss volatile vector register file (0 %ymm stack spills!)
static volatile u256_v S2_Z0, S2_Z1, S2_Z2, S2_Z3, S2_Z4, S2_Z5, S2_Z6, S2_Z7, S2_Z8, S2_Z9, S2_Z10;
static volatile u256_v S2_C11_0, S2_C11_1, S2_C11_2;

// Way 0/1/2 precomputed context (shared fields stored once!)
static volatile u256_v S2_W0_u18, S2_W0_u19, S2_W0_u20, S2_W0_u21;
static volatile u256_v S2_W0_pu22, S2_W0_pu23, S2_W0_pu24, S2_W0_pu25, S2_W0_pu25n;
static volatile u256_v S2_W0_pu22_t74, S2_W0_pu23_t85, S2_W0_pu24_t96;
static volatile u256_v S2_W0_pc18, S2_W0_pz14, S2_W0_d0b, S2_W0_pe25;
static volatile u256_v S2_W0_u18_t85_u1, S2_W0_u19_t96_u2, S2_W0_u20_u3, S2_W0_u18_u4;
static volatile u256_v S2_W0_pu15, S2_W0_pu16, S2_W0_pu17, S2_W0_e23, S2_W0_e24;

static volatile u256_v S2_W1_u19, S2_W1_u20, S2_W1_u21;
static volatile u256_v S2_W1_pu23, S2_W1_pu24, S2_W1_pu25, S2_W1_pu25n;
static volatile u256_v S2_W1_pz14, S2_W1_d0b, S2_W1_pe25;
static volatile u256_v S2_W1_u18_t85_u1, S2_W1_u19_t96_u2, S2_W1_u20_u3;
static volatile u256_v S2_W1_pu15, S2_W1_pu16, S2_W1_pu17, S2_W1_e23, S2_W1_e24;

static volatile u256_v S2_W2_pu15, S2_W2_pu16, S2_W2_pu17, S2_W2_e23, S2_W2_e24;

// L1 packs: L1_0 (Way 0, and Way 2 when r18_0 == r18_2 or refreshed for r18_2), L1_1 (Way 1)
static volatile u256_v S2_L10_v0, S2_L10_P20, S2_L10_P21, S2_L10_v0P20, S2_L10_P20P21;
static volatile u256_v S2_L10_c18_0, S2_L10_c18_1, S2_L10_z19_0, S2_L10_z19_1;
static volatile u256_v S2_L10_z20_0, S2_L10_z20_1, S2_L10_z21_0, S2_L10_z21_1;
static volatile u256_v S2_L10_c22_0, S2_L10_c22_1;
static volatile u256_v S2_L10_u26p_0, S2_L10_u26p_1, S2_L10_u27p_0, S2_L10_u27p_1;
static volatile u256_v S2_L10_u28p_0, S2_L10_u28p_1;
static volatile u256_v S2_L10_pe25_0, S2_L10_pe25_1, S2_L10_pe26_0, S2_L10_pe26_1;

static volatile u256_v S2_L11_P20, S2_L11_P21, S2_L11_v0P20, S2_L11_P20P21;
static volatile u256_v S2_L11_z19_0, S2_L11_z19_1;
static volatile u256_v S2_L11_z20_0, S2_L11_z20_1, S2_L11_z21_0, S2_L11_z21_1;
static volatile u256_v S2_L11_c22_0, S2_L11_c22_1;
static volatile u256_v S2_L11_u26p_0, S2_L11_u26p_1, S2_L11_u27p_0, S2_L11_u27p_1;
static volatile u256_v S2_L11_u28p_0, S2_L11_u28p_1;
static volatile u256_v S2_L11_pe25_0, S2_L11_pe25_1;

// Per-stream L2/L3/L4 state for streams 0..5 = (w0s0, w0s1, w1s0, w1s1, w2s0, w2s1)
#define S2_DECL_S(I) \
    static volatile u256_v S2_S##I##_u15, S2_S##I##_u16, S2_S##I##_u17, S2_S##I##_z14; \
    static volatile u256_v S2_S##I##_pe27, S2_S##I##_pe28, S2_S##I##_pe29; \
    static volatile u256_v S2_S##I##_c14, S2_S##I##_z15, S2_S##I##_z16, S2_S##I##_z17, S2_S##I##_c18k; \
    static volatile u256_v S2_S##I##_c16, S2_S##I##_c17; \
    static volatile u256_v S2_S##I##_u22, S2_S##I##_u23, S2_S##I##_u24, S2_S##I##_u26, S2_S##I##_u27, S2_S##I##_u28; \
    static volatile u256_v S2_S##I##_u11, S2_S##I##_u12, S2_S##I##_u13; \
    static volatile u256_v S2_S##I##_z11, S2_S##I##_z12, S2_S##I##_z13, S2_S##I##_c12, S2_S##I##_c13, S2_S##I##_c14k; \
    static volatile u256_v S2_S##I##_d0, S2_S##I##_d1, S2_S##I##_d2, S2_S##I##_d3; \
    static volatile u256_v S2_S##I##_d4, S2_S##I##_d5, S2_S##I##_d6, S2_S##I##_d7; \
    static volatile u256_v S2_S##I##_c, S2_S##I##_br, S2_S##I##_fail, S2_S##I##_hit
S2_DECL_S(0); S2_DECL_S(1); S2_DECL_S(2); S2_DECL_S(3); S2_DECL_S(4); S2_DECL_S(5);
#undef S2_DECL_S

// Fallback hit buffers + named volatile scratch temporaries (0 %ymm stack spills!)
static volatile u256_v S2_FB_H0_0, S2_FB_H0_1, S2_FB_H1_0, S2_FB_H1_1, S2_FB_H2_0, S2_FB_H2_1;
static volatile u256_v S2_T0, S2_T1, S2_T2, S2_T3, S2_T4, S2_T5, S2_T6, S2_T7;
static volatile u256_v S2_T8, S2_T9, S2_T10, S2_T11, S2_T12, S2_T13, S2_T14, S2_T15;
static volatile u256_v S2_T16, S2_T17;

// Alias shared way/L1 fields per stream 0..5 (0 extra copies!)
#define S2_SC11_0   S2_C11_0
#define S2_SC11_1   S2_C11_0
#define S2_SC11_2   S2_C11_1
#define S2_SC11_3   S2_C11_1
#define S2_SC11_4   S2_C11_2
#define S2_SC11_5   S2_C11_2

#define S2_C18_0    S2_L10_c18_0
#define S2_C18_1    S2_L10_c18_1
#define S2_C18_2    S2_L10_c18_0
#define S2_C18_3    S2_L10_c18_1
#define S2_C18_4    S2_L10_c18_0
#define S2_C18_5    S2_L10_c18_1

#define S2_C22_0    S2_L10_c22_0
#define S2_C22_1    S2_L10_c22_1
#define S2_C22_2    S2_L11_c22_0
#define S2_C22_3    S2_L11_c22_1
#define S2_C22_4    S2_L10_c22_0
#define S2_C22_5    S2_L10_c22_1

#define S2_PU22_0   S2_W0_pu22
#define S2_PU22_1   S2_W0_pu22
#define S2_PU22_2   S2_W0_pu22
#define S2_PU22_3   S2_W0_pu22
#define S2_PU22_4   S2_W0_pu22
#define S2_PU22_5   S2_W0_pu22

#define S2_PU23_0   S2_W0_pu23
#define S2_PU23_1   S2_W0_pu23
#define S2_PU23_2   S2_W1_pu23
#define S2_PU23_3   S2_W1_pu23
#define S2_PU23_4   S2_W0_pu23
#define S2_PU23_5   S2_W0_pu23

#define S2_PU24_0   S2_W0_pu24
#define S2_PU24_1   S2_W0_pu24
#define S2_PU24_2   S2_W1_pu24
#define S2_PU24_3   S2_W1_pu24
#define S2_PU24_4   S2_W0_pu24
#define S2_PU24_5   S2_W0_pu24

#define S2_P22T_0   S2_W0_pu22_t74
#define S2_P22T_1   S2_W0_pu22_t74
#define S2_P22T_2   S2_W0_pu22_t74
#define S2_P22T_3   S2_W0_pu22_t74
#define S2_P22T_4   S2_W0_pu22_t74
#define S2_P22T_5   S2_W0_pu22_t74

#define S2_P23T_0   S2_W0_pu23_t85
#define S2_P23T_1   S2_W0_pu23_t85
#define S2_P23T_2   S2_W0_pu23_t85
#define S2_P23T_3   S2_W0_pu23_t85
#define S2_P23T_4   S2_W0_pu23_t85
#define S2_P23T_5   S2_W0_pu23_t85

#define S2_P24T_0   S2_W0_pu24_t96
#define S2_P24T_1   S2_W0_pu24_t96
#define S2_P24T_2   S2_W0_pu24_t96
#define S2_P24T_3   S2_W0_pu24_t96
#define S2_P24T_4   S2_W0_pu24_t96
#define S2_P24T_5   S2_W0_pu24_t96

#define S2_U25_0    S2_W0_pu25
#define S2_U25_1    S2_W0_pu25n
#define S2_U25_2    S2_W1_pu25
#define S2_U25_3    S2_W1_pu25n
#define S2_U25_4    S2_W0_pu25
#define S2_U25_5    S2_W0_pu25n

#define S2_U26P_0   S2_L10_u26p_0
#define S2_U26P_1   S2_L10_u26p_1
#define S2_U26P_2   S2_L11_u26p_0
#define S2_U26P_3   S2_L11_u26p_1
#define S2_U26P_4   S2_L10_u26p_0
#define S2_U26P_5   S2_L10_u26p_1

#define S2_U27P_0   S2_L10_u27p_0
#define S2_U27P_1   S2_L10_u27p_1
#define S2_U27P_2   S2_L11_u27p_0
#define S2_U27P_3   S2_L11_u27p_1
#define S2_U27P_4   S2_L10_u27p_0
#define S2_U27P_5   S2_L10_u27p_1

#define S2_U28P_0   S2_L10_u28p_0
#define S2_U28P_1   S2_L10_u28p_1
#define S2_U28P_2   S2_L11_u28p_0
#define S2_U28P_3   S2_L11_u28p_1
#define S2_U28P_4   S2_L10_u28p_0
#define S2_U28P_5   S2_L10_u28p_1

#define S2_D0B_0    S2_W0_d0b
#define S2_D0B_1    S2_W0_d0b
#define S2_D0B_2    S2_W1_d0b
#define S2_D0B_3    S2_W1_d0b
#define S2_D0B_4    S2_W0_d0b
#define S2_D0B_5    S2_W0_d0b

#define S2_E23_0    S2_W0_e23
#define S2_E23_1    S2_W0_e23
#define S2_E23_2    S2_W1_e23
#define S2_E23_3    S2_W1_e23
#define S2_E23_4    S2_W2_e23
#define S2_E23_5    S2_W2_e23

#define S2_E24_0    S2_W0_e24
#define S2_E24_1    S2_W0_e24
#define S2_E24_2    S2_W1_e24
#define S2_E24_3    S2_W1_e24
#define S2_E24_4    S2_W2_e24
#define S2_E24_5    S2_W2_e24

#define S2_PE25_0   S2_L10_pe25_0
#define S2_PE25_1   S2_L10_pe25_1
#define S2_PE25_2   S2_L11_pe25_0
#define S2_PE25_3   S2_L11_pe25_1
#define S2_PE25_4   S2_L10_pe25_0
#define S2_PE25_5   S2_L10_pe25_1

#define S2_PE26_0   S2_L10_pe26_0
#define S2_PE26_1   S2_L10_pe26_1
#define S2_PE26_2   S2_L10_pe26_0
#define S2_PE26_3   S2_L10_pe26_1
#define S2_PE26_4   S2_L10_pe26_0
#define S2_PE26_5   S2_L10_pe26_1

// ----------------------------------------------------------------------------
// 1. uNet: u0 = (a2_0 + C_w2) mod 2^11 exploiting fixed a8 = a9 = 0!
// ----------------------------------------------------------------------------
ALWAYS_INLINE void s2_compute_unet(void) {
    S2_SC_CW2 = S2_IN_CW2;
    if (S2_SC_CW2 & 1u) {
        S2_U0.v = s2_vn(K4_A2_0.v);
        S2_T0 = K4_A2_0.v;
        if ((S2_SC_CW2 >> 1u) & 1u) { S2_U1.v = s2_vxn(K4_A2_1.v, S2_T0); S2_T0 = s2_vo(K4_A2_1.v, S2_T0); }
        else                        { S2_U1.v = s2_vx(K4_A2_1.v, S2_T0);  S2_T0 = s2_va(K4_A2_1.v, S2_T0); }
    } else {
        S2_U0.v = K4_A2_0.v;
        if ((S2_SC_CW2 >> 1u) & 1u) { S2_U1.v = s2_vn(K4_A2_1.v); S2_T0 = K4_A2_1.v; }
        else                        { S2_U1.v = K4_A2_1.v;        S2_T0 = S2_VZ; }
    }
#define S2_UNET_BIT(B) do { \
    \
    if ((S2_SC_CW2 >> (B)) & 1u) { S2_U##B.v = s2_vxn(K4_A2_##B.v, S2_T0); S2_T0 = s2_vo(K4_A2_##B.v, S2_T0); } \
    else                         { S2_U##B.v = s2_vx(K4_A2_##B.v, S2_T0);  S2_T0 = s2_va(K4_A2_##B.v, S2_T0); } \
} while (0)
    S2_UNET_BIT(2); S2_UNET_BIT(3); S2_UNET_BIT(4);
    S2_UNET_BIT(5); S2_UNET_BIT(6); S2_UNET_BIT(7);
#undef S2_UNET_BIT
    // Bits 8, 9, 10 with a8 == 0, a9 == 0
    if ((S2_SC_CW2 >> 8u) & 1u) {
        S2_U8.v = s2_vn(S2_T0);
        if ((S2_SC_CW2 >> 9u) & 1u) {
            S2_U9.v = s2_vn(S2_T0);
            if ((S2_SC_CW2 >> 10u) & 1u) { S2_U10.v = s2_vxn(K4_A2_10.v, S2_T0); }
            else                         { S2_U10.v = s2_vx(K4_A2_10.v, S2_T0); }
        } else {
            S2_U9.v = S2_T0;
            if ((S2_SC_CW2 >> 10u) & 1u) { S2_U10.v = s2_vn(K4_A2_10.v); }
            else                         { S2_U10.v = K4_A2_10.v; }
        }
    } else {
        S2_U8.v = S2_T0;
        if ((S2_SC_CW2 >> 9u) & 1u) { S2_U9.v = S2_VO; }
        else                        { S2_U9.v = S2_VZ; }
        if ((S2_SC_CW2 >> 10u) & 1u) { S2_U10.v = s2_vn(K4_A2_10.v); }
        else                         { S2_U10.v = K4_A2_10.v; }
    }
}

// ----------------------------------------------------------------------------
// 2. zNet: z = (u0 + S2_ARG_RLO) mod 2^11, S2_C11_0 = carry out of bit 10
// ----------------------------------------------------------------------------
NOINLINE void s2_compute_znet(void) {
    if (S2_ARG_RLO & 1u) {
        S2_Z0 = s2_vn(S2_U0.v);
        S2_T0 = S2_U0.v;
        if ((S2_ARG_RLO >> 1u) & 1u) { S2_Z1 = s2_vxn(S2_U1.v, S2_T0); S2_T0 = s2_vo(S2_U1.v, S2_T0); }
        else                         { S2_Z1 = s2_vx(S2_U1.v, S2_T0);  S2_T0 = s2_va(S2_U1.v, S2_T0); }
    } else {
        S2_Z0 = S2_U0.v;
        if ((S2_ARG_RLO >> 1u) & 1u) { S2_Z1 = s2_vn(S2_U1.v); S2_T0 = S2_U1.v; }
        else                         { S2_Z1 = S2_U1.v;        S2_T0 = S2_VZ; }
    }
#define S2_ZNET_BIT(B) do { \
    \
    if ((S2_ARG_RLO >> (B)) & 1u) { S2_Z##B = s2_vxn(S2_U##B.v, S2_T0); S2_T0 = s2_vo(S2_U##B.v, S2_T0); } \
    else                          { S2_Z##B = s2_vx(S2_U##B.v, S2_T0);  S2_T0 = s2_va(S2_U##B.v, S2_T0); } \
} while (0)
    S2_ZNET_BIT(2); S2_ZNET_BIT(3); S2_ZNET_BIT(4);
    S2_ZNET_BIT(5); S2_ZNET_BIT(6); S2_ZNET_BIT(7);
    S2_ZNET_BIT(8); S2_ZNET_BIT(9); S2_ZNET_BIT(10);
#undef S2_ZNET_BIT
    S2_C11_0 = S2_T0;
}

// ----------------------------------------------------------------------------
// 3. Masked -4 on Group 1 lanes (K4_MF1 = 1) in-place on S2_Z2..10, S2_C11_0
// ----------------------------------------------------------------------------
ALWAYS_INLINE void s2_apply_masked_sub4(void) {
    S2_T0 = K4_MF1.v;
#define S2_MSUB4_BIT(B) do { \
    S2_T1 = S2_Z##B; \
    S2_Z##B = s2_vx(S2_T1, S2_T0); \
    S2_T0 = s2_van(S2_T0, S2_T1); \
} while (0)
    S2_MSUB4_BIT(2); S2_MSUB4_BIT(3); S2_MSUB4_BIT(4);
    S2_MSUB4_BIT(5); S2_MSUB4_BIT(6); S2_MSUB4_BIT(7);
    S2_MSUB4_BIT(8); S2_MSUB4_BIT(9); S2_MSUB4_BIT(10);
#undef S2_MSUB4_BIT
    S2_C11_0 = s2_vx(S2_C11_0, S2_T0);
}

// ----------------------------------------------------------------------------
// 4. L1 computation: fused (L1_0, L1_1) for Way 0 & Way 1 (ALWAYS same r18_0, 4 branches!)
//    and single L1_0 (used ONLY for Way 2 on rare 1/1024 r18_2 != r18_0 split).
//    Uses S2_T0..S2_T17 static volatile .bss slots -> 0 %ymm stack spills!
// ----------------------------------------------------------------------------
ALWAYS_INLINE void s2_l1_fused_01(void) {
    // S2_T0=v0, S2_T1=v1, S2_T2=v2, S2_T3=v3a, S2_T4=v4a, S2_T5=v5a, S2_T6=v6a, S2_T7=v7a, S2_T8=v8a
    // S2_T9=v3b, S2_T10=v4b, S2_T11=v5b, S2_T12=v6b, S2_T13=v7b, S2_T14=v8b
    if (S2_ARG_R18 & 1u) {
        S2_T0 = s2_vn(S2_W0_u18); S2_T1 = s2_vn(S2_W0_pc18); S2_T2 = s2_vo(S2_W0_u18, S2_T1);
    } else {
        S2_T0 = S2_W0_u18;        S2_T1 = S2_W0_pc18;        S2_T2 = s2_va(S2_W0_u18, S2_T1);
    }
    if ((S2_ARG_R18 >> 1u) & 1u) {
        S2_T3 = s2_vn(S2_W0_u19); S2_T4 = s2_vo(S2_W0_u19, S2_T2);
        S2_T9 = s2_vn(S2_T3);     S2_T10 = s2_vo(S2_W1_u19, S2_T2);
    } else {
        S2_T3 = S2_W0_u19;        S2_T4 = s2_va(S2_W0_u19, S2_T2);
        S2_T9 = s2_vn(S2_T3);     S2_T10 = s2_va(S2_W1_u19, S2_T2);
    }
    if ((S2_ARG_R18 >> 2u) & 1u) {
        S2_T5 = s2_vn(S2_W0_u20);  S2_T6 = s2_vo(S2_W0_u20, S2_T4);
        S2_T11 = s2_vn(S2_W1_u20); S2_T12 = s2_vo(S2_W1_u20, S2_T10);
    } else {
        S2_T5 = S2_W0_u20;         S2_T6 = s2_va(S2_W0_u20, S2_T4);
        S2_T11 = S2_W1_u20;        S2_T12 = s2_va(S2_W1_u20, S2_T10);
    }
    if ((S2_ARG_R18 >> 3u) & 1u) {
        S2_T7 = s2_vn(S2_W0_u21);  S2_T8 = s2_vo(S2_W0_u21, S2_T6);
        S2_T13 = s2_vn(S2_W1_u21); S2_T14 = s2_vo(S2_W1_u21, S2_T12);
    } else {
        S2_T7 = S2_W0_u21;         S2_T8 = s2_va(S2_W0_u21, S2_T6);
        S2_T13 = S2_W1_u21;        S2_T14 = s2_va(S2_W1_u21, S2_T12);
    }

    S2_T15 = s2_va(S2_T0, S2_T3);
    S2_T16 = s2_va(S2_T15, S2_T5);
    S2_T17 = s2_va(S2_T16, S2_T7);
    S2_L10_v0 = S2_T0;
    S2_L10_P20 = S2_T15; S2_L10_P21 = S2_T16;
    S2_L10_v0P20 = s2_vx(S2_T0, S2_T15);
    S2_L10_P20P21 = s2_vx(S2_T15, S2_T16);
    S2_L10_c18_0 = S2_T1; S2_L10_c18_1 = s2_vn(S2_T1);
    S2_L10_z19_0 = s2_vx(S2_T2, S2_T3); S2_L10_z19_1 = s2_vx(S2_L10_z19_0, S2_T0);
    S2_L10_u26p_0 = s2_vx(S2_U5.v, S2_L10_z19_0);
    S2_L10_u26p_1 = s2_vx(S2_L10_u26p_0, S2_T0);
    S2_L10_pe26_0 = s2_vx(S2_W0_u18_t85_u1, S2_L10_u26p_0);
    S2_L10_pe26_1 = s2_vxn(S2_L10_pe26_0, S2_T0);
    S2_L10_z20_0 = s2_vx(S2_T4, S2_T5); S2_L10_z20_1 = s2_vx(S2_L10_z20_0, S2_T15);
    S2_L10_z21_0 = s2_vx(S2_T6, S2_T7); S2_L10_z21_1 = s2_vx(S2_L10_z21_0, S2_T16);
    S2_L10_c22_0 = S2_T8;               S2_L10_c22_1 = s2_vx(S2_T8, S2_T17);
    S2_L10_u27p_0 = s2_vx(S2_U6.v, S2_L10_z20_0); S2_L10_u27p_1 = s2_vx(S2_L10_u27p_0, S2_T15);
    S2_L10_u28p_0 = s2_vx(S2_U7.v, S2_L10_z21_0); S2_L10_u28p_1 = s2_vx(S2_L10_u28p_0, S2_T16);
    S2_L10_pe25_0 = s2_vx(S2_W0_pe25, S2_L10_z21_0);
    S2_L10_pe25_1 = s2_vxn(S2_L10_pe25_0, S2_T16);

    S2_T15 = s2_va(S2_T0, S2_T9);
    S2_T16 = s2_va(S2_T15, S2_T11);
    S2_T17 = s2_va(S2_T16, S2_T13);
    S2_L11_P20 = S2_T15; S2_L11_P21 = S2_T16;
    S2_L11_v0P20 = s2_vx(S2_T0, S2_T15);
    S2_L11_P20P21 = s2_vx(S2_T15, S2_T16);
    S2_L11_z19_0 = s2_vn(S2_L10_z19_0); S2_L11_z19_1 = s2_vn(S2_L10_z19_1);
    S2_L11_u26p_0 = s2_vn(S2_L10_u26p_0); S2_L11_u26p_1 = s2_vn(S2_L10_u26p_1);
    S2_L11_z20_0 = s2_vx(S2_T10, S2_T11); S2_L11_z20_1 = s2_vx(S2_L11_z20_0, S2_T15);
    S2_L11_z21_0 = s2_vx(S2_T12, S2_T13); S2_L11_z21_1 = s2_vx(S2_L11_z21_0, S2_T16);
    S2_L11_c22_0 = S2_T14;                S2_L11_c22_1 = s2_vx(S2_T14, S2_T17);
    S2_L11_u27p_0 = s2_vx(S2_U6.v, S2_L11_z20_0); S2_L11_u27p_1 = s2_vx(S2_L11_u27p_0, S2_T15);
    S2_L11_u28p_0 = s2_vx(S2_U7.v, S2_L11_z21_0); S2_L11_u28p_1 = s2_vx(S2_L11_u28p_0, S2_T16);
    S2_L11_pe25_0 = s2_vx(S2_W1_pe25, S2_L11_z21_0);
    S2_L11_pe25_1 = s2_vxn(S2_L11_pe25_0, S2_T16);
}

ALWAYS_INLINE void s2_l1_single_w2(void) {
    if (S2_ARG_R18 & 1u) { S2_T0 = s2_vn(S2_W0_u18); S2_T1 = s2_vn(S2_W0_pc18); S2_T2 = s2_vo(S2_W0_u18, S2_T1); }
    else                 { S2_T0 = S2_W0_u18;        S2_T1 = S2_W0_pc18;        S2_T2 = s2_va(S2_W0_u18, S2_T1); }
    if ((S2_ARG_R18 >> 1u) & 1u) { S2_T3 = s2_vn(S2_W0_u19); S2_T4 = s2_vo(S2_W0_u19, S2_T2); }
    else                         { S2_T3 = S2_W0_u19;        S2_T4 = s2_va(S2_W0_u19, S2_T2); }
    if ((S2_ARG_R18 >> 2u) & 1u) { S2_T5 = s2_vn(S2_W0_u20); S2_T6 = s2_vo(S2_W0_u20, S2_T4); }
    else                         { S2_T5 = S2_W0_u20;        S2_T6 = s2_va(S2_W0_u20, S2_T4); }
    if ((S2_ARG_R18 >> 3u) & 1u) { S2_T7 = s2_vn(S2_W0_u21); S2_T8 = s2_vo(S2_W0_u21, S2_T6); }
    else                         { S2_T7 = S2_W0_u21;        S2_T8 = s2_va(S2_W0_u21, S2_T6); }
    S2_T15 = s2_va(S2_T0, S2_T3);
    S2_T16 = s2_va(S2_T15, S2_T5);
    S2_T17 = s2_va(S2_T16, S2_T7);
    S2_L10_v0 = S2_T0; S2_L10_P20 = S2_T15; S2_L10_P21 = S2_T16;
    S2_L10_v0P20 = s2_vx(S2_T0, S2_T15); S2_L10_P20P21 = s2_vx(S2_T15, S2_T16);
    S2_L10_c18_0 = S2_T1; S2_L10_c18_1 = s2_vn(S2_T1);
    S2_L10_z19_0 = s2_vx(S2_T2, S2_T3); S2_L10_z19_1 = s2_vx(S2_L10_z19_0, S2_T0);
    S2_L10_u26p_0 = s2_vx(S2_U5.v, S2_L10_z19_0);
    S2_L10_u26p_1 = s2_vx(S2_L10_u26p_0, S2_T0);
    S2_L10_pe26_0 = s2_vx(S2_W0_u18_t85_u1, S2_L10_u26p_0);
    S2_L10_pe26_1 = s2_vxn(S2_L10_pe26_0, S2_T0);
    S2_L10_z20_0 = s2_vx(S2_T4, S2_T5); S2_L10_z20_1 = s2_vx(S2_L10_z20_0, S2_T15);
    S2_L10_z21_0 = s2_vx(S2_T6, S2_T7); S2_L10_z21_1 = s2_vx(S2_L10_z21_0, S2_T16);
    S2_L10_c22_0 = S2_T8;               S2_L10_c22_1 = s2_vx(S2_T8, S2_T17);
    S2_L10_u27p_0 = s2_vx(S2_U6.v, S2_L10_z20_0); S2_L10_u27p_1 = s2_vx(S2_L10_u27p_0, S2_T15);
    S2_L10_u28p_0 = s2_vx(S2_U7.v, S2_L10_z21_0); S2_L10_u28p_1 = s2_vx(S2_L10_u28p_0, S2_T16);
    S2_L10_pe25_0 = s2_vx(S2_W0_pe25, S2_L10_z21_0);
    S2_L10_pe25_1 = s2_vxn(S2_L10_pe25_0, S2_T16);
}

// ----------------------------------------------------------------------------
// 5. Stream-input prep helpers (exploiting exact W0/W1/W2 algebraic reuse!)
// ----------------------------------------------------------------------------
ALWAYS_INLINE void s2_prep_w01_streams(void) {
    // Way 0 (streams 0, 1)
    S2_S0_u15 = s2_vx(S2_W0_pu15, S2_L10_z19_0);
    S2_S1_u15 = s2_vx(S2_S0_u15, S2_L10_v0);
    S2_S0_u16 = s2_vx(S2_W0_pu16, S2_L10_z20_0);
    S2_S1_u16 = s2_vx(S2_S0_u16, S2_L10_P20);
    S2_S0_u17 = s2_vx(S2_W0_pu17, S2_L10_z21_0);
    S2_S1_u17 = s2_vx(S2_S0_u17, S2_L10_P21);
    S2_S0_z14 = s2_vx(S2_W0_pz14, S2_S0_u17);
    S2_S1_z14 = s2_vx(S2_S0_z14, S2_L10_P21);
    S2_S0_pe27 = s2_vx(s2_vx(S2_W0_u19_t96_u2, S2_S0_u15), S2_L10_u27p_0);
    S2_S1_pe27 = s2_vx(S2_S0_pe27, S2_L10_v0P20);
    S2_S0_pe28 = s2_vx(s2_vx(S2_W0_u20_u3, S2_S0_u16), S2_L10_u28p_0);
    S2_S1_pe28 = s2_vxn(S2_S0_pe28, S2_L10_P20P21);
    S2_S0_pe29 = s2_vx(S2_W0_u18_u4, S2_S0_u15);
    S2_S1_pe29 = s2_vxn(S2_S0_pe29, S2_L10_v0);

    // Way 1 (streams 2, 3): u15 == w0.u15 AND pe29 == w0.pe29 identically!
    S2_S2_u15 = S2_S0_u15; S2_S3_u15 = S2_S1_u15;
    S2_S2_u16 = s2_vx(S2_W1_pu16, S2_L11_z20_0);
    S2_S3_u16 = s2_vx(S2_S2_u16, S2_L11_P20);
    S2_S2_u17 = s2_vx(S2_W1_pu17, S2_L11_z21_0);
    S2_S3_u17 = s2_vx(S2_S2_u17, S2_L11_P21);
    S2_S2_z14 = s2_vx(S2_W1_pz14, S2_S2_u17);
    S2_S3_z14 = s2_vx(S2_S2_z14, S2_L11_P21);
    S2_S2_pe27 = s2_vx(s2_vx(S2_W1_u19_t96_u2, S2_S2_u15), S2_L11_u27p_0);
    S2_S3_pe27 = s2_vx(S2_S2_pe27, S2_L11_v0P20);
    S2_S2_pe28 = s2_vx(s2_vx(S2_W1_u20_u3, S2_S2_u16), S2_L11_u28p_0);
    S2_S3_pe28 = s2_vxn(S2_S2_pe28, S2_L11_P20P21);
    S2_S2_pe29 = S2_S0_pe29; S2_S3_pe29 = S2_S1_pe29;
}

// Way 2 prep when r18_2 == r18_0 (reuses L1_0 and w0's u15, pe27, pe29!)
ALWAYS_INLINE void s2_prep_w2_streams_reuse(void) {
    S2_S4_u15 = s2_vn(S2_S0_u15); S2_S5_u15 = s2_vn(S2_S1_u15);
    S2_S4_u16 = s2_vx(S2_W2_pu16, S2_L10_z20_0);
    S2_S5_u16 = s2_vx(S2_S4_u16, S2_L10_P20);
    S2_S4_u17 = s2_vx(S2_W2_pu17, S2_L10_z21_0);
    S2_S5_u17 = s2_vx(S2_S4_u17, S2_L10_P21);
    S2_S4_z14 = s2_vx(S2_W0_pz14, S2_S4_u17);
    S2_S5_z14 = s2_vx(S2_S4_z14, S2_L10_P21);
    S2_S4_pe27 = s2_vn(S2_S0_pe27); S2_S5_pe27 = s2_vn(S2_S1_pe27);
    S2_S4_pe28 = s2_vx(s2_vx(S2_W0_u20_u3, S2_S4_u16), S2_L10_u28p_0);
    S2_S5_pe28 = s2_vxn(S2_S4_pe28, S2_L10_P20P21);
    S2_S4_pe29 = s2_vn(S2_S0_pe29); S2_S5_pe29 = s2_vn(S2_S1_pe29);
}

// Way 2 prep when r18_2 != r18_0 (L1_0 freshly recomputed for r18_2)
ALWAYS_INLINE void s2_prep_w2_streams_fresh(void) {
    S2_S4_u15 = s2_vx(S2_W2_pu15, S2_L10_z19_0);
    S2_S5_u15 = s2_vx(S2_S4_u15, S2_L10_v0);
    S2_S4_u16 = s2_vx(S2_W2_pu16, S2_L10_z20_0);
    S2_S5_u16 = s2_vx(S2_S4_u16, S2_L10_P20);
    S2_S4_u17 = s2_vx(S2_W2_pu17, S2_L10_z21_0);
    S2_S5_u17 = s2_vx(S2_S4_u17, S2_L10_P21);
    S2_S4_z14 = s2_vx(S2_W0_pz14, S2_S4_u17);
    S2_S5_z14 = s2_vx(S2_S4_z14, S2_L10_P21);
    S2_S4_pe27 = s2_vx(s2_vx(S2_W0_u19_t96_u2, S2_S4_u15), S2_L10_u27p_0);
    S2_S5_pe27 = s2_vx(S2_S4_pe27, S2_L10_v0P20);
    S2_S4_pe28 = s2_vx(s2_vx(S2_W0_u20_u3, S2_S4_u16), S2_L10_u28p_0);
    S2_S5_pe28 = s2_vxn(S2_S4_pe28, S2_L10_P20P21);
    S2_S4_pe29 = s2_vx(S2_W0_u18_u4, S2_S4_u15);
    S2_S5_pe29 = s2_vxn(S2_S4_pe29, S2_L10_v0);
}

// ----------------------------------------------------------------------------
// 6. Lockstep L2 + L3 + L4:
//    Exact 5 hi10p equations: hi10p[2,5,6,7] == 0 AND hi10p[3] ^ hi10p[4] == 1!
// ----------------------------------------------------------------------------
#define S2_R14_0_INIT(E, O) do { \
    S2_S##E##_c14 = S2_S##E##_z14; \
    S2_S##O##_c14 = s2_vn(S2_S##O##_z14); \
} while (0)
#define S2_R14_1_INIT(E, O) do { \
    S2_S##E##_c14 = s2_vn(S2_S##E##_z14); \
    S2_S##O##_c14 = S2_S##O##_z14; \
} while (0)

#define S2_R15_C0_0(E, O) do { \
    S2_S##E##_z15 = S2_S##E##_u15; \
    S2_S##O##_z15 = s2_vx(S2_S##O##_u15, S2_S##O##_c14); \
    S2_S##O##_c16 = s2_va(S2_S##O##_u15, S2_S##O##_c14); \
} while (0)
#define S2_R15_C0_1(E, O) do { \
    S2_S##E##_z15 = s2_vn(S2_S##E##_u15); S2_S##E##_c16 = S2_S##E##_u15; \
    S2_S##O##_z15 = s2_vxn(S2_S##O##_u15, S2_S##O##_c14); \
    S2_S##O##_c16 = s2_vo(S2_S##O##_u15, S2_S##O##_c14); \
} while (0)
#define S2_R15_C1_1(E, O) do { \
    S2_S##E##_z15 = s2_vxn(S2_S##E##_u15, S2_S##E##_c14); \
    S2_S##E##_c16 = s2_vo(S2_S##E##_u15, S2_S##E##_c14); \
    S2_S##O##_z15 = S2_S##O##_u15; \
} while (0)
#define S2_R15_C1_0(E, O) do { \
    S2_S##E##_z15 = s2_vx(S2_S##E##_u15, S2_S##E##_c14); \
    S2_S##E##_c16 = s2_va(S2_S##E##_u15, S2_S##E##_c14); \
    S2_S##O##_z15 = s2_vn(S2_S##O##_u15); S2_S##O##_c16 = S2_S##O##_u15; \
} while (0)

#define S2_R16_C0_0(E, O) do { \
    S2_S##E##_z16 = S2_S##E##_u16; \
    S2_S##O##_z16 = s2_vx(S2_S##O##_u16, S2_S##O##_c16); \
    S2_S##O##_c17 = s2_va(S2_S##O##_u16, S2_S##O##_c16); \
} while (0)
#define S2_R16_C0_1(E, O) do { \
    S2_S##E##_z16 = s2_vn(S2_S##E##_u16); S2_S##E##_c17 = S2_S##E##_u16; \
    S2_S##O##_z16 = s2_vxn(S2_S##O##_u16, S2_S##O##_c16); \
    S2_S##O##_c17 = s2_vo(S2_S##O##_u16, S2_S##O##_c16); \
} while (0)
#define S2_R16_C1_1(E, O) do { \
    S2_S##E##_z16 = s2_vxn(S2_S##E##_u16, S2_S##E##_c16); \
    S2_S##E##_c17 = s2_vo(S2_S##E##_u16, S2_S##E##_c16); \
    S2_S##O##_z16 = S2_S##O##_u16; \
} while (0)
#define S2_R16_C1_0(E, O) do { \
    S2_S##E##_z16 = s2_vx(S2_S##E##_u16, S2_S##E##_c16); \
    S2_S##E##_c17 = s2_va(S2_S##E##_u16, S2_S##E##_c16); \
    S2_S##O##_z16 = s2_vn(S2_S##O##_u16); S2_S##O##_c17 = S2_S##O##_u16; \
} while (0)
#define S2_R16_VEC_1(S) do { \
    S2_S##S##_z16 = s2_vxn(S2_S##S##_u16, S2_S##S##_c16); \
    S2_S##S##_c17 = s2_vo(S2_S##S##_u16, S2_S##S##_c16); \
} while (0)
#define S2_R16_VEC_0(S) do { \
    S2_S##S##_z16 = s2_vx(S2_S##S##_u16, S2_S##S##_c16); \
    S2_S##S##_c17 = s2_va(S2_S##S##_u16, S2_S##S##_c16); \
} while (0)

#define S2_R17_C0_0(E, O) do { \
    S2_S##E##_z17 = S2_S##E##_u17; S2_S##E##_c18k = S2_VZ; \
    S2_S##O##_z17 = s2_vx(S2_S##O##_u17, S2_S##O##_c17); \
    S2_S##O##_c18k = s2_va(S2_S##O##_u17, S2_S##O##_c17); \
} while (0)
#define S2_R17_C0_1(E, O) do { \
    S2_S##E##_z17 = s2_vn(S2_S##E##_u17); S2_S##E##_c18k = S2_S##E##_u17; \
    S2_S##O##_z17 = s2_vxn(S2_S##O##_u17, S2_S##O##_c17); \
    S2_S##O##_c18k = s2_vo(S2_S##O##_u17, S2_S##O##_c17); \
} while (0)
#define S2_R17_C1_1(E, O) do { \
    S2_S##E##_z17 = s2_vxn(S2_S##E##_u17, S2_S##E##_c17); \
    S2_S##E##_c18k = s2_vo(S2_S##E##_u17, S2_S##E##_c17); \
    S2_S##O##_z17 = S2_S##O##_u17; S2_S##O##_c18k = S2_VO; \
} while (0)
#define S2_R17_C1_0(E, O) do { \
    S2_S##E##_z17 = s2_vx(S2_S##E##_u17, S2_S##E##_c17); \
    S2_S##E##_c18k = s2_va(S2_S##E##_u17, S2_S##E##_c17); \
    S2_S##O##_z17 = s2_vn(S2_S##O##_u17); S2_S##O##_c18k = S2_S##O##_u17; \
} while (0)
#define S2_R17_VEC_1(S) do { \
    S2_S##S##_z17 = s2_vxn(S2_S##S##_u17, S2_S##S##_c17); \
    S2_S##S##_c18k = s2_vo(S2_S##S##_u17, S2_S##S##_c17); \
} while (0)
#define S2_R17_VEC_0(S) do { \
    S2_S##S##_z17 = s2_vx(S2_S##S##_u17, S2_S##S##_c17); \
    S2_S##S##_c18k = s2_va(S2_S##S##_u17, S2_S##S##_c17); \
} while (0)

#define S2_L2_U22_U13(S) do { \
    S2_S##S##_fail = s2_vx(S2_S##S##_c18k, S2_C18_##S); \
    S2_S##S##_u22 = s2_vx(S2_PU22_##S, S2_S##S##_z15); \
    S2_S##S##_u23 = s2_vx(S2_PU23_##S, S2_S##S##_z16); \
    S2_S##S##_u24 = s2_vx(S2_PU24_##S, S2_S##S##_z17); \
    S2_S##S##_u11 = s2_vx(S2_P22T_##S, S2_S##S##_z15); \
    S2_S##S##_u12 = s2_vx(S2_P23T_##S, S2_S##S##_z16); \
    S2_S##S##_u13 = s2_vx(S2_P24T_##S, S2_S##S##_z17); \
} while (0)

#define S2_R11_1(S) do { S2_S##S##_z11 = s2_vxn(S2_S##S##_u11, S2_SC11_##S); S2_S##S##_c12 = s2_vo(S2_S##S##_u11, S2_SC11_##S); } while (0)
#define S2_R11_0(S) do { S2_S##S##_z11 = s2_vx(S2_S##S##_u11, S2_SC11_##S);  S2_S##S##_c12 = s2_va(S2_S##S##_u11, S2_SC11_##S); } while (0)
#define S2_R12_1(S) do { S2_S##S##_z12 = s2_vxn(S2_S##S##_u12, S2_S##S##_c12); S2_S##S##_c13 = s2_vo(S2_S##S##_u12, S2_S##S##_c12); } while (0)
#define S2_R12_0(S) do { S2_S##S##_z12 = s2_vx(S2_S##S##_u12, S2_S##S##_c12);  S2_S##S##_c13 = s2_va(S2_S##S##_u12, S2_S##S##_c12); } while (0)
#define S2_R13_1(S) do { S2_S##S##_z13 = s2_vxn(S2_S##S##_u13, S2_S##S##_c13); S2_S##S##_c14k = s2_vo(S2_S##S##_u13, S2_S##S##_c13); } while (0)
#define S2_R13_0(S) do { S2_S##S##_z13 = s2_vx(S2_S##S##_u13, S2_S##S##_c13);  S2_S##S##_c14k = s2_va(S2_S##S##_u13, S2_S##S##_c13); } while (0)

#define S2_L3_PREP(S) do { \
    S2_T0 = s2_vx(S2_S##S##_u22, S2_S##S##_u23); \
    S2_T1 = s2_vx(S2_S##S##_u23, S2_S##S##_u24); \
    S2_T2 = s2_vx(S2_S##S##_u22, S2_S##S##_u24); \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vx(S2_S##S##_c14k, S2_S##S##_c14)); \
    S2_S##S##_u26 = s2_vx(S2_S##S##_u22, S2_U26P_##S); \
    S2_S##S##_u27 = s2_vx(S2_S##S##_u23, S2_U27P_##S); \
    S2_S##S##_u28 = s2_vx(S2_S##S##_u24, S2_U28P_##S); \
    S2_S##S##_d0 = s2_vx(s2_vx(S2_D0B_##S, S2_S##S##_z15), S2_S##S##_z11); \
    S2_S##S##_d1 = s2_vx(s2_vx(S2_T0, S2_E23_##S), S2_S##S##_z12); \
    S2_S##S##_d2 = s2_vx(s2_vx(S2_T1, S2_E24_##S), S2_S##S##_z13); \
    S2_S##S##_d3 = s2_vx(S2_T2, S2_PE25_##S); \
    S2_S##S##_d4 = s2_vx(s2_vx(S2_T0, S2_PE26_##S), S2_S##S##_z11); \
    S2_S##S##_d5 = s2_vx(s2_vx(S2_T1, S2_S##S##_pe27), S2_S##S##_z12); \
    S2_S##S##_d6 = s2_vx(s2_vx(S2_S##S##_u24, S2_S##S##_pe28), S2_S##S##_z13); \
    S2_S##S##_d7 = s2_vx(S2_S##S##_pe29, S2_S##S##_z11); \
    S2_S##S##_c = S2_C22_##S; \
} while (0)

// L4 bit macros: j=0,1 free; j=2,5,6,7 fixed want1=0; j=3,4 parity hi10p[3]^hi10p[4]==1
#define S2_L4_J0_EQ(S) do { \
    S2_S##S##_br = s2_vx(S2_S##S##_d0, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d0, s2_vx(S2_S##S##_u22, S2_S##S##_c))); \
} while (0)
#define S2_L4_J0_NE(S) do { \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d0, s2_vx(S2_S##S##_u22, S2_S##S##_c))); \
} while (0)

#define S2_L4_J1_VEC1(S) do { \
    S2_T0 = s2_vx(S2_S##S##_d1, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d1, s2_vx(S2_S##S##_u23, S2_S##S##_c))); \
    S2_S##S##_br = s2_va(S2_T0, S2_S##S##_br); \
} while (0)
#define S2_L4_J1_VEC0(S) do { \
    S2_T0 = s2_vx(S2_S##S##_d1, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d1, s2_vx(S2_S##S##_u23, S2_S##S##_c))); \
    S2_S##S##_br = s2_vo(S2_T0, S2_S##S##_br); \
} while (0)
#define S2_L4_J1_CEQ(S) do { \
    S2_S##S##_br = s2_vx(S2_S##S##_d1, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d1, s2_vx(S2_S##S##_u23, S2_S##S##_c))); \
} while (0)
#define S2_L4_J1_CNE(S) do { \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d1, s2_vx(S2_S##S##_u23, S2_S##S##_c))); \
} while (0)

// Fixed want1=0 step for j in {2, 5, 6}
#define S2_L4_FIX0_V1(S, DJ, UJ) do { \
    S2_T0 = s2_vx(S2_S##S##_##DJ, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_##DJ, s2_vx(S2_S##S##_##UJ, S2_S##S##_c))); \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vxn(S2_T0, S2_S##S##_br)); \
} while (0)
#define S2_L4_FIX0_V0(S, DJ, UJ) do { \
    S2_T0 = s2_vx(S2_S##S##_##DJ, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_##DJ, s2_vx(S2_S##S##_##UJ, S2_S##S##_c))); \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vx(S2_T0, S2_S##S##_br)); \
} while (0)
#define S2_L4_FIX0_CR0(S, DJ, UJ) do { \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vx(S2_S##S##_##DJ, S2_S##S##_c)); \
    S2_S##S##_c = s2_va(S2_S##S##_##UJ, S2_S##S##_c); \
} while (0)
#define S2_L4_FIX0_CR1(S, DJ, UJ) do { \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vxn(S2_S##S##_##DJ, S2_S##S##_c)); \
    S2_S##S##_c = s2_vo(S2_S##S##_##UJ, S2_S##S##_c); \
} while (0)

#define S2_L4_J2_V1(S)  S2_L4_FIX0_V1(S, d2, u24)
#define S2_L4_J2_V0(S)  S2_L4_FIX0_V0(S, d2, u24)
#define S2_L4_J2_CR0(S) S2_L4_FIX0_CR0(S, d2, u24)
#define S2_L4_J2_CR1(S) S2_L4_FIX0_CR1(S, d2, u24)

#define S2_L4_J5_V1(S)  S2_L4_FIX0_V1(S, d5, u27)
#define S2_L4_J5_V0(S)  S2_L4_FIX0_V0(S, d5, u27)
#define S2_L4_J5_CR0(S) S2_L4_FIX0_CR0(S, d5, u27)
#define S2_L4_J5_CR1(S) S2_L4_FIX0_CR1(S, d5, u27)

#define S2_L4_J6_V1(S)  S2_L4_FIX0_V1(S, d6, u28)
#define S2_L4_J6_V0(S)  S2_L4_FIX0_V0(S, d6, u28)
#define S2_L4_J6_CR0(S) S2_L4_FIX0_CR0(S, d6, u28)
#define S2_L4_J6_CR1(S) S2_L4_FIX0_CR1(S, d6, u28)

// Exact 5th equation step j=3,4: hi10p[3] ^ hi10p[4] == 1
#define S2_L4_J34_V11(S) do { \
    S2_T0 = s2_vx(S2_S##S##_d3, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d3, s2_vx(S2_U25_##S, S2_S##S##_c))); \
    S2_T1 = s2_vx(S2_S##S##_d4, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d4, s2_vx(S2_S##S##_u26, S2_S##S##_c))); \
    S2_T2 = s2_vo(S2_T0, S2_S##S##_br); \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vxn(S2_T2, S2_T1)); \
} while (0)
#define S2_L4_J34_V10(S) do { \
    S2_T0 = s2_vx(S2_S##S##_d3, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d3, s2_vx(S2_U25_##S, S2_S##S##_c))); \
    S2_T1 = s2_vx(S2_S##S##_d4, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d4, s2_vx(S2_S##S##_u26, S2_S##S##_c))); \
    S2_T2 = s2_vo(S2_T0, S2_S##S##_br); \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vx(S2_T2, S2_T1)); \
    S2_S##S##_br = S2_T1; \
} while (0)
#define S2_L4_J34_V01(S) do { \
    S2_T0 = s2_vx(S2_S##S##_d3, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d3, s2_vx(S2_U25_##S, S2_S##S##_c))); \
    S2_T1 = s2_vx(S2_S##S##_d4, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d4, s2_vx(S2_S##S##_u26, S2_S##S##_c))); \
    S2_T2 = s2_va(S2_T0, S2_S##S##_br); \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vx(S2_T2, S2_T1)); \
    S2_S##S##_br = S2_T1; \
} while (0)
#define S2_L4_J34_V00(S) do { \
    S2_T0 = s2_vx(S2_S##S##_d3, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d3, s2_vx(S2_U25_##S, S2_S##S##_c))); \
    S2_T1 = s2_vx(S2_S##S##_d4, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d4, s2_vx(S2_S##S##_u26, S2_S##S##_c))); \
    S2_T2 = s2_va(S2_T0, S2_S##S##_br); \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vxn(S2_T2, S2_T1)); \
} while (0)
#define S2_L4_J34_CEQ_CH41(S) do { \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d3, s2_vx(S2_U25_##S, S2_S##S##_c))); \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vx(S2_S##S##_d4, S2_S##S##_c)); \
    S2_S##S##_c = s2_va(S2_S##S##_u26, S2_S##S##_c); \
} while (0)
#define S2_L4_J34_CEQ_CH40(S) do { \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d3, s2_vx(S2_U25_##S, S2_S##S##_c))); \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vxn(S2_S##S##_d4, S2_S##S##_c)); \
    S2_S##S##_c = s2_vo(S2_S##S##_u26, S2_S##S##_c); \
} while (0)
#define S2_L4_J34_CNE_EQ(S) do { \
    S2_T0 = s2_vx(S2_S##S##_d3, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d3, s2_vx(S2_U25_##S, S2_S##S##_c))); \
    S2_T1 = s2_vx(S2_S##S##_d4, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d4, s2_vx(S2_S##S##_u26, S2_S##S##_c))); \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vx(S2_T0, S2_T1)); \
    S2_S##S##_br = S2_T1; \
} while (0)
#define S2_L4_J34_CNE_NE(S) do { \
    S2_T0 = s2_vx(S2_S##S##_d3, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d3, s2_vx(S2_U25_##S, S2_S##S##_c))); \
    S2_T1 = s2_vx(S2_S##S##_d4, S2_S##S##_c); \
    S2_S##S##_c = s2_vx(S2_S##S##_c, s2_va(S2_S##S##_d4, s2_vx(S2_S##S##_u26, S2_S##S##_c))); \
    S2_S##S##_fail = s2_vo(S2_S##S##_fail, s2_vxn(S2_T0, S2_T1)); \
} while (0)

// Terminal bit j=7 (fixed want1=0, no carry/borrow update) + final hit = ~fail
#define S2_L4_J7_V1(S) do { \
    S2_T0 = s2_vx(S2_S##S##_d7, S2_S##S##_c); \
    S2_S##S##_hit = s2_vn(s2_vo(S2_S##S##_fail, s2_vxn(S2_T0, S2_S##S##_br))); \
} while (0)
#define S2_L4_J7_V0(S) do { \
    S2_T0 = s2_vx(S2_S##S##_d7, S2_S##S##_c); \
    S2_S##S##_hit = s2_vn(s2_vo(S2_S##S##_fail, s2_vx(S2_T0, S2_S##S##_br))); \
} while (0)
#define S2_L4_J7_CR0(S) do { \
    S2_S##S##_hit = s2_vn(s2_vo(S2_S##S##_fail, s2_vx(S2_S##S##_d7, S2_S##S##_c))); \
} while (0)
#define S2_L4_J7_CR1(S) do { \
    S2_S##S##_hit = s2_vn(s2_vo(S2_S##S##_fail, s2_vxn(S2_S##S##_d7, S2_S##S##_c))); \
} while (0)

// Shared lockstep L2+L3+L4 body generator (reads S2_ARG_RLO22, S2_ARG_CHIP, S2_ARG_B22 -> 0 stack spills!)
#define S2_EVAL_L234_BODY(DO_PAIR, DO_ALL) do { \
    S2_SC_R11 = (u1)((S2_ARG_RLO22 >> 11u) & 1u); \
    S2_SC_R12 = (u1)((S2_ARG_RLO22 >> 12u) & 1u); \
    S2_SC_R13 = (u1)((S2_ARG_RLO22 >> 13u) & 1u); \
    S2_SC_R14 = (u1)((S2_ARG_RLO22 >> 14u) & 1u); \
    S2_SC_R15 = (u1)((S2_ARG_RLO22 >> 15u) & 1u); \
    S2_SC_R16 = (u1)((S2_ARG_RLO22 >> 16u) & 1u); \
    S2_SC_R17 = (u1)((S2_ARG_RLO22 >> 17u) & 1u); \
    \
    \
    if (!S2_SC_R14) { \
        DO_PAIR(S2_R14_0_INIT); \
        if (!S2_SC_R15) { \
            DO_PAIR(S2_R15_C0_0); \
            if (!S2_SC_R16) { \
                DO_PAIR(S2_R16_C0_0); \
                if (S2_SC_R17) { DO_PAIR(S2_R17_C0_1); } else { DO_PAIR(S2_R17_C0_0); } \
            } else { \
                DO_PAIR(S2_R16_C0_1); \
                if (S2_SC_R17) { DO_ALL(S2_R17_VEC_1); } else { DO_ALL(S2_R17_VEC_0); } \
            } \
        } else { \
            DO_PAIR(S2_R15_C0_1); \
            if (S2_SC_R16) { DO_ALL(S2_R16_VEC_1); } else { DO_ALL(S2_R16_VEC_0); } \
            if (S2_SC_R17) { DO_ALL(S2_R17_VEC_1); } else { DO_ALL(S2_R17_VEC_0); } \
        } \
    } else { \
        DO_PAIR(S2_R14_1_INIT); \
        if (S2_SC_R15) { \
            DO_PAIR(S2_R15_C1_1); \
            if (S2_SC_R16) { \
                DO_PAIR(S2_R16_C1_1); \
                if (S2_SC_R17) { DO_PAIR(S2_R17_C1_1); } else { DO_PAIR(S2_R17_C1_0); } \
            } else { \
                DO_PAIR(S2_R16_C1_0); \
                if (S2_SC_R17) { DO_ALL(S2_R17_VEC_1); } else { DO_ALL(S2_R17_VEC_0); } \
            } \
        } else { \
            DO_PAIR(S2_R15_C1_0); \
            if (S2_SC_R16) { DO_ALL(S2_R16_VEC_1); } else { DO_ALL(S2_R16_VEC_0); } \
            if (S2_SC_R17) { DO_ALL(S2_R17_VEC_1); } else { DO_ALL(S2_R17_VEC_0); } \
        } \
    } \
    DO_ALL(S2_L2_U22_U13); \
    \
    if (S2_SC_R11) { DO_ALL(S2_R11_1); } else { DO_ALL(S2_R11_0); } \
    if (S2_SC_R12) { DO_ALL(S2_R12_1); } else { DO_ALL(S2_R12_0); } \
    if (S2_SC_R13) { DO_ALL(S2_R13_1); } else { DO_ALL(S2_R13_0); } \
    DO_ALL(S2_L3_PREP); \
    S2_SC_BRST = (u8)S2_ARG_B22; \
    S2_SC_CH0 = (u1)(S2_ARG_CHIP & 1u); \
    S2_SC_CH1 = (u1)((S2_ARG_CHIP >> 1u) & 1u); \
    S2_SC_CH2 = (u1)((S2_ARG_CHIP >> 2u) & 1u); \
    S2_SC_CH3 = (u1)((S2_ARG_CHIP >> 3u) & 1u); \
    S2_SC_CH4 = (u1)((S2_ARG_CHIP >> 4u) & 1u); \
    S2_SC_CH5 = (u1)((S2_ARG_CHIP >> 5u) & 1u); \
    S2_SC_CH6 = (u1)((S2_ARG_CHIP >> 6u) & 1u); \
    S2_SC_CH7 = (u1)((S2_ARG_CHIP >> 7u) & 1u); \
    \
    \
    if ((u8)S2_SC_CH0 == S2_SC_BRST) { DO_ALL(S2_L4_J0_EQ); S2_SC_BRST = 2u; } \
    else                             { DO_ALL(S2_L4_J0_NE); } \
    \
    if (S2_SC_BRST == 2u) { \
        if (S2_SC_CH1) { DO_ALL(S2_L4_J1_VEC1); } else { DO_ALL(S2_L4_J1_VEC0); } \
    } else { \
        \
        if ((u8)S2_SC_CH1 == S2_SC_BRST) { DO_ALL(S2_L4_J1_CEQ); S2_SC_BRST = 2u; } \
        else                             { DO_ALL(S2_L4_J1_CNE); } \
    } \
    \
    if (S2_SC_BRST == 2u) { \
        if (S2_SC_CH2) { DO_ALL(S2_L4_J2_V1); S2_SC_BRST = 0u; } \
        else           { DO_ALL(S2_L4_J2_V0); } \
    } else { \
        \
        if ((u8)S2_SC_CH2 == S2_SC_BRST) { DO_ALL(S2_L4_J2_CR0); S2_SC_BRST = 0u; } \
        else                             { DO_ALL(S2_L4_J2_CR1); } \
    } \
    \
    if (S2_SC_BRST == 2u) { \
        if (S2_SC_CH3) { \
            if (S2_SC_CH4) { DO_ALL(S2_L4_J34_V11); S2_SC_BRST = 0u; } \
            else           { DO_ALL(S2_L4_J34_V10); } \
        } else { \
            if (S2_SC_CH4) { DO_ALL(S2_L4_J34_V01); } \
            else           { DO_ALL(S2_L4_J34_V00); S2_SC_BRST = 1u; } \
        } \
    } else { \
        \
        if ((u8)S2_SC_CH3 == S2_SC_BRST) { \
            if (S2_SC_CH4) { DO_ALL(S2_L4_J34_CEQ_CH41); S2_SC_BRST = 0u; } \
            else           { DO_ALL(S2_L4_J34_CEQ_CH40); S2_SC_BRST = 1u; } \
        } else { \
            \
            if ((u8)S2_SC_CH4 == S2_SC_BRST) { DO_ALL(S2_L4_J34_CNE_EQ); S2_SC_BRST = 2u; } \
            else                             { DO_ALL(S2_L4_J34_CNE_NE); } \
        } \
    } \
    \
    if (S2_SC_BRST == 2u) { \
        if (S2_SC_CH5) { DO_ALL(S2_L4_J5_V1); S2_SC_BRST = 0u; } \
        else           { DO_ALL(S2_L4_J5_V0); } \
    } else { \
        \
        if ((u8)S2_SC_CH5 == S2_SC_BRST) { DO_ALL(S2_L4_J5_CR0); S2_SC_BRST = 0u; } \
        else                             { DO_ALL(S2_L4_J5_CR1); } \
    } \
    \
    if (S2_SC_BRST == 2u) { \
        if (S2_SC_CH6) { DO_ALL(S2_L4_J6_V1); S2_SC_BRST = 0u; } \
        else           { DO_ALL(S2_L4_J6_V0); } \
    } else { \
        \
        if ((u8)S2_SC_CH6 == S2_SC_BRST) { DO_ALL(S2_L4_J6_CR0); S2_SC_BRST = 0u; } \
        else                             { DO_ALL(S2_L4_J6_CR1); } \
    } \
    \
    if (S2_SC_BRST == 2u) { \
        if (S2_SC_CH7) { DO_ALL(S2_L4_J7_V1); } \
        else           { DO_ALL(S2_L4_J7_V0); } \
    } else { \
        \
        if ((u8)S2_SC_CH7 == S2_SC_BRST) { DO_ALL(S2_L4_J7_CR0); } \
        else                             { DO_ALL(S2_L4_J7_CR1); } \
    } \
} while (0)

#define S2_DO_PW01(M) do { M(0, 1); M(2, 3); } while (0)
#define S2_DO_PW2(M)  do { M(4, 5); } while (0)
#define S2_DO_PALL(M) do { M(0, 1); M(2, 3); M(4, 5); } while (0)
#define S2_DO_4S01(M) do { M(0); M(1); M(2); M(3); } while (0)
#define S2_DO_2S2(M)  do { M(4); M(5); } while (0)
#define S2_DO_6S(M)   do { M(0); M(1); M(2); M(3); M(4); M(5); } while (0)

ALWAYS_INLINE void s2_eval_l234_6s(void) {
    S2_EVAL_L234_BODY(S2_DO_PALL, S2_DO_6S);
}

ALWAYS_INLINE void s2_eval_l234_w01_4s(void) {
    S2_EVAL_L234_BODY(S2_DO_PW01, S2_DO_4S01);
}

ALWAYS_INLINE void s2_eval_l234_w2_2s(void) {
    S2_EVAL_L234_BODY(S2_DO_PW2, S2_DO_2S2);
}

// ----------------------------------------------------------------------------
// 7. 3-Way Core Evaluator (void->void via fixed volatile globals: 0 stack spills!)
//    Inputs: S2_ARG_R0, S2_ARG_R2, S2_ARG_CHIP, S2_ARG_B22_0, S2_ARG_B22_2,
//            S2_U0..10, S2_Z0..10, S2_C11_0
//    Outputs: S2_S0..5_hit
// ----------------------------------------------------------------------------
NOINLINE void s2_eval_3way_core(void) {
    // S2_T0=br9, S2_T1=br10, S2_T2=brz, S2_T3=cu10, S2_T4=cu11, S2_T5=cz10, S2_T6=cz11
    S2_T0 = s2_vn(S2_Z8);
    S2_T1 = s2_van(S2_T0, S2_Z9);
    S2_T2 = s2_van(S2_T1, S2_Z10);

    S2_T3 = s2_va(S2_U8.v, S2_U9.v);
    S2_T4 = s2_va(S2_T3, S2_U10.v);
    S2_T5 = s2_va(S2_Z8, S2_Z9);
    S2_T6 = s2_va(S2_T5, S2_Z10);
    S2_C11_1 = s2_vx(s2_vx(S2_C11_0, S2_T6), S2_T4);

    S2_SC_GE100 = (((u16)(S2_ARG_R0 & 0x7ffu)) >= 0x100u) ? 1u : 0u;
    if (S2_SC_GE100) { S2_C11_2 = s2_vx(S2_C11_0, S2_T2); }
    else             { S2_C11_2 = s2_vxn(S2_C11_0, S2_T2); }

    // Way 0 base context (S2_T7=t74, S2_T8=t85, S2_T9=t96, S2_T10=ps022, S2_T11=t74z8, S2_T12=t85z9)
    S2_W0_u18 = s2_vx(s2_vx(S2_U3.v, S2_U7.v), S2_Z0);
    S2_W0_u19 = s2_vx(s2_vx(S2_U4.v, S2_U8.v), S2_Z1);
    S2_W0_u20 = s2_vx(s2_vx(S2_U5.v, S2_U9.v), S2_Z2);
    S2_W0_u21 = s2_vx(s2_vx(S2_U10.v, S2_U6.v), S2_Z3);
    S2_T7 = s2_vx(S2_U7.v, S2_Z4);
    S2_T8 = s2_vx(S2_U8.v, S2_Z5);
    S2_T9 = s2_vx(S2_U9.v, S2_Z6);
    S2_W0_pu25 = s2_vx(S2_U10.v, S2_Z7);
    S2_W0_pu25n = s2_vn(S2_W0_pu25);
    S2_W0_pu22 = s2_vx(S2_U1.v, S2_W0_u18);
    S2_W0_pu23 = s2_vx(S2_W0_u19, S2_U2.v);
    S2_W0_pu24 = s2_vx(S2_W0_u20, S2_U3.v);
    S2_W0_pu22_t74 = s2_vx(S2_W0_pu22, S2_T7);
    S2_W0_pu23_t85 = s2_vx(S2_W0_pu23, S2_T8);
    S2_W0_pu24_t96 = s2_vx(S2_W0_pu24, S2_T9);
    S2_W0_pc18 = s2_vx(s2_vx(s2_vx(S2_W0_u18, S2_W0_u21), S2_U4.v), S2_W0_pu25);
    S2_W0_pz14 = s2_vx(S2_U0.v, S2_W0_u21);
    S2_T10 = s2_vx(S2_U8.v, S2_W0_pu25);
    S2_W0_d0b = s2_vx(s2_vx(S2_W0_u18, S2_T10), S2_W0_pu22);
    S2_W0_pe25 = s2_vx(s2_vx(S2_W0_pu25, S2_U0.v), S2_Z4);
    S2_W0_u18_t85_u1 = s2_vx(s2_vx(S2_W0_u18, S2_T8), S2_U1.v);
    S2_W0_u19_t96_u2 = s2_vx(s2_vx(S2_W0_u19, S2_T9), S2_U2.v);
    S2_W0_u20_u3 = s2_vx(S2_W0_u20, S2_U3.v);
    S2_W0_u18_u4 = s2_vx(S2_W0_u18, S2_U4.v);
    S2_T11 = s2_vx(S2_T7, S2_Z8);
    S2_T12 = s2_vx(S2_T8, S2_Z9);
    S2_W0_pu15 = s2_vx(S2_T11, S2_U5.v);
    S2_W0_pu16 = s2_vx(S2_T12, S2_U6.v);
    S2_W0_pu17 = s2_vx(s2_vx(S2_T9, S2_U7.v), S2_Z10);
    S2_W0_e23 = s2_vx(s2_vx(S2_T11, S2_W0_u19), S2_U9.v);
    S2_W0_e24 = s2_vx(s2_vx(S2_T12, S2_W0_u20), S2_U10.v);

    // Way 1 deltas (u1 = u0 + 0x100, z1 = z0 + 0x100; S2_T3=cu10, S2_T5=cz10)
    S2_W1_u19 = s2_vn(S2_W0_u19);
    S2_W1_u20 = s2_vx(S2_W0_u20, S2_U8.v);
    S2_W1_u21 = s2_vx(S2_W0_u21, S2_T3);
    S2_W1_pu23 = s2_vn(S2_W0_pu23);
    S2_W1_pu24 = s2_vx(S2_W0_pu24, S2_U8.v);
    S2_W1_pu25 = s2_vx(S2_W0_pu25, S2_T3);
    S2_W1_pu25n = s2_vn(S2_W1_pu25);
    S2_W1_pz14 = s2_vx(S2_W0_pz14, S2_T3);
    S2_W1_d0b = s2_vxn(S2_W0_d0b, S2_T3);
    S2_W1_pe25 = s2_vx(S2_W0_pe25, S2_T3);
    S2_W1_u18_t85_u1 = s2_vn(S2_W0_u18_t85_u1);
    S2_W1_u19_t96_u2 = s2_vxn(S2_W0_u19_t96_u2, S2_U8.v);
    S2_W1_u20_u3 = s2_vx(S2_W0_u20_u3, S2_U8.v);
    S2_W1_pu15 = s2_vn(S2_W0_pu15);
    S2_W1_pu16 = s2_vxn(S2_W0_pu16, S2_Z8);
    S2_W1_pu17 = s2_vx(s2_vx(S2_W0_pu17, S2_U8.v), S2_T5);
    S2_W1_e23 = s2_vx(S2_W0_e23, S2_U8.v);
    S2_T13 = s2_vx(S2_U8.v, S2_Z8);
    S2_W1_e24 = s2_vxn(s2_vx(S2_W0_e24, S2_T13), S2_T3);

    // Way 2 deltas (u2 = u0, z2 = z0 - 0x100; S2_T0=br9, S2_T1=br10)
    S2_W2_pu15 = S2_W1_pu15;
    S2_W2_pu16 = s2_vx(S2_W0_pu16, S2_T0);
    S2_W2_pu17 = s2_vx(S2_W0_pu17, S2_T1);
    S2_W2_e23 = s2_vn(S2_W0_e23);
    S2_W2_e24 = s2_vx(S2_W0_e24, S2_T0);

    S2_SC_R18_0 = (u8)((S2_ARG_R0 >> 18u) & 0xfu);
    S2_ARG_R18 = S2_SC_R18_0;
    s2_l1_fused_01();
    s2_prep_w01_streams();

    if (S2_SC_GE100) {
        // Fast 6-stream lockstep: R2 >> 11 == R0 >> 11 AND b22_2 == b22_0 unconditionally!
        s2_prep_w2_streams_reuse();
        S2_ARG_RLO22 = S2_ARG_R0;
        S2_ARG_B22 = S2_ARG_B22_0;
        s2_eval_l234_6s();
    } else {
        // R0_lo < 0x100: Way 0+1 in 4-stream lockstep on R0, Way 2 in 2-stream lockstep on R2
        S2_ARG_RLO22 = S2_ARG_R0;
        S2_ARG_B22 = S2_ARG_B22_0;
        s2_eval_l234_w01_4s();
        S2_SC_R18_2 = (u8)((S2_ARG_R2 >> 18u) & 0xfu);
        if (S2_SC_R18_0 == S2_SC_R18_2) {
            s2_prep_w2_streams_reuse();
        } else {
            S2_ARG_R18 = S2_SC_R18_2;
            s2_l1_single_w2();
            s2_prep_w2_streams_fresh();
        }
        S2_ARG_RLO22 = S2_ARG_R2;
        S2_ARG_B22 = S2_ARG_B22_2;
        s2_eval_l234_w2_2s();
    }
}

// ----------------------------------------------------------------------------
// 8. Top-Level Entrypoint: stage2_eval_3way_u252_leanbase()
//    Inputs:  S2_IN_CW2, S2_IN_CN2, K4_A2_0..7, K4_A2_10, K4_MF1
//    Outputs: S2_HIT0_0..S2_HIT2_1 (lanes 252..255 guaranteed 0),
//             S2_U0..S2_U10, S2_OUT_R0_G0, S2_OUT_R2_G0
// ----------------------------------------------------------------------------
NOINLINE void stage2_eval_3way_u252_leanbase(void) {
    S2_SC_CN2 = S2_IN_CN2;
    S2_SC_CN2LO = S2_SC_CN2 & 0x3fffffu;
    S2_ARG_R0 = (S2_SC_CN2 - S2_T0_G0) & 0x3fffffu;
    S2_ARG_R2 = (S2_SC_CN2 - S2_T2_G0) & 0x3fffffu;
    S2_ARG_B22_0 = (S2_SC_CN2LO < S2_T0_G0) ? 1u : 0u;
    S2_ARG_B22_2 = (S2_SC_CN2LO < S2_T2_G0) ? 1u : 0u;
    S2_ARG_CHIP = (u16)(((S2_SC_CN2 - 0x00400000u) >> 22u) & 0x3ffu);
    S2_SC_R0LO = (u16)(S2_ARG_R0 & 0x7ffu);
    S2_OUT_R0_G0 = S2_ARG_R0;
    S2_OUT_R2_G0 = S2_ARG_R2;

    s2_compute_unet();

    if ((S2_SC_R0LO >= 4u) && (S2_SC_R0LO < 0x100u || S2_SC_R0LO >= 0x104u)) {
        S2_ARG_RLO = S2_SC_R0LO;
        s2_compute_znet();
        s2_apply_masked_sub4();
        s2_eval_3way_core();
        S2_HIT0_0.v = S2_S0_hit; S2_HIT0_1.v = S2_S1_hit;
        S2_HIT1_0.v = S2_S2_hit; S2_HIT1_1.v = S2_S3_hit;
        S2_HIT2_0.v = S2_S4_hit; S2_HIT2_1.v = S2_S5_hit;
    } else {
        S2_ARG_RLO = S2_SC_R0LO;
        s2_compute_znet();
        s2_eval_3way_core();
        S2_FB_H0_0 = S2_S0_hit; S2_FB_H0_1 = S2_S1_hit;
        S2_FB_H1_0 = S2_S2_hit; S2_FB_H1_1 = S2_S3_hit;
        S2_FB_H2_0 = S2_S4_hit; S2_FB_H2_1 = S2_S5_hit;

        S2_ARG_R0 = (S2_SC_CN2 - S2_T0_G1) & 0x3fffffu;
        S2_ARG_R2 = (S2_SC_CN2 - S2_T2_G1) & 0x3fffffu;
        S2_ARG_B22_0 = (S2_SC_CN2LO < S2_T0_G1) ? 1u : 0u;
        S2_ARG_B22_2 = (S2_SC_CN2LO < S2_T2_G1) ? 1u : 0u;
        S2_ARG_RLO = (u16)(S2_ARG_R0 & 0x7ffu);
        s2_compute_znet();
        s2_eval_3way_core();

        S2_T0 = K4_MF1.v;
        S2_HIT0_0.v = s2_vo(s2_van(S2_FB_H0_0, S2_T0), s2_va(S2_S0_hit, S2_T0));
        S2_HIT0_1.v = s2_vo(s2_van(S2_FB_H0_1, S2_T0), s2_va(S2_S1_hit, S2_T0));
        S2_HIT1_0.v = s2_vo(s2_van(S2_FB_H1_0, S2_T0), s2_va(S2_S2_hit, S2_T0));
        S2_HIT1_1.v = s2_vo(s2_van(S2_FB_H1_1, S2_T0), s2_va(S2_S3_hit, S2_T0));
        S2_HIT2_0.v = s2_vo(s2_van(S2_FB_H2_0, S2_T0), s2_va(S2_S4_hit, S2_T0));
        S2_HIT2_1.v = s2_vo(s2_van(S2_FB_H2_1, S2_T0), s2_va(S2_S5_hit, S2_T0));
    }

    // Explicit 6 x i64_and padding-lane mask: clear lanes 252..255 on ALL 6 output streams!
    S2_HIT0_0.w3 &= S2_PAD_MASK_W3; S2_HIT0_1.w3 &= S2_PAD_MASK_W3;
    S2_HIT1_0.w3 &= S2_PAD_MASK_W3; S2_HIT1_1.w3 &= S2_PAD_MASK_W3;
    S2_HIT2_0.w3 &= S2_PAD_MASK_W3; S2_HIT2_1.w3 &= S2_PAD_MASK_W3;
}


/* ============================================================================
 * 4-COSET GRAY-CODE SUBTRACTORS (F0_0 = 0x211fd776 -> K0 = 0x00847f5d):
 *   C0: BP_XV - 0x00847f5d (24 xor + 23 and)
 *   C1: S15_Y + 0x40       (18 xor + 17 and)
 *   C3: S15_Y + 0x200      (15 xor + 14 and)
 *   C2: S15_Y - 0x40       (18 xor + 17 and)
 * ============================================================================ */
ALWAYS_INLINE void s15_sub_f0_256(void) {
    /* K0 = 0x00847f5d = 0b0_1000_0100_0111_1111_0101_1101 (bits 0..24) */
    u256_v b, x;
#define SUB_K1(I) x = BP_XV_##I.v; S15_Y##I.v = vxn(x, b); b = vd(vn(x), b)
#define SUB_K0(I) x = BP_XV_##I.v; S15_Y##I.v = vx(x, b);  b = va(vn(x), b)
    x = BP_XV_0.v; S15_Y0.v = vn(x); b = vn(x); /* bit 0: K0[0]=1 */
    SUB_K0(1);  SUB_K1(2);  SUB_K1(3);  SUB_K1(4);  SUB_K0(5);  SUB_K1(6);  SUB_K0(7);
    SUB_K1(8);  SUB_K1(9);  SUB_K1(10); SUB_K1(11); SUB_K1(12); SUB_K1(13); SUB_K1(14);
    SUB_K0(15); SUB_K0(16); SUB_K0(17); SUB_K1(18); SUB_K0(19); SUB_K0(20); SUB_K0(21);
    SUB_K0(22); SUB_K1(23);
    S15_Y24.v = vx(BP_XV_24.v, b); /* bit 24: K0[24]=0 */
#undef SUB_K1
#undef SUB_K0
}

ALWAYS_INLINE void s15_add_p64_256(void) {
    u256_v c = S15_Y6.v, x; S15_Y6.v = vn(c);
#define HA_P(I) x = S15_Y##I.v; S15_Y##I.v = vx(x, c); c = va(x, c)
    HA_P(7);  HA_P(8);  HA_P(9);  HA_P(10); HA_P(11); HA_P(12); HA_P(13); HA_P(14); HA_P(15);
    HA_P(16); HA_P(17); HA_P(18); HA_P(19); HA_P(20); HA_P(21); HA_P(22); HA_P(23);
    S15_Y24.v = vx(S15_Y24.v, c);
#undef HA_P
}

ALWAYS_INLINE void s15_add_p512_256(void) {
    u256_v c = S15_Y9.v, x; S15_Y9.v = vn(c);
#define HA_Q(I) x = S15_Y##I.v; S15_Y##I.v = vx(x, c); c = va(x, c)
    HA_Q(10); HA_Q(11); HA_Q(12); HA_Q(13); HA_Q(14); HA_Q(15); HA_Q(16); HA_Q(17);
    HA_Q(18); HA_Q(19); HA_Q(20); HA_Q(21); HA_Q(22); HA_Q(23);
    S15_Y24.v = vx(S15_Y24.v, c);
#undef HA_Q
}

ALWAYS_INLINE void s15_sub_m64_256(void) {
    u256_v b = vn(S15_Y6.v), x; S15_Y6.v = b;
#define HB_M(I) x = S15_Y##I.v; S15_Y##I.v = vx(x, b); b = va(vn(x), b)
    HB_M(7);  HB_M(8);  HB_M(9);  HB_M(10); HB_M(11); HB_M(12); HB_M(13); HB_M(14); HB_M(15);
    HB_M(16); HB_M(17); HB_M(18); HB_M(19); HB_M(20); HB_M(21); HB_M(22); HB_M(23);
    S15_Y24.v = vx(S15_Y24.v, b);
#undef HB_M
}

/* ============================================================================
 * R18 + S18_E_MASK 1-Word Filter (Bit-Identical to Wave-19C kernel_exact_r18_scan)
 * ============================================================================ */
ALWAYS_INLINE u1 r18_s18_ok(u32 w18) {
    u32 t1L = R18_T1B_L + w18, a18L = t1L + R18_T2_L, e18L = S17L_3 + t1L;
    if ((e18L & 0x01153a43u) != 0x00140040u) { return 0u; }
    u32 t1R = R18_T1B_R + w18, a18R = t1R + R18_T2_R, e18R = S17R_3 + t1R;
    if ((a18R - a18L) != 0x80000000u || e18R != e18L) { return 0u; }
    u32 s19_t1L = S17L_6 + S1(e18L) + ch32(e18L, S17L_4, S17L_5) + 0x240ca1ccu;
    u32 s19_t2L = S0(a18L) + maj32(a18L, S17L_0, S17L_1);
    u32 s19_t1R = S17R_6 + S1(e18R) + ch32(e18R, S17R_4, S17R_5) + 0x240ca1ccu;
    u32 s19_t2R = S0(a18R) + maj32(a18R, S17R_0, S17R_1);
    u32 a19L = s19_t1L + s19_t2L, e19L = S17L_2 + s19_t1L;
    u32 a19R = s19_t1R + s19_t2R, e19R = S17R_2 + s19_t1R;
    return (u1)(a1 ( (u1)(a19L == a19R), (u1)((e19R - e19L) == 0xfff00040u) ));
}

/* ============================================================================
 * Verified Good Pair Collision Test (Runs ONLY post-r18_s18_ok, <= CAP_G_R18+1)
 * ============================================================================ */
NOINLINE int test_verified_good_pair(void) {
    load_cv_slot(TV_CVTAG);
    load_cv_b0(TV_CVTAG);
    TV_CV0 = CV_CUR.cv0; TV_CV1 = CV_CUR.cv1; TV_CV2 = CV_CUR.cv2; TV_CV3 = CV_B0_CUR.cv3;
    TV_CV4 = CV_CUR.cv4; TV_CV5 = CV_CUR.cv5; TV_CV6 = CV_B0_CUR.cv6; TV_CV7 = CV_B0_CUR.cv7;
    TV_E0 = TV_A0 + CV_CUR.ce0;
    TV_E1 = TV_A1 + TV_CV2 - S0(TV_A0) - maj32(TV_A0, TV_CV0, TV_CV1);
    TV_E2 = TV_A2 + TV_CV1 - S0(TV_A1) - maj32(TV_A1, TV_A0, TV_CV0);
    TV_E3 = TV_A3 + TV_CV0 - S0(TV_A2) - maj32(TV_A2, TV_A1, TV_A0);
    TV_M0  = TV_E0 - TV_CV3 - TV_CV7 - S1(TV_CV4) - ch32(TV_CV4, TV_CV5, TV_CV6) - 0x428a2f98u;
    TV_M1  = TV_E1 - TV_CV2 - TV_CV6 - S1(TV_E0)  - ch32(TV_E0, TV_CV4, TV_CV5)  - 0x71374491u;
    TV_M2  = TV_E2 - TV_CV1 - TV_CV5 - S1(TV_E1)  - ch32(TV_E1, TV_E0, TV_CV4)   - 0xb5c0fbcfu;
    TV_M3  = TV_E3 - TV_CV0 - TV_CV4 - S1(TV_E2)  - ch32(TV_E2, TV_E1, TV_E0)    - 0xe9b5dba5u;
    TV_M4  = TV_E4 - TV_A0  - TV_E0  - S1(TV_E3)  - ch32(TV_E3, TV_E2, TV_E1)    - 0x3956c25bu;
    TV_M5  = TV_E5 - TV_A1  - TV_E1  - S1(TV_E4)  - ch32(TV_E4, TV_E3, TV_E2)    - 0x59f111f1u;
    TV_M6  = TV_E6 - TV_A2  - TV_E2  - S1(TV_E5)  - ch32(TV_E5, TV_E4, TV_E3)    - 0x923f82a4u;
    TV_M7  = TV_E7 - TV_A3  - TV_E3  - S1(TV_E6)  - ch32(TV_E6, TV_E5, TV_E4)    - 0xab1c5ed5u;
    TV_M9  = CORE_E9  - CORE_A5 - TV_E5 - S1(CORE_E8) - ch32(CORE_E8, TV_E7, TV_E6) - 0x12835b01u;
    TV_M10 = CORE_E10 - CORE_A6 - TV_E6 - S1(CORE_E9) - ch32(CORE_E9, CORE_E8, TV_E7) - 0x243185beu;
    TV_CVW = u256_mk4(pk2(TV_CV0, TV_CV1), pk2(TV_CV2, TV_CV3), pk2(TV_CV4, TV_CV5), pk2(TV_CV6, TV_CV7));
    TV_M07 = u256_mk4(pk2(TV_M0, TV_M1), pk2(TV_M2, TV_M3), pk2(TV_M4, TV_M5), pk2(TV_M6, TV_M7));
    TV_MX8 = u256_mk4(pk2(TV_M8, TV_M9), pk2(TV_M10, TV_M11), pk2(CORE_W12, CORE_W13), pk2(CORE_W14, CORE_W15));
    TV_MY8 = u256_mk4(pk2(TV_M8 + 0x80000000u, TV_M9 + 0xef002000u), pk2(TV_M10 + 0x80000000u, TV_M11 + 0xebfbcaa8u),
                      pk2(CORE_W12 + 0xffdfb000u, CORE_W13), pk2(CORE_W14, CORE_W15));
    C39_VER_CVW = TV_CVW; C39_VER_M07 = TV_M07; C39_VER_M815 = TV_MX8;
    compress39_ver_reg();
    TV_DX = C39_VER_OUT;
    C39_VER_CVW = TV_CVW; C39_VER_M07 = TV_M07; C39_VER_M815 = TV_MY8;
    compress39_ver_reg();
    TV_DY = C39_VER_OUT;
    TV_HIT = (u1)(a1(a1((u1)(TV_DX.w0 == TV_DY.w0), (u1)(TV_DX.w1 == TV_DY.w1)),
                     a1((u1)(TV_DX.w2 == TV_DY.w2), (u1)(TV_DX.w3 == TV_DY.w3))));
    if (TV_HIT) {
        OUTBUF_0 = CV_B0_CUR.b0_lo; OUTBUF_1 = CV_B0_CUR.b0_hi; OUTBUF_2 = TV_M07; OUTBUF_3 = TV_MX8;
        OUTBUF_4 = CV_B0_CUR.b0_lo; OUTBUF_5 = CV_B0_CUR.b0_hi; OUTBUF_6 = TV_M07; OUTBUF_7 = TV_MY8;
        return FOUND;
    }
    return 0;
}

/* ============================================================================
 * STAGE-3: Zero-Table Closed-Form Bit-Prefix Pruned e7 (u8/u16 narrow early levels!)
 * ============================================================================ */
ALWAYS_INLINE u8  ch8(u8 x, u8 y, u8 z)     { return xor8(and8(x, y), and8((u8)(~x), z)); }
ALWAYS_INLINE u8  maj8(u8 x, u8 y, u8 z)    { return xor8(xor8(and8(x, y), and8(x, z)), and8(y, z)); }
ALWAYS_INLINE u16 ch16(u16 x, u16 y, u16 z) { return xor16(and16(x, y), and16((u16)(~x), z)); }
ALWAYS_INLINE u16 maj16(u16 x, u16 y, u16 z){ return xor16(xor16(and16(x, y), and16(x, z)), and16(y, z)); }

ALWAYS_INLINE u1 s3_pfx4_ok(u8 e7_lo) {
    u8 a3 = sub8(e7_lo, (u8)E7_BASE);
    u8 e6 = add8(sub8((u8)C_E6_BASE, maj8((u8)CORE_A5, (u8)CORE_A4, a3)), (u8)S3_A2);
    u8 df = sub8(maj8((u8)CORE_A4, a3, (u8)S3_A2), ch8((u8)CORE_E8, e7_lo, e6));
    return (u1)(and8(xor8(df, (u8)S3_FIB), 0xfu) == 0u);
}

ALWAYS_INLINE u1 s3_pfx10_ok(u16 e7_lo) {
    u16 a3 = sub16(e7_lo, (u16)E7_BASE);
    u16 e6 = add16(sub16((u16)C_E6_BASE, maj16((u16)CORE_A5, (u16)CORE_A4, a3)), (u16)S3_A2);
    u16 df = sub16(maj16((u16)CORE_A4, a3, (u16)S3_A2), ch16((u16)CORE_E8, e7_lo, e6));
    return (u1)(and16(xor16(df, (u16)S3_FIB), 0x3ffu) == 0u);
}

ALWAYS_INLINE u1 s3_pfx_ok(u32 e7, u32 mask) {
    u32 a3 = e7 - E7_BASE;
    u32 e6 = C_E6_BASE - maj32(CORE_A5, CORE_A4, a3) + S3_A2;
    return (u1)((((maj32(CORE_A4, a3, S3_A2) - ch32(CORE_E8, e7, e6)) ^ S3_FIB) & mask) == 0u);
}

NOINLINE int stage3_check_y(void) {
    S3_KAP = S3_CN2 - (s0(S3_Y) - S3_Y);
    S3_A2  = S3_Y - S3_CW2;
    u32 hi_off = ((S3_KAP >> 30u) & 1u) ? 0x61b4u : 0x81b4u;
    u32 hi_base = (((S3_KAP >> 16u) + hi_off) & 0xffffu) << 16u;
    u1 b4 = (u1)((S3_KAP >> 4u) & 1u), b8 = (u1)((S3_KAP >> 8u) & 1u);
    S3_BASE = hi_base | (0xca0au - select32(b8, 0x100u, 0u) - select32(b4, 3u, 0u));
    S3_D0_3 = select32(b4, 7u, 3u);
    S3_BEST_TR = 0u;

#define S3_INC_NODE do { if (CNT_S3_NODE >= CAP_S3_NODE) { return CAP_ABORT; } CNT_S3_NODE++; } while (0)

    for (S3_I0 = 0u; S3_I0 < 4u; S3_I0++) {
        u8 d0_8 = select8((u1)(S3_I0 == 3u), (u8)S3_D0_3, S3_I0);
        if (!s3_pfx4_ok(add8((u8)S3_BASE, d0_8))) { continue; }
        S3_E0 = S3_BASE + (u32)d0_8;
        for (S3_I4 = 0u; S3_I4 < 2u; S3_I4++) {
            if (CNT_S3_L1 >= CAP_S3_L1) { return CAP_ABORT; }
            CNT_S3_L1++;
            u16 e4_16 = add16((u16)S3_E0, select16((u1)S3_I4, 0x10u, 0u));
            if (!s3_pfx10_ok(e4_16)) { continue; }
            S3_E4 = S3_E0 + select32((u1)S3_I4, 0x10u, 0u);
            for (S3_I10 = 0u; S3_I10 < 2u; S3_I10++) {
                S3_E10 = S3_E4 + select32((u1)S3_I10, 0x400u, 0u);
                S3_INC_NODE; if (!s3_pfx_ok(S3_E10, 0x7ffffu)) { continue; }
                for (S3_I19 = 0u; S3_I19 < 2u; S3_I19++) {
                    S3_E19 = S3_E10 + select32((u1)S3_I19, 0x00080000u, 0u);
                    S3_INC_NODE; if (!s3_pfx_ok(S3_E19, 0x1fffffu)) { continue; }
                    for (S3_I21 = 0u; S3_I21 < 2u; S3_I21++) {
                        S3_E21 = S3_E19 + select32((u1)S3_I21, 0x00200000u, 0u);
                        S3_INC_NODE; if (!s3_pfx_ok(S3_E21, 0x07ffffffu)) { continue; }
                        for (S3_I27 = 0u; S3_I27 < 2u; S3_I27++) {
                            S3_E27 = S3_E21 + select32((u1)S3_I27, 0x08000000u, 0u);
                            S3_INC_NODE; if (!s3_pfx_ok(S3_E27, 0x3fffffffu)) { continue; }
                            for (S3_I30 = 0u; S3_I30 < 2u; S3_I30++) {
                                S3_INC_NODE;
                                S3_E7 = S3_E27 + select32((u1)S3_I30, 0x40000000u, 0u);
                                S3_A3 = S3_E7 - E7_BASE;
                                S3_E6 = C_E6_BASE - maj32(CORE_A5, CORE_A4, S3_A3) + S3_A2;
                                if ((((S3_E6 ^ S3_E7) >> 31u) & 1u) != 0u) { continue; }
                                if ((maj32(CORE_A4, S3_A3, S3_A2) - ch32(CORE_E8, S3_E7, S3_E6)) != S3_FIB) { continue; }
                                if (CNT_S3_F8 >= CAP_S3_F8) { return CAP_ABORT; }
                                CNT_S3_F8++;
                                S3_E4V = S3_A0S + CORE_A4 - S0(S3_A3) - maj32(S3_A3, S3_A2, S3_A1);
                                S3_E5V = S3_A1 + CORE_A5 - S0(CORE_A4) - maj32(CORE_A4, S3_A3, S3_A2);
                                S3_W8  = CORE_E8 - CORE_A4 - S3_E4V - S1(S3_E7) - ch32(S3_E7, S3_E6, S3_E5V) - 0xd807aa98u;
                                if (!f8_ok(S3_W8)) { continue; }
                                S3_W11 = C_W11 - S3_E7;
                                u8 tr = f11_tier(S3_W11);
                                if (S3_BEST_TR == 0u || tr < S3_BEST_TR) {
                                    S3_BEST_TR = tr;
                                    S3_B_E7 = S3_E7; S3_B_A3 = S3_A3; S3_B_E6 = S3_E6;
                                    S3_B_E4 = S3_E4V; S3_B_E5 = S3_E5V; S3_B_W8 = S3_W8; S3_B_W11 = S3_W11;
                                    if (S3_BEST_TR == 1u) { goto s3_emit; }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
s3_emit:
#undef S3_INC_NODE
    if (S3_BEST_TR != 0u) {
        if (S3_BEST_TR == 1u) {
            if (CNT_G1 >= CAP_G1) { return CAP_ABORT; }
            CNT_G1++;
        } else if (S3_BEST_TR == 2u) {
            if (CNT_G2 >= CAP_G2) { return CAP_ABORT; }
            CNT_G2++;
        } else {
            if (CNT_G3 >= CAP_G3) { return CAP_ABORT; }
            CNT_G3++;
        }
        set_cv_done(S3_CVTAG);
        HTC_DONE = 1u;
        /* Reconstruct W_18 = s1(G16) + W_11 + s0(W_3) + W_2 (= S3_Y) and check exact R18+S18_E_MASK! */
        load_cv_slot(S3_CVTAG);
        u32 e0 = S3_A0S + CV_CUR.ce0;
        u32 e1 = S3_A1 + CV_CUR.cv2 - S0(S3_A0S) - maj32(S3_A0S, CV_CUR.cv0, CV_CUR.cv1);
        u32 e2 = S3_A2 + CV_CUR.cv1 - S0(S3_A1)  - maj32(S3_A1, S3_A0S, CV_CUR.cv0);
        u32 e3 = S3_B_A3 + CV_CUR.cv0 - S0(S3_A2) - maj32(S3_A2, S3_A1, S3_A0S);
        u32 w3 = e3 - CV_CUR.cv0 - CV_CUR.cv4 - S1(e2) - ch32(e2, e1, e0) - 0xe9b5dba5u;
        u32 w18 = s1(CORE_G16) + S3_B_W11 + s0(w3) + S3_Y;
        if (r18_s18_ok(w18)) {
            if (CNT_G_R18 >= CAP_G_R18) { return CAP_ABORT; }
            CNT_G_R18++;
            TV_CVTAG = S3_CVTAG;
            TV_A0 = S3_A0S; TV_A1 = S3_A1; TV_A2 = S3_A2; TV_A3 = S3_B_A3;
            TV_E4 = S3_B_E4; TV_E5 = S3_B_E5; TV_E6 = S3_B_E6; TV_E7 = S3_B_E7;
            TV_M8 = S3_B_W8; TV_M11 = S3_B_W11;
            return test_verified_good_pair();
        }
    }
    return 0;
}

/* ============================================================================
 * STAGE-2 STREAM DRAIN: Quarter-Limb pick16_b (10 planes) + Scalar reconstruct_y + 3-bit f10_ok
 * ============================================================================ */
ALWAYS_INLINE void scalar_reconstruct_y(u16 a2_lo, u32 r_lo22, u1 u14) {
    SRY_ULO = and16(add16(a2_lo, (u16)(S3_CW2 & 0x7ffu)), 0x7ffu);
    SRY_ZF  = add16(SRY_ULO, (u16)(r_lo22 & 0x7ffu));
    SRY_ZLO = and16(SRY_ZF, 0x7ffu);
    SRY_C11 = (u1)((SRY_ZF >> 11u) & 1u);
    SRY_B0  = (u1)((SRY_ULO >> 0u)  & 1u); SRY_B1  = (u1)((SRY_ULO >> 1u)  & 1u);
    SRY_B2  = (u1)((SRY_ULO >> 2u)  & 1u); SRY_B3  = (u1)((SRY_ULO >> 3u)  & 1u);
    SRY_B4  = (u1)((SRY_ULO >> 4u)  & 1u); SRY_B5  = (u1)((SRY_ULO >> 5u)  & 1u);
    SRY_B6  = (u1)((SRY_ULO >> 6u)  & 1u); SRY_B7  = (u1)((SRY_ULO >> 7u)  & 1u);
    SRY_B8  = (u1)((SRY_ULO >> 8u)  & 1u); SRY_B9  = (u1)((SRY_ULO >> 9u)  & 1u);
    SRY_B10 = (u1)((SRY_ULO >> 10u) & 1u);
    SRY_Z0  = (u1)((SRY_ZLO >> 0u)  & 1u); SRY_Z1  = (u1)((SRY_ZLO >> 1u)  & 1u);
    SRY_Z2  = (u1)((SRY_ZLO >> 2u)  & 1u); SRY_Z3  = (u1)((SRY_ZLO >> 3u)  & 1u);
    SRY_Z4  = (u1)((SRY_ZLO >> 4u)  & 1u); SRY_Z5  = (u1)((SRY_ZLO >> 5u)  & 1u);
    SRY_Z6  = (u1)((SRY_ZLO >> 6u)  & 1u); SRY_Z7  = (u1)((SRY_ZLO >> 7u)  & 1u);
    SRY_Z8  = (u1)((SRY_ZLO >> 8u)  & 1u); SRY_Z9  = (u1)((SRY_ZLO >> 9u)  & 1u);
    SRY_Z10 = (u1)((SRY_ZLO >> 10u) & 1u);
    SRY_R11 = (u1)((r_lo22 >> 11u) & 1u); SRY_R12 = (u1)((r_lo22 >> 12u) & 1u); SRY_R13 = (u1)((r_lo22 >> 13u) & 1u);
    SRY_R14 = (u1)((r_lo22 >> 14u) & 1u); SRY_R15 = (u1)((r_lo22 >> 15u) & 1u); SRY_R16 = (u1)((r_lo22 >> 16u) & 1u);
    SRY_R17 = (u1)((r_lo22 >> 17u) & 1u); SRY_R18 = (u1)((r_lo22 >> 18u) & 1u); SRY_R19 = (u1)((r_lo22 >> 19u) & 1u);
    SRY_R20 = (u1)((r_lo22 >> 20u) & 1u); SRY_R21 = (u1)((r_lo22 >> 21u) & 1u);

    SRY_B18 = x1(x1(SRY_B3, SRY_B7), SRY_Z0);
    SRY_B19 = x1(x1(SRY_B4, SRY_B8), SRY_Z1);
    SRY_B20 = x1(x1(SRY_B5, SRY_B9), SRY_Z2);
    SRY_B21 = x1(x1(SRY_B6, SRY_B10), SRY_Z3);
    SRY_B14 = u14;
    SRY_B25 = x1(x1(SRY_B10, SRY_Z7), SRY_B14);

    SRY_Z18 = x1(x1(SRY_B25, SRY_B4), SRY_B21);
    SRY_C18 = x1(x1(SRY_Z18, SRY_B18), SRY_R18);
    SRY_C19 = o1(a1(SRY_B18, SRY_R18), a1(SRY_C18, x1(SRY_B18, SRY_R18)));
    SRY_Z19 = x1(x1(SRY_B19, SRY_R19), SRY_C19);
    SRY_C20 = o1(a1(SRY_B19, SRY_R19), a1(SRY_C19, x1(SRY_B19, SRY_R19)));
    SRY_Z20 = x1(x1(SRY_B20, SRY_R20), SRY_C20);
    SRY_C21 = o1(a1(SRY_B20, SRY_R20), a1(SRY_C20, x1(SRY_B20, SRY_R20)));
    SRY_Z21 = x1(x1(SRY_B21, SRY_R21), SRY_C21);

    SRY_B15 = x1(x1(x1(SRY_B5, SRY_B7), x1(SRY_Z4, SRY_Z8)), SRY_Z19);
    SRY_B16 = x1(x1(x1(SRY_B6, SRY_B8), x1(SRY_Z5, SRY_Z9)), SRY_Z20);
    SRY_B17 = x1(x1(x1(SRY_B7, SRY_B9), x1(SRY_Z6, SRY_Z10)), SRY_Z21);

    SRY_Z14 = x1(x1(SRY_B21, SRY_B0), SRY_B17);
    SRY_C14 = x1(x1(SRY_Z14, SRY_B14), SRY_R14);
    SRY_C15 = o1(a1(SRY_B14, SRY_R14), a1(SRY_C14, x1(SRY_B14, SRY_R14)));
    SRY_Z15 = x1(x1(SRY_B15, SRY_R15), SRY_C15);
    SRY_C16 = o1(a1(SRY_B15, SRY_R15), a1(SRY_C15, x1(SRY_B15, SRY_R15)));
    SRY_Z16 = x1(x1(SRY_B16, SRY_R16), SRY_C16);
    SRY_C17 = o1(a1(SRY_B16, SRY_R16), a1(SRY_C16, x1(SRY_B16, SRY_R16)));
    SRY_Z17 = x1(x1(SRY_B17, SRY_R17), SRY_C17);

    SRY_B22 = x1(x1(SRY_B1, SRY_B18), SRY_Z15);
    SRY_B23 = x1(x1(SRY_B2, SRY_B19), SRY_Z16);
    SRY_B24 = x1(x1(SRY_B3, SRY_B20), SRY_Z17);
    SRY_B11 = x1(x1(SRY_B22, SRY_B7), SRY_Z4);
    SRY_B12 = x1(x1(SRY_B23, SRY_B8), SRY_Z5);
    SRY_B13 = x1(x1(SRY_B24, SRY_B9), SRY_Z6);

    SRY_Z11 = x1(x1(SRY_B11, SRY_R11), SRY_C11);
    SRY_C12 = o1(a1(SRY_B11, SRY_R11), a1(SRY_C11, x1(SRY_B11, SRY_R11)));
    SRY_Z12 = x1(x1(SRY_B12, SRY_R12), SRY_C12);
    SRY_C13 = o1(a1(SRY_B12, SRY_R12), a1(SRY_C12, x1(SRY_B12, SRY_R12)));
    SRY_Z13 = x1(x1(SRY_B13, SRY_R13), SRY_C13);

    SRY_B26 = x1(x1(SRY_B22, SRY_B5), SRY_Z19);
    SRY_B27 = x1(x1(SRY_B23, SRY_B6), SRY_Z20);
    SRY_B28 = x1(x1(SRY_B24, SRY_B7), SRY_Z21);
    SRY_B29 = x1(x1(SRY_B18, SRY_B14), SRY_Z11);
    SRY_B30 = x1(x1(SRY_B19, SRY_B15), SRY_Z12);
    SRY_B31 = x1(x1(SRY_B20, SRY_B16), SRY_Z13);

    PACK8_SEQ(PK_Y0, SRY_B0,  SRY_B1,  SRY_B2,  SRY_B3,  SRY_B4,  SRY_B5,  SRY_B6,  SRY_B7);
    PACK8_SEQ(PK_Y1, SRY_B8,  SRY_B9,  SRY_B10, SRY_B11, SRY_B12, SRY_B13, SRY_B14, SRY_B15);
    PACK8_SEQ(PK_Y2, SRY_B16, SRY_B17, SRY_B18, SRY_B19, SRY_B20, SRY_B21, SRY_B22, SRY_B23);
    PACK8_SEQ(PK_Y3, SRY_B24, SRY_B25, SRY_B26, SRY_B27, SRY_B28, SRY_B29, SRY_B30, SRY_B31);
    PK_H0 = or16((u16)PK_Y0, (u16)((u16)PK_Y1 << 8u));
    PK_H1 = or16((u16)PK_Y2, (u16)((u16)PK_Y3 << 8u));
    SRY_OUT = (u32)PK_H0 | ((u32)PK_H1 << 16u);
}

#define DRAIN_S2_Q16(W, SH) do { \
    S2S_HQ = (u16)((S2S_HM >> (SH)) & 0xffffULL); \
    if (S2S_HQ != 0u) { \
        S2S_QA0  = (u16)((K4_A2_0.W  >> (SH)) & 0xffffULL); S2S_QA1  = (u16)((K4_A2_1.W  >> (SH)) & 0xffffULL); \
        S2S_QA2  = (u16)((K4_A2_2.W  >> (SH)) & 0xffffULL); S2S_QA3  = (u16)((K4_A2_3.W  >> (SH)) & 0xffffULL); \
        S2S_QA4  = (u16)((K4_A2_4.W  >> (SH)) & 0xffffULL); S2S_QA5  = (u16)((K4_A2_5.W  >> (SH)) & 0xffffULL); \
        S2S_QA6  = (u16)((K4_A2_6.W  >> (SH)) & 0xffffULL); S2S_QA7  = (u16)((K4_A2_7.W  >> (SH)) & 0xffffULL); \
        S2S_QA10 = (u16)((K4_A2_10.W >> (SH)) & 0xffffULL); S2S_QMF1 = (u16)((K4_MF1.W   >> (SH)) & 0xffffULL); \
        while (S2S_HQ != 0u) { \
            S2S_L4 = ctz16(S2S_HQ); S2S_HQ = and16(S2S_HQ, sub16(S2S_HQ, 1u)); \
            if (CNT_S2Y >= CAP_S2Y) { return CAP_ABORT; } \
            CNT_S2Y++; \
            S2S_L4B0 = (u1)(S2S_L4 & 1u); S2S_L4B1 = (u1)((S2S_L4 >> 1u) & 1u); \
            S2S_L4B2 = (u1)((S2S_L4 >> 2u) & 1u); S2S_L4B3 = (u1)((S2S_L4 >> 3u) & 1u); \
            PACK8_SEQ(PK_Y0, \
                pick16_b(S2S_QA0, S2S_L4B0, S2S_L4B1, S2S_L4B2, S2S_L4B3), \
                pick16_b(S2S_QA1, S2S_L4B0, S2S_L4B1, S2S_L4B2, S2S_L4B3), \
                pick16_b(S2S_QA2, S2S_L4B0, S2S_L4B1, S2S_L4B2, S2S_L4B3), \
                pick16_b(S2S_QA3, S2S_L4B0, S2S_L4B1, S2S_L4B2, S2S_L4B3), \
                pick16_b(S2S_QA4, S2S_L4B0, S2S_L4B1, S2S_L4B2, S2S_L4B3), \
                pick16_b(S2S_QA5, S2S_L4B0, S2S_L4B1, S2S_L4B2, S2S_L4B3), \
                pick16_b(S2S_QA6, S2S_L4B0, S2S_L4B1, S2S_L4B2, S2S_L4B3), \
                pick16_b(S2S_QA7, S2S_L4B0, S2S_L4B1, S2S_L4B2, S2S_L4B3)); \
            PK_Y1 = or8((u8)S2S_WAY1, \
                        (u8)((u8)pick16_b(S2S_QA10, S2S_L4B0, S2S_L4B1, S2S_L4B2, S2S_L4B3) << 2u)); \
            S2S_A2LO = or16((u16)PK_Y0, (u16)((u16)PK_Y1 << 8u)); \
            S2S_F1 = pick16_b(S2S_QMF1, S2S_L4B0, S2S_L4B1, S2S_L4B2, S2S_L4B3); \
            SRY_RLO = select32(S2S_F1, S2S_RG1, S2S_RG0); \
            scalar_reconstruct_y(S2S_A2LO, SRY_RLO, S2S_U14); \
            S2S_W10 = S3_CN2CW2 - s0(SRY_OUT); \
            if (f10_ok(S2S_W10)) { \
                if (CNT_F10_HIT >= CAP_F10_HIT) { return CAP_ABORT; } \
                CNT_F10_HIT++; \
                S3_Y = SRY_OUT; \
                S2S_RC = stage3_check_y(); \
                if (S2S_RC != 0 || HTC_DONE) { return S2S_RC; } \
            } \
        } \
    } \
} while (0)

NOINLINE int process_s2_stream_v20(void) {
    if (CNT_S2_STR >= CAP_S2_STR) { return CAP_ABORT; }
    CNT_S2_STR++;
    if (S2S_HMASK.w0 != 0ULL) {
        if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT; }
        CNT_S2_LIMB++; S2S_HM = S2S_HMASK.w0;
        DRAIN_S2_Q16(w0, 0u); DRAIN_S2_Q16(w0, 16u); DRAIN_S2_Q16(w0, 32u); DRAIN_S2_Q16(w0, 48u);
    }
    if (S2S_HMASK.w1 != 0ULL) {
        if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT; }
        CNT_S2_LIMB++; S2S_HM = S2S_HMASK.w1;
        DRAIN_S2_Q16(w1, 0u); DRAIN_S2_Q16(w1, 16u); DRAIN_S2_Q16(w1, 32u); DRAIN_S2_Q16(w1, 48u);
    }
    if (S2S_HMASK.w2 != 0ULL) {
        if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT; }
        CNT_S2_LIMB++; S2S_HM = S2S_HMASK.w2;
        DRAIN_S2_Q16(w2, 0u); DRAIN_S2_Q16(w2, 16u); DRAIN_S2_Q16(w2, 32u); DRAIN_S2_Q16(w2, 48u);
    }
    if (S2S_HMASK.w3 != 0ULL) {
        if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT; }
        CNT_S2_LIMB++; S2S_HM = S2S_HMASK.w3;
        DRAIN_S2_Q16(w3, 0u); DRAIN_S2_Q16(w3, 16u); DRAIN_S2_Q16(w3, 32u); DRAIN_S2_Q16(w3, 48u);
    }
    return 0;
}
#undef DRAIN_S2_Q16

#define U256_NZ_G(G) ((u1)(or64(or64((G).w0, (G).w1), or64((G).w2, (G).w3)) != 0ULL))
#define CALL_S2P(HM, W1, U14, RG0, RG1) do { \
    if (U256_NZ_G(HM)) { \
        S2S_HMASK.v = (HM).v; S2S_WAY1 = (W1); S2S_U14 = (U14); S2S_RG0 = (RG0); S2S_RG1 = (RG1); \
        HTC_RC = process_s2_stream_v20(); \
        if (HTC_RC != 0 || HTC_DONE) { return HTC_RC; } \
    } \
} while (0)

/* ============================================================================
 * HANDLE TRUE CLAW: Exact F_9(W_9) BEFORE load_cv_slot + 6-Stream 3-Way u252
 * ============================================================================ */
ALWAYS_INLINE u32 pat_wire_11a(u16 idx) {
    /* idx[0..6]=lane[0..6], idx[7..9]=blk[0..2], idx[10]=a31 */
    u32 lane = (u32)(idx & 0x7fu);
    u32 blk  = (u32)((idx >> 7u) & 7u);
    u32 a31  = (u32)((idx >> 10u) & 1u);
    return 0x7ffc1c0fu | (blk << 4u) | ((lane & 7u) << 7u) | (((lane >> 3u) & 0xfu) << 14u) | (a31 << 31u);
}

NOINLINE int handle_true_claw(void) {
    if (CNT_S15_D19 >= CAP_S15_D19) { return CAP_ABORT; }
    CNT_S15_D19++;
    HTC_F0 = DL_F0;
    DL_CVSL = (u8)((DL_C0 & 1ULL) | ((DL_C1 & 1ULL) << 1u) | ((DL_C2 & 1ULL) << 2u) | ((DL_C3 & 1ULL) << 3u));
    HTC_CVTAG = sub8(DL_CVACTM1, DL_CVSL);
    if (get_cv_done(HTC_CVTAG)) { return 0; }
    PACK8_SEQ(PK_Y0, (u1)(DL_A0&1ULL), (u1)(DL_A1&1ULL), (u1)(DL_A2&1ULL), (u1)(DL_A3&1ULL),
                     (u1)(DL_A4&1ULL), (u1)(DL_A5&1ULL), (u1)(DL_A6&1ULL), (u1)(DL_A7&1ULL));
    PK_Y1 = (u8)(DL_A8 & 1ULL);
    PK_Y1 = or8(PK_Y1, (u8)((u8)(DL_A9 & 1ULL) << 1u));
    PK_Y1 = or8(PK_Y1, (u8)((u8)(DL_A10 & 1ULL) << 2u));
    HTC_A0IDX = or16((u16)PK_Y0, (u16)((u16)PK_Y1 << 8u));
    HTC_A   = pat_wire_11a(HTC_A0IDX);
    HTC_W9  = HTC_A - s0(RU5_U);
    if (!f9_ok(HTC_W9)) { return 0; }
    load_cv_slot(HTC_CVTAG);
    HTC_A0S = CV_CUR.c9 - HTC_A;
    HTC_E0S = HTC_A0S + CV_CUR.ce0;
    HTC_S0A = S0(HTC_A0S); HTC_MJA = maj32(HTC_A0S, CV_CUR.cv0, CV_CUR.cv1);
    HTC_S1E = S1(HTC_E0S); HTC_CHE = ch32(HTC_E0S, CV_CUR.cv4, CV_CUR.cv5);
    HTC_XV  = CV_CUR.cx0 + HTC_S0A + HTC_MJA + HTC_S1E + HTC_CHE - HTC_A0S;
    HTC_X32 = HTC_XV - HTC_F0;
    HTC_DF32 = (s0(RU5_U) - RU5_U) - HTC_X32;
    if ((HTC_DF32 & 0x7fffffffu) != 0u) { return 0; }
    if (CNT_CLAW >= CAP_CLAW) { return CAP_ABORT; }
    CNT_CLAW++;
    HTC_DONE = 0u;
    HTC_FIB = HTC_F0 - HTC_DF32;
    HTC_A1  = RU5_U + CV_CUR.ch0 + HTC_S0A + HTC_MJA + HTC_S1E + HTC_CHE;
    HTC_E1  = CV_CUR.cv2 + HTC_A1 - HTC_S0A - HTC_MJA;
    HTC_CW2 = 0u - S0(HTC_A1) - maj32(HTC_A1, HTC_A0S, CV_CUR.cv0) - CV_CUR.cv5
                 - S1(HTC_E1) - ch32(HTC_E1, HTC_E0S, CV_CUR.cv4) - 0xb5c0fbcfu;
    S3_CN2CW2 = S0_G17_W15 - RU5_U;
    HTC_CN2   = S3_CN2CW2 - HTC_CW2;
    HTC_R0LO  = (HTC_CN2 - S2_T0_G0) & 0x7ffu;
    if (HTC_R0LO < 4u || (HTC_R0LO >= 0x100u && HTC_R0LO < 0x104u)) {
        if (CNT_S2_FB >= CAP_S2_FB) { return CAP_ABORT; }
        CNT_S2_FB++;
    } else if (HTC_R0LO < 0x100u) {
        if (CNT_S2_MID >= CAP_S2_MID) { return CAP_ABORT; }
        CNT_S2_MID++;
    }
    S2_IN_CW2 = HTC_CW2; S2_IN_CN2 = HTC_CN2;
    stage2_eval_3way_u252_leanbase();
    HTC_R0_G1 = (S2_OUT_R0_G0 - 4u) & 0x3fffffu;
    HTC_R2_G1 = (S2_OUT_R2_G0 - 4u) & 0x3fffffu;
    S3_CW2 = HTC_CW2; S3_CN2 = HTC_CN2; S3_FIB = HTC_FIB;
    S3_A0S = HTC_A0S; S3_A1 = HTC_A1; S3_CVTAG = HTC_CVTAG; S2S_CVTAG = HTC_CVTAG;
    CALL_S2P(S2_HIT0_0, 0u, 0u, S2_OUT_R0_G0, HTC_R0_G1);
    CALL_S2P(S2_HIT0_1, 0u, 1u, S2_OUT_R0_G0, HTC_R0_G1);
    CALL_S2P(S2_HIT1_0, 1u, 0u, S2_OUT_R0_G0, HTC_R0_G1);
    CALL_S2P(S2_HIT1_1, 1u, 1u, S2_OUT_R0_G0, HTC_R0_G1);
    CALL_S2P(S2_HIT2_0, 0u, 0u, S2_OUT_R2_G0, HTC_R2_G1);
    CALL_S2P(S2_HIT2_1, 0u, 1u, S2_OUT_R2_G0, HTC_R2_G1);
    return 0;
}
#undef CALL_S2P
#undef U256_NZ_G

/* ============================================================================
 * STAGE-1.5 LIMB DRAIN & BATCH FLUSH (32 branches via 2 x ctz16 + inlined ru5)
 * ============================================================================ */
#define DRAIN_U5_HALF(MASK, OFF) do { \
    while ((MASK) != 0u) { \
        DL_U5 = add8((u8)ctz16(MASK), (OFF)); \
        (MASK) = and16((MASK), sub16((MASK), 1u)); \
        if (CNT_S15_U5 >= CAP_S15_U5) { return CAP_ABORT; } \
        CNT_S15_U5++; \
        ru5_phase1(); \
        if (RU5_OK) { \
            ru5_phase2(); \
            DL_RC = handle_true_claw(); \
            if (DL_RC != 0) { return DL_RC; } \
        } \
    } \
} while (0)

#define DRAIN_1BIT do { \
    if ((u1)(DL_ANY & 1ULL)) { \
        Y0=(u1)(DL_Y0&1ULL);Y1=(u1)(DL_Y1&1ULL);Y2=(u1)(DL_Y2&1ULL);Y3=(u1)(DL_Y3&1ULL);Y4=(u1)(DL_Y4&1ULL); \
        Y5=(u1)(DL_Y5&1ULL);Y6=(u1)(DL_Y6&1ULL);Y7=(u1)(DL_Y7&1ULL);Y8=(u1)(DL_Y8&1ULL);Y9=(u1)(DL_Y9&1ULL); \
        Y10=(u1)(DL_Y10&1ULL);Y11=(u1)(DL_Y11&1ULL);Y12=(u1)(DL_Y12&1ULL);Y13=(u1)(DL_Y13&1ULL);Y14=(u1)(DL_Y14&1ULL); \
        Y15=(u1)(DL_Y15&1ULL);Y16=(u1)(DL_Y16&1ULL);Y17=(u1)(DL_Y17&1ULL);Y18=(u1)(DL_Y18&1ULL);Y19=(u1)(DL_Y19&1ULL); \
        Y20=(u1)(DL_Y20&1ULL);Y21=(u1)(DL_Y21&1ULL);Y22=(u1)(DL_Y22&1ULL);Y23=(u1)(DL_Y23&1ULL);Y24=(u1)(DL_Y24&1ULL); \
        PACK8_SEQ(PK_Y0,(u1)(DL_M0&1ULL),(u1)(DL_M1&1ULL),(u1)(DL_M2&1ULL),(u1)(DL_M3&1ULL),(u1)(DL_M4&1ULL),(u1)(DL_M5&1ULL),(u1)(DL_M6&1ULL),(u1)(DL_M7&1ULL)); \
        PACK8_SEQ(PK_Y1,(u1)(DL_M8&1ULL),(u1)(DL_M9&1ULL),(u1)(DL_M10&1ULL),(u1)(DL_M11&1ULL),(u1)(DL_M12&1ULL),(u1)(DL_M13&1ULL),(u1)(DL_M14&1ULL),(u1)(DL_M15&1ULL)); \
        DL_U5M_LO = or16((u16)PK_Y0, (u16)((u16)PK_Y1 << 8u)); \
        PACK8_SEQ(PK_Y2,(u1)(DL_M16&1ULL),(u1)(DL_M17&1ULL),(u1)(DL_M18&1ULL),(u1)(DL_M19&1ULL),(u1)(DL_M20&1ULL),(u1)(DL_M21&1ULL),(u1)(DL_M22&1ULL),(u1)(DL_M23&1ULL)); \
        PACK8_SEQ(PK_Y3,(u1)(DL_M24&1ULL),(u1)(DL_M25&1ULL),(u1)(DL_M26&1ULL),(u1)(DL_M27&1ULL),(u1)(DL_M28&1ULL),(u1)(DL_M29&1ULL),(u1)(DL_M30&1ULL),(u1)(DL_M31&1ULL)); \
        DL_U5M_HI = or16((u16)PK_Y2, (u16)((u16)PK_Y3 << 8u)); \
        DRAIN_U5_HALF(DL_U5M_LO, 0u); \
        DRAIN_U5_HALF(DL_U5M_HI, 16u); \
    } \
    DL_ANY >>= 1u; \
    DL_Y0>>=1u;DL_Y1>>=1u;DL_Y2>>=1u;DL_Y3>>=1u;DL_Y4>>=1u;DL_Y5>>=1u;DL_Y6>>=1u;DL_Y7>>=1u;DL_Y8>>=1u;DL_Y9>>=1u;DL_Y10>>=1u;DL_Y11>>=1u;DL_Y12>>=1u; \
    DL_Y13>>=1u;DL_Y14>>=1u;DL_Y15>>=1u;DL_Y16>>=1u;DL_Y17>>=1u;DL_Y18>>=1u;DL_Y19>>=1u;DL_Y20>>=1u;DL_Y21>>=1u;DL_Y22>>=1u;DL_Y23>>=1u;DL_Y24>>=1u; \
    DL_M0>>=1u;DL_M1>>=1u;DL_M2>>=1u;DL_M3>>=1u;DL_M4>>=1u;DL_M5>>=1u;DL_M6>>=1u;DL_M7>>=1u;DL_M8>>=1u;DL_M9>>=1u;DL_M10>>=1u;DL_M11>>=1u;DL_M12>>=1u;DL_M13>>=1u;DL_M14>>=1u;DL_M15>>=1u; \
    DL_M16>>=1u;DL_M17>>=1u;DL_M18>>=1u;DL_M19>>=1u;DL_M20>>=1u;DL_M21>>=1u;DL_M22>>=1u;DL_M23>>=1u;DL_M24>>=1u;DL_M25>>=1u;DL_M26>>=1u;DL_M27>>=1u;DL_M28>>=1u;DL_M29>>=1u;DL_M30>>=1u;DL_M31>>=1u; \
    DL_A0>>=1u;DL_A1>>=1u;DL_A2>>=1u;DL_A3>>=1u;DL_A4>>=1u;DL_A5>>=1u;DL_A6>>=1u;DL_A7>>=1u;DL_A8>>=1u;DL_A9>>=1u;DL_A10>>=1u; \
    DL_C0>>=1u;DL_C1>>=1u;DL_C2>>=1u;DL_C3>>=1u; \
} while (0)

NOINLINE int drain_limb_64(void) {
    DL_CVACTM1 = sub8(BATCH_ACTIVE, 1u);
    for (DL_I = 0u; DL_I < 8u; DL_I++) {
        DRAIN_1BIT; DRAIN_1BIT; DRAIN_1BIT; DRAIN_1BIT; DRAIN_1BIT; DRAIN_1BIT; DRAIN_1BIT; DRAIN_1BIT;
    }
    return 0;
}
#undef DRAIN_1BIT
#undef DRAIN_U5_HALF

#define LOAD_DL_LIMB(W) do { \
    DL_ANY=S15_ANY.W; \
    DL_Y0=S15_Y0.W;DL_Y1=S15_Y1.W;DL_Y2=S15_Y2.W;DL_Y3=S15_Y3.W;DL_Y4=S15_Y4.W;DL_Y5=S15_Y5.W;DL_Y6=S15_Y6.W;DL_Y7=S15_Y7.W; \
    DL_Y8=S15_Y8.W;DL_Y9=S15_Y9.W;DL_Y10=S15_Y10.W;DL_Y11=S15_Y11.W;DL_Y12=S15_Y12.W;DL_Y13=S15_Y13.W;DL_Y14=S15_Y14.W;DL_Y15=S15_Y15.W; \
    DL_Y16=S15_Y16.W;DL_Y17=S15_Y17.W;DL_Y18=S15_Y18.W;DL_Y19=S15_Y19.W;DL_Y20=S15_Y20.W;DL_Y21=S15_Y21.W;DL_Y22=S15_Y22.W;DL_Y23=S15_Y23.W;DL_Y24=S15_Y24.W; \
    DL_M0=S15_M0.W;DL_M1=S15_M1.W;DL_M2=S15_M2.W;DL_M3=S15_M3.W;DL_M4=S15_M4.W;DL_M5=S15_M5.W;DL_M6=S15_M6.W;DL_M7=S15_M7.W; \
    DL_M8=S15_M8.W;DL_M9=S15_M9.W;DL_M10=S15_M10.W;DL_M11=S15_M11.W;DL_M12=S15_M12.W;DL_M13=S15_M13.W;DL_M14=S15_M14.W;DL_M15=S15_M15.W; \
    DL_M16=S15_M16.W;DL_M17=S15_M17.W;DL_M18=S15_M18.W;DL_M19=S15_M19.W;DL_M20=S15_M20.W;DL_M21=S15_M21.W;DL_M22=S15_M22.W;DL_M23=S15_M23.W; \
    DL_M24=S15_M24.W;DL_M25=S15_M25.W;DL_M26=S15_M26.W;DL_M27=S15_M27.W;DL_M28=S15_M28.W;DL_M29=S15_M29.W;DL_M30=S15_M30.W;DL_M31=S15_M31.W; \
    DL_A0=BP_A0_0.W;DL_A1=BP_A0_1.W;DL_A2=BP_A0_2.W;DL_A3=BP_A0_3.W;DL_A4=BP_A0_4.W;DL_A5=BP_A0_5.W;DL_A6=BP_A0_6.W;DL_A7=BP_A0_7.W; \
    DL_A8=BP_A0_8.W;DL_A9=BP_A0_9.W;DL_A10=BP_A0_10.W;DL_C0=BP_CV_0.W;DL_C1=BP_CV_1.W;DL_C2=BP_CV_2.W;DL_C3=BP_CV_3.W; \
} while (0)

#define DRAIN_4LIMBS(F0) do { \
    DL_F0 = (F0); \
    LOAD_DL_LIMB(w0); FL_RC = drain_limb_64(); if (FL_RC != 0) { return FL_RC; } \
    LOAD_DL_LIMB(w1); FL_RC = drain_limb_64(); if (FL_RC != 0) { return FL_RC; } \
    LOAD_DL_LIMB(w2); FL_RC = drain_limb_64(); if (FL_RC != 0) { return FL_RC; } \
    LOAD_DL_LIMB(w3); FL_RC = drain_limb_64(); if (FL_RC != 0) { return FL_RC; } \
} while (0)

NOINLINE int flush_batch_v20(void) {
    if (CNT_FLUSH >= CAP_FLUSH) { return CAP_ABORT; }
    CNT_FLUSH++;
    /* Gray-code 4-coset schedule: C0 -> C1 (+0x40) -> C3 (+0x200) -> C2 (-0x40) */
    s15_sub_f0_256();   s15_filter_256(); S15_ANY.v = va(S15_ANY.v, BP_VAL.v); DRAIN_4LIMBS(F0_0_R);
    s15_add_p64_256();  s15_filter_256(); S15_ANY.v = va(S15_ANY.v, BP_VAL.v); DRAIN_4LIMBS(F0_1_R);
    s15_add_p512_256(); s15_filter_256(); S15_ANY.v = va(S15_ANY.v, BP_VAL.v); DRAIN_4LIMBS(F0_3_R);
    s15_sub_m64_256();  s15_filter_256(); S15_ANY.v = va(S15_ANY.v, BP_VAL.v); DRAIN_4LIMBS(F0_2_R);
    BP_XV_0.v=VZ;BP_XV_1.v=VZ;BP_XV_2.v=VZ;BP_XV_3.v=VZ;BP_XV_4.v=VZ;BP_XV_5.v=VZ;BP_XV_6.v=VZ;BP_XV_7.v=VZ;
    BP_XV_8.v=VZ;BP_XV_9.v=VZ;BP_XV_10.v=VZ;BP_XV_11.v=VZ;BP_XV_12.v=VZ;BP_XV_13.v=VZ;BP_XV_14.v=VZ;BP_XV_15.v=VZ;
    BP_XV_16.v=VZ;BP_XV_17.v=VZ;BP_XV_18.v=VZ;BP_XV_19.v=VZ;BP_XV_20.v=VZ;BP_XV_21.v=VZ;BP_XV_22.v=VZ;BP_XV_23.v=VZ;BP_XV_24.v=VZ;
    BP_A0_0.v=VZ;BP_A0_1.v=VZ;BP_A0_2.v=VZ;BP_A0_3.v=VZ;BP_A0_4.v=VZ;BP_A0_5.v=VZ;BP_A0_6.v=VZ;BP_A0_7.v=VZ;
    BP_A0_8.v=VZ;BP_A0_9.v=VZ;BP_A0_10.v=VZ;BP_CV_0.v=VZ;BP_CV_1.v=VZ;BP_CV_2.v=VZ;BP_CV_3.v=VZ;BP_VAL.v=VZ;
    return 0;
}
#undef DRAIN_4LIMBS
#undef LOAD_DL_LIMB

#define RB(G) (G).w3=(G).w2;(G).w2=(G).w1;(G).w1=(G).w0;(G).w0=0ULL
NOINLINE void roll_bp_limbs(void) {
    RB(BP_XV_0);RB(BP_XV_1);RB(BP_XV_2);RB(BP_XV_3);RB(BP_XV_4);RB(BP_XV_5);RB(BP_XV_6);RB(BP_XV_7);
    RB(BP_XV_8);RB(BP_XV_9);RB(BP_XV_10);RB(BP_XV_11);RB(BP_XV_12);RB(BP_XV_13);RB(BP_XV_14);RB(BP_XV_15);
    RB(BP_XV_16);RB(BP_XV_17);RB(BP_XV_18);RB(BP_XV_19);RB(BP_XV_20);RB(BP_XV_21);RB(BP_XV_22);RB(BP_XV_23);RB(BP_XV_24);
    RB(BP_A0_0);RB(BP_A0_1);RB(BP_A0_2);RB(BP_A0_3);RB(BP_A0_4);RB(BP_A0_5);RB(BP_A0_6);RB(BP_A0_7);
    RB(BP_A0_8);RB(BP_A0_9);RB(BP_A0_10);RB(BP_CV_0);RB(BP_CV_1);RB(BP_CV_2);RB(BP_CV_3);RB(BP_VAL);
}
#undef RB

#define SHL1_IN(G, B) do { (G).w0 = ((G).w0 << 1u) | (u64)(B); } while (0)
#define PUSH_ONE_XV(XV, A31BIT) do { \
    u8 _sl = BATCH_SLOT; \
    u32 _xv = (XV); \
    SHL1_IN(BP_XV_0,(u1)((_xv>>6u)&1u));  SHL1_IN(BP_XV_1,(u1)((_xv>>7u)&1u));  SHL1_IN(BP_XV_2,(u1)((_xv>>8u)&1u)); \
    SHL1_IN(BP_XV_3,(u1)((_xv>>9u)&1u));  SHL1_IN(BP_XV_4,(u1)((_xv>>10u)&1u)); SHL1_IN(BP_XV_5,(u1)((_xv>>11u)&1u)); \
    SHL1_IN(BP_XV_6,(u1)((_xv>>12u)&1u)); SHL1_IN(BP_XV_7,(u1)((_xv>>13u)&1u)); SHL1_IN(BP_XV_8,(u1)((_xv>>14u)&1u)); \
    SHL1_IN(BP_XV_9,(u1)((_xv>>15u)&1u)); SHL1_IN(BP_XV_10,(u1)((_xv>>16u)&1u));SHL1_IN(BP_XV_11,(u1)((_xv>>17u)&1u)); \
    SHL1_IN(BP_XV_12,(u1)((_xv>>18u)&1u));SHL1_IN(BP_XV_13,(u1)((_xv>>19u)&1u));SHL1_IN(BP_XV_14,(u1)((_xv>>20u)&1u)); \
    SHL1_IN(BP_XV_15,(u1)((_xv>>21u)&1u));SHL1_IN(BP_XV_16,(u1)((_xv>>22u)&1u));SHL1_IN(BP_XV_17,(u1)((_xv>>23u)&1u)); \
    SHL1_IN(BP_XV_18,(u1)((_xv>>24u)&1u));SHL1_IN(BP_XV_19,(u1)((_xv>>25u)&1u));SHL1_IN(BP_XV_20,(u1)((_xv>>26u)&1u)); \
    SHL1_IN(BP_XV_21,(u1)((_xv>>27u)&1u));SHL1_IN(BP_XV_22,(u1)((_xv>>28u)&1u));SHL1_IN(BP_XV_23,(u1)((_xv>>29u)&1u)); \
    SHL1_IN(BP_XV_24,(u1)((_xv>>30u)&1u)); \
    SHL1_IN(BP_A0_0,(u1)((S1_PLN>>0u)&1u)); SHL1_IN(BP_A0_1,(u1)((S1_PLN>>1u)&1u)); SHL1_IN(BP_A0_2,(u1)((S1_PLN>>2u)&1u)); \
    SHL1_IN(BP_A0_3,(u1)((S1_PLN>>3u)&1u)); SHL1_IN(BP_A0_4,(u1)((_H>>0u)&1u));     SHL1_IN(BP_A0_5,(u1)((_H>>1u)&1u)); \
    SHL1_IN(BP_A0_6,(u1)((_H>>2u)&1u)); \
    SHL1_IN(BP_A0_7,S1_BI0); SHL1_IN(BP_A0_8,S1_BI1); SHL1_IN(BP_A0_9,S1_BI2); SHL1_IN(BP_A0_10,(A31BIT)); \
    SHL1_IN(BP_CV_0,(u1)((_sl>>0u)&1u)); SHL1_IN(BP_CV_1,(u1)((_sl>>1u)&1u)); \
    SHL1_IN(BP_CV_2,(u1)((_sl>>2u)&1u)); SHL1_IN(BP_CV_3,(u1)((_sl>>3u)&1u)); \
    SHL1_IN(BP_VAL, 1u); \
    if ((BP_VAL.w0 >> 63u) & 1ULL) { \
        if ((BP_VAL.w3 >> 63u) & 1ULL) { \
            S1_RC = flush_batch_v20(); \
            if (S1_RC != 0) { return S1_RC; } \
            BATCH_SLOT = 0u; BATCH_ACTIVE = 1u; CV_CUR = CV_SLOT_0; \
            if (CV_CUR.done) { return 0; } \
        } else { roll_bp_limbs(); } \
    } \
} while (0)

#define PUSH_U16(H, W16) do { \
    S1_PW = (W16); \
    const u8 _H = (u8)(H); \
    while (S1_PW != 0u) { \
        S1_PLN = ctz16(S1_PW); S1_PW = and16(S1_PW, sub16(S1_PW, 1u)); \
        u32 _lane = (u32)S1_PLN | ((u32)_H << 4u); \
        u32 _dA = ((u32)S1_BI << 4u) | ((_lane & 7u) << 7u) | (((_lane >> 3u) & 0xfu) << 14u); \
        u32 _a0s = S1_C9A - _dA; \
        u32 _e0s = _a0s + CV_CUR.ce0; \
        u32 _s0a = S0(_a0s), _s1e = S1(_e0s); \
        u32 _bt  = S1_CX0CA1 - (_a0s & S1_NC01) + ((_e0s & S1_C45_ARG) ^ CV_CUR.cv5); \
        S1_XV0 = _bt + _s0a + _s1e; \
        S1_XV1 = _bt + (_s0a ^ 0x20040200u) + (_s1e ^ 0x02100040u); \
        PUSH_ONE_XV(S1_XV0, 0u); \
        PUSH_ONE_XV(S1_XV1, 1u); \
    } \
} while (0)

ALWAYS_INLINE int push_s1_11ad18(void) {
    for (S1_BI = 0u; S1_BI < 8u; S1_BI++) {
        S1_BM0 = S1_OUT_0.w0; S1_BM1 = S1_OUT_0.w1;
        S1_OUT_0 = S1_OUT_1; S1_OUT_1 = S1_OUT_2; S1_OUT_2 = S1_OUT_3; S1_OUT_3 = S1_OUT_4;
        S1_OUT_4 = S1_OUT_5; S1_OUT_5 = S1_OUT_6; S1_OUT_6 = S1_OUT_7;
        S1_BI0 = (u1)(S1_BI & 1u); S1_BI1 = (u1)((S1_BI >> 1u) & 1u); S1_BI2 = (u1)((S1_BI >> 2u) & 1u);
        PUSH_U16(0u, (u16)S1_BM0); PUSH_U16(1u, (u16)(S1_BM0 >> 16u));
        PUSH_U16(2u, (u16)(S1_BM0 >> 32u)); PUSH_U16(3u, (u16)(S1_BM0 >> 48u));
        PUSH_U16(4u, (u16)S1_BM1); PUSH_U16(5u, (u16)(S1_BM1 >> 16u));
        PUSH_U16(6u, (u16)(S1_BM1 >> 32u)); PUSH_U16(7u, (u16)(S1_BM1 >> 48u));
    }
    if (o1((u1)(BATCH_ACTIVE == 10u), S1_LASTCV)) {
        if (((BP_VAL.w0 | BP_VAL.w1 | BP_VAL.w2 | BP_VAL.w3) & 1ULL) != 0ULL) {
            S1_RC = flush_batch_v20(); BATCH_ACTIVE = 0u;
            if (S1_RC != 0) { return S1_RC; }
        } else { BATCH_ACTIVE = 0u; }
    }
    return 0;
}
#undef PUSH_U16
#undef PUSH_ONE_XV
#undef SHL1_IN

NOINLINE int run_r39_v20_online_window(void) {
    if (((F0_0_R - F0_1_R) != 0x1000u) || ((F0_0_R - F0_2_R) != 0x8000u) || ((F0_0_R - F0_3_R) != 0x9000u)) {
        return CAP_ABORT;
    }
    CNT_S1_SLW=0u; CNT_FLUSH=0u; CNT_S15_U5=0u; CNT_S15_D19=0u; CNT_CLAW=0u;
    CNT_S2_MID=0u; CNT_S2_FB=0u; CNT_S2_STR=0u; CNT_S2_LIMB=0u; CNT_S2Y=0u;
    CNT_F10_HIT=0u; CNT_S3_L1=0u; CNT_S3_NODE=0u; CNT_S3_F8=0u; CNT_G1=0u; CNT_G2=0u; CNT_G3=0u; CNT_G_R18=0u;
    BP_XV_0.v=VZ;BP_XV_1.v=VZ;BP_XV_2.v=VZ;BP_XV_3.v=VZ;BP_XV_4.v=VZ;BP_XV_5.v=VZ;BP_XV_6.v=VZ;BP_XV_7.v=VZ;
    BP_XV_8.v=VZ;BP_XV_9.v=VZ;BP_XV_10.v=VZ;BP_XV_11.v=VZ;BP_XV_12.v=VZ;BP_XV_13.v=VZ;BP_XV_14.v=VZ;BP_XV_15.v=VZ;
    BP_XV_16.v=VZ;BP_XV_17.v=VZ;BP_XV_18.v=VZ;BP_XV_19.v=VZ;BP_XV_20.v=VZ;BP_XV_21.v=VZ;BP_XV_22.v=VZ;BP_XV_23.v=VZ;BP_XV_24.v=VZ;
    BP_A0_0.v=VZ;BP_A0_1.v=VZ;BP_A0_2.v=VZ;BP_A0_3.v=VZ;BP_A0_4.v=VZ;BP_A0_5.v=VZ;BP_A0_6.v=VZ;BP_A0_7.v=VZ;
    BP_A0_8.v=VZ;BP_A0_9.v=VZ;BP_A0_10.v=VZ;BP_CV_0.v=VZ;BP_CV_1.v=VZ;BP_CV_2.v=VZ;BP_CV_3.v=VZ;BP_VAL.v=VZ;
    BATCH_ACTIVE = 0u; BATCH_SLOT = 0u; S0_REM = W_CV_WIN;
    S0_G16_W14 = CORE_G16 - S1_W14;
    S0_G17_W15 = CORE_G17 - S1_W15;
    do {
        S0_REM--; S1_LASTCV = (u1)(S0_REM == 0u);
        BATCH_SLOT = BATCH_ACTIVE; BATCH_ACTIVE = add8(BATCH_ACTIVE, 1u);
        independent_uniform_random256(&C39_CV_IN0);
        independent_uniform_random256(&C39_CV_IN1);
        compress39_cv_reg();
        CV_B0_CUR.b0_lo.v = C39_CV_IN0.v; CV_B0_CUR.b0_hi.v = C39_CV_IN1.v;
        CV_CUR.cv0 = (u32)C39_CV_OUT.w0; CV_CUR.cv1 = (u32)(C39_CV_OUT.w0 >> 32u);
        CV_CUR.cv2 = (u32)C39_CV_OUT.w1; CV_B0_CUR.cv3 = (u32)(C39_CV_OUT.w1 >> 32u);
        CV_CUR.cv4 = (u32)C39_CV_OUT.w2; CV_CUR.cv5 = (u32)(C39_CV_OUT.w2 >> 32u);
        CV_B0_CUR.cv6 = (u32)C39_CV_OUT.w3; CV_B0_CUR.cv7 = (u32)(C39_CV_OUT.w3 >> 32u);
        CV_CUR.ce0 = CV_B0_CUR.cv3 - S0(CV_CUR.cv0) - maj32(CV_CUR.cv0, CV_CUR.cv1, CV_CUR.cv2);
        S0_CW0 = CV_CUR.ce0 - CV_B0_CUR.cv3 - CV_B0_CUR.cv7 - S1(CV_CUR.cv4) - ch32(CV_CUR.cv4, CV_CUR.cv5, CV_B0_CUR.cv6) - 0x428a2f98u;
        CV_CUR.ch0 = CV_B0_CUR.cv6 + 0x71374491u;
        CV_CUR.c9  = S0_G16_W14 - S0_CW0;
        CV_CUR.cx0 = CV_CUR.c9 - C_W9_BASE + CV_CUR.ch0;
        CV_CUR.done = 0u;
        CV_SLOT_9=CV_SLOT_8; CV_SLOT_8=CV_SLOT_7;
        CV_SLOT_7=CV_SLOT_6; CV_SLOT_6=CV_SLOT_5; CV_SLOT_5=CV_SLOT_4; CV_SLOT_4=CV_SLOT_3;
        CV_SLOT_3=CV_SLOT_2; CV_SLOT_2=CV_SLOT_1; CV_SLOT_1=CV_SLOT_0; CV_SLOT_0=CV_CUR;
        CV_B0_9=CV_B0_8; CV_B0_8=CV_B0_7;
        CV_B0_7=CV_B0_6; CV_B0_6=CV_B0_5; CV_B0_5=CV_B0_4; CV_B0_4=CV_B0_3;
        CV_B0_3=CV_B0_2; CV_B0_2=CV_B0_1; CV_B0_1=CV_B0_0; CV_B0_0=CV_B0_CUR;
        S0_C01 = CV_CUR.cv0 ^ CV_CUR.cv1; S0_CA1 = CV_CUR.cv0 & CV_CUR.cv1; S0_C45 = CV_CUR.cv4 ^ CV_CUR.cv5;
        S1P_CV5 = CV_CUR.cv5; S1P_C0X1 = S0_C01; S1P_C0A1 = S0_CA1; S1P_C4X5 = S0_C45;
        S1P_CE0 = CV_CUR.ce0; S1P_C9 = CV_CUR.c9; S1P_CX0 = CV_CUR.cx0;
        s1_v20_u128_prep();
        if (S1P_SLW) {
            if (CNT_S1_SLW >= CAP_S1_SLW) { return CAP_ABORT; }
            CNT_S1_SLW++;
        }
        s1_v20_u128_8blk();
        S1_C9A = CV_CUR.c9 - 0x7ffc1c0fu; S1_NC01 = ~S0_C01;
        S1_CX0CA1 = CV_CUR.cx0 + S0_CA1; S1_C45_ARG = S0_C45;
        S0_RC = push_s1_11ad18();
        if (S0_RC != 0) { return S0_RC; }
    } while (!S1_LASTCV);
    return NOT_FOUND;
}

static void store_u32_be(uint8_t *dst, u32 v) {
    dst[0] = (uint8_t)(v >> 24u); dst[1] = (uint8_t)(v >> 16u);
    dst[2] = (uint8_t)(v >> 8u);  dst[3] = (uint8_t)(v);
}
static void store_u256_be(uint8_t *dst, u256_t w) {
    store_u32_be(dst +  0, (u32)(w.w0));       store_u32_be(dst +  4, (u32)(w.w0 >> 32u));
    store_u32_be(dst +  8, (u32)(w.w1));       store_u32_be(dst + 12, (u32)(w.w1 >> 32u));
    store_u32_be(dst + 16, (u32)(w.w2));       store_u32_be(dst + 20, (u32)(w.w2 >> 32u));
    store_u32_be(dst + 24, (u32)(w.w3));       store_u32_be(dst + 28, (u32)(w.w3 >> 32u));
}

int find_sha256_r39_collision(uint8_t out_m0[128], uint8_t out_m1[128]) {
    if (!phase_P0a_find_core()) { return NOT_FOUND; }
    if (!phase_P1_P2_build_k4()) { return NOT_FOUND; }
    u256_t win = u256_zero();
    while (uorder256_lt(win, G_WIN_256)) {
        int rc = run_r39_v20_online_window();
        if (rc == FOUND) {
            store_u256_be(out_m0 +  0, OUTBUF_0); store_u256_be(out_m0 + 32, OUTBUF_1);
            store_u256_be(out_m0 + 64, OUTBUF_2); store_u256_be(out_m0 + 96, OUTBUF_3);
            store_u256_be(out_m1 +  0, OUTBUF_4); store_u256_be(out_m1 + 32, OUTBUF_5);
            store_u256_be(out_m1 + 64, OUTBUF_6); store_u256_be(out_m1 + 96, OUTBUF_7);
            return FOUND;
        }
        win = add256(win, 1ULL);
    }
    return NOT_FOUND;
}

```

## 5. Exact 25-Site Gate Matrix and Live Window-10000 `OBS <= LIVE <= CHG` Audit

### 5.1 Pre-Registered Hard Caps and Per-Site Gate Breakdown (`B_win = 52,025,801,396` gates)

All 18 online caps were calibrated strictly on Pilot Windows `0..31` (`>= mean + 10 sigma`) and frozen before the disjoint 2,048-window held-out panel (`win_id = 10000..12047`). Every capped site is charged at `CAP + 1` (coupled rejecting-attempt bound covering the final cap check and abort return). For Stage-2 (`S5a`, `S5b`, `S5c`), replacing `s2_vo(a,b)` by DeMorgan `~((~a)&(~b))` removes all `or256` operations from Stage-2 and makes every individual category (`owr_xor256`, `owr_and256`, `owr_or256`, scalar ops, and branches) an exhaustively verified mathematical upper bound across all `2^11` `cw2`, `2^11` `rlo`, and `1,048,576` `(r18, r11..17, b22, ch)` core combinations — unconditionally charging the `S2_SC_R18_0 != S2_SC_R18_2` branch on every `S5b_s2_mid_delta` and `S5c_s2_fb_delta` call. Note on `SHL1_IN(G, B)`: `(G).w0 = ((G).w0 << 1u) | (u64)(B)` performs a 0-gate constant 1-bit shift (zeroing bit 0) followed by inserting 1-bit `B` into bit 0 (0-gate wire concatenation, conservatively charged as `1g` `int1_or`).

| Site ID | Program-Enforced Multiplier (`CAP+1`) | Site Gates / Window | Share of `B_win` |
| :--- | ---: | ---: | ---: |
| `S00_win_init` | `1` | `1,696` | `0.00%` |
| `S0_cv_outer` | `49,152` | `754,778,112` | `1.45%` |
| `S1_fast_8blk` | `49,152` | `2,161,852,416` | `4.16%` |
| `S1_slow_delta` | `10,209` | `130,685,409` | `0.25%` |
| `S2_push_pair` | `794,752` | `1,874,819,968` | `3.60%` |
| `S2b_roll_bp` | `18,627` | `7,171,395` | `0.01%` |
| `S3a_flush_ctrl` | `6,209` | `284,968,264` | `0.55%` |
| `S3b_s15_filter` | `24,836` | `12,998,168,960` | `24.98%` |
| `S3c_drain_limb` | `99,344` | `844,722,032` | `1.62%` |
| `S3d_drain_any_lane` | `1,596,001` | `813,960,510` | `1.56%` |
| `S4a_ru5_p1` | `1,596,001` | `1,746,025,094` | `3.36%` |
| `S4b_ru5_p2_d19` | `102,001` | `1,308,774,831` | `2.52%` |
| `S5a_claw_s2_fast6` | `89,601` | `17,688,850,218` | `34.00%` |
| `S5b_s2_mid_delta` | `11,841` | `131,991,627` | `0.25%` |
| `S5c_s2_fb_delta` | `521` | `98,217,878` | `0.19%` |
| `S6a_s2_stream` | `465,001` | `842,116,811` | `1.62%` |
| `S6b_s2_limb` | `842,001` | `743,486,883` | `1.43%` |
| `S6c_s2_hit` | `1,056,001` | `2,537,570,403` | `4.88%` |
| `S7a_s3_f10_entry` | `132,501` | `360,270,219` | `0.69%` |
| `S7b_s3_l0_u8` | `530,004` | `368,352,780` | `0.71%` |
| `S7c_s3_l1_u16` | `266,001` | `476,141,790` | `0.92%` |
| `S7d_s3_node_u32` | `638,001` | `1,725,154,704` | `3.32%` |
| `S8_s3_f8` | `5,001` | `19,128,825` | `0.04%` |
| `S9_good_pair_r18` | `689` | `11,280,308` | `0.02%` |
| `S10_verify_r18` | `9` | `375,930` | `0.00%` |
| `target_compressions` (`H_win = 49,170`) | `49,170` | `3,300,929,610` | `6.34%` |
| `am_online_stack_fixed` (Appendix `G.STK.3`) | `1` | `644,416,128` | `1.24%` |
| `wasm_sret_outptr_mux` (`k = 2`, Appendix `G.STK.2`) | `98,304` | `151,584,768` | `0.29%` |
| Outer loop (`add256 + uorder256 + cbranch256`) | `1` | `3,827` | `0.00%` |
| **Total `B_win` (per Super-Window)** | — | **`52,025,801,396`** | **`100.00%`** |

### 5.2 Live Window-10000 Runtime Instrumentation Audit (`43 / 43` Categories `OBS <= LIVE <= CHG`)

Executing an exact source- and helper-instrumented build of `r39_v20_freestanding.c` (with `S2_ENABLE_METER` active and explicit counters on every integer, bit, vector, branch, join/return, and call site, including standalone `not1` conservatively charged as `int1_xor`) on Held-Out Window `10000` (`rc = 0`, `h39_calls = 49,152`, `G = (152, 82, 112)`) yields `0` undercounts across all `43` categories (`OBS[c] <= LIVE[c] <= CHG[c]` everywhere):

| Category | Unit Cap | `OBS` (Win 10000) | `LIVE` (Win 10000) | `CHG` (`CAP+1` / Win) | `OBS / LIVE` | Audit |
| :--- | ---: | ---: | ---: | ---: | ---: | :---: |
| `int16_add` | `74` | `2,588,942` | `2,588,942` | `2,693,156` | `1.0000` | `PASS` |
| `int16_and` | `16` | `7,790,576` | `7,790,685` | `8,051,069` | `1.0000` | `PASS` |
| `int16_ctz` | `58` | `3,374,944` | `3,375,053` | `3,446,754` | `1.0000` | `PASS` |
| `int16_equal` | `31` | `253,934` | `253,934` | `266,001` | `1.0000` | `PASS` |
| `int16_not_equal` | `31` | `13,538,290` | `13,921,430` | `14,208,489` | `0.9725` | `PASS` |
| `int16_or` | `16` | `6,156,611` | `6,486,882` | `6,666,008` | `0.9491` | `PASS` |
| `int16_select` | `48` | `253,934` | `253,934` | `266,001` | `1.0000` | `PASS` |
| `int16_sub` | `74` | `4,136,746` | `4,136,855` | `4,244,757` | `1.0000` | `PASS` |
| `int16_xor` | `16` | `1,523,604` | `1,523,604` | `1,596,006` | `1.0000` | `PASS` |
| `int1_and` | `1` | `59,992,205` | `64,457,513` | `66,098,120` | `0.9307` | `PASS` |
| `int1_not_equal` | `1` | `10,705,570` | `11,285,370` | `11,477,571` | `0.9486` | `PASS` |
| `int1_or` | `1` | `89,058,261` | `91,099,140` | `92,441,534` | `0.9776` | `PASS` |
| `int1_select` | `3` | `71,998,307` | `71,998,307` | `74,838,079` | `1.0000` | `PASS` |
| `int1_xor` | `1` | `386,869,388` | `388,411,784` | `396,675,463` | `0.9960` | `PASS` |
| `int32_add` | `154` | `12,595,834` | `13,268,795` | `13,677,090` | `0.9493` | `PASS` |
| `int32_and` | `32` | `10,977,967` | `11,692,616` | `12,168,065` | `0.9389` | `PASS` |
| `int32_equal` | `63` | `727,069` | `850,247` | `901,516` | `0.8551` | `PASS` |
| `int32_not_equal` | `63` | `924,234` | `924,669` | `957,590` | `0.9995` | `PASS` |
| `int32_or` | `32` | `3,990,023` | `4,778,162` | `4,877,515` | `0.8351` | `PASS` |
| `int32_select` | `96` | `9,305,230` | `10,686,710` | `11,180,869` | `0.8707` | `PASS` |
| `int32_sub` | `154` | `7,685,665` | `7,758,020` | `8,057,529` | `0.9907` | `PASS` |
| `int32_ucomp` | `125` | `5,906,304` | `5,906,656` | `6,119,161` | `0.9999` | `PASS` |
| `int32_xor` | `32` | `13,797,297` | `13,964,229` | `14,438,483` | `0.9880` | `PASS` |
| `int64_and` | `64` | `8,678,854` | `9,015,268` | `9,068,148` | `0.9627` | `PASS` |
| `int64_not_equal` | `127` | `2,305,939` | `2,356,444` | `2,446,798` | `0.9786` | `PASS` |
| `int64_or` | `64` | `1,548,420` | `1,698,372` | `1,760,274` | `0.9117` | `PASS` |
| `int64_select` | `192` | `0` | `0` | `648` | `0.0000` | `PASS` |
| `int64_xor` | `64` | `7,932,462` | `8,637,528` | `8,709,030` | `0.9184` | `PASS` |
| `int8_add` | `34` | `6,458,515` | `6,498,153` | `6,645,923` | `0.9939` | `PASS` |
| `int8_and` | `8` | `6,091,463` | `6,134,032` | `6,334,584` | `0.9931` | `PASS` |
| `int8_equal` | `15` | `3,871,012` | `4,267,023` | `4,466,790` | `0.9072` | `PASS` |
| `int8_not_equal` | `15` | `127,008` | `127,008` | `132,501` | `1.0000` | `PASS` |
| `int8_or` | `8` | `79,902,727` | `84,524,796` | `86,784,104` | `0.9453` | `PASS` |
| `int8_select` | `24` | `10,667,482` | `10,667,642` | `11,090,014` | `1.0000` | `PASS` |
| `int8_sub` | `34` | `1,965,573` | `1,966,053` | `2,037,117` | `0.9998` | `PASS` |
| `int8_ucomp` | `29` | `3,295,512` | `3,727,766` | `3,861,126` | `0.8840` | `PASS` |
| `int8_xor` | `8` | `3,489,600` | `3,490,560` | `3,622,392` | `0.9997` | `PASS` |
| `owr_and256` | `256` | `24,031,803` | `24,907,835` | `25,623,794` | `0.9648` | `PASS` |
| `owr_or256` | `256` | `5,480,448` | `5,480,448` | `5,538,428` | `1.0000` | `PASS` |
| `owr_xor256` | `256` | `76,158,081` | `80,939,942` | `83,229,825` | `0.9409` | `PASS` |
| `wasm_branch_if` | `96` | `47,604,080` | `49,594,225` | `50,830,212` | `0.9599` | `PASS` |
| `wasm_branch_join_ret` | `96` | `15,532,930` | `19,369,477` | `19,866,734` | `0.8019` | `PASS` |
| `wasm_call_overhead` | `192` | `1,226,583` | `1,226,584` | `1,265,848` | `1.0000` | `PASS` |

## 6. Tail Certification (Wave-19C), 2,048-Window Held-Out Panel, and Theorem 4

### 6.1 Wave-19C Parent-Level Tail Certification (`17.59T` Step-21 Evals, `D_19 = 1.000000`)

For the fixed Step-17 state `(S17L, S17R)` of `190324_lean_base`:
- Exact exhaustive `2^32` Step-18 scan over `S18_E_MASK = 0x01153a43 / 0x00140040`: `32,768 / 2^32 = 2^-17` parents (`r18_s18_ok` matches `16/16` slices bit-exact under ASan+UBSan).
- Exact exhaustive `32,768 x 2^32` Step-19 scan: EVERY SINGLE ONE of all `32,768` `S18_E_MASK` parents has `per_parent_min = per_parent_max = 131,072` Step-19 solutions (`C_19 = 4,294,967,296 = 2^32` over `2^64`, exact `2^-32`), giving structural design effect **`D_19 = 1.000000`** identically across all 8 balanced strata (`536,870,912` each; zero within-parent clustering).
- Exact rational schedule & Step-24..38 factors: `W_24 -> W_26` (`dW_24 = 0x06020000 -> ds1(W_24) = -ds0(W_11)` in `W_26`) Tier 1 `= 75 / 32,768` (Tier 2 `= 43 / 32,768`, Tier 3 `= 34 / 32,768`, verified exhaustively over all `32,768` valid `W_11` and all `2^32` `W_24`), `W_26 -> W_28` (`dW_26 = 0x80000000 -> ds1(W_26) = 0x00205000` in `W_28`) `= 1/8`, `Step 24 E23[31]=0` (`1/2`), `Step 25 E24[31]=1` (`1/2`), `Steps 27..38` exact zero-difference collision (`1/1`).
- Stratified parent-level Stage-3 scan (`512` independent blocks x `8` strata = `4,096` full `2^32` `W_20` scans = `17,592,186,044,416` exact Step-21 evaluations, exact Steps `22..23` DP per survivor, `0 B` CUDA `sm_75` spill, `2x` cold `H1 == H2`, `1,024 / 1,024` CPU FIPS Step-18..38 witnesses verified, `0` truncated blocks under pre-registered cap `M_W = 10^21`):
  - Block scalar `W_b = U_b_shift41 * 2^41` is the **8-stratum mean** `(1/8) * sum_{k=0..7} N_{b,k}` of valid `(W_20, W_21, W_22)` triples out of `2^96` per stratum: `W_mean = 455,661,159,871,714,164,736`, `W_std = 95,464,443,420,388,401,970`, `W_min = 294,607,528,199,649,755,136`, `W_max = 784,654,598,436,762,419,200`.
  - Exact `2^-148` conversion: `p_tail_T1 = Pr[Step 18..19] * (E[W_b] / 2^96) * Pr[W_24 T1] * Pr[W_26] * Pr[Step 24..25] = 2^-32 * (E[W_b] / 2^96) * (75 / 2^15) * 2^-3 * 2^-2 = (75 / 2^148) * E[W_b]`. Point estimate: `2^-73.144658`.
  - Maurer-Pontil (COLT 2009 Thm 4) Empirical Bernstein 99% LCB (`alpha = 0.01`, `n = 512`, `M_W = 10^21`):
    - One-sided `ln(200)`: `2^-73.270035` (`-73.270034384`).
    - Conservative `ln(300)` (used for primary claim): **`p_tail_T1 >= 2^-73.278234`** (`-73.278233242`).
  - Appendix `A.2` exhibits all `512` exact `U_b_shift41` integers and `8` lifted full 39-round SFS collision witnesses (1 per stratum `k = 0..7`), all independently verified under unmodified FIPS-180-4 39-step compression and distinct at 64 rounds.

### 6.2 Held-Out 2,048-Window Panel (`win_id = 10000..12047`, `100,663,296` Fresh CVs)

Running the frozen binary (`r39_v20_freestanding.c`, `2x` cold `H1 == H2` deterministic) across `2,048` disjoint held-out Super-Windows (`win_id = 10000..12047`, `49,152` fresh 512-bit `B_0` per window = `100,663,296` Standard-IV CVs) produced **`0 / 2,048` cap aborts** (`rc = 0` on every window):

| Counter Cap | Mean | Min | Max | Frozen Cap | Headroom |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `CAP_S1_SLW` | `9,462.67` | `9,150` | `9,727` | `10,208` | `4.71%` |
| `CAP_FLUSH` | `6,144.25` | `6,130` | `6,158` | `6,208` | `0.81%` |
| `CAP_S15_U5` | `1,572,661.59` | `1,566,622` | `1,578,136` | `1,596,000` | `1.12%` |
| `CAP_S15_D19` | `98,288.25` | `97,107` | `99,658` | `102,000` | `2.30%` |
| `CAP_CLAW` | `86,449.26` | `85,430` | `87,708` | `89,600` | `2.11%` |
| `CAP_S2_MID` | `10,636.12` | `10,310` | `11,003` | `11,840` | `7.07%` |
| `CAP_S2_FB` | `338.11` | `276` | `396` | `520` | `23.85%` |
| `CAP_S2_STR` | `448,817.46` | `443,324` | `455,425` | `465,000` | `2.06%` |
| `CAP_S2_LIMB` | `812,371.28` | `802,289` | `824,086` | `842,000` | `2.13%` |
| `CAP_S2Y` | `1,018,982.24` | `1,006,755` | `1,034,260` | `1,056,000` | `2.06%` |
| `CAP_F10_HIT` | `127,371.19` | `125,407` | `129,481` | `132,500` | `2.28%` |
| `CAP_S3_L1` | `254,657.59` | `250,734` | `258,879` | `266,000` | `2.68%` |
| `CAP_S3_NODE` | `606,035.43` | `596,318` | `617,154` | `638,000` | `3.27%` |
| `CAP_S3_F8` | `3,380.69` | `2,967` | `3,780` | `5,000` | `24.40%` |
| `CAP_G1` | `162.31` | `114` | `214` | `272` | `21.32%` |
| `CAP_G2` | `99.84` | `64` | `129` | `208` | `37.98%` |
| `CAP_G3` | `107.39` | `76` | `147` | `208` | `29.33%` |
| `CAP_G_R18` | `0.00` | `0` | `1` | `8` | `87.50%` |

Defining the Tier-1-equivalent yield per window `Z_w = G_1 + (43/75) G_2 + (34/75) G_3`, the program caps enforce `Z_w in [0, M_Z]` with deterministic upper bound `M_Z = 272 + (77/75)*208 = 485.546667`:
- Held-out exact moments (`n = 2,048`): `mean(Z_w) = 268.239049`, `sd(Z_w) = 14.661869`, `min = 209.9467`, `max = 319.1467`.
- Maurer-Pontil EB 99% LCB (`ln(200)`): `var_pen = 1.054650`, `rng_pen = 2.932432` -> `Z_LB = 264.25`.
- Conservative Maurer-Pontil EB 99% LCB (`ln(300)`, used for primary claim): `var_pen = 1.094261`, `rng_pen = 3.156842` -> **`Z_LB = 263.98`** (`263.987947` floored to 2 decimals).

### 6.3 Theorem 4 (Unconditional 1-Per-CV Amplification to `Pr_coins >= 0.391038 > 0.39`)

Inside a single Super-Window of `49,152` independent fresh Standard-IV CVs, each CV `i` emits at most ONE good pair (`G_i in {0, 1}`, selecting `T1 > T2 > T3` strictly before Step 18). Let `E_i` be the event that CV `i` produces a full 39-round collision. Because the `49,152` CVs use fresh independent 512-bit `B_0` blocks and the Step-18..38 collision events conditioned on `(S17L, S17R, tier)` depend on `W_18 = s1(G16) + W_11 + s0(W_3) + S3_Y` across distinct CVs:
- By Bonferroni's inclusion-exclusion inequality (`Pr[union E_i] >= sum Pr[E_i] - sum_{i < j} Pr[E_i and E_j]`), using `sum Pr[E_i] >= Z_LB * p_tail_T1` and the pairwise overlap bound `sum_{i < j} Pr[E_i and E_j] <= (1/2) * (49152 * 2^-73.1)^2 < 2^-94` (and noting that `CAP_G_R18 = 8` verifies survivors `0..7` and truncates only at `>= 9`, so on a Poisson mean `<= 486 * 2^-17 = 0.00371` its truncation loss is `<= Pr[Pois(0.00371) >= 9] * 2^-56 = 2^-147.14 < 2^-142 << 2^-94`, completely negligible):
  `p_win_LB = 263.98 * 2^-73.278234 - 2^-94 = 2.304753906e-20`.
- Setting `G_WIN = ceil(0.4960 / p_win_LB) = 21,520,735,814,908,770,036` independent Super-Windows (each using fresh `independent_uniform_random256` coins):
  `Pr[at least one collision] >= 1 - (1 - p_win_LB)^G_WIN >= 1 - exp(-0.4960) = 0.391038 > 0.39`.

## 7. Heuristics Disclosure (`H1..H6`) and Sensitivity Analysis

All heuristic assumptions are explicitly scoped below (matching `claim.json`):
- **H1 (`score-critical` — `W_18..W_26` uniformity over `190324_lean_base` good pairs):** Treats the distribution of `(W_18, W_19, W_20, W_24, W_26)` induced by Standard-IV good pairs reaching `(S17L, S17R)` as matching the uniform SFS tail distribution certified in Wave-19C (empirically supported by `375/375` live FIPS Step-18 arrivals, `4` exhibited live Window-10000 2-block good pairs, and `1,024/1,024` verified CPU FIPS Step-18..38 witnesses; full 39-round Standard-IV collisions cannot be directly sampled at `2^-73.3` probability).
- **H2 (`score-critical` — Wave-19C parent-level MP-EB tail lower bound):** Uses the `n = 512` stratified parent-level Maurer-Pontil EB 99% LCB (`ln(300)` -> `2^-73.278234`, `0` truncated blocks under `M_W = 10^21`) to bound `E[W_b]` (`1%` sampling failure probability, mitigated by `ln(300)` and `0.13` bits of conservative gap below point estimate `2^-73.144658`).
- **H3 (`score-critical` — Held-out `Z_w` MP-EB lower bound):** Uses the `n = 2,048` held-out Super-Window MP-EB 99% LCB (`ln(300)` -> `Z_LB = 263.98`, `0/2,048` cap aborts) for expected Tier-1-equivalent yield per window (`1%` sampling failure probability; pure two-sided 99% Hoeffding `ln(200)` sensitivity shifts score by `+0.074` bits to `84.0447g`).
- **H4 (`supporting` — 3-tier `W_24` proportionality `75 : 43 : 34`):** Combines `T1`, `T2`, `T3` good pairs using exact `W_24 -> W_26` schedule fiber counts (`75/32768`, `43/32768`, `34/32768`) assuming Steps `18..23` and `25..38` probabilities are tier-invariant (exact algebraically because `W_11` only enters Steps `18..23` via `W_18`, `s0(W_11)` enters `W_26 = s1(W_24) + W_19 + s0(W_11) + W_10`, and `W_11` enters `W_27`).
- **H5 (`supporting` — Cross-CV collision independence inside a Super-Window):** Bounds pairwise overlap `sum_{i<j} Pr[E_i and E_j] <= 2^-94` across the `49,152` independent fresh-`B_0` CVs inside a Super-Window (exact independence holds across distinct CVs because every CV draws 512 fresh uniform bits `B_0`).
- **H6 (`supporting` — `32`-bit PC control circuit lowering in Appendix `G.BR`):** Charges online branch/join/return control via an exhibited 32-bit PC mux circuit (`96g / 96g / 192g`, justified by `.text = 441,477 B < 2^19 < 2^32`); sensitivity below shows full 64-bit Wasm `192g` control caps still yield `84.1476g` (`-0.168` bits ahead of `da1014a`).

### Sensitivity Table

| Scenario | `B_win` | `time_log2` | Delta vs `da1014a` (`84.3157g`) |
| :--- | ---: | ---: | ---: |
| **Primary claim (`G.BR` 32-bit PC `96g`, `ln(300)` MP-EB on `Z_w` & Wave-19C)** | `52.026B` | **`83.970659g`** | **`-0.3451b`** |
| Standard one-sided `ln(200)` MP-EB on `Z_w` (`264.25`) & Wave-19C (`-73.270035`) | `52.026B` | `83.960986g` | `-0.3548b` |
| Full Wasm 64-bit control caps (`192g` `branch_if` & `branch_join_ret`) | `58.813B` | `84.147560g` | `-0.1682b` |
| Pure Hoeffding 99% one-sided `ln(100)` on `Z_w` (`Z_LB = 251.95`) | `52.026B` | `84.037951g` | `-0.2778b` |
| Pure Hoeffding 99% two-sided `ln(200)` on `Z_w` (`Z_LB = 250.77`, zero empirical variance) | `52.026B` | `84.044723g` | `-0.2710b` |
| `SHL1_IN` priced as full 64-bit `int64_or` (`64g` instead of `1g`) | `56.131B` | `84.080242g` | `-0.2355b` |
| Adversarial `-0.25`-bit tail shift (`p_tail = 2^-73.528234`) | `52.026B` | `84.220659g` | `-0.0951b` |
| Combined stress: Full Wasm `192g` control + Pure Hoeffding `ln(200)` (`Z_LB = 250.77`) | `58.813B` | `84.221624g` | `-0.0941b` |
| `SHL1_IN` priced as full 256-bit `owr_or256` (`256g` instead of `1g`) | `68.644B` | `84.370567g` | `+0.0548b` |
| Legacy `conditional-branch256` (`1532g`) on every `branch_if` | `125.018B` | `85.235495g` | `+0.9198b` |

## 8. Attribution and Lineage

This construction builds on published SHA-256 semi-free-start and zero-RAM HashSmash collision methodology: Mendel, Nad, and Schlaeffer (ASIACRYPT 2011 / EUROCRYPT 2013) local-collision framework; Devon Jonte (`arXiv:2611.38903`) and `0xplemonade/hash-trail-atlas` `190324_W12_E18Z` (`b = 31`, `E18[17] = 0`) core lineage; `ef0e26f8-c821-488c-9326-8eaf0b223028` (`Jbenisek`, `86.3641g`) zero-addressed-memory freestanding C template, `OBS <= CHG` instrumentation discipline, and `G.STK` / `G.BR` accounting structure; `466b7295-d73d-4256-96bd-3e348bacdb01` (`Jbenisek`, `86.4848g`); and `da1014a2-f6a4-492e-b81e-6f4f12d6a43d` (`0xplemonade`, `84.3157g`) `11A_d18` / `S3b` / `3-Way u252` / parent-level `S18_E_MASK` tail methodology.

---

## Appendix A.1: Held-Out 2,048 Super-Window Raw `(G1/G2/G3)` Table and Live Window-10000 Good Pairs

All `2,048` disjoint held-out windows (`win_id = 10000..12047`, `0` cap aborts, `16` triples `G1/G2/G3` per line):
```text
10000: 152/82/112 165/106/109 169/105/112 182/112/84 166/92/114 152/109/102 181/74/93 169/113/96 180/90/103 125/87/102 166/96/95 158/98/104 146/98/105 163/109/115 151/91/108 138/95/115
10016: 163/88/120 157/119/87 163/108/86 166/112/122 150/87/97 182/97/110 162/112/129 173/94/103 171/103/118 155/91/123 181/78/107 158/93/114 153/101/102 155/94/106 165/94/112 172/115/102
10032: 166/82/120 160/92/114 152/100/111 178/102/114 150/109/100 160/76/109 168/95/101 176/100/99 148/98/113 189/112/93 164/85/87 149/90/118 159/99/111 170/90/112 150/99/96 171/83/104
10048: 162/98/117 160/121/119 145/92/104 171/99/111 182/91/82 167/111/111 180/119/131 155/94/100 164/107/111 162/119/107 147/101/121 170/94/94 160/92/92 171/83/103 160/103/102 180/101/98
10064: 153/85/119 185/85/132 152/101/127 163/119/112 149/92/142 156/89/103 165/88/108 164/110/108 158/110/107 171/111/103 160/73/118 165/101/107 166/102/110 183/66/104 161/93/112 139/126/100
10080: 144/113/116 171/95/99 186/93/99 163/119/112 162/94/88 168/118/117 177/103/119 155/76/120 153/107/112 157/96/103 182/91/110 160/105/111 160/98/110 144/94/106 161/100/119 156/90/111
10096: 143/83/120 167/112/104 160/97/97 163/125/115 178/105/118 153/77/102 149/107/107 156/100/117 173/90/106 175/102/114 159/99/111 150/97/109 156/99/113 161/103/114 171/90/104 161/97/114
10112: 164/86/104 175/116/130 160/91/97 167/98/122 168/104/96 148/101/114 146/111/121 148/104/117 162/94/76 149/107/124 184/99/102 158/111/107 167/100/118 182/99/92 185/82/109 148/101/114
10128: 175/118/117 164/117/102 144/118/109 164/92/115 148/87/103 175/104/131 166/93/106 160/93/112 143/97/105 161/117/94 169/104/122 172/96/108 154/95/107 140/110/118 151/103/107 152/106/126
10144: 135/98/102 159/99/101 171/81/102 156/111/105 165/91/108 185/93/118 157/111/106 158/90/99 158/104/92 166/116/108 168/107/100 168/102/81 153/93/112 171/112/118 168/101/95 181/95/119
10160: 170/94/89 163/94/94 176/105/118 171/96/103 171/100/106 167/102/86 144/108/125 162/92/103 167/81/101 169/99/99 167/87/100 144/103/108 191/99/115 151/121/106 162/101/116 160/92/122
10176: 158/116/107 149/112/92 167/110/117 161/108/116 151/113/100 156/113/100 158/102/119 184/106/129 169/83/110 169/88/107 159/93/97 150/91/100 165/87/103 141/105/94 157/76/113 159/98/103
10192: 155/98/123 154/99/119 147/92/101 145/100/94 172/116/102 182/97/105 151/116/105 146/97/113 154/114/116 140/86/116 174/103/101 161/96/99 161/96/114 140/95/89 162/92/118 181/106/114
10208: 168/99/94 181/106/84 148/93/110 158/86/97 175/104/111 153/95/117 160/92/118 151/109/115 147/111/112 168/95/104 180/105/103 157/78/107 142/119/102 184/108/105 187/97/111 173/103/116
10224: 178/106/101 148/106/107 193/116/106 158/78/91 147/111/83 175/108/109 164/90/112 177/95/118 157/110/109 164/94/119 142/100/123 172/107/105 170/91/102 152/119/103 149/92/99 161/88/122
10240: 183/128/96 141/90/106 181/101/105 156/107/110 170/81/122 150/89/107 163/103/114 165/101/109 158/93/125 176/110/95 167/107/109 160/118/100 160/100/115 180/103/102 150/87/111 185/98/95
10256: 140/124/122 167/107/114 163/102/111 165/84/118 163/125/124 180/101/108 172/102/104 169/81/108 177/108/121 167/107/104 151/96/119 157/84/124 144/103/103 182/103/99 153/95/103 167/110/116
10272: 155/95/112 162/106/104 163/122/113 155/118/100 139/97/105 159/107/126 160/100/120 155/94/113 173/107/105 152/93/117 158/97/93 164/104/88 161/84/98 181/89/91 145/106/99 143/99/103
10288: 167/100/107 171/79/105 165/101/111 154/90/98 157/89/128 149/108/93 171/106/110 159/113/116 182/111/99 150/91/109 168/107/86 158/93/106 171/102/110 163/93/104 179/89/102 174/117/110
10304: 147/104/100 155/98/107 138/104/116 154/92/106 183/97/101 159/111/113 143/116/98 177/90/103 145/116/94 145/95/91 168/101/101 169/98/93 142/101/101 158/109/111 170/99/97 177/95/102
10320: 162/107/106 158/122/103 168/101/101 170/91/116 158/104/109 177/93/111 167/99/95 179/71/107 158/103/96 152/111/111 163/90/102 163/100/103 163/108/122 158/92/113 184/99/118 160/91/107
10336: 125/89/93 141/98/94 168/99/121 159/102/127 161/98/96 145/98/119 154/94/123 142/96/105 169/85/113 180/95/132 172/93/101 167/87/121 173/99/116 169/108/125 190/102/104 183/107/86
10352: 164/74/127 145/103/98 158/99/101 163/106/100 148/97/127 169/107/121 154/110/113 149/113/112 181/124/92 193/92/94 167/106/111 181/98/98 152/100/109 156/99/101 136/99/100 184/104/119
10368: 149/95/109 159/97/113 158/74/113 164/98/100 170/106/117 155/98/112 163/97/94 157/94/105 184/126/99 156/113/107 162/87/96 148/80/118 146/97/122 140/102/126 203/110/104 163/99/96
10384: 169/107/99 160/87/109 147/108/115 163/106/131 169/107/101 155/97/116 155/111/99 153/104/108 167/99/96 149/94/103 156/110/97 158/114/97 157/89/136 158/113/94 166/100/111 182/96/105
10400: 160/103/102 146/87/108 183/100/128 154/86/108 162/78/107 173/91/115 176/106/111 166/105/124 167/85/103 169/98/107 179/82/109 156/88/99 176/104/118 167/80/114 161/119/106 161/96/96
10416: 151/90/110 158/127/98 179/83/104 157/85/118 185/102/104 163/99/105 176/94/108 176/88/120 152/88/99 179/104/111 155/97/117 141/95/120 168/98/96 177/112/87 156/103/116 154/86/122
10432: 161/93/96 180/97/104 147/106/93 161/99/122 168/98/123 153/86/112 150/96/106 167/123/117 174/80/105 180/100/112 152/100/113 156/86/105 165/93/100 147/94/128 157/96/126 149/104/123
10448: 147/96/107 155/107/93 171/97/106 183/78/106 162/92/89 174/98/115 138/89/105 184/100/103 179/90/115 166/81/103 156/94/110 164/106/110 158/83/126 198/97/90 139/100/109 183/99/86
10464: 167/107/98 166/108/114 157/109/94 164/94/118 156/113/105 177/107/95 153/112/118 158/115/91 155/123/103 173/102/140 165/101/124 139/79/100 153/86/83 175/83/119 165/91/120 165/81/97
10480: 143/72/115 163/89/92 161/109/93 186/106/83 164/89/119 168/95/113 169/110/97 182/105/115 148/89/114 176/99/102 167/111/99 191/114/102 154/95/116 134/108/92 143/102/113 167/101/101
10496: 170/102/103 150/99/112 160/107/100 148/117/112 175/99/108 143/86/95 160/92/117 170/115/106 186/87/111 153/100/121 173/108/98 156/96/111 167/107/109 151/90/92 149/112/115 162/120/113
10512: 158/90/105 157/98/91 150/104/125 148/108/121 172/89/79 154/94/116 168/84/117 167/101/119 155/125/104 149/107/115 149/105/114 178/104/105 164/83/118 148/110/115 143/109/126 176/98/130
10528: 152/121/96 142/113/88 158/92/105 142/109/107 165/97/109 159/107/100 159/103/112 184/98/107 155/103/103 188/101/99 176/117/107 155/103/117 176/84/116 135/110/108 167/116/100 192/85/106
10544: 172/93/117 160/88/108 158/79/121 162/99/115 159/96/94 139/112/89 173/102/104 162/88/96 167/106/99 143/87/120 159/101/104 159/97/134 172/104/109 165/89/96 155/106/109 176/119/103
10560: 175/85/125 164/115/132 169/88/118 178/104/106 150/99/119 149/108/99 171/109/113 161/105/111 177/108/115 171/97/112 152/118/112 139/88/110 168/100/95 158/91/111 140/79/108 149/88/96
10576: 174/101/103 173/116/123 157/95/106 181/92/99 146/104/117 169/102/102 146/83/109 138/78/124 163/110/94 151/96/95 157/97/101 156/93/109 159/114/117 157/95/85 156/108/97 157/92/96
10592: 161/113/114 152/101/104 168/96/130 178/93/105 133/117/88 164/100/111 152/96/100 172/90/112 164/94/109 165/94/98 170/95/100 177/92/97 176/97/112 147/100/117 168/108/109 148/111/97
10608: 144/102/128 175/70/102 159/112/108 170/81/120 145/106/98 150/102/99 160/90/100 164/104/111 150/98/120 184/103/100 167/107/100 165/103/112 178/102/106 151/110/117 171/108/117 160/103/125
10624: 162/95/109 153/95/106 167/93/114 147/94/109 161/96/91 165/85/109 157/77/115 165/114/98 162/91/114 172/93/117 131/108/117 153/107/106 168/91/86 164/97/116 163/100/98 169/117/91
10640: 161/106/96 163/95/113 170/109/96 149/104/112 153/111/104 150/107/87 179/120/113 162/105/107 142/78/120 172/104/110 153/110/103 142/91/109 154/93/100 160/100/112 164/115/113 164/90/104
10656: 170/103/105 179/101/119 177/96/124 162/96/122 149/109/105 160/91/110 182/90/108 138/90/100 165/89/118 165/95/86 142/103/99 166/84/93 161/100/113 184/82/121 162/90/129 159/116/113
10672: 174/101/118 176/102/117 171/113/107 164/101/112 181/103/104 135/100/107 172/87/109 175/105/100 152/103/93 160/91/116 156/108/117 160/93/99 159/119/94 163/102/117 167/105/119 135/94/106
10688: 161/106/109 180/93/124 194/124/113 164/98/117 191/105/105 168/91/107 130/102/98 182/106/118 151/93/110 145/95/112 182/105/105 175/86/85 175/88/97 160/85/98 194/105/120 151/104/108
10704: 154/121/126 133/100/99 203/99/117 165/104/102 141/105/127 166/97/93 146/103/100 165/113/96 159/103/107 180/90/99 178/107/98 172/95/112 179/86/92 154/90/90 164/89/98 167/89/104
10720: 147/97/93 160/108/109 159/109/111 159/105/117 173/119/103 157/79/109 163/104/95 147/106/116 171/104/108 158/97/121 149/92/103 162/108/106 164/102/100 184/123/111 151/95/104 169/99/109
10736: 143/99/101 164/110/102 153/103/103 160/93/106 168/98/108 144/80/135 160/108/101 174/99/103 167/102/121 166/100/119 158/91/93 169/122/115 168/120/107 168/106/103 151/88/107 154/98/120
10752: 154/94/134 154/103/98 164/89/131 157/93/125 170/108/104 174/95/116 172/100/102 166/108/136 173/90/97 151/105/109 170/103/112 166/102/112 176/87/103 137/98/101 130/104/119 184/102/106
10768: 147/92/95 168/92/112 158/95/105 156/122/116 151/93/102 151/99/92 159/103/109 167/115/101 164/99/127 140/94/112 184/94/89 158/102/113 172/104/88 154/90/94 181/104/95 168/98/105
10784: 149/104/95 156/86/117 172/110/98 153/94/99 160/102/127 163/113/118 163/102/90 165/85/120 158/101/108 145/100/99 175/101/124 166/92/107 175/112/114 152/109/106 167/101/123 188/101/99
10800: 169/98/109 176/96/82 168/92/125 165/101/106 167/93/111 151/100/130 165/101/121 146/109/99 161/100/90 164/102/106 159/93/106 147/93/94 168/96/116 165/90/126 169/101/120 159/129/111
10816: 132/93/115 159/106/117 143/104/123 160/103/101 160/103/112 146/101/113 160/104/105 162/93/97 181/100/103 153/97/100 149/96/111 156/104/101 167/119/116 131/94/114 158/106/103 174/104/99
10832: 168/103/114 172/96/100 158/103/113 147/103/117 166/103/92 172/97/121 150/91/113 168/104/105 152/93/93 156/93/97 157/88/104 158/97/104 147/101/117 170/97/108 158/103/107 180/98/102
10848: 148/109/96 176/100/105 185/104/106 177/104/109 171/98/117 150/104/106 147/113/107 176/96/105 172/84/108 174/99/110 166/91/100 150/79/89 182/117/93 160/79/89 172/113/111 165/107/106
10864: 174/117/97 170/106/86 153/121/105 160/94/104 158/94/92 192/104/122 157/95/120 144/99/127 167/99/101 166/105/101 152/113/85 162/88/116 160/96/96 151/101/123 153/108/114 148/92/107
10880: 150/84/108 170/89/100 142/111/125 185/106/103 165/104/109 176/78/134 158/105/114 158/97/111 175/96/115 179/97/111 170/97/87 159/109/93 153/87/119 170/87/113 140/94/108 155/124/90
10896: 161/105/101 141/101/102 162/114/110 161/106/99 159/96/97 153/101/108 178/97/95 161/103/100 174/96/128 163/98/106 156/92/98 182/104/109 149/111/93 156/76/94 166/102/108 180/103/112
10912: 178/107/108 169/90/106 154/98/115 156/110/117 188/94/103 160/103/101 148/92/99 182/109/120 152/76/98 172/90/113 157/93/102 163/97/97 168/96/103 166/95/110 173/81/88 167/97/110
10928: 166/106/118 163/88/102 167/96/106 176/101/92 167/102/91 167/99/110 168/104/117 176/107/116 164/98/100 151/107/86 166/102/109 125/92/86 157/99/129 175/101/111 160/93/109 159/118/112
10944: 165/81/102 164/100/122 201/99/108 165/95/123 170/110/113 159/93/92 155/102/113 193/113/108 149/99/98 164/107/113 165/103/95 161/117/111 147/101/101 178/91/105 149/100/99 146/96/95
10960: 160/100/116 160/118/106 170/98/101 150/96/120 157/94/99 161/106/107 182/100/115 168/105/103 168/100/115 169/85/89 148/93/79 150/89/113 174/90/98 168/90/98 148/106/99 160/94/135
10976: 147/95/120 150/100/100 171/107/101 162/98/111 161/110/95 163/95/99 190/108/109 159/102/123 158/87/119 142/92/106 154/101/97 168/96/104 162/108/91 137/103/107 152/88/113 150/116/84
10992: 165/113/96 183/106/99 179/102/119 140/105/107 151/99/104 140/94/99 179/111/127 182/90/116 157/96/99 146/87/113 156/89/100 172/117/93 162/99/99 164/97/107 161/89/108 167/106/95
11008: 163/89/113 159/98/81 173/116/133 155/93/88 161/99/118 177/90/99 155/102/80 165/109/95 171/88/108 161/105/92 159/102/110 152/102/93 155/90/97 163/125/96 162/112/104 163/106/122
11024: 167/91/107 170/116/87 146/90/107 165/110/104 164/94/111 172/105/96 165/101/107 164/100/112 137/105/82 149/102/102 148/79/95 180/115/114 141/88/108 165/104/96 188/112/101 189/110/109
11040: 143/104/115 175/99/101 176/94/116 189/92/113 179/104/98 148/112/90 170/121/112 143/113/114 171/95/112 169/82/108 159/104/100 143/106/98 167/89/111 131/88/102 158/107/107 154/94/93
11056: 157/120/109 182/107/93 143/98/103 155/112/100 155/98/102 158/115/126 152/104/111 178/84/106 172/104/101 185/110/98 167/114/126 152/116/113 193/90/107 151/79/88 167/120/118 163/86/100
11072: 163/107/119 164/89/99 160/96/104 163/111/94 172/109/121 153/106/115 159/106/107 177/110/105 185/105/97 137/117/122 156/97/117 145/91/100 174/105/111 152/101/89 174/86/118 185/108/98
11088: 167/111/104 143/103/101 138/93/124 147/98/108 195/99/101 166/84/112 155/98/107 167/107/114 169/94/98 176/104/122 136/111/101 153/98/100 159/122/100 167/109/115 180/105/101 168/97/93
11104: 172/92/104 129/91/106 136/122/104 168/105/105 141/121/100 153/112/100 168/114/115 172/91/130 149/106/109 153/104/104 166/104/100 151/92/98 148/106/110 172/79/102 162/100/104 150/104/114
11120: 172/92/116 193/116/115 158/100/106 170/96/118 153/113/106 163/101/106 170/96/112 154/85/122 165/100/108 156/96/97 128/101/103 168/99/116 167/103/111 159/102/103 172/104/117 159/89/101
11136: 153/116/103 138/107/128 154/104/106 135/95/111 144/96/105 146/107/102 168/97/108 147/95/104 183/90/100 147/104/85 176/102/116 160/88/113 167/111/119 192/105/121 153/90/119 158/80/115
11152: 149/96/101 154/104/139 133/95/124 173/81/91 157/84/121 147/105/110 164/92/124 171/107/86 158/106/113 172/106/119 184/114/93 169/110/103 175/107/100 153/96/115 163/112/127 169/108/109
11168: 156/115/99 168/107/106 162/101/121 159/119/110 150/104/99 165/93/108 159/90/100 172/111/112 170/90/99 176/92/107 169/105/111 148/111/109 177/100/134 143/110/111 172/101/125 159/97/100
11184: 170/109/115 160/107/125 166/91/109 161/117/95 180/125/102 173/98/116 149/86/98 152/110/125 161/96/109 155/110/117 175/101/99 177/101/117 155/116/131 178/84/102 157/103/114 154/101/110
11200: 152/105/115 160/106/112 148/112/97 165/105/90 151/88/99 167/99/110 172/94/105 145/112/99 157/91/111 141/82/127 165/90/112 159/83/103 145/100/108 140/109/96 154/110/107 164/77/97
11216: 157/84/121 170/112/110 158/96/102 144/87/92 161/100/108 169/107/101 164/91/116 172/112/107 153/100/92 140/106/106 177/100/116 170/108/111 158/118/106 170/114/128 171/111/122 168/93/101
11232: 161/93/97 149/102/105 162/88/97 133/99/112 165/85/110 162/100/118 170/119/110 153/106/103 150/87/107 165/105/100 148/95/117 142/99/87 165/100/109 169/107/90 175/83/100 148/110/107
11248: 151/101/93 173/93/101 194/93/100 169/92/101 163/92/96 164/95/107 180/96/92 148/109/117 173/99/120 177/78/100 144/109/100 187/102/120 155/107/106 166/94/126 146/112/103 160/107/121
11264: 175/94/106 141/107/119 169/94/104 173/103/99 166/98/109 177/95/113 153/100/112 156/109/110 155/102/115 148/113/120 154/80/99 140/100/90 162/91/116 177/102/123 173/109/100 154/97/102
11280: 182/117/106 160/116/125 161/98/91 152/127/125 165/106/97 150/102/112 152/96/103 154/102/110 149/95/91 157/95/103 178/96/126 172/86/113 156/115/113 161/104/98 160/123/103 162/90/93
11296: 146/94/118 170/100/89 147/112/92 173/88/93 157/110/120 163/101/102 151/82/117 157/81/100 184/99/114 155/92/98 152/122/137 155/118/130 157/90/111 168/103/101 164/97/113 157/98/106
11312: 153/94/114 165/92/102 165/99/112 180/107/99 161/114/111 171/102/88 137/106/113 159/101/98 156/87/95 173/102/106 166/98/117 179/116/95 166/103/122 166/89/104 148/117/108 186/94/114
11328: 159/89/96 145/98/115 148/101/95 152/118/108 169/95/90 156/106/100 180/95/119 163/108/111 144/110/91 189/90/113 166/125/115 156/106/97 146/105/116 192/105/105 158/105/118 147/89/120
11344: 159/98/92 160/101/118 138/98/115 181/101/91 158/94/106 167/97/120 158/111/131 167/96/105 164/87/113 172/94/100 187/92/96 158/81/106 180/105/127 142/92/110 185/104/111 156/108/129
11360: 174/95/97 156/89/96 169/94/108 161/109/104 177/92/92 140/128/115 171/97/107 166/97/118 175/105/99 151/104/100 163/85/111 147/102/114 165/94/105 161/91/98 174/103/122 182/99/106
11376: 158/103/104 134/100/93 152/100/109 174/112/109 161/101/108 170/83/94 171/99/121 149/98/109 164/102/121 149/107/125 177/116/103 175/93/116 138/89/111 155/100/100 162/88/114 154/102/120
11392: 175/115/107 169/103/76 163/94/117 170/115/107 162/116/116 169/103/100 174/113/108 187/104/94 166/99/97 151/106/122 184/101/104 157/104/100 178/96/96 158/106/103 164/118/98 158/113/96
11408: 162/108/121 170/101/114 153/112/101 169/108/113 153/106/137 151/110/111 168/100/100 157/106/104 160/114/115 158/121/119 169/90/108 141/102/108 165/99/100 151/110/124 155/112/105 156/116/96
11424: 172/94/110 161/121/116 162/111/107 187/90/97 157/94/105 159/97/92 162/84/111 162/95/118 174/100/110 156/106/114 141/102/108 155/104/121 173/96/105 169/80/110 156/85/119 168/89/125
11440: 167/101/112 161/101/101 182/101/112 143/103/105 137/93/111 160/90/114 179/99/111 173/86/87 145/94/110 160/83/98 190/106/93 150/90/117 153/89/108 165/107/100 158/117/107 138/90/120
11456: 162/105/122 182/98/112 183/98/118 156/114/97 169/95/103 179/111/80 160/85/127 164/107/98 159/92/96 161/91/112 144/90/114 154/111/100 159/101/124 159/107/108 156/103/121 174/83/125
11472: 149/91/93 158/111/120 161/95/101 155/111/101 174/108/128 167/110/103 167/104/108 190/97/104 155/97/93 165/112/107 139/102/108 161/120/123 185/111/100 153/105/133 166/102/93 145/98/81
11488: 146/120/108 133/90/114 158/107/115 175/91/119 156/88/103 151/98/120 162/118/111 154/101/92 163/84/115 154/100/109 154/102/107 160/101/121 164/120/101 164/103/110 164/97/86 139/93/97
11504: 160/96/137 155/107/104 168/93/101 144/106/97 143/99/109 148/99/125 145/95/99 172/94/112 143/89/105 165/102/105 185/118/122 150/98/103 182/93/107 152/114/115 179/98/108 157/102/99
11520: 141/94/113 159/99/99 164/102/86 176/92/117 177/111/128 163/90/113 153/93/96 161/90/99 173/108/103 204/109/99 176/91/94 160/101/122 165/87/115 152/84/111 151/83/106 171/90/116
11536: 170/95/98 161/92/103 153/109/136 171/103/100 178/101/102 179/91/107 160/93/136 173/102/114 154/90/101 156/96/102 156/92/92 166/76/124 168/94/127 200/96/106 164/108/125 162/116/94
11552: 152/90/84 167/113/109 157/93/98 150/95/120 154/103/122 169/109/121 172/95/147 146/108/109 133/114/107 162/103/114 166/98/110 174/101/119 171/91/124 156/94/114 177/91/104 171/86/94
11568: 151/103/130 183/91/117 161/91/96 143/97/121 154/100/121 156/94/104 167/97/95 157/103/109 173/118/103 165/102/111 180/101/139 179/108/99 153/110/109 148/105/90 156/108/130 166/105/109
11584: 163/105/92 181/85/107 166/91/133 170/91/85 171/97/100 165/85/98 155/102/109 161/98/90 169/84/100 169/113/102 174/82/127 170/99/95 180/95/111 169/95/107 160/86/109 159/104/108
11600: 185/105/83 149/99/101 168/104/95 177/102/117 167/96/122 150/98/118 161/86/105 166/86/116 187/99/112 143/97/104 170/87/92 168/110/101 163/91/113 151/89/117 172/102/86 153/99/103
11616: 148/102/106 170/101/109 175/84/116 175/100/116 156/94/102 189/109/118 164/86/105 171/102/113 163/81/90 140/118/109 177/105/97 178/114/118 154/94/91 159/94/105 184/105/135 172/104/110
11632: 161/108/108 114/78/113 174/97/99 194/98/119 149/114/95 142/101/94 156/105/116 139/97/106 169/112/108 187/80/111 172/109/112 162/94/106 152/102/85 158/105/101 148/106/97 163/98/125
11648: 150/89/108 159/111/115 151/98/90 175/116/83 131/90/88 179/101/107 162/93/98 173/94/118 153/88/102 165/91/104 169/102/95 163/103/116 146/66/105 174/97/115 161/100/92 173/106/108
11664: 169/110/104 143/100/107 168/84/89 128/106/104 162/102/127 161/97/123 160/90/108 165/90/111 138/101/115 184/102/115 145/93/114 171/100/104 162/105/87 151/105/96 171/96/108 173/90/96
11680: 172/119/124 152/101/112 169/108/115 154/107/105 165/99/97 146/102/120 173/100/100 150/94/111 148/120/135 144/107/118 157/101/111 152/89/98 152/111/99 174/100/106 149/103/103 176/106/119
11696: 147/98/102 167/98/102 170/118/107 157/103/116 162/85/106 158/108/100 157/88/98 175/100/125 153/85/107 188/97/112 130/114/118 147/105/112 189/100/124 179/101/100 150/91/103 172/119/96
11712: 167/85/107 158/96/104 167/86/101 157/97/105 158/92/105 172/127/94 170/100/119 149/103/112 159/95/106 144/99/96 166/92/106 151/101/118 166/104/102 148/95/113 166/114/111 161/106/117
11728: 168/107/101 171/90/105 165/94/104 137/94/111 160/94/93 166/85/108 166/85/121 154/88/114 156/109/110 148/82/88 162/101/115 165/94/101 181/115/99 169/91/103 161/96/133 167/98/102
11744: 149/64/115 167/106/104 164/107/117 179/91/102 180/90/110 153/108/114 178/95/89 139/100/109 152/94/103 164/95/91 147/109/91 164/118/121 178/93/113 173/101/100 173/103/106 155/107/100
11760: 148/97/119 170/88/99 166/86/115 177/90/106 166/114/108 179/97/126 167/112/104 183/94/94 147/100/121 161/107/105 154/95/111 148/97/99 198/86/124 172/96/107 164/105/105 163/93/103
11776: 152/102/86 176/89/99 167/98/103 160/112/104 159/85/100 162/89/116 174/96/93 177/116/120 145/106/103 172/92/123 183/93/100 172/104/105 214/98/108 153/81/104 147/101/99 146/113/79
11792: 168/76/113 178/93/110 169/117/120 159/90/107 154/89/116 164/105/116 172/118/104 182/99/117 162/94/128 172/106/119 159/87/119 186/107/104 173/93/97 167/108/102 171/114/103 136/93/101
11808: 164/98/123 172/110/96 156/84/107 160/83/90 163/103/105 168/102/116 166/91/107 163/117/115 180/105/107 168/106/94 157/84/102 182/103/115 153/102/117 184/83/89 164/95/91 165/94/105
11824: 172/103/100 149/103/109 159/106/96 160/94/83 165/92/104 151/105/117 167/88/98 155/82/97 179/101/104 168/129/113 157/90/115 173/98/103 153/110/116 154/89/94 182/99/106 171/101/109
11840: 160/106/98 144/99/97 169/119/106 173/110/116 178/109/89 150/100/102 153/105/102 171/100/139 153/104/103 165/85/113 143/91/93 154/99/118 190/115/105 173/93/97 143/93/82 166/112/104
11856: 178/102/109 154/81/101 169/111/112 155/97/120 168/112/110 159/87/99 157/86/89 170/127/95 170/92/103 165/104/108 187/97/116 171/89/115 163/92/118 155/106/114 159/116/104 170/96/110
11872: 184/72/119 185/97/108 166/79/101 150/103/110 177/123/99 165/112/116 167/113/114 153/111/105 150/95/111 163/107/110 178/112/98 166/87/112 190/102/113 174/104/114 134/97/93 165/108/105
11888: 159/98/120 175/115/116 155/80/130 143/75/110 179/104/109 151/104/106 178/87/108 176/99/114 166/88/111 165/98/102 164/102/117 186/123/93 167/107/100 148/108/99 165/108/109 163/114/104
11904: 154/106/113 152/103/118 168/104/120 149/104/121 153/112/96 156/107/122 173/97/99 168/100/103 175/101/115 158/91/128 163/95/102 165/101/117 162/105/101 149/109/102 154/111/110 135/118/120
11920: 168/112/107 167/117/115 161/87/95 167/95/116 158/102/104 157/99/102 159/91/116 171/102/101 169/105/114 184/85/111 179/92/106 151/100/111 154/105/110 164/99/102 180/98/105 169/101/116
11936: 167/109/124 158/103/111 146/107/91 186/99/102 158/112/103 158/106/125 160/104/94 161/104/89 162/92/101 156/120/94 187/97/92 169/96/106 157/99/101 152/106/111 166/118/115 160/107/109
11952: 191/91/111 161/105/111 161/85/109 168/100/108 154/108/113 152/102/104 173/121/113 151/96/113 169/99/119 168/107/106 158/108/91 153/100/114 153/92/102 175/91/113 152/98/94 150/93/102
11968: 159/103/102 144/93/112 134/114/95 182/94/114 155/93/109 157/103/96 164/99/99 156/86/101 158/94/96 155/81/126 140/99/102 138/100/108 180/90/112 148/94/88 171/106/118 151/108/105
11984: 162/96/118 162/109/111 175/96/125 160/94/97 162/103/101 172/93/114 163/92/118 160/87/95 151/101/101 154/121/126 158/105/100 159/111/98 154/107/122 165/104/99 192/110/99 138/97/97
12000: 164/97/103 166/93/105 144/112/114 172/75/107 166/90/103 163/104/105 152/113/125 167/102/118 160/105/91 203/83/123 174/101/113 173/112/120 195/111/123 151/88/100 171/107/115 168/98/106
12016: 169/93/92 183/101/113 158/102/99 152/94/113 156/111/112 159/111/110 160/101/107 153/94/112 167/80/106 149/112/97 156/90/115 187/88/122 171/100/113 162/92/88 179/101/109 163/93/97
12032: 172/101/107 148/106/106 160/93/107 173/87/120 157/98/118 168/95/117 146/98/93 184/94/94 166/88/100 156/96/120 192/97/100 177/95/101 153/103/91 168/99/103 161/102/86 163/84/95
```

Four concrete live Standard-IV 2-block good pairs extracted from Window `10000` (each verified through unmodified FIPS-180-4 39-step compression to arrive at exact `(S17L, S17R)` with exact `W_18` and `F_11` tier):
- Pair 0 (Tier 1, `W18=0x3f089cc5`): `B0=[0xdcab750d,0x41c38ae6,0x3ada99ce,0xca28163e,0xdabdad3e,0xb1292bc5,0x293fa217,0x97eab598,0xa87e301c,0xbb21c928,0xab0a57ba,0xf4c2d47c,0x9176644c,0x7a3c4039,0xa6f043b5,0x35c69d43]`, `M_L=[0xc7b02e1c,0x176a0842,0x574af896,0x96a837db,0x57e3d54e,0x1f1ca155,0x88ede2a0,0xfdd3cb85,0x8cb9a01a,0x7b2acf1d,0x262bdabb,0xbe2c4105,0xf2a6d7e0,0xe4051674,0xc9a01073,0xa720efdc]`
- Pair 1 (Tier 3, `W18=0x81565789`): `B0=[0x049b3c14,0x756f184e,0xfa797f72,0x5be05ff8,0x317e984b,0xa27fe3e4,0x4331475c,0x34d4bd01,0xc363719f,0x6322cb4e,0x8e74cd80,0x833928ef,0x513284bf,0xc9b04585,0xc098a909,0x3a21ed1e]`, `M_L=[0x47b1afbc,0xcf5ebafd,0x7df53782,0x6dc93022,0x93d12ef1,0x26e4825a,0x853721aa,0xc24689db,0x998eeb16,0xb3324442,0xbff3b34f,0x7c744105,0xf2a6d7e0,0xe4051674,0xc9a01073,0xa720efdc]`
- Pair 2 (Tier 3, `W18=0x839a3b0c`): `B0=[0x342d4466,0x99898c1e,0x9c06a8e5,0x2d00502b,0xf3a10833,0x77b1af16,0xdbb84c34,0x8449f0e0,0x44005069,0x02975203,0x977cbc7a,0x8a8ef46f,0x86139f30,0xab9cc84f,0xfefe099b,0x8a7057b9]`, `M_L=[0xc7b1ef2c,0x727b81e1,0x169af656,0x0eb7c4ef,0x8acb6f8f,0x84146ccb,0x93e024de,0x108a0c2c,0x600fb160,0x5328432e,0x5010d1cd,0xbc8c4011,0xf2a6d7e0,0xe4051674,0xc9a01073,0xa720efdc]`
- Pair 3 (Tier 1, `W18=0xa572b441`): `B0=[0xcb03b433,0xaf15c6a7,0x1f4da22e,0xecc33b82,0xbd283409,0xda9f0b3c,0xde04d74a,0x343f7cf2,0x5501d58b,0xd079a1ec,0xd2dcd16d,0x9fc9f70a,0x0a8612f4,0x3ae8a8b0,0x7f82176f,0xeaa03b0f]`, `M_L=[0xc7b12ffc,0x0dd95d29,0x9ff2eaf0,0x7a356868,0x497b5501,0xec6d4180,0x5eec8695,0x3399fff3,0xdd62007f,0x7b120396,0x7fa1458e,0xfe544015,0xf2a6d7e0,0xe4051674,0xc9a01073,0xa720efdc]`

## Appendix A.2: Wave-19C 512 Exact 8-Stratum Means (`U_b_shift41`) and 8 Full 39-Round SFS Collision Witnesses

All `512` exact integer 8-stratum means `U_b_shift41` (`W_b = U_b_shift41 * 2^41 = (1/8) * sum_{k=0..7} N_{b,k}`, `0` truncated blocks under `M_W = 10^21`):
```text
  0: 235380634 167036944 134217765 163644544 144867648 259076624 160881984 247498528
  8: 249793024 257676784 241337888 222823072 134219024 256593568 188399632 242303985
 16: 287196169 178954433 204264320 178791424 190279696 221308200 252724512 260544128
 24: 254249056 289741489 195703888 186369216 192527088 217612944 232535544 134219840
 32: 147649304 178697344 258818048 240980048 237790384 203751888 254542016 201883648
 40: 186646528 163589025 296222720 171222976 207131984 197865721 291558672 199754496
 48: 178712541 182452224 164106464 281108768 134516736 178290688 273852064 180709633
 56: 229486641 230609233 155268376 191357498 204857376 161742849 170918960 220020336
 64: 204015504 205803420 164459312 243681200 203497696 202444800 251151136 195821568
 72: 210109208 318886160 188526832 184029376 178966544 245613200 178954920 249005184
 80: 164339873 217329664 261882896 194248736 197632112 231781568 134217856 224694865
 88: 134518857 204251136 163153777 246785120 206312672 270288400 153789097 221222560
 96: 179492496 142915505 174329873 200028496 204521472 205398192 221253737 194951280
104: 142882112 195967552 295112704 234055697 234983441 191025344 223498128 227386304
112: 248857905 160994761 211104176 198363024 201378096 149431616 152641568 185115296
120: 186680864 186745937 134517874 291317536 134881296 223405800 189519809 297483280
128: 187446496 221831521 212634640 224382976 134516800 164888720 269558816 193855488
136: 270359944 210767872 231078560 187346944 268959761 232118432 202298312 191109185
144: 198742400 218502304 188481565 150994956 230491008 200015888 134217744 223189472
152: 281248160 149967089 222395809 246489160 219481376 217159008 235222361 196258001
160: 155565776 295240033 231915520 247519976 277432432 185636544 231535856 263584000
168: 196899008 134283264 202671024 293672065 134744721 241012736 257904960 162946032
176: 226158240 250093748 252236912 235943040 191136768 279021680 216007728 225912712
184: 203720409 164694233 190718336 153658944 135241249 171196768 211795968 213707336
192: 162732240 341094400 213678152 197117824 199780777 170644064 308241696 161218584
200: 134825344 163434480 221451200 254936208 221323392 195536208 299075624 200311832
208: 240724009 213977680 163397920 295027457 194916296 182285584 227619032 172752896
216: 185115664 289147808 149291008 220729344 184713280 136888601 169869312 243910728
224: 271018688 232816800 257419568 175383888 233493616 142725264 244841096 253756416
232: 135336972 209682704 272605184 215154688 257924072 260278705 159591232 239669265
240: 324180608 152547353 207615024 244710016 177693144 230876224 211812377 281813120
248: 140076800 238289744 184678024 229253264 188322514 208019584 257517584 157286400
256: 186518384 185788464 179251409 196542464 212473344 147457376 134217760 200113008
264: 245366800 201999641 220509912 233513712 204994680 202313692 174629528 211812352
272: 168329376 194302313 185634957 212598976 230629632 169841616 295671129 272630048
280: 205888145 185348129 255095838 139475568 173766064 178257920 160215184 249753600
288: 159682593 227955304 245388680 229389312 142221376 195835704 198166560 231583952
296: 244923616 263112504 164111696 163374304 255463624 174604464 213188608 250234161
304: 186467832 207018089 210798144 196231442 218570832 181313704 192458944 168603648
312: 205824816 218104976 172654696 293260800 136178464 308373416 195824321 346313728
320: 179917120 168822848 250742025 307127752 232453344 170568720 185336953 155721904
328: 195301584 235778708 241522720 239434281 247231760 230031369 151524369 174476840
336: 151040000 212927329 356819600 264418416 158271169 170435408 178663609 159383632
344: 264069928 230700880 201618120 170410128 134353024 191890720 215855336 137101328
352: 145946529 226869577 181674128 258344224 247293017 241967776 231651792 251674897
360: 220861440 243249241 211090873 216563712 174142912 202060632 157591280 304856288
368: 192939008 170297041 198991872 164828656 179373336 223966496 146801840 140509184
376: 250988752 252801040 227694216 231831328 160432272 238613280 174325777 237613056
384: 215374368 204772560 144678912 152843408 192595053 193246224 279197872 176429344
392: 189915840 326839456 245923840 200103608 206910480 151673017 246121172 180407969
400: 145782196 209547728 200359712 215348464 134884368 221729096 216006688 247166416
408: 230212528 184448512 230686728 191661072 252985600 178407696 192488752 162868688
416: 282075392 262938800 239632961 235148224 238465248 225748112 187466928 231162176
424: 185730081 207550144 241338496 197151048 224440960 257091268 259044040 176014720
432: 134534120 176755216 193204329 203210785 206225664 186020576 185647360 272643280
440: 144950312 203423744 135728901 134218785 211138954 180032600 227818680 241612800
448: 219955600 210523560 186648016 156575616 217055232 179483744 191477792 164921360
456: 244151793 187928832 192459912 135065920 238162592 227337182 275583152 185356778
464: 141313184 319721536 192217385 207618064 203816981 134218784 194184864 147793929
472: 135200929 188316344 200336953 145818656 257112720 266465216 187187481 199673520
480: 153891024 226210544 133971993 179976688 144424969 249598080 218383632 139977264
488: 140742240 222019264 238379520 247546896 145277568 259055776 156016800 203423778
496: 205318928 213803121 233407216 275424432 221102841 196275433 218960928 224428032
504: 264028176 141338336 188329984 214688672 192323744 205324944 179450609 138819712
```

Eight lifted full 39-round SFS collision witnesses (one from each stratum `k = 0..7`), verified under unmodified FIPS-180-4 39-step compression (all arriving at exact `(S17L, S17R)` — invariant between unshifted `W_12 = 0x31a6d998` and shifted `W_12 = 0xf2a6d7e0` by the neutral gauge shift) and distinct at 64 rounds:
- Stratum `k=0`: `CV=[0x46a012e3,0x4c62eda0,0x1bc237d0,0x9aff91a0,0x47ee1c71,0x389c0f8f,0xe0d460dd,0x478c8672]`, `M_L=[0xcf228f55,0x743202a8,0x796618b5,0x5ae4e755,0x2b23190b,0xcf64cb8a,0xc9f17086,0xaff1892f,0x013e0914,0x99c7454a,0x7dd2ee08,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0xcf228f55,0x743202a8,0x796618b5,0x5ae4e755,0x2b23190b,0xcf64cb8a,0xc9f17086,0xaff1892f,0x813e0914,0x88c7654a,0xfdd2ee08,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x2029019f,0xc4e13f82,0xb3caef53,0x907c1c27,0x986a42c4,0x44736979,0xf8d53bd7,0xe621be25]`
- Stratum `k=1`: `CV=[0x6c020697,0x650605bd,0x4b9fac23,0x57f0cfa4,0x655cc51d,0xe64eac5b,0xbde39d28,0x296125c7]`, `M_L=[0x69dc5d65,0x83d2da13,0x1f96751e,0xd70c2291,0xd2c0bee0,0xbc38b215,0x93bd81d0,0x5cb63684,0x44de1935,0x5bd89294,0xaf9b026f,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0x69dc5d65,0x83d2da13,0x1f96751e,0xd70c2291,0xd2c0bee0,0xbc38b215,0x93bd81d0,0x5cb63684,0xc4de1935,0x4ad8b294,0x2f9b026f,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x0c664162,0xd7e4083a,0x7bc6446c,0xeeaa1556,0x60673c69,0xa927517e,0x420f5331,0x21870a4c]`
- Stratum `k=2`: `CV=[0xb9a560b5,0x3f772824,0x9c896b8f,0x3f4dd5dc,0x682f1695,0xc94c614a,0xa9983dcb,0x0d088833]`, `M_L=[0x6e5fdc01,0xecba5af0,0x707306ee,0xd827000d,0x2c1a374a,0x14d123a8,0x440d4073,0x2c694e07,0xdc73ba19,0x6e5c2d35,0xd5e8cc72,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0x6e5fdc01,0xecba5af0,0x707306ee,0xd827000d,0x2c1a374a,0x14d123a8,0x440d4073,0x2c694e07,0x5c73ba19,0x5d5c4d35,0x55e8cc72,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x5b259416,0xb5c02599,0xe1d65817,0xb21e18b2,0x2ed4989d,0x3a831aa2,0x38c64270,0xadf86d82]`
- Stratum `k=3`: `CV=[0x6ccd64d2,0x50db4cbb,0x8caf2d8a,0x27a51775,0x8a9e147a,0xc8b879ce,0x1104a4b0,0xd4c491b9]`, `M_L=[0x54e558b7,0x9f80be15,0x869ce879,0xa52694ad,0x3d6729ce,0x425a241b,0xc1a248e5,0xcc0d939a,0xe60a4d90,0xdb7e43e6,0x5cb6bea1,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0x54e558b7,0x9f80be15,0x869ce879,0xa52694ad,0x3d6729ce,0x425a241b,0xc1a248e5,0xcc0d939a,0x660a4d90,0xca7e63e6,0xdcb6bea1,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x0ac00caf,0xb48b4981,0x95128671,0xad4fa34f,0xecc5ce4a,0x886ec553,0x459eb408,0x4cc1aab3]`
- Stratum `k=4`: `CV=[0x2f73b2cc,0x461be186,0xf246f597,0x528a9595,0xbb15398d,0x2da01ae1,0x22124a32,0x353018be]`, `M_L=[0xb8c124c7,0x685da929,0x30fc8a41,0x248a44f7,0x7799286d,0x87b546a2,0xc5dd75a2,0x464a99b7,0x81689d0a,0x595b94d4,0xc6ac74a2,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0xb8c124c7,0x685da929,0x30fc8a41,0x248a44f7,0x7799286d,0x87b546a2,0xc5dd75a2,0x464a99b7,0x01689d0a,0x485bb4d4,0x46ac74a2,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0xb4cf2ad8,0x00121f48,0x73c08562,0x3a87c199,0x9aea539c,0x44f9ccff,0x099a2aab,0xe364c15f]`
- Stratum `k=5`: `CV=[0xeb043ea2,0x3ba33650,0x1ce831a7,0xf2c23d5a,0x77c79ffb,0x60c9a437,0xf0ac6422,0x6f6c01f8]`, `M_L=[0x5b91027d,0x25c79a5a,0xf7b03575,0x3ad8caf0,0x4ae996f9,0x60e04df6,0x65728aba,0x9fd5f0c7,0xa71734fd,0x95b71670,0xb7ec8cac,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0x5b91027d,0x25c79a5a,0xf7b03575,0x3ad8caf0,0x4ae996f9,0x60e04df6,0x65728aba,0x9fd5f0c7,0x271734fd,0x84b73670,0x37ec8cac,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x621018c1,0x5c667768,0xe2bc9f2e,0x533261e6,0x2abdaf47,0x981d3a36,0x517ec100,0x03ab4578]`
- Stratum `k=6`: `CV=[0xeb4b4bff,0xe19a717a,0xe06a1af5,0x72ef6625,0x5753b95e,0xb1fbd25a,0x7dc28142,0xb6ce14b2]`, `M_L=[0x4b52b447,0x23acf3ef,0x4c4fe552,0x3881beec,0x381ca76c,0x658bdee4,0xee4eb8c5,0x87a68ae8,0xccc021b9,0x15924a43,0x5e055dcc,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0x4b52b447,0x23acf3ef,0x4c4fe552,0x3881beec,0x381ca76c,0x658bdee4,0xee4eb8c5,0x87a68ae8,0x4cc021b9,0x04926a43,0xde055dcc,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x0c41a2c2,0xc96ba400,0x74815ff0,0xdfa8ff7c,0xb851c43f,0x0d5f90ba,0x2d2466df,0xee5b683a]`
- Stratum `k=7`: `CV=[0xd4fb3332,0xb2cc4dcf,0xba61191f,0xe2ecd46a,0xa9957a09,0x8fad968d,0xaccfa778,0x4ed5c716]`, `M_L=[0xc52f2d8a,0xcc1855a2,0x7568ad2d,0xcda89e3c,0x8b0c3cf3,0xe32df9f5,0x829b1956,0xaeec8942,0xc04e9dbf,0x390b5758,0x8ad352e7,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0xc52f2d8a,0xcc1855a2,0x7568ad2d,0xcda89e3c,0x8b0c3cf3,0xe32df9f5,0x829b1956,0xaeec8942,0x404e9dbf,0x280b7758,0x0ad352e7,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x83b2bf39,0x080ff32c,0x805e3458,0x309725d6,0xec9f20d6,0xcbb76ac2,0x73eae8ef,0x05c75cc5]`

## Appendix G.ADV: Exhibited Freestanding Offline Advice Discovery (`p0_discover_advice_bounded_v20.c`) and Complete Offline Construction Lineage

`p0_discover_advice_bounded_v20.c` (SHA-256 `9076b3ccae36196a9d410375fef01864d4e2b5f959580873818d2714e357d805`, `372` lines) compiles freestanding (`gcc -std=c11 -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage -Wall -Wextra -Werror -Wuninitialized -c`) with `0` warnings, empty `nm -u`, `.text = 37,124 B`, `.bss = 765,904 B <= 2^15` 256-bit words (`ab = 15`), `.rodata = 144 B` (`D_PROF[36]`), total ELF `806,426 B`, worst-case call-chain stack `<= 4,528 B` (`0` recursion, `0` indirect calls; total `<= 810,954 B < 1 MiB`, flat word address `<= 24,077 < 2^15`), runs cleanly under `ASan+UBSan` and `-O3` (`2x H1 == H2`) using `313,037,064` steps (`14,049x` below `CAP_DISC_STEPS = 2^42`), and deterministically outputs the exact 256-byte `ADV_MEM[8]` (SHA-256 `ea3ac01995dba32a23909c29da8526217a3e134b1b6cc656045407f33dd1559b`).

**Complete offline construction & non-uniform advice disclosure (`collision-gates-v3`):**
- **Non-uniform advice (`400 B <= 512 B`, `nonuniform_advice_log2_bytes = 9`):** Online `r39_v20_freestanding.c` loads `256 B` `ADV_MEM[8]` (`.data`, verified by FNV-1a and Steps `12..17` FIPS replay in `phase_P0a_find_core`), and offline `p0_discover_advice_bounded_v20.c` embeds `144 B` `D_PROF[36]` (`.rodata`, the `190324_W12_E18Z` differential trail and L2 index profile `i9_l2=63, i13_l2=27`).
- **Four offline construction phases — ALL charged in `gate-ledger.json` (`ab = 15`, `<= 1 MiB`):**
  1. **Phase D0 (Differential Trail & `D_PROF[36]` Discovery):** Bounded Q4BP SAT discovery (`0xplemonade/hash-trail-atlas`, `< 2^38` propagation steps); charged conservatively at `CAP_TRAIL_STEPS = 2^42` steps.
  2. **Phase D1+D2+D3a (Exhibited `p0_discover_advice_bounded_v20.c`):** Reconstructs all shifted core words, `best_delta = 0x3f0001b8`, `32,768` `W_11`, `128` `kap`, `4` aligned `F_0` cosets, `756` shared rows, and exact invariant Stage-D3 parameters (`g = 4`, `min_na = 403`, `min_nr = 792`, `ru5_p1_and = 24`, `ru5_p1_or = 10`) plus a fast 1.5s bounded Paar+LNS demo (`2,060` S3b, `203/100` ru5) in `313,037,064` steps; charged at full `CAP_DISC_STEPS = 2^42` steps.
  3. **Phase D3b (Extended Paar+LNS Circuit Synthesis for Online `.text` `S3b` and Joint-Reuse `ru5`):** Runs the exact same symbolic GF(2) + greedy guess (`g = 4`) + Paar CSE + dead-node-compacting overlap-LNS optimizer over the `min_na = 403, min_nr = 792` 7-of-11 check masks (selecting `msk = 0x70f`, `24` Paar seeds + `1,000..4,000` LNS iterations -> `1,418 xor256 + 403 and256 + 223 or256 = 2,044` S3b gates) and joint Phase-1/Phase-2 XOR-wire reuse for `ru5` (`64` Paar seeds + `1,000` LNS iterations -> `157 xor1 + 24 and1 + 10 or1 = 191` Phase-1 + `81` Phase-2 gates), verified bit-exact by `DAG_EQ` + exhaustive/Monte Carlo tests (`< 2^37` steps); charged conservatively at a full extra `CAP_SYNTH_STEPS = 2^42` steps! The emitted straight-line circuits reside inside `.text` (`441,477 B`) and are counted in `memory_log2_bytes = 20`.
  4. **Phase P0a+P1P2 (Online Binary Startup):** `phase_P0a_find_core()` + `phase_P1_P2_build_k4()` inside `OFF_SCRATCH` (`10,544 B <= 2^15` words, `ab = 15`), bounded conservatively below by `+ 2^27` loads, `+ 2^27` stores, and `+ 2^29` `neutral_caps(K)`.

```c
/* ============================================================================
 * p0_discover_advice_bounded_v20.c -- Exhibited Freestanding Offline Advice & Filter Discovery (190324_lean_base, Appendix G.ADV)
 *  - Stage D1: Reconstructs & FIPS-verifies all 14 core words (A4..A7,E8..E11,W12..W15,G16,G17), S17L/S17R, dW[18..23]==0,
 *    S18_E_MASK/E18[17]==0 from D_DELTA16[8..12] + compact 190324_W12_E18Z differential/L2 profile (0 output words).
 *  - Stage D2: Sweeps 256 neutral (E8,A4,W12) gauge shifts -> best_delta=0x3f0001b8, 32,768 W11s, unique mid11=0x3de,
 *    4 kap_lo11, exact 32 kap_hi10, zero-hint DP beam top-4 F0 cosets, and 756 shared rows across all 4 cosets.
 *  - Stage D3: Zero-hint GF(2) symbolic propagation + greedy guess-set + Paar CSE + bounded LNS for b=31 g10 bb6 sgn=6 S3b & ru5.
 *  - CAP_DISC_STEPS=2^42; static DISC_MEM (<=1 MiB, ab=15); zero libc/FP/recursion/VLA/indirect calls; nm -u EMPTY.
 *  - Build: gcc -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage -Wall -Wextra -Werror -Wuninitialized -c
 * ============================================================================ */
#include <stdint.h>
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;
#define CAP_DISC_STEPS (1ULL << 42)
#define F(i,n) for(u32 i=0u;i<(n);i++)
#define B(x,k) (((x)>>(k))&1u)
#define CHG(s,c) do{if(!d_chg((s),(c))){return 0;}}while(0)
#define CHGU(s,c) do{if(!d_chg((s),(c))){return 0u;}}while(0)
#define CK(s) if(*(s)>=CAP_DISC_STEPS){return 0;}
#define FE(f,id) F(_w,LF_W)for(u64 _v=(f).w[_w];_v;_v&=(_v-1ULL)){u32 id=(_w<<6u)+d_ctz64(_v);
enum{LF_W=10u,S15_MAXA=600u,S15_MAXR=896u,S15_HT=32768u,S15_HM=32767u,S15_MAXO=20480u,D2_NSAMP=512u,D2_BEAM=16u,LNS_W=8u,LNS_MAXN=2176u,LNS_VHT=8192u,LNS_PHT=256u,LNS_MAXM=64u};

static const u32 D_K39[20]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu};
static const u32 D_DELTA16[16]={0u,0u,0u,0u,0u,0u,0u,0u,0x80000000u,0xef002000u,0x80000000u,0xebfbcaa8u,0xffdfb000u,0u,0u,0u};
static const u32 D_PROF[36]={0x10f41dc0u,0x09800000u,0xad72f80bu,0x7ff80040u,0x1ff3fe40u,0xf9fe0000u,0xf77425c0u,0x52930817u,0x80080040u,0x200c0240u,0x0a020000u,
 0xf0f01fc0u,0x6d7072b5u,0xdcd80280u,0x787bffffu,0xb386d1f0u,0x00fac803u,0x1117e040u,0x9ef38db7u,0x7f280680u,0x89840001u,0x54793610u,0x01053803u,
 0x3ecb910cu,0x01e043dau,0xb7f60835u,0x01f8fe30u,0xe604ffb0u,0x0a802fc8u,0x7d6e32b5u,0xf1493788u,0x440ffaddu,0x3bf31fbcu,0x7a3f9d4cu,0x81080dbfu,0x000006ffu};

static inline int d_chg(u64 *s,u64 c){if(*s+c>CAP_DISC_STEPS){*s=CAP_DISC_STEPS;return 0;}*s+=c;return 1;}
static inline u32 d_rr(u32 x,u32 n){return (x>>n)|(x<<(32u-n));} static inline u32 d_S0(u32 x){return d_rr(x,2u)^d_rr(x,13u)^d_rr(x,22u);} static inline u32 d_S1(u32 x){return d_rr(x,6u)^d_rr(x,11u)^d_rr(x,25u);}
static inline u32 d_s0(u32 x){return d_rr(x,7u)^d_rr(x,18u)^(x>>3u);} static inline u32 d_s1(u32 x){return d_rr(x,17u)^d_rr(x,19u)^(x>>10u);} static inline u32 d_S(u32 x,int q){return q?d_S1(x):d_S0(x);}
static inline u32 d_ch(u32 x,u32 y,u32 z){return (x&y)^((~x)&z);} static inline u32 d_maj(u32 x,u32 y,u32 z){return (x&y)^(x&z)^(y&z);}
static inline u32 d_dch(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return d_ch(x+dx,y+dy,z+dz)-d_ch(x,y,z);} static inline u32 d_dmaj(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return d_maj(x+dx,y+dy,z+dz)-d_maj(x,y,z);}
static inline u32 d_pa(u32 ev,u32 ap,u32 a1,u32 a2,u32 a3){return ev-(ap-d_S0(a1)-d_maj(a1,a2,a3));} static inline u32 d_par(u32 x){x^=x>>16u;x^=x>>8u;x^=x>>4u;return (0x6996u>>(x&15u))&1u;}
static inline u32 d_msb(u32 x){u32 r=0u;if(x>>16u){x>>=16u;r+=16u;}if(x>>8u){x>>=8u;r+=8u;}if(x>>4u){x>>=4u;r+=4u;}if(x>>2u){x>>=2u;r+=2u;}return r+(x>>1u);} static inline u32 d_ctz(u32 x){return d_msb(x&(0u-x));}
static inline u32 d_pop(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=x>>8u;return (x+(x>>16u))&0x3fu;}
static inline u32 d_pop64(u64 x){return d_pop((u32)x)+d_pop((u32)(x>>32u));} static inline u32 d_ctz64(u64 x){u64 l=x&(0ULL-x);return (l>>32u)?(32u+d_msb((u32)(l>>32u))):d_msb((u32)l);}
static inline u64 d_sm64(u64 *st){u64 z=(*st+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30u))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27u))*0x94d049bb133111ebULL;return z^(z>>31u);}
static inline int d_chk(u32 x,u32 dx,u32 xx,u32 ds,int q){u32 p=x+dx;return (x^p)==xx&&(d_S(p,q)-d_S(x,q))==ds;}

typedef struct{u32 val[33];u8 ch[32],br[33];int st;}chz_cur_t; typedef struct{u32 a10[33],a11[33];u8 ch[32],b14[33],b13[33],b12[33];int st;}a1011_cur_t;
typedef struct{u64 w[LF_W];u8 c;}lf_t; typedef struct{u32 bm[32],bk,bu;lf_t br[32],bv[32],ck[12];u8 nc;}sym_t;
typedef struct{u16 a[LNS_MAXN],b[LNS_MAXN],ord[LNS_MAXN],lmap[640],tnd[S15_MAXR];u8 al[LNS_MAXN],ist[LNS_MAXN];u64 vc[LNS_MAXN][LNS_W];u16 topo[LNS_MAXN],stk[LNS_MAXN],c_hd[LNS_MAXN],c_to[LNS_MAXN*2u],c_nx[LNS_MAXN*2u];u16 rep[LNS_MAXM][64],loc_id[960],loc_a[960],loc_b[960],S_arr[LNS_MAXM],bkt_h[513],bkt_s[513],bkt_n[LNS_MAXN],vht[LNS_VHT],pht[LNS_PHT],popc[LNS_MAXN],gid[LNS_MAXN];u8 inR[LNS_MAXN],inD[LNS_MAXN],ind[LNS_MAXN],rln[LNS_MAXM],pdone[LNS_MAXM];u64 ref_vc[S15_MAXR][LNS_W];}s15_lns_t;
typedef struct{lf_t aa[S15_MAXA],ab[S15_MAXA],bc[32][11],ru_u[32];sym_t sb,st,tmp;u16 hc[S15_HT],ho[S15_MAXO],ties[4096],rdat[S15_MAXR][32];u32 hk[S15_HT],brow[32],eqm[13];u8 act[S15_MAXA],eqc[13],rlen[S15_MAXR],gs_ty[16][5],gs_bt[16][5],ngs,best_g;u32 na,bv;s15_lns_t lns;}s15_t;
typedef struct{u32 dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMaj[19],dW[19],rpm[32],req_m[64],rows[32],vecs[24],a_pm[3][32],e_pm[3][32];u8 rpr[32],rph[32],req_r[64],a_pr[3][32],e_pr[3][32],a_ph[3][32],e_ph[3][32];u32 e9_l[64],e10_l[64],e11_l[64],e12_l[64],e13_l[64],a9_l[64],a13_l[64],e17_l[256],ec_e9[64],ec_e10[64],ec_e11[64],ec_e12[64],ec_e13[64],ws[3][64],as[3][64],es[3][64],A[19],E[19],W[19];}d1_scr_t;
typedef struct{u32 samp_a3[D2_NSAMP],samp_c6[D2_NSAMP],samp_e7[D2_NSAMP],b_eta[D2_BEAM],nb_eta[D2_BEAM*2u],e8_list[256];u64 nb_sc[D2_BEAM*2u];u32 dp_cur[D2_BEAM][D2_NSAMP][4],dp_nxt[D2_BEAM*2u][D2_NSAMP][4];u8 mid_seen[2048],lo_seen[2048],hi_seen[1024],row_bm[4][1024];}d2_scr_t;
typedef struct{union{d1_scr_t d1;d2_scr_t d2;s15_t s15;}u;u32 e8_pm[32];u8 e8_pr[32],e8_ph[32];u32 dE8,xE8,dS1_8,dE9,dE10,dCh10,dCh11,dW11,dW12;u32 A4,A5,A6,A7,A8,E8,E9,E10,E11,F8,F9,F10,F11,W12,W13,W14,W15,G16,G17,S17L[8],S17R[8],r2m,r2v,w_fix_m,w_fix_v,best_delta,F0_cosets[4];u32 out_mid11,out_kap_lo11[4],out_n_va3,out_n_hi10,out_n_rows,out_s3b_g,out_s3b_msk,out_s3b_xor,out_s3b_and,out_s3b_or,out_s3b_tot;u32 out_ru5_p1_xor,out_ru5_p1_and,out_ru5_p1_or,out_ru5_p1_tot,out_ru5_p2_xor,out_ru5_p2_tot;u64 out_steps,out_adv[8][4];}disc_mem_t;
static disc_mem_t DISC_MEM;
_Static_assert(sizeof(disc_mem_t)<=32768u*32u,"DISC_MEM <= 2^15 u256 words (ab=15)");

/* ---- Stage D1: GF(2) RREF, Ch/Maj Depth-Indexed Cursors & FIPS Verification ---- */
static int d_rref(d1_scr_t *d,u32 dx,u32 xx,int q,u32 dl,u32 pm[32],u8 pr[32],u8 ph[32],u64 *sp){
 CHG(sp,8ULL);u32 n=0u,c=xx^dx,cy=d_S(xx,q)^dl;F(b,31u){if(B(dx,b)!=B(c,b)){d->req_m[n]=(1u<<b);d->req_r[n++]=(u8)B(c,b+1u);}}F(b,32u){d->rows[b]=0u;}
 F(j,32u){CHG(sp,1ULL);u32 v=d_S(1u<<j,q);F(b,32u){if(B(v,b)){d->rows[b]|=(1u<<j);}}}
 F(b,31u){if(B(dl,b)!=B(cy,b)){d->req_m[n]=d->rows[b];d->req_r[n++]=(u8)B(cy,b+1u);}}F(b,32u){pm[b]=0u;pr[b]=ph[b]=0u;}
 F(i,n){u32 mv=d->req_m[i];u8 rv=d->req_r[i];while(mv){CHG(sp,1ULL);u32 hi=d_msb(mv);if(ph[hi]){mv^=pm[hi];rv^=pr[hi];}else{pm[hi]=mv;pr[hi]=rv;ph[hi]=1u;break;}}if(!mv&&rv){return 0;}}return 1;}
static u32 d_basis(u32 pm[32],u8 pr[32],const u8 ph[32],u32 *bo,u32 vecs[24],u64 *sp){
 F(hi,32u){CHGU(sp,1ULL);if(ph[hi]){F(h2,32u){if(h2!=hi&&ph[h2]&&B(pm[h2],hi)){pm[h2]^=pm[hi];pr[h2]^=pr[hi];}}}}u32 base=0u,nf=0u;F(hi,32u){if(ph[hi]&&pr[hi]){base|=(1u<<hi);}}
 F(fb,32u){CHGU(sp,1ULL);if(!ph[fb]){u32 v=(1u<<fb);F(hi,32u){if(ph[hi]&&B(pm[hi],fb)){v|=(1u<<hi);}}if(nf<24u){vecs[nf++]=v;}}}*bo=base;return nf;}
static u32 d_enum(d1_scr_t *d,u32 dx,u32 xx,int q,u32 dl,u32 out[],u32 mx,u64 *sp){
 if(!d_rref(d,dx,xx,q,dl,d->rpm,d->rpr,d->rph,sp)){return 0u;}u32 base=0u,nf=d_basis(d->rpm,d->rpr,d->rph,&base,d->vecs,sp),cnt=1u;out[0]=base;
 F(k,nf){if(cnt*2u>mx){return 0u;}F(i,cnt){CHGU(sp,1ULL);out[cnt+i]=out[i]^d->vecs[k];}cnt<<=1;}u32 n=0u;F(i,cnt){CHGU(sp,1ULL);if(d_chk(out[i],dx,xx,dl,q)){out[n++]=out[i];}}return n;}
static u32 d_ch_x(d1_scr_t *d,u32 dx,u32 xx,u32 dl,u32 y,u32 dy,u32 z,u32 dz,u32 tgt,u32 out[],u32 mx,u64 *sp){
 if(!d_rref(d,dx,xx,1,dl,d->rpm,d->rpr,d->rph,sp)){return 0u;}u32 yp=y+dy,zp=z+dz,val[33],n=0u;u8 ch[32],br[33];F(i,32u){ch[i]=0u;}val[0]=0u;br[0]=0u;int b=0;
 while(b>=0&&n<mx){CHGU(sp,1ULL);if(b==32){if(d_chk(val[32],dx,xx,dl,1)&&d_dch(val[32],dx,y,dy,z,dz)==tgt){out[n++]=val[32];}b--;continue;}
  if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,xb=ch[b]++,nv=val[b]|(xb<<u);if(d->rph[b]&&d_par(nv&d->rpm[b])!=d->rpr[b]){continue;}
  int df=(int)B((xb^B(xx,u))?yp:zp,u)-(int)B(xb?y:z,u)-(int)br[b];if((u32)(df&1)!=B(tgt,u)){continue;}val[b+1]=nv;br[b+1]=(u8)(df<0);if(b+1<32){ch[b+1]=0u;}b++;}return n;}
static int d_next_ch_z(const u32 pm[32],const u8 pr[32],const u8 ph[32],u32 dz,u32 xz,u32 dl,u32 x,u32 dx,u32 y,u32 dy,u32 tgt,chz_cur_t *c,u32 *zo,u64 *sp){
 u32 xp=x+dx,yp=y+dy;int b;if(!c->st){c->st=1;c->val[0]=0u;c->br[0]=0u;F(i,32u){c->ch[i]=0u;}b=0;}else{b=31;}
 while(b>=0){CHG(sp,1ULL);if(b==32){if(d_chk(c->val[32],dz,xz,dl,1)&&d_dch(x,dx,y,dy,c->val[32],dz)==tgt){*zo=c->val[32];return 1;}b--;continue;}
  if(c->ch[b]>=2u){c->ch[b]=0u;b--;continue;}u32 u=(u32)b,zb=c->ch[b]++,nv=c->val[b]|(zb<<u);if(ph[b]&&d_par(nv&pm[b])!=pr[b]){continue;}
  int df=(int)(B(xp,u)?B(yp,u):(zb^B(xz,u)))-(int)(B(x,u)?B(y,u):zb)-(int)c->br[b];if((u32)(df&1)!=B(tgt,u)){continue;}c->val[b+1]=nv;c->br[b+1]=(u8)(df<0);if(b+1<32){c->ch[b+1]=0u;}b++;}return 0;}
static int d_has_a1011(const d1_scr_t *d,u32 a13,u32 a12,u32 a9,u32 M12,u64 *sp){
 u32 a13p=a13+d->dA[13],a9p=a9+d->dA[9];u8 r=1u;F(b,32u){CHG(sp,2ULL);u32 b12=B(a12,b),b12p=b12^B(d->xA[12],b),bm=B(M12,b),b13=B(a13,b),b13p=B(a13p,b),b9=B(a9,b),b9p=B(a9p,b),d14=B(d->dMaj[14],b),d13=B(d->dMaj[13],b),d12=B(d->dMaj[12],b),x10=B(d->xA[10],b);u8 nr=0u;
  F(ab,4u){u32 u10=ab&1u,u11=ab>>1u,u10p=u10^x10;if(((b12&u11)^(b12&u10)^(u11&u10))!=bm){continue;}
   int m13=(int)((b12p&u11)^(b12p&u10p)^(u11&u10p))-(int)bm,m14=(int)((b13p&b12p)^(b13p&u11)^(b12p&u11))-(int)((b13&b12)^(b13&u11)^(b12&u11)),m12=(int)((u11&u10p)^(u11&b9p)^(u10p&b9p))-(int)((u11&u10)^(u11&b9)^(u10&b9));
   F(s,8u){if(B(r,s)){int f4=m14-(int)(s>>2u),f3=m13-(int)((s>>1u)&1u),f2=m12-(int)(s&1u);if((u32)(f4&1)==d14&&(u32)(f3&1)==d13&&(u32)(f2&1)==d12){nr|=(u8)(1u<<(((f4<0)<<2)|((f3<0)<<1)|(f2<0)));}}}}r=nr;if(!r){return 0;}}return 1;}
static int d_next_a1011(const d1_scr_t *d,u32 a13,u32 a12,u32 a9,u32 M12,a1011_cur_t *c,u32 *a10o,u32 *a11o,u64 *sp){
 u32 a13p=a13+d->dA[13],a9p=a9+d->dA[9];int b;if(!c->st){c->st=1;c->a10[0]=c->a11[0]=0u;c->b14[0]=c->b13[0]=c->b12[0]=0u;F(i,32u){c->ch[i]=0u;}b=0;}else{b=31;}
 while(b>=0){CHG(sp,1ULL);if(b==32){*a10o=c->a10[32];*a11o=c->a11[32];return 1;}if(c->ch[b]>=4u){c->ch[b]=0u;b--;continue;}
  u32 u=(u32)b,ab=c->ch[b]++,u10=ab&1u,u11=ab>>1u,u10p=u10^B(d->xA[10],u),b12=B(a12,u),b12p=b12^B(d->xA[12],u),bm=B(M12,u);if((u==0u&&u10!=0u)||((b12&u11)^(b12&u10)^(u11&u10))!=bm){continue;}
  int f3=(int)((b12p&u11)^(b12p&u10p)^(u11&u10p))-(int)bm-(int)c->b13[b];if((u32)(f3&1)!=B(d->dMaj[13],u)){continue;}u32 b13=B(a13,u),b13p=B(a13p,u),b9=B(a9,u),b9p=B(a9p,u);
  int f4=(int)((b13p&b12p)^(b13p&u11)^(b12p&u11))-(int)((b13&b12)^(b13&u11)^(b12&u11))-(int)c->b14[b];if((u32)(f4&1)!=B(d->dMaj[14],u)){continue;}
  int f2=(int)((u11&u10p)^(u11&b9p)^(u10p&b9p))-(int)((u11&u10)^(u11&b9)^(u10&b9))-(int)c->b12[b];if((u32)(f2&1)!=B(d->dMaj[12],u)){continue;}
  c->a10[b+1]=c->a10[b]|(u10<<u);c->a11[b+1]=c->a11[b]|(u11<<u);c->b14[b+1]=(u8)(f4<0);c->b13[b+1]=(u8)(f3<0);c->b12[b+1]=(u8)(f2<0);if(b+1<32){c->ch[b+1]=0u;}b++;}return 0;}
static u32 d_step_w(d1_scr_t *d,u32 r,u64 *sp){
 CHGU(sp,1ULL);u32 A1=d->A[r-1u],A2=d->A[r-2u],A3=d->A[r-3u],E1=d->E[r-1u],E2=d->E[r-2u],E3=d->E[r-3u],t1=d->E[r-4u]+d_S1(E1)+d_ch(E1,E2,E3)+D_K39[r],ba=t1+d_S0(A1)+d_maj(A1,A2,A3),be=d->A[r-4u]+t1;
 if(d_dch(E1,d->dE[r-1u],E2,d->dE[r-2u],E3,d->dE[r-3u])!=d->dCh[r]||d_dmaj(A1,d->dA[r-1u],A2,d->dA[r-2u],A3,d->dA[r-3u])!=d->dMaj[r]){return 0u;}
 u32 Ap1=A1+d->dA[r-1u],Ap2=A2+d->dA[r-2u],Ep1=E1+d->dE[r-1u],Ep2=E2+d->dE[r-2u],idx=r-14u,nsol=0u,wl[33];u8 ch[32],ca[33],ce[33],cc[33],cm[33];F(i,32u){ch[i]=0u;}wl[0]=0u;ca[0]=ce[0]=cc[0]=cm[0]=0u;int b=0;
 while(b>=0&&nsol<64u){CHGU(sp,1ULL);if(b==32){u32 wv=wl[32],ar=ba+wv,er=be+wv;
   if(d_chk(ar,d->dA[r],d->xA[r],d->dS0[r],0)&&d_chk(er,d->dE[r],d->xE[r],d->dS1[r],1)&&(r!=16u||(d_s1(wv+d->dW[16])-d_s1(wv))==(0u-d->dW[11]))){d->ws[idx][nsol]=wv;d->as[idx][nsol]=ar;d->es[idx][nsol]=er;nsol++;}b--;continue;}
  if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,wb=ch[b]++,sa=B(ba,u)+wb+ca[b],se=B(be,u)+wb+ce[b],nw=wl[b]|(wb<<u);
  if((d->a_ph[idx][b]&&d_par((ba+nw)&d->a_pm[idx][b])!=d->a_pr[idx][b])||(d->e_ph[idx][b]&&d_par((be+nw)&d->e_pm[idx][b])!=d->e_pr[idx][b])){continue;}
  u32 eb=se&1u,ab=sa&1u,ep=eb^B(d->xE[r],u),ap=ab^B(d->xA[r],u);int dfc=(int)B(ep?Ep1:Ep2,u)-(int)B(eb?E1:E2,u)-(int)cc[b];if((u32)(dfc&1)!=B(d->dCh[r+1u],u)){continue;}
  int dfm=(int)B(ap?(Ap1|Ap2):(Ap1&Ap2),u)-(int)B(ab?(A1|A2):(A1&A2),u)-(int)cm[b];if((u32)(dfm&1)!=B(d->dMaj[r+1u],u)){continue;}
  wl[b+1]=nw;ca[b+1]=(u8)(sa>>1u);ce[b+1]=(u8)(se>>1u);cc[b+1]=(u8)(dfc<0);cm[b+1]=(u8)(dfm<0);if(b+1<32){ch[b+1]=0u;}b++;}return nsol;}
static int d_s14_17(d1_scr_t *d,u32 n17,u64 *sp){
 u32 n14=d_step_w(d,14u,sp);F(i4,n14){d->A[14]=d->as[0][i4];d->E[14]=d->es[0][i4];d->W[14]=d->ws[0][i4];u32 n15=d_step_w(d,15u,sp);
  F(i5,n15){d->A[15]=d->as[1][i5];d->E[15]=d->es[1][i5];d->W[15]=d->ws[1][i5];u32 n16=d_step_w(d,16u,sp);
   F(i6,n16){d->A[16]=d->as[2][i6];d->E[16]=d->es[2][i6];d->W[16]=d->ws[2][i6];if((d_s0(d->W[16]+d->dW[16])-d_s0(d->W[16])+0x06020000u)!=0u){continue;}
    u32 t1=d->E[13]+d_S1(d->E[16])+d_ch(d->E[16],d->E[15],d->E[14])+D_K39[17],ba=t1+d_S0(d->A[16])+d_maj(d->A[16],d->A[15],d->A[14]),be=d->A[13]+t1;
    F(i7,n17){CHG(sp,1ULL);u32 e17=d->e17_l[i7],w17=e17-be,a17=ba+w17;if((d_s1(w17+d->dW[17])-d_s1(w17))!=(0u-d->dW[12])||(d_s0(w17+d->dW[17])-d_s0(w17)+d->dW[16])!=0u){continue;}
     if(d_dch(e17,d->dE[17],d->E[16],d->dE[16],d->E[15],d->dE[15])==d->dCh[18]&&d_dmaj(a17,0u,d->A[16],d->dA[16],d->A[15],d->dA[15])==d->dMaj[18]){d->A[17]=a17;d->E[17]=e17;d->W[17]=w17;return 1;}}}}}return 0;}
static void d_fips_step(const u32 st[8],u32 k,u32 w,u32 out[8]){u32 t1=st[7]+d_S1(st[4])+d_ch(st[4],st[5],st[6])+k+w,t2=d_S0(st[0])+d_maj(st[0],st[1],st[2]);out[0]=t1+t2;out[1]=st[0];out[2]=st[1];out[3]=st[2];out[4]=st[3]+t1;out[5]=st[4];out[6]=st[5];out[7]=st[6];}
static int d2_derive_r2(u32 e9,u32 f9,u32 e8,u32 f8,u32 dCh10,u32 *rmo,u32 *rvo,u64 *sp){
 u32 rm=e9^f9,rv=0u,br=0u;F(b,32u){CHG(sp,1ULL);u32 c0=B(e9,b),c1=B(f9,b),e8b=B(e8,b),f8b=B(f8,b),tb=B(dCh10,b);
  if(c0!=c1){int fnd=0;F(q,2u){int df=(int)(c1?f8b:q)-(int)(c0?e8b:q)-(int)br;if((u32)(df&1)==tb){if(q){rv|=(1u<<b);}br=(u32)(df<0);fnd=1;break;}}if(!fnd){return 0;}}
  else{int df=(int)(c0?((int)f8b-(int)e8b):0)-(int)br;if((u32)(df&1)!=tb){return 0;}br=(u32)(df<0);}}*rmo=rm;*rvo=rv;return 1;}
static int d_verify_fips_and_r18(const disc_mem_t *m,u64 *sp){
 u32 sL[8]={m->A7,m->A6,m->A5,m->A4,m->E11,m->E10,m->E9,m->E8},sR[8]={m->A7,m->A6,m->A5,m->A4,m->F11,m->F10,m->F9,m->F8},nL[8],nR[8],aL[12],aR[12],eL[12],eR[12];
 F(i,12u){aL[i]=aR[i]=eL[i]=eR[i]=0u;}aL[4]=aR[4]=m->A4;aL[5]=aR[5]=m->A5;aL[6]=aR[6]=m->A6;aL[7]=aR[7]=m->A7;eL[8]=m->E8;eL[9]=m->E9;eL[10]=m->E10;eL[11]=m->E11;eR[8]=m->F8;eR[9]=m->F9;eR[10]=m->F10;eR[11]=m->F11;
 for(u32 t=8u;t<=11u;t++){CHG(sp,1ULL);aL[t]=(eL[t]-aL[t-4u])+d_S0(aL[t-1u])+d_maj(aL[t-1u],aL[t-2u],aL[t-3u]);aR[t]=(eR[t]-aR[t-4u])+d_S0(aR[t-1u])+d_maj(aR[t-1u],aR[t-2u],aR[t-3u]);}
 sL[0]=aL[11];sL[1]=aL[10];sL[2]=aL[9];sL[3]=aL[8];sR[0]=aR[11];sR[1]=aR[10];sR[2]=aR[9];sR[3]=aR[8];const u32 wL[6]={m->W12,m->W13,m->W14,m->W15,m->G16,m->G17},dw[6]={D_DELTA16[12],0u,0u,0u,D_DELTA16[9],D_DELTA16[10]};
 F(i,6u){CHG(sp,1ULL);d_fips_step(sL,D_K39[12u+i],wL[i],nL);d_fips_step(sR,D_K39[12u+i],wL[i]+dw[i],nR);F(j,8u){sL[j]=nL[j];sR[j]=nR[j];}}F(j,8u){if(sL[j]!=m->S17L[j]||sR[j]!=m->S17R[j]){return 0;}}
 if((d_s1(m->G16+D_DELTA16[9])-d_s1(m->G16)+D_DELTA16[11])!=0u||(d_s1(m->G17+D_DELTA16[10])-d_s1(m->G17)+D_DELTA16[12])!=0u){return 0;}
 if((d_s0(m->W12+D_DELTA16[12])-d_s0(m->W12)+D_DELTA16[11])!=0u||(d_s0(m->G16+D_DELTA16[9])-d_s0(m->G16)+0x06020000u)!=0u||(d_s0(m->G17+D_DELTA16[10])-d_s0(m->G17)+D_DELTA16[9])!=0u){return 0;}
 int w8_ok=0;F(k,64u){CHG(sp,1ULL);u32 w8=k*0x9e3779b9u;if((d_s0(w8+D_DELTA16[8])-d_s0(w8)+D_DELTA16[9])==0u){w8_ok=1;break;}}if(!w8_ok){return 0;}
 u32 e18_0=m->S17L[3]+m->S17L[7]+d_S1(m->S17L[4])+d_ch(m->S17L[4],m->S17L[5],m->S17L[6])+D_K39[18],sm=0x01153a43u,sv=0x00140040u;if(B(sv,17u)!=0u){return 0;}
 F(k,512u){CHG(sp,2ULL);u32 e18=sv|((k*0x9e3779b9u)&~(sm|(1u<<17u))),w18=e18-e18_0,s18L[8],s18R[8],s19L[8],s19R[8];d_fips_step(m->S17L,D_K39[18],w18,s18L);d_fips_step(m->S17R,D_K39[18],w18,s18R);
  if(s18L[4]!=s18R[4]||(s18L[4]&sm)!=sv||B(s18L[4],17u)!=0u){continue;}d_fips_step(s18L,D_K39[19],0u,s19L);d_fips_step(s18R,D_K39[19],0u,s19R);if(s19L[0]==s19R[0]&&(s19R[4]-s19L[4])==0xfff00040u){return 1;}}return 0;}

int disc_190324_core_bounded(disc_mem_t *m,u64 *sp){
 d1_scr_t *d=&m->u.d1;F(i,19u){d->dA[i]=d->xA[i]=d->dE[i]=d->xE[i]=d->dS0[i]=d->dS1[i]=d->dCh[i]=d->dMaj[i]=d->dW[i]=0u;}
 F(i,16u){d->dW[i]=D_DELTA16[i];}d->dW[16]=D_DELTA16[9];d->dW[17]=D_DELTA16[10];d->dA[8]=d->xA[8]=d->dE[8]=d->xE[8]=d->dA[18]=0x80000000u;
 d->dA[10]=d->xA[10]=1u;d->dS0[10]=0xc007fc00u;d->dE[14]=d->xE[14]=1u;d->dS1[14]=0x03dfff80u;d->dE[15]=0xe0000000u;d->xE[15]=0x20000000u;d->dS1[15]=0xff7c0010u;d->dE[16]=d->xE[16]=0x200u;d->dS1[16]=0x40010008u;
 d->dA[9]=D_PROF[0];d->dA[12]=d->xA[12]=D_PROF[1];F(k,4u){d->dA[13u+k]=D_PROF[2u+k];d->xA[13u+k]=D_PROF[7u+k];}d->xA[9]=D_PROF[6];F(k,5u){d->dE[9u+k]=D_PROF[11u+k];d->xE[9u+k]=D_PROF[17u+k];d->dS1[9u+k]=D_PROF[29u+k];}
 d->dE[17]=D_PROF[16];d->xE[17]=D_PROF[22];d->dS1[17]=D_PROF[34];d->dS0[9]=D_PROF[23];F(k,5u){d->dS0[12u+k]=D_PROF[24u+k];}d->dS0[8]=d->dA[9]-d->dE[9];d->dS1[8]=d->dE[9]-d->dW[9];
 for(u32 r=9u;r<19u;r++){CHG(sp,1ULL);u32 dT1=d->dE[r]-d->dA[r-4u];d->dMaj[r]=d->dA[r]-dT1-d->dS0[r-1u];if(r>=10u){d->dCh[r]=dT1-d->dE[r-4u]-d->dS1[r-1u]-d->dW[r];}}
 F(idx,3u){if(!d_rref(d,d->dA[14u+idx],d->xA[14u+idx],0,d->dS0[14u+idx],d->a_pm[idx],d->a_pr[idx],d->a_ph[idx],sp)||!d_rref(d,d->dE[14u+idx],d->xE[14u+idx],1,d->dS1[14u+idx],d->e_pm[idx],d->e_pr[idx],d->e_ph[idx],sp)){return 0;}}
 if(!d_rref(d,d->dE[8],d->xE[8],1,d->dS1[8],m->e8_pm,m->e8_pr,m->e8_ph,sp)){return 0;}
 u32 n17=d_enum(d,d->dE[17],d->xE[17],1,d->dS1[17],d->e17_l,256u,sp),ne9=d_enum(d,d->dE[9],d->xE[9],1,d->dS1[9],d->e9_l,64u,sp),ne10=d_enum(d,d->dE[10],d->xE[10],1,d->dS1[10],d->e10_l,64u,sp);
 u32 ne13=d_enum(d,d->dE[13],d->xE[13],1,d->dS1[13],d->e13_l,64u,sp),na9=d_enum(d,d->dA[9],d->xA[9],0,d->dS0[9],d->a9_l,64u,sp),na13=d_enum(d,d->dA[13],d->xA[13],0,d->dS0[13],d->a13_l,64u,sp);if(!n17||!ne9||!ne10||!ne13||!na9||!na13){return 0;}
 u32 nec=0u;F(i9,ne9){F(i10,ne10){u32 n11=d_ch_x(d,d->dE[11],d->xE[11],d->dS1[11],d->e10_l[i10],d->dE[10],d->e9_l[i9],d->dE[9],d->dCh[12],d->e11_l,64u,sp);
  F(i11,n11){u32 n12=d_ch_x(d,d->dE[12],d->xE[12],d->dS1[12],d->e11_l[i11],d->dE[11],d->e10_l[i10],d->dE[10],d->dCh[13],d->e12_l,64u,sp);
   F(i12,n12){F(i13,ne13){CHG(sp,1ULL);if(d_dch(d->e13_l[i13],d->dE[13],d->e12_l[i12],d->dE[12],d->e11_l[i11],d->dE[11])==d->dCh[14]&&nec<64u){d->ec_e9[nec]=d->e9_l[i9];d->ec_e10[nec]=d->e10_l[i10];d->ec_e11[nec]=d->e11_l[i11];d->ec_e12[nec]=d->e12_l[i12];d->ec_e13[nec]=d->e13_l[i13];nec++;}}}}}}
 u32 i9_l2=D_PROF[35]&63u,i13_l2=(D_PROF[35]>>6u)&63u;if(i9_l2>=na9||i13_l2>=na13){return 0;}u32 a9=d->a9_l[i9_l2],a13=d->a13_l[i13_l2],pm12[32],b12=0u,v12[24];u8 pr12[32],ph12[32];
 if(!d_rref(d,d->dA[12],d->xA[12],0,d->dS0[12],pm12,pr12,ph12,sp)){return 0;}u32 nf12=d_basis(pm12,pr12,ph12,&b12,v12,sp),na12=(nf12<=20u)?(1u<<nf12):0u,u13[4],nu13=0u;
 F(ic,nec){int s=0;F(k,nu13){if(u13[k]==d->ec_e13[ic]){s=1;}}if(!s&&nu13<4u){u13[nu13++]=d->ec_e13[ic];}}
 u32 a12=b12;F(ia2,na12){if(ia2){a12^=v12[d_ctz(ia2)];}CHG(sp,1ULL);if(!d_chk(a12,d->dA[12],d->xA[12],d->dS0[12],0)){continue;}u32 s0_12=d_S0(a12);
  F(ie,nu13){u32 e13=u13[ie],M12=a13-s0_12-e13+a9;if((((M12^a12)&0xff150000u)|(M12&0x09000001u))!=0u||!d_has_a1011(d,a13,a12,a9,M12,sp)){continue;}
   a1011_cur_t ca;ca.st=0;u32 a10=0u,a11=0u;while(d_next_a1011(d,a13,a12,a9,M12,&ca,&a10,&a11,sp)){if(!d_chk(a10,d->dA[10],d->xA[10],d->dS0[10],0)){continue;}
    for(u32 ic_=nec;ic_>0u;ic_--){u32 ic=ic_-1u;if(d->ec_e13[ic]!=e13){continue;}CHG(sp,1ULL);
     u32 a8=d_pa(d->ec_e12[ic],a12,a11,a10,a9);if(!d_chk(a8,d->dA[8],d->xA[8],d->dS0[8],0)||d_dmaj(a10,d->dA[10],a9,d->dA[9],a8,d->dA[8])!=d->dMaj[11]){continue;}
     u32 a7=d_pa(d->ec_e11[ic],a11,a10,a9,a8);if(d_dmaj(a9,d->dA[9],a8,d->dA[8],a7,0u)!=d->dMaj[10]){continue;}u32 a6=d_pa(d->ec_e10[ic],a10,a9,a8,a7);if(B(a7^a6,31u)){continue;}
     d->A[6]=a6;d->A[7]=a7;d->A[8]=a8;d->A[9]=a9;d->A[10]=a10;d->A[11]=a11;d->A[12]=a12;d->A[13]=a13;d->E[9]=d->ec_e9[ic];d->E[10]=d->ec_e10[ic];d->E[11]=d->ec_e11[ic];d->E[12]=d->ec_e12[ic];d->E[13]=e13;if(!d_s14_17(d,n17,sp)){continue;}
     u32 a5=d_pa(d->E[9],a9,a8,a7,a6),w12b=d->E[12]-a8-d_S1(d->E[11])-d_ch(d->E[11],d->E[10],d->E[9])-D_K39[12],cdx=d_s1(d_s0(0x80000000u)),cry=cdx^d->dW[11],wfm=(d->dW[11]^cry)&0x7fffffffu,wfv=(cry>>1u)&wfm;
     chz_cur_t cz;cz.st=0;u32 e8=0u,best_e8=~0u;int got_e8=0;
     while(d_next_ch_z(m->e8_pm,m->e8_pr,m->e8_ph,d->dE[8],d->xE[8],d->dS1[8],d->E[10],d->dE[10],d->E[9],d->dE[9],d->dCh[11],&cz,&e8,sp)){
      u32 w12=w12b-e8,rm=0u,rv=0u;if((d_s0(w12+d->dW[12])-d_s0(w12)+d->dW[11])!=0u||!d2_derive_r2(d->E[9],d->E[9]+d->dE[9],e8,e8+d->dE[8],d->dCh[10],&rm,&rv,sp)){continue;}
      u32 cw11=d->E[11]-a7-d_S1(d->E[10])-d_ch(d->E[10],d->E[9],e8)-D_K39[11];u8 wr=1u;
      F(b,32u){CHG(sp,1ULL);u8 nwr=0u;F(bw,2u){if(B(wr,bw)){F(wb,2u){if(B(wfm,b)&&wb!=B(wfv,b)){continue;}int df=(int)B(cw11,b)-(int)wb-(int)bw;if(B(rm,b)&&(u32)(df&1)!=B(rv,b)){continue;}nwr|=(u8)(1u<<(df<0));}}}wr=nwr;if(!wr){break;}}
      if(wr&&e8<best_e8){best_e8=e8;got_e8=1;}}
     if(!got_e8){continue;}
     {e8=best_e8;u32 w12=w12b-e8,a4=d_pa(e8,a8,a7,a6,a5),w13=e13-a9-d->E[9]-d_S1(d->E[12])-d_ch(d->E[12],d->E[11],d->E[10])-D_K39[13];
      m->dE8=d->dE[8];m->xE8=d->xE[8];m->dS1_8=d->dS1[8];m->dE9=d->dE[9];m->dE10=d->dE[10];m->dCh10=d->dCh[10];m->dCh11=d->dCh[11];m->dW11=d->dW[11];m->dW12=d->dW[12];
      m->A4=a4;m->A5=a5;m->A6=a6;m->A7=a7;m->A8=a8;m->E8=e8;m->E9=d->E[9];m->E10=d->E[10];m->E11=d->E[11];m->F8=e8+d->dE[8];m->F9=d->E[9]+d->dE[9];m->F10=d->E[10]+d->dE[10];m->F11=d->E[11]+d->dE[11];
      m->W12=w12;m->W13=w13;m->W14=d->W[14];m->W15=d->W[15];m->G16=d->W[16];m->G17=d->W[17];
      m->S17L[0]=d->A[17];m->S17L[1]=d->A[16];m->S17L[2]=d->A[15];m->S17L[3]=d->A[14];m->S17L[4]=d->E[17];m->S17L[5]=d->E[16];m->S17L[6]=d->E[15];m->S17L[7]=d->E[14];
      m->S17R[0]=d->A[17]+d->dA[17];m->S17R[1]=d->A[16]+d->dA[16];m->S17R[2]=d->A[15]+d->dA[15];m->S17R[3]=d->A[14]+d->dA[14];m->S17R[4]=d->E[17]+d->dE[17];m->S17R[5]=d->E[16]+d->dE[16];m->S17R[6]=d->E[15]+d->dE[15];m->S17R[7]=d->E[14]+d->dE[14];
      if(!d_verify_fips_and_r18(m,sp)){continue;}return 1;}}}}}return 0;}

/* ---- Stage D2: Neutral Gauge Sweep -> 0x3f0001b8, 32,768 W11, Top-4 F0, 756 Rows ---- */
static int d2_eval_va3(const disc_mem_t *m,d2_scr_t *d,u32 a4,u32 e8,u32 rm,u32 rv,u32 wfm,u32 wfv,int record,u32 *nva_o,u32 *nmid_o,u32 *nlo_o,u32 *nhi_o,u64 *sp){
 u32 cw11=m->E11-m->A7-d_S1(m->E10)-d_ch(m->E10,m->E9,e8)-D_K39[11],e7b=m->A7-d_S0(m->A6)-d_maj(m->A6,m->A5,a4),ce6=m->A6-d_S0(m->A5),s19=d_S1(m->E9);
 F(i,2048u){if((i&15u)==0u){CHG(sp,1ULL);}d->mid_seen[i]=0u;d->lo_seen[i]=0u;}F(i,1024u){if((i&15u)==0u){CHG(sp,1ULL);}d->hi_seen[i]=0u;}
 u32 wl[33],nva=0u,nmid=0u,nlo=0u,nhi=0u,ns=0u;u64 srng=0x190324D2ULL;u8 ch[32],br[33];F(i,32u){ch[i]=0u;}wl[0]=0u;br[0]=0u;int b=0;
 while(b>=0){CHG(sp,1ULL);if(b==32){u32 w=wl[32],e7=cw11-w,a3=e7-e7b,c6=ce6-d_maj(m->A5,a4,a3),kap=m->E10-m->A6-c6-s19-d_ch(m->E9,e8,e7)-D_K39[10],mid=(kap>>11u)&0x7ffu,lo=kap&0x7ffu,hi=(kap>>22u)&0x3ffu;
   if(!d->mid_seen[mid]){d->mid_seen[mid]=1u;nmid++;}if(!d->lo_seen[lo]){d->lo_seen[lo]=1u;nlo++;}if(!d->hi_seen[hi]){d->hi_seen[hi]=1u;nhi++;}
   if(record){u32 j=(ns<D2_NSAMP)?ns++:(u32)(d_sm64(&srng)%(u64)(nva+1u));if(j<D2_NSAMP){d->samp_a3[j]=a3;d->samp_c6[j]=c6;d->samp_e7[j]=e7;}}nva++;b--;continue;}
  if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,wb=ch[b]++;if(B(wfm,u)&&wb!=B(wfv,u)){continue;}
  int df=(int)B(cw11,u)-(int)wb-(int)br[b];if(B(rm,u)&&(u32)(df&1)!=B(rv,u)){continue;}wl[b+1]=wl[b]|(wb<<u);br[b+1]=(u8)(df<0);if(b+1<32){ch[b+1]=0u;}b++;}
 *nva_o=nva;*nmid_o=nmid;*nlo_o=nlo;*nhi_o=nhi;return 1;}
static int d2_mark_a2lo(u32 a4,u32 e8,u32 a3,u32 c6,u32 e7,u32 eta,u32 ki,u8 bm[1024],u64 *sp){
 u32 e7_31=B(e7,31u),up[4]={1u,1u,1u,1u},nup[4];for(int b=31;b>=11;b--){CHG(sp,1ULL);u32 u=(u32)b,a4b=B(a4,u),a3b=B(a3,u),c6b=B(c6,u),e8b=B(e8,u),e7b=B(e7,u),tb=B(eta,u),m0=a4b&a3b,m1=a4b|a3b;
  F(s,4u){u32 ce=s>>1u,br=s&1u,acc=0u;F(v,2u){u32 s6=v+c6b+ce,e6b=s6&1u;if(b==31&&e6b!=e7_31){continue;}int df=(int)(v?m1:m0)-(int)(e8b?e7b:e6b)-(int)br;if(b<31&&(u32)(df&1)!=tb){continue;}acc+=up[((s6>>1u)<<1u)|(u32)(df<0)];}nup[s]=acc;}F(s,4u){up[s]=nup[s];}}
 if(!(up[0]|up[1]|up[2]|up[3])){return 1;}u16 a2v[12];u8 st[12],ch[11];F(i,11u){ch[i]=0u;}a2v[0]=0u;st[0]=0u;int b=0;
 while(b>=0){CHG(sp,1ULL);if(b==11){if(up[st[11]]){u32 idx=(ki<<11u)|(u32)a2v[11];bm[idx>>3u]|=(u8)(1u<<(idx&7u));}b--;continue;}
  if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,v=ch[b]++,a4b=B(a4,u),a3b=B(a3,u),c6b=B(c6,u),e8b=B(e8,u),e7b=B(e7,u),tb=B(eta,u),m0=a4b&a3b,m1=a4b|a3b,ce=st[b]>>1u,br=st[b]&1u,s6=v+c6b+ce,e6b=s6&1u;
  int df=(int)(v?m1:m0)-(int)(e8b?e7b:e6b)-(int)br;if((u32)(df&1)!=tb){continue;}a2v[b+1]=(u16)(a2v[b]|(v<<u));st[b+1]=(u8)(((s6>>1u)<<1u)|(u32)(df<0));if(b+1<11){ch[b+1]=0u;}b++;}return 1;}
int disc_delta_cosets_bounded(disc_mem_t *m,u64 *sp){
 d2_scr_t *d=&m->u.d2;u32 cdx=d_s1(d_s0(0x80000000u)),cry=cdx^m->dW11,wfm=(m->dW11^cry)&0x7fffffffu,wfv=(cry>>1u)&wfm;m->w_fix_m=wfm;m->w_fix_v=wfv;
 chz_cur_t cz;cz.st=0;u32 ne8=0u,e8v=0u;while(ne8<256u&&d_next_ch_z(m->e8_pm,m->e8_pr,m->e8_ph,m->dE8,m->xE8,m->dS1_8,m->E10,m->dE10,m->E9,m->dE9,m->dCh11,&cz,&e8v,sp)){d->e8_list[ne8++]=e8v;}
 u32 e8_0=m->E8,a4_0=m->A4,w12_0=m->W12,best_sc=~0u,best_dl=0u;int found=0;
 F(i,ne8){CHG(sp,1ULL);u32 e8p=d->e8_list[i],dl=e8p-e8_0,w12p=w12_0-dl,a4p=a4_0+dl,rm=0u,rv=0u,nva=0u,nmid=0u,nlo=0u,nhi=0u;
  if((d_s0(w12p+m->dW12)-d_s0(w12p)+m->dW11)!=0u||!d2_derive_r2(m->E9,m->F9,e8p,e8p+m->dE8,m->dCh10,&rm,&rv,sp)){continue;}
  if(!d2_eval_va3(m,d,a4p,e8p,rm,rv,wfm,wfv,0,&nva,&nmid,&nlo,&nhi,sp)){return 0;}if(nva==32768u&&nmid==1u&&nlo*nhi<best_sc){best_sc=nlo*nhi;best_dl=dl;found=1;}}
 if(!found){return 0;}m->best_delta=best_dl;m->E8=e8_0+best_dl;m->F8=m->E8+m->dE8;m->A4=a4_0+best_dl;m->W12=w12_0-best_dl;
 if(!d_verify_fips_and_r18(m,sp)||!d2_derive_r2(m->E9,m->F9,m->E8,m->F8,m->dCh10,&m->r2m,&m->r2v,sp)){return 0;}
 u32 nva=0u,nmid=0u,nlo=0u,nhi=0u,li=0u,hcnt=0u;if(!d2_eval_va3(m,d,m->A4,m->E8,m->r2m,m->r2v,wfm,wfv,1,&nva,&nmid,&nlo,&nhi,sp)||nva!=32768u||nmid!=1u||nlo!=4u||nhi!=32u){return 0;}
 m->out_n_va3=nva;m->out_n_hi10=nhi;F(i,2048u){if((i&15u)==0u){CHG(sp,1ULL);}if(d->mid_seen[i]){m->out_mid11=i;}if(d->lo_seen[i]&&li<4u){m->out_kap_lo11[li++]=i;}}
 F(h,1024u){CHG(sp,1ULL);u32 hp=(h-1u)&0x3ffu,pred=((hp&0x0e4u)==0u)&&((((hp>>3u)^(hp>>4u))&1u)==1u);if((u32)d->hi_seen[h]!=pred){return 0;}hcnt+=pred;}if(hcnt!=32u){return 0;}
 u32 nbeam=1u;d->b_eta[0]=0u;F(i,D2_NSAMP){CHG(sp,1ULL);d->dp_cur[0][i][0]=1u;d->dp_cur[0][i][1]=d->dp_cur[0][i][2]=d->dp_cur[0][i][3]=0u;}
 F(b,30u){u32 a4b=B(m->A4,b),e8b=B(m->E8,b),nc=0u;F(bi,nbeam){u32 eta=d->b_eta[bi],c0=nc++,c1=nc++;u64 s0t=0ULL,s1t=0ULL;d->nb_eta[c0]=eta;d->nb_eta[c1]=eta|(1u<<b);
   F(i,D2_NSAMP){CHG(sp,1ULL);u32 *p=d->dp_cur[bi][i],*q0=d->dp_nxt[c0][i],*q1=d->dp_nxt[c1][i];q0[0]=q0[1]=q0[2]=q0[3]=q1[0]=q1[1]=q1[2]=q1[3]=0u;if(!(p[0]|p[1]|p[2]|p[3])){continue;}
    u32 a3b=B(d->samp_a3[i],b),c6b=B(d->samp_c6[i],b),e7b=B(d->samp_e7[i],b),m0=a4b&a3b,m1=a4b|a3b;
    F(s,4u){u32 cnt=p[s];if(!cnt){continue;}u32 ce=s>>1u,br=s&1u;F(v,2u){u32 s6=v+c6b+ce,e6b=s6&1u;int df=(int)(v?m1:m0)-(int)(e8b?e7b:e6b)-(int)br;u32 ns=((s6>>1u)<<1u)|(u32)(df<0);if(df&1){q1[ns]+=cnt;}else{q0[ns]+=cnt;}}}
    s0t+=(u64)q0[0]+q0[1]+q0[2]+q0[3];s1t+=(u64)q1[0]+q1[1]+q1[2]+q1[3];}d->nb_sc[c0]=s0t;d->nb_sc[c1]=s1t;}
  u32 ord[D2_BEAM*2u];F(k,nc){ord[k]=k;}F(i,nc){for(u32 j=i+1u;j<nc;j++){CHG(sp,1ULL);u32 a=ord[i],c=ord[j];if(d->nb_sc[c]>d->nb_sc[a]||(d->nb_sc[c]==d->nb_sc[a]&&d->nb_eta[c]>d->nb_eta[a])){ord[i]=c;ord[j]=a;}}}
  nbeam=(nc<D2_BEAM)?nc:D2_BEAM;F(k,nbeam){u32 idx=ord[k];d->b_eta[k]=d->nb_eta[idx];F(i,D2_NSAMP){CHG(sp,1ULL);F(s,4u){d->dp_cur[k][i][s]=d->dp_nxt[idx][i][s];}}}}
 F(bi,nbeam){u64 tot=0ULL;F(i,D2_NSAMP){CHG(sp,1ULL);u32 n0[4]={0u,0u,0u,0u},a4b=B(m->A4,30u),e8b=B(m->E8,30u),a3b=B(d->samp_a3[i],30u),c6b=B(d->samp_c6[i],30u),e7b=B(d->samp_e7[i],30u),m0=a4b&a3b,m1=a4b|a3b;
   F(s,4u){u32 cnt=d->dp_cur[bi][i][s];if(!cnt){continue;}u32 ce=s>>1u,br=s&1u;F(v,2u){u32 s6=v+c6b+ce,e6b=s6&1u;int df=(int)(v?m1:m0)-(int)(e8b?e7b:e6b)-(int)br;if((df&1)==0){n0[((s6>>1u)<<1u)|(u32)(df<0)]+=cnt;}}}
   u32 c6_31=B(d->samp_c6[i],31u),e7_31=B(d->samp_e7[i],31u);F(s,4u){u32 cnt=n0[s];if(!cnt){continue;}F(v,2u){if(((v+c6_31+(s>>1u))&1u)==e7_31){tot+=(u64)cnt;}}}}d->nb_sc[bi]=tot;}
 u32 ford[D2_BEAM];F(k,nbeam){ford[k]=k;}F(i,nbeam){for(u32 j=i+1u;j<nbeam;j++){CHG(sp,1ULL);u32 a=ford[i],c=ford[j];if(d->nb_sc[c]>d->nb_sc[a]||(d->nb_sc[c]==d->nb_sc[a]&&d->b_eta[c]>d->b_eta[a])){ford[i]=c;ford[j]=a;}}}
 F(k,4u){m->F0_cosets[k]=d->b_eta[ford[k]];}F(ci,4u){F(i,1024u){if((i&15u)==0u){CHG(sp,1ULL);}d->row_bm[ci][i]=0u;}}
 u32 cw11=m->E11-m->A7-d_S1(m->E10)-d_ch(m->E10,m->E9,m->E8)-D_K39[11],e7b=m->A7-d_S0(m->A6)-d_maj(m->A6,m->A5,m->A4),ce6=m->A6-d_S0(m->A5),s19=d_S1(m->E9),wl[33];u8 ch[32],br[33];F(i,32u){ch[i]=0u;}wl[0]=0u;br[0]=0u;int b=0;
 while(b>=0){CHG(sp,1ULL);if(b==32){u32 w=wl[32],e7=cw11-w,a3=e7-e7b,c6=ce6-d_maj(m->A5,m->A4,a3),kap=m->E10-m->A6-c6-s19-d_ch(m->E9,m->E8,e7)-D_K39[10],lo=kap&0x7ffu,ki=0u;
   while(ki<4u&&m->out_kap_lo11[ki]!=lo){ki++;}if(ki>=4u){return 0;}F(ci,4u){if(!d2_mark_a2lo(m->A4,m->E8,a3,c6,e7,m->F0_cosets[ci],ki,d->row_bm[ci],sp)){return 0;}}b--;continue;}
  if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,wb=ch[b]++;if(B(wfm,u)&&wb!=B(wfv,u)){continue;}
  int df=(int)B(cw11,u)-(int)wb-(int)br[b];if(B(m->r2m,u)&&(u32)(df&1)!=B(m->r2v,u)){continue;}wl[b+1]=wl[b]|(wb<<u);br[b+1]=(u8)(df<0);if(b+1<32){ch[b+1]=0u;}b++;}
 u32 nr0=0u;F(i,1024u){CHG(sp,1ULL);nr0+=d_pop((u32)d->row_bm[0][i]);for(u32 ci=1u;ci<4u;ci++){if(d->row_bm[ci][i]!=d->row_bm[0][i]){return 0;}}}if(nr0!=756u){return 0;}m->out_n_rows=nr0;return 1;}

/* ---- Stage D3: Symbolic GF(2) + Greedy Guess + Paar CSE + Bounded LNS (S3b & ru5) ---- */
static inline lf_t lf_z(u8 c){lf_t r;F(i,LF_W){r.w[i]=0ULL;}r.c=c&1u;return r;} static inline lf_t lf_v(u32 v){lf_t r=lf_z(0u);r.w[v>>6u]|=(1ULL<<(v&63u));return r;}
static inline lf_t lf_x(lf_t a,lf_t b){F(i,LF_W){a.w[i]^=b.w[i];}a.c^=b.c;return a;} static inline lf_t lf_fl(lf_t a){a.c^=1u;return a;}
static inline int lf_iz(const lf_t *a){u64 o=0ULL;F(i,LF_W){o|=a->w[i];}return o==0ULL;} static inline int lf_cmp(const lf_t *a,const lf_t *b){F(i,LF_W){if(a->w[i]!=b->w[i]){return (a->w[i]<b->w[i])?-1:1;}}return 0;}
static inline void lf_cp(lf_t *d,const lf_t *a){F(i,LF_W){d->w[i]=a->w[i];}d->c=a->c;}
static int sym_cp(sym_t *d,const sym_t *a,u64 *sp){d->bk=a->bk;d->bu=a->bu;d->nc=a->nc;F(i,32u){CHG(sp,1ULL);d->bm[i]=a->bm[i];lf_cp(&d->br[i],&a->br[i]);lf_cp(&d->bv[i],&a->bv[i]);}F(i,12u){CHG(sp,1ULL);lf_cp(&d->ck[i],&a->ck[i]);}return 1;}
static lf_t s15_and(s15_t *s,lf_t a,lf_t b,u64 *sp){
 if(!d_chg(sp,1ULL)){return lf_z(0u);}if(lf_iz(&a)){return a.c?b:lf_z(0u);}if(lf_iz(&b)){return b.c?a:lf_z(0u);}int c=lf_cmp(&a,&b);if(c==0){return (a.c==b.c)?a:lf_z(0u);}if(c>0){lf_t t=a;a=b;b=t;}
 F(i,s->na){if(!d_chg(sp,1ULL)){return lf_z(0u);}if(s->aa[i].c==a.c&&s->ab[i].c==b.c&&lf_cmp(&s->aa[i],&a)==0&&lf_cmp(&s->ab[i],&b)==0){return lf_v(s->bv+i);}}
 if(s->na<S15_MAXA){u32 id=s->na++;lf_cp(&s->aa[id],&a);lf_cp(&s->ab[id],&b);return lf_v(s->bv+id);}return lf_z(0u);}
static inline lf_t s15_or(s15_t *s,lf_t a,lf_t b,u64 *sp){return lf_fl(s15_and(s,lf_fl(a),lf_fl(b),sp));}
static lf_t s15_maj(s15_t *s,lf_t u,lf_t c,lf_t y,u64 *sp){if(lf_iz(&u)){return u.c?s15_or(s,c,y,sp):s15_and(s,c,y,sp);}if(lf_iz(&c)){return c.c?s15_or(s,u,y,sp):s15_and(s,u,y,sp);}if(lf_iz(&y)){return y.c?s15_or(s,u,c,sp):s15_and(s,u,c,sp);}return lf_x(y,s15_and(s,lf_x(y,u),lf_x(y,c),sp));}
static int sym_add(sym_t *st,u32 m,lf_t r,int ec,u64 *sp){CHG(sp,1ULL);while(m){CHG(sp,1ULL);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];r=lf_x(r,st->br[h]);}else{st->bm[h]=m;lf_cp(&st->br[h],&r);return 1;}}if(ec&&!(lf_iz(&r)&&!r.c)&&st->nc<12u){lf_cp(&st->ck[st->nc++],&r);}return 0;}
static int sym_ev(const sym_t *st,u32 m,lf_t *o,u64 *sp){CHG(sp,1ULL);lf_t r=lf_z(0u);while(m){CHG(sp,1ULL);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];r=lf_x(r,st->br[h]);}else{return 0;}}lf_cp(o,&r);return 1;}
static int sym_prop(s15_t *s,sym_t *st,u64 *sp){
 const u32 BZ=0x11002400u;int ch=1;for(u32 it=0u;it<64u&&ch;it++){ch=0;
  for(u32 b=6u;b<=30u;b++){CHG(sp,1ULL);if(!B(st->bk,b)){continue;}if(!B(st->bu,b)){st->bu|=(1u<<b);if(sym_add(st,s->brow[b]^(1u<<b),lf_x(lf_v(b-6u),st->bv[b]),1,sp)){ch=1;}}
   if(b<30u&&!B(st->bk,b+1u)){lf_t y=lf_v(b-6u),uv;if(B(BZ,b)){st->bv[b+1u]=s15_or(s,y,st->bv[b],sp);st->bk|=(1u<<(b+1u));ch=1;}
    else if(sym_ev(st,1u<<b,&uv,sp)){st->bv[b+1u]=s15_maj(s,uv,st->bv[b],y,sp);st->bk|=(1u<<(b+1u));ch=1;}
    else if(sym_ev(st,s->brow[b],&uv,sp)){st->bv[b+1u]=s15_maj(s,lf_x(lf_x(uv,y),st->bv[b]),st->bv[b],y,sp);st->bk|=(1u<<(b+1u));ch=1;}}}
  for(u32 b=7u;b<=30u;b++){CHG(sp,1ULL);if(!B(st->bk,b)){lf_t l;if(sym_ev(st,s->brow[b]^(1u<<b),&l,sp)){st->bv[b]=lf_x(l,lf_v(b-6u));st->bk|=(1u<<b);st->bu|=(1u<<b);ch=1;}}}CK(sp);}return 1;}
static int s15_init_sb(s15_t *s,u32 bv,u64 *sp){s->bv=bv;s->na=0u;F(i,32u){s->sb.bm[i]=0u;}s->sb.bk=(1u<<6u);s->sb.bu=0u;s->sb.nc=0u;s->sb.bv[6]=lf_z(0u);F(i,13u){sym_add(&s->sb,s->eqm[i],lf_z(s->eqc[i]),0,sp);CK(sp);}return sym_prop(s,&s->sb,sp);}
static int s15_greedy_g(s15_t *s,int ty0,int b0,int tm,u8 ot[5],u8 ob[5],u64 *sp){
 u32 sg=s->na,ng=0u,wm=0x7fffffc0u,cw=25u;if(!sym_cp(&s->st,&s->sb,sp)){return 0;}
 if(ty0>=0){ot[0]=(u8)ty0;ob[0]=(u8)b0;ng=1u;if(ty0==1){s->st.bk|=(1u<<b0);s->st.bv[b0]=lf_z(0u);}else{sym_add(&s->st,1u<<b0,lf_z(0u),0,sp);}if(!sym_prop(s,&s->st,sp)){return 0;}}
 while(ng<=5u){u32 nuk=0u;lf_t dm;F(b,32u){if(sym_ev(&s->st,1u<<b,&dm,sp)){nuk++;}}u32 nck=d_pop(s->st.bk&wm);if(nuk==32u&&nck==cw){s->na=sg;return (ng==5u)?1:0;}if(ng==5u){break;}int bt=-1,bb=-1,bg=-1;
  F(oi,2u){int ty=(tm==0)?(int)(1u-oi):(int)oi;u32 lo=(ty==1)?7u:0u,hi=(ty==1)?31u:32u;
   for(u32 b=lo;b<hi;b++){CHG(sp,1ULL);if((ty==1&&B(s->st.bk,b))||(ty==0&&sym_ev(&s->st,1u<<b,&dm,sp))){continue;}
    u32 sg2=s->na;if(!sym_cp(&s->tmp,&s->st,sp)){return 0;}if(ty==1){s->tmp.bk|=(1u<<b);s->tmp.bv[b]=lf_z(0u);}else{sym_add(&s->tmp,1u<<b,lf_z(0u),0,sp);}
    if(!sym_prop(s,&s->tmp,sp)){return 0;}u32 guk=0u;F(k,32u){if(sym_ev(&s->tmp,1u<<k,&dm,sp)){guk++;}}int gain=(int)(guk+d_pop(s->tmp.bk&wm))-(int)(nuk+nck);s->na=sg2;if(gain>bg){bg=gain;bt=ty;bb=(int)b;}}}
  if(bt<0){break;}ot[ng]=(u8)bt;ob[ng++]=(u8)bb;if(bt==1){s->st.bk|=(1u<<bb);s->st.bv[bb]=lf_z(0u);}else{sym_add(&s->st,1u<<bb,lf_z(0u),0,sp);}if(!sym_prop(s,&s->st,sp)){return 0;}}s->na=sg;return 0;}
static int s15_build_g(s15_t *s,u32 gi,u64 *sp){
 const u32 BZ=0x11002400u;if(!s15_init_sb(s,25u,sp)){return 0;}F(bm,32u){if(!sym_cp(&s->st,&s->sb,sp)){return 0;}
  F(d,5u){u8 v=(u8)B(bm,d),ty=s->gs_ty[gi][d],bt=s->gs_bt[gi][d];if(ty==1u){s->st.bk|=(1u<<bt);s->st.bv[bt]=lf_z(v);}else{sym_add(&s->st,1u<<bt,lf_z(v),1,sp);}if(!sym_prop(s,&s->st,sp)){return 0;}}
  u32 nc=0u;F(i,s->st.nc){if(nc<11u){lf_cp(&s->bc[bm][nc++],&s->st.ck[i]);}}
  for(u32 b=6u;b<30u;b++){CHG(sp,1ULL);lf_t y=lf_v(b-6u),pr,uv;if(B(BZ,b)){pr=s15_or(s,y,s->st.bv[b],sp);}else{sym_ev(&s->st,1u<<b,&uv,sp);pr=s15_maj(s,uv,s->st.bv[b],y,sp);}
   lf_t df=lf_x(pr,s->st.bv[b+1u]);if(!(lf_iz(&df)&&!df.c)&&nc<11u){lf_cp(&s->bc[bm][nc++],&df);}CK(sp);}if(nc!=11u){return 0;}}return 1;}
static int add_row(s15_t *s,u32 *nr,const lf_t *f,u64 *sp){
 CHG(sp,1ULL);u16 tmp[32];u32 k=0u,_fc=0u;FE(*f,id)if((_fc++&15u)==0u){CHG(sp,1ULL);}if(k<32u){tmp[k++]=(u16)id;}}if(k<2u){return 1;}
 F(i,*nr){if((i&15u)==0u){CHG(sp,1ULL);}if(s->rlen[i]==k){CHG(sp,1ULL);int eq=1;F(j,k){if(s->rdat[i][j]!=tmp[j]){eq=0;break;}}if(eq){return 1;}}}
 if(*nr<S15_MAXR){CHG(sp,1ULL);F(j,k){s->rdat[*nr][j]=tmp[j];}s->rlen[*nr]=(u8)k;(*nr)++;}return 1;}
static int s15_fill_rows(s15_t *s,int mode,u32 msk,u32 *na_o,u32 *nr_o,u64 *sp){
 u32 nr=0u,na=0u;if(mode==0){F(i,s->na){if((i&15u)==0u){CHG(sp,1ULL);}s->act[i]=0u;}
  F(ci,11u){if(B(msk,ci)){F(bm,32u){CHG(sp,1ULL);u32 _fc=0u;FE(s->bc[bm][ci],id)if((_fc++&15u)==0u){CHG(sp,1ULL);}if(id>=25u){s->act[id-25u]=1u;}}}}}
  for(int i=(int)s->na-1;i>=0;i--){if((i&15)==0){CHG(sp,1ULL);}if(s->act[i]){na++;CHG(sp,1ULL);u32 _fc=0u;FE(s->aa[i],id)if((_fc++&15u)==0u){CHG(sp,1ULL);}if(id>=25u){s->act[id-25u]=1u;}}FE(s->ab[i],id)if((_fc++&15u)==0u){CHG(sp,1ULL);}if(id>=25u){s->act[id-25u]=1u;}}}}
  F(i,s->na){if(s->act[i]&&(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp))){return 0;}}F(ci,11u){if(B(msk,ci)){F(bm,32u){if(!add_row(s,&nr,&s->bc[bm][ci],sp)){return 0;}}}}
 }else if(mode==1){F(i,s->na){if(s->act[i]){na++;if(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp)){return 0;}}}F(ci,11u){if(!add_row(s,&nr,&s->bc[0][ci],sp)){return 0;}}
 }else{F(b,32u){if(!add_row(s,&nr,&s->ru_u[b],sp)){return 0;}}}if(na_o){*na_o=na;}*nr_o=nr;return 1;}
static inline u32 pkey(u16 a,u16 b){return ((a>b)?(((u32)b<<16u)|(u32)a):(((u32)a<<16u)|(u32)b))+1u;}
static int ht_adj(s15_t *s,u32 k,int dv,u32 *no,u64 *sp){
 u32 h=(k*2654435761u)&S15_HM;F(p,S15_HT){CHG(sp,1ULL);if(s->hk[h]==0u||s->hk[h]==k){break;}h=(h+1u)&S15_HM;}
 if(s->hk[h]==0u){if(dv<=0){return 1;}s->hk[h]=k;s->hc[h]=(u16)dv;if(*no<S15_MAXO){s->ho[(*no)++]=(u16)h;}}
 else if(s->hk[h]==k){u16 pv=s->hc[h];int nv=(int)pv+dv;s->hc[h]=(nv>0)?(u16)nv:0u;if(pv==0u&&nv>0&&*no<S15_MAXO){s->ho[(*no)++]=(u16)h;}}
 return 1;}
static u32 s15_paar_rec(s15_t *s,u32 nr,u64 sd,u32 L,u32 *nn_o,int rec,u64 *sp){
 s15_lns_t *ln=&s->lns;F(i,S15_HT){if((i&15u)==0u){CHGU(sp,1ULL);}s->hk[i]=0u;s->hc[i]=0u;}u32 no=0u,gx=0u;u16 nc=1024u,*gmap=ln->ord;u64 rng=sd+1ULL;
 if(rec){F(i,LNS_MAXN){if((i&15u)==0u){CHGU(sp,1ULL);}gmap[i]=0u;}F(i,640u){if((i&15u)==0u){CHGU(sp,1ULL);}if(ln->lmap[i]<(u16)L){gmap[i]=ln->lmap[i];}}}
 F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];F(i,rl){for(u32 j=i+1u;j<rl;j++){if(!ht_adj(s,pkey(s->rdat[r][i],s->rdat[r][j]),1,&no,sp)){return 0u;}}}}
 for(u32 it=0u;it<24576u&&nc<LNS_MAXN;it++){u16 bc=1u;u32 nt=0u,sc=0u;
  for(u32 i=0u;i<no;){if((sc++&15u)==0u){CHGU(sp,1ULL);}u16 sl=s->ho[i],c=s->hc[sl];if(c==0u){s->ho[i]=s->ho[--no];continue;}if(c>bc){bc=c;nt=0u;s->ties[nt++]=sl;}else if(c==bc&&bc>=2u&&nt<4096u){s->ties[nt++]=sl;}i++;}
  if(bc<2u){break;}u32 bp=s->hk[s->ties[sd?(u32)(d_sm64(&rng)%(u64)nt):0u]]-1u;u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu),nv=nc++;
  if(rec){u16 gid=(u16)(L+gx++);if(gid>=LNS_MAXN){return 0u;}ln->a[gid]=gmap[pa];ln->b[gid]=gmap[pb];ln->al[gid]=1u;ln->ist[gid]=0u;gmap[nv]=gid;}else{gx++;}
  F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];int ha=0,hb=0;F(j,rl){if(s->rdat[r][j]==pa){ha=1;}else if(s->rdat[r][j]==pb){hb=1;}}if(!ha||!hb){continue;}
   F(j,rl){u16 x=s->rdat[r][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp)){return 0u;}if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp)){return 0u;}}
   u32 nl=0u;F(j,rl){u16 x=s->rdat[r][j];if(x!=pa&&x!=pb){s->rdat[r][nl++]=x;}}F(j,nl){if(!ht_adj(s,pkey(s->rdat[r][j],nv),1,&no,sp)){return 0u;}}s->rdat[r][nl++]=nv;s->rlen[r]=(u8)nl;}}
 F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];if(rec){u16 cur=gmap[s->rdat[r][0]];for(u32 j=1u;j<rl;j++){u16 gid=(u16)(L+gx++);if(gid>=LNS_MAXN){return 0u;}ln->a[gid]=cur;ln->b[gid]=gmap[s->rdat[r][j]];ln->al[gid]=1u;ln->ist[gid]=0u;cur=gid;}ln->ist[cur]=1u;ln->tnd[r]=cur;}else if(rl>1u){gx+=(rl-1u);}}
 if(rec){F(i,L){CHGU(sp,1ULL);F(w,LNS_W){ln->vc[i][w]=0ULL;}ln->vc[i][i>>6u]|=(1ULL<<(i&63u));ln->al[i]=1u;ln->ist[i]=0u;}
  for(u32 g=L;g<L+gx;g++){CHGU(sp,1ULL);u16 ga=ln->a[g],gb=ln->b[g];F(w,LNS_W){ln->vc[g][w]=ln->vc[ga][w]^ln->vc[gb][w];}}F(r,nr){CHGU(sp,1ULL);F(w,LNS_W){ln->ref_vc[r][w]=ln->vc[ln->tnd[r]][w];}}*nn_o=L+gx;}return gx;}
static inline u32 lns_vh(const u64 v[LNS_W]){u64 h=0x9e3779b97f4a7c15ULL;F(w,LNS_W){h^=v[w]+0x9e3779b97f4a7c15ULL+(h<<6)+(h>>2);}return (u32)(h^(h>>32));}
static inline int lns_veq(const u64 a[LNS_W],const u64 b[LNS_W]){F(w,LNS_W){if(a[w]!=b[w]){return 0;}}return 1;}
static u32 lns_compact(s15_lns_t *ln,u32 L,u32 *nn_io,u64 *sp){
 u32 nn=*nn_io,ec=0u,qh=0u,qt=0u;u16 *rmp=ln->popc;F(i,L){if((i&15u)==0u){CHGU(sp,1ULL);}rmp[i]=(u16)i;}F(g,nn){if((g&15u)==0u){CHGU(sp,1ULL);}ln->c_hd[g]=0xffffu;ln->ind[g]=0u;}
 for(u32 g=L;g<nn;g++){CHGU(sp,1ULL);if(!ln->al[g]){continue;}u16 ga=ln->a[g],gb=ln->b[g];
  if(ga>=L){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[ga];ln->c_hd[ga]=(u16)ec++;ln->ind[g]++;}if(gb>=L){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[gb];ln->c_hd[gb]=(u16)ec++;ln->ind[g]++;}}
 for(u32 g=L;g<nn;g++){if((g&15u)==0u){CHGU(sp,1ULL);}if(ln->al[g]&&ln->ind[g]==0u){ln->stk[qt++]=(u16)g;}}
 while(qh<qt){CHGU(sp,1ULL);u16 u=ln->stk[qh++];ln->topo[qh-1u]=u;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){CHGU(sp,1ULL);u16 v=ln->c_to[e];if(--ln->ind[v]==0u){ln->stk[qt++]=v;}}}
 F(k,qt){if((k&15u)==0u){CHGU(sp,1ULL);}rmp[ln->topo[k]]=(u16)(L+k);}F(k,qt){CHGU(sp,1ULL);u16 g=ln->topo[k];ln->gid[k]=rmp[ln->a[g]];ln->ord[k]=rmp[ln->b[g]];ln->inR[k]=ln->ist[g];}
 F(k,qt){CHGU(sp,1ULL);u32 ng=L+k;u16 na=ln->gid[k],nb=ln->ord[k];ln->a[ng]=na;ln->b[ng]=nb;ln->al[ng]=1u;ln->ist[ng]=ln->inR[k];F(w,LNS_W){ln->vc[ng][w]=ln->vc[na][w]^ln->vc[nb][w];}}
 for(u32 g=L+qt;g<nn;g++){if((g&15u)==0u){CHGU(sp,1ULL);}ln->al[g]=0u;ln->ist[g]=0u;}*nn_io=L+qt;return 1u;}
static u32 s15_lns(s15_t *s,u32 L,u32 *nn_io,u32 cur,u32 max_it,u64 lsd,u64 *sp){
 s15_lns_t *ln=&s->lns;u32 nn=*nn_io;u64 rng=lsd+1ULL;
 for(u32 it=1u;it<=max_it;it++){if(*sp>=CAP_DISC_STEPS){break;}if(nn>=LNS_MAXN-340u&&!lns_compact(ln,L,&nn,sp)){break;}
  F(i,LNS_VHT){if((i&15u)==0u){CHGU(sp,1ULL);}ln->vht[i]=0u;}F(i,LNS_PHT){if((i&15u)==0u){CHGU(sp,1ULL);}ln->pht[i]=0u;}
  F(g,nn){if((g&15u)==0u){CHGU(sp,1ULL);}ln->c_hd[g]=0xffffu;ln->ind[g]=0u;ln->inR[g]=0u;ln->inD[g]=0u;}u32 ec=0u,nt=0u,qh=0u,qt=0u;
  for(u32 g=L;g<nn;g++){CHGU(sp,1ULL);if(!ln->al[g]){continue;}if(ln->ist[g]){ln->gid[nt++]=(u16)g;}u16 ga=ln->a[g],gb=ln->b[g];
   ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[ga];ln->c_hd[ga]=(u16)ec++;if(gb!=ga){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[gb];ln->c_hd[gb]=(u16)ec++;}if(ga>=L){ln->ind[g]++;}if(gb>=L&&gb!=ga){ln->ind[g]++;}}
  for(u32 g=L;g<nn;g++){if((g&15u)==0u){CHGU(sp,1ULL);}if(ln->al[g]&&ln->ind[g]==0u){ln->stk[qt++]=(u16)g;}}
  while(qh<qt){CHGU(sp,1ULL);u16 u=ln->stk[qh++];ln->topo[qh-1u]=u;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){CHGU(sp,1ULL);u16 v=ln->c_to[e];if(--ln->ind[v]==0u){ln->stk[qt++]=v;}}}
  u32 m=(nt<=48u)?(4u+(u32)(d_sm64(&rng)%9u)):(16u+(u32)(d_sm64(&rng)%33u));if(m>nt){m=nt;}if(m>LNS_MAXM){m=LNS_MAXM;}if(m<4u){break;}
  F(i,m){CHGU(sp,1ULL);u32 j=i+(u32)(d_sm64(&rng)%(u64)(nt-i));u16 tmp=ln->gid[i];ln->gid[i]=ln->gid[j];ln->gid[j]=tmp;ln->S_arr[i]=ln->gid[i];ln->inR[ln->S_arr[i]]=1u;ln->pdone[i]=0u;}
  u32 rcnt=m,sh=0u,st_=0u,nb=0u;for(int k=(int)qt-1;k>=0;k--){CHGU(sp,1ULL);u16 u=ln->topo[k];if(ln->inR[u]||ln->ist[u]||ln->c_hd[u]==0xffffu){continue;}
   int allr=1;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){CHGU(sp,1ULL);if(!ln->inR[ln->c_to[e]]){allr=0;break;}}if(allr){ln->inR[u]=1u;rcnt++;}}
  F(i,m){u16 u=ln->S_arr[i];ln->inD[u]=1u;ln->stk[st_++]=u;}while(sh<st_){CHGU(sp,1ULL);u16 u=ln->stk[sh++];for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){CHGU(sp,1ULL);u16 v=ln->c_to[e];if(!ln->inD[v]){ln->inD[v]=1u;ln->stk[st_++]=v;}}}
  F(b,513u){if((b&15u)==0u){CHGU(sp,1ULL);}ln->bkt_h[b]=0xffffu;}
  for(int u=(int)nn-1;u>=0;u--){if((u&15)==0){CHGU(sp,1ULL);}if(((u32)u>=L&&!ln->al[u])||ln->inR[u]||ln->inD[u]){continue;}CHGU(sp,2ULL);u32 pc=0u;F(w,LNS_W){pc+=d_pop64(ln->vc[u][w]);}ln->popc[u]=(u16)pc;ln->bkt_n[u]=ln->bkt_h[pc];ln->bkt_h[pc]=(u16)u;
   u32 h=lns_vh(ln->vc[u])&(LNS_VHT-1u);while(ln->vht[h]!=0u){CHGU(sp,1ULL);h=(h+1u)&(LNS_VHT-1u);}ln->vht[h]=(u16)(u+1u);}
  for(int pc=512;pc>=0;pc--){if((pc&15)==0){CHGU(sp,1ULL);}ln->bkt_s[pc]=(u16)nb;for(u16 u=ln->bkt_h[pc];u!=0xffffu;u=ln->bkt_n[u]){CHGU(sp,1ULL);ln->ord[nb++]=u;}}
  F(si,m){CHGU(sp,1ULL);u16 t=ln->S_arr[si];u32 h=lns_vh(ln->vc[t])&(LNS_PHT-1u);while(ln->pht[h]!=0u){CHGU(sp,1ULL);h=(h+1u)&(LNS_PHT-1u);}ln->pht[h]=(u16)(si+1u);}
  int cok=1;F(si,m){u64 rem[LNS_W];u32 rpc=0u;F(w,LNS_W){rem[w]=ln->vc[ln->S_arr[si]][w];rpc+=d_pop64(rem[w]);}
   u32 rl=0u,bi=(rpc<=512u)?ln->bkt_s[rpc]:0u;while(rpc){int fnd=0;for(;bi<nb;bi++){CHGU(sp,1ULL);u16 u=ln->ord[bi];if(ln->popc[u]>rpc){continue;}
     int sub=1;F(w,LNS_W){if(ln->vc[u][w]&~rem[w]){sub=0;break;}}if(sub){if(rl>=64u){cok=0;break;}ln->rep[si][rl++]=u;F(w,LNS_W){rem[w]^=ln->vc[u][w];}rpc-=ln->popc[u];if(bi<ln->bkt_s[rpc]){bi=ln->bkt_s[rpc];}fnd=1;break;}}if(!fnd||!cok){cok=0;break;}}if(!cok){break;}ln->rln[si]=(u8)rl;}
  if(cok){F(i,S15_HT){if((i&15u)==0u){CHGU(sp,1ULL);}s->hk[i]=0u;s->hc[i]=0u;}u32 no=0u,cr=0u,lnew=0u;
   F(si,m){CHGU(sp,1ULL);u32 rl=ln->rln[si];F(i,rl){for(u32 j=i+1u;j<rl;j++){if(!ht_adj(s,pkey(ln->rep[si][i],ln->rep[si][j]),1,&no,sp)){cok=0;break;}}}if(!cok){break;}}
   while(cok&&cr<960u){u16 bc=0u;u32 nties=0u,sc=0u;
    for(u32 i=0u;i<no;){if((sc++&15u)==0u){CHGU(sp,1ULL);}u16 sl=s->ho[i],c=s->hc[sl];if(c==0u){s->ho[i]=s->ho[--no];continue;}if(c>bc){bc=c;nties=0u;s->ties[nties++]=sl;}else if(c==bc&&nties<4096u){s->ties[nties++]=sl;}i++;}
    if(bc==0u){break;}u32 bp=s->hk[s->ties[(u32)(d_sm64(&rng)%(u64)nties)]]-1u;u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu);u64 uv[LNS_W];F(w,LNS_W){uv[w]=ln->vc[pa][w]^ln->vc[pb][w];}
    u32 h=lns_vh(uv)&(LNS_VHT-1u),z=0u;int inv=0;while(ln->vht[h]!=0u){CHGU(sp,1ULL);u16 cand=ln->vht[h]-1u;if(lns_veq(ln->vc[cand],uv)){z=cand;inv=1;break;}h=(h+1u)&(LNS_VHT-1u);}
    if(!inv){u32 ph=lns_vh(uv)&(LNS_PHT-1u),pz=0u;int inp=0;while(ln->pht[ph]!=0u){CHGU(sp,1ULL);u32 si2=ln->pht[ph]-1u;if(!ln->pdone[si2]&&lns_veq(ln->vc[ln->S_arr[si2]],uv)){pz=ln->S_arr[si2];ln->pdone[si2]=1u;inp=1;break;}ph=(ph+1u)&(LNS_PHT-1u);}
     if(inp){z=pz;}else{if(nn+lnew>=LNS_MAXN){cok=0;break;}z=nn+lnew++;ln->ist[z]=0u;F(w,LNS_W){ln->vc[z][w]=uv[w];}}ln->loc_id[cr]=(u16)z;ln->loc_a[cr]=pa;ln->loc_b[cr]=pb;cr++;ln->vht[h]=(u16)(z+1u);}
    F(si,m){CHGU(sp,1ULL);u32 rl=ln->rln[si];if(rl<2u){continue;}int ha=0,hb=0;F(j,rl){if(ln->rep[si][j]==pa){ha=1;}else if(ln->rep[si][j]==pb){hb=1;}}if(!ha||!hb){continue;}
     F(j,rl){u16 x=ln->rep[si][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp)){cok=0;break;}if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp)){cok=0;break;}}if(!cok){break;}
     u32 nl=0u;F(j,rl){u16 x=ln->rep[si][j];if(x!=pa&&x!=pb){ln->rep[si][nl++]=x;}}F(j,nl){if(!ht_adj(s,pkey(ln->rep[si][j],(u16)z),1,&no,sp)){cok=0;break;}}if(!cok){break;}ln->rep[si][nl++]=(u16)z;ln->rln[si]=(u8)nl;}}
   F(i,no){if((i&15u)==0u){CHGU(sp,1ULL);}u16 sl=s->ho[i];s->hk[sl]=0u;s->hc[sl]=0u;}int ok=cok;if(ok){F(si,m){if(!ln->pdone[si]){ok=0;break;}}}
   u32 ncx=cur-rcnt+cr;if(ok&&ncx<=cur){F(u,nn){if((u&15u)==0u){CHGU(sp,1ULL);}if(ln->inR[u]){ln->al[u]=0u;}}F(k,cr){CHGU(sp,1ULL);u16 z=ln->loc_id[k];ln->a[z]=ln->loc_a[k];ln->b[z]=ln->loc_b[k];ln->al[z]=1u;}nn+=lnew;cur=ncx;}}}
 *nn_io=nn;return cur;}
static int lns_verify_eq(s15_lns_t *ln,u32 L,u32 nn,u32 nr,u64 *sp){
 for(u32 g=L;g<nn;g++){CHG(sp,1ULL);if(!ln->al[g]){continue;}u16 ga=ln->a[g],gb=ln->b[g];F(w,LNS_W){ln->vc[g][w]=ln->vc[ga][w]^ln->vc[gb][w];}}
 F(r,nr){int fnd=0;F(g,nn){if((g&3u)==0u){CHG(sp,1ULL);}if((g<L||ln->al[g])&&lns_veq(ln->vc[g],ln->ref_vc[r])){fnd=1;break;}}if(!fnd){return 0;}}return 1;}
static u32 s15_opt_rows(s15_t *s,int mode,u32 msk,u32 n_seeds,u32 lns_it,u64 seed_base,u64 *sp){
 u32 nr=0u,L=0u,bx=~0u,bsd=0u,nn=0u;if(!s15_fill_rows(s,mode,msk,0,&nr,sp)||!nr){return 0u;}F(i,640u){if((i&15u)==0u){CHGU(sp,1ULL);}s->lns.lmap[i]=0xffffu;}
 F(r,nr){CHGU(sp,1ULL);F(j,s->rlen[r]){u16 x=s->rdat[r][j];if(s->lns.lmap[x]==0xffffu){s->lns.lmap[x]=(u16)L++;}}}if(L>LNS_W*64u){return 0u;}
 F(sd,n_seeds){if(!s15_fill_rows(s,mode,msk,0,&nr,sp)){return 0u;}u32 nx=s15_paar_rec(s,nr,sd?(seed_base+sd):0ULL,L,&nn,0,sp);if(!nx){return 0u;}if(nx<bx){bx=nx;bsd=sd;}}
 if(!s15_fill_rows(s,mode,msk,0,&nr,sp)){return 0u;}u32 rx=s15_paar_rec(s,nr,bsd?(seed_base+bsd):0ULL,L,&nn,1,sp);if(!rx){return 0u;}
 u32 fx=s15_lns(s,L,&nn,rx,lns_it,seed_base+0x1234ULL,sp);if(!lns_verify_eq(&s->lns,L,nn,nr,sp)){return 0u;}return fx;}

int disc_s3b_ru5_bounded(disc_mem_t *m,u64 *sp){
 s15_t *s=&m->u.s15;const u32 BZ=0x11002400u;CHG(sp,8ULL);u64 frng=0x190324F9ULL;u32 f9h=0u;
 F(i,4096u){CHG(sp,1ULL);u32 ra=(u32)d_sm64(&frng),rb=(u32)d_sm64(&frng),A=0x7ffc1c0fu|(ra&0x8003c3f0u),b=rb&~BZ,v0=B(b,2u),v1=B(b,0u),v2=B(b,3u)^1u;
  u32 B_=((b&~((1u<<30u)|(1u<<11u)|(1u<<20u)))|(v0<<30u)|(v1<<11u)|(v2<<20u)),w9=A-B_;if((d_s0(w9+D_DELTA16[9])-d_s0(w9))==0x06020000u){f9h++;}}if(f9h<3500u){return 0;}
 F(b,32u){s->brow[b]=0u;}F(j,32u){CHG(sp,1ULL);u32 v=d_s0(1u<<j);F(b,32u){if(B(v,b)){s->brow[b]|=(1u<<j);}}}u32 ei=0u;F(b,32u){if(B(BZ,b)){s->eqm[ei]=s->brow[b];s->eqc[ei++]=0u;}}
 s->eqm[ei]=s->brow[2]^s->brow[30];s->eqc[ei++]=0u;s->eqm[ei]=s->brow[0]^s->brow[11];s->eqc[ei++]=0u;s->eqm[ei]=s->brow[3]^s->brow[20];s->eqc[ei++]=1u;
 F(b,6u){s->eqm[ei]=s->brow[b]^(1u<<b);s->eqc[ei++]=0u;}if(!s15_init_sb(s,25u,sp)){return 0;}
 s->ngs=0u;u8 gt[5],gb[5];F(tm,2u){if(s15_greedy_g(s,-1,-1,(int)tm,gt,gb,sp)&&s->ngs<16u){F(d,5u){s->gs_ty[s->ngs][d]=gt[d];s->gs_bt[s->ngs][d]=gb[d];}s->ngs++;}}
 F(ty0,2u){u32 lo=ty0?7u:0u,hi=ty0?31u:32u;for(u32 b0=lo;b0<hi;b0++){lf_t dm;if((ty0&&B(s->sb.bk,b0))||(!ty0&&sym_ev(&s->sb,1u<<b0,&dm,sp))){continue;}
  if(s15_greedy_g(s,(int)ty0,(int)b0,0,gt,gb,sp)){int dup=0;F(e,s->ngs){CHG(sp,1ULL);u32 m0=0u,m1=0u,e0=0u,e1=0u;F(d,5u){if(gt[d]){m1|=(1u<<gb[d]);}else{m0|=(1u<<gb[d]);}if(s->gs_ty[e][d]){e1|=(1u<<s->gs_bt[e][d]);}else{e0|=(1u<<s->gs_bt[e][d]);}}if(m0==e0&&m1==e1){dup=1;break;}}
   if(!dup&&s->ngs<16u){F(d,5u){s->gs_ty[s->ngs][d]=gt[d];s->gs_bt[s->ngs][d]=gb[d];}s->ngs++;}}}}
 if(!s->ngs){return 0;}u32 bg=0u,bna=~0u;F(gi,s->ngs){if(!s15_build_g(s,gi,sp)){return 0;}if(s->na<bna){bna=s->na;bg=gi;}}s->best_g=(u8)bg;if(!s15_build_g(s,bg,sp)){return 0;}
 u32 min_na=~0u,min_nr=~0u,bmsk=0u,bx0=~0u;
 for(u32 msk=1u;msk<2048u;msk++){if((msk&15u)==0u){CHG(sp,1ULL);}if(d_pop(msk)!=7u){continue;}u32 na=0u,nr=0u;if(!s15_fill_rows(s,0,msk,&na,&nr,sp)){return 0;}if(na<min_na||(na==min_na&&nr<min_nr)){min_na=na;min_nr=nr;}}
 for(u32 msk=1u;msk<2048u;msk++){if((msk&15u)==0u){CHG(sp,1ULL);}if(d_pop(msk)!=7u){continue;}u32 na=0u,nr=0u;if(!s15_fill_rows(s,0,msk,&na,&nr,sp)){return 0;}if(na!=min_na||nr!=min_nr){continue;}u32 dummy=0u,nx=s15_paar_rec(s,nr,0ULL,0u,&dummy,0,sp);if(!nx){return 0;}if(nx<bx0){bx0=nx;bmsk=msk;}}
 u32 s3_xor=s15_opt_rows(s,0,bmsk,16u,450u,0xB917B001ULL,sp);if(!s3_xor){return 0;}u32 s3_or=32u*6u+31u;
 m->out_s3b_g=bg;m->out_s3b_msk=bmsk;m->out_s3b_xor=s3_xor;m->out_s3b_and=min_na;m->out_s3b_or=s3_or;m->out_s3b_tot=s3_xor+min_na+s3_or;
 if(!s15_init_sb(s,30u,sp)||!sym_cp(&s->st,&s->sb,sp)){return 0;}
 F(d,5u){lf_t gv=lf_v(25u+d);u8 ty=s->gs_ty[bg][d],bt=s->gs_bt[bg][d];if(ty==1u){s->st.bk|=(1u<<bt);s->st.bv[bt]=gv;}else{sym_add(&s->st,1u<<bt,gv,1,sp);}if(!sym_prop(s,&s->st,sp)){return 0;}}
 u32 rnc=0u;F(i,s->st.nc){if(rnc<11u){lf_cp(&s->bc[0][rnc++],&s->st.ck[i]);}}
 for(u32 b=6u;b<30u;b++){CHG(sp,1ULL);lf_t y=lf_v(b-6u),pr,uv;if(B(BZ,b)){pr=s15_or(s,y,s->st.bv[b],sp);}else{if(!sym_ev(&s->st,1u<<b,&uv,sp)){return 0;}pr=s15_maj(s,uv,s->st.bv[b],y,sp);}
  lf_t df=lf_x(pr,s->st.bv[b+1u]);if(!(lf_iz(&df)&&!df.c)&&rnc<11u){lf_cp(&s->bc[0][rnc++],&df);}}if(rnc!=11u){return 0;}
 F(b,32u){if(!sym_ev(&s->st,1u<<b,&s->ru_u[b],sp)){return 0;}}F(i,s->na){CHG(sp,1ULL);s->act[i]=0u;}F(ci,11u){CHG(sp,1ULL);u32 _fc=0u;FE(s->bc[0][ci],id)if((_fc++&15u)==0u){CHG(sp,1ULL);}if(id>=30u){s->act[id-30u]=1u;}}}
 u32 p1a=0u,p2ea=0u;for(int i=(int)s->na-1;i>=0;i--){CHG(sp,1ULL);if(s->act[i]){p1a++;u32 _fc=0u;FE(s->aa[i],id)if((_fc++&15u)==0u){CHG(sp,1ULL);}if(id>=30u){s->act[id-30u]=1u;}}FE(s->ab[i],id)if((_fc++&15u)==0u){CHG(sp,1ULL);}if(id>=30u){s->act[id-30u]=1u;}}}}
 F(b,32u){CHG(sp,1ULL);u32 _fc=0u;FE(s->ru_u[b],id)if((_fc++&15u)==0u){CHG(sp,1ULL);}if(id>=30u&&!s->act[id-30u]){p2ea++;}}}if(p2ea!=0u){return 0;}
 u32 p1x=s15_opt_rows(s,1,0u,16u,250u,0x52553501ULL,sp);if(!p1x){return 0;}u32 p2x=s15_opt_rows(s,2,0u,16u,250u,0x52553502ULL,sp);if(!p2x){return 0;}
 m->out_ru5_p1_xor=p1x;m->out_ru5_p1_and=p1a;m->out_ru5_p1_or=10u;m->out_ru5_p1_tot=p1x+p1a+10u;m->out_ru5_p2_xor=p2x;m->out_ru5_p2_tot=p2x;return 1;}

/* ---- Top-Level Entry Point: Stages D1 + D2 + D3 + 256 B ADV_MEM Packing ---- */
int p0_discover_advice_bounded_v20(void){
 disc_mem_t *m=&DISC_MEM;u64 sp=1ULL;if(!disc_190324_core_bounded(m,&sp)||!disc_delta_cosets_bounded(m,&sp)||!disc_s3b_ru5_bounded(m,&sp)){return 0;}
 u32 p[64]={m->A4,m->A5,m->A6,m->A7,m->E8,m->E9,m->E10,m->E11,m->W12,m->W13,m->W14,m->W15,m->G16,m->G17,D_DELTA16[8],D_DELTA16[9],D_DELTA16[10],D_DELTA16[11],D_DELTA16[12],m->F8,m->F9,m->F10,m->F11,m->best_delta,
  m->F0_cosets[0],m->F0_cosets[1],m->F0_cosets[2],m->F0_cosets[3],m->S17L[0],m->S17L[1],m->S17L[2],m->S17L[3],m->S17L[4],m->S17L[5],m->S17L[6],m->S17L[7],
  m->S17R[0],m->S17R[1],m->S17R[2],m->S17R[3],m->S17R[4],m->S17R[5],m->S17R[6],m->S17R[7],m->r2m,m->r2v,m->w_fix_m,m->w_fix_v,
  m->out_kap_lo11[0],m->out_kap_lo11[1],m->out_kap_lo11[2],m->out_kap_lo11[3],m->out_mid11,m->out_n_rows,0x01153a43u,0x00140040u,
  m->out_s3b_g,m->out_s3b_and,m->out_s3b_or,m->out_ru5_p1_and,m->out_ru5_p1_or,m->out_n_va3,0u,0u};
 u32 ck=0x811c9dc5u;F(i,62u){ck^=p[i];ck*=0x01000193u;}p[62]=ck;F(q,32u){m->out_adv[q>>2u][q&3u]=(u64)p[2u*q]|((u64)p[2u*q+1u]<<32u);}m->out_steps=sp;return 1;}

```

## Appendix G.DET: Offline Loop and `ab = 15` Addressed-Memory Bounds

Every loop in `p0_discover_advice_bounded_v20.c` (including all `FE(...)` bit-scan loops and `lns_verify_eq` / `d_basis` loops) is strictly bounded by the single global monotonic counter `CAP_DISC_STEPS = 2^42 = 4,398,046,511,104` (checked via `CHG`/`CHGU`/`CK`), with every individual charged step executing at most `<= 256` 32-bit loads, `<= 256` 32-bit stores, and `<= 1,024` ALU/control ops (conservatively charged at `512` loads, `512` stores, and `2,048` `neutral_caps(K)` per step across ALL `3 * 2^42 = 13,194,139,533,312` steps covering Phases `D0 + D1..D3a + D3b`), and `sizeof(disc_mem_t) = 765,904 B <= 32,768 * 32 B` (`ab = 15`, `_Static_assert`-enforced). In `r39_v20_freestanding.c`, `phase_P0a_find_core()` performs fixed loops of lengths `8`, `62`, `32`, `6` (`< 2,000` ops) and `phase_P1_P2_build_k4()` enumerates `32,768` `W_11`/`e_7` states inside `OFF_SCRATCH` (`sizeof(off_scratch_t) = 10,544 B <= 32,768 * 32 B`, `ab = 15`, executing `<= 16.52M` DP loads + `<= 11.01M` DP stores + DFS `< 2^26` memory ops, bounded with `> 4x` margin by `+ 2^27` loads, `+ 2^27` stores, `+ 2^29` ALU ops). Charging `512 * 3 * 2^42 + 2^27 = 6,755,399,575,273,472` `load_unsigned(width=32, address_bits=15)` (`50,344,122` g each), `512 * 3 * 2^42 + 2^27 = 6,755,399,575,273,472` `store(width=32, address_bits=15)` (`100,821,131` g each), and `2,048 * 3 * 2^42 + 2^29 = 27,021,598,301,093,888` `neutral_caps(K = 6,375)` plus `5,000` gates for final output serialization yields `1,021,353,948,601,476,412,609,416` offline gates (`preprocessing_log2 = 63.91`), conservatively bounding all offline discovery, synthesis, and initialization work while contributing `< 2e-6` bits to `time_log2`.

## Appendix G.BR: Exhibited 32-Bit Program-Counter Control Circuits (`96g / 96g / 192g`)

The compiled freestanding `.text` section of `r39_v20_freestanding.c` has size `441,477 B < 2^19` bytes, so every online code address fits in `19 < 32` bits. Each online control transfer is implemented by a fixed 32-bit PC multiplexer circuit:
- Conditional branch (`wasm_branch_if_32bit_pc`): `PC' = select32(cond, PC_taken, PC_next)` = `1 x select[32] = 96` gates (total per window: `50,830,212 x 96 = 4,879,700,352` g).
- Unconditional join/return (`wasm_branch_join_ret_32bit_pc`): `PC' = select32(sel_ret, LR, PC_join)` = `1 x select[32] = 96` gates (total per window: `19,866,734 x 96 = 1,907,206,464` g).
- Direct non-recursive call (`wasm_call_overhead_32bit_pc`): `LR' = select32(1, PC_ret, LR); PC' = select32(1, PC_callee, PC)` = `2 x select[32] = 192` gates (total per window: `1,265,848 x 192 = 243,042,816` g, including the outer call to `run_r39_v20_online_window`).

## Appendix G.STK / G.STK.2 / G.STK.3: Exact `objdump -dr` Online Stack and `sret` Accounting

### G.STK.2 (`wasm_sret_outptr_mux`, `k = 2`)

Online code passes only `M = 2` fixed-address 256-bit output pointers (`&C39_CV_IN0` and `&C39_CV_IN1`) to `independent_uniform_random256` (`2 x 49,152 = 98,304` calls/window). Under the exact `collision-gates-v3` `addressed_memory` store formula for `M = 2` destinations of width `w = 256` bits, `2 * (M - 1) + 3 * w * M = 2 * 1 + 3 * 256 * 2 = 1,538 <= 1,542` gates per call (conservatively charged at `1,542g`), totaling `98,304 x 1,542 = 151,584,768` gates/window.

### G.STK.3 (`am_online_stack_fixed`, `objdump -dr` Audit Over All 14 Online Functions)

Disassembling `r39_v20_freestanding.o` (`objdump -dr`) across all `14` online functions confirms **`indexed_mem = 0`** (zero indexed memory instructions anywhere in online code), only `7` explicit fixed-offset stack write instructions across the entire online binary, and `28` callee-saved `push` instructions. Because the online call graph is strictly non-recursive and every callee has a fixed static depth/frame offset (`%rsp` is a compile-time constant per call site), all fixed-offset stack slots are fixed-address registers under `collision-gates-v3` (so stack reads/pops are `0g` direct wire reads, while charging `3g` per written bit for every fixed stack spill, callee-saved push, and call return-address write is strictly conservative):

| Online Function | Max Calls / Win | Pushes (64b) | Explicit Stack Writes | Indexed Mem |
| :--- | ---: | ---: | :--- | ---: |
| `run_r39_v20_online_window` | `1` (loop `49,152`) | `6` | `1 x 256b` (`vmovdqa %ymm1,(%rsp)`, `49,152 x 768g`) | `0` |
| `s1_v20_u128_8blk` | `49,152` | `0` | `0` | `0` |
| `roll_bp_limbs` | `18,627` | `0` | `0` | `0` |
| `flush_batch_v20` | `6,209` | `1` | `0` | `0` |
| `s15_filter_256` | `24,836` | `0` | `0` | `0` |
| `drain_limb_64` | `99,344` | `1` | `0` | `0` |
| `handle_true_claw` | `102,001` | `3` | `0` | `0` |
| `stage2_eval_3way_u252_leanbase` | `89,601` | `1` | `0` | `0` |
| `s2_compute_znet` | `90,122` | `0` | `0` | `0` |
| `s2_eval_3way_core` | `90,122` | `0` | `0` | `0` |
| `process_s2_stream_v20` | `465,001` | `1` | `0` | `0` |
| `stage3_check_y` | `132,501` | `6` | `2 x 32b` (`mov %ebx/-0x10`, `mov %ebp/-0xc`, `132,501 x 192g`) | `0` |
| `test_verified_good_pair` | `9` | `3` | `0` | `0` |
| `compress39_ver_reg` | `18` | `6` | `4 x 64b` (`mov %rbx,-0x8..-0x20(%rsp)`, `18 x 768g`) | `0` |

Charging `3` gates per written bit (`768g` per 256-bit spill, `192g` per 64-bit push/call-RA/pair of 32-bit writes):
- Explicit fixed stack writes: `fe_gb = 49,152*768 + 132,501*192 + 18*768 = 63,202,752` gates.
- Callee-saved stack pushes: `push_gb = 338,170,560` gates.
- Call return-address writes: `call_gb = 1,265,848 * 192 = 243,042,816` gates (including the `1` outer call to `run_r39_v20_online_window`).
- **Total `am_online_stack_fixed`:** `644,416,128` gates/window (`644,416,128 * G_WIN` across the run).
