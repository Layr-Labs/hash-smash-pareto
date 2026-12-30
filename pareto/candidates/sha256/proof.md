# SHA-256 r=41 Ordinary 2-Block Collision (`r41_4br_sf_r9k_v20_adv_w16cube` R9k_v21: Uniform `W[16]` GF(2) Cube Hoisting over R9k_v19)

## 1. Exact Target Definition & Headline Resource Bounds
- **Target Profile:** `sha256-r41-prefix-v1`, `ordinary-collision`, unmodified 41-round FIPS-180-4 SHA-256 (`D_41 = 62,927`, `N_41 = 70,987`, `mem = 20` cap `1,048,576 B`, `p_succ >= 0.39`, `adv = 0`, uniform `phase0_build_w16_cube_64()` building 64-point Gray `R41_W16_CUBE_64`, `p0_build_w16_cube_64 = 262,144` g charged in `PRE`).
- **R9k_v19 Clean-Room Architecture (Beating Live `#1` `91f443c0` & `3789b06b` Under `STRICT dc=3` + Unconditional `ring4096` + Strict `select[32/64]` + `Q4K+2d` + `Wave-27c CC20_655k`!):**
  1. **Phase-1 `M6+M2` 8-Twin (`262,477.26 g/out`):** `19` split `w15` `r41_tick32_t` counters (`B=0` un-ticked exact `1/outer`) + `pdyn` (`r41_tick64_t`) + `s1p` (`r41_tick32_t`), **inline `R41_RING4096_ROT1` macro** (zero pointer arg, zero call, `ZERO` conditional ring writeback, conditional 32-/64-bit `hi` write-back billed strictly as `select[32]=96` / `select[64]=192`, `dc=3`, `56,404,481 g/win` overshoot incl. `21x64` reset); `DC-1` `0 g` `dw14b` (`4,690 g/out`); `DC-2` split `ls0f=22`/`const=21`/`var=23` + `s12_pre_flip` (`17 g`) + `s12_nc = 18,792` = `64,379 g/out`; `DC-3` exact `27/28/29` pair + `hsd31` `s12_b31_dead_strip` (`48 g/call`, `48,171 g/out`) + joint LP `c1_recomp` (`550*7`); `DC-4` `B=30` LSB-only (`31 g`) + `c14p_z=1` `dyn` (`60 g`, `89,299 g/out`); single hoisted `abort_w15` at `B=16` (`<= 9,163,585` nodes = `0.053 g/out << +1 g/out`); `DC-13/DC-26/p1_rch_*` exact `4x tw` (`262,688` inits, `262,144` `tw` calls); `DC-27` verified `phase1_run_outer` (`4,665 g/out (W[16] cube hoisted, saved 10,450 g/out)`, `el14=0`, shared `_ch_ng` + bit-31 `_ch17[31]=ch17p^~el16` = `56` g literal exact, `t1_17p=127`); scalar `s0..s31` `rch` shift register (`720` live bits); `Wave-27b` Option B (`H5_c = 0.876993`, **`H5_RES = 0.876`**, 3-stage GW `F_N = 194.55`).
  2. **Phase-2 `KEY23` Key-Only `Batcher(4096, 4096, t=3, ks=23, kc_sort=16, kc_mrg=17, k_drop=1, win=9/8, MSB is_invalid, bi=0, ci=0)` (`44,392.91 g/dr`, `-32 KiB` RAM buffers!):** Drops `bi12` from `sort(4096)` (`W=23, 137 g/CE`) and `bi12/ci12` from `merge(4096,4096)` (`W=25`, `143/148 g/CE`, `45,058` CEs); pre-cap guarded (`*cfp_io < P2_CAP_FP_MACRO`) **zero-pointer, zero-loop** `r9k_recover_c_2slot` / `r9k_recover_d_2slot` via 2-arg `r9k_blk64(jh, hit)` + `g_rk_w[64]` (`DC-28`, `g_c_orig[0..4095]`/`g_d_orig[0..4095]` compile-time literal copies, zero ABI stack spill, `0 g` addressed memory per `ADDRESSED_MEMORY.md:L27`, `eq24=47 g` vs `SENT_ORIG=0x00800000u`, `dup3`-safe `has2^1`, `64*4,959 + 1,085 = 318,461 g/scan`, `636,932 g/FP` incl. `+12 g/blk` `a0l/a1l` OR, `>= 3`-way key-tie `<= 2.382e-07`); `g_c_a0_hi9` (`w=9, ab=12`), `FP_MACRO = 2,204,867`, `DC-20/DC-21` tiled-64 `U=32` `Batcher` (`2,213,705` / `620,622` g/batch loop+blim/lim+s0+add32 + `CALL_RET`), `DC-22 = 227 g/dr + 36,352 g/batch` (`CPY64/PCK64`), `DC-23 = 17*49 + 119/dr + 144,512 g/batch` (`i+=16`, `o` unrolled), `DC-24 = 949,008 g/batch + 1,285 g/macro` (5 `v10_*` helpers `static inline`; incl. `diff_bl`/sd/`w15_0` `739,856/batch`, `FP_disp=3,507/FP` incl. `compress41 CALL_RET`, `F5=21,472/F5`, `RNG CALL_RET=1,085/mac`), `DC-19` `bool_r40_a0_lo23_folded` (`1,134 g/dr`), `DC-18` `v10_b0 (t=3, c1=0)` (`34,399 g/dr`, `r17=1,122`, exact `Gray(bl)=272.20`), ROM-free `s0_inv`, `0%` HT drop, zero Bloom/HT.
- **Headline Resource Summary (`M = 4096, N_DRAWS = 4096, k_store = 23, kc_sort = 16, kc_mrg = 17, k_drop = 1, win = 9/8, is_valid = 1, f = 0.6700`):**
  - `P1_G_WIN = 2^38 * 59666192074 = 16400917992619802361856`, `P1_WIN_OUTERS = 2^35`, `P1_OUTERS = 563531251221440164049240622891008`, `PRE = 147914137950543081288712740846277948498` (**`preprocessing_log2 = 110.856636015995`**, **`262,477.26 g/out`**, `48.04%` of `TOT`).
  - `P2_G_MAC = 2^40 * 793632000000 = 872607612175122432000000`, `P2_DRAWS = 3747821156532802270235983872000000` (`2^111.529679`), `P2_BATCHES = 914995399544141179256832000000` (`P2_DRAWS / 4096`), `ONL = 166376671956377109458925691915519131965` (**`online_log2 = 111.026329225257`**, **`44,392.91 g/dr`**).
  - Exact Integer Sums: `P0 (3289723005) + P1 (147914137950543081288712740842988208114) + top (17379) == PRE (147914137950543081288712740846277948498)`; `P2 (166240088114926912523583424089343131965) + TC (136583841450196935342267826176000000) == ONL (166376671956377109458925691915519131965)`; `PRE + ONL == TOT (314290809906920190747638432761797080463)`.
  - **`time_log2 = 111.943976148378`** (`~2^111.97`; Locked: `eq14 = 7.966898`, `H4 = 1.00`, `H5 = 0.876`, `Q4K+2d = 2^-123.86801`, `P2 = 1.000x`; **`-0.008501 b` vs `91f443c0` (`111.979258825458`)**, **`-0.017418 b` vs `3789b06b` (`111.988176301525`)**, **`-0.033697 b` vs `R9j` (`112.004455`)**).

### Transparent Reserve & Counter-Regime Sensitivity Matrix (`M=4096, N=4096, ks=23, kc_sort=16, kc_mrg=17, k_drop=1, win=9/8, f=0.67, W7=2048`)
| Regime | `time_log2` | `Delta` vs `3789b06b` (`111.9882`) | `Delta` vs `91f443c0` (`111.9793`) |
|---|---:|---:|---:|
| Conservative `(H4=0.50 / H5=0.876 / Q4K+2d / P2=1.35)` | `112.696581` | `+0.7084` | `+0.7173` |
| Cal `(H4=0.90 / H5=0.876 / Q4K+2d / P2=1.05)` | `112.071244` | `+0.0831` | `+0.0920` |
| **LOCKED CLAIM `ring4096+dc=3` `(1.00 / 0.876 / Q4K+2d / 1.000x)`** | **`111.943976148378`** | **`-0.0174`** | **`-0.0085`** |
| `ring4096+dc=3` + `Q32_1s+1d` + `P2=1.000x` | `111.948668` | `-0.0395` | `-0.0306` |
| `ring4096+NoDC` + `Q32_1s+1d` + `P2=1.000x` | `111.925829` | `-0.0623` | `-0.0534` |
| `LFSR-7` fallback (`ZERO fixed_rotate=0`, `select[32/64]`, `Wave-27c CC20_655k`) | `111.989795` | `+0.0016` | `+0.0105` |
| `d=9` window (`h7` `2.46e-06`) | `111.968280` | `-0.0199` | `-0.0110` |

## 2. Sign-Flipped Route B `s=26`, `M6+M2` 8-Twin Fork & `KEY23` `Batcher(4096, 4096, ks=23, kc_sort=16, kc_mrg=17, k_drop=1, win=9/8, MSB is_invalid)`
- **`W[5]` Fiber (`|F_5[br]| = 18,112`, `2^-17.85534`):** Across all 4 branches `br in 0..3`, `d5(br) = -DW14(br) = 0x81544180 - ((b1<<21)|(b0<<25))` and `ds0(W[5], d5(br)) == -DW13 = 0xdf37ef5e` (`DW13 = 0x20c810a2`). Exhaustive `2^32` scan over `W[5]` yields `|F_5[br]| = 18,112` solutions per branch (`18,112 / 2^32 = 2^-17.85534` exact density on all 4 branches; **offline exhaustive scan; not reproduced by `experiments/`**).
- `M6 = 0x09fe0000`, `M2 = 0xf9fe0000` (`W16_M2 = W16_M6 ^ 0x40200000`, `64/64/96/96`, sorted `FNV-1a-64`: `TW0=24baaef3a1044fe5`, `TW1=09551ecf28044fe5`, `TW2=67e1dc829a957cc5`, `TW3=54ba532b74d57cc5`; `0` collisions across all `640` words). `B=0..15` shared; `B=16` pair-shared (`is_m2 = s ^ b12 ^ 1`).
- `21`-counter **unconditional unrolled `ring4096`** Phase-1 partition (`2^35`-outer window, `stride=4,096`, `hi_cap = units * 2^23`; `B=0` un-ticked exact `1/outer`): `19` ticked `w15` buckets (`N_ALL_TICK = 1766`, `N_ALL = 1767` incl. `b0=1`), `pdyn = 650` (`u64`), `s1p = 470` (`u32`). `pc0/pc1` dropped via exact 1-to-1 bijection.
- **4-Line Formal Proof of `k_drop=1` Parity-Aware `even=9 / odd=8` Window:**
  1. By the 0-1 principle on Batcher's odd-even merge `merge(N, N)` (power-of-2 `N`), dropping the final `k=1` compare-exchange pass leaves a sequence that becomes fully sorted after applying only disjoint swaps `(2m+1, 2m+2)` for `m = 0..N-2` (indices `0` and `2N-1` are already in their final positions).
  2. Therefore every element whose final sorted rank is `s` lies in `{s}` (if `s in {0, 2N-1}`), `{s, s+1}` (if `s` odd), or `{s-1, s}` (if `s >= 2` even).
  3. For any two elements with sorted ranks `sA < sB` and `sB - sA <= 8`, let `lo = min(pos(sA), pos(sB))` and `hi = max(pos(sA), pos(sB))`.
     - If `hi = 2m+2` is **even**, then `s_hi <= 2m+2` and `s_lo >= s_hi - 8 >= 2m-6`; since `2m-6` is even, `pos(s_lo) >= 2m-7`, giving `hi - lo <= (2m+2) - (2m-7) = 9`.
     - If `hi = 2m+1` is **odd**, then `s_hi <= 2m+2` and `s_lo >= s_hi - 8 >= 2m-6`; since `pos(s_lo) >= 2m-7`, giving `hi - lo <= (2m+1) - (2m-7) = 8`.
  4. In `phase2_run_batch` (`i += 2`), even slot `j = i` inspects `w0..w8` (`9` predecessors) and odd slot `j = i + 1` inspects `w0..w7` (`8` predecessors); thus **zero** pair with sorted rank separation `<= 8` (hence every bucket of size `bsz <= 9`) can ever be missed. *(Note on KAT log: `miss_ge10` counts missed *pairs* across buckets of size `>= 10`, whereas the attack requires `>= 1` matching pair per *key*.)*
- `KEY23` layout: `g_c_orig[4096]` (`24`b: bit 23 `is_invalid` + `k23`, `0x00800000u` empty sentinel), `g_c_sorted[4096]` (`k23<<1u` valid core or `0x01fffffeu` empty sentinel with MSB `is_invalid=1`), `g_d_orig[4096]` (`bl_g = bli ^ (bli >> 1u)` is a compile-time loop-constant bijection on `0..511`, so `bi = (q << 9u) | bl_g` is an unconditional deterministic fixed destination covering `0..4,095` at `0 g` wiring), `g_d_buf[4096]` (`k23`), `g_mrg_buf[8192]` (`(is_invalid<<24)|(k23<<1)|is_draw`). Total Batcher buffers = `98,304 B` (`-32,768 B` vs `R9j`).
- `v10_b0 (t=3, c1=0, w14=0x80000000, bl=0..511, q=0..7)` + Gray-code `q` + `bool_r40_a0_lo23_folded` (`1,134 g/dr` exact) + pre-cap guarded zero-pointer, zero-loop `r9k_recover_c_2slot` / `r9k_recover_d_2slot` via 2-arg `r9k_blk64(jh, hit)` + `g_rk_w[64]` (`DC-28`, literal `g_c_orig[0..4095]`/`g_d_orig[0..4095]`, zero ABI stack spill, `0 g` addressed memory, `eq24`, `dup3`-safe `has2^1`, `64*4,959 + 1,085 = 318,461 g/scan`, `636,932 g/FP`, `>=3`-way key-tie `<= 2.382e-07`).

## 3. Verification Tiers, Calibration & Tail Union (`H1..H12`)
- **32-Cell `M6+M2` Mixture Panjer (ALL 3 Calibrations, ZERO Mixing, ALL Probabilities Rounded DOWN!):**
  - Parameters: `M=4096, f=0.6700, lam=2744.320, P2_DRAWS=3747821156532802270235983872000000 (2^111.529679), 0% HT drop, ded=2.0e-3, Wave-27b OptB (ke=16, sb=2, 44 F_NZ atoms, EB_c=13.5150, FN_W7=182.1995, 3-stage GW F_N=194.55 >= exact 194.5238 [mu7=0.888250, mu8=0.994715, FN_W8=8.5968, FN_W9=7.3114], H5_c=0.876993 -> H5_RES=0.876), P(tail)=0.0583`.
  - `S_18` (`B=18` intermediate state, `16` `(tw,di)` cells x `2` twins = `32` cells) 2nd-cumulant penalty: `(1 - pr) * 0.5 * cv_mix^2 * (P2_DRAWS * q)^2 * E[N] * F_N`.
  - | Calibration (`n` OS-seeded cores) | `raw_pt` | `cv_mix` | `32w` | `192w` | `192k` | `400w` | **`4k+2d`** | `pool` |
    |---|---:|---:|---:|---:|---:|---:|---:|---:|
    | **`CC20_655k` (primary, RFC 8439)** | `2^-123.82700` | `0.584930` | `0.401960` | `0.401253` | `0.400401` | `0.400976` | **`0.397348`** | `0.399667` |
    | `CC20_524k` (fresh-only, `Wave-27c`) | `2^-123.82728` | `0.584984` | `0.401039` | `0.400218` | `0.399225` | `0.399895` | **`0.395994`** | `0.399590` |
    | `SM64_786k` (independent SplitMix64) | `2^-123.82698` | `0.584597` | `0.402584` | `0.401958` | `0.401205` | `0.401713` | **`0.398276`** | `0.399640` |
  - **Every single cell across all 3 calibrations strictly exceeds `0.39` (zero cross-calibration mixing, all rounded down via `floor(x*1e6)/1e6`).**
- **Offline `c1=0` `CV_1` Independence Check (`H10`, NOT a live `experiments/` check):** `1,000` random macros x `16` `w15[31:28]` draws = `16,000` `CV_1`s (`f1_v10b0_kat`): `intra_macro_cv1_collisions = 0`, `intra_macro_a0_collisions = 0`, `global_a0_collisions = 0`, `cv1_mean_HD = 128.0463/256`, `a0_mean_HD = 16.0056/32`, `max |z| = 3.668 < 4.3` (Bonferroni across `4,096` bits).
- **Pure-Pairwise Cantelli + Markov Tail Union (`H7`, `7` explicit terms, `1.53022e-03 << 2.000e-3`):**
  - `rch_iter_next` Markov (`2^32`): `3.2298e6 / 2^32 = 7.51996e-04` | `FP_MACRO=2,204,867` Cantelli incl. 2-way dup + fixed-`M` core-tie `Var(E[FP|C])` (`E=2,099,200.00, Var=3.160e+06, sd=1777.63`): `2.82930e-04` | `MATCH_MACRO=7,011` Cantelli (`E=Var=4,096`): `4.81807e-04` | `Batcher(4096,4096,ks=23,kc_sort=16,kc_mrg=17,k_drop=1,win=9/8)` conditional-on-`E_col` window drop (`P(Bin(8190, 2^-16) >= 8) = 1.31602e-12 <= P(Pois(8190/65536) >= 8) = 1.32039e-12`): `1.32039e-12` | `21` `P1` `ring4096` / `EQ14` / `F13` counter aborts (conservative Chebyshev ceiling, `1/(1 + 1580^2) < 4.1e-7 << 1.0000e-5`, `>1,580 sd_win`): `1.00000e-05` | `W12/C1/C2/INS/F5`: `3.25000e-06` | `2`-slot `>=3`-way key-tie (either side): `2.38225e-07` (sum = **`1.53022e-03`**; `ded = 2.0e-3` retained in Panjer as conservative reserve).
  - **Conditional-on-`E_col` `9/8` Window Theorem (No Macro-Batch Union Factor):** Condition on `E_col` (at least one true 41-round collision exists in a macro; let `(c*, d*)` be the lexicographically first such pair, occurring in batch `b*`). The `9/8` Batcher window drops `(c*, d*)` only if `>= 8` of the `M - 1 <= 4,095` other cores and `N - 1 = 4,095` other draws in `b*` share its top-16 key bits (dropping non-colliding false positives never lowers `p_succ`). Under `H10`, this background count is dominated by `Bin(8190, 2^-16)`, so `P(window_drop | E_col) <= P(Bin(8190, 2^-16) >= 8) = 1.31602e-12 <= P(Pois(8190/65536) >= 8) = 1.32039e-12`.
- **`H6` Unconditional `Y_clip` Maurer-Pontil LCB Proof:** Each `ho4096` observation is truncated via `Y_clip = min(Y, c)` with ceiling `c = 2^-122` (`clip=` counts truncated samples, e.g. `43, 39, 46, 56` in `tw=0`), so `0 <= Y_clip <= Y` almost surely; therefore Maurer-Pontil applied to `Y_clip` yields a mathematically unconditional LCB on `E[Y_clip] <= E[Y]` without assuming `Y <= 2^-122`.
- **Calibration Provenance:** Sec. 8.1 (`16.78M` + `R9j` `1M`-outer split census), Sec. 8.2 (`Wave-27b` `W9/W8=65,536, W7=262,144/mode`, OptB `ke=16, sb=2`), Sec. 8.3-8.4 (`Wave-27c` `655,360` pooled `CC20` + `786,432` `SM64` = **`1,441,792` OS-seeded `ho4096` cores**). Primary `CC20_655k` 32-cell `raw_pt=2^-123.82700`, `mix_32w=2^-123.85553`, `Q4K+2d=2^-123.86801`.


### 3.0 `H13` Grouped `K=64` `W[16]` Cube Yield, Variance & Dependence Calibration (`calib_r41_w16_cube_grouped.c`, `N_TOT = 262,144`)
- **Uniform construction (`p0_build_w16_cube_64`):** `phase0_build_w16_cube_64()` derives all 64 Gray-ordered `R41_W16_CUBE_64` entries at runtime from `B7_RW16 = 0xfd0c39ad` and 6 single-bit masks `{0x10, 0x40, 0x80, 0x100, 0x200, 0x400}`; conservative charge `64 * 4,096 = 262,144` gates included in `PRE` and `TOT` (`nonuniform_advice_log2_bytes = 0`).
- **Grouped (`4,096 x 64`) vs. IID (`262,144 x 1`) outer calibration:** `DCONST0[6:0]==0` rate: IID `0.007660` vs. grouped `0.007523` (`z = -0.407`; no statistically significant difference detected on this proxy, does not establish equality of full downstream core-yield distributions); super-outer variance ratio `Fano = 2.9211` (`var_sup = 1.42104` vs. IID `0.48648`); intra-cube Hamming distance (vs. `16.000`): `A9 = 4.000`, `DCONST0 = 13.088`, `C13 = 11.255`.
- **Impact on `H4`/`H7`/`H8`:** Under `sqrt(Fano) = 1.709x` wider `sd_win`, `R9k_v19`'s `> 1,580 sd_win` headroom on the 21 `ring4096` counters remains `> 924 sd_win` (Chebyshev `1/(1+924^2) = 1.17e-6 << 1.00000e-5`). At yield `~2^-47` cores/outer (`~2^-41` cores/super-outer), the probability that two retained cores in an `M = 4,096` bank share a super-outer is `C(4096,2) * 2^-41 ≈ 2^-18` (`3.8e-6`).
### 3.1 Experiment Trust Scope & Unconditional vs. Conditional Claims
- **Unconditional resource bounds:** Every fixed gate cap (`P1_CAP_*`, `P2_CAP_*`, `21` unconditional `ring4096` counters, single hoisted `abort_w15` (`B=16`, `<= 9,163,585` nodes/outer), `KEY23` `Batcher` network sizes, zero-pointer zero-loop `r9k_recover_c_2slot`/`r9k_recover_d_2slot` (`r9k_blk64`, literal `[0..4095]`) straight-line scans, `PEAK_RAM = 827,152 B <= 1,048,576 B`, C99 `sizeof` static-RAM compile-time check `<= 600,000 B`) and `absolute_gate_work_bound = 314290809906920190747638432761797080463` hold **unconditionally** from the C program structure regardless of SHA-256 or PRNG behavior.
- **Conditional success probability:** The end-to-end target `p_succ >= 0.39` is **conditional on `H1..H13`**.
- **Cross-Phase Zero-Cap Row (`rand_uniform256_draws`):** Spans both phases (`P1_OUTERS + P2_G_MAC`, unit cap `0` g); excluded from phase-split subtotals.
- **Experiment Trust Scope:** None of the five scripts in `experiments/` returns a full 41-round SHA-256 collision (the randomized cross-check `Batcher(64,64,k=21,d=4)` and full `4096x4096` init check validate network logic, not `2^111.95` search; `verify_r41_stats_bounds.py` live-recomputes all 21/21 gated cells across `CC20_655k`, `CC20_524k`, and `SM64_786k`). Note that `verify_r41_w97_closure.py` checks algebraic feasibility via constructed back-solved states (confirming path equations exist, not random-draw hit rates). Organizer replay executes deterministic `python-message-pairs-v1` scripts against their declared digest-XOR masks (`0xff` or `0x01`) without validating internal prose predicates, checking external C logs, or inferring full-scale `2^112` collision probability. Deepest live gates (`live_h21_hits`/`live_f26_hits >= 1`) activate at `n >= 128` trials (`4,096` live `CV_1s` at `n = 256` trials, organizer default).

## 4. Freestanding C99 Memory, Stack & Static-Hygiene Audit (`PEAK_RAM = 827,152 B <= 1,048,576 B`, C99 `sizeof` static-RAM compile-time check `<= 600,000 B`)
- **Source:** `r41_4br_sf_r9k_v20_adv_w16cube.c` (`165,427` B, `2,640` lines, SHA-256 `8f3d0ec677f01ba6e2503f1de52b5c4eb4648628f3d5a037843bedca586ed6c7`; adds uniform `phase0_build_w16_cube_64()`, `R41_W16_CUBE_64[64]` in `.bss` (+256 B), `phase1_hoist_w16_ctx()`, and `phase1_run_outer_from_w16()` over `R9k_v19`). Verified on OrbStack `gcc:13` (`-Wall -Wextra -Werror -Wshadow`, `nm -u = independent_uniform_random256` only): `-Os` `text=265,695, data=0, bss=545,920, dec=811,615, sum_frames=27,680` (`PEAK_RAM≈840,319 B`); `-O2` `text=315,922, data=0, bss=545,920, dec=861,842, sum_frames=26,192` (`PEAK_RAM≈889,058 B`).
- **`-Os` (`clang`, macOS arm64):** `807,712` + `COMMON 256` + `50` frames (`18,160`: `_phase2_run_batch` `1,616 B` + `_batcher_sort_4096_d23` `1,280 B` + `_batcher_sort_4096_c25` `1,216 B` + `_r9k_blk64` `816 B` + `_s12_b31_dead_strip` `768 B` + `_phase1_close_w13_cand` `576 B` + `_r41_4br_sf_r9k_v12_m4096_attack` `448 B` + `_phase1_close_f13_coset` `400 B` + 42 smaller; `r9k_recover_{c,d}_2slot` = `0 B`!) + `1,024` = **`827,152 B`** (`source const = 196 B`, compiler literals+const = `1000 B`, `221,424 B` spare).
- **`-O2` (`clang`, macOS arm64):** `889,504` + `COMMON 256` + `49` frames (`18,048`: `_phase2_run_batch` `1,616 B` + `_batcher_sort_4096_d23` `1,280 B` + `_batcher_sort_4096_c25` `1,216 B` + `_r9k_blk64` `816 B` + `_phase1_close_w13_cand` `576 B` + `_s12_b31_dead_strip` `544 B` + `_r41_4br_sf_r9k_v12_m4096_attack` `528 B` + `_phase1_close_f13_coset` `400 B` + 41 smaller) + `1,024` = **`908,832 B`** (`source const = 196 B`, compiler literals+const = `968 B`, `139,744 B` spare).
- **`-O3` (`clang`, macOS arm64):** `890,120` + `COMMON 256` + `49` frames (`17,760`: top `_phase2_run_batch` `1,616 B`) + `1,024` = **`909,160 B`** (`139,416 B` spare).
- **`-O0` (`clang`, macOS arm64, unoptimized diagnostic):** `static = 1,006,048 B` + `COMMON 256` + `1,024` + max call-chain `<= 28,208 B` (`n_fr=150`, `loose_fr=56,658 B`) = **`1,035,536 B <= 1,048,576 B`** (`-O0` emits `_memcpy`; `-Os/-O2/-O3` emit zero `_memcpy` and stay `< 910 KiB` even under full `sum_frames`!).
- **Floating-Point & ROM/Shift Audit:** `0` source FP ops, `0` FP arithmetic on GNU `gcc 15.2.0` x86-64 and Ubuntu `clang 21.1.8` x86-64 (Apple `clang` arm64: `72` [`-Os`] / `75` [`-O2`] / `75` [`-O3`] non-arithmetic `fmov`/`fneg`). `0` data-dependent ROM reads (`r41_ring4096_reset` uses literal `r[0u..63u]` via `R41_RST8`; `v10_hoist_batch` uses literal `SHA256_K[0u..14u]` and `b0[0u..14u]` via `R41_HR`; `sha256_complete_2blk_r41` uses literal `g_pad_w[0u..15u]`; `phase2_verify_match` uses literal `R41_SB(0u..15u)` -- `0` runtime loop vars in all 4 functions!). Zero **data-dependent** shift amounts; all shift amounts are compile-time bounded (`W in (7, 11, 18, 20, 32)`, `tz in (0, 1, 2, 7, 21, 25)`, `B` token-pasted; `f13_delta_W`, `bool_addW`, `bool_subW`, `bool_add32_const` enumerated by call site).
- **Addressed-Memory Lowering Justification (Verbatim Policy Basis & Runtime-Index Contrast):**
  - Verbatim `ADDRESSED_MEMORY.md:L27`: `"Fixed-address reads and unconditional assignments to fixed destinations can use wiring."`
  - Verbatim `packet.json` `addressed_memory.alternatives`: `"A fixed-address read or unconditional fixed-address copy to a fixed destination can use wiring."`
  - Verbatim `gate-ledger-verify-v4.md:L28-30`: `"Fixed-address reads may use wiring. A write can use wiring only for an unconditional update to an established fixed destination, with any selection and control charged."`
  - In `DC-28`, `g_{c,d}_orig[B+k]` and `g_rk_w[k] = ...` use **compile-time literal fixed addresses** (zero address decoder/mux, unconditional staging copy -> `0 g` wiring, 2-arg `r9k_blk64(jh, hit)` -> zero ABI stack spill), whereas `p1_ins_mem_w24_ab12` (index `g_ncores`) and `p2_match_core_r32_ab12` (indices `ci0`, `bi0`) use **runtime-dependent** 12-bit indices and therefore pay full `write(24,12)` / `read(32,12)` caps! All `130` `CALL_RET`s/FP are billed explicitly, and `DC-28` is conservatively billed on every `cfp` increment even though `ch2`/`bh2` paths perform `0` scans.
- **Data-Oblivious Static-Circuit Lowering Proof & `1 MiB` `.text` Cap Evidence (Why Remaining Constant-Bound Loops Are Not Literally Macro-Expanded):**
  - Four small constant-bound array-access loops (`r41_ring4096_reset`, `v10_hoist_batch`, `g_pad_w[1..14]`, `store_be32[0..15]`) are **literally macro-unrolled** (`0` runtime loop vars, `0` runtime indices).
  - Five remaining array-access loop sites (`batcher_sort_4096_c25` [`DC-17`], `batcher_sort_4096_d23` [`DC-20`], `batcher_merge_4096_4096_k25` [`DC-21`], `phase2_run_batch` `bli=1..511` / `CPY64` / `PCK64` [`DC-22`], and `i=0..8176 step 16` `ADJ_PAIR` [`DC-23`], plus one-time `phase0_init_r41` `i=0..4095`) are **purely data-oblivious**: every loop index (`g, p, k, s, t, b, i, bli`) and derived offset (`blk, blim, lim, step, bl_g = bli ^ (bli >> 1u), _bi = (q << 9u) | bl_g, OFF`) depends **solely on compile-time constants** (zero dependence on `g_rnd`, messages, or array contents; `bl_g` is a bijection on `0..511`, so `g_d_orig[_bi]` and `g_d_buf[_bi]` write every slot `0..4,095` unconditionally exactly once). Under verbatim `ADDRESSED_MEMORY.md:L27` and `gate-ledger-verify-v4.md:L28-30`, each site lowers 1-for-1 to fixed-address wiring / fixed-wire compare-exchange gates (`138,495` sort CEs / `45,058` merge CEs, verified in `verify_r41_batcher_v10.py`), with **all** loop-control and index `add32` gates still conservatively billed.
  - **Measured freestanding `.text` + stack `PEAK_RAM` proof that literal C expansion breaches `mem=20` (`1,048,576 B`):**
    | Expansion Variant | Apple `clang -Os` obj | Apple `clang -O2` obj | `gcc 15.2.0 -O3` `PEAK_RAM` | Ubuntu `clang 21.1.8 -O2` `PEAK_RAM` | Fits `1,048,576 B`? |
    |---|---:|---:|---:|---:|---|
    | `v19` (`RST8`+`HR`+`pad`+`SB` + 16 `inline` defs = `20/20` plain-`static`) | `807,712` | `889,504` | `922,553` | `1,034,482` | **YES (all toolchains)** |
    | `vB` (`R41_RST8`+`R41_HR` + literal `CPY4096`+`PCK4096`) | `827,416` | `909,804` | **`1,055,889`** | **`1,061,778` (est. `sub_rsp`)** | **NO (`> 1 MiB`)** |
    | `vC` (`vB` + `BLI512` helper) | `889,552` | `971,804` | n/a (exceeds `vB`) | n/a (exceeds `vB`) | **NO (`> 1 MiB`)** |
    | `vD` (`vC` + `WIN8192` helper) | `975,384` | **`1,057,640` (obj alone)** | n/a | n/a | **NO (`> 1 MiB` even obj alone)** |
    | Literal `Batcher` (`322,048` CEs) | `> 3,000,000` (est.) | `> 3,000,000` (est.) | `> 3,000,000` | `> 3,000,000` | **NO (`> 3x` cap)** |
- **Second Independent Toolchain (GNU `gcc 15.2.0` x86-64 w/ `-fstack-usage` + Ubuntu `clang 21.1.8 -Os/-O2`):** `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` (`-std=c99 -ffreestanding -fno-builtin -fno-stack-protector -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -Wshadow -Wframe-larger-than=4096 -fstack-usage`): `gcc Os: text=259783, data=0, bss=545664, dec=805447 frames=27728 n_fr=105 max_fr=[r41_4br_sf_r9k_v12_m4096.c:1164:24:f13_8cos_prefix_dag_opt=944] PEAK=834199 XMM=0 FP_ARITH=0 COMMON=0 nm_u=[ U independent_uniform_random256 ]`; `gcc O2: text=321875, data=0, bss=545664, dec=867539 frames=26144 n_fr=85 max_fr=[r41_4br_sf_r9k_v12_m4096.c:1164:24:f13_8cos_prefix_dag_opt=1312] PEAK=894707 XMM=10747 FP_ARITH=0 COMMON=0 nm_u=[ U independent_uniform_random256 ]`; `gcc O3: text=355777, data=0, bss=545664, dec=901441 frames=20088 n_fr=79 max_fr=[r41_4br_sf_r9k_v12_m4096.c:1164:24:f13_8cos_prefix_dag_opt=1088] PEAK=922553 XMM=10639 FP_ARITH=0 COMMON=0 nm_u=[ U independent_uniform_random256 ]`; `gcc LFSR: text=233338, data=0, bss=534976, dec=768314 frames=27840 n_fr=91 max_fr=[r41_4br_sf_r9k_v12_m4096.c:1164:24:f13_8cos_prefix_dag_opt=944] PEAK=797178 XMM=0 FP_ARITH=0 COMMON=0 nm_u=[ U independent_uniform_random256 ]`; `Ubuntu clang version 21.1.8 (6ubuntu1)`: `clang 21.1.8 -Os: text=394991, data=0, bss=545632, dec=940623, sum_frames=23576 (n_fn=73, top: phase2_run_batch=1656, batcher_sort_4096_c25=1168, batcher_sort_4096_d23=1168), +1024 -> PEAK_RAM=965,223 B <= 1,048,576 B (+83,353 B spare)`; `clang 21.1.8 -O2: text=464370, data=0, bss=545632, dec=1010002, sum_frames=23456 (n_fn=70, top: phase2_run_batch=1640, batcher_sort_4096_c25=1168, batcher_sort_4096_d23=1168), +1024 -> PEAK_RAM=1,034,482 B <= 1,048,576 B (+14,094 B spare)` (all `FP_ARITH=0`, `COMMON=0`, `nm_u=[U independent_uniform_random256]`, all `gcc` `<= 922,553 B`, Ubuntu `clang 21.1.8` `<= 1,034,482 B`!).
- **`ASan+UBSan -Werror` KATs directly on `r41_4br_sf_r9k_v12_m4096.c` (16 `static inline` edits incl. `p11` + `v10_*` + `RST8`, `HR`, `g_pad_w`, `SB`, `ring4096`, `w64_2arg`, `rc=2u`, 500 padded `Batcher`):**
```text
PASS R9k_v19 literal RST8 + inline R41_RING4096_ROT1 wraparound (4095->0, 4096->1, 8191->1, 8192->2 + abort_w15=1, u32 & u64)
PASS R9k_v19 literal HR(0..14) v10_hoist_batch vs loop ref: 4096 vectors (bad=0)
PASS R9k_v19 literal g_pad_w[1..14] sha256_complete_2blk_r41 (bad=0)
PASS R9k_v19 static-inline p11+v10_* (incl. s0_inv) Gray(bl)xGray(q) vs 41R FIPS: 32768 draws (bad=0)
PASS R9k_v19 w64_2arg 2-slot sentinel+edge+dup3 (bad=0)
PASS R9k_v19 macro-break cfp cap (rc=2u) (bad=0)
PASS R9k_v19 Batcher sort_c25/d23 + mrg_k25 k_drop=1 500 padded batches (bad_sent=0)
```
*(Prior unchanged `DC-27` 100k, `0-1-2` all-pos `N=32,64`, and `20,000` full + `5,000` padded `Batcher` `k_drop=1` KATs remain intact since those function bodies are byte-identical.)*

## 5. Gate Basis Summary
Basis (`collision-gates-v3`): 2-input `AND/OR/XOR = 1` g; `NOT`/constants/fixed-wiring = `0` g; `mux1 = 3` g; `add[32] = 154` g, `add[64] = 314` g, `unsigned_compare[32] = 125` g, `unsigned_compare[64] = 253` g; `ch32 = 64` g (via `g^(e&(f^g))`, `96` g ceiling used in `DC-18`/`DC-24`!), `maj32 = 128` g (chained `xab` `maj32 = 96` g), `bool_add32_const(tz) = 61 - 2*tz` g. Fixed-rotate `ror4096_1 = 0` g (`LFSR-7` fallback disclosed in Sec. 1 and compiled cleanly via `-DR9H_USE_LFSR7=1`; `lfsr`/`mid6` fields and resets are `#if R9H_USE_LFSR7`-guarded so zero dead `mid6` state exists on the default build).

## 6. Exact Gate-Ledger Tables (`hashsmash-gate-ledger-v3`, `76` Rows)
`absolute_gate_work_bound = 314290809906920190747638432761797080463`, **`time_log2 = 111.943976148378`** (`preprocessing_log2 = 110.856636015995`, `online_log2 = 111.026329225257`).
### 6.1 Integer, Control, Randomness & Addressed-Memory Categories
| Category ID | Exact Count | Basis | Unit Cap | Citation Anchor |
|---|---|---|---|---|
| `rand_uniform256_draws` | `563531252094047776224363054891008` | `worst_case` | `0` g | `[LEDGER-CITE:rand_uniform256_draws]` |
| `p0_mem_w32_ab12` | `8192` | `exact` | `401406` g | `[LEDGER-CITE:p0_mem_w32_ab12]` |
| `p0_int32_ctrl` | `4096` | `exact` | `154` g | `[LEDGER-CITE:p0_int32_ctrl]` |
| `p0_int32_ucmp` | `4097` | `exact` | `125` g | `[LEDGER-CITE:p0_int32_ucmp]` |
| `p1_outer_int32_ucmp` | `32801835985239604723712` | `worst_case` | `125` g | `[LEDGER-CITE:p1_outer_int32_ucmp]` |
| `p1_outer_int64_add` | `1127062502442880328098481245782016` | `worst_case` | `314` g | `[LEDGER-CITE:p1_outer_int64_add]` |
| `p1_outer_int64_ucmp` | `1127062502459281246091101048143872` | `worst_case` | `253` g | `[LEDGER-CITE:p1_outer_int64_ucmp]` |
| `p1_win_loop_add64` | `16400917992894680268800` | `exact` | `314` g | `[LEDGER-CITE:p1_win_loop_add64]` |
| `p1_win_loop_ucmp64` | `16400917993169558175745` | `exact` | `253` g | `[LEDGER-CITE:p1_win_loop_ucmp64]` |
| `p1_rch_inc_add64` | `70441406402680021069105031282688` | `program_enforced_limit` | `314` g | `[LEDGER-CITE:p1_rch_inc_add64]` |
| `p1_rch_cap_ucmp64` | `70450014129271923705218208890880` | `program_enforced_limit` | `253` g | `[LEDGER-CITE:p1_rch_cap_ucmp64]` |
| `p1_rch_step_add32` | `986179689637520287086171090059264` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_rch_step_add32]` |
| `p1_rch_step_bit32` | `4367367196966161271381614827405312` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_rch_step_bit32]` |
| `p1_rch_ctrl_scmp32` | `70445714727025665816797909090304` | `program_enforced_limit` | `127` g | `[LEDGER-CITE:p1_rch_ctrl_scmp32]` |
| `p1_rch_ctrl_ucmp32` | `211324219208040061518465233584128` | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_rch_ctrl_ucmp32]` |
| `p1_rch_sols_add32` | `845404584940801378839931715059712` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_rch_sols_add32]` |
| `p1_rch_sols_bit32` | `1409000461027426222548814806384640` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_rch_sols_bit32]` |
| `p1_rch_sols_eq32` | `140882812805360041012310155722752` | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p1_rch_sols_eq32]` |
| `p1_rch_sols_ucmp32` | `70447855506049406494360597430272` | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_rch_sols_ucmp32]` |
| `p1_w9w8w7_int32_add` | `241456336099990655805715120128` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_w9w8w7_int32_add]` |
| `p1_w9w8w7_int32_bit` | `281699058783322431773334306816` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_w9w8w7_int32_bit]` |
| `p1_w9w8w7_int32_eq` | `40242722683331775967619186688` | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p1_w9w8w7_int32_eq]` |
| `p1_w9w8w7_int32_ucmp` | `20121361341665887983809593344` | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_w9w8w7_int32_ucmp]` |
| `p1_ins_mem_w32_ab12` | `106496` | `program_enforced_limit` | `401406` g | `[LEDGER-CITE:p1_ins_mem_w32_ab12]` |
| `p1_ins_mem_w24_ab12` | `4096` | `program_enforced_limit` | `303102` g | `[LEDGER-CITE:p1_ins_mem_w24_ab12]` |
| `p1_ins_mem_w25_ab12` | `4096` | `program_enforced_limit` | `315390` g | `[LEDGER-CITE:p1_ins_mem_w25_ab12]` |
| `p1_ins_mem_w9_ab12` | `4096` | `program_enforced_limit` | `118782` g | `[LEDGER-CITE:p1_ins_mem_w9_ab12]` |
| `p1_ins_alu_add32` | `65536` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_ins_alu_add32]` |
| `p1_ins_alu_bit32` | `131072` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_alu_bit32]` |
| `p1_ins_guard_ucmp` | `24576` | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_ins_guard_ucmp]` |
| `p1_f13_int64_inc` | `338823164784426200960214874718208` | `program_enforced_limit` | `314` g | `[LEDGER-CITE:p1_f13_int64_inc]` |
| `p1_f13_int64_cap` | `677646329568852401920429749436416` | `program_enforced_limit` | `253` g | `[LEDGER-CITE:p1_f13_int64_cap]` |
| `p2_mac_loop_int64` | `1745215224353543398883329` | `worst_case` | `314` g | `[LEDGER-CITE:p2_mac_loop_int64]` |
| `p2_mac_setup_mem` | `13961721794801958912000000` | `worst_case` | `1566` g | `[LEDGER-CITE:p2_mac_setup_mem]` |
| `p2_mac_setup_alu` | `1745215224350244864000000000` | `worst_case` | `154` g | `[LEDGER-CITE:p2_mac_setup_alu]` |
| `p2_fp_a0_r9_ab12` | `1923983728033725671276544000000` | `program_enforced_limit` | `110565` g | `[LEDGER-CITE:p2_fp_a0_r9_ab12]` |
| `p2_match_core_r32_ab12` | `152946299223994584268800000000` | `program_enforced_limit` | `393120` g | `[LEDGER-CITE:p2_match_core_r32_ab12]` |
| `p2_match_b0_w32_ab4` | `1923983728033725671276544000000` | `program_enforced_limit` | `1566` g | `[LEDGER-CITE:p2_match_b0_w32_ab4]` |
| `p2_match_blk_r32_ab4` | `30785093935553706530439168000000` | `program_enforced_limit` | `1440` g | `[LEDGER-CITE:p2_match_blk_r32_ab4]` |
| `p2_match_cv_rw32_ab3` | `30785093935553706530439168000000` | `program_enforced_limit` | `782` g | `[LEDGER-CITE:p2_match_cv_rw32_ab3]` |
| `p2_match_f5_m1_w32_ab4` | `893550194867325370368000000` | `program_enforced_limit` | `1566` g | `[LEDGER-CITE:p2_match_f5_m1_w32_ab4]` |
| `p2_match_f5_out_w8_ab7` | `3574200779469301481472000000` | `program_enforced_limit` | `3326` g | `[LEDGER-CITE:p2_match_f5_out_w8_ab7]` |
| `p2_match_alu_add32` | `2092013922441779421904896000000` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p2_match_alu_add32]` |
| `p2_match_alu_bit32` | `288181281743670708535296000000` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p2_match_alu_bit32]` |
| `p2_match_alu_eq32` | `1936233393693440039976960000000` | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p2_match_alu_eq32]` |
| `top_level_frame_add64` | `2` | `exact` | `314` g | `[LEDGER-CITE:top_level_frame_add64]` |
### 6.2 Direct Gate Components
| Component ID | Exact Gates | Decomposition / Citation Anchor |
|---|---|---|
| `p1_s12_hdr_bool` | `2642961568228554369390938521358827520` g | `Table DC-1` / `[LEDGER-CITE:p1_s12_hdr_bool]` |
| `p1_s12_b15_bool` | `36279578422385375136931936597740355584` g | `Table DC-2` / `[LEDGER-CITE:p1_s12_b15_bool]` |
| `p1_s12_b14_chk_bool` | `27145863902587994142415970045282746368` g | `Table DC-3` / `[LEDGER-CITE:p1_s12_b14_chk_bool]` |
| `p1_s12_car_bool` | `50322777202823713227792990779591360512` g | `Table DC-4` / `[LEDGER-CITE:p1_s12_car_bool]` |
| `p1_s12_cnt_ring_bool` | `6691025123776740895883027273750675456` g | `Table DC-5` / `[LEDGER-CITE:p1_s12_cnt_ring_bool]` |
| `p1_s12_ctrl_bool` | `5788593012546633365113799678336434176` g | `Table DC-6` / `[LEDGER-CITE:p1_s12_ctrl_bool]` |
| `p1_eq14_lo7_bool` | `6638961670639786572664103778278965248` g | `Table DC-7` / `[LEDGER-CITE:p1_eq14_lo7_bool]` |
| `p1_f13_8cos_bool` | `4732535447757654497685522751038685184` g | `Table DC-8` / `[LEDGER-CITE:p1_f13_8cos_bool]` |
| `p1_f13_mid18_bool` | `1204990421532193141521820489133064192` g | `Table DC-9` / `[LEDGER-CITE:p1_f13_mid18_bool]` |
| `p1_f13_hi32_bool` | `5477523735090355349330186389684224` g | `Table DC-10` / `[LEDGER-CITE:p1_f13_hi32_bool]` |
| `p1_ctrl_we_eq14` | `1116073643044062244899521053635641344` g | `Table DC-11` / `[LEDGER-CITE:p1_ctrl_we_eq14]` |
| `p1_ctrl_we_outer` | `613685532580148338649623038328307712` g | `Table DC-12` / `[LEDGER-CITE:p1_ctrl_we_outer]` |
| `p1_ctrl_we_rch` | `240868508195301716062652792735531008` g | `Table DC-13` / `[LEDGER-CITE:p1_ctrl_we_rch]` |
| `p1_rch_mux32_bool` | `78612609545390902884869066893295616` g | `Table DC-14` / `[LEDGER-CITE:p1_rch_mux32_bool]` |
| `p1_ctrl_we_w987` | `6036408402499766395142878003200` g | `Table DC-15` / `[LEDGER-CITE:p1_ctrl_we_w987]` |
| `p1_ctrl_we_ins` | `16363520` g | `Table DC-16` / `[LEDGER-CITE:p1_ctrl_we_ins]` |
| `p1_sort_cores_batcher_bool` | `22712050` g | `Table DC-17` / `[LEDGER-CITE:p1_sort_cores_batcher_bool]` |
| `p2_v10_draw_bool` | `128921299963571865293847609212928000000` g | `Table DC-18` / `[LEDGER-CITE:p2_v10_draw_bool]` |
| `p2_r40_a0_lo23_bool` | `4250029191508197774447605710848000000` g | `Table DC-19` / `[LEDGER-CITE:p2_r40_a0_lo23_bool]` |
| `p2_batcher_sort_bool` | `19387476097757987511507206799360000000` g | `Table DC-20` / `[LEDGER-CITE:p2_batcher_sort_bool]` |
| `p2_batcher_mrg_bool` | `6651843620555392530514289098752000000` g | `Table DC-21` / `[LEDGER-CITE:p2_batcher_mrg_bool]` |
| `p2_bi_oe_bool` | `884017315297174735491912695808000000` g | `Table DC-22` / `[LEDGER-CITE:p2_bi_oe_bool]` |
| `p2_adj_win98_bool` | `3700153556198150691361419952128000000` g | `Table DC-23` / `[LEDGER-CITE:p2_adj_win98_bool]` |
| `p2_ctrl_we_batch` | `875085665974809590642560510413766659` g | `Table DC-24` / `[LEDGER-CITE:p2_ctrl_we_batch]` |
| `top_level_call_ctrl_bool` | `16751` g | `Table DC-25` / `[LEDGER-CITE:top_level_call_ctrl_bool]` |
| `p1_rch_sr_bool` | `304738830078580362580615382282797056` g | `Table DC-26` / `[LEDGER-CITE:p1_rch_sr_bool]` |
| `p1_outer_direct_bool` | `2628873286948018365289707505786552320` g | `Table DC-27` / `[LEDGER-CITE:p1_outer_direct_bool]` |
| `p2_key23_recover_bool` | `1225446803863976959257511723008000000` g | `Table DC-28` / `[LEDGER-CITE:p2_key23_recover_bool]` |
| `p1_win_enclosing_loop_bool` | `1690593753877532426053428566818819` g | `Table DC-29` / `[LEDGER-CITE:p1_win_enclosing_loop_bool]` |
### 6.3 Target Compressions (`N_41 = 70,987` g; `2,204,964 = 2,204,867 FP + 6*16 F5 + 1` harmless slack; schema `hashsmash-gate-ledger-v2` forbids `cap` field on `target_compressions`, so `70,987` is anchored here)
| Item | Exact Count | Unit Cap | Citation Anchor |
|---|---|---|---|
| `target_compressions` | `1924068370972106658152448000000` | `70987` g (`N_41`) | `[LEDGER-CITE:target_compressions]` |

### 6.4 Disjointness & Top-Level Derivation
- All `49` non-`do-while(0)` `for`/`while` lines in `r41_4br_sf_r9k_v12_m4096.c` are closed (zero `jh` loops inside `r9k_recover_c_2slot`/`r9k_recover_d_2slot`, AND zero loops in `r41_ring4096_reset` [`R41_RST8`], `v10_hoist_batch` [`R41_HR(0u..14u)`], `sha256_complete_2blk_r41` [`g_pad_w[1u..14u]`], and `phase2_verify_match` [`R41_SB(0u..15u)`]; remaining data-oblivious constant-bound array loops `DC-17`/`DC-20`/`DC-21`/`DC-22`/`DC-23`/`phase0_init_r41` lower to fixed-address wiring per verbatim `ADDRESSED_MEMORY.md:L27` + `gate-ledger-verify-v4.md:L28-30` and stay looped solely for the `1,048,576 B` `.text` cap proved in Sec. 4) (`bool_add32_const/addW/subW/f13` are compile-time constant-bound unrolled DAGs; every runtime loop is explicitly billed in `p0_*`/`p1_*`/`p2_*`/`DC-5`/`DC-13`/`DC-15`/`DC-17`/`DC-20..26`/`DC-28`/`DC-29`). Zero overlapping rows: `DC-5` owns all `21` unconditional unrolled `ring4096` counters (`20` `u32` + `1` `u64`, zero conditional ring writeback, strict `select[32/64]` on `hi`, strict `dc=3`, `56,404,481 g/win` overshoot incl. `21x64` reset); `DC-1..DC-4, DC-6` match C line-for-line (`dw14b` `0` g, folded const `dw15b/c15p_z/b15c`, `s12_nc = 18,792` incl. `hpf->hsd31`, `s1p=17 g` flip in `DC-2`, `s1=0 g` in `DC-3`, `27/28/29` pair + `hsd31` `48 g` body, `mode=2 msd23=24/hsd25,29=25`, `hsf=66`, `mode=3 c1_recomp 550*7`, `B=30 LSB-only=31`, `c14p_z=1 dyn=60`, `pdyn +20/win`, hoisted `abort_w15` `<=9,163,585` nodes `+1/out`); `DC-29`/`p1_win_loop_*`/`p1_outer_int64_ucmp` (+1 `out` exit)/`DC-5` (`21` literal `R41_RST8` resets, legacy `21x64` loop budget retained conservatively) close all enclosing Phase-1 loops; `DC-13/DC-14/DC-26/p1_rch_*` completely cover every `rch_iter_init`/`rch_iter_next`/caller/`4x tw`/`global` line with intentional conservative overcharges (`sp` write-enable billed on both pop and push; `c_w12`/`c_c1` `select[32]` and `c_c2_global` `select[64]` billed on every iter plus the `global` row; `L907` standalone `bitmask32_fixed=1,255` g; `262,688` inits, `262,144` `tw` entries + `65,536` exit `ucmp64+dc` incl. `L1102`; `Table DC-13`); `DC-27` owns `phase1_run_outer` (`4,665 g/out (W[16] cube hoisted, saved 10,450 g/out)`); `DC-28` owns zero-loop zero-pointer 2-arg `r9k_recover_c_2slot`/`r9k_recover_d_2slot` via `g_rk_w[64]` + `r9k_blk64(jh, hit)` (complete 4,096 literal fixed-address reads/copies `g_c_orig[0..4095]` & `g_d_orig[0..4095]`, `0` g addressed memory per verbatim `ADDRESSED_MEMORY.md:L27` / `packet.json` `addressed_memory.alternatives` / `gate-ledger-verify-v4.md:L28-30`, contrasting with runtime-indexed `p1_ins_mem_w24_ab12` and `p2_match_core_r32_ab12`; `eq24`, `dup3`-safe `has2^1`, `64*4,959 + 1,085 = 318,461 g/scan`, `636,932 g/FP` incl. `+12 g/blk` `a0l/a1l` OR, all `130` `CALL_RET`s, and `10 g` `dc=3`, strictly `<= P2_CAP_FP_MACRO` calls/macro); `g_d_orig[bi] = lo23` and `g_d_buf[bi] = lo23` write unconditionally to deterministic compile-time Gray bijection destinations `0..4,095` (`0` g wiring); `g_c_orig[ci]` (`w=24, ab=12`), `g_c_sorted[ci]` (`w=25, ab=12`), and `g_c_a0_hi9[ci]` (`w=9, ab=12`) are billed in Phase-1; `target_compressions` (`N_41=70,987`) exclusively owns `sha256_compress41`.

#### Exact Per-Line Operator Audit: `p1_w9w8w7_int32_*` & `Table DC-15` (`proof.md:L1292-L1335`)
Counts every runtime 32-bit `+/-` (even `0u - DW16_CONST`), bitwise op (`S0/S1/s0 = 2`, `ch32 = 3` [bracketed `ch32 = 4` worst-case], `maj32 = 4`, `&& = 1`), equality, unsigned compare, conditional branch (`dc = 3`), and conditional register update (`select[32] = 96`, conservatively charged even for resets to `0`). `c2_global` setup (`L1292-L1298`, `<= 2^49`) is folded into `W9`'s first iteration (`<= 2^49 * 2^32`), and `W9 + W8 + W7 <= 2^49 * (1 + 64 + 4,096) * 2^32 = 2^49 * 4,161 * 2^32`; uniform ceilings dominate **every** loop tier with zero slack arguments.

| Sub-Block / C Line (`proof.md`) | Statement / Role | `add32` | `bit32` | `eq32` | `ucmp32` | `dc` / `sel32` (g) |
|---|---|---:|---:|---:|---:|---:|
| `L1292-L1293` (setup) | `t1_8 = A9 - t2_8; t1_8p = A9p - t2_8p` | `2` | `0` | `0` | `0` | `0` |
| `L1294` (setup) | `dC8_b = (t1_8p - S1(e8p)) - (t1_8 - S1(e8))` | `3` | `4` | `0` | `0` | `0` |
| `L1295-L1296` (setup) | `t1_7 = a8 - t2_7; t1_7p = a8p - t2_7p` | `2` | `0` | `0` | `0` | `0` |
| `L1297` (setup) | `dC7_b = (t1_7p - S1(e7p)) - (t1_7 - S1(e7))` | `3` | `4` | `0` | `0` | `0` |
| `L1298` (setup) | `n_w9 = 0u, w9 = 0u` (folded reset) | `0` | `0` | `0` | `0` | `192` |
| **`c2_global` Setup Subtotal** | Runs `<= 2^49` (folded into `W9`) | **`10`** | **`8`** | **`0`** | **`0`** | **`192`** |
| `L1300` (`W9`) | `e6 = c9 - w9` | `1` | `0` | `0` | `0` | `0` |
| `L1301` (`W9`) | `e6p = e6 + d5` | `1` | `0` | `0` | `0` | `0` |
| `L1302` (`W9`) | `dw8 = 0x80000000u - (s0(w9+d9) - s0(w9))` | `3` | `4` | `0` | `0` | `0` |
| `L1303` (`W9`) | `dE5 = dC8_b - (ch32-ch32) - dw8` | `3` | `6 [8]` | `0` | `0` | `0` |
| `L1304-L1305` (`W9`) | `if (dE5 == 0u) n_w9++` | `1` | `0` | `1` | `0` | `3 + 96` |
| `L1306` (`W9`) | `c8 = t1_8 - S1(e8) - ch32(e8,e7,e6) - K[8]` | `3` | `5 [6]` | `0` | `0` | `96` |
| `L1307` (`W9`) | `n_w8 = 0u, w8 = 0u` | `0` | `0` | `0` | `0` | `192` |
| `L1334-L1335` (`W9`) | `w9++; while (w9 != 0u && n_w9 < 64u)` | `1` | `1` | `1` | `1` | `6` |
| **`W9 + Setup` Max Total** | Worst-case single `W9` iter | **`23`** | **`24 [27]`** | **`2`** | **`1`** | **`585`** |
| `L1309` (`W8`) | `e5 = c8 - w8` | `1` | `0` | `0` | `0` | `0` |
| `L1310` (`W8`) | `dw7 = (0u-DW16_CONST) - (s0(w8+dw8)-s0(w8))` | `4` | `4` | `0` | `0` | `0` |
| `L1311` (`W8`) | `dE4 = dC7_b - (ch32-ch32) - dw7` | `3` | `6 [8]` | `0` | `0` | `0` |
| `L1312-L1313` (`W8`) | `if (dE4 == 0u) n_w8++` | `1` | `0` | `1` | `0` | `3 + 96` |
| `L1314` (`W8`) | `c7 = t1_7 - S1(e7) - ch32(e7,e6,e5) - K[7]` | `3` | `5 [6]` | `0` | `0` | `96` |
| `L1315` (`W8`) | `tgt_dch6 = (e7p-e7) - (S1(e6p)-S1(e6))` | `3` | `4` | `0` | `0` | `96` |
| `L1316` (`W8`) | `n_w7 = 0u, w7 = 0u` | `0` | `0` | `0` | `0` | `192` |
| `L1331-L1332` (`W8`) | `w8++; while (w8 != 0u && n_w8 < 64u)` | `1` | `1` | `1` | `1` | `6` |
| **`W8` Max Total** | Worst-case single `W8` iter | **`16`** | **`20 [23]`** | **`2`** | **`1`** | **`489`** |
| `L1318` (`W7`) | `if ((s0(w7+dw7)-s0(w7)) == (0u-dw15))` | `3` | `4` | `1` | `0` | `3` |
| `L1319` (`W7`) | `e4 = c7 - w7` | `1` | `0` | `0` | `0` | `96` |
| `L1320-L1321` (`W7`) | `if ((ch32-ch32) == tgt_dch6) n_w7++` | `1` | `6 [8]` | `1` | `0` | `3 + 96` |
| `L1328-L1329` (`W7`) | `w7++; while (w7 != 0u && n_w7 < 2048u)` | `1` | `1` | `1` | `1` | `6` |
| **`W7` Max Total** | (`L1322-L1325` billed in `p1_ins_*`/`DC-16`) | **`6`** | **`11 [13]`** | **`3`** | **`1`** | **`204`** |
| **Billed Uniform Ceiling** | **`p1_w9w8w7_int32_*` & `DC-15` (all tiers)** | **`24`** | **`28`** | **`4`** | **`2`** | **`600`** |

#### Sibling Operator Audit: `rch_iter_next`, `w13/tw/w12/w11/w10` & `insert_core_r41` (`proof.md:L1112-L1290`, `L1322-L1325`)
- **Proof that `total_sols <= c_rch_nodes / 2 <= 2^31` per window:** Each `rch_iter_init` pushes `sp = 0, wb = 0`; reaching `sp = 31` the first time spends `30` ancestor iterations (`sp = 0..29`). Every distinct `sp = 31` frame yields at most `2` solutions (`wb = 0, 1`), consumes `1` push iteration from `sp = 30`, `1` iteration per returned solution, and (except possibly the final frame at cap truncation, already covered by the `30` ancestor pushes) `1` pop iteration (`wb = 2`). Hence for `K >= 1` frames yielding `s_f <= 2` solutions each, `c_rch_nodes >= 30 + sum(1 + s_f) + (K - 1) >= sum(2 * s_f) = 2 * total_sols`, so `total_sols <= 2^31` unconditionally.

| Sub-Block / C Line (`proof.md`) | Ledger Owner (Iter Bound/Win) | Max Actual (`add32/bit32/eq32/ucmp32`) | Billed Ceiling |
|---|---|---|---:|
| `rch_iter_next` (`L1112-L1155`) | `p1_rch_step_*`/`ctrl_*` (`2^32`) | `11 / 55 / 0 / 3` (`sp>=0` in `scmp32`, `c_rch` in `64b`) | `14 / 62 / - / 3` |
| `w13` entry (`L1225-L1230`) | `p1_rch_sols_*` setup (`<= 65,536`) | `14 / 30 / 0 / 0` (sum w/ `tw`+post-cap: `2,234,624` add, `3,549,312` bit) | `<= 6,567,200` / `<= 10,507,520` |
| `tw` loop body (`L1232-L1238`) | `p1_rch_sols_*` setup (`<= 262,144`) | `5 / 6 / 0 / 1` (`tw<4u` in `393,216` ucmp) | `262,688 * (25 / 40)` |
| `w12` pre-cap (`L1241-L1252`) | `p1_rch_sols_*` (`<= 2^31`) | `20 / 22 / 3 / 1` | `24 / 40 / 4 / 2` |
| `w12` post-cap (`L1253-L1260`) | `p1_rch_sols_*` setup (`<= 512`) | `12 / 20 / 0 / 0` (folded into `262,688`) | included above |
| `w11` pre-cap (`L1263-L1274`) | `p1_rch_sols_*` (`<= 2^31`) | `20 / 22 / 3 / 1` | `24 / 40 / 4 / 2` |
| `w11` post-cap (`L1275-L1280`) | `p1_rch_sols_*` setup (`<= 32`) | `8 / 4 / 0 / 0` (folded into `262,688`) | included above |
| `w10` pre-cap (`L1283-L1288`) | `p1_rch_sols_*` (`<= 2^31`) | `13 / 14 / 2 / 0` | `24 / 40 / 4 / 2` |
| `insert_core_r41` + `L1322-L1325` | `p1_ins_alu_*`/`guard_ucmp`/`DC-16` (`<= 4,096`) | `15 / 29 / 0 / 6` (incl. `3x ||` & `L1325`; `DC-16` guard/mux `216 g`) | `16 / 32 / - / 6` (`3,971 g`) |

- **Source:** `r41_4br_sf_r9k_v20_adv_w16cube.c` (`165,427` B, `2,640` lines, SHA-256 `8f3d0ec677f01ba6e2503f1de52b5c4eb4648628f3d5a037843bedca586ed6c7`; adds uniform `phase0_build_w16_cube_64()`, `R41_W16_CUBE_64[64]` in `.bss` (+256 B), `phase1_hoist_w16_ctx()`, and `phase1_run_outer_from_w16()` over `R9k_v19`). Verified on OrbStack `gcc:13` (`-Wall -Wextra -Werror -Wshadow`, `nm -u = independent_uniform_random256` only): `-Os` `text=265,695, data=0, bss=545,920, dec=811,615, sum_frames=27,680` (`PEAK_RAM≈840,319 B`); `-O2` `text=315,922, data=0, bss=545,920, dec=861,842, sum_frames=26,192` (`PEAK_RAM≈889,058 B`).
```c
/* r41_4br_sf_r9k_v12_m4096.c -- Freestanding C99 SHA-256 r=41 Ordinary Collision
 * R9k_v16 (literal-unrolled reset/hoist/pad/store_be32, macro-break cfp cap, P2_MAC_LO=793632000000, inline R41_RING4096_ROT1 DC-5, 2-arg g_rk_w[64] r9k_blk64 DC-28, exact DC-20/21 ctrl, H7 cond. E_col, DC-9 +42): Clean-room.
 *   - Sign-flipped Route B s=26 + 4x-d11 TW0..TW3 (64/64/96/96)
 *   - M6 (0x09fe0000) + M2 (0xf9fe0000) 8-twin B=0..15 shared, B=16 pair-shared fork
 *   - Straight-line SSA s12_pre_b15/s12_car_p1 (0-wb, zero write-back):
 *       * R41_RING4096_ROT1 inline tick (period 4,096 exact, unconditional unrolled 1-bit rot, zero ptr/call; conditional 32-/64-bit hi write-back billed as select[32]/select[64]; LFSR-7 fallback)
 *       * 19 split w15 buckets (B=0 un-ticked 1/outer exact) + pdyn + s1p (pc0/pc1 dropped by 1-to-1 bijection)
 *       * Pair-Diff b14_chk + lazy s=1 out[1]/recompute gated by s1p counter
 *       * sub3_noch14 (y0 5g, y1 5g, gen 8g; be11<=2 closed) + add4_opt (7g) + ceq16_opt (16g)
 *       * nca8/nca8p & nce12/nce12p disjoint-XOR; B=31 dead-carry strip; single B=16 hoisted abort_w15
 *       * D1 abort_f13 (drop c_f13_lo7==c_eq14); D2 abort_w15 in outer; D3 fixed g_rnd[0..5]
 *       * D4 ch14_7/ch14p_7; D5 f13_8cos_prefix_dag_opt (988 g/leaf); D6 f13_pre u16 lo11 w/ g1
 *       * Outer K+RW prefold, add32_const, shared S0(a16/al15/ar15), 7b KA6_K7/OUT_K7
 *       * rch scalar 32-slot shift-register stack s0..s31 (720 live bits, zero ab=5 RAM)
 *   - W7=2048 (H5_RES=0.876, Wave-27b 262k W7 + 65k W9/W8; Wave-27c CC20_655k primary + 786k SM64 = 1,441,792 cores, Q4K+2d=2^-123.86801)
 *   - M=4096 (ab=12), B=4096 (bl=512, q=8, t=3, batch_idx<2^20), k_store=23, kc_sort=16, kc_mrg=17 (MSB invalid), d=8, bi=0, ci=0
 *   - KEY23 Batcher(4096,4096): 138,495x137g sort + 4,096x143g st0 + 40,962x148g mrg (CAS_MSB 6g, -32 KiB RAM)
 *   - 64-wide zero-ptr zero-loop 2-arg literal-index recovery scan (r9k_blk64(jh,hit)+g_rk_w[64], orig[0..4095], eq24+dup3-safe, tie_p <= 2.38e-7, 4,959 g/64-blk, 636,932 g/FP)
 *   - Unrolled ROM-free s0_inv, Gray-code q basis (zero data-dependent ROM reads: SHA256_K[r]/b0[r] use loop constant r;
 *     zero data-dependent shift amounts: all shift amounts are compile-time bounded,
 *     W in {7,11,18,20,32}, tz in {0,1,2,7,21,25}, B token-pasted; f13_delta_W/bool_addW/bool_subW/bool_add32_const enumerated by call site)
 * Concept credit only (zero code copied): 540ea7e0 (fixed_rotate=0 1-hot ring, 1-to-1 counter drop,
 *   redundant guard drop +1 overshoot, f13_pre u16); 4a6d7337 (scalar shift-register rch stack).
 * Basis: freestanding C99, external symbol independent_uniform_random256 only.
 */
#include <stdint.h>

extern void independent_uniform_random256(uint32_t out[8]);

#ifndef R9H_USE_LFSR7
#define R9H_USE_LFSR7 0
#endif

/* ===================== Parameters & Window Bounds ======================== */
#define R41_M_MAX               4096u
#define R41_N_DRAWS             4096u
#define R41_MRG_SIZE            8192u
#define R41_K_BITS              23u
#define R41_K_MASK              ((1u << R41_K_BITS) - 1u)
#define R41_KEY23_SENT_MRG      0x01fffffeu /* is_invalid=1, k23=0x7fffff, is_draw=0 (strictly > all valid) */
#define R41_KEY23_SENT_ORIG     0x00800000u /* bit 23=is_invalid (distinguishable from valid 0..0x7fffff by eq24) */
#define R41_ADJ_D_EVEN          9u
#define R41_ADJ_D_ODD           8u
#define K40_PLUS_IV0            0x0cc9cf08u

/* Window / Attack Loop Bounds (synced with gate-ledger.json) */
#ifndef R41_P1_G_WIN_HI
#define R41_P1_G_WIN_HI         (1ULL << 38u)
#endif
#ifndef R41_P1_G_WIN_LO
#define R41_P1_G_WIN_LO         59666192074ULL
#endif
#define R41_P1_WIN_OUTERS       (1ULL << 35u)
#ifndef R41_P2_G_MAC_HI
#define R41_P2_G_MAC_HI         (1ULL << 40u)
#endif
#ifndef R41_P2_G_MAC_LO
#define R41_P2_G_MAC_LO         793632000000ULL
#endif

/* Program-enforced Phase-1 caps (per 2^35-outer window; ring4096 period = 4,096 = 2^12, HI step = 2^23) */
#if R9H_USE_LFSR7
#define R9H_TICK_STRIDE         (127ULL * 64ULL)
#else
#define R9H_TICK_STRIDE         4096ULL
#endif
#define R9H_HI_CAP(units)       (((uint64_t)(units) * R41_P1_WIN_OUTERS) / R9H_TICK_STRIDE)

#define P1_CAP_W15_LP0F_HI      R9H_HI_CAP(156u)   /* B=5,7,8,9,11,15 (mean ~152) */
#define P1_CAP_W15_LP0DZ_HI     R9H_HI_CAP(23u)    /* B=1,2,3,6 c14p_z=1 (1M mean 22.01, +4.48%) */
#define P1_CAP_W15_LP0D_HI      R9H_HI_CAP(181u)   /* B=10,12,13,16 (1M mean 176.12, +2.77%) */
#define P1_CAP_W15_LS0F_HI      R9H_HI_CAP(148u)   /* B=4,14 */
#define P1_CAP_W15_LP1F_HI      R9H_HI_CAP(132u)   /* B=18 M6+M2 */
#define P1_CAP_W15_LP1D_HI      R9H_HI_CAP(66u)    /* B=20 M6+M2 */
#define P1_CAP_W15_LS1F_HI      R9H_HI_CAP(132u)   /* B=19 M6+M2 */
#define P1_CAP_W15_LS1D_HI      R9H_HI_CAP(132u)   /* B=17 M6+M2 (const b15=1, dw15b=1) */
#define P1_CAP_W15_MPF_HI       R9H_HI_CAP(132u)   /* B=22 M6+M2 */
#define P1_CAP_W15_MPD_HI       R9H_HI_CAP(66u)    /* B=24 M6+M2 */
#define P1_CAP_W15_MSD21_HI     R9H_HI_CAP(132u)   /* B=21 M6+M2 (mode=3, var dw14b) */
#define P1_CAP_W15_MSD23_HI     R9H_HI_CAP(132u)   /* B=23 M6+M2 (mode=2, const dw14b=1) */
#define P1_CAP_W15_HPF_HI       R9H_HI_CAP(17u)    /* B=30 M6+M2 (LSB-only carries) */
#define P1_CAP_W15_HSF_HI       R9H_HI_CAP(66u)    /* B=26 M6+M2 (mode=0, var dw14b) */
#define P1_CAP_W15_HSD25_HI     R9H_HI_CAP(132u)   /* B=25 M6+M2 (mode=2, b15=0 const) */
#define P1_CAP_W15_HSD27_HI     R9H_HI_CAP(34u)    /* B=27 M6+M2 (mode=3, b15=1 const) */
#define P1_CAP_W15_HSD28_HI     R9H_HI_CAP(34u)    /* B=28 M6+M2 (mode=3, var b15) */
#define P1_CAP_W15_HSD29_HI     R9H_HI_CAP(34u)    /* B=29 M6+M2 (mode=2, var b15) */
#define P1_CAP_W15_HSD31_HI     R9H_HI_CAP(17u)    /* B=31 M6+M2 ok-only (1M mean 16.08, +5.70%) */
#define P1_CAP_PASS_DYN_HI      R9H_HI_CAP(650u)   /* B14_MODE in {2,3} passes M6+M2 (1M mean 631.69, +2.90%) */
#define P1_CAP_S1_PASS_HI       R9H_HI_CAP(470u)   /* surviving s=1 pair slots (1M mean 457.71, +2.69%) */
/* R9j caps pinned from 1,000,000-outer R9j census (all >= +2.5% and > 1,580 sd_win headroom). */
#define P1_BDET_EQ14            65536u
#define P1_CAP_EQ14             292057776128ULL    /* 8.5 * 2^35 M6+M2 eq14/win */
#define P1_CAP_F13_MID18        18210661335ULL     /* 0.530 * 2^35 lo7-pass cosets (D6 lo11 entry) */
#define P1_CAP_F13_LO11_PASS    2276332667ULL      /* 0.06625 * 2^35 lo11-pass cosets (32b mid18 entry) */
#define P1_CAP_F13_HI32         171798691ULL       /* 0.005 * 2^35 mid18-pass w13 cands */
#define P1_CAP_W13              65536u
#define P1_CAP_W12              512u
#define P1_CAP_C1               32u
#define P1_CAP_C2_GLOBAL        (1ULL << 49u)
#define P1_CAP_RCH_NODES_WIN    (1ULL << 32u)
#define P1_CAP_W9_SOLS          64u
#define P1_CAP_W8_SOLS          64u
#define P1_CAP_W7_SOLS          2048u
#define P1_CAP_INS_ATTEMPTS     4096u

/* Program-enforced Phase-2 caps (per 4096-draw batch / 2^32-draw macro) */
#define P2_CAP_FP_MACRO         2204867u           /* 2,097,152 + 2-way dup E=2,099,200, Var=3.160e6 (pure Cantelli 2.829e-4) */
#define P2_CAP_MATCH_MACRO      7011u              /* M=4096: mean 4096, Cantelli 4.82e-4 */
#define P2_CAP_F5_MACRO         16u                /* exact F5 cap/macro */

/* Differential & Outer Family Constants (Sign-Flipped Route B s=26) */
#define DW17_CONST              0x80000000u
#define DW16_CONST              0xeeffe000u
#define DW15_M6                 0x09fe0000u
#define DW15_M2                 0xf9fe0000u
#define DW15_M2_XOR_MASK        0xf0000000u
#define DW14_B0                 0x7eabbe80u
#define DW13_CONST              0x20c810a2u
#define DW12_REF                0xffdfd000u
#define DW12_TWIN_E05           0xffe05000u
#define DW12_TWIN_E03           0xffe03000u
#define DW12_TWIN_DFB           0xffdfb000u
#define DW11_TW0                0x0c03b9a8u
#define DW11_XOR_B0             0x00007000u
#define DW11_XOR_B1             0xe00000c0u
#define F13_G1                  0x00000080u
#define F13_G2                  0x00440000u

/* b7 148-bit outer family + prefolded K[16,17] + RW constants */
#define B7_RCA                  0x0b4d133cu
#define B7_RCE                  0x8aa5001au
#define B7_RW17                 0x9f925b84u
#define B7_RW16                 0xfd0c39adu
#define B7_A18_CONST            (B7_RCA + B7_RW17)
#define B7_E18_CONST            (B7_RCE + B7_RW17)
#define B7_K17_W17              (0xefbe4786u + B7_RW17)
#define B7_K17_W17P             (0xefbe4786u + (B7_RW17 ^ DW17_CONST))
#define B7_K16_W16              (0xe49b69c1u + B7_RW16)
#define B7_K16_W16P             (0xe49b69c1u + (B7_RW16 + DW16_CONST))
#define B7_CXA                  0xa2140240u
#define B7_MA19                 0x22140240u
#define B7_A1_19                0x02000040u
#define B7_A2_19                0x20140200u
#define B7_ME20                 0x00082200u
#define B7_E1_20                0x00000200u
#define B7_E2_20                0x00082000u
#define B7_ME19                 0x20040200u
#define B7_DE18                 0x7ffffe00u
#define B7_C0M                  0x58a91495u
#define B7_C0V                  0x50081084u
#define B7_C2M                  0x50a11494u
#define B7_C2V                  0x40001084u
#define B7_C4V                  0x40000200u

/* v10_b0 t=3 (w15[31:29]) compile-time masks (OV1=0, OV0=0x20000000, lo_t1=lo_a17=4) */
#define M3_QHI                  0xe0000000u
#define M3_S1M                  0x039c0070u
#define M3_S0M                  0x38070380u
#define M3_OV0                  0x20000000u
#define M3_W17                  0x00387c00u
#define M3_W19                  0x3b800e00u
#define M3_W21                  0x07cefff3u
#define M3_W23                  0xfe0e5000u
#define M3_S1W24                0x77001c00u
#define M3_S0W15                0x1dc03800u
#define M3_W24                  (M3_W17 << 1u)

static const uint32_t SHA256_IV[8] = {
    0x6a09e667u, 0xbb67ae85u, 0x3c6ef372u, 0xa54ff53au,
    0x510e527fu, 0x9b05688cu, 0x1f83d9abu, 0x5be0cd19u
};
static const uint32_t SHA256_K[41] = {
    0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u,
    0x3956c25bu, 0x59f111f1u, 0x923f82a4u, 0xab1c5ed5u,
    0xd807aa98u, 0x12835b01u, 0x243185beu, 0x550c7dc3u,
    0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u,
    0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu,
    0x2de92c6fu, 0x4a7484aau, 0x5cb0a9dcu, 0x76f988dau,
    0x983e5152u, 0xa831c66du, 0xb00327c8u, 0xbf597fc7u,
    0xc6e00bf3u, 0xd5a79147u, 0x06ca6351u, 0x14292967u,
    0x27b70a85u, 0x2e1b2138u, 0x4d2c6dfcu, 0x53380d13u,
    0x650a7354u, 0x766a0abbu, 0x81c2c92eu, 0x92722c85u,
    0xa2bfe8a1u
};

/* ===================== Static RAM (ab=12 core bank, zero Bloom/HT) ======= */
static uint16_t g_c_a0_hi9[R41_M_MAX];  /* (a0 - K40_PLUS_IV0) >> 23 (ab=12, w=9) */
static uint32_t g_c_a0[R41_M_MAX];
static uint32_t g_c_a1[R41_M_MAX];
static uint32_t g_c_br[R41_M_MAX];
static uint32_t g_c_dw11[R41_M_MAX];
static uint32_t g_c_dw12[R41_M_MAX];
static uint32_t g_c_s7_a7[R41_M_MAX], g_c_s7_a6[R41_M_MAX], g_c_s7_a5[R41_M_MAX], g_c_s7_a4[R41_M_MAX];
static uint32_t g_c_s7_e7[R41_M_MAX], g_c_s7_e6[R41_M_MAX], g_c_s7_e5[R41_M_MAX], g_c_s7_e4[R41_M_MAX];
static uint32_t g_c_w7[R41_M_MAX], g_c_w8[R41_M_MAX], g_c_w9[R41_M_MAX], g_c_w10[R41_M_MAX];
static uint32_t g_c_w11[R41_M_MAX], g_c_w12[R41_M_MAX], g_c_w13[R41_M_MAX], g_c_w14[R41_M_MAX], g_c_w15[R41_M_MAX];
static uint32_t g_c_dw7[R41_M_MAX], g_c_dw8[R41_M_MAX], g_c_dw9[R41_M_MAX], g_c_dw10[R41_M_MAX];
/* 26 * 4096 * 4 + 4096 * 2 = 434,176 B (g_c_br bit 2 = is_m2) */

static uint32_t g_c_orig[R41_M_MAX];     /* 16,384 B: bit23=is_invalid, [22:0]=k23 (24 live bits; SENT_ORIG if empty) */
static uint32_t g_c_sorted[R41_M_MAX];   /* 16,384 B: (is_invalid<<24) | (k23<<1) | 0 (25 live bits) */
static uint32_t g_d_orig[R41_N_DRAWS];   /* 16,384 B: k23 only (unconditional loop dest bi=0..4095) */
static uint32_t g_d_buf[R41_N_DRAWS];    /* 16,384 B: k23 only (23 live bits) */
static uint32_t g_mrg_buf[R41_MRG_SIZE]; /* 32,768 B: (is_invalid<<24) | (k23<<1) | is_draw (25 live bits) */

static uint32_t g_ncores;
static uint32_t g_p1_ins_attempts;
static uint32_t g_rnd[8];
static uint32_t g_b0_w[16];
static uint32_t g_m1_w[16], g_m1p_w[16];
static uint32_t g_cv1[8], g_cv2[8], g_dig0[8], g_dig1[8];
static uint32_t g_pad_w[16];
uint8_t g_r41_out_m0[128];
uint8_t g_r41_out_m1[128];

/* Packed 39-bit scalar shift-reg rch stack: sp in 0..31 (zero ab=5 RAM, 720 live bits exact).
 * Layout: bits[31:0]=w, [33:32]=nwb(0..2), [34]=bw_c, [35]=cy_e, [36]=bw_ka, [38:37]=c_eq+2(0..3). */
typedef struct {
    uint32_t E, Ep, F, Fp, C, dE, M, Mp, N, Np, K_a, has_maj, tgt;
    int32_t  sp;
    /* Scalar 32-slot shift-register stack (s0=top, zero addressed RAM).
     * Exact live bits: s_k holds w[0..30-k] (31-k bits) + state[32..38] (7 bits); total = 720 bits. */
    uint64_t s0, s1, s2, s3, s4, s5, s6, s7;
    uint64_t s8, s9, s10, s11, s12, s13, s14, s15;
    uint64_t s16, s17, s18, s19, s20, s21, s22, s23;
    uint64_t s24, s25, s26, s27, s28, s29, s30, s31;
} rch_iter_t;

static rch_iter_t g_rch12, g_rch11, g_rch10;

/* Unconditional 4,096-bit 1-hot ring (period 4,096 exact, zero conditional writeback on ring) or LFSR-7 fallback.
 * 20 buckets use uint32_t hi (max 470*2^23 = 3.94e9 < 2^32); pdyn uses uint64_t hi (650*2^23 = 5.45e9 > 2^32). */
typedef struct {
#if R9H_USE_LFSR7
    uint32_t hi, lfsr, mid6;
#else
    uint64_t r[64];
    uint32_t hi;
#endif
} r41_tick32_t;
typedef struct {
#if R9H_USE_LFSR7
    uint64_t hi;
    uint32_t lfsr, mid6;
#else
    uint64_t r[64];
    uint64_t hi;
#endif
} r41_tick64_t;

typedef struct {
    uint32_t C15, C15p, T1_11, T1_11p, C14, C14p, K10, K10p;
    uint32_t DCONST0, DCONST1, DCONST2, DCONST3;
    uint32_t E14, E14p, E13, E13p, A12, A12p, A11, A11p, A10, A10p, A9, A9p;
    uint32_t T1_13, T1_13p, T1_12, T1_12p, C13_base, C13p_base;
    uint32_t CH14_0, CH14p_0, NE14, NE14p, NE13, NE13p;
    uint32_t MJ10_0, MJ10_X, MJ10p_0, MJ10p_X;
    uint32_t P14_0, P14p_0, KM10_0, KM10p_0, NE13_DA9_XOR;
    uint32_t DA7, DA7P, DCH13, DCH13p, DPAR0_FLIP;
    uint32_t KA6_K7, KA6p_K7, OUT_K7;
    /* 19 split w15 (B=0 un-ticked exact 1/outer) + 1 pdyn + 1 s1p ring4096 counters (10,752 B rings) */
    r41_tick32_t t_lp0f, t_lp0dz, t_lp0d, t_ls0f, t_lp1f, t_lp1d, t_ls1f, t_ls1d;
    r41_tick32_t t_mpf, t_mpd, t_msd21, t_msd23, t_hpf, t_hsf;
    r41_tick32_t t_hsd25, t_hsd27, t_hsd28, t_hsd29, t_hsd31;
    r41_tick64_t t_pdyn;
    r41_tick32_t t_s1p;
    uint32_t abort_w15, abort_f13;
    uint32_t u_eq14;
    uint64_t c_eq14, c_f13_mid18, c_f13_lo11_pass, c_f13_hi32, c_c2_global, c_rch_nodes;
    uint32_t c_w13, c_w12, c_c1;
} p1_ctx_t;

static p1_ctx_t g_p1;

typedef struct {
    uint32_t w17, w19, w21, w23, w25;
    uint32_t s1w24, s1w25, s1w27;
    uint32_t s0w15, s0w17, s0w19, s0w21, s0w23, s0w24, s0w25;
} lin15_t;

typedef struct {
    uint32_t a15, b15, c15, e15, f15, g15;
    uint32_t a16_b0, e16_b0, c26, c28, c29;
    uint32_t c_r16, c_r17, c_r18, ef15_x, ab15_x;
    lin15_t  lin_batch;
} v10_bh_t;

typedef struct {
    uint32_t w15_0, a16_0, e16_0, xab16_lo, xef16_lo;
    uint32_t s1_lo, s0_lo, e17_base, a17_base, e17_q0, a17_q0;
    uint32_t c_r17_h, c_r18_h, c_r19_h, c_r22_h, c26_h, c28_h, c29_h, c30_h, c31_h;
    lin15_t lin0;
} v10_sh_t;

/* ===================== Branchless Word & Boolean Helpers ================= */
/* Precondition: 1 <= n <= 31 (all 10 call sites pass literals 2,6,7,11,13,17,18,19,22,25). */
static inline uint32_t rotr(uint32_t x, uint32_t n) { return (x >> n) | (x << (32u - n)); }
#if !R9H_USE_LFSR7
/* Inline macro for unconditional 1-bit right rotation of a 4,096-bit 1-hot ring across literal indices 63..0
 * (0 loops, 0 variable indices, 0 pointer args, 0 function calls, 0 conditional ring writeback;
 * sets WRAP=1 iff bit wraps to (R)[0]&1 after rotation on tick 4,096). */
#define R41_RING4096_ROT1(R, WRAP) do { \
    uint64_t _rp = (R)[0] & 1ULL, _rn; \
    _rn = (R)[63] & 1ULL; (R)[63] = ((R)[63] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[62] & 1ULL; (R)[62] = ((R)[62] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[61] & 1ULL; (R)[61] = ((R)[61] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[60] & 1ULL; (R)[60] = ((R)[60] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[59] & 1ULL; (R)[59] = ((R)[59] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[58] & 1ULL; (R)[58] = ((R)[58] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[57] & 1ULL; (R)[57] = ((R)[57] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[56] & 1ULL; (R)[56] = ((R)[56] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[55] & 1ULL; (R)[55] = ((R)[55] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[54] & 1ULL; (R)[54] = ((R)[54] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[53] & 1ULL; (R)[53] = ((R)[53] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[52] & 1ULL; (R)[52] = ((R)[52] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[51] & 1ULL; (R)[51] = ((R)[51] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[50] & 1ULL; (R)[50] = ((R)[50] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[49] & 1ULL; (R)[49] = ((R)[49] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[48] & 1ULL; (R)[48] = ((R)[48] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[47] & 1ULL; (R)[47] = ((R)[47] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[46] & 1ULL; (R)[46] = ((R)[46] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[45] & 1ULL; (R)[45] = ((R)[45] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[44] & 1ULL; (R)[44] = ((R)[44] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[43] & 1ULL; (R)[43] = ((R)[43] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[42] & 1ULL; (R)[42] = ((R)[42] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[41] & 1ULL; (R)[41] = ((R)[41] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[40] & 1ULL; (R)[40] = ((R)[40] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[39] & 1ULL; (R)[39] = ((R)[39] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[38] & 1ULL; (R)[38] = ((R)[38] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[37] & 1ULL; (R)[37] = ((R)[37] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[36] & 1ULL; (R)[36] = ((R)[36] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[35] & 1ULL; (R)[35] = ((R)[35] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[34] & 1ULL; (R)[34] = ((R)[34] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[33] & 1ULL; (R)[33] = ((R)[33] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[32] & 1ULL; (R)[32] = ((R)[32] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[31] & 1ULL; (R)[31] = ((R)[31] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[30] & 1ULL; (R)[30] = ((R)[30] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[29] & 1ULL; (R)[29] = ((R)[29] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[28] & 1ULL; (R)[28] = ((R)[28] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[27] & 1ULL; (R)[27] = ((R)[27] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[26] & 1ULL; (R)[26] = ((R)[26] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[25] & 1ULL; (R)[25] = ((R)[25] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[24] & 1ULL; (R)[24] = ((R)[24] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[23] & 1ULL; (R)[23] = ((R)[23] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[22] & 1ULL; (R)[22] = ((R)[22] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[21] & 1ULL; (R)[21] = ((R)[21] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[20] & 1ULL; (R)[20] = ((R)[20] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[19] & 1ULL; (R)[19] = ((R)[19] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[18] & 1ULL; (R)[18] = ((R)[18] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[17] & 1ULL; (R)[17] = ((R)[17] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[16] & 1ULL; (R)[16] = ((R)[16] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[15] & 1ULL; (R)[15] = ((R)[15] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[14] & 1ULL; (R)[14] = ((R)[14] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[13] & 1ULL; (R)[13] = ((R)[13] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[12] & 1ULL; (R)[12] = ((R)[12] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[11] & 1ULL; (R)[11] = ((R)[11] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[10] & 1ULL; (R)[10] = ((R)[10] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[9] & 1ULL; (R)[9] = ((R)[9] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[8] & 1ULL; (R)[8] = ((R)[8] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[7] & 1ULL; (R)[7] = ((R)[7] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[6] & 1ULL; (R)[6] = ((R)[6] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[5] & 1ULL; (R)[5] = ((R)[5] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[4] & 1ULL; (R)[4] = ((R)[4] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[3] & 1ULL; (R)[3] = ((R)[3] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[2] & 1ULL; (R)[2] = ((R)[2] >> 1u) | (_rp << 63u); _rp = _rn; \
    _rn = (R)[1] & 1ULL; (R)[1] = ((R)[1] >> 1u) | (_rp << 63u); _rp = _rn; \
    (R)[0] = ((R)[0] >> 1u) | (_rp << 63u); \
    (WRAP) = (uint32_t)((R)[0] & 1ULL); \
} while (0)
#endif
static inline uint32_t S0(uint32_t x) { return rotr(x, 2u) ^ rotr(x, 13u) ^ rotr(x, 22u); }
static inline uint32_t S1(uint32_t x) { return rotr(x, 6u) ^ rotr(x, 11u) ^ rotr(x, 25u); }
static inline uint32_t s0(uint32_t x) { return rotr(x, 7u) ^ rotr(x, 18u) ^ (x >> 3u); }
static inline uint32_t s1(uint32_t x) { return rotr(x, 17u) ^ rotr(x, 19u) ^ (x >> 10u); }
static inline uint32_t ch32(uint32_t e, uint32_t f, uint32_t g) { return g ^ (e & (f ^ g)); }
static inline uint32_t maj32(uint32_t a, uint32_t b, uint32_t c) { return b ^ ((a ^ b) & (c ^ b)); }
static inline uint32_t bool_mux1(uint32_t s, uint32_t a, uint32_t b) { return a ^ (s & (a ^ b)); }

/* Precondition: b <= 31 (mask wraps silently for b >= 32; all call sites pass bit indices < 32). */
static inline uint32_t bitmask32_fixed(uint32_t b) {
    uint32_t x = 1u;
    x ^= (0u - (b & 1u)) & (x ^ (x << 1u));
    x ^= (0u - ((b >> 1u) & 1u)) & (x ^ (x << 2u));
    x ^= (0u - ((b >> 2u) & 1u)) & (x ^ (x << 4u));
    x ^= (0u - ((b >> 3u) & 1u)) & (x ^ (x << 8u));
    x ^= (0u - ((b >> 4u) & 1u)) & (x ^ (x << 16u));
    return x;
}

static inline uint32_t bool_get_bit32(uint32_t x, uint32_t b) {
    uint32_t m = bitmask32_fixed(b);
    return ((x & m) != 0u) ? 1u : 0u;
}

static inline uint32_t bool_add32_const(uint32_t x, uint32_t k, uint32_t tz) {
    uint32_t lo = x & ((1u << tz) - 1u);
    uint32_t out = lo | ((((x >> tz) & 1u) ^ 1u) << tz);
    uint32_t c = (x >> tz) & 1u;
    for (uint32_t i = tz + 1u; i < 31u; i++) {
        uint32_t xi = (x >> i) & 1u;
        uint32_t ki = (k >> i) & 1u;
        out |= (xi ^ ki ^ c) << i;
        c = ki ? (xi | c) : (xi & c);
    }
    if (tz < 31u) {
        out |= (((x >> 31u) ^ (k >> 31u) ^ c) & 1u) << 31u;
    }
    return out;
}

static inline uint32_t bool_addW(uint32_t x, uint32_t y, uint32_t W) {
    uint32_t s = 0u, c = 0u;
    for (uint32_t i = 0u; i < W; i++) {
        uint32_t xi = (x >> i) & 1u, yi = (y >> i) & 1u;
        s |= (xi ^ yi ^ c) << i;
        c = (xi & yi) | ((xi ^ yi) & c);
    }
    return s;
}

static inline uint32_t bool_subW(uint32_t x, uint32_t y, uint32_t W) {
    uint32_t mask = (W == 32u) ? ~0u : ((1u << W) - 1u);
    uint32_t ny = (~y) & mask, s = 0u, c = 1u;
    for (uint32_t i = 0u; i < W; i++) {
        uint32_t xi = (x >> i) & 1u, yi = (ny >> i) & 1u;
        s |= (xi ^ yi ^ c) << i;
        c = (xi & yi) | ((xi ^ yi) & c);
    }
    return s;
}

/* Unconditional ring4096 tick (exact period 4,096; LFSR-7 x^7+x^6+1 period 127*64 fallback). */
#if !R9H_USE_LFSR7
#define R41_RST8(O) r[(O)+0u]=0ULL;r[(O)+1u]=0ULL;r[(O)+2u]=0ULL;r[(O)+3u]=0ULL;r[(O)+4u]=0ULL;r[(O)+5u]=0ULL;r[(O)+6u]=0ULL;r[(O)+7u]=0ULL;
static void r41_ring4096_reset(uint64_t r[64]) {
    R41_RST8(0u) R41_RST8(8u) R41_RST8(16u) R41_RST8(24u) R41_RST8(32u) R41_RST8(40u) R41_RST8(48u) R41_RST8(56u)
    r[0u] = 1ULL;
}
#undef R41_RST8
#endif
static inline void r41_tick_reset(r41_tick32_t *t) {
#if R9H_USE_LFSR7
    t->hi = 0u; t->lfsr = 1u; t->mid6 = 0u;
#else
    r41_ring4096_reset(t->r); t->hi = 0u;
#endif
}
static inline void r41_tick64_reset(r41_tick64_t *t) {
#if R9H_USE_LFSR7
    t->hi = 0ULL; t->lfsr = 1u; t->mid6 = 0u;
#else
    r41_ring4096_reset(t->r); t->hi = 0ULL;
#endif
}
#if R9H_USE_LFSR7
static inline void r41_tick_step(r41_tick32_t *t, uint32_t cap_hi) {
    uint32_t s = t->lfsr;
    uint32_t fb = ((s >> 6u) ^ (s >> 5u)) & 1u;
    s = ((s << 1u) | fb) & 0x7fu;
    t->lfsr = s;
    if (s == 1u) {
        uint32_t m = (t->mid6 + 1u) & 63u;
        t->mid6 = m;
        if (m == 0u) {
            t->hi++;
            if (t->hi >= cap_hi) { g_p1.abort_w15 = 1u; }
        }
    }
}
static inline void r41_tick64_step(r41_tick64_t *t, uint64_t cap_hi) {
    uint32_t s = t->lfsr;
    uint32_t fb = ((s >> 6u) ^ (s >> 5u)) & 1u;
    s = ((s << 1u) | fb) & 0x7fu;
    t->lfsr = s;
    if (s == 1u) {
        uint32_t m = (t->mid6 + 1u) & 63u;
        t->mid6 = m;
        if (m == 0u) {
            t->hi++;
            if (t->hi >= cap_hi) { g_p1.abort_w15 = 1u; }
        }
    }
}
#endif

#if R9H_USE_LFSR7
#define DEF_P1_TICK(NAME, FLD, CAP) static inline void p1_tick_##NAME(void) { r41_tick_step(&g_p1.FLD, (uint32_t)(CAP)); }
#define R41_TICK64_PDYN(CAP) r41_tick64_step(&g_p1.t_pdyn, (uint64_t)(CAP))
#else
/* Conditional 32-/64-bit hi write-back below is billed strictly as select[32]=96 g / select[64]=192 g + 2*dc=6 g. */
#define DEF_P1_TICK(NAME, FLD, CAP) static inline void p1_tick_##NAME(void) { \
    uint32_t _w; R41_RING4096_ROT1(g_p1.FLD.r, _w); \
    if (_w) { g_p1.FLD.hi++; if (g_p1.FLD.hi >= (uint32_t)(CAP)) { g_p1.abort_w15 = 1u; } } \
}
#define R41_TICK64_PDYN(CAP) do { \
    uint32_t _w; R41_RING4096_ROT1(g_p1.t_pdyn.r, _w); \
    if (_w) { g_p1.t_pdyn.hi++; if (g_p1.t_pdyn.hi >= (uint64_t)(CAP)) { g_p1.abort_w15 = 1u; } } \
} while (0)
#endif
static inline void p1_tick_b0(void) { }
DEF_P1_TICK(lp0f,  t_lp0f,  P1_CAP_W15_LP0F_HI)
DEF_P1_TICK(lp0dz, t_lp0dz, P1_CAP_W15_LP0DZ_HI)
DEF_P1_TICK(lp0d,  t_lp0d,  P1_CAP_W15_LP0D_HI)
DEF_P1_TICK(ls0f,  t_ls0f,  P1_CAP_W15_LS0F_HI)
DEF_P1_TICK(lp1f,  t_lp1f,  P1_CAP_W15_LP1F_HI)
DEF_P1_TICK(lp1d,  t_lp1d,  P1_CAP_W15_LP1D_HI)
DEF_P1_TICK(ls1f,  t_ls1f,  P1_CAP_W15_LS1F_HI)
DEF_P1_TICK(ls1d,  t_ls1d,  P1_CAP_W15_LS1D_HI)
DEF_P1_TICK(mpf,   t_mpf,   P1_CAP_W15_MPF_HI)
DEF_P1_TICK(mpd,   t_mpd,   P1_CAP_W15_MPD_HI)
DEF_P1_TICK(msd21, t_msd21, P1_CAP_W15_MSD21_HI)
DEF_P1_TICK(msd23, t_msd23, P1_CAP_W15_MSD23_HI)
DEF_P1_TICK(hpf,   t_hpf,   P1_CAP_W15_HPF_HI)
DEF_P1_TICK(hsf,   t_hsf,   P1_CAP_W15_HSF_HI)
DEF_P1_TICK(hsd25, t_hsd25, P1_CAP_W15_HSD25_HI)
DEF_P1_TICK(hsd27, t_hsd27, P1_CAP_W15_HSD27_HI)
DEF_P1_TICK(hsd28, t_hsd28, P1_CAP_W15_HSD28_HI)
DEF_P1_TICK(hsd29, t_hsd29, P1_CAP_W15_HSD29_HI)
DEF_P1_TICK(hsd31, t_hsd31, P1_CAP_W15_HSD31_HI)
static inline void p1_tick_pdyn(void) { R41_TICK64_PDYN(P1_CAP_PASS_DYN_HI); }
DEF_P1_TICK(s1p,  t_s1p,  P1_CAP_S1_PASS_HI)

/* Clean-room R9h Wave-25 Kissat-optimal carry/borrow & pair helpers (exhaustive verified;
 * be11,be11p,ca7,ca7p in {0,1,2}, ceq_u in 0..5, p==c^ch, kms==k^mj, a7==e^kms^(ca&1)). */
static inline uint32_t s12_sub3_y0_opt(uint32_t c, uint32_t p, uint32_t bin) {
    uint32_t b0 = bin & 1u, b1 = (bin >> 1u) & 1u;
    uint32_t t0 = c ^ b0;
    uint32_t t1 = p & (t0 ^ 1u);
    uint32_t t2 = b1 & t1;
    uint32_t t3 = b1 ^ t1;
    uint32_t t4 = b0 ^ t3;
    return t4 | (t2 << 1u);
}
static inline uint32_t s12_sub3_y1_opt(uint32_t c, uint32_t p, uint32_t bin) {
    uint32_t b0 = bin & 1u, b1 = (bin >> 1u) & 1u;
    uint32_t t0 = c ^ b0;
    uint32_t t1 = b0 | b1;
    uint32_t t2 = p & t0;
    uint32_t t3 = b1 ^ t2;
    uint32_t t4 = t1 & t3;
    return (t3 ^ 1u) | (t4 << 1u);
}
static inline uint32_t s12_sub3_dyn_opt(uint32_t c, uint32_t p, uint32_t y, uint32_t bin) {
    uint32_t b0 = bin & 1u, b1 = (bin >> 1u) & 1u;
    uint32_t t0 = (c ^ 1u) & p;
    uint32_t t1 = (p ^ 1u) & y;
    uint32_t t2 = p ^ y;
    uint32_t t3 = t0 ^ t1;
    uint32_t t4 = b0 & (t2 ^ 1u);
    uint32_t t5 = b1 ^ t3;
    uint32_t t6 = t4 ^ t5;
    uint32_t t7 = t3 & (t6 ^ 1u);
    return t6 | (t7 << 1u);
}
static inline uint32_t s12_add4_opt(uint32_t e, uint32_t k, uint32_t kms, uint32_t ca, uint32_t a7) {
    uint32_t ca0 = ca & 1u, ca1 = (ca >> 1u) & 1u;
    uint32_t t0 = (e ^ 1u) & kms;
    uint32_t t1 = k | kms;
    uint32_t t2 = ca0 & (a7 ^ 1u);
    uint32_t t3 = t0 ^ t1;
    uint32_t t4 = ca1 ^ t2;
    uint32_t t5 = t3 & t4;
    uint32_t t6 = t3 ^ t4;
    return t6 | (t5 << 1u);
}
static inline uint32_t s12_ceq_comb_opt(uint32_t c1, uint32_t c2, uint32_t s1v,
                                        uint32_t u1, uint32_t u2) {
    uint32_t t0 = s1v ^ u1;
    uint32_t t1 = c2 ^ t0;
    uint32_t t2 = s1v & (t0 ^ 1u);
    uint32_t t3 = c1 ^ t1;
    uint32_t t4 = u2 ^ t2;
    uint32_t t5 = t0 ^ t3;
    uint32_t t6 = t1 | t5;
    uint32_t t7 = t3 ^ t6;
    uint32_t t8 = t4 ^ t7;
    uint32_t t9 = t7 & (t8 ^ 1u);
    return t3 | (t8 << 1u) | (t9 << 2u);
}
static inline uint32_t s12_ceq16_opt(uint32_t dcb, uint32_t ch, uint32_t mjp, uint32_t chp, uint32_t mj,
                                     uint32_t p1, uint32_t s1v, uint32_t p2, uint32_t u) {
    uint32_t u0 = u & 1u, u1 = (u >> 1u) & 1u, u2 = (u >> 2u) & 1u;
    uint32_t c1 = (dcb & ch) | (p1 & mjp);
    uint32_t c2 = ((chp ^ 1u) & (mj ^ 1u)) | (p2 & u0);
    return s12_ceq_comb_opt(c1, c2, s1v, u1, u2);
}
static inline void s12_c1_dyn_b14_opt(uint32_t dcb, uint32_t p1_0, uint32_t s1v_0,
                                      uint32_t ne, uint32_t mxp, uint32_t b14,
                                      uint32_t *c1_out, uint32_t *s1v_out) {
    uint32_t t0 = ne ^ mxp;
    uint32_t t1 = ne & b14;
    uint32_t t2 = b14 & t0;
    uint32_t t3 = p1_0 ^ t1;
    uint32_t t4 = s1v_0 ^ t2;
    uint32_t t5 = dcb ^ t4;
    uint32_t t6 = t3 & (t5 ^ 1u);
    *c1_out  = dcb ^ t6;
    *s1v_out = t4;
}
static inline uint32_t s12_c2_dyn_b14_opt(uint32_t chpz, uint32_t mjz,
                                          uint32_t nep, uint32_t mx,
                                          uint32_t u0, uint32_t b14) {
    uint32_t fchp = b14 & nep;
    uint32_t fmj  = b14 & mx;
    uint32_t chp  = chpz ^ fchp;
    uint32_t mj   = mjz ^ fmj;
    uint32_t nu0  = u0 ^ 1u;
    return u0 ^ ((chp ^ nu0) & (mj ^ nu0));
}

/* CSA-K: FA(h, w, K) + CPA(s, c<<1) = 63 + 149 = 212 g exact (saves -3 g for tz=0, -1 g for tz=1) */
static inline uint32_t bool_csak32(uint32_t h, uint32_t w, uint32_t kv) {
    uint32_t s = h ^ w ^ kv;
    uint32_t c = ((kv & (h | w)) | ((~kv) & (h & w))) & 0x7fffffffu;
    return s + (c << 1u);
}

/* Folded r=40 low-23-bit a0 with Wallace9 CSA tree on W=23 (764 CSA + 94 CPA = 858 g; +276 = 1,134 g/dr exact) */
static inline uint32_t bool_r40_a0_lo23_folded(uint32_t a, uint32_t b, uint32_t xbc,
                                                uint32_t e, uint32_t f, uint32_t g, uint32_t h,
                                                uint32_t w38, uint32_t w33, uint32_t s0w25, uint32_t w24) {
    uint32_t mask = R41_K_MASK;
    uint32_t x0 = s1(w38) & mask, x1 = w33 & mask, x2 = s0w25 & mask;
    uint32_t x3 = w24 & mask,     x4 = h & mask,   x5 = S1(e) & mask;
    uint32_t x6 = ch32(e, f, g) & mask, x7 = S0(a) & mask;
    uint32_t x8 = (b ^ ((a ^ b) & xbc)) & mask; /* reuses r39 xab = b^c (69 g exact!) */
    uint32_t _x, _t, s0a, c0a, s1a, c1a, s2a, c2a, s3a, c3a, s4a, c4a, s5a, c5a, s6a, c6a;
    #define W9_FA(A, B, C, S, CO) do { _x=(A)^(B); _t=(A)&(B); (S)=_x^(C); (CO)=((_t|(_x&(C)))<<1u)&mask; } while (0)
    /* Level 1 (69 FAs, 336 g): 9 -> 6 */
    W9_FA(x0, x1, x2, s0a, c0a);
    W9_FA(x3, x4, x5, s1a, c1a);
    W9_FA(x6, x7, x8, s2a, c2a);
    /* Level 2 (45 FAs, 219 g): 6 -> 4 */
    W9_FA(s0a, s1a, s2a, s3a, c3a);
    W9_FA(c0a, c1a, c2a, s4a, c4a);
    /* Level 3 (22 FAs, 107 g): 4 -> 3 */
    W9_FA(s3a, s4a, c3a, s5a, c5a);
    /* Level 4 (21 FAs, 102 g): 3 -> 2 (c6a bits 0..2 are 0) */
    W9_FA(s5a, c5a, c4a, s6a, c6a);
    #undef W9_FA
    /* Final 20-bit CPA starting at bit 3 (HA + 18*FA + XOR3 = 94 g) */
    return (s6a & 7u) | ((bool_addW(s6a >> 3u, c6a >> 3u, 20u)) << 3u);
}

/* Unrolled 41-round FIPS-180-4 SHA-256: 16 scalar shift registers (zero ab=6 RAM) */
static void sha256_compress41(const uint32_t cv_in[8], const uint32_t blk[16], uint32_t cv_out[8]) {
    uint32_t w0=blk[0],  w1=blk[1],  w2=blk[2],  w3=blk[3];
    uint32_t w4=blk[4],  w5=blk[5],  w6=blk[6],  w7=blk[7];
    uint32_t w8=blk[8],  w9=blk[9],  w10=blk[10], w11=blk[11];
    uint32_t w12=blk[12], w13=blk[13], w14=blk[14], w15=blk[15];
    uint32_t a = cv_in[0], b = cv_in[1], c = cv_in[2], d = cv_in[3];
    uint32_t e = cv_in[4], f = cv_in[5], g = cv_in[6], h = cv_in[7];
    uint32_t t1, t2, nw;
    #define R41_RND(KV, WV) do {         t1 = h + S1(e) + ch32(e, f, g) + (KV) + (WV);         t2 = S0(a) + maj32(a, b, c);         h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2;     } while (0)
    #define R41_EXP(KV) do {         nw = s1(w14) + w9 + s0(w1) + w0;         w0=w1; w1=w2; w2=w3; w3=w4; w4=w5; w5=w6; w6=w7; w7=w8;         w8=w9; w9=w10; w10=w11; w11=w12; w12=w13; w13=w14; w14=w15; w15=nw;         R41_RND((KV), nw);     } while (0)
    R41_RND(0x428a2f98u, w0);  R41_RND(0x71374491u, w1);  R41_RND(0xb5c0fbcfu, w2);  R41_RND(0xe9b5dba5u, w3);
    R41_RND(0x3956c25bu, w4);  R41_RND(0x59f111f1u, w5);  R41_RND(0x923f82a4u, w6);  R41_RND(0xab1c5ed5u, w7);
    R41_RND(0xd807aa98u, w8);  R41_RND(0x12835b01u, w9);  R41_RND(0x243185beu, w10); R41_RND(0x550c7dc3u, w11);
    R41_RND(0x72be5d74u, w12); R41_RND(0x80deb1feu, w13); R41_RND(0x9bdc06a7u, w14); R41_RND(0xc19bf174u, w15);
    R41_EXP(0xe49b69c1u); R41_EXP(0xefbe4786u); R41_EXP(0x0fc19dc6u); R41_EXP(0x240ca1ccu);
    R41_EXP(0x2de92c6fu); R41_EXP(0x4a7484aau); R41_EXP(0x5cb0a9dcu); R41_EXP(0x76f988dau);
    R41_EXP(0x983e5152u); R41_EXP(0xa831c66du); R41_EXP(0xb00327c8u); R41_EXP(0xbf597fc7u);
    R41_EXP(0xc6e00bf3u); R41_EXP(0xd5a79147u); R41_EXP(0x06ca6351u); R41_EXP(0x14292967u);
    R41_EXP(0x27b70a85u); R41_EXP(0x2e1b2138u); R41_EXP(0x4d2c6dfcu); R41_EXP(0x53380d13u);
    R41_EXP(0x650a7354u); R41_EXP(0x766a0abbu); R41_EXP(0x81c2c92eu); R41_EXP(0x92722c85u);
    R41_EXP(0xa2bfe8a1u);
    #undef R41_EXP
    #undef R41_RND
    cv_out[0] = cv_in[0] + a; cv_out[1] = cv_in[1] + b;
    cv_out[2] = cv_in[2] + c; cv_out[3] = cv_in[3] + d;
    cv_out[4] = cv_in[4] + e; cv_out[5] = cv_in[5] + f;
    cv_out[6] = cv_in[6] + g; cv_out[7] = cv_in[7] + h;
}

static void sha256_complete_2blk_r41(const uint32_t b0[16], const uint32_t b1[16], uint32_t digest_out[8]) {
    sha256_compress41(SHA256_IV, b0, g_cv1);
    sha256_compress41(g_cv1, b1, g_cv2);
    g_pad_w[0u] = 0x80000000u;
    g_pad_w[1u] = 0u; g_pad_w[2u] = 0u; g_pad_w[3u] = 0u; g_pad_w[4u] = 0u;
    g_pad_w[5u] = 0u; g_pad_w[6u] = 0u; g_pad_w[7u] = 0u; g_pad_w[8u] = 0u;
    g_pad_w[9u] = 0u; g_pad_w[10u] = 0u; g_pad_w[11u] = 0u; g_pad_w[12u] = 0u;
    g_pad_w[13u] = 0u; g_pad_w[14u] = 0u;
    g_pad_w[15u] = 1024u;
    sha256_compress41(g_cv2, g_pad_w, digest_out);
}

static inline void store_be32(uint8_t *dst, uint32_t v) {
    dst[0] = (uint8_t)(v >> 24u); dst[1] = (uint8_t)(v >> 16u);
    dst[2] = (uint8_t)(v >> 8u);  dst[3] = (uint8_t)(v);
}

/* ===================== KEY23 Batcher(4096, 4096, k_store=23, kc_sort=16, kc_mrg=17, d=8, MSB is_invalid) == */
/* KEY23 Batcher CAS_MSB 6-gate (Kissat optimal, UNSAT > 5 g):
 *   sort W=23 kc=16: lt15(43) + CAS_MSB(6) + cswap22(88) = 137 g/CE
 *   mrg  W=25 kc=17: lt16(46) + CAS_MSB(6) + cswap24(96) = 148 g/CE
 *   mrg  Stage-0 (b24=0): lt16(46) + (a24|cl)(1) + cswap24(96) = 143 g/CE (4,096 CEs) */
static inline void xor_cas_sort_k23(uint32_t *pa, uint32_t *pb) {
    uint32_t a = *pa, b = *pb;
    uint32_t a22 = (a >> 22u) & 1u, b22 = (b >> 22u) & 1u;
    uint32_t cl = (((a >> 7u) & 0x7fffu) > ((b >> 7u) & 0x7fffu)) ? 1u : 0u;
    uint32_t sw = a22 ^ ((b22 ^ cl) & (a22 ^ cl));
    uint32_t m = ((a ^ b) & 0x003fffffu) & (0u - sw);
    *pa = ((a & 0x003fffffu) | ((a22 & b22) << 22u)) ^ m;
    *pb = ((b & 0x003fffffu) | ((a22 | b22) << 22u)) ^ m;
}
static inline void xor_cas_mrg_k25(uint32_t *pa, uint32_t *pb) {
    uint32_t a = *pa, b = *pb;
    uint32_t a24 = (a >> 24u) & 1u, b24 = (b >> 24u) & 1u;
    uint32_t cl = (((a >> 8u) & 0xffffu) > ((b >> 8u) & 0xffffu)) ? 1u : 0u;
    uint32_t sw = a24 ^ ((b24 ^ cl) & (a24 ^ cl));
    uint32_t m = ((a ^ b) & 0x00ffffffu) & (0u - sw);
    *pa = ((a & 0x00ffffffu) | ((a24 & b24) << 24u)) ^ m;
    *pb = ((b & 0x00ffffffu) | ((a24 | b24) << 24u)) ^ m;
}
static inline void xor_cas_mrg_k25_st0(uint32_t *pa, uint32_t *pb) {
    uint32_t a = *pa, b = *pb; /* b has is_invalid=0 identically in Stage-0 */
    uint32_t a24 = (a >> 24u) & 1u;
    uint32_t cl = (((a >> 8u) & 0xffffu) > ((b >> 8u) & 0xffffu)) ? 1u : 0u;
    uint32_t sw = a24 | cl;
    uint32_t m = ((a ^ b) & 0x00ffffffu) & (0u - sw);
    *pa = (a & 0x00ffffffu) ^ m;
    *pb = ((b & 0x00ffffffu) | (a24 << 24u)) ^ m;
}
static inline void batcher_green16_sort_k23(uint32_t *arr, uint32_t g) {
    #define OP(i, j) xor_cas_sort_k23(&arr[g + (i)], &arr[g + (j)])
    OP(0,1);OP(2,3);OP(4,5);OP(6,7);OP(8,9);OP(10,11);OP(12,13);OP(14,15);
    OP(0,2);OP(1,3);OP(4,6);OP(5,7);OP(8,10);OP(9,11);OP(12,14);OP(13,15);
    OP(0,4);OP(1,5);OP(2,6);OP(3,7);OP(8,12);OP(9,13);OP(10,14);OP(11,15);
    OP(0,8);OP(1,9);OP(2,10);OP(3,11);OP(4,12);OP(5,13);OP(6,14);OP(7,15);
    OP(5,10);OP(6,9);OP(3,12);OP(13,14);OP(7,11);OP(1,2);OP(4,8);OP(1,4);
    OP(7,13);OP(2,8);OP(11,14);OP(2,4);OP(5,6);OP(9,10);OP(11,13);OP(3,8);
    OP(7,12);OP(6,8);OP(10,12);OP(3,5);OP(7,9);OP(3,4);OP(5,6);OP(7,8);
    OP(9,10);OP(11,12);OP(6,7);OP(8,9);
    #undef OP
}
static inline void batcher_green16_mrg_k25(uint32_t *arr, uint32_t g) {
    #define OP(i, j) xor_cas_mrg_k25(&arr[g + (i)], &arr[g + (j)])
    OP(0,1);OP(2,3);OP(4,5);OP(6,7);OP(8,9);OP(10,11);OP(12,13);OP(14,15);
    OP(0,2);OP(1,3);OP(4,6);OP(5,7);OP(8,10);OP(9,11);OP(12,14);OP(13,15);
    OP(0,4);OP(1,5);OP(2,6);OP(3,7);OP(8,12);OP(9,13);OP(10,14);OP(11,15);
    OP(0,8);OP(1,9);OP(2,10);OP(3,11);OP(4,12);OP(5,13);OP(6,14);OP(7,15);
    OP(5,10);OP(6,9);OP(3,12);OP(13,14);OP(7,11);OP(1,2);OP(4,8);OP(1,4);
    OP(7,13);OP(2,8);OP(11,14);OP(2,4);OP(5,6);OP(9,10);OP(11,13);OP(3,8);
    OP(7,12);OP(6,8);OP(10,12);OP(3,5);OP(7,9);OP(3,4);OP(5,6);OP(7,8);
    OP(9,10);OP(11,12);OP(6,7);OP(8,9);
    #undef OP
}
/* Zero-mask tiled-64 U=32 Batcher sort/merge (exact 138,495 / 45,058 CEs; every loop/sub/eq/mux/dc billed). */
#define BCAS_SRT(idx, K) xor_cas_sort_k23(&arr[(idx)], &arr[(idx) + (K)])
#define BCAS_MRG(idx, K) xor_cas_mrg_k25(&arr[(idx)], &arr[(idx) + (K)])
#define BCAS_ST0(idx, K) xor_cas_mrg_k25_st0(&arr[(idx)], &arr[(idx) + (K)])
#define CU1(M, B, K) M((B), (K))
#define CU2(M, B, K) do { CU1(M,(B),(K)); CU1(M,(B)+1u,(K)); } while (0)
#define CU4(M, B, K) do { CU2(M,(B),(K)); CU2(M,(B)+2u,(K)); } while (0)
#define CU8(M, B, K) do { CU4(M,(B),(K)); CU4(M,(B)+4u,(K)); } while (0)
#define CU16(M, B, K) do { CU8(M,(B),(K)); CU8(M,(B)+8u,(K)); } while (0)
#define CU32(M, B, K) do { CU16(M,(B),(K)); CU16(M,(B)+16u,(K)); } while (0)
#define SC1(U,M,B,K,S) U(M,(B),(K))
#define SC2(U,M,B,K,S) do { SC1(U,M,(B),(K),(S)); SC1(U,M,(B)+(S),(K),(S)); } while (0)
#define SC4(U,M,B,K,S) do { SC2(U,M,(B),(K),(S)); SC2(U,M,(B)+2u*(S),(K),(S)); } while (0)
#define SC8(U,M,B,K,S) do { SC4(U,M,(B),(K),(S)); SC4(U,M,(B)+4u*(S),(K),(S)); } while (0)
#define SC16(U,M,B,K,S) do { SC8(U,M,(B),(K),(S)); SC8(U,M,(B)+8u*(S),(K),(S)); } while (0)
#define T64_K16_I(M,B) CU16(M,(B)+16u,16u)
#define T64_K16_B(M,B) CU16(M,(B)+48u,16u)
#define T64_K8_I(M,B) do { CU8(M,(B)+8u,8u); CU8(M,(B)+24u,8u); CU8(M,(B)+40u,8u); } while (0)
#define T64_K8_B(M,B) CU8(M,(B)+56u,8u)
#define T64_K4_I(M,B) do { SC4(CU4,M,(B)+4u,4u,8u); SC2(CU4,M,(B)+36u,4u,8u); CU4(M,(B)+52u,4u); } while (0)
#define T64_K4_B(M,B) CU4(M,(B)+60u,4u)
#define T64_K2_I(M,B) do { SC8(CU2,M,(B)+2u,2u,4u); SC4(CU2,M,(B)+34u,2u,4u); SC2(CU2,M,(B)+50u,2u,4u); CU2(M,(B)+58u,2u); } while (0)
#define T64_K2_B(M,B) CU2(M,(B)+62u,2u)
#define T64_K1_I(M,B) do { SC16(CU1,M,(B)+1u,1u,2u); SC8(CU1,M,(B)+33u,1u,2u); SC4(CU1,M,(B)+49u,1u,2u); SC2(CU1,M,(B)+57u,1u,2u); CU1(M,(B)+61u,1u); } while (0)
#define T64_K1_B(M,B) CU1(M,(B)+63u,1u)
#define DEF_BATCHER_SORT_4096(FN, ARR_T, GREEN_FN, CAS_M) \
static void FN(uint32_t arr[ARR_T]) { \
    uint32_t g, p, k, s, t, b; \
    for (g = 0u; g < ARR_T; g += 16u) { GREEN_FN(arr, g); } \
    for (g = 0u; g < ARR_T; g += 32u) { \
        CU16(CAS_M, g, 16u); CU8(CAS_M, g+8u, 8u); \
        SC2(CU4, CAS_M, g+4u, 4u, 8u); CU4(CAS_M, g+20u, 4u); \
        SC4(CU2, CAS_M, g+2u, 2u, 4u); SC2(CU2, CAS_M, g+18u, 2u, 4u); CU2(CAS_M, g+26u, 2u); \
        SC8(CU1, CAS_M, g+1u, 1u, 2u); SC4(CU1, CAS_M, g+17u, 1u, 2u); SC2(CU1, CAS_M, g+25u, 1u, 2u); CU1(CAS_M, g+29u, 1u); \
    } \
    for (p = 32u; p <= (ARR_T >> 1u); p <<= 1u) { \
        uint32_t blk = p << 1u, blim = blk - 64u; \
        for (g = 0u; g < ARR_T; g += blk) { \
            for (k = p; k >= 32u; k >>= 1u) { \
                uint32_t lim = blk - k, step = k << 1u; \
                for (s = (k == p) ? 0u : k; s < lim; s += step) { \
                    for (t = 0u; t < k; t += 32u) { CU32(CAS_M, g + s + t, k); } \
                } \
            } \
            for (b = 0u; b < blim; b += 64u) { T64_K16_I(CAS_M, g+b); T64_K16_B(CAS_M, g+b); } T64_K16_I(CAS_M, g+blim); \
            for (b = 0u; b < blim; b += 64u) { T64_K8_I(CAS_M, g+b);  T64_K8_B(CAS_M, g+b); }  T64_K8_I(CAS_M, g+blim); \
            for (b = 0u; b < blim; b += 64u) { T64_K4_I(CAS_M, g+b);  T64_K4_B(CAS_M, g+b); }  T64_K4_I(CAS_M, g+blim); \
            for (b = 0u; b < blim; b += 64u) { T64_K2_I(CAS_M, g+b);  T64_K2_B(CAS_M, g+b); }  T64_K2_I(CAS_M, g+blim); \
            for (b = 0u; b < blim; b += 64u) { T64_K1_I(CAS_M, g+b);  T64_K1_B(CAS_M, g+b); }  T64_K1_I(CAS_M, g+blim); \
        } \
    } \
}
DEF_BATCHER_SORT_4096(batcher_sort_4096_d23, R41_N_DRAWS, batcher_green16_sort_k23, BCAS_SRT)
DEF_BATCHER_SORT_4096(batcher_sort_4096_c25, R41_M_MAX, batcher_green16_mrg_k25, BCAS_MRG)
/* Truncated power-of-2 odd-even merge(4096, 4096) with k_drop=1: 4,096 Stage-0 + 40,962 = 45,058 CEs. */
static void batcher_merge_4096_4096_k25(uint32_t arr[R41_MRG_SIZE]) {
    uint32_t k, s, i, b;
    for (i = 0u; i < 4096u; i += 32u) { CU32(BCAS_ST0, i, 4096u); }
    for (k = 2048u; k >= 32u; k >>= 1u) {
        uint32_t lim = R41_MRG_SIZE - k, step = k << 1u;
        for (s = k; s < lim; s += step) {
            for (i = 0u; i < k; i += 32u) { CU32(BCAS_MRG, s + i, k); }
        }
    }
    for (b = 0u; b < 8128u; b += 64u) { T64_K16_I(BCAS_MRG, b); T64_K16_B(BCAS_MRG, b); } T64_K16_I(BCAS_MRG, 8128u);
    for (b = 0u; b < 8128u; b += 64u) { T64_K8_I(BCAS_MRG, b);  T64_K8_B(BCAS_MRG, b); }  T64_K8_I(BCAS_MRG, 8128u);
    for (b = 0u; b < 8128u; b += 64u) { T64_K4_I(BCAS_MRG, b);  T64_K4_B(BCAS_MRG, b); }  T64_K4_I(BCAS_MRG, 8128u);
    for (b = 0u; b < 8128u; b += 64u) { T64_K2_I(BCAS_MRG, b);  T64_K2_B(BCAS_MRG, b); }  T64_K2_I(BCAS_MRG, 8128u);
}
#undef DEF_BATCHER_SORT_4096
#undef T64_K16_I
#undef T64_K16_B
#undef T64_K8_I
#undef T64_K8_B
#undef T64_K4_I
#undef T64_K4_B
#undef T64_K2_I
#undef T64_K2_B
#undef T64_K1_I
#undef T64_K1_B
#undef SC1
#undef SC2
#undef SC4
#undef SC8
#undef SC16
#undef CU1
#undef CU2
#undef CU4
#undef CU8
#undef CU16
#undef CU32
#undef BCAS_SRT
#undef BCAS_MRG
#undef BCAS_ST0

/* ===================== Phase 0: Initialization =========================== */
static void phase0_init_r41(void) {
    uint32_t i;
    for (i = 0u; i < R41_M_MAX; i++) {
        g_c_orig[i]   = R41_KEY23_SENT_ORIG;
        g_c_sorted[i] = R41_KEY23_SENT_MRG;
    }
    g_ncores = 0u;
    g_p1_ins_attempts = 0u;
    g_p1.c_c2_global = 0ULL;
}

/* ===================== Phase-1 Packed 39b Scalar Shift-Reg Solver ======== */
static inline void rch_sr_push(rch_iter_t *it, uint64_t v) {
    it->s31 = it->s30; it->s30 = it->s29; it->s29 = it->s28; it->s28 = it->s27; it->s27 = it->s26; it->s26 = it->s25; it->s25 = it->s24; it->s24 = it->s23; it->s23 = it->s22; it->s22 = it->s21; it->s21 = it->s20; it->s20 = it->s19; it->s19 = it->s18; it->s18 = it->s17; it->s17 = it->s16; it->s16 = it->s15; it->s15 = it->s14; it->s14 = it->s13; it->s13 = it->s12; it->s12 = it->s11; it->s11 = it->s10; it->s10 = it->s9; it->s9 = it->s8; it->s8 = it->s7; it->s7 = it->s6; it->s6 = it->s5; it->s5 = it->s4; it->s4 = it->s3; it->s3 = it->s2; it->s2 = it->s1; it->s1 = it->s0;
    it->s0 = v;
}
static inline void rch_sr_pop(rch_iter_t *it) {
    it->s0 = it->s1; it->s1 = it->s2; it->s2 = it->s3; it->s3 = it->s4; it->s4 = it->s5; it->s5 = it->s6; it->s6 = it->s7; it->s7 = it->s8; it->s8 = it->s9; it->s9 = it->s10; it->s10 = it->s11; it->s11 = it->s12; it->s12 = it->s13; it->s13 = it->s14; it->s14 = it->s15; it->s15 = it->s16; it->s16 = it->s17; it->s17 = it->s18; it->s18 = it->s19; it->s19 = it->s20; it->s20 = it->s21; it->s21 = it->s22; it->s22 = it->s23; it->s23 = it->s24; it->s24 = it->s25; it->s25 = it->s26; it->s26 = it->s27; it->s27 = it->s28; it->s28 = it->s29; it->s29 = it->s30; it->s30 = it->s31;
    it->s31 = 0ULL;
}
static void rch_iter_init(rch_iter_t *it, uint32_t E, uint32_t Ep, uint32_t F, uint32_t Fp,
                          uint32_t C, uint32_t dE, uint32_t M, uint32_t Mp, uint32_t N, uint32_t Np,
                          uint32_t K_a, uint32_t has_maj, uint32_t tgt) {
    it->E = E; it->Ep = Ep; it->F = F; it->Fp = Fp; it->C = C; it->dE = dE;
    it->M = M; it->Mp = Mp; it->N = N; it->Np = Np; it->K_a = K_a;
    it->has_maj = has_maj; it->tgt = tgt;
    it->sp = 0;
    it->s0 = (2ULL << 37u); /* w=0, nwb=0, bw_c=0, cy_e=0, bw_ka=0, c_eq=0 (+2 bias) */
    it->s1 = 0ULL; it->s2 = 0ULL; it->s3 = 0ULL; it->s4 = 0ULL; it->s5 = 0ULL; it->s6 = 0ULL; it->s7 = 0ULL; it->s8 = 0ULL; it->s9 = 0ULL; it->s10 = 0ULL; it->s11 = 0ULL; it->s12 = 0ULL; it->s13 = 0ULL; it->s14 = 0ULL; it->s15 = 0ULL; it->s16 = 0ULL; it->s17 = 0ULL; it->s18 = 0ULL; it->s19 = 0ULL; it->s20 = 0ULL; it->s21 = 0ULL; it->s22 = 0ULL; it->s23 = 0ULL; it->s24 = 0ULL; it->s25 = 0ULL; it->s26 = 0ULL; it->s27 = 0ULL; it->s28 = 0ULL; it->s29 = 0ULL; it->s30 = 0ULL; it->s31 = 0ULL;
}
static uint32_t rch_iter_next(rch_iter_t *it, uint32_t *w_out) {
    while (it->sp >= 0) {
        if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) { g_p1.abort_f13 = 1u; return 0u; }
        g_p1.c_rch_nodes++;
        uint32_t sp = (uint32_t)it->sp;
        uint64_t ent = it->s0;
        uint32_t w   = (uint32_t)(ent & 0xffffffffULL);
        uint32_t wb  = (uint32_t)((ent >> 32u) & 3ULL);
        if (wb >= 2u) { rch_sr_pop(it); it->sp--; continue; }
        it->s0 = (ent & ~(3ULL << 32u)) | ((uint64_t)(wb + 1u) << 32u);
        uint32_t b = sp; /* exact invariant b == sp in 0..31 (never pushes sp=32!) */
        uint32_t eb  = bool_get_bit32(it->E, b),  epb = bool_get_bit32(it->Ep, b);
        uint32_t fb  = bool_get_bit32(it->F, b),  fpb = bool_get_bit32(it->Fp, b);
        uint32_t cb  = bool_get_bit32(it->C, b),  deb = bool_get_bit32(it->dE, b);
        uint32_t mb  = bool_get_bit32(it->M, b),  mpb = bool_get_bit32(it->Mp, b);
        uint32_t nb  = bool_get_bit32(it->N, b),  npb = bool_get_bit32(it->Np, b);
        uint32_t kab = bool_get_bit32(it->K_a, b), tb = bool_get_bit32(it->tgt, b);
        uint32_t bw_c = (uint32_t)((ent >> 34u) & 1ULL);
        uint32_t cy_e = (uint32_t)((ent >> 35u) & 1ULL);
        uint32_t bw_ka = (uint32_t)((ent >> 36u) & 1ULL);
        int32_t  c_eq = (int32_t)((ent >> 37u) & 3ULL) - 2;
        uint32_t gb     = cb ^ wb ^ bw_c;
        uint32_t nbw_c  = ((~cb & 1u) & (wb | bw_c)) | (wb & bw_c);
        uint32_t gpb    = gb ^ deb ^ cy_e;
        uint32_t ncy_e  = (gb & deb) | (gb & cy_e) | (deb & cy_e);
        uint32_t c0     = gb ^ (eb & (fb ^ gb));
        uint32_t c1     = gpb ^ (epb & (fpb ^ gpb));
        uint32_t ab     = gb ^ kab ^ bw_ka;
        uint32_t nbw_ka = ((~gb & 1u) & (kab | bw_ka)) | (kab & bw_ka);
        uint32_t m0     = it->has_maj & (nb ^ ((mb ^ nb) & (ab ^ nb)));
        uint32_t m1     = it->has_maj & (npb ^ ((mpb ^ npb) & (ab ^ npb)));
        int32_t  s      = (int32_t)c1 - (int32_t)c0 - (int32_t)m1 + (int32_t)m0 - (int32_t)tb + c_eq;
        if (s & 1) { continue; }
        uint32_t nw = w | ((0u - wb) & bitmask32_fixed(b));
        if (b == 31u) { *w_out = nw; return 1u; }
        uint32_t nsp = sp + 1u;
        uint32_t nceq_b = (uint32_t)((s >> 1) + 2) & 3u;
        rch_sr_push(it, (uint64_t)nw
                      | ((uint64_t)nbw_c << 34u)
                      | ((uint64_t)ncy_e << 35u)
                      | ((uint64_t)nbw_ka << 36u)
                      | ((uint64_t)nceq_b << 37u));
        it->sp = (int32_t)nsp;
    }
    return 0u;
}

/* ===================== Phase-1 Core Insert & Sort ======================== */
static void insert_core_r41(uint32_t br, uint32_t dw11_k, uint32_t dw12,
                            uint32_t a7, uint32_t a6, uint32_t a5, uint32_t a4,
                            uint32_t e7, uint32_t e6, uint32_t e5, uint32_t e4,
                            uint32_t w7, uint32_t w8, uint32_t w9, uint32_t w10,
                            uint32_t w11, uint32_t w12, uint32_t w13, uint32_t w14, uint32_t w15,
                            uint32_t dw7, uint32_t dw8, uint32_t dw9, uint32_t dw10) {
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) { g_p1.abort_f13 = 1u; g_p1.abort_w15 = 1u; return; }
    g_p1_ins_attempts++;
    uint32_t t1_6 = a7 - (S0(a6) + maj32(a6, a5, a4));
    uint32_t a3   = e7 - t1_6;
    uint32_t t1_5 = a6 - (S0(a5) + maj32(a5, a4, a3));
    uint32_t a2   = e6 - t1_5;
    uint32_t a1   = S0(a4) + maj32(a4, a3, a2) - (a5 - e5);
    uint32_t a0   = S0(a3) + maj32(a3, a2, a1) - (a4 - e4);
    uint32_t ci   = g_ncores;
    uint32_t a0f = a0 - K40_PLUS_IV0;
    g_c_a0_hi9[ci] = (uint16_t)(a0f >> 23u);
    g_c_a0[ci] = a0; g_c_a1[ci] = a1; g_c_br[ci] = br; g_c_dw11[ci] = dw11_k; g_c_dw12[ci] = dw12;
    g_c_s7_a7[ci] = a7; g_c_s7_a6[ci] = a6; g_c_s7_a5[ci] = a5; g_c_s7_a4[ci] = a4;
    g_c_s7_e7[ci] = e7; g_c_s7_e6[ci] = e6; g_c_s7_e5[ci] = e5; g_c_s7_e4[ci] = e4;
    g_c_w7[ci] = w7; g_c_w8[ci] = w8; g_c_w9[ci] = w9; g_c_w10[ci] = w10;
    g_c_w11[ci] = w11; g_c_w12[ci] = w12; g_c_w13[ci] = w13; g_c_w14[ci] = w14; g_c_w15[ci] = w15;
    g_c_dw7[ci] = dw7; g_c_dw8[ci] = dw8; g_c_dw9[ci] = dw9; g_c_dw10[ci] = dw10;
    uint32_t _k23 = a0f & R41_K_MASK;
    g_c_orig[ci]   = _k23;
    g_c_sorted[ci] = _k23 << 1u;
    g_ncores = ci + 1u;
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) { g_p1.abort_f13 = 1u; g_p1.abort_w15 = 1u; }
}

static void phase1_sort_cores_r9h(void) {
    batcher_sort_4096_c25(g_c_sorted);
}

/* ===================== Phase-1 Closure (eq14 -> DAG-CSE -> u16 lo11 -> 18b -> W13..W7) */
static inline void step_bwd_s(uint32_t a1, uint32_t a0, uint32_t b0, uint32_t c0,
                       uint32_t e1, uint32_t e0, uint32_t f0, uint32_t g0,
                       uint32_t kw, uint32_t *d0_out, uint32_t *h0_out) {
    uint32_t t1 = a1 - (S0(a0) + maj32(a0, b0, c0));
    *d0_out = e1 - t1;
    *h0_out = t1 - S1(e0) - ch32(e0, f0, g0) - kw;
}

static inline uint32_t phase1_close_w13_cand(uint32_t is_m2, uint32_t dw15, uint32_t w15, uint32_t w14, uint32_t br, uint32_t w13, uint32_t dw12,
                                      uint32_t d5, uint32_t ds1_15, uint32_t d10, uint32_t d9, uint32_t c2_tgt,
                                      uint32_t c13, uint32_t c13p, uint32_t ka6, uint32_t ka6p,
                                      uint32_t t1_10, uint32_t t1_10p, uint32_t t2_9, uint32_t t2_9p,
                                      uint32_t a8, uint32_t a8p, uint32_t a7, uint32_t a7p,
                                      uint32_t e12, uint32_t e12p, uint32_t e11, uint32_t e11p,
                                      uint32_t dC12_ref, uint32_t dK8) {
    if (g_p1.c_f13_hi32 >= P1_CAP_F13_HI32) { g_p1.abort_f13 = 1u; return 1u; }
    g_p1.c_f13_hi32++;
    uint32_t cap_sat = (g_p1.c_f13_hi32 >= P1_CAP_F13_HI32);
    if (cap_sat) { g_p1.abort_f13 = 1u; }
    uint32_t e10   = c13  - w13;
    uint32_t e10p  = c13p - (w13 + DW13_CONST);
    uint32_t a6    = e10  - ka6;
    uint32_t a6p   = e10p - ka6p;
    uint32_t dCh12 = ch32(e12p, e11p, e10p) - ch32(e12, e11, e10);
    uint32_t dE9   = (dC12_ref - (dw12 - DW12_REF)) - dCh12;
    uint32_t dA5   = dE9 + dK8 + (maj32(a8p, a7p, a6p) - maj32(a8, a7, a6));
    if (dA5 != 0u) { return cap_sat; }
    g_p1.c_w13++;
    if (g_p1.c_w13 >= P1_CAP_W13) { g_p1.abort_f13 = 1u; cap_sat = 1u; }

    uint32_t t2_8      = S0(a8)  + maj32(a8,  a7,  a6);
    uint32_t t2_8p     = S0(a8p) + maj32(a8p, a7p, a6p);
    uint32_t c12       = g_p1.T1_12  - S1(e12)  - ch32(e12,  e11,  e10)  - SHA256_K[12];
    uint32_t c12p      = g_p1.T1_12p - S1(e12p) - ch32(e12p, e11p, e10p) - SHA256_K[12];
    uint32_t dC11_base = (g_p1.T1_11p - S1(e11p)) - (g_p1.T1_11 - S1(e11));
    uint32_t dK7       = (S0(a7p) - a8p) - (S0(a7) - a8);
    uint32_t tw;
    for (tw = 0u; tw < 4u; tw++) {
        if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) { g_p1.abort_f13 = 1u; cap_sat = 1u; break; }
        uint32_t dw11_k = DW11_TW0 ^ ((tw & 1u) ? DW11_XOR_B0 : 0u) ^ ((tw & 2u) ? DW11_XOR_B1 : 0u);
        uint32_t ds0_w12_tgt = 0u - dw11_k;
        uint32_t dC11 = dC11_base - dw11_k;
        rch_iter_init(&g_rch12, e11, e11p, e10, e10p, c12, dE9,
                      a7, a7p, a6, a6p, g_p1.A9 - t2_8, 1u, dC11 + dK7);
        uint32_t w12;
        while (rch_iter_next(&g_rch12, &w12)) {
            if ((uint32_t)(s0(w12 + dw12) - s0(w12)) != ds0_w12_tgt) { continue; }
            uint32_t e9  = c12  - w12;
            uint32_t e9p = c12p - (w12 + dw12);
            uint32_t a5v = e9  - (g_p1.A9  - t2_8);
            uint32_t a5p = e9p - (g_p1.A9p - t2_8p);
            if (a5v != a5p) { continue; }
            uint32_t c11  = g_p1.T1_11  - S1(e11)  - ch32(e11,  e10,  e9)  - SHA256_K[11];
            uint32_t c11p = g_p1.T1_11p - S1(e11p) - ch32(e11p, e10p, e9p) - SHA256_K[11];
            uint32_t dE8  = c11p - c11 - dw11_k;
            uint32_t dA4  = dE8 + dK7 + (maj32(a7p, a6p, a5v) - maj32(a7, a6, a5v));
            if (dA4 != 0u) { continue; }
            if (g_p1.c_w12 >= P1_CAP_W12) { continue; }
            g_p1.c_w12++;

            uint32_t dC10 = (t1_10p - S1(e10p)) - (t1_10 - S1(e10)) - d10;
            uint32_t dK6  = (S0(a6p) - a7p) - (S0(a6) - a7);
            uint32_t t2_7  = S0(a7)  + maj32(a7,  a6,  a5v);
            uint32_t t2_7p = S0(a7p) + maj32(a7p, a6p, a5v);
            rch_iter_init(&g_rch11, e10, e10p, e9, e9p, c11, dE8,
                          a6, a6p, a5v, a5v, a8 - t2_7, 1u, dC10 + dK6);
            uint32_t w11;
            while (rch_iter_next(&g_rch11, &w11)) {
                if ((uint32_t)(s0(w11 + dw11_k) - s0(w11)) != ds1_15) { continue; }
                uint32_t e8  = c11  - w11;
                uint32_t e8p = c11p - (w11 + dw11_k);
                uint32_t a4v = e8  - (a8  - t2_7);
                uint32_t a4p = e8p - (a8p - t2_7p);
                if (a4v != a4p) { continue; }
                uint32_t c10  = t1_10  - S1(e10)  - ch32(e10,  e9,  e8)  - SHA256_K[10];
                uint32_t c10p = t1_10p - S1(e10p) - ch32(e10p, e9p, e8p) - SHA256_K[10];
                uint32_t dE7  = c10p - c10 - d10;
                uint32_t dA3  = dE7 + dK6 + (maj32(a6p, a5v, a4v) - maj32(a6, a5v, a4v));
                if (dA3 != 0u) { continue; }
                if (g_p1.c_c1 >= P1_CAP_C1) { continue; }
                g_p1.c_c1++;

                uint32_t t1_9  = g_p1.A10  - t2_9;
                uint32_t t1_9p = g_p1.A10p - t2_9p;
                uint32_t dC9   = (t1_9p - S1(e9p)) - (t1_9 - S1(e9)) - d9;
                rch_iter_init(&g_rch10, e9, e9p, e8, e8p, c10, dE7, 0u, 0u, 0u, 0u, 0u, 0u, dC9 - d5);
                uint32_t w10;
                while (rch_iter_next(&g_rch10, &w10)) {
                    if ((uint32_t)(s0(w10 + d10) - s0(w10)) != c2_tgt) { continue; }
                    uint32_t e7  = c10  - w10;
                    uint32_t e7p = c10p - (w10 + d10);
                    uint32_t c9  = t1_9  - S1(e9)  - ch32(e9,  e8,  e7)  - SHA256_K[9];
                    uint32_t c9p = t1_9p - S1(e9p) - ch32(e9p, e8p, e7p) - SHA256_K[9];
                    if ((uint32_t)(c9p - c9 - d9) != d5) { continue; }
                    if (g_p1.c_c2_global >= P1_CAP_C2_GLOBAL) { continue; }
                    g_p1.c_c2_global++;

                    uint32_t t1_8  = g_p1.A9  - t2_8;
                    uint32_t t1_8p = g_p1.A9p - t2_8p;
                    uint32_t dC8_b = (t1_8p - S1(e8p)) - (t1_8 - S1(e8));
                    uint32_t t1_7  = a8  - t2_7;
                    uint32_t t1_7p = a8p - t2_7p;
                    uint32_t dC7_b = (t1_7p - S1(e7p)) - (t1_7 - S1(e7));
                    uint32_t n_w9 = 0u, w9 = 0u;
                    do {
                        uint32_t e6  = c9 - w9;
                        uint32_t e6p = e6 + d5;
                        uint32_t dw8 = 0x80000000u - (s0(w9 + d9) - s0(w9));
                        uint32_t dE5 = dC8_b - (ch32(e8p, e7p, e6p) - ch32(e8, e7, e6)) - dw8;
                        if (dE5 == 0u) {
                            n_w9++;
                            uint32_t c8  = t1_8 - S1(e8) - ch32(e8, e7, e6) - SHA256_K[8];
                            uint32_t n_w8 = 0u, w8 = 0u;
                            do {
                                uint32_t e5  = c8 - w8;
                                uint32_t dw7 = (0u - DW16_CONST) - (s0(w8 + dw8) - s0(w8));
                                uint32_t dE4 = dC7_b - (ch32(e7p, e6p, e5) - ch32(e7, e6, e5)) - dw7;
                                if (dE4 == 0u) {
                                    n_w8++;
                                    uint32_t c7 = t1_7 - S1(e7) - ch32(e7, e6, e5) - SHA256_K[7];
                                    uint32_t tgt_dch6 = (e7p - e7) - (S1(e6p) - S1(e6));
                                    uint32_t n_w7 = 0u, w7 = 0u;
                                    do {
                                        if ((uint32_t)(s0(w7 + dw7) - s0(w7)) == (0u - dw15)) {
                                            uint32_t e4 = c7 - w7;
                                            if ((uint32_t)(ch32(e6p, e5, e4) - ch32(e6, e5, e4)) == tgt_dch6) {
                                                n_w7++;
                                                insert_core_r41(br | (is_m2 << 2u), dw11_k, dw12, a7, a6, a5v, a4v, e7, e6, e5, e4,
                                                                w7, w8, w9, w10, w11, w12, w13, w14, w15,
                                                                dw7, dw8, d9, d10);
                                                if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) { g_p1.abort_f13 = 1u; g_p1.abort_w15 = 1u; return 1u; }
                                            }
                                        }
                                        w7++;
                                    } while (w7 != 0u && n_w7 < P1_CAP_W7_SOLS);
                                }
                                w8++;
                            } while (w8 != 0u && n_w8 < P1_CAP_W8_SOLS);
                        }
                        w9++;
                    } while (w9 != 0u && n_w9 < P1_CAP_W9_SOLS);
                }
            }
        }
    }
    if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) { g_p1.abort_f13 = 1u; cap_sat = 1u; }
    return cap_sat;
}

/* Wave-25 pure prefix-tree DAG over 8 F13 cosets d7 = [0,1,4,5,8,9,12,13] (988 g/leaf exact).
 * Zero early-exit, zero extra caps, zero static-const array reads (leaves unrolled compile-time).
 * Bit c of return mask matches F13_T[c] ordering (c=0..3 -> d7=8,9,12,13; c=4..7 -> d7=0,1,4,5). */
static inline void f13_step_bit_(
    uint32_t b, uint32_t db, uint32_t bw_zero, uint32_t is_msb,
    uint32_t dck_7, uint32_t be10, uint32_t be10p, uint32_t ba6, uint32_t ba6p,
    uint32_t ne12, uint32_t ne12p, uint32_t mj_x, uint32_t mjp_x,
    const uint32_t ch0_0[7], const uint32_t ch1_0[7],
    const uint32_t mj0_0[7], const uint32_t mj1_0[7],
    uint32_t c1, uint32_t c2, uint32_t c3,
    uint32_t bw0, uint32_t bw1, uint32_t bw2, uint32_t bw3,
    uint32_t *eqb, uint32_t *nc1, uint32_t *nc2, uint32_t *nc3,
    uint32_t *nb0, uint32_t *nb1, uint32_t *nb2, uint32_t *nb3) {
    uint32_t b0 = (be10 >> b) & 1u, b1 = (be10p >> b) & 1u;
    uint32_t b2 = (ba6 >> b) & 1u,  b3 = (ba6p >> b) & 1u;
    uint32_t k0 = (ne12 >> b) & 1u, k1 = (ne12p >> b) & 1u;
    uint32_t k2 = (mj_x >> b) & 1u, k3 = (mjp_x >> b) & 1u;
    uint32_t c0v, c1v, m0v, m1v;
    if (bw_zero && db == 0u) {
        c0v = ch0_0[b]; c1v = ch1_0[b]; m0v = mj0_0[b]; m1v = mj1_0[b];
        *nb0 = 0u; *nb1 = 0u; *nb2 = 0u; *nb3 = 0u;
    } else if (bw_zero && db == 1u) {
        c0v = ch0_0[b] ^ k0; c1v = ch1_0[b] ^ k1;
        m0v = mj0_0[b] ^ k2; m1v = mj1_0[b] ^ k3;
        *nb0 = b0 ^ 1u; *nb1 = b1 ^ 1u; *nb2 = b2 ^ 1u; *nb3 = b3 ^ 1u;
    } else if (!bw_zero && db == 0u) {
        c0v = ch0_0[b] ^ (k0 & bw0); c1v = ch1_0[b] ^ (k1 & bw1);
        m0v = mj0_0[b] ^ (k2 & bw2); m1v = mj1_0[b] ^ (k3 & bw3);
        if (!is_msb) {
            *nb0 = bw0 & (b0 ^ 1u); *nb1 = bw1 & (b1 ^ 1u);
            *nb2 = bw2 & (b2 ^ 1u); *nb3 = bw3 & (b3 ^ 1u);
        } else { *nb0 = 0u; *nb1 = 0u; *nb2 = 0u; *nb3 = 0u; }
    } else {
        c0v = ch0_0[b] ^ (k0 & (bw0 ^ 1u)); c1v = ch1_0[b] ^ (k1 & (bw1 ^ 1u));
        m0v = mj0_0[b] ^ (k2 & (bw2 ^ 1u)); m1v = mj1_0[b] ^ (k3 & (bw3 ^ 1u));
        if (!is_msb) {
            *nb0 = bw0 | (b0 ^ 1u); *nb1 = bw1 | (b1 ^ 1u);
            *nb2 = bw2 | (b2 ^ 1u); *nb3 = bw3 | (b3 ^ 1u);
        } else { *nb0 = 0u; *nb1 = 0u; *nb2 = 0u; *nb3 = 0u; }
    }
    uint32_t dk = (dck_7 >> b) & 1u;
    if (b == 0u) {
        uint32_t t  = dk ^ c0v;  *nc1 = dk & c0v;
        uint32_t sl = t ^ m1v;   *nc2 = t & m1v;
        uint32_t sr = c1v ^ m0v; *nc3 = c1v & m0v;
        *eqb = sl ^ sr;
    } else if (is_msb) {
        uint32_t t  = dk ^ c0v ^ c1;
        uint32_t sl = t ^ m1v ^ c2;
        uint32_t sr = c1v ^ m0v ^ c3;
        *eqb = sl ^ sr; *nc1 = 0u; *nc2 = 0u; *nc3 = 0u;
    } else {
        uint32_t pa = dk ^ c0v,  t  = pa ^ c1;  *nc1 = (dk & c0v) | (pa & c1);
        uint32_t pb = t ^ m1v,   sl = pb ^ c2;  *nc2 = (t & m1v)  | (pb & c2);
        uint32_t pc = c1v ^ m0v, sr = pc ^ c3;  *nc3 = (c1v & m0v) | (pc & c3);
        *eqb = sl ^ sr;
    }
}
static inline uint32_t f13_8cos_prefix_dag_opt(
    uint32_t dck_7, uint32_t be10, uint32_t be10p, uint32_t ba6, uint32_t ba6p,
    uint32_t ch_m, uint32_t ne12, uint32_t chp_m, uint32_t ne12p,
    uint32_t mj_m, uint32_t mj_x, uint32_t mjp_m, uint32_t mjp_x) {
    uint32_t ch0_0[7], ch1_0[7], mj0_0[7], mj1_0[7], b;
    for (b = 0u; b < 7u; b++) {
        ch0_0[b] = ((ch_m  >> b) & 1u) ^ (((ne12  >> b) & 1u) & ((be10  >> b) & 1u));
        ch1_0[b] = ((chp_m >> b) & 1u) ^ (((ne12p >> b) & 1u) & ((be10p >> b) & 1u));
        mj0_0[b] = ((mj_m  >> b) & 1u) ^ (((mj_x  >> b) & 1u) & ((ba6   >> b) & 1u));
        mj1_0[b] = ((mjp_m >> b) & 1u) ^ (((mjp_x >> b) & 1u) & ((ba6p  >> b) & 1u));
    }
    uint32_t ef1[2], c1_1[2], c2_1[2], c3_1[2], bw_1[2][4];
    uint32_t d0, d2, e, nc1, nc2, nc3, nb0, nb1, nb2, nb3;
    for (d0 = 0u; d0 < 2u; d0++) {
        f13_step_bit_(0u, d0, 1u, 0u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,
                      ch0_0,ch1_0,mj0_0,mj1_0, 0u,0u,0u,0u,0u,0u,0u,
                      &e, &nc1,&nc2,&nc3, &nb0,&nb1,&nb2,&nb3);
        ef1[d0] = e;
        f13_step_bit_(1u, 0u, (d0 == 0u), 0u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,
                      ch0_0,ch1_0,mj0_0,mj1_0, nc1,nc2,nc3, nb0,nb1,nb2,nb3,
                      &e, &c1_1[d0],&c2_1[d0],&c3_1[d0],
                      &bw_1[d0][0],&bw_1[d0][1],&bw_1[d0][2],&bw_1[d0][3]);
        ef1[d0] |= e;
    }
    uint32_t ef2[4], c1_2[4], c2_2[4], c3_2[4], bw_2[4][4];
    for (d0 = 0u; d0 < 2u; d0++) {
        for (d2 = 0u; d2 < 2u; d2++) {
            uint32_t idx = (d0 << 1u) | d2;
            f13_step_bit_(2u, d2, (d0 == 0u), 0u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,
                          ch0_0,ch1_0,mj0_0,mj1_0, c1_1[d0],c2_1[d0],c3_1[d0],
                          bw_1[d0][0],bw_1[d0][1],bw_1[d0][2],bw_1[d0][3],
                          &e, &c1_2[idx],&c2_2[idx],&c3_2[idx],
                          &bw_2[idx][0],&bw_2[idx][1],&bw_2[idx][2],&bw_2[idx][3]);
            ef2[idx] = ef1[d0] | e;
        }
    }
    uint32_t mask = 0u;
    #define F13_LEAF(CI, DV) do {         uint32_t _d0 = (DV) & 1u, _d2 = ((DV) >> 2u) & 1u, _d3 = ((DV) >> 3u) & 1u;         uint32_t _p2 = (_d0 << 1u) | _d2;         uint32_t _ef = ef2[_p2], _bz = (_d0 == 0u && _d2 == 0u);         uint32_t _c1 = c1_2[_p2], _c2 = c2_2[_p2], _c3 = c3_2[_p2];         uint32_t _bw0 = bw_2[_p2][0], _bw1 = bw_2[_p2][1], _bw2 = bw_2[_p2][2], _bw3 = bw_2[_p2][3];         f13_step_bit_(3u, _d3, _bz, 0u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,                       ch0_0,ch1_0,mj0_0,mj1_0, _c1,_c2,_c3, _bw0,_bw1,_bw2,_bw3,                       &e, &nc1,&nc2,&nc3, &nb0,&nb1,&nb2,&nb3);         _ef |= e; _bz = (_bz && _d3 == 0u);         f13_step_bit_(4u, 0u, _bz, 0u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,                       ch0_0,ch1_0,mj0_0,mj1_0, nc1,nc2,nc3, nb0,nb1,nb2,nb3,                       &e, &_c1,&_c2,&_c3, &_bw0,&_bw1,&_bw2,&_bw3);         _ef |= e;         f13_step_bit_(5u, 0u, _bz, 0u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,                       ch0_0,ch1_0,mj0_0,mj1_0, _c1,_c2,_c3, _bw0,_bw1,_bw2,_bw3,                       &e, &nc1,&nc2,&nc3, &nb0,&nb1,&nb2,&nb3);         _ef |= e;         f13_step_bit_(6u, 0u, _bz, 1u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,                       ch0_0,ch1_0,mj0_0,mj1_0, nc1,nc2,nc3, nb0,nb1,nb2,nb3,                       &e, &_c1,&_c2,&_c3, &_bw0,&_bw1,&_bw2,&_bw3);         _ef |= e;         mask |= (_ef ^ 1u) << (CI);     } while (0)
    F13_LEAF(4u, 0u);  F13_LEAF(5u, 1u);  F13_LEAF(6u, 4u);  F13_LEAF(7u, 5u);
    F13_LEAF(0u, 8u);  F13_LEAF(1u, 9u);  F13_LEAF(2u, 12u); F13_LEAF(3u, 13u);
    #undef F13_LEAF
    return mask;
}

/* D6: narrowed W-bit delta (used at W=11 for u16 early filter and W=18 for mid18) */
static inline uint32_t f13_delta_W(uint32_t w_lo, uint32_t W, uint32_t mW,
                                   uint32_t c13_W, uint32_t c13p_W, uint32_t cmk_W, uint32_t cmkp_W,
                                   uint32_t e12, uint32_t e12p, uint32_t e11_W, uint32_t e11p_W,
                                   uint32_t a8, uint32_t a8p, uint32_t a7_W, uint32_t a7p_W) {
    uint32_t w_p   = (w_lo + DW13_CONST) & mW;
    uint32_t e10m  = bool_subW(c13_W, w_lo, W);
    uint32_t e10pm = bool_subW(c13p_W, w_p, W);
    uint32_t a6m   = bool_subW(cmk_W, w_lo, W);
    uint32_t a6pm  = bool_subW(cmkp_W, w_p, W);
    uint32_t ch0m  = ch32(e12, e11_W, e10m) & mW;
    uint32_t ch1m  = ch32(e12p, e11p_W, e10pm) & mW;
    uint32_t mj0m  = maj32(a8, a7_W, a6m) & mW;
    uint32_t mj1m  = maj32(a8p, a7p_W, a6pm) & mW;
    return bool_subW(bool_addW(ch1m, mj0m, W), bool_addW(ch0m, mj1m, W), W);
}

/* Compile-time literal coset closure (zero runtime indexed F13_T[c][tt] ROM read!) */
static inline void phase1_close_f13_coset(uint32_t is_m2, uint32_t dw15, uint32_t w15, uint32_t w14, uint32_t br,
                                   uint32_t t0, uint32_t t1, uint32_t t2, uint32_t is_hi,
                                   uint32_t e12, uint32_t e12p,
                                   uint32_t a8, uint32_t a8p, uint32_t d14, uint32_t *abort_hit) {
    if (g_p1.c_f13_mid18 >= P1_CAP_F13_MID18) { g_p1.abort_f13 = 1u; *abort_hit = 1u; return; }
    g_p1.c_f13_mid18++;
    if (g_p1.c_f13_mid18 >= P1_CAP_F13_MID18) { g_p1.abort_f13 = 1u; }

    /* D6: narrowed u16 lo11 pre-filter (7/8 of lo7-pass cosets exit before 32b setup!) */
    uint32_t dw0 = is_hi ? DW12_TWIN_E03 : DW12_REF;
    uint32_t dw1 = is_hi ? DW12_TWIN_DFB : DW12_TWIN_E05;
    uint32_t m11 = 0x7ffu;
    uint32_t ch14_11  = (g_p1.CH14_0  ^ (g_p1.NE14  & e12))  & m11;
    uint32_t ch14p_11 = (g_p1.CH14p_0 ^ (g_p1.NE14p & e12p)) & m11;
    uint32_t e11_11  = bool_subW(bool_subW(g_p1.C14 & m11, ch14_11, 11u), w14 & m11, 11u);
    uint32_t e11p_11 = bool_subW(bool_subW(g_p1.C14p & m11, ch14p_11, 11u),
                                 bool_addW(w14 & m11, d14 & m11, 11u), 11u);
    uint32_t c13_11  = bool_subW(g_p1.C13_base & m11,  ch32(g_p1.E13  & m11, e12  & m11, e11_11)  & m11, 11u);
    uint32_t c13p_11 = bool_subW(g_p1.C13p_base & m11, ch32(g_p1.E13p & m11, e12p & m11, e11p_11) & m11, 11u);
    uint32_t t1_10_11  = bool_subW(g_p1.A11 & m11,  bool_addW(S0(g_p1.A10)  & m11, maj32(g_p1.A10  & m11, g_p1.A9  & m11, a8  & m11) & m11, 11u), 11u);
    uint32_t t1_10p_11 = bool_subW(g_p1.A11p & m11, bool_addW(S0(g_p1.A10p) & m11, maj32(g_p1.A10p & m11, g_p1.A9p & m11, a8p & m11) & m11, 11u), 11u);
    uint32_t a7_11  = bool_subW(e11_11,  t1_10_11,  11u);
    uint32_t a7p_11 = bool_subW(e11p_11, t1_10p_11, 11u);
    uint32_t ka6_11  = bool_subW(g_p1.A10 & m11,  bool_addW(S0(g_p1.A9)  & m11, maj32(g_p1.A9  & m11, a8  & m11, a7_11)  & m11, 11u), 11u);
    uint32_t ka6p_11 = bool_subW(g_p1.A10p & m11, bool_addW(S0(g_p1.A9p) & m11, maj32(g_p1.A9p & m11, a8p & m11, a7p_11) & m11, 11u), 11u);
    uint32_t cmk_11  = bool_subW(c13_11,  ka6_11,  11u);
    uint32_t cmkp_11 = bool_subW(c13p_11, ka6p_11, 11u);
    /* DW12_REF & 0x7ffu == 0u! True 11-bit dck_11. */
    uint32_t dck_11  = bool_addW(
        bool_subW(bool_subW(g_p1.T1_12p & m11, S1(e12p) & m11, 11u),
                  bool_subW(g_p1.T1_12  & m11, S1(e12)  & m11, 11u), 11u),
        bool_subW(bool_subW(S0(a8p) & m11, g_p1.A9p & m11, 11u),
                  bool_subW(S0(a8)  & m11, g_p1.A9  & m11, 11u), 11u), 11u);
    uint32_t dck11_0 = bool_addW(dck_11, (0u - (dw0 - DW12_REF)) & m11, 11u);
    uint32_t dck11_1 = bool_addW(dck_11, (0u - (dw1 - DW12_REF)) & m11, 11u);
    /* All tt in 0..2 share identical low 17 bits; dw0 and dw1 share low 11 bits (0x000)! */
    uint32_t g1_mask = 0u;
    uint32_t del11_0 = f13_delta_W(t0 & m11, 11u, m11, c13_11, c13p_11, cmk_11, cmkp_11,
                                   e12, e12p, e11_11, e11p_11, a8, a8p, a7_11, a7p_11);
    uint32_t del11_1 = f13_delta_W((t0 ^ F13_G1) & m11, 11u, m11, c13_11, c13p_11, cmk_11, cmkp_11,
                                   e12, e12p, e11_11, e11p_11, a8, a8p, a7_11, a7p_11);
    if (del11_0 == dck11_0 || del11_0 == dck11_1) { g1_mask |= 1u; }
    if (del11_1 == dck11_0 || del11_1 == dck11_1) { g1_mask |= 2u; }
    if (!g1_mask) { return; }
    if (g_p1.c_f13_lo11_pass >= P1_CAP_F13_LO11_PASS) { g_p1.abort_f13 = 1u; *abort_hit = 1u; return; }
    g_p1.c_f13_lo11_pass++;
    if (g_p1.c_f13_lo11_pass >= P1_CAP_F13_LO11_PASS) { g_p1.abort_f13 = 1u; }

    /* Full 32b setup + deferred ch14/d5..c2_tgt + 18b F13_G2 (runs only on the 1/8 lo11-pass cosets!) */
    uint32_t ch14   = g_p1.CH14_0  ^ (g_p1.NE14  & e12);
    uint32_t ch14p  = g_p1.CH14p_0 ^ (g_p1.NE14p & e12p);
    uint32_t d5     = 0u - d14;
    uint32_t ds1_15 = s1(w15 + dw15) - s1(w15);
    uint32_t d10    = 0x80000000u - ds1_15;
    uint32_t ds1_14 = s1(w14 + d14) - s1(w14);
    uint32_t d9     = DW16_CONST - ds1_14;
    uint32_t c2_tgt = ds1_14 - DW16_CONST;
    uint32_t e11  = g_p1.C14  - ch14  - w14;
    uint32_t e11p = g_p1.C14p - ch14p - (w14 + d14);
    uint32_t c13  = g_p1.C13_base  - ch32(g_p1.E13,  e12,  e11);
    uint32_t c13p = g_p1.C13p_base - ch32(g_p1.E13p, e12p, e11p);
    uint32_t t1_10  = g_p1.A11  - (S0(g_p1.A10)  + maj32(g_p1.A10,  g_p1.A9,  a8));
    uint32_t t1_10p = g_p1.A11p - (S0(g_p1.A10p) + maj32(g_p1.A10p, g_p1.A9p, a8p));
    uint32_t a7   = e11  - t1_10;
    uint32_t a7p  = e11p - t1_10p;
    uint32_t t2_9  = S0(g_p1.A9)  + maj32(g_p1.A9,  a8,  a7);
    uint32_t t2_9p = S0(g_p1.A9p) + maj32(g_p1.A9p, a8p, a7p);
    uint32_t ka6 = g_p1.A10 - t2_9, ka6p = g_p1.A10p - t2_9p;
    uint32_t dC12_ref = (g_p1.T1_12p - S1(e12p)) - (g_p1.T1_12 - S1(e12)) - DW12_REF;
    uint32_t dK8 = (S0(a8p) - g_p1.A9p) - (S0(a8) - g_p1.A9);
    uint32_t dck_18 = (dC12_ref + dK8) & 0x3ffffu;
    uint32_t c13_18 = c13 & 0x3ffffu, c13p_18 = c13p & 0x3ffffu;
    uint32_t cmk_18 = (c13 - ka6) & 0x3ffffu, cmkp_18 = (c13p - ka6p) & 0x3ffffu;
    uint32_t e11_18 = e11 & 0x3ffffu, e11p_18 = e11p & 0x3ffffu;
    uint32_t a7_18 = a7 & 0x3ffffu, a7p_18 = a7p & 0x3ffffu;
    uint32_t dck_dw0 = bool_addW(dck_18, (0u - (dw0 - DW12_REF)) & 0x3ffffu, 18u);
    uint32_t dck_dw1 = bool_addW(dck_18, (0u - (dw1 - DW12_REF)) & 0x3ffffu, 18u);
    uint32_t ts[3] = {t0, t1, t2};
    int tt, g1, di;
    for (tt = 0; tt < 3; tt++) {
        int nd = (tt == 1) ? 2 : 1;
        for (g1 = 0; g1 < 2; g1++) {
            if (!((g1_mask >> g1) & 1u)) { continue; }
            uint32_t w_lo = ts[tt] ^ (g1 ? F13_G1 : 0u);
            uint32_t del18 = f13_delta_W(w_lo & 0x3ffffu, 18u, 0x3ffffu, c13_18, c13p_18, cmk_18, cmkp_18,
                                         e12, e12p, e11_18, e11p_18, a8, a8p, a7_18, a7p_18);
            for (di = 0; di < nd; di++) {
                uint32_t dw12 = (tt == 0) ? (is_hi ? dw0 : dw1) : (tt == 2) ? (is_hi ? dw1 : dw0) : (di ? dw1 : dw0);
                uint32_t tgt18 = (dw12 == dw0) ? dck_dw0 : dck_dw1;
                if (del18 != tgt18) { continue; }
                if (phase1_close_w13_cand(is_m2, dw15, w15, w14, br, w_lo, dw12, d5, ds1_15, d10, d9, c2_tgt,
                                          c13, c13p, ka6, ka6p, t1_10, t1_10p, t2_9, t2_9p,
                                          a8, a8p, a7, a7p, e12, e12p, e11, e11p, dC12_ref, dK8)) { *abort_hit = 1u; return; }
                if (phase1_close_w13_cand(is_m2, dw15, w15, w14, br, w_lo ^ F13_G2, dw12, d5, ds1_15, d10, d9, c2_tgt,
                                          c13, c13p, ka6, ka6p, t1_10, t1_10p, t2_9, t2_9p,
                                          a8, a8p, a7, a7p, e12, e12p, e11, e11p, dC12_ref, dK8)) { *abort_hit = 1u; return; }
            }
        }
    }
}

static inline void phase1_close_eq14_hit(uint32_t is_m2, uint32_t w15, uint32_t w14, uint32_t br) {
    if (g_p1.abort_f13) { return; }
    uint32_t db  = ((br & 1u) << 21u) | (((br >> 1u) & 1u) << 25u);
    uint32_t d14 = DW14_B0 + db;
    uint32_t e12  = g_p1.C15  - w15;
    uint32_t dw15 = DW15_M6 | ((0u - is_m2) & DW15_M2_XOR_MASK);
    uint32_t e12p = g_p1.C15p - (w15 + dw15);
    /* D4: 7-bit ch14_7/ch14p_7 for lo7 preamble; full 32b deferred until lo7 pass! */
    uint32_t ch14_7  = (g_p1.CH14_0  ^ (g_p1.NE14  & e12))  & 127u;
    uint32_t ch14p_7 = (g_p1.CH14p_0 ^ (g_p1.NE14p & e12p)) & 127u;

    uint32_t e11_7  = bool_subW(bool_subW(g_p1.C14 & 127u, ch14_7, 7u), w14 & 127u, 7u);
    uint32_t e11p_7 = bool_subW(bool_subW(g_p1.C14p & 127u, ch14p_7, 7u),
                                bool_addW(w14 & 127u, d14 & 127u, 7u), 7u);
    uint32_t ch13_7  = (e11_7  ^ (g_p1.E13  & (e12  ^ e11_7)))  & 127u;
    uint32_t ch13p_7 = (e11p_7 ^ (g_p1.E13p & (e12p ^ e11p_7))) & 127u;
    uint32_t c13_7  = bool_subW(g_p1.C13_base & 127u, ch13_7, 7u);
    uint32_t c13p_7 = bool_subW(g_p1.C13p_base & 127u, ch13p_7, 7u);
    uint32_t a8     = e12  - g_p1.T1_11;
    uint32_t a8p    = e12p - g_p1.T1_11p;
    uint32_t mj10_7  = (g_p1.MJ10_0  ^ (g_p1.MJ10_X  & a8))  & 127u;
    uint32_t mj10p_7 = (g_p1.MJ10p_0 ^ (g_p1.MJ10p_X & a8p)) & 127u;
    uint32_t a7_7   = bool_addW(bool_addW(e11_7, g_p1.K10 & 127u, 7u), mj10_7, 7u);
    uint32_t a7p_7  = bool_addW(bool_addW(e11p_7, g_p1.K10p & 127u, 7u), mj10p_7, 7u);
    uint32_t mj9_7  = ((a8 & 127u) ^ ((g_p1.A9 ^ a8) & (a7_7 ^ a8))) & 127u;
    uint32_t mj9p_7 = ((a8p & 127u) ^ ((g_p1.A9p ^ a8p) & (a7p_7 ^ a8p))) & 127u;
    uint32_t ka6_7  = bool_subW(g_p1.KA6_K7, mj9_7, 7u);
    uint32_t ka6p_7 = bool_subW(g_p1.KA6p_K7, mj9p_7, 7u);
    uint32_t dck_7  = bool_addW(bool_subW(bool_addW(g_p1.OUT_K7, S1(e12) & 127u, 7u), S1(e12p) & 127u, 7u),
                                bool_subW(S0(a8p) & 127u, S0(a8) & 127u, 7u), 7u);
    uint32_t cmk_7  = bool_subW(c13_7, ka6_7, 7u);
    uint32_t cmkp_7 = bool_subW(c13p_7, ka6p_7, 7u);
    uint32_t be10   = bool_subW(c13_7, 0x70u, 7u);
    uint32_t be10p  = bool_subW(c13p_7, 0x12u, 7u);
    uint32_t ba6    = bool_subW(cmk_7, 0x70u, 7u);
    uint32_t ba6p   = bool_subW(cmkp_7, 0x12u, 7u);
    uint32_t e12_7 = e12 & 127u, e12p_7 = e12p & 127u, a8_7 = a8 & 127u, a8p_7 = a8p & 127u;
    uint32_t ch_m = e12_7 & e11_7, ne12 = (~e12_7) & 127u;
    uint32_t chp_m = e12p_7 & e11p_7, ne12p = (~e12p_7) & 127u;
    uint32_t mj_m = a8_7 & a7_7, mj_x = a8_7 ^ a7_7;
    uint32_t mjp_m = a8p_7 & a7p_7, mjp_x = a8p_7 ^ a7p_7;

    uint32_t lo7_mask = f13_8cos_prefix_dag_opt(dck_7, be10, be10p, ba6, ba6p,
                                                ch_m, ne12, chp_m, ne12p, mj_m, mj_x, mjp_m, mjp_x);
    if (!lo7_mask) { return; }
    uint32_t abort_hit = 0u;
            if ((lo7_mask >> 0u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0x8f387c78u, 0x8f3a7c78u, 0x8fbc7c78u, 0u, e12, e12p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 1u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0x8f3a7479u, 0x8f387479u, 0x8fbe7479u, 0u, e12, e12p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 2u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0xcfb87e7cu, 0xcfba7e7cu, 0xcf3c7e7cu, 0u, e12, e12p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 3u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0xcfba767du, 0xcfb8767du, 0xcf3e767du, 0u, e12, e12p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 4u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0x0f3a7870u, 0x0fbc7870u, 0x0fbe7870u, 1u, e12, e12p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 5u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0x0f387071u, 0x0fbe7071u, 0x0fbc7071u, 1u, e12, e12p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 6u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0x4fba7a74u, 0x4f3c7a74u, 0x4f3e7a74u, 1u, e12, e12p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 7u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0x4fb87275u, 0x4f3e7275u, 0x4f3c7275u, 1u, e12, e12p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
}

/* ===================== Phase-1 Straight-Line s12_pre_b15 / s12_car_p1 ==== */
/* Pair-Diff + lazy s=1 out[1] + disjoint-XOR nce12/nce12p/nca8/nca8p + sub3_noch14 + add4_opt + ceq16_opt */
typedef struct {
    uint32_t e12, e12p, w15pb, a8, a8p;
    uint32_t q12, q12p, q8, q8p;
    uint32_t p14, p14p, km10s, km10ps;
    uint32_t ch13_0, ch13p0, mj9_0, mj9x, mj9p0, mj9px;
} s12_b15_t;

/* Deferred next-level carries reusing q12/q12p/q8/q8p (at most 1 call per s0/s1/single -> <= 1,760):
 *   pair (b15=0 or 1): 8 g (c15p_z=1) / 11 g (c15p_z=0)
 *   single:           12 g (c15p_z=1) / 16 g (c15p_z=0) */
static inline void s12_nc_s0(uint32_t B, uint32_t c15p_z, uint32_t dw15b,
                             uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                             const s12_b15_t *s,
                             uint32_t *nce12, uint32_t *ncw15p, uint32_t *nce12p,
                             uint32_t *nca8, uint32_t *nca8p) {
    uint32_t c15b = (g_p1.C15 >> B) & 1u, c15pb = (g_p1.C15p >> B) & 1u;
    uint32_t t11b = (g_p1.T1_11 >> B) & 1u, t11pb = (g_p1.T1_11p >> B) & 1u;
    *ncw15p = (c15p_z || !dw15b) ? 0u : cw15p; /* 0 g compile-time const! */
    *nce12  = (c15b ^ 1u) & ce12;
    *nce12p = c15p_z ? ((c15pb ^ 1u) & ce12p) : ((s->w15pb & ce12p) | ((c15pb ^ 1u) & s->q12p));
    *nca8   = (t11b & ca8) | ((s->e12 ^ 1u) & s->q8);
    *nca8p  = (t11pb & ca8p) | ((s->e12p ^ 1u) & s->q8p);
}
static inline void s12_nc_s1(uint32_t B, uint32_t c15p_z, uint32_t dw15b,
                             uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                             const s12_b15_t *s,
                             uint32_t *nce12, uint32_t *ncw15p, uint32_t *nce12p,
                             uint32_t *nca8, uint32_t *nca8p) {
    uint32_t c15b = (g_p1.C15 >> B) & 1u, c15pb = (g_p1.C15p >> B) & 1u;
    uint32_t t11b = (g_p1.T1_11 >> B) & 1u, t11pb = (g_p1.T1_11p >> B) & 1u;
    *ncw15p = c15p_z ? 0u : (dw15b ? 1u : cw15p); /* 0 g compile-time const! */
    *nce12  = (c15b ^ 1u) | ce12;
    *nce12p = c15p_z ? ((c15pb ^ 1u) | ce12p) : ((s->w15pb & ce12p) | ((c15pb ^ 1u) & s->q12p));
    *nca8   = (t11b & ca8) | ((s->e12 ^ 1u) & s->q8);
    *nca8p  = (t11pb & ca8p) | ((s->e12p ^ 1u) & s->q8p);
}
static inline void s12_nc_sng(uint32_t B, uint32_t c15p_z, uint32_t dw15b, uint32_t b15,
                              uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                              const s12_b15_t *s,
                              uint32_t *nce12, uint32_t *ncw15p, uint32_t *nce12p,
                              uint32_t *nca8, uint32_t *nca8p) {
    uint32_t c15b = (g_p1.C15 >> B) & 1u, c15pb = (g_p1.C15p >> B) & 1u;
    uint32_t t11b = (g_p1.T1_11 >> B) & 1u, t11pb = (g_p1.T1_11p >> B) & 1u;
    *ncw15p = c15p_z ? 0u : (dw15b ? (b15 | cw15p) : (b15 & cw15p)); /* 1 g const dw15b; 0 g when b15 const! */
    *nce12  = (b15 == 1u) ? ((c15b ^ 1u) | ce12) : ((b15 == 0u) ? ((c15b ^ 1u) & ce12) : ((b15 & ce12) | ((c15b ^ 1u) & s->q12)));
    *nce12p = (s->w15pb & ce12p) | ((c15pb ^ 1u) & s->q12p);
    *nca8   = (t11b & ca8) | ((s->e12 ^ 1u) & s->q8);
    *nca8p  = (t11pb & ca8p) | ((s->e12p ^ 1u) & s->q8p);
}

static inline void s12_pre_b15_s0(uint32_t B, uint32_t c15p_z, uint32_t dw15b,
                                  uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                                  s12_b15_t *o) {
    uint32_t c15b = (g_p1.C15 >> B) & 1u, c15pb = (g_p1.C15p >> B) & 1u;
    uint32_t t11b = (g_p1.T1_11 >> B) & 1u, t11pb = (g_p1.T1_11p >> B) & 1u;
    uint32_t ne14b = (g_p1.NE14 >> B) & 1u, ne14pb = (g_p1.NE14p >> B) & 1u;
    uint32_t e13b = (g_p1.E13 >> B) & 1u, e13pb = (g_p1.E13p >> B) & 1u;
    uint32_t mj10_x = (g_p1.MJ10_X >> B) & 1u, mj10px = (g_p1.MJ10p_X >> B) & 1u;
    uint32_t a9b = (g_p1.A9 >> B) & 1u, a9pb = (g_p1.A9p >> B) & 1u;
    uint32_t p14_0 = (g_p1.P14_0 >> B) & 1u, p14p_0 = (g_p1.P14p_0 >> B) & 1u;
    uint32_t km10_0 = (g_p1.KM10_0 >> B) & 1u, km10p_0 = (g_p1.KM10p_0 >> B) & 1u;

    uint32_t w15p0 = c15p_z ? 0u : (dw15b ^ cw15p);
    o->w15pb = w15p0;
    o->q12   = ce12;
    o->q12p  = w15p0 ^ ce12p;
    o->q8    = t11b ^ ca8;
    o->q8p   = t11pb ^ ca8p;
    o->e12   = c15b ^ ce12;
    o->e12p  = c15pb ^ o->q12p;
    o->a8    = o->e12 ^ o->q8;
    o->a8p   = o->e12p ^ o->q8p;
    o->p14   = p14_0 ^ (ne14b & o->e12);
    o->p14p  = p14p_0 ^ (ne14pb & o->e12p);
    o->km10s = km10_0 ^ (mj10_x & o->a8);
    o->km10ps= km10p_0 ^ (mj10px & o->a8p);
    o->ch13_0 = e13b & o->e12;
    o->ch13p0 = e13pb & o->e12p;
    o->mj9_0  = a9b & o->a8;
    o->mj9p0  = a9pb & o->a8p;
    o->mj9x   = a9b ^ o->a8;
    o->mj9px  = a9pb ^ o->a8p;
}

static inline void s12_pre_b15_single(uint32_t B, uint32_t c15p_z, uint32_t dw15b, uint32_t b15,
                                      uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                                      s12_b15_t *o) {
    uint32_t c15b = (g_p1.C15 >> B) & 1u, c15pb = (g_p1.C15p >> B) & 1u;
    uint32_t t11b = (g_p1.T1_11 >> B) & 1u, t11pb = (g_p1.T1_11p >> B) & 1u;
    uint32_t ne14b = (g_p1.NE14 >> B) & 1u, ne14pb = (g_p1.NE14p >> B) & 1u;
    uint32_t e13b = (g_p1.E13 >> B) & 1u, e13pb = (g_p1.E13p >> B) & 1u;
    uint32_t mj10_x = (g_p1.MJ10_X >> B) & 1u, mj10px = (g_p1.MJ10p_X >> B) & 1u;
    uint32_t a9b = (g_p1.A9 >> B) & 1u, a9pb = (g_p1.A9p >> B) & 1u;
    uint32_t p14_0 = (g_p1.P14_0 >> B) & 1u, p14p_0 = (g_p1.P14p_0 >> B) & 1u;
    uint32_t km10_0 = (g_p1.KM10_0 >> B) & 1u, km10p_0 = (g_p1.KM10p_0 >> B) & 1u;

    o->w15pb = c15p_z ? b15 : (b15 ^ dw15b ^ cw15p);
    o->q12   = b15 ^ ce12;
    o->q12p  = o->w15pb ^ ce12p;
    o->q8    = t11b ^ ca8;
    o->q8p   = t11pb ^ ca8p;
    o->e12   = c15b ^ o->q12;
    o->e12p  = c15pb ^ o->q12p;
    o->a8    = o->e12 ^ o->q8;
    o->a8p   = o->e12p ^ o->q8p;
    o->p14   = p14_0 ^ (ne14b & o->e12);
    o->p14p  = p14p_0 ^ (ne14pb & o->e12p);
    o->km10s = km10_0 ^ (mj10_x & o->a8);
    o->km10ps= km10p_0 ^ (mj10px & o->a8p);
    o->ch13_0 = e13b & o->e12; o->ch13p0 = e13pb & o->e12p;
    o->mj9_0  = a9b & o->a8; o->mj9x = a9b ^ o->a8;
    o->mj9p0  = a9pb & o->a8p; o->mj9px = a9pb ^ o->a8p;
}

/* Algebraic s0->s1 flip helper (17 g exact incl. p1/s1v/p2, zero extra gates in diff_s):
 *   d1 = a7_0 ^ (DA7 & ~s0.mj9x), d2 = a7p_0 ^ (DA7P & ~s0.mj9px) computed inside diff_s!
 *   For b14=0: ch13_1 = ch13_0^DCH13, mj9_1 = mj9_0^A9^d1; for b14=1: mj9_1 = mj9_0^(~A9)^d1. */
static inline void s12_fill_b15_s1_flip(uint32_t B, uint32_t b14_is1, const s12_b15_t *s0,
                                        uint32_t e11_s0, uint32_t e11p_s0, uint32_t a7_s0, uint32_t a7p_s0,
                                        uint32_t ch13_s0, uint32_t ch13p_s0, uint32_t mj9_s0, uint32_t mj9p_s0,
                                        uint32_t d1, uint32_t d2, uint32_t dcb,
                                        s12_b15_t *s1,
                                        uint32_t *e11_o, uint32_t *e11p_o, uint32_t *a7_o, uint32_t *a7p_o,
                                        uint32_t *ch13_o, uint32_t *ch13p_o, uint32_t *mj9_o, uint32_t *mj9p_o,
                                        uint32_t *p1_o, uint32_t *s1v_o, uint32_t *p2_o) {
    uint32_t ne14b = (g_p1.NE14 >> B) & 1u, ne14pb = (g_p1.NE14p >> B) & 1u;
    uint32_t mj10_x = (g_p1.MJ10_X >> B) & 1u, mj10px = (g_p1.MJ10p_X >> B) & 1u;
    uint32_t da7 = (g_p1.DA7 >> B) & 1u, da7p = (g_p1.DA7P >> B) & 1u;
    uint32_t dch13 = (g_p1.DCH13 >> B) & 1u, dch13p = (g_p1.DCH13p >> B) & 1u;
    uint32_t a9b = ((g_p1.A9 >> B) & 1u) ^ b14_is1, a9pb = ((g_p1.A9p >> B) & 1u) ^ b14_is1;
    s1->e12 = s0->e12 ^ 1u; s1->e12p = s0->e12p ^ 1u; s1->w15pb = s0->w15pb ^ 1u;
    s1->q12 = s0->q12 ^ 1u; s1->q12p = s0->q12p ^ 1u; s1->q8 = s0->q8; s1->q8p = s0->q8p;
    s1->a8 = s0->a8 ^ 1u; s1->a8p = s0->a8p ^ 1u;
    s1->mj9x = s0->mj9x ^ 1u; s1->mj9px = s0->mj9px ^ 1u;
    s1->p14 = s0->p14 ^ ne14b; s1->p14p = s0->p14p ^ ne14pb;
    s1->km10s = s0->km10s ^ mj10_x; s1->km10ps = s0->km10ps ^ mj10px;
    *e11_o = e11_s0 ^ ne14b; *e11p_o = e11p_s0 ^ ne14pb;
    *a7_o  = a7_s0  ^ da7;   *a7p_o  = a7p_s0  ^ da7p;
    *ch13_o = ch13_s0 ^ dch13; *ch13p_o = ch13p_s0 ^ dch13p;
    *mj9_o  = mj9_s0  ^ a9b  ^ d1; *mj9p_o = mj9p_s0 ^ a9pb ^ d2;
    *p1_o = dcb ^ *ch13_o; *s1v_o = *p1_o ^ *mj9p_o; *p2_o = *ch13p_o ^ *mj9_o;
}
/* B=30 (hpf=17) LSB-only carry helper (31 g exact: 1+3+6+6+6+9; B=31 reads only bit 0 of all 6 carries!). */
static inline uint32_t s12_add4_lsb(uint32_t e, uint32_t k, uint32_t kms, uint32_t ca, uint32_t a7) {
    uint32_t ca0 = ca & 1u, ca1 = (ca >> 1u) & 1u;
    uint32_t t0 = (e ^ 1u) & kms;
    uint32_t t1 = k | kms;
    uint32_t t2 = ca0 & (a7 ^ 1u);
    uint32_t t3 = t0 ^ t1;
    uint32_t t4 = ca1 ^ t2;
    return t3 ^ t4;
}
static inline void s12_car_p1_c1_lsb(uint32_t B, uint32_t dw14b,
                                     const s12_b15_t *s, uint32_t e11b0, uint32_t e11pb0, uint32_t a7b0, uint32_t a7pb0,
                                     uint32_t ch13_1, uint32_t ch13p1, uint32_t mj9_1, uint32_t mj9p1,
                                     uint32_t p1, uint32_t s1v, uint32_t p2,
                                     uint32_t dcb, uint32_t t_dw, uint32_t cw14p,
                                     uint32_t be11, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u,
                                     uint32_t *nbe11, uint32_t *ncw14p, uint32_t *nbe11p,
                                     uint32_t *nca7, uint32_t *nca7p, uint32_t *nceq_u) {
    uint32_t c14b = (g_p1.C14 >> B) & 1u, c14pb = (g_p1.C14p >> B) & 1u;
    uint32_t k10b = (g_p1.K10 >> B) & 1u, k10pb = (g_p1.K10p >> B) & 1u;
    uint32_t bp0 = be11p & 1u, bp1 = (be11p >> 1u) & 1u;
    uint32_t u0 = ceq_u & 1u, u1 = (ceq_u >> 1u) & 1u;
    uint32_t g0 = t_dw & (bp0 ^ 1u), g1 = c14pb ^ t_dw, g2 = g1 ^ bp0;
    uint32_t g3 = s->p14p & g2, g4 = g0 ^ g3;
    uint32_t c1 = (dcb & ch13_1) | (p1 & mj9p1);
    uint32_t c2 = ((ch13p1 ^ 1u) & (mj9_1 ^ 1u)) | (p2 & u0);
    *ncw14p = dw14b | cw14p;
    *nbe11  = (((be11 >> 1u) & 1u) ^ (s->p14 & (c14b ^ (be11 & 1u)))) ^ 1u;
    *nbe11p = (g4 ^ bp1) ^ 1u;
    *nca7   = s12_add4_lsb(e11b0 ^ 1u, k10b, s->km10s, ca7, a7b0 ^ 1u);
    *nca7p  = s12_add4_lsb(e11pb0 ^ 1u, k10pb, s->km10ps, ca7p, a7pb0 ^ 1u);
    *nceq_u = s1v ^ u1 ^ c1 ^ c2;
}
/* Purely branchless Wave-25 Kissat-optimal carry updates (44/44/62 const, 64 runtime dw14b MAJ) */
static inline void s12_car_p1_c0(uint32_t B, uint32_t c14p_z, uint32_t dw14b,
                                 const s12_b15_t *s, uint32_t e11b0, uint32_t e11pb0, uint32_t a7b0, uint32_t a7pb0,
                                 uint32_t ch13_0, uint32_t ch13p0, uint32_t mj9_0, uint32_t mj9p0,
                                 uint32_t p1, uint32_t s1v, uint32_t p2,
                                 uint32_t dcb, uint32_t t_dw, uint32_t cw14p,
                                 uint32_t be11, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u,
                                 uint32_t *nbe11, uint32_t *ncw14p, uint32_t *nbe11p,
                                 uint32_t *nca7, uint32_t *nca7p, uint32_t *nceq_u) {
    uint32_t c14b = (g_p1.C14 >> B) & 1u, c14pb = (g_p1.C14p >> B) & 1u;
    uint32_t k10b = (g_p1.K10 >> B) & 1u, k10pb = (g_p1.K10p >> B) & 1u;
    *ncw14p = c14p_z ? 0u : (dw14b & cw14p);
    *nbe11  = s12_sub3_y0_opt(c14b, s->p14, be11);
    *nbe11p = c14p_z ? s12_sub3_y0_opt(c14pb, s->p14p, be11p) : s12_sub3_dyn_opt(c14pb, s->p14p, t_dw, be11p);
    *nca7   = s12_add4_opt(e11b0, k10b, s->km10s, ca7, a7b0);
    *nca7p  = s12_add4_opt(e11pb0, k10pb, s->km10ps, ca7p, a7pb0);
    *nceq_u = s12_ceq16_opt(dcb, ch13_0, mj9p0, ch13p0, mj9_0, p1, s1v, p2, ceq_u);
}
static inline void s12_car_p1_c1(uint32_t B, uint32_t c14p_z, uint32_t dw14b,
                                 const s12_b15_t *s, uint32_t e11b0, uint32_t e11pb0, uint32_t a7b0, uint32_t a7pb0,
                                 uint32_t ch13_1, uint32_t ch13p1, uint32_t mj9_1, uint32_t mj9p1,
                                 uint32_t p1, uint32_t s1v, uint32_t p2,
                                 uint32_t dcb, uint32_t t_dw, uint32_t cw14p,
                                 uint32_t be11, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u,
                                 uint32_t *nbe11, uint32_t *ncw14p, uint32_t *nbe11p,
                                 uint32_t *nca7, uint32_t *nca7p, uint32_t *nceq_u) {
    uint32_t c14b = (g_p1.C14 >> B) & 1u, c14pb = (g_p1.C14p >> B) & 1u;
    uint32_t k10b = (g_p1.K10 >> B) & 1u, k10pb = (g_p1.K10p >> B) & 1u;
    *ncw14p = c14p_z ? 0u : (dw14b | cw14p);
    *nbe11  = s12_sub3_y1_opt(c14b, s->p14, be11);
    *nbe11p = c14p_z ? s12_sub3_y1_opt(c14pb, s->p14p, be11p) : s12_sub3_dyn_opt(c14pb, s->p14p, t_dw ^ 1u, be11p);
    *nca7   = s12_add4_opt(e11b0 ^ 1u, k10b, s->km10s, ca7, a7b0 ^ 1u);
    *nca7p  = s12_add4_opt(e11pb0 ^ 1u, k10pb, s->km10ps, ca7p, a7pb0 ^ 1u);
    *nceq_u = s12_ceq16_opt(dcb, ch13_1, mj9p1, ch13p1, mj9_1, p1, s1v, p2, ceq_u);
}
static inline void s12_car_p1_dyn(uint32_t B, uint32_t c14p_z, uint32_t dw14b, uint32_t b14,
                                  const s12_b15_t *s, uint32_t e11b0, uint32_t e11pb0, uint32_t a7b0, uint32_t a7pb0,
                                  uint32_t ch13pz, uint32_t mj9_z, uint32_t p1_0, uint32_t s1v_0,
                                  uint32_t dcb, uint32_t t_dw, uint32_t cw14p,
                                  uint32_t be11, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u,
                                  uint32_t *nbe11, uint32_t *ncw14p, uint32_t *nbe11p,
                                  uint32_t *nca7, uint32_t *nca7p, uint32_t *nceq_u) {
    (void)cw14p;
    uint32_t c14b = (g_p1.C14 >> B) & 1u, c14pb = (g_p1.C14p >> B) & 1u;
    uint32_t k10b = (g_p1.K10 >> B) & 1u, k10pb = (g_p1.K10p >> B) & 1u;
    uint32_t ne13b = (g_p1.NE13 >> B) & 1u, ne13pb = (g_p1.NE13p >> B) & 1u;
    uint32_t tdw_y = t_dw ^ b14;
    uint32_t e11 = e11b0 ^ b14, a7 = a7b0 ^ b14;
    uint32_t e11p = e11pb0 ^ b14, a7p = a7pb0 ^ b14;
    uint32_t c1, s1v, c2;
    *ncw14p = c14p_z ? 0u : (dw14b ^ (t_dw & (dw14b ^ b14)));
    *nbe11  = s12_sub3_dyn_opt(c14b, s->p14, b14, be11);
    *nbe11p = c14p_z ? s12_sub3_dyn_opt(c14pb, s->p14p, b14, be11p) : s12_sub3_dyn_opt(c14pb, s->p14p, tdw_y, be11p);
    *nca7   = s12_add4_opt(e11, k10b, s->km10s, ca7, a7);
    *nca7p  = s12_add4_opt(e11p, k10pb, s->km10ps, ca7p, a7p);
    s12_c1_dyn_b14_opt(dcb, p1_0, s1v_0, ne13b, s->mj9px, b14, &c1, &s1v);
    c2 = s12_c2_dyn_b14_opt(ch13pz, mj9_z, ne13pb, s->mj9x, ceq_u & 1u, b14);
    *nceq_u = s12_ceq_comb_opt(c1, c2, s1v, (ceq_u >> 1u) & 1u, (ceq_u >> 2u) & 1u);
}

static inline void s12_b32_core(uint32_t is_m2, uint32_t w15, uint32_t w14) {
    if (g_p1.u_eq14 >= P1_BDET_EQ14) { g_p1.abort_w15 = 1u; return; }
    g_p1.u_eq14++;
    uint32_t b1 = ((w14 >> 20u) & 1u) ^ 1u;
    uint32_t b0 = ((w14 >> 24u) & 1u) ^ 1u;
    phase1_close_eq14_hit(is_m2, w15, w14, (b0 << 1u) | b1);
}

static inline void s12_b31_dead_strip(uint32_t is_m2, uint32_t dw15b, uint32_t sv, uint32_t b14f,
                               uint32_t w15, uint32_t w14,
                               uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                               uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    (void)dw15b;
    uint32_t b1_br = ((w14 >> 20u) & 1u) ^ 1u, b0_br = ((w14 >> 24u) & 1u) ^ 1u;
    uint32_t dcb = bool_mux1(b0_br,
        bool_mux1(b1_br, (g_p1.DCONST0 >> 31u) & 1u, (g_p1.DCONST1 >> 31u) & 1u),
        bool_mux1(b1_br, (g_p1.DCONST2 >> 31u) & 1u, (g_p1.DCONST3 >> 31u) & 1u));
    uint32_t dw14b = b0_br; /* DW14B(0..3, 31) = 0,0,1,1 */
    uint32_t t_dw = dw14b ^ cw14p;
    uint32_t c15b = (g_p1.C15 >> 31u) & 1u, c15pb = (g_p1.C15p >> 31u) & 1u;
    uint32_t t11b = (g_p1.T1_11 >> 31u) & 1u, t11pb = (g_p1.T1_11p >> 31u) & 1u;
    uint32_t ne14b = (g_p1.NE14 >> 31u) & 1u, ne14pb = (g_p1.NE14p >> 31u) & 1u;
    uint32_t e13b = (g_p1.E13 >> 31u) & 1u, e13pb = (g_p1.E13p >> 31u) & 1u;
    uint32_t mj10_x = (g_p1.MJ10_X >> 31u) & 1u, mj10px = (g_p1.MJ10p_X >> 31u) & 1u;
    uint32_t a9b = (g_p1.A9 >> 31u) & 1u, a9pb = (g_p1.A9p >> 31u) & 1u;
    uint32_t p14_0 = (g_p1.P14_0 >> 31u) & 1u, p14p_0 = (g_p1.P14p_0 >> 31u) & 1u;
    uint32_t km10_0 = (g_p1.KM10_0 >> 31u) & 1u, km10p_0 = (g_p1.KM10p_0 >> 31u) & 1u;
    uint32_t ne13b = (g_p1.NE13 >> 31u) & 1u, ne13pb = (g_p1.NE13p >> 31u) & 1u;
    uint32_t lin14_b = (g_p1.NE13_DA9_XOR >> 31u) & 1u;
    /* DW15_M6[31]=0, DW15_M2[31]=1 */
    uint32_t w15pb = sv ^ is_m2 ^ cw15p;
    uint32_t e12 = c15b ^ sv ^ ce12, e12p = c15pb ^ w15pb ^ ce12p;
    uint32_t a8 = e12 ^ t11b ^ ca8, a8p = e12p ^ t11pb ^ ca8p;
    uint32_t e11b0 = p14_0 ^ (ne14b & e12) ^ (be11 & 1u);
    uint32_t e11pb0 = p14p_0 ^ (ne14pb & e12p) ^ t_dw ^ (be11p & 1u);
    uint32_t a7b0 = e11b0 ^ km10_0 ^ (mj10_x & a8) ^ (ca7 & 1u);
    uint32_t a7pb0 = e11pb0 ^ km10p_0 ^ (mj10px & a8p) ^ (ca7p & 1u);
    uint32_t ch13_z = (e13b & e12) ^ (ne13b & e11b0), ch13pz = (e13pb & e12p) ^ (ne13pb & e11pb0);
    uint32_t mj9_z = (a9b & a8) ^ ((a9b ^ a8) & a7b0), mj9pz = (a9pb & a8p) ^ ((a9pb ^ a8p) & a7pb0);
    uint32_t parf = dcb ^ ch13_z ^ mj9pz ^ ch13pz ^ mj9_z ^ (ceq_u & 1u) ^ (b14f & (lin14_b ^ a8 ^ a8p));
    if (!parf) { s12_b32_core(is_m2, w15 | (sv << 31u), w14 | (b14f << 31u)); }
}
static inline void s12_m6_b31(uint32_t w15, uint32_t w14,
                       uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                       uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    p1_tick_hsd31();
    uint32_t b0_br = ((w14 >> 24u) & 1u) ^ 1u;
    s12_b31_dead_strip(0u, 0u, ((w15 >> 10u) ^ b0_br) & 1u, (((w14 >> 10u) ^ (w14 >> 27u)) ^ 1u) & 1u,
                       w15, w14, ce12, cw15p, ce12p, ca8, ca8p, be11, cw14p, be11p, ca7, ca7p, ceq_u);
}
static inline void s12_m2_b31(uint32_t w15, uint32_t w14,
                       uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                       uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    p1_tick_hsd31();
    uint32_t b0_br = ((w14 >> 24u) & 1u) ^ 1u;
    s12_b31_dead_strip(1u, 1u, ((w15 >> 10u) ^ b0_br ^ 1u) & 1u, (((w14 >> 10u) ^ (w14 >> 27u)) ^ 1u) & 1u,
                       w15, w14, ce12, cw15p, ce12p, ca8, ca8p, be11, cw14p, be11p, ca7, ca7p, ceq_u);
}

#define DW14B(br, bit) (((((br)==0)?0x7eabbe80u:((br)==1)?0x7ecbbe80u:((br)==2)?0x80abbe80u:0x80cbbe80u) >> (bit)) & 1u)

/* Note: single hoisted abort_w15 check at B=16 (+entry; worst-case 1-outer overshoot 9,163,585 nodes = 0.053 g/out << +1 g/out).
 * B15_FREE==1 uses Pair-Diff b14_chk + lazy s=1 fill gated by p1_tick_s1p!
 * B==31 skips carry outputs (dead-carry strip). */
#define DEF_S12_LVL_M(PFX, DW15C, IS_M2, B, NEXT, B15_FREE, B15_EXPR, B14_MODE, B14_EXPR, D0, D1, D2, D3, W15_TK) \
static inline void s12_##PFX##b##B(uint32_t w15, uint32_t w14, uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p, uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) { \
    p1_tick_##W15_TK(); \
    uint32_t b1_br = ((B) > 20) ? (((w14 >> 20u) & 1u) ^ 1u) : 0u; \
    uint32_t b0_br = ((B) > 24) ? (((w14 >> 24u) & 1u) ^ 1u) : 0u; \
    uint32_t dcb = ((B) <= 20) ? ((g_p1.DCONST0 >> (B##u)) & 1u) : ((B) <= 24) ? bool_mux1(b1_br, (g_p1.DCONST0 >> (B##u)) & 1u, (g_p1.DCONST1 >> (B##u)) & 1u) : bool_mux1(b0_br, bool_mux1(b1_br, (g_p1.DCONST0 >> (B##u)) & 1u, (g_p1.DCONST1 >> (B##u)) & 1u), bool_mux1(b1_br, (g_p1.DCONST2 >> (B##u)) & 1u, (g_p1.DCONST3 >> (B##u)) & 1u)); \
    uint32_t dw14b = (((D0)==(D1)) && ((D0)==(D2)) && ((D0)==(D3))) ? (D0) : (((D0)==(D2)) && ((D1)==(D3))) ? ((D0) ? (b1_br ^ 1u) : b1_br) : (((D0)==(D1)) && ((D2)==(D3))) ? ((D0) ? (b0_br ^ 1u) : b0_br) : bool_mux1(b0_br, bool_mux1(b1_br,(D0),(D1)), bool_mux1(b1_br,(D2),(D3))); \
    uint32_t dw15b = ((DW15C) >> (B##u)) & 1u; \
    uint32_t c15p_z = ((B) <= 16) ? 1u : 0u, c14p_z = ((B) <= 6) ? 1u : 0u; \
    uint32_t t_dw = c14p_z ? 0u : (dw14b ^ cw14p); \
    uint32_t ne13b = (g_p1.NE13 >> (B##u)) & 1u, ne13pb = (g_p1.NE13p >> (B##u)) & 1u; \
    uint32_t lin14_b = (g_p1.NE13_DA9_XOR >> (B##u)) & 1u; \
    if (B15_FREE) { \
        s12_b15_t s0, s1; \
        s12_pre_b15_s0(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, &s0); \
        uint32_t e11b0 = s0.p14 ^ (be11 & 1u); \
        uint32_t e11pb0 = c14p_z ? (s0.p14p ^ (be11p & 1u)) : (s0.p14p ^ t_dw ^ (be11p & 1u)); \
        uint32_t a7b0 = e11b0 ^ s0.km10s ^ (ca7 & 1u), a7pb0 = e11pb0 ^ s0.km10ps ^ (ca7p & 1u); \
        uint32_t _d1 = a7b0 ^ (((g_p1.DA7 >> (B##u)) & 1u) & (s0.mj9x ^ 1u)); \
        uint32_t _d2 = a7pb0 ^ (((g_p1.DA7P >> (B##u)) & 1u) & (s0.mj9px ^ 1u)); \
        uint32_t diff_s = ((g_p1.DPAR0_FLIP >> (B##u)) & 1u) ^ _d1 ^ _d2; \
        if ((B14_MODE) == 1) { \
            uint32_t ch13_1 = s0.ch13_0 ^ (ne13b & (e11b0 ^ 1u)), ch13p1 = s0.ch13p0 ^ (ne13pb & (e11pb0 ^ 1u)); \
            uint32_t mj9_1 = s0.mj9_0 ^ (s0.mj9x & (a7b0 ^ 1u)), mj9p1 = s0.mj9p0 ^ (s0.mj9px & (a7pb0 ^ 1u)); \
            uint32_t p1 = dcb ^ ch13_1, s1v = p1 ^ mj9p1, p2 = ch13p1 ^ mj9_1; \
            uint32_t par1_0 = s1v ^ p2 ^ (ceq_u & 1u), par1_1 = par1_0 ^ diff_s; \
            if (!par1_0) { \
                uint32_t _ne,_nw,_nep,_na,_nap,nb11,ncw14p,nb11p,nca7,nca7p,nceq; \
                s12_nc_s0(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, &s0, &_ne,&_nw,&_nep,&_na,&_nap); \
                if ((B) == 30) { s12_car_p1_c1_lsb(B##u, dw14b, &s0, e11b0,e11pb0,a7b0,a7pb0, ch13_1,ch13p1,mj9_1,mj9p1, p1,s1v,p2, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11,&ncw14p,&nb11p,&nca7,&nca7p,&nceq); } \
                else { s12_car_p1_c1(B##u, c14p_z, dw14b, &s0, e11b0,e11pb0,a7b0,a7pb0, ch13_1,ch13p1,mj9_1,mj9p1, p1,s1v,p2, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11,&ncw14p,&nb11p,&nca7,&nca7p,&nceq); } \
                NEXT(w15, w14 | (1u << (B##u)), _ne,_nw,_nep,_na,_nap, nb11,ncw14p,nb11p,nca7,nca7p,nceq); \
            } \
            if (!par1_1) { \
                p1_tick_s1p(); \
                uint32_t e11_f,e11p_f,a7_f,a7p_f,ch13_f,ch13p_f,mj9_f,mj9p_f,p1_f,s1v_f,p2_f; \
                s12_fill_b15_s1_flip(B##u, 1u, &s0, e11b0^1u,e11pb0^1u,a7b0^1u,a7pb0^1u, ch13_1,ch13p1,mj9_1,mj9p1, _d1,_d2,dcb, &s1, &e11_f,&e11p_f,&a7_f,&a7p_f,&ch13_f,&ch13p_f,&mj9_f,&mj9p_f,&p1_f,&s1v_f,&p2_f); \
                uint32_t _ne,_nw,_nep,_na,_nap,nb11,ncw14p,nb11p,nca7,nca7p,nceq; \
                s12_nc_s1(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, &s1, &_ne,&_nw,&_nep,&_na,&_nap); \
                if ((B) == 30) { s12_car_p1_c1_lsb(B##u, dw14b, &s1, e11_f^1u,e11p_f^1u,a7_f^1u,a7p_f^1u, ch13_f,ch13p_f,mj9_f,mj9p_f, p1_f,s1v_f,p2_f, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11,&ncw14p,&nb11p,&nca7,&nca7p,&nceq); } \
                else { s12_car_p1_c1(B##u, c14p_z, dw14b, &s1, e11_f^1u,e11p_f^1u,a7_f^1u,a7p_f^1u, ch13_f,ch13p_f,mj9_f,mj9p_f, p1_f,s1v_f,p2_f, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11,&ncw14p,&nb11p,&nca7,&nca7p,&nceq); } \
                NEXT(w15 | (1u << (B##u)), w14 | (1u << (B##u)), _ne,_nw,_nep,_na,_nap, nb11,ncw14p,nb11p,nca7,nca7p,nceq); \
            } \
        } else if ((B14_MODE) == 0) { \
            uint32_t ch13_z = s0.ch13_0 ^ (ne13b & e11b0), ch13pz = s0.ch13p0 ^ (ne13pb & e11pb0); \
            uint32_t mj9_z = s0.mj9_0 ^ (s0.mj9x & a7b0), mj9pz = s0.mj9p0 ^ (s0.mj9px & a7pb0); \
            uint32_t p1 = dcb ^ ch13_z, s1v = p1 ^ mj9pz, p2 = ch13pz ^ mj9_z; \
            uint32_t par0_0 = s1v ^ p2 ^ (ceq_u & 1u), par0_1 = par0_0 ^ diff_s; \
            if (!par0_0) { \
                uint32_t _ne,_nw,_nep,_na,_nap,nb11,ncw14p,nb11p,nca7,nca7p,nceq; \
                s12_nc_s0(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, &s0, &_ne,&_nw,&_nep,&_na,&_nap); \
                s12_car_p1_c0(B##u, c14p_z, dw14b, &s0, e11b0,e11pb0,a7b0,a7pb0, ch13_z,ch13pz,mj9_z,mj9pz, p1,s1v,p2, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11,&ncw14p,&nb11p,&nca7,&nca7p,&nceq); \
                NEXT(w15, w14, _ne,_nw,_nep,_na,_nap, nb11,ncw14p,nb11p,nca7,nca7p,nceq); \
            } \
            if (!par0_1) { \
                p1_tick_s1p(); \
                uint32_t e11_f,e11p_f,a7_f,a7p_f,ch13_f,ch13p_f,mj9_f,mj9p_f,p1_f,s1v_f,p2_f; \
                s12_fill_b15_s1_flip(B##u, 0u, &s0, e11b0,e11pb0,a7b0,a7pb0, ch13_z,ch13pz,mj9_z,mj9pz, _d1,_d2,dcb, &s1, &e11_f,&e11p_f,&a7_f,&a7p_f,&ch13_f,&ch13p_f,&mj9_f,&mj9p_f,&p1_f,&s1v_f,&p2_f); \
                uint32_t _ne,_nw,_nep,_na,_nap,nb11,ncw14p,nb11p,nca7,nca7p,nceq; \
                s12_nc_s1(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, &s1, &_ne,&_nw,&_nep,&_na,&_nap); \
                s12_car_p1_c0(B##u, c14p_z, dw14b, &s1, e11_f,e11p_f,a7_f,a7p_f, ch13_f,ch13p_f,mj9_f,mj9p_f, p1_f,s1v_f,p2_f, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11,&ncw14p,&nb11p,&nca7,&nca7p,&nceq); \
                NEXT(w15 | (1u << (B##u)), w14, _ne,_nw,_nep,_na,_nap, nb11,ncw14p,nb11p,nca7,nca7p,nceq); \
            } \
        } else { \
            uint32_t ch13_z = s0.ch13_0 ^ (ne13b & e11b0), ch13pz = s0.ch13p0 ^ (ne13pb & e11pb0); \
            uint32_t mj9_z = s0.mj9_0 ^ (s0.mj9x & a7b0), mj9pz = s0.mj9p0 ^ (s0.mj9px & a7pb0); \
            uint32_t p1 = dcb ^ ch13_z, s1v = p1 ^ mj9pz, p2 = ch13pz ^ mj9_z; \
            uint32_t par0_0 = s1v ^ p2 ^ (ceq_u & 1u), par0_1 = par0_0 ^ diff_s; \
            uint32_t lin14 = lin14_b ^ s0.a8 ^ s0.a8p; \
            if (lin14) { \
                p1_tick_pdyn(); \
                uint32_t _ne,_nw,_nep,_na,_nap,nb11,ncw14p,nb11p,nca7,nca7p,nceq; \
                s12_nc_s0(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, &s0, &_ne,&_nw,&_nep,&_na,&_nap); \
                s12_car_p1_dyn(B##u, c14p_z, dw14b, par0_0, &s0, e11b0,e11pb0,a7b0,a7pb0, ch13pz,mj9_z,p1,s1v, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11,&ncw14p,&nb11p,&nca7,&nca7p,&nceq); \
                NEXT(w15, w14 | (par0_0 << (B##u)), _ne,_nw,_nep,_na,_nap, nb11,ncw14p,nb11p,nca7,nca7p,nceq); \
            } else if (!par0_0) { \
                uint32_t _ne,_nw,_nep,_na,_nap,nb11_0,ncw14p_0,nb11p_0,nca7_0,nca7p_0,nceq_0,nb11_1,ncw14p_1,nb11p_1,nca7_1,nca7p_1,nceq_1; \
                s12_nc_s0(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, &s0, &_ne,&_nw,&_nep,&_na,&_nap); \
                s12_car_p1_c0(B##u, c14p_z, dw14b, &s0, e11b0,e11pb0,a7b0,a7pb0, ch13_z,ch13pz,mj9_z,mj9pz, p1,s1v,p2, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11_0,&ncw14p_0,&nb11p_0,&nca7_0,&nca7p_0,&nceq_0); \
                NEXT(w15, w14, _ne,_nw,_nep,_na,_nap, nb11_0,ncw14p_0,nb11p_0,nca7_0,nca7p_0,nceq_0); \
                uint32_t ch13_1=ch13_z^ne13b, ch13p1=ch13pz^ne13pb, mj9_1=mj9_z^s0.mj9x, mj9p1=mj9pz^s0.mj9px; \
                uint32_t p1_1=dcb^ch13_1, s1v_1=p1_1^mj9p1, p2_1=ch13p1^mj9_1; \
                s12_car_p1_c1(B##u, c14p_z, dw14b, &s0, e11b0,e11pb0,a7b0,a7pb0, ch13_1,ch13p1,mj9_1,mj9p1, p1_1,s1v_1,p2_1, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11_1,&ncw14p_1,&nb11p_1,&nca7_1,&nca7p_1,&nceq_1); \
                NEXT(w15, w14 | (1u << (B##u)), _ne,_nw,_nep,_na,_nap, nb11_1,ncw14p_1,nb11p_1,nca7_1,nca7p_1,nceq_1); \
            } \
            if (lin14 || !par0_1) { \
                p1_tick_s1p(); \
                uint32_t e11_f,e11p_f,a7_f,a7p_f,ch13_f,ch13p_f,mj9_f,mj9p_f,p1_f,s1v_f,p2_f; \
                s12_fill_b15_s1_flip(B##u, 0u, &s0, e11b0,e11pb0,a7b0,a7pb0, ch13_z,ch13pz,mj9_z,mj9pz, _d1,_d2,dcb, &s1, &e11_f,&e11p_f,&a7_f,&a7p_f,&ch13_f,&ch13p_f,&mj9_f,&mj9p_f,&p1_f,&s1v_f,&p2_f); \
                uint32_t _ne,_nw,_nep,_na,_nap; \
                s12_nc_s1(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, &s1, &_ne,&_nw,&_nep,&_na,&_nap); \
                if (lin14) { \
                    p1_tick_pdyn(); \
                    uint32_t nb11,ncw14p,nb11p,nca7,nca7p,nceq; \
                    s12_car_p1_dyn(B##u, c14p_z, dw14b, par0_1, &s1, e11_f,e11p_f,a7_f,a7p_f, ch13p_f,mj9_f,p1_f,s1v_f, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11,&ncw14p,&nb11p,&nca7,&nca7p,&nceq); \
                    NEXT(w15 | (1u << (B##u)), w14 | (par0_1 << (B##u)), _ne,_nw,_nep,_na,_nap, nb11,ncw14p,nb11p,nca7,nca7p,nceq); \
                } else { \
                    uint32_t nb11_0,ncw14p_0,nb11p_0,nca7_0,nca7p_0,nceq_0,nb11_1,ncw14p_1,nb11p_1,nca7_1,nca7p_1,nceq_1; \
                    s12_car_p1_c0(B##u, c14p_z, dw14b, &s1, e11_f,e11p_f,a7_f,a7p_f, ch13_f,ch13p_f,mj9_f,mj9p_f, p1_f,s1v_f,p2_f, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11_0,&ncw14p_0,&nb11p_0,&nca7_0,&nca7p_0,&nceq_0); \
                    NEXT(w15 | (1u << (B##u)), w14, _ne,_nw,_nep,_na,_nap, nb11_0,ncw14p_0,nb11p_0,nca7_0,nca7p_0,nceq_0); \
                    uint32_t ch13_1=ch13_f^ne13b, ch13p1=ch13p_f^ne13pb, mj9_1=mj9_f^s1.mj9x, mj9p1=mj9p_f^s1.mj9px; \
                    uint32_t p1_1=dcb^ch13_1, s1v_1=p1_1^mj9p1, p2_1=ch13p1^mj9_1; \
                    s12_car_p1_c1(B##u, c14p_z, dw14b, &s1, e11_f,e11p_f,a7_f,a7p_f, ch13_1,ch13p1,mj9_1,mj9p1, p1_1,s1v_1,p2_1, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11_1,&ncw14p_1,&nb11p_1,&nca7_1,&nca7p_1,&nceq_1); \
                    NEXT(w15 | (1u << (B##u)), w14 | (1u << (B##u)), _ne,_nw,_nep,_na,_nap, nb11_1,ncw14p_1,nb11p_1,nca7_1,nca7p_1,nceq_1); \
                } \
            } \
        } \
    } else { \
        uint32_t sv = (B15_EXPR); \
        s12_b15_t ps; \
        s12_pre_b15_single(B##u, c15p_z, dw15b, sv, ce12, cw15p, ce12p, ca8, ca8p, &ps); \
        uint32_t e11b0 = ps.p14 ^ (be11 & 1u); \
        uint32_t e11pb0 = c14p_z ? (ps.p14p ^ (be11p & 1u)) : (ps.p14p ^ t_dw ^ (be11p & 1u)); \
        uint32_t a7b0 = e11b0 ^ ps.km10s ^ (ca7 & 1u), a7pb0 = e11pb0 ^ ps.km10ps ^ (ca7p & 1u); \
        uint32_t ch13_z = ps.ch13_0 ^ (ne13b & e11b0), ch13pz = ps.ch13p0 ^ (ne13pb & e11pb0); \
        uint32_t mj9_z = ps.mj9_0 ^ (ps.mj9x & a7b0), mj9pz = ps.mj9p0 ^ (ps.mj9px & a7pb0); \
        uint32_t p1 = dcb ^ ch13_z, s1v = p1 ^ mj9pz, p2 = ch13pz ^ mj9_z; \
        uint32_t par0 = s1v ^ p2 ^ (ceq_u & 1u); \
        if ((B14_MODE) == 1) { \
            uint32_t ch13_1=ch13_z^ne13b, ch13p1=ch13pz^ne13pb, mj9_1=mj9_z^ps.mj9x, mj9p1=mj9pz^ps.mj9px; \
            uint32_t p1_1=dcb^ch13_1, s1v_1=p1_1^mj9p1, p2_1=ch13p1^mj9_1; \
            if (!(s1v_1 ^ p2_1 ^ (ceq_u & 1u))) { \
                uint32_t _ne,_nw,_nep,_na,_nap,nb11,ncw14p,nb11p,nca7,nca7p,nceq; \
                s12_nc_sng(B##u, c15p_z, dw15b, sv, ce12, cw15p, ce12p, ca8, ca8p, &ps, &_ne,&_nw,&_nep,&_na,&_nap); \
                s12_car_p1_c1(B##u, c14p_z, dw14b, &ps, e11b0,e11pb0,a7b0,a7pb0, ch13_1,ch13p1,mj9_1,mj9p1, p1_1,s1v_1,p2_1, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11,&ncw14p,&nb11p,&nca7,&nca7p,&nceq); \
                NEXT(w15 | (sv << (B##u)), w14 | (1u << (B##u)), _ne,_nw,_nep,_na,_nap, nb11,ncw14p,nb11p,nca7,nca7p,nceq); \
            } \
        } else if ((B14_MODE) == 0) { \
            if (!par0) { \
                uint32_t _ne,_nw,_nep,_na,_nap,nb11,ncw14p,nb11p,nca7,nca7p,nceq; \
                s12_nc_sng(B##u, c15p_z, dw15b, sv, ce12, cw15p, ce12p, ca8, ca8p, &ps, &_ne,&_nw,&_nep,&_na,&_nap); \
                s12_car_p1_c0(B##u, c14p_z, dw14b, &ps, e11b0,e11pb0,a7b0,a7pb0, ch13_z,ch13pz,mj9_z,mj9pz, p1,s1v,p2, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11,&ncw14p,&nb11p,&nca7,&nca7p,&nceq); \
                NEXT(w15 | (sv << (B##u)), w14, _ne,_nw,_nep,_na,_nap, nb11,ncw14p,nb11p,nca7,nca7p,nceq); \
            } \
        } else if ((B14_MODE) == 2) { \
            uint32_t b14f = (B14_EXPR); \
            uint32_t parf = par0 ^ (b14f & (lin14_b ^ ps.a8 ^ ps.a8p)); \
            if (!parf) { \
                p1_tick_pdyn(); \
                uint32_t _ne,_nw,_nep,_na,_nap,nb11,ncw14p,nb11p,nca7,nca7p,nceq; \
                s12_nc_sng(B##u, c15p_z, dw15b, sv, ce12, cw15p, ce12p, ca8, ca8p, &ps, &_ne,&_nw,&_nep,&_na,&_nap); \
                s12_car_p1_dyn(B##u, c14p_z, dw14b, b14f, &ps, e11b0,e11pb0,a7b0,a7pb0, ch13pz,mj9_z,p1,s1v, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11,&ncw14p,&nb11p,&nca7,&nca7p,&nceq); \
                NEXT(w15 | (sv << (B##u)), w14 | (b14f << (B##u)), _ne,_nw,_nep,_na,_nap, nb11,ncw14p,nb11p,nca7,nca7p,nceq); \
            } \
        } else { \
            uint32_t lin14 = lin14_b ^ ps.a8 ^ ps.a8p; \
            if (lin14) { \
                p1_tick_pdyn(); \
                uint32_t _ne,_nw,_nep,_na,_nap,nb11,ncw14p,nb11p,nca7,nca7p,nceq; \
                s12_nc_sng(B##u, c15p_z, dw15b, sv, ce12, cw15p, ce12p, ca8, ca8p, &ps, &_ne,&_nw,&_nep,&_na,&_nap); \
                s12_car_p1_dyn(B##u, c14p_z, dw14b, par0, &ps, e11b0,e11pb0,a7b0,a7pb0, ch13pz,mj9_z,p1,s1v, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11,&ncw14p,&nb11p,&nca7,&nca7p,&nceq); \
                NEXT(w15 | (sv << (B##u)), w14 | (par0 << (B##u)), _ne,_nw,_nep,_na,_nap, nb11,ncw14p,nb11p,nca7,nca7p,nceq); \
            } else if (!par0) { \
                uint32_t _ne,_nw,_nep,_na,_nap,nb11_0,ncw14p_0,nb11p_0,nca7_0,nca7p_0,nceq_0,nb11_1,ncw14p_1,nb11p_1,nca7_1,nca7p_1,nceq_1; \
                s12_nc_sng(B##u, c15p_z, dw15b, sv, ce12, cw15p, ce12p, ca8, ca8p, &ps, &_ne,&_nw,&_nep,&_na,&_nap); \
                s12_car_p1_c0(B##u, c14p_z, dw14b, &ps, e11b0,e11pb0,a7b0,a7pb0, ch13_z,ch13pz,mj9_z,mj9pz, p1,s1v,p2, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11_0,&ncw14p_0,&nb11p_0,&nca7_0,&nca7p_0,&nceq_0); \
                NEXT(w15 | (sv << (B##u)), w14, _ne,_nw,_nep,_na,_nap, nb11_0,ncw14p_0,nb11p_0,nca7_0,nca7p_0,nceq_0); \
                uint32_t ch13_1=ch13_z^ne13b, ch13p1=ch13pz^ne13pb, mj9_1=mj9_z^ps.mj9x, mj9p1=mj9pz^ps.mj9px; \
                uint32_t p1_1=dcb^ch13_1, s1v_1=p1_1^mj9p1, p2_1=ch13p1^mj9_1; \
                s12_car_p1_c1(B##u, c14p_z, dw14b, &ps, e11b0,e11pb0,a7b0,a7pb0, ch13_1,ch13p1,mj9_1,mj9p1, p1_1,s1v_1,p2_1, dcb,t_dw,cw14p, be11,be11p,ca7,ca7p,ceq_u, &nb11_1,&ncw14p_1,&nb11p_1,&nca7_1,&nca7p_1,&nceq_1); \
                NEXT(w15 | (sv << (B##u)), w14 | (1u << (B##u)), _ne,_nw,_nep,_na,_nap, nb11_1,ncw14p_1,nb11p_1,nca7_1,nca7p_1,nceq_1); \
            } \
        } \
    } \
}

/* M6 upper half (B=17..31, DW15_M6 = 0x09fe0000, is_m2 = 0) */
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 30, s12_m6_b31, 1, 0u, 1, 0u, 1u,1u,0u,0u, hpf)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 29, s12_m6_b30, 0, (w15>>8u)&1u, 2, ((w14>>10u)&1u)^1u, 1u,1u,0u,0u, hsd29)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 28, s12_m6_b29, 0, ((w15>>13u)&1u)^1u, 3, 0u, 1u,1u,0u,0u, hsd28)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 27, s12_m6_b28, 0, 0u, 3, 0u, 1u,1u,0u,0u, hsd27)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 26, s12_m6_b27, 0, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, 0, 0u, 1u,1u,0u,0u, hsf)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 25, s12_m6_b26, 0, 0u, 2, (w14>>10u)&1u, 1u,1u,0u,0u, hsd25)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 24, s12_m6_b25, 1, 0u, 3, 0u, 0u,0u,0u,0u, mpd)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 23, s12_m6_b24, 0, ((w15>>6u)^b1_br)&1u, 2, ((w14>>12u)&1u)^1u, 1u,1u,1u,1u, msd23)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 22, s12_m6_b23, 1, 0u, 1, 0u, 0u,1u,0u,1u, mpf)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 21, s12_m6_b22, 0, ((w15>>0u)&1u)^1u, 3, 0u, 1u,0u,1u,0u, msd21)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 20, s12_m6_b21, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp1d)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 19, s12_m6_b20, 0, (w15>>10u)&1u, 1, 0u, 1u,1u,1u,1u, ls1f)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 18, s12_m6_b19, 1, 0u, 1, 0u, 0u,0u,0u,0u, lp1f)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 17, s12_m6_b18, 0, 1u, 3, 0u, 1u,1u,1u,1u, ls1d)

/* M2 upper half (B=17..31, DW15_M2 = 0xf9fe0000, is_m2 = 1) */
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 30, s12_m2_b31, 1, 0u, 1, 0u, 1u,1u,0u,0u, hpf)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 29, s12_m2_b30, 0, (w15>>8u)&1u, 2, ((w14>>10u)&1u)^1u, 1u,1u,0u,0u, hsd29)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 28, s12_m2_b29, 0, ((w15>>13u)&1u)^1u, 3, 0u, 1u,1u,0u,0u, hsd28)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 27, s12_m2_b28, 0, 1u, 3, 0u, 1u,1u,0u,0u, hsd27)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 26, s12_m2_b27, 0, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, 0, 0u, 1u,1u,0u,0u, hsf)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 25, s12_m2_b26, 0, 0u, 2, (w14>>10u)&1u, 1u,1u,0u,0u, hsd25)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 24, s12_m2_b25, 1, 0u, 3, 0u, 0u,0u,0u,0u, mpd)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 23, s12_m2_b24, 0, ((w15>>6u)^b1_br^1u)&1u, 2, ((w14>>12u)&1u)^1u, 1u,1u,1u,1u, msd23)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 22, s12_m2_b23, 1, 0u, 1, 0u, 0u,1u,0u,1u, mpf)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 21, s12_m2_b22, 0, ((w15>>0u)&1u)^1u, 3, 0u, 1u,0u,1u,0u, msd21)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 20, s12_m2_b21, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp1d)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 19, s12_m2_b20, 0, (w15>>10u)&1u, 1, 0u, 1u,1u,1u,1u, ls1f)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 18, s12_m2_b19, 1, 0u, 1, 0u, 0u,0u,0u,0u, lp1f)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 17, s12_m2_b18, 0, 1u, 3, 0u, 1u,1u,1u,1u, ls1d)

/* Shared B=16 pair-share fork with Pair-Diff b14_chk + lazy s=1 fill (s==b12^1 -> M6, s==b12 -> M2) */
static inline void s12_b16(uint32_t w15, uint32_t w14,
                    uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                    uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    if (g_p1.abort_w15) { return; }
    p1_tick_lp0d();
    uint32_t dcb = (g_p1.DCONST0 >> 16u) & 1u;
    uint32_t t_dw = 1u ^ cw14p;
    uint32_t ne13b = (g_p1.NE13 >> 16u) & 1u, ne13pb = (g_p1.NE13p >> 16u) & 1u;
    uint32_t lin14_b = (g_p1.NE13_DA9_XOR >> 16u) & 1u;
    uint32_t b12 = (w15 >> 12u) & 1u;
    s12_b15_t s0, s1;
    s12_pre_b15_s0(16u, 1u, 0u, ce12, cw15p, ce12p, ca8, ca8p, &s0);
    uint32_t e11b0 = s0.p14 ^ (be11 & 1u);
    uint32_t e11pb0 = s0.p14p ^ t_dw ^ (be11p & 1u);
    uint32_t a7b0 = e11b0 ^ s0.km10s ^ (ca7 & 1u);
    uint32_t a7pb0 = e11pb0 ^ s0.km10ps ^ (ca7p & 1u);
    uint32_t ch13_z = s0.ch13_0 ^ (ne13b & e11b0);
    uint32_t ch13pz = s0.ch13p0 ^ (ne13pb & e11pb0);
    uint32_t mj9_z  = s0.mj9_0 ^ (s0.mj9x & a7b0);
    uint32_t mj9pz  = s0.mj9p0 ^ (s0.mj9px & a7pb0);
    uint32_t p1 = dcb ^ ch13_z, s1v = p1 ^ mj9pz, p2 = ch13pz ^ mj9_z;
    uint32_t par0_0 = s1v ^ p2 ^ (ceq_u & 1u);
    uint32_t _d1 = a7b0 ^ (((g_p1.DA7 >> 16u) & 1u) & (s0.mj9x ^ 1u));
    uint32_t _d2 = a7pb0 ^ (((g_p1.DA7P >> 16u) & 1u) & (s0.mj9px ^ 1u));
    uint32_t diff_s = ((g_p1.DPAR0_FLIP >> 16u) & 1u) ^ _d1 ^ _d2;
    uint32_t par0_1 = par0_0 ^ diff_s;
    uint32_t lin14  = lin14_b ^ s0.a8 ^ s0.a8p;
    uint32_t is_m2_s0 = b12 ^ 1u;
    if (lin14) {
        p1_tick_pdyn();
        uint32_t _ne_s0, _nw_s0, _nep_s0, _na_s0, _nap_s0; s12_nc_s0(16u, 1u, 0u, ce12, cw15p, ce12p, ca8, ca8p, &s0, &_ne_s0, &_nw_s0, &_nep_s0, &_na_s0, &_nap_s0);
        uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;
        s12_car_p1_dyn(16u, 0u, 1u, par0_0, &s0, e11b0, e11pb0, a7b0, a7pb0,
                       ch13pz, mj9_z, p1, s1v, dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                       &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);
        if (!is_m2_s0) { s12_m6_b17(w15, w14 | (par0_0 << 16u), _ne_s0, _nw_s0, _nep_s0, _na_s0, _nap_s0, nb11, ncw14p, nb11p, nca7, nca7p, nceq); }
        else           { s12_m2_b17(w15, w14 | (par0_0 << 16u), _ne_s0, _nw_s0, _nep_s0, _na_s0, _nap_s0, nb11, ncw14p, nb11p, nca7, nca7p, nceq); }
    } else if (!par0_0) {
        uint32_t _ne_s0, _nw_s0, _nep_s0, _na_s0, _nap_s0; s12_nc_s0(16u, 1u, 0u, ce12, cw15p, ce12p, ca8, ca8p, &s0, &_ne_s0, &_nw_s0, &_nep_s0, &_na_s0, &_nap_s0);
        uint32_t nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0;
        uint32_t nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1;
        s12_car_p1_c0(16u, 0u, 1u, &s0, e11b0, e11pb0, a7b0, a7pb0,
                      ch13_z, ch13pz, mj9_z, mj9pz, p1, s1v, p2,
                      dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                      &nb11_0, &ncw14p_0, &nb11p_0, &nca7_0, &nca7p_0, &nceq_0);
        if (!is_m2_s0) { s12_m6_b17(w15, w14, _ne_s0, _nw_s0, _nep_s0, _na_s0, _nap_s0, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0); }
        else           { s12_m2_b17(w15, w14, _ne_s0, _nw_s0, _nep_s0, _na_s0, _nap_s0, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0); }
        uint32_t ch13_1 = ch13_z ^ ne13b, ch13p1 = ch13pz ^ ne13pb;
        uint32_t mj9_1 = mj9_z ^ s0.mj9x, mj9p1 = mj9pz ^ s0.mj9px;
        uint32_t p1_1 = dcb ^ ch13_1, s1v_1 = p1_1 ^ mj9p1, p2_1 = ch13p1 ^ mj9_1;
        s12_car_p1_c1(16u, 0u, 1u, &s0, e11b0, e11pb0, a7b0, a7pb0,
                      ch13_1, ch13p1, mj9_1, mj9p1, p1_1, s1v_1, p2_1,
                      dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                      &nb11_1, &ncw14p_1, &nb11p_1, &nca7_1, &nca7p_1, &nceq_1);
        if (!is_m2_s0) { s12_m6_b17(w15, w14 | (1u << 16u), _ne_s0, _nw_s0, _nep_s0, _na_s0, _nap_s0, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1); }
        else           { s12_m2_b17(w15, w14 | (1u << 16u), _ne_s0, _nw_s0, _nep_s0, _na_s0, _nap_s0, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1); }
    }
    if (lin14 || !par0_1) {
        p1_tick_s1p();
        uint32_t e11_1, e11p_1, a7_1, a7p_1, ch13_zb, ch13pzb, mj9_zb, mj9pzb, p1b, s1vb, p2b;
        s12_fill_b15_s1_flip(16u, 0u, &s0, e11b0, e11pb0, a7b0, a7pb0, ch13_z, ch13pz, mj9_z, mj9pz, _d1, _d2, dcb, &s1,
                             &e11_1, &e11p_1, &a7_1, &a7p_1, &ch13_zb, &ch13pzb, &mj9_zb, &mj9pzb, &p1b, &s1vb, &p2b);
        uint32_t _ne_s1, _nw_s1, _nep_s1, _na_s1, _nap_s1;
        s12_nc_s1(16u, 1u, 0u, ce12, cw15p, ce12p, ca8, ca8p, &s1, &_ne_s1, &_nw_s1, &_nep_s1, &_na_s1, &_nap_s1);
        uint32_t is_m2_s1 = b12;
        if (lin14) {
            p1_tick_pdyn();
            uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;
            s12_car_p1_dyn(16u, 0u, 1u, par0_1, &s1, e11_1, e11p_1, a7_1, a7p_1,
                           ch13pzb, mj9_zb, p1b, s1vb, dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                           &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);
            if (!is_m2_s1) { s12_m6_b17(w15 | (1u << 16u), w14 | (par0_1 << 16u), _ne_s1, _nw_s1, _nep_s1, _na_s1, _nap_s1, nb11, ncw14p, nb11p, nca7, nca7p, nceq); }
            else           { s12_m2_b17(w15 | (1u << 16u), w14 | (par0_1 << 16u), _ne_s1, _nw_s1, _nep_s1, _na_s1, _nap_s1, nb11, ncw14p, nb11p, nca7, nca7p, nceq); }
        } else {
            uint32_t nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0;
            uint32_t nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1;
            s12_car_p1_c0(16u, 0u, 1u, &s1, e11_1, e11p_1, a7_1, a7p_1,
                          ch13_zb, ch13pzb, mj9_zb, mj9pzb, p1b, s1vb, p2b,
                          dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                          &nb11_0, &ncw14p_0, &nb11p_0, &nca7_0, &nca7p_0, &nceq_0);
            if (!is_m2_s1) { s12_m6_b17(w15 | (1u << 16u), w14, _ne_s1, _nw_s1, _nep_s1, _na_s1, _nap_s1, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0); }
            else           { s12_m2_b17(w15 | (1u << 16u), w14, _ne_s1, _nw_s1, _nep_s1, _na_s1, _nap_s1, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0); }
            uint32_t ch13_1b = ch13_zb ^ ne13b, ch13p1b = ch13pzb ^ ne13pb;
            uint32_t mj9_1b = mj9_zb ^ s1.mj9x, mj9p1b = mj9pzb ^ s1.mj9px;
            uint32_t p1b1 = dcb ^ ch13_1b, s1vb1 = p1b1 ^ mj9p1b, p2b1 = ch13p1b ^ mj9_1b;
            s12_car_p1_c1(16u, 0u, 1u, &s1, e11_1, e11p_1, a7_1, a7p_1,
                          ch13_1b, ch13p1b, mj9_1b, mj9p1b, p1b1, s1vb1, p2b1,
                          dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                          &nb11_1, &ncw14p_1, &nb11p_1, &nca7_1, &nca7p_1, &nceq_1);
            if (!is_m2_s1) { s12_m6_b17(w15 | (1u << 16u), w14 | (1u << 16u), _ne_s1, _nw_s1, _nep_s1, _na_s1, _nap_s1, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1); }
            else           { s12_m2_b17(w15 | (1u << 16u), w14 | (1u << 16u), _ne_s1, _nw_s1, _nep_s1, _na_s1, _nap_s1, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1); }
        }
    }
}

/* Shared lower half (B=0..15, DW15_M6 == DW15_M2 on bits 0..27) */
DEF_S12_LVL_M(, DW15_M6, 0u, 15, s12_b16, 1, 0u, 1, 0u, 1u,1u,1u,1u, lp0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 14, s12_b15, 0, ((w15>>10u)&1u)^1u, 0, 0u, 0u,0u,0u,0u, ls0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 13, s12_b14, 1, 0u, 3, 0u, 1u,1u,1u,1u, lp0d)
DEF_S12_LVL_M(, DW15_M6, 0u, 12, s12_b13, 1, 0u, 3, 0u, 1u,1u,1u,1u, lp0d)
DEF_S12_LVL_M(, DW15_M6, 0u, 11, s12_b12, 1, 0u, 0, 0u, 1u,1u,1u,1u, lp0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 10, s12_b11, 1, 0u, 3, 0u, 1u,1u,1u,1u, lp0d)
DEF_S12_LVL_M(, DW15_M6, 0u, 9, s12_b10, 1, 0u, 1, 0u, 1u,1u,1u,1u, lp0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 8, s12_b9, 1, 0u, 0, 0u, 0u,0u,0u,0u, lp0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 7, s12_b8, 1, 0u, 1, 0u, 1u,1u,1u,1u, lp0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 6, s12_b7, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp0dz)
DEF_S12_LVL_M(, DW15_M6, 0u, 5, s12_b6, 1, 0u, 0, 0u, 0u,0u,0u,0u, lp0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 4, s12_b5, 0, ((w15>>0u)&1u)^1u, 0, 0u, 0u,0u,0u,0u, ls0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 3, s12_b4, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp0dz)
DEF_S12_LVL_M(, DW15_M6, 0u, 2, s12_b3, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp0dz)
DEF_S12_LVL_M(, DW15_M6, 0u, 1, s12_b2, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp0dz)
DEF_S12_LVL_M(, DW15_M6, 0u, 0, s12_b1, 1, 0u, 3, 0u, 0u,0u,0u,0u, b0)

/* ===================== Phase 1: Outer Setup & Window Loop ================ */
/* ===================== Runtime-Built W[16] GF(2) Cube (adv=0) ============ */
/* 64-point Gray-ordered slice of verified 14-bit GF(2) cube around B7_RW16.
 * Every point satisfies:
 *   ds0(w16, 0xeeffe000u) == 0xf6020000u  (-DW15_M6)
 *   ds1(w16, 0xeeffe000u) == 0xf3fc4658u  (-DW11_TW0)
 * Adjacent entries differ in exactly 1 bit (Gray code).
 * Hoists all W[16]-independent DC-27 prefix state (r=17..40, d16, d16p,
 * A12/A12p, A11/A11p, A10/A10p, C14/C14p, T1_12/T1_12p, K10/K10p) + RNG + DC-12
 * out of 63/64 outer iterations.  Built uniformly at runtime by phase0_build_w16_cube_64() (256 B .bss, adv = 0).
 */
#define R41_W16_CUBE_K 64u
static uint32_t R41_W16_CUBE_64[R41_W16_CUBE_K];

static inline void phase0_build_w16_cube_64(void) {
    static const uint32_t ks[6] = {0x10u, 0x40u, 0x80u, 0x100u, 0x200u, 0x400u};
    uint32_t i, b;
    for (i = 0u; i < R41_W16_CUBE_K; i++) {
        uint32_t g = i ^ (i >> 1u), w = B7_RW16;
        for (b = 0u; b < 6u; b++) {
            if ((g >> b) & 1u) { w ^= ks[b]; }
        }
        R41_W16_CUBE_64[i] = w;
    }
}

typedef struct {
    uint32_t d16, h16_base, d16p, h16p_base;
    uint32_t E15, E14, E15p, E14p;
    uint32_t A12, A12p, A11, A11p, A10, A10p;
    uint32_t C15_base, C15p_base, C14, C14p;
    uint32_t T1_12, T1_12p, K10, K10p;
    uint32_t C13_T, C13p_T, dT13;
} r41_w16_ctx_t;

static inline void phase1_hoist_w16_ctx(r41_w16_ctx_t *ctx) {
    independent_uniform_random256(g_rnd);
    uint32_t a16  = (g_rnd[0] & ~(B7_CXA | B7_C0M)) | (B7_CXA | B7_C0V);
    uint32_t db   = g_rnd[1] & ~B7_MA19;
    uint32_t al15 = db | B7_A1_19, ar15 = db | B7_A2_19;
    uint32_t gb   = g_rnd[2] & ~(B7_ME20 | B7_C2M);
    uint32_t el16 = gb | (B7_E1_20 | B7_C2V), er16 = gb | (B7_E2_20 | B7_C2V);
    uint32_t hb   = g_rnd[3] & ~B7_ME19;
    uint32_t el15 = hb | B7_ME19, er15 = hb;
    uint32_t er14 = g_rnd[4] | B7_C4V, el14 = er14 ^ 0x80000200u;
    uint32_t al14 = g_rnd[5], ar14 = al14 ^ DW17_CONST;

    uint32_t s0a16 = S0(a16);
    uint32_t t1_17 = bool_add32_const(~(s0a16 + maj32(a16, al15, al14)), B7_A18_CONST + 1u, 0u);
    uint32_t _n6  = ((al14 >> 6u)  & 1u) ^ 1u, _n9  = ((al14 >> 9u)  & 1u) ^ 1u;
    uint32_t _n18 = ((al14 >> 18u) & 1u) ^ 1u, _n20 = ((al14 >> 20u) & 1u) ^ 1u;
    uint32_t _n25 = ((al14 >> 25u) & 1u) ^ 1u, _n29 = ((al14 >> 29u) & 1u) ^ 1u;
    uint32_t _c18 = _n9 | _n18, _c20 = _c18 | _n20, _c25 = _c20 & (_n25 ^ 1u), _c29 = _n29 | _c25;
    uint32_t _dm = (_n6 << 6u) | (_n9 * 0x0003fe00u) | ((_n9 ^ _n18) << 18u) | (_c18 << 19u)
                 | ((_c18 ^ _n20) << 20u) | (_c20 * 0x01e00000u) | ((_n25 ^ _c20) << 25u)
                 | (_c25 * 0x1c000000u) | ((_n29 ^ _c25) << 29u) | (_c29 * 0xc0000000u);
    uint32_t t1_17p = (t1_17 + _dm) ^ ((~al15) & DW17_CONST);
    uint32_t d17  = bool_add32_const(~t1_17,  B7_E18_CONST + 1u, 0u);
    uint32_t d17p = (d17 & 0x3fu) | (bool_add32_const(~t1_17p, B7_E18_CONST + 1u, 0u) & ~0x3fu);
    uint32_t s1el16 = S1(el16), s1er16 = s1el16 ^ (S1(B7_ME20));
    uint32_t _ch_ef = el16 & el15;
    uint32_t _ch_ng = (~el16) & er14;
    uint32_t _ch17p = (((er16 & er15) & (B7_ME20 | B7_ME19)) | (_ch_ef & ~(B7_ME20 | B7_ME19)))
                    ^ ((_ch_ng & ~(B7_ME20 | B7_ME19)) | (((~er16) & er14) & (B7_ME20 | B7_ME19)));
    uint32_t _ch17  = _ch_ef ^ ((_ch_ng & ~0x80000200u) | (((~el16) & el14) & 0x00000200u));
    _ch17 = (_ch17 & 0x7fffffffu) | ((_ch17p ^ (~el16)) & 0x80000000u);
    uint32_t h17  = t1_17  - s1el16 - _ch17  - B7_K17_W17;
    uint32_t h17p = t1_17p - s1er16 - _ch17p - B7_K17_W17P;

    uint32_t d16, h16_base, d16p, h16p_base;
    step_bwd_s(a16, al15, al14, d17,  el16, el15, el14, h17,  0xe49b69c1u, &d16,  &h16_base);
    step_bwd_s(a16, ar15, ar14, d17p, er16, er15, er14, h17p, 0xe49b69c1u, &d16p, &h16p_base);

    uint32_t A16=al15, A15=al14, A14=d17,  A13=d16,  E16=el15, E15=el14, E14=h17;
    uint32_t A16p=ar15,A15p=ar14,A14p=d17p,A13p=d16p,E16p=er15,E15p=er14,E14p=h17p;
    uint32_t T1_15  = A16  - (S0(A15)  + maj32(A15,  A14,  A13));
    uint32_t T1_15p = A16p - (S0(A15p) + maj32(A15p, A14p, A13p));
    uint32_t A12 = E16 - T1_15, A12p = E16p - T1_15p;
    uint32_t T1_14  = A15  - (S0(A14)  + maj32(A14,  A13,  A12));
    uint32_t T1_14p = A15p - (S0(A14p) + maj32(A14p, A13p, A12p));
    uint32_t A11 = E15 - T1_14, A11p = E15p - T1_14p;
    uint32_t T1_13  = A14  - (S0(A13)  + maj32(A13,  A12,  A11));
    uint32_t T1_13p = A14p - (S0(A13p) + maj32(A13p, A12p, A11p));
    uint32_t A10 = E14 - T1_13, A10p = E14p - T1_13p;
    uint32_t T1_12  = A13  - (S0(A12)  + maj32(A12,  A11,  A10));
    uint32_t T1_12p = A13p - (S0(A12p) + maj32(A12p, A11p, A10p));

    ctx->d16 = d16; ctx->h16_base = h16_base;
    ctx->d16p = d16p; ctx->h16p_base = h16p_base;
    ctx->E15 = E15; ctx->E14 = E14; ctx->E15p = E15p; ctx->E14p = E14p;
    ctx->A12 = A12; ctx->A12p = A12p; ctx->A11 = A11; ctx->A11p = A11p;
    ctx->A10 = A10; ctx->A10p = A10p;
    ctx->C15_base  = bool_add32_const(T1_15  - S1(E15),  0u - SHA256_K[15], 2u);
    ctx->C15p_base = bool_add32_const(T1_15p - S1(E15p), 0u - SHA256_K[15], 2u);
    ctx->C14  = bool_add32_const(T1_14  - S1(E14),  0u - SHA256_K[14], 0u);
    ctx->C14p = bool_add32_const(T1_14p - S1(E14p), 0u - SHA256_K[14], 0u);
    ctx->T1_12 = T1_12; ctx->T1_12p = T1_12p;
    ctx->K10  = S0(A10)  - A11;
    ctx->K10p = S0(A10p) - A11p;
    ctx->C13_T  = bool_add32_const(T1_13,  0u - SHA256_K[13], 1u);
    ctx->C13p_T = bool_add32_const(T1_13p, 0u - SHA256_K[13], 1u);
    ctx->dT13   = bool_add32_const(T1_13p - T1_13, 0u - DW13_CONST, 1u);
}

static void phase1_run_outer_from_w16(const r41_w16_ctx_t *ctx, uint32_t w16) {
    if (g_p1.abort_w15) { return; }
    if (g_p1.c_eq14 >= (P1_CAP_EQ14 - (uint64_t)P1_BDET_EQ14)) { return; }

    uint32_t E13  = ctx->h16_base  - w16;
    uint32_t E13p = ctx->h16p_base - (w16 + DW16_CONST);
    uint32_t E14 = ctx->E14, E14p = ctx->E14p, E15 = ctx->E15, E15p = ctx->E15p;
    uint32_t A12 = ctx->A12, A12p = ctx->A12p, A11 = ctx->A11, A11p = ctx->A11p;
    uint32_t A10 = ctx->A10, A10p = ctx->A10p;
    uint32_t T1_12 = ctx->T1_12, T1_12p = ctx->T1_12p;

    g_p1.E14 = E14; g_p1.E13 = E13; g_p1.E14p = E14p; g_p1.E13p = E13p;
    g_p1.A12 = A12; g_p1.A12p = A12p; g_p1.A11 = A11; g_p1.A11p = A11p;
    g_p1.C15  = ctx->C15_base  - ch32(E15,  E14,  E13);
    g_p1.C15p = ctx->C15p_base - ch32(E15p, E14p, E13p);
    g_p1.C14  = ctx->C14; g_p1.C14p = ctx->C14p;
    uint32_t s1_e13 = S1(E13), s1_e13p = S1(E13p);
    g_p1.C13_base  = ctx->C13_T  - s1_e13;
    g_p1.C13p_base = ctx->C13p_T - s1_e13p;
    uint32_t dC13 = ctx->dT13 - (s1_e13p - s1_e13);
    uint32_t A9 = E13 - T1_12, A9p = E13p - T1_12p;
    uint32_t s0a9 = S0(A9), s0a9p = S0(A9p);
    g_p1.T1_12 = T1_12; g_p1.T1_12p = T1_12p;
    g_p1.T1_11  = A12  - (S0(A11)  + maj32(A11,  A10,  A9));
    g_p1.T1_11p = A12p - (S0(A11p) + maj32(A11p, A10p, A9p));
    g_p1.K10  = ctx->K10; g_p1.K10p = ctx->K10p;
    uint32_t dK9 = (s0a9p - A10p) - (s0a9 - A10);
    uint32_t base_dc = dC13 + dK9;
    g_p1.DCONST0 = bool_add32_const(base_dc, 0u - 0x81544180u, 7u);
    g_p1.DCONST1 = bool_add32_const(g_p1.DCONST0, 0x00200000u, 21u);
    g_p1.DCONST2 = bool_add32_const(g_p1.DCONST0, 0x02000000u, 25u);
    g_p1.DCONST3 = bool_add32_const(g_p1.DCONST1, 0x02000000u, 25u);
    g_p1.A10 = A10; g_p1.A10p = A10p; g_p1.A9 = A9; g_p1.A9p = A9p;
    g_p1.CH14_0 = E14 & E13; g_p1.CH14p_0 = E14p & E13p;
    g_p1.NE14 = ~E14; g_p1.NE14p = ~E14p; g_p1.NE13 = ~E13; g_p1.NE13p = ~E13p;
    g_p1.MJ10_0 = A10 & A9; g_p1.MJ10_X = A10 ^ A9;
    g_p1.MJ10p_0 = A10p & A9p; g_p1.MJ10p_X = A10p ^ A9p;
    g_p1.P14_0 = g_p1.C14 ^ g_p1.CH14_0; g_p1.P14p_0 = g_p1.C14p ^ g_p1.CH14p_0;
    g_p1.KM10_0 = g_p1.K10 ^ g_p1.MJ10_0; g_p1.KM10p_0 = g_p1.K10p ^ g_p1.MJ10p_0;
    g_p1.NE13_DA9_XOR = g_p1.NE13 ^ g_p1.NE13p ^ A9 ^ A9p;
    uint32_t da7  = g_p1.NE14  ^ g_p1.MJ10_X;
    uint32_t da7p = g_p1.NE14p ^ g_p1.MJ10p_X;
    g_p1.DA7    = da7;
    g_p1.DA7P   = da7p;
    g_p1.DCH13  = E13  ^ (g_p1.NE13  & g_p1.NE14);
    g_p1.DCH13p = E13p ^ (g_p1.NE13p & g_p1.NE14p);
    g_p1.DPAR0_FLIP = g_p1.DCH13 ^ g_p1.DCH13p ^ A9 ^ A9p;
    g_p1.KA6_K7  = bool_subW(A10, s0a9, 7u);
    g_p1.KA6p_K7 = bool_subW(A10p, s0a9p, 7u);
    g_p1.OUT_K7  = bool_subW(bool_addW(T1_12p, A9, 7u), bool_addW(T1_12, A9p, 7u), 7u);

    g_p1.u_eq14 = 0u;
    s12_b0(0u, 0u, 0u,0u,0u,0u,0u, 0u,0u,0u,0u,0u, 2u);
    g_p1.c_eq14 += (uint64_t)g_p1.u_eq14;
}

static void phase1_build_cores_r41(void) {
    uint64_t wh, wl, out;
    phase0_build_w16_cube_64();
    for (wh = 0ULL; wh < R41_P1_G_WIN_HI; wh++) {
        for (wl = 0ULL; wl < R41_P1_G_WIN_LO; wl++) {
            r41_tick_reset(&g_p1.t_lp0f); r41_tick_reset(&g_p1.t_lp0dz); r41_tick_reset(&g_p1.t_lp0d); r41_tick_reset(&g_p1.t_ls0f);
            r41_tick_reset(&g_p1.t_lp1f); r41_tick_reset(&g_p1.t_lp1d); r41_tick_reset(&g_p1.t_ls1f); r41_tick_reset(&g_p1.t_ls1d);
            r41_tick_reset(&g_p1.t_mpf);  r41_tick_reset(&g_p1.t_mpd);  r41_tick_reset(&g_p1.t_msd21); r41_tick_reset(&g_p1.t_msd23);
            r41_tick_reset(&g_p1.t_hpf);  r41_tick_reset(&g_p1.t_hsf);
            r41_tick_reset(&g_p1.t_hsd25); r41_tick_reset(&g_p1.t_hsd27); r41_tick_reset(&g_p1.t_hsd28); r41_tick_reset(&g_p1.t_hsd29); r41_tick_reset(&g_p1.t_hsd31);
            r41_tick64_reset(&g_p1.t_pdyn); r41_tick_reset(&g_p1.t_s1p);
            g_p1.abort_w15 = 0u; g_p1.abort_f13 = 0u;
            g_p1.c_eq14 = 0ULL;
            g_p1.c_f13_mid18 = 0ULL; g_p1.c_f13_lo11_pass = 0ULL; g_p1.c_f13_hi32 = 0ULL;
            g_p1.c_w13 = 0u; g_p1.c_w12 = 0u; g_p1.c_c1 = 0u;
            g_p1.c_rch_nodes = 0ULL;
            if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) { g_p1.abort_w15 = 1u; g_p1.abort_f13 = 1u; }
            {
                r41_w16_ctx_t w16_ctx;
                uint64_t wi;
                for (out = 0ULL; out < R41_P1_WIN_OUTERS; out += R41_W16_CUBE_K) {
                    phase1_hoist_w16_ctx(&w16_ctx);
                    for (wi = 0ULL; wi < R41_W16_CUBE_K; wi++) {
                        phase1_run_outer_from_w16(&w16_ctx, R41_W16_CUBE_64[wi]);
                    }
                }
            }
        }
    }
    phase1_sort_cores_r9h();
}

/* ===================== Phase 2: v10_b0 (t=3, c1=0) + Batcher(4096,4096) == */
/* Straight-line branchless ROM-free GF(2) inverse of sigma0 (0 loops, 0 variable shifts). */
static inline uint32_t s0_inv(uint32_t y) {
    uint32_t x = 0u, b, m;
    b = y & 1u; m = 0u - b; x ^= m & 0x185744e9u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x30ae89d2u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x615d13a4u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xdaed63a1u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x9cd03a8eu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x08fdcc39u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x11fb9872u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x23f730e4u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x5fb92521u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xbf724a42u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x57ee6948u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xafdcd290u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x76b358ecu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xf531f531u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xc36917aeu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xb78f9679u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x4615d13eu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x947ce695u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x19a4740fu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x2b1facf7u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x4e681d07u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x84877ee7u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x385344ebu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x70a689d6u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xf91a5745u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xc36917afu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xb78f967bu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x4615d13au; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x8c2ba274u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x290afdcdu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x4a42bf73u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x94857ee6u;
    return x;
}

static inline void v10_init_b0_c1z(uint32_t c0, uint32_t c2, uint32_t c3_lo, uint32_t out_w[16]) {
    out_w[10] = c3_lo; out_w[11] = c0; out_w[12] = s0_inv(0u - c0);
    out_w[13] = c2; out_w[14] = 0x80000000u; out_w[15] = 0u;
    out_w[9] = 0u - s0(out_w[10]); out_w[8] = 0u - s0(out_w[9]);
    out_w[7] = 0u - s0(out_w[8]);  out_w[6] = 0u - s0(out_w[7]);
    out_w[5] = 0u - out_w[14] - s0(out_w[6]);
    out_w[4] = 0u - out_w[13] - s0(out_w[5]);
    out_w[3] = 0u - out_w[12] - s0(out_w[4]);
    out_w[2] = 0u - out_w[11] - s0(out_w[3]);
    out_w[1] = 0u - out_w[10] - s0(out_w[2]);
    out_w[0] = 0u - s1(out_w[14]) - out_w[9] - s0(out_w[1]);
}
static inline void v10_lin_of(uint32_t x, lin15_t *o) {
    uint32_t w17 = s1(x), w19 = s1(w17), w21 = s1(w19), w23 = s1(w21);
    uint32_t w24 = w17 << 1u, w25 = s1(w23), w27 = s1(w25);
    o->w17 = w17; o->w19 = w19; o->w21 = w21; o->w23 = w23; o->w25 = w25;
    o->s1w24 = s1(w24); o->s1w25 = s1(w25); o->s1w27 = s1(w27);
    o->s0w15 = s0(x); o->s0w17 = s0(w17); o->s0w19 = s0(w19);
    o->s0w21 = s0(w21); o->s0w23 = s0(w23); o->s0w24 = s0(w24); o->s0w25 = s0(w25);
}
static void v10_hoist_batch(const uint32_t b0[16], uint32_t batch_off, v10_bh_t *bh) {
    uint32_t a=SHA256_IV[0], b=SHA256_IV[1], c=SHA256_IV[2], d=SHA256_IV[3];
    uint32_t e=SHA256_IV[4], f=SHA256_IV[5], g=SHA256_IV[6], h=SHA256_IV[7];
    #define R41_HR(R) do { uint32_t _t1 = h + S1(e) + ch32(e, f, g) + SHA256_K[(R)] + b0[(R)]; uint32_t _t2 = S0(a) + maj32(a, b, c); h=g; g=f; f=e; e=d+_t1; d=c; c=b; b=a; a=_t1+_t2; } while (0)
    R41_HR(0u); R41_HR(1u); R41_HR(2u); R41_HR(3u); R41_HR(4u); R41_HR(5u); R41_HR(6u); R41_HR(7u);
    R41_HR(8u); R41_HR(9u); R41_HR(10u); R41_HR(11u); R41_HR(12u); R41_HR(13u); R41_HR(14u);
    #undef R41_HR
    bh->a15=a; bh->b15=b; bh->c15=c; bh->e15=e; bh->f15=f; bh->g15=g;
    bh->ef15_x = e ^ f;
    bh->ab15_x = a ^ b;
    uint32_t t1_15 = h + S1(e) + ch32(e, f, g) + SHA256_K[15];
    uint32_t t2_15 = S0(a) + maj32(a, b, c);
    bh->e16_b0 = d + t1_15 + batch_off;
    bh->a16_b0 = t1_15 + t2_15 + batch_off;
    bh->c_r16 = g + SHA256_K[16];
    bh->c_r17 = f + SHA256_K[17];
    bh->c_r18 = e + SHA256_K[18];
    bh->c26 = s0(b0[11]) + b0[10];
    bh->c28 = s0(b0[13]) + b0[12];
    bh->c29 = s0(b0[14]) + b0[13];
    v10_lin_of(batch_off, &bh->lin_batch);
}
static inline void v10_hoist_sub3_fill(const v10_bh_t *bh, v10_sh_t *sh) {
    sh->xab16_lo = (sh->a16_0 ^ bh->a15) & ~M3_QHI;
    sh->xef16_lo = (sh->e16_0 ^ bh->e15) & ~M3_QHI;
    uint32_t s1_lo = S1(sh->e16_0), ch_lo = bh->f15 ^ (sh->e16_0 & bh->ef15_x);
    uint32_t s0_lo = S0(sh->a16_0), mj_lo = bh->a15 ^ ((sh->a16_0 ^ bh->a15) & bh->ab15_x);
    uint32_t t1_base = bh->c_r16 + (s1_lo & ~M3_S1M) + (ch_lo & ~M3_QHI);
    uint32_t t2_base = (s0_lo & ~M3_S0M) + (mj_lo & ~M3_QHI);
    sh->s1_lo = s1_lo; sh->s0_lo = s0_lo;
    sh->e17_base = bh->c15 + t1_base;
    sh->a17_base = t1_base + t2_base;
    uint32_t d1_0  = (s1_lo & M3_S1M) | (ch_lo & M3_QHI);
    uint32_t mj_h0 = mj_lo & M3_QHI;
    uint32_t d2_0  = (s0_lo & M3_S0M) | (mj_h0 & ~M3_OV0), d2_ov0 = mj_h0 & M3_OV0;
    sh->e17_q0     = sh->e17_base + d1_0;
    sh->a17_q0     = sh->a17_base + (d1_0 + d2_0) + d2_ov0;
    sh->c_r17_h  = bh->c_r17 + (sh->lin0.w17 & ~M3_W17);
    sh->c_r18_h  = bh->c_r18;
    sh->c_r19_h  = sh->e16_0 + SHA256_K[19] + (sh->lin0.w19 & ~M3_W19);
    sh->c26_h    = bh->c26 + (sh->lin0.s1w24 & ~M3_S1W24) + (sh->lin0.w19 & ~M3_W19);
    sh->c28_h    = bh->c28 + (sh->lin0.w21 & ~M3_W21);
    sh->c30_h    = 0x80000000u + (sh->lin0.w23 & ~M3_W23) + (sh->lin0.s0w15 & ~M3_S0W15);
    sh->c31_h    = sh->w15_0 + ((sh->lin0.w17 << 1u) & ~M3_W24);
}
static inline void v10_hoist_sub3_init0(const v10_bh_t *bh, uint32_t batch_off, v10_sh_t *sh) {
    sh->w15_0 = batch_off;
    sh->a16_0 = bh->a16_b0;
    sh->e16_0 = bh->e16_b0;
    sh->lin0  = bh->lin_batch;
    sh->c_r22_h = SHA256_K[22] + batch_off;
    sh->c29_h   = bh->c29 + batch_off;
    v10_hoist_sub3_fill(bh, sh);
}
/* Two-level Gray(bl) incremental sub-batch update (bl in 0..511, 1 bit b in 20..28 flips; zero ROM read/var shift) */
static inline void v10_hoist_sub3_inc(const v10_bh_t *bh, uint32_t diff_bl, uint32_t bl_g, v10_sh_t *sh) {
    uint32_t sd = (bl_g & diff_bl) ? (diff_bl << 20u) : (0u - (diff_bl << 20u));
    sh->w15_0 ^= diff_bl << 20u;
    sh->a16_0 += sd; sh->e16_0 += sd; sh->c_r22_h += sd; sh->c29_h += sd;
    if (diff_bl == 1u) { sh->lin0.w17 ^= 0x0000040au; sh->lin0.w19 ^= 0x02844001u; sh->lin0.w21 ^= 0xa8000002u; sh->lin0.w23 ^= 0x002b0100u; sh->lin0.w25 ^= 0xe0a00ad0u; sh->lin0.s1w24 ^= 0x05088002u; sh->lin0.s1w25 ^= 0x040a4446u; sh->lin0.s1w27 ^= 0x6aaac015u; sh->lin0.s0w15 ^= 0x00022004u; sh->lin0.s0w17 ^= 0x15028089u; sh->lin0.s0w19 ^= 0x1255c021u; sh->lin0.s0w21 ^= 0x1050aa00u; sh->lin0.s0w23 ^= 0xc0453628u; sh->lin0.s0w24 ^= 0x2a050112u; sh->lin0.s0w25 ^= 0xbf617967u; }
    else if (diff_bl == (1u << 1u)) { sh->lin0.w17 ^= 0x00000814u; sh->lin0.w19 ^= 0x05088002u; sh->lin0.w21 ^= 0x50000005u; sh->lin0.w23 ^= 0x00160200u; sh->lin0.w25 ^= 0xc1400589u; sh->lin0.s1w24 ^= 0x0a110004u; sh->lin0.s1w25 ^= 0x02458889u; sh->lin0.s1w27 ^= 0x75553008u; sh->lin0.s0w15 ^= 0x00044008u; sh->lin0.s0w17 ^= 0x2a050112u; sh->lin0.s0w19 ^= 0x24ab8042u; sh->lin0.s0w21 ^= 0x00a15400u; sh->lin0.s0w23 ^= 0x8082ec41u; sh->lin0.s0w24 ^= 0x540a0225u; sh->lin0.s0w25 ^= 0x0ac8f0eau; }
    else if (diff_bl == (1u << 2u)) { sh->lin0.w17 ^= 0x00001028u; sh->lin0.w19 ^= 0x0a110004u; sh->lin0.w21 ^= 0xa000000au; sh->lin0.w23 ^= 0x002c0400u; sh->lin0.w25 ^= 0x82800b12u; sh->lin0.s1w24 ^= 0x14220008u; sh->lin0.s1w25 ^= 0x04cbb112u; sh->lin0.s1w27 ^= 0xaeaa7010u; sh->lin0.s0w15 ^= 0x00088010u; sh->lin0.s0w17 ^= 0x540a0225u; sh->lin0.s0w19 ^= 0x49570084u; sh->lin0.s0w21 ^= 0x0142a801u; sh->lin0.s0w23 ^= 0x0105d883u; sh->lin0.s0w24 ^= 0xa814044au; sh->lin0.s0w25 ^= 0x3791a1d4u; }
    else if (diff_bl == (1u << 3u)) { sh->lin0.w17 ^= 0x00002050u; sh->lin0.w19 ^= 0x14220008u; sh->lin0.w21 ^= 0x40000015u; sh->lin0.w23 ^= 0x00180800u; sh->lin0.w25 ^= 0x0500060du; sh->lin0.s1w24 ^= 0x28440010u; sh->lin0.s1w25 ^= 0x03c66221u; sh->lin0.s1w27 ^= 0xfd545003u; sh->lin0.s0w15 ^= 0x00110020u; sh->lin0.s0w17 ^= 0xa814044au; sh->lin0.s0w19 ^= 0x92ae0109u; sh->lin0.s0w21 ^= 0x22855002u; sh->lin0.s0w23 ^= 0x02033116u; sh->lin0.s0w24 ^= 0x50280895u; sh->lin0.s0w25 ^= 0x1b29418du; }
    else if (diff_bl == (1u << 4u)) { sh->lin0.w17 ^= 0x000040a0u; sh->lin0.w19 ^= 0x28440010u; sh->lin0.w21 ^= 0x8000002au; sh->lin0.w23 ^= 0x00301000u; sh->lin0.w25 ^= 0x0a000c1au; sh->lin0.s1w24 ^= 0x50880020u; sh->lin0.s1w25 ^= 0x078cc443u; sh->lin0.s1w27 ^= 0xfaa80006u; sh->lin0.s0w15 ^= 0x00220040u; sh->lin0.s0w17 ^= 0x50280895u; sh->lin0.s0w19 ^= 0x255c0213u; sh->lin0.s0w21 ^= 0x450aa005u; sh->lin0.s0w23 ^= 0x0406622cu; sh->lin0.s0w24 ^= 0xa050112au; sh->lin0.s0w25 ^= 0x3652831bu; }
    else if (diff_bl == (1u << 5u)) { sh->lin0.w17 ^= 0x00008140u; sh->lin0.w19 ^= 0x50880020u; sh->lin0.w21 ^= 0x00000055u; sh->lin0.w23 ^= 0x00202000u; sh->lin0.w25 ^= 0x1400081cu; sh->lin0.s1w24 ^= 0xa1100040u; sh->lin0.s1w25 ^= 0x05088882u; sh->lin0.s1w27 ^= 0x55500007u; sh->lin0.s0w15 ^= 0x00440080u; sh->lin0.s0w17 ^= 0xa050112au; sh->lin0.s0w19 ^= 0x4ab80426u; sh->lin0.s0w21 ^= 0xaa15400au; sh->lin0.s0w23 ^= 0x08044448u; sh->lin0.s0w24 ^= 0x40a02255u; sh->lin0.s0w25 ^= 0x38af0413u; }
    else if (diff_bl == (1u << 6u)) { sh->lin0.w17 ^= 0x00010280u; sh->lin0.w19 ^= 0xa1100040u; sh->lin0.w21 ^= 0x000000aau; sh->lin0.w23 ^= 0x00404000u; sh->lin0.w25 ^= 0x28001038u; sh->lin0.s1w24 ^= 0x42200080u; sh->lin0.s1w25 ^= 0x0a111104u; sh->lin0.s1w27 ^= 0xaaa0000eu; sh->lin0.s0w15 ^= 0x00880100u; sh->lin0.s0w17 ^= 0x40a02255u; sh->lin0.s0w19 ^= 0x9570084cu; sh->lin0.s0w21 ^= 0x542a8014u; sh->lin0.s0w23 ^= 0x10088890u; sh->lin0.s0w24 ^= 0x814044aau; sh->lin0.s0w25 ^= 0x715e0827u; }
    else if (diff_bl == (1u << 7u)) { sh->lin0.w17 ^= 0x00020500u; sh->lin0.w19 ^= 0x42200080u; sh->lin0.w21 ^= 0x0040a154u; sh->lin0.w23 ^= 0x44809000u; sh->lin0.w25 ^= 0x5a110af4u; sh->lin0.s1w24 ^= 0x84400100u; sh->lin0.s1w25 ^= 0xa4322208u; sh->lin0.s1w27 ^= 0x556c4a17u; sh->lin0.s0w15 ^= 0x01100200u; sh->lin0.s0w17 ^= 0x814044aau; sh->lin0.s0w19 ^= 0x08e05099u; sh->lin0.s0w21 ^= 0x805d9578u; sh->lin0.s0w23 ^= 0x2c190200u; sh->lin0.s0w24 ^= 0x02808955u; sh->lin0.s0w25 ^= 0xa14b15cfu; }
    else if (diff_bl == (1u << 8u)) { sh->lin0.w17 ^= 0x00040a00u; sh->lin0.w19 ^= 0x84400100u; sh->lin0.w21 ^= 0x008142a8u; sh->lin0.w23 ^= 0x89012000u; sh->lin0.w25 ^= 0xb42215e8u; sh->lin0.s1w24 ^= 0x08800200u; sh->lin0.s1w25 ^= 0x48644410u; sh->lin0.s1w27 ^= 0xaa98342fu; sh->lin0.s0w15 ^= 0x02200400u; sh->lin0.s0w17 ^= 0x02808955u; sh->lin0.s0w19 ^= 0x11c0a132u; sh->lin0.s0w21 ^= 0x00bb2af0u; sh->lin0.s0w23 ^= 0x58320400u; sh->lin0.s0w24 ^= 0x050112aau; sh->lin0.s0w25 ^= 0x42962b9eu; }
    v10_hoist_sub3_fill(bh, sh);
}
static inline uint32_t v10_eval_lo23(const v10_bh_t *bh, const v10_sh_t *sh, const lin15_t *lq, uint32_t qhi) {
    uint32_t a16 = sh->a16_0 + qhi, e16 = sh->e16_0 + qhi;
    uint32_t xab = sh->xab16_lo | ((a16 ^ bh->a15) & M3_QHI);
    uint32_t xef = sh->xef16_lo | ((e16 ^ bh->e15) & M3_QHI);
    uint32_t a, e;
    if (qhi == 0u) {
        a = sh->a17_q0; e = sh->e17_q0; /* q==0 exact skip (0 g in r16) */
    } else {
        /* Fused r16 (OV1=0 so dt1=d1; free de/da from FA; zero t1_16/t2_16 materialized) */
        uint32_t de = (e16 ^ sh->e16_0) & M3_QHI, da = (a16 ^ sh->a16_0) & M3_QHI;
        uint32_t s1_hi = (sh->s1_lo ^ S1(de)) & M3_S1M;
        uint32_t ch_hi = (bh->f15 ^ (e16 & bh->ef15_x)) & M3_QHI;
        uint32_t d1 = s1_hi | ch_hi; /* M3_S1M & M3_QHI == 0 */
        uint32_t s0_hi = (sh->s0_lo ^ S0(da)) & M3_S0M;
        uint32_t mj_hi = (bh->a15 ^ (xab & bh->ab15_x)) & M3_QHI;
        uint32_t d2 = s0_hi | (mj_hi & ~M3_OV0), d2_ov = mj_hi & M3_OV0;
        e = sh->e17_base + d1;
        a = sh->a17_base + (d1 + d2) + d2_ov;
    }
    uint32_t b = a16, c = bh->a15, d = bh->b15, f = e16, g = bh->e15, h = bh->f15;
    uint32_t w17 = lq->w17, w19 = lq->w19, w21 = lq->w21, w23 = lq->w23, w24 = w17 << 1u, w25 = lq->w25;
    uint32_t _xn, _t1, _t2;
    #define RNDS(T1V) do { _xn = a^b; _t2 = S0(a)+((_xn&xab)^b); xab=_xn; h=g;g=f;f=e;e=d+(T1V);d=c;c=b;b=a;a=(T1V)+_t2; } while (0)
    #define RNDC(WX, KV, TZ) do { _t1 = (h+bool_add32_const((WX),(KV),(TZ)))+S1(e)+ch32(e,f,g); RNDS(_t1); } while (0)
    #define RNDK(WX, KV) do { _t1 = bool_csak32(h,(WX),(KV))+S1(e)+ch32(e,f,g); RNDS(_t1); } while (0)
    /* r17: union-mask lo_t1=lo_a17=4 invariant low bits across all q=0..7 */
    _t1 = sh->c_r17_h + (w17 & M3_W17) + S1(e) + (g ^ (e & xef)); RNDS(_t1);
    _t1 = sh->c_r18_h + S1(e) + ch32(e,f,g); RNDS(_t1);
    _t1 = sh->c_r19_h + qhi + (w19 & M3_W19) + S1(e) + ch32(e,f,g); RNDS(_t1);
    _t1 = bool_add32_const(h, 0x2de92c6fu, 0u) + S1(e) + ch32(e,f,g); RNDS(_t1);
    RNDK(w21, 0x4a7484aau);
    _t1 = h + sh->c_r22_h + qhi + S1(e) + ch32(e,f,g); RNDS(_t1);
    RNDK(w23, 0x76f988dau);
    RNDK(w24, 0x983e5152u);
    RNDK(w25, 0xa831c66du);
    /* r26 add_first: sum masked pair before adding sh->c26_h */
    uint32_t w26 = ((lq->s1w24 & M3_S1W24) + (w19 & M3_W19)) + sh->c26_h; RNDC(w26, 0xb00327c8u, 3u);
    uint32_t w27 = lq->s1w25; RNDK(w27, 0xbf597fc7u);
    uint32_t w28 = s1(w26) + sh->c28_h + (w21 & M3_W21); RNDK(w28, 0xc6e00bf3u);
    uint32_t w29 = sh->c29_h + qhi + lq->s1w27; RNDK(w29, 0xd5a79147u);
    /* r30 add_first: sum masked pair before adding sh->c30_h */
    uint32_t w30 = s1(w28) + (((w23 & M3_W23) + (lq->s0w15 & M3_S0W15)) + sh->c30_h); RNDK(w30, 0x06ca6351u);
    uint32_t w31 = s1(w29) + sh->c31_h + ((w24 & M3_W24) | qhi); RNDK(w31, 0x14292967u);
    uint32_t w32 = s1(w30) + w25 + lq->s0w17; RNDK(w32, 0x27b70a85u);
    uint32_t w33 = s1(w31) + w26 + w17;       RNDC(w33, 0x2e1b2138u, 3u);
    uint32_t w34 = s1(w32) + w27 + lq->s0w19; RNDC(w34, 0x4d2c6dfcu, 2u);
    uint32_t w35 = s1(w33) + w28 + w19;       RNDK(w35, 0x53380d13u);
    uint32_t w36 = s1(w34) + w29 + lq->s0w21; RNDC(w36, 0x650a7354u, 2u);
    uint32_t w37 = s1(w35) + w30 + w21 + lq->s0w15; RNDK(w37, 0x766a0abbu);
    uint32_t w38 = s1(w36) + w31 + lq->s0w23 + (sh->w15_0 | qhi); RNDK(w38, 0x81c2c92eu);
    uint32_t w39 = s1(w37) + w32 + w23;
    _t1 = bool_csak32(h, lq->s0w24, 0x92722c85u) + w39 + S1(e) + ch32(e,f,g);
    RNDS(_t1); /* reuses xab into r40! */
    #undef RNDK
    #undef RNDC
    #undef RNDS
    return bool_r40_a0_lo23_folded(a, b, xab, e, f, g, h, w38, w33, lq->s0w25, w24);
}

static uint32_t phase2_verify_match(uint32_t ci, uint32_t w15_b0, uint32_t *cmatch_io, uint32_t *cf5_io) {
    g_b0_w[15] = w15_b0;
    sha256_compress41(SHA256_IV, g_b0_w, g_cv1);
    uint32_t a0 = g_cv1[0], b0 = g_cv1[1], c0 = g_cv1[2], d0 = g_cv1[3];
    uint32_t e0 = g_cv1[4], f0 = g_cv1[5], g0 = g_cv1[6], h0 = g_cv1[7];
    if ((uint16_t)((a0 - K40_PLUS_IV0) >> 23u) != g_c_a0_hi9[ci]) { return 0u; }
    if (*cmatch_io >= P2_CAP_MATCH_MACRO) { return 0u; }
    (*cmatch_io)++;
    if (a0 != g_c_a0[ci]) { return 0u; }

    uint32_t a7 = g_c_s7_a7[ci], a6 = g_c_s7_a6[ci], a5 = g_c_s7_a5[ci], a4 = g_c_s7_a4[ci];
    uint32_t e7 = g_c_s7_e7[ci], e6 = g_c_s7_e6[ci], e5 = g_c_s7_e5[ci], e4 = g_c_s7_e4[ci];
    uint32_t t1_6 = a7 - (S0(a6) + maj32(a6, a5, a4));
    uint32_t a3   = e7 - t1_6;
    uint32_t t1_5 = a6 - (S0(a5) + maj32(a5, a4, a3));
    uint32_t a2   = e6 - t1_5;
    uint32_t a1   = g_c_a1[ci];
    uint32_t e3 = a3 + b0 - (S0(a2) + maj32(a2, a1, a0));
    uint32_t e2 = a2 + c0 - (S0(a1) + maj32(a1, a0, b0));
    uint32_t e1 = a1 + d0 - (S0(a0) + maj32(a0, b0, c0));
    uint32_t w6 = t1_6 - S1(e6) - ch32(e6, e5, e4) - SHA256_K[6] - e3;
    uint32_t w5 = t1_5 - S1(e5) - ch32(e5, e4, e3) - SHA256_K[5] - e2;
    uint32_t br_tag = g_c_br[ci];
    uint32_t br = br_tag & 3u, is_m2 = (br_tag >> 2u) & 1u;
    uint32_t dw15 = DW15_M6 | ((0u - is_m2) & DW15_M2_XOR_MASK);
    uint32_t db = ((br & 1u) << 21u) | (((br >> 1u) & 1u) << 25u);
    uint32_t d14 = DW14_B0 + db, d5 = 0u - d14;
    if ((uint32_t)(s0(w5 + d5) - s0(w5)) != (0u - DW13_CONST)) { return 0u; }
    if (*cf5_io >= P2_CAP_F5_MACRO) { return 0u; }
    (*cf5_io)++;

    uint32_t w4 = (e5 - a1) - e1 - S1(e4) - ch32(e4, e3, e2) - SHA256_K[4];
    uint32_t w3 = (e4 - a0) - e0 - S1(e3) - ch32(e3, e2, e1) - SHA256_K[3];
    uint32_t w2 = (e3 - b0) - f0 - S1(e2) - ch32(e2, e1, e0) - SHA256_K[2];
    uint32_t w1 = (e2 - c0) - g0 - S1(e1) - ch32(e1, e0, f0) - SHA256_K[1];
    uint32_t w0 = (e1 - d0) - h0 - S1(e0) - ch32(e0, f0, g0) - SHA256_K[0];

    g_m1_w[0]=w0; g_m1_w[1]=w1; g_m1_w[2]=w2; g_m1_w[3]=w3; g_m1_w[4]=w4; g_m1_w[5]=w5; g_m1_w[6]=w6;
    g_m1_w[7]=g_c_w7[ci]; g_m1_w[8]=g_c_w8[ci]; g_m1_w[9]=g_c_w9[ci]; g_m1_w[10]=g_c_w10[ci];
    g_m1_w[11]=g_c_w11[ci]; g_m1_w[12]=g_c_w12[ci]; g_m1_w[13]=g_c_w13[ci]; g_m1_w[14]=g_c_w14[ci]; g_m1_w[15]=g_c_w15[ci];

    g_m1p_w[0]=w0; g_m1p_w[1]=w1; g_m1p_w[2]=w2; g_m1p_w[3]=w3; g_m1p_w[4]=w4; g_m1p_w[5]=w5+d5; g_m1p_w[6]=w6;
    g_m1p_w[7]=g_m1_w[7]+g_c_dw7[ci]; g_m1p_w[8]=g_m1_w[8]+g_c_dw8[ci];
    g_m1p_w[9]=g_m1_w[9]+g_c_dw9[ci]; g_m1p_w[10]=g_m1_w[10]+g_c_dw10[ci];
    g_m1p_w[11]=g_m1_w[11]+g_c_dw11[ci]; g_m1p_w[12]=g_m1_w[12]+g_c_dw12[ci];
    g_m1p_w[13]=g_m1_w[13]+DW13_CONST; g_m1p_w[14]=g_m1_w[14]+d14;
    g_m1p_w[15]=g_m1_w[15]+dw15;

    sha256_complete_2blk_r41(g_b0_w, g_m1_w,  g_dig0);
    sha256_complete_2blk_r41(g_b0_w, g_m1p_w, g_dig1);
    uint32_t diff_d = (g_dig0[0]^g_dig1[0]) | (g_dig0[1]^g_dig1[1]) | (g_dig0[2]^g_dig1[2]) | (g_dig0[3]^g_dig1[3])
                    | (g_dig0[4]^g_dig1[4]) | (g_dig0[5]^g_dig1[5]) | (g_dig0[6]^g_dig1[6]) | (g_dig0[7]^g_dig1[7]);
    if (diff_d != 0u) { return 0u; }

    #define R41_SB(I) do { store_be32(&g_r41_out_m0[(I)*4u], g_b0_w[(I)]); store_be32(&g_r41_out_m0[64u+(I)*4u], g_m1_w[(I)]); store_be32(&g_r41_out_m1[(I)*4u], g_b0_w[(I)]); store_be32(&g_r41_out_m1[64u+(I)*4u], g_m1p_w[(I)]); } while (0)
    R41_SB(0u);  R41_SB(1u);  R41_SB(2u);  R41_SB(3u);  R41_SB(4u);  R41_SB(5u);  R41_SB(6u);  R41_SB(7u);
    R41_SB(8u);  R41_SB(9u);  R41_SB(10u); R41_SB(11u); R41_SB(12u); R41_SB(13u); R41_SB(14u); R41_SB(15u);
    #undef R41_SB
    return 1u;
}

/* 64-wide zero-pointer, zero-loop 2-arg literal-index recovery scan over [0..4095].
 * Populates g_rk_w[0..63] via compile-time literal fixed-address copies from g_{c,d}_orig[0..4095]
 * and invokes 2-arg r9k_blk64(jh, hit) (zero ABI stack spill, 0 array pointers, 0 loops,
 * 280 B .bss state). Exact 2-input DAG per 64-slot block (64 blocks/scan):
 *   64*eq24(3,008) + 64*h1/h2/has2/seen(320) + bl0/bl1/a0l/a1l(396, incl. +12 g a0l/a1l OR)
 *   + b_h1/b_h2(126) + a0h/a1h(24) + CALL_RET(1,085) = 4,959 g/block.
 * Per scan: 64*4,959 + 1,085 (outer CALL_RET) = 318,461 g/scan.
 * Both scans + ch2/bh2 dc=3 (10 g) = 636,932 g/FP.
 * Precondition: on a miss i0_out=i1_out=0 (a legal index); safe because r9k_adj_chk invokes both
 * strictly when the sorted key provably exists on both sides (!invi && vj != SENT_MRG). */
static uint32_t g_rk_a0l, g_rk_a1l, g_rk_a0h, g_rk_a1h, g_rk_seen, g_rk_has2;
static uint32_t g_rk_w[64];
#define R9K_L1(K) do { \
    uint32_t _e=((((g_rk_w[(K)])^hit)&0x00ffffffu)==0u)?1u:0u; \
    uint32_t _h1=_e&(seen^1u), _h2=_e&seen&(has2^1u); \
    has2|=_h2; seen|=_e; b_h1|=_h1; b_h2|=_h2; \
    bl0|=(0u-_h1)&(K); bl1|=(0u-_h2)&(K); \
} while (0)
#define R9K_L8(OFF) do { \
    R9K_L1((OFF)+0u); R9K_L1((OFF)+1u); R9K_L1((OFF)+2u); R9K_L1((OFF)+3u); \
    R9K_L1((OFF)+4u); R9K_L1((OFF)+5u); R9K_L1((OFF)+6u); R9K_L1((OFF)+7u); \
} while (0)
static void r9k_blk64(uint32_t jh, uint32_t hit) {
    uint32_t seen=g_rk_seen, has2=g_rk_has2, b_h1=0u, b_h2=0u, bl0=0u, bl1=0u;
    R9K_L8(0u);  R9K_L8(8u);  R9K_L8(16u); R9K_L8(24u);
    R9K_L8(32u); R9K_L8(40u); R9K_L8(48u); R9K_L8(56u);
    g_rk_a0l |= bl0; g_rk_a1l |= bl1;
    g_rk_a0h |= (0u - b_h1) & jh; g_rk_a1h |= (0u - b_h2) & jh;
    g_rk_seen = seen; g_rk_has2 = has2;
}
#undef R9K_L1
#undef R9K_L8
#define R9K_W8(ARR, B, O) do { \
    g_rk_w[(O)+0u]=(ARR)[(B)+0u]; g_rk_w[(O)+1u]=(ARR)[(B)+1u]; \
    g_rk_w[(O)+2u]=(ARR)[(B)+2u]; g_rk_w[(O)+3u]=(ARR)[(B)+3u]; \
    g_rk_w[(O)+4u]=(ARR)[(B)+4u]; g_rk_w[(O)+5u]=(ARR)[(B)+5u]; \
    g_rk_w[(O)+6u]=(ARR)[(B)+6u]; g_rk_w[(O)+7u]=(ARR)[(B)+7u]; \
} while (0)
#define R9K_C1(ARR, J) do { \
    R9K_W8(ARR,(J)*64u+0u,0u);  R9K_W8(ARR,(J)*64u+8u,8u);  \
    R9K_W8(ARR,(J)*64u+16u,16u); R9K_W8(ARR,(J)*64u+24u,24u); \
    R9K_W8(ARR,(J)*64u+32u,32u); R9K_W8(ARR,(J)*64u+40u,40u); \
    R9K_W8(ARR,(J)*64u+48u,48u); R9K_W8(ARR,(J)*64u+56u,56u); \
    r9k_blk64((J), hit); \
} while (0)
#define R9K_C4(ARR, J) do { R9K_C1(ARR,(J)+0u); R9K_C1(ARR,(J)+1u); R9K_C1(ARR,(J)+2u); R9K_C1(ARR,(J)+3u); } while (0)
#define R9K_C16(ARR, J) do { R9K_C4(ARR,(J)+0u); R9K_C4(ARR,(J)+4u); R9K_C4(ARR,(J)+8u); R9K_C4(ARR,(J)+12u); } while (0)
#define R9K_C64(ARR) do { R9K_C16(ARR,0u); R9K_C16(ARR,16u); R9K_C16(ARR,32u); R9K_C16(ARR,48u); } while (0)
static void r9k_recover_c_2slot(uint32_t hit, uint32_t *i0_out, uint32_t *i1_out, uint32_t *has2_out) {
    g_rk_a0l=0u; g_rk_a1l=0u; g_rk_a0h=0u; g_rk_a1h=0u; g_rk_seen=0u; g_rk_has2=0u;
    R9K_C64(g_c_orig);
    *i0_out = g_rk_a0l | (g_rk_a0h << 6u); *i1_out = g_rk_a1l | (g_rk_a1h << 6u); *has2_out = g_rk_has2;
}
static void r9k_recover_d_2slot(uint32_t hit, uint32_t *i0_out, uint32_t *i1_out, uint32_t *has2_out) {
    g_rk_a0l=0u; g_rk_a1l=0u; g_rk_a0h=0u; g_rk_a1h=0u; g_rk_seen=0u; g_rk_has2=0u;
    R9K_C64(g_d_orig);
    *i0_out = g_rk_a0l | (g_rk_a0h << 6u); *i1_out = g_rk_a1l | (g_rk_a1h << 6u); *has2_out = g_rk_has2;
}
#undef R9K_W8
#undef R9K_C1
#undef R9K_C4
#undef R9K_C16
#undef R9K_C64

static inline uint32_t r9k_adj_chk(uint32_t invi, uint32_t ki, uint32_t ti, uint32_t vj,
                                   uint32_t batch_off, uint32_t *cfp_io, uint32_t *cmatch_io, uint32_t *cf5_io) {
    if (!invi && !(vj >> 24u) && ki == ((vj >> 1u) & R41_K_MASK) && ti != (vj & 1u)) {
        if (*cfp_io >= P2_CAP_FP_MACRO) { return 2u; }
        (*cfp_io)++;
        uint32_t ci0, ci1, ch2, bi0, bi1, bh2;
        r9k_recover_c_2slot(ki, &ci0, &ci1, &ch2);
        r9k_recover_d_2slot(ki, &bi0, &bi1, &bh2);
        if (ci0 < g_ncores && phase2_verify_match(ci0, batch_off | (bi0 << 20u), cmatch_io, cf5_io)) { return 1u; }
        if (ch2) {
            if (*cfp_io >= P2_CAP_FP_MACRO) { return 2u; }
            (*cfp_io)++;
            if (ci1 < g_ncores && phase2_verify_match(ci1, batch_off | (bi0 << 20u), cmatch_io, cf5_io)) { return 1u; }
        }
        if (bh2) {
            if (*cfp_io >= P2_CAP_FP_MACRO) { return 2u; }
            (*cfp_io)++;
            if (ci0 < g_ncores && phase2_verify_match(ci0, batch_off | (bi1 << 20u), cmatch_io, cf5_io)) { return 1u; }
        }
        if (ch2 && bh2) {
            if (*cfp_io >= P2_CAP_FP_MACRO) { return 2u; }
            (*cfp_io)++;
            if (ci1 < g_ncores && phase2_verify_match(ci1, batch_off | (bi1 << 20u), cmatch_io, cf5_io)) { return 1u; }
        }
    }
    return 0u;
}

static uint32_t phase2_run_batch(uint32_t batch_off, const v10_bh_t *bh,
                                 uint32_t *cfp_io, uint32_t *cmatch_io, uint32_t *cf5_io) {
    v10_sh_t sh;
    uint32_t bli, prev_bl = 0u, i;
    #define Q_XOR1(L) do { (L).w17^=0x00081400u;(L).w19^=0x08800200u;(L).w21^=0x01422550u;(L).w23^=0x56025000u;(L).w25^=0x6215a155u;(L).s1w24^=0x11000400u;(L).s1w25^=0x64989820u;(L).s1w27^=0x5f0d18f9u;(L).s0w15^=0x04400800u;(L).s0w17^=0x050112aau;(L).s0w19^=0x01810264u;(L).s0w21^=0x297ec0b0u;(L).s0w23^=0x9e6c5b20u;(L).s0w24^=0x0a022554u;(L).s0w25^=0xced3c7edu; } while (0)
    #define Q_XOR2(L) do { (L).w17^=0x00102800u;(L).w19^=0x11000400u;(L).w21^=0x02844aa1u;(L).w23^=0xac040000u;(L).w25^=0x802b4282u;(L).s1w24^=0x22000800u;(L).s1w25^=0xc9311ac0u;(L).s1w27^=0xae0a31f8u;(L).s0w15^=0x08801000u;(L).s0w17^=0x0a022554u;(L).s0w19^=0x030204c8u;(L).s0w21^=0x50fdc160u;(L).s0w23^=0x14d8a301u;(L).s0w24^=0x14044aa8u;(L).s0w25^=0xc5a59edfu; } while (0)
    #define Q_XOR4(L) do { (L).w17^=0x00205000u;(L).w19^=0x22000800u;(L).w21^=0x05089542u;(L).w23^=0x58080000u;(L).w25^=0x00162505u;(L).s1w24^=0x44001000u;(L).s1w25^=0xd6222580u;(L).s1w27^=0x5645f95cu;(L).s0w15^=0x11002000u;(L).s0w17^=0x14044aa8u;(L).s0w19^=0x06040990u;(L).s0w21^=0xa1fb82c0u;(L).s0w23^=0x0bb10602u;(L).s0w24^=0x28089550u;(L).s0w25^=0x8343a8efu; } while (0)
    #define Q_STEP(QV, BLG) do { uint32_t _lo = v10_eval_lo23(bh, &sh, &lq, ((uint32_t)(QV)) << 29u); uint32_t _bi = (((uint32_t)(QV)) << 9u) | (BLG); g_d_orig[_bi] = _lo; g_d_buf[_bi] = _lo; } while (0)
    /* Peeled bli=0 + unrolled Gray(q) = 0,1,3,2,6,7,5,4 (0 qi loops, 0 diff/bli==0 branches!) */
    v10_hoist_sub3_init0(bh, batch_off, &sh);
    {
        lin15_t lq = sh.lin0;
        Q_STEP(0u, 0u); Q_XOR1(lq); Q_STEP(1u, 0u); Q_XOR2(lq); Q_STEP(3u, 0u); Q_XOR1(lq); Q_STEP(2u, 0u);
        Q_XOR4(lq); Q_STEP(6u, 0u); Q_XOR1(lq); Q_STEP(7u, 0u); Q_XOR2(lq); Q_STEP(5u, 0u); Q_XOR1(lq); Q_STEP(4u, 0u);
    }
    for (bli = 1u; bli < 512u; bli++) {
        uint32_t bl_g = bli ^ (bli >> 1u);
        v10_hoist_sub3_inc(bh, bl_g ^ prev_bl, bl_g, &sh);
        prev_bl = bl_g;
        lin15_t lq = sh.lin0;
        Q_STEP(0u, bl_g); Q_XOR1(lq); Q_STEP(1u, bl_g); Q_XOR2(lq); Q_STEP(3u, bl_g); Q_XOR1(lq); Q_STEP(2u, bl_g);
        Q_XOR4(lq); Q_STEP(6u, bl_g); Q_XOR1(lq); Q_STEP(7u, bl_g); Q_XOR2(lq); Q_STEP(5u, bl_g); Q_XOR1(lq); Q_STEP(4u, bl_g);
    }
    #undef Q_XOR1
    #undef Q_XOR2
    #undef Q_XOR4
    #undef Q_STEP
    batcher_sort_4096_d23(g_d_buf);
    #define CPY1(K) g_mrg_buf[i + (K)] = g_c_sorted[i + (K)]
    #define CPY8(B) do { CPY1((B)+0u);CPY1((B)+1u);CPY1((B)+2u);CPY1((B)+3u);CPY1((B)+4u);CPY1((B)+5u);CPY1((B)+6u);CPY1((B)+7u); } while (0)
    #define CPY64() do { CPY8(0u);CPY8(8u);CPY8(16u);CPY8(24u);CPY8(32u);CPY8(40u);CPY8(48u);CPY8(56u); } while (0)
    for (i = 0u; i < R41_M_MAX; i += 64u) { CPY64(); }
    #undef CPY1
    #undef CPY8
    #undef CPY64
    #define PCK1(K) g_mrg_buf[R41_M_MAX + i + (K)] = (g_d_buf[i + (K)] << 1u) | 1u
    #define PCK8(B) do { PCK1((B)+0u);PCK1((B)+1u);PCK1((B)+2u);PCK1((B)+3u);PCK1((B)+4u);PCK1((B)+5u);PCK1((B)+6u);PCK1((B)+7u); } while (0)
    #define PCK64() do { PCK8(0u);PCK8(8u);PCK8(16u);PCK8(24u);PCK8(32u);PCK8(40u);PCK8(48u);PCK8(56u); } while (0)
    for (i = 0u; i < R41_N_DRAWS; i += 64u) { PCK64(); }
    #undef PCK1
    #undef PCK8
    #undef PCK64
    batcher_merge_4096_4096_k25(g_mrg_buf);

    /* 10-register parity-aware streaming shift window (k_drop=1: even=9, odd=8; i+=16 8x-pair unroll, o unrolled!) */
    uint32_t w0 = R41_KEY23_SENT_MRG, w1 = R41_KEY23_SENT_MRG, w2 = R41_KEY23_SENT_MRG;
    uint32_t w3 = R41_KEY23_SENT_MRG, w4 = R41_KEY23_SENT_MRG, w5 = R41_KEY23_SENT_MRG;
    uint32_t w6 = R41_KEY23_SENT_MRG, w7 = R41_KEY23_SENT_MRG, w8 = R41_KEY23_SENT_MRG;
    #define ADJ_CHK(WV) do { uint32_t _rc = r9k_adj_chk(invi, ki, ti, (WV), batch_off, cfp_io, cmatch_io, cf5_io); if (_rc != 0u) { return _rc; } } while (0)
    #define ADJ_PAIR(OFF) do { \
        uint32_t vi, invi, ki, ti; \
        vi = g_mrg_buf[i + (OFF)]; invi = vi >> 24u; ki = (vi >> 1u) & R41_K_MASK; ti = vi & 1u; \
        ADJ_CHK(w0); ADJ_CHK(w1); ADJ_CHK(w2); ADJ_CHK(w3); ADJ_CHK(w4); ADJ_CHK(w5); ADJ_CHK(w6); ADJ_CHK(w7); ADJ_CHK(w8); \
        w8 = w7; w7 = w6; w6 = w5; w5 = w4; w4 = w3; w3 = w2; w2 = w1; w1 = w0; w0 = vi; \
        vi = g_mrg_buf[i + (OFF) + 1u]; invi = vi >> 24u; ki = (vi >> 1u) & R41_K_MASK; ti = vi & 1u; \
        ADJ_CHK(w0); ADJ_CHK(w1); ADJ_CHK(w2); ADJ_CHK(w3); ADJ_CHK(w4); ADJ_CHK(w5); ADJ_CHK(w6); ADJ_CHK(w7); \
        w8 = w7; w7 = w6; w6 = w5; w5 = w4; w4 = w3; w3 = w2; w2 = w1; w1 = w0; w0 = vi; \
    } while (0)
    for (i = 0u; i < R41_MRG_SIZE; i += 16u) {
        ADJ_PAIR(0u); ADJ_PAIR(2u); ADJ_PAIR(4u); ADJ_PAIR(6u);
        ADJ_PAIR(8u); ADJ_PAIR(10u); ADJ_PAIR(12u); ADJ_PAIR(14u);
    }
    #undef ADJ_CHK
    #undef ADJ_PAIR
    return 0u;
}

static uint32_t phase2_online_r41(void) {
    uint64_t mh, ml;
    for (mh = 0ULL; mh < R41_P2_G_MAC_HI; mh++) {
        for (ml = 0ULL; ml < R41_P2_G_MAC_LO; ml++) {
            independent_uniform_random256(g_rnd);
            uint32_t c0 = g_rnd[0], c2 = g_rnd[1], c3 = g_rnd[2], boff_mask = g_rnd[3] & 0x000fffffu;
            v10_init_b0_c1z(c0, c2, c3, g_b0_w);
            uint32_t cfp = 0u, cmatch = 0u, cf5 = 0u, batch_idx = 0u;
            do {
                uint32_t batch_off = boff_mask ^ batch_idx;
                v10_bh_t bh;
                v10_hoist_batch(g_b0_w, batch_off, &bh);
                uint32_t _brc = phase2_run_batch(batch_off, &bh, &cfp, &cmatch, &cf5);
                if (_brc == 1u) { return 1u; }
                if (_brc == 2u) { break; }
                batch_idx++;
            } while (batch_idx < (1u << 20u));
        }
    }
    return 0u;
}

/* ===================== Top-Level Entry Point ============================= */
/* C99-portable compile-time bound on total static RAM (strictly <= 1,048,576 B, leaving > 490 KiB for .text/stack). */
typedef char r41_static_ram_bound_check[
    (sizeof(g_c_a0_hi9) + sizeof(g_c_a0) + sizeof(g_c_a1) + sizeof(g_c_br) + sizeof(g_c_dw11) + sizeof(g_c_dw12)
     + sizeof(g_c_s7_a7) + sizeof(g_c_s7_a6) + sizeof(g_c_s7_a5) + sizeof(g_c_s7_a4)
     + sizeof(g_c_s7_e7) + sizeof(g_c_s7_e6) + sizeof(g_c_s7_e5) + sizeof(g_c_s7_e4)
     + sizeof(g_c_w7) + sizeof(g_c_w8) + sizeof(g_c_w9) + sizeof(g_c_w10) + sizeof(g_c_w11)
     + sizeof(g_c_w12) + sizeof(g_c_w13) + sizeof(g_c_w14) + sizeof(g_c_w15)
     + sizeof(g_c_dw7) + sizeof(g_c_dw8) + sizeof(g_c_dw9) + sizeof(g_c_dw10)
     + sizeof(g_c_orig) + sizeof(g_c_sorted) + sizeof(g_d_orig) + sizeof(g_d_buf) + sizeof(g_mrg_buf)
     + sizeof(g_ncores) + sizeof(g_p1_ins_attempts) + sizeof(g_rnd) + sizeof(g_b0_w)
     + sizeof(g_m1_w) + sizeof(g_m1p_w) + sizeof(g_cv1) + sizeof(g_cv2) + sizeof(g_dig0) + sizeof(g_dig1)
     + sizeof(g_pad_w) + sizeof(g_r41_out_m0) + sizeof(g_r41_out_m1)
     + sizeof(g_rch12) + sizeof(g_rch11) + sizeof(g_rch10) + sizeof(g_p1)
     + sizeof(g_rk_a0l) + sizeof(g_rk_a1l) + sizeof(g_rk_a0h) + sizeof(g_rk_a1h) + sizeof(g_rk_seen) + sizeof(g_rk_has2) + sizeof(g_rk_w)
     + sizeof(SHA256_IV) + sizeof(SHA256_K)) <= 600000u ? 1 : -1
];

uint32_t r41_4br_sf_r9k_v12_m4096_attack(void) {
    phase0_init_r41();
    phase1_build_cores_r41();
    return phase2_online_r41();
}
```

## 8. Embedded Calibration Summaries & Verbatim Logs
### 8.1 `M6+M2` `S12+F13` Censuses (`16,777,216` Outers + `R9j` `1,000,000`-Outer 20-Bucket Census)
```text
396e5fa2a39ed58ea0961b6076b7d10e7ff9807b47c22be9ba4d92c17bdfe1d0  s12_m6m2_16m.log
S12_M6M2_CENSUS NOUT=16777216 NT=12 wall_s=108.21 OS_SEED=4ef6d6bc789dc1eea1577f6d20b98170cae609b65527847b1e804badf2c5511d sm_tag=0x4ef6d6bc789dc1ee bad=0
BUCKETS_MEAN: lp0=286.9568 ls0=143.9767 b16p=64.0073 lp1=192.0258 ls1=256.0265 mp=192.0605 ms=256.0863 hp=15.9946 hs=304.0536 | pc0=232.0221 pc1=432.0683 pdyn=1046.0978
LEG_M6_MEAN:  lp1=96.0039 ls1=128.0201 mp=96.0149 ms=128.0212 hp=7.9879 hs=152.0002 | pc0=52.0061 pc1=168.0099 pdyn=324.0167
LEG_M2_MEAN:  lp1=96.0219 ls1=128.0064 mp=96.0457 ms=128.0651 hp=8.0067 hs=152.0534 | pc0=52.0324 pc1=168.0549 pdyn=324.1058
EQ14_M6 mean=3.996347 sd=25.8167 se=0.006303 CI99=[3.980112, 4.012582] max=5668 ge14=0 ge17=0 ds1_ok=67047575
F13_M6  lo7_pass=0.250115 (4196237) mid18_eval=1.500691 (25177422) hi32_eval=0.001954 (32780) w13_dA5z=0.00000000 (0)
EQ14_M2 mean=3.996943 sd=25.7679 se=0.006291 CI99=[3.980738, 4.013148] max=7080 ge14=0 ge17=0 ds1_ok=67057576
F13_M2  lo7_pass=0.249647 (4188388) mid18_eval=1.497884 (25130328) hi32_eval=0.001996 (33480) w13_dA5z=0.00000048 (8)
EQ14_SUM mean=7.993290 sd=41.9673 se=0.010246 CI99=[7.966898, 8.019682] ratio=2.000149x max=9201 ge14=0 ge17=0
BY_B_SHARED_0_16: B,cpair,csng,steps,pc0,pc1,pdyn
  SH B= 0 1.00000 0.00000 2.00000 0.00000 0.00000 1.99983
  SH B= 1 1.99983 0.00000 3.99965 0.00000 0.00000 3.99925
  SH B= 2 3.99925 0.00000 7.99849 0.00000 0.00000 7.99912
  SH B= 3 7.99912 0.00000 15.99825 0.00000 0.00000 15.99853
  SH B= 4 0.00000 15.99853 15.99853 7.99946 0.00000 0.00000
  SH B= 5 7.99946 0.00000 15.99892 7.99975 0.00000 0.00000
  SH B= 6 7.99975 0.00000 15.99950 0.00000 0.00000 15.99970
  SH B= 7 15.99970 0.00000 31.99939 0.00000 15.99950 0.00000
  SH B= 8 15.99950 0.00000 31.99900 15.99795 0.00000 0.00000
  SH B= 9 15.99795 0.00000 31.99590 0.00000 15.99666 0.00000
  SH B=10 15.99666 0.00000 31.99333 0.00000 0.00000 31.99200
  SH B=11 31.99200 0.00000 63.98399 31.99232 0.00000 0.00000
  SH B=12 31.99232 0.00000 63.98463 0.00000 0.00000 63.98713
  SH B=13 63.98713 0.00000 127.97425 0.00000 0.00000 127.97818
  SH B=14 0.00000 127.97818 127.97818 63.99416 0.00000 0.00000
  SH B=15 63.99416 0.00000 127.98831 0.00000 64.00729 0.00000
  SH B=16 64.00729 0.00000 128.01459 0.00000 0.00000 128.02157
BY_B_M6_17_31:
  M6 B=17 0.00000 64.01548 64.01548 0.00000 0.00000 64.00117
  M6 B=18 64.00117 0.00000 128.00235 0.00000 64.00464 0.00000
  M6 B=19 0.00000 64.00464 64.00464 0.00000 32.00276 0.00000
  M6 B=20 32.00276 0.00000 64.00552 0.00000 0.00000 64.00752
  M6 B=21 0.00000 64.00752 64.00752 0.00000 0.00000 64.00437
  M6 B=22 64.00437 0.00000 128.00875 0.00000 64.01367 0.00000
  M6 B=23 0.00000 64.01367 64.01367 16.00970 0.00000 16.00078
  M6 B=24 32.01048 0.00000 64.02097 0.00000 0.00000 64.03225
  M6 B=25 0.00000 64.03225 64.03225 16.01001 0.00000 15.99560
  M6 B=26 0.00000 32.00561 32.00561 16.00100 0.00000 0.00000
  M6 B=27 0.00000 16.00100 16.00100 0.00000 0.00000 15.98915
  M6 B=28 0.00000 15.98915 15.98915 0.00000 0.00000 15.98330
  M6 B=29 0.00000 15.98330 15.98330 3.98539 0.00000 4.00251
  M6 B=30 7.98790 0.00000 15.97581 0.00000 7.98885 0.00000
  M6 B=31 0.00000 7.98885 7.98885 0.00000 0.00000 0.00000
BY_B_M2_17_31:
  M2 B=17 0.00000 64.00609 64.00609 0.00000 0.00000 64.00797
  M2 B=18 64.00797 0.00000 128.01595 0.00000 64.00030 0.00000
  M2 B=19 0.00000 64.00030 64.00030 0.00000 32.01388 0.00000
  M2 B=20 32.01388 0.00000 64.02777 0.00000 0.00000 64.01965
  M2 B=21 0.00000 64.01965 64.01965 0.00000 0.00000 64.03017
  M2 B=22 64.03017 0.00000 128.06034 0.00000 64.04544 0.00000
  M2 B=23 0.00000 64.04544 64.04544 16.02352 0.00000 15.99199
  M2 B=24 32.01550 0.00000 64.03100 0.00000 0.00000 64.03021
  M2 B=25 0.00000 64.03021 64.03021 15.99277 0.00000 16.00650
  M2 B=26 0.00000 31.99927 31.99927 16.00990 0.00000 0.00000
  M2 B=27 0.00000 16.00990 16.00990 0.00000 0.00000 16.01089
  M2 B=28 0.00000 16.01089 16.01089 0.00000 0.00000 16.00793
  M2 B=29 0.00000 16.00793 16.00793 4.00619 0.00000 4.00050
  M2 B=30 8.00669 0.00000 16.01339 0.00000 7.99525 0.00000
  M2 B=31 0.00000 7.99525 7.99525 0.00000 0.00000 0.00000
---
b0     mean=   1.00000 sd=   0.0000 max=     1  (+2.4%=   1.024  +3.0%=   1.030  sd_win=0.000000)
lp0f   mean= 152.16337 sd= 214.3762 max=  7286  (+2.4%= 155.815  +3.0%= 156.728  sd_win=0.001157)
lp0dz  mean=  22.01488 sd=  15.9381 max=   267  (+2.4%=  22.543  +3.0%=  22.675  sd_win=0.000086)
lp0d   mean= 176.12381 sd= 305.2481 max= 14609  (+2.4%= 180.351  +3.0%= 181.408  sd_win=0.001647)
ls0f   mean= 144.02716 sd= 238.2537 max= 13112  (+2.4%= 147.484  +3.0%= 148.348  sd_win=0.001285)
lp1f   mean= 128.20478 sd= 295.3684 max= 18842  (+2.4%= 131.282  +3.0%= 132.051  sd_win=0.001593)
lp1d   mean=  64.09807 sd= 177.0089 max= 13252  (+2.4%=  65.636  +3.0%=  66.021  sd_win=0.000955)
ls1f   mean= 128.31641 sd= 317.3635 max= 20938  (+2.4%= 131.396  +3.0%= 132.166  sd_win=0.001712)
ls1d   mean= 128.19730 sd= 278.9020 max= 16836  (+2.4%= 131.274  +3.0%= 132.043  sd_win=0.001505)
mpf    mean= 128.12972 sd= 389.7859 max= 33782  (+2.4%= 131.205  +3.0%= 131.974  sd_win=0.002103)
mpd    mean=  64.03381 sd= 213.9305 max= 24040  (+2.4%=  65.571  +3.0%=  65.955  sd_win=0.001154)
msd21  mean= 128.18378 sd= 373.7929 max= 35888  (+2.4%= 131.260  +3.0%= 132.029  sd_win=0.002017)
msd23  mean= 128.08445 sd= 410.1592 max= 39104  (+2.4%= 131.158  +3.0%= 131.927  sd_win=0.002213)
hpf    mean=  16.08302 sd=  74.4038 max= 11874  (+2.4%=  16.469  +3.0%=  16.566  sd_win=0.000401)
hsf    mean=  64.04587 sd= 229.3551 max= 20500  (+2.4%=  65.583  +3.0%=  65.967  sd_win=0.001237)
hsd25  mean= 127.99864 sd= 438.6655 max= 42360  (+2.4%= 131.071  +3.0%= 131.839  sd_win=0.002367)
hsd27  mean=  32.14579 sd= 124.6740 max= 16317  (+2.4%=  32.917  +3.0%=  33.110  sd_win=0.000673)
hsd28  mean=  32.20746 sd= 133.5823 max= 24338  (+2.4%=  32.980  +3.0%=  33.174  sd_win=0.000721)
hsd29  mean=  32.14835 sd= 138.0417 max= 18744  (+2.4%=  32.920  +3.0%=  33.113  sd_win=0.000745)
hsd31  mean=  16.08265 sd=  80.6754 max= 12940  (+2.4%=  16.469  +3.0%=  16.565  sd_win=0.000435)
pdyn   mean= 631.69404 sd=1504.6284 max=160300  (+2.4%= 646.855  +3.0%= 650.645  sd_win=0.008117)
s1p    mean= 457.70954 sd= 948.0570 max= 76376  (+2.4%= 468.695  +3.0%= 471.441  sd_win=0.005115)
w15_tot_mean=1713.28931 eq14=8.041875 m18=0.504725 lo11=0.059249 h32=0.003924 w13=0.000000 rch=0.000000 nc=0.000000
```
*(Compact `calib_s12_m6m2_r9g.c` SHA-256: `2d8d75a47fc2a4b98735e4a40444da5a0e1b0f7a0119b99b0afe6cb5cf26fe90`. Phase-1 is unchanged between `R9j` and `R9k_v9` except `ring4096` exact-period counters, `g_c_orig`/`g_c_sorted` `W=25`, `g_c_a0_hi9`, and `DC-1`/`DC-27` `0`-gate algebraic simplifications.)*

Exact offline exhaustive `2^32` fiber counts over `W[12]` (`F12_EX[tw][di]`) and `W[11]` (`F11_M6[tw]`, `F11_M2[tw]`, `16` `ds1_15` classes per `tw`), reproduced verbatim from `calib_ho_r9e.c` / `calib_ho_m2.c` (`analyze_calib.py` / `analyze_m6m2_r9g.py`; *offline exhaustive counts, not reproduced by `experiments/`*):

| `tw` | `dw11` | `\|W16\|` | `F12_EX[tw][0..3]` (`di=0,1,2,3`) | `sum(F12_EX[tw])` | `F11_M6[tw]` (`sum / 16`) | `F11_M2[tw]` (`sum / 16`) | `w6[tw]` | `w2[tw]` |
|---:|---|---:|---|---:|---:|---:|---:|---:|
| `0` | `0c03b9a8` | `64` | `2485568, 1200128, 2485568, 1200128` | `7371392` | `2156032` (`134752`) | `2156544` (`134784`) | `15892957036544` | `15896731189248` |
| `1` | `0c03c9a8` | `64` | `1202176, 1356672, 1202176, 1356672` | `5117696` | `2153472` (`134592`) | `2153472` (`134592`) | `11020815040512` | `11020815040512` |
| `2` | `ec03b968` | `96` | `1386304, 1200128, 1386304, 1200128` | `5172864` | `2153472` (`134592`) | `2162688` (`135168`) | `11139617783808` | `11187290898432` |
| `3` | `ec03c968` | `96` | `1202176, 1457728, 1202176, 1457728` | `5319808` | `2154112` (`134632`) | `2163840` (`135240`) | `11459462250496` | `11511213342720` |

*(Exact arithmetic reproduction from those 12 integers: `sum(w6) = 49512852111360`, `sum(w2) = 49616050470912`, `sum(w6)/w6[0] = 3.115395832 -> 3.11540x`, `sum(w2)/w6[0] = 3.121889171 -> 3.12189x`, `P1_MULT_M6M2 = (sum(w6)+sum(w2))/w6[0] = 6.237285003 -> 6.23729x`, `AVG_MULT_PER_EQ14 = 3.118642502 -> 3.11864x`, matching the census summaries in Sec. 8.3-8.4 to 6 significant figures. Provenance of the two `verify_r41_stats_bounds.py` `lam_eff` constants: `235884544.0 = 128 * avg(F12_EX[0]) = 128 * (2485568+1200128+2485568+1200128)/4 = 128 * 1,842,848`, and `3.00606162e-10 = SUM_4BR(F_11 * F_10 | SUPER, F_14_sub0)` (exact offline `2^32` fiber product sum over `W[11]/W[10]` across the 4 branches entering `eq14`). Note: `p_4k_2d - 0.39 = 0.007348` corresponds to `2.48%` of `lam_eff` or `0.0354 b` of `q`.)*

### 8.2 `Wave-27b` OS-Seeded ChaCha20-CTR `H5` (`W9/W8 n=65,536` + `W7 n=262,144`/Mode, Option B `ke=16, sb=2`)
```text
H5_W98_RUN isa=AVX512F_vpternlogd prng=ChaCha20-RFC8439-CTR KAT=OK panel=70 start=0 N=24576 NT=11 seed=4a00075759c5f0a361ce353901e7ea8d6a975ede1939faa02d365db7f04d1dc1 wall_s=1284.42
STAT_W9 n=24576 cap=64 E_SB=8.012 max=3535 E_inv=0.332765 kept=0.997037 sd=0.039284 se=0.000251 MP99=0.995719 MP99_b4=0.995487
STAT_W8 n=24576 cap=64 E_SB=9.523 max=3002 E_inv=0.302162 kept=0.995497 sd=0.047825 se=0.000305 MP99=0.994000 MP99_b4=0.993746
---
H5_W98_RUN isa=AVX2_unroll2 prng=ChaCha20-RFC8439-CTR KAT=OK panel=71 start=0 N=31744 NT=64 seed=8239785f7bd05dd1cde24c90a34ab94598b59fba454c8a9d09fc8e45399056a0 wall_s=2486.13
STAT_W9 n=31744 cap=64 E_SB=7.741 max=1200 E_inv=0.334150 kept=0.997336 sd=0.036392 se=0.000204 MP99=0.996282 MP99_b4=0.996098
STAT_W8 n=31744 cap=64 E_SB=9.520 max=2254 E_inv=0.303402 kept=0.995383 sd=0.048151 se=0.000270 MP99=0.994114 MP99_b4=0.993904
---
H5_W98_RUN isa=AVX512F_vpternlogd prng=ChaCha20-RFC8439-CTR KAT=OK panel=73 start=0 N=9216 NT=24 seed=ce10f0cecf9d22f69f3648e016cf3520f40400fed334d769e28a4946d88288a6 wall_s=346.58
STAT_W9 n=9216 cap=64 E_SB=7.655 max=299 E_inv=0.328965 kept=0.997880 sd=0.029921 se=0.000312 MP99=0.995524 MP99_b4=0.995048
STAT_W8 n=9216 cap=64 E_SB=9.562 max=548 E_inv=0.302670 kept=0.995450 sd=0.048896 se=0.000509 MP99=0.992450 MP99_b4=0.991895
---
H5_W7_FAST_RUN prng=ChaCha20-RFC8439-CTR KAT=OK solver=GF2_z0_carry_exact neg=0xf6020000 panel=50 seed=35ed04f65524accb210db6ab60eafcc22f2dae6d260feaad6171e4132396f74b N=262144 NT=24 wall_s=114.16
STAT_W7 n=262144 cap=128 E_ds0=8696323.9 E_SB=9204.323 max=524480 E_inv=0.073130 kept=0.799398 sd=0.370203 se=0.000723 MP99=0.796997 MP99_b3=0.796755 MP99_b4=0.796695
STAT_W7 n=262144 cap=256 E_ds0=8696323.9 E_SB=9204.323 max=524480 E_inv=0.073130 kept=0.835075 sd=0.349416 se=0.000682 MP99=0.832806 MP99_b3=0.832577 MP99_b4=0.832520
STAT_W7 n=262144 cap=512 E_ds0=8696323.9 E_SB=9204.323 max=524480 E_inv=0.073130 kept=0.858456 sd=0.331506 se=0.000647 MP99=0.856301 MP99_b3=0.856083 MP99_b4=0.856029
STAT_W7 n=262144 cap=1024 E_ds0=8696323.9 E_SB=9204.323 max=524480 E_inv=0.073130 kept=0.875217 sd=0.314981 se=0.000615 MP99=0.873167 MP99_b3=0.872959 MP99_b4=0.872908
STAT_W7 n=262144 cap=2048 E_ds0=8696323.9 E_SB=9204.323 max=524480 E_inv=0.073130 kept=0.889095 sd=0.296644 se=0.000579 MP99=0.887162 MP99_b3=0.886965 MP99_b4=0.886917
STAT_W7 n=262144 cap=4096 E_ds0=8696323.9 E_SB=9204.323 max=524480 E_inv=0.073130 kept=0.903750 sd=0.273328 se=0.000534 MP99=0.901965 MP99_b3=0.901784 MP99_b4=0.901739
STAT_W7 n=262144 cap=8192 E_ds0=8696323.9 E_SB=9204.323 max=524480 E_inv=0.073130 kept=0.921243 sd=0.242876 se=0.000474 MP99=0.919651 MP99_b3=0.919489 MP99_b4=0.919449
---
H5_W7_FAST_RUN prng=ChaCha20-RFC8439-CTR KAT=OK solver=GF2_z0_carry_exact neg=0x06020000 panel=60 seed=8f512606938d0fb6c1c40a59b4842a4068eb276cc37a5c724be8227fd03fc637 N=262144 NT=24 wall_s=236.87
STAT_W7 n=262144 cap=128 E_ds0=8661959.1 E_SB=9253.641 max=524480 E_inv=0.058528 kept=0.736439 sd=0.395614 se=0.000773 MP99=0.733877 MP99_b3=0.733618 MP99_b4=0.733554
STAT_W7 n=262144 cap=256 E_ds0=8661959.1 E_SB=9253.641 max=524480 E_inv=0.058528 kept=0.794029 sd=0.368005 se=0.000719 MP99=0.791643 MP99_b3=0.791402 MP99_b4=0.791342
STAT_W7 n=262144 cap=512 E_ds0=8661959.1 E_SB=9253.641 max=524480 E_inv=0.058528 kept=0.837535 sd=0.340833 se=0.000666 MP99=0.835321 MP99_b3=0.835097 MP99_b4=0.835042
STAT_W7 n=262144 cap=1024 E_ds0=8661959.1 E_SB=9253.641 max=524480 E_inv=0.058528 kept=0.868371 sd=0.317244 se=0.000620 MP99=0.866307 MP99_b3=0.866098 MP99_b4=0.866046
STAT_W7 n=262144 cap=2048 E_ds0=8661959.1 E_SB=9253.641 max=524480 E_inv=0.058528 kept=0.888871 sd=0.296195 se=0.000579 MP99=0.886941 MP99_b3=0.886745 MP99_b4=0.886696
STAT_W7 n=262144 cap=4096 E_ds0=8661959.1 E_SB=9253.641 max=524480 E_inv=0.058528 kept=0.904466 sd=0.272659 se=0.000533 MP99=0.902685 MP99_b3=0.902504 MP99_b4=0.902459
STAT_W7 n=262144 cap=8192 E_ds0=8661959.1 E_SB=9253.641 max=524480 E_inv=0.058528 kept=0.921663 sd=0.242544 se=0.000474 MP99=0.920073 MP99_b3=0.919911 MP99_b4=0.919871
---
ff49aecb7ed78f3e091b9ee28e4d2e91bfb2e981e4e4f3a69de583a5d397addf  w7_m6_262k.txt
0939984c20ae4944fc220c0a44b5fc24b861fcb139389d16f3cb2ddd803b0432  w7_m6_262k.log
a0d27d8d7745278c87e0d40f147c942a9af98506959212de420d356d5a0a8fff  w7_m2_ind_262k.txt
d91d4945ede0356f25a6dd97f56d00645130f6c73398b5300deafa89a6e4d9b6  w7_m2_ind_262k.log
---
a4d60403aa6a2a9876180fcb619196d19fda45ddad2b1ed326c7a45fdc8e826b  calib_h5_w98_simd.c
94a2b24679e37f70dead1493f4d08551d33c405cfb71e6a5c024e47690c095a2  w98_ip_24576.txt
c65629347a7548810f5f537de63b57d3b74c1ca67e2c04aa934e416b07698c54  w98_ip_24576.log
---
a4d60403aa6a2a9876180fcb619196d19fda45ddad2b1ed326c7a45fdc8e826b  calib_h5_w98_simd.c
d572a2d17544898ed3164384086df8a78e5187b85baaf7b6980b1e4ac85e120d  w98_cent_31744.txt
fd4509a5cd6ce4f01c2cf217010cede9d3cd17af59a41c05b11016a51c428af5  w98_cent_31744.log
---
a4d60403aa6a2a9876180fcb619196d19fda45ddad2b1ed326c7a45fdc8e826b  calib_h5_w98_simd.c
b9b279975aef540ddf99b94346e02a9766c81a4e180d7e4ae1e616929ff42300  w98_ip2_9216.txt
e4d6ddfff612e87fcca14d15ef60bd753bc122cb68d819af4ac7219a33d2fec9  w98_ip2_9216.log
```
*(Full `calib_h5_w98_simd.c` SHA-256: `a4d60403aa6a2a9876180fcb619196d19fda45ddad2b1ed326c7a45fdc8e826b`; `calib_h5_w7_fast_r9i.c` SHA-256: `d96ab9db9d516fc828f2dd1f7cb3cf510ae648ef9abdc20ec632ac110a6083b6`. Raw `H5_b4=0.878885`; Option B `ke=16, sb=2`: `W9_64` `pt=0.996817, b4=0.996005`; `W8_64` `pt=0.994715, b4=0.993732`; `W7_M6_2048` `pt=0.888291, b4=0.886103`; `W7_M2_ind_2048` `pt=0.888210, b4=0.886027` -> **`H5_c = 0.876993`**, **`H5_RES = 0.876`**, `EB_c = 13.5150`, `FN_W7 = 182.1995`, 3-stage GW `F_N = 194.55` [`>= 194.5238`], `44` atoms.)*

Exact Option B (`ke=16, sb=2`) compact multiplicity histograms (`v:count`):
- `W9_H_BIN` (`40` bins, `n=65,536`): `1:8263,2:11298,3:6758,4:8500,5:4476,6:4370,7:2669,8:3520,9:1918,10:1876,11:1202,12:1449,13:857,14:863,15:535,16:963,20:1799,24:1058,28:707,32:549,40:664,48:361,56:236,64:137,80:172,96:97,112:67,128:30,160:53,192:29,224:22,256:7,320:15,384:5,448:4,512:1,640:2,768:1,1280:2,3584:1`
- `W8_H_BIN` (`42` bins, `n=65,536`): `1:7034,2:10366,3:5656,4:8288,5:4173,6:4278,7:2583,8:3910,9:2029,10:2111,11:1265,12:1693,13:930,14:998,15:686,16:1334,20:2283,24:1436,28:858,32:787,40:938,48:524,56:320,64:233,80:260,96:147,112:123,128:68,160:73,192:43,224:30,256:20,320:23,384:12,448:9,512:7,640:2,768:2,1024:1,1536:1,2560:1,3072:1`
- `W7_M6_H_BIN` (`77` bins, `n=262,144`): `1:2087,2:6905,3:1637,4:15214,5:616,6:4361,7:806,8:24463,9:487,10:1526,11:414,12:6923,13:529,14:1962,15:663,16:28704,20:3215,24:8991,28:3620,32:24379,40:3814,48:8780,56:3900,64:19135,80:3245,96:6517,112:2930,128:11099,160:2050,192:4195,224:1667,256:5694,320:1489,384:2647,448:1198,512:3176,640:1115,768:1785,896:873,1024:2038,1280:689,1536:912,1792:576,2048:1635,2560:429,3072:457,3584:276,4096:1942,5120:482,6144:276,7168:166,8192:2628,10240:841,12288:275,14336:154,16384:3202,20480:1421,24576:283,28672:313,32768:3569,40960:1997,49152:346,57344:411,65536:3335,81920:2117,98304:279,114688:375,131072:2535,163840:1810,196608:218,229376:353,262144:1443,327680:934,393216:80,458752:189,524288:346,655360:1`
- `W7_M2_H_BIN` (`77` bins, `n=262,144`): `1:1764,2:5063,3:1199,4:11187,5:494,6:2874,7:734,8:19797,9:427,10:1221,11:438,12:4462,13:525,14:1652,15:603,16:26531,20:2109,24:6452,28:2683,32:25772,40:2623,48:6927,56:2578,64:21170,80:2478,96:6262,112:2266,128:14114,160:1985,192:5177,224:1673,256:10661,320:1552,384:4230,448:1235,512:8331,640:1279,768:3165,896:978,1024:6191,1280:855,1536:1875,1792:582,2048:4181,2560:376,3072:599,3584:305,4096:2467,5120:423,6144:239,7168:166,8192:2684,10240:719,12288:302,14336:192,16384:3310,20480:1196,24576:351,28672:262,32768:3779,40960:1540,49152:380,57344:334,65536:3783,81920:1737,98304:320,114688:348,131072:2973,163840:1486,196608:240,229376:316,262144:1621,327680:759,393216:94,458752:150,524288:333,655360:5`

### 8.3 Fresh OS-Seeded `M6` `ho4096` Panel (`calib_ho_r9e.c`, `458,752` Total Cores)
*(Unconditional `Y_clip` bound: every sample is truncated via `Y_clip = min(Y, 2^-122)` (`clip=` logs truncated hits, e.g. `43, 39, 46, 56` in `tw=0`), so `0 <= Y_clip <= Y` a.s., making Maurer-Pontil on `Y_clip` an unconditional LCB on `E[Y_clip] <= E[Y]` without assuming `Y <= 2^-122`.)*
```text
8aad48e8758d1223b5e0ff2f638df26563561ef4d1f94300d4ef7cb41a18f4fd  ho_r9e_sm64.csv
bb505ab75125ca42f7ed1579b6de461a800ad9193dbb5744569a59449c57dd81  ho_r9e_cc20.csv
af556be2f3fe0710078dc5fa5fffd6e8e4233b38030acf55a8ffc138a996ced8  ho_r9e.log
```
```text
HO_R9E mode=both NC_sm=24576 NC_cc=4096 NT=40 OS_SEED=eb54ef0426b04118c307cfaaa29fa5252b3fcd2368848a13bb05de917e905c06

=== PANEL SM64 (NC=24576/cell, 16 cells = 393216 cores, NT=40, sm_tag=0xeb54ef0426b04118) ===
CELL SM64 tw=0 di=0 n=24576 nz=448 clip=43 sy=1.624635428259689e-33 vy=1.131263278515897e-75 q_pt=2^-123.50803 c16=2^-123.53060 c192=2^-123.53433 cv=0.5088
CELL SM64 tw=0 di=1 n=24576 nz=450 clip=39 sy=1.611295305458788e-33 vy=1.123186123733335e-75 q_pt=2^-123.51984 c16=2^-123.54261 c192=2^-123.54636 cv=0.5112
CELL SM64 tw=0 di=2 n=24576 nz=435 clip=46 sy=1.642955702559398e-33 vy=1.155377244994015e-75 q_pt=2^-123.49166 c16=2^-123.51437 c192=2^-123.51809 cv=0.5084
CELL SM64 tw=0 di=3 n=24576 nz=458 clip=56 sy=1.641132673950350e-33 vy=1.164407497411276e-75 q_pt=2^-123.49301 c16=2^-123.51607 c192=2^-123.51981 cv=0.5110
TW0_SM64 0c03b9a8: wmean=2^-123.50195 (1.0000x) s16=2^-123.52468 s192=2^-123.52841 s192k=2^-123.53160 cv=0.5099
CELL SM64 tw=1 di=0 n=24576 nz=465 clip=1 sy=1.290638959793715e-33 vy=7.043787262233822e-76 q_pt=2^-123.84050 c16=2^-123.86333 c192=2^-123.86730 cv=0.5054
CELL SM64 tw=1 di=1 n=24576 nz=475 clip=2 sy=1.290628496595157e-33 vy=7.063786475070812e-76 q_pt=2^-123.84051 c16=2^-123.86337 c192=2^-123.86734 cv=0.5061
CELL SM64 tw=1 di=2 n=24576 nz=458 clip=1 sy=1.291700815580728e-33 vy=7.115775111563018e-76 q_pt=2^-123.83931 c16=2^-123.86222 c192=2^-123.86620 cv=0.5075
CELL SM64 tw=1 di=3 n=24576 nz=441 clip=1 sy=1.295120757486358e-33 vy=7.154533882127454e-76 q_pt=2^-123.83550 c16=2^-123.85840 c192=2^-123.86237 cv=0.5076
TW1_SM64 0c03c9a8: wmean=2^-123.83889 (0.7917x) s16=2^-123.86177 s192=2^-123.86575 s192k=2^-123.86916 cv=0.5066
CELL SM64 tw=2 di=0 n=24576 nz=424 clip=6 sy=1.192575615156146e-33 vy=8.682021337962496e-76 q_pt=2^-123.95440 c16=2^-123.98150 c192=2^-123.98613 cv=0.6072
CELL SM64 tw=2 di=1 n=24576 nz=454 clip=7 sy=1.184545357992254e-33 vy=8.583768063102241e-76 q_pt=2^-123.96411 c16=2^-123.99130 c192=2^-123.99595 cv=0.6079
CELL SM64 tw=2 di=2 n=24576 nz=431 clip=6 sy=1.180620334441942e-33 vy=8.481843536789981e-76 q_pt=2^-123.96895 c16=2^-123.99604 c192=2^-124.00068 cv=0.6062
CELL SM64 tw=2 di=3 n=24576 nz=487 clip=6 sy=1.180733774944825e-33 vy=8.686321658721648e-76 q_pt=2^-123.96878 c16=2^-123.99617 c192=2^-124.00086 cv=0.6134
TW2_SM64 ec03b968: wmean=2^-123.96387 (0.7260x) s16=2^-123.99106 s192=2^-123.99571 s192k=2^-123.99970 cv=0.6087
CELL SM64 tw=3 di=0 n=24576 nz=460 clip=0 sy=9.679370685138759e-34 vy=5.919636648680916e-76 q_pt=2^-124.25560 c16=2^-124.28400 c192=2^-124.28901 cv=0.6177
CELL SM64 tw=3 di=1 n=24576 nz=433 clip=0 sy=9.685308376776524e-34 vy=5.915670831114647e-76 q_pt=2^-124.25472 c16=2^-124.28309 c192=2^-124.28810 cv=0.6172
CELL SM64 tw=3 di=2 n=24576 nz=440 clip=0 sy=9.754575895922108e-34 vy=6.001057241801131e-76 q_pt=2^-124.24444 c16=2^-124.27277 c192=2^-124.27777 cv=0.6172
CELL SM64 tw=3 di=3 n=24576 nz=456 clip=0 sy=9.735378370278852e-34 vy=5.943133115216083e-76 q_pt=2^-124.24728 c16=2^-124.27556 c192=2^-124.28055 cv=0.6154
TW3_SM64 ec03c968: wmean=2^-124.25055 (0.5952x) s16=2^-124.27889 s192=2^-124.28390 s192k=2^-124.28821 cv=0.6169
SUMMARY_SM64 (1463.68s): P1_mult=3.11540x eff_yield=2.48703x mix_pt=2^-123.82694 mix_16w=2^-123.85158 mix_192w=2^-123.85577 mix_192k=2^-123.85937 mix_4k=2^-123.86381 cv_mix=0.585142 pool_sy=2.031204655503097e-32 pool_vy=9.209168548914954e-76

=== PANEL CC20 (NC=4096/cell, 16 cells = 65536 cores, NT=40, sm_tag=0xeb54ef0426b04118) ===
CELL CC20 tw=0 di=0 n=4096 nz=88 clip=9 sy=2.695708582401364e-34 vy=1.087915842131588e-75 q_pt=2^-123.51430 c16=2^-123.58072 c192=2^-123.59371 cv=0.5012
CELL CC20 tw=0 di=1 n=4096 nz=90 clip=7 sy=2.654206808979192e-34 vy=1.111652366915548e-75 q_pt=2^-123.53669 c16=2^-123.60468 c192=2^-123.61797 cv=0.5145
CELL CC20 tw=0 di=2 n=4096 nz=67 clip=12 sy=2.732246804762143e-34 vy=1.157888232717133e-75 q_pt=2^-123.49420 c16=2^-123.56188 c192=2^-123.57492 cv=0.5101
CELL CC20 tw=0 di=3 n=4096 nz=78 clip=5 sy=2.708268404001785e-34 vy=1.124211728498194e-75 q_pt=2^-123.50797 c16=2^-123.57448 c192=2^-123.58753 cv=0.5071
TW0_CC20 0c03b9a8: wmean=2^-123.51007 (1.0000x) s16=2^-123.57718 s192=2^-123.59025 s192k=2^-123.60175 cv=0.5083
CELL CC20 tw=1 di=0 n=4096 nz=74 clip=0 sy=2.152320680663289e-34 vy=7.079374021171897e-76 q_pt=2^-123.83966 c16=2^-123.91100 c192=2^-123.92568 cv=0.5063
CELL CC20 tw=1 di=1 n=4096 nz=81 clip=0 sy=2.143304326735540e-34 vy=7.365565486303482e-76 q_pt=2^-123.84572 c16=2^-123.91834 c192=2^-123.93323 cv=0.5187
CELL CC20 tw=1 di=2 n=4096 nz=71 clip=0 sy=2.138458787846009e-34 vy=6.777014840240943e-76 q_pt=2^-123.84898 c16=2^-123.91975 c192=2^-123.93437 cv=0.4986
CELL CC20 tw=1 di=3 n=4096 nz=75 clip=1 sy=2.139945993529260e-34 vy=7.075880068550895e-76 q_pt=2^-123.84787 c16=2^-123.91973 c192=2^-123.93450 cv=0.5092
TW1_CC20 0c03c9a8: wmean=2^-123.84563 (0.7925x) s16=2^-123.91731 s192=2^-123.93205 s192k=2^-123.94514 cv=0.5082
CELL CC20 tw=2 di=0 n=4096 nz=85 clip=4 sy=1.970473316553750e-34 vy=9.122683764278044e-76 q_pt=2^-123.96672 c16=2^-124.05228 c192=2^-124.06952 cv=0.6278
CELL CC20 tw=2 di=1 n=4096 nz=84 clip=2 sy=1.966569006034645e-34 vy=8.740513099280268e-76 q_pt=2^-123.96958 c16=2^-124.05404 c192=2^-124.07112 cv=0.6158
CELL CC20 tw=2 di=2 n=4096 nz=75 clip=0 sy=2.041403227239446e-34 vy=9.107782282888955e-76 q_pt=2^-123.91599 c16=2^-123.99817 c192=2^-124.01476 cv=0.6055
CELL CC20 tw=2 di=3 n=4096 nz=78 clip=2 sy=2.034738638066444e-34 vy=8.929120633610926e-76 q_pt=2^-123.92034 c16=2^-124.00259 c192=2^-124.01915 cv=0.6015
TW2_CC20 ec03b968: wmean=2^-123.94281 (0.7409x) s16=2^-124.02642 s192=2^-124.04328 s192k=2^-124.05822 cv=0.6127
CELL CC20 tw=3 di=0 n=4096 nz=71 clip=0 sy=1.612996438701748e-34 vy=5.729994765208584e-76 q_pt=2^-124.25581 c16=2^-124.34527 c192=2^-124.36418 cv=0.6079
CELL CC20 tw=3 di=1 n=4096 nz=83 clip=0 sy=1.613765498021731e-34 vy=6.043329613644627e-76 q_pt=2^-124.25512 c16=2^-124.34612 c192=2^-124.36527 cv=0.6240
CELL CC20 tw=3 di=2 n=4096 nz=65 clip=0 sy=1.604008266840928e-34 vy=5.826297093549875e-76 q_pt=2^-124.26387 c16=2^-124.35434 c192=2^-124.37345 cv=0.6164
CELL CC20 tw=3 di=3 n=4096 nz=86 clip=0 sy=1.622411654237688e-34 vy=5.777134599505795e-76 q_pt=2^-124.24742 c16=2^-124.33658 c192=2^-124.35541 cv=0.6068
TW3_CC20 ec03c968: wmean=2^-124.25513 (0.5966x) s16=2^-124.34516 s192=2^-124.36416 s192k=2^-124.38111 cv=0.6137
SUMMARY_CC20 (698.71s): P1_mult=3.11540x eff_yield=2.49901x mix_pt=2^-123.82813 mix_16w=2^-123.90359 mix_192w=2^-123.91882 mix_192k=2^-123.93230 mix_4k=2^-123.94946 cv_mix=0.584251 pool_sy=3.383082643461496e-33 pool_vy=9.176360764426656e-76
```
*(Full `calib_ho_r9e.c` SHA-256: `98cb62c11534b8d767956f3a2e6ae0fe98875b3cf31276f53a0784e73563d8ce`.)*

### 8.4 Fresh OS-Seeded `M2` `ho4096` & `Wave-27c` `CC20` `524,288`-Core Expansion (`655,360` Pooled `CC20` + `786,432` `SM64` = `1,441,792` Cores)
```text
3b77b3ebfe6989aa349e82a9e7d087cfcc47220faf29f16aa8f8dbbb71aef80f  ho_m2_sm64.csv
8c93c2c8099ab733f0f4e77181721217d78d3dc1afbceeca3054178eaf099f22  ho_m2_sm64_393k.log
510b2fadf23af7fa279acf3bb815682f62e79d995956d00755e5216d65969e53  ho_m2_cc20.csv
aad49d982dacb67895d5f7955e4101acc2ffe1cd081cf464dc7d2393e159a187  ho_m2_cc20_65k.log
```
```text
HO_M2 mode=sm64 NC_sm=24576 NC_cc=0 NT=20 OS_SEED=8f95885b522ad697013999f9274c4c5938bdfea8159f1eb0cb169daab58c4ba9

=== PANEL M2_SM64 (NC=24576/cell, 16 cells = 393216 cores, NT=20, sm_tag=0x8f95885b522ad697) ===
CELL M2_SM64 tw=0 di=0 n=24576 nz=454 clip=39 sy=1.620601015630804e-33 vy=1.116925512518947e-75 q_pt=2^-123.51163 c16=2^-123.53412 c192=2^-123.53784 cv=0.5068
CELL M2_SM64 tw=0 di=1 n=24576 nz=456 clip=42 sy=1.611892372188239e-33 vy=1.126123615648861e-75 q_pt=2^-123.51930 c16=2^-123.54209 c192=2^-123.54585 cv=0.5116
CELL M2_SM64 tw=0 di=2 n=24576 nz=417 clip=46 sy=1.635271624169888e-33 vy=1.145621452629002e-75 q_pt=2^-123.49831 c16=2^-123.52116 c192=2^-123.52489 cv=0.5087
CELL M2_SM64 tw=0 di=3 n=24576 nz=398 clip=56 sy=1.638913063638707e-33 vy=1.144194397952420e-75 q_pt=2^-123.49498 c16=2^-123.51789 c192=2^-123.52160 cv=0.5072
M2_TW0_SM64 0c03b9a8: wmean=2^-123.50565 (1.0000x) s16=2^-123.52838 s192=2^-123.53211 s192k=2^-123.53529 cv=0.5086
CELL M2_SM64 tw=1 di=0 n=24576 nz=446 clip=1 sy=1.295555409308302e-33 vy=7.275380621940155e-76 q_pt=2^-123.83501 c16=2^-123.85806 c192=2^-123.86206 cv=0.5117
CELL M2_SM64 tw=1 di=1 n=24576 nz=444 clip=1 sy=1.292486372503839e-33 vy=7.070606922723598e-76 q_pt=2^-123.83844 c16=2^-123.86127 c192=2^-123.86524 cv=0.5056
CELL M2_SM64 tw=1 di=2 n=24576 nz=452 clip=1 sy=1.296572100423247e-33 vy=7.277869230126239e-76 q_pt=2^-123.83388 c16=2^-123.85692 c192=2^-123.86092 cv=0.5113
CELL M2_SM64 tw=1 di=3 n=24576 nz=453 clip=2 sy=1.294358030789680e-33 vy=7.113706868019602e-76 q_pt=2^-123.83634 c16=2^-123.85920 c192=2^-123.86318 cv=0.5064
M2_TW1_SM64 0c03c9a8: wmean=2^-123.83601 (0.7953x) s16=2^-123.85895 s192=2^-123.86293 s192k=2^-123.86635 cv=0.5088
CELL M2_SM64 tw=2 di=0 n=24576 nz=443 clip=5 sy=1.195333561602384e-33 vy=8.784890696307669e-76 q_pt=2^-123.95112 c16=2^-123.97823 c192=2^-123.98288 cv=0.6094
CELL M2_SM64 tw=2 di=1 n=24576 nz=472 clip=9 sy=1.179915641697900e-33 vy=8.604637331855721e-76 q_pt=2^-123.96978 c16=2^-123.99708 c192=2^-124.00175 cv=0.6110
CELL M2_SM64 tw=2 di=2 n=24576 nz=462 clip=11 sy=1.195095746851143e-33 vy=8.785114615563073e-76 q_pt=2^-123.95128 c16=2^-123.97853 c192=2^-123.98317 cv=0.6095
CELL M2_SM64 tw=2 di=3 n=24576 nz=408 clip=6 sy=1.189043156154975e-33 vy=8.638173197855938e-76 q_pt=2^-123.95874 c16=2^-123.98580 c192=2^-123.99044 cv=0.6075
M2_TW2_SM64 ec03b968: wmean=2^-123.95724 (0.7312x) s16=2^-123.98442 s192=2^-123.98907 s192k=2^-123.99306 cv=0.6094
CELL M2_SM64 tw=3 di=0 n=24576 nz=453 clip=0 sy=9.776066876308173e-34 vy=5.968111951359573e-76 q_pt=2^-124.24126 c16=2^-124.26947 c192=2^-124.27445 cv=0.6141
CELL M2_SM64 tw=3 di=1 n=24576 nz=465 clip=2 sy=9.716714591450458e-34 vy=5.908385254048370e-76 q_pt=2^-124.25003 c16=2^-124.27831 c192=2^-124.28330 cv=0.6148
CELL M2_SM64 tw=3 di=2 n=24576 nz=448 clip=0 sy=9.711378533582632e-34 vy=5.931682833281232e-76 q_pt=2^-124.25084 c16=2^-124.27917 c192=2^-124.28417 cv=0.6163
CELL M2_SM64 tw=3 di=3 n=24576 nz=448 clip=0 sy=9.718761993211858e-34 vy=5.902911161473132e-76 q_pt=2^-124.24975 c16=2^-124.27799 c192=2^-124.28298 cv=0.6144
M2_TW3_SM64 ec03c968: wmean=2^-124.24815 (0.5977x) s16=2^-124.27642 s192=2^-124.28140 s192k=2^-124.28570 cv=0.6149
SUMMARY_M2_SM64 (2269.15s): P1_mult_M2=3.12189x (M6=3.11540x, sum=6.23729x) eff_M2=2.49940x (vs M6_TW0) R2p8_vs_R2p4_est=2.004973x mix_pt=2^-123.82649 mix_16w=2^-123.85114 mix_192w=2^-123.85533 mix_192k=2^-123.85892 mix_4k=2^-123.86336 cv_mix=0.584183 pool_sy=2.033733029441442e-32 pool_vy=9.207870385049047e-76
---
HO_M2 mode=cc20 NC_sm=0 NC_cc=4096 NT=16 OS_SEED=1adf0d8a2b5dfd014f8059f34b07aeb5920a1792a9939b32d8c4b23b23d39abe

=== PANEL M2_CC20 (NC=4096/cell, 16 cells = 65536 cores, NT=16, sm_tag=0x1adf0d8a2b5dfd01) ===
CELL M2_CC20 tw=0 di=0 n=4096 nz=60 clip=3 sy=2.802004194533248e-34 vy=1.140307140867268e-75 q_pt=2^-123.45889 c16=2^-123.52346 c192=2^-123.53610 cv=0.4936
CELL M2_CC20 tw=0 di=1 n=4096 nz=73 clip=10 sy=2.696776084873279e-34 vy=1.139350177913717e-75 q_pt=2^-123.51312 c16=2^-123.58123 c192=2^-123.59439 cv=0.5127
CELL M2_CC20 tw=0 di=2 n=4096 nz=78 clip=9 sy=2.691979230231308e-34 vy=1.114585758958549e-75 q_pt=2^-123.51611 c16=2^-123.58339 c192=2^-123.59649 cv=0.5080
CELL M2_CC20 tw=0 di=3 n=4096 nz=72 clip=9 sy=2.744425071315895e-34 vy=1.221459430351182e-75 q_pt=2^-123.48774 c16=2^-123.55647 c192=2^-123.56964 cv=0.5216
M2_TW0_CC20 0c03b9a8: wmean=2^-123.49149 (1.0000x) s16=2^-123.55820 s192=2^-123.57116 s192k=2^-123.58257 cv=0.5092
CELL M2_CC20 tw=1 di=0 n=4096 nz=63 clip=1 sy=2.154841297538962e-34 vy=6.745092425187789e-76 q_pt=2^-123.83794 c16=2^-123.90808 c192=2^-123.92256 cv=0.4937
CELL M2_CC20 tw=1 di=1 n=4096 nz=70 clip=0 sy=2.153596358886000e-34 vy=7.069223732681903e-76 q_pt=2^-123.83881 c16=2^-123.91007 c192=2^-123.92473 cv=0.5057
CELL M2_CC20 tw=1 di=2 n=4096 nz=84 clip=0 sy=2.151738690148086e-34 vy=6.975807583249994e-76 q_pt=2^-123.84005 c16=2^-123.91106 c192=2^-123.92569 cv=0.5028
CELL M2_CC20 tw=1 di=3 n=4096 nz=76 clip=1 sy=2.143389388831363e-34 vy=7.377198673090743e-76 q_pt=2^-123.84553 c16=2^-123.91831 c192=2^-123.93321 cv=0.5190
M2_TW1_CC20 0c03c9a8: wmean=2^-123.84067 (0.7850x) s16=2^-123.91202 s192=2^-123.92669 s192k=2^-123.93971 cv=0.5053
CELL M2_CC20 tw=2 di=0 n=4096 nz=78 clip=1 sy=1.976330612980098e-34 vy=8.664869507662131e-76 q_pt=2^-123.96272 c16=2^-124.04621 c192=2^-124.06316 cv=0.6101
CELL M2_CC20 tw=2 di=1 n=4096 nz=76 clip=1 sy=1.991779993121112e-34 vy=9.097225977832915e-76 q_pt=2^-123.95145 c16=2^-124.03575 c192=2^-124.05278 cv=0.6203
CELL M2_CC20 tw=2 di=2 n=4096 nz=67 clip=3 sy=1.981002709837622e-34 vy=8.563364296506958e-76 q_pt=2^-123.95890 c16=2^-124.04226 c192=2^-124.05911 cv=0.6051
CELL M2_CC20 tw=2 di=3 n=4096 nz=72 clip=1 sy=1.958561229887303e-34 vy=8.456903049085698e-76 q_pt=2^-123.97553 c16=2^-124.05931 c192=2^-124.07631 cv=0.6082
M2_TW2_CC20 ec03b968: wmean=2^-123.96203 (0.7217x) s16=2^-124.04574 s192=2^-124.06269 s192k=2^-124.07771 cv=0.6109
CELL M2_CC20 tw=3 di=0 n=4096 nz=73 clip=0 sy=1.596143798635890e-34 vy=5.811669926225522e-76 q_pt=2^-124.27096 c16=2^-124.36182 c192=2^-124.38101 cv=0.6186
CELL M2_CC20 tw=3 di=1 n=4096 nz=66 clip=0 sy=1.606692973062267e-34 vy=5.773970015490446e-76 q_pt=2^-124.26146 c16=2^-124.35150 c192=2^-124.37054 cv=0.6126
CELL M2_CC20 tw=3 di=2 n=4096 nz=75 clip=0 sy=1.639196457472914e-34 vy=5.815045689361337e-76 q_pt=2^-124.23257 c16=2^-124.32097 c192=2^-124.33964 cv=0.6026
CELL M2_CC20 tw=3 di=3 n=4096 nz=73 clip=0 sy=1.639034663895541e-34 vy=5.916078179915741e-76 q_pt=2^-124.23271 c16=2^-124.32163 c192=2^-124.34037 cv=0.6078
M2_TW3_CC20 ec03c968: wmean=2^-124.24910 (0.5915x) s16=2^-124.33864 s192=2^-124.35754 s192k=2^-124.37441 cv=0.6104
SUMMARY_M2_CC20 (750.24s): P1_mult_M2=3.12189x (M6=3.11540x, sum=6.23729x) eff_M2=2.48102x (vs M6_TW0) R2p8_vs_R2p4_est=1.997582x mix_pt=2^-123.82297 mix_16w=2^-123.89810 mix_192w=2^-123.91326 mix_192k=2^-123.92669 mix_4k=2^-123.94377 cv_mix=0.585350 pool_sy=3.392749275525089e-33 pool_vy=9.243771722263884e-76
```
*(Full `calib_ho_m2.c` SHA-256: `a1e040bacb2564aa7398844970a30c831021de058dcba282bf402c8f7bae7311`. Wave-27c `524,288` fresh OS-seeded RFC 8439 ChaCha20-CTR `CC20` cores below, pooled with Wave-21/23 `131,072` `CC20` cores = **`655,360` `CC20` cores** (`weighted raw_pt=2^-123.82700` [unweighted pooled mean `2^-123.86297`], matches `SM64_786k` weighted `raw_pt=2^-123.82698` to 5 decimal places, Welch `|z|<=1.37`, `w16_inter=0, tup_inter=0`); grand total **`1,441,792` OS-seeded `ho4096` cores**. Wave-27c status: `complete` (`262,144 M6 + 262,144 M2 = 524,288` fresh OS-seeded `CC20` cores; `655,360` pooled `CC20` primary; `1,441,792` grand total cores incl. `786,432` `SM64`).)*

```text
023cdafdea4d1a76fb75c3ec8d4f7f6eb39c393f8bfd202a7a197f1b639ea4d6  calib_ho_m6_cc20_simd.c
3bbef79d1ea0c3c98a35f1b6d94a94974ada05fcc7446645f37d8ec162e2409a  ho_r9e_cc20.csv
db9c362d7a0aa786cb13bdce94b084b2fd803b69a5dd0b13f5d0d581d23caade  m6_cc20_262k_ip.log
68f916a8340558383121acadb288966b2f535b9f3e3ed716b2c87ca09e7530ad  calib_ho_m2_cc20_simd.c
1dddf0a7bac375fa1af018d63f62a1dcad1af181216c74610e84eaeabc62d746  ho_m2_cc20.csv
f028e097c9418a9cde22a629604839e9ac7b6aaea78c8dba3b995af9e56c6330  m2_cc20_262k_ip.log
```
```text
HO_R9E mode=cc20 NC_sm=0 NC_cc=16384 NT=8 OS_SEED=c23973e6701a471dbbaa1a84a3bca5b151a2880cccb6421faf3138f75e6426e3

=== PANEL CC20 (NC=16384/cell, 16 cells = 262144 cores, NT=8, sm_tag=0xc23973e6701a471d) ===
CELL CC20 tw=0 di=0 n=16384 nz=280 clip=32 sy=1.082125973273644e-33 vy=1.134251587922181e-75 q_pt=2^-123.50912 c16=2^-123.53784 c192=2^-123.54272 cv=0.5099
CELL CC20 tw=0 di=1 n=16384 nz=306 clip=28 sy=1.082549036854749e-33 vy=1.122188584706642e-75 q_pt=2^-123.50868 c16=2^-123.53714 c192=2^-123.54199 cv=0.5070
CELL CC20 tw=0 di=2 n=16384 nz=310 clip=33 sy=1.087034620953934e-33 vy=1.149722797457909e-75 q_pt=2^-123.50244 c16=2^-123.53135 c192=2^-123.53622 cv=0.5111
CELL CC20 tw=0 di=3 n=16384 nz=292 clip=28 sy=1.097085939845052e-33 vy=1.150263128452971e-75 q_pt=2^-123.48926 c16=2^-123.51781 c192=2^-123.52264 cv=0.5065
TW0_CC20 0c03b9a8: wmean=2^-123.50354 (1.0000x) s16=2^-123.53226 s192=2^-123.53712 s192k=2^-123.54130 cv=0.5086
CELL CC20 tw=1 di=0 n=16384 nz=303 clip=1 sy=8.641724616528081e-34 vy=7.284445141729462e-76 q_pt=2^-123.83422 c16=2^-123.86362 c192=2^-123.86888 cv=0.5117
CELL CC20 tw=1 di=1 n=16384 nz=307 clip=3 sy=8.589783087038236e-34 vy=7.064283433388070e-76 q_pt=2^-123.84290 c16=2^-123.87213 c192=2^-123.87738 cv=0.5070
CELL CC20 tw=1 di=2 n=16384 nz=300 clip=1 sy=8.650409864381941e-34 vy=7.220433004508187e-76 q_pt=2^-123.83276 c16=2^-123.86204 c192=2^-123.86728 cv=0.5089
CELL CC20 tw=1 di=3 n=16384 nz=302 clip=3 sy=8.676867283912539e-34 vy=7.156868619185816e-76 q_pt=2^-123.82832 c16=2^-123.85744 c192=2^-123.86265 cv=0.5051
TW1_CC20 0c03c9a8: wmean=2^-123.83460 (0.7950x) s16=2^-123.86385 s192=2^-123.86909 s192k=2^-123.87362 cv=0.5082
CELL CC20 tw=2 di=0 n=16384 nz=261 clip=6 sy=7.906210581336524e-34 vy=8.574448808457859e-76 q_pt=2^-123.96251 c16=2^-123.99692 c192=2^-124.00301 cv=0.6068
CELL CC20 tw=2 di=1 n=16384 nz=295 clip=9 sy=7.971826101851010e-34 vy=8.754007139919687e-76 q_pt=2^-123.95039 c16=2^-123.98500 c192=2^-123.99108 cv=0.6081
CELL CC20 tw=2 di=2 n=16384 nz=271 clip=5 sy=7.960566326668237e-34 vy=8.620104219103814e-76 q_pt=2^-123.95256 c16=2^-123.98687 c192=2^-123.99293 cv=0.6043
CELL CC20 tw=2 di=3 n=16384 nz=293 clip=6 sy=7.976456035851794e-34 vy=8.755472589745598e-76 q_pt=2^-123.94974 c16=2^-123.98414 c192=2^-123.99022 cv=0.6078
TW2_CC20 ec03b968: wmean=2^-123.95406 (0.7318x) s16=2^-123.98849 s192=2^-123.99457 s192k=2^-123.99981 cv=0.6067
CELL CC20 tw=3 di=0 n=16384 nz=296 clip=0 sy=6.403536504776047e-34 vy=5.753904955567943e-76 q_pt=2^-124.26669 c16=2^-124.30291 c192=2^-124.30954 cv=0.6137
CELL CC20 tw=3 di=1 n=16384 nz=290 clip=0 sy=6.492087273571045e-34 vy=5.985831281697041e-76 q_pt=2^-124.24687 c16=2^-124.28316 c192=2^-124.28978 cv=0.6174
CELL CC20 tw=3 di=2 n=16384 nz=308 clip=0 sy=6.461317060632927e-34 vy=5.836982935397966e-76 q_pt=2^-124.25373 c16=2^-124.28983 c192=2^-124.29642 cv=0.6126
CELL CC20 tw=3 di=3 n=16384 nz=301 clip=2 sy=6.469469078638955e-34 vy=5.800954737380208e-76 q_pt=2^-124.25186 c16=2^-124.28787 c192=2^-124.29445 cv=0.6100
TW3_CC20 ec03c968: wmean=2^-124.25425 (0.5943x) s16=2^-124.29040 s192=2^-124.29701 s192k=2^-124.30274 cv=0.6135
SUMMARY_CC20 (3296.71s): P1_mult=3.11540x eff_yield=2.49269x mix_pt=2^-123.82525 mix_16w=2^-123.85654 mix_192w=2^-123.86203 mix_192k=2^-123.86677 mix_4k=2^-123.87266 cv_mix=0.583775 pool_sy=1.356882095244611e-32 pool_vy=9.215711872329295e-76
---
HO_M2 mode=cc20 NC_sm=0 NC_cc=16384 NT=11 OS_SEED=3a2d4c61ab4f702949709056460ef136f326c310b38b734d188a57e59e950fc3

=== PANEL M2_CC20 (NC=16384/cell, 16 cells = 262144 cores, NT=11, sm_tag=0x3a2d4c61ab4f7029) ===
CELL M2_CC20 tw=0 di=0 n=16384 nz=299 clip=27 sy=1.078952420736724e-33 vy=1.142201507558184e-75 q_pt=2^-123.51335 c16=2^-123.54225 c192=2^-123.54715 cv=0.5132
CELL M2_CC20 tw=0 di=1 n=16384 nz=301 clip=21 sy=1.087810991756047e-33 vy=1.150572285994672e-75 q_pt=2^-123.50178 c16=2^-123.53030 c192=2^-123.53517 cv=0.5109
CELL M2_CC20 tw=0 di=2 n=16384 nz=325 clip=30 sy=1.086547826153318e-33 vy=1.160311425349287e-75 q_pt=2^-123.50347 c16=2^-123.53211 c192=2^-123.53700 cv=0.5136
CELL M2_CC20 tw=0 di=3 n=16384 nz=313 clip=26 sy=1.082417474336933e-33 vy=1.138945358042870e-75 q_pt=2^-123.50883 c16=2^-123.53750 c192=2^-123.54237 cv=0.5108
M2_TW0_CC20 0c03b9a8: wmean=2^-123.50739 (1.0000x) s16=2^-123.53610 s192=2^-123.54099 s192k=2^-123.54519 cv=0.5121
CELL M2_CC20 tw=1 di=0 n=16384 nz=317 clip=2 sy=8.591164816958052e-34 vy=7.328132770128416e-76 q_pt=2^-123.84268 c16=2^-123.87233 c192=2^-123.87764 cv=0.5163
CELL M2_CC20 tw=1 di=1 n=16384 nz=298 clip=1 sy=8.546552846558379e-34 vy=7.175270733365653e-76 q_pt=2^-123.85017 c16=2^-123.87975 c192=2^-123.88504 cv=0.5135
CELL M2_CC20 tw=1 di=2 n=16384 nz=281 clip=0 sy=8.629897501104271e-34 vy=7.031622302595745e-76 q_pt=2^-123.83621 c16=2^-123.86522 c192=2^-123.87043 cv=0.5034
CELL M2_CC20 tw=1 di=3 n=16384 nz=308 clip=0 sy=8.640938284354811e-34 vy=7.199020448037577e-76 q_pt=2^-123.83437 c16=2^-123.86361 c192=2^-123.86886 cv=0.5087
M2_TW1_CC20 0c03c9a8: wmean=2^-123.84093 (0.7936x) s16=2^-123.87030 s192=2^-123.87557 s192k=2^-123.88012 cv=0.5105
CELL M2_CC20 tw=2 di=0 n=16384 nz=328 clip=4 sy=7.836145718964663e-34 vy=8.574607913083251e-76 q_pt=2^-123.97527 c16=2^-124.01007 c192=2^-124.01622 cv=0.6122
CELL M2_CC20 tw=2 di=1 n=16384 nz=296 clip=9 sy=7.921475160127816e-34 vy=8.772066398317284e-76 q_pt=2^-123.95964 c16=2^-123.99439 c192=2^-124.00052 cv=0.6126
CELL M2_CC20 tw=2 di=2 n=16384 nz=309 clip=3 sy=7.905241978110143e-34 vy=8.608263936879991e-76 q_pt=2^-123.96266 c16=2^-123.99715 c192=2^-124.00325 cv=0.6081
CELL M2_CC20 tw=2 di=3 n=16384 nz=292 clip=8 sy=7.980274015616518e-34 vy=8.834855295851403e-76 q_pt=2^-123.94893 c16=2^-123.98356 c192=2^-123.98966 cv=0.6102
M2_TW2_CC20 ec03b968: wmean=2^-123.96212 (0.7296x) s16=2^-123.99679 s192=2^-124.00291 s192k=2^-124.00819 cv=0.6108
CELL M2_CC20 tw=3 di=0 n=16384 nz=287 clip=1 sy=6.485070143495317e-34 vy=5.777199111602368e-76 q_pt=2^-124.24842 c16=2^-124.28425 c192=2^-124.29080 cv=0.6072
CELL M2_CC20 tw=3 di=1 n=16384 nz=297 clip=0 sy=6.508013266337518e-34 vy=6.005319206123295e-76 q_pt=2^-124.24334 c16=2^-124.27958 c192=2^-124.28619 cv=0.6169
CELL M2_CC20 tw=3 di=2 n=16384 nz=321 clip=0 sy=6.498650492883203e-34 vy=6.000098319132417e-76 q_pt=2^-124.24542 c16=2^-124.28170 c192=2^-124.28831 cv=0.6176
CELL M2_CC20 tw=3 di=3 n=16384 nz=321 clip=1 sy=6.504771109553066e-34 vy=6.097518443250685e-76 q_pt=2^-124.24405 c16=2^-124.28054 c192=2^-124.28718 cv=0.6220
M2_TW3_CC20 ec03c968: wmean=2^-124.24515 (0.5997x) s16=2^-124.28137 s192=2^-124.28798 s192k=2^-124.29371 cv=0.6159
SUMMARY_M2_CC20 (2534.74s): P1_mult_M2=3.12189x (M6=3.11540x, sum=6.23729x) eff_M2=2.49849x (vs M6_TW0) R2p8_vs_R2p4_est=2.004608x mix_pt=2^-123.82875 mix_16w=2^-123.86014 mix_192w=2^-123.86566 mix_192k=2^-123.87042 mix_4k=2^-123.87634 cv_mix=0.586314 pool_sy=1.354054824638940e-32 pool_vy=9.248093175703746e-76
```

## 9. Concept Credits, Reserves & `R9k_v19` Hardening Summary
- **`R9k_v19` total plain-`static` `CALL_RET` closure (`11` additional `static -> static inline` edits vs `R9k_v18`, 0 semantic change, `0.000000000000 b` ledger delta):** Added `inline` to all 11 remaining unbilled plain-`static` definitions (`step_bwd_s`, `phase1_close_w13_cand`, `phase1_close_f13_coset`, `phase1_close_eq14_hit`, `s12_b32_core`, `s12_b31_dead_strip`, `s12_m6_b31`, `s12_m2_b31`, `s12_##PFX##b##B` [covering all 44 `s12_m{6,2}_b{17..30}` and `s12_b{0..15}` expansions], `s12_b16`, and `s0_inv`). Preprocessed `clang -std=c99 -E -P` verifies **`20/20 = 100%`** of remaining plain-`static` functions carry an explicit `CALL_RET = 1,085 g` charge in `gate-ledger.json` (plus `130` `static inline` at `0 g` dispatch, `extern` entry point `r41_4br_sf_r9k_v12_m4096_attack`, and `extern` RNG `independent_uniform_random256` billed `1,085 g/macro` in `DC-24`). All 10 toolchains re-measured `<= 1,035,536 B` (`Apple clang -O2` `908,832 B`, `Ubuntu clang 21.1.8 -O2` `1,034,482 B`), `ASan+UBSan` 7/7 PASS, `TOT = 314290809906920190747638432761797080463`, `time_log2 = 111.943976148378` unchanged.
- **Inherited `R9k_v18` `static inline v10_*`, `B-1..4` / `MAJOR-1..3` / `MINOR-1..8` / `select[64]` / `sd` / plain-`static` inventory closures (5 `static -> static inline` edits vs `R9k_v17`, 0 semantic change):** Inlined `v10_init_b0_c1z`, `v10_hoist_sub3_{fill,init0,inc}`, and `v10_eval_lo23` (`B-1`/`B-2`/half `MAJOR-1` -> `0 g` dispatch; all 10 toolchains re-measured `<= 1,035,536 B`, `ASan+UBSan` 7/7 PASS); added `DC-24` `739,856 g/batch` (`diff_bl` 9-way `511*594` [`B-3`] + full `sd` `4*154` top-up `275,868` + `L2245-2246` `sd`/`w15_0` `160,454`), `sha256_compress41 CALL_RET` (`+1,085/FP`, `B-4`), `RNG CALL_RET` (`+1,085/mac`, `MAJOR-1`), `2x g_pad_w` (`+4,076/F5`, `MINOR-4`), minus `ch2/bh2` `10 g` double-bill (`MINOR-1`); added `DC-13` `s0 select[64]=192` (`+75/iter`) + `L1102` 3rd `c_rch_nodes` `ucmp64` (`+65,536*253`, `MINOR-7`); regenerated all `DC-13`/`DC-24` C lines programmatically (`MAJOR-2`/`MINOR-2`), reconciled `bool_get_bit32` `93 g` vs `bitmask32_fixed` `1,255 g` (`MAJOR-3`), synced `DC-13` footnote (`MINOR-5`), corrected `Sec. 6.4` wording (`MINOR-6`), documented `target_compressions` schema (`MINOR-8`) & `+1` slack, and added the plain-`static` `CALL_RET` inventory table. Net `+0.003086757426 b` -> **`111.943976148378`** (`-0.008501 b` vs `91f443c0`, `-0.017418 b` vs `3789b06b`).
- **Inherited `R9k_v17` `DC-13`/`DC-24` & sibling primitive decompositions (`v17 time_log2 = 111.967671196547`):** Replaced legacy aggregate constants with complete statement-by-statement primitive derivations and non-overlapping partition tables for `Table DC-13` (`p1_ctrl_we_rch`: `+55590067969856714259186648109547520` g; `nxt=1,909` incl. `L907` `bitmask32_fixed=1,255`, `caller=350`, `init=2,429`, `tw=900` + `65,536*3`, `global=202`), `Table DC-24` (`p2_ctrl_we_batch`: `+32703121962182789636120641536000000` g; `v10_hoist_batch=29,596` fixing `v10_lin_of` `896->1,024`, `2x CALL_RET=2,170`, `ctl=452`, `bli=176,934` incl. `32,704` XOR, `FP_disp=2,432/FP`, `F5=17,396/F5`, `cfp_fail=200/macro`), plus siblings `DC-6` (`577->832` g/out, `+143700469061467241832556358837207040` g), `DC-11` (`169<=233` g/leaf), `DC-16` (`216->240` g/call, `+98304` g), and `DC-25` (`FSM 120` g). Fixed dangling variant label in Sec. 4. Net `+0.001047957753 b` -> **`111.967671196547`** (`-0.011588 b` vs `91f443c0`, `-0.020505 b` vs `3789b06b`).
- **Inherited `R9k_v16` literal-index unrolls & data-oblivious lowering proofs (zero gate-count change vs `R9k_v15`, `v16 time_log2 = 111.966623238794`):** Literally macro-unrolled `r41_ring4096_reset` (`R41_RST8`, `r[0u..63u]`), `v10_hoist_batch` (`R41_HR(0u..14u)`, literal `SHA256_K[0u..14u]`/`b0[0u..14u]`), `sha256_complete_2blk_r41` (`g_pad_w[1u..14u]`), and `phase2_verify_match` (`R41_SB(0u..15u)`), cutting non-`do-while(0)` loops `53 -> 49` while retaining conservative legacy loop budgets in `DC-5`/`DC-24` (`TOT` unchanged). Added verbatim `ADDRESSED_MEMORY.md:L27` / `gate-ledger-verify-v4.md:L28-30` Data-Oblivious Static-Circuit Lowering Proofs plus measured `1,048,576 B` `.text` overflow evidence (`vB`/`vC`/`vD`/`Batcher`) in `Table DC-17`, `DC-20..23`, Sec. 4, and Sec. 6.4.
- **Inherited `R9k_v15` macro-break `cfp` cap fix & `DC-24` sibling hardening (vs `R9k_v14`):** `ADJ_CHK` returns `_rc` verbatim (`2u` propagates out of `phase2_run_batch`) and `phase2_online_r41` immediately `break`s on `_brc == 2u` (strictly `<= 1` failed `*cfp_io >= P2_CAP_FP_MACRO` guard/macro, `batch_idx <= 2^20` unchanged, `H7` unchanged). Billed in `v15` `Table DC-24` (`175,095 g/batch`, `1,631 g/FP`, `140 g/macro`; superseded by `v17`/`v18` `Table DC-24`: `949,008 g/batch`, `3,507 g/FP`, `1,285 g/macro`; `v15` delta `+501689910537140888156504064000000` g -> `111.966623238794`).
- **Inherited `R9k_v14` `+1.500%` macro safety margin & decomposition closures (2-line C edit vs `R9k_v13`):** bumped `P2_MAC_LO` `781903000000 -> 793632000000` (`ONL 163216097527239212718516739296511131965 -> 165664433967816865862161757424895131965`, `TOT 316814562815473300764740205802462737807 -> 319262899256050953908385223930846737807`, `time_log2 111.955514713478 -> 111.966620971744`, `-0.012638 b` vs `91f443c0` [`111.979258825458`], `-0.021555 b` vs `3789b06b` [`111.988176301525`]), widening `CC20_655k 4k+2d` `0.392876 -> 0.397348` (`+0.007348` = `2.48%` of `lam_eff` / `0.0354 b` of `q`, `2.55x` wider!), `CC20_524k fresh` `0.391531 -> 0.395994`, and `SM64_786k` `0.393797 -> 0.398276`. Expanded `Table DC-10` (`616 + 1,291 = 1,907 <= 1,944 (margin 37)`, caller-invariant `dC12_ref-(dw12-DW12_REF)`) and `Table DC-15` (`3+96+96+192+192+6 = 585 <= 600 g/iter`), and aligned `3789b06b` (`111.988176301525`) full-precision deltas everywhere.
- **`R9k_v13` Phase-1 loop-operator audit (zero C/`experiments/` changes vs `R9k_v12b`):** closed `p1_w9w8w7_int32_add` (`4 -> 24`), `p1_w9w8w7_int32_bit` (`11 -> 28`), `p1_w9w8w7_int32_eq` (`3 -> 4`), `p1_w9w8w7_int32_ucmp` (`1 -> 2`), `DC-15` `p1_ctrl_we_w987` (`203 -> 600 g/iter`), `p1_ins_alu_bit32` (`29 -> 32`), `p1_ins_guard_ucmp` (`4 -> 6`), and `DC-16` `p1_ctrl_we_ins` (`99 -> 216 g`, `3,971 g/call`), adding `+42345404943535861261927291088896` g (`+0.000000192830 b` -> `111.955514713478`) with full per-line operator tables and the `<= 2^31` `rch_iter_next` solution-count proof in Sec. 6.4.
- **Inherited `R9k_v12b` micro-patch (zero C/`experiments/` changes vs `R9k_v12`):** aligned `DC-17` (`batcher_sort_4096_c25`, same `DEF_BATCHER_SORT_4096` macro as `DC-20`) to `2,213,705 + 1,085 = 2,214,790` (`22,712,050 g`, `+654,891 g` on `P1`/`PRE`/`TOT`, zero 12-dp change), tightened `Bin(8190,2^-16)>=8` -> `1.31602e-12` and `Pois(8190/65536)>=8` -> `1.32039e-12`, added Ubuntu `clang 21.1.8 -Os/-O2` frame accounting (`961,341 B` / `1,031,042 B <= 1 MiB`), and updated `3789b06b` delta to `-0.032661 b`.
- **`R9k_v12b` base hardening (`+0.003191 b` vs `R9k_v11b`):** replaced 66-arg `r9k_blk64` with 2-arg `r9k_blk64(jh, hit)` + `g_rk_w[64]` (`+256 B` `.bss`, `-62,292 B` `clang` `PEAK_RAM`, `v12b: 825,236 B -Os / 906,812 B -O2 / 907,428 B -O3`, `v12b gcc 15.2.0`: `833,229 B -Os / 896,088 B -O2 / 922,255 B -O3 / 797,019 B LFSR`), explicitly billed `+12 g/blk` `a0l/a1l` OR (`636,932 g/FP`), added full exact `DC-20` (`2,213,705 g/batch`) and `DC-21` (`620,622 g/batch`) index/control/add32 accounting, replaced stale macro-batch union tail with conditional-on-`E_col` `P(window_drop|E_col) <= 1.32039e-12` (`H7 = 1.53022e-03`), added unconditional `Y_clip` LCB & Sec. 8.1 constant provenance, added live `w64_2arg` coverage in `verify_r41_batcher_v10.py`, and quoted verbatim wiring policy next to `DC-28`.
- **`R9k_v10` provenance & live-evidence closures (byte-identical C vs `R9k_v9` & `TOT`/`time_log2` vs `R9k_v9`):** added exact 12-int `F12_EX`/`F11_M6`/`F11_M2` table + 6sf reproduction (Sec. 8.1), live-recomputed ALL `21/21` cells (`CC20_655k`, `CC20_524k`, `SM64_786k`) in `verify_r41_stats_bounds.py`, narrowed `H7`/`H12` off the KAT stdout block, expanded `DC-9`'s `1,244 + 6,910` sub-sums, added `sorted()` oracle/precondition comments, fixed `H6` pooling phrasing & `MINOR-5` literals, balanced `**` in note, and verified exact `note=` byte count.
- **Full `53/53` loop-control & live-evidence closure (retained from `R9k_v9`/`v10`, minus both `DC-28` `jh` loops):** replaced nested `uint32_t` Batcher loops with zero-mask tiled-64 `U=32` `DEF_BATCHER_SORT_4096` + `batcher_merge_4096_4096_k25` (exact `138,495` / `45,058` CEs; `DC-17` `2,213,705` + `1,085`, `DC-20` `2,213,705` + `1,085`, `DC-21` `620,622` + `1,085`), peeled `bli=0` + straight-line `Gray(q)` + `CPY64/PCK64` (`DC-22` `+36,352/batch`) + `i+=16` unrolled `adj_win` (`DC-23` `+144,512/batch`, `119/dr`) + `DC-24` (`175,085/batch` incl. `loop_r=4,358` & `bli=1..511`, `16,492/F5` incl. `g_pad_w` & `store_be32`), while retaining every Phase-1/enclosing-loop closure (`DC-5` `56,404,481 g/win`, `DC-25`, `DC-28`, `DC-29`, `p1_win_loop_*`, `p1_outer_int64_ucmp`). Upgraded `verify_r41_batcher_v10.py` to execute **real `4096x4096` `KEY23` `Batcher` (`M_eff=2000`, `0x00800000u` sentinel blocked, 3-way tie, `even=9/odd=8`)** at init + **live `4,096 CV_1` independence checks** across `256` trials.
- **Hardened architecture (vs `R9j` `112.004455 b`, `91f443c0` `111.979259 b`, `3789b06b` `111.988176 b`):** unconditional unrolled `ring4096` (`DC-5`, `0` conditional ring writeback, strict `select[32/64]`), `DC-1=4,690`, `DC-2=64,379`, `DC-3=48,171`, `DC-4=89,299`, `DC-6` hoisted `abort_w15` (`9,163,585` nodes), `DC-13/DC-26` `4x tw`, `DC-18=34,399` (`r17=1,122`, `Gray(bl)=272.20`), `DC-19=1,134`, `DC-27=4,665`, `DC-28=636,932/FP`, 3-stage GW `F_N = 194.55`, `H7 = 1.53022e-03 << 2.000e-3`.
- **Concept Credits (zero code copied):** `540ea7e0-afb6-458f-9f29-ce06ceb543ed` (`fixed_rotate=0` 1-hot ring, invariant counter drop, `+1` overshoot, `f13_pre u16`); `3789b06b-c910-40f7-93dd-9c48b7358c37` (comparator `111.988176 b`, `s12_pre_flip`, `B=31` ok-only, free-XOR `k_cmp`); `4a6d7337-56bc-450f-b599-350b26fbfd35` (scalar shift-register `rch` stack; public rejected submission). `holdout_nonce = null` is an organizer runner property outside participant control. `Wave-32` Probe 3 (`r39 xab` 23-bit trim) was NOT applied (`r39` requires all 32 bits of `_xn = a^b` for `maj32`). `kc_mrg: 17->16` was NOT applied (MSB `is_invalid` occupies 1 compare bit, leaving 16 key bits for `mu=0.125`).

## 10. Complete Per-Primitive Direct-Component Gate-Decomposition Tables (`Table DC-1..DC-29`)
Basis (`collision-gates-v3`): 2-input `AND`/`OR`/`XOR = 1` g; `NOT`/constants/fixed-wiring = `0` g; `mux1 = 3` g (`select[w] = 3*w` g); `add[32] = 154` g, `add[64] = 314` g, `unsigned_compare[32] = 125` g, `unsigned_compare[64] = 253` g; `ch32 = 64` g (`96` g ceiling in `DC-18`/`DC-24`), `maj32 = 128` g (chained `xab` `maj32 = 96` g), `bool_add32_const(tz) = 61 - 2*tz` g. Shared `CALL_RET = 192 (target-PC select[64]) + 314 (PC+4 add[64]) + 192 (lr write) + 192 (return-PC) + 192 (lr restore) + 3 (active mux1) = 1,085` g exact; `dc = 3` g per conditional branch (`mux1`).

### Table DC-1: `p1_s12_hdr_bool` -- Compile-Time Specialized Branch Header (`20` Split `w15` Buckets, `dw14b` `0` g NOT/Wire)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `b0/lp0*/ls0f/lp1*/ls1*` (`B<=20`) | `b0_br=0, b1_br=0`; `dcb=DCONST0[B]` | `0` |
| `mpf/mpd/msd21` (`B=21,22,24`, `330`) | `dcb` `3`g; `dw14b` `b1_br`/`~b1_br` (`0`g) | `3` |
| `msd23` (`B=23`, `132`) | `dcb` `3`g + `B15_EXPR` `1` XOR | `4` |
| `hsf` (`B=26`, `66`) | `dcb` `9`g + `dw14b` `~b0_br` (`0`g) + `B15_EXPR` `2` XORs | `11` |
| `hpf/hsd25,27..29` (`251`) | `dcb` `9`g + `dw14b` `~b0_br` (`0`g) | `9` |
| `hsd31` (`B=31`, `17`) | `dcb` `9`g + `b15` `1` XOR + `b14` `1` XOR | `11` |
| **Total `p1_s12_hdr_bool`** | `P1_WIN * 2^35 * 4,690` | **`2642961568228554369390938521358827520`** |

### Table DC-2: `p1_s12_b15_bool` -- `s12_pre_b15_*` + `s12_fill_b15_s1_flip` (`17` g) + Folded `s12_nc_*` (`hsd31` Body in `DC-3`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `s0 c15p_z=1` (`361`) | `20` g | `20` |
| `s0 c15p_z=0 dw15b=const` (`413`) | `21` g (`w15p0` const XOR `0`g) | `21` |
| `single c15p_z=1 var b15` (`ls0f=148`) | `w15pb=b15`(0)+`q12`(1)+`q12p`(1)+`20` | `22` |
| `single c15p_z=0 const b15` (`ls1d+hsd25+hsd27=298`) | `w15pb,q12` const(0)+`q12p`(1)+`20` | `21` |
| `single c15p_z=0 var b15` (`530`, const `dw15b`) | `w15pb`(1)+`q12`(1)+`q12p`(1)+`20` | `23` |
| `s12_fill_b15_s1_flip` (`s1p=470` + `1` win) | `4+4+2+4+3` (reuses `d1/d2`) | `17` |
| `s12_nc` LP max (`sum<=1,766`, incl. `hpf->hsd31`) | `12*148+10*298+13*530+10*413+8*377` | `18,792` |
| **Total `p1_s12_b15_bool`** | `P1_WIN * (2^35 * (45,587 + 18,792) + 17)` | **`36279578422385375136931936597740355584`** |

### Table DC-3: `p1_s12_b14_chk_bool` -- Pair-Diff `b14_chk` (`27/28/29` Pair + `s12_b31_dead_strip` `48` g, Joint LP `c1_recomp <= 550`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `pair fix const` (`288`) | `27` g exact | `27` |
| `pair fix dyn / c14p_z=1` (`173`) | `28` g exact | `28` |
| `pair dyn const` (`313`) | `29` g exact | `29` |
| `single fix const` (`280`) | `20` g | `20` |
| `single fix non-const` (`hsf=66`) | `21` g (`B=26` is `B14_MODE==0`) | `21` |
| `single dyn const` (`ls1d=132`) | `22` g | `22` |
| `single mode=3 non-const` (`200`) | `23` g | `23` |
| `single mode=2 const dw14b=1` (`msd23=132`) | `24` g | `24` |
| `single mode=2 var dw14b` (`hsd25+hsd29=166`) | `25` g | `25` |
| `hsd31` `s12_b31_dead_strip` (`17`) | `t_dw+w15pb+e12/a8+e11/a7+ch13/mj9+parf` | `48` |
| `mode=3 c1_recomp` (`n<=550`) | `550 * 7` | `3,850` |
| **Total `p1_s12_b14_chk_bool`** | `P1_WIN * 2^35 * 48,171` | **`27145863902587994142415970045282746368`** |

### Table DC-4: `p1_s12_car_bool` -- Wave-25 `s12_car_p1` (`B=30` LSB-Only `31` g, `c14p_z=1`, `ncw14p=0`, `62/64/60` g `dyn`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `c0/c1` base (`1749` = `1,766-hpf(17)`, incl. `hsd31`) | `1,749 * 44` g | `76,956` |
| `B=30` `s12_car_p1_c1_lsb` (`hpf=17`) | `17 * 31` g (`1+3+6+6+6+9`) | `527` |
| `c14p_z=1` discount (`b0(1)+lp0dz(23)=24`) | `24 * (-4)` g (`40` vs `44`) | `-96` |
| `ncw14p=0` const discount (`lp0f+lp1f+ls1f+ls0f=568`) | `568 * (-1)` g | `-568` |
| `dyn` const `c14p_z=0` excess (`260` = `650-390`) | `260 * (+18)` g (`62` vs `44`) | `4,680` |
| `dyn` var/`c14p_z=1` excess (`msd21+hsd25,27..29+b0+lp0dz=390`) | `390 * (+20)` g (`64` vs `44`, `60` vs `40`) | `7,800` |
| Per-outer sum (`76,956+527-96-568+4,680+7,800`) | exact integer closure | `89,299` |
| Window overshoot (`+1` `pdyn` tick/win) | `20` g/win | `20/win` |
| **Total `p1_s12_car_bool`** | `P1_WIN * (2^35 * 89,299 + 20)` | **`50322777202823713227792990779591360512`** |

### Table DC-5: `p1_s12_cnt_ring_bool` -- Inline `R41_RING4096_ROT1` Counters (`20` `u32` + `1` `u64`, Zero Ptr/Call, Strict `select[32/64]` + `dc=3`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Every call (`2886*2^35`, `0` conditional ring writeback) | `ror4096_1`(0)+`&1`(1)+`if dc`(3) | `4` |
| `u32 hi` (`2236*2^23`) | `add32`(154)+`ucmp32`(125)+`2*if`(6)+`hi wb select[32]`(96) | `381` |
| `u64 hi` (`650*2^23`) | `add64`(314)+`ucmp64`(253)+`2*if`(6)+`hi wb select[64]`(192) | `765` |
| 1-outer overshoot (`B=0..31`+`pdyn`+`s1p` = `13.36M` ticks + wraps) | `<=55,928,116` g/win (rounded up) | `56,000,000/win` |
| `21 x r41_ring4096_reset` (literal `R41_RST8` `r[0u..63u]`, `0` loops + `CALL_RET`; legacy loop ceiling kept) | `21*(64*154+65*125+65*3+1,085)` | `404,481/win` |
| **Total `p1_s12_cnt_ring_bool`** | `P1_WIN * ((2886)*4*2^35 + 2236*2^23*381 + 650*2^23*765 + 56,404,481)` | **`6691025123776740895883027273750675456`** |

### Table DC-6: `p1_s12_ctrl_bool` -- `s12` Dispatch, Single Hoisted `abort_w15` (`B=16` Only), `lin14` & `B=16` Fork Tag
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Hoisted `abort_w15` at `B=16` (`<=181`) | `1+3` g | `4` |
| 1-outer post-abort overshoot (`4,947,029`+`4,194,304`+`22,252`) | `<=9,163,585` nodes (`0.053 g/out`) | `+1/out` |
| Child `if (!par)` (`1766`) | `if dc` | `3` |
| `s=1` lazy (`470`) + `lin14` (`669`) | `3` g each | `3` |
| `B=16` fork tag (`s12_b16`: `lp0d=64`, `ls1d=256`, `<=4` calls/node) | `64*(b12^1=1) + 256*(if !is_m2_s* dc=3)` | `832` |
| **Total `p1_s12_ctrl_bool`** | `P1_WIN * 2^35 * 10,272` | **`5788593012546633365113799678336434176`** |

### Table DC-7: `p1_eq14_lo7_bool` -- `D4` `phase1_close_eq14_hit` 7-Bit Preamble (`1,386` g/leaf Exact)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `dw15` + `e12/e12p/a8/a8p` + `ch14_7` + `subW/addW(7)` + `lo7!=0` | `624+34+546+182` | `1,386` |
| **Total `p1_eq14_lo7_bool`** | `P1_WIN * P1_CAP_EQ14 * 1,386` | **`6638961670639786572664103778278965248`** |

### Table DC-8: `p1_f13_8cos_bool` -- Wave-25 `f13_8cos_prefix_dag_opt` Pure Prefix-Tree DAG (`988` g/leaf Exact)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Shared `ch/mj` + `b=0..2` prefix + `b=3..6` unrolled leaves | `56 + 932` | `988` |
| **Total `p1_f13_8cos_bool`** | `P1_WIN * P1_CAP_EQ14 * 988` | **`4732535447757654497685522751038685184`** |

### Table DC-9: `p1_f13_mid18_bool` -- `D6` True-11b `lo11` Pre-Filter (`3,010` g/cos) + Deferred 32b/`18b` `F13_G2` (`8,196` g/pass)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `lo11` (`ch14_11..cmk_11, dck_11, 2*f13_delta_W(11), 4*eq11`) | `453+852+529+1,176` | `3,010/cos` |
| Deferred `ch14/p, d5, ds1_15/14, d10, d9, c2_tgt` (`lo11_pass`) | `128 + 154 + 192 + 308 + 154 + 154 + 154` | `1,244/pass` |
| `lo11_pass` 32b setup + `6*f13_delta_W(18)` + `8*eq18` + `14x dc=3` unrolled `tt/g1/di` nest ctrl | `2,256 + 4,374 + 280 + 42` | `6,952/pass` |
| **Total `p1_f13_mid18_bool`** | `P1_WIN * (P1_CAP_F13_MID18 * 3,010 + P1_CAP_F13_LO11_PASS * 8,196)` | **`1204990421532193141521820489133064192`** |

### Table DC-10: `p1_f13_hi32_bool` -- `phase1_close_w13_cand` Full-32b `dA5` Check (`1,944` g/cand Ceiling)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `e10, e10p_sub, a6, a6p` | `4 * add32(154)` | `616` |
| `w13+DW13_CONST` (`tz=1`) + `2*ch32` + `dCh12` + `dE9`* + `2*maj32` + `dmaj` + `dA5` + `eq32` + guards/flags | `59+128+154+154+256+154+308+63+15` (`1,291 + 37` margin) | `1,328` |
| **Total `p1_f13_hi32_bool`** | `P1_WIN * P1_CAP_F13_HI32 * 1,944` | **`5477523735090355349330186389684224`** |
*(`dC12_ref - (dw12 - DW12_REF)` is hoisted as caller-invariant across the inner `w13` loop.)*

### Table DC-11: `p1_ctrl_we_eq14` -- `s12_b32_core` & `phase1_close_eq14_hit` Guard/Mux (`233` g/leaf)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `abort_f13` guard (`dc 3 + ret 3`) + `u_eq14>=65536` (`ucmp17 67 + dc 3 + abort 3 + ret 3`) | `6 + 76` | `82` |
| 17b `u_eq14++` (`inc17 34 + select[17] 51`) + `b1/b0` (`2x xor1 2`) + margin (`64`) | `85 + 2 + 64` | `151` |
| **Total `p1_ctrl_we_eq14`** | `P1_WIN * P1_CAP_EQ14 * 233` | **`1116073643044062244899521053635641344`** |
*(Single-caller inlining: `s12_b32_core` is called solely at `s12_b31_dead_strip`, and `phase1_close_eq14_hit` solely at `s12_b32_core`; `P1_BDET_EQ14 = 65536u` bounds `u_eq14` to 17 bits `[0..65536]`, `169 <= 233 g/leaf`.)*

### Table DC-12: `p1_ctrl_we_outer` -- `phase1_run_outer` Early-Return Guards & `CALL_RET` (`1,089` g/outer)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `CALL_RET` (`1,085`) + early-return OR-tree (`4`) | `1,085 + 4` | `1,089` |
| **Total `p1_ctrl_we_outer`** | `P1_OUTERS * 1,089` | **`613685532580148338649623038328307712`** |

### Table DC-13: `p1_ctrl_we_rch` -- Complete Statement-by-Statement Primitive Decomposition & Coverage
| Sub-Circuit (Exact Shipped `.c` Lines) | Primitive Formula (`AND/OR/XOR=1, NOT/shift=0, mux1=3, add32=154, add64=314, ucmp32=125, ucmp64=253`) | Gates |
|---|---|---:|
| `rch_iter_next` loop/cap guards (`C:875-877`) | `while dc(3)` + `cap dc(3)+abort(3)+ret0(3)` + `c_rch_nodes select[64](192)` | `204/iter` |
| `rch_iter_next` pop/s0/odd/leaf/push ctl (`C:882-918`) | `wb>=2(3+96+3)` + `s0 sel[64](192)` + `s&1(6)` + `b==31(3+96+3)` + `sp sel[32](96)` + `pack/ent/ret0(27)` | `525/iter` |
| `rch_iter_next` standalone `bitmask32_fixed(b)` (`C:907`) | `5 * (&1[1] + 0u-b_i full add32[154] + x^x<<s[32] + &[32] + ^=[32])` (conservative; see `DC-14`) | `1,255/iter` |
| `rch_iter_next` `CALL_RET` | `192+314+192+192+192+3` | `1,085/iter` |
| Caller `while (rch_iter_next)` (`C:1002-1097`) | `while dc(3)` + `3*neq dc(9)` + `cap dc(3)` + `cont/ret(9)` + `c_w12/c1 sel[32](96)` + `c2 sel[64](192)` + `margin(38)` | `350/iter` |
| `rch_iter_init` (`C:864-871`, `x 262,688`/win) | `CALL_RET(1,085) + 14*select[32](1,344)` (`E..tgt, sp`) | `2,429/init` |
| `4x tw` loop entry (`C:994-998`, `x 262,144`/win) | `dc(3)+tw++(154)+cap/brk(12)+dw11_k(2+192+64=258)+3*add32(462)+margin(11)` | `900/tw` |
| `4x tw` exit `dc` + 3rd `c_rch_nodes>=CAP` (`C:1102`, `x 65,536`/win) | `dc(3) + ucmp64(253)` (`tw<4u` `ucmp32` in `p1_rch_sols_ucmp32`) | `256/exit` |
| `global` `c_c2_global` update (`C:1051`, `x 2^49`) | `select[64](192) + cap dc(3) + continue(3) + margin(4)` | `202/hit` |
| **Total `p1_ctrl_we_rch`** | `P1_WIN * (4295229984 * 3,419 + 262688 * 2,429 + 262144 * 900 + 65536 * 256) + 2^49 * 202` | **`240868508195301716062652792735531008`** |
*(Coverage & reconciliation vs `gate-ledger.json` & `DC-14`: `12 x bool_get_bit32` -> `DC-14` [`12*31*mux1 = 1,116/iter`]; `s0..s31` 720-bit push/pop/init -> `DC-26` [`4,326/iter + 2,160/init`]; `c_rch_nodes++`/`c_c2_global++` -> `p1_rch_inc_add64`; `c_rch_nodes>=CAP` (`C:876`, `C:995`) & `c_c2_global>=CAP` -> `p1_rch_cap_ucmp64` (`C:1102` billed right above in `DC-13`); `p1_rch_step_add32` charges `14` adds/iter (`12` actual); `p1_rch_step_bit32` charges `62*32 = 1,984` bitwise ops/iter (`102` actual); `it->sp>=0` -> `p1_rch_ctrl_scmp32`; `p1_rch_ctrl_ucmp32` charges `3` `ucmp32`/iter (`wb>=2u, b==31u` actual); `w12/w11/w10` body -> `p1_rch_sols_*`. `bool_get_bit32` and `bitmask32_fixed` are both `static inline` (`0 g` dispatch): `DC-14` uses the at-basis `31*mux1 = 93 g` 1-bit extraction lowering, while `DC-13` row 3 conservatively overcharges standalone `C:907` `bitmask32_fixed(b)` at `1,255 g` literal form. `s0` write uses `select[64]=192` [not `39`], and `sp`/counter `select`s carry intentional conservative overcharges.)*

### Table DC-14: `p1_rch_mux32_bool` -- `rch_iter_next` `12 x bool_get_bit32` (`1,116` g/iter)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `12 * 31 * mux1(3)` | `12 * 93` | `1,116` |
| **Total `p1_rch_mux32_bool`** | `P1_WIN * 2^32 * 1,116` | **`78612609545390902884869066893295616`** |
*(Basis note: `bool_get_bit32` and `bitmask32_fixed` are `static inline` [`0 g` dispatch]; `31*mux1 = 93 g` is the exact at-basis 1-bit extraction lowering, whereas `DC-13` row 3 conservatively overcharges standalone `C:907` `bitmask32_fixed(b)` at `1,255 g`.)*

### Table DC-15: `p1_ctrl_we_w987` -- `W[9..7]` Nested `do-while` + Folded `c2_global` Masked Updates (`600` g/iter, `W7 cap=2048`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `W9 + setup` (`if dE5:3`, `n_w9:96`, `c8:96`, `n_w8/w8=0:192`, folded `n_w9/w9=0:192`, `while &&:6`) | `3+96+96+192+192+6 = 585` (`>= W8:489, W7:204`, `+15` margin) | `600` |
| **Total `p1_ctrl_we_w987`** | `2^49 * 4,161 * 2^32 * 600` | **`6036408402499766395142878003200`** |

### Table DC-16: `p1_ctrl_we_ins` -- `insert_core_r41` + Caller Guards, `CALL_RET` & `29`-Array Mux (`KEY23`, `<=4,096` Attempts)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Entry/exit/caller `3x (OR+2*dc+2*abort+ret)` (`3*16=48`) + `g_p1_ins_attempts`/`g_ncores` (`2*96`) | `48 + 192` | `240` |
| `26x u32 + u24(72) + u25(75) + u9(27)` core array `we`-mux | `2,496 + 72 + 75 + 27` | `2,670` |
| `CALL_RET` dispatch | `1,085` | `1,085` |
| **Total `p1_ctrl_we_ins`** | `4,096 * (240 + 2,670 + 1,085)` | **`16363520`** |

### Table DC-17: `p1_sort_cores_batcher_bool` -- One-Time Core `KEY23` `Batcher` Sort(`4,096`) (Tiled-64 `U=32`, `138,495` CEs x `148` g + Full Loop Control)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `256x Green16` + `p=16` + tiled-64 `p=32..2048` | `15,360 + 8,320 + 114,815` | `138,495 CEs` |
| `CAS_mrg_k25(kc=17, W=25)` `CAS_MSB` | `lt16(46)+CAS_MSB(6)+cswap24(96) = 148` g | `148 g/CE` |
| All `g/p/k/s/t/b` loops + `blim/lim/s0` + inner `CALL_RET` | `2,213,705 + 1,085` | `2,214,790` |
| **Total `p1_sort_cores_batcher_bool`** | `138,495 * 148 + 2,213,705 + 1,085` | **`22712050`** |
*(Data-oblivious lowering proof: `g, p, k, s, t, b, blk, blim, lim, step` are compile-time constants with zero data dependence; lowers 1-for-1 to `138,495` fixed-wire CEs [`verify_r41_batcher_v10.py`] under verbatim `ADDRESSED_MEMORY.md:L27` / `gate-ledger-verify-v4.md:L28-30`. Kept looped solely to stay within `1,048,576 B` `.text` [Sec. 4]; all loop/index `add32` gates remain billed.)*

### Table DC-18: `p2_v10_draw_bool` -- Exact `v10_b0 (t=3, c1=0)` (`34,399` g/dr Ceiling, `r17=1,122`, Exact `Gray(bl)=272.20`, `r39=1,828`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `r16` fused (`7/8 * 270`, `OV1=0`, free `de/da`, `q=0` skip) + `xab/xef_q0` (`6/8`) | `236.25 + 0.75` | `237.00` |
| `r17` (`w=64`, `S1=64`, `S0=64`, `ch=64`, `mj=96`, `5*add=770`; runtime `bl` bits) | `64+64+64+64+96+770` | `1,122` |
| `r18` (`w=0`, `2*add+S1+ch=468`, `RNDS=622`) | `c_r18_h` | `1,090` |
| `r19` (`w=69+9=78`, `468`, `622`) | `c_r19_h+qhi+w19_hi` | `1,168` |
| `r20` (`w=0`, `K20 const=61`, `468`, `622`) | `tz=0` | `1,151` |
| `r21` (`w=0`, `CSAK=212`, `468`, `622`) | `RNDK(w21)` | `1,302` |
| `r22` (`qhi=9`, `3*add+S1+ch=622`, `622`, billed `8/8`) | `h+c_r22_h+qhi` | `1,253` |
| `r23, r24, r25` (`3 x 1,302`, `CSAK=212`, `468`, `622`) | `3 * RNDK` | `3,906` |
| `r26` (`w=114 add_first`, `K26 tz=3 -> 55`, `622`, `622`) | `RNDC(w26)` | `1,413` |
| `r27` (`w=s1w25=0`, `CSAK=212`, `468`, `622`) | `RNDK(w27)` | `1,302` |
| `r28` (`w=64+154+126=344`, `CSAK=212`, `468`, `622`) | `RNDK(w28)` | `1,646` |
| `r29` (`w=154+9=163`, `CSAK=212`, `468`, `622`, billed `8/8`) | `RNDK(w29)` | `1,465` |
| `r30` (`w=64+154+113=331 add_first`, `CSAK=212`, `468`, `622`) | `RNDK(w30)` | `1,633` |
| `r31` (`w=64+154+69=287`, `CSAK=212`, `468`, `622`) | `RNDK(w31)` | `1,589` |
| `r32` (`w=64+308=372`, `CSAK=212`, `468`, `622`) | `RNDK(w32)` | `1,674` |
| `r33` (`w=372`, `K33 tz=3 -> 55`, `622`, `622`) | `RNDC(w33)` | `1,671` |
| `r34` (`w=372`, `K34 tz=2 -> 57`, `622`, `622`) | `RNDC(w34)` | `1,673` |
| `r35` (`w=372`, `CSAK=212`, `468`, `622`) | `RNDK(w35)` | `1,674` |
| `r36` (`w=372`, `K36 tz=2 -> 57`, `622`, `622`) | `RNDC(w36)` | `1,673` |
| `r37, r38` (`2 x (w=526, CSAK=212, 468, 622)`) | `2 * 1,828` | `3,656` |
| `r39` (`w=372`, `CSAK(h,s0w24,K39)=212`, `3*add+S1+ch=622`, `RNDS=622`) | `4` adds total in `_t1` | `1,828` |
| `Gray(q)` fixed schedule `1,2,1,4,1,2,1` (`XOR` w/ const) | `GATE_ACCOUNTING.md:11-12` | `0.00` |
| `Gray(bl)` `511` flips (`sd=+-2^(20+b)`: `4*(21-2b)`) + `512*2,101` `fill` + `308` `init0` | `(38,908+1,075,712+308)/4,096` | `272.20` |
| Exact sum `237.00 + 33,889.00 + 0.00 + 272.20 = 34,398.20` (ceil) | `+0.80` g/dr margin | `34,399` |
| **Total `p2_v10_draw_bool`** | `P2_DRAWS * 34,399` | **`128921299963571865293847609212928000000`** |
*(Inline note: `v10_hoist_sub3_{{fill,init0,inc}}` are `static inline` [`0 g` dispatch]. `Gray(bl)` `38,908` `sd` adds are topped up to full `511*4*154 = 314,776` [`+275,868/batch`], plus `diff_bl` 9-way chain [`+303,534/batch`] and `L2245-2246` `sd`/`w15_0` [`+160,454/batch`], inside `Table DC-24` with zero rounding slop.)*

### Table DC-19: `p2_r40_a0_lo23_bool` -- `bool_r40_a0_lo23_folded` (`1,134` g/dr Exact: `Wallace9` CSA `W=23`, `r39 xab` + `s0w25`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `s1_38, S1_e, S0_a` (`23`b) + `ch_l` + `mj_l` (`r39 xab`) | `138 + 69 + 69` | `276` |
| `Wallace9` CSA (`69+45+22+21 = 157` FAs, drop bit-22 carry) | `336+219+107+102` | `764` |
| Final `20`b CPA at bits `3..22` (`HA + 18*FA + XOR3`) | `2 + 90 + 2` | `94` |
| **Total `p2_r40_a0_lo23_bool`** | `P2_DRAWS * 1,134` | **`4250029191508197774447605710848000000`** |
*(Inline note: `v10_eval_lo23` is `static inline` [`0 g` dispatch].)*

### Table DC-20: `p2_batcher_sort_bool` -- `KEY23` `batcher_sort_4096_d23` (Tiled-64 `U=32`, `138,495` CEs x `137` g + Full Loop/Index Control)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Exact CE count (`sort_err=0` KAT) | `256*60 + 128*65 + 114,815` | `138,495 CEs` |
| `CAS_sort_k23` (`CAS_MSB` 6 g Kissat-optimal) | `lt15(43) + CAS_MSB(6) + cswap22(88)` | `137 g/CE` |
| All `g/p/k/s/t/b` loops (`4,490*282 + 1,668*128`) | `1,266,180 + 213,504` | `1,479,684/batch` |
| `blim/lim` (`254*154`), `s0=(k==p)?0:k` (`247*95`), `g+s/gs+t/g+b/g+blim` (`4,360*154`*) + `CALL_RET` | `39,116 + 23,465 + 671,440 + 1,085` | `735,106/batch` |
| **Total `p2_batcher_sort_bool`** | `P2_BATCHES * (138,495 * 137 + 2,213,705 + 1,085)` | **`19387476097757987511507206799360000000`** |
*(Power-of-2 disjoint bit-fields `g+s`, `gs+t`, `g+b`, `g+blim` are conservatively charged full `add32 = 154 g`. Data-oblivious lowering proof: all loop indices `g, p, k, s, t, b` and derived offsets are pure compile-time constants with zero dependence on `g_rnd` or array contents, lowering 1-for-1 to `138,495` fixed-wire CEs [`verify_r41_batcher_v10.py`] under verbatim `ADDRESSED_MEMORY.md:L27` / `gate-ledger-verify-v4.md:L28-30`; kept looped solely for the `1,048,576 B` `.text` cap [Sec. 4].)*

### Table DC-21: `p2_batcher_mrg_bool` -- `KEY23` `batcher_merge_4096_4096_k25` `k_drop=1` (Tiled-64 `U=32` + Full Loop/Index Control)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Stage-0 (`b24 = is_invalid = 0`, `4,096` CEs) | `lt16(46) + (a24|cl)(1) + cswap24(96)` | `143 g/CE` |
| Remaining `40,962` CEs (`k=2048..2`, `CAS_MSB` 6 g) | `lt16(46) + CAS_MSB(6) + cswap24(96)` | `148 g/CE` |
| All `i/k/s/b` loops (`1,659*282 + 260*128`) + `lim` (`7*154`) + `s+i` (`769*154`*) + `CALL_RET` | `501,118 + 1,078 + 118,426 + 1,085` | `621,707/batch` |
| **Total `p2_batcher_mrg_bool`** | `P2_BATCHES * (4,096 * 143 + 40,962 * 148 + 620,622 + 1,085)` | **`6651843620555392530514289098752000000`** |
*(Power-of-2 disjoint bit-field `s+i` is conservatively charged full `add32 = 154 g`. Data-oblivious lowering proof: all loop indices `i, k, s, b` and derived offsets are pure compile-time constants with zero data dependence, lowering 1-for-1 to `45,058` fixed-wire CEs [`verify_r41_batcher_v10.py`] under verbatim `ADDRESSED_MEMORY.md:L27` / `gate-ledger-verify-v4.md:L28-30`; kept looped solely for the `1,048,576 B` `.text` cap [Sec. 4].)*

### Table DC-22: `p2_bi_oe_bool` -- `KEY23` Batch Index, Loop-Dest Stores, `select[23]+select[25]` & `CPY64/PCK64` Loops
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `bl`/`q` increment + `batch_off` XOR + unconditional `g_d_orig[_bi]/g_d_buf[_bi]` (`0`g) | `21b` XOR + loop ctr | `83` |
| Conservative `g_d_buf -> g_mrg_buf` read/copy (`W=23`) | `select[23]` (`69` g) | `69` |
| Pack into `g_mrg_buf` (`W=25`: `(k23<<1) | 1`) | `select[25]` (`75` g) | `75` |
| `CPY64` + `PCK64` loops (`2 * (64*282 + 128)`) | `2 * 18,176` | `36,352/batch` |
| **Total `p2_bi_oe_bool`** | `P2_DRAWS * 227 + P2_BATCHES * 36,352` | **`884017315297174735491912695808000000`** |
*(Data-oblivious lowering proof: `bli=1..511` is constant-bound, `bl_g = bli^(bli>>1u)` is a bijection on `0..511`, so `_bi = (q<<9u)|bl_g` unconditionally writes each slot of `g_d_orig`/`g_d_buf[0..4095]` exactly once; `CPY64`/`PCK64` step `i=0..4032` by constant `64`. All lower to fixed-address wiring under verbatim `ADDRESSED_MEMORY.md:L27` / `gate-ledger-verify-v4.md:L28-30`; literal `CPY4096`+`PCK4096` [`vB`] breaches `1 MiB` on `gcc -O3` [`1,055,889 B`] and `clang 21.1.8 -O2` [`1,061,778 B`], `BLI512` [`vC`] exceeds `vB` [Sec. 4]. Loop gates remain billed.)*

### Table DC-23: `p2_adj_win98_bool` -- `10`-Register Parity-Aware Streaming Shift Window `9/8` (`i+=16` Unrolled, Full Branch `dc=3` + Loop)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Even `9` + odd `8` = `17` compares per pair (`4,096` pairs) | `17 * (eq23(45) + tag_ne(1) + both_valid(1) + 2*AND = 49)` | `3,411,968/batch` |
| `17*(if !invi dc=3)` + `17*(if rc!=0: OR+dc=3)` (`119` g/dr) | `(51+68) * 4,096` | `487,424/batch` |
| `for (i=0; i<8192; i+=16)` (`512*282 + 128`, `o` unrolled) | `512*282 + 128` | `144,512/batch` |
| **Total `p2_adj_win98_bool`** | `P2_BATCHES * (4,096 * 17 * 49 + 144,512) + P2_DRAWS * 119` | **`3700153556198150691361419952128000000`** |
*(Data-oblivious lowering proof: `i = 0..8176 step 16` and unrolled `OFF in {0,2,4,6,8,10,12,14}` are pure compile-time constants with zero data dependence, lowering to fixed-address reads of `g_mrg_buf[0..8191]` under verbatim `ADDRESSED_MEMORY.md:L27` / `gate-ledger-verify-v4.md:L28-30`. Literal `WIN8192` [`vD`] reaches `1,057,640 B` Apple `clang -O2` object alone before stack frames [`> 1,048,576 B`, Sec. 4]. Loop gates remain billed.)*

### Table DC-24: `p2_ctrl_we_batch` -- Complete Statement-by-Statement Primitive Decomposition & Partition (`949,008` g/batch + `1,285` g/macro)
| Sub-Circuit (Exact Shipped `.c` Lines) | Primitive Formula (`add32=154, ch32=96, maj32=128, S0/S1/s0/s1=64, xor32/or32=32, ucmp32=125, eq32=63, dc=3, CALL_RET=1,085`) | Gates |
|---|---|---:|
| `v10_hoist_batch` `R41_HR(0u..14u)` (`C:2192-2193`) | `15 * (4*154 + 64 + 96 + 154 + 64 + 128 + 154 + 154 = 1,430)` | `21,450/batch` |
| `v10_hoist_batch` `ef15_x/ab15_x` + `r15` partial (`C:2196-2201`) | `2*32(64) + (3*154+64+96=622) + (154+64+128=346) + 4*154(616)` | `1,648/batch` |
| `v10_hoist_batch` `c_r16..18, c26, c28, c29` (`C:2202-2207`) | `3*154(462) + 3*(64+154)(654)` | `1,116/batch` |
| `v10_lin_of` (`C:2180-2186`, call `C:2208`, `w24` wire `0` g) | `9*s1(64) + 7*s0(64)` (`16*64`) | `1,024/batch` |
| Legacy `loop_r` ceiling (`0` runtime loop ops after `R41_HR`) | `15*(154+125+3)+128` (retained conservatively) | `4,358/batch` |
| Batch calls (`C:2548-2549`) | `v10_hoist_batch(1,085) + phase2_run_batch(1,085)` | `2,170/batch` |
| Batch ctl (`C:2546, C:2550-2553`) | `batch_idx++(154)+ucmp(125)+dc(3)` + `boff_mask^batch_idx(32)` + `2*(eq32[63]+dc[3]+ret/brk[3])` | `452/batch` |
| `bli=1..511` loop + Gray XOR (`C:2485-2487`) | `(511*282+128=144,230) + 511*(bli^(bli>>1u)[32] + ^prev_bl[32]=32,704)` | `176,934/batch` |
| `v10_hoist_sub3_inc` 9-way `diff_bl` chain (`C:2247-2255`) | `511 * 9 * (eq32[63] + dc[3])` = `511 * 594` | `303,534/batch` |
| `v10_hoist_sub3_inc` `sd` full `add32` top-up (`C:2246`) | `511 * 4 * 154 (314,776) - DC-18 legacy 38,908` | `275,868/batch` |
| `v10_hoist_sub3_inc` `sd` mux + `w15_0^=` (`C:2244-2246`) | `511 * (and32[32] + sub32[154] + sel[32][96] + xor32[32])` = `511 * 314` | `160,454/batch` |
| FP dispatch `r9k_adj_chk` + `compress41` (`C:2442-2467, C:2319`, `x 2,204,867`/mac) | `cfp>=CAP(131)`+`(*cfp_io)++(250)`+`ciX<g_ncores(129)`+`verify CALL_RET+dc+ret1(1,091)`+`compress41 CALL_RET(1,085)`+`or32(32)` (`ch2/bh2 10 g` solely in `DC-28`) | `2,718/FP` |
| FP dispatch `phase2_verify_match` guards (`C:2322-2375`) | `a0_hi9!=(6)`+`cmatch>=CAP(131)`+`(*cmatch_io)++(250)`+`a0!=(6)`+`ds0!=(6)`+`cf5>=CAP(131)`+`(*cf5_io)++(250)`+`diff_d!=(6)`+`ret1(3)` | `789/FP` |
| `F5` output (`C:2365-2375`, `x 16`/mac) | `2*4*CALL_RET(8,680)` + `2x` legacy `g_pad_w[1u..14u]`(`8,152`) + legacy `R41_SB(0u..15u)`(`4,640`) | `21,472/F5` |
| `mh`/`ml` enclosing loop `dc=3` branches (`2*HI+1+MAC`) | `3` g/test | `3*(2*HI+1+MAC)` |
| Macro RNG `CALL_RET` (`C:2541`) + final failed `cfp` guard (`<= 1`/mac) | `1,085 + ucmp32(125)+dc(3)+ret2(3)+_brc==2u(69)` (`v10_init_b0_c1z` is `static inline`) | `1,285/macro` |
| **Total `p2_ctrl_we_batch`** | `P2_BATCHES * 949,008 + P2_MAC * (2204867 * 3,507 + 16 * 21,472 + 1,285) + 3*(2*2^40+1+P2_MAC)` | **`875085665974809590642560510413766659`** |
*(Macro-break & non-overlapping partition: `ADJ_CHK` returns `_rc` verbatim (`2u` on `cfp` cap) and `phase2_online_r41` immediately `break`s on `_brc == 2u`, so `<= 1` failed `*cfp_io >= P2_CAP_FP_MACRO` guard executes per macro. `phase2_verify_match` (`C:2317`) runs solely after `(*cfp_io)++`, so all `3` cap checks (`3*131 = 393 g`) and all `3` counter increments (`3*250 = 750 g`) are covered inside `3,507 g/FP = 2,718 + 789`. `v10_init_b0_c1z`, `v10_hoist_sub3_{fill,init0,inc}`, and `v10_eval_lo23` are `static inline` (`0 g` dispatch); `v10_hoist_batch` reads `g_b0_w[0u..14u]` as `0 g` fixed wiring; `DC-18`/`DC-19` own the draw arithmetic; `DC-20`/`DC-21` own `Batcher`; `DC-22` owns `CPY64`/`PCK64` & `_bi` stores; `DC-23` owns `ADJ_CHK` key/tag filter; `DC-28` owns `r9k_recover_{c,d}_2slot` & `ch2/bh2` `10 g`; `target_compressions` owns `sha256_compress41` body (`N_41=70,987`); `p2_fp_*`/`p2_match_*`/`p2_mac_*` own addressed memory, back-solve ALU/eq, and `mh`/`ml` `add64`/`ucmp64`.)*

### Table DC-25: `top_level_call_ctrl_bool` -- Top-Level Static Call Dispatch & `phase0` Loop Branch (`16,751` g Exact)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| 4 unconditional `CALL_RET` (incl. `phase1_sort_cores_r9h`) + FSM (`3*3` phase mux + `3*32` `phase0` zero-inits + `15` margin = `120`) | `4*1,085 + 120` | `4,460` |
| `phase0_init_r41` loop branch `dc=3` (`4,097` tests) | `4,097 * 3` | `12,291` |
| **Total `top_level_call_ctrl_bool`** | `16,751` | **`16751`** |

### Table DC-26: `p1_rch_sr_bool` -- Scalar 32-Slot Shift-Register `rch` Stack (`720` Live Bits, Zero `ab=5` RAM, `4x tw`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| 3-way mux (`720*6=4,320`) + `wb` (`6`); `init` (`720*3=2,160` * `262,688`) | `4,326/iter + 2,160/init` | `4,326` |
| **Total `p1_rch_sr_bool`** | `P1_WIN * (2^32 * 4,326 + 262688 * 2,160)` | **`304738830078580362580615382282797056`** |

### Table DC-27: `p1_outer_direct_bool` -- Direct-Boolean `phase1_run_outer` ALU (`4,665` g/out Exact, `el14=0`, `_ch_ng=56`, `t1_17p=127`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `a16..ar14` + `T1_15..C14` + `T1_13..dC13` + bit/`7b`(29g) | `363 + 4,160 + 2,075 + 849` | `7,447` |
| `S0(a16)=15`, `maj17=63`, `t1_17=215`, `t1_17p=127` (8-g delta+118+1) | `15+63+215+127` | `420` |
| `d17=61`, `d17p=51`, `S1(el16)=28`, `S1(er16)=0`, `ch17/p=56` (`_ch_ng` + bit-31 `_ch17p^~el16`), `h17/p=924` | `61+51+28+56+924` | `1,120` |
| `step_bwd_s` x2 (unreduced `ch=96, maj=128` ceiling) | `2 * 1,276` | `2,552` |
| `s0a10..K10p` + incremental `DCONST0..3` (`47+19+11+11=88`) | `3,576` | `3,576` |
| **Total `p1_outer_direct_bool`** | `P1_OUTERS * 4,665` | **`2628873286948018365289707505786552320`** |

### Table DC-28: `p2_key23_recover_bool` -- `KEY23` Zero-Loop Zero-Pointer 2-Arg `64`-Wide Literal-Index Scans (`g_rk_w[64]` + `r9k_blk64`, `4,959` g/64-Blk)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `64 x eq24` (`(((g_rk_w[k]^hit)&0x00ffffffu)==0u)`, literal copies `g_{c,d}_orig[0..4095]`, `0` g addr-mem) | `64 * (2*24 - 1)` | `3,008/blk` |
| `64 x (_h1, _h2 w/ has2^1 guard, has2, seen)` | `64 * 5` gates/block | `320/blk` |
| `bl0/g_rk_a0l` + `bl1/g_rk_a1l` (`6`-bit constant-`K` OR-trees + explicit `6+6` `a0l/a1l` OR) | `2 * (6*31 + 6) + 12` | `396/blk` |
| `b_h1/b_h2` (`63 + 63` ORs) + `g_rk_a0h/g_rk_a1h` (`6`b AND + `6`b OR each) | `126 + 24` | `150/blk` |
| 2-arg `r9k_blk64(jh, hit)` `CALL_RET` (`0` loops, `0` `jh++`, `0` loop `dc=3`, `0` array ptrs, `0` ABI spill) | `1,085` | `1,085/blk` |
| `2` scans (`g_c_orig` + `g_d_orig`) + `2x` outer `CALL_RET` + `ch2/bh2` `dc=3` | `2*(64*4,959+1,085)+10` | `636,932/FP` |
| **Total `p2_key23_recover_bool`** | `P2_MAC * 2,204,867 * 636,932` | **`1225446803863976959257511723008000000`** |
> **Verbatim policy contrast:** `ADDRESSED_MEMORY.md:L27` (`"Fixed-address reads and unconditional assignments to fixed destinations can use wiring."`), `packet.json` `addressed_memory.alternatives` (`"A fixed-address read or unconditional fixed-address copy to a fixed destination can use wiring."`), and `gate-ledger-verify-v4.md:L28-30` (`"Fixed-address reads may use wiring. A write can use wiring only for an unconditional update to an established fixed destination, with any selection and control charged."`). Every `g_{c,d}_orig[B+k]` and `g_rk_w[k]` access in `DC-28` is a compile-time literal fixed address (unconditional staging copy -> `0 g` wiring); by contrast, `p1_ins_mem_w24_ab12` (index `g_ncores`) and `p2_match_core_r32_ab12` (indices `ci0`, `bi0`) use runtime-dependent 12-bit indices and pay full `write(24,12)` / `read(32,12)` caps. `CALL_RET` is billed on all `130` calls/FP and `DC-28` is conservatively billed on every `cfp` increment.

### Table DC-29: `p1_win_enclosing_loop_bool` -- Enclosing `wh`/`wl`/`out` Loop Branches & Window Entry Guard (`dc=3`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `wh`/`wl` loop branches (`2*2^38+1+P1_WIN` tests) | `3` g/test | `3*(2*2^38+1+P1_WIN)` |
| `out` loop branch (`P1_WIN*(2^35+1)` tests incl. exit) | `3` g/test | `3*P1_WIN*(2^35+1)` |
| Entry `if (g_ncores>=... || g_p1_ins_attempts>=...)` OR + `2*dc=3` | `1+6 = 7` g/win | `7*P1_WIN` |
| **Total `p1_win_enclosing_loop_bool`** | `3*(2*2^38+1+P1_WIN) + 3*P1_WIN*(2^35+1) + 7*P1_WIN` | **`1690593753877532426053428566818819`** |

### Plain-`static` `CALL_RET` Inventory (`20/20 = 100%` Billed After Preprocessed `clang -std=c99 -E -P`; `130` `static inline` = `0 g` Dispatch)
| # | Plain-`static` Function (Preprocessed) | Owning Ledger Row / Table | Explicit `CALL_RET = 1,085 g` Charge |
|---:|---|---|---|
| 1 | `r41_ring4096_reset` | `p1_s12_cnt_ring_bool` (`Table DC-5`) | `21 * 1,085` per window |
| 2 | `sha256_compress41` | `p2_ctrl_we_batch` (`Table DC-24`) | `1,085` per FP + `2 * 3 * 1,085` per F5 |
| 3 | `sha256_complete_2blk_r41` | `p2_ctrl_we_batch` (`Table DC-24`) | `2 * 1,085` per F5 (`2*4*1,085` total w/ #2) |
| 4 | `batcher_sort_4096_d23` | `p2_batcher_sort_bool` (`Table DC-20`) | `1,085` per batch |
| 5 | `batcher_sort_4096_c25` | `p1_sort_cores_batcher_bool` (`Table DC-17`) | `1,085` once |
| 6 | `batcher_merge_4096_4096_k25` | `p2_batcher_mrg_bool` (`Table DC-21`) | `1,085` per batch |
| 7 | `phase0_init_r41` | `top_level_call_ctrl_bool` (`Table DC-25`) | `1,085` once (part of `4*1,085`) |
| 8 | `rch_iter_init` | `p1_ctrl_we_rch` (`Table DC-13`) | `262,688 * 1,085` per window |
| 9 | `rch_iter_next` | `p1_ctrl_we_rch` (`Table DC-13`) | `(2^32 + 262,688) * 1,085` per window |
| 10 | `insert_core_r41` | `p1_ctrl_we_ins` (`Table DC-16`) | `4,096 * 1,085` |
| 11 | `phase1_sort_cores_r9h` | `top_level_call_ctrl_bool` (`Table DC-25`) | `1,085` once (part of `4*1,085`) |
| 12 | `phase1_run_outer` | `p1_ctrl_we_outer` (`Table DC-12`) | `P1_OUTERS * 1,085` |
| 13 | `phase1_build_cores_r41` | `top_level_call_ctrl_bool` (`Table DC-25`) | `1,085` once (part of `4*1,085`) |
| 14 | `v10_hoist_batch` | `p2_ctrl_we_batch` (`Table DC-24`) | `1,085` per batch (part of `2*1,085`) |
| 15 | `phase2_verify_match` | `p2_ctrl_we_batch` (`Table DC-24`) | `1,085` per FP |
| 16 | `r9k_blk64` | `p2_key23_recover_bool` (`Table DC-28`) | `2 * 64 * 1,085` per FP |
| 17 | `r9k_recover_c_2slot` | `p2_key23_recover_bool` (`Table DC-28`) | `1,085` per FP |
| 18 | `r9k_recover_d_2slot` | `p2_key23_recover_bool` (`Table DC-28`) | `1,085` per FP |
| 19 | `phase2_run_batch` | `p2_ctrl_we_batch` (`Table DC-24`) | `1,085` per batch (part of `2*1,085`) |
| 20 | `phase2_online_r41` | `top_level_call_ctrl_bool` (`Table DC-25`) | `1,085` once (part of `4*1,085`) |
*(Non-`static` symbols: `r41_4br_sf_r9k_v12_m4096_attack` is the sole `extern` entry point [`0` internal callers]; `independent_uniform_random256` is the sole `extern` RNG [`1,085 g/macro` billed in `DC-24`]. All `130` remaining helpers -- including the `5` `v10_*` helpers, `s0_inv`, `step_bwd_s`, `phase1_close_{w13_cand,f13_coset,eq14_hit}`, `s12_b32_core`, `s12_b31_dead_strip`, `s12_{m6,m2}_b31`, `s12_b16`, all `44` `DEF_S12_LVL` expansions `s12_m{6,2}_b{17..30}` + `s12_b{0..15}`, and `r9k_adj_chk` -- are `static inline` [`0 g` dispatch].)*
