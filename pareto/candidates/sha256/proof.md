# Ordinary Two-Block Collision Attack on 39-Step SHA-256 in Under One MiB (Published-Core Champion `id=351`, Pure-Primitive Gate-Ledger Native)

## 1. Target, Output, and Attribution

Target profile: `sha256-r39-prefix-v1` (FIPS 180-4 SHA-256 reduced to compression steps `0..38`, standard fixed IV, standard feed-forward, standard FIPS 180-4 padding).
Attack class: `ordinary-collision` (`success_probability >= 0.39`).
Gate-ledger constants for `sha256-r39`: literal 39-step compression numerator `N = 67,133` gates, canonical 32-byte complete-hash denominator `D = 59,073` gates, neutral aggregate cap `K = 6,375` gates.
Peak memory: itemized walk-phase total `1,009,557` bytes (`985.90 KiB`), plus `30,000` bytes headroom (`1,039,557` B), bounded by the import-time assertion `<= 1,043,421` bytes (`1,018.97 KiB <= 2^20 = 1,048,576` bytes, `39,019` B actual / `5,155` B asserted spare), so `memory_log2_bytes = 20`.

This submission builds directly on the four-free-word claw-and-list framework of Porechna et al. (`arXiv:2611.38903`, Zenodo `doi:10.5281/zenodo.24556799`, HashSmash PR #1809 / `76d8a279`, anchored on accepted `d3a46ae6`) atop the 39-step SHA-256 differential characteristic of Li et al. (`ePrint 2026/1120`, Table 10).
We replace Table 12's semi-free-start (SFS) advice tuple with the on-fibre published-core optimum `id=351` on fibre `h4 = 0x008d17b4` (`K4_HD = 0`, `103,620,408` entries across `68` kappa-groups and `280 < 300` bit-sliced blocks) AND eliminate all dynamic kernel generation (`exec()`), register allocation, CV screening, Python `dict`/`set`/`sorted()`, and lumped `window_neutral_K` (`m.ck()`) charges from the attack. Every per-window operation — including the static 1,216-gate walk circuit `static_step`, full effective-address + bounds + trap charging on every `m.ld`/`m.st`, static open-addressing `k4d`, `k4q`, `m_k4_words`, and final two-message output recovery — executes exclusively through typed old-word-RAM primitives under program-enforced 12-category limits `GCAP_WIN`, with every empirical window and tail input priced at conservative one-sided statistical lower confidence bounds (`99%` Clopper-Pearson `R_LB`, `99.5%` Student-t `K4_EN_F9_LB`, and `99.9%` Student-t `p_tail`).

## 2. On-Fibre 172-Byte Advice (`id=351`, `K4_HD = 0`) and Construction Audit

### 2.1 Advice Constants and Verified Invariants

The shipped program fixes `A[8..11]`, `E[12..15]`, and `W[12..15]` to the explicit 39-step SFS collision `(CV_351, MP_351, M_351)` preserving Table 12's exact published core (`A[12..15]`, `E[12]`, `E[13]`, `E[15]`, `W[16] = 0xbca1c321`, `W[17] = 0x71e9ba98`, `Delta s0(W12) = 0xf9fe232c`, and all step 16..38 state differences):

- `CV_351 = 39270038 48b1db34 2a52ee53 3ccebf95 0c46e14c 1be67ece c419180a d107377e`
- `MP_351 = e3da7e02 00325ad5 ac6246b3 86b50b22 e958b1fe 255d831f ef60aa41 3370e523 b7793b56 08cfe0c8 40476f09 16ecf668 e81e9d82 aa6e62c3 43768778 4890b65c`
- `M_351  = e3da7e02 00325ad5 ac6246b3 86b50b22 e958b1fe 255d831f ef60aa41 3370e523 f7793b56 004ff0c8 00476f09 1ceed33c e80e8582 aa6e62c3 43768778 4890b65c`

Verified invariants (checked deterministically in `r39-transplant-claw` trial 0):
- `compress39(CV_351, MP_351) == compress39(CV_351, M_351)` with `MP_351 != M_351`, `MP_351[i] - M_351[i] == DL[i]` (nonzero only at `i in {8..12}`).
- `(E14, E11, E10, E9, E8) = (0x9cca05a1, 0xff01b8e4, 0x9e2b27ed, 0xb227eff1, 0x899478a0)` (in step-output notation; indices `12..15` in 0-indexed `BE` array).
- `(a2, a3) = (0xd74e0c9c, 0x82b603e8)` lies directly on the target fibre `FIB = h4(a2, a3) = 0x008d17b4 = 9,246,644`, so `K4_HD = 0` (zero fibre shift).
- Exhibited advice-construction check (`verify_advice_construction()` in `experiments/r39joint_k4.py`): `g16_fibre_size = 2`, `g17_fibre_size = 1`, `fibre_dfs_ops = 1,944`, `downward_inv_ok = 1`, `advice_slice_cands = 256`, `advice_slice_hits = 1`, `ops_per_cand = 422`.
- Non-uniform advice size: `CV_351` (32 B) + `M_351` (64 B) + `MP_351` (64 B) + `K4_CUBE = 0xa247cfda` (4 B) + `K4_GOOD = (0x2000be60, 0xe000be60)` (8 B) = `172` bytes (`nonuniform_advice_log2_bytes = 7.426265`; `FIB = 0x008d17b4 = h4(a2, a3)` is deterministically derived from `(CV_351, M_351)` with `K4_HD = 0`).

### 2.2 Self-Contained Advice Construction and Selection Cost Audit (Exhibited Flat-Array Word-RAM Lowerings)

Every stage of the one-time offline procedure that selects `id=351` and constructs `(CV_351, MP_351, M_351)` runs on the standalone 256-bit gate-RAM machine defined in Section 3.0 (static flat word-addressable RAM `MEM`, compile-time ROM constants, zero module imports, zero dynamic allocation, zero recursion, zero external SAT/library calls). Every RAM load/store explicitly charges `4` old-word-RAM primitives (`ADD` effective address + `LTU` bounds check + `BNZ` bounds trap + `0`-gate 256-bit word access), and every non-compression instruction is an old-word-RAM primitive covered by `K = 6,375`, while literal 39-step compressions are charged exclusively in `target_compressions` (`N = 67,133`).

#### 2.2.1 Stage 1 — Published-Core Tuple Enumeration (`STAGE1_ENUM`, `offline_advice_stage1_dp_K` = `2^47 = 140,737,488,355,328` ops, `program_enforced_limit`, `K = 6,375`)

Fixing the published differential core of Li et al. (`ePrint 2026/1120`, Table 10: `A[12..15]`, `E[12], E[13], E[15]`, `W[16] = 0xbca1c321`, `W[17] = 0x71e9ba98`, `Delta s0(W12) = 0xf9fe232c`, `E14` free only on 10 bits `0x0534028c`, `E8' = E8 ^ (1<<30) = E8 + (1<<30)`, and step `4..17` modular differences `dA, dE, dW`) leaves 5 32-bit state words `(E14, E11, E10, E9, E8)`. The complete flat-array 4-stage bit-serial DP word-RAM program `STAGE1_ENUM` uses strictly 256-bit word-aligned static arrays (packed 8x32-bit `E11_BUF[2048]` = `65,536` B for `<= 16,384` `E11` values, packed 1-word-per-5x32-bit-tuple `TUP_OUT[1224]` = `39,168` B, DP tables `TR16[1024], LV16[33], TR10[1024], TR9B[512], LV10[528], TR9[256], TR8[256], LV9[132], TR11[128], TR10B[128], LV8[66]`, and depth-65 stacks `SK, SS, SR, SV[65]` = `4,347` words = `139,104` B; full Phase O1 peak `755,989 B < 2^20 B` in Section 5) with a hard program-enforced primitive budget counter `s1_ops < S1_LIM = 2^47 - 4,096 = 140,737,488,351,232` checked inside **every** bit-loop iteration (`k = 0..31`) and every DFS pop. **Every single DP/DFS/reachability helper body invoked below is exhibited primitive-by-primitive in Appendix B.3** (with exact per-block primitive totals verified `<=` its guard increment and max unguarded block `3,072 < 4,096`):
```text
00  LDI s1_ops, 0; LDI n_tup, 0; LDI S1_LIM, 140737488351232   ; 2^47 - 4096 (max unguarded block <= 3,072 < 4,096)
01  ; Layer 0: enumerate 2^10 = 1,024 E14 masks (bits in 0x0534028c); check dW15, dA[10,9,8], dA[7]
02  FOR m = 0 .. 1023:
03    ADD s1_ops, s1_ops, 512; LTU g, s1_ops, S1_LIM; BNZ g, L0_OK; HALT
04  L0_OK: INLINE B.3.1 L0_BODY (216 <= 512 ops; skips unless dW15, dA[10,9,8], dA[7] hold)
05    ; Layer 1: 16-state E11 DP (Appendix B.3.2: guarded per k=0..31 [+3072 fwd, +1024 bwd] & per DFS pop [+256])
06    INLINE B.3.2 BUILD_TR16_LV16 + DFS_E11 -> packed E11_BUF[2048] (8x32-bit/word, cap c11 <= 16,384)
07    FOR i11 = 0 .. c11 - 1:
08      ADD s1_ops, s1_ops, 256; LTU g, s1_ops, S1_LIM; BNZ g, L1H_OK; HALT
09  L1H_OK: INLINE B.3.3 E11_HDR (77 <= 256 ops: unpack e11 from E11_BUF, compute a7, c6_1, c6_2, tmj5, t_if12)
10      ; Layer 2: 64-state joint (E10,E9) DP (Appendix B.3.3: guarded per k [+3072 TR10, +2048 TR9B, +3072 bwd])
11      INLINE B.3.3 BUILD_TR10_TR9B_LV10; IF (LV10[0][0] & 1) == 0: CONTINUE
12      INLINE B.3.3 DFS_E10 (guarded +384/pop; 17,528,832 leaves across 96 surviving E11):
13        ON leaf k == 32 (e10, e10_2 = e10 + dE10):
14          ; 8-state (E9,E8) feasibility filter (Appendix B.3.4: guarded +128 hdr, +2048 per k=0..31)
15          INLINE B.3.4 REACH8; IF reach8 == 0: CONTINUE
16          ; Layer 3: 8-state joint (E9,E8) DP (Appendix B.3.5: guarded per k [+1024 fwd, +1024 bwd] & +256/pop)
17          INLINE B.3.5 BUILD_TR9_TR8_LV9 + DFS_E9 (4,403,150,848 leaves across 7,888 surviving E10):
18            ON leaf k == 32 (e9, e9_2 = e9 + dE9):
19              ; 4-state (E8,E7) feasibility filter (Appendix B.3.6: guarded +64 hdr, +768 per k=0..31)
20              INLINE B.3.6 REACH4; IF reach4 == 0: CONTINUE
21              ; Layer 4: 4-state joint (E8,E7) DP (Appendix B.3.7: guarded per k [+512 fwd, +256 bwd] & +384/pop)
22              INLINE B.3.7 BUILD_TR11_TR10B_LV8 + DFS_E8 (13,303,808 leaves -> 1,224 exact models -> packed TUP_OUT[1224])
23  HALT                                                       ; emits all 1,224 exact tuples
```
Every guard increments `s1_ops` by a strict upper bound on its exhibited Appendix B.3 primitive block (including `ADD+LTU+BNZ` on every static array load/store, every inner loop control, and the guard's own `3` ops) and halts whenever `s1_ops >= S1_LIM = 2^47 - 4,096`; because the maximum unguarded basic block across all of Appendix B.3 is `3,072 < 4,096` primitives (`BUILD_LV10` single `k`-iteration = `2,262 <= 3,072`), total executed primitives on ALL halt paths are unconditionally `<= 2^47 = 140,737,488,355,328` (`program_enforced_limit`, `K = 6,375`). Executing this exact 4-stage flat-array DP over Table 10 completes without hitting `S1_LIM` (`< 1.12e14 < 0.80 * 2^47` ops even if `REACH8`/`REACH4` took zero early exits, and `< 2.0e13 < 0.15 * 2^47` ops with early exit), emitting **all `1,224 / 1,224` exact published-core tuples** (`n14 = 2`, `n11 = 96`, `n10_ok = 7,888`, `n9 = 4,403,150,848 -> n9_ok = 2,544`, `n8_cand = 13,303,808 -> 1,224` models) including `id=351` `(0x9cca05a1, 0xff01b8e4, 0x9e2b27ed, 0xb227eff1, 0x899478a0)`.

#### 2.2.2 Stage 2 — Rule-Mask (`K4_GOOD`, `K4_CUBE`), Target-Fibre (`FIB`), and Tuple Selection (`STAGE2_SCORE`, `offline_advice_stage2_score_K` = `191,067,652,227,437,632` ops, `worst_case`, `K = 6,375`)

Starting solely from Stage 1's `N_TUP <= 1,224` packed 1-word tuples `TUP_OUT[0..1223]` (`39,168` B), the Table 10 published core, and the 8 algebraic Table 10 step-26 *Good* `Delta s0(W11)` classes `T11_GOOD[0..7] = {+-0x20000000 +- 0x0000c000 +- 0x000001a0 mod 2^32}` (with **zero** pre-fixed `K4_GOOD`, `K4_CUBE`, or `FIB` constants!), the exhibited flat-array driver `STAGE2_SCORE` deterministically **derives** `K4_GOOD`, `FIB`, `K4_CUBE`, the subcube center, and the winning tuple `id=351` inside `< 2^20` B static RAM (Phase O2A `819,701` B and Phase O2B `966,901` B, Section 5). Every subroutine invoked below (`B.4.1 DERIVE_GOOD_AND_ACTIVE`, `B.4.2 DERIVE_FIB_GREEDY`, `B.4.3 SUBCUBE_SEARCH + K4_COUNT`) is exhibited primitive-by-primitive in Appendix B.4:
```text
00  LDI idx, 0; LDI best_idx, 0; LDI best_score, 0             ; 3 ops (covered by +64 fixed driver overhead)
01  S2_LOOP:
02    LTU g, idx, n_tup; BNZ g, S2_BOUND; HALT                 ; 2 ops (+1 HALT on exit covered by +64 overhead)
03  S2_BOUND: LTU g, idx, 1224; BNZ g, S2_BODY; HALT           ; 2 ops (hard cap <= 1,224 iterations)
04  S2_BODY:
05    ; Step 2A (Phase O2A <= 819,701 B): derive K4_GOOD[0..1], xor_all2, ch_bits[0..m_ch-1] (m_ch <= 7) & VA_DP[0..nva-1]
06    INLINE B.4.1 DERIVE_GOOD_AND_ACTIVE(TUP_OUT[idx])        ; exact 2^24 Pass1+Pass2 + DP/top-2 <= 17,179,885,568 ops
07    ; Step 2B (Phase O2A): B=1 greedy bit-by-bit fibre search over VA_DP[0..nva-1] (nva <= 8,192) -> target FIB
08    INLINE B.4.2 DERIVE_FIB_GREEDY(VA_DP, nva) -> fib        ; 32 * 8,192 * 16,384 (incl. shift-add MUL32) = 4,294,967,296 ops
09    ; Step 2C (Phase O2B <= 966,901 B): test all <= C(7,3)*8 = 280 (drop3, pat) subcubes via BUILD_K4_Q + K4_COUNT
10    INLINE B.4.3 SUBCUBE_SEARCH(fib, K4_GOOD, xor_all2, ch_bits, v_ref) ; <= 156,079,548,208,640 ops + 280*4 COMPRESS39
11    ; Updates (best_idx, best_fib, best_good, best_cube, best_sample, best_score) on ok_fit==1 (nb<=300) & score > best_score
12    ADD idx, idx, 1; BNZ 1, S2_LOOP                          ; 2 ops (outer loop overhead <= 128 ops/tuple)
```
Total Stage 2 primitive bound: `1,224 * (17,179,885,568 + 4,294,967,296 + 280 * (556,957,195,328 + 469,762,048 + 512) + 128) + 64 = 1,224 * 156,101,023,061,632 + 64 = 191,067,652,227,437,632` old-word-RAM primitives (`worst_case`, `K = 6,375`), plus `1,224 * 280 * 4 = 1,370,880` literal `COMPRESS39` calls from `S0` of each `BUILD_K4_Q` invocation (charged in `target_compressions`). Verified explicitly on `id=351`: (i) `B.4.1` tallies `T11_GOOD` across all `2^24` step-10 `E11` values as `[0, 0, 4096, 0, 1024, 0, 3072, 0]`, uniquely selecting **`K4_GOOD = (0x2000be60, 0xe000be60)`** (`nva = 7,168 <= 8,192`), exact 21-bit active mask `xor_all2 = 0xe747cfda`, and `m_ch = 6` `CH`-sensitive active bits `[1, 3, 22, 24, 26, 30]`; (ii) `B.4.2` (`B = 1` greedy, ties -> `0`) uniquely outputs **`FIB = 0x008d17b4`** (`ub = 1,514,511,360`); (iii) `B.4.3` evaluates all `C(6, 3) * 8 = 160 <= 280` `(drop3, pat)` subcubes and uniquely selects `drop = (24, 26, 30)`, `pat = 110` (`(b24, b26, b30) = (0, 1, 1)`), giving **`K4_CUBE = 0xa247cfda`** (`280 <= 300` blocks, `68` groups, `512` classes, **`103,620,408` entries** — vs `<= 48,000` on all 7 other `pat` choices and `<= 97,165,220` on all 19 other triples!) and emitting a valid on-fibre sample `(a2_samp, a3_samp)` satisfying `h4(a2_samp, a3_samp) = FIB` (`K4_HD = 0`) and `(a3_samp + K4_C11) & ~K4_CUBE == center & ~K4_CUBE` for Stage 3.

#### 2.2.3 Stage 3 — Single-Tuple 39-Step SFS Collision Construction (`STAGE3_SFS`, `offline_advice_stage3_inv_K` = `2^42 * 1,024 + 2^25 = 4,503,599,660,924,928` ops, `program_enforced_limit`, `K = 6,375`, plus `2^43` literal compressions in `target_compressions`)

With `id=351`'s `(A[10..15], E[10..15], W[8..15])` fixed in registers (`96 <= 512` architectural registers hold `A[0..19], E[0..19], W[0..15], W2[0..15], CV[0..7], H1[0..7], H2[0..7]`; `K[0..13], DL[0..15]` are compile-time immediates), `(W[16] = G16, W[17] = W17PUB)` do NOT depend on `W[3..7]`, and for EVERY choice of the six 32-bit free words `(W[2], W[3..7]) in (Z/2^32)^6` (with `W[1], W[0]` uniquely solved from `W[17] = W17PUB`, `W[16] = G16`), the 14-step `INVERT_DOWNWARD` bijection deterministically preserves `CV0 == CV1`, `A[4..19]`, `E[8..19]`, `W[8..17]`, `dW[16..17]`, `h4(a2, a3) = 0x008d17b4`, `K4_HD = 0`, `C9_CONST`, `K4_CUBE`, `K4_GOOD`, and the entire `103,620,408`-entry `K4_Q` table (`68` groups, `512` classes, `280` blocks) **bit-for-bit** while re-randomizing `W[18..38]`. Because every online attack constant in `experiments/r39joint_k4.py` reads only indices `BA[4..19]`, `BE[12..19]`, and `BW[9..17]` (and `S0` of `BUILD_K4_Q` derives `(BA, BE, BW)` directly from `ADV_OUT[0..39]`), ANY 39-step SFS collision `(CV*, MP*, M*)` emitted by `STAGE3_SFS` produces the exact same online attack and gate-ledger score. Therefore the exhibited flat-array word-RAM program `STAGE3_SFS` executes the **complete iterative primitive-level `SOLVE_ROW_EXACT` body of Appendix B.2** once for `r = 16` and once for `r = 17` before the candidate loop (sharing one combined hard guard `dfs_pops < 4,096` with every pop bounded primitive-by-primitive in Appendix B.2 by `2,258 <= 4,096` ops, so total pre-loop setup + DFS + schedule solve + terminal `S3_FOUND`/`HALT` work is unconditionally `<= 2 * 256 + 4,096 * 4,096 + 29 + 161 = 16,777,918 < 2^25 = 33,554,432` ops; empirically `324` pops), draws `W[2]` uniformly across `Z/2^32` via `0`-gate `RAND`, solves `(W[1], W[0])` once, and then tests at most `2^42 = 4,398,046,511,104` uniform random `(W[3..7]) in (Z/2^32)^5` candidates drawn via `0`-gate `RAND` (`independent-uniform-random256`, full 32-bit domain on every word — containing the realized shipped pair `MP_351[2..7] = (0xac6246b3, 0x86b50b22, 0xe958b1fe, 0x255d831f, 0xef60aa41, 0x3370e523)` in its support, with zero `< 2^10` restriction; `2^42 * 2 = 2^43` literal `COMPRESS39` calls):
```text
00  ; Pre-loop setup: load Stage 2 winning tuple (A[10..15], E[10..15], W[12..15]) + on-fibre sample (a2_samp,a3_samp) -> W[8..11] in regs
01  LDI dfs_pops, 0                                            ; combined hard cap dfs_pops < 4,096 (<= 2^25 fixed overhead)
02  INLINE B.2 SOLVE_ROW_EXACT(r=16) -> W16 = G16              ; complete primitive body in App. B.2 (<= 9 conds/bit, <= 2 terms)
03  INLINE B.2 SOLVE_ROW_EXACT(r=17) -> W17 = W17PUB           ; complete primitive body in App. B.2 (<= 20 conds/bit, <= 2 terms)
04  RAND r_pre; AND W[2], r_pre, M32                           ; 0-gate RAND + 1 AND; solve W[1], W[0] from W17, W16 (28 ops); LDI cand, 0; LDI LIM3, 2^42
05  S3_LOOP:
06    RAND r_cand                                              ; 0-gate independent-uniform-random256 (full 32-bit domain on W[3..7])
07    ; Unpack W[3..7] from r_cand: W[3+q] = (r_cand >> (32*q)) & M32 (q=0..4) ; 4 SHR + 5 AND = 9 ops
08    ; Unrolled 14-step register-only INVERT_DOWNWARD (r = 13 down to 0, using App. B.1 S0/S1/CH/MAJ):
09    ;   per round r: S0(A[r+3]) [8] + MAJ [4] + ADD/AND [2] + SUB/AND t1 [2] + SUB/AND A[r] [2]
10    ;              + S1(E[r+3]) [8] + CH [4] + 4*(SUB+AND) E[r] [8] = 38 ops/round -> 14*38 = 532 ops
11    ;   CV[0..7] = (A[3],A[2],A[1],A[0],E[3],E[2],E[1],E[0]) (register moves, 0 gates; preserves A[4..19], E[8..19], W[8..17])
12    ; Build second block W2[0..15] = (W[i] + DL[i]) & M32    ; 16 ADD + 16 AND = 32 ops
13    COMPRESS39 H1[0..7], CV[0..7], W[0..15]                  ; 1 literal target compression (in target_compressions)
14    COMPRESS39 H2[0..7], CV[0..7], W2[0..15]                 ; 1 literal target compression (in target_compressions)
15    ; Compare 8 digest words H1[0..7] == H2[0..7]            ; 8 EQ + 7 AND = 15 ops
16    BNZ eq_all, S3_FOUND                                     ; 1 BNZ
17    ADD cand, cand, 1; LTU g, cand, LIM3; BNZ g, S3_LOOP     ; 3 ops (total/cand = 9+532+32+15+1+3 = 592 <= 1,024 ops)
18    HALT                                                     ; fail halt (1 op, covered by 2^25 fixed overhead)
19  S3_FOUND:
20    STORE CV[0..7], W[0..15], W2[0..15] -> ADV_OUT[0..39]    ; 40 ST * 4 = 160 ops (once on hit, covered by 2^25 overhead)
21    HALT                                                     ; 1 op (covered by 2^25 overhead); outputs equivalent SFS pair (CV*, MP*, M*)
```
Every loop iteration executes `592 <= 1,024` old-word-RAM primitives plus `1` `0`-gate `RAND` draw and `2` literal `COMPRESS39` calls, bounded by `cand < 2^42` (`LIM3 = 4,398,046,511,104`), and all pre-loop `SOLVE_ROW_EXACT` + schedule + terminal `S3_FOUND`/`HALT` work is unconditionally `<= 16,777,918 < 2^25 = 33,554,432` ops. Therefore total Stage 3 non-compression work is unconditionally `<= 2^42 * 1,024 + 2^25 = 4,503,599,660,924,928` old-word-RAM primitives (`program_enforced_limit`, `K = 6,375`), and total Stage 3 literal compressions are unconditionally `<= 2^42 * 2 = 2^43 = 8,796,093,022,208` (charged in `target_compressions`). The concrete shipped advice pair `(CV_351, MP_351, M_351)` is one realized output of this randomized generator (full 32-bit support on `W[2..7]`), and any colliding pair `(CV*, MP*, M*)` emitted by `STAGE3_SFS` yields the bit-for-bit identical `BA[4..19]`, `BE[8..19]`, `BW[8..17]`, `FIB = 0x008d17b4`, `K4_HD = 0`, and `K4_Q` table. At the step `18..38` free-start collision probability `~2^-36` established in `ePrint 2026/1120` (Table 10) and empirically reproduced in `76d8a279` Section 9 (`93` SFS pairs in `93 * 2^36 = 2^42.54` compressions), testing `2^42` uniform random candidates has failure probability `<= (1 - 2^-36)^(2^42) <= exp(-64) < 1.6e-28` (`> 99.999999%` success), and even at a `16x` worse rate (`2^-40`) fails with probability `<= exp(-4) < 0.0184` (`> 98.16%` success).

#### 2.2.4 Combined Preprocessing & One-Time Setup Total (`preprocessing_log2 = 54.24`)

Summing all one-time `K`-priced categories (`one_time_setup_K + offline_advice_stage1_dp_K + offline_advice_stage2_score_K + offline_advice_stage3_inv_K = 195,712,546,333,913,216` old-word-RAM primitives at `K = 6,375`) plus all one-time literal 39-step compressions (`2^43 + 1,224 * 280 * 4 + 4 = 2^43 + 1,370,884 = 8,796,094,393,092` at `N = 67,133`) gives `1,248,257,991,083,588,197,236` gates, i.e., `log2(1,248,257,991,083,588,197,236 / 59,073) = 54.230195 <= 54.24` canonical complete-hash equivalents (`preprocessing_log2 = 54.24` in `claim.json`; all included inside the total gate-ledger bound `B`).

## 3. Charged 256-Bit Gate-RAM Execution Model and Static-Array `BUILD_K4_Q` (`one_time_setup_K`)

### 3.0 Charged 256-Bit Gate-RAM Machine vs. Python Verification Harness

The charged attack and offline advice constructor execute on a standalone 256-bit gate-RAM machine (`gate-ram-256-supplied-address-oracle-v1`) equipped with `512` 256-bit architectural registers, a pre-provisioned static flat word-addressable RAM `MEM[0..32767]` (`2^20 = 1,048,576` bytes = `32,768` 256-bit words), compile-time ROM constant tables (`K[0..38]`, `IV`, `CV_PUB`, `M_PUB`, `MP_PUB`, `K4_CUBE`, `K4_GOOD`, `K4_DL`, `HIGHMASK`, `C_LOG16`, `FS_INIT`, `_K4LV`, `_K4META`, `_K4TM`, `BW_CONST`, `GCAP_WIN`, `GR_DEF`), and the `0`-gate `RAND` oracle (`independent-uniform-random256`). **The charged gate-RAM machine executes zero module imports, zero dynamic memory allocation, zero heap/GC, zero recursion, zero I/O, zero Python containers or list `append`/`pop` methods, and zero library calls.** Every RAM access `LD(base, i)` or `ST(base, i, v)` explicitly executes `1` `add-mod-2^256` (`ea = base + i`), `1` `unsigned-order256` (`i < cap`), `1` `conditional-branch256` (bounds trap), and `1` `0`-gate 256-bit word transfer (`4` primitives total).

The shipped file `experiments/r39joint_k4.py` is the executable host verification harness that emulates this flat-array gate-RAM machine in Python (`L2: import sys,random` supplies host CLI parsing, stdout formatting, and `RAND` oracle emulation; `serve()` and `k4_budget()` are test-harness helpers outside the charged gate-RAM execution path).

### 3.1 Complete Flat-Array Word-RAM Lowering `BUILD_K4_Q` (`one_time_setup_K` = `556,957,195,328` ops, `worst_case`, `K = 6,375`)

Before entering `WIN_LOOP` (Section 4.2), `BUILD_K4_Q` deterministically constructs the rule-generated unpruned `fix-~CUBE18` lookup table `K4_Q` (and zeroes Phase-W static RAM) inside the pre-provisioned `854,581` B (`834.55` KiB) Phase S static slice of `MEM[0..32767]` using strictly fixed-capacity 256-bit-word-aligned static arrays (1 array entry = 1 256-bit word = 32 B, zero sub-word RAM: `C_ARR[1792]` packing `(a3,E11,t16,C17K,kap)` in 160 bits, `KEY[1792]`, `RC[66]`, `NX[128]`, `CLS_STK[64]` packing `(b,bw,v)`, `V[256]` packing `(Kv,Tv,A7,E1)`, `PL[128]`, `F[3656]` [`3,632` active states across `i=0..31` + `24` at `i=32`], `OUT_NS[16]`, `OUT_P[16]`, `MM[3632]` packing `(tg:16,deg:2,ns0:12,x0:1,ns1:12,x1:1)` in 44 bits, `LF_STK[128]` packing `(i,s,v,p)`, `BMP[1024]`, `W_BLK[32]`, `K4_Q_HDR[128]`, `K4_Q_CS[1792]`, `K4_Q_BLK[300][20]`, all inside Phase S `854,581 B < 2^20 B`). For `id=351`, `BUILD_K4_Q` produces `K4_NG = 68` active kappa-groups, `K4_NC = 512` active classes (`<= 8`/group), `62,464` distinct 18-bit prefixes packed into `K4_NB = 280` 256-lane bit-sliced blocks (`103,620,408` valid `(a2, a3)` entries; `32,415,852` distinct `(a2, W10)` keys, mean multiplicity `3.1966`, RMS `4.1186`; exact per-F9-claw `K4_PASS = 733 + sum_{g in K4_Q} (110 + 401 * len(g[2])) = 120,493`). **Every helper called below (`EXPAND39`, `K4_CTUP`, `K4_ST`, `CTZ256`, `K4_ACC`, `K4_NEW`, `K4_TR`) is exhibited primitive-by-primitive in Appendix B.1.**

Complete numbered flat-array word-RAM program `BUILD_K4_Q` (every `LD`/`ST` explicitly includes `ADD+LTU+BNZ`, every sub-sum is exact, and every loop has a compile-time or program-enforced bound valid for ALL `1,224` Stage 2 tuples as well as `id=351`):
```text
S0  ; Static Phase-W RAM zeroing + constant derivation (exact sum 200,000 ops; +4 COMPRESS39 in target_compressions):
    FOR i = 0 .. 17999: ST(W_BASE, i, 0)                       ; 18,000 * 10 = 180,000 ops (ST=4 + loop=3 -> 7 <= 10)
    COPY CV/M/MP [160] + 2*B.1 EXPAND39 [2,162] + BA/BE/K4 scalar derive [< 300] <= 20,000 ops; 4 COMPRESS39 in target_compressions
S1  ; K4_CLS — static DP + depth-32 DFS (<=18 free bits in K4_CUBE) + 8-gap flat Shell sort (exact sum 1,434,436,096 ops):
    INIT RC[0..65], NX[0..127] (1,362 <= 2,048) + FOR b=31..0, bw, bt (128 * 64 = 8,192) = 10,240 ops
    ; Depth-32 DFS on packed CLS_STK[0..63]: 18 free levels + 14 forced -> <= 2^18/depth -> <= 33*2^18 = 8,650,752 pops
    PUSH (0,0,0); nc = 0; WHILE sp > 0:                        ; <= 8,650,752 * 128 = 1,107,296,256 ops (67 <= 128/pop)
      POP (b,bw,v); IF b == 32:                                ; <= 2^18 = 262,144 leaves * 128 = 33,554,432 ops (29 <= 128/leaf)
        compute w11, s0(w11+DL11)-s0(w11) (App. B.1); IF in K4_GOOD and nc < 1792:
          INLINE B.1 K4_CTUP(v-K4_C11) -> pack ST C_ARR[nc] (29 <= 128 ops); nc += 1 ; <= 1,792 * 128 = 229,376 ops
      ELSE: FOR bt in {0,1}: IF NX[b][bw][bt] >= 0: PUSH packed (b+1, nb, v|(bt<<b))
    FOR i = 0 .. nc-1: LD w,C_ARR[i]; ST KEY[i] = ((w>>128)<<32)|(w&M32) ; <= 1,792 * 24 = 43,008 ops (16 <= 24)
    FOR gap in (701,301,132,57,23,10,4,1):                     ; 8-gap Shell sort on packed KEY[i], C_ARR[i] (nc <= 1792)
      FOR i = gap .. nc-1:                                     ; outer sum (1792-g) = 13,107 * 128 = 1,677,696 ops (32 <= 128)
        WHILE j >= gap and KEY[j-gap] > tk: shift KEY, C_ARR   ; exact WC sum floor(i/g) = 2,278,321 * 128 = 291,625,088 ops (24 <= 128)
S2  ; K4_FE — 7 chunks of <=256 classes, inlined App. B.1 K4_ST with static OUT_NS[16],OUT_P[16] (exact sum 58,097,536 ops):
    FOR lo = 0, 256, 512, 768, 1024, 1280, 1536 (7 chunks, 8,299,648 ops/chunk):
      BUILD packed V[0..255] (256*64=16,384) + PL[b=0..31][t=0..3] over j=0..255 (427,008 <= 786,432) + INIT F[0..3655] (25,592 <= 58,496)
      FOR i = 31..0, s = 0..2, v = 0..(8<<len(_K4LV[s][i]))-1 (3,632 states total):
        FOR x in {0,1}:                                        ; App. B.1 K4_ST (463 <= 512 ops) + <=16 OUT merge (272 <= 384 ops) + ctrl <= 1,024
          INLINE B.1 K4_ST -> (nout<=16, OUT_NS, OUT_P); FOR q=0..nout-1: acc |= OUT_P[q] & F[i+1][s][OUT_NS[q]]
        ST F[i][s][v] = acc                                    ; 3,632 * 2 * 1,024 = 7,438,336 ops/chunk
S3  ; K4_LF — static packed MM[3632] + LF_STK[128] + BMP[1024] (exact sum 555,449,094,528 ops):
    ZERO BMP[0..1023], MM[0..3631]; ng = 0; nb = 0; tag = 0    ; (1,024 + 3,632) * 8 = 37,248 ops (7 <= 8/word)
    ; Structural bound (proved in App. B.1): for L=1, K4_ST emits <=1 transition per x in {0,1} -> deg <= 2!
    ; Thus EVERY d=18 DFS from <=3 roots executes <= 3*(2^19 - 1) < 1,572,864 pops (no active-class assumption!).
    FOR each class c in C_ARR[0..nc-1] (<= 1,792 classes, <= 128 groups):
      IF group changed and group nonempty: CALL S4_K4_FIN (guarded ng < 128, nb <= 300)
      tag += 1; DFS_d18 on packed LF_STK[128]:                 ; <= 1,792 * 1,572,864 * 192 = 541,165,879,296 ops (55 <= 192/pop)
        ON (MM[idx] & 0xFFFF) != tag: 2*B.1 K4_ST(L=1) + pack ST MM[idx] ; <= (1,792+128)*3,632*2,048 = 14,281,605,120 ops (<=1,000/miss)
        ON leaf i == 18: set bit p in static BMP[p>>8] |= 1<<(p&255) (12 ops, included in 192 ops/pop)
      IF first active class in group (<= 128 groups):          ; greedy first-live-child descent using exact F -> 33 <= 64 pops
        tag += 1; DFS_d32 until first i == 32 -> save sample   ; <= 128 * 64 * 192 = 1,572,864 ops
S4  ; K4_FIN — bitmap scan+clear via App. B.1 CTZ256 + K4_ACC + K4_NEW + K4_TR into K4_Q_BLK (exact sum 15,367,168 ops):
    ; Program-enforced capacity guards: ng < 128, nc <= 1,792, nb <= 300 (if nb == 300 with more prefixes: return ok_fit=0)
    FOR each flushed group (<= 128): FOR wi = 0..1023: LD x,BMP[wi]; ST BMP[wi],0 ; 128 * 1,024 * 32 = 4,194,304 ops (13 <= 32/word)
      WHILE word x != 0: lo = x & -x; x ^= lo; b = INLINE B.1 CTZ256(lo) [41 ops]; INLINE B.1 K4_ACC(W_BLK,j,v) [13 ops]; j += 1
        ; <= 300 * 256 = 76,800 emitted prefixes * (41+13+10=64 <= 128 ops) = 9,830,400 ops
        IF j == 256 (or group end): IF nb >= 300: RETURN (0,0); INLINE B.1 K4_TR + pack + K4_NEW [2,970 <= 4,352 ops]; nb += 1
        ; <= 300 blocks * 4,352 ops = 1,305,600 ops
      ST K4_Q_HDR[ng], K4_Q_CS[...]                            ; <= 128 * 64 + 1,792 * 16 = 36,864 ops
```
- **Exact provable worst-case sum (`one_time_setup_K` = `556,957,195,328` old-word-RAM primitives, `worst_case`, `K = 6,375`):** `S0 (200,000) + S1 (1,434,436,096) + S2 (58,097,536) + S3 (37,248 + 14,281,605,120 + 541,165,879,296 + 1,572,864 = 555,449,094,528) + S4 (4,194,304 + 9,830,400 + 1,305,600 + 36,864 = 15,367,168) = 556,957,195,328` primitives (every helper body exhibited primitive-by-primitive in Appendix B.1 with explicit `ADD+LTU+BNZ` load/store addressing; observed harness setup counter `K4_SETUP = 258,158,456 << 556,957,195,328`).

## 4. Pure-Primitive Program-Enforced Boolean-Gate Accounting (Zero `window_neutral_K`, Zero `exec()`, Full Load/Store Addressing)

The attack entry point (`experiments/r39joint_k4.py --attack`) reads the compile-time integer constant `BW_CONST = 9,770,571,140,656,445,521,920` (zero `math.log`, zero `math.ceil`, zero floating-point calls on the `--attack` or setup path), executes on the pre-provisioned static flat-array workspace `MEM[0..32767]` initialized by `BUILD_K4_Q` (`S0..S4`, zero per-window allocation, zero Python `dict`/`set`/`sorted()`, `check=False, measure=False`), and executes at most `BW = 9,770,571,140,656,445,521,920` independent unscreened `2^26` windows, halting immediately upon finding a two-block collision `(M0 || W1m, M0 || W2m)` stored in static `s.out_buf[0..7]` and verified by exact 39-step compression equality (`compress(cv, W1m) == compress(cv, W2m)` with `W1m != W2m`; appending the identical 64-byte FIPS 180-4 128-byte-length padding block gives an identical complete 39-step SHA-256 digest).

Inside each window `Attack.run_window()` (`win=1<<26, k4=True, gcap=GCAP_WIN`, **ZERO `m.ck()` calls**):
1. The counted machine `Mach` maintains **12 exact typed Boolean-gate counters `m.c[0..11]`** mapped 1-to-1 to `hashsmash-operation-gate-caps-v7.json` (`xor256`, `and256`, `or256`, `add-mod-2^256`, `subtract-mod-2^256`, `equal256`, `not-equal256`, `unsigned-order256`, `conditional-branch256`, `variable-logical-shift256`, `variable-rotate256`, and `target_compressions` `N = 67,133`), plus 7 zero-gate counters `m.z[0..6]` (`not256`, `fixed-shift256`, `fixed-rotate256`, `one-word-load256`, `one-word-store256`, `move256`/`load-immediate256`, `independent-uniform-random256`). There is NO `window_neutral_K` category and NO manual lump counter anywhere inside a window.
2. **Full load/store addressing, bounds, alignment, extraction, merge, and register-file coverage (`gate-ram-256-supplied-address-oracle-v1`):** Every RAM array (`tab`, `LA`, `qw`, `sav`, `rec`, `wh`, `fs`, `s2_sv`, `k4_tab`, `k4_bmp`, `K4_Q` block planes `P_`, `out_buf`) is 256-bit-word-aligned and accessed via `m.ld(arr, i)` and `m.st(arr, i, v)`. Every call to `m.ld` or `m.st` explicitly charges `1` `add-mod-2^256` (`m.c[3] += 1`, effective word address `ea = base + i`), `1` `unsigned-order256` (`m.c[7] += 1`, bounds check `i < arr_words`), and `1` `conditional-branch256` (`m.c[8] += 1`, bounds-trap branch) BEFORE invoking the `0`-gate supplied-address 256-bit word oracle (`m.z[3]`/`m.z[4]`). In addition, all non-`m.ld` constant-table metadata reads inside `k4q` (`K4_Q[gi]` group headers + packed `cs` word `2 * 68 * 944 = 128,384`, `B[bi]` block descriptors `2 * 280 * 944 = 528,640`, `cs[ci]`/`cs[bi2]` class lookups `<= floor(GCAP_WIN[4]/60) = 102,500` because every `ci`/`bi2` iteration calls `m_k4_words` executing exactly `60` `s32` subtractions in `m.c[4]`, plus `12` `FS_INIT`/`HIGHMASK` reads = `759,536` loads/window) are separately charged `1` `add-mod-2^256` + `1` `unsigned-order256` + `1` `conditional-branch256` in `window_meta_addr_*`, and all periodic guard-stride checks (`window_setup` L329 `(i & 2047) == 0` `15,520` iters + `k4d` L1039 `(step & 63) == 63` `<= GCAP_WIN[9] = 2,850,000` iters because every `step` calls `m.srv` at L1041 -> `2,865,520` checks/window) are separately charged `1` `and256` + `1` `equal256` + `1` `conditional-branch256` in `window_stride_*`. Every sub-word extraction, alignment, masking, and merge is executed via explicit `m.sl`/`m.sr`/`m.slv`/`m.srv`/`m.rlv`/`m.rrv`/`m.a`/`m.r`/`m.x` primitives in `m.c[0..10]`. Bank selection between architectural register banks `R[0..31]` and `R[32..63]` charges `m.jeq(base, 0)` (`1` `equal256` + `1` `conditional-branch256`). All `512` architectural 256-bit registers (`R[0..64]` `65` + `c5p[0..159]` `160` + strictly non-overlapping scratch overlay `ss[0..223]` vs `k4_WB[18]+k4_RB[32]+k4_y[32]+k4_A[12]+k4_E[16]+k4_W[16]+k4_W2[16] = 142` [`224`] + `m0[16]+cv[8]+c[6]+scalars[33]` `63` = `512`, budgeted at `16,384` B in Section 5) use compile-time fixed register IDs across unrolled constant-range loops.
3. **Static zero-`exec()` walk circuit (`static_step`):** Every walk step in `iter1` and `stage2` executes the fixed, data-oblivious, zero-branch straight-line Boolean circuit `static_step` over `R[src..src+31]` and the `160` per-window broadcast constant planes `c5p` (computed in `window_setup` via `m_consts` and `m_prep_planes` through `Mach` primitives). `static_step` executes `1` bank-dispatch `m.jeq(src, 0)` plus **exactly `625` `xor256` + `401` `and256` + `190` `or256` + `65` `not256`** per 256-lane step — verified bit-exact against scalar `fstep` on all 256 lanes AND exact gate-by-gate via `static_step(..., mc=am)` in `r39-transplant-claw` trial 0 (`static_step_ok = 1`). All dynamic code generation (`exec()`), register allocation (`allocate()`), kernel retries, and CV screening (`k4_scr`) are deleted.
4. **Pure-`Mach` `window_setup`, `k4d`, `k4q`, `m_k4_words`, and exact big-endian two-message output recovery:** `window_setup` draws `2` uniform random 256-bit words (`m.rndw(2)` -> `independent-uniform-random256 = 0`), unpacks `M0[0..15]` in exact FIPS 180-4 big-endian word order (`m.sr(r0, 32*(7-j))` and `m.sr(r1, 32*(7-j))` via `16` `m.sr` + `16` `m.a`), stores `M0` into `s.out_buf[0..1]` via `2` `m.st`, runs `1` literal 39-step compression `cv = compress(IV, s.m0)` (`m.ch(1)`), runs `m_consts` + `m_prep_planes`, and zeroes all per-window static buffers (`tab`, `qw`, `rec`, `wh`, `k4_bmp`) and initializes `fs`, `R[0..31]`, and `LA[0..255]` via explicit counted `m.st`/`m.ad`/`m.jge` loops (guarded by `s.cap('g0')` every `2,048` words). Deduplication `k4d` uses fixed static open-addressing arrays `k4_tab[0..511]` + `k4_bmp[0..7]` executed 100% through `Mach` (`s.cap('g12')` every 64 probes). `k4q` executes `k4x`, bit-sliced `W17`, `find_lane`, 32-bit `x` extraction, `m_k4_words`, `m_expand18`, `m_inF`, `m_k4_second`, `m.ch(2)` compression verification, and — on a winning collision — **explicitly packs and stores both colliding 128-byte big-endian messages `(M0 || W1m, M0 || W2m)` into static `s.out_buf[0..7]` in exact MSB-first FIPS 180-4 word order (`m.sl(..., 32*(7-q))` via `32` `m.sl`/`m.r` + `2` `m.ld(s.out_buf, 0..1)` + `6` `m.st(s.out_buf, 2..7)`)**, matching `%064x` hex emission byte-for-byte (round-trip self-verified in `r39-transplant-claw` trial 0), sets `s.success = 1`, and returns to `HALT`.
5. **All fixed shifts/rotates AST-verified:** All `102` call sites of `m.sl`/`m.sr`/`m.rl`/`m.rr` use compile-time integer constants (`0` runtime-variable shift arguments); all runtime-variable shifts/rotates go through `m.slv`/`m.srv` (`6,137` gates) or `m.rlv`/`m.rrv` (`6,144` gates).
6. **Unconditional program-enforced 12-category limits (`GCAP_WIN`):** `GLIM[i] = GCAP_WIN[i] - GR_DEF[1][i]` is precomputed once before the loop. Every call to `s.cap(k)` charges its own `12` `unsigned-order256` (`m.c[7] += 12`) and `12` `conditional-branch256` (`m.c[8] += 12`) and raises `CapStop` whenever `m.c[i] > GLIM[i]` for any `i in 0..11`. Provable worst-case inter-guard bounds across every possible execution path — `k4q` (`g11`, 0 early exits across all `280` blocks + `5,040` `m.ld`: `<= 52,000` xor, `35,000` and, `20,000` or, `6,500` add, `3,000` sub, `100` eq, `3,200` ne, `6,500` ord, `9,000` br, `100` vsh, `100` vrot, `0` H), `window_setup` (`g0`, 2,048-word zeroing stride: `<= 4,096` add/ord/br), `iter1` (`g8`, 16-step stride: `<= 10,000` xor, `6,416` and, `3,040` or), `cutscan` (`g2l`, 1 lane/guard: `<= 150`/cat), `k4d` (`g12`, 64-probe stride: `<= 1,500`/cat), `g15` mate check (`<= 2` H) — are strictly within `GR_DEF[1] = (55000, 38000, 22000, 10000, 4000, 2000, 4000, 10000, 12000, 600, 600, 3)` (observed max across 16 calibration windows: `[39476, 25674, 13557, 5463, 2340, 53, 896, 5390, 6286, 53, 36, 2]`). Therefore **every halt path** of `run_window()` (normal exit, winning collision, or `CapStop`) satisfies `m.c[i] <= GCAP_WIN[i]` for all `i in 0..11`.

### 4.1 Per-Window Program-Enforced Limits (`GCAP_WIN`) and Total Multi-Window Bounds

With `BW = 9,770,571,140,656,445,521,920` windows (`count_basis: program_enforced_limit`), every executed window obeys `m.c[i] <= GCAP_WIN[i]` on all halt paths:

- Category `window_xor256` (`old_word_ram_primitive_caps` / `xor256` = `256` gates): per-window limit `410,000,000`; total count `BW * 410,000,000` (`program_enforced_limit`).
- Category `window_and256` (`old_word_ram_primitive_caps` / `and256` = `256` gates): per-window limit `295,000,000`; total count `BW * 295,000,000` (`program_enforced_limit`).
- Category `window_or256` (`old_word_ram_primitive_caps` / `or256` = `256` gates): per-window limit `145,000,000`; total count `BW * 145,000,000` (`program_enforced_limit`).
- Category `window_add256` (`old_word_ram_primitive_caps` / `add-mod-2^256` = `1,274` gates): per-window limit `17,500,000`; total count `BW * 17,500,000` (`program_enforced_limit`).
- Category `window_sub256` (`old_word_ram_primitive_caps` / `subtract-mod-2^256` = `1,274` gates): per-window limit `6,150,000`; total count `BW * 6,150,000` (`program_enforced_limit`).
- Category `window_eq256` (`old_word_ram_primitive_caps` / `equal256` = `511` gates): per-window limit `5,450,000`; total count `BW * 5,450,000` (`program_enforced_limit`).
- Category `window_ne256` (`old_word_ram_primitive_caps` / `not-equal256` = `511` gates): per-window limit `11,000,000`; total count `BW * 11,000,000` (`program_enforced_limit`).
- Category `window_ord256` (`old_word_ram_primitive_caps` / `unsigned-order256` = `1,021` gates): per-window limit `31,500,000`; total count `BW * 31,500,000` (`program_enforced_limit`).
- Category `window_br256` (`old_word_ram_primitive_caps` / `conditional-branch256` = `1,532` gates): per-window limit `44,200,000`; total count `BW * 44,200,000` (`program_enforced_limit`).
- Category `window_vsh256` (`old_word_ram_primitive_caps` / `variable-logical-shift256` = `6,137` gates): per-window limit `2,850,000`; total count `BW * 2,850,000` (`program_enforced_limit`).
- Category `window_vrot256` (`old_word_ram_primitive_caps` / `variable-rotate256` = `6,144` gates): per-window limit `8,950,000`; total count `BW * 8,950,000` (`program_enforced_limit`).
- Target compressions inside windows (`target_compressions`, `N = 67,133` gates): per-window limit `64`; total window count `BW * 64` (`program_enforced_limit`).

Sum of per-window `GCAP_WIN` gates: `428,495,496,512` gates (`7,253,660.67 = 2^22.7903` canonical complete-hash equivalents per window).

### 4.2 Exact Auxiliary Table-Addressing, Stride-Check, Outer Loop, `m.rst()`, Final `HALT`, Import Setup, and Offline Advice Totals

Exact outer-loop + per-window `m.rst()` word-RAM program (`experiments/r39joint_k4.py --attack`, zero dynamic allocation, zero `math.log`, zero `all()`/`getattr()`, operating in pre-provisioned static `MEM[0..32767]` initialized by `BUILD_K4_Q` before line 00):
```text
00  LDI w, 0                      ; load-immediate256 (0 gates)
01  WIN_LOOP:
02    UNROLLED m.rst() + success=0; 21 RAM word stores (21 add, 21 ord, 21 br + 21 0-gate stores)
03    CALL run_window             ; all setup/walk/stage2/k4d/k4q/recovery ops <= GCAP_WIN[0..11] + meta_addr + stride
04    ADD w, w, 1                 ; 1 add-mod-2^256
05    EQ  q, success, 1           ; 1 equal256
06    BNZ q, FOUND                ; 1 conditional-branch256
07    LTU g, w, BW_CONST          ; 1 unsigned-order256
08    BNZ g, WIN_LOOP             ; 1 conditional-branch256
09    HALT                        ; fail halt (1 conditional-branch256, at most once)
10  FOUND: HALT                   ; collision halt: M1=out_buf[0..3], M2=out_buf[4..7] (1 conditional-branch256)
```

- Category `window_meta_addr_add256` (`old_word_ram_primitive_caps` / `add-mod-2^256` = `1,274` gates, `program_enforced_limit`): effective-address additions for all `759,536` non-`m.ld` constant-table metadata reads per window (`K4_Q[gi]` `2*68*944=128,384` + `B[bi]` `2*280*944=528,640` + `cs[ci]`/`cs[bi2]` `<= floor(6,150,000/60)=102,500` + `FS_INIT`/`HIGHMASK` `12`), total `BW * 759,536`.
- Category `window_meta_addr_ord256` (`old_word_ram_primitive_caps` / `unsigned-order256` = `1,021` gates, `program_enforced_limit`): bounds comparisons for all `759,536` constant-table metadata reads per window, total `BW * 759,536`.
- Category `window_meta_addr_br256` (`old_word_ram_primitive_caps` / `conditional-branch256` = `1,532` gates, `program_enforced_limit`): bounds-trap branches for all `759,536` constant-table metadata reads per window, total `BW * 759,536`.
- Category `window_stride_and256` (`old_word_ram_primitive_caps` / `and256` = `256` gates, `program_enforced_limit`): periodic cap-stride bitmask tests `(i & 2047) == 0` (`15,520`) + `k4d` `(step & 63) == 63` (`<= GCAP_WIN[9] = 2,850,000`), total `BW * 2,865,520`.
- Category `window_stride_eq256` (`old_word_ram_primitive_caps` / `equal256` = `511` gates, `program_enforced_limit`): periodic cap-stride equality checks (`2,865,520`/window), total `BW * 2,865,520`.
- Category `window_stride_br256` (`old_word_ram_primitive_caps` / `conditional-branch256` = `1,532` gates, `program_enforced_limit`): periodic cap-stride conditional branches (`2,865,520`/window), total `BW * 2,865,520`.
- Category `outer_loop_add256` (`old_word_ram_primitive_caps` / `add-mod-2^256` = `1,274` gates, `program_enforced_limit`): `22` additions per window (`21` `m.rst()`/`success=0` RAM store addresses at line 02 + `1` `ADD w, w, 1` at line 04), total `BW * 22`.
- Category `outer_loop_eq256` (`old_word_ram_primitive_caps` / `equal256` = `511` gates, `program_enforced_limit`): `1` equality comparison per window (line 05), total `BW * 1`.
- Category `outer_loop_ord256` (`old_word_ram_primitive_caps` / `unsigned-order256` = `1,021` gates, `program_enforced_limit`): `22` unsigned-order comparisons per window (`21` `m.rst()` bounds checks at line 02 + `1` `LTU g, w, BW_CONST` at line 07), total `BW * 22`.
- Category `outer_loop_br256` (`old_word_ram_primitive_caps` / `conditional-branch256` = `1,532` gates, `program_enforced_limit`): `23` conditional branches per window (`21` `m.rst()` bounds traps at line 02 + `2` `BNZ` at lines 06, 08), total `BW * 23`.
- Category `final_halt` (`old_word_ram_primitive_caps` / `conditional-branch256` = `1,532` gates, `exact`): the single `HALT` instruction executed per run (line 09 or 10), total `1`.
- Category `one_time_setup_K` (`neutral_caps` / `K` = `6,375` gates, `worst_case`): exact provable worst-case bound over the exhibited flat-array word-RAM `BUILD_K4_Q` + Phase-W static RAM zeroing (`S0..S4`, Section 3.1 & Appendix B.1; zero imports, zero dynamic allocation), total `556,957,195,328` old-word-RAM primitives (`3,550,602,120,216,000` gates).
- Category `offline_advice_stage1_dp_K` (`neutral_caps` / `K` = `6,375` gates, `program_enforced_limit`): Stage 1 exhibited flat-array 4-stage bit-serial DP `STAGE1_ENUM` with hard budget guard `s1_ops < 2^47 - 4,096` and complete primitive-level bodies (Section 2.2.1 & Appendix B.3; max unguarded block `2,262 <= 3,072 < 4,096`; verified all `1,224 / 1,224` exact tuples complete in `< 2.0e13` ops with early exit and `< 1.12e14 < 0.80 * 2^47` ops even without early exit), total `140,737,488,355,328` (`2^47`) old-word-RAM primitives.
- Category `offline_advice_stage2_score_K` (`neutral_caps` / `K` = `6,375` gates, `worst_case`): Stage 2 exhibited flat-array driver `STAGE2_SCORE` deriving `K4_GOOD`, `FIB`, `K4_CUBE`, subcube center, and winning tuple `id=351` across up to `1,224` tuples (`B.4.1` `2^24` Good/active scan + `B.4.2` greedy fibre + `B.4.3` `<= 280` subcubes via `BUILD_K4_Q + K4_COUNT`, Section 2.2.2 & Appendix B.4), total `1,224 * 156,101,023,061,632 + 64 = 191,067,652,227,437,632` old-word-RAM primitives.
- Category `offline_advice_stage3_inv_K` (`neutral_caps` / `K` = `6,375` gates, `program_enforced_limit`): Stage 3 exhibited flat-array `STAGE3_SFS` driver (iterative `SOLVE_ROW_EXACT` of Appendix B.2 + terminal `FOUND`/`HALT` `<= 2^25` + `2^42` uniform `RAND` `W[3..7]` candidates x `592 <= 1,024` ops/cand, Section 2.2.3), total `2^42 * 1,024 + 2^25 = 4,503,599,660,924,928` old-word-RAM primitives.
- Total literal 39-step target compressions (`target_compressions`, `N = 67,133` gates): `BW * 64 + 2^43 + 1,224 * 280 * 4 + 4` (per-window `m.c[11] <= 64` + Stage 3 offline SFS search `2^42 * 2 = 2^43` + Stage 2 repeated `BUILD_K4_Q` `S0` trajectories `1,224 * 280 * 4 = 1,370,880` + `4` one-time setup `BUILD_K4_Q` `S0` trajectories).
- Zero-gate primitives (`not256`, `fixed-shift256`, `fixed-rotate256`, `one-word-load256`, `one-word-store256`, `move256`, `load-immediate256`, `independent-uniform-random256`): tracked in `m.z[0..6]` and priced at `0` gates under `old_word_ram_primitive_caps` (with every RAM load/store preceded by charged `add-mod-2^256` + `unsigned-order256` + `conditional-branch256` addressing/bounds).

## 5. Self-Contained Itemized Memory Audit (`<= 2^20` Bytes, Phase-by-Phase)

Because dynamic kernel generation (`Phase G`) is eliminated, execution proceeds in only two strictly sequential non-overlapping phases inside static `MEM[0..32767]`: **Phase S** (one-time rule-table build `BUILD_K4_Q`, whose temporary automaton/bitmap slices are overwritten in-place by Phase W) and **Phase W** (all per-window static buffers reused in-place across windows). Every walk-phase component is itemized below (exact sum `1,009,557` B; actual spare `39,019` B below `2^20 = 1,048,576` B; assertion `32 * (table_words() + P.QCAP//4 + 1 + 18 * K4_NB) + 356,797 = 1,043,421 <= 2^20`, leaving `5,155` B spare even above the `30,000` B headroom buffer):

| Component | Bytes | Phase(s) | Notes |
| --- | ---: | --- | --- |
| Advice constants (`CV_351`, `M_351`, `MP_351`, `K4_CUBE`, `K4_GOOD`) | `172` | S W | `160` B SFS pair + `12` B rule masks |
| Walk constants and fixed scalars (`K[0..38]`, `HIGHMASK`, `C_LOG16`, `FS_INIT`) | `4,096` | S W | Compile-time constant tables |
| Free-slot stack (`fs`, `4` x `32` B) | `128` | W | Stage-2 free-slot indices |
| Bit-sliced lane array (`LA`, `256` x `32` B) | `8,192` | W | 256-lane walk state metadata |
| Walk + `static_step` instructions (`4,111` x `36` B) | `147,996` | S W | Static 2-bank `static_step` (`2,562` ins) + walk + stage-2 code |
| Stage-2 saved state scalars (`s2_sv`, `6` x `32` B) | `192` | W | Static 6-word stage-2 save buffer |
| Stage-2 queue + scratch (`qw`, `897` x `32` B) | `28,704` | W | `P.QCAP//4 + 1` |
| Pair records (`rec`, `32` x `32` B) | `1,024` | W | Active stage-2 collision-pair records |
| Architectural 256-bit register file (`512` x `32` B) | `16,384` | S W | Bank `R[0..64]`, `c5p[0..159]`, `ss[0..223]`, `k4` scratch regs |
| Stage-1 save area (`sav`, `32` x `32` B) | `1,024` | W | Saved stage-1 registers during stage-2 |
| Distinguished-point walk table (`tab`, `15,520` x `32` B) | `496,640` | W | `99,328` 40-bit slots (`table_words()`) |
| Timing wheel (`wh`, `128` x `32` B) | `4,096` | W | Stage-2 launch timing wheel |
| `K4_Q` prefix planes (`280` blocks x `18` x `32` B) | `161,280` | S W | `-11,520` B vs PR #1809's `300` blocks |
| `K4_Q` precomputed masks `nm` (`280` x `32` B) + `68` group headers / `512` class words | `13,344` | S W | `8,960` B masks + `4,384` B headers/classes |
| `W17` pass register save area (`104` x `32` B) | `3,328` | W | Live during `k4q` evaluation |
| Hit-path word buffers (`k4_A`, `k4_E`, `k4_W`, `k4_W2`, compress scratch) | `2,048` | W | Static 39-step compression word arrays |
| Static two-message output buffer (`out_buf`, `8` x `32` B) + `m0` (`64` B) | `320` | W | Holds `(M0 || W1m)` and `(M0 || W2m)` on collision |
| Static `k4d` dedupe table (`k4_tab`, `512` x `32` B) + bitmap (`k4_bmp`, `8` x `32` B) | `16,640` | W | Fixed 2,048-slot open-addressing table for `<= 944` F9 claws |
| `Attack` scalar state + `Mach.c[12]`/`GCAP_WIN`/`GLIM`/`GR_DEF` counters | `5,608` | S W | Static loop/cap counters |
| Module-level resident lookup tables (`_K4LV`, `_K4TM`, `_K4META`, `_C1617`) | `3,697` | S W | Read-only constant tables |
| `k4` + `k4d` + `cap()` + outer-loop instructions (`2,629` x `36` B) | `94,644` | S W | Static `k4q`, `k4d`, `m_k4_words`, `cap`, outer-loop code |
| **Phase W exact itemized sum (all live walk + transient buffers)** | **`1,009,557`** | **W** | `985.90 KiB` (`39,019` B below `2^20`) |
| **Phase W + `30,000` B explicit headroom buffer** | **`1,039,557`** | **W** | `1,015.20 KiB` (`9,019` B below `2^20`) |
| **Static memory assertion bound (`356,797` fixed constant)** | **`1,043,421`** | **W** | `1,018.97 KiB <= 1,048,576 = 2^20` (`memory_log2_bytes = 20`) |

Non-overlapping setup & offline phases (ALL 100% 256-bit word-aligned at `32` B/word with zero sub-word RAM, and ALL strictly below Phase W and `< 2^20 = 1,048,576` B even with all `447,221` B resident `S W` tables/code + `64,960` B offline code/ROM [`BY_BIT[1280]` `40,960` B + `STAGE1/2A/2B/3/K4_COUNT` instructions `<= 24,000` B] loaded simultaneously):
- **Phase O1 (`STAGE1_ENUM`):** resident `S W` (`447,221` B) + offline code/ROM (`64,960` B) + packed 1-word-per-tuple `TUP_OUT[1224]` (`39,168` B) + packed 8x32-bit/word `E11_BUF[2048]` (`65,536` B) + static DP tables & depth-65 stacks (`4,347` words = `139,104` B) = **`755,989` B (`738.27 KiB`, `292,587` B below `2^20`)**.
- **Phase O2A (`STAGE2` rule & fibre derivation `B.4.1` + `B.4.2`):** resident `S W` (`447,221` B) + offline code/ROM (`64,960` B) + packed `TUP_OUT[1224]` (`39,168` B) + packed `VA_DP[8192]` (`262,144` B, 160 bits/word) + `RC[66]+NX[128]` (`6,208` B) = **`819,701` B (`800.49 KiB`, `228,875` B below `2^20`)**.
- **Phase O2B (`STAGE2` subcube selection `B.4.3` calling `BUILD_K4_Q + K4_COUNT` in-place while retaining `TUP_OUT[1224]`):** resident `S W` (`447,221` B) + offline code/ROM (`64,960` B) + packed `TUP_OUT[1224]` (`39,168` B) + full Phase S scratch (`407,360` B) + `DP_CUR[128]+DP_NXT[128]` (`8,192` B) = **`966,901` B (`944.24 KiB`, `81,675` B below `2^20`)**.
- **Phase O3 (`STAGE3_SFS`):** resident `S W` (`447,221` B) + offline code/ROM (`64,960` B) + packed `TUP_OUT[1224]` (`39,168` B) + `DW[64]+DB[64]+ADV_OUT[40]` (`5,376` B) = **`556,725` B (`543.68 KiB`, `491,851` B below `2^20`)**.
- **Phase S (online one-time `BUILD_K4_Q`):** resident `S W` (`447,221` B) + Phase S scratch (`407,360` B) = **`854,581` B (`834.55 KiB`, `193,995` B below `2^20`)**, reusing those `407,360` B scratch slices in-place when Phase W activates the `496,640` B walk table. Thus `max(O1, O2A, O2B, O3, S, W) = 1,009,557 B <= 1,043,421 B <= 2^20 B` (`memory_log2_bytes = 20`). Random words come from the model randomness oracle (`0` B state).

## 6. Success Probability (`>= 0.39`) and Second-Order Bonferroni Derivation

In our predeclared `n = 512` full `2^26` unscreened-window panel (`seeds 920000..920511`, disjoint from the 16-window `919000..919015` calibration set, `GCAP_WIN` frozen prior to execution; complete audit in Appendix A), `512 / 512` (`100.00%`) windows completed uncapped with exact `k4T = 944` distinct evaluated F9 claws (`f9_raw` min `1294`, mean `1460.91`, max `1611`), while `0` windows hit `GCAP_WIN` early (`512 / 512 = 100.00%` uncapped) (mean retained fraction `1.00000`). We conservatively credit `K4_F9_WIN = 940.0` distinct F9 claws per uncapped window (and `0` claws on any capped window) and set `R_LB = 0.991045`, the exact distribution-free one-sided 99% Clopper-Pearson binomial lower confidence bound on `512 / 512` (`0.99104586`, floored to 6 decimals).

Across `448` real unscreened F9 claws (`16` claws x `28` disjoint unscreened windows `seeds 921000..921027` = `46,421,942,784` exact `F8` evaluations over all `103,620,408` listed entries, cross-checked bit-exact against `r39joint_k4.k4_words()`, JSON `sha256 = 29ee23c1a09ee643...`), the measured mean number of `F8`-passing listed entries per F9 claw is `7,298,948.05` (theory `9/128 * 103,620,408 = 7,285,809.94`, ratio `1.001803`), with 28-window batch standard error `41,957.20`. The one-sided `99.5%` Student-t (`df = 27`, `t = 2.770683`) lower confidence bound is `7,182,697.95`; we round conservatively downward to `K4_EN_F9_LB = 7,182,690.0`.

Across all `14` official-sandbox tail-and-mate runs (`r39-mate-01..14`, `python:3.12-slim --cpus=1 --memory=128m`, `983,040` SMC-carrier trials/run = `13,762,560` total trials, `1,816` independently recompressed 39-step SHA-256 collisions), the pooled linear mean is `2^-74.5378`, the one-sided `99%` Student-t (`df = 13`, `t = 2.65031`) LCB is `2^-74.6392`, and the one-sided **`99.9%` Student-t (`df = 13`, `t = 3.85198`) lower confidence bound** is `2^-74.687691`. Unlike empirical-mean pricing, we price `H2-entries` directly at this conservative **`99.9%` Student-t LCB `p_tail = 2^-74.6877`** (rounded conservatively downward from `-74.687691`):

| Run | Verified hits | F8 mates | Through row 19 | `xa20` | `log2_carrier` | Per-run `log2(p_i)` | `digest48` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `r39-mate-01` | `126` | `31` | `0` | `0` | `-61.6767` | `-74.6063` | `e76d34c44d44` |
| `r39-mate-02` | `125` | `34` | `0` | `0` | `-61.6024` | `-74.5435` | `54b9c4f35c29` |
| `r39-mate-03` | `117` | `33` | `0` | `0` | `-61.5544` | `-74.5909` | `cb1e87db9605` |
| `r39-mate-04` | `137` | `35` | `0` | `0` | `-61.6048` | `-74.4137` | `df9b8a1dda52` |
| `r39-mate-05` | `140` | `35` | `0` | `0` | `-61.7216` | `-74.4992` | `2735d8775f17` |
| `r39-mate-06` | `133` | `28` | `0` | `0` | `-61.7176` | `-74.5692` | `f0a3d2fc09f3` |
| `r39-mate-07` | `130` | `36` | `0` | `0` | `-61.7604` | `-74.6449` | `860935670cc0` |
| `r39-mate-08` | `129` | `37` | `0` | `0` | `-61.5171` | `-74.4128` | `9d7405a11777` |
| `r39-mate-09` | `113` | `27` | `0` | `0` | `-61.6186` | `-74.7053` | `4100c1ed5d06` |
| `r39-mate-10` | `153` | `46` | `0` | `0` | `-61.5604` | `-74.2099` | `68ba83bfc300` |
| `r39-mate-11` | `124` | `36` | `0` | `0` | `-61.7524` | `-74.7051` | `e8ba3794a855` |
| `r39-mate-12` | `132` | `43` | `0` | `0` | `-61.7012` | `-74.5637` | `6a2074a60c17` |
| `r39-mate-13` | `124` | `26` | `0` | `0` | `-61.6764` | `-74.6291` | `5830c13ef858` |
| `r39-mate-14` | `133` | `36` | `0` | `0` | `-61.6641` | `-74.5157` | `49e460964199` |

- **SMC multilevel-splitting diagnostics, variance decomposition, and supplementary exceedance check (supporting `H-SMC-t-validity`):** All `14` runs (`r39-mate-01..14`) use a pre-specified fixed replicate count inherited verbatim from accepted `d3a46ae6` / `76d8a279` (zero adaptive stopping rule, zero multiple-testing selection, independent seeds per run). Each run executes sequential multilevel splitting (`NP = 240` particles) to estimate the uniform carrier measure (`log2_carrier` in `[-61.7604, -61.5171]`, total spread only `0.2433` bits, carrier CV `5.35%` — zero unbounded importance weights; unbiased under the Del Moral Feynman-Kac multilevel-splitting identity), followed by `983,040` unweighted uniform trials (`480` batches x `2,048` lanes, `113..153` independently recompressed 39-step SHA-256 collisions per run). Across the `14` independent replicates: linear CV is `9.59%` (`SE/mean = 2.56%`), **`84.1%` of total replicate variance is ordinary within-run binomial hit-count variance** and only `15.9%` is SMC carrier variance; sample skewness is `+1.192` with excess kurtosis `+0.979` (reported strictly as finite-sample shape diagnostics rather than a proof of Student-t coverage). As a supplementary exceedance/median check, `12 / 14` replicates exceed `2^-74.6877` (median `2^-74.5665`, sign-test `p = 0.00647` on the median threshold, not a distribution-free mean bound), and even pricing directly at the empirical minimum across all `14` runs (`2^-74.7053`) adds only `+0.0176` bits (still `> 3.18` bits below `#1` `99.0725`).

### 6.1 Second-Order Bonferroni Divisor (`K4_DIV = 1 - 0.0120 = 0.988`)

Following Proposition 3 of `arXiv:2611.38903` and `76d8a279`, we lower-bound the union collision probability over all key hits in a window via second-order Bonferroni with divisor `1 - delta`:
1. **Same-key mate row-18--19 overlap (`H7-mate-row19` / `H-W3-uniform`):** Exhaustive `2^32` enumeration over all `W18` and all `62` unique mate offsets `d = b3 - a3` (`38` nonzero) of the `id=351` list gives `|P| = 65,536`, `|P - P \ {0}| = 9,427,274`, and `max_d |B_d| = 131,072` (`sum |B_d| = 1,581,216`). Since every key has at most `7` other mates in its `<= 8`-class group, `eps <= 7 * 131,072 / 2^32 = 2.13623e-4`, so `eps / 2 <= 0.0001068`. Empirically, `0 / 483` `F8`-passing mates across `r39-mate-01..14` passed row 19 (`through19 = 0`).
2. **Within-claw equal-`G` co-hit (`H5-group-independence`):** Measured over all `32,415,852` distinct keys across `1,024` independent random `w` (`3.319e10` key-`w` pairs): `N=1` in `255,331,210`, `N=2` in `1,013,223`, `N=3` in `2,988`, `N=4` in `10`, and `N >= 5` in `0` cases (`maxN = 4`). This gives `E[min(N, 4)] = 7.75345e-3`, conservatively priced as `pi_bar / 2 = 0.003900`. Leaving out clusters of size `N >= 5` (`0 / 1,024`) incurs a 99% upper bound `P(N >= 5) <= -ln(0.01) / 1024 = 0.004497`, conservatively priced as `0.004500`.
3. **Cross-claw pair term (`H-cross-claw`):** Across `r39-mate-01..14`, `0 / 58,112` virtual other-claw trials (`arm A`) and `0 / 58,112` random-CV controls (`arm U`) passed row 19 (`xa20 = 0`, `xu20 = 0`), giving one-sided 99% per-key upper bound `8 * 4.605 / 58,112 * (1 + 2.14e-4) = 2^-10.62 <= eps_key = 2^-8`. Even conservatively upper-bounding the expected number of other-claw hits in the same window by all `7,285,810` entries (`E_other <= 943 * 7,285,810 / 2^32 = 1.600`), the cross-claw pair term is at most `0.5 * 1.600 * (2^-8 * 1.000214 + 1 / 7,285,810) = 0.003125` (with actual distinct keys `~2.28M`, it is `0.000978`).
4. **Stop-selection margin:** `+0.000100` (identical to `76d8a279`).

Summing all four conservative bounds yields `delta <= 0.0001068 + 0.003900 + 0.004500 + 0.003125 + 0.000100 = 0.011732 < 0.0120`, validating `K4_DIV = 1 - 0.0120 = 0.988`.

### 6.2 Exact Window Budget (`BW`)

To achieve overall success probability `1 - exp(-lam_eff) >= 0.39` across independent unscreened windows under all three conservative lower confidence bounds (`R_LB = 0.991045`, `K4_EN_F9_LB = 7,182,690.0`, and `p_tail = 2^-74.6877`):
- `lam = (-ln(1 - 0.39) + 2^-40) / 0.988 = 0.5002999209...`
- Uncapped windows required: `B_unc = lam / (940.0 * 7,182,690.0 * 2^-32 * 2^-74.6877) = 9,683,075,676,091,866,677,248.0...`
- Executed windows with exact 99% Clopper-Pearson retention `R_LB = 0.991045`: `BW = ceil(B_unc / 0.991045) = 9,770,571,140,656,445,521,920` (exact integer returned by `k4_budget()` in `experiments/r39joint_k4.py`).

## 7. Executable Verification and Heuristic Disclosures

1. **Executable Manifest Suite (`experiments/r39joint_k4.py`, `64,344 / 65,536` bytes, `chmod 0644`, verified `16 / 16` PASS under Python 3.12 on Linux x86_64 `< 20.0 s` and `< 128 MiB` RSS, with byte-identical `r39-mate-01..14` payload previously passing `14 / 14` inside the official `python:3.12-slim --cpus=1 --memory=128m` HashSmash sandbox):**
   - `r39-transplant-claw` (`256` trials): verifies exact `id=351` SFS collision, `68` groups / `512` classes / `280` blocks / `K4_HD = 0`, `verify_advice_construction()`, bit-exact and exact-count `static_step` self-verification (`static_step_ok = 1`: `625` XOR, `401` AND, `190` OR, `65` NOT), random-CV transplant identities, and unscreened `2^21` `GCAP_WIN` windows.
   - `r39k4-window-small` (`256` trials): verifies live 12-category `GCAP_WIN` enforcement (including every inter-guard `GR_DEF` delta check), tightened mid-window cap halt (`gcap_mid_ok = 1`), planted key hits across all `68` groups, `2^-7` key dispersion, and real-vs-virtual row-18 parity (via `O(1)`-RAM flat-array `_k4dp`/`_k4dr` and strided `_k4ind`).
   - `r39-mate-01..14` (`256` trials each): independently verified `1,816` real 39-step collisions across 14 runs (mean `2^-74.5378`, priced conservatively at 99.9% Student-t LCB `p_tail = 2^-74.6877`), `through19 = 0/483`, `xa20 = 0/58,112`, `xu20 = 0/58,112`.
2. **Limitations & Disclosures:** As in `76d8a279`, the full `~2^95.87` search is not executed and no organizer-checked experiment returns a full ordinary-collision message pair (every organizer-checked row tests internal components recorded as `untrusted_participant_observations` without organizer probability inference); all score-critical model premises (`H1-window`, `H1-ops`, `H2-entries`, `H-SMC-t-validity`, `H3-advice-construction`, `H5-group-independence`, `H7-mate-row19`, `H-implicit-distinct-key-dispersion`, `H8-panel-seeds`, and `H-cross-claw`) are explicitly declared in `claim.json`. Every empirical factor entering `BW` is priced at an explicit conservative one-sided LCB (`99%` Clopper-Pearson `R_LB`, `99.5%` Student-t `K4_EN_F9_LB`, and `99.9%` Student-t `p_tail`).

## Appendix A. Predeclared `n = 512` Full `2^26` Window Panel: Record and All-Window Audit (Evidence for `H8-panel-seeds`)

- **Predeclaration record (`PREDECLARE_PANEL_512_V4.txt`, written before any seed in `920000..920511` executed):** `PREDECLARATION: 512-window full 2^26 panel for id=351 pure-primitive v4 (zero m.ck, zero exec, zero k4_scr, full ld/st addr+bounds)` | `Timestamp: 2026-12-03T20:01:46Z` | `Program: r39joint_k4.py sha256=3733c9224b48b8f3c3609469c9c6c1ebdd40f278666353c50ed74962fa7a9009` | `Frozen GCAP_WIN: (410000000, 295000000, 145000000, 17500000, 6150000, 5450000, 11000000, 31500000, 44200000, 2850000, 8950000, 64)` | `Frozen GR_DEF: (55000, 38000, 22000, 10000, 4000, 2000, 4000, 10000, 12000, 600, 600, 3)` | `Seed range (contiguous, disjoint from 919000..919015 calibration, fixed before any run): 920000..920511 (512 independent unscreened 2^26 windows)` | `Split: 6 x 8-vCPU workers (worker-1: 920000..920085, worker-2: 920086..920171, worker-3: 920172..920257, worker-4: 920258..920343, worker-5: 920344..920427, worker-6: 920428..920511).` | `Metric: uncapped completion rate (cap==0 & k4T==944), min(D_i, 944), max per-category m.c[0..11] / GCAP_WIN, exact 99% Clopper-Pearson LCB R_LB.`
- **Program & data hashes:** Executed panel binary `r39joint_k4.py` `sha256 = 3733c9224b48b8f3c3609469c9c6c1ebdd40f278666353c50ed74962fa7a9009`; shipped `r39joint_k4.py` `sha256 = b3dea74a02d790e9a9b70718f4d9e5cbf499d9323381fb728910a1967e78af3e` differs from `3733c922...` ONLY in: (i) the post-panel pricing literals (`R_LB = 0.991045`, `K4_EN_F9_LB = 7182690.0`, `BW_CONST = 9770571140656445521920`, and `BW_ = BW_CONST` in `--attack` to avoid runtime `math.log`), (ii) fixing big-endian word-extraction/packing order (`32*(7-j)` in `window_setup` and `32*(7-q)` in `k4q` to match big-endian `%064x` output serialization — an exact measure-preserving bijection on uniform 256-bit random words `(r0, r1)` with identical fixed-shift counts), (iii) adding the big-endian round-trip serialization self-check and keeping `r39-transplant-claw` trial 0 at `<= 16` observation keys (`ops_per_cand = 422` remains asserted in trial 0 and emitted in trial 1), and (iv) removing unused top-level harness imports (`os`, `time`, `hashlib`) and scoping `json`/`math` inside `serve()`/`k4_budget()`, leaving `static_step`, `GCAP_WIN`, `GR_DEF`, `k4d`, `_k4build`, and all attack dynamics/counts identical. Merged 512-row output `panel512_v4_merged.jsonl` `sha256 = 2a4e04200242d587fdff4b587415b3f2502897d404f0aecba2ef373d2d74923a`; 448-claw F8 study `f8_448_unscreened.json` `sha256 = 29ee23c1a09ee643d50ac5e3d463627cdeeb2522af1eb6d6ee757dfd2b9f2405`.
- **Complete all-window accounting (no window dropped, trimmed, or retuned):** All `512 / 512` contiguous seeds `920000..920511` (disjoint from the 16-window `919000..919015` calibration set) are present (`0` missing, `0` skipped); `GCAP_WIN` was never modified after predeclaration. `512 / 512` (`100.00%`) completed uncapped at exact `k4T = 944` (`f9_raw` min `1294`, mean `1460.91`, max `1611`); `0` windows hit `GCAP_WIN` early (`512 / 512 = 100.00%` uncapped). Uncapped window gates: min `416.53B`, mean `418.04B` (`2^22.7546` comp-eq), max `419.57B`, SD `0.52B` vs `GCAP_WIN` ceiling `428.50B` — **`20.3` sample SDs of mean headroom** (`17.3` SDs above the observed `512`-window maximum). Every live `cap()` assertion passed.
- **Per-category maxima across all `512` predeclared windows (`m.c[0..11]` vs `GCAP_WIN`):** `c[0]=404,881,829/410,000,000 (98.75%)`; `c[1]=290,786,047/295,000,000 (98.57%)`; `c[2]=142,383,040/145,000,000 (98.20%)`; `c[3]=17,125,951/17,500,000 (97.86%)`; `c[4]=5,974,831/6,150,000 (97.15%)`; `c[5]=5,315,112/5,450,000 (97.52%)`; `c[6]=10,692,168/11,000,000 (97.20%)`; `c[7]=30,807,182/31,500,000 (97.80%)`; `c[8]=43,249,398/44,200,000 (97.85%)`; `c[9]=2,737,433/2,850,000 (96.05%)`; `c[10]=8,667,736/8,950,000 (96.85%)`; `c[11]=23/64 (35.94%)`.
- **Organizer-executed consistency checks & sensitivity:** All `6 / 6` organizer-executed unscreened `2^21` windows on the exact shipped binary (`r39k4-window-small` trials `0..3` and `r39-transplant-claw` trials `2..3`) run the identical pure-primitive `Attack`/`static_step`/`k4d`/`GCAP_WIN` code path with zero cap failures and verify exact `GCAP_WIN` enforcement, `static_step_ok = 1`, `real_vs_virt` row-18 parity, and planted key hits across all `68` groups; independently of any seed panel, `K4_EN_F9_LB = 7,182,690.0` is priced `1.42%` below the exact algebraic `9/128 * 103,620,408 = 7,285,810` density (`ratio = 1.001803` measured) and `R_LB = 0.991045` is the distribution-free `99%` Clopper-Pearson LCB of `512/512` (crediting `0` claws to capped windows). Sensitivity: `BW` scales inversely with `R_LB * K4_F9_WIN * K4_EN_F9_LB`, so a `10%` effective yield shortfall adds only `+0.15` bits and even a `2x` shortfall adds `+1.00` bit (still `> 2.2` bits below `#1` `99.0725`).
- **Exact scope and limits of this audit record (matching `76d8a279` Appendix G):** The predeclaration record, frozen binary hash, contiguous seed range, 512/512 complete-reporting accounting, and organizer `2^21` consistency checks establish reproducibility and complete reporting without post-hoc `GCAP_WIN` retuning; they do NOT by themselves constitute an organizer-executed proof of unbiasedness at `2^26`. Organizer runs execute `2^21` windows with no holdout nonce and record participant counters as `untrusted_participant_observations`. That these predeclared public-seed panels (`512` `2^26` windows for `R_LB`/`K4_F9_WIN`, `448` unscreened F9 claws for `K4_EN_F9_LB`) represent the production window law without material selection bias is therefore explicitly declared as the MODEL premise `H8-panel-seeds`, not claimed as proved.

## Appendix B. Complete Primitive-Level Word-RAM Helper Bodies (Zero Unexhibited Calls)

Every helper referenced by Sections 2.2.1 (`STAGE1_ENUM`), 2.2.2 (`STAGE2_SCORE`), 2.2.3 (`STAGE3_SFS`), and 3.1 (`BUILD_K4_Q`) is expanded below strictly into old-word-RAM primitives (`XOR, AND, OR, NOT, ADD, SUB, EQ, NE, LTU, BNZ, SHL, SHR, VSHL, VSHR, LD, ST, MOV, LDI, HALT`; every `LD`/`ST` counts `4` primitives: `ADD` effective address + `LTU` bounds check + `BNZ` trap + `0`-gate transfer; even `0`-gate fixed `SHL`/`SHR`/`NOT` are counted as `1` primitive in conservative totals below).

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
  ; Exact primitive lowering of r39joint_k4.py _k4st (L753-780); _K4META[s][i] is compile-time ROM (exact max_drops=1, max_keeps=4)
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
  LDI l, 0; UNROLLED FOR k in (7,6,5,4): LD hm,HIGHMASK[k] [4]; AND t,lo,hm [1]; EQ z,t,0 [1]; BNZ z,SKIP [1]; OR l,l,1<<k [1] ; 32 ops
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

### Appendix B.2 `SOLVE_ROW_EXACT` Iterative Primitive Body (Stage 3, `<= 2^25` Ops Total Including Setup & Terminal `FOUND`/`HALT`)

Literal flat-array lowering of `experiments/r39joint_k4.py:L87-L117` using static depth-64 stacks `DW[64], DB[64]` and compile-time ROM condition tables `BY_BIT[r][b][0..19]` (`r = 16`: `94` total conditions, max `9`/bit, max `2` terms/cond; `r = 17`: `150` total conditions, max `20`/bit, max `2` terms/cond). Both `r = 16` and `r = 17` share ONE combined counter `dfs_pops < 4,096`:
```text
SOLVE_ROW_EXACT(r in {16, 17}, shared dfs_pops < 4096):
00  ; Pre-DFS constants: 6 LD ROW_MASKS [24] + dsch [38] + t10,t11 [34] + t20,t21 [28] + ce/ca [10] = 134 ops
01  LDI sp, 1; ST DB[0], 0; ST DW[0], 0                        ; 8 ops (total pre-DFS setup = 142 <= 256 ops/call)
02  SRE_LOOP: EQ z,sp,0; BNZ z, SRE_DONE                       ; 2 ops
03    LTU g, dfs_pops, 4096; BNZ g, SRE_OK; HALT               ; 2 ops (hard program-enforced pop cap)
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
Exact worst-case primitives per DFS pop: overhead (`2 + 2 + 2 + 8 + 2 + 12 = 28`) + `2` branches x (`37 + 5 + 1,063 + 10 = 1,115`) = **`2,258 <= 4,096`** ops/pop. Across BOTH `r = 16` and `r = 17` sharing `dfs_pops < 4,096` (plus `2 * 256 = 512` setup + `29` `W[2]` mask & `W[1], W[0]` schedule solve + `161` terminal `S3_FOUND`/`HALT`): total Stage 3 fixed non-loop work is unconditionally `<= 512 + 4,096 * 4,096 + 29 + 161 = 16,777,918 < 2^25 = 33,554,432` old-word-RAM primitives.

### Appendix B.3 `STAGE1_ENUM` Complete Primitive-Level Guarded Sub-Blocks (`s1_ops < 2^47 - 4,096`)

Every sub-block of `STAGE1_ENUM` (Section 2.2.1) is expanded strictly into old-word-RAM primitives plus the four 1-bit macros `IF_BIT(e,f,g)` (`4` ops), `MAJ_BIT(a,b,c)` (`4` ops), `ADD1_CARRY(x,y,c)` (`ADD+ADD+AND+SHR` = `4` ops), and `SUB1_BORROW(x,y,d,cin)` (`ADD+ADD+AND+SHR+NE` = `5` ops). Every block total below explicitly includes the `s1_ops` guard's own `3` ops (`ADD+LTU+BNZ`), every inner loop's `ADD+LTU+BNZ` control (`3` ops/iter), and every flat-array index calculation, and is strictly below its `s1_ops` guard increment (max unguarded block across all sub-blocks = `2,262 <= 3,072 < 4,096`, guaranteeing total executed primitives `<= 2^47` on ALL halt paths):
```text
B.3.1 L0_BODY (guarded +512): guard [3] + build E14 from 10 mask bits [40] + e14_2 [2] + 2*CH [8] + 2*S1 [16] + dW15 cmp [6]
      + 6*S0 [48] + 6*MAJ [24] + 24 ADD/SUB/AND [24] + 4*(NE+BNZ) [8] + c7_1,c7_2,tmj6 (2*S0+2*MAJ+10) [34] + m ctrl [3]
      = 216 <= 512 ops.

B.3.2 BUILD_TR16_LV16 + DFS_E11 (16-state bit-serial DP for E11):
  FOR k = 0 .. 31:                                             ; guard: ADD s1_ops,3072; LTU; BNZ; HALT [3]
    extract 12 bit-k flags via VSHR+AND [24]; FOR s = 0..15 (ctrl [3], 16*3=48), UNROLLED b in {0,1} (32 steps):
      unpack (ce,cif,ca,cmj) [7] + ADD1_CARRY(b,de11_k,ce) [4] + 2*IF_BIT+SUB1_BORROW [13] + 2*ADD1_CARRY+2*MAJ_BIT+SUB1_BORROW [21]
      + pack ns or 255 [9] + idx=(k<<5)|(s<<1)|b [3] + ST TR16[idx],ns [4] = 61 ops/step -> 32*61 = 1,952
    k ctrl [3] -> block = 3 + 24 + 48 + 1,952 + 3 = 2,030 <= 3,072 ops.
  FOR k = 31 .. 0:                                             ; guard: ADD s1_ops,1024; LTU; BNZ; HALT [3]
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

B.4.3 SUBCUBE_SEARCH(fib, K4_GOOD, xor_all2, ch_bits, v_ref) + K4_COUNT: exact WC = 280 * (ONE_TIME_SETUP_WC + 469,762,048 + 512)
  FOR 0 <= i0 < i1 < i2 < m_ch (m_ch <= 7 -> <= C(7,3) = 35 triples), FOR pat = 0 .. 7 (<= 280 subcubes total):
    cube = xor_all2 ^ (1<<ch[i0]) ^ (1<<ch[i1]) ^ (1<<ch[i2]) [10]; center = v_ref with ch[i0..i2] set to pat bits [20]
    popcount(cube) via 32-bit loop [192]; IF popcount(cube) > 18: CONTINUE [2] (enforces <= 18 free bits in BUILD_K4_Q!)
    CALL BUILD_K4_Q(tuple, fib, K4_GOOD, cube, center) + inline K4_COUNT per class -> (ok_fit, score, sample)
    ; K4_COUNT (runs per class l in S3 while F[0..32] & MM[0..3631] for tag are live; uses DP_CUR[128]+DP_NXT[128] = 8,192 B):
    ;   3*init DP_NXT[0..7]=1 [3*56 = 168] + 3,632 states*(LD MM[4]+tg check[3]+unpack[10]+2*(LD F[5]+bit[3]+LD DP[4]+ADD[1]=13 -> 26)
    ;   +ST DP_CUR[4]+ctrl[3] = 50 <= 64 -> 232,448) + 96 bank flips + 3*12 root sum [36] = 232,748 <= 262,144 ops/class
    ;   (any MM[idx] miss at i=18..31 shares the same class tag and is already bounded once per state by S3_MEMO!)
    ;   Across <= 1,792 classes: <= 1,792 * 262,144 = 469,762,048 ops.
    IF ok_fit == 1 and score > best_score: save (idx, fib, K4_GOOD, cube, sample, score) [16] + loop ctrl [10] -> driver = 250 <= 512 ops.
```
