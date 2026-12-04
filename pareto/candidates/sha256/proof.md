# Ordinary Two-Block Collision Attack on 39-Step SHA-256 in Under One MiB (Published-Core `id=351`, Narrow-Width `v7` Gate-Ledger Native, `NBANK = 16`, `lo31`-Paired `K = 4` `k4q`, 5-Disjoint-Carrier Tail)

## 1. Target, Output, and Attribution

Target profile: `sha256-r39-prefix-v1` (FIPS 180-4 SHA-256 reduced to compression steps `0..38`, standard fixed IV, standard feed-forward, standard FIPS 180-4 padding).
Attack class: `ordinary-collision` (`success_probability >= 0.39`).
Gate-ledger constants for `sha256-r39`: literal 39-step compression numerator `N = 67,133` gates, canonical 32-byte complete-hash denominator `D = 59,073` gates, neutral aggregate cap `K = 6,375` gates; narrow-width integer and select caps from `scoring-policies/hashsmash-operation-gate-caps-v7.json`.
Peak memory: Harvard `gate-ram-256-v1` fixed native program architecture (`collision-gates-v2`, where fixed native instruction scheduling and native dispatch are `0`-gate primitives while static code image bytes, advice, constants, registers, and FULL provisioned data RAM all count toward `memory_includes`) — both the standalone one-time offline advice-generation stage (native code `30,848` B + offline ROM/tables `48,576` B + `26` architectural regs `832` B + FULL provisioned `MEM_OFF[0..30,259]` `968,320` B = exact `1,048,576` B; peak live `747,264` B in Phase O2B) and the subsequent online attack stage (native code `91,200` B + RO advice/constants `7,616` B + `26` architectural regs `832` B + FULL provisioned `MEM[0..29,653]` `948,928` B = exact `1,048,576` B; live Phase W `1,041,376` B `<= 1,044,224` B import-time assertion `<= 2^20 = 1,048,576` B) run sequentially in strictly `<= 2^20` bytes total (`memory_log2_bytes = 20`).

This submission directly extends our accepted pure-primitive gate-ledger submission `af429d1e` (`95.8708` canonical complete-hash equivalents, `valid: true`, `status: review`), built atop Porechna et al. (`arXiv:2611.38903`, Zenodo `doi:10.5281/zenodo.24556799`, HashSmash PR #1809 / `76d8a279`, anchored on accepted `d3a46ae6`) and Li et al. (`ePrint 2026/1120`, Table 10). Retaining `id=351`'s exact on-fibre `172`-byte advice (`h4 = 0x008d17b4`, `K4_HD = 0`, `103,620,408` rule-generated entries) and all zero-loophole flat-array offline/setup lowerings, we introduce five concrete algorithmic and gate-level upgrades:
1. **54-category narrow-width `v7` Boolean-gate machine (`Mach`):** Replaces 256-bit arithmetic/shifts on narrow scalar fields (`8/10/16/32/64`-bit indices, table slots, SHA-256 words, and `ctz256`/`pop32`/custom-width barrel selects) with exact `integer_caps_by_width` primitives from `hashsmash-operation-gate-caps-v7.json`, and replaces branch-trapping `m.ld`/`m.st` with branchless clamped 16-bit addressing (`add16 + unsigned_compare16 + select16 = 183` gates vs `3,827` gates) clamping out-of-bounds reads/writes to dedicated static guard words `MEM[29,653]` (zero read-sink) and `MEM[29,652]` (write-sink).
2. **`16`-bank parallel bit-sliced walk (`NBANK = 16`, `4,096` lanes/step) + CV-bit-branched `static_step_B` + charged `T_CV = 4,096` CV screening:** Screens `4,096` candidate first-block nonces (`M0[15] += 1`, all `4,096` literal 39-step compressions and `pop32` scoring ops fully charged inside `GCAP_WIN`) to minimize CSA density and balance in `static_step_B`, amortizing `160 + popcount(Rs) <= 191` CV-bit branches across `16` banks (`4,096` lanes) while raising the distinguished-point table to `TAB_W = 20,480` words (`122,880` 42-bit slots, `K4_MAX = 1,500`), boosting uncapped F9 claw yield from `944` to `~1,220` claws/window while cutting per-window gates from `428.5B` to `165.5B`.
3. **Exact `lo31` kappa-group pairing + `K = 4` SIMD `k4q` evaluation:** Exploits the exact algebraic symmetry `(k0, k1) = (lo31, lo31 | 2^31)` across all `68` kappa-groups (asserting `B0 == B1` on all `34` pairs at setup!), halving prefix blocks from `280` to `140` (`-80,640` B resident RAM) and evaluating `K = 4` blocks in lockstep (`_k4_bk`, `4x` branch amortization plus early-exit bit-23/25/27 masks).
4. **Analytically bounded worst-case `GR_SLACK` on every inter-guard path:** Guards every loop (`g0` every `32` `t_cv` / `4,096` `tab` words, `g8` every `_i1` step, `g1` every `32` `_hg` calls `<= 288` hits, `g2l` every `32` `_cl` calls, `g3` every `_s2` step, `g4`/`g5` every `16` wheel/queue ops, `g6` every `_s2` collision `fl` iter, `g12` every `64` `k4d` probes, `g11`/`g13`/`g14`/`g15` on `k4q`), keeping `GR_SLACK` total to `72,021,320` gates (`0.044%` of `GCAP_WIN`) with `>= 1.4x-2.0x` analytical margin above the worst-case adversarial path in every category.
5. **5 pairwise-disjoint XOR-state carriers (`C0..C4`) in `r39-mate-01..14` + 100% distribution-free `99%` Empirical-Bernstein `Y_LB`:** Captures all 5 disjoint row-18..23 XOR-state carriers (`disjoint_ok = 1`, `1,627` independently recompressed collisions, `99.9%` Student-t LCB `p_tail = 2^-74.5464`), and prices window claw yield strictly via the distribution-free Maurer-Pontil (COLT 2009, Thm 4) one-sided `99%` Empirical-Bernstein LCB `Y_LB = 1172.69` over `[0, 1500]` (crediting `0` claws to any capped window).

## 2. On-Fibre 172-Byte Advice (`id=351`, `K4_HD = 0`) and Construction Audit

### 2.1 Advice Constants and Verified Invariants

The shipped program fixes `A[8..11]`, `E[12..15]`, and `W[12..15]` to the explicit 39-step SFS collision `(CV_351, MP_351, M_351)` preserving Table 12's exact published core (`A[12..15]`, `E[12]`, `E[13]`, `E[15]`, `W[16] = 0xbca1c321`, `W[17] = 0x71e9ba98`, `Delta s0(W12) = 0xf9fe232c`, and all step 16..38 state differences):

- `CV_351 = 39270038 48b1db34 2a52ee53 3ccebf95 0c46e14c 1be67ece c419180a d107377e`
- `MP_351 = e3da7e02 00325ad5 ac6246b3 86b50b22 e958b1fe 255d831f ef60aa41 3370e523 b7793b56 08cfe0c8 40476f09 16ecf668 e81e9d82 aa6e62c3 43768778 4890b65c`
- `M_351  = e3da7e02 00325ad5 ac6246b3 86b50b22 e958b1fe 255d831f ef60aa41 3370e523 f7793b56 004ff0c8 00476f09 1ceed33c e80e8582 aa6e62c3 43768778 4890b65c`

Verified invariants (checked deterministically in `r39-transplant-claw` trial 0):
- `compress39(CV_351, MP_351) == compress39(CV_351, M_351)` with `MP_351 != M_351`, `MP_351[i] - M_351[i] == DL[i]` (nonzero only at `i in {8..12}`).
- `(E14, E11, E10, E9, E8) = (0x9cca05a1, 0xff01b8e4, 0x9e2b27ed, 0xb227eff1, 0x899478a0)` (step-output notation; indices `12..15` in 0-indexed `BE`).
- `(a2, a3) = (0xd74e0c9c, 0x82b603e8)` lies directly on the target fibre `FIB = h4(a2, a3) = 0x008d17b4 = 9,246,644`, so `K4_HD = 0`.
- Exact `lo31` pairing: all `68` active kappa-groups pair into `34` `(lo31, lo31 | 2^31)` pairs with bit-identical `18`-bit prefix block tables (`B0 == B1`, asserted at import), reducing stored prefix blocks from `280` to `140` (`512` classes, `103,620,408` valid `(a2, a3)` entries, `32,415,852` distinct `(a2, W10)` keys).
- Exhibited advice-construction check (`verify_advice_construction()` in `experiments/r39joint_k4.py`): `g16_fibre_size = 2`, `g17_fibre_size = 1`, `fibre_dfs_ops = 1,944`, `downward_inv_ok = 1`, `advice_slice_cands = 256`, `advice_slice_hits = 1`, `ops_per_cand = 422`.
- Non-uniform advice size: `CV_351` (32 B) + `M_351` (64 B) + `MP_351` (64 B) + `K4_CUBE = 0xa247cfda` (4 B) + `K4_GOOD = (0x2000be60, 0xe000be60)` (8 B) = `172` bytes (`nonuniform_advice_log2_bytes = 7.426265`; `FIB = 0x008d17b4` derived from `(CV_351, M_351)` with `K4_HD = 0`).

### 2.2 Self-Contained Advice Construction and Selection Cost Audit (Exhibited Flat-Array Word-RAM Lowerings)

Every stage of the one-time offline procedure that selects `id=351`, constructs `(CV_351, MP_351, M_351)`, and computes the exact 256-bit window budget `BW_CONST` runs in a standalone offline preprocessing execution (**Stage A**) on the Harvard `gate-ram-256-v1` machine defined in Section 3.0 (fixed native offline program image `30,848` B + read-only offline tables `48,576` B + `26` architectural registers `832` B + full provisioned mutable data RAM `MEM_OFF[0..30,259]` = `968,320` B -> exact `1,048,576` B = `2^20` B; zero module imports, zero dynamic allocation, zero recursion, zero floating-point/log/pow/SAT library calls). Stage A emits ONLY the `172`-byte non-uniform advice `(CV_351, M_351, MP_351, K4_CUBE, K4_GOOD)` and the `32`-byte integer `BW_CONST` (`<= 204` B total inside Stage B's `7,616` B RO advice/constants region) and terminates before Stage B (the online attack machine) begins. In all one-time offline/setup programs below, every RAM load/store explicitly charges `4` old-word-RAM primitives (`ADD` effective address + `LTU` bounds check + `BNZ` bounds trap + `0`-gate 256-bit word transfer) and every non-compression instruction is priced conservatively at `K = 6,375`, while literal 39-step compressions are charged exclusively in `target_compressions` (`N = 67,133`).

#### 2.2.1 Stage 1 — Published-Core Tuple Enumeration (`STAGE1_ENUM`, `offline_advice_stage1_dp_K` = `2^47 = 140,737,488,355,328` ops, `program_enforced_limit`, `K = 6,375`)

Fixing the published differential core of Li et al. (`ePrint 2026/1120`, Table 10) leaves 5 32-bit state words `(E14, E11, E10, E9, E8)`. The complete flat-array 4-stage bit-serial DP word-RAM program `STAGE1_ENUM` uses strictly 256-bit word-aligned static arrays (packed 8x32-bit `E11_BUF[2048]` = `65,536` B for `<= 16,384` `E11` values, packed 1-word-per-5x32-bit-tuple `TUP_OUT[1224]` = `39,168` B, DP tables & depth-65 stacks `4,347` words = `139,104` B; full Phase O1 peak `324,128 B < 2^20 B` in Section 5) with a hard program-enforced primitive budget counter `s1_ops < S1_LIM = 2^47 - 4,096 = 140,737,488,351,232` checked inside every bit-loop iteration (`k = 0..31`) and every DFS pop. Every DP/DFS/reachability helper body invoked below is exhibited primitive-by-primitive in Appendix B.3 (max unguarded block `2,262 <= 3,072 < 4,096`):
```text
00  LDI s1_ops, 0; LDI n_tup, 0; LDI S1_LIM, 140737488351232   ; 2^47 - 4096 (max unguarded block <= 3,072 < 4,096)
01  FOR m = 0 .. 1023:
02    ADD s1_ops, s1_ops, 512; LTU g, s1_ops, S1_LIM; BNZ g, L0_OK; BNZ 1, END_OF_STAGE1
03  L0_OK: INLINE B.3.1 L0_BODY (216 <= 512 ops; skips unless dW15, dA[10,9,8], dA[7] hold)
04    INLINE B.3.2 BUILD_TR16_LV16 + DFS_E11 -> packed E11_BUF[2048] (8x32-bit/word, cap c11 <= 16,384)
05    FOR i11 = 0 .. c11 - 1:
06      ADD s1_ops, s1_ops, 256; LTU g, s1_ops, S1_LIM; BNZ g, L1H_OK; BNZ 1, END_OF_STAGE1
07  L1H_OK: INLINE B.3.3 E11_HDR (77 <= 256 ops) + BUILD_TR10_TR9B_LV10; IF (LV10[0][0]&1)==0: CONTINUE
08      INLINE B.3.3 DFS_E10 (guarded +384/pop; 17,528,832 leaves across 96 surviving E11):
09        ON leaf k == 32: INLINE B.3.4 REACH8; IF reach8 == 0: CONTINUE
10          INLINE B.3.5 BUILD_TR9_TR8_LV9 + DFS_E9 (4,403,150,848 leaves across 7,888 surviving E10):
11            ON leaf k == 32: INLINE B.3.6 REACH4; IF reach4 == 0: CONTINUE
12              INLINE B.3.7 BUILD_TR11_TR10B_LV8 + DFS_E8 (13,303,808 leaves -> 1,224 models -> TUP_OUT[1224])
13  END_OF_STAGE1:                                             ; end of finite fixed Stage-1 schedule (emits all 1,224 exact tuples; no HALT opcode)
```
Every guard increments `s1_ops` by a strict upper bound on its exhibited Appendix B.3 primitive block and exits via a charged `BNZ 1, END_OF_STAGE1` whenever `s1_ops >= S1_LIM = 2^47 - 4,096`; because the maximum unguarded block across all of Appendix B.3 is `2,262 + 1 <= 3,072 < 4,096`, total executed primitives on ALL exit paths are unconditionally `<= 2^47 = 140,737,488,355,328` (`program_enforced_limit`, `K = 6,375`), emitting all `1,224 / 1,224` exact tuples including `id=351` in `< 2.0e13 < 0.15 * 2^47` ops.

#### 2.2.2 Stage 2 — Rule-Mask (`K4_GOOD`, `K4_CUBE`), Target-Fibre (`FIB`), and Tuple Selection (`STAGE2_SCORE`, `offline_advice_stage2_score_K` = `191,068,037,300,775,232` ops, `worst_case`, `K = 6,375`)

Starting solely from Stage 1's `N_TUP <= 1,224` packed 1-word tuples `TUP_OUT[0..1223]` (`39,168` B), the Table 10 published core, and the 8 algebraic Table 10 step-26 *Good* `Delta s0(W11)` classes `T11_GOOD[0..7]` (zero pre-fixed `K4_GOOD`, `K4_CUBE`, or `FIB`), the exhibited flat-array driver `STAGE2_SCORE` deterministically derives `K4_GOOD`, `FIB`, `K4_CUBE`, the subcube center, and winning tuple `id=351` inside `< 2^20` B static RAM (Phase O2A `387,840` B and Phase O2B `747,264` B, Section 5). Every subroutine (`B.4.1 DERIVE_GOOD_AND_ACTIVE`, `B.4.2 DERIVE_FIB_GREEDY`, `B.4.3 SUBCUBE_SEARCH + K4_COUNT`) is exhibited primitive-by-primitive in Appendix B.4:
```text
00  LDI idx, 0; LDI best_idx, 0; LDI best_score, 0             ; 3 ops (covered by +64 fixed driver overhead)
01  S2_LOOP:
02    LTU g, idx, n_tup; BNZ g, S2_BOUND; BNZ 1, END_OF_STAGE2 ; exit branch executes <= 1x (covered by +64 overhead)
03  S2_BOUND: LTU g, idx, 1224; BNZ g, S2_BODY; BNZ 1, END_OF_STAGE2 ; hard cap <= 1,224 iterations
04  S2_BODY:
05    INLINE B.4.1 DERIVE_GOOD_AND_ACTIVE(TUP_OUT[idx])        ; <= 17,179,885,568 ops
06    INLINE B.4.2 DERIVE_FIB_GREEDY(VA_DP, nva) -> fib        ; <= 4,294,967,296 ops
07    INLINE B.4.3 SUBCUBE_SEARCH(fib, K4_GOOD, xor_all2, ch_bits, v_ref) ; <= 156,079,862,811,040 ops + 280*4 COMPRESS39
08    ADD idx, idx, 1; BNZ 1, S2_LOOP                          ; outer loop overhead <= 128 ops/tuple
09  END_OF_STAGE2:                                             ; end of finite fixed Stage-2 schedule (no HALT opcode)
```
Total Stage 2 primitive bound: `1,224 * (17,179,885,568 + 4,294,967,296 + 280 * (556,958,318,908 + 469,762,048 + 512) + 128) + 64 = 1,224 * 156,101,337,664,032 + 64 = 191,068,037,300,775,232` old-word-RAM primitives (`worst_case`, `K = 6,375`), plus `1,224 * 280 * 4 = 1,370,880` literal `COMPRESS39` calls from `S0` of each `BUILD_K4_Q` invocation (charged in `target_compressions`). On `id=351`, `B.4.1` uniquely selects `K4_GOOD = (0x2000be60, 0xe000be60)`, `B.4.2` uniquely selects `FIB = 0x008d17b4`, and `B.4.3` uniquely selects `K4_CUBE = 0xa247cfda` (`103,620,408` entries, `68` half-groups / `34` paired `lo31` groups, `140` paired blocks).

#### 2.2.3 Stage 3 — Single-Tuple 39-Step SFS Collision Construction (`STAGE3_SFS`, `offline_advice_stage3_inv_K` = `2^42 * 1,024 + 2^25 = 4,503,599,660,924,928` ops, `program_enforced_limit`, `K = 6,375`, plus `2^43` literal compressions in `target_compressions`)

With `id=351`'s `(A[10..15], E[10..15], W[8..15])` fixed in registers, `(W[16] = G16, W[17] = W17PUB)` do NOT depend on `W[3..7]`, and for EVERY `(W[2], W[3..7]) in (Z/2^32)^6` (with `W[1], W[0]` uniquely solved from `W[17], W[16]`), the 14-step `INVERT_DOWNWARD` bijection deterministically preserves `CV0 == CV1`, `A[4..19]`, `E[8..19]`, `W[8..17]`, `FIB = 0x008d17b4`, `K4_HD = 0`, `C9_CONST`, `K4_CUBE`, `K4_GOOD`, and the entire `K4_Q` table bit-for-bit. `STAGE3_SFS` executes the complete iterative primitive-level `SOLVE_ROW_EXACT` body of Appendix B.2 once for `r = 16` and `r = 17` (shared hard cap `dfs_pops < 4,096`, `2,258 <= 4,096` ops/pop -> all pre-loop setup + DFS + schedule + terminal `S3_FOUND`/`END_OF_STAGE3` work `<= 16,777,918 < 2^25 = 33,554,432` ops), draws uniform `0`-gate `RAND` `W[2]`, solves `W[1], W[0]`, and tests at most `2^42` uniform `0`-gate `RAND` `(W[3..7]) in (Z/2^32)^5` candidates (`592 <= 1,024` ops/cand + `2` `COMPRESS39`):
```text
00  LDI dfs_pops, 0                                            ; shared cap dfs_pops < 4,096 (<= 2^25 fixed overhead)
01  INLINE B.2 SOLVE_ROW_EXACT(r=16) -> W16 = G16; INLINE B.2 SOLVE_ROW_EXACT(r=17) -> W17 = W17PUB
02  RAND r_pre; AND W[2], r_pre, M32; solve W[1], W[0] (28 ops); LDI cand, 0; LDI LIM3, 2^42
03  S3_LOOP:
04    RAND r_cand; unpack W[3..7] [9] + unrolled 14-step INVERT_DOWNWARD [532] + W2=W+DL [32]
05    COMPRESS39 H1, CV, W; COMPRESS39 H2, CV, W2              ; 2 literal compressions (in target_compressions)
06    EQ H1==H2 [15]; BNZ eq_all, S3_FOUND [1]; ADD cand,1; LTU cand,LIM3; BNZ S3_LOOP [3] ; 592 <= 1,024 ops/cand
07    BNZ 1, END_OF_STAGE3                                     ; fail exit via charged BNZ (1 op, covered by 2^25 fixed overhead)
08  S3_FOUND: STORE CV[0..7], W[0..15], W2[0..15] -> ADV_OUT[0..39] [160]
09  END_OF_STAGE3:                                             ; end of finite fixed Stage-3 schedule (no HALT opcode)
```
Every loop iteration executes `592 <= 1,024` old-word-RAM primitives plus `1` `0`-gate `RAND` draw and `2` literal `COMPRESS39` calls, bounded by `cand < 2^42`. Therefore total Stage 3 non-compression work is unconditionally `<= 2^42 * 1,024 + 2^25 = 4,503,599,660,924,928` primitives (`program_enforced_limit`, `K = 6,375`) and total Stage 3 literal compressions are `<= 2^43` (charged in `target_compressions`). At step `18..38` rate `~2^-36` (`ePrint 2026/1120` Table 10; `76d8a279` Section 9), `2^42` pairs fail with probability `<= exp(-64) < 1.6e-28` (`> 98.16%` even at `16x` worse rate `2^-40`).

#### 2.2.4 Combined Preprocessing & One-Time Setup Total (`preprocessing_log2 = 54.24`)

Summing all five one-time `K`-priced categories (`one_time_setup_K + offline_advice_stage1_dp_K + offline_advice_stage2_score_K + offline_advice_stage3_inv_K + offline_bw_calc_K = 195,712,931,409,567,356` primitives at `K = 6,375`) plus all one-time literal 39-step compressions (`2^43 + 1,224 * 280 * 4 + 4 = 2^43 + 1,370,884 = 8,796,094,393,092` at `N = 67,133`) gives `1,248,260,445,940,883,339,736` gates, i.e., `log2(1,248,260,445,940,883,339,736 / 59,073) = 54.230198 <= 54.24` canonical complete-hash equivalents (`preprocessing_log2 = 54.24` in `claim.json`; all included inside total `B`).

## 3. Charged 256-Bit Gate-RAM Execution Model and Static-Array `BUILD_K4_Q` (`one_time_setup_K`)

### 3.0 Charged 256-Bit Gate-RAM Machine vs. Python Verification Harness

The charged online attack (**Stage B**) and standalone offline advice constructor (**Stage A**) each execute on the published Harvard 256-bit gate-RAM machine (`gate-ram-256-v1` / `gate-ram-256-supplied-address-oracle-v1` + `hashsmash-operation-gate-caps-v7.json` narrow-width integer/select primitives), where fixed native instruction scheduling and fixed native instruction dispatch are built-in `0`-gate machine semantics (`collision-gates-v2` `gate_ram_semantics`: *"NOT, fixed wiring, fanout and fixed instruction scheduling are free"* and *"Fixed native instruction dispatch is free"* — **NOT** a stored-program interpreter, with **ZERO** RAM-resident program counter and **ZERO** instruction fetch/decode from mutable data RAM). Every byte of ALL four machine memory regions — the fixed native program image (Harvard RO code), compile-time RO advice & constant tables, the `26`-word architectural register file, AND the **FULL provisioned mutable static data RAM** (including unused slack and guard sinks) — is counted explicitly in `memory_includes` and sums to **EXACTLY `2^20 = 1,048,576` bytes** in each non-overlapping stage (plus the stateless `0`-gate `RAND` oracle `independent-uniform-random256`). Specifically, Stage B provisions: (i) fixed native online program image (`<= 15,200` native instructions × `6` B = `91,200` B), (ii) RO non-uniform advice & constant tables (`7,616` B), (iii) `26` architectural 256-bit scalar registers (`832` B), and (iv) **FULL provisioned static mutable data RAM `MEM[0..29,653]` (`29,654` words = `948,928` B**, with `MEM[29,652]` as the dedicated never-read write-sink and `MEM[29,653]` as the dedicated permanently zeroed read-sink): `91,200 + 7,616 + 832 + 948,928 = 1,048,576` B = exact `2^20` B (and Stage A offline terminates before Stage B starts, so offline and online code/tables are never loaded simultaneously). **The charged gate-RAM machine executes zero module imports, zero dynamic allocation, zero heap/GC, zero recursion, zero I/O, zero Python containers, and zero library calls.**

On the online attack path (`Attack.run_window`), every dynamic RAM array `arr` lives inside the static mutable data RAM `MEM[0..29,426]` (`base_arr + len(arr) <= 29,427 < 29,652 < 29,654 < 2^15`), and every dynamic access `m.ld(arr, i)`, `m.st(arr, i, v)`, and metadata table read `m.lm(n)` explicitly executes **branchless clamped 16-bit addressing** (valid because every caller supplies a proven 16-bit index `i`!): `ea = add16(base_arr, i)` (`74` gates), `ok = unsigned_compare16(len(arr) - 1, i)` (`61` gates, checking `0 <= i <= len(arr) - 1` so `ea` cannot wrap when `ok == 1`), `sf = select16(ok, ea, 29653 [ld] / 29652 [st])` (`48` gates, unconditionally clamping out-of-bounds addresses to `MEM[29,653]` / `MEM[29,652]`), followed by the `0`-gate supplied-address 256-bit word transfer (`one-word-load256` / `one-word-store256`). Total addressing+bounds cost per dynamic RAM access is `183` gates (all counted inside `m.c[25, 29, 30]`). Fixed compile-time constant addresses (such as unrolled `static_step_B` bank/bit planes inside `MEM[3,376..8,946]`), fixed-position bit-field extraction/concatenation (e.g., `(wi << 3) | q`, `(i << 4) | k`, `b << 8 | l`, `b << 7 | l`, `q | 128`, `w & M32`), fixed shifts/rotates, bitwise complements, and 1-bit-to-256-bit fanout (`bc1`, `m.z[7]`) cost `0` gates under `collision-gates-v2` (`not = 0, constant = 0, wire = 0, fanout = 0, fixed_bit_permutation = 0`). **No subroutine call or return is ever treated as free:** Stage A offline (`STAGE1_ENUM`, `STAGE2_SCORE`, `STAGE3_SFS`), Phase S `BUILD_K4_Q`, `WIN_LOOP`'s single `run_window` body, `cap()` (all 15 guard sites), and every helper outside the 4 shared Phase-W blocks below are **100% inlined**, while all 4 shared Phase-W blocks (`static_step_B`, `STAGE_16B_EVEN/ODD`, `_s2`, `_k4_hit`) are entered and exited strictly via explicit `LDI` (`0` gates) + fixed `ST` to `MEM[3,372..3,375]` (`0` gates, in `window_static_st256`) + `BNZ 1, ENTRY` (`conditional-branch256 = 1,532` gates) + fixed `LD` (`0` gates, in `window_static_ld256`) + balanced binary return-tree `BNZ` (`conditional-branch256 = 1,532` gates), fully charged in `window_subroutine_dispatch_br256` (Section 4.1).

The shipped file `experiments/r39joint_k4.py` (`import sys, random` at top level only) is the executable host verification harness that emulates this gate-RAM machine in Python (`serve()` and `k4_budget()` are test-harness helpers outside the charged `--attack` path).

### 3.1 Complete Flat-Array Word-RAM Lowering `BUILD_K4_Q` (`one_time_setup_K` = `556,958,318,908` ops, `worst_case`, `K = 6,375`)

Inlined directly at Stage B startup before `WIN_LOOP` (Section 4.2; zero `CALL`/`RET`, zero `HALT` opcodes), `BUILD_K4_Q` deterministically zeroes the **entire provisioned mutable data RAM** `MEM[0..29,653]` (`29,654` words = `948,928` B; when inlined inside Stage A Phase O2B `B.4.3`, `S0` zeroes `MEM_OFF[1,224..30,259]` = `29,036 <= 29,654` words so `TUP_OUT[1224]` at `MEM_OFF[0..1,223]` remains intact), constructs the rule-generated unpruned `fix-~CUBE18` lookup table `K4_Q` in `MEM[0..3,307]`, and pairs the `68` active kappa-groups by `lo31` into `34` pairs with `140` shared prefix blocks (asserting exact bit-for-bit `B0 == B1` on every pair). Every array is fixed-capacity 256-bit-word-aligned inside the Phase S static scratch slice `MEM[3,376..19,361]` (`511,552` B = `407,360` B `BUILD_K4_Q` scratch + `PKEY[128]+PIDX[128]` `8,192` B + non-aliasing `K4_Q_PBLK[150][20]` `96,000` B; live Stage B Phase S occupancy `719,296` B inside exact `1,048,576` B): `C_ARR[1792]` packing `(a3,E11,t16,C17K,kap)` in 160 bits, `KEY[1792]`, `RC[66]`, `NX[128]`, `CLS_STK[64]` packing `(b,bw,v)`, `V[256]` packing `(Kv,Tv,A7,E1)`, `PL[128]`, `F[3656]` (exact `_LV` state counts `sum_(i=0..31) (8<<len(_LV[s][i])) = 576 + 1,528 + 1,528 = 3,632` for `s = 0, 1, 2`, plus `3 * 8 = 24` terminal states at `i = 32` -> `3,656` words), `OUT_NS[16]`, `OUT_P[16]`, `MM[3632]` packing `(tg:16,deg:2,ns0:12,x0:1,ns1:12,x1:1)` in 44 bits, `LF_STK[128]` packing `(i,s,v,p)`, `BMP[1024]`, `W_BLK[32]`, `K4_Q_HDR[128]`, `K4_Q_CS[1792]`, `K4_Q_BLK[300][20]`, `PKEY[128]`, `PIDX[128]`, and `K4_Q_PBLK[150][20]`. Every called helper (`EXPAND39`, `K4_CTUP`, `K4_ST`, `CTZ256`, `K4_ACC`, `K4_NEW`, `K4_TR`) is inlined primitive-by-primitive in Appendix B.1, and every `LD`/`ST` below charges `4` old-word-RAM primitives (`ADD` effective address + `LTU` bounds check + `BNZ` trap + `0`-gate transfer):
```text
S0  ; Full provisioned data RAM zeroing MEM[0..29,653] + constant derivation (exact sum 316,540 ops; +4 COMPRESS39 in target_compressions):
    FOR i = 0 .. 29653: ST(0, i, 0) [4] + ADD i,1; LTU i,29654; BNZ [3] -> 7 <= 10 ops/word -> 29,654 * 10 = 296,540 ops
    COPY CV/M/MP (40*4=160) + 2*INLINE B.1 EXPAND39 (2*1,081=2,162) + BA/BE/K4 scalar derive (<300) + 32-bit popcount(K4_CUBE)<=18 guard (96; on >18 BNZ 1,END_OF_STAGE) = 2,718 <= 20,000 ops; 4 COMPRESS39 in target_compressions
S1  ; K4_CLS (r39joint_k4.py _k4cls) — static DP + depth-32 DFS (popcount(K4_CUBE)<=18 enforced) + 8-gap Shell sort (exact sum 1,434,436,096 ops):
    S1a (DP): FOR i=0..65: ST RC[i],0 [7] (462); ST RC[64],1; ST RC[65],1 [8]; FOR i=0..127: ST NX[i],-1 [7] (896) -> 1,366 <= 2,048 ops
        FOR b=31..0 (32), bw in {0,1} (2), bt in {0,1} (2) (exact 128 triples): extract 7 bits (e9,e8,e9p,e8p,di,cube_b,e11a_b) [14] + cube skip [4]
          + d=(e9p?e8p:bt)-(e9?e8:bt)-bw [10] + (d&1)==di [3] + nb=(d<0) [2] + LD RC[(b+1)*2+nb] [6] + ST RC[b*2+bw],1 [6] + ST NX[b*4+bw*2+bt],nb [7] + ctrl [3]
          -> 55 <= 64 ops/triple -> 128 * 64 = 8,192 ops; S1_DP = 2,048 + 8,192 = 10,240 ops
    S1b (Depth-32 DFS on CLS_STK[0..63]): given low b bits v[0..b-1], subtraction borrow bw(v[0..b-1]) is unique; with popcount(K4_CUBE) <= 18,
        each depth b in 0..32 has <= 2^18 = 262,144 reachable (v,bw) states -> <= 33 * 2^18 = 8,650,752 pops and <= 2^18 = 262,144 leaves unconditionally!
        PUSH (0,0,0) [5]; LDI nc, 0; WHILE sp > 0 (<= 8,650,752 pops):
          EQ+BNZ [2] + SUB sp,1 [1] + LD CLS_STK[sp] [4] + unpack(b,bw,v) [5] + EQ b,32; BNZ [2] + 2*bt in {0,1}:(LD NX [7]+sign/BNZ [3]+VSHL/OR [2]+pack [5]+ST CLS_STK [4]+ADD sp,1 [1]+ctrl [3]=25 -> 50)
          -> 64 <= 128 ops/pop (+5 init in b=0 margin) -> 33 * 2^18 * 128 = 1,107,296,256 ops
        ON leaf b == 32 (<= 2^18 = 262,144 leaves): w11=(c11e-v)&M32 [2] + w11p=(w11+DL11)&M32 [2] + B.1 s0(w11p) [8] + B.1 s0(w11) [8] + diff=(a-b)&M32 [2]
          + match K4_GOOD[0..1] [4] + guard LTU nc,1792; BNZ [2] -> 28 <= 128 ops/leaf -> 2^18 * 128 = 33,554,432 ops
        ON accepted class (<= 1,792 classes by nc<1792 guard): a3=(v-K4_C11)&M32 [2] + INLINE B.1 K4_CTUP(a3) [29] -> 31 <= 128 ops -> 1,792 * 128 = 229,376 ops
    S1c (Sort keys, <= 1,792): FOR i = 0 .. nc-1: LD w,C_ARR[i] [4] + ((w>>128)<<32)|(w&M32) [4] + ST KEY[i] [4] + ctrl [3] -> 15 <= 24 -> 1,792 * 24 = 43,008 ops
    S1d (8-gap Shell sort on KEY[0..nc-1], C_ARR[0..nc-1], nc <= 1,792, gaps g in (701,301,132,57,23,10,4,1)):
        Outer FOR i = g .. nc-1: exact WC iters sum_(g)(1792-g) = 1091+1491+1660+1735+1769+1782+1788+1791 = 13,107 iters;
          body: LD tk,KEY[i] [4]+LD tc,C_ARR[i] [4]+MOV j,i [1]+exit check [3]+ST KEY[j],tk [4]+ST C_ARR[j],tc [4]+ctrl [3] = 23 <= 128 -> 13,107 * 128 = 1,677,696 ops
        Inner WHILE j >= g and KEY[j-g] > tk: j drops by g from i down to >=0 -> <= floor(i/g) shifts per (g,i);
          exact WC shifts sum_(g) sum_(i=g)^(1791) floor(i/g) = 1481+4445+11284+27280+68915+159668+400512+1604736 = 2,278,321 shifts;
          body: LTU+BNZ [2]+SUB jg,j,g [1]+LD kj,KEY[jg] [4]+LTU+BNZ [2]+ST KEY[j],kj [4]+LD cj,C_ARR[jg] [4]+ST C_ARR[j],cj [4]+MOV j,jg [1]+BNZ [1] = 23 <= 128 -> 2,278,321 * 128 = 291,625,088 ops
S2  ; K4_FE (r39joint_k4.py _k4fe) — ceil(nc/256) <= 7 chunks of <= 256 classes (exact sum 7 * 8,299,648 = 58,097,536 ops):
    FOR lo = 0, 256, 512, 768, 1024, 1280, 1536 (7 chunks, exact 8,299,648 ops/chunk):
      S2a (V[0..m-1], m <= 256): FOR j=0..m-1: LD C_ARR[lo+j] [5]+unpack [7]+Kv=(C17K-s1W15-t16)&M32 [3]+pack [6]+ST V[j] [4]+ctrl [3] = 28 <= 64 -> 256 * 64 = 16,384 ops
      S2b (PL[32][4], 128 w): FOR b=0..31: LDI p0..3,0 [4]+FOR j=0..m-1:(LD V[j] [4]+4*(VSHR/AND/VSHL/OR [6]=24)+ctrl [3]=31 -> <=7,936)+4*ST PL [20]+ctrl [3] = 7,963*32 = 254,816 <= 32*4*256*24 = 786,432 ops
      S2c (F[0..3655] init): FOR idx=0..3631: ST F[idx],0 [7] (25,424) + FOR idx=3632..3655: ST F[idx],L [7] (168) + 32*4*LD PL [640] = 26,232 <= 3,656 * 16 = 58,496 ops
      S2d (Backward DP over all 3,632 states i=31..0, s=0..2, v=0..(8<<len(_LV[s][i]))-1; 576+1,528+1,528 = 3,632 states):
        FOR x in {0,1} (2/state): INLINE B.1 K4_ST [<=463] + FOR q=0..nout-1 (<=16):(LD OUT_NS [4]+LD OUT_P [4]+LD F[nxt+ns] [5]+AND/OR [2]+ctrl [3]=18 -> <=288) + ST F/ctrl [10]
        -> 761 <= 1,024 ops/(state,x) -> 3,632 * 2 * 1,024 = 7,438,336 ops/chunk; sum/chunk = 16,384+786,432+58,496+7,438,336 = 8,299,648 ops
S3  ; K4_LF (r39joint_k4.py _k4lf + _k4build loop) — static MM[3632] + LF_STK[128] + BMP[1024] (exact sum 555,449,094,528 ops):
    S3a (Init): ZERO BMP[0..1023] (1,024*7=7,168) + ZERO MM[0..3631] (3,632*7=25,424) + INLINE B.1 K4_NEW [224] + scalars [5] = 32,821 <= (1,024+3,632)*8 = 37,248 ops
    ; Structural bound (proved in App. B.1): for L=1, K4_ST emits <=1 transition per x in {0,1} -> deg <= 2 at every state!
    ; Thus EVERY d=18 DFS from <=3 roots executes <= 3*(2^19 - 1) = 1,572,861 < 1,572,864 pops unconditionally.
    FOR each class c in C_ARR[0..nc-1] (<= 1,792 classes, <= 128 groups by ng<128 guard; on group change INLINE S4_K4_FIN):
      S3b (Memo misses across <= 1,792 d=18 tags + <= 128 d=32 sample tags = <= 1,920 tags; each tag misses each of 3,632 MM[idx] at most once):
        ON (MM[idx] & 0xFFFF) != tag: extract 4 bits [8] + 2*INLINE B.1 K4_ST(L=1) [<=926] + check <=2 edges against F[nxt+ns]>>l&1 [20] + pack(tag,deg,ns0,x0,ns1,x1) [12] + ST MM[idx] [4]
        -> 970 <= 2,048 ops/miss -> (1,792 + 128) * 3,632 * 2,048 = 14,281,605,120 ops
      S3c (d=18 DFS pops, <= 1,792 * 1,572,864 pops): tag += 1; push <=3 live roots [30]; WHILE sp > 0:
        EQ+BNZ [2]+SUB sp,1 [1]+LD LF_STK [4]+unpack(s,i,v,p) [6]+EQ i,18; BNZ [2]; leaf: set BMP[p>>8]|=1<<(p&255), e=1 [13];
        internal: flat idx [4]+LD MM[idx] [4]+tag-hit [3]+unpack & push <=2 children [30] -> <= 56 <= 192 ops/pop -> 1,792 * 1,572,864 * 192 = 541,165,879,296 ops
      S3d (d=32 first-live-child sample descent, <= 128 groups): because F[i][s][v]>>l&1 is exact backward reachability, every pushed node has >=1 live child -> zero backtracking -> exact 33 <= 64 pops:
        tag += 1; DFS until first i == 32 -> save sample -> 128 * 64 * 192 = 1,572,864 ops
S4  ; K4_FIN (r39joint_k4.py _k4fin, inlined at group flush) + S4_PAIR lo31 group pairing (exact sum 16,374,208 ops):
    ; Program-enforced capacity guards: ng < 128, nc <= 1,792, nb < 300 (checked BEFORE emitting any prefix -> <= 300*256 = 76,800 prefixes & <= 300 blocks unconditionally!)
    S4a (Bitmap scan+clear, <= 128 flushed groups * 1,024 words): FOR wi=0..1023: LD x,BMP[wi] [4]+EQ+BNZ [2]+ST BMP[wi],0 [4]+ctrl [3] = 13 <= 32 -> 128 * 1,024 * 32 = 4,194,304 ops
    S4b (Prefix emit, <= 300 * 256 = 76,800 prefixes): WHILE x != 0: LTU nb,300; BNZ (else BNZ 1,END_OF_STAGE) [3]+lo=x&-x; x^=lo [3]+INLINE B.1 CTZ256(lo) [41]+v=(wi<<8)|b [2]+INLINE B.1 K4_ACC(W_BLK,j,v) [13]+ADD j,1; EQ j,256; BNZ [3]+ctrl [2]
        -> 67 <= 128 ops/prefix -> 300 * 256 * 128 = 9,830,400 ops
    S4c (Block transpose & pack, <= 300 blocks): IF j==256 (or group end with j>0): LTU nb,300; BNZ (else BNZ 1,END_OF_STAGE) [3]+INLINE B.1 K4_TR+pack+K4_NEW [2,970]+ADD nb,1 [1] = 2,974 <= 4,352 -> 300 * 4,352 = 1,305,600 ops
    S4d (Group header & class-list emit): <= 128 * (LTU ng,128; BNZ (else BNZ 1,END_OF_STAGE) [3] + ST K4_Q_HDR/update [<=61]) (8,192) + <= 1,792 * ST K4_Q_CS [<=16] (28,672) = 36,864 ops
    S4e (S4_PAIR lo31 group pairing, ng <= 128, nb <= 300 -> <= 64 pairs, 2*sum(bl0) <= nb <= 300 -> <= 150 paired blocks, exact total 1,007,040 ops):
      P1: FOR i = 0 .. ng-1 (<= 128): LD h,K4_Q_HDR[i] [4]; pk=(((h&M32)&0x7FFFFFFF)<<1)|((h&M32)>>31) [5]; ST PKEY[i],pk [4]; ST PIDX[i],i [4]; ctrl [3] -> 20 <= 32 -> 128 * 32 = 4,096 ops
      P2: FOR g in (57,23,10,4,1): FOR i = g .. ng-1 (exact WC outer sum 71+105+118+124+127 = 545): LD tk,PKEY[i] [4]+LD ti,PIDX[i] [4]+MOV j,i [1]+exit [3]+ST PKEY[j],tk [4]+ST PIDX[j],ti [4]+ctrl [3] -> 23 <= 64 -> 545 * 64 = 34,880 ops
            WHILE j >= g and PKEY[j-g] > tk (exact WC inner shifts sum floor(i/g) = 85+295+756+1984+8128 = 11,248): LTU+BNZ [2]+SUB [1]+LD PKEY [4]+LTU+BNZ [2]+ST PKEY [4]+LD PIDX [4]+ST PIDX [4]+MOV [1]+BNZ [1] = 23 <= 64 -> 11,248 * 64 = 719,872 ops
      P3a: LDI b_out, 0; FOR p = 0,2,..ng-2 (<= 64 pairs): 2*LD PIDX [8]+2*LD K4_Q_HDR [8]+unpack & assert (lo31 eq, hi0==0, hi1==1, bl0==bl1; else BNZ 1,END_OF_STAGE) [24]+4*ST K4_Q_PHDR [16]+ctrl [3] = 59 <= 128 -> 64 * 128 = 8,192 ops
      P3b:   FOR w_i = 0 .. 20*bl0-1 (2*sum(bl0) <= nb <= 300 -> <= 150*20 = 3,000 words): ADD+LD w0,K4_Q_BLK [5]+ADD+LD w1,K4_Q_BLK [5]+NE+BNZ END_OF_STAGE [2]+ADD+ST K4_Q_PBLK,w0 [5]+ctrl [3] = 20 <= 64 -> 3,000 * 64 = 192,000 ops
      P3c: FOR w_i = 0 .. 20*b_out-1 (<= 3,000 words): LD w,K4_Q_PBLK[w_i] [4]+ST K4_Q_BLK[w_i],w [4]+ctrl [3] = 11 <= 16 -> 3,000 * 16 = 48,000 ops
```
- **Exact provable worst-case sum (`one_time_setup_K` = `556,958,318,908` old-word-RAM primitives, `worst_case`, `K = 6,375`):** `S0 (296,540 + 20,000 = 316,540) + S1 (10,240 + 1,107,296,256 + 33,554,432 + 229,376 + 43,008 + 1,677,696 + 291,625,088 = 1,434,436,096) + S2 (7 * 8,299,648 = 58,097,536) + S3 (37,248 + 14,281,605,120 + 541,165,879,296 + 1,572,864 = 555,449,094,528) + S4 (4,194,304 + 9,830,400 + 1,305,600 + 36,864 + 1,007,040 = 16,374,208) = 556,958,318,908` primitives (observed harness counter `K4_SETUP = 258,165,804 << 556,958,318,908`).

## 4. Narrow-Width `v7` Program-Enforced Boolean-Gate Accounting (54-Cat `Mach`, Zero `window_neutral_K`, Analytically Bounded `GR_SLACK`)

The attack entry point (`experiments/r39joint_k4.py --attack`) reads the compile-time integer constant `BW_CONST = 6,992,938,269,855,800,490,709` (zero `math.log`, zero `math.ceil`, zero floating-point calls on the `--attack` or setup path), executes on the Harvard `gate-ram-256-v1` machine (`MEM[0..29,653]` initialized by inlined `BUILD_K4_Q` `S0..S4`, zero per-window allocation, zero Python `dict`/`set`/`sorted()`, `check=False, measure=False`), and runs at most `BW = 6,992,938,269,855,800,490,709` independent `2^26` windows, halting immediately upon finding a verified two-block 39-step collision `(M0 || W1m, M0 || W2m)` written in big-endian FIPS 180-4 word order into static `s.out_buf[0..7]`.

Inside each window `Attack.run_window()` (`win = 1 << 26, k4 = True, gcap = GCAP_WIN, t_cv = 4096`, **ZERO `m.ck()` calls**):
1. **54 exact typed Boolean-gate counters (`Mach.c[0..53]`):** Every executed primitive increments its exact counter in `m.c[0..53]`, verified 1-to-1 against `gate_ledger_engine.resolve_cap` under `hashsmash-operation-gate-caps-v7.json` (`53` non-compression categories `m.c[0..37]` + `m.c[39..53]`, plus `m.c[38]` = literal 39-step target compressions `N = 67,133`), alongside 8 zero-gate counters `m.z[0..7]` (`not`, `fixed-shift`, `fixed-rotate`, `one-word-load256`, `one-word-store256`, `move/load-immediate`, `independent-uniform-random256`, and `1-to-256 fanout bc1`). There is NO `window_neutral_K`, NO separate uncounted metadata table reads (every group header, block descriptor, `nm` mask, and `cs` class read calls `m.lm(...)` inside `m.c[25, 29, 30]`), and NO uncounted guard-stride checks (every guard-stride check calls explicit `m.a16`/`m.ad8`/`m.eq8`/`m.eq16`/`m.br` inside `m.c`).
2. **16-bank CV-bit-branched walk circuit (`static_step_B`, `NBANK = 16`, `4,096` lanes/step) & charged `T_CV = 4,096` CV screening:** `wset` draws two uniform 256-bit random words (`m.rndw(2)` -> `0` gates), unpacks `M0[0..15]` in exact FIPS 180-4 big-endian order, stores `r0` to `s.out_buf[0]`, and loops `t = 0 .. 4,095` (all `4,096` literal `compress(IV, s.m0)` calls charged in `m.c[38]`, all `pop32`/`ad16`/`sl16`/`sw`/`_mc`/`_mps`/`ad32`/`l16` charged in `m.c`, guarded by inlined `cap('g0')` every `32` iterations), writing the winning `bm` into `s.out_buf[1]` (`m.r(m.a(r1, ONES^M32), bm)`). Every walk step jumps into `static_step_B`, whose unrolled `j = 0..31` bit stages branch on the 5 32-bit CV-derived scalar masks `(eb, kt, Rs, Ps, Gs)` plus `s2x` and `c0i` (`160 + popcount(Rs) <= 191` charged `m.br` per `4,096` lanes), inline `u`, `e0`, `t1/t2`, `j in {0, 1, 29, 30, 31}`, and `n0`, and dispatch `j = 2..28` to two parity-split fused 16-bank stage blocks `STAGE_16B_EVEN` (`14` sites) and `STAGE_16B_ODD` (`13` sites) via explicit charged `LDI + ST + BNZ + LD + 4-level binary-tree BNZ` control (total `static_step_B` size `9,806 <= 10,000` ins = `60,000` B, verified bit-exact and exact-count on `seed = 1`: `o = 14,145`, `gates = 3,433,276`, `c[0..2] = [7424, 3328, 1600]`, `z[0] = 1456`, `br = 177` in `r39-transplant-claw` trial 0, `static_step_ok = 1`).
3. **Bit-exact custom-width barrel shifters/selects & pure-`Mach` `hit`, `_s2`, `k4d`, `k4q`, and recovery:** All variable-position lane extractions/rotations/packings (`oh`, `sh21`, `ex26`, `ex32`, `g64`, `g32`, `g16`, `g1`, `p64`, `p32`, `p16`) use exact narrow-width select trees over `integer_caps_by_width` (`sel1..sel256` + `b1`), AST-verified `65` fixed-shift/rotate call sites (`0` variable-shift bugs). `k4q` evaluates all `34` `lo31`-paired kappa-groups (`140` blocks) in `K = 4` SIMD batches (`_k4_bk` + `K = 1` tail) with early-exit checks at bits `23, 25, 27`, verifying hits via `_mkw`, `_me18`, `_miF`, `_mk2`, `m.ch(2)`, and packing both colliding 128-byte big-endian messages `(M0 || W1m, M0 || W2m)` into `s.out_buf[0..7]` before setting `s.success = 1` and halting.
4. **Unconditional program-enforced 54-category limits (`GCAP_WIN`) with analytically proved worst-case `GR_SLACK`:** `glim[i] = GCAP_WIN[i] - GR_SLACK[i]` is precomputed before the loop; every `m.c[i] <= GCAP_WIN[i] < 2^28 < 2^32`, so `cap()` executes `54` exact 32-bit unsigned comparisons (`m.c[20] += 54`), `53` 1-bit ORs (`m.c[35] += 53`), and `1` conditional branch (`m.c[37] += 1`) (`8,335` gates/call) and raises `CapStop` whenever any `m.c[i] > glim[i]`. Every single loop and inter-guard segment is guarded and analytically bounded strictly below `GR_SLACK` (total `GR_SLACK` = `72,021,320` gates = `0.0435%` of `GCAP_WIN`) across ALL possible adversarial execution paths:
   - `wset` `t_cv` loop (`g0` every `32` iters): `<= 32 <= 40` compressions (`c[38]`), `<= 384` `xor32`, `<= 352` `and32`, `<= 288` `add32/sub32`, `<= 160` `pop32`.
   - `wset` `tab` zeroing (`g0` every `4,096` words): exact `4,096` `and16/eq16/sel16`, `8,192` `add16/ord16/br` (`<= 10,500 / 21,000 / 11,000`).
   - `wset` tail init (`qw+rec+wh+kb+R0+LA`, `1,913` stores between `g0` and `g8`): `<= 3,826` `add16/ord16/br`.
   - `_i1` (`g8` every step + `g1` every `32` `_hg` calls): because every `_hg` packs at most `1 + floor(229/26) = 9` lanes (`l - p0 >= 26`, `l <= f0 + 229`), between any two guards at most `1` `static_step_B` (`<= 8,336` xor, `4,368` and, `2,464` or, `191` br) + `32` `_hg` (`<= 288` `hit()` calls) + `<= 576` `while(ht)` iters + `1` `_bsr` entry can execute (`<= 10,709 <= 15,000` `b1`, `<= 4,032 <= 5,700` `sel32`, `<= 1,728 <= 2,500` `sel48/ne10/ord10`, `<= 2,016 <= 2,900` `sel10`, `<= 1,440 <= 2,100` `sel64`).
   - `_cs` (`g2` at entry + `g2l` inside `_cl` every `32` calls): bounds BOTH `rg == 1` and `rg == 0` to `<= 32` `_cl` calls (`<= 1,500` ops/cat).
   - `_s2` (`g3` every step + `g4` every `16` wheel drains + `g5` every `16` queue launches + `g6` on every colliding `fl` iter): bounds every wheel/queue/step/claw segment to `<= 16` drains or launches or `1` `static_step_B` + `1` `claw()` (`<= 12,000` xor, `<= 1,200` `xor32/and32`, `<= 1,000` `add32/sub32`).
   - `k4d` (`g12` at entry + every `64` probes): `<= 64` probes (`<= 129 <= 1,000` `sel128`, `<= 195 <= 1,000` `sel8`).
   - `k4q` (`g11` at entry; `g13`/`g14`/`g15` on every lane/`ci`/`bi2` hit): even with `0` early exits across all `34` paired groups (`140` blocks), `<= 17,920 <= 45,000` `xor256`, `<= 9,167 <= 25,000` `and256/or256`, `<= 493 <= 1,500` `ne256`, `<= 2,868 <= 21,000` `add16/ord16/sel16`; every `_k4_hit` `bi2` iteration is `<= 2 <= 40` compressions.
   Thus every halt path of `run_window()` unconditionally satisfies `m.c[i] <= GCAP_WIN[i]` for all `i in 0..53` (and all `512/512` predeclared panel windows plus `r39k4-window-small` live `check=True` additionally verify `max_gap[i] <= GR_SLACK[i]` on every single guard call).

### 4.1 Per-Window Program-Enforced Limits (`GCAP_WIN`) and Total Multi-Window Bounds

With `BW = 6,992,938,269,855,800,490,709` windows (`count_basis: program_enforced_limit`), every executed window obeys `m.c[i] <= GCAP_WIN[i]` on all halt paths across all `54` categories (`53` non-compression categories below + `m.c[38]` in `target_compressions`):

- Category `window_xor256` (`old_word_ram_primitive_caps` / `xor256` = `256` gates, `m.c[0]`): per-window limit `228,000,000` (`GR_SLACK[0] = 45,000`); total count `BW * 228,000,000` (`program_enforced_limit`) — 256-bit XOR (static_step_B, walk, stage2, k4q, recovery).
- Category `window_and256` (`old_word_ram_primitive_caps` / `and256` = `256` gates, `m.c[1]`): per-window limit `134,360,000` (`GR_SLACK[1] = 25,000`); total count `BW * 134,360,000` (`program_enforced_limit`) — 256-bit AND (static_step_B, walk, stage2, k4q, masks).
- Category `window_or256` (`old_word_ram_primitive_caps` / `or256` = `256` gates, `m.c[2]`): per-window limit `68,000,000` (`GR_SLACK[2] = 25,000`); total count `BW * 68,000,000` (`program_enforced_limit`) — 256-bit OR (static_step_B, walk, stage2, k4q, output pack).
- Category `window_sub256` (`old_word_ram_primitive_caps` / `subtract-mod-2^256` = `1,274` gates, `m.c[3]`): per-window limit `1,430,000` (`GR_SLACK[3] = 900`); total count `BW * 1,430,000` (`program_enforced_limit`) — 256-bit modular subtract (_fl low-bit isolate a & (0 - a)).
- Category `window_eq256` (`old_word_ram_primitive_caps` / `equal256` = `511` gates, `m.c[4]`): per-window limit `560,000` (`GR_SLACK[4] = 600`); total count `BW * 560,000` (`program_enforced_limit`) — 256-bit equality (jz zero checks on lane masks).
- Category `window_ne256` (`old_word_ram_primitive_caps` / `not-equal256` = `511` gates, `m.c[5]`): per-window limit `2,910,000` (`GR_SLACK[5] = 1,500`); total count `BW * 2,910,000` (`program_enforced_limit`) — 256-bit inequality (jnz/jne non-zero lane & hit checks).
- Category `window_ctz256` (`integer_caps_by_width` / `ctz` width `256` = `1,526` gates, `m.c[6]`): per-window limit `1,430,000` (`GR_SLACK[6] = 900`); total count `BW * 1,430,000` (`program_enforced_limit`) — 256-bit count trailing zeros (_fl lane index extraction).
- Category `window_sel256` (`integer_caps_by_width` / `select` width `256` = `768` gates, `m.c[7]`): per-window limit `2,290,000` (`GR_SLACK[7] = 1,000`); total count `BW * 2,290,000` (`program_enforced_limit`) — 256-bit select (final barrel stage in oh / sh21).
- Category `window_sel128` (`integer_caps_by_width` / `select` width `128` = `384` gates, `m.c[8]`): per-window limit `2,300,000` (`GR_SLACK[8] = 1,000`); total count `BW * 2,300,000` (`program_enforced_limit`) — 128-bit select (barrel stage in oh / g64 / g32 / g16 / g1).
- Category `window_or64` (`integer_caps_by_width` / `or` width `64` = `64` gates, `m.c[9]`): per-window limit `220,000` (`GR_SLACK[9] = 500`); total count `BW * 220,000` (`program_enforced_limit`) — 64-bit bitwise OR (_lk pointer pack, k4d 64-bit key pack).
- Category `window_eq64` (`integer_caps_by_width` / `equal` width `64` = `127` gates, `m.c[10]`): per-window limit `235,000` (`GR_SLACK[10] = 500`); total count `BW * 235,000` (`program_enforced_limit`) — 64-bit equality (_s2 queue empty check, k4d key match).
- Category `window_ord64` (`integer_caps_by_width` / `unsigned_compare` width `64` = `253` gates, `m.c[11]`): per-window limit `225,000` (`GR_SLACK[11] = 500`); total count `BW * 225,000` (`program_enforced_limit`) — 64-bit unsigned compare (_s2 D0 delay threshold check).
- Category `window_sel64` (`integer_caps_by_width` / `select` width `64` = `192` gates, `m.c[12]`): per-window limit `4,140,000` (`GR_SLACK[12] = 2,100`); total count `BW * 4,140,000` (`program_enforced_limit`) — 64-bit select (oh / ex32 / g64 / p64 / g32 / g16 / g1).
- Category `window_xor32` (`integer_caps_by_width` / `xor` width `32` = `32` gates, `m.c[13]`): per-window limit `830,000` (`GR_SLACK[13] = 1,200`); total count `BW * 830,000` (`program_enforced_limit`) — 32-bit XOR (SHA-256 sigma/CH/MAJ, CV screen, k4d hash).
- Category `window_and32` (`integer_caps_by_width` / `and` width `32` = `32` gates, `m.c[14]`): per-window limit `480,000` (`GR_SLACK[14] = 1,200`); total count `BW * 480,000` (`program_enforced_limit`) — 32-bit AND (SHA-256 CH/MAJ, CV screen, parity/stride masks).
- Category `window_or32` (`integer_caps_by_width` / `or` width `32` = `32` gates, `m.c[15]`): per-window limit `85,000` (`GR_SLACK[15] = 500`); total count `BW * 85,000` (`program_enforced_limit`) — 32-bit OR (SHA-256 MAJ, 32-bit x lane reconstruction).
- Category `window_add32` (`integer_caps_by_width` / `add` width `32` = `154` gates, `m.c[16]`): per-window limit `4,000,000` (`GR_SLACK[16] = 1,300`); total count `BW * 4,000,000` (`program_enforced_limit`) — 32-bit modular add (SHA-256 _mkw/_me18/_miF, walk counters, bk=5*r>>14).
- Category `window_sub32` (`integer_caps_by_width` / `subtract` width `32` = `154` gates, `m.c[17]`): per-window limit `1,790,000` (`GR_SLACK[17] = 1,000`); total count `BW * 1,790,000` (`program_enforced_limit`) — 32-bit modular subtract (_mc, claw, _mkw, _miF, k4x, k4q).
- Category `window_eq32` (`integer_caps_by_width` / `equal` width `32` = `63` gates, `m.c[18]`): per-window limit `130,000` (`GR_SLACK[18] = 500`); total count `BW * 130,000` (`program_enforced_limit`) — 32-bit equality (F9/F8 filter checks, _i1/_cs stride checks).
- Category `window_ne32` (`integer_caps_by_width` / `not_equal` width `32` = `63` gates, `m.c[19]`): per-window limit `325,000` (`GR_SLACK[19] = 500`); total count `BW * 325,000` (`program_enforced_limit`) — 32-bit inequality (W9/W17 checks, collision W1 != W2 check).
- Category `window_ord32` (`integer_caps_by_width` / `unsigned_compare` width `32` = `125` gates, `m.c[20]`): per-window limit `13,960,000` (`GR_SLACK[20] = 600`); total count `BW * 13,960,000` (`program_enforced_limit`) — 32-bit unsigned compare (cap() 54-cat limit checks, walk/cut bounds).
- Category `window_sel32` (`integer_caps_by_width` / `select` width `32` = `96` gates, `m.c[21]`): per-window limit `12,180,000` (`GR_SLACK[21] = 5,700`); total count `BW * 12,180,000` (`program_enforced_limit`) — 32-bit select (hit table match mux, p32/g32/g16/g1/ex32/oh).
- Category `window_pop32` (`integer_caps_by_width` / `popcount` width `32` = `192` gates, `m.c[22]`): per-window limit `16,000` (`GR_SLACK[22] = 500`); total count `BW * 16,000` (`program_enforced_limit`) — 32-bit popcount (T_CV=4096 CV screening circuit-cost heuristic).
- Category `window_xor16` (`integer_caps_by_width` / `xor` width `16` = `16` gates, `m.c[23]`): per-window limit `220,000` (`GR_SLACK[23] = 500`); total count `BW * 220,000` (`program_enforced_limit`) — 16-bit XOR (_s2 partner lane flip q^128).
- Category `window_and16` (`integer_caps_by_width` / `and` width `16` = `16` gates, `m.c[24]`): per-window limit `990,000` (`GR_SLACK[24] = 10,500`); total count `BW * 990,000` (`program_enforced_limit`) — 16-bit AND (wheel/table/stride masks, k4d 2048-slot mask).
- Category `window_add16` (`integer_caps_by_width` / `add` width `16` = `74` gates, `m.c[25]`): per-window limit `21,300,000` (`GR_SLACK[25] = 21,000`); total count `BW * 21,300,000` (`program_enforced_limit`) — 16-bit modular add (branchless m.ld/m.st/m.lm EA calc, loop counters).
- Category `window_sub16` (`integer_caps_by_width` / `subtract` width `16` = `74` gates, `m.c[26]`): per-window limit `1,770,000` (`GR_SLACK[26] = 1,700`); total count `BW * 1,770,000` (`program_enforced_limit`) — 16-bit modular subtract (lane gap, free-stack pop, CV screen abs).
- Category `window_eq16` (`integer_caps_by_width` / `equal` width `16` = `31` gates, `m.c[27]`): per-window limit `8,230,000` (`GR_SLACK[27] = 10,500`); total count `BW * 8,230,000` (`program_enforced_limit`) — 16-bit equality (hit tag chk match, bank/stride/empty checks).
- Category `window_ne16` (`integer_caps_by_width` / `not_equal` width `16` = `31` gates, `m.c[28]`): per-window limit `550,000` (`GR_SLACK[28] = 500`); total count `BW * 550,000` (`program_enforced_limit`) — 16-bit inequality (stage-2 active/queue/head/success checks).
- Category `window_ord16` (`integer_caps_by_width` / `unsigned_compare` width `16` = `61` gates, `m.c[29]`): per-window limit `20,820,000` (`GR_SLACK[29] = 21,000`); total count `BW * 20,820,000` (`program_enforced_limit`) — 16-bit unsigned compare (branchless m.ld/m.st/m.lm bounds check, loops).
- Category `window_sel16` (`integer_caps_by_width` / `select` width `16` = `48` gates, `m.c[30]`): per-window limit `25,290,000` (`GR_SLACK[30] = 11,000`); total count `BW * 25,290,000` (`program_enforced_limit`) — 16-bit select (branchless m.ld/m.st/m.lm clamp to MEM[29652..29653], p16/g16/oh).
- Category `window_add8` (`integer_caps_by_width` / `add` width `8` = `34` gates, `m.c[31]`): per-window limit `3,630,000` (`GR_SLACK[31] = 2,500`); total count `BW * 3,630,000` (`program_enforced_limit`) — 8-bit modular add (bank/plane/group loop counters, hgc/clc guard strides).
- Category `window_eq8` (`integer_caps_by_width` / `equal` width `8` = `15` gates, `m.c[32]`): per-window limit `1,510,000` (`GR_SLACK[32] = 1,000`); total count `BW * 1,510,000` (`program_enforced_limit`) — 8-bit equality (guard stride hgc==32 / clc==32, bank/group checks).
- Category `window_ord8` (`integer_caps_by_width` / `unsigned_compare` width `8` = `29` gates, `m.c[33]`): per-window limit `2,360,000` (`GR_SLACK[33] = 2,000`); total count `BW * 2,360,000` (`program_enforced_limit`) — 8-bit unsigned compare (bank/plane/group loop termination).
- Category `window_sel8` (`integer_caps_by_width` / `select` width `8` = `24` gates, `m.c[34]`): per-window limit `1,330,000` (`GR_SLACK[34] = 1,000`); total count `BW * 1,330,000` (`program_enforced_limit`) — 8-bit select (3-stage low barrel mux in oh / g1).
- Category `window_b1` (`integer_caps_by_width` / `or` width `1` = `1` gates, `m.c[35]`): per-window limit `69,480,000` (`GR_SLACK[35] = 15,000`); total count `BW * 69,480,000` (`program_enforced_limit`) — 1-bit Boolean AND/OR (each 1 gate in integer_caps_by_width[1], plus 0-gate 1-bit NOT; priced at or[1]=1: cap() 53-way OR, hit slot masks, loop predicates, collision flags).
- Category `window_sel1` (`integer_caps_by_width` / `select` width `1` = `3` gates, `m.c[36]`): per-window limit `4,900` (`GR_SLACK[36] = 500`); total count `BW * 4,900` (`program_enforced_limit`) — 1-bit select (final bit extraction stage in g1).
- Category `window_br` (`old_word_ram_primitive_caps` / `conditional-branch256` = `1,532` gates, `m.c[37]`): per-window limit `19,800,000` (`GR_SLACK[37] = 21,000`); total count `BW * 19,800,000` (`program_enforced_limit`) — Conditional branch (static_step_B CV-bit branches, _k4_bk bit branches, cap(), loop & filter branches).
- Target compressions inside windows (`target_compressions`, `m.c[38]`, `N = 67,133` gates): per-window limit `4,240`; total window count `BW * 4,240` (`program_enforced_limit`).
- Category `window_ne10` (`integer_caps_by_width` / `not_equal` width `10` = `19` gates, `m.c[39]`): per-window limit `7,580,000` (`GR_SLACK[39] = 2,500`); total count `BW * 7,580,000` (`program_enforced_limit`) — 10-bit inequality (hit bucket non-empty slot length check).
- Category `window_ord10` (`integer_caps_by_width` / `unsigned_compare` width `10` = `37` gates, `m.c[40]`): per-window limit `6,500,000` (`GR_SLACK[40] = 2,500`); total count `BW * 6,500,000` (`program_enforced_limit`) — 10-bit unsigned compare (hit bucket min-length eviction tournament).
- Category `window_sel10` (`integer_caps_by_width` / `select` width `10` = `30` gates, `m.c[41]`): per-window limit `6,750,000` (`GR_SLACK[41] = 2,900`); total count `BW * 6,750,000` (`program_enforced_limit`) — 10-bit select (hit bucket match/min-length tournament).
- Category `window_sub10` (`integer_caps_by_width` / `subtract` width `10` = `44` gates, `m.c[42]`): per-window limit `220,000` (`GR_SLACK[42] = 500`); total count `BW * 220,000` (`program_enforced_limit`) — 10-bit subtract (stage-2 delay d = hl - ll).
- Category `window_sel23` (`integer_caps_by_width` / `select` width `23` = `69` gates, `m.c[43]`): per-window limit `2,560,000` (`GR_SLACK[43] = 1,300`); total count `BW * 2,560,000` (`program_enforced_limit`) — 23-bit select (sh21 stage-1 & hit hi/li 21-bit ID select).
- Category `window_sel24` (`integer_caps_by_width` / `select` width `24` = `72` gates, `m.c[44]`): per-window limit `2,130,000` (`GR_SLACK[44] = 500`); total count `BW * 2,130,000` (`program_enforced_limit`) — 24-bit select (sh21 stage-2 barrel mux).
- Category `window_sel28` (`integer_caps_by_width` / `select` width `28` = `84` gates, `m.c[45]`): per-window limit `4,650,000` (`GR_SLACK[45] = 1,300`); total count `BW * 4,650,000` (`program_enforced_limit`) — 28-bit select (sh21 stage-4 & ex26 low stages barrel mux).
- Category `window_sel29` (`integer_caps_by_width` / `select` width `29` = `87` gates, `m.c[46]`): per-window limit `1,270,000` (`GR_SLACK[46] = 500`); total count `BW * 1,270,000` (`program_enforced_limit`) — 29-bit select (ex26 stage-4 barrel mux).
- Category `window_sel39` (`integer_caps_by_width` / `select` width `39` = `117` gates, `m.c[47]`): per-window limit `4,050,000` (`GR_SLACK[47] = 900`); total count `BW * 4,050,000` (`program_enforced_limit`) — 39-bit select (sh21 stage-8, ex26 stage-8, ex32 low stages).
- Category `window_sel41` (`integer_caps_by_width` / `select` width `41` = `123` gates, `m.c[48]`): per-window limit `1,600,000` (`GR_SLACK[48] = 500`); total count `BW * 1,600,000` (`program_enforced_limit`) — 41-bit select (ex26 stage-16 & ex32 stage-8 barrel mux).
- Category `window_sel48` (`integer_caps_by_width` / `select` width `48` = `144` gates, `m.c[49]`): per-window limit `7,050,000` (`GR_SLACK[49] = 2,500`); total count `BW * 7,050,000` (`program_enforced_limit`) — 48-bit select (hit 42-bit slot update mux & ex32 stage-16).
- Category `window_sel52` (`integer_caps_by_width` / `select` width `52` = `156` gates, `m.c[50]`): per-window limit `2,130,000` (`GR_SLACK[50] = 500`); total count `BW * 2,130,000` (`program_enforced_limit`) — 52-bit select (sh21 stage-16 barrel mux).
- Category `window_sel57` (`integer_caps_by_width` / `select` width `57` = `171` gates, `m.c[51]`): per-window limit `1,270,000` (`GR_SLACK[51] = 500`); total count `BW * 1,270,000` (`program_enforced_limit`) — 57-bit select (ex26 stage-32 barrel mux).
- Category `window_sel103` (`integer_caps_by_width` / `select` width `103` = `309` gates, `m.c[52]`): per-window limit `3,320,000` (`GR_SLACK[52] = 900`); total count `BW * 3,320,000` (`program_enforced_limit`) — 103-bit select (sh21 stage-32, ex26 stage-64, ex32 stage-64).
- Category `window_sel202` (`integer_caps_by_width` / `select` width `202` = `606` gates, `m.c[53]`): per-window limit `3,320,000` (`GR_SLACK[53] = 900`); total count `BW * 3,320,000` (`program_enforced_limit`) — 202-bit select (sh21 stage-64, ex26/ex32 stage-128).
- Category `window_subroutine_dispatch_br256` (`old_word_ram_primitive_caps` / `conditional-branch256` = `1,532` gates, `program_enforced_limit`): complete explicit branch-based entry/return control (`LDI` + fixed `ST` to `MEM[3,372..3,375]` + `BNZ 1, ENTRY` + fixed `LD` + balanced binary return-tree `BNZ` on fixed bit shifts + leaf `BNZ`, **zero `CALL`/`RET` opcodes and zero uncharged dispatch**) for ALL `4` shared Phase-W blocks (every other function — including `BUILD_K4_Q`, `run_window`, `wset`, `_i1`, `_cs`, `3x(_hg+hit+_dlt)`, `2x_cl`, `_bsr/_qi/_qf/_lk/_fp/_fu/_ins/_ext`, `claw/k4d/k4q/k4x`, `_k4_bk4/_k4_bk1/_mk2`, `15x cap()`, and Stage A — is 100% inlined): (i) `static_step_B` (`2` sites -> `3` `br`/call; every call has zero `cap()` inside and unconditionally executes `>= 6,864` `xor256` `m.c[0]` [`480` `u` + `480` `e0` + `496` `t1` + `976` `t2` + `>=512` `S1_` + `>=496` `Sv` + `3,424` `Ro`], so `<= floor(228,000,000 / 6,864) = 33,216` calls -> `99,648` `br`); (ii) `STAGE_16B_EVEN` (`14` sites `j=2,4..28`) & `STAGE_16B_ODD` (`13` sites `j=3,5..27`, `j=0,1,29,30,31` inlined; `d=4` -> `6` `br`/call; exact `27` calls/`static_step_B` -> `<= 896,832` calls -> `5,380,992` `br`); (iii) `_s2` (`2` sites -> `3` `br`/call; every call executes `_bsr` = `512` `ord8` `m.c[33]` unconditionally before `cap('g3')`, so `<= floor(2,360,000 / 512) = 4,609` calls -> `13,827` `br`); (iv) `_k4_hit` (`10` sites in `_k4_bk4/_k4_bk1`, inline-guarded by `m.jnz(h)` before entry; `d=4` -> `6` `br`/call; at most `1` entry can halt at `cap('g13')` and every other executes `32` `ne256` `m.c[5]`, so `<= 1 + floor(2,910,000 / 32) = 90,938` calls -> `545,628` `br`). Exact total per window: `99,648 + 5,380,992 + 13,827 + 545,628 = 6,040,095` `conditional-branch256` (total `BW * 6,040,095`).
- Category `window_not256` (`old_word_ram_primitive_caps` / `not256` = `0` gates, `program_enforced_limit`): all 256-bit bitwise complements inside `static_step_B` (incl. `NBANK = 16` static-MEM inversions and `j=14,25` `X_U` complements), `_k4_bk`, `_i1`, `_cs`, `_s2`, `_hg`, and `k4q` (every online `not256` is paired with `c[0..2]` except 16 `e0[b][1]` + 32 `X_U` inversions/step), unconditionally `<= 2 * (GCAP_WIN[0] + GCAP_WIN[1] + GCAP_WIN[2]) + 4,096 = 860,724,096`/window (total `BW * 860,724,096`).
- Category `window_not32` (`integer_caps_by_width` / `not` width `32` = `0` gates, `program_enforced_limit`): all 32-bit bitwise complements inside `wset` CV screening, `_mps`, and `mCH` (every online `m.n32` is paired 1-to-1 with `m.x32` `c[13]` or `m.a32` `c[14]`), unconditionally `<= GCAP_WIN[13] + GCAP_WIN[14] + 16 = 1,310,016`/window (total `BW * 1,310,016`).
- Category `window_static_ld256` (`old_word_ram_primitive_caps` / `one-word-load256` = `0` gates, `program_enforced_limit`): the union of EVERY compile-time fixed-address 256-bit word read across the `2,832`-word `NBANK = 16` static `MEM` banks (`R0, R1, e0, u, sav, sc_b, X_R..X_O`, incl. `R1->R0`/`sav` copies), all `<= 1,025,595` return-slot reads from `MEM[3,372..3,375]`, AND every dynamic clamped `m.ld`/`m.lm` transfer (`m.z[3]`), unconditionally `<= 4 * (GCAP_WIN[0] + GCAP_WIN[1] + GCAP_WIN[2]) + 2 * sum_{j!=0,1,2,38} GCAP_WIN[j] + 2,000,000 = 2,285,881,800`/window (total `BW * 2,285,881,800`).
- Category `window_static_st256` (`old_word_ram_primitive_caps` / `one-word-store256` = `0` gates, `program_enforced_limit`): the union of EVERY compile-time fixed-address 256-bit word write across `NBANK = 16` static `MEM` (`static_step_B` outputs, helper temps, `R1->R0`/`sav` copies), all `<= 1,025,595` return-slot writes to `MEM[3,372..3,375]`, every dynamic clamped `m.st` (`m.z[4]`), and all `64` outer-loop `m.rst()`/`success=0` word stores to `MEM[3,308..3,371]`, unconditionally `<= 2 * (GCAP_WIN[0] + GCAP_WIN[1] + GCAP_WIN[2]) + sum_{j!=0,1,2,38} GCAP_WIN[j] + 2,000,000 = 1,143,940,900`/window (total `BW * 1,143,940,900`).

Sum of per-window `GCAP_WIN` + explicit dispatch gates (all `54` `Mach` categories incl. `m.c[38]` plus `window_subroutine_dispatch_br256` = `9,253,425,540` gates): `174,740,441,160` gates (`2,958,042.44 = 2^21.4962` canonical complete-hash equivalents per window; plus exact outer-loop/`m.rst()` overhead `17,102` gates/window).

### 4.2 Exact Outer Loop, `m.rst()`, One-Time Setup, and Offline Advice Totals

Exact outer-loop + per-window `m.rst()` fixed native `gate-ram-256-v1` program (`experiments/r39joint_k4.py --attack`, zero dynamic allocation, zero `math.log`, zero `CALL`/`RET` opcodes, zero `HALT` opcodes, operating on `MEM[0..29,653]` after inlined `BUILD_K4_Q` before line 00; note `BW_CONST = 6,992,938,269,855,800,490,709 > 2^64`, so the outer window counter `w` uses full 256-bit `add-mod-2^256` and `unsigned-order256`):
```text
00  LDI w, 0                      ; load-immediate256 (0 gates)
01  WIN_LOOP:
02    UNROLLED m.rst() + success=0; 64 branchless clamped RAM stores (s.o[1] + c[54] + z[8] + success[1]: 64 add16, 64 ord16, 64 sel16 + 64 0-gate stores)
03    INLINE run_window body      ; inlined wset, _i1 loop, final _s2 check (zero CALL/RET; every inlined cap() branches to WIN_DONE on ov==1 via its charged BNZ; all 4 shared blocks charged in window_subroutine_dispatch_br256)
04  WIN_DONE:
05    ADD256 w, w, 1              ; 1 add-mod-2^256 (1,274 gates; w > 2^64)
06    EQ16   q, success, 1        ; 1 equal[16] (31 gates)
07    BNZ    q, END_OF_PROGRAM    ; 1 conditional-branch256 (1,532 gates): collision found -> branch past final instruction (M1=out_buf[0..3], M2=out_buf[4..7], success=1)
08    LTU256 g, w, BW_CONST       ; 1 unsigned-order256 (1,021 gates; BW_CONST > 2^64)
09    BNZ    g, WIN_LOOP          ; 1 conditional-branch256 (1,532 gates): repeat while w < BW_CONST; fall through past final instruction on w == BW_CONST (success=0)
10  END_OF_PROGRAM:               ; end of finite fixed native instruction schedule (no HALT opcode; both exits use the charged BNZ primitives at lines 07 & 09, leaving outputs in static out_buf[0..7] and success)
```

- Category `outer_loop_rst_add16` (`integer_caps_by_width` / `add` width `16` = `74` gates, `program_enforced_limit`): `64` effective-address additions per window for `m.rst()` + `success = 0` (line 02), total `BW * 64`.
- Category `outer_loop_rst_ord16` (`integer_caps_by_width` / `unsigned_compare` width `16` = `61` gates, `program_enforced_limit`): `64` bounds comparisons per window for `m.rst()` + `success = 0` (line 02), total `BW * 64`.
- Category `outer_loop_rst_sel16` (`integer_caps_by_width` / `select` width `16` = `48` gates, `program_enforced_limit`): `64` branchless clamp selects per window for `m.rst()` + `success = 0` (line 02), total `BW * 64`.
- Category `outer_loop_add256` (`old_word_ram_primitive_caps` / `add-mod-2^256` = `1,274` gates, `program_enforced_limit`): `1` 256-bit window-counter increment `ADD256 w, w, 1` per window (line 05), total `BW * 1`.
- Category `outer_loop_eq16` (`integer_caps_by_width` / `equal` width `16` = `31` gates, `program_enforced_limit`): `1` collision-flag comparison `EQ16 q, success, 1` per window (line 06), total `BW * 1`.
- Category `outer_loop_ord256` (`old_word_ram_primitive_caps` / `unsigned-order256` = `1,021` gates, `program_enforced_limit`): `1` 256-bit loop-bound comparison `LTU256 g, w, BW_CONST` per window (line 08), total `BW * 1`.
- Category `outer_loop_br256` (`old_word_ram_primitive_caps` / `conditional-branch256` = `1,532` gates, `program_enforced_limit`): `2` conditional branches per window (`BNZ q, END_OF_PROGRAM` and `BNZ g, WIN_LOOP`, lines 07 & 09), total `BW * 2`.
- Category `one_time_setup_K` (`neutral_caps` / `K` = `6,375` gates, `worst_case`): exact provable worst-case bound over exhibited flat-array `BUILD_K4_Q` + Phase-W zeroing + `lo31` pairing (`S0..S4`, Section 3.1 & App. B.1), total `556,958,318,908` primitives.
- Category `offline_advice_stage1_dp_K` (`neutral_caps` / `K` = `6,375` gates, `program_enforced_limit`): Stage 1 exhibited flat-array 4-stage bit-serial DP `STAGE1_ENUM` (`s1_ops < 2^47 - 4,096`, Section 2.2.1 & App. B.3), total `140,737,488,355,328` (`2^47`) primitives.
- Category `offline_advice_stage2_score_K` (`neutral_caps` / `K` = `6,375` gates, `worst_case`): Stage 2 exhibited flat-array driver `STAGE2_SCORE` deriving `K4_GOOD`, `FIB`, `K4_CUBE`, center, and `id=351` across `<= 1,224` tuples (Section 2.2.2 & App. B.4), total `1,224 * 156,101,337,664,032 + 64 = 191,068,037,300,775,232` primitives.
- Category `offline_advice_stage3_inv_K` (`neutral_caps` / `K` = `6,375` gates, `program_enforced_limit`): Stage 3 exhibited flat-array `STAGE3_SFS` driver (`<= 2^25` pre-loop/terminal + `2^42` uniform `RAND` `W[3..7]` candidates x `<= 1,024`, Section 2.2.3 & App. B.2), total `2^42 * 1,024 + 2^25 = 4,503,599,660,924,928` primitives.
- Category `offline_bw_calc_K` (`neutral_caps` / `K` = `6,375` gates, `worst_case`): exhibited 100%-inlined register-only pure 256-bit unsigned integer fixed-point budget computation `COMPUTE_BW_Q64` deriving `BW_CONST = 6,992,938,269,855,800,490,709` with ZERO `math.log`, ZERO `pow`, ZERO `math.ceil`, and ZERO floating-point operations (`98 * 2,560 + 229 * 4,096 + 4,096 = 1,192,960` old-word-RAM primitives, Section 6.2 & App. B.5).
- Total literal 39-step target compressions (`target_compressions`, `N = 67,133` gates): `BW * 4240 + 2^43 + 1,224 * 280 * 4 + 4` (per-window `m.c[38] <= 4240` covering all `T_CV = 4,096` CV-screening compressions + W17 verifications, plus Stage 3 `2^43`, Stage 2 `1,370,880`, and one-time setup `4`).

## 5. Self-Contained Harvard `gate-ram-256-v1` Memory Audit (Full Provisioned Capacity `= 2^20` B, Stage A Offline & Stage B Online)

Both non-overlapping execution stages run on the published Harvard `gate-ram-256-v1` machine (`collision-gates-v2`: fixed native instruction scheduling and native dispatch are `0`-gate machine semantics, with ZERO RAM-resident `PC` and ZERO stored-program fetch/decode from data RAM). Every byte of ALL four memory regions — **fixed native program image (`code`), RO advice & constant tables, architectural registers, AND FULL provisioned mutable static data RAM (including unused slack and guard sinks)** — is summed explicitly and equals **EXACTLY `2^20 = 1,048,576` bytes** in each stage:

### 5.1 Stage B — Online Attack Machine (Full Provisioned Capacity = Exact `1,048,576` B = `2^20` B)

Stage B begins fresh with the `172`-byte advice in its read-only table (it does NOT load Stage A's offline code or `BY_BIT[1280]`). It executes **Phase S** (inlined `BUILD_K4_Q` + `lo31` pairing, zeroing ALL `29,654` words of provisioned data RAM `MEM[0..29,653]`, live occupancy `719,296` B) followed sequentially by **Phase W** (`WIN_LOOP` with inlined `run_window`, overwriting Phase S scratch in `MEM[3,376..29,426]`; Phase G dynamic codegen does not exist). Complete breakdown of ALL four Harvard regions of Stage B (`91,200` B native code + `7,616` B RO advice/constants + `832` B `26`-word register file + `948,928` B FULL provisioned `MEM[0..29,653]` = exact `1,048,576` B):

| Component | Bytes | Phase(s) | Notes |
| --- | ---: | --- | --- |
| Fixed native program image (Harvard RO code, `<= 15,200` ins x `6` B) | `91,200` | S W (Code) | Fixed native `gate-ram-256-v1` schedule (zero `CALL`/`RET`): `static_step_B` w/ `STAGE_16B_EVEN/ODD` (`<= 10,000` ins = `60,000` B) + inlined `WIN_LOOP`/run_window/wset/`_i1`/`3x(_hg+hit+_dlt)`/`_cs`/`2x_cl`/`_s2`/`_k4_bk4`/`_k4_bk1`/`_k4_hit`/`15x cap()` (`<= 4,300` ins = `25,800` B) + inlined Phase S `BUILD_K4_Q` (`<= 900` ins = `5,400` B) |
| Read-only advice & constant tables (`238` x `32` B, RO) | `7,616` | S W (ROM) | `172` B non-uniform advice (`CV_351`, `M_351`, `MP_351`, `K4_CUBE`, `K4_GOOD` in `6` w = `192` B) + `232` w (`7,424` B) compile-time constant tables (`K[39]`, `HM[8]`, `C_LOG16`, `K4_DL[16]`, `GCAPS/GCAP_WIN/GR_SLACK[54]`, misc) |
| Architectural 256-bit register file (`26` x `32` B) | `832` | S W (Regs) | 26 architectural scalar registers for loop indices and `Attack` scalars (no RAM-resident PC) |
| `K4_Q` paired prefix planes `MEM[0..2,519]` (`140` x `18` x `32` B) | `80,640` | S W (RAM) | Exact `lo31` pairing halves `280 -> 140` blocks (`-80,640` B vs Sub #13) |
| `K4_Q` precomputed masks `nm` `MEM[2,520..2,659]` (`140` x `32` B) | `4,480` | S W (RAM) | Active-lane masks for all `140` paired blocks |
| `K4_Q` paired headers + `512` classes `MEM[2,660..3,307]` (`648` x `32` B) | `20,736` | S W (RAM) | `4,352` B headers (`34` x `4` w) + `16,384` B unpacked `a3` classes (`512` w) |
| `Mach` counters `c[54], z[8], o, success` + `4` dispatch slots `MEM[3,308..3,375]` (`68` x `32` B) | `2,176` | S W (RAM) | 64 counter words reset by `m.rst()` in `WIN_LOOP` + `ret_sb/ret_st/ret_s2/ret_kh` at `MEM[3,372..3,375]` |
| 16-bank bit-sliced state `R0, R1, e0, u, sav` (`5` x `16` x `32` x `32` B; `kY` aliases `e0`) | `81,920` | W (RAM) | `4,096` parallel walk lanes inside `MEM[3,376..8,946]`; `kY` reuses `e0` during `k4q` |
| `static_step_B` per-bank CSA carries `sc_b` (`12` x `16` w) + helper temps `X_R..X_O` (`5` x `16` w) | `8,704` | W (RAM) | `6,144` B `sc_b` + `2,560` B 16-bank helper temps (`272` w, inside `MEM[3,376..8,946]`) |
| 9 per-bank lane masks (`n0, occ, bact, QW, QZ, QG, cut0, cut1, cut2`; `9` x `16` x `32` B) | `4,608` | W (RAM) | 16-bank active/occupancy/queue/cut bitmasks (`144` w, inside `MEM[3,376..8,946]`) |
| Bit-sliced lane metadata `LA` (`16` x `32` x `32` B) | `16,384` | W (RAM) | 4,096-lane walk state metadata (`512` w, 8 x 32-bit/word, inside `MEM[3,376..8,946]`) |
| Stage-2 pair queue `qw` (`257` x `32` B) | `8,224` | W (RAM) | `P.QCAP//4 + 1` (4 x 64-bit/word, inside `MEM[3,376..8,946]`) |
| Stage-2 collision-pair records `rec` (`1,024` x `32` B) | `32,768` | W (RAM) | `NBANK * 64` words (4 x 64-bit/word, inside `MEM[3,376..8,946]`) |
| Stage-2 timing wheel `wh` (`64` x `32` B) | `2,048` | W (RAM) | `P.WHEEL//16` (16 x 16-bit/word, inside `MEM[3,376..8,946]`) |
| Stage-2 free-slot stack `fs` (`128` x `32` B) + saved scalars `s2v` (`6` x `32` B) | `4,288` | W (RAM) | `4,096` B `fs` + `192` B `s2v` (`134` w, inside `MEM[3,376..8,946]`) |
| Static `k4d` dedupe table `kt` (`512` x `32` B) + bitmap `kb` (`8` x `32` B) | `16,640` | W (RAM) | 2,048-slot open-addressing table for `<= 1,500` F9 claws (`520` w, inside `MEM[3,376..8,946]`) |
| Message/output/compression buffers `m0[16], out_buf[8], kA[12], kE[16], kW[16], kW2[16]` (`84` x `32` B) | `2,688` | W (RAM) | 128-byte big-endian output pair + 39-step compression scratch (`84` w, inside `MEM[3,376..8,946]`) |
| Distinguished-point walk table `tab` `MEM[8,947..29,426]` (`20,480` x `32` B) | `655,360` | W (RAM) | `122,880` 42-bit slots (`6` slots/word, `TAB_W = 20,480`; dynamic clamped 16-bit addressing) |
| Dedicated clamped-addressing sinks `MEM[29,652..29,653]` (`2` x `32` B) | `64` | S W (RAM) | `MEM[29,652]` never-read write-sink + `MEM[29,653]` permanently zeroed read-sink |
| **Phase W live occupied sum (native code + RO ROM + `26` regs + live RAM + sinks)** | **`1,041,376`** | **W** | `1016.97 KiB`, strictly `<= 1,044,224` B import-time assertion |
| Unused provisioned mutable slack inside `MEM[29,427..29,651]` (`225` x `32` B) | `7,200` | W (RAM slack) | Zeroed by `S0`, explicitly included in full provisioned `MEM[0..29,653]` (`948,928` B) |
| **Stage B FULL provisioned machine capacity (code `91,200` + ROM `7,616` + regs `832` + FULL `MEM[0..29,653]` `948,928`)** | **`1,048,576`** | **S & W** | **Exact `2^20 = 1,048,576` B (`memory_log2_bytes = 20`)** |

### 5.2 Stage A — Standalone Offline Advice-Generation Machine (Full Provisioned Capacity = Exact `1,048,576` B = `2^20` B)

Stage A executes one time offline before Stage B starts, running Phases `O1 -> O2A -> O2B -> O3 -> O4 (COMPUTE_BW_Q64)` sequentially on the Harvard `gate-ram-256-v1` machine (it does NOT load Stage B's `91,200` B online code or `833,632` B Phase-W walk buffers), emits ONLY the `172`-byte non-uniform advice `(CV_351, M_351, MP_351, K4_CUBE, K4_GOOD)` and the `32`-byte integer `BW_CONST`, and terminates:
- **Fixed Native Offline Program Image (`code`):** `STAGE1_ENUM + STAGE2_SCORE + STAGE3_SFS + K4_COUNT` (`<= 4,000` ins = `24,000` B) + inlined `BUILD_K4_Q` (`<= 900` ins = `5,400` B) + inlined `COMPUTE_BW_Q64` (`222` ins = `1,332` B) = `30,732` B + `116` B 32-byte word alignment padding = **`30,848` B**.
- **Read-Only Offline Tables & Constants:** `BY_BIT[1280]` (`40,960` B) + SHA-256 / Table 10 / `BUILD_K4_Q` constant tables (`7,616` B) = **`48,576` B**.
- **Architectural 256-Bit Register File (`26` scalar regs):** **`832` B** (holds all `14 <= 26` scalar variables of Phase O4 `COMPUTE_BW_Q64` with `0` RAM words).
- **FULL Provisioned Offline Mutable Data RAM `MEM_OFF[0..30,259]` (`30,260` words = `968,320` B):** persistent `TUP_OUT[1224]` (`MEM_OFF[0..1,223]`, `39,168` B) + sequential phase overlay `MEM_OFF[1,224..30,257]` (`929,088` B) + guard sinks `MEM_OFF[30,258..30,259]` (`64` B):
  - **Phase O1 (`STAGE1_ENUM`):** code+ROM+regs (`80,256` B) + `TUP_OUT` (`39,168` B) + `E11_BUF[2048]` (`65,536` B) + DP/stacks (`139,104` B) + sinks (`64` B) = **`324,128` B live** (`724,448` B slack inside `MEM_OFF`).
  - **Phase O2A (`STAGE2` `B.4.1 + B.4.2`):** code+ROM+regs (`80,256` B) + `TUP_OUT` (`39,168` B) + `VA_DP[8192]` (`262,144` B) + `RC+NX` (`6,208` B) + sinks (`64` B) = **`387,840` B live** (`660,736` B slack inside `MEM_OFF`).
  - **Phase O2B (`STAGE2` `B.4.3` inlining `BUILD_K4_Q + K4_COUNT`):** code+ROM+regs (`80,256` B) + `TUP_OUT` (`39,168` B) + `K4_Q`/counters (`108,032` B) + Phase S scratch (`511,552` B) + `DP_CUR+DP_NXT` (`8,192` B) + sinks (`64` B) = **`747,264` B live** (`301,312` B slack inside `MEM_OFF`; `BUILD_K4_Q` `S0` zeroes `MEM_OFF[1,224..30,259]` = `29,036 <= 29,654` words).
  - **Phase O3 (`STAGE3_SFS`) & Phase O4 (`COMPUTE_BW_Q64`, `0` RAM words):** code+ROM+regs (`80,256` B) + `TUP_OUT` (`39,168` B) + `DW[64]+DB[64]+ADV_OUT[40]` (`5,376` B) + sinks (`64` B) = **`124,864` B live** (`923,712` B slack inside `MEM_OFF`).
- **Stage A FULL provisioned machine capacity (code `30,848` + ROM `48,576` + regs `832` + FULL `MEM_OFF[0..30,259]` `968,320`):** **`1,048,576` B = exact `2^20` B (`memory_log2_bytes = 20`)**.

Thus, summing **100% of ALL four Harvard regions including FULL provisioned mutable RAM** (all code, non-uniform advice, constants, registers, mutable RAM, unused slack, and guard sinks), `max(Stage A = 1,048,576 B, Stage B = 1,048,576 B) = 1,048,576 B = 2^20 B` (`memory_log2_bytes = 20.0`, zero memory penalty; `r39joint_k4.py` import-time assertion checks live Phase W `<= 1,044,224 B <= 2^20 B`). Random words come from the stateless model randomness oracle (`0` B state).

## 6. Success Probability (`>= 0.39`) and Second-Order Bonferroni Derivation

In our predeclared `n = 512` full `2^26` window panel (`seeds 934000..934511`, disjoint from the 16-window `933000..933015` calibration set, `GCAP_WIN` and `GR_SLACK` frozen prior to execution; complete audit in Appendix A), `512 / 512` (`100.00%`) windows completed uncapped with distinct evaluated F9 claws `k4T` in `[1126, 1322]` (uncapped mean `1213.78`, `f9_raw` min `1287`, mean `1392.11`, max `1524`), while `0` windows hit `GCAP_WIN` early (`512 / 512 = 100.00%` uncapped). Defining `Y_i = k4T_i * (1 - cap_i) in [0, 1500]` (crediting `0` claws to every capped window) across all `512 / 512` windows gives sample mean `1213.78` and sample SD `33.32` (parametric one-sided `99.9%` Student-t LCB = `1209.21`). To eliminate any parametric/normality assumption on bounded yields `Y_i in [0, 1500]`, we price window yield directly at the **exact distribution-free one-sided `99%` Maurer-Pontil (COLT 2009, Thm 4) Empirical-Bernstein LCB**: `1213.78 - 41.08 = 1172.6982`, floored conservatively to **`Y_LB = 1172.69`**.

Because `wset` screens `T_CV = 4,096` candidate CVs on `ct[0..5]` / `(eb, kt)` for walk-circuit sparsity, we verified `F8` entry counts directly on **CV-screened** real F9 claws: across `448` real `T_CV = 4,096` CV-screened F9 claws (`16` claws x `28` disjoint windows `seeds 932000..932027` = `46,421,942,784` exact `F8` checks over all `103,620,408` listed entries, bit-exact cross-checked against `r39joint_k4.k4_words()`, JSON `sha256 = a701a23be5a7f452...`), the measured mean is `7,342,287.04` (exact algebraic `9/128 * 103,620,408 = 7,285,809.94`, ratio `1.007752` — zero negative CV-screening bias!), with 28-window batch SE `35,765.72`. The one-sided `99.5%` Student-t (`df = 27`, `t = 2.770683`) LCB is `7,243,191.57`, floored conservatively to **`K4_EN_F9_LB = 7,243,190.0`**.

Across all `14` official-seed 5-disjoint-carrier tail-and-mate runs (`r39-mate-01..14`, `5` pairwise-disjoint XOR-state carriers `C0..C4` with `disjoint_ok = 1`, `C0: NP = 640, nb = 360`; `C1..C4: NP = 80, nb = 16`, systematic Del Moral Feynman-Kac resampling, `868,352` trials/run = `12,156,928` total trials, **`1,627` independently recompressed 39-step SHA-256 collisions** split `[C0..C4] = [1395, 74, 64, 24, 70]`), the pooled linear mean is `2^-74.356082` (matching our independent 64,394-collision C benchmark `2^-74.3473` to `0.0088` bits), the one-sided `99%` Student-t (`df = 13`, `t = 2.65031`) LCB is `2^-74.4842`, and the one-sided **`99.9%` Student-t (`df = 13`, `t = 3.85198`) LCB** is `2^-74.546302`. We price `H2-entries` conservatively at **`p_tail = 2^-74.5464`**:

| Run | `h0..h4` (`hits`) | F8 mates | Through 19 | `xa20`/`xu20` (`xc_n`) | `l2_0` (`C0`) | `log2(p_sum)` | `stdout_sha` |
| --- | --- | ---: | ---: | --- | ---: | ---: | --- |
| `r39-mate-01` | `105,9,4,3,6` (`127`) | `39` | `0` | `0/0` (`2032`) | `-61.62258` | `-74.284674` | `5798b9ec7cc7` |
| `r39-mate-02` | `96,7,6,0,4` (`113`) | `33` | `0` | `0/0` (`1808`) | `-61.77491` | `-74.525126` | `845953d731ff` |
| `r39-mate-03` | `110,2,10,1,5` (`128`) | `32` | `0` | `0/0` (`2048`) | `-61.57300` | `-74.199451` | `327865f7d288` |
| `r39-mate-04` | `103,4,0,3,7` (`117`) | `35` | `0` | `0/0` (`1872`) | `-61.62025` | `-74.317339` | `885fd35ee6bb` |
| `r39-mate-05` | `106,4,3,2,3` (`118`) | `32` | `0` | `0/0` (`1888`) | `-61.68504` | `-74.335153` | `f71f74f82186` |
| `r39-mate-06` | `90,3,5,1,2` (`101`) | `34` | `0` | `0/0` (`1616`) | `-61.75755` | `-74.687741` | `c96655605f30` |
| `r39-mate-07` | `91,8,10,2,9` (`120`) | `33` | `0` | `0/0` (`1920`) | `-61.59770` | `-74.444004` | `73a28a55ecf5` |
| `r39-mate-08` | `91,7,5,3,1` (`107`) | `16` | `0` | `0/0` (`1712`) | `-61.49778` | `-74.394389` | `d1b9da98554f` |
| `r39-mate-09` | `106,3,2,1,5` (`117`) | `39` | `0` | `0/0` (`1872`) | `-61.64701` | `-74.372162` | `8ae263a57c2a` |
| `r39-mate-10` | `106,4,5,0,7` (`122`) | `37` | `0` | `0/0` (`1952`) | `-61.34015` | `-74.053727` | `5f55beb48dd6` |
| `r39-mate-11` | `106,5,4,0,7` (`122`) | `48` | `0` | `0/0` (`1952`) | `-61.39623` | `-74.098712` | `5cc9a542e7c6` |
| `r39-mate-12` | `92,6,2,4,4` (`108`) | `32` | `0` | `0/0` (`1728`) | `-61.58550` | `-74.403722` | `4b4832d566b2` |
| `r39-mate-13` | `91,6,7,2,5` (`111`) | `38` | `0` | `0/0` (`1776`) | `-61.65788` | `-74.503330` | `5f1de06b1b65` |
| `r39-mate-14` | `102,6,1,2,5` (`116`) | `34` | `0` | `0/0` (`1856`) | `-61.75041` | `-74.498243` | `7ca0650bd2b7` |

- **5-carrier SMC multilevel-splitting diagnostics (supporting `H-SMC-t-validity`):** All `14` runs (`r39-mate-01..14`) use a pre-specified fixed replicate count (`0` adaptive stopping, `0` extinctions across all `14 x 5 = 70` carrier runs). Each carrier uses systematic Del Moral Feynman-Kac resampling (`C0`: `NP = 640`, `l2_0` in `[-61.77491, -61.34015]`, spread `0.4348` bits, carrier CV `9.11%`, zero importance-weight degeneracy), and pairwise XOR-state disjointness `(dA18, dE20, dE22)` across `C0..C4` is hard-asserted on every run (`disjoint_ok = 1`) and re-verified on every collision (`1,627 / 1,627`), so `p_sum = sum_{c=0..4} p_c` is an exact lower bound on the total conditional tail probability. Across the `14` independent replicates: linear CV is `12.00%` (`SE/mean = 3.21%`), `~69.7%` of variance is ordinary within-run binomial hit-count variance and `~30.3%` is SMC carrier variance; sample skewness is `+0.508` and excess kurtosis is `+0.114` (reported as diagnostics only). `13 / 14` replicates exceed `2^-74.5464` (median `2^-74.383233`, min `2^-74.687741`, max `2^-74.053727`).

### 6.1 Second-Order Bonferroni Divisor (`K4_DIV = 1 - 0.0140 = 0.986`)

Following Proposition 3 of `arXiv:2611.38903` and `76d8a279` / `af429d1e`, we lower-bound the union collision probability over all key hits in a window via second-order Bonferroni with divisor `1 - delta`:
1. **Same-key mate row-18--19 overlap (`H7-mate-row19` / `H-W3-uniform`):** Exhaustive `2^32` enumeration over all `W18` and all `62` unique mate offsets `d = b3 - a3` (`38` nonzero) of `id=351` gives `|P| = 65,536`, `|P - P \ {0}| = 9,427,274`, and `max_d |B_d| = 131,072`, hence `eps <= 7 * 131,072 / 2^32 = 2.13623e-4` and `eps / 2 <= 0.0001068`. Empirically, `0 / 482` `F8`-passing mates across `r39-mate-01..14` passed row 19 (`through19 = 0`).
2. **Within-claw equal-`G` co-hit (`H5-group-independence`):** Measured over all `32,415,852` distinct keys across `1,024` independent random `w` (`3.319e10` pairs): `N = 1` in `255,331,210`, `N = 2` in `1,013,223`, `N = 3` in `2,988`, `N = 4` in `10`, and `N >= 5` in `0 / 1,024` (`maxN = 4`), giving `E[min(N, 4)] = 7.75345e-3` -> `pi_bar / 2 = 0.003900` plus 99% upper bound `P(N >= 5) <= -ln(0.01)/1024 = 0.004497` -> `0.004500`.
3. **Cross-claw pair term (`H-cross-claw`, tested across ALL 5 carriers `C0..C4`):** Across `r39-mate-01..14`, `0 / 26,032` virtual other-claw trials (`arm A`, `16`/hit across all `1,627` hits of `C0..C4`) and `0 / 26,032` random-CV controls (`arm U`) passed row 19 (`xa20 = 0`, `xu20 = 0`), giving one-sided 99% per-key upper bound `8 * 4.60517 / 26,032 * (1 + 2.14e-4) = 2^-9.46 <= eps_key = 2^-8`. Conservatively upper-bounding expected other-claw hits in the same window with `K4_MAX = 1,500` (`<= 1,499` other claws) by `E_other <= 1,499 * 7,285,810 / 2^32 = 2.5428`, the cross-claw pair term is at most `0.5 * 2.5428 * (2^-8 * 1.000214 + 1 / 7,285,810) = 0.004968`.
4. **Stop-selection margin:** `+0.000100`.

Summing all four conservative bounds yields `delta <= 0.0001068 + 0.003900 + 0.004500 + 0.004968 + 0.000100 = 0.013575 < 0.0140`, validating `K4_DIV = 1 - 0.0140 = 0.986`.

### 6.2 Exact Window Budget (`BW`) via Pure 256-Bit Integer Fixed-Point (`COMPUTE_BW_Q64`, `offline_bw_calc_K`)

To achieve overall success probability `1 - exp(-lam_eff) >= 0.39` across independent `2^26` windows under the three conservative lower confidence bounds (`Y_LB = 117,269 / 100 = 1172.69`, `K4_EN_F9_LB = 7,243,190.0`, and `p_tail = 2^-(74 + 5464/10000) = 2^-74.5464`, with `K4_DIV = 986 / 1000 = 0.986`), the integer window count `BW` is computed strictly by the exhibited, 100%-inlined register-only pure 256-bit unsigned integer fixed-point program `COMPUTE_BW_Q64` in Appendix B.5 (charged in `offline_bw_calc_K = 1,192,960` primitives at `K = 6,375`, and identically executed by `k4_budget()` in `experiments/r39joint_k4.py` — ZERO `math.log`, ZERO real `pow`, ZERO `math.ceil`, and ZERO floating-point operations; every intermediate is strictly `< 2^178 < 2^256`):
- Rigorous mathematical upper-bound guarantee (analysis of `COMPUTE_BW_Q64` in Q64 scale `S = 2^64`): Step 1 sums `69` ceiling-rounded integer terms of `(39/100)^k / k` (tail `R_1 < (39/100)^70 / (70 * 0.61) < 5.55e-31 << 2^-64`), adds `2^24 + 1`, and ceiling-divides by `986/1000` to upper-bound `lam = (-ln(1 - 0.39) + 2^-40) / 0.986 = 0.5013147280...`; Step 2 sums `64` ceiling-rounded terms of `1 / (k * 2^k)` (tail `R_2 < 1 / (65 * 2^64) < 8.34e-22 < 2^-64`) to upper-bound `ln(2)` and `u = 0.5464 * ln(2) < 0.38`; Step 3 sums `24` ceiling-rounded terms of `u^k / k!` (tail `R_3 < 2.05e-36 << 2^-64`) to upper-bound `2^(0.5464) = exp(u)`; Step 4 executes one 256-bit integer ceiling division `DIV256(num + den - 1, den)` with `num = (ceil(lam64 * exp64 / 2^64) * 100) << 106` (`177` bits) and `den = (117,269 * 7,243,190) << 64` (`104` bits).
- Executed windows required: `BW = 6,992,938,269,855,800,490,709` (exact integer output of `COMPUTE_BW_Q64` / `k4_budget()` / `BW_CONST` in `experiments/r39joint_k4.py`; strictly above the real-arithmetic exact ceiling `6,992,938,269,855,800,437,382`, giving `1 - exp(-lam_eff) = 0.390000000000554794 > 0.39`). The diagnostic panels (`r39-mate-01..14`, `448`-claw F8 study, and `512`-window panel) are statistical evidence analysis verifying the fixed `id=351` attack's success probability and window yield outside the charged attack (`gate-ledger-verify-v3`: evidence analysis outside the charged attack is uncharged), while Stages 1–3, `BUILD_K4_Q`, and `COMPUTE_BW_Q64` cover 100% of offline advice/parameter construction.

## 7. Executable Verification and Heuristic Disclosures

1. **Executable Manifest Suite (`experiments/r39joint_k4.py`, `65,504 / 65,536` bytes, `chmod 0644`, verified `16 / 16` PASS on Linux x86_64 Python 3.12 `< 16 s` and `< 45 MiB` RSS with `stdout_byte_identical = True` and `<= 16` observation keys/trial):**
   - `r39-transplant-claw` (`256` trials): verifies exact `id=351` SFS collision, `68` half-groups (`34` `lo31` pairs, `140` shared blocks), `512` classes, `K4_HD = 0`, `verify_advice_construction()`, bit-exact and exact-count `NBANK = 16` `static_step_B` verification (`seed = 1`: `o = 14,145`, `gates = 3,433,276`, `c[0..2] = [7424, 3328, 1600]`, `z[0] = 1456`, `br = 177`, `static_step_ok = 1`), big-endian 128-byte output round-trip, random-CV transplant identities, and `2^21` `GCAP_WIN` windows (`T_CV = 4,096`).
   - `r39k4-window-small` (`256` trials): trial 0 runs `win = 1 << 21, t_cv = 4096, check = True` verifying live 54-category `GCAP_WIN` enforcement, every single inter-guard `max_gap <= GR_SLACK` assertion, and planted key recovery across all `68` half-groups (`34` `lo31` pairs x `2` halves); trials 1..3 run `win = 1 << 20, t_cv = 128`, with trial 1 asserting tightened mid-window cap halt compliance (`gcap_mid_ok = 1`), pooled `2^-7` key-dispersion `|z| < 3.29`, and real-vs-virtual row-18 parity.
   - `r39-mate-01..14` (`256` trials each): independently verified `1,627` real 39-step collisions across `5` pairwise-disjoint XOR-state carriers `C0..C4` (`disjoint_ok = 1`, empirical mean `2^-74.356082`, priced at `99.9%` Student-t LCB `p_tail = 2^-74.5464`), `through19 = 0 / 482`, `xa20 = 0 / 26,032`, `xu20 = 0 / 26,032`.
2. **Limitations & Disclosures:** As in `76d8a279` and `af429d1e`, the full search is not executed and no organizer-checked experiment returns a full ordinary-collision message pair (organizer rows record `untrusted_participant_observations` without organizer probability inference); all 10 score-critical model premises (`H1-window`, `H1-ops`, `H2-entries`, `H-SMC-t-validity`, `H3-advice-construction`, `H5-group-independence`, `H7-mate-row19`, `H-implicit-distinct-key-dispersion`, `H8-panel-seeds`, and `H-cross-claw`) are explicitly declared in `claim.json`.

## Appendix A. Predeclared `n = 512` Full `2^26` Window Panel: Record and All-Window Audit (Evidence for `H8-panel-seeds`)

- **Predeclaration record (`PREDECLARE_PANEL_512_V7_3B.txt`, written before any seed in `934000..934511` executed):** `PREDECLARATION: v7.3b Hardened n=512 Full 2^26 Window Panel (NBANK=16, TAB_W=20480, T_CV=4096, 54-cat narrow-width Mach, Analytically Bounded GR_SLACK)` | `Timestamp (UTC): 2026-12-04T09:56:34Z` | `Frozen binary: experiments/r39joint_k4.py (65289 bytes)` | `Frozen binary sha256: 2adea250af8c92451ba4bb8f0904e9a78a6925a2cdc1ee3eda226e7b532fe47c` | `Disjoint calibration seeds (already completed): 933000..933015 (n=16, mean_k4=1222.88, sd_k4=36.68, mean_gates=153.783B, sd_gates=0.878B)` | `Disjoint CV-screened F8 study seeds (already completed): 932000..932027 (28x16=448 claws, mean=7,342,287.04, 99.5% t-LCB=7,243,191.57 -> K4_EN_F9_LB=7,243,190.0)` | `Predeclared panel seeds (ZERO seeds executed before this timestamp): 934000..934511 (n=512 contiguous)` | `Frozen GCAP_WIN (54 cats, sum=165487015620 gates): [228000000, 134360000, 68000000, 1430000, 560000, 2910000, 1430000, 2290000, 2300000, 220000, 235000, 225000, 4140000, 830000, 480000, 85000, 4000000, 1790000, 130000, 325000, 13960000, 12180000, 16000, 220000, 990000, 21300000, 1770000, 8230000, 550000, 20820000, 25290000, 3630000, 1510000, 2360000, 1330000, 69480000, 4900, 19800000, 4240, 7580000, 6500000, 6750000, 220000, 2560000, 2130000, 4650000, 1270000, 4050000, 1600000, 7050000, 2130000, 1270000, 3320000, 3320000]` | `Frozen GR_SLACK (54 cats, sum=72021320 gates, analytically >= 1.4x-2.0x worst-case inter-guard on every path): [45000, 25000, 25000, 900, 600, 1500, 900, 1000, 1000, 500, 500, 500, 2100, 1200, 1200, 500, 1300, 1000, 500, 500, 600, 5700, 500, 500, 10500, 21000, 1700, 10500, 500, 21000, 11000, 2500, 1000, 2000, 1000, 15000, 500, 21000, 40, 2500, 2500, 2900, 500, 1300, 500, 1300, 500, 900, 500, 2500, 500, 500, 900, 900]` | `Predeclared estimator: Y_i = k4_cnt_i * (1 - cap_i) in [0, 1500] (capped windows credited 0 claws); Y_LB = distribution-free one-sided 99% Maurer-Pontil Empirical-Bernstein LCB (Theorem 4, ln(2/0.01)) across all 512/512 windows (no trimming, no dropping, no GCAP_WIN retuning).`
- **Program & data hashes:** Executed panel binary `r39joint_k4.py` `sha256 = 2adea250af8c92451ba4bb8f0904e9a78a6925a2cdc1ee3eda226e7b532fe47c`; shipped `r39joint_k4.py` `sha256 = 4f51456a55cc4597837d447dbada6e457c9d38f874e6740f9dd56843c4674aee` differs from `2adea250...` ONLY in the post-panel pricing/memory constants (`Y_LB = 1172.69`, pure-integer Q64 `k4_budget()` / `BW_CONST = 6992938269855800490709`, `k4_budget()` dispatch term `6040095*1532`, import-time memory assertion constant `300000`, and clamped-sink indices `29652`/`29653` + cap `29654` matching `MEM[0..29,653]`), leaving `static_step_B`, `wset`, `GCAP_WIN`, `GR_SLACK`, `k4d`, `k4q`, `K4_Q`, `MATE_PAYLOAD`, and every runtime count/guard 100% byte-identical. Merged 512-row output `panel512_v7_3b_merged.jsonl` `sha256 = 20568c0fa3135599bb7e307d0200b948651fe5c768dea26b980ca29d7c0d9422`; 448-claw CV-screened F8 study `f8_448_v7_3_cvscreened.json` `sha256 = a701a23be5a7f452c4a7708c37944dc52e5708c55dacf6d3f91b60bb016cb443`.
- **Complete all-window accounting (no window dropped, trimmed, or retuned):** All `512 / 512` contiguous seeds `934000..934511` (disjoint from `933000..933015` calibration) are present (`0` missing, `0` skipped); `GCAP_WIN` and `GR_SLACK` were never modified after predeclaration. `512 / 512` (`100.00%`) completed uncapped (`k4T` min `1126`, mean `1213.78`, max `1322`; `f9_raw` min `1287`, mean `1392.11`, max `1524`); `0` windows hit `GCAP_WIN` early (`512 / 512 = 100.00%` uncapped). Uncapped window gates: min `151.32B`, mean `153.48B` (`2^21.3091` comp-eq), max `155.82B`, SD `0.72B` vs `GCAP_WIN` ceiling `165.49B` — **`16.6` sample SDs of mean headroom** (`13.4` SDs above the observed 512-window maximum). Every live `m.c[j] <= GCAP_WIN[j]` AND every live `max_gap[j] <= GR_SLACK[j]` assertion passed across all `512 / 512` windows (`max_j(max_gap[j]/GR_SLACK[j]) = 80.0%`).
- **Top-12 per-category maxima across all `512` predeclared windows (`m.c[j]` vs `GCAP_WIN[j]`):** `c[38]=4,122/4,240 (97.22%)`; `c[0]=216,847,037/228,000,000 (95.11%)`; `c[37]=18,804,860/19,800,000 (94.97%)`; `c[1]=127,457,289/134,360,000 (94.86%)`; `c[2]=64,338,173/68,000,000 (94.61%)`; `c[30]=23,702,807/25,290,000 (93.72%)`; `c[25]=19,955,842/21,300,000 (93.69%)`; `c[20]=13,076,324/13,960,000 (93.67%)`; `c[29]=19,501,486/20,820,000 (93.67%)`; `c[21]=11,385,510/12,180,000 (93.48%)`; `c[49]=6,588,965/7,050,000 (93.46%)`; `c[16]=3,736,166/4,000,000 (93.40%)`.
- **Organizer-executed consistency checks & sensitivity:** All `6 / 6` organizer-executed windows on the exact shipped binary (`r39k4-window-small` trials `0..3` and `r39-transplant-claw` trials `2..3`) run the identical `Attack`/`static_step_B`/`k4d`/`k4q`/`GCAP_WIN`/`GR_SLACK` code path with zero cap or slack failures. Sensitivity: `BW` scales inversely with `Y_LB * K4_EN_F9_LB`, so even a `10%` effective yield shortfall adds only `+0.15` bits and a `2x` shortfall adds `+1.00` bit (still `> 4.0` bits below `#1` `99.0725`).
- **Exact scope and limits of this audit record:** The predeclaration record, frozen binary hash, contiguous seed range, 512/512 complete-reporting accounting, and organizer consistency checks establish reproducibility and complete reporting without post-hoc `GCAP_WIN` retuning; they do NOT constitute an organizer-executed proof of unbiasedness at `2^26`. That these predeclared public-seed panels represent the production window law without material selection bias is explicitly declared as the MODEL premise `H8-panel-seeds`.

## Appendix B. Complete Primitive-Level Word-RAM Helper Bodies (Zero Unexhibited Calls)

Every helper referenced by Sections 2.2.1 (`STAGE1_ENUM`), 2.2.2 (`STAGE2_SCORE`), 2.2.3 (`STAGE3_SFS`), and 3.1 (`BUILD_K4_Q`) is expanded below strictly into old-word-RAM primitives (`XOR, AND, OR, NOT, ADD, SUB, EQ, NE, LTU, BNZ, SHL, SHR, VSHL, VSHR, LD, ST, MOV, LDI`; every `LD`/`ST` counts `4` primitives: `ADD` effective address + `LTU` bounds check + `BNZ` trap + `0`-gate transfer; even `0`-gate fixed `SHL`/`SHR`/`NOT` are counted as `1` primitive in conservative totals below).

### Appendix B.1 `BUILD_K4_Q` Primitive Helper Bodies (`SH_OP`, `EXPAND39`, `K4_CTUP`, `K4_ST`, `CTZ256`, `K4_ACC`, `K4_NEW`, `K4_TR`)

```text
; 32-bit SHA-256 primitives (fixed shifts counted conservatively as 1 op each):
S0(x):  SHL t,x,32; OR d,x,t; SHR a,d,2; SHR b,d,13; SHR c,d,22; XOR y,a,b; XOR y,y,c; AND y,y,M32      ; 8 ops
S1(x):  SHL t,x,32; OR d,x,t; SHR a,d,6; SHR b,d,11; SHR c,d,25; XOR y,a,b; XOR y,y,c; AND y,y,M32      ; 8 ops
s0(x):  SHL t,x,32; OR d,x,t; SHR a,d,7; SHR b,d,18; SHR c,x,3;  XOR y,a,b; XOR y,y,c; AND y,y,M32      ; 8 ops
s1(x):  SHL t,x,32; OR d,x,t; SHR a,d,17;SHR b,d,19; SHR c,x,10; XOR y,a,b; XOR y,y,c; AND y,y,M32      ; 8 ops
CH(e,f,g):  AND a,e,f; XOR ne,e,M32; AND b,ne,g; XOR y,a,b                                              ; 4 ops
MAJ(a,b,c): AND t1,a,b; OR t2,a,b; AND t3,c,t2; OR y,t1,t3                                              ; 4 ops

EXPAND39(W[0..38]): FOR i = 16 .. 38 (23 iters):
  SUB i2,i,2; SUB i7,i,7; SUB i15,i,15; SUB i16,i,16 [4]; LD w2,W[i2]; LD w7,W[i7]; LD w15,W[i15]; LD w16,W[i16] [16]
  a=s1(w2) [8]; b=s0(w15) [8]; ADD+ADD+ADD+AND t=(w16+b+w7+a)&M32 [4]; ST W[i],t [4]; ADD i,1; LTU; BNZ [3] -> 47 ops/iter
  Total EXPAND39 = 23 * 47 = 1,081 ops (2 calls = 2,162 ops inside S0_MISC = 20,000).

K4_CTUP(a3 -> packed 1-word C_ARR[nc]):
  ADD E11,a3,K4_C11; AND E11,E11,M32 [2]; mj=MAJ(BA[9],BA[8],a3) [4]; SUB t16,K4_CA10,mj; AND t16,t16,M32 [2]
  ch=CH(BE[13],BE[12],E11) [4]; SUB C17K,C17_PRE,ch; AND C17K,C17K,M32 [2]; SUB kap,t16,C17K; AND kap,kap,M32 [2]
  Pack w = a3|(E11<<32)|(t16<<64)|(C17K<<96)|(kap<<128) [8]; ST C_ARR[nc],w [4]; ADD nc,nc,1 [1] -> exact total = 29 <= 128 ops.

K4_ST(s, i, v, x, Kv, Tv, A7, E1, L -> nout, OUT_NS[0..15], OUT_P[0..15]):
  ; Exact primitive lowering of r39joint_k4.py _k4st (`_k4st`); _KM[s][i] is compile-time ROM (exact max_drops=1, max_keeps=4)
  LD hdr,META_HDR[s][i] [4]; AND cy,v,1; SHR t,v,1; AND bw,t,1; SHR t,v,2; AND b10,t,1; SUB g,s,1 [6]   ; 10 ops
  ; Constant-time branchless mask selects (mx = 0 - bit via SUB): Y [4], mj [11], ch [7], ok [8], W [4] ; 34 ops
  FOR d_idx = 0 .. n_drops-1 (exact max n_drops = 1 ROM entry):                                         ; <= 1*26 + 3 = 29 ops
    LD pk,META_DROP [4]; unpack (bp,j) [2]; VSHR+AND c [2]; sel from (c,g,j) [8]; blend ok [7]; ctrl [3]
  IF i == 30 [12 ops]; IF i == 31 and s != 0 [11 ops]                                                   ; <= 23 ops
  EQ z,ok,0; BNZ z, K4ST_RET0                                                                           ; 2 ops
  LDI bcp, 0; FOR k_idx = 0 .. n_keeps-1 (exact max n_keeps = 4 ROM entries):                           ; <= 4*15 + 3 = 63 ops
    LD pk,META_KEEP [4]; unpack (ob,nb) [2]; VSHR+AND t [2]; EQ+BNZ [2]; VSHL+OR bcp [2]; ctrl [3]
  Compute carry masks v0 [9], v1 [7], v2 [10] from (x,cy,Tv,mj,ch,bw,b10,Kv,L)                          ; 26 ops
  Precompute nv0=~v0, nv1=~v1, nv2=~v2, nW=~W [4]; LDI nout, 0; UNROLLED FOR (b0,b1,b2) in {0,1}^3 (8 paths): ; 4 + 8*34 = 276 ops
    AND p0,ok,(v0/nv0); AND p1,p0,(v1/nv1); AND p2,p1,(v2/nv2) [3]; EQ z,p2,0; BNZ z,NEXT_PATH [2]; OR nv,bcp,const [1]
    LTU neg,addp,32; BNZ neg [2]; AND q1,p2,W; AND q0,p2,nW [2]
    EQ+BNZ q1 [2]; VSHL+OR [2]; ST OUT_NS[nout] [4]; ST OUT_P[nout] [4]; ADD nout,1 [1]                 ; 13 ops
    EQ+BNZ q0 [2]; ST OUT_NS[nout],nv [4]; ST OUT_P[nout],q0 [4]; ADD nout,1 [1]                        ; 11 ops
  Total worst-case K4_ST = 10 + 34 + 29 + 23 + 2 + 63 + 26 + 276 = 463 <= 512 ops.
  Proof of deg <= 2 for L = 1: when L = 1, ok in {0,1} has weight <= 1, and the 16 masks (v0/~v0)x(v1/~v1)x(v2/~v2)x(W/~W)
  partition bit 0 into 16 pairwise-disjoint events, so nout <= 1 for each x in {0,1}, giving <= 2 outgoing edges per state.

CTZ256(lo -> b):
  LDI l, 0; UNROLLED FOR k in (7,6,5,4): LD hm,HM[k] [4]; AND t,lo,hm [1]; EQ z,t,0 [1]; BNZ z,SKIP [1]; OR l,l,1<<k [1] ; 32 ops
  VSHR x,lo,l; SHR t,x,7; SUB y,x,t; SHL t2,y,2; ADD t3,y,t2; AND idx,t3,255; VSHR t4,C_LOG16,idx; AND t5,t4,15; OR b,l,t5 ; 9 ops
  Total exact CTZ256 = 41 <= 64 ops.

K4_ACC(W_BLK, j, v):
  AND idx,j,31; SHR ln,j,5; SHL sh,ln,5; VSHL sv,v,sh [4]; LD w,W_BLK[idx] [4]; OR w,w,sv [1]; ST W_BLK[idx],w [4]
  Total exact K4_ACC = 13 <= 32 ops.

K4_NEW(W_BLK):
  FOR r = 0 .. 31: ST W_BLK[r], 0 [4]; ADD r,r,1; LTU g,r,32; BNZ g [3] -> exact total = 32 * 7 = 224 <= 256 ops.

K4_TR(W_BLK) + pack into K4_Q_BLK[nb][0..19] + K4_NEW:
  UNROLLED 5 stages st = 0..4 (s_ in (16,8,4,2,1), ROM mask mk = _K4TM[st]); FOR q = 0 .. 15 (80 butterfly pairs total):
    compute r = ((q>>sh)<<(sh+1))|(q&ms), rs = r+s_ [5]; LD a,W_BLK[r] [4]; LD b,W_BLK[rs] [4]
    SHR t,a,s_; XOR t,t,b; AND t,t,mk [3]; XOR b2,b,t; ST W_BLK[rs],b2 [5]; SHL t2,t,s_; XOR a2,a,t2; AND a2,a2,ONES; ST W_BLK[r],a2 [7]
    loop ADD+LTU+BNZ [3] -> 31 ops/pair * 80 = 2,480 ops
  Pack 18 planes: FOR p = 0 .. 17: LD t,W_BLK[p] [4]; idx=20*nb+p [3]; ST K4_Q_BLK[idx],t [4]; ctrl [3] -> 18 * 14 = 252 ops
  Compute nm = (j==256 ? -1 : (1<<j)-1) [4] + 2 ST K4_Q_BLK[20*nb+18..19] [10] + K4_NEW [224] -> total = 2,970 <= 4,352 ops/block.
```

### Appendix B.2 `SOLVE_ROW_EXACT` Iterative Primitive Body (Stage 3, `<= 2^25` Ops Total Including Setup & Terminal `S3_FOUND`/`END_OF_STAGE3`)

Literal flat-array lowering of `experiments/r39joint_k4.py:`_sre`` using static depth-64 stacks `DW[64], DB[64]` and compile-time ROM condition tables `BY_BIT[r][b][0..19]` (`r = 16`: `94` total conditions, max `9`/bit, max `2` terms/cond; `r = 17`: `150` total conditions, max `20`/bit, max `2` terms/cond). Both `r = 16` and `r = 17` share ONE combined counter `dfs_pops < 4,096`:
```text
SOLVE_ROW_EXACT(r in {16, 17}, shared dfs_pops < 4096):
00  ; Pre-DFS constants: 6 LD ROW_MASKS [24] + dsch [38] + t10,t11 [34] + t20,t21 [28] + ce/ca [10] = 134 ops
01  LDI sp, 1; ST DB[0], 0; ST DW[0], 0                        ; 8 ops (total pre-DFS setup = 142 <= 256 ops/call)
02  SRE_LOOP: EQ z,sp,0; BNZ z, SRE_DONE                       ; 2 ops
03    LTU g, dfs_pops, 4096; BNZ g, SRE_OK; BNZ 1, END_OF_STAGE3               ; 2 ops (hard program-enforced pop cap)
04  SRE_OK: ADD dfs_pops, dfs_pops, 1; SUB sp, sp, 1           ; 2 ops
05    LD b, DB[sp]; LD w_low, DW[sp]                           ; 8 ops
06    EQ z, b, 32; BNZ z, SRE_SAVE_SOL                         ; 2 ops (save w_low to SOL_OUT & exit: <= 5 ops once)
07    ; Extract 6 mask bits (mw,sw,me,se,ma,sa) at bit b via VSHR+AND ; 12 ops
08    UNROLLED FOR bit in {1, 0} (2 branches per pop):
09      VSHL sh, bit, b; OR w, w_low, sh                       ; 2 ops
10      ADD t, w, dsch; VSHR wx1, t, b; AND wx1, wx1, 1        ; 3 ops
11      XOR d, bit, wx1; NE q1, d, mw; AND m, bit, mw; NE q2, m, sw; OR q, q1, q2; BNZ q, NEXT_BIT ; 6 ops
12      ADD ex_f, ce0, w; AND ex_f, ex_f, M32; VSHR ex0, ex_f, b; AND ex0, ex0, 1 ; 4 ops
13      ADD t, ce1, w; VSHR ex1, t, b; AND ex1, ex1, 1; check (ex0^ex1==me and ex0&me==se) ; 9 ops
14      ADD ax_f, ca0, w; AND ax_f, ax_f, M32; VSHR ax0, ax_f, b; AND ax0, ax0, 1 ; 4 ops
15      ADD t, ca1, w; VSHR ax1, t, b; AND ax1, ax1, 1; check (ax0^ax1==ma and ax0&ma==sa) ; 9 ops
16      ; Check ROM bit conditions BY_BIT[r][b][0..nc-1] (compile-time nc <= 20, nt <= 2 terms/cond):
17      LDI ci, 0; LD nc, BY_BIT_LEN[32*(r-16)+b]              ; 5 ops
18      SRE_CL: LTU g, ci, nc; BNZ g, SRE_CB; BNZ 1, SRE_PUSH  ; 2 ops per iter + 3 ops on loop exit
19      SRE_CB: LD packed_cond, BY_BIT[base+ci]                ; 5 ops (ADD idx + LD; unpacks nt<=2, (kind,rw,cb)x2, allowed)
20        ; Unrolled <=2 terms: unpack [6] + select reg/LD static W0/E0/A0 [8] + VSHR+AND+SHL+OR [6] = <=20 ops/term -> <=40 ops
21        VSHR al, allowed, cidx; AND al, al, 1; EQ z, al, 0; BNZ z, NEXT_BIT ; 4 ops
22        ADD ci, ci, 1; BNZ 1, SRE_CL                         ; 2 ops (iter = 2+5+40+4+2 = 53 ops -> 20*53 + 3 = 1,063 ops/branch)
23      SRE_PUSH: ADD nb, b, 1; ST DB[sp], nb; ST DW[sp], w; ADD sp, sp, 1 ; 10 ops
24  SRE_DONE: RETURN
```
Exact worst-case primitives per DFS pop: overhead (`2 + 2 + 2 + 8 + 2 + 12 = 28`) + `2` branches x (`37 + 5 + 1,063 + 10 = 1,115`) = **`2,258 <= 4,096`** ops/pop. Across BOTH `r = 16` and `r = 17` sharing `dfs_pops < 4,096` (plus `2 * 256 = 512` setup + `29` `W[2]` mask & `W[1], W[0]` schedule solve + `161` terminal `S3_FOUND`/`END_OF_STAGE3`): total Stage 3 fixed non-loop work is unconditionally `<= 512 + 4,096 * 4,096 + 29 + 161 = 16,777,918 < 2^25 = 33,554,432` old-word-RAM primitives.

### Appendix B.3 `STAGE1_ENUM` Complete Primitive-Level Guarded Sub-Blocks (`s1_ops < 2^47 - 4,096`)

Every sub-block of `STAGE1_ENUM` (Section 2.2.1) is expanded strictly into old-word-RAM primitives plus the four 1-bit macros `IF_BIT(e,f,g)` (`4` ops), `MAJ_BIT(a,b,c)` (`4` ops), `ADD1_CARRY(x,y,c)` (`ADD+ADD+AND+SHR` = `4` ops), and `SUB1_BORROW(x,y,d,cin)` (`ADD+ADD+AND+SHR+NE` = `5` ops). Every block total below explicitly includes the `s1_ops` guard's own `3` ops (`ADD+LTU+BNZ`), every inner loop's `ADD+LTU+BNZ` control (`3` ops/iter), and every flat-array index calculation, and is strictly below its `s1_ops` guard increment (max unguarded block across all sub-blocks = `2,262 <= 3,072 < 4,096`, guaranteeing total executed primitives `<= 2^47` on ALL halt paths):
```text
B.3.1 L0_BODY (guarded +512): guard [3] + build E14 from 10 mask bits [40] + e14_2 [2] + 2*CH [8] + 2*S1 [16] + dW15 cmp [6]
      + 6*S0 [48] + 6*MAJ [24] + 24 ADD/SUB/AND [24] + 4*(NE+BNZ) [8] + c7_1,c7_2,tmj6 (2*S0+2*MAJ+10) [34] + m ctrl [3]
      = 216 <= 512 ops.

B.3.2 BUILD_TR16_LV16 + DFS_E11 (16-state bit-serial DP for E11):
  FOR k = 0 .. 31:                                             ; guard: ADD s1_ops,3072; LTU; BNZ; (on fail BNZ 1, END_OF_STAGE1 [1, <=1x]) [3]
    extract 12 bit-k flags via VSHR+AND [24]; FOR s = 0..15 (ctrl [3], 16*3=48), UNROLLED b in {0,1} (32 steps):
      unpack (ce,cif,ca,cmj) [7] + ADD1_CARRY(b,de11_k,ce) [4] + 2*IF_BIT+SUB1_BORROW [13] + 2*ADD1_CARRY+2*MAJ_BIT+SUB1_BORROW [21]
      + pack ns or 255 [9] + idx=(k<<5)|(s<<1)|b [3] + ST TR16[idx],ns [4] = 61 ops/step -> 32*61 = 1,952
    k ctrl [3] -> block = 3 + 24 + 48 + 1,952 + 3 = 2,030 <= 3,072 ops.
  FOR k = 31 .. 0:                                             ; guard: ADD s1_ops,1024; LTU; BNZ; (on fail BNZ 1, END_OF_STAGE1 [1, <=1x]) [3]
    (once: ST LV16[32],0xFFFF [4]); LD lv_next,LV16[k+1] [5]; LDI mask,0; FOR s = 0..15 (16 iters):
      idx0=(k<<5)|(s<<1) [3] + LD n0 [4] + LD n1 [5] + 2*live test [8] + OR+VSHL+OR mask [3] + s ctrl [3] = 26 -> 16*26 = 416
    ST LV16[k],mask [4] + k ctrl [3] -> block = 3 + 4 + 5 + 416 + 4 + 3 = 435 <= 1,024 ops.
  DFS_E11 (init guarded +64: 3 ST+2 LDI=12<=64; static SK,SS,SV[65], packed E11_BUF[2048] cap c11<16384): WHILE sp > 0: ; guard +256 [3]
    EQ+BNZ+SUB [3] + 3 LD [12] + EQ k,32;BNZ [2] + leaf (LTU+BNZ [2]+pack wi,sh,VSHL [4]+LD+OR+ST E11_BUF[wi] [9]+ADD c11+BNZ [2] = 17)
    + LD LV16[k+1] [5] + 2*branch (idx [3]+LD TR16 [4]+live [4]+ADD [1]+VSHL+OR [2]+3 ST [12]+ADD sp [1] = 27 -> 54) -> block = 96 <= 256 ops/pop.

B.3.3 E11_HDR + BUILD_TR10_TR9B_LV10 + DFS_E10 (64-state joint (E10,E9) DP):
  E11_HDR (guarded +256): guard [3] + i11 ctrl [3] + unpack E11_BUF[i11>>3] (3+LD[4]+VSHR+AND[2]=9) + 2*S0 [16] + 2*MAJ [8] + 2*S1 [16] + 20 ADD/SUB/AND [20] + EQ+BNZ [2]
    = 77 <= 256 ops.
  FOR k = 0 .. 31 (two separately guarded halves per k):
    Half A — TR10 (guard +3072 [3]): extract 13 flags [26] + FOR s10=0..15 (ctrl 48), UNROLLED b10 in {0,1} (32 steps * 61 = 1,952)
      -> block = 3 + 26 + 48 + 1,952 = 2,029 <= 3,072 ops.
    Half B — TR9B (guard +2048 [3]): FOR idx4 = 0..15 (16 iters: unpack [6] + 2*b9*(ADD1_CARRY+2*IF_BIT+SUB1_BORROW+BNZ+pack+OR=22 -> 44)
      + idx+ST TR9B [6] + ctrl [3] = 59 -> 16*59 = 944) + k ctrl [3] -> block = 3 + 944 + 3 = 950 <= 2,048 ops.
  (Init LV10[32][0..15]=0xF guarded +256: 16*7+3 = 115 <= 256); FOR k = 31 .. 0 (guard +3072 [3]):
    FOR s10 = 0..15 (16 iters): LDI lv,0; 2*b10*(LD TR10 [7]+LTU+BNZ+unpack [5]+LD LV10 [6]+4*s9*(LD TR9B [8]+4 ops=12 -> 48)=66 -> 132)
      + ST LV10 [6] + s10 ctrl [3] = 141 -> 16*141 = 2,256 + k ctrl [3] -> block = 3 + 2,256 + 3 = 2,262 <= 3,072 ops (global max!).
  DFS_E10 (init guarded +64: 16<=64; static SK,SS,SR,SV[65]): WHILE sp > 0 (guard +384 [3]):
    EQ+BNZ+SUB [3] + 4 LD [16] + EQ k,32;BNZ [2] + leaf e10_2 [2]
    + 2*b10*(LD TR10 [7]+LTU+BNZ+unpack [5]+4*s9*(4+LD TR9B[8]+1=13 -> 52)+LD LV10 [6]+AND+EQ+BNZ [3]+PUSH [20] = 93 -> 186)
    -> block = 3 + 3 + 16 + 2 + 2 + 186 = 212 <= 384 ops/pop.

B.3.4 REACH8 (8-state bitmask filter for (E9,E8) over k = 0..31, e8[30]=0):
  Header (guard +128 [3]): t_if11 = (dE11-dW11)-(S1(e10_2)-S1(e10)) [2*S1=16 + 4 = 20] + LDI reach,1 -> 23 <= 128 ops.
  FOR k = 0 .. 31 (guard +2048 [3]): extract 7 flags [14] + EQ is30,k,30 [1] + FOR s = 0..7 (8 iters):
    test bit s [4] + unpack [5] + 2*b9*(ADD1+2*IF+SUB1+BNZ [18] + 2*b8*(is30 [2]+2*IF+SUB1+BNZ [14]+pack+OR [6]=22 -> 44) = 62 -> 124)
    + s ctrl [3] = 136 -> 8*136 = 1,088; MOV+EQ+BNZ CONT_E10 [2] + k ctrl [3] -> block = 3 + 14 + 1 + 1,088 + 2 + 3 = 1,111 <= 2,048 ops.

B.3.5 BUILD_TR9_TR8_LV9 + DFS_E9 (8-state joint (E9,E8) DP):
  FOR k = 0 .. 31 (guard +1024 [3]): extract 7 flags [14] + EQ is30 [1] + 4*s9*(2*b9*33+3 = 69 -> 276)
    + 8*idx3*(unpack[5]+2*b8*18[36]+ST TR8[6]+ctrl[3]=50 -> 400) + k ctrl [3] -> block = 3 + 14 + 1 + 276 + 400 + 3 = 697 <= 1,024 ops.
  (Init LV9[32]=3 guarded +64: 31<=64); FOR k = 31 .. 0 (guard +1024 [3]):
    4*s9*(2*b9*(LD TR9[7]+5+LD LV9[6]+2*c11*(LD TR8[8]+4)=24 -> 42 -> 84)+ST LV9[6]+ctrl[3]=93 -> 372) + k ctrl [3] = 378 <= 1,024 ops.
  DFS_E9 (init guarded +64: 16<=64; guard +256/pop [3]): EQ+BNZ+SUB [3] + 4 LD [16] + leaf [4]
    + 2*b9*(LD TR9[7]+5+2*c11*13[26]+LD LV9[6]+3+PUSH[20] = 67 -> 134) -> block = 3 + 3 + 16 + 4 + 134 = 160 <= 256 ops/pop.

B.3.6 REACH4 (4-state bitmask filter for (E8,E7) over k = 0..31, e8[30]=0):
  Header (guard +64 [3]): t_if10 = (dE10-dW10)-(S1(e9_2)-S1(e9)) [20] + LDI reach,1 -> 23 <= 64 ops.
  FOR k = 0 .. 31 (guard +768 [3]): extract 6 flags [12] + EQ is30,k,30 [1] + FOR s = 0..3 (4 iters):
    test bit s [4] + unpack [3] + 2*b8*(is30[2]+2*IF+SUB1+BNZ[14]=16 + 2*b7*(2*IF+SUB1+BNZ[14]+pack+OR[4]=18 -> 36) = 52 -> 104)
    + s ctrl [3] = 114 -> 4*114 = 456; MOV+EQ+BNZ CONT_E9 [2] + k ctrl [3] -> block = 3 + 12 + 1 + 456 + 2 + 3 = 477 <= 768 ops.

B.3.7 BUILD_TR11_TR10B_LV8 + DFS_E8 (4-state joint (E8,E7) DP + S1(E8)/s0(W12) check):
  FOR k = 0 .. 31 (guard +512 [3]): extract 6 flags [12] + EQ is30 [1] + 2*c11*(2*b8*25+3=53 -> 106)
    + 4*idx2*(unpack[3]+2*b7*16[32]+ST TR10B[6]+ctrl[3]=44 -> 176) + k ctrl [3] -> block = 3 + 12 + 1 + 106 + 176 + 3 = 301 <= 512 ops.
  (Init LV8[32]=3 + w12_base guarded +128: 14+20+3=37<=128); FOR k = 31 .. 0 (guard +256 [3]):
    2*c11*(2*b8*(LD TR11[7]+2+LD LV8[6]+2*c10*(LD TR10B[8]+4)=24 -> 39 -> 78)+ST LV8[6]+ctrl[3]=87 -> 174) + k ctrl [3] = 180 <= 256 ops.
  DFS_E8 (init guarded +64: 16<=64; guard +384/pop [3]): EQ+BNZ+SUB [3] + 4 LD [16] + EQ k,32;BNZ [2]
    + leaf (e8_2[2]+2*S1[16]+w12_1,2[4]+2*s0[16]+cmp[4]+LTU+BNZ[2]+pack 5x32-bit[8]+ST TUP_OUT[n_tup][4]+ADD n_tup[1] = 57)
    + internal 2*b8*(LD TR11[7]+2+2*c10*13[26]+LD LV8[6]+3+PUSH[20] = 64 -> 128) -> even summing both: 3+3+16+2+57+128 = 209 <= 384 ops/pop.
```

### Appendix B.4 `STAGE2_SCORE` Complete Primitive Bodies (`DERIVE_GOOD_AND_ACTIVE`, `DERIVE_FIB_GREEDY`, `SUBCUBE_SEARCH + K4_COUNT`)

Every subroutine of `STAGE2_SCORE` (Section 2.2.2) is expanded strictly into old-word-RAM primitives (zero `MUL` instruction: 32-bit multiplication `MUL32(a,b)` is explicitly lowered to a 32-step shift-and-add loop of `32 * 9 = 288` primitives):
```text
B.4.1 DERIVE_GOOD_AND_ACTIVE(TUP_OUT[idx]): exact WC = 2 * 2^24 * 512 + 16,384 = 17,179,885,568 ops
  ; Setup (<= 16,384 ops total): LD+unpack TUP_OUT[idx] [13] + 8 backward steps for BA[8..15] [128]
  ; + derive K4_C11, K4_CA10, K4_W11C, K4_DIF10 [48] + 32-bit RC[66],NX[128] DP over all 32 bits [9,554]
  ; + extract base and branching positions eq[0..m_eq-1] (hard cap m_eq <= 24) [736] + zero 24 reg counters [24] = 10,503 ops.
  ; Pass 1 (FOR m = 0 .. (1<<m_eq)-1, <= 2^24 leaves): tally T11_GOOD[0..7] = {+-0x20000000 +- 0xc000 +- 0x1a0 mod 2^32}:
  FOR m = 0 .. (1 << m_eq) - 1:
    MOV v, base; FOR j = 0 .. m_eq-1 (<=24 regs): VSHR+AND+BNZ+VSHL+OR+ctrl [8] -> <= 192 ops
    w11=(c11e-v)&M32 [2]; w11p=(w11+DL11)&M32 [2]; ds=(s0(w11p)-s0(w11))&M32 [18] -> 22 ops
    UNROLLED k = 0..7: EQ q,ds,T11_GOOD[k]; BNZ q [16] + on <=1 match: update first_v[k], xor_mask[k], cnt[k] [5] -> 21 ops
    m ctrl [3] -> exact iter = 192 + 22 + 21 + 3 = 238 <= 512 ops -> <= 2^24 * 512 = 8,589,934,592 ops.
  ; Top-2 select on cnt[0..7] [128] -> K4_GOOD=(T11_GOOD[k1],T11_GOOD[k2]), v_ref=first_v[k1],
  ; xor_all2 = xor_mask[k1]|xor_mask[k2]|(first_v[k1]^first_v[k2]) [4]; extract CH-sensitive bits
  ; ch_bits = {b: (xor_all2>>b&1)==1 & (BE[13]>>b&1)==0} (hard cap m_ch <= 7) [256]; setup total = 10,891 <= 16,384 ops.
  ; Pass 2 (FOR m = 0 .. (1<<m_eq)-1, <= 2^24 leaves): collect matching leaves into VA_DP[0..nva-1] (cap nva < 8,192):
  LDI nva, 0; FOR m = 0 .. (1 << m_eq) - 1:
    rebuild v [192] + compute ds [22] + match K4_GOOD[0..1] [4] + cap nva<8192 [2] + pack v|(1<<32) [2] + ST VA_DP [4] + ADD+ctrl [4]
    -> exact iter = 230 <= 512 ops -> <= 2^24 * 512 = 8,589,934,592 ops.

B.4.2 DERIVE_FIB_GREEDY(VA_DP, nva <= 8,192): exact WC = 32 * 8,192 * 16,384 = 4,294,967,296 ops
  MUL32(a, b -> prod): LDI prod, 0; FOR t = 0..31: AND q,b,1; EQ+BNZ; ADD prod,prod,a; SHL a,1; SHR b,1; ctrl [9] -> 32*9 = 288 ops.
  LDI fib, 0; FOR i = 0 .. 31 (32 greedy bits, ties -> ei=0):
    LDI ub0, 0; LDI ub1, 0; FOR j = 0 .. nva-1 (<= 8,192 classes, Pass 1):
      LD w,VA_DP[j] [4]; unpack (e7,c0..c3) [9]; skip if c0|c1|c2|c3==0 [5]; a3=(e7-K4_C11)&M32 [2]; t=K4_CA10-MAJ [6] -> 26 ops
      ; Register-only 4-state backward max_ext[r=31..i+1] (<= 31 iters, 4 states x 2 a2_r = 8 steps/iter):
      ;   extract 5 bits+is30 [11] + 8*(sE6+e6+is30+MAJ_BIT+IF_BIT+dh+nst+add = 25 -> 200) + max/move [12] + ctrl [3] = 226 -> <= 7,006 ops
      ; Bit-i step for ei in {0,1} [227] + 8*MUL32(n_ei[st], me[st]) [8*288 = 2,304] + 8 ADD [8] -> Pass 1 = 9,571 ops.
    LTU g, ub0, ub1; BNZ g -> best_ei=1 else 0; fib |= (best_ei << i) [5 ops].
    FOR j = 0 .. nva-1 (<= 8,192 classes, Pass 2): LD+unpack+derive [26] + step bit i with best_ei [227] + pack+ST VA_DP[j] [12] + ctrl [3] = 268 ops.
    -> total per (i, j) = 9,571 + 268 = 9,839 <= 16,384 ops (all 5 ops/bit folded into >6,500 ops/class margin).

B.4.3 SUBCUBE_SEARCH(fib, K4_GOOD, xor_all2, ch_bits, v_ref) + K4_COUNT: exact WC = 280 * (556,958,318,908 + 469,762,048 + 512) = 156,079,862,811,040
  FOR 0 <= i0 < i1 < i2 < m_ch (m_ch <= 7 -> <= C(7,3) = 35 triples), FOR pat = 0 .. 7 (<= 280 subcubes total):
    cube = xor_all2 ^ (1<<ch[i0]) ^ (1<<ch[i1]) ^ (1<<ch[i2]) [10]; center = v_ref with ch[i0..i2] set to pat bits [20]
    popcount(cube) via 32-bit loop [192]; IF popcount(cube) > 18: CONTINUE [2] (enforces <= 18 free bits in BUILD_K4_Q!)
    INLINE BUILD_K4_Q(tuple, fib, K4_GOOD, cube, center) + inline K4_COUNT per class -> (ok_fit, score, sample)
    ; K4_COUNT (runs per class l in S3 while F[0..32] & MM[0..3631] for tag are live; uses DP_CUR[128]+DP_NXT[128] = 8,192 B):
    ;   3*init DP_NXT[0..7]=1 [3*56 = 168] + 3,632 states*(LD MM[4]+tg check[3]+unpack[10]+2*(LD F[5]+bit[3]+LD DP[4]+ADD[1]=13 -> 26)
    ;   +ST DP_CUR[4]+ctrl[3] = 50 <= 64 -> 232,448) + 96 bank flips + 3*12 root sum [36] = 232,748 <= 262,144 ops/class
    ;   (any MM[idx] miss at i=18..31 shares the same class tag and is already bounded once per state by S3_MEMO!)
    ;   Across <= 1,792 classes: <= 1,792 * 262,144 = 469,762,048 ops.
    IF ok_fit == 1 and score > best_score: save (idx, fib, K4_GOOD, cube, sample, score) [16] + loop ctrl [10] -> driver = 250 <= 512 ops.
```

### Appendix B.5 `COMPUTE_BW_Q64` Complete Register-Only Pure 256-Bit Integer Fixed-Point Program (`offline_bw_calc_K` = `1,192,960` Ops, `worst_case`, `K = 6,375`)

Literal 100%-inlined old-word-RAM lowering of `k4_budget()` (`experiments/r39joint_k4.py`) computing `BW_CONST = 6,992,938,269,855,800,490,709` strictly from rational inputs `(39/100, 986/1000, 117269/100, 7243190, 74 + 5464/10000)` in Q64 scale `S = 2^64` using ONLY covered 256-bit unsigned integer primitives (`LDI, MOV, ADD, SUB, SHL, SHR, VSHL, VSHR, AND, OR, EQ, LTU, BNZ`; ZERO `math.log`, ZERO `pow`, ZERO `math.ceil`, ZERO floating point, ZERO `CALL`/`RET`, ZERO `HALT`, ZERO RAM arrays — all `14 <= 26` scalar variables stay in architectural registers, max intermediate `177 < 256` bits, `7` inlined `MUL256` + `7` inlined `DIV256` + `40` driver ins = `222` ins = `1,332` B inside Stage A's `30,848` B native code):
```text
INLINE MACRO MUL256(a, b -> acc)  [11 ins; exact 256*9 + 2 = 2,306 <= 2,560 ops; all products < 2^178 < 2^256]:
  LDI acc, 0; LDI j, 0 [2]
  MUL_L: AND bit, b, 1 [1]; EQ z, bit, 0 [1]; BNZ z, MUL_S [1]; ADD acc, acc, a [1]
  MUL_S: SHL a, a, 1 [1]; SHR b, b, 1 [1]; ADD j, j, 1 [1]; LTU g, j, 256 [1]; BNZ g, MUL_L [1]

INLINE MACRO DIV256(n, d -> q)    [15 ins; exact 256*13 + 3 = 3,331 <= 4,096 ops; d > 0, n < 2^178 < 2^255]:
  LDI q, 0; LDI rem, 0; LDI j, 255 [3]
  DIV_L: SHL rem, rem, 1 [1]; VSHR b, n, j [1]; AND b, b, 1 [1]; OR rem, rem, b [1]; LTU lt, rem, d [1]; BNZ lt, DIV_S [1]
         SUB rem, rem, d [1]; VSHL m, 1, j [1]; OR q, q, m [1]
  DIV_S: EQ z, j, 0 [1]; BNZ z, DIV_D [1]; SUB j, j, 1 [1]; BNZ 1, DIV_L [1]
  DIV_D:

COMPUTE_BW_Q64 (exact total: 98 MUL256 * 2,560 + 229 DIV256 * 4,096 + 4,096 outer/glue = 1,192,960 ops at K):
  Step 1 (-ln(1 - 39/100) + 2^-40) / 0.986 in Q64 [70 MUL256, 139 DIV256, 700 outer ops]:
    LDI S, 1<<64; MOV t, S; LDI acc, 0; LDI k, 1
    FOR k = 1 .. 69 (69 iters; tail R_1 < (39/100)^70/(70*0.61) < 5.55e-31 << 2^-64):
      t = DIV256(MUL256(t, 39) + 99, 100); acc = acc + DIV256(t + k - 1, k)
    acc = acc + (1<<24) + 1; lam64 = DIV256(MUL256(acc, 1000) + 985, 986)
  Step 2 (u = 0.5464 * ln(2) in Q64) [1 MUL256, 65 DIV256, 580 outer ops]:
    LDI ln2, 0; FOR k = 1 .. 64 (64 iters; tail R_2 < 1/(65*2^64) < 8.34e-22 < 2^-64):
      ln2 = ln2 + DIV256((1 << (64 - k)) + k - 1, k)
    ln2 = ln2 + 2; u64 = DIV256(MUL256(5464, ln2) + 9999, 10000)
  Step 3 (exp(u) = 2^0.5464 in Q64) [24 MUL256, 24 DIV256, 245 outer ops]:
    MOV term, S; MOV exp64, S; FOR k = 1 .. 24 (24 iters; tail R_3 < 2.05e-36 << 2^-64):
      SHL dk, k, 64; term = DIV256(MUL256(term, u64) + dk - 1, dk); exp64 = exp64 + term
    exp64 = exp64 + 1
  Step 4 (Exact integer ceiling division for BW_CONST) [3 MUL256, 1 DIV256, 15 outer ops]:
    p64 = (MUL256(lam64, exp64) + S - 1) >> 64; num = MUL256(p64, 100) << 106   ; max 177 < 256 bits
    den = MUL256(117269, 7243190) << 64                                         ; 104 < 256 bits
    BW_CONST = DIV256(num + den - 1, den)                                       ; exact 6,992,938,269,855,800,490,709
  END_OF_PHASE_O4:  ; end of finite fixed schedule (no HALT opcode; exact total 98*2,560 + 229*4,096 + 4,096 = 1,192,960 ops)
```
