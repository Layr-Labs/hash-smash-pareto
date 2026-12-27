# BLAKE3 `r=3` `REF_c2` Self-Contained AST-Counted Collision Attack (`k=220`, `u=36`, `mem_log2=22`)

- **Status:** Submission-ready (`submission_state="ready"`). Two-stage disjoint real-IV validation: **Stage A** (`32` real-IV `cv[5]==0x99a9704a` Block-0s, `31/32` SAT, `1` TO@600s `idx=14` at `600.10s`, max SAT confl `1,484,156`) froze `B3_CAP_* = ceil(1.25 * max)` (`B3_CAP_WR_AB8 = 4096`, structurally bounded by `G4_CAP=4096` at `finalize_gates_and_csr`) and `B3_MAX_CONFLICTS = 1800000`; **Stage B** (`32` completely disjoint real-IV `cv[5]==0x99a9704a` Block-0s, `0` overlap in `b0` or `cv1`) executed the frozen-cap binary directly (`B3_CAP_*` enforced live, every abort/ovf/`res!=1`/TO@600s counted as non-SAT), yielding **`28/32`** verified `512/512`-bit SAT (`CP99.9 = 0.609542`, `0` cap aborts, `1` `MAX_CONFLICTS` stop, `3` TO@600s, `0` ovf, `0` UNSAT; max observed bank ratio `0.9637`).
- **Target:** `blake3-r3-prefix-v1` (ordinary collision, unkeyed standard IV, rounds `0..2`, 2-block `128`-byte messages, `flags=1 -> flags=10`, full `256`-bit root digest).
- **Trail spec (`REF_c2`):** `(ka=0x1dd0, kb=0x2210, rx=0x2230)`, tag `(0x5d426903, 0x69420003)`, `cv[5]=0x99a9704a`, mask `k220_c0_c2b8_11` (`0x00000000`, `0xffffffff`, `0xfffff0ff`, `0xffffffff`, `0xffffffff`, `0xffffffff`, `0xffffffff`, `0xffffffff`).
- **Online execution & Phase-0 inclusion:** One startup `independent_uniform_random256()` call (outside all loops, billed `521 g`). Phase 0 (`phase0_find_b0`) steps a 128-bit sequential counter `(b0[0], b0[1], b0[12], b0[13])` capped globally at `B3_MAX_B0=266401180368549508547` calling AST-counted `blake3_r3_compress` (`57,566 g/call`, `59,589 g/iter`; total Phase-0 `~1.59e+25 g` = `2^83.71 g`, **already included** in the `int*`, `dc_*`, `cf_mux_sel_1b`, and `local_arr_*` totals below). Phase 1 executes at most `T=61412235936` hits x `S=1` charged `flags=2` `phase_seed` runs (`cv1_masked[U]=0` information barrier, `B3_MAX_CONFLICTS=1800000`, hard per-trial caps `B3_CAP_*` binding near `~1.8M` conflicts, `p_sat_lcb=0.609542`, `p_target=0.42`, IID ref tail `2^-4386095.5`).
- **Exhibited offline preprocessing driver (Appendix B `preproc_refc2_k220.c`, `6,064 B`, `143` lines, SHA-256 `d8ae5d19dff6acf2955b830b50f41d87b98e1c1792786a5c3748600a46ae4ddb`, `preprocessing_log2=52`):** Freestanding ISO C99, integer-only, zero libc/FP/varshift/mul/div/manual ticks, `#include`s Appendix A verbatim, passes all 6 freestanding `-Werror` builds (`nm -u = independent_uniform_random256` only, `0` SSE under `-mno-sse -mno-sse2`, `-std=c99 -O2 -Wall -Wextra` RAM `3,397,136 B`, `-std=c99 -Os -mno-sse -mno-sse2 -Wall -Wextra` RAM `3,359,844 B`, all 40/40 static arrays 32B-aligned; extra banks: `g_pp_b0` (`ab=8`, `0x20e0`, `8192 B`), `g_pp_cv` (`ab=7`, `0x10e0`, `4096 B`), `g_pp_dh` (`ab=6`, `0x40e0`, `2048 B`), `g_pp_mx` (`ab=6`, `0x08e0`, `2048 B`), `g_pp_oc` (`ab=6`, `0x00e0`, `2048 B`)). Every preprocessing charge is **AST-counted directly from Appendix B + Appendix A directly inside published `caps-v7` `categories` rows (`pp_mem_*`, `mem_*`, `int*`, `subword_*`, `offline_preprocessing_diff_search`) plus `dc_branch_sel_1b`, `dc_state_phi_sel32`, `cf_mux_sel_1b`, and `local_arr_*` — **`direct_gate_components: []`, zero bespoke direct constants!**)**, totaling **`87708779814361787323` g** (`log2(pre_g/D_3) = 51.940, rounded up to `52`, `ΔTM = +3.19e-09 b`; exact breakdown in Sec 3.1). Actual Stage-A/B GPU mining executed `221,190,815,744` 3R compressions (holdout, seed `0x694299a900000000`) plus `~137.4B` expected (calib, seed `0x426999a900000000`), total `~358.6B << 2^40` (`>3x` headroom); Stage-A `idx=14` TO@`600.10s` max bank rate/s x `600.1s` is `<= 0.472` of `3x` frozen caps (`rd_6`) and `<= 0.443` on Stage-B.
- **Advice (`nonuniform_advice_log2_bytes=9`):** The `18` `B3_CAP_*` constants are **both** deterministically produced by `preproc_stage_a_calib_and_select_caps()` (charged above) **and** conservatively counted inside the advice budget (18 x B3_CAP_* (uint64_t): `144 B`; B3_MAX_CONFLICTS (uint32_t): `4 B`; B3_MAX_SEEDS (uint32_t): `4 B`; B3_PM0..B3_PM7 (8 x uint32_t): `32 B`; B3_CV5_STAR (uint32_t): `4 B`; B3_TAG_M2, B3_TAG_M3 (2 x uint32_t): `8 B`; B3_KA, B3_KB, B3_RX (3 x uint16_t): `6 B`; 21 CDCL heuristic macros (9x1B+1+2+4x2+2x4+2+2x1): `32 B`; Derived: B3_MAX_TRIALS (16B) + B3_MAX_B0 (16B) + B3_PIN_BITS (4B): `36 B`): **`270 B <= 512 B = 2^9 B`** (`234 B <= 256 B` excluding `36 B` derived constants).
- **Online accounting (`collision-gates-v3` / `hashsmash-gate-ledger-v3`, `caps-v7`, `D_3=20308`):** Zero manual tick counters! Every integer/control/memory operation is counted directly from the `pycparser` AST of Appendix A (`136,431 B`, SHA-256 `c59462d8f47c7d064b8087ab916fb2931ef3ce52d827c55802b3aa001b8366c0`, finalized `B3_MAX_TRIALS_LO=61412235936ULL` matching holdout `CP99.9(28,32)=0.609542`; diff vs template touches ONLY `BEGIN_TUNABLE_PARAMS`, so the inherited top-line template comment `0 advice, 0 preprocessing` is superseded by `preprocessing_log2=52` and `nonuniform_advice_log2_bytes=9` in `claim.json` and `gate-ledger.json`): `n_funcs=191`, `var_shifts=0`, `mul_div=0`, `raw_arr_refs=0`, `fp_nodes=0`, `rng_calls=1`. Appendix A memory (ALL `SHF_ALLOC` sections incl. `.text.unlikely`, excl. `.eh_frame`): `-std=c99 -O2 -Wall -Wextra` `alloc=3,371,538 B`, `stack_ub=2,120 B`, `total=3,373,658 B` (`820,646 B` spare `< 4 MiB`); `-std=c99 -Os -mno-sse -mno-sse2 -Wall -Wextra` `total=3,338,652 B` (`855,652 B` spare). All 6 freestanding `-Werror` configs pass for both Appendix A and Appendix B.
- **Score:** `absolute_gate_work_bound = 39067846277559861448798458115`, `time_log2 = 80.670207837300`, `memory_log2_bytes = 22` (`+2.0 b` TM penalty), `normalized_time_memory_log2 = 82.670207837300`, `target_compressions = 266401181652297844390` (literal `blake3_r3_compress` calls, kept alongside AST ops as conservative overcharge; `+6394693964381757456737560` g).

## 1. ELF 32-Byte Symbol Alignment Proof (`readelf -s` / `readelf -S`, `.bss sh_addralign = 32`)
Every static array declaration carries `__attribute__((aligned(32)))` (`B3_A32` in Appendix A, `PA32` in Appendix B), verified directly on both compiled `-O2` objects (35/35 Appendix A arrays and 40/40 Appendix B arrays satisfy `st_value % 32 == 0` and exact power-of-2 byte size `32 * 2^ab`; aligned sub-word extract/masked-RMW bounds circuits derived explicitly in Section 1.1 and charged in published `caps-v7` `integer_caps_by_width` rows: `893 g/read`, `1,405 g/write`).
| Array | `ab` | Elem | ELF Offset | `addr % 32` | Bytes |
|---|---:|---|---:|---:|---:|
| `g_best_phase` | `6` | `uint32_t` | `0x00323240` | `0` | `2048` |
| `g_best_valid` | `6` | `uint32_t` | `0x00322a40` | `0` | `2048` |
| `g_msg_cv_lit` | `6` | `uint16_t` | `0x00322240` | `0` | `2048` |
| `g_phase` | `6` | `uint32_t` | `0x00323a40` | `0` | `2048` |
| `g_seen` | `6` | `uint32_t` | `0x00324240` | `0` | `2048` |
| `g_assign` | `7` | `uint32_t` | `0x00321240` | `0` | `4096` |
| `g_l_whead_b16` | `7` | `uint32_t` | `0x0031e240` | `0` | `4096` |
| `g_rkind` | `7` | `uint32_t` | `0x0031f240` | `0` | `4096` |
| `g_trail_lim` | `7` | `uint16_t` | `0x00320240` | `0` | `4096` |
| `g_g4` | `8` | `uint16_t` | `0x0031c240` | `0` | `8192` |
| `g_g3` | `9` | `uint16_t` | `0x00318240` | `0` | `16384` |
| `g_l_wnext_b16` | `9` | `uint32_t` | `0x00310240` | `0` | `16384` |
| `g_learnt_tmp` | `9` | `uint16_t` | `0x00314240` | `0` | `16384` |
| `g_act` | `10` | `uint16_t` | `0x002e8240` | `0` | `32768` |
| `g_g0` | `10` | `uint16_t` | `0x002d0240` | `0` | `32768` |
| `g_g1` | `10` | `uint16_t` | `0x002c8240` | `0` | `32768` |
| `g_g2` | `10` | `uint16_t` | `0x002c0240` | `0` | `32768` |
| `g_heap` | `10` | `uint16_t` | `0x002e0240` | `0` | `32768` |
| `g_hpos` | `10` | `uint16_t` | `0x002d8240` | `0` | `32768` |
| `g_level` | `10` | `uint16_t` | `0x00308240` | `0` | `32768` |
| `g_reason` | `10` | `uint16_t` | `0x00300240` | `0` | `32768` |
| `g_tpos` | `10` | `uint16_t` | `0x002f8240` | `0` | `32768` |
| `g_trail` | `10` | `uint16_t` | `0x002f0240` | `0` | `32768` |
| `g_vg_head` | `10` | `uint16_t` | `0x002b8240` | `0` | `32768` |
| `g_vg_list_hi` | `10` | `uint16_t` | `0x002b0240` | `0` | `32768` |
| `g_l_meta` | `11` | `uint8_t` | `0x00280240` | `0` | `65536` |
| `g_l_whead_lo` | `11` | `uint16_t` | `0x002a0240` | `0` | `65536` |
| `g_vg_list_lo` | `11` | `uint16_t` | `0x00290240` | `0` | `65536` |
| `g_l_off_hi` | `12` | `uint32_t` | `0x00240240` | `0` | `131072` |
| `g_l_off_lo` | `12` | `uint32_t` | `0x00260240` | `0` | `131072` |
| `g_l_wnext_hi` | `12` | `uint16_t` | `0x00200240` | `0` | `131072` |
| `g_l_wnext_lo` | `12` | `uint16_t` | `0x00220240` | `0` | `131072` |
| `g_glue_pool` | `14` | `uint16_t` | `0x00180240` | `0` | `524288` |
| `g_l_pool_b` | `14` | `uint16_t` | `0x00100240` | `0` | `524288` |
| `g_l_pool` | `15` | `uint16_t` | `0x00000240` | `0` | `1048576` |

### 1.1 Explicit Aligned Subword Extract & Masked-RMW Gate Circuit Derivation (`caps-v7`)
Every static array in Appendix A (`35/35`) and Appendix B (`40/40`) is `__attribute__((aligned(32)))`, power-of-2 byte length `32 * 2^ab` (`2^ab` aligned `256`-bit words), and accessed strictly via typed element indexing `ARR[idx]` (zero byte-casts, zero unaligned accesses, zero straddling across `256`-bit boundaries). Element width is `w in {8, 16, 32, 64}` (`L = 256 / w in {32, 16, 8, 4}` lanes per word): `uint8_t` (`g_l_meta`), `uint16_t` (`23` Appendix A arrays), `uint32_t` (`11` Appendix A arrays + `g_pp_dh`, `g_pp_b0`, `g_pp_cv`), `uint64_t` (`g_pp_mx`, `g_pp_oc`). In `caps-v7`, fixed shifts, bit slices, and zero-extensions are `0 g` wire wiring, and `select[w] = 3w = w * select[1]` (`select[1]=3, select[8]=24, select[16]=48, select[32]=96, select[64]=192`). The `256`-bit word read/write itself is charged in `mem_rd_ab*_w256` / `mem_wr_ab*_w256` (`pp_mem_*` for `g_pp_*`). Wrapper scalar guards (`g_trial_abort`, `CTR == 0u`, `i >= CAP`, `i & (CAP - 1)`) are already counted in the AST `int*` rows; the bounds check below is additionally charged conservatively on every access:
- **Aligned subword read (`N_rd_only` reads, `893 g/read` worst-case):**
  1. `word_addr = idx >> (5 - log2(w/8))`, selector bits `s_0..s_{log2(L)-1} = idx[0..log2(L)-1]`: `0 g` wire wiring (array base is `0` within its `2^ab`-word bank).
  2. Bounds check: `in_bounds = (idx < N)` (`N = 2^ab * L <= 2^19 < 2^32`) -> **`1 x int32.unsigned_compare = 125 g`** (`subword_rd_bounds_cmp`).
  3. Balanced `L`-way binary mux tree selecting the `w`-bit lane from `W = (lane_0, ..., lane_{L-1})`, plus OOB zero-select `out = select(in_bounds, val, 0)` (zero-extended by `0 g` wiring):
     - `w=8` (`L=32`): `16+8+4+2+1 = 31` `int8.select` + `1` OOB `int8.select` = `32 x 24 g = 768 g` = **`256 x int1.select`**;
     - `w=16` (`L=16`): `(15+1) x int16.select = 16 x 48 g = 768 g` = **`256 x int1.select`**;
     - `w=32` (`L=8`): `(7+1) x int32.select = 8 x 96 g = 768 g` = **`256 x int1.select`**;
     - `w=64` (`L=4`): `(3+1) x int64.select = 4 x 192 g = 768 g` = **`256 x int1.select`**.
     Charged as **`256 x int1.select = 768 g`** (`subword_rd_mux_1b`). Total: **`125 + 768 = 893 g/read`** for all `w in {8,16,32,64}`.
- **Aligned subword masked-RMW write (`N_wr` writes; `W_old` read is already in `mem_rd_ab*_w256`/`pp_mem_rd_ab*_w256`, `W_new` write in `mem_wr_ab*_w256`/`pp_mem_wr_ab*_w256`; `1,405 g/write` worst-case):**
  1. `word_addr = idx >> (5 - log2(w/8))`, `lane_idx = idx[0..log2(L)-1]`: `0 g` wire wiring. OOB leaves `W_new == W_old` (semantic no-op).
  2. Bounds check: `in_bounds = (idx < N)` -> **`1 x int32.unsigned_compare = 125 g`** (`subword_rmw_bounds_cmp`).
  3. For every lane `j = 0..L-1` (worst-case `w=8, L=32`, strictly bounding `L=16, 8, 4`):
     - One-hot match `eq_j = (lane_idx == j)` (`log2(L) <= 5 <= 8` bits) -> **`32 x int8.equal = 480 g`** (`subword_rmw_lane_eq`; `w=16: 240 g`, `w=32: 120 g`, `w=64: 60 g`);
     - Gated lane enable `en_j = in_bounds & eq_j` -> **`32 x int1.and = 32 g`** (`subword_rmw_lane_en`; `w=16: 16 g`, `w=32: 8 g`, `w=64: 4 g`);
     - Conditional lane update `lane_new_j[b] = en_j ? val[b] : lane_old_j[b]` (`L*w = 256` bits total; `val` fanned out by `0 g` wiring) -> **`256 x int1.select = 768 g`** (`subword_rmw_mux_1b`; `32x24 = 16x48 = 8x96 = 4x192 = 768 g`).
  4. Concatenate `W_new = (lane_new_0, ..., lane_new_{L-1})`: `0 g` wiring. Total worst-case: **`125 + 480 + 32 + 768 = 1,405 g/write`** (`w=16: 1,149 g`, `w=32: 1,021 g`, `w=64: 957 g`).
- **Exact coupling:** `N_rd_only = 6960212815090005284544 (online) + 32*340007787162 (Stage-A) + 32*113335929054 (Stage-B) + 1109 (g_pp_*) = 6960212829597004204565`; `N_wr = 1574053886084750781216 (online) + 32*76892838751 (Stage-A) + 32*25630948981 (Stage-B) + 2724 (g_pp_*) = 1574053889365511991364`; `sum(mem_rd_ab*) + sum(pp_mem_rd_ab*) = 8534266718962516195929 == N_rd_only + N_wr`.

## 2. ELF Section Sizes (All `SHF_ALLOC` Sections, incl. `.text.unlikely`) & Complete `.su` Stack Table
- **AppA `-std=c99 -O2 -Wall -Wextra -Werror`:** `text=75,407`, `text.unlikely=3`, `bss=3,295,808`, `rodata=176`, `alloc=3,371,538`, `max_su=704`, `top10+64=2120`, `total=3,373,658` (`spare=820,646`).
- **AppA `-O2 -mno-sse -mno-sse2 -Werror`:** `text=75,889`, `alloc=3,371,956`, `total=3,374,316`, `sse_refs=0`.
- **AppA `-Os -Werror`:** `text=40,866`, `alloc=3,336,882`, `total=3,339,002`.
- **AppA `-std=c99 -Os -mno-sse -mno-sse2 -Wall -Wextra -Werror`:** `text=40,532`, `alloc=3,336,580`, `total=3,338,652`, `sse_refs=0`.
- **AppB `-std=c99 -O2 -Wall -Wextra -Werror`:** `text=79,857`, `bss=3,314,420`, `alloc=3,394,600`, `max_su=656`, `total=3,397,136` (`vs=0, md=0, dr=0, 40/40 aligned`).
- **AppB `-std=c99 -Os -mno-sse -mno-sse2 -Wall -Wextra -Werror`:** `text=42,664`, `alloc=3,357,324`, `total=3,359,844`, `sse_refs=0` (`vs=0, md=0, dr=0`).
| Function | Stack (B) | Kind |
|---|---:|---|
| `rd_g_msg_cv_lit` | `8` | `static` |
| `wr_g_msg_cv_lit` | `8` | `static` |
| `rd_g_g4` | `8` | `static` |
| `rd_g_g3` | `8` | `static` |
| `rd_g_learnt_tmp` | `8` | `static` |
| `wr_g_learnt_tmp` | `8` | `static` |
| `rd_g_level` | `8` | `static` |
| `rd_g_act` | `8` | `static` |
| `wr_g_act` | `8` | `static` |
| `rd_g_heap` | `8` | `static` |
| `wr_g_heap` | `8` | `static` |
| `rd_g_hpos` | `8` | `static` |
| `wr_g_hpos` | `8` | `static` |
| `rd_g_g0` | `8` | `static` |
| `rd_g_g1` | `8` | `static` |
| `rd_g_g2` | `8` | `static` |
| `rd_g_l_meta` | `8` | `static` |
| `wr_g_l_meta` | `8` | `static` |
| `rd_g_l_pool_b` | `8` | `static` |
| `wr_g_l_pool_b` | `8` | `static` |
| `rd_g_l_pool` | `8` | `static` |
| `wr_g_l_pool` | `8` | `static` |
| `shr_amt32` | `8` | `static` |
| `glue_bucket` | `8` | `static` |
| `log1p_q6` | `8` | `static` |
| `rd_loff` | `8` | `static` |
| `wr_loff` | `8` | `static` |
| `csr_count_if_new` | `8` | `static` |
| `csr_fill_if_new` | `8` | `static` |
| `v_zero` | `8` | `static` |
| `v_const` | `8` | `static` |
| `v_copy` | `24` | `static` |
| `permute_vec16` | `24` | `static` |
| `gate_kind_at` | `8` | `static` |
| `uf_find` | `16` | `static` |
| `uf_eq.part.0` | `24` | `static` |
| `uf_eq` | `8` | `static` |
| `get_assign` | `8` | `static` |
| `get_seen` | `8` | `static` |
| `lit_val` | `8` | `static` |
| `ant_before.constprop` | `8` | `static` |
| `match_cl4` | `24` | `static` |
| `match_cl3` | `16` | `static` |
| `match_cl2` | `8` | `static` |
| `set_seen` | `8` | `static` |
| `rd_whead` | `8` | `static` |
| `get_reason` | `8` | `static` |
| `set_assign` | `16` | `static` |
| `solver_clear_mutable` | `32` | `static` |
| `wr_pool_lit` | `8` | `static` |
| `force_step_xor` | `64` | `static` |
| `force_step_eq` | `56` | `static` |
| `set_reason` | `40` | `static` |
| `heap_sift_down` | `56` | `static` |
| `rd_pool_lit` | `8` | `static` |
| `shrink_check_ant` | `8` | `static` |
| `min_push_ant` | `8` | `static` |
| `enqueue_lit` | `48` | `static` |
| `prop_cl3_l` | `8` | `static` |
| `prop_cl4_l` | `16` | `static` |
| `heap_sift_up` | `56` | `static` |
| `bump_var` | `40` | `static` |
| `analyze_lit` | `48` | `static` |
| `blake3_r3_compress.constprop` | `232` | `static` |
| `backtrack_to` | `64` | `static` |
| `expand_gate_reason` | `80` | `static` |
| `c_mod_diff_known_xor` | `48` | `static` |
| `extract_word_from_table` | `56` | `static` |
| `b_emit_gate` | `24` | `static` |
| `b_and2` | `24` | `static` |
| `b_new_var` | `8` | `static` |
| `b_xor2` | `24` | `static` |
| `v_xor` | `56` | `static` |
| `dual_xor_ror` | `64` | `static` |
| `b_fa` | `48` | `static` |
| `v_add_c.constprop` | `88` | `static` |
| `g_single_sync` | `80` | `static` |
| `g_single_sync_partial` | `72` | `static` |
| `attach_lwatch` | `56` | `static` |
| `prop_gate` | `168` | `dynamic,bounded` |
| `bcp_propagate` | `80` | `static` |
| `reduce_learnts` | `136` | `static` |
| `shrink_learnt` | `128` | `static` |
| `dual_add_diff` | `160` | `static` |
| `g_dual` | `160` | `dynamic,bounded` |
| `build_kpin_instance` | `200` | `dynamic,bounded` |
| `run_blake3_r3_kpin_attack` | `704` | `static` |

### 2.1 Control Decode, Branch Predicate & Scalar Phi-Mux (`dc_branch_sel_1b`, `dc_state_phi_sel32`)
1. Every `If`, `For` entry/backedge, and `While` entry/backedge in Appendix A/B (`0` `do-while`/`switch`/`goto`) emits one `_dc` event. Branch conditions are already counted in `int*` rows.
2. `dc_branch_sel_1b` (`int1.select = 3 g`): latches 1-bit active-path/loop-continue predicate `p_taken = select(cond, 1, 0)` (note `preproc_diff_scan` `2^48` loop's `4` `_dc`/iter are already billed at `154 g >= 3 g` in `offline_preprocessing_diff_search`).
3. `dc_state_phi_sel32` (`int32.select = 96 g`): selects every `<=32b` scalar or const-indexed local-array element conditionally written inside an `If` join point (`2x` for `64b`; e.g., `b0[1],b0[12],b0[13]` in `phase0_find_b0`, `48` `g_out_*` on final `1x` check); `break`/`continue`/`return` update only `p_taken`.
4. Dynamic-index local/param array writes are separately billed in Sec 2.3 (`local_arr_*`); static-bank RMW writes in Sec 1.1 (`subword_rmw_*`).
|Block/Term|Rule|dc/c|phi/c|mult_on|dc_on|phi_on|
|---|---|---:|---:|---:|---:|---:|
|rd6:red_learnts:for@1644|T*(rd6+1)|7|14|555230881994591742720|3886616173962142199040|7773232347924284398080|
|rd6_grd|T*(rd6+64)|1|1|555230885863562606688|555230885863562606688|555230885863562606688|
|wr6:cdcl_solve:for@2807|T*(wr6+1)|3|2|95036546918079385344|285109640754238156032|190073093836158770688|
|wr6_grd|T*(wr6+64)|1|1|95036550787050249312|95036550787050249312|95036550787050249312|
|rd7:snap_tphase:for@2687|T*(rd7+1)|82|96|1858509382186881681984|152397769339324297922688|178416900689940641470464|
|rd7_grd|T*(rd7+64)|1|1|1858509386055852545952|1858509386055852545952|1858509386055852545952|
|wr7:clear_mut:for@796|T*(wr7+1)|1|0|298514171108850434976|298514171108850434976|0|
|wr7_grd|T*(wr7+64)|1|1|298514174977821298944|298514174977821298944|298514174977821298944|
|rd8_grd|T*(rd8+64)|1|1|77921765868924642144|77921765868924642144|77921765868924642144|
|wr8_grd|T*(wr8+64)|1|1|255474901493760|255474901493760|255474901493760|
|rd9:bcp_prop:while@1961|T*(rd9+1)|30|18|762129526435868094528|22863885793076042835840|13718331475845625701504|
|rd9_grd|T*(rd9+64)|1|1|762129530304838958496|762129530304838958496|762129530304838958496|
|wr9:shrink_learnt:for@2333|T*(wr9+1)|8|1|275044260217450055520|2200354081739600444160|275044260217450055520|
|wr9_grd|T*(wr9+64)|1|1|275044264086420919488|275044264086420919488|275044264086420919488|
|rd10:exp_greason:entry/prop_gate:entry|T*(rd10+1)|673|183|1579896678391713451680|1063270464557623152980640|289121092145683561657440|
|rd10_grd|T*(rd10+64)|1|1|1579896682260684315648|1579896682260684315648|1579896682260684315648|
|wr10:b_emit_gate:entry|T*(wr10+1)|2|2|324989141086755773376|649978282173511546752|649978282173511546752|
|wr10_grd|T*(wr10+64)|1|1|324989144955726637344|324989144955726637344|324989144955726637344|
|rd11_grd|T*(rd11+64)|1|1|254771192070036810048|254771192070036810048|254771192070036810048|
|wr11:clear_mut:for@812|T*(wr11+1)|1|0|118670523422745641856|118670523422745641856|0|
|wr11_grd|T*(wr11+64)|1|1|118670527291716505824|118670527291716505824|118670527291716505824|
|rd12:red_learnts:for@1537|T*(rd12+1)|55|44|804738003463506226656|44260590190492842466080|35408472152394273972864|
|rd12_grd|T*(rd12+64)|1|1|804738007332477090624|804738007332477090624|804738007332477090624|
|wr12:red_learnts:for@1515|T*(wr12+1)|1|0|127834496143060909344|127834496143060909344|0|
|wr12_grd|T*(wr12+64)|1|1|127834500012031773312|127834500012031773312|127834500012031773312|
|rd14_grd|T*(rd14+64)|1|1|628295532936116746944|628295532936116746944|628295532936116746944|
|wr14:red_learnts:for@1755|T*(wr14+1)|1|0|204316341782678054496|204316341782678054496|0|
|wr14_grd|T*(wr14+64)|1|1|204316345651648918464|204316345651648918464|204316345651648918464|
|rd15:bcp_prop:for@1997/finalize_csr:for@1090|T*(rd15+1)|13|7|438719863901988603168|5703358230725851841184|3071039047313920222176|
|rd15_grd|T*(rd15+64)|1|1|438719867770959467136|438719867770959467136|438719867770959467136|
|wr15:uf_eq:entry/b_new_var:entry|T*(wr15+1)|4|2|129648154351910019936|518592617407640079744|259296308703820039872|
|wr15_grd|T*(wr15+64)|1|1|129648158220880883904|129648158220880883904|129648158220880883904|
|ab6c:an_confl:for@2483|T*(r6+C+1)|42|30|555341424019276542720|23324339808809614794240|16660242720578296281600|
|confl_blk(11)|T*(C+1)|184|81|110542086097035936|20339743841854612224|8953908973859910816|
|dec_confl(4)|T*(2C+r10+2)|44|110|1580117762502495287616|69525181550109792655104|173812953875274481637760|
|once+unwind+b3x2|T|19424576|2380694|61412235936|1192906644268763136|146203741619419584|
|outer+inner_seed|T|190|63|61412235936|11668324827840|3868970863968|
|phase0+b3|B0_CAP|100|63|266401180368549508547|26640118036854950854700|16783274363218619038461|
|final_chk+b3x3|1|315|261|1|315|261|
|AppA_online_sum|sum|-|-|-|1424831493269587113884423|744683297651610746851842|
|32xStageA|32*aa|-|-|32|2185646389630592|1137842990419552|
|32xStageB|32*ab|-|-|32|728553900149376|379285990661792|
|B:blake3_r3_compress(b0)|AppB|93|51|1099511627776|102254581383168|56075093016576|
|B:preproc_mine_b0:iter|AppB|5|7|1099511627776|5497558138880|7696581394432|
|B:preproc_mine_b0:hit|AppB|26|0|80|2080|0|
|B:pp_run_one|AppB|24|0|64|1536|0|
|B:blake3_r3_compress(run1)|AppB|93|51|64|5952|3264|
|B:um|AppB|1|0|576|576|0|
|B:stage_a:init|AppB|20|1|1|20|1|
|B:stage_a:loop|AppB|2|1|32|64|32|
|B:stage_a:select|AppB|19|0|1|19|0|
|B:stage_b:init|AppB|1|1|1|1|1|
|B:stage_b:loop|AppB|2|1|32|64|32|
|**TOTAL**|-|-|-|-|**1424831496291539543196751**|**744683299232511402347524**|
Static control census (`fn:if/for/while/ret`, all other funcs `0/0/0/ret`): add_learnt:10/1/1/7 analyze_conflict:45/11/1/17 analyze_lit:6/0/0/4 ant_before:1/0/0/2 b_and2:5/0/0/6 b_emit_gate:2/0/0/2 b_fa:12/0/0/12 b_new_var:1/0/0/2 b_xor2:6/0/0/7 backtrack_to:1/0/1/0 bcp_propagate:15/2/3/7 blake3_r3_compress:1/5/0/0 build_kpin_instance:2/6/0/1 bump_var:7/1/0/1 c_mod_diff_known_xor:3/1/0/2 cdcl_solve:47/3/2/13 clear_target_phase:0/1/0/0 csr_count_if_new:1/0/0/1 csr_fill_if_new:1/0/0/1 dec_b0_budget:2/0/0/3 dec_trials_budget:2/0/0/1 dec_verify_budget:2/0/0/3 dual_add_diff:23/1/0/1 enqueue_lit:3/0/0/1 expand_gate_reason:33/0/0/23 extract_word_from_table:1/1/0/0 finalize_gates_and_csr:124/18/0/8 g_dual:15/0/0/1 g_single_sync_partial:1/0/0/0 gate_pin_count:3/0/0/4 get_reason:3/0/0/4 glue_bucket:3/0/0/4 heap_insert:3/0/0/3 heap_sift_down:5/1/0/0 heap_sift_up:2/1/0/0 hist_inc_u16:1/0/0/0 init_verify_budget:1/1/0/0 lit_redundant_deep:12/1/1/11 lit_val:2/0/0/3 log1p_q6:7/0/0/8 match_cl2:2/0/0/3 match_cl3:3/0/0/4 match_cl4:4/0/0/5 min_push_ant:4/0/0/5 peek_unassigned_top_act:2/0/1/2 phase0_find_b0:4/0/1/2 pick_branch_var:2/0/1/2 pin_mask_word:7/0/0/8 prop_cl2_l:4/0/0/5 prop_cl3_l:5/0/0/6 prop_cl4_l:6/0/0/7 prop_clause_2:4/0/0/5 prop_clause_3:5/0/0/6 prop_gate:46/0/0/38 rd_g_act:1/0/0/2 rd_g_assign:1/0/0/2 rd_g_best_phase:1/0/0/2 rd_g_best_valid:1/0/0/2 rd_g_g0:1/0/0/2 rd_g_g1:1/0/0/2 rd_g_g2:1/0/0/2 rd_g_g3:1/0/0/2 rd_g_g4:1/0/0/2 rd_g_glue_pool:1/0/0/2 rd_g_heap:1/0/0/2 rd_g_hpos:1/0/0/2 rd_g_l_meta:1/0/0/2 rd_g_l_off_hi:1/0/0/2 rd_g_l_off_lo:1/0/0/2 rd_g_l_pool:1/0/0/2 rd_g_l_pool_b:1/0/0/2 rd_g_l_whead_b16:1/0/0/2 rd_g_l_whead_lo:1/0/0/2 rd_g_l_wnext_b16:1/0/0/2 rd_g_l_wnext_hi:1/0/0/2 rd_g_l_wnext_lo:1/0/0/2 rd_g_learnt_tmp:1/0/0/2 rd_g_level:1/0/0/2 rd_g_msg_cv_lit:1/0/0/2 rd_g_phase:1/0/0/2 rd_g_reason:1/0/0/2 rd_g_rkind:1/0/0/2 rd_g_seen:1/0/0/2 rd_g_tpos:1/0/0/2 rd_g_trail:1/0/0/2 rd_g_trail_lim:1/0/0/2 rd_g_vg_head:1/0/0/2 rd_g_vg_list_hi:1/0/0/2 rd_g_vg_list_lo:1/0/0/2 rd_loff:1/0/0/2 rd_pool_lit:2/0/0/3 rd_vg_list:1/0/0/2 recompute_clause_lbd:1/2/0/1 reduce_learnts:82/20/0/8 run_blake3_r3_kpin_attack:5/6/1/4 set_reason:1/0/0/0 shrink_check_ant:4/0/0/5 shrink_learnt:29/8/2/3 snapshot_target_phase:4/2/0/0 solve_kpin_one:3/4/0/4 solver_clear_mutable:0/7/0/0 uf_eq:4/0/0/3 uf_find:2/1/0/3 v_add_c:1/1/0/0 v_const:0/1/0/0 v_copy:0/1/0/0 v_eq:0/1/0/0 v_eq_xor:0/1/0/0 v_is_zero:1/1/0/2 v_new:0/1/0/0 v_ror:0/1/0/0 v_xor:0/1/0/0 v_zero:0/1/0/0 wr_g_act:1/0/0/1 wr_g_assign:1/0/0/1 wr_g_best_phase:1/0/0/1 wr_g_best_valid:1/0/0/1 wr_g_g0:1/0/0/1 wr_g_g1:1/0/0/1 wr_g_g2:1/0/0/1 wr_g_g3:1/0/0/1 wr_g_g4:1/0/0/1 wr_g_glue_pool:1/0/0/1 wr_g_heap:1/0/0/1 wr_g_hpos:1/0/0/1 wr_g_l_meta:1/0/0/1 wr_g_l_off_hi:1/0/0/1 wr_g_l_off_lo:1/0/0/1 wr_g_l_pool:1/0/0/1 wr_g_l_pool_b:1/0/0/1 wr_g_l_whead_b16:1/0/0/1 wr_g_l_whead_lo:1/0/0/1 wr_g_l_wnext_b16:1/0/0/1 wr_g_l_wnext_hi:1/0/0/1 wr_g_l_wnext_lo:1/0/0/1 wr_g_learnt_tmp:1/0/0/1 wr_g_level:1/0/0/1 wr_g_msg_cv_lit:1/0/0/1 wr_g_phase:1/0/0/1 wr_g_reason:1/0/0/1 wr_g_rkind:1/0/0/1 wr_g_seen:1/0/0/1 wr_g_tpos:1/0/0/1 wr_g_trail:1/0/0/1 wr_g_trail_lim:1/0/0/1 wr_g_vg_head:1/0/0/1 wr_g_vg_list_hi:1/0/0/1 wr_g_vg_list_lo:1/0/0/1 wr_loff:1/0/0/0 wr_pool_lit:2/0/0/0 wr_vg_list:1/0/0/0 wr_wnext:1/0/0/0 B.pp_dec_b0:2/0/0/3 B.pp_run_one:0/2/0/1 B.preproc_diff_scan:1/3/0/1 B.preproc_mine_b0:2/2/1/1 B.preproc_stage_a_calib_and_select_caps:2/3/0/1 B.preproc_stage_b_holdout:2/1/0/1 B.um:1/0/0/0.
Sub-terms `(dc,phi)`: `confl_blk`=[red_learnts:entry:2x(1,0), red_learnts:for@1493:4x(26,9), add_learnt:entry:2x(23,17), backtrack_to:entry:4x(2,1), shrink_learnt:entry:1x(3,0), recompute_clause_lbd:entry:1x(2,0), an_confl:entry:1x(15,7), peek_unassigned_top_act:entry:2x(1,0), clear_target_phase:entry:1x(1,0), cdcl_solve:entry:1x(1,0)]; `dec_confl`=[bcp_prop:entry:(1,0), pick_branch_var:entry:(1,0), snap_tphase:entry:(1,0), cdcl_solve:while@2713:(41,110)]; `once`=[clear_mut:entry:1x(7,0), uf_find:entry:6242880x(1,0), b_xor2:entry:200000x(6,0), b_and2:entry:100000x(5,0), b_fa:entry:50000x(12,0), v_add_c:entry:512x(65,96), v_add_const:entry:256x(33,0), c_mod_diff:entry:32x(33,0), c_mod_diff_known_xor:entry:32x(95,63), dual_add_diff:entry:256x(838,896), dual_xor_ror:entry:128x(165,0), g_single:entry:32x(330,0), force_step_eq:entry:128x(165,0), force_step_xor:entry:128x(132,0), g_dual:entry:32x(609,0), g_single_sync:entry:32x(132,0), g_single_sync_partial:entry:32x(298,0), permute_vec16:entry:32x(528,0), finalize_csr:entry:1x(23,3), finalize_csr:for@910:1048576x(3,0), finalize_csr:for@1064:1048576x(3,0), finalize_csr:for@1153:1048576x(2,1), finalize_csr:for@1189:1048576x(2,1), build_kpin_instance:entry:1x(3300,32), extract_word_from_table:entry:24x(129,32), solve_kpin_one:entry:1x(105,6)]; `unwind`=(`9027`,`2087`); `b3_compress`=(`93`,`51`); `phase0_iter`=(`7`,`12`); `outer`=(`69`,`6`); `inner`=(`121`,`57`); `final_chk`=(`315`,`261`).

### 2.2 Call-Frame Mux Enumeration (`cf_mux_sel_1b`, `int1.select = 3 g`)
1. Every non-inlined function `f` (`50` AppA + `20` AppB-only; all `121` `PURE_INLINE_HELPERS` and `70` `rd_g_*/wr_g_*` wrappers are inlined at each call site, `0 g` mux) has syntactic call-site count `K_f >= 1`, total argument width `W_a` (`64 b` per scalar out-param ptr, conservatively `>=32 b`), and return width `W_r`.
2. Active-call predicate: `K_f` `int1.select(3 g)` gates latch one-hot caller token `en_j` (`j=0..K_f-1`).
3. Argument mux: each of `W_a` bits uses a `(K_f - 1)`-gate binary `int1.select(3 g)` tree selecting the active caller.
4. Return fanout: each of `W_r` bits uses `K_f` `int1.select(3 g)` gates (`en_j ? ret : 0`). Formula: `cf_1b = (K_f - 1)*W_a + K_f*W_r + K_f` (strictly `>=` v4's `(K_f-1)*(3*W_a+W_r)+3*K_f`; standalone AppA has `blake3_r3_compress K=7`, AppB incl. AppA has `K=9`; `uf_eq`/`b_new_var`/`uf_find`/`b_emit_gate`/`b_xor2`/`b_and2`/`b_fa` bounded by `w15+1`/`r15+1`/`w10+1`).
|fn|K|Wa|Wr|cf1b|mult|tot_1b|
|---|---:|---:|---:|---:|---:|---:|
|blake3_r3_compress|7|1152|0|6919|266401180552786216358|1843229768244727830981002|
|reset_trial_budgets|1|0|0|1|61412235936|61412235936|
|init_verify_budget|1|0|0|1|1|1|
|solver_clear_mutable|1|0|0|1|61412235936|61412235936|
|uf_find|43|16|16|1403|438719863901988603168|615523969054490010244704|
|uf_eq|104|32|0|3400|129648154351910019936|440803724796494067782400|
|b_new_var|6|0|16|102|129648154351910019936|13224111743894822033472|
|b_emit_gate|7|88|0|535|324989141086755773376|173869190481414338756160|
|b_xor2|27|32|16|1291|324989141086755773376|419560981143001703428416|
|b_and2|6|32|16|262|324989141086755773376|85147154964730012624512|
|b_fa|4|176|0|532|324989141086755773376|172894223058154071436032|
|v_add_c|2|128|0|130|31443064799232|4087598423900160|
|v_add|12|96|0|1068|31443064799232|33581193205579776|
|v_add_const|2|96|0|98|15721532399616|1540710175162368|
|c_mod_diff|1|96|0|1|1965191549952|1965191549952|
|c_mod_diff_known_xor|6|96|0|486|1965191549952|955083093276672|
|dual_add_diff|6|288|0|1446|15721532399616|22733335849844736|
|dual_xor_ror|4|256|0|772|7860766199808|6068511506251776|
|g_single|1|256|0|1|1965191549952|1965191549952|
|force_step_eq|8|96|0|680|7860766199808|5345321015869440|
|force_step_xor|6|128|0|646|7860766199808|5078054965075968|
|g_dual|9|448|0|3593|1965191549952|7060933238977536|
|g_single_sync|6|192|0|966|1965191549952|1898375037253632|
|g_single_sync_partial|2|224|0|226|1965191549952|444133290289152|
|permute_vec16|6|64|0|326|1965191549952|640652445284352|
|finalize_gates_and_csr|1|0|0|1|61412235936|61412235936|
|build_kpin_instance|1|256|0|1|61412235936|61412235936|
|prop_gate|2|32|32|98|1579896678391713451680|154829874482387918264640|
|reduce_learnts|2|0|0|2|442168344388143744|884336688776287488|
|add_learnt|1|64|32|33|442168344388143744|14591555364808743552|
|bcp_propagate|2|0|32|66|1580117762502495287616|104287772325164688982656|
|heap_sift_up|2|32|0|34|1904885819417056989120|64766117860179937630080|
|heap_sift_down|3|64|0|131|1904885819417056989120|249540042343634465574720|
|heap_insert|1|32|0|1|1904885819417056989120|1904885819417056989120|
|bump_var|4|32|0|100|1904885819417056989120|190488581941705698912000|
|backtrack_to|7|32|0|199|442168344388143744|87991500533240605056|
|expand_gate_reason|3|48|0|99|2342468372803496274336|231904368907546131159264|
|shrink_learnt|1|32|32|33|442168344388143744|14591555364808743552|
|lit_redundant_deep|1|16|32|33|2342468372803496274336|77301456302515377053088|
|recompute_clause_lbd|1|64|32|33|442168344388143744|14591555364808743552|
|analyze_conflict|1|128|32|33|442168344388143744|14591555364808743552|
|pick_branch_var|1|0|32|33|1580117762502495287616|52143886162582344491328|
|peek_unassigned_top_act|1|0|32|33|442168344388143744|14591555364808743552|
|snapshot_target_phase|1|0|0|1|1580117762502495287616|1580117762502495287616|
|clear_target_phase|1|0|0|1|442168344388143744|442168344388143744|
|cdcl_solve|1|32|32|33|61412235936|2026603785888|
|extract_word_from_table|2|96|0|98|1473893662464|144441578921472|
|solve_kpin_one|1|1600|32|33|61412235936|2026603785888|
|phase0_find_b0|1|1024|32|33|266401180368549508547|8791238952162133782051|
|run_blake3_r3_kpin_attack|1|0|32|33|1|33|
|rng_startup|1|0|256|257|1|257|
|32xStageA|-|-|-|148986750775821|32|4767576024826272|
|32xStageB|-|-|-|49663276065193|32|1589224834086176|
|B:pp_compat(5/iter)|5|64|32|421|1407374883553280|592504825975930880|
|B:run_preproc_k220|1|0|32|33|1|33|
|B:preproc_diff_scan|1|0|32|33|1|33|
|B:blake3_r3_compress(b0)|9|1152|0|9225|1099511627776|10142994766233600|
|B:pp_dec_b0|1|0|32|33|1099511627776|36283883716608|
|B:preproc_mine_b0|2|128|32|194|2|388|
|B:blake3_r3_compress(run1)|9|1152|0|9225|64|590400|
|B:pp_set_caps|1|32|0|1|64|64|
|B:pp_run_one|2|96|32|162|64|10368|
|B:um|18|160|0|2738|576|1577088|
|B:preproc_stage_a_calib_and_select_caps|1|32|32|33|1|33|
|B:preproc_stage_b_holdout|1|32|32|33|1|33|
|B:rd_dh|1|32|32|33|1|33|
|B:wr_dh|3|64|0|131|192|25152|
|B:rd_b0|1|32|32|33|1|33|
|B:wr_b0|1|64|0|1|1280|1280|
|B:rd_cv|1|32|32|33|512|16896|
|B:wr_cv|1|64|0|1|640|640|
|B:rd_mx|2|32|64|162|594|96228|
|B:wr_mx|2|96|0|98|594|58212|
|B:rd_oc|1|32|64|65|1|65|
|B:wr_oc|1|96|0|1|18|18|
|B:rng_margin|1|0|256|257|1|257|
|**TOTAL**|-|-|-|-|-|**4901954440756574106640854**|

### 2.3 Automatic & Parameter Array Lowering (`local_arr_*`, 100% of AppA + AppB)
AST scan across all `191` AppA + `20` AppB-only functions finds exactly `5` AppA (`b3_g`, `blake3_r3_compress`, `build_kpin_instance`, `run_blake3_r3_kpin_attack`, `solve_kpin_one`) and `2` AppB (`pp_run_one`, `preproc_mine_b0`) functions with non-literal-indexed non-bank `ArrayRef`s (all other `ArrayRef`s target the `35+5` static `g_*` banks in Sec 1/1.1 or compile-time literal indices -> `0 g` direct wires, e.g. `phase0_find_b0`). Only `2` `&arr[i]` exist (`&out_cv_got[i]`, `&out_m1a[i]` in `solve_kpin_one`, both billed as dynamic writes below); the other `61` `&id` are scalar out-params (`0` array indexing). All elements are `uint32_t` (`w=32`, `L in {8, 16}`), conservatively priced even when loops are constant-trip or `b3_g`'s `(a,b,c,d)` are literal constants at all `24` call sites:
1. Bounds check (`local_arr_cmp32`, `int32.unsigned_compare = 125 g`): `in_bounds = (idx < L)` once per read or write.
2. Read (`L`-way mux + OOB zero-select): `1*cmp32 + L*sel32(96)` (`L=8: 893 g`, `L=16: 1661 g`).
3. Write (`L`-way one-hot decoder + gated lane update): `1*cmp32 + L*eq32(63) + L*and1(1) + L*sel32(96)` (`L=8: 1405 g`, `L=16: 2685 g`).
|fn|arr|L|m|n/c|on|sa|sb|pp|
|---|---|---:|---|---:|---:|---:|---:|---:|
|blake3_r3_compress|cv[8]|8|rd|8|266401180552786216358|96|96|1099511627840|
|blake3_r3_compress|v[16]|16|wr|8|266401180552786216358|96|96|1099511627840|
|blake3_r3_compress|m[16]|16|rd|16|266401180552786216358|96|96|1099511627840|
|blake3_r3_compress|w[16]|16|wr|16|266401180552786216358|96|96|1099511627840|
|blake3_r3_compress|p[16]|16|rd|32|266401180552786216358|96|96|1099511627840|
|blake3_r3_compress|w[16]|16|wr|32|266401180552786216358|96|96|1099511627840|
|blake3_r3_compress|v[16]|16|rd|16|266401180552786216358|96|96|1099511627840|
|blake3_r3_compress|out[8]|8|wr|8|266401180552786216358|96|96|1099511627840|
|b3_g(24/b3)|v[16]|16|rd|576|266401180552786216358|96|96|1099511627840|
|b3_g(24/b3)|v[16]|16|wr|192|266401180552786216358|96|96|1099511627840|
|build_kpin_instance|cv1[8]|8|rd|8|61412235936|32|32|0|
|solve_kpin_one|out_cv_got[8]|8|wr|8|61412235936|32|32|0|
|solve_kpin_one|out_cv_got[8]|8|rd|8|61412235936|32|32|0|
|solve_kpin_one|cv1_masked[8]|8|rd|8|61412235936|32|32|0|
|solve_kpin_one|out_m1a[16]|16|wr|16|61412235936|32|32|0|
|solve_kpin_one|out_m1a[16]|16|rd|32|61412235936|32|32|0|
|solve_kpin_one|out_m1b[16]|16|wr|16|61412235936|32|32|0|
|solve_kpin_one|out_m1b[16]|16|rd|16|61412235936|32|32|0|
|solve_kpin_one|h1[8],h2[8]|8|rd|16|61412235936|32|32|0|
|run_blake3_r3_kpin|cv1[8]|8|rd|24|61412235936|0|0|0|
|run_blake3_r3_kpin|cv1_masked[8]|8|wr|8|61412235936|0|0|0|
|run_blake3_r3_kpin|phase_msg[16]|16|wr|11|61412235936|0|0|0|
|run_blake3_r3_kpin|cv_got,chk,h1,h2|8|rd|32|61412235936|0|0|0|
|run_blake3_r3_kpin|m1a,m1b[16]|16|rd|32|61412235936|0|0|0|
|pp_run_one|cm[8]|8|wr|8|0|0|0|64|
|pp_run_one|pm[16]|16|wr|11|0|0|0|64|
|preproc_mine_b0|b0[16]|16|rd|16|0|0|0|80|
|preproc_mine_b0|cv[8]|8|rd|8|0|0|0|80|
Totals: `local_arr_cmp32=240826668228109126784848` (`125 g`), `local_arr_eq32=1074129564472177293156480` (`63 g`), `local_arr_and1=1074129564472177293156480` (`1 g`), `local_arr_sel32=3819127340343226541043200` (`96 g`), sum = **`465483850327682735550267920` g** (`on=465483848406501669824528080`, `sa=174544640`, `sb=174544640`, `pp=1921181065376650560`). Note `n_b3_on=266401180552786216358`, `n_b3_sa=96`, `n_b3_sb=96`, `n_b3_pp=1099511627840`.

## 3. Bank-Attributed AST Operation Theorem, Offline Preprocessing & Category Table
Every non-constant loop and non-inlined function block `B` in `b3_r3_refc2_selfcontained_v3.c` is assigned to an AST-verified dominant `rd_g_*/wr_g_*` token (or `confl`/`once` bound), plus a `1x` full-program abort/exit unwind envelope, plus `rd_g_*/wr_g_*` guard scalar ops (`+64` slack/bank). **All `70` ledger rows reference published `caps-v7` tables (`addressed_memory_caps` / `integer_caps_by_width`); `direct_gate_components` is `[]` (ZERO bespoke direct constants).** `dc_*`, `cf_mux_sel_1b`, and `local_arr_*` are derived and enumerated in Sec 2.1–2.3; aligned subword extract (`893 g/rd`) and masked-RMW (`1405 g/wr`) in Sec 1.1; `prop_gate` predicate sums merged into `int32_add` (`154 g`); offline preprocessing (AppB) in Sec 3.1.
|Category|Online|32xStA|32xStB|AppB|Total|Cap|Gates|
|---|---:|---:|---:|---:|---:|---:|---:|
|`mem_rd_ab6_w256`|`650267428789846656192`|`1016502203712`|`338834067904`|`0`|`650267430145182927808`|`48384`|`31462539340144530779062272`|
|`mem_wr_ab6_w256`|`95036546856667149408`|`148561737888`|`49520579296`|`0`|`95036547054749466592`|`49278`|`4683210965763944214720576`|
|`mem_rd_ab7_w256`|`2157023553172907645088`|`3371873014368`|`1123957671456`|`0`|`2157023557668738330912`|`97536`|`210387449720778061843832832`|
|`mem_wr_ab7_w256`|`298514171047438199040`|`466639261440`|`155546420480`|`0`|`298514171669623880960`|`98558`|`29420959731414790459655680`|
|`mem_rd_ab8_w256`|`77922013483059936096`|`121807927712`|`40602729952`|`0`|`77922013645470593760`|`195840`|`15260247152328961081958400`|
|`mem_wr_ab8_w256`|`251544518393856`|`131072`|`131072`|`0`|`251544518656000`|`197118`|`49583952428433408000`|
|`mem_rd_ab9_w256`|`1037173786530493678176`|`1621316696736`|`540438898912`|`0`|`1037173788692249273824`|`392448`|`407036779024695843013681152`|
|`mem_wr_ab9_w256`|`275044260156037819584`|`429950946624`|`143316982208`|`0`|`275044260729305748416`|`394238`|`108432899261400039644027008`|
|`mem_rd_ab10_w256`|`1904885819355644753184`|`2977729696224`|`992576565408`|`0`|`1904885823325951014816`|`785664`|`1496600215497559978104397824`|
|`mem_wr_ab10_w256`|`324989141025343537440`|`508025103840`|`169341701280`|`0`|`324989141702710342560`|`788478`|`256246788471469645481023680`|
|`mem_rd_ab11_w256`|`373441711500987116064`|`583766471904`|`194588823968`|`0`|`373441712279342411936`|`1572096`|`587086222107505088434937856`|
|`mem_wr_ab11_w256`|`118670523361333405920`|`185506521120`|`61835507040`|`0`|`118670523608675434080`|`1576958`|`187138431568889595175928640`|
|`mem_rd_ab12_w256`|`932572499483742664128`|`1457803295808`|`485934431936`|`0`|`932572501427480391872`|`3144960`|`2932903214089368733221765120`|
|`mem_wr_ab12_w256`|`127834496081648673408`|`199831701888`|`66610567296`|`0`|`127834496348090942592`|`3153918`|`403179519053178289477875456`|
|`mem_rd_ab14_w256`|`832611870726999465600`|`1301544201600`|`433848067200`|`0`|`832611872462391734400`|`12582144`|`10476042475431447386630553600`|
|`mem_wr_ab14_w256`|`204316341721265818560`|`319388612160`|`106462870720`|`0`|`204316342147117301440`|`12615678`|`2577589182665860503195976320`|
|`mem_rd_ab15_w256`|`568368018131074151232`|`888476521152`|`296158840384`|`0`|`568368019315709512768`|`25165056`|`14303013034688911568539435008`|
|`mem_wr_ab15_w256`|`129648154290497784000`|`202666824000`|`67555608000`|`0`|`129648154560720216000`|`25231358`|`3271199001760864507733328000`|
|`pp_mem_rd_ab6_w256`|`0`|`0`|`0`|`1400`|`1400`|`48384`|`67737600`|
|`pp_mem_wr_ab6_w256`|`0`|`0`|`0`|`804`|`804`|`49278`|`39619512`|
|`pp_mem_rd_ab7_w256`|`0`|`0`|`0`|`1152`|`1152`|`97536`|`112361472`|
|`pp_mem_wr_ab7_w256`|`0`|`0`|`0`|`640`|`640`|`98558`|`63077120`|
|`pp_mem_rd_ab8_w256`|`0`|`0`|`0`|`1281`|`1281`|`195840`|`250871040`|
|`pp_mem_wr_ab8_w256`|`0`|`0`|`0`|`1280`|`1280`|`197118`|`252311040`|
|`int1_and`|`489133571267428789197794`|`764608945935904`|`254872242347168`|`3298534883346`|`489133572290208512364212`|`1`|`489133572290208512364212`|
|`int1_equal`|`3715467417353687937024`|`5807862177216`|`1936014143488`|`0`|`3715467425097564257728`|`1`|`3715467425097564257728`|
|`int1_or`|`117394292541242498124384`|`183509661833504`|`61170502979808`|`0`|`117394292785922662937696`|`1`|`117394292785922662937696`|
|`int1_select`|`131996237746468272805056`|`206336779741824`|`68779121025472`|`0`|`131996238021584173572352`|`3`|`395988714064752520717056`|
|`int1_xor`|`20538656819890633939008`|`32106159701824`|`10702053234496`|`0`|`20538656862698846875328`|`1`|`20538656862698846875328`|
|`int8_and`|`974967423444504027936`|`1524075311712`|`508025104032`|`0`|`974967425476604443680`|`8`|`7799739403812835549440`|
|`int8_equal`|`1144261323495314012632224`|`1788710329221088`|`596238873145888`|`0`|`1144261325880263214999200`|`15`|`17163919888203948224988000`|
|`int8_not_equal`|`412495847188253468492256`|`644813368617248`|`214938715531872`|`0`|`412495848048005552641376`|`15`|`6187437720720083289620640`|
|`int8_select`|`3160014441017033211168`|`4939665184928`|`1646584928416`|`0`|`3160014447603283324512`|`24`|`75840346742478799788288`|
|`int16_add`|`7899483392572689617760`|`12348522962400`|`4116174321120`|`0`|`7899483409037386901280`|`74`|`584561772268766630694720`|
|`int16_and`|`380771743138368498869664`|`595224577840800`|`198408274747168`|`0`|`380771743932001351457632`|`16`|`6092347902912021623322112`|
|`int16_equal`|`465106102825580053479744`|`727056668843584`|`242352278232128`|`0`|`465106103794989000555456`|`31`|`14418289217644659017219136`|
|`int16_not_equal`|`129774962923734811503648`|`202864804641312`|`67621684022176`|`0`|`129774963194221300167136`|`31`|`4023023859020860305181216`|
|`int16_or`|`5940539426065707176160`|`9286289224864`|`3095429741920`|`0`|`5940539438447426142944`|`16`|`95048631015158818287104`|
|`int16_select`|`25556811855739582727328`|`39950571380128`|`13316857250336`|`0`|`25556811909007011357792`|`48`|`1226726971632336545174016`|
|`int16_unsigned_compare`|`1200849390460681169568`|`1877175447392`|`625725149216`|`0`|`1200849392963581766176`|`61`|`73251812970778487736736`|
|`int16_xor`|`81363316256801908459968`|`127187057656832`|`42395885454016`|`0`|`81363316426384851570816`|`16`|`1301813062822157625133056`|
|`int32_add`|`300238798421425569848998`|`369802478826656`|`123268681038560`|`262783279059817`|`300238799177280008774031`|`154`|`46236775073301121351200774`|
|`int32_and`|`6004478543805730711552224`|`9386215428267424`|`3128746421185888`|`4345`|`6004478556320692561009881`|`32`|`192143313802262161952316192`|
|`int32_equal`|`757409316375616956028944`|`1182317573716352`|`394107109178752`|`4398046511186`|`757409317956439685435234`|`63`|`47716787031255700182419742`|
|`int32_not_equal`|`4706448987107837822882881`|`7357133303973280`|`2452383719498592`|`1099511628928`|`4706448996918454357983681`|`63`|`296506286805862624552971903`|
|`int32_or`|`548872513959586657096544`|`818019712727552`|`272674260528384`|`105553116272640`|`548872515155833746625120`|`32`|`17563920484986679892003840`|
|`int32_select`|`4946891742303388064611584`|`7732992603339200`|`2577670937086208`|`64`|`4946891752614051605037056`|`96`|`474901608250948954083557376`|
|`int32_subtract`|`57997426996355269907424`|`90658856030368`|`30220649608288`|`0`|`57997427117234775546080`|`154`|`8931603776054155434096320`|
|`int32_unsigned_compare`|`347093637099910667918888`|`503836460728832`|`167950023603904`|`103354093020616`|`347093637875051245272240`|`125`|`43386704734381405659030000`|
|`int32_xor`|`59971391691803737415376`|`10459388431744`|`3486552439552`|`219902325568012`|`59971391925652003854684`|`32`|`1919084541620864123349888`|
|`int64_add`|`31701250219789133242190`|`49555238697088`|`16518532367360`|`36`|`31701250285862904306674`|`314`|`9954192589760951952295636`|
|`int64_equal`|`8534266771921651864032`|`13340820066080`|`4446940133984`|`0`|`8534266789709412064096`|`127`|`1083851882293095332140192`|
|`int64_not_equal`|`122824471872`|`64`|`64`|`0`|`122824472000`|`127`|`15598707944000`|
|`int64_select`|`3`|`96`|`96`|`1106`|`1301`|`192`|`249792`|
|`int64_subtract`|`9067069133334285476425`|`13340820066528`|`4446940134432`|`2199023256128`|`9067069153321068933513`|`314`|`2847059714142815645123082`|
|`int64_unsigned_compare`|`15496122561942607411760`|`23390399439328`|`7796919280992`|`2199023256146`|`15496122595328949388226`|`253`|`3920519016618224195221178`|
|`subword_rd_bounds_cmp`|`6960212815090005284544`|`10880249189184`|`3626749729728`|`1109`|`6960212829597004204565`|`125`|`870026603699625525570625`|
|`subword_rd_mux_1b`|`1781814480663041352843264`|`2785343792431104`|`928447930810368`|`283904`|`1781814484376833076368640`|`3`|`5345443453130499229105920`|
|`subword_rmw_bounds_cmp`|`1574053886084750781216`|`2460570840032`|`820190367392`|`2724`|`1574053889365511991364`|`125`|`196756736170688998920500`|
|`subword_rmw_lane_eq`|`50369724354712024998912`|`78738266881024`|`26246091756544`|`87168`|`50369724459696383723648`|`15`|`755545866895445755854720`|
|`subword_rmw_lane_en`|`50369724354712024998912`|`78738266881024`|`26246091756544`|`87168`|`50369724459696383723648`|`1`|`50369724459696383723648`|
|`subword_rmw_mux_1b`|`402957794837696199991296`|`629906135048192`|`209968734052352`|`697344`|`402957795677571069789184`|`3`|`1208873387032713209367552`|
|`offline_preprocessing_diff_search`|`0`|`0`|`0`|`22799473113563136`|`22799473113563136`|`154`|`3511118859488722944`|
|`dc_branch_sel_1b`|`1424831493269587113884423`|`2185646389630592`|`728553900149376`|`107752139532360`|`1424831496291539543196751`|`3`|`4274494488874618629590253`|
|`dc_state_phi_sel32`|`744683297651610746851842`|`1137842990419552`|`379285990661792`|`63771674414338`|`744683299232511402347524`|`96`|`71489596726321094625362304`|
|`cf_mux_sel_1b`|`4901953831715668619470064`|`4767576024826272`|`1589224834086176`|`602684104628258342`|`4901954440756574106640854`|`3`|`14705863322269722319922562`|
|`local_arr_cmp32`|`240826667234150615032592`|`90880`|`90880`|`993958511570496`|`240826668228109126784848`|`125`|`30103333528513640848106000`|
|`local_arr_eq32`|`1074129560038946408879232`|`405504`|`405504`|`4433230883466240`|`1074129564472177293156480`|`63`|`67670162561747169468858240`|
|`local_arr_and1`|`1074129560038946408879232`|`405504`|`405504`|`4433230883466240`|`1074129564472177293156480`|`1`|`1074129564472177293156480`|
|`local_arr_sel32`|`3819127324580627841428992`|`1429504`|`1429504`|`15762598696755200`|`3819127340343226541043200`|`96`|`366636224672949747940147200`|

### 3.1 Appendix B Preprocessing Accounting (100% Published `caps-v7` Categories; `direct_gate_components: []`)
- **Stage (a) `preproc_diff_scan()`:** `2^48 x 81` ops in `offline_preprocessing_diff_search` (`3511118859488722944` g) + `2^48 x 5*cf_1b(5,64,32)=2^48 x 2105` `1b` selects in `cf_mux_sel_1b` + `<=64` hits (`pp_mem_*_ab6_w256`, `subword_rmw_*`, `int*`, `dc_*`).
- **Stage (b) `preproc_mine_b0()` (`2^40` stop):** `2^40` `blake3_r3_compress` (`int*` + `local_arr_*` + `dc_*` + `cf_mux_sel_1b`) + `2^40` loop/`pp_dec_b0` + `<=80` hits (`1280 wr_b0`, `640 wr_cv`, `local_arr_*` `b0[16]`/`cv[8]`). `b0_mining` `int*+dc+phi`: `71844288783022260` g.
- **Stage (c) `preproc_stage_a_calib_and_select_caps()` (`<=32` trials, `3x` caps, `wr_8=4096`, `max_c=4M`):** `32x` Stage-A AST (`per_trial_max=1884294849203534587` g >= meas mem `10018803886312144466` g) + init/`576x um`/select.
- **Stage (d) `preproc_stage_b_holdout()` (`<=32` trials, frozen caps, `max_c=1.8M`):** `32x` Stage-B AST (`per_trial_max=628098378484980155` g >= meas mem `9763795261617470230` g) + `64x pp_run_one` (`local_arr_*` `cm[8]`/`pm[16]`) + `pp_set_caps` + `run_preproc_k220` + `3833` `rd_*/wr_*` mask ops.
- **Exact preprocessing subtotal:** **`87708779814361787323` g** (`log2(pre_g/D_3) = 51.940`, rounded up to `preprocessing_log2 = 52`: `diff_alu=3511118859488722944`, `g_pp_mem=785977784`, `32xStA_mem=58303975173179906112`, `32xStB_mem=19434658425397162688`, `pp_subword=17564219535836693`, `pp_int=2532327033571406436`, `3*pp_dc=9065857287936984`, `96*pp_phi32=151766462927585472`, `3*pp_cf=1827122716461512370`, `pp_local_arr=1921181065725739840`).

### Machine-Checkable Category Citations
[CITE:mem_rd_ab6_w256] online=61412235936x(rd=9041046519+rmw=1547518103) + 32xStA(31765693866) + 32xStB(10588564622) = 650267430145182927808
[CITE:mem_wr_ab6_w256] online=61412235936x1547518103 + 32xStA(4642554309) + 32xStB(1547518103) = 95036547054749466592
[CITE:mem_rd_ab7_w256] online=61412235936x(rd=30262851593+rmw=4860825640) + 32xStA(105371031699) + 32xStB(35123677233) = 2157023557668738330912
[CITE:mem_wr_ab7_w256] online=61412235936x4860825640 + 32xStA(14582476920) + 32xStB(4860825640) = 298514171669623880960
[CITE:mem_rd_ab8_w256] online=61412235936x(rd=1268831215+rmw=4096) + 32xStA(3806497741) + 32xStB(1268835311) = 77922013645470593760
[CITE:mem_wr_ab8_w256] online=61412235936x4096 + 32xStA(4096) + 32xStB(4096) = 251544518656000
[CITE:mem_rd_ab9_w256] online=61412235936x(rd=12410059897+rmw=4478655694) + 32xStA(50666146773) + 32xStB(16888715591) = 1037173788692249273824
[CITE:mem_wr_ab9_w256] online=61412235936x4478655694 + 32xStA(13435967082) + 32xStB(4478655694) = 275044260729305748416
[CITE:mem_rd_ab10_w256] online=61412235936x(rd=25726089504+rmw=5291928165) + 32xStA(93054053007) + 32xStB(31018017669) = 1904885823325951014816
[CITE:mem_wr_ab10_w256] online=61412235936x5291928165 + 32xStA(15875784495) + 32xStB(5291928165) = 324989141702710342560
[CITE:mem_rd_ab11_w256] online=61412235936x(rd=4148541154+rmw=1932359595) + 32xStA(18242702247) + 32xStB(6080900749) = 373441712279342411936
[CITE:mem_wr_ab11_w256] online=61412235936x1932359595 + 32xStA(5797078785) + 32xStB(1932359595) = 118670523608675434080
[CITE:mem_rd_ab12_w256] online=61412235936x(rd=13103870770+rmw=2081580228) + 32xStA(45556352994) + 32xStB(15185450998) = 932572501427480391872
[CITE:mem_wr_ab12_w256] online=61412235936x2081580228 + 32xStA(6244740684) + 32xStB(2081580228) = 127834496348090942592
[CITE:mem_rd_ab14_w256] online=61412235936x(rd=10230787390+rmw=3326964710) + 32xStA(40673256300) + 32xStB(13557752100) = 832611872462391734400
[CITE:mem_wr_ab14_w256] online=61412235936x3326964710 + 32xStA(9980894130) + 32xStB(3326964710) = 204316342147117301440
[CITE:mem_rd_ab15_w256] online=61412235936x(rd=7143851012+rmw=2111112750) + 32xStA(27764891286) + 32xStB(9254963762) = 568368019315709512768
[CITE:mem_wr_ab15_w256] online=61412235936x2111112750 + 32xStA(6333338250) + 32xStB(2111112750) = 129648154560720216000
[CITE:pp_mem_rd_ab6_w256] AppB rd=596+rmw=804=1400 (g_pp_dh+mx+oc)
[CITE:pp_mem_wr_ab6_w256] AppB wr=804 (g_pp_dh+mx+oc)
[CITE:pp_mem_rd_ab7_w256] AppB rd=512+rmw=640=1152 (g_pp_cv)
[CITE:pp_mem_wr_ab7_w256] AppB wr=640 (g_pp_cv)
[CITE:pp_mem_rd_ab8_w256] AppB rd=1+rmw=1280=1281 (g_pp_b0)
[CITE:pp_mem_wr_ab8_w256] AppB wr=1280 (g_pp_b0)
[CITE:int1_and] 489133571267428789197794+764608945935904+254872242347168+3298534883346=489133572290208512364212 cap=1
[CITE:int1_equal] 3715467417353687937024+5807862177216+1936014143488+0=3715467425097564257728 cap=1
[CITE:int1_or] 117394292541242498124384+183509661833504+61170502979808+0=117394292785922662937696 cap=1
[CITE:int1_select] 131996237746468272805056+206336779741824+68779121025472+0=131996238021584173572352 cap=3
[CITE:int1_xor] 20538656819890633939008+32106159701824+10702053234496+0=20538656862698846875328 cap=1
[CITE:int8_and] 974967423444504027936+1524075311712+508025104032+0=974967425476604443680 cap=8
[CITE:int8_equal] 1144261323495314012632224+1788710329221088+596238873145888+0=1144261325880263214999200 cap=15
[CITE:int8_not_equal] 412495847188253468492256+644813368617248+214938715531872+0=412495848048005552641376 cap=15
[CITE:int8_select] 3160014441017033211168+4939665184928+1646584928416+0=3160014447603283324512 cap=24
[CITE:int16_add] 7899483392572689617760+12348522962400+4116174321120+0=7899483409037386901280 cap=74
[CITE:int16_and] 380771743138368498869664+595224577840800+198408274747168+0=380771743932001351457632 cap=16
[CITE:int16_equal] 465106102825580053479744+727056668843584+242352278232128+0=465106103794989000555456 cap=31
[CITE:int16_not_equal] 129774962923734811503648+202864804641312+67621684022176+0=129774963194221300167136 cap=31
[CITE:int16_or] 5940539426065707176160+9286289224864+3095429741920+0=5940539438447426142944 cap=16
[CITE:int16_select] 25556811855739582727328+39950571380128+13316857250336+0=25556811909007011357792 cap=48
[CITE:int16_unsigned_compare] 1200849390460681169568+1877175447392+625725149216+0=1200849392963581766176 cap=61
[CITE:int16_xor] 81363316256801908459968+127187057656832+42395885454016+0=81363316426384851570816 cap=16
[CITE:int32_add] 300238798421425569848998+369802478826656+123268681038560+262783279059817=300238799177280008774031 cap=154 (incl. prop_gate predicate sums)
[CITE:int32_and] 6004478543805730711552224+9386215428267424+3128746421185888+4345=6004478556320692561009881 cap=32
[CITE:int32_equal] 757409316375616956028944+1182317573716352+394107109178752+4398046511186=757409317956439685435234 cap=63
[CITE:int32_not_equal] 4706448987107837822882881+7357133303973280+2452383719498592+1099511628928=4706448996918454357983681 cap=63
[CITE:int32_or] 548872513959586657096544+818019712727552+272674260528384+105553116272640=548872515155833746625120 cap=32
[CITE:int32_select] 4946891742303388064611584+7732992603339200+2577670937086208+64=4946891752614051605037056 cap=96
[CITE:int32_subtract] 57997426996355269907424+90658856030368+30220649608288+0=57997427117234775546080 cap=154
[CITE:int32_unsigned_compare] 347093637099910667918888+503836460728832+167950023603904+103354093020616=347093637875051245272240 cap=125
[CITE:int32_xor] 59971391691803737415376+10459388431744+3486552439552+219902325568012=59971391925652003854684 cap=32
[CITE:int64_add] 31701250219789133242190+49555238697088+16518532367360+36=31701250285862904306674 cap=314
[CITE:int64_equal] 8534266771921651864032+13340820066080+4446940133984+0=8534266789709412064096 cap=127
[CITE:int64_not_equal] 122824471872+64+64+0=122824472000 cap=127
[CITE:int64_select] 3+96+96+1106=1301 cap=192
[CITE:int64_subtract] 9067069133334285476425+13340820066528+4446940134432+2199023256128=9067069153321068933513 cap=314
[CITE:int64_unsigned_compare] 15496122561942607411760+23390399439328+7796919280992+2199023256146=15496122595328949388226 cap=253
[CITE:subword_rd_bounds_cmp] 6960212829597004204565x1x125
[CITE:subword_rd_mux_1b] 6960212829597004204565x256x3
[CITE:subword_rmw_bounds_cmp] 1574053889365511991364x1x125
[CITE:subword_rmw_lane_eq] 1574053889365511991364x32x15
[CITE:subword_rmw_lane_en] 1574053889365511991364x32x1
[CITE:subword_rmw_mux_1b] 1574053889365511991364x256x3
[CITE:offline_preprocessing_diff_search] 2^48x81 (1_and=13, 32__dc=4, 32_add=3, 32_and=15, 32_equal=10, 32_not_equal=10, 32_subtract=2, 32_unsigned_compare=4, 32_xor=20) x154=3511118859488722944
[CITE:dc_branch_sel_1b] Sec2.1 1424831493269587113884423+2185646389630592+728553900149376+107752139532360=1424831496291539543196751 x3
[CITE:dc_state_phi_sel32] Sec2.1 744683297651610746851842+1137842990419552+379285990661792+63771674414338=744683299232511402347524 x96
[CITE:cf_mux_sel_1b] Sec2.2 4901953831715668619470064+4767576024826272+1589224834086176+602684104628258342=4901954440756574106640854 x3
[CITE:local_arr_cmp32] Sec2.3 240826667234150615032592+90880+90880+993958511570496=240826668228109126784848 x125
[CITE:local_arr_eq32] Sec2.3 1074129560038946408879232+405504+405504+4433230883466240=1074129564472177293156480 x63
[CITE:local_arr_and1] Sec2.3 1074129560038946408879232+405504+405504+4433230883466240=1074129564472177293156480 x1
[CITE:local_arr_sel32] Sec2.3 3819127324580627841428992+1429504+1429504+15762598696755200=3819127340343226541043200 x96

### AST Block Partition (All 138 Blocks; Preprocessed AST Line Refs)
Note: Line numbers after `@` in block labels below refer to the `gcc -E` preprocessed AST, not raw line numbers in Appendix A.
| Block (preprocessed AST line ref) | Attribution | Self g |
|---|---|---:|
| `reset_trial_budgets:entry` | `once_x1` | `0` |
| `solver_clear_mutable:entry` | `once_x1` | `3205` |
| `solver_clear_mutable:for@784` | `wr_ab6` | `586` |
| `solver_clear_mutable:for@793` | `wr_ab6` | `298` |
| `solver_clear_mutable:for@796` | `wr_ab7` | `298` |
| `solver_clear_mutable:for@799` | `wr_ab7` | `298` |
| `solver_clear_mutable:for@802` | `wr_ab10` | `298` |
| `solver_clear_mutable:for@809` | `wr_ab7` | `298` |
| `solver_clear_mutable:for@812` | `wr_ab11` | `298` |
| `uf_find:entry` | `once_x6242880` | `144` |
| `uf_find:for@421` | `rd_ab15` | `648` |
| `uf_eq:entry` | `wr_ab15` | `432` |
| `b_new_var:entry` | `wr_ab15` | `436` |
| `b_emit_gate:entry` | `wr_ab10` | `750` |
| `b_xor2:entry` | `once_x200000` | `252` |
| `b_and2:entry` | `once_x100000` | `218` |
| `b_fa:entry` | `once_x50000` | `696` |
| `v_add_c:entry` | `once_x512` | `32960` |
| `v_add:entry` | `once_x512` | `0` |
| `v_add_const:entry` | `once_x256` | `17216` |
| `c_mod_diff:entry` | `once_x32` | `19008` |
| `c_mod_diff_known_xor:entry` | `once_x32` | `20935` |
| `dual_add_diff:entry` | `once_x256` | `309794` |
| `dual_xor_ror:entry` | `once_x128` | `121728` |
| `g_single:entry` | `once_x32` | `234216` |
| `force_step_eq:entry` | `once_x128` | `85184` |
| `force_step_xor:entry` | `once_x128` | `79328` |
| `g_dual:entry` | `once_x32` | `351468` |
| `g_single_sync:entry` | `once_x32` | `77880` |
| `g_single_sync_partial:entry` | `once_x32` | `207474` |
| `permute_vec16:entry` | `once_x32` | `309056` |
| `finalize_gates_and_csr:entry` | `once_x1` | `2952` |
| `finalize_gates_and_csr:for@904` | `rd_ab6` | `298` |
| `finalize_gates_and_csr:for@913` | `rd_ab10` | `4746` |
| `finalize_gates_and_csr:for@910` | `fin_x1048576` | `540` |
| `finalize_gates_and_csr:for@1039` | `rd_ab10` | `1899` |
| `finalize_gates_and_csr:for@1059` | `rd_ab6` | `298` |
| `finalize_gates_and_csr:for@1064` | `fin_x1048576` | `2611` |
| `finalize_gates_and_csr:for@1075` | `rd_ab10` | `994` |
| `finalize_gates_and_csr:for@1085` | `wr_ab15` | `606` |
| `finalize_gates_and_csr:for@1090` | `rd_ab15` | `1302` |
| `finalize_gates_and_csr:for@1111` | `wr_ab15` | `452` |
| `finalize_gates_and_csr:for@1114` | `rd_ab10` | `5200` |
| `finalize_gates_and_csr:for@1130` | `rd_ab15` | `1042` |
| `finalize_gates_and_csr:for@1138` | `rd_ab10` | `6610` |
| `finalize_gates_and_csr:for@1153` | `fin_x1048576` | `380` |
| `finalize_gates_and_csr:for@1160` | `rd_ab6` | `2625` |
| `finalize_gates_and_csr:for@1177` | `rd_ab15` | `3752` |
| `finalize_gates_and_csr:for@1189` | `fin_x1048576` | `1553` |
| `finalize_gates_and_csr:for@1196` | `rd_ab10` | `298` |
| `build_kpin_instance:entry` | `once_x1` | `2295810` |
| `prop_gate:entry` | `rd_ab10` | `644065` |
| `reduce_learnts:entry` | `confl_x2` | `160` |
| `reduce_learnts:for@1512` | `wr_ab6` | `452` |
| `reduce_learnts:for@1515` | `wr_ab12` | `298` |
| `reduce_learnts:for@1518` | `rd_ab10` | `4577` |
| `reduce_learnts:for@1569` | `rd_ab15` | `2518` |
| `reduce_learnts:for@1537` | `rd_ab12` | `35367` |
| `reduce_learnts:for@1644` | `rd_ab6` | `3181` |
| `reduce_learnts:for@1670` | `rd_ab6` | `3720` |
| `reduce_learnts:for@1714` | `wr_ab15` | `606` |
| `reduce_learnts:for@1719` | `wr_ab15` | `606` |
| `reduce_learnts:for@1690` | `rd_ab12` | `4513` |
| `reduce_learnts:for@1755` | `wr_ab14` | `606` |
| `reduce_learnts:for@1788` | `wr_ab14` | `606` |
| `reduce_learnts:for@1804` | `wr_ab14` | `606` |
| `reduce_learnts:for@1736` | `rd_ab12` | `17299` |
| `reduce_learnts:for@1817` | `wr_ab14` | `298` |
| `reduce_learnts:for@1820` | `wr_ab7` | `298` |
| `reduce_learnts:for@1823` | `wr_ab11` | `298` |
| `reduce_learnts:for@1831` | `rd_ab12` | `9076` |
| `reduce_learnts:for@1840` | `rd_ab12` | `8440` |
| `reduce_learnts:for@1493` | `confl_x4` | `8433` |
| `add_learnt:entry` | `confl_x2` | `28786` |
| `add_learnt:while@1867` | `rd_ab12` | `2539` |
| `add_learnt:for@1911` | `rd_ab9` | `648` |
| `bcp_propagate:entry` | `2*confl+rd_ab10+1` | `144` |
| `bcp_propagate:while@1930` | `rd_ab12` | `11032` |
| `bcp_propagate:for@1954` | `rd_ab10` | `664` |
| `bcp_propagate:for@1997` | `rd_ab15` | `8035` |
| `bcp_propagate:while@1961` | `rd_ab9` | `21429` |
| `bcp_propagate:while@1924` | `rd_ab10` | `2690` |
| `heap_sift_up:entry` | `rd_ab10` | `336` |
| `heap_sift_up:for@2028` | `rd_ab10` | `706` |
| `heap_sift_down:entry` | `rd_ab10` | `144` |
| `heap_sift_down:for@2045` | `rd_ab10` | `1184` |
| `heap_insert:entry` | `rd_ab10` | `556` |
| `bump_var:entry` | `rd_ab10` | `4475` |
| `bump_var:for@2108` | `rd_ab10` | `625` |
| `backtrack_to:entry` | `confl_x4` | `493` |
| `backtrack_to:while@2123` | `rd_ab10` | `4981` |
| `expand_gate_reason:entry` | `rd_ab10` | `320306` |
| `shrink_learnt:entry` | `confl_x1` | `558` |
| `shrink_learnt:for@2283` | `rd_ab9` | `460` |
| `shrink_learnt:for@2291` | `rd_ab9` | `808` |
| `shrink_learnt:for@2333` | `wr_ab9` | `4371` |
| `shrink_learnt:while@2309` | `rd_ab10` | `20534` |
| `shrink_learnt:while@2359` | `rd_ab10` | `1351` |
| `shrink_learnt:for@2373` | `rd_ab9` | `558` |
| `shrink_learnt:for@2385` | `rd_ab9` | `1614` |
| `shrink_learnt:for@2388` | `rd_ab9` | `1614` |
| `shrink_learnt:for@2277` | `rd_ab9` | `2236` |
| `shrink_learnt:for@2394` | `rd_ab9` | `616` |
| `lit_redundant_deep:entry` | `wr_ab9` | `162` |
| `lit_redundant_deep:for@2439` | `wr_ab9` | `3828` |
| `lit_redundant_deep:while@2421` | `rd_ab9` | `15526` |
| `recompute_clause_lbd:entry` | `confl_x1` | `288` |
| `recompute_clause_lbd:for@2458` | `rd_ab15` | `1818` |
| `recompute_clause_lbd:for@2469` | `rd_ab15` | `802` |
| `analyze_conflict:entry` | `confl_x1` | `2288` |
| `analyze_conflict:for@2513` | `rd_ab15` | `4061` |
| `analyze_conflict:while@2532` | `rd_ab10` | `1335` |
| `analyze_conflict:for@2483` | `rd_ab6+confl` | `17384` |
| `analyze_conflict:for@2561` | `rd_ab9` | `1314` |
| `analyze_conflict:for@2569` | `rd_ab9` | `396` |
| `analyze_conflict:for@2575` | `rd_ab9` | `1901` |
| `analyze_conflict:for@2608` | `rd_ab15` | `2027` |
| `analyze_conflict:for@2590` | `rd_ab9` | `4260` |
| `analyze_conflict:for@2617` | `rd_ab9` | `1460` |
| `analyze_conflict:for@2621` | `rd_ab9` | `1468` |
| `analyze_conflict:for@2632` | `rd_ab9` | `452` |
| `analyze_conflict:for@2641` | `rd_ab10` | `426` |
| `pick_branch_var:entry` | `2*confl+rd_ab10+1` | `144` |
| `pick_branch_var:while@2659` | `rd_ab10` | `1463` |
| `peek_unassigned_top_act:entry` | `confl_x2` | `144` |
| `peek_unassigned_top_act:while@2672` | `rd_ab10` | `1463` |
| `snapshot_target_phase:entry` | `2*confl+rd_ab10+1` | `144` |
| `snapshot_target_phase:for@2687` | `rd_ab7` | `12266` |
| `clear_target_phase:entry` | `confl_x1` | `144` |
| `clear_target_phase:for@2707` | `wr_ab6` | `298` |
| `cdcl_solve:entry` | `confl_x1` | `18` |
| `cdcl_solve:for@2740` | `rd_ab10` | `625` |
| `cdcl_solve:for@2765` | `rd_ab10` | `625` |
| `cdcl_solve:for@2807` | `union(rd6,wr6)` | `622` |
| `cdcl_solve:while@2835` | `rd_ab10` | `3794` |
| `cdcl_solve:while@2713` | `2*confl+rd_ab10+1` | `19350` |
| `extract_word_from_table:entry` | `once_x24` | `56064` |
| `solve_kpin_one:entry` | `once_x1` | `33698` |

## 4. Declared Heuristics (`H1..H5`), Disjoint Holdout & Live Organizer Checks
- **`H1-b0-unobserved-independence`:** Conditioned on `CV_1[K]` (`k=220`), unobserved `u=36` bits `CV_1[U]` (explicitly zeroed in `cv1_masked`, verified invariant under all-36-bit flip in `blake3-r3-refc2-b1-struct`) are pseudorandom and independent of `cv_got[U]`, so `Pr[cv_got[U]==CV_1[U]]=2^-36`. Across all `28` Stage-B real `cv_got[U]` vs `cv1[U]` pairs replayed live in `blake3-r3-refc2-holdout-seq`: `min/mean/max = 12/17.6429/24` (`0` full 2-block matches, `sample_var=9.7937` vs `Bin(36,0.5)` `mean=18.0, var=9.0`, `z_mean=-0.6299`, `lag-1/2/4/8 = -0.1579/+0.0577/-0.0602/-0.1287`).
- **`H2-kpin-cdcl-sat-rate`:** On fresh real-IV `REF_c2` `CV_1[5]==0x99a9704a`, the `<=4 MiB` solver reaches a `512/512`-bit Block-1 collision within hard per-trial caps `B3_CAP_*` (frozen at `1.25x` Stage-A max; max Stage-B bank ratio `0.9637` across all 18 banks, binding near `~1.8M` conflicts alongside `B3_MAX_CONFLICTS=1800000`; any cap exceedance sets `g_trial_abort=1u` and exits cleanly as non-SAT) with probability `>= 0.609542`. Estimated solely on the disjoint Stage-B holdout (`28/32` verified SAT, `0` cap aborts, `1` `MAX_CONFLICTS` stop, `3` TO@600s, `0` ovf, `0` UNSAT; exact `CP99.9(28,32)=0.609542`, NOT pooled with Stage-A; `0` overlap in `b0` or `cv1`). Full `k=220` CDCL (`~400s`/trial in `-O2` C) exceeds the `20s` pure-Python sandbox limit; per `lane-evaluability-v1.md`, full-scale execution of an infeasible attack is not demanded, while ALL `28/28` Stage-B witnesses + ALL `32` outcomes + `256` fresh-seed `REF_c2` `digest-xor-mask` `0x000f` pairs execute live in `blake3-r3-refc2-holdout-seq`.
- **`H3-b0-counter-yield`:** Stepping `B3_MAX_B0=266401180368549508547` distinct 128-bit sequential-counter Block-0s hits `CV_1[5]==0x99a9704a` at rate `~2^-32` (`>= T=61412235936` hits; no unconditional `< 2^-256` single-seed tail is claimed).
- **`H4-phase-seed-rephase-and-tag`:** Fixed tag `(0x5d426903, 0x69420003)`, sequential counter, charged `flags=2` `phase_seed`, and zero-guarded `xorshift32` preserve diffusion and SAT rate without accessing `CV_1[U]`. Verified live: `blake3-r3-refc2-b1-struct` checks `flags=2` `phase_seed` invariance under flipping all `36` unobserved bits of `CV_1[U]` (`256/256` fresh `0x000f` pairs), and `blake3-r3-refc2-b0-cond` checks `avalanche=127.8`, `phase_seed=0.5046`, `xs_unique_min=512`.
- **`H5-full-scale-trial-dependence`:** Across the single-seed deterministic sequential-counter attack, successive `CV_1[5]` hits, solver outcomes, and `u`-bit closures exhibit sufficiently weak dependence for trial amplification to hold. Live `blake3-r3-refc2-b0-cond` (`262144` Block-0s, `256/256` fresh `0x000f` pairs, `6.730s`): `hit_lo8=1009`, Fano `V/M=1.1200`, `hit_lo16=3`, lag-1/2/4/8=`0.50124/0.49955/0.49985/0.49778`, `cond_u=0.4985`. Live `blake3-r3-refc2-holdout-seq` (`256/256` fresh `0x000f` pairs, `0.461s`, `all_28_ok=1`) replays all `28/28` Stage-B witnesses + `32`-outcome sequence (`11111111111111101011101111111101`, WW runs `R=9`, `E[R]=8.00`, `z=+0.8591`, lag-1/2/4/8=`-0.1521/+0.1810/+0.1837/-0.1905`, Stage-A `31/32` vs Stage-B `28/32` Fisher exact `p=0.3547`), noting honestly that Stage-B `idx=0..31` are disjoint mined `B_0`s (embedded `untrusted_participant_observations`), not `32` consecutive `cv[5]` hits from a single `2^68` scan.

### 4.1 Fixed-Bound `H1..H5` Sensitivity, Outcome Sequence & Cohort-Stationarity Table
All sensitivity rows keep the AST-counted Appendix A/B gate totals fixed (`G=39067846277559861448798458115`, `G_pre=87708779814361787323`, `D_3=20308`, `T=61412235936`, `u=36`, `TM=82.670208`, `#1` ref `=127.6906` -> `-45.021 b`; note: `verify_b3_r3_refc2_b1_struct.py` carries the v3 reference `G_BASE=38649510453527068702473007352`, `TM=82.654676`). Columns show exact `P(success)` at fixed `T` and scaled `TM` to restore `P=0.42`.
|Scenario|Param|`P(succ)`|`T_req/T`|`TM`|`dTM`|vs `#1`|
|---|---|---:|---:|---:|---:|---:|
|H2 baseline (`CP99.9`)|`p_sat=0.609542`|`0.420000`|`1.0000x`|`82.6700`|`+0.0000`|`-45.0206`|
|H2 stressed|`p_sat=0.500000`|`0.360349`|`1.2191x`|`82.9558`|`+0.2858`|`-44.7348`|
|H2 stressed|`p_sat=0.400000`|`0.300554`|`1.5239x`|`83.2777`|`+0.6077`|`-44.4129`|
|H2 stressed|`p_sat=0.300000`|`0.235168`|`2.0318x`|`83.6927`|`+1.0228`|`-43.9979`|
|H2 extreme (`6.1x`)|`p_sat=0.100000`|`0.085490`|`6.0954x`|`85.2777`|`+2.6077`|`-42.4129`|
|H5 clustering|`d=1.5x`|`0.304519`|`1.5000x`|`83.2549`|`+0.5850`|`-44.4357`|
|H5 clustering|`d=2.0x`|`0.238423`|`2.0000x`|`83.6700`|`+1.0000`|`-44.0206`|
|H5 clustering|`d=4.0x`|`0.127316`|`4.0000x`|`84.6700`|`+2.0000`|`-43.0206`|
|H1 closure (`1b`)|`p_close=2^-37`|`0.238423`|`2.0000x`|`83.6700`|`+1.0000`|`-44.0206`|
|H1 closure (`2b`)|`p_close=2^-38`|`0.127316`|`4.0000x`|`84.6700`|`+2.0000`|`-43.0206`|
- **Disjoint cohort stationarity & outcome sequence (`H2`/`H5`):** Stage-A calibration (`31/32` SAT, `1` TO@600s `idx=14`, `u_match` `11/17.3871/22`) vs disjoint Stage-B holdout (`28/32` SAT, non-SAT: idx=15:MAX_C, idx=17:TO@600s, idx=21:TO@600s, idx=30:TO@600s, `0` cap aborts, `u_match` `12/17.6429/24`, `sample_var=9.7937`, `z=-0.6299`, `lag-1/2/4/8=-0.1579/+0.0577/-0.0602/-0.1287`): Fisher exact two-sided `p=0.354671` (no cohort shift detected). Stage-B `32`-outcome sequence `11111111111111101011101111111101` achieves max possible runs `R=9` (`E[R]=8.0000`, `SD=1.1640`, `z=+0.8591`, zero adjacent non-SAT clustering) and `lag-1/2/4/8=-0.1521/+0.1810/+0.1837/-0.1905`.
- **Live organizer `digest-xor-mask` `0x000f` summary (`PYTHONHASHSEED=0==1`, total `.py` `31,956 B <= 65,536 B`):** `b0_cond` `256/256` (`0` no-pair, `0` repeated, `6.730s`), `holdout_seq` `256/256` (`0` no-pair, `0` repeated, `0.461s`, `all_28_ok=1`), `b1_struct` `256/256` (`0` no-pair, `0` repeated, `0.367s`, `ps_uflip_eq=1`, `pp_compat_ok=1`, `dm_perm_ok=1`). Note: `holdout_seq` JSONL SHA-256 `dd25e7ea0e1328d0...`.

## Appendix A: `b3_r3_refc2_selfcontained_v3.c`
```c
/* b3_r3_refc2_selfcontained_v3.c — Self-contained freestanding ISO C99
 * BLAKE3 r=3 REF_c2 ordinary-collision attack (<=4 MiB, mem_log2=22, 0 advice,
 * 0 preprocessing, 0 manual tick counters, 0 varshifts, 32-byte aligned static arrays).
 * Differential spec: (ka=0x1dd0, kb=0x2210, rx=0x2230), cv5=0x99a9704a. */
#include <stdint.h>
extern void independent_uniform_random256(uint32_t out[8]);
#define B3_A32 __attribute__((aligned(32)))

#ifndef B3_PURE_STABLE
#define B3_PURE_STABLE 0
#endif
#ifndef B3_INIT_STABLE
#define B3_INIT_STABLE 1
#endif
#ifndef B3_DO_REPHASE
#define B3_DO_REPHASE 1
#endif
#ifndef B3_INIT_PHASE
#define B3_INIT_PHASE 1
#endif
#ifndef B3_NO_SEED
#define B3_NO_SEED 1
#endif
#ifndef B3_NO_SHRINK
#define B3_NO_SHRINK 0
#endif
#ifndef B3_NO_BUMPR
#define B3_NO_BUMPR 0
#endif
#ifndef B3_NO_PROMO
#define B3_NO_PROMO 0
#endif
#ifndef B3_REST_SH
#define B3_REST_SH 10u
#endif
#ifndef B3_NO_REUSE
#define B3_NO_REUSE 0
#endif
#ifndef B3_MIN_STEPS
#define B3_MIN_STEPS 512u
#endif
#ifndef B3_NO_FAP
#define B3_NO_FAP 0
#endif
#ifndef B3_GL_MAX
#define B3_GL_MAX 20000u
#endif
#ifndef B3_GL_ADD
#define B3_GL_ADD 24000u
#endif
#ifndef B3_BIN_MAX
#define B3_BIN_MAX 8192u
#endif
#ifndef B3_TOT_MAX
#define B3_TOT_MAX 44000u
#endif
#ifndef B3_EV_LIM
#define B3_EV_LIM 480000u
#endif
#ifndef B3_GL_LIM
#define B3_GL_LIM 230000u
#endif
#ifndef B3_WIPE_CLS
#define B3_WIPE_CLS 60000u
#endif
#ifndef B3_TIER2_LBD
#define B3_TIER2_LBD 6u
#endif
#ifndef B3_TIER2_LEN
#define B3_TIER2_LEN 16u
#endif

#define B3_KA 0x1DD0u
#define B3_KB 0x2210u
#define B3_RX 0x2230u
#define B3_TAG_M2 0x5D426903u
#define B3_TAG_M3 0x69420003u
#ifndef B3_CV5_STAR
#define B3_CV5_STAR 0x99A9704Au
#endif
#define B3_DM_M2 (((uint32_t)B3_KA << 16) + (uint32_t)B3_KA)
#define B3_DM_M3 ((uint32_t)B3_KB << 16)
#define B3_DM_M11 (0u - ((uint32_t)B3_KA << 16))
#define B3_DM_M13 (0u - (uint32_t)B3_KA)
#define B3_KB32 ((uint32_t)B3_KB << 16)
#define B3_KA32 ((uint32_t)B3_KA << 16)
#define B3_RX32 ((uint32_t)B3_RX << 16)
#define B3_IV0 0x6A09E667u
#define B3_IV1 0xBB67AE85u
#define B3_IV2 0x3C6EF372u
#define B3_IV3 0xA54FF53Au
#define B3_IV4 0x510E527Fu
#define B3_IV5 0x9B05688Cu
#define B3_IV6 0x1F83D9ABu
#define B3_IV7 0x5BE0CD19u

/* === BEGIN_TUNABLE_PARAMS === */
#ifndef B3_PIN_BITS
#define B3_PIN_BITS 220u
#endif
#ifndef B3_U_BITS
#define B3_U_BITS (256u - B3_PIN_BITS)
#endif
#ifndef B3_PM0
#define B3_PM0 0x00000000u
#endif
#ifndef B3_PM1
#define B3_PM1 0xFFFFFFFFu
#endif
#ifndef B3_PM2
#define B3_PM2 0xFFFFF0FFu
#endif
#ifndef B3_PM3
#define B3_PM3 0xFFFFFFFFu
#endif
#ifndef B3_PM4
#define B3_PM4 0xFFFFFFFFu
#endif
#ifndef B3_PM5
#define B3_PM5 0xFFFFFFFFu
#endif
#ifndef B3_PM6
#define B3_PM6 0xFFFFFFFFu
#endif
#ifndef B3_PM7
#define B3_PM7 0xFFFFFFFFu
#endif
#ifndef B3_MAX_TRIALS_HI
#define B3_MAX_TRIALS_HI 0ULL
#endif
#ifndef B3_MAX_TRIALS_LO
#define B3_MAX_TRIALS_LO 61412235936ULL
#endif
#ifndef B3_MAX_B0_HI
#define B3_MAX_B0_HI 14ULL
#endif
#ifndef B3_MAX_B0_LO
#define B3_MAX_B0_LO 8146763336615785923ULL
#endif
#ifndef B3_MAX_SEEDS
#define B3_MAX_SEEDS 1u
#endif
#ifndef B3_MAX_CONFLICTS
#define B3_MAX_CONFLICTS 1800000u
#endif
#ifndef B3_CAP_RD_AB6
#define B3_CAP_RD_AB6 9041046519ULL
#endif
#ifndef B3_CAP_WR_AB6
#define B3_CAP_WR_AB6 1547518103ULL
#endif
#ifndef B3_CAP_RD_AB7
#define B3_CAP_RD_AB7 30262851593ULL
#endif
#ifndef B3_CAP_WR_AB7
#define B3_CAP_WR_AB7 4860825640ULL
#endif
#ifndef B3_CAP_RD_AB8
#define B3_CAP_RD_AB8 1268831215ULL
#endif
#ifndef B3_CAP_WR_AB8
#define B3_CAP_WR_AB8 4096ULL
#endif
#ifndef B3_CAP_RD_AB9
#define B3_CAP_RD_AB9 12410059897ULL
#endif
#ifndef B3_CAP_WR_AB9
#define B3_CAP_WR_AB9 4478655694ULL
#endif
#ifndef B3_CAP_RD_AB10
#define B3_CAP_RD_AB10 25726089504ULL
#endif
#ifndef B3_CAP_WR_AB10
#define B3_CAP_WR_AB10 5291928165ULL
#endif
#ifndef B3_CAP_RD_AB11
#define B3_CAP_RD_AB11 4148541154ULL
#endif
#ifndef B3_CAP_WR_AB11
#define B3_CAP_WR_AB11 1932359595ULL
#endif
#ifndef B3_CAP_RD_AB12
#define B3_CAP_RD_AB12 13103870770ULL
#endif
#ifndef B3_CAP_WR_AB12
#define B3_CAP_WR_AB12 2081580228ULL
#endif
#ifndef B3_CAP_RD_AB14
#define B3_CAP_RD_AB14 10230787390ULL
#endif
#ifndef B3_CAP_WR_AB14
#define B3_CAP_WR_AB14 3326964710ULL
#endif
#ifndef B3_CAP_RD_AB15
#define B3_CAP_RD_AB15 7143851012ULL
#endif
#ifndef B3_CAP_WR_AB15
#define B3_CAP_WR_AB15 2111112750ULL
#endif
/* === END_TUNABLE_PARAMS === */

#define B3_PC8(x) (((x)&1u)+(((x)>>1)&1u)+(((x)>>2)&1u)+(((x)>>3)&1u)+(((x)>>4)&1u)+(((x)>>5)&1u)+(((x)>>6)&1u)+(((x)>>7)&1u))
#define B3_PC32(x) (B3_PC8(x)+B3_PC8((x)>>8)+B3_PC8((x)>>16)+B3_PC8((x)>>24))
#define B3_PM_SUM (B3_PC32(B3_PM0)+B3_PC32(B3_PM1)+B3_PC32(B3_PM2)+B3_PC32(B3_PM3)+B3_PC32(B3_PM4)+B3_PC32(B3_PM5)+B3_PC32(B3_PM6)+B3_PC32(B3_PM7))
typedef char _b3_pm_sum_ok[(B3_PM_SUM == B3_PIN_BITS) ? 1 : -1];
typedef char _b3_pm5_ok[(B3_PM5 == 0xFFFFFFFFu) ? 1 : -1];
typedef char _b3_u_ok[((B3_PIN_BITS + B3_U_BITS) == 256u) ? 1 : -1];
typedef char _b3_seeds_ok[(B3_MAX_SEEDS >= 1u && B3_MAX_SEEDS <= 1024u) ? 1 : -1];
#define VAR_CAP         16384u
#define LIT_CAP         32768u
#define TLIM_CAP         2048u
#define GATE_CAP        16384u
#define G3_CAP           8192u
#define G4_CAP           4096u
#define VG_LO_CAP       32768u
#define VG_HI_CAP       16384u
#define VG_CAP          49152u
#define LEARNT_CLS_CAP  65535u
#define EV_POOL_A_CAP  524288u
#define EV_POOL_B_CAP  262144u
#define LEARNT_POOL_CAP 786432u
#define GLUE_POOL_CAP  262144u
#define LEARNT_TMP_CAP   8192u
#define WATCH_SLOT_CAP 131070u
#define LIT_F      0u
#define LIT_T      1u
#define LIT_NONE   0xFFFFu
#define RSN_NONE   0xFFFFFFFFu
#define RSN_MAJ    0x40000000u
#define RSN_LEARNT 0x80000000u
#define RK_NONE     0u
#define RK_GATE     1u
#define RK_GATE_MAJ 2u
#define RK_LEARNT   3u
#define W_NONE     0x1FFFFu
#define H_NONE     0xFFFFu
#define IS_BIN_FLAG     0x80000000u
#define OFF_IDX_MASK    0x0007FFFFu
#define OFF_LEN_SHIFT   19u
#define CLS_LEN_MASK    0x03FFu
#define OFF_PID_SHIFT   29u
#define OFF_PID_MASK    0x60000000u
#define PID_EVA         0u
#define PID_EVB         1u
#define PID_GLUE        2u
#define PACK_OFF(pid, off, len) (((uint32_t)(off) & OFF_IDX_MASK) | (((uint32_t)(len) & CLS_LEN_MASK) << OFF_LEN_SHIFT) | (((uint32_t)(pid) & 3u) << OFF_PID_SHIFT))
#define OFF_GET_IDX(o)  ((uint32_t)((o) & OFF_IDX_MASK))
#define OFF_GET_PID(o)  ((uint32_t)(((o) >> OFF_PID_SHIFT) & 3u))
#define OFF_GET_LEN(o)  ((uint32_t)(((o) >> OFF_LEN_SHIFT) & CLS_LEN_MASK))
#define IS_GLUE_OFF(o)  (!((o) & IS_BIN_FLAG) && OFF_GET_PID(o) == PID_GLUE)
#define META_LBD_MASK   0x0Fu
#define META_USED_SHIFT 4u
#define META_USED_MASK  0x30u
#define PACK_META_U(lbd, u) ((uint8_t)((((lbd) > 15u ? 15u : (lbd)) & 0x0Fu) | (((u) & 3u) << META_USED_SHIFT)))
#define EV_CNT_OFF     896u
#define EV_LIT_OFF     928u
#define GL_CNT_OFF     960u
#define GL_LIT_OFF     992u
#define SHRINK_CLR_OFF (LEARNT_TMP_CAP - 512u)
#define MIN_STK_OFF    (LEARNT_TMP_CAP - 256u)
#define GK_BIN   0u
#define GK_XOR2  1u
#define GK_AND2  2u
#define GK_FA    3u
#define GK_XOR4  4u
#define GK_LM_EQ 5u
#define GK_TERN  6u
#define GK_MAJ3  7u
static uint32_t g_seen[512u] B3_A32;
static uint32_t g_phase[512u] B3_A32;
static uint32_t g_best_phase[512u] B3_A32;
static uint32_t g_best_valid[512u] B3_A32;
static uint16_t g_msg_cv_lit[1024u] B3_A32;
static uint32_t g_assign[1024u] B3_A32;
static uint16_t g_trail_lim[2048u] B3_A32;
static uint32_t g_rkind[1024u] B3_A32;
static uint32_t g_l_whead_b16[1024u] B3_A32;
static uint16_t g_g4[4096u] B3_A32;
static uint16_t g_g3[8192u] B3_A32;
static uint16_t g_learnt_tmp[8192u] B3_A32;
static uint32_t g_l_wnext_b16[4096u] B3_A32;
static uint16_t g_level[16384u] B3_A32;
static uint16_t g_reason[16384u] B3_A32;
static uint16_t g_tpos[16384u] B3_A32;
static uint16_t g_trail[16384u] B3_A32;
static uint16_t g_act[16384u] B3_A32;
static uint16_t g_heap[16384u] B3_A32;
static uint16_t g_hpos[16384u] B3_A32;
static uint16_t g_g0[16384u] B3_A32;
static uint16_t g_g1[16384u] B3_A32;
static uint16_t g_g2[16384u] B3_A32;
static uint16_t g_vg_head[16384u] B3_A32;
static uint16_t g_vg_list_hi[16384u] B3_A32;
static uint16_t g_l_whead_lo[32768u] B3_A32;
static uint16_t g_vg_list_lo[32768u] B3_A32;
static uint8_t g_l_meta[65536u] B3_A32;
static uint32_t g_l_off_lo[32768u] B3_A32;
static uint32_t g_l_off_hi[32768u] B3_A32;
static uint16_t g_l_wnext_lo[65536u] B3_A32;
static uint16_t g_l_wnext_hi[65536u] B3_A32;
static uint16_t g_glue_pool[262144u] B3_A32;
static uint16_t g_l_pool_b[262144u] B3_A32;
static uint16_t g_l_pool[524288u] B3_A32;
typedef char _al_g_seen[(sizeof(g_seen) % 32u == 0u && sizeof(g_seen) == (32u << 6u)) ? 1 : -1];
typedef char _al_g_phase[(sizeof(g_phase) % 32u == 0u && sizeof(g_phase) == (32u << 6u)) ? 1 : -1];
typedef char _al_g_best_phase[(sizeof(g_best_phase) % 32u == 0u && sizeof(g_best_phase) == (32u << 6u)) ? 1 : -1];
typedef char _al_g_best_valid[(sizeof(g_best_valid) % 32u == 0u && sizeof(g_best_valid) == (32u << 6u)) ? 1 : -1];
typedef char _al_g_msg_cv_lit[(sizeof(g_msg_cv_lit) % 32u == 0u && sizeof(g_msg_cv_lit) == (32u << 6u)) ? 1 : -1];
typedef char _al_g_assign[(sizeof(g_assign) % 32u == 0u && sizeof(g_assign) == (32u << 7u)) ? 1 : -1];
typedef char _al_g_trail_lim[(sizeof(g_trail_lim) % 32u == 0u && sizeof(g_trail_lim) == (32u << 7u)) ? 1 : -1];
typedef char _al_g_rkind[(sizeof(g_rkind) % 32u == 0u && sizeof(g_rkind) == (32u << 7u)) ? 1 : -1];
typedef char _al_g_l_whead_b16[(sizeof(g_l_whead_b16) % 32u == 0u && sizeof(g_l_whead_b16) == (32u << 7u)) ? 1 : -1];
typedef char _al_g_g4[(sizeof(g_g4) % 32u == 0u && sizeof(g_g4) == (32u << 8u)) ? 1 : -1];
typedef char _al_g_g3[(sizeof(g_g3) % 32u == 0u && sizeof(g_g3) == (32u << 9u)) ? 1 : -1];
typedef char _al_g_learnt_tmp[(sizeof(g_learnt_tmp) % 32u == 0u && sizeof(g_learnt_tmp) == (32u << 9u)) ? 1 : -1];
typedef char _al_g_l_wnext_b16[(sizeof(g_l_wnext_b16) % 32u == 0u && sizeof(g_l_wnext_b16) == (32u << 9u)) ? 1 : -1];
typedef char _al_g_level[(sizeof(g_level) % 32u == 0u && sizeof(g_level) == (32u << 10u)) ? 1 : -1];
typedef char _al_g_reason[(sizeof(g_reason) % 32u == 0u && sizeof(g_reason) == (32u << 10u)) ? 1 : -1];
typedef char _al_g_tpos[(sizeof(g_tpos) % 32u == 0u && sizeof(g_tpos) == (32u << 10u)) ? 1 : -1];
typedef char _al_g_trail[(sizeof(g_trail) % 32u == 0u && sizeof(g_trail) == (32u << 10u)) ? 1 : -1];
typedef char _al_g_act[(sizeof(g_act) % 32u == 0u && sizeof(g_act) == (32u << 10u)) ? 1 : -1];
typedef char _al_g_heap[(sizeof(g_heap) % 32u == 0u && sizeof(g_heap) == (32u << 10u)) ? 1 : -1];
typedef char _al_g_hpos[(sizeof(g_hpos) % 32u == 0u && sizeof(g_hpos) == (32u << 10u)) ? 1 : -1];
typedef char _al_g_g0[(sizeof(g_g0) % 32u == 0u && sizeof(g_g0) == (32u << 10u)) ? 1 : -1];
typedef char _al_g_g1[(sizeof(g_g1) % 32u == 0u && sizeof(g_g1) == (32u << 10u)) ? 1 : -1];
typedef char _al_g_g2[(sizeof(g_g2) % 32u == 0u && sizeof(g_g2) == (32u << 10u)) ? 1 : -1];
typedef char _al_g_vg_head[(sizeof(g_vg_head) % 32u == 0u && sizeof(g_vg_head) == (32u << 10u)) ? 1 : -1];
typedef char _al_g_vg_list_hi[(sizeof(g_vg_list_hi) % 32u == 0u && sizeof(g_vg_list_hi) == (32u << 10u)) ? 1 : -1];
typedef char _al_g_l_whead_lo[(sizeof(g_l_whead_lo) % 32u == 0u && sizeof(g_l_whead_lo) == (32u << 11u)) ? 1 : -1];
typedef char _al_g_vg_list_lo[(sizeof(g_vg_list_lo) % 32u == 0u && sizeof(g_vg_list_lo) == (32u << 11u)) ? 1 : -1];
typedef char _al_g_l_meta[(sizeof(g_l_meta) % 32u == 0u && sizeof(g_l_meta) == (32u << 11u)) ? 1 : -1];
typedef char _al_g_l_off_lo[(sizeof(g_l_off_lo) % 32u == 0u && sizeof(g_l_off_lo) == (32u << 12u)) ? 1 : -1];
typedef char _al_g_l_off_hi[(sizeof(g_l_off_hi) % 32u == 0u && sizeof(g_l_off_hi) == (32u << 12u)) ? 1 : -1];
typedef char _al_g_l_wnext_lo[(sizeof(g_l_wnext_lo) % 32u == 0u && sizeof(g_l_wnext_lo) == (32u << 12u)) ? 1 : -1];
typedef char _al_g_l_wnext_hi[(sizeof(g_l_wnext_hi) % 32u == 0u && sizeof(g_l_wnext_hi) == (32u << 12u)) ? 1 : -1];
typedef char _al_g_glue_pool[(sizeof(g_glue_pool) % 32u == 0u && sizeof(g_glue_pool) == (32u << 14u)) ? 1 : -1];
typedef char _al_g_l_pool_b[(sizeof(g_l_pool_b) % 32u == 0u && sizeof(g_l_pool_b) == (32u << 14u)) ? 1 : -1];
typedef char _al_g_l_pool[(sizeof(g_l_pool) % 32u == 0u && sizeof(g_l_pool) == (32u << 15u)) ? 1 : -1];
#define STATIC_ARENA_BYTES (sizeof(g_seen) + sizeof(g_phase) + sizeof(g_best_phase) + sizeof(g_best_valid) + sizeof(g_msg_cv_lit) + sizeof(g_assign) + sizeof(g_trail_lim) + sizeof(g_rkind) + sizeof(g_l_whead_b16) + sizeof(g_g4) + sizeof(g_g3) + sizeof(g_learnt_tmp) + sizeof(g_l_wnext_b16) + sizeof(g_level) + sizeof(g_reason) + sizeof(g_tpos) + sizeof(g_trail) + sizeof(g_act) + sizeof(g_heap) + sizeof(g_hpos) + sizeof(g_g0) + sizeof(g_g1) + sizeof(g_g2) + sizeof(g_vg_head) + sizeof(g_vg_list_hi) + sizeof(g_l_whead_lo) + sizeof(g_vg_list_lo) + sizeof(g_l_meta) + sizeof(g_l_off_lo) + sizeof(g_l_off_hi) + sizeof(g_l_wnext_lo) + sizeof(g_l_wnext_hi) + sizeof(g_glue_pool) + sizeof(g_l_pool_b) + sizeof(g_l_pool))
typedef char _arena_fits_4mib[(STATIC_ARENA_BYTES <= 3400000u) ? 1 : -1];
static uint64_t g_b0_hi, g_b0_lo;
static uint64_t g_trials_hi, g_trials_lo;
static uint64_t g_verify_hi, g_verify_lo;
static uint64_t g_rd_ab6_left,  g_wr_ab6_left;
static uint64_t g_rd_ab7_left,  g_wr_ab7_left;
static uint64_t g_rd_ab8_left,  g_wr_ab8_left;
static uint64_t g_rd_ab9_left,  g_wr_ab9_left;
static uint64_t g_rd_ab10_left, g_wr_ab10_left;
static uint64_t g_rd_ab11_left, g_wr_ab11_left;
static uint64_t g_rd_ab12_left, g_wr_ab12_left;
static uint64_t g_rd_ab14_left, g_wr_ab14_left;
static uint64_t g_rd_ab15_left, g_wr_ab15_left;
static uint32_t g_nvars;
static uint32_t g_ngates;
static uint32_t g_n_fa;
static uint32_t g_n_4pin;
static uint32_t g_nvg;
static uint32_t g_l_ncls;
static uint32_t g_l_pool_top;
static uint32_t g_ev_b_top;
static uint32_t g_glue_top;
static uint32_t g_glue_cls;
static uint32_t g_trail_top;
static uint32_t g_best_trail;
static uint32_t g_max_trail;
static uint32_t g_next_rephase;
static uint32_t g_rephase_span;
static uint32_t g_rephase_mode;
static uint64_t g_stat_sum_len;
static uint64_t g_stat_sum_lbd;
static uint32_t g_qhead;
static uint32_t g_dlevel;
static uint32_t g_act_inc;
static uint32_t g_act_inc_q8;
static uint32_t g_max_act;
static uint32_t g_heap_size;
static uint32_t g_conflicts;
static uint32_t g_stable_mode, g_mode_next_switch, g_mode_span;
static uint32_t g_sluby_u, g_sluby_v, g_next_srest;
static uint32_t g_lbd_fast, g_lbd_slow, g_confl_since_rest;
static uint32_t g_propagations;
static uint32_t g_decisions;
static uint32_t g_restarts;
static uint32_t g_l_wipes;
static uint32_t g_phase_seed;
static uint8_t  g_unsat_root;
static uint8_t  g_trial_abort;
static uint8_t  g_build_overflow;
uint32_t g_out_b0_0,  g_out_b0_1,  g_out_b0_2,  g_out_b0_3,  g_out_b0_4,  g_out_b0_5,  g_out_b0_6,  g_out_b0_7;
uint32_t g_out_b0_8,  g_out_b0_9,  g_out_b0_10, g_out_b0_11, g_out_b0_12, g_out_b0_13, g_out_b0_14, g_out_b0_15;
uint32_t g_out_m1a_0, g_out_m1a_1, g_out_m1a_2, g_out_m1a_3, g_out_m1a_4, g_out_m1a_5, g_out_m1a_6, g_out_m1a_7;
uint32_t g_out_m1a_8, g_out_m1a_9, g_out_m1a_10, g_out_m1a_11, g_out_m1a_12, g_out_m1a_13, g_out_m1a_14, g_out_m1a_15;
uint32_t g_out_m1b_0, g_out_m1b_1, g_out_m1b_2, g_out_m1b_3, g_out_m1b_4, g_out_m1b_5, g_out_m1b_6, g_out_m1b_7;
uint32_t g_out_m1b_8, g_out_m1b_9, g_out_m1b_10, g_out_m1b_11, g_out_m1b_12, g_out_m1b_13, g_out_m1b_14, g_out_m1b_15;
#define TOTAL_BSS_BYTES (STATIC_ARENA_BYTES + 192u + 8u + 32u)
#define LVEC_BASE_OFF 49152u
#define LV_AT(n) (LVEC_BASE_OFF + ((uint32_t)(n) << 5))
#define LV_SA(i) LV_AT(i)
#define LV_SB(i) LV_AT(16u + (uint32_t)(i))
#define LV_DS(i) LV_AT(32u + (uint32_t)(i))
#define LV_MA(i) LV_AT(48u + (uint32_t)(i))
#define LV_MB(i) LV_AT(64u + (uint32_t)(i))
#define LV_DM(i) LV_AT(80u + (uint32_t)(i))
#define LV_PMA(i) LV_AT(96u + (uint32_t)(i))
#define LV_PMB(i) LV_AT(112u + (uint32_t)(i))
#define LV_PDM(i) LV_AT(128u + (uint32_t)(i))
#define LV_TMP_V1 LV_AT(144u)
#define LV_TMP_V2 LV_AT(145u)
#define LV_TMP_V3 LV_AT(146u)
#define LV_TMP_CA LV_AT(147u)
#define LV_TMP_CB LV_AT(148u)
#define LV_GA_A1 LV_AT(149u)
#define LV_GA_D1 LV_AT(150u)
#define LV_GA_C1 LV_AT(151u)
#define LV_GA_B1 LV_AT(152u)
#define LV_GA_A2 LV_AT(153u)
#define LV_GA_D2 LV_AT(154u)
#define LV_GA_C2 LV_AT(155u)
#define LV_GA_B2 LV_AT(156u)
#define LV_GB_A1 LV_AT(157u)
#define LV_GB_D1 LV_AT(158u)
#define LV_GB_C1 LV_AT(159u)
#define LV_GB_B1 LV_AT(160u)
#define LV_GB_A2 LV_AT(161u)
#define LV_GB_D2 LV_AT(162u)
#define LV_GB_C2 LV_AT(163u)
#define LV_GB_B2 LV_AT(164u)
#define LV_GD_A1 LV_AT(165u)
#define LV_GD_D1 LV_AT(166u)
#define LV_GD_C1 LV_AT(167u)
#define LV_GD_B1 LV_AT(168u)
#define LV_GD_A2 LV_AT(169u)
#define LV_GD_D2 LV_AT(170u)
#define LV_GD_C2 LV_AT(171u)
#define LV_GD_B2 LV_AT(172u)
#define LV_T1A LV_AT(173u)
#define LV_T1B LV_AT(174u)
#define LV_DT1 LV_AT(175u)
#define LV_T2A LV_AT(176u)
#define LV_T2B LV_AT(177u)
#define LV_DT2 LV_AT(178u)
typedef char _lvec_fits[(LV_AT(179u) <= 524288u) ? 1 : -1];
#define TOTAL_BSS_BYTES (STATIC_ARENA_BYTES + 192u + 8u + 32u)
typedef char _total_bss_fits_4mib[(TOTAL_BSS_BYTES <= 3410000u) ? 1 : -1];
#define DEF_RD_B(ARR, CAP, TYPE, CTR) \
static inline TYPE rd_##ARR(uint32_t i) { \
    if (g_trial_abort || CTR == 0u || i >= (CAP)) { g_trial_abort = 1u; return (TYPE)0; } \
    CTR--; return ARR[i]; \
}
#define DEF_WR_B(ARR, CAP, TYPE, CTR) \
static inline void wr_##ARR(uint32_t i, TYPE v) { \
    if (g_trial_abort || CTR == 0u || i >= (CAP)) { g_trial_abort = 1u; return; } \
    CTR--; ARR[i] = v; \
}
DEF_RD_B(g_seen, 512u, uint32_t, g_rd_ab6_left)
DEF_WR_B(g_seen, 512u, uint32_t, g_wr_ab6_left)
DEF_RD_B(g_phase, 512u, uint32_t, g_rd_ab6_left)
DEF_WR_B(g_phase, 512u, uint32_t, g_wr_ab6_left)
DEF_RD_B(g_best_phase, 512u, uint32_t, g_rd_ab6_left)
DEF_WR_B(g_best_phase, 512u, uint32_t, g_wr_ab6_left)
DEF_RD_B(g_best_valid, 512u, uint32_t, g_rd_ab6_left)
DEF_WR_B(g_best_valid, 512u, uint32_t, g_wr_ab6_left)
DEF_RD_B(g_msg_cv_lit, 1024u, uint16_t, g_rd_ab6_left)
DEF_WR_B(g_msg_cv_lit, 1024u, uint16_t, g_wr_ab6_left)
DEF_RD_B(g_assign, 1024u, uint32_t, g_rd_ab7_left)
DEF_WR_B(g_assign, 1024u, uint32_t, g_wr_ab7_left)
DEF_RD_B(g_trail_lim, 2048u, uint16_t, g_rd_ab7_left)
DEF_WR_B(g_trail_lim, 2048u, uint16_t, g_wr_ab7_left)
DEF_RD_B(g_rkind, 1024u, uint32_t, g_rd_ab7_left)
DEF_WR_B(g_rkind, 1024u, uint32_t, g_wr_ab7_left)
DEF_RD_B(g_l_whead_b16, 1024u, uint32_t, g_rd_ab7_left)
DEF_WR_B(g_l_whead_b16, 1024u, uint32_t, g_wr_ab7_left)
DEF_RD_B(g_g4, 4096u, uint16_t, g_rd_ab8_left)
DEF_WR_B(g_g4, 4096u, uint16_t, g_wr_ab8_left)
DEF_RD_B(g_g3, 8192u, uint16_t, g_rd_ab9_left)
DEF_WR_B(g_g3, 8192u, uint16_t, g_wr_ab9_left)
DEF_RD_B(g_learnt_tmp, 8192u, uint16_t, g_rd_ab9_left)
DEF_WR_B(g_learnt_tmp, 8192u, uint16_t, g_wr_ab9_left)
DEF_RD_B(g_l_wnext_b16, 4096u, uint32_t, g_rd_ab9_left)
DEF_WR_B(g_l_wnext_b16, 4096u, uint32_t, g_wr_ab9_left)
DEF_RD_B(g_level, 16384u, uint16_t, g_rd_ab10_left)
DEF_WR_B(g_level, 16384u, uint16_t, g_wr_ab10_left)
DEF_RD_B(g_reason, 16384u, uint16_t, g_rd_ab10_left)
DEF_WR_B(g_reason, 16384u, uint16_t, g_wr_ab10_left)
DEF_RD_B(g_tpos, 16384u, uint16_t, g_rd_ab10_left)
DEF_WR_B(g_tpos, 16384u, uint16_t, g_wr_ab10_left)
DEF_RD_B(g_trail, 16384u, uint16_t, g_rd_ab10_left)
DEF_WR_B(g_trail, 16384u, uint16_t, g_wr_ab10_left)
DEF_RD_B(g_act, 16384u, uint16_t, g_rd_ab10_left)
DEF_WR_B(g_act, 16384u, uint16_t, g_wr_ab10_left)
DEF_RD_B(g_heap, 16384u, uint16_t, g_rd_ab10_left)
DEF_WR_B(g_heap, 16384u, uint16_t, g_wr_ab10_left)
DEF_RD_B(g_hpos, 16384u, uint16_t, g_rd_ab10_left)
DEF_WR_B(g_hpos, 16384u, uint16_t, g_wr_ab10_left)
DEF_RD_B(g_g0, 16384u, uint16_t, g_rd_ab10_left)
DEF_WR_B(g_g0, 16384u, uint16_t, g_wr_ab10_left)
DEF_RD_B(g_g1, 16384u, uint16_t, g_rd_ab10_left)
DEF_WR_B(g_g1, 16384u, uint16_t, g_wr_ab10_left)
DEF_RD_B(g_g2, 16384u, uint16_t, g_rd_ab10_left)
DEF_WR_B(g_g2, 16384u, uint16_t, g_wr_ab10_left)
DEF_RD_B(g_vg_head, 16384u, uint16_t, g_rd_ab10_left)
DEF_WR_B(g_vg_head, 16384u, uint16_t, g_wr_ab10_left)
DEF_RD_B(g_vg_list_hi, 16384u, uint16_t, g_rd_ab10_left)
DEF_WR_B(g_vg_list_hi, 16384u, uint16_t, g_wr_ab10_left)
DEF_RD_B(g_l_whead_lo, 32768u, uint16_t, g_rd_ab11_left)
DEF_WR_B(g_l_whead_lo, 32768u, uint16_t, g_wr_ab11_left)
DEF_RD_B(g_vg_list_lo, 32768u, uint16_t, g_rd_ab11_left)
DEF_WR_B(g_vg_list_lo, 32768u, uint16_t, g_wr_ab11_left)
DEF_RD_B(g_l_meta, 65536u, uint8_t, g_rd_ab11_left)
DEF_WR_B(g_l_meta, 65536u, uint8_t, g_wr_ab11_left)
DEF_RD_B(g_l_off_lo, 32768u, uint32_t, g_rd_ab12_left)
DEF_WR_B(g_l_off_lo, 32768u, uint32_t, g_wr_ab12_left)
DEF_RD_B(g_l_off_hi, 32768u, uint32_t, g_rd_ab12_left)
DEF_WR_B(g_l_off_hi, 32768u, uint32_t, g_wr_ab12_left)
DEF_RD_B(g_l_wnext_lo, 65536u, uint16_t, g_rd_ab12_left)
DEF_WR_B(g_l_wnext_lo, 65536u, uint16_t, g_wr_ab12_left)
DEF_RD_B(g_l_wnext_hi, 65536u, uint16_t, g_rd_ab12_left)
DEF_WR_B(g_l_wnext_hi, 65536u, uint16_t, g_wr_ab12_left)
DEF_RD_B(g_glue_pool, 262144u, uint16_t, g_rd_ab14_left)
DEF_WR_B(g_glue_pool, 262144u, uint16_t, g_wr_ab14_left)
DEF_RD_B(g_l_pool_b, 262144u, uint16_t, g_rd_ab14_left)
DEF_WR_B(g_l_pool_b, 262144u, uint16_t, g_wr_ab14_left)
DEF_RD_B(g_l_pool, 524288u, uint16_t, g_rd_ab15_left)
DEF_WR_B(g_l_pool, 524288u, uint16_t, g_wr_ab15_left)
static inline uint32_t pin_mask_word(uint32_t i) {
    if (i == 0u) return B3_PM0;
    if (i == 1u) return B3_PM1;
    if (i == 2u) return B3_PM2;
    if (i == 3u) return B3_PM3;
    if (i == 4u) return B3_PM4;
    if (i == 5u) return B3_PM5;
    if (i == 6u) return B3_PM6;
    return B3_PM7;
}
static inline uint32_t shl_amt32(uint32_t v, uint32_t s) {
    v = (s & 1u) ? (v << 1) : v;
    v = (s & 2u) ? (v << 2) : v;
    v = (s & 4u) ? (v << 4) : v;
    v = (s & 8u) ? (v << 8) : v;
    v = (s & 16u) ? (v << 16) : v;
    return v;
}
static inline uint32_t shr_amt32(uint32_t v, uint32_t s) {
    v = (s & 1u) ? (v >> 1) : v;
    v = (s & 2u) ? (v >> 2) : v;
    v = (s & 4u) ? (v >> 4) : v;
    v = (s & 8u) ? (v >> 8) : v;
    v = (s & 16u) ? (v >> 16) : v;
    return v;
}
static inline uint32_t shl1_32(uint32_t s) { return shl_amt32(1u, s); }
static inline uint32_t bit_at32(uint32_t v, uint32_t s) { return shr_amt32(v, s) & 1u; }
static inline uint16_t shl1_16(uint32_t s) {
    uint32_t x = 1u;
    x = (s & 1u) ? (x << 1) : x;
    x = (s & 2u) ? (x << 2) : x;
    x = (s & 4u) ? (x << 4) : x;
    x = (s & 8u) ? (x << 8) : x;
    return (uint16_t)x;
}
#define ROR32(x, n) (((x) >> (n)) | ((x) << (32u - (n))))
static inline void b3_g(uint32_t v[16], uint32_t a, uint32_t b, uint32_t c, uint32_t d, uint32_t x, uint32_t y) {
  v[a] += v[b] + x; v[d] = ROR32(v[d] ^ v[a], 16u);
  v[c] += v[d];     v[b] = ROR32(v[b] ^ v[c], 12u);
  v[a] += v[b] + y; v[d] = ROR32(v[d] ^ v[a], 8u);
  v[c] += v[d];     v[b] = ROR32(v[b] ^ v[c], 7u);
}
static void blake3_r3_compress(const uint32_t cv[8], const uint32_t m[16],
          uint32_t ctr_lo, uint32_t ctr_hi, uint32_t blen,
          uint32_t flags, uint32_t out[8]) {
  uint32_t v[16], w[16], p[16];
  uint32_t i, r;
  for (i = 0u; i < 8u; i++) v[i] = cv[i];
  v[8] = B3_IV0; v[9] = B3_IV1; v[10] = B3_IV2; v[11] = B3_IV3;
  v[12] = ctr_lo; v[13] = ctr_hi; v[14] = blen; v[15] = flags;
  for (i = 0u; i < 16u; i++) w[i] = m[i];
  for (r = 0u; r < 3u; r++) {
    b3_g(v, 0, 4,  8, 12, w[ 0], w[ 1]);
    b3_g(v, 1, 5,  9, 13, w[ 2], w[ 3]);
    b3_g(v, 2, 6, 10, 14, w[ 4], w[ 5]);
    b3_g(v, 3, 7, 11, 15, w[ 6], w[ 7]);
    b3_g(v, 0, 5, 10, 15, w[ 8], w[ 9]);
    b3_g(v, 1, 6, 11, 12, w[10], w[11]);
    b3_g(v, 2, 7,  8, 13, w[12], w[13]);
    b3_g(v, 3, 4,  9, 14, w[14], w[15]);
    if (r < 2u) {
      p[ 0] = w[ 2]; p[ 1] = w[ 6]; p[ 2] = w[ 3]; p[ 3] = w[10];
      p[ 4] = w[ 7]; p[ 5] = w[ 0]; p[ 6] = w[ 4]; p[ 7] = w[13];
      p[ 8] = w[ 1]; p[ 9] = w[11]; p[10] = w[12]; p[11] = w[ 5];
      p[12] = w[ 9]; p[13] = w[14]; p[14] = w[15]; p[15] = w[ 8];
      for (i = 0u; i < 16u; i++) w[i] = p[i];
    }
  }
  for (i = 0u; i < 8u; i++) out[i] = v[i] ^ v[i + 8u];
}
static void reset_trial_budgets(void) {
  g_rd_ab6_left = B3_CAP_RD_AB6; g_wr_ab6_left = B3_CAP_WR_AB6;
  g_rd_ab7_left = B3_CAP_RD_AB7; g_wr_ab7_left = B3_CAP_WR_AB7;
  g_rd_ab8_left = B3_CAP_RD_AB8; g_wr_ab8_left = B3_CAP_WR_AB8;
  g_rd_ab9_left = B3_CAP_RD_AB9; g_wr_ab9_left = B3_CAP_WR_AB9;
  g_rd_ab10_left = B3_CAP_RD_AB10; g_wr_ab10_left = B3_CAP_WR_AB10;
  g_rd_ab11_left = B3_CAP_RD_AB11; g_wr_ab11_left = B3_CAP_WR_AB11;
  g_rd_ab12_left = B3_CAP_RD_AB12; g_wr_ab12_left = B3_CAP_WR_AB12;
  g_rd_ab14_left = B3_CAP_RD_AB14; g_wr_ab14_left = B3_CAP_WR_AB14;
  g_rd_ab15_left = B3_CAP_RD_AB15; g_wr_ab15_left = B3_CAP_WR_AB15;
  g_trial_abort = 0u;
}
static void init_verify_budget(void) {
  uint64_t lo = B3_MAX_TRIALS_LO, hi = B3_MAX_TRIALS_HI;
  uint64_t s_lo = 0ULL, s_hi = 0ULL, k;
  for (k = 0ULL; k < (uint64_t)(3u * B3_MAX_SEEDS); k++) {
    uint64_t nlo = s_lo + lo;
    uint64_t c = (nlo < s_lo) ? 1ULL : 0ULL;
    s_lo = nlo;
    s_hi += hi + c;
  }
  s_lo += 3ULL;
  if (s_lo < 3ULL) s_hi += 1ULL;
  g_verify_lo = s_lo;
  g_verify_hi = s_hi;
}
static inline uint32_t rd_loff(uint32_t cid) {
  if (cid < 32768u) return rd_g_l_off_lo(cid);
  return rd_g_l_off_hi(cid - 32768u);
}
static inline void wr_loff(uint32_t cid, uint32_t v) {
  if (cid < 32768u) wr_g_l_off_lo(cid, v);
  else              wr_g_l_off_hi(cid - 32768u, v);
}
static inline uint32_t rd_whead(uint32_t l) {
  uint32_t lo = (uint32_t)rd_g_l_whead_lo(l);
  uint32_t b = bit_at32(rd_g_l_whead_b16(l >> 5), l & 31u);
  return lo | (b << 16);
}
static inline void wr_whead(uint32_t l, uint32_t v) {
  uint32_t idx = l >> 5;
  uint32_t bit = shl1_32(l & 31u);
  uint32_t w = rd_g_l_whead_b16(idx);
  wr_g_l_whead_lo(l, (uint16_t)(v & 0xFFFFu));
  w = (v >> 16) ? (w | bit) : (w & ~bit);
  wr_g_l_whead_b16(idx, w);
}
static inline uint32_t rd_wnext(uint32_t slot) {
  uint32_t lo = (slot < 65536u) ? (uint32_t)rd_g_l_wnext_lo(slot)
          : (uint32_t)rd_g_l_wnext_hi(slot - 65536u);
  uint32_t b = bit_at32(rd_g_l_wnext_b16(slot >> 5), slot & 31u);
  return lo | (b << 16);
}
static inline void wr_wnext(uint32_t slot, uint32_t v) {
  uint32_t idx = slot >> 5;
  uint32_t bit = shl1_32(slot & 31u);
  uint32_t w = rd_g_l_wnext_b16(idx);
  if (slot < 65536u) wr_g_l_wnext_lo(slot, (uint16_t)(v & 0xFFFFu));
  else               wr_g_l_wnext_hi(slot - 65536u, (uint16_t)(v & 0xFFFFu));
  w = (v >> 16) ? (w | bit) : (w & ~bit);
  wr_g_l_wnext_b16(idx, w);
}
static inline uint32_t get_reason(uint32_t v) {
  uint32_t rk = shr_amt32(rd_g_rkind(v >> 4), (v & 15u) << 1) & 3u;
  if (rk == RK_NONE) return RSN_NONE;
  {
    uint32_t raw = (uint32_t)rd_g_reason(v);
    if (rk == RK_LEARNT) return RSN_LEARNT | raw;
    if (rk == RK_GATE_MAJ) return RSN_MAJ | raw;
    return raw;
  }
}
static inline void set_reason(uint32_t v, uint32_t rsn) {
  uint32_t idx = v >> 4;
  uint32_t sh = (v & 15u) << 1;
  uint32_t w = rd_g_rkind(idx);
  uint32_t rk = (rsn == RSN_NONE) ? RK_NONE : (rsn & RSN_LEARNT) ? RK_LEARNT : (rsn & RSN_MAJ) ? RK_GATE_MAJ : RK_GATE;
  w = (w & ~shl_amt32(3u, sh)) | shl_amt32(rk, sh);
  wr_g_rkind(idx, w);
  if (rk != RK_NONE) wr_g_reason(v, (uint16_t)(rsn & 0xFFFFu));
}
static inline uint16_t rd_vg_list(uint32_t idx) {
  if (idx < VG_LO_CAP) return rd_g_vg_list_lo(idx);
  return rd_g_vg_list_hi(idx - VG_LO_CAP);
}
static inline void wr_vg_list(uint32_t idx, uint16_t v) {
  if (idx < VG_LO_CAP) wr_g_vg_list_lo(idx, v);
  else                 wr_g_vg_list_hi(idx - VG_LO_CAP, v);
}
static inline uint8_t get_assign(uint32_t v) {
  uint32_t w = rd_g_assign(v >> 4);
  return (uint8_t)(shr_amt32(w, (v & 15u) << 1) & 3u);
}
static inline void set_assign(uint32_t v, uint8_t val) {
  uint32_t idx = v >> 4;
  uint32_t sh = (v & 15u) << 1;
  uint32_t w = rd_g_assign(idx);
  w = (w & ~shl_amt32(3u, sh)) | shl_amt32((uint32_t)val & 3u, sh);
  wr_g_assign(idx, w);
}
static inline uint8_t get_seen(uint32_t v) {
  uint32_t w = rd_g_seen(v >> 5);
  return (uint8_t)bit_at32(w, v & 31u);
}
static inline void set_seen(uint32_t v, uint8_t val) {
  uint32_t idx = v >> 5;
  uint32_t bit = shl1_32(v & 31u);
  uint32_t w = rd_g_seen(idx);
  w = val ? (w | bit) : (w & ~bit);
  wr_g_seen(idx, w);
}
static inline uint8_t get_phase(uint32_t v) {
  uint32_t w = rd_g_phase(v >> 5);
  return (uint8_t)bit_at32(w, v & 31u);
}
static inline void set_phase(uint32_t v, uint8_t val) {
  uint32_t idx = v >> 5;
  uint32_t bit = shl1_32(v & 31u);
  uint32_t w = rd_g_phase(idx);
  w = val ? (w | bit) : (w & ~bit);
  wr_g_phase(idx, w);
}
static inline uint8_t get_best_phase(uint32_t v) {
  uint32_t w = rd_g_best_phase(v >> 5);
  return (uint8_t)bit_at32(w, v & 31u);
}
static inline uint8_t get_best_valid(uint32_t v) {
  uint32_t w = rd_g_best_valid(v >> 5);
  return (uint8_t)bit_at32(w, v & 31u);
}
static inline uint16_t lit_neg(uint16_t l) { return (uint16_t)(l ^ 1u); }
static inline uint32_t lit_var(uint16_t l) { return (uint32_t)(l >> 1); }
static inline uint8_t lit_val(uint16_t l) {
  uint8_t a = get_assign(lit_var(l));
  if (a == 0u) return 0u;
  if ((l & 1u) == 0u) return a;
  return (uint8_t)((a == 1u) ? 2u : 1u);
}
static inline uint16_t lit_false_pol(uint16_t l) {
  return (lit_val(l) == 2u) ? l : lit_neg(l);
}
#define UF_OFF     0u
#define VGCNT_OFF  VAR_CAP
#define VGCUR_OFF  (2u * VAR_CAP)
static inline uint16_t uf_find(uint16_t l) {
  uint16_t p = 0u, cur = l;
  uint32_t steps;
  for (steps = 0u; steps < VAR_CAP && !g_trial_abort; steps++) {
    uint32_t v = (uint32_t)(cur >> 1);
    uint16_t par;
    if (v == 0u) return (uint16_t)(cur ^ p);
    par = rd_g_l_pool(UF_OFF + v);
    if ((uint32_t)(par >> 1) == v) return (uint16_t)(cur ^ p);
    p ^= (cur & 1u);
    cur = par;
  }
  g_trial_abort = 1u;
  return LIT_F;
}
static void uf_eq(uint16_t a, uint16_t b) {
  uint16_t ra, rb;
  uint32_t va, vb;
  if (g_unsat_root || g_trial_abort) return;
  ra = uf_find(a);
  rb = uf_find(b);
  if (ra == rb) return;
  if ((ra ^ rb) == 1u) { g_unsat_root = 1u; return; }
  va = lit_var(ra);
  vb = lit_var(rb);
  if (va < vb) wr_g_l_pool(UF_OFF + vb, (uint16_t)(ra ^ (rb & 1u)));
  else         wr_g_l_pool(UF_OFF + va, (uint16_t)(rb ^ (ra & 1u)));
}
static uint16_t b_new_var(void) {
  uint32_t v;
  uint16_t l;
  if (g_nvars >= VAR_CAP - 1u) { g_build_overflow = 1u; g_trial_abort = 1u; return LIT_F; }
  v = g_nvars++;
  l = (uint16_t)(v << 1);
  wr_g_l_pool(UF_OFF + v, l);
  return l;
}
static void b_emit_gate(uint8_t kind, uint16_t a, uint16_t b, uint16_t c, uint16_t d, uint16_t e) {
  uint32_t gid;
  if (g_unsat_root || g_trial_abort) return;
  if (g_ngates >= GATE_CAP) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
  gid = g_ngates++;
  wr_g_g0(gid, (uint16_t)((a & 0x7FFFu) | (((uint16_t)(kind & 1u)) << 15)));
  wr_g_g1(gid, (uint16_t)((b & 0x7FFFu) | (((uint16_t)((kind >> 1) & 1u)) << 15)));
  wr_g_g2(gid, (uint16_t)((c & 0x7FFFu) | (((uint16_t)((kind >> 2) & 1u)) << 15)));
  wr_g_l_pool_b(gid, (uint16_t)(d & 0x7FFFu));
  wr_g_l_pool_b(GATE_CAP + gid, (uint16_t)(e & 0x7FFFu));
}
static uint16_t b_xor2(uint16_t a, uint16_t b) {
  uint16_t o;
  a = uf_find(a); b = uf_find(b);
  if (a == LIT_F) return b;
  if (b == LIT_F) return a;
  if (a == LIT_T) return lit_neg(b);
  if (b == LIT_T) return lit_neg(a);
  if (a == b) return LIT_F;
  if ((a ^ b) == 1u) return LIT_T;
  o = b_new_var();
  b_emit_gate(GK_XOR2, a, b, o, 0u, 0u);
  return o;
}
static uint16_t b_and2(uint16_t a, uint16_t b) {
  uint16_t o;
  a = uf_find(a); b = uf_find(b);
  if (a == LIT_F || b == LIT_F) return LIT_F;
  if (a == LIT_T) return b;
  if (b == LIT_T) return a;
  if (a == b) return a;
  if ((a ^ b) == 1u) return LIT_F;
  o = b_new_var();
  b_emit_gate(GK_AND2, a, b, o, 0u, 0u);
  return o;
}
static void b_fa(uint16_t a, uint16_t b, uint16_t c, uint16_t *os, uint16_t *oc) {
  a = uf_find(a); b = uf_find(b); c = uf_find(c);
  if (a == LIT_F) { *os = b_xor2(b, c); *oc = b_and2(b, c); return; }
  if (b == LIT_F) { *os = b_xor2(a, c); *oc = b_and2(a, c); return; }
  if (c == LIT_F) { *os = b_xor2(a, b); *oc = b_and2(a, b); return; }
  if (a == LIT_T) { *os = lit_neg(b_xor2(b, c)); *oc = lit_neg(b_and2(lit_neg(b), lit_neg(c))); return; }
  if (b == LIT_T) { *os = lit_neg(b_xor2(a, c)); *oc = lit_neg(b_and2(lit_neg(a), lit_neg(c))); return; }
  if (c == LIT_T) { *os = lit_neg(b_xor2(a, b)); *oc = lit_neg(b_and2(lit_neg(a), lit_neg(b))); return; }
  if (a == b) { *os = c; *oc = a; return; }
  if ((a ^ b) == 1u) { *os = lit_neg(c); *oc = c; return; }
  if (a == c) { *os = b; *oc = a; return; }
  if ((a ^ c) == 1u) { *os = lit_neg(b); *oc = b; return; }
  if (b == c) { *os = a; *oc = b; return; }
  if ((b ^ c) == 1u) { *os = lit_neg(a); *oc = a; return; }
  *os = b_new_var();
  *oc = b_new_var();
  b_emit_gate(GK_FA, a, b, c, *os, *oc);
}
static inline void v_copy(uint32_t dst, uint32_t src) {
  uint32_t j;
  for (j = 0u; j < 32u; j++) wr_g_l_pool(dst + j, rd_g_l_pool(src + j));
}
static inline void v_zero(uint32_t dst) {
  uint32_t j;
  for (j = 0u; j < 32u; j++) wr_g_l_pool(dst + j, LIT_F);
}
static inline void v_const(uint32_t dst, uint32_t val) {
  uint32_t j;
  for (j = 0u; j < 32u; j++) { wr_g_l_pool(dst + j, (val & 1u) ? LIT_T : LIT_F); val >>= 1; }
}
static inline void v_new(uint32_t dst) {
  uint32_t j;
  for (j = 0u; j < 32u; j++) wr_g_l_pool(dst + j, b_new_var());
}
static inline void v_eq(uint32_t a, uint32_t b) {
  uint32_t j;
  for (j = 0u; j < 32u; j++) uf_eq(rd_g_l_pool(a + j), rd_g_l_pool(b + j));
}
static inline void v_eq_xor(uint32_t a, uint32_t b, uint32_t mask) {
  uint32_t j;
  for (j = 0u; j < 32u; j++) {
    uint16_t bv = rd_g_l_pool(b + j);
    uf_eq(rd_g_l_pool(a + j), (mask & 1u) ? lit_neg(bv) : bv);
    mask >>= 1;
  }
}
static inline int v_is_zero(uint32_t a) {
  uint32_t j;
  for (j = 0u; j < 32u; j++) {
    if (uf_find(rd_g_l_pool(a + j)) != LIT_F) return 0;
  }
  return 1;
}
static inline void v_ror(uint32_t dst, uint32_t src, uint32_t r) {
  uint32_t j;
  for (j = 0u; j < 32u; j++) wr_g_l_pool(dst + j, rd_g_l_pool(src + ((j + r) & 31u)));
}
static inline void v_xor(uint32_t dst, uint32_t a, uint32_t b) {
  uint32_t j;
  for (j = 0u; j < 32u; j++) wr_g_l_pool(dst + j, b_xor2(rd_g_l_pool(a + j), rd_g_l_pool(b + j)));
}
static void v_add_c(uint32_t dst, uint32_t co, uint32_t x, uint32_t y) {
  uint32_t j;
  uint16_t c = LIT_F;
  for (j = 0u; j < 32u; j++) {
    uint16_t s, nc;
    wr_g_l_pool(co + j, c);
    if (j < 31u) {
      b_fa(rd_g_l_pool(x + j), rd_g_l_pool(y + j), c, &s, &nc);
      wr_g_l_pool(dst + j, s);
      c = nc;
    } else {
      uint16_t t = b_xor2(rd_g_l_pool(x + j), rd_g_l_pool(y + j));
      wr_g_l_pool(dst + j, b_xor2(t, c));
    }
  }
}
static void v_add(uint32_t dst, uint32_t x, uint32_t y) { v_add_c(dst, LV_TMP_CA, x, y); }
static void v_add_const(uint32_t dst, uint32_t x, uint32_t k) {
  v_const(LV_TMP_V1, k);
  v_add_c(dst, LV_TMP_CA, x, LV_TMP_V1);
}
static void c_mod_diff(uint32_t a, uint32_t b, uint32_t d) {
  v_add_const(LV_TMP_V2, a, d);
  v_eq(b, LV_TMP_V2);
}
static void c_mod_diff_known_xor(uint32_t a, uint32_t k, uint32_t rx) {
  uint32_t c = k ^ rx;
  uint32_t j;
  if ((c & 1u) != 0u) { g_unsat_root = 1u; return; }
  for (j = 0u; j < 31u; j++) {
    uint32_t kj = k & 1u;
    uint32_t cj = c & 1u;
    uint32_t cn = (c >> 1) & 1u;
    if (kj != cj) uf_eq(rd_g_l_pool(a + j), cn ? LIT_T : LIT_F);
    else if (cn != kj) { g_unsat_root = 1u; return; }
    k >>= 1;
    c >>= 1;
  }
}
static void dual_add_diff(uint32_t sA, uint32_t sB, uint32_t dz,
          uint32_t xA, uint32_t yA, uint32_t xB, uint32_t yB,
          uint32_t dx, uint32_t dy) {
  uint32_t j;
  uint16_t cA = LIT_F, cB = LIT_F, cur_dco = LIT_F;
  if (v_is_zero(dx) && v_is_zero(dy)) {
    v_add(sA, xA, yA);
    v_copy(sB, sA);
    v_zero(dz);
    return;
  }
  for (j = 0u; j < 32u; j++) {
    uint16_t xa = uf_find(rd_g_l_pool(xA + j)), ya = uf_find(rd_g_l_pool(yA + j));
    uint16_t xb = uf_find(rd_g_l_pool(xB + j)), yb = uf_find(rd_g_l_pool(yB + j));
    uint16_t ca = uf_find(cA), cb = uf_find(cB);
    uint16_t ncA = LIT_F, ncB = LIT_F, sA_j, sB_j, dzi, next_dco = LIT_NONE;
    wr_g_l_pool(LV_TMP_CA + j, ca);
    wr_g_l_pool(LV_TMP_CB + j, cb);
    if (ca == cb && xa == xb && ya == yb) {
      if (j < 31u) b_fa(xa, ya, ca, &sA_j, &ncA);
      else sA_j = b_xor2(b_xor2(xa, ya), ca);
      wr_g_l_pool(sA + j, sA_j);
      wr_g_l_pool(sB + j, sA_j);
      wr_g_l_pool(dz + j, LIT_F);
      cA = ncA; cB = ncA; cur_dco = LIT_F;
      continue;
    }
    if (j < 31u) {
      b_fa(xa, ya, ca, &sA_j, &ncA);
      b_fa(xb, yb, cb, &sB_j, &ncB);
    } else {
      sA_j = b_xor2(b_xor2(xa, ya), ca);
      sB_j = b_xor2(b_xor2(xb, yb), cb);
    }
    wr_g_l_pool(sA + j, sA_j);
    wr_g_l_pool(sB + j, sB_j);
    cA = ncA; cB = ncB;
    dzi = b_xor2(sA_j, sB_j);
    wr_g_l_pool(dz + j, dzi);
    if (j == 0u) {
      uf_eq(b_xor2(rd_g_l_pool(dx), rd_g_l_pool(dy)), dzi);
    } else {
      uint16_t p0 = uf_find(rd_g_l_pool(dx + j - 1u));
      uint16_t p1 = uf_find(rd_g_l_pool(dy + j - 1u));
      uint16_t p2 = uf_find(rd_g_l_pool(dz + j - 1u));
      uint16_t a0 = uf_find(rd_g_l_pool(dx + j));
      uint16_t b0 = uf_find(rd_g_l_pool(dy + j));
      uint16_t d0 = uf_find(dzi);
      if (p0 == p1 && p1 == p2) {
        if (cur_dco != LIT_NONE) uf_eq(cur_dco, p0);
        if (p0 == LIT_F) {
          uf_eq(ca, cb);
          uf_eq(b_xor2(a0, b0), d0);
        } else if (p0 == LIT_T) {
          uf_eq(ca, lit_neg(cb));
          uf_eq(b_xor2(a0, b0), lit_neg(d0));
        } else {
          uint16_t dci = b_xor2(ca, cb);
          uf_eq(dci, p0);
          b_emit_gate(GK_XOR4, a0, b0, p0, d0, 0u);
        }
      } else {
        uint16_t dci;
        if (cur_dco != LIT_NONE) {
          dci = uf_find(cur_dco);
          if (dci == LIT_F) uf_eq(ca, cb);
          else if (dci == LIT_T) uf_eq(ca, lit_neg(cb));
          else b_emit_gate(GK_XOR2, ca, cb, dci, 0u, 0u);
        } else {
          dci = uf_find(b_xor2(ca, cb));
        }
        if (!(a0 == LIT_F && b0 == LIT_F && dci == LIT_F && d0 == LIT_F)) {
          b_emit_gate(GK_XOR4, a0, b0, dci, d0, 0u);
        }
        if (!(lit_var(p0) == 0u && lit_var(p1) == 0u && lit_var(p2) == 0u)) {
          b_emit_gate(GK_LM_EQ, p0, p1, p2, dci, 0u);
        }
      }
    }
    if (j < 31u) {
      uint16_t dxj = uf_find(rd_g_l_pool(dx + j));
      uint16_t dyj = uf_find(rd_g_l_pool(dy + j));
      uint16_t dcj = (cur_dco != LIT_NONE) ? uf_find(cur_dco) : LIT_NONE;
      uint32_t kx, ky, kc;
      ca = uf_find(ca); cb = uf_find(cb);
      kx = (xa == xb || dxj == LIT_F) ? 0u : (((xa ^ xb) == 1u || dxj == LIT_T) ? 1u : 2u);
      ky = (ya == yb || dyj == LIT_F) ? 0u : (((ya ^ yb) == 1u || dyj == LIT_T) ? 1u : 2u);
      kc = (ca == cb || dcj == LIT_F) ? 0u : (((ca ^ cb) == 1u || dcj == LIT_T) ? 1u : 2u);
      if (kx < 2u && ky < 2u && kc < 2u) {
        if (kx == 0u && ky == 0u && kc == 0u)      { uf_eq(ncA, ncB); next_dco = LIT_F; }
        else if (kx == 1u && ky == 1u && kc == 1u) { uf_eq(ncA, lit_neg(ncB)); next_dco = LIT_T; }
        else if (kx == 0u && ky == 1u && kc == 0u) next_dco = b_xor2(xa, ca);
        else if (kx == 1u && ky == 0u && kc == 0u) next_dco = b_xor2(ya, ca);
        else if (kx == 0u && ky == 0u && kc == 1u) next_dco = b_xor2(xa, ya);
        else if (kx == 0u && ky == 1u && kc == 1u) next_dco = lit_neg(b_xor2(ya, ca));
        else if (kx == 1u && ky == 0u && kc == 1u) next_dco = lit_neg(b_xor2(xa, ca));
        else                                       next_dco = lit_neg(b_xor2(xa, ya));
      }
    }
    cur_dco = next_dco;
  }
}
static void dual_xor_ror(uint32_t zA, uint32_t zB, uint32_t dz,
          uint32_t xA, uint32_t yA, uint32_t dx, uint32_t dy, uint32_t rot) {
  v_xor(LV_TMP_V1, xA, yA);
  v_ror(zA, LV_TMP_V1, rot);
  v_xor(LV_TMP_V2, dx, dy);
  v_ror(dz, LV_TMP_V2, rot);
  v_xor(zB, zA, dz);
}
static void g_single(uint32_t sb, uint32_t a, uint32_t b, uint32_t c, uint32_t d, uint32_t mx, uint32_t my) {
  uint32_t sa = sb + (a << 5), sbp = sb + (b << 5), sc = sb + (c << 5), sd = sb + (d << 5);
  v_add(LV_TMP_V3, sa, sbp); v_add(sa, LV_TMP_V3, mx);
  v_xor(LV_TMP_V3, sd, sa); v_ror(sd, LV_TMP_V3, 16u);
  v_add(LV_TMP_V3, sc, sd); v_copy(sc, LV_TMP_V3);
  v_xor(LV_TMP_V3, sbp, sc); v_ror(sbp, LV_TMP_V3, 12u);
  v_add(LV_TMP_V3, sa, sbp); v_add(sa, LV_TMP_V3, my);
  v_xor(LV_TMP_V3, sd, sa); v_ror(sd, LV_TMP_V3, 8u);
  v_add(LV_TMP_V3, sc, sd); v_copy(sc, LV_TMP_V3);
  v_xor(LV_TMP_V3, sbp, sc); v_ror(sbp, LV_TMP_V3, 7u);
}
static void force_step_eq(uint32_t vA, uint32_t vB, uint32_t dv) {
  v_zero(LV_TMP_V1); v_eq(dv, LV_TMP_V1); v_eq(vA, vB); v_copy(vB, vA); v_zero(dv);
}
static void force_step_xor(uint32_t vA, uint32_t vB, uint32_t dv, uint32_t mask) {
  v_const(LV_TMP_V1, mask); v_eq(dv, LV_TMP_V1); v_eq_xor(vA, vB, mask); v_copy(dv, LV_TMP_V1);
}
static void g_dual(uint32_t a, uint32_t b, uint32_t c, uint32_t d,
         uint32_t mxA, uint32_t myA, uint32_t mxB, uint32_t myB,
         uint32_t dmx, uint32_t dmy,
         uint32_t eq_mask, uint32_t xor_mask, uint32_t xor_lo, uint32_t xor_hi) {
  dual_add_diff(LV_T1A, LV_T1B, LV_DT1, LV_SA(a), LV_SA(b), LV_SB(a), LV_SB(b), LV_DS(a), LV_DS(b));
  dual_add_diff(LV_GA_A1, LV_GB_A1, LV_GD_A1, LV_T1A, mxA, LV_T1B, mxB, LV_DT1, dmx);
  if (eq_mask & 1u) force_step_eq(LV_GA_A1, LV_GB_A1, LV_GD_A1);
  if (xor_mask & 1u) force_step_xor(LV_GA_A1, LV_GB_A1, LV_GD_A1, xor_lo);
  dual_xor_ror(LV_GA_D1, LV_GB_D1, LV_GD_D1, LV_SA(d), LV_GA_A1, LV_DS(d), LV_GD_A1, 16u);
  if (eq_mask & 2u) force_step_eq(LV_GA_D1, LV_GB_D1, LV_GD_D1);
  if (xor_mask & 2u) force_step_xor(LV_GA_D1, LV_GB_D1, LV_GD_D1, xor_hi);
  dual_add_diff(LV_GA_C1, LV_GB_C1, LV_GD_C1, LV_SA(c), LV_GA_D1, LV_SB(c), LV_GB_D1, LV_DS(c), LV_GD_D1);
  if (eq_mask & 4u) force_step_eq(LV_GA_C1, LV_GB_C1, LV_GD_C1);
  if (xor_mask & 4u) force_step_xor(LV_GA_C1, LV_GB_C1, LV_GD_C1, xor_lo);
  dual_xor_ror(LV_GA_B1, LV_GB_B1, LV_GD_B1, LV_SA(b), LV_GA_C1, LV_DS(b), LV_GD_C1, 12u);
  if (eq_mask & 8u) force_step_eq(LV_GA_B1, LV_GB_B1, LV_GD_B1);
  if (xor_mask & 8u) force_step_xor(LV_GA_B1, LV_GB_B1, LV_GD_B1, xor_lo);
  dual_add_diff(LV_T2A, LV_T2B, LV_DT2, LV_GA_A1, LV_GA_B1, LV_GB_A1, LV_GB_B1, LV_GD_A1, LV_GD_B1);
  dual_add_diff(LV_GA_A2, LV_GB_A2, LV_GD_A2, LV_T2A, myA, LV_T2B, myB, LV_DT2, dmy);
  if (eq_mask & 16u) force_step_eq(LV_GA_A2, LV_GB_A2, LV_GD_A2);
  if (xor_mask & 16u) force_step_xor(LV_GA_A2, LV_GB_A2, LV_GD_A2, xor_hi);
  dual_xor_ror(LV_GA_D2, LV_GB_D2, LV_GD_D2, LV_GA_D1, LV_GA_A2, LV_GD_D1, LV_GD_A2, 8u);
  if (eq_mask & 32u) force_step_eq(LV_GA_D2, LV_GB_D2, LV_GD_D2);
  if (eq_mask & 256u) {
    v_copy(LV_SA(a), LV_GA_A2); v_copy(LV_SA(d), LV_GA_D2);
    v_copy(LV_SB(a), LV_GB_A2); v_copy(LV_SB(d), LV_GB_D2);
    v_copy(LV_DS(a), LV_GD_A2); v_copy(LV_DS(d), LV_GD_D2);
    return;
  }
  dual_add_diff(LV_GA_C2, LV_GB_C2, LV_GD_C2, LV_GA_C1, LV_GA_D2, LV_GB_C1, LV_GB_D2, LV_GD_C1, LV_GD_D2);
  if (eq_mask & 64u) force_step_eq(LV_GA_C2, LV_GB_C2, LV_GD_C2);
  if (xor_mask & 64u) force_step_xor(LV_GA_C2, LV_GB_C2, LV_GD_C2, xor_lo);
  dual_xor_ror(LV_GA_B2, LV_GB_B2, LV_GD_B2, LV_GA_B1, LV_GA_C2, LV_GD_B1, LV_GD_C2, 7u);
  if (eq_mask & 128u) force_step_eq(LV_GA_B2, LV_GB_B2, LV_GD_B2);
  v_copy(LV_SA(a), LV_GA_A2); v_copy(LV_SA(b), LV_GA_B2); v_copy(LV_SA(c), LV_GA_C2); v_copy(LV_SA(d), LV_GA_D2);
  v_copy(LV_SB(a), LV_GB_A2); v_copy(LV_SB(b), LV_GB_B2); v_copy(LV_SB(c), LV_GB_C2); v_copy(LV_SB(d), LV_GB_D2);
  v_copy(LV_DS(a), LV_GD_A2); v_copy(LV_DS(b), LV_GD_B2); v_copy(LV_DS(c), LV_GD_C2); v_copy(LV_DS(d), LV_GD_D2);
}
static void g_single_sync(uint32_t a, uint32_t b, uint32_t c, uint32_t d, uint32_t mx, uint32_t my) {
  g_single(LV_SA(0u), a, b, c, d, mx, my);
  v_copy(LV_SB(a), LV_SA(a)); v_copy(LV_SB(b), LV_SA(b));
  v_copy(LV_SB(c), LV_SA(c)); v_copy(LV_SB(d), LV_SA(d));
}
static void g_single_sync_partial(uint32_t a, uint32_t b, uint32_t c, uint32_t d, uint32_t mx, uint32_t my, uint32_t need_d2) {
  v_add(LV_TMP_V3, LV_SA(a), LV_SA(b)); v_add(LV_SA(a), LV_TMP_V3, mx);
  v_xor(LV_TMP_V3, LV_SA(d), LV_SA(a)); v_ror(LV_SA(d), LV_TMP_V3, 16u);
  v_add(LV_TMP_V3, LV_SA(c), LV_SA(d)); v_copy(LV_SA(c), LV_TMP_V3);
  v_xor(LV_TMP_V3, LV_SA(b), LV_SA(c)); v_ror(LV_SA(b), LV_TMP_V3, 12u);
  v_add(LV_TMP_V3, LV_SA(a), LV_SA(b)); v_add(LV_SA(a), LV_TMP_V3, my);
  v_copy(LV_SB(a), LV_SA(a));
  if (need_d2) { v_xor(LV_TMP_V3, LV_SA(d), LV_SA(a)); v_ror(LV_SA(d), LV_TMP_V3, 8u); v_copy(LV_SB(d), LV_SA(d)); }
}
static void permute_vec16(uint32_t dst, uint32_t src) {
  v_copy(dst + (0u<<5), src + (2u<<5)); v_copy(dst + (1u<<5), src + (6u<<5));
  v_copy(dst + (2u<<5), src + (3u<<5)); v_copy(dst + (3u<<5), src + (10u<<5));
  v_copy(dst + (4u<<5), src + (7u<<5)); v_copy(dst + (5u<<5), src + (0u<<5));
  v_copy(dst + (6u<<5), src + (4u<<5)); v_copy(dst + (7u<<5), src + (13u<<5));
  v_copy(dst + (8u<<5), src + (1u<<5)); v_copy(dst + (9u<<5), src + (11u<<5));
  v_copy(dst + (10u<<5), src + (12u<<5)); v_copy(dst + (11u<<5), src + (5u<<5));
  v_copy(dst + (12u<<5), src + (9u<<5)); v_copy(dst + (13u<<5), src + (14u<<5));
  v_copy(dst + (14u<<5), src + (15u<<5)); v_copy(dst + (15u<<5), src + (8u<<5));
}
static void solver_clear_mutable(void) {
  uint32_t i;
  {
    uint32_t xs = g_phase_seed ? g_phase_seed : 0x42696942u;
    for (i = 0u; i < 512u && !g_trial_abort; i++) {
      xs ^= xs << 13; xs ^= xs >> 17; xs ^= xs << 5;
      wr_g_seen(i, 0u);
      uint32_t iph = (B3_INIT_PHASE == 1) ? 0xFFFFFFFFu : (B3_INIT_PHASE == 0) ? 0u : xs;
      wr_g_phase(i, iph);
      wr_g_best_phase(i, iph);
      wr_g_best_valid(i, 0u);
    }
  }
  for (i = 768u; i < 1024u && !g_trial_abort; i++) {
    wr_g_msg_cv_lit(i, 0u);
  }
  for (i = 0u; i < 1024u && !g_trial_abort; i++) {
    wr_g_assign(i, 0u);
  }
  for (i = 0u; i < 1024u && !g_trial_abort; i++) {
    wr_g_rkind(i, 0u);
  }
  for (i = 0u; i < VAR_CAP && !g_trial_abort; i++) {
    wr_g_level(i, 0u);
    wr_g_tpos(i, 0u);
    wr_g_act(i, 0u);
    wr_g_hpos(i, H_NONE);
    wr_g_vg_head(i, 0u);
  }
  for (i = 0u; i < 1024u && !g_trial_abort; i++) {
    wr_g_l_whead_b16(i, 0xFFFFFFFFu);
  }
  for (i = 0u; i < LIT_CAP && !g_trial_abort; i++) {
    wr_g_l_whead_lo(i, 0xFFFFu);
  }
  set_assign(0u, 2u);
  wr_g_l_pool(UF_OFF + 0u, LIT_F);
  g_nvars = 1u;
  g_ngates = 0u;
  g_n_fa = 0u;
  g_n_4pin = 0u;
  g_nvg = 0u;
  g_l_ncls = 0u;
  g_l_pool_top = 0u;
  g_ev_b_top = 0u;
  g_glue_top = 0u;
  g_glue_cls = 0u;
  g_trail_top = 0u;
  g_best_trail = 0u;
  g_max_trail = 0u;
  g_rephase_span = 1500u;
  g_next_rephase = 1500u;
  g_rephase_mode = 0u;
  g_stat_sum_len = 0ULL;
  g_stat_sum_lbd = 0ULL;
  g_qhead = 0u;
  g_dlevel = 0u;
  g_act_inc = 256u;
  g_act_inc_q8 = 256u << 8;
  g_max_act = 256u;
  g_heap_size = 0u;
  g_conflicts = 0u;
  g_stable_mode = (uint32_t)B3_INIT_STABLE;
  g_mode_span = 1000u;
  g_mode_next_switch = 1000u;
  g_sluby_u = 1u;
  g_sluby_v = 1u;
  g_next_srest = (1u << B3_REST_SH);
  g_lbd_fast = 16u << 16;
  g_lbd_slow = 16u << 16;
  g_confl_since_rest = 0u;
  g_propagations = 0u;
  g_decisions = 0u;
  g_restarts = 0u;
  g_l_wipes = 0u;
  g_unsat_root = 0u;
  g_build_overflow = 0u;
}
static uint32_t gate_kind_at(uint32_t gid) {
  uint16_t a = rd_g_g0(gid);
  uint16_t b = rd_g_g1(gid);
  uint16_t c = rd_g_g2(gid);
  return (uint32_t)((a >> 15) | ((b >> 14) & 2u) | ((c >> 13) & 4u));
}
static uint32_t gate_pin_count(uint32_t kind) {
  if (kind == GK_BIN) return 2u;
  if (kind == GK_XOR2 || kind == GK_AND2 || kind == GK_TERN) return 3u;
  if (kind == GK_FA) return 5u;
  return 4u;
}
static void enqueue_lit(uint16_t l, uint32_t rsn) {
  uint32_t v = lit_var(l);
  uint8_t cur = get_assign(v);
  uint8_t want = (uint8_t)((l & 1u) ? 2u : 1u);
  if (cur != 0u) {
    if (cur != want && g_dlevel == 0u) g_unsat_root = 1u;
    return;
  }
  set_assign(v, want);
  if (g_dlevel > 0u) set_phase(v, (uint8_t)(want == 1u ? 1u : 0u));
  wr_g_level(v, (uint16_t)g_dlevel);
  set_reason(v, rsn);
  wr_g_tpos(v, (uint16_t)g_trail_top);
  wr_g_trail(g_trail_top, l);
  g_trail_top++;
}
static inline void csr_count_if_new(uint32_t vj, uint32_t s0, uint32_t s1, uint32_t s2, uint32_t s3) {
  uint16_t c;
  if (vj == 0u || vj == s0 || vj == s1 || vj == s2 || vj == s3) return;
  c = rd_g_l_pool(VGCNT_OFF + vj);
  wr_g_l_pool(VGCNT_OFF + vj, (uint16_t)(c + 1u));
}
static inline void csr_fill_if_new(uint32_t gid, uint32_t vj, uint32_t s0, uint32_t s1, uint32_t s2, uint32_t s3) {
  uint16_t pos;
  if (vj == 0u || vj == s0 || vj == s1 || vj == s2 || vj == s3) return;
  pos = rd_g_l_pool(VGCUR_OFF + vj);
  wr_vg_list(pos, (uint16_t)gid);
  wr_g_l_pool(VGCUR_OFF + vj, (uint16_t)(pos + 1u));
}
static int prop_gate(uint32_t gid);
static int bcp_propagate(void);
static void heap_sift_down(uint32_t start_i, uint32_t v);
static void finalize_gates_and_csr(void) {
  uint32_t i, out_ng = 0u, cur_off;
  for (i = 0u; i < 768u && !g_trial_abort; i++) {
    uint16_t l = rd_g_msg_cv_lit(i);
    wr_g_msg_cv_lit(i, uf_find(l));
  }
  {
    uint32_t pass;
    for (pass = 0u; pass < 64u && !g_trial_abort && !g_unsat_root; pass++) {
      uint32_t changed = 0u;
      out_ng = 0u;
      for (i = 0u; i < g_ngates && !g_trial_abort && !g_unsat_root; i++) {
        uint16_t r0 = rd_g_g0(i);
        uint16_t r1 = rd_g_g1(i);
        uint16_t r2 = rd_g_g2(i);
        uint16_t r3 = rd_g_l_pool_b(i);
        uint16_t r4 = rd_g_l_pool_b(GATE_CAP + i);
        uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
        uint32_t np = gate_pin_count(kind);
        uint16_t p0, p1, p2, p3, p4;
        p0 = uf_find((uint16_t)(r0 & 0x7FFFu));
        p1 = uf_find((uint16_t)(r1 & 0x7FFFu));
        p2 = (np > 2u) ? uf_find((uint16_t)(r2 & 0x7FFFu)) : 0u;
        p3 = (np > 3u) ? uf_find((uint16_t)(r3 & 0x7FFFu)) : 0u;
        p4 = (np > 4u) ? uf_find((uint16_t)(r4 & 0x7FFFu)) : 0u;
        if (kind == GK_BIN) {
          if (p0 == LIT_T || p1 == LIT_T || (p0 ^ p1) == 1u) { changed = 1u; continue; }
          if (p0 == LIT_F) { uf_eq(p1, LIT_T); changed = 1u; continue; }
          if (p1 == LIT_F || p0 == p1) { uf_eq(p0, LIT_T); changed = 1u; continue; }
        } else if (kind == GK_TERN) {
          if (p0 == LIT_T || p1 == LIT_T || p2 == LIT_T ||
          (p0 ^ p1) == 1u || (p0 ^ p2) == 1u || (p1 ^ p2) == 1u) { changed = 1u; continue; }
          if (p0 == LIT_F || p0 == p1 || p0 == p2) { kind = GK_BIN; p0 = p1; p1 = p2; p2 = 0u; changed = 1u; }
          else if (p1 == LIT_F || p1 == p2)        { kind = GK_BIN; p1 = p2; p2 = 0u; changed = 1u; }
          else if (p2 == LIT_F)                    { kind = GK_BIN; p2 = 0u; changed = 1u; }
        } else if (kind == GK_XOR2) {
          if (lit_var(p0) == lit_var(p1)) {
          uf_eq(p2, ((p0 ^ p1) & 1u) ? LIT_T : LIT_F); changed = 1u; continue;
          }
          if (lit_var(p0) == lit_var(p2)) {
          uf_eq(p1, ((p0 ^ p2) & 1u) ? LIT_T : LIT_F); changed = 1u; continue;
          }
          if (lit_var(p1) == lit_var(p2)) {
          uf_eq(p0, ((p1 ^ p2) & 1u) ? LIT_T : LIT_F); changed = 1u; continue;
          }
          if (lit_var(p0) == 0u) { uf_eq(p1, (p0 & 1u) ? lit_neg(p2) : p2); changed = 1u; continue; }
          if (lit_var(p1) == 0u) { uf_eq(p0, (p1 & 1u) ? lit_neg(p2) : p2); changed = 1u; continue; }
          if (lit_var(p2) == 0u) { uf_eq(p0, (p2 & 1u) ? lit_neg(p1) : p1); changed = 1u; continue; }
        } else if (kind == GK_XOR4) {
          if (lit_var(p0) == lit_var(p1)) { uf_eq(p2, ((p0 ^ p1) & 1u) ? lit_neg(p3) : p3); changed = 1u; continue; }
          if (lit_var(p0) == lit_var(p2)) { uf_eq(p1, ((p0 ^ p2) & 1u) ? lit_neg(p3) : p3); changed = 1u; continue; }
          if (lit_var(p0) == lit_var(p3)) { uf_eq(p1, ((p0 ^ p3) & 1u) ? lit_neg(p2) : p2); changed = 1u; continue; }
          if (lit_var(p1) == lit_var(p2)) { uf_eq(p0, ((p1 ^ p2) & 1u) ? lit_neg(p3) : p3); changed = 1u; continue; }
          if (lit_var(p1) == lit_var(p3)) { uf_eq(p0, ((p1 ^ p3) & 1u) ? lit_neg(p2) : p2); changed = 1u; continue; }
          if (lit_var(p2) == lit_var(p3)) { uf_eq(p0, ((p2 ^ p3) & 1u) ? lit_neg(p1) : p1); changed = 1u; continue; }
          if (lit_var(p0) == 0u)      { kind = GK_XOR2; p0 = (p0 & 1u) ? lit_neg(p1) : p1; p1 = p2; p2 = p3; p3 = 0u; changed = 1u; }
          else if (lit_var(p1) == 0u) { kind = GK_XOR2; p1 = (p1 & 1u) ? lit_neg(p2) : p2; p2 = p3; p3 = 0u; changed = 1u; }
          else if (lit_var(p2) == 0u) { kind = GK_XOR2; p2 = (p2 & 1u) ? lit_neg(p3) : p3; p3 = 0u; changed = 1u; }
          else if (lit_var(p3) == 0u) { kind = GK_XOR2; p2 = (p3 & 1u) ? lit_neg(p2) : p2; p3 = 0u; changed = 1u; }
        } else if (kind == GK_AND2) {
          if (p0 == LIT_F || p1 == LIT_F || (p0 ^ p1) == 1u) { uf_eq(p2, LIT_F); changed = 1u; continue; }
          if (p0 == LIT_T) { uf_eq(p2, p1); changed = 1u; continue; }
          if (p1 == LIT_T || p0 == p1) { uf_eq(p2, p0); changed = 1u; continue; }
          if (p2 == LIT_T) { uf_eq(p0, LIT_T); uf_eq(p1, LIT_T); changed = 1u; continue; }
          if (p2 == LIT_F) { kind = GK_BIN; p0 = lit_neg(p0); p1 = lit_neg(p1); p2 = 0u; changed = 1u; }
          else if (p2 == p0) { kind = GK_BIN; p0 = lit_neg(p0); p2 = 0u; changed = 1u; }
          else if (p2 == p1) { kind = GK_BIN; p1 = lit_neg(p1); p2 = 0u; changed = 1u; }
          else if ((p2 ^ p0) == 1u) { uf_eq(p0, LIT_T); uf_eq(p1, LIT_F); changed = 1u; continue; }
          else if ((p2 ^ p1) == 1u) { uf_eq(p1, LIT_T); uf_eq(p0, LIT_F); changed = 1u; continue; }
        } else if (kind == GK_MAJ3) {
          if (p0 == p1) { uf_eq(p3, p0); changed = 1u; continue; }
          if ((p0 ^ p1) == 1u) { uf_eq(p3, p2); changed = 1u; continue; }
          if (p0 == p2) { uf_eq(p3, p0); changed = 1u; continue; }
          if ((p0 ^ p2) == 1u) { uf_eq(p3, p1); changed = 1u; continue; }
          if (p1 == p2) { uf_eq(p3, p1); changed = 1u; continue; }
          if ((p1 ^ p2) == 1u) { uf_eq(p3, p0); changed = 1u; continue; }
          if (lit_var(p1) == 0u) { uint16_t t = p0; p0 = p1; p1 = t; }
          else if (lit_var(p2) == 0u) { uint16_t t = p0; p0 = p2; p2 = t; }
          if (p0 == LIT_F) { kind = GK_AND2; p0 = p1; p1 = p2; p2 = p3; p3 = 0u; changed = 1u; }
          else if (p0 == LIT_T) { kind = GK_AND2; p0 = lit_neg(p1); p1 = lit_neg(p2); p2 = lit_neg(p3); p3 = 0u; changed = 1u; }
        } else if (kind == GK_FA) {
          if (p0 == p1) { uf_eq(p3, p2); uf_eq(p4, p0); changed = 1u; continue; }
          if ((p0 ^ p1) == 1u) { uf_eq(p3, lit_neg(p2)); uf_eq(p4, p2); changed = 1u; continue; }
          if (p0 == p2) { uf_eq(p3, p1); uf_eq(p4, p0); changed = 1u; continue; }
          if ((p0 ^ p2) == 1u) { uf_eq(p3, lit_neg(p1)); uf_eq(p4, p1); changed = 1u; continue; }
          if (p1 == p2) { uf_eq(p3, p0); uf_eq(p4, p1); changed = 1u; continue; }
          if ((p1 ^ p2) == 1u) { uf_eq(p3, lit_neg(p0)); uf_eq(p4, p0); changed = 1u; continue; }
          if (p3 == p0) { uf_eq(p1, p2); uf_eq(p4, p1); changed = 1u; continue; }
          if ((p3 ^ p0) == 1u) { uf_eq(p1, lit_neg(p2)); uf_eq(p4, p0); changed = 1u; continue; }
          if (p3 == p1) { uf_eq(p0, p2); uf_eq(p4, p0); changed = 1u; continue; }
          if ((p3 ^ p1) == 1u) { uf_eq(p0, lit_neg(p2)); uf_eq(p4, p1); changed = 1u; continue; }
          if (p3 == p2) { uf_eq(p0, p1); uf_eq(p4, p0); changed = 1u; continue; }
          if ((p3 ^ p2) == 1u) { uf_eq(p0, lit_neg(p1)); uf_eq(p4, p2); changed = 1u; continue; }
          if (p4 == p3) { uf_eq(p0, p3); uf_eq(p1, p3); uf_eq(p2, p3); changed = 1u; continue; }
          if ((p4 ^ p0) == 1u) { uf_eq(p1, p4); uf_eq(p2, p4); uf_eq(p3, p0); changed = 1u; continue; }
          if ((p4 ^ p1) == 1u) { uf_eq(p0, p4); uf_eq(p2, p4); uf_eq(p3, p1); changed = 1u; continue; }
          if ((p4 ^ p2) == 1u) { uf_eq(p0, p4); uf_eq(p1, p4); uf_eq(p3, p2); changed = 1u; continue; }
          if (p4 == LIT_T && p3 == LIT_T) { uf_eq(p0, LIT_T); uf_eq(p1, LIT_T); uf_eq(p2, LIT_T); changed = 1u; continue; }
          if (p4 == LIT_F && p3 == LIT_F) { uf_eq(p0, LIT_F); uf_eq(p1, LIT_F); uf_eq(p2, LIT_F); changed = 1u; continue; }
          if (lit_var(p1) == 0u) { uint16_t t = p0; p0 = p1; p1 = t; }
          else if (lit_var(p2) == 0u) { uint16_t t = p0; p0 = p2; p2 = t; }
          if (p0 == LIT_F) {
          if (p3 == LIT_T) { uf_eq(p1, lit_neg(p2)); uf_eq(p4, LIT_F); changed = 1u; continue; }
          if (p3 == LIT_F) { uf_eq(p1, p2); uf_eq(p4, p1); changed = 1u; continue; }
          if (p4 == LIT_T) { uf_eq(p1, LIT_T); uf_eq(p2, LIT_T); uf_eq(p3, LIT_F); changed = 1u; continue; }
          } else if (p0 == LIT_T) {
          if (p3 == LIT_F) { uf_eq(p1, lit_neg(p2)); uf_eq(p4, LIT_T); changed = 1u; continue; }
          if (p3 == LIT_T) { uf_eq(p1, p2); uf_eq(p4, p1); changed = 1u; continue; }
          if (p4 == LIT_F) { uf_eq(p1, LIT_F); uf_eq(p2, LIT_F); uf_eq(p3, LIT_T); changed = 1u; continue; }
          }
        } else {
          if ((p0 ^ p1) == 1u || (p0 ^ p2) == 1u || (p1 ^ p2) == 1u ||
          p3 == p0 || p3 == p1 || p3 == p2) { changed = 1u; continue; }
          if (p0 == p1 && p1 == p2) { uf_eq(p3, p0); changed = 1u; continue; }
          if (p0 == p2) { uint16_t t = p1; p1 = p2; p2 = t; }
          else if (p1 == p2) { uint16_t t = p0; p0 = p2; p2 = t; }
          if (p0 == p1) {
          if ((p3 ^ p0) == 1u) { uf_eq(p2, lit_neg(p0)); changed = 1u; continue; }
          if ((p3 ^ p2) == 1u) { uf_eq(p3, p0); uf_eq(p2, lit_neg(p0)); changed = 1u; continue; }
          if (p2 == LIT_F) { kind = GK_BIN; p1 = lit_neg(p3); p2 = 0u; p3 = 0u; changed = 1u; }
          else if (p2 == LIT_T) { kind = GK_BIN; p0 = lit_neg(p0); p1 = p3; p2 = 0u; p3 = 0u; changed = 1u; }
          else if (p0 == LIT_F) { kind = GK_BIN; p0 = p2; p1 = lit_neg(p3); p2 = 0u; p3 = 0u; changed = 1u; }
          else if (p0 == LIT_T) { kind = GK_BIN; p0 = lit_neg(p2); p1 = p3; p2 = 0u; p3 = 0u; changed = 1u; }
          else if (p3 == LIT_F) { kind = GK_BIN; p0 = lit_neg(p0); p1 = lit_neg(p2); p2 = 0u; p3 = 0u; changed = 1u; }
          else if (p3 == LIT_T) { kind = GK_BIN; p1 = p2; p2 = 0u; p3 = 0u; changed = 1u; }
          }
        }
        wr_g_g0(out_ng, (uint16_t)(p0 | (((uint16_t)(kind & 1u)) << 15)));
        wr_g_g1(out_ng, (uint16_t)(p1 | (((uint16_t)((kind >> 1) & 1u)) << 15)));
        wr_g_g2(out_ng, (uint16_t)(p2 | (((uint16_t)((kind >> 2) & 1u)) << 15)));
        wr_g_l_pool_b(out_ng, p3);
        wr_g_l_pool_b(GATE_CAP + out_ng, p4);
        out_ng++;
      }
      g_ngates = out_ng;
      if (!changed) break;
    }
    for (i = 0u; i < g_ngates && !g_trial_abort && !g_unsat_root; i++) {
      uint16_t r0 = rd_g_g0(i);
      uint16_t r1 = rd_g_g1(i);
      uint16_t r2 = rd_g_g2(i);
      uint16_t r3 = rd_g_l_pool_b(i);
      uint16_t r4 = rd_g_l_pool_b(GATE_CAP + i);
      uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
      uint32_t np = gate_pin_count(kind);
      uint16_t p0 = uf_find((uint16_t)(r0 & 0x7FFFu));
      uint16_t p1 = uf_find((uint16_t)(r1 & 0x7FFFu));
      uint16_t p2 = (np > 2u) ? uf_find((uint16_t)(r2 & 0x7FFFu)) : 0u;
      uint16_t p3 = (np > 3u) ? uf_find((uint16_t)(r3 & 0x7FFFu)) : 0u;
      uint16_t p4 = (np > 4u) ? uf_find((uint16_t)(r4 & 0x7FFFu)) : 0u;
      wr_g_g0(i, (uint16_t)(p0 | (((uint16_t)(kind & 1u)) << 15)));
      wr_g_g1(i, (uint16_t)(p1 | (((uint16_t)((kind >> 1) & 1u)) << 15)));
      wr_g_g2(i, (uint16_t)(p2 | (((uint16_t)((kind >> 2) & 1u)) << 15)));
      wr_g_l_pool_b(i, p3);
      wr_g_l_pool_b(GATE_CAP + i, p4);
    }
  }
  for (i = 0u; i < 768u && !g_trial_abort; i++) {
    uint16_t l = rd_g_msg_cv_lit(i);
    wr_g_msg_cv_lit(i, uf_find(l));
  }
  if (g_trial_abort || g_unsat_root) return;
  for (i = 1u; i < g_nvars && !g_trial_abort; i++) {
    uint16_t root = uf_find((uint16_t)(i << 1));
    if (lit_var(root) == 0u) {
      set_assign(i, (root & 1u) ? 1u : 2u);
    } else if (lit_var(root) != i) {
      set_assign(i, 2u);
    }
  }
  if (g_trial_abort || g_unsat_root) return;
  {
    uint32_t c_fa = 0u, c_4 = 0u, o_fa = 0u, o_4, o_s;
    for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
      uint32_t k = gate_kind_at(i);
      if (k == GK_FA) { c_fa++; c_4++; }
      else if (k == GK_XOR4 || k == GK_MAJ3 || k == GK_LM_EQ) c_4++;
    }
    if (c_fa > G4_CAP || c_4 > G3_CAP) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
    g_n_fa = c_fa;
    g_n_4pin = c_4;
    o_4 = c_fa;
    o_s = c_4;
    for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
      wr_g_l_pool(i, rd_g_g0(i));
      wr_g_l_pool(GATE_CAP + i, rd_g_g1(i));
      wr_g_l_pool((2u * GATE_CAP) + i, rd_g_g2(i));
    }
    for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
      uint16_t r0 = rd_g_l_pool(i);
      uint16_t r1 = rd_g_l_pool(GATE_CAP + i);
      uint16_t r2 = rd_g_l_pool((2u * GATE_CAP) + i);
      uint32_t k = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
      uint32_t dst;
      if (k == GK_FA) {
        dst = o_fa++;
        wr_g_g3(dst, rd_g_l_pool_b(i));
        wr_g_g4(dst, rd_g_l_pool_b(GATE_CAP + i));
      } else if (k == GK_XOR4 || k == GK_MAJ3 || k == GK_LM_EQ) {
        dst = o_4++;
        wr_g_g3(dst, rd_g_l_pool_b(i));
      } else {
        dst = o_s++;
      }
      wr_g_g0(dst, r0);
      wr_g_g1(dst, r1);
      wr_g_g2(dst, r2);
    }
  }
  for (i = 0u; i < g_nvars && !g_trial_abort; i++) {
    wr_g_l_pool(VGCNT_OFF + i, 0u);
  }
  for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
    uint32_t kind = gate_kind_at(i);
    uint32_t np = gate_pin_count(kind);
    uint32_t v0, v1, v2 = 0u, v3 = 0u, v4 = 0u;
    v0 = lit_var((uint16_t)(rd_g_g0(i) & 0x7FFFu));
    v1 = lit_var((uint16_t)(rd_g_g1(i) & 0x7FFFu));
    if (np > 2u) v2 = lit_var((uint16_t)(rd_g_g2(i) & 0x7FFFu));
    if (np > 3u) v3 = lit_var((uint16_t)(rd_g_g3(i) & 0x7FFFu));
    if (np > 4u) v4 = lit_var((uint16_t)(rd_g_g4(i) & 0x7FFFu));
    csr_count_if_new(v0, 0u, 0u, 0u, 0u);
    csr_count_if_new(v1, v0, 0u, 0u, 0u);
    if (np > 2u) csr_count_if_new(v2, v0, v1, 0u, 0u);
    if (np > 3u) csr_count_if_new(v3, v0, v1, v2, 0u);
    if (np > 4u) csr_count_if_new(v4, v0, v1, v2, v3);
  }
  cur_off = 0u;
  for (i = 0u; i < g_nvars && !g_trial_abort; i++) {
    uint16_t c = rd_g_l_pool(VGCNT_OFF + i);
    wr_g_vg_head(i, (uint16_t)cur_off);
    wr_g_l_pool(VGCUR_OFF + i, (uint16_t)cur_off);
    if (cur_off + (uint32_t)c >= VG_CAP) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
    cur_off += (uint32_t)c;
  }
  g_nvg = cur_off;
  for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
    uint32_t kind = gate_kind_at(i);
    uint32_t np = gate_pin_count(kind);
    uint32_t v0, v1, v2 = 0u, v3 = 0u, v4 = 0u;
    v0 = lit_var((uint16_t)(rd_g_g0(i) & 0x7FFFu));
    v1 = lit_var((uint16_t)(rd_g_g1(i) & 0x7FFFu));
    if (np > 2u) v2 = lit_var((uint16_t)(rd_g_g2(i) & 0x7FFFu));
    if (np > 3u) v3 = lit_var((uint16_t)(rd_g_g3(i) & 0x7FFFu));
    if (np > 4u) v4 = lit_var((uint16_t)(rd_g_g4(i) & 0x7FFFu));
    csr_fill_if_new(i, v0, 0u, 0u, 0u, 0u);
    csr_fill_if_new(i, v1, v0, 0u, 0u, 0u);
    if (np > 2u) csr_fill_if_new(i, v2, v0, v1, 0u, 0u);
    if (np > 3u) csr_fill_if_new(i, v3, v0, v1, v2, 0u);
    if (np > 4u) csr_fill_if_new(i, v4, v0, v1, v2, v3);
  }
  for (i = 0u; i < g_ngates && !g_trial_abort && !g_unsat_root; i++) {
    if (prop_gate(i)) { g_unsat_root = 1u; return; }
  }
  if (g_trial_abort || g_unsat_root) return;
  if (bcp_propagate()) { g_unsat_root = 1u; return; }
  if (g_trial_abort || g_unsat_root) return;
  g_heap_size = 0u;
  for (i = 0u; i < 768u && !g_trial_abort; i++) {
    uint16_t l = rd_g_msg_cv_lit(i);
    uint32_t v = lit_var(l);
    if (v > 0u && v < g_nvars && get_assign(v) == 0u && rd_g_hpos(v) == H_NONE) {
      uint16_t wact = 160u;
      if (i < 512u) {
        uint32_t mw = i >> 5;
        if (mw == 2u || mw == 3u || mw == 11u || mw == 13u) wact = 256u;
        else if (mw == 1u || mw == 6u || mw == 8u || mw == 9u || mw == 10u || mw == 12u) wact = 224u;
        else wact = 192u;
      }
      wr_g_act(v, B3_NO_SEED ? 0u : wact);
      wr_g_heap(g_heap_size, (uint16_t)v);
      wr_g_hpos(v, (uint16_t)g_heap_size);
      g_heap_size++;
    }
  }
  for (i = 0u; i < 128u && !g_trial_abort; i++) {
    uint16_t raw = (i < 32u) ? rd_g_l_pool(LV_GA_A1 + i) : (i < 64u) ? rd_g_l_pool(LV_GA_D1 + (i - 32u)) : (i < 96u) ? rd_g_l_pool(LV_SA(14u) + (i - 64u)) : rd_g_l_pool(LV_SA(2u) + (i - 96u));
    if (lit_var(raw) > 0u && lit_var(raw) < g_nvars) {
      uint32_t v = lit_var(uf_find(raw));
      if (v > 0u && v < g_nvars && get_assign(v) == 0u && rd_g_hpos(v) == H_NONE) {
        wr_g_act(v, B3_NO_SEED ? 0u : 240u);
        wr_g_heap(g_heap_size, (uint16_t)v);
        wr_g_hpos(v, (uint16_t)g_heap_size);
        g_heap_size++;
      }
    }
  }
  for (i = 1u; i < g_nvars && !g_trial_abort; i++) {
    if (get_assign(i) == 0u && rd_g_hpos(i) == H_NONE) {
      wr_g_heap(g_heap_size, (uint16_t)i);
      wr_g_hpos(i, (uint16_t)g_heap_size);
      g_heap_size++;
    }
  }
  for (i = g_heap_size >> 1; i > 0u && !g_trial_abort; ) {
    i--;
    heap_sift_down(i, (uint32_t)rd_g_heap(i));
  }
}
static void build_kpin_instance(const uint32_t cv1[8]) {
  uint32_t i, j;
  solver_clear_mutable();
  if (g_trial_abort) return;
  for (i = 0u; i < 8u; i++) {
    uint32_t pin_bits_w = pin_mask_word(i);
    uint32_t cvw = cv1[i];
    for (j = 0u; j < 32u; j++) {
      uint16_t l = (pin_bits_w & 1u) ? ((cvw & 1u) ? LIT_T : LIT_F) : b_new_var();
      wr_g_l_pool(LV_SA(i) + j, l);
      wr_g_l_pool(LV_SB(i) + j, l);
      wr_g_l_pool(LV_DS(i) + j, LIT_F);
      wr_g_msg_cv_lit(512u + (i << 5) + j, l);
      pin_bits_w >>= 1;
      cvw >>= 1;
    }
  }
  v_const(LV_SA(8u), B3_IV0); v_copy(LV_SB(8u), LV_SA(8u)); v_zero(LV_DS(8u));
  v_const(LV_SA(9u), B3_IV1); v_copy(LV_SB(9u), LV_SA(9u)); v_zero(LV_DS(9u));
  v_const(LV_SA(10u), B3_IV2); v_copy(LV_SB(10u), LV_SA(10u)); v_zero(LV_DS(10u));
  v_const(LV_SA(11u), B3_IV3); v_copy(LV_SB(11u), LV_SA(11u)); v_zero(LV_DS(11u));
  v_const(LV_SA(12u), 0u); v_copy(LV_SB(12u), LV_SA(12u)); v_zero(LV_DS(12u));
  v_const(LV_SA(13u), 0u); v_copy(LV_SB(13u), LV_SA(13u)); v_zero(LV_DS(13u));
  v_const(LV_SA(14u), 64u); v_copy(LV_SB(14u), LV_SA(14u)); v_zero(LV_DS(14u));
  v_const(LV_SA(15u), 10u); v_copy(LV_SB(15u), LV_SA(15u)); v_zero(LV_DS(15u));
  for (i = 0u; i < 16u; i++) {
    v_new(LV_MA(i));
    for (j = 0u; j < 32u; j++) wr_g_msg_cv_lit((i << 5) + j, rd_g_l_pool(LV_MA(i) + j));
    if (i == 2u || i == 3u || i == 11u || i == 13u) {
      uint32_t dm = (i == 2u) ? B3_DM_M2 : (i == 3u) ? B3_DM_M3 : (i == 11u) ? B3_DM_M11 : B3_DM_M13;
      v_add_const(LV_MB(i), LV_MA(i), dm);
      for (j = 0u; j < 32u; j++) {
        uint16_t cj = rd_g_l_pool(LV_TMP_CA + j);
        wr_g_l_pool(LV_DM(i) + j, (dm & 1u) ? lit_neg(cj) : cj);
        dm >>= 1;
      }
    } else {
      v_copy(LV_MB(i), LV_MA(i));
      v_zero(LV_DM(i));
    }
  }
  g_single_sync(0u, 4u, 8u, 12u, LV_MA(0u), LV_MA(1u));
  g_dual(1u, 5u, 9u, 13u, LV_MA(2u), LV_MA(3u), LV_MB(2u), LV_MB(3u), LV_DM(2u), LV_DM(3u), 64u, 0u, 0u, 0u);
  g_single_sync(2u, 6u, 10u, 14u, LV_MA(4u), LV_MA(5u));
  g_single_sync(3u, 7u, 11u, 15u, LV_MA(6u), LV_MA(7u));
  g_dual(0u, 5u, 10u, 15u, LV_MA(8u), LV_MA(9u), LV_MB(8u), LV_MB(9u), LV_DM(8u), LV_DM(9u), 64u, 0u, 0u, 0u);
  g_dual(1u, 6u, 11u, 12u, LV_MA(10u), LV_MA(11u), LV_MB(10u), LV_MB(11u), LV_DM(10u), LV_DM(11u), 128u, 0u, 0u, 0u);
  g_dual(2u, 7u, 8u, 13u, LV_MA(12u), LV_MA(13u), LV_MB(12u), LV_MB(13u), LV_DM(12u), LV_DM(13u), 17u, 0u, 0u, 0u);
  g_single_sync(3u, 4u, 9u, 14u, LV_MA(14u), LV_MA(15u));
  c_mod_diff(LV_SA(7u), LV_SB(7u), B3_KA);
  {
    uint32_t ka = B3_KA;
    for (j = 0u; j < 32u; j++) {
      uint16_t cj = rd_g_l_pool(LV_TMP_CA + j);
      uf_eq(rd_g_l_pool(LV_DS(7u) + j), (ka & 1u) ? lit_neg(cj) : cj);
      ka >>= 1;
    }
  }
  permute_vec16(LV_PMA(0u), LV_MA(0u));
  permute_vec16(LV_PMB(0u), LV_MB(0u));
  permute_vec16(LV_PDM(0u), LV_DM(0u));
  g_dual(0u, 4u, 8u, 12u, LV_PMA(0u), LV_PMA(1u), LV_PMB(0u), LV_PMB(1u), LV_PDM(0u), LV_PDM(1u), 236u, 0u, 0u, 0u);
  g_dual(1u, 5u, 9u, 13u, LV_PMA(2u), LV_PMA(3u), LV_PMB(2u), LV_PMB(3u), LV_PDM(2u), LV_PDM(3u), 118u, 0u, 0u, 0u);
  g_single_sync(2u, 6u, 10u, 14u, LV_PMA(4u), LV_PMA(5u));
  g_dual(3u, 7u, 11u, 15u, LV_PMA(6u), LV_PMA(7u), LV_PMB(6u), LV_PMB(7u), LV_PDM(6u), LV_PDM(7u), 216u, 0u, 0u, 0u);
  g_dual(0u, 5u, 10u, 15u, LV_PMA(8u), LV_PMA(9u), LV_PMB(8u), LV_PMB(9u), LV_PDM(8u), LV_PDM(9u), 160u, 90u, B3_KB32, B3_KB32);
  c_mod_diff_known_xor(LV_GA_D1, B3_KB32, B3_KB32);
  g_single_sync(1u, 6u, 11u, 12u, LV_PMA(10u), LV_PMA(11u));
  g_single_sync_partial(2u, 7u, 8u, 13u, LV_PMA(12u), LV_PMA(13u), 0u);
  g_single_sync_partial(3u, 4u, 9u, 14u, LV_PMA(14u), LV_PMA(15u), 1u);
  c_mod_diff_known_xor(LV_SA(0u), (0u - B3_KB32), B3_KB32);
  c_mod_diff_known_xor(LV_SA(10u), B3_KB32, B3_KB32);
  permute_vec16(LV_MA(0u), LV_PMA(0u));
  permute_vec16(LV_MB(0u), LV_PMB(0u));
  permute_vec16(LV_DM(0u), LV_PDM(0u));
  g_dual(2u, 6u, 10u, 14u, LV_MA(4u), LV_MA(5u), LV_MB(4u), LV_MB(5u), LV_DM(4u), LV_DM(5u), 236u | 256u, 19u, (uint32_t)B3_RX, B3_RX32);
  c_mod_diff_known_xor(LV_GA_A1, B3_DM_M13, (uint32_t)B3_RX);
  c_mod_diff_known_xor(LV_GA_D1, (0u - B3_KB32), B3_RX32);
  c_mod_diff_known_xor(LV_SA(2u), B3_KA32, B3_RX32);
  finalize_gates_and_csr();
}
static uint16_t g_confl0, g_confl1, g_confl2, g_confl3;
static uint16_t g_confl_learnt_id;
static uint8_t  g_confl_is_learnt;
static int set_confl_2(uint16_t a, uint16_t b) {
  g_confl_is_learnt = 0u;
  g_confl0 = a; g_confl1 = b; g_confl2 = LIT_NONE; g_confl3 = LIT_NONE; return 1;
}
static int set_confl_3(uint16_t a, uint16_t b, uint16_t c) {
  g_confl_is_learnt = 0u;
  g_confl0 = a; g_confl1 = b; g_confl2 = c; g_confl3 = LIT_NONE; return 1;
}
static int set_confl_4(uint16_t a, uint16_t b, uint16_t c, uint16_t d) {
  g_confl_is_learnt = 0u;
  g_confl0 = a; g_confl1 = b; g_confl2 = c; g_confl3 = d; return 1;
}
static int prop_clause_2(uint16_t a, uint16_t b, uint32_t rsn) {
  uint8_t va = lit_val(a), vb = lit_val(b);
  if (va == 1u || vb == 1u) return 0;
  if (va == 2u && vb == 2u) return set_confl_2(a, b);
  if (va == 0u && vb == 2u) { enqueue_lit(a, rsn); return 0; }
  if (va == 2u && vb == 0u) { enqueue_lit(b, rsn); return 0; }
  return 0;
}
static int prop_clause_3(uint16_t a, uint16_t b, uint16_t c, uint32_t rsn) {
  uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c);
  if (va == 1u || vb == 1u || vc == 1u) return 0;
  if (va == 2u && vb == 2u && vc == 2u) return set_confl_3(a, b, c);
  if (va == 0u && vb == 2u && vc == 2u) { enqueue_lit(a, rsn); return 0; }
  if (va == 2u && vb == 0u && vc == 2u) { enqueue_lit(b, rsn); return 0; }
  if (va == 2u && vb == 2u && vc == 0u) { enqueue_lit(c, rsn); return 0; }
  return 0;
}
static inline uint8_t inv_val(uint8_t v) {
  return (uint8_t)((v == 0u) ? 0u : (3u - (uint32_t)v));
}
static inline int prop_cl2_l(uint16_t a, uint8_t va, uint16_t b, uint8_t vb, uint32_t rsn) {
  if (va == 1u || vb == 1u) return 0;
  if (va == 2u && vb == 2u) return set_confl_2(a, b);
  if (va == 0u && vb == 2u) { enqueue_lit(a, rsn); return 0; }
  if (va == 2u && vb == 0u) { enqueue_lit(b, rsn); return 0; }
  return 0;
}
static inline int prop_cl3_l(uint16_t a, uint8_t va, uint16_t b, uint8_t vb,
          uint16_t c, uint8_t vc, uint32_t rsn) {
  if (va == 1u || vb == 1u || vc == 1u) return 0;
  if (va == 2u && vb == 2u && vc == 2u) return set_confl_3(a, b, c);
  if (va == 0u && vb == 2u && vc == 2u) { enqueue_lit(a, rsn); return 0; }
  if (va == 2u && vb == 0u && vc == 2u) { enqueue_lit(b, rsn); return 0; }
  if (va == 2u && vb == 2u && vc == 0u) { enqueue_lit(c, rsn); return 0; }
  return 0;
}
static inline int prop_cl4_l(uint16_t a, uint8_t va, uint16_t b, uint8_t vb,
          uint16_t c, uint8_t vc, uint16_t d, uint8_t vd, uint32_t rsn) {
  if (va == 1u || vb == 1u || vc == 1u || vd == 1u) return 0;
  if (va == 2u && vb == 2u && vc == 2u && vd == 2u) return set_confl_4(a, b, c, d);
  if (va == 0u && vb == 2u && vc == 2u && vd == 2u) { enqueue_lit(a, rsn); return 0; }
  if (va == 2u && vb == 0u && vc == 2u && vd == 2u) { enqueue_lit(b, rsn); return 0; }
  if (va == 2u && vb == 2u && vc == 0u && vd == 2u) { enqueue_lit(c, rsn); return 0; }
  if (va == 2u && vb == 2u && vc == 2u && vd == 0u) { enqueue_lit(d, rsn); return 0; }
  return 0;
}
static int prop_gate(uint32_t gid) {
  uint16_t r0 = rd_g_g0(gid);
  uint16_t r1 = rd_g_g1(gid);
  uint16_t r2 = rd_g_g2(gid);
  uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
  uint16_t a = (uint16_t)(r0 & 0x7FFFu);
  uint16_t b = (uint16_t)(r1 & 0x7FFFu);
  uint16_t c = (uint16_t)(r2 & 0x7FFFu);
  uint16_t d, e; uint32_t rsn = gid;
  if (kind == GK_BIN) {
    return prop_clause_2(a, b, rsn);
  }
  if (kind == GK_TERN) {
    return prop_clause_3(a, b, c, rsn);
  }
  if (kind == GK_XOR2) {
    uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c);
    uint32_t nu;
    nu = (va == 0u) + (vb == 0u) + (vc == 0u);
    if (nu >= 2u) return 0;
    if (nu == 0u) {
      uint32_t par = (uint32_t)((va == 1u) ^ (vb == 1u) ^ (vc == 1u));
      if (par != 0u) return set_confl_3(lit_false_pol(a), lit_false_pol(b), lit_false_pol(c));
      return 0;
    }
    if (va == 0u) enqueue_lit(((vb == 1u) ^ (vc == 1u)) ? a : lit_neg(a), rsn);
    else if (vb == 0u) enqueue_lit(((va == 1u) ^ (vc == 1u)) ? b : lit_neg(b), rsn);
    else enqueue_lit(((va == 1u) ^ (vb == 1u)) ? c : lit_neg(c), rsn);
    return 0;
  }
  if (kind == GK_AND2) {
    uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c);
    uint8_t nva = inv_val(va), nvb = inv_val(vb), nvc = inv_val(vc);
    if (prop_cl2_l(lit_neg(c), nvc, a, va, rsn)) return 1;
    if (prop_cl2_l(lit_neg(c), nvc, b, vb, rsn)) return 1;
    return prop_cl3_l(c, vc, lit_neg(a), nva, lit_neg(b), nvb, rsn);
  }
  if (kind == GK_MAJ3) {
    uint8_t va, vb, vc, vd, nva, nvb, nvc, nvd;
    d = (uint16_t)(rd_g_g3(gid) & 0x7FFFu);
    va = lit_val(a); vb = lit_val(b); vc = lit_val(c); vd = lit_val(d);
    nva = inv_val(va); nvb = inv_val(vb); nvc = inv_val(vc); nvd = inv_val(vd);
    if (prop_cl3_l(lit_neg(a), nva, lit_neg(b), nvb, d, vd, rsn)) return 1;
    if (prop_cl3_l(lit_neg(a), nva, lit_neg(c), nvc, d, vd, rsn)) return 1;
    if (prop_cl3_l(lit_neg(b), nvb, lit_neg(c), nvc, d, vd, rsn)) return 1;
    if (prop_cl3_l(a, va, b, vb, lit_neg(d), nvd, rsn)) return 1;
    if (prop_cl3_l(a, va, c, vc, lit_neg(d), nvd, rsn)) return 1;
    if (prop_cl3_l(b, vb, c, vc, lit_neg(d), nvd, rsn)) return 1;
    return 0;
  }
  if (kind == GK_FA) {
    uint32_t rsn_m = gid | RSN_MAJ;
    uint8_t va, vb, vc, vd, ve, nva, nvb, nvc, nvd, nve;
    uint32_t nu;
    d = (uint16_t)(rd_g_g3(gid) & 0x7FFFu);
    e = (uint16_t)(rd_g_g4(gid) & 0x7FFFu);
    va = lit_val(a); vb = lit_val(b); vc = lit_val(c); vd = lit_val(d); ve = lit_val(e);
    nva = inv_val(va); nvb = inv_val(vb); nvc = inv_val(vc); nvd = inv_val(vd); nve = inv_val(ve);
    if (prop_cl3_l(lit_neg(a), nva, lit_neg(b), nvb, e, ve, rsn_m)) return 1;
    if (prop_cl3_l(lit_neg(a), nva, lit_neg(c), nvc, e, ve, rsn_m)) return 1;
    if (prop_cl3_l(lit_neg(b), nvb, lit_neg(c), nvc, e, ve, rsn_m)) return 1;
    if (prop_cl3_l(a, va, b, vb, lit_neg(e), nve, rsn_m)) return 1;
    if (prop_cl3_l(a, va, c, vc, lit_neg(e), nve, rsn_m)) return 1;
    if (prop_cl3_l(b, vb, c, vc, lit_neg(e), nve, rsn_m)) return 1;
    if (!B3_NO_FAP) {
    if (prop_cl3_l(e, ve, d, vd, lit_neg(a), nva, rsn_m)) return 1;
    if (prop_cl3_l(e, ve, d, vd, lit_neg(b), nvb, rsn_m)) return 1;
    if (prop_cl3_l(e, ve, d, vd, lit_neg(c), nvc, rsn_m)) return 1;
    if (prop_cl3_l(lit_neg(e), nve, lit_neg(d), nvd, a, va, rsn_m)) return 1;
    if (prop_cl3_l(lit_neg(e), nve, lit_neg(d), nvd, b, vb, rsn_m)) return 1;
    if (prop_cl3_l(lit_neg(e), nve, lit_neg(d), nvd, c, vc, rsn_m)) return 1;
    }
    nu = (va == 0u) + (vb == 0u) + (vc == 0u) + (vd == 0u);
    if (nu >= 2u) return 0;
    if (nu == 0u) {
      uint32_t par = (uint32_t)((va == 1u) ^ (vb == 1u) ^ (vc == 1u) ^ (vd == 1u));
      if (par != 0u) return set_confl_4(lit_false_pol(a), lit_false_pol(b), lit_false_pol(c), lit_false_pol(d));
      return 0;
    }
    if (va == 0u) enqueue_lit(((vb == 1u) ^ (vc == 1u) ^ (vd == 1u)) ? a : lit_neg(a), rsn);
    else if (vb == 0u) enqueue_lit(((va == 1u) ^ (vc == 1u) ^ (vd == 1u)) ? b : lit_neg(b), rsn);
    else if (vc == 0u) enqueue_lit(((va == 1u) ^ (vb == 1u) ^ (vd == 1u)) ? c : lit_neg(c), rsn);
    else enqueue_lit(((va == 1u) ^ (vb == 1u) ^ (vc == 1u)) ? d : lit_neg(d), rsn);
    return 0;
  }
  if (kind == GK_XOR4) {
    uint8_t va, vb, vc, vd;
    uint32_t nu;
    d = (uint16_t)(rd_g_g3(gid) & 0x7FFFu);
    va = lit_val(a); vb = lit_val(b); vc = lit_val(c); vd = lit_val(d);
    nu = (va == 0u) + (vb == 0u) + (vc == 0u) + (vd == 0u);
    if (nu >= 2u) return 0;
    if (nu == 0u) {
      uint32_t par = (uint32_t)((va == 1u) ^ (vb == 1u) ^ (vc == 1u) ^ (vd == 1u));
      if (par != 0u) return set_confl_4(lit_false_pol(a), lit_false_pol(b), lit_false_pol(c), lit_false_pol(d));
      return 0;
    }
    if (va == 0u) enqueue_lit(((vb == 1u) ^ (vc == 1u) ^ (vd == 1u)) ? a : lit_neg(a), rsn);
    else if (vb == 0u) enqueue_lit(((va == 1u) ^ (vc == 1u) ^ (vd == 1u)) ? b : lit_neg(b), rsn);
    else if (vc == 0u) enqueue_lit(((va == 1u) ^ (vb == 1u) ^ (vd == 1u)) ? c : lit_neg(c), rsn);
    else enqueue_lit(((va == 1u) ^ (vb == 1u) ^ (vc == 1u)) ? d : lit_neg(d), rsn);
    return 0;
  }
  {
    uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c), vd;
    d = (uint16_t)(rd_g_g3(gid) & 0x7FFFu);
    vd = lit_val(d);
    if (prop_cl4_l(a, va, b, vb, c, vc, lit_neg(d), inv_val(vd), rsn)) return 1;
    return prop_cl4_l(lit_neg(a), inv_val(va), lit_neg(b), inv_val(vb), lit_neg(c), inv_val(vc), d, vd, rsn);
  }
}
static void attach_lwatch(uint16_t l, uint32_t slot) {
  uint32_t h;
  h = rd_whead(l);
  wr_wnext(slot, h);
  wr_whead(l, slot);
}
static inline uint16_t rd_pool_lit(uint32_t off, uint32_t idx) {
  uint32_t pid = OFF_GET_PID(off);
  uint32_t base = OFF_GET_IDX(off) + idx;
  if (pid == PID_GLUE) return rd_g_glue_pool(base);
  if (pid == PID_EVB)  return rd_g_l_pool_b(base);
  return rd_g_l_pool(base);
}
static inline void wr_pool_lit(uint32_t off, uint32_t idx, uint16_t v) {
  uint32_t pid = OFF_GET_PID(off);
  uint32_t base = OFF_GET_IDX(off) + idx;
  if (pid == PID_GLUE) wr_g_glue_pool(base, v);
  else if (pid == PID_EVB) wr_g_l_pool_b(base, v);
  else wr_g_l_pool(base, v);
}
static inline uint32_t glue_bucket(uint32_t lbd, uint32_t used, uint32_t len) {
  uint32_t long_b = (len > 10u) ? 1u : 0u;
  if (lbd <= 2u) return (long_b << 2) + (3u - used);
  if (lbd == 3u) return 8u + (long_b << 2) + (3u - used);
  if (lbd <= 6u) return 16u + ((lbd - 4u) << 2) + (long_b << 1) + ((used < 2u) ? 1u : 0u);
  return 28u + (3u - used);
}
static inline uint32_t ev_bucket(uint32_t lbd, uint32_t used, uint32_t len) {
  uint32_t bi = (lbd << 1) + ((used == 0u) ? 1u : 0u) + ((len > 16u) ? 2u : 0u);
  return (bi > 31u) ? 31u : bi;
}
static inline void hist_inc_u16(uint32_t base, uint32_t bi, uint32_t add) {
  uint32_t cur = (uint32_t)rd_g_msg_cv_lit(base + bi) + add;
  if (cur > 65535u) cur = 65535u;
  wr_g_msg_cv_lit(base + bi, (uint16_t)cur);
}
static void backtrack_to(uint32_t lvl);
static void reduce_learnts(void) {
  uint32_t attempt;
  for (attempt = 0u; attempt < 2u && !g_trial_abort && !g_unsat_root; attempt++) {
    uint32_t i, j, b;
    uint32_t at_root = (g_dlevel == 0u) ? 1u : 0u;
    uint32_t need_root_fallback = 0u;
    uint32_t ev_pool_limit = B3_EV_LIM;
    uint32_t max_glue_lits = B3_GL_LIM;
    uint32_t max_bin_cls = B3_BIN_MAX;
    uint32_t max_glue_cls = B3_GL_MAX;
    uint32_t max_total_cls = B3_TOT_MAX;
    uint32_t locked_total_cls = 0u, locked_bin_cls = 0u, locked_gl_cls = 0u;
    uint32_t locked_gl_lits = 0u, locked_ev_lits = 0u;
    uint32_t unlk_bin_hot = 0u, unlk_bin_cold = 0u, glue_cnt = 0u, ev_total = 0u;
    uint32_t avail_bin_cls, bin_skip_hot = 0u, bin_skip_cold = 0u, bin_kept_est = 0u;
    uint32_t avail_gl_cls, avail_gl_lits, avail_ev_cls, avail_ev_lits, max_unlk_total;
    uint32_t gl_acc_cls = 0u, gl_acc_lits = 0u, gl_cutoff = 32u, gl_skip_old = 0u, gl_kept_est = 0u;
    uint32_t ev_acc_cls = 0u, ev_acc_lits = 0u, ev_cutoff = 32u, ev_skip_old = 0u;
    uint32_t dst_cls = 0u, dst_pool = 0u, unlk_ev_cls = 0u, unlk_ev_lits = 0u;
    uint32_t glue_tmp_top = 0u, new_glue_cls = 0u, unlk_bin_kept = 0u;
    uint32_t unlk_gl_cls = 0u, unlk_gl_lits = 0u, unlk_kept_total = 0u;
    for (b = 0u; b < 128u && !g_trial_abort; b++) {
      wr_g_msg_cv_lit(EV_CNT_OFF + b, 0u);
    }
    for (i = 0u; i < g_l_ncls && !g_trial_abort; i++) {
      wr_g_l_wnext_lo(i, 0u);
    }
    for (i = 0u; i < g_trail_top && !g_trial_abort; i++) {
      uint32_t v;
      uint32_t r;
      v = lit_var(rd_g_trail(i));
      r = get_reason(v);
      if (r != RSN_NONE && (r & RSN_LEARNT)) {
        if (rd_g_level(v) == 0u) {
          set_reason(v, RSN_NONE);
        } else {
          uint32_t cid = r & 0xFFFFu;
          if (cid >= g_l_ncls || rd_g_l_wnext_lo(cid) != 0u) {
          need_root_fallback = 1u;
          } else {
          wr_g_l_wnext_lo(cid, (uint16_t)v);
          }
        }
      }
    }
    if (g_trial_abort) return;
    for (i = 0u; i < g_l_ncls && !g_trial_abort && !g_unsat_root; i++) {
      uint32_t off = rd_loff(i);
      uint8_t meta = rd_g_l_meta(i);
      uint32_t is_bin = (off & IS_BIN_FLAG) ? 1u : 0u;
      uint32_t len = is_bin ? 2u : OFF_GET_LEN(off);
      uint32_t lbd = (uint32_t)(meta & META_LBD_MASK);
      uint32_t used = (uint32_t)((meta >> META_USED_SHIFT) & 3u);
      uint16_t locked_v = rd_g_l_wnext_lo(i);
      if (len < 2u) continue;
      if (locked_v != 0u) {
        locked_total_cls++;
        if (is_bin) locked_bin_cls++;
        else if (OFF_GET_PID(off) == PID_GLUE) { locked_gl_cls++; locked_gl_lits += len; }
        else locked_ev_lits += len;
        continue;
      }
      if (is_bin) {
        if (at_root) {
          uint16_t l0 = (uint16_t)(off & 0x7FFFu);
          uint16_t l1 = (uint16_t)((off >> 15) & 0x7FFFu);
          uint8_t v0 = lit_val(l0), v1 = lit_val(l1);
          if (v0 == 1u || v1 == 1u) { wr_loff(i, 0u); continue; }
          if (v0 == 2u && v1 == 2u) { g_unsat_root = 1u; return; }
          if (v0 == 2u) { enqueue_lit(l1, RSN_NONE); wr_loff(i, 0u); continue; }
          if (v1 == 2u) { enqueue_lit(l0, RSN_NONE); wr_loff(i, 0u); continue; }
        }
        if (used > 0u) unlk_bin_hot++; else unlk_bin_cold++;
        continue;
      }
      if (at_root) {
        uint32_t nlen = 0u, sat = 0u;
        uint16_t first_kept = LIT_NONE;
        for (j = 0u; j < len && !g_trial_abort; j++) {
          uint16_t lv = rd_pool_lit(off, j);
          uint8_t vv = lit_val(lv);
          if (vv == 1u) { sat = 1u; break; }
          if (vv == 0u) {
          if (nlen == 0u) first_kept = lv;
          if (nlen != j) wr_pool_lit(off, nlen, lv);
          nlen++;
          }
        }
        if (g_trial_abort) return;
        if (sat) { wr_loff(i, 0u); continue; }
        if (nlen == 0u) { g_unsat_root = 1u; return; }
        if (nlen == 1u) { enqueue_lit(first_kept, RSN_NONE); wr_loff(i, 0u); continue; }
        if (nlen == 2u) {
          uint16_t l0 = rd_pool_lit(off, 0u);
          uint16_t l1 = rd_pool_lit(off, 1u);
          wr_loff(i, IS_BIN_FLAG | (uint32_t)(l0 & 0x7FFFu) | ((uint32_t)(l1 & 0x7FFFu) << 15));
          wr_g_l_meta(i, PACK_META_U(2u, 2u));
          unlk_bin_hot++;
          continue;
        }
        if (nlen != len) {
          if (lbd > nlen) lbd = nlen;
          off = PACK_OFF(OFF_GET_PID(off), OFF_GET_IDX(off), nlen);
          wr_loff(i, off);
          wr_g_l_meta(i, PACK_META_U(lbd, used));
          len = nlen;
        }
      }
      if (OFF_GET_PID(off) == PID_GLUE) {
        uint32_t bi = glue_bucket(lbd, used, len);
        hist_inc_u16(GL_CNT_OFF, bi, 1u);
        hist_inc_u16(GL_LIT_OFF, bi, len);
        glue_cnt++;
      } else {
        uint32_t bi = ev_bucket(lbd, used, len);
        hist_inc_u16(EV_CNT_OFF, bi, 1u);
        hist_inc_u16(EV_LIT_OFF, bi, len);
        ev_total++;
      }
    }
    if (g_trial_abort || g_unsat_root) return;
    if (!at_root && (need_root_fallback ||
          locked_ev_lits > ev_pool_limit ||
          locked_gl_lits > max_glue_lits ||
          locked_total_cls > max_total_cls)) {
      backtrack_to(0u);
      continue;
    }
    if (locked_ev_lits > EV_POOL_A_CAP || locked_gl_lits > GLUE_POOL_CAP) {
      g_trial_abort = 1u; return;
    }
    if (ev_pool_limit > EV_POOL_A_CAP) ev_pool_limit = EV_POOL_A_CAP;
    if (max_glue_lits > GLUE_POOL_CAP) max_glue_lits = GLUE_POOL_CAP;
    avail_gl_lits  = (max_glue_lits > locked_gl_lits) ? (max_glue_lits - locked_gl_lits) : 0u;
    avail_ev_lits  = (ev_pool_limit > locked_ev_lits) ? (ev_pool_limit - locked_ev_lits) : 0u;
    max_unlk_total = (max_total_cls > locked_total_cls) ? (max_total_cls - locked_total_cls) : 0u;
    avail_bin_cls = (max_bin_cls > locked_bin_cls) ? (max_bin_cls - locked_bin_cls) : 0u;
    if (avail_bin_cls > max_unlk_total) avail_bin_cls = max_unlk_total;
    if (unlk_bin_hot <= avail_bin_cls) {
      uint32_t rem_b = avail_bin_cls - unlk_bin_hot;
      bin_skip_hot = 0u;
      bin_skip_cold = (unlk_bin_cold > rem_b) ? (unlk_bin_cold - rem_b) : 0u;
      bin_kept_est = unlk_bin_hot + ((unlk_bin_cold < rem_b) ? unlk_bin_cold : rem_b);
    } else {
      bin_skip_hot = unlk_bin_hot - avail_bin_cls;
      bin_skip_cold = unlk_bin_cold;
      bin_kept_est = avail_bin_cls;
    }
    avail_gl_cls = (max_glue_cls > locked_gl_cls) ? (max_glue_cls - locked_gl_cls) : 0u;
    {
      uint32_t rem_after_bin = (max_unlk_total > bin_kept_est) ? (max_unlk_total - bin_kept_est) : 0u;
      if (avail_gl_cls > rem_after_bin) avail_gl_cls = rem_after_bin;
    }
    for (b = 0u; b < 32u && !g_trial_abort; b++) {
      uint32_t bc = (uint32_t)rd_g_msg_cv_lit(GL_CNT_OFF + b);
      uint32_t bl = (uint32_t)rd_g_msg_cv_lit(GL_LIT_OFF + b);
      if (gl_acc_cls + bc <= avail_gl_cls && gl_acc_lits + bl <= avail_gl_lits) {
        gl_acc_cls += bc; gl_acc_lits += bl;
      } else {
        uint32_t slack_c = avail_gl_cls - gl_acc_cls, fit = slack_c;
        if (bl > 0u) {
          uint32_t sh = 3u, approx_l;
          if (bl > (bc << 3)) sh = 4u;
          if (bl > (bc << 4)) sh = 5u;
          if (bl == 65535u && sh < 5u) sh = 5u;
          { uint32_t _dg = avail_gl_lits - gl_acc_lits; approx_l = (sh == 3u) ? (_dg >> 3) : (sh == 4u) ? (_dg >> 4) : (_dg >> 5); }
          if (approx_l < fit) fit = approx_l;
        }
        gl_skip_old = (bc > fit) ? (bc - fit) : 0u;
        gl_cutoff = b;
        break;
      }
    }
    gl_kept_est = (gl_cutoff == 32u) ? gl_acc_cls : ((glue_cnt < avail_gl_cls) ? glue_cnt : avail_gl_cls);
    {
      uint32_t half_target = (ev_total >> 1) + 512u;
      uint32_t used_bg = bin_kept_est + gl_kept_est;
      avail_ev_cls = (max_unlk_total > used_bg) ? (max_unlk_total - used_bg) : 0u;
      if (avail_ev_cls > half_target) avail_ev_cls = half_target;
      for (b = 0u; b < 32u && !g_trial_abort; b++) {
        uint32_t bc = (uint32_t)rd_g_msg_cv_lit(EV_CNT_OFF + b);
        uint32_t bl = (uint32_t)rd_g_msg_cv_lit(EV_LIT_OFF + b);
        if (ev_acc_cls + bc <= avail_ev_cls && ev_acc_lits + bl <= avail_ev_lits) {
          ev_acc_cls += bc; ev_acc_lits += bl;
        } else {
          uint32_t slack_c = avail_ev_cls - ev_acc_cls, sh = 3u, approx_l, fit;
          if (bl > (bc << 3)) sh = 4u;
          if (bl > (bc << 4)) sh = 5u;
          if (bl > (bc << 5)) sh = 6u;
          if (bl > (bc << 6)) sh = 7u;
          if (bl == 65535u && sh < 5u) sh = 5u;
          { uint32_t _de = avail_ev_lits - ev_acc_lits; approx_l = (sh == 3u) ? (_de >> 3) : (sh == 4u) ? (_de >> 4) : (sh == 5u) ? (_de >> 5) : (sh == 6u) ? (_de >> 6) : (_de >> 7); }
          fit = (slack_c < approx_l) ? slack_c : approx_l;
          ev_skip_old = (bc > fit) ? (bc - fit) : 0u;
          ev_cutoff = b;
          break;
        }
      }
    }
    for (i = 0u; i < g_l_ncls && !g_trial_abort; i++) {
      uint32_t off = rd_loff(i);
      uint8_t meta = rd_g_l_meta(i);
      uint32_t pid = OFF_GET_PID(off), len = OFF_GET_LEN(off), idx = OFF_GET_IDX(off);
      uint32_t lbd = (uint32_t)(meta & META_LBD_MASK);
      uint32_t used = (uint32_t)((meta >> META_USED_SHIFT) & 3u);
      uint16_t locked_v;
      int keep_e = 0;
      if ((off & IS_BIN_FLAG) || len < 2u || pid == PID_GLUE) continue;
      locked_v = rd_g_l_wnext_lo(i);
      if (locked_v != 0u) {
        keep_e = 1;
      } else {
        uint32_t bi = ev_bucket(lbd, used, len);
        if (bi < ev_cutoff) keep_e = 1;
        else if (bi == ev_cutoff) {
          if (ev_skip_old > 0u) ev_skip_old--;
          else if (unlk_ev_cls < avail_ev_cls) keep_e = 1;
        }
        if (keep_e && (unlk_ev_cls >= avail_ev_cls || unlk_ev_lits + len > avail_ev_lits)) keep_e = 0;
      }
      if (keep_e && dst_pool + len <= EV_POOL_A_CAP) {
        if (pid == PID_EVA) {
          if (dst_pool != idx) {
          for (j = 0u; j < len && !g_trial_abort; j++) {
          wr_g_l_pool(dst_pool + j, rd_g_l_pool(idx + j));
          }
          }
        } else {
          for (j = 0u; j < len && !g_trial_abort; j++) {
          wr_g_l_pool(dst_pool + j, rd_g_l_pool_b(idx + j));
          }
        }
        wr_loff(i, PACK_OFF(PID_EVA, dst_pool, len));
        dst_pool += len;
        if (locked_v == 0u) { unlk_ev_cls++; unlk_ev_lits += len; }
      } else {
        if (locked_v != 0u) {
          if (!at_root) { backtrack_to(0u); break; }
          g_trial_abort = 1u; return;
        }
        wr_loff(i, 0u);
      }
    }
    if (g_trial_abort) return;
    if (!at_root && attempt == 0u && g_dlevel == 0u) continue;
    for (i = 0u; i < g_l_ncls && !g_trial_abort; i++) {
      uint32_t off = rd_loff(i);
      uint8_t meta = rd_g_l_meta(i);
      uint32_t is_bin = (off & IS_BIN_FLAG) ? 1u : 0u;
      uint32_t len = is_bin ? 2u : OFF_GET_LEN(off);
      uint32_t lbd = (uint32_t)(meta & META_LBD_MASK);
      uint32_t used = (uint32_t)((meta >> META_USED_SHIFT) & 3u);
      uint16_t locked_v;
      uint32_t next_u;
      uint8_t new_meta;
      if (len < 2u) continue;
      locked_v = rd_g_l_wnext_lo(i);
      next_u = (locked_v != 0u) ? 3u : ((used > 0u) ? (used - 1u) : 0u);
      new_meta = PACK_META_U(lbd, next_u);
      if (locked_v != 0u) {
        if (is_bin) {
          wr_loff(dst_cls, off);
        } else if (OFF_GET_PID(off) == PID_GLUE) {
          uint32_t goff = OFF_GET_IDX(off);
          for (j = 0u; j < len && !g_trial_abort; j++) {
          wr_g_l_pool_b(glue_tmp_top + j, rd_g_glue_pool(goff + j));
          }
          wr_loff(dst_cls, PACK_OFF(PID_GLUE, glue_tmp_top, len));
          glue_tmp_top += len;
          new_glue_cls++;
        } else {
          wr_loff(dst_cls, off);
        }
        wr_g_l_meta(dst_cls, new_meta);
        set_reason(locked_v, RSN_LEARNT | dst_cls);
        dst_cls++;
        continue;
      }
      if (unlk_kept_total >= max_unlk_total) continue;
      if (is_bin) {
        if (used > 0u) { if (bin_skip_hot > 0u) { bin_skip_hot--; continue; } }
        else           { if (bin_skip_cold > 0u) { bin_skip_cold--; continue; } }
        if (unlk_bin_kept >= avail_bin_cls) continue;
        wr_loff(dst_cls, off);
        wr_g_l_meta(dst_cls, new_meta);
        dst_cls++; unlk_bin_kept++; unlk_kept_total++;
        continue;
      }
      if (OFF_GET_PID(off) == PID_GLUE) {
        uint32_t bi = glue_bucket(lbd, used, len);
        int keep_g = 0;
        if (bi < gl_cutoff) keep_g = 1;
        else if (bi == gl_cutoff) { if (gl_skip_old > 0u) gl_skip_old--; else keep_g = 1; }
        if (!keep_g || unlk_gl_cls >= avail_gl_cls || unlk_gl_lits + len > avail_gl_lits ||
          glue_tmp_top + len > GLUE_POOL_CAP) continue;
        {
          uint32_t goff = OFF_GET_IDX(off);
          for (j = 0u; j < len && !g_trial_abort; j++) {
          wr_g_l_pool_b(glue_tmp_top + j, rd_g_glue_pool(goff + j));
          }
          wr_loff(dst_cls, PACK_OFF(PID_GLUE, glue_tmp_top, len));
          wr_g_l_meta(dst_cls, new_meta);
          glue_tmp_top += len;
          dst_cls++; new_glue_cls++; unlk_gl_cls++; unlk_gl_lits += len; unlk_kept_total++;
        }
        continue;
      }
      if (lbd <= B3_TIER2_LBD && len <= B3_TIER2_LEN &&
        (gl_cutoff == 32u || glue_bucket(lbd, used, len) < gl_cutoff) &&
        (unlk_gl_lits + len <= avail_gl_lits) &&
        (unlk_gl_cls < avail_gl_cls) &&
        (glue_tmp_top + len <= GLUE_POOL_CAP)) {
        uint32_t eoff = OFF_GET_IDX(off);
        for (j = 0u; j < len && !g_trial_abort; j++) {
          wr_g_l_pool_b(glue_tmp_top + j, rd_g_l_pool(eoff + j));
        }
        wr_loff(dst_cls, PACK_OFF(PID_GLUE, glue_tmp_top, len));
        wr_g_l_meta(dst_cls, new_meta);
        glue_tmp_top += len;
        dst_cls++; new_glue_cls++; unlk_gl_cls++; unlk_gl_lits += len; unlk_kept_total++;
      } else {
        wr_loff(dst_cls, off);
        wr_g_l_meta(dst_cls, new_meta);
        dst_cls++; unlk_kept_total++;
      }
    }
    for (j = 0u; j < glue_tmp_top && !g_trial_abort; j++) {
      wr_g_glue_pool(j, rd_g_l_pool_b(j));
    }
    for (i = 0u; i < 1024u && !g_trial_abort; i++) {
      wr_g_l_whead_b16(i, 0xFFFFFFFFu);
    }
    for (i = 0u; i < LIT_CAP && !g_trial_abort; i++) {
      wr_g_l_whead_lo(i, 0xFFFFu);
    }
    g_l_ncls = dst_cls;
    g_l_pool_top = dst_pool;
    g_ev_b_top = 0u;
    g_glue_top = glue_tmp_top;
    g_glue_cls = new_glue_cls;
    for (i = 0u; i < g_l_ncls && !g_trial_abort; i++) {
      uint32_t off = rd_loff(i);
      if (!(off & IS_BIN_FLAG)) {
        uint16_t l0 = rd_pool_lit(off, 0u);
        uint16_t l1 = rd_pool_lit(off, 1u);
        attach_lwatch(lit_neg(l0), (i << 1));
        attach_lwatch(lit_neg(l1), ((i << 1) | 1u));
      }
    }
    for (i = 0u; i < g_l_ncls && !g_trial_abort; i++) {
      uint32_t off = rd_loff(i);
      if (off & IS_BIN_FLAG) {
        uint16_t l0 = (uint16_t)(off & 0x7FFFu);
        uint16_t l1 = (uint16_t)((off >> 15) & 0x7FFFu);
        attach_lwatch(lit_neg(l0), (i << 1));
        attach_lwatch(lit_neg(l1), ((i << 1) | 1u));
      }
    }
    g_l_wipes++;
    break;
  }
}
static uint32_t add_learnt(uint32_t len, uint32_t lbd) {
  uint32_t cid, off, i;
  if (g_trial_abort || len == 0u) return RSN_NONE;
  if (len == 1u) {
    enqueue_lit(rd_g_learnt_tmp(0u), RSN_NONE);
    return RSN_NONE;
  }
  if (len > CLS_LEN_MASK || g_l_ncls >= LEARNT_CLS_CAP) return RSN_NONE;
  if (len == 2u) {
    uint16_t l0 = rd_g_learnt_tmp(0u);
    uint16_t l1 = rd_g_learnt_tmp(1u);
    {
      uint32_t slot = rd_whead(lit_neg(l0));
      uint32_t dsteps = 0u;
      while (slot != W_NONE && dsteps < 32u && !g_trial_abort) {
        uint32_t ecid = (uint32_t)(slot >> 1);
        uint32_t eoff = rd_loff(ecid);
        if (!(eoff & IS_BIN_FLAG)) break;
        {
          uint16_t el0 = (uint16_t)(eoff & 0x7FFFu);
          uint16_t el1 = (uint16_t)((eoff >> 15) & 0x7FFFu);
          uint16_t other = (lit_neg(el0) == lit_neg(l0)) ? el1 : el0;
          if (other == l1) {
          uint8_t emeta = rd_g_l_meta(ecid);
          if ((emeta & META_USED_MASK) != META_USED_MASK) {
          wr_g_l_meta(ecid, (uint8_t)(emeta | META_USED_MASK));
          }
          return (RSN_LEARNT | ecid);
          }
        }
        slot = rd_wnext(slot);
        dsteps++;
      }
    }
    off = IS_BIN_FLAG | (uint32_t)(l0 & 0x7FFFu) | ((uint32_t)(l1 & 0x7FFFu) << 15);
    cid = g_l_ncls++;
    wr_loff(cid, off);
    wr_g_l_meta(cid, PACK_META_U(2u, 2u));
    attach_lwatch(lit_neg(l0), (cid << 1));
    attach_lwatch(lit_neg(l1), ((cid << 1) | 1u));
    return (RSN_LEARNT | cid);
  }
  if (lbd <= B3_TIER2_LBD && len <= B3_TIER2_LEN && (g_glue_top + len <= GLUE_POOL_CAP) && (g_glue_cls < B3_GL_ADD)) {
    off = PACK_OFF(PID_GLUE, g_glue_top, len);
    g_glue_top += len;
    g_glue_cls++;
  } else if (g_l_pool_top + len <= EV_POOL_A_CAP) {
    off = PACK_OFF(PID_EVA, g_l_pool_top, len);
    g_l_pool_top += len;
  } else if (g_ev_b_top + len <= EV_POOL_B_CAP) {
    off = PACK_OFF(PID_EVB, g_ev_b_top, len);
    g_ev_b_top += len;
  } else {
    return RSN_NONE;
  }
  cid = g_l_ncls++;
  wr_loff(cid, off);
  wr_g_l_meta(cid, PACK_META_U(lbd, (lbd <= 2u ? 2u : (lbd <= 6u ? 1u : 0u))));
  for (i = 0u; i < len && !g_trial_abort; i++) {
    uint16_t lv = rd_g_learnt_tmp(i);
    wr_pool_lit(off, i, lv);
  }
  {
    uint16_t l0 = rd_pool_lit(off, 0u);
    uint16_t l1 = rd_pool_lit(off, 1u);
    attach_lwatch(lit_neg(l0), (cid << 1));
    attach_lwatch(lit_neg(l1), ((cid << 1) | 1u));
  }
  return (RSN_LEARNT | cid);
}
static int bcp_propagate(void) {
  while (g_qhead < g_trail_top && !g_trial_abort) {
    uint16_t p = rd_g_trail(g_qhead++);
    uint32_t pv = lit_var(p);
    uint32_t gi, wsteps = 0u;
    uint32_t prev = W_NONE, slot = rd_whead(p); uint16_t np = lit_neg(p);
    g_propagations++;
    while (slot != W_NONE && wsteps < WATCH_SLOT_CAP && !g_trial_abort) {
      uint32_t cid = (uint32_t)(slot >> 1);
      uint32_t off = rd_loff(cid);
      if (!(off & IS_BIN_FLAG)) break;
      {
        uint32_t next = rd_wnext(slot);
        uint16_t l0 = (uint16_t)(off & 0x7FFFu);
        uint16_t l1 = (uint16_t)((off >> 15) & 0x7FFFu);
        uint16_t other = (l0 == np) ? l1 : l0;
        uint8_t vo = lit_val(other);
        wsteps++;
        if (vo == 2u) {
          g_confl_is_learnt = 1u;
          g_confl_learnt_id = (uint16_t)cid;
          return 1;
        }
        if (vo == 0u) enqueue_lit(other, RSN_LEARNT | cid);
        prev = slot;
        slot = next;
      }
    }
    {
      uint32_t vbeg = (uint32_t)rd_g_vg_head(pv);
      uint32_t vend = (pv + 1u < g_nvars) ? (uint32_t)rd_g_vg_head(pv + 1u) : g_nvg;
      for (gi = vbeg; gi < vend && !g_trial_abort; gi++) {
        uint32_t gid;
        gid = (uint32_t)rd_vg_list(gi);
        if (prop_gate(gid)) return 1;
        if (g_unsat_root) return 1;
      }
    }
    while (slot != W_NONE && wsteps < WATCH_SLOT_CAP && !g_trial_abort) {
      uint32_t cid = (uint32_t)(slot >> 1);
      uint32_t next = rd_wnext(slot);
      uint32_t off = rd_loff(cid);
      wsteps++;
      if (off & IS_BIN_FLAG) {
        uint16_t l0 = (uint16_t)(off & 0x7FFFu);
        uint16_t l1 = (uint16_t)((off >> 15) & 0x7FFFu);
        uint16_t other = (l0 == np) ? l1 : l0;
        uint8_t vo = lit_val(other);
        if (vo == 1u) { prev = slot; slot = next; continue; }
        if (vo == 2u) {
          g_confl_is_learnt = 1u;
          g_confl_learnt_id = (uint16_t)cid;
          return 1;
        }
        enqueue_lit(other, RSN_LEARNT | cid);
        prev = slot; slot = next;
        continue;
      }
      {
        uint32_t len = OFF_GET_LEN(off);
        uint16_t w0 = rd_pool_lit(off, 0u);
        uint16_t w1 = rd_pool_lit(off, 1u);
        uint16_t other;
        uint8_t vo;
        uint32_t k, found = 0u;
        if (w0 == np) {
          wr_pool_lit(off, 0u, w1);
          wr_pool_lit(off, 1u, w0);
          other = w1;
        } else {
          other = w0;
        }
        vo = lit_val(other);
        if (vo == 1u) { prev = slot; slot = next; continue; }
        for (k = 2u; k < len && !g_trial_abort; k++) {
          uint16_t cand = rd_pool_lit(off, k);
          if (lit_val(cand) != 2u) {
          wr_pool_lit(off, 1u, cand);
          wr_pool_lit(off, k, np);
          if (prev == W_NONE) wr_whead(p, next);
          else                wr_wnext(prev, next);
          attach_lwatch(lit_neg(cand), slot);
          found = 1u;
          break;
          }
        }
        if (found) { slot = next; continue; }
        if (vo == 2u) {
          g_confl_is_learnt = 1u;
          g_confl_learnt_id = (uint16_t)cid;
          return 1;
        }
        enqueue_lit(other, RSN_LEARNT | cid);
        prev = slot;
        slot = next;
      }
    }
    if (slot != W_NONE && !g_trial_abort) { g_trial_abort = 1u; return 0; }
  }
  return 0;
}
static void heap_sift_up(uint32_t v) {
  uint32_t start_i = (uint32_t)rd_g_hpos(v);
  uint32_t i = start_i, steps;
  uint32_t va = (uint32_t)rd_g_act(v);
  for (steps = 0u; steps < 16u && i > 0u && !g_trial_abort; steps++) {
    uint32_t p = (i - 1u) >> 1;
    uint16_t pv = rd_g_heap(p);
    uint32_t pa = (uint32_t)rd_g_act(pv);
    if (va <= pa) break;
    wr_g_heap(i, pv);
    wr_g_hpos(pv, (uint16_t)i);
    i = p;
  }
  if (i != start_i) {
    wr_g_heap(i, (uint16_t)v);
    wr_g_hpos(v, (uint16_t)i);
  }
}
static void heap_sift_down(uint32_t start_i, uint32_t v) {
  uint32_t i = start_i, steps;
  uint32_t va = (uint32_t)rd_g_act(v);
  for (steps = 0u; steps < 16u && !g_trial_abort; steps++) {
    uint32_t l = (i << 1) + 1u;
    uint32_t r = l + 1u;
    uint32_t best = i, best_a = va;
    uint16_t lv, rv, bv = (uint16_t)v;
    if (l >= g_heap_size) break;
    lv = rd_g_heap(l);
    {
      uint32_t la = (uint32_t)rd_g_act(lv);
      if (la > best_a) { best = l; best_a = la; bv = lv; }
    }
    if (r < g_heap_size) {
      rv = rd_g_heap(r);
      {
        uint32_t ra = (uint32_t)rd_g_act(rv);
        if (ra > best_a) { best = r; best_a = ra; bv = rv; }
      }
    }
    if (best == i) break;
    wr_g_heap(i, bv);
    wr_g_hpos(bv, (uint16_t)i);
    i = best;
  }
  wr_g_heap(i, (uint16_t)v);
  wr_g_hpos(v, (uint16_t)i);
}
static void heap_insert(uint32_t v) {
  if (v == 0u || v >= g_nvars || g_trial_abort) return;
  if (rd_g_hpos(v) != H_NONE) return;
  if (g_heap_size >= VAR_CAP) return;
  wr_g_heap(g_heap_size, (uint16_t)v);
  wr_g_hpos(v, (uint16_t)g_heap_size);
  g_heap_size++;
  heap_sift_up(v);
}
static inline uint32_t log1p_q6(uint32_t d) {
  uint32_t q = d >> 6;
  uint32_t r = d & 63u;
  if (q == 0u) return 64u - ((r >> 1) - (r >> 3) + (r >> 4));
  if (q == 1u) return 37u - (r >> 2);
  if (q == 2u) return 21u - ((r >> 3) + (r >> 4));
  if (q == 3u) return 11u - ((r + 8u) >> 4) - (r >> 5);
  if (q == 4u) return 6u - (r >> 4);
  if (q == 5u) return 3u - (r >> 5);
  if (q == 6u) return (r < 32u) ? 1u : 0u;
  return 0u;
}
static void bump_var(uint32_t v) {
  uint32_t cur = (uint32_t)rd_g_act(v);
  uint32_t inc = g_act_inc;
  uint32_t a;
  if (!g_stable_mode) {
    if (cur >= inc) return;
    a = inc;
  } else if (cur == 0u) {
    a = inc;
  } else if (cur >= inc) {
    a = cur + log1p_q6(cur - inc);
  } else {
    a = inc + log1p_q6(inc - cur);
  }
  if (a > 0xF000u) {
    uint32_t i;
    for (i = 1u; i < g_nvars && !g_trial_abort; i++) {
      uint16_t ci = rd_g_act(i);
      wr_g_act(i, (ci > 0x8000u) ? (uint16_t)(ci - 0x8000u) : 0u);
    }
    g_act_inc_q8 = (g_act_inc_q8 > (0x8000u << 8)) ? (g_act_inc_q8 - (0x8000u << 8)) : (256u << 8);
    g_act_inc = g_act_inc_q8 >> 8;
    g_max_act = (g_max_act > 0x8000u) ? (g_max_act - 0x8000u) : 0u;
    a = (a > 0x8000u) ? (a - 0x8000u) : 0u;
  }
  if (a > g_max_act) g_max_act = a;
  wr_g_act(v, (uint16_t)a);
  if (rd_g_hpos(v) != H_NONE) heap_sift_up(v);
}
static void backtrack_to(uint32_t lvl) {
  uint32_t target = (lvl < g_dlevel) ? (uint32_t)rd_g_trail_lim(lvl) : g_trail_top;
  while (g_trail_top > target && !g_trial_abort) {
    uint16_t l;
    uint32_t v;
    g_trail_top--;
    l = rd_g_trail(g_trail_top);
    v = lit_var(l);
    set_assign(v, 0u);
    wr_g_level(v, 0u);
    set_reason(v, RSN_NONE);
    heap_insert(v);
  }
  if (g_qhead > g_trail_top) g_qhead = g_trail_top;
  g_dlevel = lvl;
}
static uint16_t g_ant0, g_ant1, g_ant2, g_ant3;
static inline int ant_before(uint16_t l, uint32_t p_pos, uint8_t want) {
  uint32_t v = lit_var(l);
  if (v == 0u) return (lit_val(l) == want);
  return (lit_val(l) == want) && ((uint32_t)rd_g_tpos(v) < p_pos);
}
static int match_cl2(uint16_t p, uint32_t p_pos, uint16_t l0, uint16_t l1) {
  if (p == l0 && ant_before(l1, p_pos, 2u)) { g_ant0 = l1; return 1; }
  if (p == l1 && ant_before(l0, p_pos, 2u)) { g_ant0 = l0; return 1; }
  return 0;
}
static int match_cl3(uint16_t p, uint32_t p_pos, uint16_t l0, uint16_t l1, uint16_t l2) {
  if (p == l0 && ant_before(l1, p_pos, 2u) && ant_before(l2, p_pos, 2u)) {
    g_ant0 = l1; g_ant1 = l2; return 1;
  }
  if (p == l1 && ant_before(l0, p_pos, 2u) && ant_before(l2, p_pos, 2u)) {
    g_ant0 = l0; g_ant1 = l2; return 1;
  }
  if (p == l2 && ant_before(l0, p_pos, 2u) && ant_before(l1, p_pos, 2u)) {
    g_ant0 = l0; g_ant1 = l1; return 1;
  }
  return 0;
}
static int match_cl4(uint16_t p, uint32_t p_pos, uint16_t l0, uint16_t l1, uint16_t l2, uint16_t l3) {
  if (p == l0 && ant_before(l1, p_pos, 2u) && ant_before(l2, p_pos, 2u) && ant_before(l3, p_pos, 2u)) {
    g_ant0 = l1; g_ant1 = l2; g_ant2 = l3; return 1;
  }
  if (p == l1 && ant_before(l0, p_pos, 2u) && ant_before(l2, p_pos, 2u) && ant_before(l3, p_pos, 2u)) {
    g_ant0 = l0; g_ant1 = l2; g_ant2 = l3; return 1;
  }
  if (p == l2 && ant_before(l0, p_pos, 2u) && ant_before(l1, p_pos, 2u) && ant_before(l3, p_pos, 2u)) {
    g_ant0 = l0; g_ant1 = l1; g_ant2 = l3; return 1;
  }
  if (p == l3 && ant_before(l0, p_pos, 2u) && ant_before(l1, p_pos, 2u) && ant_before(l2, p_pos, 2u)) {
    g_ant0 = l0; g_ant1 = l1; g_ant2 = l2; return 1;
  }
  return 0;
}
static void expand_gate_reason(uint16_t p, uint32_t rsn) {
  uint32_t gid = (uint32_t)(rsn & 0x3FFFu);
  uint32_t is_maj = (rsn & RSN_MAJ) ? 1u : 0u;
  uint16_t r0 = rd_g_g0(gid);
  uint16_t r1 = rd_g_g1(gid);
  uint16_t r2 = rd_g_g2(gid);
  uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
  uint16_t a = (uint16_t)(r0 & 0x7FFFu);
  uint16_t b = (uint16_t)(r1 & 0x7FFFu);
  uint16_t c = (uint16_t)(r2 & 0x7FFFu);
  uint16_t d, out, pv = (uint16_t)lit_var(p);
  uint32_t p_pos = (uint32_t)rd_g_tpos(pv);
  g_ant0 = LIT_NONE; g_ant1 = LIT_NONE; g_ant2 = LIT_NONE; g_ant3 = LIT_NONE;
  if (kind == GK_BIN) {
    if (!match_cl2(p, p_pos, a, b)) g_trial_abort = 1u;
    return;
  }
  if (kind == GK_TERN) {
    if (!match_cl3(p, p_pos, a, b, c)) g_trial_abort = 1u;
    return;
  }
  if (kind == GK_XOR2) {
    if (lit_var(a) != pv) g_ant0 = lit_false_pol(a);
    if (lit_var(b) != pv) g_ant1 = lit_false_pol(b);
    if (lit_var(c) != pv) g_ant2 = lit_false_pol(c);
    return;
  }
  if (kind == GK_AND2) {
    if (match_cl2(p, p_pos, lit_neg(c), a)) return;
    if (match_cl2(p, p_pos, lit_neg(c), b)) return;
    if (match_cl3(p, p_pos, c, lit_neg(a), lit_neg(b))) return;
    g_trial_abort = 1u;
    return;
  }
  if (kind == GK_MAJ3 || (kind == GK_FA && is_maj)) {
    out = (kind == GK_MAJ3) ? (uint16_t)(rd_g_g3(gid) & 0x7FFFu)
          : (uint16_t)(rd_g_g4(gid) & 0x7FFFu);
    if (match_cl3(p, p_pos, lit_neg(a), lit_neg(b), out)) return;
    if (match_cl3(p, p_pos, lit_neg(a), lit_neg(c), out)) return;
    if (match_cl3(p, p_pos, lit_neg(b), lit_neg(c), out)) return;
    if (match_cl3(p, p_pos, a, b, lit_neg(out))) return;
    if (match_cl3(p, p_pos, a, c, lit_neg(out))) return;
    if (match_cl3(p, p_pos, b, c, lit_neg(out))) return;
    if (kind == GK_FA) {
      d = (uint16_t)(rd_g_g3(gid) & 0x7FFFu);
      if (match_cl3(p, p_pos, out, d, lit_neg(a))) return;
      if (match_cl3(p, p_pos, out, d, lit_neg(b))) return;
      if (match_cl3(p, p_pos, out, d, lit_neg(c))) return;
      if (match_cl3(p, p_pos, lit_neg(out), lit_neg(d), a)) return;
      if (match_cl3(p, p_pos, lit_neg(out), lit_neg(d), b)) return;
      if (match_cl3(p, p_pos, lit_neg(out), lit_neg(d), c)) return;
    }
    g_trial_abort = 1u;
    return;
  }
  d = (uint16_t)(rd_g_g3(gid) & 0x7FFFu);
  if (kind == GK_FA || kind == GK_XOR4) {
    if (lit_var(a) != pv) g_ant0 = lit_false_pol(a);
    if (lit_var(b) != pv) g_ant1 = lit_false_pol(b);
    if (lit_var(c) != pv) g_ant2 = lit_false_pol(c);
    if (lit_var(d) != pv) g_ant3 = lit_false_pol(d);
    return;
  }
  if (match_cl4(p, p_pos, a, b, c, lit_neg(d))) return;
  if (match_cl4(p, p_pos, lit_neg(a), lit_neg(b), lit_neg(c), d)) return;
  g_trial_abort = 1u;
}
static int analyze_lit(uint16_t q, uint32_t *path_c, uint32_t *lidx, uint32_t *blevel) {
  uint32_t qv, ql;
  if (q == LIT_NONE) return 1;
  qv = lit_var(q);
  if (get_seen(qv)) return 1;
  ql = (uint32_t)rd_g_level(qv);
  if (ql > 0u) {
    set_seen(qv, 1u);
    bump_var(qv);
    if (ql >= g_dlevel) {
      (*path_c)++;
    } else {
      if (*lidx >= SHRINK_CLR_OFF) { g_trial_abort = 1u; return 0; }
      wr_g_learnt_tmp((*lidx)++, q);
      if (ql > *blevel) *blevel = ql;
    }
  }
  return 1;
}
static inline int shrink_check_ant(uint16_t a, uint32_t lvl, uint32_t *open, uint32_t *nset) {
  uint32_t av, al;
  if (a == LIT_NONE) return 1;
  av = lit_var(a);
  if (get_seen(av)) return 1;
  al = (uint32_t)rd_g_level(av);
  if (al == 0u) return 1;
  if (al != lvl || *nset >= 256u) return 0;
  set_seen(av, 1u);
  wr_g_learnt_tmp(MIN_STK_OFF + (*nset)++, (uint16_t)av);
  (*open)++;
  return 1;
}
static uint32_t shrink_learnt(uint32_t lidx) {
  uint32_t i, j, k, widx = 1u;
  if (lidx < 3u || lidx > 96u || g_trial_abort) return lidx;
  for (i = 1u; i < lidx && !g_trial_abort; i++) {
    uint16_t qi = rd_g_learnt_tmp(i);
    uint32_t lvl, cnt = 0u, max_tpos = 0u, dup = 0u;
    if (qi & 0x8000u) continue;
    lvl = (uint32_t)rd_g_level(lit_var(qi));
    if (lvl == 0u) continue;
    for (j = 1u; j < i && !g_trial_abort; j++) {
      uint16_t qj = rd_g_learnt_tmp(j);
      if (!(qj & 0x8000u) && (uint32_t)rd_g_level(lit_var(qj)) == lvl) {
        dup = 1u;
        break;
      }
    }
    if (dup) continue;
    for (j = i; j < lidx && !g_trial_abort; j++) {
      uint16_t qj = rd_g_learnt_tmp(j);
      if (!(qj & 0x8000u)) {
        uint32_t qv = lit_var(qj);
        if ((uint32_t)rd_g_level(qv) == lvl) {
          uint32_t tp = (uint32_t)rd_g_tpos(qv);
          if (cnt == 0u || tp > max_tpos) max_tpos = tp;
          cnt++;
        }
      }
    }
    if (cnt < 2u || g_trial_abort) continue;
    {
      uint32_t lvl_start = (uint32_t)rd_g_trail_lim(lvl - 1u);
      uint32_t open = cnt, nclr = 0u, nset = 0u, steps = 0u, t = max_tpos;
      uint32_t found_u = 0u;
      uint16_t u_lit = LIT_NONE;
      int ok = 1;
      while (open > 1u && steps < 48u && ok && !g_trial_abort) {
        uint16_t tl = rd_g_trail(t);
        uint32_t tv = lit_var(tl);
        uint32_t rsn;
        if (!get_seen(tv)) {
          if (t == lvl_start) { ok = 0; break; }
          t--;
          continue;
        }
        rsn = get_reason(tv);
        if (rsn == RSN_NONE) { ok = 0; break; }
        if (rsn & RSN_LEARNT) {
          uint32_t cid = rsn & 0xFFFFu;
          uint32_t off = rd_loff(cid);
          if (off & IS_BIN_FLAG) {
          uint16_t l0 = (uint16_t)(off & 0x7FFFu);
          uint16_t l1 = (uint16_t)((off >> 15) & 0x7FFFu);
          uint16_t a = (lit_var(l0) == tv) ? l1 : l0;
          if (!shrink_check_ant(a, lvl, &open, &nset)) ok = 0;
          } else {
          uint32_t clen = OFF_GET_LEN(off);
          if (clen > 32u) {
          ok = 0;
          } else {
          for (k = 1u; k < clen && ok && !g_trial_abort; k++) {
          if (!shrink_check_ant(rd_pool_lit(off, k), lvl, &open, &nset)) ok = 0;
          }
          }
          }
        } else {
          uint16_t a0, a1, a2, a3;
          expand_gate_reason(tl, rsn);
          if (g_trial_abort) return lidx;
          a0 = g_ant0; a1 = g_ant1; a2 = g_ant2; a3 = g_ant3;
          if (!shrink_check_ant(a0, lvl, &open, &nset) ||
          !shrink_check_ant(a1, lvl, &open, &nset) ||
          !shrink_check_ant(a2, lvl, &open, &nset) ||
          !shrink_check_ant(a3, lvl, &open, &nset)) ok = 0;
        }
        if (!ok || nclr >= 256u) { ok = 0; break; }
        set_seen(tv, 0u);
        wr_g_learnt_tmp(SHRINK_CLR_OFF + (nclr++), (uint16_t)tv);
        open--;
        steps++;
        if (open == 1u) break;
        if (t == lvl_start) { ok = 0; break; }
        t--;
      }
      if (ok && open == 1u && !g_trial_abort) {
        uint32_t s = t;
        while (s > lvl_start && !g_trial_abort) {
          uint16_t tl;
          s--;
          tl = rd_g_trail(s);
          if (get_seen(lit_var(tl))) {
          u_lit = lit_neg(tl);
          found_u = 1u;
          break;
          }
        }
      }
      if (ok && open == 1u && found_u && !g_trial_abort) {
        uint32_t replaced = 0u;
        bump_var(lit_var(u_lit));
        for (k = i; k < lidx && !g_trial_abort; k++) {
          uint16_t qk = rd_g_learnt_tmp(k);
          if (!(qk & 0x8000u) && (uint32_t)rd_g_level(lit_var(qk)) == lvl) {
          if (!replaced) {
          wr_g_learnt_tmp(k, u_lit);
          replaced = 1u;
          } else {
          wr_g_learnt_tmp(k, (uint16_t)(qk | 0x8000u));
          }
          }
        }
      } else {
        for (k = 0u; k < nclr && !g_trial_abort; k++) {
          set_seen((uint32_t)rd_g_learnt_tmp(SHRINK_CLR_OFF + k), 1u);
        }
        for (k = 0u; k < nset && !g_trial_abort; k++) {
          set_seen((uint32_t)rd_g_learnt_tmp(MIN_STK_OFF + k), 0u);
        }
      }
    }
  }
  for (i = 1u; i < lidx && !g_trial_abort; i++) {
    uint16_t q = rd_g_learnt_tmp(i);
    if ((q & 0x8000u) == 0u) {
      if (widx != i) wr_g_learnt_tmp(widx, q);
      widx++;
    }
  }
  return widx;
}
static inline int lvl_mask_has(uint32_t ql) {
  uint16_t w = rd_g_msg_cv_lit(768u + (ql >> 4));
  return (w & shl1_16(ql & 15u)) != 0u;
}
static inline int min_push_ant(uint16_t a, uint32_t *sp) {
  uint32_t av, al;
  if (a == LIT_NONE) return 1;
  av = lit_var(a);
  if (get_seen(av)) return 1;
  al = (uint32_t)rd_g_level(av);
  if (al == 0u) return 1;
  if (!lvl_mask_has(al) || *sp >= 256u) return 0;
  wr_g_learnt_tmp(MIN_STK_OFF + (*sp)++, a);
  return 1;
}
static int lit_redundant_deep(uint16_t q) {
  uint32_t sp = 1u, steps = 0u;
  wr_g_learnt_tmp(MIN_STK_OFF, q);
  while (sp > 0u && !g_trial_abort) {
    uint16_t cur = rd_g_learnt_tmp(MIN_STK_OFF + (--sp));
    uint32_t cv = lit_var(cur);
    uint32_t rsn = get_reason(cv);
    if (rsn == RSN_NONE) return 0;
    if (++steps > B3_MIN_STEPS) return 0;
    if (rsn & RSN_LEARNT) {
      uint32_t cid = rsn & 0xFFFFu;
      uint32_t off = rd_loff(cid);
      if (off & IS_BIN_FLAG) {
        uint16_t l0 = (uint16_t)(off & 0x7FFFu);
        uint16_t l1 = (uint16_t)((off >> 15) & 0x7FFFu);
        uint16_t a = (lit_var(l0) == cv) ? l1 : l0;
        if (!min_push_ant(a, &sp)) return 0;
      } else {
        uint32_t len = OFF_GET_LEN(off);
        uint32_t k;
        if (len > 32u) return 0;
        for (k = 1u; k < len && !g_trial_abort; k++) {
          if (!min_push_ant(rd_pool_lit(off, k), &sp)) return 0;
        }
      }
    } else {
      uint16_t a0, a1, a2, a3;
      expand_gate_reason(lit_neg(cur), rsn);
      if (g_trial_abort) return 0;
      a0 = g_ant0; a1 = g_ant1; a2 = g_ant2; a3 = g_ant3;
      if (!min_push_ant(a0, &sp)) return 0;
      if (!min_push_ant(a1, &sp)) return 0;
      if (!min_push_ant(a2, &sp)) return 0;
      if (!min_push_ant(a3, &sp)) return 0;
    }
  }
  return g_trial_abort ? 0 : 1;
}
static uint32_t recompute_clause_lbd(uint32_t off, uint32_t len) {
  uint32_t j, distinct = 0u;
  for (j = 0u; j < len && !g_trial_abort; j++) {
    uint16_t q = rd_pool_lit(off, j);
    uint32_t ql = (uint32_t)rd_g_level(lit_var(q));
    uint32_t wi = 768u + (ql >> 4);
    uint16_t bit = shl1_16(ql & 15u);
    uint16_t w = rd_g_msg_cv_lit(wi);
    if ((w & bit) == 0u) {
      wr_g_msg_cv_lit(wi, (uint16_t)(w | bit));
      distinct++;
    }
  }
  for (j = 0u; j < len && !g_trial_abort; j++) {
    uint16_t q = rd_pool_lit(off, j);
    uint32_t ql = (uint32_t)rd_g_level(lit_var(q));
    wr_g_msg_cv_lit(768u + (ql >> 4), 0u);
  }
  return distinct;
}
static uint32_t analyze_conflict(uint32_t *out_len, uint32_t *out_lbd) {
  uint32_t path_c = 0u, lidx = 1u, widx = 1u, t_idx = g_trail_top, blevel = 0u, lbd = 1u, i, steps;
  uint16_t p = 0u;
  uint8_t cur_is_learnt = g_confl_is_learnt;
  uint16_t cur_lid = g_confl_learnt_id;
  uint32_t first = 1u, converged = 0u;
  uint32_t lvl_floor = (g_dlevel > 0u) ? (uint32_t)rd_g_trail_lim(g_dlevel - 1u) : 0u;
  for (steps = 0u; steps < VAR_CAP && !g_trial_abort; steps++) {
    if (cur_is_learnt) {
      uint32_t off = rd_loff(cur_lid);
      if (off & IS_BIN_FLAG) {
        uint16_t l0 = (uint16_t)(off & 0x7FFFu);
        uint16_t l1 = (uint16_t)((off >> 15) & 0x7FFFu);
        uint8_t meta = rd_g_l_meta(cur_lid);
        if ((meta & META_USED_MASK) != META_USED_MASK) {
          wr_g_l_meta(cur_lid, (uint8_t)(meta | META_USED_MASK));
        }
        if (first || lit_var(l0) != lit_var(p)) {
          if (!analyze_lit(l0, &path_c, &lidx, &blevel)) return 0u;
        }
        if (first || lit_var(l1) != lit_var(p)) {
          if (!analyze_lit(l1, &path_c, &lidx, &blevel)) return 0u;
        }
      } else {
        uint8_t meta = rd_g_l_meta(cur_lid);
        uint32_t len = OFF_GET_LEN(off);
        uint32_t old_lbd = (uint32_t)(meta & META_LBD_MASK);
        uint32_t start = first ? 0u : 1u;
        uint32_t upd = ((meta & META_USED_MASK) != META_USED_MASK);
        if (!B3_NO_PROMO && old_lbd > 2u && len <= 32u) {
          uint32_t live_lbd = recompute_clause_lbd(off, len);
          if (live_lbd < old_lbd && live_lbd > 0u) {
          meta = PACK_META_U(live_lbd, 3u);
          upd = 1u;
          }
        }
        if (upd) wr_g_l_meta(cur_lid, (uint8_t)(meta | META_USED_MASK));
        for (i = start; i < len && !g_trial_abort; i++) {
          uint16_t q = rd_pool_lit(off, i);
          if (!analyze_lit(q, &path_c, &lidx, &blevel)) return 0u;
        }
      }
    } else if (first) {
      if (!analyze_lit(g_confl0, &path_c, &lidx, &blevel)) return 0u;
      if (!analyze_lit(g_confl1, &path_c, &lidx, &blevel)) return 0u;
      if (!analyze_lit(g_confl2, &path_c, &lidx, &blevel)) return 0u;
      if (!analyze_lit(g_confl3, &path_c, &lidx, &blevel)) return 0u;
    } else {
      if (!analyze_lit(g_ant0, &path_c, &lidx, &blevel)) return 0u;
      if (!analyze_lit(g_ant1, &path_c, &lidx, &blevel)) return 0u;
      if (!analyze_lit(g_ant2, &path_c, &lidx, &blevel)) return 0u;
      if (!analyze_lit(g_ant3, &path_c, &lidx, &blevel)) return 0u;
    }
    first = 0u;
    {
      uint32_t found_p = 0u;
      while (t_idx > lvl_floor && !g_trial_abort) {
        t_idx--;
        p = rd_g_trail(t_idx);
        if (get_seen(lit_var(p))) { found_p = 1u; break; }
      }
      if (g_trial_abort) return 0u;
      if (!found_p) { converged = 1u; break; }
    }
    set_seen(lit_var(p), 0u);
    if (path_c == 0u) { converged = 1u; break; }
    path_c--;
    if (path_c == 0u) { converged = 1u; break; }
    {
      uint32_t rsn = get_reason(lit_var(p));
      if (rsn == RSN_NONE) { converged = 1u; break; }
      if (rsn & RSN_LEARNT) {
        cur_is_learnt = 1u;
        cur_lid = (uint16_t)(rsn & 0xFFFFu);
      } else {
        cur_is_learnt = 0u;
        expand_gate_reason(p, rsn);
        if (g_trial_abort) return 0u;
      }
    }
  }
  if (!converged || g_trial_abort) { g_trial_abort = 1u; return 0u; }
  wr_g_learnt_tmp(0u, lit_neg(p));
  if (!B3_NO_SHRINK) lidx = shrink_learnt(lidx);
  if (g_trial_abort) return 0u;
  for (i = 1u; i < lidx && !g_trial_abort; i++) {
    uint16_t q = rd_g_learnt_tmp(i);
    uint32_t ql = (uint32_t)rd_g_level(lit_var(q));
    uint32_t wi = 768u + (ql >> 4);
    uint16_t bit = shl1_16(ql & 15u);
    uint16_t w = rd_g_msg_cv_lit(wi);
    if ((w & bit) == 0u) wr_g_msg_cv_lit(wi, (uint16_t)(w | bit));
  }
  for (i = 1u; i < lidx && !g_trial_abort; i++) {
    uint16_t q = rd_g_learnt_tmp(i);
    if (lit_redundant_deep(q)) {
      wr_g_learnt_tmp(i, (uint16_t)(q | 0x8000u));
    }
  }
  for (i = 1u; i < lidx && !g_trial_abort; i++) {
    uint16_t q = rd_g_learnt_tmp(i);
    uint16_t q0 = (uint16_t)(q & 0x7FFFu);
    uint32_t ql = (uint32_t)rd_g_level(lit_var(q0));
    wr_g_msg_cv_lit(768u + (ql >> 4), 0u);
    if ((q & 0x8000u) == 0u) {
      if (widx != i) wr_g_learnt_tmp(widx, q0);
      widx++;
    } else {
      set_seen(lit_var(q0), 0u);
    }
  }
  lidx = widx;
  {
#if !B3_NO_BUMPR
    uint32_t rb_cnt = 0u;
    for (i = 1u; i < lidx && rb_cnt < 10u && !g_trial_abort; i++) {
      uint16_t q = rd_g_learnt_tmp(i);
      uint32_t qv = lit_var(q);
      uint32_t rsn = get_reason(qv);
      if (rsn != RSN_NONE && (rsn & RSN_LEARNT)) {
        uint32_t cid = rsn & 0xFFFFu;
        uint32_t off = rd_loff(cid);
        if (off & IS_BIN_FLAG) {
          uint16_t l0 = (uint16_t)(off & 0x7FFFu);
          uint16_t l1 = (uint16_t)((off >> 15) & 0x7FFFu);
          uint32_t rv = (lit_var(l0) == qv) ? lit_var(l1) : lit_var(l0);
          if (!get_seen(rv) && rd_g_level(rv) > 0u) { bump_var(rv); rb_cnt++; }
        } else {
          uint8_t meta = rd_g_l_meta(cid);
          uint32_t len = OFF_GET_LEN(off);
          uint32_t rlbd = (uint32_t)(meta & META_LBD_MASK);
          if (rlbd <= 4u && len <= 12u) {
          uint32_t k;
          for (k = 1u; k < len && rb_cnt < 10u && !g_trial_abort; k++) {
          uint32_t rv = lit_var(rd_pool_lit(off, k));
          if (!get_seen(rv) && rd_g_level(rv) > 0u) { bump_var(rv); rb_cnt++; }
          }
          }
        }
      }
    }
#endif
  }
  for (i = 1u; i < lidx && !g_trial_abort; i++) {
    set_seen(lit_var(rd_g_learnt_tmp(i)), 0u);
  }
  if (g_trial_abort) return 0u;
  for (i = 1u; i < lidx && !g_trial_abort; i++) {
    uint16_t q = rd_g_learnt_tmp(i);
    uint32_t ql = (uint32_t)rd_g_level(lit_var(q));
    uint32_t wi = 768u + (ql >> 4);
    uint16_t bit = shl1_16(ql & 15u);
    uint16_t w = rd_g_msg_cv_lit(wi);
    if ((w & bit) == 0u) {
      wr_g_msg_cv_lit(wi, (uint16_t)(w | bit));
      lbd++;
    }
  }
  for (i = 1u; i < lidx && !g_trial_abort; i++) {
    uint16_t q = rd_g_learnt_tmp(i);
    uint32_t ql = (uint32_t)rd_g_level(lit_var(q));
    wr_g_msg_cv_lit(768u + (ql >> 4), 0u);
  }
  blevel = 0u;
  if (lidx > 1u) {
    uint32_t best = 1u;
    uint32_t best_l = (uint32_t)rd_g_level(lit_var(rd_g_learnt_tmp(1u)));
    for (i = 2u; i < lidx && !g_trial_abort; i++) {
      uint32_t ql;
      ql = (uint32_t)rd_g_level(lit_var(rd_g_learnt_tmp(i)));
      if (ql > best_l) { best_l = ql; best = i; }
    }
    blevel = best_l;
    if (best != 1u) {
      uint16_t t1 = rd_g_learnt_tmp(1u);
      uint16_t tb = rd_g_learnt_tmp(best);
      wr_g_learnt_tmp(1u, tb);
      wr_g_learnt_tmp(best, t1);
    }
  }
  *out_len = lidx;
  *out_lbd = lbd;
  return (lidx == 1u) ? 0u : blevel;
}
static uint32_t pick_branch_var(void) {
  while (g_heap_size > 0u && !g_trial_abort) {
    uint16_t top = rd_g_heap(0u);
    g_heap_size--;
    wr_g_hpos(top, H_NONE);
    if (g_heap_size > 0u) {
      uint16_t last = rd_g_heap(g_heap_size);
      heap_sift_down(0u, (uint32_t)last);
    }
    if (get_assign((uint32_t)top) == 0u) return (uint32_t)top;
  }
  return VAR_CAP;
}
static uint32_t peek_unassigned_top_act(void) {
  while (g_heap_size > 0u && !g_trial_abort) {
    uint16_t top = rd_g_heap(0u);
    if (get_assign((uint32_t)top) == 0u) return (uint32_t)rd_g_act(top);
    g_heap_size--;
    wr_g_hpos(top, H_NONE);
    if (g_heap_size > 0u) {
      uint16_t last = rd_g_heap(g_heap_size);
      heap_sift_down(0u, (uint32_t)last);
    }
  }
  return 0u;
}
static void snapshot_target_phase(void) {
  uint32_t i;
  g_best_trail = g_trail_top;
  for (i = 0u; i < 512u && !g_trial_abort; i++) {
    uint32_t w0 = rd_g_assign(i << 1);
    uint32_t w1 = rd_g_assign((i << 1) | 1u);
    uint32_t vm = 0u, bp = 0u, b;
    {
      uint32_t m0 = 1u, m1 = 1u << 16;
      for (b = 0u; b < 16u; b++) {
        uint32_t a0 = w0 & 3u, a1 = w1 & 3u;
        if (a0 != 0u) { vm |= m0; if (a0 == 1u) bp |= m0; }
        if (a1 != 0u) { vm |= m1; if (a1 == 1u) bp |= m1; }
        w0 >>= 2; w1 >>= 2; m0 <<= 1; m1 <<= 1;
      }
    }
    wr_g_best_valid(i, vm);
    wr_g_best_phase(i, bp);
  }
}
static void clear_target_phase(void) {
  uint32_t i;
  g_best_trail = 0u;
  for (i = 0u; i < 512u && !g_trial_abort; i++) {
    wr_g_best_valid(i, 0u);
  }
}
static int cdcl_solve(uint32_t max_conflicts) {
  uint32_t need_wipe = 0u, hard_wipe = 0u;
  while (!g_trial_abort) {
    int confl = bcp_propagate();
    if (g_trial_abort) return -1;
    if (g_unsat_root) return 0;
    if (confl) {
      uint32_t llen = 0u, llbd = 1u, blvl;
      uint32_t lrsn;
      g_conflicts++;
      if (g_dlevel == 0u) return 0;
      if (g_conflicts >= max_conflicts) return -1;
      blvl = analyze_conflict(&llen, &llbd);
      g_stat_sum_len += (uint64_t)llen;
      g_stat_sum_lbd += (uint64_t)llbd;
      backtrack_to(blvl);
      if (g_trial_abort) return -1;
      lrsn = add_learnt(llen, llbd);
      if (llen > 1u && lrsn != RSN_NONE) {
        enqueue_lit(rd_g_learnt_tmp(0u), lrsn);
      } else if (llen > 1u && lrsn == RSN_NONE) {
        hard_wipe = 1u;
      }
      if (g_l_ncls >= B3_WIPE_CLS || g_l_ncls >= LEARNT_CLS_CAP - 128u || g_ev_b_top + 1024u >= EV_POOL_B_CAP) {
        need_wipe = 1u;
      }
      g_act_inc_q8 += g_stable_mode ? 1212u : 256u;
      if ((g_act_inc_q8 >> 8) > 0xC000u) {
        uint32_t i;
        for (i = 1u; i < g_nvars && !g_trial_abort; i++) {
          uint16_t ci = rd_g_act(i);
          wr_g_act(i, (ci > 0x8000u) ? (uint16_t)(ci - 0x8000u) : 0u);
        }
        g_act_inc_q8 -= (0x8000u << 8);
        g_max_act = (g_max_act > 0x8000u) ? (g_max_act - 0x8000u) : 0u;
      }
      g_act_inc = g_act_inc_q8 >> 8;
      if (g_unsat_root) return 0;
      {
        int just_entered_stable = 0;
if (!B3_PURE_STABLE && g_conflicts >= g_mode_next_switch)
        {
          g_stable_mode ^= 1u;
          if (g_mode_span < 32768u) g_mode_span <<= 1;
          g_mode_next_switch = g_conflicts + g_mode_span;
          if (g_stable_mode) {
          just_entered_stable = 1;
          if ((g_sluby_u & (0u - g_sluby_u)) == g_sluby_v) { g_sluby_u++; g_sluby_v = 1u; }
          else { g_sluby_v <<= 1; }
          g_next_srest = g_conflicts + (g_sluby_v << B3_REST_SH);
          } else if (g_max_act + 16u > (g_act_inc_q8 >> 8)) {
          g_act_inc_q8 = (g_max_act + 16u) << 8;
          if ((g_act_inc_q8 >> 8) > 0xC000u) {
          uint32_t i;
          for (i = 1u; i < g_nvars && !g_trial_abort; i++) {
          uint16_t ci = rd_g_act(i);
          wr_g_act(i, (ci > 0x8000u) ? (uint16_t)(ci - 0x8000u) : 0u);
          }
          g_act_inc_q8 = (g_act_inc_q8 > (0x8000u << 8)) ? (g_act_inc_q8 - (0x8000u << 8)) : (256u << 8);
          g_max_act = (g_max_act > 0x8000u) ? (g_max_act - 0x8000u) : 0u;
          }
          g_act_inc = g_act_inc_q8 >> 8;
          }
        }
        {
          uint32_t lbd_q16 = llbd << 16;
          int do_rest = 0, force_root_rest = 0;
          if (g_conflicts == 1u) {
          g_lbd_fast = lbd_q16;
          g_lbd_slow = lbd_q16;
          } else {
          if (lbd_q16 >= g_lbd_fast) g_lbd_fast += (lbd_q16 - g_lbd_fast) >> 5;
          else                       g_lbd_fast -= (g_lbd_fast - lbd_q16) >> 5;
          if (lbd_q16 >= g_lbd_slow) g_lbd_slow += (lbd_q16 - g_lbd_slow) >> 13;
          else                       g_lbd_slow -= (g_lbd_slow - lbd_q16) >> 13;
          }
          g_confl_since_rest++;
          if (!g_stable_mode) {
          do_rest = (g_conflicts >= 100u && g_confl_since_rest >= 20u &&
          g_lbd_fast > g_lbd_slow + (g_lbd_slow >> 3));
          } else if (g_conflicts >= g_next_srest) {
          do_rest = 1;
          if ((g_sluby_u & (0u - g_sluby_u)) == g_sluby_v) { g_sluby_u++; g_sluby_v = 1u; }
          else { g_sluby_v <<= 1; }
          g_next_srest = g_conflicts + (g_sluby_v << B3_REST_SH);
          }
          if (B3_DO_REPHASE && g_conflicts >= g_next_rephase && !g_trial_abort) {
          if (just_entered_stable || (g_stable_mode && g_trail_top >= g_best_trail)) {
          g_next_rephase = g_conflicts + 1024u;
          } else {
          uint32_t i, mode = g_rephase_mode & 3u;
          uint32_t xs = g_phase_seed ^ g_conflicts ^ 0x42696942u;
          if (xs == 0u) xs = 0x42696942u;
          g_rephase_mode++;
          if (g_rephase_span < 30000u) g_rephase_span += 1500u;
          g_next_rephase = g_conflicts + g_rephase_span;
          for (i = 0u; i < 512u && !g_trial_abort; i++) {
          if (mode == 1u) {
          wr_g_phase(i, ~rd_g_phase(i));
          } else if (mode == 3u) {
          xs ^= xs << 13; xs ^= xs >> 17; xs ^= xs << 5;
          wr_g_phase(i, xs);
          } else {
          uint32_t vm = rd_g_best_valid(i);
          uint32_t bp = rd_g_best_phase(i);
          uint32_t cur = rd_g_phase(i);
          wr_g_phase(i, (cur & ~vm) | (bp & vm));
          }
          }
          if (mode == 1u || mode == 3u) clear_target_phase();
          force_root_rest = 1;
          }
          }
          if (hard_wipe || do_rest || force_root_rest) {
          if (hard_wipe) {
          backtrack_to(0u);
          reduce_learnts();
          hard_wipe = 0u;
          need_wipe = 0u;
          } else if (force_root_rest) {
          backtrack_to(0u);
          } else if (g_dlevel > 0u) {
          uint32_t top_act = peek_unassigned_top_act();
          uint32_t keep = 0u;
          while (keep < g_dlevel && !g_trial_abort) {
          uint16_t dl = rd_g_trail(rd_g_trail_lim(keep));
          uint32_t dv = lit_var(dl);
          uint8_t want_p = (g_stable_mode && g_best_trail > 0u && get_best_valid(dv))
          ? get_best_phase(dv) : get_phase(dv);
          uint16_t want_l = (uint16_t)((dv << 1) | (want_p ? 0u : 1u));
          if (dl != want_l || (uint32_t)rd_g_act(dv) < top_act) break;
          keep++;
          }
          if (B3_NO_REUSE) backtrack_to(0u);
          else if (keep < g_dlevel) backtrack_to(keep);
          }
          g_restarts++;
          g_confl_since_rest = 0u;
          }
        }
      }
    } else {
      uint32_t v;
      uint8_t ph;
      if (need_wipe) {
        reduce_learnts();
        need_wipe = 0u;
        if (g_trial_abort) return -1;
        if (g_unsat_root) return 0;
        if (g_qhead < g_trail_top) continue;
      }
      v = pick_branch_var();
      if (g_trial_abort) return -1;
      if (v == VAR_CAP) return 1;
      if (g_dlevel >= TLIM_CAP) return -1;
      if (g_trail_top > g_max_trail) g_max_trail = g_trail_top;
      if (g_conflicts >= 100u && g_trail_top > g_best_trail + 32u) {
        snapshot_target_phase();
        if (g_trial_abort) return -1;
      }
      g_decisions++;
      wr_g_trail_lim(g_dlevel, (uint16_t)g_trail_top);
      g_dlevel++;
      ph = (g_stable_mode && g_best_trail > 0u && get_best_valid(v)) ? get_best_phase(v) : get_phase(v);
      enqueue_lit((uint16_t)((v << 1) | (ph ? 0u : 1u)), RSN_NONE);
    }
  }
  return -1;
}
static int dec_verify_budget(uint32_t k) {
  if (g_verify_lo >= (uint64_t)k) { g_verify_lo -= (uint64_t)k; return 1; }
  if (g_verify_hi > 0u) { g_verify_hi--; g_verify_lo -= (uint64_t)k; return 1; }
  return 0;
}
static void extract_word_from_table(uint32_t base_idx, uint32_t *out_w) {
  uint32_t j, w = 0u, mb = 1u;
  for (j = 0u; j < 32u; j++) {
    uint16_t l = rd_g_msg_cv_lit(base_idx + j);
    if (l == LIT_T || (l != LIT_F && lit_val(l) == 1u)) w |= mb;
    mb <<= 1;
  }
  *out_w = w;
}
static int solve_kpin_one(const uint32_t cv1_masked[8], uint32_t phase_seed, uint32_t max_conflicts,
          uint32_t out_cv_got[8], uint32_t out_m1a[16], uint32_t out_m1b[16]) {
  uint32_t i, h1[8], h2[8], diff = 0u, hdiff = 0u, pin_bad = 0u;
  int res;
  g_phase_seed = phase_seed;
  reset_trial_budgets();
  build_kpin_instance(cv1_masked);
  if (g_trial_abort || g_unsat_root) return g_build_overflow ? -2 : 0;
  res = cdcl_solve(max_conflicts);
  if (res != 1 || g_trial_abort) return res;
  for (i = 0u; i < 8u; i++) extract_word_from_table(512u + (i << 5), &out_cv_got[i]);
  for (i = 0u; i < 16u; i++) {
    extract_word_from_table(i << 5, &out_m1a[i]);
    out_m1b[i] = out_m1a[i] + ((i == 2u) ? B3_DM_M2 : (i == 3u) ? B3_DM_M3
          : (i == 11u) ? B3_DM_M11 : (i == 13u) ? B3_DM_M13 : 0u);
    diff |= (out_m1a[i] ^ out_m1b[i]);
  }
  for (i = 0u; i < 8u; i++) pin_bad |= ((out_cv_got[i] ^ cv1_masked[i]) & pin_mask_word(i));
    if (!dec_verify_budget(2u)) return -1;
  blake3_r3_compress(out_cv_got, out_m1a, 0u, 0u, 64u, 10u, h1);
  blake3_r3_compress(out_cv_got, out_m1b, 0u, 0u, 64u, 10u, h2);
  for (i = 0u; i < 8u; i++) {
    hdiff |= (h1[i] ^ h2[i]);
  }
  return (diff != 0u && hdiff == 0u && pin_bad == 0u) ? 1 : -3;
}
static int dec_b0_budget(void) {
  if (g_b0_lo > 0u) { g_b0_lo--; return 1; }
  if (g_b0_hi > 0u) { g_b0_hi--; g_b0_lo = 0xFFFFFFFFFFFFFFFFULL; return 1; }
  return 0;
}
static int trials_remaining(void) {
  return (g_trials_lo != 0u) || (g_trials_hi != 0u);
}
static void dec_trials_budget(void) {
  if (g_trials_lo > 0u) { g_trials_lo--; return; }
  if (g_trials_hi > 0u) { g_trials_hi--; g_trials_lo = 0xFFFFFFFFFFFFFFFFULL; }
}
static int phase0_find_b0(const uint32_t iv[8], uint32_t b0[16], uint32_t cv1[8]) {
  while (dec_b0_budget()) {
    b0[0]++;
    if (b0[0] == 0u) {
      b0[1]++;
      if (b0[1] == 0u) {
        b0[12]++;
        if (b0[12] == 0u) b0[13]++;
      }
    }
    blake3_r3_compress(iv, b0, 0u, 0u, 64u, 1u, cv1);
    if (cv1[5] == B3_CV5_STAR) return 1;
  }
  return 0;
}
int run_blake3_r3_kpin_attack(void) {
  uint32_t iv[8] = {B3_IV0, B3_IV1, B3_IV2, B3_IV3, B3_IV4, B3_IV5, B3_IV6, B3_IV7};
  uint32_t seed_rnd[8], phase_msg[16], phase_out[8], b0[16], cv1[8], cv1_masked[8], cv_got[8], m1a[16], m1b[16];
  uint32_t i, s_idx;
  g_b0_hi = B3_MAX_B0_HI;
  g_b0_lo = B3_MAX_B0_LO;
  g_trials_hi = B3_MAX_TRIALS_HI;
  g_trials_lo = B3_MAX_TRIALS_LO;
  init_verify_budget();
  independent_uniform_random256(seed_rnd);
  b0[0] = 0u; b0[1] = 0u; b0[2] = B3_TAG_M2; b0[3] = B3_TAG_M3;
  b0[4] = seed_rnd[0]; b0[5] = seed_rnd[1]; b0[6] = seed_rnd[2]; b0[7] = seed_rnd[3];
  b0[8] = seed_rnd[4]; b0[9] = seed_rnd[5]; b0[10] = seed_rnd[6]; b0[11] = seed_rnd[7];
  b0[12] = 0u; b0[13] = 0u; b0[14] = 0u; b0[15] = 0u;
  while (trials_remaining() && phase0_find_b0(iv, b0, cv1)) {
    dec_trials_budget();
    for (i = 0u; i < 8u; i++) cv1_masked[i] = cv1[i] & pin_mask_word(i);
    for (s_idx = 0u; s_idx < B3_MAX_SEEDS; s_idx++) {
      int r;
      uint32_t cv_diff = 0u;
      phase_msg[0] = (uint32_t)g_trials_lo;
      phase_msg[1] = (uint32_t)(g_trials_lo >> 32);
      phase_msg[2] = (uint32_t)g_trials_hi;
      phase_msg[3] = (uint32_t)(g_trials_hi >> 32);
      phase_msg[4] = s_idx;
      for (i = 5u; i < 16u; i++) phase_msg[i] = 0u;
      if (!dec_verify_budget(1u)) return 0;
      blake3_r3_compress(cv1_masked, phase_msg, 0u, 0u, 64u, 2u, phase_out);
      r = solve_kpin_one(cv1_masked, phase_out[0], B3_MAX_CONFLICTS, cv_got, m1a, m1b);
      if (r == 1) {
        for (i = 0u; i < 8u; i++) cv_diff |= (cv_got[i] ^ cv1[i]);
        if (cv_diff == 0u) {
          uint32_t cv_chk[8], h1[8], h2[8], hdiff = 0u, mdiff = 0u;
          if (!dec_verify_budget(3u)) return 0;
          blake3_r3_compress(iv, b0, 0u, 0u, 64u, 1u, cv_chk);
          blake3_r3_compress(cv_chk, m1a, 0u, 0u, 64u, 10u, h1);
          blake3_r3_compress(cv_chk, m1b, 0u, 0u, 64u, 10u, h2);
          for (i = 0u; i < 8u; i++) { cv_diff |= (cv_chk[i] ^ cv1[i]); hdiff |= (h1[i] ^ h2[i]); }
          for (i = 0u; i < 16u; i++) mdiff |= (m1a[i] ^ m1b[i]);
          if (cv_diff == 0u && hdiff == 0u && mdiff != 0u) {
          g_out_b0_0=b0[0]; g_out_b0_1=b0[1]; g_out_b0_2=b0[2]; g_out_b0_3=b0[3];
          g_out_b0_4=b0[4]; g_out_b0_5=b0[5]; g_out_b0_6=b0[6]; g_out_b0_7=b0[7];
          g_out_b0_8=b0[8]; g_out_b0_9=b0[9]; g_out_b0_10=b0[10]; g_out_b0_11=b0[11];
          g_out_b0_12=b0[12]; g_out_b0_13=b0[13]; g_out_b0_14=b0[14]; g_out_b0_15=b0[15];
          g_out_m1a_0=m1a[0]; g_out_m1a_1=m1a[1]; g_out_m1a_2=m1a[2]; g_out_m1a_3=m1a[3];
          g_out_m1a_4=m1a[4]; g_out_m1a_5=m1a[5]; g_out_m1a_6=m1a[6]; g_out_m1a_7=m1a[7];
          g_out_m1a_8=m1a[8]; g_out_m1a_9=m1a[9]; g_out_m1a_10=m1a[10]; g_out_m1a_11=m1a[11];
          g_out_m1a_12=m1a[12]; g_out_m1a_13=m1a[13]; g_out_m1a_14=m1a[14]; g_out_m1a_15=m1a[15];
          g_out_m1b_0=m1b[0]; g_out_m1b_1=m1b[1]; g_out_m1b_2=m1b[2]; g_out_m1b_3=m1b[3];
          g_out_m1b_4=m1b[4]; g_out_m1b_5=m1b[5]; g_out_m1b_6=m1b[6]; g_out_m1b_7=m1b[7];
          g_out_m1b_8=m1b[8]; g_out_m1b_9=m1b[9]; g_out_m1b_10=m1b[10]; g_out_m1b_11=m1b[11];
          g_out_m1b_12=m1b[12]; g_out_m1b_13=m1b[13]; g_out_m1b_14=m1b[14]; g_out_m1b_15=m1b[15];
          return 1;
          }
        }
      }
    }
  }
  return 0;
}
```

## Appendix B: `preproc_refc2_k220.c`
```c
/* preproc_refc2_k220.c - Freestanding ISO C99 preprocessing driver (BLAKE3 r=3
 * REF_c2 k=220; integer-only, no libc/FP/varshift/mul/div/manual ticks). */
#include <stdint.h>
#define PA32 __attribute__((aligned(32)))
static uint32_t pmc;
static uint64_t c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14,c15,c16,c17;
#define B3_MAX_CONFLICTS pmc
#define B3_CAP_RD_AB6 c0
#define B3_CAP_WR_AB6 c1
#define B3_CAP_RD_AB7 c2
#define B3_CAP_WR_AB7 c3
#define B3_CAP_RD_AB8 c4
#define B3_CAP_WR_AB8 c5
#define B3_CAP_RD_AB9 c6
#define B3_CAP_WR_AB9 c7
#define B3_CAP_RD_AB10 c8
#define B3_CAP_WR_AB10 c9
#define B3_CAP_RD_AB11 c10
#define B3_CAP_WR_AB11 c11
#define B3_CAP_RD_AB12 c12
#define B3_CAP_WR_AB12 c13
#define B3_CAP_RD_AB14 c14
#define B3_CAP_WR_AB14 c15
#define B3_CAP_RD_AB15 c16
#define B3_CAP_WR_AB15 c17
#include "b3_r3_refc2_selfcontained_v3.c"

static uint32_t g_pp_dh[512] PA32,g_pp_b0[2048] PA32,g_pp_cv[1024] PA32;
static uint64_t g_pp_mx[256] PA32,g_pp_oc[256] PA32,g_p_hi,g_p_lo;
static uint32_t rd_dh(uint32_t i){return g_pp_dh[i&511u];}
static void wr_dh(uint32_t i,uint32_t v){g_pp_dh[i&511u]=v;}
static uint32_t rd_b0(uint32_t i){return g_pp_b0[i&2047u];}
static void wr_b0(uint32_t i,uint32_t v){g_pp_b0[i&2047u]=v;}
static uint32_t rd_cv(uint32_t i){return g_pp_cv[i&1023u];}
static void wr_cv(uint32_t i,uint32_t v){g_pp_cv[i&1023u]=v;}
static uint64_t rd_mx(uint32_t i){return g_pp_mx[i&255u];}
static void wr_mx(uint32_t i,uint64_t v){g_pp_mx[i&255u]=v;}
static uint64_t rd_oc(uint32_t i){return g_pp_oc[i&255u];}
static void wr_oc(uint32_t i,uint64_t v){g_pp_oc[i&255u]=v;}
static inline uint32_t pp_compat(uint32_t d,uint32_t x){
  uint32_t c=d^x,bad=(~(c^d))&((c>>1)^c)&0x7FFFFFFFu;
  return ((c&1u)==0u)&&(bad==0u);
}
/* (a) offline_preprocessing_diff_search: hard 2^48 (ka,kb,rx) scan, <=64 hits. */
static uint32_t preproc_diff_scan(void){
  uint32_t ka,kb,rx,b=0u;
  for(ka=0u;ka<65536u;ka++){
    uint32_t ka32=ka<<16,nka=0u-ka;
    for(kb=0u;kb<65536u;kb++){
      uint32_t kb32=kb<<16,nkb=0u-kb32;
      uint32_t ab=(ka!=0u)&&(kb!=0u)&&pp_compat(kb32,kb32)&&pp_compat(nkb,kb32);
      for(rx=0u;rx<65536u;rx++){
        uint32_t rx32=rx<<16;
        uint32_t ok=ab&&(rx!=0u)&&pp_compat(nka,rx)&&pp_compat(nkb,rx32)&&pp_compat(ka32,rx32);
        if(ok&&b<192u){wr_dh(b,ka);wr_dh(b+1u,kb);wr_dh(b+2u,rx);b+=3u;}
      }
    }
  }
  return b;
}
static int pp_dec_b0(void){
  if(g_p_lo>0u){g_p_lo--;return 1;}
  if(g_p_hi>0u){g_p_hi--;g_p_lo=0xFFFFFFFFFFFFFFFFULL;return 1;}
  return 0;
}
/* (b) offline_preprocessing_b0_mining: shared hard 2^40 stop (<=80 hits). */
static uint32_t preproc_mine_b0(uint32_t slot,uint32_t want,uint32_t s0,uint32_t s1){
  uint32_t iv[8]={B3_IV0,B3_IV1,B3_IV2,B3_IV3,B3_IV4,B3_IV5,B3_IV6,B3_IV7};
  uint32_t b0[16],cv[8],i,f=0u;
  b0[0]=0u;b0[1]=0u;b0[2]=B3_TAG_M2;b0[3]=B3_TAG_M3;
  b0[4]=s0;b0[5]=s1;b0[6]=s0^0x9E3779B9u;b0[7]=s1^0x85EBCA6Bu;
  b0[8]=s0^0xC2B2AE35u;b0[9]=s1^0x27D4EB2Fu;b0[10]=s0+s1;b0[11]=s0^s1;
  b0[12]=0u;b0[13]=0u;b0[14]=0u;b0[15]=0u;
  while(f<want&&pp_dec_b0()){
    if(++b0[0]==0u&&++b0[1]==0u&&++b0[12]==0u)b0[13]++;
    blake3_r3_compress(iv,b0,0u,0u,64u,1u,cv);
    if(cv[5]==B3_CV5_STAR){
      uint32_t sb=slot+f;
      for(i=0u;i<16u;i++)wr_b0((sb<<4)+i,b0[i]);
      for(i=0u;i<8u;i++)wr_cv((sb<<3)+i,cv[i]);
      f++;
    }
  }
  return f;
}
/* Stage-A: 3x frozen (wr_8=4096), 4M confl; Stage-B: frozen, 1.8M. */
static void pp_set_caps(uint32_t a){
  pmc=a?4000000u:1800000u;c5=4096ULL;
  c0=a?27123139557ULL:9041046519ULL;c1=a?4642554309ULL:1547518103ULL;
  c2=a?90788554779ULL:30262851593ULL;c3=a?14582476920ULL:4860825640ULL;
  c4=a?3806493645ULL:1268831215ULL;c6=a?37230179691ULL:12410059897ULL;
  c7=a?13435967082ULL:4478655694ULL;c8=a?77178268512ULL:25726089504ULL;
  c9=a?15875784495ULL:5291928165ULL;c10=a?12445623462ULL:4148541154ULL;
  c11=a?5797078785ULL:1932359595ULL;c12=a?39311612310ULL:13103870770ULL;
  c13=a?6244740684ULL:2081580228ULL;c14=a?30692362170ULL:10230787390ULL;
  c15=a?9980894130ULL:3326964710ULL;c16=a?21431553036ULL:7143851012ULL;
  c17=a?6333338250ULL:2111112750ULL;
}
static void um(uint32_t i,uint64_t cap,uint64_t left){
  uint64_t u=cap-left;if(u>rd_mx(i))wr_mx(i,u);
}
static int pp_run_one(uint32_t slot,uint32_t t,uint32_t a){
  uint32_t cm[8],pm[16],po[8],cvg[8],ma[16],mb[16],i;
  for(i=0u;i<8u;i++)cm[i]=rd_cv((slot<<3)+i)&pin_mask_word(i);
  pm[0]=t;pm[1]=a;for(i=2u;i<16u;i++)pm[i]=0u;
  blake3_r3_compress(cm,pm,0u,0u,64u,2u,po);
  pp_set_caps(a);
  return solve_kpin_one(cm,po[0],pmc,cvg,ma,mb);
}
/* (c) offline_preprocessing_calib_trials + ceil(1.25*m) cap select. */
static uint32_t preproc_stage_a_calib_and_select_caps(uint32_t n){
  uint32_t t,i,sat=0u;if(n>32u)n=32u;
  for(i=0u;i<18u;i++)wr_mx(i,0ULL);
  for(t=0u;t<n;t++){
    if(pp_run_one(t,t,1u)==1)sat++;
    um(0u,c0,g_rd_ab6_left);um(1u,c1,g_wr_ab6_left);um(2u,c2,g_rd_ab7_left);
    um(3u,c3,g_wr_ab7_left);um(4u,c4,g_rd_ab8_left);um(5u,c5,g_wr_ab8_left);
    um(6u,c6,g_rd_ab9_left);um(7u,c7,g_wr_ab9_left);um(8u,c8,g_rd_ab10_left);
    um(9u,c9,g_wr_ab10_left);um(10u,c10,g_rd_ab11_left);um(11u,c11,g_wr_ab11_left);
    um(12u,c12,g_rd_ab12_left);um(13u,c13,g_wr_ab12_left);um(14u,c14,g_rd_ab14_left);
    um(15u,c15,g_wr_ab14_left);um(16u,c16,g_rd_ab15_left);um(17u,c17,g_wr_ab15_left);
  }
  for(i=0u;i<18u;i++){
    uint64_t m=rd_mx(i),c=m+((m+3ULL)>>2);
    wr_oc(i,(i==5u&&c>4096ULL)?4096ULL:c);
  }
  return sat;
}
/* (d) offline_preprocessing_holdout_trials: 32 runs at frozen 1.25x caps. */
static uint32_t preproc_stage_b_holdout(uint32_t n){
  uint32_t t,sat=0u;if(n>32u)n=32u;
  for(t=0u;t<n;t++)if(pp_run_one(32u+t,t,0u)==1)sat++;
  return sat;
}
uint32_t run_preproc_k220(void){
  uint32_t nd=preproc_diff_scan(),nc,nh,sa,sb;
  g_p_hi=0ULL;g_p_lo=1099511627776ULL; /* hard 2^40 stop */
  nc=preproc_mine_b0(0u,32u,0x426999A9u,0u);
  nh=preproc_mine_b0(32u,48u,0x694299A9u,0u);
  sa=preproc_stage_a_calib_and_select_caps(nc);
  sb=preproc_stage_b_holdout(nh);
  return (nd^(sa<<8)^(sb<<16))+rd_dh(0u)+rd_b0(0u)+(uint32_t)rd_oc(0u);
}
```
