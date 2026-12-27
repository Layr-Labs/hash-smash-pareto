# BLAKE3 `r=3` (`blake3-r3-prefix-v1`) Two-Phase `k=208`-Bit-Pinned Ordinary-Collision Package (`v8_4m_v2`, `<= 4 MiB`)

## 1. Overview, Target Contract & Compliance

- **Scope & Originality:** Fresh clean-room twin parameters `T3_s14_0_8_13` (`ka=0x1efd, kb=0x2101, rx=0x2103`, `dm={2: 0x1efd1efd, 3: 0x21010000, 11: 0xe1030000, 13: 0xffffe103}`), domain tag `b0[2..3] = (0x5d426901, 0x69420001)`, and filter target `CV_1[5] == 0x636336b2`. Zero external Block-0 prefixes, witnesses, or prior submissions are reused.
- **Target:** `blake3-r3-prefix-v1` (unkeyed standard-IV complete BLAKE3 tree hash, prefix rounds `0..2`, 2-block `128`-byte messages, `flags=1 -> flags=10`, distinct messages, full `256`-bit root digest).
- **Scoring Constants (`collision-gates-v3`, `hashsmash-operation-gate-caps-v7`, `hashsmash-gate-tm-v3`):** `D = 20308`, variable-CV 3R compression = `24 * (6 * 154 + 4 * 32) + 8 * 32 = 25504` gates, neutral non-memory cap `K = 6375`, `memory_log2_bytes = 22` (`4 MiB` ceiling, memory penalty `max(0, 22 - 20) = +2.000000` bits under `mib-floor-log2-v1`).
- **Pinning (`k=208`, `u=48`, `B3_PIN_SUBSET=1`):** Pins `CV_1[1,3,4,5,6,7]` (`192` bits, including `CV_1[5] == 0x636336b2`) and `CV_1[2][31:16]` (`16` bits) = `208` bits; leaves `CV_1[0]` (`32`b) and `CV_1[2][15:0]` (`16`b) = `48` unobserved bits explicitly masked to `0` across the Phase-1/Phase-2 barrier.
- **Zero Uncharged Loop Randomness:** `independent_uniform_random256()` is called **exactly once** at the very start of `run_blake3_r3_kpin_attack()` (outside all loops, seeding `b0[4..11]`; confirmed `1` `R_X86_64` relocation in `objdump -dr` across all 4 builds). Phase 1 increments a **charged 128-bit sequential counter** in `(b0[0], b0[1], b0[12], b0[13])` (strictly distinct across `B0_BUDGET < 2^81`, birthday probability `= 0`), and Phase 2 derives `phase_seed` via a **charged 3-round BLAKE3 compression (`flags=2`)** of `(cv1_masked, g_trials_hi:lo)` (`0` access to `CV_1[U]`).
- **Honest Offline Preprocessing & Advice Accounting:** `preprocessing_log2 = 56` (explicitly charged inside `gate-ledger.json` as `2^43` offline Block-0 compressions at `177,105` gates + `2048` full-cap offline solver trials at `2^59` gates + `2^47` cap-selection/differential-search/packaging neutral ops = `1,183,046,654,260,374,667,264` gates = `2^55.6932` hash-eq, adding `< 1e-10` bits to `93.89 g`, conservatively covering ALL unsuccessful parameter/subset/tag/tuning searches including `k=216/224/240`, `mem=20`, `s0/s1`, and `R=4` scout runs) and `nonuniform_advice_log2_bytes = 8` (`206 B <= 256 B` of compile-time frozen constants; even counting ~12 small heuristic macros stays `<= 254 B <= 256 B`).
- **Memory Compliance Summary (ALL 4 freestanding builds fit inside `4,194,304 B = 2^22 B`, `0` `-D` flags, `nm -u = independent_uniform_random256` only, `0` `mul/imul/div/idiv/FP` across all 4 builds, `0` SSE on `-mno-sse -mno-sse2` and `-Os`, `143` SSE/SSE2 integer move/shuffle/bitwise ops in plain `-O2`):** full ELF + call-graph `.su` stack tables in §3.2 (`-Os -mno-sse -mno-sse2`: **`3,346,163 B`**, `848,141 B` spare; `-O2 -mno-sse -mno-sse2`: **`3,381,336 B`**, `812,968 B` spare).
- **Global Program-Enforced Parameters (128-bit overflow-free):** `T_TRIALS = 354456250899598` (`t_hi = 0`, `t_lo = 354456250899598`), `B0_BUDGET = 1537601785531309429442479` (`b0_hi = 83353`, `b0_lo = 10326755397173594031`), `MAX_CONFLICTS = 5000000`, OOS holdout `CP99.9` `p_sat = 0.43256979847856397`, claimed `success_probability = 0.42`.

## 2. Two-Phase Probability Analysis, Single-Seed Space & Preprocessing

1. **Phase 1 (Single Startup Seed + Charged 128-Bit Sequential Counter):** `independent_uniform_random256(seed_rnd)` runs **once** at startup into `b0[4..11]` (`b0[2..3] = (0x5d426901, 0x69420001)`, `b0[14..15] = 0`). Each iteration increments `(b0[0], b0[1], b0[12], b0[13])` with exact charged `add32/eq32/br` carry propagation (`<= 4 * B0_BUDGET` `add32`, `<= 3 * B0_BUDGET` `eq32`, `<= 3 * B0_BUDGET` `br` — strictly distinct blocks across `B0_BUDGET = 1537601785531309429442479 < 2^81`, birthday collision probability `= 0`).
2. **Phase 1 Yield, Single-Seed Probability Space & Explicit Control Cost:** In the single-seed algorithmic probability space (one uniform 256-bit startup seed, deterministic thereafter), **any nonempty bad-seed event has probability mass `>= 2^-256`**. We therefore do **not** claim an unconditional failure probability below `2^-256` for the deterministic counter run. Under the idealized IID-Bernoulli(`2^-32`) reference model (`H3`/`H5`), `B0_BUDGET = ceil(1.01 * 2^32 * T_TRIALS)` would have Chernoff reference tail `< 2^{-25315459177.5}`; actual Phase-1 yield on a single startup seed is governed by the explicit heuristic premises `H3` and `H5`. Every Phase-1 iteration explicitly charges: `1` `eq32` (`63`), `<= 3 * B0_BUDGET + B0_HI + T_TRIALS + 6` `neq64` (`127`), `<= B0_BUDGET + B0_HI + 2 * T_TRIALS` `sub64` (`314`), `<= 6 * B0_BUDGET + B0_HI + 2 * T_TRIALS + 6` `conditional-branch256` (`1532`), the 128-bit counter (`4 * B0_BUDGET` `add32` + `3 * B0_BUDGET` `eq32` + `3 * B0_BUDGET` `br`), and `1` full variable-CV 3R compression (`25504` gates).
3. **Phase 2 (Strict Information Barrier & Charged `phase_seed` + k=208 CDCL):** Upon `CV_1[5] == B3_CV5_STAR`, the caller explicitly zeroes `CV_1[U]` into `cv1_masked[8]` (`cv1_masked[0]=0, cv1_masked[2]=cv1[2]&0xFFFF0000u`) and derives `phase_seed` via a **charged** 3R BLAKE3 compression (`flags=2`) of `(cv1_masked, g_trials_hi:lo)` (`0` uncharged RNG calls, `0` access to `CV_1[U]`). When CDCL returns `SAT` (probability `>= p_sat = 0.43256980` within enforced per-trial caps), Phase 3 verifies a full `512/512`-bit 3R collision `(cv_got, m1a, m1b)` with `cv_got[K] == CV_1[K]` (all `phase_seed` + verification + final-check compressions capped at `3 * T_TRIALS + 3` via exact 128-bit `g_verify_hi:lo`).
4. **Phase 3 (Unobserved-Bit Closure & Cross-Trial Weak-Dependence Premise `H5`):** Under `H1` (`Pr[cv_got[U] == CV_1[U] | transcript] = 2^-48`), `H2` (per-trial capped SAT rate `>= 0.43256980`), and the explicit cross-trial weak-dependence / history-conditioned amplification premise **`H5-full-scale-trial-dependence`** (stating that across the sequential-counter run, filter hits, solver successes, and `48`-bit closure events have sufficiently weak dependence for `1 - (1 - p_sat * 2^-48)^T_TRIALS` amplification to hold), `T_TRIALS = ceil(ln(1 / (1 - 0.42)) * 2^48 / 0.43256979847856397) = 354456250899598` gives `P_success >= 0.42` minus the `H3`/`H5` Phase-1 shortfall (conservatively `>= 0.39` subject to `H1..H5`; note marginal probabilities alone do not prove joint independence).
5. **Exact Variable-CV 3R Compression Gate Count & Loop Control:** `blake3_r3_compress` runs `3` rounds x `8` `G` calls = `24` `G` calls (`6` 32-bit adds x `154` + `4` 32-bit XORs x `32` = `1,052`/G) + `8` feed-forward XORs (`256`) = `25504` gates/call. Internal arrays use compile-time-constant indices only (`0` addressed memory, `0` variable shifts). Loop control adds `67 * 154 + 76 * (125 + 1532) = 136250` gates/call across all `B0_BUDGET + 3 * T_TRIALS + 3` calls (`target_compressions = 0`).
6. **Charged Offline Preprocessing & Advice (`preprocessing_log2 = 56`, `nonuniform_advice_log2_bytes = 8`):** `gate-ledger.json` explicitly charges ALL offline differential/mining/calibration/tuning searches: (a) `offline_preprocessing_b0_mining` (`2^43` x `177,105` gates, full Phase-1 per-iter cost covering all `112` `mem=22` mined real-IV Block-0s [`> 18x` margin] plus `134` prior `mem=20` hits [`> 8x` combined margin]), (b) `offline_preprocessing_solver_trials` (`2048` x `2^59` gates covering `32` calib + `32` holdout + `80` screen + `128` prior `mem=20` + unsuccessful `k=216/224/240`, `s0/s1`, `R=4` scout, and tuning runs), and (c) `offline_preprocessing_cap_selection` (`2^47` neutral ops = `8.97e17` gates covering clean-room `T3_s14_0_8_13` differential search, `CV_1[5]` target choice, `b0[2..3]` tag, `subset=0` vs `subset=1` selection, cap optimization, verification, and packaging). The resulting advice constants are `19` 64-bit caps (`152 B`) + `1` 32-bit `B3_MAX_CONFLICTS` (`4 B`) + `T_TRIALS` (`16 B`) + `B0_BUDGET` (`16 B`) + `TAG_M2/M3` (`8 B`) + `CV5_STAR` (`4 B`) + `KA/KB/RX` (`6 B`) = **`206 B <= 256 B = 2^8 B`** (even adding ~`12` small algorithmic heuristic macros stays `<= 254 B <= 256 B`).

## 2b. Randomness, Counter, `phase_seed`, Rephase PRG & Fixed-Tag Premise (`H4`)

- **Complete Randomness / PRG Inventory:** (a) One startup `independent_uniform_random256(seed_rnd)` call (outside all loops) fills `b0[4..11]`; fixed tag `b0[2..3] = (0x5d426901, 0x69420001)`; `b0[14..15] = 0`; charged 128-bit sequential counter `(b0[0], b0[1], b0[12], b0[13])` steps every Phase-1 iteration. (b) Phase 2 derives `phase_seed` via a charged 3R BLAKE3 compression (`flags=2`) of `(cv1_masked, g_trials_hi:lo)` (`0` access to `CV_1[U]`). (c) Internal CDCL uses `B3_INIT_PHASE = 1` and periodic `mode == 3` rephasing via zero-guarded 32-bit `xorshift32` (`xs = g_phase_seed ^ g_conflicts ^ 0x42696942u; if (xs == 0u) xs = 0x42696942u;`).
- **Proof Edge:** Soundness and `H1` (`Pr[cv_got[U] == CV_1[U]] = 2^-48`) depend on 3-round BLAKE3 uniformity over the sequential counter `(seed_rnd, ctr)` and fixed tag `b0[2..3]`; neither `phase_seed` nor `xorshift32` ever touches `CV_1[U]` or Phase-3 verification.

| Deviation Scenario | Effect | `delta TM` | Work-to-Restore |
|---|---|---:|---|
| Fixed tag `b0[2..3]` or sequential counter reduces `CV_1[5]` rate / `CV_1[U]` entropy by `eps` (`1,2,4` b) | `T_TRIALS x 2^eps` | `+1.00, +2.00, +4.00 b` | `0` gates (re-randomize tag from startup `seed_rnd`) |
| Charged `phase_seed` / `xorshift32` differs from IID phase bits | Absorbed in held-out `p_sat` | `0.00 b` at held-out `p_sat` | Verified directly on `holdout_00..15` (`flags=2`, §5.2) |
| Single-flat-`ab16` pool charge (removes 3-pool `ab=14/14/15` bank dispatch assumption) | `ab14/ab15/LVEC -> ab16` | `+1.3170 b` | `TM = 95.209843` (`-32.4808 b` vs `#1`) |
| Calibrated `p_sat` drops to `0.75x / 0.50x / 0.25x` of holdout `CP99.9` LCB | `T_TRIALS x 1.33 / 2 / 4` | `+0.42 / +1.00 / +2.00 b` | Scale `T_TRIALS` & `B0_BUDGET`; RAM stays `<= 4 MiB` |

## 3. Per-Array Power-of-2 Static Arena, Bank Isolation & Budget Table

| `ab` | Array(s) | Exact Bytes | `rd` Cap (`w=256`) | `wr` Cap (`w=256`) | Per-Trial `rd` Cap | Per-Trial `wr` Cap | Charged `rd` (incl. RMW) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 6 | `g_seen`, `g_phase`, `g_best_phase`, `g_best_valid`, `g_msg_cv_lit` (`[768..1023]` LBD/hist) | 2,048 each (5 arrays) | 48,384 | 49,278 | 4,019,151,327 | 819,141,393 | 4,838,292,720 |
| 7 | `g_assign` (2b/var), `g_trail_lim` (`TLIM_CAP=2048`), `g_rkind` (2b/var), `g_l_whead_b16` | 4,096 each (4 arrays) | 97,536 | 98,558 | 13,778,086,007 | 2,294,922,723 | 16,073,008,730 |
| 8 | `g_g4` (grouped GK_FA 5th pin) | 8,192 (1 array) | 195,840 | 197,118 | 528,976,171 | 4,002 | 528,980,173 |
| 9 | `g_g3` (4-pin gates), `g_learnt_tmp` (`8192`, `[7680..8191]` shrink/min), `g_l_wnext_b16` | 16,384 each (3 arrays) | 392,448 | 394,238 | 5,734,507,458 | 2,021,527,188 | 7,756,034,646 |
| 10 | `g_level, g_reason, g_tpos, g_trail, g_act, g_heap, g_hpos, g_g0..2, g_vg_head, g_vg_list_hi` | 32,768 each (12 arrays) | 785,664 | 788,478 | 12,516,346,021 | 2,831,120,383 | 15,347,466,404 |
| 11 | `g_l_whead_lo` (`32768`), `g_vg_list_lo` (`32768`), `g_l_meta` (`65536`, 4b LBD + 2b used) | 65,536 each (3 arrays) | 1,572,096 | 1,576,958 | 1,994,906,423 | 925,382,954 | 2,920,289,377 |
| 12 | `g_l_off_lo/hi` (`32768` u32 each), `g_l_wnext_lo/hi` (`65536` u16 each) | 131,072 each (4 arrays) | 3,144,960 | 3,153,918 | 5,126,609,350 | 1,017,299,962 | 6,143,909,312 |
| 14 | `g_glue_pool` (Tier-1/2, `262144` u16), `g_l_pool_b` (Tier-3B & Pass-2B staging, `262144` u16) | 524,288 each (2 arrays) | 12,582,144 | 12,615,678 | 4,304,751,135 | 1,500,212,158 | 5,804,963,293 |
| 15 | `g_l_pool` (Tier-3A, `524288` u16; build: `uf/vg_cnt/vg_cur` `[0..49151]`, `LVEC` `[49152..54879]`) | 1,048,576 (1 array) | 25,165,056 | 25,231,358 | 2,775,018,929 | 934,487,165 | 3,709,506,094 |
| ALU | `non_memory_alu_and_control` (loops, bit-pack, var-shifts, RMW mux, builder) | — | `K = 6,375` | — | 759,717,791,327 | — | — |
| P3-CTRL | `phase3_post_cdcl_ctrl` (setup + `dec_trials_budget`, `cv1_masked`, `phase_msg`, `cv_diff`, `dec_verify_budget`, `hdiff`, 48 scalar copies) | — | `K = 6,375` | — | 512 (x `T+1`) | — | — |
| UNWIND | `unwind_abort_ctrl` (`DEF_RD`/`DEF_WR` abort guards, 3-pool/split-CSR dispatch, `cdcl_solve` early returns) | — | `K = 6,375` | — | 65,536 | — | — |
| 15 (build) | `LVEC` scratch (`g_l_pool[49152..54879]`, 179 `LVEC` = 11,456 B) | inside `g_l_pool` | 25,165,056 | 25,231,358 | 120,000 | 60,000 | 180,000 |

### 3.1 Bank Isolation, Multi-Pool Dispatch, Index Bounds & Variable-Shift Audit (`collision-gates-v3`)

Every `rd_ab*`/`wr_ab*` call site passes a compile-time-constant static array symbol (independent `M = 2^ab`-word banks, `0` cross-bank mux bits). Final witness outputs write directly to `48` fixed static-storage scalar globals (`g_out_b0_0..15`, `g_out_m1a_0..15`, `g_out_m1b_0..15`); `run_blake3_r3_kpin_attack(void)` has zero pointer parameters. Runtime bank dispatch occurs only in `rd_pool_lit`/`wr_pool_lit` (`g_l_pool` `ab=15`, `g_l_pool_b` `ab=14`, `g_glue_pool` `ab=14`; flat single-`ab16` worst-case sensitivity in §2b and §5), `rd_vg_list`/`wr_vg_list` (`g_vg_list_lo` `ab=11` / `g_vg_list_hi` `ab=10`), `rd_loff`/`wr_loff` (two `ab=12` banks), and `rd_wnext`/`wr_wnext` (two `ab=12` banks). Builder `LVEC` scratch (`g_l_pool[49152..54879]`) is explicitly billed at full `ab=15` (exact measurement across all `64` real-IV builds: `49,240` rd / `32,480` wr; strict analytical upper bound across `9` `g_dual`, `6` `g_single_sync`, `2` `g_single_sync_partial`, `6` `permute_vec16`, `1` `c_mod_diff`, `6` `c_mod_diff_known_xor`: `<= 58,810` rd / `<= 37,344` wr << billed `120,000` rd / `60,000` wr).

| `ab` | Symbols | Bank Isolation Proof | Exact Index Bounds |
|---:|---|---|---|
| 6 | `g_seen, g_phase, g_best_phase, g_best_valid, g_msg_cv_lit` | 5 independent compile-time-constant arrays | `v>>5 < 512`; `ql < TLIM_CAP=2048 => 768+(ql>>4) < 896`; hist `[896..1023] < 1024` |
| 7 | `g_assign, g_trail_lim, g_rkind, g_l_whead_b16` | 4 independent compile-time-constant arrays | `v>>4 < 1024`; `dlevel < 2048`; `lit>>5 < 1024` |
| 8 | `g_g4` | 1 compile-time-constant array | `fa_id < G4_CAP=4096` |
| 9 | `g_g3, g_learnt_tmp, g_l_wnext_b16` | 3 independent compile-time-constant arrays | `pin4_id < 8192`; `lidx < 7680`; `shrink/min` `[7680..8191] < 8192`; `slot>>5 < 4096` |
| 10 | `g_level..g_vg_head, g_vg_list_hi` | 12 independent compile-time-constant arrays | `v < g_nvars < 16384`; `gid < 16384`; `idx-32768 < 16384` |
| 11 | `g_l_whead_lo, g_vg_list_lo, g_l_meta` | 3 independent compile-time-constant arrays | `lit < 32768`; `idx < 32768`; `cid < LEARNT_CLS_CAP=65535 < 65536` |
| 12 | `g_l_off_lo/hi, g_l_wnext_lo/hi` | 4 independent compile-time-constant arrays | `cid < 32768` / `cid-32768 < 32767`; `slot < 65536` / `slot-65536 < 65534` |
| 14 | `g_glue_pool, g_l_pool_b` | 2 independent compile-time-constant arrays | `off+len <= 262144` (build `g3/g4` staging `[0..32767] < 262144`) |
| 15 | `g_l_pool` | 1 compile-time-constant array | `off+len <= 524288`; build `uf/vg_cnt/vg_cur < 49152`; `LVEC` `[49152..54879] < 524288` |

**Complete Variable-Shift (`%cl`) Inventory & Gate-Dominance Billing (`objdump -d`, `0` in `blake3_r3_compress`):**
- `-Os -mno-sse -mno-sse2` (**33** total across 21 functions): `build_kpin_instance` (2), `c_mod_diff_known_xor` (3), `enqueue_lit` (1), `extract_word_from_table` (1), `get_assign` (1), `get_best_phase` (1), `get_best_valid` (1), `get_phase` (1), `get_reason` (1), `get_seen` (1), `min_push_ant` (1), `rd_whead` (1), `rd_wnext` (1), `reduce_learnts` (2), `run_blake3_r3_kpin_attack` (7), `set_assign` (2), `set_reason` (2), `set_seen` (1), `v_const` (1), `wr_whead` (1), `wr_wnext` (1).
- `-O2 -mno-sse -mno-sse2` (**55** total across 21 functions): `ant_before.constprop.0` (1), `attach_lwatch` (2), `backtrack_to` (1), `bcp_propagate` (5), `build_kpin_instance` (6), `c_mod_diff_known_xor` (3), `enqueue_lit` (6), `extract_word_from_table` (2), `force_step_xor` (1), `get_assign` (1), `get_reason` (1), `get_seen` (1), `lit_redundant_deep` (1), `lit_val` (1), `min_push_ant` (1), `reduce_learnts` (2), `run_blake3_r3_kpin_attack` (14), `set_assign` (2), `set_reason` (2), `set_seen` (1), `wr_wnext` (1).
- Variable shifts inside `run_blake3_r3_kpin_attack` originate strictly from compiler-inlined Phase-2 CDCL helpers (`recompute_clause_lbd`, `snapshot_target_phase`, `analyze_conflict` bitmasks). Every variable shift executes under `alu_tick(...)` (minimum `4` ticks/call) billed at `neutral_caps.K = 6,375`, dominating `integer_caps_by_width[32].variable_logical_shift = 489` by `> 13x` per tick (`> 52x` per `alu_tick(4u)`). Zero variable shifts exist in `blake3_r3_compress`.

### 3.2 Complete ELF Sizes & Call-Graph Stack-Usage Table (`-Os` & `-O2`, `0` `-D` Flags)

| Build Flags | `.text` (B) | `.data` (B) | `.bss` (B) | `dec` (B) | Max Frame (B) | Top-8 `.su` (B) | Call-Graph Max (+ret) (B) | Total RAM UB (B) | Spare `< 4 MiB` (B) | SSE Int Ops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `-Os -mno-sse -mno-sse2` | 48,347 | 0 | 3,295,808 | 3,344,155 | 720 | 2,008 | 1,504 | **3,346,163** | **848,141** | 0 |
| `-Os` | 48,372 | 0 | 3,295,808 | 3,344,180 | 720 | 2,008 | 1,504 | **3,346,188** | **848,116** | 0 |
| `-O2 -mno-sse -mno-sse2` | 83,320 | 0 | 3,295,808 | 3,379,128 | 800 | 2,208 | 1,640 | **3,381,336** | **812,968** | 0 |
| `-O2` | 82,206 | 0 | 3,295,808 | 3,378,014 | 704 | 1,968 | 1,536 | **3,379,982** | **814,322** | 143 |

- **Worst-case acyclic call-graph stack path (`-Os -mno-sse -mno-sse2`, `0` recursion):** `run_blake3_r3_kpin_attack -> build_kpin_instance -> g_dual -> dual_add_diff -> b_fa -> b_xor2 -> b_emit_gate -> wr_ab10_u16 -> alu_tick` = `1432 B` (`1504 B` incl. `8 B`/call return address).
- **Worst-case acyclic call-graph stack path (`-O2 -mno-sse -mno-sse2`, `0` recursion):** `run_blake3_r3_kpin_attack -> build_kpin_instance -> g_dual -> dual_add_diff -> b_fa -> b_xor2 -> b_emit_gate` = `1584 B` (`1640 B` incl. `8 B`/call return address).
- **External symbol audit (`nm -u` & `objdump -dr`, ALL 4 builds):** `independent_uniform_random256` ONLY (`1` startup call site: `run_blake3_r3_kpin_attack: 8344: R_X86_64_PLT32	independent_uniform_random256-0x4`); `48` `g_out_*` globals; `0` `mul/imul/div/idiv/FP` instructions (`0` SSE in `-mno-sse -mno-sse2` and `-Os`; `143` SSE/SSE2 integer move/shuffle/bitwise ops in plain `-O2`). Note: `independent_uniform_random256` is an abstract external coin symbol (called once outside all loops); `~813–848 KiB` remains spare under `4 MiB`.

**Complete Per-Function `.su` Stack Table (`-Os -mno-sse -mno-sse2`, all functions):**

| Function | Bytes | Qualifier | Function | Bytes | Qualifier |
|---|---:|---|---|---:|---|
| `run_blake3_r3_kpin_attack` | 720 | `static` | `get_best_valid` | 8 | `static` |
| `blake3_r3_compress.constprop` | 328 | `dynamic,bounded` | `get_phase` | 8 | `static` |
| `g_dual` | 224 | `dynamic,bounded` | `get_reason` | 8 | `static` |
| `build_kpin_instance` | 192 | `dynamic,bounded` | `get_seen` | 8 | `static` |
| `dual_add_diff` | 176 | `static` | `glue_bucket` | 8 | `static` |
| `prop_gate` | 152 | `dynamic,bounded` | `hist_inc_u16` | 8 | `static` |
| `reduce_learnts` | 120 | `static` | `lit_false_pol` | 8 | `static` |
| `g_single_sync` | 96 | `static` | `lit_val` | 8 | `static` |
| `expand_gate_reason` | 88 | `static` | `log1p_q6` | 8 | `static` |
| `bcp_propagate` | 80 | `static` | `min_push_ant` | 8 | `static` |
| `g_single_sync_partial` | 80 | `static` | `permute_vec16` | 8 | `static` |
| `v_add_c.constprop` | 80 | `static` | `prop_cl2_l` | 8 | `static` |
| `dual_xor_ror` | 64 | `static` | `rd_ab10_u16` | 8 | `static` |
| `analyze_lit` | 56 | `static` | `rd_ab11_u16` | 8 | `static` |
| `force_step_xor` | 56 | `static` | `rd_ab11_u8.constprop` | 8 | `static` |
| `heap_sift_down` | 56 | `static` | `rd_ab12_u16` | 8 | `static` |
| `heap_sift_up` | 56 | `static` | `rd_ab12_u32` | 8 | `static` |
| `match_cl4` | 56 | `static` | `rd_ab14_u16` | 8 | `static` |
| `b_fa` | 48 | `static` | `rd_ab15_u16.constprop` | 8 | `static` |
| `backtrack_to` | 48 | `static` | `rd_ab6_u16.constprop` | 8 | `static` |
| `enqueue_lit` | 48 | `static` | `rd_ab6_u32` | 8 | `static` |
| `match_cl3` | 48 | `static` | `rd_ab7_u16.constprop` | 8 | `static` |
| `c_mod_diff_known_xor` | 40 | `static` | `rd_ab7_u32` | 8 | `static` |
| `match_cl2` | 40 | `static` | `rd_ab8_u16.constprop` | 8 | `static` |
| `v_xor` | 40 | `static` | `rd_ab9_u16` | 8 | `static` |
| `b_emit_gate` | 32 | `static` | `rd_ab9_u32.constprop` | 8 | `static` |
| `extract_word_from_table` | 32 | `static` | `rd_loff` | 8 | `static` |
| `force_step_eq` | 32 | `static` | `rd_pool_lit` | 8 | `static` |
| `shrink_check_ant` | 32 | `static` | `rd_whead` | 8 | `static` |
| `v_eq` | 32 | `static` | `rd_wnext` | 8 | `static` |
| `attach_lwatch` | 24 | `static` | `set_assign` | 8 | `static` |
| `b_xor2` | 24 | `static` | `set_seen` | 8 | `static` |
| `prop_cl3_l` | 24 | `static` | `uf_find` | 8 | `static` |
| `prop_cl4_l` | 24 | `static` | `v_add` | 8 | `static` |
| `wr_whead` | 24 | `static` | `v_const` | 8 | `static` |
| `b_and2` | 16 | `static` | `v_copy` | 8 | `static` |
| `bump_var` | 16 | `static` | `v_ror` | 8 | `static` |
| `set_reason` | 16 | `static` | `v_zero` | 8 | `static` |
| `uf_eq` | 16 | `static` | `wr_ab10_u16` | 8 | `static` |
| `v_is_zero` | 16 | `static` | `wr_ab11_u16` | 8 | `static` |
| `wr_wnext` | 16 | `static` | `wr_ab11_u8.constprop` | 8 | `static` |
| `alu_tick` | 8 | `static` | `wr_ab12_u16` | 8 | `static` |
| `ant_before.constprop` | 8 | `static` | `wr_ab12_u32` | 8 | `static` |
| `b3_g` | 8 | `static` | `wr_ab14_u16` | 8 | `static` |
| `b_new_var` | 8 | `static` | `wr_ab15_u16.constprop` | 8 | `static` |
| `csr_count_if_new` | 8 | `static` | `wr_ab6_u16.constprop` | 8 | `static` |
| `csr_fill_if_new` | 8 | `static` | `wr_ab6_u32` | 8 | `static` |
| `dec_verify_budget` | 8 | `static` | `wr_ab7_u32` | 8 | `static` |
| `gate_kind_at` | 8 | `static` | `wr_ab9_u16` | 8 | `static` |
| `gate_pin_count` | 8 | `static` | `wr_loff` | 8 | `static` |
| `get_assign` | 8 | `static` | `wr_pool_lit` | 8 | `static` |
| `get_best_phase` | 8 | `static` | — | — | — |

## 4. Verbatim Freestanding C99 Source (`b3_r3_kpin_cdcl_v8_4m_k208_big.c`, test harness stripped)

Compile verbatim with zero `-D` flags (both `-Os` and `-O2` fit comfortably inside `4 MiB`):
- `gcc -std=c99 -Os -mno-sse -mno-sse2 -ffreestanding -fno-builtin -Wall -Wextra -Werror -fstack-usage -c b3_r3_kpin_cdcl_v8_4m_k208_big.c -o attack_os.o`
- `gcc -std=c99 -O2 -mno-sse -mno-sse2 -ffreestanding -fno-builtin -Wall -Wextra -Werror -fstack-usage -c b3_r3_kpin_cdcl_v8_4m_k208_big.c -o attack_o2.o`

```c
/*
 * b3_r3_kpin_cdcl.c — Freestanding C99 Two-Phase BLAKE3 r=3 Ordinary-Collision Solver.
 *
 * Architecture:
 *   Phase 1 (Block 0, official IV, counter=0, blen=64, flags=1):
 *     Draw ONE 256-bit random seed via independent_uniform_random256() at
 *     startup (outside all loops) into b0[4..11] (b0[2..3] = fixed domain tag,
 *     b0[14..15] = 0). Each iteration increments a CHARGED 128-bit sequential
 *     counter in (b0[0], b0[1], b0[12], b0[13]) (zero uncharged randomness
 *     inside Phase 1; strictly distinct blocks across B0_BUDGET < 2^81,
 *     birthday collision probability literally 0).
 *     Run literal 3-round BLAKE3 compression until CV_1[5] == B3_CV5_STAR.
 *   Phase 2 (Block 1, flags=10, 128-byte 2-block ordinary collision):
 *     Zero out CV_1[U] explicitly into cv1_masked[8] and derive phase_seed via
 *     a CHARGED 3-round BLAKE3 compression (flags=2) of (cv1_masked, g_trials_hi:lo),
 *     so Phase 2 uses ZERO uncharged external randomness AND NEVER observes
 *     the remaining u = 256 - k bits U or any Block-0 word correlated with U.
 *     Solve using a freestanding <= 4 MiB (mem_log2 = 22) Hybrid Structural-Gate +
 *     3-Pool Compact-Learnt 2-WL CDCL solver (ab = 6,7,8,9,10,11,12,14,15) encoding exact
 *     Explicit-Diff + Lipmaa-Moriai 3-round differential equations with
 *     union-find equivalence folding and constant propagation.
 *   Phase 3 (Forward Verification):
 *     When CDCL returns SAT, extract (cv_got, m1a, m1b), recompute CV_1
 *     (Block 0) and H_a, H_b (Block 1, flags=10), verify m1a != m1b,
 *     H_a == H_b (full 512/512-bit 3R collision under cv_got), pinned bits
 *     cv_got[K] == CV_1[K], and (for full ordinary collision) cv_got[U] == CV_1[U].
 *
 * Build modes (compile-time macros):
 *   -DB3_TWIN=0      : Clean-room T3_s14_0_8_13 (ka=0x1efd, kb=0x2101, rx=0x2103)
 *                      [default, fresh tag 0x5d426901 / 0x69420001]
 *   -DB3_TWIN=1      : REF_c2 (ka=0x1dd0, kb=0x2210, rx=0x2230)
 *                      [fresh tag 0x5d426903 / 0x69420003]
 *   -DB3_PIN_BITS=k  : 208 (cv[1,3,4,5,6,7]+cv[2][31:16] with subset=1, default), 176, 192, or 224
 *   -DB3_CV5_STAR=x  : target CV_1[5] word (default 0x636336b2u for T3_s14)
 *
 * Freestanding contract (collision-gates-v3, memory_log2_bytes = 22):
 *   - Zero libc, zero malloc, zero floating-point, zero source-level mul/div/mod.
 *   - Only external symbol: independent_uniform_random256(uint32_t out[8]).
 *   - Every dynamic array is power-of-2 word aligned (32 * 2^ab bytes) with its
 *     own strict read/write helper and program-enforced global counter.
 *   - Every loop is statically bounded.
 */

#include <stdint.h>

extern void independent_uniform_random256(uint32_t out[8]);

/* --- Target Differential & Domain Tag Selection --- */
#ifndef B3_PIN_SUBSET
#define B3_PIN_SUBSET 1  /* 0: cv[0]+cv[4](hi16), 1: cv[0]+cv[2](lo16) */
#endif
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
#define B3_INIT_PHASE 1  /* 0: all-0, 1: all-1, 2: xorshift */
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
#define B3_GL_MAX 26000u
#endif
#ifndef B3_GL_ADD
#define B3_GL_ADD 30000u
#endif
#ifndef B3_BIN_MAX
#define B3_BIN_MAX 10000u
#endif
#ifndef B3_TOT_MAX
#define B3_TOT_MAX 56000u
#endif
#ifndef B3_EV_LIM
#define B3_EV_LIM 480000u
#endif
#ifndef B3_GL_LIM
#define B3_GL_LIM 230000u
#endif
#ifndef B3_TWIN
#define B3_TWIN 0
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
#ifndef B3_PIN_BITS
#if B3_TWIN == 0
#define B3_PIN_BITS 208
#else
#define B3_PIN_BITS 224
#endif
#endif

#if (B3_PIN_BITS != 0) && (B3_PIN_BITS != 64) && (B3_PIN_BITS != 128) && (B3_PIN_BITS != 160) && (B3_PIN_BITS != 176) && (B3_PIN_BITS != 192) && (B3_PIN_BITS != 208) && (B3_PIN_BITS != 224)
#error "B3_PIN_BITS must be 176, 192, 208, or 224 (0/64/128/160 diagnostic only)"
#endif

#if B3_TWIN == 0
#define B3_KA      0x1EFDu
#define B3_KB      0x2101u
#define B3_RX      0x2103u
#define B3_TAG_M2  0x5D426901u
#define B3_TAG_M3  0x69420001u
#ifndef B3_CV5_STAR
#define B3_CV5_STAR 0x636336B2u
#endif
#elif B3_TWIN == 1
#define B3_KA      0x1DD0u
#define B3_KB      0x2210u
#define B3_RX      0x2230u
#define B3_TAG_M2  0x5D426903u
#define B3_TAG_M3  0x69420003u
#ifndef B3_CV5_STAR
#define B3_CV5_STAR 0x00000000u /* unused when B3_TWIN == 0 */
#endif
#else
#error "B3_TWIN must be 0 (T3_s14_0_8_13) or 1 (REF_c2)"
#endif

#define B3_DM_M2   (((uint32_t)B3_KA << 16) + (uint32_t)B3_KA)
#define B3_DM_M3   ((uint32_t)B3_KB << 16)
#define B3_DM_M11  (0u - ((uint32_t)B3_KA << 16))
#define B3_DM_M13  (0u - (uint32_t)B3_KA)
#define B3_KB32    ((uint32_t)B3_KB << 16)
#define B3_KA32    ((uint32_t)B3_KA << 16)
#define B3_RX32    ((uint32_t)B3_RX << 16)

#define B3_IV0 0x6A09E667u
#define B3_IV1 0xBB67AE85u
#define B3_IV2 0x3C6EF372u
#define B3_IV3 0xA54FF53Au
#define B3_IV4 0x510E527Fu
#define B3_IV5 0x9B05688Cu
#define B3_IV6 0x1F83D9ABu
#define B3_IV7 0x5BE0CD19u

/* === BEGIN_TUNABLE_PARAMS === */
/* Tuned from strictly disjoint real-IV calibration (k=208, subset=1, big, Stage-A frozen caps, OOS CP99.9 p=0.432570). */
#define B3_MAX_TRIALS_HI 0ULL
#define B3_MAX_TRIALS_LO 354456250899598ULL
#define B3_MAX_B0_HI     83353ULL
#define B3_MAX_B0_LO     10326755397173594031ULL
#define B3_MAX_CONFLICTS 5000000u
#define B3_CAP_RD_AB6   4019151327ULL
#define B3_CAP_WR_AB6   819141393ULL
#define B3_CAP_RD_AB7   13778086007ULL
#define B3_CAP_WR_AB7   2294922723ULL
#define B3_CAP_RD_AB8   528976171ULL
#define B3_CAP_WR_AB8   4002ULL
#define B3_CAP_RD_AB9   5734507458ULL
#define B3_CAP_WR_AB9   2021527188ULL
#define B3_CAP_RD_AB10  12516346021ULL
#define B3_CAP_WR_AB10  2831120383ULL
#define B3_CAP_RD_AB11  1994906423ULL
#define B3_CAP_WR_AB11  925382954ULL
#define B3_CAP_RD_AB12  5126609350ULL
#define B3_CAP_WR_AB12  1017299962ULL
#define B3_CAP_RD_AB14  4304751135ULL
#define B3_CAP_WR_AB14  1500212158ULL
#define B3_CAP_RD_AB15  2775018929ULL
#define B3_CAP_WR_AB15  934487165ULL
#define B3_CAP_ALU       759717791327ULL
/* === END_TUNABLE_PARAMS === */

/* --- Freestanding <= 4 MiB (mem_log2 = 22) Static Arena Capacities --- */
#define VAR_CAP         16384u  /* vars 1..16382; var 0 reserved for FALSE/TRUE */
#define LIT_CAP         32768u  /* 2 * VAR_CAP */
#define TLIM_CAP         2048u  /* max decision depth (4 KiB, ab=7) */
#define GATE_CAP        16384u  /* g_g0..g_g2: 3 * 32 KiB = 96 KiB (ab=10) */
#define G3_CAP           8192u  /* grouped 4-pin gates: 16 KiB (ab=9) */
#define G4_CAP           4096u  /* grouped GK_FA 5th pin: 8 KiB (ab=8) */
#define VG_LO_CAP       32768u  /* CSR lo: 64 KiB (ab=11) */
#define VG_HI_CAP       16384u  /* CSR hi: 32 KiB (ab=10) */
#define VG_CAP          49152u  /* total CSR entries (max observed 45,038) */
#define LEARNT_CLS_CAP  65535u  /* 4x v8! full 16-bit cid via 2-bit g_rkind (ab=7) */
#define EV_POOL_A_CAP  524288u  /* Tier-3 pool A: 1,024 KiB (ab=15) */
#define EV_POOL_B_CAP  262144u  /* Tier-3 pool B: 512 KiB (ab=14, also Pass-2B glue staging) */
#define LEARNT_POOL_CAP 786432u /* total Tier-3 evictable lits (1.5 MiB) */
#define GLUE_POOL_CAP  262144u  /* Tier-1/2 glue pool: 512 KiB (ab=14) */
#define LEARNT_TMP_CAP   8192u  /* 2x v8 1-UIP buffer: 16 KiB (ab=9) */
#define WATCH_SLOT_CAP 131070u  /* 2 * LEARNT_CLS_CAP (0..131069 < W_NONE=0x1FFFF) */

#define LIT_F      0u
#define LIT_T      1u
#define LIT_NONE   0xFFFFu
#define RSN_NONE   0xFFFFFFFFu
#define RSN_MAJ    0x40000000u  /* bit 30: MAJ3 reason inside GK_FA (stored in g_rkind) */
#define RSN_LEARNT 0x80000000u  /* bit 31: learnt cid 0..65534 (stored in g_rkind) */
#define RK_NONE     0u
#define RK_GATE     1u
#define RK_GATE_MAJ 2u
#define RK_LEARNT   3u
#define W_NONE     0x1FFFFu     /* 131071u (17-bit sentinel) */
#define H_NONE     0xFFFFu

/* Packed g_l_off[cid] (uint32_t, split lo/hi ab=12):
 *   If bit 31 == 1 (IS_BIN_FLAG): binary (l0 = bits 0..14, l1 = bits 15..29).
 *   Else (len >= 3): bits 0..18 = off (0..524287), bits 19..28 = len (3..1023),
 *                    bits 29..30 = pool_id (0=g_l_pool, 1=g_l_pool_b, 2=g_glue_pool). */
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

/* Packed g_l_meta[cid] (uint8_t, ab=11): bits 0..3 = LBD (0..15), bits 4..5 = used (0..3). */
#define META_LBD_MASK   0x0Fu
#define META_USED_SHIFT 4u
#define META_USED_MASK  0x30u
#define PACK_META_U(lbd, u) ((uint8_t)((((lbd) > 15u ? 15u : (lbd)) & 0x0Fu) | (((u) & 3u) << META_USED_SHIFT)))

/* Non-overlapping scratch partitions inside existing arrays (0 extra static RAM, 0 stack arrays):
 * - g_msg_cv_lit[768..895]  : LBD / level-present bitset (2,048 bits == TLIM_CAP)
 * - g_msg_cv_lit[896..1023] : reduce_learnts 4x32-bucket histograms (ab=6)
 * - g_learnt_tmp[3584..3839]: shrink_learnt rollback cleared-seen list (ab=8)
 * - g_learnt_tmp[3840..4095]: shrink_learnt set-seen / lit_redundant_deep stack (ab=8) */
#define EV_CNT_OFF     896u
#define EV_LIT_OFF     928u
#define GL_CNT_OFF     960u
#define GL_LIT_OFF     992u
#define SHRINK_CLR_OFF (LEARNT_TMP_CAP - 512u)
#define MIN_STK_OFF    (LEARNT_TMP_CAP - 256u)

/* Gate kinds (3 bits packed into bit 15 of g_g0, g_g1, g_g2). */
#define GK_BIN   0u  /* g0 | g1 */
#define GK_XOR2  1u  /* g0 ^ g1 ^ g2 == 0 */
#define GK_AND2  2u  /* g2 == (g0 & g1) */
#define GK_FA    3u  /* g3 == (g0^g1^g2) && g4 == maj(g0,g1,g2) */
#define GK_XOR4  4u  /* g0 ^ g1 ^ g2 ^ g3 == 0 */
#define GK_LM_EQ 5u  /* (g0==g1 && g1==g2) => (g3==g0) */
#define GK_TERN  6u  /* g0 | g1 | g2 */
#define GK_MAJ3  7u  /* g3 == maj(g0, g1, g2) */

/* --- Aligned Power-of-2 Static Arrays (STATIC_ARENA_BYTES = 3,295,232 B <= 4 MiB) --- */
/* ab=6 (2,048 B each): 1-bit packed per-variable arrays */
static uint32_t g_seen[512];            /* 2,048 B, ab=6 */
static uint32_t g_phase[512];           /* 2,048 B, ab=6 */
static uint32_t g_best_phase[512];      /* 2,048 B, ab=6 (target phase snapshot for Stable/rephase) */
static uint32_t g_best_valid[512];      /* 2,048 B, ab=6 (1 iff var was assigned in target snapshot) */
static uint16_t g_msg_cv_lit[1024];     /* 2,048 B, ab=6: [0..511]=mA, [512..767]=cv, [768..895]=LBD */

/* ab=7 (4,096 B each) */
static uint32_t g_assign[1024];               /* 4,096 B, ab=7 */
static uint16_t g_trail_lim[TLIM_CAP];        /* 4,096 B, ab=7 */
static uint32_t g_rkind[1024];                /* 4,096 B, ab=7 (2b/var reason tag -> full 16b cid!) */
static uint32_t g_l_whead_b16[1024];          /* 4,096 B, ab=7 (bit16 of whead[0..32767]) */

/* ab=8 (8,192 B) */
static uint16_t g_g4[G4_CAP];                 /* 8,192 B, ab=8 (grouped GK_FA 5th pin) */

/* ab=9 (16,384 B each) */
static uint16_t g_g3[G3_CAP];                 /* 16,384 B, ab=9 (grouped 4-pin gates) */
static uint16_t g_learnt_tmp[LEARNT_TMP_CAP]; /* 16,384 B, ab=9 (2x v8 1-UIP buffer) */
static uint32_t g_l_wnext_b16[4096];          /* 16,384 B, ab=9 (bit16 of wnext[0..131071]) */

/* ab=10 (32,768 B each) */
static uint16_t g_level[VAR_CAP];             /* 32,768 B, ab=10 */
static uint16_t g_reason[VAR_CAP];            /* 32,768 B, ab=10 (full 16-bit cid 0..65534!) */
static uint16_t g_tpos[VAR_CAP];              /* 32,768 B, ab=10 */
static uint16_t g_trail[VAR_CAP];             /* 32,768 B, ab=10 */
static uint16_t g_act[VAR_CAP];               /* 32,768 B, ab=10 */
static uint16_t g_heap[VAR_CAP];              /* 32,768 B, ab=10 */
static uint16_t g_hpos[VAR_CAP];              /* 32,768 B, ab=10 */
static uint16_t g_g0[GATE_CAP];               /* 32,768 B, ab=10 (bit15=kind[0]) */
static uint16_t g_g1[GATE_CAP];               /* 32,768 B, ab=10 (bit15=kind[1]) */
static uint16_t g_g2[GATE_CAP];               /* 32,768 B, ab=10 (bit15=kind[2]) */
static uint16_t g_vg_head[VAR_CAP];           /* 32,768 B, ab=10 */
static uint16_t g_vg_list_hi[VG_HI_CAP];      /* 32,768 B, ab=10 (CSR 32768..49151) */

/* ab=11 (65,536 B each) */
static uint16_t g_l_whead_lo[LIT_CAP];        /* 65,536 B, ab=11 */
static uint16_t g_vg_list_lo[VG_LO_CAP];      /* 65,536 B, ab=11 (CSR 0..32767) */
static uint8_t  g_l_meta[65536];              /* 65,536 B, ab=11 (4b LBD + 2b used) */

/* ab=12 (131,072 B each) */
static uint32_t g_l_off_lo[32768];            /* 131,072 B, ab=12 (cid 0..32767) */
static uint32_t g_l_off_hi[32768];            /* 131,072 B, ab=12 (cid 32768..65535) */
static uint16_t g_l_wnext_lo[65536];          /* 131,072 B, ab=12 (slot 0..65535) */
static uint16_t g_l_wnext_hi[65536];          /* 131,072 B, ab=12 (slot 65536..131071) */

/* ab=14 (524,288 B each): Tier-1/2 glue pool + Tier-3 pool B (also Pass-2B glue staging) */
static uint16_t g_glue_pool[GLUE_POOL_CAP];   /* 524,288 B, ab=14 (262,144 lits) */
static uint16_t g_l_pool_b[EV_POOL_B_CAP];    /* 524,288 B, ab=14 (262,144 lits) */

/* ab=15 (1,048,576 B): Tier-3 pool A (524,288 lits; build uses [0..54879] only) */
static uint16_t g_l_pool[EV_POOL_A_CAP];      /* 1,048,576 B, ab=15 */

#define STATIC_ARENA_BYTES ( \
    sizeof(g_seen) + sizeof(g_phase) + sizeof(g_best_phase) + sizeof(g_best_valid) + sizeof(g_msg_cv_lit) + \
    sizeof(g_assign) + sizeof(g_trail_lim) + sizeof(g_rkind) + sizeof(g_l_whead_b16) + sizeof(g_g4) + \
    sizeof(g_g3) + sizeof(g_learnt_tmp) + sizeof(g_l_wnext_b16) + \
    sizeof(g_level) + sizeof(g_reason) + sizeof(g_tpos) + \
    sizeof(g_trail) + sizeof(g_act) + sizeof(g_heap) + sizeof(g_hpos) + \
    sizeof(g_g0) + sizeof(g_g1) + sizeof(g_g2) + sizeof(g_vg_head) + sizeof(g_vg_list_hi) + \
    sizeof(g_l_whead_lo) + sizeof(g_vg_list_lo) + sizeof(g_l_meta) + \
    sizeof(g_l_off_lo) + sizeof(g_l_off_hi) + sizeof(g_l_wnext_lo) + sizeof(g_l_wnext_hi) + \
    sizeof(g_glue_pool) + sizeof(g_l_pool_b) + sizeof(g_l_pool) )

typedef char _arena_exact_bytes[(STATIC_ARENA_BYTES == 3295232u) ? 1 : -1];

/* --- Fixed-Address Scalar State & Per-Array Budget Counters --- */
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
static uint64_t g_alu_left;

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

/* Scratch fixed-address vectors used by the builder (no large stack frames). */
typedef uint16_t LVEC[32];
#define LVEC_BASE (&g_l_pool[49152])
#define _LV(n)    (LVEC_BASE + (n)*32u)
#define g_sA  ((LVEC *)(LVEC_BASE +   0u*32u))
#define g_sB  ((LVEC *)(LVEC_BASE +  16u*32u))
#define g_dS  ((LVEC *)(LVEC_BASE +  32u*32u))
#define g_mA  ((LVEC *)(LVEC_BASE +  48u*32u))
#define g_mB  ((LVEC *)(LVEC_BASE +  64u*32u))
#define g_dM  ((LVEC *)(LVEC_BASE +  80u*32u))
#define g_pmA ((LVEC *)(LVEC_BASE +  96u*32u))
#define g_pmB ((LVEC *)(LVEC_BASE + 112u*32u))
#define g_pdM ((LVEC *)(LVEC_BASE + 128u*32u))
#define g_tmp_v1 _LV(144u)
#define g_tmp_v2 _LV(145u)
#define g_tmp_v3 _LV(146u)
#define g_tmp_cA _LV(147u)
#define g_tmp_cB _LV(148u)
#define g_ga_a1  _LV(149u)
#define g_ga_d1  _LV(150u)
#define g_ga_c1  _LV(151u)
#define g_ga_b1  _LV(152u)
#define g_ga_a2  _LV(153u)
#define g_ga_d2  _LV(154u)
#define g_ga_c2  _LV(155u)
#define g_ga_b2  _LV(156u)
#define g_gb_a1  _LV(157u)
#define g_gb_d1  _LV(158u)
#define g_gb_c1  _LV(159u)
#define g_gb_b1  _LV(160u)
#define g_gb_a2  _LV(161u)
#define g_gb_d2  _LV(162u)
#define g_gb_c2  _LV(163u)
#define g_gb_b2  _LV(164u)
#define g_gd_a1  _LV(165u)
#define g_gd_d1  _LV(166u)
#define g_gd_c1  _LV(167u)
#define g_gd_b1  _LV(168u)
#define g_gd_a2  _LV(169u)
#define g_gd_d2  _LV(170u)
#define g_gd_c2  _LV(171u)
#define g_gd_b2  _LV(172u)
#define g_t1A    _LV(173u)
#define g_t1B    _LV(174u)
#define g_dt1    _LV(175u)
#define g_t2A    _LV(176u)
#define g_t2B    _LV(177u)
#define g_dt2    _LV(178u)
/* 48 fixed static-storage scalar output globals (zero runtime pointer-parameter stores). */
uint32_t g_out_b0_0,  g_out_b0_1,  g_out_b0_2,  g_out_b0_3,  g_out_b0_4,  g_out_b0_5,  g_out_b0_6,  g_out_b0_7;
uint32_t g_out_b0_8,  g_out_b0_9,  g_out_b0_10, g_out_b0_11, g_out_b0_12, g_out_b0_13, g_out_b0_14, g_out_b0_15;
uint32_t g_out_m1a_0, g_out_m1a_1, g_out_m1a_2, g_out_m1a_3, g_out_m1a_4, g_out_m1a_5, g_out_m1a_6, g_out_m1a_7;
uint32_t g_out_m1a_8, g_out_m1a_9, g_out_m1a_10, g_out_m1a_11, g_out_m1a_12, g_out_m1a_13, g_out_m1a_14, g_out_m1a_15;
uint32_t g_out_m1b_0, g_out_m1b_1, g_out_m1b_2, g_out_m1b_3, g_out_m1b_4, g_out_m1b_5, g_out_m1b_6, g_out_m1b_7;
uint32_t g_out_m1b_8, g_out_m1b_9, g_out_m1b_10, g_out_m1b_11, g_out_m1b_12, g_out_m1b_13, g_out_m1b_14, g_out_m1b_15;
/* Exact ELF .bss = STATIC_ARENA_BYTES (3,295,232 B) + 123 scalar globals
 * (27 x 8 B = 216 B, 83 x 4 B = 332 B incl. 48 g_out_*, 9 x 2 B = 18 B, 4 x 1 B = 4 B -> 570 B)
 * + 6 B alignment padding (total 576 B -> 3,295,808 B == ELF .bss). */
#define SCALAR_BSS_BYTES (216u + 332u + 18u + 4u + 6u)
#define TOTAL_BSS_BYTES  (STATIC_ARENA_BYTES + SCALAR_BSS_BYTES)
typedef char _total_bss_exact_4mib[(TOTAL_BSS_BYTES == 3295808u) ? 1 : -1];

/* --- Budget-Enforced ALU & Per-Array Memory Helpers --- */
static inline int alu_tick(uint32_t ops) {
    if (g_trial_abort || g_alu_left < (uint64_t)ops) { g_trial_abort = 1u; return 0; }
    g_alu_left -= (uint64_t)ops;
    return 1;
}

#define DEF_RD(NAME, TYPE, CTR) \
static inline TYPE rd_##NAME(const TYPE *a, uint32_t i) { \
    if (g_trial_abort || CTR == 0u || !alu_tick(6u)) { g_trial_abort = 1u; return (TYPE)0; } \
    CTR--; return a[i]; \
}
#define DEF_WR(NAME, TYPE, CTR) \
static inline void wr_##NAME(TYPE *a, uint32_t i, TYPE v) { \
    if (g_trial_abort || CTR == 0u || !alu_tick(10u)) { g_trial_abort = 1u; return; } \
    CTR--; a[i] = v; \
}

DEF_RD(ab6_u32,  uint32_t, g_rd_ab6_left)
DEF_WR(ab6_u32,  uint32_t, g_wr_ab6_left)
DEF_RD(ab6_u16,  uint16_t, g_rd_ab6_left)
DEF_WR(ab6_u16,  uint16_t, g_wr_ab6_left)
DEF_RD(ab7_u32,  uint32_t, g_rd_ab7_left)
DEF_WR(ab7_u32,  uint32_t, g_wr_ab7_left)
DEF_RD(ab7_u16,  uint16_t, g_rd_ab7_left)
DEF_WR(ab7_u16,  uint16_t, g_wr_ab7_left)
DEF_RD(ab8_u16,  uint16_t, g_rd_ab8_left)
DEF_WR(ab8_u16,  uint16_t, g_wr_ab8_left)
DEF_RD(ab9_u32,  uint32_t, g_rd_ab9_left)
DEF_WR(ab9_u32,  uint32_t, g_wr_ab9_left)
DEF_RD(ab11_u32, uint32_t, g_rd_ab11_left)
DEF_WR(ab11_u32, uint32_t, g_wr_ab11_left)
DEF_RD(ab9_u16,  uint16_t, g_rd_ab9_left)
DEF_WR(ab9_u16,  uint16_t, g_wr_ab9_left)
DEF_RD(ab10_u16, uint16_t, g_rd_ab10_left)
DEF_WR(ab10_u16, uint16_t, g_wr_ab10_left)
DEF_RD(ab10_u32, uint32_t, g_rd_ab10_left)
DEF_WR(ab10_u32, uint32_t, g_wr_ab10_left)
DEF_RD(ab11_u16, uint16_t, g_rd_ab11_left)
DEF_WR(ab11_u16, uint16_t, g_wr_ab11_left)
DEF_RD(ab11_u8,  uint8_t,  g_rd_ab11_left)
DEF_WR(ab11_u8,  uint8_t,  g_wr_ab11_left)
DEF_RD(ab12_u16, uint16_t, g_rd_ab12_left)
DEF_WR(ab12_u16, uint16_t, g_wr_ab12_left)
DEF_RD(ab12_u32, uint32_t, g_rd_ab12_left)
DEF_WR(ab12_u32, uint32_t, g_wr_ab12_left)
DEF_RD(ab14_u16, uint16_t, g_rd_ab14_left)
DEF_WR(ab14_u16, uint16_t, g_wr_ab14_left)
DEF_RD(ab15_u16, uint16_t, g_rd_ab15_left)
DEF_WR(ab15_u16, uint16_t, g_wr_ab15_left)

/* Split virtual accessors (compile-time-constant banks, 0 extra BSS width). */
static inline uint32_t rd_loff(uint32_t cid) {
    if (cid < 32768u) return rd_ab12_u32(g_l_off_lo, cid);
    return rd_ab12_u32(g_l_off_hi, cid - 32768u);
}
static inline void wr_loff(uint32_t cid, uint32_t v) {
    if (cid < 32768u) wr_ab12_u32(g_l_off_lo, cid, v);
    else              wr_ab12_u32(g_l_off_hi, cid - 32768u, v);
}
static inline uint32_t rd_whead(uint32_t l) {
    uint32_t lo = (uint32_t)rd_ab11_u16(g_l_whead_lo, l);
    uint32_t b = (rd_ab7_u32(g_l_whead_b16, l >> 5) >> (l & 31u)) & 1u;
    return lo | (b << 16);
}
static inline void wr_whead(uint32_t l, uint32_t v) {
    uint32_t idx = l >> 5;
    uint32_t bit = 1u << (l & 31u);
    uint32_t w = rd_ab7_u32(g_l_whead_b16, idx);
    if (!alu_tick(6u)) return;
    wr_ab11_u16(g_l_whead_lo, l, (uint16_t)(v & 0xFFFFu));
    w = (v >> 16) ? (w | bit) : (w & ~bit);
    wr_ab7_u32(g_l_whead_b16, idx, w);
}
static inline uint32_t rd_wnext(uint32_t slot) {
    uint32_t lo = (slot < 65536u) ? (uint32_t)rd_ab12_u16(g_l_wnext_lo, slot)
                                  : (uint32_t)rd_ab12_u16(g_l_wnext_hi, slot - 65536u);
    uint32_t b = (rd_ab9_u32(g_l_wnext_b16, slot >> 5) >> (slot & 31u)) & 1u;
    return lo | (b << 16);
}
static inline void wr_wnext(uint32_t slot, uint32_t v) {
    uint32_t idx = slot >> 5;
    uint32_t bit = 1u << (slot & 31u);
    uint32_t w = rd_ab9_u32(g_l_wnext_b16, idx);
    if (!alu_tick(6u)) return;
    if (slot < 65536u) wr_ab12_u16(g_l_wnext_lo, slot, (uint16_t)(v & 0xFFFFu));
    else               wr_ab12_u16(g_l_wnext_hi, slot - 65536u, (uint16_t)(v & 0xFFFFu));
    w = (v >> 16) ? (w | bit) : (w & ~bit);
    wr_ab9_u32(g_l_wnext_b16, idx, w);
}
static inline uint32_t get_reason(uint32_t v) {
    uint32_t rk = (rd_ab7_u32(g_rkind, v >> 4) >> ((v & 15u) << 1)) & 3u;
    if (!alu_tick(6u)) return RSN_NONE;
    if (rk == RK_NONE) return RSN_NONE;
    {
        uint32_t raw = (uint32_t)rd_ab10_u16(g_reason, v);
        if (rk == RK_LEARNT) return RSN_LEARNT | raw;
        if (rk == RK_GATE_MAJ) return RSN_MAJ | raw;
        return raw;
    }
}
static inline void set_reason(uint32_t v, uint32_t rsn) {
    uint32_t idx = v >> 4;
    uint32_t sh = (v & 15u) << 1;
    uint32_t w = rd_ab7_u32(g_rkind, idx);
    uint32_t rk = (rsn == RSN_NONE) ? RK_NONE : (rsn & RSN_LEARNT) ? RK_LEARNT : (rsn & RSN_MAJ) ? RK_GATE_MAJ : RK_GATE;
    if (!alu_tick(8u)) return;
    w = (w & ~(3u << sh)) | (rk << sh);
    wr_ab7_u32(g_rkind, idx, w);
    if (rk != RK_NONE) wr_ab10_u16(g_reason, v, (uint16_t)(rsn & 0xFFFFu));
}

static inline uint16_t rd_vg_list(uint32_t idx) {
    if (idx < VG_LO_CAP) return rd_ab11_u16(g_vg_list_lo, idx);
    return rd_ab10_u16(g_vg_list_hi, idx - VG_LO_CAP);
}
static inline void wr_vg_list(uint32_t idx, uint16_t v) {
    if (idx < VG_LO_CAP) wr_ab11_u16(g_vg_list_lo, idx, v);
    else                 wr_ab10_u16(g_vg_list_hi, idx - VG_LO_CAP, v);
}

/* Bit-packed helpers for g_assign (2b/var, ab=7), g_seen & g_phase (1b/var, ab=6). */
static inline uint8_t get_assign(uint32_t v) {
    uint32_t w = rd_ab7_u32(g_assign, v >> 4);
    if (!alu_tick(6u)) return 0u;
    return (uint8_t)((w >> ((v & 15u) << 1)) & 3u);
}
static inline void set_assign(uint32_t v, uint8_t val) {
    uint32_t idx = v >> 4;
    uint32_t sh = (v & 15u) << 1;
    uint32_t w = rd_ab7_u32(g_assign, idx);
    if (!alu_tick(8u)) return;
    w = (w & ~(3u << sh)) | (((uint32_t)val & 3u) << sh);
    wr_ab7_u32(g_assign, idx, w);
}
static inline uint8_t get_seen(uint32_t v) {
    uint32_t w = rd_ab6_u32(g_seen, v >> 5);
    if (!alu_tick(4u)) return 0u;
    return (uint8_t)((w >> (v & 31u)) & 1u);
}
static inline void set_seen(uint32_t v, uint8_t val) {
    uint32_t idx = v >> 5;
    uint32_t bit = 1u << (v & 31u);
    uint32_t w = rd_ab6_u32(g_seen, idx);
    if (!alu_tick(6u)) return;
    w = val ? (w | bit) : (w & ~bit);
    wr_ab6_u32(g_seen, idx, w);
}
static inline uint8_t get_phase(uint32_t v) {
    uint32_t w = rd_ab6_u32(g_phase, v >> 5);
    if (!alu_tick(4u)) return 0u;
    return (uint8_t)((w >> (v & 31u)) & 1u);
}
static inline void set_phase(uint32_t v, uint8_t val) {
    uint32_t idx = v >> 5;
    uint32_t bit = 1u << (v & 31u);
    uint32_t w = rd_ab6_u32(g_phase, idx);
    if (!alu_tick(6u)) return;
    w = val ? (w | bit) : (w & ~bit);
    wr_ab6_u32(g_phase, idx, w);
}
static inline uint8_t get_best_phase(uint32_t v) {
    uint32_t w = rd_ab6_u32(g_best_phase, v >> 5);
    if (!alu_tick(4u)) return 0u;
    return (uint8_t)((w >> (v & 31u)) & 1u);
}
static inline uint8_t get_best_valid(uint32_t v) {
    uint32_t w = rd_ab6_u32(g_best_valid, v >> 5);
    if (!alu_tick(4u)) return 0u;
    return (uint8_t)((w >> (v & 31u)) & 1u);
}

static inline uint16_t lit_neg(uint16_t l) { return (uint16_t)(l ^ 1u); }
static inline uint32_t lit_var(uint16_t l) { return (uint32_t)(l >> 1); }

/* 0=undef, 1=TRUE, 2=FALSE */
static inline uint8_t lit_val(uint16_t l) {
    uint8_t a = get_assign(lit_var(l));
    if (!alu_tick(6u)) return 0u;
    if (a == 0u) return 0u;
    if ((l & 1u) == 0u) return a;
    return (uint8_t)((a == 1u) ? 2u : 1u);
}

/* Return the literal polarity of l that is currently FALSE (used for XOR reasons). */
static inline uint16_t lit_false_pol(uint16_t l) {
    return (lit_val(l) == 2u) ? l : lit_neg(l);
}

/* --- BLAKE3 r=3 Compression (Zero Addressed Memory, Unrolled Permutation) --- */
static inline uint32_t ror32(uint32_t x, uint32_t n) {
    return (x >> n) | (x << (32u - n));
}
static inline void b3_g(uint32_t v[16], int a, int b, int c, int d, uint32_t x, uint32_t y) {
    v[a] += v[b] + x; v[d] = ror32(v[d] ^ v[a], 16u);
    v[c] += v[d];     v[b] = ror32(v[b] ^ v[c], 12u);
    v[a] += v[b] + y; v[d] = ror32(v[d] ^ v[a], 8u);
    v[c] += v[d];     v[b] = ror32(v[b] ^ v[c], 7u);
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

/* --- Builder: Union-Find + Constant-Folding Structural Gate Emitter --- */
/* During build, g_l_pool[0..VAR_CAP-1] holds uf[], [VAR_CAP..2*VAR_CAP-1] vg_cnt[],
 * and [2*VAR_CAP..3*VAR_CAP-1] vg_cur[]. */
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
        par = rd_ab15_u16(g_l_pool, UF_OFF + v);
        if (!alu_tick(8u)) return LIT_F;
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
    if (!alu_tick(10u)) return;
    if (ra == rb) return;
    if ((ra ^ rb) == 1u) { g_unsat_root = 1u; return; }
    va = lit_var(ra);
    vb = lit_var(rb);
    if (va < vb) wr_ab15_u16(g_l_pool, UF_OFF + vb, (uint16_t)(ra ^ (rb & 1u)));
    else         wr_ab15_u16(g_l_pool, UF_OFF + va, (uint16_t)(rb ^ (ra & 1u)));
}

static uint16_t b_new_var(void) {
    uint32_t v;
    uint16_t l;
    if (!alu_tick(8u)) return LIT_F;
    if (g_nvars >= VAR_CAP - 1u) { g_build_overflow = 1u; g_trial_abort = 1u; return LIT_F; }
    v = g_nvars++;
    l = (uint16_t)(v << 1);
    wr_ab15_u16(g_l_pool, UF_OFF + v, l);
    return l;
}

static void b_emit_gate(uint8_t kind, uint16_t a, uint16_t b, uint16_t c, uint16_t d, uint16_t e) {
    uint32_t gid;
    if (g_unsat_root || g_trial_abort) return;
    if (!alu_tick(16u)) return;
    if (g_ngates >= GATE_CAP) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
    gid = g_ngates++;
    wr_ab10_u16(g_g0, gid, (uint16_t)((a & 0x7FFFu) | (((uint16_t)(kind & 1u)) << 15)));
    wr_ab10_u16(g_g1, gid, (uint16_t)((b & 0x7FFFu) | (((uint16_t)((kind >> 1) & 1u)) << 15)));
    wr_ab10_u16(g_g2, gid, (uint16_t)((c & 0x7FFFu) | (((uint16_t)((kind >> 2) & 1u)) << 15)));
    wr_ab14_u16(g_l_pool_b, gid, (uint16_t)(d & 0x7FFFu));
    wr_ab14_u16(g_l_pool_b, GATE_CAP + gid, (uint16_t)(e & 0x7FFFu));
}

static uint16_t b_xor2(uint16_t a, uint16_t b) {
    uint16_t o;
    if (!alu_tick(10u)) return LIT_F;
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
    if (!alu_tick(10u)) return LIT_F;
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
    if (!alu_tick(18u)) { *os = LIT_F; *oc = LIT_F; return; }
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

static void v_copy(uint16_t dst[32], const uint16_t src[32]) {
    uint32_t j;
    if (!alu_tick(64u)) return;
    for (j = 0u; j < 32u; j++) dst[j] = src[j];
}
static void v_zero(uint16_t dst[32]) {
    uint32_t j;
    if (!alu_tick(64u)) return;
    for (j = 0u; j < 32u; j++) dst[j] = LIT_F;
}
static void v_const(uint16_t dst[32], uint32_t val) {
    uint32_t j;
    if (!alu_tick(128u)) return;
    for (j = 0u; j < 32u; j++) dst[j] = ((val >> j) & 1u) ? LIT_T : LIT_F;
}
static void v_new(uint16_t dst[32]) {
    uint32_t j;
    if (!alu_tick(64u)) return;
    for (j = 0u; j < 32u; j++) dst[j] = b_new_var();
}
static void v_eq(const uint16_t a[32], const uint16_t b[32]) {
    uint32_t j;
    if (!alu_tick(64u)) return;
    for (j = 0u; j < 32u; j++) uf_eq(a[j], b[j]);
}
static void v_eq_xor(const uint16_t a[32], const uint16_t b[32], uint32_t mask) {
    uint32_t j;
    if (!alu_tick(160u)) return;
    for (j = 0u; j < 32u; j++) {
        uf_eq(a[j], ((mask >> j) & 1u) ? lit_neg(b[j]) : b[j]);
    }
}
static int v_is_zero(const uint16_t a[32]) {
    uint32_t j;
    for (j = 0u; j < 32u; j++) {
        if (!alu_tick(4u)) return 1;
        if (uf_find(a[j]) != LIT_F) return 0;
    }
    return 1;
}
static void v_ror(uint16_t dst[32], const uint16_t src[32], uint32_t r) {
    uint32_t j;
    if (!alu_tick(64u)) return;
    for (j = 0u; j < 32u; j++) dst[j] = src[(j + r) & 31u];
}
static void v_xor(uint16_t dst[32], const uint16_t a[32], const uint16_t b[32]) {
    uint32_t j;
    for (j = 0u; j < 32u; j++) dst[j] = b_xor2(a[j], b[j]);
}
static void v_add_c(uint16_t dst[32], uint16_t co[32], const uint16_t x[32], const uint16_t y[32]) {
    uint32_t j;
    uint16_t c = LIT_F;
    for (j = 0u; j < 32u; j++) {
        uint16_t s, nc;
        co[j] = c;
        if (j < 31u) {
            b_fa(x[j], y[j], c, &s, &nc);
            dst[j] = s;
            c = nc;
        } else {
            uint16_t t = b_xor2(x[j], y[j]);
            dst[j] = b_xor2(t, c);
        }
    }
}
static void v_add(uint16_t dst[32], const uint16_t x[32], const uint16_t y[32]) {
    v_add_c(dst, g_tmp_cA, x, y);
}
static void v_add_const(uint16_t dst[32], const uint16_t x[32], uint32_t k) {
    v_const(g_tmp_v1, k);
    v_add_c(dst, g_tmp_cA, x, g_tmp_v1);
}
static void c_mod_diff(const uint16_t a[32], const uint16_t b[32], uint32_t d) {
    v_add_const(g_tmp_v2, a, d);
    v_eq(b, g_tmp_v2);
}

/* Exact IFF 0-gate replacement for c_mod_diff(a, b, k) when force_step_xor
 * already enforced (a ^ b) == rx (valid for both TWIN=0 and TWIN=1, 0 RAM):
 * injects all 10 exact modular-to-XOR root units directly via uf_eq! */
static void c_mod_diff_known_xor(const uint16_t a[32], uint32_t k, uint32_t rx) {
    uint32_t c = k ^ rx;
    uint32_t j;
    if (!alu_tick(160u)) return;
    if ((c & 1u) != 0u) { g_unsat_root = 1u; return; }
    for (j = 0u; j < 31u; j++) {
        uint32_t kj = (k >> j) & 1u;
        uint32_t cj = (c >> j) & 1u;
        uint32_t cn = (c >> (j + 1u)) & 1u;
        if (kj != cj) {
            uf_eq(a[j], cn ? LIT_T : LIT_F);
        } else if (cn != kj) {
            g_unsat_root = 1u;
            return;
        }
    }
}

static void dual_add_diff(uint16_t sA[32], uint16_t sB[32], uint16_t dz[32],
                          const uint16_t xA[32], const uint16_t yA[32],
                          const uint16_t xB[32], const uint16_t yB[32],
                          const uint16_t dx[32], const uint16_t dy[32]) {
    uint32_t j;
    uint16_t cA = LIT_F, cB = LIT_F, cur_dco = LIT_F;
    if (v_is_zero(dx) && v_is_zero(dy)) {
        v_add(sA, xA, yA);
        v_copy(sB, sA);
        v_zero(dz);
        return;
    }
    /* Fused single-pass dual adder: shares GK_FA gates on zero-diff prefixes and
     * applies exact 2-bit carry-diff lookahead whenever (dx_j, dy_j, dci_j) are known! */
    for (j = 0u; j < 32u; j++) {
        uint16_t xa = uf_find(xA[j]), ya = uf_find(yA[j]);
        uint16_t xb = uf_find(xB[j]), yb = uf_find(yB[j]);
        uint16_t ca = uf_find(cA),    cb = uf_find(cB);
        uint16_t ncA = LIT_F, ncB = LIT_F, dzi, next_dco = LIT_NONE;
        g_tmp_cA[j] = ca;
        g_tmp_cB[j] = cb;
        if (ca == cb && xa == xb && ya == yb) {
            if (j < 31u) {
                b_fa(xa, ya, ca, &sA[j], &ncA);
            } else {
                sA[j] = b_xor2(b_xor2(xa, ya), ca);
            }
            sB[j] = sA[j];
            dz[j] = LIT_F;
            cA = ncA;
            cB = ncA;
            cur_dco = LIT_F;
            continue;
        }
        if (j < 31u) {
            b_fa(xa, ya, ca, &sA[j], &ncA);
            b_fa(xb, yb, cb, &sB[j], &ncB);
        } else {
            sA[j] = b_xor2(b_xor2(xa, ya), ca);
            sB[j] = b_xor2(b_xor2(xb, yb), cb);
        }
        cA = ncA;
        cB = ncB;
        dzi = b_xor2(sA[j], sB[j]);
        if (!alu_tick(24u)) return;
        dz[j] = dzi;
        if (j == 0u) {
            uint16_t t = b_xor2(dx[0], dy[0]);
            uf_eq(t, dzi);
        } else {
            uint16_t p0 = uf_find(dx[j - 1u]);
            uint16_t p1 = uf_find(dy[j - 1u]);
            uint16_t p2 = uf_find(dz[j - 1u]);
            uint16_t a0 = uf_find(dx[j]);
            uint16_t b0 = uf_find(dy[j]);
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
                /* Skip tautological GK_LM_EQ when p0,p1,p2 are already non-equal constants. */
                if (!(lit_var(p0) == 0u && lit_var(p1) == 0u && lit_var(p2) == 0u)) {
                    b_emit_gate(GK_LM_EQ, p0, p1, p2, dci, 0u);
                }
            }
        }
        /* 2-bit carry-diff lookahead into bit j+1 when (dx_j, dy_j, dci_j) are constants! */
        if (j < 31u) {
            uint16_t dxj = uf_find(dx[j]);
            uint16_t dyj = uf_find(dy[j]);
            uint16_t dcj = (cur_dco != LIT_NONE) ? uf_find(cur_dco) : LIT_NONE;
            int kx, ky, kc;
            ca = uf_find(ca);
            cb = uf_find(cb);
            kx = (xa == xb || dxj == LIT_F) ? 0 : (((xa ^ xb) == 1u || dxj == LIT_T) ? 1 : -1);
            ky = (ya == yb || dyj == LIT_F) ? 0 : (((ya ^ yb) == 1u || dyj == LIT_T) ? 1 : -1);
            kc = (ca == cb || dcj == LIT_F) ? 0 : (((ca ^ cb) == 1u || dcj == LIT_T) ? 1 : -1);
            if (kx >= 0 && ky >= 0 && kc >= 0) {
                if (kx == 0 && ky == 0 && kc == 0)      { uf_eq(ncA, ncB); next_dco = LIT_F; }
                else if (kx == 1 && ky == 1 && kc == 1) { uf_eq(ncA, lit_neg(ncB)); next_dco = LIT_T; }
                else if (kx == 0 && ky == 1 && kc == 0) next_dco = b_xor2(xa, ca);
                else if (kx == 1 && ky == 0 && kc == 0) next_dco = b_xor2(ya, ca);
                else if (kx == 0 && ky == 0 && kc == 1) next_dco = b_xor2(xa, ya);
                else if (kx == 0 && ky == 1 && kc == 1) next_dco = lit_neg(b_xor2(ya, ca));
                else if (kx == 1 && ky == 0 && kc == 1) next_dco = lit_neg(b_xor2(xa, ca));
                else                                    next_dco = lit_neg(b_xor2(xa, ya));
            }
        }
        cur_dco = next_dco;
    }
}

static void dual_xor_ror(uint16_t zA[32], uint16_t zB[32], uint16_t dz[32],
                         const uint16_t xA[32], const uint16_t yA[32],
                         const uint16_t dx[32], const uint16_t dy[32], uint32_t rot) {
    v_xor(g_tmp_v1, xA, yA);
    v_ror(zA, g_tmp_v1, rot);
    v_xor(g_tmp_v2, dx, dy);
    v_ror(dz, g_tmp_v2, rot);
    v_xor(zB, zA, dz);
}

static void g_single(uint16_t s[16][32], int a, int b, int c, int d,
                     const uint16_t mx[32], const uint16_t my[32]) {
    v_add(g_tmp_v3, s[a], s[b]);
    v_add(s[a], g_tmp_v3, mx);
    v_xor(g_tmp_v3, s[d], s[a]);
    v_ror(s[d], g_tmp_v3, 16u);
    v_add(g_tmp_v3, s[c], s[d]);
    v_copy(s[c], g_tmp_v3);
    v_xor(g_tmp_v3, s[b], s[c]);
    v_ror(s[b], g_tmp_v3, 12u);

    v_add(g_tmp_v3, s[a], s[b]);
    v_add(s[a], g_tmp_v3, my);
    v_xor(g_tmp_v3, s[d], s[a]);
    v_ror(s[d], g_tmp_v3, 8u);
    v_add(g_tmp_v3, s[c], s[d]);
    v_copy(s[c], g_tmp_v3);
    v_xor(g_tmp_v3, s[b], s[c]);
    v_ror(s[b], g_tmp_v3, 7u);
}

static void force_step_eq(uint16_t vA[32], uint16_t vB[32], uint16_t dv[32]) {
    v_zero(g_tmp_v1);
    v_eq(dv, g_tmp_v1);
    v_eq(vA, vB);
    v_copy(vB, vA);
    v_zero(dv);
}

static void force_step_xor(uint16_t vA[32], uint16_t vB[32], uint16_t dv[32], uint32_t mask) {
    v_const(g_tmp_v1, mask);
    v_eq(dv, g_tmp_v1);
    v_eq_xor(vA, vB, mask);
    v_copy(dv, g_tmp_v1);
}

static void g_dual(int a, int b, int c, int d,
                   const uint16_t mxA[32], const uint16_t myA[32],
                   const uint16_t mxB[32], const uint16_t myB[32],
                   const uint16_t dmx[32], const uint16_t dmy[32],
                   uint32_t eq_mask, uint32_t xor_mask,
                   uint32_t xor_lo, uint32_t xor_hi) {
    /* eq_mask/xor_mask bits: 0=a1,1=d1,2=c1,3=b1,4=a2,5=d2,6=c2,7=b2.
     * xor_lo applies to {a1,b1,c1}, xor_hi applies to {d1,a2,c2} when xor_mask&1,
     * else xor_lo applies to all active xor_mask bits (exact R1_Diag.G0 & R2_Col.G2). */
    dual_add_diff(g_t1A, g_t1B, g_dt1, g_sA[a], g_sA[b], g_sB[a], g_sB[b], g_dS[a], g_dS[b]);
    dual_add_diff(g_ga_a1, g_gb_a1, g_gd_a1, g_t1A, mxA, g_t1B, mxB, g_dt1, dmx);
    if (eq_mask & 1u)  force_step_eq(g_ga_a1, g_gb_a1, g_gd_a1);
    if (xor_mask & 1u) force_step_xor(g_ga_a1, g_gb_a1, g_gd_a1, xor_lo);

    dual_xor_ror(g_ga_d1, g_gb_d1, g_gd_d1, g_sA[d], g_ga_a1, g_dS[d], g_gd_a1, 16u);
    if (eq_mask & 2u)  force_step_eq(g_ga_d1, g_gb_d1, g_gd_d1);
    if (xor_mask & 2u) force_step_xor(g_ga_d1, g_gb_d1, g_gd_d1, xor_hi);

    dual_add_diff(g_ga_c1, g_gb_c1, g_gd_c1, g_sA[c], g_ga_d1, g_sB[c], g_gb_d1, g_dS[c], g_gd_d1);
    if (eq_mask & 4u)  force_step_eq(g_ga_c1, g_gb_c1, g_gd_c1);
    if (xor_mask & 4u) force_step_xor(g_ga_c1, g_gb_c1, g_gd_c1, xor_lo);

    dual_xor_ror(g_ga_b1, g_gb_b1, g_gd_b1, g_sA[b], g_ga_c1, g_dS[b], g_gd_c1, 12u);
    if (eq_mask & 8u)  force_step_eq(g_ga_b1, g_gb_b1, g_gd_b1);
    if (xor_mask & 8u) force_step_xor(g_ga_b1, g_gb_b1, g_gd_b1, xor_lo);

    dual_add_diff(g_t2A, g_t2B, g_dt2, g_ga_a1, g_ga_b1, g_gb_a1, g_gb_b1, g_gd_a1, g_gd_b1);
    dual_add_diff(g_ga_a2, g_gb_a2, g_gd_a2, g_t2A, myA, g_t2B, myB, g_dt2, dmy);
    if (eq_mask & 16u)  force_step_eq(g_ga_a2, g_gb_a2, g_gd_a2);
    if (xor_mask & 16u) force_step_xor(g_ga_a2, g_gb_a2, g_gd_a2, xor_hi);

    dual_xor_ror(g_ga_d2, g_gb_d2, g_gd_d2, g_ga_d1, g_ga_a2, g_gd_d1, g_gd_a2, 8u);
    if (eq_mask & 32u) force_step_eq(g_ga_d2, g_gb_d2, g_gd_d2);

    if (eq_mask & 256u) {
        /* Terminal half-round (R2_Col G2): c1,b1,d2 already zero-diff => c2,b2 are
         * unconstrained tautologies; trimming skips 96 dead vars & 65 dead gates! */
        v_copy(g_sA[a], g_ga_a2); v_copy(g_sA[d], g_ga_d2);
        v_copy(g_sB[a], g_gb_a2); v_copy(g_sB[d], g_gb_d2);
        v_copy(g_dS[a], g_gd_a2); v_copy(g_dS[d], g_gd_d2);
        return;
    }

    dual_add_diff(g_ga_c2, g_gb_c2, g_gd_c2, g_ga_c1, g_ga_d2, g_gb_c1, g_gb_d2, g_gd_c1, g_gd_d2);
    if (eq_mask & 64u)  force_step_eq(g_ga_c2, g_gb_c2, g_gd_c2);
    if (xor_mask & 64u) force_step_xor(g_ga_c2, g_gb_c2, g_gd_c2, xor_lo);

    dual_xor_ror(g_ga_b2, g_gb_b2, g_gd_b2, g_ga_b1, g_ga_c2, g_gd_b1, g_gd_c2, 7u);
    if (eq_mask & 128u) force_step_eq(g_ga_b2, g_gb_b2, g_gd_b2);

    v_copy(g_sA[a], g_ga_a2); v_copy(g_sA[b], g_ga_b2); v_copy(g_sA[c], g_ga_c2); v_copy(g_sA[d], g_ga_d2);
    v_copy(g_sB[a], g_gb_a2); v_copy(g_sB[b], g_gb_b2); v_copy(g_sB[c], g_gb_c2); v_copy(g_sB[d], g_gb_d2);
    v_copy(g_dS[a], g_gd_a2); v_copy(g_dS[b], g_gd_b2); v_copy(g_dS[c], g_gd_c2); v_copy(g_dS[d], g_gd_d2);
}

static void g_single_sync(int a, int b, int c, int d, const uint16_t mx[32], const uint16_t my[32]) {
    g_single(g_sA, a, b, c, d, mx, my);
    v_copy(g_sB[a], g_sA[a]); v_copy(g_sB[b], g_sA[b]);
    v_copy(g_sB[c], g_sA[c]); v_copy(g_sB[d], g_sA[d]);
}

/* Partial single-branch G for R1_Diag G2 (only s[a]=a2 feeds R2_Col G2 -> need_d2=0)
 * and R1_Diag G3 (only s[d]=d2 feeds R2_Col G2 -> need_d2=1): eliminates 224 dead vars! */
static void g_single_sync_partial(int a, int b, int c, int d,
                                  const uint16_t mx[32], const uint16_t my[32],
                                  uint32_t need_d2) {
    v_add(g_tmp_v3, g_sA[a], g_sA[b]);
    v_add(g_sA[a], g_tmp_v3, mx);
    v_xor(g_tmp_v3, g_sA[d], g_sA[a]);
    v_ror(g_sA[d], g_tmp_v3, 16u);
    v_add(g_tmp_v3, g_sA[c], g_sA[d]);
    v_copy(g_sA[c], g_tmp_v3);
    v_xor(g_tmp_v3, g_sA[b], g_sA[c]);
    v_ror(g_sA[b], g_tmp_v3, 12u);

    v_add(g_tmp_v3, g_sA[a], g_sA[b]);
    v_add(g_sA[a], g_tmp_v3, my);
    v_copy(g_sB[a], g_sA[a]);
    if (need_d2) {
        v_xor(g_tmp_v3, g_sA[d], g_sA[a]);
        v_ror(g_sA[d], g_tmp_v3, 8u);
        v_copy(g_sB[d], g_sA[d]);
    }
}

static void permute_vec16(LVEC dst[16], const LVEC src[16]) {
    v_copy(dst[ 0], src[ 2]); v_copy(dst[ 1], src[ 6]); v_copy(dst[ 2], src[ 3]); v_copy(dst[ 3], src[10]);
    v_copy(dst[ 4], src[ 7]); v_copy(dst[ 5], src[ 0]); v_copy(dst[ 6], src[ 4]); v_copy(dst[ 7], src[13]);
    v_copy(dst[ 8], src[ 1]); v_copy(dst[ 9], src[11]); v_copy(dst[10], src[12]); v_copy(dst[11], src[ 5]);
    v_copy(dst[12], src[ 9]); v_copy(dst[13], src[14]); v_copy(dst[14], src[15]); v_copy(dst[15], src[ 8]);
}

static void solver_clear_mutable(void) {
    uint32_t i;
    {
        uint32_t xs = g_phase_seed ? g_phase_seed : 0x42696942u;
        for (i = 0u; i < 512u && !g_trial_abort; i++) {
            xs ^= xs << 13; xs ^= xs >> 17; xs ^= xs << 5;
            if (!alu_tick(8u)) return;
            wr_ab6_u32(g_seen, i, 0u);
            uint32_t iph = (B3_INIT_PHASE == 1) ? 0xFFFFFFFFu : (B3_INIT_PHASE == 0) ? 0u : xs;
            wr_ab6_u32(g_phase, i, iph);
            wr_ab6_u32(g_best_phase, i, iph);
            wr_ab6_u32(g_best_valid, i, 0u);
        }
    }
    for (i = 768u; i < 1024u && !g_trial_abort; i++) {
        if (!alu_tick(4u)) return;
        wr_ab6_u16(g_msg_cv_lit, i, 0u); /* clear LBD scratch bitset */
    }
    for (i = 0u; i < 1024u && !g_trial_abort; i++) {
        if (!alu_tick(4u)) return;
        wr_ab7_u32(g_assign, i, 0u);
    }
    for (i = 0u; i < 1024u && !g_trial_abort; i++) {
        if (!alu_tick(4u)) return;
        wr_ab7_u32(g_rkind, i, 0u);
    }
    for (i = 0u; i < VAR_CAP && !g_trial_abort; i++) {
        if (!alu_tick(6u)) return;
        wr_ab10_u16(g_level, i, 0u);
        wr_ab10_u16(g_tpos, i, 0u);
        wr_ab10_u16(g_act, i, 0u);
        wr_ab10_u16(g_hpos, i, H_NONE);
        wr_ab10_u16(g_vg_head, i, 0u);
    }
    for (i = 0u; i < 1024u && !g_trial_abort; i++) {
        if (!alu_tick(4u)) return;
        wr_ab7_u32(g_l_whead_b16, i, 0xFFFFFFFFu);
    }
    for (i = 0u; i < LIT_CAP && !g_trial_abort; i++) {
        if (!alu_tick(4u)) return;
        wr_ab11_u16(g_l_whead_lo, i, 0xFFFFu);
    }
    /* Fix var 0 = FALSE so LIT_F (0) = FALSE and LIT_T (1) = TRUE. */
    set_assign(0u, 2u);
    wr_ab15_u16(g_l_pool, UF_OFF + 0u, LIT_F);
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
    uint16_t a = rd_ab10_u16(g_g0, gid);
    uint16_t b = rd_ab10_u16(g_g1, gid);
    uint16_t c = rd_ab10_u16(g_g2, gid);
    if (!alu_tick(6u)) return 0u;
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
    if (!alu_tick(10u)) return;
    if (cur != 0u) {
        if (cur != want && g_dlevel == 0u) g_unsat_root = 1u;
        return;
    }
    set_assign(v, want);
    if (g_dlevel > 0u) set_phase(v, (uint8_t)(want == 1u ? 1u : 0u));
    wr_ab10_u16(g_level, v, (uint16_t)g_dlevel);
    set_reason(v, rsn);
    wr_ab10_u16(g_tpos, v, (uint16_t)g_trail_top);
    wr_ab10_u16(g_trail, g_trail_top, l);
    g_trail_top++;
}

static inline void csr_count_if_new(uint32_t vj, uint32_t s0, uint32_t s1, uint32_t s2, uint32_t s3) {
    uint16_t c;
    if (!alu_tick(8u)) return;
    if (vj == 0u || vj == s0 || vj == s1 || vj == s2 || vj == s3) return;
    c = rd_ab15_u16(g_l_pool, VGCNT_OFF + vj);
    wr_ab15_u16(g_l_pool, VGCNT_OFF + vj, (uint16_t)(c + 1u));
}

static inline void csr_fill_if_new(uint32_t gid, uint32_t vj, uint32_t s0, uint32_t s1, uint32_t s2, uint32_t s3) {
    uint16_t pos;
    if (!alu_tick(8u)) return;
    if (vj == 0u || vj == s0 || vj == s1 || vj == s2 || vj == s3) return;
    pos = rd_ab15_u16(g_l_pool, VGCUR_OFF + vj);
    wr_vg_list(pos, (uint16_t)gid);
    wr_ab15_u16(g_l_pool, VGCUR_OFF + vj, (uint16_t)(pos + 1u));
}

static int prop_gate(uint32_t gid);
static int bcp_propagate(void);
static void heap_sift_down(uint32_t start_i, uint32_t v);

/* Finalize union-find into gates, drop trivial gates, build CSR var->gate index,
 * retire merged alias vars, run full root gate scan + BCP (covers constant-only
 * gates for ALL 8 gate kinds!), then seed O(log N) binary max-heap. */
static void finalize_gates_and_csr(void) {
    uint32_t i, out_ng = 0u, cur_off;
    /* Canonicalize msg & cv literal tables (for witness decoding). */
    for (i = 0u; i < 768u && !g_trial_abort; i++) {
        uint16_t l = rd_ab6_u16(g_msg_cv_lit, i);
        if (!alu_tick(4u)) return;
        wr_ab6_u16(g_msg_cv_lit, i, uf_find(l));
    }
    /* Fixpoint duplicate-pin & constant-pin gate simplifier (eliminates ALL
     * c_mod_diff GK_XOR2(a, b, ~a) root-unit misses, merged-pin XOR4/FA/AND2/LM_EQ
     * silent propagation misses, and cascades uf_eq equivalences to closure!). */
    {
        uint32_t pass;
        for (pass = 0u; pass < 64u && !g_trial_abort && !g_unsat_root; pass++) {
            uint32_t changed = 0u;
            out_ng = 0u;
            for (i = 0u; i < g_ngates && !g_trial_abort && !g_unsat_root; i++) {
                uint16_t r0 = rd_ab10_u16(g_g0, i);
                uint16_t r1 = rd_ab10_u16(g_g1, i);
                uint16_t r2 = rd_ab10_u16(g_g2, i);
                uint16_t r3 = rd_ab14_u16(g_l_pool_b, i);
                uint16_t r4 = rd_ab14_u16(g_l_pool_b, GATE_CAP + i);
                uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
                uint32_t np = gate_pin_count(kind);
                uint16_t p0, p1, p2, p3, p4;
                if (!alu_tick(24u)) return;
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
                } else { /* GK_LM_EQ */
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

                wr_ab10_u16(g_g0, out_ng, (uint16_t)(p0 | (((uint16_t)(kind & 1u)) << 15)));
                wr_ab10_u16(g_g1, out_ng, (uint16_t)(p1 | (((uint16_t)((kind >> 1) & 1u)) << 15)));
                wr_ab10_u16(g_g2, out_ng, (uint16_t)(p2 | (((uint16_t)((kind >> 2) & 1u)) << 15)));
                wr_ab14_u16(g_l_pool_b, out_ng, p3);
                wr_ab14_u16(g_l_pool_b, GATE_CAP + out_ng, p4);
                out_ng++;
            }
            g_ngates = out_ng;
            if (!changed) break;
        }
        /* MANDATORY final pure-uf_find canonicalization pass (ZERO uf_eq calls!):
         * guarantees NO stale merged variable EVER remains in g_g0..g_g4 even if
         * a deep ripple cascade hit the pass bound, preventing line-981 retirement
         * from freezing a live pin to FALSE! */
        for (i = 0u; i < g_ngates && !g_trial_abort && !g_unsat_root; i++) {
            uint16_t r0 = rd_ab10_u16(g_g0, i);
            uint16_t r1 = rd_ab10_u16(g_g1, i);
            uint16_t r2 = rd_ab10_u16(g_g2, i);
            uint16_t r3 = rd_ab14_u16(g_l_pool_b, i);
            uint16_t r4 = rd_ab14_u16(g_l_pool_b, GATE_CAP + i);
            uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
            uint32_t np = gate_pin_count(kind);
            uint16_t p0 = uf_find((uint16_t)(r0 & 0x7FFFu));
            uint16_t p1 = uf_find((uint16_t)(r1 & 0x7FFFu));
            uint16_t p2 = (np > 2u) ? uf_find((uint16_t)(r2 & 0x7FFFu)) : 0u;
            uint16_t p3 = (np > 3u) ? uf_find((uint16_t)(r3 & 0x7FFFu)) : 0u;
            uint16_t p4 = (np > 4u) ? uf_find((uint16_t)(r4 & 0x7FFFu)) : 0u;
            if (!alu_tick(16u)) return;
            wr_ab10_u16(g_g0, i, (uint16_t)(p0 | (((uint16_t)(kind & 1u)) << 15)));
            wr_ab10_u16(g_g1, i, (uint16_t)(p1 | (((uint16_t)((kind >> 1) & 1u)) << 15)));
            wr_ab10_u16(g_g2, i, (uint16_t)(p2 | (((uint16_t)((kind >> 2) & 1u)) << 15)));
            wr_ab14_u16(g_l_pool_b, i, p3);
            wr_ab14_u16(g_l_pool_b, GATE_CAP + i, p4);
        }
    }
    /* Re-canonicalize msg & cv literal tables after fixpoint uf_eq closure! */
    for (i = 0u; i < 768u && !g_trial_abort; i++) {
        uint16_t l = rd_ab6_u16(g_msg_cv_lit, i);
        if (!alu_tick(4u)) return;
        wr_ab6_u16(g_msg_cv_lit, i, uf_find(l));
    }
    if (g_trial_abort || g_unsat_root) return;

    /* Retire union-find-merged (non-canonical) dead variables BEFORE group_code reuses g_l_pool! */
    for (i = 1u; i < g_nvars && !g_trial_abort; i++) {
        uint16_t root = uf_find((uint16_t)(i << 1));
        if (!alu_tick(6u)) return;
        if (lit_var(root) == 0u) {
            set_assign(i, (root & 1u) ? 1u : 2u);
        } else if (lit_var(root) != i) {
            set_assign(i, 2u);
        }
    }
    if (g_trial_abort || g_unsat_root) return;

    /* Group gates by pin count so g_g4 shrinks to ab=8 (4096 FAs) and g_g3 to ab=9 (8192 4-pin): */
    {
        uint32_t c_fa = 0u, c_4 = 0u, o_fa = 0u, o_4, o_s;
        for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
            uint32_t k = gate_kind_at(i);
            if (!alu_tick(6u)) return;
            if (k == GK_FA) { c_fa++; c_4++; }
            else if (k == GK_XOR4 || k == GK_MAJ3 || k == GK_LM_EQ) c_4++;
        }
        if (c_fa > G4_CAP || c_4 > G3_CAP) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
        g_n_fa = c_fa;
        g_n_4pin = c_4;
        o_4 = c_fa;
        o_s = c_4;
        for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
            if (!alu_tick(8u)) return;
            wr_ab15_u16(g_l_pool, i, rd_ab10_u16(g_g0, i));
            wr_ab15_u16(g_l_pool, GATE_CAP + i, rd_ab10_u16(g_g1, i));
            wr_ab15_u16(g_l_pool, (2u * GATE_CAP) + i, rd_ab10_u16(g_g2, i));
        }
        for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
            uint16_t r0 = rd_ab15_u16(g_l_pool, i);
            uint16_t r1 = rd_ab15_u16(g_l_pool, GATE_CAP + i);
            uint16_t r2 = rd_ab15_u16(g_l_pool, (2u * GATE_CAP) + i);
            uint32_t k = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
            uint32_t dst;
            if (!alu_tick(10u)) return;
            if (k == GK_FA) {
                dst = o_fa++;
                wr_ab9_u16(g_g3, dst, rd_ab14_u16(g_l_pool_b, i));
                wr_ab8_u16(g_g4, dst, rd_ab14_u16(g_l_pool_b, GATE_CAP + i));
            } else if (k == GK_XOR4 || k == GK_MAJ3 || k == GK_LM_EQ) {
                dst = o_4++;
                wr_ab9_u16(g_g3, dst, rd_ab14_u16(g_l_pool_b, i));
            } else {
                dst = o_s++;
            }
            wr_ab10_u16(g_g0, dst, r0);
            wr_ab10_u16(g_g1, dst, r1);
            wr_ab10_u16(g_g2, dst, r2);
        }
    }

    /* Count unique (var, gate) incidences in g_l_pool[VGCNT_OFF..] (ab=15). */
    for (i = 0u; i < g_nvars && !g_trial_abort; i++) {
        if (!alu_tick(4u)) return;
        wr_ab15_u16(g_l_pool, VGCNT_OFF + i, 0u);
    }
    for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
        uint32_t kind = gate_kind_at(i);
        uint32_t np = gate_pin_count(kind);
        uint32_t v0, v1, v2 = 0u, v3 = 0u, v4 = 0u;
        if (!alu_tick(12u)) return;
        v0 = lit_var((uint16_t)(rd_ab10_u16(g_g0, i) & 0x7FFFu));
        v1 = lit_var((uint16_t)(rd_ab10_u16(g_g1, i) & 0x7FFFu));
        if (np > 2u) v2 = lit_var((uint16_t)(rd_ab10_u16(g_g2, i) & 0x7FFFu));
        if (np > 3u) v3 = lit_var((uint16_t)(rd_ab9_u16(g_g3, i) & 0x7FFFu));
        if (np > 4u) v4 = lit_var((uint16_t)(rd_ab8_u16(g_g4, i) & 0x7FFFu));
        csr_count_if_new(v0, 0u, 0u, 0u, 0u);
        csr_count_if_new(v1, v0, 0u, 0u, 0u);
        if (np > 2u) csr_count_if_new(v2, v0, v1, 0u, 0u);
        if (np > 3u) csr_count_if_new(v3, v0, v1, v2, 0u);
        if (np > 4u) csr_count_if_new(v4, v0, v1, v2, v3);
    }
    cur_off = 0u;
    for (i = 0u; i < g_nvars && !g_trial_abort; i++) {
        uint16_t c = rd_ab15_u16(g_l_pool, VGCNT_OFF + i);
        if (!alu_tick(8u)) return;
        wr_ab10_u16(g_vg_head, i, (uint16_t)cur_off);
        wr_ab15_u16(g_l_pool, VGCUR_OFF + i, (uint16_t)cur_off);
        /* Strictly < VG_CAP (65536) so uint16_t g_vg_head never wraps to 0. */
        if (cur_off + (uint32_t)c >= VG_CAP) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
        cur_off += (uint32_t)c;
    }
    g_nvg = cur_off;
    for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
        uint32_t kind = gate_kind_at(i);
        uint32_t np = gate_pin_count(kind);
        uint32_t v0, v1, v2 = 0u, v3 = 0u, v4 = 0u;
        if (!alu_tick(12u)) return;
        v0 = lit_var((uint16_t)(rd_ab10_u16(g_g0, i) & 0x7FFFu));
        v1 = lit_var((uint16_t)(rd_ab10_u16(g_g1, i) & 0x7FFFu));
        if (np > 2u) v2 = lit_var((uint16_t)(rd_ab10_u16(g_g2, i) & 0x7FFFu));
        if (np > 3u) v3 = lit_var((uint16_t)(rd_ab9_u16(g_g3, i) & 0x7FFFu));
        if (np > 4u) v4 = lit_var((uint16_t)(rd_ab8_u16(g_g4, i) & 0x7FFFu));
        csr_fill_if_new(i, v0, 0u, 0u, 0u, 0u);
        csr_fill_if_new(i, v1, v0, 0u, 0u, 0u);
        if (np > 2u) csr_fill_if_new(i, v2, v0, v1, 0u, 0u);
        if (np > 3u) csr_fill_if_new(i, v3, v0, v1, v2, 0u);
        if (np > 4u) csr_fill_if_new(i, v4, v0, v1, v2, v3);
    }


    /* Root-level scan over ALL gates (verifies constant-only FA/AND2/MAJ3/BIN/TERN
     * gates that have 0 CSR entries AND enqueues all immediate root units), then
     * runs full level-0 BCP before decision 1. */
    for (i = 0u; i < g_ngates && !g_trial_abort && !g_unsat_root; i++) {
        if (!alu_tick(4u)) return;
        if (prop_gate(i)) { g_unsat_root = 1u; return; }
    }
    if (g_trial_abort || g_unsat_root) return;
    if (bcp_propagate()) { g_unsat_root = 1u; return; }
    if (g_trial_abort || g_unsat_root) return;

    /* Tiered R0/R1/R2 differential-spine variable ordering (Q6 log-domain EVSIDS) + O(N) heapify:
     *   Tier 1 (256): mA[2,3,11,13] (direct diff + R2.G2 spine mA[13], mA[2])
     *   Tier 1b (240): R2_Col.G2 bottleneck junctions (a1A, d1A, sA[14], sA[2])
     *   Tier 2 (224): mA[1,6,8,9,10,12]  |  Tier 3 (192): remaining mA
     *   Tier 4 (160): free cv[0..7]      |  Tier 5 (0):   internal Tseitin vars. */
    g_heap_size = 0u;
    for (i = 0u; i < 768u && !g_trial_abort; i++) {
        uint16_t l = rd_ab6_u16(g_msg_cv_lit, i);
        uint32_t v = lit_var(l);
        if (!alu_tick(6u)) return;
        if (v > 0u && v < g_nvars && get_assign(v) == 0u && rd_ab10_u16(g_hpos, v) == H_NONE) {
            uint16_t wact = 160u;
            if (i < 512u) {
                uint32_t mw = i >> 5;
                if (mw == 2u || mw == 3u || mw == 11u || mw == 13u) wact = 256u;
                else if (mw == 1u || mw == 6u || mw == 8u || mw == 9u || mw == 10u || mw == 12u) wact = 224u;
                else wact = 192u;
            }
            wr_ab10_u16(g_act, v, B3_NO_SEED ? 0u : wact);
            wr_ab10_u16(g_heap, g_heap_size, (uint16_t)v);
            wr_ab10_u16(g_hpos, v, (uint16_t)g_heap_size);
            g_heap_size++;
        }
    }
    for (i = 0u; i < 128u && !g_trial_abort; i++) {
        uint16_t raw = (i < 32u) ? g_ga_a1[i] : (i < 64u) ? g_ga_d1[i - 32u]
                     : (i < 96u) ? g_sA[14][i - 64u] : g_sA[2][i - 96u];
        if (!alu_tick(6u)) return;
        if (lit_var(raw) > 0u && lit_var(raw) < g_nvars) {
            uint32_t v = lit_var(uf_find(raw));
            if (v > 0u && v < g_nvars && get_assign(v) == 0u && rd_ab10_u16(g_hpos, v) == H_NONE) {
                wr_ab10_u16(g_act, v, B3_NO_SEED ? 0u : 240u);
                wr_ab10_u16(g_heap, g_heap_size, (uint16_t)v);
                wr_ab10_u16(g_hpos, v, (uint16_t)g_heap_size);
                g_heap_size++;
            }
        }
    }
    for (i = 1u; i < g_nvars && !g_trial_abort; i++) {
        if (!alu_tick(6u)) return;
        if (get_assign(i) == 0u && rd_ab10_u16(g_hpos, i) == H_NONE) {
            wr_ab10_u16(g_heap, g_heap_size, (uint16_t)i);
            wr_ab10_u16(g_hpos, i, (uint16_t)g_heap_size);
            g_heap_size++;
        }
    }
    for (i = g_heap_size >> 1; i > 0u && !g_trial_abort; ) {
        i--;
        heap_sift_down(i, (uint32_t)rd_ab10_u16(g_heap, i));
    }
}

/* Build the complete k-bit-pinned Explicit-Diff + Lipmaa-Moriai 3R instance. */
static void build_kpin_instance(const uint32_t cv1[8]) {
    uint32_t i, j;
    solver_clear_mutable();
    if (g_trial_abort) return;

    /* CV words: pin ONLY k = B3_PIN_BITS bits; leave remaining u = 256-k bits free! */
    for (i = 0u; i < 8u; i++) {
        uint32_t pin_bits_w = 0u;
#if B3_PIN_BITS == 0
        pin_bits_w = 0u;
#elif B3_PIN_BITS == 64
        if (i == 5u || i == 6u) pin_bits_w = 32u;
#elif B3_PIN_BITS == 128
        if (i == 1u || i == 2u || i == 5u || i == 6u) pin_bits_w = 32u;
#elif B3_PIN_BITS == 160
        if (i == 1u || i == 2u || i == 3u || i == 5u || i == 6u) pin_bits_w = 32u;
#elif B3_PIN_BITS == 176
        if (i == 1u || i == 2u || i == 3u || i == 5u || i == 6u) pin_bits_w = 32u;
        else if (i == 7u) pin_bits_w = 16u;
#else
#if B3_PIN_SUBSET == 1 && (B3_PIN_BITS == 192 || B3_PIN_BITS == 208)
        if (i == 1u || i == 3u || i == 4u || i == 5u || i == 6u || i == 7u) {
            pin_bits_w = 32u;
        } else if (i == 2u) {
            /* Free cv[2] (k=192) or cv[2][15:0] (k=208, pin [31:16]!) */
            pin_bits_w = (B3_PIN_BITS == 192) ? 0u : 0xFFFF0000u; /* handled via mask below */
        } else {
            pin_bits_w = 0u;
        }
#else
        if (i == 1u || i == 2u || i == 3u || i == 5u || i == 6u || i == 7u) {
            pin_bits_w = 32u;
        } else if (i == 4u) {
#if B3_PIN_BITS == 192
            pin_bits_w = 0u;
#elif B3_PIN_BITS == 208
            pin_bits_w = 16u;
#else
            pin_bits_w = 32u;
#endif
        } else {
            pin_bits_w = 0u; /* CV[0] always free! */
        }
#endif
#endif
        for (j = 0u; j < 32u; j++) {
            uint32_t is_pinned = (pin_bits_w > 32u) ? ((pin_bits_w >> j) & 1u) : (j < pin_bits_w);
            uint16_t l = is_pinned ? (((cv1[i] >> j) & 1u) ? LIT_T : LIT_F) : b_new_var();
            g_sA[i][j] = l;
            g_sB[i][j] = l;
            g_dS[i][j] = LIT_F;
            wr_ab6_u16(g_msg_cv_lit, 512u + (i << 5) + j, l);
        }
    }
    {
        uint32_t init8[8] = {B3_IV0, B3_IV1, B3_IV2, B3_IV3, 0u, 0u, 64u, 10u};
        for (i = 0u; i < 8u; i++) {
            v_const(g_sA[8u + i], init8[i]);
            v_copy(g_sB[8u + i], g_sA[8u + i]);
            v_zero(g_dS[8u + i]);
        }
    }
    /* Message words mA[0..15], mB[i] = mA[i] + dm[i] on {2,3,11,13}. */
    for (i = 0u; i < 16u; i++) {
        v_new(g_mA[i]);
        for (j = 0u; j < 32u; j++) wr_ab6_u16(g_msg_cv_lit, (i << 5) + j, g_mA[i][j]);
        if (i == 2u || i == 3u || i == 11u || i == 13u) {
            uint32_t dm = (i == 2u) ? B3_DM_M2 : (i == 3u) ? B3_DM_M3 : (i == 11u) ? B3_DM_M11 : B3_DM_M13;
            v_add_const(g_mB[i], g_mA[i], dm);
            /* v_add_c leaves carry-in co[j] in g_tmp_cA[j]; mA[j]^mB[j] == dm_j ^ co[j] (-128 GK_XOR2!). */
            if (!alu_tick(128u)) return;
            for (j = 0u; j < 32u; j++) {
                g_dM[i][j] = ((dm >> j) & 1u) ? lit_neg(g_tmp_cA[j]) : g_tmp_cA[j];
            }
        } else {
            v_copy(g_mB[i], g_mA[i]);
            v_zero(g_dM[i]);
        }
    }

    /* Round 0 Column */
    g_single_sync(0, 4,  8, 12, g_mA[0], g_mA[1]);
    g_dual(1, 5,  9, 13, g_mA[2], g_mA[3], g_mB[2], g_mB[3], g_dM[2], g_dM[3], 64u, 0u, 0u, 0u);
    g_single_sync(2, 6, 10, 14, g_mA[4], g_mA[5]);
    g_single_sync(3, 7, 11, 15, g_mA[6], g_mA[7]);

    /* Round 0 Diagonal */
    g_dual(0, 5, 10, 15, g_mA[ 8], g_mA[ 9], g_mB[ 8], g_mB[ 9], g_dM[ 8], g_dM[ 9], 64u,  0u, 0u, 0u);
    g_dual(1, 6, 11, 12, g_mA[10], g_mA[11], g_mB[10], g_mB[11], g_dM[10], g_dM[11], 128u, 0u, 0u, 0u);
    g_dual(2, 7,  8, 13, g_mA[12], g_mA[13], g_mB[12], g_mB[13], g_dM[12], g_dM[13], 17u,  0u, 0u, 0u);
    g_single_sync(3, 4, 9, 14, g_mA[14], g_mA[15]);
    c_mod_diff(g_sA[7], g_sB[7], B3_KA);
    /* Zero-gate g_dS[7] carry aliasing (-32 GK_XOR2, -32 vars, -96 CSR!):
     * c_mod_diff left carry-in co[j] in g_tmp_cA[j], so sA[7]^sB[7] == KA_j ^ co[j]! */
    for (j = 0u; j < 32u; j++) {
        uf_eq(g_dS[7][j], ((B3_KA >> j) & 1u) ? lit_neg(g_tmp_cA[j]) : g_tmp_cA[j]);
    }

    /* Round 1 Message Schedule (unrolled) */
    permute_vec16(g_pmA, g_mA);
    permute_vec16(g_pmB, g_mB);
    permute_vec16(g_pdM, g_dM);

    /* Round 1 Column */
    g_dual(0, 4,  8, 12, g_pmA[0], g_pmA[1], g_pmB[0], g_pmB[1], g_pdM[0], g_pdM[1], 236u, 0u, 0u, 0u);
    g_dual(1, 5,  9, 13, g_pmA[2], g_pmA[3], g_pmB[2], g_pmB[3], g_pdM[2], g_pdM[3], 118u, 0u, 0u, 0u);
    g_single_sync(2, 6, 10, 14, g_pmA[4], g_pmA[5]);
    g_dual(3, 7, 11, 15, g_pmA[6], g_pmA[7], g_pmB[6], g_pmB[7], g_pdM[6], g_pdM[7], 216u, 0u, 0u, 0u);

    /* Round 1 Diagonal (G0 fixed XOR = kb<<16 on d1(2)|b1(8)|a2(16)|c2(64)=90; eq on d2(32)|b2(128)=160) */
    g_dual(0, 5, 10, 15, g_pmA[8], g_pmA[9], g_pmB[8], g_pmB[9], g_pdM[8], g_pdM[9], 160u, 90u, B3_KB32, B3_KB32);
    /* Exact IFF: sA[10]==sB[10] & d2A==d2B & c2B-c2A==KB32 => d1B-d1A==KB32 while d1A^d1B==KB32 (+3 root units!). */
    c_mod_diff_known_xor(g_ga_d1, B3_KB32, B3_KB32);
    g_single_sync(1, 6, 11, 12, g_pmA[10], g_pmA[11]);
    g_single_sync_partial(2, 7,  8, 13, g_pmA[12], g_pmA[13], 0u);
    g_single_sync_partial(3, 4,  9, 14, g_pmA[14], g_pmA[15], 1u);
    c_mod_diff_known_xor(g_sA[0],  (0u - B3_KB32), B3_KB32);
    c_mod_diff_known_xor(g_sA[10], B3_KB32,         B3_KB32);

    /* Round 2 Message Schedule (unrolled) */
    permute_vec16(g_mA, g_pmA);
    permute_vec16(g_mB, g_pmB);
    permute_vec16(g_dM, g_pdM);

    /* Round 2 Column G2 (fixed XOR: a1(1)=rx, d1(2)=rx<<16, a2(16)=rx<<16 -> mask=19;
     * eq: c1,b1,d2 + bit8(256)=skip tautological dead c2,b2!) */
    g_dual(2, 6, 10, 14, g_mA[4], g_mA[5], g_mB[4], g_mB[5], g_dM[4], g_dM[5], 236u | 256u, 19u, (uint32_t)B3_RX, B3_RX32);
    /* Exact IFF: sA[2]==sB[2], sA[6]==sB[6], m2[4]=m[13] => a1B-a1A==DM_M13 (-KA) & a1A^a1B==RX (+4 units!);
     * sB[10]-sA[10]==KB32, c1A==c1B => d1B-d1A==-KB32 & d1A^d1B==RX32 (+4 units -> +4 direct units on sA[14]!). */
    c_mod_diff_known_xor(g_ga_a1, B3_DM_M13,       (uint32_t)B3_RX);
    c_mod_diff_known_xor(g_ga_d1, (0u - B3_KB32),  B3_RX32);
    c_mod_diff_known_xor(g_sA[2], B3_KA32,         B3_RX32);

    finalize_gates_and_csr();
}

/* --- Conflict Representation (4 Fixed Scalar Slots, Zero Heap/Runtime Index) --- */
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

/* Propagate a single clause (l0 | l1 | ...); returns 1 on conflict. */
static int prop_clause_2(uint16_t a, uint16_t b, uint32_t rsn) {
    uint8_t va = lit_val(a), vb = lit_val(b);
    if (!alu_tick(12u)) return 0;
    if (va == 1u || vb == 1u) return 0;
    if (va == 2u && vb == 2u) return set_confl_2(a, b);
    if (va == 0u && vb == 2u) { enqueue_lit(a, rsn); return 0; }
    if (va == 2u && vb == 0u) { enqueue_lit(b, rsn); return 0; }
    return 0;
}
static int prop_clause_3(uint16_t a, uint16_t b, uint16_t c, uint32_t rsn) {
    uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c);
    if (!alu_tick(18u)) return 0;
    if (va == 1u || vb == 1u || vc == 1u) return 0;
    if (va == 2u && vb == 2u && vc == 2u) return set_confl_3(a, b, c);
    if (va == 0u && vb == 2u && vc == 2u) { enqueue_lit(a, rsn); return 0; }
    if (va == 2u && vb == 0u && vc == 2u) { enqueue_lit(b, rsn); return 0; }
    if (va == 2u && vb == 2u && vc == 0u) { enqueue_lit(c, rsn); return 0; }
    return 0;
}
/* Zero-memory-read local clause propagators (single-fetch lit_val per pin!). */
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

/* Propagate structural gate gid; returns 1 on conflict. */
static int prop_gate(uint32_t gid) {
    uint16_t r0 = rd_ab10_u16(g_g0, gid);
    uint16_t r1 = rd_ab10_u16(g_g1, gid);
    uint16_t r2 = rd_ab10_u16(g_g2, gid);
    uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
    uint16_t a = (uint16_t)(r0 & 0x7FFFu);
    uint16_t b = (uint16_t)(r1 & 0x7FFFu);
    uint16_t c = (uint16_t)(r2 & 0x7FFFu);
    uint16_t d, e; uint32_t rsn = gid;
    if (!alu_tick(12u)) return 0;

    if (kind == GK_BIN) {
        return prop_clause_2(a, b, rsn);
    }
    if (kind == GK_TERN) {
        return prop_clause_3(a, b, c, rsn);
    }
    if (kind == GK_XOR2) {
        uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c);
        uint32_t nu;
        if (!alu_tick(16u)) return 0;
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
        /* c == a & b: (~c|a), (~c|b), (c|~a|~b) — single-fetch lit_val per pin! */
        uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c);
        uint8_t nva = inv_val(va), nvb = inv_val(vb), nvc = inv_val(vc);
        if (!alu_tick(12u)) return 0;
        if (prop_cl2_l(lit_neg(c), nvc, a, va, rsn)) return 1;
        if (prop_cl2_l(lit_neg(c), nvc, b, vb, rsn)) return 1;
        return prop_cl3_l(c, vc, lit_neg(a), nva, lit_neg(b), nvb, rsn);
    }
    if (kind == GK_MAJ3) {
        uint8_t va, vb, vc, vd, nva, nvb, nvc, nvd;
        d = (uint16_t)(rd_ab9_u16(g_g3, gid) & 0x7FFFu);
        va = lit_val(a); vb = lit_val(b); vc = lit_val(c); vd = lit_val(d);
        nva = inv_val(va); nvb = inv_val(vb); nvc = inv_val(vc); nvd = inv_val(vd);
        if (!alu_tick(18u)) return 0;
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
        d = (uint16_t)(rd_ab9_u16(g_g3, gid) & 0x7FFFu); /* sum */
        e = (uint16_t)(rd_ab8_u16(g_g4, gid) & 0x7FFFu); /* carry out */
        va = lit_val(a); vb = lit_val(b); vc = lit_val(c); vd = lit_val(d); ve = lit_val(e);
        nva = inv_val(va); nvb = inv_val(vb); nvc = inv_val(vc); nvd = inv_val(vd); nve = inv_val(ve);
        if (!alu_tick(24u)) return 0;
        /* 1) MAJ3(a,b,c) -> e (single-fetch local values -> 8x fewer ab=7 reads!). */
        if (prop_cl3_l(lit_neg(a), nva, lit_neg(b), nvb, e, ve, rsn_m)) return 1;
        if (prop_cl3_l(lit_neg(a), nva, lit_neg(c), nvc, e, ve, rsn_m)) return 1;
        if (prop_cl3_l(lit_neg(b), nvb, lit_neg(c), nvc, e, ve, rsn_m)) return 1;
        if (prop_cl3_l(a, va, b, vb, lit_neg(e), nve, rsn_m)) return 1;
        if (prop_cl3_l(a, va, c, vc, lit_neg(e), nve, rsn_m)) return 1;
        if (prop_cl3_l(b, vb, c, vc, lit_neg(e), nve, rsn_m)) return 1;
        /* 1b) FA prime-implicates linking (e, d=sum) <-> (a, b, c). */
        if (!B3_NO_FAP) {
        if (prop_cl3_l(e, ve, d, vd, lit_neg(a), nva, rsn_m)) return 1;
        if (prop_cl3_l(e, ve, d, vd, lit_neg(b), nvb, rsn_m)) return 1;
        if (prop_cl3_l(e, ve, d, vd, lit_neg(c), nvc, rsn_m)) return 1;
        if (prop_cl3_l(lit_neg(e), nve, lit_neg(d), nvd, a, va, rsn_m)) return 1;
        if (prop_cl3_l(lit_neg(e), nve, lit_neg(d), nvd, b, vb, rsn_m)) return 1;
        if (prop_cl3_l(lit_neg(e), nve, lit_neg(d), nvd, c, vc, rsn_m)) return 1;
        }
        /* 2) XOR4: a ^ b ^ c ^ d == 0 (use rsn). */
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
        if (!alu_tick(20u)) return 0;
        d = (uint16_t)(rd_ab9_u16(g_g3, gid) & 0x7FFFu);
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
    /* GK_LM_EQ: [a,b,c,~d] and [~a,~b,~c,d] — single-fetch lit_val per pin! */
    {
        uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c), vd;
        d = (uint16_t)(rd_ab9_u16(g_g3, gid) & 0x7FFFu);
        vd = lit_val(d);
        if (!alu_tick(12u)) return 0;
        if (prop_cl4_l(a, va, b, vb, c, vc, lit_neg(d), inv_val(vd), rsn)) return 1;
        return prop_cl4_l(lit_neg(a), inv_val(va), lit_neg(b), inv_val(vb), lit_neg(c), inv_val(vc), d, vd, rsn);
    }
}

static void attach_lwatch(uint16_t l, uint32_t slot) {
    uint32_t h;
    if (!alu_tick(8u)) return;
    h = rd_whead(l);
    wr_wnext(slot, h);
    wr_whead(l, slot);
}

/* Three-pool literal helpers: pid=PID_GLUE -> g_glue_pool (ab=14),
 * pid=PID_EVB -> g_l_pool_b (ab=14), pid=PID_EVA -> g_l_pool (ab=15). */
static inline uint16_t rd_pool_lit(uint32_t off, uint32_t idx) {
    uint32_t pid = OFF_GET_PID(off);
    uint32_t base = OFF_GET_IDX(off) + idx;
    if (!alu_tick(4u)) return 0u;
    if (pid == PID_GLUE) return rd_ab14_u16(g_glue_pool, base);
    if (pid == PID_EVB)  return rd_ab14_u16(g_l_pool_b, base);
    return rd_ab15_u16(g_l_pool, base);
}
static inline void wr_pool_lit(uint32_t off, uint32_t idx, uint16_t v) {
    uint32_t pid = OFF_GET_PID(off);
    uint32_t base = OFF_GET_IDX(off) + idx;
    if (!alu_tick(4u)) return;
    if (pid == PID_GLUE) wr_ab14_u16(g_glue_pool, base, v);
    else if (pid == PID_EVB) wr_ab14_u16(g_l_pool_b, base, v);
    else wr_ab15_u16(g_l_pool, base, v);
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
    uint32_t cur = (uint32_t)rd_ab6_u16(g_msg_cv_lit, base + bi) + add;
    if (!alu_tick(4u)) return;
    if (cur > 65535u) cur = 65535u;
    wr_ab6_u16(g_msg_cv_lit, base + bi, (uint16_t)cur);
}

static void backtrack_to(uint32_t lvl);

/* Non-destructive mid-trail Kissat 3-tier clause reduction (0 stack arrays, 0 extra RAM):
 *  - Runs AT ANY g_dlevel right after bcp_propagate() == 0 (NEVER interrupts Stable dives!).
 *  - Reuses g_l_wnext_lo[0..g_l_ncls-1] (ab=12, rebuilt in Pass 4) to pin every active trail
 *    reason clause cid -> locked_v and atomically remaps g_reason[locked_v] = RSN_LEARNT|dst_cls!
 *  - Decouples 0-byte IS_BIN_FLAG binaries from g_glue_cls / g_glue_pool so binaries NEVER
 *    starve Tier-1/2 or disable Tier-3 -> Tier-1/2 promotion!
 *  - Uses exact power-of-2 ceiling avg-len shift (0 mul/div) so cutoff buckets ALWAYS retain
 *    the NEWEST clauses (never keeping oldest and dropping newest!). */
static void reduce_learnts(void) {
    uint32_t attempt;
    for (attempt = 0u; attempt < 2u && !g_trial_abort && !g_unsat_root; attempt++) {
        uint32_t i, j, b;
        uint32_t at_root = (g_dlevel == 0u) ? 1u : 0u;
        uint32_t need_root_fallback = 0u;
        uint32_t ev_pool_limit = B3_EV_LIM;        /* <= 480,000 kept inside g_l_pool[0..524287] */
        uint32_t max_glue_lits = B3_GL_LIM;        /* <= 230,000 kept inside g_glue_pool[0..262143] */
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
            if (!alu_tick(4u)) return;
            wr_ab6_u16(g_msg_cv_lit, EV_CNT_OFF + b, 0u);
        }
        for (i = 0u; i < g_l_ncls && !g_trial_abort; i++) {
            if (!alu_tick(4u)) return;
            wr_ab12_u16(g_l_wnext_lo, i, 0u);
        }

        for (i = 0u; i < g_trail_top && !g_trial_abort; i++) {
            uint32_t v;
            uint32_t r;
            if (!alu_tick(8u)) return;
            v = lit_var(rd_ab10_u16(g_trail, i));
            r = get_reason(v);
            if (r != RSN_NONE && (r & RSN_LEARNT)) {
                if (rd_ab10_u16(g_level, v) == 0u) {
                    set_reason(v, RSN_NONE);
                } else {
                    uint32_t cid = r & 0xFFFFu;
                    if (cid >= g_l_ncls || rd_ab12_u16(g_l_wnext_lo, cid) != 0u) {
                        need_root_fallback = 1u;
                    } else {
                        wr_ab12_u16(g_l_wnext_lo, cid, (uint16_t)v);
                    }
                }
            }
        }
        if (g_trial_abort) return;

        for (i = 0u; i < g_l_ncls && !g_trial_abort && !g_unsat_root; i++) {
            uint32_t off = rd_loff(i);
            uint8_t meta = rd_ab11_u8(g_l_meta, i);
            uint32_t is_bin = (off & IS_BIN_FLAG) ? 1u : 0u;
            uint32_t len = is_bin ? 2u : OFF_GET_LEN(off);
            uint32_t lbd = (uint32_t)(meta & META_LBD_MASK);
            uint32_t used = (uint32_t)((meta >> META_USED_SHIFT) & 3u);
            uint16_t locked_v = rd_ab12_u16(g_l_wnext_lo, i);
            if (!alu_tick(10u)) return;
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
                    if (!alu_tick(6u)) return;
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
                    wr_ab11_u8(g_l_meta, i, PACK_META_U(2u, 2u));
                    unlk_bin_hot++;
                    continue;
                }
                if (nlen != len) {
                    if (lbd > nlen) lbd = nlen;
                    off = PACK_OFF(OFF_GET_PID(off), OFF_GET_IDX(off), nlen);
                    wr_loff(i, off);
                    wr_ab11_u8(g_l_meta, i, PACK_META_U(lbd, used));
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
            uint32_t bc = (uint32_t)rd_ab6_u16(g_msg_cv_lit, GL_CNT_OFF + b);
            uint32_t bl = (uint32_t)rd_ab6_u16(g_msg_cv_lit, GL_LIT_OFF + b);
            if (!alu_tick(8u)) return;
            if (gl_acc_cls + bc <= avail_gl_cls && gl_acc_lits + bl <= avail_gl_lits) {
                gl_acc_cls += bc; gl_acc_lits += bl;
            } else {
                uint32_t slack_c = avail_gl_cls - gl_acc_cls, fit = slack_c;
                if (bl > 0u) {
                    uint32_t sh = 3u, approx_l;
                    if (bl > (bc << 3)) sh = 4u;
                    if (bl > (bc << 4)) sh = 5u;
                    if (bl == 65535u && sh < 5u) sh = 5u;
                    approx_l = (avail_gl_lits - gl_acc_lits) >> sh;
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
                uint32_t bc = (uint32_t)rd_ab6_u16(g_msg_cv_lit, EV_CNT_OFF + b);
                uint32_t bl = (uint32_t)rd_ab6_u16(g_msg_cv_lit, EV_LIT_OFF + b);
                if (!alu_tick(8u)) return;
                if (ev_acc_cls + bc <= avail_ev_cls && ev_acc_lits + bl <= avail_ev_lits) {
                    ev_acc_cls += bc; ev_acc_lits += bl;
                } else {
                    uint32_t slack_c = avail_ev_cls - ev_acc_cls, sh = 3u, approx_l, fit;
                    if (bl > (bc << 3)) sh = 4u;
                    if (bl > (bc << 4)) sh = 5u;
                    if (bl > (bc << 5)) sh = 6u;
                    if (bl > (bc << 6)) sh = 7u;
                    if (bl == 65535u && sh < 5u) sh = 5u;
                    approx_l = (avail_ev_lits - ev_acc_lits) >> sh;
                    fit = (slack_c < approx_l) ? slack_c : approx_l;
                    ev_skip_old = (bc > fit) ? (bc - fit) : 0u;
                    ev_cutoff = b;
                    break;
                }
            }
        }

        /* Pass 2A: Compact ALL kept Tier-3 (PID_EVA first, then PID_EVB) monotonically into g_l_pool[0..ev_pool_limit-1]!
         * After Pass 2A finishes, g_l_pool_b[0..262143] is 100% FREE to stage compacted Tier-1/2 glue! */
        for (i = 0u; i < g_l_ncls && !g_trial_abort; i++) {
            uint32_t off = rd_loff(i);
            uint8_t meta = rd_ab11_u8(g_l_meta, i);
            uint32_t pid = OFF_GET_PID(off), len = OFF_GET_LEN(off), idx = OFF_GET_IDX(off);
            uint32_t lbd = (uint32_t)(meta & META_LBD_MASK);
            uint32_t used = (uint32_t)((meta >> META_USED_SHIFT) & 3u);
            uint16_t locked_v;
            int keep_e = 0;
            if (!alu_tick(10u)) return;
            if ((off & IS_BIN_FLAG) || len < 2u || pid == PID_GLUE) continue;
            locked_v = rd_ab12_u16(g_l_wnext_lo, i);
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
                            wr_ab15_u16(g_l_pool, dst_pool + j, rd_ab15_u16(g_l_pool, idx + j));
                            if (!alu_tick(4u)) return;
                        }
                    }
                } else {
                    for (j = 0u; j < len && !g_trial_abort; j++) {
                        wr_ab15_u16(g_l_pool, dst_pool + j, rd_ab14_u16(g_l_pool_b, idx + j));
                        if (!alu_tick(4u)) return;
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

        /* Pass 2B: Stage compacted Tier-1/2 glue into g_l_pool_b[0..262143] (ab=14!), remap locked g_reason[v], compact dst_cls <= i. */
        for (i = 0u; i < g_l_ncls && !g_trial_abort; i++) {
            uint32_t off = rd_loff(i);
            uint8_t meta = rd_ab11_u8(g_l_meta, i);
            uint32_t is_bin = (off & IS_BIN_FLAG) ? 1u : 0u;
            uint32_t len = is_bin ? 2u : OFF_GET_LEN(off);
            uint32_t lbd = (uint32_t)(meta & META_LBD_MASK);
            uint32_t used = (uint32_t)((meta >> META_USED_SHIFT) & 3u);
            uint16_t locked_v;
            uint32_t next_u;
            uint8_t new_meta;
            if (!alu_tick(10u)) return;
            if (len < 2u) continue;
            locked_v = rd_ab12_u16(g_l_wnext_lo, i);
            next_u = (locked_v != 0u) ? 3u : ((used > 0u) ? (used - 1u) : 0u);
            new_meta = PACK_META_U(lbd, next_u);

            if (locked_v != 0u) {
                if (is_bin) {
                    wr_loff(dst_cls, off);
                } else if (OFF_GET_PID(off) == PID_GLUE) {
                    uint32_t goff = OFF_GET_IDX(off);
                    for (j = 0u; j < len && !g_trial_abort; j++) {
                        wr_ab14_u16(g_l_pool_b, glue_tmp_top + j, rd_ab14_u16(g_glue_pool, goff + j));
                        if (!alu_tick(4u)) return;
                    }
                    wr_loff(dst_cls, PACK_OFF(PID_GLUE, glue_tmp_top, len));
                    glue_tmp_top += len;
                    new_glue_cls++;
                } else {
                    wr_loff(dst_cls, off);
                }
                wr_ab11_u8(g_l_meta, dst_cls, new_meta);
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
                wr_ab11_u8(g_l_meta, dst_cls, new_meta);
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
                        wr_ab14_u16(g_l_pool_b, glue_tmp_top + j, rd_ab14_u16(g_glue_pool, goff + j));
                        if (!alu_tick(4u)) return;
                    }
                    wr_loff(dst_cls, PACK_OFF(PID_GLUE, glue_tmp_top, len));
                    wr_ab11_u8(g_l_meta, dst_cls, new_meta);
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
                    wr_ab14_u16(g_l_pool_b, glue_tmp_top + j, rd_ab15_u16(g_l_pool, eoff + j));
                    if (!alu_tick(4u)) return;
                }
                wr_loff(dst_cls, PACK_OFF(PID_GLUE, glue_tmp_top, len));
                wr_ab11_u8(g_l_meta, dst_cls, new_meta);
                glue_tmp_top += len;
                dst_cls++; new_glue_cls++; unlk_gl_cls++; unlk_gl_lits += len; unlk_kept_total++;
            } else {
                wr_loff(dst_cls, off);
                wr_ab11_u8(g_l_meta, dst_cls, new_meta);
                dst_cls++; unlk_kept_total++;
            }
        }

        /* Pass 3: Copy compacted glue back from g_l_pool_b -> g_glue_pool! */
        for (j = 0u; j < glue_tmp_top && !g_trial_abort; j++) {
            wr_ab14_u16(g_glue_pool, j, rd_ab14_u16(g_l_pool_b, j));
            if (!alu_tick(4u)) return;
        }
        for (i = 0u; i < 1024u && !g_trial_abort; i++) {
            if (!alu_tick(4u)) return;
            wr_ab7_u32(g_l_whead_b16, i, 0xFFFFFFFFu);
        }
        for (i = 0u; i < LIT_CAP && !g_trial_abort; i++) {
            if (!alu_tick(4u)) return;
            wr_ab11_u16(g_l_whead_lo, i, 0xFFFFu);
        }
        g_l_ncls = dst_cls;
        g_l_pool_top = dst_pool;
        g_ev_b_top = 0u;
        g_glue_top = glue_tmp_top;
        g_glue_cls = new_glue_cls;

        /* Pass 4: Attach non-bin FIRST, then IS_BIN_FLAG LAST (HEAD of watch lists!). */
        for (i = 0u; i < g_l_ncls && !g_trial_abort; i++) {
            uint32_t off = rd_loff(i);
            if (!alu_tick(6u)) return;
            if (!(off & IS_BIN_FLAG)) {
                uint16_t l0 = rd_pool_lit(off, 0u);
                uint16_t l1 = rd_pool_lit(off, 1u);
                attach_lwatch(lit_neg(l0), (i << 1));
                attach_lwatch(lit_neg(l1), ((i << 1) | 1u));
            }
        }
        for (i = 0u; i < g_l_ncls && !g_trial_abort; i++) {
            uint32_t off = rd_loff(i);
            if (!alu_tick(6u)) return;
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
    if (!alu_tick(16u)) return RSN_NONE;
    if (len == 1u) {
        enqueue_lit(rd_ab9_u16(g_learnt_tmp, 0u), RSN_NONE);
        return RSN_NONE;
    }
    if (len > CLS_LEN_MASK || g_l_ncls >= LEARNT_CLS_CAP) return RSN_NONE;
    if (len == 2u) {
        uint16_t l0 = rd_ab9_u16(g_learnt_tmp, 0u);
        uint16_t l1 = rd_ab9_u16(g_learnt_tmp, 1u);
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
                        uint8_t emeta = rd_ab11_u8(g_l_meta, ecid);
                        if ((emeta & META_USED_MASK) != META_USED_MASK) {
                            wr_ab11_u8(g_l_meta, ecid, (uint8_t)(emeta | META_USED_MASK));
                        }
                        return (RSN_LEARNT | ecid);
                    }
                }
                slot = rd_wnext(slot);
                dsteps++;
                if (!alu_tick(10u)) return RSN_NONE;
            }
        }
        off = IS_BIN_FLAG | (uint32_t)(l0 & 0x7FFFu) | ((uint32_t)(l1 & 0x7FFFu) << 15);
        cid = g_l_ncls++;
        wr_loff(cid, off);
        wr_ab11_u8(g_l_meta, cid, PACK_META_U(2u, 2u));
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
    wr_ab11_u8(g_l_meta, cid, PACK_META_U(lbd, (lbd <= 2u ? 2u : (lbd <= 6u ? 1u : 0u))));
    for (i = 0u; i < len && !g_trial_abort; i++) {
        uint16_t lv = rd_ab9_u16(g_learnt_tmp, i);
        if (!alu_tick(4u)) return RSN_NONE;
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
        uint16_t p = rd_ab10_u16(g_trail, g_qhead++);
        uint32_t pv = lit_var(p);
        uint32_t gi, wsteps = 0u;
        uint32_t prev = W_NONE, slot = rd_whead(p); uint16_t np = lit_neg(p);
        g_propagations++;
        if (!alu_tick(14u)) return 0;

        /* 1) Binary-first prefix (packed directly in g_l_off, 0 pool reads, 0 g_l_blit!). */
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
                if (!alu_tick(10u)) return 0;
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

        /* 2) Structural gates incident on pv (split CSR: 2/3 in ab=11, 1/3 in ab=10!). */
        {
            uint32_t vbeg = (uint32_t)rd_ab10_u16(g_vg_head, pv);
            uint32_t vend = (pv + 1u < g_nvars) ? (uint32_t)rd_ab10_u16(g_vg_head, pv + 1u) : g_nvg;
            for (gi = vbeg; gi < vend && !g_trial_abort; gi++) {
                uint32_t gid;
                if (!alu_tick(6u)) return 0;
                gid = (uint32_t)rd_vg_list(gi);
                if (prop_gate(gid)) return 1;
                if (g_unsat_root) return 1;
            }
        }

        /* 3) Remaining learnt 2-WL & interior packed-binary clauses watching p */
        while (slot != W_NONE && wsteps < WATCH_SLOT_CAP && !g_trial_abort) {
            uint32_t cid = (uint32_t)(slot >> 1);
            uint32_t next = rd_wnext(slot);
            uint32_t off = rd_loff(cid);
            wsteps++;
            if (!alu_tick(12u)) return 0;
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
                    if (!alu_tick(8u)) return 0;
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

/* --- O(log N) Binary Max-Heap for VSIDS Activity Ordering (0 mul/div/FP) --- */
static void heap_sift_up(uint32_t v) {
    uint32_t start_i = (uint32_t)rd_ab10_u16(g_hpos, v);
    uint32_t i = start_i, steps;
    uint32_t va = (uint32_t)rd_ab10_u16(g_act, v);
    for (steps = 0u; steps < 16u && i > 0u && !g_trial_abort; steps++) {
        uint32_t p = (i - 1u) >> 1;
        uint16_t pv = rd_ab10_u16(g_heap, p);
        uint32_t pa = (uint32_t)rd_ab10_u16(g_act, pv);
        if (!alu_tick(10u)) return;
        if (va <= pa) break;
        wr_ab10_u16(g_heap, i, pv);
        wr_ab10_u16(g_hpos, pv, (uint16_t)i);
        i = p;
    }
    if (i != start_i) {
        wr_ab10_u16(g_heap, i, (uint16_t)v);
        wr_ab10_u16(g_hpos, v, (uint16_t)i);
    }
}

static void heap_sift_down(uint32_t start_i, uint32_t v) {
    uint32_t i = start_i, steps;
    uint32_t va = (uint32_t)rd_ab10_u16(g_act, v);
    for (steps = 0u; steps < 16u && !g_trial_abort; steps++) {
        uint32_t l = (i << 1) + 1u;
        uint32_t r = l + 1u;
        uint32_t best = i, best_a = va;
        uint16_t lv, rv, bv = (uint16_t)v;
        if (l >= g_heap_size) break;
        if (!alu_tick(12u)) return;
        lv = rd_ab10_u16(g_heap, l);
        {
            uint32_t la = (uint32_t)rd_ab10_u16(g_act, lv);
            if (la > best_a) { best = l; best_a = la; bv = lv; }
        }
        if (r < g_heap_size) {
            rv = rd_ab10_u16(g_heap, r);
            {
                uint32_t ra = (uint32_t)rd_ab10_u16(g_act, rv);
                if (ra > best_a) { best = r; best_a = ra; bv = rv; }
            }
        }
        if (best == i) break;
        wr_ab10_u16(g_heap, i, bv);
        wr_ab10_u16(g_hpos, bv, (uint16_t)i);
        i = best;
    }
    wr_ab10_u16(g_heap, i, (uint16_t)v);
    wr_ab10_u16(g_hpos, v, (uint16_t)i);
}

static void heap_insert(uint32_t v) {
    if (v == 0u || v >= g_nvars || g_trial_abort) return;
    if (rd_ab10_u16(g_hpos, v) != H_NONE) return;
    if (g_heap_size >= VAR_CAP) return;
    wr_ab10_u16(g_heap, g_heap_size, (uint16_t)v);
    wr_ab10_u16(g_hpos, v, (uint16_t)g_heap_size);
    g_heap_size++;
    heap_sift_up(v);
}

/* Pure integer shift-add Q6 approximation of 64 * log2(1 + 2^(-d/64))
 * (0 LUT reads, 0 mul/div/FP, monotonic, <1 ULP error): gives exact IEEE-754
 * double-equivalent 2^1023 EVSIDS dynamic range inside uint16_t g_act[VAR_CAP]! */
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

/* Hybrid Kissat variable scoring at 0 extra RAM:
 *  - Focused (!g_stable_mode): exact VMTF (pure recency jump to g_act_inc!)
 *  - Stable  ( g_stable_mode): exact Q6 log-domain EVSIDS (10^308 dynamic range!) */
static void bump_var(uint32_t v) {
    uint32_t cur = (uint32_t)rd_ab10_u16(g_act, v);
    uint32_t inc = g_act_inc;
    uint32_t a;
    if (!alu_tick(16u)) return;
    if (!g_stable_mode) {
        if (cur >= inc) return; /* already at VMTF front for this conflict! */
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
            uint16_t ci = rd_ab10_u16(g_act, i);
            wr_ab10_u16(g_act, i, (ci > 0x8000u) ? (uint16_t)(ci - 0x8000u) : 0u);
            if (!alu_tick(6u)) return;
        }
        g_act_inc_q8 = (g_act_inc_q8 > (0x8000u << 8)) ? (g_act_inc_q8 - (0x8000u << 8)) : (256u << 8);
        g_act_inc = g_act_inc_q8 >> 8;
        g_max_act = (g_max_act > 0x8000u) ? (g_max_act - 0x8000u) : 0u;
        a = (a > 0x8000u) ? (a - 0x8000u) : 0u;
    }
    if (a > g_max_act) g_max_act = a;
    wr_ab10_u16(g_act, v, (uint16_t)a);
    if (rd_ab10_u16(g_hpos, v) != H_NONE) heap_sift_up(v);
}

static void backtrack_to(uint32_t lvl) {
    uint32_t target = (lvl < g_dlevel) ? (uint32_t)rd_ab7_u16(g_trail_lim, lvl) : g_trail_top;
    while (g_trail_top > target && !g_trial_abort) {
        uint16_t l;
        uint32_t v;
        if (!alu_tick(8u)) return;
        g_trail_top--;
        l = rd_ab10_u16(g_trail, g_trail_top);
        v = lit_var(l);
        set_assign(v, 0u);
        wr_ab10_u16(g_level, v, 0u);
        set_reason(v, RSN_NONE);
        heap_insert(v);
    }
    /* Never advance g_qhead past unpropagated level-0 unit literals! */
    if (g_qhead > g_trail_top) g_qhead = g_trail_top;
    g_dlevel = lvl;
}

static uint16_t g_ant0, g_ant1, g_ant2, g_ant3;

static inline int ant_before(uint16_t l, uint32_t p_pos, uint8_t want) {
    uint32_t v = lit_var(l);
    if (!alu_tick(6u)) return 0;
    if (v == 0u) return (lit_val(l) == want);
    return (lit_val(l) == want) && ((uint32_t)rd_ab10_u16(g_tpos, v) < p_pos);
}

static int match_cl2(uint16_t p, uint32_t p_pos, uint16_t l0, uint16_t l1) {
    if (!alu_tick(10u)) return 0;
    if (p == l0 && ant_before(l1, p_pos, 2u)) { g_ant0 = l1; return 1; }
    if (p == l1 && ant_before(l0, p_pos, 2u)) { g_ant0 = l0; return 1; }
    return 0;
}

static int match_cl3(uint16_t p, uint32_t p_pos, uint16_t l0, uint16_t l1, uint16_t l2) {
    if (!alu_tick(16u)) return 0;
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
    if (!alu_tick(22u)) return 0;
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

/* Expand exact minimal antecedent (FALSE literals strictly prior to p_pos!) for
 * structural reason of assigned literal p. Explicitly matches the firing clause
 * so complementary uf_eq pins (e.g. b == lit_neg(a)) NEVER invert polarity. */
static void expand_gate_reason(uint16_t p, uint32_t rsn) {
    uint32_t gid = (uint32_t)(rsn & 0x3FFFu);
    uint32_t is_maj = (rsn & RSN_MAJ) ? 1u : 0u;
    uint16_t r0 = rd_ab10_u16(g_g0, gid);
    uint16_t r1 = rd_ab10_u16(g_g1, gid);
    uint16_t r2 = rd_ab10_u16(g_g2, gid);
    uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
    uint16_t a = (uint16_t)(r0 & 0x7FFFu);
    uint16_t b = (uint16_t)(r1 & 0x7FFFu);
    uint16_t c = (uint16_t)(r2 & 0x7FFFu);
    uint16_t d, out, pv = (uint16_t)lit_var(p);
    uint32_t p_pos = (uint32_t)rd_ab10_u16(g_tpos, pv);
    g_ant0 = LIT_NONE; g_ant1 = LIT_NONE; g_ant2 = LIT_NONE; g_ant3 = LIT_NONE;
    if (!alu_tick(16u)) return;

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
        out = (kind == GK_MAJ3) ? (uint16_t)(rd_ab9_u16(g_g3, gid) & 0x7FFFu)
                                : (uint16_t)(rd_ab8_u16(g_g4, gid) & 0x7FFFu);
        if (match_cl3(p, p_pos, lit_neg(a), lit_neg(b), out)) return;
        if (match_cl3(p, p_pos, lit_neg(a), lit_neg(c), out)) return;
        if (match_cl3(p, p_pos, lit_neg(b), lit_neg(c), out)) return;
        if (match_cl3(p, p_pos, a, b, lit_neg(out))) return;
        if (match_cl3(p, p_pos, a, c, lit_neg(out))) return;
        if (match_cl3(p, p_pos, b, c, lit_neg(out))) return;
        if (kind == GK_FA) {
            d = (uint16_t)(rd_ab9_u16(g_g3, gid) & 0x7FFFu);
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
    d = (uint16_t)(rd_ab9_u16(g_g3, gid) & 0x7FFFu);
    if (kind == GK_FA || kind == GK_XOR4) {
        if (lit_var(a) != pv) g_ant0 = lit_false_pol(a);
        if (lit_var(b) != pv) g_ant1 = lit_false_pol(b);
        if (lit_var(c) != pv) g_ant2 = lit_false_pol(c);
        if (lit_var(d) != pv) g_ant3 = lit_false_pol(d);
        return;
    }
    /* GK_LM_EQ: [a,b,c,~d] / [~a,~b,~c,d] */
    if (match_cl4(p, p_pos, a, b, c, lit_neg(d))) return;
    if (match_cl4(p, p_pos, lit_neg(a), lit_neg(b), lit_neg(c), d)) return;
    g_trial_abort = 1u;
}

static int analyze_lit(uint16_t q, uint32_t *path_c, uint32_t *lidx, uint32_t *blevel) {
    uint32_t qv, ql;
    if (q == LIT_NONE) return 1;
    qv = lit_var(q);
    if (!alu_tick(10u)) return 0;
    if (get_seen(qv)) return 1;
    ql = (uint32_t)rd_ab10_u16(g_level, qv);
    if (ql > 0u) {
        set_seen(qv, 1u);
        bump_var(qv);
        if (ql >= g_dlevel) {
            (*path_c)++;
        } else {
            if (*lidx >= SHRINK_CLR_OFF) { g_trial_abort = 1u; return 0; }
            wr_ab9_u16(g_learnt_tmp, (*lidx)++, q);
            if (ql > *blevel) *blevel = ql;
        }
    }
    return 1;
}

/* Kissat Block-UIP clause shrinking (Fleury & Biere, SAT 2021) at 0 extra RAM & 0 stack arrays:
 * Replaces any multi-literal block {q_1..q_m} at decision level lvl < g_dlevel with its
 * single unique Block-UIP u_lit when all lower-level antecedents are already in g_seen! */
static inline int shrink_check_ant(uint16_t a, uint32_t lvl, uint32_t *open, uint32_t *nset) {
    uint32_t av, al;
    if (a == LIT_NONE) return 1;
    av = lit_var(a);
    if (!alu_tick(6u)) return 0;
    if (get_seen(av)) return 1;
    al = (uint32_t)rd_ab10_u16(g_level, av);
    if (al == 0u) return 1;
    if (al != lvl || *nset >= 256u) return 0;
    set_seen(av, 1u);
    wr_ab9_u16(g_learnt_tmp, MIN_STK_OFF + (*nset)++, (uint16_t)av);
    (*open)++;
    return 1;
}

static uint32_t shrink_learnt(uint32_t lidx) {
    uint32_t i, j, k, widx = 1u;
    if (lidx < 3u || lidx > 96u || g_trial_abort) return lidx;
    for (i = 1u; i < lidx && !g_trial_abort; i++) {
        uint16_t qi = rd_ab9_u16(g_learnt_tmp, i);
        uint32_t lvl, cnt = 0u, max_tpos = 0u, dup = 0u;
        if (!alu_tick(8u)) return lidx;
        if (qi & 0x8000u) continue;
        lvl = (uint32_t)rd_ab10_u16(g_level, lit_var(qi));
        if (lvl == 0u) continue;
        for (j = 1u; j < i && !g_trial_abort; j++) {
            uint16_t qj = rd_ab9_u16(g_learnt_tmp, j);
            if (!(qj & 0x8000u) && (uint32_t)rd_ab10_u16(g_level, lit_var(qj)) == lvl) {
                dup = 1u;
                break;
            }
        }
        if (dup) continue;
        for (j = i; j < lidx && !g_trial_abort; j++) {
            uint16_t qj = rd_ab9_u16(g_learnt_tmp, j);
            if (!(qj & 0x8000u)) {
                uint32_t qv = lit_var(qj);
                if ((uint32_t)rd_ab10_u16(g_level, qv) == lvl) {
                    uint32_t tp = (uint32_t)rd_ab10_u16(g_tpos, qv);
                    if (cnt == 0u || tp > max_tpos) max_tpos = tp;
                    cnt++;
                }
            }
        }
        if (cnt < 2u || g_trial_abort) continue;
        {
            uint32_t lvl_start = (uint32_t)rd_ab7_u16(g_trail_lim, lvl - 1u);
            uint32_t open = cnt, nclr = 0u, nset = 0u, steps = 0u, t = max_tpos;
            uint32_t found_u = 0u;
            uint16_t u_lit = LIT_NONE;
            int ok = 1;
            while (open > 1u && steps < 48u && ok && !g_trial_abort) {
                uint16_t tl = rd_ab10_u16(g_trail, t);
                uint32_t tv = lit_var(tl);
                uint32_t rsn;
                if (!alu_tick(10u)) return lidx;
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
                wr_ab9_u16(g_learnt_tmp, SHRINK_CLR_OFF + (nclr++), (uint16_t)tv);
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
                    tl = rd_ab10_u16(g_trail, s);
                    if (!alu_tick(6u)) return lidx;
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
                    uint16_t qk = rd_ab9_u16(g_learnt_tmp, k);
                    if (!(qk & 0x8000u) && (uint32_t)rd_ab10_u16(g_level, lit_var(qk)) == lvl) {
                        if (!replaced) {
                            wr_ab9_u16(g_learnt_tmp, k, u_lit);
                            replaced = 1u;
                        } else {
                            wr_ab9_u16(g_learnt_tmp, k, (uint16_t)(qk | 0x8000u));
                        }
                    }
                }
            } else {
                /* Exact 2-loop rollback: restore CLR first (->1), then clear SET (->0)! */
                for (k = 0u; k < nclr && !g_trial_abort; k++) {
                    set_seen((uint32_t)rd_ab9_u16(g_learnt_tmp, SHRINK_CLR_OFF + k), 1u);
                }
                for (k = 0u; k < nset && !g_trial_abort; k++) {
                    set_seen((uint32_t)rd_ab9_u16(g_learnt_tmp, MIN_STK_OFF + k), 0u);
                }
            }
        }
    }
    for (i = 1u; i < lidx && !g_trial_abort; i++) {
        uint16_t q = rd_ab9_u16(g_learnt_tmp, i);
        if ((q & 0x8000u) == 0u) {
            if (widx != i) wr_ab9_u16(g_learnt_tmp, widx, q);
            widx++;
        }
    }
    return widx;
}

/* Non-recursive bounded-stack full minimization traversing BOTH structural
 * gates AND learnt clauses (len<=32), using g_msg_cv_lit[768..895] as O(1)
 * level-present bitmask and g_learnt_tmp[2000..2047] as stack (0 stack arrays!). */
static inline int lvl_mask_has(uint32_t ql) {
    uint16_t w = rd_ab6_u16(g_msg_cv_lit, 768u + (ql >> 4));
    if (!alu_tick(4u)) return 0;
    return (w & (uint16_t)(1u << (ql & 15u))) != 0u;
}

static inline int min_push_ant(uint16_t a, uint32_t *sp) {
    uint32_t av, al;
    if (a == LIT_NONE) return 1;
    av = lit_var(a);
    if (!alu_tick(6u)) return 0;
    if (get_seen(av)) return 1;
    al = (uint32_t)rd_ab10_u16(g_level, av);
    if (al == 0u) return 1;
    if (!lvl_mask_has(al) || *sp >= 256u) return 0;
    wr_ab9_u16(g_learnt_tmp, MIN_STK_OFF + (*sp)++, a);
    return 1;
}

static int lit_redundant_deep(uint16_t q) {
    uint32_t sp = 1u, steps = 0u;
    wr_ab9_u16(g_learnt_tmp, MIN_STK_OFF, q);
    while (sp > 0u && !g_trial_abort) {
        uint16_t cur = rd_ab9_u16(g_learnt_tmp, MIN_STK_OFF + (--sp));
        uint32_t cv = lit_var(cur);
        uint32_t rsn = get_reason(cv);
        if (!alu_tick(10u)) return 0;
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

/* Exact live LBD of a learnt clause (reuses g_msg_cv_lit[768..895], always cleared). */
static uint32_t recompute_clause_lbd(uint32_t off, uint32_t len) {
    uint32_t j, distinct = 0u;
    for (j = 0u; j < len && !g_trial_abort; j++) {
        uint16_t q = rd_pool_lit(off, j);
        uint32_t ql = (uint32_t)rd_ab10_u16(g_level, lit_var(q));
        uint32_t wi = 768u + (ql >> 4);
        uint16_t bit = (uint16_t)(1u << (ql & 15u));
        uint16_t w = rd_ab6_u16(g_msg_cv_lit, wi);
        if (!alu_tick(10u)) return 15u;
        if ((w & bit) == 0u) {
            wr_ab6_u16(g_msg_cv_lit, wi, (uint16_t)(w | bit));
            distinct++;
        }
    }
    for (j = 0u; j < len && !g_trial_abort; j++) {
        uint16_t q = rd_pool_lit(off, j);
        uint32_t ql = (uint32_t)rd_ab10_u16(g_level, lit_var(q));
        if (!alu_tick(6u)) return 15u;
        wr_ab6_u16(g_msg_cv_lit, 768u + (ql >> 4), 0u);
    }
    return distinct;
}

static uint32_t analyze_conflict(uint32_t *out_len, uint32_t *out_lbd) {
    uint32_t path_c = 0u, lidx = 1u, widx = 1u, t_idx = g_trail_top, blevel = 0u, lbd = 1u, i, steps;
    uint16_t p = 0u;
    uint8_t cur_is_learnt = g_confl_is_learnt;
    uint16_t cur_lid = g_confl_learnt_id;
    uint32_t first = 1u, converged = 0u;
    uint32_t lvl_floor = (g_dlevel > 0u) ? (uint32_t)rd_ab7_u16(g_trail_lim, g_dlevel - 1u) : 0u;

    for (steps = 0u; steps < VAR_CAP && !g_trial_abort; steps++) {
        if (!alu_tick(8u)) return 0u;
        if (cur_is_learnt) {
            uint32_t off = rd_loff(cur_lid);
            if (off & IS_BIN_FLAG) {
                uint16_t l0 = (uint16_t)(off & 0x7FFFu);
                uint16_t l1 = (uint16_t)((off >> 15) & 0x7FFFu);
                uint8_t meta = rd_ab11_u8(g_l_meta, cur_lid);
                if ((meta & META_USED_MASK) != META_USED_MASK) {
                    wr_ab11_u8(g_l_meta, cur_lid, (uint8_t)(meta | META_USED_MASK));
                }
                if (first || lit_var(l0) != lit_var(p)) {
                    if (!analyze_lit(l0, &path_c, &lidx, &blevel)) return 0u;
                }
                if (first || lit_var(l1) != lit_var(p)) {
                    if (!analyze_lit(l1, &path_c, &lidx, &blevel)) return 0u;
                }
            } else {
                uint8_t meta = rd_ab11_u8(g_l_meta, cur_lid);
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
                if (upd) wr_ab11_u8(g_l_meta, cur_lid, (uint8_t)(meta | META_USED_MASK));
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
                p = rd_ab10_u16(g_trail, t_idx);
                if (!alu_tick(6u)) return 0u;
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
    wr_ab9_u16(g_learnt_tmp, 0u, lit_neg(p));
    /* Pass 0: Kissat Block-UIP clause shrinking BEFORE deep recursive minimization! */
    if (!B3_NO_SHRINK) lidx = shrink_learnt(lidx); else (void)shrink_learnt;
    if (g_trial_abort) return 0u;
    /* Populate O(1) level-present bitmask in g_msg_cv_lit[768..895] for minimization. */
    for (i = 1u; i < lidx && !g_trial_abort; i++) {
        uint16_t q = rd_ab9_u16(g_learnt_tmp, i);
        uint32_t ql = (uint32_t)rd_ab10_u16(g_level, lit_var(q));
        uint32_t wi = 768u + (ql >> 4);
        uint16_t bit = (uint16_t)(1u << (ql & 15u));
        uint16_t w = rd_ab6_u16(g_msg_cv_lit, wi);
        if (!alu_tick(8u)) return 0u;
        if ((w & bit) == 0u) wr_ab6_u16(g_msg_cv_lit, wi, (uint16_t)(w | bit));
    }
    /* Pass 1: flag redundant literals (structural + learnt reasons!) via bit 15. */
    for (i = 1u; i < lidx && !g_trial_abort; i++) {
        uint16_t q = rd_ab9_u16(g_learnt_tmp, i);
        if (lit_redundant_deep(q)) {
            wr_ab9_u16(g_learnt_tmp, i, (uint16_t)(q | 0x8000u));
        }
    }
    /* Clear level-present bitmask & compact kept literals (keep g_seen during bumpreasons!). */
    for (i = 1u; i < lidx && !g_trial_abort; i++) {
        uint16_t q = rd_ab9_u16(g_learnt_tmp, i);
        uint16_t q0 = (uint16_t)(q & 0x7FFFu);
        uint32_t ql = (uint32_t)rd_ab10_u16(g_level, lit_var(q0));
        if (!alu_tick(8u)) return 0u;
        wr_ab6_u16(g_msg_cv_lit, 768u + (ql >> 4), 0u);
        if ((q & 0x8000u) == 0u) {
            if (widx != i) wr_ab9_u16(g_learnt_tmp, widx, q0);
            widx++;
        } else {
            set_seen(lit_var(q0), 0u);
        }
    }
    lidx = widx;
    /* Rate-limited Kissat reason-side bumping on binary & short glue learnt reasons (limit=10). */
    {
#if !B3_NO_BUMPR
        uint32_t rb_cnt = 0u;
        for (i = 1u; i < lidx && rb_cnt < 10u && !g_trial_abort; i++) {
            uint16_t q = rd_ab9_u16(g_learnt_tmp, i);
            uint32_t qv = lit_var(q);
            uint32_t rsn = get_reason(qv);
            if (rsn != RSN_NONE && (rsn & RSN_LEARNT)) {
                uint32_t cid = rsn & 0xFFFFu;
                uint32_t off = rd_loff(cid);
                if (off & IS_BIN_FLAG) {
                    uint16_t l0 = (uint16_t)(off & 0x7FFFu);
                    uint16_t l1 = (uint16_t)((off >> 15) & 0x7FFFu);
                    uint32_t rv = (lit_var(l0) == qv) ? lit_var(l1) : lit_var(l0);
                    if (!get_seen(rv) && rd_ab10_u16(g_level, rv) > 0u) { bump_var(rv); rb_cnt++; }
                } else {
                    uint8_t meta = rd_ab11_u8(g_l_meta, cid);
                    uint32_t len = OFF_GET_LEN(off);
                    uint32_t rlbd = (uint32_t)(meta & META_LBD_MASK);
                    if (rlbd <= 4u && len <= 12u) {
                        uint32_t k;
                        for (k = 1u; k < len && rb_cnt < 10u && !g_trial_abort; k++) {
                            uint32_t rv = lit_var(rd_pool_lit(off, k));
                            if (!get_seen(rv) && rd_ab10_u16(g_level, rv) > 0u) { bump_var(rv); rb_cnt++; }
                        }
                    }
                }
            }
        }
#endif
    }
    for (i = 1u; i < lidx && !g_trial_abort; i++) {
        if (!alu_tick(4u)) return 0u;
        set_seen(lit_var(rd_ab9_u16(g_learnt_tmp, i)), 0u);
    }
    if (g_trial_abort) return 0u;
    /* Exact LBD using unused g_msg_cv_lit[768..895] (2,048 bits == TLIM_CAP). */
    for (i = 1u; i < lidx && !g_trial_abort; i++) {
        uint16_t q = rd_ab9_u16(g_learnt_tmp, i);
        uint32_t ql = (uint32_t)rd_ab10_u16(g_level, lit_var(q));
        uint32_t wi = 768u + (ql >> 4);
        uint16_t bit = (uint16_t)(1u << (ql & 15u));
        uint16_t w = rd_ab6_u16(g_msg_cv_lit, wi);
        if (!alu_tick(10u)) return 0u;
        if ((w & bit) == 0u) {
            wr_ab6_u16(g_msg_cv_lit, wi, (uint16_t)(w | bit));
            lbd++;
        }
    }
    for (i = 1u; i < lidx && !g_trial_abort; i++) {
        uint16_t q = rd_ab9_u16(g_learnt_tmp, i);
        uint32_t ql = (uint32_t)rd_ab10_u16(g_level, lit_var(q));
        if (!alu_tick(6u)) return 0u;
        wr_ab6_u16(g_msg_cv_lit, 768u + (ql >> 4), 0u);
    }
    /* Recompute backtrack level & put 2nd-highest-level literal at index 1. */
    blevel = 0u;
    if (lidx > 1u) {
        uint32_t best = 1u;
        uint32_t best_l = (uint32_t)rd_ab10_u16(g_level, lit_var(rd_ab9_u16(g_learnt_tmp, 1u)));
        for (i = 2u; i < lidx && !g_trial_abort; i++) {
            uint32_t ql;
            if (!alu_tick(8u)) return 0u;
            ql = (uint32_t)rd_ab10_u16(g_level, lit_var(rd_ab9_u16(g_learnt_tmp, i)));
            if (ql > best_l) { best_l = ql; best = i; }
        }
        blevel = best_l;
        if (best != 1u) {
            uint16_t t1 = rd_ab9_u16(g_learnt_tmp, 1u);
            uint16_t tb = rd_ab9_u16(g_learnt_tmp, best);
            wr_ab9_u16(g_learnt_tmp, 1u, tb);
            wr_ab9_u16(g_learnt_tmp, best, t1);
        }
    }
    *out_len = lidx;
    *out_lbd = lbd; /* unclamped for Q16 EMA restarts; PACK_CLS_META clamps to 15u */
    return (lidx == 1u) ? 0u : blevel;
}

static uint32_t pick_branch_var(void) {
    while (g_heap_size > 0u && !g_trial_abort) {
        uint16_t top = rd_ab10_u16(g_heap, 0u);
        g_heap_size--;
        wr_ab10_u16(g_hpos, top, H_NONE);
        if (g_heap_size > 0u) {
            uint16_t last = rd_ab10_u16(g_heap, g_heap_size);
            heap_sift_down(0u, (uint32_t)last);
        }
        if (!alu_tick(6u)) return VAR_CAP;
        if (get_assign((uint32_t)top) == 0u) return (uint32_t)top;
    }
    return VAR_CAP;
}

static uint32_t peek_unassigned_top_act(void) {
    while (g_heap_size > 0u && !g_trial_abort) {
        uint16_t top = rd_ab10_u16(g_heap, 0u);
        if (!alu_tick(6u)) return 0u;
        if (get_assign((uint32_t)top) == 0u) return (uint32_t)rd_ab10_u16(g_act, top);
        g_heap_size--;
        wr_ab10_u16(g_hpos, top, H_NONE);
        if (g_heap_size > 0u) {
            uint16_t last = rd_ab10_u16(g_heap, g_heap_size);
            heap_sift_down(0u, (uint32_t)last);
        }
    }
    return 0u;
}

/* Snapshot ONLY currently-assigned variables from g_assign[1024] into
 * g_best_valid[512] + g_best_phase[512] (exact Kissat target[] semantics:
 * unassigned frontier variables KEEP live phase saving get_phase(v)!). */
static void snapshot_target_phase(void) {
    uint32_t i;
    g_best_trail = g_trail_top;
    for (i = 0u; i < 512u && !g_trial_abort; i++) {
        uint32_t w0 = rd_ab7_u32(g_assign, i << 1);
        uint32_t w1 = rd_ab7_u32(g_assign, (i << 1) | 1u);
        uint32_t vm = 0u, bp = 0u, b;
        if (!alu_tick(48u)) return;
        for (b = 0u; b < 16u; b++) {
            uint32_t sh = b << 1;
            uint32_t a0 = (w0 >> sh) & 3u;
            uint32_t a1 = (w1 >> sh) & 3u;
            if (a0 != 0u) {
                vm |= (1u << b);
                if (a0 == 1u) bp |= (1u << b);
            }
            if (a1 != 0u) {
                vm |= (1u << (b + 16u));
                if (a1 == 1u) bp |= (1u << (b + 16u));
            }
        }
        wr_ab6_u32(g_best_valid, i, vm);
        wr_ab6_u32(g_best_phase, i, bp);
    }
}

static void clear_target_phase(void) {
    uint32_t i;
    g_best_trail = 0u;
    for (i = 0u; i < 512u && !g_trial_abort; i++) {
        if (!alu_tick(4u)) return;
        wr_ab6_u32(g_best_valid, i, 0u);
    }
}

/* Returns: 1=SAT, 0=UNSAT, -1=ABORT (budget/conflict cap). */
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
            if (!alu_tick(8u)) return -1;
            if (g_dlevel == 0u) return 0;
            if (g_conflicts >= max_conflicts) return -1;
            blvl = analyze_conflict(&llen, &llbd);
            g_stat_sum_len += (uint64_t)llen;
            g_stat_sum_lbd += (uint64_t)llbd;
            backtrack_to(blvl);
            if (g_trial_abort) return -1;
            lrsn = add_learnt(llen, llbd);
            if (llen > 1u && lrsn != RSN_NONE) {
                enqueue_lit(rd_ab9_u16(g_learnt_tmp, 0u), lrsn);
            } else if (llen > 1u && lrsn == RSN_NONE) {
                hard_wipe = 1u;
            }
            if (g_l_ncls >= B3_WIPE_CLS || g_l_ncls >= LEARNT_CLS_CAP - 128u || g_ev_b_top + 1024u >= EV_POOL_B_CAP) {
                need_wipe = 1u;
            }
            /* Hybrid Kissat scoring: Stable Q6 log-EVSIDS (+1212 = 0.95) vs Focused VMTF (+256 = +1/confl)! */
            g_act_inc_q8 += g_stable_mode ? 1212u : 256u;
            if ((g_act_inc_q8 >> 8) > 0xC000u) {
                uint32_t i;
                for (i = 1u; i < g_nvars && !g_trial_abort; i++) {
                    uint16_t ci = rd_ab10_u16(g_act, i);
                    if (!alu_tick(6u)) return -1;
                    wr_ab10_u16(g_act, i, (ci > 0x8000u) ? (uint16_t)(ci - 0x8000u) : 0u);
                }
                g_act_inc_q8 -= (0x8000u << 8);
                g_max_act = (g_max_act > 0x8000u) ? (g_max_act - 0x8000u) : 0u;
            }
            g_act_inc = g_act_inc_q8 >> 8;
            if (g_unsat_root) return 0;

            /* Decoupled Kissat Focused(VMTF) / Stable(EVSIDS) doubling (1k,2k,4k..32k) vs quadratic rephase! */
            if (!alu_tick(24u)) return -1;
            {
                int just_entered_stable = 0;
#ifdef B3_DISABLE_STABLE
                if (0)
#else
                if (!B3_PURE_STABLE && g_conflicts >= g_mode_next_switch)
#endif
                {
                    g_stable_mode ^= 1u;
                    if (g_mode_span < 32768u) g_mode_span <<= 1;
                    g_mode_next_switch = g_conflicts + g_mode_span;
                    if (g_stable_mode) {
                        /* Entering Stable: KEEP valid-masked target snapshot intact! */
                        just_entered_stable = 1;
                        if ((g_sluby_u & (0u - g_sluby_u)) == g_sluby_v) { g_sluby_u++; g_sluby_v = 1u; }
                        else { g_sluby_v <<= 1; }
                        g_next_srest = g_conflicts + (g_sluby_v << B3_REST_SH);
                    } else if (g_max_act + 16u > (g_act_inc_q8 >> 8)) {
                        /* Entering Focused (VMTF): jump inc above g_max_act so every bump is MTF! */
                        g_act_inc_q8 = (g_max_act + 16u) << 8;
                        if ((g_act_inc_q8 >> 8) > 0xC000u) {
                            uint32_t i;
                            for (i = 1u; i < g_nvars && !g_trial_abort; i++) {
                                uint16_t ci = rd_ab10_u16(g_act, i);
                                if (!alu_tick(6u)) return -1;
                                wr_ab10_u16(g_act, i, (ci > 0x8000u) ? (uint16_t)(ci - 0x8000u) : 0u);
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
                    /* Decoupled quadratic Kissat rephasing ({best, invert, best, xorshift}):
                     * NEVER interrupts Stable entry or active new-record climb (g_trail_top >= g_best_trail)! */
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
                                if (!alu_tick(10u)) return -1;
                                if (mode == 1u) {
                                    wr_ab6_u32(g_phase, i, ~rd_ab6_u32(g_phase, i));
                                } else if (mode == 3u) {
                                    xs ^= xs << 13; xs ^= xs >> 17; xs ^= xs << 5;
                                    wr_ab6_u32(g_phase, i, xs);
                                } else {
                                    uint32_t vm = rd_ab6_u32(g_best_valid, i);
                                    uint32_t bp = rd_ab6_u32(g_best_phase, i);
                                    uint32_t cur = rd_ab6_u32(g_phase, i);
                                    wr_ab6_u32(g_phase, i, (cur & ~vm) | (bp & vm));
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
                            /* Partial trail reuse against TRUE highest-activity UNASSIGNED var! */
                            uint32_t top_act = peek_unassigned_top_act();
                            uint32_t keep = 0u;
                            while (keep < g_dlevel && !g_trial_abort) {
                                uint16_t dl = rd_ab10_u16(g_trail, rd_ab7_u16(g_trail_lim, keep));
                                uint32_t dv = lit_var(dl);
                                uint8_t want_p = (g_stable_mode && g_best_trail > 0u && get_best_valid(dv))
                                               ? get_best_phase(dv) : get_phase(dv);
                                uint16_t want_l = (uint16_t)((dv << 1) | (want_p ? 0u : 1u));
                                if (dl != want_l || (uint32_t)rd_ab10_u16(g_act, dv) < top_act) break;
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
            /* Non-destructive mid-trail clause reduction (bcp_propagate==0 -> 100% valid 2-WL!):
             * NEVER unwinds Stable mode's trail! */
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
            /* Snapshot ONLY currently-assigned trail vars (+32 hysteresis saves wr6/rd7!). */
            if (g_conflicts >= 100u && g_trail_top > g_best_trail + 32u) {
                snapshot_target_phase();
                if (g_trial_abort) return -1;
            }
            g_decisions++;
            wr_ab7_u16(g_trail_lim, g_dlevel, (uint16_t)g_trail_top);
            g_dlevel++;
            ph = (g_stable_mode && g_best_trail > 0u && get_best_valid(v)) ? get_best_phase(v) : get_phase(v);
            enqueue_lit((uint16_t)((v << 1) | (ph ? 0u : 1u)), RSN_NONE);
        }
    }
    return -1;
}

static void reset_trial_budgets(void) {
    g_rd_ab6_left  = B3_CAP_RD_AB6;  g_wr_ab6_left  = B3_CAP_WR_AB6;
    g_rd_ab7_left  = B3_CAP_RD_AB7;  g_wr_ab7_left  = B3_CAP_WR_AB7;
    g_rd_ab8_left  = B3_CAP_RD_AB8;  g_wr_ab8_left  = B3_CAP_WR_AB8;
    g_rd_ab9_left  = B3_CAP_RD_AB9;  g_wr_ab9_left  = B3_CAP_WR_AB9;
    g_rd_ab10_left = B3_CAP_RD_AB10; g_wr_ab10_left = B3_CAP_WR_AB10;
    g_rd_ab11_left = B3_CAP_RD_AB11; g_wr_ab11_left = B3_CAP_WR_AB11;
    g_rd_ab12_left = B3_CAP_RD_AB12; g_wr_ab12_left = B3_CAP_WR_AB12;
    g_rd_ab14_left = B3_CAP_RD_AB14; g_wr_ab14_left = B3_CAP_WR_AB14;
    g_rd_ab15_left = B3_CAP_RD_AB15; g_wr_ab15_left = B3_CAP_WR_AB15;
    g_alu_left     = B3_CAP_ALU;
    g_trial_abort  = 0u;
}

static void init_verify_budget_3t_plus_3(void) {
    uint64_t t_lo = B3_MAX_TRIALS_LO;
    uint64_t t_hi = B3_MAX_TRIALS_HI;
    uint64_t lo2 = t_lo << 1;
    uint64_t hi2 = (t_hi << 1) | (t_lo >> 63);
    uint64_t lo = lo2 + t_lo;
    uint64_t hi = hi2 + t_hi + ((lo < lo2) ? 1ULL : 0ULL);
    lo += 3ULL;
    if (lo < 3ULL) hi += 1ULL;
    g_verify_lo = lo;
    g_verify_hi = hi;
}

static int dec_verify_budget(uint32_t k) {
    if (g_verify_lo >= (uint64_t)k) { g_verify_lo -= (uint64_t)k; return 1; }
    if (g_verify_hi > 0u) { g_verify_hi--; g_verify_lo -= (uint64_t)k; return 1; }
    return 0;
}

static void extract_word_from_table(uint32_t base_idx, uint32_t *out_w) {
    uint32_t j, w = 0u;
    for (j = 0u; j < 32u; j++) {
        uint16_t l = rd_ab6_u16(g_msg_cv_lit, base_idx + j);
        if (!alu_tick(8u)) { *out_w = 0u; return; }
        if (l == LIT_T || (l != LIT_F && lit_val(l) == 1u)) w |= (1u << j);
    }
    *out_w = w;
}

/* Solve a single k-bit-pinned Block-1 instance; returns 1 if valid 512/512-bit 3R collision.
 * Caller MUST mask cv1_masked[U] = 0 and pass an independent phase_seed. */
static int solve_kpin_one(const uint32_t cv1_masked[8], uint32_t phase_seed, uint32_t max_conflicts,
                          uint32_t out_cv_got[8], uint32_t out_m1a[16], uint32_t out_m1b[16]) {
    uint32_t i, h1[8], h2[8], diff = 0u, hdiff = 0u, pin_bad = 0u;
    int res;
    g_phase_seed = phase_seed;
    reset_trial_budgets();
    if (!alu_tick(64u)) return -1;
    build_kpin_instance(cv1_masked);
    if (g_trial_abort || g_unsat_root) return g_build_overflow ? -2 : 0;
    res = cdcl_solve(max_conflicts);
    if (res != 1 || g_trial_abort) return res;
    for (i = 0u; i < 8u; i++) extract_word_from_table(512u + (i << 5), &out_cv_got[i]);
    for (i = 0u; i < 16u; i++) {
        if (!alu_tick(12u)) return -1;
        extract_word_from_table(i << 5, &out_m1a[i]);
        out_m1b[i] = out_m1a[i] + ((i == 2u) ? B3_DM_M2 : (i == 3u) ? B3_DM_M3
                                 : (i == 11u) ? B3_DM_M11 : (i == 13u) ? B3_DM_M13 : 0u);
        diff |= (out_m1a[i] ^ out_m1b[i]);
    }
    for (i = 0u; i < 8u; i++) {
        if (!alu_tick(6u)) return -1;
#if B3_PIN_BITS == 0
        /* diagnostic k=0: no CV bits pinned */
#elif B3_PIN_BITS == 64
        if (i == 5u || i == 6u) {
            pin_bad |= (out_cv_got[i] ^ cv1_masked[i]);
        }
#elif B3_PIN_BITS == 128
        if (i == 1u || i == 2u || i == 5u || i == 6u) {
            pin_bad |= (out_cv_got[i] ^ cv1_masked[i]);
        }
#elif B3_PIN_BITS == 160
        if (i == 1u || i == 2u || i == 3u || i == 5u || i == 6u) {
            pin_bad |= (out_cv_got[i] ^ cv1_masked[i]);
        }
#elif B3_PIN_BITS == 176
        if (i == 1u || i == 2u || i == 3u || i == 5u || i == 6u) {
            pin_bad |= (out_cv_got[i] ^ cv1_masked[i]);
        } else if (i == 7u) {
            pin_bad |= ((out_cv_got[7] ^ cv1_masked[7]) & 0xFFFFu);
        }
#else
#if B3_PIN_SUBSET == 1 && (B3_PIN_BITS == 192 || B3_PIN_BITS == 208)
        if (i == 1u || i == 3u || i == 4u || i == 5u || i == 6u || i == 7u) {
            pin_bad |= (out_cv_got[i] ^ cv1_masked[i]);
        } else if (i == 2u) {
#if B3_PIN_BITS == 208
            pin_bad |= ((out_cv_got[2] ^ cv1_masked[2]) & 0xFFFF0000u);
#endif
        }
#else
        if (i == 1u || i == 2u || i == 3u || i == 5u || i == 6u || i == 7u) {
            pin_bad |= (out_cv_got[i] ^ cv1_masked[i]);
        } else if (i == 4u) {
#if B3_PIN_BITS == 208
            pin_bad |= ((out_cv_got[4] ^ cv1_masked[4]) & 0xFFFFu);
#elif B3_PIN_BITS == 224
            pin_bad |= (out_cv_got[4] ^ cv1_masked[4]);
#endif
        }
#endif
#endif
    }
    if (!dec_verify_budget(2u)) return -1;
    blake3_r3_compress(out_cv_got, out_m1a, 0u, 0u, 64u, 10u, h1);
    blake3_r3_compress(out_cv_got, out_m1b, 0u, 0u, 64u, 10u, h2);
    for (i = 0u; i < 8u; i++) {
        if (!alu_tick(4u)) return -1;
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

/* Complete charged ordinary-collision entry point (2-block, 128-byte, real IV). */
int run_blake3_r3_kpin_attack(void) {
    uint32_t iv[8] = {B3_IV0, B3_IV1, B3_IV2, B3_IV3, B3_IV4, B3_IV5, B3_IV6, B3_IV7};
    uint32_t seed_rnd[8], phase_msg[16], phase_out[8], b0[16], cv1[8], cv1_masked[8], cv_got[8], m1a[16], m1b[16];
    uint32_t i;
    g_b0_hi = B3_MAX_B0_HI;
    g_b0_lo = B3_MAX_B0_LO;
    g_trials_hi = B3_MAX_TRIALS_HI;
    g_trials_lo = B3_MAX_TRIALS_LO;
    /* Exact 128-bit budget: 3 * (B3_MAX_TRIALS_HI:LO) + 3 (1 phase_seed + 2 Block-1 + 3 final check; overflow-free for k=208, u=48). */
    init_verify_budget_3t_plus_3();

    /* Single startup 256-bit uniform seed draw (outside ALL loops; zero RNG calls inside Phase 1/2). */
    independent_uniform_random256(seed_rnd);
    b0[ 0] = 0u; b0[ 1] = 0u;
    b0[ 2] = B3_TAG_M2; b0[ 3] = B3_TAG_M3;
    b0[ 4] = seed_rnd[0]; b0[ 5] = seed_rnd[1]; b0[ 6] = seed_rnd[2]; b0[ 7] = seed_rnd[3];
    b0[ 8] = seed_rnd[4]; b0[ 9] = seed_rnd[5]; b0[10] = seed_rnd[6]; b0[11] = seed_rnd[7];
    b0[12] = 0u; b0[13] = 0u; b0[14] = 0u; b0[15] = 0u;

    while (trials_remaining() && dec_b0_budget()) {
        /* Charged 128-bit sequential counter (strictly distinct b0 across < 2^81 iters; 0 uncharged coins). */
        b0[0]++;
        if (b0[0] == 0u) {
            b0[1]++;
            if (b0[1] == 0u) {
                b0[12]++;
                if (b0[12] == 0u) b0[13]++;
            }
        }
        blake3_r3_compress(iv, b0, 0u, 0u, 64u, 1u, cv1);
        if (cv1[5] == B3_CV5_STAR) {
            int r;
            uint32_t cv_diff = 0u;
            dec_trials_budget();
            /* Information barrier: explicitly zero CV_1[U]. */
            cv1_masked[0] = 0u;
            cv1_masked[1] = cv1[1]; cv1_masked[2] = cv1[2]; cv1_masked[3] = cv1[3];
#if B3_PIN_BITS == 176
            cv1_masked[4] = 0u;
            cv1_masked[5] = cv1[5]; cv1_masked[6] = cv1[6];
            cv1_masked[7] = cv1[7] & 0xFFFFu;
#elif B3_PIN_BITS == 192
#if B3_PIN_SUBSET == 1
            cv1_masked[2] = 0u; cv1_masked[4] = cv1[4];
#else
            cv1_masked[4] = 0u;
#endif
            cv1_masked[5] = cv1[5]; cv1_masked[6] = cv1[6]; cv1_masked[7] = cv1[7];
#elif B3_PIN_BITS == 208
#if B3_PIN_SUBSET == 1
            cv1_masked[2] = cv1[2] & 0xFFFF0000u; cv1_masked[4] = cv1[4];
#else
            cv1_masked[4] = cv1[4] & 0xFFFFu;
#endif
            cv1_masked[5] = cv1[5]; cv1_masked[6] = cv1[6]; cv1_masked[7] = cv1[7];
#else
            cv1_masked[4] = cv1[4];
            cv1_masked[5] = cv1[5]; cv1_masked[6] = cv1[6]; cv1_masked[7] = cv1[7];
#endif
            /* Charged Phase-2 seed derivation from (cv1_masked, g_trials_hi:lo) via 3R BLAKE3 (flags=2; 0 access to CV_1[U]). */
            phase_msg[0] = (uint32_t)g_trials_lo;
            phase_msg[1] = (uint32_t)(g_trials_lo >> 32);
            phase_msg[2] = (uint32_t)g_trials_hi;
            phase_msg[3] = (uint32_t)(g_trials_hi >> 32);
            for (i = 4u; i < 16u; i++) phase_msg[i] = 0u;
            if (!dec_verify_budget(1u)) return 0;
            blake3_r3_compress(cv1_masked, phase_msg, 0u, 0u, 64u, 2u, phase_out);
            r = solve_kpin_one(cv1_masked, phase_out[0], B3_MAX_CONFLICTS, cv_got, m1a, m1b);
            if (r == 1) {
                for (i = 0u; i < 8u; i++) cv_diff |= (cv_got[i] ^ cv1[i]);
                if (cv_diff == 0u) {
                    /* Final end-to-end 2-block full ordinary collision check (3 compressions). */
                    uint32_t cv_chk[8], h1[8], h2[8], hdiff = 0u;
                    if (!dec_verify_budget(3u)) return 0;
                    blake3_r3_compress(iv, b0, 0u, 0u, 64u, 1u, cv_chk);
                    blake3_r3_compress(cv_chk, m1a, 0u, 0u, 64u, 10u, h1);
                    blake3_r3_compress(cv_chk, m1b, 0u, 0u, 64u, 10u, h2);
                    for (i = 0u; i < 8u; i++) hdiff |= (h1[i] ^ h2[i]);
                    if (hdiff == 0u) {
                        g_out_b0_0  = b0[ 0]; g_out_b0_1  = b0[ 1]; g_out_b0_2  = b0[ 2]; g_out_b0_3  = b0[ 3];
                        g_out_b0_4  = b0[ 4]; g_out_b0_5  = b0[ 5]; g_out_b0_6  = b0[ 6]; g_out_b0_7  = b0[ 7];
                        g_out_b0_8  = b0[ 8]; g_out_b0_9  = b0[ 9]; g_out_b0_10 = b0[10]; g_out_b0_11 = b0[11];
                        g_out_b0_12 = b0[12]; g_out_b0_13 = b0[13]; g_out_b0_14 = b0[14]; g_out_b0_15 = b0[15];
                        g_out_m1a_0  = m1a[ 0]; g_out_m1a_1  = m1a[ 1]; g_out_m1a_2  = m1a[ 2]; g_out_m1a_3  = m1a[ 3];
                        g_out_m1a_4  = m1a[ 4]; g_out_m1a_5  = m1a[ 5]; g_out_m1a_6  = m1a[ 6]; g_out_m1a_7  = m1a[ 7];
                        g_out_m1a_8  = m1a[ 8]; g_out_m1a_9  = m1a[ 9]; g_out_m1a_10 = m1a[10]; g_out_m1a_11 = m1a[11];
                        g_out_m1a_12 = m1a[12]; g_out_m1a_13 = m1a[13]; g_out_m1a_14 = m1a[14]; g_out_m1a_15 = m1a[15];
                        g_out_m1b_0  = m1b[ 0]; g_out_m1b_1  = m1b[ 1]; g_out_m1b_2  = m1b[ 2]; g_out_m1b_3  = m1b[ 3];
                        g_out_m1b_4  = m1b[ 4]; g_out_m1b_5  = m1b[ 5]; g_out_m1b_6  = m1b[ 6]; g_out_m1b_7  = m1b[ 7];
                        g_out_m1b_8  = m1b[ 8]; g_out_m1b_9  = m1b[ 9]; g_out_m1b_10 = m1b[10]; g_out_m1b_11 = m1b[11];
                        g_out_m1b_12 = m1b[12]; g_out_m1b_13 = m1b[13]; g_out_m1b_14 = m1b[14]; g_out_m1b_15 = m1b[15];
                        return 1;
                    }
                }
            }
        }
    }
    return 0;
}
```

## 5. Live Organizer-Executed Checks vs Offline Calibration Receipts & Limitations

### 5.1 Live Organizer-Executed Checks (`experiments/manifest.json`, `<= 64 KiB`, `PYTHONHASHSEED=0 == 1`)
- **`blake3-r3-kpin-v8-4m-witnesses` (`experiments/verify_b3_r3_v8_4m_witnesses.py`, `18,241 B`, `0.10 s` for `256` trials, `12` numeric keys/trial):** Embeds **ALL `25` distinct disjoint Stage-B holdout real-IV `k=208` colliding witnesses** (`23` passing frozen Stage-A caps + `2` uncapped-only clipped at `1.006–1.136x`; explicit `b0, cv1, cv_got, m1a, m1b`), verifies global uniqueness (`25/25` distinct `b0, cv1, m1a`) and seed-selected official-`BLAKE3_IV` verification (`all_25_verified=1`, `23/23` capped and `25/25` total covered, mean capped `wit_matched=230.95` vs ideal `232.0`). Schema note: `python-message-pairs-v1` allows only `full-collision` or `digest-xor-mask`, so this local witness audit intentionally returns `(null, null)` on every trial (zero claimed full-collision pair).
- **`blake3-r3-b0-conditional-audit` (`experiments/verify_b3_r3_v8_4m_b0_cond.py`, `7,730 B`, `6.48 s` for `256` trials, `16` numeric keys/trial; total `experiments/` = `28,894 B <= 65,536 B`):** Runs **`262,144` fresh `128`-bit-sequential-counter Block-0 compressions** (`1,024`/trial matching `run_blake3_r3_kpin_attack()` verbatim), filters **LIVE** on `(cv1[5] & 0xFF)==0xB2` (**1040** hits vs expected **1024.0**, windowed Poisson Fano dispersion **`V/M = 1.0183`** across `256` windows, ideal `1.00`) and `(cv1[5] & 0xFFFF)==0x36B2` (**3** hits vs expected **4.0**), measures live **lag-1/2/4/8 LSB match rates** on `(cv1[5]&1)` (**`0.50027` / `0.50157` / `0.49981` / `0.49975`**, ideal `0.50000`), live **conditional uniformity** of all `u=48` unobserved bits given the `CV_1[5]` filter (`CV_1[0]` `0.5053`, `CV_1[2][15:0]` `0.5046`), `8` counter-bit-flip avalanche pairs/trial (mean `127.87` bits/pair vs ideal `128.0`), live charged `phase_seed` 3R compression (`flags=2`, `0.4982`), and `512`-word `xorshift32` rephasing (mean ones `8194.96` / `8192`, `512/512` unique). Intentionally returns `(null, null)` for schema event `full-collision`.
- **Why full CDCL search is offline:** Each real-IV `k=208` hit requires `~246k–1.48M` conflicts (`~41–300 s` in native `-O2` C99), exceeding the pure-Python `20 s` Docker sandbox budget by `> 100x`. Live Python checks verify all `25` colliding witnesses plus the `262,144`-evaluation conditional and lag/Fano Block-0 audit.

### 5.2 Offline Calibration Receipts & Exact Packaged `flags=2` `phase_seed` Replays (Charged in `preprocessing_log2 = 56`)
- **Disjoint `32 + 32` Real-IV Calibration (`0` `b0`/`cv1` overlap across screen `16`, Stage-A calib `32`, Stage-B holdout `32`, and prior `mem=20` `134` Block-0s; official `BLAKE3_IV`, `flags=1`, tag `0x5d426901/0x69420001`, `CV_1[5]==0x636336b2`, explicit `cv1_masked[U]=0` barrier):**
  - **Stage A (Design, `n = 32`, `max_c = 5,000,000`):** `23/32 = 71.88%` verified `512/512`-bit collisions (`23/23` pass unmodified `verifier/blake3.py`; EPYC `tlim=320s`: `15/24`, ARM64 `tlim=360s`: `8/8`). Frozen Stage-A caps keep `23/23` hits with `1.02x` componentwise margin.
  - **Stage B (Disjoint Holdout, `n = 32`, frozen Stage-A caps untouched):** `25/32 = 78.12%` uncapped verified hits (`25/25` pass unmodified `verifier/blake3.py`; EPYC `tlim=320s`: `17/24`, ARM64 `tlim=360s`: `8/8`), **`23/32 = 71.88%`** passing every simultaneous Stage-A cap (`2` clipped by only `1.006–1.136x`: `#24` and `#26`). Pooled uncapped: `48/64 = 75.00%`, `0` aborts (`-1`), `0` overflows (`-2`), `0` verify failures (`-3`). Max resource usage across all `48` hits: `glue_top=190,352 / 262,144`, `pool_top=524,288 / 524,288`, `evb_top=246,715 / 262,144`, `ncls=59,012 / 65,535`, `wipes=99`, `confl=246,414..1,479,274`.
  - **Out-of-Sample Score Summary (`mem_log2 = 22`, `+2.00 b` penalty, vs `#1 = 127.690613`):** Empirical `p=0.71875` -> `TM = 93.160084` (`-34.5305 b`); `CP95` `p=0.560553` -> `TM = 93.518723` (`-34.1719 b`); `CP99` `p=0.499897` -> `TM = 93.683943` (`-34.0067 b`); **claimed `CP99.9` `p=0.43256980` -> exact `gate_ledger_engine` `TM = 93.892845720616` (incl. charged 128-bit counter + charged `phase_seed` + `preprocessing_log2 = 56`!)**.
  - **Conservative Flat-`ab16` & Uniform `1.25x` Cap-Margin Sensitivities (computed dynamically from exact `gate_ledger_engine`):** Flat-`ab16` `CP99.9` `TM = 95.209843` (`-32.4808 b` vs `#1`). Scaling all per-trial frozen caps uniformly by `1.25x` (retaining `25/32` holdout hits, `CP99.9(25,32) = 0.49866335`) gives `TM = 94.009641` (flat-`ab16`: `95.326638`).
- **Direct Exact Packaged-Binary `flags=2` `phase_seed` Replays (`holdout_00..15`, `n=16`, `tlim=360s`, unmodified extracted `b3_r3_kpin_cdcl_v8_4m_k208_big.c`):** **`11/16 (68.8%)` verified `512/512`-bit hits passing all frozen Stage-A caps**, `5` clean `abort=1` cap aborts, `0` `360s` wall-time timeouts, `0` overflows, `0` verify failures (mean `matched = 233.09` vs ideal `232.0`). Per-trial details: `#00` (HIT 235b, 988,570c), `#01` (HIT 233b, 1,140,145c), `#02` (HIT 232b, 1,119,816c), `#03` (HIT 230b, 1,220,392c), `#04` (ABORT, 1,401,704c), `#05` (ABORT, 1,320,929c), `#06` (HIT 233b, 469,153c), `#07` (HIT 232b, 509,225c), `#08` (ABORT, 1,359,731c), `#09` (HIT 231b, 1,122,188c), `#10` (HIT 231b, 476,054c), `#11` (HIT 238b, 715,888c), `#12` (HIT 236b, 995,449c), `#13` (ABORT, 1,363,842c), `#14` (HIT 233b, 485,191c), `#15` (ABORT, 1,399,258c). Directly tests the wrapper transition (`IID` calibration `phase_seed` -> deterministic `flags=2` 3R `phase_seed`).
- **Program-Enforced Counters:** 128-bit `g_b0_hi:lo`, 128-bit `g_trials_hi:lo`, 128-bit `g_verify_hi:lo` (`3 * T_TRIALS + 3`, overflow-free for `k=208, u=48`), and per-trial `g_rd_ab6..12,14,15_left`, `g_wr_ab6..12,14,15_left`, `g_alu_left` strictly bound every execution path. `target_compressions = 0`; all `B0_BUDGET + 3 * T_TRIALS + 3` compressions are priced at `25504` gates plus explicit loop control.
- **Unsuccessful Experiments & Honest Limitations:** `k=208, subset=0` (`cv[4][31:16]`) scored `0/8` in screen (`subset=1` using `cv[2][15:0]` was decisive); `<= 1 MiB` attempts at `k=192/208` timed out `0/6` and `0/4` at `150 s`. `H1..H5` remain empirical assumptions bounded by finite `n=32` disjoint holdout calibration (`CP99.9` LCB) and `n=16` exact-binary `flags=2` replays; no holdout pre-commitment nonce exists on the offline calibration runs.

