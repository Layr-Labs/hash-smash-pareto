# Classical Ordinary Collision Construction for 39-Round SHA-256 (`sha256-r39-prefix-v1`) Under `collision-gates-v3` (`84.0870g`, Zero Online Addressed Memory, `< 476 KiB` Peak RAM)

## 1. Executive Summary and `collision-gates-v3` Resource Contract

This document specifies, proves, and exhibits a complete freestanding C implementation of a classical ordinary collision algorithm for 39-round SHA-256 (`sha256-r39-prefix-v1`, FIPS 180-4 standard IV, standard 512-bit padding, steps `0..38`, full 256-bit feed-forward output) scored under `hashsmash-gate-tm-v3` / `collision-gates-v3` (`D = 59,073` gates per canonical 39-round complete hash, `N = 67,133` gates per compression reference, one-MiB memory floor `2^{20}` bytes).

| Resource / Metric | Exact Value | Notes |
| :--- | :--- | :--- |
| Target profile | `sha256-r39-prefix-v1` | Standard IV, standard FIPS 180-4 padding, 128-byte (2-block + identical pad block) messages |
| Cost model / policy | `collision-gates-v3` / `hashsmash-gate-tm-v3` | `D = 59,073`, `N = 67,133`, `time_unit = canonical-complete-hash-equivalents` |
| Online `B_win` (per Super-Window) | `56,131,490,228` gates (`56.131B`) | All 25 online sites at `CAP+1`, conservative `64g` `int64_or` on `SHL1_IN`, `H_win = 49,170`, `G.BR`/`G.STK.2`/`G.STK.3`, `0` online addressed memory |
| Super-Windows `G_WIN` | `21,622,277,197,687,332,468` | `ceil(0.4960 / (263.80 * 2^-73.284041 - 2^-94))`, `Pr_coins >= 0.391038 > 0.39` |
| Offline preprocessing (`ab=15`) | `340,455,628,964,211,697,916,488` gates | `preprocessing_log2 = 62.33` (exact `62.3216`; exhibited `G.ADV` + `3x` `P0a/P1P2` + exhibited `G.PRB` + Wave-19C), `< 1e-6` bit impact on `time_log2` |
| Total `time_log2` | `84.087032729751` | Exact upward-rounded 12-digit engine score (`-0.2287` bits below `da1014a` at `84.315742g`) |
| Peak memory (`memory_log2_bytes`) | `20` (`<= 968,786 B` across all phases) | Online engine `486,635 B` (`475.23 KiB`); `G.PRB` `488,166 B` (`476.72 KiB`); `G.ADV` `968,786 B` (`946.08 KiB`); Wave-19C streaming `< 256 KiB` — all `< 1 MiB` |
| Non-uniform advice | `<= 472` bytes (`nonuniform_advice_log2_bytes = 9`) | `256 B` online `ADV_MEM[8]` (SHA-256 `ea3ac01995dba32a23909c29da8526217a3e134b1b6cc656045407f33dd1559b`) + `140 B` offline `D_PROF[0..34]` + `36 B` distinct (`56 B` un-deduplicated) sparse Δ-spec constants (`+ 20 B` `D_DELTA16` already in `ADV_MEM` -> `432 B` distinct / `<= 472 B` maximal `<= 512 B`) |
| Success probability | `>= 0.39` (analytic bound `>= 0.391038`) | Joint 99% confidence Maurer-Pontil EB (`ln(400)`, `delta = 0.005` each on `Z_w` `n = 2,048` and Wave-19C `n = 512`, union `<= 0.01`) |

### Architectural Summary

Relative to the `ef0e26f8` zero-RAM v5.1 architecture (`86.3641g`) and the `da1014a` frontier (`84.3157g`), the monolithic freestanding C engine (`r39_v20_freestanding.c`, `948` lines, SHA-256 `c847cf631412269b17d44e44a80b187693945f7c46ad0023263e80a45a4d6d3c`) combines six verified components while drawing 100% fresh 512-bit block-0 inputs per chaining value (no `B_0[15]` caching heuristic), billing `SHL1_IN` conservatively at full `64g` `int64_or`, and executing zero online addressed-memory operations:

1. **Neutral gauge shift `delta = 0x3f0001b8` (`190324_lean_base`):** Preserves Steps `13..38` and `(S17L, S17R)` bit-for-bit while aligning `4` top `F_0` cosets (`0x211fd776, 0x211fc776, 0x211f5776, 0x211f4776`) onto an identical `756`-row Stage-2 table (`252` active `(a2_0, f1)` pairs x `3` ways) and collapsing `mid11` to a single bucket `0x3de` with `K_4` fitting in `10` shared `u256` planes (`320 B`).
2. **Exact `u128` (`2 x u64`) 8-block Stage-1 `11A_d18` filter:** Evaluates `1,024` `A` candidates (`2,048` including Stage-1-invisible `A[31]`) with `p_F9 = 113/128` (`88.28%`, verified exhaustively over `14,464 / 16,384` carry-coupled `(A, B)` states).
3. **Topologically scheduled `2,044`-op `S3b` Stage-1.5 filter + unique-`u` `ru5` oracle:** Screens `256` lanes in parallel (`1,418 xor256 + 403 and256 + 223 or256 = 2,044`, strictly forward-directed straight-line SSA, `0` branches, `0` spills), followed by `ru5_phase1` (`157 xor1 + 24 and1 + 10 or1` plus `26` `not1` conservatively billed as `int1_xor` = `183` total) and `ru5_phase2` (`81 xor1` plus `11` `not1` conservatively billed as `int1_xor` = `92` total) recovering unique 32-bit `u`. Exhibited freestanding `p0_discover_advice_bounded_v20.c` derives all parameters zero-hint from `140 B` `D_PROF[0..34]` and synthesizes joint AND+XOR Kahn-verified (`0` cycle nodes) and functionally verified (`0` FN / `0` FP / `0` `u`-mismatches) `S3b` (`2,038 <= 2,044`) and `ru5` (`190 / 75 <= 191 / 81`) circuits directly inside `< 1 MiB` RAM.
4. **Lockstep 6-stream DeMorgan `3-Way u252` Stage-2 engine:** Solves `X = cn2 - (s0(Y) - Y) == kap` directly with `320 B` shared `K4`, exact 5-eq `kap_hi10p` (`0` FP / `0` FN over all `1,024` `hi10p`), and DeMorgan `s2_vo(a,b) = ~((~a)&(~b))` (`0` `or256` in Stage-2), giving exhaustively verified per-category bounds: `fast6 = (525 xor256, 168 and256, 0 or256)`, `mid42 delta = (+20, +1, 0)`, `fb delta = (+517, +162, 0)` unconditionally covering `S2_SC_R18_0 != S2_SC_R18_2` and 6-stream muxing, followed by scalar `reconstruct_y` + 3-bit `f10_ok` (`8 int1_xor + 2 int1_and = 10g`).
5. **Zero-table closed-form `u8`/`u16`/`u32` prefix-pruned Stage-3 with 1-per-CV best-tier selection and `r18_s18_ok` pre-filter:** Selects at most ONE good pair per CV (`T1 > T2 > T3` strictly as a function of `W_11`, before inspecting Step 18), checks exact `r18_s18_ok(W_18)` (`Pr = 2^-17`, identical to Wave-19C), and invokes `2 x compress39_ver_reg` only on survivors (`<= CAP_G_R18 + 1 = 9`, so `H_win = 49,170`).
6. **10-slot shift-register CV buffer (`CV_SLOT_0..9`):** Eliminates indexed CV lookup (`0` online addressed memory), maintains `>= 99.9%` batch fill (`fl mean = 6,144.25`), and uses `81` `select32` gates in `load_cv_slot`.

## 2. Target Specification and Fresh-Coin 2-Block Standard-IV Padding

The target `sha256-r39-prefix-v1` applies FIPS 180-4 padding (`0x80`, zeros to `56 mod 64`, 64-bit big-endian bit length) and runs steps `0..38` of SHA-256 compression `F_39` from standard `IV_256 = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)`.

Each candidate pair `(M_0, M_1)` consists of two 128-byte (2-block) messages sharing an identical fresh uniform 512-bit first block `B_0` drawn from two calls to `independent_uniform_random256`:
- `M_0 = B_0 || B_1^L` and `M_1 = B_0 || B_1^R`, with `B_1^R - B_1^L = dW[0..15] = (0,0,0,0,0,0,0,0, 0x80000000, 0xef002000, 0x80000000, 0xebfbcaa8, 0xffdfb000, 0, 0, 0) != 0`, so `M_0 != M_1` deterministically.
- Both messages have length `1024` bits, so FIPS 180-4 appends the identical third padding block `P = 0x80000000 || 0^13 || 0x00000000 || 0x00000400` to both.
- If `CV = F_39(IV_256, B_0)` and `F_39(CV, B_1^L) == F_39(CV, B_1^R)`, then `F_39(., P)` receives identical chaining state and block `P` on both branches, producing an exact 256-bit ordinary collision `SHA256_39(M_0) == SHA256_39(M_1)`.
- Because every CV in every Super-Window uses a fresh independent 512-bit `B_0` (`49,152` full `F_39` evaluations/window billed at `N = 67,133`), the `49,152` CVs per Super-Window are mutually independent and identically distributed.

## 3. Complete 39-Round Differential Characteristic, Core (`190324_lean_base`), and Theorems 1–3

### 3.1 Complete 39-Round Differential Characteristic (`t = 0..38`) and `D_PROF[35]` Decoding

Let `(A_L[t], E_L[t])`, `(A_R[t], E_R[t])` be unmodified FIPS-180-4 SHA-256 outputs at step `t` (`0..38`), with pre-step-0 state `(A[-1..-4], E[-1..-4]) = CV`, message words `W_L[t], W_R[t]`, `dX = (X_R - X_L) mod 2^32`, `xX = X_R ^ X_L`:
`T1[t] = E[t-4] + S1(E[t-1]) + Ch(E[t-1],E[t-2],E[t-3]) + K[t] + W[t]`, `T2[t] = S0(A[t-1]) + Maj(A[t-1],A[t-2],A[t-3])`, `A[t] = T1[t]+T2[t]`, `E[t] = A[t-4]+T1[t]`.

`dS0[t] = S0(A_R[t])-S0(A_L[t])` and `dS1[t] = S1(E_R[t])-S1(E_L[t])` feed step `t+1`; `dCh[t]`, `dMaj[t]` are evaluated inside step `t`. Table entries are 32-bit hex (`0` = `00000000`); all entries are `0` on `t = 0..7` and `t = 28..38`. All values are invariant under the neutral gauge shift `(A[4],E[8],W[12]) -> (A[4]+delta,E[8]+delta,W[12]-delta)` (`delta = 0x3f0001b8`, applied to both `L` and `R`).

|t|dW[t]|dA[t]|xA[t]|dE[t]|xE[t]|dS0[t]|dS1[t]|dCh[t]|dMaj[t]|
|-:|-|-|-|-|-|-|-|-|-|
|8|80000000|80000000|80000000|80000000|80000000|2003fe00|01efffc0|0|0|
|9|ef002000|10f41dc0|f77425c0|f0f01fc0|1117e040|3ecb910c|7d6e32b5|0|0|
|10|80000000|00000001|00000001|6d7072b5|9ef38db7|c007fc00|f1493788|70024000|53c3fc40|
|11|ebfbcaa8|0|0|dcd80280|7f280680|0|440ffadd|ff930050|63200180|
|12|ffdfb000|09800000|09800000|787bffff|89840001|01e043da|3bf31fbc|348c5522|11040001|
|13|0|ad72f80b|52930817|b386d1f0|54793610|b7f60835|7a3f9d4c|75af74b4|09000001|
|14|0|7ff80040|80080040|00000001|00000001|01f8fe30|03dfff80|184fefff|c801f80b|
|15|0|1ff3fe40|200c0240|e0000000|20000000|e604ffb0|ff7c0010|ff47fe00|3dfb0010|
|16|ef002000|f9fe0000|0a020000|00000200|00000200|0a802fc8|40010008|8f87e1f1|1d78fe50|
|17|80000000|0|0|00fac803|01053803|0|81080dbf|dffffe00|a1f80040|
|18|0|80000000|80000000|0|0|2003fe00|0|fefff200|fff80040|
|19|0|0|0|fff00040|00100040|0|00001dff|fffc0200|0|
|20|0|0|0|f9fe0000|var|0|var|ffffe001|0|
|21|0|0|0|0|0|0|0|var|0|
|22|0|0|0|80000000|80000000|0|var|0|0|
|23|0|0|0|0|0|0|0|var|0|
|24|06020000|0|0|0|0|0|0|0|0|
|25|0|0|0|0|0|0|0|0|0|
|26|80000000|0|0|0|0|0|0|0|0|
|27|0|0|0|0|0|0|0|0|0|

- **Variable cancellations (`t=20..23`):** At `t=20`, `E_R[20] = E_L[20] + 0xf9fe0000` allows arbitrary carries (clean and non-clean), cancelling at `t=21` via `dE[17] + dS1[20] + dCh[21] = 0 mod 2^32`. At `t=22..23`, `dS1[22] = S1(E_L[22]^H)-S1(E_L[22])` cancels via `dE[19] + dS1[22] + dCh[23] = 0 mod 2^32`.
- **Schedule closure (`W[t] = s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]`):** `dW[16]=dW[9]`, `dW[17]=dW[10]=H`, `dW[18]=ds1(W[16])+dW[11]=0`, `dW[19]=ds1(W[17])+dW[12]=0`, `dW[20..22]=0`, `dW[23]=dW[16]+ds0(W[8])=0` (`F_8`), `dW[24]=dW[17]+ds0(W[9])+dW[8]=Z0` (`F_9`), `dW[25]=ds0(W[10])+dW[9]=0` (`F_10`), `dW[26]=ds1(W[24])+ds0(W[11])+H=H` (iff `ds1(W[24])=-ds0(W[11])`), `dW[27]=ds0(W[12])+dW[11]=0`, `dW[28]=ds1(W[26])+dW[12]=0` (iff `ds1(W[26])=0x00205000`), `dW[29..30]=0`, `dW[31]=dW[24]+ds0(W[16])=0`, `dW[32]=ds0(W[17])+dW[16]=0`, `dW[33]=dW[26]+dW[17]=0`, `dW[34..38]=0`.

#### Exact Word-by-Word Decoding of Non-Uniform Advice `D_PROF[35]` (`140 B`)

In freestanding `p0_discover_advice_bounded_v20.c` (`disc_190324_core_bounded`), the sole characteristic inputs are `D_DELTA16[8..12]=(0x80000000,0xef002000,0x80000000,0xebfbcaa8,0xffdfb000)`, sparse constants (`dA[8]=xA[8]=dE[8]=xE[8]=dA[18]=0x80000000`, `dA[10]=xA[10]=1`, `dS0[10]=0xc007fc00`, `dE[14]=xE[14]=1`, `dS1[14]=0x03dfff80`, `dE[15]=0xe0000000`, `xE[15]=0x20000000`, `dS1[15]=0xff7c0010`, `dE[16]=xE[16]=0x200`, `dS1[16]=0x40010008`), and `D_PROF[0..34]` (zero external files; zero index hints). `dS0[8]=dA[9]-dE[9]`, `dS1[8]=dE[9]-dW[9]`, `dMaj[9..18]`, `dCh[10..18]` are computed algebraically.

|Idx|Hex|Field|Idx|Hex|Field|Idx|Hex|Field|
|-:|-|-|-:|-|-|-:|-|-|
|0|10f41dc0|dA[9]|12|6d7072b5|dE[10]|24|01e043da|dS0[12]|
|1|09800000|dA[12]=xA[12]|13|dcd80280|dE[11]|25|b7f60835|dS0[13]|
|2|ad72f80b|dA[13]|14|787bffff|dE[12]|26|01f8fe30|dS0[14]|
|3|7ff80040|dA[14]|15|b386d1f0|dE[13]|27|e604ffb0|dS0[15]|
|4|1ff3fe40|dA[15]|16|00fac803|dE[17]|28|0a802fc8|dS0[16]|
|5|f9fe0000|dA[16]|17|1117e040|xE[9]|29|7d6e32b5|dS1[9]|
|6|f77425c0|xA[9]|18|9ef38db7|xE[10]|30|f1493788|dS1[10]|
|7|52930817|xA[13]|19|7f280680|xE[11]|31|440ffadd|dS1[11]|
|8|80080040|xA[14]|20|89840001|xE[12]|32|3bf31fbc|dS1[12]|
|9|200c0240|xA[15]|21|54793610|xE[13]|33|7a3f9d4c|dS1[13]|
|10|0a020000|xA[16]|22|01053803|xE[17]|34|81080dbf|dS1[17]|
|11|f0f01fc0|dE[9]|23|3ecb910c|dS0[9]|—|—|—|

`D_PROF[0..34]` match Section 3.1 and all 8 lifted 39R witnesses (0 discrepancies); `p0_discover_advice_bounded_v20.c` loops directly over `(i9_l2, i13_l2)` with zero index hints.

#### Shifted Semi-Free-Start Core and Neutral Gauge Shift

Applying the neutral gauge shift `delta = 0x3f0001b8` to `(A_4, E_8, F_8, W_12) -> (A_4 + delta, E_8 + delta, F_8 + delta, W_12 - delta)` leaves Steps `13..38`, `(S17L, S17R)`, and all table entries above bit-identical:
- Shifted core words: `A4 = 0xef14219c`, `A5 = 0x20eaee07`, `A6 = 0xd736b916`, `A7 = 0xf0b4f3e8`, `E8 = 0xd2b083b0`, `E9 = 0xb2d3f140`, `E10 = 0x78c59f89`, `E11 = 0xd1bddb6a`, `F8 = 0x52b083b0`, `F9 = 0xa3c41100`, `F10 = 0xe636123e`, `F11 = 0xae95ddea`, `W12 = 0xf2a6d7e0`, `W13 = 0xe4051674`, `W14 = 0xc9a01073`, `W15 = 0xa720efdc`, `G16 = 0x51b403db`, `G17 = 0x4034517d`.
- Exact Step-17 states: `S17L = (0xc23b42b3, 0xcd420365, 0x16dfa319, 0x305a4209, 0xa43dfa5c, 0x64ada895, 0x2d879805, 0xab3e0ba8)` and `S17R = (0xc23b42b3, 0xc7400365, 0x36d3a159, 0xb0524249, 0xa538c25f, 0x64adaa95, 0x0d879805, 0xab3e0ba9)`.
- Derived online constants: `C_W11 = 0x23070e1e`, `E7_BASE = 0x61defe26`, `C_E6_BASE = 0xc37b18c1`, `R2_MASK = 0x1117e040`, `R2_VAL = 0x0012c000`, `W_FIX_M = 0x14044aa8`, `W_FIX_V = 0x14044000`.

### 3.2 Theorem 1 (Stage-1 `11A_d18` Exact `u128` Filter and 3-Bit `F_8`/`F_10` Identity)

For any 32-bit word `w`, `(s0(w + 0x80000000) - s0(w)) mod 2^32 == 0x10ffe000` holds iff `(s0(w)[13], s0(w)[24], s0(w)[28]) == (1, 0, 0)`, i.e., `b13 = w[20]^w[31]^w[16] = 1`, `b24 = w[31]^w[10]^w[27] = 0`, `b28 = w[3]^w[14]^w[31] = 0` (`6 xor1 + 2 and1 = 8g` in `B_2`, conservatively charged `10g` = `8 int1_xor + 2 int1_and` pricing the `2 not1` at `1g` each). Because `A[31]` flips `a0s[31]` and `e0s[31]` without affecting bits `0..5` of `X_32 = X_v - F_0`, Stage-1 `11A_d18` evaluates `8` blocks x `128` lanes in `u128` bitsliced form and emits both `A[31] = 0` and `A[31] = 1` (`2,048` candidates/CV). Fixing `A[18] = 1` lifts `F_9(W_9)` pass rate from `97/128` to exact `113/128` (`14,464 / 16,384` carry-coupled `(A, B)` states, verified exhaustively in `verify_e2e_claw_kernel.py`).

### 3.3 Theorem 2 (Stage-1.5 Gray-Code 4-Coset `S3b` + Unique-`u` `ru5` and Stage-2 `3-Way u252`)

The four aligned `F_0` cosets `{0x211fd776, 0x211fc776, 0x211f5776, 0x211f4776}` share low 6 bits `0x36` and differ only at bits `12` (`0x1000`, `>>6 = 0x40`) and `15` (`0x8000`, `>>6 = 0x200`). Traversing them in Gray order `C0 -> C1 (+0x40) -> C3 (+0x200) -> C2 (-0x40)` uses `75 xor256 + 71 and256` gates across all 4 cosets (plus `4` `and256` validity masks). On each coset, `s15_filter_256` evaluates `32` 5-bit guess branches (`g = 4`, `msk = 0x70f`) in `1,418 xor256 + 403 and256 + 223 or256 = 2,044` B2 gates (`0` FN across all `2^19 = 524,288` elements of `D_{B8,bb6}`), and `ru5_phase1`/`ru5_phase2` uniquely recovers `u` (`32/32` bits fixed, `0` FP across `2,097,152` trials; symbolic `403` AND / `792` XOR / `223` OR and `24` AND / `10` OR verified in `verify_e2e_claw_kernel.py`, and acyclic Kahn-verified synthesis + functional evaluation verified in `p0_discover_advice_bounded_v20.c`).

In Stage-2, all `32,768` carry-locked `W_11`/`e_7` pairs under `190324_lean_base` map onto exactly `128` valid `kap` values characterized by:
- single middle bucket `mid11 = 0x3de`,
- four low-11 residues `{0x28c, 0x38c}` (Group 0, `f1 = 0`, `116` lanes) and `{0x290, 0x390}` (Group 1, `f1 = 1`, `136` lanes),
- `32` high-10 residues `hi10p = ((X - 0x00400000) >> 22) & 0x3ff` characterized exactly by `(hi10p & 0x0e4) == 0` and `hi10p[3] ^ hi10p[4] == 1` (`0` FP / `0` FN across all `1,024` `hi10p` values),
- `252` base rows `a2_0` (all with `a8 = a9 = 0`, stored in `10` shared `u256` planes = `320 B` across all 4 cosets) replicated across `3` lockstep ways `(Way 0, Way 1 = a2_0|0x100, Way 2 = k0+0x100)` x `2` `u14` parities = `6` streams (`0` FP / `0` FN / `0` pad leakage across `1,814,400` lane checks).

### 3.4 Theorem 3 (Closed-Form `u8`/`u16`/`u32` Stage-3 Prefix Tree and Exact `r18_s18_ok`)

Given `(S3_Y, S3_CW2, S3_CN2, S3_FIB)` passing `f10_ok(W_10)`, `S3_KAP = S3_CN2 - (s0(S3_Y) - S3_Y)` fixes `e_7` up to `4 * 2^6 = 256` candidate positions generated by `S3_BASE` plus offsets `{d0, 0x10, 0x400, 0x80000, 0x200000, 0x8000000, 0x40000000}`:
- Level 0 (`4` iterations, `<= 4*(CAP_F10_HIT+1)`) tests bits `0..3` of `maj(A4, a3, A2) - ch(E8, e7, e6) == FIB` in `u8` (`s3_pfx4_ok`),
- Level 1 (`<= CAP_S3_L1+1`) tests bits `0..9` in `u16` (`s3_pfx10_ok`),
- Levels 2..6 (`<= CAP_S3_NODE+1`) test bits `0..18, 0..20, 0..26, 0..29, 0..31` in `u32` (`s3_pfx_ok`) plus `(e6^e7)[31] == 0`, `f8_ok(W_8)`, and `f11_tier(W_11)`.
- `stage3_check_y` emits at most ONE good pair per CV, deterministically preferring `T1 > T2 > T3` strictly as a function of `W_11` (before evaluating `W_18` or Steps `18..38`), then sets `CV_SLOT.done = 1` and `HTC_DONE = 1` so no second pair is ever emitted for that CV.
- The single emitted pair computes `W_18 = s1(CORE_G16) + W_11 + s0(W_3) + S3_Y` and checks `r18_s18_ok(W_18)` (`E18L & 0x01153a43 == 0x00140040`, `A18R - A18L == 0x80000000`, `E18R == E18L`, `A19L == A19R`, `E19R - E19L == 0xfff00040`, identical to Section 6.1.1), invoking `test_verified_good_pair()` (`2 x compress39_ver_reg`) only on survivors (`<= CAP_G_R18 + 1 = 9`).

## 4. Exact `< 476 KiB` Static Memory Map and Complete Freestanding Engine

Compiling `r39_v20_freestanding.c` (`948` lines, `124,663 B`, SHA-256 `c847cf631412269b17d44e44a80b187693945f7c46ad0023263e80a45a4d6d3c`) with:
```sh
gcc -std=c11 -ffreestanding -Os -mavx2 -fno-builtin -fno-tree-loop-distribute-patterns     -fstack-usage -Wall -Wextra -Werror -Wuninitialized -c r39_v20_freestanding.c
```
succeeds with `0` warnings and `nm -u` containing ONLY `U independent_uniform_random256`.

| Region | Exact Size (bytes) | `readelf -SW` Align | Notes |
| :--- | ---: | ---: | :--- |
| ELF `.text` | `441,477` | `1` | `< 2^19` bytes (validates 32-bit PC in Appendix `G.BR`) |
| ELF `.data` (`ADV_MEM[8]`) | `256` | `32` | Exact 256-byte online advice (+ `140 B` `D_PROF[35]` + `36..76 B` sparse Δ-spec -> `<= 472 B <= 2^9 B`) |
| ELF `.bss` (fixed online regs + offline scratch) | `42,960` | `32` | Online `.bss` + `OFF_SCRATCH` (`10,544 B <= 2^15` words, offline-only) |
| ELF `.rodata` (`80 B`, `Al=32`) + `.rodata.cst16` (`16 B`, `Al=16`) + `.comment` (`46 B`) + `.note` (`32 B`) + `.eh_frame` (`768 B`) | `942` | `1..32` | Read-only constants and metadata |
| Peak call-chain stack (`.su` static/bounded) | `<= 744` | `16` | Offline peak `160 + 576 + 8 = 744 B`; online peak `448 B` (`-Os` TCO) / `504 B` (no-TCO) |
| Caller output buffers (`out_m0[128], out_m1[128]`) | `256` | `32` | Written once on `FOUND` |
| **Total peak RAM (online engine)** | **`<= 486,635 B`** | — | **`475.23 KiB`, headroom `561,941 B` below `1 MiB` (`memory_log2_bytes = 20`)** |

Static P4 syntax verification over the entire online engine (`@@ONLINE_P4_START@@` through `@@ONLINE_P4_END@@`): `'[' = 0`, `']' = 0`, `'->' = 0`, `'*' = 0`, variable shifts `= 0`, and `objdump -dr` confirms `indexed_mem = 0` across all `14` online functions.

### Complete Verbatim Freestanding Engine (`r39_v20_freestanding.c`, SHA-256 `c847cf631412269b17d44e44a80b187693945f7c46ad0023263e80a45a4d6d3c`)

```c
/* r39_v20_freestanding.c -- Zero-Addressed-Memory 190324_lean_base SHA-256 R39 Engine
 * collision-gates-v3 compliant (<=1 MiB RAM, M_log2=20); ZERO ptrs/arrays/var-shifts in P4.
 * ADV_MEM[8] (256B online, verified in P0a); OFF_SCRATCH (.bss, offline-only). */
#include <stdint.h>
#ifndef FREESTANDING_PRIMS_DEFINED
#define FREESTANDING_PRIMS_DEFINED
typedef uint8_t u1;typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;typedef uint64_t u128_v __attribute__((vector_size(16)));
typedef union{u128_v v;struct{u64 w0,w1;};}u128_t;typedef uint64_t u256_v __attribute__((vector_size(32)));typedef union{u256_v v;struct{u64 w0,w1,w2,w3;};}u256_t;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define NOINLINE static __attribute__((noinline))
#endif
#define FOUND 1
#define NOT_FOUND 0
#define CAP_ABORT 3
ALWAYS_INLINE u1 not1(u1 a){return(u1)(a^1u);}ALWAYS_INLINE u1 x1(u1 a,u1 b){return(u1)((a^b)&1u);}ALWAYS_INLINE u1 a1(u1 a,u1 b){return(u1)((a&b)&1u);}
ALWAYS_INLINE u1 o1(u1 a,u1 b){return(u1)((a|b)&1u);}ALWAYS_INLINE u1 eq1(u1 a,u1 b){return(u1)(((a^b)&1u)^1u);}ALWAYS_INLINE u1 select1(u1 s,u1 a,u1 b){return s?a:b;}
ALWAYS_INLINE u8 add8(u8 a,u8 b){return(u8)(a+b);}ALWAYS_INLINE u8 sub8(u8 a,u8 b){return(u8)(a-b);}ALWAYS_INLINE u8 and8(u8 a,u8 b){return(u8)(a&b);}
ALWAYS_INLINE u8 xor8(u8 a,u8 b){return(u8)(a^b);}ALWAYS_INLINE u8 or8(u8 a,u8 b){return(u8)(a|b);}ALWAYS_INLINE u16 add16(u16 a,u16 b){return(u16)(a+b);}
ALWAYS_INLINE u16 sub16(u16 a,u16 b){return(u16)(a-b);}ALWAYS_INLINE u16 and16(u16 a,u16 b){return(u16)(a&b);}ALWAYS_INLINE u16 or16(u16 a,u16 b){return(u16)(a|b);}
ALWAYS_INLINE u16 xor16(u16 a,u16 b){return(u16)(a^b);}ALWAYS_INLINE u8 select8(u1 s,u8 a,u8 b){return s?a:b;}ALWAYS_INLINE u16 select16(u1 s,u16 a,u16 b){return s?a:b;}
ALWAYS_INLINE u32 select32(u1 s,u32 a,u32 b){return s?a:b;}ALWAYS_INLINE u64 select64(u1 s,u64 a,u64 b){return s?a:b;}
ALWAYS_INLINE u1 pick16_b(u16 w,u1 b0,u1 b1,u1 b2,u1 b3){u8 x8=select8(b3,(u8)(w>>8u),(u8)w);u1 q0=select1(b2,(u1)((x8>>4u)&1u),(u1)((x8>>0u)&1u));
u1 q1=select1(b2,(u1)((x8>>5u)&1u),(u1)((x8>>1u)&1u));u1 q2=select1(b2,(u1)((x8>>6u)&1u),(u1)((x8>>2u)&1u));u1 q3=select1(b2,(u1)((x8>>7u)&1u),(u1)((x8>>3u)&1u));
return select1(b1,select1(b0,q3,q2),select1(b0,q1,q0));}ALWAYS_INLINE u16 ctz16(u16 x){return(u16)__builtin_ctz((u32)x);}ALWAYS_INLINE u32 ctz32(u32 x){return(u32)__builtin_ctz(x);}
ALWAYS_INLINE u64 or64(u64 a,u64 b){return a|b;}ALWAYS_INLINE u64 pk2(u32 lo,u32 hi){return(u64)lo|((u64)hi<<32u);}ALWAYS_INLINE u128_v vn128(u128_v a){return ~a;}
ALWAYS_INLINE u128_v vx128(u128_v a,u128_v b){return a^b;}ALWAYS_INLINE u128_v vxn128(u128_v a,u128_v b){return ~(a^b);}ALWAYS_INLINE u128_v va128(u128_v a,u128_v b){return a&b;}
ALWAYS_INLINE u128_v vd128(u128_v a,u128_v b){return ~((~a)&(~b));}ALWAYS_INLINE u256_t u256_mk4(u64 a,u64 b,u64 c,u64 d){u256_t r;r.v=(u256_v){a,b,c,d};return r;}
ALWAYS_INLINE u256_t u256_zero(void){return u256_mk4(0ULL,0ULL,0ULL,0ULL);}ALWAYS_INLINE u256_t u256_ones(void){return u256_mk4(~0ULL,~0ULL,~0ULL,~0ULL);}
ALWAYS_INLINE u256_v vn(u256_v a){return ~a;}ALWAYS_INLINE u256_v vx(u256_v a,u256_v b){return a^b;}ALWAYS_INLINE u256_v vxn(u256_v a,u256_v b){return ~(a^b);}
ALWAYS_INLINE u256_v va(u256_v a,u256_v b){return a&b;}ALWAYS_INLINE u256_v vo(u256_v a,u256_v b){return a|b;}ALWAYS_INLINE u256_v vd(u256_v a,u256_v b){return ~((~a)&(~b));}
ALWAYS_INLINE u1 u256_nz(u256_t v){return(u1)(or64(or64(v.w0,v.w1),or64(v.w2,v.w3))!=0ULL);}
ALWAYS_INLINE u256_t add256(u256_t a,u64 imm){u64 s0=a.w0+imm,c0=(s0<a.w0)?1ULL:0ULL;u64 s1=a.w1+c0,c1=(s1<a.w1)?1ULL:0ULL;u64 s2=a.w2+c1,c2=(s2<a.w2)?1ULL:0ULL;u64 s3=a.w3+c2;
return u256_mk4(s0,s1,s2,s3);}
ALWAYS_INLINE u1 uorder256_lt(u256_t a,u256_t b){if(a.w3!=b.w3){return(a.w3<b.w3)?1u:0u;}if(a.w2!=b.w2){return(a.w2<b.w2)?1u:0u;}if(a.w1!=b.w1){return(a.w1<b.w1)?1u:0u;}
return(a.w0<b.w0)?1u:0u;}ALWAYS_INLINE u32 rotr32(u32 x,u32 n){return(x>>n)|(x<<(32u-n));}ALWAYS_INLINE u32 S0(u32 x){return rotr32(x,2u)^rotr32(x,13u)^rotr32(x,22u);}
ALWAYS_INLINE u32 S1(u32 x){return rotr32(x,6u)^rotr32(x,11u)^rotr32(x,25u);}ALWAYS_INLINE u32 s0(u32 x){return rotr32(x,7u)^rotr32(x,18u)^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x){return rotr32(x,17u)^rotr32(x,19u)^(x>>10u);}ALWAYS_INLINE u32 ch32(u32 x,u32 y,u32 z){return(x&y)^((~x)&z);}
ALWAYS_INLINE u32 maj32(u32 x,u32 y,u32 z){return(x&y)^(x&z)^(y&z);}
ALWAYS_INLINE u1 f8_ok(u32 w){u1 b13=x1(x1((u1)((w>>20u)&1u),(u1)((w>>31u)&1u)),(u1)((w>>16u)&1u));u1 b24=x1(x1((u1)((w>>31u)&1u),(u1)((w>>10u)&1u)),(u1)((w>>27u)&1u));
u1 b28=x1(x1((u1)((w>>3u)&1u),(u1)((w>>14u)&1u)),(u1)((w>>31u)&1u));return a1(a1(b13,not1(b24)),not1(b28));}ALWAYS_INLINE u1 f10_ok(u32 w){return f8_ok(w);}
ALWAYS_INLINE u1 f9_ok(u32 w){return(u1)((s0(w+0xef002000u)-s0(w))==0x06020000u);}
ALWAYS_INLINE u8 f11_tier(u32 w11){u32 d=s0(w11+0xebfbcaa8u)-s0(w11);if(d==0x3ffe7cbfu||d==0x40017cbfu){return 1u;}if(d==0x3ffd7cbfu||d==0x40027cbfu){return 2u;}return 3u;}
extern void independent_uniform_random256(u256_t *out);u256_t ADV_MEM[8]={{.v={0x20eaee07ef14219cULL,0xf0b4f3e8d736b916ULL,0xb2d3f140d2b083b0ULL,0xd1bddb6a78c59f89ULL}},
{.v={0xe4051674f2a6d7e0ULL,0xa720efdcc9a01073ULL,0x4034517d51b403dbULL,0xef00200080000000ULL}},{.v={0xebfbcaa880000000ULL,0x52b083b0ffdfb000ULL,0xe636123ea3c41100ULL,0x3f0001b8ae95ddeaULL}},
{.v={0x211fc776211fd776ULL,0x211f4776211f5776ULL,0xcd420365c23b42b3ULL,0x305a420916dfa319ULL}},{.v={0x64ada895a43dfa5cULL,0xab3e0ba82d879805ULL,0xc7400365c23b42b3ULL,0xb052424936d3a159ULL}},
{.v={0x64adaa95a538c25fULL,0xab3e0ba90d879805ULL,0x0012c0001117e040ULL,0x1404400014044aa8ULL}},{.v={0x000002900000028cULL,0x000003900000038cULL,0x000002f4000003deULL,0x0014004001153a43ULL}},
{.v={0x0000019300000004ULL,0x00000018000000dfULL,0x000080000000000aULL,0x00000000319770dbULL}}};
static const u256_t IV_256={.v={0xbb67ae856a09e667ULL,0xa54ff53a3c6ef372ULL,0x9b05688c510e527fULL,0x5be0cd191f83d9abULL}};
static const u256_t G_WIN_256={.v={0x2c11c28d332e9e74ULL,1ULL,0ULL,0ULL}};static volatile u32 CORE_A4,CORE_A5,CORE_A6,CORE_A7,CORE_E8,CORE_E9,CORE_E10,CORE_E11;
static volatile u32 CORE_W12,CORE_W13,CORE_W14,CORE_W15,CORE_G16,CORE_G17;static volatile u32 S1_W14,S1_W15,C_W9_BASE,E7_BASE,C_E6_BASE,C_W11;
static volatile u32 R2_MASK_R,R2_VAL_R,W_FIX_M_R,W_FIX_V_R;static volatile u32 R18_T1B_L,R18_T2_L,R18_T1B_R,R18_T2_R;
static volatile u32 S17L_0,S17L_1,S17L_2,S17L_3,S17L_4,S17L_5,S17L_6,S17L_7;static volatile u32 S17R_0,S17R_1,S17R_2,S17R_3,S17R_4,S17R_5,S17R_6,S17R_7;
static u32 F0_0_R,F0_1_R,F0_2_R,F0_3_R;typedef struct{u32 adv[64];u32 kap_list[128];u8 seen_a2[4][2048];u16 g0_a2[256];u16 g1_a2[256];u32 w11_stk_w[40];u8 w11_stk_b[40];u8 w11_stk_br[40];
u64 dp_up[4];u64 dp_nup[4];u16 a2_stk_v[64];u8 a2_stk_b[64];u8 a2_stk_s[64];}off_scratch_t;static off_scratch_t OFF_SCRATCH;
_Static_assert(sizeof(off_scratch_t)<=32768u * 32u,"OFF_SCRATCH <= 2^15 u256 words (ab=15)");static const u32 K39_OFF[20]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,
0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu};
static void off_u256_setbit(u256_t *v,u32 lane){u32 limb=lane>>6u,bit=lane&63u;if(limb==0u){v->w0|=(1ULL<<bit);}else if(limb==1u){v->w1|=(1ULL<<bit);}else if(limb==2u){v->w2|=(1ULL<<bit);}
else{v->w3|=(1ULL<<bit);}}static volatile u256_t K4_A2_0,K4_A2_1,K4_A2_2,K4_A2_3,K4_A2_4,K4_A2_5;static volatile u256_t K4_A2_6,K4_A2_7,K4_A2_10,K4_MF1;
NOINLINE int phase_P0a_find_core(void){off_scratch_t *s=&OFF_SCRATCH;for(u32 i=0u;i<8u;i++){u256_t v=ADV_MEM[i];s->adv[i * 8u+0u]=(u32)(v.w0);s->adv[i * 8u+1u]=(u32)(v.w0>>32u);
s->adv[i * 8u+2u]=(u32)(v.w1);s->adv[i * 8u+3u]=(u32)(v.w1>>32u);s->adv[i * 8u+4u]=(u32)(v.w2);s->adv[i * 8u+5u]=(u32)(v.w2>>32u);s->adv[i * 8u+6u]=(u32)(v.w3);
s->adv[i * 8u+7u]=(u32)(v.w3>>32u);}u32 ck=0x811c9dc5u;for(u32 i=0u;i<62u;i++){ck^=s->adv[i];ck *=0x01000193u;}if(ck!=s->adv[62]){return 0;}
u32 a4=s->adv[0],a5=s->adv[1],a6=s->adv[2],a7=s->adv[3];u32 e8=s->adv[4],e9=s->adv[5],e10=s->adv[6],e11=s->adv[7];u32 w12=s->adv[8],w13=s->adv[9],w14=s->adv[10],w15=s->adv[11];
u32 g16=s->adv[12],g17=s->adv[13];u32 dw8=s->adv[14],dw9=s->adv[15],dw10=s->adv[16],dw11=s->adv[17],dw12=s->adv[18];u32 f8=s->adv[19],f9=s->adv[20],f10=s->adv[21],f11=s->adv[22];
if(dw8!=0x80000000u||dw9!=0xef002000u||dw10!=0x80000000u|| dw11!=0xebfbcaa8u||dw12!=0xffdfb000u){return 0;}if((f8-e8)!=0x80000000u){return 0;}u32 e7_ref=0x0012c000u;
u32 dch10=ch32(f9,f8,e7_ref)-ch32(e9,e8,e7_ref);u32 r2m=e9^f9,r2v=0u;int br=0;for(u32 b=0u;b<32u;b++){u32 c0=(e9>>b)&1u,c1=(f9>>b)&1u;u32 e8b=(e8>>b)&1u,f8b=(f8>>b)&1u,tb=(dch10>>b)&1u;
if(c0!=c1){for(u32 e7b=0u;e7b<2u;e7b++){int df=(int)(c1?f8b:e7b)-(int)(c0?e8b:e7b)-br;if((u32)(df&1)==tb){if(e7b){r2v|=(1u<<b);}br=(df<0)?1:0;break;}}}else{
int df=(c0?((int)f8b-(int)e8b):0)-br;br=(df<0)?1:0;}}u32 canon_dx=s1(s0(0x80000000u));u32 carry=canon_dx^dw11;u32 w_fix_m=(dw11^carry)&0x7fffffffu;u32 w_fix_v=(carry>>1u)&w_fix_m;
CORE_A4=a4;CORE_A5=a5;CORE_A6=a6;CORE_A7=a7;CORE_E8=e8;CORE_E9=e9;CORE_E10=e10;CORE_E11=e11;CORE_W12=w12;CORE_W13=w13;CORE_W14=w14;CORE_W15=w15;CORE_G16=g16;CORE_G17=g17;
S1_W14=s1(w14);S1_W15=s1(w15);C_W9_BASE=e9-a5-a5+S0(a4)-S1(e8)-K39_OFF[9];E7_BASE=a7-S0(a6)-maj32(a6,a5,a4);C_E6_BASE=a6-S0(a5);C_W11=e11-a7-S1(e10)-ch32(e10,e9,e8)-K39_OFF[11];
R2_MASK_R=r2m;R2_VAL_R=r2v;W_FIX_M_R=w_fix_m;W_FIX_V_R=w_fix_v;if(r2m!=s->adv[44]||r2v!=s->adv[45]||w_fix_m!=s->adv[46]||w_fix_v!=s->adv[47]){return 0;}
S17L_0=s->adv[28];S17L_1=s->adv[29];S17L_2=s->adv[30];S17L_3=s->adv[31];S17L_4=s->adv[32];S17L_5=s->adv[33];S17L_6=s->adv[34];S17L_7=s->adv[35];
S17R_0=s->adv[36];S17R_1=s->adv[37];S17R_2=s->adv[38];S17R_3=s->adv[39];S17R_4=s->adv[40];S17R_5=s->adv[41];S17R_6=s->adv[42];S17R_7=s->adv[43];u32 a8L=e8-a4+S0(a7)+maj32(a7,a6,a5);
u32 a9L=e9-a5+S0(a8L)+maj32(a8L,a7,a6);u32 a10L=e10-a6+S0(a9L)+maj32(a9L,a8L,a7);u32 a11L=e11-a7+S0(a10L)+maj32(a10L,a9L,a8L);u32 a8R=f8-a4+S0(a7)+maj32(a7,a6,a5);
u32 a9R=f9-a5+S0(a8R)+maj32(a8R,a7,a6);u32 a10R=f10-a6+S0(a9R)+maj32(a9R,a8R,a7);u32 a11R=f11-a7+S0(a10R)+maj32(a10R,a9R,a8R);u32 stL[8]={a11L,a10L,a9L,a8L,e11,e10,e9,e8};
u32 stR[8]={a11R,a10R,a9R,a8R,f11,f10,f9,f8};u32 wL[6]={w12,w13,w14,w15,g16,g17};u32 wR[6]={w12+dw12,w13,w14,w15,g16+0xef002000u,g17+0x80000000u};for(u32 r=0u;r<6u;r++){
u32 t1L=stL[7]+S1(stL[4])+ch32(stL[4],stL[5],stL[6])+K39_OFF[12u+r]+wL[r];u32 t2L=S0(stL[0])+maj32(stL[0],stL[1],stL[2]);stL[7]=stL[6];stL[6]=stL[5];stL[5]=stL[4];stL[4]=stL[3]+t1L;
stL[3]=stL[2];stL[2]=stL[1];stL[1]=stL[0];stL[0]=t1L+t2L;u32 t1R=stR[7]+S1(stR[4])+ch32(stR[4],stR[5],stR[6])+K39_OFF[12u+r]+wR[r];u32 t2R=S0(stR[0])+maj32(stR[0],stR[1],stR[2]);
stR[7]=stR[6];stR[6]=stR[5];stR[5]=stR[4];stR[4]=stR[3]+t1R;stR[3]=stR[2];stR[2]=stR[1];stR[1]=stR[0];stR[0]=t1R+t2R;}if(stL[0]!=S17L_0||stL[1]!=S17L_1||stL[2]!=S17L_2||stL[3]!=S17L_3||
stL[4]!=S17L_4||stL[5]!=S17L_5||stL[6]!=S17L_6||stL[7]!=S17L_7){return 0;}if(stR[0]!=S17R_0||stR[1]!=S17R_1||stR[2]!=S17R_2||stR[3]!=S17R_3||
stR[4]!=S17R_4||stR[5]!=S17R_5||stR[6]!=S17R_6||stR[7]!=S17R_7){return 0;}R18_T1B_L=S17L_7+S1(S17L_4)+ch32(S17L_4,S17L_5,S17L_6)+K39_OFF[18];R18_T2_L=S0(S17L_0)+maj32(S17L_0,S17L_1,S17L_2);
R18_T1B_R=S17R_7+S1(S17R_4)+ch32(S17R_4,S17R_5,S17R_6)+K39_OFF[18];R18_T2_R=S0(S17R_0)+maj32(S17R_0,S17R_1,S17R_2);F0_0_R=s->adv[24];F0_1_R=s->adv[25];F0_2_R=s->adv[26];F0_3_R=s->adv[27];
return 1;}
static void p12_mark_a2lo(off_scratch_t *s,u32 a3,u32 c6,u32 e7,u32 eta,u32 ki){u32 a4=CORE_A4,e8=CORE_E8,e7_31=(e7>>31u)&1u;for(u32 st=0u;st<4u;st++){s->dp_up[st]=1ULL;}
for(int b=31;b>=11;b--){u32 ub=(u32)b;u32 a4b=(a4>>ub)&1u,a3b=(a3>>ub)&1u,c6b=(c6>>ub)&1u;u32 e8b=(e8>>ub)&1u,e7b=(e7>>ub)&1u,tb=(eta>>ub)&1u;u32 m0=a4b&a3b,m1=a4b|a3b;
for(u32 st=0u;st<4u;st++){int ce=(int)(st>>1u),br=(int)(st&1u);u64 acc=0ULL;for(u32 v=0u;v<2u;v++){int s6=(int)v+(int)c6b+ce;u32 e6b=(u32)(s6&1);if(b==31&&e6b!=e7_31){continue;}
int df=(int)(v?m1:m0)-(int)(e8b?e7b:e6b)-br;if(b<31&&((u32)(df&1)!=tb)){continue;}acc+=s->dp_up[((u32)(s6>>1)<<1u)|(u32)(df<0?1:0)];}s->dp_nup[st]=acc;}
for(u32 st=0u;st<4u;st++){s->dp_up[st]=s->dp_nup[st];}}if((s->dp_up[0]|s->dp_up[1]|s->dp_up[2]|s->dp_up[3])==0ULL){return;}u32 sp=0u;
s->a2_stk_b[sp]=0u;s->a2_stk_s[sp]=0u;s->a2_stk_v[sp]=0u;sp++;while(sp>0u){sp--;u32 b=s->a2_stk_b[sp],st=s->a2_stk_s[sp];u16 a2=s->a2_stk_v[sp];if(b==11u){
if(s->dp_up[st]!=0ULL){s->seen_a2[ki][a2]=1u;}continue;}u32 a4b=(a4>>b)&1u,a3b=(a3>>b)&1u,c6b=(c6>>b)&1u;u32 e8b=(e8>>b)&1u,e7b=(e7>>b)&1u,tb=(eta>>b)&1u;u32 m0=a4b&a3b,m1=a4b|a3b;
int ce=(int)(st>>1u),br=(int)(st&1u);for(u32 v=0u;v<2u;v++){int s6=(int)v+(int)c6b+ce;u32 e6b=(u32)(s6&1);int df=(int)(v?m1:m0)-(int)(e8b?e7b:e6b)-br;if((u32)(df&1)!=tb){continue;}
s->a2_stk_b[sp]=(u8)(b+1u);s->a2_stk_s[sp]=(u8)(((u32)(s6>>1)<<1u)|(u32)(df<0?1:0));s->a2_stk_v[sp]=(u16)(a2|(u16)(v<<b));sp++;}}}
NOINLINE int phase_P1_P2_build_k4(void){off_scratch_t *s=&OFF_SCRATCH;u32 a4=CORE_A4,a5=CORE_A5,a6=CORE_A6;u32 e8=CORE_E8,e9=CORE_E9,e10=CORE_E10;
u32 cw11=C_W11,e7b=E7_BASE,c6b=C_E6_BASE,s1e9=S1(e9);u32 r2m=R2_MASK_R,r2v=R2_VAL_R,wfm=W_FIX_M_R,wfv=W_FIX_V_R;for(u32 ki=0u;ki<4u;ki++){for(u32 a2=0u;a2<2048u;a2++){s->seen_a2[ki][a2]=0u;}
}u32 sp=0u,n_va3=0u;s->w11_stk_b[sp]=0u;s->w11_stk_br[sp]=0u;s->w11_stk_w[sp]=0u;sp++;while(sp>0u){sp--;u32 b=s->w11_stk_b[sp],br=s->w11_stk_br[sp],w=s->w11_stk_w[sp];if(b==32u){n_va3++;
u32 e7=cw11-w,a3=e7-e7b;u32 c6=c6b-maj32(a5,a4,a3);u32 kap=e10-a6-c6-s1e9-ch32(e9,e8,e7)-K39_OFF[10];if(((kap>>11u)&0x7ffu)!=0x3deu){return 0;}u32 hi10p=((kap-0x00400000u)>>22u)&0x3ffu;
if((hi10p&0x0e4u)!=0u||(((hi10p>>3u)^(hi10p>>4u))&1u)!=1u){return 0;}u32 klo=kap&0x7ffu;u32 ki=(klo==0x28cu)?0u:(klo==0x38cu)?1u:(klo==0x290u)?2u:(klo==0x390u)?3u:4u;if(ki==4u){return 0;}
p12_mark_a2lo(s,a3,c6,e7,F0_0_R,ki);continue;}for(u32 wb=0u;wb<2u;wb++){if(((wfm>>b)&1u)&&wb!=((wfv>>b)&1u)){continue;}int df=(int)((cw11>>b)&1u)-(int)wb-(int)br;u32 e7bit=(u32)(df&1);
if(((r2m>>b)&1u)&&e7bit!=((r2v>>b)&1u)){continue;}s->w11_stk_b[sp]=(u8)(b+1u);s->w11_stk_br[sp]=(u8)(df<0?1:0);s->w11_stk_w[sp]=w|(wb<<b);sp++;}}if(n_va3!=32768u){return 0;}u32 n0=0u,n1=0u;
for(u32 a2=0u;a2<2048u;a2++){if((a2&0x300u)==0u){if(s->seen_a2[0][a2]){if(!s->seen_a2[0][a2|0x100u]||!s->seen_a2[1][a2]){return 0;}if(n0<256u){s->g0_a2[n0++]=(u16)a2;}}if(s->seen_a2[2][a2]){
if(!s->seen_a2[2][a2|0x100u]||!s->seen_a2[3][a2]){return 0;}if(n1<256u){s->g1_a2[n1++]=(u16)a2;}}}}if(n0!=116u||n1!=136u){return 0;}u256_t a2b[11],mf1=u256_zero();
for(u32 b=0u;b<11u;b++){a2b[b]=u256_zero();}for(u32 ln=0u;ln<252u;ln++){u16 a2=(ln<116u)?s->g0_a2[ln]:s->g1_a2[ln-116u];if(ln>=116u){off_u256_setbit(&mf1,ln);}for(u32 b=0u;b<11u;b++){
if((a2>>b)&1u){off_u256_setbit(&a2b[b],ln);}}}K4_A2_0=a2b[0];K4_A2_1=a2b[1];K4_A2_2=a2b[2];K4_A2_3=a2b[3];K4_A2_4=a2b[4];K4_A2_5=a2b[5];K4_A2_6=a2b[6];K4_A2_7=a2b[7];
K4_A2_10=a2b[10];K4_MF1=mf1;return 1;}
/* @@ONLINE_P4_START@@ */
#define R10_(p,d) p##d##0,p##d##1,p##d##2,p##d##3,p##d##4,p##d##5,p##d##6,p##d##7,p##d##8,p##d##9
#define W_CV_WIN 49152u
#define CAP_S1_SLW 10208u
#define CAP_FLUSH 6208u
#define CAP_S15_U5 1596000u
#define CAP_S15_D19 102000u
#define CAP_CLAW 89600u
#define CAP_S2_MID 11840u
#define CAP_S2_FB 520u
#define CAP_S2_STR 465000u
#define CAP_S2_LIMB 842000u
#define CAP_S2Y 1056000u
#define CAP_F10_HIT 132500u
#define CAP_S3_L1 266000u
#define CAP_S3_NODE 638000u
#define CAP_S3_F8 5000u
#define CAP_G1 272u
#define CAP_G2 208u
#define CAP_G3 208u
#define CAP_G_R18 8u
static const u256_t VZ_C={.v={0ULL,0ULL,0ULL,0ULL}};
#define VZ VZ_C.v
static volatile u32 CNT_S1_SLW,CNT_FLUSH,CNT_S15_U5,CNT_S15_D19,CNT_CLAW;static volatile u32 CNT_S2_MID,CNT_S2_FB,CNT_S2_STR,CNT_S2_LIMB,CNT_S2Y;
static volatile u32 CNT_F10_HIT,CNT_S3_L1,CNT_S3_NODE,CNT_S3_F8,CNT_G1,CNT_G2,CNT_G3,CNT_G_R18;static volatile u8 BATCH_ACTIVE,BATCH_SLOT;
static u256_t R10_(BP_XV_,),R10_(BP_XV_,1),BP_XV_20,BP_XV_21,BP_XV_22,BP_XV_23,BP_XV_24;static volatile u256_t R10_(BP_A0_,),BP_A0_10;
static volatile u256_t BP_CV_0,BP_CV_1,BP_CV_2,BP_CV_3,BP_VAL;static volatile u256_t R10_(S15_Y,),R10_(S15_Y,1),S15_Y20,S15_Y21,S15_Y22,S15_Y23,S15_Y24;
static volatile u256_t R10_(S15_M,),R10_(S15_M,1),R10_(S15_M,2),S15_M30,S15_M31;static u256_t S15_ANY;
static volatile u256_v R10_(V,),R10_(V,1),R10_(V,2),R10_(V,3),R10_(V,4),R10_(V,5),R10_(V,6),R10_(V,7),R10_(V,8),R10_(V,9),R10_(V,10),R10_(V,11),R10_(V,12),R10_(V,13),R10_(V,14),
R10_(V,15),R10_(V,16),R10_(V,17),R10_(V,18),R10_(V,19),R10_(V,20),R10_(V,21),R10_(V,22),R10_(V,23),R10_(V,24),R10_(V,25),R10_(V,26),R10_(V,27),R10_(V,28),R10_(V,29),R10_(V,30),R10_(V,31),V320,V321;
typedef struct{u32 cv0,cv1,cv2,cv4,cv5,ce0,ch0,c9,cx0;u1 done;}cv_slot_t;typedef struct{u256_t b0_lo,b0_hi;u32 cv3,cv6,cv7;}cv_b0_t;static cv_slot_t R10_(CV_SLOT_,),CV_CUR;
static cv_b0_t R10_(CV_B0_,),CV_B0_CUR;static u256_t OUTBUF_0,OUTBUF_1,OUTBUF_2,OUTBUF_3,OUTBUF_4,OUTBUF_5,OUTBUF_6,OUTBUF_7;
static u256_t C39_CV_IN0,C39_CV_IN1,C39_CV_OUT,C39_VER_CVW,C39_VER_M07,C39_VER_M815,C39_VER_OUT;static u256_t TV_CVW,TV_M07,TV_MX8,TV_MY8,TV_DX,TV_DY,S2S_HMASK;
static volatile u32 R10_(C39_W,),C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15;static volatile u1 R10_(Y,),R10_(Y,1),Y20,Y21,Y22,Y23,Y24;
static volatile u1 R10_(SRY_B,),R10_(SRY_B,1),R10_(SRY_B,2),SRY_B30,SRY_B31;static volatile u1 R10_(SRY_Z,),R10_(SRY_Z,1),SRY_Z20,SRY_Z21;
static volatile u1 SRY_C11,SRY_C12,SRY_C13,SRY_C14,SRY_C15,SRY_C16,SRY_C17,SRY_C18,SRY_C19,SRY_C20,SRY_C21;
static volatile u1 SRY_R11,SRY_R12,SRY_R13,SRY_R14,SRY_R15,SRY_R16,SRY_R17,SRY_R18,SRY_R19,SRY_R20,SRY_R21;
static volatile u1 S1_LASTCV,S1_BI0,S1_BI1,S1_BI2,S2S_U14,S2S_F1,S2S_WAY1,S2S_L4B0,S2S_L4B1,S2S_L4B2,S2S_L4B3,HTC_DONE,TV_HIT;
static volatile u8 PK_Y0,PK_Y1,PK_Y2,PK_Y3,S1_BI,DL_I,DL_CVACTM1,DL_U5,DL_CVSL,DL_CVTAG,HTC_CVTAG,S2S_CVTAG,S3_CVTAG,S3_BEST_TR,TV_CVTAG;
static volatile u8 S3_I0,S3_I4,S3_I10,S3_I19,S3_I21,S3_I27,S3_I30;static volatile u16 PK_H0,PK_H1,DL_U5M_LO,DL_U5M_HI,HTC_A0IDX,S2S_HQ,S2S_L4,S2S_A2LO,SRY_ULO,SRY_ZF,SRY_ZLO,S1_PW,S1_PLN;
static volatile u16 S2S_QA0,S2S_QA1,S2S_QA2,S2S_QA3,S2S_QA4,S2S_QA5,S2S_QA6,S2S_QA7,S2S_QA10,S2S_QMF1;static volatile u32 S0_REM,S0_CW0,S0_C01,S0_CA1,S0_C45,S0_G16_W14,S0_G17_W15,DL_F0;
static volatile u32 S1_C9A,S1_NC01,S1_CX0CA1,S1_C45_ARG,S1_XV0,S1_XV1;static volatile u32 HTC_F0,HTC_A,HTC_A0S,HTC_E0S,HTC_S0A,HTC_MJA,HTC_S1E,HTC_CHE,HTC_XV,HTC_X32,HTC_DF32;
static volatile u32 HTC_W9,HTC_FIB,HTC_A1,HTC_E1,HTC_CW2,HTC_CN2,HTC_R0LO;static volatile u32 S2S_RG0,S2S_RG1,SRY_RLO,SRY_OUT,S2S_W10;static volatile u32 HTC_R0_G1,HTC_R2_G1;
static volatile u32 S3_Y,S3_CN2CW2,S3_CW2,S3_CN2,S3_FIB,S3_A0S,S3_A1,S3_A2,S3_KAP;static volatile u32 S3_BASE,S3_D0_3,S3_E0,S3_E4,S3_E10,S3_E19,S3_E21,S3_E27,S3_E7;
static volatile u32 S3_A3,S3_E6,S3_E4V,S3_E5V,S3_W8,S3_W11;static volatile u32 S3_B_E7,S3_B_A3,S3_B_E6,S3_B_E4,S3_B_E5,S3_B_W8,S3_B_W11;
static volatile u32 TV_A0,TV_A1,TV_A2,TV_A3,TV_CV0,TV_CV1,TV_CV2,TV_CV3,TV_CV4,TV_CV5,TV_CV6,TV_CV7;static volatile u32 TV_E0,TV_E1,TV_E2,TV_E3,TV_E4,TV_E5,TV_E6,TV_E7;
static volatile u32 TV_M0,TV_M1,TV_M2,TV_M3,TV_M4,TV_M5,TV_M6,TV_M7,TV_M8,TV_M9,TV_M10,TV_M11;static volatile u64 S1_BM0,S1_BM1,S2S_HM;
static volatile u64 DL_ANY,R10_(DL_Y,),R10_(DL_Y,1),DL_Y20,DL_Y21,DL_Y22,DL_Y23,DL_Y24;static volatile u64 R10_(DL_M,),R10_(DL_M,1),R10_(DL_M,2),DL_M30,DL_M31;
static volatile u64 R10_(DL_A,),DL_A10,DL_C0,DL_C1,DL_C2,DL_C3;static volatile int S0_RC,S1_RC,FL_RC,DL_RC,S2S_RC,HTC_RC,S3_RC;
#define PACK8_SEQ(DST,B0,B1,B2,B3,B4,B5,B6,B7) do{DST=(u8)(B0);DST=or8(DST,(u8)((u8)(B1)<<1u));DST=or8(DST,(u8)((u8)(B2)<<2u));DST=or8(DST,(u8)((u8)(B3)<<3u));DST=or8(DST,(u8)((u8)(B4)<<4u)); \
 DST=or8(DST,(u8)((u8)(B5)<<5u));DST=or8(DST,(u8)((u8)(B6)<<6u));DST=or8(DST,(u8)((u8)(B7)<<7u));}while(0)
ALWAYS_INLINE void load_cv_slot(u8 idx){u1 s0_=(u1)(idx==0u),s1_=(u1)(idx==1u),s2_=(u1)(idx==2u),s3_=(u1)(idx==3u);
u1 s4_=(u1)(idx==4u),s5_=(u1)(idx==5u),s6_=(u1)(idx==6u),s7_=(u1)(idx==7u),s8_=(u1)(idx==8u);
#define SEL10(F) select32(s0_,CV_SLOT_0.F,select32(s1_,CV_SLOT_1.F,select32(s2_,CV_SLOT_2.F,select32(s3_,CV_SLOT_3.F,select32(s4_,CV_SLOT_4.F,select32(s5_,CV_SLOT_5.F,select32(s6_,CV_SLOT_6.F,select32(s7_,CV_SLOT_7.F,select32(s8_,CV_SLOT_8.F,CV_SLOT_9.F)))))))))
CV_CUR.cv0=SEL10(cv0);CV_CUR.cv1=SEL10(cv1);CV_CUR.cv2=SEL10(cv2);CV_CUR.cv4=SEL10(cv4);CV_CUR.cv5=SEL10(cv5);CV_CUR.ce0=SEL10(ce0);
CV_CUR.ch0=SEL10(ch0);CV_CUR.c9=SEL10(c9);CV_CUR.cx0=SEL10(cx0);}
#undef SEL10
ALWAYS_INLINE void load_cv_b0(u8 idx){u1 s0_=(u1)(idx==0u),s1_=(u1)(idx==1u),s2_=(u1)(idx==2u),s3_=(u1)(idx==3u);
u1 s4_=(u1)(idx==4u),s5_=(u1)(idx==5u),s6_=(u1)(idx==6u),s7_=(u1)(idx==7u),s8_=(u1)(idx==8u);
#define SELB32(F) select32(s0_,CV_B0_0.F,select32(s1_,CV_B0_1.F,select32(s2_,CV_B0_2.F,select32(s3_,CV_B0_3.F,select32(s4_,CV_B0_4.F,select32(s5_,CV_B0_5.F,select32(s6_,CV_B0_6.F,select32(s7_,CV_B0_7.F,select32(s8_,CV_B0_8.F,CV_B0_9.F)))))))))
#define SELB64(F) select64(s0_,CV_B0_0.F,select64(s1_,CV_B0_1.F,select64(s2_,CV_B0_2.F,select64(s3_,CV_B0_3.F,select64(s4_,CV_B0_4.F,select64(s5_,CV_B0_5.F,select64(s6_,CV_B0_6.F,select64(s7_,CV_B0_7.F,select64(s8_,CV_B0_8.F,CV_B0_9.F)))))))))
CV_B0_CUR.cv3=SELB32(cv3);CV_B0_CUR.cv6=SELB32(cv6);CV_B0_CUR.cv7=SELB32(cv7);CV_B0_CUR.b0_lo.w0=SELB64(b0_lo.w0);CV_B0_CUR.b0_lo.w1=SELB64(b0_lo.w1);
CV_B0_CUR.b0_lo.w2=SELB64(b0_lo.w2);CV_B0_CUR.b0_lo.w3=SELB64(b0_lo.w3);CV_B0_CUR.b0_hi.w0=SELB64(b0_hi.w0);CV_B0_CUR.b0_hi.w1=SELB64(b0_hi.w1);
CV_B0_CUR.b0_hi.w2=SELB64(b0_hi.w2);CV_B0_CUR.b0_hi.w3=SELB64(b0_hi.w3);}
#undef SELB32
#undef SELB64
ALWAYS_INLINE u1 get_cv_done(u8 idx){u1 s0_=(u1)(idx==0u),s1_=(u1)(idx==1u),s2_=(u1)(idx==2u),s3_=(u1)(idx==3u);
u1 s4_=(u1)(idx==4u),s5_=(u1)(idx==5u),s6_=(u1)(idx==6u),s7_=(u1)(idx==7u),s8_=(u1)(idx==8u);
return select1(s0_,CV_SLOT_0.done,select1(s1_,CV_SLOT_1.done,select1(s2_,CV_SLOT_2.done,select1(s3_,CV_SLOT_3.done,
select1(s4_,CV_SLOT_4.done,select1(s5_,CV_SLOT_5.done,select1(s6_,CV_SLOT_6.done,select1(s7_,CV_SLOT_7.done,select1(s8_,CV_SLOT_8.done,CV_SLOT_9.done)))))))));}
#define SD_(i) CV_SLOT_##i.done=o1(CV_SLOT_##i.done,(u1)(idx==i##u))
ALWAYS_INLINE void set_cv_done(u8 idx){SD_(0);SD_(1);SD_(2);SD_(3);SD_(4);SD_(5);SD_(6);SD_(7);SD_(8);SD_(9);}
#define C39_STEP(K,W) do{u32 _t1=h+S1(e)+ch32(e,f,g)+(K)+(W);u32 _t2=S0(a)+maj32(a,b,c);h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;}while(0)
#define C39_ADV(a,b,c,d) ((C39_W##a)=s1(C39_W##d)+(C39_W##c)+s0(C39_W##b)+(C39_W##a))
ALWAYS_INLINE u256_t compress39_online_body(u256_t cvw,u256_t m07,u256_t m815){u32 a=(u32)cvw.w0,b=(u32)(cvw.w0>>32u),c=(u32)cvw.w1,d=(u32)(cvw.w1>>32u);
u32 e=(u32)cvw.w2,f=(u32)(cvw.w2>>32u),g=(u32)cvw.w3,h=(u32)(cvw.w3>>32u);C39_W0=(u32)m07.w0;C39_W1=(u32)(m07.w0>>32u);C39_W2=(u32)m07.w1;C39_W3=(u32)(m07.w1>>32u);
C39_W4=(u32)m07.w2;C39_W5=(u32)(m07.w2>>32u);C39_W6=(u32)m07.w3;C39_W7=(u32)(m07.w3>>32u);C39_W8=(u32)m815.w0;C39_W9=(u32)(m815.w0>>32u);C39_W10=(u32)m815.w1;C39_W11=(u32)(m815.w1>>32u);
C39_W12=(u32)m815.w2;C39_W13=(u32)(m815.w2>>32u);C39_W14=(u32)m815.w3;C39_W15=(u32)(m815.w3>>32u);
C39_STEP(0x428a2f98u,C39_W0);C39_STEP(0x71374491u,C39_W1);C39_STEP(0xb5c0fbcfu,C39_W2);C39_STEP(0xe9b5dba5u,C39_W3);
C39_STEP(0x3956c25bu,C39_W4);C39_STEP(0x59f111f1u,C39_W5);C39_STEP(0x923f82a4u,C39_W6);C39_STEP(0xab1c5ed5u,C39_W7);
C39_STEP(0xd807aa98u,C39_W8);C39_STEP(0x12835b01u,C39_W9);C39_STEP(0x243185beu,C39_W10);C39_STEP(0x550c7dc3u,C39_W11);
C39_STEP(0x72be5d74u,C39_W12);C39_STEP(0x80deb1feu,C39_W13);C39_STEP(0x9bdc06a7u,C39_W14);C39_STEP(0xc19bf174u,C39_W15);C39_STEP(0xe49b69c1u,C39_ADV(0,1,9,14));
C39_STEP(0xefbe4786u,C39_ADV(1,2,10,15));C39_STEP(0x0fc19dc6u,C39_ADV(2,3,11,0));C39_STEP(0x240ca1ccu,C39_ADV(3,4,12,1));C39_STEP(0x2de92c6fu,C39_ADV(4,5,13,2));
C39_STEP(0x4a7484aau,C39_ADV(5,6,14,3));C39_STEP(0x5cb0a9dcu,C39_ADV(6,7,15,4));C39_STEP(0x76f988dau,C39_ADV(7,8,0,5));C39_STEP(0x983e5152u,C39_ADV(8,9,1,6));
C39_STEP(0xa831c66du,C39_ADV(9,10,2,7));C39_STEP(0xb00327c8u,C39_ADV(10,11,3,8));C39_STEP(0xbf597fc7u,C39_ADV(11,12,4,9));C39_STEP(0xc6e00bf3u,C39_ADV(12,13,5,10));
C39_STEP(0xd5a79147u,C39_ADV(13,14,6,11));C39_STEP(0x06ca6351u,C39_ADV(14,15,7,12));C39_STEP(0x14292967u,C39_ADV(15,0,8,13));C39_STEP(0x27b70a85u,C39_ADV(0,1,9,14));
C39_STEP(0x2e1b2138u,C39_ADV(1,2,10,15));C39_STEP(0x4d2c6dfcu,C39_ADV(2,3,11,0));C39_STEP(0x53380d13u,C39_ADV(3,4,12,1));C39_STEP(0x650a7354u,C39_ADV(4,5,13,2));
C39_STEP(0x766a0abbu,C39_ADV(5,6,14,3));C39_STEP(0x81c2c92eu,C39_ADV(6,7,15,4));return u256_mk4( pk2((u32)cvw.w0+a,(u32)(cvw.w0>>32u)+b),pk2((u32)cvw.w1+c,(u32)(cvw.w1>>32u)+d),
pk2((u32)cvw.w2+e,(u32)(cvw.w2>>32u)+f),pk2((u32)cvw.w3+g,(u32)(cvw.w3>>32u)+h) );}
#undef C39_STEP
#undef C39_ADV
ALWAYS_INLINE void compress39_cv_reg(void){C39_CV_OUT=compress39_online_body(IV_256,C39_CV_IN0,C39_CV_IN1);}
NOINLINE void compress39_ver_reg(void){C39_VER_OUT=compress39_online_body(C39_VER_CVW,C39_VER_M07,C39_VER_M815);}
/* Stage-1 11A_d18 exact u128 8-blk filter (b_band=6, F0&0x3f=0x36, A[31] invisible) */
#define N2_ vn128
#define X2_ vx128
#define XN2_ vxn128
#define A2_ va128
#define D2_ vd128
#define NL_(i) NLANE128_##i.v
#define S1_LO(i,c) S1_AF=add8(S1_C9LO7,c);S1_A0L##i=and8(S1_AF,0x7fu);S1_C7=(u1)(S1_AF>>7);S1_EF=add8(S1_A0L##i,S1_CE0LO7);S1_E0L##i=and8(S1_EF,0x7fu);S1_E7=(u1)(S1_EF>>7);S1_TC##i=S1_C7; \
 S1_TE##i=x1(S1_C7,S1_E7)
#define S1_TS(i) S1_TSC##i=and8(sub8(add8(S1_K54,S1_A0L##i),add8(xor8(S1_A6,and8(S1_A0L##i,S1_X6)),xor8(S1_V6,and8(S1_E0L##i,S1_46)))),0x3fu)
#define T3_(op,d,a,b) W_T0_##d=op(W_T0_##a,W_T0_##b);W_T1_##d=op(W_T1_##a,W_T1_##b);W_T2_##d=op(W_T2_##a,W_T2_##b)
#define T3N_(d) W_T0_##d=N2_(W_T0_##d);W_T1_##d=N2_(W_T1_##d);W_T2_##d=N2_(W_T2_##d)
#define T3R_(op,d,a) W_T0_##d=op(W_T0_##a,R4);W_T1_##d=op(W_T1_##a,R5);W_T2_##d=op(W_T2_##a,R6)
#define S1_A14(b,n) if((u1)((S1P_C9>>b)&1u)){W_A##b##_0=XN2_(NL_(n),C_A);C_A=D2_(NL_(n),C_A);W_A##b##_1=XN2_(NL_(n),C_B);C_B=D2_(NL_(n),C_B);}else{W_A##b##_0=X2_(NL_(n),C_A); \
 C_A=A2_(NL_(n),C_A);W_A##b##_1=X2_(NL_(n),C_B);C_B=A2_(NL_(n),C_B);}
#define S1_P2(b,s) if((S1P_C9>>b)&1u){W_P##s##_0=XN2_(W_P##s##_0,C8_0);W_P##s##_1=XN2_(W_P##s##_1,C8_1);}else{W_P##s##_0=X2_(W_P##s##_0,C8_0);C8_0=V128Z;W_P##s##_1=X2_(W_P##s##_1,C8_1); \
 C8_1=V128Z;}
#define S1_H6(i) if((S1P_HI6>>i)&1u){T3_(XN2_,Q##i,Q##i,C12);}else{W_T0_Q##i=X2_(W_T0_Q##i,W_T0_C12);W_T0_C12=V128Z;W_T1_Q##i=X2_(W_T1_Q##i,W_T1_C12);W_T1_C12=V128Z; \
 W_T2_Q##i=X2_(W_T2_Q##i,W_T2_C12);W_T2_C12=V128Z;}
#define S1_CE(b,d0,d1,d2) if((u1)((S1P_CE0>>b)&1u)){d0=XN2_(R1,W_T0_CE);W_T0_CE=D2_(R1,W_T0_CE);d1=XN2_(R2,W_T1_CE);W_T1_CE=D2_(R2,W_T1_CE);d2=XN2_(R3,W_T2_CE);W_T2_CE=D2_(R3,W_T2_CE); \
 }else{d0=X2_(R1,W_T0_CE);W_T0_CE=A2_(R1,W_T0_CE);d1=X2_(R2,W_T1_CE);W_T1_CE=A2_(R2,W_T1_CE);d2=X2_(R3,W_T2_CE);W_T2_CE=A2_(R3,W_T2_CE);}
#define S1_E1(b,p) if((u1)((S1P_CE0>>b)&1u)){R4=XN2_(W_T0_##p,W_T0_CE);W_T0_CE=D2_(W_T0_##p,W_T0_CE);R5=XN2_(W_T1_##p,W_T1_CE);W_T1_CE=D2_(W_T1_##p,W_T1_CE);R6=XN2_(W_T2_##p,W_T2_CE); \
 W_T2_CE=D2_(W_T2_##p,W_T2_CE);}else{R4=X2_(W_T0_##p,W_T0_CE);W_T0_CE=A2_(W_T0_##p,W_T0_CE);R5=X2_(W_T1_##p,W_T1_CE);W_T1_CE=A2_(W_T1_##p,W_T1_CE);R6=X2_(W_T2_##p,W_T2_CE); \
 W_T2_CE=A2_(W_T2_##p,W_T2_CE);}
#define S1_S4(r,op,q4,q0,c12) r=op(W_T0_CA,W_T0_CE);R5=X2_(W_T0_CA,W_T0_CE);W_T0_Q4=q4;W_T0_Q0=q0;W_T0_C12=c12;r=op(W_T1_CA,W_T1_CE);R5=X2_(W_T1_CA,W_T1_CE);W_T1_Q4=q4;W_T1_Q0=q0;W_T1_C12=c12; \
 r=op(W_T2_CA,W_T2_CE);R5=X2_(W_T2_CA,W_T2_CE);W_T2_Q4=q4;W_T2_Q0=q0;W_T2_C12=c12
#define S1_Q3(xop,aop) R6=X2_(W_T0_P3,W_T0_Q3);W_T0_EQ3_0=xop(R6,R0);W_T0_EQ3_1=xop(R6,R3);R0=aop(W_T0_P3,W_T0_Q3);R3=aop(N2_(W_T0_P3),W_T0_Q3);R6=X2_(W_T1_P3,W_T1_Q3);W_T1_EQ3_0=xop(R6,R1); \
 W_T1_EQ3_1=xop(R6,R4);R1=aop(W_T1_P3,W_T1_Q3);R4=aop(N2_(W_T1_P3),W_T1_Q3);R6=X2_(W_T2_P3,W_T2_Q3);W_T2_EQ3_0=xop(R6,R2);W_T2_EQ3_1=xop(R6,R5);R2=aop(W_T2_P3,W_T2_Q3); \
 R5=aop(N2_(W_T2_P3),W_T2_Q3)
#ifndef S1_F0_LO6
#define S1_F0_LO6 0x36u
#endif
static const u128_t V128Z_C={.v={0ULL,0ULL}};static const u128_t V128O_C={.v={~0ULL,~0ULL}};
#define V128Z V128Z_C.v
#define V128O V128O_C.v
static const u128_t NLANE128_0={.v={0x5555555555555555ULL,0x5555555555555555ULL}};static const u128_t NLANE128_1={.v={0x3333333333333333ULL,0x3333333333333333ULL}};
static const u128_t NLANE128_2={.v={0x0f0f0f0f0f0f0f0fULL,0x0f0f0f0f0f0f0f0fULL}};static const u128_t NLANE128_3={.v={0x00ff00ff00ff00ffULL,0x00ff00ff00ff00ffULL}};
static const u128_t NLANE128_4={.v={0x0000ffff0000ffffULL,0x0000ffff0000ffffULL}};static const u128_t NLANE128_5={.v={0x00000000ffffffffULL,0x00000000ffffffffULL}};
static const u128_t NLANE128_6={.v={0xffffffffffffffffULL,0x0000000000000000ULL}};static u128_t S1_OUT_0,S1_OUT_1,S1_OUT_2,S1_OUT_3,S1_OUT_4,S1_OUT_5,S1_OUT_6,S1_OUT_7;
static volatile u32 S1P_CV5,S1P_C0X1,S1P_C0A1,S1P_C4X5,S1P_CE0,S1P_C9,S1P_CX0;static volatile u16 S1P_SH;static volatile u8 S1P_A10B,S1P_S10S,S1P_LO7,S1P_HI6;
static volatile u1 S1P_P10,S1P_A10E,S1P_P18,S1P_PG,S1P_SLW;static volatile u8 S1_C9LO7,S1_CE0LO7,S1_AF,S1_EF;
static volatile u8 S1_A0L0,S1_A0L1,S1_A0L2,S1_A0L3,S1_A0L4,S1_A0L5,S1_A0L6,S1_A0L7;static volatile u8 S1_E0L0,S1_E0L1,S1_E0L2,S1_E0L3,S1_E0L4,S1_E0L5,S1_E0L6,S1_E0L7;
static volatile u8 S1_X6,S1_A6,S1_46,S1_V6,S1_K54,S1_SL2;static volatile u8 S1_TSC0,S1_TSC1,S1_TSC2,S1_TSC3;
static volatile u1 S1_C9B7,S1_CE0B7,S1_C7,S1_E7,S1_HI,S1_P0SC,S1_T0,S1_T1,S1_T2,S1_T3,S1_C1SC;static volatile u1 S1_TC0,S1_TE0,S1_TC1,S1_TE1,S1_TC2,S1_TE2,S1_TC3,S1_TE3;
static volatile u1 S1_TC4,S1_TE4,S1_TC5,S1_TE5,S1_TC6,S1_TE6,S1_TC7,S1_TE7;static volatile u128_v W_A7_0,W_A7_1,W_A8_0,W_A8_1,W_A9_0,W_A9_1,W_CA10_0,W_CA10_1,
W_A14_0,W_A15_0,W_A16_0,W_A17_0,W_A18_0,W_CA18_0,W_A14_1,W_A15_1,W_A16_1,W_A17_1,W_A18_1,W_CA18_1,W_P0_0,W_P1_0,W_P2_0,W_P3_0,W_P4_0,W_P5_0,W_P0_1,W_P1_1,W_P2_1,W_P3_1,W_P4_1,W_P5_1,
W_T0_P0,W_T0_P1,W_T0_P2,W_T0_P3,W_T0_P4,W_T0_P5,W_T1_P0,W_T1_P1,W_T1_P2,W_T1_P3,W_T1_P4,W_T1_P5,W_T2_P0,W_T2_P1,W_T2_P2,W_T2_P3,W_T2_P4,W_T2_P5,
W_T0_Q0,W_T0_Q1,W_T0_Q2,W_T0_Q3,W_T0_Q4,W_T0_Q5,W_T0_CE,W_T0_CA,W_T0_C12,W_T1_Q0,W_T1_Q1,W_T1_Q2,W_T1_Q3,W_T1_Q4,W_T1_Q5,W_T1_CE,W_T1_CA,W_T1_C12,
W_T2_Q0,W_T2_Q1,W_T2_Q2,W_T2_Q3,W_T2_Q4,W_T2_Q5,W_T2_CE,W_T2_CA,W_T2_C12,W_T0_Q01_0,W_T0_Q01_1,W_T0_EQ2,W_T0_EQ3_0,W_T0_EQ3_1,W_T0_EQ4_0,W_T0_EQ4_1,W_T0_X5,
W_T1_Q01_0,W_T1_Q01_1,W_T1_EQ2,W_T1_EQ3_0,W_T1_EQ3_1,W_T1_EQ4_0,W_T1_EQ4_1,W_T1_X5,W_T2_Q01_0,W_T2_Q01_1,W_T2_EQ2,W_T2_EQ3_0,W_T2_EQ3_1,W_T2_EQ4_0,W_T2_EQ4_1,W_T2_X5;
ALWAYS_INLINE void s1_v20_u128_prep(void){S1P_P10=(u1)(((S1P_C9>>10)&(S1P_C9>>11)&(S1P_C9>>12))&1u);S1P_A10B=xor8((u8)((S1P_C9>>10)&0xfu),8u);S1P_A10E=(u1)(S1P_A10B==15u);
S1P_S10S=add8(S1P_A10B,(u8)((S1P_CE0>>10)&0xfu));S1P_P18=(u1)(((S1P_C9>>18)&(S1P_C9>>19)&(S1P_C9>>20)&(S1P_C9>>21))&1u);
S1P_SH=add16((u16)((S1P_C9>>18)&0x1fffu),(u16)((S1P_CE0>>18)&0x1fffu));S1P_LO7=(u8)(S1P_SH&0x7fu);S1P_HI6=(u8)((S1P_SH>>7)&0x3fu);S1P_PG=(u1)(S1P_LO7>=126u);
S1P_SLW=o1(o1(S1P_P10,S1P_P18),S1P_PG);}ALWAYS_INLINE u128_v s1_epil_u128_1blk( u8 a0_lo,u8 e0_lo,u8 T_sc,u128_v p4,u128_v q4,u128_v x5,u128_v q01_0,u128_v q01_1,
u128_v eq2_0,u128_v eq3_0,u128_v eq3_1,u128_v eq4_0,u128_v eq4_1 ){u128_v q,e3,e4,c5,eq5;if((e0_lo>>6)&1u){q=q01_1;}else{q=q01_0;}if((a0_lo>>4)&1u){q=A2_(q,N2_(eq2_0));e3=eq3_1;}
else{q=A2_(q,eq2_0);e3=eq3_0;}if((a0_lo>>5)&1u){q=A2_(q,N2_(e3));e4=eq4_1;}else{q=A2_(q,e3);e4=eq4_0;}if((a0_lo>>6)&1u){if((T_sc>>4)&1u){q=A2_(q,N2_(e4));c5=A2_(N2_(p4),q4);}
else{q=A2_(q,e4);c5=D2_(N2_(p4),q4);}}else{if((T_sc>>4)&1u){q=A2_(q,e4);c5=A2_(p4,q4);}else{q=A2_(q,N2_(e4));c5=D2_(p4,q4);}}if((T_sc>>5)&1u){eq5=X2_(x5,c5);}else{eq5=XN2_(x5,c5);}
return A2_(q,eq5);}
NOINLINE void s1_v20_u128_8blk(void){u128_v R0,R1,R2,R3,R4,R5,R6,R7;u128_v C8_0,C8_1,C9_0,C9_1,C_A,C_B;S1_C9LO7=(u8)(S1P_C9&0x7fu);S1_CE0LO7=(u8)(S1P_CE0&0x7fu);S1_C9B7=(u1)((S1P_C9>>7)&1u);
S1_CE0B7=(u1)((S1P_CE0>>7)&1u);R0=S1_CE0B7?V128O:V128Z;if(S1_C9B7){W_A7_0=N2_(NL_(0));W_A7_1=NL_(0);if((u1)((S1P_C9>>8)&1u)){W_A8_0=XN2_(NL_(1),NL_(0));C9_0=D2_(NL_(1),NL_(0));
W_A8_1=NL_(1);C9_1=V128O;}else{W_A8_0=X2_(NL_(1),NL_(0));C9_0=A2_(NL_(1),NL_(0));W_A8_1=N2_(NL_(1));C9_1=NL_(1);}}else{W_A7_0=NL_(0);W_A7_1=N2_(NL_(0));if((u1)((S1P_C9>>8)&1u)){
W_A8_0=N2_(NL_(1));C9_0=NL_(1);W_A8_1=XN2_(NL_(1),NL_(0));C9_1=D2_(NL_(1),NL_(0));}else{W_A8_0=NL_(1);C9_0=V128Z;W_A8_1=X2_(NL_(1),NL_(0));C9_1=A2_(NL_(1),NL_(0));}}if((u1)((S1P_C9>>9)&1u)){
W_A9_0=XN2_(NL_(2),C9_0);W_CA10_0=D2_(NL_(2),C9_0);W_A9_1=XN2_(NL_(2),C9_1);W_CA10_1=D2_(NL_(2),C9_1);}else{W_A9_0=X2_(NL_(2),C9_0);W_CA10_0=A2_(NL_(2),C9_0);
W_A9_1=X2_(NL_(2),C9_1);W_CA10_1=A2_(NL_(2),C9_1);}S1_HI=(u1)(add8(S1_C9LO7,S1_CE0LO7)>>7);S1_LO(0,0x71u);S1_LO(1,0x61u);S1_LO(2,0x51u);S1_LO(3,0x41u);S1_LO(4,0x31u);S1_LO(5,0x21u);
S1_LO(6,0x11u);S1_LO(7,0x01u);if(S1_HI){R1=W_A7_1;R2=W_A8_1;R3=W_A9_1;W_T0_CA=W_CA10_1;}else{R1=W_A7_0;R2=W_A8_0;R3=W_A9_0;W_T0_CA=W_CA10_0;}
if(x1(S1_CE0B7,S1_HI)){W_T0_Q1=N2_(R1);W_T0_CE=R1;}else{W_T0_Q1=R1;W_T0_CE=R0;}W_T1_CA=W_CA10_0;if(not1(S1_CE0B7)){W_T1_Q1=N2_(W_A7_0);W_T1_CE=W_A7_0;}else{W_T1_Q1=W_A7_0;W_T1_CE=V128O;}
W_T2_CA=W_CA10_1;if(S1_CE0B7){W_T2_Q1=N2_(W_A7_1);W_T2_CE=W_A7_1;}else{W_T2_Q1=W_A7_1;W_T2_CE=V128Z;}if((u1)((S1P_CE0>>8)&1u)){W_T0_Q2=XN2_(R2,W_T0_CE);W_T0_CE=D2_(R2,W_T0_CE);
W_T1_Q2=XN2_(W_A8_0,W_T1_CE);W_T1_CE=D2_(W_A8_0,W_T1_CE);W_T2_Q2=XN2_(W_A8_1,W_T2_CE);W_T2_CE=D2_(W_A8_1,W_T2_CE);}else{W_T0_Q2=X2_(R2,W_T0_CE);W_T0_CE=A2_(R2,W_T0_CE);
W_T1_Q2=X2_(W_A8_0,W_T1_CE);W_T1_CE=A2_(W_A8_0,W_T1_CE);W_T2_Q2=X2_(W_A8_1,W_T2_CE);W_T2_CE=A2_(W_A8_1,W_T2_CE);}if((u1)((S1P_CE0>>9)&1u)){W_T0_Q3=XN2_(R3,W_T0_CE);W_T0_CE=D2_(R3,W_T0_CE);
W_T1_Q3=XN2_(W_A9_0,W_T1_CE);W_T1_CE=D2_(W_A9_0,W_T1_CE);W_T2_Q3=XN2_(W_A9_1,W_T2_CE);W_T2_CE=D2_(W_A9_1,W_T2_CE);}else{W_T0_Q3=X2_(R3,W_T0_CE);W_T0_CE=A2_(R3,W_T0_CE);
W_T1_Q3=X2_(W_A9_0,W_T1_CE);W_T1_CE=A2_(W_A9_0,W_T1_CE);W_T2_Q3=X2_(W_A9_1,W_T2_CE);W_T2_CE=A2_(W_A9_1,W_T2_CE);}if(!S1P_SLW||!S1P_A10E){S1_SL2=and8(S1P_S10S,3u);if(S1_SL2&2u){if(S1_SL2&1u){
S1_S4(R4,D2_,N2_(R5),N2_(R4),R4);}else{S1_S4(R6,A2_,R5,N2_(R6),R6);}}else{if(S1_SL2&1u){S1_S4(R4,D2_,N2_(R5),R4,V128Z);}else{S1_S4(R6,A2_,R5,R6,V128Z);}}
W_T0_Q5=W_T0_Q0;W_T1_Q5=W_T1_Q0;W_T2_Q5=W_T2_Q0;if((S1P_S10S>>2)&1u){T3_(XN2_,Q1,Q1,C12);}else{W_T0_Q1=X2_(W_T0_Q1,W_T0_C12);W_T0_C12=V128Z;W_T1_Q1=X2_(W_T1_Q1,W_T1_C12);W_T1_C12=V128Z;
W_T2_Q1=X2_(W_T2_Q1,W_T2_C12);W_T2_C12=V128Z;}if((S1P_S10S>>3)&1u){T3_(XN2_,Q2,Q2,C12);}else{W_T0_Q2=X2_(W_T0_Q2,W_T0_C12);W_T0_C12=V128Z;W_T1_Q2=X2_(W_T1_Q2,W_T1_C12);W_T1_C12=V128Z;
W_T2_Q2=X2_(W_T2_Q2,W_T2_C12);W_T2_C12=V128Z;}if((S1P_S10S>>4)&1u){W_T0_CE=V128O;W_T1_CE=V128O;W_T2_CE=V128O;}else{W_T0_CE=W_T0_C12;W_T1_CE=W_T1_C12;W_T2_CE=W_T2_C12;}}else{
R1=N2_(W_T0_CA);R2=N2_(W_T1_CA);R3=N2_(W_T2_CA);S1_CE(10,W_T0_Q4,W_T1_Q4,W_T2_Q4);S1_CE(11,W_T0_Q0,W_T1_Q0,W_T2_Q0);W_T0_Q5=W_T0_Q0;W_T1_Q5=W_T1_Q0;W_T2_Q5=W_T2_Q0;S1_CE(12,R4,R5,R6);
T3R_(X2_,Q1,Q1);S1_CE(13,R4,R5,R6);T3R_(X2_,Q2,Q2);}if(!S1P_SLW||!S1P_A10E){if((S1P_C9>>13)&1u){if((u1)((S1P_C9>>14)&1u)){R4=NL_(3);R5=V128O;}else{R4=N2_(NL_(3));R5=NL_(3);}}else{
if((u1)((S1P_C9>>14)&1u)){R4=N2_(NL_(3));R5=NL_(3);}else{R4=NL_(3);R5=V128Z;}}W_A14_0=R4;W_A14_1=R4;if((u1)((S1P_C9>>15)&1u)){R4=XN2_(NL_(4),R5);R5=D2_(NL_(4),R5);}
else{R4=X2_(NL_(4),R5);R5=A2_(NL_(4),R5);}W_A15_0=R4;W_A15_1=R4;if((u1)((S1P_C9>>16)&1u)){R4=XN2_(NL_(5),R5);R5=D2_(NL_(5),R5);}else{R4=X2_(NL_(5),R5);R5=A2_(NL_(5),R5);}
W_A16_0=R4;W_A16_1=R4;if((u1)((S1P_C9>>17)&1u)){R4=XN2_(NL_(6),R5);R5=D2_(NL_(6),R5);}else{R4=X2_(NL_(6),R5);R5=A2_(NL_(6),R5);}W_A17_0=R4;W_A17_1=R4;W_CA18_0=R5;W_CA18_1=R5;
R6=((S1P_C9>>18)&1u)?N2_(R5):R5;W_A18_0=R6;W_A18_1=R6;}else{C_A=W_CA10_0;C_B=W_CA10_1;S1_A14(14,3);S1_A14(15,4);S1_A14(16,5);S1_A14(17,6);W_CA18_0=C_A;W_CA18_1=C_B;
if((S1P_C9>>18)&1u){W_A18_0=N2_(C_A);W_A18_1=N2_(C_B);}else{W_A18_0=C_A;W_A18_1=C_B;}}if(S1_HI){W_T0_P1=W_A14_1;W_T0_P2=W_A15_1;W_T0_P3=W_A16_1;W_T0_P4=W_A17_1;W_T0_CA=W_CA18_1;}else{
W_T0_P1=W_A14_0;W_T0_P2=W_A15_0;W_T0_P3=W_A16_0;W_T0_P4=W_A17_0;W_T0_CA=W_CA18_0;}W_T1_P1=W_A14_0;W_T1_P2=W_A15_0;W_T1_P3=W_A16_0;W_T1_P4=W_A17_0;W_T1_CA=W_CA18_0;
W_T2_P1=W_A14_1;W_T2_P2=W_A15_1;W_T2_P3=W_A16_1;W_T2_P4=W_A17_1;W_T2_CA=W_CA18_1;S1_E1(14,P1);T3R_(X2_,Q3,Q3);S1_E1(15,P2);T3R_(X2_,Q4,Q4);if((u1)((S1P_CE0>>16)&1u)){
R4=XN2_(W_T0_P3,W_T0_CE);R5=XN2_(W_T1_P3,W_T1_CE);R6=XN2_(W_T2_P3,W_T2_CE);}else{R4=X2_(W_T0_P3,W_T0_CE);R5=X2_(W_T1_P3,W_T1_CE);R6=X2_(W_T2_P3,W_T2_CE);}T3R_(X2_,Q5,Q5);if(S1P_SLW&&S1P_PG){
if((u1)((S1P_CE0>>16)&1u)){T3_(D2_,CE,P3,CE);}else{T3_(A2_,CE,P3,CE);}if((u1)((S1P_CE0>>17)&1u)){T3_(D2_,CE,P4,CE);}else{T3_(A2_,CE,P4,CE);}}if(!S1P_SLW||!S1P_A10E){
W_P5_0=X2_(W_A7_0,W_A18_0);W_P5_1=N2_(W_P5_0);}else{W_P5_0=X2_(W_A7_0,W_A18_0);W_P5_1=X2_(W_A7_1,W_A18_1);}W_P1_0=W_A14_0;W_P2_0=W_A15_0;W_P3_0=W_A16_0;W_P4_0=W_A17_0;
W_P1_1=W_A14_1;W_P2_1=W_A15_1;W_P3_1=W_A16_1;W_P4_1=W_A17_1;if(S1P_SLW&&S1P_P18){C8_0=W_CA18_0;C8_1=W_CA18_1;if((S1P_C9>>22)&1u){R2=N2_(C8_0);R3=N2_(C8_1);}
else{R2=C8_0;C8_0=V128Z;R3=C8_1;C8_1=V128Z;}S1_P2(23,1);S1_P2(24,2);S1_P2(25,3);S1_P2(26,4);if((S1P_C9>>27)&1u){W_P5_0=XN2_(W_P5_0,C8_0);W_P5_1=XN2_(W_P5_1,C8_1);}
else{W_P5_0=X2_(W_P5_0,C8_0);W_P5_1=X2_(W_P5_1,C8_1);}if(S1P_P10){if((S1P_C9>>13)&1u){W_P0_0=X2_(W_CA10_0,R2);W_P0_1=X2_(W_CA10_1,R3);}
else{W_P0_0=XN2_(W_CA10_0,R2);W_P0_1=XN2_(W_CA10_1,R3);}}else{if((S1P_C9>>13)&1u){W_P0_0=R2;W_P0_1=R3;}else{W_P0_0=N2_(R2);W_P0_1=N2_(R3);}}
if((S1_A0L0>>2)&1u){W_P0_0=N2_(W_P0_0);W_P0_1=N2_(W_P0_1);}}else{if((S1P_C9>>23)&1u){W_P1_0=N2_(W_P1_0);W_P1_1=N2_(W_P1_1);}if((S1P_C9>>24)&1u){W_P2_0=N2_(W_P2_0);W_P2_1=N2_(W_P2_1);}
if((S1P_C9>>25)&1u){W_P3_0=N2_(W_P3_0);W_P3_1=N2_(W_P3_1);}if((S1P_C9>>26)&1u){W_P4_0=N2_(W_P4_0);W_P4_1=N2_(W_P4_1);}if((S1P_C9>>27)&1u){W_P5_0=N2_(W_P5_0);W_P5_1=N2_(W_P5_1);}
if(S1P_SLW&&S1P_P10){S1_P0SC=(u1)(((S1_A0L0>>2)^(S1P_C9>>13)^(S1P_C9>>22))&1u);if(S1_P0SC){W_P0_0=W_CA10_0;W_P0_1=W_CA10_1;}else{W_P0_0=N2_(W_CA10_0);W_P0_1=N2_(W_CA10_1);}}else{
S1_P0SC=(u1)(((S1_A0L0>>2)^(S1P_C9>>13)^1u^(S1P_C9>>22))&1u);}}if((S1_A0L0>>3)&1u){W_P1_0=N2_(W_P1_0);W_P1_1=N2_(W_P1_1);}if(S1P_SLW&&S1P_PG){if((u1)(S1P_LO7&1u)){T3_(D2_,C12,CA,CE);}else{
T3_(A2_,C12,CA,CE);}S1_H6(0);S1_H6(1);S1_H6(2);S1_H6(3);S1_H6(4);if((S1P_HI6>>5)&1u){T3_(XN2_,Q5,Q5,C12);}else{T3_(X2_,Q5,Q5,C12);}}else{if((S1P_HI6>>0)&1u){T3N_(Q0);}
if((S1P_HI6>>1)&1u){T3N_(Q1);}if((S1P_HI6>>2)&1u){T3N_(Q2);}if((S1P_HI6>>3)&1u){T3N_(Q3);}if((S1P_HI6>>4)&1u){T3N_(Q4);}if((S1P_HI6>>5)&1u){T3N_(Q5);}}if(S1_HI){
W_T0_P0=W_P0_1;W_T0_P1=W_P1_1;W_T0_P2=W_P2_1;W_T0_P3=W_P3_1;W_T0_P4=W_P4_1;W_T0_P5=W_P5_1;}else{W_T0_P0=W_P0_0;W_T0_P1=W_P1_0;W_T0_P2=W_P2_0;W_T0_P3=W_P3_0;W_T0_P4=W_P4_0;W_T0_P5=W_P5_0;}
W_T1_P0=W_P0_0;W_T1_P1=W_P1_0;W_T1_P2=W_P2_0;W_T1_P3=W_P3_0;W_T1_P4=W_P4_0;W_T1_P5=W_P5_0;W_T2_P0=W_P0_1;W_T2_P1=W_P1_1;W_T2_P2=W_P2_1;W_T2_P3=W_P3_1;W_T2_P4=W_P4_1;W_T2_P5=W_P5_1;
S1_X6=(u8)(S1P_C0X1&0x3fu);S1_A6=(u8)(S1P_C0A1&0x3fu);S1_46=(u8)(S1P_C4X5&0x3fu);S1_V6=(u8)(S1P_CV5&0x3fu);S1_K54=sub8((u8)S1_F0_LO6,(u8)(S1P_CX0&0x3fu));S1_TS(0);S1_TS(1);S1_TS(2);S1_TS(3);
S1_T0=(u1)(S1_TSC0&1u);S1_T1=(u1)((S1_TSC0>>1)&1u);S1_T2=(u1)((S1_TSC0>>2)&1u);S1_T3=(u1)((S1_TSC0>>3)&1u);if(!S1P_SLW||(!S1P_P10&&!S1P_P18)){
if(x1(S1_P0SC,S1_T0)){R0=W_T0_Q0;R1=W_T1_Q0;R2=W_T2_Q0;}else{R0=N2_(W_T0_Q0);R1=N2_(W_T1_Q0);R2=N2_(W_T2_Q0);}S1_C1SC=(u1)(not1(S1_T0)&S1_P0SC);if(x1(S1_T1,S1_C1SC)){
R3=X2_(W_T0_P1,W_T0_Q1);R4=X2_(W_T1_P1,W_T1_Q1);R5=X2_(W_T2_P1,W_T2_Q1);}else{R3=XN2_(W_T0_P1,W_T0_Q1);R4=XN2_(W_T1_P1,W_T1_Q1);R5=XN2_(W_T2_P1,W_T2_Q1);}}else{
R3=X2_(W_T0_P1,W_T0_Q1);R4=X2_(W_T1_P1,W_T1_Q1);R5=X2_(W_T2_P1,W_T2_Q1);if(S1_T0){R0=X2_(W_T0_P0,W_T0_Q0);R1=X2_(W_T1_P0,W_T1_Q0);R2=X2_(W_T2_P0,W_T2_Q0);
if(!S1_T1){R3=N2_(R3);R4=N2_(R4);R5=N2_(R5);}}else{R0=XN2_(W_T0_P0,W_T0_Q0);R1=XN2_(W_T1_P0,W_T1_Q0);R2=XN2_(W_T2_P0,W_T2_Q0);
if(S1_T1){R3=X2_(R3,W_T0_P0);R4=X2_(R4,W_T1_P0);R5=X2_(R5,W_T2_P0);}else{R3=XN2_(R3,W_T0_P0);R4=XN2_(R4,W_T1_P0);R5=XN2_(R5,W_T2_P0);}}}W_T0_Q01_0=A2_(R0,R3);W_T0_Q01_1=A2_(N2_(R0),R3);
W_T1_Q01_0=A2_(R1,R4);W_T1_Q01_1=A2_(N2_(R1),R4);W_T2_Q01_0=A2_(R2,R5);W_T2_Q01_1=A2_(N2_(R2),R5);if(S1_T1){R0=A2_(W_T0_P1,W_T0_Q1);R1=A2_(W_T1_P1,W_T1_Q1);R2=A2_(W_T2_P1,W_T2_Q1);}else{
R0=D2_(W_T0_P1,W_T0_Q1);R1=D2_(W_T1_P1,W_T1_Q1);R2=D2_(W_T2_P1,W_T2_Q1);}R3=X2_(W_T0_P2,W_T0_Q2);R4=X2_(W_T1_P2,W_T1_Q2);R5=X2_(W_T2_P2,W_T2_Q2);if(S1_T2){
W_T0_EQ2=X2_(R3,R0);W_T1_EQ2=X2_(R4,R1);W_T2_EQ2=X2_(R5,R2);R0=A2_(W_T0_P2,W_T0_Q2);R3=A2_(N2_(W_T0_P2),W_T0_Q2);R1=A2_(W_T1_P2,W_T1_Q2);R4=A2_(N2_(W_T1_P2),W_T1_Q2);
R2=A2_(W_T2_P2,W_T2_Q2);R5=A2_(N2_(W_T2_P2),W_T2_Q2);}else{W_T0_EQ2=XN2_(R3,R0);W_T1_EQ2=XN2_(R4,R1);W_T2_EQ2=XN2_(R5,R2);R0=D2_(W_T0_P2,W_T0_Q2);R3=D2_(N2_(W_T0_P2),W_T0_Q2);
R1=D2_(W_T1_P2,W_T1_Q2);R4=D2_(N2_(W_T1_P2),W_T1_Q2);R2=D2_(W_T2_P2,W_T2_Q2);R5=D2_(N2_(W_T2_P2),W_T2_Q2);}if(S1_T3){S1_Q3(X2_,A2_);}else{S1_Q3(XN2_,D2_);}
R7=X2_(W_T0_P4,W_T0_Q4);W_T0_EQ4_0=X2_(R7,R0);W_T0_EQ4_1=X2_(R7,R3);W_T0_X5=X2_(W_T0_P5,W_T0_Q5);
R7=X2_(W_T1_P4,W_T1_Q4);W_T1_EQ4_0=X2_(R7,R1);W_T1_EQ4_1=X2_(R7,R4);W_T1_X5=X2_(W_T1_P5,W_T1_Q5);
R7=X2_(W_T2_P4,W_T2_Q4);W_T2_EQ4_0=X2_(R7,R2);W_T2_EQ4_1=X2_(R7,R5);W_T2_X5=X2_(W_T2_P5,W_T2_Q5);
#define S1_EP(B,TSC,T) s1_epil_u128_1blk(S1_A0L##B,S1_E0L##B,TSC,W_T##T##_P4,W_T##T##_Q4,W_T##T##_X5,W_T##T##_Q01_0,W_T##T##_Q01_1,W_T##T##_EQ2,W_T##T##_EQ3_0,W_T##T##_EQ3_1,W_T##T##_EQ4_0,W_T##T##_EQ4_1)
#define S1_DO_BLK(B,TSC) do{if(!S1_TE##B){S1_OUT_##B.v=S1_EP(B,TSC,0);}else if(S1_TC##B){S1_OUT_##B.v=S1_EP(B,TSC,2);}else{S1_OUT_##B.v=S1_EP(B,TSC,1);}}while(0)
S1_DO_BLK(0,S1_TSC0);S1_DO_BLK(1,S1_TSC1);S1_DO_BLK(2,S1_TSC2);S1_DO_BLK(3,S1_TSC3);S1_DO_BLK(4,S1_TSC0);S1_DO_BLK(5,S1_TSC1);S1_DO_BLK(6,S1_TSC2);S1_DO_BLK(7,S1_TSC3);}
#undef S1_DO_BLK
/* Stage-1.5 S3b filter: exact 1418 xor256 + 403 and256 + 223 or256 = 2044 ops, 322 vregs */
#define S15_PEAK_VREGS 322
#define Y_(i) S15_Y##i.v
#define M_(i) S15_M##i.v=vn(R0)
#define X(d,a,b) d=vx(a,b)
#define A(d,a,b) d=va(a,b)
#define Al(d,a,b) d=va(vn(a),b)
#define Ar(d,a,b) d=va(a,vn(b))
#define An(d,a,b) d=va(vn(a),vn(b))
#define O(d,a,b) d=vo(a,b)
#define Ol(d,a,b) d=vo(vn(a),b)
#define Or(d,a,b) d=vo(a,vn(b))
#define On(d,a,b) d=vo(vn(a),vn(b))
#define x(d,a,b) V##d=vx(V##a,V##b)
#define xl(d,b) V##d=vx(V##d,V##b)
#define xr(d,a) V##d=vx(V##a,V##d)
#define xy(d,y,b) V##d=vx(Y_(y),V##b)
#define xyl(d,y) V##d=vx(Y_(y),V##d)
#define al(d,b) V##d=va(V##d,V##b)
#define ar(d,a) V##d=va(V##a,V##d)
#define ll(d,b) V##d=va(vn(V##d),V##b)
#define lr(d,a) V##d=va(vn(V##a),V##d)
#define rl(d,b) V##d=va(V##d,vn(V##b))
#define rr(d,a) V##d=va(V##a,vn(V##d))
#define nl(d,b) V##d=va(vn(V##d),vn(V##b))
#define nr(d,a) V##d=va(vn(V##a),vn(V##d))
#define ol(d,b) V##d=vo(V##d,V##b)
#define ql(d,b) V##d=vo(V##d,vn(V##b))
NOINLINE void s15_filter_256(void){u256_v R0;X(V0,Y_(16),Y_(17));X(V1,Y_(23),Y_(17));X(V2,Y_(15),Y_(14));X(V3,Y_(6),Y_(20));xy(4,15,3);X(V5,Y_(4),Y_(3));X(V6,Y_(2),Y_(3));X(V7,Y_(1),Y_(2));
X(V8,Y_(15),Y_(16));xy(9,3,8);xl(3,9);xy(9,2,8);xy(10,20,9);xy(11,6,10);xy(12,5,10);xyl(10,23);xy(13,18,10);X(V14,Y_(11),Y_(12));xr(1,14);xl(1,4);xy(4,24,14);xl(9,4);xy(14,18,1);xyl(14,1);
xy(15,4,14);xy(16,5,15);X(V17,Y_(8),Y_(9));xyl(17,6);x(18,17,12);xy(19,4,17);xr(12,19);xy(20,0,19);X(V21,Y_(5),Y_(6));X(V22,Y_(22),Y_(11));xyl(22,24);xy(23,21,22);xy(24,23,23);
X(V25,Y_(4),Y_(1));X(V26,Y_(19),Y_(1));x(27,26,1);xyl(27,4);xy(28,24,26);xr(28,20);xy(29,5,26);x(30,29,10);xy(31,4,29);x(32,10,31);x(33,13,31);xr(31,1);xy(34,22,29);x(35,10,34);x(36,34,13);
xy(37,22,36);xy(38,8,34);xy(39,18,38);xy(40,24,29);xr(20,40);xy(41,17,40);xy(42,22,41);xy(43,15,40);xy(44,22,43);xy(45,14,43);X(V46,Y_(18),Y_(0));xy(47,8,46);xy(48,22,47);x(49,19,46);
xr(49,40);xy(50,5,49);X(V51,Y_(21),Y_(0));x(52,51,42);x(53,51,44);x(54,51,45);xy(55,4,54);x(56,51,40);xy(57,4,56);xy(58,18,51);xr(44,58);xr(3,58);xr(19,58);xyl(19,14);x(59,58,45);
x(60,58,40);x(61,58,11);x(62,61,18);x(63,58,42);xy(64,22,58);xy(65,4,58);xl(40,65);xl(45,65);xyl(65,24);Ar(V66,Y_(0),V65);x(67,66,57);x(68,66,52);x(69,66,19);x(70,66,44);al(67,70);
x(70,67,8);x(71,66,39);x(72,66,60);xy(73,1,66);A(V74,V73,V25);rl(73,25);x(75,73,7);x(76,74,7);A(V77,Y_(0),V65);x(78,77,40);x(79,77,38);x(80,77,53);ll(78,80);x(80,78,8);xy(81,1,77);
Ar(V82,V81,V25);al(81,25);x(83,81,7);xr(81,78);x(84,81,36);x(85,82,7);x(86,77,63);x(87,77,56);xy(88,23,65);A(V89,Y_(0),V88);Ar(V88,Y_(0),V88);x(90,88,38);xy(91,1,88);A(V92,V91,V25);
rl(91,25);x(93,91,7);x(94,92,7);xy(95,23,88);x(96,95,49);x(97,56,95);x(98,95,40);x(99,95,63);x(100,95,53);al(98,100);xr(91,98);xr(36,91);x(100,98,8);x(101,95,28);x(102,89,39);xy(103,23,89);
x(104,60,103);x(105,103,44);x(106,103,52);x(107,57,103);lr(105,107);x(108,105,8);x(109,89,105);x(110,103,20);xy(111,1,89);Ar(V112,V111,V25);al(111,25);x(113,111,7);x(114,112,7);
x(115,105,112);xl(115,35);xy(116,5,58);xr(11,116);xr(9,116);xy(117,23,9);xy(118,4,9);xy(119,23,118);xy(120,14,116);xr(120,17);x(121,77,120);x(122,66,120);X(V123,Y_(22),Y_(4));xr(116,123);
xr(41,123);xr(43,123);xl(26,123);xl(29,123);x(124,29,10);xy(125,18,124);xy(126,8,29);x(127,89,126);x(128,66,126);xy(129,18,126);x(130,88,129);x(131,77,129);x(132,17,29);xl(17,26);xr(26,1);
xy(133,5,26);x(134,46,17);x(135,58,17);xr(17,51);x(136,89,17);xy(137,0,132);x(138,58,132);x(139,89,138);x(140,110,139);x(141,51,132);xr(132,46);x(142,51,41);x(143,77,142);x(144,95,142);
xy(145,5,123);xr(47,145);xy(146,19,145);An(V147,Y_(19),V146);xr(109,147);xy(148,20,147);lr(115,148);xyl(115,20);x(149,147,67);xr(149,74);xl(147,149);xr(35,147);nr(35,148);xyl(35,20);
Al(V147,Y_(19),V146);xy(148,20,147);xy(150,4,146);xyl(146,21);Al(V146,Y_(19),V146);xy(151,20,146);x(152,146,12);An(V153,Y_(19),V150);xy(154,20,153);xy(155,21,150);An(V155,Y_(19),V155);
xy(156,20,155);x(157,155,18);Al(V158,Y_(19),V150);xy(159,20,158);xy(160,22,145);x(161,123,14);x(162,58,41);x(163,103,162);x(164,66,162);x(165,58,43);x(166,95,165);al(97,166);x(166,97,8);
x(167,97,92);x(168,167,124);lr(168,159);xyl(168,20);xr(167,158);x(169,77,165);ll(87,169);xl(82,87);xl(124,82);nr(124,159);xyl(124,20);xr(82,158);x(159,87,8);x(169,51,43);x(170,66,169);
al(72,170);xr(73,72);x(170,73,125);x(171,72,8);x(172,103,169);ll(104,172);x(172,104,8);x(173,89,104);xl(111,173);xl(89,111);xl(89,125);X(V125,Y_(18),Y_(19));xr(150,125);A(V174,V125,V150);
xr(161,174);xyl(174,19);xr(111,174);xr(73,174);xyl(174,20);ar(170,174);rr(89,174);xyl(89,20);xyl(170,20);Ar(V174,V125,V150);xr(15,174);xyl(174,19);xyl(150,21);Ar(V175,V125,V150);xyl(150,4);
A(V176,V125,V150);xyl(150,21);Ar(V177,V125,V150);al(125,150);xr(16,125);xyl(125,19);xy(150,20,125);xy(178,19,177);xr(81,178);xr(91,178);xyl(178,20);ar(84,178);rr(36,178);xyl(36,20);
xyl(84,20);xl(177,145);xr(177,14);xy(178,19,176);xy(179,20,178);x(180,11,178);xr(178,12);xy(181,19,175);xy(182,20,181);x(183,18,181);xy(184,20,174);X(V185,Y_(22),Y_(19));xyl(185,16);
xl(4,185);xl(51,4);xl(58,4);xy(185,23,58);x(186,46,4);xyl(4,0);X(V187,Y_(21),Y_(18));xr(187,38);An(V188,Y_(21),Y_(22));Al(V189,Y_(23),V188);x(190,189,22);x(191,189,65);Ar(V192,Y_(0),V191);
A(V191,Y_(0),V191);xr(137,191);x(193,191,134);xy(194,1,191);A(V195,V194,V25);rl(194,25);x(196,194,7);x(197,191,194);x(198,191,195);x(199,195,7);x(200,191,187);xy(201,4,200);xy(202,18,200);
xy(203,4,202);x(204,189,191);x(205,204,28);x(206,204,60);xy(207,4,206);xy(208,18,207);xy(209,18,206);x(210,204,49);x(211,46,204);x(212,43,211);rl(209,212);xyl(212,18);ll(206,212);xyl(212,4);
xr(211,41);xy(213,18,211);xy(214,4,213);xy(215,18,214);xy(216,18,212);ll(208,216);rr(212,207);xr(194,212);x(216,212,8);x(217,208,198);xr(198,209);x(218,206,8);x(219,206,197);x(220,209,8);
x(221,208,8);xy(222,1,192);Ar(V223,V222,V25);al(222,25);x(224,222,7);x(225,192,222);x(226,192,223);x(227,61,226);x(228,223,7);x(229,192,134);x(230,192,132);x(231,189,192);xl(46,231);
xl(41,46);xr(46,43);xy(232,18,46);xy(233,4,232);xy(234,18,233);xy(235,18,41);xy(236,4,41);xy(237,18,236);x(238,231,28);x(239,231,20);x(240,231,56);ar(46,240);xl(223,46);x(241,46,8);
xy(242,4,240);nr(234,242);xyl(242,18);ar(233,242);xr(222,233);xyl(240,18);nr(232,240);x(242,232,8);x(243,232,225);x(244,234,226);x(245,234,8);x(246,233,8);x(247,192,187);xy(248,18,247);
xy(249,4,247);xy(250,18,249);x(251,189,9);x(252,189,4);x(253,189,186);x(254,189,118);Ar(V255,Y_(23),V188);xr(22,255);xr(186,255);xr(4,255);xyl(188,21);xr(14,188);xl(123,14);xr(123,175);
xr(14,176);xr(14,145);xr(34,188);xl(29,188);xl(1,29);x(145,188,26);x(175,10,29);x(176,223,175);lr(176,156);xyl(176,20);xr(29,13);xl(13,34);xl(10,34);x(34,222,13);ll(34,179);xyl(34,20);
x(188,194,13);al(188,179);xyl(188,20);x(194,192,10);xl(194,244);nr(194,151);xyl(194,20);x(222,191,29);xl(222,219);rr(222,182);xyl(222,20);x(223,192,29);xl(223,243);ar(223,182);xyl(223,20);
x(256,191,175);xl(256,198);nr(256,156);xyl(256,20);x(257,191,10);xl(257,217);lr(257,151);xyl(257,20);x(258,255,9);x(259,255,118);x(260,255,65);A(V261,Y_(0),V260);Ar(V260,Y_(0),V260);
x(262,260,29);xr(29,261);x(263,260,13);xr(13,261);xy(264,1,260);Al(V265,V25,V264);ar(264,25);x(266,264,7);xr(264,260);x(267,260,265);x(268,61,267);x(269,265,7);x(270,260,261);x(271,260,132);
xr(132,261);x(272,255,260);x(273,272,60);xy(274,18,273);xy(275,4,274);xy(276,18,275);x(277,272,20);xy(278,5,277);xy(279,0,272);xl(43,279);xl(42,279);al(273,43);x(279,273,8);x(280,273,264);
xl(262,280);ar(262,182);xyl(262,20);xy(281,18,42);xy(282,18,43);nl(274,282);xl(265,274);xl(265,175);lr(265,156);xyl(265,20);xr(175,261);x(282,270,43);xyl(43,4);nl(276,43);xr(264,276);
xl(263,264);rr(263,179);xyl(263,20);xyl(43,18);ar(43,275);x(283,43,8);x(284,43,267);x(285,276,8);xy(286,18,282);xy(287,4,282);xy(288,18,287);xy(289,4,42);xl(270,289);xy(290,4,270);
xy(291,18,290);xy(292,18,270);xy(293,18,289);x(294,274,8);x(295,261,10);xr(10,260);xl(10,284);nr(10,151);xyl(10,20);xy(296,1,261);A(V297,V296,V25);rl(296,25);x(298,296,7);xr(296,261);
x(299,261,297);x(300,297,7);x(301,261,187);xr(187,260);xy(302,18,187);xy(303,4,302);xy(304,18,303);x(305,260,134);xr(134,261);x(306,255,261);x(307,306,56);lr(286,307);x(308,286,8);
x(309,286,299);xl(175,309);nl(156,175);xyl(156,20);xy(175,18,307);rl(175,282);xy(282,4,307);rr(288,282);xr(299,288);xl(295,299);ll(151,295);xyl(151,20);xyl(282,18);ll(282,287);x(287,282,8);
x(295,282,296);xl(13,295);al(13,179);xyl(13,20);x(179,175,296);xl(29,179);rr(29,182);xyl(29,20);x(182,288,8);x(296,175,8);x(307,306,28);x(310,306,20);xy(311,18,301);xy(312,4,311);
xy(313,18,312);X(V314,Y_(7),Y_(21));X(V314,V314,Y_(24));Al(V315,Y_(7),V314);xy(316,8,315);nr(79,316);lr(128,316);lr(71,316);nr(131,316);x(316,77,79);xl(316,18);xl(316,82);x(317,66,128);
xl(317,12);xl(317,149);x(318,66,71);xl(318,18);xl(318,73);x(319,315,48);xl(315,47);Al(V320,Y_(5),V315);An(V315,Y_(5),V315);xy(321,6,315);lr(318,321);xr(315,66);xl(71,315);xl(122,71);
xl(50,71);al(50,23);xl(72,50);xl(50,51);rr(50,171);xr(71,17);rr(71,122);xr(71,66);xl(71,59);x(122,50,315);xl(122,72);xl(122,161);xr(72,9);ar(72,75);xl(72,6);xl(50,0);rl(50,68);xyl(50,17);
x(68,61,315);xl(68,73);xl(72,68);On(V72,V122,V72);rr(68,5);xyl(68,3);Or(V68,V72,V68);x(72,77,320);x(73,79,72);x(75,121,73);xy(79,6,320);nl(79,316);x(121,28,73);ll(121,23);xl(87,121);
xl(121,58);rr(121,159);x(122,158,121);xl(122,26);xl(122,72);xl(122,87);xl(121,0);rr(86,121);xyl(86,17);xr(87,9);rl(85,87);xl(85,6);xr(72,61);xl(72,82);x(82,85,72);On(V82,V122,V82);rr(72,5);
xyl(72,3);Or(V72,V82,V72);xr(73,135);nr(73,75);xr(73,77);xl(73,54);A(V75,V160,V319);x(82,75,131);Ar(V85,V160,V319);x(87,85,21);al(87,317);xr(85,66);x(121,128,85);xl(85,149);xl(69,121);
x(122,11,85);Al(V128,V5,V122);xyl(128,3);x(131,138,121);nl(69,131);xl(66,69);xl(66,55);x(69,20,121);ll(69,23);xl(67,69);xl(67,118);ar(67,76);xl(67,6);xl(67,122);xr(74,69);xl(69,58);
rr(69,70);x(70,74,69);xl(70,85);xl(70,133);Ol(V67,V70,V67);ol(67,128);xl(69,0);al(69,164);xyl(69,17);x(70,19,82);x(74,75,21);xr(75,77);x(76,75,81);x(81,11,76);xr(76,12);xl(76,82);rl(74,76);
x(76,77,82);xl(49,76);al(49,23);xl(78,49);xl(49,51);rr(49,80);xr(75,49);xl(75,177);xl(75,78);xl(49,0);al(49,143);xyl(49,17);xr(78,118);rr(78,83);xl(78,6);xl(78,81);Ol(V75,V75,V78);
xr(76,141);rl(70,76);xr(70,77);xl(70,45);Al(V76,V5,V81);xyl(76,3);ol(75,76);xy(76,23,314);An(V76,Y_(7),V76);xy(77,8,76);Al(V78,V77,V90);An(V80,V77,V127);An(V81,V77,V102);ll(77,130);
x(82,81,18);xl(82,111);x(83,76,48);xl(76,47);Al(V85,Y_(5),V76);xr(78,85);x(90,101,78);An(V76,Y_(5),V76);xr(81,76);x(101,136,81);xr(81,120);al(81,101);xl(81,103);xl(81,59);xr(101,140);
rl(101,24);x(102,104,101);xl(102,117);ar(102,113);xl(102,6);x(103,76,101);xyl(101,23);xl(101,51);ar(101,172);xl(103,101);xl(103,173);xl(103,161);xl(101,0);rl(101,106);xyl(101,17);
xy(104,6,76);lr(82,104);xl(76,61);xl(76,111);xl(102,76);On(V102,V103,V102);rr(76,5);xyl(76,3);Or(V76,V102,V76);x(102,140,90);nl(90,24);xr(92,90);xl(97,90);xl(97,117);rl(94,97);xl(94,6);
xl(90,185);ar(90,166);xl(92,90);xr(26,92);xl(90,0);rl(90,99);xyl(90,17);x(92,18,78);xr(78,120);ll(78,102);xl(78,54);xl(78,95);x(97,88,85);xl(97,167);xl(26,97);xl(92,97);xr(97,61);xl(94,97);
On(V26,V26,V94);Ar(V94,V5,V97);xyl(94,3);ql(26,94);xyl(85,6);nl(85,92);A(V92,V160,V83);xr(77,92);x(94,96,77);x(96,140,94);rl(94,24);x(97,98,94);xyl(94,23);xl(94,51);ar(94,100);xl(88,92);
xr(91,88);xr(88,94);xl(88,177);xl(88,97);xr(97,119);rl(93,97);xl(93,6);xl(92,21);xl(94,0);al(94,144);xyl(94,17);rr(83,160);x(97,83,109);x(98,112,97);xr(80,83);x(99,80,139);x(100,80,110);
nr(24,100);x(100,24,185);ar(100,108);x(102,105,24);xl(102,119);ar(102,114);xl(102,6);xl(24,100);xl(24,97);xl(24,133);x(97,100,0);al(97,163);xyl(97,17);xl(83,21);x(100,12,80);xl(100,98);
al(83,100);xr(80,19);ll(80,99);xl(80,2);xl(80,107);xr(98,11);x(99,102,98);Ol(V24,V24,V99);lr(98,5);xyl(98,3);ol(24,98);x(98,12,91);xl(98,77);rl(92,98);xr(91,11);xl(93,91);Ol(V88,V88,V93);
lr(91,5);xyl(91,3);ol(88,91);xr(77,19);al(77,96);xl(77,95);xl(77,45);xy(91,6,314);xl(74,91);Or(V74,V75,V74);Or(V70,V74,V70);O(V49,V70,V49);Or(R0,V49,V84);M_(7);x(49,79,91);Or(V49,V72,V49);
ql(49,73);ql(49,86);Or(R0,V49,V124);M_(31);x(49,87,91);Or(V49,V67,V49);ol(49,66);ql(49,69);Or(R0,V49,V35);M_(23);x(35,318,91);Or(V35,V68,V35);ol(35,71);ol(35,50);Or(R0,V35,V170);M_(15);
x(35,255,91);x(49,189,91);xy(50,6,49);An(V50,Y_(7),V50);xyl(50,8);Al(V66,V50,V248);An(V67,V50,V202);An(V68,V50,V203);Al(V69,V50,V250);An(V70,V50,V200);Al(V71,V50,V247);Al(V72,V50,V249);
An(V73,V50,V201);x(74,67,157);xl(74,198);x(75,68,152);xl(75,217);x(79,69,152);xl(79,244);x(84,70,183);xl(84,219);x(86,71,183);xl(86,243);x(87,66,46);xl(87,226);xl(87,157);x(93,64,50);
xr(50,116);An(V95,Y_(5),V50);xr(66,95);xr(67,95);x(96,205,67);al(96,190);x(98,195,96);x(99,209,96);xl(99,251);rr(99,199);xl(99,6);xl(96,253);ar(96,220);xl(98,96);xl(98,145);xl(96,0);
rl(96,215);xyl(96,17);x(100,193,67);xr(67,120);ll(67,100);xl(67,204);xl(67,54);Al(V50,Y_(5),V50);xr(70,50);xr(71,50);xy(100,18,71);xr(71,120);x(102,229,100);al(71,102);xl(71,2);xl(71,240);
xr(100,238);ll(100,190);xl(100,252);A(V102,V242,V100);xr(100,232);xr(100,252);x(103,66,229);x(104,66,238);ll(104,190);xr(66,120);rl(66,103);xl(66,231);xl(66,54);x(103,192,104);
x(105,104,253);rr(105,241);xl(103,105);xl(103,145);xl(105,0);rl(105,236);xyl(105,17);xr(104,46);xl(104,251);ar(104,228);xl(104,6);xy(106,5,70);xr(70,120);x(107,137,106);nl(70,107);
xl(70,204);xl(70,59);xr(106,210);al(106,190);x(107,206,106);xl(106,252);rr(106,218);x(108,106,0);rl(108,214);xyl(108,17);xr(106,191);x(109,251,107);rr(109,196);xl(109,3);x(110,251,100);
ar(110,224);x(111,50,123);xl(106,111);xl(106,107);x(107,50,181);x(112,107,243);xl(107,219);xl(109,107);ol(106,109);xr(107,61);ar(107,5);xyl(107,3);ql(106,107);x(107,61,112);x(109,110,107);
xl(109,6);nr(107,5);xyl(107,3);xyl(50,6);lr(84,50);nl(50,86);xl(50,49);xl(84,49);O(V84,V106,V84);Or(V70,V84,V70);ol(70,108);O(R0,V70,V222);M_(14);xy(70,6,95);An(V84,V70,V87);ll(70,74);
xl(70,49);x(74,84,49);x(84,155,95);xl(46,84);xl(84,198);x(86,98,84);xr(84,61);x(87,99,84);ql(86,87);nr(84,5);xyl(84,3);Or(V84,V86,V84);O(V70,V84,V70);O(V67,V70,V67);ql(67,96);
Or(R0,V67,V256);M_(29);x(67,103,46);xr(46,227);x(70,104,46);ol(67,70);ar(46,5);xyl(46,3);Or(V46,V67,V46);ol(46,74);ol(46,66);ql(46,105);O(R0,V46,V176);M_(30);x(46,102,0);rl(46,237);
xyl(46,17);x(66,192,102);xl(66,111);xl(66,100);ql(66,109);ql(66,107);O(V50,V66,V50);ql(50,71);O(V46,V50,V46);Or(R0,V46,V223);M_(13);Ar(V46,V160,V93);x(50,46,73);x(66,46,72);A(V67,V160,V93);
xr(69,67);xr(68,67);xy(70,18,68);xr(68,19);x(71,70,210);ll(71,190);x(72,208,71);xl(71,253);rr(71,221);xr(70,137);rl(68,70);xl(68,204);xl(68,55);x(70,50,137);x(73,50,210);ll(73,190);
x(74,73,252);ar(74,216);x(84,74,0);al(84,213);xyl(84,17);x(86,191,73);xr(74,86);xl(74,14);xr(73,212);xl(73,254);rr(73,196);xl(73,6);x(86,191,71);xl(71,0);al(71,211);xyl(71,17);x(87,46,212);
xl(74,87);xr(87,197);x(93,180,87);xl(73,93);O(V73,V74,V73);A(V74,V5,V93);xyl(74,3);ol(73,74);x(74,67,21);ar(75,74);rl(74,79);xl(74,49);xl(75,49);xr(67,146);x(79,11,67);x(93,244,79);
xr(79,217);xl(67,1);xl(86,67);xl(86,72);xr(72,254);rr(72,199);xl(72,6);xl(72,79);Or(V72,V86,V72);nr(79,5);xyl(79,3);ol(72,79);ol(72,75);Or(V68,V72,V68);ql(68,71);O(R0,V68,V257);M_(22);
x(68,69,230);x(71,178,66);xy(72,18,66);x(75,230,72);xr(72,239);al(72,190);x(79,72,252);rr(79,246);x(86,69,239);al(86,190);x(95,86,253);ar(95,245);xr(86,234);xr(69,19);lr(68,69);xl(68,231);
xl(68,55);xr(66,19);nl(66,75);xl(66,231);xl(66,45);x(69,95,0);ar(41,69);xyl(41,17);x(69,192,95);xl(69,86);xr(67,69);x(69,254,86);ar(69,228);xl(69,6);xl(69,93);ol(67,69);A(V69,V5,V93);
xyl(69,3);ol(67,69);ol(67,74);ql(67,68);Or(V41,V67,V41);Or(R0,V41,V194);M_(21);x(41,192,72);xl(41,79);xl(41,14);x(67,233,72);xl(67,254);ar(67,224);xl(67,6);x(68,46,233);xl(41,68);xr(68,225);
x(69,71,68);xr(68,180);xl(67,68);ql(41,67);An(V67,V5,V68);xyl(67,3);ol(41,67);xl(46,21);Ar(V67,V46,V69);xl(67,49);ol(41,67);ol(41,66);x(66,79,0);al(66,235);xyl(66,17);ol(41,66);
O(R0,V41,V34);M_(6);x(34,19,50);al(34,70);xl(34,2);xl(34,207);x(41,178,50);xl(41,87);ar(41,46);xl(41,49);O(V41,V73,V41);O(V34,V41,V34);ol(34,84);Or(R0,V34,V188);M_(5);xy(34,23,91);
x(41,82,34);O(V41,V76,V41);ql(41,81);ol(41,101);Or(R0,V41,V89);M_(11);x(41,85,34);ol(26,41);ol(26,78);ql(26,90);Or(R0,V26,V168);M_(27);x(26,83,34);ol(24,26);ql(24,80);ql(24,97);
Or(R0,V24,V115);M_(19);x(24,92,34);O(V24,V88,V24);ol(24,77);ol(24,94);Or(R0,V24,V36);M_(3);xy(24,6,35);Al(V24,Y_(7),V24);xyl(24,8);An(V26,V311,V24);Al(V34,V24,V302);Al(V36,V24,V303);
An(V41,V312,V24);Al(V46,V24,V187);An(V49,V301,V24);An(V50,V313,V24);Al(V66,V24,V304);x(67,116,24);xr(24,64);A(V64,V160,V24);x(68,64,146);xr(1,68);xr(68,11);rr(24,160);x(69,24,180);xr(14,24);
x(70,295,69);xr(69,264);A(V71,V5,V69);xyl(71,3);x(72,24,21);An(V73,V5,V70);xyl(73,3);x(74,24,66);xl(24,50);xl(50,178);xl(50,295);xl(66,178);xl(66,264);ar(66,72);ll(50,72);xl(50,35);
xl(66,35);xy(72,18,74);xr(74,19);x(75,277,72);nr(75,22);x(76,75,276);xl(75,4);ll(75,285);xl(72,271);rr(72,74);xl(72,272);xl(72,45);x(74,260,75);xl(74,14);xl(74,76);xr(76,259);rr(76,266);
xl(76,6);xr(69,76);O(V69,V74,V69);ol(69,71);Or(V66,V69,V66);ql(66,72);x(69,75,0);ar(69,289);xyl(69,17);ol(66,69);Or(R0,V66,V263);M_(1);x(66,299,68);xr(68,284);An(V69,V5,V68);xyl(69,3);
x(71,64,36);x(72,71,277);nr(72,22);xl(43,72);xl(72,186);ar(72,283);x(74,71,271);xr(71,19);al(71,74);xr(2,71);xl(2,275);xl(36,152);xl(36,284);x(71,41,152);xl(71,299);xr(41,64);xl(64,21);
ar(36,64);rl(64,71);xl(64,35);xl(36,35);x(71,19,41);x(74,41,132);nl(71,74);xl(71,306);xl(71,55);xl(41,310);rl(41,22);x(74,288,41);xl(41,186);rr(41,182);x(75,41,0);al(75,292);xyl(75,17);
xr(41,261);xl(41,74);xl(41,1);xr(74,259);ar(74,300);xl(74,6);xl(74,66);ol(41,74);ar(66,5);xyl(66,3);ol(41,66);ql(41,64);ol(41,71);ql(41,75);Or(R0,V41,V151);M_(17);x(41,260,72);xl(41,43);
xr(1,41);x(41,259,43);rr(41,269);xl(41,6);xl(41,68);ql(1,41);ol(1,69);ql(1,36);ol(1,2);x(2,72,0);al(2,293);xyl(2,17);ql(1,2);O(R0,V1,V10);M_(18);x(1,34,274);xl(1,267);xl(1,157);x(2,26,157);
xl(2,309);Al(V10,Y_(5),V67);x(36,10,123);x(41,10,181);xr(41,61);An(V43,Y_(5),V67);xr(26,43);xr(34,43);x(64,43,155);x(66,64,309);xr(64,274);x(67,268,64);xyl(43,6);nr(2,43);lr(1,43);xl(1,35);
xl(2,35);x(43,61,66);A(V68,V5,V43);xyl(68,3);x(69,34,305);x(71,34,278);lr(71,22);x(72,274,71);xl(72,258);rr(72,269);xl(72,6);xl(72,67);nr(67,5);xyl(67,3);xr(34,120);nl(34,69);xl(34,272);
xl(34,54);x(69,120,26);x(74,26,134);al(69,74);xl(69,306);xl(69,54);xl(26,307);nl(26,22);x(74,297,26);x(75,286,26);xl(75,258);ar(75,300);xl(75,6);xr(43,75);xl(26,186);ar(26,308);xl(74,26);
xl(74,145);xr(66,74);O(V43,V66,V43);ql(43,68);Or(V2,V43,V2);ql(2,69);xl(26,0);rl(26,291);xyl(26,17);ql(2,26);O(R0,V2,V156);M_(26);x(2,71,186);rr(2,294);x(26,260,71);xl(26,2);xl(26,145);
xl(26,64);ql(26,72);ql(26,67);Or(V1,V26,V1);ql(1,34);xl(2,0);rl(2,281);xyl(2,17);ql(1,2);Or(R0,V1,V265);M_(25);x(1,179,41);x(2,280,41);A(V26,V5,V2);xyl(26,3);x(34,10,49);x(41,49,183);
xl(41,179);x(43,46,183);xl(43,280);xr(46,10);xyl(10,6);lr(43,10);nl(10,41);xl(10,35);xr(35,43);xy(41,18,46);x(43,41,278);xr(41,305);lr(43,22);x(49,273,43);xl(43,4);ar(43,279);x(64,260,43);
xl(64,36);xl(64,49);xl(43,0);rr(42,43);xyl(42,17);x(43,258,49);ll(43,266);xl(43,6);xr(2,43);O(V2,V64,V2);ql(2,26);ql(2,35);x(26,120,46);ll(26,41);xl(26,272);xl(26,59);ol(2,26);ol(2,42);
O(R0,V2,V262);M_(10);xy(2,18,34);x(26,307,2);xr(2,134);nl(26,22);x(35,175,26);x(41,258,35);ar(41,298);xl(41,6);xl(41,1);xl(26,4);rr(26,296);xr(34,120);rr(2,34);xl(2,306);xl(2,59);nr(1,5);
xyl(1,3);x(34,26,0);rl(34,290);xyl(34,17);xr(26,261);xl(26,35);xl(26,36);ql(26,41);Or(V1,V26,V1);ql(1,10);ol(1,2);ol(1,34);Or(R0,V1,V29);M_(9);xy(1,18,24);x(2,132,1);xr(1,310);lr(1,22);
xr(4,1);ar(4,287);xr(1,282);x(10,259,1);ar(10,298);xl(10,6);xl(10,70);x(22,261,4);xr(14,22);xr(1,14);ql(1,10);ol(1,73);ql(1,50);xl(4,0);al(4,270);xyl(4,17);x(10,19,24);lr(2,10);xl(2,306);
xl(2,45);ql(1,2);ol(1,4);O(R0,V1,V13);M_(2);An(V1,Y_(22),Y_(23));x(2,1,65);A(V4,Y_(0),V2);Ar(V2,Y_(0),V2);x(10,2,38);x(13,2,129);xy(14,1,2);A(V22,V14,V25);rl(14,25);x(24,14,7);x(26,22,7);
x(29,2,135);x(34,1,2);x(35,34,165);x(36,34,142);x(41,34,63);x(42,34,53);x(43,56,34);lr(35,43);xr(22,35);x(43,22,32);lr(43,154);xyl(43,20);xr(22,18);x(46,35,8);x(49,34,40);lr(42,49);
xr(14,42);x(49,14,37);ll(49,150);xyl(49,20);xr(14,125);x(50,11,14);xr(14,12);x(64,42,8);x(66,34,28);x(67,29,66);x(68,4,17);x(69,4,126);xy(70,1,4);Ar(V71,V70,V25);al(70,25);x(72,70,7);
x(73,71,7);x(74,1,4);xr(20,74);x(75,74,57);x(76,74,162);x(77,74,44);al(75,77);x(77,75,8);x(78,75,71);xl(78,30);lr(78,148);xyl(78,20);x(79,4,75);xr(79,147);xl(71,79);x(80,60,74);x(81,74,52);
x(82,74,169);al(80,82);xr(70,80);x(82,70,33);rr(82,184);xyl(82,20);xr(70,174);x(83,80,8);x(84,4,39);x(85,1,91);xy(86,6,85);Al(V86,Y_(7),V86);xy(87,8,86);nr(10,87);lr(69,87);lr(84,87);
nr(13,87);x(87,2,13);xl(14,87);x(88,69,12);xl(88,71);x(89,86,47);xl(86,48);A(V90,V160,V86);xr(69,90);xl(20,69);xr(69,19);rr(86,160);xr(13,86);xl(13,19);x(92,86,141);xr(87,92);nl(13,87);
xl(13,34);xl(13,45);xr(87,67);x(92,86,21);ar(14,92);xl(14,85);xr(86,2);xl(50,86);Ar(V92,V5,V50);xyl(92,3);x(93,90,21);rr(88,93);xl(88,85);x(93,90,11);xr(71,93);Ar(V93,V5,V71);xyl(93,3);
x(94,67,20);rl(69,94);xl(69,74);xl(69,55);Al(V94,Y_(5),V89);xr(84,94);xl(68,84);xl(67,68);xl(4,94);xr(70,4);xyl(94,6);An(V89,Y_(5),V89);xr(10,89);xr(66,10);xr(29,10);xl(2,89);xr(2,153);
xl(22,2);xl(62,22);xr(22,10);xyl(89,6);lr(22,89);xl(22,85);xr(10,120);rl(10,29);xl(10,54);xl(10,34);Al(V29,V5,V62);xyl(29,3);x(34,61,70);lr(34,5);xyl(34,3);x(89,18,84);xl(89,70);nr(89,94);
xr(85,89);xr(84,120);nr(68,84);xl(68,74);xl(68,59);x(74,1,23);rl(66,74);xl(35,66);xr(66,1);xl(66,58);rl(46,66);xr(2,46);xl(2,27);xl(2,35);xl(46,0);ar(41,46);xyl(41,17);rl(20,74);x(46,75,20);
x(66,90,20);xr(20,1);xl(20,58);rr(20,77);xl(66,20);xl(66,79);xl(66,31);xl(20,0);rl(20,76);xyl(20,17);nl(67,74);nr(74,87);xl(42,74);x(75,80,67);x(76,1,9);xl(35,76);al(26,35);xl(26,6);
xl(26,62);Ol(V2,V2,V26);ql(2,29);ql(2,22);ql(2,10);ql(2,41);O(R0,V2,V43);M_(28);x(2,75,76);rr(2,72);xl(2,3);xl(2,70);x(3,1,51);x(10,67,3);rr(10,83);xr(3,74);rr(3,64);xr(4,10);xl(4,15);
xl(4,75);Ol(V2,V4,V2);ql(2,34);ql(2,85);ol(2,68);x(4,10,0);al(4,81);xyl(4,17);ol(2,4);O(R0,V2,V82);M_(12);xl(1,118);x(2,46,1);rr(2,73);xl(2,6);xl(2,71);On(V2,V66,V2);ol(2,93);ql(2,88);
ol(2,69);ql(2,20);O(R0,V2,V78);M_(20);xr(1,42);ar(1,24);xl(1,6);xl(1,50);x(2,3,42);xl(2,16);xl(2,86);On(V1,V2,V1);ol(1,92);ql(1,14);ql(1,13);x(2,3,0);rl(2,36);xyl(2,17);ol(1,2);O(R0,V1,V49);
M_(4);A(V1,Y_(22),Y_(23));x(2,1,314);An(V2,Y_(7),V2);x(3,2,48);x(4,2,47);xyl(2,8);x(10,1,23);x(13,1,65);x(14,1,91);x(20,1,118);x(22,1,58);xr(9,1);Al(V23,Y_(5),V4);An(V4,Y_(5),V4);xy(24,6,4);
Ar(V26,V160,V3);ar(3,160);x(29,3,21);xr(21,26);Ar(V34,Y_(0),V13);xr(17,34);x(35,34,39);nl(35,2);xr(35,23);xl(17,35);x(36,34,138);x(39,34,126);nl(39,2);A(V13,Y_(0),V13);x(41,13,129);lr(41,2);
xr(41,26);xr(38,13);ll(2,38);x(38,13,141);xl(38,41);x(42,13,135);xr(26,13);x(43,13,153);x(46,19,41);ll(46,38);xr(41,12);xr(12,39);xr(39,3);xl(36,39);xl(19,39);al(19,36);x(39,120,42);
x(47,120,35);ll(47,17);xr(35,18);xr(18,2);xr(2,4);x(48,1,13);xr(40,48);x(49,48,53);al(40,49);x(49,48,142);x(50,48,165);x(53,48,63);xl(56,48);ar(50,56);xl(46,48);xr(45,46);xr(28,48);
xl(42,28);xr(2,28);x(28,42,36);al(28,10);x(36,42,38);rr(36,10);xr(17,42);ll(17,10);x(38,2,42);ar(2,10);x(10,39,38);al(10,38);xl(10,54);xl(10,48);xyl(13,1);Al(V38,V25,V13);ar(13,25);
x(39,13,7);xr(13,40);xr(37,13);ar(37,150);xr(13,125);xr(13,26);xl(41,13);al(21,41);xl(21,14);xr(13,11);xyl(37,20);xr(11,3);xl(3,28);x(41,50,38);xr(32,41);nr(32,154);xl(41,43);xl(18,41);
lr(18,24);xl(4,41);xl(18,14);xy(24,20,32);x(32,50,2);x(41,9,32);x(42,38,7);ar(41,42);xl(41,6);xr(38,2);x(42,36,40);xr(36,1);xl(36,51);xl(40,8);al(36,40);xr(26,36);xl(26,42);xr(16,26);
x(26,36,0);lr(26,49);xyl(26,17);x(36,42,20);ar(36,39);xl(36,6);xl(36,13);On(V16,V16,V36);rr(13,5);xyl(13,3);O(V13,V16,V13);ol(13,21);ol(13,45);ol(13,26);O(R0,V13,V37);M_(0);x(13,61,4);
x(16,41,13);lr(13,5);xyl(13,3);x(21,1,17);xl(21,51);xl(1,34);x(26,1,60);x(36,47,1);xl(36,59);x(37,1,44);xl(19,1);xl(19,55);x(39,1,162);x(40,1,52);x(41,1,169);ll(26,41);xl(1,57);ll(1,37);
xr(17,26);xl(9,17);x(37,1,28);xr(20,37);xl(28,22);xr(22,2);xl(2,8);xl(2,32);al(2,22);x(22,38,2);xr(4,22);xl(4,27);Ol(V4,V4,V16);ql(4,13);ol(4,18);ol(4,10);xl(2,0);al(2,53);xyl(2,17);
Or(V2,V4,V2);O(R0,V2,V24);M_(24);xy(2,1,34);A(V4,V2,V25);rl(2,25);x(10,2,7);rr(9,10);xl(9,6);xr(2,26);x(10,2,33);ar(10,184);xr(2,174);xyl(10,20);xr(7,4);rl(7,20);xr(6,7);x(7,26,8);al(7,21);
xr(8,1);al(8,28);xl(3,8);xl(8,0);rl(8,39);xyl(8,17);xr(0,7);al(0,40);xyl(0,17);x(13,34,1);xr(13,147);xl(3,13);xl(3,31);xr(13,4);xl(1,4);xl(1,30);nr(1,148);xyl(1,20);x(4,12,13);rr(4,29);
xl(11,13);xl(6,11);On(V3,V3,V6);Ar(V6,V5,V11);xyl(6,3);ol(3,6);xl(4,14);ol(3,4);ql(3,19);ql(3,8);O(R0,V3,V1);M_(16);x(1,34,23);x(3,7,1);xl(3,15);xl(3,17);xl(1,2);x(2,61,1);xr(1,35);x(4,9,2);
Ol(V3,V3,V4);lr(2,5);xyl(2,3);Or(V2,V3,V2);xy(3,6,23);nr(1,3);xl(1,14);O(V1,V2,V1);ql(1,36);O(V0,V1,V0);O(R0,V0,V10);M_(8);O(V0,S15_M0.v,S15_M1.v);O(V1,S15_M2.v,S15_M3.v);
O(V2,S15_M4.v,S15_M5.v);O(V3,S15_M6.v,S15_M7.v);O(V4,S15_M8.v,S15_M9.v);O(V5,S15_M10.v,S15_M11.v);O(V6,S15_M12.v,S15_M13.v);O(V7,S15_M14.v,S15_M15.v);O(V8,S15_M16.v,S15_M17.v);
O(V9,S15_M18.v,S15_M19.v);O(V10,S15_M20.v,S15_M21.v);O(V11,S15_M22.v,S15_M23.v);O(V12,S15_M24.v,S15_M25.v);O(V13,S15_M26.v,S15_M27.v);O(V14,S15_M28.v,S15_M29.v);O(V15,S15_M30.v,S15_M31.v);
ol(0,1);O(V1,V2,V3);O(V2,V4,V5);O(V3,V6,V7);O(V4,V8,V9);O(V5,V10,V11);O(V6,V12,V13);O(V7,V14,V15);ol(0,1);O(V1,V2,V3);O(V2,V4,V5);O(V3,V6,V7);ol(0,1);O(V1,V2,V3);S15_ANY.v=vo(V0,V1);}
#undef X
#undef A
#undef Al
#undef Ar
#undef An
#undef O
#undef Ol
#undef Or
#undef On
#undef x
#undef xl
#undef xr
#undef xy
#undef xyl
#undef al
#undef ar
#undef ll
#undef lr
#undef rl
#undef rr
#undef nl
#undef nr
#undef ol
#undef ql
/* Stage-1.5 exact ru5 oracle: unique u, Phase1=157x+24a+10o (191g), Phase2=81x */
#define U0_ ((u1)(DL_U5&1u))
#define Uk_(k) ((u1)((DL_U5>>k)&1u))
#define rx_(d,a,b) RB##d=x1(RB##a,RB##b)
#define rl_(d,b) RB##d=x1(RB##d,RB##b)
#define rr_(d,a) RB##d=x1(RB##a,RB##d)
#define ry_(d,y,b) RB##d=x1(Y##y,RB##b)
static volatile u1 RU5_OK;static volatile u32 RU5_U;static volatile u1 RU5_A0,RU5_A1,RU5_A2,RU5_A3,RU5_A4,RU5_A5,RU5_A6,RU5_A7,RU5_A8,RU5_A9,RU5_A10,RU5_A11,RU5_A12;
static volatile u1 R10_(RB,),R10_(RB,1),R10_(RB,2),R10_(RB,3),R10_(RB,4),RB50,RB51,RB52,RB53,RB54,RB55,RB56,RB57;
ALWAYS_INLINE void ru5_phase1(void){RB0=x1(Y21,U0_);RB1=x1(Y21,Uk_(1));RB2=x1(Y21,Y23);RB3=x1(Y23,Uk_(2));RB4=x1(Y21,Y7);RB5=x1(Y4,Uk_(3));RB6=a1(not1(Y4),not1(Uk_(3)));RU5_A10=RB6;
RB7=a1(not1(Y18),not1(Uk_(4)));RU5_A3=RB7;RB8=x1(Y19,Y5);RB9=x1(Uk_(4),Y0);RB10=x1(Uk_(2),Y1);RB11=x1(Uk_(1),Y8);RB12=x1(Uk_(1),Y6);RB13=x1(Y8,Y9);RB14=x1(Y11,Y12);RB15=x1(Y15,Y16);
RB16=x1(Y19,Y16);RB17=x1(Y1,Y2);RB18=x1(Uk_(3),Y3);RB19=x1(Y2,Y3);RB20=x1(U0_,Y20);RB21=x1(Y9,Y10);RB22=x1(Y12,Y13);RB23=x1(Y13,Y14);RB24=x1(Y15,Y14);RB25=x1(Y15,Y17);RB26=x1(Uk_(4),Y17);
RB0=a1(RB0,RB1);RU5_A0=RB0;RB1=x1(Uk_(1),RB5);ry_(27,21,6);rr_(2,7);ry_(28,19,7);RB8=x1(Uk_(1),RB8);ry_(9,18,9);ry_(29,22,0);ry_(30,21,0);rx_(31,10,1);ry_(32,10,1);rx_(33,1,25);ry_(1,3,1);
ry_(34,5,27);rr_(8,27);RB35=x1(U0_,RB9);rr_(27,9);rx_(36,5,29);rx_(37,7,29);RB30=a1(not1(Y22),not1(RB30));RU5_A2=RB30;RB38=x1(Uk_(2),RB34);ry_(39,21,34);ry_(40,8,8);rx_(41,7,36);rr_(27,36);
rl_(16,37);rl_(34,37);rr_(36,30);ry_(37,23,30);rl_(40,41);RB28=a1(not1(RB28),RB34);RU5_A6=RB28;ry_(34,8,37);RB3=a1(RB3,not1(RB37));RU5_A11=RB3;ry_(41,20,40);ry_(42,20,28);ry_(43,24,3);
rr_(2,42);ry_(42,19,42);RB43=x1(U0_,RB43);ry_(44,23,43);rl_(9,44);RB45=x1(Uk_(1),RB44);ry_(46,21,9);rl_(29,45);rl_(4,45);ry_(45,15,46);rr_(46,5);ry_(47,11,29);RB48=a1(not1(Y7),not1(RB4));
RU5_A1=RB48;RB46=a1(Y0,RB46);RU5_A4=RB46;rx_(49,6,48);ry_(50,8,48);rx_(51,46,10);RB49=x1(RB49,Y12);rl_(43,50);rx_(52,27,50);ry_(53,5,51);rx_(54,51,40);rr_(2,51);RB51=x1(Uk_(2),RB51);
rr_(27,49);RB39=a1(not1(RB39),RB52);RU5_A8=RB39;rx_(49,11,54);rl_(5,54);rx_(52,2,43);rl_(44,51);RB31=a1(RB31,RB51);RU5_A7=RB31;RB54=x1(Uk_(2),RB27);rl_(27,22);ry_(55,6,39);rl_(45,49);
RB50=a1(not1(RB50),RB5);RU5_A5=RB50;ry_(44,0,44);rl_(17,31);rr_(5,54);rr_(11,27);rx_(27,55,35);ry_(35,5,55);rl_(33,45);rx_(54,50,13);rl_(8,44);ry_(27,21,27);rx_(44,6,54);rr_(8,7);
rx_(55,27,44);RB45=a1(RB8,RB45);RU5_A12=RB45;ry_(56,14,55);rl_(49,55);rl_(32,55);rl_(15,45);RB55=x1(Uk_(4),RB49);RB56=a1(RB56,not1(RB49));ry_(57,2,15);rl_(11,15);ry_(55,18,55);rl_(24,56);
rx_(56,31,57);rl_(38,57);rl_(11,54);rl_(29,55);rr_(8,24);rr_(10,56);rl_(11,51);RB24=a1(RB47,RB29);RU5_A9=RB24;rx_(29,41,10);rr_(10,42);rl_(11,37);rl_(14,24);rl_(29,34);rx_(34,10,53);
RB11=a1(not1(RB52),RB11);rr_(36,14);rl_(9,14);RB5=a1(not1(RB5),RB14);RB14=a1(RB42,not1(RB29));rl_(27,34);rl_(12,34);rr_(11,23);rx_(23,36,43);rl_(16,9);rr_(9,38);rl_(5,22);rr_(14,20);
RB1=a1(RB1,not1(RB27));rl_(12,44);rl_(11,49);rx_(20,40,23);rl_(10,23);RB16=a1(not1(RB16),RB15);RB9=a1(RB17,not1(RB9));rl_(5,52);rr_(1,18);RB12=a1(RB35,not1(RB12));rr_(13,20);
RB17=a1(RB32,RB10);rr_(16,45);rr_(9,19);ry_(12,6,12);RB13=a1(RB54,RB13);ry_(17,10,17);rl_(16,25);rl_(9,27);rr_(4,12);rx_(12,21,13);rx_(13,17,47);rr_(15,16);RB16=x1(Uk_(2),RB16);rr_(10,12);
rx_(12,13,55);RB13=a1(not1(RB33),RB15);rr_(2,16);rr_(13,26);rl_(2,35);rl_(2,36);RB2=o1(not1(RB2),not1(RB9));RB1=o1(RB2,RB1);RB1=o1(RB1,RB4);RB1=o1(RB1,RB10);RB1=o1(RB1,RB12);
RB1=o1(RB1,not1(RB5));RB1=o1(RB1,not1(RB11));RB1=o1(RB1,RB8);RB1=o1(RB1,RB13);RB1=o1(RB1,RB14);RU5_OK=not1(RB1);}
ALWAYS_INLINE void ru5_phase2(void){RB0=x1(Y4,Uk_(3));RB1=x1(Y18,Uk_(4));RB2=x1(Y22,RU5_A0);RB3=x1(Y8,RU5_A1);RB4=x1(Y23,RU5_A2);RB5=x1(Y19,RU5_A3);RB6=x1(Y1,RU5_A4);RB7=x1(Y9,RU5_A5);
RB8=x1(Y11,Y12);RB9=x1(Y19,Y20);RB10=x1(Y2,RU5_A7);RB11=x1(Y6,RU5_A8);RB12=x1(Y5,RU5_A10);RB13=x1(U0_,RU5_A11);RB14=x1(Y15,RU5_A12);RB15=x1(Uk_(1),RB0);ry_(16,0,1);ry_(17,21,2);
RB8=x1(RU5_A9,RB8);RB9=x1(RU5_A6,RB9);RB10=x1(Uk_(1),RB10);ry_(11,5,11);rr_(5,12);ry_(18,8,12);rx_(19,12,0);ry_(13,24,13);ry_(14,16,14);RB20=x1(Uk_(2),RB15);rx_(21,0,16);rx_(22,3,17);
RB23=x1(RU5_A4,RB10);ry_(10,1,10);rx_(24,5,3);rl_(5,17);rr_(7,18);ry_(13,23,13);RB18=x1(Uk_(1),RB21);rr_(21,22);rx_(22,14,23);rl_(10,11);rx_(23,5,6);ry_(25,21,7);RB26=x1(Uk_(2),RB7);
RB27=x1(Uk_(1),RB13);RB13=x1(U0_,RB13);rx_(28,24,18);rl_(12,21);rl_(7,22);rl_(10,0);RB23=x1(Uk_(2),RB23);RB25=x1(U0_,RB25);ry_(29,21,27);rl_(2,27);rl_(19,28);rr_(6,28);rl_(7,9);rr_(9,10);
RB10=x1(Uk_(1),RB23);rx_(27,0,23);rl_(11,25);rl_(24,29);rx_(25,18,29);rl_(14,19);rl_(3,19);rx_(19,4,27);rr_(18,11);rl_(11,16);rx_(16,8,24);rl_(23,25);rl_(3,8);rx_(8,22,19);rr_(19,26);
RB22=x1(Uk_(2),RB16);rl_(4,16);rx_(16,15,23);rl_(3,2);rx_(24,14,19);rl_(14,22);rl_(9,3);rl_(13,9);rx_(26,18,13);
PACK8_SEQ(PK_Y0,not1(RB21),RB19,not1(RB13),RB27,not1(RB22),not1(RB26),RB25,RB20);PACK8_SEQ(PK_Y1,not1(RB14),RB15,RB0,RB12,not1(RB7),RB29,RB10,RB4);
PACK8_SEQ(PK_Y2,RB18,RB2,not1(RB6),RB24,RB11,RB23,not1(RB3),not1(RB16));PACK8_SEQ(PK_Y3,RB1,RB5,not1(RB8),Uk_(1),RB17,Uk_(2),not1(RB9),RB15);PK_H0=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));
PK_H1=or16((u16)PK_Y2,(u16)((u16)PK_Y3<<8u));RU5_U=(u32)PK_H0|((u32)PK_H1<<16u);}
/* Stage-2 6-stream lockstep 3-Way u252 (320B shared K4, exact 5-eq hi10p, 0 spills) */
#define S2_MID11 0x3deu
#define S2_K0_G0 0x28cu
#define S2_K2_G0 0x38cu
#define S2_K0_G1 0x290u
#define S2_K2_G1 0x390u
#define S2_T0_G0 (((u32)S2_MID11<<11u)|(u32)S2_K0_G0)
#define S2_T2_G0 (((u32)S2_MID11<<11u)|(u32)S2_K2_G0)
#define S2_T0_G1 (((u32)S2_MID11<<11u)|(u32)S2_K0_G1)
#define S2_T2_G1 (((u32)S2_MID11<<11u)|(u32)S2_K2_G1)
#define S2_PAD_MASK_W3 0x0fffffffffffffffULL
static const u256_t S2_VZ_C={.v={0ULL,0ULL,0ULL,0ULL}};static const u256_t S2_VO_C={.v={~0ULL,~0ULL,~0ULL,~0ULL}};
#define S2_VZ (S2_VZ_C.v)
#define S2_VO (S2_VO_C.v)
ALWAYS_INLINE u256_v s2_vx(u256_v a,u256_v b){return a^b;}ALWAYS_INLINE u256_v s2_va(u256_v a,u256_v b){return a&b;}ALWAYS_INLINE u256_v s2_vn(u256_v a){return ~a;}
ALWAYS_INLINE u256_v s2_vo(u256_v a,u256_v b){return s2_vn(s2_va(s2_vn(a),s2_vn(b)));}ALWAYS_INLINE u256_v s2_vxn(u256_v a,u256_v b){return s2_vn(s2_vx(a,b));}
ALWAYS_INLINE u256_v s2_van(u256_v a,u256_v b){return s2_va(a,s2_vn(b));}
#define X_ s2_vx
#define A_ s2_va
#define O_ s2_vo
#define N_ s2_vn
#define XN_ s2_vxn
#define AN_ s2_van
#define S_(s,f) S2_S##s##_##f
#define W0_(f) S2_W0_##f
#define W1_(f) S2_W1_##f
#define L0_(f) S2_L10_##f
#define L1_(f) S2_L11_##f
#define LC_(s,d,u) S_(s,c)=X_(S_(s,c),A_(S_(s,d),X_(u,S_(s,c))))
#define J34P_(S,W,N) S2_T0=X_(S_(S,d3),S_(S,c));LC_(S,d3,S2_W##W##_pu25##N);S2_T1=X_(S_(S,d4),S_(S,c));LC_(S,d4,S_(S,u26))
#define DF2_(M,d,u) do{M(4,d,u);M(5,d,u);}while(0)
#define DF4_(M,d,u) do{M(0,d,u);M(1,d,u);M(2,d,u);M(3,d,u);}while(0)
#define DF6_(M,d,u) do{M(0,d,u);M(1,d,u);M(2,d,u);M(3,d,u);M(4,d,u);M(5,d,u);}while(0)
#define L4F_(DF,ch,d,u) do{if(S2_SC_BRST==2u){if(ch){DF(S2_L4_FIX0_V1,d,u);S2_SC_BRST=0u;}else{DF(S2_L4_FIX0_V0,d,u);}}else{if((u8)ch==S2_SC_BRST){DF(S2_L4_FIX0_CR0,d,u);S2_SC_BRST=0u; \
 }else{DF(S2_L4_FIX0_CR1,d,u);}}}while(0)
#define L10_TAIL_ S2_T15=A_(S2_T0,S2_T3);S2_T16=A_(S2_T15,S2_T5);S2_T17=A_(S2_T16,S2_T7);L0_(v0)=S2_T0;L0_(P20)=S2_T15;L0_(P21)=S2_T16;L0_(v0P20)=X_(S2_T0,S2_T15); \
 L0_(P20P21)=X_(S2_T15,S2_T16);L0_(c18_0)=S2_T1;L0_(c18_1)=N_(S2_T1);L0_(z19_0)=X_(S2_T2,S2_T3);L0_(z19_1)=X_(L0_(z19_0),S2_T0);L0_(u26p_0)=X_(S2_U5.v,L0_(z19_0)); \
 L0_(u26p_1)=X_(L0_(u26p_0),S2_T0);L0_(pe26_0)=X_(W0_(u18_t85_u1),L0_(u26p_0));L0_(pe26_1)=XN_(L0_(pe26_0),S2_T0);L0_(z20_0)=X_(S2_T4,S2_T5);L0_(z20_1)=X_(L0_(z20_0),S2_T15); \
 L0_(z21_0)=X_(S2_T6,S2_T7);L0_(z21_1)=X_(L0_(z21_0),S2_T16);L0_(c22_0)=S2_T8;L0_(c22_1)=X_(S2_T8,S2_T17);L0_(u27p_0)=X_(S2_U6.v,L0_(z20_0));L0_(u27p_1)=X_(L0_(u27p_0),S2_T15); \
 L0_(u28p_0)=X_(S2_U7.v,L0_(z21_0));L0_(u28p_1)=X_(L0_(u28p_0),S2_T16);L0_(pe25_0)=X_(W0_(pe25),L0_(z21_0));L0_(pe25_1)=XN_(L0_(pe25_0),S2_T16);
#define S2_PW_(e,o,w) S_(e,u15)=X_(S2_##w##_pu15,L0_(z19_0));S_(o,u15)=X_(S_(e,u15),L0_(v0));S_(e,u16)=X_(S2_##w##_pu16,L0_(z20_0));S_(o,u16)=X_(S_(e,u16),L0_(P20)); \
 S_(e,u17)=X_(S2_##w##_pu17,L0_(z21_0));S_(o,u17)=X_(S_(e,u17),L0_(P21));S_(e,z14)=X_(W0_(pz14),S_(e,u17));S_(o,z14)=X_(S_(e,z14),L0_(P21)); \
 S_(e,pe27)=X_(X_(W0_(u19_t96_u2),S_(e,u15)),L0_(u27p_0));S_(o,pe27)=X_(S_(e,pe27),L0_(v0P20));S_(e,pe28)=X_(X_(W0_(u20_u3),S_(e,u16)),L0_(u28p_0));S_(o,pe28)=XN_(S_(e,pe28),L0_(P20P21)); \
 S_(e,pe29)=X_(W0_(u18_u4),S_(e,u15));S_(o,pe29)=XN_(S_(e,pe29),L0_(v0))
static volatile u32 S2_IN_CW2,S2_IN_CN2;static volatile u32 S2_OUT_R0_G0,S2_OUT_R2_G0;static volatile u256_t S2_U0,S2_U1,S2_U2,S2_U3,S2_U4,S2_U5,S2_U6,S2_U7,S2_U8,S2_U9,S2_U10;
static u256_t S2_HIT0_0,S2_HIT0_1,S2_HIT1_0,S2_HIT1_1,S2_HIT2_0,S2_HIT2_1;static volatile u32 S2_SC_CN2,S2_SC_CN2LO,S2_SC_CW2;static volatile u32 S2_ARG_R0,S2_ARG_R2,S2_ARG_RLO22;
static volatile u16 S2_ARG_RLO,S2_ARG_CHIP,S2_SC_R0LO;static volatile u8 S2_ARG_R18,S2_SC_R18_0,S2_SC_R18_2,S2_SC_BRST;static volatile u1 S2_ARG_B22_0,S2_ARG_B22_2,S2_ARG_B22,S2_SC_GE100;
static volatile u1 S2_SC_R11,S2_SC_R12,S2_SC_R13,S2_SC_R14,S2_SC_R15,S2_SC_R16,S2_SC_R17;static volatile u1 S2_SC_CH0,S2_SC_CH1,S2_SC_CH2,S2_SC_CH3,S2_SC_CH4,S2_SC_CH5,S2_SC_CH6,S2_SC_CH7;
static volatile u256_v S2_Z0,S2_Z1,S2_Z2,S2_Z3,S2_Z4,S2_Z5,S2_Z6,S2_Z7,S2_Z8,S2_Z9,S2_Z10;static volatile u256_v S2_C11_0,S2_C11_1,S2_C11_2;
static volatile u256_v S2_W0_u18,S2_W0_u19,S2_W0_u20,S2_W0_u21;static volatile u256_v S2_W0_pu22,S2_W0_pu23,S2_W0_pu24,S2_W0_pu25,S2_W0_pu25n;
static volatile u256_v S2_W0_pu22_t74,S2_W0_pu23_t85,S2_W0_pu24_t96;static volatile u256_v S2_W0_pc18,S2_W0_pz14,S2_W0_d0b,S2_W0_pe25;
static volatile u256_v S2_W0_u18_t85_u1,S2_W0_u19_t96_u2,S2_W0_u20_u3,S2_W0_u18_u4;static volatile u256_v S2_W0_pu15,S2_W0_pu16,S2_W0_pu17,S2_W0_e23,S2_W0_e24;
static volatile u256_v S2_W1_u19,S2_W1_u20,S2_W1_u21;static volatile u256_v S2_W1_pu23,S2_W1_pu24,S2_W1_pu25,S2_W1_pu25n;static volatile u256_v S2_W1_pz14,S2_W1_d0b,S2_W1_pe25;
static volatile u256_v S2_W1_u18_t85_u1,S2_W1_u19_t96_u2,S2_W1_u20_u3;static volatile u256_v S2_W1_pu15,S2_W1_pu16,S2_W1_pu17,S2_W1_e23,S2_W1_e24;
static volatile u256_v S2_W2_pu15,S2_W2_pu16,S2_W2_pu17,S2_W2_e23,S2_W2_e24;static volatile u256_v S2_L10_v0,S2_L10_P20,S2_L10_P21,S2_L10_v0P20,S2_L10_P20P21;
static volatile u256_v S2_L10_c18_0,S2_L10_c18_1,S2_L10_z19_0,S2_L10_z19_1;static volatile u256_v S2_L10_z20_0,S2_L10_z20_1,S2_L10_z21_0,S2_L10_z21_1;
static volatile u256_v S2_L10_c22_0,S2_L10_c22_1;static volatile u256_v S2_L10_u26p_0,S2_L10_u26p_1,S2_L10_u27p_0,S2_L10_u27p_1;static volatile u256_v S2_L10_u28p_0,S2_L10_u28p_1;
static volatile u256_v S2_L10_pe25_0,S2_L10_pe25_1,S2_L10_pe26_0,S2_L10_pe26_1;static volatile u256_v S2_L11_P20,S2_L11_P21,S2_L11_v0P20,S2_L11_P20P21;
static volatile u256_v S2_L11_z19_0,S2_L11_z19_1;static volatile u256_v S2_L11_z20_0,S2_L11_z20_1,S2_L11_z21_0,S2_L11_z21_1;static volatile u256_v S2_L11_c22_0,S2_L11_c22_1;
static volatile u256_v S2_L11_u26p_0,S2_L11_u26p_1,S2_L11_u27p_0,S2_L11_u27p_1;static volatile u256_v S2_L11_u28p_0,S2_L11_u28p_1;static volatile u256_v S2_L11_pe25_0,S2_L11_pe25_1;
#define S2_DECL_S(I) static volatile u256_v S_(I,u15),S_(I,u16),S_(I,u17),S_(I,z14);static volatile u256_v S_(I,pe27),S_(I,pe28),S_(I,pe29); \
 static volatile u256_v S_(I,c14),S_(I,z15),S_(I,z16),S_(I,z17),S_(I,c18k);static volatile u256_v S_(I,c16),S_(I,c17); \
 static volatile u256_v S_(I,u22),S_(I,u23),S_(I,u24),S_(I,u26),S_(I,u27),S_(I,u28);static volatile u256_v S_(I,u11),S_(I,u12),S_(I,u13); \
 static volatile u256_v S_(I,z11),S_(I,z12),S_(I,z13),S_(I,c12),S_(I,c13),S_(I,c14k);static volatile u256_v S_(I,d0),S_(I,d1),S_(I,d2),S_(I,d3); \
 static volatile u256_v S_(I,d4),S_(I,d5),S_(I,d6),S_(I,d7);static volatile u256_v S_(I,c),S_(I,br),S_(I,fail),S_(I,hit)
S2_DECL_S(0);S2_DECL_S(1);S2_DECL_S(2);S2_DECL_S(3);S2_DECL_S(4);S2_DECL_S(5);
#undef S2_DECL_S
static volatile u256_v S2_FB_H0_0,S2_FB_H0_1,S2_FB_H1_0,S2_FB_H1_1,S2_FB_H2_0,S2_FB_H2_1;static volatile u256_v S2_T0,S2_T1,S2_T2,S2_T3,S2_T4,S2_T5,S2_T6,S2_T7;
static volatile u256_v S2_T8,S2_T9,S2_T10,S2_T11,S2_T12,S2_T13,S2_T14,S2_T15;static volatile u256_v S2_T16,S2_T17;
ALWAYS_INLINE void s2_compute_unet(void){S2_SC_CW2=S2_IN_CW2;if(S2_SC_CW2&1u){S2_U0.v=N_(K4_A2_0.v);S2_T0=K4_A2_0.v;
if((S2_SC_CW2>>1u)&1u){S2_U1.v=XN_(K4_A2_1.v,S2_T0);S2_T0=O_(K4_A2_1.v,S2_T0);}else{S2_U1.v=X_(K4_A2_1.v,S2_T0);S2_T0=A_(K4_A2_1.v,S2_T0);}}else{S2_U0.v=K4_A2_0.v;
if((S2_SC_CW2>>1u)&1u){S2_U1.v=N_(K4_A2_1.v);S2_T0=K4_A2_1.v;}else{S2_U1.v=K4_A2_1.v;S2_T0=S2_VZ;}}
#define S2_UNET_BIT(B) do{if((S2_SC_CW2>>(B))&1u){S2_U##B.v=XN_(K4_A2_##B.v,S2_T0);S2_T0=O_(K4_A2_##B.v,S2_T0);}else{S2_U##B.v=X_(K4_A2_##B.v,S2_T0);S2_T0=A_(K4_A2_##B.v,S2_T0);}}while(0)
S2_UNET_BIT(2);S2_UNET_BIT(3);S2_UNET_BIT(4);S2_UNET_BIT(5);S2_UNET_BIT(6);S2_UNET_BIT(7);
#undef S2_UNET_BIT
if((S2_SC_CW2>>8u)&1u){S2_U8.v=N_(S2_T0);if((S2_SC_CW2>>9u)&1u){S2_U9.v=N_(S2_T0);if((S2_SC_CW2>>10u)&1u){S2_U10.v=XN_(K4_A2_10.v,S2_T0);}else{S2_U10.v=X_(K4_A2_10.v,S2_T0);}}else{
S2_U9.v=S2_T0;if((S2_SC_CW2>>10u)&1u){S2_U10.v=N_(K4_A2_10.v);}else{S2_U10.v=K4_A2_10.v;}}}else{S2_U8.v=S2_T0;if((S2_SC_CW2>>9u)&1u){S2_U9.v=S2_VO;}else{S2_U9.v=S2_VZ;}
if((S2_SC_CW2>>10u)&1u){S2_U10.v=N_(K4_A2_10.v);}else{S2_U10.v=K4_A2_10.v;}}}
NOINLINE void s2_compute_znet(void){if(S2_ARG_RLO&1u){S2_Z0=N_(S2_U0.v);S2_T0=S2_U0.v;if((S2_ARG_RLO>>1u)&1u){S2_Z1=XN_(S2_U1.v,S2_T0);S2_T0=O_(S2_U1.v,S2_T0);}
else{S2_Z1=X_(S2_U1.v,S2_T0);S2_T0=A_(S2_U1.v,S2_T0);}}else{S2_Z0=S2_U0.v;if((S2_ARG_RLO>>1u)&1u){S2_Z1=N_(S2_U1.v);S2_T0=S2_U1.v;}else{S2_Z1=S2_U1.v;S2_T0=S2_VZ;}}
#define S2_ZNET_BIT(B) do{if((S2_ARG_RLO>>(B))&1u){S2_Z##B=XN_(S2_U##B.v,S2_T0);S2_T0=O_(S2_U##B.v,S2_T0);}else{S2_Z##B=X_(S2_U##B.v,S2_T0);S2_T0=A_(S2_U##B.v,S2_T0);}}while(0)
S2_ZNET_BIT(2);S2_ZNET_BIT(3);S2_ZNET_BIT(4);S2_ZNET_BIT(5);S2_ZNET_BIT(6);S2_ZNET_BIT(7);S2_ZNET_BIT(8);S2_ZNET_BIT(9);S2_ZNET_BIT(10);
#undef S2_ZNET_BIT
S2_C11_0=S2_T0;}
ALWAYS_INLINE void s2_apply_masked_sub4(void){S2_T0=K4_MF1.v;
#define S2_MSUB4_BIT(B) do{S2_T1=S2_Z##B;S2_Z##B=X_(S2_T1,S2_T0);S2_T0=AN_(S2_T0,S2_T1);}while(0)
S2_MSUB4_BIT(2);S2_MSUB4_BIT(3);S2_MSUB4_BIT(4);S2_MSUB4_BIT(5);S2_MSUB4_BIT(6);S2_MSUB4_BIT(7);S2_MSUB4_BIT(8);S2_MSUB4_BIT(9);S2_MSUB4_BIT(10);
#undef S2_MSUB4_BIT
S2_C11_0=X_(S2_C11_0,S2_T0);}
ALWAYS_INLINE void s2_l1_fused_01(void){if(S2_ARG_R18&1u){S2_T0=N_(W0_(u18));S2_T1=N_(W0_(pc18));S2_T2=O_(W0_(u18),S2_T1);}else{S2_T0=W0_(u18);S2_T1=W0_(pc18);S2_T2=A_(W0_(u18),S2_T1);}
if((S2_ARG_R18>>1u)&1u){S2_T3=N_(W0_(u19));S2_T4=O_(W0_(u19),S2_T2);S2_T9=N_(S2_T3);S2_T10=O_(W1_(u19),S2_T2);}else{S2_T3=W0_(u19);S2_T4=A_(W0_(u19),S2_T2);
S2_T9=N_(S2_T3);S2_T10=A_(W1_(u19),S2_T2);}if((S2_ARG_R18>>2u)&1u){S2_T5=N_(W0_(u20));S2_T6=O_(W0_(u20),S2_T4);S2_T11=N_(W1_(u20));S2_T12=O_(W1_(u20),S2_T10);}else{
S2_T5=W0_(u20);S2_T6=A_(W0_(u20),S2_T4);S2_T11=W1_(u20);S2_T12=A_(W1_(u20),S2_T10);}if((S2_ARG_R18>>3u)&1u){S2_T7=N_(W0_(u21));S2_T8=O_(W0_(u21),S2_T6);
S2_T13=N_(W1_(u21));S2_T14=O_(W1_(u21),S2_T12);}else{S2_T7=W0_(u21);S2_T8=A_(W0_(u21),S2_T6);S2_T13=W1_(u21);S2_T14=A_(W1_(u21),S2_T12);}L10_TAIL_;S2_T15=A_(S2_T0,S2_T9);
S2_T16=A_(S2_T15,S2_T11);S2_T17=A_(S2_T16,S2_T13);L1_(P20)=S2_T15;L1_(P21)=S2_T16;L1_(v0P20)=X_(S2_T0,S2_T15);L1_(P20P21)=X_(S2_T15,S2_T16);
L1_(z19_0)=N_(L0_(z19_0));L1_(z19_1)=N_(L0_(z19_1));L1_(u26p_0)=N_(L0_(u26p_0));L1_(u26p_1)=N_(L0_(u26p_1));L1_(z20_0)=X_(S2_T10,S2_T11);L1_(z20_1)=X_(L1_(z20_0),S2_T15);
L1_(z21_0)=X_(S2_T12,S2_T13);L1_(z21_1)=X_(L1_(z21_0),S2_T16);L1_(c22_0)=S2_T14;L1_(c22_1)=X_(S2_T14,S2_T17);L1_(u27p_0)=X_(S2_U6.v,L1_(z20_0));L1_(u27p_1)=X_(L1_(u27p_0),S2_T15);
L1_(u28p_0)=X_(S2_U7.v,L1_(z21_0));L1_(u28p_1)=X_(L1_(u28p_0),S2_T16);L1_(pe25_0)=X_(W1_(pe25),L1_(z21_0));L1_(pe25_1)=XN_(L1_(pe25_0),S2_T16);}
ALWAYS_INLINE void s2_l1_single_w2(void){if(S2_ARG_R18&1u){S2_T0=N_(W0_(u18));S2_T1=N_(W0_(pc18));S2_T2=O_(W0_(u18),S2_T1);}else{S2_T0=W0_(u18);S2_T1=W0_(pc18);S2_T2=A_(W0_(u18),S2_T1);}
if((S2_ARG_R18>>1u)&1u){S2_T3=N_(W0_(u19));S2_T4=O_(W0_(u19),S2_T2);}else{S2_T3=W0_(u19);S2_T4=A_(W0_(u19),S2_T2);}if((S2_ARG_R18>>2u)&1u){S2_T5=N_(W0_(u20));S2_T6=O_(W0_(u20),S2_T4);}
else{S2_T5=W0_(u20);S2_T6=A_(W0_(u20),S2_T4);}if((S2_ARG_R18>>3u)&1u){S2_T7=N_(W0_(u21));S2_T8=O_(W0_(u21),S2_T6);}else{S2_T7=W0_(u21);S2_T8=A_(W0_(u21),S2_T6);}L10_TAIL_;}
ALWAYS_INLINE void s2_prep_w01_streams(void){S2_PW_(0,1,W0);S2_S2_u15=S2_S0_u15;S2_S3_u15=S2_S1_u15;S2_S2_u16=X_(W1_(pu16),L1_(z20_0));S2_S3_u16=X_(S2_S2_u16,L1_(P20));
S2_S2_u17=X_(W1_(pu17),L1_(z21_0));S2_S3_u17=X_(S2_S2_u17,L1_(P21));S2_S2_z14=X_(W1_(pz14),S2_S2_u17);S2_S3_z14=X_(S2_S2_z14,L1_(P21));
S2_S2_pe27=X_(X_(W1_(u19_t96_u2),S2_S2_u15),L1_(u27p_0));S2_S3_pe27=X_(S2_S2_pe27,L1_(v0P20));S2_S2_pe28=X_(X_(W1_(u20_u3),S2_S2_u16),L1_(u28p_0));S2_S3_pe28=XN_(S2_S2_pe28,L1_(P20P21));
S2_S2_pe29=S2_S0_pe29;S2_S3_pe29=S2_S1_pe29;}
ALWAYS_INLINE void s2_prep_w2_streams_reuse(void){S2_S4_u15=N_(S2_S0_u15);S2_S5_u15=N_(S2_S1_u15);S2_S4_u16=X_(S2_W2_pu16,L0_(z20_0));S2_S5_u16=X_(S2_S4_u16,L0_(P20));
S2_S4_u17=X_(S2_W2_pu17,L0_(z21_0));S2_S5_u17=X_(S2_S4_u17,L0_(P21));S2_S4_z14=X_(W0_(pz14),S2_S4_u17);S2_S5_z14=X_(S2_S4_z14,L0_(P21));S2_S4_pe27=N_(S2_S0_pe27);S2_S5_pe27=N_(S2_S1_pe27);
S2_S4_pe28=X_(X_(W0_(u20_u3),S2_S4_u16),L0_(u28p_0));S2_S5_pe28=XN_(S2_S4_pe28,L0_(P20P21));S2_S4_pe29=N_(S2_S0_pe29);S2_S5_pe29=N_(S2_S1_pe29);}
ALWAYS_INLINE void s2_prep_w2_streams_fresh(void){S2_PW_(4,5,W2);}
#define S2_R14_0_INIT(E,O) do{S_(E,c14)=S_(E,z14);S_(O,c14)=N_(S_(O,z14));}while(0)
#define S2_R14_1_INIT(E,O) do{S_(E,c14)=N_(S_(E,z14));S_(O,c14)=S_(O,z14);}while(0)
#define S2_R15_C0_0(E,O) do{S_(E,z15)=S_(E,u15);S_(O,z15)=X_(S_(O,u15),S_(O,c14));S_(O,c16)=A_(S_(O,u15),S_(O,c14));}while(0)
#define S2_R15_C0_1(E,O) do{S_(E,z15)=N_(S_(E,u15));S_(E,c16)=S_(E,u15);S_(O,z15)=XN_(S_(O,u15),S_(O,c14));S_(O,c16)=O_(S_(O,u15),S_(O,c14));}while(0)
#define S2_R15_C1_1(E,O) do{S_(E,z15)=XN_(S_(E,u15),S_(E,c14));S_(E,c16)=O_(S_(E,u15),S_(E,c14));S_(O,z15)=S_(O,u15);}while(0)
#define S2_R15_C1_0(E,O) do{S_(E,z15)=X_(S_(E,u15),S_(E,c14));S_(E,c16)=A_(S_(E,u15),S_(E,c14));S_(O,z15)=N_(S_(O,u15));S_(O,c16)=S_(O,u15);}while(0)
#define S2_R16_C0_0(E,O) do{S_(E,z16)=S_(E,u16);S_(O,z16)=X_(S_(O,u16),S_(O,c16));S_(O,c17)=A_(S_(O,u16),S_(O,c16));}while(0)
#define S2_R16_C0_1(E,O) do{S_(E,z16)=N_(S_(E,u16));S_(E,c17)=S_(E,u16);S_(O,z16)=XN_(S_(O,u16),S_(O,c16));S_(O,c17)=O_(S_(O,u16),S_(O,c16));}while(0)
#define S2_R16_C1_1(E,O) do{S_(E,z16)=XN_(S_(E,u16),S_(E,c16));S_(E,c17)=O_(S_(E,u16),S_(E,c16));S_(O,z16)=S_(O,u16);}while(0)
#define S2_R16_C1_0(E,O) do{S_(E,z16)=X_(S_(E,u16),S_(E,c16));S_(E,c17)=A_(S_(E,u16),S_(E,c16));S_(O,z16)=N_(S_(O,u16));S_(O,c17)=S_(O,u16);}while(0)
#define S2_R16_VEC_1(S,W,P,Q,N) do{S_(S,z16)=XN_(S_(S,u16),S_(S,c16));S_(S,c17)=O_(S_(S,u16),S_(S,c16));}while(0)
#define S2_R16_VEC_0(S,W,P,Q,N) do{S_(S,z16)=X_(S_(S,u16),S_(S,c16));S_(S,c17)=A_(S_(S,u16),S_(S,c16));}while(0)
#define S2_R17_C0_0(E,O) do{S_(E,z17)=S_(E,u17);S_(E,c18k)=S2_VZ;S_(O,z17)=X_(S_(O,u17),S_(O,c17));S_(O,c18k)=A_(S_(O,u17),S_(O,c17));}while(0)
#define S2_R17_C0_1(E,O) do{S_(E,z17)=N_(S_(E,u17));S_(E,c18k)=S_(E,u17);S_(O,z17)=XN_(S_(O,u17),S_(O,c17));S_(O,c18k)=O_(S_(O,u17),S_(O,c17));}while(0)
#define S2_R17_C1_1(E,O) do{S_(E,z17)=XN_(S_(E,u17),S_(E,c17));S_(E,c18k)=O_(S_(E,u17),S_(E,c17));S_(O,z17)=S_(O,u17);S_(O,c18k)=S2_VO;}while(0)
#define S2_R17_C1_0(E,O) do{S_(E,z17)=X_(S_(E,u17),S_(E,c17));S_(E,c18k)=A_(S_(E,u17),S_(E,c17));S_(O,z17)=N_(S_(O,u17));S_(O,c18k)=S_(O,u17);}while(0)
#define S2_R17_VEC_1(S,W,P,Q,N) do{S_(S,z17)=XN_(S_(S,u17),S_(S,c17));S_(S,c18k)=O_(S_(S,u17),S_(S,c17));}while(0)
#define S2_R17_VEC_0(S,W,P,Q,N) do{S_(S,z17)=X_(S_(S,u17),S_(S,c17));S_(S,c18k)=A_(S_(S,u17),S_(S,c17));}while(0)
#define S2_L2_U22_U13(S,W,P,Q,N) do{S_(S,fail)=X_(S_(S,c18k),S2_L10_c18_##P);S_(S,u22)=X_(S2_W0_pu22,S_(S,z15));S_(S,u23)=X_(S2_W##W##_pu23,S_(S,z16));S_(S,u24)=X_(S2_W##W##_pu24,S_(S,z17)); \
 S_(S,u11)=X_(S2_W0_pu22_t74,S_(S,z15));S_(S,u12)=X_(S2_W0_pu23_t85,S_(S,z16));S_(S,u13)=X_(S2_W0_pu24_t96,S_(S,z17));}while(0)
#define S2_R11_1(S,W,P,Q,N) do{S_(S,z11)=XN_(S_(S,u11),S2_C11_##Q);S_(S,c12)=O_(S_(S,u11),S2_C11_##Q);}while(0)
#define S2_R11_0(S,W,P,Q,N) do{S_(S,z11)=X_(S_(S,u11),S2_C11_##Q);S_(S,c12)=A_(S_(S,u11),S2_C11_##Q);}while(0)
#define S2_R12_1(S,W,P,Q,N) do{S_(S,z12)=XN_(S_(S,u12),S_(S,c12));S_(S,c13)=O_(S_(S,u12),S_(S,c12));}while(0)
#define S2_R12_0(S,W,P,Q,N) do{S_(S,z12)=X_(S_(S,u12),S_(S,c12));S_(S,c13)=A_(S_(S,u12),S_(S,c12));}while(0)
#define S2_R13_1(S,W,P,Q,N) do{S_(S,z13)=XN_(S_(S,u13),S_(S,c13));S_(S,c14k)=O_(S_(S,u13),S_(S,c13));}while(0)
#define S2_R13_0(S,W,P,Q,N) do{S_(S,z13)=X_(S_(S,u13),S_(S,c13));S_(S,c14k)=A_(S_(S,u13),S_(S,c13));}while(0)
#define S2_L3_PREP(S,W,P,Q,N) do{S2_T0=X_(S_(S,u22),S_(S,u23));S2_T1=X_(S_(S,u23),S_(S,u24));S2_T2=X_(S_(S,u22),S_(S,u24));S_(S,fail)=O_(S_(S,fail),X_(S_(S,c14k),S_(S,c14))); \
 S_(S,u26)=X_(S_(S,u22),S2_L1##W##_u26p_##P);S_(S,u27)=X_(S_(S,u23),S2_L1##W##_u27p_##P);S_(S,u28)=X_(S_(S,u24),S2_L1##W##_u28p_##P);S_(S,d0)=X_(X_(S2_W##W##_d0b,S_(S,z15)),S_(S,z11)); \
 S_(S,d1)=X_(X_(S2_T0,S2_W##Q##_e23),S_(S,z12));S_(S,d2)=X_(X_(S2_T1,S2_W##Q##_e24),S_(S,z13));S_(S,d3)=X_(S2_T2,S2_L1##W##_pe25_##P);S_(S,d4)=X_(X_(S2_T0,S2_L10_pe26_##P),S_(S,z11)); \
 S_(S,d5)=X_(X_(S2_T1,S_(S,pe27)),S_(S,z12));S_(S,d6)=X_(X_(S_(S,u24),S_(S,pe28)),S_(S,z13));S_(S,d7)=X_(S_(S,pe29),S_(S,z11));S_(S,c)=S2_L1##W##_c22_##P;}while(0)
#define S2_L4_J0_EQ(S,W,P,Q,N) do{S_(S,br)=X_(S_(S,d0),S_(S,c));LC_(S,d0,S_(S,u22));}while(0)
#define S2_L4_J0_NE(S,W,P,Q,N) do{LC_(S,d0,S_(S,u22));}while(0)
#define S2_L4_J1_VEC1(S,W,P,Q,N) do{S2_T0=X_(S_(S,d1),S_(S,c));LC_(S,d1,S_(S,u23));S_(S,br)=A_(S2_T0,S_(S,br));}while(0)
#define S2_L4_J1_VEC0(S,W,P,Q,N) do{S2_T0=X_(S_(S,d1),S_(S,c));LC_(S,d1,S_(S,u23));S_(S,br)=O_(S2_T0,S_(S,br));}while(0)
#define S2_L4_J1_CEQ(S,W,P,Q,N) do{S_(S,br)=X_(S_(S,d1),S_(S,c));LC_(S,d1,S_(S,u23));}while(0)
#define S2_L4_J1_CNE(S,W,P,Q,N) do{LC_(S,d1,S_(S,u23));}while(0)
#define S2_L4_FIX0_V1(S,DJ,UJ) do{S2_T0=X_(S_(S,DJ),S_(S,c));LC_(S,DJ,S_(S,UJ));S_(S,fail)=O_(S_(S,fail),XN_(S2_T0,S_(S,br)));}while(0)
#define S2_L4_FIX0_V0(S,DJ,UJ) do{S2_T0=X_(S_(S,DJ),S_(S,c));LC_(S,DJ,S_(S,UJ));S_(S,fail)=O_(S_(S,fail),X_(S2_T0,S_(S,br)));}while(0)
#define S2_L4_FIX0_CR0(S,DJ,UJ) do{S_(S,fail)=O_(S_(S,fail),X_(S_(S,DJ),S_(S,c)));S_(S,c)=A_(S_(S,UJ),S_(S,c));}while(0)
#define S2_L4_FIX0_CR1(S,DJ,UJ) do{S_(S,fail)=O_(S_(S,fail),XN_(S_(S,DJ),S_(S,c)));S_(S,c)=O_(S_(S,UJ),S_(S,c));}while(0)
#define S2_L4_J34_V11(S,W,P,Q,N) do{J34P_(S,W,N);S2_T2=O_(S2_T0,S_(S,br));S_(S,fail)=O_(S_(S,fail),XN_(S2_T2,S2_T1));}while(0)
#define S2_L4_J34_V10(S,W,P,Q,N) do{J34P_(S,W,N);S2_T2=O_(S2_T0,S_(S,br));S_(S,fail)=O_(S_(S,fail),X_(S2_T2,S2_T1));S_(S,br)=S2_T1;}while(0)
#define S2_L4_J34_V01(S,W,P,Q,N) do{J34P_(S,W,N);S2_T2=A_(S2_T0,S_(S,br));S_(S,fail)=O_(S_(S,fail),X_(S2_T2,S2_T1));S_(S,br)=S2_T1;}while(0)
#define S2_L4_J34_V00(S,W,P,Q,N) do{J34P_(S,W,N);S2_T2=A_(S2_T0,S_(S,br));S_(S,fail)=O_(S_(S,fail),XN_(S2_T2,S2_T1));}while(0)
#define S2_L4_J34_CEQ_CH41(S,W,P,Q,N) do{LC_(S,d3,S2_W##W##_pu25##N);S_(S,fail)=O_(S_(S,fail),X_(S_(S,d4),S_(S,c)));S_(S,c)=A_(S_(S,u26),S_(S,c));}while(0)
#define S2_L4_J34_CEQ_CH40(S,W,P,Q,N) do{LC_(S,d3,S2_W##W##_pu25##N);S_(S,fail)=O_(S_(S,fail),XN_(S_(S,d4),S_(S,c)));S_(S,c)=O_(S_(S,u26),S_(S,c));}while(0)
#define S2_L4_J34_CNE_EQ(S,W,P,Q,N) do{J34P_(S,W,N);S_(S,fail)=O_(S_(S,fail),X_(S2_T0,S2_T1));S_(S,br)=S2_T1;}while(0)
#define S2_L4_J34_CNE_NE(S,W,P,Q,N) do{J34P_(S,W,N);S_(S,fail)=O_(S_(S,fail),XN_(S2_T0,S2_T1));}while(0)
#define S2_L4_J7_V1(S,W,P,Q,N) do{S2_T0=X_(S_(S,d7),S_(S,c));S_(S,hit)=N_(O_(S_(S,fail),XN_(S2_T0,S_(S,br))));}while(0)
#define S2_L4_J7_V0(S,W,P,Q,N) do{S2_T0=X_(S_(S,d7),S_(S,c));S_(S,hit)=N_(O_(S_(S,fail),X_(S2_T0,S_(S,br))));}while(0)
#define S2_L4_J7_CR0(S,W,P,Q,N) do{S_(S,hit)=N_(O_(S_(S,fail),X_(S_(S,d7),S_(S,c))));}while(0)
#define S2_L4_J7_CR1(S,W,P,Q,N) do{S_(S,hit)=N_(O_(S_(S,fail),XN_(S_(S,d7),S_(S,c))));}while(0)
#define S2_EVAL_L234_BODY(DO_PAIR,DO_ALL,DO_F) do{S2_SC_R11=(u1)((S2_ARG_RLO22>>11u)&1u);S2_SC_R12=(u1)((S2_ARG_RLO22>>12u)&1u);S2_SC_R13=(u1)((S2_ARG_RLO22>>13u)&1u); \
 S2_SC_R14=(u1)((S2_ARG_RLO22>>14u)&1u);S2_SC_R15=(u1)((S2_ARG_RLO22>>15u)&1u);S2_SC_R16=(u1)((S2_ARG_RLO22>>16u)&1u);S2_SC_R17=(u1)((S2_ARG_RLO22>>17u)&1u); \
 if(!S2_SC_R14){DO_PAIR(S2_R14_0_INIT);if(!S2_SC_R15){DO_PAIR(S2_R15_C0_0);if(!S2_SC_R16){DO_PAIR(S2_R16_C0_0);if(S2_SC_R17){DO_PAIR(S2_R17_C0_1);}else{DO_PAIR(S2_R17_C0_0); \
 }}else{DO_PAIR(S2_R16_C0_1);if(S2_SC_R17){DO_ALL(S2_R17_VEC_1);}else{DO_ALL(S2_R17_VEC_0);}}}else{DO_PAIR(S2_R15_C0_1);if(S2_SC_R16){DO_ALL(S2_R16_VEC_1);}else{DO_ALL(S2_R16_VEC_0); \
 }if(S2_SC_R17){DO_ALL(S2_R17_VEC_1);}else{DO_ALL(S2_R17_VEC_0);}}}else{DO_PAIR(S2_R14_1_INIT);if(S2_SC_R15){DO_PAIR(S2_R15_C1_1);if(S2_SC_R16){DO_PAIR(S2_R16_C1_1); \
 if(S2_SC_R17){DO_PAIR(S2_R17_C1_1);}else{DO_PAIR(S2_R17_C1_0);}}else{DO_PAIR(S2_R16_C1_0);if(S2_SC_R17){DO_ALL(S2_R17_VEC_1);}else{DO_ALL(S2_R17_VEC_0);}}}else{DO_PAIR(S2_R15_C1_0); \
 if(S2_SC_R16){DO_ALL(S2_R16_VEC_1);}else{DO_ALL(S2_R16_VEC_0);}if(S2_SC_R17){DO_ALL(S2_R17_VEC_1);}else{DO_ALL(S2_R17_VEC_0);}}}DO_ALL(S2_L2_U22_U13);if(S2_SC_R11){DO_ALL(S2_R11_1); \
 }else{DO_ALL(S2_R11_0);}if(S2_SC_R12){DO_ALL(S2_R12_1);}else{DO_ALL(S2_R12_0);}if(S2_SC_R13){DO_ALL(S2_R13_1);}else{DO_ALL(S2_R13_0);}DO_ALL(S2_L3_PREP);S2_SC_BRST=(u8)S2_ARG_B22; \
 S2_SC_CH0=(u1)(S2_ARG_CHIP&1u);S2_SC_CH1=(u1)((S2_ARG_CHIP>>1u)&1u);S2_SC_CH2=(u1)((S2_ARG_CHIP>>2u)&1u);S2_SC_CH3=(u1)((S2_ARG_CHIP>>3u)&1u);S2_SC_CH4=(u1)((S2_ARG_CHIP>>4u)&1u); \
 S2_SC_CH5=(u1)((S2_ARG_CHIP>>5u)&1u);S2_SC_CH6=(u1)((S2_ARG_CHIP>>6u)&1u);S2_SC_CH7=(u1)((S2_ARG_CHIP>>7u)&1u);if((u8)S2_SC_CH0==S2_SC_BRST){DO_ALL(S2_L4_J0_EQ);S2_SC_BRST=2u; \
 }else{DO_ALL(S2_L4_J0_NE);}if(S2_SC_BRST==2u){if(S2_SC_CH1){DO_ALL(S2_L4_J1_VEC1);}else{DO_ALL(S2_L4_J1_VEC0);}}else{if((u8)S2_SC_CH1==S2_SC_BRST){DO_ALL(S2_L4_J1_CEQ);S2_SC_BRST=2u; \
 }else{DO_ALL(S2_L4_J1_CNE);}}L4F_(DO_F,S2_SC_CH2,d2,u24);if(S2_SC_BRST==2u){if(S2_SC_CH3){if(S2_SC_CH4){DO_ALL(S2_L4_J34_V11);S2_SC_BRST=0u;}else{DO_ALL(S2_L4_J34_V10); \
 }}else{if(S2_SC_CH4){DO_ALL(S2_L4_J34_V01);}else{DO_ALL(S2_L4_J34_V00);S2_SC_BRST=1u;}}}else{if((u8)S2_SC_CH3==S2_SC_BRST){if(S2_SC_CH4){DO_ALL(S2_L4_J34_CEQ_CH41);S2_SC_BRST=0u; \
 }else{DO_ALL(S2_L4_J34_CEQ_CH40);S2_SC_BRST=1u;}}else{if((u8)S2_SC_CH4==S2_SC_BRST){DO_ALL(S2_L4_J34_CNE_EQ);S2_SC_BRST=2u;}else{DO_ALL(S2_L4_J34_CNE_NE);}}}L4F_(DO_F,S2_SC_CH5,d5,u27); \
 L4F_(DO_F,S2_SC_CH6,d6,u28);if(S2_SC_BRST==2u){if(S2_SC_CH7){DO_ALL(S2_L4_J7_V1);}else{DO_ALL(S2_L4_J7_V0);}}else{if((u8)S2_SC_CH7==S2_SC_BRST){DO_ALL(S2_L4_J7_CR0); \
 }else{DO_ALL(S2_L4_J7_CR1);}}}while(0)
#define S2_DO_PW01(M) do{M(0,1);M(2,3);}while(0)
#define S2_DO_PW2(M) do{M(4,5);}while(0)
#define S2_DO_PALL(M) do{M(0,1);M(2,3);M(4,5);}while(0)
#define S2_DO_4S01(M) do{M(0,0,0,0,);M(1,0,1,0,n);M(2,1,0,1,);M(3,1,1,1,n);}while(0)
#define S2_DO_2S2(M) do{M(4,0,0,2,);M(5,0,1,2,n);}while(0)
#define S2_DO_6S(M) do{M(0,0,0,0,);M(1,0,1,0,n);M(2,1,0,1,);M(3,1,1,1,n);M(4,0,0,2,);M(5,0,1,2,n);}while(0)
ALWAYS_INLINE void s2_eval_l234_6s(void){S2_EVAL_L234_BODY(S2_DO_PALL,S2_DO_6S,DF6_);}
ALWAYS_INLINE void s2_eval_l234_w01_4s(void){S2_EVAL_L234_BODY(S2_DO_PW01,S2_DO_4S01,DF4_);}
ALWAYS_INLINE void s2_eval_l234_w2_2s(void){S2_EVAL_L234_BODY(S2_DO_PW2,S2_DO_2S2,DF2_);}
NOINLINE void s2_eval_3way_core(void){S2_T0=N_(S2_Z8);S2_T1=AN_(S2_T0,S2_Z9);S2_T2=AN_(S2_T1,S2_Z10);S2_T3=A_(S2_U8.v,S2_U9.v);S2_T4=A_(S2_T3,S2_U10.v);S2_T5=A_(S2_Z8,S2_Z9);
S2_T6=A_(S2_T5,S2_Z10);S2_C11_1=X_(X_(S2_C11_0,S2_T6),S2_T4);S2_SC_GE100=(((u16)(S2_ARG_R0&0x7ffu))>=0x100u)?1u:0u;if(S2_SC_GE100){S2_C11_2=X_(S2_C11_0,S2_T2);}
else{S2_C11_2=XN_(S2_C11_0,S2_T2);}W0_(u18)=X_(X_(S2_U3.v,S2_U7.v),S2_Z0);W0_(u19)=X_(X_(S2_U4.v,S2_U8.v),S2_Z1);W0_(u20)=X_(X_(S2_U5.v,S2_U9.v),S2_Z2);
W0_(u21)=X_(X_(S2_U10.v,S2_U6.v),S2_Z3);S2_T7=X_(S2_U7.v,S2_Z4);S2_T8=X_(S2_U8.v,S2_Z5);S2_T9=X_(S2_U9.v,S2_Z6);W0_(pu25)=X_(S2_U10.v,S2_Z7);W0_(pu25n)=N_(W0_(pu25));
W0_(pu22)=X_(S2_U1.v,W0_(u18));W0_(pu23)=X_(W0_(u19),S2_U2.v);W0_(pu24)=X_(W0_(u20),S2_U3.v);W0_(pu22_t74)=X_(W0_(pu22),S2_T7);W0_(pu23_t85)=X_(W0_(pu23),S2_T8);
W0_(pu24_t96)=X_(W0_(pu24),S2_T9);W0_(pc18)=X_(X_(X_(W0_(u18),W0_(u21)),S2_U4.v),W0_(pu25));W0_(pz14)=X_(S2_U0.v,W0_(u21));S2_T10=X_(S2_U8.v,W0_(pu25));
W0_(d0b)=X_(X_(W0_(u18),S2_T10),W0_(pu22));W0_(pe25)=X_(X_(W0_(pu25),S2_U0.v),S2_Z4);W0_(u18_t85_u1)=X_(X_(W0_(u18),S2_T8),S2_U1.v);W0_(u19_t96_u2)=X_(X_(W0_(u19),S2_T9),S2_U2.v);
W0_(u20_u3)=X_(W0_(u20),S2_U3.v);W0_(u18_u4)=X_(W0_(u18),S2_U4.v);S2_T11=X_(S2_T7,S2_Z8);S2_T12=X_(S2_T8,S2_Z9);W0_(pu15)=X_(S2_T11,S2_U5.v);W0_(pu16)=X_(S2_T12,S2_U6.v);
W0_(pu17)=X_(X_(S2_T9,S2_U7.v),S2_Z10);W0_(e23)=X_(X_(S2_T11,W0_(u19)),S2_U9.v);W0_(e24)=X_(X_(S2_T12,W0_(u20)),S2_U10.v);W1_(u19)=N_(W0_(u19));W1_(u20)=X_(W0_(u20),S2_U8.v);
W1_(u21)=X_(W0_(u21),S2_T3);W1_(pu23)=N_(W0_(pu23));W1_(pu24)=X_(W0_(pu24),S2_U8.v);W1_(pu25)=X_(W0_(pu25),S2_T3);W1_(pu25n)=N_(W1_(pu25));W1_(pz14)=X_(W0_(pz14),S2_T3);
W1_(d0b)=XN_(W0_(d0b),S2_T3);W1_(pe25)=X_(W0_(pe25),S2_T3);W1_(u18_t85_u1)=N_(W0_(u18_t85_u1));W1_(u19_t96_u2)=XN_(W0_(u19_t96_u2),S2_U8.v);W1_(u20_u3)=X_(W0_(u20_u3),S2_U8.v);
W1_(pu15)=N_(W0_(pu15));W1_(pu16)=XN_(W0_(pu16),S2_Z8);W1_(pu17)=X_(X_(W0_(pu17),S2_U8.v),S2_T5);W1_(e23)=X_(W0_(e23),S2_U8.v);S2_T13=X_(S2_U8.v,S2_Z8);
W1_(e24)=XN_(X_(W0_(e24),S2_T13),S2_T3);S2_W2_pu15=W1_(pu15);S2_W2_pu16=X_(W0_(pu16),S2_T0);S2_W2_pu17=X_(W0_(pu17),S2_T1);S2_W2_e23=N_(W0_(e23));S2_W2_e24=X_(W0_(e24),S2_T0);
S2_SC_R18_0=(u8)((S2_ARG_R0>>18u)&0xfu);S2_ARG_R18=S2_SC_R18_0;s2_l1_fused_01();s2_prep_w01_streams();if(S2_SC_GE100){s2_prep_w2_streams_reuse();S2_ARG_RLO22=S2_ARG_R0;
S2_ARG_B22=S2_ARG_B22_0;s2_eval_l234_6s();}else{S2_ARG_RLO22=S2_ARG_R0;S2_ARG_B22=S2_ARG_B22_0;s2_eval_l234_w01_4s();S2_SC_R18_2=(u8)((S2_ARG_R2>>18u)&0xfu);if(S2_SC_R18_0==S2_SC_R18_2){
s2_prep_w2_streams_reuse();}else{S2_ARG_R18=S2_SC_R18_2;s2_l1_single_w2();s2_prep_w2_streams_fresh();}S2_ARG_RLO22=S2_ARG_R2;S2_ARG_B22=S2_ARG_B22_2;s2_eval_l234_w2_2s();}}
NOINLINE void stage2_eval_3way_u252_leanbase(void){S2_SC_CN2=S2_IN_CN2;S2_SC_CN2LO=S2_SC_CN2&0x3fffffu;S2_ARG_R0=(S2_SC_CN2-S2_T0_G0)&0x3fffffu;S2_ARG_R2=(S2_SC_CN2-S2_T2_G0)&0x3fffffu;
S2_ARG_B22_0=(S2_SC_CN2LO<S2_T0_G0)?1u:0u;S2_ARG_B22_2=(S2_SC_CN2LO<S2_T2_G0)?1u:0u;S2_ARG_CHIP=(u16)(((S2_SC_CN2-0x00400000u)>>22u)&0x3ffu);S2_SC_R0LO=(u16)(S2_ARG_R0&0x7ffu);
S2_OUT_R0_G0=S2_ARG_R0;S2_OUT_R2_G0=S2_ARG_R2;s2_compute_unet();if((S2_SC_R0LO>=4u)&&(S2_SC_R0LO<0x100u||S2_SC_R0LO>=0x104u)){S2_ARG_RLO=S2_SC_R0LO;s2_compute_znet();s2_apply_masked_sub4();
s2_eval_3way_core();S2_HIT0_0.v=S2_S0_hit;S2_HIT0_1.v=S2_S1_hit;S2_HIT1_0.v=S2_S2_hit;S2_HIT1_1.v=S2_S3_hit;S2_HIT2_0.v=S2_S4_hit;S2_HIT2_1.v=S2_S5_hit;}else{S2_ARG_RLO=S2_SC_R0LO;
s2_compute_znet();s2_eval_3way_core();S2_FB_H0_0=S2_S0_hit;S2_FB_H0_1=S2_S1_hit;S2_FB_H1_0=S2_S2_hit;S2_FB_H1_1=S2_S3_hit;S2_FB_H2_0=S2_S4_hit;S2_FB_H2_1=S2_S5_hit;
S2_ARG_R0=(S2_SC_CN2-S2_T0_G1)&0x3fffffu;S2_ARG_R2=(S2_SC_CN2-S2_T2_G1)&0x3fffffu;S2_ARG_B22_0=(S2_SC_CN2LO<S2_T0_G1)?1u:0u;S2_ARG_B22_2=(S2_SC_CN2LO<S2_T2_G1)?1u:0u;
S2_ARG_RLO=(u16)(S2_ARG_R0&0x7ffu);s2_compute_znet();s2_eval_3way_core();S2_T0=K4_MF1.v;S2_HIT0_0.v=O_(AN_(S2_FB_H0_0,S2_T0),A_(S2_S0_hit,S2_T0));
S2_HIT0_1.v=O_(AN_(S2_FB_H0_1,S2_T0),A_(S2_S1_hit,S2_T0));S2_HIT1_0.v=O_(AN_(S2_FB_H1_0,S2_T0),A_(S2_S2_hit,S2_T0));S2_HIT1_1.v=O_(AN_(S2_FB_H1_1,S2_T0),A_(S2_S3_hit,S2_T0));
S2_HIT2_0.v=O_(AN_(S2_FB_H2_0,S2_T0),A_(S2_S4_hit,S2_T0));S2_HIT2_1.v=O_(AN_(S2_FB_H2_1,S2_T0),A_(S2_S5_hit,S2_T0));}S2_HIT0_0.w3&=S2_PAD_MASK_W3;S2_HIT0_1.w3&=S2_PAD_MASK_W3;
S2_HIT1_0.w3&=S2_PAD_MASK_W3;S2_HIT1_1.w3&=S2_PAD_MASK_W3;S2_HIT2_0.w3&=S2_PAD_MASK_W3;S2_HIT2_1.w3&=S2_PAD_MASK_W3;}
/* 4-coset Gray-code subtractors:C0(-0x847f5d)->C1(+0x40)->C3(+0x200)->C2(-0x40)*/
ALWAYS_INLINE void s15_sub_f0_256(void){u256_v b,x;
#define SUB_K1(I) x=BP_XV_##I.v;S15_Y##I.v=vxn(x,b);b=vd(vn(x),b)
#define SUB_K0(I) x=BP_XV_##I.v;S15_Y##I.v=vx(x,b);b=va(vn(x),b)
x=BP_XV_0.v;S15_Y0.v=vn(x);b=vn(x);SUB_K0(1);SUB_K1(2);SUB_K1(3);SUB_K1(4);SUB_K0(5);SUB_K1(6);SUB_K0(7);SUB_K1(8);SUB_K1(9);SUB_K1(10);SUB_K1(11);SUB_K1(12);SUB_K1(13);SUB_K1(14);
SUB_K0(15);SUB_K0(16);SUB_K0(17);SUB_K1(18);SUB_K0(19);SUB_K0(20);SUB_K0(21);SUB_K0(22);SUB_K1(23);S15_Y24.v=vx(BP_XV_24.v,b);}
#undef SUB_K1
#undef SUB_K0
ALWAYS_INLINE void s15_add_p64_256(void){u256_v c=S15_Y6.v,x;S15_Y6.v=vn(c);
#define HA_P(I) x=S15_Y##I.v;S15_Y##I.v=vx(x,c);c=va(x,c)
HA_P(7);HA_P(8);HA_P(9);HA_P(10);HA_P(11);HA_P(12);HA_P(13);HA_P(14);HA_P(15);HA_P(16);HA_P(17);HA_P(18);HA_P(19);HA_P(20);HA_P(21);HA_P(22);HA_P(23);S15_Y24.v=vx(S15_Y24.v,c);}
#undef HA_P
ALWAYS_INLINE void s15_add_p512_256(void){u256_v c=S15_Y9.v,x;S15_Y9.v=vn(c);
#define HA_Q(I) x=S15_Y##I.v;S15_Y##I.v=vx(x,c);c=va(x,c)
HA_Q(10);HA_Q(11);HA_Q(12);HA_Q(13);HA_Q(14);HA_Q(15);HA_Q(16);HA_Q(17);HA_Q(18);HA_Q(19);HA_Q(20);HA_Q(21);HA_Q(22);HA_Q(23);S15_Y24.v=vx(S15_Y24.v,c);}
#undef HA_Q
ALWAYS_INLINE void s15_sub_m64_256(void){u256_v b=vn(S15_Y6.v),x;S15_Y6.v=b;
#define HB_M(I) x=S15_Y##I.v;S15_Y##I.v=vx(x,b);b=va(vn(x),b)
HB_M(7);HB_M(8);HB_M(9);HB_M(10);HB_M(11);HB_M(12);HB_M(13);HB_M(14);HB_M(15);HB_M(16);HB_M(17);HB_M(18);HB_M(19);HB_M(20);HB_M(21);HB_M(22);HB_M(23);S15_Y24.v=vx(S15_Y24.v,b);}
#undef HB_M
/* R18+S18_E_MASK 1-word filter&post-R18 verified pair test */
ALWAYS_INLINE u1 r18_s18_ok(u32 w18){u32 t1L=R18_T1B_L+w18,a18L=t1L+R18_T2_L,e18L=S17L_3+t1L;if((e18L&0x01153a43u)!=0x00140040u){return 0u;}
u32 t1R=R18_T1B_R+w18,a18R=t1R+R18_T2_R,e18R=S17R_3+t1R;if((a18R-a18L)!=0x80000000u||e18R!=e18L){return 0u;}u32 s19_t1L=S17L_6+S1(e18L)+ch32(e18L,S17L_4,S17L_5)+0x240ca1ccu;
u32 s19_t2L=S0(a18L)+maj32(a18L,S17L_0,S17L_1);u32 s19_t1R=S17R_6+S1(e18R)+ch32(e18R,S17R_4,S17R_5)+0x240ca1ccu;u32 s19_t2R=S0(a18R)+maj32(a18R,S17R_0,S17R_1);
u32 a19L=s19_t1L+s19_t2L,e19L=S17L_2+s19_t1L;u32 a19R=s19_t1R+s19_t2R,e19R=S17R_2+s19_t1R;return(u1)(a1((u1)(a19L==a19R),(u1)((e19R-e19L)==0xfff00040u)));}
NOINLINE int test_verified_good_pair(void){load_cv_slot(TV_CVTAG);load_cv_b0(TV_CVTAG);TV_CV0=CV_CUR.cv0;TV_CV1=CV_CUR.cv1;TV_CV2=CV_CUR.cv2;TV_CV3=CV_B0_CUR.cv3;
TV_CV4=CV_CUR.cv4;TV_CV5=CV_CUR.cv5;TV_CV6=CV_B0_CUR.cv6;TV_CV7=CV_B0_CUR.cv7;TV_E0=TV_A0+CV_CUR.ce0;TV_E1=TV_A1+TV_CV2-S0(TV_A0)-maj32(TV_A0,TV_CV0,TV_CV1);
TV_E2=TV_A2+TV_CV1-S0(TV_A1)-maj32(TV_A1,TV_A0,TV_CV0);TV_E3=TV_A3+TV_CV0-S0(TV_A2)-maj32(TV_A2,TV_A1,TV_A0);TV_M0=TV_E0-TV_CV3-TV_CV7-S1(TV_CV4)-ch32(TV_CV4,TV_CV5,TV_CV6)-0x428a2f98u;
TV_M1=TV_E1-TV_CV2-TV_CV6-S1(TV_E0)-ch32(TV_E0,TV_CV4,TV_CV5)-0x71374491u;TV_M2=TV_E2-TV_CV1-TV_CV5-S1(TV_E1)-ch32(TV_E1,TV_E0,TV_CV4)-0xb5c0fbcfu;
TV_M3=TV_E3-TV_CV0-TV_CV4-S1(TV_E2)-ch32(TV_E2,TV_E1,TV_E0)-0xe9b5dba5u;TV_M4=TV_E4-TV_A0-TV_E0-S1(TV_E3)-ch32(TV_E3,TV_E2,TV_E1)-0x3956c25bu;
TV_M5=TV_E5-TV_A1-TV_E1-S1(TV_E4)-ch32(TV_E4,TV_E3,TV_E2)-0x59f111f1u;TV_M6=TV_E6-TV_A2-TV_E2-S1(TV_E5)-ch32(TV_E5,TV_E4,TV_E3)-0x923f82a4u;
TV_M7=TV_E7-TV_A3-TV_E3-S1(TV_E6)-ch32(TV_E6,TV_E5,TV_E4)-0xab1c5ed5u;TV_M9=CORE_E9-CORE_A5-TV_E5-S1(CORE_E8)-ch32(CORE_E8,TV_E7,TV_E6)-0x12835b01u;
TV_M10=CORE_E10-CORE_A6-TV_E6-S1(CORE_E9)-ch32(CORE_E9,CORE_E8,TV_E7)-0x243185beu;TV_CVW=u256_mk4(pk2(TV_CV0,TV_CV1),pk2(TV_CV2,TV_CV3),pk2(TV_CV4,TV_CV5),pk2(TV_CV6,TV_CV7));
TV_M07=u256_mk4(pk2(TV_M0,TV_M1),pk2(TV_M2,TV_M3),pk2(TV_M4,TV_M5),pk2(TV_M6,TV_M7));TV_MX8=u256_mk4(pk2(TV_M8,TV_M9),pk2(TV_M10,TV_M11),pk2(CORE_W12,CORE_W13),pk2(CORE_W14,CORE_W15));
TV_MY8=u256_mk4(pk2(TV_M8+0x80000000u,TV_M9+0xef002000u),pk2(TV_M10+0x80000000u,TV_M11+0xebfbcaa8u),pk2(CORE_W12+0xffdfb000u,CORE_W13),pk2(CORE_W14,CORE_W15));
C39_VER_CVW=TV_CVW;C39_VER_M07=TV_M07;C39_VER_M815=TV_MX8;compress39_ver_reg();TV_DX=C39_VER_OUT;C39_VER_CVW=TV_CVW;C39_VER_M07=TV_M07;C39_VER_M815=TV_MY8;compress39_ver_reg();
TV_DY=C39_VER_OUT;TV_HIT=(u1)(a1(a1((u1)(TV_DX.w0==TV_DY.w0),(u1)(TV_DX.w1==TV_DY.w1)),a1((u1)(TV_DX.w2==TV_DY.w2),(u1)(TV_DX.w3==TV_DY.w3))));if(TV_HIT){
OUTBUF_0=CV_B0_CUR.b0_lo;OUTBUF_1=CV_B0_CUR.b0_hi;OUTBUF_2=TV_M07;OUTBUF_3=TV_MX8;OUTBUF_4=CV_B0_CUR.b0_lo;OUTBUF_5=CV_B0_CUR.b0_hi;OUTBUF_6=TV_M07;OUTBUF_7=TV_MY8;return FOUND;}return 0;}
ALWAYS_INLINE u8 ch8(u8 x,u8 y,u8 z){return xor8(and8(x,y),and8((u8)(~x),z));}ALWAYS_INLINE u8 maj8(u8 x,u8 y,u8 z){return xor8(xor8(and8(x,y),and8(x,z)),and8(y,z));}
ALWAYS_INLINE u16 ch16(u16 x,u16 y,u16 z){return xor16(and16(x,y),and16((u16)(~x),z));}ALWAYS_INLINE u16 maj16(u16 x,u16 y,u16 z){return xor16(xor16(and16(x,y),and16(x,z)),and16(y,z));}
ALWAYS_INLINE u1 s3_pfx4_ok(u8 e7_lo){u8 a3=sub8(e7_lo,(u8)E7_BASE);u8 e6=add8(sub8((u8)C_E6_BASE,maj8((u8)CORE_A5,(u8)CORE_A4,a3)),(u8)S3_A2);
u8 df=sub8(maj8((u8)CORE_A4,a3,(u8)S3_A2),ch8((u8)CORE_E8,e7_lo,e6));return(u1)(and8(xor8(df,(u8)S3_FIB),0xfu)==0u);}
ALWAYS_INLINE u1 s3_pfx10_ok(u16 e7_lo){u16 a3=sub16(e7_lo,(u16)E7_BASE);u16 e6=add16(sub16((u16)C_E6_BASE,maj16((u16)CORE_A5,(u16)CORE_A4,a3)),(u16)S3_A2);
u16 df=sub16(maj16((u16)CORE_A4,a3,(u16)S3_A2),ch16((u16)CORE_E8,e7_lo,e6));return(u1)(and16(xor16(df,(u16)S3_FIB),0x3ffu)==0u);}
ALWAYS_INLINE u1 s3_pfx_ok(u32 e7,u32 mask){u32 a3=e7-E7_BASE;u32 e6=C_E6_BASE-maj32(CORE_A5,CORE_A4,a3)+S3_A2;return(u1)((((maj32(CORE_A4,a3,S3_A2)-ch32(CORE_E8,e7,e6))^S3_FIB)&mask)==0u);}
NOINLINE int stage3_check_y(void){S3_KAP=S3_CN2-(s0(S3_Y)-S3_Y);S3_A2=S3_Y-S3_CW2;u32 hi_off=((S3_KAP>>30u)&1u)?0x61b4u:0x81b4u;u32 hi_base=(((S3_KAP>>16u)+hi_off)&0xffffu)<<16u;
u1 b4=(u1)((S3_KAP>>4u)&1u),b8=(u1)((S3_KAP>>8u)&1u);S3_BASE=hi_base|(0xca0au-select32(b8,0x100u,0u)-select32(b4,3u,0u));S3_D0_3=select32(b4,7u,3u);S3_BEST_TR=0u;
#define S3_INC_NODE do{if(CNT_S3_NODE>=CAP_S3_NODE){return CAP_ABORT;}CNT_S3_NODE++;}while(0)
for(S3_I0=0u;S3_I0<4u;S3_I0++){u8 d0_8=select8((u1)(S3_I0==3u),(u8)S3_D0_3,S3_I0);if(!s3_pfx4_ok(add8((u8)S3_BASE,d0_8))){continue;}S3_E0=S3_BASE+(u32)d0_8;for(S3_I4=0u;S3_I4<2u;S3_I4++){
if(CNT_S3_L1>=CAP_S3_L1){return CAP_ABORT;}CNT_S3_L1++;u16 e4_16=add16((u16)S3_E0,select16((u1)S3_I4,0x10u,0u));if(!s3_pfx10_ok(e4_16)){continue;}S3_E4=S3_E0+select32((u1)S3_I4,0x10u,0u);
for(S3_I10=0u;S3_I10<2u;S3_I10++){S3_E10=S3_E4+select32((u1)S3_I10,0x400u,0u);S3_INC_NODE;if(!s3_pfx_ok(S3_E10,0x7ffffu)){continue;}for(S3_I19=0u;S3_I19<2u;S3_I19++){
S3_E19=S3_E10+select32((u1)S3_I19,0x00080000u,0u);S3_INC_NODE;if(!s3_pfx_ok(S3_E19,0x1fffffu)){continue;}for(S3_I21=0u;S3_I21<2u;S3_I21++){S3_E21=S3_E19+select32((u1)S3_I21,0x00200000u,0u);
S3_INC_NODE;if(!s3_pfx_ok(S3_E21,0x07ffffffu)){continue;}for(S3_I27=0u;S3_I27<2u;S3_I27++){S3_E27=S3_E21+select32((u1)S3_I27,0x08000000u,0u);
S3_INC_NODE;if(!s3_pfx_ok(S3_E27,0x3fffffffu)){continue;}for(S3_I30=0u;S3_I30<2u;S3_I30++){S3_INC_NODE;S3_E7=S3_E27+select32((u1)S3_I30,0x40000000u,0u);S3_A3=S3_E7-E7_BASE;
S3_E6=C_E6_BASE-maj32(CORE_A5,CORE_A4,S3_A3)+S3_A2;if((((S3_E6^S3_E7)>>31u)&1u)!=0u){continue;}if((maj32(CORE_A4,S3_A3,S3_A2)-ch32(CORE_E8,S3_E7,S3_E6))!=S3_FIB){continue;}
if(CNT_S3_F8>=CAP_S3_F8){return CAP_ABORT;}CNT_S3_F8++;S3_E4V=S3_A0S+CORE_A4-S0(S3_A3)-maj32(S3_A3,S3_A2,S3_A1);S3_E5V=S3_A1+CORE_A5-S0(CORE_A4)-maj32(CORE_A4,S3_A3,S3_A2);
S3_W8=CORE_E8-CORE_A4-S3_E4V-S1(S3_E7)-ch32(S3_E7,S3_E6,S3_E5V)-0xd807aa98u;if(!f8_ok(S3_W8)){continue;}S3_W11=C_W11-S3_E7;u8 tr=f11_tier(S3_W11);if(S3_BEST_TR==0u||tr<S3_BEST_TR){
S3_BEST_TR=tr;S3_B_E7=S3_E7;S3_B_A3=S3_A3;S3_B_E6=S3_E6;S3_B_E4=S3_E4V;S3_B_E5=S3_E5V;S3_B_W8=S3_W8;S3_B_W11=S3_W11;if(S3_BEST_TR==1u){goto s3_emit;}}}}}}}}}
s3_emit:
#undef S3_INC_NODE
if(S3_BEST_TR!=0u){if(S3_BEST_TR==1u){if(CNT_G1>=CAP_G1){return CAP_ABORT;}CNT_G1++;}else if(S3_BEST_TR==2u){if(CNT_G2>=CAP_G2){return CAP_ABORT;}CNT_G2++;}else{
if(CNT_G3>=CAP_G3){return CAP_ABORT;}CNT_G3++;}set_cv_done(S3_CVTAG);HTC_DONE=1u;load_cv_slot(S3_CVTAG);u32 e0=S3_A0S+CV_CUR.ce0;
u32 e1=S3_A1+CV_CUR.cv2-S0(S3_A0S)-maj32(S3_A0S,CV_CUR.cv0,CV_CUR.cv1);u32 e2=S3_A2+CV_CUR.cv1-S0(S3_A1)-maj32(S3_A1,S3_A0S,CV_CUR.cv0);
u32 e3=S3_B_A3+CV_CUR.cv0-S0(S3_A2)-maj32(S3_A2,S3_A1,S3_A0S);u32 w3=e3-CV_CUR.cv0-CV_CUR.cv4-S1(e2)-ch32(e2,e1,e0)-0xe9b5dba5u;u32 w18=s1(CORE_G16)+S3_B_W11+s0(w3)+S3_Y;if(r18_s18_ok(w18)){
if(CNT_G_R18>=CAP_G_R18){return CAP_ABORT;}CNT_G_R18++;TV_CVTAG=S3_CVTAG;TV_A0=S3_A0S;TV_A1=S3_A1;TV_A2=S3_A2;TV_A3=S3_B_A3;TV_E4=S3_B_E4;TV_E5=S3_B_E5;TV_E6=S3_B_E6;TV_E7=S3_B_E7;
TV_M8=S3_B_W8;TV_M11=S3_B_W11;return test_verified_good_pair();}}return 0;}
#define SB_(i,b) SRY_B##i=(u1)((SRY_ULO>>b)&1u)
#define SZ_(i,b) SRY_Z##i=(u1)((SRY_ZLO>>b)&1u)
#define SR_(i,b) SRY_R##i=(u1)((r_lo22>>b)&1u)
#define SFA_(n,p) SRY_C##n=o1(a1(SRY_B##p,SRY_R##p),a1(SRY_C##p,x1(SRY_B##p,SRY_R##p)));SRY_Z##n=x1(x1(SRY_B##n,SRY_R##n),SRY_C##n)
ALWAYS_INLINE void scalar_reconstruct_y(u16 a2_lo,u32 r_lo22,u1 u14){SRY_ULO=and16(add16(a2_lo,(u16)(S3_CW2&0x7ffu)),0x7ffu);SRY_ZF=add16(SRY_ULO,(u16)(r_lo22&0x7ffu));
SRY_ZLO=and16(SRY_ZF,0x7ffu);SRY_C11=(u1)((SRY_ZF>>11u)&1u);SB_(0,0u);SB_(1,1u);SB_(2,2u);SB_(3,3u);SB_(4,4u);SB_(5,5u);SB_(6,6u);SB_(7,7u);SB_(8,8u);SB_(9,9u);SB_(10,10u);
SZ_(0,0u);SZ_(1,1u);SZ_(2,2u);SZ_(3,3u);SZ_(4,4u);SZ_(5,5u);SZ_(6,6u);SZ_(7,7u);SZ_(8,8u);SZ_(9,9u);SZ_(10,10u);SR_(11,11u);SR_(12,12u);SR_(13,13u);SR_(14,14u);SR_(15,15u);SR_(16,16u);
SR_(17,17u);SR_(18,18u);SR_(19,19u);SR_(20,20u);SR_(21,21u);SRY_B18=x1(x1(SRY_B3,SRY_B7),SRY_Z0);SRY_B19=x1(x1(SRY_B4,SRY_B8),SRY_Z1);SRY_B20=x1(x1(SRY_B5,SRY_B9),SRY_Z2);
SRY_B21=x1(x1(SRY_B6,SRY_B10),SRY_Z3);SRY_B14=u14;SRY_B25=x1(x1(SRY_B10,SRY_Z7),SRY_B14);SRY_Z18=x1(x1(SRY_B25,SRY_B4),SRY_B21);SRY_C18=x1(x1(SRY_Z18,SRY_B18),SRY_R18);SFA_(19,18);
SFA_(20,19);SFA_(21,20);SRY_B15=x1(x1(x1(SRY_B5,SRY_B7),x1(SRY_Z4,SRY_Z8)),SRY_Z19);SRY_B16=x1(x1(x1(SRY_B6,SRY_B8),x1(SRY_Z5,SRY_Z9)),SRY_Z20);
SRY_B17=x1(x1(x1(SRY_B7,SRY_B9),x1(SRY_Z6,SRY_Z10)),SRY_Z21);SRY_Z14=x1(x1(SRY_B21,SRY_B0),SRY_B17);SRY_C14=x1(x1(SRY_Z14,SRY_B14),SRY_R14);SFA_(15,14);SFA_(16,15);SFA_(17,16);
SRY_B22=x1(x1(SRY_B1,SRY_B18),SRY_Z15);SRY_B23=x1(x1(SRY_B2,SRY_B19),SRY_Z16);SRY_B24=x1(x1(SRY_B3,SRY_B20),SRY_Z17);SRY_B11=x1(x1(SRY_B22,SRY_B7),SRY_Z4);
SRY_B12=x1(x1(SRY_B23,SRY_B8),SRY_Z5);SRY_B13=x1(x1(SRY_B24,SRY_B9),SRY_Z6);SRY_Z11=x1(x1(SRY_B11,SRY_R11),SRY_C11);SFA_(12,11);SFA_(13,12);SRY_B26=x1(x1(SRY_B22,SRY_B5),SRY_Z19);
SRY_B27=x1(x1(SRY_B23,SRY_B6),SRY_Z20);SRY_B28=x1(x1(SRY_B24,SRY_B7),SRY_Z21);SRY_B29=x1(x1(SRY_B18,SRY_B14),SRY_Z11);SRY_B30=x1(x1(SRY_B19,SRY_B15),SRY_Z12);
SRY_B31=x1(x1(SRY_B20,SRY_B16),SRY_Z13);PACK8_SEQ(PK_Y0,SRY_B0,SRY_B1,SRY_B2,SRY_B3,SRY_B4,SRY_B5,SRY_B6,SRY_B7);
PACK8_SEQ(PK_Y1,SRY_B8,SRY_B9,SRY_B10,SRY_B11,SRY_B12,SRY_B13,SRY_B14,SRY_B15);PACK8_SEQ(PK_Y2,SRY_B16,SRY_B17,SRY_B18,SRY_B19,SRY_B20,SRY_B21,SRY_B22,SRY_B23);
PACK8_SEQ(PK_Y3,SRY_B24,SRY_B25,SRY_B26,SRY_B27,SRY_B28,SRY_B29,SRY_B30,SRY_B31);PK_H0=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));PK_H1=or16((u16)PK_Y2,(u16)((u16)PK_Y3<<8u));
SRY_OUT=(u32)PK_H0|((u32)PK_H1<<16u);}
#define PK_(q) pick16_b(q,S2S_L4B0,S2S_L4B1,S2S_L4B2,S2S_L4B3)
#define DRAIN_S2_Q16(W,SH) do{S2S_HQ=(u16)((S2S_HM>>(SH))&0xffffULL);if(S2S_HQ!=0u){S2S_QA0=(u16)((K4_A2_0.W>>(SH))&0xffffULL);S2S_QA1=(u16)((K4_A2_1.W>>(SH))&0xffffULL); \
 S2S_QA2=(u16)((K4_A2_2.W>>(SH))&0xffffULL);S2S_QA3=(u16)((K4_A2_3.W>>(SH))&0xffffULL);S2S_QA4=(u16)((K4_A2_4.W>>(SH))&0xffffULL);S2S_QA5=(u16)((K4_A2_5.W>>(SH))&0xffffULL); \
 S2S_QA6=(u16)((K4_A2_6.W>>(SH))&0xffffULL);S2S_QA7=(u16)((K4_A2_7.W>>(SH))&0xffffULL);S2S_QA10=(u16)((K4_A2_10.W>>(SH))&0xffffULL);S2S_QMF1=(u16)((K4_MF1.W>>(SH))&0xffffULL); \
 while(S2S_HQ!=0u){S2S_L4=ctz16(S2S_HQ);S2S_HQ=and16(S2S_HQ,sub16(S2S_HQ,1u));if(CNT_S2Y>=CAP_S2Y){return CAP_ABORT;}CNT_S2Y++;S2S_L4B0=(u1)(S2S_L4&1u);S2S_L4B1=(u1)((S2S_L4>>1u)&1u); \
 S2S_L4B2=(u1)((S2S_L4>>2u)&1u);S2S_L4B3=(u1)((S2S_L4>>3u)&1u);PACK8_SEQ(PK_Y0,PK_(S2S_QA0),PK_(S2S_QA1),PK_(S2S_QA2),PK_(S2S_QA3),PK_(S2S_QA4),PK_(S2S_QA5),PK_(S2S_QA6),PK_(S2S_QA7)); \
 PK_Y1=or8((u8)S2S_WAY1,(u8)((u8)PK_(S2S_QA10)<<2u));S2S_A2LO=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));S2S_F1=PK_(S2S_QMF1);SRY_RLO=select32(S2S_F1,S2S_RG1,S2S_RG0); \
 scalar_reconstruct_y(S2S_A2LO,SRY_RLO,S2S_U14);S2S_W10=S3_CN2CW2-s0(SRY_OUT);if(f10_ok(S2S_W10)){if(CNT_F10_HIT>=CAP_F10_HIT){return CAP_ABORT;}CNT_F10_HIT++;S3_Y=SRY_OUT; \
 S2S_RC=stage3_check_y();if(S2S_RC!=0||HTC_DONE){return S2S_RC;}}}}}while(0)
NOINLINE int process_s2_stream_v20(void){if(CNT_S2_STR>=CAP_S2_STR){return CAP_ABORT;}CNT_S2_STR++;if(S2S_HMASK.w0!=0ULL){if(CNT_S2_LIMB>=CAP_S2_LIMB){return CAP_ABORT;}
CNT_S2_LIMB++;S2S_HM=S2S_HMASK.w0;DRAIN_S2_Q16(w0,0u);DRAIN_S2_Q16(w0,16u);DRAIN_S2_Q16(w0,32u);DRAIN_S2_Q16(w0,48u);}if(S2S_HMASK.w1!=0ULL){if(CNT_S2_LIMB>=CAP_S2_LIMB){return CAP_ABORT;}
CNT_S2_LIMB++;S2S_HM=S2S_HMASK.w1;DRAIN_S2_Q16(w1,0u);DRAIN_S2_Q16(w1,16u);DRAIN_S2_Q16(w1,32u);DRAIN_S2_Q16(w1,48u);}if(S2S_HMASK.w2!=0ULL){if(CNT_S2_LIMB>=CAP_S2_LIMB){return CAP_ABORT;}
CNT_S2_LIMB++;S2S_HM=S2S_HMASK.w2;DRAIN_S2_Q16(w2,0u);DRAIN_S2_Q16(w2,16u);DRAIN_S2_Q16(w2,32u);DRAIN_S2_Q16(w2,48u);}if(S2S_HMASK.w3!=0ULL){if(CNT_S2_LIMB>=CAP_S2_LIMB){return CAP_ABORT;}
CNT_S2_LIMB++;S2S_HM=S2S_HMASK.w3;DRAIN_S2_Q16(w3,0u);DRAIN_S2_Q16(w3,16u);DRAIN_S2_Q16(w3,32u);DRAIN_S2_Q16(w3,48u);}return 0;}
#undef DRAIN_S2_Q16
#define U256_NZ_G(G) ((u1)(or64(or64((G).w0,(G).w1),or64((G).w2,(G).w3))!=0ULL))
#define CALL_S2P(HM,W1,U14,RG0,RG1) do{if(U256_NZ_G(HM)){S2S_HMASK.v=(HM).v;S2S_WAY1=(W1);S2S_U14=(U14);S2S_RG0=(RG0);S2S_RG1=(RG1);HTC_RC=process_s2_stream_v20(); \
 if(HTC_RC!=0||HTC_DONE){return HTC_RC;}}}while(0)
ALWAYS_INLINE u32 pat_wire_11a(u16 idx){u32 lane=(u32)(idx&0x7fu);u32 blk=(u32)((idx>>7u)&7u);u32 a31=(u32)((idx>>10u)&1u);
return 0x7ffc1c0fu|(blk<<4u)|((lane&7u)<<7u)|(((lane>>3u)&0xfu)<<14u)|(a31<<31u);}
/* True-claw handler:F9(W9)before load_cv_slot+6-stream 3-Way Stage-2 */
NOINLINE int handle_true_claw(void){if(CNT_S15_D19>=CAP_S15_D19){return CAP_ABORT;}CNT_S15_D19++;HTC_F0=DL_F0;
DL_CVSL=(u8)((DL_C0&1ULL)|((DL_C1&1ULL)<<1u)|((DL_C2&1ULL)<<2u)|((DL_C3&1ULL)<<3u));HTC_CVTAG=sub8(DL_CVACTM1,DL_CVSL);if(get_cv_done(HTC_CVTAG)){return 0;}
PACK8_SEQ(PK_Y0,(u1)(DL_A0&1ULL),(u1)(DL_A1&1ULL),(u1)(DL_A2&1ULL),(u1)(DL_A3&1ULL),(u1)(DL_A4&1ULL),(u1)(DL_A5&1ULL),(u1)(DL_A6&1ULL),(u1)(DL_A7&1ULL));PK_Y1=(u8)(DL_A8&1ULL);
PK_Y1=or8(PK_Y1,(u8)((u8)(DL_A9&1ULL)<<1u));PK_Y1=or8(PK_Y1,(u8)((u8)(DL_A10&1ULL)<<2u));HTC_A0IDX=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));HTC_A=pat_wire_11a(HTC_A0IDX);
HTC_W9=HTC_A-s0(RU5_U);if(!f9_ok(HTC_W9)){return 0;}load_cv_slot(HTC_CVTAG);HTC_A0S=CV_CUR.c9-HTC_A;HTC_E0S=HTC_A0S+CV_CUR.ce0;
HTC_S0A=S0(HTC_A0S);HTC_MJA=maj32(HTC_A0S,CV_CUR.cv0,CV_CUR.cv1);HTC_S1E=S1(HTC_E0S);HTC_CHE=ch32(HTC_E0S,CV_CUR.cv4,CV_CUR.cv5);HTC_XV=CV_CUR.cx0+HTC_S0A+HTC_MJA+HTC_S1E+HTC_CHE-HTC_A0S;
HTC_X32=HTC_XV-HTC_F0;HTC_DF32=(s0(RU5_U)-RU5_U)-HTC_X32;if((HTC_DF32&0x7fffffffu)!=0u){return 0;}if(CNT_CLAW>=CAP_CLAW){return CAP_ABORT;}CNT_CLAW++;HTC_DONE=0u;HTC_FIB=HTC_F0-HTC_DF32;
HTC_A1=RU5_U+CV_CUR.ch0+HTC_S0A+HTC_MJA+HTC_S1E+HTC_CHE;HTC_E1=CV_CUR.cv2+HTC_A1-HTC_S0A-HTC_MJA;HTC_CW2=0u-S0(HTC_A1)-maj32(HTC_A1,HTC_A0S,CV_CUR.cv0)-CV_CUR.cv5
- S1(HTC_E1)-ch32(HTC_E1,HTC_E0S,CV_CUR.cv4)-0xb5c0fbcfu;S3_CN2CW2=S0_G17_W15-RU5_U;HTC_CN2=S3_CN2CW2-HTC_CW2;HTC_R0LO=(HTC_CN2-S2_T0_G0)&0x7ffu;
if(HTC_R0LO<4u||(HTC_R0LO>=0x100u&&HTC_R0LO<0x104u)){if(CNT_S2_FB>=CAP_S2_FB){return CAP_ABORT;}CNT_S2_FB++;}else if(HTC_R0LO<0x100u){if(CNT_S2_MID>=CAP_S2_MID){return CAP_ABORT;}
CNT_S2_MID++;}S2_IN_CW2=HTC_CW2;S2_IN_CN2=HTC_CN2;stage2_eval_3way_u252_leanbase();HTC_R0_G1=(S2_OUT_R0_G0-4u)&0x3fffffu;HTC_R2_G1=(S2_OUT_R2_G0-4u)&0x3fffffu;
S3_CW2=HTC_CW2;S3_CN2=HTC_CN2;S3_FIB=HTC_FIB;S3_A0S=HTC_A0S;S3_A1=HTC_A1;S3_CVTAG=HTC_CVTAG;S2S_CVTAG=HTC_CVTAG;CALL_S2P(S2_HIT0_0,0u,0u,S2_OUT_R0_G0,HTC_R0_G1);
CALL_S2P(S2_HIT0_1,0u,1u,S2_OUT_R0_G0,HTC_R0_G1);CALL_S2P(S2_HIT1_0,1u,0u,S2_OUT_R0_G0,HTC_R0_G1);CALL_S2P(S2_HIT1_1,1u,1u,S2_OUT_R0_G0,HTC_R0_G1);
CALL_S2P(S2_HIT2_0,0u,0u,S2_OUT_R2_G0,HTC_R2_G1);CALL_S2P(S2_HIT2_1,0u,1u,S2_OUT_R2_G0,HTC_R2_G1);return 0;}
#undef CALL_S2P
#undef U256_NZ_G
#define U10_(m,d) m(d##0);m(d##1);m(d##2);m(d##3);m(d##4);m(d##5);m(d##6);m(d##7);m(d##8);m(d##9)
#define U10W_(m,d,w) m(d##0,w);m(d##1,w);m(d##2,w);m(d##3,w);m(d##4,w);m(d##5,w);m(d##6,w);m(d##7,w);m(d##8,w);m(d##9,w)
#define U10P_(m,p,d) m(p##d##0);m(p##d##1);m(p##d##2);m(p##d##3);m(p##d##4);m(p##d##5);m(p##d##6);m(p##d##7);m(p##d##8);m(p##d##9)
#define BP_ALL_(m) do{U10P_(m,BP_XV_,);U10P_(m,BP_XV_,1);m(BP_XV_20);m(BP_XV_21);m(BP_XV_22);m(BP_XV_23);m(BP_XV_24);U10P_(m,BP_A0_,);m(BP_A0_10);m(BP_CV_0);m(BP_CV_1);m(BP_CV_2);m(BP_CV_3); \
 m(BP_VAL);}while(0)
#define ZV_(g) g.v=VZ
#define LYB_(i) Y##i=(u1)(DL_Y##i&1ULL)
#define PM8_(d,a,b,c,e,f,g,h,i) PACK8_SEQ(d,(u1)(DL_M##a&1ULL),(u1)(DL_M##b&1ULL),(u1)(DL_M##c&1ULL),(u1)(DL_M##e&1ULL),(u1)(DL_M##f&1ULL),(u1)(DL_M##g&1ULL),(u1)(DL_M##h&1ULL),(u1)(DL_M##i&1ULL))
#define SY_(i) DL_Y##i>>=1u
#define SM_(i) DL_M##i>>=1u
#define SA_(i) DL_A##i>>=1u
#define LDY_(i,w) DL_Y##i=S15_Y##i.w
#define LDM_(i,w) DL_M##i=S15_M##i.w
#define LDA_(i,w) DL_A##i=BP_A0_##i.w
#define DRAIN_U5_HALF(MASK,OFF) do{while((MASK)!=0u){DL_U5=add8((u8)ctz16(MASK),(OFF));(MASK)=and16((MASK),sub16((MASK),1u));if(CNT_S15_U5>=CAP_S15_U5){return CAP_ABORT;}CNT_S15_U5++; \
 ru5_phase1();if(RU5_OK){ru5_phase2();DL_RC=handle_true_claw();if(DL_RC!=0){return DL_RC;}}}}while(0)
#define DRAIN_1BIT do{if((u1)(DL_ANY&1ULL)){U10_(LYB_,);U10_(LYB_,1);LYB_(20);LYB_(21);LYB_(22);LYB_(23);LYB_(24);PM8_(PK_Y0,0,1,2,3,4,5,6,7);PM8_(PK_Y1,8,9,10,11,12,13,14,15); \
 DL_U5M_LO=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));PM8_(PK_Y2,16,17,18,19,20,21,22,23);PM8_(PK_Y3,24,25,26,27,28,29,30,31);DL_U5M_HI=or16((u16)PK_Y2,(u16)((u16)PK_Y3<<8u)); \
 DRAIN_U5_HALF(DL_U5M_LO,0u);DRAIN_U5_HALF(DL_U5M_HI,16u);}DL_ANY>>=1u;U10_(SY_,);U10_(SY_,1);SY_(20);SY_(21);SY_(22);SY_(23);SY_(24);U10_(SM_,);U10_(SM_,1);U10_(SM_,2);SM_(30);SM_(31); \
 U10_(SA_,);SA_(10);DL_C0>>=1u;DL_C1>>=1u;DL_C2>>=1u;DL_C3>>=1u;}while(0)
NOINLINE int drain_limb_64(void){DL_CVACTM1=sub8(BATCH_ACTIVE,1u);for(DL_I=0u;DL_I<8u;DL_I++){DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;}
return 0;}
#undef DRAIN_1BIT
#undef DRAIN_U5_HALF
#define LOAD_DL_LIMB(W) do{DL_ANY=S15_ANY.W;U10W_(LDY_,,W);U10W_(LDY_,1,W);LDY_(20,W);LDY_(21,W);LDY_(22,W);LDY_(23,W);LDY_(24,W);U10W_(LDM_,,W);U10W_(LDM_,1,W);U10W_(LDM_,2,W);LDM_(30,W); \
 LDM_(31,W);U10W_(LDA_,,W);LDA_(10,W);DL_C0=BP_CV_0.W;DL_C1=BP_CV_1.W;DL_C2=BP_CV_2.W;DL_C3=BP_CV_3.W;}while(0)
#define DRAIN_4LIMBS(F0) do{DL_F0=(F0);LOAD_DL_LIMB(w0);FL_RC=drain_limb_64();if(FL_RC!=0){return FL_RC;}LOAD_DL_LIMB(w1);FL_RC=drain_limb_64();if(FL_RC!=0){return FL_RC;}LOAD_DL_LIMB(w2); \
 FL_RC=drain_limb_64();if(FL_RC!=0){return FL_RC;}LOAD_DL_LIMB(w3);FL_RC=drain_limb_64();if(FL_RC!=0){return FL_RC;}}while(0)
NOINLINE int flush_batch_v20(void){if(CNT_FLUSH>=CAP_FLUSH){return CAP_ABORT;}CNT_FLUSH++;s15_sub_f0_256();s15_filter_256();S15_ANY.v=va(S15_ANY.v,BP_VAL.v);DRAIN_4LIMBS(F0_0_R);
s15_add_p64_256();s15_filter_256();S15_ANY.v=va(S15_ANY.v,BP_VAL.v);DRAIN_4LIMBS(F0_1_R);s15_add_p512_256();s15_filter_256();S15_ANY.v=va(S15_ANY.v,BP_VAL.v);DRAIN_4LIMBS(F0_3_R);
s15_sub_m64_256();s15_filter_256();S15_ANY.v=va(S15_ANY.v,BP_VAL.v);DRAIN_4LIMBS(F0_2_R);BP_ALL_(ZV_);return 0;}
#undef DRAIN_4LIMBS
#undef LOAD_DL_LIMB
#define RB(G) (G).w3=(G).w2;(G).w2=(G).w1;(G).w1=(G).w0;(G).w0=0ULL
NOINLINE void roll_bp_limbs(void){BP_ALL_(RB);}
#undef RB
#define SHL1_IN(G,B) do{(G).w0=((G).w0<<1u)|(u64)(B);}while(0)
#define PX_(i,b) SHL1_IN(BP_XV_##i,(u1)((_xv>>b)&1u))
#define PUSH_ONE_XV(XV,A31BIT) do{u8 _sl=BATCH_SLOT;u32 _xv=(XV);PX_(0,6u);PX_(1,7u);PX_(2,8u);PX_(3,9u);PX_(4,10u);PX_(5,11u);PX_(6,12u);PX_(7,13u);PX_(8,14u);PX_(9,15u);PX_(10,16u); \
 PX_(11,17u);PX_(12,18u);PX_(13,19u);PX_(14,20u);PX_(15,21u);PX_(16,22u);PX_(17,23u);PX_(18,24u);PX_(19,25u);PX_(20,26u);PX_(21,27u);PX_(22,28u);PX_(23,29u);PX_(24,30u); \
 SHL1_IN(BP_A0_0,(u1)((S1_PLN>>0u)&1u));SHL1_IN(BP_A0_1,(u1)((S1_PLN>>1u)&1u));SHL1_IN(BP_A0_2,(u1)((S1_PLN>>2u)&1u));SHL1_IN(BP_A0_3,(u1)((S1_PLN>>3u)&1u));SHL1_IN(BP_A0_4,(u1)((_H>>0u)&1u)); \
 SHL1_IN(BP_A0_5,(u1)((_H>>1u)&1u));SHL1_IN(BP_A0_6,(u1)((_H>>2u)&1u));SHL1_IN(BP_A0_7,S1_BI0);SHL1_IN(BP_A0_8,S1_BI1);SHL1_IN(BP_A0_9,S1_BI2);SHL1_IN(BP_A0_10,(A31BIT)); \
 SHL1_IN(BP_CV_0,(u1)((_sl>>0u)&1u));SHL1_IN(BP_CV_1,(u1)((_sl>>1u)&1u));SHL1_IN(BP_CV_2,(u1)((_sl>>2u)&1u));SHL1_IN(BP_CV_3,(u1)((_sl>>3u)&1u));SHL1_IN(BP_VAL,1u); \
 if((BP_VAL.w0>>63u)&1ULL){if((BP_VAL.w3>>63u)&1ULL){S1_RC=flush_batch_v20();if(S1_RC!=0){return S1_RC;}BATCH_SLOT=0u;BATCH_ACTIVE=1u;CV_CUR=CV_SLOT_0;if(CV_CUR.done){return 0; \
 }}else{roll_bp_limbs();}}}while(0)
#define PUSH_U16(H,W16) do{S1_PW=(W16);const u8 _H=(u8)(H);while(S1_PW!=0u){S1_PLN=ctz16(S1_PW);S1_PW=and16(S1_PW,sub16(S1_PW,1u));u32 _lane=(u32)S1_PLN|((u32)_H<<4u); \
 u32 _dA=((u32)S1_BI<<4u)|((_lane&7u)<<7u)|(((_lane>>3u)&0xfu)<<14u);u32 _a0s=S1_C9A-_dA;u32 _e0s=_a0s+CV_CUR.ce0;u32 _s0a=S0(_a0s),_s1e=S1(_e0s); \
 u32 _bt=S1_CX0CA1-(_a0s&S1_NC01)+((_e0s&S1_C45_ARG)^CV_CUR.cv5);S1_XV0=_bt+_s0a+_s1e;S1_XV1=_bt+(_s0a^0x20040200u)+(_s1e^0x02100040u);PUSH_ONE_XV(S1_XV0,0u);PUSH_ONE_XV(S1_XV1,1u);}}while(0)
ALWAYS_INLINE int push_s1_11ad18(void){for(S1_BI=0u;S1_BI<8u;S1_BI++){S1_BM0=S1_OUT_0.w0;S1_BM1=S1_OUT_0.w1;S1_OUT_0=S1_OUT_1;S1_OUT_1=S1_OUT_2;S1_OUT_2=S1_OUT_3;S1_OUT_3=S1_OUT_4;
S1_OUT_4=S1_OUT_5;S1_OUT_5=S1_OUT_6;S1_OUT_6=S1_OUT_7;S1_BI0=(u1)(S1_BI&1u);S1_BI1=(u1)((S1_BI>>1u)&1u);S1_BI2=(u1)((S1_BI>>2u)&1u);PUSH_U16(0u,(u16)S1_BM0);PUSH_U16(1u,(u16)(S1_BM0>>16u));
PUSH_U16(2u,(u16)(S1_BM0>>32u));PUSH_U16(3u,(u16)(S1_BM0>>48u));PUSH_U16(4u,(u16)S1_BM1);PUSH_U16(5u,(u16)(S1_BM1>>16u));PUSH_U16(6u,(u16)(S1_BM1>>32u));PUSH_U16(7u,(u16)(S1_BM1>>48u));}
if(o1((u1)(BATCH_ACTIVE==10u),S1_LASTCV)){if(((BP_VAL.w0|BP_VAL.w1|BP_VAL.w2|BP_VAL.w3)&1ULL)!=0ULL){S1_RC=flush_batch_v20();BATCH_ACTIVE=0u;if(S1_RC!=0){return S1_RC;}
}else{BATCH_ACTIVE=0u;}}return 0;}
#undef PUSH_U16
#undef PUSH_ONE_XV
#undef SHL1_IN
NOINLINE int run_r39_v20_online_window(void){if(((F0_0_R-F0_1_R)!=0x1000u)||((F0_0_R-F0_2_R)!=0x8000u)||((F0_0_R-F0_3_R)!=0x9000u)){return CAP_ABORT;}
CNT_S1_SLW=0u;CNT_FLUSH=0u;CNT_S15_U5=0u;CNT_S15_D19=0u;CNT_CLAW=0u;CNT_S2_MID=0u;CNT_S2_FB=0u;CNT_S2_STR=0u;CNT_S2_LIMB=0u;CNT_S2Y=0u;
CNT_F10_HIT=0u;CNT_S3_L1=0u;CNT_S3_NODE=0u;CNT_S3_F8=0u;CNT_G1=0u;CNT_G2=0u;CNT_G3=0u;CNT_G_R18=0u;BP_ALL_(ZV_);BATCH_ACTIVE=0u;BATCH_SLOT=0u;S0_REM=W_CV_WIN;S0_G16_W14=CORE_G16-S1_W14;
S0_G17_W15=CORE_G17-S1_W15;do{S0_REM--;S1_LASTCV=(u1)(S0_REM==0u);BATCH_SLOT=BATCH_ACTIVE;BATCH_ACTIVE=add8(BATCH_ACTIVE,1u);independent_uniform_random256(&C39_CV_IN0);
independent_uniform_random256(&C39_CV_IN1);compress39_cv_reg();CV_B0_CUR.b0_lo.v=C39_CV_IN0.v;CV_B0_CUR.b0_hi.v=C39_CV_IN1.v;
CV_CUR.cv0=(u32)C39_CV_OUT.w0;CV_CUR.cv1=(u32)(C39_CV_OUT.w0>>32u);CV_CUR.cv2=(u32)C39_CV_OUT.w1;CV_B0_CUR.cv3=(u32)(C39_CV_OUT.w1>>32u);
CV_CUR.cv4=(u32)C39_CV_OUT.w2;CV_CUR.cv5=(u32)(C39_CV_OUT.w2>>32u);CV_B0_CUR.cv6=(u32)C39_CV_OUT.w3;CV_B0_CUR.cv7=(u32)(C39_CV_OUT.w3>>32u);
CV_CUR.ce0=CV_B0_CUR.cv3-S0(CV_CUR.cv0)-maj32(CV_CUR.cv0,CV_CUR.cv1,CV_CUR.cv2);
S0_CW0=CV_CUR.ce0-CV_B0_CUR.cv3-CV_B0_CUR.cv7-S1(CV_CUR.cv4)-ch32(CV_CUR.cv4,CV_CUR.cv5,CV_B0_CUR.cv6)-0x428a2f98u;CV_CUR.ch0=CV_B0_CUR.cv6+0x71374491u;CV_CUR.c9=S0_G16_W14-S0_CW0;
CV_CUR.cx0=CV_CUR.c9-C_W9_BASE+CV_CUR.ch0;CV_CUR.done=0u;CV_SLOT_9=CV_SLOT_8;CV_SLOT_8=CV_SLOT_7;CV_SLOT_7=CV_SLOT_6;CV_SLOT_6=CV_SLOT_5;CV_SLOT_5=CV_SLOT_4;CV_SLOT_4=CV_SLOT_3;
CV_SLOT_3=CV_SLOT_2;CV_SLOT_2=CV_SLOT_1;CV_SLOT_1=CV_SLOT_0;CV_SLOT_0=CV_CUR;CV_B0_9=CV_B0_8;CV_B0_8=CV_B0_7;CV_B0_7=CV_B0_6;CV_B0_6=CV_B0_5;CV_B0_5=CV_B0_4;CV_B0_4=CV_B0_3;
CV_B0_3=CV_B0_2;CV_B0_2=CV_B0_1;CV_B0_1=CV_B0_0;CV_B0_0=CV_B0_CUR;S0_C01=CV_CUR.cv0^CV_CUR.cv1;S0_CA1=CV_CUR.cv0&CV_CUR.cv1;S0_C45=CV_CUR.cv4^CV_CUR.cv5;
S1P_CV5=CV_CUR.cv5;S1P_C0X1=S0_C01;S1P_C0A1=S0_CA1;S1P_C4X5=S0_C45;S1P_CE0=CV_CUR.ce0;S1P_C9=CV_CUR.c9;S1P_CX0=CV_CUR.cx0;s1_v20_u128_prep();if(S1P_SLW){
if(CNT_S1_SLW>=CAP_S1_SLW){return CAP_ABORT;}CNT_S1_SLW++;}s1_v20_u128_8blk();S1_C9A=CV_CUR.c9-0x7ffc1c0fu;S1_NC01=~S0_C01;S1_CX0CA1=CV_CUR.cx0+S0_CA1;S1_C45_ARG=S0_C45;
S0_RC=push_s1_11ad18();if(S0_RC!=0){return S0_RC;}}while(!S1_LASTCV);return NOT_FOUND;}
/* @@ONLINE_P4_END@@ */
static void store_u32_be(uint8_t *dst,u32 v){dst[0]=(uint8_t)(v>>24u);dst[1]=(uint8_t)(v>>16u);dst[2]=(uint8_t)(v>>8u);dst[3]=(uint8_t)(v);}
static void store_u256_be(uint8_t *dst,u256_t w){store_u32_be(dst+0,(u32)(w.w0));store_u32_be(dst+4,(u32)(w.w0>>32u));store_u32_be(dst+8,(u32)(w.w1));store_u32_be(dst+12,(u32)(w.w1>>32u));
store_u32_be(dst+16,(u32)(w.w2));store_u32_be(dst+20,(u32)(w.w2>>32u));store_u32_be(dst+24,(u32)(w.w3));store_u32_be(dst+28,(u32)(w.w3>>32u));}
int find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]){if(!phase_P0a_find_core()){return NOT_FOUND;}if(!phase_P1_P2_build_k4()){return NOT_FOUND;}u256_t win=u256_zero();
while(uorder256_lt(win,G_WIN_256)){int rc=run_r39_v20_online_window();if(rc==FOUND){store_u256_be(out_m0+0,OUTBUF_0);store_u256_be(out_m0+32,OUTBUF_1);
store_u256_be(out_m0+64,OUTBUF_2);store_u256_be(out_m0+96,OUTBUF_3);store_u256_be(out_m1+0,OUTBUF_4);store_u256_be(out_m1+32,OUTBUF_5);
store_u256_be(out_m1+64,OUTBUF_6);store_u256_be(out_m1+96,OUTBUF_7);return FOUND;}win=add256(win,1ULL);}return NOT_FOUND;}

```

## 5. Exact 25-Site Gate Matrix and Live Window-10000 `OBS <= LIVE <= CHG` Audit

### 5.1 Pre-Registered Hard Caps and Per-Site Gate Breakdown (`B_win = 56,131,490,228` gates)

All 18 online caps were calibrated strictly on Pilot Windows `0..31` (`>= mean + 10 sigma`) and frozen before the disjoint 2,048-window held-out panel (`win_id = 10000..12047`). Every capped site is charged at `CAP + 1` (coupled rejecting-attempt bound covering the final cap check and abort return). `SHL1_IN(G, B)` (`(G).w0 = ((G).w0 << 1u) | (u64)(B)`) is conservatively billed at the full 64-bit `int64_or` cap (`64g` per call, zero wire-concatenation discount). For Stage-2 (`S5a`, `S5b`, `S5c`), DeMorgan lowering `s2_vo(a,b) = ~((~a)&(~b))` eliminates all `or256` operations from Stage-2 and makes every individual category (`owr_xor256`, `owr_and256`, `owr_or256`, scalar ops, and branches) an exhaustively verified mathematical upper bound across all `2^11` `cw2`, `2^11` `rlo`, and `1,048,576` `(r18, r11..17, b22, ch)` core combinations — unconditionally charging the `S2_SC_R18_0 != S2_SC_R18_2` branch on every `S5b_s2_mid_delta` and `S5c_s2_fb_delta` call.

| Site ID | Program-Enforced Multiplier (`CAP+1`) | Site Gates / Window | Share of `B_win` |
| :--- | ---: | ---: | ---: |
| `S00_win_init` | `1` | `1,696` | `0.00%` |
| `S0_cv_outer` | `49,152` | `754,778,112` | `1.34%` |
| `S1_fast_8blk` | `49,152` | `2,161,852,416` | `3.85%` |
| `S1_slow_delta` | `10,209` | `130,685,409` | `0.23%` |
| `S2_push_pair` | `794,752` | `5,980,508,800` | `10.65%` |
| `S2b_roll_bp` | `18,627` | `7,171,395` | `0.01%` |
| `S3a_flush_ctrl` | `6,209` | `284,968,264` | `0.51%` |
| `S3b_s15_filter` | `24,836` | `12,998,168,960` | `23.16%` |
| `S3c_drain_limb` | `99,344` | `844,722,032` | `1.50%` |
| `S3d_drain_any_lane` | `1,596,001` | `813,960,510` | `1.45%` |
| `S4a_ru5_p1` | `1,596,001` | `1,746,025,094` | `3.11%` |
| `S4b_ru5_p2_d19` | `102,001` | `1,308,774,831` | `2.33%` |
| `S5a_claw_s2_fast6` | `89,601` | `17,688,850,218` | `31.51%` |
| `S5b_s2_mid_delta` | `11,841` | `131,991,627` | `0.24%` |
| `S5c_s2_fb_delta` | `521` | `98,217,878` | `0.17%` |
| `S6a_s2_stream` | `465,001` | `842,116,811` | `1.50%` |
| `S6b_s2_limb` | `842,001` | `743,486,883` | `1.32%` |
| `S6c_s2_hit` | `1,056,001` | `2,537,570,403` | `4.52%` |
| `S7a_s3_f10_entry` | `132,501` | `360,270,219` | `0.64%` |
| `S7b_s3_l0_u8` | `530,004` | `368,352,780` | `0.66%` |
| `S7c_s3_l1_u16` | `266,001` | `476,141,790` | `0.85%` |
| `S7d_s3_node_u32` | `638,001` | `1,725,154,704` | `3.07%` |
| `S8_s3_f8` | `5,001` | `19,128,825` | `0.03%` |
| `S9_good_pair_r18` | `689` | `11,280,308` | `0.02%` |
| `S10_verify_r18` | `9` | `375,930` | `0.00%` |
| `target_compressions` (`H_win = 49,170`) | `49,170` | `3,300,929,610` | `5.88%` |
| `am_online_stack_fixed` (Appendix `G.STK.3`) | `1` | `644,416,128` | `1.15%` |
| `wasm_sret_outptr_mux` (`k = 2`, Appendix `G.STK.2`) | `98,304` | `151,584,768` | `0.27%` |
| Outer loop (`add256 + uorder256 + cbranch256`) | `1` | `3,827` | `0.00%` |
| **Total `B_win` (per Super-Window)** | — | **`56,131,490,228`** | **`100.00%`** |

### 5.2 Live Window-10000 Runtime Instrumentation Audit (`43 / 43` Categories `OBS <= LIVE <= CHG`)

Executing a source- and helper-instrumented build of `r39_v20_freestanding.c` (with explicit operation counters on every integer, bit, vector, branch, join/return, and call site, including standalone `not1` conservatively billed as `int1_xor` and `SHL1_IN` billed as `int64_or`) on Held-Out Window `10000` (`rc = 0`, `h39_calls = 49,152`, `G = (152, 82, 112)`) yields `0` undercounts across all `43` categories (`OBS[c] <= LIVE[c] <= CHG[c]` everywhere):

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
| `int1_or` | `1` | `24,579,775` | `26,611,716` | `27,271,870` | `0.9236` | `PASS` |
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
| `int64_or` | `64` | `66,026,906` | `66,185,796` | `66,929,938` | `0.9976` | `PASS` |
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

### 6.1 Self-Contained Wave-19C Derivation and Tail Certification (`17.59T` Step-21 Evals, `D_19 = 1.000000`)

Every Stage-3 good pair enters Step 18 at the gauge-invariant 8-word states `(A17..14, E17..14)`:
- `S17L = (0xc23b42b3, 0xcd420365, 0x16dfa319, 0x305a4209, 0xa43dfa5c, 0x64ada895, 0x2d879805, 0xab3e0ba8)`
- `S17R = (0xc23b42b3, 0xc7400365, 0x36d3a159, 0xb0524249, 0xa538c25f, 0x64adaa95, 0x0d879805, 0xab3e0ba9)`

Constants: `H=0x80000000`, `Z0=0x06020000`, `D19=0xfff00040`, `D20=0xf9fe0000=-Z0`, `Y0=0x00100040`, `DE16=0x00000200`, `DE17=0x00fac803`, `S18_E_MASK=0x01153a43`, `S18_E_VAL=0x00140040`.

#### 6.1.1 Step 18 Exact `2^32` Carry-DP and `S18_E_MASK` Conditioning
With `dW[18]=0`, Step 18 gives `E_R[18]=E_L[18]=:e18` and `A_R[18]=A_L[18]^H` for all `W[18] in [0,2^32)`, with bijection `e18=e18_0+W[18]` and `A_L[18]=e18+c18` (`c18=0x9e1acfa6`). Since `dW[19]=0` and `S1(e18)` cancels at Step 19, `R18` (`A_R[19]=A_L[19]`, `E_R[19]-E_L[19]=D19`) holds iff:
1. `Ch(e18,S17R.e,S17R.f) - Ch(e18,S17L.e,S17L.f) = D19 - (S17R.c-S17L.c) - (S17R.g-S17L.g) = 0xfffc0200`,
2. `Maj(a18^H,S17R.a,S17R.b) - Maj(a18,S17L.a,S17L.b) = -((D19-(S17R.c-S17L.c)) + dS0(a18))`,

where `dS0(a18)=S0(a18^H)-S0(a18)` depends only on `S0(a18)[{9,18,29}]` (`S0(H)=0x20040200`). Exact 32-bit carry-DP over all 8 `dS0(a18)` classes and all `2^32` `e18` (verified in `verify_wave19c_exact_tail.py` and exhaustive Step-18 scan) proves:
- Only `dS0(a18)=0x2003fe00` (`dMaj[19]=0`) is satisfiable; `|R18| = 131,072 = 2^17` (`2^-15` of `2^32`).
- `100%` of `R18` (`131,072/131,072`) have `e18[17]=0` and `e18[25]=0`.
- Imposing `(e18 & S18_E_MASK) == S18_E_VAL` leaves exact `|S18| = 32,768 = 2^15` (`2^-17` of `2^32`), split `16,384 / 16,384` on `e18[26] in {0,1}`.

**Conditioning soundness (`S18_E_MASK`):** `Z_w` counts all Stage-3 good pairs reaching `(S17L,S17R)` before `r18_s18_ok`. Both online `r18_s18_ok(w18)` and Wave-19C condition on the identical predicate `(e18 & S18_E_MASK) == S18_E_VAL` (`2^-17`). Soundness therefore does **not** assume zero collisions outside `S18_E_MASK`; it lower-bounds the joint probability of passing online `r18_s18_ok` and colliding at 39 rounds. (Empirically, `0 / 67,108,864` non-mask `R18` trials survive Step 20.)

#### 6.1.2 Step 19 `S19_clean` Carry-DP and `e19L -> e19L ^ 2^31` Involution (`D_19 = 1`)
Restricting to `S19_clean = {e19L : e19L[6]=0, e19L[20]=1, dT1[20]=0}` only drops non-negative mass. On `S19_clean`, `e19R = e19L+D19 = e19L^Y0` and `dT1[20] = DE16 + (S1(e19L^Y0)-S1(e19L)) + (Ch(e19R,e18,S17R.e)-Ch(e19L,e18,S17L.e)) = 0`.
1. **Parent-invariance:** For `b not in {6,20}`, `e19R[b]=e19L[b]`, so `Ch_R[b]-Ch_L[b]` is independent of `e18[b]`. At `{6,20}`, `S18_E_MASK/S18_E_VAL` fix `e18[6]=e18[20]=1` (`(S18_E_MASK & Y0) = (S18_E_VAL & Y0) = Y0`), so `S19_clean` is identical for all `32,768` parents `W[18] in S18`.
2. **Involution `e19L -> e19L ^ H`:** `S1(Y0)=0x00006201` (bits `{0,9,13,14}`) and `S1(H)=0x02100040` are disjoint (`S1(Y0)&S1(H)=0`), so `S1(e19R)-S1(e19L)` is invariant. Since `S17L.e[31]=S17R.e[31]=1` and `e19R[31]=e19L[31]`, `Ch_R[31]=Ch_L[31]` for both values of `e19L[31]`, making `dCh[20]` invariant. Thus `e19L -> e19L^H` is a fixed-point-free involution on `S19_clean` preserving `(e19L[26],e19L[17])`.
3. **Carry-DP and `D_19 = 1`:** Exact 32-bit carry-DP over all 16 classes of `S1(e19L)[{0,9,13,14}]` proves only `dS1(e19L)=0x00001dff` (`dCh[20]=0xffffe001`) is satisfiable, with `|S19_clean| = 262,144 = 2^18` (`2^-14`) and `(e19L[26],e19L[17])` sub-buckets `[65536,65536,65536,65536]`. Since `A_R[19]=A_L[19]` and `S17R.a=S17L.a`, `dT2[20]=0` iff `A_L[19][31]=S17L.a[31]`. For every parent `W[18] in S18`, `A_L[19]=e19L+c19`, so `e19L -> e19L^H` flips `A_L[19][31]` and every orbit contributes **exactly 1** survivor:
   - `per_parent_min = per_parent_max = 131,072 = 2^17`; `|C_19| = 32,768*131,072 = 4,294,967,296 = 2^32` (`2^-32` of `2^64`); `D_19 = 1.000000`.
   - All 8 strata `k = (e18[26]<<2)|(e19L[26]<<1)|e19L[17]` have exact size `16,384*32,768 = 536,870,912 = 2^29`.

#### 6.1.3 Steps `20..23` Exact Per-Parent Count and 8-Stratum Estimator
For each parent `p=(W[18],W[19]) in C_19`, Steps `21..23` over `(W[20],E[21],E[22]) in [0,2^32)^3` are counted exactly:
1. **Step 21 (exhaustive `2^32` `W[20]` scan):** Scanning all `2^32` `e20L=e20_0+W[20]` (`e20R=e20L+D20`, including non-clean carries), `dA[21]=dE[21]=0` iff `((e20L+c20)>>31)&1 == (A_L[19]>>31)&1` and `DE17 + (S1(e20R)-S1(e20L)) + (Ch(e20R,e19R,e18)-Ch(e20L,e19L,e18)) = 0 mod 2^32`.
2. **Step 22 (`dp_step22_e21`):** `dE[22]=H, dA[22]=0` iff `Ch(e21,e20R,e19R)-Ch(e21,e20L,e19L) = 0 mod 2^32`; 32-bit borrow DP counts exact `(c21_0,c21_1)` split by `e21[31] in {0,1}`.
3. **Step 23 (`dp_step23_e22`):** `dE[23]=dA[23]=0` iff `D19 + (S1(e22^H)-S1(e22)) + (Ch(e22^H,e21,e20R)-Ch(e22,e21,e20L)) = 0 mod 2^32`. `S1(H)=0x02100040` (bits `{6,20,25}`) fixes `dS1` from the 7 taps `e22[{4,12,13,17,18,26,31}]` (128 masks), and `Ch_R-Ch_L` depends on `e21` only via `e21[31]`; summing 128 exact 32-bit borrow DPs yields `dp23(e20L,e20R,e21[31])`.

Thus `N(p) = sum_{e20L ok} (c21_0*dp23(0) + c21_1*dp23(1))` with exact survival `N(p)/2^96`. Over `n=512` i.i.d. stratified blocks (1 uniform parent/stratum, `k=0..7`; 4,096 `2^32` scans = `1.759e13` evals), `W_b = (1/8) * sum_{k=0..7} N_{b,k} = U_b_shift41 * 2^41`, cap `M_W = 10^21` (`0/512` truncations; `W_max = 7.847e20`).

#### 6.1.4 Steps `24..38` Exact Rational Closure
Conditioned on Steps `18..23`, the remaining constraints over `(W[23],W[24],W[26])` are exact rationals:
- **`W[24]` (`ds1(W[24])=-ds0(W[11])`):** Over all `32,768` carry-locked `W[11]`, `ds0(W[11])` takes 8 values (`4,096` each) with exact `2^32` fibers: Tier 1 (`{0x3ffe7cbf,0x40017cbf}`) `= 9,830,400/2^32 = 75/2^15`; Tier 2 (`{0x3ffd7cbf,0x40027cbf}`) `= 43/2^15`; Tier 3 (`{0x3ffd7bbf,0x3ffe7bbf,0x40017bbf,0x40027bbf}`) `= 34/2^15`.
- **`W[26]` (`ds1(W[26])=-dW[12]=0x00205000`):** Exact `536,870,912/2^32 = 1/8 = 2^-3` (`s1(W[26])` bits `{12,14,21}` zero).
- **Steps `24..38`:** `E[23][31]=0` (`1/2`), `E[24][31]=1` (`1/2`), and `dE[22]+dW[26]=H+H=0`, `dW[27..38]=0` give deterministic collision (`1/1`).

Combining Steps `18..20` (`2^-32`), `21..23` (`E[W_b]/2^96`), and `24..38` (`(75/2^15)*2^-3*2^-1*2^-1 = 75/2^20`) gives:
```
p_tail_T1 = 2^-32 * (E[W_b] / 2^96) * (75 / 2^20) = (75 / 2^148) * E[W_b]
```
Maurer-Pontil Empirical Bernstein (COLT 2009 Thm. 4) on the 512 raw `W_b` (`mean = 455,661,159,871,714,164,736`, with cap `M_W = 10^21` pre-registered on independent pilot seed `0x517cc1b727220a95` before cert seed `2316558957331817473`) yields point estimate `2^-73.144658` and primary joint-99% LCB `2^-73.284041` at `ln(400)` (`delta = 0.005`; alongside `2^-73.278234` at `ln(300)` and `2^-73.270035` at `ln(200)`), with Tiers 2–3 folded linearly into `Z_w = G_1 + (43/75)G_2 + (34/75)G_3`.

Wave-19C execution and verification receipts: `0 B` CUDA `sm_75` local-memory/stack/spill across all `7` kernels, `2x` cold `H1 == H2` deterministic replay, `1,024 / 1,024` unmodified CPU FIPS Steps `18..38` witness parity checks, `0` truncated blocks under pre-registered cap `M_W = 10^21` (`W_mean = 455,661,159,871,714,164,736`, `W_std = 95,464,443,420,388,401,970`, `W_min = 294,607,528,199,649,755,136`, `W_max = 784,654,598,436,762,419,200`), and exact Step-18 carry-DP + Step-19 carry-DP + `e19L -> e19L ^ 2^31` involution + Steps `22..23` DP + `W_24`/`W_26` + 8 lifted 39R SFS collision witnesses all re-verified live inside `experiments/verify_wave19c_exact_tail.py`. Wave-19C's offline computation (`1.759e13` Step-21 evals, streaming `< 256 KiB` RAM) is explicitly bounded and billed in Appendix `G.DET` and `gate-ledger.json`.

### 6.2 Held-Out 2,048-Window Panel (`win_id = 10000..12047`, `100,663,296` Fresh CVs)

Running the frozen binary via exhibited freestanding `G.PRB` (`probe_cap_and_gwin_bounded_v20.c`, `2x` cold `H1 == H2`, `0` mismatches under `-O3` and `ASan+UBSan`) across `2,048` disjoint held-out Super-Windows (`win_id = 10000..12047`, `49,152` fresh 512-bit `B_0` per window = `100,663,296` Standard-IV CVs) produced **`0 / 2,048` cap aborts** (`rc = 0` on every window):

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

Defining Tier-1-equivalent yield per window `Z_w = G_1 + (43/75) G_2 + (34/75) G_3`, the program caps enforce `Z_w in [0, M_Z]` with deterministic upper bound `M_Z = 272 + (77/75)*208 = 485.546667`:
- Held-out exact moments (`n = 2,048`): `mean(Z_w) = 268.239049`, `sd(Z_w) = 14.661869`, `min = 209.9467`, `max = 319.1467`.
- Maurer-Pontil EB 99% LCB (`ln(200)`, `delta = 0.01`): `Z_LB = 264.25`.
- Maurer-Pontil EB LCB (`ln(300)`, `delta = 0.0067`): `Z_LB = 263.98`.
- **Joint-99% Maurer-Pontil EB LCB (`ln(400)`, `delta = 0.005`, used for primary claim):** `var_pen = 1.121517`, `rng_pen = 3.316064` -> **`Z_LB = 263.80`** (`263.801468` floored to 2 decimals; combined with `delta = 0.005` on Wave-19C `ln(400)`, joint union-bound error rate across `(H2, H3)` is strictly `<= 0.01 = 1%`).

### 6.3 Theorem 4 (Unconditional 1-Per-CV Amplification to `Pr_coins >= 0.391038 > 0.39`)

Inside a single Super-Window of `49,152` independent fresh Standard-IV CVs, each CV `i` emits at most ONE good pair (`G_i in {0, 1}`, selecting `T1 > T2 > T3` strictly before Step 18, with zero state shared across CVs). Let `E_i` be the event that CV `i` passes `r18_s18_ok` and produces a full 39-round collision. Because the `49,152` CVs use fresh independent 512-bit `B_0` blocks:
- By Bonferroni's inequality (`Pr[union E_i] >= sum Pr[E_i] - sum_{i < j} Pr[E_i and E_j]`), using `sum Pr[E_i] >= Z_LB * p_tail_T1` and pairwise overlap bound `sum_{i < j} Pr[E_i and E_j] <= (1/2) * (49152 * 2^-73.1)^2 < 2^-94` (noting that `CAP_G_R18 = 8` verifies survivors `0..7` and truncates only at `>= 9`, whose Poisson truncation loss even at the deterministic cap `G1+G2+G3 <= 688` with mean `<= 688 * 2^-17 = 0.00525` is `<= Pr[Pois(0.00525) >= 9] * 2^-56 = 2^-142.6 << 2^-94`):
  `p_win_LB = 263.80 * 2^-73.284041 - 2^-94 = 2.293930381e-20`.
- Setting `G_WIN = ceil(0.4960 / p_win_LB) = 21,622,277,197,687,332,468` independent Super-Windows (each using fresh `independent_uniform_random256` coins):
  `Pr[at least one collision] >= 1 - (1 - p_win_LB)^G_WIN >= 1 - exp(-0.4960) = 0.391038 > 0.39`.

## 7. Heuristics Disclosure (`H1..H6`) and Sensitivity Analysis

All heuristic assumptions are explicitly scoped below (matching `claim.json`):
- **H1 (`score-critical` — `W_18..W_26` uniformity over `190324_lean_base` good pairs):** Treats the distribution of `(W_18, W_19, W_20, W_24, W_26)` induced by Standard-IV good pairs reaching `(S17L, S17R)` as matching the uniform SFS tail distribution certified in Wave-19C (empirically supported by `375/375` live FIPS Step-18 arrivals, `4` exhibited live Window-10000 2-block good pairs with verified `dW[18..25]`, and `1,024/1,024` verified CPU FIPS Step-18..38 witnesses; full 39-round Standard-IV collisions occur at `~2^-73.3` and cannot be directly sampled).
- **H2 (`score-critical` — Wave-19C parent-level MP-EB tail lower bound):** Uses the `n = 512` stratified parent-level Maurer-Pontil EB LCB at `ln(400)` (`delta = 0.005` -> `2^-73.284041`, `0` truncated blocks under pre-registered `M_W = 10^21`) to bound `E[W_b]` (`0.5%` error rate, `0.139` bits below point estimate `2^-73.144658`).
- **H3 (`score-critical` — Held-out `Z_w` MP-EB lower bound):** Uses the `n = 2,048` held-out Super-Window MP-EB LCB at `ln(400)` (`delta = 0.005` -> `Z_LB = 263.80`, `0/2,048` cap aborts; joint error rate with `H2` `<= 1%`) for expected Tier-1-equivalent yield per window (pure two-sided 99% Hoeffding `ln(200)` sensitivity shifts score by `+0.073` bits to `84.1601g`).
- **H4 (`supporting` — 3-tier `W_24` proportionality `75 : 43 : 34`):** Combines `T1`, `T2`, `T3` good pairs using exact `W_24 -> W_26` schedule fiber counts (`75/32768`, `43/32768`, `34/32768`) assuming Steps `18..23` and `25..38` probabilities are tier-invariant (Tier-1-only ablation below uses `G_1` alone with `Z_LB,T1 = 159.49` -> `84.8130g`).
- **H5 (`supporting` — Cross-CV collision independence inside a Super-Window):** Bounds pairwise overlap `sum_{i<j} Pr[E_i and E_j] <= 2^-94` across the `49,152` independent fresh-`B_0` CVs inside a Super-Window.
- **H6 (`supporting` — Exhibited 32-bit PC control circuit lowering in Appendix `G.BR`):** Charges online branch/join/return control via the exhibited 32-bit PC `select32` circuit (`96g / 96g / 192g`, justified by `.text = 441,477 B < 2^19 < 2^32`); sensitivity below shows full 64-bit `192g` control caps still yield `84.2517g` (`-0.0640` bits ahead of `da1014a`).

### Sensitivity Table

| Scenario | `B_win` | `time_log2` | Delta vs `da1014a` (`84.3157g`) |
| :--- | ---: | ---: | ---: |
| **Primary claim (`G.BR` 32-bit PC `96g`, `SHL1_IN = 64g int64_or`, joint-99% `ln(400)` MP-EB)** | `56.131B` | **`84.087033g`** | **`-0.2287b`** |
| `ln(300)` MP-EB on `Z_w` (`263.98`) & Wave-19C (`-73.278234`) | `56.131B` | `84.080242g` | `-0.2355b` |
| Standard one-sided `ln(200)` MP-EB on `Z_w` (`264.25`) & Wave-19C (`-73.270035`) | `56.131B` | `84.070568g` | `-0.2452b` |
| Pure Hoeffding 99% one-sided `ln(100)` on `Z_w` (`Z_LB = 251.95`) | `56.131B` | `84.153340g` | `-0.1624b` |
| Pure Hoeffding 99% two-sided `ln(200)` on `Z_w` (`Z_LB = 250.77`, zero empirical variance) | `56.131B` | `84.160113g` | `-0.1556b` |
| Full 64-bit control caps (`192g` `branch_if` & `branch_join_ret`) | `62.918B` | `84.251704g` | `-0.0640b` |
| Combined stress: Full 64-bit `192g` control + Pure Hoeffding `ln(200)` (`Z_LB = 250.77`) | `62.918B` | `84.324784g` | `+0.0090b` |
| Adversarial `-0.25`-bit tail shift (`p_tail = 2^-73.534041`) | `56.131B` | `84.337033g` | `+0.0213b` |
| `SHL1_IN` priced as full 256-bit `owr_or256` (`256g` instead of `64g`) | `68.644B` | `84.377357g` | `+0.0616b` |
| `H4` Tier-1-only ablation (`G_1` only, `Z_LB,T1 = 159.49`, dropping Tiers 2 & 3 completely) | `56.131B` | `84.813011g` | `+0.4973b` |
| Legacy `conditional-branch256` (`1532g`) on every `branch_if` | `129.124B` | `85.288904g` | `+0.9732b` |

## 8. Attribution and Lineage

This construction builds on published SHA-256 semi-free-start and zero-RAM HashSmash collision methodology: Mendel, Nad, and Schlaeffer (ASIACRYPT 2011 / EUROCRYPT 2013) local-collision framework; Devon Jonte (`arXiv:2611.38903`) and `da1014a2-f6a4-492e-b81e-6f4f12d6a43d` (`0xplemonade`, `84.3157g`) `190324_W12_E18Z` (`b = 31`, `E18[17] = 0`) core lineage, `11A_d18` / `S3b` / `3-Way u252` / parent-level `S18_E_MASK` tail methodology; Dariia Porechna (`@dariolina`, `ef0e26f8-c821-488c-9326-8eaf0b223028`, `86.3641g`) zero-addressed-memory freestanding C template, `OBS <= CHG` instrumentation discipline, and `G.STK` / `G.BR` accounting structure; and `@Jbenisek` (`466b7295-d73d-4256-96bd-3e348bacdb01`, `071571f2`, `77342cf7`).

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

Four concrete live Standard-IV 2-block good pairs extracted from Window `10000` (each verified through unmodified FIPS-180-4 39-step compression to arrive at exact `(S17L, S17R)` with exact `W_18`, `dW[18..25]`, and `F_11` tier):
- Pair 0 (Tier 1, `W18=0x3f089cc5`): `B0=[0xdcab750d,0x41c38ae6,0x3ada99ce,0xca28163e,0xdabdad3e,0xb1292bc5,0x293fa217,0x97eab598,0xa87e301c,0xbb21c928,0xab0a57ba,0xf4c2d47c,0x9176644c,0x7a3c4039,0xa6f043b5,0x35c69d43]`, `M_L=[0xc7b02e1c,0x176a0842,0x574af896,0x96a837db,0x57e3d54e,0x1f1ca155,0x88ede2a0,0xfdd3cb85,0x8cb9a01a,0x7b2acf1d,0x262bdabb,0xbe2c4105,0xf2a6d7e0,0xe4051674,0xc9a01073,0xa720efdc]`
- Pair 1 (Tier 3, `W18=0x81565789`): `B0=[0x049b3c14,0x756f184e,0xfa797f72,0x5be05ff8,0x317e984b,0xa27fe3e4,0x4331475c,0x34d4bd01,0xc363719f,0x6322cb4e,0x8e74cd80,0x833928ef,0x513284bf,0xc9b04585,0xc098a909,0x3a21ed1e]`, `M_L=[0x47b1afbc,0xcf5ebafd,0x7df53782,0x6dc93022,0x93d12ef1,0x26e4825a,0x853721aa,0xc24689db,0x998eeb16,0xb3324442,0xbff3b34f,0x7c744105,0xf2a6d7e0,0xe4051674,0xc9a01073,0xa720efdc]`
- Pair 2 (Tier 3, `W18=0x839a3b0c`): `B0=[0x342d4466,0x99898c1e,0x9c06a8e5,0x2d00502b,0xf3a10833,0x77b1af16,0xdbb84c34,0x8449f0e0,0x44005069,0x02975203,0x977cbc7a,0x8a8ef46f,0x86139f30,0xab9cc84f,0xfefe099b,0x8a7057b9]`, `M_L=[0xc7b1ef2c,0x727b81e1,0x169af656,0x0eb7c4ef,0x8acb6f8f,0x84146ccb,0x93e024de,0x108a0c2c,0x600fb160,0x5328432e,0x5010d1cd,0xbc8c4011,0xf2a6d7e0,0xe4051674,0xc9a01073,0xa720efdc]`
- Pair 3 (Tier 1, `W18=0xa572b441`): `B0=[0xcb03b433,0xaf15c6a7,0x1f4da22e,0xecc33b82,0xbd283409,0xda9f0b3c,0xde04d74a,0x343f7cf2,0x5501d58b,0xd079a1ec,0xd2dcd16d,0x9fc9f70a,0x0a8612f4,0x3ae8a8b0,0x7f82176f,0xeaa03b0f]`, `M_L=[0xc7b12ffc,0x0dd95d29,0x9ff2eaf0,0x7a356868,0x497b5501,0xec6d4180,0x5eec8695,0x3399fff3,0xdd62007f,0x7b120396,0x7fa1458e,0xfe544015,0xf2a6d7e0,0xe4051674,0xc9a01073,0xa720efdc]`

## Appendix A.2: Wave-19C 512 Exact 8-Stratum Means (`U_b_shift41`) and 8 Full 39-Round SFS Collision Witnesses

All `512` exact integer 8-stratum means `U_b_shift41` (`W_b = U_b_shift41 * 2^41 = (1/8) * sum_{k=0..7} N_{b,k}`, `0` truncated blocks under pre-registered `M_W = 10^21`):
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

Eight lifted full 39-round SFS collision witnesses (one from each stratum `k = 0..7`), verified under unmodified FIPS-180-4 39-step compression and distinct at 64 rounds. Note: these SFS witnesses use unshifted `W_12 = 0x31a6d998` (`delta = 0`), whereas Appendix A.1 and `r39_v20_freestanding.c` apply neutral gauge shift `delta = 0x3f0001b8` (`W_12 = 0xf2a6d7e0`); by Section 3.1, Steps `13..38` and `(S17L, S17R)` are bit-for-bit identical across both representations:
- Stratum `k=0`: `CV=[0x46a012e3,0x4c62eda0,0x1bc237d0,0x9aff91a0,0x47ee1c71,0x389c0f8f,0xe0d460dd,0x478c8672]`, `M_L=[0xcf228f55,0x743202a8,0x796618b5,0x5ae4e755,0x2b23190b,0xcf64cb8a,0xc9f17086,0xaff1892f,0x013e0914,0x99c7454a,0x7dd2ee08,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0xcf228f55,0x743202a8,0x796618b5,0x5ae4e755,0x2b23190b,0xcf64cb8a,0xc9f17086,0xaff1892f,0x813e0914,0x88c7654a,0xfdd2ee08,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x2029019f,0xc4e13f82,0xb3caef53,0x907c1c27,0x986a42c4,0x44736979,0xf8d53bd7,0xe621be25]`
- Stratum `k=1`: `CV=[0x6c020697,0x650605bd,0x4b9fac23,0x57f0cfa4,0x655cc51d,0xe64eac5b,0xbde39d28,0x296125c7]`, `M_L=[0x69dc5d65,0x83d2da13,0x1f96751e,0xd70c2291,0xd2c0bee0,0xbc38b215,0x93bd81d0,0x5cb63684,0x44de1935,0x5bd89294,0xaf9b026f,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0x69dc5d65,0x83d2da13,0x1f96751e,0xd70c2291,0xd2c0bee0,0xbc38b215,0x93bd81d0,0x5cb63684,0xc4de1935,0x4ad8b294,0x2f9b026f,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x0c664162,0xd7e4083a,0x7bc6446c,0xeeaa1556,0x60673c69,0xa927517e,0x420f5331,0x21870a4c]`
- Stratum `k=2`: `CV=[0xb9a560b5,0x3f772824,0x9c896b8f,0x3f4dd5dc,0x682f1695,0xc94c614a,0xa9983dcb,0x0d088833]`, `M_L=[0x6e5fdc01,0xecba5af0,0x707306ee,0xd827000d,0x2c1a374a,0x14d123a8,0x440d4073,0x2c694e07,0xdc73ba19,0x6e5c2d35,0xd5e8cc72,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0x6e5fdc01,0xecba5af0,0x707306ee,0xd827000d,0x2c1a374a,0x14d123a8,0x440d4073,0x2c694e07,0x5c73ba19,0x5d5c4d35,0x55e8cc72,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x5b259416,0xb5c02599,0xe1d65817,0xb21e18b2,0x2ed4989d,0x3a831aa2,0x38c64270,0xadf86d82]`
- Stratum `k=3`: `CV=[0x6ccd64d2,0x50db4cbb,0x8caf2d8a,0x27a51775,0x8a9e147a,0xc8b879ce,0x1104a4b0,0xd4c491b9]`, `M_L=[0x54e558b7,0x9f80be15,0x869ce879,0xa52694ad,0x3d6729ce,0x425a241b,0xc1a248e5,0xcc0d939a,0xe60a4d90,0xdb7e43e6,0x5cb6bea1,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0x54e558b7,0x9f80be15,0x869ce879,0xa52694ad,0x3d6729ce,0x425a241b,0xc1a248e5,0xcc0d939a,0x660a4d90,0xca7e63e6,0xdcb6bea1,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x0ac00caf,0xb48b4981,0x95128671,0xad4fa34f,0xecc5ce4a,0x886ec553,0x459eb408,0x4cc1aab3]`
- Stratum `k=4`: `CV=[0x2f73b2cc,0x461be186,0xf246f597,0x528a9595,0xbb15398d,0x2da01ae1,0x22124a32,0x353018be]`, `M_L=[0xb8c124c7,0x685da929,0x30fc8a41,0x248a44f7,0x7799286d,0x87b546a2,0xc5dd75a2,0x464a99b7,0x81689d0a,0x595b94d4,0xc6ac74a2,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0xb8c124c7,0x685da929,0x30fc8a41,0x248a44f7,0x7799286d,0x87b546a2,0xc5dd75a2,0x464a99b7,0x01689d0a,0x485bb4d4,0x46ac74a2,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0xb4cf2ad8,0x00121f48,0x73c08562,0x3a87c199,0x9aea539c,0x44f9ccff,0x099a2aab,0xe364c15f]`
- Stratum `k=5`: `CV=[0xeb043ea2,0x3ba33650,0x1ce831a7,0xf2c23d5a,0x77c79ffb,0x60c9a437,0xf0ac6422,0x6f6c01f8]`, `M_L=[0x5b91027d,0x25c79a5a,0xf7b03575,0x3ad8caf0,0x4ae996f9,0x60e04df6,0x65728aba,0x9fd5f0c7,0xa71734fd,0x95b71670,0xb7ec8cac,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0x5b91027d,0x25c79a5a,0xf7b03575,0x3ad8caf0,0x4ae996f9,0x60e04df6,0x65728aba,0x9fd5f0c7,0x271734fd,0x84b73670,0x37ec8cac,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x621018c1,0x5c667768,0xe2bc9f2e,0x533261e6,0x2abdaf47,0x981d3a36,0x517ec100,0x03ab4578]`
- Stratum `k=6`: `CV=[0xeb4b4bff,0xe19a717a,0xe06a1af5,0x72ef6625,0x5753b95e,0xb1fbd25a,0x7dc28142,0xb6ce14b2]`, `M_L=[0x4b52b447,0x23acf3ef,0x4c4fe552,0x3881beec,0x381ca76c,0x658bdee4,0xee4eb8c5,0x87a68ae8,0xccc021b9,0x15924a43,0x5e055dcc,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0x4b52b447,0x23acf3ef,0x4c4fe552,0x3881beec,0x381ca76c,0x658bdee4,0xee4eb8c5,0x87a68ae8,0x4cc021b9,0x04926a43,0xde055dcc,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x0c41a2c2,0xc96ba400,0x74815ff0,0xdfa8ff7c,0xb851c43f,0x0d5f90ba,0x2d2466df,0xee5b683a]`
- Stratum `k=7`: `CV=[0xd4fb3332,0xb2cc4dcf,0xba61191f,0xe2ecd46a,0xa9957a09,0x8fad968d,0xaccfa778,0x4ed5c716]`, `M_L=[0xc52f2d8a,0xcc1855a2,0x7568ad2d,0xcda89e3c,0x8b0c3cf3,0xe32df9f5,0x829b1956,0xaeec8942,0xc04e9dbf,0x390b5758,0x8ad352e7,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc]`, `M_R=[0xc52f2d8a,0xcc1855a2,0x7568ad2d,0xcda89e3c,0x8b0c3cf3,0xe32df9f5,0x829b1956,0xaeec8942,0x404e9dbf,0x280b7758,0x0ad352e7,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc]`, `H39=[0x83b2bf39,0x080ff32c,0x805e3458,0x309725d6,0xec9f20d6,0xcbb76ac2,0x73eae8ef,0x05c75cc5]`

## Appendix G.ADV: Exhibited Freestanding Offline Advice & Acyclic Circuit Discovery (`p0_discover_advice_bounded_v20.c`)

`p0_discover_advice_bounded_v20.c` (SHA-256 `d7c0a0f32ba15c3eb1e541fa1f6977487e09a0ccbe9fee5d7360396d8f04fabe`, `603` lines, `76,803 B`) compiles freestanding (`gcc -std=c11 -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage -Wall -Wextra -Werror -Wuninitialized -c`) with `0` warnings, empty `nm -u`, `.text = 51,220 B`, `.bss = 910,336 B` (`Al = 32`, `<= 2^15` 256-bit words, `ab = 15`), `.rodata = 304 B` (`Al = 32`, incl. `140 B` `D_PROF[0..34]`), `.comment+.note+.eh_frame = 3,318 B`, peak call-chain stack `<= 3,608 B` (`p0_discover(304) -> disc_190324_core(1288) -> d_verify_fips_and_r18(1760) -> ...`, `0` recursion, `0` indirect calls; total ELF+stack **`968,786 B < 1 MiB`**, `79,790 B` headroom).

Starting ONLY from the `140 B` differential characteristic profile `D_PROF[0..34]` and `36 B` distinct sparse Δ-spec constants of the published `190324_W12_E18Z` trail (decoded word-by-word in Section 3.1 and counted inside `nonuniform_advice_log2_bytes = 9`: `256 B + 140 B + 36..76 B <= 472 B <= 512 B`, with zero index hints, zero hardcoded `S18_E_MASK/VAL`, and zero hardcoded `F_9` equations), running natively (`2x` cold `-O3` `H1 == H2` in `4.9s` and `2x` `ASan+UBSan` with `0` errors) executes `2,245,626,890` unit steps (`1,958.5x` below `CAP_DISC_STEPS = 2^42`) and proves/synthesizes:
- **Stage D1:** Dynamic `(i9_l2, i13_l2)` reverse scan recovers all 14 core words, FIPS-verifies Steps `12..17 -> (S17L, S17R)`, and derives `S18_E_MASK = 0x01153a43 / S18_E_VAL = 0x00140040` directly from `(S17L, S17R)` via exact Step-18 carry-DP (`131,072` R18, `32,768` S18 split `[16384, 16384]`).
- **Stage D2:** Sweeps neutral gauge shifts -> `best_delta = 0x3f0001b8`, `32,768` `W_11`, `128` `kap`, `4` aligned `F_0` cosets, `756` shared rows, and packs bit-exact `256 B` `ADV_MEM[8]` (SHA-256 `ea3ac01995dba32a23909c29da8526217a3e134b1b6cc656045407f33dd1559b`).
- **Stage D3 (Joint AND+XOR Acyclic Kahn-Verified & Functionally Tested):** Derives `BZ = 0x11002400`, `fixedA = 0x7ffc1c0f`, `freeA = 0x8003c3f0`, and `b2^b30=0, b0^b11=0, b3^b20=1` directly from `D_DELTA16[9]` and `-D_PROF[5] = 0x06020000`; enforces joint AND+XOR acyclicity inside `s15_lns` (`inD` propagates across both XOR and AND-gate edges); verifies `0` cycle nodes via explicit joint AND+XOR Kahn topological sort inside `lns_verify_eq`; and functionally evaluates the Kahn-sorted flat circuits on `256` valid `D_{B8,bb6}` elements (`0` FN on `S3b`, `0` FN / `0` `u`-mismatches on `ru5`) and `256 x 32` non-`D` inputs (`0` FP on `ru5`), achieving **`S3b = 1,412 xor + 403 and + 223 or = 2,038 <= 2,044` (`g = 4`, `msk = 0x70f`)** and **`ru5_p1 = 156 xor + 24 and + 10 or = 190 <= 191`, `ru5_p2 = 75 xor <= 81`** (strictly beating the `2,044 / 191 / 81` forward-directed straight-line circuits in `.text`).

```c
/* ============================================================================
 * p0_discover_advice_bounded_v20.c -- Exhibited Freestanding Offline Advice & Circuit Discovery (190324_lean_base, Appendix G.ADV)
 *  - Stage D1: Reconstructs & FIPS-verifies all 14 core words (A4..A7,E8..E11,W12..W15,G16,G17), S17L/S17R, dW[18..23]==0,
 *    and derives D19, S18_E_MASK/VAL directly from (S17L,S17R) via exact Step-18 32-bit carry-DP + NAF, from D_DELTA16[8..12]
 *    + pure 35-word 39-round differential profile D_PROF[35] (140 B, zero L2 index hints, zero output words).
 *  - Stage D2: Sweeps 256 neutral (E8,A4,W12) gauge shifts -> best_delta=0x3f0001b8, 32,768 W11s, unique mid11=0x3de,
 *    4 kap_lo11, exact 32 kap_hi10, zero-hint DP beam top-4 F0 cosets, and 756 shared rows across all 4 cosets.
 *  - Stage D3: Derives BZ, 3 F_9 parity eqs, and (fixedA,freeA) directly from D_DELTA16[9] and -D_PROF[5]; runs zero-hint
 *    GF(2) symbolic propagation + greedy guess-set + Paar CSE + joint AND+XOR acyclic 1/2-term overlap-LNS with explicit
 *    Kahn topological sort verification & 256-sample functional DAG evaluation for S3b (msk=0x70f, <=2044 gates) and ru5
 *    (P1 <=191, P2 <=81), directly reproducing online .text counts with cycle_nodes==0, 0 FN, 0 u-mismatch, and 0 FP.
 *  - Unit-step CAP_DISC_STEPS=2^42 (zero stride-skipping: CHG/CHGU(sp,1ULL) on every function entry & loop iteration);
 *    static DISC_MEM (<=1 MiB, ab=15); zero libc/FP/recursion/VLA/indirect calls; nm -u EMPTY.
 *  - Build: gcc -std=c11 -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage -Wall -Wextra -Werror -Wuninitialized -c
 * ============================================================================ */
#include <stdint.h>
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;
#define CAP_DISC_STEPS (1ULL << 42)
#define F(i,n) for(u32 i=0u;i<(n);i++)
#define B(x,k) (((x)>>(k))&1u)
#define CHG(s,c) do{if(!d_chg((s),(c))){return 0;}}while(0)
#define CHGU(s,c) do{if(!d_chg((s),(c))){return 0u;}}while(0)
#define CK(s) if(*(s)>=CAP_DISC_STEPS){return 0;}
#define CKU(s) if(*(s)>=CAP_DISC_STEPS){return 0u;}
#define FE(f,id,body) do{F(_w,LF_W){CHG(sp,1ULL);for(u64 _v=(f).w[_w];_v;_v&=(_v-1ULL)){CHG(sp,1ULL);u32 id=(_w<<6u)+d_ctz64(_v);body}}}while(0)
enum{LF_W=10u,S15_MAXA=600u,S15_MAXR=1152u,S15_HT=32768u,S15_HM=32767u,S15_MAXO=28672u,D2_NSAMP=512u,D2_BEAM=16u,LNS_W=8u,LNS_MAXN=2560u,LNS_VHT=8192u,LNS_MAXM=64u,LNS_MAXNEW=1024u};

static const u32 D_K39[20]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu};
static const u32 D_DELTA16[16]={0u,0u,0u,0u,0u,0u,0u,0u,0x80000000u,0xef002000u,0x80000000u,0xebfbcaa8u,0xffdfb000u,0u,0u,0u};
static const u32 D_PROF[35]={0x10f41dc0u,0x09800000u,0xad72f80bu,0x7ff80040u,0x1ff3fe40u,0xf9fe0000u,0xf77425c0u,0x52930817u,0x80080040u,0x200c0240u,0x0a020000u,
 0xf0f01fc0u,0x6d7072b5u,0xdcd80280u,0x787bffffu,0xb386d1f0u,0x00fac803u,0x1117e040u,0x9ef38db7u,0x7f280680u,0x89840001u,0x54793610u,0x01053803u,
 0x3ecb910cu,0x01e043dau,0xb7f60835u,0x01f8fe30u,0xe604ffb0u,0x0a802fc8u,0x7d6e32b5u,0xf1493788u,0x440ffaddu,0x3bf31fbcu,0x7a3f9d4cu,0x81080dbfu};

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
typedef struct{
 u16 a[LNS_MAXN],b[LNS_MAXN],na[LNS_MAXN],nb[LNS_MAXN],tnd[S15_MAXR],ntnd[S15_MAXR],tgt[S15_MAXR],lmap[640];
 u16 c_hd[LNS_MAXN],c_to[LNS_MAXN*3u],c_nx[LNS_MAXN*3u],stk[LNS_MAXN],avail[LNS_MAXN],vht[LNS_VHT],vsl[LNS_MAXN];
 u16 rep[LNS_MAXM][64],new_a[LNS_MAXNEW],new_b[LNS_MAXNEW],new_tgt[LNS_MAXM],rmp[LNS_MAXN+LNS_MAXNEW],rmp2[LNS_MAXN];
 u16 and_inA[512],and_inB[512],indeg[LNS_MAXN],topo[LNS_MAXN];
 u8 ist[LNS_MAXN],inR[LNS_MAXN],inD[LNS_MAXN],live[LNS_MAXN],rln[LNS_MAXM];
 u8 and_has[512],and_ra[512],and_rb[512],and_ca[512],and_cb[512];
 u64 vc[LNS_MAXN][LNS_W],ref_vc[S15_MAXR][LNS_W],eval_v[LNS_MAXN];
}s15_lns_t;
typedef struct{
 lf_t aa[S15_MAXA],ab[S15_MAXA],bc[32][11],ru_u[32];sym_t sb,st,tmp;
 u16 hc[S15_HT],ho[S15_MAXO],ties[4096],rdat[S15_MAXR][32],a_rawA[S15_MAXA],a_rawB[S15_MAXA],p1_and_gid[32];
 u32 hk[S15_HT],brow[32],eqm[13],bz,fixedA,freeA,test_u[256],test_Y[256],fp_Y[64],fp_bm[64],fp_and[64],n_p1_and,n_fp_cand;
 u64 p1_and_val[4][32];
 u8 act[S15_MAXA],a_isrowA[S15_MAXA],a_isrowB[S15_MAXA],eqc[13],rlen[S15_MAXR],gs_ty[16][5],gs_bt[16][5],f9_lo[4],f9_hi[4],f9_rhs[4],f9_np,ngs,best_g;
 u32 na,bv;s15_lns_t lns;
}s15_t;
typedef struct{u32 dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMaj[19],dW[19],rpm[32],req_m[64],rows[32],vecs[24],a_pm[3][32],e_pm[3][32];u8 rpr[32],rph[32],req_r[64],a_pr[3][32],e_pr[3][32],a_ph[3][32],e_ph[3][32];u32 e9_l[64],e10_l[64],e11_l[64],e12_l[64],e13_l[64],a9_l[64],a13_l[64],e17_l[256],ec_e9[64],ec_e10[64],ec_e11[64],ec_e12[64],ec_e13[64],ws[3][64],as[3][64],es[3][64],A[19],E[19],W[19];}d1_scr_t;
typedef struct{u32 samp_a3[D2_NSAMP],samp_c6[D2_NSAMP],samp_e7[D2_NSAMP],b_eta[D2_BEAM],nb_eta[D2_BEAM*2u],e8_list[256];u64 nb_sc[D2_BEAM*2u];u32 dp_cur[D2_BEAM][D2_NSAMP][4],dp_nxt[D2_BEAM*2u][D2_NSAMP][4];u8 mid_seen[2048],lo_seen[2048],hi_seen[1024],row_bm[4][1024];}d2_scr_t;
typedef struct{union{d1_scr_t d1;d2_scr_t d2;s15_t s15;}u;u32 e8_pm[32];u8 e8_pr[32],e8_ph[32];u32 dE8,xE8,dS1_8,dE9,dE10,dCh10,dCh11,dW11,dW12;u32 A4,A5,A6,A7,A8,E8,E9,E10,E11,F8,F9,F10,F11,W12,W13,W14,W15,G16,G17,S17L[8],S17R[8],s18_mask,s18_val,d19,r2m,r2v,w_fix_m,w_fix_v,best_delta,F0_cosets[4];u32 out_mid11,out_kap_lo11[4],out_n_va3,out_n_hi10,out_n_rows,out_s3b_g,out_s3b_msk,out_s3b_xor,out_s3b_and,out_s3b_or,out_s3b_tot;u32 out_ru5_p1_xor,out_ru5_p1_and,out_ru5_p1_or,out_ru5_p1_tot,out_ru5_p2_xor,out_ru5_p2_tot;u64 out_steps,out_adv[8][4];}disc_mem_t;
static disc_mem_t DISC_MEM;
_Static_assert(sizeof(disc_mem_t)<=32768u*32u,"DISC_MEM <= 2^15 u256 words (ab=15)");

/* ---- Stage D1: NAF, GF(2) RREF, Ch/Maj Depth-Indexed Cursors, Step-18 Carry-DP & FIPS Verification ---- */
static int d_naf32(u32 x,u32 *pos_o,u32 *neg_o,u64 *sp){
 CHG(sp,1ULL);int neg_s=(B(x,31u)!=0u);u64 v=neg_s?((1ULL<<32u)-(u64)x):(u64)x;u32 pos=0u,neg=0u;
 for(u32 b=0u;b<32u&&v!=0ULL;b++){CHG(sp,1ULL);if(v&1ULL){u32 m4=(u32)(v&3ULL);if(m4==1u){if(neg_s){neg|=(1u<<b);}else{pos|=(1u<<b);}v-=1ULL;}else{if(neg_s){pos|=(1u<<b);}else{neg|=(1u<<b);}v+=1ULL;}}v>>=1u;}
 *pos_o=pos;*neg_o=neg;return 1;}
static int d_rref(d1_scr_t *d,u32 dx,u32 xx,int q,u32 dl,u32 pm[32],u8 pr[32],u8 ph[32],u64 *sp){
 CHG(sp,1ULL);u32 n=0u,c=xx^dx,cy=d_S(xx,q)^dl;F(b,31u){CHG(sp,1ULL);if(B(dx,b)!=B(c,b)){d->req_m[n]=(1u<<b);d->req_r[n++]=(u8)B(c,b+1u);}}F(b,32u){CHG(sp,1ULL);d->rows[b]=0u;}
 F(j,32u){CHG(sp,1ULL);u32 v=d_S(1u<<j,q);F(b,32u){CHG(sp,1ULL);if(B(v,b)){d->rows[b]|=(1u<<j);}}}
 F(b,31u){CHG(sp,1ULL);if(B(dl,b)!=B(cy,b)){d->req_m[n]=d->rows[b];d->req_r[n++]=(u8)B(cy,b+1u);}}F(b,32u){CHG(sp,1ULL);pm[b]=0u;pr[b]=ph[b]=0u;}
 F(i,n){CHG(sp,1ULL);u32 mv=d->req_m[i];u8 rv=d->req_r[i];while(mv){CHG(sp,1ULL);u32 hi=d_msb(mv);if(ph[hi]){mv^=pm[hi];rv^=pr[hi];}else{pm[hi]=mv;pr[hi]=rv;ph[hi]=1u;break;}}if(!mv&&rv){return 0;}}return 1;}
static u32 d_basis(u32 pm[32],u8 pr[32],const u8 ph[32],u32 *bo,u32 vecs[24],u64 *sp){
 CHGU(sp,1ULL);F(hi,32u){CHGU(sp,1ULL);if(ph[hi]){F(h2,32u){CHGU(sp,1ULL);if(h2!=hi&&ph[h2]&&B(pm[h2],hi)){pm[h2]^=pm[hi];pr[h2]^=pr[hi];}}}}
 u32 base=0u,nf=0u;F(hi,32u){CHGU(sp,1ULL);if(ph[hi]&&pr[hi]){base|=(1u<<hi);}}
 F(fb,32u){CHGU(sp,1ULL);if(!ph[fb]){u32 v=(1u<<fb);F(hi,32u){CHGU(sp,1ULL);if(ph[hi]&&B(pm[hi],fb)){v|=(1u<<hi);}}if(nf<24u){vecs[nf++]=v;}}}*bo=base;return nf;}
static u32 d_enum(d1_scr_t *d,u32 dx,u32 xx,int q,u32 dl,u32 out[],u32 mx,u64 *sp){
 CHGU(sp,1ULL);if(!d_rref(d,dx,xx,q,dl,d->rpm,d->rpr,d->rph,sp)){return 0u;}u32 base=0u,nf=d_basis(d->rpm,d->rpr,d->rph,&base,d->vecs,sp),cnt=1u;out[0]=base;
 F(k,nf){CHGU(sp,1ULL);if(cnt*2u>mx){return 0u;}F(i,cnt){CHGU(sp,1ULL);out[cnt+i]=out[i]^d->vecs[k];}cnt<<=1;}u32 n=0u;F(i,cnt){CHGU(sp,1ULL);if(d_chk(out[i],dx,xx,dl,q)){out[n++]=out[i];}}return n;}
static u32 d_ch_x(d1_scr_t *d,u32 dx,u32 xx,u32 dl,u32 y,u32 dy,u32 z,u32 dz,u32 tgt,u32 out[],u32 mx,u64 *sp){
 CHGU(sp,1ULL);if(!d_rref(d,dx,xx,1,dl,d->rpm,d->rpr,d->rph,sp)){return 0u;}u32 yp=y+dy,zp=z+dz,val[33],n=0u;u8 ch[32],br[33];F(i,32u){CHGU(sp,1ULL);ch[i]=0u;}val[0]=0u;br[0]=0u;int b=0;
 while(b>=0&&n<mx){CHGU(sp,1ULL);if(b==32){if(d_chk(val[32],dx,xx,dl,1)&&d_dch(val[32],dx,y,dy,z,dz)==tgt){out[n++]=val[32];}b--;continue;}
  if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,xb=ch[b]++,nv=val[b]|(xb<<u);if(d->rph[b]&&d_par(nv&d->rpm[b])!=d->rpr[b]){continue;}
  int df=(int)B((xb^B(xx,u))?yp:zp,u)-(int)B(xb?y:z,u)-(int)br[b];if((u32)(df&1)!=B(tgt,u)){continue;}val[b+1]=nv;br[b+1]=(u8)(df<0);if(b+1<32){ch[b+1]=0u;}b++;}return n;}
static int d_next_ch_z(const u32 pm[32],const u8 pr[32],const u8 ph[32],u32 dz,u32 xz,u32 dl,u32 x,u32 dx,u32 y,u32 dy,u32 tgt,chz_cur_t *c,u32 *zo,u64 *sp){
 CHG(sp,1ULL);u32 xp=x+dx,yp=y+dy;int b;if(!c->st){c->st=1;c->val[0]=0u;c->br[0]=0u;F(i,32u){CHG(sp,1ULL);c->ch[i]=0u;}b=0;}else{b=31;}
 while(b>=0){CHG(sp,1ULL);if(b==32){if(d_chk(c->val[32],dz,xz,dl,1)&&d_dch(x,dx,y,dy,c->val[32],dz)==tgt){*zo=c->val[32];return 1;}b--;continue;}
  if(c->ch[b]>=2u){c->ch[b]=0u;b--;continue;}u32 u=(u32)b,zb=c->ch[b]++,nv=c->val[b]|(zb<<u);if(ph[b]&&d_par(nv&pm[b])!=pr[b]){continue;}
  int df=(int)(B(xp,u)?B(yp,u):(zb^B(xz,u)))-(int)(B(x,u)?B(y,u):zb)-(int)c->br[b];if((u32)(df&1)!=B(tgt,u)){continue;}c->val[b+1]=nv;c->br[b+1]=(u8)(df<0);if(b+1<32){c->ch[b+1]=0u;}b++;}return 0;}
static int d_m12_prefilter(const d1_scr_t *d,u32 a13,u32 a9,u32 *xm_o,u32 *zm_o,u64 *sp){
 CHG(sp,1ULL);u32 a13p=a13+d->dA[13],a9p=a9+d->dA[9];u8 fr[33],br[33];F(i,33u){CHG(sp,1ULL);fr[i]=0u;br[i]=0u;}fr[0]=1u;
 F(b,32u){CHG(sp,1ULL);u32 b13=B(a13,b),b13p=B(a13p,b),b9=B(a9,b),b9p=B(a9p,b),d14=B(d->dMaj[14],b),d13=B(d->dMaj[13],b),d12=B(d->dMaj[12],b),x10=B(d->xA[10],b),x12=B(d->xA[12],b),f0=(x12&&B(d->dA[12],b));
  F(s,8u){CHG(sp,1ULL);if(!B(fr[b],s)){continue;}F(b12,2u){CHG(sp,1ULL);if(f0&&b12){continue;}u32 b12p=b12^x12;
   F(ab,4u){CHG(sp,1ULL);u32 u10=ab&1u,u11=ab>>1u,u10p=u10^x10;if(b==0u&&u10!=0u){continue;}u32 bm=(b12&u11)^(b12&u10)^(u11&u10);
    int f3=(int)((b12p&u11)^(b12p&u10p)^(u11&u10p))-(int)bm-(int)((s>>1u)&1u);if((u32)(f3&1)!=d13){continue;}
    int f4=(int)((b13p&b12p)^(b13p&u11)^(b12p&u11))-(int)((b13&b12)^(b13&u11)^(b12&u11))-(int)(s>>2u);if((u32)(f4&1)!=d14){continue;}
    int f2=(int)((u11&u10p)^(u11&b9p)^(u10p&b9p))-(int)((u11&u10)^(u11&b9)^(u10&b9))-(int)(s&1u);if((u32)(f2&1)!=d12){continue;}
    fr[b+1u]|=(u8)(1u<<(((f4<0)<<2)|((f3<0)<<1)|(f2<0)));}}}}
 br[32]=0xffu;u32 cx=0u,cm=0u;
 for(int b=31;b>=0;b--){CHG(sp,1ULL);u32 u=(u32)b,b13=B(a13,u),b13p=B(a13p,u),b9=B(a9,u),b9p=B(a9p,u),d14=B(d->dMaj[14],u),d13=B(d->dMaj[13],u),d12=B(d->dMaj[12],u),x10=B(d->xA[10],u),x12=B(d->xA[12],u),f0=(x12&&B(d->dA[12],u));
  F(s,8u){CHG(sp,1ULL);if(!B(fr[u],s)){continue;}F(b12,2u){CHG(sp,1ULL);if(f0&&b12){continue;}u32 b12p=b12^x12;
   F(ab,4u){CHG(sp,1ULL);u32 u10=ab&1u,u11=ab>>1u,u10p=u10^x10;if(u==0u&&u10!=0u){continue;}u32 bm=(b12&u11)^(b12&u10)^(u11&u10);
    int f3=(int)((b12p&u11)^(b12p&u10p)^(u11&u10p))-(int)bm-(int)((s>>1u)&1u);if((u32)(f3&1)!=d13){continue;}
    int f4=(int)((b13p&b12p)^(b13p&u11)^(b12p&u11))-(int)((b13&b12)^(b13&u11)^(b12&u11))-(int)(s>>2u);if((u32)(f4&1)!=d14){continue;}
    int f2=(int)((u11&u10p)^(u11&b9p)^(u10p&b9p))-(int)((u11&u10)^(u11&b9)^(u10&b9))-(int)(s&1u);if((u32)(f2&1)!=d12){continue;}
    u32 ns=(u32)(((f4<0)<<2)|((f3<0)<<1)|(f2<0));if(B(br[u+1u],ns)){br[u]|=(u8)(1u<<s);if(bm^b12){cx|=(1u<<u);}if(bm){cm|=(1u<<u);}}}}}}
 *xm_o=~cx;*zm_o=~cm;return (br[0]&1u)!=0u;}
static int d_has_a1011(const d1_scr_t *d,u32 a13,u32 a12,u32 a9,u32 M12,u64 *sp){
 CHG(sp,1ULL);u32 a13p=a13+d->dA[13],a9p=a9+d->dA[9];u8 r=1u;F(b,32u){CHG(sp,1ULL);u32 b12=B(a12,b),b12p=b12^B(d->xA[12],b),bm=B(M12,b),b13=B(a13,b),b13p=B(a13p,b),b9=B(a9,b),b9p=B(a9p,b),d14=B(d->dMaj[14],b),d13=B(d->dMaj[13],b),d12=B(d->dMaj[12],b),x10=B(d->xA[10],b);u8 nr=0u;
  F(ab,4u){CHG(sp,1ULL);u32 u10=ab&1u,u11=ab>>1u,u10p=u10^x10;if(((b12&u11)^(b12&u10)^(u11&u10))!=bm){continue;}
   int m13=(int)((b12p&u11)^(b12p&u10p)^(u11&u10p))-(int)bm,m14=(int)((b13p&b12p)^(b13p&u11)^(b12p&u11))-(int)((b13&b12)^(b13&u11)^(b12&u11)),m12=(int)((u11&u10p)^(u11&b9p)^(u10p&b9p))-(int)((u11&u10)^(u11&b9)^(u10&b9));
   F(s,8u){CHG(sp,1ULL);if(B(r,s)){int f4=m14-(int)(s>>2u),f3=m13-(int)((s>>1u)&1u),f2=m12-(int)(s&1u);if((u32)(f4&1)==d14&&(u32)(f3&1)==d13&&(u32)(f2&1)==d12){nr|=(u8)(1u<<(((f4<0)<<2)|((f3<0)<<1)|(f2<0)));}}}}r=nr;if(!r){return 0;}}return 1;}
static int d_next_a1011(const d1_scr_t *d,u32 a13,u32 a12,u32 a9,u32 M12,const u32 pm10[32],const u8 pr10[32],const u8 ph10[32],a1011_cur_t *c,u32 *a10o,u32 *a11o,u64 *sp){
 CHG(sp,1ULL);u32 a13p=a13+d->dA[13],a9p=a9+d->dA[9];int b;if(!c->st){c->st=1;c->a10[0]=c->a11[0]=0u;c->b14[0]=c->b13[0]=c->b12[0]=0u;F(i,32u){CHG(sp,1ULL);c->ch[i]=0u;}b=0;}else{b=31;}
 while(b>=0){CHG(sp,1ULL);if(b==32){*a10o=c->a10[32];*a11o=c->a11[32];return 1;}if(c->ch[b]>=4u){c->ch[b]=0u;b--;continue;}
  u32 u=(u32)b,ab=c->ch[b]++,u10=ab&1u,u11=ab>>1u,u10p=u10^B(d->xA[10],u),b12=B(a12,u),b12p=b12^B(d->xA[12],u),bm=B(M12,u);
  if(((b12&u11)^(b12&u10)^(u11&u10))!=bm){continue;}
  u32 na10=c->a10[b]|(u10<<u);if(ph10[b]&&d_par(na10&pm10[b])!=pr10[b]){continue;}
  int f3=(int)((b12p&u11)^(b12p&u10p)^(u11&u10p))-(int)bm-(int)c->b13[b];if((u32)(f3&1)!=B(d->dMaj[13],u)){continue;}u32 b13=B(a13,u),b13p=B(a13p,u),b9=B(a9,u),b9p=B(a9p,u);
  int f4=(int)((b13p&b12p)^(b13p&u11)^(b12p&u11))-(int)((b13&b12)^(b13&u11)^(b12&u11))-(int)c->b14[b];if((u32)(f4&1)!=B(d->dMaj[14],u)){continue;}
  int f2=(int)((u11&u10p)^(u11&b9p)^(u10p&b9p))-(int)((u11&u10)^(u11&b9)^(u10&b9))-(int)c->b12[b];if((u32)(f2&1)!=B(d->dMaj[12],u)){continue;}
  c->a10[b+1]=na10;c->a11[b+1]=c->a11[b]|(u11<<u);c->b14[b+1]=(u8)(f4<0);c->b13[b+1]=(u8)(f3<0);c->b12[b+1]=(u8)(f2<0);if(b+1<32){c->ch[b+1]=0u;}b++;}return 0;}
static u32 d_step_w(d1_scr_t *d,u32 r,u64 *sp){
 CHGU(sp,1ULL);u32 A1=d->A[r-1u],A2=d->A[r-2u],A3=d->A[r-3u],E1=d->E[r-1u],E2=d->E[r-2u],E3=d->E[r-3u],t1=d->E[r-4u]+d_S1(E1)+d_ch(E1,E2,E3)+D_K39[r],ba=t1+d_S0(A1)+d_maj(A1,A2,A3),be=d->A[r-4u]+t1;
 if(d_dch(E1,d->dE[r-1u],E2,d->dE[r-2u],E3,d->dE[r-3u])!=d->dCh[r]||d_dmaj(A1,d->dA[r-1u],A2,d->dA[r-2u],A3,d->dA[r-3u])!=d->dMaj[r]){return 0u;}
 u32 Ap1=A1+d->dA[r-1u],Ap2=A2+d->dA[r-2u],Ep1=E1+d->dE[r-1u],Ep2=E2+d->dE[r-2u],idx=r-14u,nsol=0u,wl[33];u8 ch[32],ca[33],ce[33],cc[33],cm[33];F(i,32u){CHGU(sp,1ULL);ch[i]=0u;}wl[0]=0u;ca[0]=ce[0]=cc[0]=cm[0]=0u;int b=0;
 while(b>=0&&nsol<64u){CHGU(sp,1ULL);if(b==32){u32 wv=wl[32],ar=ba+wv,er=be+wv;
   if(d_chk(ar,d->dA[r],d->xA[r],d->dS0[r],0)&&d_chk(er,d->dE[r],d->xE[r],d->dS1[r],1)&&(r!=16u||(d_s1(wv+d->dW[16])-d_s1(wv))==(0u-d->dW[11]))){d->ws[idx][nsol]=wv;d->as[idx][nsol]=ar;d->es[idx][nsol]=er;nsol++;}b--;continue;}
  if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,wb=ch[b]++,sa=B(ba,u)+wb+ca[b],se=B(be,u)+wb+ce[b],nw=wl[b]|(wb<<u);
  if((d->a_ph[idx][b]&&d_par((ba+nw)&d->a_pm[idx][b])!=d->a_pr[idx][b])||(d->e_ph[idx][b]&&d_par((be+nw)&d->e_pm[idx][b])!=d->e_pr[idx][b])){continue;}
  u32 eb=se&1u,ab=sa&1u,ep=eb^B(d->xE[r],u),ap=ab^B(d->xA[r],u);int dfc=(int)B(ep?Ep1:Ep2,u)-(int)B(eb?E1:E2,u)-(int)cc[b];if((u32)(dfc&1)!=B(d->dCh[r+1u],u)){continue;}
  int dfm=(int)B(ap?(Ap1|Ap2):(Ap1&Ap2),u)-(int)B(ab?(A1|A2):(A1&A2),u)-(int)cm[b];if((u32)(dfm&1)!=B(d->dMaj[r+1u],u)){continue;}
  wl[b+1]=nw;ca[b+1]=(u8)(sa>>1u);ce[b+1]=(u8)(se>>1u);cc[b+1]=(u8)(dfc<0);cm[b+1]=(u8)(dfm<0);if(b+1<32){ch[b+1]=0u;}b++;}return nsol;}
static int d_s14_17(d1_scr_t *d,u32 n17,u64 *sp){
 CHG(sp,1ULL);u32 z0=0u-d->dA[16],n14=d_step_w(d,14u,sp);F(i4,n14){CHG(sp,1ULL);d->A[14]=d->as[0][i4];d->E[14]=d->es[0][i4];d->W[14]=d->ws[0][i4];u32 n15=d_step_w(d,15u,sp);
  F(i5,n15){CHG(sp,1ULL);d->A[15]=d->as[1][i5];d->E[15]=d->es[1][i5];d->W[15]=d->ws[1][i5];u32 n16=d_step_w(d,16u,sp);
   F(i6,n16){CHG(sp,1ULL);d->A[16]=d->as[2][i6];d->E[16]=d->es[2][i6];d->W[16]=d->ws[2][i6];if((d_s0(d->W[16]+d->dW[16])-d_s0(d->W[16])+z0)!=0u){continue;}
    u32 t1=d->E[13]+d_S1(d->E[16])+d_ch(d->E[16],d->E[15],d->E[14])+D_K39[17],ba=t1+d_S0(d->A[16])+d_maj(d->A[16],d->A[15],d->A[14]),be=d->A[13]+t1;
    F(i7,n17){CHG(sp,1ULL);u32 e17=d->e17_l[i7],w17=e17-be,a17=ba+w17;if((d_s1(w17+d->dW[17])-d_s1(w17))!=(0u-d->dW[12])||(d_s0(w17+d->dW[17])-d_s0(w17)+d->dW[16])!=0u){continue;}
     if(d_dch(e17,d->dE[17],d->E[16],d->dE[16],d->E[15],d->dE[15])==d->dCh[18]&&d_dmaj(a17,0u,d->A[16],d->dA[16],d->A[15],d->dA[15])==d->dMaj[18]){d->A[17]=a17;d->E[17]=e17;d->W[17]=w17;return 1;}}}}}return 0;}
static void d_fips_step(const u32 st[8],u32 k,u32 w,u32 out[8]){u32 t1=st[7]+d_S1(st[4])+d_ch(st[4],st[5],st[6])+k+w,t2=d_S0(st[0])+d_maj(st[0],st[1],st[2]);out[0]=t1+t2;out[1]=st[0];out[2]=st[1];out[3]=st[2];out[4]=st[3]+t1;out[5]=st[4];out[6]=st[5];out[7]=st[6];}
static int d2_derive_r2(u32 e9,u32 f9,u32 e8,u32 f8,u32 dCh10,u32 *rmo,u32 *rvo,u64 *sp){
 CHG(sp,1ULL);u32 rm=e9^f9,rv=0u,br=0u;F(b,32u){CHG(sp,1ULL);u32 c0=B(e9,b),c1=B(f9,b),e8b=B(e8,b),f8b=B(f8,b),tb=B(dCh10,b);
  if(c0!=c1){int fnd=0;F(q,2u){CHG(sp,1ULL);int df=(int)(c1?f8b:q)-(int)(c0?e8b:q)-(int)br;if((u32)(df&1)==tb){if(q){rv|=(1u<<b);}br=(u32)(df<0);fnd=1;break;}}if(!fnd){return 0;}}
  else{int df=(int)(c0?((int)f8b-(int)e8b):0)-(int)br;if((u32)(df&1)!=tb){return 0;}br=(u32)(df<0);}}*rmo=rm;*rvo=rv;return 1;}
static int d_derive_s18_mask(disc_mem_t *m,u64 *sp){
 CHG(sp,1ULL);
 u32 t1L=m->S17L[7]+d_S1(m->S17L[4])+d_ch(m->S17L[4],m->S17L[5],m->S17L[6])+D_K39[18],t1R=m->S17R[7]+d_S1(m->S17R[4])+d_ch(m->S17R[4],m->S17R[5],m->S17R[6])+D_K39[18];
 u32 t2L=d_S0(m->S17L[0])+d_maj(m->S17L[0],m->S17L[1],m->S17L[2]),t2R=d_S0(m->S17R[0])+d_maj(m->S17R[0],m->S17R[1],m->S17R[2]);
 if(((t1R+t2R)-(t1L+t2L))!=0x80000000u||(m->S17R[3]+t1R)!=(m->S17L[3]+t1L)){return 0;}
 u32 c18=t2L-m->S17L[3],dC=m->S17R[2]-m->S17L[2],dG=m->S17R[6]-m->S17L[6],s0h=d_S0(0x80000000u),s0b[3],ns0=0u;
 F(b,32u){CHG(sp,1ULL);if(B(s0h,b)&&ns0<3u){s0b[ns0++]=b;}}if(ns0!=3u){return 0;}
 u8 taps[32];F(b,32u){CHG(sp,1ULL);taps[b]=0u;}
 F(i,3u){CHG(sp,1ULL);u32 p=s0b[i];taps[(p+2u)&31u]|=(u8)(1u<<i);taps[(p+13u)&31u]|=(u8)(1u<<i);taps[(p+22u)&31u]|=(u8)(1u<<i);}
 u32 n_sat=0u,win_sm=0u,win_d19=0u,win_ndc=0u,win_cnt=0u,win_z1725=0u,dp0[64],dp1[64],ndp0[64],ndp1[64];
 F(sm,8u){CHG(sp,1ULL);u32 sv=(B(sm,0u)<<s0b[0])|(B(sm,1u)<<s0b[1])|(B(sm,2u)<<s0b[2]),dS0_18=(sv^s0h)-sv,dt1=0u-dS0_18,d19_c=dC+dt1,ndc_c=dt1-dG;
  F(k,64u){CHG(sp,1ULL);dp0[k]=0u;dp1[k]=0u;}dp0[0]=1u;dp1[0]=1u;
  F(b,32u){CHG(sp,1ULL);u32 cb=B(c18,b),tp=taps[b],eR=B(m->S17R[4],b),fR=B(m->S17R[5],b),eL=B(m->S17L[4],b),fL=B(m->S17L[5],b),aR=B(m->S17R[0],b),bR=B(m->S17R[1],b),aL=B(m->S17L[0],b),bL=B(m->S17L[1],b),tc=B(ndc_c,b);
   F(k,64u){CHG(sp,1ULL);ndp0[k]=0u;ndp1[k]=0u;}
   F(st,64u){CHG(sp,1ULL);u32 v0=dp0[st],v1=dp1[st];if(!(v0|v1)){continue;}u32 ca=(st>>5u)&1u,bc=(st>>4u)&1u,bm=(st>>3u)&1u,pm=st&7u;
    F(eb,2u){CHG(sp,1ULL);int dc=(int)(eb?eR:fR)-(int)(eb?eL:fL)-(int)bc;if((u32)(dc&1)!=tc){continue;}
     u32 sa=eb+cb+ca,ab=sa&1u,abR=ab^(b==31u);int dm=(int)((abR&aR)^(abR&bR)^(aR&bR))-(int)((ab&aL)^(ab&bL)^(aL&bL))-(int)bm;if((dm&1)!=0){continue;}
     u32 nst=((sa>>1u)<<5u)|((u32)(dc<0)<<4u)|((u32)(dm<0)<<3u)|(pm^(ab?tp:0u));ndp0[nst]+=v0;if(!((b==17u||b==25u)&&eb)){ndp1[nst]+=v1;}}}
   F(k,64u){CHG(sp,1ULL);dp0[k]=ndp0[k];dp1[k]=ndp1[k];}}
  u32 tot=0u,totz=0u;F(st,64u){CHG(sp,1ULL);if((st&7u)==sm){tot+=dp0[st];totz+=dp1[st];}}
  if(tot){n_sat++;win_sm=sm;win_d19=d19_c;win_ndc=ndc_c;win_cnt=tot;win_z1725=totz;}}
 if(n_sat!=1u||win_cnt!=131072u||win_z1725!=131072u){return 0;}
 u8 fwd[33],bwd[33];F(i,33u){CHG(sp,1ULL);fwd[i]=0u;bwd[i]=0u;}fwd[0]=1u;
 F(b,32u){CHG(sp,1ULL);u32 eR=B(m->S17R[4],b),fR=B(m->S17R[5],b),eL=B(m->S17L[4],b),fL=B(m->S17L[5],b),tc=B(win_ndc,b);
  F(bc,2u){CHG(sp,1ULL);if(!B(fwd[b],bc)){continue;}F(eb,2u){CHG(sp,1ULL);int dc=(int)(eb?eR:fR)-(int)(eb?eL:fL)-(int)bc;if((u32)(dc&1)==tc){fwd[b+1u]|=(u8)(1u<<(dc<0));}}}}
 bwd[32]=3u;for(int b=31;b>=0;b--){CHG(sp,1ULL);u32 u=(u32)b,eR=B(m->S17R[4],u),fR=B(m->S17R[5],u),eL=B(m->S17L[4],u),fL=B(m->S17L[5],u),tc=B(win_ndc,u);
  F(bc,2u){CHG(sp,1ULL);F(eb,2u){CHG(sp,1ULL);int dc=(int)(eb?eR:fR)-(int)(eb?eL:fL)-(int)bc;if((u32)(dc&1)==tc&&B(bwd[u+1u],(u32)(dc<0))){bwd[u]|=(u8)(1u<<bc);}}}}
 u32 ch_and=0u,ch_or=0u;F(b,32u){CHG(sp,1ULL);u32 eR=B(m->S17R[4],b),fR=B(m->S17R[5],b),eL=B(m->S17L[4],b),fL=B(m->S17L[5],b),tc=B(win_ndc,b),c0=0u,c1=0u;
  F(bc,2u){CHG(sp,1ULL);if(!B(fwd[b],bc)){continue;}F(eb,2u){CHG(sp,1ULL);int dc=(int)(eb?eR:fR)-(int)(eb?eL:fL)-(int)bc;if((u32)(dc&1)==tc&&B(bwd[b+1u],(u32)(dc<0))){if(eb){c1=1u;}else{c0=1u;}}}}
  if(!c0&&!c1){return 0;}if(c1&&!c0){ch_and|=(1u<<b);}if(c1){ch_or|=(1u<<b);}}
 u32 ch_mask=~(ch_or^ch_and),ch_val=ch_and,yp=0u,yn=0u;if(!d_naf32(win_d19,&yp,&yn,sp)){return 0;}u32 y0=yp|yn;
 if((m->S17L[4]&y0)!=(m->S17R[4]&y0)){return 0;}u32 sm_out=ch_mask|y0,sv_out=ch_val|(m->S17L[4]&y0);
 F(k,64u){CHG(sp,1ULL);dp0[k]=0u;dp1[k]=0u;}dp0[0]=1u;dp1[0]=1u;
 F(b,32u){CHG(sp,1ULL);u32 cb=B(c18,b),tp=taps[b],eR=B(m->S17R[4],b),fR=B(m->S17R[5],b),eL=B(m->S17L[4],b),fL=B(m->S17L[5],b),aR=B(m->S17R[0],b),bR=B(m->S17R[1],b),aL=B(m->S17L[0],b),bL=B(m->S17L[1],b),tc=B(win_ndc,b),mf=B(sm_out,b),mv=B(sv_out,b);
  F(k,64u){CHG(sp,1ULL);ndp0[k]=0u;ndp1[k]=0u;}
  F(st,64u){CHG(sp,1ULL);u32 v0=dp0[st],v1=dp1[st];if(!(v0|v1)){continue;}u32 ca=(st>>5u)&1u,bc=(st>>4u)&1u,bm=(st>>3u)&1u,pm=st&7u;
   F(eb,2u){CHG(sp,1ULL);if(mf&&eb!=mv){continue;}int dc=(int)(eb?eR:fR)-(int)(eb?eL:fL)-(int)bc;if((u32)(dc&1)!=tc){continue;}
    u32 sa=eb+cb+ca,ab=sa&1u,abR=ab^(b==31u);int dm=(int)((abR&aR)^(abR&bR)^(aR&bR))-(int)((ab&aL)^(ab&bL)^(aL&bL))-(int)bm;if((dm&1)!=0){continue;}
    u32 nst=((sa>>1u)<<5u)|((u32)(dc<0)<<4u)|((u32)(dm<0)<<3u)|(pm^(ab?tp:0u));if(!(b==26u&&eb)){ndp0[nst]+=v0;}if(!(b==26u&&!eb)){ndp1[nst]+=v1;}}}
  F(k,64u){CHG(sp,1ULL);dp0[k]=ndp0[k];dp1[k]=ndp1[k];}}
 u32 sc0=0u,sc1=0u;F(st,64u){CHG(sp,1ULL);if((st&7u)==win_sm){sc0+=dp0[st];sc1+=dp1[st];}}if(sc0!=16384u||sc1!=16384u){return 0;}
 m->s18_mask=sm_out;m->s18_val=sv_out;m->d19=win_d19;return 1;}
static int d_verify_fips_and_r18(disc_mem_t *m,u64 *sp){
 CHG(sp,1ULL);u32 sL[8]={m->A7,m->A6,m->A5,m->A4,m->E11,m->E10,m->E9,m->E8},sR[8]={m->A7,m->A6,m->A5,m->A4,m->F11,m->F10,m->F9,m->F8},nL[8],nR[8],aL[12],aR[12],eL[12],eR[12];
 F(i,12u){CHG(sp,1ULL);aL[i]=aR[i]=eL[i]=eR[i]=0u;}aL[4]=aR[4]=m->A4;aL[5]=aR[5]=m->A5;aL[6]=aR[6]=m->A6;aL[7]=aR[7]=m->A7;eL[8]=m->E8;eL[9]=m->E9;eL[10]=m->E10;eL[11]=m->E11;eR[8]=m->F8;eR[9]=m->F9;eR[10]=m->F10;eR[11]=m->F11;
 for(u32 t=8u;t<=11u;t++){CHG(sp,1ULL);aL[t]=(eL[t]-aL[t-4u])+d_S0(aL[t-1u])+d_maj(aL[t-1u],aL[t-2u],aL[t-3u]);aR[t]=(eR[t]-aR[t-4u])+d_S0(aR[t-1u])+d_maj(aR[t-1u],aR[t-2u],aR[t-3u]);}
 sL[0]=aL[11];sL[1]=aL[10];sL[2]=aL[9];sL[3]=aL[8];sR[0]=aR[11];sR[1]=aR[10];sR[2]=aR[9];sR[3]=aR[8];const u32 wL[6]={m->W12,m->W13,m->W14,m->W15,m->G16,m->G17},dw[6]={D_DELTA16[12],0u,0u,0u,D_DELTA16[9],D_DELTA16[10]};
 F(i,6u){CHG(sp,1ULL);d_fips_step(sL,D_K39[12u+i],wL[i],nL);d_fips_step(sR,D_K39[12u+i],wL[i]+dw[i],nR);F(j,8u){CHG(sp,1ULL);sL[j]=nL[j];sR[j]=nR[j];}}F(j,8u){CHG(sp,1ULL);if(sL[j]!=m->S17L[j]||sR[j]!=m->S17R[j]){return 0;}}
 if((d_s1(m->G16+D_DELTA16[9])-d_s1(m->G16)+D_DELTA16[11])!=0u||(d_s1(m->G17+D_DELTA16[10])-d_s1(m->G17)+D_DELTA16[12])!=0u){return 0;}
 u32 z0=0u-D_PROF[5];if((d_s0(m->W12+D_DELTA16[12])-d_s0(m->W12)+D_DELTA16[11])!=0u||(d_s0(m->G16+D_DELTA16[9])-d_s0(m->G16)+z0)!=0u||(d_s0(m->G17+D_DELTA16[10])-d_s0(m->G17)+D_DELTA16[9])!=0u){return 0;}
 int w8_ok=0;F(k,64u){CHG(sp,1ULL);u32 w8=k*0x9e3779b9u;if((d_s0(w8+D_DELTA16[8])-d_s0(w8)+D_DELTA16[9])==0u){w8_ok=1;break;}}if(!w8_ok||!d_derive_s18_mask(m,sp)){return 0;}
 u32 e18_0=m->S17L[3]+m->S17L[7]+d_S1(m->S17L[4])+d_ch(m->S17L[4],m->S17L[5],m->S17L[6])+D_K39[18],sm=m->s18_mask,sv=m->s18_val;if(B(sv,17u)!=0u){return 0;}
 F(k,512u){CHG(sp,1ULL);u32 e18=sv|((k*0x9e3779b9u)&~(sm|(1u<<17u))),w18=e18-e18_0,s18L[8],s18R[8],s19L[8],s19R[8];d_fips_step(m->S17L,D_K39[18],w18,s18L);d_fips_step(m->S17R,D_K39[18],w18,s18R);
  if(s18L[4]!=s18R[4]||(s18L[4]&sm)!=sv||B(s18L[4],17u)!=0u){continue;}d_fips_step(s18L,D_K39[19],0u,s19L);d_fips_step(s18R,D_K39[19],0u,s19R);if(s19L[0]==s19R[0]&&(s19R[4]-s19L[4])==m->d19){return 1;}}return 0;}

int disc_190324_core_bounded(disc_mem_t *m,u64 *sp){
 CHG(sp,1ULL);d1_scr_t *d=&m->u.d1;F(i,19u){CHG(sp,1ULL);d->dA[i]=d->xA[i]=d->dE[i]=d->xE[i]=d->dS0[i]=d->dS1[i]=d->dCh[i]=d->dMaj[i]=d->dW[i]=0u;}
 F(i,16u){CHG(sp,1ULL);d->dW[i]=D_DELTA16[i];}d->dW[16]=D_DELTA16[9];d->dW[17]=D_DELTA16[10];d->dA[8]=d->xA[8]=d->dE[8]=d->xE[8]=d->dA[18]=0x80000000u;
 d->dA[10]=d->xA[10]=1u;d->dS0[10]=0xc007fc00u;d->dE[14]=d->xE[14]=1u;d->dS1[14]=0x03dfff80u;d->dE[15]=0xe0000000u;d->xE[15]=0x20000000u;d->dS1[15]=0xff7c0010u;d->dE[16]=d->xE[16]=0x200u;d->dS1[16]=0x40010008u;
 d->dA[9]=D_PROF[0];d->dA[12]=d->xA[12]=D_PROF[1];F(k,4u){CHG(sp,1ULL);d->dA[13u+k]=D_PROF[2u+k];d->xA[13u+k]=D_PROF[7u+k];}d->xA[9]=D_PROF[6];F(k,5u){CHG(sp,1ULL);d->dE[9u+k]=D_PROF[11u+k];d->xE[9u+k]=D_PROF[17u+k];d->dS1[9u+k]=D_PROF[29u+k];}
 d->dE[17]=D_PROF[16];d->xE[17]=D_PROF[22];d->dS1[17]=D_PROF[34];d->dS0[9]=D_PROF[23];F(k,5u){CHG(sp,1ULL);d->dS0[12u+k]=D_PROF[24u+k];}d->dS0[8]=d->dA[9]-d->dE[9];d->dS1[8]=d->dE[9]-d->dW[9];
 for(u32 r=9u;r<19u;r++){CHG(sp,1ULL);u32 dT1=d->dE[r]-d->dA[r-4u];d->dMaj[r]=d->dA[r]-dT1-d->dS0[r-1u];if(r>=10u){d->dCh[r]=dT1-d->dE[r-4u]-d->dS1[r-1u]-d->dW[r];}}
 F(idx,3u){CHG(sp,1ULL);if(!d_rref(d,d->dA[14u+idx],d->xA[14u+idx],0,d->dS0[14u+idx],d->a_pm[idx],d->a_pr[idx],d->a_ph[idx],sp)||!d_rref(d,d->dE[14u+idx],d->xE[14u+idx],1,d->dS1[14u+idx],d->e_pm[idx],d->e_pr[idx],d->e_ph[idx],sp)){return 0;}}
 u32 pm10[32],pm12[32],b12=0u,v12[24];u8 pr10[32],ph10[32],pr12[32],ph12[32];
 if(!d_rref(d,d->dE[8],d->xE[8],1,d->dS1[8],m->e8_pm,m->e8_pr,m->e8_ph,sp)||!d_rref(d,d->dA[10],d->xA[10],0,d->dS0[10],pm10,pr10,ph10,sp)||!d_rref(d,d->dA[12],d->xA[12],0,d->dS0[12],pm12,pr12,ph12,sp)){return 0;}
 u32 n17=d_enum(d,d->dE[17],d->xE[17],1,d->dS1[17],d->e17_l,256u,sp),ne9=d_enum(d,d->dE[9],d->xE[9],1,d->dS1[9],d->e9_l,64u,sp),ne10=d_enum(d,d->dE[10],d->xE[10],1,d->dS1[10],d->e10_l,64u,sp);
 u32 ne13=d_enum(d,d->dE[13],d->xE[13],1,d->dS1[13],d->e13_l,64u,sp),na9=d_enum(d,d->dA[9],d->xA[9],0,d->dS0[9],d->a9_l,64u,sp),na13=d_enum(d,d->dA[13],d->xA[13],0,d->dS0[13],d->a13_l,64u,sp);if(!n17||!ne9||!ne10||!ne13||!na9||!na13){return 0;}
 u32 nec=0u;F(i9,ne9){CHG(sp,1ULL);F(i10,ne10){CHG(sp,1ULL);u32 n11=d_ch_x(d,d->dE[11],d->xE[11],d->dS1[11],d->e10_l[i10],d->dE[10],d->e9_l[i9],d->dE[9],d->dCh[12],d->e11_l,64u,sp);
  F(i11,n11){CHG(sp,1ULL);u32 n12=d_ch_x(d,d->dE[12],d->xE[12],d->dS1[12],d->e11_l[i11],d->dE[11],d->e10_l[i10],d->dE[10],d->dCh[13],d->e12_l,64u,sp);
   F(i12,n12){CHG(sp,1ULL);F(i13,ne13){CHG(sp,1ULL);if(d_dch(d->e13_l[i13],d->dE[13],d->e12_l[i12],d->dE[12],d->e11_l[i11],d->dE[11])==d->dCh[14]&&nec<64u){d->ec_e9[nec]=d->e9_l[i9];d->ec_e10[nec]=d->e10_l[i10];d->ec_e11[nec]=d->e11_l[i11];d->ec_e12[nec]=d->e12_l[i12];d->ec_e13[nec]=d->e13_l[i13];nec++;}}}}}}
 u32 nf12=d_basis(pm12,pr12,ph12,&b12,v12,sp),na12=(nf12<=20u)?(1u<<nf12):0u,u13[4],nu13=0u;
 F(ic,nec){CHG(sp,1ULL);int s=0;F(k,nu13){CHG(sp,1ULL);if(u13[k]==d->ec_e13[ic]){s=1;}}if(!s&&nu13<4u){u13[nu13++]=d->ec_e13[ic];}}
 for(u32 i9_l2=na9;i9_l2-->0u;){CHG(sp,1ULL);u32 a9=d->a9_l[i9_l2];
  for(u32 i13_l2=na13;i13_l2-->0u;){CHG(sp,1ULL);u32 a13=d->a13_l[i13_l2],m12_xm=0u,m12_zm=0u;if(!d_m12_prefilter(d,a13,a9,&m12_xm,&m12_zm,sp)){CK(sp);continue;}
   u32 a12=b12;F(ia2,na12){CHG(sp,1ULL);if(ia2){a12^=v12[d_ctz(ia2)];}if(!d_chk(a12,d->dA[12],d->xA[12],d->dS0[12],0)){continue;}u32 s0_12=d_S0(a12);
    F(ie,nu13){CHG(sp,1ULL);u32 e13=u13[ie],M12=a13-s0_12-e13+a9;if((((M12^a12)&m12_xm)|(M12&m12_zm))!=0u||!d_has_a1011(d,a13,a12,a9,M12,sp)){continue;}
     a1011_cur_t ca;ca.st=0;u32 a10=0u,a11=0u;while(d_next_a1011(d,a13,a12,a9,M12,pm10,pr10,ph10,&ca,&a10,&a11,sp)){CHG(sp,1ULL);if(!d_chk(a10,d->dA[10],d->xA[10],d->dS0[10],0)){continue;}
      for(u32 ic_=nec;ic_>0u;ic_--){CHG(sp,1ULL);u32 ic=ic_-1u;if(d->ec_e13[ic]!=e13){continue;}
       u32 a8=d_pa(d->ec_e12[ic],a12,a11,a10,a9);if(!d_chk(a8,d->dA[8],d->xA[8],d->dS0[8],0)||d_dmaj(a10,d->dA[10],a9,d->dA[9],a8,d->dA[8])!=d->dMaj[11]){continue;}
       u32 a7=d_pa(d->ec_e11[ic],a11,a10,a9,a8);if(d_dmaj(a9,d->dA[9],a8,d->dA[8],a7,0u)!=d->dMaj[10]){continue;}u32 a6=d_pa(d->ec_e10[ic],a10,a9,a8,a7);if(B(a7^a6,31u)){continue;}
       d->A[6]=a6;d->A[7]=a7;d->A[8]=a8;d->A[9]=a9;d->A[10]=a10;d->A[11]=a11;d->A[12]=a12;d->A[13]=a13;d->E[9]=d->ec_e9[ic];d->E[10]=d->ec_e10[ic];d->E[11]=d->ec_e11[ic];d->E[12]=d->ec_e12[ic];d->E[13]=e13;if(!d_s14_17(d,n17,sp)){continue;}
       u32 a5=d_pa(d->E[9],a9,a8,a7,a6),w12b=d->E[12]-a8-d_S1(d->E[11])-d_ch(d->E[11],d->E[10],d->E[9])-D_K39[12],cdx=d_s1(d_s0(0x80000000u)),cry=cdx^d->dW[11],wfm=(d->dW[11]^cry)&0x7fffffffu,wfv=(cry>>1u)&wfm;
       chz_cur_t cz;cz.st=0;u32 e8=0u,best_e8=~0u;int got_e8=0;
       while(d_next_ch_z(m->e8_pm,m->e8_pr,m->e8_ph,d->dE[8],d->xE[8],d->dS1[8],d->E[10],d->dE[10],d->E[9],d->dE[9],d->dCh[11],&cz,&e8,sp)){CHG(sp,1ULL);
        u32 w12=w12b-e8,rm=0u,rv=0u;if((d_s0(w12+d->dW[12])-d_s0(w12)+d->dW[11])!=0u||!d2_derive_r2(d->E[9],d->E[9]+d->dE[9],e8,e8+d->dE[8],d->dCh[10],&rm,&rv,sp)){continue;}
        u32 cw11=d->E[11]-a7-d_S1(d->E[10])-d_ch(d->E[10],d->E[9],e8)-D_K39[11];u8 wr=1u;
        F(b,32u){CHG(sp,1ULL);u8 nwr=0u;F(bw,2u){CHG(sp,1ULL);if(B(wr,bw)){F(wb,2u){CHG(sp,1ULL);if(B(wfm,b)&&wb!=B(wfv,b)){continue;}int df=(int)B(cw11,b)-(int)wb-(int)bw;if(B(rm,b)&&(u32)(df&1)!=B(rv,b)){continue;}nwr|=(u8)(1u<<(df<0));}}}wr=nwr;if(!wr){break;}}
        if(wr&&e8<best_e8){best_e8=e8;got_e8=1;}}
       if(!got_e8){continue;}
       {e8=best_e8;u32 w12=w12b-e8,a4=d_pa(e8,a8,a7,a6,a5),w13=e13-a9-d->E[9]-d_S1(d->E[12])-d_ch(d->E[12],d->E[11],d->E[10])-D_K39[13];
        m->dE8=d->dE[8];m->xE8=d->xE[8];m->dS1_8=d->dS1[8];m->dE9=d->dE[9];m->dE10=d->dE[10];m->dCh10=d->dCh[10];m->dCh11=d->dCh[11];m->dW11=d->dW[11];m->dW12=d->dW[12];
        m->A4=a4;m->A5=a5;m->A6=a6;m->A7=a7;m->A8=a8;m->E8=e8;m->E9=d->E[9];m->E10=d->E[10];m->E11=d->E[11];m->F8=e8+d->dE[8];m->F9=d->E[9]+d->dE[9];m->F10=d->E[10]+d->dE[10];m->F11=d->E[11]+d->dE[11];
        m->W12=w12;m->W13=w13;m->W14=d->W[14];m->W15=d->W[15];m->G16=d->W[16];m->G17=d->W[17];
        m->S17L[0]=d->A[17];m->S17L[1]=d->A[16];m->S17L[2]=d->A[15];m->S17L[3]=d->A[14];m->S17L[4]=d->E[17];m->S17L[5]=d->E[16];m->S17L[6]=d->E[15];m->S17L[7]=d->E[14];
        m->S17R[0]=d->A[17]+d->dA[17];m->S17R[1]=d->A[16]+d->dA[16];m->S17R[2]=d->A[15]+d->dA[15];m->S17R[3]=d->A[14]+d->dA[14];m->S17R[4]=d->E[17]+d->dE[17];m->S17R[5]=d->E[16]+d->dE[16];m->S17R[6]=d->E[15]+d->dE[15];m->S17R[7]=d->E[14]+d->dE[14];
        if(!d_verify_fips_and_r18(m,sp)){continue;}return 1;}}}}}}}return 0;}

/* ---- Stage D2: Neutral Gauge Sweep -> 0x3f0001b8, 32,768 W11, Top-4 F0, 756 Rows ---- */
static int d2_eval_va3(const disc_mem_t *m,d2_scr_t *d,u32 a4,u32 e8,u32 rm,u32 rv,u32 wfm,u32 wfv,int record,u32 *nva_o,u32 *nmid_o,u32 *nlo_o,u32 *nhi_o,u64 *sp){
 CHG(sp,1ULL);u32 cw11=m->E11-m->A7-d_S1(m->E10)-d_ch(m->E10,m->E9,e8)-D_K39[11],e7b=m->A7-d_S0(m->A6)-d_maj(m->A6,m->A5,a4),ce6=m->A6-d_S0(m->A5),s19=d_S1(m->E9);
 F(i,2048u){CHG(sp,1ULL);d->mid_seen[i]=0u;d->lo_seen[i]=0u;}F(i,1024u){CHG(sp,1ULL);d->hi_seen[i]=0u;}
 u32 wl[33],nva=0u,nmid=0u,nlo=0u,nhi=0u,ns=0u;u64 srng=0x190324D2ULL;u8 ch[32],br[33];F(i,32u){CHG(sp,1ULL);ch[i]=0u;}wl[0]=0u;br[0]=0u;int b=0;
 while(b>=0){CHG(sp,1ULL);if(b==32){u32 w=wl[32],e7=cw11-w,a3=e7-e7b,c6=ce6-d_maj(m->A5,a4,a3),kap=m->E10-m->A6-c6-s19-d_ch(m->E9,e8,e7)-D_K39[10],mid=(kap>>11u)&0x7ffu,lo=kap&0x7ffu,hi=(kap>>22u)&0x3ffu;
   if(!d->mid_seen[mid]){d->mid_seen[mid]=1u;nmid++;}if(!d->lo_seen[lo]){d->lo_seen[lo]=1u;nlo++;}if(!d->hi_seen[hi]){d->hi_seen[hi]=1u;nhi++;}
   if(record){u32 j=(ns<D2_NSAMP)?ns++:(u32)(d_sm64(&srng)%(u64)(nva+1u));if(j<D2_NSAMP){d->samp_a3[j]=a3;d->samp_c6[j]=c6;d->samp_e7[j]=e7;}}nva++;b--;continue;}
  if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,wb=ch[b]++;if(B(wfm,u)&&wb!=B(wfv,u)){continue;}
  int df=(int)B(cw11,u)-(int)wb-(int)br[b];if(B(rm,u)&&(u32)(df&1)!=B(rv,u)){continue;}wl[b+1]=wl[b]|(wb<<u);br[b+1]=(u8)(df<0);if(b+1<32){ch[b+1]=0u;}b++;}
 *nva_o=nva;*nmid_o=nmid;*nlo_o=nlo;*nhi_o=nhi;return 1;}
static int d2_mark_a2lo(u32 a4,u32 e8,u32 a3,u32 c6,u32 e7,u32 eta,u32 ki,u8 bm[1024],u64 *sp){
 CHG(sp,1ULL);u32 e7_31=B(e7,31u),up[4]={1u,1u,1u,1u},nup[4];
 for(int b=31;b>=11;b--){CHG(sp,1ULL);u32 u=(u32)b,a4b=B(a4,u),a3b=B(a3,u),c6b=B(c6,u),e8b=B(e8,u),e7b=B(e7,u),tb=B(eta,u),m0=a4b&a3b,m1=a4b|a3b;
  F(s,4u){CHG(sp,1ULL);u32 ce=s>>1u,br=s&1u,acc=0u;F(v,2u){CHG(sp,1ULL);u32 s6=v+c6b+ce,e6b=s6&1u;if(b==31&&e6b!=e7_31){continue;}int df=(int)(v?m1:m0)-(int)(e8b?e7b:e6b)-(int)br;if(b<31&&(u32)(df&1)!=tb){continue;}acc+=up[((s6>>1u)<<1u)|(u32)(df<0)];}nup[s]=acc;}F(s,4u){CHG(sp,1ULL);up[s]=nup[s];}}
 if(!(up[0]|up[1]|up[2]|up[3])){return 1;}u16 a2v[12];u8 st[12],ch[11];F(i,11u){CHG(sp,1ULL);ch[i]=0u;}a2v[0]=0u;st[0]=0u;int b=0;
 while(b>=0){CHG(sp,1ULL);if(b==11){if(up[st[11]]){u32 idx=(ki<<11u)|(u32)a2v[11];bm[idx>>3u]|=(u8)(1u<<(idx&7u));}b--;continue;}
  if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,v=ch[b]++,a4b=B(a4,u),a3b=B(a3,u),c6b=B(c6,u),e8b=B(e8,u),e7b=B(e7,u),tb=B(eta,u),m0=a4b&a3b,m1=a4b|a3b,ce=st[b]>>1u,br=st[b]&1u,s6=v+c6b+ce,e6b=s6&1u;
  int df=(int)(v?m1:m0)-(int)(e8b?e7b:e6b)-(int)br;if((u32)(df&1)!=tb){continue;}a2v[b+1]=(u16)(a2v[b]|(v<<u));st[b+1]=(u8)(((s6>>1u)<<1u)|(u32)(df<0));if(b+1<11){ch[b+1]=0u;}b++;}return 1;}
int disc_delta_cosets_bounded(disc_mem_t *m,u64 *sp){
 CHG(sp,1ULL);d2_scr_t *d=&m->u.d2;u32 cdx=d_s1(d_s0(0x80000000u)),cry=cdx^m->dW11,wfm=(m->dW11^cry)&0x7fffffffu,wfv=(cry>>1u)&wfm;m->w_fix_m=wfm;m->w_fix_v=wfv;
 chz_cur_t cz;cz.st=0;u32 ne8=0u,e8v=0u;while(ne8<256u&&d_next_ch_z(m->e8_pm,m->e8_pr,m->e8_ph,m->dE8,m->xE8,m->dS1_8,m->E10,m->dE10,m->E9,m->dE9,m->dCh11,&cz,&e8v,sp)){CHG(sp,1ULL);d->e8_list[ne8++]=e8v;}
 u32 e8_0=m->E8,a4_0=m->A4,w12_0=m->W12,best_sc=~0u,best_dl=0u;int found=0;
 F(i,ne8){CHG(sp,1ULL);u32 e8p=d->e8_list[i],dl=e8p-e8_0,w12p=w12_0-dl,a4p=a4_0+dl,rm=0u,rv=0u,nva=0u,nmid=0u,nlo=0u,nhi=0u;
  if((d_s0(w12p+m->dW12)-d_s0(w12p)+m->dW11)!=0u||!d2_derive_r2(m->E9,m->F9,e8p,e8p+m->dE8,m->dCh10,&rm,&rv,sp)){continue;}
  if(!d2_eval_va3(m,d,a4p,e8p,rm,rv,wfm,wfv,0,&nva,&nmid,&nlo,&nhi,sp)){return 0;}if(nva==32768u&&nmid==1u&&nlo*nhi<best_sc){best_sc=nlo*nhi;best_dl=dl;found=1;}}
 if(!found){return 0;}m->best_delta=best_dl;m->E8=e8_0+best_dl;m->F8=m->E8+m->dE8;m->A4=a4_0+best_dl;m->W12=w12_0-best_dl;
 if(!d_verify_fips_and_r18(m,sp)||!d2_derive_r2(m->E9,m->F9,m->E8,m->F8,m->dCh10,&m->r2m,&m->r2v,sp)){return 0;}
 u32 nva=0u,nmid=0u,nlo=0u,nhi=0u,li=0u,hcnt=0u;if(!d2_eval_va3(m,d,m->A4,m->E8,m->r2m,m->r2v,wfm,wfv,1,&nva,&nmid,&nlo,&nhi,sp)||nva!=32768u||nmid!=1u||nlo!=4u||nhi!=32u){return 0;}
 m->out_n_va3=nva;m->out_n_hi10=nhi;F(i,2048u){CHG(sp,1ULL);if(d->mid_seen[i]){m->out_mid11=i;}if(d->lo_seen[i]&&li<4u){m->out_kap_lo11[li++]=i;}}
 F(h,1024u){CHG(sp,1ULL);u32 hp=(h-1u)&0x3ffu,pred=((hp&0x0e4u)==0u)&&((((hp>>3u)^(hp>>4u))&1u)==1u);if((u32)d->hi_seen[h]!=pred){return 0;}hcnt+=pred;}if(hcnt!=32u){return 0;}
 u32 nbeam=1u;d->b_eta[0]=0u;F(i,D2_NSAMP){CHG(sp,1ULL);d->dp_cur[0][i][0]=1u;d->dp_cur[0][i][1]=d->dp_cur[0][i][2]=d->dp_cur[0][i][3]=0u;}
 F(b,30u){CHG(sp,1ULL);u32 a4b=B(m->A4,b),e8b=B(m->E8,b),nc=0u;F(bi,nbeam){CHG(sp,1ULL);u32 eta=d->b_eta[bi],c0=nc++,c1=nc++;u64 s0t=0ULL,s1t=0ULL;d->nb_eta[c0]=eta;d->nb_eta[c1]=eta|(1u<<b);
   F(i,D2_NSAMP){CHG(sp,1ULL);u32 *p=d->dp_cur[bi][i],*q0=d->dp_nxt[c0][i],*q1=d->dp_nxt[c1][i];q0[0]=q0[1]=q0[2]=q0[3]=q1[0]=q1[1]=q1[2]=q1[3]=0u;if(!(p[0]|p[1]|p[2]|p[3])){continue;}
    u32 a3b=B(d->samp_a3[i],b),c6b=B(d->samp_c6[i],b),e7b=B(d->samp_e7[i],b),m0=a4b&a3b,m1=a4b|a3b;
    F(s,4u){CHG(sp,1ULL);u32 cnt=p[s];if(!cnt){continue;}u32 ce=s>>1u,br=s&1u;F(v,2u){CHG(sp,1ULL);u32 s6=v+c6b+ce,e6b=s6&1u;int df=(int)(v?m1:m0)-(int)(e8b?e7b:e6b)-(int)br;u32 ns=((s6>>1u)<<1u)|(u32)(df<0);if(df&1){q1[ns]+=cnt;}else{q0[ns]+=cnt;}}}
    s0t+=(u64)q0[0]+q0[1]+q0[2]+q0[3];s1t+=(u64)q1[0]+q1[1]+q1[2]+q1[3];}d->nb_sc[c0]=s0t;d->nb_sc[c1]=s1t;}
  u32 ord[D2_BEAM*2u];F(k,nc){CHG(sp,1ULL);ord[k]=k;}F(i,nc){CHG(sp,1ULL);for(u32 j=i+1u;j<nc;j++){CHG(sp,1ULL);u32 a=ord[i],c=ord[j];if(d->nb_sc[c]>d->nb_sc[a]||(d->nb_sc[c]==d->nb_sc[a]&&d->nb_eta[c]>d->nb_eta[a])){ord[i]=c;ord[j]=a;}}}
  nbeam=(nc<D2_BEAM)?nc:D2_BEAM;F(k,nbeam){CHG(sp,1ULL);u32 idx=ord[k];d->b_eta[k]=d->nb_eta[idx];F(i,D2_NSAMP){CHG(sp,1ULL);F(s,4u){CHG(sp,1ULL);d->dp_cur[k][i][s]=d->dp_nxt[idx][i][s];}}}}
 F(bi,nbeam){CHG(sp,1ULL);u64 tot=0ULL;F(i,D2_NSAMP){CHG(sp,1ULL);u32 n0[4]={0u,0u,0u,0u},a4b=B(m->A4,30u),e8b=B(m->E8,30u),a3b=B(d->samp_a3[i],30u),c6b=B(d->samp_c6[i],30u),e7b=B(d->samp_e7[i],30u),m0=a4b&a3b,m1=a4b|a3b;
   F(s,4u){CHG(sp,1ULL);u32 cnt=d->dp_cur[bi][i][s];if(!cnt){continue;}u32 ce=s>>1u,br=s&1u;F(v,2u){CHG(sp,1ULL);u32 s6=v+c6b+ce,e6b=s6&1u;int df=(int)(v?m1:m0)-(int)(e8b?e7b:e6b)-(int)br;if((df&1)==0){n0[((s6>>1u)<<1u)|(u32)(df<0)]+=cnt;}}}
   u32 c6_31=B(d->samp_c6[i],31u),e7_31=B(d->samp_e7[i],31u);F(s,4u){CHG(sp,1ULL);u32 cnt=n0[s];if(!cnt){continue;}F(v,2u){CHG(sp,1ULL);if(((v+c6_31+(s>>1u))&1u)==e7_31){tot+=(u64)cnt;}}}}d->nb_sc[bi]=tot;}
 u32 ford[D2_BEAM];F(k,nbeam){CHG(sp,1ULL);ford[k]=k;}F(i,nbeam){CHG(sp,1ULL);for(u32 j=i+1u;j<nbeam;j++){CHG(sp,1ULL);u32 a=ford[i],c=ford[j];if(d->nb_sc[c]>d->nb_sc[a]||(d->nb_sc[c]==d->nb_sc[a]&&d->b_eta[c]>d->b_eta[a])){ford[i]=c;ford[j]=a;}}}
 F(k,4u){CHG(sp,1ULL);m->F0_cosets[k]=d->b_eta[ford[k]];}F(ci,4u){CHG(sp,1ULL);F(i,1024u){CHG(sp,1ULL);d->row_bm[ci][i]=0u;}}
 u32 cw11=m->E11-m->A7-d_S1(m->E10)-d_ch(m->E10,m->E9,m->E8)-D_K39[11],e7b=m->A7-d_S0(m->A6)-d_maj(m->A6,m->A5,m->A4),ce6=m->A6-d_S0(m->A5),s19=d_S1(m->E9),wl[33];u8 ch[32],br[33];F(i,32u){CHG(sp,1ULL);ch[i]=0u;}wl[0]=0u;br[0]=0u;int b=0;
 while(b>=0){CHG(sp,1ULL);if(b==32){u32 w=wl[32],e7=cw11-w,a3=e7-e7b,c6=ce6-d_maj(m->A5,m->A4,a3),kap=m->E10-m->A6-c6-s19-d_ch(m->E9,m->E8,e7)-D_K39[10],lo=kap&0x7ffu,ki=0u;
   while(ki<4u&&m->out_kap_lo11[ki]!=lo){CHG(sp,1ULL);ki++;}if(ki>=4u){return 0;}F(ci,4u){CHG(sp,1ULL);if(!d2_mark_a2lo(m->A4,m->E8,a3,c6,e7,m->F0_cosets[ci],ki,d->row_bm[ci],sp)){return 0;}}b--;continue;}
  if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,wb=ch[b]++;if(B(wfm,u)&&wb!=B(wfv,u)){continue;}
  int df=(int)B(cw11,u)-(int)wb-(int)br[b];if(B(m->r2m,u)&&(u32)(df&1)!=B(m->r2v,u)){continue;}wl[b+1]=wl[b]|(wb<<u);br[b+1]=(u8)(df<0);if(b+1<32){ch[b+1]=0u;}b++;}
 u32 nr0=0u;F(i,1024u){CHG(sp,1ULL);nr0+=d_pop((u32)d->row_bm[0][i]);for(u32 ci=1u;ci<4u;ci++){CHG(sp,1ULL);if(d->row_bm[ci][i]!=d->row_bm[0][i]){return 0;}}}if(nr0!=756u){return 0;}m->out_n_rows=nr0;return 1;}

/* ---- Stage D3: Derived F_9/BZ + Symbolic GF(2) + Greedy Guess + Paar CSE + Acyclic Joint AND+XOR LNS + Kahn Eval ---- */
static inline void lf_z(lf_t *r,u8 c){F(i,LF_W){r->w[i]=0ULL;}r->c=c&1u;} static inline void lf_v(lf_t *r,u32 v){lf_z(r,0u);r->w[v>>6u]|=(1ULL<<(v&63u));}
static inline void lf_x(lf_t *r,const lf_t *a,const lf_t *b){F(i,LF_W){r->w[i]=a->w[i]^b->w[i];}r->c=a->c^b->c;} static inline void lf_fl(lf_t *r,const lf_t *a){F(i,LF_W){r->w[i]=a->w[i];}r->c=a->c^1u;}
static inline int lf_iz(const lf_t *a){u64 o=0ULL;F(i,LF_W){o|=a->w[i];}return o==0ULL;} static inline int lf_cmp(const lf_t *a,const lf_t *b){F(i,LF_W){if(a->w[i]!=b->w[i]){return (a->w[i]<b->w[i])?-1:1;}}return 0;}
static inline void lf_cp(lf_t *d,const lf_t *a){F(i,LF_W){d->w[i]=a->w[i];}d->c=a->c;}
static inline void v512_zero(u64 *d,u32 W){F(w,W){d[w]=0ULL;}} static inline void v512_cp(u64 *d,const u64 *a,u32 W){F(w,W){d[w]=a[w];}}
static inline void v512_xor(u64 *d,const u64 *a,const u64 *b,u32 W){F(w,W){d[w]=a[w]^b[w];}} static inline u32 v512_pop(const u64 *a,u32 W){u32 p=0u;F(w,W){p+=d_pop64(a[w]);}return p;}
static inline u32 v512_xpop(const u64 *a,const u64 *b,u32 W){u32 p=0u;F(w,W){p+=d_pop64(a[w]^b[w]);}return p;}
static inline u32 lns_vh(const u64 *v,u32 W){u64 h=0x517cc1b727220a95ULL;F(w,W){h=(h^v[w])*0x9e3779b97f4a7c15ULL;}return (u32)(h^(h>>32u));}
static inline int lns_veq(const u64 *a,const u64 *b,u32 W){F(w,W){if(a[w]!=b[w]){return 0;}}return 1;}

static int sym_cp(sym_t *d,const sym_t *a,u64 *sp){CHG(sp,1ULL);d->bk=a->bk;d->bu=a->bu;d->nc=a->nc;F(i,32u){CHG(sp,1ULL);d->bm[i]=a->bm[i];lf_cp(&d->br[i],&a->br[i]);lf_cp(&d->bv[i],&a->bv[i]);}F(i,12u){CHG(sp,1ULL);lf_cp(&d->ck[i],&a->ck[i]);}return 1;}
static int s15_and(s15_t *s,const lf_t *a,const lf_t *b,lf_t *o,u64 *sp){
 CHG(sp,1ULL);if(lf_iz(a)){if(a->c){lf_cp(o,b);}else{lf_z(o,0u);}return 1;}if(lf_iz(b)){if(b->c){lf_cp(o,a);}else{lf_z(o,0u);}return 1;}
 int c=lf_cmp(a,b);if(c==0){if(a->c==b->c){lf_cp(o,a);}else{lf_z(o,0u);}return 1;}if(c>0){const lf_t *t=a;a=b;b=t;}
 F(i,s->na){CHG(sp,1ULL);if(s->aa[i].c==a->c&&s->ab[i].c==b->c&&lf_cmp(&s->aa[i],a)==0&&lf_cmp(&s->ab[i],b)==0){lf_v(o,s->bv+i);return 1;}}
 CHG(sp,1ULL);if(s->na<S15_MAXA){u32 id=s->na++;lf_cp(&s->aa[id],a);lf_cp(&s->ab[id],b);lf_v(o,s->bv+id);return 1;}lf_z(o,0u);return 1;}
static int s15_or(s15_t *s,const lf_t *a,const lf_t *b,lf_t *o,u64 *sp){CHG(sp,1ULL);lf_t na,nb;lf_fl(&na,a);lf_fl(&nb,b);if(!s15_and(s,&na,&nb,o,sp)){return 0;}o->c^=1u;return 1;}
static int s15_maj(s15_t *s,const lf_t *u,const lf_t *c,const lf_t *y,lf_t *o,u64 *sp){
 CHG(sp,1ULL);if(lf_iz(u)){return u->c?s15_or(s,c,y,o,sp):s15_and(s,c,y,o,sp);}if(lf_iz(c)){return c->c?s15_or(s,u,y,o,sp):s15_and(s,u,y,o,sp);}if(lf_iz(y)){return y->c?s15_or(s,u,c,o,sp):s15_and(s,u,c,o,sp);}
 CHG(sp,1ULL);lf_t t1,t2,t3;lf_x(&t1,y,u);lf_x(&t2,y,c);if(!s15_and(s,&t1,&t2,&t3,sp)){return 0;}lf_x(o,y,&t3);return 1;}
static int sym_add(sym_t *st,u32 m,const lf_t *ri,int ec,u64 *sp){CHG(sp,1ULL);lf_t r;lf_cp(&r,ri);while(m){CHG(sp,1ULL);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];lf_x(&r,&r,&st->br[h]);}else{st->bm[h]=m;lf_cp(&st->br[h],&r);return 1;}}if(ec&&!(lf_iz(&r)&&!r.c)&&st->nc<12u){lf_cp(&st->ck[st->nc++],&r);}return 0;}
static int sym_ev(const sym_t *st,u32 m,lf_t *o,u64 *sp){CHG(sp,1ULL);lf_t r;lf_z(&r,0u);while(m){CHG(sp,1ULL);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];lf_x(&r,&r,&st->br[h]);}else{return 0;}}lf_cp(o,&r);return 1;}
static int sym_prop(s15_t *s,sym_t *st,u64 *sp){
 CHG(sp,1ULL);u32 BZ=s->bz;int ch=1;for(u32 it=0u;it<64u&&ch;it++){CHG(sp,1ULL);ch=0;
  for(u32 b=6u;b<=30u;b++){CHG(sp,1ULL);if(!B(st->bk,b)){continue;}lf_t y,t;lf_v(&y,b-6u);
   if(!B(st->bu,b)){st->bu|=(1u<<b);lf_x(&t,&y,&st->bv[b]);if(sym_add(st,s->brow[b]^(1u<<b),&t,1,sp)){ch=1;}CK(sp);}
   if(b<30u&&!B(st->bk,b+1u)){lf_t uv;if(B(BZ,b)){if(!s15_or(s,&y,&st->bv[b],&st->bv[b+1u],sp)){return 0;}st->bk|=(1u<<(b+1u));ch=1;}
    else if(sym_ev(st,1u<<b,&uv,sp)){if(!s15_maj(s,&uv,&st->bv[b],&y,&st->bv[b+1u],sp)){return 0;}st->bk|=(1u<<(b+1u));ch=1;}
    else if(sym_ev(st,s->brow[b],&uv,sp)){lf_x(&t,&uv,&y);lf_x(&t,&t,&st->bv[b]);if(!s15_maj(s,&t,&st->bv[b],&y,&st->bv[b+1u],sp)){return 0;}st->bk|=(1u<<(b+1u));ch=1;}
    CK(sp);}}
  for(u32 b=7u;b<=30u;b++){CHG(sp,1ULL);if(!B(st->bk,b)){lf_t l,y;if(sym_ev(st,s->brow[b]^(1u<<b),&l,sp)){lf_v(&y,b-6u);lf_x(&st->bv[b],&l,&y);st->bk|=(1u<<b);st->bu|=(1u<<b);ch=1;}CK(sp);}}}return 1;}
static int s15_init_sb(s15_t *s,u32 bv,u64 *sp){CHG(sp,1ULL);s->bv=bv;s->na=0u;F(i,32u){CHG(sp,1ULL);s->sb.bm[i]=0u;}s->sb.bk=(1u<<6u);s->sb.bu=0u;s->sb.nc=0u;lf_z(&s->sb.bv[6],0u);lf_t z;F(i,13u){CHG(sp,1ULL);lf_z(&z,s->eqc[i]);sym_add(&s->sb,s->eqm[i],&z,0,sp);CK(sp);}return sym_prop(s,&s->sb,sp);}
static int s15_greedy_g(s15_t *s,int ty0,int b0,int tm,u8 ot[5],u8 ob[5],u64 *sp){
 CHG(sp,1ULL);u32 sg=s->na,ng=0u,wm=0x7fffffc0u,cw=25u;lf_t z0;lf_z(&z0,0u);if(!sym_cp(&s->st,&s->sb,sp)){return 0;}
 if(ty0>=0){ot[0]=(u8)ty0;ob[0]=(u8)b0;ng=1u;if(ty0==1){s->st.bk|=(1u<<b0);lf_z(&s->st.bv[b0],0u);}else{sym_add(&s->st,1u<<b0,&z0,0,sp);CK(sp);}if(!sym_prop(s,&s->st,sp)){return 0;}}
 while(ng<=5u){CHG(sp,1ULL);u32 nuk=0u;lf_t dm;F(b,32u){CHG(sp,1ULL);if(sym_ev(&s->st,1u<<b,&dm,sp)){nuk++;}CK(sp);}u32 nck=d_pop(s->st.bk&wm);if(nuk==32u&&nck==cw){s->na=sg;return (ng==5u)?1:0;}if(ng==5u){break;}int bt=-1,bb=-1,bg=-1;
  F(oi,2u){CHG(sp,1ULL);int ty=(tm==0)?(int)(1u-oi):(int)oi;u32 lo=(ty==1)?7u:0u,hi=(ty==1)?31u:32u;
   for(u32 b=lo;b<hi;b++){CHG(sp,1ULL);if((ty==1&&B(s->st.bk,b))||(ty==0&&sym_ev(&s->st,1u<<b,&dm,sp))){CK(sp);continue;}CK(sp);
    u32 sg2=s->na;if(!sym_cp(&s->tmp,&s->st,sp)){return 0;}if(ty==1){s->tmp.bk|=(1u<<b);lf_z(&s->tmp.bv[b],0u);}else{sym_add(&s->tmp,1u<<b,&z0,0,sp);CK(sp);}
    if(!sym_prop(s,&s->tmp,sp)){return 0;}u32 guk=0u;F(k,32u){CHG(sp,1ULL);if(sym_ev(&s->tmp,1u<<k,&dm,sp)){guk++;}CK(sp);}int gain=(int)(guk+d_pop(s->tmp.bk&wm))-(int)(nuk+nck);s->na=sg2;if(gain>bg){bg=gain;bt=ty;bb=(int)b;}}}
  if(bt<0){break;}ot[ng]=(u8)bt;ob[ng++]=(u8)bb;if(bt==1){s->st.bk|=(1u<<bb);lf_z(&s->st.bv[bb],0u);}else{sym_add(&s->st,1u<<bb,&z0,0,sp);CK(sp);}if(!sym_prop(s,&s->st,sp)){return 0;}}s->na=sg;return 0;}
static int s15_build_g(s15_t *s,u32 gi,u64 *sp){
 CHG(sp,1ULL);u32 BZ=s->bz;if(!s15_init_sb(s,25u,sp)){return 0;}F(bm,32u){CHG(sp,1ULL);if(!sym_cp(&s->st,&s->sb,sp)){return 0;}
  F(d,5u){CHG(sp,1ULL);lf_t zv;lf_z(&zv,(u8)B(bm,d));u8 ty=s->gs_ty[gi][d],bt=s->gs_bt[gi][d];if(ty==1u){s->st.bk|=(1u<<bt);lf_cp(&s->st.bv[bt],&zv);}else{sym_add(&s->st,1u<<bt,&zv,1,sp);CK(sp);}if(!sym_prop(s,&s->st,sp)){return 0;}}
  u32 nc=0u;F(i,s->st.nc){CHG(sp,1ULL);if(nc<11u){lf_cp(&s->bc[bm][nc++],&s->st.ck[i]);}}
  for(u32 b=6u;b<30u;b++){CHG(sp,1ULL);lf_t y,pr,uv,df;lf_v(&y,b-6u);if(B(BZ,b)){if(!s15_or(s,&y,&s->st.bv[b],&pr,sp)){return 0;}}else{if(!sym_ev(&s->st,1u<<b,&uv,sp)||!s15_maj(s,&uv,&s->st.bv[b],&y,&pr,sp)){return 0;}}
   lf_x(&df,&pr,&s->st.bv[b+1u]);if(!(lf_iz(&df)&&!df.c)&&nc<11u){lf_cp(&s->bc[bm][nc++],&df);}}if(nc!=11u){return 0;}}return 1;}
static int add_row_idx(s15_t *s,u32 *nr,const lf_t *f,u16 *idx_o,u8 *isr_o,u64 *sp){
 CHG(sp,1ULL);u16 tmp[32];u32 k=0u;FE(*f,id,{if(k<32u){tmp[k++]=(u16)id;}});
 if(k==0u){if(idx_o){*idx_o=0xffffu;}if(isr_o){*isr_o=0u;}return 1;}
 if(k==1u){if(idx_o){*idx_o=tmp[0];}if(isr_o){*isr_o=0u;}return 1;}
 F(i,*nr){CHG(sp,1ULL);if(s->rlen[i]==k){int eq=1;F(j,k){CHG(sp,1ULL);if(s->rdat[i][j]!=tmp[j]){eq=0;break;}}if(eq){if(idx_o){*idx_o=(u16)i;}if(isr_o){*isr_o=1u;}return 1;}}}
 if(*nr>=S15_MAXR){return 0;}u32 r=*nr;F(j,k){CHG(sp,1ULL);s->rdat[r][j]=tmp[j];}s->rlen[r]=(u8)k;(*nr)++;if(idx_o){*idx_o=(u16)r;}if(isr_o){*isr_o=1u;}return 1;}
static int s15_fill_rows(s15_t *s,int mode,u32 msk,u32 *na_o,u32 *nr_o,u64 *sp){
 CHG(sp,1ULL);u32 nr=0u,na=0u;if(mode==0){F(i,s->na){CHG(sp,1ULL);s->act[i]=0u;}
  F(ci,11u){CHG(sp,1ULL);if(B(msk,ci)){F(bm,32u){CHG(sp,1ULL);FE(s->bc[bm][ci],id,{if(id>=25u){s->act[id-25u]=1u;}});}}}
  for(int i=(int)s->na-1;i>=0;i--){CHG(sp,1ULL);if(s->act[i]){na++;FE(s->aa[i],id,{if(id>=25u){s->act[id-25u]=1u;}});FE(s->ab[i],id,{if(id>=25u){s->act[id-25u]=1u;}});}}
  F(i,s->na){CHG(sp,1ULL);if(s->act[i]&&(!add_row_idx(s,&nr,&s->aa[i],&s->a_rawA[i],&s->a_isrowA[i],sp)||!add_row_idx(s,&nr,&s->ab[i],&s->a_rawB[i],&s->a_isrowB[i],sp))){return 0;}}
  F(ci,11u){CHG(sp,1ULL);if(B(msk,ci)){F(bm,32u){CHG(sp,1ULL);if(!add_row_idx(s,&nr,&s->bc[bm][ci],0,0,sp)){return 0;}}}}
 }else if(mode==1){F(i,s->na){CHG(sp,1ULL);if(s->act[i]){na++;if(!add_row_idx(s,&nr,&s->aa[i],&s->a_rawA[i],&s->a_isrowA[i],sp)||!add_row_idx(s,&nr,&s->ab[i],&s->a_rawB[i],&s->a_isrowB[i],sp)){return 0;}}}
  F(ci,11u){CHG(sp,1ULL);if(!add_row_idx(s,&nr,&s->bc[0][ci],0,0,sp)){return 0;}}
 }else{F(b,32u){CHG(sp,1ULL);if(!add_row_idx(s,&nr,&s->ru_u[b],0,0,sp)){return 0;}}}if(na_o){*na_o=na;}*nr_o=nr;return 1;}
static inline u32 pkey(u16 a,u16 b){return ((a>b)?(((u32)b<<16u)|(u32)a):(((u32)a<<16u)|(u32)b))+1u;}
static int ht_adj(s15_t *s,u32 k,int dv,u32 *no,u64 *sp){
 CHG(sp,1ULL);u32 h=(k*2654435761u)&S15_HM;F(p,S15_HT){CHG(sp,1ULL);if(s->hk[h]==0u||s->hk[h]==k){break;}h=(h+1u)&S15_HM;}
 if(s->hk[h]==0u){if(dv<=0){return 1;}if(*no>=S15_MAXO){return 0;}s->hk[h]=k;s->hc[h]=(u16)dv;s->ho[(*no)++]=(u16)h;}
 else if(s->hk[h]==k){int nv=(int)s->hc[h]+dv;s->hc[h]=(nv>0)?(u16)nv:0u;}
 return 1;}
static u32 s15_paar_rec(s15_t *s,u32 nr,u64 *rng_p,u32 L,u32 *nn_o,int rec,u64 *sp){
 CHGU(sp,1ULL);s15_lns_t *ln=&s->lns;u32 no=0u,gx=0u;u16 nc=1024u,*gmap=ln->rmp;
 if(rec){F(i,LNS_MAXN){CHGU(sp,1ULL);gmap[i]=0u;}F(i,640u){CHGU(sp,1ULL);if(ln->lmap[i]<(u16)L){gmap[i]=ln->lmap[i];}}}
 F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];F(i,rl){CHGU(sp,1ULL);for(u32 j=i+1u;j<rl;j++){CHGU(sp,1ULL);if(!ht_adj(s,pkey(s->rdat[r][i],s->rdat[r][j]),1,&no,sp)){return 0u;}}}}
 for(u32 it=0u;it<24576u&&nc<LNS_MAXN;it++){CHGU(sp,1ULL);u16 bc=1u;u32 nt=0u;
  F(i,no){CHGU(sp,1ULL);u16 sl=s->ho[i],c=s->hc[sl];if(c<=1u){continue;}if(c>bc){bc=c;nt=0u;s->ties[nt++]=sl;}else if(c==bc&&nt<4096u){s->ties[nt++]=sl;}}
  if(bc<2u){break;}u32 bp=s->hk[s->ties[rng_p?(u32)(d_sm64(rng_p)%(u64)nt):0u]]-1u;u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu),nv=nc++;
  if(rec){u16 gid=(u16)(L+gx++);if(gid>=LNS_MAXN){return 0u;}ln->a[gid]=gmap[pa];ln->b[gid]=gmap[pb];gmap[nv]=gid;}else{gx++;}
  F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];int ha=0,hb=0;F(j,rl){CHGU(sp,1ULL);if(s->rdat[r][j]==pa){ha=1;}else if(s->rdat[r][j]==pb){hb=1;}}if(!ha||!hb){continue;}
   F(j,rl){CHGU(sp,1ULL);u16 x=s->rdat[r][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp)){return 0u;}if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp)){return 0u;}}
   u32 nl=0u;F(j,rl){CHGU(sp,1ULL);u16 x=s->rdat[r][j];if(x!=pa&&x!=pb){s->rdat[r][nl++]=x;}}F(j,nl){CHGU(sp,1ULL);if(!ht_adj(s,pkey(s->rdat[r][j],nv),1,&no,sp)){return 0u;}}s->rdat[r][nl++]=nv;s->rlen[r]=(u8)nl;}}
 F(i,no){CHGU(sp,1ULL);u16 sl=s->ho[i];s->hk[sl]=0u;s->hc[sl]=0u;}
 F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];if(rec){u16 cur=gmap[s->rdat[r][0]];for(u32 j=1u;j<rl;j++){CHGU(sp,1ULL);u16 gid=(u16)(L+gx++);if(gid>=LNS_MAXN){return 0u;}ln->a[gid]=cur;ln->b[gid]=gmap[s->rdat[r][j]];cur=gid;}ln->tnd[r]=cur;}else if(rl>1u){gx+=(rl-1u);}}
 if(rec){u32 W=(L+63u)>>6u;F(i,L){CHGU(sp,1ULL);v512_zero(ln->vc[i],W);ln->vc[i][i>>6u]|=(1ULL<<(i&63u));}
  for(u32 g=L;g<L+gx;g++){CHGU(sp,1ULL);v512_xor(ln->vc[g],ln->vc[ln->a[g]],ln->vc[ln->b[g]],W);}F(r,nr){CHGU(sp,1ULL);v512_cp(ln->ref_vc[r],ln->vc[ln->tnd[r]],W);}*nn_o=L+gx;}return gx;}
static u16 lns_find(const s15_lns_t *ln,const u64 *v,u32 W,u64 *sp){
 if(!d_chg(sp,1ULL)){return 0xffffu;}u32 h=lns_vh(v,W)&(LNS_VHT-1u);while(ln->vht[h]!=0u){if(!d_chg(sp,1ULL)){return 0xffffu;}u16 u=ln->vht[h]-1u;if(lns_veq(ln->vc[u],v,W)){return u;}h=(h+1u)&(LNS_VHT-1u);}return 0xffffu;}
static int lns_kahn_check(s15_lns_t *ln,u32 L,u32 nn,u64 *sp){
 CHG(sp,1ULL);F(u,nn){CHG(sp,1ULL);ln->c_hd[u]=0xffffu;ln->indeg[u]=0u;}u32 ec=0u;
 F(lg,L){CHG(sp,1ULL);if(!ln->and_has[lg]){continue;}
  u16 sa=ln->and_ra[lg]?ln->tnd[ln->and_inA[lg]]:ln->and_inA[lg],sb=ln->and_rb[lg]?ln->tnd[ln->and_inB[lg]]:ln->and_inB[lg];
  if(sa!=0xffffu){ln->c_to[ec]=(u16)lg;ln->c_nx[ec]=ln->c_hd[sa];ln->c_hd[sa]=(u16)ec++;ln->indeg[lg]++;}
  if(sb!=0xffffu&&sb!=sa){ln->c_to[ec]=(u16)lg;ln->c_nx[ec]=ln->c_hd[sb];ln->c_hd[sb]=(u16)ec++;ln->indeg[lg]++;}}
 for(u32 g=L;g<nn;g++){CHG(sp,1ULL);u16 ga=ln->a[g],gb=ln->b[g];ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[ga];ln->c_hd[ga]=(u16)ec++;ln->indeg[g]++;
  if(gb!=ga){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[gb];ln->c_hd[gb]=(u16)ec++;ln->indeg[g]++;}}
 u32 st_=0u,sh=0u;F(u,nn){CHG(sp,1ULL);if(ln->indeg[u]==0u){ln->topo[st_++]=(u16)u;}}
 while(sh<st_){CHG(sp,1ULL);u16 u=ln->topo[sh++];for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){CHG(sp,1ULL);u16 v=ln->c_to[e];if(--ln->indeg[v]==0u){ln->topo[st_++]=v;}}}
 return (st_==nn)?1:0;}
static u32 s15_lns(s15_t *s,u32 L,u32 nr,u32 *nn_io,u32 max_it,u64 *rng_p,u64 *sp){
 CHGU(sp,1ULL);s15_lns_t *ln=&s->lns;u32 nn=*nn_io,W=(L+63u)>>6u;F(i,LNS_VHT){CHGU(sp,1ULL);ln->vht[i]=0u;}
 for(u32 it=0u;it<max_it;it++){CHGU(sp,1ULL);u32 n_ops=nn-L;
  F(i,L){CHGU(sp,1ULL);v512_zero(ln->vc[i],W);ln->vc[i][i>>6u]|=(1ULL<<(i&63u));}for(u32 g=L;g<nn;g++){CHGU(sp,1ULL);v512_xor(ln->vc[g],ln->vc[ln->a[g]],ln->vc[ln->b[g]],W);}
  F(u,nn){CHGU(sp,1ULL);ln->ist[u]=0u;ln->inR[u]=0u;ln->inD[u]=0u;ln->c_hd[u]=0xffffu;}
  u32 nt=0u;F(r,nr){CHGU(sp,1ULL);u16 t=ln->tnd[r];if(t>=L&&!ln->ist[t]){ln->ist[t]=1u;ln->tgt[nt++]=t;}}if(nt<4u){break;}
  u32 ec=0u;
  for(u32 g=L;g<nn;g++){CHGU(sp,1ULL);u16 ga=ln->a[g],gb=ln->b[g];ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[ga];ln->c_hd[ga]=(u16)ec++;if(gb!=ga){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[gb];ln->c_hd[gb]=(u16)ec++;}}
  F(lg,L){CHGU(sp,1ULL);if(!ln->and_has[lg]){continue;}
   u16 sa=ln->and_ra[lg]?ln->tnd[ln->and_inA[lg]]:ln->and_inA[lg],sb=ln->and_rb[lg]?ln->tnd[ln->and_inB[lg]]:ln->and_inB[lg];
   if(sa!=0xffffu){ln->c_to[ec]=(u16)lg;ln->c_nx[ec]=ln->c_hd[sa];ln->c_hd[sa]=(u16)ec++;}
   if(sb!=0xffffu&&sb!=sa){ln->c_to[ec]=(u16)lg;ln->c_nx[ec]=ln->c_hd[sb];ln->c_hd[sb]=(u16)ec++;}}
  u32 mw=(nt<=200u)?(((u32)d_sm64(rng_p)%3u==0u)?(1u+(u32)d_sm64(rng_p)%4u):(2u+(u32)d_sm64(rng_p)%8u)):(((u32)d_sm64(rng_p)%3u==0u)?(1u+(u32)d_sm64(rng_p)%6u):(6u+(u32)d_sm64(rng_p)%20u));
  if(mw>nt){mw=nt;}if(mw>LNS_MAXM){mw=LNS_MAXM;}
  u32 tries=(mw*4u<nt)?(mw*4u):nt;F(i,tries){CHGU(sp,1ULL);u32 j=i+(u32)(d_sm64(rng_p)%(u64)(nt-i));u16 t=ln->tgt[i];ln->tgt[i]=ln->tgt[j];ln->tgt[j]=t;}
  F(u,nn){CHGU(sp,1ULL);ln->live[u]=0u;}u32 m=0u;
  F(ci,tries){CHGU(sp,1ULL);if(m>=mw){break;}u16 cand=ln->tgt[ci];if(ln->inD[cand]){continue;}
   u32 st_=0u,sh=0u;int hits=0;ln->inD[cand]|=2u;ln->stk[st_++]=cand;
   while(sh<st_){CHGU(sp,1ULL);u16 u=ln->stk[sh++];for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){CHGU(sp,1ULL);u16 v=ln->c_to[e];if(ln->live[v]){hits=1;break;}if(!(ln->inD[v]&3u)){ln->inD[v]|=2u;ln->stk[st_++]=v;}}if(hits){break;}}
   if(hits){F(k,st_){CHGU(sp,1ULL);ln->inD[ln->stk[k]]&=(u8)~2u;}continue;}
   F(k,st_){CHGU(sp,1ULL);ln->inD[ln->stk[k]]=1u;}ln->live[cand]=1u;ln->tgt[m++]=cand;}
  if(m==0u){continue;}
  u32 rcnt=0u;F(i,m){CHGU(sp,1ULL);ln->inR[ln->tgt[i]]=1u;rcnt++;}
  for(int u=(int)nn-1;u>=(int)L;u--){CHGU(sp,1ULL);if(ln->inR[u]||ln->ist[u]||ln->c_hd[u]==0xffffu){continue;}int allr=1;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){CHGU(sp,1ULL);if(!ln->inR[ln->c_to[e]]){allr=0;break;}}if(allr){ln->inR[u]=1u;rcnt++;}}
  u32 nav=0u;F(u,nn){CHGU(sp,1ULL);if(ln->inR[u]||ln->inD[u]){continue;}u32 h=lns_vh(ln->vc[u],W)&(LNS_VHT-1u);int dup=0;while(ln->vht[h]!=0u){CHGU(sp,1ULL);if(lns_veq(ln->vc[ln->vht[h]-1u],ln->vc[u],W)){dup=1;break;}h=(h+1u)&(LNS_VHT-1u);}if(!dup){ln->vht[h]=(u16)(u+1u);ln->vsl[nav]=(u16)h;ln->avail[nav++]=(u16)u;}}
  int cok=1;F(si,m){CHGU(sp,1ULL);u64 rem[LNS_W];v512_cp(rem,ln->vc[ln->tgt[si]],W);u32 rpc=v512_pop(rem,W),rl=0u;
   for(u32 gd=0u;rpc>0u&&gd<64u;gd++){CHGU(sp,1ULL);u16 u1=lns_find(ln,rem,W,sp);CKU(sp);if(u1!=0xffffu){if(rl>=64u){cok=0;break;}ln->rep[si][rl++]=u1;rpc=0u;break;}
    u16 p1=0xffffu,p2=0xffffu;F(ai,nav){CHGU(sp,1ULL);u16 u=ln->avail[ai];u64 need[LNS_W];v512_xor(need,rem,ln->vc[u],W);u16 v=lns_find(ln,need,W,sp);CKU(sp);if(v!=0xffffu&&v!=u){p1=u;p2=v;break;}}
    if(p1!=0xffffu){if(rl+2u>64u){cok=0;break;}ln->rep[si][rl++]=p1;ln->rep[si][rl++]=p2;rpc=0u;break;}
    u16 bu=0xffffu;u32 bpc=rpc;F(ai,nav){CHGU(sp,1ULL);u16 u=ln->avail[ai];u32 pc=v512_xpop(rem,ln->vc[u],W);if(pc<bpc||(pc==bpc&&bu!=0xffffu&&((u32)d_sm64(rng_p)&7u)==0u)){bpc=pc;bu=u;}}
    if(bu==0xffffu||bpc>=rpc||rl>=64u){cok=0;break;}ln->rep[si][rl++]=bu;v512_xor(rem,rem,ln->vc[bu],W);rpc=bpc;}
   if(!cok||rpc!=0u){cok=0;break;}
   for(u32 i=1u;i<rl;i++){CHGU(sp,1ULL);u16 kv=ln->rep[si][i];u32 j=i;while(j>0u&&ln->rep[si][j-1u]>kv){CHGU(sp,1ULL);ln->rep[si][j]=ln->rep[si][j-1u];j--;}ln->rep[si][j]=kv;}
   u32 cl=0u;for(u32 i=0u;i<rl;){CHGU(sp,1ULL);if(i+1u<rl&&ln->rep[si][i]==ln->rep[si][i+1u]){i+=2u;}else{ln->rep[si][cl++]=ln->rep[si][i++];}}if(cl==0u){cok=0;break;}ln->rln[si]=(u8)cl;}
  F(ai,nav){CHGU(sp,1ULL);ln->vht[ln->vsl[ai]]=0u;}if(!cok){continue;}
  u32 no=0u,nnew=0u;u16 nxt_id=(u16)nn;F(si,m){CHGU(sp,1ULL);u32 rl=ln->rln[si];F(i,rl){CHGU(sp,1ULL);for(u32 j=i+1u;j<rl;j++){CHGU(sp,1ULL);if(!ht_adj(s,pkey(ln->rep[si][i],ln->rep[si][j]),1,&no,sp)){cok=0;break;}}if(!cok){break;}}if(!cok){break;}}
  while(cok&&nnew<LNS_MAXNEW){CHGU(sp,1ULL);u16 bc=1u;u32 nties=0u;F(i,no){CHGU(sp,1ULL);u16 sl=s->ho[i],c=s->hc[sl];if(c<=1u){continue;}if(c>bc){bc=c;nties=0u;s->ties[nties++]=sl;}else if(c==bc&&nties<4096u){s->ties[nties++]=sl;}}
   if(bc<2u){break;}u32 bp=s->hk[s->ties[(u32)(d_sm64(rng_p)%(u64)nties)]]-1u;u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu),nv=nxt_id++;ln->new_a[nnew]=pa;ln->new_b[nnew]=pb;nnew++;
   F(si,m){CHGU(sp,1ULL);u32 rl=ln->rln[si];int ha=0,hb=0;F(j,rl){CHGU(sp,1ULL);if(ln->rep[si][j]==pa){ha=1;}else if(ln->rep[si][j]==pb){hb=1;}}if(!ha||!hb){continue;}
    F(j,rl){CHGU(sp,1ULL);u16 x=ln->rep[si][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp)){cok=0;break;}if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp)){cok=0;break;}}if(!cok){break;}
    u32 nl=0u;F(j,rl){CHGU(sp,1ULL);u16 x=ln->rep[si][j];if(x!=pa&&x!=pb){ln->rep[si][nl++]=x;}}F(j,nl){CHGU(sp,1ULL);if(!ht_adj(s,pkey(ln->rep[si][j],nv),1,&no,sp)){cok=0;break;}}if(!cok){break;}ln->rep[si][nl++]=nv;ln->rln[si]=(u8)nl;}}
  F(i,no){CHGU(sp,1ULL);u16 sl=s->ho[i];s->hk[sl]=0u;s->hc[sl]=0u;}if(!cok){continue;}
  F(si,m){CHGU(sp,1ULL);u16 cur=ln->rep[si][0];for(u32 j=1u;j<ln->rln[si];j++){CHGU(sp,1ULL);if(nnew>=LNS_MAXNEW){cok=0;break;}u16 nv=nxt_id++;ln->new_a[nnew]=cur;ln->new_b[nnew]=ln->rep[si][j];nnew++;cur=nv;}if(!cok){break;}ln->new_tgt[si]=cur;}
  if(!cok||nnew>rcnt||nn-rcnt+nnew>=LNS_MAXN){continue;}
  F(i,L){CHGU(sp,1ULL);ln->rmp[i]=(u16)i;}u32 nd_nn=L;
  for(u32 g=L;g<nn;g++){CHGU(sp,1ULL);if(!ln->inR[g]&&!ln->inD[g]){ln->na[nd_nn]=ln->rmp[ln->a[g]];ln->nb[nd_nn]=ln->rmp[ln->b[g]];ln->rmp[g]=(u16)nd_nn++;}}
  F(k,nnew){CHGU(sp,1ULL);ln->na[nd_nn]=ln->rmp[ln->new_a[k]];ln->nb[nd_nn]=ln->rmp[ln->new_b[k]];ln->rmp[nn+k]=(u16)nd_nn++;}
  F(si,m){CHGU(sp,1ULL);ln->rmp[ln->tgt[si]]=ln->rmp[ln->new_tgt[si]];}
  for(u32 g=L;g<nn;g++){CHGU(sp,1ULL);if(!ln->inR[g]&&ln->inD[g]){ln->na[nd_nn]=ln->rmp[ln->a[g]];ln->nb[nd_nn]=ln->rmp[ln->b[g]];ln->rmp[g]=(u16)nd_nn++;}}
  F(r,nr){CHGU(sp,1ULL);ln->ntnd[r]=ln->rmp[ln->tnd[r]];}F(u,nd_nn){CHGU(sp,1ULL);ln->live[u]=0u;}F(r,nr){CHGU(sp,1ULL);ln->live[ln->ntnd[r]]=1u;}
  for(int u=(int)nd_nn-1;u>=(int)L;u--){CHGU(sp,1ULL);if(ln->live[u]){ln->live[ln->na[u]]=1u;ln->live[ln->nb[u]]=1u;}}
  u32 cl_ops=0u;for(u32 u=L;u<nd_nn;u++){CHGU(sp,1ULL);if(ln->live[u]){cl_ops++;}}
  if(cl_ops<=n_ops){F(i,L){CHGU(sp,1ULL);ln->rmp2[i]=(u16)i;}u32 cl_nn=L;
   for(u32 u=L;u<nd_nn;u++){CHGU(sp,1ULL);if(!ln->live[u]){continue;}ln->a[cl_nn]=ln->rmp2[ln->na[u]];ln->b[cl_nn]=ln->rmp2[ln->nb[u]];ln->rmp2[u]=(u16)cl_nn++;}
   F(r,nr){CHGU(sp,1ULL);ln->tnd[r]=ln->rmp2[ln->ntnd[r]];}nn=cl_nn;}}*nn_io=nn;return nn-L;}
static int lns_verify_eq(s15_lns_t *ln,u32 L,u32 nn,u32 nr,u64 *sp){
 CHG(sp,1ULL);u32 W=(L+63u)>>6u;F(i,L){CHG(sp,1ULL);v512_zero(ln->vc[i],W);ln->vc[i][i>>6u]|=(1ULL<<(i&63u));}
 for(u32 g=L;g<nn;g++){CHG(sp,1ULL);v512_xor(ln->vc[g],ln->vc[ln->a[g]],ln->vc[ln->b[g]],W);}
 F(r,nr){CHG(sp,1ULL);if(!lns_veq(ln->vc[ln->tnd[r]],ln->ref_vc[r],W)){return 0;}}
 return lns_kahn_check(ln,L,nn,sp);}
static u32 s15_opt_rows(s15_t *s,int mode,u32 msk,u32 n_seeds,u32 lns_it,u64 seed_base,u32 *L_o,u32 *nn_o,u32 *nr_o,u64 *sp){
 CHGU(sp,1ULL);s15_lns_t *ln=&s->lns;u32 nr=0u,L=0u,bx=~0u,nn=0u;if(!s15_fill_rows(s,mode,msk,0,&nr,sp)||!nr){return 0u;}
 F(i,640u){CHGU(sp,1ULL);ln->lmap[i]=0xffffu;}F(i,512u){CHGU(sp,1ULL);ln->and_has[i]=0u;}
 F(i,s->bv){CHGU(sp,1ULL);ln->lmap[i]=(u16)L++;}
 F(gi,s->na){CHGU(sp,1ULL);if(s->act[gi]){ln->lmap[s->bv+gi]=(u16)L++;}}
 if(L>LNS_W*64u){return 0u;}
 if(mode==0||mode==1){
  F(gi,s->na){CHGU(sp,1ULL);if(!s->act[gi]){continue;}u16 lg=ln->lmap[s->bv+gi];ln->and_has[lg]=1u;
   ln->and_ra[lg]=s->a_isrowA[gi];ln->and_inA[lg]=s->a_isrowA[gi]?s->a_rawA[gi]:((s->a_rawA[gi]==0xffffu)?0xffffu:ln->lmap[s->a_rawA[gi]]);ln->and_ca[lg]=s->aa[gi].c;
   ln->and_rb[lg]=s->a_isrowB[gi];ln->and_inB[lg]=s->a_isrowB[gi]?s->a_rawB[gi]:((s->a_rawB[gi]==0xffffu)?0xffffu:ln->lmap[s->a_rawB[gi]]);ln->and_cb[lg]=s->ab[gi].c;}}
 F(i,S15_HT){CHGU(sp,1ULL);s->hk[i]=0u;s->hc[i]=0u;}u64 bseed=0ULL;
 F(sd,n_seeds){CHGU(sp,1ULL);if(!s15_fill_rows(s,mode,msk,0,&nr,sp)){return 0u;}u64 tr=seed_base+(u64)sd;u32 nx=s15_paar_rec(s,nr,sd?&tr:0,L,&nn,0,sp);if(!nx){return 0u;}if(nx<bx){bx=nx;bseed=sd?(seed_base+(u64)sd):0ULL;}}
 if(!s15_fill_rows(s,mode,msk,0,&nr,sp)){return 0u;}u64 tr=bseed;u32 rx=s15_paar_rec(s,nr,bseed?&tr:0,L,&nn,1,sp);if(!rx){return 0u;}
 u64 lrng=seed_base+0x1234ULL;u32 fx=s15_lns(s,L,nr,&nn,lns_it,&lrng,sp);if(!lns_verify_eq(ln,L,nn,nr,sp)){return 0u;}
 if(L_o){*L_o=L;}if(nn_o){*nn_o=nn;}if(nr_o){*nr_o=nr;}return fx;}
static int s15_lf_node(const s15_lns_t *ln,u32 L,u32 nr,const lf_t *f,u16 *nd_o,u64 *sp){
 CHG(sp,1ULL);u32 W=(L+63u)>>6u,cnt=0u;u16 last=0xffffu;u64 fv[LNS_W];v512_zero(fv,W);
 FE(*f,id,{u16 lg=ln->lmap[id];if(lg>=L){return 0;}fv[lg>>6u]|=(1ULL<<(lg&63u));last=lg;cnt++;});
 if(cnt==0u){*nd_o=0xffffu;return 1;}if(cnt==1u){*nd_o=last;return 1;}
 F(r,nr){CHG(sp,1ULL);if(lns_veq(ln->ref_vc[r],fv,W)){*nd_o=ln->tnd[r];return 1;}}return 0;}
static int s15_eval_topo64(s15_lns_t *ln,u32 L,u32 nn,u64 *sp){
 CHG(sp,1ULL);F(k,nn){CHG(sp,1ULL);u16 u=ln->topo[k];
  if(u<L){if(ln->and_has[u]){u16 sa=ln->and_ra[u]?ln->tnd[ln->and_inA[u]]:ln->and_inA[u],sb=ln->and_rb[u]?ln->tnd[ln->and_inB[u]]:ln->and_inB[u];
    u64 va=((sa==0xffffu)?0ULL:ln->eval_v[sa])^(ln->and_ca[u]?~0ULL:0ULL),vb=((sb==0xffffu)?0ULL:ln->eval_v[sb])^(ln->and_cb[u]?~0ULL:0ULL);ln->eval_v[u]=va&vb;}}
  else{ln->eval_v[u]=ln->eval_v[ln->a[u]]^ln->eval_v[ln->b[u]];}}return 1;}
static int s15_gen_d_samples(s15_t *s,u64 *sp){
 CHG(sp,1ULL);u32 pm[32],vecs[24];u8 pr[32],ph[32];F(b,32u){CHG(sp,1ULL);pm[b]=0u;pr[b]=ph[b]=0u;}
 F(i,13u){CHG(sp,1ULL);u32 mv=s->eqm[i];u8 rv=s->eqc[i];while(mv){CHG(sp,1ULL);u32 hi=d_msb(mv);if(ph[hi]){mv^=pm[hi];rv^=pr[hi];}else{pm[hi]=mv;pr[hi]=rv;ph[hi]=1u;break;}}if(!mv&&rv){return 0;}}
 u32 ubase=0u,nf=d_basis(pm,pr,ph,&ubase,vecs,sp);if(nf!=19u){return 0;}u64 rng=0xD88B66256ULL;
 F(k,256u){CHG(sp,1ULL);u32 mask=(u32)d_sm64(&rng)&((1u<<nf)-1u),uv=ubase;F(j,nf){CHG(sp,1ULL);if(B(mask,j)){uv^=vecs[j];}}
  u32 bv=d_s0(uv),yv=bv-uv;if((yv&0x3fu)!=0u||(bv&s->bz)!=0u){return 0;}s->test_u[k]=uv;s->test_Y[k]=yv;}return 1;}
static int s15_eval_s3b_dag(s15_t *s,u32 msk,u32 L,u32 nn,u32 nr,u64 *sp){
 CHG(sp,1ULL);s15_lns_t *ln=&s->lns;u16 cnd[32][7];u8 cc[32][7];u32 ck_i=0u;
 F(ci,11u){CHG(sp,1ULL);if(!B(msk,ci)){continue;}if(ck_i>=7u){return 0;}F(bm,32u){CHG(sp,1ULL);if(!s15_lf_node(ln,L,nr,&s->bc[bm][ci],&cnd[bm][ck_i],sp)){return 0;}cc[bm][ck_i]=s->bc[bm][ci].c;}ck_i++;}
 if(ck_i!=7u){return 0;}
 F(bi,4u){CHG(sp,1ULL);F(j,25u){CHG(sp,1ULL);u64 m64=0ULL;F(l,64u){CHG(sp,1ULL);if(B(s->test_Y[bi*64u+l],6u+j)){m64|=(1ULL<<l);}}ln->eval_v[ln->lmap[j]]=m64;}
  if(!s15_eval_topo64(ln,L,nn,sp)){return 0;}u64 any_ok=0ULL;
  F(bm,32u){CHG(sp,1ULL);u64 bad=0ULL;F(k,7u){CHG(sp,1ULL);u16 nd=cnd[bm][k];u64 v=((nd==0xffffu)?0ULL:ln->eval_v[nd])^(cc[bm][k]?~0ULL:0ULL);bad|=v;}any_ok|=~bad;}
  if(any_ok!=~0ULL){return 0;}}return 1;}
static int s15_eval_ru5_p1_dag(s15_t *s,u32 bg,u32 L,u32 nn,u32 nr,u64 *sp){
 CHG(sp,1ULL);s15_lns_t *ln=&s->lns;u16 cnd[11];u8 cc[11];F(ci,11u){CHG(sp,1ULL);if(!s15_lf_node(ln,L,nr,&s->bc[0][ci],&cnd[ci],sp)){return 0;}cc[ci]=s->bc[0][ci].c;}
 s->n_p1_and=0u;F(gi,s->na){CHG(sp,1ULL);if(s->act[gi]&&s->n_p1_and<32u){s->p1_and_gid[s->n_p1_and++]=(u16)gi;}}
 F(bi,4u){CHG(sp,1ULL);F(j,30u){CHG(sp,1ULL);ln->eval_v[ln->lmap[j]]=0ULL;}
  F(l,64u){CHG(sp,1ULL);u32 uv=s->test_u[bi*64u+l],yv=s->test_Y[bi*64u+l],carry=0u,cbits=0u;
   F(b,31u){CHG(sp,1ULL);if(carry){cbits|=(1u<<b);}carry=(B(uv,b)+B(yv,b)+carry)>>1u;}
   F(j,25u){CHG(sp,1ULL);if(B(yv,6u+j)){ln->eval_v[ln->lmap[j]]|=(1ULL<<l);}}
   F(d,5u){CHG(sp,1ULL);u32 gv=s->gs_ty[bg][d]?B(cbits,s->gs_bt[bg][d]):B(uv,s->gs_bt[bg][d]);if(gv){ln->eval_v[ln->lmap[25u+d]]|=(1ULL<<l);}}}
  if(!s15_eval_topo64(ln,L,nn,sp)){return 0;}u64 bad=0ULL;
  F(ci,11u){CHG(sp,1ULL);u16 nd=cnd[ci];bad|=(((nd==0xffffu)?0ULL:ln->eval_v[nd])^(cc[ci]?~0ULL:0ULL));}
  if(bad!=0ULL){return 0;}F(ai,s->n_p1_and){CHG(sp,1ULL);s->p1_and_val[bi][ai]=ln->eval_v[ln->lmap[30u+s->p1_and_gid[ai]]];}}
 u64 rrng=0xCAFEBABE12345678ULL;s->n_fp_cand=0u;u32 nond_cnt=0u;
 for(u32 rb=0u;rb<8u&&nond_cnt<256u;rb++){CHG(sp,1ULL);u32 rY[64];F(l,64u){CHG(sp,1ULL);rY[l]=(u32)d_sm64(&rrng)&~0x3fu;}
  F(j,25u){CHG(sp,1ULL);u64 m64=0ULL;F(l,64u){CHG(sp,1ULL);if(B(rY[l],6u+j)){m64|=(1ULL<<l);}}ln->eval_v[ln->lmap[j]]=m64;}
  u64 hit_m=0ULL;
  F(bm,32u){CHG(sp,1ULL);F(d,5u){CHG(sp,1ULL);ln->eval_v[ln->lmap[25u+d]]=B(bm,d)?~0ULL:0ULL;}
   if(!s15_eval_topo64(ln,L,nn,sp)){return 0;}u64 bad=0ULL;
   F(ci,11u){CHG(sp,1ULL);u16 nd=cnd[ci];bad|=(((nd==0xffffu)?0ULL:ln->eval_v[nd])^(cc[ci]?~0ULL:0ULL));}
   u64 ok=~bad;hit_m|=ok;
   for(u64 om=ok;om;om&=(om-1ULL)){CHG(sp,1ULL);u32 l=d_ctz64(om);if(s->n_fp_cand>=64u){return 0;}
    u32 pk=0u;F(ai,s->n_p1_and){CHG(sp,1ULL);if((ln->eval_v[ln->lmap[30u+s->p1_and_gid[ai]]]>>l)&1ULL){pk|=(1u<<ai);}}
    s->fp_Y[s->n_fp_cand]=rY[l];s->fp_bm[s->n_fp_cand]=bm;s->fp_and[s->n_fp_cand++]=pk;}}
  nond_cnt+=d_pop64(~hit_m);}
 return (nond_cnt>=256u)?1:0;}
static int s15_eval_ru5_p2_dag(s15_t *s,u32 bg,u32 L,u32 nn,u32 nr,u64 *sp){
 CHG(sp,1ULL);(void)bg;s15_lns_t *ln=&s->lns;u16 und[32];u8 uc[32];
 F(b,32u){CHG(sp,1ULL);if(!s15_lf_node(ln,L,nr,&s->ru_u[b],&und[b],sp)){return 0;}uc[b]=s->ru_u[b].c;}
 F(bi,4u){CHG(sp,1ULL);F(j,30u){CHG(sp,1ULL);ln->eval_v[ln->lmap[j]]=0ULL;}
  F(l,64u){CHG(sp,1ULL);u32 uv=s->test_u[bi*64u+l],yv=s->test_Y[bi*64u+l],carry=0u,cbits=0u;
   F(b,31u){CHG(sp,1ULL);if(carry){cbits|=(1u<<b);}carry=(B(uv,b)+B(yv,b)+carry)>>1u;}
   F(j,25u){CHG(sp,1ULL);if(B(yv,6u+j)){ln->eval_v[ln->lmap[j]]|=(1ULL<<l);}}
   F(d,5u){CHG(sp,1ULL);u32 gv=s->gs_ty[bg][d]?B(cbits,s->gs_bt[bg][d]):B(uv,s->gs_bt[bg][d]);if(gv){ln->eval_v[ln->lmap[25u+d]]|=(1ULL<<l);}}}
  F(ai,s->n_p1_and){CHG(sp,1ULL);ln->eval_v[ln->lmap[30u+s->p1_and_gid[ai]]]=s->p1_and_val[bi][ai];}
  if(!s15_eval_topo64(ln,L,nn,sp)){return 0;}
  F(l,64u){CHG(sp,1ULL);u32 u_got=0u;F(b,32u){CHG(sp,1ULL);u64 v=((und[b]==0xffffu)?0ULL:ln->eval_v[und[b]])^(uc[b]?~0ULL:0ULL);if((v>>l)&1ULL){u_got|=(1u<<b);}}
   if(u_got!=s->test_u[bi*64u+l]){return 0;}}}
 if(s->n_fp_cand>0u){F(j,30u){CHG(sp,1ULL);ln->eval_v[ln->lmap[j]]=0ULL;}F(ai,s->n_p1_and){CHG(sp,1ULL);ln->eval_v[ln->lmap[30u+s->p1_and_gid[ai]]]=0ULL;}
  F(l,s->n_fp_cand){CHG(sp,1ULL);u32 yv=s->fp_Y[l],bm=s->fp_bm[l],pk=s->fp_and[l];
   F(j,25u){CHG(sp,1ULL);if(B(yv,6u+j)){ln->eval_v[ln->lmap[j]]|=(1ULL<<l);}}
   F(d,5u){CHG(sp,1ULL);if(B(bm,d)){ln->eval_v[ln->lmap[25u+d]]|=(1ULL<<l);}}
   F(ai,s->n_p1_and){CHG(sp,1ULL);if(B(pk,ai)){ln->eval_v[ln->lmap[30u+s->p1_and_gid[ai]]]|=(1ULL<<l);}}}
  if(!s15_eval_topo64(ln,L,nn,sp)){return 0;}
  F(l,s->n_fp_cand){CHG(sp,1ULL);u32 u_got=0u;F(b,32u){CHG(sp,1ULL);u64 v=((und[b]==0xffffu)?0ULL:ln->eval_v[und[b]])^(uc[b]?~0ULL:0ULL);if((v>>l)&1ULL){u_got|=(1u<<b);}}
   F(ei,13u){CHG(sp,1ULL);if(d_par(u_got&s->eqm[ei])!=s->eqc[ei]){return 0;}}
   if(((d_s0(u_got)-u_got)&0x7fffffffu)!=(s->fp_Y[l]&0x7fffffc0u)){return 0;}}}return 1;}

int disc_s3b_ru5_bounded(disc_mem_t *m,u64 *sp){
 CHG(sp,1ULL);s15_t *s=&m->u.s15;u32 pos9=0u,neg9=0u,z0=0u-D_PROF[5];
 if(!d_naf32(D_DELTA16[9],&pos9,&neg9,sp)||!pos9){return 0;}u32 dx9=pos9|neg9,sx9=d_s0(dx9);
 if(((sx9-z0)&1u)!=0u){return 0;}u32 u_req=(sx9-z0)>>1u;if((u_req&~sx9)!=0u){return 0;}
 F(b,32u){CHG(sp,1ULL);s->brow[b]=0u;}F(j,32u){CHG(sp,1ULL);u32 v=d_s0(1u<<j);F(b,32u){CHG(sp,1ULL);if(B(v,b)){s->brow[b]|=(1u<<j);}}}
 s->f9_np=0u;u32 min_hi=32u,max_lo=0u,max_hi=0u,pos_b=d_ctz(pos9),hi_above=32u;
 for(int ti=31;ti>=0;ti--){CHG(sp,1ULL);u32 t=(u32)ti;if(!B(sx9,t)){continue;}u32 r=s->brow[t],jf=r&dx9,rem=r&~dx9;if(d_pop(jf)!=1u||d_pop(rem)!=2u||s->f9_np>=4u){return 0;}
  u32 jb=d_ctz(jf),p0=d_ctz(rem),p1=d_msb(rem);u8 rhs=(u8)(B(u_req,t)^B(neg9,jb));
  s->f9_lo[s->f9_np]=(u8)p0;s->f9_hi[s->f9_np]=(u8)p1;s->f9_rhs[s->f9_np++]=rhs;
  if(p1<min_hi){min_hi=p1;}if(p0>max_lo){max_lo=p0;}if(p1>max_hi){max_hi=p1;}if(p1>pos_b&&p1<hi_above){hi_above=p1;}}
 if(s->f9_np!=3u||min_hi==0u||hi_above<2u){return 0;}
 s->bz=dx9|(1u<<(min_hi-1u));
 s->fixedA=((1u<<(max_lo+1u))-1u)|(((1u<<pos_b)-1u)^((1u<<(min_hi-1u))-1u))|(((1u<<(max_hi+1u))-1u)^((1u<<(hi_above-2u))-1u));
 s->freeA=~(s->fixedA|pos9);
 u32 clr_m=0u;F(k,s->f9_np){CHG(sp,1ULL);clr_m|=(1u<<s->f9_hi[k]);}
 u64 frng=0x190324F9ULL;u32 f9h=0u;
 F(i,4096u){CHG(sp,1ULL);u32 ra=(u32)d_sm64(&frng),rb=(u32)d_sm64(&frng),A=s->fixedA|(ra&s->freeA),b=rb&~s->bz,B_=b&~clr_m;
  F(k,s->f9_np){CHG(sp,1ULL);B_|=((B(b,s->f9_lo[k])^s->f9_rhs[k])<<s->f9_hi[k]);}
  u32 w9=A-B_;if((d_s0(w9+D_DELTA16[9])-d_s0(w9))==z0){f9h++;}}if(f9h<3500u){return 0;}
 u32 ei=0u;F(b,32u){CHG(sp,1ULL);if(B(s->bz,b)){s->eqm[ei]=s->brow[b];s->eqc[ei++]=0u;}}
 F(k,s->f9_np){CHG(sp,1ULL);s->eqm[ei]=s->brow[s->f9_lo[k]]^s->brow[s->f9_hi[k]];s->eqc[ei++]=s->f9_rhs[k];}
 F(b,6u){CHG(sp,1ULL);s->eqm[ei]=s->brow[b]^(1u<<b);s->eqc[ei++]=0u;}if(ei!=13u||!s15_gen_d_samples(s,sp)||!s15_init_sb(s,25u,sp)){return 0;}
 s->ngs=0u;u8 gt[5],gb[5];F(tm,2u){CHG(sp,1ULL);if(s15_greedy_g(s,-1,-1,(int)tm,gt,gb,sp)&&s->ngs<16u){F(d,5u){CHG(sp,1ULL);s->gs_ty[s->ngs][d]=gt[d];s->gs_bt[s->ngs][d]=gb[d];}s->ngs++;}}
 F(ty0,2u){CHG(sp,1ULL);u32 lo=ty0?7u:0u,hi=ty0?31u:32u;for(u32 b0=lo;b0<hi;b0++){CHG(sp,1ULL);lf_t dm;if((ty0&&B(s->sb.bk,b0))||(!ty0&&sym_ev(&s->sb,1u<<b0,&dm,sp))){CK(sp);continue;}CK(sp);
  if(s15_greedy_g(s,(int)ty0,(int)b0,0,gt,gb,sp)){int dup=0;F(e,s->ngs){CHG(sp,1ULL);u32 m0=0u,m1=0u,e0=0u,e1=0u;F(d,5u){CHG(sp,1ULL);if(gt[d]){m1|=(1u<<gb[d]);}else{m0|=(1u<<gb[d]);}if(s->gs_ty[e][d]){e1|=(1u<<s->gs_bt[e][d]);}else{e0|=(1u<<s->gs_bt[e][d]);}}if(m0==e0&&m1==e1){dup=1;break;}}
   if(!dup&&s->ngs<16u){F(d,5u){CHG(sp,1ULL);s->gs_ty[s->ngs][d]=gt[d];s->gs_bt[s->ngs][d]=gb[d];}s->ngs++;}}}}
 if(!s->ngs){return 0;}u32 bg=0u,bna=~0u;F(gi,s->ngs){CHG(sp,1ULL);if(!s15_build_g(s,gi,sp)){return 0;}if(s->na<bna){bna=s->na;bg=gi;}}s->best_g=(u8)bg;if(!s15_build_g(s,bg,sp)){return 0;}
 u32 min_na=~0u,min_nr=~0u,bmsk0=0u,bmsk1=0u,bx0=~0u,bx1=~0u;
 for(u32 msk=1u;msk<2048u;msk++){CHG(sp,1ULL);if(d_pop(msk)!=7u){continue;}u32 na=0u,nr=0u;if(!s15_fill_rows(s,0,msk,&na,&nr,sp)){return 0;}if(na<min_na||(na==min_na&&nr<min_nr)){min_na=na;min_nr=nr;}}
 F(i,S15_HT){CHG(sp,1ULL);s->hk[i]=0u;s->hc[i]=0u;}
 for(u32 msk=1u;msk<2048u;msk++){CHG(sp,1ULL);if(d_pop(msk)!=7u){continue;}u32 na=0u,nr=0u;if(!s15_fill_rows(s,0,msk,&na,&nr,sp)){return 0;}if(na!=min_na||nr!=min_nr){continue;}
  u32 dummy=0u,nx=s15_paar_rec(s,nr,0,0u,&dummy,0,sp);if(!nx){return 0;}if(nx<bx0){bx1=bx0;bmsk1=bmsk0;bx0=nx;bmsk0=msk;}else if(nx<bx1){bx1=nx;bmsk1=msk;}}
 u32 sL=0u,snn=0u,snr=0u,s3_xor=s15_opt_rows(s,0,bmsk0,24u,1000u,0xB917B001ULL,&sL,&snn,&snr,sp),bmsk=bmsk0;
 if(!s3_xor||!s15_eval_s3b_dag(s,bmsk0,sL,snn,snr,sp)){return 0;}
 if(bmsk1){u32 x1=s15_opt_rows(s,0,bmsk1,24u,1000u,0xB917B001ULL,&sL,&snn,&snr,sp);if(!x1||!s15_eval_s3b_dag(s,bmsk1,sL,snn,snr,sp)){return 0;}if(x1<s3_xor){s3_xor=x1;bmsk=bmsk1;}}
 u32 s3_or=32u*6u+31u;m->out_s3b_g=bg;m->out_s3b_msk=bmsk;m->out_s3b_xor=s3_xor;m->out_s3b_and=min_na;m->out_s3b_or=s3_or;m->out_s3b_tot=s3_xor+min_na+s3_or;
 if(!s15_init_sb(s,30u,sp)||!sym_cp(&s->st,&s->sb,sp)){return 0;}
 F(d,5u){CHG(sp,1ULL);lf_t gv;lf_v(&gv,25u+d);u8 ty=s->gs_ty[bg][d],bt=s->gs_bt[bg][d];if(ty==1u){s->st.bk|=(1u<<bt);lf_cp(&s->st.bv[bt],&gv);}else{sym_add(&s->st,1u<<bt,&gv,1,sp);CK(sp);}if(!sym_prop(s,&s->st,sp)){return 0;}}
 u32 rnc=0u;F(i,s->st.nc){CHG(sp,1ULL);if(rnc<11u){lf_cp(&s->bc[0][rnc++],&s->st.ck[i]);}}
 for(u32 b=6u;b<30u;b++){CHG(sp,1ULL);lf_t y,pr,uv,df;lf_v(&y,b-6u);if(B(s->bz,b)){if(!s15_or(s,&y,&s->st.bv[b],&pr,sp)){return 0;}}else{if(!sym_ev(&s->st,1u<<b,&uv,sp)||!s15_maj(s,&uv,&s->st.bv[b],&y,&pr,sp)){return 0;}}
  lf_x(&df,&pr,&s->st.bv[b+1u]);if(!(lf_iz(&df)&&!df.c)&&rnc<11u){lf_cp(&s->bc[0][rnc++],&df);}}if(rnc!=11u){return 0;}
 F(b,32u){CHG(sp,1ULL);if(!sym_ev(&s->st,1u<<b,&s->ru_u[b],sp)){return 0;}}F(i,s->na){CHG(sp,1ULL);s->act[i]=0u;}F(ci,11u){CHG(sp,1ULL);FE(s->bc[0][ci],id,{if(id>=30u){s->act[id-30u]=1u;}});}
 u32 p1a=0u,p2ea=0u;for(int i=(int)s->na-1;i>=0;i--){CHG(sp,1ULL);if(s->act[i]){p1a++;FE(s->aa[i],id,{if(id>=30u){s->act[id-30u]=1u;}});FE(s->ab[i],id,{if(id>=30u){s->act[id-30u]=1u;}});}}
 F(b,32u){CHG(sp,1ULL);FE(s->ru_u[b],id,{if(id>=30u&&!s->act[id-30u]){p2ea++;}});}if(p2ea!=0u){return 0;}
 u32 p1x=~0u;F(rs,6u){CHG(sp,1ULL);u32 x1=s15_opt_rows(s,1,0u,64u,1500u,0x52553501ULL+(u64)rs*0x10000ULL,&sL,&snn,&snr,sp);if(!x1||!s15_eval_ru5_p1_dag(s,bg,sL,snn,snr,sp)){return 0;}if(x1<p1x){p1x=x1;}}
 u32 p2x=~0u;F(rs,6u){CHG(sp,1ULL);u32 x2=s15_opt_rows(s,2,0u,64u,2000u,0x52553502ULL+(u64)rs*0x10000ULL,&sL,&snn,&snr,sp);if(!x2||!s15_eval_ru5_p2_dag(s,bg,sL,snn,snr,sp)){return 0;}if(x2<p2x){p2x=x2;}}
 m->out_ru5_p1_xor=p1x;m->out_ru5_p1_and=p1a;m->out_ru5_p1_or=10u;m->out_ru5_p1_tot=p1x+p1a+10u;m->out_ru5_p2_xor=p2x;m->out_ru5_p2_tot=p2x;return 1;}

/* ---- Top-Level Entry Point: Stages D1 + D2 + D3 + 256 B ADV_MEM Packing ---- */
int p0_discover_advice_bounded_v20(void){
 disc_mem_t *m=&DISC_MEM;u64 sp=1ULL;if(!disc_190324_core_bounded(m,&sp)||!disc_delta_cosets_bounded(m,&sp)||!disc_s3b_ru5_bounded(m,&sp)){return 0;}
 u32 p[64];
 p[0]=m->A4;p[1]=m->A5;p[2]=m->A6;p[3]=m->A7;p[4]=m->E8;p[5]=m->E9;p[6]=m->E10;p[7]=m->E11;p[8]=m->W12;p[9]=m->W13;p[10]=m->W14;p[11]=m->W15;p[12]=m->G16;p[13]=m->G17;p[14]=D_DELTA16[8];p[15]=D_DELTA16[9];
 if(!d_chg(&sp,1ULL)){return 0;}
 p[16]=D_DELTA16[10];p[17]=D_DELTA16[11];p[18]=D_DELTA16[12];p[19]=m->F8;p[20]=m->F9;p[21]=m->F10;p[22]=m->F11;p[23]=m->best_delta;p[24]=m->F0_cosets[0];p[25]=m->F0_cosets[1];p[26]=m->F0_cosets[2];p[27]=m->F0_cosets[3];
 F(i,8u){if(!d_chg(&sp,1ULL)){return 0;}p[28u+i]=m->S17L[i];p[36u+i]=m->S17R[i];}
 p[44]=m->r2m;p[45]=m->r2v;p[46]=m->w_fix_m;p[47]=m->w_fix_v;F(i,4u){if(!d_chg(&sp,1ULL)){return 0;}p[48u+i]=m->out_kap_lo11[i];}
 p[52]=m->out_mid11;p[53]=m->out_n_rows;p[54]=m->s18_mask;p[55]=m->s18_val;p[56]=m->out_s3b_g;p[57]=m->out_s3b_and;p[58]=m->out_s3b_or;p[59]=m->out_ru5_p1_and;p[60]=m->out_ru5_p1_or;p[61]=m->out_n_va3;p[62]=0u;p[63]=0u;
 u32 ck=0x811c9dc5u;F(i,62u){if(!d_chg(&sp,1ULL)){return 0;}ck^=p[i];ck*=0x01000193u;}p[62]=ck;
 F(q,32u){if(!d_chg(&sp,1ULL)){return 0;}m->out_adv[q>>2u][q&3u]=(u64)p[2u*q]|((u64)p[2u*q+1u]<<32u);}m->out_steps=sp;return 1;}

```

## Appendix G.PRB: Exhibited Freestanding Cap-Calibration & Held-Out Yield Probe (`probe_cap_and_gwin_bounded_v20.c`)

`probe_cap_and_gwin_bounded_v20.c` (SHA-256 `6204b0594fc741486e92cdfb179bf31cb0a222099b4eba103fcf4c28b50f547e`, `72` lines, `3,750 B`, zero stack arrays) compiles freestanding (`gcc -std=c11 -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized -c`) with `0` warnings, empty `nm -u`, `.text = 442,824 B`, `.data = 256 B` (`Al = 32`), `.bss = 43,440 B` (`Al = 32`), `.rodata+.cst16 = 96 B`, `.comment+.note+.eh_frame = 934 B`, peak stack `<= 616 B` (`probe_run_range(32) -> phase_P1_P2_build_k4(576) -> off_u256_setbit(8)`), total ELF+stack **`488,166 B < 1 MiB`**, hard-capped at `PRB_MAX_WINS = 2,048`, accumulating exact integer `prb_sum_z75`, `prb_sum_z75_sq` (for MP-EB mean/variance) and `prb_sum_cnt[18]`, `prb_sum_cnt_sq[18]`, `prb_max_cnt[18]` (for Pilot `0..31` `mean + 10*sigma` cap calibration), verified `0` mismatches against Appendix `A.1` on Windows `10000..10001` under both `-O3` and `ASan+UBSan`. All `2,080` probe windows (`32` Pilot + `2,048` Held-Out) are explicitly billed in `gate-ledger.json` with `F_39` in `target_compressions`, `wasm_sret_outptr_mux` in `direct_gate_components` (never inside `neutral_caps(K)`), explicit `SplitMix64` arithmetic in `neutral_caps(K)`, and `PRB_OUT` indexing in `addressed_memory_caps(ab = 15)`.

```c
/* ============================================================================
 * probe_cap_and_gwin_bounded_v20.c -- Freestanding Held-Out Cap & Z_w Probe (Appendix G.PRB)
 *  - Includes r39_v20_freestanding.c verbatim with SplitMix64 window RNG.
 *  - Hard-capped at PRB_MAX_WINS=2048; records prb_aborts, prb_sum_g1/g2/g3,
 *    exact integer Maurer-Pontil Z_w*75 sums (prb_sum_z75, prb_sum_z75_sq),
 *    and per-counter max/last/sum/sum_sq across all 18 counters for Pilot calibration.
 *  - Freestanding C11, ZERO libc/FP/recursion/VLA/malloc; nm -u EMPTY; ELF + stack < 1 MiB.
 *  - Build: gcc -std=c11 -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized -I../engine -c
 * ============================================================================ */
#include <stdint.h>
#include "r39_v20_freestanding.c"

#define PRB_MAX_WINS 2048u
typedef struct {
    u32 prb_wins, prb_aborts, prb_founds, prb_sum_g1, prb_sum_g2, prb_sum_g3;
    u64 prb_sum_z75, prb_sum_z75_sq;
    u32 prb_max_cnt[18], prb_last_cnt[18];
    u64 prb_sum_cnt[18], prb_sum_cnt_sq[18];
} prb_out_t;
prb_out_t PRB_OUT;
static u64 PRB_RNG_STATE;

static u64 prb_rng_next64(void) {
    u64 z = (PRB_RNG_STATE += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30u)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27u)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31u);
}
void independent_uniform_random256(u256_t *out) {
    u32 w0 = (u32)prb_rng_next64(), w1 = (u32)prb_rng_next64();
    u32 w2 = (u32)prb_rng_next64(), w3 = (u32)prb_rng_next64();
    u32 w4 = (u32)prb_rng_next64(), w5 = (u32)prb_rng_next64();
    u32 w6 = (u32)prb_rng_next64(), w7 = (u32)prb_rng_next64();
    out->w0 = pk2(w0, w1); out->w1 = pk2(w2, w3);
    out->w2 = pk2(w4, w5); out->w3 = pk2(w6, w7);
}
#define PRB_ACC(idx, v) do { \
    u32 _v = (u32)(v); \
    PRB_OUT.prb_last_cnt[idx] = _v; \
    if (_v > PRB_OUT.prb_max_cnt[idx]) { PRB_OUT.prb_max_cnt[idx] = _v; } \
    PRB_OUT.prb_sum_cnt[idx] += (u64)_v; \
    PRB_OUT.prb_sum_cnt_sq[idx] += (u64)_v * (u64)_v; \
} while (0)
int probe_run_range(u32 w0, u32 w1) {
    if (w1 < w0 || (w1 - w0) > PRB_MAX_WINS) { return 0; }
    if (!phase_P0a_find_core() || !phase_P1_P2_build_k4()) { return 0; }
    PRB_OUT.prb_wins = PRB_OUT.prb_aborts = PRB_OUT.prb_founds = 0u;
    PRB_OUT.prb_sum_g1 = PRB_OUT.prb_sum_g2 = PRB_OUT.prb_sum_g3 = 0u;
    PRB_OUT.prb_sum_z75 = PRB_OUT.prb_sum_z75_sq = 0ULL;
    for (u32 i = 0u; i < 18u; i++) {
        PRB_OUT.prb_max_cnt[i] = PRB_OUT.prb_last_cnt[i] = 0u;
        PRB_OUT.prb_sum_cnt[i] = PRB_OUT.prb_sum_cnt_sq[i] = 0ULL;
    }
    for (u32 wid = w0; wid < w1; wid++) {
        PRB_RNG_STATE = 0x20261219B3100000ULL ^ ((u64)wid * 0x9e3779b97f4a7c15ULL);
        (void)prb_rng_next64();
        int rc = run_r39_v20_online_window();
        if (rc == CAP_ABORT) { PRB_OUT.prb_aborts++; } else if (rc == FOUND) { PRB_OUT.prb_founds++; }
        u32 g1 = CNT_G1, g2 = CNT_G2, g3 = CNT_G3;
        u64 z75 = 75ULL * (u64)g1 + 43ULL * (u64)g2 + 34ULL * (u64)g3;
        PRB_ACC(0u, CNT_S1_SLW);  PRB_ACC(1u, CNT_FLUSH);   PRB_ACC(2u, CNT_S15_U5);
        PRB_ACC(3u, CNT_S15_D19); PRB_ACC(4u, CNT_CLAW);    PRB_ACC(5u, CNT_S2_MID);
        PRB_ACC(6u, CNT_S2_FB);   PRB_ACC(7u, CNT_S2_STR);  PRB_ACC(8u, CNT_S2_LIMB);
        PRB_ACC(9u, CNT_S2Y);     PRB_ACC(10u, CNT_F10_HIT); PRB_ACC(11u, CNT_S3_L1);
        PRB_ACC(12u, CNT_S3_NODE); PRB_ACC(13u, CNT_S3_F8); PRB_ACC(14u, g1);
        PRB_ACC(15u, g2);         PRB_ACC(16u, g3);         PRB_ACC(17u, CNT_G_R18);
        PRB_OUT.prb_sum_g1 += g1; PRB_OUT.prb_sum_g2 += g2; PRB_OUT.prb_sum_g3 += g3;
        PRB_OUT.prb_sum_z75 += z75; PRB_OUT.prb_sum_z75_sq += z75 * z75;
        PRB_OUT.prb_wins++;
    }
    return 1;
}

```

## Appendix G.DET: Unit-Step `CHG(sp, 1ULL)`, Natural Alignment (`4x` Straddle-RMW), and Complete Offline Bounds

1. **Unit-Step `d_chg(sp, 1ULL)` Audit (`p0_discover_advice_bounded_v20.c`):** Every non-leaf function entry and every loop iteration unconditionally calls `d_chg(sp, 1ULL)` (`0` stride-skipping sites, `0` non-unit `d_chg` calls, `0` unguarded loops). Exhaustive static inspection proves every single `d_chg(sp, 1ULL)` interval executes at most `<= 82` 32-bit loads, `<= 44` 32-bit stores, and `<= 437` ALU/control ops.
2. **Natural Alignment & Unconditional `4x` Straddle-RMW Coverage (`ab = 15`):** All three freestanding C files contain `0` `__attribute__((packed))` structs, `0` `memcpy`/`memmove`, and `0` pointer type-punning casts; `readelf -SW` confirms `Al = 32` on `.data`, `.bss`, and `.rodata` (16-byte SysV stack), with `_Static_assert(sizeof(disc_mem_t) <= 32768*32)` (`ab = 15`). Even billing **`4` `ab = 15` word primitives per 32-bit access** (conservative worst-case unaligned 2-word straddle), each `G.ADV` unit step requires `<= 82 * 4 = 328 <= 512` loads, `<= 44 * 4 = 176 <= 512` stores, and `<= 437 * 4 = 1,748 <= 2,048` `neutral_caps(K)`.
3. **Exact Full-DFS Loop-by-Loop Startup Bounds (`r39_v20_freestanding.c` `phase_P0a_find_core` + `phase_P1_P2_build_k4`):**

| Offline Startup Function / Loop | Exact Execution Count (`190324_lean_base`) | 32-Bit Loads (`4x` Bound) | 32-Bit Stores (`4x` Bound) | ALU Ops |
| :--- | :--- | ---: | ---: | ---: |
| `phase_P0a_find_core` (FNV-1a + Steps 8..17 + `r2m`/`r2v`) | `62 + 6 + 32` iters | `<= 2,048` (`<= 8,192`) | `<= 1,024` (`<= 4,096`) | `<= 8,192` |
| `phase_P1_P2_build_k4` (`W_11` DFS `73,559` pops + `32,768` upper DPs + `2,925,568` `a2_lo` DFS pops / `783,360` leaves + `seen_a2` / `K4` pack) | `32,768` leaves (`OFF_SCRATCH = 10,544 B`, `ab = 15`) | `27,350,021` (`109.40M`) | `20,800,517` (`83.20M`) | `~156M < 2^28` |
| **3x Startup (`online` + Pilot `G.PRB` + Held-Out `G.PRB`)** | `3` runs | **`82.05M` (`328.20M < 2^29`)** | **`62.40M` (`249.61M < 2^29`)** | **`< 2^30`** |

4. **Complete Offline Gate Budget (`gate-ledger.json`, `ab = 15`, 100% Exhibited / Specified — ZERO Unexhibited Phases):**
   - **Exhibited `G.ADV` (`p0_discover_advice_bounded_v20.c`):** `CAP_DISC_STEPS = 2^42` unit steps (`512` loads, `512` stores, `2,048` `neutral_caps(K)` per step; actual `2.25B` steps, `< 1 MiB` RAM).
   - **Exhibited `3x` Startup `P0a/P1P2`:** `+ 2^29` `ab = 15` loads, `+ 2^29` `ab = 15` stores, `+ 2^30` `neutral_caps(K)`.
   - **Exhibited `G.PRB` (`2,080` probe windows = `32` Pilot + `2,048` Held-Out):**
     - `+ 2,080 * 49,170 = 102,273,600` explicit `target_compressions` (`6,865,933,588,800` g),
     - `+ 2,080 * 151,584,768 = 315,296,317,440` g billed separately in `direct_gate_components` (`offline_gprb_sret_outptr_mux`, never inside `neutral_caps(K)`),
     - `+ 2,080 * (8,263,369 + 2,359,299 + 1,000) = 22,097,229,440` `neutral_caps(K)` (covering zero-addressed-memory online ops + `786,433` `SplitMix64` calls/window at `3*K` each + control/variance accumulators),
     - `+ 2,080 * 512 = 1,064,960` `ab = 15` loads & stores (`4x` straddle-RMW bound for `PRB_OUT` arrays, `<= 360 <= 512`/win).
   - **Wave-19C Tail Certification (`17.59T` Step-21 evals + Steps `22..23` DP, streaming `< 256 KiB < 1 MiB` RAM):** `+ 2^49 = 562,949,953,421,312` `neutral_caps(K)` (covering `>= 32*K` per Step-21 eval + all DP calls) and `+ 2^32 = 4,294,967,296` `ab = 15` loads & stores (covering `128 KiB` `S18` table + streamed Step-19 DP reads/writes).
   - **Exact Offline Totals:** `2,251,804,646,588,416` `load_unsigned(width=32, address_bits=15)` (`50,344,122` g each), `2,251,804,646,588,416` `store(width=32, address_bits=15)` (`100,821,131` g each), `9,570,172,379,133,568` `neutral_caps(K = 6,375)`, `102,273,600` `target_compressions` (`67,133` g each), `315,296,317,440` g `offline_gprb_sret_outptr_mux`, plus `5,000` g for final output serialization = `340,455,628,964,211,697,916,488` offline gates (`preprocessing_log2 = 62.33`, exact `62.3216`, `< 1e-6` bits impact on `time_log2`).

## Appendix G.BR: Exhibited 32-Bit Program-Counter Control Circuits (`96g / 96g / 192g`)

Because compiled `.text = 441,477 B < 2^19 < 2^32`, every online instruction address fits in `32` bits. Define the standard 1-bit `select(s, a, b) = ((a ^ b) & s) ^ b` (`1 XOR + 1 AND + 1 XOR = 3` B2 gates; complemented wires and 32-way fanout of `s` are free under `collision-gates-v3`), and its 32-bit parallel vector `select32(s, A, B)` = `32 * 3 = 96` B2 gates (`32 AND + 64 XOR`):
- Conditional branch (`wasm_branch_if_32bit_pc`): `PC' = select32(cond, PC_taken, PC_next)` = `1 x select32 = 96` gates (`50,830,212 x 96 = 4,879,700,352` g/win).
- Unconditional join/return (`wasm_branch_join_ret_32bit_pc`): `PC' = select32(sel_ret, LR, PC_join)` = `1 x select32 = 96` gates (`19,866,734 x 96 = 1,907,206,464` g/win).
- Direct non-recursive call (`wasm_call_overhead_32bit_pc`): `LR' = select32(1, PC_ret, LR); PC' = select32(1, PC_callee, PC)` = `2 x select32 = 192` gates (`1,265,848 x 192 = 243,042,816` g/win, incl. outer call to `run_r39_v20_online_window`).

## Appendix G.STK / G.STK.2 / G.STK.3: Exact `objdump -dr` Online Stack, Static Call Graph, and `sret` Accounting

### G.STK.2 (`wasm_sret_outptr_mux`, `k = 2`)

Online code passes only `M = 2` fixed-address 256-bit output pointers (`&C39_CV_IN0`, `&C39_CV_IN1`) to `independent_uniform_random256` (`2 x 49,152 = 98,304` calls/window). Under the exact `collision-gates-v3` `addressed_memory` store formula for `M = 2`, `w = 256`: `2*(M-1) + 3*w*M = 2 + 1,536 = 1,538 <= 1,542` gates/call (conservatively charged `1,542g`), totaling `98,304 x 1,542 = 151,584,768` gates/window (and separately billed as `offline_gprb_sret_outptr_mux` for `2,080` `G.PRB` windows).

### G.STK.3 (`am_online_stack_fixed`, Complete 14-Function Static Call Graph & `objdump -dr` Audit)

Disassembling `r39_v20_freestanding.o` (`objdump -dr`, `149,591` lines) across all `14` online functions proves **`indexed_mem = 0`**, `28` callee-saved `push` instructions, `7` fixed-offset stack writes, and a strict non-recursive call DAG (`0` cycles, compile-time constant `%rsp` per call site, so every stack slot is a fixed-address register):

| Online Function | `.su` (B) | Pushes | Stack Writes (bits) | Depth | Callers |
| :--- | ---: | ---: | :--- | ---: | :--- |
| `run_r39_v20_online_window` | `96` | `6` | `1` (`256b`: `vmovdqa %ymm1,(%rsp)`) | `0` | `find_sha256_r39_collision` |
| `s1_v20_u128_8blk` | `8` | `0` | `0` | `1` | `run_r39_v20_online_window` |
| `roll_bp_limbs` | `8` | `0` | `0` | `1` | `run_r39_v20_online_window` |
| `flush_batch_v20` | `32` | `1` | `0` | `1` | `run_r39_v20_online_window` |
| `s15_filter_256` | `8` | `0` | `0` | `2` | `flush_batch_v20` |
| `drain_limb_64` | `16` | `1` | `0` | `2` | `flush_batch_v20` |
| `handle_true_claw` | `32` | `3` | `0` | `3` | `drain_limb_64` |
| `stage2_eval_3way_u252_leanbase` | `32` | `1` | `0` | `4` | `handle_true_claw` |
| `s2_compute_znet` | `8` | `0` | `0` | `5` | `stage2_eval_3way_u252_leanbase` |
| `s2_eval_3way_core` | `8` | `0` | `0` | `5` | `stage2_eval_3way_u252_leanbase` |
| `process_s2_stream_v20` | `16` | `1` | `0` | `4` | `handle_true_claw` |
| `stage3_check_y` | `56` | `6` | `2` (`64b`: `0x27f4d`, `0x28073` post-loop DAG) | `5` | `process_s2_stream_v20` |
| `test_verified_good_pair` | `32` | `3` | `0` | `6` | `stage3_check_y` (`-Os` tail-jmp) |
| `compress39_ver_reg` | `64` | `6` | `4` (`256b`: `4x mov64`) | `7` | `test_verified_good_pair` |

**Post-loop CFG proof for `stage3_check_y`'s `2 x mov32` spills:** Instruction-level CFG traversal of `objdump -dr` verifies that both `0x27f4d` (`mov %ebx,-0x10(%rsp)`, `load_cv_slot` mux) and `0x28073` (`mov %ebp,-0xc(%rsp)`, `W_18` reconstruction) lie inside the same straight-line post-loop basic block starting at `0x27b1a` entered exclusively on `S3_BEST_TR != 0` after all `S3_I0..S3_I30` prefix loops exit (`reaches_self = False`, `0` cycles across all `275`/`220` reachable instructions ending at `0x283cd`/`0x283dc`). Thus both writes execute at most once per call (and only on good pairs `<= 688` << `CAP_F10_HIT + 1 = 132,501`).

Charging every stack spill, callee-saved push, and call return-address write at `3g/bit` (`64`-bit word = `192g`, `256`-bit vector = `768g`) at `CAP + 1` bounds:
- Explicit fixed-offset stack writes (`fe`): `49,152 * 768 + (CAP_F10_HIT+1) * 192 + 2*(CAP_G_R18+1) * 768 = 63,202,752` g/win.
- Callee-saved register pushes (`push`): `6*192 + (CAP_FLUSH+1)*192 + 16*(CAP_FLUSH+1)*192 + (CAP_S15_D19+1)*3*192 + (CAP_CLAW+1)*192 + (CAP_S2_STR+1)*192 + (CAP_F10_HIT+1)*6*192 + (CAP_G_R18+1)*3*192 + 2*(CAP_G_R18+1)*6*192 = 338,170,560` g/win.
- Call return-address writes (`call`): `1,265,848 * 192 = 243,042,816` g/win.
- **Total `am_online_stack_fixed`:** `644,416,128` gates/window.
