# Ordinary Two-Block Collision Attack on 39-Step SHA-256 in Under One MiB (Published-Core Champion `id=351`, Gate-Ledger Native)

## 1. Target, Output, and Attribution

Target profile: `sha256-r39-prefix-v1` (FIPS 180-4 SHA-256 reduced to compression steps `0..38`, standard fixed IV, standard feed-forward, standard FIPS 180-4 padding).
Attack class: `ordinary-collision` (`success_probability >= 0.39`).
Gate-ledger constants for `sha256-r39`: literal 39-step compression numerator `N = 67,133` gates, canonical 32-byte complete-hash denominator `D = 59,073` gates, neutral aggregate cap `K = 6,375` gates.
Peak memory: itemized walk-phase total `1,011,289` bytes (`987.59 KiB`), plus `30,000` bytes headroom (`1,041,289` B), bounded by the import-time assertion `<= 1,043,421` bytes (`1,018.97 KiB <= 2^20 = 1,048,576` bytes, `37,287` B actual / `5,155` B asserted spare), so `memory_log2_bytes = 20`.

This submission builds directly on the four-free-word claw-and-list framework of Porechna et al. (`arXiv:2611.38903`, Zenodo `doi:10.5281/zenodo.24556799`, HashSmash PR #1809 / `76d8a279`, anchored on accepted `d3a46ae6` and `0xplemonade`'s `a3eb4a8a` CV screen) atop the 39-step SHA-256 differential characteristic of Li et al. (`ePrint 2026/1120`, Table 10).
We replace Table 12's semi-free-start (SFS) advice tuple with the on-fibre published-core optimum `id=351` on fibre `h4 = 0x008d17b4` (`K4_HD = 0`), expanding the rule-generated Pure-Good list `10.681x` (`103,620,408` entries across `68` kappa-groups and `280 < 300` bit-sliced blocks) while keeping peak RAM below `1 MiB`, pricing every empirical window and tail factor at conservative one-sided statistical lower confidence bounds (`99%` Clopper-Pearson `R_LB`, `99.5%` Student-t `K4_EN_F9_LB`, and `99.9%` Student-t `p_tail`), and enforcing exact per-category Boolean-gate limits on every halt path of `experiments/r39joint_k4.py`.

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

### 2.2 Self-Contained Advice Construction and Selection Cost Audit (`<= 2^43` Target Compressions)

The one-time offline procedure that selects `id=351` and constructs `(CV_351, MP_351, M_351)` consists of three deterministic/search stages whose total work fits with `> 7x` headroom inside the charged `2^43` literal 39-step target compressions (`2^43 * 67,133 = 5.905e17` gates, `preprocessing_log2 = 43.0`):
1. **Published-core tuple enumeration (`< 2^32` integer ops = `< 2^28.6` comp-eq):** Fixing the published differential core of Li et al. (`ePrint 2026/1120`, Table 10: `A[12..15]`, `E[12], E[13], E[15]`, `W[16] = 0xbca1c321`, `W[17] = 0x71e9ba98`, `Delta s0(W12) = 0xf9fe232c`, and step `16..38` differences) leaves 5 32-bit state words `(E14, E11, E10, E9, E8)` subject to the step-12..14 `If`/`Maj`/`Sigma1` modular-difference equations. A bit-serial carry/borrow DP over bits `0..31` enumerates all `1,224` valid published-core tuples deterministically in `< 2^32` word operations.
2. **Fibre and Pure-Good list-size scoring (`~2^35.7` K-ops = `~2^32.3` comp-eq):** For each of the `1,224` tuples, the exhibited import-time automaton (`_k4cls` + `_k4fe` in `experiments/r39joint_k4.py`, `46.11M` word ops/tuple) scores candidate fibres and rule-list densities (`1,224 * 46.11M = 5.64e10 ≈ 2^35.7` word ops, equal to `5.64e10 * 6,375 / 67,133 = 5.36e9 ≈ 2^32.3` 39-step compressions), uniquely identifying `id=351` (`h4 = 0x008d17b4`, `103,620,408` entries across `68` groups / `280` blocks) BEFORE running the SFS collision search.
3. **Single-tuple 39-step SFS collision construction (search space `2^160`, `~2^36` expected / `< 2^40` at `99.999988%` success, charged `2^43`):** With `id=351`'s `(A[10..15], E[10..15], W[8..15])` fixed and `(W16 = G16, W17 = 0x71e9ba98)` solved deterministically by the exhibited `solve_row_exact(..., 16/17)` fibre DFS (`1,944` ops) inside `verify_advice_construction()` (fixing `(W0, W1, W2)` via the `W16`/`W17` schedule relations), the `5` message words `W[3..7]` remain completely free (`2^160` independent search space, in addition to the `256`-candidate `W[15]` slice demonstrated in `verify_advice_construction()` at `422` ops/cand). For every choice of `W[3..7]`, the exhibited `invert_downward` bijection deterministically yields a common `CV0 == CV1` preserving steps `0..17`, `W16 = G16`, `W17 = 0x71e9ba98`, and `h4(a2, a3) = 0x008d17b4` identically while re-randomizing the step `18..38` schedule `W[18..38]` (`< 1` literal 39-step compression per candidate including downward inversion and early-exit forward test). At the step `18..38` free-start collision probability `~2^-36` established in `ePrint 2026/1120` (Table 10) and empirically reproduced in `76d8a279` Section 9 (`93` SFS pairs generated in `93 * 2^36 = 2^42.54` compressions), testing `2^40` candidates from this `2^160` space fails with probability `<= (1 - 2^-36)^(2^40) <= exp(-16) < 1.13e-7` (`99.999988%` success); even a `16x` worse tail rate (`2^-40`) still succeeds with probability `> 1 - exp(-8) > 99.96%` inside our charged `2^43` budget. Summing Stages 1--3 (`< 2^28.6 + 2^32.3 + 2^40 < 2^40.01` comp-eq) leaves `> 7.9x` headroom inside the `2^43 = 8,796,093,022,208` literal 39-step compressions charged in `target_compressions` (and `2^43 * 67,133 / B < 2e-16`, so even `2^45` would change `time_log2` by `0.000000000000` bits).

## 3. Rule-Generated Unpruned `fix-~CUBE18` List

At import time (`_k4build`), `experiments/r39joint_k4.py` deterministically constructs the `W17` lookup structure by rule (zero per-prefix knapsack pruning):
- Candidate `E7` values satisfy the exact step-10 modular-difference DP on `K4_DIF10` restricted to the 18-bit subcube `K4_CUBE = 0xa247cfda` around `K4_E11A = 0xd6086adb`, keeping the two Good `s0(W11)` modular-difference classes `K4_GOOD = {0x2000be60, 0xe000be60}` (`1,792` candidate classes).
- Exact 18-bit prefix automaton (`_k4fe`, `_k4lf`) over `h4(a2, a3) = 0x008d17b4`, `W10 in F10`, and `E6[30] == E7[30]` yields exactly `K4_NG = 68` active kappa-groups, `K4_NC = 512` active classes (at most `8` classes per group), `62,464` distinct 18-bit prefixes packed into `K4_NB = 280` 256-lane bit-sliced blocks (`20` fewer blocks than PR #1809's `300`), `103,620,408` valid `(a2, a3)` entries, and `32,415,852` distinct `(a2, W10)` keys (mean multiplicity `3.1966`, RMS `4.1186`).
- Every block stores its constant lane mask `nm = (1 << n) - 1` precomputed at build time.
- Exact per-F9-claw worst-case `W17` pass operation count (asserted at import): `K4_PASS = 733 + sum_{g in K4_Q} (110 + 401 * len(g[2])) = 120,493` (`-16.1%` vs PR #1809's `143,633`).
- Deterministic import-time list-build worst-case work (asserted in `r39k4-window-small`): `K4_SETUP = _k4c.o + 2^30 = 1,119,848,616` word operations (`_k4c.o = 46,106,792` counted automaton/transposition ops plus `2^30 = 1,073,741,824` worst-case allowance covering `_k4cls` DP + 1,792-key radix/insertion sort `<= 3.21M` ops + 18-bit prefix 1,024-word bitmap dedupe `<= 132K` ops and all remaining module-init statements; charged at `K = 6,375`, `count_basis: worst_case`).

## 4. Program-Enforced 13-Category Boolean-Gate Accounting

The attack entry point (`experiments/r39joint_k4.py --attack`) executes at most `BW = 9,899,347,519,084,253,151,232` independent screened windows (`k4_budget()`), stopping immediately upon finding a two-block collision `(M0 || W1m, M0 || W2m)` verified by full 39-step compression equality (`compress(cv, W1m) == compress(cv, W2m)` with `W1m != W2m`; appending the identical FIPS 180-4 128-byte padding block yields an identical complete 39-step SHA-256 digest).

Inside each window `Attack(win=1<<26, k4=True, screen=1, gcap=GCAP_WIN)`:
1. The counted machine `Mach` maintains 13 exact 1-to-1 Boolean-gate primitive counters `m.c[0..12]` mapped strictly by operation kind to `hashsmash-operation-gate-caps-v7.json` (`jz`/`jeq` -> `equal256` `m.c[5]`; `ne`/`jnz`/`jne` -> `not-equal256` `m.c[6]`; `jge` -> `unsigned-order256` `m.c[7]`), plus 6 zero-gate counters `m.z[0..5]` (`not256`, `fixed-shift256`, `fixed-rotate256`, `one-word-load256`, `one-word-store256`, `move256`, each priced at `0` gates).
2. Every fixed shift/rotate (`m.sl`, `m.sr`, `m.rl`, `m.rr`, `70` call sites, AST-verified `0` runtime-variable shift arguments) uses `0`-gate `fixed-shift256`/`fixed-rotate256`; every runtime-variable shift/rotate (`m.slv`, `m.srv`, `m.rlv`, `m.rrv`) is charged explicitly to `variable-logical-shift256` (`6,137` gates) or `variable-rotate256` (`6,144` gates).
3. Every coarse/lumped helper (`window_setup` kernel generator `allocate()` using fixed-size arrays and a 256-bit free-register bitmask `fmask` with zero sorting and zero dictionaries, computing inline `gops = 4000 + 25*len(recs) + 4*N + 66 + 34*len(recs)` <= `105,000` per two-direction pair vs `P.GCAP = 575,000`; pre-generation CV screen `k4_scr` charged `187` K-ops >= explicit 65-op SWAR body; fixed-size 1,536-slot open-addressing dedupe `k4d` charged `12` lookup / `468` insert; scalar survivor/mate `k4_words` + `expand`; stage-2 spill/restore) is routed via `m.ck(n)` into `m.c[11]` and conservatively priced at `neutral_caps: K = 6,375` gates.
4. Every walk-loop control operation in `run_window()` (`while s.it < s.lim`, `s.it % 16 == 0`, `if s.success: break`, `if s.skip`, `if go`, `if s.win > 1<<21`, `s.lim = s.lim*5//4`, loop-exit checks) and every `LA` initialization step (`256` `or256`, `256` `add256`, `256` `ord256`, `256` `br256`) is explicitly charged to `m.c[0..11]`; zero attack-path control operations are omitted.
5. Every literal 39-step SHA-256 compression (`compress(IV, blk)` on first-block draws, `compress(cv, W1m)` / `compress(cv, W2m)` on key hits, and the `2` reference compressions in `base_setup`) is routed via `m.ch(n)` into `m.c[12]` and priced as `target_compressions` (`N = 67,133` gates).
6. `Attack.run_window()` wraps `window_setup(cv)` (including guard `g0` on every first-block draw and guard `g0b` before every kernel-generator attempt) as well as the entire walk (`iter1`), stage-2 queue flush (`stage2`), and `W17` evaluation (`k4_eval`, `k4q`) inside `try ... except CapStop: pass`.
7. Every call to `s.cap(R, k)` charges its own `13` unsigned-order comparisons (`m.c[7] += 13`) and `13` conditional branches (`m.c[8] += 13`), asserts `all(m.c[i] - s.glc[i] <= GR_DEF[1][i] for i in range(13))` against the provable worst-case per-guard reservation vector `GR_DEF[1] = (60000, 35000, 20000, 20000, 4000, 5000, 5000, 20000, 20000, 544, 544, 660000, 2)`, and raises `CapStop` whenever `any(m.c[i] + GR_DEF[1][i] > GCAP_WIN[i] for i in range(13))`.
8. Provable worst-case inter-guard bounds across every possible execution path (including zero early exits and 256-lane worst cases): `k4q` (`g11` to next guard, 0 early exits across all `280` blocks) <= `49,570` xor, `31,671` and, `17,648` or, `72` add, `2,338` sub, `3,080` ne, `3,093` br, `3,824` K; `cutscan` (`g2`, max over `fast_256` and `slow_256` with all `256` lanes cut, plus guard check) <= `10,497` xor, `9,728` and, `1,282` or, `514` add, `512` sub, `1` eq, `1,283` ne, `526` ord, `786` br, `512` vsh, `512` vrot, `1,798` K; `window_setup` (`g0b` to `g8`, bounded by `gops <= P.GCAP = 575,000` and `len(recs) <= P.KCAP = 679`) <= `256` or, `15,776` add, `15,790` ord, `15,792` br, `580,627` K; `g15` mate check <= `2` H; `stage2` (`g3`..`g7`), `hit_group` (`g1`), and 16-iter walk stride (`g8`..`g8`) <= `12,000` ops per interval — every component strictly within `GR_DEF[1]`.
9. Immediately after `except CapStop: pass`, `run_window()` asserts unconditionally on EVERY halt path (normal completion, skipped window, early collision, or `CapStop` abort): `assert all(s.m.c[i] <= GCAP_WIN[i] for i in range(13))`.

### 4.1 Per-Window Program-Enforced Limits (`GCAP_WIN`) and Total Multi-Window Bounds

With `BW = 9,899,347,519,084,253,151,232` windows (`count_basis: program_enforced_limit`), each category satisfies `m.c[i] <= GCAP_WIN[i]` on every executed window:

- Category `window_xor256` (`old_word_ram_primitive_caps` / `xor256` = `256` gates): per-window limit `365,000,000`; total count `BW * 365,000,000` (`program_enforced_limit`).
- Category `window_and256` (`old_word_ram_primitive_caps` / `and256` = `256` gates): per-window limit `116,000,000`; total count `BW * 116,000,000` (`program_enforced_limit`).
- Category `window_or256` (`old_word_ram_primitive_caps` / `or256` = `256` gates): per-window limit `108,000,000`; total count `BW * 108,000,000` (`program_enforced_limit`).
- Category `window_add256` (`old_word_ram_primitive_caps` / `add-mod-2^256` = `1,274` gates): per-window limit `7,500,000`; total count `BW * 7,500,000` (`program_enforced_limit`).
- Category `window_sub256` (`old_word_ram_primitive_caps` / `subtract-mod-2^256` = `1,274` gates): per-window limit `6,300,000`; total count `BW * 6,300,000` (`program_enforced_limit`).
- Category `window_eq256` (`old_word_ram_primitive_caps` / `equal256` = `511` gates): per-window limit `3,300,000`; total count `BW * 3,300,000` (`program_enforced_limit`).
- Category `window_ne256` (`old_word_ram_primitive_caps` / `not-equal256` = `511` gates): per-window limit `9,100,000`; total count `BW * 9,100,000` (`program_enforced_limit`).
- Category `window_ord256` (`old_word_ram_primitive_caps` / `unsigned-order256` = `1,021` gates): per-window limit `24,500,000`; total count `BW * 24,500,000` (`program_enforced_limit`).
- Category `window_br256` (`old_word_ram_primitive_caps` / `conditional-branch256` = `1,532` gates): per-window limit `33,000,000`; total count `BW * 33,000,000` (`program_enforced_limit`).
- Category `window_vsh256` (`old_word_ram_primitive_caps` / `variable-logical-shift256` = `6,137` gates): per-window limit `2,950,000`; total count `BW * 2,950,000` (`program_enforced_limit`).
- Category `window_vrot256` (`old_word_ram_primitive_caps` / `variable-rotate256` = `6,144` gates): per-window limit `9,300,000`; total count `BW * 9,300,000` (`program_enforced_limit`).
- Category `window_neutral_K` (`neutral_caps` / `K` = `6,375` gates): per-window limit `17,500,000`; total count `BW * 17,500,000` (`program_enforced_limit`).
- Target compressions inside windows (`target_compressions`, `N = 67,133` gates): per-window limit `2,500`; total window count `BW * 2,500` (`program_enforced_limit`).

Sum of per-window `GCAP_WIN` gates: `437,245,782,500` gates (`7,401,787.32 = 2^22.8194` canonical complete-hash equivalents per window).

### 4.2 Outer Loop, Import Setup, and Offline Advice Construction

- Category `outer_loop_neutral_K` (`neutral_caps` / `K` = `6,375` gates, `worst_case`): the outer `while w < BW_ and work < WB_:` loop in `main()` executes at most `10` word-level loop-control/bookkeeping operations per window (`2` comparisons, `2` branches, `2` additions, collision check, `Attack` dispatch -> conservatively charged `10` neutral `K` = `63,750` gates per window, matching `work += A.m.gates() + 63750` in `r39joint_k4.py`), giving `BW * 10`.
- Category `one_time_import_setup_K` (`neutral_caps` / `K` = `6,375` gates, `worst_case`): one-time deterministic import-time rule-table build upper bound `K4_SETUP = _k4c.o + 2^30 = 1,119,848,616` word operations (`7,139,034,927,000` gates), covering `_k4c.o = 46,106,792` counted ops plus `2^30` worst-case allowance for `_k4cls` sort and 18-bit prefix bitmap dedupe, verified and emitted by `experiments/r39joint_k4.py`.
- Offline advice construction (`target_compressions`, `N = 67,133` gates): `2^43 = 8,796,093,022,208` literal 39-step compressions (Section 2.2 construction-and-selection audit, `> 7x` above the `< 2^40` single-tuple search + scoring cost), added directly into `target_compressions`: total `H = BW * 2,500 + 8,796,093,022,208`.
- Zero-gate primitives (`not256`, `fixed-shift256`, `fixed-rotate256`, `one-word-load256`, `one-word-store256`, `move256`): tracked in `m.z[0..5]` and priced at `0` gates under `old_word_ram_primitive_caps`.

## 5. Self-Contained Itemized Memory Audit (`<= 2^20` Bytes, Phase-by-Phase)

Execution proceeds in three strictly sequential phases whose temporary arenas never overlap: **Phase S** (import-time rule-table build `_k4build`, temporary DP/chunk buffers freed before returning), **Phase G** (per-window first-block draw, screen, and bitmask kernel generation `make_kernels_folded`, temporary DAG/allocator buffers freed before `s.tab` allocation), and **Phase W** (distinguished-point walk, stage-2 collision resolution, `k4q` evaluation, and hit verification). Every single walk-phase component is itemized below (exact sum `1,011,289` B; actual spare `37,287` B below `2^20 = 1,048,576` B; import-time assertion `32 * (table_words() + P.QCAP//4 + 1 + 18 * K4_NB) + 356,797 = 1,043,421 <= 2^20`, leaving `5,155` B spare even above the `30,000` B headroom buffer):

| Component | Bytes | Phase(s) | Notes |
| --- | ---: | --- | --- |
| Advice constants (`CV_351`, `M_351`, `MP_351`, `K4_CUBE`, `K4_GOOD`) | `172` | S G W | `160` B SFS pair + `12` B rule masks |
| Walk constants and fixed scalars | `4,096` | G W | SHA-256 `K[0..38]`, shift/mask constants |
| Free-slot stack | `128` | W | Stage-2 free-slot indices |
| Folded walk kernel images (`2` x `710` x `5` B) | `7,100` | G W | Compiled bit-sliced forward/backward kernels |
| Kernel-image envelope reserve (up to `2` x `1,024` recs) | `3,140` | G W | Worst-case compiled kernel envelope |
| Bit-sliced lane array (`256` x `32` B) | `8,192` | G W | 256-lane `LA` words |
| Walk instructions (`4,111` x `36` B) | `147,996` | S G W | Core walk + stage-2 + claw-filter instructions |
| Parked scalars | `192` | W | Stage-2 parked lane scalars |
| Stage-2 queue + scratch (`897` x `32` B) | `28,704` | W | `P.QCAP//4 + 1` |
| Pair records | `1,024` | W | Active stage-2 collision-pair records |
| Register file (`256` x `32` B) | `8,192` | G W | 256-bit word-RAM registers `R[0..255]` |
| Stage-1 save area (`32` x `32` B) | `1,024` | G W | Saved stage-1 registers during stage-2 |
| Distinguished-point walk table (`15,520` x `32` B) | `496,640` | W | `99,328` 40-bit slots (`table_words()`) |
| Timing wheel (`128` x `32` B) | `4,096` | W | Stage-2 launch timing wheel |
| `K4_Q` prefix planes (`280` blocks x `18` x `32` B) | `161,280` | S G W | `-11,520` B vs PR #1809's `300` blocks |
| `K4_Q` precomputed masks `nm` (`280` x `32` B) + `68` group headers / `512` class words | `13,344` | S G W | `8,960` B masks + `4,384` B headers/classes |
| `W17` pass register save area (`104` x `32` B) | `3,328` | W | Live during `k4q` evaluation |
| Hit path transient buffers (`512` x `4` B) | `2,048` | W | Two 39-step compression word arrays |
| Output transient buffers (two 128-B messages + hex) | `1,088` | W | `512` B hex + `576` B raw blocks + record |
| Dedupe table (`1,536` x `8` B) + bitmap (`192` B) + arrival index (`3,076` B) | `15,556` | W | Fixed-size open-addressing table for `<= 944` F9 claws |
| `Attack` state scalars + CV-screen state + `Mach`/`GCAP_WIN`/`GR_DEF` counters | `5,608` | G W | `3,968` B state + `616` B cats + `1,024` B `Mach.c[13]`/`GR_DEF` |
| Module-level resident data (`_K4LV`, `_K4TM`, `_C1617`, misc) | `3,697` | S G W | Constant lookup tables left after import |
| `k4` + `cap()` guard instructions (`2,629` x `36` B) | `94,644` | S G W | Bit-sliced `k4q`, `k4_words`, `k4d`, `cap` code |
| **Phase W exact itemized sum (all live walk + transient buffers)** | **`1,011,289`** | **W** | `987.59 KiB` (`37,287` B below `2^20`) |
| **Phase W + `30,000` B explicit headroom buffer** | **`1,041,289`** | **W** | `1,016.88 KiB` (`7,287` B below `2^20`) |
| **Import-time assertion bound (`356,797` fixed constant)** | **`1,043,421`** | **W** | `1,018.97 KiB <= 1,048,576 = 2^20` (`memory_log2_bytes = 20`) |

Non-overlapping setup/generation phase peaks (strictly below Phase W): **Phase S** holds resident `S G W` code/tables (`421,133` B) + `_k4cls` candidate records (`1,792` x `28` B = `50,176` B) + one 256-lane automaton chunk (`<= 145,000` B) + 18-bit prefix bitmap (`32,768` B) = `<= 649,077` B (`< 634 KiB`), freeing all temporary buffers before Phase G. **Phase G** holds resident `S G W` code/tables (`421,133` B) + `G W` state/registers/lanes/kernels (`37,352` B) + bitmask `allocate()` fixed arrays (`757` recs x `~32` B = `~25,000` B) + generated kernel source (`~23,000` B) + first-block compression scratch (`500` B) = `~507,000` B (`< 496 KiB`), freeing generator buffers before allocating the `496,640` B walk table in Phase W. Random words come from the model randomness oracle (`0` B state).

## 6. Success Probability (`>= 0.39`) and Second-Order Bonferroni Derivation

In our predeclared `n = 512` full `2^26` screened-window panel (`seeds 910000..910511`, `GCAP_WIN` frozen prior to execution, `0` skipped windows; complete audit in Appendix A), `511 / 512` (`99.80%`) windows completed uncapped with exact `k4T = 944` distinct evaluated F9 claws (`f9_raw` min `1326`, mean `1455.71`, max `1652`), while 1 window hit `GCAP_WIN` early (seed `910088` (`k4T=0`, `c[12]=2,499/2,500`); mean retained fraction `0.99805`). We conservatively credit `K4_F9_WIN = 940.0` distinct F9 claws per uncapped window (and `0` claws on any capped window) and set `R_LB = 0.987105`, the exact distribution-free one-sided 99% Clopper-Pearson binomial lower confidence bound on `511 / 512` (`0.98710563`, floored to 6 decimals).

Across `448` real screened F9 claws (`16` claws x `28` windows = `46,421,942,784` exact `F8` evaluations over all `103,620,408` listed entries), the measured mean number of `F8`-passing listed entries per F9 claw is `7,273,698.5` (theory `9/128 * 103,620,408 = 7,285,809.9`, ratio `0.99834`), with 28-window batch standard error `56,357.2`. The one-sided `99.5%` Student-t (`df = 27`, `t = 2.7707`) lower confidence bound is `7,117,550.5`; we use `K4_EN_F9_LB = 7,117,550.0`.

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

### 6.1 Second-Order Bonferroni Divisor (`K4_DIV = 1 - 0.0120 = 0.988`)

Following Proposition 3 of `arXiv:2611.38903` and `76d8a279`, we lower-bound the union collision probability over all key hits in a window via second-order Bonferroni with divisor `1 - delta`:
1. **Same-key mate row-18--19 overlap (`H7-mate-row19` / `H-W3-uniform`):** Exhaustive `2^32` enumeration over all `W18` and all `62` unique mate offsets `d = b3 - a3` (`38` nonzero) of the `id=351` list gives `|P| = 65,536`, `|P - P \ {0}| = 9,427,274`, and `max_d |B_d| = 131,072` (`sum |B_d| = 1,581,216`). Since every key has at most `7` other mates in its `<= 8`-class group, `eps <= 7 * 131,072 / 2^32 = 2.13623e-4`, so `eps / 2 <= 0.0001068`. Empirically, `0 / 483` `F8`-passing mates across `r39-mate-01..14` passed row 19 (`through19 = 0`).
2. **Within-claw equal-`G` co-hit (`H5-group-independence`):** Measured over all `32,415,852` distinct keys across `1,024` independent random `w` (`3.319e10` key-`w` pairs): `N=1` in `255,331,210`, `N=2` in `1,013,223`, `N=3` in `2,988`, `N=4` in `10`, and `N >= 5` in `0` cases (`maxN = 4`). This gives `E[min(N, 4)] = 7.75345e-3`, conservatively priced as `pi_bar / 2 = 0.003900`. Leaving out clusters of size `N >= 5` (`0 / 1,024`) incurs a 99% upper bound `P(N >= 5) <= -ln(0.01) / 1024 = 0.004497`, conservatively priced as `0.004500`.
3. **Cross-claw pair term (`H-cross-claw`):** Across `r39-mate-01..14`, `0 / 58,112` virtual other-claw trials (`arm A`) and `0 / 58,112` random-CV controls (`arm U`) passed row 19 (`xa20 = 0`, `xu20 = 0`), giving one-sided 99% per-key upper bound `8 * 4.605 / 58,112 * (1 + 2.14e-4) = 2^-10.62 <= eps_key = 2^-8`. Even conservatively upper-bounding the expected number of other-claw hits in the same window by all `7,285,810` entries (`E_other <= 943 * 7,285,810 / 2^32 = 1.600`), the cross-claw pair term is at most `0.5 * 1.600 * (2^-8 * 1.000214 + 1 / 7,285,810) = 0.003125` (with actual distinct keys `~2.28M`, it is `0.000978`).
4. **Stop-selection margin:** `+0.000100` (identical to `76d8a279`).

Summing all four conservative bounds yields `delta <= 0.0001068 + 0.003900 + 0.004500 + 0.003125 + 0.000100 = 0.011732 < 0.0120`, validating `K4_DIV = 1 - 0.0120 = 0.988`.

### 6.2 Exact Window Budget (`BW`)

To achieve overall success probability `1 - exp(-lam_eff) >= 0.39` across independent windows under all three conservative lower confidence bounds (`R_LB = 0.987105`, `K4_EN_F9_LB = 7,117,550.0`, and `p_tail = 2^-74.6877`):
- `lam = (-ln(1 - 0.39) + 2^-40) / 0.988 = 0.5002999209...`
- Uncapped windows required: `B_unc = lam / (940.0 * 7,117,550.0 * 2^-32 * 2^-74.6877) = 9,771,695,432,825,661,554,688.0...`
- Executed windows with exact 99% Clopper-Pearson retention `R_LB = 0.987105`: `BW = ceil(B_unc / 0.987105) = 9,899,347,519,084,253,151,232` (exact integer returned by `k4_budget()` in `experiments/r39joint_k4.py`).

## 7. Executable Verification and Heuristic Disclosures

1. **Executable Manifest Suite (`experiments/r39joint_k4.py`, `65,396 / 65,536` bytes, `chmod 0644`, verified `16 / 16` PASS inside official `python:3.12-slim --cpus=1 --memory=128m --memory-swap=128m --read-only --network=none --pids-limit=32` Docker sandbox, max wall `18.47 s < 20.0 s`):**
   - `r39-transplant-claw` (`256` trials, `4.06 s` unloaded / `6.41 s` loaded in Docker): verifies exact `id=351` SFS collision, `68` groups / `512` classes / `280` blocks / `K4_HD = 0`, `verify_advice_construction()`, random-CV transplant identities, and screened `2^21` `GCAP_WIN` windows.
   - `r39k4-window-small` (`256` trials, `8.97 s` unloaded / `16.86 s` loaded in Docker): verifies live `GCAP_WIN` enforcement, tightened mid-window cap halt (`gcap_mid_ok = 1`), planted key hits across all `68` groups, screened draw charges, `2^-7` key dispersion, and real-vs-virtual row-18 parity (via `O(1)`-RAM hoisted `_k4dp`/`_k4dr` and strided `_k4ind`).
   - `r39-mate-01..14` (`256` trials each, `10.74 s` unloaded / `17.13..18.47 s` loaded in Docker): independently verified `1,816` real 39-step collisions across 14 runs (mean `2^-74.5378`, priced conservatively at 99.9% Student-t LCB `p_tail = 2^-74.6877`), `through19 = 0/483`, `xa20 = 0/58,112`, `xu20 = 0/58,112`.
2. **Limitations & Disclosures:** As in `76d8a279`, the full `~2^95.89` search is not executed and no organizer-checked experiment returns a full ordinary-collision message pair (every organizer-checked row tests internal components recorded as `untrusted_participant_observations` without organizer probability inference); `H1-screen`, `H1-ops`, `H2-entries`, `H3-advice-construction`, `H5-group-independence`, `H7-mate-row19`, `H-implicit-distinct-key-dispersion`, `H8-panel-seeds`, and `H-cross-claw` are explicitly declared score-critical model premises in `claim.json`. Every empirical factor entering `BW` is priced at an explicit conservative one-sided LCB (`99%` Clopper-Pearson `R_LB`, `99.5%` Student-t `K4_EN_F9_LB`, and `99.9%` Student-t `p_tail`).

## Appendix A. Predeclared `n = 512` Full `2^26` Window Panel: Verbatim Record and All-Window Audit (Evidence for `H8-panel-seeds`)

- **Predeclaration record (`PREDECLARE_PANEL_512.txt`, written before any seed in `910000..910511` executed; worker hostnames redacted):** `PREDECLARATION: 512-window full 2^26 panel for id=351 hardened GCAP_WIN` | `Timestamp: 2026-12-03T06:51:49Z` | `Program: r39joint_k4.py sha256=06959be62ed4a0eb74db42853fe0784aaf1a32f38a475d22edcebd5ff87da6c1` | `Seed range (contiguous, fixed before any run): 910000..910511 (512 independent screened 2^26 windows)` | `Split: worker-A (910000..910239, 240 wins, 4 nice-19 workers), worker-B (910240..910383, 144 wins, 3 nice-19 workers), worker-C (910384..910511, 128 wins, 2 nice-19 workers).` | `Metric: uncapped completion rate (cap==0 & not skip & k4T==944), min(D_i, 944), max per-category m.c[0..12] / GCAP_WIN.`
- **Program & data hashes:** Executed panel binary `r39joint_k4.py` `sha256 = 06959be62ed4a0eb74db42853fe0784aaf1a32f38a475d22edcebd5ff87da6c1`; shipped `r39joint_k4.py` `sha256 = 6e8bff03380bd9f7d8884b5e484eceaad73a76e7bc53e900d6eac210f0bc34c8` differs from `06959be6...` ONLY in the post-panel pricing literals (`R_LB = 0.987105`, `p_tail = 2^-74.6877`) inside `k4_budget()`, leaving `Attack`, `GCAP_WIN`, `GR_DEF`, `window_setup`, `k4q`, and all 16 manifest experiments byte-identical. Merged 512-row output `panel512_merged.jsonl` `sha256 = 3b9a2dda51adbce919ee083cc2001ef33b51b739c4d9a1f6381465c57b630d9b`.
- **Complete all-window accounting (no window dropped, trimmed, or retuned):** All `512 / 512` contiguous seeds `910000..910511` are present (`0` missing, `0` skipped); `GCAP_WIN` was never modified after predeclaration. `511 / 512` (`99.805%`) completed uncapped at exact `k4T = 944` (`f9_raw` min `1326`, mean `1455.71`, max `1652`); 1 window hit `GCAP_WIN` early (seed `910088` (`k4T=0`, `c[12]=2,499/2,500`), credited `0` claws). Uncapped window gates: min `382.17B`, mean `387.78B` (`2^22.6462` comp-eq), max `396.85B`, SD `2.00B` vs `GCAP_WIN` ceiling `437.25B`. Every one of the `~715M` live `cap()` reservation assertions passed.
- **Per-category maxima across all `512` predeclared windows (`m.c[0..12]` vs `GCAP_WIN`):** `c[0]=345,026,126/365,000,000 (94.53%)`; `c[1]=115,864,995/116,000,000 (99.88%)`; `c[2]=105,862,085/108,000,000 (98.02%)`; `c[3]=6,986,743/7,500,000 (93.16%)`; `c[4]=5,848,597/6,300,000 (92.83%)`; `c[5]=2,980,788/3,300,000 (90.33%)`; `c[6]=8,466,493/9,100,000 (93.04%)`; `c[7]=22,406,842/24,500,000 (91.46%)`; `c[8]=30,287,693/33,000,000 (91.78%)`; `c[9]=2,727,227/2,950,000 (92.45%)`; `c[10]=8,671,500/9,300,000 (93.24%)`; `c[11]=15,324,839/17,500,000 (87.57%)`; `c[12]=2,499/2,500 (99.96%)`.
- **Organizer-executed consistency checks & sensitivity:** Organizer-executed `r39k4-window-small` (`256` trials) and `r39-transplant-claw` (trials `2..3`) run the identical `Attack`/`k4_scr`/`GCAP_WIN` code path at `2^21` window scale with zero cap failures and verify exact `GCAP_WIN` enforcement, `screen_ok = 1`, `real_vs_virt` row-18 parity, and planted key hits across all `68` groups; independently, `K4_EN_F9_LB = 7,117,550.0` is priced `2.31%` below the exact algebraic `9/128 * 103,620,408 = 7,285,810` density (`ratio = 0.99834` measured) and `R_LB = 0.987105` is the distribution-free `99%` Clopper-Pearson LCB of `511/512` (crediting `0` claws to capped windows). Sensitivity: `BW` scales inversely with `R_LB * K4_F9_WIN * K4_EN_F9_LB`, so a `10%` effective yield shortfall would add only `+0.15` bits and even a `2x` shortfall would add `+1.00` bit (`96.89`, still `2.18` bits below `#1` `99.0725`).
- **Exact scope and limits of this audit record (matching `76d8a279` Appendix G):** The predeclaration record, frozen binary hash, contiguous seed range, 512/512 complete-reporting accounting, and organizer `2^21` consistency checks establish reproducibility and complete reporting without post-hoc `GCAP_WIN` retuning; they do NOT by themselves constitute an organizer-executed proof of unbiasedness at `2^26`. Organizer runs execute `2^21` windows with no holdout nonce and record participant counters as `untrusted_participant_observations`. That these predeclared public-seed panels (`512` `2^26` windows for `R_LB`/`K4_F9_WIN`, `448` screened F9 claws for `K4_EN_F9_LB`) represent the production window law without material selection bias is therefore explicitly declared as the MODEL premise `H8-panel-seeds`, not claimed as proved.
