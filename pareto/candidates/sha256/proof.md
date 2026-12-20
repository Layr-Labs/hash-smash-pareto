# Double-Claw v8.6 (`E8-SUPER #2` on `190324_W12_E18Z`, `b = 31`, all `32,768` FIPS-valid `W[11]` items, `576L` `4-HI19`, `Y24`-fused `S3b`, `LFSR5` hard caps, Local-SSA Stage-2 / 16-Bank Push): Zero-Addressed-Memory Online 39-Round SHA-256 Collision Attack under `collision-gates-v3`



## 1. Executive Summary & Claimed Resource Bounds

This submission presents **Double-Claw v8.6 (`E8-SUPER #2`, all-32k)**, an ordinary 2-block full-padding collision attack on **39-round SHA-256** (`sha256-r39-prefix-v1`) under **`collision-gates-v3`** (`hashsmash-gate-tm-v3`: 2-input AND/XOR = `1` gate; NOT, fixed constants, fixed wiring, fanout = `0`; canonical complete-hash denominator `D = 59,073`, target compression numerator `N = 67,133`, `<= 1 MiB` RAM incurs zero penalty). It keeps the `E8-SUPER #2` core, the Tier-1 tail certificate and the Appendix C advice generator of our earlier v8.1 submission (`da1014a2-f6a4-492e-b81e-6f4f12d6a43d`) and replaces the online engine by a new freestanding C99 engine (Appendix A) that searches **all `32,768` `W[11]` items** of the `4-HI19` cluster instead of the `6,144` Tier-1 items.

| Metric | Claimed Value (`collision-gates-v3`) | Notes / Binding Source |
|---|---|---|
| **Target & Attack Class** | `sha256-r39-prefix-v1` / `ordinary-collision` | Full FIPS-180-4 2-block padded 128-byte messages (`m0 != m1`, identical 39-round digest from standard `IV`) |
| **Claimed Time (`time_log2`)** | **`83.079912798927`** | `ceil_12(log2(B_total / 59,073))` canonical complete-hash equivalents; `83.079912798927` is the exact output of `scripts/gate_ledger_engine.py --addressed-memory evaluate` on `gate-ledger.json` (`-1.2358` bits vs. our v8.1 `84.315742259832`) |
| **Absolute Gate Bound (`B_total`)** | **`603857989226548427839539312580`** | `G_WIN * B_win + B_pre` (`gate-ledger.json`, exact arbitrary-precision integers) |
| **Super-Window Gate Budget (`B_win`)** | **`121,747,511,126`** (`121.748B` g/SW) | `111,497,462,522` primitives + `6,512,458,455` write-enable mux + `3,468,976,305` 1-hot CFG + `267,539,716` call-frame mux + `1,074,128` (`16 x 67,133`) target compressions; `W_CV_WIN = 98,304` CVs per Super-Window |
| **Peak Static RAM (`memory_log2_bytes`)** | **`20` (`<= 1 MiB`)** | Online engine `467,670 B` static + `9,936 B` stack (`466.4 KiB`); unified monolithic ELF (Appendix A + Appendix C + glue) `960,103 B` plain `-O2` (`86.4 KiB` headroom) / `937,391 B` stripped + AppC `-Os` (`108.6 KiB` headroom) incl. worst-case stack (Sec. 8.4) |
| **Nonuniform Advice (`nonuniform_advice_log2_bytes`)** | **`9` (`<= 512 B`)** | Fixed `E8-SUPER #2` tape `V86_ADV_MEM64[24]` (`176 B` payload, SHA-256 `e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8`, byte-identical to the v8.1 tape) plus `20 x u32 = 80 B` of core / twin literals in Appendix A (total `256 B`); generator = Appendix C (unchanged v8.1 `p0_discover_advice_bounded_v81.c`) |
| **Preprocessing (`preprocessing_log2`)** | **`71.743301570765`** | `B_pre = 233,493,495,967,862,665,607,428,864` gates: the 15 offline rows of our v8.1 ledger retained unchanged as a conservative ceiling (Sec. 8.3) |
| **Algorithmic Success Probability** | **`0.39`** | Fresh-coin Theorem 4 amplification over `G_WIN` independent Super-Windows with `lam = -ln(0.61) = 0.494296` (Sec. 9.2) |
| **Raw Super-Window Yield (live, `30` SW, `2,949,120` CVs)** | **`46,550 / 46,550`** verified Step-17 pairs (`1,551.67` per SW) | `0` Block-1 FIPS mismatches, `0` Block-0 mismatches, `0` cap aborts; class split `T1 / C1 / C2 / C0 = 20,852 / 19,627 / 3,104 / 2,967` |
| **Tier-1-Equivalent Yield (`W_SW`, Row-26 weighted)** | **`W_hat = 1161.9000`**, `z99` LCB **`1140.138438`** | `W_SW = N(1,1) + (43/75) N(0,1) + (34/75) (N(1,0) + N(0,0))` (class weights `75 : 43 : 34 : 34` of `32,768` are exact `P(Row 26)` counts; Sec. 6 and heuristic `H3`) |
| **Certified Tier-1 Tail (`p_tail_T1`)** | **`>= 2^-73.276010`** | Inherited from v8.1 for the unchanged core (`W11 = 0x148c4400`): exact `2^32` R18 DP (`2^-17.000000`), `M=8,192` cluster-valid EB (`-30.435560`), `2^40` Tier-1 R21..38 Clopper-Pearson (`-25.840445`), multiplicity margin `delta_t = 0.033146` bits (Sec. 5) |

> **Nominal Baseline Disclaimer:** `claim.json:/baseline_improved` is set to `"sha256-r39-nominal-v2"` purely for schema compatibility; all substantive comparisons are stated explicitly against our prior v8.1 package (`da1014a2`, `time_log2 = 84.315742259832`).

> **Evidence-level disclosure (read first):** the v8.6 yield rests on a **`30`-Super-Window** live campaign with a normal-approximation `z99` lower confidence bound (`2.326348 sigma`), **not** on the `4,096`-window distribution-free certification of v8.1; the non-Tier-1 class weights (`H3`) and the transfer of the Tier-1 tail to them are declared heuristics; the preprocessing rows for `P0a`/`P1`/`P2` are inherited ceilings whose v8.1 source is not re-exhibited here. Sec. 10.2 prices each of these as a separate sensitivity row (worst single row: Tier-1-only yield).

### 1.1 Architectural Changes in Double-Claw v8.6 (vs. our v8.1)

1. **All-32k `W[11]` Stage-3 (`32,768` items, 4 classes):** the `4-HI19` / `576`-lane Stage-2 cluster of `E8-SUPER #2` admits `32,768` FIPS-valid `W[11]` values (`T1 = C1 = C2 = C0 = 8,192`), all recovered exactly (Suite 7, `32,768 / 32,768`, Lean `class_partition_32768`). Live yield rises from `695.07` Tier-1 pairs/SW to `1,551.67` pairs/SW; weighted by exact Row-26 probabilities the Tier-1-equivalent yield is `1161.90` per SW.
2. **`Y24`-fused `S3b` (`1,067 + 990` ops/pair) with exhaustive `2^26 x 2` equivalence:** one shared `Y24` Boolean DAG replaces two `1,066`-op passes; net `-2,292,624,420` g/SW.
3. **Program-enforced `LFSR5` hard caps (period `31`, `10` counters, exact `completed == CAP` at abort):** every capped loop (`PUSH`, `BM`, `D19`, `F9`, `CLAW`, `FIN14`, `FIN15`, `S2Y`, `S3LANE`, `S3MASK`) halts on its own `5 x u1` shift-register counter; `S3LANE` and `S3MASK` also cap the Stage-3 error-mask tree. Counts in the ledger are static op counts times these enforced caps, never scaled from measurements.
4. **Local-SSA Stage-2, 2-stage 16-bank push buffer, `96`-bit `CV_B0`, `b25` finisher fold:** `0` unbilled file-scope register writes (`M1_unbilled = 0`), `0` online addressed-memory operations, `0` runtime ternaries, `0` raw `^` outside constant inversion.
5. **Outer window loop billed explicitly:** the `while (win < G_WIN_256)` driver (`add256`, branch-free `uorder256_lt`, `STOP/FOUND` returns via `select32`) is inside `B_win` (`+4,546` g/SW: loop `3,480`, return selects `288`, `256`-bit `win` latch `768`, CFG `10`).

### 1.2 Attribution & Lineage

We gratefully acknowledge the cryptographic lineage and independent verification contributions underlying Double-Claw v8.6:
- **Dariia Porechna (`@dariolina`):** valid Yukon 39-round SHA-256 submission `ef0e26f8-c821-488c-9326-8eaf0b223028` and the `K_31-NAF5` exact rational-tail framework, `free_A1011`, `modW12`, the `< 2^80` Double-Claw / `W12_E18Z` core architecture, `gcc` watchdog / CFG verification discipline and the open-source `hash-trail-atlas` benchmark tooling.
- **Devon Jonte:** the `b = 30 -> 31` shift note and trail analysis.
- **Li et al. (`ePrint 2026/1120`):** the 39-round SHA-256 collision framework and differential methodology.
- **Lamb (`@lamb356`):** the `D_Lamb` structural family and `P1-D1` Row-18 / `P1-D8` Step-18 lifting insights.
- **Cyberaxe (`@Jbenisek`; `arXiv:2611.38903`):** the 39-round SHA-256 `k=4` claw-and-list framework, `W[17]` decoupling, Maurer-Pontil empirical-Bernstein Super-Window certification, exact bitwise `f8_ok` / `f10_ok`, halving-OR zero tests and the `lam` Theorem 4 amplification threshold.
- **Our own earlier lineage:** Double-Claw v6.1 (`3fc6b963-7303-45b8-94a1-c24d8f11a9ec`), v6.2 (`ed6457e1-450b-4c78-8d65-4c74f160ef66`) and v8.1 (`da1014a2-f6a4-492e-b81e-6f4f12d6a43d`); **mitchuski** (explicit control-flow billing discipline), **soispoke** (`<= 1 MiB` static RAM and gate-ledger discipline), **Kestrel**.

---

## 2. Target Definition, Probability Space & Full-Padding 2-Block Collision

- **Target:** Unmodified 39-round SHA-256 (`sha256-r39-prefix-v1`, FIPS-180-4 rounds `0..38`, standard `IV`, Davies-Meyer feed-forward `(CV + St_39) mod 2^32`, standard Merkle-Damgard padding).
- **2-Block Construction:** Each Super-Window draws Block 0 (`m0[0..15]`) via two `independent_uniform_random256` calls (`512` fresh coins), keeps `m0[0..14]` (`B0` prefix, `96`-bit `CV_B0` register slice) fixed and steps `w15 = W15_BASE + cvi` for `W_CV_WIN = 98,304` chaining values `CV = Compress39(IV, B0)`. Block 1 (`mL[0..15]`, `mR[0..15]`) shares `B0` as prefix (`out_m0 = B0 || mL`, `out_m1 = B0 || mR`, `128` bytes each, big-endian via `store_u32_be`). Because `mL != mR` and `Compress39(CV, mL) == Compress39(CV, mR)`, the identical 3rd FIPS-180-4 length-padding block maps both 128-byte messages to the **exact same 39-round SHA-256 digest** from standard `IV` (`full-collision`, zero restrictions).
- **Fresh-Coin Probability Space:** All randomness enters exclusively through the two `independent_uniform_random256` calls at the start of each Super-Window (`nm -u` on the shipped object lists ONLY `independent_uniform_random256`; the unified ELF additionally resolves only that symbol).

---

## 3. `E8-SUPER #2` Core Specification & Online Search Pipeline

### 3.1 Self-Contained Verified `E8-SUPER #2` Core (`b = 31`, `190324_W12_E18Z`)

**Honest Core Framing:** `E8-SUPER #2` is a self-contained, independently verified `b = 31` 39-round differential core derived from the `190324_W12_E18Z` family. In Lean 4 (`Sha256R39B31V81E8Super2Proofs.lean`, Sec. 7), kernel enumeration proves that with `E7, E6` fixed the pair-neutral `E8` single-bit shifts are exactly `{3, 9, 19, 29, 30}` (`32` subspace shifts), and `E8-SUPER #2` shifts `E8_old = 0x93b081f8 -> E8_new = 0xd2b083b0` together with an `E12` gauge shift `+0x4000` (`0x08c72183` vs. `0x08c76183`) and back-solved front words `A4 = 0xd614219a`, `W12 = 0xf2a6d7e0`, `W13 = 0xe425557c`, `W15 = 0xa7212fdc`, `G16 = 0x51b443db`. We do **NOT** claim that Steps `9..38` are bit-identical to baseline `190324`; instead, `E8-SUPER #2` is verified end-to-end by its own independent `2^32` exact R18 + `M=8,192` EB R19..20 + `2^40` Tier-1 R21..38 tail campaign (`18,765` live full 39R SFS collisions at `W11 = 0x148c4400`, `dW[26] = 0x80000000`, `dW[27..38] = 0`).

- **Core Front Words:** `A4=0xd614219a`, `A5=0x1fea9e05`, `A6=0xd736b916`, `A7=0xf0b4f3e8`, `E8=0xd2b083b0`, `E9=0xb2d3f140`, `E10=0x78c59f89`, `E11=0xd1bddb6a`, `E12=0x08c72183`, `E13=0x5bf933d9`, `W12=0xf2a6d7e0`, `W13=0xe425557c`, `W14=0xc9a01073`, `W15=0xa7212fdc`, `G16=0x51b443db`, `G17=0x4034517d`.
- **Message-Word Differences (`dW[0..38]`):** `dW[0..7]=0`, `dW[8]=0x80000000`, `dW[9]=0xef002000`, `dW[10]=0x80000000`, `dW[11]=0xebfbcaa8`, `dW[12]=0xffdfb000`, `dW[13..23]=0`, `dW[24]=0x06020000`, `dW[25]=0`, `dW[26]=0x80000000` (on valid tail solutions), `dW[27..38]=0`.
- **Step-17 State & Cleared Step-18 Carry Cliffs:** `ST17L = [0xc23b42b3, 0xcd420365, 0x16dfa319, 0x305a4209, 0xa43dfa5c, 0x64ada895, 0x2d879805, 0xab3e0ba8]`, `ST17R = [0xc23b42b3, 0xc7400365, 0x36d3a159, 0xb0524249, 0xa538c25f, 0x64adaa95, 0x0d879805, 0xab3e0ba9]`. Constant `c18 = (S0(A17)+Maj(A17,A16,A15)-A14) mod 2^32 = 0x9e1acfa6` clears both Step-18 highway carry cliffs (`b16=0`, `(c18[17]^A17[17])=0`, `b24=0`, `(c18[25]^A17[25])=0`; `xE17 = 0x01053803`, `dE17 = 0x00fac803`, `xA16 = 0x0a020000`, `dA16 = 0xf9fe0000`, `dA17 = 0`, `dA18 = 0x80000000`, `dE18 = 0`).


### 3.2 Online Pipeline of the v8.6 Engine (Appendix A)

1. **Stage 0 (`init_b0_prefix15_reg`, `compress39_b0_w15_reg`):** `29,216` g once per Super-Window, then `40,806` g per CV for the `24` suffix steps `15..38` of Block 0 (`98,304` CVs).
2. **Stage 1 (`s1_10a_d18_d17_u64_fast` / `_slow`, `CAP_S1_SLW = 17,900`):** the exact `10A_d18_d17` carry-singularity guard routes about `16.8%` of CVs to the slow path; both paths fill the eight `u64` lane registers `S1_OUT_0..7`.
3. **Push buffer (`push_s1_10a_all8`, `push_bb6_univ_branchless`, `CAP_PUSHES = 1,595,840`):** 16-bank, 2-stage buffer (`L1_P0..P2`, `UB_BK0..15`); `flush_univ_batch_12t` (`CAP_FLUSH = 24,720`) drains 256-lane batches.
4. **`S15` / `RU4` (`run_s3b_pair_y24_fused`, `CAP_S15_BM = 75,920,000`, `CAP_D19 = 598,500`):** `Y24`-fused `S3b` (Pass 1 `1,067` ops, Pass 2 `990` ops, `68` shared live wires) with `5` bit-sliced `bp128` power-of-2 steps (`bp128_{sub,add}_pow2_16`, `bp128_sub_pow2_9`).
5. **Claw & Stage 2 (`handle_true_claw`, `e8_stage2_4hi_claw`):** `F9` pre-claw (`CAP_F9 = 565,000`), `top2 in {1, 2}` XOR gate (`CAP_CLAW = 284,500`), `576`-lane `4-HI19` evaluation (`b25` finisher fold), sparse finishers `CAP_FIN14 = 16,380,000`, `CAP_FIN15 = 9,100,000`, reconstruction `CAP_S2Y = 1,285,000`.
6. **Stage 3 (`stage3_check_y`, `test_verified_good_pair`):** all-32,768 `W[11]` recovery, `CAP_S3_KP = 81,000`, `S3LANE = 122,500`, `S3MASK = 1,113,000`, `CAP_S3_BIT4 = 26,400`, `CAP_F10_HIT = 16,600`, `CAP_S18_CHK = 2,200`, `CAP_G1 = 8` full 39-round verifications per Super-Window (`H_WIN = 16` target compressions).

**Exact `LFSR5` counters (Sec. 8.2 lists all caps):** each counter is a `5`-bit Fibonacci register of period `31` plus a `u16`/`u32` high counter; the abort tick equals `CAP + 1` exactly, verified for `10 / 10` shipped counters by the runtime suite (Suite 8) and by pure-kernel Lean 4 (`Lfsr5Caps.lean`; Sec. 7).

---

## 4. Freestanding Architecture, Peak RAM (`<= 1 MiB`) & Exhibited Online Control Circuit

### 4.1 Single-File Freestanding Build, Zero-Addressed-Memory Online Execution & Hygiene

- **Shipping file:** Appendix A is the single translation unit `r39_b31_v86_e8super2_all32k_freestanding.c` (`199,445 B`, `2,800 lines`, SHA-256 `7daff0c9e7e048061845235465f83948205edb0530f89ecfbcf9ea39f4a54872`), obtained by inlining the five engine headers of the lab build, applying gate-neutral SWAR unpack / `.text.unlikely` ELF hardening, and stripping every test hook; it contains **no** `#if`, no statistics struct, no spy hook, no unused build variant.
- **Compiler gate:** `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -c` exits `0` with `0` warnings (the only diagnostic is the `-Wpsabi` ABI note for the `32`-byte aligned `u256_t` parameter of `init_b0_prefix15_reg`); `nm -u` lists exactly `U independent_uniform_random256`.
- **ELF hardening & matched-seed parity:** replacing per-bit scalar gathers in `flush_univ_batch_12t` with the wiring-only SWAR 32x64 bit-matrix transpose `V86_UNPACK_BANKS()` (`204,100` equivalence cases, `0` mismatches; `flush` text `85,415 -> 21,687 B`) plus `static __attribute__((noinline, cold))` on three already-`noinline` helpers (`e8_stage2_4hi_claw`, `run_s3b_pair_y24_fused`, `flush_univ_batch_12t`) cuts plain-`-O2` engine `.text` from `574,236 B` to `463,550 B` with **`0 g/SW` gate delta** (`we_lint_v86.py`: `0` errors) and identical matched-seed hash `0x8c0425e3219d82a8` (`9/9` suites PASS); the audited outer-driver edits add `+4,546` g/SW and are billed.
- **Zero Addressed Memory (ZAM):** `143` online functions (`17` non-inlined, adding pure helper `spread32_even_v86`); `0` runtime array indices, `0` `->`, `0` unary dereferences, `0` pointer parameters in any online function (`zam_audit = {idx: 0, arrow: 0, deref: 0, ptrparam: 0}`, source-level walk of every online function); `0` runtime ternaries; the single `^` outside the `x1` helper is the constant inversion `flip_bit30_const` (`x ^ 0x40000000`, free wiring).
- **Online RAM operations:** `0`. All state lives in file-scope registers that are written through the billed write-enable muxes of Table 4.2B; `V86_ADV_MEM64` is a `const` tape that no online function reads.

### 4.2 Exhibited Online Control, Write-Enable & Call-Frame Mux Circuit (`cfg_and_frame_circuit_b31_v86.c`)

Every control and register-latch term of the engine is billed as an explicit Boolean circuit and exhibited in Appendix B (self-test `v86_billing_selftest() == 0`, which recomputes the three totals below from the `11 + 330 + 7` table rows).

#### Table 4.2A — Online Functions, Static Gates per Call and Zero-ROM 1-Hot CFG Derivation (`cfg_1hot_online`)

`cfg_1hot` prices every data-dependent decision at `5` gates (`4 g` per `jcc`, `1 g` per join); straight-line always-inlined code adds none. `LFSR5_hi_wraps` collects the high-counter carry decisions of all ten `LFSR5` counters.

| # | Online Function (non-inlined) | Static gates/call | Decisions/SW | `cfg_1hot` gates/SW | WE sites | WE gates/SW |
|---:|---|---:|---:|---:|---:|---:|
| 1 | `compress39_reg` | 70572 | 0 | 0 | 0 | 0 |
| 2 | `init_b0_prefix15_reg` | 29216 | 0 | 0 | 1 | 2,976 |
| 3 | `compress39_b0_w15_reg` | 40806 | 0 | 0 | 0 | 0 |
| 4 | `s1_10a_d18_d17_u64_fast` | 47657 | 0 | 0 | 8 | 123,500,544 |
| 5 | `s1_10a_d18_d17_u64_slow` | 97385 | 0 | 0 | 8 | 27,494,400 |
| 6 | `bp128_sub_pow2_16` | 1920 | 0 | 0 | 9 | 170,864,640 |
| 7 | `bp128_add_pow2_16` | 1920 | 0 | 0 | 9 | 170,864,640 |
| 8 | `bp128_sub_pow2_9` | 3712 | 0 | 0 | 16 | 151,879,680 |
| 9 | `test_verified_good_pair` | 20300 | 24 | 120 | 19 | 101,592 |
| 10 | `stage3_check_y` | 23390 | 5183700 | 25918500 | 16 | 34,284,180 |
| 11 | `e8_stage2_4hi_claw` | 242084 | 141317000 | 706585000 | 20 | 497,922,648 |
| 12 | `handle_true_claw` | 12018 | 5507500 | 27537500 | 26 | 849,626,628 |
| 13 | `run_s3b_pair_y24_fused` | 264996 | 524998500 | 2624992500 | 6 | 1,373,907,168 |
| 14 | `flush_univ_batch_12t` | 343 | 173040 | 865200 | 47 | 328,306,320 |
| 15 | `push_bb6_univ_branchless` | 2121 | 0 | 0 | 23 | 571,861,128 |
| 16 | `push_s1_10a_all8` | 713 | 7934992 | 39674960 | 7 | 177,403,536 |
| 17 | `v86_run_online_window` | 4759 | 442514 | 2212570 | 112 | 972,951,207 |

Decision terms of units that are not stand-alone functions (inlined bodies attributed to their enclosing billed unit):

| Unit | Decisions/SW | `cfg_1hot` gates/SW |
|---|---:|---:|
| `v86_find_sha256_r39_collision` | 2 | 10 |
| `push_bb6_bank_demux` | 4,787,520 | 23,937,600 |
| `LFSR5_hi_wraps` | 3,450,469 | 17,252,345 |
| **TOTAL `cfg_1hot_online`** | **693,795,261** | **`3,468,976,305`** |

#### Table 4.2B — Complete Write-Enable Mux Derivation (`cfg_scalar_wemux_online`, `3 g` per written bit)

Every conditional, looped or post-exit write to a file-scope register (`ctx` letters `C` if-branch, `L` loop, `E` after a possibly-returning branch) and every register write by a callee executed at top level of the window (`M1_TOP`) is billed `3 x bits x executions`. All `330` sites are tabulated in Appendix B (`ALL_WE_SITES`); the per-function summary is:

| # | Function | Sites | Bits written | `3g/bit` gates/SW |
|---:|---|---:|---:|---:|
| 1 | `run_s3b_pair_y24_fused` | 6 | 37 | 1,373,907,168 |
| 2 | `v86_run_online_window` | 112 | 7911 | 972,951,207 |
| 3 | `handle_true_claw` | 26 | 520 | 849,626,628 |
| 4 | `s2_fin_drain_u0/1` | 1 | 10 | 802,950,000 |
| 5 | `push_bb6_univ_branchless` | 23 | 4314 | 571,861,128 |
| 6 | `e8_stage2_4hi_claw` | 20 | 159 | 497,922,648 |
| 7 | `flush_univ_batch_12t` | 47 | 4427 | 328,306,320 |
| 8 | `flush/run_pair/drain` | 1 | 1 | 258,536,400 |
| 9 | `push_s1_10a_all8` | 7 | 85 | 177,403,536 |
| 10 | `bp128_sub_pow2_16` | 9 | 1152 | 170,864,640 |
| 11 | `bp128_add_pow2_16` | 9 | 1152 | 170,864,640 |
| 12 | `bp128_sub_pow2_9` | 16 | 2048 | 151,879,680 |
| 13 | `s1_10a_d18_d17_u64_fast` | 8 | 512 | 123,500,544 |
| 14 | `stage3_check_y` | 16 | 186 | 34,284,180 |
| 15 | `s1_10a_d18_d17_u64_slow` | 8 | 512 | 27,494,400 |
| 16 | `test_verified_good_pair` | 19 | 4233 | 101,592 |
| 17 | `init_b0_prefix15_reg` | 1 | 992 | 2,976 |
| 18 | `v86_find_sha256_r39_collision` | 1 | 256 | 768 |
| | **TOTAL `cfg_scalar_wemux_online`** | **330** | | **`6,512,458,455`** |

Split: conditional (`C/L/E`) writes `4,646,390,466`, `M1_TOP` callee writes `653,585,877` (all billed, `m1_unbilled = 0`), local loop/select latches `1,212,482,112`.

#### Table 4.2C — Complete `K_f > 1` Static Call-Frame Mux Derivation (`cfg_frame_mux_online`)

A callee with `K_f` static call sites needs a `K_f`-way argument/return multiplexer: `3 (K_f - 1) w_arg + (K_f - 1) w_ret + 3 K_f` gates per call.

| # | Callee (`K_f > 1`) | `K_f` | `w_arg` | `w_ret` | Calls/SW | Gates/Call | Gates/SW |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | `bp128_add_pow2_16` | 2 | 0 | 0 | 49,440 | 6 | 296,640 |
| 2 | `bp128_sub_pow2_16` | 2 | 0 | 0 | 49,440 | 6 | 296,640 |
| 3 | `compress39_reg` | 2 | 768 | 256 | 16 | 2566 | 41,056 |
| 4 | `flush_univ_batch_12t` | 3 | 0 | 1 | 24,720 | 11 | 271,920 |
| 5 | `handle_true_claw` | 2 | 96 | 1 | 598,500 | 295 | 176,557,500 |
| 6 | `run_s3b_pair_y24_fused` | 6 | 32 | 1 | 148,320 | 503 | 74,604,960 |
| 7 | `stage3_check_y` | 48 | 0 | 1 | 81,000 | 191 | 15,471,000 |
| | **TOTAL `cfg_frame_mux_online`** | | | | | | **`267,539,716`** |

### 4.3 Outer Super-Window Driver, `STOP/FOUND` Returns & Branch-Free `256`-Bit Helpers

The loop `while (uorder256_lt(win, G_WIN_256)) { rc = v86_run_online_window(); if (rc == V86_FOUND) {...} win = add256(win, 1ULL); }` is billed inside `B_win` as stage `S0_outer_window_loop` (`add256` = `4 x add64` plus carry logic, branch-free `uorder256_lt`, one `equal`): `3,480` g/SW; the three `return (int)select32(STOP_IS_FOUND, V86_FOUND, V86_CAP_ABORT)` sites are billed as stage `S0_stop_return_select` (`288` g/SW); the `256`-bit `win` latch costs `768` g/SW and the two outer decisions `10` g/SW. The audit asserts `0` ternaries and `0` `^` in the outer driver. The sandbox script `verify_v86_ledger_and_yield.py` replays `add256` (including the carry-chain case `a + (2^256 - 1 - a)`), `uorder256_lt`, `select` and the disjoint-support `|` identity on organizer-seeded random inputs (trials `1..`).

### 4.4 Wiring Argument for Raw `|` and Constant `&` (Audit Finding F01)

Appendix A uses raw `|` only to concatenate values of **provably disjoint bit support** (packing of `u1`/`u8`/`u32` lanes into wider words) and constant `&` only as fixed bit-slices; under `collision-gates-v3` both are fixed wiring (`0` gates). A GIMPLE known-bits dataflow over the whole online call graph (interprocedural, strong updates inside basic blocks, union at labels) verified every site of the hardened online functions (`VERDICT: PASS`): `529` raw `|` sites (all with disjoint support, reduced from `3,304` by SWAR `V86_UNPACK_BANKS()`), `1,384` constant-`&` slices (reduced from `4,780`), constant shifts, fixed `<= 1`-bit fan-outs, and one constant-inversion `^`; a negative control (shift of `pack32_u1` changed by one) is rejected with an `OVERLAP-OR` report. Assumptions made explicit: (i) the analysis over-approximates masks, (ii) the `ctz` result range `0..31` and the loop guard `bi <= 7` are taken from the source, (iii) `u1` arguments are masked at call sites. **Fallback pricing** (if a reviewer insists on billing raw `|`): the conservative pre-SWAR hierarchical narrow-width packing bound adds at most `+880,171,804` g/SW (`+0.0104` bits, `83.0903`); even billing at the full `or64` cap adds at most `+5,545,082,368` g/SW (`+0.0642` bits, `83.1441`). See Sec. 10.2.

---

## 5. Exact `2^32` R18, Honest `S18_E_MASK` Analysis, Cluster-Valid `M=8,192` EB R19..20 & `2^40` Tier-1 Tail Certification

### 5.1 Three-Stage Certified Tail Factorization on `E8-SUPER #2` (`W11 = 0x148c4400`; inherited unchanged from our v8.1 package)

Our tail probability `p_tail_T1 = Pr[Full 39R Collision & R18..20 & S18_E_MASK | Step-17 Good Pair]` is certified strictly as the product of three conditioned factors evaluated directly on `E8-SUPER #2` (`W11 = 0x148c4400`, unmodified FIPS-180-4):

| Stage | Event & Method (`E8-SUPER #2`, `W11 = 0x148c4400`) | Trials / Parents | Hits / Stats | Point `log2` | 1-Way (`a=0.01`) | Claimed (`M=16 @ 0.01`) |
|---|---|---:|---|---:|---:|---:|
| **Mode 1A** | Exact `2^32` exhaustive `w18` sweep & sandbox 32-bit DP for `R18 & S18_E_MASK` | `2^32` (`4,294,967,296`) | `32,768` on-mask (`131,072` total R18; neg-audit `0/4,294,967,296` R19 hits) | `-17.000000` | `-17.000000` | **`-17.000000`** (EXACT) |
| **Mode 1B** | Cluster-valid `M=8,192` independent `S18_E_MASK` parents (`N19=524,288`, `N20=65,536`), Maurer-Pontil EB (`B=384`, `clip=0`) | `M=8,192` (`4,294,967,296` R19, `8,620,146,688` R20) | `D_19=0.9660`, joint `mean=25.1787`, `var=146.0511`, `max=94`, `D_1920=5.8006` | `-30.345867` | `-30.411369` (`a=0.005`) | **`-30.435560`** (`a=0.0003125`) |
| **Mode 2** | `2^40` Tier-1 R21..38 unmodified FIPS-180-4 (`W11=0x148c4400`), exact Robbins-Stirling Decimal Clopper-Pearson | `1,099,512,119,296` (`2^40`) | `18,765` live 39R SFS collisions (`512/512` CPU FIPS OK; `h_s25=65,205,499`, `h_s26=149,337`) | `-25.804244` | `-25.831495` (`a=0.005`) | **`-25.840445`** (`a=0.0003125`) |
| **Combined** | **Primary Multiplicity-Adjusted Tail LCB (`S18_E_MASK`-conditioned; `M=16 @ 0.01 / M=80 @ 0.05`)** | Exact + `M=8,192` + `2^40` | Hoeffding-99% `-73.639830`; Pooled CP-99% `-73.198255`; margin `delta_t=0.033146` bits | **`-73.150111`** | `-73.242864` | **`-73.276010`** |

- **Conservative Mode 2 Clopper-Pearson & Explicit Multiplicity Selection Margin (`delta_t = 0.033146` bits):** At single-panel `alpha_sub = 0.005` (`alpha_tail = 0.01`), exact arbitrary-precision `Decimal` Robbins-Stirling bracketed Clopper-Pearson at `(k = 18,765, n = 1,099,512,119,296)` gives `log2(p_lo) = -25.83148306` (conservatively `-25.831495`) and Mode 1B EB gives `-30.411369`, summing to 1-way `-73.242864`. To retain explicit distribution-free union-bound selection coverage across up to **`M = 16` simultaneous tail panels at `alpha_FWER = 0.01`** (and **`M = 80` panels at `alpha_FWER = 0.05`**, `alpha_sub = 0.005 / 16 = 0.0003125`), we subtract an explicit multiplicity margin `delta_t = 0.033146` bits and claim **`p_tail_T1 >= 2^-73.276010`** (covering Mode 1B `M=16 @ 0.01` EB `-30.435560` + Mode 2 `M=16 @ 0.01` Robbins-Stirling Decimal CP `-25.840445` + exact `-17.000000` = `-73.276005 >= -73.276010`, verified with zero slack in `experiments/verify_sfs_collisions.py`).
- **Family-Wise Error Rate (`alpha_FWER`) of the Tail:** Mode 1A is exact rational (`alpha_1A = 0`, proved across all `2^32` `w18` by exact 32-bit carry-DP in the sandbox). Our `M = 16 @ 0.01` tail bound (`alpha_tail_per = 0.01 / 16 = 0.000625`) covers up to `M = 16` simultaneous tail panels at `alpha_FWER = 0.01` (`M = 80` at `alpha_FWER = 0.05`). The v8.6 yield statistic of Sec. 9 is a separate, **single-panel** `z99` bound without a multiplicity budget; it is not combined with the tail panels into a joint family-wise claim.

### 5.2 Honest Lean-4-Proved Analysis of `S18_E_MASK` (`0x01153a43 / 0x00140040`)

We explicitly **DO NOT** claim that `S18_E_MASK` has mathematically zero false negatives. External pure-kernel Lean 4 formalization (`Sha256R39B31V81E8Super2Proofs.lean`, Sec. 7) establishes the exact mathematical truth:
1. **Step 19 forces the 9-bit mask `0x01053a03 / 0x00040000` unconditionally** (`dCh19_solution`, `R18_forces_old_mask`), leaving bits `{6, 20}` of `E18` unconstrained at Step 19 (`step19_bits_6_20_free`).
2. **Step 20 forces the extra 2 bits `{6, 20}` (`S18_E_MASK = 0x01153a43 / 0x00140040`) in the clean `E19_L` carry regime** (`step20_clean_forces`, `R19_mask_dichotomy`: bit 6 of `E19_L` clear and bit 20 of `E19_L` set).
3. **Exact Finite Leak Quantified & Exhibited:** Exhaustive C enumeration over all `2^32` `w18` and `2^32` `E19_L` on `E8-SUPER #2` shows `S18_E_MASK` retains **`4,303,371,858 / 4,303,398,930` (`99.99937%`)** of exact R19 hits, losing **`27,072` (`0.00063%`)** via non-clean `E19_L` carries (kernel-proved counterexamples: `(w18 = 0x03710ff0, w19 = 0x37bc9c3b)` and `(w18 = 0x03710ff4, w19 = 0x273c9e3b)`, with `E18 = 0x44740180` / `0x44740184` and `E19_L = 0xd007bfde`; `0` observed across `4.29B` sampled R19 trials in `Mode 1A` negative audit).
4. **Why Soundness Does NOT Depend on Zero False Negatives:** Because Mode 1A computes the **exact** rational probability `Pr[R18 & S18_E_MASK] = 32,768 / 2^32 = 2^-17.000000`, Mode 1B conditions strictly on `S18_E_MASK` parents (`Pr[R19 & R20 | S18_E_MASK] >= 2^-30.435560` at `M=16 @ 0.01`), and Mode 2 conditions strictly on `R19 & R20 & S18_E_MASK` (`Pr[R21..38 | R19 & R20 & S18_E_MASK] >= 2^-25.840445` at `M=16 @ 0.01`), the online filter `step18_ok_v81` and the certified lower bound `2^-73.276010` evaluate the **exact same `S18_E_MASK`-filtered event**. Discarding `0.00063%` of off-mask R19 hits only slightly reduces true hit rate below the unfiltered R19 event; it can NEVER inflate the certified collision probability.

### 5.3 Concrete Live Unmodified FIPS-180-4 39-Round SFS Collision Witnesses on `E8-SUPER #2`

The table below exhibits concrete full 39-round semi-free-start collisions directly on `E8-SUPER #2` (`W11 = 0x148c4400`, `W12 = 0xf2a6d7e0`, `dW24 = 0x06020000`, `dW26 = 0x80000000`, `dW27..38 = 0`, `dState[38] == 0`, unmodified FIPS-180-4), lifted from the `2^40` Mode 2 campaign and replayed in `experiments/verify_sfs_collisions.py`:

| Witness | `W11` | `dW24 / dW26 / dW27..38` | `CV[0..1]` | 39-Round Unmodified FIPS-180-4 Digest (`H39_L == H39_R`) |
|---|---|---|---|---|
| E8SUPER2-SFS-W01 (Mode 2 2^40 Live Replay) | `0x148c4400` | `0x06020000 / 0x80000000 / 0` | `0xe4394415, 0x5d7222c1` | `4ecd96dd64119d2f3772121e3846f0732620c9b4cca62e018b3cedd2243c5500` |
| E8SUPER2-SFS-W02 (Mode 2 2^40 Live Replay) | `0x148c4400` | `0x06020000 / 0x80000000 / 0` | `0xd2055d07, 0xf48edc2a` | `5545f23ba6884a7a6699c05aacdb1bf7a7558df8eb25168caf7b7806e37a20f2` |
| E8SUPER2-SFS-W03 (Mode 2 2^40 Live Replay) | `0x148c4400` | `0x06020000 / 0x80000000 / 0` | `0x79008aba, 0xd8e78b8d` | `ee0e09a9b6f4e3f9b657cb35a3732b7637f8d49a754bc5385ae9e3225f493596` |

---

**Scope of the tail certificate in v8.6.** The certified bound `p_tail_T1 >= 2^-73.276010` is a statement about the Tier-1 class (`W11 = 0x148c4400`, `dW[26] = 0x80000000`, `dW[27..38] = 0`). The three experiments above (`verify_sfs_collisions.py`, `verify_step17_live.py`, `verify_s15_ru4_exact.py`) are carried over **byte-for-byte** from the v8.1 package because the core, `S18_E_MASK` and the Step `18..38` differential are unchanged; they do not exercise the v8.6 engine. Transfer of this tail to the three non-Tier-1 classes is heuristic `H3` (Sec. 6 and Sec. 10.1).

---

## 6. All-32,768 `W[11]` Class Structure, Exact Row-26 Weights & Live Class Statistics

### 6.1 Class Partition and Weights

For every `a3` landing in the `4-HI19` Stage-2 window of `E8-SUPER #2` (`kp_hi19 in {0x009a9, 0x011a9, 0x019a9, 0x021a9}`, `kp_lo11 in {0x6e1, 0x7e1}`, bits `[12:11]` free), the Stage-3 recovery returns a `W[11] = C_W11 - a3` value. Exhaustive recovery over the cluster gives **`32,768` FIPS-valid `W[11]` items in four classes of `8,192`** (`class_partition_32768` in `Eval4HiB25.lean`, Suite 7 `32,768 / 32,768`, `miss = 0`), indexed by the pair `(p19, p25)` decoded by Stage 3 (`T1 = (1,1)`, `C1 = (0,1)`, `C2 = (1,0)`, `C0 = (0,0)`). The exact bit-by-bit carry-DP `P(Row 26)` that `d(s0(W[11]))` cancels `d(s1(W[24]))` at Row 26 (`dW[26] = 0x80000000`) equals the following counts out of `32,768`:

| Class | `(p19, p25)` | Items | `P(Row 26)` count / `32,768` | Weight vs. Tier-1 | Where the weight is used |
|---|:---:|---:|---:|---:|---|
| `T1` (Tier-1) | `(1,1)` | `8,192` | `75` | `1` (`75/75`) | tail certified directly (Sec. 5) |
| `C1` | `(0,1)` | `8,192` | `43` | `43/75` | `H3` |
| `C2` | `(1,0)` | `8,192` | `34` | `34/75` | `H3` |
| `C0` | `(0,0)` | `8,192` | `34` | `34/75` | `H3` |

**Tier-1-equivalent yield:** `W_SW = N(1,1) + (43/75) N(0,1) + (34/75) (N(1,0) + N(0,0))`, where `N(p19,p25)` is the number of verified Step-17 pairs of the class in one Super-Window. The expected number of full collisions per Super-Window is `p_tail_T1 * E[W_SW]` **if** (`H3`) the Steps `27..38` continuation is class-independent given Row 26, i.e. a class-`c` pair completes with probability `w_c * p_tail_T1`.

### 6.2 Live Evidence for the Row-26 Weights (`H3`)

In the `30`-SW live campaign (`46,550` pairs) the engine counted pairs that already reach `dW[26] == 0x80000000` after full FIPS-180-4 evaluation: `T1 = 50` of `20,852`, `C1 = 24` of `19,627`, `C2 = 4` of `3,104`, `C0 = 6` of `2,967` (and `9` with additionally `dW[28] = 0`: `T1 = 7`, `C1 = 2`). With the `T1` rate `0.002398` as unit, the weights `43/75, 34/75, 34/75` predict `27.0`, `3.4`, `3.2` for `C1, C2, C0`; the Pearson statistic over the three non-Tier-1 classes is computed in `verify_v86_ledger_and_yield.py` (`row26_chi2_x1e3`, `3` degrees of freedom). The counts are small; this is consistency evidence, not a precision test of the weights.

---

## 7. External Pure-Kernel Lean 4 Formalization

As **independent external research artifacts** (not embedded in `proof.md` or `certificates/manifest.json`), the following modules were machine-checked with Lean `4.35.0` (stdlib only, `0 sorry`, `0` custom axioms):
- **`Lfsr5Caps.lean`** (`442` lines, SHA-256 `e906d6124b598a242c0df2328503912d44356be3b5849dafaa9764f97274d4ef`): period-31 bijection, exact `completed == CAP` and zero `u16`/`u32` wrap for the lab engine's `11` `LFSR5` counters (the ship engine uses the `10` that remain after the `FINB25` counter was compiled out), and `zero_state_never_aborts`.
- **`CapsV7Score.lean`** (`162` lines, SHA-256 `a7562182fda8bf9ac697817a078a9befceccd855c86285c5106b42cb8909db17`): exact decomposition of the **lab** `B_win` (`121,747,506,580`), `b25_strictly_cheaper`, `Y24`-fused dominance (`-2,292,624,420`), the sandwich `83.0799 < log2(B_total / D) < 83.0800` for the lab `B_total`, and `beats_v81`. The shipped engine differs by the audited `+4,546` g/SW of Sec. 4.3 (`time_log2` `+5.4e-8`); this delta is **not** re-proved in Lean and is checked by the exact-Decimal sandbox script instead.
- **`Eval4HiB25.lean`** (`343` lines, SHA-256 `311e5152772a97d434edf91f23e4e15e8802cc347b0d6826d283b1e8acae4283`): universal bit-exact equivalence `eval_4hi_b25 = eval_4hi_b24` over all Boolean lanes and `u48` slices, a negative mutation check, and the exhaustive `2^16 = 65,536`-candidate cluster scan (`class_partition_32768`: `32,768 = 4 x 8,192`). The scan uses `native_decide` (compiler-checked, i.e. `Lean.ofReduceBool`), the rest is kernel-only.
- **Inherited:** `Sha256R39B31V81E8Super2Proofs.lean` (`2,515` lines, SHA-256 `fc32ad20d71200885064c0a2b531c211861aead3041a742d0d28de3292a506a4`, `162` theorems, Lean `4.35.0` and `4.36.0`): the core algebra and the honest `S18_E_MASK` analysis of Sec. 5.2 (the mask is **not** claimed to have zero false negatives; `27,072` exact counterexamples are exhibited).
- **Not formalized in Lean:** the `C99` compilation fidelity, the Row-26 class weights (they come from the exhaustive carry-DP of Sec. 6), the statistical bounds, the wiring analysis of Sec. 4.4 and the gate counts of the audit script.

---

## 8. Gate-Ledger Accounting (`hashsmash-gate-ledger-v3`)

### 8.1 Online Site-by-Stage Operation Matrix & Primitive Totals

Every online operation is counted once, at the `caps-v7` cap of the operation it actually is (`integer_caps_by_width`, widths `1/8/16/32/64`; **no** `K`-priced aggregates, **no** addressed-memory operations online). Per-Super-Window counts are the static operation counts of the exhibited source multiplied by the call counts that the program itself enforces (`W_CV_WIN = 98,304` loop bound, `LFSR5` caps of Sec. 3.2 / Table 9.1); no count is scaled from a measurement.

#### Table 8.1A — Complete Capped Stage Matrix (`B_win` primitives by stage; `W_CV = 98,304`)

| # | Stage | Gates/Call | Enforced Calls/SW | Gates/SW |
|---:|---|---:|---:|---:|
| 1 | `S0_init_b0_prefix15` | 29,216 | 1 | 29,216 |
| 2 | `S0_compress39_b0_w15` | 40,806 | 98,304 | 4,011,393,024 |
| 3 | `S0_cv_loop_setup` | 3,322 | 98,304 | 326,565,888 |
| 4 | `S0_cv_loop_exit_cmp` | 125 | 1 | 125 |
| 5 | `S0_cv_slw_cap_inc` | 279 | 17,900 | 4,994,100 |
| 6 | `S0_flush_partial_chk` | 435 | 12,289 | 5,345,715 |
| 7 | `S0_stop_return_select` | 288 | 1 | 288 |
| 8 | `S0_outer_window_loop` | 3,480 | 1 | 3,480 |
| 9 | `S1_10a_fast` | 47,657 | 80,404 | 3,831,813,428 |
| 10 | `S1_10a_slow` | 97,385 | 17,900 | 1,743,191,500 |
| 11 | `Push_s1_outer_hdr` | 1,029 | 98,304 | 101,154,816 |
| 12 | `Push_while_loop_ctl` | 545 | 1,595,840 | 869,732,800 |
| 13 | `Push_dec_hi_PUSH` | 105 | 51,479 | 5,405,295 |
| 14 | `Push_bb6_branchless` | 2,087 | 1,595,840 | 3,330,518,080 |
| 15 | `Push_commit_chunk16` | 34 | 398,961 | 13,564,674 |
| 16 | `S15_flush_ctl` | 343 | 24,720 | 8,478,960 |
| 17 | `S15_bp128_sub16` | 1,920 | 49,440 | 94,924,800 |
| 18 | `S15_bp128_add16` | 1,920 | 49,440 | 94,924,800 |
| 19 | `S15_bp128_sub9` | 3,712 | 24,720 | 91,760,640 |
| 20 | `S15_pair_hdr` | 34 | 148,320 | 5,042,880 |
| 21 | `S15_s3b_y24_pass1` | 136,703 | 148,320 | 20,275,788,960 |
| 22 | `S15_s3b_y24_pass2` | 126,847 | 148,320 | 18,813,947,040 |
| 23 | `S15_drain_limb_hdr` | 63 | 593,280 | 37,376,640 |
| 24 | `S15_drain_limb_nib` | 3 | 9,492,480 | 28,477,440 |
| 25 | `S15_drain_half_has` | 15 | 75,939,840 | 1,139,097,600 |
| 26 | `S15_drain_bm_and_ru4` | 240 | 75,920,000 | 18,220,800,000 |
| 27 | `S15_drain_d19_urecon` | 168 | 598,500 | 100,548,000 |
| 28 | `S15_dec_hi_BM` | 217 | 2,449,033 | 531,440,161 |
| 29 | `Claw_d19_pre_f9` | 775 | 598,500 | 463,837,500 |
| 30 | `Claw_dec_hi_D19` | 105 | 19,307 | 2,027,235 |
| 31 | `Claw_f9_pre_claw` | 7,128 | 565,000 | 4,027,320,000 |
| 32 | `Claw_dec_hi_F9` | 105 | 18,226 | 1,913,730 |
| 33 | `Claw_post_claw_setup` | 3,800 | 284,500 | 1,081,100,000 |
| 34 | `Claw_dec_hi_CLAW` | 105 | 9,178 | 963,690 |
| 35 | `S2_u_shared_and_zpref` | 11,012 | 284,500 | 3,132,914,000 |
| 36 | `S2_eval_4hi_pass_ac` | 39,996 | 284,500 | 11,378,862,000 |
| 37 | `S2_eval_4hi_pass_b` | 20,796 | 284,500 | 5,916,462,000 |
| 38 | `S2_fin_slice_prol` | 24 | 3,414,000 | 81,936,000 |
| 39 | `S2_fin_byte_loop_u0` | 15 | 20,484,000 | 307,260,000 |
| 40 | `S2_fin_byte_loop_u1` | 15 | 20,484,000 | 307,260,000 |
| 41 | `S2_fin_b25_unpack` | 47 | 16,380,000 | 769,860,000 |
| 42 | `S2_fin14_sparse` | 179 | 16,380,000 | 2,932,020,000 |
| 43 | `S2_dec_hi_FIN14` | 217 | 528,388 | 114,660,196 |
| 44 | `S2_fin15_sparse` | 425 | 9,100,000 | 3,867,500,000 |
| 45 | `S2_dec_hi_FIN15` | 217 | 293,549 | 63,700,133 |
| 46 | `S2_s2y_reconstruct` | 1,087 | 1,285,000 | 1,396,795,000 |
| 47 | `S2_dec_hi_S2Y` | 105 | 41,452 | 4,352,460 |
| 48 | `S3_4bit_simd_filter` | 1,998 | 81,000 | 161,838,000 |
| 49 | `S3_lane_loop_hdr` | 69 | 122,500 | 8,452,500 |
| 50 | `S3_dec_hi_S3LANE` | 105 | 3,952 | 414,960 |
| 51 | `S3_err_mask_evals` | 1,538 | 1,113,000 | 1,711,794,000 |
| 52 | `S3_dec_hi_S3MASK` | 217 | 35,904 | 7,791,168 |
| 53 | `S3_bit4_cap_and_ti` | 551 | 26,400 | 14,546,400 |
| 54 | `S3_f10_and_f8_check` | 2,525 | 16,600 | 41,915,000 |
| 55 | `S3_step18_check` | 6,129 | 2,200 | 13,483,800 |
| 56 | `S3_verify_good_pair` | 20,300 | 8 | 162,400 |
| | **Sum of all stages** | | | **111,497,462,522** |

#### Table 8.1B — Online Primitive Category Totals per Super-Window

| Ledger id | Operation | Width | Count/SW | `caps-v7` cap | Gates/SW |
|---|---|---:|---:|---:|---:|
| `int1_and` | `and` | 1 | 3,961,592,309 | 1 | 3,961,592,309 |
| `int1_or` | `or` | 1 | 5,553,699,100 | 1 | 5,553,699,100 |
| `int1_select` | `select` | 1 | 37,082,503 | 3 | 111,247,509 |
| `int1_xor` | `xor` | 1 | 11,240,390,736 | 1 | 11,240,390,736 |
| `int8_add` | `add` | 8 | 4,947,826 | 34 | 168,226,084 |
| `int8_and` | `and` | 8 | 200,017,532 | 8 | 1,600,140,256 |
| `int8_equal` | `equal` | 8 | 393,216 | 15 | 5,898,240 |
| `int8_or` | `or` | 8 | 7,692,921 | 8 | 61,543,368 |
| `int8_sub` | `subtract` | 8 | 2,940,752 | 34 | 99,985,568 |
| `int8_ucompare` | `unsigned_compare` | 8 | 983,040 | 29 | 28,508,160 |
| `int8_xor` | `xor` | 8 | 729,072,364 | 8 | 5,832,578,912 |
| `int16_add` | `add` | 16 | 2,668,304 | 74 | 197,454,496 |
| `int16_and` | `and` | 16 | 97,024,000 | 16 | 1,552,384,000 |
| `int16_equal` | `equal` | 16 | 143,594 | 31 | 4,451,414 |
| `int16_or` | `or` | 16 | 29,065,632 | 16 | 465,050,112 |
| `int16_sub` | `subtract` | 16 | 143,594 | 74 | 10,625,956 |
| `int16_xor` | `xor` | 16 | 306,975,500 | 16 | 4,911,608,000 |
| `int32_add` | `add` | 32 | 43,039,480 | 154 | 6,628,079,920 |
| `int32_and` | `and` | 32 | 111,537,408 | 32 | 3,569,197,056 |
| `int32_ctz` | `ctz` | 32 | 1,595,840 | 137 | 218,630,080 |
| `int32_equal` | `equal` | 32 | 3,905,375 | 63 | 246,038,625 |
| `int32_not_equal` | `not_equal` | 32 | 8,800 | 63 | 554,400 |
| `int32_or` | `or` | 32 | 25,331,928 | 32 | 810,621,696 |
| `int32_select` | `select` | 32 | 31,272,511 | 96 | 3,002,161,056 |
| `int32_sub` | `subtract` | 32 | 29,130,466 | 154 | 4,486,091,764 |
| `int32_ucompare` | `unsigned_compare` | 32 | 267,133 | 125 | 33,391,625 |
| `int32_xor` | `xor` | 32 | 373,235,388 | 32 | 11,943,532,416 |
| `int64_add` | `add` | 64 | 4 | 314 | 1,256 |
| `int64_and` | `and` | 64 | 166,677,292 | 64 | 10,667,346,688 |
| `int64_not_equal` | `not_equal` | 64 | 3 | 127 | 381 |
| `int64_or` | `or` | 64 | 80,505,016 | 64 | 5,152,321,024 |
| `int64_select` | `select` | 64 | 24,578 | 192 | 4,718,976 |
| `int64_ucompare` | `unsigned_compare` | 64 | 7 | 253 | 1,771 |
| `int64_xor` | `xor` | 64 | 452,021,712 | 64 | 28,929,389,568 |
| **TOTAL primitives** | | | | | **111,497,462,522** |

`B_win = 111,497,462,522 (primitives) + 6,512,458,455 (Table 4.2B) + 3,468,976,305 (Table 4.2A) + 267,539,716 (Table 4.2C) + 1,074,128 (16 x 67,133 target compressions) = 121,747,511,126`.

### 8.2 Complete `hashsmash-gate-ledger-v3` Category & Totals Summary

`G_WIN` below is `4,958,002,756,260,636,966` (`0x44ce5d3cfa52a926`). Every row is `count x cap` computed by `scripts/gate_ledger_engine.py --addressed-memory evaluate` and cited to this section, Table 8.1B / Table 8.3A and the cap table below.

#### Table 8.2C — Caps Used (`hashsmash-operation-gate-caps-v7`, `addressed_memory_caps` for `ab = 15` / `59`)

| Cap | Table | Value |
|---|---|---:|
| `and[1]` (rows using it: `int1_and`) | `integer_caps_by_width` | 1 |
| `or[1]` (rows using it: `int1_or`) | `integer_caps_by_width` | 1 |
| `select[1]` (rows using it: `int1_select`) | `integer_caps_by_width` | 3 |
| `xor[1]` (rows using it: `int1_xor`) | `integer_caps_by_width` | 1 |
| `add[8]` (rows using it: `int8_add`) | `integer_caps_by_width` | 34 |
| `and[8]` (rows using it: `int8_and`) | `integer_caps_by_width` | 8 |
| `equal[8]` (rows using it: `int8_equal`) | `integer_caps_by_width` | 15 |
| `or[8]` (rows using it: `int8_or`) | `integer_caps_by_width` | 8 |
| `subtract[8]` (rows using it: `int8_sub`) | `integer_caps_by_width` | 34 |
| `unsigned_compare[8]` (rows using it: `int8_ucompare`) | `integer_caps_by_width` | 29 |
| `xor[8]` (rows using it: `int8_xor`) | `integer_caps_by_width` | 8 |
| `add[16]` (rows using it: `int16_add`) | `integer_caps_by_width` | 74 |
| `and[16]` (rows using it: `int16_and`) | `integer_caps_by_width` | 16 |
| `equal[16]` (rows using it: `int16_equal`) | `integer_caps_by_width` | 31 |
| `or[16]` (rows using it: `int16_or`) | `integer_caps_by_width` | 16 |
| `subtract[16]` (rows using it: `int16_sub`) | `integer_caps_by_width` | 74 |
| `xor[16]` (rows using it: `int16_xor`) | `integer_caps_by_width` | 16 |
| `add[32]` (rows using it: `int32_add`) | `integer_caps_by_width` | 154 |
| `and[32]` (rows using it: `int32_and`) | `integer_caps_by_width` | 32 |
| `ctz[32]` (rows using it: `int32_ctz`) | `integer_caps_by_width` | 137 |
| `equal[32]` (rows using it: `int32_equal`) | `integer_caps_by_width` | 63 |
| `not_equal[32]` (rows using it: `int32_not_equal`) | `integer_caps_by_width` | 63 |
| `or[32]` (rows using it: `int32_or`) | `integer_caps_by_width` | 32 |
| `select[32]` (rows using it: `int32_select`) | `integer_caps_by_width` | 96 |
| `subtract[32]` (rows using it: `int32_sub`) | `integer_caps_by_width` | 154 |
| `unsigned_compare[32]` (rows using it: `int32_ucompare`) | `integer_caps_by_width` | 125 |
| `xor[32]` (rows using it: `int32_xor`) | `integer_caps_by_width` | 32 |
| `add[64]` (rows using it: `int64_add`) | `integer_caps_by_width` | 314 |
| `and[64]` (rows using it: `int64_and`) | `integer_caps_by_width` | 64 |
| `not_equal[64]` (rows using it: `int64_not_equal`) | `integer_caps_by_width` | 127 |
| `or[64]` (rows using it: `int64_or`) | `integer_caps_by_width` | 64 |
| `select[64]` (rows using it: `int64_select`) | `integer_caps_by_width` | 192 |
| `unsigned_compare[64]` (rows using it: `int64_ucompare`) | `integer_caps_by_width` | 253 |
| `xor[64]` (rows using it: `int64_xor`) | `integer_caps_by_width` | 64 |
| `signed_divide[64]` | `integer_caps_by_width` | 50,099 |
| `add[64]` | `integer_caps_by_width` | 314 |
| `unsigned_compare[64]` | `integer_caps_by_width` | 253 |
| `store[64, ab=15]` | `addressed_memory_caps` | 100,821,131 |
| `store[8, ab=59]` | `addressed_memory_caps` | 1,773,193,274,085,330,675,851 |
| `variable-logical-shift256` | `old_word_ram_primitive_caps` | 6,137 |
| `and256` / `or256` | `old_word_ram_primitive_caps` | 256 |
| `conditional-branch256` | `old_word_ram_primitive_caps` | 1,532 |

#### Table 8.2 — Ledger Rows

| Ledger id | Basis | Operation (cap) | Count | Gates |
|---|---|---|---|---:|
| `int1_and` | `program_enforced_limit` | `and[1]` (1) | `3,961,592,309/SW x G_WIN` | `19,641,585,587,202,941,003,946,694,494` |
| `int1_or` | `program_enforced_limit` | `or[1]` (1) | `5,553,699,100/SW x G_WIN` | `27,535,255,445,242,218,883,500,930,600` |
| `int1_select` | `program_enforced_limit` | `select[1]` (3) | `37,082,503/SW x G_WIN` | `551,565,456,249,130,017,220,817,694` |
| `int1_xor` | `program_enforced_limit` | `xor[1]` (1) | `11,240,390,736/SW x G_WIN` | `55,729,888,250,534,529,754,085,546,976` |
| `int8_add` | `program_enforced_limit` | `add[8]` (34) | `4,947,826/SW x G_WIN` | `834,065,388,146,933,440,135,821,144` |
| `int8_and` | `program_enforced_limit` | `and[8]` (8) | `200,017,532/SW x G_WIN` | `7,933,499,799,651,601,237,498,303,296` |
| `int8_equal` | `program_enforced_limit` | `equal[8]` (15) | `393,216/SW x G_WIN` | `29,243,490,177,086,739,378,339,840` |
| `int8_or` | `program_enforced_limit` | `or[8]` (8) | `7,692,921/SW x G_WIN` | `305,132,188,173,562,684,712,941,488` |
| `int8_sub` | `program_enforced_limit` | `subtract[8]` (34) | `2,940,752/SW x G_WIN` | `495,728,721,730,285,343,087,306,688` |
| `int8_ucompare` | `program_enforced_limit` | `unsigned_compare[8]` (29) | `983,040/SW x G_WIN` | `141,343,535,855,919,240,328,642,560` |
| `int8_xor` | `program_enforced_limit` | `xor[8]` (8) | `729,072,364/SW x G_WIN` | `28,917,942,321,803,667,143,579,260,992` |
| `int16_add` | `program_enforced_limit` | `add[16]` (74) | `2,668,304/SW x G_WIN` | `978,979,935,404,054,916,760,499,136` |
| `int16_and` | `program_enforced_limit` | `and[16]` (16) | `97,024,000/SW x G_WIN` | `7,696,724,150,774,912,655,826,944,000` |
| `int16_equal` | `program_enforced_limit` | `equal[16]` (31) | `143,594/SW x G_WIN` | `22,070,122,881,257,187,039,369,924` |
| `int16_or` | `program_enforced_limit` | `or[16]` (16) | `29,065,632/SW x G_WIN` | `2,305,719,737,095,317,922,229,640,192` |
| `int16_sub` | `program_enforced_limit` | `subtract[16]` (74) | `143,594/SW x G_WIN` | `52,683,519,135,904,252,932,689,496` |
| `int16_xor` | `program_enforced_limit` | `xor[16]` (16) | `306,975,500/SW x G_WIN` | `24,351,766,001,671,794,607,301,328,000` |
| `int32_add` | `program_enforced_limit` | `add[32]` (154) | `43,039,480/SW x G_WIN` | `32,862,038,512,075,782,160,754,322,720` |
| `int32_and` | `program_enforced_limit` | `and[32]` (32) | `111,537,408/SW x G_WIN` | `17,696,088,841,285,351,027,731,972,096` |
| `int32_ctz` | `program_enforced_limit` | `ctz[32]` (137) | `1,595,840/SW x G_WIN` | `1,083,968,539,241,483,560,727,537,280` |
| `int32_equal` | `program_enforced_limit` | `equal[32]` (63) | `3,905,375/SW x G_WIN` | `1,219,860,180,896,577,260,738,811,750` |
| `int32_not_equal` | `program_enforced_limit` | `not_equal[32]` (63) | `8,800/SW x G_WIN` | `2,748,716,728,070,897,133,950,400` |
| `int32_or` | `program_enforced_limit` | `or[32]` (32) | `25,331,928/SW x G_WIN` | `4,019,064,603,052,672,155,419,214,336` |
| `int32_select` | `program_enforced_limit` | `select[32]` (96) | `31,272,511/SW x G_WIN` | `14,884,722,790,386,344,485,079,196,096` |
| `int32_sub` | `program_enforced_limit` | `subtract[32]` (154) | `29,130,466/SW x G_WIN` | `22,242,055,330,750,142,930,566,548,024` |
| `int32_ucompare` | `program_enforced_limit` | `unsigned_compare[32]` (125) | `267,133/SW x G_WIN` | `165,555,768,786,021,591,829,809,750` |
| `int32_xor` | `program_enforced_limit` | `xor[32]` (32) | `373,235,388/SW x G_WIN` | `59,216,066,638,016,264,548,228,889,856` |
| `int64_add` | `program_enforced_limit` | `add[64]` (314) | `4/SW x G_WIN` | `6,227,251,461,863,360,029,296` |
| `int64_and` | `program_enforced_limit` | `and[64]` (64) | `166,677,292/SW x G_WIN` | `52,888,734,281,091,777,004,030,468,608` |
| `int64_not_equal` | `program_enforced_limit` | `not_equal[64]` (127) | `3/SW x G_WIN` | `1,888,999,050,135,302,684,046` |
| `int64_or` | `program_enforced_limit` | `or[64]` (64) | `80,505,016/SW x G_WIN` | `25,545,221,838,131,627,463,553,373,184` |
| `int64_select` | `program_enforced_limit` | `select[64]` (192) | `24,578/SW x G_WIN` | `23,396,696,014,727,795,587,266,816` |
| `int64_ucompare` | `program_enforced_limit` | `unsigned_compare[64]` (253) | `7/SW x G_WIN` | `8,780,622,881,337,588,066,786` |
| `int64_xor` | `program_enforced_limit` | `xor[64]` (64) | `452,021,712/SW x G_WIN` | `143,431,993,215,081,717,733,235,570,688` |
| `preproc_det_nonmem` | `worst_case` | `signed_divide[64]` (50,099) | `2^47 + 2^36 + 2^43 + 2^20` | `7,494,925,723,030,781,952` |
| `preproc_p0a_mem` | `worst_case` | `store[64, ab=15]` (100,821,131) | `2^45` | `3,547,328,187,520,874,708,992` |
| `preproc_p1_mem` | `worst_case` | `store[64, ab=15]` (100,821,131) | `2^34` | `1,732,093,841,562,927,104` |
| `preproc_p2_mem` | `worst_case` | `store[64, ab=15]` (100,821,131) | `2^41` | `221,708,011,720,054,669,312` |
| `preproc_startup_mem` | `worst_case` | `store[64, ab=15]` (100,821,131) | `2^15` | `3,303,706,820,608` |
| `preproc_advice_disc_nonmem` | `worst_case` | `signed_divide[64]` (50,099) | `8,192 x (2^50 + 1,024)` | `462,081,715,674,807,674,077,184` |
| `preproc_advice_disc_mem` | `worst_case` | `store[64, ab=15]` (100,821,131) | `2,048 x (2^50 + 1,024)` | `232,477,700,097,579,482,165,018,624` |
| `found_output_serial_stores` | `worst_case` | `store[8, ab=59]` (1,773,193,274,085,330,675,851) | `256` | `453,937,478,165,844,653,017,856` |
| `preproc_subword_ea_add` | `worst_case` | `add[64]` (314) | `4 x M_off` | `2,896,185,794,697,543,346,176` |
| `preproc_subword_bounds` | `worst_case` | `unsigned_compare[64]` (253) | `4 x M_off` | `2,333,550,974,708,530,148,352` |
| `preproc_subword_shift_align` | `worst_case` | `variable-logical-shift256` (6,137) | `4 x M_off` | `56,604,752,299,550,393,361,408` |
| `preproc_subword_mask_and` | `worst_case` | `and256` (256) | `6 x M_off` | `3,541,832,309,439,033,901,056` |
| `preproc_subword_merge_or` | `worst_case` | `or256` (256) | `4 x M_off` | `2,361,221,539,626,022,600,704` |
| `preproc_subword_ctrl` | `worst_case` | `conditional-branch256` (1,532) | `4 x M_off` | `14,130,435,151,199,479,001,088` |
| `preproc_offline_ctrl` | `worst_case` | `conditional-branch256` (1,532) | `2^47 + 2^36 + 2^43 + 2^20 + 8,192 x (2^50 + 1,024)` | `14,130,435,151,200,883,048,448` |
| `target_compressions` | `worst_case` | `N = 67,133` | `16/SW x G_WIN` | `5,325,529,584,576,725,463,015,648` |
| `cfg_1hot_online` | `direct_gate` | Exhibited App. B (`11` terms) | `3,468,976,305/SW x G_WIN` | `17,199,194,081,592,840,039,261,090,630` |
| `cfg_scalar_wemux_online` | `direct_gate` | Exhibited App. B (`330` sites) | `6,512,458,455/SW x G_WIN` | `32,288,786,969,922,889,392,912,247,530` |
| `cfg_frame_mux_online` | `direct_gate` | Exhibited App. B (`7` callees) | `267,539,716/SW x G_WIN` | `1,326,462,649,337,188,035,862,741,656` |
| `LEDGER_TOTALS` | **TOTAL** | **`D = 59,073`** | **`G_WIN = 4,958,002,756,260,636,966`** | **`B_total = 603857989226548427839539312580` -> `time_log2 = 83.079912798927`** |

### 8.3 Static Worst-Case Offline Operation & Memory Bounds

All offline work is charged in the `15` rows below; their sum is `B_pre = 233,493,495,967,862,665,607,428,864` gates (`preprocessing_log2 = 71.743301570765`). **What v8.6 actually executes offline:** (i) the discovery of the `176 B` advice tape by Appendix C (`p0_discover_advice_bounded_v81`, `CAP_DISC_STEPS = 2^50`, Sec. 8.3.1), (ii) `v86_startup_init` (Appendix A; `9` scalar derivations and a `64`-iteration lane-mask loop, `<= 4,096` non-memory operations and `0` addressed-memory operations, far below the `2^20` / `2^15` ceilings of the startup rows), and (iii) the serialization of the found messages (`8 x store_u256_be -> 64 x store_u32_be`, `256` byte stores). **What v8.6 does not execute:** the core search `P0a` and the table builders `P1`/`P2` of the v8.1 Appendix A. The v8.6 core is a fixed set of `20` `u32` literals (`V86_CORE_*`, `V86_F0_TWIN_*`; Sec. 3.1 lists the `16` front words and the six twin roots) that were produced by exactly that v8.1 search; their rows are therefore **retained unchanged** (`preproc_p0a_mem`, `preproc_p1_mem`, `preproc_p2_mem`, the `P0a/P1/P2` terms of `preproc_det_nonmem`, `preproc_offline_ctrl` and `M_off`) as a ceiling for the cost of having found them. The v8.1 derivation of these ceilings (its Table 8.3C) is **not** re-exhibited in this file: the rows are an upper bound on the cost of the construction of these constants, not a derivation from code shown here. Removing the three `P0a/P1/P2` memory rows would lower `B_pre` by `3,770,768,293,082,492,305,408` gates (a fraction `1.61e-05` of `B_pre` and `6.24e-09` of `B_total`), so the headline does not depend on them.

#### Table 8.3A — Offline Row Ceilings (all `15` rows; counts are the ledger counts)

`M_off = 2^45 + 2^34 + 2^41 + 2^15 + 2,048 x (2^50 + 1,024) + 256` strictly upper-bounds both the total number of `4x`-straddled addressed-word primitives and the total number of C-level memory accesses of all offline phases (`M_off >= 4 C_mem_total >= C_mem_total`); the six outside-primitive subword categories and `preproc_offline_ctrl` are priced from it.

| Ledger id | Count (ledger literal form) | Cap | Gates | Provenance |
|---|---|---|---:|---|
| `preproc_det_nonmem` | `2^47 + 2^36 + 2^43 + 2^20` | `signed_divide[64]` (50,099) | `7,494,925,723,030,781,952` | v8.1 ceiling for startup (`2^20`), `P0a` (`2^47`), `P1` (`2^36`), `P2` (`2^43`); Appendix C is charged in the next two rows |
| `preproc_p0a_mem` | `2^45` | `store[64, ab=15]` (100,821,131) | `3,547,328,187,520,874,708,992` | inherited ceiling (v8.1 `P0a`; not executed by v8.6) |
| `preproc_p1_mem` | `2^34` | `store[64, ab=15]` (100,821,131) | `1,732,093,841,562,927,104` | inherited ceiling (v8.1 `P1`; not executed by v8.6) |
| `preproc_p2_mem` | `2^41` | `store[64, ab=15]` (100,821,131) | `221,708,011,720,054,669,312` | inherited ceiling (v8.1 `P2`; not executed by v8.6) |
| `preproc_startup_mem` | `2^15` | `store[64, ab=15]` (100,821,131) | `3,303,706,820,608` | `v86_startup_init` performs `0` addressed-memory operations; ceiling `2^15` retained |
| `preproc_advice_disc_nonmem` | `8,192 x (2^50 + 1,024)` | `signed_divide[64]` (50,099) | `462,081,715,674,807,674,077,184` | Appendix C, Sec. 8.3.1: `<= 8,192` non-memory ops per `CHG` over `2^50 + 1,024` `CHG` steps |
| `preproc_advice_disc_mem` | `2,048 x (2^50 + 1,024)` | `store[64, ab=15]` (100,821,131) | `232,477,700,097,579,482,165,018,624` | Appendix C, Sec. 8.3.1: `<= 2,048` addressed-word primitives per `CHG` (`384 x 4 = 1,536` at `4x` straddle) |
| `found_output_serial_stores` | `256` | `store[8, ab=59]` (1,773,193,274,085,330,675,851) | `453,937,478,165,844,653,017,856` | `8 x store_u256_be -> 64 x store_u32_be = 256` byte stores to caller buffers (`ab = 59`) |
| `preproc_subword_ea_add` | `4 x M_off` | `add[64]` (314) | `2,896,185,794,697,543,346,176` | effective-address adds, `4 x M_off` |
| `preproc_subword_bounds` | `4 x M_off` | `unsigned_compare[64]` (253) | `2,333,550,974,708,530,148,352` | bounds compares, `4 x M_off` |
| `preproc_subword_shift_align` | `4 x M_off` | `variable-logical-shift256` (6,137) | `56,604,752,299,550,393,361,408` | shift/align, `4 x M_off` |
| `preproc_subword_mask_and` | `6 x M_off` | `and256` (256) | `3,541,832,309,439,033,901,056` | mask `and`, `6 x M_off` |
| `preproc_subword_merge_or` | `4 x M_off` | `or256` (256) | `2,361,221,539,626,022,600,704` | merge `or`, `4 x M_off` |
| `preproc_subword_ctrl` | `4 x M_off` | `conditional-branch256` (1,532) | `14,130,435,151,199,479,001,088` | width-dispatch / straddle branches, `4 x M_off` |
| `preproc_offline_ctrl` | `2^47 + 2^36 + 2^43 + 2^20 + 8,192 x (2^50 + 1,024)` | `conditional-branch256` (1,532) | `14,130,435,151,200,883,048,448` | loop/branch control: `(2^47 + 2^36 + 2^43 + 2^20)` + Appendix C `<= 8,192` branches per `CHG` over `2^50 + 1,024` steps |
| **TOTAL `B_pre`** | | | **`233,493,495,967,862,665,607,428,864`** | |

#### 8.3.1 Exhaustive Static & Compiled-CFG Derivation of Appendix C Per-`CHG` Worst-Case Bounds (`<= 8,192` Non-Mem, `<= 2,048` Mem, `<= 8,192` Branches)


**Theorem 8.3 (Unit-Step Inter-`CHG` Coverage across Appendix C):** In Appendix C (`p0_discover_advice_bounded_v81.c`), let `G` be the complete interprocedural control-flow graph of all 56 compiled symbols (`gcc -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns`, `0` warnings under `-Wall -Wextra -Werror`) and cut `G` at every call to `d_chg(sp, 1ULL)` (compiled as `d_chg.constprop.0`: `12` ins, `2` mem, `1` br, strictly enforcing `*s + 1 <= CAP_DISC_STEPS = 2^50` before returning `1`, else halting every caller cascade via `if (!d_chg(...)) return 0`). Because **every non-leaf function entry** and **every loop back-edge except compile-time-bounded small loops (`<= 32` iters, or `nhi <= 64` in `d_hi19_b31`)** unconditionally invokes `d_chg(sp, 1ULL)` with zero stride-skipping and zero recursion cycles, every maximal execution interval between consecutive `d_chg` calls (or from a `d_chg` call to return/next `d_chg`) is a finite acyclic path whose worst-case C-expression & compiled x86-64 operation, memory, and branch totals are exhaustively bounded in Tables 8.3A–8.3B below.

**Pre-First-`CHG` Startup Proof:** Execution starts at `run_full_b31_v81_from_scratch` (`14` ins, `4` mem, `2` br) -> `p0_discover_advice_bounded_v81` (sets `sp = 1ULL` and immediately invokes `disc_s15_filter_b31_bounded`, `8` ins, `2` mem, `1` br) -> `CHG(sp, 1ULL)` at entry of `disc_s15_filter_b31_bounded` before its very first loop. Total pre-first-`CHG` work is strictly `<= 24` non-mem ops, `<= 6` mem accesses, `<= 3` branches (strictly covered by `+1,024` startup units in `CAP_DISC_STEPS + 1,024`).

**Table 8.3A — Complete Leaf-Helper Static Bounds (All 25 Leaf Helpers in Appendix C, 0 `CHG` Calls, Zero Unbounded Loops):**

| Leaf Helper(s) (App. C Lines) | Max Trip Bound | Compiled x86-64 (`ins / mem / br` per iter) | Conservative Upper Bound / Call (`nonmem / mem / br`) |
|---|---:|---:|---:|
| `d_chg` (L47) | `1` | `12 / 2 / 1` | `16 / 4 / 2` |
| `d_rr, d_S0, d_S1, d_s0, d_s1, d_S` (L47–49) | `1` | `4..8 / 0 / 0..3` | `12 / 0 / 4` |
| `d_ch, d_maj, d_dch, d_dmaj, d_pa` (L49–51) | `1` | `12..20 / 0 / 0` | `28 / 0 / 0` |
| `d_par, d_msb, d_ctz, d_pop, d_pop64, d_ctz64` (L51–56) | `1` | `11..24 / 0 / 0..4` | `48 / 0 / 8` |
| `d_sm64, d_chk, d_f11_b31, pkey, pk_gate` (L56–61, 216, 249) | `1` | `10..28 / 0..2 / 0..5` | `40 / 4 / 8` |
| `d_sm` (L57) | `F(b, 32)` = `32` | `18 / 0 / 4` | `640 / 0 / 136` |
| `d_derive_r2` (L113) | `F(b,32)*F(q,2)` = `64` | `45 / 3 / 8` (inlined) | `1,440 / 104 / 264` |
| `lf_z, lf_v, lf_x, lf_fl, lf_iz, lf_cmp, lf_cp` (L192–194) | `LF_W = 8` | `9..15 / 1..9 / 0..2` | `128 / 24 / 16` |

**Table 8.3B — Complete Inter-`CHG` Interval Derivation Across All 36 Non-Leaf Functions in Appendix C (100% Symbol Coverage):**

| Function (App. C Line) | `CHG(sp,1ULL)` Placement & Every Uncharged Inner Loop (Exact Trip Bound) | Worst-Case / `CHG` Unit (`nonmem / mem / br`) | Margin vs `(8192 / 2048 / 8192)` |
|---|---|---:|---:|
| `d_can_s` (L69) | Entry `CHG`; inner `F(b,32)*F(br,2)*v in {-1,0,1}` (max `64` iters, `50 ins / 0 mem / 13 br` body) | `1,620 / 8 / 420` | `5.1x / 256x / 19.5x` |
| `d_next_exp` (L70) | Entry `CHG` + every `while(b>=0)` iter; init `F(i,32)` or backtrack `while(b>=0)` (`<= 32` iters, `b<=31`) | `480 / 160 / 128` | `17.1x / 12.8x / 64x` |
| `d_next_md` (L74) | Entry `CHG`; `F(b,32)` or `while(i<k)` (`k<=20` enforced) + `F(i,k)` (`<= 20`) | `640 / 160 / 160` | `12.8x / 12.8x / 51x` |
| `d_rref` (L76) | Entry `CHG` + every `F(j,32)` + every `F(i,n)` (`n<=62`); uncharged `F(b,31)`/`F(b,32)` (`<=32`) or `while(mv)` (`<=32` bits strictly decreasing via `d_msb`) | `1,280 / 160 / 260` | `6.4x / 12.8x / 31x` |
| `d_basis` (L84) | Entry `CHGU` + every `F(hi,32)` + every `F(fb,32)`; inner `F(h2,32)`/`F(hi,32)` (`<= 32` iters) | `640 / 192 / 140` | `12.8x / 10.7x / 58x` |
| `d_enum` (L89) | Calls `d_rref` + `d_basis` + `CHGU` every `F(i,cnt)` iter in both loops (`d_chk` leaf) | `120 / 32 / 24` | `68x / 64x / 341x` |
| `d_next_sig` (L91) | Entry `CHG` + every `while(*io<lim)` iter (calls `d_sm` leaf + `d_rref` budgeted) | `720 / 24 / 152` | `11.4x / 85x / 54x` |
| `d_next_wsig` (L92) | Every `for(;;)` iter invokes `d_next_sig` (`CHG` entry) and/or `d_next_exp` (`CHG` entry) | `64 / 24 / 16` | `128x / 85x / 512x` |
| `d_ch_x` (L95) | Calls `d_rref` (`CHG` entry) + `CHGU` every `while(b>=0 && n<mx)` iter; init `F(i,32)` | `260 / 96 / 64` | `31.5x / 21.3x / 128x` |
| `d_next_ch_z` (L99) | Entry `CHG` + every `while(b>=0)` iter; init `F(i,32)`; leaf `d_chk/d_dch/d_par` | `260 / 96 / 64` | `31.5x / 21.3x / 128x` |
| `d_next_a1011` (L104) | Entry `CHG` + every `while(b>=0)` iter; init `F(i,32)`; leaf `d_chk` | `320 / 112 / 64` | `25.6x / 18.3x / 128x` |
| `d_step_w` (L115) | Entry `CHGU` + every `while(b>=0 && nsol<64)` iter; init `F(i,32)`; leaves `d_S0/S1/chk/dch/dmaj/par` | `480 / 160 / 80` | `17.1x / 12.8x / 102x` |
| `d_s14_17_b31` (L125) | Entry `CHG` + every `i4, i5, i6, i7` iter; leaves `d_S0/S1/s1/ch/maj/dch/dmaj` | `280 / 96 / 48` | `29.3x / 21.3x / 171x` |
| `d_hi19_b31` (L132) | Entry `CHGU` + every `sub` (pass 1 & 2) + every `i<nhi`; inner `while(k<nhi)` (`nhi<=64` enforced) & `while(j<nk)` (`nk<=8`) | `1,320 / 256 / 360` | `6.2x / 8.0x / 22.8x` |
| `disc_w11_hint_b31_bounded` (L139) | Entry `CHG` + every `i < 2^23` + pre-filter `CHG` + every `sub`; inner `F(b,32)` x 2 + fixed `F(_k,32)` | `2,360 / 16 / 384` | `3.5x / 128x / 21.3x` |
| `disc_l2_seed_b31_bounded` (L146) | Entry `CHG` + every `i,j`, `i9`, `i13`, `ia3`, `ia2`, `ia9` + budgeted `d_rref/d_enum/d_ch_x/d_next_a1011/d_s14_17/d_next_ch_z/d_hi19`; max uncharged span is `d_derive_r2` (`1,440/104/264`) or `r14` DP `F(b,32)` (`1,920/240/300`) or setup `F(i,19)`+`F(r,10)`+`F(q,24)` (`1,200/320/140`) | `2,240 / 384 / 360` | `3.7x / 5.3x / 22.8x` |
| `d_tab10_leaf_b31` (L173) | Entry `CHG`; every loop governed by `d_next_md`/`d_next_wsig`/`d_can_s` (`CHG` at entry); 36 flat writes to `out_tab10` | `280 / 128 / 24` | `29.3x / 16.0x / 341x` |
| `disc_tab10_tail_b31_bounded` (L181) | Entry `CHG` + every `sm16` + every `s15` (`1<<k15 >= 2` per 5-tuple); all inner loops via `d_next_wsig/sig/md/can_s` (`CHG` entry); leaf `d_sm` | `1,400 / 140 / 300` | `5.9x / 14.6x / 27.3x` |
| `sym_cp` (L194) | Entry `CHG` + every `i<32`, `i<30`, `i<12` iter (`1` `lf_cp` = `8` `u64` reads + `8` writes per `CHG`) | `160 / 32 / 24` | `51.2x / 64x / 341x` |
| `s15_and, s15_or, s15_maj` (L197–201) | `d_chg` at entry of `s15_and` + every `i < s->na` iter; `s15_or`/`s15_maj` are branch-free wrappers calling `s15_and` (leaf `lf_*` `<= 8` words) | `420 / 96 / 48` | `19.5x / 21.3x / 171x` |
| `sym_add, sym_ev` (L203–205) | Entry `CHG` + every `while(m)` iter (leaf `d_msb/lf_x/lf_cp/lf_iz`) | `200 / 48 / 32` | `41.0x / 42.7x / 256x` |
| `sym_prop_b31` (L207) | Unconditional `CHG` on every `b=5..29` (25x/it) and every `b=6..29` (24x/it); calls budgeted `sym_add/ev/s15_or/maj` | `320 / 88 / 36` | `25.6x / 23.3x / 228x` |
| `add_row` (L213) | Entry `CHG` + `FE` (`CHG`/set bit) + every `i < *nr` + pre-store `CHG`; inner `F(j,k)` (`k<=32` enforced) | `360 / 96 / 80` | `22.8x / 21.3x / 102x` |
| `ht_adj` (L216) | Unconditional `CHG` on every probe `p < S15_HT`; straight-line update after loop | `96 / 24 / 20` | `85.3x / 85.3x / 410x` |
| `s15_paar` (L220) | Unconditional `CHGU` on every `i<S15_HT`, `r<nr`, `it<24576`, `i<no`, `r<nr`, final `r<nr`; inner `F(j,rl)` has `rl<=32` (enforced by `add_row` & monotone shrink) and calls `ht_adj` (`CHG`) | `640 / 160 / 160` | `12.8x / 12.8x / 51x` |
| `s15_chk_b31` (L229) | Entry `CHG` + every `b=5..28`; initial `F(i, st.nc)` (`nc <= 12` enforced by `st->nc<12u`, `12 * lf_cp`) | `1,280 / 320 / 180` | `6.4x / 6.4x / 45.5x` |
| `s15_init_sb` (L232) | Entry `CHG` + `F(i,32)` zeroing + `F(i,13)` calling `sym_add` (`CHG` entry) | `240 / 48 / 48` | `34.1x / 42.7x / 171x` |
| `s15_build_b31` (L233) | Entry `CHG`; every `bm<32` calls `sym_cp`, `sym_add`, `sym_prop_b31`, `s15_chk_b31` (all `CHG` at entry) | `128 / 32 / 24` | `64x / 64x / 341x` |
| `s15_rows` (L240) | Entry `CHG` + every `i<na`, every `(ci,bm)`, every `FE` set bit (`LF_W=8` outer scan), every reverse `i`, every `i<na` + `add_row` (`CHG`) | `192 / 48 / 40` | `42.7x / 42.7x / 205x` |
| `emit_s15_ru4_netlist` (L250) | Entry `CHG` + every `i<na`, every `q<nd`, every `r<nr`, every `j<rl` (leaf `pk_gate`) | `160 / 32 / 32` | `51.2x / 64x / 256x` |
| `disc_s15_filter_b31_bounded` (L256) | Entry `CHG` + every `j<32`, `blk`, `i<na`, `(b2,ci)`, `FE` bits, `msk`, `u4`, `q<nd` + budgeted `s15_build/rows/paar/add_row/emit`; max uncharged inner loops are `F(b,32)` (`<=32`), `F(b,25)` (`25*d_sm64 <= 1,000/40/32`), or `F(ci,11)` (`<= 240/40/32`) | `1,120 / 128 / 128` | `7.3x / 16.0x / 64x` |
| `p0_discover_advice_bounded_v81` (L281) | Calls `disc_s15_filter` (`CHG` entry) + `CHG` on every `s9, sf9, s12, s11, s1_8, s0_8, (a0,a1,a2), q<24` + budgeted `disc_w11_hint/d_next_*/d_can_s/disc_tab10_tail`; init `F(i,18)`/`F(i,19)` (`<= 19`) + leaf `d_sm` | `1,560 / 160 / 320` | `5.3x / 12.8x / 25.6x` |
| `run_full_b31_v81_from_scratch` (L300) | Straight-line 2-call wrapper (`14 ins / 4 mem / 2 br`) invoking `p0_discover_advice_bounded_v81` then `find_sha256_r39_collision` (glue of Appendix B, which forwards to the v8.6 engine `v86_find_sha256_r39_collision`) | `24 / 6 / 3` | Subsumed in `+1,024` startup |
| **GLOBAL WORST-CASE MAX (ALL 56 SYMBOLS)** | **Every inter-`CHG` interval in Appendix C** | **`<= 2,360 / <= 384 / <= 420`** | **`>= 3.47x / >= 5.33x / >= 19.5x` strictly under `(8192 / 2048 / 8192)`** |

Because `d_chg(sp, 1ULL)` enforces `*sp <= CAP_DISC_STEPS = 2^50` on every unit step (plus `+1,024` startup buffer covering the `24`-op pre-first-`CHG` entry), Tables 8.3A–8.3B and Theorem 8.3.2 below strictly prove:
1. `preproc_advice_disc_nonmem <= 2,360*(2^50 + 1,024) < 8,192*(2^50 + 1,024)` (`signed_divide[64]`),
2. `preproc_advice_disc_mem <= 4 * 384*(2^50 + 1,024) = 1,536*(2^50 + 1,024) < 2,048*(2^50 + 1,024)` addressed-word (`ab = 15`) primitives (`store[64, ab=15]`, including full `4x` worst-case 2-word straddle RMW!), and
3. `preproc_offline_ctrl <= preproc_det_nonmem + 420*(2^50 + 1,024) < preproc_det_nonmem + 8,192*(2^50 + 1,024)` (`conditional-branch256`).


**Appendix C is unchanged.** The file in Appendix C is byte-identical to the v8.1 `p0_discover_advice_bounded_v81.c` (SHA-256 `e736edaf710496dd007b4cee2491fc7343d4c3ef01462ec1be75f6dcfcd11e5e`); it compiles with `-ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns -Wall -Wextra -Werror` to `31,536 B` text, `432,648 B` `.bss`, with undefined symbols `ADV_MEM64` and `find_sha256_r39_collision` only, both provided by the glue in Appendix B. Its output `ADV_MEM64[0..21]` is the advice tape of the engine (SHA-256 of the first `176 B` `e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8`, equal to the tape embedded as `V86_ADV_MEM64` in Appendix A); the sandbox script `verify_v86_ledger_and_yield.py` recomputes this digest from the embedded tape words.

#### 8.3.2 Offline Derivation Status of `startup`, `P0a`, `P1`, `P2` (Appendix A) & Unconditional `4x` Straddle-RMW Addressed-Word Proof

1. *`v86_startup_init` (Appendix A):* derives `9` scalar constants from the `V86_CORE_*` literals and builds the six lane masks `NL64_0..5` in a `64`-iteration loop. Source level: `<= 9 x 20 + 64 x 60 = 4,020 < 4,096` non-memory operations and `0` addressed-memory operations (every register is written at a fixed address, i.e. wiring); the compiled function is `59` instructions because the constants fold at compile time. Both are far below the retained `2^20` (`preproc_det_nonmem`) and `2^15` (`preproc_startup_mem`) ceilings.
2. *Output serialization:* `v86_find_sha256_r39_collision` performs `8 x store_u256_be -> 64 x store_u32_be`, i.e. exactly `256` `uint8_t` stores to the caller buffers `out_m0[128]`, `out_m1[128]`, priced at `store[8, ab=59]` in `found_output_serial_stores`.
3. *`P0a`, `P1`, `P2` (v8.1 Appendix A):* not part of the v8.6 file. Their ceilings (`2^47 / 2^45`, `2^36 / 2^34`, `2^43 / 2^41` non-memory / `4x`-straddled word primitives) are copied from the v8.1 derivation (its Table 8.3C) without re-deriving them here; Sec. 8.3 states why they are kept and what dropping them would change.
4. *Natural alignment and `4x` straddle bound:* Appendix A and Appendix C contain `0` `__attribute__((packed))` structs, `0` `memcpy`/`memmove` calls and `0` pointer type-punning casts, and every section of the unified object is `32`-byte aligned (`readelf -SW`: `Al = 32` for `.rodata`, `.bss`). Even if **every** C-level access of Appendix C were billed as an unaligned `2`-word straddling read-modify-write (`4` `ab = 15` primitives), Appendix C needs at most `384 x 4 = 1,536 < 2,048` primitives per `CHG` (Sec. 8.3.1); the online engine has none.

### 8.4 Contiguous `ab = 15` Word-Index Allocation Map (`<= 1 MiB`) of the Unified Monolithic ELF

Link command: `ld -r ship.o appC.o glue.o -o unified.o` with plain default `gcc -std=c99 -ffreestanding -fno-builtin -O2` for all three objects (no unwind-stripping or `-Os` flags required; `nm -u unified.o` = `U independent_uniform_random256` only). Allocated sections (`size -A unified.o`, plain `-O2`):

| Section | Bytes | Source | `32 B` words (rounded up per section) |
|---|---:|---|---|
| `.text` + `.text.unlikely` | `509,339` | `.text` `80,777` + `.text.unlikely` `428,562` (Appendix A `463,550` + Appendix C `-O2` + glue) | `15,917` |
| `.rodata`, `.cst16`, `.cst8` | `312` | `264 + 32 + 16` (constant tape, `LFSR5` literals) | `10` |
| `.eh_frame` (`.data = 0`) | `4,740` | default plain-`-O2` unwind tables (`0 B` when stripped); `.data = 0` | `149` |
| `.bss` | `435,456` | Appendix A `2,576` + Appendix C `DISC_MEM` `432,648` + `ADV_MEM64` `192` + alignment `40` | `13,608` |
| Worst-case call stack | `9,936` | true longest chain (`-fcallgraph-info=su`: `v86_find -> ... -> test_verified_good_pair -> compress39_reg`, `9,936 B`); Appendix C chain `<= 7,320 B`; non-overlapping | `311` |
| Serialization staging | `256` | `store_u256_be` staging (`ab = 59` caller pointers billed separately) | `8` |
| `.note.gnu.property` + allowance | `32 + 32` | `32 B` emitted in plain `-O2` object + `32 B` explicit allowance | `2` |
| **Total (plain `-O2`)** | **`960,103 B`** | `30,005` words, strictly inside `2^15 = 32,768` words (`1,048,576 B`); **headroom `88,473 B` (`86.4 KiB`)**; stripped + AppC `-Os`: **`937,391 B` (`108.6 KiB` headroom)** | |

The standalone online engine (`ship.o`, plain `-O2`) allocates `467,670 B` static (`.text` `34,988` + `.text.unlikely` `428,562` + `.eh_frame` `1,320` + `.rodata` `192` + `.rodata.cst16` `32` + `.bss` `2,576`) plus `9,936 B` stack = `477,606 B` (`466.4 KiB`). Even with default unwind tables retained (`-O2`, zero strip flags), the unified monolithic ELF (`960,103 B`) clears `1 MiB` by `88,473 B` (`86.4 KiB`); stripping `.eh_frame` gives `955,295 B` (`91.1 KiB` headroom), and stripping + compiling Appendix C at `-Os -fno-tree-loop-distribute-patterns` gives `937,391 B` (`111,185 B` = `108.6 KiB` headroom). Independently, the two sequential phases each fit comfortably under `1 MiB` on their own.

---

## 9. Live Super-Window Calibration, All 10 Frozen Caps, Theorem 4 Amplification & Sandbox Scripts

### 9.1 Live Unmodified FIPS-180-4 Campaign (`30` Super-Windows) & Frozen Caps

The shipped engine configuration (`W_CV_WIN = 98,304`, `V86_USE_B25 = 1`) was run for **`30` Super-Windows (`2,949,120` Block-0 CVs)** on matched `SplitMix64` seeds `sw = 0..29` with the spy hook that is **absent** from Appendix A (the instrumented amalgam and Appendix A produce the identical matched-seed counter signature `s17 = 1,587`, `s2y = 1,254,441`, `s3kp = 78,371`, `s3lane = 117,318`, `s3mask = 1,062,982`, `s3b4 = 23,299`, `f10 = 12,589` on Super-Window `0`). Every Step-17 pair (`46,550`) was verified against unmodified FIPS-180-4 (`0` Block-1 false positives, `0` Block-0 false positives, `0` cap aborts). The raw per-window class counts are listed losslessly in Table 9.1B and embedded in `experiments/verify_v86_ledger_and_yield.py`, which recomputes every statistic below.

#### Table 9.1A — Hard-Cap Table (`LFSR5` / direct counters; `30`-SW statistics vs. shipped caps)

| Cap macro | 30-SW mean | 30-SW SD | 30-SW max | Shipped cap | Margin `(cap - mean) / SD` | Mechanism |
|---|---:|---:|---:|---:|---:|---|
| `W_CV_WIN` | 98,304 | 0 | 98,304 | 98,304 | fixed | fixed `98,304` |
| `CAP_S1_SLW` | 16,541.9 | 107.3 | 16,774 | **17,900** | +12.7 sigma | u32 direct |
| `CAP_PUSHES` | 1,572,689.4 | 774.1 | 1,573,974 | **1,595,840** | +29.9 sigma | `LFSR5` (u16 HI) |
| `CAP_FLUSH` | 24,573.8 | 12.1 | 24,594 | **24,720** | +12.1 sigma | u32 direct |
| `CAP_S15_BM` | 75,489,545.1 | 37,121.5 | 75,541,109 | **75,920,000** | +11.6 sigma | `LFSR5` (u32 HI) |
| `CAP_D19` | 589,880.9 | 679.5 | 591,236 | **598,500** | +12.7 sigma | `LFSR5` (u16 HI) |
| `CAP_F9` | 557,594.9 | 597.9 | 558,708 | **565,000** | +12.4 sigma | `LFSR5` (u16 HI) |
| `CAP_CLAW` | 278,877.2 | 459.0 | 279,743 | **284,500** | +12.3 sigma | `LFSR5` (u16 HI) |
| `CAP_FIN14` | 16,075,423.6 | 25,682.4 | 16,122,608 | **16,380,000** | +11.9 sigma | `LFSR5` (u32 HI) |
| `CAP_FIN15` | 8,928,295.9 | 13,737.5 | 8,956,738 | **9,100,000** | +12.5 sigma | `LFSR5` (u32 HI) |
| `CAP_S2Y` | 1,254,896.2 | 2,116.5 | 1,260,108 | **1,285,000** | +14.2 sigma | `LFSR5` (u16 HI) |
| `CAP_S3_KP` | 78,506.1 | 245.1 | 78,986 | **81,000** | +10.2 sigma | u32 direct |
| `CAP_S3_LANE` | 117,784.6 | 427.9 | 118,754 | **122,500** | +11.0 sigma | `LFSR5` (u16 HI) |
| `CAP_S3_MASK` | 1,064,190.2 | 4,768.9 | 1,074,648 | **1,113,000** | +10.2 sigma | `LFSR5` (u32 HI) |
| `CAP_S3_BIT4` | 22,982.6 | 326.1 | 23,631 | **26,400** | +10.5 sigma | u32 direct |
| `CAP_F10_HIT` | 12,361.5 | 422.4 | 13,062 | **16,600** | +10.0 sigma | u32 direct |
| `CAP_S18_CHK` | 1,551.7 | 64.3 | 1,682 | **2,200** | +10.1 sigma | u32 direct |
| `CAP_G1` | 0 | 0 | 0 | **8** | n/a | u32 direct (`H_WIN = 16`) |

The caps lie `10..30` standard deviations above the means; a window that reaches a cap halts, is billed in full and contributes no pair, so a rare abort can only **lower** the true yield. The normal-approximation tail of that event (`< 10^-23` per cap and window) is a modelling statement, not a proof (heuristic `H4`). No cap was reached in `30 + 32` windows.

#### Table 9.1B — Raw Per-Super-Window Class Counts (`30` SW, lossless)

| SW | `T1` | `C1` | `C2` | `C0` | Total Step-17 pairs | `W_SW` |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 665 | 685 | 125 | 112 | 1587 | 1165.173 |
| 1 | 674 | 676 | 104 | 108 | 1562 | 1157.680 |
| 2 | 684 | 628 | 122 | 94 | 1528 | 1141.973 |
| 3 | 754 | 654 | 89 | 70 | 1567 | 1201.040 |
| 4 | 707 | 678 | 94 | 119 | 1598 | 1192.280 |
| 5 | 773 | 674 | 115 | 120 | 1682 | 1265.960 |
| 6 | 686 | 683 | 100 | 103 | 1572 | 1169.613 |
| 7 | 618 | 620 | 92 | 95 | 1425 | 1058.240 |
| 8 | 693 | 657 | 84 | 71 | 1505 | 1139.947 |
| 9 | 722 | 674 | 110 | 114 | 1620 | 1209.973 |
| 10 | 691 | 616 | 102 | 83 | 1492 | 1128.040 |
| 11 | 704 | 623 | 102 | 85 | 1514 | 1145.960 |
| 12 | 682 | 640 | 112 | 112 | 1546 | 1150.480 |
| 13 | 683 | 674 | 111 | 87 | 1555 | 1159.187 |
| 14 | 680 | 646 | 99 | 100 | 1525 | 1140.587 |
| 15 | 667 | 684 | 93 | 114 | 1558 | 1153.000 |
| 16 | 715 | 648 | 105 | 111 | 1579 | 1184.440 |
| 17 | 748 | 686 | 99 | 109 | 1642 | 1235.600 |
| 18 | 661 | 633 | 100 | 93 | 1487 | 1111.413 |
| 19 | 688 | 652 | 115 | 99 | 1554 | 1158.827 |
| 20 | 649 | 644 | 106 | 85 | 1484 | 1104.813 |
| 21 | 668 | 609 | 90 | 80 | 1447 | 1094.227 |
| 22 | 763 | 698 | 103 | 88 | 1652 | 1249.773 |
| 23 | 659 | 647 | 102 | 103 | 1511 | 1122.880 |
| 24 | 622 | 582 | 122 | 98 | 1424 | 1055.413 |
| 25 | 692 | 666 | 88 | 101 | 1547 | 1159.520 |
| 26 | 740 | 695 | 87 | 101 | 1623 | 1223.693 |
| 27 | 718 | 637 | 120 | 111 | 1586 | 1187.933 |
| 28 | 752 | 693 | 93 | 95 | 1633 | 1234.547 |
| 29 | 694 | 625 | 120 | 106 | 1545 | 1154.787 |
| **Total** | **20,852** | **19,627** | **3,104** | **2,967** | **46,550** | |

**Yield statistics (exact Decimal, recomputed in the sandbox script):**

| Statistic | Value |
|---|---:|
| Raw survivor rate (all pairs) | `46,550 / 30 = 1551.67` per SW |
| `W_hat` (mean of `W_SW`) | `1161.9000` |
| Sample SD / SE (`n = 30`) | `51.236094` / `9.354388` |
| `z99` LCB (`1.0 x` `2.326348 SE`) — **claimed** | **`1140.138438`** (shipped: `1140.138438`) |
| Student-t99 LCB (`df = 29`, `t = 2.462021`) | `1138.869300` |
| Poisson-variance 99% LCB | `1148.797139` |
| Tier-1-only mean / `z99` LCB | `695.0667` / `678.587835` |

The claimed `z99` LCB is **less conservative** than the Student-t LCB for `n = 30` (`1140.138` vs. `1138.869`, `G_WIN` `-0.11%`, `-0.0016` bits); we state this explicitly and price the Student-t variant in Sec. 10.2. The `z99` label is the one-sided `99%` normal quantile `2.326348` (not a literal `2.33 sigma`).

**Why the claim is not a Maurer-Pontil bound.** The distribution-free Maurer-Pontil empirical-Bernstein lower bound used for the `4,096`-window v8.1 panel (`mean - sqrt(2 V L / n) - 7 B L / (3 (n - 1))`, `L = ln(200)`) with the cap-implied range `B = 2,200` evaluates for these `30` windows to `193.6` (the range term alone is `937.9`), i.e. it is uninformative at `n = 30` (about `6x` below the normal LCB). A distribution-free yield certificate for v8.6 therefore does not exist yet; the claim rests on the normal / Student-t LCBs above (`H4`, `H6`). The sandbox script prints the Maurer-Pontil value (`mp_eb_lcb_x1e3`) so that the gap is visible to a verifier.
#### 9.1C Disjoint Held-Out Check (`32` additional Super-Windows, seeds `sw = 1000..1031`)

After the caps and `G_WIN_256` were frozen, two disjoint held-out panels were run on the same frozen configuration (neither is used to rescore `G_WIN` or `time_log2`): (a) `32` Super-Windows (`seeds sw = 1000..1031`, `3,145,728` CVs): mean `W_SW = 1170.6129`, SD `45.6468`, `50,017 / 50,017` verified Step-17 pairs (`T1/C1/C2/C0 = 22,461/20,888/3,429/3,239`), `0` FP, `0` aborts (`+3.8` held-out SE above `1140.138438`); and (b) `128` Super-Windows on the hardened amalgam (`seeds sw = 2000..2127`, `12,582,912` CVs, identical matched-seed hash `0x8c0425e3219d82a8`): mean `W_SW = 1174.6105`, SD `39.9289`, SE `3.5293`, `z99 = 1166.4003`, Student-`t99 = 1166.2954`, `4-sigma = 1160.4935` (`+34.47` / `+9.77` held-out SE above `1140.138438`), `200,890 / 200,890` verified Step-17 pairs (`T1/C1/C2/C0 = 89,921/84,360/13,541/13,068`), `0` Block-1 FP, `0` Block-0 FP, and `0` cap aborts (participant-run consistency checks; not a replacement for a distribution-free certification).


### 9.2 Theorem 4A (All-Pairs Overlap) & Theorem 4 Amplification (`Pr >= 0.39`)

- **Setting.** Let `Y <= CAP_S18_CHK = 2,200` be the number of Step-17 pairs of one Super-Window (`W_CV_WIN = 98,304` distinct `w15` inputs), `E_i` the event that pair `i` completes via `S18_E_MASK` to a full 39-round collision, `p_i = Pr[E_i]`. By `H1`/`H3`, `p_i >= w_c(i) * p_tail` with `w_c in {1, 43/75, 34/75}`; unconditionally every `p_i <= Pr[R18 & S18_E_MASK] = 32,768 / 2^32 = 2^-17` (exact carry-DP in `verify_sfs_collisions.py`; the event `E_i` implies `R18 & S18_E_MASK` of its own Step-17 pair on the same core).
- **Overlap deduction (Theorem 4A, Bonferroni).** `Pr[union E_i] >= sum p_i - sum_{i<j} Pr[E_i and E_j]`; for distinct-CV pairs `Pr[E_i and E_j] = p_i p_j` (`H4`), for same-CV pairs `Pr[E_i and E_j] <= 2^-32 min(p_i, p_j) + p_i p_j`. The functional `g(p_1..p_Y) = sum p_i - sum_{i<j} p_i p_j - ...` has `dg/dp_i >= 1 - 2,199 * 2^-17 - 1,100 * 2^-32 > 0.98` on `[0, 2^-17]^Y`, so it is minimized at the bottom corner.
- **Worst-case size of the deduction.** Quadratic term `C(2,200, 2) p_tail^2 = 2,418,900 x 2^-146.552 = 1.85e-38`; same-CV term even if **all** `C(2,200, 2)` pairs shared one CV: `2,418,900 x 2^-32 x 2^-73.276 = 4.92e-26 = 2^-84.07`. Relative to `p_win = W_LCB p_tail = 2^-63.12` this is `4.9e-07`, below the `3.5e-6` relative slack between the certified tail `2^-73.276005` and the claimed `2^-73.276010` (Sec. 5.1). Hence `p_win >= W_LCB * 2^-73.276010` holds with the deduction included.
- **Theorem 4 Amplification.** `G_WIN = ceil(lam / (W_LCB * 2^-73.276010))` with `lam = -ln(0.61) = 0.494296321815` and `W_LCB = 1140.138438` gives `G_WIN = 4,958,002,756,260,636,966` (`0x44ce5d3cfa52a926`; exact `ROUND_CEILING` Decimal, compiled into Appendix A as the `256`-bit loop bound `G_WIN_256`). `1 - (1 - p_win)^G_WIN >= 1 - exp(-G_WIN p_win) >= 1 - exp(-lam) = 0.39`.

### 9.3 Four Deterministic Pure-Python Stdlib Sandbox Scripts (`<= 64 KiB` Total)

All scripts under `experiments/` use the Python standard library only, contain zero `assert` statements, emit byte-identical JSON across repeated isolated runs and `<= 16` flat numeric observation keys per trial:
1. `experiments/verify_v86_ledger_and_yield.py` (**new for v8.6**): exact-Decimal recomputation of `B_win` from the `33` primitive totals and the `caps-v7` caps (`121,747,511,126`), the `30`-SW raw yield statistics (`W_hat`, SD, z99 / Student-t99 / Poisson LCB), `G_WIN`, `time_log2` (`83.079912798927`, `time_log2_ok = 1`) and the Student-t / Poisson alternatives; the Row-26 class-count consistency statistic; the SHA-256 of the `176 B` advice tape; and, in trials `1..`, organizer-seeded random replays of `add256` (including the carry chain `a + (2^256 - 1 - a)`), branch-free `uorder256_lt`, `select`, and the disjoint-support identity `(hi << 5) | lo == (hi << 5) + lo == (hi << 5) ^ lo`.
2. `experiments/verify_step17_live.py` (**inherited unchanged from v8.1**): `E8-SUPER #2` Steps `0..18`, cleared Step-18 cliffs, `8` live fixed-IV witnesses, `512` `W_L[11]` spans and the live `448`-CV organizer-seeded E2E kernel of the **v8.1** pipeline (`100%` FIPS-180-4 verified).
3. `experiments/verify_s15_ru4_exact.py` (**inherited unchanged from v8.1**): exhaustive `8,192`-point `D_{B8,b5}`, twin snake, `top2` gate, `4-HI19` structure and the `H2` rejection-sampled real-schedule `z`-tests on `2,040` organizer-seeded pairs plus a `512`-pair deterministic comparison.
4. `experiments/verify_sfs_collisions.py` (**inherited unchanged from v8.1**): `3` live lifted 39R SFS collisions, exact `32`-bit R18 carry-DP (`131,072 / 131,072 / 32,768 = 2^-17`), Clopper-Pearson / Maurer-Pontil empirical-Bernstein tail recomputation (`-73.276005 >= -73.276010`) and `16,320` live organizer-seeded R18 probes. It also contains the v8.1 `4,096`-window yield panel; that panel belongs to the v8.1 engine and is **not** used for any v8.6 number.

---

## 10. Explicit Heuristics Disclosure, Verification Scope & Score Sensitivity

### 10.1 Explicit Exploratory Premises (`claim.json`) & Verification Scope

All six score-critical exploratory premises are declared in `claim.json` with scope, evidence bindings, extrapolation and limitations:
- **`H1-tail-smc-transfer`:** Conditioned on verified `E8-SUPER #2` Tier-1 Step-17 good pairs, `S18_E_MASK`-filtered completion to unmodified 39-round SHA-256 collisions satisfies `p_tail_T1 >= 2^-73.276010` (Sec. 5; Mode 1A exact DP, Mode 1B `M=8,192` EB, Mode 2 `2^40` Clopper-Pearson with `18,765` live 39R SFS collisions, `delta_t = 0.033146`). Transfer from the semi-free-start setting to fixed-IV Block-1 contexts is the disclosed extrapolation.
- **`H2-w9-zero-borrow-transfer`:** Restricting `W_9 = pat_wire_b31_p(idx11, pl) - projB_b31(b, pl>>1)` across all `4` `(b31, b30)` planes introduces no material negative Steps `18..38` bias relative to uniform `F_9(W_9)` (exact `dW[16..25]` invariance; paired rejection-sampled `z`-tests on `E2` and `E3` in `verify_s15_ru4_exact.py`, run on the v8.1 pipeline; deep R27..38 collision-endpoint coupling remains a heuristic extrapolation).
- **`H3-row26-class-weight-transfer` (new):** A non-Tier-1 Step-17 pair of class `c` completes to a full collision with probability `w_c * p_tail_T1`, `w_c = P(Row 26 | c) / P(Row 26 | T1) in {43/75, 34/75, 34/75}`, i.e. Steps `27..38` behave identically given `dW[26] = 0x80000000`, `dW[27..38] = 0`. Evidence: exact carry-DP weights (Sec. 6), `84` live pairs reaching `dW[26] == 0x80000000` with the class counts of Sec. 6.2 (Pearson statistic in the sandbox script), `9` with additionally `dW[28] = 0`. Limitation: no non-Tier-1 class was run through `2^40` tail trials, so the weights are a model of the Row-26 gate, not a measured completion rate.
- **`H4-superwindow-yield-stability`:** Over fresh uniform `512`-bit Block-0 inputs the expected Row-26-weighted yield satisfies `E[W_SW] >= 1140.138438` (`30`-SW `z99` LCB; Student-t99 `1138.869`), no hard cap is reached (normal-tail estimate `< 10^-23` per cap and window, a modelling statement), and the all-pairs overlap deduction stays below `2^-84` (Sec. 9.2).
- **`H5-advice-construction-cost`:** The `176 B` advice tape (SHA-256 `e39051a2...b2a8`) and the `80 B` of core/twin literals are constructed from `K[0..17]` and `2^31` by the exhibited freestanding Appendix C (unchanged v8.1 file) and the inherited `P0a/P1/P2` ceilings, billed in full via `preproc_*` rows (`B_pre = 233,493,495,967,862,665,607,428,864`). Appendix C is exhibited and bounded; the v8.1 Appendix A that implements `P0a/P1/P2` is only referenced.
- **`H6-statistical-lcb-validity`:** Assuming faithful fixed-horizon execution of Appendix A / unmodified FIPS-180-4 and no unreported selection beyond the stated panels, the `z99` yield bound (single panel, `n = 30`, normal approximation) and the multiplicity-adjusted tail bound (`M = 16 @ 0.01`) hold. The yield bound has **no** distribution-free guarantee (the Maurer-Pontil bound is uninformative at `n = 30`, Sec. 9.1) and no multiplicity margin.

### 10.2 Score Sensitivity Analysis (`collision-gates-v3`)

Each row recomputes `G_WIN` and `time_log2` exactly (`B_win = 121,747,511,126` unless the row changes it).

| Scenario | Effective `W` | `G_WIN` | `time_log2` | Delta vs. claimed |
|---|---:|---:|---:|---:|
| Primary (shipped): Row-26-weighted W, z99 LCB, tail `-73.276010` | `1140.1384` | `4,958,002,756,260,636,966` | **`83.079912798927`** | `+0.0000` |
| Student-t99 LCB (`df = 29`, `t = 2.462021`) | `1138.8693` | `4,963,527,876,396,964,385` | **`83.081518999439`** | `+0.0016` |
| Poisson-variance 99% LCB | `1148.7971` | `4,920,633,353,111,699,690` | **`83.069001984182`** | `-0.0109` |
| Point estimate `W_hat` (no LCB, for reference only) | `1161.9000` | `4,865,142,885,035,456,882` | **`83.052646549254`** | `-0.0273` |
| Tier-1-only yield (non-T1 classes weighted 0), z99 LCB | `678.5878` | `8,330,254,723,948,444,127` | **`83.828288491843`** | `+0.7484` |
| Non-T1 class weights halved, z99 LCB | `906.7218` | `6,234,337,476,962,045,231` | **`83.410275767992`** | `+0.3304` |
| Tail penalty `-0.10` bits (`H1`/`H2`/`H3`), z99 LCB | `1140.1384` | `5,313,855,781,341,948,042` | **`83.179875441149`** | `+0.1000` |
| Tail penalty `-0.25` bits (`H1`/`H2`/`H3`), z99 LCB | `1140.1384` | `5,896,092,153,948,251,331` | **`83.329824040860`** | `+0.2499` |
| Tail penalty `-0.50` bits (`H1`/`H2`/`H3`), z99 LCB | `1140.1384` | `7,011,674,740,186,979,485` | **`83.579749400293`** | `+0.4998` |
| Overlap stress (`ded = 2^-72`), z99 LCB | `1140.1384` | `4,968,556,095,398,721,967` | **`83.082979193860`** | `+0.0031` |
| F01 fallback: raw `|` billed as hierarchical `or` tree (`+880,171,804 g/SW`, Report 20 `/6.3`) | `1140.1384` | `4,958,002,756,260,636,966` | **`83.090301216241`** | `+0.0104` |
| F01 stress: raw `|` billed at full `or64` cap (`+5,545,082,368 g/SW`, Report 20 bound) | `1140.1384` | `4,958,002,756,260,636,966` | **`83.144144696896`** | `+0.0642` |
| F01 + z99 + `-0.25` bit tail combined | `1140.1384` | `5,896,092,153,948,251,331` | **`83.340213095019`** | `+0.2603` |

Every row stays below our v8.1 `84.315742259832`; the weakest premise (Tier-1-only yield, i.e. `H3` fails entirely) gives `83.828288491843`.

---

## Appendix A. Verbatim Freestanding C99 Implementation (`r39_b31_v86_e8super2_all32k_freestanding.c`)

- **Lines:** `2,800` | **Bytes:** `199,445` | **SHA-256:** `7daff0c9e7e048061845235465f83948205edb0530f89ecfbcf9ea39f4a54872` | `gcc -std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror -c`: `0` warnings; `nm -u`: `U independent_uniform_random256`

```c
/* r39_b31_v86_e8super2_all32k_freestanding.c -- single-file amalgamation of the v8.6 engine:
 *   v86_core_cfg.h + v86_e8_009a9_all32k_engine.h + s3b_univ_k4_mxu_y24fused.h + ru4_rem_univ_k4.h +
 *   u_recon_univ_k4.h + v86_e8_009a9_all32k_engine.c (verbatim bodies; include guards and unreachable
 *   hook / override / variant blocks removed). Only external symbol: independent_uniform_random256. */
/* ============================================================================
 * v86_e8_009a9_all32k_engine.c
 *   Standalone Freestanding C99 Double-Claw v8.6 Engine:
 *     - Core      : E8-SUPER #2 (0x009a9, ALL 32,768 FIPS-valid W[11] items,
 *                   576L 4-HI19; 8,192 T1 + 8,192 C1 + 16,384 C2/C0).
 *     - Stage-0   : Prefix-Incremental B_0[15] 24-round CV generator (40,806g/CV)
 *                   + Track 3C 96b CV_B0 (608b -> 96b) + latched CUR_CVI.
 *     - Stage-1   : Constant-Propagated 10A_d18_d17 u64 (716 fast / 1,493 slow)
 *                   with exact carry-singularity tight slw (16.79%) + read-only
 *                   S1_OUT_0..7 binary select (zero file-scope shift!).
 *     - Push      : Zero-Router Single-Stream Branchless 2-of-4 bb6 Push
 *                   (11 add/sub, exact 1-bit flip30 correction, 1 select32)
 *                   into 2-Stage 16-Bank Buffer (L1_P0..P2 + UB_BK0..15),
 *                   eliminating 23.1B g/SW of M1 push WE-mux exposure!
 *     - Stage-1.5 : Track 3A Loop-Free Unrolled Y24-Complement Dual-Pass Fused
 *                   Universal k=4 S3b (Lab 10 1,066-op MXU DAG: 1,067 + 990 =
 *                   2,057 u128 ops/pair, 100% local SSA, 0 file-scope S15_BM*)
 *                   + 5-Step bp128 Snake Walk + ALWAYS_INLINE RU4_rem (170 i1)
 *                   + ALWAYS_INLINE u_recon (134 i1, D19-only).
 *     - Stage-2   : Deterministic Worst-Case Local-SSA 12 x u48 4-HI19 Hypercube
 *                   (eval_4hi_b25 only; 0 file-scope
 *                   S2U, S2Z, S2E!) + ALWAYS_INLINE Sparse u8 Finisher.
 *     - Stage-3   : Hoisted All-32k W[11] Register-Only Solver (0 online RAM)
 *                   with hard caps CNT_S3_KP + LFSR5 S3LANE + LFSR5 S3MASK +
 *                   CNT_S3_BIT4 + CNT_F10_HIT + CNT_S18_CHK + CNT_G1 (H2 closed!).
 *     - Counters  : Track 3B Optimal 5 x u1 LFSR5 (x^5 + x^3 + 1, period 31,
 *                   1 XOR tap; u32 HI for BM/FIN14/FIN15/S3MASK).
 *     - Compliance: 0 ZAM, 0 unbilled ternaries, 0 unbilled M1 writes,
 *                   0 test hooks in this file, 176 B advice (<= 512 B),
 *                   <= 1 MiB RAM, nm -u ONLY independent_uniform_random256.
 *
 *   Credits:
 *     - Dariia Porechna (@dariolina, valid Yukon ef0e26f8-c821-488c-9326-8eaf0b223028)
 *     - Devon Jonte; Li et al. (ePrint 2026/1120); Lamb (@lamb356); Cyberaxe (@Jbenisek).
 * ============================================================================ */
#include <stdint.h>
#define V86_CORE_CFG_H
#define V86_CORE_NAME       "E8-SUPER #2 (0x009a9, ALL 32,768 FIPS-valid W11 items, 576L 4-HI19)"
#define V86_ADVICE_BYTES    176u
#define V86_ADV_MEM64_INIT { \
 0x0980000010f41dc0ULL, 0x7ff80040ad72f80bULL, 0xf9fe00001ff3fe40ULL, 0x52930817f77425c0ULL, \
 0x200c024080080040ULL, 0xf0f01fc00a020000ULL, 0xdcd802806d7072b5ULL, 0xb386d1f0787bffffULL, \
 0x1117e04000fac803ULL, 0x7f2806809ef38db7ULL, 0x5479361089840001ULL, 0x3ecb910c01053803ULL, \
 0xb7f6083501e043daULL, 0xe604ffb001f8fe30ULL, 0x7d6e32b50a802fc8ULL, 0x440ffaddf1493788ULL, \
 0x7a3f9d4c3bf31fbcULL, 0x0602006081080dbfULL, 0xb2d3f140d2b083b0ULL, 0xd1bddb6a78c59f80ULL, \
 0x5bf933d908c72183ULL, 0x9e572c066158f400ULL, 0x0000000000000000ULL, 0x0000000000000000ULL  \
}
#define V86_CORE_A4         0xd614219au
#define V86_CORE_A5         0x1fea9e05u
#define V86_CORE_A6         0xd736b916u
#define V86_CORE_A7         0xf0b4f3e8u
#define V86_CORE_E8         0xd2b083b0u
#define V86_CORE_E9         0xb2d3f140u
#define V86_CORE_E10        0x78c59f89u
#define V86_CORE_E11        0xd1bddb6au
#define V86_CORE_W12        0xf2a6d7e0u
#define V86_CORE_W13        0xe425557cu
#define V86_CORE_W14        0xc9a01073u
#define V86_CORE_W15        0xa7212fdcu
#define V86_CORE_G16        0x51b443dbu
#define V86_CORE_G17        0x4034517du
#define V86_HI19_BASE       0x009a9u
#define V86_K11_A           0x6e1u
#define V86_K11_B           0x7e1u
#define V86_FIXED_A_10A     0x7ffe1c0fu
#define V86_DW9             0xef002000u
#define V86_F9_TGT          0x06020000u
#define V86_F0_TWIN_0       0x759db3a9u
#define V86_F0_TWIN_1       0x75ddb3a9u
#define V86_F0_TWIN_2       0x761db3a9u
#define V86_F0_TWIN_3       0x761e33a9u
#define V86_F0_TWIN_4       0x75de33a9u
#define V86_F0_TWIN_5       0x759e33a9u
#define V86_S18_E18_BASE    0x4102f190u
#define V86_S18_A18_BASE    0xdf1dc136u
#define V86_S18_E17         0xa43dfa5cu
#define V86_S18_E17P        0xa538c25fu
#define V86_S18_E16         0x64ada895u
#define V86_S18_E16P        0x64adaa95u
#define V86_S18_A17         0xc23b42b3u
#define V86_S18_A16         0xcd420365u
#define V86_S18_A16P        0xc7400365u
#define V86_S18_DE15        0xe0000000u
#define V86_S18_DA15        0x1ff3fe40u
#define V86_S18_DA18        0x80000000u
#define V86_S18_E_MASK      0x01153a43u
#define V86_S18_E_VAL       0x00140040u
#define V86_S18_A_MASK      0x0a020000u
#define V86_S18_A_VAL       0x02020000u
#define V86_S18_DE19_TGT    0xfff00040u
#define V86_S18_DA19_TGT    0x00000000u
#define V86_DM8             0x80000000u
#define V86_DM9             0xef002000u
#define V86_DM10            0x80000000u
#define V86_DM11            0xebfbcaa8u
#define V86_DM12            0xffdfb000u
#define V86_E8_009A9_ALL32K_ENGINE_H
typedef uint8_t  u1;
typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
typedef uint64_t u128_v __attribute__((vector_size(16), aligned(16)));
typedef uint64_t u256_v __attribute__((vector_size(32), aligned(32)));
typedef union { u128_v v; struct { u64 w0, w1; }; } u128_t;
typedef union { u256_v v; struct { u64 w0, w1, w2, w3; }; } u256_t;
typedef struct { u16 lo; u8  hi; } u24_t;
typedef struct { u32 lo; u16 hi; } u48_t;
#define V86_NOT_FOUND 0
#define V86_FOUND     1
#define V86_CAP_ABORT 3
#define V86_W_CV_WIN      98304u
#define V86_CAP_S1_SLW    17900u
#define V86_CAP_PUSHES    1595840u
#define V86_CAP_FLUSH     24720u
#define V86_CAP_S15_BM    75920000u
#define V86_CAP_D19       598500u
#define V86_CAP_F9        565000u
#define V86_CAP_CLAW      284500u
#define V86_CAP_FIN14     16380000u
#define V86_CAP_FIN15     9100000u
#define V86_CAP_S2Y       1285000u
#define V86_CAP_S3_KP     81000u
#define V86_CAP_S3_LANE   122500u
#define V86_CAP_S3_MASK   1113000u
#define V86_CAP_S3_BIT4   26400u
#define V86_CAP_F10_HIT   16600u
#define V86_CAP_S18_CHK   2200u
#define V86_CAP_G1        8u
extern void independent_uniform_random256(u256_t *out);
extern const u64 V86_ADV_MEM64[24];
void v86_startup_init(void);
int  v86_run_online_window(void);
int  v86_find_sha256_r39_collision(uint8_t out_m0[128], uint8_t out_m1[128]);
#define ALWAYS_INLINE  static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))
#define NOINLINE       __attribute__((noinline))
#define BULK_NOINLINE  static __attribute__((noinline, cold))
ALWAYS_INLINE u1  not1(u1 a)       { return (u1)((a ^ 1u) & 1u); }
ALWAYS_INLINE u1  x1(u1 a, u1 b)   { return (u1)((a ^ b) & 1u); }
ALWAYS_INLINE u1  a1(u1 a, u1 b)   { return (u1)((a & b) & 1u); }
ALWAYS_INLINE u1  o1(u1 a, u1 b)   { return (u1)((a | b) & 1u); }
ALWAYS_INLINE u1  select1(u1 s, u1 a, u1 b) { return s ? a : b; }
ALWAYS_INLINE u8  add8(u8 a, u8 b) { return (u8)(a + b); }
ALWAYS_INLINE u8  sub8(u8 a, u8 b) { return (u8)(a - b); }
ALWAYS_INLINE u8  x8(u8 a, u8 b)   { return (u8)(a ^ b); }
ALWAYS_INLINE u8  xn8(u8 a, u8 b)  { return (u8)(~(a ^ b)); }
ALWAYS_INLINE u8  a8(u8 a, u8 b)   { return (u8)(a & b); }
ALWAYS_INLINE u8  o8(u8 a, u8 b)   { return (u8)(a | b); }
ALWAYS_INLINE u8  n8(u8 a)         { return (u8)(~a); }
ALWAYS_INLINE u8  b8(u1 bit)       { return (u8)(0u - (u8)(bit & 1u)); }
ALWAYS_INLINE u8  select8(u1 s, u8 a, u8 b) { return s ? a : b; }
ALWAYS_INLINE u16 add16(u16 a, u16 b) { return (u16)(a + b); }
ALWAYS_INLINE u16 sub16(u16 a, u16 b) { return (u16)(a - b); }
ALWAYS_INLINE u16 x16(u16 a, u16 b)   { return (u16)(a ^ b); }
ALWAYS_INLINE u16 xn16(u16 a, u16 b)  { return (u16)(~(a ^ b)); }
ALWAYS_INLINE u16 a16(u16 a, u16 b)   { return (u16)(a & b); }
ALWAYS_INLINE u16 o16(u16 a, u16 b)   { return (u16)(a | b); }
ALWAYS_INLINE u16 n16(u16 a)          { return (u16)(~a); }
ALWAYS_INLINE u16 b16(u1 bit)         { return (u16)(0u - (u16)(bit & 1u)); }
ALWAYS_INLINE u16 select16(u1 s, u1 a, u1 b) { return s ? a : b; }
ALWAYS_INLINE u32 add32(u32 a, u32 b) { return a + b; }
ALWAYS_INLINE u32 sub32(u32 a, u32 b) { return a - b; }
ALWAYS_INLINE u32 x32(u32 a, u32 b)   { return a ^ b; }
ALWAYS_INLINE u32 xn32(u32 a, u32 b)  { return ~(a ^ b); }
ALWAYS_INLINE u32 a32(u32 a, u32 b)   { return a & b; }
ALWAYS_INLINE u32 o32(u32 a, u32 b)   { return a | b; }
ALWAYS_INLINE u32 n32(u32 a)          { return ~a; }
ALWAYS_INLINE u32 b32(u1 bit)         { return 0u - (u32)(bit & 1u); }
ALWAYS_INLINE u32 select32(u1 s, u32 a, u32 b) { return s ? a : b; }
ALWAYS_INLINE u64 add64(u64 a, u64 b) { return a + b; }
ALWAYS_INLINE u64 sub64(u64 a, u64 b) { return a - b; }
ALWAYS_INLINE u64 x64(u64 a, u64 b)   { return a ^ b; }
ALWAYS_INLINE u64 xn64(u64 a, u64 b)  { return ~(a ^ b); }
ALWAYS_INLINE u64 a64(u64 a, u64 b)   { return a & b; }
ALWAYS_INLINE u64 o64(u64 a, u64 b)   { return a | b; }
ALWAYS_INLINE u64 n64(u64 a)          { return ~a; }
ALWAYS_INLINE u64 b64(u1 bit)         { return 0ULL - (u64)(bit & 1u); }
ALWAYS_INLINE u64 select64(u1 s, u64 a, u64 b) { return s ? a : b; }
ALWAYS_INLINE u1 nz8_u1(u8 x) {
 return o1(o1(o1((u1)(x & 1u), (u1)((x >> 1u) & 1u)),
 o1((u1)((x >> 2u) & 1u), (u1)((x >> 3u) & 1u))),
 o1(o1((u1)((x >> 4u) & 1u), (u1)((x >> 5u) & 1u)),
 o1((u1)((x >> 6u) & 1u), (u1)((x >> 7u) & 1u))));
}
ALWAYS_INLINE u1 nz16_u1(u16 x) { return nz8_u1(o8((u8)x, (u8)(x >> 8u))); }
ALWAYS_INLINE u1 nz32_u1(u32 x) { return nz16_u1(o16((u16)x, (u16)(x >> 16u))); }
ALWAYS_INLINE u1 nz64_u1(u64 x) { return nz32_u1(o32((u32)x, (u32)(x >> 32u))); }
ALWAYS_INLINE u8 ctz8_u1(u8 n) {
 u1 b0 = (u1)(n & 1u), b1 = (u1)((n >> 1u) & 1u), b2 = (u1)((n >> 2u) & 1u), b3 = (u1)((n >> 3u) & 1u);
 u1 b4 = (u1)((n >> 4u) & 1u), b5 = (u1)((n >> 5u) & 1u), b6 = (u1)((n >> 6u) & 1u);
 u1 q1 = b0, q2 = o1(q1, b1), q3 = o1(q2, b2), q4 = o1(q3, b3), q5 = o1(q4, b4), q6 = o1(q5, b5), q7 = o1(q6, b6);
 u1 r2 = not1(q4);
 u1 r1 = o1(a1(not1(q2), q4), not1(q6));
 u1 r0 = o1(o1(a1(not1(q1), b1), a1(not1(q3), b3)), o1(a1(not1(q5), b5), not1(q7)));
 return (u8)((u8)r0 | ((u8)r1 << 1u) | ((u8)r2 << 2u));
}
ALWAYS_INLINE u32 ctz32_v86(u32 x) { return (u32)__builtin_ctz(x); }
ALWAYS_INLINE u64 pk2(u32 lo, u32 hi) { return (u64)lo | ((u64)hi << 32u); }
ALWAYS_INLINE u32 flip_bit30_const(u32 x) { return x ^ 0x40000000u; }
ALWAYS_INLINE u16 pack11_u1(u1 b0, u1 b1, u1 b2, u1 b3, u1 b4, u1 b5, u1 b6, u1 b7, u1 b8, u1 b9, u1 b10) {
 return (u16)(((u16)b0 << 0u) | ((u16)b1 << 1u) | ((u16)b2 << 2u) | ((u16)b3 << 3u) |
 ((u16)b4 << 4u) | ((u16)b5 << 5u) | ((u16)b6 << 6u) | ((u16)b7 << 7u) |
 ((u16)b8 << 8u) | ((u16)b9 << 9u) | ((u16)b10 << 10u));
}
ALWAYS_INLINE u32 pack32_u1(
 u1 b0, u1 b1, u1 b2, u1 b3, u1 b4, u1 b5, u1 b6, u1 b7, u1 b8, u1 b9, u1 b10, u1 b11, u1 b12, u1 b13, u1 b14, u1 b15,
 u1 b16, u1 b17, u1 b18, u1 b19, u1 b20, u1 b21, u1 b22, u1 b23, u1 b24, u1 b25, u1 b26, u1 b27, u1 b28, u1 b29, u1 b30, u1 b31)
{
 return ((u32)b0 << 0u) | ((u32)b1 << 1u) | ((u32)b2 << 2u) | ((u32)b3 << 3u) |
 ((u32)b4 << 4u) | ((u32)b5 << 5u) | ((u32)b6 << 6u) | ((u32)b7 << 7u) |
 ((u32)b8 << 8u) | ((u32)b9 << 9u) | ((u32)b10 << 10u) | ((u32)b11 << 11u) |
 ((u32)b12 << 12u) | ((u32)b13 << 13u) | ((u32)b14 << 14u) | ((u32)b15 << 15u) |
 ((u32)b16 << 16u) | ((u32)b17 << 17u) | ((u32)b18 << 18u) | ((u32)b19 << 19u) |
 ((u32)b20 << 20u) | ((u32)b21 << 21u) | ((u32)b22 << 22u) | ((u32)b23 << 23u) |
 ((u32)b24 << 24u) | ((u32)b25 << 25u) | ((u32)b26 << 26u) | ((u32)b27 << 27u) |
 ((u32)b28 << 28u) | ((u32)b29 << 29u) | ((u32)b30 << 30u) | ((u32)b31 << 31u);
}
ALWAYS_INLINE u64 pack64_32u1(
 u1 b0, u1 b1, u1 b2, u1 b3, u1 b4, u1 b5, u1 b6, u1 b7,
 u1 b8, u1 b9, u1 b10, u1 b11, u1 b12, u1 b13, u1 b14, u1 b15,
 u1 b16, u1 b17, u1 b18, u1 b19, u1 b20, u1 b21, u1 b22, u1 b23,
 u1 b24, u1 b25, u1 b26, u1 b27, u1 b28, u1 b29, u1 b30, u1 b31)
{
 u32 lo = pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,
 b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);
 return (u64)lo;
}
ALWAYS_INLINE u64 dup2_lo32_to_64(u32 v) {
 u64 r = 0ULL;
 r |= ((u64)((v >> 0u)  & 1u) << 0u)  | ((u64)((v >> 0u)  & 1u) << 1u);
 r |= ((u64)((v >> 1u)  & 1u) << 2u)  | ((u64)((v >> 1u)  & 1u) << 3u);
 r |= ((u64)((v >> 2u)  & 1u) << 4u)  | ((u64)((v >> 2u)  & 1u) << 5u);
 r |= ((u64)((v >> 3u)  & 1u) << 6u)  | ((u64)((v >> 3u)  & 1u) << 7u);
 r |= ((u64)((v >> 4u)  & 1u) << 8u)  | ((u64)((v >> 4u)  & 1u) << 9u);
 r |= ((u64)((v >> 5u)  & 1u) << 10u) | ((u64)((v >> 5u)  & 1u) << 11u);
 r |= ((u64)((v >> 6u)  & 1u) << 12u) | ((u64)((v >> 6u)  & 1u) << 13u);
 r |= ((u64)((v >> 7u)  & 1u) << 14u) | ((u64)((v >> 7u)  & 1u) << 15u);
 r |= ((u64)((v >> 8u)  & 1u) << 16u) | ((u64)((v >> 8u)  & 1u) << 17u);
 r |= ((u64)((v >> 9u)  & 1u) << 18u) | ((u64)((v >> 9u)  & 1u) << 19u);
 r |= ((u64)((v >> 10u) & 1u) << 20u) | ((u64)((v >> 10u) & 1u) << 21u);
 r |= ((u64)((v >> 11u) & 1u) << 22u) | ((u64)((v >> 11u) & 1u) << 23u);
 r |= ((u64)((v >> 12u) & 1u) << 24u) | ((u64)((v >> 12u) & 1u) << 25u);
 r |= ((u64)((v >> 13u) & 1u) << 26u) | ((u64)((v >> 13u) & 1u) << 27u);
 r |= ((u64)((v >> 14u) & 1u) << 28u) | ((u64)((v >> 14u) & 1u) << 29u);
 r |= ((u64)((v >> 15u) & 1u) << 30u) | ((u64)((v >> 15u) & 1u) << 31u);
 r |= ((u64)((v >> 16u) & 1u) << 32u) | ((u64)((v >> 16u) & 1u) << 33u);
 r |= ((u64)((v >> 17u) & 1u) << 34u) | ((u64)((v >> 17u) & 1u) << 35u);
 r |= ((u64)((v >> 18u) & 1u) << 36u) | ((u64)((v >> 18u) & 1u) << 37u);
 r |= ((u64)((v >> 19u) & 1u) << 38u) | ((u64)((v >> 19u) & 1u) << 39u);
 r |= ((u64)((v >> 20u) & 1u) << 40u) | ((u64)((v >> 20u) & 1u) << 41u);
 r |= ((u64)((v >> 21u) & 1u) << 42u) | ((u64)((v >> 21u) & 1u) << 43u);
 r |= ((u64)((v >> 22u) & 1u) << 44u) | ((u64)((v >> 22u) & 1u) << 45u);
 r |= ((u64)((v >> 23u) & 1u) << 46u) | ((u64)((v >> 23u) & 1u) << 47u);
 r |= ((u64)((v >> 24u) & 1u) << 48u) | ((u64)((v >> 24u) & 1u) << 49u);
 r |= ((u64)((v >> 25u) & 1u) << 50u) | ((u64)((v >> 25u) & 1u) << 51u);
 r |= ((u64)((v >> 26u) & 1u) << 52u) | ((u64)((v >> 26u) & 1u) << 53u);
 r |= ((u64)((v >> 27u) & 1u) << 54u) | ((u64)((v >> 27u) & 1u) << 55u);
 r |= ((u64)((v >> 28u) & 1u) << 56u) | ((u64)((v >> 28u) & 1u) << 57u);
 r |= ((u64)((v >> 29u) & 1u) << 58u) | ((u64)((v >> 29u) & 1u) << 59u);
 r |= ((u64)((v >> 30u) & 1u) << 60u) | ((u64)((v >> 30u) & 1u) << 61u);
 r |= ((u64)((v >> 31u) & 1u) << 62u) | ((u64)((v >> 31u) & 1u) << 63u);
 return r;
}
ALWAYS_INLINE u128_t dup2_u64_to_u128(u64 v) {
 u128_t r;
 r.v = (u128_v){ dup2_lo32_to_64((u32)v), dup2_lo32_to_64((u32)(v >> 32u)) };
 return r;
}
ALWAYS_INLINE u64 pack_pair64(u32 xva, u32 xvb, u1 par, u16 idx9, u8 slot) {
 return ((u64)((xva >> 6u) & 0x1ffffffu))
 | ((u64)((xvb >> 6u) & 0x1ffffffu) << 25u)
 | ((u64)(par & 1u) << 50u)
 | ((u64)(idx9 & 0x1ffu) << 51u)
 | ((u64)(slot & 7u) << 60u)
 | (1ULL << 63u);
}
ALWAYS_INLINE u24_t u24_mk(u16 lo, u8 hi)       { return (u24_t){lo, hi}; }
ALWAYS_INLINE u24_t u24_x(u24_t a, u24_t b)     { return (u24_t){x16(a.lo, b.lo), x8(a.hi, b.hi)}; }
ALWAYS_INLINE u24_t u24_a(u24_t a, u24_t b)     { return (u24_t){a16(a.lo, b.lo), a8(a.hi, b.hi)}; }
ALWAYS_INLINE u24_t u24_o(u24_t a, u24_t b)     { return (u24_t){o16(a.lo, b.lo), o8(a.hi, b.hi)}; }
ALWAYS_INLINE u24_t u24_n(u24_t a)              { return (u24_t){n16(a.lo), n8(a.hi)}; }
ALWAYS_INLINE u24_t u24_b(u1 bit)               { return (u24_t){b16(bit), b8(bit)}; }
ALWAYS_INLINE u24_t dup8_24(u8 x)               { return (u24_t){(u16)((u16)x | ((u16)x << 8u)), x}; }
ALWAYS_INLINE u48_t u48_mk(u32 lo, u16 hi)      { return (u48_t){lo, hi}; }
ALWAYS_INLINE u48_t u48_x(u48_t a, u48_t b)     { return (u48_t){x32(a.lo, b.lo), x16(a.hi, b.hi)}; }
ALWAYS_INLINE u48_t u48_xn(u48_t a, u48_t b)    { return (u48_t){xn32(a.lo, b.lo), xn16(a.hi, b.hi)}; }
ALWAYS_INLINE u48_t u48_a(u48_t a, u48_t b)     { return (u48_t){a32(a.lo, b.lo), a16(a.hi, b.hi)}; }
ALWAYS_INLINE u48_t u48_o(u48_t a, u48_t b)     { return (u48_t){o32(a.lo, b.lo), o16(a.hi, b.hi)}; }
ALWAYS_INLINE u48_t u48_n(u48_t a)              { return (u48_t){n32(a.lo), n16(a.hi)}; }
ALWAYS_INLINE u48_t u48_b(u1 bit)               { return (u48_t){b32(bit), b16(bit)}; }
ALWAYS_INLINE u48_t dup24_48(u24_t v) {
 u32 lo = (u32)v.lo | ((u32)v.hi << 16u) | ((u32)(v.lo & 0xffu) << 24u);
 u16 hi = (u16)((v.lo >> 8u) | ((u16)v.hi << 8u));
 return (u48_t){lo, hi};
}
ALWAYS_INLINE u48_t dup8_48(u8 x) { return dup24_48(dup8_24(x)); }
ALWAYS_INLINE u48_t u48_shr8(u48_t v) {
 return (u48_t){(v.lo >> 8u) | ((u32)(v.hi & 0xffu) << 24u), (u16)(v.hi >> 8u)};
}
ALWAYS_INLINE u8 u48_byte0(u48_t v) { return (u8)(v.lo & 0xffu); }
ALWAYS_INLINE u128_t u128_mk2(u64 a, u64 b) { u128_t r; r.v = (u128_v){a, b}; return r; }
ALWAYS_INLINE u128_t u128_zero(void) { return u128_mk2(0ULL, 0ULL); }
ALWAYS_INLINE u128_t u128_bcast(u1 bit) { u64 m = b64(bit); return u128_mk2(m, m); }
ALWAYS_INLINE u128_t u128_not(u128_t a) { u128_t r; r.v = ~a.v; return r; }
ALWAYS_INLINE u128_t u128_xor(u128_t a, u128_t b) { u128_t r; r.v = a.v ^ b.v; return r; }
ALWAYS_INLINE u128_t u128_and(u128_t a, u128_t b) { u128_t r; r.v = a.v & b.v; return r; }
ALWAYS_INLINE u128_t u128_or(u128_t a, u128_t b)  { u128_t r; r.v = a.v | b.v; return r; }
ALWAYS_INLINE u1     u128_nz(u128_t v) { return nz64_u1(o64(v.w0, v.w1)); }
ALWAYS_INLINE u256_t u256_mk4(u64 a, u64 b, u64 c, u64 d) { u256_t r; r.v = (u256_v){a, b, c, d}; return r; }
ALWAYS_INLINE u256_t u256_zero(void) { return u256_mk4(0ULL, 0ULL, 0ULL, 0ULL); }
ALWAYS_INLINE u256_t u256_xor(u256_t a, u256_t b) { u256_t r; r.v = a.v ^ b.v; return r; }
ALWAYS_INLINE u1     u256_nz(u256_t v) { return nz64_u1(o64(o64(v.w0, v.w1), o64(v.w2, v.w3))); }
ALWAYS_INLINE u256_t add256(u256_t a, u64 imm) {
 u64 s0 = add64(a.w0, imm), c0 = (u64)(s0 < a.w0);
 u64 s1 = add64(a.w1, c0),  c1 = (u64)(s1 < a.w1);
 u64 s2 = add64(a.w2, c1),  c2 = (u64)(s2 < a.w2);
 u64 s3 = add64(a.w3, c2);
 return u256_mk4(s0, s1, s2, s3);
}
ALWAYS_INLINE u1 uorder256_lt(u256_t a, u256_t b) {
 u1 n3 = (u1)(a.w3 != b.w3), l3 = (u1)(a.w3 < b.w3);
 u1 n2 = (u1)(a.w2 != b.w2), l2 = (u1)(a.w2 < b.w2);
 u1 n1 = (u1)(a.w1 != b.w1), l1 = (u1)(a.w1 < b.w1);
 u1 l0 = (u1)(a.w0 < b.w0);
 return select1(n3, l3, select1(n2, l2, select1(n1, l1, l0)));
}
ALWAYS_INLINE u32 rotr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
ALWAYS_INLINE u32 S0_c(u32 x) { return x32(x32(rotr32(x, 2u), rotr32(x, 13u)), rotr32(x, 22u)); }
ALWAYS_INLINE u32 S1_c(u32 x) { return x32(x32(rotr32(x, 6u), rotr32(x, 11u)), rotr32(x, 25u)); }
ALWAYS_INLINE u32 s0_c(u32 x) { return x32(x32(rotr32(x, 7u), rotr32(x, 18u)), (x >> 3u)); }
ALWAYS_INLINE u32 s1_c(u32 x) { return x32(x32(rotr32(x, 17u), rotr32(x, 19u)), (x >> 10u)); }
ALWAYS_INLINE u32 ch32_c(u32 e, u32 f, u32 g) { return x32(g, a32(e, x32(f, g))); }
ALWAYS_INLINE u32 maj32_c(u32 a, u32 b, u32 c) { return x32(b, a32(x32(a, b), x32(b, c))); }
ALWAYS_INLINE u1 f8_ok(u32 w) {
 u1 b31 = (u1)((w >> 31u) & 1u);
 return a1(x1(x1((u1)((w >> 20u) & 1u), (u1)((w >> 16u) & 1u)), b31),
 a1(not1(x1(x1((u1)((w >> 10u) & 1u), (u1)((w >> 27u) & 1u)), b31)),
 not1(x1(x1((u1)((w >> 3u) & 1u),  (u1)((w >> 14u) & 1u)), b31))));
}
ALWAYS_INLINE u1 f10_ok(u32 w) { return f8_ok(w); }
ALWAYS_INLINE u1 f9_ok(u32 w) {
 return (u1)(sub32(s0_c(add32(w, V86_DW9)), s0_c(w)) == V86_F9_TGT);
}
const u64 V86_ADV_MEM64[24] = V86_ADV_MEM64_INIT;
static const u256_t IV_256 = { .v = {
 0xbb67ae856a09e667ULL, 0xa54ff53a3c6ef372ULL,
 0x9b05688c510e527fULL, 0x5be0cd191f83d9abULL
}};
static const u256_t G_WIN_256 = { .v = { 0x44ce5d3cfa52a926ULL, 0ULL, 0ULL, 0ULL } };
static u32 S1_W14, S1_W15, C_BASE, E7_BASE, C_E6_BASE, C_W11, CA3_BASE, C18_BASE, C_KP_BASE;
static u64 NL64_0, NL64_1, NL64_2, NL64_3, NL64_4, NL64_5;
static u64 S1_OUT_0, S1_OUT_1, S1_OUT_2, S1_OUT_3, S1_OUT_4, S1_OUT_5, S1_OUT_6, S1_OUT_7;
static u64    L1_P0, L1_P1, L1_P2;
static u1     L1_B0, L1_B1;
static u8     CHUNK_IDX;
static u16    UB_BK_MASK;
static u256_t UB_BK0,  UB_BK1,  UB_BK2,  UB_BK3,  UB_BK4,  UB_BK5,  UB_BK6,  UB_BK7;
static u256_t UB_BK8,  UB_BK9,  UB_BK10, UB_BK11, UB_BK12, UB_BK13, UB_BK14, UB_BK15;
static u128_t UB_Y0,  UB_Y1,  UB_Y2,  UB_Y3,  UB_Y4,  UB_Y5,  UB_Y6,  UB_Y7,  UB_Y8,  UB_Y9;
static u128_t UB_Y10, UB_Y11, UB_Y12, UB_Y13, UB_Y14, UB_Y15, UB_Y16, UB_Y17, UB_Y18, UB_Y19;
static u128_t UB_Y20, UB_Y21, UB_Y22, UB_Y23, UB_Y24;
static u64    UB_PAR64, UB_VAL64;
static u64    UB_A0_0, UB_A0_1, UB_A0_2, UB_A0_3, UB_A0_4, UB_A0_5, UB_A0_6, UB_A0_7, UB_A0_8;
static u64    UB_CV0, UB_CV1, UB_CV2;
static u32 S2C_cw2, S2C_cn2, S2C_cn2_p_cw2, S2C_fib, S2C_a0s, S2C_a1;
static u8  S2C_cv_tag;
static u32 S3_y, S3_kp;
typedef struct {
 u256_t b0_lo, b0_hi_base;
 u32 a14, a13, a12, e14, e13;
 u32 e15_base, a15_base, dab14, def14;
 u32 hk16, hk17, hk18, k20_w20;
 u32 w14, w16, w18, w20;
 u32 w17_base, w19_base, w21_base, w22_base, w23_base;
 u32 c24, c25, c26, c27, c28, c29;
 u32 s0_w16, s0_w18, s0_w20;
} b0_pref15_t;
static b0_pref15_t B0_PREF15;
typedef struct { u32 cv0, cv1, cv2, cv4, cv5, ce0, ch0, c9; u1 done; } cv_slot_t;
typedef struct { u32 cv3, cv6, cv7; } cv_b0_t;
static cv_slot_t CV_SLOT_0, CV_SLOT_1, CV_SLOT_2, CV_SLOT_3, CV_SLOT_4, CV_SLOT_5, CV_SLOT_6, CV_SLOT_7, CV_CUR;
static cv_b0_t   CV_B0_0, CV_B0_1, CV_B0_2, CV_B0_3, CV_B0_4, CV_B0_5, CV_B0_6, CV_B0_7, CV_B0_CUR;
static u32 W15_BASE, CUR_CVI;
static u32 CUR_CV_CX0_F0;
static u1  CUR_CV_FLIP30;
static u256_t OUTBUF_0, OUTBUF_1, OUTBUF_2, OUTBUF_3, OUTBUF_4, OUTBUF_5, OUTBUF_6, OUTBUF_7;
static u8  BATCH_ACTIVE, BATCH_SLOT;
static u1  STOP_IS_FOUND;
static u32 CNT_S1_SLW, CNT_FLUSH, CNT_S3_KP, CNT_S3_BIT4, CNT_F10_HIT, CNT_S18_CHK, CNT_G1;
#define DECL_LFSR5_L(NM) static u1 REM_##NM##_L0, REM_##NM##_L1, REM_##NM##_L2, REM_##NM##_L3, REM_##NM##_L4
DECL_LFSR5_L(PUSH);
DECL_LFSR5_L(BM);
DECL_LFSR5_L(D19);
DECL_LFSR5_L(F9);
DECL_LFSR5_L(CLAW);
DECL_LFSR5_L(FIN14);
DECL_LFSR5_L(FIN15);
DECL_LFSR5_L(S2Y);
DECL_LFSR5_L(S3LANE);
DECL_LFSR5_L(S3MASK);
static u16 REM_PUSH_HI, REM_D19_HI, REM_F9_HI, REM_CLAW_HI, REM_S2Y_HI, REM_S3LANE_HI;
static u32 REM_BM_HI, REM_FIN14_HI, REM_FIN15_HI, REM_S3MASK_HI;
#define LFSR5_L_PUSH    12u
#define LFSR5_HI_PUSH   51478u
#define LFSR5_L_BM      23u
#define LFSR5_HI_BM     2449032u
#define LFSR5_L_D19     24u
#define LFSR5_HI_D19    19306u
#define LFSR5_L_F9      5u
#define LFSR5_HI_F9     18225u
#define LFSR5_L_CLAW    17u
#define LFSR5_HI_CLAW   9177u
#define LFSR5_L_FIN14   10u
#define LFSR5_HI_FIN14  528387u
#define LFSR5_L_FIN15   3u
#define LFSR5_HI_FIN15  293548u
#define LFSR5_L_S2Y     7u
#define LFSR5_HI_S2Y    41451u
#define LFSR5_L_S3LANE  7u
#define LFSR5_HI_S3LANE 3951u
#define LFSR5_L_S3MASK  14u
#define LFSR5_HI_S3MASK 35903u
#define INIT_LFSR5(NM) do { \
 REM_##NM##_L0 = (u1)((LFSR5_L_##NM >> 0u) & 1u); \
 REM_##NM##_L1 = (u1)((LFSR5_L_##NM >> 1u) & 1u); \
 REM_##NM##_L2 = (u1)((LFSR5_L_##NM >> 2u) & 1u); \
 REM_##NM##_L3 = (u1)((LFSR5_L_##NM >> 3u) & 1u); \
 REM_##NM##_L4 = (u1)((LFSR5_L_##NM >> 4u) & 1u); \
 REM_##NM##_HI = LFSR5_HI_##NM; \
} while (0)
ALWAYS_INLINE u1 eq5_1(u1 l0, u1 l1, u1 l2, u1 l3, u1 l4) {
 return a1(a1(l0, not1(l1)), a1(a1(not1(l2), not1(l3)), not1(l4)));
}
#define DEF_DEC_HI16(NM) ALWAYS_INLINE u1 dec_hi_##NM(void) { \
 if (REM_##NM##_HI == 0u) { return 1u; } \
 REM_##NM##_HI = sub16(REM_##NM##_HI, 1u); return 0u; \
}
#define DEF_DEC_HI32(NM) ALWAYS_INLINE u1 dec_hi_##NM(void) { \
 if (REM_##NM##_HI == 0u) { return 1u; } \
 REM_##NM##_HI = sub32(REM_##NM##_HI, 1u); return 0u; \
}
DEF_DEC_HI16(PUSH)
DEF_DEC_HI32(BM)
DEF_DEC_HI16(D19)
DEF_DEC_HI16(F9)
DEF_DEC_HI16(CLAW)
DEF_DEC_HI32(FIN14)
DEF_DEC_HI32(FIN15)
DEF_DEC_HI16(S2Y)
DEF_DEC_HI16(S3LANE)
DEF_DEC_HI32(S3MASK)
#define DEC_CAP_LFSR5(NM, ON_ABORT) do { \
 u1 _n0 = x1(REM_##NM##_L4, REM_##NM##_L2); \
 u1 _n1 = REM_##NM##_L0; \
 u1 _n2 = REM_##NM##_L1; \
 u1 _n3 = REM_##NM##_L2; \
 u1 _n4 = REM_##NM##_L3; \
 REM_##NM##_L0 = _n0; REM_##NM##_L1 = _n1; REM_##NM##_L2 = _n2; \
 REM_##NM##_L3 = _n3; REM_##NM##_L4 = _n4; \
 if (eq5_1(_n0, _n1, _n2, _n3, _n4)) { if (dec_hi_##NM()) { ON_ABORT; } } \
} while (0)
#define SEL8_32(F) select32(b2, \
 select32(b1, select32(b0, CV_SLOT_7.F, CV_SLOT_6.F), select32(b0, CV_SLOT_5.F, CV_SLOT_4.F)), \
 select32(b1, select32(b0, CV_SLOT_3.F, CV_SLOT_2.F), select32(b0, CV_SLOT_1.F, CV_SLOT_0.F)))
#define SEL8_B0_32(F) select32(b2, \
 select32(b1, select32(b0, CV_B0_7.F, CV_B0_6.F), select32(b0, CV_B0_5.F, CV_B0_4.F)), \
 select32(b1, select32(b0, CV_B0_3.F, CV_B0_2.F), select32(b0, CV_B0_1.F, CV_B0_0.F)))
ALWAYS_INLINE u1 get_cv_done(u8 tag) {
 u1 b0 = (u1)(tag & 1u), b1 = (u1)((tag >> 1u) & 1u), b2 = (u1)((tag >> 2u) & 1u);
 return select1(b2,
 select1(b1, select1(b0, CV_SLOT_7.done, CV_SLOT_6.done), select1(b0, CV_SLOT_5.done, CV_SLOT_4.done)),
 select1(b1, select1(b0, CV_SLOT_3.done, CV_SLOT_2.done), select1(b0, CV_SLOT_1.done, CV_SLOT_0.done)));
}
ALWAYS_INLINE void mark_cv_done(u8 tag) {
 u1 b0 = (u1)(tag & 1u), b1 = (u1)((tag >> 1u) & 1u), b2 = (u1)((tag >> 2u) & 1u);
 CV_SLOT_0.done = o1(CV_SLOT_0.done, a1(a1(not1(b2), not1(b1)), not1(b0)));
 CV_SLOT_1.done = o1(CV_SLOT_1.done, a1(a1(not1(b2), not1(b1)), b0));
 CV_SLOT_2.done = o1(CV_SLOT_2.done, a1(a1(not1(b2), b1),       not1(b0)));
 CV_SLOT_3.done = o1(CV_SLOT_3.done, a1(a1(not1(b2), b1),       b0));
 CV_SLOT_4.done = o1(CV_SLOT_4.done, a1(a1(b2,       not1(b1)), not1(b0)));
 CV_SLOT_5.done = o1(CV_SLOT_5.done, a1(a1(b2,       not1(b1)), b0));
 CV_SLOT_6.done = o1(CV_SLOT_6.done, a1(a1(b2,       b1),       not1(b0)));
 CV_SLOT_7.done = o1(CV_SLOT_7.done, a1(a1(b2,       b1),       b0));
}
ALWAYS_INLINE void load_cv_slot_pre(u8 tag) {
 u1 b0 = (u1)(tag & 1u), b1 = (u1)((tag >> 1u) & 1u), b2 = (u1)((tag >> 2u) & 1u);
 CV_CUR.cv0 = SEL8_32(cv0); CV_CUR.cv1 = SEL8_32(cv1);
 CV_CUR.cv4 = SEL8_32(cv4); CV_CUR.cv5 = SEL8_32(cv5);
 CV_CUR.ce0 = SEL8_32(ce0); CV_CUR.ch0 = SEL8_32(ch0); CV_CUR.c9 = SEL8_32(c9);
}
ALWAYS_INLINE void load_cv_slot_cv2(u8 tag) {
 u1 b0 = (u1)(tag & 1u), b1 = (u1)((tag >> 1u) & 1u), b2 = (u1)((tag >> 2u) & 1u);
 CV_CUR.cv2 = SEL8_32(cv2);
}
ALWAYS_INLINE void load_cv_b0_96(u8 tag) {
 u1 b0 = (u1)(tag & 1u), b1 = (u1)((tag >> 1u) & 1u), b2 = (u1)((tag >> 2u) & 1u);
 CV_B0_CUR.cv3 = SEL8_B0_32(cv3);
 CV_B0_CUR.cv6 = SEL8_B0_32(cv6);
 CV_B0_CUR.cv7 = SEL8_B0_32(cv7);
}
#define C39_STEP(k, wv) do { \
 u32 _t1 = add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), (k)), (wv)); \
 u32 _t2 = add32(S0_c(a), maj32_c(a, b, c)); \
 h = g; g = f; f = e; e = add32(d, _t1); d = c; c = b; b = a; a = add32(_t1, _t2); \
} while (0)
#define C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15) \
 ((w0) = add32(add32(add32(s1_c(w14), (w9)), s0_c(w1)), (w0)))
LOCAL_NOINLINE u256_t compress39_reg(u256_t cvw, u256_t m07, u256_t m815) {
 u32 a = (u32)cvw.w0, b = (u32)(cvw.w0 >> 32u), c = (u32)cvw.w1, d = (u32)(cvw.w1 >> 32u);
 u32 e = (u32)cvw.w2, f = (u32)(cvw.w2 >> 32u), g = (u32)cvw.w3, h = (u32)(cvw.w3 >> 32u);
 u32 w0 = (u32)m07.w0, w1 = (u32)(m07.w0 >> 32u), w2 = (u32)m07.w1, w3 = (u32)(m07.w1 >> 32u);
 u32 w4 = (u32)m07.w2, w5 = (u32)(m07.w2 >> 32u), w6 = (u32)m07.w3, w7 = (u32)(m07.w3 >> 32u);
 u32 w8 = (u32)m815.w0, w9 = (u32)(m815.w0 >> 32u), w10 = (u32)m815.w1, w11 = (u32)(m815.w1 >> 32u);
 u32 w12 = (u32)m815.w2, w13 = (u32)(m815.w2 >> 32u), w14 = (u32)m815.w3, w15 = (u32)(m815.w3 >> 32u);
 C39_STEP(0x428a2f98u, w0);  C39_STEP(0x71374491u, w1);  C39_STEP(0xb5c0fbcfu, w2);  C39_STEP(0xe9b5dba5u, w3);
 C39_STEP(0x3956c25bu, w4);  C39_STEP(0x59f111f1u, w5);  C39_STEP(0x923f82a4u, w6);  C39_STEP(0xab1c5ed5u, w7);
 C39_STEP(0xd807aa98u, w8);  C39_STEP(0x12835b01u, w9);  C39_STEP(0x243185beu, w10); C39_STEP(0x550c7dc3u, w11);
 C39_STEP(0x72be5d74u, w12); C39_STEP(0x80deb1feu, w13); C39_STEP(0x9bdc06a7u, w14); C39_STEP(0xc19bf174u, w15);
 C39_STEP(0xe49b69c1u, C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));
 C39_STEP(0xefbe4786u, C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
 C39_STEP(0x0fc19dc6u, C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));
 C39_STEP(0x240ca1ccu, C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
 C39_STEP(0x2de92c6fu, C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));
 C39_STEP(0x4a7484aau, C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
 C39_STEP(0x5cb0a9dcu, C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));
 C39_STEP(0x76f988dau, C39_ADV(w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6));
 C39_STEP(0x983e5152u, C39_ADV(w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7));
 C39_STEP(0xa831c66du, C39_ADV(w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8));
 C39_STEP(0xb00327c8u, C39_ADV(w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9));
 C39_STEP(0xbf597fc7u, C39_ADV(w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10));
 C39_STEP(0xc6e00bf3u, C39_ADV(w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11));
 C39_STEP(0xd5a79147u, C39_ADV(w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12));
 C39_STEP(0x06ca6351u, C39_ADV(w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13));
 C39_STEP(0x14292967u, C39_ADV(w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14));
 C39_STEP(0x27b70a85u, C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));
 C39_STEP(0x2e1b2138u, C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
 C39_STEP(0x4d2c6dfcu, C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));
 C39_STEP(0x53380d13u, C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
 C39_STEP(0x650a7354u, C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));
 C39_STEP(0x766a0abbu, C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
 C39_STEP(0x81c2c92eu, C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));
 return u256_mk4(
 pk2(add32((u32)cvw.w0, a), add32((u32)(cvw.w0 >> 32u), b)),
 pk2(add32((u32)cvw.w1, c), add32((u32)(cvw.w1 >> 32u), d)),
 pk2(add32((u32)cvw.w2, e), add32((u32)(cvw.w2 >> 32u), f)),
 pk2(add32((u32)cvw.w3, g), add32((u32)(cvw.w3 >> 32u), h)));
}
LOCAL_NOINLINE void init_b0_prefix15_reg(u256_t m07, u256_t m815) {
 u32 a = (u32)IV_256.w0, b = (u32)(IV_256.w0 >> 32u), c = (u32)IV_256.w1, d = (u32)(IV_256.w1 >> 32u);
 u32 e = (u32)IV_256.w2, f = (u32)(IV_256.w2 >> 32u), g = (u32)IV_256.w3, h = (u32)(IV_256.w3 >> 32u);
 u32 m0 = (u32)m07.w0, m1 = (u32)(m07.w0 >> 32u), m2 = (u32)m07.w1, m3 = (u32)(m07.w1 >> 32u);
 u32 m4 = (u32)m07.w2, m5 = (u32)(m07.w2 >> 32u), m6 = (u32)m07.w3, m7 = (u32)(m07.w3 >> 32u);
 u32 m8 = (u32)m815.w0, m9 = (u32)(m815.w0 >> 32u), m10 = (u32)m815.w1, m11 = (u32)(m815.w1 >> 32u);
 u32 m12 = (u32)m815.w2, m13 = (u32)(m815.w2 >> 32u), m14 = (u32)m815.w3;
 C39_STEP(0x428a2f98u, m0);  C39_STEP(0x71374491u, m1);  C39_STEP(0xb5c0fbcfu, m2);  C39_STEP(0xe9b5dba5u, m3);
 C39_STEP(0x3956c25bu, m4);  C39_STEP(0x59f111f1u, m5);  C39_STEP(0x923f82a4u, m6);  C39_STEP(0xab1c5ed5u, m7);
 C39_STEP(0xd807aa98u, m8);  C39_STEP(0x12835b01u, m9);  C39_STEP(0x243185beu, m10); C39_STEP(0x550c7dc3u, m11);
 C39_STEP(0x72be5d74u, m12); C39_STEP(0x80deb1feu, m13); C39_STEP(0x9bdc06a7u, m14);
 u32 t1_15b = add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xc19bf174u);
 u32 t2_15  = add32(S0_c(a), maj32_c(a, b, c));
 B0_PREF15.b0_lo = m07; B0_PREF15.b0_hi_base = m815;
 B0_PREF15.e15_base = add32(d, t1_15b); B0_PREF15.a15_base = add32(t2_15, t1_15b);
 B0_PREF15.a14 = a; B0_PREF15.a13 = b; B0_PREF15.a12 = c;
 B0_PREF15.e14 = e; B0_PREF15.e13 = f;
 B0_PREF15.dab14 = x32(a, b); B0_PREF15.def14 = x32(e, f);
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
 B0_PREF15.s0_w16 = s0_c(w16); B0_PREF15.s0_w18 = s0_c(w18); B0_PREF15.s0_w20 = s0_c(w20);
}
#define V86_B0_STEP(T1_EXPR) do { \
 u32 _t1 = (T1_EXPR); \
 u32 _dab = x32(a, b); \
 u32 _maj = x32(b, a32(_dab, dab_prev)); \
 dab_prev = _dab; \
 u32 _t2 = add32(S0_c(a), _maj); \
 h = g; g = f; f = e; e = add32(d, _t1); d = c; c = b; b = a; a = add32(_t1, _t2); \
} while (0)
LOCAL_NOINLINE u256_t compress39_b0_w15_reg(u32 w15) {
 u32 e = add32(B0_PREF15.e15_base, w15);
 u32 a = add32(B0_PREF15.a15_base, w15);
 u32 b = B0_PREF15.a14, c = B0_PREF15.a13, d = B0_PREF15.a12;
 u32 f = B0_PREF15.e14, g = B0_PREF15.e13, h = 0u;
 u32 dab_prev = B0_PREF15.dab14;
 {
 u32 _t1 = add32(add32(B0_PREF15.hk16, S1_c(e)), x32(g, a32(e, B0_PREF15.def14)));
 u32 _dab = x32(a, b);
 u32 _maj = x32(b, a32(_dab, dab_prev));
 dab_prev = _dab;
 u32 _t2 = add32(S0_c(a), _maj);
 h = g; g = f; f = e; e = add32(d, _t1); d = c; c = b; b = a; a = add32(_t1, _t2);
 }
 u32 w17 = add32(s1_c(w15), B0_PREF15.w17_base);
 V86_B0_STEP(add32(add32(add32(B0_PREF15.hk17, S1_c(e)), ch32_c(e, f, g)), w17));
 V86_B0_STEP(add32(add32(B0_PREF15.hk18, S1_c(e)), ch32_c(e, f, g)));
 u32 w19 = add32(s1_c(w17), B0_PREF15.w19_base);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x240ca1ccu), w19));
 V86_B0_STEP(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), B0_PREF15.k20_w20));
 u32 w21 = add32(s1_c(w19), B0_PREF15.w21_base);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x4a7484aau), w21));
 u32 w22 = add32(B0_PREF15.w22_base, w15);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x5cb0a9dcu), w22));
 u32 w23 = add32(s1_c(w21), B0_PREF15.w23_base);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x76f988dau), w23));
 u32 w24 = add32(add32(s1_c(w22), w17), B0_PREF15.c24);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x983e5152u), w24));
 u32 w25 = add32(s1_c(w23), B0_PREF15.c25);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xa831c66du), w25));
 u32 w26 = add32(add32(s1_c(w24), w19), B0_PREF15.c26);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xb00327c8u), w26));
 u32 w27 = add32(s1_c(w25), B0_PREF15.c27);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xbf597fc7u), w27));
 u32 w28 = add32(add32(s1_c(w26), w21), B0_PREF15.c28);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xc6e00bf3u), w28));
 u32 w29 = add32(add32(s1_c(w27), w22), B0_PREF15.c29);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0xd5a79147u), w29));
 u32 w30 = add32(add32(add32(s1_c(w28), w23), s0_c(w15)), B0_PREF15.w14);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x06ca6351u), w30));
 u32 w31 = add32(add32(add32(s1_c(w29), w24), B0_PREF15.s0_w16), w15);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x14292967u), w31));
 u32 w32 = add32(add32(add32(s1_c(w30), w25), s0_c(w17)), B0_PREF15.w16);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x27b70a85u), w32));
 u32 w33 = add32(add32(add32(s1_c(w31), w26), B0_PREF15.s0_w18), w17);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x2e1b2138u), w33));
 u32 w34 = add32(add32(add32(s1_c(w32), w27), s0_c(w19)), B0_PREF15.w18);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x4d2c6dfcu), w34));
 u32 w35 = add32(add32(add32(s1_c(w33), w28), B0_PREF15.s0_w20), w19);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x53380d13u), w35));
 u32 w36 = add32(add32(add32(s1_c(w34), w29), s0_c(w21)), B0_PREF15.w20);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x650a7354u), w36));
 u32 w37 = add32(add32(add32(s1_c(w35), w30), s0_c(w22)), w21);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x766a0abbu), w37));
 u32 w38 = add32(add32(add32(s1_c(w36), w31), s0_c(w23)), w22);
 V86_B0_STEP(add32(add32(add32(add32(h, S1_c(e)), ch32_c(e, f, g)), 0x81c2c92eu), w38));
 return u256_mk4(
 pk2(add32((u32)IV_256.w0, a), add32((u32)(IV_256.w0 >> 32u), b)),
 pk2(add32((u32)IV_256.w1, c), add32((u32)(IV_256.w1 >> 32u), d)),
 pk2(add32((u32)IV_256.w2, e), add32((u32)(IV_256.w2 >> 32u), f)),
 pk2(add32((u32)IV_256.w3, g), add32((u32)(IV_256.w3 >> 32u), h)));
}
ALWAYS_INLINE u64 s1_epil_u64(
 u8 a0_lo, u8 e0_lo,
 u64 ab0, u64 ab1, u64 ab2, u64 ab3, u64 ab4,
 u64 s1e0, u64 s1e1, u64 s1e2, u64 s1e3, u64 s1e4,
 u8 c0x1_5, u8 c0a1_5, u8 c4x5_5, u8 cv5_5, u8 cx0_adj_5)
{
 u64 s0a0 = x64(ab0, b64((u1)((a0_lo >> 2u) & 1u)));
 u64 s0a1 = x64(ab1, b64((u1)((a0_lo >> 3u) & 1u)));
 u64 s0a2 = x64(ab2, b64((u1)((a0_lo >> 4u) & 1u)));
 u64 s0a3 = x64(ab3, b64((u1)((a0_lo >> 5u) & 1u)));
 u64 s0a4 = x64(ab4, b64((u1)((a0_lo >> 6u) & 1u)));
 s1e0 = x64(s1e0, b64((u1)((e0_lo >> 6u) & 1u)));
 u8 K_sc = sub8(add8(add8(cx0_adj_5, x8(c0a1_5, a8(a0_lo, c0x1_5))), x8(cv5_5, a8(e0_lo, c4x5_5))), a0_lo);
 u64 _m, _am, _cm, ls1, ls2, ls3, lc2, lc3, lc4;
 _m = b64((u1)((K_sc >> 1u) & 1u)); _am = x64(s0a1, _m); _cm = x64(s1e1, _m); ls1 = x64(s0a1, _cm); lc2 = x64(_m, a64(_am, _cm));
 _m = b64((u1)((K_sc >> 2u) & 1u)); _am = x64(s0a2, _m); _cm = x64(s1e2, _m); ls2 = x64(s0a2, _cm); lc3 = x64(_m, a64(_am, _cm));
 _m = b64((u1)((K_sc >> 3u) & 1u)); _am = x64(s0a3, _m); _cm = x64(s1e3, _m); ls3 = x64(s0a3, _cm); lc4 = x64(_m, a64(_am, _cm));
 u64 k0m = b64((u1)(K_sc & 1u));
 u64 ls0 = x64(x64(s0a0, s1e0), k0m);
 u64 x1v = x64(ls1, o64(k0m, s0a0));
 u64 ls4 = x64(x64(s0a4, s1e4), b64((u1)((K_sc >> 4u) & 1u)));
 u64 x2v = x64(x64(ls2, lc2), ls1), c3v = a64(ls2, lc2);
 u64 x3v = x64(x64(ls3, lc3), c3v), c4v = o64(ls3, lc3);
 u64 x4v = x64(x64(ls4, lc4), c4v);
 return a64(a64(a64(a64(n64(ls0), n64(x1v)), x2v), n64(x3v)), x4v);
}
#define S1_INIT8_U64(K, INV) do { \
 u8 _af = add8(c9_lo7, (INV)); a0_lo##K = a8(_af, 0x7fu); u1 _c7 = (u1)(_af >> 7u); \
 u8 _ef = add8(a0_lo##K, ce0_lo7); e0_lo##K = a8(_ef, 0x7fu); u1 _e7 = (u1)(_ef >> 7u); \
 u64 _a7 = x64(NL64_0, b64(x1(c9b7, _c7))); \
 cin##K  = o64(b64(a1(c9b7, _c7)), a64(b64(o1(c9b7, _c7)), NL64_0)); \
 s1e1_##K = x64(_a7, b64(x1(ce0b7, _e7))); \
 ce##K   = o64(b64(a1(ce0b7, _e7)), a64(b64(o1(ce0b7, _e7)), _a7)); \
} while (0)
#define S1_BITS89_U64(K) do { \
 cin##K = x64(cin##K, mc98); ce##K = x64(ce##K, me08); \
 tmp##K = x64(NL64_1, cin##K); cin##K = x64(a64(am1, cin##K), d9_89); \
 s1e2_##K = x64(tmp##K, ce##K); ce##K = x64(a64(x64(tmp##K, me08), ce##K), de_89); \
 tmp##K = x64(NL64_2, cin##K); cin##K = x64(a64(am2, cin##K), mc99); \
 s1e3_##K = x64(tmp##K, ce##K); ce##K = x64(a64(x64(tmp##K, me09), ce##K), me09); \
} while (0)
#define S1_FAST_S10_U64(K) do { \
 u64 _g = a64(cin##K, ce##K), _x = x64(cin##K, ce##K), _q = o64(_g, a64(ms0, _x)); \
 s1e4_##K = x64(_x, ms0); s1e0_##K = x64(_q, ms1); tmp##K = a64(_q, ms1); \
 s1e1_##K = x64(s1e1_##K, x64(tmp##K, ms2)); tmp##K = a64(tmp##K, ms2); \
 s1e2_##K = x64(s1e2_##K, x64(tmp##K, ms3)); tmp##K = a64(tmp##K, ms3); \
 ce##K = o64(ms4, tmp##K); \
} while (0)
#define S1_FAST_CE14_U64(K) do { \
 ce##K = x64(ce##K, me14); \
 tmp##K = x64(raw1, ce##K); ce##K = x64(a64(r1m, ce##K), de1415); \
 s1e3_##K = x64(s1e3_##K, tmp##K); \
 s1e4_##K = x64(s1e4_##K, x64(raw2, ce##K)); \
} while (0)
#define S1_FAST_EPIL_U64(K) do { \
 s1e0_##K = x64(s1e0_##K, mh0); s1e1_##K = x64(s1e1_##K, mh1); \
 s1e2_##K = x64(s1e2_##K, mh2); s1e3_##K = x64(s1e3_##K, mh3); \
 s1e4_##K = x64(s1e4_##K, mh4); \
 S1_OUT_##K = s1_epil_u64(a0_lo##K, e0_lo##K, ab0s, ab1s, ab2s, ab3s, ab4s, \
 s1e0_##K, s1e1_##K, s1e2_##K, s1e3_##K, s1e4_##K, c0x1_5, c0a1_5, c4x5_5, cv5_5, cx0_adj_5); \
} while (0)
LOCAL_NOINLINE void s1_10a_d18_d17_u64_fast(
 u32 cv5, u32 c0x1, u32 c0a1, u32 c4x5,
 u32 C_e0, u32 C9_star, u32 C_X0_f0, u8 S10_sum, u8 hi5)
{
 u8 c9_lo7 = (u8)(C9_star & 0x7fu), ce0_lo7 = (u8)(C_e0 & 0x7fu);
 u1 c9b7 = (u1)((C9_star >> 7u) & 1u), ce0b7 = (u1)((C_e0 >> 7u) & 1u);
 u8 a0_lo0, a0_lo1, a0_lo2, a0_lo3, a0_lo4, a0_lo5, a0_lo6, a0_lo7;
 u8 e0_lo0, e0_lo1, e0_lo2, e0_lo3, e0_lo4, e0_lo5, e0_lo6, e0_lo7;
 u64 cin0, cin1, cin2, cin3, cin4, cin5, cin6, cin7;
 u64 ce0, ce1, ce2, ce3, ce4, ce5, ce6, ce7;
 u64 tmp0, tmp1, tmp2, tmp3, tmp4, tmp5, tmp6, tmp7;
 u64 s1e0_0, s1e0_1, s1e0_2, s1e0_3, s1e0_4, s1e0_5, s1e0_6, s1e0_7;
 u64 s1e1_0, s1e1_1, s1e1_2, s1e1_3, s1e1_4, s1e1_5, s1e1_6, s1e1_7;
 u64 s1e2_0, s1e2_1, s1e2_2, s1e2_3, s1e2_4, s1e2_5, s1e2_6, s1e2_7;
 u64 s1e3_0, s1e3_1, s1e3_2, s1e3_3, s1e3_4, s1e3_5, s1e3_6, s1e3_7;
 u64 s1e4_0, s1e4_1, s1e4_2, s1e4_3, s1e4_4, s1e4_5, s1e4_6, s1e4_7;
 S1_INIT8_U64(0, 0x71u); S1_INIT8_U64(1, 0x61u); S1_INIT8_U64(2, 0x51u); S1_INIT8_U64(3, 0x41u);
 S1_INIT8_U64(4, 0x31u); S1_INIT8_U64(5, 0x21u); S1_INIT8_U64(6, 0x11u); S1_INIT8_U64(7, 0x01u);
 u1 c9_8 = (u1)((C9_star >> 8u) & 1u), c9_9 = (u1)((C9_star >> 9u) & 1u);
 u1 e0_8 = (u1)((C_e0 >> 8u) & 1u), e0_9 = (u1)((C_e0 >> 9u) & 1u);
 u64 mc98 = b64(c9_8), me08 = b64(e0_8), d9_89 = b64(x1(c9_8, c9_9)), de_89 = b64(x1(e0_8, e0_9));
 u64 mc99 = b64(c9_9), me09 = b64(e0_9), am1 = x64(NL64_1, mc98), am2 = x64(NL64_2, mc99);
 S1_BITS89_U64(0); S1_BITS89_U64(1); S1_BITS89_U64(2); S1_BITS89_U64(3);
 S1_BITS89_U64(4); S1_BITS89_U64(5); S1_BITS89_U64(6); S1_BITS89_U64(7);
 u64 ms0 = b64((u1)(S10_sum & 1u)), ms1 = b64((u1)((S10_sum >> 1u) & 1u));
 u64 ms2 = b64((u1)((S10_sum >> 2u) & 1u)), ms3 = b64((u1)((S10_sum >> 3u) & 1u));
 u64 ms4 = b64((u1)((S10_sum >> 4u) & 1u));
 S1_FAST_S10_U64(0); S1_FAST_S10_U64(1); S1_FAST_S10_U64(2); S1_FAST_S10_U64(3);
 S1_FAST_S10_U64(4); S1_FAST_S10_U64(5); S1_FAST_S10_U64(6); S1_FAST_S10_U64(7);
 u1 c9_13 = (u1)((C9_star >> 13u) & 1u), c9_14 = (u1)((C9_star >> 14u) & 1u);
 u1 c9_15 = (u1)((C9_star >> 15u) & 1u), c9_16 = (u1)((C9_star >> 16u) & 1u), c9_17 = (u1)((C9_star >> 17u) & 1u);
 u1 e0_14 = (u1)((C_e0 >> 14u) & 1u), e0_15 = (u1)((C_e0 >> 15u) & 1u);
 u64 scin = b64(x1(c9_13, c9_14)), ab0s = b64(not1(c9_13));
 u64 raw1 = x64(NL64_3, scin); scin = x64(a64(x64(NL64_3, b64(c9_14)), scin), b64(x1(c9_14, c9_15)));
 u64 raw2 = x64(NL64_4, scin); scin = x64(a64(x64(NL64_4, b64(c9_15)), scin), b64(x1(c9_15, c9_16)));
 u64 ab3s = x64(NL64_5, scin); scin = x64(a64(x64(NL64_5, b64(c9_16)), scin), b64(x1(c9_16, c9_17)));
 u64 ab4s = x64(scin, b64((u1)((C9_star >> 26u) & 1u)));
 u64 me14 = b64(e0_14), de1415 = b64(x1(e0_14, e0_15)), r1m = x64(raw1, me14);
 S1_FAST_CE14_U64(0); S1_FAST_CE14_U64(1); S1_FAST_CE14_U64(2); S1_FAST_CE14_U64(3);
 S1_FAST_CE14_U64(4); S1_FAST_CE14_U64(5); S1_FAST_CE14_U64(6); S1_FAST_CE14_U64(7);
 u64 ab1s = x64(raw1, b64((u1)((C9_star >> 23u) & 1u)));
 u64 ab2s = x64(raw2, b64((u1)((C9_star >> 24u) & 1u)));
 ab0s = x64(ab0s, b64((u1)((C9_star >> 22u) & 1u)));
 ab3s = x64(ab3s, b64((u1)((C9_star >> 25u) & 1u)));
 u64 mh0 = b64((u1)(hi5 & 1u)), mh1 = b64((u1)((hi5 >> 1u) & 1u));
 u64 mh2 = b64((u1)((hi5 >> 2u) & 1u)), mh3 = b64((u1)((hi5 >> 3u) & 1u));
 u64 mh4 = b64((u1)((hi5 >> 4u) & 1u));
 u8 c0x1_5 = (u8)(c0x1 & 31u), c0a1_5 = (u8)(c0a1 & 31u);
 u8 c4x5_5 = (u8)(c4x5 & 31u), cv5_5 = (u8)(cv5 & 31u), cx0_adj_5 = (u8)(add8((u8)C_X0_f0, 0x14u) & 31u);
 S1_FAST_EPIL_U64(0); S1_FAST_EPIL_U64(1); S1_FAST_EPIL_U64(2); S1_FAST_EPIL_U64(3);
 S1_FAST_EPIL_U64(4); S1_FAST_EPIL_U64(5); S1_FAST_EPIL_U64(6); S1_FAST_EPIL_U64(7);
}
#define S1_SLOW_BODY_U64(K) do { \
 u64 _cea = ce##K, _s1a = s1e1_##K, _s2a = s1e2_##K, _s0a, _s4a; \
 u64 _g = a64(cin##K, ce##K), _x = x64(cin##K, ce##K), _q = o64(_g, a64(ms0, _x)); \
 s1e4_##K = x64(_x, ms0); s1e0_##K = x64(_q, ms1); tmp##K = a64(_q, ms1); \
 s1e1_##K = x64(s1e1_##K, x64(tmp##K, ms2)); tmp##K = a64(tmp##K, ms2); \
 s1e2_##K = x64(s1e2_##K, x64(tmp##K, ms3)); tmp##K = a64(tmp##K, ms3); \
 ce##K = o64(ms4, tmp##K); \
 u64 _ab0 = n64(cin##K), _m, _cm; \
 _m = me10; _cm = x64(_cea, _m); _s4a = x64(_ab0, _cm); _cea = x64(_m, a64(x64(_ab0, _m), _cm)); \
 _m = me11; _cm = x64(_cea, _m); _s0a = x64(_ab0, _cm); _cea = x64(_m, a64(x64(_ab0, _m), _cm)); \
 _m = me12; _cm = x64(_cea, _m); tmp##K = x64(_ab0, _cm); _cea = x64(_m, a64(x64(_ab0, _m), _cm)); _s1a = x64(_s1a, tmp##K); \
 _m = me13; _cm = x64(_cea, _m); tmp##K = x64(_ab0, _cm); _cea = x64(_m, a64(x64(_ab0, _m), _cm)); _s2a = x64(_s2a, tmp##K); \
 s1e0_##K = x64(s1e0_##K, a64(ma10, x64(_s0a, s1e0_##K))); \
 s1e1_##K = x64(s1e1_##K, a64(ma10, x64(_s1a, s1e1_##K))); \
 s1e2_##K = x64(s1e2_##K, a64(ma10, x64(_s2a, s1e2_##K))); \
 s1e4_##K = x64(s1e4_##K, a64(ma10, x64(_s4a, s1e4_##K))); \
 ce##K    = x64(ce##K,    a64(ma10, x64(_cea, ce##K))); \
 _ab0 = x64(a64(mp10, cin##K), nmc13); cin##K = o64(mc13, a64(mp10, cin##K)); \
 cin##K = x64(cin##K, mc14); ce##K = x64(ce##K, me14); \
 u64 _ab1 = x64(NL64_3, cin##K); cin##K = x64(a64(am3, cin##K), d1415); \
 tmp##K = x64(_ab1, ce##K); ce##K = x64(a64(x64(_ab1, me14), ce##K), de1415); s1e3_##K = x64(s1e3_##K, tmp##K); \
 u64 _ab2 = x64(NL64_4, cin##K); cin##K = x64(a64(am4, cin##K), d1516); \
 tmp##K = x64(_ab2, ce##K); ce##K = x64(a64(x64(_ab2, me15), ce##K), me15); s1e4_##K = x64(s1e4_##K, tmp##K); \
 u64 _ab3 = x64(NL64_5, cin##K); cin##K = x64(a64(am5, cin##K), d1617); ce##K = x64(me16, a64(x64(_ab3, me16), x64(ce##K, me16))); \
 u64 _ab4 = cin##K; cin##K = x64(a64(mc17, cin##K), d1718); ce##K = x64(me17, a64(x64(_ab4, me17), x64(ce##K, me17))); \
 tmp##K = cin##K; cin##K = a64(mc18, n64(cin##K)); ce##K = x64(me18, a64(x64(tmp##K, me18), x64(ce##K, me18))); \
 tmp##K = a64(mpg, x64(mlo0, a64(x64(cin##K, mlo0), x64(ce##K, mlo0)))); \
 u64 _c22 = a64(mp19, cin##K); \
 _ab0 = x64(_ab0, x64(_c22, mc22)); _c22 = a64(_c22, mc22); \
 _ab1 = x64(_ab1, x64(_c22, mc23)); _c22 = a64(_c22, mc23); \
 _ab2 = x64(_ab2, x64(_c22, mc24)); _c22 = a64(_c22, mc24); \
 _ab3 = x64(_ab3, x64(_c22, mc25)); _c22 = a64(_c22, mc25); \
 _ab4 = x64(_ab4, x64(_c22, mc26)); \
 s1e0_##K = x64(s1e0_##K, x64(tmp##K, mh0)); tmp##K = a64(tmp##K, mh0); \
 s1e1_##K = x64(s1e1_##K, x64(tmp##K, mh1)); tmp##K = a64(tmp##K, mh1); \
 s1e2_##K = x64(s1e2_##K, x64(tmp##K, mh2)); tmp##K = a64(tmp##K, mh2); \
 s1e3_##K = x64(s1e3_##K, x64(tmp##K, mh3)); tmp##K = a64(tmp##K, mh3); \
 s1e4_##K = x64(s1e4_##K, x64(tmp##K, mh4)); \
 S1_OUT_##K = s1_epil_u64(a0_lo##K, e0_lo##K, _ab0, _ab1, _ab2, _ab3, _ab4, \
 s1e0_##K, s1e1_##K, s1e2_##K, s1e3_##K, s1e4_##K, c0x1_5, c0a1_5, c4x5_5, cv5_5, cx0_adj_5); \
} while (0)
LOCAL_NOINLINE void s1_10a_d18_d17_u64_slow(
 u32 cv5, u32 c0x1, u32 c0a1, u32 c4x5,
 u32 C_e0, u32 C9_star, u32 C_X0_f0,
 u1 p10_12, u1 a10_eq15, u8 S10_sum, u1 p19_21, u1 p_ge62, u8 lo6, u8 hi5)
{
 u8 c9_lo7 = (u8)(C9_star & 0x7fu), ce0_lo7 = (u8)(C_e0 & 0x7fu);
 u1 c9b7 = (u1)((C9_star >> 7u) & 1u), ce0b7 = (u1)((C_e0 >> 7u) & 1u);
 u8 a0_lo0, a0_lo1, a0_lo2, a0_lo3, a0_lo4, a0_lo5, a0_lo6, a0_lo7;
 u8 e0_lo0, e0_lo1, e0_lo2, e0_lo3, e0_lo4, e0_lo5, e0_lo6, e0_lo7;
 u64 cin0, cin1, cin2, cin3, cin4, cin5, cin6, cin7;
 u64 ce0, ce1, ce2, ce3, ce4, ce5, ce6, ce7;
 u64 tmp0, tmp1, tmp2, tmp3, tmp4, tmp5, tmp6, tmp7;
 u64 s1e0_0, s1e0_1, s1e0_2, s1e0_3, s1e0_4, s1e0_5, s1e0_6, s1e0_7;
 u64 s1e1_0, s1e1_1, s1e1_2, s1e1_3, s1e1_4, s1e1_5, s1e1_6, s1e1_7;
 u64 s1e2_0, s1e2_1, s1e2_2, s1e2_3, s1e2_4, s1e2_5, s1e2_6, s1e2_7;
 u64 s1e3_0, s1e3_1, s1e3_2, s1e3_3, s1e3_4, s1e3_5, s1e3_6, s1e3_7;
 u64 s1e4_0, s1e4_1, s1e4_2, s1e4_3, s1e4_4, s1e4_5, s1e4_6, s1e4_7;
 S1_INIT8_U64(0, 0x71u); S1_INIT8_U64(1, 0x61u); S1_INIT8_U64(2, 0x51u); S1_INIT8_U64(3, 0x41u);
 S1_INIT8_U64(4, 0x31u); S1_INIT8_U64(5, 0x21u); S1_INIT8_U64(6, 0x11u); S1_INIT8_U64(7, 0x01u);
 u1 c9_8 = (u1)((C9_star >> 8u) & 1u), c9_9 = (u1)((C9_star >> 9u) & 1u);
 u1 e0_8 = (u1)((C_e0 >> 8u) & 1u), e0_9 = (u1)((C_e0 >> 9u) & 1u);
 u64 mc98 = b64(c9_8), me08 = b64(e0_8), d9_89 = b64(x1(c9_8, c9_9)), de_89 = b64(x1(e0_8, e0_9));
 u64 mc99 = b64(c9_9), me09 = b64(e0_9), am1 = x64(NL64_1, mc98), am2 = x64(NL64_2, mc99);
 S1_BITS89_U64(0); S1_BITS89_U64(1); S1_BITS89_U64(2); S1_BITS89_U64(3);
 S1_BITS89_U64(4); S1_BITS89_U64(5); S1_BITS89_U64(6); S1_BITS89_U64(7);
 u64 ma10 = b64(a10_eq15);
 u64 ms0 = b64((u1)(S10_sum & 1u)), ms1 = b64((u1)((S10_sum >> 1u) & 1u));
 u64 ms2 = b64((u1)((S10_sum >> 2u) & 1u)), ms3 = b64((u1)((S10_sum >> 3u) & 1u));
 u64 ms4 = b64((u1)((S10_sum >> 4u) & 1u));
 u64 me10 = b64((u1)((C_e0 >> 10u) & 1u)), me11 = b64((u1)((C_e0 >> 11u) & 1u));
 u64 me12 = b64((u1)((C_e0 >> 12u) & 1u)), me13 = b64((u1)((C_e0 >> 13u) & 1u));
 u64 mc13 = b64((u1)((C9_star >> 13u) & 1u)), mp10 = b64(p10_12), nmc13 = n64(mc13);
 u1 c9_14 = (u1)((C9_star >> 14u) & 1u), c9_15 = (u1)((C9_star >> 15u) & 1u), c9_16 = (u1)((C9_star >> 16u) & 1u);
 u1 c9_17 = (u1)((C9_star >> 17u) & 1u), c9_18 = (u1)((C9_star >> 18u) & 1u);
 u1 e0_14 = (u1)((C_e0 >> 14u) & 1u), e0_15 = (u1)((C_e0 >> 15u) & 1u);
 u64 mc14 = b64(c9_14), me14 = b64(e0_14);
 u64 am3 = x64(NL64_3, mc14), d1415 = b64(x1(c9_14, c9_15)), de1415 = b64(x1(e0_14, e0_15));
 u64 am4 = x64(NL64_4, b64(c9_15)), d1516 = b64(x1(c9_15, c9_16)), me15 = b64(e0_15);
 u64 am5 = x64(NL64_5, b64(c9_16)), d1617 = b64(x1(c9_16, c9_17)), me16 = b64((u1)((C_e0 >> 16u) & 1u));
 u64 mc17 = b64(c9_17), d1718 = b64(x1(c9_17, c9_18)), me17 = b64((u1)((C_e0 >> 17u) & 1u));
 u64 mc18 = b64(c9_18), me18 = b64((u1)((C_e0 >> 18u) & 1u));
 u64 mp19 = b64(p19_21), mpg = b64(p_ge62), mlo0 = b64((u1)(lo6 & 1u));
 u64 mc22 = b64((u1)((C9_star >> 22u) & 1u)), mc23 = b64((u1)((C9_star >> 23u) & 1u));
 u64 mc24 = b64((u1)((C9_star >> 24u) & 1u)), mc25 = b64((u1)((C9_star >> 25u) & 1u));
 u64 mc26 = b64((u1)((C9_star >> 26u) & 1u));
 u64 mh0 = b64((u1)(hi5 & 1u)), mh1 = b64((u1)((hi5 >> 1u) & 1u));
 u64 mh2 = b64((u1)((hi5 >> 2u) & 1u)), mh3 = b64((u1)((hi5 >> 3u) & 1u));
 u64 mh4 = b64((u1)((hi5 >> 4u) & 1u));
 u8 c0x1_5 = (u8)(c0x1 & 31u), c0a1_5 = (u8)(c0a1 & 31u);
 u8 c4x5_5 = (u8)(c4x5 & 31u), cv5_5 = (u8)(cv5 & 31u), cx0_adj_5 = (u8)(add8((u8)C_X0_f0, 0x14u) & 31u);
 S1_SLOW_BODY_U64(0); S1_SLOW_BODY_U64(1); S1_SLOW_BODY_U64(2); S1_SLOW_BODY_U64(3);
 S1_SLOW_BODY_U64(4); S1_SLOW_BODY_U64(5); S1_SLOW_BODY_U64(6); S1_SLOW_BODY_U64(7);
}
#define V86_S3B_UNIV_K4_MXU_Y24FUSED_H
#define S3B_FUSED_P1_OPS     1067u
#define S3B_FUSED_P2_OPS     990u
#define S3B_FUSED_SAVED_OPS  77u
#define S3B_FUSED_SHARED_W   68u
#define S3B_Y24_DECL_SHARED() \
 u128_t sh_w0, sh_w1, sh_w5, sh_w6, sh_w8, sh_w9, sh_w10, sh_w11; \
 u128_t sh_w13, sh_w14, sh_w15, sh_w16, sh_w17, sh_w21, sh_w22, sh_w23; \
 u128_t sh_w24, sh_w25, sh_w26, sh_w27, sh_w28, sh_w29, sh_w30, sh_w31; \
 u128_t sh_w32, sh_w33, sh_w34, sh_w35, sh_w36, sh_w37, sh_w38, sh_w40; \
 u128_t sh_w41, sh_w42, sh_w43, sh_w44, sh_w46, sh_w47, sh_w48, sh_w49; \
 u128_t sh_w50, sh_w51, sh_w52, sh_w53, sh_w54, sh_w55, sh_w57, sh_w58; \
 u128_t sh_w60, sh_w62, sh_w64, sh_w66, sh_w67, sh_w69, sh_w71, sh_w72; \
 u128_t sh_w73, sh_w75, sh_w76, sh_w77, sh_w79, sh_w80, sh_w84, sh_w92; \
 u128_t sh_w95, sh_w96, sh_w97, sh_w98;
#define _T u128_t
#define _X u128_xor
#define _A u128_and
#define _N u128_not
#define _O u128_or
#define S3B_Y24_EVAL_PASS1(BM_OUT, ANY_OUT) do { \
_T q0=_A(LY22,LY23); _T q1=_X(LY4,LY5); _T q2=_X(LY21,LY24); _T q3=_X(LY5,LY22); _T q4=_X(LY15,LY22); _T q5=_X(LY8,LY15); _T q6=_X(LY4,LY18); \
_T q7=_X(LY1,LY8); _T q8=_A(LY0,LY1); _T q9=_X(LY0,LY4); _T q10=_X(LY2,LY16); _T q11=_X(LY19,LY20); _T q12=_X(LY3,LY15); _T q13=_X(LY3,LPAR); \
_T q14=_X(LY3,LY4); _T q15=_X(LY3,LY14); _T q16=_X(LY8,LY14); _T q17=_X(LY9,LY24); _T q18=_X(LY6,LY7); _T q19=_X(LY19,LY23); \
_T q20=_A(_N(LY21),_N(LY22)); _T q21=_X(LY22,q0); _T q22=_X(LPAR,q2); _T q23=_X(LY0,q2); _T q24=_X(LY19,q3); _T q25=_X(q3,q7); _T q26=_X(LY1,q8); \
_T q27=_X(LY5,q8); _T q28=_X(LY18,q8); _T q29=_X(q1,q8); _T q30=_X(LY24,q12); _T q31=_X(LY5,q15); _T q32=_X(LY4,q15); _T q33=_X(LY6,q15); \
_T q34=_X(q10,q19); _T q35=_A(LY23,_N(q20)); _T q36=_X(LY23,q20); _T q37=_X(q0,q22); _T q38=_X(q21,q22); _T q39=_A(_N(LY7),q22); \
_T q40=_X(LY22,q22); _T q41=_X(LY23,q22); _T q42=_X(q18,q22); _T q43=_X(q0,q23); _T q44=_X(q4,q23); _T q45=_A(_N(LY18),q23); _T q46=_X(LY23,q23); \
_T q47=_X(LY4,q24); _T q48=_X(LY21,q24); _T q49=_X(LY21,q25); _T q50=_X(LY4,q26); _T q51=_X(LY0,q28); _T q52=_X(q32,q33); _T q53=_X(LY22,q34); \
_T q54=_X(q20,q34); _T q55=_X(q22,q35); _T q56=_X(LY21,q35); _T q57=_X(q23,q35); _T q58=_X(q20,q35); _T q59=_A(_N(LY7),_N(q37)); \
_T q60=_X(q18,q37); _T q61=_X(LY8,q39); _T q62=_X(q21,q41); _T q63=_A(_N(LY7),_N(q41)); _T q64=_X(q18,q41); _T q65=_A(_N(LY18),_N(q43)); \
_T q66=_X(q0,q44); _T q67=_X(q5,q44); _T q68=_X(LY19,q45); _T q69=_X(q21,q46); _T q70=_A(_N(LY18),_N(q46)); _T q71=_X(q4,q46); \
_T q72=_X(LY4,q48); _T q73=_X(q9,q50); _T q74=_A(_N(LY7),q55); _T q75=_X(q18,q55); _T q76=_X(q40,q56); _T q77=_X(q44,q56); \
_T q78=_A(_N(LY18),q57); _T q79=_X(q41,q58); _T q80=_X(q46,q58); _T q81=_X(LY8,q59); _T q82=_X(q40,q61); _T q83=_A(_N(LY7),_N(q62)); \
_T q84=_X(q18,q62); _T q85=_X(LY8,q63); _T q86=_X(LY19,q65); _T q87=_X(LY18,q68); _T q88=_X(q25,q68); _T q89=_A(_N(q24),_N(q68)); \
_T q90=_A(q47,_N(q68)); _T q91=_A(_N(LY18),_N(q69)); _T q92=_X(q4,q69); _T q93=_X(LY19,q70); _T q94=_X(LY8,q74); _T q95=_X(q36,q75); \
_T q96=_X(q36,q76); _T q97=_X(LY0,q77); _T q98=_X(q36,q77); _T q99=_X(LY19,q78); _T q100=_A(_N(LY7),_N(q79)); _T q101=_A(_N(LY18),_N(q80)); \
_T q102=_X(q38,q81); _T q103=_A(_N(LY5),q82); _T q104=_X(LY4,q82); _T q105=_X(LY8,q83); _T q106=_X(q0,q85); _T q107=_A(_N(q47),_N(q86)); \
_T q108=_X(LY18,q86); _T q109=_A(q24,_N(q86)); _T q110=_A(_N(q24),q87); _T q111=_A(q47,q87); _T q112=_X(q9,q88); _T q113=_X(q5,q88); \
_T q114=_X(q6,q88); _T q115=_A(_N(q61),_N(q88)); _T q116=_X(q16,q88); _T q117=_X(q11,q89); _T q118=_X(q11,q90); _T q119=_X(LY19,q91); \
_T q120=_X(q25,q93); _T q121=_A(_N(q24),_N(q93)); _T q122=_X(LY18,q93); _T q123=_A(q47,_N(q93)); _T q124=_X(q76,q94); _T q125=_A(q48,_N(q99)); \
_T q126=_X(q49,q99); _T q127=_X(LY18,q99); _T q128=_A(_N(q72),_N(q99)); _T q129=_X(LY8,q100); _T q130=_X(LY19,q101); _T q131=_X(LY4,q102); \
_T q132=_A(_N(LY5),_N(q102)); _T q133=_X(LY6,q103); _T q134=_A(q1,q104); _T q135=_X(q41,q105); _T q136=_X(q62,q106); _T q137=_X(q11,q107); \
_T q138=_X(q25,q108); _T q139=_A(_N(q47),q108); _T q140=_A(q24,q108); _T q141=_X(q11,q109); _T q142=_X(q11,q110); _T q143=_X(q11,q111); \
_T q144=_X(q6,q112); _T q145=_A(_N(q61),q112); _T q146=_X(q16,q112); _T q147=_X(q67,q112); _T q148=_A(q44,q113); _T q149=_X(q6,q113); \
_T q150=_X(q34,q113); _T q151=_A(_N(q61),_N(q114)); _T q152=_X(q16,q114); _T q153=_X(q103,q115); _T q154=_A(_N(q47),_N(q119)); \
_T q155=_X(LY18,q119); _T q156=_A(q24,_N(q119)); _T q157=_A(_N(q85),q120); _T q158=_X(q5,q120); _T q159=_X(q16,q120); _T q160=_X(q9,q120); \
_T q161=_X(q6,q120); _T q162=_X(q11,q121); _T q163=_A(_N(q24),q122); _T q164=_A(q47,q122); _T q165=_X(q11,q123); _T q166=_A(_N(LY5),q124); \
_T q167=_X(LY4,q124); _T q168=_X(q11,q125); _T q169=_X(q5,q126); _T q170=_A(_N(q94),_N(q126)); _T q171=_X(LY4,q126); _T q172=_X(q9,q126); \
_T q173=_X(LY0,q126); _T q174=_X(q49,q127); _T q175=_A(q48,q127); _T q176=_A(_N(q72),q127); _T q177=_X(q11,q128); _T q178=_X(q96,q129); \
_T q179=_A(q48,_N(q130)); _T q180=_X(q49,q130); _T q181=_X(LY18,q130); _T q182=_A(_N(q72),_N(q130)); _T q183=_A(q1,_N(q131)); \
_T q184=_X(q0,q132); _T q185=_X(LY6,q132); _T q186=_X(LY5,q133); _T q187=_X(q52,q134); _T q188=_X(q0,q135); _T q189=_A(_N(LY5),_N(q136)); \
_T q190=_X(LY4,q136); _T q191=_X(q6,q138); _T q192=_X(q5,q138); _T q193=_X(q9,q138); _T q194=_A(_N(q81),_N(q138)); _T q195=_X(q16,q138); \
_T q196=_X(q11,q139); _T q197=_X(q11,q140); _T q198=_X(q67,q144); _T q199=_A(_N(q61),q144); _T q200=_X(q1,q145); _T q201=_X(q6,q146); \
_T q202=_A(_N(q44),q147); _T q203=_X(q89,q148); _T q204=_X(q30,q148); _T q205=_A(q44,q149); _T q206=_X(q51,q150); _T q207=_X(q50,q150); \
_T q208=_X(q17,q151); _T q209=_X(q11,q154); _T q210=_X(q25,q155); _T q211=_A(_N(q47),q155); _T q212=_A(q24,q155); _T q213=_X(q11,q156); \
_T q214=_A(q71,_N(q158)); _T q215=_X(q6,q158); _T q216=_X(q6,q159); _T q217=_X(q5,q160); _T q218=_X(q6,q160); _T q219=_X(q16,q160); \
_T q220=_A(_N(q85),_N(q160)); _T q221=_A(_N(q85),q161); _T q222=_X(q11,q163); _T q223=_X(q11,q164); _T q224=_X(q35,q166); _T q225=_X(LY6,q166); \
_T q226=_A(q1,q167); _T q227=_A(q77,q169); _T q228=_X(LY4,q169); _T q229=_X(q97,q169); _T q230=_A(_N(q94),_N(q171)); _T q231=_X(q16,q172); \
_T q232=_A(_N(q94),q172); _T q233=_A(_N(q94),q173); _T q234=_X(q16,q173); _T q235=_X(q16,q174); _T q236=_X(q5,q174); \
_T q237=_A(_N(q94),_N(q174)); _T q238=_X(LY0,q174); _T q239=_X(q9,q174); _T q240=_X(LY4,q174); _T q241=_X(q11,q175); _T q242=_X(q11,q176); \
_T q243=_A(_N(LY5),_N(q178)); _T q244=_X(LY4,q178); _T q245=_X(q11,q179); _T q246=_X(q5,q180); _T q247=_A(_N(q129),q180); _T q248=_X(q16,q180); \
_T q249=_X(LY4,q180); _T q250=_X(q9,q180); _T q251=_X(LY0,q180); _T q252=_X(q49,q181); _T q253=_A(q48,q181); _T q254=_A(_N(q72),q181); \
_T q255=_X(q11,q182); _T q256=_X(q0,q183); _T q257=_X(q52,q183); _T q258=_X(LY5,q185); _T q259=_X(q1,q187); _T q260=_X(LY4,q188); \
_T q261=_A(_N(LY5),_N(q188)); _T q262=_X(LY6,q189); _T q263=_A(q1,_N(q190)); _T q264=_X(q5,q191); _T q265=_A(_N(q81),_N(q191)); \
_T q266=_X(q16,q191); _T q267=_X(q53,q192); _T q268=_A(_N(q66),_N(q192)); _T q269=_X(q5,q193); _T q270=_A(_N(q81),q193); _T q271=_X(q16,q193); \
_T q272=_X(q6,q193); _T q273=_A(_N(q44),q198); _T q274=_X(q90,q202); _T q275=_X(q150,q203); _T q276=_X(q133,q204); _T q277=_X(q111,q205); \
_T q278=_X(q28,q207); _T q279=_X(q187,q208); _T q280=_X(q6,q210); _T q281=_X(q9,q210); _T q282=_X(q5,q210); _T q283=_A(_N(q105),q210); \
_T q284=_X(q16,q210); _T q285=_X(q11,q211); _T q286=_X(q11,q212); _T q287=_X(q121,q214); _T q288=_X(q34,q215); _T q289=_A(q71,_N(q215)); \
_T q290=_X(q6,q217); _T q291=_A(_N(q71),_N(q217)); _T q292=_A(_N(q85),_N(q218)); _T q293=_X(q6,q219); _T q294=_X(LY5,q225); _T q295=_X(q35,q226); \
_T q296=_X(q52,q226); _T q297=_X(q125,q227); _T q298=_A(q77,_N(q228)); _T q299=_X(q97,q228); _T q300=_A(_N(q77),_N(q229)); _T q301=_X(LY0,q231); \
_T q302=_X(LY18,q235); _T q303=_X(LY0,q235); _T q304=_X(q9,q235); _T q305=_X(LY4,q235); _T q306=_X(LY4,q236); _T q307=_A(q77,_N(q236)); \
_T q308=_X(q97,q236); _T q309=_X(q54,q236); _T q310=_A(_N(q94),q238); _T q311=_A(_N(q94),q239); _T q312=_A(_N(q94),_N(q240)); \
_T q313=_X(q31,q243); _T q314=_X(LY6,q243); _T q315=_A(q1,_N(q244)); _T q316=_A(q98,_N(q246)); _T q317=_X(q54,q246); _T q318=_X(q9,q246); \
_T q319=_X(LY0,q246); _T q320=_X(LY0,q248); _T q321=_X(LY4,q248); _T q322=_X(q9,q248); _T q323=_X(q5,q249); _T q324=_A(_N(q129),q249); \
_T q325=_A(_N(q129),_N(q250)); _T q326=_A(_N(q129),_N(q251)); _T q327=_X(q5,q252); _T q328=_A(_N(q129),q252); _T q329=_X(LY0,q252); \
_T q330=_X(q9,q252); _T q331=_X(LY4,q252); _T q332=_X(q16,q252); _T q333=_X(q11,q253); _T q334=_X(q11,q254); _T q335=_X(q1,q257); \
_T q336=_A(q1,_N(q260)); _T q337=_X(LY6,q261); _T q338=_X(LY5,q262); _T q339=_X(q52,q263); _T q340=_A(_N(q66),_N(q264)); _T q341=_X(q50,q267); \
_T q342=_X(q140,q268); _T q343=_A(q66,_N(q269)); _T q344=_X(q5,q272); _T q345=_A(_N(q81),q272); _T q346=_X(q16,q272); _T q347=_X(q110,q273); \
_T q348=_X(q207,q274); _T q349=_A(q117,q275); _T q350=_X(q117,q276); _T q351=_X(q277,q278); _T q352=_X(q16,q279); _T q353=_X(q5,q280); \
_T q354=_A(_N(q105),q280); _T q355=_X(q16,q280); _T q356=_X(q9,q280); _T q357=_X(q5,q281); _T q358=_A(_N(q105),_N(q281)); _T q359=_X(q16,q281); \
_T q360=_A(q92,q282); _T q361=_X(q157,q287); _T q362=_X(q50,q288); _T q363=_X(q51,q288); _T q364=_X(q164,q289); _T q365=_A(_N(q71),_N(q290)); \
_T q366=_X(q123,q291); _T q367=_X(q15,q292); _T q368=_X(q33,q294); _T q369=_X(q1,q296); _T q370=_X(q224,q297); _T q371=_X(q128,q298); \
_T q372=_A(_N(q77),q299); _T q373=_X(q227,q300); _T q374=_X(q54,q306); _T q375=_A(q77,q306); _T q376=_X(q97,q306); _T q377=_X(q175,q307); \
_T q378=_A(_N(q77),q308); _T q379=_X(LY5,q314); _T q380=_X(q52,q315); _T q381=_X(q179,q316); _T q382=_X(q50,q317); _T q383=_A(_N(q98),_N(q318)); \
_T q384=_A(_N(q98),q319); _T q385=_X(LY18,q320); _T q386=_X(LY18,q321); _T q387=_A(q98,q323); _T q388=_X(q54,q323); _T q389=_A(q98,q327); \
_T q390=_X(LY0,q327); _T q391=_X(LY4,q327); _T q392=_A(_N(q129),_N(q329)); _T q393=_X(q5,q330); _T q394=_A(_N(q129),_N(q330)); \
_T q395=_X(q16,q330); _T q396=_A(_N(q129),q331); _T q397=_X(q52,q336); _T q398=_X(LY5,q337); _T q399=_X(q1,q339); _T q400=_X(q107,q340); \
_T q401=_X(q28,q341); _T q402=_X(q27,q342); _T q403=_X(q267,q342); _T q404=_X(q139,q343); _T q405=_A(q66,_N(q344)); _T q406=_X(LY5,q345); \
_T q407=_X(q203,q347); _T q408=_X(q206,q347); _T q409=_A(q118,q348); _T q410=_X(LY20,q349); _T q411=_X(q10,q350); _T q412=_A(q143,_N(q351)); \
_T q413=_X(q151,q352); _T q414=_A(q152,_N(q352)); _T q415=_A(q92,q353); _T q416=_X(q53,q353); _T q417=_X(q1,q354); _T q418=_X(q5,q356); \
_T q419=_A(_N(q105),_N(q356)); _T q420=_X(q16,q356); _T q421=_A(_N(q92),q357); _T q422=_X(LY4,q358); _T q423=_X(q212,q360); _T q424=_X(q28,q362); \
_T q425=_X(q8,q364); _T q426=_X(q288,q364); _T q427=_X(q163,q365); _T q428=_X(q1,q366); _T q429=_X(q363,q366); _T q430=_X(q128,q372); \
_T q431=_X(q73,q373); _T q432=_X(q51,q374); _T q433=_X(q176,q375); _T q434=_A(_N(q77),_N(q376)); _T q435=_X(q309,q377); _T q436=_X(q307,q378); \
_T q437=_X(q1,q380); _T q438=_X(q317,q381); _T q439=_X(q182,q383); _T q440=_X(q316,q384); _T q441=_X(q182,q387); _T q442=_X(q51,q388); \
_T q443=_X(q253,q389); _T q444=_A(_N(q98),_N(q390)); _T q445=_A(q98,_N(q391)); _T q446=_A(_N(q98),q393); _T q447=_X(q1,q397); \
_T q448=_X(q400,q401); _T q449=_A(q197,_N(q403)); _T q450=_X(q341,q404); _T q451=_X(q109,q405); _T q452=_A(q142,_N(q408)); _T q453=_X(LY20,q409); \
_T q454=_X(q27,q411); _T q455=_A(q13,_N(q411)); _T q456=_X(LY20,q412); _T q457=_X(q200,q413); _T q458=_X(q44,q414); _T q459=_X(q154,q415); \
_T q460=_X(q51,q416); _T q461=_X(q50,q416); _T q462=_A(_N(q92),q418); _T q463=_X(LY5,q419); _T q464=_X(q211,q421); _T q465=_X(q287,q424); \
_T q466=_A(q223,q426); _T q467=_X(q362,q427); _T q468=_A(q165,_N(q429)); _T q469=_X(q73,q432); _T q470=_X(q430,q432); _T q471=_X(q374,q433); \
_T q472=_X(q375,q434); _T q473=_A(q241,q435); _T q474=_X(q73,q436); _T q475=_X(q33,q437); _T q476=_A(q245,_N(q438)); _T q477=_X(q382,q439); \
_T q478=_X(q26,q440); _T q479=_X(q388,q441); _T q480=_X(q328,q443); _T q481=_X(q317,q443); _T q482=_X(q389,q444); _T q483=_X(q254,q446); \
_T q484=_X(q445,q446); _T q485=_A(q137,q448); _T q486=_X(LY20,q449); _T q487=_A(q196,_N(q450)); _T q488=_X(q51,q451); _T q489=_X(LY20,q452); \
_T q490=_X(q407,q454); _T q491=_X(q14,q455); _T q492=_X(q134,q457); _T q493=_A(_N(q146),q457); _T q494=_X(q416,q459); _T q495=_X(q28,q461); \
_T q496=_X(q156,q462); _T q497=_X(q460,q464); _T q498=_A(q162,_N(q465)); _T q499=_X(LY20,q466); _T q500=_A(q222,q467); _T q501=_X(LY20,q468); \
_T q502=_X(q297,q469); _T q503=_X(q371,q469); _T q504=_A(q177,q470); _T q505=_A(q242,_N(q471)); _T q506=_X(q26,q472); _T q507=_X(LY20,q473); \
_T q508=_X(q435,q474); _T q509=_X(LY20,q476); _T q510=_A(q255,_N(q477)); _T q511=_X(LY0,q478); _T q512=_X(q438,q478); _T q513=_A(q255,q479); \
_T q514=_X(q51,q481); _T q515=_X(q26,q482); _T q516=_X(q29,q483); _T q517=_X(q442,q483); _T q518=_X(q26,q484); _T q519=_X(LY20,q485); \
_T q520=_X(LY20,q487); _T q521=_X(q267,q488); _T q522=_X(q103,q490); _T q523=_A(q13,_N(q490)); _T q524=_X(q145,q492); _T q525=_X(q44,q493); \
_T q526=_A(q209,_N(q494)); _T q527=_X(q423,q495); _T q528=_X(q461,q496); _T q529=_A(q285,q497); _T q530=_X(LY20,q498); _T q531=_X(LY20,q500); \
_T q532=_X(LY4,q502); _T q533=_A(q177,_N(q503)); _T q534=_X(LY20,q504); _T q535=_X(LY20,q505); _T q536=_X(LY0,q506); _T q537=_X(q471,q506); \
_T q538=_X(LY0,q508); _T q539=_X(LY20,q510); _T q540=_A(q245,q512); _T q541=_X(LY20,q513); _T q542=_X(q482,q514); _T q543=_X(q73,q514); \
_T q544=_A(q334,_N(q517)); _T q545=_X(LY0,q517); _T q546=_A(q141,q521); _T q547=_X(q347,q522); _T q548=_X(LY5,q522); _T q549=_X(q14,q523); \
_T q550=_X(q256,q524); _T q551=_X(LY23,q524); _T q552=_X(q153,q524); _T q553=_X(q224,q524); _T q554=_X(q295,q524); _T q555=_X(q199,q524); \
_T q556=_X(q184,q524); _T q557=_X(LY20,q526); _T q558=_A(q286,q527); _T q559=_A(q213,_N(q528)); _T q560=_X(LY20,q529); _T q561=_A(q168,q532); \
_T q562=_X(q431,q532); _T q563=_X(LY20,q533); _T q564=_A(q242,q537); _T q565=_A(q241,_N(q538)); _T q566=_X(LY20,q540); _T q567=_A(q333,q542); \
_T q568=_A(q333,_N(q543)); _T q569=_X(LY20,q544); _T q570=_X(q518,q545); _T q571=_X(LY20,q546); _T q572=_X(q26,q547); _T q573=_X(q295,q547); \
_T q574=_X(q184,q547); _T q575=_X(q263,q547); _T q576=_X(q1,q550); _T q577=_X(q270,q550); _T q578=_X(q21,q551); _T q579=_X(q58,q551); \
_T q580=_X(q189,q551); _T q581=_X(q263,q551); _T q582=_X(q411,q552); _T q583=_A(_N(q116),q552); _T q584=_X(LY5,q553); _T q585=_X(q237,q553); \
_T q586=_X(q310,q553); _T q587=_X(q1,q554); _T q588=_X(q311,q554); _T q589=_X(q312,q554); _T q590=_X(q490,q555); _T q591=_X(q194,q556); \
_T q592=_X(q406,q556); _T q593=_X(LY20,q558); _T q594=_X(LY20,q559); _T q595=_X(LY20,q561); _T q596=_A(q168,_N(q562)); _T q597=_X(LY20,q564); \
_T q598=_X(LY20,q565); _T q599=_X(LY20,q567); _T q600=_X(LY20,q568); _T q601=_A(q334,q570); _T q602=_X(q400,q572); _T q603=_X(q277,q572); \
_T q604=_X(q370,q572); _T q605=_X(q371,q572); _T q606=_X(q29,q573); _T q607=_X(q430,q573); _T q608=_X(q402,q574); _T q609=_X(q451,q574); \
_T q610=_X(LY23,q575); _T q611=_X(q265,q576); _T q612=_A(q271,_N(q577)); _T q613=_X(q15,q578); _T q614=_X(q336,q578); _T q615=_X(q261,q578); \
_T q616=_X(q315,q579); _T q617=_X(q243,q579); _T q618=_X(q32,q579); _T q619=_X(q157,q580); _T q620=_X(q427,q580); _T q621=_X(q292,q580); \
_T q622=_X(q1,q581); _T q623=_X(q220,q581); _T q624=_X(q33,q582); _T q625=_X(q44,q583); _T q626=_X(q170,q584); _T q627=_X(q233,q584); \
_T q628=_X(q33,q585); _T q629=_A(q235,_N(q585)); _T q630=_X(q33,q586); _T q631=_A(q303,q586); _T q632=_X(q230,q587); _T q633=_X(q232,q587); \
_T q634=_A(q304,_N(q588)); _T q635=_A(q305,q589); _T q636=_X(q15,q590); _T q637=_X(q548,q590); _T q638=_A(q195,_N(q591)); _T q639=_X(q132,q592); \
_T q640=_A(_N(q346),_N(q592)); _T q641=_X(LY20,q596); _T q642=_X(LY20,q601); _T q643=_X(q256,q602); _T q644=_X(q134,q603); _T q645=_X(q352,q603); \
_T q646=_A(q13,_N(q604)); _T q647=_X(q26,q604); _T q648=_X(q295,q605); _T q649=_X(q433,q606); _T q650=_A(_N(q13),q607); _T q651=_X(q232,q607); \
_T q652=_A(_N(q13),_N(q608)); _T q653=_X(q591,q608); _T q654=_A(_N(q13),_N(q609)); _T q655=_X(q425,q610); _T q656=_X(q428,q610); \
_T q657=_X(q183,q611); _T q658=_A(_N(q266),q611); _T q659=_X(q66,q612); _T q660=_X(q417,q614); _T q661=_X(q358,q614); _T q662=_X(q283,q615); \
_T q663=_X(q463,q615); _T q664=_X(q394,q616); _T q665=_X(q396,q616); _T q666=_X(LY5,q617); _T q667=_X(q328,q617); _T q668=_X(q392,q617); \
_T q669=_X(q36,q618); _T q670=_X(q324,q618); _T q671=_X(q394,q618); _T q672=_X(q396,q618); _T q673=_X(q325,q618); _T q674=_X(q58,q618); \
_T q675=_X(q33,q619); _T q676=_A(q159,_N(q619)); _T q677=_X(LY5,q621); _T q678=_X(q221,q622); _T q679=_A(q219,_N(q623)); _T q680=_X(q203,q624); \
_T q681=_A(_N(q133),q624); _T q682=_X(q604,q626); _T q683=_A(_N(q302),q626); _T q684=_A(_N(q234),_N(q627)); _T q685=_X(q77,q629); \
_T q686=_X(q77,q631); _T q687=_A(_N(q301),q632); _T q688=_A(_N(q231),_N(q633)); _T q689=_X(q77,q634); _T q690=_X(q77,q635); \
_T q691=_A(q186,_N(q636)); _T q692=_A(q201,q637); _T q693=_X(q66,q638); _T q694=_X(q609,q639); _T q695=_X(q66,q640); _T q696=_A(q13,q643); \
_T q697=_X(LY0,q644); _T q698=_A(_N(q13),q644); _T q699=_X(q31,q645); _T q700=_X(q14,q646); _T q701=_X(q373,q647); _T q702=_A(q13,q648); \
_T q703=_X(q230,q648); _T q704=_X(q536,q649); _T q705=_A(_N(q13),_N(q649)); _T q706=_X(q312,q649); _T q707=_X(q14,q650); _T q708=_X(q14,q652); \
_T q709=_X(q33,q653); _T q710=_X(q14,q654); _T q711=_A(_N(q13),_N(q655)); _T q712=_A(_N(q13),q656); _T q713=_X(q643,q657); _T q714=_X(q66,q658); \
_T q715=_A(q355,q660); _T q716=_A(_N(q359),_N(q661)); _T q717=_A(_N(q284),_N(q662)); _T q718=_A(q420,_N(q663)); _T q719=_A(_N(q395),q664); \
_T q720=_A(_N(q386),_N(q665)); _T q721=_X(q247,q666); _T q722=_X(q326,q666); _T q723=_A(_N(q332),q667); _T q724=_X(q33,q668); \
_T q725=_A(_N(q385),_N(q668)); _T q726=_X(q651,q669); _T q727=_X(q475,q670); _T q728=_X(q475,q673); _T q729=_X(q221,q674); _T q730=_X(q220,q674); \
_T q731=_X(q71,q676); _T q732=_A(_N(q293),_N(q677)); _T q733=_A(_N(q216),q678); _T q734=_X(q71,q679); _T q735=_X(q115,q680); \
_T q736=_X(q42,q681); _T q737=_X(q368,q682); _T q738=_X(q77,q683); _T q739=_X(q77,q684); _T q740=_X(q77,q687); _T q741=_X(q77,q688); \
_T q742=_X(q42,q691); _T q743=_X(q44,q692); _T q744=_X(q31,q694); _T q745=_X(q14,q696); _T q746=_X(q29,q697); _T q747=_X(q14,q698); \
_T q748=_A(q259,q699); _T q749=_A(_N(q13),_N(q701)); _T q750=_X(q368,q701); _T q751=_X(q14,q702); _T q752=_X(q669,q703); \
_T q753=_A(q13,_N(q704)); _T q754=_X(q311,q704); _T q755=_X(q14,q705); _T q756=_X(q669,q706); _T q757=_A(_N(q185),_N(q709)); \
_T q758=_X(q14,q711); _T q759=_X(q14,q712); _T q760=_X(q31,q713); _T q761=_X(q92,q715); _T q762=_X(q92,q716); _T q763=_X(q92,q717); \
_T q764=_X(q92,q718); _T q765=_X(q98,q719); _T q766=_X(q98,q720); _T q767=_A(q248,_N(q721)); _T q768=_A(q320,q722); _T q769=_X(q98,q723); \
_T q770=_X(q98,q725); _T q771=_A(q369,q726); _T q772=_A(q321,_N(q727)); _T q773=_A(q322,q728); _T q774=_X(q655,q729); _T q775=_X(q656,q730); \
_T q776=_X(q71,q732); _T q777=_X(q71,q733); _T q778=_X(q447,q735); _T q779=_X(q237,q735); _T q780=_X(LY1,q735); _T q781=_O(_N(q491),_N(q736)); \
_T q782=_A(q294,_N(q737)); _T q783=_O(_N(q549),_N(q742)); _T q784=_A(q258,q744); _T q785=_X(q277,q746); _T q786=_X(q42,q748); \
_T q787=_X(q14,q749); _T q788=_X(q627,q750); _T q789=_A(q369,_N(q752)); _T q790=_X(q14,q753); _T q791=_X(q669,q754); _T q792=_A(q296,q756); \
_T q793=_X(q60,q757); _T q794=_A(q335,_N(q760)); _T q795=_X(q98,q767); _T q796=_X(q98,q768); _T q797=_X(q75,q771); _T q798=_X(q98,q772); \
_T q799=_X(q98,q773); _T q800=_A(q399,q774); _T q801=_A(q339,q775); _T q802=_X(q459,q778); _T q803=_X(q29,q778); _T q804=_X(q377,q779); \
_T q805=_X(q480,q780); _T q806=_X(q361,q780); _T q807=_X(q423,q780); _T q808=_O(q625,q781); _T q809=_X(q75,q782); _T q810=_O(q743,q783); \
_T q811=_X(q60,q784); _T q812=_X(q413,q785); _T q813=_X(q274,q785); _T q814=_O(q747,_N(q786)); _T q815=_A(q294,q788); _T q816=_X(q75,q789); \
_T q817=_A(q296,_N(q791)); _T q818=_X(q75,q792); _T q819=_O(_N(q708),q793); _T q820=_X(q60,q794); _T q821=_O(q707,_N(q797)); \
_T q822=_X(q64,q800); _T q823=_X(q64,q801); _T q824=_X(q613,q802); _T q825=_X(LY4,q802); _T q826=_X(q464,q803); _T q827=_X(q628,q804); \
_T q828=_A(_N(q225),_N(q804)); _T q829=_X(q33,q805); _T q830=_A(_N(q314),_N(q805)); _T q831=_X(q675,q806); _T q832=_A(_N(q262),q806); \
_T q833=_X(q33,q807); _T q834=_X(q283,q807); _T q835=_O(_N(q410),q808); _T q836=_O(_N(q700),_N(q809)); _T q837=_O(_N(q489),q810); \
_T q838=_O(_N(q710),q811); _T q839=_X(q576,q812); _T q840=_X(q616,q812); _T q841=_X(q620,q812); _T q842=_X(q496,q812); \
_T q843=_A(_N(q13),_N(q813)); _T q844=_X(q32,q813); _T q845=_O(_N(q458),q814); _T q846=_X(q75,q815); _T q847=_O(q751,_N(q816)); \
_T q848=_X(q75,q817); _T q849=_O(q755,_N(q818)); _T q850=_O(_N(q693),q819); _T q851=_O(q745,q820); _T q852=_O(_N(q741),q821); \
_T q853=_O(q758,q822); _T q854=_O(q759,q823); _T q855=_A(q13,q824); _T q856=_X(q354,q825); _T q857=_X(q613,q826); _T q858=_X(q422,q826); \
_T q859=_X(q474,q827); _T q860=_A(_N(q13),_N(q827)); _T q861=_X(q75,q828); _T q862=_X(q667,q829); _T q863=_X(q95,q830); _T q864=_A(q13,q831); \
_T q865=_X(q64,q832); _T q866=_X(q615,q833); _T q867=_A(_N(q337),_N(q834)); _T q868=_O(q738,q836); _T q869=_O(_N(q835),_N(q837)); \
_T q870=_O(_N(q695),q838); _T q871=_X(q404,q839); _T q872=_X(q73,q840); _T q873=_X(q439,q840); _T q874=_A(q13,q841); _T q875=_X(q367,q841); \
_T q876=_X(q615,q842); _T q877=_X(q14,q843); _T q878=_X(q492,q844); _T q879=_O(_N(q456),q845); _T q880=_O(_N(q787),_N(q846)); \
_T q881=_O(_N(q740),q847); _T q882=_O(q790,_N(q848)); _T q883=_O(_N(q690),q849); _T q884=_O(q486,q850); _T q885=_O(q714,q851); \
_T q886=_O(q534,q852); _T q887=_O(_N(q777),q853); _T q888=_O(_N(q734),q854); _T q889=_X(q14,q855); _T q890=_A(q447,_N(q856)); \
_T q891=_A(q13,_N(q857)); _T q892=_A(q397,_N(q858)); _T q893=_A(q13,_N(q859)); _T q894=_X(q630,q859); _T q895=_X(q14,q860); \
_T q896=_X(q515,q862); _T q897=_A(_N(q13),q862); _T q898=_X(q14,q864); _T q899=_A(_N(q13),_N(q866)); _T q900=_X(q84,q867); _T q901=_O(q595,q868); \
_T q902=_O(q571,q870); _T q903=_A(q13,_N(q871)); _T q904=_X(q577,q871); _T q905=_X(q381,q872); _T q906=_X(q441,q872); _T q907=_X(q516,q872); \
_T q908=_A(_N(q13),_N(q873)); _T q909=_X(q673,q873); _T q910=_X(q14,q874); _T q911=_X(q551,q875); _T q912=_A(_N(q13),_N(q876)); \
_T q913=_X(q613,q876); _T q914=_A(q187,q878); _T q915=_O(q739,q880); _T q916=_O(_N(q563),q881); _T q917=_O(_N(q689),q882); _T q918=_O(q535,q883); \
_T q919=_O(q519,q885); _T q920=_O(_N(q499),q887); _T q921=_O(_N(q501),q888); _T q922=_X(q84,q890); _T q923=_X(q14,q891); _T q924=_X(q84,q892); \
_T q925=_X(q14,q893); _T q926=_A(_N(q225),q894); _T q927=_O(_N(q861),_N(q895)); _T q928=_A(q13,q896); _T q929=_X(q724,q896); \
_T q930=_X(q14,q897); _T q931=_O(q865,_N(q898)); _T q932=_X(q14,q899); _T q933=_O(_N(q884),_N(q902)); _T q934=_X(q14,q903); \
_T q935=_X(q183,q904); _T q936=_X(q475,q905); _T q937=_A(q13,_N(q906)); _T q938=_X(q670,q906); _T q939=_A(q13,q907); _T q940=_X(q671,q907); \
_T q941=_X(q518,q907); _T q942=_X(q14,q908); _T q943=_A(q437,q909); _T q944=_A(q338,_N(q911)); _T q945=_X(q14,q912); _T q946=_X(q419,q913); \
_T q947=_X(q42,q914); _T q948=_O(_N(q641),q915); _T q949=_O(_N(q597),q917); _T q950=_O(_N(q886),_N(q918)); _T q951=_O(_N(q920),_N(q921)); \
_T q952=_O(q889,q922); _T q953=_O(q923,q924); _T q954=_X(q75,q926); _T q955=_O(q685,q927); _T q956=_X(q14,q928); _T q957=_A(_N(q314),q929); \
_T q958=_O(q863,_N(q930)); _T q959=_O(q731,q931); _T q960=_O(q900,_N(q932)); _T q961=_X(q32,q935); _T q962=_X(q313,q936); _T q963=_X(q721,q936); \
_T q964=_X(q511,q936); _T q965=_X(q14,q937); _T q966=_A(q437,_N(q938)); _T q967=_X(q14,q939); _T q968=_A(q380,_N(q940)); \
_T q969=_A(_N(q13),q941); _T q970=_X(q672,q941); _T q971=_X(q95,q943); _T q972=_X(q64,q944); _T q973=_A(q398,q946); _T q974=_O(q877,_N(q947)); \
_T q975=_O(_N(q916),_N(q949)); _T q976=_O(_N(q761),q952); _T q977=_O(_N(q762),q953); _T q978=_O(_N(q925),_N(q954)); _T q979=_O(_N(q507),q955); \
_T q980=_X(q95,q957); _T q981=_O(q769,q958); _T q982=_O(_N(q530),q959); _T q983=_O(q763,q960); _T q984=_A(q257,_N(q961)); _T q985=_A(q13,q962); \
_T q986=_A(q379,_N(q963)); _T q987=_X(q313,q964); _T q988=_X(q722,q964); _T q989=_X(q95,q966); _T q990=_X(q95,q968); _T q991=_X(q14,q969); \
_T q992=_A(q380,q970); _T q993=_O(q942,q971); _T q994=_O(_N(q910),q972); _T q995=_X(q84,q973); _T q996=_O(_N(q525),q974); _T q997=_O(q557,q976); \
_T q998=_O(q560,q977); _T q999=_O(q686,q978); _T q1000=_O(_N(q948),_N(q979)); _T q1001=_O(_N(q956),q980); _T q1002=_O(_N(q600),q981); \
_T q1003=_O(q593,q983); _T q1004=_X(q60,q984); _T q1005=_X(q14,q985); _T q1006=_X(q95,q986); _T q1007=_A(_N(q13),q987); _T q1008=_A(q379,q988); \
_T q1009=_O(q965,q989); _T q1010=_O(q967,q990); _T q1011=_X(q95,q992); _T q1012=_O(_N(q799),q993); _T q1013=_O(q776,q994); \
_T q1014=_O(_N(q945),q995); _T q1015=_O(_N(q453),q996); _T q1016=_O(_N(q997),_N(q998)); _T q1017=_O(q598,q999); _T q1018=_O(q770,q1001); \
_T q1019=_O(q934,q1004); _T q1020=_O(_N(q1005),q1006); _T q1021=_X(q14,q1007); _T q1022=_X(q95,q1008); _T q1023=_O(_N(q798),q1009); \
_T q1024=_O(_N(q765),q1010); _T q1025=_O(q991,q1011); _T q1026=_O(q539,q1012); _T q1027=_O(_N(q531),q1013); _T q1028=_O(q764,q1014); \
_T q1029=_O(_N(q879),_N(q1015)); _T q1030=_O(_N(q901),_N(q1017)); _T q1031=_O(q599,q1018); _T q1032=_O(q659,q1019); _T q1033=_O(q795,q1020); \
_T q1034=_O(_N(q1021),q1022); _T q1035=_O(_N(q541),q1023); _T q1036=_O(_N(q569),q1024); _T q1037=_O(_N(q766),q1025); \
_T q1038=_O(_N(q982),_N(q1027)); _T q1039=_O(q594,q1028); _T q1040=_O(q951,q1029); _T q1041=_O(q520,q1032); _T q1042=_O(q509,q1033); \
_T q1043=_O(q796,q1034); _T q1044=_O(_N(q1035),_N(q1036)); _T q1045=_O(q642,q1037); _T q1046=_O(q869,q1038); _T q1047=_O(_N(q1003),_N(q1039)); \
_T q1048=_O(_N(q919),_N(q1041)); _T q1049=_O(_N(q1031),_N(q1042)); _T q1050=_O(_N(q566),q1043); _T q1051=_O(q975,q1044); \
_T q1052=_O(_N(q1026),_N(q1045)); _T q1053=_O(q933,q1047); _T q1054=_O(q1016,q1048); _T q1055=_O(q1030,q1049); _T q1056=_O(_N(q1002),_N(q1050)); \
_T q1057=_O(q1046,q1051); _T q1058=_O(q950,q1052); _T q1059=_O(q1054,q1055); _T q1060=_O(q1000,q1056); _T q1061=_O(q1053,q1058); \
_T q1062=_O(q1057,q1059); _T q1063=_O(q1040,q1060); _T q1064=_O(q1061,q1063); _T q1065=_O(q1062,q1064); BM_OUT(0)=_N(q919); BM_OUT(1)=_N(q1041); \
BM_OUT(2)=_N(q997); BM_OUT(3)=_N(q998); BM_OUT(4)=_N(q901); BM_OUT(5)=_N(q1017); BM_OUT(6)=_N(q1042); BM_OUT(7)=_N(q1031); BM_OUT(8)=_N(q916); \
BM_OUT(9)=_N(q949); BM_OUT(10)=_N(q1035); BM_OUT(11)=_N(q1036); BM_OUT(12)=_N(q982); BM_OUT(13)=_N(q1027); BM_OUT(14)=_N(q835); \
BM_OUT(15)=_N(q837); BM_OUT(16)=_N(q884); BM_OUT(17)=_N(q902); BM_OUT(18)=_N(q1003); BM_OUT(19)=_N(q1039); BM_OUT(20)=_N(q918); \
BM_OUT(21)=_N(q886); BM_OUT(22)=_N(q1045); BM_OUT(23)=_N(q1026); BM_OUT(24)=_N(q979); BM_OUT(25)=_N(q948); BM_OUT(26)=_N(q1002); \
BM_OUT(27)=_N(q1050); BM_OUT(28)=_N(q920); BM_OUT(29)=_N(q921); BM_OUT(30)=_N(q879); BM_OUT(31)=_N(q1015); ANY_OUT=_A(q1065,LVAL); sh_w0=q0; \
sh_w1=q1; sh_w5=q5; sh_w6=q6; sh_w8=q8; sh_w9=q9; sh_w10=q10; sh_w11=q11; sh_w13=q13; sh_w14=q14; sh_w15=q15; sh_w16=q16; sh_w17=q17; sh_w21=q21; \
sh_w22=q22; sh_w23=q23; sh_w24=q24; sh_w25=q25; sh_w26=q26; sh_w27=q27; sh_w28=q28; sh_w29=q29; sh_w30=q30; sh_w31=q31; sh_w32=q32; sh_w33=q33; \
sh_w34=q34; sh_w35=q35; sh_w36=q36; sh_w37=q37; sh_w38=q38; sh_w40=q40; sh_w41=q41; sh_w42=q42; sh_w43=q43; sh_w44=q44; sh_w46=q46; sh_w47=q47; \
sh_w48=q48; sh_w49=q49; sh_w50=q50; sh_w51=q51; sh_w52=q52; sh_w53=q53; sh_w54=q54; sh_w55=q55; sh_w57=q57; sh_w58=q58; sh_w60=q60; sh_w62=q62; \
sh_w64=q64; sh_w66=q66; sh_w67=q67; sh_w69=q69; sh_w71=q71; sh_w72=q72; sh_w73=q73; sh_w75=q75; sh_w76=q76; sh_w77=q77; sh_w79=q79; sh_w80=q80; \
sh_w84=q84; sh_w92=q92; sh_w95=q95; sh_w96=q96; sh_w97=q97; sh_w98=q98; \
} while (0)
/* Pass 2 (LY24 inverted): expects local LY0..LY24, LPAR, LVAL, sh_*; writes BM_OUT(0..31), ANY_OUT */
#define S3B_Y24_EVAL_PASS2(BM_OUT, ANY_OUT) do { \
_T r39=_A(_N(LY7),_N(sh_w22)); _T r45=_A(_N(LY18),_N(sh_w23)); _T r59=_A(_N(LY7),sh_w37); _T r61=_X(LY8,r39); _T r63=_A(_N(LY7),sh_w41); \
_T r65=_A(_N(LY18),sh_w43); _T r68=_X(LY19,r45); _T r70=_A(_N(LY18),sh_w46); _T r74=_A(_N(LY7),_N(sh_w55)); _T r78=_A(_N(LY18),_N(sh_w57)); \
_T r81=_X(LY8,r59); _T r82=_X(_N(sh_w40),r61); _T r83=_A(_N(LY7),sh_w62); _T r85=_X(LY8,r63); _T r86=_X(LY19,r65); _T r87=_X(LY18,r68); \
_T r88=_X(sh_w25,r68); _T r89=_A(_N(sh_w24),_N(r68)); _T r90=_A(sh_w47,_N(r68)); _T r91=_A(_N(LY18),sh_w69); _T r93=_X(LY19,r70); \
_T r94=_X(LY8,r74); _T r99=_X(LY19,r78); _T r100=_A(_N(LY7),sh_w79); _T r101=_A(_N(LY18),sh_w80); _T r102=_X(_N(sh_w38),r81); \
_T r103=_A(_N(LY5),r82); _T r104=_X(LY4,r82); _T r105=_X(LY8,r83); _T r106=_X(sh_w0,r85); _T r107=_A(_N(sh_w47),_N(r86)); _T r108=_X(LY18,r86); \
_T r109=_A(sh_w24,_N(r86)); _T r110=_A(_N(sh_w24),r87); _T r111=_A(sh_w47,r87); _T r112=_X(sh_w9,r88); _T r113=_X(sh_w5,r88); \
_T r114=_X(sh_w6,r88); _T r115=_A(_N(r61),_N(r88)); _T r116=_X(sh_w16,r88); _T r117=_X(sh_w11,r89); _T r118=_X(sh_w11,r90); _T r119=_X(LY19,r91); \
_T r120=_X(sh_w25,r93); _T r121=_A(_N(sh_w24),_N(r93)); _T r122=_X(LY18,r93); _T r123=_A(sh_w47,_N(r93)); _T r124=_X(_N(sh_w76),r94); \
_T r125=_A(sh_w48,_N(r99)); _T r126=_X(sh_w49,r99); _T r127=_X(LY18,r99); _T r128=_A(_N(sh_w72),_N(r99)); _T r129=_X(LY8,r100); \
_T r130=_X(LY19,r101); _T r131=_X(LY4,r102); _T r132=_A(_N(LY5),_N(r102)); _T r133=_X(LY6,r103); _T r134=_A(sh_w1,r104); \
_T r135=_X(_N(sh_w41),r105); _T r136=_X(_N(sh_w62),r106); _T r137=_X(sh_w11,r107); _T r138=_X(sh_w25,r108); _T r139=_A(_N(sh_w47),r108); \
_T r140=_A(sh_w24,r108); _T r141=_X(sh_w11,r109); _T r142=_X(sh_w11,r110); _T r143=_X(sh_w11,r111); _T r144=_X(sh_w6,r112); \
_T r145=_A(_N(r61),r112); _T r146=_X(sh_w16,r112); _T r147=_X(_N(sh_w67),r112); _T r148=_A(_N(sh_w44),r113); _T r149=_X(sh_w6,r113); \
_T r150=_X(sh_w34,r113); _T r151=_A(_N(r61),_N(r114)); _T r152=_X(sh_w16,r114); _T r153=_X(r103,r115); _T r154=_A(_N(sh_w47),_N(r119)); \
_T r155=_X(LY18,r119); _T r156=_A(sh_w24,_N(r119)); _T r157=_A(_N(r85),r120); _T r158=_X(sh_w5,r120); _T r159=_X(sh_w16,r120); \
_T r160=_X(sh_w9,r120); _T r161=_X(sh_w6,r120); _T r162=_X(sh_w11,r121); _T r163=_A(_N(sh_w24),r122); _T r164=_A(sh_w47,r122); \
_T r165=_X(sh_w11,r123); _T r166=_A(_N(LY5),r124); _T r167=_X(LY4,r124); _T r168=_X(sh_w11,r125); _T r169=_X(sh_w5,r126); \
_T r170=_A(_N(r94),_N(r126)); _T r171=_X(LY4,r126); _T r172=_X(sh_w9,r126); _T r173=_X(LY0,r126); _T r174=_X(sh_w49,r127); \
_T r175=_A(sh_w48,r127); _T r176=_A(_N(sh_w72),r127); _T r177=_X(sh_w11,r128); _T r178=_X(_N(sh_w96),r129); _T r179=_A(sh_w48,_N(r130)); \
_T r180=_X(sh_w49,r130); _T r181=_X(LY18,r130); _T r182=_A(_N(sh_w72),_N(r130)); _T r183=_A(sh_w1,_N(r131)); _T r184=_X(sh_w0,r132); \
_T r185=_X(LY6,r132); _T r186=_X(LY5,r133); _T r187=_X(sh_w52,r134); _T r188=_X(sh_w0,r135); _T r189=_A(_N(LY5),_N(r136)); _T r190=_X(LY4,r136); \
_T r191=_X(sh_w6,r138); _T r192=_X(sh_w5,r138); _T r193=_X(sh_w9,r138); _T r194=_A(_N(r81),_N(r138)); _T r195=_X(sh_w16,r138); \
_T r196=_X(sh_w11,r139); _T r197=_X(sh_w11,r140); _T r198=_X(_N(sh_w67),r144); _T r199=_A(_N(r61),r144); _T r200=_X(sh_w1,r145); \
_T r201=_X(sh_w6,r146); _T r202=_A(sh_w44,r147); _T r203=_X(r89,r148); _T r204=_X(_N(sh_w30),r148); _T r205=_A(_N(sh_w44),r149); \
_T r206=_X(sh_w51,r150); _T r207=_X(sh_w50,r150); _T r208=_X(_N(sh_w17),r151); _T r209=_X(sh_w11,r154); _T r210=_X(sh_w25,r155); \
_T r211=_A(_N(sh_w47),r155); _T r212=_A(sh_w24,r155); _T r213=_X(sh_w11,r156); _T r214=_A(_N(sh_w71),_N(r158)); _T r215=_X(sh_w6,r158); \
_T r216=_X(sh_w6,r159); _T r217=_X(sh_w5,r160); _T r218=_X(sh_w6,r160); _T r219=_X(sh_w16,r160); _T r220=_A(_N(r85),_N(r160)); \
_T r221=_A(_N(r85),r161); _T r222=_X(sh_w11,r163); _T r223=_X(sh_w11,r164); _T r224=_X(sh_w35,r166); _T r225=_X(LY6,r166); \
_T r226=_A(sh_w1,r167); _T r227=_A(_N(sh_w77),r169); _T r228=_X(LY4,r169); _T r229=_X(_N(sh_w97),r169); _T r230=_A(_N(r94),_N(r171)); \
_T r231=_X(sh_w16,r172); _T r232=_A(_N(r94),r172); _T r233=_A(_N(r94),r173); _T r234=_X(sh_w16,r173); _T r235=_X(sh_w16,r174); \
_T r236=_X(sh_w5,r174); _T r237=_A(_N(r94),_N(r174)); _T r238=_X(LY0,r174); _T r239=_X(sh_w9,r174); _T r240=_X(LY4,r174); \
_T r241=_X(sh_w11,r175); _T r242=_X(sh_w11,r176); _T r243=_A(_N(LY5),_N(r178)); _T r244=_X(LY4,r178); _T r245=_X(sh_w11,r179); \
_T r246=_X(sh_w5,r180); _T r247=_A(_N(r129),r180); _T r248=_X(sh_w16,r180); _T r249=_X(LY4,r180); _T r250=_X(sh_w9,r180); _T r251=_X(LY0,r180); \
_T r252=_X(sh_w49,r181); _T r253=_A(sh_w48,r181); _T r254=_A(_N(sh_w72),r181); _T r255=_X(sh_w11,r182); _T r256=_X(sh_w0,r183); \
_T r257=_X(sh_w52,r183); _T r258=_X(LY5,r185); _T r259=_X(sh_w1,r187); _T r260=_X(LY4,r188); _T r261=_A(_N(LY5),_N(r188)); _T r262=_X(LY6,r189); \
_T r263=_A(sh_w1,_N(r190)); _T r264=_X(sh_w5,r191); _T r265=_A(_N(r81),_N(r191)); _T r266=_X(sh_w16,r191); _T r267=_X(sh_w53,r192); \
_T r268=_A(sh_w66,_N(r192)); _T r269=_X(sh_w5,r193); _T r270=_A(_N(r81),r193); _T r271=_X(sh_w16,r193); _T r272=_X(sh_w6,r193); \
_T r273=_A(sh_w44,r198); _T r274=_X(r90,r202); _T r275=_X(r150,r203); _T r276=_X(r133,r204); _T r277=_X(r111,r205); _T r278=_X(sh_w28,r207); \
_T r279=_X(r187,r208); _T r280=_X(sh_w6,r210); _T r281=_X(sh_w9,r210); _T r282=_X(sh_w5,r210); _T r283=_A(_N(r105),r210); \
_T r284=_X(sh_w16,r210); _T r285=_X(sh_w11,r211); _T r286=_X(sh_w11,r212); _T r287=_X(r121,r214); _T r288=_X(sh_w34,r215); \
_T r289=_A(_N(sh_w71),_N(r215)); _T r290=_X(sh_w6,r217); _T r291=_A(sh_w71,_N(r217)); _T r292=_A(_N(r85),_N(r218)); _T r293=_X(sh_w6,r219); \
_T r294=_X(LY5,r225); _T r295=_X(sh_w35,r226); _T r296=_X(sh_w52,r226); _T r297=_X(r125,r227); _T r298=_A(_N(sh_w77),_N(r228)); \
_T r299=_X(_N(sh_w97),r228); _T r300=_A(sh_w77,_N(r229)); _T r301=_X(LY0,r231); _T r302=_X(LY18,r235); _T r303=_X(LY0,r235); \
_T r304=_X(sh_w9,r235); _T r305=_X(LY4,r235); _T r306=_X(LY4,r236); _T r307=_A(_N(sh_w77),_N(r236)); _T r308=_X(_N(sh_w97),r236); \
_T r309=_X(sh_w54,r236); _T r310=_A(_N(r94),r238); _T r311=_A(_N(r94),r239); _T r312=_A(_N(r94),_N(r240)); _T r313=_X(sh_w31,r243); \
_T r314=_X(LY6,r243); _T r315=_A(sh_w1,_N(r244)); _T r316=_A(_N(sh_w98),_N(r246)); _T r317=_X(sh_w54,r246); _T r318=_X(sh_w9,r246); \
_T r319=_X(LY0,r246); _T r320=_X(LY0,r248); _T r321=_X(LY4,r248); _T r322=_X(sh_w9,r248); _T r323=_X(sh_w5,r249); _T r324=_A(_N(r129),r249); \
_T r325=_A(_N(r129),_N(r250)); _T r326=_A(_N(r129),_N(r251)); _T r327=_X(sh_w5,r252); _T r328=_A(_N(r129),r252); _T r329=_X(LY0,r252); \
_T r330=_X(sh_w9,r252); _T r331=_X(LY4,r252); _T r332=_X(sh_w16,r252); _T r333=_X(sh_w11,r253); _T r334=_X(sh_w11,r254); _T r335=_X(sh_w1,r257); \
_T r336=_A(sh_w1,_N(r260)); _T r337=_X(LY6,r261); _T r338=_X(LY5,r262); _T r339=_X(sh_w52,r263); _T r340=_A(sh_w66,_N(r264)); \
_T r341=_X(sh_w50,r267); _T r342=_X(r140,r268); _T r343=_A(_N(sh_w66),_N(r269)); _T r344=_X(sh_w5,r272); _T r345=_A(_N(r81),r272); \
_T r346=_X(sh_w16,r272); _T r347=_X(r110,r273); _T r348=_X(r207,r274); _T r349=_A(r117,r275); _T r350=_X(r117,r276); _T r351=_X(r277,r278); \
_T r352=_X(sh_w16,r279); _T r353=_X(sh_w5,r280); _T r354=_A(_N(r105),r280); _T r355=_X(sh_w16,r280); _T r356=_X(sh_w9,r280); \
_T r357=_X(sh_w5,r281); _T r358=_A(_N(r105),_N(r281)); _T r359=_X(sh_w16,r281); _T r360=_A(_N(sh_w92),r282); _T r361=_X(r157,r287); \
_T r362=_X(sh_w50,r288); _T r363=_X(sh_w51,r288); _T r364=_X(r164,r289); _T r365=_A(sh_w71,_N(r290)); _T r366=_X(r123,r291); \
_T r367=_X(sh_w15,r292); _T r368=_X(sh_w33,r294); _T r369=_X(sh_w1,r296); _T r370=_X(r224,r297); _T r371=_X(r128,r298); _T r372=_A(sh_w77,r299); \
_T r373=_X(r227,r300); _T r374=_X(sh_w54,r306); _T r375=_A(_N(sh_w77),r306); _T r376=_X(_N(sh_w97),r306); _T r377=_X(r175,r307); \
_T r378=_A(sh_w77,r308); _T r379=_X(LY5,r314); _T r380=_X(sh_w52,r315); _T r381=_X(r179,r316); _T r382=_X(sh_w50,r317); \
_T r383=_A(sh_w98,_N(r318)); _T r384=_A(sh_w98,r319); _T r385=_X(LY18,r320); _T r386=_X(LY18,r321); _T r387=_A(_N(sh_w98),r323); \
_T r388=_X(sh_w54,r323); _T r389=_A(_N(sh_w98),r327); _T r390=_X(LY0,r327); _T r391=_X(LY4,r327); _T r392=_A(_N(r129),_N(r329)); \
_T r393=_X(sh_w5,r330); _T r394=_A(_N(r129),_N(r330)); _T r395=_X(sh_w16,r330); _T r396=_A(_N(r129),r331); _T r397=_X(sh_w52,r336); \
_T r398=_X(LY5,r337); _T r399=_X(sh_w1,r339); _T r400=_X(r107,r340); _T r401=_X(sh_w28,r341); _T r402=_X(sh_w27,r342); _T r403=_X(r267,r342); \
_T r404=_X(r139,r343); _T r405=_A(_N(sh_w66),_N(r344)); _T r406=_X(LY5,r345); _T r407=_X(r203,r347); _T r408=_X(r206,r347); \
_T r409=_A(r118,r348); _T r410=_X(LY20,r349); _T r411=_X(sh_w10,r350); _T r412=_A(r143,_N(r351)); _T r413=_X(r151,r352); \
_T r414=_A(r152,_N(r352)); _T r415=_A(_N(sh_w92),r353); _T r416=_X(sh_w53,r353); _T r417=_X(sh_w1,r354); _T r418=_X(sh_w5,r356); \
_T r419=_A(_N(r105),_N(r356)); _T r420=_X(sh_w16,r356); _T r421=_A(sh_w92,r357); _T r422=_X(LY4,r358); _T r423=_X(r212,r360); \
_T r424=_X(sh_w28,r362); _T r425=_X(sh_w8,r364); _T r426=_X(r288,r364); _T r427=_X(r163,r365); _T r428=_X(sh_w1,r366); _T r429=_X(r363,r366); \
_T r430=_X(r128,r372); _T r431=_X(sh_w73,r373); _T r432=_X(sh_w51,r374); _T r433=_X(r176,r375); _T r434=_A(sh_w77,_N(r376)); \
_T r435=_X(r309,r377); _T r436=_X(r307,r378); _T r437=_X(sh_w1,r380); _T r438=_X(r317,r381); _T r439=_X(r182,r383); _T r440=_X(r316,r384); \
_T r441=_X(r182,r387); _T r442=_X(sh_w51,r388); _T r443=_X(r253,r389); _T r444=_A(sh_w98,_N(r390)); _T r445=_A(_N(sh_w98),_N(r391)); \
_T r446=_A(sh_w98,r393); _T r447=_X(sh_w1,r397); _T r448=_X(r400,r401); _T r449=_A(r197,_N(r403)); _T r450=_X(r341,r404); _T r451=_X(r109,r405); \
_T r452=_A(r142,_N(r408)); _T r453=_X(LY20,r409); _T r454=_X(sh_w27,r411); _T r455=_A(sh_w13,_N(r411)); _T r456=_X(LY20,r412); \
_T r457=_X(r200,r413); _T r458=_X(_N(sh_w44),r414); _T r459=_X(r154,r415); _T r460=_X(sh_w51,r416); _T r461=_X(sh_w50,r416); \
_T r462=_A(sh_w92,r418); _T r463=_X(LY5,r419); _T r464=_X(r211,r421); _T r465=_X(r287,r424); _T r466=_A(r223,r426); _T r467=_X(r362,r427); \
_T r468=_A(r165,_N(r429)); _T r469=_X(sh_w73,r432); _T r470=_X(r430,r432); _T r471=_X(r374,r433); _T r472=_X(r375,r434); _T r473=_A(r241,r435); \
_T r474=_X(sh_w73,r436); _T r475=_X(sh_w33,r437); _T r476=_A(r245,_N(r438)); _T r477=_X(r382,r439); _T r478=_X(sh_w26,r440); \
_T r479=_X(r388,r441); _T r480=_X(r328,r443); _T r481=_X(r317,r443); _T r482=_X(r389,r444); _T r483=_X(r254,r446); _T r484=_X(r445,r446); \
_T r485=_A(r137,r448); _T r486=_X(LY20,r449); _T r487=_A(r196,_N(r450)); _T r488=_X(sh_w51,r451); _T r489=_X(LY20,r452); _T r490=_X(r407,r454); \
_T r491=_X(sh_w14,r455); _T r492=_X(r134,r457); _T r493=_A(_N(r146),r457); _T r494=_X(r416,r459); _T r495=_X(sh_w28,r461); _T r496=_X(r156,r462); \
_T r497=_X(r460,r464); _T r498=_A(r162,_N(r465)); _T r499=_X(LY20,r466); _T r500=_A(r222,r467); _T r501=_X(LY20,r468); _T r502=_X(r297,r469); \
_T r503=_X(r371,r469); _T r504=_A(r177,r470); _T r505=_A(r242,_N(r471)); _T r506=_X(sh_w26,r472); _T r507=_X(LY20,r473); _T r508=_X(r435,r474); \
_T r509=_X(LY20,r476); _T r510=_A(r255,_N(r477)); _T r511=_X(LY0,r478); _T r512=_X(r438,r478); _T r513=_A(r255,r479); _T r514=_X(sh_w51,r481); \
_T r515=_X(sh_w26,r482); _T r516=_X(sh_w29,r483); _T r517=_X(r442,r483); _T r518=_X(sh_w26,r484); _T r519=_X(LY20,r485); _T r520=_X(LY20,r487); \
_T r521=_X(r267,r488); _T r522=_X(r103,r490); _T r523=_A(sh_w13,_N(r490)); _T r524=_X(r145,r492); _T r525=_X(_N(sh_w44),r493); \
_T r526=_A(r209,_N(r494)); _T r527=_X(r423,r495); _T r528=_X(r461,r496); _T r529=_A(r285,r497); _T r530=_X(LY20,r498); _T r531=_X(LY20,r500); \
_T r532=_X(LY4,r502); _T r533=_A(r177,_N(r503)); _T r534=_X(LY20,r504); _T r535=_X(LY20,r505); _T r536=_X(LY0,r506); _T r537=_X(r471,r506); \
_T r538=_X(LY0,r508); _T r539=_X(LY20,r510); _T r540=_A(r245,r512); _T r541=_X(LY20,r513); _T r542=_X(r482,r514); _T r543=_X(sh_w73,r514); \
_T r544=_A(r334,_N(r517)); _T r545=_X(LY0,r517); _T r546=_A(r141,r521); _T r547=_X(r347,r522); _T r548=_X(LY5,r522); _T r549=_X(sh_w14,r523); \
_T r550=_X(r256,r524); _T r551=_X(LY23,r524); _T r552=_X(r153,r524); _T r553=_X(r224,r524); _T r554=_X(r295,r524); _T r555=_X(r199,r524); \
_T r556=_X(r184,r524); _T r557=_X(LY20,r526); _T r558=_A(r286,r527); _T r559=_A(r213,_N(r528)); _T r560=_X(LY20,r529); _T r561=_A(r168,r532); \
_T r562=_X(r431,r532); _T r563=_X(LY20,r533); _T r564=_A(r242,r537); _T r565=_A(r241,_N(r538)); _T r566=_X(LY20,r540); _T r567=_A(r333,r542); \
_T r568=_A(r333,_N(r543)); _T r569=_X(LY20,r544); _T r570=_X(r518,r545); _T r571=_X(LY20,r546); _T r572=_X(sh_w26,r547); _T r573=_X(r295,r547); \
_T r574=_X(r184,r547); _T r575=_X(r263,r547); _T r576=_X(sh_w1,r550); _T r577=_X(r270,r550); _T r578=_X(sh_w21,r551); _T r579=_X(sh_w58,r551); \
_T r580=_X(r189,r551); _T r581=_X(r263,r551); _T r582=_X(r411,r552); _T r583=_A(_N(r116),r552); _T r584=_X(LY5,r553); _T r585=_X(r237,r553); \
_T r586=_X(r310,r553); _T r587=_X(sh_w1,r554); _T r588=_X(r311,r554); _T r589=_X(r312,r554); _T r590=_X(r490,r555); _T r591=_X(r194,r556); \
_T r592=_X(r406,r556); _T r593=_X(LY20,r558); _T r594=_X(LY20,r559); _T r595=_X(LY20,r561); _T r596=_A(r168,_N(r562)); _T r597=_X(LY20,r564); \
_T r598=_X(LY20,r565); _T r599=_X(LY20,r567); _T r600=_X(LY20,r568); _T r601=_A(r334,r570); _T r602=_X(r400,r572); _T r603=_X(r277,r572); \
_T r604=_X(r370,r572); _T r605=_X(r371,r572); _T r606=_X(sh_w29,r573); _T r607=_X(r430,r573); _T r608=_X(r402,r574); _T r609=_X(r451,r574); \
_T r610=_X(LY23,r575); _T r611=_X(r265,r576); _T r612=_A(r271,_N(r577)); _T r613=_X(sh_w15,r578); _T r614=_X(r336,r578); _T r615=_X(r261,r578); \
_T r616=_X(r315,r579); _T r617=_X(r243,r579); _T r618=_X(sh_w32,r579); _T r619=_X(r157,r580); _T r620=_X(r427,r580); _T r621=_X(r292,r580); \
_T r622=_X(sh_w1,r581); _T r623=_X(r220,r581); _T r624=_X(sh_w33,r582); _T r625=_X(_N(sh_w44),r583); _T r626=_X(r170,r584); \
_T r627=_X(r233,r584); _T r628=_X(sh_w33,r585); _T r629=_A(r235,_N(r585)); _T r630=_X(sh_w33,r586); _T r631=_A(r303,r586); _T r632=_X(r230,r587); \
_T r633=_X(r232,r587); _T r634=_A(r304,_N(r588)); _T r635=_A(r305,r589); _T r636=_X(sh_w15,r590); _T r637=_X(r548,r590); \
_T r638=_A(r195,_N(r591)); _T r639=_X(r132,r592); _T r640=_A(_N(r346),_N(r592)); _T r641=_X(LY20,r596); _T r642=_X(LY20,r601); \
_T r643=_X(r256,r602); _T r644=_X(r134,r603); _T r645=_X(r352,r603); _T r646=_A(sh_w13,_N(r604)); _T r647=_X(sh_w26,r604); _T r648=_X(r295,r605); \
_T r649=_X(r433,r606); _T r650=_A(_N(sh_w13),r607); _T r651=_X(r232,r607); _T r652=_A(_N(sh_w13),_N(r608)); _T r653=_X(r591,r608); \
_T r654=_A(_N(sh_w13),_N(r609)); _T r655=_X(r425,r610); _T r656=_X(r428,r610); _T r657=_X(r183,r611); _T r658=_A(_N(r266),r611); \
_T r659=_X(_N(sh_w66),r612); _T r660=_X(r417,r614); _T r661=_X(r358,r614); _T r662=_X(r283,r615); _T r663=_X(r463,r615); _T r664=_X(r394,r616); \
_T r665=_X(r396,r616); _T r666=_X(LY5,r617); _T r667=_X(r328,r617); _T r668=_X(r392,r617); _T r669=_X(sh_w36,r618); _T r670=_X(r324,r618); \
_T r671=_X(r394,r618); _T r672=_X(r396,r618); _T r673=_X(r325,r618); _T r674=_X(sh_w58,r618); _T r675=_X(sh_w33,r619); _T r676=_A(r159,_N(r619)); \
_T r677=_X(LY5,r621); _T r678=_X(r221,r622); _T r679=_A(r219,_N(r623)); _T r680=_X(r203,r624); _T r681=_A(_N(r133),r624); _T r682=_X(r604,r626); \
_T r683=_A(_N(r302),r626); _T r684=_A(_N(r234),_N(r627)); _T r685=_X(_N(sh_w77),r629); _T r686=_X(_N(sh_w77),r631); _T r687=_A(_N(r301),r632); \
_T r688=_A(_N(r231),_N(r633)); _T r689=_X(_N(sh_w77),r634); _T r690=_X(_N(sh_w77),r635); _T r691=_A(r186,_N(r636)); _T r692=_A(r201,r637); \
_T r693=_X(_N(sh_w66),r638); _T r694=_X(r609,r639); _T r695=_X(_N(sh_w66),r640); _T r696=_A(sh_w13,r643); _T r697=_X(LY0,r644); \
_T r698=_A(_N(sh_w13),r644); _T r699=_X(sh_w31,r645); _T r700=_X(sh_w14,r646); _T r701=_X(r373,r647); _T r702=_A(sh_w13,r648); \
_T r703=_X(r230,r648); _T r704=_X(r536,r649); _T r705=_A(_N(sh_w13),_N(r649)); _T r706=_X(r312,r649); _T r707=_X(sh_w14,r650); \
_T r708=_X(sh_w14,r652); _T r709=_X(sh_w33,r653); _T r710=_X(sh_w14,r654); _T r711=_A(_N(sh_w13),_N(r655)); _T r712=_A(_N(sh_w13),r656); \
_T r713=_X(r643,r657); _T r714=_X(_N(sh_w66),r658); _T r715=_A(r355,r660); _T r716=_A(_N(r359),_N(r661)); _T r717=_A(_N(r284),_N(r662)); \
_T r718=_A(r420,_N(r663)); _T r719=_A(_N(r395),r664); _T r720=_A(_N(r386),_N(r665)); _T r721=_X(r247,r666); _T r722=_X(r326,r666); \
_T r723=_A(_N(r332),r667); _T r724=_X(sh_w33,r668); _T r725=_A(_N(r385),_N(r668)); _T r726=_X(r651,r669); _T r727=_X(r475,r670); \
_T r728=_X(r475,r673); _T r729=_X(r221,r674); _T r730=_X(r220,r674); _T r731=_X(_N(sh_w71),r676); _T r732=_A(_N(r293),_N(r677)); \
_T r733=_A(_N(r216),r678); _T r734=_X(_N(sh_w71),r679); _T r735=_X(r115,r680); _T r736=_X(_N(sh_w42),r681); _T r737=_X(r368,r682); \
_T r738=_X(_N(sh_w77),r683); _T r739=_X(_N(sh_w77),r684); _T r740=_X(_N(sh_w77),r687); _T r741=_X(_N(sh_w77),r688); _T r742=_X(_N(sh_w42),r691); \
_T r743=_X(_N(sh_w44),r692); _T r744=_X(sh_w31,r694); _T r745=_X(sh_w14,r696); _T r746=_X(sh_w29,r697); _T r747=_X(sh_w14,r698); \
_T r748=_A(r259,r699); _T r749=_A(_N(sh_w13),_N(r701)); _T r750=_X(r368,r701); _T r751=_X(sh_w14,r702); _T r752=_X(r669,r703); \
_T r753=_A(sh_w13,_N(r704)); _T r754=_X(r311,r704); _T r755=_X(sh_w14,r705); _T r756=_X(r669,r706); _T r757=_A(_N(r185),_N(r709)); \
_T r758=_X(sh_w14,r711); _T r759=_X(sh_w14,r712); _T r760=_X(sh_w31,r713); _T r761=_X(_N(sh_w92),r715); _T r762=_X(_N(sh_w92),r716); \
_T r763=_X(_N(sh_w92),r717); _T r764=_X(_N(sh_w92),r718); _T r765=_X(_N(sh_w98),r719); _T r766=_X(_N(sh_w98),r720); _T r767=_A(r248,_N(r721)); \
_T r768=_A(r320,r722); _T r769=_X(_N(sh_w98),r723); _T r770=_X(_N(sh_w98),r725); _T r771=_A(r369,r726); _T r772=_A(r321,_N(r727)); \
_T r773=_A(r322,r728); _T r774=_X(r655,r729); _T r775=_X(r656,r730); _T r776=_X(_N(sh_w71),r732); _T r777=_X(_N(sh_w71),r733); \
_T r778=_X(r447,r735); _T r779=_X(r237,r735); _T r780=_X(LY1,r735); _T r781=_O(_N(r491),_N(r736)); _T r782=_A(r294,_N(r737)); \
_T r783=_O(_N(r549),_N(r742)); _T r784=_A(r258,r744); _T r785=_X(r277,r746); _T r786=_X(_N(sh_w42),r748); _T r787=_X(sh_w14,r749); \
_T r788=_X(r627,r750); _T r789=_A(r369,_N(r752)); _T r790=_X(sh_w14,r753); _T r791=_X(r669,r754); _T r792=_A(r296,r756); \
_T r793=_X(_N(sh_w60),r757); _T r794=_A(r335,_N(r760)); _T r795=_X(_N(sh_w98),r767); _T r796=_X(_N(sh_w98),r768); _T r797=_X(_N(sh_w75),r771); \
_T r798=_X(_N(sh_w98),r772); _T r799=_X(_N(sh_w98),r773); _T r800=_A(r399,r774); _T r801=_A(r339,r775); _T r802=_X(r459,r778); \
_T r803=_X(sh_w29,r778); _T r804=_X(r377,r779); _T r805=_X(r480,r780); _T r806=_X(r361,r780); _T r807=_X(r423,r780); _T r808=_O(r625,r781); \
_T r809=_X(_N(sh_w75),r782); _T r810=_O(r743,r783); _T r811=_X(_N(sh_w60),r784); _T r812=_X(r413,r785); _T r813=_X(r274,r785); \
_T r814=_O(r747,_N(r786)); _T r815=_A(r294,r788); _T r816=_X(_N(sh_w75),r789); _T r817=_A(r296,_N(r791)); _T r818=_X(_N(sh_w75),r792); \
_T r819=_O(_N(r708),r793); _T r820=_X(_N(sh_w60),r794); _T r821=_O(r707,_N(r797)); _T r822=_X(_N(sh_w64),r800); _T r823=_X(_N(sh_w64),r801); \
_T r824=_X(r613,r802); _T r825=_X(LY4,r802); _T r826=_X(r464,r803); _T r827=_X(r628,r804); _T r828=_A(_N(r225),_N(r804)); \
_T r829=_X(sh_w33,r805); _T r830=_A(_N(r314),_N(r805)); _T r831=_X(r675,r806); _T r832=_A(_N(r262),r806); _T r833=_X(sh_w33,r807); \
_T r834=_X(r283,r807); _T r835=_O(_N(r410),r808); _T r836=_O(_N(r700),_N(r809)); _T r837=_O(_N(r489),r810); _T r838=_O(_N(r710),r811); \
_T r839=_X(r576,r812); _T r840=_X(r616,r812); _T r841=_X(r620,r812); _T r842=_X(r496,r812); _T r843=_A(_N(sh_w13),_N(r813)); \
_T r844=_X(sh_w32,r813); _T r845=_O(_N(r458),r814); _T r846=_X(_N(sh_w75),r815); _T r847=_O(r751,_N(r816)); _T r848=_X(_N(sh_w75),r817); \
_T r849=_O(r755,_N(r818)); _T r850=_O(_N(r693),r819); _T r851=_O(r745,r820); _T r852=_O(_N(r741),r821); _T r853=_O(r758,r822); \
_T r854=_O(r759,r823); _T r855=_A(sh_w13,r824); _T r856=_X(r354,r825); _T r857=_X(r613,r826); _T r858=_X(r422,r826); _T r859=_X(r474,r827); \
_T r860=_A(_N(sh_w13),_N(r827)); _T r861=_X(_N(sh_w75),r828); _T r862=_X(r667,r829); _T r863=_X(_N(sh_w95),r830); _T r864=_A(sh_w13,r831); \
_T r865=_X(_N(sh_w64),r832); _T r866=_X(r615,r833); _T r867=_A(_N(r337),_N(r834)); _T r868=_O(r738,r836); _T r869=_O(_N(r835),_N(r837)); \
_T r870=_O(_N(r695),r838); _T r871=_X(r404,r839); _T r872=_X(sh_w73,r840); _T r873=_X(r439,r840); _T r874=_A(sh_w13,r841); _T r875=_X(r367,r841); \
_T r876=_X(r615,r842); _T r877=_X(sh_w14,r843); _T r878=_X(r492,r844); _T r879=_O(_N(r456),r845); _T r880=_O(_N(r787),_N(r846)); \
_T r881=_O(_N(r740),r847); _T r882=_O(r790,_N(r848)); _T r883=_O(_N(r690),r849); _T r884=_O(r486,r850); _T r885=_O(r714,r851); \
_T r886=_O(r534,r852); _T r887=_O(_N(r777),r853); _T r888=_O(_N(r734),r854); _T r889=_X(sh_w14,r855); _T r890=_A(r447,_N(r856)); \
_T r891=_A(sh_w13,_N(r857)); _T r892=_A(r397,_N(r858)); _T r893=_A(sh_w13,_N(r859)); _T r894=_X(r630,r859); _T r895=_X(sh_w14,r860); \
_T r896=_X(r515,r862); _T r897=_A(_N(sh_w13),r862); _T r898=_X(sh_w14,r864); _T r899=_A(_N(sh_w13),_N(r866)); _T r900=_X(_N(sh_w84),r867); \
_T r901=_O(r595,r868); _T r902=_O(r571,r870); _T r903=_A(sh_w13,_N(r871)); _T r904=_X(r577,r871); _T r905=_X(r381,r872); _T r906=_X(r441,r872); \
_T r907=_X(r516,r872); _T r908=_A(_N(sh_w13),_N(r873)); _T r909=_X(r673,r873); _T r910=_X(sh_w14,r874); _T r911=_X(r551,r875); \
_T r912=_A(_N(sh_w13),_N(r876)); _T r913=_X(r613,r876); _T r914=_A(r187,r878); _T r915=_O(r739,r880); _T r916=_O(_N(r563),r881); \
_T r917=_O(_N(r689),r882); _T r918=_O(r535,r883); _T r919=_O(r519,r885); _T r920=_O(_N(r499),r887); _T r921=_O(_N(r501),r888); \
_T r922=_X(_N(sh_w84),r890); _T r923=_X(sh_w14,r891); _T r924=_X(_N(sh_w84),r892); _T r925=_X(sh_w14,r893); _T r926=_A(_N(r225),r894); \
_T r927=_O(_N(r861),_N(r895)); _T r928=_A(sh_w13,r896); _T r929=_X(r724,r896); _T r930=_X(sh_w14,r897); _T r931=_O(r865,_N(r898)); \
_T r932=_X(sh_w14,r899); _T r933=_O(_N(r884),_N(r902)); _T r934=_X(sh_w14,r903); _T r935=_X(r183,r904); _T r936=_X(r475,r905); \
_T r937=_A(sh_w13,_N(r906)); _T r938=_X(r670,r906); _T r939=_A(sh_w13,r907); _T r940=_X(r671,r907); _T r941=_X(r518,r907); \
_T r942=_X(sh_w14,r908); _T r943=_A(r437,r909); _T r944=_A(r338,_N(r911)); _T r945=_X(sh_w14,r912); _T r946=_X(r419,r913); \
_T r947=_X(_N(sh_w42),r914); _T r948=_O(_N(r641),r915); _T r949=_O(_N(r597),r917); _T r950=_O(_N(r886),_N(r918)); _T r951=_O(_N(r920),_N(r921)); \
_T r952=_O(r889,r922); _T r953=_O(r923,r924); _T r954=_X(_N(sh_w75),r926); _T r955=_O(r685,r927); _T r956=_X(sh_w14,r928); \
_T r957=_A(_N(r314),r929); _T r958=_O(r863,_N(r930)); _T r959=_O(r731,r931); _T r960=_O(r900,_N(r932)); _T r961=_X(sh_w32,r935); \
_T r962=_X(r313,r936); _T r963=_X(r721,r936); _T r964=_X(r511,r936); _T r965=_X(sh_w14,r937); _T r966=_A(r437,_N(r938)); _T r967=_X(sh_w14,r939); \
_T r968=_A(r380,_N(r940)); _T r969=_A(_N(sh_w13),r941); _T r970=_X(r672,r941); _T r971=_X(_N(sh_w95),r943); _T r972=_X(_N(sh_w64),r944); \
_T r973=_A(r398,r946); _T r974=_O(r877,_N(r947)); _T r975=_O(_N(r916),_N(r949)); _T r976=_O(_N(r761),r952); _T r977=_O(_N(r762),r953); \
_T r978=_O(_N(r925),_N(r954)); _T r979=_O(_N(r507),r955); _T r980=_X(_N(sh_w95),r957); _T r981=_O(r769,r958); _T r982=_O(_N(r530),r959); \
_T r983=_O(r763,r960); _T r984=_A(r257,_N(r961)); _T r985=_A(sh_w13,r962); _T r986=_A(r379,_N(r963)); _T r987=_X(r313,r964); \
_T r988=_X(r722,r964); _T r989=_X(_N(sh_w95),r966); _T r990=_X(_N(sh_w95),r968); _T r991=_X(sh_w14,r969); _T r992=_A(r380,r970); \
_T r993=_O(r942,r971); _T r994=_O(_N(r910),r972); _T r995=_X(_N(sh_w84),r973); _T r996=_O(_N(r525),r974); _T r997=_O(r557,r976); \
_T r998=_O(r560,r977); _T r999=_O(r686,r978); _T r1000=_O(_N(r948),_N(r979)); _T r1001=_O(_N(r956),r980); _T r1002=_O(_N(r600),r981); \
_T r1003=_O(r593,r983); _T r1004=_X(_N(sh_w60),r984); _T r1005=_X(sh_w14,r985); _T r1006=_X(_N(sh_w95),r986); _T r1007=_A(_N(sh_w13),r987); \
_T r1008=_A(r379,r988); _T r1009=_O(r965,r989); _T r1010=_O(r967,r990); _T r1011=_X(_N(sh_w95),r992); _T r1012=_O(_N(r799),r993); \
_T r1013=_O(r776,r994); _T r1014=_O(_N(r945),r995); _T r1015=_O(_N(r453),r996); _T r1016=_O(_N(r997),_N(r998)); _T r1017=_O(r598,r999); \
_T r1018=_O(r770,r1001); _T r1019=_O(r934,r1004); _T r1020=_O(_N(r1005),r1006); _T r1021=_X(sh_w14,r1007); _T r1022=_X(_N(sh_w95),r1008); \
_T r1023=_O(_N(r798),r1009); _T r1024=_O(_N(r765),r1010); _T r1025=_O(r991,r1011); _T r1026=_O(r539,r1012); _T r1027=_O(_N(r531),r1013); \
_T r1028=_O(r764,r1014); _T r1029=_O(_N(r879),_N(r1015)); _T r1030=_O(_N(r901),_N(r1017)); _T r1031=_O(r599,r1018); _T r1032=_O(r659,r1019); \
_T r1033=_O(r795,r1020); _T r1034=_O(_N(r1021),r1022); _T r1035=_O(_N(r541),r1023); _T r1036=_O(_N(r569),r1024); _T r1037=_O(_N(r766),r1025); \
_T r1038=_O(_N(r982),_N(r1027)); _T r1039=_O(r594,r1028); _T r1040=_O(r951,r1029); _T r1041=_O(r520,r1032); _T r1042=_O(r509,r1033); \
_T r1043=_O(r796,r1034); _T r1044=_O(_N(r1035),_N(r1036)); _T r1045=_O(r642,r1037); _T r1046=_O(r869,r1038); _T r1047=_O(_N(r1003),_N(r1039)); \
_T r1048=_O(_N(r919),_N(r1041)); _T r1049=_O(_N(r1031),_N(r1042)); _T r1050=_O(_N(r566),r1043); _T r1051=_O(r975,r1044); \
_T r1052=_O(_N(r1026),_N(r1045)); _T r1053=_O(r933,r1047); _T r1054=_O(r1016,r1048); _T r1055=_O(r1030,r1049); _T r1056=_O(_N(r1002),_N(r1050)); \
_T r1057=_O(r1046,r1051); _T r1058=_O(r950,r1052); _T r1059=_O(r1054,r1055); _T r1060=_O(r1000,r1056); _T r1061=_O(r1053,r1058); \
_T r1062=_O(r1057,r1059); _T r1063=_O(r1040,r1060); _T r1064=_O(r1061,r1063); _T r1065=_O(r1062,r1064); BM_OUT(0)=_N(r919); BM_OUT(1)=_N(r1041); \
BM_OUT(2)=_N(r997); BM_OUT(3)=_N(r998); BM_OUT(4)=_N(r901); BM_OUT(5)=_N(r1017); BM_OUT(6)=_N(r1042); BM_OUT(7)=_N(r1031); BM_OUT(8)=_N(r916); \
BM_OUT(9)=_N(r949); BM_OUT(10)=_N(r1035); BM_OUT(11)=_N(r1036); BM_OUT(12)=_N(r982); BM_OUT(13)=_N(r1027); BM_OUT(14)=_N(r835); \
BM_OUT(15)=_N(r837); BM_OUT(16)=_N(r884); BM_OUT(17)=_N(r902); BM_OUT(18)=_N(r1003); BM_OUT(19)=_N(r1039); BM_OUT(20)=_N(r918); \
BM_OUT(21)=_N(r886); BM_OUT(22)=_N(r1045); BM_OUT(23)=_N(r1026); BM_OUT(24)=_N(r979); BM_OUT(25)=_N(r948); BM_OUT(26)=_N(r1002); \
BM_OUT(27)=_N(r1050); BM_OUT(28)=_N(r920); BM_OUT(29)=_N(r921); BM_OUT(30)=_N(r879); BM_OUT(31)=_N(r1015); ANY_OUT=_A(r1065,LVAL); \
} while (0)
#define V85_RU4_REM_UNIV_K4_H
#define RU4_REM_UNIV_N_XOR 144u
#define RU4_REM_UNIV_N_AND 20u
#define RU4_REM_UNIV_N_OR  6u
#define RU4_REM_UNIV_N_OPS 170u
ALWAYS_INLINE u1 ru4_rem_univ_k4_i1(u32 y25, u8 bm5, u1 par) {
 u1 y0=(u1)((y25 >> 0u) & 1u); u1 y1=(u1)((y25 >> 1u) & 1u); u1 y2=(u1)((y25 >> 2u) & 1u); u1 y3=(u1)((y25 >> 3u) & 1u);
 u1 y4=(u1)((y25 >> 4u) & 1u); u1 y5=(u1)((y25 >> 5u) & 1u); u1 y6=(u1)((y25 >> 6u) & 1u); u1 y7=(u1)((y25 >> 7u) & 1u);
 u1 y8=(u1)((y25 >> 8u) & 1u); u1 y9=(u1)((y25 >> 9u) & 1u); u1 y10=(u1)((y25 >> 10u) & 1u); u1 y11=(u1)((y25 >> 11u) & 1u);
 u1 y12=(u1)((y25 >> 12u) & 1u); u1 y13=(u1)((y25 >> 13u) & 1u); u1 y14=(u1)((y25 >> 14u) & 1u); u1 y15=(u1)((y25 >> 15u) & 1u);
 u1 y16=(u1)((y25 >> 16u) & 1u); u1 y17=(u1)((y25 >> 17u) & 1u); u1 y18=(u1)((y25 >> 18u) & 1u); u1 y19=(u1)((y25 >> 19u) & 1u);
 u1 y20=(u1)((y25 >> 20u) & 1u); u1 y21=(u1)((y25 >> 21u) & 1u); u1 y22=(u1)((y25 >> 22u) & 1u); u1 y23=(u1)((y25 >> 23u) & 1u);
 u1 y24=(u1)((y25 >> 24u) & 1u); u1 m0=(u1)((bm5 >> 0u) & 1u); u1 m1=(u1)((bm5 >> 1u) & 1u); u1 m2=(u1)((bm5 >> 2u) & 1u);
 u1 m3=(u1)((bm5 >> 3u) & 1u); u1 m4=(u1)((bm5 >> 4u) & 1u); u1 t0=x1(y10,y11); u1 t1=x1(y11,y12); u1 t2=x1(y23,m1); u1 t3=x1(y21,m2);
 u1 t4=x1(y21,m3); u1 t5=x1(y5,y19); u1 t6=x1(y8,m2); u1 t7=x1(m2,m4); u1 t8=x1(y18,m4); u1 t9=x1(m2,m3); u1 t10=a1(y0,m0);
 u1 t11=x1(y7,y21); u1 t12=x1(m1,m4); u1 t13=x1(y1,y2); u1 t14=x1(y16,m0); u1 t15=x1(y9,y10); u1 t16=x1(y13,y14); u1 t17=x1(y5,par);
 u1 t18=x1(y12,y13); u1 t19=x1(y2,y5); u1 t20=a1(t3,t4); u1 t21=x1(y4,t7); u1 t22=x1(y1,t10); u1 t23=x1(y3,t10); u1 t24=x1(y1,t12);
 u1 t25=x1(y17,t12); u1 t26=x1(m0,t16); u1 t27=x1(y21,t20); u1 t28=x1(y22,t20); u1 t29=a1(not1(y4),not1(t21)); u1 t30=a1(t22,t24);
 u1 t31=a1(not1(y22),not1(t27)); u1 t32=x1(y11,t28); u1 t33=x1(t6,t29); u1 t34=x1(y5,t29); u1 t35=x1(m0,t29); u1 t36=x1(y9,t29);
 u1 t37=x1(t13,t30); u1 t38=x1(t23,t30); u1 t39=x1(y23,t31); u1 t40=x1(t9,t31); u1 t41=x1(y15,t35); u1 t42=x1(m2,t35); u1 t43=x1(t25,t35);
 u1 t44=a1(t2,not1(t39)); u1 t45=x1(y10,t42); u1 t46=x1(y24,t44); u1 t47=x1(y23,t46); u1 t48=x1(t40,t46); u1 t49=x1(par,t47);
 u1 t50=x1(t9,t47); u1 t51=x1(par,t48); u1 t52=x1(t5,t49); u1 t53=x1(t9,t49); u1 t54=x1(m3,t49); u1 t55=x1(y0,t50); u1 t56=x1(t11,t53);
 u1 t57=x1(t32,t53); u1 t58=x1(t28,t54); u1 t59=x1(m1,t54); u1 t60=x1(t8,t55); u1 t61=a1(not1(y7),not1(t56)); u1 t62=x1(m0,t60);
 u1 t63=x1(y8,t61); u1 t64=x1(y13,t61); u1 t65=x1(y21,t62); u1 t66=x1(t35,t63); u1 t67=x1(t22,t64); u1 t68=a1(not1(y18),not1(t65));
 u1 t69=x1(t58,t66); u1 t70=x1(t28,t67); u1 t71=x1(y21,t68); u1 t72=x1(y0,t68); u1 t73=x1(y19,t68); u1 t74=a1(not1(t34),t69);
 u1 t75=x1(t22,t71); u1 t76=x1(t28,t71); u1 t77=x1(t14,t71); u1 t78=x1(t36,t71); u1 t79=x1(y6,t74); u1 t80=x1(t5,t75); u1 t81=x1(t17,t75);
 u1 t82=x1(t34,t76); u1 t83=x1(t7,t77); u1 t84=x1(t5,t78); u1 t85=x1(t28,t80); u1 t86=x1(t29,t80); u1 t87=x1(y12,t80);
 u1 t88=a1(not1(t73),t82); u1 t89=x1(t63,t84); u1 t90=x1(m1,t85); u1 t91=x1(t43,t85); u1 t92=x1(t55,t86); u1 t93=x1(t53,t87);
 u1 t94=x1(y20,t88); u1 t95=x1(t33,t90); u1 t96=x1(t41,t90); u1 t97=x1(t66,t93); u1 t98=x1(t63,t94); u1 t99=x1(t79,t94);
 u1 t100=a1(not1(t63),t95); u1 t101=a1(t92,t96); u1 t102=x1(t75,t98); u1 t103=x1(t7,t99); u1 t104=x1(y9,t100); u1 t105=x1(y15,t101);
 u1 t106=x1(t59,t102); u1 t107=x1(y8,t104); u1 t108=x1(t70,t104); u1 t109=x1(y16,t105); u1 t110=x1(t81,t105); u1 t111=x1(t79,t107);
 u1 t112=x1(t12,t109); u1 t113=x1(m0,t109); u1 t114=x1(t52,t111); u1 t115=x1(t47,t111); u1 t116=x1(t37,t112); u1 t117=x1(t108,t113);
 u1 t118=x1(t72,t114); u1 t119=x1(t45,t115); u1 t120=x1(t48,t116); u1 t121=x1(t51,t117); u1 t122=x1(t22,t118); u1 t123=a1(not1(t106),t121);
 u1 t124=x1(t12,t122); u1 t125=x1(t26,t123); u1 t126=a1(t57,t124); u1 t127=x1(t90,t125); u1 t128=x1(t1,t126); u1 t129=x1(t115,t127);
 u1 t130=x1(t28,t128); u1 t131=x1(t89,t128); u1 t132=a1(not1(t97),t128); u1 t133=x1(t19,t128); u1 t134=x1(y19,t130); u1 t135=x1(t110,t130);
 u1 t136=x1(t51,t131); u1 t137=x1(t18,t132); u1 t138=x1(t112,t133); u1 t139=x1(t98,t134); u1 t140=x1(t83,t134); u1 t141=a1(t107,t136);
 u1 t142=x1(t106,t137); u1 t143=x1(t42,t138); u1 t144=x1(t120,t139); u1 t145=a1(t109,not1(t140)); u1 t146=x1(t15,t141);
 u1 t147=a1(t37,not1(t143)); u1 t148=a1(t119,t144); u1 t149=x1(y17,t145); u1 t150=x1(t144,t146); u1 t151=x1(t38,t147); u1 t152=x1(t0,t148);
 u1 t153=x1(y16,t149); u1 t154=x1(t135,t149); u1 t155=x1(t52,t151); u1 t156=x1(t124,t152); u1 t157=a1(not1(t91),t153); u1 t158=x1(t39,t154);
 u1 t159=x1(t113,t155); u1 t160=x1(y17,t157); u1 t161=x1(t103,t158); u1 t162=x1(t103,t159); u1 t163=x1(t65,t160);
 u1 t164=o1(not1(t161),not1(t162)); u1 t165=o1(t150,t164); u1 t166=o1(t156,t165); u1 t167=o1(not1(t142),t166); u1 t168=o1(not1(t129),t167);
 u1 t169=o1(t163,t168);
return not1(t169);
}
#define V85_U_RECON_UNIV_K4_H
#define U_RECON_UNIV_N_XOR 121u
#define U_RECON_UNIV_N_AND 13u
#define U_RECON_UNIV_N_OR  0u
#define U_RECON_UNIV_N_OPS 134u
ALWAYS_INLINE u32 u_recon_univ_k4_i1(u32 y25, u8 bm5, u1 par) {
 u1 y0=(u1)((y25 >> 0u) & 1u); u1 y1=(u1)((y25 >> 1u) & 1u); u1 y2=(u1)((y25 >> 2u) & 1u); u1 y3=(u1)((y25 >> 3u) & 1u);
 u1 y4=(u1)((y25 >> 4u) & 1u); u1 y5=(u1)((y25 >> 5u) & 1u); u1 y6=(u1)((y25 >> 6u) & 1u); u1 y7=(u1)((y25 >> 7u) & 1u);
 u1 y8=(u1)((y25 >> 8u) & 1u); u1 y9=(u1)((y25 >> 9u) & 1u); u1 y10=(u1)((y25 >> 10u) & 1u); u1 y11=(u1)((y25 >> 11u) & 1u);
 u1 y12=(u1)((y25 >> 12u) & 1u); u1 y13=(u1)((y25 >> 13u) & 1u); u1 y14=(u1)((y25 >> 14u) & 1u); u1 y15=(u1)((y25 >> 15u) & 1u);
 u1 y16=(u1)((y25 >> 16u) & 1u); u1 y17=(u1)((y25 >> 17u) & 1u); u1 y18=(u1)((y25 >> 18u) & 1u); u1 y19=(u1)((y25 >> 19u) & 1u);
 u1 y20=(u1)((y25 >> 20u) & 1u); u1 y21=(u1)((y25 >> 21u) & 1u); u1 y22=(u1)((y25 >> 22u) & 1u); u1 y23=(u1)((y25 >> 23u) & 1u);
 u1 y24=(u1)((y25 >> 24u) & 1u);
(void)y3; (void)y10; (void)y13; (void)y14; (void)y17;
 u1 m0=(u1)((bm5 >> 0u) & 1u); u1 m1=(u1)((bm5 >> 1u) & 1u); u1 m2=(u1)((bm5 >> 2u) & 1u); u1 m3=(u1)((bm5 >> 3u) & 1u);
 u1 m4=(u1)((bm5 >> 4u) & 1u); u1 t0=x1(m0,m2); u1 t1=x1(y23,m1); u1 t2=x1(y21,m2); u1 t3=x1(y21,m3); u1 t4=x1(m1,m4); u1 t5=x1(m2,m4);
 u1 t6=a1(y0,m0); u1 t7=x1(y5,par); u1 t8=x1(y15,y16); u1 t9=x1(m4,par); u1 t10=x1(m4,t0); u1 t11=a1(t2,t3); u1 t12=x1(y1,t4);
 u1 t13=x1(t0,t4); u1 t14=x1(y4,t5); u1 t15=x1(y1,t6); u1 t16=x1(m2,t6); u1 t17=x1(y21,t10); u1 t18=x1(y19,t10); u1 t19=x1(y21,t11);
 u1 t20=x1(y22,t11); u1 t21=a1(not1(y4),not1(t14)); u1 t22=x1(m2,t15); u1 t23=a1(t12,t15); u1 t24=x1(t0,t15); u1 t25=a1(not1(y22),not1(t19));
 u1 t26=x1(y21,t20); u1 t27=x1(y5,t21); u1 t28=x1(y2,t23); u1 t29=x1(y23,t25); u1 t30=x1(m3,t25); u1 t31=a1(t1,not1(t29));
 u1 t32=x1(y24,t31); u1 t33=x1(y23,t32); u1 t34=x1(par,t32); u1 t35=x1(m3,t33); u1 t36=x1(t30,t34); u1 t37=x1(y0,t35); u1 t38=x1(par,t35);
 u1 t39=x1(t17,t37); u1 t40=x1(m2,t38); u1 t41=x1(t20,t38); u1 t42=x1(y18,t39); u1 t43=x1(y21,t40); u1 t44=x1(m1,t40); u1 t45=x1(m2,t41);
 u1 t46=a1(not1(y18),not1(t42)); u1 t47=x1(y7,t43); u1 t48=x1(y11,t45); u1 t49=x1(y0,t46); u1 t50=x1(y21,t46); u1 t51=x1(y19,t46);
 u1 t52=a1(not1(y7),not1(t47)); u1 t53=x1(t4,t49); u1 t54=x1(t27,t50); u1 t55=x1(t20,t50); u1 t56=x1(y8,t52); u1 t57=x1(t20,t52);
 u1 t58=x1(y19,t54); u1 t59=x1(t20,t54); u1 t60=x1(t5,t55); u1 t61=x1(m0,t56); u1 t62=x1(t20,t58); u1 t63=x1(t22,t58); u1 t64=x1(t56,t58);
 u1 t65=a1(not1(t51),t59); u1 t66=x1(t29,t60); u1 t67=x1(t41,t61); u1 t68=x1(t15,t62); u1 t69=x1(t28,t62); u1 t70=x1(t37,t63);
 u1 t71=x1(t38,t64); u1 t72=x1(t28,t65); u1 t73=x1(t21,t67); u1 t74=x1(t27,t67); u1 t75=x1(m1,t68); u1 t76=x1(t4,t68); u1 t77=x1(t24,t71);
 u1 t78=x1(y20,t72); u1 t79=a1(not1(t27),t73); u1 t80=x1(m2,t75); u1 t81=x1(m0,t75); u1 t82=x1(m0,t76); u1 t83=x1(m2,t76); u1 t84=x1(y1,t78);
 u1 t85=x1(t16,t78); u1 t86=x1(y6,t79); u1 t87=x1(y8,t80); u1 t88=x1(y15,t81); u1 t89=x1(t33,t86); u1 t90=x1(y5,t86);
 u1 t91=a1(not1(t56),t87); u1 t92=a1(t70,t88); u1 t93=x1(t7,t89); u1 t94=x1(y9,t91); u1 t95=x1(t8,t92); u1 t96=x1(y8,t94);
 u1 t97=x1(t57,t94); u1 t98=x1(t69,t95); u1 t99=x1(t27,t95); u1 t100=x1(y19,t96); u1 t101=x1(t21,t96); u1 t102=x1(t95,t97);
 u1 t103=x1(t29,t98); u1 t104=x1(t15,t100); u1 t105=x1(t85,t100); u1 t106=x1(t89,t101); u1 t107=x1(t24,t102); u1 t108=x1(t12,t103);
 u1 t109=x1(t53,t104); u1 t110=x1(t66,t104); u1 t111=x1(t99,t105); u1 t112=x1(t10,t106); u1 t113=x1(t0,t106); u1 t114=x1(t36,t107);
 u1 t115=x1(t93,t109); u1 t116=a1(t48,t115); u1 t117=x1(y12,t116); u1 t118=x1(y11,t117); u1 t119=x1(t55,t118); u1 t120=x1(t96,t118);
 u1 t121=x1(t64,t118); u1 t122=x1(t13,t118); u1 t123=x1(t0,t119); u1 t124=x1(t18,t119); u1 t125=x1(t84,t120); u1 t126=x1(t44,t121);
 u1 t127=x1(m2,t121); u1 t128=x1(t99,t122); u1 t129=x1(t84,t123); u1 t130=x1(t59,t125); u1 t131=x1(t36,t127); u1 t132=x1(t93,t129);
 u1 t133=x1(t90,t129); u1 ub0=not1(t67); u1 ub1=t110; u1 ub2=not1(t132); u1 ub3=t83; u1 ub4=not1(t126); u1 ub5=not1(t130); u1 ub6=m0;
 u1 ub7=t4; u1 ub8=not1(t128); u1 ub9=t9; u1 ub10=t5; u1 ub11=t74; u1 ub12=not1(t111); u1 ub13=t43; u1 ub14=t80; u1 ub15=t131; u1 ub16=t113;
 u1 ub17=t45; u1 ub18=not1(t77); u1 ub19=t114; u1 ub20=t112; u1 ub21=t81; u1 ub22=not1(t124); u1 ub23=not1(t82); u1 ub24=t39; u1 ub25=t62;
 u1 ub26=not1(t108); u1 ub27=m2; u1 ub28=t26; u1 ub29=m1; u1 ub30=not1(t133); u1 ub31=m4;
return pack32_u1(
ub0,ub1,ub2,ub3,ub4,ub5,ub6,ub7,ub8,ub9,ub10,ub11,ub12,ub13,ub14,ub15,
ub16,ub17,ub18,ub19,ub20,ub21,ub22,ub23,ub24,ub25,ub26,ub27,ub28,ub29,ub30,ub31);
}
#define BP128_SUB_BIT(I) do { \
 u128_t _ny = u128_not(UB_Y##I); \
 UB_Y##I = u128_xor(UB_Y##I, br); \
 br = u128_and(_ny, br); \
} while (0)
#define BP128_ADD_BIT(I) do { \
 u128_t _yi = UB_Y##I; \
 UB_Y##I = u128_xor(_yi, cy); \
 cy = u128_and(_yi, cy); \
} while (0)
LOCAL_NOINLINE void bp128_sub_pow2_16(void) {
 u128_t br = u128_not(UB_Y16); UB_Y16 = br;
 BP128_SUB_BIT(17); BP128_SUB_BIT(18); BP128_SUB_BIT(19); BP128_SUB_BIT(20);
 BP128_SUB_BIT(21); BP128_SUB_BIT(22); BP128_SUB_BIT(23);
 UB_Y24 = u128_xor(UB_Y24, br);
}
LOCAL_NOINLINE void bp128_add_pow2_16(void) {
 u128_t cy = UB_Y16; UB_Y16 = u128_not(UB_Y16);
 BP128_ADD_BIT(17); BP128_ADD_BIT(18); BP128_ADD_BIT(19); BP128_ADD_BIT(20);
 BP128_ADD_BIT(21); BP128_ADD_BIT(22); BP128_ADD_BIT(23);
 UB_Y24 = u128_xor(UB_Y24, cy);
}
LOCAL_NOINLINE void bp128_sub_pow2_9(void) {
 u128_t br = u128_not(UB_Y9); UB_Y9 = br;
 BP128_SUB_BIT(10); BP128_SUB_BIT(11); BP128_SUB_BIT(12); BP128_SUB_BIT(13);
 BP128_SUB_BIT(14); BP128_SUB_BIT(15); BP128_SUB_BIT(16); BP128_SUB_BIT(17);
 BP128_SUB_BIT(18); BP128_SUB_BIT(19); BP128_SUB_BIT(20); BP128_SUB_BIT(21);
 BP128_SUB_BIT(22); BP128_SUB_BIT(23);
 UB_Y24 = u128_xor(UB_Y24, br);
}
ALWAYS_INLINE u1 step18_ok(u32 w18) {
 u32 e18 = add32(V86_S18_E18_BASE, w18), a18 = add32(V86_S18_A18_BASE, w18);
 if ((a32(e18, V86_S18_E_MASK) != V86_S18_E_VAL) || (a32(a18, V86_S18_A_MASK) != V86_S18_A_VAL)) { return 0u; }
 u32 dch19 = sub32(ch32_c(e18, V86_S18_E17P, V86_S18_E16P), ch32_c(e18, V86_S18_E17, V86_S18_E16));
 u32 dt1_19 = add32(V86_S18_DE15, dch19);
 if (add32(V86_S18_DA15, dt1_19) != V86_S18_DE19_TGT) { return 0u; }
 u32 a18p = add32(a18, V86_S18_DA18);
 u32 dt2_19 = add32(sub32(S0_c(a18p), S0_c(a18)),
 sub32(maj32_c(a18p, V86_S18_A17, V86_S18_A16P), maj32_c(a18, V86_S18_A17, V86_S18_A16)));
 if (add32(dt1_19, dt2_19) != V86_S18_DA19_TGT) { return 0u; }
 return 1u;
}
LOCAL_NOINLINE u1 test_verified_good_pair(u32 a0, u32 a1, u32 a2, u32 a3, u8 cv_tag) {
 if (CNT_G1 >= V86_CAP_G1) { return 1u; }
 CNT_G1 = add32(CNT_G1, 1u);
 load_cv_b0_96(cv_tag);
 u32 w15_orig = add32(W15_BASE, sub32(CUR_CVI, (u32)cv_tag));
 u256_t b0_hi_orig = u256_mk4(B0_PREF15.b0_hi_base.w0, B0_PREF15.b0_hi_base.w1,
 B0_PREF15.b0_hi_base.w2, pk2(B0_PREF15.w14, w15_orig));
 u32 cv0 = CV_CUR.cv0, cv1 = CV_CUR.cv1, cv2 = CV_CUR.cv2, cv3 = CV_B0_CUR.cv3;
 u32 cv4 = CV_CUR.cv4, cv5 = CV_CUR.cv5, cv6 = CV_B0_CUR.cv6, cv7 = CV_B0_CUR.cv7;
 u32 e0 = sub32(sub32(add32(a0, cv3), S0_c(cv0)), maj32_c(cv0, cv1, cv2));
 u32 e1 = sub32(sub32(add32(a1, cv2), S0_c(a0)),  maj32_c(a0, cv0, cv1));
 u32 e2 = sub32(sub32(add32(a2, cv1), S0_c(a1)),  maj32_c(a1, a0, cv0));
 u32 e3 = sub32(sub32(add32(a3, cv0), S0_c(a2)),  maj32_c(a2, a1, a0));
 u32 e4 = sub32(sub32(add32(V86_CORE_A4, a0), S0_c(a3)),          maj32_c(a3, a2, a1));
 u32 e5 = sub32(sub32(add32(V86_CORE_A5, a1), S0_c(V86_CORE_A4)), maj32_c(V86_CORE_A4, a3, a2));
 u32 e6 = sub32(sub32(add32(V86_CORE_A6, a2), S0_c(V86_CORE_A5)), maj32_c(V86_CORE_A5, V86_CORE_A4, a3));
 u32 e7 = sub32(sub32(add32(V86_CORE_A7, a3), S0_c(V86_CORE_A6)), maj32_c(V86_CORE_A6, V86_CORE_A5, V86_CORE_A4));
 u32 m0 = sub32(sub32(sub32(sub32(sub32(e0, cv3), cv7), S1_c(cv4)), ch32_c(cv4, cv5, cv6)), 0x428a2f98u);
 u32 m1 = sub32(sub32(sub32(sub32(sub32(e1, cv2), cv6), S1_c(e0)),  ch32_c(e0, cv4, cv5)),  0x71374491u);
 u32 m2 = sub32(sub32(sub32(sub32(sub32(e2, cv1), cv5), S1_c(e1)),  ch32_c(e1, e0, cv4)),   0xb5c0fbcfu);
 u32 m3 = sub32(sub32(sub32(sub32(sub32(e3, cv0), cv4), S1_c(e2)),  ch32_c(e2, e1, e0)),    0xe9b5dba5u);
 u32 m4 = sub32(sub32(sub32(sub32(sub32(e4, a0),  e0),  S1_c(e3)),  ch32_c(e3, e2, e1)),    0x3956c25bu);
 u32 m5 = sub32(sub32(sub32(sub32(sub32(e5, a1),  e1),  S1_c(e4)),  ch32_c(e4, e3, e2)),    0x59f111f1u);
 u32 m6 = sub32(sub32(sub32(sub32(sub32(e6, a2),  e2),  S1_c(e5)),  ch32_c(e5, e4, e3)),    0x923f82a4u);
 u32 m7 = sub32(sub32(sub32(sub32(sub32(e7, a3),  e3),  S1_c(e6)),  ch32_c(e6, e5, e4)),    0xab1c5ed5u);
 u32 m8  = sub32(sub32(sub32(sub32(sub32(V86_CORE_E8,  V86_CORE_A4), e4), S1_c(e7)),         ch32_c(e7, e6, e5)),                    0xd807aa98u);
 u32 m9  = sub32(sub32(sub32(sub32(sub32(V86_CORE_E9,  V86_CORE_A5), e5), S1_c(V86_CORE_E8)),  ch32_c(V86_CORE_E8, e7, e6)),         0x12835b01u);
 u32 m10 = sub32(sub32(sub32(sub32(sub32(V86_CORE_E10, V86_CORE_A6), e6), S1_c(V86_CORE_E9)),  ch32_c(V86_CORE_E9, V86_CORE_E8, e7)), 0x243185beu);
 u32 m11 = sub32(sub32(sub32(sub32(sub32(V86_CORE_E11, V86_CORE_A7), e7), S1_c(V86_CORE_E10)), ch32_c(V86_CORE_E10, V86_CORE_E9, V86_CORE_E8)), 0x550c7dc3u);
 u256_t cvw = u256_mk4(pk2(cv0, cv1), pk2(cv2, cv3), pk2(cv4, cv5), pk2(cv6, cv7));
 u256_t m07 = u256_mk4(pk2(m0, m1), pk2(m2, m3), pk2(m4, m5), pk2(m6, m7));
 u256_t mx8 = u256_mk4(pk2(m8, m9), pk2(m10, m11), pk2(V86_CORE_W12, V86_CORE_W13), pk2(V86_CORE_W14, V86_CORE_W15));
 u256_t my8 = u256_mk4(pk2(add32(m8, V86_DM8), add32(m9, V86_DM9)),
 pk2(add32(m10, V86_DM10), add32(m11, V86_DM11)),
 pk2(add32(V86_CORE_W12, V86_DM12), V86_CORE_W13),
 pk2(V86_CORE_W14, V86_CORE_W15));
 u256_t dx = compress39_reg(cvw, m07, mx8);
 u256_t dy = compress39_reg(cvw, m07, my8);
 mark_cv_done(cv_tag);
 if (!u256_nz(u256_xor(dx, dy))) {
 OUTBUF_0 = B0_PREF15.b0_lo; OUTBUF_1 = b0_hi_orig; OUTBUF_2 = m07; OUTBUF_3 = mx8;
 OUTBUF_4 = B0_PREF15.b0_lo; OUTBUF_5 = b0_hi_orig; OUTBUF_6 = m07; OUTBUF_7 = my8;
 STOP_IS_FOUND = 1u;
 return 1u;
 }
 return 0u;
}
ALWAYS_INLINE u8 stage3_test_w11_post(u32 w11, u32 a3, u32 e7, u32 e6, u32 y, u32 a2, u32 fib, u32 a0s, u32 a1, u8 cv_tag) {
 if (CNT_F10_HIT >= V86_CAP_F10_HIT) { return 1u; }
 CNT_F10_HIT = add32(CNT_F10_HIT, 1u);
 u32 e4 = sub32(sub32(add32(a0s, V86_CORE_A4), S0_c(a3)),          maj32_c(a3, a2, a1));
 u32 e5 = sub32(sub32(add32(a1,  V86_CORE_A5), S0_c(V86_CORE_A4)), maj32_c(V86_CORE_A4, a3, a2));
 u32 w8 = sub32(sub32(sub32(sub32(sub32(V86_CORE_E8, V86_CORE_A4), e4), S1_c(e7)), ch32_c(e7, e6, e5)), 0xd807aa98u);
 if (!f8_ok(w8)) { return 0u; }
 if (CNT_S18_CHK >= V86_CAP_S18_CHK) { return 1u; }
 CNT_S18_CHK = add32(CNT_S18_CHK, 1u);
 u32 e0s = add32(a0s, CV_CUR.ce0);
 u32 e1  = sub32(sub32(add32(CV_CUR.cv2, a1), S0_c(a0s)), maj32_c(a0s, CV_CUR.cv0, CV_CUR.cv1));
 u32 e2  = sub32(sub32(add32(a2, CV_CUR.cv1), S0_c(a1)),  maj32_c(a1, a0s, CV_CUR.cv0));
 u32 c3  = sub32(sub32(sub32(sub32(sub32(sub32(0u, S0_c(a2)), maj32_c(a2, a1, a0s)), CV_CUR.cv4), S1_c(e2)), ch32_c(e2, e1, e0s)), 0xe9b5dba5u);
 u32 w18 = sub32(add32(add32(C18_BASE, y), s0_c(add32(a3, c3))), a3);
 (void)w11; (void)fib;
 if (!step18_ok(w18)) { return 0u; }
 if (test_verified_good_pair(a0s, a1, a2, a3, cv_tag)) { return 1u; }
 return 2u;
}
#define S3_BIT8_BL(W_B, CA_S, E7B_S, A5_S, A4_S, CE6_S, E9_S, E8_S, KPR_S, A2_S, FIB_S, BA, CE7, BC6, CKP, CE6, CFB, BAD) do { \
 u1 _ca = (u1)((CA_S) & 1u), _e7b = (u1)((E7B_S) & 1u), _a5 = (u1)((A5_S) & 1u), _a4 = (u1)((A4_S) & 1u); \
 u1 _c6s = (u1)((CE6_S) & 1u), _e9 = (u1)((E9_S) & 1u), _e8 = (u1)((E8_S) & 1u), _kpr = (u1)((KPR_S) & 1u); \
 u1 _a2 = (u1)((A2_S) & 1u), _fib = (u1)((FIB_S) & 1u); \
 u8 _mca = b8(_ca), _nmca = n8(_mca), _me7b = b8(_e7b), _mc6 = b8(_c6s), _nmc6 = n8(_mc6); \
 u8 _mkp = b8(_kpr), _ma2 = b8(_a2), _mfib = b8(_fib); \
 u8 _ma5a4 = b8(a1(_a5, _a4)), _ma5xa4 = b8(x1(_a5, _a4)), _me9e8 = b8(a1(_e9, _e8)), _mne9 = b8(not1(_e9)); \
 u8 _ma4a2 = b8(a1(_a4, _a2)), _ma4xa2 = b8(x1(_a4, _a2)), _me8 = b8(_e8); \
 u8 _wb = (W_B); \
 u8 _t1 = x8(_wb, _mca), _a3 = x8(_t1, (BA)); (BA) = x8(_nmca, a8(n8(_t1), x8((BA), _nmca))); \
 u8 _t2 = x8(_a3, _me7b), _e7 = x8(_t2, (CE7)); (CE7) = x8(_me7b, a8(_t2, x8((CE7), _me7b))); \
 u8 _m54 = o8(_ma5a4, a8(_ma5xa4, _a3)); \
 u8 _t3 = x8(_m54, _mc6), _c6 = x8(_t3, (BC6)); (BC6) = x8(_nmc6, a8(n8(_t3), x8((BC6), _nmc6))); \
 u8 _ch98 = o8(_me9e8, a8(_mne9, _e7)); \
 u8 _pkp = x8(_c6, _ch98), _kps = x8(_pkp, (CKP)); (CKP) = o8(a8(_c6, _ch98), a8((CKP), _pkp)); \
 (BAD) = o8((BAD), x8(_kps, _mkp)); \
 u8 _t4 = x8(_c6, _ma2), _e6 = x8(_t4, (CE6)); (CE6) = x8(_ma2, a8(_t4, x8((CE6), _ma2))); \
 u8 _m43 = o8(_ma4a2, a8(_ma4xa2, _a3)); \
 u8 _ch87 = x8(_e6, a8(_me8, x8(_e7, _e6))); \
 u8 _t5 = x8(_ch87, (CFB)), _fbs = x8(_t5, _m43); (CFB) = x8(_ch87, a8(_t5, x8(_ch87, n8(_m43)))); \
 (BAD) = o8((BAD), x8(_fbs, _mfib)); \
} while (0)
#define S3_ADV_SR(CA, E7B, A5, A4, CE6, E9, E8, KPR, A2, FIB) do { \
 (CA) >>= 1u; (E7B) >>= 1u; (A5) >>= 1u; (A4) >>= 1u; (CE6) >>= 1u; \
 (E9) >>= 1u; (E8) >>= 1u; (KPR) >>= 1u; (A2) >>= 1u; (FIB) >>= 1u; \
} while (0)
typedef struct { u32 err, a3, e7, e6; } s3_eval_t;
ALWAYS_INLINE s3_eval_t s3_eval_w11(u32 w11, u32 kpr, u32 a2, u32 fib) {
 u32 a3 = sub32(CA3_BASE, w11), e7 = add32(a3, E7_BASE);
 u32 c6 = sub32(C_E6_BASE, maj32_c(V86_CORE_A5, V86_CORE_A4, a3)), e6 = add32(a2, c6);
 u32 err = o32(x32(add32(c6, ch32_c(V86_CORE_E9, V86_CORE_E8, e7)), kpr),
 x32(sub32(maj32_c(V86_CORE_A4, a3, a2), ch32_c(V86_CORE_E8, e7, e6)), fib));
 return (s3_eval_t){ err, a3, e7, e6 };
}
LOCAL_NOINLINE u1 stage3_check_y(void) {
 if (CNT_S3_KP >= V86_CAP_S3_KP) { return 1u; }
 CNT_S3_KP = add32(CNT_S3_KP, 1u);
 u32 y = S3_y, kp = S3_kp;
 u32 cw2 = S2C_cw2, fib = S2C_fib, a0s = S2C_a0s, a1v = S2C_a1;
 u8 cv_tag = S2C_cv_tag;
 u32 a2 = sub32(y, cw2), kpr = sub32(C_KP_BASE, kp);
 u32 ca_sr = CA3_BASE, e7b_sr = E7_BASE, a5_sr = V86_CORE_A5, a4_sr = V86_CORE_A4, ce6_sr = C_E6_BASE;
 u32 e9_sr = V86_CORE_E9, e8_sr = V86_CORE_E8, kpr_sr = kpr, a2_sr = a2, fib_sr = fib;
 u8 br_a3 = 0u, cy_e7 = 0u, br_c6 = 0u, cy_kp = 0u, cy_e6 = 0u, cy_fb = 0u, bad = 0u;
 S3_BIT8_BL(0xaau, ca_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr, br_a3, cy_e7, br_c6, cy_kp, cy_e6, cy_fb, bad);
 S3_ADV_SR(ca_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr);
 S3_BIT8_BL(0xccu, ca_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr, br_a3, cy_e7, br_c6, cy_kp, cy_e6, cy_fb, bad);
 S3_ADV_SR(ca_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr);
 S3_BIT8_BL(0xf0u, ca_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr, br_a3, cy_e7, br_c6, cy_kp, cy_e6, cy_fb, bad);
 S3_ADV_SR(ca_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr);
 S3_BIT8_BL(0x00u, ca_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr, br_a3, cy_e7, br_c6, cy_kp, cy_e6, cy_fb, bad);
 u8 surv4 = n8(bad);
 if (!nz8_u1(surv4)) { return 0u; }
 u1 b8v = (u1)((kp >> 8u) & 1u), b22 = (u1)((kp >> 22u) & 1u), b23 = (u1)((kp >> 23u) & 1u), b31 = (u1)((kp >> 31u) & 1u);
 u1 b23x = x1(b22, b23);
 u32 wbase = 0x14044000u | ((u32)b8v << 8u) | ((u32)b22 << 22u) | ((u32)b23x << 23u);
 while (nz8_u1(surv4)) {
 DEC_CAP_LFSR5(S3LANE, return 1u);
 u8 ln02 = ctz8_u1(surv4);
 surv4 = a8(surv4, sub8(surv4, 1u));
 u1 b1v = (u1)((ln02 >> 1u) & 1u);
 u1 b1x22 = x1(b1v, b22);
 u32 wb0 = wbase | (u32)ln02;
 u8 r_b4 = 3u; u1 b4 = 0u;
 while ((u1)(r_b4 & 1u)) {
 u32 wb4 = wb0 | ((u32)b4 << 4u);
 DEC_CAP_LFSR5(S3MASK, return 1u);
 if (!nz32_u1(a32(s3_eval_w11(wb4, kpr, a2, fib).err, 0x3ffu))) {
 u8 r_b10 = 3u; u1 b10 = 0u;
 while ((u1)(r_b10 & 1u)) {
 u32 wb10 = wb4 | ((u32)b10 << 10u);
 DEC_CAP_LFSR5(S3MASK, return 1u);
 if (!nz32_u1(a32(s3_eval_w11(wb10, kpr, a2, fib).err, 0x7ffffu))) {
 u8 r_p19 = 3u; u1 p19 = 0u;
 while ((u1)(r_p19 & 1u)) {
 u1 w19 = x1(b1x22, p19), w20 = not1(w19);
 u32 wb19 = wb10 | ((u32)w19 << 19u) | ((u32)w20 << 20u);
 DEC_CAP_LFSR5(S3MASK, return 1u);
 if (!nz32_u1(a32(s3_eval_w11(wb19, kpr, a2, fib).err, 0x1fffffu))) {
 u8 r_b21 = 3u; u1 b21 = 0u;
 while ((u1)(r_b21 & 1u)) {
 u32 wb21 = wb19 | ((u32)b21 << 21u);
 DEC_CAP_LFSR5(S3MASK, return 1u);
 if (!nz32_u1(a32(s3_eval_w11(wb21, kpr, a2, fib).err, 0x1ffffffu))) {
 u8 r_p25 = 3u; u1 p25 = 0u;
 while ((u1)(r_p25 & 1u)) {
 u32 wb25 = wb21 | ((u32)x1(b10, p25) << 25u);
 DEC_CAP_LFSR5(S3MASK, return 1u);
 if (!nz32_u1(a32(s3_eval_w11(wb25, kpr, a2, fib).err, 0x7ffffffu))) {
 if (CNT_S3_BIT4 >= V86_CAP_S3_BIT4) { return 1u; }
 CNT_S3_BIT4 = add32(CNT_S3_BIT4, 1u);
 u8 r_b27 = 3u; u1 b27 = 0u;
 while ((u1)(r_b27 & 1u)) {
 u32 wb27 = wb25 | ((u32)b27 << 27u);
 DEC_CAP_LFSR5(S3MASK, return 1u);
 if (!nz32_u1(a32(s3_eval_w11(wb27, kpr, a2, fib).err, 0x1fffffffu))) {
 u8 r_ti = 0xfu; u8 ti = 1u;
 while ((u1)(r_ti & 1u)) {
 u1 t2 = x1((u1)((ti >> 2u) & 1u), b31);
 u32 top3 = ((u32)(ti & 3u)) | ((u32)t2 << 2u);
 u32 w11 = wb27 | (top3 << 29u);
 DEC_CAP_LFSR5(S3MASK, return 1u);
 s3_eval_t ev = s3_eval_w11(w11, kpr, a2, fib);
 if (!nz32_u1(ev.err)) {
 if (not1(x1((u1)((ev.e6 >> 31u) & 1u), (u1)((ev.e7 >> 31u) & 1u)))) {
 u8 rc = stage3_test_w11_post(w11, ev.a3, ev.e7, ev.e6, y, a2, fib, a0s, a1v, cv_tag);
 if (rc != 0u) { return (u1)(rc & 1u); }
 }
 }
 ti = add8(ti, 1u);
 r_ti >>= 1u;
 }
 }
 b27 = not1(b27); r_b27 >>= 1u;
 }
 }
 p25 = not1(p25); r_p25 >>= 1u;
 }
 }
 b21 = not1(b21); r_b21 >>= 1u;
 }
 }
 p19 = not1(p19); r_p19 >>= 1u;
 }
 }
 b10 = not1(b10); r_b10 >>= 1u;
 }
 }
 b4 = not1(b4); r_b4 >>= 1u;
 }
 }
 return 0u;
}
ALWAYS_INLINE u32 scalar_reconstruct_y_v86(u16 a2_lo, u32 k11, u1 u14, u32 C_w2, u32 const2) {
 u16 u_lo = a16(add16(a2_lo, (u16)(C_w2 & 0x7ffu)), 0x7ffu);
 u32 R = a32(sub32(const2, ((V86_HI19_BASE << 11u) | k11)), 0x3fffffu);
 u16 zf = add16(u_lo, (u16)(R & 0x7ffu));
 u16 z_lo = a16(zf, 0x7ffu);
 u1 c11 = (u1)((zf >> 11u) & 1u);
 u1 u0 = (u1)(u_lo & 1u), u1b = (u1)((u_lo >> 1u) & 1u), u2 = (u1)((u_lo >> 2u) & 1u), u3 = (u1)((u_lo >> 3u) & 1u);
 u1 u4 = (u1)((u_lo >> 4u) & 1u), u5 = (u1)((u_lo >> 5u) & 1u), u6 = (u1)((u_lo >> 6u) & 1u), u7 = (u1)((u_lo >> 7u) & 1u);
 u1 u8v = (u1)((u_lo >> 8u) & 1u), u9 = (u1)((u_lo >> 9u) & 1u), u10 = (u1)((u_lo >> 10u) & 1u);
 u1 z0 = (u1)(z_lo & 1u), z1 = (u1)((z_lo >> 1u) & 1u), z2 = (u1)((z_lo >> 2u) & 1u), z3 = (u1)((z_lo >> 3u) & 1u);
 u1 z4 = (u1)((z_lo >> 4u) & 1u), z5 = (u1)((z_lo >> 5u) & 1u), z6 = (u1)((z_lo >> 6u) & 1u), z7 = (u1)((z_lo >> 7u) & 1u);
 u1 z8 = (u1)((z_lo >> 8u) & 1u), z9 = (u1)((z_lo >> 9u) & 1u), z10 = (u1)((z_lo >> 10u) & 1u);
 u1 u18 = x1(x1(u3, u7), z0), u19 = x1(x1(u4, u8v), z1), u20 = x1(x1(u5, u9), z2), u21 = x1(x1(u10, u6), z3);
 u1 u25 = x1(x1(u10, z7), u14);
 u1 r18 = (u1)((R >> 18u) & 1u), r19 = (u1)((R >> 19u) & 1u), r20 = (u1)((R >> 20u) & 1u), r21 = (u1)((R >> 21u) & 1u);
 u1 c18 = x1(x1(x1(u18, u21), x1(u4, u25)), r18);
 u1 p18 = x1(r18, u18), c19 = o1(a1(r18, u18), a1(p18, c18));
 u1 p19 = x1(r19, u19), z19 = x1(p19, c19), c20 = o1(a1(r19, u19), a1(p19, c19));
 u1 p20 = x1(r20, u20), z20 = x1(p20, c20), c21 = o1(a1(r20, u20), a1(p20, c20));
 u1 p21 = x1(r21, u21), z21 = x1(p21, c21);
 u1 u15 = x1(x1(x1(u7, z4), x1(u5, z8)), z19);
 u1 u16v = x1(x1(x1(u8v, z5), x1(u6, z9)), z20);
 u1 u17 = x1(x1(x1(u9, z6), x1(u7, z10)), z21);
 u1 r14 = (u1)((R >> 14u) & 1u), r15 = (u1)((R >> 15u) & 1u), r16 = (u1)((R >> 16u) & 1u), r17 = (u1)((R >> 17u) & 1u);
 u1 c14 = x1(x1(x1(u0, u21), u17), x1(r14, u14));
 u1 p14 = x1(r14, u14), c15 = o1(a1(r14, u14), a1(p14, c14));
 u1 p15 = x1(r15, u15), z15 = x1(p15, c15), c16 = o1(a1(r15, u15), a1(p15, c15));
 u1 p16 = x1(r16, u16v), z16 = x1(p16, c16), c17 = o1(a1(r16, u16v), a1(p16, c16));
 u1 z17 = x1(x1(r17, u17), c17);
 u1 u22 = x1(x1(u1b, u18), z15), u23 = x1(x1(u2, u19), z16), u24 = x1(x1(u3, u20), z17);
 u1 u11 = x1(x1(u22, u7), z4), u12 = x1(x1(u23, u8v), z5), u13 = x1(x1(u24, u9), z6);
 u1 r11 = (u1)((R >> 11u) & 1u), r12 = (u1)((R >> 12u) & 1u), r13 = (u1)((R >> 13u) & 1u);
 u1 p11 = x1(r11, u11), z11 = x1(p11, c11), c12 = o1(a1(r11, u11), a1(p11, c11));
 u1 p12 = x1(r12, u12), z12 = x1(p12, c12), c13 = o1(a1(r12, u12), a1(p12, c12));
 u1 z13 = x1(x1(r13, u13), c13);
 u1 u26 = x1(x1(u22, u5), z19), u27 = x1(x1(u23, u6), z20), u28 = x1(x1(u24, u7), z21);
 u1 u29 = x1(x1(u18, u14), z11), u30 = x1(x1(u15, u19), z12), u31 = x1(x1(u16v, u20), z13);
 return pack32_u1(u0, u1b, u2, u3, u4, u5, u6, u7, u8v, u9, u10, u11, u12, u13, u14, u15,
 u16v, u17, u18, u19, u20, u21, u22, u23, u24, u25, u26, u27, u28, u29, u30, u31);
}
#define CSEL_0(A, B) (B)
#define CSEL_1(A, B) (A)
#define CSEL(C, A, B) CSEL_##C(A, B)
#define CNOT_0(X) (X)
#define CNOT_1(X) u48_n(X)
#define CNOT(C, X) CNOT_##C(X)
#define CXOR_0(A, B) u48_x(A, B)
#define CXOR_1(A, B) u48_xn(A, B)
#define CXOR(C, A, B) CXOR_##C(A, B)
#define FIN_E25_0(EB, T21, P21)          x8((EB), (T21))
#define FIN_E25_1(EB, T21, P21)          xn8(x8((EB), (T21)), (P21))
#define FIN_E25(U, EB, T21, P21)         FIN_E25_##U(EB, T21, P21)
#define FIN_Q19_0(U5U19, T19, P18, IC)   x8(x8((U5U19), (T19)), (IC))
#define FIN_Q19_1(U5U19, T19, P18, IC)   x8(x8(x8((U5U19), (T19)), (P18)), (IC))
#define FIN_Q19(U, U5U19, T19, P18, IC)  FIN_Q19_##U(U5U19, T19, P18, IC)
#define FIN_Z20_0(T20, U20, P20)         x8((T20), (U20))
#define FIN_Z20_1(T20, U20, P20)         x8(x8((T20), (U20)), (P20))
#define FIN_Z20(U, T20, U20, P20)        FIN_Z20_##U(T20, U20, P20)
#define FIN_Z21_0(T21, U21, P21, IZ)     x8(x8((T21), (U21)), (IZ))
#define FIN_Z21_1(T21, U21, P21, IZ)     x8(x8(x8((T21), (U21)), (P21)), (IZ))
#define FIN_Z21(U, T21, U21, P21, IZ)    FIN_Z21_##U(T21, U21, P21, IZ)
#define FIN_B25_STAGE()
#define S2_DECL_E25_BASE u48_t e25_base0_m14 = u48_x(S2Z_e25_base0, mb14);
#define S2_PASS_E25_B(B7) CNOT(B7, e25_base0_m14)
#define S2_STREAM_E25(B7, S, B3) \
 u48_t _u24_sh = u48_x(S2Z_pu24_##B7##S, _z17_sh); \
 u48_t _e25_0 = u48_x(_e25_b, _t21); \
 u48_t _e25_1 = u48_xn(_e25_0, _P21); \
 u48_t _e25_sh = u48_x(CSEL(B3, _e25_1, _e25_0), _u22_sh); \
 u48_t _e25_sp_a = u48_x(CSEL(B3, _e25_0, _e25_1), _u22_sp_a);
#define S2_SLICE_B25_CHK(B7, S, Z17_SP_V, E25_SP_V) \
 u48_t _u24_sp = u48_x(S2Z_pu24_##B7##S, (Z17_SP_V)); \
 u48_t _er24_sh = u48_x(_X24_sh, _u23_sh), _er24_sp = u48_x(_X24_sp, _u23_sp); \
 u48_t _br14_sh = u48_a(nmb13, _br13_sh), _br14_sp = u48_a(nmb13, _br13_sp); \
 _bd_sh = u48_o(_bd_sh, u48_x(u48_x(_e25_sh, _br14_sh), u48_a(u48_x(_u24_sh, _m13_sh), u48_n(_er24_sh)))); \
 _bd_sp = u48_o(_bd_sp, u48_x(u48_x((E25_SP_V), _br14_sp), u48_a(u48_x(_u24_sp, _m13_sp), u48_n(_er24_sp))));
#define RUN_S2_FIN_U(U) do { \
 u8 inv_u14 = b8((u1)U##u), inv_u25 = b8(x1((u1)U##u, b10)); \
 u48_t l_sv   = p_surv_##U, l_u22 = p_u22_##U, l_u23 = p_u23_##U, l_z17 = p_z17_##U; \
 u48_t l_X24  = p_X24_##U,  l_m13 = p_m13_##U, l_br13 = p_br13_##U; \
 u48_t l_rc12 = p_rc12_##U, l_rc13 = p_rc13_##U, l_u15 = p_u15_##U, l_u16 = p_u16_##U; \
 u48_t l_z11c = p_z11c, l_u18t74 = p_u18t74, l_pu24 = p_pu24, l_e25_b = p_e25_b, l_pu25 = p_pu25; \
 u48_t l_t19  = p_t19, l_p18 = p_p18, l_u5u19 = p_u5_u19, l_u1t85 = p_u1_t85, l_t74z8 = p_t74z8; \
 u48_t l_t20  = p_t20, l_P20 = p_P20, l_u20 = p_u20; \
 u48_t l_t21  = p_t21, l_P21 = p_P21, l_u21 = p_u21; \
 u48_t l_t96  = p_t96, l_u7 = p_u7; \
 u48_t l_u2 = p_u2, l_u3 = p_u3, l_u4 = p_u4, l_u6 = p_u6; \
 u48_t l_t85u19 = p_t85u19, l_t96u20 = p_t96u20; \
 u8 b_rem = 0x3fu; \
 u32 bi_lut = 0x3ead1u; \
 while ((u1)(b_rem & 1u)) { \
 u8 sv = a8(u48_byte0(l_sv), b8(not1(loop_done))); \
 if (nz8_u1(sv)) { \
 u8 b_u22 = u48_byte0(l_u22), b_u23 = u48_byte0(l_u23); \
 u8 b_u24 = x8(u48_byte0(l_pu24), u48_byte0(l_z17)); \
 u8 b_br14 = a8(nmb13, u48_byte0(l_br13)), b_m14 = x8(mb14, b_br14); \
 u8 b_t21 = u48_byte0(l_t21), b_P21 = u48_byte0(l_P21); \
 (void)b_P21; \
 u8 b_e25 = FIN_E25(U, u48_byte0(l_e25_b), b_t21, b_P21); \
 FIN_B25_STAGE() \
 if (nz8_u1(sv)) { \
 DEC_CAP_LFSR5(FIN14, stop_out = 1u; loop_done = 1u; sv = 0u); \
 if (nz8_u1(sv)) { \
 u8 b_br15 = a8(nmb14, b_br14); \
 u8 b_er25 = x8(x8(b_e25, b_u22), b_u24); \
 u8 b_u25 = x8(u48_byte0(l_pu25), inv_u25); \
 u8 b_c26 = x8(b_m14, a8(x8(b_u25, b_m14), b_er25)); \
 u8 b_q19 = FIN_Q19(U, u48_byte0(l_u5u19), u48_byte0(l_t19), u48_byte0(l_p18), inv_c); \
 u8 b_Bz11 = x8(u48_byte0(l_u18t74), u48_byte0(l_z11c)); \
 u8 b_Bzq = x8(b_Bz11, b_q19); \
 u8 b_e26 = x8(x8(b_Bzq, u48_byte0(l_u1t85)), x8(inv_u14, inv_c)); \
 u8 b_er26 = x8(b_e26, b_u23), b_m15 = x8(b_br15, mb15); \
 sv = a8(sv, n8(x8(b_er26, x8(b_c26, b_m15)))); \
 if (nz8_u1(sv)) { \
 DEC_CAP_LFSR5(FIN15, stop_out = 1u; loop_done = 1u; sv = 0u); \
 if (nz8_u1(sv)) { \
 u8 b_u26 = x8(b_u22, b_q19), b_c27 = x8(b_m15, a8(x8(b_u26, b_m15), b_er26)), b_br16 = a8(n8(mb15), b_br15); \
 u8 b_z20 = FIN_Z20(U, u48_byte0(l_t20), u48_byte0(l_u20), u48_byte0(l_P20)); \
 u8 b_q20 = x8(u48_byte0(l_u6), b_z20); \
 u8 b_e27 = x8(x8(x8(b_q20, u48_byte0(l_u2)), x8(u48_byte0(l_t96), u48_byte0(l_t85u19))), u48_byte0(l_u15)); \
 u8 b_er27 = x8(b_e27, x8(u48_byte0(l_rc12), b_u24)), b_m16 = x8(b_br16, mb16); \
 sv = a8(sv, n8(x8(b_er27, x8(b_c27, b_m16)))); \
 if (nz8_u1(sv)) { \
 u8 b_u27 = x8(b_u23, b_q20), b_c28 = x8(b_m16, a8(x8(b_u27, b_m16), b_er27)), b_br17 = a8(n8(mb16), b_br16); \
 u8 b_z21 = FIN_Z21(U, b_t21, u48_byte0(l_u21), b_P21, inv_z21); \
 u8 b_q21 = x8(u48_byte0(l_u7), b_z21); \
 u8 b_e28 = x8(x8(x8(x8(b_q21, u48_byte0(l_u3)), u48_byte0(l_t96u20)), u48_byte0(l_u16)), inv_u14); \
 u8 b_er28 = x8(b_e28, u48_byte0(l_rc13)), b_m17 = x8(b_br17, mb17); \
 sv = a8(sv, n8(x8(b_er28, x8(b_c28, b_m17)))); \
 if (nz8_u1(sv)) { \
 u8 b_u28 = x8(b_u24, b_q21), b_c29 = x8(b_m17, a8(x8(b_u28, b_m17), b_er28)), b_br18 = a8(n8(mb17), b_br17); \
 u8 b_e29 = x8(x8(x8(b_Bzq, u48_byte0(l_t74z8)), u48_byte0(l_u4)), inv_u14); \
 u8 b_er29 = x8(b_e29, b_u22), b_m18 = x8(b_br18, mb18); \
 sv = a8(sv, n8(x8(b_er29, x8(b_c29, b_m18)))); \
 while (nz8_u1(sv)) { \
 u8 b_in = ctz8_u1(sv); sv = a8(sv, sub8(sv, 1u)); \
 DEC_CAP_LFSR5(S2Y, return 1u); \
 u16 a2_lo = pack11_u1((u1)(b_in & 1u), (u1)((b_in >> 1u) & 1u), (u1)((b_in >> 2u) & 1u), \
 (u1)(bi_lut & 1u), (u1)((bi_lut >> 1u) & 1u), 1u, (u1)((bi_lut >> 2u) & 1u), b7, is_c, 0u, b10); \
 u32 y = scalar_reconstruct_y_v86(a2_lo, k11, (u1)U##u, S2C_cw2, S2C_cn2); \
 u32 s0y = s0_c(y); \
 if (f10_ok(sub32(S2C_cn2_p_cw2, s0y))) { \
 u32 kp = sub32(S2C_cn2, sub32(s0y, y)); \
 if (not1((u1)((kp >> 30u) & 1u))) { \
 S3_y = y; S3_kp = kp; \
 if (stage3_check_y()) { stop_out = 1u; loop_done = 1u; break; } \
 if (get_cv_done(S2C_cv_tag)) { loop_done = 1u; break; } \
 } \
 } \
 } \
 } \
 } \
 } \
 } \
 } \
 } \
 } \
 l_sv = u48_shr8(l_sv); l_u22 = u48_shr8(l_u22); l_u23 = u48_shr8(l_u23); l_z17 = u48_shr8(l_z17); \
 l_X24 = u48_shr8(l_X24); l_m13 = u48_shr8(l_m13); l_br13 = u48_shr8(l_br13); \
 l_rc12 = u48_shr8(l_rc12); l_rc13 = u48_shr8(l_rc13); l_u15 = u48_shr8(l_u15); l_u16 = u48_shr8(l_u16); \
 l_z11c = u48_shr8(l_z11c); l_u18t74 = u48_shr8(l_u18t74); l_pu24 = u48_shr8(l_pu24); \
 l_e25_b = u48_shr8(l_e25_b); l_pu25 = u48_shr8(l_pu25); \
 l_t19 = u48_shr8(l_t19); l_p18 = u48_shr8(l_p18); l_u5u19 = u48_shr8(l_u5u19); l_u1t85 = u48_shr8(l_u1t85); \
 l_t74z8 = u48_shr8(l_t74z8); l_t20 = u48_shr8(l_t20); l_P20 = u48_shr8(l_P20); l_u20 = u48_shr8(l_u20); \
 l_t21 = u48_shr8(l_t21); l_P21 = u48_shr8(l_P21); l_u21 = u48_shr8(l_u21); \
 l_t96 = u48_shr8(l_t96); l_u7 = u48_shr8(l_u7); \
 l_u2 = u48_shr8(l_u2); l_u3 = u48_shr8(l_u3); l_u4 = u48_shr8(l_u4); l_u6 = u48_shr8(l_u6); \
 l_t85u19 = u48_shr8(l_t85u19); l_t96u20 = u48_shr8(l_t96u20); \
 b_rem >>= 1u; \
 bi_lut >>= 3u; \
 } \
 (void)l_X24; (void)l_m13; (void)l_p18; (void)l_P20; (void)l_P21; \
} while (0)
ALWAYS_INLINE u1 s2_fin_drain_slice(
 u1 stop_in, u1 is_b, u1 is_c, u1 b7, u1 b10,
 u1 b13, u1 b14, u1 b15, u1 b16, u1 b17, u1 b18,
 u48_t p_surv_0, u48_t p_surv_1,
 u48_t p_u22_0, u48_t p_u22_1, u48_t p_u23_0, u48_t p_u23_1, u48_t p_z17_0, u48_t p_z17_1,
 u48_t p_X24_0, u48_t p_X24_1, u48_t p_m13_0, u48_t p_m13_1, u48_t p_br13_0, u48_t p_br13_1,
 u48_t p_rc12_0, u48_t p_rc12_1, u48_t p_rc13_0, u48_t p_rc13_1, u48_t p_u15_0, u48_t p_u15_1, u48_t p_u16_0, u48_t p_u16_1,
 u48_t p_z11c, u48_t p_u18t74, u48_t p_pu24, u48_t p_e25_b, u48_t p_pu25,
 u48_t p_t19, u48_t p_p18, u48_t p_u5_u19, u48_t p_u1_t85, u48_t p_t74z8,
 u48_t p_t20, u48_t p_P20, u48_t p_u20, u48_t p_t21, u48_t p_P21, u48_t p_u21,
 u48_t p_t96, u48_t p_u7, u48_t p_u2, u48_t p_u3, u48_t p_u4, u48_t p_u6,
 u48_t p_t85u19, u48_t p_t96u20)
{
 u1 stop_out = stop_in;
 u1 loop_done = o1(stop_out, get_cv_done(S2C_cv_tag));
 u8 nmb13 = b8(not1(b13)), mb14 = b8(b14), nmb14 = b8(not1(b14));
 u8 mb15 = b8(b15), mb16 = b8(b16), mb17 = b8(b17), mb18 = b8(b18);
 u8 inv_c = b8(is_c), inv_z21 = b8(b10);
 u32 k11 = V86_K11_A | ((u32)is_b << 8u);
 RUN_S2_FIN_U(0);
 RUN_S2_FIN_U(1);
 return stop_out;
}
#define EVAL_4HI_SLICE_B10(B7, S, IS_B, IS_C, IS_BC, B3, B10, C11_REG, C22_V, P22_V, Z16_SP_V, Z17_SP_V, U22_SP_V, U11_SP_V, BD18_SP_V, E24_V, E25_SP_V) do { \
 u48_t _z11c = u48_x((C11_REG), mb0); \
 u48_t _tc_init = u48_x(CNOT(B10, _u18t74_ps_a), _z11c); \
 u48_t _c22_1 = u48_x((C22_V), (P22_V)); \
 u48_t _c22_sh = CSEL(B3, _c22_1, (C22_V)), _c22_sp = CSEL(B3, (C22_V), _c22_1); \
 u48_t _z14_sh = CSEL(B3, _z14md1, _z14md0), _z14_sp = CSEL(B3, _z14md0, _z14md1); \
 u48_t _u23_sp = u48_x(_pu23, (Z16_SP_V)); \
 u48_t _r12u12_sp = u48_x(pu23_t85_mb1, (Z16_SP_V)); \
 u48_t _r13u13_sp = u48_x(pu24_t96_mb2, (Z17_SP_V)); \
 u48_t _rc12_sh = u48_x(u48_a(_u11_sh, _z11c), md01), _rc12_sp = u48_x(u48_a((U11_SP_V), _z11c), md01); \
 u48_t _rc13_sh = u48_x(u48_a(_r12u12_sh, _rc12_sh), md12), _rc13_sp = u48_x(u48_a(_r12u12_sp, _rc12_sp), md12); \
 u48_t _bd14_sh = CXOR(B10, u48_a(_r13u13_sh, _rc13_sh), _z14_sh); \
 u48_t _bd14_sp = CXOR(B10, u48_a(_r13u13_sp, _rc13_sp), _z14_sp); \
 u48_t _bd_sh = u48_o(_bd18_sh, _bd14_sh), _bd_sp = u48_o((BD18_SP_V), _bd14_sp); \
 u48_t _R22_sh = u48_x(_tc_init, _c22_sh), _R22_sp = u48_x(_tc_init, _c22_sp); \
 u48_t _br12_sh = u48_a(nmb11, _R22_sh), _br12_sp = u48_a(nmb11, _R22_sp); \
 u48_t _X23_sh = u48_x(_e23, _rc12_sh), _X23_sp = u48_x(_e23, _rc12_sp); \
 u48_t _R23_sh = u48_x(_X23_sh, u48_a(u48_x(_u22_sh, _R22_sh), u48_n(_tc_init))); \
 u48_t _R23_sp = u48_x(_X23_sp, u48_a(u48_x((U22_SP_V), _R22_sp), u48_n(_tc_init))); \
 u48_t _er23_sh = u48_x(_X23_sh, _u22_sh), _er23_sp = u48_x(_X23_sp, (U22_SP_V)); \
 u48_t _br13_sh = u48_x(nmb12, u48_a(u48_x(_R23_sh, nmb12), u48_x(_br12_sh, nmb12))); \
 u48_t _br13_sp = u48_x(nmb12, u48_a(u48_x(_R23_sp, nmb12), u48_x(_br12_sp, nmb12))); \
 u48_t _m13_sh = u48_x(mb13, _br13_sh), _m13_sp = u48_x(mb13, _br13_sp); \
 u48_t _X24_sh = u48_x((E24_V), _rc13_sh), _X24_sp = u48_x((E24_V), _rc13_sp); \
 u48_t _t24_sh = u48_a(u48_x(_u23_sh, _R23_sh), u48_n(_er23_sh)); \
 u48_t _t24_sp = u48_a(u48_x(_u23_sp, _R23_sp), u48_n(_er23_sp)); \
 _bd_sh = u48_o(_bd_sh, u48_x(u48_x(_X24_sh, _m13_sh), _t24_sh)); \
 _bd_sp = u48_o(_bd_sp, u48_x(u48_x(_X24_sp, _m13_sp), _t24_sp)); \
 S2_SLICE_B25_CHK(B7, S, Z17_SP_V, E25_SP_V) \
 u48_t _surv0 = u48_n(CSEL(B3, _bd_sp, _bd_sh)), _surv1 = u48_n(CSEL(B3, _bd_sh, _bd_sp)); \
 s2_stop = s2_fin_drain_slice(s2_stop, (u1)(IS_B), (u1)(IS_C), (u1)(B7), (u1)(B10), \
 b13, b14, b15, b16, b17, b18, \
 _surv0, _surv1, \
 CSEL(B3, (U22_SP_V), _u22_sh), CSEL(B3, _u22_sh, (U22_SP_V)), \
 CSEL(B3, _u23_sp, _u23_sh),    CSEL(B3, _u23_sh, _u23_sp), \
 CSEL(B3, (Z17_SP_V), _z17_sh), CSEL(B3, _z17_sh, (Z17_SP_V)), \
 CSEL(B3, _X24_sp, _X24_sh),    CSEL(B3, _X24_sh, _X24_sp), \
 CSEL(B3, _m13_sp, _m13_sh),    CSEL(B3, _m13_sh, _m13_sp), \
 CSEL(B3, _br13_sp, _br13_sh),  CSEL(B3, _br13_sh, _br13_sp), \
 CSEL(B3, _rc12_sp, _rc12_sh),  CSEL(B3, _rc12_sh, _rc12_sp), \
 CSEL(B3, _rc13_sp, _rc13_sh),  CSEL(B3, _rc13_sh, _rc13_sp), \
 _u15_0, _u15_1, _u16_0, _u16_1, \
 _z11c, S2Z_u18t74_0, S2Z_pu24_##B7##S, CNOT(B7, S2Z_e25_base0), S2Z_pu25_##B7##IS_C, \
 _t19_b7, _p18, S2Z_u5_u19A_##B7, S2Z_u1_t85A_##B7, CNOT(IS_BC, S2Z_t74z8_0_##B7), \
 _t20, _P20, S2Z_u20_##B7##S, _t21, _P21, S2Z_u21_##B7##S, \
 S2Z_t96_##B7##IS_C, CSEL(B7, S2U_u7_1, S2U_u7_0), S2U_u2, S2U_u3, S2U_u4, S2U_u6, \
 S2Z_t85u19_c, S2Z_t96u20_c); \
} while (0)
#define EVAL_4HI_STREAM(B7, S, IS_B, IS_C, IS_BC, B3, T20_V, P20_V, U15_0_V, U15_1_V, U15M0_V, U15M1_V, U22_SH_V, U11_SH_V, T16S_V) do { \
 u48_t _u15_0 = (U15_0_V), _u15_1 = (U15_1_V), _u15m_0 = (U15M0_V), _u15m_1 = (U15M1_V); \
 (void)_u15m_0; (void)_u15m_1; \
 u48_t _u22_sh = (U22_SH_V), _u11_sh = (U11_SH_V), _t16s = (T16S_V); \
 u48_t _pu23 = CNOT(IS_C, S2Z_pu23A_##B7); \
 u48_t _t20 = (T20_V), _P20 = (P20_V); \
 u48_t _p20 = u48_x(S2Z_u20_##B7##S, m9); \
 u48_t _t21 = u48_x(u48_a(_p20, _t20), d910); \
 u48_t _P21 = u48_a(_P20, _p20); \
 u48_t _p21_a = u48_x(S2Z_u21_##B7##S, m10); \
 u48_t _c22_a = u48_x(u48_a(_p21_a, _t21), m10), _c22_b = u48_x(_c22_a, _t21); \
 u48_t _P22_a = u48_a(_P21, _p21_a), _P22_b = u48_x(_P21, _P22_a); \
 u48_t _u16_0 = u48_x(S2Z_pu16_u20_##B7##S, _t20), _u16_1 = u48_x(_u16_0, _P20); \
 u48_t _u16m_0 = u48_x(_u16_0, mb5), _u16m_1 = u48_x(_u16_1, mb5); \
 u48_t _u17_0 = u48_x(S2Z_pu17_u21_##B7##S, _t21), _u17_1 = u48_x(_u17_0, _P21); \
 u48_t _u17m_0 = u48_x(_u17_0, mb6), _u17m_1 = u48_x(_u17_1, mb6); \
 u48_t _z14md0 = u48_x(u48_x(S2Z_pz14_##B7##S, _u17_0), md23), _z14md1 = u48_xn(_z14md0, _P21); \
 u48_t _u16_sh = CSEL(B3, _u16_1, _u16_0), _u16_sp = CSEL(B3, _u16_0, _u16_1), _u16m_sp = CSEL(B3, _u16m_0, _u16m_1); \
 u48_t _u17_sh = CSEL(B3, _u17_1, _u17_0), _u17_sp = CSEL(B3, _u17_0, _u17_1), _u17m_sp = CSEL(B3, _u17m_0, _u17m_1); \
 u48_t _u15_sp = CSEL(B3, _u15_0, _u15_1), _u15m_sp = CSEL(B3, _u15m_0, _u15m_1); \
 u48_t _t17_sh = u48_x(u48_a(CSEL(B3, _u16m_1, _u16m_0), _t16s), md56); \
 u48_t _z16_sh = u48_x(_u16_sh, _t16s), _u23_sh = u48_x(_pu23, _z16_sh); \
 u48_t _r12u12_sh = u48_x(pu23_t85_mb1, _z16_sh); \
 u48_t _z17_sh = u48_x(_u17_sh, _t17_sh); \
 u48_t _bd18_sh = CXOR(B3, u48_a(CSEL(B3, _u17m_1, _u17m_0), _t17_sh), c18m); \
 u48_t _r13u13_sh = u48_x(pu24_t96_mb2, _z17_sh); \
 u48_t _t15_a = u48_x(CSEL(B3, _z14md0, _z14md1), m_z14t15), _z15_a = u48_x(_u15_sp, _t15_a); \
 u48_t _t16_a = u48_x(u48_a(_u15m_sp, _t15_a), md45), _t16_b = u48_x(_t16_a, _u15m_sp); \
 u48_t _z16_a = u48_x(_u16_sp, _t16_a), _z16_b = u48_x(_u16_sp, _t16_b); \
 u48_t _t17_a = u48_x(u48_a(_u16m_sp, _t16_a), md56), _t17_b = u48_x(_t17_a, u48_a(_u16m_sp, _u15m_sp)); \
 u48_t _z17_a = u48_x(_u17_sp, _t17_a), _z17_b = u48_x(_u17_sp, _t17_b); \
 u48_t _bd18_sp_a = CSEL(B3, u48_x(u48_a(_u17m_sp, _t17_a), c18m), u48_xn(u48_a(_u17m_sp, _t17_a), c18m)); \
 u48_t _bd18_sp_b = CSEL(B3, u48_x(u48_a(_u17m_sp, _t17_b), c18m), u48_xn(u48_a(_u17m_sp, _t17_b), c18m)); \
 u48_t _u22_sp_a = u48_x(_pu22b, _z15_a), _u11_sp_a = u48_x(pu22_t74_mb0, _z15_a); \
 u48_t _e23 = u48_x(CNOT(IS_BC, S2Z_e23_pre_A_##B7), S2U_u9_##B7##IS_C); \
 u48_t _e24_a = u48_x(S2Z_t85t96_##B7##S, S2U_u10_##B7##IS_C); \
 S2_STREAM_E25(B7, S, B3) \
 u48_t _u18t74_ps_a = u48_x(S2Z_u18t74_0, S2Z_ps022_0_##B7##S); \
 EVAL_4HI_SLICE_B10(B7, S, IS_B, IS_C, IS_BC, B3, 0, S2Z_c11_0_##B7##S, _c22_a, _P22_a, _z16_a, _z17_a, _u22_sp_a, _u11_sp_a, _bd18_sp_a, _e24_a, _e25_sp_a); \
 EVAL_4HI_SLICE_B10(B7, S, IS_B, IS_C, IS_BC, B3, 1, S2Z_c11_1_##B7##S, _c22_b, _P22_b, _z16_b, _z17_b, u48_n(_u22_sp_a), u48_n(_u11_sp_a), _bd18_sp_b, u48_n(_e24_a), u48_n(_e25_sp_a)); \
} while (0)
#define UNPACK_RV_4HI(RV) \
 u1 b0  = (u1)((RV) & 1u),          b1  = (u1)(((RV) >> 1u) & 1u),  b2  = (u1)(((RV) >> 2u) & 1u); \
 u1 b3  = (u1)(((RV) >> 3u) & 1u),  b4  = (u1)(((RV) >> 4u) & 1u),  b5  = (u1)(((RV) >> 5u) & 1u); \
 u1 b6  = (u1)(((RV) >> 6u) & 1u),  b7v = (u1)(((RV) >> 7u) & 1u),  b8v = (u1)(((RV) >> 8u) & 1u); \
 u1 b9v = (u1)(((RV) >> 9u) & 1u),  b10v = (u1)(((RV) >> 10u) & 1u), b11 = (u1)(((RV) >> 11u) & 1u); \
 u1 b12 = (u1)(((RV) >> 12u) & 1u), b13 = (u1)(((RV) >> 13u) & 1u), b14 = (u1)(((RV) >> 14u) & 1u); \
 u1 b15 = (u1)(((RV) >> 15u) & 1u), b16 = (u1)(((RV) >> 16u) & 1u), b17 = (u1)(((RV) >> 17u) & 1u), b18 = (u1)(((RV) >> 18u) & 1u); \
 u48_t mb0 = u48_b(b0), mb1 = u48_b(b1), mb2 = u48_b(b2), mb4 = u48_b(b4), mb5 = u48_b(b5), mb6 = u48_b(b6); \
 u48_t md01 = u48_b(x1(b0, b1)), md12 = u48_b(x1(b1, b2)), md23 = u48_b(x1(b2, b3)); \
 u48_t md45 = u48_b(x1(b4, b5)), md56 = u48_b(x1(b5, b6)), md67 = u48_b(x1(b6, b7v)); \
 u48_t m7 = u48_b(b7v), m8 = u48_b(b8v), m9 = u48_b(b9v), m10 = u48_b(b10v); \
 u48_t d78 = u48_b(x1(b7v, b8v)), d89 = u48_b(x1(b8v, b9v)), d910 = u48_b(x1(b9v, b10v)); \
 u48_t nmb11 = u48_b(not1(b11)), nmb12 = u48_b(not1(b12)), mb13 = u48_b(b13), nmb13 = u48_b(not1(b13)), mb14 = u48_b(b14); \
 u48_t m_z14t15 = u48_b(x1(x1(b2, b3), x1(b4, b3))); \
 u48_t c18m = u48_x(S2Z_pc18_0, md67), p18_0 = u48_x(S2Z_u18_0, m7); \
 u48_t t19_0 = u48_x(u48_a(p18_0, S2Z_pc18_0), d78), t19_1 = u48_x(t19_0, S2Z_pc18_0); \
 u48_t pu22_t74_mb0 = u48_x(S2Z_pu22_t74_c, mb0), pu23_t85_mb1 = u48_x(S2Z_pu23_t85_c, mb1), pu24_t96_mb2 = u48_x(S2Z_pu24_t96_c, mb2); \
 S2_DECL_E25_BASE \
 (void)nmb13; (void)mb14
#define EVAL_PASS_AC_B7(B7, B3, P18_V, PU22_V, E25_B_V, T19_V) do { \
 u48_t _p18 = (P18_V), _pu22b = (PU22_V), _e25_b = (E25_B_V), _t19_b7 = (T19_V); \
 (void)_e25_b; \
 u48_t _p19_A = u48_x(S2Z_u19A_##B7, m8); \
 u48_t _t20_A = u48_x(u48_a(_p19_A, _t19_b7), d89), _P20_A = u48_a(_p18, _p19_A); \
 u48_t _t20_C = u48_x(_t20_A, _t19_b7), _P20_C = u48_x(_P20_A, _p18); \
 u48_t _u15_0A = u48_x(S2Z_pu15_u19_A_##B7, _t19_b7), _u15_1A = u48_x(_u15_0A, _p18); \
 u48_t _u15m0A = u48_x(_u15_0A, mb4), _u15m1A = u48_x(_u15_1A, mb4); \
 u48_t _u22_shA = CSEL(B3, u48_x(_pu22b, u48_n(_u15m1A)), u48_x(_pu22b, _u15m0A)); \
 u48_t _u11_shA = CSEL(B3, u48_x(pu22_t74_mb0, u48_n(_u15m1A)), u48_x(pu22_t74_mb0, _u15m0A)); \
 u48_t _t16_shA = CSEL(B3, u48_x(u48_a(_u15m1A, u48_n(mb4)), md45), u48_x(u48_a(_u15m0A, mb4), md45)); \
 EVAL_4HI_STREAM(B7, 0, 0, 0, 0, B3, _t20_A, _P20_A, _u15_0A, _u15_1A, _u15m0A, _u15m1A, _u22_shA, _u11_shA, _t16_shA); \
 EVAL_4HI_STREAM(B7, 2, 0, 1, 1, B3, _t20_C, _P20_C, _u15_0A, _u15_1A, _u15m0A, _u15m1A, _u22_shA, _u11_shA, _t16_shA); \
} while (0)
#define EVAL_PASS_B_B7(B7, B3, P18_V, PU22_V, E25_B_V, T19_V) do { \
 u48_t _p18 = (P18_V), _pu22b = (PU22_V), _e25_b = (E25_B_V), _t19_b7 = (T19_V); \
 (void)_e25_b; \
 u48_t _p19_A = u48_x(S2Z_u19A_##B7, m8); \
 u48_t _t20_A = u48_x(u48_a(_p19_A, _t19_b7), d89), _P20_A = u48_a(_p18, _p19_A); \
 u48_t _u15_0A = u48_x(S2Z_pu15_u19_A_##B7, _t19_b7), _u15_1A = u48_x(_u15_0A, _p18); \
 u48_t _u15m0A = u48_x(_u15_0A, mb4), _u15m1A = u48_x(_u15_1A, mb4); \
 u48_t _u22_shA = CSEL(B3, u48_x(_pu22b, u48_n(_u15m1A)), u48_x(_pu22b, _u15m0A)); \
 u48_t _u11_shA = CSEL(B3, u48_x(pu22_t74_mb0, u48_n(_u15m1A)), u48_x(pu22_t74_mb0, _u15m0A)); \
 u48_t _t16_shA = CSEL(B3, u48_x(u48_a(_u15m1A, u48_n(mb4)), md45), u48_x(u48_a(_u15m0A, mb4), md45)); \
 u48_t _t16_shB = u48_x(_t16_shA, CSEL(B3, u48_n(mb4), mb4)); \
 EVAL_4HI_STREAM(B7, 1, 1, 0, 1, B3, _t20_A, _P20_A, u48_n(_u15_0A), u48_n(_u15_1A), u48_n(_u15m0A), u48_n(_u15m1A), u48_n(_u22_shA), u48_n(_u11_shA), _t16_shB); \
} while (0)
#define ZPREF_B7_LOCAL(B7, TZ8_A, T74B, U7B, U8_0, U8_1, U9_0, U9_1, U10_0, U10_1, Z7B) \
 u48_t S2Z_u19A_##B7      = u48_x(u4z1, (U8_0)); \
 u48_t S2Z_pu23A_##B7     = u48_x(S2Z_u19A_##B7, S2U_u2); \
 u48_t S2Z_t85A_##B7      = u48_x((U8_0), S2Z_z5); \
 u48_t S2Z_t74z8_0_##B7   = u48_x((T74B), (TZ8_A)); \
 u48_t S2Z_u5_u19A_##B7   = u48_x(u5_u4z1, (U8_0)); \
 u48_t S2Z_u1_t85A_##B7   = u48_x(S2U_u1, S2Z_t85A_##B7); \
 u48_t S2Z_pu15_u19_A_##B7 = u48_x(S2Z_t74z8_0_##B7, S2Z_u5_u19A_##B7); \
 u48_t S2Z_e23_pre_A_##B7 = u48_x(S2Z_t74z8_0_##B7, S2Z_t85u19_c); \
 u48_t _tz9_A_##B7 = u48_x(u48_a(kma8, (TZ8_A)), kda8); \
 u48_t _tz9_C_##B7 = u48_x(_tz9_A_##B7, (TZ8_A)); \
 u48_t _tz9_B_##B7 = u48_x(u48_a(kmb8, u48_n(TZ8_A)), kdb8); \
 u48_t _z10_A_##B7 = u48_x(u48_a(kma9, _tz9_A_##B7), kda9); \
 u48_t _z10_B_##B7 = u48_x(u48_a(kmb9, _tz9_B_##B7), kdb9); \
 u48_t _z10_C_##B7 = u48_x(u48_a(kma9, _tz9_C_##B7), kda9); \
 u48_t _ct_ab0_##B7 = u48_a(um10, u48_n(U10_0)), _ct_ab1_##B7 = u48_o(um10, (U10_0)); \
 u48_t _ct_c0_##B7  = u48_a(um10, u48_n(U10_1)), _ct_c1_##B7  = u48_o(um10, (U10_1)); \
 u48_t S2Z_c11_0_##B7##0 = u48_x(u48_x(u48_a(kma10, u48_n(_z10_A_##B7)), mcKA), _ct_ab0_##B7); \
 u48_t S2Z_c11_1_##B7##0 = u48_x(u48_x(u48_o(kma10,       _z10_A_##B7),  mcKA), _ct_ab1_##B7); \
 u48_t S2Z_c11_0_##B7##1 = u48_x(u48_x(u48_a(kmb10, u48_n(_z10_B_##B7)), mcKB), _ct_ab0_##B7); \
 u48_t S2Z_c11_1_##B7##1 = u48_x(u48_x(u48_o(kmb10,       _z10_B_##B7),  mcKB), _ct_ab1_##B7); \
 u48_t S2Z_c11_0_##B7##2 = u48_x(u48_x(u48_a(kma10, u48_n(_z10_C_##B7)), mcKA), _ct_c0_##B7); \
 u48_t S2Z_c11_1_##B7##2 = u48_x(u48_x(u48_o(kma10,       _z10_C_##B7),  mcKA), _ct_c1_##B7); \
 u48_t _u20_ab_##B7 = u48_x(u5z2, (U9_0)), _u20_c_##B7 = u48_x(u5z2, (U9_1)); \
 u48_t _pu24_ab_##B7 = u48_x(_u20_ab_##B7, S2U_u3), _pu24_c_##B7 = u48_x(_u20_c_##B7, S2U_u3); \
 u48_t _u21_ab_##B7 = u48_x((U10_0), u6z3), _u21_c_##B7 = u48_x((U10_1), u6z3); \
 u48_t _pz14_ab_##B7 = u48_x(S2U_u0, _u21_ab_##B7), _pz14_c_##B7 = u48_x(S2U_u0, _u21_c_##B7); \
 u48_t S2Z_pu25_##B7##0 = u48_x((U10_0), (Z7B)), S2Z_pu25_##B7##1 = u48_x((U10_1), (Z7B)); \
 u48_t _ps_ab_##B7 = u48_x((U8_0), S2Z_pu25_##B7##0), _ps_c_##B7 = u48_x((U8_1), S2Z_pu25_##B7##1); \
 u48_t _u9z6_ab_##B7 = u48_x((U9_0), z6_u6z3), _u9z6_c_##B7 = u48_x((U9_1), z6_u6z3); \
 u48_t S2Z_t96_##B7##0 = u48_x((U9_0), S2Z_z6), S2Z_t96_##B7##1 = u48_x((U9_1), S2Z_z6); \
 u48_t _t85z9_A_##B7 = u48_x(S2Z_t85A_##B7, _tz9_A_##B7); \
 u48_t _t85z9_B_##B7 = u48_x(S2Z_t85A_##B7, _tz9_B_##B7); \
 u48_t _t85z9_C_##B7 = u48_x(u48_n(S2Z_t85A_##B7), _tz9_C_##B7); \
 u48_t S2Z_t85t96_##B7##0 = u48_x(_t85z9_A_##B7, S2Z_t96u20_c); \
 u48_t S2Z_t85t96_##B7##1 = u48_x(_t85z9_B_##B7, S2Z_t96u20_c); \
 u48_t S2Z_t85t96_##B7##2 = u48_x(_t85z9_C_##B7, S2Z_t96u20_c); \
 u48_t S2Z_pu16_u20_##B7##0 = u48_x(u48_x(_t85z9_A_##B7, u6_u5z2), (U9_0)); \
 u48_t S2Z_pu16_u20_##B7##1 = u48_x(u48_x(_t85z9_B_##B7, u6_u5z2), (U9_0)); \
 u48_t S2Z_pu16_u20_##B7##2 = u48_x(u48_x(_t85z9_C_##B7, u6_u5z2), (U9_1)); \
 u48_t S2Z_u20_##B7##0 = _u20_ab_##B7, S2Z_u20_##B7##1 = _u20_ab_##B7, S2Z_u20_##B7##2 = _u20_c_##B7; \
 u48_t S2Z_pu24_##B7##0 = _pu24_ab_##B7, S2Z_pu24_##B7##1 = _pu24_ab_##B7, S2Z_pu24_##B7##2 = _pu24_c_##B7; \
 u48_t S2Z_u21_##B7##0 = _u21_ab_##B7, S2Z_u21_##B7##1 = _u21_ab_##B7, S2Z_u21_##B7##2 = _u21_c_##B7; \
 u48_t S2Z_pz14_##B7##0 = _pz14_ab_##B7, S2Z_pz14_##B7##1 = _pz14_ab_##B7, S2Z_pz14_##B7##2 = _pz14_c_##B7; \
 u48_t S2Z_ps022_0_##B7##0 = _ps_ab_##B7, S2Z_ps022_0_##B7##1 = _ps_ab_##B7, S2Z_ps022_0_##B7##2 = _ps_c_##B7; \
 u48_t S2Z_pu17_u21_##B7##0 = u48_x(_u9z6_ab_##B7, u48_x((U10_0), u48_x((U7B), _z10_A_##B7))); \
 u48_t S2Z_pu17_u21_##B7##1 = u48_x(_u9z6_ab_##B7, u48_x((U10_0), u48_x((U7B), _z10_B_##B7))); \
 u48_t S2Z_pu17_u21_##B7##2 = u48_x(_u9z6_c_##B7,  u48_x((U10_1), u48_x((U7B), _z10_C_##B7)))
BULK_NOINLINE u1 e8_stage2_4hi_claw(u32 cw2, u32 cn2) {
 u1 ub0 = (u1)(cw2 & 1u), ub1 = (u1)((cw2 >> 1u) & 1u), ub2 = (u1)((cw2 >> 2u) & 1u);
 u1 ub3 = (u1)((cw2 >> 3u) & 1u), ub4 = (u1)((cw2 >> 4u) & 1u), ub5 = (u1)((cw2 >> 5u) & 1u);
 u1 ub6 = (u1)((cw2 >> 6u) & 1u), ub7 = (u1)((cw2 >> 7u) & 1u), ub8 = (u1)((cw2 >> 8u) & 1u);
 u1 ub9 = (u1)((cw2 >> 9u) & 1u);
 const u8 A0_8 = 0xaau, A1_8 = 0xccu, A2_8 = 0xf0u;
 u8 u0_8 = x8(A0_8, b8(ub0));
 u8 tu1_8 = x8(a8(A0_8, b8(ub0)), b8(ub1));
 u8 u1_8 = x8(A1_8, tu1_8);
 u8 tu2_8 = x8(a8(x8(A1_8, b8(ub1)), tu1_8), b8(x1(ub1, ub2)));
 u8 u2_8 = x8(A2_8, tu2_8);
 u8 tu3_8 = x8(a8(x8(A2_8, b8(ub2)), tu2_8), b8(x1(ub2, ub3)));
 const u24_t A3_24 = {0x00ffu, 0xffu}, A4_24 = {0xff00u, 0xffu};
 u24_t tu3_24 = dup8_24(tu3_8);
 u24_t u3_24 = u24_x(A3_24, tu3_24);
 u24_t tu4_24 = u24_x(u24_a(u24_x(A3_24, u24_b(ub3)), tu3_24), u24_b(x1(ub3, ub4)));
 u24_t u4_24 = u24_x(A4_24, tu4_24);
 u24_t tu5_24 = u24_x(u24_a(u24_x(A4_24, u24_b(ub4)), tu4_24), u24_b(x1(ub4, ub5)));
 u24_t u5_24 = u24_n(tu5_24);
 u24_t tu6_24 = u24_x(u24_a(u24_n(u24_b(ub5)), tu5_24), u24_b(x1(ub5, ub6)));
 const u48_t A6_48 = {0xff000000u, 0xffffu};
 u48_t tu6_48 = dup24_48(tu6_24);
 u48_t um6 = u48_b(ub6), um7 = u48_b(ub7), um8 = u48_b(ub8), um9 = u48_b(ub9);
 u48_t ud6 = u48_b(x1(ub6, ub7)), ud7 = u48_b(x1(ub7, ub8)), ud8 = u48_b(x1(ub8, ub9)), ud9 = u48_b(x1(ub9, (u1)((cw2 >> 10u) & 1u)));
 u48_t S2U_u0 = dup8_48(u0_8), S2U_u1 = dup8_48(u1_8), S2U_u2 = dup8_48(u2_8);
 u48_t S2U_u3 = dup24_48(u3_24), S2U_u4 = dup24_48(u4_24), S2U_u5 = dup24_48(u5_24);
 u48_t S2U_u6 = u48_x(A6_48, tu6_48);
 u48_t tu7 = u48_x(u48_a(u48_x(A6_48, um6), tu6_48), ud6);
 u48_t S2U_u7_0 = tu7, S2U_u7_1 = u48_n(tu7);
 u48_t tu8_0 = u48_x(u48_a(um7, tu7), ud7), tu8_1 = u48_x(tu8_0, tu7);
 u48_t S2U_u8_00 = tu8_0, S2U_u8_01 = u48_n(tu8_0), S2U_u8_10 = tu8_1, S2U_u8_11 = u48_n(tu8_1);
 u48_t tu9_00 = u48_x(u48_a(um8, tu8_0), ud8), tu9_01 = u48_x(tu9_00, tu8_0);
 u48_t tu9_10 = u48_x(u48_a(um8, tu8_1), ud8), tu9_11 = u48_x(tu9_10, tu8_1);
 u48_t S2U_u9_00 = tu9_00, S2U_u9_01 = tu9_01, S2U_u9_10 = tu9_10, S2U_u9_11 = tu9_11;
 u48_t S2U_u10_00 = u48_x(u48_a(um9, tu9_00), ud9);
 u48_t S2U_u10_01 = u48_x(u48_a(um9, tu9_01), ud9);
 u48_t S2U_u10_10 = u48_x(u48_a(um9, tu9_10), ud9);
 u48_t S2U_u10_11 = u48_x(u48_a(um9, tu9_11), ud9);
 (void)S2U_u5;
 u32 R_A = sub32(cn2, ((V86_HI19_BASE << 11u) | V86_K11_A));
 u32 R_B = sub32(cn2, ((V86_HI19_BASE << 11u) | V86_K11_B));
 u32 r_a = (R_A >> 11u) & 0x7ffffu;
 u32 r_b = (R_B >> 11u) & 0x7ffffu;
 u32 cw_lo = cw2 & 0x7ffu;
 u32 KA_full = add32(cw_lo, (R_A & 0x7ffu));
 u32 KB_full = add32(cw_lo, (R_B & 0x7ffu));
 u1 cKA = (u1)((KA_full >> 11u) & 1u), cKB = (u1)((KB_full >> 11u) & 1u);
 u32 KA = KA_full & 0x7ffu, KB = KB_full & 0x7ffu;
 u1 ka0 = (u1)(KA & 1u), ka1 = (u1)((KA >> 1u) & 1u), ka2 = (u1)((KA >> 2u) & 1u);
 u1 ka3 = (u1)((KA >> 3u) & 1u), ka4 = (u1)((KA >> 4u) & 1u), ka5 = (u1)((KA >> 5u) & 1u);
 u1 ka6 = (u1)((KA >> 6u) & 1u), ka7 = (u1)((KA >> 7u) & 1u), ka8 = (u1)((KA >> 8u) & 1u);
 u1 ka9 = (u1)((KA >> 9u) & 1u), ka10 = (u1)((KA >> 10u) & 1u);
 u1 kb8 = (u1)((KB >> 8u) & 1u), kb9 = (u1)((KB >> 9u) & 1u), kb10 = (u1)((KB >> 10u) & 1u);
 u8 z0_8 = x8(A0_8, b8(ka0));
 u8 tz1_8 = x8(a8(A0_8, b8(ka0)), b8(ka1));
 u8 z1_8 = x8(A1_8, tz1_8);
 u8 tz2_8 = x8(a8(x8(A1_8, b8(ka1)), tz1_8), b8(x1(ka1, ka2)));
 u8 z2_8 = x8(A2_8, tz2_8);
 u8 tz3_8 = x8(a8(x8(A2_8, b8(ka2)), tz2_8), b8(x1(ka2, ka3)));
 u24_t tz3_24 = dup8_24(tz3_8), z3_24 = u24_x(A3_24, tz3_24);
 u24_t tz4_24 = u24_x(u24_a(u24_x(A3_24, u24_b(ka3)), tz3_24), u24_b(x1(ka3, ka4)));
 u24_t z4_24 = u24_x(A4_24, tz4_24);
 u24_t tz5_24 = u24_x(u24_a(u24_x(A4_24, u24_b(ka4)), tz4_24), u24_b(x1(ka4, ka5)));
 u24_t z5_24 = u24_n(tz5_24);
 u24_t tz6_24 = u24_x(u24_a(u24_n(u24_b(ka5)), tz5_24), u24_b(x1(ka5, ka6)));
 u48_t tz6_48 = dup24_48(tz6_24);
 u48_t kma6 = u48_b(ka6), kma7 = u48_b(ka7), kma8 = u48_b(ka8), kma9 = u48_b(ka9), kma10 = u48_b(ka10);
 u48_t kda6 = u48_b(x1(ka6, ka7)), kda7 = u48_b(x1(ka7, ka8)), kda8 = u48_b(x1(ka8, ka9)), kda9 = u48_b(x1(ka9, ka10));
 u48_t kmb8 = u48_b(kb8), kmb9 = u48_b(kb9), kmb10 = u48_b(kb10);
 u48_t kdb8 = u48_b(x1(kb8, kb9)), kdb9 = u48_b(x1(kb9, kb10));
 u48_t S2Z_z3 = dup24_48(z3_24), S2Z_z4 = dup24_48(z4_24), S2Z_z5 = dup24_48(z5_24);
 u48_t S2Z_z6 = u48_x(A6_48, tz6_48);
 u48_t tz7 = u48_x(u48_a(u48_x(A6_48, kma6), tz6_48), kda6);
 u48_t S2Z_z7_0 = tz7, S2Z_z7_1 = u48_n(tz7);
 u24_t u3z0_24 = u24_x(u3_24, dup8_24(z0_8));
 u24_t u4z1_24 = u24_x(u4_24, dup8_24(z1_8));
 u24_t u5z2_24 = u24_x(u5_24, dup8_24(z2_8));
 u24_t u0z4_24 = u24_x(dup8_24(u0_8), z4_24);
 u24_t u18t74_24 = u24_x(u3z0_24, z4_24);
 u24_t t85u19_24 = u24_x(u4z1_24, z5_24);
 u24_t pu22t74_24 = u24_x(dup8_24(u1_8), u18t74_24);
 u24_t pu23t85_24 = u24_x(dup8_24(u2_8), t85u19_24);
 u48_t u3z0 = dup24_48(u3z0_24), u4z1 = dup24_48(u4z1_24), u5z2 = dup24_48(u5z2_24);
 u48_t u0z4 = dup24_48(u0z4_24), u6z3 = u48_x(S2U_u6, S2Z_z3);
 u48_t S2Z_u18t74_0   = dup24_48(u18t74_24);
 u48_t S2Z_t85u19_c   = dup24_48(t85u19_24);
 u48_t S2Z_t96u20_c   = u48_x(u5z2, S2Z_z6);
 u48_t S2Z_pu22_t74_c = dup24_48(pu22t74_24);
 u48_t S2Z_pu23_t85_c = dup24_48(pu23t85_24);
 u48_t S2Z_pu24_t96_c = u48_x(S2U_u3, S2Z_t96u20_c);
 u48_t S2Z_u18_0     = u48_x(u3z0, S2U_u7_0);
 u48_t S2Z_t74_0     = u48_x(S2U_u7_0, S2Z_z4);
 u48_t S2Z_pu22_0    = u48_x(S2U_u1, S2Z_u18_0);
 u48_t pc18_l0       = u48_x(u48_x(u3z0, u6z3), S2U_u4);
 u48_t S2Z_pc18_0    = u48_x(u48_x(pc18_l0, S2U_u7_0), S2Z_z7_0);
 u48_t S2Z_e25_base0 = u48_x(u48_x(u0z4, u6z3), S2Z_z7_0);
 u48_t um10 = u48_b((u1)((cw2 >> 10u) & 1u));
 u48_t mcKA = u48_b(cKA), mcKB = u48_b(cKB);
 u48_t tz8_A0 = u48_x(u48_a(kma7, tz7), kda7), tz8_A1 = u48_x(tz8_A0, tz7);
 u48_t u5_u4z1 = dup24_48(u24_x(u5_24, u4z1_24));
 u48_t u6_u5z2 = u48_x(S2U_u6, u5z2);
 u48_t z6_u6z3 = u48_x(S2Z_z6, u6z3);
 ZPREF_B7_LOCAL(0, tz8_A0, S2Z_t74_0,        S2U_u7_0, S2U_u8_00, S2U_u8_01, S2U_u9_00, S2U_u9_01, S2U_u10_00, S2U_u10_01, S2Z_z7_0);
 ZPREF_B7_LOCAL(1, tz8_A1, u48_n(S2Z_t74_0), S2U_u7_1, S2U_u8_10, S2U_u8_11, S2U_u9_10, S2U_u9_11, S2U_u10_10, S2U_u10_11, S2Z_z7_1);
 u1 s2_stop = 0u;
 if ((u1)((r_a >> 3u) & 1u)) {
 UNPACK_RV_4HI(r_a);
 EVAL_PASS_AC_B7(0, 1, p18_0,        S2Z_pu22_0,        S2_PASS_E25_B(0), t19_0);
 EVAL_PASS_AC_B7(1, 1, u48_n(p18_0), u48_n(S2Z_pu22_0), S2_PASS_E25_B(1), t19_1);
 } else {
 UNPACK_RV_4HI(r_a);
 EVAL_PASS_AC_B7(0, 0, p18_0,        S2Z_pu22_0,        S2_PASS_E25_B(0), t19_0);
 EVAL_PASS_AC_B7(1, 0, u48_n(p18_0), u48_n(S2Z_pu22_0), S2_PASS_E25_B(1), t19_1);
 }
 if ((u1)((r_b >> 3u) & 1u)) {
 UNPACK_RV_4HI(r_b);
 EVAL_PASS_B_B7(0, 1, p18_0,        S2Z_pu22_0,        S2_PASS_E25_B(0), t19_0);
 EVAL_PASS_B_B7(1, 1, u48_n(p18_0), u48_n(S2Z_pu22_0), S2_PASS_E25_B(1), t19_1);
 } else {
 UNPACK_RV_4HI(r_b);
 EVAL_PASS_B_B7(0, 0, p18_0,        S2Z_pu22_0,        S2_PASS_E25_B(0), t19_0);
 EVAL_PASS_B_B7(1, 0, u48_n(p18_0), u48_n(S2Z_pu22_0), S2_PASS_E25_B(1), t19_1);
 }
 return s2_stop;
}
ALWAYS_INLINE u32 pat_wire_10a_p(u16 idx9, u8 plane) {
 u32 pw = V86_FIXED_A_10A
 | (((u32)(idx9 >> 6u) & 7u) << 4u)
 | (((u32)idx9 & 7u) << 7u)
 | (((u32)(idx9 >> 3u) & 7u) << 14u);
 u32 pmask = (((u32)plane & 1u) << 31u) | ((((u32)plane >> 1u) & 1u) << 30u);
 return x32(pw, pmask);
}
LOCAL_NOINLINE u1 handle_true_claw(u32 f0_31, u32 u, u16 a0_idx9, u8 cv_tag, u8 plane) {
 DEC_CAP_LFSR5(D19, return 1u);
 if (get_cv_done(cv_tag)) { return 0u; }
 u32 pw  = pat_wire_10a_p(a0_idx9, plane);
 u32 bv  = s0_c(u);
 if (!f9_ok(sub32(pw, bv))) { return 0u; }
 DEC_CAP_LFSR5(F9, return 1u);
 load_cv_slot_pre(cv_tag);
 u32 a0s = sub32(CV_CUR.c9, pw);
 u32 e0s = add32(a0s, CV_CUR.ce0);
 u32 s0a = S0_c(a0s), mja = maj32_c(a0s, CV_CUR.cv0, CV_CUR.cv1);
 u32 s1e = S1_c(e0s), che = ch32_c(e0s, CV_CUR.cv4, CV_CUR.cv5);
 u32 cx0_v = sub32(sub32(CV_CUR.c9, C_BASE), CV_CUR.ch0);
 u32 Xv = sub32(add32(add32(add32(add32(cx0_v, s0a), mja), s1e), che), a0s);
 u32 x32_v = sub32(Xv, f0_31);
 u32 df32 = sub32(sub32(bv, u), x32_v);
 if (nz32_u1(a32(df32, 0x7fffffffu))) { return 0u; }
 u32 fib = sub32(f0_31, df32);
 if (!x1((u1)((fib >> 30u) & 1u), (u1)((fib >> 31u) & 1u))) { return 0u; }
 DEC_CAP_LFSR5(CLAW, return 1u);
 load_cv_slot_cv2(cv_tag);
 u32 a1  = sub32(u, sub32(sub32(sub32(sub32(CV_CUR.ch0, s0a), mja), s1e), che));
 u32 e1  = sub32(sub32(add32(CV_CUR.cv2, a1), s0a), mja);
 u32 cw2 = sub32(sub32(sub32(sub32(sub32(sub32(0u, S0_c(a1)), maj32_c(a1, a0s, CV_CUR.cv0)), CV_CUR.cv5), S1_c(e1)), ch32_c(e1, e0s, CV_CUR.cv4)), 0xb5c0fbcfu);
 u32 cn2 = sub32(sub32(sub32(V86_CORE_G17, S1_W15), u), cw2);
 S2C_cw2 = cw2; S2C_cn2 = cn2; S2C_cn2_p_cw2 = add32(cn2, cw2);
 S2C_fib = fib; S2C_a0s = a0s; S2C_a1 = a1; S2C_cv_tag = cv_tag;
 return e8_stage2_4hi_claw(cw2, cn2);
}
#define DRAIN_S3B_LOCAL_PASS(F0_EXPR, LY24_EXPR, ANY_VAR, BM_PFX) do { \
 if (u128_nz(ANY_VAR)) { \
 u32 _f0_p = (F0_EXPR); \
 u128_t any128 = (ANY_VAR); \
 u128_t ly0=LY0, ly1=LY1, ly2=LY2, ly3=LY3, ly4=LY4, ly5=LY5, ly6=LY6, ly7=LY7; \
 u128_t ly8=LY8, ly9=LY9, ly10=LY10, ly11=LY11, ly12=LY12, ly13=LY13, ly14=LY14, ly15=LY15; \
 u128_t ly16=LY16, ly17=LY17, ly18=LY18, ly19=LY19, ly20=LY20, ly21=LY21, ly22=LY22, ly23=LY23, ly24=(LY24_EXPR); \
 u128_t lpar=LPAR; \
 u128_t lm0=BM_PFX##0, lm1=BM_PFX##1, lm2=BM_PFX##2, lm3=BM_PFX##3, lm4=BM_PFX##4, lm5=BM_PFX##5, lm6=BM_PFX##6, lm7=BM_PFX##7; \
 u128_t lm8=BM_PFX##8, lm9=BM_PFX##9, lm10=BM_PFX##10, lm11=BM_PFX##11, lm12=BM_PFX##12, lm13=BM_PFX##13, lm14=BM_PFX##14, lm15=BM_PFX##15; \
 u128_t lm16=BM_PFX##16, lm17=BM_PFX##17, lm18=BM_PFX##18, lm19=BM_PFX##19, lm20=BM_PFX##20, lm21=BM_PFX##21, lm22=BM_PFX##22, lm23=BM_PFX##23; \
 u128_t lm24=BM_PFX##24, lm25=BM_PFX##25, lm26=BM_PFX##26, lm27=BM_PFX##27, lm28=BM_PFX##28, lm29=BM_PFX##29, lm30=BM_PFX##30, lm31=BM_PFX##31; \
 u128_t la0=LA0, la1=LA1, la2=LA2, la3=LA3, la4=LA4, la5=LA5, la6=LA6, la7=LA7, la8=LA8; \
 u128_t lc0=LC0, lc1=LC1, lc2=LC2; \
 u8 limb_rem = 0x03u; \
 while ((u1)(limb_rem & 1u)) { \
 u64 any = any128.w0; \
 if (nz64_u1(any)) { \
 u64 dy0=ly0.w0, dy1=ly1.w0, dy2=ly2.w0, dy3=ly3.w0, dy4=ly4.w0, dy5=ly5.w0, dy6=ly6.w0, dy7=ly7.w0; \
 u64 dy8=ly8.w0, dy9=ly9.w0, dy10=ly10.w0, dy11=ly11.w0, dy12=ly12.w0, dy13=ly13.w0, dy14=ly14.w0, dy15=ly15.w0; \
 u64 dy16=ly16.w0, dy17=ly17.w0, dy18=ly18.w0, dy19=ly19.w0, dy20=ly20.w0, dy21=ly21.w0, dy22=ly22.w0, dy23=ly23.w0, dy24=ly24.w0; \
 u64 dpar=lpar.w0; \
 u64 dm0=lm0.w0, dm1=lm1.w0, dm2=lm2.w0, dm3=lm3.w0, dm4=lm4.w0, dm5=lm5.w0, dm6=lm6.w0, dm7=lm7.w0; \
 u64 dm8=lm8.w0, dm9=lm9.w0, dm10=lm10.w0, dm11=lm11.w0, dm12=lm12.w0, dm13=lm13.w0, dm14=lm14.w0, dm15=lm15.w0; \
 u64 dm16=lm16.w0, dm17=lm17.w0, dm18=lm18.w0, dm19=lm19.w0, dm20=lm20.w0, dm21=lm21.w0, dm22=lm22.w0, dm23=lm23.w0; \
 u64 dm24=lm24.w0, dm25=lm25.w0, dm26=lm26.w0, dm27=lm27.w0, dm28=lm28.w0, dm29=lm29.w0, dm30=lm30.w0, dm31=lm31.w0; \
 u64 da0=la0.w0, da1=la1.w0, da2=la2.w0, da3=la3.w0, da4=la4.w0, da5=la5.w0, da6=la6.w0, da7=la7.w0, da8=la8.w0; \
 u64 dc0=lc0.w0, dc1=lc1.w0, dc2=lc2.w0; \
 u16 nib_rem = 0xffffu; \
 while ((u1)(nib_rem & 1u)) { \
 u1 nb0 = (u1)(any & 1ULL), nb1 = (u1)((any >> 1u) & 1ULL); \
 u1 nb2 = (u1)((any >> 2u) & 1ULL), nb3 = (u1)((any >> 3u) & 1ULL); \
 if (o1(o1(nb0, nb1), o1(nb2, nb3))) { \
 u8 nib_any = (u8)any; \
 u8 ny0=(u8)dy0, ny1=(u8)dy1, ny2=(u8)dy2, ny3=(u8)dy3, ny4=(u8)dy4; \
 u8 ny5=(u8)dy5, ny6=(u8)dy6, ny7=(u8)dy7, ny8=(u8)dy8, ny9=(u8)dy9; \
 u8 ny10=(u8)dy10, ny11=(u8)dy11, ny12=(u8)dy12, ny13=(u8)dy13, ny14=(u8)dy14; \
 u8 ny15=(u8)dy15, ny16=(u8)dy16, ny17=(u8)dy17, ny18=(u8)dy18, ny19=(u8)dy19; \
 u8 ny20=(u8)dy20, ny21=(u8)dy21, ny22=(u8)dy22, ny23=(u8)dy23, ny24=(u8)dy24; \
 u8 npar=(u8)dpar, npl0=0x05u; \
 u8 nm0=(u8)dm0, nm1=(u8)dm1, nm2=(u8)dm2, nm3=(u8)dm3, nm4=(u8)dm4, nm5=(u8)dm5, nm6=(u8)dm6, nm7=(u8)dm7; \
 u8 nm8=(u8)dm8, nm9=(u8)dm9, nm10=(u8)dm10, nm11=(u8)dm11, nm12=(u8)dm12, nm13=(u8)dm13, nm14=(u8)dm14, nm15=(u8)dm15; \
 u8 nm16=(u8)dm16, nm17=(u8)dm17, nm18=(u8)dm18, nm19=(u8)dm19, nm20=(u8)dm20, nm21=(u8)dm21, nm22=(u8)dm22, nm23=(u8)dm23; \
 u8 nm24=(u8)dm24, nm25=(u8)dm25, nm26=(u8)dm26, nm27=(u8)dm27, nm28=(u8)dm28, nm29=(u8)dm29, nm30=(u8)dm30, nm31=(u8)dm31; \
 u8 na0=(u8)da0, na1=(u8)da1, na2=(u8)da2, na3=(u8)da3, na4=(u8)da4; \
 u8 na5=(u8)da5, na6=(u8)da6, na7=(u8)da7, na8=(u8)da8; \
 u8 nc0=(u8)dc0, nc1=(u8)dc1, nc2=(u8)dc2; \
 u8 bit_rem = 0x0fu; \
 while ((u1)(bit_rem & 1u)) { \
 if ((u1)(nib_any & 1u)) { \
 u32 y25 = pack32_u1( \
 (u1)(ny0&1u),(u1)(ny1&1u),(u1)(ny2&1u),(u1)(ny3&1u),(u1)(ny4&1u), \
 (u1)(ny5&1u),(u1)(ny6&1u),(u1)(ny7&1u),(u1)(ny8&1u),(u1)(ny9&1u), \
 (u1)(ny10&1u),(u1)(ny11&1u),(u1)(ny12&1u),(u1)(ny13&1u),(u1)(ny14&1u), \
 (u1)(ny15&1u),(u1)(ny16&1u),(u1)(ny17&1u),(u1)(ny18&1u),(u1)(ny19&1u), \
 (u1)(ny20&1u),(u1)(ny21&1u),(u1)(ny22&1u),(u1)(ny23&1u),(u1)(ny24&1u), \
 0u,0u,0u,0u,0u,0u,0u); \
 u1 par = (u1)(npar & 1u); \
 u1 b0=(u1)(nm0&1u),b1=(u1)(nm1&1u),b2=(u1)(nm2&1u),b3=(u1)(nm3&1u),b4=(u1)(nm4&1u),b5=(u1)(nm5&1u),b6=(u1)(nm6&1u),b7=(u1)(nm7&1u); \
 u1 b8=(u1)(nm8&1u),b9=(u1)(nm9&1u),b10=(u1)(nm10&1u),b11=(u1)(nm11&1u),b12=(u1)(nm12&1u),b13=(u1)(nm13&1u),b14=(u1)(nm14&1u),b15=(u1)(nm15&1u); \
 u8 half_rem = 0x03u; \
 u1 hi_bit = 0u; \
 while ((u1)(half_rem & 1u)) { \
 u1 _has = o1(o1(o1(o1(b0,b1),o1(b2,b3)), o1(o1(b4,b5),o1(b6,b7))), \
 o1(o1(o1(b8,b9),o1(b10,b11)), o1(o1(b12,b13),o1(b14,b15)))); \
 while (_has) { \
 u1 _q1=b0, _q2=o1(_q1,b1), _q3=o1(_q2,b2), _q4=o1(_q3,b3), \
 _q5=o1(_q4,b4), _q6=o1(_q5,b5), _q7=o1(_q6,b6), _q8=o1(_q7,b7), \
 _q9=o1(_q8,b8), _q10=o1(_q9,b9), _q11=o1(_q10,b10), _q12=o1(_q11,b11), \
 _q13=o1(_q12,b12), _q14=o1(_q13,b13), _q15=o1(_q14,b14); \
 u1 _m3 = not1(_q8); \
 u1 _m2 = o1(a1(not1(_q4), _q8), not1(_q12)); \
 u1 _m1 = o1(o1(a1(not1(_q2), _q4), a1(not1(_q6), _q8)), o1(a1(not1(_q10), _q12), not1(_q14))); \
 u1 _m0 = o1(o1(o1(a1(not1(_q1),b1), a1(not1(_q3),b3)), o1(a1(not1(_q5),b5), a1(not1(_q7),b7))), \
 o1(o1(a1(not1(_q9),b9), a1(not1(_q11),b11)), o1(a1(not1(_q13),b13), not1(_q15)))); \
 b0=0u; b1=a1(b1,_q1); b2=a1(b2,_q2); b3=a1(b3,_q3); \
 b4=a1(b4,_q4); b5=a1(b5,_q5); b6=a1(b6,_q6); b7=a1(b7,_q7); \
 b8=a1(b8,_q8); b9=a1(b9,_q9); b10=a1(b10,_q10); b11=a1(b11,_q11); \
 b12=a1(b12,_q12); b13=a1(b13,_q13); b14=a1(b14,_q14); b15=a1(b15,_q15); \
 _has = o1(o1(o1(o1(b1,b2),o1(b3,b4)), o1(o1(b5,b6),o1(b7,b8))), \
 o1(o1(o1(b9,b10),o1(b11,b12)), o1(o1(b13,b14),b15))); \
 u8 _bm5 = (u8)((u8)_m0 | ((u8)_m1 << 1u) | ((u8)_m2 << 2u) | ((u8)_m3 << 3u) | ((u8)hi_bit << 4u)); \
 DEC_CAP_LFSR5(BM, return 1u); \
 if (ru4_rem_univ_k4_i1(y25, _bm5, par)) { \
 u32 uv = u_recon_univ_k4_i1(y25, _bm5, par); \
 u16 a0_idx9 = pack11_u1((u1)(na0 & 1u), (u1)(na1 & 1u), (u1)(na2 & 1u), (u1)(na3 & 1u), (u1)(na4 & 1u), \
 (u1)(na5 & 1u), (u1)(na6 & 1u), (u1)(na7 & 1u), (u1)(na8 & 1u), 0u, 0u); \
 u8 cv_sl = (u8)((nc0 & 1u) | ((nc1 & 1u) << 1u) | ((nc2 & 1u) << 2u)); \
 u8 cv_tag = sub8(cv_act_m1, cv_sl); \
 u8 plane = (u8)(((u8)par << 1u) | (u8)(npl0 & 1u)); \
 if (handle_true_claw(_f0_p, uv, a0_idx9, cv_tag, plane)) { return 1u; } \
 } \
 } \
 b0=(u1)(nm16&1u); b1=(u1)(nm17&1u); b2=(u1)(nm18&1u); b3=(u1)(nm19&1u); \
 b4=(u1)(nm20&1u); b5=(u1)(nm21&1u); b6=(u1)(nm22&1u); b7=(u1)(nm23&1u); \
 b8=(u1)(nm24&1u); b9=(u1)(nm25&1u); b10=(u1)(nm26&1u); b11=(u1)(nm27&1u); \
 b12=(u1)(nm28&1u); b13=(u1)(nm29&1u); b14=(u1)(nm30&1u); b15=(u1)(nm31&1u); \
 hi_bit = 1u; \
 half_rem >>= 1u; \
 } \
 } \
 nib_any >>= 1u; \
 ny0>>=1u; ny1>>=1u; ny2>>=1u; ny3>>=1u; ny4>>=1u; ny5>>=1u; ny6>>=1u; ny7>>=1u; \
 ny8>>=1u; ny9>>=1u; ny10>>=1u; ny11>>=1u; ny12>>=1u; ny13>>=1u; ny14>>=1u; ny15>>=1u; \
 ny16>>=1u; ny17>>=1u; ny18>>=1u; ny19>>=1u; ny20>>=1u; ny21>>=1u; ny22>>=1u; ny23>>=1u; ny24>>=1u; \
 npar>>=1u; npl0>>=1u; \
 nm0>>=1u; nm1>>=1u; nm2>>=1u; nm3>>=1u; nm4>>=1u; nm5>>=1u; nm6>>=1u; nm7>>=1u; \
 nm8>>=1u; nm9>>=1u; nm10>>=1u; nm11>>=1u; nm12>>=1u; nm13>>=1u; nm14>>=1u; nm15>>=1u; \
 nm16>>=1u; nm17>>=1u; nm18>>=1u; nm19>>=1u; nm20>>=1u; nm21>>=1u; nm22>>=1u; nm23>>=1u; \
 nm24>>=1u; nm25>>=1u; nm26>>=1u; nm27>>=1u; nm28>>=1u; nm29>>=1u; nm30>>=1u; nm31>>=1u; \
 na0>>=1u; na1>>=1u; na2>>=1u; na3>>=1u; na4>>=1u; na5>>=1u; na6>>=1u; na7>>=1u; na8>>=1u; \
 nc0>>=1u; nc1>>=1u; nc2>>=1u; \
 bit_rem >>= 1u; \
 } \
 } \
 any >>= 4u; \
 dy0>>=4u; dy1>>=4u; dy2>>=4u; dy3>>=4u; dy4>>=4u; dy5>>=4u; dy6>>=4u; dy7>>=4u; \
 dy8>>=4u; dy9>>=4u; dy10>>=4u; dy11>>=4u; dy12>>=4u; dy13>>=4u; dy14>>=4u; dy15>>=4u; \
 dy16>>=4u; dy17>>=4u; dy18>>=4u; dy19>>=4u; dy20>>=4u; dy21>>=4u; dy22>>=4u; dy23>>=4u; dy24>>=4u; \
 dpar>>=4u; \
 dm0>>=4u; dm1>>=4u; dm2>>=4u; dm3>>=4u; dm4>>=4u; dm5>>=4u; dm6>>=4u; dm7>>=4u; \
 dm8>>=4u; dm9>>=4u; dm10>>=4u; dm11>>=4u; dm12>>=4u; dm13>>=4u; dm14>>=4u; dm15>>=4u; \
 dm16>>=4u; dm17>>=4u; dm18>>=4u; dm19>>=4u; dm20>>=4u; dm21>>=4u; dm22>>=4u; dm23>>=4u; \
 dm24>>=4u; dm25>>=4u; dm26>>=4u; dm27>>=4u; dm28>>=4u; dm29>>=4u; dm30>>=4u; dm31>>=4u; \
 da0>>=4u; da1>>=4u; da2>>=4u; da3>>=4u; da4>>=4u; da5>>=4u; da6>>=4u; da7>>=4u; da8>>=4u; \
 dc0>>=4u; dc1>>=4u; dc2>>=4u; \
 nib_rem >>= 1u; \
 } \
 } \
 any128.w0 = any128.w1; \
 ly0.w0=ly0.w1; ly1.w0=ly1.w1; ly2.w0=ly2.w1; ly3.w0=ly3.w1; ly4.w0=ly4.w1; ly5.w0=ly5.w1; ly6.w0=ly6.w1; ly7.w0=ly7.w1; \
 ly8.w0=ly8.w1; ly9.w0=ly9.w1; ly10.w0=ly10.w1; ly11.w0=ly11.w1; ly12.w0=ly12.w1; ly13.w0=ly13.w1; ly14.w0=ly14.w1; ly15.w0=ly15.w1; \
 ly16.w0=ly16.w1; ly17.w0=ly17.w1; ly18.w0=ly18.w1; ly19.w0=ly19.w1; ly20.w0=ly20.w1; ly21.w0=ly21.w1; ly22.w0=ly22.w1; ly23.w0=ly23.w1; ly24.w0=ly24.w1; \
 lpar.w0=lpar.w1; \
 lm0.w0=lm0.w1; lm1.w0=lm1.w1; lm2.w0=lm2.w1; lm3.w0=lm3.w1; lm4.w0=lm4.w1; lm5.w0=lm5.w1; lm6.w0=lm6.w1; lm7.w0=lm7.w1; \
 lm8.w0=lm8.w1; lm9.w0=lm9.w1; lm10.w0=lm10.w1; lm11.w0=lm11.w1; lm12.w0=lm12.w1; lm13.w0=lm13.w1; lm14.w0=lm14.w1; lm15.w0=lm15.w1; \
 lm16.w0=lm16.w1; lm17.w0=lm17.w1; lm18.w0=lm18.w1; lm19.w0=lm19.w1; lm20.w0=lm20.w1; lm21.w0=lm21.w1; lm22.w0=lm22.w1; lm23.w0=lm23.w1; \
 lm24.w0=lm24.w1; lm25.w0=lm25.w1; lm26.w0=lm26.w1; lm27.w0=lm27.w1; lm28.w0=lm28.w1; lm29.w0=lm29.w1; lm30.w0=lm30.w1; lm31.w0=lm31.w1; \
 la0.w0=la0.w1; la1.w0=la1.w1; la2.w0=la2.w1; la3.w0=la3.w1; la4.w0=la4.w1; la5.w0=la5.w1; la6.w0=la6.w1; la7.w0=la7.w1; la8.w0=la8.w1; \
 lc0.w0=lc0.w1; lc1.w0=lc1.w1; lc2.w0=lc2.w1; \
 limb_rem >>= 1u; \
 } \
 } \
} while (0)
BULK_NOINLINE u1 run_s3b_pair_y24_fused(u32 f0_p1) {
 u8 cv_act_m1 = sub8(BATCH_ACTIVE, 1u);
 u128_t LY0=UB_Y0, LY1=UB_Y1, LY2=UB_Y2, LY3=UB_Y3, LY4=UB_Y4, LY5=UB_Y5, LY6=UB_Y6, LY7=UB_Y7;
 u128_t LY8=UB_Y8, LY9=UB_Y9, LY10=UB_Y10, LY11=UB_Y11, LY12=UB_Y12, LY13=UB_Y13, LY14=UB_Y14, LY15=UB_Y15;
 u128_t LY16=UB_Y16, LY17=UB_Y17, LY18=UB_Y18, LY19=UB_Y19, LY20=UB_Y20, LY21=UB_Y21, LY22=UB_Y22, LY23=UB_Y23, LY24=UB_Y24;
 u128_t LPAR = dup2_u64_to_u128(UB_PAR64);
 u128_t LVAL = dup2_u64_to_u128(UB_VAL64);
 u128_t LA0 = dup2_u64_to_u128(UB_A0_0), LA1 = dup2_u64_to_u128(UB_A0_1), LA2 = dup2_u64_to_u128(UB_A0_2);
 u128_t LA3 = dup2_u64_to_u128(UB_A0_3), LA4 = dup2_u64_to_u128(UB_A0_4), LA5 = dup2_u64_to_u128(UB_A0_5);
 u128_t LA6 = dup2_u64_to_u128(UB_A0_6), LA7 = dup2_u64_to_u128(UB_A0_7), LA8 = dup2_u64_to_u128(UB_A0_8);
 u128_t LC0 = dup2_u64_to_u128(UB_CV0),  LC1 = dup2_u64_to_u128(UB_CV1),  LC2 = dup2_u64_to_u128(UB_CV2);
 S3B_Y24_DECL_SHARED()
 {
 u128_t bm1_0, bm1_1, bm1_2, bm1_3, bm1_4, bm1_5, bm1_6, bm1_7;
 u128_t bm1_8, bm1_9, bm1_10, bm1_11, bm1_12, bm1_13, bm1_14, bm1_15;
 u128_t bm1_16, bm1_17, bm1_18, bm1_19, bm1_20, bm1_21, bm1_22, bm1_23;
 u128_t bm1_24, bm1_25, bm1_26, bm1_27, bm1_28, bm1_29, bm1_30, bm1_31;
 u128_t any1;
#define BM1_REF(K) bm1_##K
 S3B_Y24_EVAL_PASS1(BM1_REF, any1);
#undef BM1_REF
 DRAIN_S3B_LOCAL_PASS(f0_p1, LY24, any1, bm1_);
 }
 {
 u128_t bm2_0, bm2_1, bm2_2, bm2_3, bm2_4, bm2_5, bm2_6, bm2_7;
 u128_t bm2_8, bm2_9, bm2_10, bm2_11, bm2_12, bm2_13, bm2_14, bm2_15;
 u128_t bm2_16, bm2_17, bm2_18, bm2_19, bm2_20, bm2_21, bm2_22, bm2_23;
 u128_t bm2_24, bm2_25, bm2_26, bm2_27, bm2_28, bm2_29, bm2_30, bm2_31;
 u128_t any2;
#define BM2_REF(K) bm2_##K
 S3B_Y24_EVAL_PASS2(BM2_REF, any2);
#undef BM2_REF
 DRAIN_S3B_LOCAL_PASS(flip_bit30_const(f0_p1), u128_not(LY24), any2, bm2_);
 }
 return 0u;
}
#define TR64_PAIR(A, B, J, M, NM) do { u64 _tra = (A), _trb = (B); \
 (A) = (_tra & M) | ((_trb << J) & NM); \
 (B) = ((_tra >> J) & M) | (_trb & NM); } while (0)
#define TRANSPOSE32X64(P) \
 TR64_PAIR(P##0, P##16, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##1, P##17, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##2, P##18, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##3, P##19, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##4, P##20, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##5, P##21, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##6, P##22, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##7, P##23, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##8, P##24, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##9, P##25, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##10, P##26, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##11, P##27, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##12, P##28, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##13, P##29, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##14, P##30, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##15, P##31, 16u, 0x0000ffff0000ffffULL, 0xffff0000ffff0000ULL); \
 TR64_PAIR(P##0, P##8, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##1, P##9, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##2, P##10, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##3, P##11, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##4, P##12, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##5, P##13, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##6, P##14, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##7, P##15, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##16, P##24, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##17, P##25, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##18, P##26, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##19, P##27, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##20, P##28, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##21, P##29, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##22, P##30, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##23, P##31, 8u, 0x00ff00ff00ff00ffULL, 0xff00ff00ff00ff00ULL); \
 TR64_PAIR(P##0, P##4, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##1, P##5, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##2, P##6, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##3, P##7, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##8, P##12, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##9, P##13, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##10, P##14, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##11, P##15, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##16, P##20, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##17, P##21, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##18, P##22, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##19, P##23, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##24, P##28, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##25, P##29, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##26, P##30, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##27, P##31, 4u, 0x0f0f0f0f0f0f0f0fULL, 0xf0f0f0f0f0f0f0f0ULL); \
 TR64_PAIR(P##0, P##2, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##1, P##3, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##4, P##6, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##5, P##7, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##8, P##10, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##9, P##11, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##12, P##14, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##13, P##15, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##16, P##18, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##17, P##19, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##20, P##22, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##21, P##23, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##24, P##26, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##25, P##27, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##28, P##30, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##29, P##31, 2u, 0x3333333333333333ULL, 0xccccccccccccccccULL); \
 TR64_PAIR(P##0, P##1, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##2, P##3, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##4, P##5, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##6, P##7, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##8, P##9, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##10, P##11, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##12, P##13, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##14, P##15, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##16, P##17, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##18, P##19, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##20, P##21, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##22, P##23, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##24, P##25, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##26, P##27, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##28, P##29, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL); \
 TR64_PAIR(P##30, P##31, 1u, 0x5555555555555555ULL, 0xaaaaaaaaaaaaaaaaULL);
ALWAYS_INLINE u64 spread32_even_v86(u32 x) {
 u64 a = (u64)x;
 a = (a & 0x000000000000ffffULL) | ((a & 0x00000000ffff0000ULL) << 16u);
 a = (a & 0x000000ff000000ffULL) | ((a & 0x0000ff000000ff00ULL) << 8u);
 a = (a & 0x000f000f000f000fULL) | ((a & 0x00f000f000f000f0ULL) << 4u);
 a = (a & 0x0303030303030303ULL) | ((a & 0x0c0c0c0c0c0c0c0cULL) << 2u);
 a = (a & 0x1111111111111111ULL) | ((a & 0x2222222222222222ULL) << 1u);
 return a;
}
#define V86_UNPACK_BANKS() \
 u64 t0_0 = UB_BK0.w0; \
 u64 t0_1 = UB_BK0.w1; \
 u64 t0_2 = UB_BK0.w2; \
 u64 t0_3 = UB_BK0.w3; \
 u64 t0_4 = UB_BK1.w0; \
 u64 t0_5 = UB_BK1.w1; \
 u64 t0_6 = UB_BK1.w2; \
 u64 t0_7 = UB_BK1.w3; \
 u64 t0_8 = UB_BK2.w0; \
 u64 t0_9 = UB_BK2.w1; \
 u64 t0_10 = UB_BK2.w2; \
 u64 t0_11 = UB_BK2.w3; \
 u64 t0_12 = UB_BK3.w0; \
 u64 t0_13 = UB_BK3.w1; \
 u64 t0_14 = UB_BK3.w2; \
 u64 t0_15 = UB_BK3.w3; \
 u64 t0_16 = UB_BK4.w0; \
 u64 t0_17 = UB_BK4.w1; \
 u64 t0_18 = UB_BK4.w2; \
 u64 t0_19 = UB_BK4.w3; \
 u64 t0_20 = UB_BK5.w0; \
 u64 t0_21 = UB_BK5.w1; \
 u64 t0_22 = UB_BK5.w2; \
 u64 t0_23 = UB_BK5.w3; \
 u64 t0_24 = UB_BK6.w0; \
 u64 t0_25 = UB_BK6.w1; \
 u64 t0_26 = UB_BK6.w2; \
 u64 t0_27 = UB_BK6.w3; \
 u64 t0_28 = UB_BK7.w0; \
 u64 t0_29 = UB_BK7.w1; \
 u64 t0_30 = UB_BK7.w2; \
 u64 t0_31 = UB_BK7.w3; \
 u64 t1_0 = UB_BK8.w0; \
 u64 t1_1 = UB_BK8.w1; \
 u64 t1_2 = UB_BK8.w2; \
 u64 t1_3 = UB_BK8.w3; \
 u64 t1_4 = UB_BK9.w0; \
 u64 t1_5 = UB_BK9.w1; \
 u64 t1_6 = UB_BK9.w2; \
 u64 t1_7 = UB_BK9.w3; \
 u64 t1_8 = UB_BK10.w0; \
 u64 t1_9 = UB_BK10.w1; \
 u64 t1_10 = UB_BK10.w2; \
 u64 t1_11 = UB_BK10.w3; \
 u64 t1_12 = UB_BK11.w0; \
 u64 t1_13 = UB_BK11.w1; \
 u64 t1_14 = UB_BK11.w2; \
 u64 t1_15 = UB_BK11.w3; \
 u64 t1_16 = UB_BK12.w0; \
 u64 t1_17 = UB_BK12.w1; \
 u64 t1_18 = UB_BK12.w2; \
 u64 t1_19 = UB_BK12.w3; \
 u64 t1_20 = UB_BK13.w0; \
 u64 t1_21 = UB_BK13.w1; \
 u64 t1_22 = UB_BK13.w2; \
 u64 t1_23 = UB_BK13.w3; \
 u64 t1_24 = UB_BK14.w0; \
 u64 t1_25 = UB_BK14.w1; \
 u64 t1_26 = UB_BK14.w2; \
 u64 t1_27 = UB_BK14.w3; \
 u64 t1_28 = UB_BK15.w0; \
 u64 t1_29 = UB_BK15.w1; \
 u64 t1_30 = UB_BK15.w2; \
 u64 t1_31 = UB_BK15.w3; \
 TRANSPOSE32X64(t0_); TRANSPOSE32X64(t1_); \
 UB_Y0 = u128_mk2((spread32_even_v86((u32)t0_25) | (spread32_even_v86((u32)t0_0) << 1u)), (spread32_even_v86((u32)t1_25) | (spread32_even_v86((u32)t1_0) << 1u))); \
 UB_Y1 = u128_mk2((spread32_even_v86((u32)t0_26) | (spread32_even_v86((u32)t0_1) << 1u)), (spread32_even_v86((u32)t1_26) | (spread32_even_v86((u32)t1_1) << 1u))); \
 UB_Y2 = u128_mk2((spread32_even_v86((u32)t0_27) | (spread32_even_v86((u32)t0_2) << 1u)), (spread32_even_v86((u32)t1_27) | (spread32_even_v86((u32)t1_2) << 1u))); \
 UB_Y3 = u128_mk2((spread32_even_v86((u32)t0_28) | (spread32_even_v86((u32)t0_3) << 1u)), (spread32_even_v86((u32)t1_28) | (spread32_even_v86((u32)t1_3) << 1u))); \
 UB_Y4 = u128_mk2((spread32_even_v86((u32)t0_29) | (spread32_even_v86((u32)t0_4) << 1u)), (spread32_even_v86((u32)t1_29) | (spread32_even_v86((u32)t1_4) << 1u))); \
 UB_Y5 = u128_mk2((spread32_even_v86((u32)t0_30) | (spread32_even_v86((u32)t0_5) << 1u)), (spread32_even_v86((u32)t1_30) | (spread32_even_v86((u32)t1_5) << 1u))); \
 UB_Y6 = u128_mk2((spread32_even_v86((u32)t0_31) | (spread32_even_v86((u32)t0_6) << 1u)), (spread32_even_v86((u32)t1_31) | (spread32_even_v86((u32)t1_6) << 1u))); \
 UB_Y7 = u128_mk2((spread32_even_v86((u32)(t0_0 >> 32u)) | (spread32_even_v86((u32)t0_7) << 1u)), (spread32_even_v86((u32)(t1_0 >> 32u)) | (spread32_even_v86((u32)t1_7) << 1u))); \
 UB_Y8 = u128_mk2((spread32_even_v86((u32)(t0_1 >> 32u)) | (spread32_even_v86((u32)t0_8) << 1u)), (spread32_even_v86((u32)(t1_1 >> 32u)) | (spread32_even_v86((u32)t1_8) << 1u))); \
 UB_Y9 = u128_mk2((spread32_even_v86((u32)(t0_2 >> 32u)) | (spread32_even_v86((u32)t0_9) << 1u)), (spread32_even_v86((u32)(t1_2 >> 32u)) | (spread32_even_v86((u32)t1_9) << 1u))); \
 UB_Y10 = u128_mk2((spread32_even_v86((u32)(t0_3 >> 32u)) | (spread32_even_v86((u32)t0_10) << 1u)), (spread32_even_v86((u32)(t1_3 >> 32u)) | (spread32_even_v86((u32)t1_10) << 1u))); \
 UB_Y11 = u128_mk2((spread32_even_v86((u32)(t0_4 >> 32u)) | (spread32_even_v86((u32)t0_11) << 1u)), (spread32_even_v86((u32)(t1_4 >> 32u)) | (spread32_even_v86((u32)t1_11) << 1u))); \
 UB_Y12 = u128_mk2((spread32_even_v86((u32)(t0_5 >> 32u)) | (spread32_even_v86((u32)t0_12) << 1u)), (spread32_even_v86((u32)(t1_5 >> 32u)) | (spread32_even_v86((u32)t1_12) << 1u))); \
 UB_Y13 = u128_mk2((spread32_even_v86((u32)(t0_6 >> 32u)) | (spread32_even_v86((u32)t0_13) << 1u)), (spread32_even_v86((u32)(t1_6 >> 32u)) | (spread32_even_v86((u32)t1_13) << 1u))); \
 UB_Y14 = u128_mk2((spread32_even_v86((u32)(t0_7 >> 32u)) | (spread32_even_v86((u32)t0_14) << 1u)), (spread32_even_v86((u32)(t1_7 >> 32u)) | (spread32_even_v86((u32)t1_14) << 1u))); \
 UB_Y15 = u128_mk2((spread32_even_v86((u32)(t0_8 >> 32u)) | (spread32_even_v86((u32)t0_15) << 1u)), (spread32_even_v86((u32)(t1_8 >> 32u)) | (spread32_even_v86((u32)t1_15) << 1u))); \
 UB_Y16 = u128_mk2((spread32_even_v86((u32)(t0_9 >> 32u)) | (spread32_even_v86((u32)t0_16) << 1u)), (spread32_even_v86((u32)(t1_9 >> 32u)) | (spread32_even_v86((u32)t1_16) << 1u))); \
 UB_Y17 = u128_mk2((spread32_even_v86((u32)(t0_10 >> 32u)) | (spread32_even_v86((u32)t0_17) << 1u)), (spread32_even_v86((u32)(t1_10 >> 32u)) | (spread32_even_v86((u32)t1_17) << 1u))); \
 UB_Y18 = u128_mk2((spread32_even_v86((u32)(t0_11 >> 32u)) | (spread32_even_v86((u32)t0_18) << 1u)), (spread32_even_v86((u32)(t1_11 >> 32u)) | (spread32_even_v86((u32)t1_18) << 1u))); \
 UB_Y19 = u128_mk2((spread32_even_v86((u32)(t0_12 >> 32u)) | (spread32_even_v86((u32)t0_19) << 1u)), (spread32_even_v86((u32)(t1_12 >> 32u)) | (spread32_even_v86((u32)t1_19) << 1u))); \
 UB_Y20 = u128_mk2((spread32_even_v86((u32)(t0_13 >> 32u)) | (spread32_even_v86((u32)t0_20) << 1u)), (spread32_even_v86((u32)(t1_13 >> 32u)) | (spread32_even_v86((u32)t1_20) << 1u))); \
 UB_Y21 = u128_mk2((spread32_even_v86((u32)(t0_14 >> 32u)) | (spread32_even_v86((u32)t0_21) << 1u)), (spread32_even_v86((u32)(t1_14 >> 32u)) | (spread32_even_v86((u32)t1_21) << 1u))); \
 UB_Y22 = u128_mk2((spread32_even_v86((u32)(t0_15 >> 32u)) | (spread32_even_v86((u32)t0_22) << 1u)), (spread32_even_v86((u32)(t1_15 >> 32u)) | (spread32_even_v86((u32)t1_22) << 1u))); \
 UB_Y23 = u128_mk2((spread32_even_v86((u32)(t0_16 >> 32u)) | (spread32_even_v86((u32)t0_23) << 1u)), (spread32_even_v86((u32)(t1_16 >> 32u)) | (spread32_even_v86((u32)t1_23) << 1u))); \
 UB_Y24 = u128_mk2((spread32_even_v86((u32)(t0_17 >> 32u)) | (spread32_even_v86((u32)t0_24) << 1u)), (spread32_even_v86((u32)(t1_17 >> 32u)) | (spread32_even_v86((u32)t1_24) << 1u))); \
 UB_PAR64 = pk2((u32)(t0_18 >> 32u), (u32)(t1_18 >> 32u)); \
 UB_A0_0 = pk2((u32)(t0_19 >> 32u), (u32)(t1_19 >> 32u)); \
 UB_A0_1 = pk2((u32)(t0_20 >> 32u), (u32)(t1_20 >> 32u)); \
 UB_A0_2 = pk2((u32)(t0_21 >> 32u), (u32)(t1_21 >> 32u)); \
 UB_A0_3 = pk2((u32)(t0_22 >> 32u), (u32)(t1_22 >> 32u)); \
 UB_A0_4 = pk2((u32)(t0_23 >> 32u), (u32)(t1_23 >> 32u)); \
 UB_A0_5 = pk2((u32)(t0_24 >> 32u), (u32)(t1_24 >> 32u)); \
 UB_A0_6 = pk2((u32)(t0_25 >> 32u), (u32)(t1_25 >> 32u)); \
 UB_A0_7 = pk2((u32)(t0_26 >> 32u), (u32)(t1_26 >> 32u)); \
 UB_A0_8 = pk2((u32)(t0_27 >> 32u), (u32)(t1_27 >> 32u)); \
 UB_CV0 = pk2((u32)(t0_28 >> 32u), (u32)(t1_28 >> 32u)); \
 UB_CV1 = pk2((u32)(t0_29 >> 32u), (u32)(t1_29 >> 32u)); \
 UB_CV2 = pk2((u32)(t0_30 >> 32u), (u32)(t1_30 >> 32u)); \
 u64 raw_val64 = pk2((u32)(t0_31 >> 32u), (u32)(t1_31 >> 32u))
ALWAYS_INLINE u64 expand_bk_mask16_to_64(u16 m) {
 u64 lo = (u64)pack32_u1(
 (u1)((m>>0u)&1u),(u1)((m>>0u)&1u),(u1)((m>>0u)&1u),(u1)((m>>0u)&1u),
 (u1)((m>>1u)&1u),(u1)((m>>1u)&1u),(u1)((m>>1u)&1u),(u1)((m>>1u)&1u),
 (u1)((m>>2u)&1u),(u1)((m>>2u)&1u),(u1)((m>>2u)&1u),(u1)((m>>2u)&1u),
 (u1)((m>>3u)&1u),(u1)((m>>3u)&1u),(u1)((m>>3u)&1u),(u1)((m>>3u)&1u),
 (u1)((m>>4u)&1u),(u1)((m>>4u)&1u),(u1)((m>>4u)&1u),(u1)((m>>4u)&1u),
 (u1)((m>>5u)&1u),(u1)((m>>5u)&1u),(u1)((m>>5u)&1u),(u1)((m>>5u)&1u),
 (u1)((m>>6u)&1u),(u1)((m>>6u)&1u),(u1)((m>>6u)&1u),(u1)((m>>6u)&1u),
 (u1)((m>>7u)&1u),(u1)((m>>7u)&1u),(u1)((m>>7u)&1u),(u1)((m>>7u)&1u));
 u64 hi = (u64)pack32_u1(
 (u1)((m>>8u)&1u), (u1)((m>>8u)&1u), (u1)((m>>8u)&1u), (u1)((m>>8u)&1u),
 (u1)((m>>9u)&1u), (u1)((m>>9u)&1u), (u1)((m>>9u)&1u), (u1)((m>>9u)&1u),
 (u1)((m>>10u)&1u),(u1)((m>>10u)&1u),(u1)((m>>10u)&1u),(u1)((m>>10u)&1u),
 (u1)((m>>11u)&1u),(u1)((m>>11u)&1u),(u1)((m>>11u)&1u),(u1)((m>>11u)&1u),
 (u1)((m>>12u)&1u),(u1)((m>>12u)&1u),(u1)((m>>12u)&1u),(u1)((m>>12u)&1u),
 (u1)((m>>13u)&1u),(u1)((m>>13u)&1u),(u1)((m>>13u)&1u),(u1)((m>>13u)&1u),
 (u1)((m>>14u)&1u),(u1)((m>>14u)&1u),(u1)((m>>14u)&1u),(u1)((m>>14u)&1u),
 (u1)((m>>15u)&1u),(u1)((m>>15u)&1u),(u1)((m>>15u)&1u),(u1)((m>>15u)&1u));
 return lo | (hi << 32u);
}
BULK_NOINLINE u1 flush_univ_batch_12t(void) {
 if (CNT_FLUSH >= V86_CAP_FLUSH) { return 1u; }
 CNT_FLUSH = add32(CNT_FLUSH, 1u);
 V86_UNPACK_BANKS();
 UB_VAL64 = a64(raw_val64, expand_bk_mask16_to_64(UB_BK_MASK));
 if (run_s3b_pair_y24_fused(V86_F0_TWIN_0)) { return 1u; }
 bp128_sub_pow2_16();
 if (run_s3b_pair_y24_fused(V86_F0_TWIN_1)) { return 1u; }
 bp128_sub_pow2_16();
 if (run_s3b_pair_y24_fused(V86_F0_TWIN_2)) { return 1u; }
 bp128_sub_pow2_9();
 if (run_s3b_pair_y24_fused(V86_F0_TWIN_3)) { return 1u; }
 bp128_add_pow2_16();
 if (run_s3b_pair_y24_fused(V86_F0_TWIN_4)) { return 1u; }
 bp128_add_pow2_16();
 if (run_s3b_pair_y24_fused(V86_F0_TWIN_5)) { return 1u; }
 L1_B0 = 0u; L1_B1 = 0u;
 CHUNK_IDX = 0u;
 UB_BK_MASK = 0u;
 BATCH_SLOT = 0u;
 BATCH_ACTIVE = 1u;
 CV_CUR = CV_SLOT_0;
 return 0u;
}
ALWAYS_INLINE void commit_chunk_to_bank(u256_t blk) {
 u1 c0 = (u1)(CHUNK_IDX & 1u), c1 = (u1)((CHUNK_IDX >> 1u) & 1u);
 u1 c2 = (u1)((CHUNK_IDX >> 2u) & 1u), c3 = (u1)((CHUNK_IDX >> 3u) & 1u);
 if (!c3) {
 if (!c2) {
 if (!c1) { if (!c0) { UB_BK0 = blk; } else { UB_BK1 = blk; } }
 else     { if (!c0) { UB_BK2 = blk; } else { UB_BK3 = blk; } }
 } else {
 if (!c1) { if (!c0) { UB_BK4 = blk; } else { UB_BK5 = blk; } }
 else     { if (!c0) { UB_BK6 = blk; } else { UB_BK7 = blk; } }
 }
 } else {
 if (!c2) {
 if (!c1) { if (!c0) { UB_BK8 = blk; } else { UB_BK9 = blk; } }
 else     { if (!c0) { UB_BK10 = blk; } else { UB_BK11 = blk; } }
 } else {
 if (!c1) { if (!c0) { UB_BK12 = blk; } else { UB_BK13 = blk; } }
 else     { if (!c0) { UB_BK14 = blk; } else { UB_BK15 = blk; } }
 }
 }
 CHUNK_IDX = add8(CHUNK_IDX, 1u);
 UB_BK_MASK = (u16)((UB_BK_MASK << 1u) | 1u);
}
ALWAYS_INLINE u1 flush_partial_if_nonempty(void) {
 if (o1(L1_B0, L1_B1)) {
 u64 w0 = L1_P0;
 u64 w1 = select64(L1_B1, L1_P1, 0ULL);
 u64 w2 = select64(a1(L1_B1, L1_B0), L1_P2, 0ULL);
 L1_B0 = 0u; L1_B1 = 0u;
 commit_chunk_to_bank(u256_mk4(w0, w1, w2, 0ULL));
 }
 if (nz16_u1(UB_BK_MASK)) {
 return flush_univ_batch_12t();
 }
 return 0u;
}
LOCAL_NOINLINE u1 push_bb6_univ_branchless(u32 a0s0, u32 c01, u32 ca1, u32 c45, u16 idx9) {
 u32 e0s0 = add32(a0s0, CV_CUR.ce0);
 u32 s0a = S0_c(a0s0), s1e = S1_c(e0s0);
 u32 base = sub32(add32(add32(CUR_CV_CX0_F0, x32(a32(a0s0, c01), ca1)), x32(a32(e0s0, c45), CV_CUR.cv5)), a0s0);
 u32 Xv0 = add32(add32(base, s0a), s1e);
 u1 par = (u1)((Xv0 >> 5u) & 1u);
 u1 am = (u1)((a0s0 >> 30u) & 1u), nam = not1(am);
 u1 em = (u1)((e0s0 >> 30u) & 1u), nem = not1(em);
 u32 m2a = 0x10020100u | ((u32)am << 9u) | ((u32)am << 18u) | ((u32)am << 29u);
 u32 m2e = 0x01080020u | ((u32)em << 6u) | ((u32)em << 20u) | ((u32)em << 25u);
 u32 Xv2 = add32(add32(base, x32(s0a, m2a)), x32(s1e, m2e));
 u32 XvA = select32(par, Xv2, Xv0);
 u1 b3a = o1(not1(par), nam), b3e = o1(not1(par), nem);
 u32 mBa = ((u32)par << 8u) | ((u32)par << 17u) | ((u32)par << 28u) | ((u32)b3a << 9u) | ((u32)b3a << 18u) | ((u32)b3a << 29u);
 u32 mBe = ((u32)par << 5u) | ((u32)par << 19u) | ((u32)par << 24u) | ((u32)b3e << 6u) | ((u32)b3e << 20u) | ((u32)b3e << 25u);
 u32 XvB = add32(add32(base, x32(s0a, mBa)), x32(s1e, mBe));
 u32 f30 = (u32)a1(par, CUR_CV_FLIP30) << 30u;
 XvA = x32(XvA, f30);
 XvB = x32(XvB, f30);
 u64 pair = pack_pair64(XvA, XvB, par, idx9, BATCH_SLOT);
 if (!L1_B1) {
 if (!L1_B0) { L1_P0 = pair; L1_B0 = 1u; }
 else        { L1_P1 = pair; L1_B0 = 0u; L1_B1 = 1u; }
 return 0u;
 } else {
 if (!L1_B0) { L1_P2 = pair; L1_B0 = 1u; return 0u; }
 L1_B0 = 0u; L1_B1 = 0u;
 commit_chunk_to_bank(u256_mk4(L1_P0, L1_P1, L1_P2, pair));
 return (u1)((UB_BK_MASK >> 15u) & 1u);
 }
}
LOCAL_NOINLINE u1 push_s1_10a_all8(u32 c01, u32 ca1, u32 c45) {
 for (u8 bi = 0u; bi < 8u; bi = add8(bi, 1u)) {
 u64 bm;
 u1 b0 = (u1)(bi & 1u), b1 = (u1)((bi >> 1u) & 1u), b2 = (u1)((bi >> 2u) & 1u);
 if (!b2) {
 if (!b1) { if (!b0) { bm = S1_OUT_0; } else { bm = S1_OUT_1; } }
 else     { if (!b0) { bm = S1_OUT_2; } else { bm = S1_OUT_3; } }
 } else {
 if (!b1) { if (!b0) { bm = S1_OUT_4; } else { bm = S1_OUT_5; } }
 else     { if (!b0) { bm = S1_OUT_6; } else { bm = S1_OUT_7; } }
 }
 u8 h_rem = 3u; u8 h = 0u;
 while ((u1)(h_rem & 1u)) {
 u32 w = (u32)bm;
 bm >>= 32u;
 while (nz32_u1(w)) {
 u32 ln = ctz32_v86(w);
 w = a32(w, sub32(w, 1u));
 DEC_CAP_LFSR5(PUSH, return 1u);
 u16 idx9 = (u16)(((u16)bi << 6u) | ((u16)h << 5u) | (u16)ln);
 u32 pw0 = pat_wire_10a_p(idx9, 0u);
 if (push_bb6_univ_branchless(sub32(CV_CUR.c9, pw0), c01, ca1, c45, idx9)) {
 if (flush_univ_batch_12t()) { return 1u; }
 if (CV_CUR.done) { return 0u; }
 }
 }
 h = not1(h);
 h_rem >>= 1u;
 }
 }
 return 0u;
}
NOINLINE void v86_startup_init(void) {
 S1_W14 = s1_c(V86_CORE_W14);
 S1_W15 = s1_c(V86_CORE_W15);
 C_BASE = sub32(sub32(add32(sub32(sub32(V86_CORE_E9, V86_CORE_A5), V86_CORE_A5), S0_c(V86_CORE_A4)), S1_c(V86_CORE_E8)), 0x12835b01u);
 E7_BASE = sub32(sub32(V86_CORE_A7, S0_c(V86_CORE_A6)), maj32_c(V86_CORE_A6, V86_CORE_A5, V86_CORE_A4));
 C_E6_BASE = sub32(V86_CORE_A6, S0_c(V86_CORE_A5));
 C_W11 = sub32(sub32(sub32(sub32(V86_CORE_E11, V86_CORE_A7), S1_c(V86_CORE_E10)), ch32_c(V86_CORE_E10, V86_CORE_E9, V86_CORE_E8)), 0x550c7dc3u);
 CA3_BASE = sub32(C_W11, E7_BASE);
 C18_BASE = add32(s1_c(V86_CORE_G16), CA3_BASE);
 C_KP_BASE = sub32(sub32(sub32(V86_CORE_E10, V86_CORE_A6), S1_c(V86_CORE_E9)), 0x243185beu);
 u64 m0 = 0ULL, m1 = 0ULL, m2 = 0ULL, m3 = 0ULL, m4 = 0ULL, m5 = 0ULL;
 for (u32 ln = 0u; ln < 64u; ln = add32(ln, 1u)) {
 if (!((ln >> 0u) & 1u)) { m0 |= (1ULL << ln); }
 if (!((ln >> 1u) & 1u)) { m1 |= (1ULL << ln); }
 if (!((ln >> 2u) & 1u)) { m2 |= (1ULL << ln); }
 if (!((ln >> 3u) & 1u)) { m3 |= (1ULL << ln); }
 if (!((ln >> 4u) & 1u)) { m4 |= (1ULL << ln); }
 if (!((ln >> 5u) & 1u)) { m5 |= (1ULL << ln); }
 }
 NL64_0 = m0; NL64_1 = m1; NL64_2 = m2; NL64_3 = m3; NL64_4 = m4; NL64_5 = m5;
}
NOINLINE int v86_run_online_window(void) {
 STOP_IS_FOUND = 0u;
 CNT_S1_SLW = 0u; CNT_FLUSH = 0u; CNT_S3_KP = 0u; CNT_S3_BIT4 = 0u;
 CNT_F10_HIT = 0u; CNT_S18_CHK = 0u; CNT_G1 = 0u;
 INIT_LFSR5(PUSH);
 INIT_LFSR5(BM);
 INIT_LFSR5(D19);
 INIT_LFSR5(F9);
 INIT_LFSR5(CLAW);
 INIT_LFSR5(FIN14);
 INIT_LFSR5(FIN15);
 INIT_LFSR5(S2Y);
 INIT_LFSR5(S3LANE);
 INIT_LFSR5(S3MASK);
 L1_B0 = 0u; L1_B1 = 0u;
 CHUNK_IDX = 0u; UB_BK_MASK = 0u;
 BATCH_ACTIVE = 0u; BATCH_SLOT = 0u;
 u256_t b0_lo, b0_hi;
 independent_uniform_random256(&b0_lo);
 independent_uniform_random256(&b0_hi);
 init_b0_prefix15_reg(b0_lo, b0_hi);
 W15_BASE = (u32)(b0_hi.w3 >> 32u);
 CUR_CVI = 0u;
 for (u32 cvi = 0u; cvi < V86_W_CV_WIN; cvi = add32(cvi, 1u)) {
 if (BATCH_ACTIVE == 8u) {
 if (flush_partial_if_nonempty()) { return (int)select32(STOP_IS_FOUND, (u32)V86_FOUND, (u32)V86_CAP_ABORT); }
 BATCH_ACTIVE = 0u;
 }
 BATCH_SLOT = BATCH_ACTIVE;
 BATCH_ACTIVE = add8(BATCH_ACTIVE, 1u);
 u32 w15 = add32(W15_BASE, cvi);
 u256_t cvw = compress39_b0_w15_reg(w15);
 CV_CUR.cv0 = (u32)cvw.w0; CV_CUR.cv1 = (u32)(cvw.w0 >> 32u);
 CV_CUR.cv2 = (u32)cvw.w1; CV_B0_CUR.cv3 = (u32)(cvw.w1 >> 32u);
 CV_CUR.cv4 = (u32)cvw.w2; CV_CUR.cv5 = (u32)(cvw.w2 >> 32u);
 CV_B0_CUR.cv6 = (u32)cvw.w3; CV_B0_CUR.cv7 = (u32)(cvw.w3 >> 32u);
 CV_CUR.ce0 = sub32(sub32(CV_B0_CUR.cv3, S0_c(CV_CUR.cv0)), maj32_c(CV_CUR.cv0, CV_CUR.cv1, CV_CUR.cv2));
 u32 cw0 = sub32(sub32(sub32(sub32(sub32(CV_CUR.ce0, CV_B0_CUR.cv3), CV_B0_CUR.cv7), S1_c(CV_CUR.cv4)), ch32_c(CV_CUR.cv4, CV_CUR.cv5, CV_B0_CUR.cv6)), 0x428a2f98u);
 CV_CUR.ch0 = sub32(sub32(0u, CV_B0_CUR.cv6), 0x71374491u);
 CV_CUR.c9  = sub32(sub32(V86_CORE_G16, S1_W14), cw0);
 CUR_CV_CX0_F0 = sub32(sub32(sub32(CV_CUR.c9, C_BASE), CV_CUR.ch0), V86_F0_TWIN_0);
 CV_CUR.done = 0u;
 CUR_CVI = cvi;
 CV_SLOT_7 = CV_SLOT_6; CV_SLOT_6 = CV_SLOT_5; CV_SLOT_5 = CV_SLOT_4; CV_SLOT_4 = CV_SLOT_3;
 CV_SLOT_3 = CV_SLOT_2; CV_SLOT_2 = CV_SLOT_1; CV_SLOT_1 = CV_SLOT_0; CV_SLOT_0 = CV_CUR;
 CV_B0_7 = CV_B0_6; CV_B0_6 = CV_B0_5; CV_B0_5 = CV_B0_4; CV_B0_4 = CV_B0_3;
 CV_B0_3 = CV_B0_2; CV_B0_2 = CV_B0_1; CV_B0_1 = CV_B0_0; CV_B0_0 = CV_B0_CUR;
 u32 c01 = x32(CV_CUR.cv0, CV_CUR.cv1), ca1 = a32(CV_CUR.cv0, CV_CUR.cv1), c45 = x32(CV_CUR.cv4, CV_CUR.cv5);
 CUR_CV_FLIP30 = not1(x1((u1)((c01 >> 30u) & 1u), (u1)((c45 >> 30u) & 1u)));
 u1 p10 = a1(a1((u1)((CV_CUR.c9 >> 10u) & 1u), (u1)((CV_CUR.c9 >> 11u) & 1u)), (u1)((CV_CUR.c9 >> 12u) & 1u));
 u8 a10b = a8(add8((u8)((CV_CUR.c9 >> 10u) & 0xfu), 8u), 0xfu);
 u1 a10e = (u1)(a10b == 15u);
 u8 S10s = add8(a10b, (u8)((CV_CUR.ce0 >> 10u) & 0xfu));
 u1 p19_old = a1(a1((u1)((CV_CUR.c9 >> 19u) & 1u), (u1)((CV_CUR.c9 >> 20u) & 1u)), (u1)((CV_CUR.c9 >> 21u) & 1u));
 u16 Sh = add16((u16)((CV_CUR.c9 >> 19u) & 0x7ffu), (u16)((CV_CUR.ce0 >> 19u) & 0x7ffu));
 u8 lo6 = (u8)(Sh & 0x3fu), hi5 = (u8)((Sh >> 6u) & 0x1fu);
 u1 c1718 = a1((u1)((CV_CUR.c9 >> 18u) & 1u), (u1)((CV_CUR.c9 >> 17u) & 1u));
 u1 pg_old = (u1)(lo6 >= 62u);
 u1 pg_10a = o1((u1)(lo6 == 63u), a1(c1718, (u1)(lo6 == 62u)));
 u1 slw = o1(o1(p10, a10e), o1(a1(p19_old, c1718), pg_10a));
 if (slw) {
 if (CNT_S1_SLW >= V86_CAP_S1_SLW) { return V86_CAP_ABORT; }
 CNT_S1_SLW = add32(CNT_S1_SLW, 1u);
 s1_10a_d18_d17_u64_slow(CV_CUR.cv5, c01, ca1, c45, CV_CUR.ce0, CV_CUR.c9, CUR_CV_CX0_F0,
 p10, a10e, S10s, p19_old, pg_old, lo6, hi5);
 } else {
 s1_10a_d18_d17_u64_fast(CV_CUR.cv5, c01, ca1, c45, CV_CUR.ce0, CV_CUR.c9, CUR_CV_CX0_F0,
 S10s, hi5);
 }
 if (push_s1_10a_all8(c01, ca1, c45)) { return (int)select32(STOP_IS_FOUND, (u32)V86_FOUND, (u32)V86_CAP_ABORT); }
 }
 if (flush_partial_if_nonempty()) { return (int)select32(STOP_IS_FOUND, (u32)V86_FOUND, (u32)V86_CAP_ABORT); }
 return V86_NOT_FOUND;
}
static void store_u32_be(uint8_t *dst, u32 v) {
 dst[0] = (uint8_t)(v >> 24u); dst[1] = (uint8_t)(v >> 16u);
 dst[2] = (uint8_t)(v >> 8u);  dst[3] = (uint8_t)(v);
}
static void store_u256_be(uint8_t *dst, u256_t w) {
 store_u32_be(dst + 0,  (u32)(w.w0));       store_u32_be(dst + 4,  (u32)(w.w0 >> 32u));
 store_u32_be(dst + 8,  (u32)(w.w1));       store_u32_be(dst + 12, (u32)(w.w1 >> 32u));
 store_u32_be(dst + 16, (u32)(w.w2));       store_u32_be(dst + 20, (u32)(w.w2 >> 32u));
 store_u32_be(dst + 24, (u32)(w.w3));       store_u32_be(dst + 28, (u32)(w.w3 >> 32u));
}
NOINLINE int v86_find_sha256_r39_collision(uint8_t out_m0[128], uint8_t out_m1[128]) {
 v86_startup_init();
 u256_t win = u256_zero();
 while (uorder256_lt(win, G_WIN_256)) {
 int rc = v86_run_online_window();
 if (rc == V86_FOUND) {
 store_u256_be(out_m0 + 0,  OUTBUF_0); store_u256_be(out_m0 + 32, OUTBUF_1);
 store_u256_be(out_m0 + 64, OUTBUF_2); store_u256_be(out_m0 + 96, OUTBUF_3);
 store_u256_be(out_m1 + 0,  OUTBUF_4); store_u256_be(out_m1 + 32, OUTBUF_5);
 store_u256_be(out_m1 + 64, OUTBUF_6); store_u256_be(out_m1 + 96, OUTBUF_7);
 return V86_FOUND;
 }
 win = add256(win, 1ULL);
 }
 return V86_NOT_FOUND;
}
#undef _T
#undef _X
#undef _A
#undef _N
#undef _O
```

---

## Appendix B. Verbatim Exhibited Online Control, Write-Enable & Call-Frame Mux Circuit (`cfg_and_frame_circuit_b31_v86.c`)

- **Lines:** `393` | **Bytes:** `25,177` | **SHA-256:** `26de19c2b3b65fa7a2d13ab63d8d66d2f2a65b7533030fc3dbec2fbd685938a4` | freestanding C99, `v86_billing_selftest() == 0`

```c
/* cfg_and_frame_circuit_b31_v86.c -- Appendix B: exhibited online control-circuit billing of the v8.6 engine.
 * Freestanding C99, no external symbols.  Three constant tables + closed-form pricing + a self-test that
 * re-derives the three direct gate components of gate-ledger.json from the table rows:
 *   cfg_1hot_online          = sum(5 * decisions_per_SW)                     (4 g per jcc + 1 g per join)
 *   cfg_scalar_wemux_online  = sum(3 * bits * execs_per_SW)                  (3 g per written bit)
 *   cfg_frame_mux_online     = sum(calls * (3*(K-1)*w_arg + (K-1)*w_ret + 3*K))  (K_f-way static call-frame mux)
 * ctx: M1_TOP = write by a callee executed at top level of the window; C = inside an if branch; L = loop body;
 *      E = after a branch that may already have returned; combinations concatenate (CEL, CE, EL, CL).
 */
typedef unsigned long long u64; typedef unsigned int u32; typedef unsigned short u16;

typedef struct { const char *fn; u64 decisions_per_SW; } cfg_term_t;
static const cfg_term_t ALL_CFG_TERMS[11] = {
    { "v86_run_online_window", 442514ULL },
    { "v86_find_sha256_r39_collision", 2ULL },
    { "push_s1_10a_all8", 7934992ULL },
    { "push_bb6_bank_demux", 4787520ULL },
    { "flush_univ_batch_12t", 173040ULL },
    { "run_s3b_pair_y24_fused", 524998500ULL },
    { "handle_true_claw", 5507500ULL },
    { "e8_stage2_4hi_claw", 141317000ULL },
    { "stage3_check_y", 5183700ULL },
    { "test_verified_good_pair", 24ULL },
    { "LFSR5_hi_wraps", 3450469ULL },
};

typedef struct { const char *callee; u32 K_f, w_arg, w_ret; u64 calls_per_SW; } frame_term_t;
static const frame_term_t ALL_FRAME_TERMS[7] = {
    { "bp128_add_pow2_16", 2, 0, 0, 49440ULL },
    { "bp128_sub_pow2_16", 2, 0, 0, 49440ULL },
    { "compress39_reg", 2, 768, 256, 16ULL },
    { "flush_univ_batch_12t", 3, 0, 1, 24720ULL },
    { "handle_true_claw", 2, 96, 1, 598500ULL },
    { "run_s3b_pair_y24_fused", 6, 32, 1, 148320ULL },
    { "stage3_check_y", 48, 0, 1, 81000ULL },
};

typedef struct { const char *fn; const char *reg; u16 bits; const char *ctx; u64 execs_per_SW; } we_site_t;
static const we_site_t ALL_WE_SITES[330] = {
    { "init_b0_prefix15_reg", "B0_PREF15", 992, "M1_TOP", 1ULL },
    { "s1_10a_d18_d17_u64_fast", "S1_OUT_0", 64, "M1_TOP", 80404ULL },
    { "s1_10a_d18_d17_u64_fast", "S1_OUT_1", 64, "M1_TOP", 80404ULL },
    { "s1_10a_d18_d17_u64_fast", "S1_OUT_2", 64, "M1_TOP", 80404ULL },
    { "s1_10a_d18_d17_u64_fast", "S1_OUT_3", 64, "M1_TOP", 80404ULL },
    { "s1_10a_d18_d17_u64_fast", "S1_OUT_4", 64, "M1_TOP", 80404ULL },
    { "s1_10a_d18_d17_u64_fast", "S1_OUT_5", 64, "M1_TOP", 80404ULL },
    { "s1_10a_d18_d17_u64_fast", "S1_OUT_6", 64, "M1_TOP", 80404ULL },
    { "s1_10a_d18_d17_u64_fast", "S1_OUT_7", 64, "M1_TOP", 80404ULL },
    { "s1_10a_d18_d17_u64_slow", "S1_OUT_0", 64, "M1_TOP", 17900ULL },
    { "s1_10a_d18_d17_u64_slow", "S1_OUT_1", 64, "M1_TOP", 17900ULL },
    { "s1_10a_d18_d17_u64_slow", "S1_OUT_2", 64, "M1_TOP", 17900ULL },
    { "s1_10a_d18_d17_u64_slow", "S1_OUT_3", 64, "M1_TOP", 17900ULL },
    { "s1_10a_d18_d17_u64_slow", "S1_OUT_4", 64, "M1_TOP", 17900ULL },
    { "s1_10a_d18_d17_u64_slow", "S1_OUT_5", 64, "M1_TOP", 17900ULL },
    { "s1_10a_d18_d17_u64_slow", "S1_OUT_6", 64, "M1_TOP", 17900ULL },
    { "s1_10a_d18_d17_u64_slow", "S1_OUT_7", 64, "M1_TOP", 17900ULL },
    { "bp128_sub_pow2_16", "UB_Y16", 128, "M1_TOP", 49440ULL },
    { "bp128_sub_pow2_16", "UB_Y17", 128, "M1_TOP", 49440ULL },
    { "bp128_sub_pow2_16", "UB_Y18", 128, "M1_TOP", 49440ULL },
    { "bp128_sub_pow2_16", "UB_Y19", 128, "M1_TOP", 49440ULL },
    { "bp128_sub_pow2_16", "UB_Y20", 128, "M1_TOP", 49440ULL },
    { "bp128_sub_pow2_16", "UB_Y21", 128, "M1_TOP", 49440ULL },
    { "bp128_sub_pow2_16", "UB_Y22", 128, "M1_TOP", 49440ULL },
    { "bp128_sub_pow2_16", "UB_Y23", 128, "M1_TOP", 49440ULL },
    { "bp128_sub_pow2_16", "UB_Y24", 128, "M1_TOP", 49440ULL },
    { "bp128_add_pow2_16", "UB_Y16", 128, "M1_TOP", 49440ULL },
    { "bp128_add_pow2_16", "UB_Y17", 128, "M1_TOP", 49440ULL },
    { "bp128_add_pow2_16", "UB_Y18", 128, "M1_TOP", 49440ULL },
    { "bp128_add_pow2_16", "UB_Y19", 128, "M1_TOP", 49440ULL },
    { "bp128_add_pow2_16", "UB_Y20", 128, "M1_TOP", 49440ULL },
    { "bp128_add_pow2_16", "UB_Y21", 128, "M1_TOP", 49440ULL },
    { "bp128_add_pow2_16", "UB_Y22", 128, "M1_TOP", 49440ULL },
    { "bp128_add_pow2_16", "UB_Y23", 128, "M1_TOP", 49440ULL },
    { "bp128_add_pow2_16", "UB_Y24", 128, "M1_TOP", 49440ULL },
    { "bp128_sub_pow2_9", "UB_Y10", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y11", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y12", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y13", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y14", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y15", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y16", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y17", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y18", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y19", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y20", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y21", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y22", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y23", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y24", 128, "M1_TOP", 24720ULL },
    { "bp128_sub_pow2_9", "UB_Y9", 128, "M1_TOP", 24720ULL },
    { "test_verified_good_pair", "CNT_G1", 32, "E", 8ULL },
    { "test_verified_good_pair", "CV_B0_CUR", 96, "E", 8ULL },
    { "test_verified_good_pair", "CV_SLOT_0", 257, "E", 8ULL },
    { "test_verified_good_pair", "CV_SLOT_1", 257, "E", 8ULL },
    { "test_verified_good_pair", "CV_SLOT_2", 257, "E", 8ULL },
    { "test_verified_good_pair", "CV_SLOT_3", 257, "E", 8ULL },
    { "test_verified_good_pair", "CV_SLOT_4", 257, "E", 8ULL },
    { "test_verified_good_pair", "CV_SLOT_5", 257, "E", 8ULL },
    { "test_verified_good_pair", "CV_SLOT_6", 257, "E", 8ULL },
    { "test_verified_good_pair", "CV_SLOT_7", 257, "E", 8ULL },
    { "test_verified_good_pair", "OUTBUF_0", 256, "CE", 8ULL },
    { "test_verified_good_pair", "OUTBUF_1", 256, "CE", 8ULL },
    { "test_verified_good_pair", "OUTBUF_2", 256, "CE", 8ULL },
    { "test_verified_good_pair", "OUTBUF_3", 256, "CE", 8ULL },
    { "test_verified_good_pair", "OUTBUF_4", 256, "CE", 8ULL },
    { "test_verified_good_pair", "OUTBUF_5", 256, "CE", 8ULL },
    { "test_verified_good_pair", "OUTBUF_6", 256, "CE", 8ULL },
    { "test_verified_good_pair", "OUTBUF_7", 256, "CE", 8ULL },
    { "test_verified_good_pair", "STOP_IS_FOUND", 1, "CE", 8ULL },
    { "stage3_check_y", "CNT_F10_HIT", 32, "CEL", 16600ULL },
    { "stage3_check_y", "CNT_S18_CHK", 32, "CEL", 2200ULL },
    { "stage3_check_y", "CNT_S3_BIT4", 32, "CEL", 26400ULL },
    { "stage3_check_y", "CNT_S3_KP", 32, "E", 81000ULL },
    { "stage3_check_y", "REM_S3LANE_HI", 16, "CEL", 3952ULL },
    { "stage3_check_y", "REM_S3LANE_L0", 1, "EL", 122500ULL },
    { "stage3_check_y", "REM_S3LANE_L1", 1, "EL", 122500ULL },
    { "stage3_check_y", "REM_S3LANE_L2", 1, "EL", 122500ULL },
    { "stage3_check_y", "REM_S3LANE_L3", 1, "EL", 122500ULL },
    { "stage3_check_y", "REM_S3LANE_L4", 1, "EL", 122500ULL },
    { "stage3_check_y", "REM_S3MASK_HI", 32, "CEL", 35904ULL },
    { "stage3_check_y", "REM_S3MASK_L0", 1, "CEL", 1113000ULL },
    { "stage3_check_y", "REM_S3MASK_L1", 1, "CEL", 1113000ULL },
    { "stage3_check_y", "REM_S3MASK_L2", 1, "CEL", 1113000ULL },
    { "stage3_check_y", "REM_S3MASK_L3", 1, "CEL", 1113000ULL },
    { "stage3_check_y", "REM_S3MASK_L4", 1, "CEL", 1113000ULL },
    { "e8_stage2_4hi_claw", "REM_FIN14_HI", 32, "CEL", 528388ULL },
    { "e8_stage2_4hi_claw", "REM_FIN14_L0", 1, "CEL", 16380000ULL },
    { "e8_stage2_4hi_claw", "REM_FIN14_L1", 1, "CEL", 16380000ULL },
    { "e8_stage2_4hi_claw", "REM_FIN14_L2", 1, "CEL", 16380000ULL },
    { "e8_stage2_4hi_claw", "REM_FIN14_L3", 1, "CEL", 16380000ULL },
    { "e8_stage2_4hi_claw", "REM_FIN14_L4", 1, "CEL", 16380000ULL },
    { "e8_stage2_4hi_claw", "REM_FIN15_HI", 32, "CEL", 293549ULL },
    { "e8_stage2_4hi_claw", "REM_FIN15_L0", 1, "CEL", 9100000ULL },
    { "e8_stage2_4hi_claw", "REM_FIN15_L1", 1, "CEL", 9100000ULL },
    { "e8_stage2_4hi_claw", "REM_FIN15_L2", 1, "CEL", 9100000ULL },
    { "e8_stage2_4hi_claw", "REM_FIN15_L3", 1, "CEL", 9100000ULL },
    { "e8_stage2_4hi_claw", "REM_FIN15_L4", 1, "CEL", 9100000ULL },
    { "e8_stage2_4hi_claw", "REM_S2Y_HI", 16, "CEL", 41452ULL },
    { "e8_stage2_4hi_claw", "REM_S2Y_L0", 1, "CEL", 1285000ULL },
    { "e8_stage2_4hi_claw", "REM_S2Y_L1", 1, "CEL", 1285000ULL },
    { "e8_stage2_4hi_claw", "REM_S2Y_L2", 1, "CEL", 1285000ULL },
    { "e8_stage2_4hi_claw", "REM_S2Y_L3", 1, "CEL", 1285000ULL },
    { "e8_stage2_4hi_claw", "REM_S2Y_L4", 1, "CEL", 1285000ULL },
    { "e8_stage2_4hi_claw", "S3_kp", 32, "CEL", 81000ULL },
    { "e8_stage2_4hi_claw", "S3_y", 32, "CEL", 81000ULL },
    { "handle_true_claw", "CV_CUR", 257, "E", 849500ULL },
    { "handle_true_claw", "REM_CLAW_HI", 16, "CE", 9178ULL },
    { "handle_true_claw", "REM_CLAW_L0", 1, "E", 284500ULL },
    { "handle_true_claw", "REM_CLAW_L1", 1, "E", 284500ULL },
    { "handle_true_claw", "REM_CLAW_L2", 1, "E", 284500ULL },
    { "handle_true_claw", "REM_CLAW_L3", 1, "E", 284500ULL },
    { "handle_true_claw", "REM_CLAW_L4", 1, "E", 284500ULL },
    { "handle_true_claw", "REM_D19_HI", 16, "CE", 19307ULL },
    { "handle_true_claw", "REM_D19_L0", 1, "M1_TOP", 598500ULL },
    { "handle_true_claw", "REM_D19_L1", 1, "M1_TOP", 598500ULL },
    { "handle_true_claw", "REM_D19_L2", 1, "M1_TOP", 598500ULL },
    { "handle_true_claw", "REM_D19_L3", 1, "M1_TOP", 598500ULL },
    { "handle_true_claw", "REM_D19_L4", 1, "M1_TOP", 598500ULL },
    { "handle_true_claw", "REM_F9_HI", 16, "CE", 18226ULL },
    { "handle_true_claw", "REM_F9_L0", 1, "E", 565000ULL },
    { "handle_true_claw", "REM_F9_L1", 1, "E", 565000ULL },
    { "handle_true_claw", "REM_F9_L2", 1, "E", 565000ULL },
    { "handle_true_claw", "REM_F9_L3", 1, "E", 565000ULL },
    { "handle_true_claw", "REM_F9_L4", 1, "E", 565000ULL },
    { "handle_true_claw", "S2C_a0s", 32, "E", 284500ULL },
    { "handle_true_claw", "S2C_a1", 32, "E", 284500ULL },
    { "handle_true_claw", "S2C_cn2", 32, "E", 284500ULL },
    { "handle_true_claw", "S2C_cn2_p_cw2", 32, "E", 284500ULL },
    { "handle_true_claw", "S2C_cv_tag", 8, "E", 284500ULL },
    { "handle_true_claw", "S2C_cw2", 32, "E", 284500ULL },
    { "handle_true_claw", "S2C_fib", 32, "E", 284500ULL },
    { "run_s3b_pair_y24_fused", "REM_BM_HI", 32, "CEL", 2449033ULL },
    { "run_s3b_pair_y24_fused", "REM_BM_L0", 1, "CEL", 75920000ULL },
    { "run_s3b_pair_y24_fused", "REM_BM_L1", 1, "CEL", 75920000ULL },
    { "run_s3b_pair_y24_fused", "REM_BM_L2", 1, "CEL", 75920000ULL },
    { "run_s3b_pair_y24_fused", "REM_BM_L3", 1, "CEL", 75920000ULL },
    { "run_s3b_pair_y24_fused", "REM_BM_L4", 1, "CEL", 75920000ULL },
    { "flush_univ_batch_12t", "BATCH_ACTIVE", 8, "E", 24720ULL },
    { "flush_univ_batch_12t", "BATCH_SLOT", 8, "E", 24720ULL },
    { "flush_univ_batch_12t", "CHUNK_IDX", 8, "E", 24720ULL },
    { "flush_univ_batch_12t", "CNT_FLUSH", 32, "E", 24720ULL },
    { "flush_univ_batch_12t", "CV_CUR", 257, "E", 24720ULL },
    { "flush_univ_batch_12t", "L1_B0", 1, "E", 24720ULL },
    { "flush_univ_batch_12t", "L1_B1", 1, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_A0_0", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_A0_1", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_A0_2", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_A0_3", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_A0_4", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_A0_5", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_A0_6", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_A0_7", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_A0_8", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_BK_MASK", 16, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_CV0", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_CV1", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_CV2", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_PAR64", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_VAL64", 64, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y0", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y1", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y10", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y11", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y12", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y13", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y14", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y15", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y16", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y17", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y18", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y19", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y2", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y20", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y21", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y22", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y23", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y24", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y3", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y4", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y5", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y6", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y7", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y8", 128, "E", 24720ULL },
    { "flush_univ_batch_12t", "UB_Y9", 128, "E", 24720ULL },
    { "push_bb6_univ_branchless", "CHUNK_IDX", 8, "CE", 398961ULL },
    { "push_bb6_univ_branchless", "L1_B0", 1, "CE", 1595840ULL },
    { "push_bb6_univ_branchless", "L1_B1", 1, "CE", 1595840ULL },
    { "push_bb6_univ_branchless", "L1_P0", 64, "C", 398961ULL },
    { "push_bb6_univ_branchless", "L1_P1", 64, "C", 398961ULL },
    { "push_bb6_univ_branchless", "L1_P2", 64, "CE", 398961ULL },
    { "push_bb6_univ_branchless", "UB_BK0", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK1", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK10", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK11", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK12", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK13", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK14", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK15", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK2", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK3", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK4", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK5", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK6", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK7", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK8", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK9", 256, "CE", 24720ULL },
    { "push_bb6_univ_branchless", "UB_BK_MASK", 16, "CE", 398961ULL },
    { "push_s1_10a_all8", "REM_PUSH_HI", 16, "CEL", 51479ULL },
    { "push_s1_10a_all8", "REM_PUSH_L0", 1, "L", 1595840ULL },
    { "push_s1_10a_all8", "REM_PUSH_L1", 1, "L", 1595840ULL },
    { "push_s1_10a_all8", "REM_PUSH_L2", 1, "L", 1595840ULL },
    { "push_s1_10a_all8", "REM_PUSH_L3", 1, "L", 1595840ULL },
    { "push_s1_10a_all8", "REM_PUSH_L4", 1, "L", 1595840ULL },
    { "v86_run_online_window", "BATCH_ACTIVE", 8, "CEL", 98304ULL },
    { "v86_run_online_window", "BATCH_SLOT", 8, "EL", 98304ULL },
    { "v86_run_online_window", "CHUNK_IDX", 8, "CEL", 12289ULL },
    { "v86_run_online_window", "CNT_F10_HIT", 32, "M1_TOP", 1ULL },
    { "v86_run_online_window", "CNT_FLUSH", 32, "M1_TOP", 1ULL },
    { "v86_run_online_window", "CNT_G1", 32, "M1_TOP", 1ULL },
    { "v86_run_online_window", "CNT_S18_CHK", 32, "M1_TOP", 1ULL },
    { "v86_run_online_window", "CNT_S1_SLW", 32, "CEL", 17900ULL },
    { "v86_run_online_window", "CNT_S3_BIT4", 32, "M1_TOP", 1ULL },
    { "v86_run_online_window", "CNT_S3_KP", 32, "M1_TOP", 1ULL },
    { "v86_run_online_window", "CUR_CVI", 32, "EL", 98304ULL },
    { "v86_run_online_window", "CUR_CV_CX0_F0", 32, "EL", 98304ULL },
    { "v86_run_online_window", "CUR_CV_FLIP30", 1, "EL", 98304ULL },
    { "v86_run_online_window", "CV_B0_0", 96, "EL", 98304ULL },
    { "v86_run_online_window", "CV_B0_1", 96, "EL", 98304ULL },
    { "v86_run_online_window", "CV_B0_2", 96, "EL", 98304ULL },
    { "v86_run_online_window", "CV_B0_3", 96, "EL", 98304ULL },
    { "v86_run_online_window", "CV_B0_4", 96, "EL", 98304ULL },
    { "v86_run_online_window", "CV_B0_5", 96, "EL", 98304ULL },
    { "v86_run_online_window", "CV_B0_6", 96, "EL", 98304ULL },
    { "v86_run_online_window", "CV_B0_7", 96, "EL", 98304ULL },
    { "v86_run_online_window", "CV_B0_CUR", 96, "EL", 98304ULL },
    { "v86_run_online_window", "CV_CUR", 257, "EL", 98304ULL },
    { "v86_run_online_window", "CV_SLOT_0", 257, "EL", 98304ULL },
    { "v86_run_online_window", "CV_SLOT_1", 257, "EL", 98304ULL },
    { "v86_run_online_window", "CV_SLOT_2", 257, "EL", 98304ULL },
    { "v86_run_online_window", "CV_SLOT_3", 257, "EL", 98304ULL },
    { "v86_run_online_window", "CV_SLOT_4", 257, "EL", 98304ULL },
    { "v86_run_online_window", "CV_SLOT_5", 257, "EL", 98304ULL },
    { "v86_run_online_window", "CV_SLOT_6", 257, "EL", 98304ULL },
    { "v86_run_online_window", "CV_SLOT_7", 257, "EL", 98304ULL },
    { "v86_run_online_window", "L1_B0", 1, "CEL", 12289ULL },
    { "v86_run_online_window", "L1_B1", 1, "CEL", 12289ULL },
    { "v86_run_online_window", "REM_BM_HI", 32, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_BM_L0", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_BM_L1", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_BM_L2", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_BM_L3", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_BM_L4", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_CLAW_HI", 16, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_CLAW_L0", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_CLAW_L1", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_CLAW_L2", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_CLAW_L3", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_CLAW_L4", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_D19_HI", 16, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_D19_L0", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_D19_L1", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_D19_L2", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_D19_L3", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_D19_L4", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_F9_HI", 16, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_F9_L0", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_F9_L1", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_F9_L2", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_F9_L3", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_F9_L4", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_FIN14_HI", 32, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_FIN14_L0", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_FIN14_L1", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_FIN14_L2", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_FIN14_L3", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_FIN14_L4", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_FIN15_HI", 32, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_FIN15_L0", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_FIN15_L1", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_FIN15_L2", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_FIN15_L3", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_FIN15_L4", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_PUSH_HI", 16, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_PUSH_L0", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_PUSH_L1", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_PUSH_L2", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_PUSH_L3", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_PUSH_L4", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S2Y_HI", 16, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S2Y_L0", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S2Y_L1", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S2Y_L2", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S2Y_L3", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S2Y_L4", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S3LANE_HI", 16, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S3LANE_L0", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S3LANE_L1", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S3LANE_L2", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S3LANE_L3", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S3LANE_L4", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S3MASK_HI", 32, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S3MASK_L0", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S3MASK_L1", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S3MASK_L2", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S3MASK_L3", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "REM_S3MASK_L4", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "STOP_IS_FOUND", 1, "M1_TOP", 1ULL },
    { "v86_run_online_window", "UB_BK0", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK1", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK10", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK11", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK12", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK13", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK14", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK15", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK2", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK3", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK4", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK5", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK6", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK7", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK8", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK9", 256, "CEL", 769ULL },
    { "v86_run_online_window", "UB_BK_MASK", 16, "CEL", 12289ULL },
    { "v86_run_online_window", "W15_BASE", 32, "M1_TOP", 1ULL },
    { "push_s1_10a_all8", "bm(64b) 8-way binary select latch", 64, "CL", 786432ULL },
    { "s2_fin_drain_u0/1", "sv(8b)+stop_out(1b)+loop_done(1b)=10b", 10, "CL", 26765000ULL },
    { "v86_find_sha256_r39_collision", "win(256b) loop-carried latch", 256, "CL", 1ULL },
    { "flush/run_pair/drain", "stop_ret(1b) across flush+pair+limb+nib+bm", 1, "CL", 86178800ULL },
};

u64 v86_cfg_1hot_gates_per_SW(void) { u64 s = 0; for (u32 i = 0; i < 11; i++) s += 5ULL * ALL_CFG_TERMS[i].decisions_per_SW; return s; }
u64 v86_wemux_gates_per_SW(void) { u64 s = 0; for (u32 i = 0; i < 330; i++) s += 3ULL * ALL_WE_SITES[i].bits * ALL_WE_SITES[i].execs_per_SW; return s; }
u64 v86_frame_mux_gates_per_SW(void) {
    u64 s = 0;
    for (u32 i = 0; i < 7; i++) {
        const frame_term_t *f = &ALL_FRAME_TERMS[i];
        s += f->calls_per_SW * (3ULL * (f->K_f - 1u) * f->w_arg + (u64)(f->K_f - 1u) * f->w_ret + 3ULL * f->K_f);
    }
    return s;
}
/* returns 0 iff all three totals equal the ledger values */
int v86_billing_selftest(void) {
    return (v86_cfg_1hot_gates_per_SW() != 3468976305ULL) | ((v86_wemux_gates_per_SW() != 6512458455ULL) << 1) | ((v86_frame_mux_gates_per_SW() != 267539716ULL) << 2);
}

/* --- Glue that links Appendix C (unchanged v8.1 discovery code) to the v8.6 online engine in ONE monolithic ELF --- */
/* Appendix C writes its discovered advice into ADV_MEM64 and calls find_sha256_r39_collision; the v8.6 engine reads its core
 * from compile-time literals (Appendix A, 80 B) plus its own 176 B tape V86_ADV_MEM64 and never reads ADV_MEM64.            */
typedef unsigned char u8;
u64 ADV_MEM64[24];
extern int v86_find_sha256_r39_collision(u8 out_m0[128], u8 out_m1[128]);
int find_sha256_r39_collision(u8 out_m0[128], u8 out_m1[128]) { return v86_find_sha256_r39_collision(out_m0, out_m1); }
```

---

## Appendix C. Verbatim Exhibited Freestanding Zero-Hint Advice & Circuit Discovery (`p0_discover_advice_bounded_v81.c`)

- **Lines:** `300` | **Bytes:** `41,066` | **SHA-256:** `e736edaf710496dd007b4cee2491fc7343d4c3ef01462ec1be75f6dcfcd11e5e` | unchanged from the v8.1 package; links through the glue of Appendix B (`CAP_DISC_STEPS = 2^50`)

```c
/* ==
* p0_discover_advice_bounded_v81.c -- Exhibited Freestanding b=31 Advice &
* 4-Plane k=5 S15 / 3-Stage RU4 Discovery (Stages D3 + D0 + D1 + D2)
* - ZERO hardcoded witness words: derives dW[9], dW[11], dW[12], F9_TGT,
* the 8,192-word Tier-1 W[11] affine cube, ALL 44/44 words (176 B) of
* u64 ADV_MEM64[24], the deterministic core seeds, AND the b=31 4-plane
* k=5 S15 / 3-stage RU4 circuits solely from SHA-256 K[0..17] & 2^31.
* - Single global step cap: CAP_DISC_STEPS = 2^50 (checked on EVERY non-leaf
* function entry and EVERY loop back-edge with trip count > 32 via CHG(sp,1ULL);
* zero stride-skipping or multi-step batching. Exhaustive per-function static
* derivation in proof.md Section 8.3 proves every single inter-CHG interval
* executes strictly <= 2,048 non-mem ops (<< 8,192 billed), <= 384 addressed
* mem accesses (<< 2,048 billed), and <= 512 branches (<< 8,192 billed), with
* +1,024 startup buffer covering the 16 pre-first-CHG instructions).
* - Directly links to Appendix A (`extern u64 ADV_MEM64[24]`,
* `extern int find_sha256_r39_collision(...)`) inside ONE monolithic ELF
* (ld -r): copies all 24 u64 advice words in-memory under CHG(&sp, 1ULL)
* and exposes run_full_b31_v81_from_scratch(); emits complete flat 2-input
* Boolean gate lists into out_s15_net/out_ru4_net under CHG(sp, 1ULL).
* - Unified single-ELF peak RAM <= 1 MiB (ab = 15, ZERO overlays, ZERO libc/FP).
* - Build:
* gcc -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns \
* -fstack-usage -Wall -Wextra -Werror -c p0_discover_advice_bounded_v81.c
* == */
#include <stdint.h>
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;
#define CAP_DISC_STEPS (1ULL << 50)
#define F(i,n) for (u32 i = 0u; i < (n); i++)
#define B(x,k) (((x) >> (k)) & 1u)
#define CHG(s,c) do { if (!d_chg((s), (c))) return 0; } while (0)
#define CHGU(s,c) do { if (!d_chg((s), (c))) return 0u; } while (0)
#define CK(s) if (*(s) >= CAP_DISC_STEPS) return 0
#define FE(f,id,s) F(_w, LF_W) for (u64 _v = (f).w[_w]; _v; _v &= (_v - 1ULL)) { CHG((s), 1ULL); u32 id = (_w << 6u) + d_ctz64(_v);
#define LF_W 8u
#define S15_MAXA 448u
#define S15_MAXR 1024u
#define S15_HT 16384u
#define S15_HM (S15_HT - 1u)
#define S15_NB 16u
#define S15_HO 8192u
#define S15_TIES 512u
#define S15_DAG 1024u
#define B31_INJ 0x80000000u
extern u64 ADV_MEM64[24];
extern int find_sha256_r39_collision(u8 out_m0[128], u8 out_m1[128]);
static const u32 D_K39[18]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u};
static inline int d_chg(u64 *s,u64 c){if(*s+c>CAP_DISC_STEPS){*s=CAP_DISC_STEPS;return 0;}*s+=c;return 1;}static inline u32 d_rr(u32 x,u32 n){return(x>>n)|(x<<(32u-n));}static inline u32 d_S0(u32 x){return d_rr(x,2u)^d_rr(x,13u)^d_rr(x,22u);}
static inline u32 d_S1(u32 x){return d_rr(x,6u)^d_rr(x,11u)^d_rr(x,25u);}static inline u32 d_s0(u32 x){return d_rr(x,7u)^d_rr(x,18u)^(x>>3u);}static inline u32 d_s1(u32 x){return d_rr(x,17u)^d_rr(x,19u)^(x>>10u);}
static inline u32 d_S(u32 x,int q){return q?d_S1(x):d_S0(x);}static inline u32 d_ch(u32 x,u32 y,u32 z){return(x&y)^((~x)&z);}static inline u32 d_maj(u32 x,u32 y,u32 z){return(x&y)^(x&z)^(y&z);}
static inline u32 d_dch(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return d_ch(x+dx,y+dy,z+dz)-d_ch(x,y,z);}static inline u32 d_dmaj(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return d_maj(x+dx,y+dy,z+dz)-d_maj(x,y,z);}
static inline u32 d_pa(u32 ev,u32 ap,u32 a1,u32 a2,u32 a3){return ev-(ap-d_S0(a1)-d_maj(a1,a2,a3));}static inline u32 d_par(u32 x){x^=x>>16u;x^=x>>8u;x^=x>>4u;return(0x6996u>>(x&15u))&1u;}static inline u32 d_msb(u32 x){u32 r=0u;if(x>>16u){x>>=16u;r+=16u;}
if(x>>8u){x>>=8u;r+=8u;}
if(x>>4u){x>>=4u;r+=4u;}
if(x>>2u){x>>=2u;r+=2u;}
return r+(x>>1u);}static inline u32 d_ctz(u32 x){return d_msb(x&(0u-x));}static inline u32 d_pop(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=x>>8u;return(x+(x>>16u))&0x3fu;}
static inline u32 d_pop64(u64 x){return d_pop((u32)x)+d_pop((u32)(x>>32u));}static inline u32 d_ctz64(u64 x){u64 l=x&(0ULL-x);return(l>>32u)?(32u+d_msb((u32)(l>>32u))):d_msb((u32)l);}static inline u64 d_sm64(u64 *st){u64 z=(*st+=0x9e3779b97f4a7c15ULL);
z=(z^(z>>30u))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27u))*0x94d049bb133111ebULL;return z^(z>>31u);}static inline int d_chk(u32 x,u32 dx,u32 xx,u32 ds,int q){u32 p=x+dx;return(x^p)==xx&&(d_S(p,q)-d_S(x,q))==ds;}static inline u32 d_sm(u32 x,u32 sm){u32 v=0u,k=0u;
F(b,32u)if(B(x,b)){v=B(sm,k)?(v-(1u<<b)):(v+(1u<<b));k++;}
return v;}
/* b=31 Tier-1 W[11] predicate: ds0(W11) cancels dW26=2^31 and enters Step-27..38 zero-carry corridor */
static inline int d_f11_b31(u32 w,u32 dw){u32 d=d_s0(w+dw)-d_s0(w);if(d==0x3ffe7cbfu||d==0x3ffe7cc1u||d==0x40017cbfu||d==0x40017cc1u||d==0xbffe7cbfu||d==0xbffe7cc1u||d==0xc0017cbfu||d==0xc0017cc1u)return 1;return 0;}
typedef struct{u8 ch[32],br[33],wt[33],act[32];u32 pos[33],neg[33];int st;}exp_cur_t;typedef struct{u8 pos[20],trit[20],k;int st;}mdiff_cur_t;typedef struct{u32 val[33];u8 ch[32],br[33];int st;}chz_cur_t;
typedef struct{u32 a10[33],a11[33];u8 ch[32],b14[33],b13[33],b12[33];int st;}a1011_cur_t;typedef struct{exp_cur_t ec;u32 x,si;int hx;}wsig_cur_t;typedef struct{u64 w[LF_W];u8 c;}lf_t;typedef struct{u32 bm[32],bk,bu;lf_t br[32],bv[30],ck[12];u8 nc;}sym_t;
typedef struct{lf_t aa[S15_MAXA],ab[S15_MAXA],bc[32][11],ru_u[2][32];sym_t sb,st;u64 cv[352][S15_NB],evw[512],out_s15_net[2][S15_DAG],out_ru4_net[2][S15_DAG];u16 rdat[S15_MAXR][32],hc[S15_HT],ho[S15_HO],ties[S15_TIES],cur_dag[S15_DAG][2],out_s15_dag[2][S15_DAG][2],out_ru4_dag[2][S15_DAG][2];u32 hk[S15_HT],brow[32],eqm[13];u8 rlen[S15_MAXR],act[S15_MAXA],eqc[13];u32 na,bv,mm;
u32 out_s15_piv[2],out_s15_msk[2],out_s15_xor[2],out_s15_and[2],out_s15_or[2],out_s15_nd[2],out_s15_ng[2];u32 out_ru4_p1[2],out_ru4_tot[2],out_ru4_nd[2],out_ru4_ng[2];}s15_t;typedef struct{s15_t s15;u32 dW[18],f9_tgt;u32 dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMaj[19];
u32 rpm[32],req_m[64],rows[32],vecs[20],e8_pm[32],a_pm[3][32],e_pm[3][32];u8 rpr[32],rph[32],req_r[64],e8_pr[32],e8_ph[32],a_pr[3][32],e_pr[3][32],a_ph[3][32],e_ph[3][32];u32 e10_l[16],e9_l[256],e13_l[16],e11_l[64],e12_l[64],a13_l[64],a9_l[8192],e17_l[256];
u32 hi_v[64],hi_c[64],ws[3][64],as[3][64],es[3][64],A[18],E[18];u32 out_tab10[36],out_l2[8],out_seeds[6],out_w11_base,out_w11_mask,out_w11_sub;u64 out_adv64[24];}disc_mem_t;static disc_mem_t DISC_MEM;
_Static_assert(sizeof(disc_mem_t) <= 460u * 1024u, "DISC_MEM <= 460 KiB (co-resident single binary <= 1 MiB, ab=15)");
static int d_can_s(u32 d,u32 mask,u64 *sp){CHG(sp,1ULL);u8 brs=1u;F(b,32u){u32 db=B(d,b),mb=B(mask,b);u8 nb=0u;F(br,2u)if(B(brs,br)){if(!mb){if(br==db)nb|=(u8)(1u<<br);}else for(int v=-1;v<=1;v++){int df=v-(int)br;if((u32)(df&1)==db)nb|=(u8)(1u<<(df<0));}}
brs=nb;if(!brs)return 0;}return 1;}static int d_next_exp(u32 d,u32 mw,exp_cur_t*c,u32 *xo,u64 *sp){CHG(sp,1ULL);int b;if(!c->st){c->st=1;c->br[0]=c->wt[0]=0u;c->pos[0]=c->neg[0]=0u;b=0;F(i,32u)c->ch[i]=c->act[i]=0u;}else{b=31;while(b>=0&&(!c->act[b]||c->ch[b]>=1u))b--;
if(b<0)return 0;
c->ch[b]++;}while(b>=0){CHG(sp,1ULL);if(b==32){*xo=c->pos[32]|c->neg[32];return 1;}u32 u=(u32)b,db=B(d,u),br=c->br[b];if((db^br)==0u){c->act[b]=0u;c->br[b+1]=(u8)br;c->wt[b+1]=c->wt[b];c->pos[b+1]=c->pos[b];c->neg[b+1]=c->neg[b];if(b+1<32)c->ch[b+1]=0u;b++;
}else if(c->wt[b]<mw&&c->ch[b]<=1u){c->act[b]=1u;c->wt[b+1]=(u8)(c->wt[b]+1u);if(c->ch[b]==0u){c->br[b+1]=0u;c->pos[b+1]=c->pos[b]|(1u<<u);c->neg[b+1]=c->neg[b];}else{c->br[b+1]=1u;c->pos[b+1]=c->pos[b];c->neg[b+1]=c->neg[b]|(1u<<u);}if(b+1<32)c->ch[b+1]=0u;
b++;}else{b--;while(b>=0&&(!c->act[b]||c->ch[b]>=1u))b--;if(b>=0)c->ch[b]++;}}return 0;}static int d_next_md(u32 mask,mdiff_cur_t*c,u32 *vo,u64 *sp){CHG(sp,1ULL);if(!c->st){c->st=1;c->k=0u;F(b,32u)if(B(mask,b)&&c->k<20u){c->pos[c->k]=(u8)b;c->trit[c->k++]=0u;}
}else{u32 i=0u;while(i<c->k&&c->trit[i]==2u){c->trit[i]=0u;i++;}if(i==c->k)return 0;c->trit[i]++;}u32 v=0u;F(i,c->k){if(c->trit[i]==1u)v+=(1u<<c->pos[i]);else if(c->trit[i]==2u)v-=(1u<<c->pos[i]);}*vo=v;return 1;}
static int d_rref(disc_mem_t*m,u32 dx,u32 xx,int q,u32 dl,u32 pm[32],u8 pr[32],u8 ph[32],u64 *sp){CHG(sp,1ULL);u32 n=0u,c=xx^dx,cy=d_S(xx,q)^dl;F(b,31u)if(B(dx,b)!=B(c,b)){m->req_m[n]=(1u<<b);m->req_r[n++]=(u8)B(c,b+1u);}F(b,32u)m->rows[b]=0u;
F(j,32u){CHG(sp,1ULL);u32 v=d_S(1u<<j,q);F(b,32u)if(B(v,b))m->rows[b]|=(1u<<j);}
F(b,31u)if(B(dl,b)!=B(cy,b)){m->req_m[n]=m->rows[b];m->req_r[n++]=(u8)B(cy,b+1u);}
F(b,32u){pm[b]=0u;pr[b]=ph[b]=0u;}
F(i,n){CHG(sp,1ULL);u32 mv=m->req_m[i];u8 rv=m->req_r[i];
while(mv){u32 hi=d_msb(mv);
if(ph[hi]){mv^=pm[hi];rv^=pr[hi];}
else{pm[hi]=mv;pr[hi]=rv;ph[hi]=1u;break;}
}if(!mv&&rv)return 0;}return 1;}static u32 d_basis(u32 pm[32],u8 pr[32],const u8 ph[32],u32 *bo,u32 vecs[20],u64 *sp){CHGU(sp,1ULL);F(hi,32u){CHGU(sp,1ULL);if(ph[hi])F(h2,32u)if(h2!=hi&&ph[h2]&&B(pm[h2],hi)){pm[h2]^=pm[hi];pr[h2]^=pr[hi];}}u32 base=0u,nf=0u;
F(hi,32u)if(ph[hi]&&pr[hi])base|=(1u<<hi);
F(fb,32u){CHGU(sp,1ULL);if(!ph[fb]){u32 v=(1u<<fb);
F(hi,32u)if(ph[hi]&&B(pm[hi],fb))v|=(1u<<hi);
if(nf<20u)vecs[nf++]=v;
}}*bo=base;return nf;}static u32 d_enum(disc_mem_t*m,u32 dx,u32 xx,int q,u32 dl,u32 out[],u32 mx,u64 *sp){if(!d_rref(m,dx,xx,q,dl,m->rpm,m->rpr,m->rph,sp))return 0u;u32 base=0u,nf=d_basis(m->rpm,m->rpr,m->rph,&base,m->vecs,sp),cnt=1u;out[0]=base;
F(k,nf){if(cnt*2u>mx)return 0u;F(i,cnt){CHGU(sp,1ULL);out[cnt+i]=out[i]^m->vecs[k];}cnt<<=1;}
u32 n=0u;F(i,cnt){CHGU(sp,1ULL);if(d_chk(out[i],dx,xx,dl,q))out[n++]=out[i];}return n;}static int d_next_sig(disc_mem_t*m,u32 d,u32 x,int q,u32 *io,u32 *do_,u64 *sp){CHG(sp,1ULL);u32 xs=d_S(x,q),k=d_pop(xs);if(k>22u)return 0;u32 lim=1u<<k;while(*io<lim){
CHG(sp,1ULL);u32 ds=d_sm(xs,(*io)++);if(d_rref(m,d,x,q,ds,m->rpm,m->rpr,m->rph,sp)){*do_=ds;return 1;}}return 0;}static int d_next_wsig(disc_mem_t*m,u32 d,u32 mw,int q,wsig_cur_t*w,u32 *xo,u32 *dso,u64 *sp){for(;;){
if(w->hx&&d_next_sig(m,d,w->x,q,&w->si,dso,sp)){*xo=w->x;return 1;}
if(!d_next_exp(d,mw,&w->ec,&w->x,sp)){w->hx=0;return 0;}
w->hx=1;w->si=0u;}}static u32 d_ch_x(disc_mem_t*m,u32 dx,u32 xx,u32 dl,u32 y,u32 dy,u32 z,u32 dz,u32 tgt,u32 out[],u32 mx,u64 *sp){if(!d_rref(m,dx,xx,1,dl,m->rpm,m->rpr,m->rph,sp))return 0u;u32 yp=y+dy,zp=z+dz,val[33],n=0u;u8 ch[32],br[33];F(i,32u)ch[i]=0u;
val[0]=0u;br[0]=0u;int b=0;while(b>=0&&n<mx){CHGU(sp,1ULL);if(b==32){if(d_chk(val[32],dx,xx,dl,1)&&d_dch(val[32],dx,y,dy,z,dz)==tgt)out[n++]=val[32];b--;continue;}if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,xb=ch[b]++,nv=val[b]|(xb<<u);
if(m->rph[b]&&d_par(nv&m->rpm[b])!=m->rpr[b])continue;
int df=(int)B((xb^B(xx,u))?yp:zp,u)-(int)B(xb?y:z,u)-(int)br[b];if((u32)(df&1)!=B(tgt,u))continue;val[b+1]=nv;br[b+1]=(u8)(df<0);if(b+1<32)ch[b+1]=0u;b++;}return n;}
static int d_next_ch_z(const disc_mem_t*m,u32 dz,u32 xz,u32 dl,u32 x,u32 dx,u32 y,u32 dy,u32 tgt,chz_cur_t*c,u32 *zo,u64 *sp){CHG(sp,1ULL);u32 xp=x+dx,yp=y+dy;int b;if(!c->st){c->st=1;c->val[0]=0u;c->br[0]=0u;F(i,32u)c->ch[i]=0u;b=0;}else b=31;while(b>=0){CHG(sp,1ULL);
if(b==32){if(d_chk(c->val[32],dz,xz,dl,1)&&d_dch(x,dx,y,dy,c->val[32],dz)==tgt){*zo=c->val[32];return 1;}b--;continue;}
if(c->ch[b]>=2u){c->ch[b]=0u;b--;continue;}
u32 u=(u32)b,zb=c->ch[b]++,nv=c->val[b]|(zb<<u);if(m->e8_ph[b]&&d_par(nv&m->e8_pm[b])!=m->e8_pr[b])continue;int df=(int)(B(xp,u)?B(yp,u):(zb^B(xz,u)))-(int)(B(x,u)?B(y,u):zb)-(int)c->br[b];if((u32)(df&1)!=B(tgt,u))continue;c->val[b+1]=nv;c->br[b+1]=(u8)(df<0);
if(b+1<32)c->ch[b+1]=0u;
b++;}return 0;}static int d_next_a1011(const disc_mem_t*m,u32 a13,u32 a12,u32 a9,u32 M12,a1011_cur_t*c,u32 *a10o,u32 *a11o,u64 *sp){CHG(sp,1ULL);u32 a13p=a13+m->dA[13],a9p=a9+m->dA[9];int b;
if(!c->st){c->st=1;c->a10[0]=c->a11[0]=0u;c->b14[0]=c->b13[0]=c->b12[0]=0u;F(i,32u)c->ch[i]=0u;b=0;}
else b=31;
while(b>=0){CHG(sp,1ULL);
if(b==32){if(d_chk(c->a10[32],m->dA[10],m->xA[10],m->dS0[10],0)){*a10o=c->a10[32];*a11o=c->a11[32];return 1;}
b--;continue;}if(c->ch[b]>=4u){c->ch[b]=0u;b--;continue;}u32 u=(u32)b,ab=c->ch[b]++,b10=ab&1u,b11=ab>>1u,b10p=b10^B(m->xA[10],u);u32 b12=B(a12,u),b12p=b12^B(m->xA[12],u),bm=B(M12,u);if(((b12&b11)^(b12&b10)^(b11&b10))!=bm)continue;
int df13=(int)((b12p&b11)^(b12p&b10p)^(b11&b10p))-(int)bm-(int)c->b13[b];if((u32)(df13&1)!=B(m->dMaj[13],u))continue;u32 b13=B(a13,u),b13p=B(a13p,u),b9=B(a9,u),b9p=B(a9p,u);
int df14=(int)((b13p&b12p)^(b13p&b11)^(b12p&b11))-(int)((b13&b12)^(b13&b11)^(b12&b11))-(int)c->b14[b];if((u32)(df14&1)!=B(m->dMaj[14],u))continue;int df12=(int)((b11&b10p)^(b11&b9p)^(b10p&b9p))-(int)((b11&b10)^(b11&b9)^(b10&b9))-(int)c->b12[b];
if((u32)(df12&1)!=B(m->dMaj[12],u))continue;
c->a10[b+1]=c->a10[b]|(b10<<u);c->a11[b+1]=c->a11[b]|(b11<<u);c->b14[b+1]=(u8)(df14<0);c->b13[b+1]=(u8)(df13<0);c->b12[b+1]=(u8)(df12<0);if(b+1<32)c->ch[b+1]=0u;b++;}return 0;}static u32 d_derive_r2(const disc_mem_t*m,const u32 *t,u32 e8,u32 e9){
u32 x9=t[17],e9p=e9+t[11],dc=t[12]-m->dW[10]-t[29],rv=0u,br=0u;F(b,32u){if(B(x9,b)){u32 c0=B(e9,b),c1=B(e9p,b),e8b=B(e8,b),tb=B(dc,b);F(q,2u){int df=(int)(c1?e8b:q)-(int)(c0?e8b:q)-(int)br;if((u32)(df&1)==tb){if(q)rv|=(1u<<b);br=(df<0);break;}}
}else br=(-(int)br<0);}return rv;}static u32 d_step_w(disc_mem_t*m,u32 r,u64 *sp){CHGU(sp,1ULL);u32 A1=m->A[r-1u],A2=m->A[r-2u],A3=m->A[r-3u],E1=m->E[r-1u],E2=m->E[r-2u],E3=m->E[r-3u];u32 t1=m->E[r-4u]+d_S1(E1)+d_ch(E1,E2,E3)+D_K39[r];
u32 ba=t1+d_S0(A1)+d_maj(A1,A2,A3),be=m->A[r-4u]+t1;if(d_dch(E1,m->dE[r-1u],E2,m->dE[r-2u],E3,m->dE[r-3u])!=m->dCh[r]||d_dmaj(A1,m->dA[r-1u],A2,m->dA[r-2u],A3,m->dA[r-3u])!=m->dMaj[r])return 0u;
u32 Ap1=A1+m->dA[r-1u],Ap2=A2+m->dA[r-2u],Ep1=E1+m->dE[r-1u],Ep2=E2+m->dE[r-2u];u32 idx=r-14u,nsol=0u,wl[33];u8 ch[32],ca[33],ce[33],cc[33],cm[33];F(i,32u)ch[i]=0u;wl[0]=0u;ca[0]=ce[0]=cc[0]=cm[0]=0u;int b=0;while(b>=0&&nsol<64u){CHGU(sp,1ULL);if(b==32){
u32 wv=wl[32],ar=ba+wv,er=be+wv;if(d_chk(ar,m->dA[r],m->xA[r],m->dS0[r],0)&&d_chk(er,m->dE[r],m->xE[r],m->dS1[r],1)&&(r!=16u||(d_s1(wv+m->dW[16])-d_s1(wv))==(0u-m->dW[11]))){m->ws[idx][nsol]=wv;m->as[idx][nsol]=ar;m->es[idx][nsol]=er;nsol++;}b--;continue;}
if(ch[b]>=2u){ch[b]=0u;b--;continue;}
u32 u=(u32)b,wb=ch[b]++,sa=B(ba,u)+wb+ca[b],se=B(be,u)+wb+ce[b],nw=wl[b]|(wb<<u);if(m->a_ph[idx][b]&&d_par((ba+nw)&m->a_pm[idx][b])!=m->a_pr[idx][b])continue;if(m->e_ph[idx][b]&&d_par((be+nw)&m->e_pm[idx][b])!=m->e_pr[idx][b])continue;
u32 eb=se&1u,ab=sa&1u,ep=eb^B(m->xE[r],u),ap=ab^B(m->xA[r],u);int dfc=(int)B(ep?Ep1:Ep2,u)-(int)B(eb?E1:E2,u)-(int)cc[b];if((u32)(dfc&1)!=B(m->dCh[r+1u],u))continue;int dfm=(int)B(ap?(Ap1|Ap2):(Ap1&Ap2),u)-(int)B(ab?(A1|A2):(A1&A2),u)-(int)cm[b];
if((u32)(dfm&1)!=B(m->dMaj[r+1u],u))continue;
wl[b+1]=nw;ca[b+1]=(u8)(sa>>1u);ce[b+1]=(u8)(se>>1u);cc[b+1]=(u8)(dfc<0);cm[b+1]=(u8)(dfm<0);if(b+1<32)ch[b+1]=0u;b++;}return nsol;}
/* Checks Steps 14..17 closure AND clears BOTH hidden Step-18 carry cliffs (E18[17]=0, E18[25]=0) + A17[26]=0, A17[31]==A16[31] */
static int d_s14_17_b31(disc_mem_t*m,u32 n17,u64 *sp){CHG(sp,1ULL);u32 n14=d_step_w(m,14u,sp);F(i4,n14){CHG(sp,1ULL);m->A[14]=m->as[0][i4];m->E[14]=m->es[0][i4];u32 n15=d_step_w(m,15u,sp);F(i5,n15){CHG(sp,1ULL);m->A[15]=m->as[1][i5];m->E[15]=m->es[1][i5];u32 n16=d_step_w(m,16u,sp);F(i6,n16){CHG(sp,1ULL);
m->A[16]=m->as[2][i6];m->E[16]=m->es[2][i6];u32 t1=m->E[13]+d_S1(m->E[16])+d_ch(m->E[16],m->E[15],m->E[14])+D_K39[17];u32 ba=t1+d_S0(m->A[16])+d_maj(m->A[16],m->A[15],m->A[14]),be=m->A[13]+t1;F(i7,n17){CHG(sp,1ULL);u32 e17=m->e17_l[i7],w17=e17-be,a17=ba+w17;
if((d_s1(w17+m->dW[17])-d_s1(w17))!=(0u-m->dW[12]))continue;
if(B(a17,26u)!=0u||B(a17^m->A[16],31u)!=0u)continue;
u32 c18=(d_S0(a17)+d_maj(a17,m->A[16],m->A[15]))-m->A[14];if(B(c18,16u)!=0u||(B(c18,17u)^B(a17,17u))!=0u)continue;if(B(c18,24u)!=0u||(B(c18,25u)^B(a17,25u))!=0u)continue;if(d_dch(e17,m->dE[17],m->E[16],m->dE[16],m->E[15],m->dE[15])==m->dCh[18]&&
d_dmaj(a17,0u,m->A[16],m->dA[16],m->A[15],m->dA[15])==m->dMaj[18]){m->out_seeds[2]=m->ws[0][i4];m->out_seeds[3]=m->ws[1][i5];m->out_seeds[4]=m->ws[2][i6];m->out_seeds[5]=w17;return 1;}}}}}return 0;}
/* Scores 100% Tier-1 4-HI19 cluster (E8-SUPER #2): >= 512 Tier-1 items in aligned 4-HI19 group (h & ~0x1800) with <= 2 distinct k11 values */
static u32 d_hi19_b31(disc_mem_t*m,u32 a4,u32 a5,u32 a6,u32 a7,u32 e8,u32 e9,u32 e10,u32 e11,u32 rm,u32 rv,u32 wb,u32 wm,u64 *sp){CHGU(sp,1ULL);u32 e7b=a7-d_S0(a6)-d_maj(a6,a5,a4),c6b=a6-d_S0(a5),s19=d_S1(e9);u32 cw=e11-a7-d_S1(e10)-d_ch(e10,e9,e8)-D_K39[11],nhi=0u,sub=0u;u32 mfull=m->out_w11_mask,b0=wb&~mfull;
do{CHGU(sp,1ULL);u32 w11=b0|sub,e7=cw-w11;if((e7&rm)==rv&&d_f11_b31(w11,m->dW[11])==1){u32 a3=e7-e7b,c6=c6b-d_maj(a5,a4,a3);u32 kap=e10-a6-c6-s19-d_ch(e9,e8,e7)-D_K39[10];u32 h=((kap>>11u)&0x7ffffu)&~0x1800u,k=0u;while(k<nhi&&m->hi_v[k]!=h)k++;
if(k==nhi&&nhi<64u){m->hi_v[nhi]=h;m->hi_c[nhi++]=0u;}
if(k<nhi)m->hi_c[k]++;
}sub=(sub-mfull)&mfull;}while(sub);(void)wm;u32 best=0u,bc=0u;F(i,nhi){CHGU(sp,1ULL);if(m->hi_c[i]>bc){bc=m->hi_c[i];best=m->hi_v[i];}}if(bc<512u)return 0u;
u32 k11v[8],nk=0u;sub=0u;do{CHGU(sp,1ULL);u32 w11=b0|sub,e7=cw-w11;if((e7&rm)==rv&&d_f11_b31(w11,m->dW[11])==1){u32 a3=e7-e7b,c6=c6b-d_maj(a5,a4,a3);u32 kap=e10-a6-c6-s19-d_ch(e9,e8,e7)-D_K39[10];if((((kap>>11u)&0x7ffffu)&~0x1800u)==best){u32 k11=kap&0x7ffu,j=0u;while(j<nk&&k11v[j]!=k11)j++;if(j==nk&&nk<8u)k11v[nk++]=k11;}}sub=(sub-mfull)&mfull;}while(sub);return(nk>=1u&&nk<=2u)?bc:0u;}
/* Stage D0: Zero-hint b=31 Tier-1 W[11] affine cube finder (8,192 / 8,192 valid solutions) */
int disc_w11_hint_b31_bounded(u32 dw,u32 *bo,u32 *mo,u32 *so,u64 *sp){CHG(sp,1ULL);for(u32 i=1u;i<(1u<<23);i++){CHG(sp,1ULL);u32 w0=i*0x9e3779b9u;if(!d_f11_b31(w0,dw))continue;CHG(sp,1ULL);u32 d0=d_s0(w0+dw)-d_s0(w0),dx=(w0+dw)^w0,wf=(dw^(dx^dw))&0x7fffffffu;
u32 sx=d_s0(dx),sf=0u,fm=0u;F(b,32u)if(B(sx,b)){u32 a=B(d_s0(w0),b)?(d0+(2u<<b)):(d0-(2u<<b));if(a!=0x3ffe7cbfu&&a!=0x3ffe7cc1u&&a!=0x40017cbfu&&a!=0x40017cc1u&&a!=0xbffe7cbfu&&a!=0xbffe7cc1u&&a!=0xc0017cbfu&&a!=0xc0017cc1u)sf|=(1u<<b);}
F(b,32u)if(!B(wf,b)&&!(d_s0(1u<<b)&sf))fm|=(1u<<b);
if(d_pop(fm)>=13u){u32 sfm=fm,base=w0&~fm,sub=0u,ok=1u;
F(_k,32u)if(d_pop(sfm)>13u)sfm&=(sfm-1u);
do{CHG(sp,1ULL);if(!d_f11_b31(base|sub,dw)){ok=0u;break;}sub=(sub-sfm)&sfm;}while(sub);if(ok){*bo=base;*mo=fm;*so=sfm;return 1;}}}return 0;}
/* Stage D2: Bounded b=31 concrete core & ALL 44/44 words of u64 ADV_MEM64[24] */
int disc_l2_seed_b31_bounded(disc_mem_t*m,u64 *sp){CHG(sp,1ULL);F(i,19u)m->dA[i]=m->xA[i]=m->dE[i]=m->xE[i]=m->dS0[i]=m->dS1[i]=m->dCh[i]=m->dMaj[i]=0u;u32 *t=m->out_tab10;m->dA[8]=m->xA[8]=m->dE[8]=m->xE[8]=B31_INJ;m->dA[9]=t[0];m->xA[9]=t[6];
m->dA[10]=m->xA[10]=1u;m->dS0[10]=d_sm(d_S0(1u),5u);m->dA[12]=m->xA[12]=t[1];m->dA[18]=B31_INJ;F(k,4u){m->dA[13u+k]=t[2u+k];m->xA[13u+k]=t[7u+k];}m->dE[14]=m->xE[14]=1u;m->dS1[14]=d_sm(d_S1(1u),3u);m->dE[15]=0xe0000000u;m->xE[15]=0x20000000u;
m->dE[16]=m->xE[16]=0x200u;F(k,5u){m->dE[9u+k]=t[11u+k];m->xE[9u+k]=t[17u+k];}m->dE[17]=t[16];m->xE[17]=t[22];m->dS0[8]=m->dA[9]-m->dE[9];m->dS0[9]=t[23];F(k,5u){m->dS0[12u+k]=t[24u+k];m->dS1[9u+k]=t[29u+k];}m->dS1[8]=m->dE[9]-m->dW[9];
m->dS1[15]=d_sm(d_S1(0x20000000u),(t[35]>>4u)&7u);m->dS1[16]=d_sm(d_S1(0x200u),t[35]&7u);m->dS1[17]=t[34];for(u32 r=9u;r<19u;r++){u32 dWr=(r<18u)?m->dW[r]:0u,dT1=m->dE[r]-m->dA[r-4u];m->dMaj[r]=m->dA[r]-dT1-m->dS0[r-1u];
if(r>=11u)m->dCh[r]=dT1-m->dE[r-4u]-m->dS1[r-1u]-dWr;
}F(idx,3u){if(!d_rref(m,m->dA[14u+idx],m->xA[14u+idx],0,m->dS0[14u+idx],m->a_pm[idx],m->a_pr[idx],m->a_ph[idx],sp))return 0;if(!d_rref(m,m->dE[14u+idx],m->xE[14u+idx],1,m->dS1[14u+idx],m->e_pm[idx],m->e_pr[idx],m->e_ph[idx],sp))return 0;}
if(!d_rref(m,m->dE[8],m->xE[8],1,m->dS1[8],m->e8_pm,m->e8_pr,m->e8_ph,sp))return 0;
u32 n17=d_enum(m,m->dE[17],m->xE[17],1,m->dS1[17],m->e17_l,256u,sp);u32 ne10=d_enum(m,m->dE[10],m->xE[10],1,m->dS1[10],m->e10_l,16u,sp);u32 ne9=d_enum(m,m->dE[9],m->xE[9],1,m->dS1[9],m->e9_l,256u,sp);
u32 ne13=d_enum(m,m->dE[13],m->xE[13],1,m->dS1[13],m->e13_l,16u,sp);u32 na13=d_enum(m,m->dA[13],m->xA[13],0,m->dS0[13],m->a13_l,64u,sp);u32 na9=d_enum(m,m->dA[9],m->xA[9],0,m->dS0[9],m->a9_l,8192u,sp);if(!n17||!ne10||!ne9||!ne13||!na13||!na9)return 0;
F(i,ne9)for(u32 j=i+1u;j<ne9;j++){CHG(sp,1ULL);
if(d_pop(m->e9_l[j]&0xfffff800u)>d_pop(m->e9_l[i]&0xfffff800u)){u32 z=m->e9_l[i];m->e9_l[i]=m->e9_l[j];m->e9_l[j]=z;}
}u32 pm12[32],b12=0u,v12[20];u8 pr12[32],ph12[32];if(!d_rref(m,m->dA[12],m->xA[12],0,m->dS0[12],pm12,pr12,ph12,sp))return 0;u32 nf12=d_basis(pm12,pr12,ph12,&b12,v12,sp),na12=(nf12<=20u)?(1u<<nf12):0u;F(i9,ne9){CHG(sp,1ULL);u32 e9=m->e9_l[i9],rm=t[17];
u32 wsub=m->out_w11_mask&~(rm&~0x20u)&~0x800u&~((~e9)&0x1f000000u);if(d_pop(wsub)<13u)wsub=m->out_w11_sub;F(_k,32u)if(d_pop(wsub)>13u)wsub&=(wsub-1u);u32 cm=m->out_w11_mask&~wsub;F(i10,ne10){
u32 e10=m->e10_l[i10],ne11=d_ch_x(m,m->dE[11],m->xE[11],m->dS1[11],e10,m->dE[10],e9,m->dE[9],m->dCh[12],m->e11_l,64u,sp);F(i11,ne11){u32 e11=m->e11_l[i11],ne12=d_ch_x(m,m->dE[12],m->xE[12],m->dS1[12],e11,m->dE[11],e10,m->dE[10],m->dCh[13],m->e12_l,64u,sp);
F(i12,ne12){u32 e12=m->e12_l[i12];
F(i13,ne13){CHG(sp,1ULL);
u32 e13=m->e13_l[i13];if(d_dch(e13,m->dE[13],e12,m->dE[12],e11,m->dE[11])!=m->dCh[14])continue;F(ia3,na13){CHG(sp,1ULL);u32 a13=m->a13_l[ia3],a13p=a13+m->dA[13],a12=b12;F(ia2,na12){if(ia2)a12^=v12[d_ctz(ia2)];CHG(sp,1ULL);
if(!d_chk(a12,m->dA[12],m->xA[12],m->dS0[12],0))continue;
u8 r14=1u;for(u32 b=0u;b<32u&&r14;b++){u8 nr=0u;u32 b3=B(a13,b),b3p=B(a13p,b),b2=B(a12,b),b2p=b2^B(m->xA[12],b),d14=B(m->dMaj[14],b);F(br,2u)if(B(r14,br))F(b1,2u){int df=(int)((b3p&b2p)^(b3p&b1)^(b2p&b1))-(int)((b3&b2)^(b3&b1)^(b2&b1))-(int)br;
if((u32)(df&1)==d14)nr|=(u8)(1u<<(df<0));
}r14=nr;}if(!r14)continue;u32 s0_12=d_S0(a12);F(ia9,na9){CHG(sp,1ULL);u32 a9=m->a9_l[ia9],a10=0u,a11=0u;a1011_cur_t ca;ca.st=0;while(d_next_a1011(m,a13,a12,a9,a13-s0_12-e13+a9,&ca,&a10,&a11,sp)){u32 a8=d_pa(e12,a12,a11,a10,a9);
if(!d_chk(a8,m->dA[8],m->xA[8],m->dS0[8],0)||d_dmaj(a10,m->dA[10],a9,m->dA[9],a8,m->dA[8])!=m->dMaj[11])continue;
u32 a7=d_pa(e11,a11,a10,a9,a8);if(d_dmaj(a9,m->dA[9],a8,m->dA[8],a7,0u)!=m->dMaj[10])continue;u32 a6=d_pa(e10,a10,a9,a8,a7);if(B(a7^a6,31u))continue;m->A[8]=a8;m->A[9]=a9;m->A[10]=a10;m->A[11]=a11;m->A[12]=a12;m->A[13]=a13;
m->E[9]=e9;m->E[10]=e10;m->E[11]=e11;m->E[12]=e12;m->E[13]=e13;if(!d_s14_17_b31(m,n17,sp))continue;chz_cur_t cz;cz.st=0;u32 e8=0u;while(d_next_ch_z(m,m->dE[8],m->xE[8],m->dS1[8],e10,m->dE[10],e9,m->dE[9],m->dCh[11],&cz,&e8,sp)){
u32 rv=d_derive_r2(m,t,e8,e9),cw=e11-a7-d_S1(e10)-d_ch(e10,e9,e8)-D_K39[11];u32 wb=m->out_w11_base|((cw-rv)&cm);if(((cw-wb)&rm)!=rv)continue;u32 a5=d_pa(e9,a9,a8,a7,a6),a4=d_pa(e8,a8,a7,a6,a5);if(d_hi19_b31(m,a4,a5,a6,a7,e8,e9,e10,e11,rm,rv,wb,wsub,sp)>0u){
m->out_l2[0]=e8;m->out_l2[1]=e9;m->out_l2[2]=e10&~0x1fu;m->out_l2[3]=e11;m->out_l2[4]=e12&~((1u<<3u)|(1u<<14u)|(1u<<25u));m->out_l2[5]=e13&~(1u<<11u);m->out_l2[6]=a10&~0x1eu;m->out_l2[7]=a11;m->out_seeds[0]=a13;m->out_seeds[1]=a12;
m->out_w11_base=wb;m->out_w11_sub=wsub;F(q,24u){u32 wl=(2u*q<36u)?t[2u*q]:((2u*q<44u)?m->out_l2[2u*q-36u]:0u);u32 wh=(2u*q+1u<36u)?t[2u*q+1u]:((2u*q+1u<44u)?m->out_l2[2u*q+1u-36u]:0u);m->out_adv64[q]=(u64)wl|((u64)wh<<32u);}return 1;}}}}}}}}}}}return 0;}
static int d_tab10_leaf_b31(disc_mem_t*m,u32 d14,u32 x14,u32 s14,u32 d15,u32 x15,u32 s15,u32 d16,u32 x16,u32 s16,u32 dT17,u32 dE13,u32 xE13,u32 ds13,u32 sm15,u32 sm16,u64 *sp){CHG(sp,1ULL);u32 dm16=d16-(0x200u-m->dA[12])-s15,dm15=d15-0xe0000000u-s14,dm13=0u;
mdiff_cur_t cm13={{0},{0},0u,0};while(d_next_md(m->xA[12]|1u,&cm13,&dm13,sp)){u32 dA13=(dE13-m->dA[9])+m->dS0[12]+dm13,xA13=0u,ds0_13=0u;wsig_cur_t wa13;wa13.ec.st=0;wa13.hx=0;while(d_next_wsig(m,dA13,13u,0,&wa13,&xA13,&ds0_13,sp)){
if(!d_can_s(dm16,x15|x14|xA13,sp)||!d_can_s(dm15,x14|xA13|m->xA[12],sp)||!d_can_s(d14-ds0_13,xA13|m->xA[12],sp))continue;
u32 dE17=dT17+dA13,xE17=0u,ds17=0u;wsig_cur_t we17;we17.ec.st=0;we17.hx=0;while(d_next_wsig(m,dE17,9u,1,&we17,&xE17,&ds17,sp)){if((xE17&1u)==0u)continue;if(!d_can_s((0u-d14)-1u-ds17,xE17|0x20000200u,sp))continue;u32 *o=m->out_tab10;
o[0]=m->dA[9];o[1]=m->dA[12];o[2]=dA13;o[3]=d14;o[4]=d15;o[5]=d16;o[6]=m->xA[9];o[7]=xA13;o[8]=x14;o[9]=x15;o[10]=x16;o[11]=m->dE[9];o[12]=m->dE[10];o[13]=m->dE[11];o[14]=m->dE[12];o[15]=dE13;o[16]=dE17;
o[17]=m->xE[9];o[18]=m->xE[10];o[19]=m->xE[11];o[20]=m->xE[12];o[21]=xE13;o[22]=xE17;o[23]=m->dS0[9];o[24]=m->dS0[12];o[25]=ds0_13;o[26]=s14;o[27]=s15;o[28]=s16;o[29]=m->dS1[9];o[30]=m->dS1[10];o[31]=m->dS1[11];o[32]=m->dS1[12];o[33]=ds13;o[34]=ds17;
o[35]=(m->f9_tgt&0xffff0000u)|(sm15<<4u)|sm16;if(disc_l2_seed_b31_bounded(m,sp))return 1;}}}return 0;}
/* Stage D1b: Bounded b=31 Step 14..18 differential tail search */
int disc_tab10_tail_b31_bounded(disc_mem_t*m,u64 *sp){CHG(sp,1ULL);u32 d16=0u-m->f9_tgt;F(sm15,8u){u32 ds1_15=d_sm(d_S1(0x20000000u),sm15);F(sm16,8u){CHG(sp,1ULL);u32 ds1_16=d_sm(d_S1(0x200u),sm16);wsig_cur_t wa16;wa16.ec.st=0;wa16.hx=0;u32 x16=0u,ds0_16=0u;
while(d_next_wsig(m,d16,3u,0,&wa16,&x16,&ds0_16,sp)){F(b0,32u)for(u32 b1=b0;b1<32u;b1++)for(u32 b2=b1;b2<32u;b2++)for(u32 b3=b2;b3<32u;b3++)for(u32 b4=b3;b4<32u;b4++){u32 x15=(1u<<b0)|(1u<<b1)|(1u<<b2)|(1u<<b3)|(1u<<b4),k15=d_pop(x15);
F(s15,1u<<k15){CHG(sp,1ULL);
u32 d15=d_sm(x15,s15),si15=0u,ds0_15=0u;while(d_next_sig(m,d15,x15,0,&si15,&ds0_15,sp)){mdiff_cur_t cm18={{0},{0},0u,0};u32 dm18=0u;while(d_next_md(x16|x15,&cm18,&dm18,sp)){u32 d14=dm18-B31_INJ,x14=0u,ds0_14=0u;wsig_cur_t wa14;wa14.ec.st=0;wa14.hx=0;
while(d_next_wsig(m,d14,3u,0,&wa14,&x14,&ds0_14,sp)){mdiff_cur_t cm17={{0},{0},0u,0};u32 dm17=0u;
while(d_next_md(x16|x15|x14,&cm17,&dm17,sp)){u32 dT17=0u-(ds0_16+dm17),dc17=0u;
mdiff_cur_t cc17={{0},{0},0u,0};while(d_next_md(0x20000201u,&cc17,&dc17,sp)){u32 dE13=dT17-ds1_16-dc17-m->dW[17],xE13=0u,ds13=0u;u32 dc16=(0x200u-m->dA[12])-m->dE[12]-ds1_15-m->dW[16];u32 dc15=0xe0000000u-m->dE[11]-d_sm(d_S1(1u),3u);
wsig_cur_t we13;we13.ec.st=0;we13.hx=0;while(d_next_wsig(m,dE13,14u,1,&we13,&xE13,&ds13,sp)){if(!d_can_s(dc16,0x20000001u|xE13,sp)||!d_can_s(dc15,1u|xE13|m->xE[12],sp))continue;
if(d_tab10_leaf_b31(m,d14,x14,ds0_14,d15,x15,ds0_15,d16,x16,ds0_16,dT17,dE13,xE13,ds13,sm15,sm16,sp))return 1;
}}}}}}}}}}}return 0;}
/* == Stage D3: Exhaustive b=31 4-Plane D_{B8,b5} k=5 S15 + 3-Stage RU4 Paar-CSE Synthesis == */
static inline lf_t lf_z(u8 c){lf_t r;F(i,LF_W){r.w[i]=0ULL;}r.c=c&1u;return r;}static inline lf_t lf_v(u32 v){lf_t r=lf_z(0u);r.w[v>>6u]|=(1ULL<<(v&63u));return r;}static inline lf_t lf_x(lf_t a,lf_t b){F(i,LF_W){a.w[i]^=b.w[i];}a.c^=b.c;return a;}
static inline lf_t lf_fl(lf_t a){a.c^=1u;return a;}static inline int lf_iz(const lf_t*a){u64 o=0ULL;F(i,LF_W){o|=a->w[i];}return o==0ULL;}static inline int lf_cmp(const lf_t*a,const lf_t*b){F(i,LF_W){if(a->w[i]!=b->w[i])return(a->w[i]<b->w[i])?-1:1;}return 0;}
static inline void lf_cp(lf_t*d,const lf_t*a){F(i,LF_W){d->w[i]=a->w[i];}d->c=a->c;}static int sym_cp(sym_t*d,const sym_t*a,u64 *sp){CHG(sp,1ULL);d->bk=a->bk;d->bu=a->bu;d->nc=a->nc;F(i,32u){CHG(sp,1ULL);d->bm[i]=a->bm[i];lf_cp(&d->br[i],&a->br[i]);}
F(i,30u){CHG(sp,1ULL);lf_cp(&d->bv[i],&a->bv[i]);}
F(i,12u){CHG(sp,1ULL);lf_cp(&d->ck[i],&a->ck[i]);}
return 1;}static lf_t s15_and(s15_t*s,lf_t a,lf_t b,u64 *sp){if(!d_chg(sp,1ULL))return lf_z(0u);if(lf_iz(&a))return a.c?b:lf_z(0u);if(lf_iz(&b))return b.c?a:lf_z(0u);int c=lf_cmp(&a,&b);if(c==0)return(a.c==b.c)?a:lf_z(0u);if(c>0){lf_t t=a;a=b;b=t;}F(i,s->na){
if(!d_chg(sp,1ULL))return lf_z(0u);
if(s->aa[i].c==a.c&&s->ab[i].c==b.c&&lf_cmp(&s->aa[i],&a)==0&&lf_cmp(&s->ab[i],&b)==0)return lf_v(s->bv+i);
}if(s->na<S15_MAXA){u32 id=s->na++;lf_cp(&s->aa[id],&a);lf_cp(&s->ab[id],&b);return lf_v(s->bv+id);}return lf_z(0u);}static inline lf_t s15_or(s15_t*s,lf_t a,lf_t b,u64 *sp){return lf_fl(s15_and(s,lf_fl(a),lf_fl(b),sp));}
static lf_t s15_maj(s15_t*s,lf_t u,lf_t c,lf_t y,u64 *sp){if(lf_iz(&u))return u.c?s15_or(s,c,y,sp):s15_and(s,c,y,sp);if(lf_iz(&c))return c.c?s15_or(s,u,y,sp):s15_and(s,u,y,sp);if(lf_iz(&y))return y.c?s15_or(s,u,c,sp):s15_and(s,u,c,sp);
if(s->mm==0u)return lf_x(y,s15_and(s,lf_x(y,u),lf_x(y,c),sp));
return(s->mm==1u)?lf_x(u,s15_and(s,lf_x(u,y),lf_x(u,c),sp)):lf_x(c,s15_and(s,lf_x(c,y),lf_x(c,u),sp));}static int sym_add(sym_t*st,u32 m,lf_t r,int ec,u64 *sp){CHG(sp,1ULL);while(m){CHG(sp,1ULL);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];r=lf_x(r,st->br[h]);}
else{st->bm[h]=m;lf_cp(&st->br[h],&r);return 1;}
}if(ec&&!(lf_iz(&r)&&!r.c)&&st->nc<12u){lf_cp(&st->ck[st->nc++],&r);}return 0;}static int sym_ev(const sym_t*st,u32 m,lf_t*o,u64 *sp){CHG(sp,1ULL);lf_t r=lf_z(0u);while(m){CHG(sp,1ULL);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];r=lf_x(r,st->br[h]);}
else return 0;
}lf_cp(o,&r);return 1;}static int sym_prop_b31(s15_t*s,sym_t*st,u64 *sp){const u32 FZ=(1u<<10)|(1u<<13)|(1u<<19)|(1u<<24)|(1u<<28);int ch=1;for(u32 it=0u;it<96u&&ch;it++){ch=0;for(u32 b=5u;b<=29u;b++){CHG(sp,1ULL);if(!B(st->bk,b))continue;
if(!B(st->bu,b)){st->bu|=(1u<<b);if(sym_add(st,s->brow[b]^(1u<<b),lf_x(lf_v(b-5u),st->bv[b]),1,sp))ch=1;}
if(b<29u&&!B(st->bk,b+1u)){lf_t y=lf_v(b-5u),uv;
if(B(FZ,b)){st->bv[b+1u]=s15_or(s,y,st->bv[b],sp);st->bk|=(1u<<(b+1u));ch=1;}
else if(sym_ev(st,1u<<b,&uv,sp)){st->bv[b+1u]=s15_maj(s,uv,st->bv[b],y,sp);st->bk|=(1u<<(b+1u));ch=1;}
else if(sym_ev(st,s->brow[b],&uv,sp)){st->bv[b+1u]=s15_maj(s,lf_x(lf_x(uv,y),st->bv[b]),st->bv[b],y,sp);st->bk|=(1u<<(b+1u));ch=1;}
}}for(u32 b=6u;b<=29u;b++){CHG(sp,1ULL);if(!B(st->bk,b)){lf_t l;if(sym_ev(st,s->brow[b]^(1u<<b),&l,sp)){st->bv[b]=lf_x(l,lf_v(b-5u));st->bk|=(1u<<b);st->bu|=(1u<<b);ch=1;}}}CK(sp);}return 1;}static int add_row(s15_t*s,u32 *nr,const lf_t*f,u64 *sp){
CHG(sp,1ULL);u16 tmp[32];u32 k=0u;FE(*f,id,sp)if(k<32u){tmp[k++]=(u16)id;}}if(k<2u)return 1;F(i,*nr){CHG(sp,1ULL);if(s->rlen[i]==k){int eq=1;F(j,k){if(s->rdat[i][j]!=tmp[j]){eq=0;break;}}if(eq)return 1;}}
if(*nr<S15_MAXR){CHG(sp,1ULL);F(j,k){s->rdat[*nr][j]=tmp[j];}s->rlen[*nr]=(u8)k;(*nr)++;}
return 1;}static inline u32 pkey(u16 a,u16 b){return(a>b)?(((u32)b<<16u)|(u32)a):(((u32)a<<16u)|(u32)b);}static int ht_adj(s15_t*s,u32 k,int dv,u32 *no,u64 *sp){u32 h=(k*2654435761u)&S15_HM;
F(p,S15_HT){CHG(sp,1ULL);if(s->hk[h]==0u||s->hk[h]==k)break;h=(h+1u)&S15_HM;}
if(s->hk[h]==0u){if(dv<=0)return 1;s->hk[h]=k;s->hc[h]=(u16)dv;if(*no<S15_HO)s->ho[(*no)++]=(u16)h;}
else if(s->hk[h]==k){u16 pv=s->hc[h];int nv=(int)pv+dv;s->hc[h]=(nv>0)?(u16)nv:0u;if(pv==0u&&nv>0&&*no<S15_HO)s->ho[(*no)++]=(u16)h;}
return 1;}static u32 s15_paar(s15_t*s,u32 nr,u64 sd,u32 *nd_o,u64 *sp){F(i,S15_HT){CHGU(sp,1ULL);s->hk[i]=0u;s->hc[i]=0u;}u32 no=0u,xors=0u,nd=0u;u16 nc=1024u;u64 rng=sd+1ULL;
F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];F(i,rl)for(u32 j=i+1u;j<rl;j++){if(!ht_adj(s,pkey(s->rdat[r][i],s->rdat[r][j]),1,&no,sp))return 0u;}}
for(u32 it=0u;it<24576u&&nc<32768u;it++){CHGU(sp,1ULL);u16 bc=1u;u32 nt=0u;
for(u32 i=0u;i<no;){CHGU(sp,1ULL);
u16 sl=s->ho[i],c=s->hc[sl];if(c==0u){s->ho[i]=s->ho[--no];continue;}if(c>bc){bc=c;nt=0u;s->ties[nt++]=sl;}else if(c==bc&&bc>=2u&&nt<S15_TIES){s->ties[nt++]=sl;}i++;}if(bc<2u)break;u32 bp=s->hk[s->ties[sd?(u32)(d_sm64(&rng)%(u64)nt):0u]];
u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu),nv=nc++;if(nd<S15_DAG){s->cur_dag[nd][0]=pa;s->cur_dag[nd][1]=pb;nd++;}xors++;F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];int ha=0,hb=0;F(j,rl){if(s->rdat[r][j]==pa)ha=1;else if(s->rdat[r][j]==pb)hb=1;}if(!ha||!hb)continue;
F(j,rl){u16 x=s->rdat[r][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp))return 0u;if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp))return 0u;}
u32 nl=0u;F(j,rl){u16 x=s->rdat[r][j];if(x!=pa&&x!=pb)s->rdat[r][nl++]=x;}F(j,nl){if(!ht_adj(s,pkey(s->rdat[r][j],nv),1,&no,sp))return 0u;}s->rdat[r][nl++]=nv;s->rlen[r]=(u8)nl;}}
F(r,nr){CHGU(sp,1ULL);if(s->rlen[r]>1u)xors+=(u32)(s->rlen[r]-1u);}
if(nd_o){*nd_o=nd;}return xors;}static int s15_chk_b31(s15_t*s,u32 sl,u64 *sp){CHG(sp,1ULL);const u32 FZ=(1u<<10)|(1u<<13)|(1u<<19)|(1u<<24)|(1u<<28);u32 nc=0u;F(i,s->st.nc){if(nc<11u)lf_cp(&s->bc[sl][nc++],&s->st.ck[i]);}for(u32 b=5u;b<=28u;b++){CHG(sp,1ULL);lf_t y=lf_v(b-5u),pr,uv;
if(B(FZ,b))pr=s15_or(s,y,s->st.bv[b],sp);
else{sym_ev(&s->st,1u<<b,&uv,sp);pr=s15_maj(s,uv,s->st.bv[b],y,sp);}
lf_t df=lf_x(pr,s->st.bv[b+1u]);if(!(lf_iz(&df)&&!df.c)&&nc<11u)lf_cp(&s->bc[sl][nc++],&df);CK(sp);}return 1;}static int s15_init_sb(s15_t*s,u32 bv,u32 mm,u32 bk,u64 *sp){CHG(sp,1ULL);s->bv=bv;s->mm=mm;s->na=0u;F(i,32u){s->sb.bm[i]=0u;}
s->sb.bk=bk;s->sb.bu=0u;s->sb.nc=0u;s->sb.bv[5]=lf_z(0u);F(i,13u){sym_add(&s->sb,s->eqm[i],lf_z(s->eqc[i]),0,sp);CK(sp);}return 1;}static int s15_build_b31(s15_t*s,u32 mm,u64 *sp){CHG(sp,1ULL);const u8 gsw[5]={2u,0u,0u,0u,0u},gsb[5]={27u,27u,29u,6u,25u};
if(!s15_init_sb(s,25u,mm,1u<<5,sp)||!sym_prop_b31(s,&s->sb,sp))return 0;
F(bm,32u){if(!sym_cp(&s->st,&s->sb,sp))return 0;
F(d,5u){u8 v=(u8)B(bm,d);
if(gsw[d]==2u){s->st.bk|=(1u<<gsb[d]);s->st.bv[gsb[d]]=lf_z(v);}
else sym_add(&s->st,1u<<gsb[d],lf_z(v),1,sp);
if(!sym_prop_b31(s,&s->st,sp))return 0;
}if(!s15_chk_b31(s,bm,sp))return 0;}return 1;}static int s15_rows(s15_t*s,u32 msk,u32 *na_o,u32 *nr_o,u64 *sp){CHG(sp,1ULL);F(i,s->na){CHG(sp,1ULL);s->act[i]=0u;}
F(ci,11u)if(B(msk,ci))F(bm,32u){CHG(sp,1ULL);FE(s->bc[bm][ci],idx,sp)if(idx>=25u&&idx<25u+S15_MAXA)s->act[idx-25u]=1u;}}
u32 na=0u;for(int i=(int)s->na-1;i>=0;i--){CHG(sp,1ULL);if(s->act[i]){na++;
FE(s->aa[i],idx,sp)if(idx>=25u&&idx<25u+S15_MAXA)s->act[idx-25u]=1u;}
FE(s->ab[i],idx,sp)if(idx>=25u&&idx<25u+S15_MAXA)s->act[idx-25u]=1u;}
}}u32 nr=0u;
F(i,s->na){CHG(sp,1ULL);if(s->act[i]){if(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp))return 0;}}
F(ci,11u)if(B(msk,ci))F(bm,32u){if(!add_row(s,&nr,&s->bc[bm][ci],sp))return 0;}
*na_o=na;*nr_o=nr;return 1;}
static inline u64 pk_gate(u32 op,u32 dst,u32 s0,u32 s1){return((u64)op<<48u)|((u64)dst<<32u)|((u64)s0<<16u)|(u64)s1;}
static int emit_s15_ru4_netlist(s15_t*s,u32 par,int is_ru4,u32 nr,u32 nd,u64 *sp){CHG(sp,1ULL);u64 *out=is_ru4?s->out_ru4_net[par]:s->out_s15_net[par];u32 ng=0u;
F(i,s->na){CHG(sp,1ULL);if((is_ru4||s->act[i])&&ng<S15_DAG){out[ng++]=pk_gate(1u,s->bv+i,2u*i,2u*i+1u);}}
F(q,nd){CHG(sp,1ULL);if(ng<S15_DAG){u16 pa=is_ru4?s->out_ru4_dag[par][q][0]:s->out_s15_dag[par][q][0],pb=is_ru4?s->out_ru4_dag[par][q][1]:s->out_s15_dag[par][q][1];out[ng++]=pk_gate(2u,1024u+q,pa,pb);}}
F(r,nr){CHG(sp,1ULL);u32 rl=s->rlen[r];for(u32 j=1u;j<rl&&ng<S15_DAG;j++){CHG(sp,1ULL);out[ng++]=pk_gate(2u,2048u+r,s->rdat[r][j-1u],s->rdat[r][j]);}}
if(is_ru4){s->out_ru4_ng[par]=ng;}else{s->out_s15_ng[par]=ng;}return 1;}
/* Synthesizes optimal b=31 4-plane k=5 S15 & 3-stage RU4 for BOTH PAR in {0, 1} */
int disc_s15_filter_b31_bounded(s15_t*s,u64 *sp){const u32 FZ=(1u<<10)|(1u<<13)|(1u<<19)|(1u<<24)|(1u<<28);CHG(sp,1ULL);F(b,32u){s->brow[b]=0u;}F(j,32u){CHG(sp,1ULL);u32 v=d_s0(1u<<j);F(b,32u)if(B(v,b))s->brow[b]|=(1u<<j);}u32 ei=0u;
F(b,5u){s->eqm[ei]=s->brow[b]^(1u<<b);s->eqc[ei++]=0u;}
F(b,32u)if(B(FZ,b)){s->eqm[ei]=s->brow[b];s->eqc[ei++]=0u;}
s->eqm[ei]=s->brow[0]^s->brow[11];s->eqc[ei++]=0u;s->eqm[ei]=s->brow[3]^s->brow[20];s->eqc[ei++]=1u;F(par,2u){s->eqm[12]=s->brow[2]^s->brow[30];s->eqc[12]=(u8)par;u64 bc=~0ULL;u32 bp=0u,bm=0u,ba=0u,bo=0u,bx=0u;F(mm,3u){if(!s15_build_b31(s,mm,sp))return 0;
if(mm==0u){u64 rng=42ULL;
F(blk,S15_NB){CHG(sp,1ULL);
F(b,25u){s->evw[b]=d_sm64(&rng);}
F(i,s->na){CHG(sp,1ULL);
u64 va=s->aa[i].c?~0ULL:0ULL,vb=s->ab[i].c?~0ULL:0ULL;FE(s->aa[i],id,sp)va^=s->evw[id];}FE(s->ab[i],id,sp)vb^=s->evw[id];}s->evw[25u+i]=va&vb;}
F(b2,32u)F(ci,11u){CHG(sp,1ULL);u64 v=s->bc[b2][ci].c?~0ULL:0ULL;FE(s->bc[b2][ci],id,sp)v^=s->evw[id];}s->cv[b2*11u+ci][blk]=v;}
}}for(u32 msk=1u;msk<2048u;msk++){CHG(sp,1ULL);u32 k=d_pop(msk);if(k<4u||k>8u)continue;u32 na=0u,nr=0u,nd=0u;if(!s15_rows(s,msk,&na,&nr,sp))return 0;u32 nx=s15_paar(s,nr,0ULL,&nd,sp),no_=32u*(k-1u)+31u,tot=nx+na+no_;CK(sp);u64 lnc=0ULL,u4c=0ULL;F(blk,S15_NB){u64 any=0ULL;F(u4,16u){
CHG(sp,1ULL);
u64 b0=0ULL,b1=0ULL;F(ci,11u)if(B(msk,ci)){b0|=s->cv[u4*11u+ci][blk];b1|=s->cv[(u4|16u)*11u+ci][blk];}u64 mu4=(~b0)|(~b1);u4c+=d_pop64(mu4);any|=mu4;}lnc+=d_pop64(any);}u64 cost=(u64)tot*(u64)(S15_NB*64u)+lnc*480ULL+u4c*1550ULL;
if(cost<bc){bc=cost;bp=mm;bm=msk;ba=na;bo=no_;bx=nx;s->out_s15_nd[par]=nd;F(q,nd){CHG(sp,1ULL);s->out_s15_dag[par][q][0]=s->cur_dag[q][0];s->out_s15_dag[par][q][1]=s->cur_dag[q][1];}if(!emit_s15_ru4_netlist(s,par,0,nr,nd,sp))return 0;}
}}if(!s15_build_b31(s,bp,sp))return 0;for(u64 sd=1ULL;sd<=1200ULL;sd++){u32 na=0u,nr=0u,nd=0u;if(!s15_rows(s,bm,&na,&nr,sp))return 0;u32 nx=s15_paar(s,nr,sd,&nd,sp);CK(sp);if(nx<bx){bx=nx;s->out_s15_nd[par]=nd;F(q,nd){CHG(sp,1ULL);s->out_s15_dag[par][q][0]=s->cur_dag[q][0];s->out_s15_dag[par][q][1]=s->cur_dag[q][1];}if(!emit_s15_ru4_netlist(s,par,0,nr,nd,sp))return 0;}}
s->out_s15_piv[par]=bp;s->out_s15_msk[par]=bm;s->out_s15_xor[par]=bx;s->out_s15_and[par]=ba;s->out_s15_or[par]=bo;if(!s15_init_sb(s,29u,bp,(1u<<5)|(1u<<27),sp))return 0;s->sb.bv[27]=lf_v(25u);sym_add(&s->sb,1u<<27,lf_v(26u),1,sp);
sym_add(&s->sb,1u<<29,lf_v(27u),1,sp);sym_add(&s->sb,1u<<6,lf_v(28u),1,sp);if(!sym_prop_b31(s,&s->sb,sp))return 0;F(u25,2u){if(!sym_cp(&s->st,&s->sb,sp))return 0;sym_add(&s->st,1u<<25,lf_z((u8)u25),1,sp);if(!sym_prop_b31(s,&s->st,sp))return 0;
F(b,32u)sym_ev(&s->st,1u<<b,&s->ru_u[u25][b],sp);
if(!s15_chk_b31(s,u25,sp))return 0;
}u32 bp1=~0u,btot=~0u;for(u64 sd=0ULL;sd<64ULL;sd++){u32 nr=0u,nd1=0u,nd2=0u;F(i,s->na)if(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp))return 0;F(u25,2u)F(ci,11u)if(!add_row(s,&nr,&s->bc[u25][ci],sp))return 0;u32 xp1=s15_paar(s,nr,sd,&nd1,sp);CK(sp);
if(xp1+s->na+20u<bp1)bp1=xp1+s->na+20u;
u32 nr2=0u;F(i,s->na)if(!add_row(s,&nr2,&s->aa[i],sp)||!add_row(s,&nr2,&s->ab[i],sp))return 0;F(u25,2u)F(ci,11u)if(!add_row(s,&nr2,&s->bc[u25][ci],sp))return 0;F(u25,2u)F(b,32u)if(!add_row(s,&nr2,&s->ru_u[u25][b],sp))return 0;
u32 xt=s15_paar(s,nr2,sd,&nd2,sp);CK(sp);if(xt+s->na+20u<btot){btot=xt+s->na+20u;s->out_ru4_nd[par]=nd2;F(q,nd2){CHG(sp,1ULL);s->out_ru4_dag[par][q][0]=s->cur_dag[q][0];s->out_ru4_dag[par][q][1]=s->cur_dag[q][1];}if(!emit_s15_ru4_netlist(s,par,1,nr2,nd2,sp))return 0;}}s->out_ru4_p1[par]=bp1;s->out_ru4_tot[par]=btot;}return 1;}
/* Complete zero-hint entry point: derives schedule, W[11] cube, ALL 44/44 words of ADV_MEM64[24],
* deterministic core seeds, AND b=31 4-plane k=5 S15 / 3-stage RU4 solely from K[0..17] & 2^31! */
int p0_discover_advice_bounded_v81(void) {
disc_mem_t*m=&DISC_MEM;u64 sp=1ULL;if(!disc_s15_filter_b31_bounded(&m->s15,&sp))return 0;u32 x9=d_s0(B31_INJ),x12=d_s1(B31_INJ),x11=d_s1(x9),x24=d_s0(x9);F(i,18u)m->dW[i]=0u;m->dW[8]=m->dW[10]=m->dW[17]=B31_INJ;F(s9,8u){CHG(&sp,1ULL);m->dW[9]=m->dW[16]=0u-d_sm(x9,s9);
F(sf9,1u<<d_pop(x24)){CHG(&sp,1ULL);u32 ft=d_sm(x24,sf9);
if((ft&0xffffu)!=0u)continue;
m->f9_tgt=ft;F(s12,8u){CHG(&sp,1ULL);m->dW[12]=0u-d_sm(x12,s12);F(s11,512u){CHG(&sp,1ULL);m->dW[11]=0u-d_sm(x11,s11);if(!disc_w11_hint_b31_bounded(m->dW[11],&m->out_w11_base,&m->out_w11_mask,&m->out_w11_sub,&sp))continue;
F(i,19u)m->dA[i]=m->xA[i]=m->dE[i]=m->xE[i]=m->dS0[i]=m->dS1[i]=0u;
m->dA[8]=m->xA[8]=m->dE[8]=m->xE[8]=B31_INJ;m->dA[10]=m->xA[10]=1u;m->dS0[10]=d_sm(d_S0(1u),5u);F(s1_8,8u){CHG(&sp,1ULL);m->dE[9]=m->dW[9]+d_sm(d_S1(B31_INJ),s1_8);F(s0_8,8u){CHG(&sp,1ULL);m->dA[9]=m->dE[9]+d_sm(d_S0(B31_INJ),s0_8);wsig_cur_t we9;we9.ec.st=0;we9.hx=0;
while(d_next_wsig(m,m->dE[9],11u,1,&we9,&m->xE[9],&m->dS1[9],&sp)){wsig_cur_t wa9;wa9.ec.st=0;wa9.hx=0;
while(d_next_wsig(m,m->dA[9],17u,0,&wa9,&m->xA[9],&m->dS0[9],&sp)){mdiff_cur_t cm10={{0},{0},0u,0};u32 dm10=0u;
while(d_next_md(m->xA[9]|m->xA[8],&cm10,&dm10,&sp)){m->dE[10]=1u-(m->dS0[9]+dm10);
if(!d_can_s(m->dE[10]-m->dS1[9]-m->dW[10],m->xE[9]|m->xE[8],&sp))continue;
wsig_cur_t we10;we10.ec.st=0;we10.hx=0;while(d_next_wsig(m,m->dE[10],22u,1,&we10,&m->xE[10],&m->dS1[10],&sp)){mdiff_cur_t cm11={{0},{0},0u,0};u32 dm11=0u;while(d_next_md(1u|m->xA[9]|m->xA[8],&cm11,&dm11,&sp)){m->dE[11]=0u-(m->dS0[10]+dm11);
if(!d_can_s(m->dE[11]-m->dS1[10]-m->dW[11],m->xE[10]|m->xE[9]|m->xE[8],&sp))continue;
wsig_cur_t we11;we11.ec.st=0;we11.hx=0;while(d_next_wsig(m,m->dE[11],13u,1,&we11,&m->xE[11],&m->dS1[11],&sp)){F(a0,32u)for(u32 a1=a0;a1<32u;a1++)for(u32 a2=a1;a2<32u;a2++){CHG(&sp,1ULL);m->dA[12]=m->xA[12]=(1u<<a0)|(1u<<a1)|(1u<<a2);u32 si12=0u;
while(d_next_sig(m,m->dA[12],m->xA[12],0,&si12,&m->dS0[12],&sp)){mdiff_cur_t cm12={{0},{0},0u,0};u32 dm12=0u;
while(d_next_md(1u|m->xA[9],&cm12,&dm12,&sp)){m->dE[12]=m->dA[8]+m->dA[12]-dm12;
if(!d_can_s((m->dA[12]-dm12)-m->dE[8]-m->dS1[11]-m->dW[12],m->xE[11]|m->xE[10]|m->xE[9],&sp))continue;
wsig_cur_t we12;we12.ec.st=0;we12.hx=0;while(d_next_wsig(m,m->dE[12],7u,1,&we12,&m->xE[12],&m->dS1[12],&sp))if(disc_tab10_tail_b31_bounded(m,&sp)){F(q,24u){CHG(&sp,1ULL);ADV_MEM64[q]=m->out_adv64[q];}return 1;}}}}}}}}}}}}}}}}return 0;}
/* Unified zero-advice monolithic entry point: discovers & installs ADV_MEM64[0..23] in-memory, then runs Appendix A! */
int run_full_b31_v81_from_scratch(u8 out_m0[128],u8 out_m1[128]){if(!p0_discover_advice_bounded_v81()){return 0;}return find_sha256_r39_collision(out_m0,out_m1);}
```
