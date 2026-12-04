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

Fixing the published differential core of Li et al. (`ePrint 2026/1120`, Table 10: `A[12..15]`, `E[12], E[13], E[15]`, `W[16] = 0xbca1c321`, `W[17] = 0x71e9ba98`, `Delta s0(W12) = 0xf9fe232c`, `E14` free only on 10 bits `0x0534028c`, `E8' = E8 ^ (1<<30) = E8 + (1<<30)`, and step `4..17` modular differences `dA, dE, dW`) leaves 5 32-bit state words `(E14, E11, E10, E9, E8)`. The complete flat-array 4-stage bit-serial DP word-RAM program `STAGE1_ENUM` uses static arrays `< 80 KiB` (`E11_BUF[16384]`, `TR16[32][32]`, `LV16[33]`, `TR10[32][32]`, `TR9B[32][16]`, `LV10[33][16]`, `TR9[32][8]`, `TR8[32][8]`, `LV9[33][4]`, `TR11[32][4]`, `TR10B[32][4]`, `LV8[33][2]`, `TUP_OUT[1224][5]`, and fixed depth-65 stacks `SK, SS, SR, SV`) with a hard program-enforced primitive budget counter `s1_ops < S1_LIM = 2^47 - 16,384`:
```text
00  LDI s1_ops, 0; LDI n_tup, 0; LDI S1_LIM, 140737488338944   ; 2^47 - 16384
01  ; Layer 0: enumerate 2^10 = 1,024 E14 masks (bits in 0x0534028c); check dW15, dA[10,9,8], dA[7]
02  FOR m = 0 .. 1023:                                         ; <= 1,024 * 256 = 262,144 ops
03    ADD s1_ops, s1_ops, 256; LTU g, s1_ops, S1_LIM; BNZ g, L0_OK; HALT
04  L0_OK: construct E14; compute A10,A9,A8,c7; test IF15==t_if15, dA[10,9,8], dE11+c7_2==c7_1
05    ; Layer 1: 16-state bit-serial DP (ce11,cif14,ca7,cmj6) over k=0..31 for E11 -> TR16, LV16
06    BUILD TR16[0..31][0..31], LV16[32..0]                    ; 40,000 ops (4 surviving E14 -> 160,000)
07    DFS_E11(TR16, LV16) -> E11_BUF[0..c11-1] (cap 16,384)    ; <= 60,000 pops * 128 = 7,680,000 ops
08    FOR i11 = 0 .. c11 - 1:                                  ; 18,944 E11s across 2 surviving E14
09      LOAD e11 = E11_BUF[i11]; compute a7, c6_1, c6_2, tmj5, t_if12; test dE10+c6_2==c6_1
10      ; Layer 2: 64-state joint (E10,E9) DP (s10 in 0..15, s9 in 0..3) -> TR10, TR9B, LV10
11      ADD s1_ops, s1_ops, 80000; LTU g, s1_ops, S1_LIM; BNZ g, L2_OK; HALT
12  L2_OK: BUILD TR10[0..31][0..31], TR9B[0..31][0..15], LV10[32..0][0..15]  ; <= 80,000 ops/call
13      IF (LV10[0][0] & 1) == 0: CONTINUE                     ; prunes 18,944 -> 96 surviving E11
14      DFS_E10(TR10, TR9B, LV10) on static stack SK,SS,SR,SV[65]:           ; 53,529,038 nodes
15        ADD s1_ops, s1_ops, 256; LTU g, s1_ops, S1_LIM; BNZ g, L2N_OK; HALT
16  L2N_OK: ON leaf k == 32 (e10, e10_2 = e10+dE10; 17,528,832 leaves):
17          t_if11 = (dE11 - dW11) - (S1(e10_2) - S1(e10))
18          ; 8-state bitmask feasibility filter for (E9,E8) over k=0..31 (e8[30]=0, <= 24,576 ops)
19          ADD s1_ops, s1_ops, 24576; LTU g, s1_ops, S1_LIM; BNZ g, L2F_OK; HALT
20  L2F_OK: RUN reach8 bitmask DP (32 bits x 8 states x 4 (b9,b8)); IF reach8 == 0: CONTINUE
21          ; Layer 3: 7,888 surviving E10s -> 8-state joint (E9,E8) DP TR9, TR8, LV9 (<= 16,384 ops)
22          ADD s1_ops, s1_ops, 16384; LTU g, s1_ops, S1_LIM; BNZ g, L3_OK; HALT
23  L3_OK:  BUILD TR9[0..31][0..7], TR8[0..31][0..7], LV9[32..0][0..3]
24          DFS_E9(TR9, TR8, LV9) on static stack SK2,SS2,SR2,SV2[65]:
25            ADD s1_ops, s1_ops, 192; LTU g, s1_ops, S1_LIM; BNZ g, L3N_OK; HALT
26  L3N_OK:   ON leaf k == 32 (e9, e9_2 = e9+dE9; 4,403,150,848 leaves across all 7,888 E10s):
27              t_if10 = (dE10 - dW10) - (S1(e9_2) - S1(e9))
28              ; 4-state bitmask feasibility filter for (E8,E7) over k=0..31 (<= 12,352 ops)
29              ADD s1_ops, s1_ops, 12352; LTU g, s1_ops, S1_LIM; BNZ g, L3F_OK; HALT
30  L3F_OK:     RUN reach4 bitmask DP (32 bits x 4 states x 4 (b8,b7)); IF reach4 == 0: CONTINUE
31              ; Layer 4: 2,544 surviving E9s -> 4-state joint (E8,E7) DP TR11, TR10B, LV8
32              ADD s1_ops, s1_ops, 8192; LTU g, s1_ops, S1_LIM; BNZ g, L4_OK; HALT
33  L4_OK:      BUILD TR11[0..31][0..3], TR10B[0..31][0..3], LV8[32..0][0..1]
34              w12_base = E1[12] - (a8_1 + S1(e11) + IF(e11,e10,e9) + K[12])
35              DFS_E8(TR11, TR10B, LV8) on static stack SK3,SS3,SR3,SV3[65]: ; 13,303,808 leaves
36                ADD s1_ops, s1_ops, 160; LTU g, s1_ops, S1_LIM; BNZ g, L4N_OK; HALT
37  L4N_OK:       ON leaf k == 32 (e8, e8_2 = e8 ^ (1<<30)):
38                  IF S1(e8_2)-S1(e8) != dE9-dW9: CONTINUE
39                  w12 = w12_base - e8; IF s0(w12+dW12)-s0(w12) != REF_S0W12: CONTINUE
40                  IF n_tup < 1224: STORE TUP_OUT[n_tup][0..4]=(e14,e11,e10,e9,e8); n_tup += 1
41  HALT                                                       ; emits all 1,224 exact tuples
```
Every guard increments `s1_ops` by a strict upper bound on its basic-block primitive count (including `ADD+LTU+BNZ` on every static array load/store) and halts whenever `s1_ops >= S1_LIM = 2^47 - 16,384`; since no unguarded basic block exceeds `16,384` primitives, total executed primitives on ALL halt paths are unconditionally `<= 2^47 = 140,737,488,355,328` (`program_enforced_limit`, `K = 6,375`). Executing this exact 4-stage flat-array DP over Table 10 completes without hitting `S1_LIM` (`< 5.8e13 < 0.42 * 2^47` ops even without early-exit credit in `reach8`/`reach4`), emitting **all `1,224 / 1,224` exact published-core tuples** (`n14 = 2`, `n11 = 96`, `n10_ok = 7,888`, `n9 = 4,403,150,848 -> n9_ok = 2,544`, `n8_cand = 13,303,808 -> 1,224` models) including `id=351` `(0x9cca05a1, 0xff01b8e4, 0x9e2b27ed, 0xb227eff1, 0x899478a0)`.

#### 2.2.2 Stage 2 — Fibre and Pure-Good List-Size Scoring (`STAGE2_SCORE`, `offline_advice_stage2_score_K` = `1,224 * (282,643,342,144 + 64) = 345,955,450,862,592` ops, `worst_case`, `K = 6,375`)

For each of the `N_TUP <= 1,224` tuples stored in static `TUP_OUT[0..1223][0..4]`, the exhibited flat-array driver `STAGE2_SCORE` invokes the exact flat-array `BUILD_K4_Q` routine of Section 3.1 (reusing the same static `MEM` scratch region in-place with zero dynamic allocation and program-enforced caps `ng <= 128, nc <= 1,792, nb <= 300`), computes the exact `W17` entry count on `h4 = 0x008d17b4`, and retains the argmax tuple with `nb <= 300` blocks BEFORE Stage 3:
```text
00  LDI idx, 0; LDI best_idx, 0; LDI best_score, 0             ; 3 zero-gate LDI
01  S2_LOOP:
02    LTU g, idx, n_tup; BNZ g, S2_BOUND; HALT                 ; n_tup <= 1,224
03  S2_BOUND: LTU g, idx, 1224; BNZ g, S2_BODY; HALT           ; hard cap <= 1,224 iterations
04  S2_BODY:  LOAD TUP_OUT[idx][0..4] -> ROM-shadow regs       ; 5 LD * 4 = 20 ops
05    CALL BUILD_K4_Q                                          ; Section 3.1 flat-array WC <= 282,643,342,144 ops
06    ; BUILD_K4_Q returns (ok_fit, score) in regs (ok_fit=1 iff nb <= 300)
07    AND q, ok_fit, (best_score < score)                      ; 3 ops (LTU + AND + BNZ)
08    BNZ q, S2_UPD; BNZ 1, S2_NEXT
09  S2_UPD:  MOV best_idx, idx; MOV best_score, score          ; 0-gate MOV
10  S2_NEXT: ADD idx, idx, 1; BNZ 1, S2_LOOP                   ; 2 ops (total driver overhead <= 64 ops/iter)
```
Total Stage 2 primitive bound: `1,224 * (282,643,342,144 + 64) = 345,955,450,862,592` old-word-RAM primitives (`worst_case`, `K = 6,375`), plus `1,224 * 4 = 4,896` literal `COMPRESS39` trajectories from `S0` of each `BUILD_K4_Q` invocation (charged in `target_compressions`), uniquely selecting `id=351` (`h4 = 0x008d17b4`, `103,620,408` entries, `68` groups, `512` classes, `280 <= 300` blocks).

#### 2.2.3 Stage 3 — Single-Tuple 39-Step SFS Collision Construction (`STAGE3_SFS`, `offline_advice_stage3_inv_K` = `2^42 * 1,024 + 2^21 = 4,503,599,629,467,648` ops, `program_enforced_limit`, `K = 6,375`, plus `2^43` literal compressions in `target_compressions`)

With `id=351`'s `(A[10..15], E[10..15], W[8..15])` fixed in registers, `(W[16] = G16, W[17] = W17PUB)` do NOT depend on `W[3..7]`, and varying `W[3..4]` freely through the 14-step `INVERT_DOWNWARD` bijection deterministically preserves `CV0 == CV1`, `A[6..19]`, `E[12..19]`, `h4(a2, a3) = 0x008d17b4`, `W[16] = G16`, and `W[17] = W17PUB` identically while re-randomizing `W[18..38]`. Therefore the exhibited flat-array word-RAM program `STAGE3_SFS` executes iterative flat-array `SOLVE_ROW_EXACT` **once before the loop** (static depth-64 stacks `DW[64], DB[64]`, compiled ROM bit-condition tables `BY_BIT_16` [`<= 9` conds/bit] and `BY_BIT_17` [`<= 20` conds/bit], hard cap `dfs_pops < 4,096` -> `<= 4,096 * 512 = 2,097,152 = 2^21` ops; empirically `324` pops / `1,944` ops as verified in `verify_advice_construction()`), fixing `(W[0], W[1], W[2])` once, and then scans at most `2^42 = 4,398,046,511,104` `(W[3], W[4])` candidate pairs (`2^42 * 2 = 2^43` literal `COMPRESS39` calls):
```text
00  ; Pre-loop setup: load id=351 (A[10..15], E[10..15], W[8..15]); fix W[5..7] constants
01  LDI dfs_pops, 0                                            ; hard cap dfs_pops < 4,096 (<= 2^21 ops total)
02  CALL SOLVE_ROW_EXACT(r=16) -> W16 = G16                    ; iterative DFS on static DW[64],DB[64], <= 9 conds/bit
03  CALL SOLVE_ROW_EXACT(r=17) -> W17 = W17PUB                 ; iterative DFS on static DW[64],DB[64], <= 20 conds/bit
04  ; Solve W[1], W[0] from W[17], W[16] schedule relations (12 ops); LDI cand, 0; LDI LIM3, 2^42
05  S3_LOOP:
06    AND W[3], cand, M32; SHR t, cand, 32; AND W[4], t, M32   ; 2 ops (unpack W[3], W[4])
07    ; Unrolled 14-step register-only INVERT_DOWNWARD (r = 13 down to 0, zero RAM loads/stores):
08    ;   per round r: S0(A[r+3]) [5] + MAJ [5] + ADD/AND [2] + SUB/AND t1 [2] + SUB/AND A[r] [2]
09    ;              + S1(E[r+3]) [5] + CH [4] + 4*(SUB+AND) E[r] [7] = 32 ops/round -> 14*32 = 448 ops
10    ;   CV[0..7] = (A[3],A[2],A[1],A[0],E[3],E[2],E[1],E[0]) (register moves, 0 gates)
11    ; Build second block W2[0..15] = (W[i] + DL[i]) & M32    ; 16 ADD + 16 AND = 32 ops
12    COMPRESS39 H1[0..7], CV[0..7], W[0..15]                  ; 1 literal target compression (in target_compressions)
13    COMPRESS39 H2[0..7], CV[0..7], W2[0..15]                 ; 1 literal target compression (in target_compressions)
14    ; Compare 8 digest words H1[0..7] == H2[0..7]            ; 8 EQ + 7 AND = 15 ops
15    BNZ eq_all, S3_FOUND                                     ; 1 BNZ
16    ADD cand, cand, 1; LTU g, cand, LIM3; BNZ g, S3_LOOP     ; 3 ops (total/cand = 501 <= 1,024 ops)
17    HALT                                                     ; fail halt (at most once)
18  S3_FOUND:
19    STORE CV[0..7], W[0..15], W2[0..15] -> ADV_OUT[0..39]    ; 40 ST * 4 = 160 ops (once on hit)
20    HALT                                                     ; output (CV_351, MP_351, M_351)
```
Every loop iteration executes `501 <= 1,024` old-word-RAM primitives plus `2` literal `COMPRESS39` calls, bounded by `cand < 2^42` (`LIM3 = 4,398,046,511,104`). Therefore total Stage 3 non-compression work is unconditionally `<= 2^42 * 1,024 + 2^21 = 4,503,599,629,467,648` old-word-RAM primitives (`program_enforced_limit`, `K = 6,375`), and total Stage 3 literal compressions are unconditionally `<= 2^42 * 2 = 2^43 = 8,796,093,022,208` (charged in `target_compressions`). At the step `18..38` free-start collision probability `~2^-36` established in `ePrint 2026/1120` (Table 10) and empirically reproduced in `76d8a279` Section 9 (`93` SFS pairs in `93 * 2^36 = 2^42.54` compressions), testing `2^42` candidate pairs has failure probability `<= (1 - 2^-36)^(2^42) <= exp(-64) < 1.6e-28` (`> 99.999999%` success), and even at a `16x` worse rate (`2^-40`) fails with probability `<= exp(-4) < 0.0184` (`> 98.16%` success).

#### 2.2.4 Combined Preprocessing & One-Time Setup Total (`preprocessing_log2 = 48.97`)

Summing all one-time `K`-priced categories (`one_time_setup_K + offline_advice_stage1_dp_K + offline_advice_stage2_score_K + offline_advice_stage3_inv_K = 4,990,575,212,027,712` old-word-RAM primitives at `K = 6,375`) plus all one-time literal 39-step compressions (`2^43 + 1,224 * 4 + 4 = 2^43 + 4,900 = 8,796,093,027,108` at `N = 67,133`) gives `32,405,425,089,865,505,364` gates, i.e., `log2(32,405,425,089,865,505,364 / 59,073) = 48.962658 <= 48.97` canonical complete-hash equivalents (`preprocessing_log2 = 48.97` in `claim.json`; all included inside the total gate-ledger bound `B`).

## 3. Charged 256-Bit Gate-RAM Execution Model and Static-Array `BUILD_K4_Q` (`one_time_setup_K`)

### 3.0 Charged 256-Bit Gate-RAM Machine vs. Python Verification Harness

The charged attack and offline advice constructor execute on a standalone 256-bit gate-RAM machine (`gate-ram-256-supplied-address-oracle-v1`) equipped with `512` 256-bit architectural registers, a pre-provisioned static flat word-addressable RAM `MEM[0..32767]` (`2^20 = 1,048,576` bytes = `32,768` 256-bit words), compile-time ROM constant tables (`K[0..38]`, `IV`, `CV_PUB`, `M_PUB`, `MP_PUB`, `K4_CUBE`, `K4_GOOD`, `K4_DL`, `HIGHMASK`, `C_LOG16`, `FS_INIT`, `_K4LV`, `_K4META`, `_K4TM`, `BW_CONST`, `GCAP_WIN`, `GR_DEF`), and the `0`-gate `RAND` oracle (`independent-uniform-random256`). **The charged gate-RAM machine executes zero module imports, zero dynamic memory allocation, zero heap/GC, zero recursion, zero I/O, zero Python containers or list `append`/`pop` methods, and zero library calls.** Every RAM access `LD(base, i)` or `ST(base, i, v)` explicitly executes `1` `add-mod-2^256` (`ea = base + i`), `1` `unsigned-order256` (`i < cap`), `1` `conditional-branch256` (bounds trap), and `1` `0`-gate 256-bit word transfer (`4` primitives total).

The shipped file `experiments/r39joint_k4.py` is the executable host verification harness that emulates this flat-array gate-RAM machine in Python (`L2: import sys,random` supplies host CLI parsing, stdout formatting, and `RAND` oracle emulation; `serve()` and `k4_budget()` are test-harness helpers outside the charged gate-RAM execution path).

### 3.1 Complete Flat-Array Word-RAM Lowering `BUILD_K4_Q` (`one_time_setup_K` = `282,643,342,144` ops, `worst_case`, `K = 6,375`)

Before entering `WIN_LOOP` (Section 4.2), `BUILD_K4_Q` deterministically constructs the rule-generated unpruned `fix-~CUBE18` lookup table `K4_Q` (and zeroes Phase-W static RAM) inside the pre-provisioned `705,269` B Phase S static slice of `MEM[0..32767]` using strictly fixed-capacity static arrays (`C_ARR[1792][5]`, `KEY[1792]`, `RC[33][2]`, `NX[32][2][2]`, `CLS_STK[64]`, `V[256][4]`, `PL[32][4]`, `F[33][3][128]` [`3,656` entries across `i=0..32`, `3,632` active states across `i=0..31`], `OUT_NS[16]`, `OUT_P[16]`, `MM_NS[3632][2]`, `MM_X[3632][2]`, `MM_DEG[3632]`, `TG[3632]`, `LF_STK[128]`, `BMP[1024]`, `W_BLK[32]`, `K4_Q_HDR[128]`, `K4_Q_CS[1792]`, `K4_Q_BLK[300][20]`, all inside Phase S `< 705,269 B < 2^20 B`). For `id=351`, `BUILD_K4_Q` produces `K4_NG = 68` active kappa-groups, `K4_NC = 512` active classes (`<= 8`/group), `62,464` distinct 18-bit prefixes packed into `K4_NB = 280` 256-lane bit-sliced blocks (`103,620,408` valid `(a2, a3)` entries; `32,415,852` distinct `(a2, W10)` keys, mean multiplicity `3.1966`, RMS `4.1186`; exact per-F9-claw `K4_PASS = 733 + sum_{g in K4_Q} (110 + 401 * len(g[2])) = 120,493`).

Complete numbered flat-array word-RAM program `BUILD_K4_Q` (every `LD`/`ST` explicitly includes `ADD+LTU+BNZ`, and every loop has a compile-time or program-enforced bound valid for ALL `1,224` Stage 2 tuples as well as `id=351`):
```text
S0  ; Static Phase-W RAM zeroing + constant derivation (<= 200,000 ops; +4 COMPRESS39 in target_compressions):
    FOR i = 0 .. 17999: ST(W_BASE, i, 0)                       ; 18,000 * 10 = 180,000 ops (ST=4 + loop=6)
    RUN 2 EXPAND39 (1,472 ops) + derived scalar setup (<= 18,528 ops); 4 COMPRESS39 trajectories in target_compressions
S1  ; K4_CLS — static DP + depth-32 DFS (<=18 free bits in K4_CUBE) + 8-gap flat Shell sort (<= 1,287,784,704 ops):
    INIT RC[0..32][0..1], NX[0..31][0..1][0..1]                ; <= 2,048 ops
    FOR b = 31..0, bw in {0,1}, bt in {0,1}: update RC, NX     ; 128 * 64 = 8,192 ops
    ; Depth-32 DFS on CLS_STK[0..63]: 18 branching levels + 14 forced levels -> <= 33 * 2^18 = 8,650,752 pops
    PUSH (0,0,0); nc = 0; WHILE sp > 0:                        ; <= 8,650,752 * 128 = 1,107,296,256 ops
      POP (b,v,bw); IF b == 32:                                ; <= 2^18 = 262,144 leaves * 128 = 33,554,432 ops
        compute w11, s0(w11+DL11)-s0(w11); IF in K4_GOOD and nc < 1792:
          compute _k4ctup(v-K4_C11) -> ST C_ARR[nc][0..4]; nc += 1   ; <= 1,792 * 128 = 229,376 ops
      ELSE: FOR bt in {0,1}: IF NX[b][bw][bt] >= 0: PUSH (b+1, v|(bt<<b), nb)
    FOR i = 0 .. nc-1: ST KEY[i] = (C_ARR[i][4]<<32)|C_ARR[i][0]     ; <= 1,792 * 24 = 43,008 ops
    FOR gap in (701,301,132,57,23,10,4,1):                     ; 8-gap Shell sort on static KEY, C_ARR (nc <= 1792)
      FOR i = gap .. nc-1:                                     ; outer sum (1792-g) = 13,107 * 64 = 838,848 ops
        WHILE j >= gap and KEY[j-gap] > tk: shift KEY, C_ARR   ; exact WC sum floor(i/g) = 2,278,321 * 64 = 145,812,544 ops
S2  ; K4_FE — 7 chunks of <=256 classes, inlined K4_ST with static OUT_NS[16],OUT_P[16] (<= 45,023,104 ops):
    FOR lo = 0, 256, 512, 768, 1024, 1280, 1536 (7 chunks):
      BUILD V[0..255][0..3] (8,192) + PL[0..31][0..3] (786,432) + INIT F[0..32] (58,496)
      FOR i = 31..0, s = 0..2, v = 0..(8<<len(_K4LV[s][i]))-1 (3,632 states total):
        FOR x in {0,1}:                                        ; inlined K4_ST (<=3 drops, <=3 keeps, 16 carry paths <=512 ops)
          CALL_INLINE K4_ST -> (nout<=16, OUT_NS, OUT_P); OR acc |= OUT_P[q] & F[i+1][s][OUT_NS[q]] (<=256 ops)
        ST F[i][s][v] = acc                                    ; 3,632 * 2 * 768 = 5,578,752 -> 6,431,872/chunk * 7
S3  ; K4_LF — static memo MM_NS[3632][2],MM_X[3632][2],MM_DEG[3632],TG[3632],BMP[1024] (<= 281,294,967,168 ops):
    ZERO BMP[0..1023], TG[0..3631]; ng = 0; nb = 0; tag = 0    ; (1,024 + 3,632) * 8 = 37,248 ops
    ; Key structural bound: for single class L=1, K4_ST emits <=1 transition per x in {0,1} -> MM_DEG[idx] <= 2!
    ; Thus EVERY d=18 DFS from <=3 roots executes <= 3*(2^19 - 1) < 1,572,864 pops (no active-class assumption!).
    FOR each class c in C_ARR[0..nc-1] (<= 1,792 classes, <= 128 groups):
      IF group changed and group nonempty: CALL S4_K4_FIN (guarded ng < 128, nb <= 300)
      tag += 1; DFS_d18 on static LF_STK[128]:                 ; <= 1,792 * 1,572,864 * 96 = 270,582,939,648 ops
        ON TG[idx] != tag: fill MM_NS/MM_X/MM_DEG via K4_ST(L=1), set TG[idx]=tag (<= (1792+128)*3632*1536 = 10,730,234,880 ops)
        ON leaf i == 18: set bit p in static BMP[p>>8] |= 1<<(p&255) (included in 96 ops/pop)
      IF first active class in group (<= 128 groups):          ; backward-pruned F -> 1st leaf in <=33<=64 pops
        tag += 1; DFS_d32 until first i == 32 -> save sample   ; <= 128 * 64 * 96 = 786,432 ops
S4  ; K4_FIN — bitmap scan via CTZ256 + K4_ACC + K4_TR transpose into K4_Q_BLK (<= 15,367,168 ops):
    ; Program-enforced capacity guards: ng < 128, nc <= 1,792, nb <= 300 (if nb == 300 with more prefixes: return ok_fit=0)
    FOR each flushed group (<= 128):                           ; 128 * 1,024 * 32 = 4,194,304 bitmap-word scan ops
      WHILE word x != 0: lo = x & -x; x ^= lo; b = CTZ256(lo); K4_ACC(W_BLK, j, (wi<<8)|b); j += 1
        ; at most 300 * 256 = 76,800 emitted prefixes * 128 ops = 9,830,400 ops
        IF j == 256 (or group end): IF nb >= 300: RETURN (0,0); K4_TR(W_BLK) -> ST K4_Q_BLK[nb][0..19]; nb += 1
        ; at most 300 blocks * 4,352 ops (5-stage 16-pair butterfly transpose + 20 ST) = 1,305,600 ops
      ST K4_Q_HDR[ng], K4_Q_CS[...]                            ; <= 128 * 64 + 1,792 * 16 = 36,864 ops
```
- **Exact provable worst-case sum (`one_time_setup_K` = `282,643,342,144` old-word-RAM primitives, `worst_case`, `K = 6,375`):** `S0 (200,000) + S1 (1,287,784,704) + S2 (45,023,104) + S3 (281,294,967,168) + S4 (15,367,168) = 282,643,342,144` primitives (every executed operation is an old-word-RAM primitive with explicit `ADD+LTU+BNZ` load/store addressing; observed harness setup counter `K4_SETUP = 258,158,456 << 282,643,342,144`).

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
- Category `one_time_setup_K` (`neutral_caps` / `K` = `6,375` gates, `worst_case`): exact provable worst-case bound over the exhibited flat-array word-RAM `BUILD_K4_Q` + Phase-W static RAM zeroing (`S0..S4`, Section 3.1; zero imports, zero dynamic allocation), total `282,643,342,144` old-word-RAM primitives (`1,801,851,306,168,000` gates).
- Category `offline_advice_stage1_dp_K` (`neutral_caps` / `K` = `6,375` gates, `program_enforced_limit`): Stage 1 exhibited flat-array 4-stage bit-serial DP `STAGE1_ENUM` with hard budget guard `s1_ops < 2^47 - 16,384` (Section 2.2.1; verified all `1,224 / 1,224` exact tuples complete in `< 5.8e13` ops), total `140,737,488,355,328` (`2^47`) old-word-RAM primitives.
- Category `offline_advice_stage2_score_K` (`neutral_caps` / `K` = `6,375` gates, `worst_case`): Stage 2 exhibited flat-array driver `STAGE2_SCORE` scoring up to `1,224` tuples via in-place `BUILD_K4_Q` (Section 2.2.2), total `1,224 * (282,643,342,144 + 64) = 345,955,450,862,592` old-word-RAM primitives.
- Category `offline_advice_stage3_inv_K` (`neutral_caps` / `K` = `6,375` gates, `program_enforced_limit`): Stage 3 exhibited flat-array `STAGE3_SFS` driver (`SOLVE_ROW_EXACT` once `<= 2^21` + `2^42` `(W[3], W[4])` candidates x `<= 1,024` ops/cand, Section 2.2.3), total `2^42 * 1,024 + 2^21 = 4,503,599,629,467,648` old-word-RAM primitives.
- Total literal 39-step target compressions (`target_compressions`, `N = 67,133` gates): `BW * 64 + 2^43 + 1,224 * 4 + 4` (per-window `m.c[11] <= 64` + Stage 3 offline SFS search `2^42 * 2 = 2^43` + Stage 2 repeated `BUILD_K4_Q` `S0` trajectories `1,224 * 4 = 4,896` + `4` one-time setup `BUILD_K4_Q` `S0` trajectories).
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

Non-overlapping setup phase peak (strictly below Phase W): **Phase S** holds resident `S W` tables/code (`447,221` B) + `K4_CLS` static candidate array (`1,792` x `28` B = `50,176` B) + flat `K4_FE` table `F` (`3,656` x `32` B = `116,992` B) + flat `K4_LF` memo/tag arrays (`3,632` x `16` B = `58,112` B) + `1,024`-word 256-bit prefix bitmap (`32,768` B) = `705,269` B (`688.74 KiB`), reusing those scratch slices in-place when Phase W activates the `496,640` B walk table. Random words come from the model randomness oracle (`0` B state).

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

- **SMC multilevel-splitting diagnostics, variance decomposition, and non-parametric check (supporting `H-SMC-t-validity`):** All `14` runs (`r39-mate-01..14`) use a pre-specified fixed replicate count inherited verbatim from accepted `d3a46ae6` / `76d8a279` (zero adaptive stopping rule, zero multiple-testing selection, independent seeds per run). Each run executes sequential multilevel splitting (`NP = 240` particles) to estimate the uniform carrier measure (`log2_carrier` in `[-61.7604, -61.5171]`, total spread only `0.2433` bits, carrier CV `5.35%` — zero unbounded or heavy-tailed importance weights; unbiased under the Del Moral Feynman-Kac multilevel-splitting identity), followed by `983,040` unweighted uniform trials (`480` batches x `2,048` lanes, `113..153` independently recompressed 39-step SHA-256 collisions per run). Across the `14` independent replicates: linear CV is `9.59%` (`SE/mean = 2.56%`), **`84.1%` of total replicate variance is ordinary within-run binomial hit-count variance** and only `15.9%` is SMC carrier variance; replicate skewness is `+1.192` (right-skewed, which makes a lower one-sided Student-t interval strictly more conservative than under symmetry) with excess kurtosis `+0.979`. Distribution-free check (zero normality assumption): `12 / 14` independent replicates exceed `2^-74.6877` (median `2^-74.5665`, exact binomial sign-test `p = 0.00647`), and even pricing directly at the empirical minimum across all `14` runs (`2^-74.7053`) adds only `+0.0176` bits (still `> 3.18` bits below `#1` `99.0725`).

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
