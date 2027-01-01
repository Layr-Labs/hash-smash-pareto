# Clean-Room SHA-256 r=39 Double-Claw v6i (`collision-gates-v3`, `mem=20`, Full 8-Item `v6h` GLA Closure, `ab_256=15`)
## 1. Executive Summary
- Target: `sha256-r39-prefix-v1` (`ordinary-collision`, `collision-gates-v3`, `--addressed-memory`, `success_probability=0.39` conditional on statistical premises `H1`/`H4`/`H6`/`H8`; sized conservatively at `p_succ_target=0.39070`).
- Claimed `time_log2`: `77.312560321814` (`-0.096005 b` vs live `#1` `970519ef` `77.408565106530`, `+0.002594 b` vs `88db7a8d` `77.309966331780`, `-0.229901 b` vs `470a20c0-1db8-40fe-b204-7ccd6e54176a` `77.542461172441`), `memory_log2_bytes=20` (unified `AppA+AppC+stack+advice=1042051 B <= 1,048,576 B`, `6525 B` spare across all 6 arm64/x86_64 builds), `nonuniform_advice_log2_bytes=10` (1,024 B budget, `0` score penalty on `sha256-r39-prefix-v1`; complete 183-literal `>0xFFFF` census in Section 3b: `a_public=49 (204 B)`, `b_structural=22 (92 B)`, `c_advice=112 (452 B)`, `b+c=544 B` (`480 B` spare), ALL `183=748 B` (`276 B` spare)), `preprocessing_log2=64.750937` (strict `ROUND_CEILING`).
- Zero `H9` online pricing: EVERY online category and `DC-1` (`cfg_1hot_online`) is `program_enforced_limit` = `sum_i (cap_i * exact_max_ops_per_cap_i)`. Zero `switch` or `goto` statements in either TU. Expanded 61-category + `target_compressions` + 8-DC `collision-gates-v3` ledger (70 rows) with exact `Table SC-1` source anchors, ALL 8 `v6h` GLA items closed verbatim, and `sum(rows) - B_total = 0`.
- Named constants: `D_39=59073`, `N_39=67133`, `W_CV=16384`, `G_WIN=24987571291482206`, `TAU=67.714977568816`, `OVHI=60.7`, `M_SCORE=5500`, `LFSR_INNER=127`, `LFSR_PERIOD=16129`, `CALL_RET=1085`, `CALL_FRAME_MUX=198`, `CD_MULT=64`, `CD_MEM_LIM=2^44`, `CD_ALU_LIM=2^46`, `K_MEM_DEREF=16`, `BUILD_REFS_PAD=1048576`, `VRF_G_PAD=8388608`, `APPC_AB=15`, `M_OFF=18014398518919168`, `INT64_SUB_CNT=16888498621526272`, `EXIT_G=26102`, `FOUND_SHIFT_G=70416`, `FOUND_OUT_G=277498123648705915299137`, `K_ALU_MAX=3024308`, `STACK_UPPER_B=24576`.
- Hard caps: `CAP_PUSH=847872`, `CAP_FL=53248`, `CAP_CLAW=598016`, `CAP_S3KP=3506176`, `CAP_F10=131072`, `CAP_S18=32768`, `CAP_G1=64`.
- `B_win_cap=443590219324`, `exit_serial_carry=26102`, `found_output_serial_shift=70416`, `FOUND_OUT_G=277498123648705915299137`, `B_pre_only=1833847207631194734113609`, `B_total=11086353574893957593232858008`, `row_sum=11086353574893957593232858008` (`diff=0`).
- `r39_w2_pkg_v6i.c` SHA-256: `9b2485bd7240069ab9f95b6c728184ab97fe7a86e3311adcd1893d2bd32f497b` (`127060 B`, byte-identical to `r39_w2_pkg_v6h.c`, collapsed `w2_run_u14b_pair()`, `plain_static_funcs=0`, `extern=2`, `switch=0`, `goto=0`, `data=0`, `bss=0`).
- `r39_appc_v6i.c` SHA-256: `b19f70c58386748605999fe180171c0050295f6d89f54d2b7a49f5ba76ec20d2` (`161002 B`, latching `g_cd_abort` + fail-closed `appc_mem_tick()` + `sat_add` + `appc_memset_u8`/`appc_memcpy_u8` + Phase-2a `merge_equiv_flat` guard + `appc_extend_o18` internal DFS tick, `plain_static_funcs=81`, `static_inline=66 (+1 fwd decl)`, `extern=4`, `switch=0`, `goto=0`, `data=0`, `nm -u` empty, zero target spine/O18 literals).
## 2. Structural v6i Design & All 8 `v6h` GLA Closures
- `v6i` Closure #1 (`coverage [preproc_disc_cd_mem]`): publishes complete 165-slot disjoint 32B-aligned `ab_256=15` object-base address map (`51` file-scope static + `9` local `static const` + `105` local stack + `C_SCALARS` = `818,912 B <= 1,048,576 B`, `229,664 B` spare) plus complete 46-line pointer-dereference alias table (Section 3c). Upgrades `r39_appc_v6i.c` with latching `g_cd_abort` + fail-closed `appc_mem_tick()` across all uncharged array-deref loops, `appc_memcpy_u8` charged `2*n` (read+write), `appc_extend_o18` internal DFS ticks, `BUILD_REFS_PAD=1,048,576`, `VRF_G_PAD=8,388,608`, and `K_MEM_DEREF=16` physical derefs per `g_cd_mem` tick (`M_OFF = 16 * 64 * 2^44 + 1,048,576 + 8,388,608 = 18,014,398,518,919,168`), priced at `store(ab_256=15, w=64) = 100,821,131 g/op`.
- `v6i` Closure #2 (`cap [st_zero_write]`): switches `st_zero_write` from `write(ab=5, w=256)` (`24,638 g`) to exact `store(ab_256=5, w=64) = 125,195 g/iter` (`collision-gates-v3` lowering incl. subword address, alignment, preservation mask, RMW, control): `101 * 125,195 = 12,644,695 g/SW` (`ab_256=5`: `32 * 32 B = 1,024 B >= 808 B = sizeof(w2_stats_t)`).
- `v6i` Closure #3 (`count [preproc_subword_*]`): all 6 subword rows (`ea_add`, `bounds`, `shift_align`, `mask_and`, `merge_or`, `ctrl`) scale from `M_OFF = 16 * 64 * 2^44 + 1,048,576 + 8,388,608`, strictly upper-bounding every subword dereference across `AppC` (Section 5c).
- `v6i` Closure #4 (`count_direction [preproc_int64_subtract]`): `sat_add`, `appc_d_chg`, `appc_memset_u8`, and `appc_memcpy_u8` now latch `g_cd_abort = 1u` on saturation and return immediately with zero post-saturation continuation (`sat_add_halt ok=1` verified). Exact worst-case `subtract[64]` count `INT64_SUB_CNT = 3 * 64 * (2^44 + 2^46 + 64) + 2 * (1,048,576 + 8,388,608) + 256` covers `lim - *cd`, `UINT64_MAX - *p`, `g_dirty - 1ULL`, `prop_col - p0_cnt`, and `tot_mem`/`tot_alu` saturation (Section 5c).
- `v6i` Closure #5 (`direct_component [we_predicated_state_online]`): replaces the aggregate formula with an exact 15-row line-by-line itemized table (Section 6b, `DC-4 = 85,384,441,606 g/SW`), incl. the exhaustively verified 21-gate fused `en`-gated LFSR7 (`20 g/tick` net after `1 XOR` in `int1_*`) and full `add[64](314) + select[64](192) = 506 g` per `u64` `st->*++`.
- `v6i` Closure #6 (`direct_component [exit_serial_carry]`): exhibits exact 13-row gate-by-gate decomposition totaling `26,102` gates (Section 6b, up `+8 g` from `v6h`'s `26,094`).
- `v6i` Closure #7 (`direct_component [found_output_gate_envelope]` + `[found_output_serial_shift]`): derives `DC-6 = 70,416` (`16*3*3*489`, up from `480`) and `DC-7 = 277,498,123,648,705,915,299,137` directly from `r39_find_sha256_r39_collision:2460-2471` and `r39_w2_run_sw_with_b0:2412-2433` (Section 6b).
- `v6i` Closure #8 (`direct_component [preproc_disc_cd_alu_and_verify]`): eliminates the unexplained `50,000`-gate multiplier completely; publishes complete 151-function `Table DC-8a` + 11-path `Table DC-8b` non-memory Boolean gate census (`K_ALU_MAX = 3,024,308 g/tick`), billed conservatively over BOTH `CD_ALU_LIM = 2^46` and `CD_MEM_LIM = 2^44` across 64 seeds plus fixed `build_refs`, `vrf_g`, and per-seed setup bodies (`DC-8 = 17,025,340,477,330,270,361,929` g, Section 6b).
- Retained baseline fix (from `v6c`..`v6h`, per-window `w2_stats_t` reset, zero cross-window cap leakage): `w2_stats_t st;` declaration and its 101-word zeroing loop sit INSIDE `for (u64 win = 0ULL; win < R39_G_WIN; win++)` in `r39_find_sha256_r39_collision()`, AND all 9 runtime-touched `*st` fields are unconditionally reset to `0ULL` at entry to `r39_w2_run_sw_with_b0()` (zero `#ifdef R39_AUDIT` divergence).
- Retained `v6e`..`v6h` bug-free zero-advice SAT `AppC` (plus real `v6i` fix in `merge_equiv_flat`): `r39_appc_discover_advice_v6e()` runs `build_refs()` once (`g_ref_used=23,675, mem_used=12,246`) then up to `APPC_MAX_SEEDS=64` seeds (`seed=29` hits `11/11` matching `w0`; Phase 2a `S0` matches `10/13` base + `7/7` derived = `17/20`, `g17=0x32a83011` shifted by `O18[0]`; Phase 2b `18/18 W2_O18`; Phase 2c 16-check `vrf_g ok=1 fc=0`). `v6i` also fixes latent `merge_equiv_flat` bug (`if (!g_phase2_cnf) mark_var_dirty(vu);` so Phase 2a never dirties Phase-1 equations when `build_refs()` ran earlier). Re-verified under ASan+UBSan: `build_refs ok=1`, `sat_add_halt ok=1`, `vrf_g(w0) ok=1 fc=0 cd=20,836`, `Phase2a ok=1 mem=8,444,577 alu=24,908 conf=986 ncl=12,070`, `Phase2b/2c(S0) ok=1 oct=18 18/18 W2_O18 match`, `mem-cap abort ok=1`, plus 4 negative controls (`fuel=10 -> fc=99`, `bad_o18 -> fc=9`, `bad_dE0 -> fc=1`, `raw_s29 -> fc=14`).
- Online correctness & zero switches: `w2_item16_t` packs `idx9(9b)|ppys(5b)|fid(4b)|cvi(14b)` alongside `y0` (`63 b <= 64 b`, `sizeof==40 B`), `out_b0` written on both normal & trailing flush exits, `w2_b0_verify` + `m0 != m1`, straight-line `w2_fa1_r`/`w2_fa1_r_c`, 3-bit `cw113` `if/else` tree, and 2-stage `LFSR-7x7` (`0x60`, inner `127`, period `16,129`).
## 3. Target, Relation, Preprocessing & Advice Disclosures
- Relation: standard-IV 39-round SHA-256 ordinary collision (`m0 != m1`, FIPS-180-4 padding, `digest_39(m0) == digest_39(m1)`). Target profile `sha256-r39-prefix-v1` specifies complete-hash denominator `D_39 = 59073` and single 39R compression numerator `N_39 = 67133`.
- Online randomness (`H1-indep-draws`): 2 calls to `independent_uniform_random256` per window (`0 g/draw`; `CALL_RET=1085` and `call_frame_mux_online=198` billed in `DC-2`). True independence is an unevidenceable model premise; deterministic trials in `experiments/` add zero statistical power (`H9-deterministic-replay-scope`).
- Panel provenance (`H6-panel-provenance-and-transfer`, `H6'` shared-tape premise): participant-produced non-holdout panel wrt organizer (`n=1024`, `W_CV=16384`, `master_seed=0x39c3d4e5f6a7b803`, `csv_sha256=2ae24917408d1f02d294c63042839f99f05565caeca0080fd4efecfed5e57093`, `aborts=0`, `r26_miss=0`, `holdout_nonce=null`; zero organizer holdout claimed). Independent-seed cross-check: `n=128`, `master_seed=0x7f6e5d4c3b2a1908`, `csv_sha256=a1ee0ca443d1bb01baedbe29f7f8827cc60e702b12ef14b86d5c0f16a742b505`, `aborts=0`, `r26_miss=0`. All 1,024 exact `w600` ints and all 29 counter `(mean, sd, limit, skew)` tuples are embedded in `experiments/verify_r39_v6i_w600_lcb.py`.
- Preprocessing (`H5-advice-construction-cost`, zero-advice SAT `seed=29` + Phase 2a/2b/2c): `r39_appc_discover_advice_v6e()` runs `build_refs()` once (`REF_CAP=27,008`, `g_ref_used=23,675`, measured `12,246` mem ops, covered by `BUILD_REFS_PAD=1,048,576`) then up to `APPC_MAX_SEEDS=64` seeds under per-seed `APPC_CD_MEM_LIM=2^44` and `APPC_CD_ALU_LIM=2^46` (`seed=29` measured rate `83,284 mem/conf`, `2,642 alu/conf` => `28,652,997` confs ~ `2.39e12 << 2^44`, `7.4x` headroom; `7.57e10 << 2^46`, `930x` headroom). Standalone `r39_appc_vrf_g()` (`20,836` ops) covered by `VRF_G_PAD=8,388,608`. All 165 `AppC` arrays + `C_SCALARS` (`818,912 B <= 1,048,576 B`) fit disjointly in `ab_256=15` (Section 3c). `B_pre_only=1,833,847,207,631,194,734,113,609` (`preprocessing_log2=64.750937`); trail template counted in `1,024 B` advice budget (`adv=10`, `480 B` spare vs `b+c=544 B`).
- Advice accounting (`adv=10`, `2^10 = 1,024 B`, `0` score penalty on `sha256-r39-prefix-v1` per `hashsmash-gate-tm-v3`: `score = timeLog2 + max(0, memoryLog2Bytes - 20)`): inclusion rule strips C comments and string literals, parses EVERY distinct hex and decimal integer literal `> 0xFFFF` (32-bit and 64-bit) from both `r39_w2_pkg_v6i.c` and `r39_appc_v6i.c` (`literal_census_v6i.py`, fails closed on any unclassified literal). Exact totals: `183` distinct (`748 B`) = `(a)` public FIPS-180-4 + standard PRNG `49` (`204 B`) + `(b)` structural masks/dims/caps/fuel/`G_WIN` `22` (`92 B`) + `(c)` advice/target/search-derived `112` (`452 B`). `(b)+(c) = 544 B <= 1,024 B` (`480 B` spare); even ALL `183` literals = `748 B <= 1,024 B` (`276 B` spare). Peak unified RAM updates to `1042051 B <= 1,048,576 B` (`6525 B` spare, `mem=20`). Full table enumerated in Section 3b.
- Certificate manifest: `certificates/manifest.json` contains `certificates: []` (valid for `lane=exploratory`).
- Experiments stdin contract: every script under `experiments/*.py` reads one JSON object on stdin of schema `{"trials": [{"trial": <int>, "seed": <str>}, ...]}` and emits deterministic JSON on stdout with `0 B` stderr (verified under `PYTHONHASHSEED={0,1} python3 -B -s -P`).
## 3b. Complete Enumerated `>0xFFFF` Literal Census (`literal_census_v6i.py`, `adv=10`)
Inclusion rule: strip C comments (`/*...*/`, `//...`) and string literals, parse EVERY hex (`0x...`) and decimal literal `> 0xFFFF` (32-bit `4 B`, 64-bit `8 B`). `AppA=145`, `AppC=70`, union=`183` (`748 B`); `a_public=49 (204 B)`, `b_structural=22 (92 B)`, `c_advice=112 (452 B)`. Sub-16-bit target constants (`0x80`, `0x20`, `0x300`, `0x18`, `0x28`, `0x40`, `0x2200`) add `< 64 B`, leaving `> 400 B` spare inside `adv=10` (`1,024 B`).

| # | Hex | Dec | Bytes | Class | AppA (first/n) | AppC (first/n) | Role |
|---:|---|---:|---:|---|---|---|---|
| 1 | `0x15f90` | 90000 | 4 | `b_structural` | - | L2568/1 | SAT phase switch initial conflict count |
| 2 | `0x17318` | 95000 | 4 | `b_structural` | - | L2725/1 | SAT stable-mode phase switch conflict step |
| 3 | `0x1ffff` | 131071 | 4 | `b_structural` | - | L2718/1 | conflict mask (2^17 - 1) |
| 4 | `0x20000` | 131072 | 4 | `b_structural` | L74/6 | - | R39_W2_CAP_F10 hard cap (2^17) |
| 5 | `0x222e0` | 140000 | 4 | `b_structural` | - | L2568/2 | SAT walk limit |
| 6 | `0x30d40` | 200000 | 4 | `b_structural` | - | L3057/1 | Phase 2a repair conflict cap |
| 7 | `0x37aa0` | 228000 | 4 | `b_structural` | - | L159/1 | ARENA_SZ (u16 CDCL clause arena dimension) |
| 8 | `0x92000` | 598016 | 4 | `b_structural` | L68/1 | - | R39_W2_CAP_CLAW hard cap |
| 9 | `0xcf000` | 847872 | 4 | `b_structural` | L62/1 | - | R39_W2_CAP_PUSH hard cap |
| 10 | `0xfffff` | 1048575 | 4 | `b_structural` | - | L567/8 | NO_SKIP sentinel / 20-bit mask |
| 11 | `0x100040` | 1048640 | 4 | `c_advice` | L202/1 | - | R39_S18_DE19_TGT |
| 12 | `0x1366dd` | 1271517 | 4 | `c_advice` | L1911/1 | - | w2_sweep_claw r_R1 base offset |
| 13 | `0x200000` | 2097152 | 4 | `c_advice` | L179/1 | - | R39_PAIR_STEP (2^21) |
| 14 | `0x203000` | 2109440 | 4 | `c_advice` | - | L3125/1 | -TR_DW12 check constant in AppC |
| 15 | `0x358000` | 3506176 | 4 | `b_structural` | L71/1 | - | R39_W2_CAP_S3KP hard cap |
| 16 | `0x3fffff` | 4194303 | 4 | `b_structural` | L1359/4 | - | 22-bit modular mask (2^22 - 1) |
| 17 | `0x800000` | 8388608 | 4 | `c_advice` | L338/5 | - | f01 id6 offset (+2^23) |
| 18 | `0x820000` | 8519680 | 4 | `c_advice` | L2327/2 | - | f01_ok lower guard offset |
| 19 | `0x820080` | 8519808 | 4 | `c_advice` | L2323/1 | - | f01_ok minimum y0 threshold |
| 20 | `0xffff80` | 16777088 | 4 | `b_structural` | L2324/4 | - | 24-bit contiguous low-bit guard mask (bits 7..23) |
| 21 | `0x1084801` | 17319937 | 4 | `c_advice` | - | L103/3 | TR_DXE[9] diff word |
| 22 | `0x1312d00` | 20000000 | 4 | `b_structural` | - | L2297/1 | Phase 1 prop_col budget guard |
| 23 | `0x2000000` | 33554432 | 4 | `b_structural` | L339/1 | L24/1 | APPC_CONF_CAP (2^25); also f -= 0x02000000u in w2_f0_from_id6 (AppA:339) |
| 24 | `0x2c00000` | 46137344 | 4 | `c_advice` | - | L98/1 | TR_DXA[4] diff word |
| 25 | `0x2c00240` | 46137920 | 4 | `c_advice` | - | L102/1 | TR_DXE[4] diff word |
| 26 | `0x6020000` | 100794368 | 4 | `c_advice` | L178/1 | L99/2 | R39_F9_TGT / TR_DXA[8] diff word |
| 27 | `0x6ca6351` | 113926993 | 4 | `a_public` | L218/1 | - | FIPS-180-4 SHA-256 K |
| 28 | `0x7e00400` | 132121600 | 4 | `c_advice` | - | L110/1 | OCT_PTS[6] |
| 29 | `0x7e00480` | 132121728 | 4 | `c_advice` | - | L110/1 | OCT_PTS[7] |
| 30 | `0x8000400` | 134218752 | 4 | `c_advice` | L181/1 | L109/1 | R39_DT_STEP / OCT_PTS[2] |
| 31 | `0x8000480` | 134218880 | 4 | `c_advice` | - | L109/1 | OCT_PTS[3] |
| 32 | `0xfc19dc6` | 264347078 | 4 | `a_public` | L215/1 | - | FIPS-180-4 SHA-256 K |
| 33 | `0x10000000` | 268435456 | 4 | `b_structural` | L1310/2 | L394/1 | VSIDS rescale threshold (AppC:375); bit-28 mask in w2_stage3_check (AppA:1310) |
| 34 | `0x11002000` | 285220864 | 4 | `c_advice` | - | L3125/1 | -TR_DW9 check constant in AppC |
| 35 | `0x12835b01` | 310598401 | 4 | `a_public` | L213/1 | L86/1 | FIPS-180-4 SHA-256 K |
| 36 | `0x14043658` | 335820376 | 4 | `c_advice` | - | L1190/2 | -DW11 target eq constant in AppC |
| 37 | `0x14044080` | 335822976 | 4 | `c_advice` | L670/1 | L3451/1 | R26_V mask value |
| 38 | `0x14044aa8` | 335825576 | 4 | `c_advice` | L670/1 | L3451/1 | R26_M bitmask |
| 39 | `0x14292967` | 338241895 | 4 | `a_public` | L218/1 | - | FIPS-180-4 SHA-256 K |
| 40 | `0x1f83d9ab` | 528734635 | 4 | `a_public` | L207/1 | - | FIPS-180-4 SHA-256 IV |
| 41 | `0x20000000` | 536870912 | 4 | `b_structural` | L1310/1 | - | bit-29 mask in w2_stage3_check (AppA:1310) |
| 42 | `0x20040000` | 537133056 | 4 | `c_advice` | - | L103/1 | TR_DXE[7] diff word |
| 43 | `0x2013fe40` | 538181184 | 4 | `c_advice` | L200/1 | L91/1 | R39_S18_DA19_TGT / TR_DA[7] |
| 44 | `0x20140240` | 538182208 | 4 | `c_advice` | - | L99/1 | TR_DXA[7] diff word |
| 45 | `0x240ca1cc` | 604807628 | 4 | `a_public` | L215/1 | - | FIPS-180-4 SHA-256 K |
| 46 | `0x243185be` | 607225278 | 4 | `a_public` | L213/1 | L86/1 | FIPS-180-4 SHA-256 K |
| 47 | `0x27b70a85` | 666307205 | 4 | `a_public` | L219/1 | - | FIPS-180-4 SHA-256 K |
| 48 | `0x2de92c6f` | 770255983 | 4 | `a_public` | L216/1 | - | FIPS-180-4 SHA-256 K |
| 49 | `0x2e1b2138` | 773529912 | 4 | `a_public` | L219/1 | - | FIPS-180-4 SHA-256 K |
| 50 | `0x3956c25b` | 961987163 | 4 | `a_public` | L212/1 | L85/1 | FIPS-180-4 SHA-256 K |
| 51 | `0x3b283423` | 992490531 | 4 | `c_advice` | L173/1 | - | R39_CORE_G17 (w0) |
| 52 | `0x3c6ef372` | 1013904242 | 4 | `a_public` | L206/1 | - | FIPS-180-4 SHA-256 IV |
| 53 | `0x3ffd7b41` | 1073576769 | 4 | `c_advice` | L232/1 | - | W2_R26_BASE16 target word |
| 54 | `0x3ffd7c41` | 1073577025 | 4 | `c_advice` | L233/1 | - | W2_R26_BASE16 target word |
| 55 | `0x3ffd8341` | 1073578817 | 4 | `c_advice` | L232/1 | - | W2_R26_BASE16 target word |
| 56 | `0x3ffd8441` | 1073579073 | 4 | `c_advice` | L233/1 | - | W2_R26_BASE16 target word |
| 57 | `0x3ffe3c0f` | 1073626127 | 4 | `c_advice` | L175/1 | - | R39_FIXED_A_10A |
| 58 | `0x3ffe7b41` | 1073642305 | 4 | `c_advice` | L232/1 | - | W2_R26_BASE16 target word |
| 59 | `0x3ffe7c41` | 1073642561 | 4 | `c_advice` | L233/1 | - | W2_R26_BASE16 target word |
| 60 | `0x3ffe8341` | 1073644353 | 4 | `c_advice` | L231/1 | - | W2_R26_BASE16 target word |
| 61 | `0x3ffe8441` | 1073644609 | 4 | `c_advice` | L233/1 | - | W2_R26_BASE16 target word |
| 62 | `0x40000000` | 1073741824 | 4 | `b_structural` | L2312/1 | - | bit-30 twin XOR toggle (AppA:2312) |
| 63 | `0x40017bc1` | 1073839041 | 4 | `c_advice` | L234/1 | - | W2_R26_BASE16 target word |
| 64 | `0x40017cc1` | 1073839297 | 4 | `c_advice` | L231/1 | - | W2_R26_BASE16 target word |
| 65 | `0x400183c1` | 1073841089 | 4 | `c_advice` | L234/1 | - | W2_R26_BASE16 target word |
| 66 | `0x400184c1` | 1073841345 | 4 | `c_advice` | L231/1 | - | W2_R26_BASE16 target word |
| 67 | `0x40027bc1` | 1073904577 | 4 | `c_advice` | L234/1 | - | W2_R26_BASE16 target word |
| 68 | `0x40027cc1` | 1073904833 | 4 | `c_advice` | L232/1 | - | W2_R26_BASE16 target word |
| 69 | `0x400283c1` | 1073906625 | 4 | `c_advice` | L234/1 | - | W2_R26_BASE16 target word |
| 70 | `0x400284c1` | 1073906881 | 4 | `c_advice` | L231/1 | - | W2_R26_BASE16 target word |
| 71 | `0x41cf9eae` | 1104125614 | 4 | `c_advice` | - | L94/1 | TR_DE[2] diff word |
| 72 | `0x428a2f98` | 1116352408 | 4 | `a_public` | L211/1 | L85/1 | FIPS-180-4 SHA-256 K |
| 73 | `0x479a59f1` | 1201297905 | 4 | `c_advice` | L165/1 | - | R39_CORE_E9 |
| 74 | `0x4a106040` | 1242587200 | 4 | `c_advice` | L669/1 | - | E7_VAL mask value |
| 75 | `0x4a7484aa` | 1249150122 | 4 | `a_public` | L216/1 | - | FIPS-180-4 SHA-256 K |
| 76 | `0x4d2c6dfc` | 1294757372 | 4 | `a_public` | L219/1 | - | FIPS-180-4 SHA-256 K |
| 77 | `0x510e527f` | 1359893119 | 4 | `a_public` | L207/1 | - | FIPS-180-4 SHA-256 IV |
| 78 | `0x53380d13` | 1396182291 | 4 | `a_public` | L219/1 | - | FIPS-180-4 SHA-256 K |
| 79 | `0x5388f6c6` | 1401484998 | 4 | `c_advice` | L160/1 | - | R39_CORE_A4 (w0) |
| 80 | `0x538d83d9` | 1401783257 | 4 | `c_advice` | L171/1 | - | R39_CORE_W15 |
| 81 | `0x542b5258` | 1412125272 | 4 | `c_advice` | L194/1 | - | R39_S18_ER16 |
| 82 | `0x542b7058` | 1412132952 | 4 | `c_advice` | L193/1 | - | R39_S18_EL16 |
| 83 | `0x550c7dc3` | 1426881987 | 4 | `a_public` | L213/1 | L86/1 | FIPS-180-4 SHA-256 K |
| 84 | `0x569d0bea` | 1453132778 | 4 | `c_advice` | L161/1 | - | R39_CORE_A5 |
| 85 | `0x59f111f1` | 1508970993 | 4 | `a_public` | L212/1 | L85/1 | FIPS-180-4 SHA-256 K |
| 86 | `0x5b55a100` | 1532338432 | 4 | `c_advice` | L167/1 | - | R39_CORE_E11 |
| 87 | `0x5be0cd19` | 1541459225 | 4 | `a_public` | L207/1 | - | FIPS-180-4 SHA-256 IV |
| 88 | `0x5cb0a9dc` | 1555081692 | 4 | `a_public` | L216/1 | - | FIPS-180-4 SHA-256 K |
| 89 | `0x5e2db960` | 1580054880 | 4 | `c_advice` | L163/1 | - | R39_CORE_A7 |
| 90 | `0x650a7354` | 1695183700 | 4 | `a_public` | L220/1 | - | FIPS-180-4 SHA-256 K |
| 91 | `0x6a09e667` | 1779033703 | 4 | `a_public` | L206/1 | - | FIPS-180-4 SHA-256 IV |
| 92 | `0x70000000` | 1879048192 | 4 | `b_structural` | L340/1 | L383/1 | VSIDS overflow threshold (AppC:365); also f -= 0x70000000u in w2_f0_from_id6 (AppA:340) |
| 93 | `0x71374491` | 1899447441 | 4 | `a_public` | L211/1 | L85/1 | FIPS-180-4 SHA-256 K |
| 94 | `0x72be5d74` | 1925078388 | 4 | `a_public` | L214/1 | L86/1 | FIPS-180-4 SHA-256 K |
| 95 | `0x766a0abb` | 1986661051 | 4 | `a_public` | L220/1 | - | FIPS-180-4 SHA-256 K |
| 96 | `0x76f988da` | 1996064986 | 4 | `a_public` | L216/1 | - | FIPS-180-4 SHA-256 K |
| 97 | `0x76fa8983` | 1996130691 | 4 | `c_advice` | L176/1 | - | R39_F0_TWIN_0 |
| 98 | `0x76fa8a03` | 1996130819 | 4 | `c_advice` | L177/1 | - | R39_F0_TWIN_1 |
| 99 | `0x7856f806` | 2018965510 | 4 | `c_advice` | L198/1 | - | R39_S18_E18_BASE |
| 100 | `0x7cccee4e` | 2093805134 | 4 | `c_advice` | L184/1 | - | R39_S18_AR14 |
| 101 | `0x7d7caace` | 2105322190 | 4 | `c_advice` | L172/1 | - | R39_CORE_G16 |
| 102 | `0x7f106040` | 2131779648 | 4 | `c_advice` | L669/1 | L102/2 | E7_MASK / TR_DXE[1] |
| 103 | `0x7fffffa8` | 2147483560 | 4 | `c_advice` | - | L1140/1 | dT1_17 target eq constant in AppC |
| 104 | `0x7fffffc0` | 2147483584 | 4 | `c_advice` | - | L996/3 | vrf_g t1 target constant in AppC |
| 105 | `0x7fffffff` | 2147483647 | 4 | `b_structural` | L341/11 | - | 31-bit mask (2^31 - 1) |
| 106 | `0x80000000` | 2147483648 | 4 | `c_advice` | L154/3 | L90/10 | R39_DW8/DW10/TR_DA/TR_DE/TR_DXA/TR_DXE/TR_DW6 bit-31 diff |
| 107 | `0x80000040` | 2147483712 | 4 | `c_advice` | - | L91/2 | TR_DA[6] / TR_DXA[6] |
| 108 | `0x80deb1fe` | 2162078206 | 4 | `a_public` | L214/1 | L86/1 | FIPS-180-4 SHA-256 K |
| 109 | `0x81c2c92e` | 2177026350 | 4 | `a_public` | L220/1 | - | FIPS-180-4 SHA-256 K |
| 110 | `0x8a4d80cb` | 2320335051 | 4 | `c_advice` | L164/1 | - | R39_CORE_E8 (w0) |
| 111 | `0x8febcbbe` | 2414595006 | 4 | `c_advice` | L187/1 | - | R39_S18_AL15 |
| 112 | `0x907c348b` | 2424059019 | 4 | `c_advice` | L185/1 | - | R39_S18_EL14 |
| 113 | `0x907c34a3` | 2424059043 | 4 | `c_advice` | L186/1 | - | R39_S18_ER14 |
| 114 | `0x907dc1a7` | 2424160679 | 4 | `c_advice` | L190/1 | - | R39_S18_ER15 |
| 115 | `0x90ebe1c0` | 2431377856 | 4 | `c_advice` | - | L90/1 | TR_DA[1] |
| 116 | `0x923f82a4` | 2453635748 | 4 | `a_public` | L212/1 | L85/1 | FIPS-180-4 SHA-256 K |
| 117 | `0x9835a0f0` | 2553651440 | 4 | `c_advice` | L162/1 | - | R39_CORE_A6 |
| 118 | `0x983e5152` | 2554220882 | 4 | `a_public` | L217/1 | - | FIPS-180-4 SHA-256 K |
| 119 | `0x992ddd74` | 2569919860 | 4 | `c_advice` | L169/1 | - | R39_CORE_W13 |
| 120 | `0x9b05688c` | 2600822924 | 4 | `a_public` | L207/1 | - | FIPS-180-4 SHA-256 IV |
| 121 | `0x9bdc06a7` | 2614888103 | 4 | `a_public` | L214/1 | L86/1 | FIPS-180-4 SHA-256 K |
| 122 | `0xa54ff53a` | 2773480762 | 4 | `a_public` | L206/1 | - | FIPS-180-4 SHA-256 IV |
| 123 | `0xa831c66d` | 2821834349 | 4 | `a_public` | L217/1 | - | FIPS-180-4 SHA-256 K |
| 124 | `0xab1c5ed5` | 2870763221 | 4 | `a_public` | L212/1 | L85/1 | FIPS-180-4 SHA-256 K |
| 125 | `0xaf13f9c0` | 2937321920 | 4 | `c_advice` | - | L94/1 | TR_DE[3] |
| 126 | `0xafffc9fe` | 2952776190 | 4 | `c_advice` | L188/1 | - | R39_S18_AR15 |
| 127 | `0xb00327c8` | 2952996808 | 4 | `a_public` | L217/1 | - | FIPS-180-4 SHA-256 K |
| 128 | `0xb079c1a7` | 2960769447 | 4 | `c_advice` | L189/1 | - | R39_S18_EL15 |
| 129 | `0xb5c0fbcf` | 3049323471 | 4 | `a_public` | L211/1 | L85/1 | FIPS-180-4 SHA-256 K |
| 130 | `0xb8105c51` | 3088079953 | 4 | `c_advice` | L166/1 | - | R39_CORE_E10 |
| 131 | `0xbb67ae85` | 3144134277 | 4 | `a_public` | L206/1 | - | FIPS-180-4 SHA-256 IV |
| 132 | `0xbf597fc7` | 3210313671 | 4 | `a_public` | L217/1 | - | FIPS-180-4 SHA-256 K |
| 133 | `0xc045ca46` | 3225799238 | 4 | `c_advice` | L192/1 | - | R39_S18_AR16 |
| 134 | `0xc19bf174` | 3248222580 | 4 | `a_public` | L214/1 | L86/1 | FIPS-180-4 SHA-256 K |
| 135 | `0xc647ca46` | 3326593606 | 4 | `c_advice` | L191/1 | - | R39_S18_AL16 |
| 136 | `0xc6e00bf3` | 3336571891 | 4 | `a_public` | L218/1 | - | FIPS-180-4 SHA-256 K |
| 137 | `0xcfa71a15` | 3483834901 | 4 | `c_advice` | L195/1 | - | R39_S18_A17 |
| 138 | `0xd5a79147` | 3584528711 | 4 | `a_public` | L218/1 | - | FIPS-180-4 SHA-256 K |
| 139 | `0xd807aa98` | 3624381080 | 4 | `a_public` | L213/1 | L86/1 | FIPS-180-4 SHA-256 K |
| 140 | `0xe0040000` | 3758358528 | 4 | `c_advice` | L199/1 | L95/1 | R39_S18_DA15 / TR_DE[7] |
| 141 | `0xe0f43016` | 3774099478 | 4 | `c_advice` | L170/1 | - | R39_CORE_W14 |
| 142 | `0xe49b69c1` | 3835390401 | 4 | `a_public` | L215/1 | L87/1 | FIPS-180-4 SHA-256 K |
| 143 | `0xe9b5dba5` | 3921009573 | 4 | `a_public` | L211/1 | L85/1 | FIPS-180-4 SHA-256 K |
| 144 | `0xebfbc9a8` | 3959146920 | 4 | `c_advice` | L157/1 | L2479/1 | R39_DW11 |
| 145 | `0xeeffe000` | 4009746432 | 4 | `c_advice` | L155/1 | L106/5 | R39_DW9 / TR_DW6[4] |
| 146 | `0xefbe4786` | 4022224774 | 4 | `a_public` | L215/1 | L87/1 | FIPS-180-4 SHA-256 K |
| 147 | `0xf0efdfc0` | 4042252224 | 4 | `c_advice` | - | L94/1 | TR_DE[1] |
| 148 | `0xf77ffbee` | 4152359918 | 4 | `c_advice` | L224/1 | - | W2_O18 octet offset |
| 149 | `0xf77ffbf2` | 4152359922 | 4 | `c_advice` | L224/1 | - | W2_O18 octet offset |
| 150 | `0xf77ffbfe` | 4152359934 | 4 | `c_advice` | L224/1 | - | W2_O18 octet offset |
| 151 | `0xf77ffc02` | 4152359938 | 4 | `c_advice` | L224/1 | - | W2_O18 octet offset |
| 152 | `0xf77ffc0e` | 4152359950 | 4 | `c_advice` | L224/1 | - | W2_O18 octet offset |
| 153 | `0xf7800bf6` | 4152364022 | 4 | `c_advice` | L225/1 | - | W2_O18 octet offset |
| 154 | `0xf7800bfa` | 4152364026 | 4 | `c_advice` | L225/1 | - | W2_O18 octet offset |
| 155 | `0xf7800c06` | 4152364038 | 4 | `c_advice` | L225/1 | - | W2_O18 octet offset |
| 156 | `0xf7800c0a` | 4152364042 | 4 | `c_advice` | L225/1 | - | W2_O18 octet offset |
| 157 | `0xf7fffbf0` | 4160748528 | 4 | `c_advice` | L226/1 | - | W2_O18 octet offset |
| 158 | `0xf7fffbf4` | 4160748532 | 4 | `c_advice` | L226/1 | - | W2_O18 octet offset |
| 159 | `0xf7fffc00` | 4160748544 | 4 | `c_advice` | L226/1 | - | W2_O18 octet offset |
| 160 | `0xf7fffc04` | 4160748548 | 4 | `c_advice` | L226/1 | - | W2_O18 octet offset |
| 161 | `0xf8000bec` | 4160752620 | 4 | `c_advice` | L227/1 | - | W2_O18 octet offset |
| 162 | `0xf8000bf8` | 4160752632 | 4 | `c_advice` | L227/1 | - | W2_O18 octet offset |
| 163 | `0xf8000bfc` | 4160752636 | 4 | `c_advice` | L227/1 | - | W2_O18 octet offset |
| 164 | `0xf8000c08` | 4160752648 | 4 | `c_advice` | L227/1 | - | W2_O18 octet offset |
| 165 | `0xf8000c0c` | 4160752652 | 4 | `c_advice` | L227/1 | - | W2_O18 octet offset |
| 166 | `0xf9fe0000` | 4194172928 | 4 | `c_advice` | - | L91/1 | TR_DA[8] |
| 167 | `0xfac58d71` | 4207250801 | 4 | `c_advice` | L197/1 | - | R39_S18_ER17 |
| 168 | `0xfbcdc570` | 4224566640 | 4 | `c_advice` | L196/1 | - | R39_S18_EL17 |
| 169 | `0xfcccee0e` | 4241288718 | 4 | `c_advice` | L183/1 | - | R39_S18_AL14 |
| 170 | `0xfd400000` | 4248829952 | 4 | `c_advice` | - | L90/1 | TR_DA[4] |
| 171 | `0xfd400240` | 4248830528 | 4 | `c_advice` | - | L94/1 | TR_DE[4] |
| 172 | `0xfe24c323` | 4263822115 | 4 | `c_advice` | L168/1 | - | R39_CORE_W12 (w0) |
| 173 | `0xfef7c801` | 4277651457 | 4 | `c_advice` | - | L95/3 | TR_DE[9] |
| 174 | `0xffdfd000` | 4292857856 | 4 | `c_advice` | L158/1 | L106/3 | R39_DW12 / TR_DW6[0] |
| 175 | `0xffe00000` | 4292870144 | 4 | `c_advice` | - | L110/1 | OCT_PTS[4] |
| 176 | `0xffe00080` | 4292870272 | 4 | `c_advice` | - | L110/1 | OCT_PTS[5] |
| 177 | `0xffffe200` | 4294959616 | 4 | `c_advice` | - | L95/1 | TR_DE[8] |
| 178 | `0xfffffe01` | 4294966785 | 4 | `c_advice` | - | L90/1 | TR_DA[2] |
| 179 | `0xffffffff` | 4294967295 | 4 | `b_structural` | - | L167/11 | 32-bit all-ones mask / NO_OFF sentinel |
| 180 | `0x58c6104ea0e85e` | 24987571291482206 | 8 | `b_structural` | L51/1 | - | R39_G_WIN online window count (derived from EB LCB) |
| 181 | `0x2545f4914f6cdd1d` | 2685821657736338717 | 8 | `a_public` | - | L272/1 | xorshift64* standard multiplier (AppC PRNG) |
| 182 | `0x51a7c3d9e2b4f601` | 5883886778761672193 | 8 | `c_advice` | - | L3049/1 | PRNG seed-mix salt (conservatively classed as advice) |
| 183 | `0x9e3779b97f4a7c15` | 11400714819323198485 | 8 | `a_public` | - | L2563/1 | SplitMix64 golden-ratio increment (AppC PRNG) |

## 3c. Complete `AppC` `ab_256=15` Disjoint Object-Base Address Map & Pointer-Alias Table (`appc_mem_map_v6i.py`)
Complete disjoint 32B-aligned object-base address map covering ALL `51` file-scope static arrays, ALL `9` function-local `static const` tables, ALL `105` local stack arrays (`165` slots total), and `C_SCALARS` (`1,536 B`). Mapped total: `818,912 B` (`25,591` 256-bit words) `<= 1,048,576 B` (`32,768` words, `ab_256=15`, `229,664 B` / `7,177` words spare).

| Slot | Scope | Function | Line | Const | Type & Name | Bytes | Pad32 | `[base_byte, end_byte)` | `[base_w256, end_w256)` |
|---|---|---|---:|---|---|---:|---:|---|---|
| `C00` | `file_static` | `<file>` | 84 | `True` | `u32 K18[18]` | 72 | 96 | `[0,96)` | `[0,3)` |
| `C01` | `file_static` | `<file>` | 89 | `True` | `u32 TR_DA[10]` | 40 | 64 | `[96,160)` | `[3,5)` |
| `C02` | `file_static` | `<file>` | 93 | `True` | `u32 TR_DE[10]` | 40 | 64 | `[160,224)` | `[5,7)` |
| `C03` | `file_static` | `<file>` | 97 | `True` | `u32 TR_DXA[10]` | 40 | 64 | `[224,288)` | `[7,9)` |
| `C04` | `file_static` | `<file>` | 101 | `True` | `u32 TR_DXE[10]` | 40 | 64 | `[288,352)` | `[9,11)` |
| `C05` | `file_static` | `<file>` | 105 | `True` | `u32 TR_DW6[6]` | 24 | 32 | `[352,384)` | `[11,12)` |
| `C06` | `file_static` | `<file>` | 108 | `True` | `u32 OCT_PTS[8]` | 32 | 32 | `[384,416)` | `[12,13)` |
| `C07` | `file_static` | `<file>` | 179 | `False` | `u8 g_val[6122]` | 6,122 | 6,144 | `[416,6560)` | `[13,205)` |
| `C08` | `file_static` | `<file>` | 180 | `False` | `u16 g_level[6122]` | 12,244 | 12,256 | `[6560,18816)` | `[205,588)` |
| `C09` | `file_static` | `<file>` | 181 | `False` | `u16 g_pos[6122]` | 12,244 | 12,256 | `[18816,31072)` | `[588,971)` |
| `C10` | `file_static` | `<file>` | 182 | `False` | `u32 g_reason[6122]` | 24,488 | 24,512 | `[31072,55584)` | `[971,1737)` |
| `C11` | `file_static` | `<file>` | 183 | `False` | `u16 g_trail[6122]` | 12,244 | 12,256 | `[55584,67840)` | `[1737,2120)` |
| `C12` | `file_static` | `<file>` | 184 | `False` | `u16 g_heap[6122]` | 12,244 | 12,256 | `[67840,80096)` | `[2120,2503)` |
| `C13` | `file_static` | `<file>` | 185 | `False` | `u16 g_hpos[6122]` | 12,244 | 12,256 | `[80096,92352)` | `[2503,2886)` |
| `C14` | `file_static` | `<file>` | 186 | `False` | `u32 g_act[6122]` | 24,488 | 24,512 | `[92352,116864)` | `[2886,3652)` |
| `C15` | `file_static` | `<file>` | 187 | `False` | `u16 g_rep[6122]` | 12,244 | 12,256 | `[116864,129120)` | `[3652,4035)` |
| `C16` | `file_static` | `<file>` | 188 | `False` | `u16 g_alias_next[6122]` | 12,244 | 12,256 | `[129120,141376)` | `[4035,4418)` |
| `C17` | `file_static` | `<file>` | 189 | `False` | `u8 g_phase[766]` | 766 | 768 | `[141376,142144)` | `[4418,4442)` |
| `C18` | `file_static` | `<file>` | 190 | `False` | `u8 g_best_ph[766]` | 766 | 768 | `[142144,142912)` | `[4442,4466)` |
| `C19` | `file_static` | `<file>` | 191 | `False` | `u8 g_tgt_ph[766]` | 766 | 768 | `[142912,143680)` | `[4466,4490)` |
| `C20` | `file_static` | `<file>` | 192 | `False` | `u8 g_walk_ph[766]` | 766 | 768 | `[143680,144448)` | `[4490,4514)` |
| `C21` | `file_static` | `<file>` | 193 | `False` | `u8 g_walk_best[766]` | 766 | 768 | `[144448,145216)` | `[4514,4538)` |
| `C22` | `file_static` | `<file>` | 194 | `False` | `u8 g_seen[766]` | 766 | 768 | `[145216,145984)` | `[4538,4562)` |
| `C23` | `file_static` | `<file>` | 195 | `False` | `u8 g_lvmark[766]` | 766 | 768 | `[145984,146752)` | `[4562,4586)` |
| `C24` | `file_static` | `<file>` | 196 | `False` | `u8 g_p0_val[766]` | 766 | 768 | `[146752,147520)` | `[4586,4610)` |
| `C25` | `file_static` | `<file>` | 197 | `False` | `u8 g_p0_set[766]` | 766 | 768 | `[147520,148288)` | `[4610,4634)` |
| `C26` | `file_static` | `<file>` | 198 | `False` | `u8 g_r_seen[766]` | 766 | 768 | `[148288,149056)` | `[4634,4658)` |
| `C27` | `file_static` | `<file>` | 199 | `False` | `u8 g_lock_off[7125]` | 7,125 | 7,136 | `[149056,156192)` | `[4658,4881)` |
| `C28` | `file_static` | `<file>` | 201 | `False` | `u16 g_watch_head[12244]` | 24,488 | 24,512 | `[156192,180704)` | `[4881,5647)` |
| `C29` | `file_static` | `<file>` | 202 | `False` | `u16 g_arena[228000]` | 456,000 | 456,000 | `[180704,636704)` | `[5647,19897)` |
| `C30` | `file_static` | `<file>` | 203 | `False` | `u16 g_cl_list[16384]` | 32,768 | 32,768 | `[636704,669472)` | `[19897,20921)` |
| `C31` | `file_static` | `<file>` | 204 | `False` | `u16 g_bin_l0[3584]` | 7,168 | 7,168 | `[669472,676640)` | `[20921,21145)` |
| `C32` | `file_static` | `<file>` | 205 | `False` | `u16 g_bin_l1[3584]` | 7,168 | 7,168 | `[676640,683808)` | `[21145,21369)` |
| `C33` | `file_static` | `<file>` | 206 | `False` | `u16 g_bin_nxt[7168]` | 14,336 | 14,336 | `[683808,698144)` | `[21369,21817)` |
| `C34` | `file_static` | `<file>` | 207 | `False` | `u16 g_bin_head[12244]` | 24,488 | 24,512 | `[698144,722656)` | `[21817,22583)` |
| `C35` | `file_static` | `<file>` | 208 | `False` | `u16 g_tmp_cl[1032]` | 2,064 | 2,080 | `[722656,724736)` | `[22583,22648)` |
| `C36` | `file_static` | `<file>` | 209 | `False` | `u16 g_tmp_lbd_lvs[1032]` | 2,064 | 2,080 | `[724736,726816)` | `[22648,22713)` |
| `C37` | `file_static` | `<file>` | 210 | `False` | `u16 g_ant[520]` | 1,040 | 1,056 | `[726816,727872)` | `[22713,22746)` |
| `C38` | `file_static` | `<file>` | 211 | `False` | `u16 g_min_ant[520]` | 1,040 | 1,056 | `[727872,728928)` | `[22746,22779)` |
| `C39` | `file_static` | `<file>` | 212 | `False` | `u16 g_seen_list[2048]` | 4,096 | 4,096 | `[728928,733024)` | `[22779,22907)` |
| `C40` | `file_static` | `<file>` | 213 | `False` | `u16 g_min_stk[256]` | 512 | 512 | `[733024,733536)` | `[22907,22923)` |
| `C41` | `file_static` | `<file>` | 214 | `False` | `u8 g_shk_mark[766]` | 766 | 768 | `[733536,734304)` | `[22923,22947)` |
| `C42` | `file_static` | `<file>` | 215 | `False` | `u16 g_shk_seen[256]` | 512 | 512 | `[734304,734816)` | `[22947,22963)` |
| `C43` | `file_static` | `<file>` | 216 | `False` | `u16 g_shk_ant[520]` | 1,040 | 1,056 | `[734816,735872)` | `[22963,22996)` |
| `C44` | `file_static` | `<file>` | 220 | `False` | `u16 g_ref_head[6123]` | 12,246 | 12,256 | `[735872,748128)` | `[22996,23379)` |
| `C45` | `file_static` | `<file>` | 221 | `False` | `u16 g_ref_data[27008]` | 54,016 | 54,016 | `[748128,802144)` | `[23379,25067)` |
| `C46` | `file_static` | `<file>` | 223 | `False` | `u32 g_eq_dcols[60]` | 240 | 256 | `[802144,802400)` | `[25067,25075)` |
| `C47` | `file_static` | `<file>` | 233 | `False` | `u16 g_dyn_lits[48]` | 96 | 96 | `[802400,802496)` | `[25075,25078)` |
| `C48` | `file_static` | `<file>` | 238 | `False` | `u16 g_confl_lits[128]` | 256 | 256 | `[802496,802752)` | `[25078,25086)` |
| `C49` | `file_static` | `<file>` | 240 | `False` | `u16 g_r_buf[256]` | 512 | 512 | `[802752,803264)` | `[25086,25102)` |
| `C50` | `file_static` | `<file>` | 252 | `False` | `u32 g_o18_tbl[64][8]` | 2,048 | 2,048 | `[803264,805312)` | `[25102,25166)` |
| `C51` | `local_static` | `prop_eq_add_col` | 819 | `True` | `u8 ADD_IS_E[7]` | 7 | 32 | `[805312,805344)` | `[25166,25167)` |
| `C52` | `local_static` | `prop_eq_add_col` | 820 | `True` | `u32 ADD_R[7]` | 28 | 32 | `[805344,805376)` | `[25167,25168)` |
| `C53` | `local_static` | `prop_eq_wlin_k` | 1085 | `True` | `u8 IDX[6][3]` | 18 | 32 | `[805376,805408)` | `[25168,25169)` |
| `C54` | `local_static` | `prop_eq_wlin_k` | 1089 | `True` | `i32 RHS[6]` | 24 | 32 | `[805408,805440)` | `[25169,25170)` |
| `C55` | `local_static` | `build_refs` | 1264 | `True` | `u8 AE[7]` | 7 | 32 | `[805440,805472)` | `[25170,25171)` |
| `C56` | `local_static` | `build_refs` | 1265 | `True` | `u32 AR[7]` | 28 | 32 | `[805472,805504)` | `[25171,25172)` |
| `C57` | `local_static` | `build_refs` | 1357 | `True` | `u8 IDX[6][3]` | 18 | 32 | `[805504,805536)` | `[25172,25173)` |
| `C58` | `local_static` | `solve_seed` | 2601 | `True` | `u32 FX_R[9]` | 36 | 64 | `[805536,805600)` | `[25173,25175)` |
| `C59` | `local_static` | `solve_seed` | 2602 | `True` | `u8 FX_E[9]` | 9 | 32 | `[805600,805632)` | `[25175,25176)` |
| `C60` | `local_stack` | `prop_eq_add_col` | 825 | `False` | `term_t ts[6]` | 72 | 96 | `[805632,805728)` | `[25176,25179)` |
| `C61` | `local_stack` | `prop_eq_t2_col` | 838 | `False` | `term_t ts[12]` | 144 | 160 | `[805728,805888)` | `[25179,25184)` |
| `C62` | `local_stack` | `prop_eq_dt2_col` | 875 | `False` | `term_t ts[22]` | 264 | 288 | `[805888,806176)` | `[25184,25193)` |
| `C63` | `local_stack` | `prop_eq_dt1_col` | 889 | `False` | `term_t ts[22]` | 264 | 288 | `[806176,806464)` | `[25193,25202)` |
| `C64` | `local_stack` | `prop_eq_g17_col` | 903 | `False` | `term_t ts[14]` | 168 | 192 | `[806464,806656)` | `[25202,25208)` |
| `C65` | `local_stack` | `prop_eq_erng_col` | 1042 | `False` | `u16 lits[10]` | 20 | 32 | `[806656,806688)` | `[25208,25209)` |
| `C66` | `local_stack` | `prop_eq_wlin_k` | 1092 | `False` | `term_t ts[3]` | 36 | 64 | `[806688,806752)` | `[25209,25211)` |
| `C67` | `local_stack` | `prop_eq_woct_col` | 1103 | `False` | `term_t ts[5]` | 60 | 64 | `[806752,806816)` | `[25211,25213)` |
| `C68` | `local_stack` | `prop_eq_maj17_col` | 1131 | `False` | `term_t ts[12]` | 144 | 160 | `[806816,806976)` | `[25213,25218)` |
| `C69` | `local_stack` | `prop_eq_dt1_17_col` | 1140 | `False` | `term_t ts[14]` | 168 | 192 | `[806976,807168)` | `[25218,25224)` |
| `C70` | `local_stack` | `prop_eq_g16_col` | 1154 | `False` | `term_t ts[14]` | 168 | 192 | `[807168,807360)` | `[25224,25230)` |
| `C71` | `local_stack` | `prop_eq_g16p_col` | 1178 | `False` | `term_t ts[5]` | 60 | 64 | `[807360,807424)` | `[25230,25232)` |
| `C72` | `local_stack` | `prop_eq_g16d_col` | 1190 | `False` | `term_t ts[12]` | 144 | 160 | `[807424,807584)` | `[25232,25237)` |
| `C73` | `local_stack` | `reduce_db` | 1697 | `False` | `u32 lbd_cnt[32]` | 128 | 128 | `[807584,807712)` | `[25237,25241)` |
| `C74` | `local_stack` | `shrink_clause_blocks` | 1952 | `False` | `u32 lv_done[64]` | 256 | 256 | `[807712,807968)` | `[25241,25249)` |
| `C75` | `local_stack` | `verify_solution` | 2455 | `False` | `u32 aL[14]` | 56 | 64 | `[807968,808032)` | `[25249,25251)` |
| `C76` | `local_stack` | `verify_solution` | 2455 | `False` | `u32 eL[14]` | 56 | 64 | `[808032,808096)` | `[25251,25253)` |
| `C77` | `local_stack` | `verify_solution` | 2455 | `False` | `u32 aR[14]` | 56 | 64 | `[808096,808160)` | `[25253,25255)` |
| `C78` | `local_stack` | `verify_solution` | 2455 | `False` | `u32 eR[14]` | 56 | 64 | `[808160,808224)` | `[25255,25257)` |
| `C79` | `local_stack` | `verify_solution` | 2487 | `False` | `u32 eR[12]` | 48 | 64 | `[808224,808288)` | `[25257,25259)` |
| `C80` | `local_stack` | `verify_solution` | 2487 | `False` | `u32 eL[12]` | 48 | 64 | `[808288,808352)` | `[25259,25261)` |
| `C81` | `local_stack` | `verify_solution` | 2488 | `False` | `u32 aR[12]` | 48 | 64 | `[808352,808416)` | `[25261,25263)` |
| `C82` | `local_stack` | `verify_solution` | 2488 | `False` | `u32 aL[12]` | 48 | 64 | `[808416,808480)` | `[25263,25265)` |
| `C83` | `local_stack` | `enqueue_add_xor_units` | 2507 | `False` | `u8 fwd[33]` | 33 | 64 | `[808480,808544)` | `[25265,25267)` |
| `C84` | `local_stack` | `enqueue_add_xor_units` | 2507 | `False` | `u8 bwd[33]` | 33 | 64 | `[808544,808608)` | `[25267,25269)` |
| `C85` | `local_stack` | `p2_eq_sum_diff` | 2911 | `False` | `u16 cols[32][24]` | 1,536 | 1,536 | `[808608,810144)` | `[25269,25317)` |
| `C86` | `local_stack` | `p2_eq_sum_diff` | 2912 | `False` | `u32 cnt[32]` | 128 | 128 | `[810144,810272)` | `[25317,25321)` |
| `C87` | `local_stack` | `r39_appc_repair_r8_11` | 2986 | `False` | `u32 e8[32]` | 128 | 128 | `[810272,810400)` | `[25321,25325)` |
| `C88` | `local_stack` | `r39_appc_repair_r8_11` | 2986 | `False` | `u32 e9[32]` | 128 | 128 | `[810400,810528)` | `[25325,25329)` |
| `C89` | `local_stack` | `r39_appc_repair_r8_11` | 2986 | `False` | `u32 e10[32]` | 128 | 128 | `[810528,810656)` | `[25329,25333)` |
| `C90` | `local_stack` | `r39_appc_repair_r8_11` | 2986 | `False` | `u32 e8R[32]` | 128 | 128 | `[810656,810784)` | `[25333,25337)` |
| `C91` | `local_stack` | `r39_appc_repair_r8_11` | 2986 | `False` | `u32 e9R[32]` | 128 | 128 | `[810784,810912)` | `[25337,25341)` |
| `C92` | `local_stack` | `r39_appc_repair_r8_11` | 2986 | `False` | `u32 e10R[32]` | 128 | 128 | `[810912,811040)` | `[25341,25345)` |
| `C93` | `local_stack` | `r39_appc_repair_r8_11` | 2987 | `False` | `u32 e7[32]` | 128 | 128 | `[811040,811168)` | `[25345,25349)` |
| `C94` | `local_stack` | `r39_appc_repair_r8_11` | 2987 | `False` | `u32 e6[32]` | 128 | 128 | `[811168,811296)` | `[25349,25353)` |
| `C95` | `local_stack` | `r39_appc_repair_r8_11` | 2987 | `False` | `u32 w11[32]` | 128 | 128 | `[811296,811424)` | `[25353,25357)` |
| `C96` | `local_stack` | `r39_appc_repair_r8_11` | 2987 | `False` | `u32 a6[32]` | 128 | 128 | `[811424,811552)` | `[25357,25361)` |
| `C97` | `local_stack` | `r39_appc_repair_r8_11` | 2987 | `False` | `u32 a5[32]` | 128 | 128 | `[811552,811680)` | `[25361,25365)` |
| `C98` | `local_stack` | `r39_appc_repair_r8_11` | 2987 | `False` | `u32 a4[32]` | 128 | 128 | `[811680,811808)` | `[25365,25369)` |
| `C99` | `local_stack` | `r39_appc_repair_r8_11` | 2988 | `False` | `u32 c11v[32]` | 128 | 128 | `[811808,811936)` | `[25369,25373)` |
| `C100` | `local_stack` | `r39_appc_repair_r8_11` | 2988 | `False` | `u32 c11Rv[32]` | 128 | 128 | `[811936,812064)` | `[25373,25377)` |
| `C101` | `local_stack` | `r39_appc_repair_r8_11` | 2988 | `False` | `u32 c12v[32]` | 128 | 128 | `[812064,812192)` | `[25377,25381)` |
| `C102` | `local_stack` | `r39_appc_repair_r8_11` | 2988 | `False` | `u32 c12Rv[32]` | 128 | 128 | `[812192,812320)` | `[25381,25385)` |
| `C103` | `local_stack` | `r39_appc_repair_r8_11` | 2988 | `False` | `u32 a7v[32]` | 128 | 128 | `[812320,812448)` | `[25385,25389)` |
| `C104` | `local_stack` | `r39_appc_repair_r8_11` | 2988 | `False` | `u32 a8v[32]` | 128 | 128 | `[812448,812576)` | `[25389,25393)` |
| `C105` | `local_stack` | `r39_appc_repair_r8_11` | 3002 | `False` | `u16 s1_e8[32]` | 64 | 64 | `[812576,812640)` | `[25393,25395)` |
| `C106` | `local_stack` | `r39_appc_repair_r8_11` | 3002 | `False` | `u16 s1_e8R[32]` | 64 | 64 | `[812640,812704)` | `[25395,25397)` |
| `C107` | `local_stack` | `r39_appc_repair_r8_11` | 3002 | `False` | `u16 s1_e9[32]` | 64 | 64 | `[812704,812768)` | `[25397,25399)` |
| `C108` | `local_stack` | `r39_appc_repair_r8_11` | 3002 | `False` | `u16 s1_e9R[32]` | 64 | 64 | `[812768,812832)` | `[25399,25401)` |
| `C109` | `local_stack` | `r39_appc_repair_r8_11` | 3002 | `False` | `u16 s1_e10[32]` | 64 | 64 | `[812832,812896)` | `[25401,25403)` |
| `C110` | `local_stack` | `r39_appc_repair_r8_11` | 3002 | `False` | `u16 s1_e10R[32]` | 64 | 64 | `[812896,812960)` | `[25403,25405)` |
| `C111` | `local_stack` | `r39_appc_repair_r8_11` | 3003 | `False` | `u16 ch10L[32]` | 64 | 64 | `[812960,813024)` | `[25405,25407)` |
| `C112` | `local_stack` | `r39_appc_repair_r8_11` | 3003 | `False` | `u16 ch10R[32]` | 64 | 64 | `[813024,813088)` | `[25407,25409)` |
| `C113` | `local_stack` | `r39_appc_repair_r8_11` | 3003 | `False` | `u16 ch11L[32]` | 64 | 64 | `[813088,813152)` | `[25409,25411)` |
| `C114` | `local_stack` | `r39_appc_repair_r8_11` | 3003 | `False` | `u16 ch11R[32]` | 64 | 64 | `[813152,813216)` | `[25411,25413)` |
| `C115` | `local_stack` | `r39_appc_repair_r8_11` | 3004 | `False` | `u16 ch12L[32]` | 64 | 64 | `[813216,813280)` | `[25413,25415)` |
| `C116` | `local_stack` | `r39_appc_repair_r8_11` | 3004 | `False` | `u16 ch12R[32]` | 64 | 64 | `[813280,813344)` | `[25415,25417)` |
| `C117` | `local_stack` | `r39_appc_repair_r8_11` | 3004 | `False` | `u16 ch13L[32]` | 64 | 64 | `[813344,813408)` | `[25417,25419)` |
| `C118` | `local_stack` | `r39_appc_repair_r8_11` | 3004 | `False` | `u16 ch13R[32]` | 64 | 64 | `[813408,813472)` | `[25419,25421)` |
| `C119` | `local_stack` | `r39_appc_repair_r8_11` | 3004 | `False` | `u16 m9L[32]` | 64 | 64 | `[813472,813536)` | `[25421,25423)` |
| `C120` | `local_stack` | `r39_appc_repair_r8_11` | 3004 | `False` | `u16 m8L[32]` | 64 | 64 | `[813536,813600)` | `[25423,25425)` |
| `C121` | `local_stack` | `r39_appc_repair_r8_11` | 3005 | `False` | `u16 l_e7[32]` | 64 | 64 | `[813600,813664)` | `[25425,25427)` |
| `C122` | `local_stack` | `r39_appc_repair_r8_11` | 3005 | `False` | `u16 l_w11[32]` | 64 | 64 | `[813664,813728)` | `[25427,25429)` |
| `C123` | `local_stack` | `r39_appc_repair_r8_11` | 3005 | `False` | `u16 l_e9[32]` | 64 | 64 | `[813728,813792)` | `[25429,25431)` |
| `C124` | `local_stack` | `r39_appc_repair_r8_11` | 3005 | `False` | `u16 l_a5[32]` | 64 | 64 | `[813792,813856)` | `[25431,25433)` |
| `C125` | `local_stack` | `r39_appc_repair_r8_11` | 3005 | `False` | `u16 l_e8[32]` | 64 | 64 | `[813856,813920)` | `[25433,25435)` |
| `C126` | `local_stack` | `r39_appc_repair_r8_11` | 3005 | `False` | `u16 l_a4[32]` | 64 | 64 | `[813920,813984)` | `[25435,25437)` |
| `C127` | `local_stack` | `r39_appc_repair_r8_11` | 3005 | `False` | `u16 r9_dch[32]` | 64 | 64 | `[813984,814048)` | `[25437,25439)` |
| `C128` | `local_stack` | `appc_step_r` | 3117 | `False` | `u32 st[5]` | 20 | 32 | `[814048,814080)` | `[25439,25440)` |
| `C129` | `local_stack` | `appc_step_r` | 3118 | `False` | `u32 st[1]` | 4 | 32 | `[814080,814112)` | `[25440,25441)` |
| `C130` | `local_stack` | `appc_chk_r8_19_full` | 3129 | `False` | `u32 aL[8]` | 32 | 32 | `[814112,814144)` | `[25441,25442)` |
| `C131` | `local_stack` | `appc_chk_r8_19_full` | 3153 | `False` | `u32 aL[3]` | 12 | 32 | `[814144,814176)` | `[25442,25443)` |
| `C132` | `local_stack` | `appc_chk_r8_19_full` | 3153 | `False` | `u32 aL[3]` | 12 | 32 | `[814176,814208)` | `[25443,25444)` |
| `C133` | `local_stack` | `appc_chk_r8_19_full` | 3162 | `False` | `u32 bpos[32]` | 128 | 128 | `[814208,814336)` | `[25444,25448)` |
| `C134` | `local_stack` | `appc_chk_r8_19_full` | 3180 | `False` | `u32 L[8]` | 32 | 32 | `[814336,814368)` | `[25448,25449)` |
| `C135` | `local_stack` | `appc_chk_r8_19_full` | 3181 | `False` | `u32 R[8]` | 32 | 32 | `[814368,814400)` | `[25449,25450)` |
| `C136` | `local_stack` | `appc_chk_r8_19_full` | 3186 | `False` | `u32 wL[6]` | 24 | 32 | `[814400,814432)` | `[25450,25451)` |
| `C137` | `local_stack` | `appc_chk_r8_19_full` | 3187 | `False` | `u32 dW[6]` | 24 | 32 | `[814432,814464)` | `[25451,25452)` |
| `C138` | `local_stack` | `appc_fill_spine` | 3215 | `False` | `u32 aL[8]` | 32 | 32 | `[814464,814496)` | `[25452,25453)` |
| `C139` | `local_stack` | `appc_fill_spine` | 3221 | `False` | `u32 L[8]` | 32 | 32 | `[814496,814528)` | `[25453,25454)` |
| `C140` | `local_stack` | `appc_fill_spine` | 3222 | `False` | `u32 R[8]` | 32 | 32 | `[814528,814560)` | `[25454,25455)` |
| `C141` | `local_stack` | `appc_fill_spine` | 3227 | `False` | `u32 wL[6]` | 24 | 32 | `[814560,814592)` | `[25455,25456)` |
| `C142` | `local_stack` | `appc_fill_spine` | 3228 | `False` | `u32 dW[6]` | 24 | 32 | `[814592,814624)` | `[25456,25457)` |
| `C143` | `local_stack` | `r39_appc_vrf_g` | 3275 | `False` | `u32 all_d[144]` | 576 | 576 | `[814624,815200)` | `[25457,25475)` |
| `C144` | `local_stack` | `r39_appc_vrf_g` | 3275 | `False` | `u32 all_s1[144]` | 576 | 576 | `[815200,815776)` | `[25475,25493)` |
| `C145` | `local_stack` | `appc_extend_o18` | 3331 | `False` | `u32 w[14]` | 56 | 64 | `[815776,815840)` | `[25493,25495)` |
| `C146` | `local_stack` | `appc_extend_o18` | 3344 | `False` | `u32 stk_b[34]` | 136 | 160 | `[815840,816000)` | `[25495,25500)` |
| `C147` | `local_stack` | `appc_extend_o18` | 3344 | `False` | `u32 stk_w[34]` | 136 | 160 | `[816000,816160)` | `[25500,25505)` |
| `C148` | `local_stack` | `appc_extend_o18` | 3344 | `False` | `u32 stk_cl[34]` | 136 | 160 | `[816160,816320)` | `[25505,25510)` |
| `C149` | `local_stack` | `appc_extend_o18` | 3344 | `False` | `u32 stk_cr[34]` | 136 | 160 | `[816320,816480)` | `[25510,25515)` |
| `C150` | `local_stack` | `appc_extend_o18` | 3344 | `False` | `u32 stk_nx[34]` | 136 | 160 | `[816480,816640)` | `[25515,25520)` |
| `C151` | `local_stack` | `appc_extend_o18` | 3345 | `False` | `u32 w17_list[64]` | 256 | 256 | `[816640,816896)` | `[25520,25528)` |
| `C152` | `local_stack` | `appc_extend_o18` | 3368 | `False` | `u32 mems[8]` | 32 | 32 | `[816896,816928)` | `[25528,25529)` |
| `C153` | `local_stack` | `appc_extend_o18` | 3399 | `False` | `u32 mems[8]` | 32 | 32 | `[816928,816960)` | `[25529,25530)` |
| `C154` | `local_stack` | `r39_appc_discover_advice_v6e` | 3431 | `False` | `u32 a4_7[4]` | 16 | 32 | `[816960,816992)` | `[25530,25531)` |
| `C155` | `local_stack` | `r39_appc_discover_advice_v6e` | 3431 | `False` | `u32 e8_11[4]` | 16 | 32 | `[816992,817024)` | `[25531,25532)` |
| `C156` | `local_stack` | `r39_appc_discover_advice_v6e` | 3431 | `False` | `u32 w12_17[6]` | 24 | 32 | `[817024,817056)` | `[25532,25533)` |
| `C157` | `local_stack` | `r39_appc_discover_advice_v6e` | 3437 | `False` | `u32 a8_11[4]` | 16 | 32 | `[817056,817088)` | `[25533,25534)` |
| `C158` | `local_stack` | `r39_appc_discover_advice_v6e` | 3437 | `False` | `u32 e12_14[3]` | 12 | 32 | `[817088,817120)` | `[25534,25535)` |
| `C159` | `local_stack` | `r39_appc_discover_advice_v6e` | 3437 | `False` | `u32 a4_6[3]` | 12 | 32 | `[817120,817152)` | `[25535,25536)` |
| `C160` | `local_stack` | `r39_appc_discover_advice_v6e` | 3437 | `False` | `u32 e8_10[3]` | 12 | 32 | `[817152,817184)` | `[25536,25537)` |
| `C161` | `local_stack` | `r39_appc_discover_advice_v6e` | 3437 | `False` | `u32 w12_14[3]` | 12 | 32 | `[817184,817216)` | `[25537,25538)` |
| `C162` | `local_stack` | `r39_appc_discover_advice_v6e` | 3438 | `False` | `u32 aL[8]` | 32 | 32 | `[817216,817248)` | `[25538,25539)` |
| `C163` | `local_stack` | `r39_appc_discover_advice_v6e` | 3444 | `False` | `u32 L[8]` | 32 | 32 | `[817248,817280)` | `[25539,25540)` |
| `C164` | `local_stack` | `r39_appc_discover_advice_v6e` | 3455 | `False` | `u32 o18_tmp[18]` | 72 | 96 | `[817280,817376)` | `[25540,25543)` |
| `C_SCALARS` | `file_static` | `<file>` | -- | `false` | All file-scope scalars (`g_cd_*`, `g_cnt`, `g_rng`, `g_dirty`, tops) | 1,536 | 1,536 | `[817376,818912)` | `[25543,25591)` |

### Complete Pointer-Dereference Alias Table (`r39_appc_v6i.c`, all 46 pointer decl/param lines)

| Line(s) | Function / Scope | Pointer Expression | Target Object Slot(s) | Bounds Enforcement |
|---|---|---|---|---|
| `L62,L67` | `appc_memset_u8`, `appc_memcpy_u8` | `u8 *dst`, `const u8 *src` | `g_ref_head`, `g_lock_off`, `lbd_cnt`, `g_walk_ph/best`, `g_tgt_ph`, `g_phase`, `g_best_ph`, `g_p0_set`, `g_val`, `g_level`, `g_reason`, `g_seen`, `g_lvmark`, `g_r_seen`, `C_SCALARS(g_cnt)` | Explicit `n <= sizeof(target)`, charges `g_cd_mem` `n` (`memset`) or `2*n` (`memcpy`), sets `g_cd_abort=1` |
| `L72,L255` | `appc_d_chg`, `sat_add` | `u64 *cd`, `u64 *p` | `C_SCALARS` (`g_cd_mem`, `g_cd_alu`, `g_cnt.*`) or caller stack `local_cd` (`L3266`) | Fail-closed saturation latches `g_cd_abort=1` for `g_cd_mem`/`g_cd_alu` |
| `L266-L268` | `get_bit`, `set_bit`, `clr_bit` | `const u8 *a`, `u8 *a` | `g_phase`, `g_best_ph`, `g_tgt_ph`, `g_walk_ph/best`, `g_p0_set`, `g_seen`, `g_lvmark`, `g_r_seen` | Caller index `i < NG_VARS`; `i>>3 < BIT_BYTES` |
| `L749` | `add_diff_pair` | `term_t *ts`, `i32 *rhs` | Caller local stack `term_t` array + local `i32 rhs` | Bounded by `nt < 64` term buffer |
| `L925` | `check_word_known` | `u32 *out` | Caller local stack `u32` scalar | Single scalar write |
| `L1017` | `prop_clause_small` | `const u16 *lits` | Caller local stack `u16` literal slice | `0 <= i < n` inside caller array |
| `L1242,L1255` | `emit_ref`, `build_refs` | `u32 *cur = (u32 *)g_arena` | `g_arena` (`456,000 B`, reused during one-time `build_refs()`) | `cur[i] < g_ref_used <= REF_CAP=27,008`; covered by `BUILD_REFS_PAD=1,048,576` |
| `L1473,L1484,L1503,L1678,L1756,L1783,L1789,L1791,L1833,L1911,L2044,L2088,L2245,L2267,L2294` | `watch_unlink`, `relink_arena_watches`, `add_learnt`, `reduce_db`, `propagate`, `reason_lits_gen`, `analyze`, `walk_phase`, `vivify_slice` | `u16 *c`, `*cc`, `*sc`, `*src`, `*dst`, `*pc` | `g_arena[0..227999]` (`456,000 B`) | `off < g_arena_top <= ARENA_SZ=228,000`; `appc_mem_tick` + `sat_add` |
| `L1616,L1671,L2037` | `add_bin`, `add_learnt`, `analyze` | `u32 *out_added`, `const u16 *lits`, `u32 *out_bt_lvl`, `u32 *out_lbd` | Caller local stack scalars / literal buffer | `len <= g_learnt_len <= MAX_LITS`; scalar outputs |
| `L2823,L2909,L3027-L3031,L3035,L3044-L3045` | `p2_cl`, `p2_eq_sum_diff`, `r39_appc_repair_r8_11` | `p2_cnf_t *c`, `const u16 *lits`, `const u16 *const *lp/ln` | Local stack `p2_cnf_t` + local 32-bit wire arrays (`s1_e8R`, `r9_dch`, `ch*`, `l_*`, `m*L`) | `np <= 4`, `nn <= 2`, fixed `32`-bit arrays; `appc_mem_tick` in `p2_eq_sum_diff` |
| `L3123,L3253,L3264,L3266,L3323,L3422` | `appc_chk_r8_19_full`, `r39_appc_d_chg_test`, `r39_appc_vrf_g`, `appc_extend_o18`, `r39_appc_discover_advice_v6e` | `const appc_trail_t *tr`, `appc_spine_t *sp/out_sp`, `u32 out_o18[18]`, `u64 *out_used/*cd_used/*out_mem_used/*out_alu_used`, `u32 *out_fail/*out_octets` | Caller structs (`C_SCALARS` / caller stack) | Fixed struct fields / `APPC_N_OCT=18` / single scalar outputs |

## 4. First-Principles Tail Derivation, Overlap Reserve, Cantelli+Poisson Abort Bound & Maurer-Pontil EB LCB
- `W600_16 = [600, 512, 345, 345, 344, 256, 256, 256, 341, 341, 340, 340, 272, 272, 272, 272]`, `cls[0..5]` exact 32/32 mod `2^32` (`verify_r39_v6i_tail.py`).
- First-principles `TAU = 67.714977568816` (`r0 = 10,220,925 / 2^91`); full `3 x 110 = 330` `(dx19, dx20)` sweep: `off19 = 0` exact, `off20 = 4.778840e-16` (`0.0253%` of `on_sum`, conservative). `OVHI = 60.7` (`phi = 2^-60.7`): `ov_ex = 6.674e-20 < ov = 100 * 2^-70 = 8.470e-20` (`1.27x` reserve). `2^-32 * phi` is an extra conservative correlation reserve beyond triangular `w18..w26` independence (NOT a theorem for arbitrary correlated pairs).
- Truncated-score Maurer-Pontil EB LCB (`n=1024`, `delta=1/1600`, `M_SCORE=5500` > max `5399.81`): `mean(Y)=5046.355241`, `sd(Y)=120.052378`, `eps_mp<=116.320830`, strict `ROUND_FLOOR` `mu_lcb_mp=4930.034410` (informational Markov-product cross-check: `lo_m=3005226095446`, `mu_lcb_geom=5008.710159`).
- Live Bonferroni 30-counter abort bound: all 29 high-count counters have exact embedded skew with `max(|skew|) = 0.133615 <= 0.134` (`sd_fac=1.103578`, `wh=839.9808`, `Z_CI=4.30`, `ci_fail_tot=5.105e-04 <= 0.001`). `g1` (`sum=892`, `var=0.9179`, `max=5`): exact Garwood Poisson `lam_hi/SW=0.998478`, `Pr[Pois>=64]=2.675e-90` vs Cantelli `2.816e-04`; `max` gives `p_abort_adj30=0.019371`.
- Conditional algorithmic success & separate analysis reliability: `mu_eff=4823.493910`, `p_succ_target=0.39070`, `G_WIN=24987571291482206`, `p_succ_cond = 1 - exp(-G_WIN * p_w) = 0.3907000000 >= 0.39070 > 0.39` (algorithmic collision probability conditional on `H1`, `H4`, `H6`, and `H8`: true `mu_Y >= 4930.034410` and true `p_abort <= 0.019371`). Reported separately (NOT multiplied into algorithmic `success_probability`): empirical-Bernstein failure tolerance `delta_EB = 1/1600 = 0.000625` and Bonferroni CI failure tolerance `delta_CI = 0.001` (actual `ci_fail_tot = 5.105e-04 <= 0.001`; combined tolerance `0.001625`). Zero double-counting of `1 - p_abort`.
## 5. Online Categories & Exact Zero-`H9` Formulas
- `INT1_XOR_PER_SW=172657443612` (= `g1=134322225948 + INT2_CLAW_G1=5425201152 + INT4_CLAW_G1=32910016512`), incl. `w2_maj=128`, `w2_ch=96`, conservative `s18 L539 <= 352 <= 544`, `s3_sol L676` 2-const `maj <= 32 <= 96`, `f10 L695` `AU_ADD=552`, and `int1_g1_verify` = `53,000` base + `6,240` verify ALU = `59,240` g1/hit (`1,314` a32/hit, `66` dec/hit). Explicit zero `int8_add` and zero `b64()`/`sub64` in `AppA`; `w2_item16_t` == `40 B` (`10 u32` exact: `32 B w=256 + 8 B w=64`).
- `INT8_PER_SW=6854697350` (`claw_base=5502345216`, `dtc_all_w=1352352134`). `INT16_PER_SW=1143021568`. `ADD32_PER_SW=183370561`.
### Section 5b. Exact `dt_car==0` Base vs Shared `dt_car==1` Carry Branch (4-Window Verification)
In `w2_sweep_claw()` (`r39_w2_pkg_v6i.c:1902-2002`) each claw executes `18 * 2 = 36` `(oi, ot)` steps calling `w2_run_dt_dr()` (`:1788-1900`) on four families: `R1 (W=8, is_j=0, nb9=2)`, `J1 (W=4, is_j=1, nb9=1)`, `R0 (W=4, is_j=0, nb9=2)`, and `J0 (W=2, is_j=1, nb9=1)`. The first `b9` loop runs unconditionally on every call (`dt_car`-independent base), giving exact per-claw maxima `int2_claw = 18*10 + 36*(8+113) = 4,536`, `int4_claw = 24 + 18*53 + 36*(16+3*113) = 13,758`, and `int8_claw = 3 + 18*43 + 36*(8+2*113) = 9,201` (zero dependence on measured mean). The second `b9` loop (`:1871-1897`) runs IF AND ONLY IF `dt_car == 1`, guarded 1-to-1 by the shared `W2_LFSR_TICK(..., s2_dtc_t)` (`:1800`, capped at `CAP_S2DTC = 5,983,859`). Letting `t_R1 + t_J1 + t_R0 + t_J0 == s2_dtc_t <= CAP_S2DTC`, the exact worst-case cost of the `if (dt_car)` body is `<= 1,808 * s2_dtc_t <= 226 * xor[8] * CAP_S2DTC = 10,818,817,072` g1, billed strictly by `int8_dtc`.
| Window Seed | Claws | `s2_dtc_t` | `pair_max` | `g2_base` max (`ov`) | `g4_base` max (`ov`) | `g8_base` max (`ov`) | `dtc` max `R1/J1/R0/J0` ops | max g1-eq/tick (`ov>1808`) | `dtc` g1-eq vs `1808*s2_dtc_t` | `all_g1eq` vs `93,172,796,464` |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| `243f6a8885a308d3` | 558,883 | 5,035,706 | 76 | 4,536 (0) | 13,753 (0) | 9,201 (0) | 222/111/222/111 | 1,776 (0) | 3,982,306,262 / 9,104,556,448 | 77,618,192,708 |
| `13198a2e03707344` | 557,626 | 5,040,532 | 76 | 4,536 (0) | 13,753 (0) | 9,201 (0) | 222/111/222/111 | 1,776 (0) | 3,977,740,942 / 9,113,281,856 | 77,446,613,194 |
| `a4093822299f31d0` | 558,317 | 5,009,387 | 76 | 4,536 (0) | 13,753 (0) | 9,201 (0) | 222/111/222/111 | 1,776 (0) | 3,961,577,104 / 9,056,971,696 | 77,518,785,894 |
| `082efa98ec4e6c89` | 559,769 | 5,050,446 | 76 | 4,536 (0) | 13,753 (0) | 9,201 (0) | 222/111/222/111 | 1,776 (0) | 3,993,180,660 / 9,131,206,368 | 77,751,654,114 |
All 12/12 split identities (`gW_base + gW_dtc == st.s2_gW`) and all 4/4 tick identities (`R1+J1+R0+J0 == s2_dtc_t`) hold exactly across `2,234,595` claws, `20,136,071` `dtc` ticks, and `512,854,860` `w2_run_u14b_pair` calls (`ab=0`, `found=0`).
- `FL_BUF_WRITE_LO` / `FL_BUF_WRITE_HI` (`ab=4`, `CAP_PUSH=847872`): `write(w=256)=12318`, `write(w=64)=3102`.
- `FL_BUF_READ_LO` / `FL_BUF_READ_HI` (`ab=4`, `CAP_PUSH=847872`): `read(w=256)=11520`, `read(w=64)=2880` (total read muxing `12,209,356,800 g/SW`).
- `ST_ZERO_WRITE` (`store(ab_256=5, w=64)`, `101` iterations/SW): `sizeof(w2_stats_t)=808 B = 101 u64 = 26 <= 32` aligned 256-bit words (`ab_256=5`, `1,024 B >= 808 B`), billed at exact `collision-gates-v3` `store(ab_256=5, w=64) = 125,195` g/iter (incl. subword address, alignment, preservation mask, RMW, control) = **`12,644,695 g/SW`**, plus `102*31=3,162 g1`, `101 a32`, `111 dec`, and `576` WE bits for the 9 unconditional entry resets.
- `RNG_DRAWS`: `G_WIN * 2` (`independent_uniform_random256`, `0 g/draw`). `TARGET_COMPRESSIONS`: `G_WIN * 64` (Block-1 confirmation only, `N_39=67133`, `D_39=59073`).
### Section 5c. Exact `v6i` Memory, Subword & `subtract[64]` Lowering Derivations
- `PREPROC_DISC_CD_MEM`: `M_OFF = 16 * 64 * 2^44 + 1048576 + 8388608 = 18,014,398,518,919,168`, billed at exact `collision-gates-v3` **`store(ab_256=15, w=64) = 100,821,131`** g/op across the full `818,912 B <= 1,048,576 B` (`ab_256=15`) disjoint 165-slot map (Section 3c). Every uncharged array-deref loop, `appc_memset_u8` (`n`), `appc_memcpy_u8` (`2*n` read+write), `build_refs()` (`12,246` measured `<< 1,048,576` pad), standalone `r39_appc_vrf_g()` (`20,836` measured `<< 8,388,608` pad), and `appc_extend_o18` internal DFS loops call `appc_mem_tick()` / `sat_add()` with latching `g_cd_abort = 1u` (`K_MAX_DEREFS=16` physical derefs per tick).
- `PREPROC_SUBWORD_*` (all 6 rows): scaled from the SAME `M_OFF = 18,014,398,518,919,168` (`4/4/4/6/4/4 * M_OFF = 584,531,203,141,889,163,264` g, `32,448 g/op`: `ea_add=add[64](314)`, `bounds=unsigned_compare[64](253)`, `shift_align=variable_logical_shift[256](6137)`, `mask_and=and[256](256)`, `merge_or=or[256](256)`, `ctrl=select[256](768)`), upper-bounding every subword dereference in `AppC`.
- `PREPROC_INT64_SUBTRACT`: `INT64_SUB_CNT = 3 * 64 * (2^44 + 2^46 + 64) + 2 * (1048576 + 8388608) + 256 = 16,888,498,621,526,272` `* subtract[64](314) = 5,302,988,567,159,249,408` g. Proof of worst-case direction: `appc_d_chg` (`L74`), `sat_add` (`L257`), `appc_memset_u8` (`L64`), and `appc_memcpy_u8` (`L69`) all latch `g_cd_abort = 1u` on saturation and return immediately (`sat_add_halt ok=1` verified), eliminating post-saturation continuation. Every `u64` subtraction site in `r39_appc_v6i.c` (`appc_d_chg` `lim - *cd`, `sat_add` `UINT64_MAX - *p`, `g_dirty - 1ULL` at `L1874`/`L1898`, `prop_col - p0_cnt` at `L2297`, `(~0ULL) - tot_mem/tot_alu` at `L3459-L3471`) executes `<= 3` times per `(g_cd_mem + g_cd_alu)` unit (`+64` final saturating call/seed) plus `2` times per `BUILD_REFS_PAD + VRF_G_PAD` plus `<= 256` setup/accum checks.
### Itemized `hard_cap_g1` & `wrap_cap_g1` Borrow-Comparator Decompositions
| Hard Counter | Macro | `cap` | `ctz` | `g/call` | `(cap+1)*g` |
|---|---|---:|---:|---:|---:|
| `pushes` | `R39_W2_CAP_PUSH` | 847,872 | 12 | 19 | 16,109,587 |
| `flushes` | `R39_W2_CAP_FL` | 53,248 | 12 | 19 | 1,011,731 |
| `claws` | `R39_W2_CAP_CLAW` | 598,016 | 13 | 18 | 10,764,306 |
| `s3_kp` | `R39_W2_CAP_S3KP` | 3,506,176 | 15 | 16 | 56,098,832 |
| `f10` | `R39_W2_CAP_F10` | 131,072 | 17 | 14 | 1,835,022 |
| `s17` | `R39_W2_CAP_S18` | 32,768 | 15 | 16 | 524,304 |
| `g1` | `R39_W2_CAP_G1` | 64 | 6 | 25 | 1,625 |
| **TOTAL `hard_cap_g1`** | -- | -- | -- | -- | **86,345,407** |

| LFSR Guard | Macro | `cap_blk` | `ctz` | `g/call` | `(cap_blk+1)*g` |
|---|---|---:|---:|---:|---:|
| `pass512` | `R39_W2_CAP_S1P512_BLK` | 17 | 0 | 31 | 558 |
| `par1` | `R39_W2_CAP_S1PAR1_BLK` | 17 | 0 | 31 | 558 |
| `base` | `R39_W2_CAP_S1BASE_BLK` | 34 | 1 | 30 | 1,050 |
| `mc0` | `R39_W2_CAP_S1MC0_BLK` | 20,046 | 1 | 30 | 601,410 |
| `b17` | `R39_W2_CAP_S1B17_BLK` | 19,582 | 1 | 30 | 587,490 |
| `d23` | `R39_W2_CAP_S1D23_BLK` | 155 | 0 | 31 | 4,836 |
| `f9` | `R39_W2_CAP_S1F9_BLK` | 51 | 0 | 31 | 1,612 |
| `dtc` | `R39_W2_CAP_S2DTC_BLK` | 370 | 1 | 30 | 11,130 |
| `okab` | `R39_W2_CAP_S2OKAB_BLK` | 30,824 | 3 | 28 | 863,100 |
| `dokl` | `R39_W2_CAP_S2DOKL_BLK` | 42,326 | 1 | 30 | 1,269,810 |
| `fin` | `R39_W2_CAP_S2FIN_BLK` | 39,840 | 5 | 26 | 1,035,866 |
| `o19` | `R39_W2_CAP_S2O19_BLK` | 21,176 | 3 | 28 | 592,956 |
| `o24` | `R39_W2_CAP_S2O24_BLK` | 4,632 | 3 | 28 | 129,724 |
| `a28` | `R39_W2_CAP_S2A28_BLK` | 2,316 | 2 | 29 | 67,193 |
| `s3p` | `R39_W2_CAP_S2S3P_BLK` | 291 | 0 | 31 | 9,052 |
| `l5` | `R39_W2_CAP_S3L5_BLK` | 1,448 | 3 | 28 | 40,572 |
| `l11` | `R39_W2_CAP_S3L11_BLK` | 1,303 | 0 | 31 | 40,424 |
| `l16` | `R39_W2_CAP_S3L16_BLK` | 1,450 | 1 | 30 | 43,530 |
| `l17` | `R39_W2_CAP_S3L17_BLK` | 2,200 | 3 | 28 | 61,628 |
| `l18` | `R39_W2_CAP_S3L18_BLK` | 2,400 | 5 | 26 | 62,426 |
| `l20` | `R39_W2_CAP_S3L20_BLK` | 2,250 | 1 | 30 | 67,530 |
| `l24` | `R39_W2_CAP_S3L24_BLK` | 1,060 | 2 | 29 | 30,769 |
| `s3_sol` | `R39_W2_CAP_S3SOL_BLK` | 7 | 0 | 31 | 248 |
| **TOTAL `wrap_cap_g1`** | -- | -- | -- | -- | **5,523,472** |
## 6. Direct Gate Components (`DC-1` .. `DC-8`)
- `DC-1` `cfg_1hot_online` (`program_enforced_limit`): `G_WIN * 3 * DEC_PER_SW` (`DEC_PER_SW=19624754005`).
- `DC-2` `call_ret_online` (`program_enforced_limit`): `G_WIN * (4 * 1085 + 198 = 4538)` (`192+192+384+256+61=1,085 g`).
- `DC-3` `recover_b0_verify_compressions` (`program_enforced_limit`): `G_WIN * 128 * 67133 = 214718799809417591730944` (`2` extra compress39 calls per `CAP_G1=64`: `m1` + `b0`).
- `DC-4` `we_predicated_state_online` (`worst_case`): `G_WIN * 85384441606` (15-row itemized table in Section 6b, incl. 21-gate fused en-gated LFSR7 and `506 g` `u64` `st->*++`).
- `DC-5` `exit_serial_carry` (`exact_exit_bound`): `26102` gates once (13-row gate-by-gate circuit decomposition in Section 6b).
- `DC-6` `found_output_serial_shift` (`exact_exit_bound`): `70416` gates once (`16*3*3*variable_logical_shift[32](489)`, Section 6b).
- `DC-7` `found_output_gate_envelope` (`worst_case`): `277498123648705915299137` gates once (exact output-loop derivation from `L2460-L2471` + `G_WIN*2` copies at `L2412-L2433`, Section 6b).
- `DC-8` `preproc_disc_cd_alu_and_verify` (`worst_case`): `17025340477330270361929` gates once (`64 * 3024308 * (2^46 + 2^44) + 4920872868 + 1051827493 + 64 * 113830322`; complete 151-function census in Section 6b, zero `50,000` multiplier).
## 6b. Itemized Direct-Component Circuit & Census Tables (`DC-4` .. `DC-8`)
### Itemized `DC-4` (`we_predicated_state_online`, per SW)
Fused `en`-gated 7-bit Galois LFSR7 (`x^7+x^6+1`, poly `0x60`): sharing `s6 = b6 ^ b0` takes **21 gates exact** (`nb[i]=b[i]^(e&(b[i+1]^b[i]))` for `i=0..4` = 15 g; `nb[5]=b[5]^(e&(s6^b[5]))` = 3 g; `nb[6]=b[6]^(e&s6)` = 2 g; `s6` = 1 g; exhaustively verified on all 256 `(e,x)` states in `verify_r39_v6i_s3_9level_lfsr.py`). Because `int1_*` already bills `1 XOR` for the ungated LFSR step (plus `5 OR + 1 AND` for `_l0 == 1u`), net additional `WE` is `21 - 1 = 20 g/tick`. Every `u64` `st->*++` bills full `add[64](314) + select[64](192) = 506 g`.

| Component | Source Line(s) | Formula | Gates / SW |
|---|---|---|---:|
| `st` 9 unconditional entry resets | `r39_w2_pkg_v6i.c:2367-2375` | `9 * 64b` | 576 |
| `ctx` unconditional entry resets | `r39_w2_pkg_v6i.c:2381-2404` | `3*64 + 2*32 + 2 + 23*(16+32)` | 1,362 |
| `st->cvs_run++` (`u64` add+sel) | `r39_w2_pkg_v6i.c:2271` | `16,384 * (314+192)` | 8,290,304 |
| 7 hard-cap `st->*++` + 2 `cap_aborts++` (`u64` add+sel) | `L687,700,716,739,1904,2233,2264,2422,2435` | `(5,169,216+2) * (314+192)` | 2,615,624,308 |
| `ctx->fl_n` push+flush (`32b` sel) | `r39_w2_pkg_v6i.c:2235,2265` | `(847,872+53,248) * 96` | 86,507,520 |
| 23x LFSR7 `_l0` net fused en-gated update | `r39_w2_pkg_v6i.c:285-299` | `3,126,090,522 * (21-1)` | 62,521,810,440 |
| 23x LFSR7 `_l1` net fused en-gated update | `r39_w2_pkg_v6i.c:285-299` | `24,614,886 * (21-1)` | 492,297,720 |
| 23x LFSR7 `en_l1` + `en_blk` AND gates | `r39_w2_pkg_v6i.c:285-299` | `3,126,090,522 + 24,614,886` | 3,150,705,408 |
| 23x `ctx->*_blk++` (`32b` sel) | `r39_w2_pkg_v6i.c:295` | `193,818 * 96` | 18,606,528 |
| `ctx->abort_sw = 1u` (`1b` sel) | `r39_w2_pkg_v6i.c:294` + 7 hard caps | `(193,818+5,169,216) * 3` | 16,089,102 |
| `en_abort` AND gate (`en_wrap & !lt_cap`) | `r39_w2_pkg_v6i.c:294` | `193,818 * 1` | 193,818 |
| `ctx->found_cv[8],found_cvi,found,out_m0/m1` | `r39_w2_pkg_v6i.c:717-721` | `64 * 3 * (256+32+1+512+512)` | 252,096 |
| `out_b0/out_m0/out_m1` copies (2 sites) | `r39_w2_pkg_v6i.c:2413-2419,2426-2432` | `2 * 3 * 1536` | 9,216 |
| `wb0/wm0/wm1/got` latch | `r39_w2_pkg_v6i.c:2454-2459` | `3 * (1536+1)` | 4,611 |
| Non-LFSR branch-enable AND gates | All guarded branches (`DEC - l0 - l1`) | `19,624,754,005-3,126,090,522-24,614,886` | 16,474,048,597 |
| **TOTAL `DC-4` (`we_sw`)** | -- | exact sum | **85,384,441,606** |

### Itemized `DC-5` (`exit_serial_carry`), `DC-6` (`found_output_serial_shift`), `DC-7` (`found_output_gate_envelope`)
| `DC-5` Component | Source | Formula | Gates |
|---|---|---|---:|
| Loop index `i=0` init (`32b` sel) | `r39_w2_pkg_v6i.c:2460` | `select[32]` | 96 |
| Loop compare `i<16` (`16` pass + `1` exit) | `r39_w2_pkg_v6i.c:2460` | `17 * ucmp[32](125)` | 2,125 |
| Loop increment `i++` | `r39_w2_pkg_v6i.c:2460` | `16 * add[32](154)` | 2,464 |
| Outer `win`: `win++`, `win<G_WIN`, `win==0` | `r39_w2_pkg_v6i.c:2442` | `314 + 253 + 127` | 694 |
| `got` / return control | `r39_w2_pkg_v6i.c:2455,2459` | `eq[32]+sel[32]+sel[1]` | 162 |
| `2,048b` output latch (`out_m0[128], out_m1[128]`) | `r39_w2_pkg_v6i.c:2462-2469` | `2048 * 3` | 6,144 |
| `2,048b` serial exit carry chain | `r39_w2_pkg_v6i.c:2460-2471` | `2*2048 - 2` | 4,094 |
| `1,536b` staging mux (`wb0, wm0, wm1`) | `r39_w2_pkg_v6i.c:2454` | `1536 * 3` | 4,608 |
| `out_b0` copy + `b0m[15]+found_cvi` | `r39_w2_pkg_v6i.c:2414-2415` | `512*3 + add[32](154)` | 1,690 |
| `out_m0/out_m1` copy | `r39_w2_pkg_v6i.c:2418` | `1024 * 3` | 3,072 |
| `return 1` mux | `r39_w2_pkg_v6i.c:2471` | `select[32]` | 96 |
| `cap_aborts++` exit path | `r39_w2_pkg_v6i.c:2422,2435` | `add[64]+sel[64]+eq[32]` | 569 |
| Byte-pack offset wiring/control | `r39_w2_pkg_v6i.c:2462-2469` | `16 * 3 * 6` | 288 |
| **TOTAL `DC-5` (`EXIT_G`)** | -- | exact sum | **26,102** |

- **`DC-6` (`found_output_serial_shift`)**: `16 words * 3 buffers (wb0, wm0, wm1) * 3 byte shifts (>>24, >>16, >>8) * variable_logical_shift[32](489) = 70,416` gates (`r39_w2_pkg_v6i.c:2462-2469`; strictly dominates constant-wire `0 g` and prior `480 g`).
- **`DC-7` (`found_output_gate_envelope`)**: exact sum of `r39_find_sha256_r39_collision:2460-2471` (`48*load_unsigned(4,32)[37,050] + 256*store(3,8)[51,371] + 64*load_unsigned(3,8)[24,762] + 256*add[64][314] + 17*ucmp[32][125] + 16*add[32][154] + 256*select[8][24] = 16,605,261 g`, noting `out_m0/m1[128]` fits in `ab_256=2 <= 3`) plus `G_WIN * 2` copy sites at `r39_w2_run_sw_with_b0:2412-2433` (`49*load_unsigned(4,32)[37,050] + 49*store(4,32)[75,979] + add[32][154] + 3*16*add[32][154] + 3*17*ucmp[32][125] + 3*eq[64][127] = 5,552,723 g/site`) = **`277,498,123,648,705,915,299,137`** gates.

### Itemized `DC-8` (`preproc_disc_cd_alu_and_verify`, zero `50,000` multiplier, `151` functions)
Zero addressed-memory overlap (`g_arena`/arrays billed in `preproc_disc_cd_mem` + 6x `preproc_subword_*`; `subtract[64]` in `sat_add`/`appc_d_chg`/`g_dirty`/`prop_col`/`tot_*` billed in `preproc_int64_subtract`). To eliminate any gap where non-memory ALU executes inside a `g_cd_mem`-ticked loop, `K_ALU_MAX = 3,024,308 g/tick` (`solve_seed_1_conflict_body`) is charged across **BOTH** `CD_ALU_LIM = 2^46` AND `CD_MEM_LIM = 2^44` for all `64` seeds: `64 * 3,024,308 * (2^46 + 2^44) + 4,920,872,868 + 1,051,827,493 + 64 * 113,830,322 = 17,025,340,477,330,270,361,929` gates.

#### Table DC-8b: All 11 Ticked Execution Paths (`appc_body_census_v6i.py`)
| Ticked Path | Worst-Case Non-Memory Body + Callees (g/tick) |
|---|---:|
| `term_eval_x_prop_lin_col` | 152,896 |
| `prop_eq_oct_all_1_iter` | 177,882 |
| `solve_seed_1_conflict_body` | 3,024,308 |
| `repair_1_conflict_body` | 1,919,406 |
| `analyze_1_step_body` | 714,691 |
| `walk_1_flip_body` | 341,299 |
| `vivify_1_clause_body` | 77,479 |
| `probe_1_var_body` | 199,721 |
| `extend_o18_1_dfs_node` | 141,540 |
| `reduce_db_1_step_body` | 700,102 |
| `min_step_1_body` | 79,322 |
| **Selected `K_ALU_MAX` (`solve_seed_1_conflict_body`)** | **3,024,308** |
| Fixed `build_refs_nonmem_g` (once) | 4,920,872,868 |
| Fixed `vrf_g_nonmem_g` (once) | 1,051,827,493 |
| Fixed `per_seed_setup_nonmem_g` (`* 64`) | 113,830,322 |

#### Table DC-8a: Complete 151-Function Non-Memory Gate Census (`r39_appc_v6i.c`)
| Function | Kind | Lines | Width | `add/sub/mul/div/mod/sh/cmp/eq/bit/sel/log/ctz` | Calls | Body g | Body+Calls g |
|---|---|---|---:|---|---:|---:|---:|
| `appc_ctz32` | `static_inline` | `L45-50` | 32 | `1/0/0/0/0/1/0/2/1/0/0/0` | 1 | 897 | 1,982 |
| `appc_mem_tick` | `static` | `L54-61` | 64 | `0/0/0/0/0/0/0/1/1/0/2/0` | 2 | 447 | 2,617 |
| `appc_memset_u8` | `static_inline` | `L62-66` | 64 | `1/0/0/0/0/0/1/1/1/0/2/0` | 2 | 1,016 | 3,186 |
| `appc_memcpy_u8` | `static_inline` | `L67-71` | 64 | `1/0/1/0/0/0/1/1/1/0/2/0` | 2 | 24,894 | 27,064 |
| `appc_d_chg` | `static_inline` | `L72-80` | 64 | `1/1/4/0/0/0/2/2/2/0/2/0` | 1 | 97,288 | 98,373 |
| `sat_add` | `static_inline` | `L255-264` | 64 | `1/1/3/0/0/0/1/6/7/0/5/0` | 3 | 74,367 | 77,622 |
| `get_bit` | `static_inline` | `L266-266` | 32 | `0/0/0/0/0/2/0/0/2/0/0/0` | 1 | 1,234 | 2,319 |
| `set_bit` | `static_inline` | `L267-267` | 32 | `0/0/0/0/0/2/0/0/2/0/0/0` | 1 | 1,234 | 2,319 |
| `clr_bit` | `static_inline` | `L268-268` | 32 | `0/0/0/0/0/2/0/0/2/0/0/0` | 1 | 1,234 | 2,319 |
| `rng_next` | `static_inline` | `L270-273` | 64 | `0/0/1/0/0/3/0/0/3/0/0/0` | 1 | 28,135 | 29,220 |
| `rotr32` | `static_inline` | `L274-274` | 32 | `0/1/0/0/0/2/0/0/1/0/0/0` | 1 | 1,356 | 2,441 |
| `S0_u32` | `static_inline` | `L275-275` | 32 | `0/0/0/0/0/0/0/0/2/0/0/0` | 4 | 64 | 4,404 |
| `S1_u32` | `static_inline` | `L276-276` | 32 | `0/0/0/0/0/0/0/0/2/0/0/0` | 4 | 64 | 4,404 |
| `s0_u32` | `static_inline` | `L277-277` | 32 | `0/0/0/0/0/1/0/0/2/0/0/0` | 3 | 649 | 3,904 |
| `s1_u32` | `static_inline` | `L278-278` | 32 | `0/0/0/0/0/1/0/0/2/0/0/0` | 3 | 649 | 3,904 |
| `ch_u32` | `static_inline` | `L279-279` | 32 | `0/0/0/0/0/0/0/0/3/0/0/0` | 1 | 96 | 1,181 |
| `maj_u32` | `static_inline` | `L280-280` | 32 | `0/0/0/0/0/0/0/0/4/0/0/0` | 1 | 128 | 1,213 |
| `rep_lit` | `static_inline` | `L283-285` | 32 | `0/0/0/0/0/1/0/0/2/0/0/0` | 1 | 649 | 1,734 |
| `fval` | `static_inline` | `L286-289` | 32 | `0/0/0/0/0/1/0/1/2/1/0/0` | 1 | 808 | 1,893 |
| `lit_val` | `static_inline` | `L290-292` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 2 | 0 | 2,170 |
| `plit` | `static_inline` | `L294-294` | 32 | `2/0/1/0/0/1/0/0/0/0/0/0` | 1 | 6,691 | 7,776 |
| `lit_a` | `static` | `L295-301` | 32 | `0/1/0/0/0/1/1/4/2/0/1/0` | 8 | 1,246 | 9,926 |
| `lit_e` | `static` | `L302-308` | 32 | `0/1/0/0/0/1/0/4/2/0/0/0` | 8 | 1,055 | 9,735 |
| `lit_c_add` | `static_inline` | `L309-309` | 32 | `2/0/1/0/0/1/0/0/0/0/0/0` | 1 | 6,691 | 7,776 |
| `lit_c_t2` | `static_inline` | `L310-310` | 32 | `3/0/2/0/0/1/0/0/0/0/0/0` | 1 | 12,643 | 13,728 |
| `lit_c_dt2` | `static_inline` | `L311-311` | 32 | `3/0/2/0/0/1/0/0/0/0/0/0` | 1 | 12,643 | 13,728 |
| `lit_c_dt1` | `static_inline` | `L312-312` | 32 | `3/0/2/0/0/1/0/0/0/0/0/0` | 1 | 12,643 | 13,728 |
| `lit_woct_s` | `static_inline` | `L314-318` | 32 | `2/1/1/0/0/1/1/0/0/0/0/0` | 3 | 6,972 | 10,227 |
| `lit_woct_c` | `static_inline` | `L319-319` | 32 | `2/1/1/0/0/1/0/0/0/0/0/0` | 1 | 6,845 | 7,930 |
| `lit_c_m17` | `static_inline` | `L320-320` | 32 | `2/0/1/0/0/1/0/0/0/0/0/0` | 1 | 6,691 | 7,776 |
| `lit_c_d17` | `static_inline` | `L321-321` | 32 | `2/0/1/0/0/1/0/0/0/0/0/0` | 1 | 6,691 | 7,776 |
| `lit_c_g17` | `static_inline` | `L322-322` | 32 | `2/0/1/0/0/1/0/0/0/0/0/0` | 1 | 6,691 | 7,776 |
| `lit_c_g16` | `static_inline` | `L323-323` | 32 | `2/0/1/0/0/1/0/0/0/0/0/0` | 1 | 6,691 | 7,776 |
| `lit_g16p` | `static_inline` | `L324-324` | 32 | `1/1/0/0/0/1/1/0/0/1/0/0` | 2 | 1,116 | 3,286 |
| `lit_c_g16p` | `static_inline` | `L325-325` | 32 | `1/1/0/0/0/1/0/0/0/0/0/0` | 1 | 893 | 1,978 |
| `lit_c_g16d` | `static_inline` | `L326-326` | 32 | `2/0/1/0/0/1/0/0/0/0/0/0` | 1 | 6,691 | 7,776 |
| `make_eq_reason` | `static_inline` | `L333-335` | 32 | `0/0/0/0/0/3/0/0/2/0/0/0` | 1 | 1,819 | 2,904 |
| `make_cl_reason` | `static_inline` | `L336-336` | 32 | `0/0/0/0/0/2/0/0/1/0/0/0` | 1 | 1,202 | 2,287 |
| `make_bin_reason` | `static_inline` | `L337-337` | 32 | `0/0/0/0/0/1/0/0/1/0/0/0` | 1 | 617 | 1,702 |
| `heap_up` | `static` | `L340-351` | 32 | `0/1/0/0/0/1/2/0/1/0/0/0` | 3 | 1,025 | 4,280 |
| `heap_dn` | `static` | `L352-365` | 32 | `2/0/1/0/0/0/4/0/1/0/1/0` | 3 | 6,710 | 9,965 |
| `heap_push` | `static` | `L366-370` | 32 | `1/0/0/0/0/1/1/3/0/0/3/0` | 3 | 1,247 | 4,502 |
| `heap_pop` | `static` | `L371-378` | 32 | `1/0/0/0/0/0/1/1/0/0/1/0` | 3 | 408 | 3,663 |
| `bump_var` | `static` | `L379-391` | 64 | `4/0/1/0/0/3/5/2/0/1/2/0` | 4 | 31,176 | 35,516 |
| `decay_act` | `static` | `L392-400` | 64 | `3/0/1/1/0/3/2/0/0/1/0/0` | 2 | 79,686 | 81,856 |
| `r_reset` | `static_inline` | `L402-406` | 32 | `1/0/0/0/0/1/1/0/0/0/0/0` | 2 | 866 | 3,036 |
| `r_add_lit` | `static_inline` | `L407-416` | 32 | `1/0/0/0/0/2/2/4/1/0/3/0` | 4 | 2,054 | 6,394 |
| `is_known` | `static_inline` | `L417-423` | 32 | `0/0/0/0/0/1/1/2/0/0/1/0` | 2 | 902 | 3,072 |
| `kval` | `static_inline` | `L424-427` | 32 | `0/0/0/0/0/1/0/0/2/0/0/0` | 2 | 649 | 2,819 |
| `kval_opt` | `static_inline` | `L428-435` | 32 | `0/0/0/0/0/1/1/2/3/0/1/0` | 2 | 998 | 3,168 |
| `mark_var_dirty` | `static_inline` | `L437-450` | 64 | `2/1/1/0/0/3/2/1/3/0/1/0` | 3 | 29,842 | 33,097 |
| `enqueue` | `static` | `L452-484` | 64 | `4/1/1/0/0/4/2/7/8/3/1/0` | 7 | 33,483 | 41,078 |
| `term_eval_fast` | `static_inline` | `L495-518` | 32 | `0/0/0/0/0/4/1/19/19/9/3/0` | 1 | 5,328 | 6,413 |
| `term_eval` | `static_inline` | `L520-542` | 32 | `0/0/0/0/0/0/1/16/12/2/6/0` | 6 | 2,095 | 8,605 |
| `term_add_reasons` | `static` | `L544-563` | 32 | `0/0/0/0/0/0/0/17/0/0/6/0` | 23 | 1,455 | 26,410 |
| `record_confl_tight` | `static` | `L565-580` | 32 | `4/0/0/0/0/0/4/7/1/1/3/0` | 5 | 1,885 | 7,310 |
| `record_confl_force_fail` | `static` | `L582-595` | 32 | `4/0/0/0/0/0/4/0/2/1/0/0` | 6 | 1,284 | 7,794 |
| `force_term` | `static` | `L597-639` | 32 | `2/0/0/0/0/0/0/13/37/4/15/0` | 39 | 3,655 | 45,970 |
| `prop_lin_col` | `static` | `L647-699` | 64 | `13/4/1/0/0/0/12/18/9/0/7/0` | 19 | 36,034 | 56,649 |
| `t_lit` | `static_inline` | `L701-703` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 1 | 0 | 1,085 |
| `t_xor3` | `static_inline` | `L704-706` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 1 | 0 | 1,085 |
| `t_maj3` | `static_inline` | `L707-709` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 1 | 0 | 1,085 |
| `t_ch3` | `static_inline` | `L710-712` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 1 | 0 | 1,085 |
| `same_lit` | `static_inline` | `L713-713` | 32 | `0/0/0/0/0/0/0/1/0/0/0/0` | 3 | 63 | 3,318 |
| `dyn_add_lit` | `static_inline` | `L715-719` | 32 | `1/0/0/0/0/1/1/1/0/0/0/0` | 2 | 929 | 3,099 |
| `lits_dyn_eq` | `static_inline` | `L720-732` | 32 | `0/0/0/0/0/2/0/7/4/1/3/0` | 6 | 2,027 | 8,537 |
| `lits_rel_fast` | `static_inline` | `L733-748` | 32 | `0/0/0/0/0/2/0/10/6/2/2/0` | 5 | 2,312 | 7,737 |
| `add_diff_pair` | `static` | `L749-793` | 32 | `10/0/3/0/0/0/5/23/7/5/13/0` | 25 | 22,554 | 49,679 |
| `prop_parity_only` | `static` | `L795-816` | 64 | `7/1/1/0/0/0/3/7/6/0/1/0` | 10 | 28,556 | 39,406 |
| `prop_eq_add_col` | `static` | `L818-834` | 32 | `7/4/0/0/0/1/2/0/1/3/0/0` | 13 | 2,853 | 16,958 |
| `prop_eq_t2_col` | `static` | `L836-856` | 32 | `17/10/0/0/0/1/2/1/4/1/0/0` | 29 | 5,284 | 36,749 |
| `prop_signed_col` | `static` | `L858-872` | 32 | `6/2/0/0/0/2/4/0/0/2/0/0` | 9 | 3,102 | 12,867 |
| `prop_eq_dt2_col` | `static` | `L874-886` | 32 | `11/16/0/0/0/0/0/0/11/0/0/0` | 35 | 4,510 | 42,485 |
| `prop_eq_dt1_col` | `static` | `L888-900` | 32 | `9/20/0/0/0/1/0/0/12/0/0/0` | 35 | 5,435 | 43,410 |
| `prop_eq_g17_col` | `static` | `L902-923` | 32 | `17/4/0/0/0/1/2/0/4/0/0/0` | 31 | 4,201 | 37,836 |
| `check_word_known` | `static` | `L925-933` | 32 | `1/0/1/0/0/1/1/1/1/2/0/0` | 6 | 6,951 | 13,461 |
| `add_word_reasons` | `static` | `L934-938` | 32 | `1/0/0/0/0/0/1/1/0/2/0/0` | 5 | 536 | 5,961 |
| `prop_eq_oct_all` | `static` | `L939-1008` | 32 | `17/9/0/0/0/1/6/7/17/0/7/0` | 49 | 6,784 | 59,949 |
| `prop_clause_small` | `static` | `L1017-1040` | 64 | `7/0/1/0/0/0/5/4/1/1/0/0` | 10 | 28,115 | 38,965 |
| `prop_eq_erng_col` | `static` | `L1041-1081` | 32 | `6/0/0/0/0/0/3/9/14/0/0/0` | 43 | 2,320 | 48,975 |
| `prop_eq_wlin_k` | `static` | `L1084-1098` | 32 | `2/0/0/1/1/0/2/1/0/1/0/0` | 5 | 26,231 | 31,656 |
| `prop_eq_woct_col` | `static` | `L1100-1112` | 32 | `8/4/0/0/0/1/3/0/1/0/0/0` | 12 | 2,846 | 15,866 |
| `prop_signed_ext` | `static` | `L1114-1128` | 32 | `6/2/0/0/0/2/4/0/0/2/0/0` | 9 | 3,102 | 12,867 |
| `prop_eq_maj17_col` | `static` | `L1130-1137` | 32 | `1/0/0/0/0/3/0/0/6/0/0/0` | 8 | 2,101 | 10,781 |
| `prop_eq_dt1_17_col` | `static` | `L1139-1150` | 32 | `8/0/0/0/0/7/0/0/21/0/0/0` | 14 | 5,999 | 21,189 |
| `prop_eq_g16_col` | `static` | `L1153-1174` | 32 | `17/4/0/0/0/1/2/0/4/0/0/0` | 31 | 4,201 | 37,836 |
| `prop_eq_g16p_col` | `static` | `L1176-1187` | 32 | `6/2/0/0/0/1/3/0/1/0/0/0` | 11 | 2,230 | 14,165 |
| `prop_eq_g16d_col` | `static` | `L1189-1207` | 32 | `15/1/0/0/0/3/6/0/6/2/0/0` | 16 | 5,365 | 22,725 |
| `run_eq_col` | `static` | `L1209-1226` | 32 | `1/5/0/0/0/0/6/9/0/0/1/0` | 16 | 2,317 | 19,677 |
| `eq_reason_lits` | `static` | `L1228-1239` | 32 | `1/0/0/0/0/3/1/0/3/0/0/0` | 5 | 2,132 | 7,557 |
| `emit_ref` | `static` | `L1242-1252` | 32 | `4/0/0/0/0/2/3/3/1/0/1/0` | 1 | 2,452 | 3,537 |
| `build_refs` | `static` | `L1253-1465` | 32 | `107/38/1/0/0/1/60/2/23/5/0/1` | 246 | 37,812 | 304,722 |
| `cl_words` | `static_inline` | `L1468-1468` | 32 | `2/0/0/0/0/0/0/0/1/0/0/0` | 1 | 340 | 1,425 |
| `rd_next16` | `static_inline` | `L1469-1469` | 32 | `0/0/0/0/0/1/0/1/0/1/0/0` | 1 | 744 | 1,829 |
| `wr_next16` | `static_inline` | `L1470-1470` | 32 | `0/0/0/0/0/1/0/1/0/1/0/0` | 1 | 744 | 1,829 |
| `watch_attach` | `static` | `L1472-1477` | 32 | `1/0/0/0/0/0/0/0/2/0/0/0` | 3 | 218 | 3,473 |
| `watch_unlink` | `static` | `L1479-1495` | 32 | `4/0/0/0/0/0/0/5/1/2/0/0` | 7 | 1,155 | 8,750 |
| `relink_arena_watches` | `static` | `L1497-1546` | 64 | `8/0/3/0/0/2/6/7/5/1/2/0` | 16 | 80,043 | 97,403 |
| `bin_link_id` | `static` | `L1548-1554` | 32 | `2/0/4/0/0/0/0/0/3/0/0/0` | 2 | 23,596 | 25,766 |
| `bin_gc` | `static` | `L1559-1613` | 64 | `6/1/3/1/0/4/8/15/9/2/10/0` | 10 | 135,536 | 146,386 |
| `add_bin` | `static` | `L1616-1669` | 32 | `4/0/2/0/0/3/6/20/9/3/8/0` | 16 | 17,077 | 34,437 |
| `add_learnt` | `static` | `L1671-1686` | 64 | `6/0/0/0/0/0/6/1/2/1/3/0` | 7 | 4,245 | 11,840 |
| `reduce_db` | `static` | `L1688-1799` | 64 | `34/0/11/7/0/13/58/16/21/11/44/0` | 29 | 667,552 | 699,017 |
| `propagate` | `static` | `L1801-1885` | 64 | `17/2/0/0/0/1/2/16/11/2/3/2` | 25 | 11,959 | 39,084 |
| `backtrack` | `static` | `L1887-1899` | 64 | `1/2/0/0/0/1/2/2/1/0/0/1` | 6 | 3,437 | 9,947 |
| `reason_lits_gen` | `static` | `L1901-1921` | 64 | `4/0/1/0/0/4/2/3/2/0/0/0` | 7 | 31,573 | 39,168 |
| `lit_redundant_iter` | `static` | `L1924-1947` | 64 | `5/0/1/0/0/2/4/5/1/0/4/0` | 8 | 30,389 | 39,069 |
| `shrink_clause_blocks` | `static` | `L1950-2035` | 64 | `23/1/2/0/0/10/22/19/2/0/16/0` | 19 | 79,041 | 99,656 |
| `analyze` | `static` | `L2037-2167` | 64 | `39/5/22/0/0/12/35/20/10/1/21/0` | 41 | 570,377 | 614,862 |
| `merge_equiv_flat` | `static` | `L2174-2206` | 64 | `3/0/1/0/0/7/2/6/10/1/0/0` | 7 | 36,409 | 44,004 |
| `luby_u32` | `static` | `L2212-2220` | 32 | `1/5/0/0/0/3/2/1/0/0/0/0` | 2 | 2,996 | 5,166 |
| `walk_phase` | `static` | `L2223-2285` | 64 | `10/0/1/0/5/3/13/9/6/3/1/0` | 22 | 287,124 | 310,994 |
| `vivify_slice` | `static` | `L2287-2345` | 64 | `12/1/0/0/0/0/14/9/4/2/9/0` | 18 | 10,587 | 30,117 |
| `probe_and_equiv_slice` | `static` | `L2347-2446` | 64 | `21/0/2/0/0/16/24/6/15/0/21/0` | 31 | 86,560 | 120,195 |
| `read_prim_word` | `static` | `L2448-2452` | 32 | `1/0/0/0/0/1/1/0/1/0/0/0` | 3 | 898 | 4,153 |
| `verify_solution` | `static` | `L2453-2493` | 32 | `43/61/0/0/0/1/6/20/5/2/6/0` | 38 | 19,359 | 60,589 |
| `mark_all_dirty` | `static` | `L2495-2500` | 64 | `1/1/0/0/0/1/1/0/0/0/0/0` | 2 | 2,238 | 4,408 |
| `enqueue_add_xor_units` | `static` | `L2505-2542` | 32 | `11/1/0/0/0/12/6/5/15/0/1/0` | 6 | 10,489 | 16,999 |
| `solve_seed` | `static` | `L2544-2803` | 64 | `46/11/10/2/3/25/42/63/32/8/50/0` | 182 | 569,743 | 767,213 |
| `p2_newv` | `static_inline` | `L2812-2815` | 32 | `2/0/0/0/0/0/1/0/0/0/0/0` | 1 | 435 | 1,520 |
| `p2_vec` | `static_inline` | `L2816-2818` | 32 | `1/0/0/0/0/0/1/0/0/0/0/0` | 2 | 281 | 2,451 |
| `p2_pos` | `static_inline` | `L2819-2819` | 32 | `0/0/0/0/0/1/0/0/0/0/0/0` | 1 | 585 | 1,670 |
| `p2_neg` | `static_inline` | `L2820-2820` | 32 | `0/0/0/0/0/1/0/0/1/0/0/0` | 1 | 617 | 1,702 |
| `p2_inv` | `static_inline` | `L2821-2821` | 32 | `0/0/0/0/0/0/0/0/1/0/0/0` | 1 | 32 | 1,117 |
| `p2_cl` | `static` | `L2823-2829` | 64 | `0/0/0/0/0/0/0/4/0/0/0/0` | 4 | 508 | 4,848 |
| `p2_c2` | `static` | `L2830-2830` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 2 | 0 | 2,170 |
| `p2_c3` | `static` | `L2831-2831` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 2 | 0 | 2,170 |
| `p2_xor2` | `static` | `L2832-2837` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 11 | 0 | 11,935 |
| `p2_xor2_new` | `static` | `L2838-2840` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 4 | 0 | 4,340 |
| `p2_xor3` | `static` | `L2841-2843` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 3 | 0 | 3,255 |
| `p2_maj` | `static` | `L2844-2853` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 18 | 0 | 19,530 |
| `p2_and` | `static` | `L2854-2860` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 10 | 0 | 10,850 |
| `p2_or` | `static` | `L2861-2867` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 9 | 0 | 9,765 |
| `p2_ch` | `static` | `L2868-2877` | 32 | `0/0/0/0/0/0/0/0/0/0/0/0` | 18 | 0 | 19,530 |
| `p2_fix` | `static` | `L2878-2883` | 32 | `1/0/0/0/0/1/1/0/2/1/0/0` | 4 | 1,026 | 5,366 |
| `p2_add_const` | `static` | `L2884-2902` | 32 | `1/0/0/0/0/1/1/0/1/0/0/0` | 24 | 898 | 26,938 |
| `p2_S1` | `static` | `L2903-2906` | 32 | `4/0/0/0/0/0/1/0/3/0/0/0` | 5 | 839 | 6,264 |
| `p2_eq_sum_diff` | `static` | `L2909-2944` | 32 | `18/1/2/0/0/1/7/2/2/1/0/0` | 9 | 16,282 | 26,047 |
| `p2_v2l` | `static_inline` | `L2945-2947` | 32 | `1/0/0/0/0/0/1/0/0/0/0/0` | 2 | 281 | 2,451 |
| `p2_rd` | `static` | `L2948-2952` | 32 | `1/0/0/0/0/1/1/1/1/0/0/0` | 3 | 961 | 4,216 |
| `p2_reset_state` | `static` | `L2954-2969` | 64 | `3/0/2/0/0/1/2/0/0/0/0/0` | 8 | 50,563 | 59,243 |
| `r39_appc_repair_r8_11` | `extern` | `L2971-3111` | 64 | `15/30/7/0/0/5/15/11/74/2/13/0` | 159 | 200,057 | 372,572 |
| `appc_step_r` | `static_inline` | `L3116-3121` | 32 | `7/0/0/0/0/0/0/0/0/0/0/0` | 5 | 1,078 | 6,503 |
| `appc_chk_r8_19_full` | `static_inline` | `L3123-3212` | 32 | `47/22/11/0/0/4/10/36/5/3/20/0` | 23 | 82,010 | 106,965 |
| `appc_fill_spine` | `static_inline` | `L3214-3238` | 32 | `25/4/0/0/0/0/4/4/1/0/0/0` | 7 | 5,258 | 12,853 |
| `appc_chk_one_d` | `static_inline` | `L3240-3251` | 32 | `6/11/0/0/0/1/0/7/3/0/2/0` | 11 | 3,868 | 15,803 |
| `r39_appc_d_chg_test` | `extern` | `L3253-3261` | 64 | `1/0/1/0/0/0/1/0/1/0/0/0` | 2 | 24,511 | 26,681 |
| `r39_appc_vrf_g` | `extern` | `L3263-3305` | 64 | `15/4/12/0/0/0/8/8/5/3/5/0` | 10 | 297,094 | 307,944 |
| `appc_oct_ok` | `static_inline` | `L3308-3318` | 32 | `4/3/2/0/0/0/1/0/2/2/1/0` | 3 | 13,121 | 16,376 |
| `appc_extend_o18` | `static` | `L3320-3415` | 64 | `20/10/2/0/0/8/12/8/20/0/6/0` | 18 | 74,140 | 93,670 |
| `r39_appc_discover_advice_v6e` | `extern` | `L3418-3476` | 64 | `20/7/7/0/0/0/9/1/2/0/1/0` | 10 | 178,302 | 189,152 |

## 7. Table SC-1: Source-to-Ledger Anchor Map, Stack & Peak RAM
| Ledger ID | Cap / Basis | Anchor |
|---|---|---|
| `int1_init` | `xor[1] (10,000)` | `proof:4697-4712` |
| `int1_outer_loop` | `xor[1] (3,418)` | `proof:6753-6786` |
| `int1_b0_w15` | `xor[1] (146,276,352)` | `proof:4766-4822` |
| `int1_s1_5_cv` | `xor[1] (1,391,722,496)` | `proof:6583-6669` |
| `int1_s1_p512` | `xor[1] (206,418,942)` | `proof:6583-6669` |
| `int1_s1_par1` | `xor[1] (104,225,598)` | `proof:6583-6669` |
| `int1_s1_base` | `xor[1] (150,725,505)` | `proof:6583-6669` |
| `int1_fl` | `xor[1] (68,689,920)` | `proof:6459-6541` |
| `int1_s1_mc0` | `xor[1] (18,106,931,528)` | `proof:6370-6456` |
| `int1_s1_b17` | `xor[1] (5,685,375,726)` | `proof:6370-6456` |
| `int1_s1_d23` | `xor[1] (70,451,472)` | `proof:6370-6456` |
| `int1_s1_f9` | `xor[1] (1,163,287,996)` | `proof:6344-6368` |
| `int1_claw` | `xor[1] (4,246,511,616)` | `proof:6344-6368` |
| `int1_s2_dtc` | `xor[1] (179,515,770)` | `proof:6102-6214` |
| `int1_s2_okab` | `xor[1] (5,966,117,100)` | `proof:5836-5908` |
| `int1_s2_dokl` | `xor[1] (27,990,379,503)` | `proof:5836-5908` |
| `int1_s2_fin` | `xor[1] (29,559,392,494)` | `proof:5742-5834` |
| `int1_s2_o19` | `xor[1] (16,395,063,984)` | `proof:5742-5834` |
| `int1_s2_o24` | `xor[1] (1,718,690,111)` | `proof:5742-5834` |
| `int1_s2_a28` | `xor[1] (4,335,023,588)` | `proof:5742-5834` |
| `int1_s2_s3p` | `xor[1] (32,967,676)` | `proof:5742-5834` |
| `int1_s3_kp` | `xor[1] (1,107,951,616)` | `proof:5044-5635` |
| `int1_s3_l5` | `xor[1] (2,804,510,520)` | `proof:5044-5635` |
| `int1_s3_l11` | `xor[1] (2,313,543,760)` | `proof:5044-5635` |
| `int1_s3_l16` | `xor[1] (1,287,174,845)` | `proof:5044-5635` |
| `int1_s3_l17` | `xor[1] (1,455,497,089)` | `proof:5044-5635` |
| `int1_s3_l18` | `xor[1] (2,323,543,740)` | `proof:5044-5635` |
| `int1_s3_l20` | `xor[1] (3,194,961,352)` | `proof:5044-5635` |
| `int1_s3_l24` | `xor[1] (1,745,512,638)` | `proof:5044-5635` |
| `int1_s3_sol` | `xor[1] (151,741,632)` | `proof:4980-5042` |
| `int1_f10` | `xor[1] (72,351,744)` | `proof:4980-5042` |
| `int1_s18` | `xor[1] (79,691,776)` | `proof:4844-4862` |
| `int1_g1_verify` | `xor[1] (3,791,360)` | `proof:4864-4902` |
| `int1_lfsr_outer_l1` | `xor[1] (172,304,202)` | `proof:4598-4613` |
| `int1_lfsr_wrap_blks` | `xor[1] (5,523,472)` | `proof:4580-4591` |
| `int1_hard_cap_cmp` | `xor[1] (86,345,407)` | `proof:4580-4591` |
| `int2_claw` | `2*xor[1] (2,712,600,576)` | `proof:6216-6316` |
| `int4_claw` | `4*xor[1] (8,227,504,128)` | `proof:6216-6316` |
| `int8_claw` | `xor[8] (5,502,345,216)` | `proof:6216-6316` |
| `int8_dtc` | `xor[8] (1,352,352,134)` | `proof:6102-6214` |
| `int16_fl` | `xor[16] (1,143,021,568)` | `proof:6459-6541` |
| `add32_init_outer_b0` | `add[32] (3,473,813)` | `proof:4766-4822` |
| `add32_s1_5_cv` | `add[32] (18,251,776)` | `proof:6583-6669` |
| `add32_s1_scan_fl_f9` | `add[32] (39,755,881)` | `proof:6576-6581` |
| `add32_s2_claw_tail` | `add[32] (96,949,113)` | `proof:6344-6368` |
| `add32_s3_kp_sol` | `add[32] (21,811,248)` | `proof:5044-5635` |
| `add32_f10_s18_g1_wrap` | `add[32] (3,128,730)` | `proof:4980-5042` |
| `fl_buf_write_lo` | `write(ab=4,w=256)` | `proof:6576-6581` |
| `fl_buf_write_hi` | `write(ab=4,w=64)` | `proof:6576-6581` |
| `fl_buf_read_lo` | `read(ab=4,w=256)` | `proof:6543-6574` |
| `fl_buf_read_hi` | `read(ab=4,w=64)` | `proof:6543-6574` |
| `st_zero_write` | `store(ab=5,w=64)` | `proof:6753-6786` |
| `independent_uniform_random256` | `rng256 (0 g)` | `proof:6753-6786` |
| `preproc_disc_cd_mem` | `store(ab=15,w=64)` | `proof:4254-4312` |
| `preproc_subword_ea_add` | `4*add[64](314)` | `proof:898-902` |
| `preproc_subword_bounds` | `4*unsigned_compare[64](253)` | `proof:898-902` |
| `preproc_subword_shift_align` | `4*var_lshift[256](6137)` | `proof:898-902` |
| `preproc_subword_mask_and` | `6*and[256](256)` | `proof:898-902` |
| `preproc_subword_merge_or` | `4*or[256](256)` | `proof:898-902` |
| `preproc_subword_ctrl` | `4*select[256](768)` | `proof:898-902` |
| `preproc_int64_subtract` | `subtract[64](314)` | `proof:892-895` |
| `target_compressions` | `64*N_39 (67133)` | `proof:4864-4902` |
| `cfg_1hot_online` | `DC-1 (3*DEC)` | `proof:6583-6669` |
| `call_ret_online` | `DC-2 (4*1085+198)` | `proof:6753-6786` |
| `recover_b0_verify_compressions` | `DC-3 (128*N_39)` | `proof:4904-4912` |
| `we_predicated_state_online` | `DC-4 (85,384,441,606)` | `proof:6679-6751` |
| `exit_serial_carry` | `DC-5 (26,102)` | `proof:6753-6786` |
| `found_output_serial_shift` | `DC-6 (70,416)` | `proof:6753-6786` |
| `found_output_gate_envelope` | `DC-7 (277,498,123,648,705,915,299,137)` | `proof:6753-6786` |
| `preproc_disc_cd_alu_and_verify` | `DC-8 (64*3,024,308*(2^46+2^44)+fixed)` | `proof:4254-4312` |
- `r39_w2_pkg_v6i.c`: `plain_static_funcs=0 | extern=2` (`r39_w2_run_sw_with_b0`, `r39_find_sha256_r39_collision`), `switch=0`, `goto=0`, zero mutable globals/statics, zero recursion.
- `r39_appc_v6i.c`: `plain_static_funcs=81 | static_inline=66 (+1 fwd decl) | extern=4` (`r39_appc_d_chg_test`, `r39_appc_repair_r8_11`, `r39_appc_vrf_g`, `r39_appc_discover_advice_v6e`), `switch=0`, `goto=0`, `data=0`, `nm -u` empty, zero recursion (all 151 bodies censused in `Table DC-8a`).
- Deepest acyclic stack chains (`-ffreestanding -fstack-usage`, worst across all 6 builds): `AppA` `r39_find_sha256_r39_collision(1200)+r39_w2_run_sw_with_b0(1600)+w2_run_u14b_pair(448)+w2_run_dt_dr(416)+w2_drain_ok(336)+w2_stage3_check(1536) = 5,536 B`; `AppC` (`gcc 15.2.0 -O2` measured) `r39_appc_discover_advice_v6e(1872)+r39_appc_repair_r8_11(4256)+p2_eq_sum_diff(1776)+analyze(464)+leaf(464) <= 8,832 B`. Both `<< STACK_UPPER_B = 24,576 B` (`>= 2.7x` headroom).
| Region | Logical Base / Bounds | Element / Width | Access Type | Pricing Row |
|---|---|---|---|---|
| `fl_buf[16]` | `base=ctx+fl_buf`, `idx=fl_n in [0,15]` | `w2_item16_t == 40 B` (`cv[8]` 256b + `y0,meta2` 63b) | Runtime-indexed write + fixed 16-iter read (`ab=4`) | `fl_buf_{write,read}_{lo,hi}` |
| `w2_stage3_check` | Pure registers only (`0 B` RAM) | Scalar `u1`/`u32` | Zero stack array, zero variable shifts | `int1_s3_*` / `DC-1` |
| `AppC` 165 slots + `C_SCALARS` (`g_arena[228000]`) | `818,912 B <= 1,048,576 B` (`ab_256=15`, Sec 3c) | `u8`/`u16`/`u32`/`u64` (`store(15,64)` + 6x subword) | Runtime-indexed CDCL arena + all arrays (`appc_mem_tick` + `g_cd_abort`) | `preproc_disc_cd_mem` + `preproc_subword_*` |
| `st` (`w2_stats_t`) | `i in [0,100]` (`808 B`, padded to `32` 256b words = `1,024 B`) | `u64` (`store(ab_256=5, w=64) = 125,195 g`) | Per-window zeroing loop (`ab_256=5`) | `st_zero_write` |
- Simultaneous unified peak RAM (`AppA + AppC + stack + advice <= 1 MiB` across all 6 builds, worst-case `x86_64 clang -O2`): `81234 + 935217 + 24576 + 1024 = 1042051 B <= 1,048,576 B` (`mem=20`, `6525 B` spare; `data=0` on both TUs; `AppA bss=0`, `AppC bss=803,070 B` clang / `803,344 B` gcc / `802,848-802,908 B` arm64).
## 8. Panel Summary, 30-Counter Skew+Cantelli+Poisson Table & Sensitivity
- Primary panel (`n=1024`, `W_CV=16384`, `aborts=0`, `r26_miss=0`, `found=0`): `claws/CV=34.133`, `f10/cl=0.10058`, `s17/f10=0.12497`, `g1_hits=892`, `twin F0_0/F0_1 claws=(280178.2, 279061.5) s17=(3521.9, 3506.9)` (`ratio=0.99577`).
- Cross-check panel (`n=128`, `W_CV=16384`, `seed=0x7f6e5d4c3b2a1908`, `aborts=0`, `r26_miss=0`): `claws/CV=34.131`, `f10/cl=0.10052`, `s17/f10=0.12500`, `w600_mean=5047.390`, `w600_max=5382.51`.
- `w600`: `pooled=3100480660`, `mean=5046.355241`, `sd=120.052378`, `max=5399.81 < M_SCORE=5500`, `eps_mp=116.320830`, `mu_lcb_mp=4930.034410`, `mu_eff=4823.493910`, `cls[0..5]=[2889042, 0, 2889109, 1050170, 58007, 311162]`, `R26 s17 i16=[2889042, 0, 0, 0, 2889109, 0, 524664, 525506, 0, 0, 29275, 28732, 155457, 0, 155705, 0]` (geom cross-check: `lo_m=3005226095446`, `mu_lcb_geom=5008.710159`).
- 30-counter abort totals: `sum_cant_raw=0.015795` (`min z_raw=31.77`), `sum_29_adj=0.019089`, `max |skew_29|=0.133615 <= 0.134`, `g1_pois=2.675e-90` (`lam_hi=0.998478`), `g1_cant=2.816e-04`, `p_abort_adj30=0.019371` (`min z_adj=28.67`, `ci_fail_tot=5.105e-04`).
| Counter | Macro | Min | Mean | SD | Max | Limit | Max Util | `z_raw` | `p_cant_raw` | `z_adj` | `p_cant_adj` | `skew` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `pushes` | `R39_W2_CAP_PUSH` | 791,247 | 794,597.2 | 1,153.4 | 797,803 | 847,872 | 94.09% | 46.19 | 4.69e-04 | 41.73 | 5.74e-04 | +0.0384 |
| `flushes` | `R39_W2_CAP_FL` | 49,453 | 49,662.8 | 72.1 | 49,863 | 53,248 | 93.64% | 49.73 | 4.04e-04 | 44.94 | 4.95e-04 | +0.0382 |
| `claws` | `R39_W2_CAP_CLAW` | 555,320 | 559,239.7 | 1,060.4 | 562,262 | 598,016 | 94.02% | 36.57 | 7.47e-04 | 33.01 | 9.17e-04 | -0.1018 |
| `s3_kp` | `R39_W2_CAP_S3KP` | 3,269,315 | 3,290,162.6 | 6,726.8 | 3,310,175 | 3,506,176 | 94.41% | 32.11 | 9.69e-04 | 28.98 | 1.19e-03 | -0.1039 |
| `f10` | `R39_W2_CAP_F10` | 52,600 | 56,245.7 | 1,138.7 | 60,564 | 131,072 | 46.21% | 65.71 | 2.32e-04 | 59.42 | 2.83e-04 | -0.0268 |
| `s17` | `R39_W2_CAP_S18` | 6,484 | 7,028.8 | 165.8 | 7,504 | 32,768 | 22.90% | 155.25 | 4.15e-05 | 140.55 | 5.06e-05 | -0.0443 |
| `pass512` | `R39_W2_CAP_S1P512_BLK` | 261,072 | 262,135.2 | 354.0 | 263,156 | 290,322 | 90.64% | 79.63 | 1.58e-04 | 72.03 | 1.93e-04 | +0.0251 |
| `par1` | `R39_W2_CAP_S1PAR1_BLK` | 260,488 | 262,121.0 | 561.1 | 263,884 | 290,322 | 90.89% | 50.26 | 3.96e-04 | 45.42 | 4.84e-04 | +0.0922 |
| `base` | `R39_W2_CAP_S1BASE_BLK` | 522,144 | 524,270.3 | 707.9 | 526,312 | 564,515 | 93.23% | 56.85 | 3.09e-04 | 51.39 | 3.79e-04 | +0.0251 |
| `mc0` | `R39_W2_CAP_S1MC0_BLK` | 302,986,290 | 304,312,910.1 | 440,775.8 | 305,542,583 | 323,338,063 | 94.50% | 43.16 | 5.36e-04 | 38.99 | 6.57e-04 | +0.0329 |
| `b17` | `R39_W2_CAP_S1B17_BLK` | 295,949,467 | 297,244,561.8 | 428,703.4 | 298,481,219 | 315,854,207 | 94.50% | 43.41 | 5.30e-04 | 39.21 | 6.50e-04 | +0.0424 |
| `d23` | `R39_W2_CAP_S1D23_BLK` | 2,345,074 | 2,359,078.7 | 3,887.3 | 2,371,390 | 2,516,124 | 94.25% | 40.40 | 6.12e-04 | 36.49 | 7.51e-04 | -0.0057 |
| `f9` | `R39_W2_CAP_S1F9_BLK` | 779,881 | 784,835.7 | 1,362.8 | 789,225 | 838,708 | 94.10% | 39.53 | 6.40e-04 | 35.70 | 7.84e-04 | -0.0639 |
| `dtc` | `R39_W2_CAP_S2DTC_BLK` | 4,986,714 | 5,033,249.2 | 16,518.7 | 5,090,255 | 5,983,859 | 85.07% | 57.55 | 3.02e-04 | 52.02 | 3.69e-04 | +0.0284 |
| `okab` | `R39_W2_CAP_S2OKAB_BLK` | 464,121,381 | 467,326,005.9 | 891,464.8 | 469,822,217 | 497,176,425 | 94.50% | 33.48 | 8.91e-04 | 30.22 | 1.09e-03 | -0.0961 |
| `dokl` | `R39_W2_CAP_S2DOKL_BLK` | 637,314,632 | 641,727,921.7 | 1,224,929.4 | 645,130,496 | 682,692,183 | 94.50% | 33.44 | 8.93e-04 | 30.18 | 1.10e-03 | -0.0907 |
| `fin` | `R39_W2_CAP_S2FIN_BLK` | 599,750,343 | 603,978,117.4 | 1,145,004.5 | 607,248,286 | 642,595,489 | 94.50% | 33.73 | 8.78e-04 | 30.44 | 1.08e-03 | -0.0987 |
| `o19` | `R39_W2_CAP_S2O19_BLK` | 318,732,712 | 320,866,581.3 | 616,580.1 | 322,776,290 | 341,563,833 | 94.50% | 33.57 | 8.87e-04 | 30.30 | 1.09e-03 | -0.0893 |
| `o24` | `R39_W2_CAP_S2O24_BLK` | 69,756,024 | 70,189,043.4 | 136,235.9 | 70,615,044 | 74,725,657 | 94.50% | 33.30 | 9.01e-04 | 30.05 | 1.11e-03 | -0.0940 |
| `a28` | `R39_W2_CAP_S2A28_BLK` | 34,878,805 | 35,094,536.8 | 68,116.2 | 35,306,929 | 37,370,893 | 94.48% | 33.42 | 8.95e-04 | 30.16 | 1.10e-03 | -0.0941 |
| `s3p` | `R39_W2_CAP_S2S3P_BLK` | 4,390,672 | 4,421,086.0 | 8,800.3 | 4,447,869 | 4,709,668 | 94.44% | 32.79 | 9.29e-04 | 29.59 | 1.14e-03 | -0.1031 |
| `l5` | `R39_W2_CAP_S3L5_BLK` | 21,790,780 | 21,934,313.3 | 45,188.7 | 22,078,308 | 23,370,921 | 94.47% | 31.79 | 9.88e-04 | 28.69 | 1.21e-03 | -0.0998 |
| `l11` | `R39_W2_CAP_S3L11_BLK` | 19,611,828 | 19,740,763.1 | 40,651.6 | 19,863,408 | 21,032,216 | 94.44% | 31.77 | 9.90e-04 | 28.67 | 1.22e-03 | -0.1099 |
| `l16` | `R39_W2_CAP_S3L16_BLK` | 19,378,412 | 19,508,703.8 | 40,339.9 | 19,621,848 | 23,403,179 | 83.84% | 96.54 | 1.07e-04 | 87.36 | 1.31e-04 | -0.1311 |
| `l17` | `R39_W2_CAP_S3L17_BLK` | 30,275,180 | 30,482,097.3 | 63,521.0 | 30,663,148 | 35,499,929 | 86.38% | 78.99 | 1.60e-04 | 71.46 | 1.96e-04 | -0.1277 |
| `l18` | `R39_W2_CAP_S3L18_BLK` | 32,698,600 | 32,920,902.2 | 71,164.9 | 33,123,800 | 38,725,729 | 85.53% | 81.57 | 1.50e-04 | 73.79 | 1.84e-04 | -0.1237 |
| `l20` | `R39_W2_CAP_S3L20_BLK` | 30,666,004 | 30,888,703.9 | 65,365.4 | 31,076,676 | 36,306,379 | 85.60% | 82.88 | 1.46e-04 | 74.98 | 1.78e-04 | -0.1336 |
| `l24` | `R39_W2_CAP_S3L24_BLK` | 14,221,472 | 14,340,867.9 | 35,018.4 | 14,445,360 | 17,112,869 | 84.41% | 79.16 | 1.60e-04 | 71.61 | 1.95e-04 | -0.0443 |
| `s3_sol` | `R39_W2_CAP_S3SOL_BLK` | 52,600 | 56,245.7 | 1,138.7 | 60,564 | 129,032 | 46.94% | 63.92 | 2.45e-04 | 57.80 | 2.99e-04 | -0.0268 |
| `g1` | `R39_W2_CAP_G1` | 0 | 0.9 | 1.0 | 5 | 64 | 7.81% | 65.89 | 2.30e-04 | 59.59 | 2.82e-04 | +1.1336 |
## 9. Explicit Heuristic Index (`H1, H2, H3, H4, H5, H6, H7, H8` `score-critical`; `H9` `supporting`)
- `H1-indep-draws` (`score-critical`): 2 uniform 256-bit Block-0 seeds per window from `independent_uniform_random256`; unevidenceable randomness premise (not proved by deterministic witness pairs).
- `H2-o18-spine` (`score-critical`): `O=18` spine advice (1,024 B budget, `adv=10`, complete 183-literal `>0xFFFF` census: `c=452 B`, `b+c=544 B`, ALL `748 B <= 1,024 B`) yields 144 distinct valid `S17*` targets (`r39-v6i-o18-spine`).
- `H3-trail-recovery` (`score-critical`): Stage-3 9-level solver, `cvi` packing, `w2_b0_verify`, `m0!=m1`, `R26`, `Fw(w8)`, `step18_ok`, and recovery produce exact 39R collisions (`r39-v6i-real-vectors`).
- `H4-s1-s2-yield` (`score-critical`): twin `F0_0+F0_1` (`+0x80`) Stage-1 (`~34.1` claws/CV) and `DR1+DJ1+DR0+DJ0` across `O=18` (`f10/cl~0.101`, `s17/f10~0.125`) observed across `n=1024` + `n=128`.
- `H5-advice-construction-cost` (`score-critical`): zero-advice `v22` SAT `seed=29` (`28,652,997` confs / `59` min, external run) + exact `C-nn` CDCL Phase 2a (`S0` matches `10/13` base + `a8..11`/`e12..14` = `17/20` identically, `g17` shifted by `O18[0]`) + zero-literal `O=18` DFS Phase 2b + 16-check `vrf_g` Phase 2c (`ok=1, fc=0` on both `S0` and `w0`, `raw_s29` `fc=14`). Bounded in `B_pre_only` with `CD_MEM_LIM=2^44`, `CD_ALU_LIM=2^46`, `ab_256=15`, `K_MEM_DEREF=16`, `BUILD_REFS_PAD=1,048,576`, `VRF_G_PAD=8,388,608`, 6x `preproc_subword_*`, `preproc_int64_subtract`, and complete 151-function `DC-8` (`no_attack_cost_inference`, `adds_statistical_power=0`; trail template counted in `1,024 B` advice budget (`adv=10`, `480 B` spare vs `b+c=544 B`)).
- `H6-panel-provenance-and-transfer` (`score-critical`): `H6'` shared-tape premise; participant-produced non-holdout panel wrt organizer (`n=1024` primary + `n=128` cross-check, `holdout_nonce=null`, zero organizer holdout claimed). All 1,024 `w600` ints and 29 skews embedded live in `r39-v6i-w600-lcb`.
- `H7-caps-and-lfsr7x7` (`score-critical`): hard `borrow_cmp` caps, 23x `LFSR-7x7` guards (21-gate fused `en`-gated LFSR7 verified across all 256 states), zero switches/gotos in both TUs, and standalone 23/23 forced-bit Stage-3 proof (`r39-v6i-s3-9level-lfsr`).
- `H8-w600-eb-budget` (`score-critical`): `W600_16`/`TAU`/`OVHI=60.7` + full `3x110` sweep (`r39-v6i-tail`) + live Maurer-Pontil EB LCB minus Bonferroni abort loss (`r39-v6i-w600-lcb`): conditional on `H1`/`H4`/`H6`/`H8`, `p_succ_cond=0.390700 >= 0.39070 > 0.39`. Analysis-reliability tolerances (`delta_EB=1/1600`, `delta_CI=0.001`, actual `ci_fail_tot=5.105e-04`) are reported separately and NOT multiplied into algorithmic `success_probability`. Explicit disclosure: `2^-32 * phi` is an extra conservative correlation reserve (not a theorem for arbitrary correlated pairs) under `H6'` shared-tape premise.
- `H9-deterministic-replay-scope` (`supporting`): `adds_statistical_power=0`, `independent_panel_count=1`, `holdout_nonce_present=0`. Deterministic witness pairs and algebraic/fuel checks verify harness execution and invariants only; zero probability, confidence power, or attack-cost inference.
## 10. Measured v6i Freestanding Sizes (pinned `Apple clang version 21.0.0 / gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / Ubuntu clang version 21.1.8 (6ubuntu1)`, `-ffreestanding -fno-stack-protector -fno-builtin -Wall -Wextra -Werror`)
- `r39_w2_pkg_v6i.c`: `arm64 clang -Os=48992 B / -O2=52176 B`; `x86_64 gcc -Os=59488 B / -O2=70908 B`; `x86_64 clang -Os=76004 B / -O2=81234 B` (`data=0, bss=0, nm -u = independent_uniform_random256, fp_ops=0` FP arithmetic; `10-11 fmov` GPR<->SIMD moves per arm64 object for integer spills).
- `r39_appc_v6i.c`: `arm64 clang -Os=872620 B / -O2=916256 B`; `x86_64 gcc -Os=862359 B / -O2=903344 B`; `x86_64 clang -Os=876999 B / -O2=935217 B` (`data=0, nm -u` empty, `fp_ops=0` FP arithmetic with `7-17 fmov` GPR<->SIMD register moves per arm64 object for integer spills). Unified `AppA+AppC`: `arm64 -Os=921,612 / -O2=968,432`; `x86_64 gcc -Os=921,847 / -O2=974,252`; `x86_64 clang -Os=953,003 / -O2=1,016,451` B (all `<= 1,048,576 B` incl. `24,576 B` stack + `1,024 B` advice).
## 11. Verbatim Freestanding C99 Source (`r39_appc_v6i.c` & `r39_w2_pkg_v6i.c`)
```c
/* Clean-room freestanding C99 SHA-256 r=39 Appendix C v6e (zero libc, zero floats).
 * Phase 1:  mem=20 procedural word-level MNS+CDCL solver (k=0, zero advice/W0/r13/O18).
 * Phase 2a: pure-C99 r=9..13 dT1+dT2+a6[31]+R26_M CDCL solver reusing Phase-1 buffers.
 * Phase 2b: zero-literal g16'/w17 DFS O=18 extension scan (o18_tbl[64][8], 2,048 B).
 * Phase 2c: strict 16-check fuel-enforced r39_appc_vrf_g() incl. r=9,10,11 T1!
 * Pure ASCII. Zero switches, zero gotos, zero malloc, zero floats, nm -u empty.
 */
#include <stdint.h>
#include <stddef.h>

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
typedef int32_t  i32;
typedef uint8_t  u1;

#define APPC_N_OCT        18u
#define APPC_N_TARGETS    144u
#define APPC_O18_CAP      64u
#define APPC_CD_MEM_LIM   (1ULL << 44)
#define APPC_CD_ALU_LIM   (1ULL << 46)
#define APPC_MAX_SEEDS    64u
#define APPC_CONF_CAP     33554432ULL

typedef struct {
    u32 dw8, dw9, dw10, dw12;
    u32 f9_tgt, ot_step, dt_step, pair_step;
    u32 dA[11];
    u32 dE[11];
} appc_trail_t;

typedef struct {
    u32 a4_7[4];
    u32 e8_11[4];
    u32 w12_15[4];
    u32 g16, g17;
    u32 dw11;
    u32 el14, er14;
    u32 al15, ar15, el15, er15;
    u32 al16, ar16, el16, er16;
    u32 a17, el17, er17, dx17, de17;
} appc_spine_t;

static inline u32 appc_ctz32(u32 x) {
    u32 n = 0u;
    if (x == 0u) return 32u;
    while ((x & 1u) == 0u) { x >>= 1u; n++; }
    return n;
}
static u64 g_cd_mem, g_cd_mem_lim, g_cd_alu, g_cd_alu_lim;
static u8  g_cd_abort;
static inline u8 appc_d_chg(u64 *cd, u64 lim, u64 cost);
static u8 appc_mem_tick(u64 cost) {
    if (g_cd_abort || cost == 0ULL) return (u8)(!g_cd_abort);
    if (g_cd_mem_lim && !appc_d_chg(&g_cd_mem, g_cd_mem_lim, cost)) {
        g_cd_abort = 1u;
        return 0u;
    }
    return 1u;
}
static inline void appc_memset_u8(u8 *dst, u8 val, u32 n) {
    if (n == 0u || g_cd_abort) return;
    if (g_cd_mem_lim && !appc_d_chg(&g_cd_mem, g_cd_mem_lim, (u64)n)) { g_cd_abort = 1u; return; }
    for (u32 i = 0u; i < n; i++) dst[i] = val;
}
static inline void appc_memcpy_u8(u8 *dst, const u8 *src, u32 n) {
    if (n == 0u || g_cd_abort) return;
    if (g_cd_mem_lim && !appc_d_chg(&g_cd_mem, g_cd_mem_lim, (u64)n * 2ULL)) { g_cd_abort = 1u; return; }
    for (u32 i = 0u; i < n; i++) dst[i] = src[i];
}
static inline u8 appc_d_chg(u64 *cd, u64 lim, u64 cost) {
    if (*cd >= lim || cost > lim - *cd) {
        *cd = lim;
        if (cd == &g_cd_mem || cd == &g_cd_alu) g_cd_abort = 1u;
        return 0u;
    }
    *cd += cost;
    return 1u;
}


/* === Public trail constants (39 words = 156 B; zero W0 / r=13 / O18!) === */
static const u32 K18[18] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u
};
static const u32 TR_DA[10] = {
    0x80000000u,0x90ebe1c0u,0xfffffe01u,0x00000000u,0xfd400000u,
    0x00000000u,0x80000040u,0x2013fe40u,0xf9fe0000u,0x00000000u
};
static const u32 TR_DE[10] = {
    0x80000000u,0xf0efdfc0u,0x41cf9eaeu,0xaf13f9c0u,0xfd400240u,
    0x00000000u,0x00000018u,0xe0040000u,0xffffe200u,0xfef7c801u
};
static const u32 TR_DXA[10] = {
    0x80000000u,0x00000000u,0x00000000u,0x00000000u,0x02c00000u,
    0x00000000u,0x80000040u,0x20140240u,0x06020000u,0x00000000u
};
static const u32 TR_DXE[10] = {
    0x80000000u,0x7f106040u,0x00000000u,0x00000000u,0x02c00240u,
    0x00000000u,0x00000028u,0x20040000u,0x00002200u,0x01084801u
};
static const u32 TR_DW6[6] = {
    0xffdfd000u, 0u, 0u, 0u, 0xeeffe000u, 0x80000000u
};
static const u32 OCT_PTS[8] = {
    0u, 0x80u, 0x08000400u, 0x08000480u,
    0xffe00000u, 0xffe00080u, 0x07e00400u, 0x07e00480u
};

/* === Variable layout (var 0 = constant FALSE) === */
#define W_LA(r)    ((r) - 4u)
#define W_LE(r)    (14u + (r) - 8u)
#define W_RA9      24u
#define W_RA10     25u
#define W_RA13     26u
#define W_RE10     27u
#define W_RE11     28u
#define W_RE13     29u
#define W_G17      30u
#define W_G16      31u
#define N_PRIM_W   32u
#define V_PRIM0    1u
#define V_ADD0     (V_PRIM0 + N_PRIM_W * 32u)   /* 1025 */
#define V_T20      (V_ADD0 + 7u * 31u)          /* 1242 */
#define V_DT20     (V_T20 + 20u * 93u)          /* 3102 */
#define V_DT10     (V_DT20 + 10u * 124u)        /* 4342 */
#define V_G17C0    (V_DT10 + 6u * 124u)         /* 5086 */
#define V_WOCT_S0  (V_G17C0 + 93u)              /* 5179: 7*32 = 224 w17+off sums */
#define V_WOCT_C0  (V_WOCT_S0 + 7u * 32u)       /* 5403: 7*31 = 217 carries */
#define V_M17C0    (V_WOCT_C0 + 7u * 31u)       /* 5620: 31*4 = 124 maj17 carries */
#define V_D17C0    (V_M17C0 + 124u)             /* 5744: 31*4 = 124 dt1_17 carries */
#define V_G16C0    (V_D17C0 + 124u)             /* 5868: 31*3 = 93 g16 carries */
#define V_G16S0    (V_G16C0 + 93u)              /* 5961: 19 g16+DW9 sum bits (13..31) */
#define V_G16PC0   (V_G16S0 + 19u)              /* 5980: 18 g16+DW9 carries (13..30) */
#define V_G16DC0   (V_G16PC0 + 18u)             /* 5998: 31*4 = 124 ds1(g16) carries */
#define NG_VARS    (V_G16DC0 + 124u)            /* 6122 */

#define EQ_ADD0    0u   /* 0..6 */
#define EQ_T20     7u   /* 7..26 */
#define EQ_DT20    27u  /* 27..36 */
#define EQ_DT10    37u  /* 37..42 */
#define EQ_G17     43u  /* 43 */
#define EQ_OCT0    44u  /* 44 */
#define EQ_WLIN    45u  /* 45: k=0..3 s0/s1 XOR3s (24 cols) */
#define EQ_ERNG    46u  /* 46: exact e17/a17 range clauses */
#define EQ_MAJ17   47u  /* 47: k=0 maj17 diff == 0x40 */
#define EQ_DT1_17  48u  /* 48: k=0 S1+ch diff == 0x7fffffa8 */
#define EQ_WOCT0   49u  /* 49..55: w17 + OCT_PTS[1..7] */
#define EQ_WLIN2   56u  /* 56: k=4..7 s0/s1 XOR3s (24 cols) */
#define EQ_G16     57u  /* 57: g16 + a12 + e12 + S1(e15) + ch(e15,e14,e13) + K18[16] == e16 */
#define EQ_G16P    58u  /* 58: g16 + DW9 (0xeeffe000) == g16p (bits 13..31) */
#define EQ_G16D    59u  /* 59: s1(g16p) - s1(g16) == -DW11 (0x14043658) */
#define N_EQS      60u

#ifndef ARENA_SZ
#define ARENA_SZ   228000u /* 456,000 B = 445.3 KiB (4-u16 header, len>=3) */
#endif
#ifndef MAX_CLS
#define MAX_CLS    16384u  /* 112,000 B (+40% short LBD-2 capacity!) */
#endif
#ifndef MAX_BIN
#define MAX_BIN    3584u   /* 36,864 B data+nxt: HBR<=2500, peak~2879, +1729 learnt headroom */
#endif
#define NO_OFF     0xffffffffu
#define NO_OFF16   0xffffu
#define NO_BIN     0xffffu
#define NO_VAR     0xffffu
#define UNDEF      2u
#define MAX_CL_LEN 512u
#define MAX_TMP_CL 1024u
#define BIT_BYTES  ((NG_VARS + 7u) / 8u)
#define MAX_VREFS  18u /* max (eq, col) refs per var? Use small CSR var->(eq,col) list! */
#define REF_CAP    (27008u) /* pass-0 raw count=26872; dedup REF_USED=23675 (47,350 B) */

/* Static arrays (all accounted in --sizes for addressed_memory_caps!) */
static u8  g_val[NG_VARS];
static u16 g_level[NG_VARS];
static u16 g_pos[NG_VARS];
static u32 g_reason[NG_VARS]; /* 0=dec/unit; low2==1->arena; low2==2->bin(fl<<2); low2==0->eq */
static u16 g_trail[NG_VARS];
static u16 g_heap[NG_VARS];
static u16 g_hpos[NG_VARS];
static u32 g_act[NG_VARS];
static u16 g_rep[NG_VARS];    /* ALWAYS flat: rep_lit(l) = g_rep[l>>1] ^ (l&1) */
static u16 g_alias_next[NG_VARS]; /* singly-linked list of original vars merged into root v */
static u8  g_phase[BIT_BYTES];
static u8  g_best_ph[BIT_BYTES];
static u8  g_tgt_ph[BIT_BYTES];
static u8  g_walk_ph[BIT_BYTES];
static u8  g_walk_best[BIT_BYTES];
static u8  g_seen[BIT_BYTES];
static u8  g_lvmark[BIT_BYTES];
static u8  g_p0_val[BIT_BYTES];
static u8  g_p0_set[BIT_BYTES];
static u8  g_r_seen[BIT_BYTES];
static u8  g_lock_off[((ARENA_SZ / 4u) + 7u) / 8u];

static u16 g_watch_head[NG_VARS * 2u];
static u16 g_arena[ARENA_SZ];
static u16 g_cl_list[MAX_CLS];
static u16 g_bin_l0[MAX_BIN];
static u16 g_bin_l1[MAX_BIN];
static u16 g_bin_nxt[MAX_BIN * 2u];
static u16 g_bin_head[NG_VARS * 2u];
static u16 g_tmp_cl[MAX_TMP_CL + 8u];
static u16 g_tmp_lbd_lvs[MAX_TMP_CL + 8u];
static u16 g_ant[MAX_CL_LEN + 8u];
static u16 g_min_ant[MAX_CL_LEN + 8u];
static u16 g_seen_list[MAX_CL_LEN * 4u];
static u16 g_min_stk[256]; /* iterative minimization stack (zero recursion!) */
static u8  g_shk_mark[BIT_BYTES];
static u16 g_shk_seen[256];
static u16 g_shk_ant[MAX_CL_LEN + 8u];

/* Exact per-variable -> (eq, col) CSR map! Packed u16 = (eq << 5) | col (eq<45, col<32 -> 11 bits!)
 * Eliminates scanning all 32 columns when 1 variable changes -> ~6-10x faster propagation! */
static u16 g_ref_head[NG_VARS + 1u];
static u16 g_ref_data[REF_CAP];
static u32 g_ref_used;
static u32 g_eq_dcols[N_EQS];
static u64 g_dirty;

/* Solver state & saturating accounting counters */
static u32 g_n_cl, g_arena_top, g_bin_top, g_bin_perm_top, g_trail_top, g_qhead, g_dec_lvl, g_heap_sz, g_act_inc;
static u64 g_rng, g_conflicts, g_decisions, g_propagations;
static u64 g_equivs, g_p0_units, g_cl0_cnt;
static u32 g_reduce_lim, g_reduce_confl_lim, g_rephase_lim, g_rephase_mode, g_probe_lim, g_probe_cur, g_best_trail, g_tgt_trail;
static u32 g_viv_lim, g_viv_cur, g_walk_lim, g_phase_switch_c, g_luby_idx, g_luby_lim, g_reph_interval;
static u64 g_cur_seed;
static u16 g_dyn_lits[48];
static u32 g_dyn_len;
static u32 g_br_mode; /* 0=r12..13 bridge, 1=r16..17 bridge, 2=r13 focus, 3=balanced */
static u32 g_ema_fast, g_ema_slow, g_last_restart_c, g_stable_mode;
static u32 g_confl_off, g_confl_len, g_confl_sub;
static u16 g_confl_lits[128];
static u32 g_in_reason, g_r_pos_lim, g_r_skip_v, g_r_len;
static u16 g_r_buf[256];
static u32 g_k_bits, g_k_val;


/* Saturating counters (sat_inc) covering every inner loop & memory array class */
typedef struct {
    u64 prop_col, term_eval, watch_scan, arena_rw, heap_op;
    u64 analyze_step, min_step, reduce_step, probe_step, equiv_merge;
    u64 var_rw, oct_chk, viv_step, dyn_cancel, walk_step;
    u64 bin_rw, otfs_hit, shrink_lit, hbr_bin;
} acnt_t;
static u32 g_phase2_cnf;
static u32 g_o18_tbl[APPC_O18_CAP][8];
static acnt_t g_cnt;

static inline void sat_add(u64 *p, u64 d) {
    if (g_cd_abort || d == 0ULL) return;
    if (UINT64_MAX - *p < d) *p = UINT64_MAX;
    else *p += d;
    if (p == &g_cnt.arena_rw || p == &g_cnt.bin_rw || p == &g_cnt.var_rw || p == &g_cnt.watch_scan || p == &g_cnt.heap_op) {
        if (!appc_d_chg(&g_cd_mem, g_cd_mem_lim, d)) g_cd_abort = 1u;
    } else {
        if (!appc_d_chg(&g_cd_alu, g_cd_alu_lim, d)) g_cd_abort = 1u;
    }
}

static inline u8   get_bit(const u8 *a, u32 i) { return (u8)((a[i >> 3u] >> (i & 7u)) & 1u); }
static inline void set_bit(u8 *a, u32 i)       { a[i >> 3u] |= (u8)(1u << (i & 7u)); }
static inline void clr_bit(u8 *a, u32 i)       { a[i >> 3u] &= (u8)~(1u << (i & 7u)); }

static inline u64 rng_next(void) {
    u64 x = g_rng; x ^= x >> 12u; x ^= x << 25u; x ^= x >> 27u; g_rng = x;
    return x * 2685821657736338717ULL;
}
static inline u32 rotr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 S0_u32(u32 x) { return rotr32(x,2u)^rotr32(x,13u)^rotr32(x,22u); }
static inline u32 S1_u32(u32 x) { return rotr32(x,6u)^rotr32(x,11u)^rotr32(x,25u); }
static inline u32 s0_u32(u32 x) { return rotr32(x,7u)^rotr32(x,18u)^(x>>3u); }
static inline u32 s1_u32(u32 x) { return rotr32(x,17u)^rotr32(x,19u)^(x>>10u); }
static inline u32 ch_u32(u32 e,u32 f,u32 g) { return g ^ (e & (f ^ g)); }
static inline u32 maj_u32(u32 a,u32 b,u32 c) { return b ^ ((a ^ b) & (b ^ c)); }

/* Flat 1-load canonical literal lookup! */
static inline u16 rep_lit(u16 l) {
    return (u16)(g_rep[l >> 1u] ^ (l & 1u));
}
static inline u8 fval(u16 l) {
    u8 v = g_val[l >> 1u];
    return (v == UNDEF) ? UNDEF : (u8)(v ^ (l & 1u));
}
static inline u8 lit_val(u16 l) {
    return fval(l);
}

static inline u16 plit(u32 w, u32 b) { return (u16)((V_PRIM0 + w * 32u + b) << 1u); }
static u16 lit_a(u32 side, u32 r, u32 b) {
    if (r < 8u || side == 0u) return plit(W_LA(r), b);
    if (r == 9u)  return plit(W_RA9, b);
    if (r == 10u) return plit(W_RA10, b);
    if (r == 13u) return plit(W_RA13, b);
    return (u16)(plit(W_LA(r), b) ^ ((TR_DXA[r - 8u] >> b) & 1u));
}
static u16 lit_e(u32 side, u32 r, u32 b) {
    if (side == 0u) return plit(W_LE(r), b);
    if (r == 10u) return plit(W_RE10, b);
    if (r == 11u) return plit(W_RE11, b);
    if (r == 13u) return plit(W_RE13, b);
    return (u16)(plit(W_LE(r), b) ^ ((TR_DXE[r - 8u] >> b) & 1u));
}
static inline u16 lit_c_add(u32 id, u32 b)         { return (u16)((V_ADD0 + id * 31u + b) << 1u); }
static inline u16 lit_c_t2(u32 id, u32 b, u32 k)   { return (u16)((V_T20 + id * 93u + b * 3u + k) << 1u); }
static inline u16 lit_c_dt2(u32 id, u32 b, u32 k)  { return (u16)((V_DT20 + id * 124u + b * 4u + k) << 1u); }
static inline u16 lit_c_dt1(u32 id, u32 b, u32 k)  { return (u16)((V_DT10 + id * 124u + b * 4u + k) << 1u); }

static inline u16 lit_woct_s(u32 k, u32 b) { /* k in 1..7 */
    u32 off = OCT_PTS[k], lsb = (u32)appc_ctz32(off);
    if (b < lsb) return plit(W_G17, b);
    return (u16)((V_WOCT_S0 + (k - 1u) * 32u + b) << 1u);
}
static inline u16 lit_woct_c(u32 k, u32 b) { return (u16)((V_WOCT_C0 + (k - 1u) * 31u + b) << 1u); }
static inline u16 lit_c_m17(u32 b, u32 k)  { return (u16)((V_M17C0 + b * 4u + k) << 1u); }
static inline u16 lit_c_d17(u32 b, u32 k)  { return (u16)((V_D17C0 + b * 4u + k) << 1u); }
static inline u16 lit_c_g17(u32 b, u32 k)          { return (u16)((V_G17C0 + b * 3u + k) << 1u); }
static inline u16 lit_c_g16(u32 b, u32 k)          { return (u16)((V_G16C0 + b * 3u + k) << 1u); }
static inline u16 lit_g16p(u32 b)                  { return (b < 13u) ? plit(W_G16, b) : (u16)((V_G16S0 + (b - 13u)) << 1u); }
static inline u16 lit_c_g16p(u32 b)                { return (u16)((V_G16PC0 + (b - 13u)) << 1u); }
static inline u16 lit_c_g16d(u32 b, u32 k)         { return (u16)((V_G16DC0 + b * 4u + k) << 1u); }

/* Subcode encoding (5 bits, 1..31):
 *   1 = parity mod 2 (ONLY wt==1 terms!)
 *   2 = bound hi-w < rhs -> force 1 (only known terms with val < 1, i.e. ALL known terms or max-limiting!)
 *   3 = bound lo+w > rhs -> force 0
 *   4 = general (all known terms + partial inputs of composite terms) */
static inline u32 make_eq_reason(u32 eq, u32 col, u32 sub) {
    return (eq << 14u) | (col << 9u) | (sub << 2u);
}
static inline u32 make_cl_reason(u32 off) { return ((off >> 2u) << 2u) | 1u; }
static inline u32 make_bin_reason(u16 fl) { return ((u32)fl << 2u) | 2u; }

/* Heap */
static void heap_up(u32 idx) {
    if (!appc_mem_tick(4u)) return;
    u16 v = g_heap[idx]; u32 av = g_act[v];
    while (idx > 0u) {
        if (g_cd_abort) return;
        u32 p = (idx - 1u) >> 1u; u16 vp = g_heap[p];
        sat_add(&g_cnt.heap_op, 1u);
        if (g_act[vp] >= av) break;
        g_heap[idx] = vp; g_hpos[vp] = (u16)idx; idx = p;
    }
    g_heap[idx] = v; g_hpos[v] = (u16)idx;
}
static void heap_dn(u32 idx) {
    if (!appc_mem_tick(4u)) return;
    u16 v = g_heap[idx]; u32 av = g_act[v];
    for (;;) {
        if (g_cd_abort) return;
        u32 l = idx * 2u + 1u; if (l >= g_heap_sz) break;
        u32 r = l + 1u, best = l;
        sat_add(&g_cnt.heap_op, 1u);
        if (r < g_heap_sz && g_act[g_heap[r]] > g_act[g_heap[l]]) best = r;
        if (g_act[g_heap[best]] <= av) break;
        u16 vb = g_heap[best]; g_heap[idx] = vb; g_hpos[vb] = (u16)idx; idx = best;
    }
    g_heap[idx] = v; g_hpos[v] = (u16)idx;
}
static void heap_push(u32 v) {
    if (v == 0u || v >= NG_VARS || !appc_mem_tick(4u)) return;
    if ((g_rep[v] >> 1u) != v || g_hpos[v] != NO_VAR) return;
    u32 idx = g_heap_sz++; g_heap[idx] = (u16)v; g_hpos[v] = (u16)idx; heap_up(idx);
}
static u16 heap_pop(void) {
    if (g_heap_sz == 0u || !appc_mem_tick(5u)) return NO_VAR;
    u16 top = g_heap[0]; g_hpos[top] = NO_VAR; g_heap_sz--;
    if (g_heap_sz > 0u) {
        u16 last = g_heap[g_heap_sz]; g_heap[0] = last; g_hpos[last] = 0u; heap_dn(0u);
    }
    return top;
}
static void bump_var(u32 v) {
    if (v == 0u || !appc_mem_tick(5u)) return;
    u32 boost = (v < V_ADD0) ? (g_act_inc + (g_act_inc >> 1u)) : g_act_inc;
    u32 nv = g_act[v] + boost;
    if (nv < g_act[v] || nv > 0x70000000u) {
        if (!appc_mem_tick((u64)NG_VARS * 2ULL)) return;
        u32 i; for (i = 1u; i < NG_VARS; i++) g_act[i] >>= 1u;
        g_act_inc >>= 1u; if (g_act_inc < 16u) g_act_inc = 16u;
        nv = g_act[v] + g_act_inc;
    }
    g_act[v] = nv;
    if (g_hpos[v] != NO_VAR) heap_up(g_hpos[v]);
}
static void decay_act(void) {
    u32 inc = g_stable_mode ? (g_act_inc + (g_act_inc / 19u)) : (g_act_inc + (g_act_inc >> 4u));
    if (inc > 0x10000000u) {
        if (!appc_mem_tick((u64)NG_VARS * 2ULL)) return;
        u32 i; for (i = 1u; i < NG_VARS; i++) g_act[i] >>= 2u;
        inc >>= 2u;
    }
    g_act_inc = inc;
}

static inline void r_reset(void) {
    u32 i;
    for (i = 0u; i < g_r_len; i++) clr_bit(g_r_seen, g_r_buf[i] >> 1u);
    g_r_len = 0u;
}
static inline void r_add_lit(u16 l) {
    u16 rl = rep_lit(l); u32 v = rl >> 1u;
    if (v == 0u || v == g_r_skip_v) return;
    if (g_val[v] == UNDEF || g_level[v] == 0u || g_pos[v] >= g_r_pos_lim) return;
    if (get_bit(g_r_seen, v)) return;
    if (g_r_len < 250u) {
        set_bit(g_r_seen, v);
        g_r_buf[g_r_len++] = (u16)((v << 1u) | (u32)g_val[v]);
    }
}
static inline u32 is_known(u16 l) {
    u16 rl = rep_lit(l); u32 v = rl >> 1u;
    if (v == 0u) return 1u;
    if (g_val[v] == UNDEF) return 0u;
    if (g_in_reason && g_pos[v] >= g_r_pos_lim) return 0u;
    return 1u;
}
static inline u8 kval(u16 l) {
    u16 rl = rep_lit(l);
    return (u8)(g_val[rl >> 1u] ^ (rl & 1u));
}
static inline u8 __attribute__((always_inline)) kval_opt(u16 l) {
    u16 rl = rep_lit(l); u32 v = rl >> 1u;
    if (v == 0u) return (u8)(rl & 1u);
    u8 val = g_val[v];
    if (val == UNDEF) return UNDEF;
    if (g_in_reason && g_pos[v] >= g_r_pos_lim) return UNDEF;
    return (u8)(val ^ (rl & 1u));
}

static inline void mark_var_dirty(u32 v) {
    u32 av;
    for (av = v; av != NO_VAR; av = g_alias_next[av]) {
        if (!appc_mem_tick(3u)) return;
        u32 s = g_ref_head[av], e = g_ref_head[av + 1u], i;
        if (e > s && !appc_mem_tick((u64)(e - s) * 3ULL)) return;
        for (i = s; i < e; i++) {
            u16 rf = g_ref_data[i];
            u32 eq = rf >> 5u, col = rf & 31u;
            g_eq_dcols[eq] |= (1u << col);
            g_dirty |= (1ULL << eq);
        }
    }
}

static u32 enqueue(u16 lit, u32 reason) {
    if (g_cd_abort) return 0u;
    u16 rl = rep_lit(lit); u32 v = rl >> 1u;
    u8 b = (u8)((rl & 1u) ^ 1u);
    if (v == 0u) return (b == 0u) ? 1u : 0u;
    sat_add(&g_cnt.var_rw, 1u);
    if (g_cd_abort) return 0u;
    u8 cur = g_val[v];
    if (cur != UNDEF) return (cur == b) ? 1u : 0u;
    g_val[v] = b;
    g_level[v] = (u16)g_dec_lvl;
    g_pos[v] = (u16)g_trail_top;
    g_reason[v] = (g_dec_lvl == 0u) ? 0u : reason;
    if (b) set_bit(g_phase, v); else clr_bit(g_phase, v);
    g_trail[g_trail_top++] = rl;
    if (!g_phase2_cnf) {
        u32 av;
        for (av = v; av != NO_VAR; av = g_alias_next[av]) {
            if (!appc_mem_tick(5u)) return 0u;
            if (av != v) g_val[av] = (u8)(b ^ (g_rep[av] & 1u));
            u32 s = g_ref_head[av], e = g_ref_head[av + 1u], i;
            if (e > s && !appc_mem_tick((u64)(e - s) * 3ULL)) return 0u;
            for (i = s; i < e; i++) {
                u16 rf = g_ref_data[i];
                u32 eq = rf >> 5u, col = rf & 31u;
                g_eq_dcols[eq] |= (1u << col);
                g_dirty |= (1ULL << eq);
            }
        }
    }
    g_propagations++;
    return 1u;
}

/* === Term evaluation & tight minimal per-term reasons === */
typedef struct {
    u8  kind; /* 0=lit, 1=xor3, 2=maj3, 3=ch3, 4=const */
    u8  wt;
    u8  neg;
    u8  val;
    u16 l[3];
} term_t;

static inline u8 __attribute__((always_inline)) term_eval_fast(const term_t *t) {
    u8 k = t->kind;
    if (k == 0u) {
        u16 l0 = t->l[0];
        u8 v0 = g_val[l0 >> 1u];
        return (v0 == UNDEF) ? UNDEF : (u8)(v0 ^ (l0 & 1u) ^ t->neg);
    }
    if (k == 4u) return t->val;
    u16 l0 = t->l[0], l1 = t->l[1], l2 = t->l[2];
    u8 r0 = g_val[l0 >> 1u], r1 = g_val[l1 >> 1u], r2 = g_val[l2 >> 1u];
    u8 v0 = (r0 == UNDEF) ? UNDEF : (u8)(r0 ^ (l0 & 1u));
    u8 v1 = (r1 == UNDEF) ? UNDEF : (u8)(r1 ^ (l1 & 1u));
    u8 v2 = (r2 == UNDEF) ? UNDEF : (u8)(r2 ^ (l2 & 1u));
    if (k == 1u) {
        return ((v0 | v1 | v2) < UNDEF) ? (u8)((v0 ^ v1 ^ v2) ^ t->neg) : UNDEF;
    }
    if (k == 2u) {
        if (v0 != UNDEF) { if (v0 == v1 || v0 == v2) return (u8)(v0 ^ t->neg); }
        return (v1 != UNDEF && v1 == v2) ? (u8)(v1 ^ t->neg) : UNDEF;
    }
    if (v0 == 1u) return (v1 == UNDEF) ? UNDEF : (u8)(v1 ^ t->neg);
    if (v0 == 0u) return (v2 == UNDEF) ? UNDEF : (u8)(v2 ^ t->neg);
    return (v1 != UNDEF && v1 == v2) ? (u8)(v1 ^ t->neg) : UNDEF;
}

static inline void __attribute__((always_inline)) term_eval(term_t *t) {
    sat_add(&g_cnt.term_eval, 1u);
    u8 k = t->kind;
    if (k == 4u) return;
    if (k == 0u) {
        u8 v0 = kval_opt(t->l[0]);
        t->val = (v0 == UNDEF) ? UNDEF : (u8)(v0 ^ t->neg);
        return;
    }
    u8 v0 = kval_opt(t->l[0]), v1 = kval_opt(t->l[1]), v2 = kval_opt(t->l[2]);
    if (k == 1u) {
        t->val = ((v0 | v1 | v2) < UNDEF) ? (u8)((v0 ^ v1 ^ v2) ^ t->neg) : UNDEF;
    } else if (k == 2u) {
        if (v0 != UNDEF && (v0 == v1 || v0 == v2)) t->val = (u8)(v0 ^ t->neg);
        else if (v1 != UNDEF && v1 == v2) t->val = (u8)(v1 ^ t->neg);
        else t->val = UNDEF;
    } else {
        if (v0 == 1u && v1 != UNDEF) t->val = (u8)(v1 ^ t->neg);
        else if (v0 == 0u && v2 != UNDEF) t->val = (u8)(v2 ^ t->neg);
        else if (v1 != UNDEF && v1 == v2) t->val = (u8)(v1 ^ t->neg);
        else t->val = UNDEF;
    }
}

static void term_add_reasons(const term_t *t) {
    u8 k = t->kind;
    if (k == 4u) return;
    if (k == 0u) { r_add_lit(t->l[0]); return; }
    if (t->val == UNDEF) {
        r_add_lit(t->l[0]); r_add_lit(t->l[1]); r_add_lit(t->l[2]);
        return;
    }
    if (k == 1u) { r_add_lit(t->l[0]); r_add_lit(t->l[1]); r_add_lit(t->l[2]); return; }
    u8 v0 = kval_opt(t->l[0]), v1 = kval_opt(t->l[1]), v2 = kval_opt(t->l[2]);
    if (k == 2u) {
        if (v0 != UNDEF && v0 == v1) { r_add_lit(t->l[0]); r_add_lit(t->l[1]); return; }
        if (v0 != UNDEF && v0 == v2) { r_add_lit(t->l[0]); r_add_lit(t->l[2]); return; }
        if (v1 != UNDEF && v1 == v2) { r_add_lit(t->l[1]); r_add_lit(t->l[2]); return; }
        return;
    }
    if (v0 == 1u && v1 != UNDEF) { r_add_lit(t->l[0]); r_add_lit(t->l[1]); return; }
    if (v0 == 0u && v2 != UNDEF) { r_add_lit(t->l[0]); r_add_lit(t->l[2]); return; }
    if (v1 != UNDEF && v1 == v2) { r_add_lit(t->l[1]); r_add_lit(t->l[2]); return; }
}

static void record_confl_tight(const term_t *ts, u32 nt, u32 sub) {
    if (g_in_reason) return;
    g_r_pos_lim = g_trail_top + 1u; g_r_skip_v = 0xfffffu; r_reset();
    u32 i;
    for (i = 0u; i < nt; i++) {
        if (sub == 1u && ts[i].wt != 1u) continue;     /* parity confl: ONLY wt==1! */
        if (sub == 2u && ts[i].val == 1u) continue;    /* rhs > hi: only val==0 terms keep hi low! */
        if (sub == 3u && ts[i].val == 0u) continue;    /* rhs < lo: only val==1 terms keep lo high! */
        if (ts[i].val != UNDEF) term_add_reasons(&ts[i]);
    }
    for (i = 0u; i < g_dyn_len; i++) r_add_lit(g_dyn_lits[i]);
    g_confl_off = NO_OFF; g_confl_sub = sub;
    g_confl_len = (g_r_len <= 128u) ? g_r_len : 128u;
    for (i = 0u; i < g_confl_len; i++) g_confl_lits[i] = g_r_buf[i];
    r_reset();
}

static void record_confl_force_fail(term_t *ts, u32 nt) {
    if (g_in_reason) return;
    g_r_pos_lim = g_trail_top + 1u; g_r_skip_v = 0xfffffu; r_reset();
    u32 i;
    for (i = 0u; i < nt; i++) {
        term_eval(&ts[i]);
        term_add_reasons(&ts[i]);
    }
    for (i = 0u; i < g_dyn_len; i++) r_add_lit(g_dyn_lits[i]);
    g_confl_off = NO_OFF; g_confl_sub = 4u;
    g_confl_len = (g_r_len <= 128u) ? g_r_len : 128u;
    for (i = 0u; i < g_confl_len; i++) g_confl_lits[i] = g_r_buf[i];
    r_reset();
}

static u32 force_term(const term_t *ts, u32 idx, u8 target, u32 eq, u32 col, u32 sub) {
    const term_t *t = &ts[idx];
    if (g_in_reason) return 1u;
    u8 want = (u8)(target ^ t->neg);
    if (t->kind == 4u) return (t->val == target) ? 1u : 0u;
    if (t->kind == 0u) return enqueue((u16)(t->l[0] ^ (want ^ 1u)), make_eq_reason(eq, col, sub));
    u8 k0 = is_known(t->l[0]), k1 = is_known(t->l[1]), k2 = is_known(t->l[2]);
    u8 v0 = k0 ? kval(t->l[0]) : 0u, v1 = k1 ? kval(t->l[1]) : 0u, v2 = k2 ? kval(t->l[2]) : 0u;
    if (t->kind == 1u) {
        if (k0 + k1 + k2 == 2u) {
            if (!k0) return enqueue((u16)(t->l[0] ^ ((want ^ v1 ^ v2) ^ 1u)), make_eq_reason(eq, col, sub));
            if (!k1) return enqueue((u16)(t->l[1] ^ ((want ^ v0 ^ v2) ^ 1u)), make_eq_reason(eq, col, sub));
            return enqueue((u16)(t->l[2] ^ ((want ^ v0 ^ v1) ^ 1u)), make_eq_reason(eq, col, sub));
        }
        return 1u;
    }
    if (t->kind == 2u) {
        if (k0 && v0 != want) {
            if (!k1 && !enqueue((u16)(t->l[1] ^ (want ^ 1u)), make_eq_reason(eq, col, sub))) return 0u;
            if (!k2 && !enqueue((u16)(t->l[2] ^ (want ^ 1u)), make_eq_reason(eq, col, sub))) return 0u;
        } else if (k1 && v1 != want) {
            if (!k0 && !enqueue((u16)(t->l[0] ^ (want ^ 1u)), make_eq_reason(eq, col, sub))) return 0u;
            if (!k2 && !enqueue((u16)(t->l[2] ^ (want ^ 1u)), make_eq_reason(eq, col, sub))) return 0u;
        } else if (k2 && v2 != want) {
            if (!k0 && !enqueue((u16)(t->l[0] ^ (want ^ 1u)), make_eq_reason(eq, col, sub))) return 0u;
            if (!k1 && !enqueue((u16)(t->l[1] ^ (want ^ 1u)), make_eq_reason(eq, col, sub))) return 0u;
        }
        return 1u;
    }
    if (k0) {
        if (v0 == 1u && !k1) return enqueue((u16)(t->l[1] ^ (want ^ 1u)), make_eq_reason(eq, col, sub));
        if (v0 == 0u && !k2) return enqueue((u16)(t->l[2] ^ (want ^ 1u)), make_eq_reason(eq, col, sub));
    } else {
        if (k1 && v1 != want) {
            if (!enqueue((u16)(t->l[0] ^ 1u), make_eq_reason(eq, col, sub))) return 0u;
            if (!k2 && !enqueue((u16)(t->l[2] ^ (want ^ 1u)), make_eq_reason(eq, col, sub))) return 0u;
        } else if (k2 && v2 != want) {
            if (!enqueue(t->l[0], make_eq_reason(eq, col, sub))) return 0u;
            if (!k1 && !enqueue((u16)(t->l[1] ^ (want ^ 1u)), make_eq_reason(eq, col, sub))) return 0u;
        }
    }
    return 1u;
}

static u32 g_r_sub; /* subcode passed into eq_reason_lits */

/* Tight linear-equality column propagator:
 *   sub=1: parity mod 2 (only wt==1 terms!)
 *   sub=2: hi - w < rhs => force 1 (only terms with val==0 lowered hi, plus partial inputs of UNDEF composites!)
 *   sub=3: lo + w > rhs => force 0 (only terms with val==1 raised lo, plus partial inputs of UNDEF composites!) */
static u32 prop_lin_col(term_t *ts, u32 nt, i32 rhs, u32 eq, u32 col) {
    u32 i; i32 lo = 0, hi = 0, w1_sum = 0, max_uw = 0; u32 n_unk_w1 = 0u, unk_w1 = 0u;
    if (!appc_mem_tick((u64)nt * 16ULL + 32ULL)) return 0u;
    if (g_cnt.prop_col != UINT64_MAX) g_cnt.prop_col++;
    if ((g_in_reason)) {
        for (i = 0u; i < nt; i++) {
            term_eval(&ts[i]);
            if (g_r_sub == 1u) {
                if (ts[i].wt == 1u) term_add_reasons(&ts[i]);
            } else if (g_r_sub == 2u) {
                if (ts[i].val == 0u || (ts[i].val == UNDEF && ts[i].kind != 0u)) term_add_reasons(&ts[i]);
            } else if (g_r_sub == 3u) {
                if (ts[i].val == 1u || (ts[i].val == UNDEF && ts[i].kind != 0u)) term_add_reasons(&ts[i]);
            } else {
                term_add_reasons(&ts[i]);
            }
        }
        for (i = 0u; i < g_dyn_len; i++) r_add_lit(g_dyn_lits[i]);
        return 1u;
    }
    sat_add(&g_cnt.term_eval, nt);
    for (i = 0u; i < nt; i++) {
        u8 tv = term_eval_fast(&ts[i]);
        ts[i].val = tv;
        i32 w = (i32)ts[i].wt;
        if (tv != UNDEF) {
            if (tv) { lo += w; hi += w; if (w == 1) w1_sum++; }
        } else {
            hi += w;
            if (w > max_uw) max_uw = w;
            if (w == 1) { n_unk_w1++; unk_w1 = i; }
        }
    }
    if (rhs > hi) { record_confl_tight(ts, nt, 2u); return 0u; }
    if (rhs < lo) { record_confl_tight(ts, nt, 3u); return 0u; }
    if (n_unk_w1 == 0u && ((rhs - w1_sum) & 1) != 0) { record_confl_tight(ts, nt, 1u); return 0u; }
    if (n_unk_w1 == 1u) {
        u8 par = (u8)((rhs - w1_sum) & 1);
        if (!force_term(ts, unk_w1, par, eq, col, 1u)) { record_confl_force_fail(ts, nt); return 0u; }
    }
    if (max_uw > 0 && (hi - max_uw < rhs || lo + max_uw > rhs)) {
        for (i = 0u; i < nt; i++) {
            if (ts[i].val != UNDEF) continue;
            i32 w = (i32)ts[i].wt;
            if (hi - w < rhs) {
                if (!force_term(ts, i, 1u, eq, col, 2u)) { record_confl_force_fail(ts, nt); return 0u; }
            } else if (lo + w > rhs) {
                if (!force_term(ts, i, 0u, eq, col, 3u)) { record_confl_force_fail(ts, nt); return 0u; }
            }
        }
    }
    return 1u;
}

static inline term_t t_lit(u16 l, u8 wt, u8 neg) {
    term_t t; t.kind=0u; t.wt=wt; t.neg=neg; t.val=UNDEF; t.l[0]=l; t.l[1]=0u; t.l[2]=0u; return t;
}
static inline term_t t_xor3(u16 a, u16 b, u16 c, u8 neg) {
    term_t t; t.kind=1u; t.wt=1u; t.neg=neg; t.val=UNDEF; t.l[0]=a; t.l[1]=b; t.l[2]=c; return t;
}
static inline term_t t_maj3(u16 a, u16 b, u16 c, u8 neg) {
    term_t t; t.kind=2u; t.wt=1u; t.neg=neg; t.val=UNDEF; t.l[0]=a; t.l[1]=b; t.l[2]=c; return t;
}
static inline term_t t_ch3(u16 a, u16 b, u16 c, u8 neg) {
    term_t t; t.kind=3u; t.wt=1u; t.neg=neg; t.val=UNDEF; t.l[0]=a; t.l[1]=b; t.l[2]=c; return t;
}
static inline u32 same_lit(u16 a, u16 b) { return rep_lit(a) == rep_lit(b); }

static inline void dyn_add_lit(u16 l) {
    u16 rl = rep_lit(l); u32 v = rl >> 1u;
    if (v == 0u) return;
    if (g_dyn_len < 48u) g_dyn_lits[g_dyn_len++] = rl;
}
static inline u32 __attribute__((always_inline)) lits_dyn_eq(u16 a, u16 b) {
    if (a == b) return 1u;
    u16 ra = rep_lit(a), rb = rep_lit(b);
    if (ra == rb) return 1u;
    if ((!g_in_reason)) {
        u8 va = g_val[a >> 1u], vb = g_val[b >> 1u];
        if (va != UNDEF && vb != UNDEF && (va ^ (a & 1u)) == (vb ^ (b & 1u))) return 2u;
        return 0u;
    }
    if (same_lit(a, b)) return 1u;
    u8 va = kval_opt(a), vb = kval_opt(b);
    return (va != UNDEF && va == vb) ? 2u : 0u;
}
static inline u32 __attribute__((always_inline)) lits_rel_fast(u16 a, u16 b) {
    /* 0=unrelated, 1=static eq, 2=dyn eq, 3=static opp, 4=dyn opp */
    if (a == b) return 1u;
    if (a == (b ^ 1u)) return 3u;
    u16 ra = rep_lit(a), rb = rep_lit(b);
    if (ra == rb) return 1u;
    if (ra == (rb ^ 1u)) return 3u;
    if ((!g_in_reason)) {
        u8 va = g_val[a >> 1u], vb = g_val[b >> 1u];
        if (va != UNDEF && vb != UNDEF) return ((va ^ (a & 1u)) == (vb ^ (b & 1u))) ? 2u : 4u;
        return 0u;
    }
    u8 va = kval_opt(a), vb = kval_opt(b);
    if (va != UNDEF && vb != UNDEF) return (va == vb) ? 2u : 4u;
    return 0u;
}
static u32 add_diff_pair(term_t *ts, u32 nt, i32 *rhs, term_t tR, term_t tL, i32 sign) {
    if (tR.kind == tL.kind) {
        if (tR.kind == 0u) {
            u32 r0 = lits_rel_fast(tR.l[0], tL.l[0]);
            if (r0 == 1u || r0 == 2u) {
                if (r0 == 2u) { dyn_add_lit(tR.l[0]); dyn_add_lit(tL.l[0]); sat_add(&g_cnt.dyn_cancel, 1u); }
                return nt;
            }
            if (r0 == 3u) {
                term_t p = (sign > 0) ? tR : tL; p.wt = 2u; p.neg = 0u;
                ts[nt++] = p; *rhs += 1; return nt;
            }
        } else if (tR.kind == 1u) {
            /* XOR3: cancels whenever all 3 pairs are determined (eq or opp) AND flip count is even! */
            u32 r0 = lits_rel_fast(tR.l[0], tL.l[0]);
            u32 r1 = r0 ? lits_rel_fast(tR.l[1], tL.l[1]) : 0u;
            u32 r2 = r1 ? lits_rel_fast(tR.l[2], tL.l[2]) : 0u;
            if (r0 && r1 && r2) {
                u32 fl = (r0 >= 3u) + (r1 >= 3u) + (r2 >= 3u);
                if ((fl & 1u) == 0u) {
                    if (r0 == 2u || r0 == 4u) { dyn_add_lit(tR.l[0]); dyn_add_lit(tL.l[0]); }
                    if (r1 == 2u || r1 == 4u) { dyn_add_lit(tR.l[1]); dyn_add_lit(tL.l[1]); }
                    if (r2 == 2u || r2 == 4u) { dyn_add_lit(tR.l[2]); dyn_add_lit(tL.l[2]); }
                    if (r0 == 2u || r0 == 4u || r1 == 2u || r1 == 4u || r2 == 2u || r2 == 4u)
                        sat_add(&g_cnt.dyn_cancel, 1u);
                    return nt;
                }
            }
        } else {
            u32 e0 = lits_dyn_eq(tR.l[0], tL.l[0]);
            u32 e1 = e0 ? lits_dyn_eq(tR.l[1], tL.l[1]) : 0u;
            u32 e2 = e1 ? lits_dyn_eq(tR.l[2], tL.l[2]) : 0u;
            if (e0 && e1 && e2) {
                if (e0 == 2u) { dyn_add_lit(tR.l[0]); dyn_add_lit(tL.l[0]); }
                if (e1 == 2u) { dyn_add_lit(tR.l[1]); dyn_add_lit(tL.l[1]); }
                if (e2 == 2u) { dyn_add_lit(tR.l[2]); dyn_add_lit(tL.l[2]); }
                if ((e0 | e1 | e2) & 2u) sat_add(&g_cnt.dyn_cancel, 1u);
                return nt;
            }
        }
    }
    if (sign > 0) { tR.neg = 0u; tL.neg = 1u; ts[nt++] = tR; ts[nt++] = tL; *rhs += 1; }
    else          { tL.neg = 0u; tR.neg = 1u; ts[nt++] = tL; ts[nt++] = tR; *rhs += 1; }
    return nt;
}

static u32 prop_parity_only(term_t *ts, u32 nt, i32 rhs, u32 eq, u32 col) {
    u32 w1_sum = 0u, n_unk = 0u, unk_i = 0u, i;
    if (!appc_mem_tick((u64)nt * 16ULL + 32ULL)) return 0u;
    if (g_cnt.prop_col != UINT64_MAX) g_cnt.prop_col++;
    if ((g_in_reason)) {
        for (i = 0u; i < nt; i++) { term_eval(&ts[i]); if (ts[i].wt == 1u) term_add_reasons(&ts[i]); }
        for (i = 0u; i < g_dyn_len; i++) r_add_lit(g_dyn_lits[i]);
        return 1u;
    }
    sat_add(&g_cnt.term_eval, nt);
    for (i = 0u; i < nt; i++) {
        u8 tv = term_eval_fast(&ts[i]); ts[i].val = tv;
        if (ts[i].wt == 1u) {
            if (tv != UNDEF) w1_sum += tv;
            else { n_unk++; unk_i = i; }
        }
    }
    i32 need = rhs - (i32)w1_sum;
    if (n_unk == 0u && ((need & 1) != 0)) { record_confl_tight(ts, nt, 1u); return 0u; }
    if (n_unk == 1u) { if (!force_term(ts, unk_i, (u8)(need & 1), eq, col, 1u)) { record_confl_force_fail(ts, nt); return 0u; } return 1u; }
    return 1u;
}

static u32 prop_eq_add_col(u32 id, u32 b) {
    static const u8  ADD_IS_E[7] = { 0u,1u,0u,1u,1u,0u,1u };
    static const u32 ADD_R[7]    = { 9u,9u,10u,10u,11u,12u,12u };
    u32 r = ADD_R[id], ise = ADD_IS_E[id];
    u32 d = ise ? TR_DE[r - 8u] : TR_DA[r - 8u];
    u16 ll = ise ? lit_e(0u, r, b) : lit_a(0u, r, b);
    u16 lr = ise ? lit_e(1u, r, b) : lit_a(1u, r, b);
    term_t ts[6]; u32 nt = 0u; i32 rhs = 1 - (i32)((d >> b) & 1u);
    ts[nt++] = t_lit(ll, 1u, 0u);
    ts[nt++] = t_lit(lr, 1u, 1u);
    if (b > 0u) ts[nt++] = t_lit(lit_c_add(id, b - 1u), 1u, 0u);
    if (b < 31u) {
        ts[nt++] = t_lit(lit_c_add(id, b), 2u, 1u); rhs += 2;
        return prop_lin_col(ts, nt, rhs, EQ_ADD0 + id, b);
    }
    return prop_parity_only(ts, nt, rhs, EQ_ADD0 + id, b);
}

static u32 prop_eq_t2_col(u32 id, u32 b) {
    u32 r = 8u + (id >> 1u), side = id & 1u;
    term_t ts[12]; u32 nt = 0u; i32 rhs = (b == 1u) ? 13 : 14;
    ts[nt++] = t_lit(lit_e(side, r, b), 1u, 0u);
    ts[nt++] = t_xor3(lit_a(side, r-1u, (b+2u)&31u), lit_a(side, r-1u, (b+13u)&31u), lit_a(side, r-1u, (b+22u)&31u), 0u);
    ts[nt++] = t_maj3(lit_a(side, r-1u, b), lit_a(side, r-2u, b), lit_a(side, r-3u, b), 0u);
    ts[nt++] = t_lit(lit_a(side, r, b), 1u, 1u);
    ts[nt++] = t_lit(lit_a(side, r-4u, b), 1u, 1u);
    if (b > 0u) {
        ts[nt++] = t_lit(lit_c_t2(id, b - 1u, 0u), 1u, 0u);
        ts[nt++] = t_lit(lit_c_t2(id, b - 1u, 1u), 2u, 0u);
        ts[nt++] = t_lit(lit_c_t2(id, b - 1u, 2u), 4u, 0u);
    }
    if (b < 31u) {
        ts[nt++] = t_lit(lit_c_t2(id, b, 0u), 2u, 1u);
        ts[nt++] = t_lit(lit_c_t2(id, b, 1u), 4u, 1u);
        ts[nt++] = t_lit(lit_c_t2(id, b, 2u), 8u, 1u);
        return prop_lin_col(ts, nt, rhs, EQ_T20 + id, b);
    }
    return prop_parity_only(ts, nt, 0, EQ_T20 + id, b);
}

static u32 prop_signed_col(term_t *ts, u32 nt, i32 rhs, u32 eq, u32 b, u32 is_dt1, u32 id) {
    u32 k;
    if (b > 0u) {
        for (k = 0u; k < 4u; k++)
            ts[nt++] = t_lit(is_dt1 ? lit_c_dt1(id, b-1u, k) : lit_c_dt2(id, b-1u, k), (u8)(1u << k), 0u);
        rhs += 6;
    }
    if (b < 31u) {
        for (k = 0u; k < 4u; k++)
            ts[nt++] = t_lit(is_dt1 ? lit_c_dt1(id, b, k) : lit_c_dt2(id, b, k), (u8)(2u << k), 1u);
        rhs += 18;
        return prop_lin_col(ts, nt, rhs, eq, b);
    }
    return prop_parity_only(ts, nt, rhs, eq, b);
}

static u32 prop_eq_dt2_col(u32 id, u32 b) {
    u32 r = 8u + id; term_t ts[22]; u32 nt = 0u; i32 rhs = 0; g_dyn_len = 0u;
    nt = add_diff_pair(ts, nt, &rhs,
        t_xor3(lit_a(1u,r-1u,(b+2u)&31u), lit_a(1u,r-1u,(b+13u)&31u), lit_a(1u,r-1u,(b+22u)&31u), 0u),
        t_xor3(lit_a(0u,r-1u,(b+2u)&31u), lit_a(0u,r-1u,(b+13u)&31u), lit_a(0u,r-1u,(b+22u)&31u), 0u), +1);
    nt = add_diff_pair(ts, nt, &rhs,
        t_maj3(lit_a(1u,r-1u,b), lit_a(1u,r-2u,b), lit_a(1u,r-3u,b), 0u),
        t_maj3(lit_a(0u,r-1u,b), lit_a(0u,r-2u,b), lit_a(0u,r-3u,b), 0u), +1);
    nt = add_diff_pair(ts, nt, &rhs, t_lit(lit_e(1u,r,b),1u,0u), t_lit(lit_e(0u,r,b),1u,0u), +1);
    nt = add_diff_pair(ts, nt, &rhs, t_lit(lit_a(1u,r,b),1u,0u), t_lit(lit_a(0u,r,b),1u,0u), -1);
    nt = add_diff_pair(ts, nt, &rhs, t_lit(lit_a(1u,r-4u,b),1u,0u), t_lit(lit_a(0u,r-4u,b),1u,0u), -1);
    return prop_signed_col(ts, nt, rhs, EQ_DT20 + id, b, 0u, id);
}

static u32 prop_eq_dt1_col(u32 id, u32 b) {
    u32 r = 12u + id; term_t ts[22]; u32 nt = 0u; i32 rhs = (i32)((TR_DW6[id] >> b) & 1u); g_dyn_len = 0u;
    nt = add_diff_pair(ts, nt, &rhs, t_lit(lit_e(1u,r,b),1u,0u), t_lit(lit_e(0u,r,b),1u,0u), +1);
    nt = add_diff_pair(ts, nt, &rhs, t_lit(lit_a(1u,r-4u,b),1u,0u), t_lit(lit_a(0u,r-4u,b),1u,0u), -1);
    nt = add_diff_pair(ts, nt, &rhs, t_lit(lit_e(1u,r-4u,b),1u,0u), t_lit(lit_e(0u,r-4u,b),1u,0u), -1);
    nt = add_diff_pair(ts, nt, &rhs,
        t_xor3(lit_e(1u,r-1u,(b+6u)&31u), lit_e(1u,r-1u,(b+11u)&31u), lit_e(1u,r-1u,(b+25u)&31u), 0u),
        t_xor3(lit_e(0u,r-1u,(b+6u)&31u), lit_e(0u,r-1u,(b+11u)&31u), lit_e(0u,r-1u,(b+25u)&31u), 0u), -1);
    nt = add_diff_pair(ts, nt, &rhs,
        t_ch3(lit_e(1u,r-1u,b), lit_e(1u,r-2u,b), lit_e(1u,r-3u,b), 0u),
        t_ch3(lit_e(0u,r-1u,b), lit_e(0u,r-2u,b), lit_e(0u,r-3u,b), 0u), -1);
    return prop_signed_col(ts, nt, rhs, EQ_DT10 + id, b, 1u, id);
}

static u32 prop_eq_g17_col(u32 b) {
    u32 kk = K18[17] + 1u; term_t ts[14]; u32 nt = 0u; i32 rhs = -((i32)((kk >> b) & 1u));
    ts[nt++] = t_lit(plit(W_G17, b), 1u, 0u);
    ts[nt++] = t_lit(lit_a(0u, 13u, b), 1u, 0u);
    ts[nt++] = t_lit(lit_e(0u, 13u, b), 1u, 0u);
    ts[nt++] = t_xor3(lit_e(0u,16u,(b+6u)&31u), lit_e(0u,16u,(b+11u)&31u), lit_e(0u,16u,(b+25u)&31u), 0u);
    ts[nt++] = t_ch3(lit_e(0u,16u,b), lit_e(0u,15u,b), lit_e(0u,14u,b), 0u);
    ts[nt++] = t_lit(lit_e(0u, 17u, b), 1u, 1u);
    if (b > 0u) {
        ts[nt++] = t_lit(lit_c_g17(b-1u, 0u), 1u, 0u);
        ts[nt++] = t_lit(lit_c_g17(b-1u, 1u), 2u, 0u);
        ts[nt++] = t_lit(lit_c_g17(b-1u, 2u), 4u, 0u);
    }
    if (b < 31u) {
        ts[nt++] = t_lit(lit_c_g17(b, 0u), 2u, 1u);
        ts[nt++] = t_lit(lit_c_g17(b, 1u), 4u, 1u);
        ts[nt++] = t_lit(lit_c_g17(b, 2u), 8u, 1u);
        rhs += 14;
        return prop_lin_col(ts, nt, rhs, EQ_G17, b);
    }
    return prop_parity_only(ts, nt, rhs, EQ_G17, b);
}

static u32 check_word_known(u32 side, u32 is_e, u32 r, u32 *out) {
    u32 x = 0u, b;
    for (b = 0u; b < 32u; b++) {
        u16 l = (r == 99u) ? plit(W_G17, b) : (is_e ? lit_e(side, r, b) : lit_a(side, r, b));
        if (!is_known(l)) return 0u;
        x |= ((u32)kval(l) << b);
    }
    *out = x; return 1u;
}
static void add_word_reasons(u32 side, u32 is_e, u32 r) {
    u32 b;
    for (b = 0u; b < 32u; b++)
        r_add_lit((r == 99u) ? plit(W_G17, b) : (is_e ? lit_e(side, r, b) : lit_a(side, r, b)));
}
static u32 prop_eq_oct_all(void) {
    u32 k, w17, a17, al16, al15, el17, el16, el15, el14;
    if (!appc_mem_tick(1536u)) return 0u;
    if (g_in_reason) {
        add_word_reasons(0u,0u,99u); add_word_reasons(0u,1u,17u); add_word_reasons(0u,0u,17u);
        add_word_reasons(0u,0u,16u); add_word_reasons(0u,0u,15u);
        add_word_reasons(0u,1u,16u); add_word_reasons(0u,1u,15u); add_word_reasons(0u,1u,14u);
        return 1u;
    }
    u32 hk_w = check_word_known(0u,0u,99u,&w17);
    u32 hk_a = check_word_known(0u,0u,17u,&a17);
    u32 hk_a16 = check_word_known(0u,0u,16u,&al16), hk_a15 = check_word_known(0u,0u,15u,&al15);
    u32 hk_e = check_word_known(0u,1u,17u,&el17);
    u32 hk_e16 = check_word_known(0u,1u,16u,&el16), hk_e15 = check_word_known(0u,1u,15u,&el15), hk_e14 = check_word_known(0u,1u,14u,&el14);
    if (!hk_w && !hk_a && !hk_e) return 1u;
    sat_add(&g_cnt.oct_chk, 1u);
    for (k = 0u; k < 8u; k++) {
        u32 off = OCT_PTS[k];
        if (hk_w) {
            u32 wl = w17 + off, wr = wl ^ 0x80000000u;
            if ((s1_u32(wr)-s1_u32(wl)) != (0u-0xffdfd000u) || (s0_u32(wr)-s0_u32(wl)) != (0u-0xeeffe000u)) {
                g_r_pos_lim = g_trail_top + 1u; g_r_skip_v = 0xfffffu; r_reset();
                add_word_reasons(0u,0u,99u); g_confl_off = NO_OFF; g_confl_len = g_r_len;
                u32 i; for (i = 0u; i < g_confl_len; i++) g_confl_lits[i] = g_r_buf[i];
                r_reset(); return 0u;
            }
        }
        if (hk_a) {
            u32 al = a17 + off;
            if ((al >> 31u) != 1u) {
                g_r_pos_lim = g_trail_top + 1u; g_r_skip_v = 0xfffffu; r_reset();
                add_word_reasons(0u,0u,17u); g_confl_off = NO_OFF; g_confl_len = g_r_len;
                u32 i; for (i = 0u; i < g_confl_len; i++) g_confl_lits[i] = g_r_buf[i];
                r_reset(); return 0u;
            }
            if (hk_a16 && hk_a15) {
                u32 ar16 = al16 ^ TR_DXA[8], ar15 = al15 ^ TR_DXA[7];
                if ((maj_u32(al,ar16,ar15) - maj_u32(al,al16,al15)) != 0x40u) {
                    g_r_pos_lim = g_trail_top + 1u; g_r_skip_v = 0xfffffu; r_reset();
                    add_word_reasons(0u,0u,17u); add_word_reasons(0u,0u,16u); add_word_reasons(0u,0u,15u);
                    g_confl_off = NO_OFF; g_confl_len = g_r_len;
                    u32 i; for (i = 0u; i < g_confl_len; i++) g_confl_lits[i] = g_r_buf[i];
                    r_reset(); return 0u;
                }
            }
        }
        if (hk_e) {
            u32 er17 = el17 ^ TR_DXE[9], el = el17 + off, er = er17 + off;
            if ((el^er)!=0x01084801u || (er-el)!=0xfef7c801u) {
                g_r_pos_lim = g_trail_top + 1u; g_r_skip_v = 0xfffffu; r_reset();
                add_word_reasons(0u,1u,17u); g_confl_off = NO_OFF; g_confl_len = g_r_len;
                u32 i; for (i = 0u; i < g_confl_len; i++) g_confl_lits[i] = g_r_buf[i];
                r_reset(); return 0u;
            }
            if (hk_e16 && hk_e15 && hk_e14) {
                u32 er16 = el16^TR_DXE[8], er15 = el15^TR_DXE[7], er14 = el14^TR_DXE[6];
                u32 dt1 = (er14-el14)+(S1_u32(er)-S1_u32(el))+(ch_u32(er,er16,er15)-ch_u32(el,el16,el15));
                if (dt1 != 0x7fffffc0u) {
                    g_r_pos_lim = g_trail_top + 1u; g_r_skip_v = 0xfffffu; r_reset();
                    add_word_reasons(0u,1u,17u); add_word_reasons(0u,1u,16u);
                    add_word_reasons(0u,1u,15u); add_word_reasons(0u,1u,14u);
                    g_confl_off = NO_OFF; g_confl_len = g_r_len;
                    u32 i; for (i = 0u; i < g_confl_len; i++) g_confl_lits[i] = g_r_buf[i];
                    r_reset(); return 0u;
                }
            }
        }
    }
    return 1u;
}


/* Exact 8-point range rules on e17, a17 (plus exact single-clause bit bounds, 0 extra vars!):
 *   col 0: !(e17[9] & e17[8] & e17[7])  <=> (~e9 | ~e8 | ~e7)
 *   col 1:  (e17[23] | e17[22] | e17[21])
 *   col 2: !(a17[30] & a17[29] & a17[28] & a17[27])
 *   col 3:  (a17[30] | a17[29] | ... | a17[21])
 *   col 4: maj17[6] exact check when a16[6],a15[6],a17[6] known -> wait: keep maj/dt1 in EQ_OCT0 */
static u32 prop_clause_small(const u16 *lits, u32 n, u32 eq, u32 col) {
    u32 i, n_unk = 0u, unk_i = 0u, sat = 0u;
    if (!appc_mem_tick((u64)n * 8ULL + 32ULL)) return 0u;
    if (g_in_reason) {
        for (i = 0u; i < n; i++) r_add_lit(lits[i]);
        return 1u;
    }
    sat_add(&g_cnt.prop_col, 1u);
    for (i = 0u; i < n; i++) {
        u8 v = lit_val(lits[i]);
        if (v == 1u) { sat = 1u; break; }
        if (v == UNDEF) { n_unk++; unk_i = i; }
    }
    if (sat) return 1u;
    if (n_unk == 0u) {
        g_r_pos_lim = g_trail_top + 1u; g_r_skip_v = 0xfffffu; r_reset();
        for (i = 0u; i < n; i++) r_add_lit(lits[i]);
        g_confl_off = NO_OFF; g_confl_sub = 4u; g_confl_len = (g_r_len <= 128u) ? g_r_len : 128u;
        for (i = 0u; i < g_confl_len; i++) g_confl_lits[i] = g_r_buf[i];
        r_reset(); return 0u;
    }
    if (n_unk == 1u) return enqueue(lits[unk_i], make_eq_reason(eq, col, 4u));
    return 1u;
}
static u32 prop_eq_erng_col(u32 col) {
    u16 lits[10];
    if (col == 0u) {
        lits[0]=(u16)(plit(W_LE(17),8u)^1u); lits[1]=(u16)(plit(W_LE(17),7u)^1u);
        return prop_clause_small(lits, 2u, EQ_ERNG, 0u);
    }
    if (col == 1u) {
        lits[0]=plit(W_LE(17),23u); lits[1]=plit(W_LE(17),22u); lits[2]=plit(W_LE(17),21u);
        return prop_clause_small(lits, 3u, EQ_ERNG, 1u);
    }
    if (col == 2u) {
        lits[0]=(u16)(plit(W_LA(17),30u)^1u); lits[1]=(u16)(plit(W_LA(17),29u)^1u);
        lits[2]=(u16)(plit(W_LA(17),28u)^1u); lits[3]=(u16)(plit(W_LA(17),27u)^1u);
        return prop_clause_small(lits, 4u, EQ_ERNG, 2u);
    }
    if (col == 3u) {
        u32 i; for (i = 0u; i < 4u; i++) lits[i] = plit(W_LA(17), 21u + i);
        return prop_clause_small(lits, 4u, EQ_ERNG, 3u);
    }
    if (col == 4u) {
        lits[0]=(u16)(plit(W_LA(17),8u)^1u); lits[1]=(u16)(plit(W_LA(17),7u)^1u);
        return prop_clause_small(lits, 2u, EQ_ERNG, 4u);
    }
    if (col == 5u) {
        lits[0]=(u16)(plit(W_LA(17),28u)^1u); lits[1]=(u16)(plit(W_LA(17),27u)^1u);
        return prop_clause_small(lits, 2u, EQ_ERNG, 5u);
    }
    if (col == 6u) {
        u32 i; for (i = 0u; i < 7u; i++) lits[i] = (u16)(plit(W_LA(17), 10u + i) ^ 1u);
        return prop_clause_small(lits, 7u, EQ_ERNG, 6u);
    }
    if (col == 7u) {
        lits[0]=(u16)(plit(W_G17,28u)^1u); lits[1]=(u16)(plit(W_G17,27u)^1u);
        return prop_clause_small(lits, 2u, EQ_ERNG, 7u);
    }
    if (col == 8u) {
        u32 i; for (i = 0u; i < 4u; i++) lits[i] = (u16)(plit(W_G17, 10u + i) ^ 1u);
        return prop_clause_small(lits, 4u, EQ_ERNG, 8u);
    }
    return 1u;
}


static u32 prop_eq_wlin_k(u32 eq, u32 col, u32 kbase) {
    static const u8 IDX[6][3] = {
        {6u,8u,31u}, {31u,1u,24u}, {29u,31u,22u},
        {3u,14u,31u}, {31u,10u,27u}, {20u,31u,16u}
    };
    static const i32 RHS[6] = { 0, 0, 1, 0, 0, 0 };
    if (col >= 24u) return 1u;
    u32 k = kbase + (col / 6u), sub = col % 6u;
    term_t ts[3]; u32 i;
    for (i = 0u; i < 3u; i++) {
        u16 l = (k == 0u) ? plit(W_G17, IDX[sub][i]) : lit_woct_s(k, IDX[sub][i]);
        ts[i] = t_lit(l, 1u, 0u);
    }
    return prop_parity_only(ts, 3u, RHS[sub], eq, col);
}

static u32 prop_eq_woct_col(u32 k, u32 b) { /* k in 1..7 */
    u32 off = OCT_PTS[k], lsb = (u32)appc_ctz32(off);
    if (b < lsb) return 1u;
    term_t ts[5]; u32 nt = 0u; i32 rhs = -((i32)((off >> b) & 1u));
    ts[nt++] = t_lit(plit(W_G17, b), 1u, 0u);
    ts[nt++] = t_lit(lit_woct_s(k, b), 1u, 1u); rhs += 1;
    if (b > lsb) ts[nt++] = t_lit(lit_woct_c(k, b - 1u), 1u, 0u);
    if (b < 31u) {
        ts[nt++] = t_lit(lit_woct_c(k, b), 2u, 1u); rhs += 2;
        return prop_lin_col(ts, nt, rhs, EQ_WOCT0 + (k - 1u), b);
    }
    return prop_parity_only(ts, nt, rhs, EQ_WOCT0 + (k - 1u), b);
}

static u32 prop_signed_ext(term_t *ts, u32 nt, i32 rhs, u32 eq, u32 b, u32 is_d17) {
    u32 k;
    if (b > 0u) {
        for (k = 0u; k < 4u; k++)
            ts[nt++] = t_lit(is_d17 ? lit_c_d17(b-1u, k) : lit_c_m17(b-1u, k), (u8)(1u << k), 0u);
        rhs += 6;
    }
    if (b < 31u) {
        for (k = 0u; k < 4u; k++)
            ts[nt++] = t_lit(is_d17 ? lit_c_d17(b, k) : lit_c_m17(b, k), (u8)(2u << k), 1u);
        rhs += 18;
        return prop_lin_col(ts, nt, rhs, eq, b);
    }
    return prop_parity_only(ts, nt, rhs, eq, b);
}

static u32 prop_eq_maj17_col(u32 b) {
    term_t ts[12]; u32 nt = 0u; i32 rhs = (i32)((0x40u >> b) & 1u); g_dyn_len = 0u;
    u16 al = lit_a(0u, 17u, b);
    u16 a16l = lit_a(0u, 16u, b), a16r = (u16)(a16l ^ ((TR_DXA[8] >> b) & 1u));
    u16 a15l = lit_a(0u, 15u, b), a15r = (u16)(a15l ^ ((TR_DXA[7] >> b) & 1u));
    nt = add_diff_pair(ts, nt, &rhs, t_maj3(al, a16r, a15r, 0u), t_maj3(al, a16l, a15l, 0u), +1);
    return prop_signed_ext(ts, nt, rhs, EQ_MAJ17, b, 0u);
}

static u32 prop_eq_dt1_17_col(u32 b) {
    term_t ts[14]; u32 nt = 0u; i32 rhs = (i32)((0x7fffffa8u >> b) & 1u); g_dyn_len = 0u;
    u16 e17l0 = lit_e(0u,17u,(b+6u)&31u), e17r0 = (u16)(e17l0 ^ ((TR_DXE[9]>>((b+6u)&31u))&1u));
    u16 e17l1 = lit_e(0u,17u,(b+11u)&31u), e17r1 = (u16)(e17l1 ^ ((TR_DXE[9]>>((b+11u)&31u))&1u));
    u16 e17l2 = lit_e(0u,17u,(b+25u)&31u), e17r2 = (u16)(e17l2 ^ ((TR_DXE[9]>>((b+25u)&31u))&1u));
    nt = add_diff_pair(ts, nt, &rhs, t_xor3(e17r0,e17r1,e17r2,0u), t_xor3(e17l0,e17l1,e17l2,0u), +1);
    u16 e17l = lit_e(0u,17u,b), e17r = (u16)(e17l ^ ((TR_DXE[9]>>b)&1u));
    u16 e16l = lit_e(0u,16u,b), e16r = (u16)(e16l ^ ((TR_DXE[8]>>b)&1u));
    u16 e15l = lit_e(0u,15u,b), e15r = (u16)(e15l ^ ((TR_DXE[7]>>b)&1u));
    nt = add_diff_pair(ts, nt, &rhs, t_ch3(e17r,e16r,e15r,0u), t_ch3(e17l,e16l,e15l,0u), +1);
    return prop_signed_ext(ts, nt, rhs, EQ_DT1_17, b, 1u);
}


static u32 prop_eq_g16_col(u32 b) {
    u32 kk = K18[16] + 1u; term_t ts[14]; u32 nt = 0u; i32 rhs = -((i32)((kk >> b) & 1u));
    ts[nt++] = t_lit(plit(W_G16, b), 1u, 0u);
    ts[nt++] = t_lit(lit_a(0u, 12u, b), 1u, 0u);
    ts[nt++] = t_lit(lit_e(0u, 12u, b), 1u, 0u);
    ts[nt++] = t_xor3(lit_e(0u,15u,(b+6u)&31u), lit_e(0u,15u,(b+11u)&31u), lit_e(0u,15u,(b+25u)&31u), 0u);
    ts[nt++] = t_ch3(lit_e(0u,15u,b), lit_e(0u,14u,b), lit_e(0u,13u,b), 0u);
    ts[nt++] = t_lit(lit_e(0u, 16u, b), 1u, 1u);
    if (b > 0u) {
        ts[nt++] = t_lit(lit_c_g16(b-1u, 0u), 1u, 0u);
        ts[nt++] = t_lit(lit_c_g16(b-1u, 1u), 2u, 0u);
        ts[nt++] = t_lit(lit_c_g16(b-1u, 2u), 4u, 0u);
    }
    if (b < 31u) {
        ts[nt++] = t_lit(lit_c_g16(b, 0u), 2u, 1u);
        ts[nt++] = t_lit(lit_c_g16(b, 1u), 4u, 1u);
        ts[nt++] = t_lit(lit_c_g16(b, 2u), 8u, 1u);
        rhs += 14;
        return prop_lin_col(ts, nt, rhs, EQ_G16, b);
    }
    return prop_parity_only(ts, nt, rhs, EQ_G16, b);
}

static u32 prop_eq_g16p_col(u32 b) {
    if (b < 13u) return 1u;
    term_t ts[5]; u32 nt = 0u; i32 rhs = -((i32)((0xeeffe000u >> b) & 1u));
    ts[nt++] = t_lit(plit(W_G16, b), 1u, 0u);
    ts[nt++] = t_lit(lit_g16p(b), 1u, 1u); rhs += 1;
    if (b > 13u) ts[nt++] = t_lit(lit_c_g16p(b - 1u), 1u, 0u);
    if (b < 31u) {
        ts[nt++] = t_lit(lit_c_g16p(b), 2u, 1u); rhs += 2;
        return prop_lin_col(ts, nt, rhs, EQ_G16P, b);
    }
    return prop_parity_only(ts, nt, rhs, EQ_G16P, b);
}

static u32 prop_eq_g16d_col(u32 b) {
    term_t ts[12]; u32 nt = 0u; i32 rhs = (i32)((0x14043658u >> b) & 1u); g_dyn_len = 0u;
    u16 shl = (b + 10u < 32u) ? plit(W_G16, b + 10u) : 0u;
    u16 shr = (b + 10u < 32u) ? lit_g16p(b + 10u) : 0u;
    nt = add_diff_pair(ts, nt, &rhs,
        t_xor3(lit_g16p((b+17u)&31u), lit_g16p((b+19u)&31u), shr, 0u),
        t_xor3(plit(W_G16,(b+17u)&31u), plit(W_G16,(b+19u)&31u), shl, 0u), +1);
    u32 k;
    if (b > 0u) {
        for (k = 0u; k < 4u; k++) ts[nt++] = t_lit(lit_c_g16d(b-1u, k), (u8)(1u << k), 0u);
        rhs += 6;
    }
    if (b < 31u) {
        for (k = 0u; k < 4u; k++) ts[nt++] = t_lit(lit_c_g16d(b, k), (u8)(2u << k), 1u);
        rhs += 18;
        return prop_lin_col(ts, nt, rhs, EQ_G16D, b);
    }
    return prop_parity_only(ts, nt, rhs, EQ_G16D, b);
}

static u32 run_eq_col(u32 eq, u32 b) {
    g_dyn_len = 0u;
    if (eq < EQ_T20)  return prop_eq_add_col(eq - EQ_ADD0, b);
    if (eq < EQ_DT20) return prop_eq_t2_col(eq - EQ_T20, b);
    if (eq < EQ_DT10) return prop_eq_dt2_col(eq - EQ_DT20, b);
    if (eq < EQ_G17)  return prop_eq_dt1_col(eq - EQ_DT10, b);
    if (eq == EQ_G17) return prop_eq_g17_col(b);
    if (eq == EQ_WLIN) return prop_eq_wlin_k(EQ_WLIN, b, 0u);
    if (eq == EQ_WLIN2) return prop_eq_wlin_k(EQ_WLIN2, b, 4u);
    if (eq == EQ_ERNG) return prop_eq_erng_col(b);
    if (eq == EQ_MAJ17) return prop_eq_maj17_col(b);
    if (eq == EQ_DT1_17) return prop_eq_dt1_17_col(b);
    if (eq == EQ_G16) return prop_eq_g16_col(b);
    if (eq == EQ_G16P) return prop_eq_g16p_col(b);
    if (eq == EQ_G16D) return prop_eq_g16d_col(b);
    if (eq >= EQ_WOCT0 && eq < EQ_WLIN2) return prop_eq_woct_col((eq - EQ_WOCT0) + 1u, b);
    return prop_eq_oct_all();
}

static u32 eq_reason_lits(u32 v, u32 r, u16 out[256]) {
    if (!appc_mem_tick(1024u)) return 0u;
    u32 eq = (r >> 14u) & 63u, col = (r >> 9u) & 31u;
    g_r_sub = (r >> 2u) & 127u;
    g_in_reason = 1u; g_r_pos_lim = g_pos[v]; g_r_skip_v = v; r_reset();
    run_eq_col(eq, col);
    g_in_reason = 0u;
    u32 i, ret = g_r_len;
    for (i = 0u; i < ret; i++) out[i] = g_r_buf[i];
    r_reset();
    return ret;
}

/* Build exact CSR var -> (eq, col) list once at startup (deduplicated!). */
static void emit_ref(u32 pass, u32 *cur, u16 l, u32 eq, u32 col) {
    u32 v = l >> 1u;
    if (v == 0u || v >= NG_VARS) return;
    if (pass == 0u) g_ref_head[v + 1u]++;
    else {
        u16 rf = (u16)((eq << 5u) | col);
        u32 s = g_ref_head[v], p = cur[v], i;
        for (i = s; i < p; i++) if (g_ref_data[i] == rf) return;
        if (p < REF_CAP) g_ref_data[cur[v]++] = rf;
    }
}
static u32 build_refs(void) {
    u32 pass, id, b, r, side, k;
    u32 *cur = (u32 *)g_arena; /* reuse static buffer (0 B stack!) */
    appc_memset_u8((u8 *)(g_ref_head), (u8)(0), (u32)(sizeof(g_ref_head)));
    for (pass = 0u; pass < 2u; pass++) {
        if (pass == 1u) {
            u32 i;
            { u32 acc = 0u; for (i = 0u; i <= NG_VARS; i++) { acc += g_ref_head[i]; if (acc > REF_CAP) return 0u; g_ref_head[i] = (u16)acc; } }
            for (i = 0u; i < NG_VARS; i++) cur[i] = g_ref_head[i];
        }
        for (id = 0u; id < 7u; id++) {
            static const u8  AE[7] = { 0u,1u,0u,1u,1u,0u,1u };
            static const u32 AR[7] = { 9u,9u,10u,10u,11u,12u,12u };
            for (b = 0u; b < 32u; b++) {
                emit_ref(pass, cur, AE[id] ? lit_e(0u,AR[id],b) : lit_a(0u,AR[id],b), EQ_ADD0+id, b);
                emit_ref(pass, cur, AE[id] ? lit_e(1u,AR[id],b) : lit_a(1u,AR[id],b), EQ_ADD0+id, b);
                if (b > 0u) emit_ref(pass, cur, lit_c_add(id, b-1u), EQ_ADD0+id, b);
                if (b < 31u) emit_ref(pass, cur, lit_c_add(id, b), EQ_ADD0+id, b);
            }
        }
        for (id = 0u; id < 20u; id++) {
            r = 8u + (id >> 1u); side = id & 1u;
            for (b = 0u; b < 32u; b++) {
                emit_ref(pass, cur, lit_e(side,r,b), EQ_T20+id, b);
                emit_ref(pass, cur, lit_a(side,r,b), EQ_T20+id, b);
                emit_ref(pass, cur, lit_a(side,r-4u,b), EQ_T20+id, b);
                emit_ref(pass, cur, lit_a(side,r-1u,(b+2u)&31u), EQ_T20+id, b);
                emit_ref(pass, cur, lit_a(side,r-1u,(b+13u)&31u), EQ_T20+id, b);
                emit_ref(pass, cur, lit_a(side,r-1u,(b+22u)&31u), EQ_T20+id, b);
                emit_ref(pass, cur, lit_a(side,r-1u,b), EQ_T20+id, b);
                emit_ref(pass, cur, lit_a(side,r-2u,b), EQ_T20+id, b);
                emit_ref(pass, cur, lit_a(side,r-3u,b), EQ_T20+id, b);
                for (k = 0u; k < 3u; k++) {
                    if (b > 0u) emit_ref(pass, cur, lit_c_t2(id,b-1u,k), EQ_T20+id, b);
                    if (b < 31u) emit_ref(pass, cur, lit_c_t2(id,b,k), EQ_T20+id, b);
                }
            }
        }
        for (id = 0u; id < 10u; id++) {
            r = 8u + id;
            for (b = 0u; b < 32u; b++) {
                for (side = 0u; side < 2u; side++) {
                    emit_ref(pass, cur, lit_e(side,r,b), EQ_DT20+id, b);
                    emit_ref(pass, cur, lit_a(side,r,b), EQ_DT20+id, b);
                    emit_ref(pass, cur, lit_a(side,r-4u,b), EQ_DT20+id, b);
                    emit_ref(pass, cur, lit_a(side,r-1u,(b+2u)&31u), EQ_DT20+id, b);
                    emit_ref(pass, cur, lit_a(side,r-1u,(b+13u)&31u), EQ_DT20+id, b);
                    emit_ref(pass, cur, lit_a(side,r-1u,(b+22u)&31u), EQ_DT20+id, b);
                    emit_ref(pass, cur, lit_a(side,r-1u,b), EQ_DT20+id, b);
                    emit_ref(pass, cur, lit_a(side,r-2u,b), EQ_DT20+id, b);
                    emit_ref(pass, cur, lit_a(side,r-3u,b), EQ_DT20+id, b);
                }
                for (k = 0u; k < 4u; k++) {
                    if (b > 0u) emit_ref(pass, cur, lit_c_dt2(id,b-1u,k), EQ_DT20+id, b);
                    if (b < 31u) emit_ref(pass, cur, lit_c_dt2(id,b,k), EQ_DT20+id, b);
                }
            }
        }
        for (id = 0u; id < 6u; id++) {
            r = 12u + id;
            for (b = 0u; b < 32u; b++) {
                for (side = 0u; side < 2u; side++) {
                    emit_ref(pass, cur, lit_e(side,r,b), EQ_DT10+id, b);
                    emit_ref(pass, cur, lit_a(side,r-4u,b), EQ_DT10+id, b);
                    emit_ref(pass, cur, lit_e(side,r-4u,b), EQ_DT10+id, b);
                    emit_ref(pass, cur, lit_e(side,r-1u,(b+6u)&31u), EQ_DT10+id, b);
                    emit_ref(pass, cur, lit_e(side,r-1u,(b+11u)&31u), EQ_DT10+id, b);
                    emit_ref(pass, cur, lit_e(side,r-1u,(b+25u)&31u), EQ_DT10+id, b);
                    emit_ref(pass, cur, lit_e(side,r-1u,b), EQ_DT10+id, b);
                    emit_ref(pass, cur, lit_e(side,r-2u,b), EQ_DT10+id, b);
                    emit_ref(pass, cur, lit_e(side,r-3u,b), EQ_DT10+id, b);
                }
                for (k = 0u; k < 4u; k++) {
                    if (b > 0u) emit_ref(pass, cur, lit_c_dt1(id,b-1u,k), EQ_DT10+id, b);
                    if (b < 31u) emit_ref(pass, cur, lit_c_dt1(id,b,k), EQ_DT10+id, b);
                }
            }
        }
        for (b = 0u; b < 32u; b++) {
            emit_ref(pass, cur, plit(W_G17,b), EQ_G17, b);
            emit_ref(pass, cur, lit_a(0u,13u,b), EQ_G17, b);
            emit_ref(pass, cur, lit_e(0u,13u,b), EQ_G17, b);
            emit_ref(pass, cur, lit_e(0u,16u,(b+6u)&31u), EQ_G17, b);
            emit_ref(pass, cur, lit_e(0u,16u,(b+11u)&31u), EQ_G17, b);
            emit_ref(pass, cur, lit_e(0u,16u,(b+25u)&31u), EQ_G17, b);
            emit_ref(pass, cur, lit_e(0u,16u,b), EQ_G17, b);
            emit_ref(pass, cur, lit_e(0u,15u,b), EQ_G17, b);
            emit_ref(pass, cur, lit_e(0u,14u,b), EQ_G17, b);
            emit_ref(pass, cur, lit_e(0u,17u,b), EQ_G17, b);
            for (k = 0u; k < 3u; k++) {
                if (b > 0u) emit_ref(pass, cur, lit_c_g17(b-1u,k), EQ_G17, b);
                if (b < 31u) emit_ref(pass, cur, lit_c_g17(b,k), EQ_G17, b);
            }
            emit_ref(pass, cur, plit(W_G17,b), EQ_OCT0, 0u);
            emit_ref(pass, cur, lit_a(0u,17u,b), EQ_OCT0, 0u);
            emit_ref(pass, cur, lit_a(0u,16u,b), EQ_OCT0, 0u);
            emit_ref(pass, cur, lit_a(0u,15u,b), EQ_OCT0, 0u);
            emit_ref(pass, cur, lit_e(0u,17u,b), EQ_OCT0, 0u);
            emit_ref(pass, cur, lit_e(0u,16u,b), EQ_OCT0, 0u);
            emit_ref(pass, cur, lit_e(0u,15u,b), EQ_OCT0, 0u);
            emit_ref(pass, cur, lit_e(0u,14u,b), EQ_OCT0, 0u);
        }
    
        {
            static const u8 IDX[6][3] = {
                {6u,8u,31u}, {31u,1u,24u}, {29u,31u,22u},
                {3u,14u,31u}, {31u,10u,27u}, {20u,31u,16u}
            };
            u32 c, ok;
            for (ok = 0u; ok < 8u; ok++) {
                u32 eq = (ok < 4u) ? EQ_WLIN : EQ_WLIN2;
                u32 kbase = (ok < 4u) ? 0u : 4u;
                for (c = 0u; c < 6u; c++) {
                    u32 col = (ok - kbase) * 6u + c, ii;
                    for (ii = 0u; ii < 3u; ii++) {
                        u16 l = (ok == 0u) ? plit(W_G17, IDX[c][ii]) : lit_woct_s(ok, IDX[c][ii]);
                        emit_ref(pass, cur, l, eq, col);
                    }
                }
            }
            for (ok = 1u; ok < 8u; ok++) {
                u32 lsb = (u32)__builtin_ctz(OCT_PTS[ok]);
                for (b = lsb; b < 32u; b++) {
                    emit_ref(pass, cur, plit(W_G17, b), EQ_WOCT0 + (ok - 1u), b);
                    emit_ref(pass, cur, lit_woct_s(ok, b), EQ_WOCT0 + (ok - 1u), b);
                    if (b > lsb) emit_ref(pass, cur, lit_woct_c(ok, b - 1u), EQ_WOCT0 + (ok - 1u), b);
                    if (b < 31u) emit_ref(pass, cur, lit_woct_c(ok, b), EQ_WOCT0 + (ok - 1u), b);
                }
            }
            for (b = 0u; b < 32u; b++) {
                emit_ref(pass, cur, lit_a(0u,17u,b), EQ_MAJ17, b);
                emit_ref(pass, cur, lit_a(0u,16u,b), EQ_MAJ17, b);
                emit_ref(pass, cur, lit_a(0u,15u,b), EQ_MAJ17, b);
                emit_ref(pass, cur, lit_e(0u,17u,(b+6u)&31u), EQ_DT1_17, b);
                emit_ref(pass, cur, lit_e(0u,17u,(b+11u)&31u), EQ_DT1_17, b);
                emit_ref(pass, cur, lit_e(0u,17u,(b+25u)&31u), EQ_DT1_17, b);
                emit_ref(pass, cur, lit_e(0u,17u,b), EQ_DT1_17, b);
                emit_ref(pass, cur, lit_e(0u,16u,b), EQ_DT1_17, b);
                emit_ref(pass, cur, lit_e(0u,15u,b), EQ_DT1_17, b);
                for (k = 0u; k < 4u; k++) {
                    if (b > 0u) {
                        emit_ref(pass, cur, lit_c_m17(b-1u,k), EQ_MAJ17, b);
                        emit_ref(pass, cur, lit_c_d17(b-1u,k), EQ_DT1_17, b);
                    }
                    if (b < 31u) {
                        emit_ref(pass, cur, lit_c_m17(b,k), EQ_MAJ17, b);
                        emit_ref(pass, cur, lit_c_d17(b,k), EQ_DT1_17, b);
                    }
                }
            }
            emit_ref(pass, cur, plit(W_LE(17),8u), EQ_ERNG, 0u);
            emit_ref(pass, cur, plit(W_LE(17),7u), EQ_ERNG, 0u);
            emit_ref(pass, cur, plit(W_LE(17),23u), EQ_ERNG, 1u);
            emit_ref(pass, cur, plit(W_LE(17),22u), EQ_ERNG, 1u);
            emit_ref(pass, cur, plit(W_LE(17),21u), EQ_ERNG, 1u);
            for (c = 27u; c <= 30u; c++) emit_ref(pass, cur, plit(W_LA(17), c), EQ_ERNG, 2u);
            for (c = 21u; c <= 24u; c++) emit_ref(pass, cur, plit(W_LA(17), c), EQ_ERNG, 3u);
            emit_ref(pass, cur, plit(W_LA(17),8u), EQ_ERNG, 4u);
            emit_ref(pass, cur, plit(W_LA(17),7u), EQ_ERNG, 4u);
            emit_ref(pass, cur, plit(W_LA(17),28u), EQ_ERNG, 5u);
            emit_ref(pass, cur, plit(W_LA(17),27u), EQ_ERNG, 5u);
            for (c = 10u; c <= 16u; c++) emit_ref(pass, cur, plit(W_LA(17), c), EQ_ERNG, 6u);
            emit_ref(pass, cur, plit(W_G17,28u), EQ_ERNG, 7u);
            emit_ref(pass, cur, plit(W_G17,27u), EQ_ERNG, 7u);
            for (c = 10u; c <= 13u; c++) emit_ref(pass, cur, plit(W_G17, c), EQ_ERNG, 8u);
            for (b = 0u; b < 32u; b++) {
                emit_ref(pass, cur, plit(W_G16,b), EQ_G16, b);
                emit_ref(pass, cur, lit_a(0u,12u,b), EQ_G16, b);
                emit_ref(pass, cur, lit_e(0u,12u,b), EQ_G16, b);
                emit_ref(pass, cur, lit_e(0u,15u,(b+6u)&31u), EQ_G16, b);
                emit_ref(pass, cur, lit_e(0u,15u,(b+11u)&31u), EQ_G16, b);
                emit_ref(pass, cur, lit_e(0u,15u,(b+25u)&31u), EQ_G16, b);
                emit_ref(pass, cur, lit_e(0u,15u,b), EQ_G16, b);
                emit_ref(pass, cur, lit_e(0u,14u,b), EQ_G16, b);
                emit_ref(pass, cur, lit_e(0u,13u,b), EQ_G16, b);
                emit_ref(pass, cur, lit_e(0u,16u,b), EQ_G16, b);
                for (k = 0u; k < 3u; k++) {
                    if (b > 0u) emit_ref(pass, cur, lit_c_g16(b-1u,k), EQ_G16, b);
                    if (b < 31u) emit_ref(pass, cur, lit_c_g16(b,k), EQ_G16, b);
                }
                if (b >= 13u) {
                    emit_ref(pass, cur, plit(W_G16,b), EQ_G16P, b);
                    emit_ref(pass, cur, lit_g16p(b), EQ_G16P, b);
                    if (b > 13u) emit_ref(pass, cur, lit_c_g16p(b-1u), EQ_G16P, b);
                    if (b < 31u) emit_ref(pass, cur, lit_c_g16p(b), EQ_G16P, b);
                }
                emit_ref(pass, cur, lit_g16p((b+17u)&31u), EQ_G16D, b);
                emit_ref(pass, cur, lit_g16p((b+19u)&31u), EQ_G16D, b);
                emit_ref(pass, cur, plit(W_G16,(b+17u)&31u), EQ_G16D, b);
                emit_ref(pass, cur, plit(W_G16,(b+19u)&31u), EQ_G16D, b);
                if (b + 10u < 32u) {
                    emit_ref(pass, cur, lit_g16p(b+10u), EQ_G16D, b);
                    emit_ref(pass, cur, plit(W_G16,b+10u), EQ_G16D, b);
                }
                for (k = 0u; k < 4u; k++) {
                    if (b > 0u) emit_ref(pass, cur, lit_c_g16d(b-1u,k), EQ_G16D, b);
                    if (b < 31u) emit_ref(pass, cur, lit_c_g16d(b,k), EQ_G16D, b);
                }
            }
        }
    }
    /* Compact deduplicated slices in-place so g_ref_head matches actual len! */
    u32 dst = 0u, v;
    for (v = 0u; v < NG_VARS; v++) {
        u32 s = g_ref_head[v], e = cur[v], i;
        if (e > g_ref_head[v + 1u]) return 0u;
        g_ref_head[v] = (u16)dst;
        for (i = s; i < e; i++) g_ref_data[dst++] = g_ref_data[i];
    }
    g_ref_head[NG_VARS] = (u16)dst;
    g_ref_used = dst;
    return 1u;
}

/* === Compact 2-word binary pool + 4-u16 header arena (len >= 3) === */
static inline u32 cl_words(u32 len) { return (4u + len + 3u) & ~3u; }
static inline u32 rd_next16(u16 v) { return (v == NO_OFF16) ? NO_OFF : ((u32)v << 2u); }
static inline u16 wr_next16(u32 off) { return (off == NO_OFF) ? NO_OFF16 : (u16)(off >> 2u); }

static void watch_attach(u16 lit, u32 off, u32 which) {
    u16 *c = &g_arena[off];
    c[2u + which] = g_watch_head[lit];
    g_watch_head[lit] = wr_next16(off);
    sat_add(&g_cnt.arena_rw, 2u);
}

static void watch_unlink(u16 lit, u32 off, u32 which) {
    if (!appc_mem_tick(2u)) return;
    u32 cur = rd_next16(g_watch_head[lit]), prev = NO_OFF, prev_which = 0u;
    while (cur != NO_OFF) {
        if (!appc_mem_tick(6u)) return;
        u16 *cc = &g_arena[cur];
        u32 cw = (cur == off) ? which : ((cc[5] == lit) ? 1u : 0u);
        u32 nxt = rd_next16(cc[2u + cw]);
        if (cur == off) {
            if (prev == NO_OFF) g_watch_head[lit] = wr_next16(nxt);
            else g_arena[prev + 2u + prev_which] = wr_next16(nxt);
            cc[2u + cw] = NO_OFF16;
            return;
        }
        prev = cur; prev_which = cw; cur = nxt;
    }
}

static u32 relink_arena_watches(void) {
    u32 i, k, full_canon = (g_dec_lvl == 0u) ? 1u : 0u;
    if (!appc_mem_tick((u64)NG_VARS * 2ULL)) return 0u;
    for (i = 0u; i < NG_VARS * 2u; i++) g_watch_head[i] = NO_OFF16;
    for (i = 0u; i < g_n_cl; i++) {
        if (!appc_mem_tick(10u)) return 0u;
        u32 off = rd_next16(g_cl_list[i]); u16 *c = &g_arena[off];
        u32 len = c[0];
        c[2] = NO_OFF16; c[3] = NO_OFF16;
        if (len < 2u || len > MAX_CL_LEN) { c[0] = 0u; continue; }
        if (full_canon) {
            if (!appc_mem_tick((u64)len * 10ULL)) return 0u;
            /* Canonicalize + deduplicate ALL literals in-place (reuses g_shk_mark + g_seen; zero touch to g_tmp_cl!) */
            u32 w = 0u, taut = 0u;
            for (k = 0u; k < len; k++) {
                u16 r = rep_lit(c[4u + k]);
                u32 rv = r >> 1u;
                if (rv == 0u) {
                    if (r & 1u) { taut = 1u; break; } /* const TRUE */
                    continue; /* const FALSE */
                }
                if (get_bit(g_shk_mark, rv)) {
                    if (get_bit(g_seen, rv) != (u8)(r & 1u)) { taut = 1u; break; }
                    continue; /* duplicate literal */
                }
                set_bit(g_shk_mark, rv);
                if (r & 1u) set_bit(g_seen, rv); else clr_bit(g_seen, rv);
                c[4u + w] = r;
                w++;
            }
            for (k = 0u; k < w; k++) {
                u32 rv = c[4u + k] >> 1u;
                clr_bit(g_shk_mark, rv);
                clr_bit(g_seen, rv);
            }
            if (taut) { c[0] = 0u; continue; }
            if (w == 0u) { c[0] = 0u; return 0u; }
            if (w == 1u) {
                u16 u = c[4]; c[0] = 0u;
                if (!enqueue(u, 0u)) return 0u;
                continue;
            }
            c[0] = (u16)w;
        }
        if (c[4] == c[5] || c[4] == (c[5] ^ 1u)) { c[0] = 0u; continue; }
        watch_attach(c[4], off, 0u);
        watch_attach(c[5], off, 1u);
    }
    return 1u;
}

static void bin_link_id(u32 id) {
    u16 l0 = g_bin_l0[id], l1 = g_bin_l1[id];
    u16 w0 = (u16)(l0 ^ 1u), w1 = (u16)(l1 ^ 1u);
    g_bin_nxt[id * 2u]      = g_bin_head[w0]; g_bin_head[w0] = (u16)(id * 2u);
    g_bin_nxt[id * 2u + 1u] = g_bin_head[w1]; g_bin_head[w1] = (u16)(id * 2u + 1u);
    sat_add(&g_cnt.bin_rw, 2u);
}

/* Forward decl for bin_gc / add_bin lvl0 unit/equiv discovery */
static u32 merge_equiv_flat(u32 u, u16 target_lit);

static u32 bin_gc(u32 force_half_learnt) {
    u32 i, w = 0u, n_perm = 0u;
    u32 drop_learnt_lim = 0u;
    if (g_bin_top > g_bin_perm_top && (force_half_learnt || g_bin_top >= (MAX_BIN * 9u) / 10u)) {
        drop_learnt_lim = g_bin_perm_top + ((g_bin_top - g_bin_perm_top) >> 1u);
    }
    if (!appc_mem_tick((u64)NG_VARS * 2ULL)) return 0u;
    for (i = 0u; i < NG_VARS * 2u; i++) g_bin_head[i] = NO_BIN;
    for (i = 0u; i < g_bin_top; i++) {
        if (!appc_mem_tick(24u)) return 0u;
        u32 is_p = (i < g_bin_perm_top) ? 1u : 0u;
        if (!is_p && i < drop_learnt_lim) continue;
        u16 l0 = rep_lit(g_bin_l0[i]), l1 = rep_lit(g_bin_l1[i]);
        if (l0 == (l1 ^ 1u)) continue; /* tautology */
        u32 v0 = l0 >> 1u, v1 = l1 >> 1u;
        u8 val0 = g_val[v0], val1 = g_val[v1];
        if ((v0 == 0u && (l0 & 1u)) || (v1 == 0u && (l1 & 1u))) continue; /* const TRUE */
        if (val0 != UNDEF && g_level[v0] == 0u) {
            if ((val0 ^ (l0 & 1u)) == 1u) continue; /* satisfied at lvl0 */
            if (g_dec_lvl == 0u) {
                if (!enqueue(l1, 0u)) return 0u;
                continue;
            }
        }
        if (val1 != UNDEF && g_level[v1] == 0u) {
            if ((val1 ^ (l1 & 1u)) == 1u) continue;
            if (g_dec_lvl == 0u) {
                if (!enqueue(l0, 0u)) return 0u;
                continue;
            }
        }
        if (l0 == l1) {
            if (g_dec_lvl == 0u && !enqueue(l0, 0u)) return 0u;
            continue;
        }
        if (l0 > l1) { u16 t = l0; l0 = l1; l1 = t; }
        /* Quick dedup along shorter watch list (up to 32 hops) */
        u16 e = g_bin_head[l0 ^ 1u]; u32 hops = 0u, dup = 0u;
        while (e != NO_BIN && hops < 32u) {
            if (!appc_mem_tick(4u)) return 0u;
            u32 eid = e >> 1u;
            u16 oth = (e & 1u) ? g_bin_l0[eid] : g_bin_l1[eid];
            if (oth == l1) { dup = 1u; break; }
            e = g_bin_nxt[e]; hops++;
        }
        if (dup) continue;
        g_bin_l0[w] = l0; g_bin_l1[w] = l1;
        bin_link_id(w);
        w++;
        if (is_p) n_perm++;
    }
    g_bin_top = w;
    g_bin_perm_top = n_perm;
    return 1u;
}

/* Add binary clause (l0 | l1). Returns 1 if ok, 0 if UNSAT at lvl0. */
static u32 add_bin(u16 l0, u16 l1, u32 is_perm, u32 *out_added) {
    if (out_added) *out_added = 0u;
    if (!appc_mem_tick(20u)) return 0u;
    u16 rl0 = rep_lit(l0), rl1 = rep_lit(l1);
    if (rl0 == (rl1 ^ 1u)) return 1u;
    if (rl0 == rl1) return (g_dec_lvl == 0u) ? enqueue(rl0, 0u) : 1u;
    if (g_dec_lvl == 0u) {
        u8 v0 = lit_val(rl0), v1 = lit_val(rl1);
        if (v0 == 1u || v1 == 1u) return 1u;
        if (v0 == 0u && v1 == 0u) return 0u;
        if (v0 == 0u) return enqueue(rl1, 0u);
        if (v1 == 0u) return enqueue(rl0, 0u);
    }
    if (rl0 > rl1) { u16 t = rl0; rl0 = rl1; rl1 = t; }
    /* Check duplicate on watch list of rl0^1 (up to 48 hops) */
    u16 e = g_bin_head[rl0 ^ 1u]; u32 hops = 0u;
    while (e != NO_BIN && hops < 48u) {
        if (!appc_mem_tick(4u)) return 0u;
        u32 eid = e >> 1u;
        u16 oth = (e & 1u) ? g_bin_l0[eid] : g_bin_l1[eid];
        if (oth == rl1) return 1u; /* already present */
        if (g_dec_lvl == 0u && oth == (rl1 ^ 1u)) {
            /* (rl0|rl1) & (rl0|~rl1) => unit rl0! */
            return enqueue(rl0, 0u);
        }
        e = g_bin_nxt[e]; hops++;
    }
    /* At lvl0 check inverse watch list of rl0: (~rl0|rl1) => unit rl1, (~rl0|~rl1) => rl0==~rl1 */
    if (g_dec_lvl == 0u) {
        e = g_bin_head[rl0]; hops = 0u;
        while (e != NO_BIN && hops < 48u) {
            if (!appc_mem_tick(4u)) return 0u;
            u32 eid = e >> 1u;
            u16 oth = (e & 1u) ? g_bin_l0[eid] : g_bin_l1[eid];
            if (oth == rl1) return enqueue(rl1, 0u);
            if (oth == (rl1 ^ 1u)) {
                return merge_equiv_flat(rl0 >> 1u, (u16)(rl1 ^ (rl0 & 1u) ^ 1u));
            }
            e = g_bin_nxt[e]; hops++;
        }
    }
    if (g_bin_top >= MAX_BIN) {
        if (!bin_gc(1u)) return 0u;
        if (g_bin_top >= MAX_BIN) return 1u; /* gracefully skip if saturated */
    }
    u32 id = g_bin_top++;
    g_bin_l0[id] = rl0; g_bin_l1[id] = rl1;
    bin_link_id(id);
    if (is_perm && g_dec_lvl == 0u && g_bin_perm_top == id && g_bin_perm_top < 3072u) {
        g_bin_perm_top++;
    }
    if (out_added) *out_added = 1u;
    return 1u;
}

static u32 add_learnt(const u16 *lits, u32 len, u32 lbd) {
    if (len == 2u) {
        add_bin(lits[0], lits[1], 0u, NULL);
        return NO_OFF; /* handled in binary pool */
    }
    u32 w = cl_words(len);
    if (len < 3u || len > MAX_CL_LEN || g_arena_top + w > ARENA_SZ || g_n_cl >= MAX_CLS) return NO_OFF;
    u32 off = g_arena_top; u16 *c = &g_arena[off]; g_arena_top += w;
    c[0] = (u16)len; c[1] = (u16)(lbd > 255u ? 255u : lbd); /* used=0 at birth! */
    c[2] = NO_OFF16; c[3] = NO_OFF16;
    u32 i; for (i = 0u; i < len; i++) c[4u + i] = lits[i];
    sat_add(&g_cnt.arena_rw, 4u + len);
    g_cl_list[g_n_cl++] = wr_next16(off);
    watch_attach(lits[0], off, 0u); watch_attach(lits[1], off, 1u);
    return off;
}

static u32 reduce_db(u32 force_room) {
    if (g_n_cl == 0u) return 1u;
    if (!appc_mem_tick((u64)g_trail_top * 5ULL + (u64)g_n_cl * 40ULL + 64ULL)) return 0u;
    u32 i, j, keep_n = 0u;
    appc_memset_u8((u8 *)(g_lock_off), (u8)(0), (u32)(sizeof(g_lock_off)));
    for (i = 0u; i < g_trail_top; i++) {
        u32 v = g_trail[i] >> 1u, r = g_reason[v];
        if ((r & 3u) == 1u && g_level[v] > 0u) set_bit(g_lock_off, r >> 2u);
    }
    u32 lbd_cnt[32]; appc_memset_u8((u8 *)(lbd_cnt), (u8)(0), (u32)(sizeof(lbd_cnt)));
    u32 n_free = 0u, allow_t2 = (g_n_cl < 10000u) ? 1u : 0u;
    u32 tier = 0u;
    for (i = 0u; i < g_n_cl; i++) {
        sat_add(&g_cnt.reduce_step, 1u);
        u32 off = rd_next16(g_cl_list[i]);
        if (g_arena[off] < 3u || get_bit(g_lock_off, off >> 2u)) continue;
        u32 lbd = g_arena[off + 1u] & 0xffu; u32 used = g_arena[off + 1u] & 0x100u;
        if (lbd <= 2u || (allow_t2 && lbd <= 4u && used)) continue;
        lbd_cnt[lbd < 31u ? lbd : 31u]++; n_free++;
    }
    if ((n_free * 6u < g_n_cl && g_n_cl > 21000u) ||
        (force_room && n_free * 4u < g_n_cl) ||
        (g_arena_top >= (ARENA_SZ * 88u) / 100u && n_free * 5u < g_n_cl)) {
        tier = 1u; appc_memset_u8((u8 *)(lbd_cnt), (u8)(0), (u32)(sizeof(lbd_cnt))); n_free = 0u;
        for (i = 0u; i < g_n_cl; i++) {
            u32 off = rd_next16(g_cl_list[i]);
            if (g_arena[off] < 3u || get_bit(g_lock_off, off >> 2u)) continue;
            u32 len = g_arena[off], lbd = g_arena[off + 1u] & 0xffu;
            if (lbd <= 1u || (lbd == 2u && len <= 5u)) continue;
            lbd_cnt[lbd < 31u ? lbd : 31u]++; n_free++;
        }
    }
    if (tier == 1u && (n_free * 6u < g_n_cl || (force_room && n_free * 4u < g_n_cl))) {
        tier = 2u; appc_memset_u8((u8 *)(lbd_cnt), (u8)(0), (u32)(sizeof(lbd_cnt))); n_free = 0u;
        for (i = 0u; i < g_n_cl; i++) {
            u32 off = rd_next16(g_cl_list[i]);
            if (g_arena[off] < 3u || get_bit(g_lock_off, off >> 2u)) continue;
            u32 len = g_arena[off], lbd = g_arena[off + 1u] & 0xffu, used = g_arena[off + 1u] & 0x100u;
            if (lbd <= 1u || len <= 3u || (lbd == 2u && len <= 5u && used)) continue;
            lbd_cnt[lbd < 31u ? lbd : 31u]++; n_free++;
        }
    }
    if (tier == 2u && (n_free * 6u < g_n_cl || (force_room && n_free * 4u < g_n_cl))) {
        tier = 3u; appc_memset_u8((u8 *)(lbd_cnt), (u8)(0), (u32)(sizeof(lbd_cnt))); n_free = 0u;
        for (i = 0u; i < g_n_cl; i++) {
            u32 off = rd_next16(g_cl_list[i]);
            if (g_arena[off] < 3u || get_bit(g_lock_off, off >> 2u)) continue;
            u32 len = g_arena[off], lbd = g_arena[off + 1u] & 0xffu, used = g_arena[off + 1u] & 0x100u;
            /* Score bucket 0..31: prefer dropping unused & longer clauses while keeping lbd<=1! */
            if (lbd <= 1u && !force_room) continue;
            u32 sc = (len < 15u ? len : 15u) + (used ? 0u : 16u);
            lbd_cnt[sc]++; n_free++;
        }
    }
    u32 drop_target = (n_free + 1u) / 2u, cut = 32u, acc = 0u;
    if (tier >= 1u && drop_target > g_n_cl / 3u) drop_target = g_n_cl / 3u;
    if (tier >= 2u && drop_target < g_n_cl / 4u) {
        u32 cap = g_n_cl / 4u;
        drop_target = (cap < n_free) ? cap : n_free;
    }
    for (i = 31u; ; i--) {
        acc += lbd_cnt[i];
        if (acc >= drop_target) { cut = i; break; }
        if (i == 0u) break;
    }
    u32 new_top = 0u, dropped = 0u;
    for (i = 0u; i < g_n_cl; i++) {
        sat_add(&g_cnt.reduce_step, 1u);
        u32 off = rd_next16(g_cl_list[i]); u16 *c = &g_arena[off];
        u32 len = c[0], lbd = c[1] & 0xffu, used = c[1] & 0x100u;
        u32 locked = get_bit(g_lock_off, off >> 2u);
        if (len < 2u || (len < 3u && !locked)) { c[2] = 0xffffu; c[3] = 0xffffu; continue; }
        u32 prot = locked;
        if (!prot) {
            if (tier == 0u) prot = (lbd <= 2u || (allow_t2 && lbd <= 4u && used));
            else if (tier == 1u) prot = (lbd <= 1u || (lbd == 2u && len <= 5u));
            else if (tier == 2u) prot = (lbd <= 1u || len <= 3u || (lbd == 2u && len <= 5u && used));
            else prot = (lbd <= 1u && !force_room);
        }
        u32 keep = 1u;
        if (!prot) {
            u32 lb = (tier == 3u) ? ((len < 15u ? len : 15u) + (used ? 0u : 16u)) : ((lbd < 31u) ? lbd : 31u);
            if (lb > cut || (lb == cut && dropped < drop_target)) { keep = 0u; dropped++; }
        }
        if (keep) {
            c[1] = (u16)lbd;
            /* reuse c[2..3] to stash 32-bit new_top during compaction! */
            c[2] = (u16)(new_top & 0xffffu); c[3] = (u16)(new_top >> 16u);
            new_top += cl_words(len); g_cl_list[keep_n++] = wr_next16(off);
        } else { c[2] = 0xffffu; c[3] = 0xffffu; }
    }
    for (i = 0u; i < g_trail_top; i++) {
        u32 v = g_trail[i] >> 1u, r = g_reason[v];
        if ((r & 3u) == 1u && g_level[v] > 0u) {
            u32 ooff = (r >> 2u) << 2u;
            u16 *sc = &g_arena[ooff];
            u32 noff = (u32)sc[2] | ((u32)sc[3] << 16u);
            g_reason[v] = make_cl_reason(noff);
        }
    }
    for (i = 0u; i < keep_n; i++) {
        u32 ooff = rd_next16(g_cl_list[i]); u16 *src = &g_arena[ooff];
        u32 noff = (u32)src[2] | ((u32)src[3] << 16u), w = cl_words(src[0]);
        u16 *dst = &g_arena[noff];
        if (dst != src) { for (j = 0u; j < w; j++) dst[j] = src[j]; sat_add(&g_cnt.arena_rw, w); }
        g_cl_list[i] = wr_next16(noff);
    }
    g_n_cl = keep_n; g_arena_top = new_top;
    if (!relink_arena_watches()) return 0u;
    if (g_bin_top >= (MAX_BIN * 9u) / 10u && !bin_gc(0u)) return 0u;
    return 1u;
}

static u32 propagate(void) {
    g_confl_off = NO_OFF; g_confl_len = 0u;
    for (;;) {
        if (g_cd_abort) return 0u;
        while (g_qhead < g_trail_top) {
            if (g_cd_abort) return 0u;
            u16 p = g_trail[g_qhead++], fl = (u16)(p ^ 1u);
            /* 1) Binary implication pool FIRST (zero arena touch, cache-tight!) */
            u16 be = g_bin_head[p];
            while (be != NO_BIN) {
                if (g_cd_abort) return 0u;
                u32 id = be >> 1u, side = be & 1u;
                u16 other = side ? g_bin_l0[id] : g_bin_l1[id];
                sat_add(&g_cnt.bin_rw, 1u);
                u8 ov = lit_val(other);
                if (ov == 0u) {
                    g_confl_off = NO_OFF; g_confl_len = 2u;
                    g_confl_lits[0] = fl; g_confl_lits[1] = other;
                    g_qhead = g_trail_top; g_dirty = 0ULL; return 0u;
                }
                if (ov == UNDEF && !enqueue(other, make_bin_reason(fl))) {
                    g_confl_off = NO_OFF; g_confl_len = 2u;
                    g_confl_lits[0] = fl; g_confl_lits[1] = other;
                    g_qhead = g_trail_top; g_dirty = 0ULL; return 0u;
                }
                be = g_bin_nxt[be];
            }
            /* 2) Arena 2-watched clauses (len >= 3) */
            u32 off = rd_next16(g_watch_head[fl]), prev = NO_OFF, prev_which = 0u;
            g_watch_head[fl] = NO_OFF16;
            while (off != NO_OFF) {
                if (g_cd_abort) return 0u;
                u16 *c = &g_arena[off]; u32 len = c[0];
                u32 which = (c[5] == fl) ? 1u : 0u;
                u32 next = rd_next16(c[2u + which]);
                u16 other = c[4u + (which ^ 1u)];
                sat_add(&g_cnt.watch_scan, 1u);
                if (lit_val(other) == 1u) {
                    c[2u + which] = NO_OFF16;
                    if (prev == NO_OFF) g_watch_head[fl] = wr_next16(off);
                    else g_arena[prev + 2u + prev_which] = wr_next16(off);
                    prev = off; prev_which = which; off = next; continue;
                }
                u32 k, found = 0u;
                for (k = 2u; k < len; k++) {
                    if (g_cd_abort) return 0u;
                    u16 lk = c[4u + k]; sat_add(&g_cnt.arena_rw, 1u);
                    if (lit_val(lk) != 0u) {
                        u16 rlk = rep_lit(lk);
                        if (rlk == other || rlk == fl) { c[4u + k] = rlk; continue; }
                        c[4u + which] = rlk; c[4u + k] = fl;
                        c[2u + which] = g_watch_head[rlk];
                        g_watch_head[rlk] = wr_next16(off); found = 1u; break;
                    }
                }
                if (!found) {
                    c[2u + which] = NO_OFF16;
                    if (prev == NO_OFF) g_watch_head[fl] = wr_next16(off);
                    else g_arena[prev + 2u + prev_which] = wr_next16(off);
                    prev = off; prev_which = which;
                    c[1] |= 0x100u;
                    if (lit_val(other) == 0u || !enqueue(other, make_cl_reason(off))) {
                        if (next != NO_OFF) g_arena[prev + 2u + prev_which] = wr_next16(next);
                        c[1] |= 0x100u; g_confl_off = off; g_qhead = g_trail_top; g_dirty = 0ULL; return 0u;
                    }
                }
                off = next;
            }
        }
        if (g_dirty == 0ULL) return 1u;
        u32 eq = (u32)__builtin_ctzll(g_dirty);
        u32 cols = g_eq_dcols[eq];
        g_eq_dcols[eq] = 0u;
        g_dirty &= g_dirty - 1ULL;
        if (eq == EQ_OCT0) {
            if (!prop_eq_oct_all()) { g_qhead = g_trail_top; g_dirty = 0ULL; return 0u; }
        } else {
            while (cols != 0u) {
                u32 b = (u32)__builtin_ctz(cols);
                cols &= cols - 1u;
                if (!run_eq_col(eq, b)) { g_qhead = g_trail_top; g_dirty = 0ULL; return 0u; }
            }
        }
    }
}

static void backtrack(u32 lvl, u32 push_heap) {
    u32 i;
    while (g_trail_top > 0u) {
        if (!appc_mem_tick(6u)) return;
        u16 l = g_trail[g_trail_top - 1u]; u32 v = l >> 1u;
        if (g_level[v] <= lvl) break;
        g_trail_top--; g_val[v] = UNDEF; g_reason[v] = 0u;
        { u32 av; for (av = g_alias_next[v]; av != NO_VAR; av = g_alias_next[av]) { if (!appc_mem_tick(2u)) return; g_val[av] = UNDEF; } }
        if (push_heap) heap_push(v);
    }
    g_qhead = g_trail_top; g_dec_lvl = lvl;
    while (g_dirty != 0ULL) { if (!appc_mem_tick(1u)) return; i = (u32)__builtin_ctzll(g_dirty); g_eq_dcols[i] = 0u; g_dirty &= g_dirty - 1ULL; }
}

static u32 reason_lits_gen(u32 v, u32 r, u16 out[MAX_CL_LEN + 8u]) {
    u32 tag = r & 3u, i, n = 0u;
    if (tag == 2u) {
        if (!appc_mem_tick(3u)) return 0xffffffffu;
        out[0] = rep_lit((u16)(r >> 2u));
        return 1u;
    }
    if (tag == 1u) {
        u32 roff = (r >> 2u) << 2u;
        if (!appc_mem_tick(4u)) return 0xffffffffu;
        u16 *c = &g_arena[roff]; u32 len = c[0];
        if (len > MAX_CL_LEN) return 0xffffffffu;
        if (!appc_mem_tick((u64)len * 4ULL)) return 0xffffffffu;
        for (i = 0u; i < len; i++) {
            u16 rl = rep_lit(c[4u + i]);
            if ((rl >> 1u) != v) out[n++] = rl;
        }
        return n;
    }
    return eq_reason_lits(v, r, out);
}

/* Iterative bounded-depth minimization (zero recursion!) */
static u32 lit_redundant_iter(u16 lit) {
    u32 sp = 0u;
    g_min_stk[sp++] = lit;
    u32 steps = 0u;
    while (sp > 0u) {
        if (!appc_mem_tick(16u)) return 0u;
        u16 cur = g_min_stk[--sp];
        u32 v = cur >> 1u, r = g_reason[v];
        sat_add(&g_cnt.min_step, 1u);
        if (++steps > 128u || r == 0u) return 0u;
        if (g_level[v] == 0u) continue;
        if (!get_bit(g_lvmark, g_level[v])) return 0u;
        u32 n_ant = reason_lits_gen(v, r, g_min_ant), i;
        if (n_ant == 0xffffffffu) return 0u;
        if (!appc_mem_tick((u64)n_ant * 6ULL)) return 0u;
        for (i = 0u; i < n_ant; i++) {
            u32 av = g_min_ant[i] >> 1u;
            if (g_level[av] == 0u || get_bit(g_seen, av)) continue;
            if (g_reason[av] == 0u || !get_bit(g_lvmark, g_level[av]) || sp >= 250u) return 0u;
            g_min_stk[sp++] = g_min_ant[i];
        }
    }
    return 1u;
}

/* CaDiCaL-style bounded block-level 1UIP shrinking (zero recursion, strictly no bloat!) */
static u32 shrink_clause_blocks(u32 out_len) {
    if (out_len < 3u || out_len > 96u) return out_len;
    u32 i, j, lv_done[64], n_done = 0u;
    /* Mark all vars currently in g_tmp_cl[1..out_len-1] via g_seen (already cleared on exit!) */
    for (i = 1u; i < out_len; i++) set_bit(g_seen, g_tmp_cl[i] >> 1u);
    for (i = 1u; i < out_len; i++) {
        if (!appc_mem_tick((u64)out_len * 6ULL + 16ULL)) return out_len;
        u32 v0 = g_tmp_cl[i] >> 1u;
        if (v0 == 0u) continue;
        u32 lv = g_level[v0];
        if (lv == 0u || lv >= g_dec_lvl) continue;
        u32 already = 0u;
        for (j = 0u; j < n_done; j++) if (lv_done[j] == lv) { already = 1u; break; }
        if (already) continue;
        if (n_done < 64u) lv_done[n_done++] = lv;
        u32 cnt = 0u, max_pos = 0u;
        for (j = 1u; j < out_len; j++) {
            u32 vj = g_tmp_cl[j] >> 1u;
            if (vj != 0u && g_level[vj] == lv) {
                cnt++;
                if (g_pos[vj] > max_pos) max_pos = g_pos[vj];
            }
        }
        if (cnt < 2u || cnt > 32u) continue;
        u32 n_sm = 0u, open = 0u, ok = 1u, steps = 0u;
        for (j = 1u; j < out_len; j++) {
            u32 vj = g_tmp_cl[j] >> 1u;
            if (vj != 0u && g_level[vj] == lv && !get_bit(g_shk_mark, vj)) {
                set_bit(g_shk_mark, vj); g_shk_seen[n_sm++] = (u16)vj; open++;
            }
        }
        u32 idx = max_pos + 1u;
        while (open > 1u && ok) {
            if (!appc_mem_tick(16u)) return out_len;
            if (++steps > 64u || idx == 0u) { ok = 0u; break; }
            u16 tp = g_trail[--idx]; u32 pv = tp >> 1u;
            if (g_level[pv] < lv) { ok = 0u; break; }
            if (g_level[pv] != lv || !get_bit(g_shk_mark, pv)) continue;
            u32 r = g_reason[pv];
            if (r == 0u) { ok = 0u; break; }
            u32 na = reason_lits_gen(pv, r, g_shk_ant);
            if (na == 0xffffffffu || !appc_mem_tick((u64)na * 6ULL)) { ok = 0u; break; }
            u32 k;
            for (k = 0u; k < na; k++) {
                u32 qv = g_shk_ant[k] >> 1u;
                if (qv == 0u || g_level[qv] == 0u) continue;
                u32 qlv = g_level[qv];
                if (qlv == lv) {
                    if (!get_bit(g_shk_mark, qv)) {
                        if (n_sm >= 250u) { ok = 0u; break; }
                        set_bit(g_shk_mark, qv); g_shk_seen[n_sm++] = (u16)qv; open++;
                    }
                } else if (qlv > lv || !get_bit(g_seen, qv)) {
                    ok = 0u; break; /* never introduce new lower-level literals! */
                }
            }
            if (!ok) break;
            clr_bit(g_shk_mark, pv); open--;
        }
        u16 uip_lit = 0u;
        if (ok && open == 1u) {
            for (j = 0u; j < n_sm; j++) {
                u32 sv = g_shk_seen[j];
                if (get_bit(g_shk_mark, sv)) { uip_lit = (u16)((sv << 1u) | (u32)g_val[sv]); break; }
            }
        }
        for (j = 0u; j < n_sm; j++) clr_bit(g_shk_mark, g_shk_seen[j]);
        if (ok && open == 1u && uip_lit != 0u) {
            u32 w = 1u, placed = 0u;
            for (j = 1u; j < out_len; j++) {
                u32 vj = g_tmp_cl[j] >> 1u;
                if (vj != 0u && g_level[vj] == lv) {
                    clr_bit(g_seen, vj);
                    if (!placed) { g_tmp_cl[w++] = uip_lit; placed = 1u; }
                } else {
                    g_tmp_cl[w++] = g_tmp_cl[j];
                }
            }
            set_bit(g_seen, uip_lit >> 1u);
            sat_add(&g_cnt.shrink_lit, out_len - w);
            out_len = w;
        }
    }
    for (i = 1u; i < out_len; i++) clr_bit(g_seen, g_tmp_cl[i] >> 1u);
    return out_len;
}

static u32 analyze(u32 *out_bt_lvl, u32 *out_lbd) {
    u32 pathC = 0u, out_len = 1u, idx = g_trail_top;
    u32 n_seen = 0u, n_lv = 0u, truncated = 0u, i, n_ant;
    u16 p = NO_VAR;
    g_tmp_cl[0] = 0u;
    if (g_confl_off != NO_OFF) {
        if (!appc_mem_tick(4u)) { *out_bt_lvl = 0u; *out_lbd = 999u; return 0u; }
        u16 *c = &g_arena[g_confl_off]; n_ant = c[0];
        if (n_ant > MAX_CL_LEN || !appc_mem_tick((u64)n_ant * 6ULL)) { *out_bt_lvl = 0u; *out_lbd = 999u; return 0u; }
        for (i = 0u; i < n_ant; i++) g_ant[i] = rep_lit(c[4u + i]);
    } else {
        n_ant = g_confl_len;
        if (n_ant == 0u || n_ant > MAX_CL_LEN || !appc_mem_tick((u64)n_ant * 6ULL)) { *out_bt_lvl = 0u; *out_lbd = 999u; return 0u; }
        for (i = 0u; i < n_ant; i++) g_ant[i] = rep_lit(g_confl_lits[i]);
    }
    {
        u32 mx = 0u;
        for (i = 0u; i < n_ant; i++) {
            u32 qv = g_ant[i] >> 1u;
            if (qv != 0u && g_level[qv] > mx) mx = g_level[qv];
        }
        if (mx == 0u) { *out_bt_lvl = 0u; *out_lbd = 1u; return 0u; }
        if (mx < g_dec_lvl) { backtrack(mx, 1u); idx = g_trail_top; }
    }
    for (;;) {
        if (!appc_mem_tick((u64)n_ant * 8ULL + 32ULL)) { truncated = 1u; break; }
        sat_add(&g_cnt.analyze_step, 1u);
        for (i = 0u; i < n_ant; i++) {
            u16 q = g_ant[i]; u32 qv = q >> 1u;
            if (qv == 0u || get_bit(g_seen, qv) || g_level[qv] == 0u) continue;
            set_bit(g_seen, qv);
            if (n_seen < MAX_CL_LEN * 4u) g_seen_list[n_seen++] = (u16)qv;
            else { truncated = 1u; break; }
            bump_var(qv);
            if (g_level[qv] >= g_dec_lvl) pathC++;
            else if (out_len < MAX_TMP_CL) g_tmp_cl[out_len++] = q;
            else { truncated = 1u; break; }
        }
        if (truncated) break;
        do { if (idx == 0u || !appc_mem_tick(3u)) { truncated = 1u; break; } p = g_trail[--idx]; } while (!get_bit(g_seen, p >> 1u));
        if (truncated) break;
        u32 pv = p >> 1u; clr_bit(g_seen, pv);
        if (pathC <= 1u) { g_tmp_cl[0] = (u16)(p ^ 1u); break; }
        pathC--;
        u32 r = g_reason[pv]; if (r == 0u) { truncated = 1u; break; }
        u32 rtag = r & 3u;
        if (rtag == 2u) {
            g_ant[0] = rep_lit((u16)(r >> 2u));
            n_ant = 1u;
        } else if (rtag == 1u) {
            u32 roff = (r >> 2u) << 2u;
            u16 *c = &g_arena[roff]; u32 len = c[0]; c[1] |= 0x100u;
            if (len > MAX_CL_LEN || !appc_mem_tick((u64)len * 8ULL + 16ULL)) { truncated = 1u; break; }
            n_ant = 0u;
            u32 p_idx = 0xffffffffu, p_cnt = 0u, hit_seen = 0u, otfs_ok = (len <= 64u) ? 1u : 0u;
            u32 b_count = (out_len - 1u) + pathC, n_sm = 0u;
            for (i = 0u; i < len; i++) {
                u16 rl = rep_lit(c[4u + i]); u32 rv = rl >> 1u;
                if (rv == pv) {
                    p_idx = i; p_cnt++;
                    if (rl != p) otfs_ok = 0u;
                    continue;
                }
                g_ant[n_ant++] = rl;
                if (otfs_ok) {
                    if (get_bit(g_shk_mark, rv) || n_sm >= 64u) {
                        otfs_ok = 0u;
                    } else {
                        set_bit(g_shk_mark, rv); g_shk_seen[n_sm++] = (u16)rv;
                        if (g_level[rv] > 0u && get_bit(g_seen, rv) && g_val[rv] == (rl & 1u)) {
                            hit_seen++;
                        }
                    }
                }
            }
            for (i = 0u; i < n_sm; i++) clr_bit(g_shk_mark, g_shk_seen[i]);
            /* True OTFS: unique dup-free R, p_cnt==1 with rl==p, B subset of A => strengthen R by removing p! */
            if (otfs_ok && p_cnt == 1u && b_count > 0u && hit_seen == b_count && p_idx < len) {
                sat_add(&g_cnt.otfs_hit, 1u);
                if (len == 3u) {
                    add_bin(g_ant[0], g_ant[1], 0u, NULL);
                } else if (p_idx >= 2u) {
                    c[4u + p_idx] = c[4u + len - 1u];
                    c[0] = (u16)(len - 1u);
                } else {
                    u32 off_r = (r >> 2u) << 2u;
                    u16 old_l = rep_lit(c[4u + p_idx]);
                    u16 new_l = rep_lit(c[4u + len - 1u]);
                    u16 oth_l = rep_lit(c[4u + (p_idx ^ 1u)]);
                    if (old_l != new_l && new_l != oth_l && new_l != (oth_l ^ 1u)) {
                        watch_unlink(old_l, off_r, p_idx);
                        c[4u + p_idx] = new_l;
                        c[0] = (u16)(len - 1u);
                        watch_attach(new_l, off_r, p_idx);
                    }
                }
            }
        } else {
            n_ant = eq_reason_lits(pv, r, g_ant);
        }
    }
    if (truncated) {
        if (!g_cd_abort) for (i = 0u; i < n_seen; i++) clr_bit(g_seen, g_seen_list[i]);
        *out_bt_lvl = 0u; *out_lbd = 999u; return 0u;
    }
    if (!appc_mem_tick((u64)out_len * 16ULL + (u64)n_seen * 4ULL + (u64)n_lv * 4ULL + 32ULL)) { *out_bt_lvl = 0u; *out_lbd = 999u; return 0u; }
    for (i = 0u; i < out_len; i++) {
        u32 lv = g_level[g_tmp_cl[i] >> 1u];
        if (!get_bit(g_lvmark, lv)) { set_bit(g_lvmark, lv); g_tmp_lbd_lvs[n_lv++] = (u16)lv; }
    }
    if (out_len > 1u && out_len <= 96u) {
        u32 w = 1u;
        for (i = 1u; i < out_len; i++) if (!lit_redundant_iter(g_tmp_cl[i])) g_tmp_cl[w++] = g_tmp_cl[i];
        out_len = w;
    }
    for (i = 0u; i < n_seen; i++) clr_bit(g_seen, g_seen_list[i]);
    if (out_len >= 3u && out_len <= 96u) {
        out_len = shrink_clause_blocks(out_len);
    }
    for (i = 0u; i < n_lv; i++) clr_bit(g_lvmark, g_tmp_lbd_lvs[i]);
    u32 bt = 0u, lbd = 0u, max_i = 1u;
    for (i = 0u; i < out_len; i++) {
        u32 lv = g_level[g_tmp_cl[i] >> 1u];
        if (i >= 1u && lv > bt) { bt = lv; max_i = i; }
        if (!get_bit(g_lvmark, lv)) { set_bit(g_lvmark, lv); g_tmp_lbd_lvs[lbd++] = (u16)lv; }
    }
    for (i = 0u; i < lbd; i++) clr_bit(g_lvmark, g_tmp_lbd_lvs[i]);
    if (out_len >= 2u && max_i != 1u) { u16 t = g_tmp_cl[1]; g_tmp_cl[1] = g_tmp_cl[max_i]; g_tmp_cl[max_i] = t; }
    *out_bt_lvl = bt; *out_lbd = lbd;
    return out_len;
}

/* Merge equivalent literal u = target_lit, flatten g_rep[], merge g_ref_data?
 * Note: keep g_ref_data valid by marking dirty via BOTH old and new var (safe: when canonical var
 * changes in enqueue(), merge old var's eq/col bits into a flat list or simply re-scan ONLY
 * if merge happens while g_n_cl == 0!). For periodic in-processing merge, only merge units OR
 * copy dirty eqs across all refs (at most ~100 merges)! */
static u32 merge_equiv_flat(u32 u, u16 target_lit) {
    if (!appc_mem_tick((u64)NG_VARS * 6ULL + 16ULL)) return 0u;
    u16 ru = rep_lit((u16)(u << 1u)), rt = rep_lit(target_lit);
    if (ru == rt) return 1u;
    if (ru == (rt ^ 1u)) return 0u;
    if ((ru >> 1u) < (rt >> 1u)) { u16 tmp = ru; ru = rt; rt = tmp; }
    u32 vu = ru >> 1u, vr = rt >> 1u;
    u16 nrep = (u16)(rt ^ (ru & 1u));
    if (vr == 0u) {
        return enqueue((u16)((vu << 1u) | (nrep & 1u)), 0u);
    }
    g_rep[vu] = nrep;
    /* Flatten all refs pointing to vu in 1 linear pass! */
    u32 i;
    for (i = 1u; i < NG_VARS; i++) {
        if ((g_rep[i] >> 1u) == vu) {
            g_rep[i] = (u16)(nrep ^ (g_rep[i] & 1u));
            g_val[i] = (g_val[vr] == UNDEF) ? UNDEF : (u8)(g_val[vr] ^ (g_rep[i] & 1u));
        }
    }
    /* Splice vu's alias chain into vr's alias chain so mark_var_dirty(vr) triggers all of vu's refs! */
    u32 tail = vu;
    while (g_alias_next[tail] != NO_VAR) {
        tail = g_alias_next[tail];
    }
    g_alias_next[tail] = g_alias_next[vr];
    g_alias_next[vr] = (u16)vu;
    /* Mark ALL eqs touched by vu (and its aliases) dirty so propagator re-evaluates! */
    if (!g_phase2_cnf) mark_var_dirty(vu);
    g_equivs++;
    sat_add(&g_cnt.equiv_merge, 1u);
    return 1u;
}


/* Compact CaDiCaL-style vivification on up to budget learnt clauses (lbd<=6, len<=16).
 * Called strictly at decision level 0 so no learnt reasons sit on trail! */

static u32 luby_u32(u32 i) {
    u32 k;
    for (k = 1u; k < 31u; k++) {
        u32 p = (1u << k) - 1u;
        if (i == p) return 1u << (k - 1u);
        if (i < p) return luby_u32(i - ((1u << (k - 1u)) - 1u));
    }
    return 1u;
}
/* Compact zero-malloc ProbSAT/WalkSAT over learnt clause DB + lvl0 units (0 extra arena!).
 * Seeds g_tgt_ph with a minimum-broken assignment to mirror CaDiCaL --sat walk (31x in 4.39M). */
static void walk_phase(u32 max_flips) {
    if (g_n_cl < 64u) return;
    appc_memcpy_u8((u8 *)(g_walk_ph), (const u8 *)(g_tgt_ph), (u32)(BIT_BYTES));
    /* Force level-0 units into g_walk_ph */
    u32 i, flip;
    for (i = 0u; i < g_trail_top; i++) {
        u32 v = g_trail[i] >> 1u;
        if (g_level[v] == 0u) {
            if (g_val[v]) set_bit(g_walk_ph, v); else clr_bit(g_walk_ph, v);
        }
    }
    appc_memcpy_u8((u8 *)(g_walk_best), (const u8 *)(g_walk_ph), (u32)(BIT_BYTES));
    /* Sample up to 256 learnt clauses as quick broken-clause estimate + greedy flips (bounded ops!) */
    u32 best_brk = 0xffffffffu, n_chk = (g_n_cl < 1024u) ? g_n_cl : 1024u;
    u32 start_off = (u32)(rng_next() % g_n_cl);
    for (flip = 0u; flip < max_flips; flip++) {
        if (g_cd_abort) return;
        sat_add(&g_cnt.walk_step, 1u);
        u32 brk = 0u, pick_cl = NO_OFF, pick_seen = 0u;
        for (i = 0u; i < n_chk; i++) {
            if (!appc_mem_tick(8u)) return;
            u32 idx = (start_off + i) % g_n_cl;
            u32 off = rd_next16(g_cl_list[idx]); u16 *c = &g_arena[off];
            u32 len = c[0], j, sat = 0u;
            if (len < 3u) continue;
            if (!appc_mem_tick((u64)len * 5ULL)) return;
            for (j = 0u; j < len; j++) {
                u16 rl = rep_lit(c[4u + j]); u32 v = rl >> 1u;
                u8 bv = (v == 0u) ? 0u : get_bit(g_walk_ph, v);
                if ((bv ^ (rl & 1u)) == 1u) { sat = 1u; break; }
            }
            if (!sat) {
                u32 wt = (len <= 6u) ? 4u : 1u;
                brk += wt;
                pick_seen += wt;
                if ((rng_next() % pick_seen) < wt) pick_cl = off;
            }
        }
        if (brk < best_brk) {
            best_brk = brk;
            appc_memcpy_u8((u8 *)(g_walk_best), (const u8 *)(g_walk_ph), (u32)(BIT_BYTES));
            if (brk == 0u) break;
        }
        if (pick_cl == NO_OFF) break;
        u16 *pc = &g_arena[pick_cl]; u32 plen = pc[0];
        if (plen == 0u) break;
        /* Pick a non-lvl0 variable from the unsatisfied clause and flip it! */
        u32 tries, fv = 0u;
        for (tries = 0u; tries < 4u; tries++) {
            u16 rl = rep_lit(pc[4u + (u32)(rng_next() % plen)]);
            u32 v = rl >> 1u;
            if (v > 0u && g_val[v] == UNDEF) { fv = v; break; }
        }
        if (fv == 0u) continue;
        if (get_bit(g_walk_ph, fv)) clr_bit(g_walk_ph, fv); else set_bit(g_walk_ph, fv);
        if ((flip & 63u) == 63u) start_off = (u32)(rng_next() % g_n_cl);
    }
    if (best_brk < 0xffffffffu) {
        appc_memcpy_u8((u8 *)(g_tgt_ph), (const u8 *)(g_walk_best), (u32)(BIT_BYTES));
        appc_memcpy_u8((u8 *)(g_phase), (const u8 *)(g_walk_best), (u32)(BIT_BYTES));
        g_tgt_trail = 0u;
    }
}

static u32 vivify_slice(u32 budget) {
    u32 done = 0u, tried = 0u; u64 p0_cnt = g_cnt.prop_col;
    while (tried < g_n_cl && done < budget) {
        if (g_n_cl == 0u || g_cd_abort) break;
        if (!appc_mem_tick(16u)) return 0u;
        if (g_viv_cur >= g_n_cl) g_viv_cur = 0u;
        u32 idx = g_viv_cur++; tried++;
        u32 off = rd_next16(g_cl_list[idx]); u16 *c = &g_arena[off];
        u32 len = c[0], lbd = c[1] & 0xffu;
        if (len < 3u) continue;
        if (g_cnt.prop_col - p0_cnt > 20000000ULL) break;
        if (lbd > 6u || len < 3u || len > 16u) continue;
        done++;
        sat_add(&g_cnt.viv_step, 1u);
        u32 i, sat = 0u, n_copy = 0u;
        for (i = 0u; i < len; i++) {
            u16 l = rep_lit(c[4u + i]);
            u8 v = lit_val(l);
            if (v == 1u) { sat = 1u; break; }
            if (v == UNDEF) g_tmp_cl[n_copy++] = l;
        }
        if (sat) continue;
        if (n_copy == 0u) return 0u;
        if (n_copy == 1u) {
            if (!enqueue(g_tmp_cl[0], 0u) || !propagate()) return 0u;
            g_p0_units++; continue;
        }
        /* Assume ~g_tmp_cl[0], ~g_tmp_cl[1], ... sequentially */
        u32 cut = 0u;
        u16 implied = 0u;
        for (i = 0u; i < n_copy; i++) {
            u16 l = g_tmp_cl[i];
            u8 v = lit_val(l);
            if (v == 1u) { cut = i + 1u; implied = l; break; }
            if (v == 0u) continue;
            g_dec_lvl++;
            if (!enqueue((u16)(l ^ 1u), 0u) || !propagate()) {
                cut = i + 1u; break;
            }
        }
        backtrack(0u, 1u);
        if (cut > 0u && cut < n_copy) {
            /* Shortened clause: g_tmp_cl[0..cut-1] is valid! If unit_hit & cut==1 -> unit! */
            if (cut == 1u) {
                if (!enqueue(implied ? implied : g_tmp_cl[0], 0u) || !propagate()) return 0u;
                g_p0_units++;
            } else if (cut == 2u) {
                u64 eq_b = g_equivs;
                if (!add_bin(g_tmp_cl[0], g_tmp_cl[1], 0u, NULL)) return 0u;
                if (g_equivs > eq_b) {
                    if (!bin_gc(0u) || !relink_arena_watches()) return 0u;
                }
            } else {
                add_learnt(g_tmp_cl, cut, (cut < lbd) ? cut : lbd);
            }
        }
    }
    return 1u;
}

static u32 probe_and_equiv_slice(u32 max_v, u32 budget, u32 allow_equiv) {
    u32 cnt = 0u, tried = 0u; u64 eq0 = g_equivs;
    while (tried < max_v && cnt < budget) {
        if (g_cd_abort) return 0u;
        if (!appc_mem_tick(32u)) return 0u;
        u64 eq_iter = g_equivs;
        u32 v = g_probe_cur; g_probe_cur++;
        if (g_probe_cur >= max_v) g_probe_cur = 1u;
        tried++;
        if ((g_rep[v] >> 1u) != v || g_val[v] != UNDEF) continue;
        cnt++;
        sat_add(&g_cnt.probe_step, 1u);
        u32 base_top = g_trail_top;
        g_dec_lvl = 1u;
        u32 ok0 = enqueue((u16)((v << 1u) | 1u), 0u) && propagate();
        appc_memset_u8((u8 *)(g_p0_set), (u8)(0), (u32)(sizeof(g_p0_set)));
        u32 n_hbr0 = 0u;
        if (ok0) {
            if (!appc_mem_tick((u64)g_trail_top * 6ULL + 16ULL)) return 0u;
            u32 j;
            for (j = base_top; j < g_trail_top; j++) {
                u32 uv = g_trail[j] >> 1u; set_bit(g_p0_set, uv);
                if (g_val[uv]) set_bit(g_p0_val, uv); else clr_bit(g_p0_val, uv);
                /* HBR: (~v) => (uv = g_val[uv]) gives (v | uv_true_lit)! Cap perm binaries cleanly. */
                if (allow_equiv && uv != v && g_bin_top < 2500u && n_hbr0 < 24u) {
                    g_min_ant[n_hbr0++] = (u16)((uv << 1u) | (g_val[uv] ^ 1u));
                }
            }
        }
        backtrack(0u, 0u);
        if (ok0 && n_hbr0 > 0u) {
            u32 j, added = 0u;
            for (j = 0u; j < n_hbr0; j++) {
                if (!add_bin((u16)(v << 1u), g_min_ant[j], 1u, &added)) return 0u;
                g_cnt.hbr_bin += added;
            }
        }
        if (!ok0) {
            if (!enqueue((u16)(v << 1u), 0u) || !propagate()) return 0u;
            g_p0_units++; continue;
        }
        g_dec_lvl = 1u;
        u32 ok1 = enqueue((u16)(v << 1u), 0u) && propagate();
        u32 n_comm = 0u, n_eq = 0u;
        if (ok1) {
            if (!appc_mem_tick((u64)g_trail_top * 6ULL + 16ULL)) return 0u;
            u32 j;
            for (j = base_top; j < g_trail_top; j++) {
                u32 uv = g_trail[j] >> 1u;
                if (uv == v || !get_bit(g_p0_set, uv)) continue;
                u8 b0 = get_bit(g_p0_val, uv), b1 = g_val[uv];
                if (b0 == b1) {
                    if (n_comm < MAX_CL_LEN) g_tmp_cl[n_comm++] = (u16)((uv << 1u) | (b1 ^ 1u));
                } else if (allow_equiv && n_eq < MAX_CL_LEN) {
                    g_ant[n_eq++] = (u16)((uv << 1u) | b0);
                }
            }
        }
        u32 n_hbr1 = 0u;
        if (ok1 && allow_equiv && g_bin_top < 2500u) {
            u32 j;
            for (j = base_top; j < g_trail_top && n_hbr1 < 24u; j++) {
                u32 uv = g_trail[j] >> 1u;
                if (uv != v && !get_bit(g_p0_set, uv)) {
                    g_min_ant[n_hbr1++] = (u16)((uv << 1u) | (g_val[uv] ^ 1u));
                }
            }
        }
        backtrack(0u, 0u);
        if (ok1 && n_hbr1 > 0u) {
            u32 j, added = 0u;
            for (j = 0u; j < n_hbr1; j++) {
                if (!add_bin((u16)((v << 1u) | 1u), g_min_ant[j], 1u, &added)) return 0u;
                g_cnt.hbr_bin += added;
            }
        }
        if (!ok1) {
            if (!enqueue((u16)((v << 1u) | 1u), 0u) || !propagate()) return 0u;
            g_p0_units++; continue;
        }
        if (n_comm > 0u) {
            u32 j; for (j = 0u; j < n_comm; j++) if (!enqueue(g_tmp_cl[j], 0u)) return 0u;
            g_p0_units += n_comm;
        }
        if (n_eq > 0u) {
            u32 j;
            for (j = 0u; j < n_eq; j++) {
                if (!merge_equiv_flat(g_ant[j] >> 1u, (u16)((v << 1u) | (g_ant[j] & 1u)))) return 0u;
            }
        }
        if (g_equivs > eq_iter) {
            if (!bin_gc(0u) || !relink_arena_watches()) return 0u;
        }
        if ((n_comm > 0u || g_equivs > eq_iter) && !propagate()) return 0u;
    }
    if (g_equivs > eq0) {
        if (!bin_gc(0u) || !relink_arena_watches()) return 0u;
    }
    return 1u;
}

static u32 read_prim_word(u32 w) {
    u32 x = 0u, b;
    for (b = 0u; b < 32u; b++) x |= ((u32)lit_val(plit(w, b)) << b);
    return x;
}
static u32 verify_solution(u32 a4_7[4], u32 e8_11[4], u32 w12_17[6]) {
    if (!appc_mem_tick(4096u)) return 0u;
    u32 aL[14], eL[14]={0}, aR[14], eR[14]={0}, i, j;
    for (i = 0u; i < 4u; i++) { aL[i] = read_prim_word(W_LA(4u+i)); aR[i] = aL[i]; }
    for (i = 0u; i < 4u; i++) { eL[4u+i] = read_prim_word(W_LE(8u+i)); eR[4u+i] = eL[4u+i] + TR_DE[i]; }
    for (i = 0u; i < 4u; i++) {
        aL[4u+i] = eL[4u+i] - aL[i] + S0_u32(aL[3u+i]) + maj_u32(aL[3u+i],aL[2u+i],aL[1u+i]);
        aR[4u+i] = eR[4u+i] - aR[i] + S0_u32(aR[3u+i]) + maj_u32(aR[3u+i],aR[2u+i],aR[1u+i]);
        if ((aR[4u+i] - aL[4u+i]) != TR_DA[i]) return 0u;
    }
    if ((eL[5] ^ eR[5]) != 0x7f106040u) return 0u;
    for (j = 0u; j < 6u; j++) {
        u32 r = 12u + j;
        aL[r-4u] = read_prim_word(W_LA(r)); eL[r-4u] = read_prim_word(W_LE(r));
        u32 al = aL[r-4u], el = eL[r-4u], t1 = el - aL[r-8u];
        if ((t1 + S0_u32(aL[r-5u]) + maj_u32(aL[r-5u],aL[r-6u],aL[r-7u])) != al) return 0u;
        w12_17[j] = t1 - eL[r-8u] - S1_u32(eL[r-5u]) - ch_u32(eL[r-5u],eL[r-6u],eL[r-7u]) - K18[r];
        aR[r-4u] = (r == 13u) ? read_prim_word(W_RA13) : (al ^ TR_DXA[r-8u]);
        eR[r-4u] = (r == 13u) ? read_prim_word(W_RE13) : (el ^ TR_DXE[r-8u]);
        if (r != 13u && ((aR[r-4u]-al)!=TR_DA[r-8u] || (eR[r-4u]-el)!=TR_DE[r-8u])) return 0u;
        u32 t1r = eR[r-4u] - aR[r-8u];
        if ((t1r + S0_u32(aR[r-5u]) + maj_u32(aR[r-5u],aR[r-6u],aR[r-7u])) != aR[r-4u]) return 0u;
        u32 wr = t1r - eR[r-8u] - S1_u32(eR[r-5u]) - ch_u32(eR[r-5u],eR[r-6u],eR[r-7u]) - K18[r];
        if ((wr - w12_17[j]) != TR_DW6[j]) return 0u;
    }
    if (w12_17[4] != read_prim_word(W_G16)) return 0u;
    if ((0u - (s1_u32(w12_17[4] + 0xeeffe000u) - s1_u32(w12_17[4]))) != 0xebfbc9a8u) return 0u;
    if (w12_17[5] != read_prim_word(W_G17)) return 0u;
    u32 g17 = w12_17[5], el17 = eL[13], er17 = eR[13], a17 = aL[13];
    for (i = 0u; i < 8u; i++) {
        u32 off = OCT_PTS[i], wl = g17 + off, wr = wl ^ 0x80000000u;
        if ((s1_u32(wr)-s1_u32(wl)) != (0u-0xffdfd000u) || (s0_u32(wr)-s0_u32(wl)) != (0u-0xeeffe000u)) return 0u;
        u32 el = el17+off, er = er17+off, al = a17+off;
        if ((el^er)!=0x01084801u || (er-el)!=0xfef7c801u || (al>>31u)!=1u) return 0u;
        u32 dt1 = (eR[10]-eL[10])+(S1_u32(er)-S1_u32(el))+(ch_u32(er,eR[12],eR[11])-ch_u32(el,eL[12],eL[11]));
        u32 dt2 = maj_u32(al,aR[12],aR[11])-maj_u32(al,aL[12],aL[11]);
        if (dt1!=0x7fffffc0u || dt2!=0x40u) return 0u;
    }
    for (i = 0u; i < 4u; i++) { a4_7[i] = aL[i]; e8_11[i] = eL[4u+i]; }
    return 1u;
}

static void mark_all_dirty(void) {
    if (!appc_mem_tick(N_EQS)) return;
    u32 eq;
    for (eq = 0u; eq < N_EQS; eq++) g_eq_dcols[eq] = 0xffffffffu;
    g_dirty = (1ULL << N_EQS) - 1ULL;
}


/* Exact carry-DP deriving every forced bit of (x + d) == (x ^ dx) mod 2^32.
 * Returns 0 on contradiction at level 0, 1 on success. */
static u32 enqueue_add_xor_units(u32 w, u32 d, u32 dx) {
    if (!appc_mem_tick(512u)) return 0u;
    u8 fwd[33], bwd[33];
    u32 b, cin, x;
    fwd[0] = 1u;
    for (b = 0u; b < 32u; b++) {
        u32 db = (d >> b) & 1u, xb = (dx >> b) & 1u;
        u8 nf = 0u;
        for (cin = 0u; cin < 2u; cin++) {
            if (!((fwd[b] >> cin) & 1u)) continue;
            for (x = 0u; x < 2u; x++) {
                u32 sm = x + db + cin;
                if ((sm & 1u) == (x ^ xb)) nf |= (u8)(1u << (sm >> 1u));
            }
        }
        fwd[b + 1u] = nf;
    }
    bwd[32] = fwd[32];
    for (b = 32u; b > 0u; b--) {
        u32 bi = b - 1u, db = (d >> bi) & 1u, xb = (dx >> bi) & 1u;
        u8 nb = 0u; u32 xs = 0u;
        for (cin = 0u; cin < 2u; cin++) {
            if (!((fwd[bi] >> cin) & 1u)) continue;
            for (x = 0u; x < 2u; x++) {
                u32 sm = x + db + cin;
                if ((sm & 1u) == (x ^ xb) && ((bwd[b] >> (sm >> 1u)) & 1u)) {
                    nb |= (u8)(1u << cin);
                    xs |= (1u << x);
                }
            }
        }
        bwd[bi] = nb;
        if (xs == 1u) { if (!enqueue((u16)(plit(w, bi) ^ 1u), 0u)) return 0u; }
        else if (xs == 2u) { if (!enqueue(plit(w, bi), 0u)) return 0u; }
        else if (xs == 0u) return 0u;
    }
    return 1u;
}

static int solve_seed(u64 seed, u64 c_cap, u32 a4_7[4], u32 e8_11[4], u32 w12_17[6]) {
    u32 i;
    appc_memset_u8((u8 *)(g_val), (u8)(UNDEF), (u32)(sizeof(g_val)));
    appc_memset_u8((u8 *)(g_level), (u8)(0), (u32)(sizeof(g_level)));
    appc_memset_u8((u8 *)(g_reason), (u8)(0), (u32)(sizeof(g_reason)));
    appc_memset_u8((u8 *)(g_phase), (u8)(0), (u32)(sizeof(g_phase)));
    appc_memset_u8((u8 *)(g_best_ph), (u8)(0), (u32)(sizeof(g_best_ph)));
    appc_memset_u8((u8 *)(g_tgt_ph), (u8)(0), (u32)(sizeof(g_tgt_ph)));
    appc_memset_u8((u8 *)(g_walk_ph), (u8)(0), (u32)(sizeof(g_walk_ph)));
    appc_memset_u8((u8 *)(g_walk_best), (u8)(0), (u32)(sizeof(g_walk_best)));
    appc_memset_u8((u8 *)(g_seen), (u8)(0), (u32)(sizeof(g_seen)));
    appc_memset_u8((u8 *)(g_lvmark), (u8)(0), (u32)(sizeof(g_lvmark)));
    appc_memset_u8((u8 *)(g_r_seen), (u8)(0), (u32)(sizeof(g_r_seen)));
    appc_memset_u8((u8 *)(&g_cnt), (u8)(0), (u32)(sizeof(g_cnt)));
    if (!appc_mem_tick((u64)NG_VARS * 16ULL + 64ULL)) return 0;
    for (i = 0u; i < NG_VARS; i++) { g_rep[i] = (u16)(i << 1u); g_alias_next[i] = NO_VAR; g_hpos[i] = NO_VAR; }
    for (i = 0u; i < NG_VARS * 2u; i++) { g_watch_head[i] = NO_OFF16; g_bin_head[i] = NO_BIN; }
    g_n_cl = 0u; g_arena_top = 0u; g_bin_top = 0u; g_bin_perm_top = 0u; g_trail_top = 0u; g_qhead = 0u; g_dec_lvl = 0u;
    g_heap_sz = 0u; g_act_inc = 1024u; g_in_reason = 0u; g_r_len = 0u; g_phase2_cnf = 0u;
    g_rng = seed ^ 0x9e3779b97f4a7c15ULL; if (g_rng == 0ULL) g_rng = 1ULL;
    g_conflicts = 0ULL; g_decisions = 0ULL; g_propagations = 0ULL;
    g_equivs = 0ULL; g_p0_units = 0ULL; g_cl0_cnt = 0ULL;
    g_reduce_lim = 8000u; g_reduce_confl_lim = 2000u; g_reph_interval = 47000u; g_rephase_lim = 47000u; g_rephase_mode = 0u;
    g_probe_lim = 50000u; g_probe_cur = 1u; g_viv_lim = 50000u; g_viv_cur = 0u;
    g_walk_lim = 140000u; g_phase_switch_c = 90000u; g_luby_idx = 1u; g_luby_lim = 4096u;
    g_cur_seed = seed;
    { g_br_mode = (u32)(seed & 7u); } /* 8 balanced modes across 48 cores (6 each!) */
    g_best_trail = 0u; g_tgt_trail = 0u; g_ema_fast = 14u << 12u; g_ema_slow = 14u << 16u;
    g_last_restart_c = 0u; g_stable_mode = 1u; /* start in STABLE mode (95% stable like A_e9_1o_214.out!) */
    g_val[0] = 0u; g_level[0] = 0u; g_reason[0] = 0u;

    /* Public fixed bits of g17 from 8-point s0/s1 scan (chk_w8: 0x00200080 == 0x00200000) */
    if (!enqueue((u16)(plit(W_G17, 7u) ^ 1u), 0u)) return 20;
    if (!enqueue(plit(W_G17, 21u), 0u)) return 20;

    /* Exact 8-point algebraic units on e17 and a17 (0 advice, implied by OCT_PTS): */
    if (!enqueue((u16)(plit(W_LE(17), 0u) ^ 1u), 0u)) return 20;
    if (!enqueue((u16)(plit(W_LE(17), 10u) ^ 1u), 0u)) return 20;
    if (!enqueue((u16)(plit(W_LE(17), 11u) ^ 1u), 0u)) return 20;
    if (!enqueue(plit(W_LE(17), 14u), 0u)) return 20;
    if (!enqueue(plit(W_LE(17), 19u), 0u)) return 20;
    if (!enqueue(plit(W_LE(17), 24u), 0u)) return 20;
    if (!enqueue(plit(W_LA(17), 31u), 0u)) return 20;
    /* Exact 8-point dt1_17 unit: e17[27] == 0 (proved from o=0x08000400, 0x07e00400) */
    if (!enqueue((u16)(plit(W_LE(17), 27u) ^ 1u), 0u)) return 20;
    /* Exact 8-point disjoint-power maj17 equivalences on (a17, a16, a15) */
    if (!merge_equiv_flat(plit(W_LA(17),  6u) >> 1u, (u16)(plit(W_LA(16),  6u) ^ 1u))) return 20;
    if (!merge_equiv_flat(plit(W_LA(17),  9u) >> 1u, plit(W_LA(16),  9u))) return 20;
    if (!merge_equiv_flat(plit(W_LA(17), 17u) >> 1u, plit(W_LA(15), 17u))) return 20;
    if (!merge_equiv_flat(plit(W_LA(17), 18u) >> 1u, plit(W_LA(16), 18u))) return 20;
    if (!merge_equiv_flat(plit(W_LA(17), 20u) >> 1u, plit(W_LA(16), 20u))) return 20;
    if (!merge_equiv_flat(plit(W_LA(17), 25u) >> 1u, plit(W_LA(15), 25u))) return 20;
    if (!merge_equiv_flat(plit(W_LA(17), 26u) >> 1u, plit(W_LA(15), 26u))) return 20;
    if (!merge_equiv_flat(plit(W_LA(17), 29u) >> 1u, plit(W_LA(16), 29u))) return 20;

    /* Exact IFF units from (x + d) == (x ^ dx) mod 2^32 for r=12,14,15,16,17 (TR only!) */
    {
        static const u32 FX_R[9] = { 12u,12u,14u,14u,15u,15u,16u,16u,17u };
        static const u8  FX_E[9] = {  0u, 1u, 0u, 1u, 0u, 1u, 0u, 1u, 1u };
        for (i = 0u; i < 9u; i++) {
            u32 rr = FX_R[i], w = FX_E[i] ? W_LE(rr) : W_LA(rr);
            u32 d  = FX_E[i] ? TR_DE[rr - 8u] : TR_DA[rr - 8u];
            u32 dx = FX_E[i] ? TR_DXE[rr - 8u] : TR_DXA[rr - 8u];
            if (!enqueue_add_xor_units(w, d, dx)) return 20;
        }
    }

    /* Option-B public split on g17[15:0] (top cascade word from Option 2!) */
    if (g_k_bits > 0u) {
        for (i = 0u; i < g_k_bits && i < 32u; i++) {
            u32 b = (g_k_val >> i) & 1u;
            if (!enqueue((u16)(plit(W_G17, i) ^ (b ^ 1u)), 0u)) return 20;
        }
    }


    /* Exact 2-literal 8-point carry-guard clauses into permanent binary pool */
    if (!add_bin((u16)(plit(W_LE(17), 8u) ^ 1u), (u16)(plit(W_LE(17), 7u) ^ 1u), 1u, NULL)) return 20;
    if (!add_bin((u16)(plit(W_LA(17), 8u) ^ 1u), (u16)(plit(W_LA(17), 7u) ^ 1u), 1u, NULL)) return 20;
    if (!add_bin((u16)(plit(W_LA(17),28u) ^ 1u), (u16)(plit(W_LA(17),27u) ^ 1u), 1u, NULL)) return 20;
    if (!add_bin((u16)(plit(W_G17,28u) ^ 1u), (u16)(plit(W_G17,27u) ^ 1u), 1u, NULL)) return 20;
    mark_all_dirty();
    if (!propagate()) return 20;
    /* Fixed-point initial failed-literal probing + equiv + HBR over ALL NG_VARS (incl. carries!) */
    for (i = 0u; i < 2u; i++) {
        u32 t0 = g_trail_top; u64 e0 = g_equivs;
        if (!probe_and_equiv_slice(V_ADD0, V_ADD0, 1u)) return 20;
        if (i >= 1u && g_trail_top == t0 && g_equivs == e0) break;
    }
    g_probe_cur = 1u;
    for (i = 0u; i < 3u; i++) {
        u32 t0 = g_trail_top; u64 e0 = g_equivs;
        if (!probe_and_equiv_slice(NG_VARS, NG_VARS, 1u)) return 20;
        if (g_trail_top == t0 && g_equivs == e0) break;
    }


    for (i = 1u; i < NG_VARS; i++) {
        u32 base = (u32)(rng_next() & 1023u) + ((i < V_ADD0) ? 4096u : 0u);
        if (i < V_ADD0) {
            u32 w = (i - V_PRIM0) >> 5u;
            /* Bridge-round decision ordering (0 hardcoded values; matches task-1070 cliff!):
             *   mode 0: r=12,13 (a12,a13,e12,e13,ra13,re13) first!
             *   mode 1: r=16,17 (a16,a17,e16,e17,g17) first!
             *   mode 2: r=13 (a13,e13,ra13,re13) first!
             *   mode 3: r=12..13 + r=16..17 balanced! */
            if (g_br_mode == 0u && (w==8u||w==9u||w==18u||w==19u||w==26u||w==29u)) base += 16384u;
            else if (g_br_mode == 1u && (w==12u||w==13u||w==22u||w==23u||w==30u||w==31u)) base += 16384u;
            else if (g_br_mode == 2u && (w==10u||w==11u||w==12u||w==20u||w==21u||w==22u)) base += 16384u;
            /* bm==3: pure uniform VSIDS (#1 median in v15_sw!) */
            else if (g_br_mode == 4u && (w==9u||w==26u||w==30u)) base += 24576u;          /* a13+ra13+g17 laser */
            else if (g_br_mode == 5u && (w==9u||w==10u||w==21u||w==31u)) base += 20480u;  /* a13+a14+e15+g16 */
            else if (g_br_mode == 6u && (w==11u||w==21u)) base += 24576u;                 /* r15 (7.7s cliff!) */
            else if (g_br_mode == 7u && (w==9u||w==19u||w==26u||w==29u)) base += 24576u;  /* r13 (21.6s cliff!) */
        }
        g_act[i] = base;
        if (rng_next() & 1u) set_bit(g_phase, i);
        if ((g_rep[i] >> 1u) == i && g_val[i] == UNDEF) heap_push(i);
    }
    appc_memcpy_u8((u8 *)(g_tgt_ph), (const u8 *)(g_phase), (u32)(BIT_BYTES)); appc_memcpy_u8((u8 *)(g_best_ph), (const u8 *)(g_phase), (u32)(BIT_BYTES));

    u32 force_confl = 0u;
    for (;;) {
        if (g_cd_abort) return 0;
        if (force_confl || !propagate()) {
            if (g_cd_abort) return 0;
            force_confl = 0u; g_conflicts++;
            if (g_dec_lvl == 0u) return 20;
            u32 bt_lvl = 0u, lbd = 0u;
            u32 clen = analyze(&bt_lvl, &lbd);
            if (clen > 0u && clen <= MAX_CL_LEN) {
                u32 lbd_f = lbd << 12u, lbd_s = lbd << 16u;
                g_ema_fast = g_ema_fast - (g_ema_fast >> 5u) + (lbd_f >> 5u);
                g_ema_slow = g_ema_slow - (g_ema_slow >> 14u) + (lbd_s >> 14u);
                backtrack(bt_lvl, 1u);
            }
            if (clen == 0u || clen > MAX_CL_LEN) {
                g_cl0_cnt++;
                backtrack(0u, 1u);
                for (i = 0u; i < 16u; i++) {
                    u32 rv = (u32)(rng_next() % (V_ADD0 - 1u)) + 1u;
                    if (get_bit(g_phase, rv)) clr_bit(g_phase, rv); else set_bit(g_phase, rv);
                    if (get_bit(g_tgt_ph, rv)) clr_bit(g_tgt_ph, rv); else set_bit(g_tgt_ph, rv);
                }
                g_tgt_trail = 0u;
            } else if (clen == 1u) {
                if (!enqueue(g_tmp_cl[0], 0u)) return 20;
            } else {
                if (clen == 2u) {
                    u64 eq_b = g_equivs;
                    if (!add_bin(g_tmp_cl[0], g_tmp_cl[1], 0u, NULL)) return 20;
                    if (g_equivs > eq_b) {
                        if (!bin_gc(0u) || !relink_arena_watches()) return 20;
                    }
                    if (!enqueue(g_tmp_cl[0], make_bin_reason(rep_lit(g_tmp_cl[1])))) {
                        backtrack(0u, 1u); if (!enqueue(g_tmp_cl[0], 0u)) return 20;
                    }
                } else {
                    if (g_arena_top + cl_words(clen) > ARENA_SZ || g_n_cl >= MAX_CLS) {
                        if (!reduce_db(1u)) return 20;
                        g_reduce_lim = g_n_cl + 4000u; g_reduce_confl_lim = (u32)g_conflicts + 2000u;
                        if (g_arena_top + cl_words(clen) > ARENA_SZ || g_n_cl >= MAX_CLS) {
                            backtrack(0u, 1u); g_n_cl = 0u; g_arena_top = 0u;
                            for (i = 0u; i < NG_VARS * 2u; i++) g_watch_head[i] = NO_OFF16;
                            continue;
                        }
                    }
                    u32 off = add_learnt(g_tmp_cl, clen, lbd);
                    if (off != NO_OFF && !enqueue(g_tmp_cl[0], make_cl_reason(off))) {
                        backtrack(0u, 1u); if (!enqueue(g_tmp_cl[0], 0u)) return 20;
                    }
                }
            }
            decay_act();
            if ((g_conflicts & 0x1ffffULL) == 0ULL) {
            }
            if (!appc_d_chg(&g_cd_alu, g_cd_alu_lim, 1ULL) || g_cd_mem >= g_cd_mem_lim || g_conflicts >= c_cap) return 0;
            if ((g_n_cl >= g_reduce_lim || g_arena_top >= (ARENA_SZ * 88u) / 100u) && (u32)g_conflicts >= g_reduce_confl_lim) { if (!reduce_db(0u)) return 20; g_reduce_lim = g_n_cl + 4000u; g_reduce_confl_lim = (u32)g_conflicts + 2000u; }
            /* CaDiCaL-matched phase schedule: 95% stable (90k) / 5% focused (5k)! */
            if (g_conflicts >= g_phase_switch_c) {
                g_stable_mode ^= 1u;
                g_phase_switch_c += g_stable_mode ? 95000u : 5000u;
                if (g_stable_mode) {
                    g_luby_lim = (u32)g_conflicts + luby_u32(g_luby_idx++) * 1024u;
                }
            }
            /* Rephase every ~47k confs (best -> tgt -> walk/inv -> 0 -> 1 -> rand), updating BOTH g_phase & g_tgt_ph! */
            if (g_conflicts >= g_rephase_lim) {
                u32 mode = g_rephase_mode; g_rephase_mode = (g_rephase_mode + 1u) % 5u;
                if (mode == 0u) { appc_memcpy_u8((u8 *)(g_phase), (const u8 *)(g_best_ph), (u32)(BIT_BYTES)); appc_memcpy_u8((u8 *)(g_tgt_ph), (const u8 *)(g_best_ph), (u32)(BIT_BYTES)); }
                else if (mode == 1u) { for (i = 0u; i < BIT_BYTES; i++) g_phase[i] = (u8)~g_best_ph[i]; appc_memcpy_u8((u8 *)(g_tgt_ph), (const u8 *)(g_phase), (u32)(BIT_BYTES)); g_tgt_trail = 0u; }
                else if (mode == 2u) { appc_memset_u8((u8 *)(g_phase), (u8)(0), (u32)(BIT_BYTES)); appc_memset_u8((u8 *)(g_tgt_ph), (u8)(0), (u32)(BIT_BYTES)); g_tgt_trail = 0u; }
                else if (mode == 3u) { appc_memset_u8((u8 *)(g_phase), (u8)(0xff), (u32)(BIT_BYTES)); appc_memset_u8((u8 *)(g_tgt_ph), (u8)(0xff), (u32)(BIT_BYTES)); g_tgt_trail = 0u; }
                else { for (i = 1u; i < NG_VARS; i++) if (rng_next() & 1u) set_bit(g_phase, i); else clr_bit(g_phase, i); appc_memcpy_u8((u8 *)(g_tgt_ph), (const u8 *)(g_phase), (u32)(BIT_BYTES)); g_tgt_trail = 0u; }
                g_rephase_lim += g_reph_interval;
            }
            if (g_conflicts >= g_walk_lim) {
                backtrack(0u, 1u);
                walk_phase(1500u);
                g_walk_lim += 140000u;
                g_last_restart_c = (u32)g_conflicts;
                g_luby_lim = (u32)g_conflicts + luby_u32(g_luby_idx++) * 1024u;
            } else if (g_conflicts >= g_viv_lim) {
                backtrack(0u, 1u);
                if (!vivify_slice((g_arena_top < (ARENA_SZ * 80u) / 100u) ? 1024u : 256u)) return 20;
                g_viv_lim += 50000u;
                g_last_restart_c = (u32)g_conflicts;
            } else if (g_conflicts >= g_probe_lim) {
                backtrack(0u, 1u);
                if (!probe_and_equiv_slice(NG_VARS, 768u, 1u)) return 20;
                g_probe_lim += 50000u;
                g_last_restart_c = (u32)g_conflicts;
            } else if (g_stable_mode) {
                /* Stable mode: Luby reluctant restarts (~1k..8k confs, matching A_e9_1o_214 4308 interval!) */
                if ((u32)g_conflicts >= g_luby_lim) {
                    backtrack(0u, 1u); g_last_restart_c = (u32)g_conflicts;
                    u32 lv = luby_u32(g_luby_idx++); if (lv > 16u) lv = 16u;
                    g_luby_lim = (u32)g_conflicts + lv * 1024u;
                }
            } else {
                /* Focused mode: Glucose EMA restarts */
                if ((u32)g_conflicts - g_last_restart_c >= 96u &&
                    ((u64)g_ema_fast * 100ULL) > ((u64)(g_ema_slow >> 4u) * 120ULL)) {
                    backtrack(0u, 1u); g_last_restart_c = (u32)g_conflicts;
                }
            }
        } else {
            if (g_trail_top > g_best_trail) {
                g_best_trail = g_trail_top;
                appc_memcpy_u8((u8 *)(g_best_ph), (const u8 *)(g_phase), (u32)(BIT_BYTES));
            }
            if (g_trail_top > g_tgt_trail) {
                g_tgt_trail = g_trail_top;
                appc_memcpy_u8((u8 *)(g_tgt_ph), (const u8 *)(g_phase), (u32)(BIT_BYTES));
            }
            u16 dv = NO_VAR;
            if ((rng_next() & 127u) == 0u) {
                /* Focus random pick on primary state bits (992) 75% of the time */
                u32 lim = ((rng_next() & 3u) != 0u) ? (V_ADD0 - 1u) : (NG_VARS - 1u);
                u32 r = (u32)(rng_next() % lim) + 1u;
                u32 rv = rep_lit((u16)(r << 1u)) >> 1u;
                if (rv > 0u && g_val[rv] == UNDEF) dv = (u16)rv;
            }
            while (dv == NO_VAR) {
                u16 cand = heap_pop();
                if (cand == NO_VAR) break;
                if ((g_rep[cand] >> 1u) == cand && g_val[cand] == UNDEF) dv = cand;
            }
            if (dv == NO_VAR) {
                mark_all_dirty();
                if (!propagate()) { force_confl = 1u; continue; }
                if (!verify_solution(a4_7, e8_11, w12_17)) return 99;
                return 10;
            }
            g_dec_lvl++; g_decisions++;
            u8 ph = g_stable_mode ? get_bit(g_tgt_ph, dv) : get_bit(g_phase, dv);
            enqueue((u16)((dv << 1u) | (ph ^ 1u)), 0u);
        }
    }
}


/* ============================================================================
 * Phase 2a: Zero-literal pure-C99 r=9..13 dT1+dT2 + a6[31] + R26_M CDCL solver
 * Reuses Phase-1 g_val/g_arena/g_bin/g_watch_head buffers (0 B extra RAM!).
 * ============================================================================ */
typedef struct { u32 nv; u32 ok; } p2_cnf_t;

static inline u32 p2_newv(p2_cnf_t *c) {
    if (c->nv + 1u >= NG_VARS) { c->ok = 0u; return 1u; }
    return c->nv++;
}
static inline void p2_vec(p2_cnf_t *c, u32 v[32]) {
    for (u32 b = 0u; b < 32u; b++) v[b] = p2_newv(c);
}
static inline u16 p2_pos(u32 v) { return (u16)(v << 1u); }
static inline u16 p2_neg(u32 v) { return (u16)((v << 1u) | 1u); }
static inline u16 p2_inv(u16 l) { return (u16)(l ^ 1u); }

static void p2_cl(p2_cnf_t *c, const u16 *lits, u32 len) {
    if (!c->ok) return;
    if (len == 0u) { c->ok = 0u; return; }
    if (len == 1u) { if (!enqueue(lits[0], 0u)) c->ok = 0u; return; }
    if (len == 2u) { if (!add_bin(lits[0], lits[1], 1u, NULL)) c->ok = 0u; return; }
    if (add_learnt(lits, len, 2u) == NO_OFF) c->ok = 0u;
}
static void p2_c2(p2_cnf_t *c, u16 a, u16 b) { u16 ls[2] = {a, b}; p2_cl(c, ls, 2u); }
static void p2_c3(p2_cnf_t *c, u16 a, u16 b, u16 d) { u16 ls[3] = {a, b, d}; p2_cl(c, ls, 3u); }
static void p2_xor2(p2_cnf_t *c, u16 a, u16 b, u16 z) {
    p2_c3(c, p2_inv(a), p2_inv(b), p2_inv(z));
    p2_c3(c, p2_inv(a), b, z);
    p2_c3(c, a, p2_inv(b), z);
    p2_c3(c, a, b, p2_inv(z));
}
static u16 p2_xor2_new(p2_cnf_t *c, u16 a, u16 b) {
    u16 z = p2_pos(p2_newv(c)); p2_xor2(c, a, b, z); return z;
}
static u16 p2_xor3(p2_cnf_t *c, u16 a, u16 b, u16 d) {
    return p2_xor2_new(c, p2_xor2_new(c, a, b), d);
}
static u16 p2_maj(p2_cnf_t *c, u16 a, u16 b, u16 d) {
    u16 m = p2_pos(p2_newv(c));
    p2_c3(c, p2_inv(a), p2_inv(b), m);
    p2_c3(c, p2_inv(a), p2_inv(d), m);
    p2_c3(c, p2_inv(b), p2_inv(d), m);
    p2_c3(c, a, b, p2_inv(m));
    p2_c3(c, a, d, p2_inv(m));
    p2_c3(c, b, d, p2_inv(m));
    return m;
}
static u16 p2_and(p2_cnf_t *c, u16 a, u16 b) {
    u16 z = p2_pos(p2_newv(c));
    p2_c3(c, p2_inv(a), p2_inv(b), z);
    p2_c2(c, a, p2_inv(z));
    p2_c2(c, b, p2_inv(z));
    return z;
}
static u16 p2_or(p2_cnf_t *c, u16 a, u16 b) {
    u16 z = p2_pos(p2_newv(c));
    p2_c3(c, a, b, p2_inv(z));
    p2_c2(c, p2_inv(a), z);
    p2_c2(c, p2_inv(b), z);
    return z;
}
static u16 p2_ch(p2_cnf_t *c, u16 e, u16 f, u16 g) {
    u16 z = p2_pos(p2_newv(c));
    p2_c3(c, p2_inv(e), p2_inv(f), z);
    p2_c3(c, p2_inv(e), f, p2_inv(z));
    p2_c3(c, e, p2_inv(g), z);
    p2_c3(c, e, g, p2_inv(z));
    p2_c3(c, p2_inv(f), p2_inv(g), z);
    p2_c3(c, f, g, p2_inv(z));
    return z;
}
static void p2_fix(p2_cnf_t *c, const u32 v[32], u32 val) {
    for (u32 b = 0u; b < 32u; b++) {
        u16 l = ((val >> b) & 1u) ? p2_pos(v[b]) : p2_neg(v[b]);
        p2_cl(c, &l, 1u);
    }
}
static void p2_add_const(p2_cnf_t *c, const u32 a[32], u32 C, const u32 s[32]) {
    u16 cy = 0u;
    u32 has_c = 0u;
    for (u32 b = 0u; b < 32u; b++) {
        u16 ab = p2_pos(a[b]), sb = p2_pos(s[b]);
        u32 cb = (C >> b) & 1u;
        if (!has_c) {
            if (!cb) { p2_c2(c, p2_inv(ab), sb); p2_c2(c, ab, p2_inv(sb)); }
            else { p2_c2(c, ab, sb); p2_c2(c, p2_inv(ab), p2_inv(sb)); cy = ab; has_c = 1u; }
        } else {
            if (!cb) { p2_xor2(c, ab, cy, sb); cy = p2_and(c, ab, cy); }
            else {
                p2_c3(c, ab, cy, sb); p2_c3(c, ab, p2_inv(cy), p2_inv(sb));
                p2_c3(c, p2_inv(ab), cy, p2_inv(sb)); p2_c3(c, p2_inv(ab), p2_inv(cy), sb);
                cy = p2_or(c, ab, cy);
            }
        }
    }
}
static void p2_S1(p2_cnf_t *c, const u32 e[32], u16 out[32]) {
    for (u32 b = 0u; b < 32u; b++)
        out[b] = p2_xor3(c, p2_pos(e[(b + 6u) & 31u]), p2_pos(e[(b + 11u) & 31u]), p2_pos(e[(b + 25u) & 31u]));
}
/* Exact modular sum/diff: sum(lp) - sum(ln) == C mod 2^32.
 * Since ~x = (2^32-1)-x == -1-x mod 2^32, sum(lp)+sum(~ln) == C - nn mod 2^32! */
static void p2_eq_sum_diff(p2_cnf_t *c, const u16 *const *lp, u32 np, const u16 *const *ln, u32 nn, u32 C) {
    if (!appc_mem_tick(4096u)) { c->ok = 0u; return; }
    u16 cols[32][24];
    u32 cnt[32];
    u32 b, i;
    u32 target = C - nn;
    for (b = 0u; b < 32u; b++) {
        u32 n = 0u;
        for (i = 0u; i < np; i++) cols[b][n++] = lp[i][b];
        for (i = 0u; i < nn; i++) cols[b][n++] = p2_inv(ln[i][b]);
        cnt[b] = n;
    }
    for (b = 0u; b < 32u; b++) {
        u32 tb = (target >> b) & 1u;
        while (cnt[b] >= 3u) {
            u16 x = cols[b][--cnt[b]], y = cols[b][--cnt[b]], z = cols[b][--cnt[b]];
            u16 sm = p2_xor3(c, x, y, z);
            u16 co = p2_maj(c, x, y, z);
            cols[b][cnt[b]++] = sm;
            if (b + 1u < 32u) cols[b + 1u][cnt[b + 1u]++] = co;
        }
        if (cnt[b] == 2u) {
            u16 x = cols[b][0], y = cols[b][1];
            u16 sm = p2_xor2_new(c, x, y);
            u16 co = p2_and(c, x, y);
            cols[b][0] = sm; cnt[b] = 1u;
            if (b + 1u < 32u) cols[b + 1u][cnt[b + 1u]++] = co;
        }
        if (cnt[b] == 1u) {
            u16 l = tb ? cols[b][0] : p2_inv(cols[b][0]);
            p2_cl(c, &l, 1u);
        } else if (tb) {
            c->ok = 0u;
        }
    }
}
static inline void p2_v2l(const u32 v[32], u16 out[32]) {
    for (u32 b = 0u; b < 32u; b++) out[b] = p2_pos(v[b]);
}
static u32 p2_rd(const u32 v[32]) {
    u32 x = 0u;
    for (u32 b = 0u; b < 32u; b++) if (lit_val(p2_pos(v[b])) == 1u) x |= (1u << b);
    return x;
}

static void p2_reset_state(void) {
    u32 i;
    if (!appc_mem_tick((u64)NG_VARS * 10ULL + 64ULL)) return;
    appc_memset_u8(g_val, UNDEF, (u32)sizeof(g_val));
    appc_memset_u8((u8 *)g_level, 0u, (u32)sizeof(g_level));
    appc_memset_u8((u8 *)g_reason, 0u, (u32)sizeof(g_reason));
    appc_memset_u8(g_phase, 0u, (u32)sizeof(g_phase));
    appc_memset_u8(g_seen, 0u, (u32)sizeof(g_seen));
    appc_memset_u8(g_lvmark, 0u, (u32)sizeof(g_lvmark));
    for (i = 0u; i < NG_VARS; i++) { g_rep[i] = (u16)(i << 1u); g_alias_next[i] = NO_VAR; g_hpos[i] = NO_VAR; }
    for (i = 0u; i < NG_VARS * 2u; i++) { g_watch_head[i] = NO_OFF16; g_bin_head[i] = NO_BIN; }
    g_n_cl = 0u; g_arena_top = 0u; g_bin_top = 0u; g_bin_perm_top = 0u;
    g_trail_top = 0u; g_qhead = 0u; g_dec_lvl = 0u; g_heap_sz = 0u;
    g_act_inc = 1024u; g_in_reason = 0u; g_r_len = 0u; g_dirty = 0ULL;
    g_val[0] = 0u; g_phase2_cnf = 1u;
}

u1 r39_appc_repair_r8_11(const appc_trail_t *tr,
                         u32 a7, const u32 a8_11[4], u32 e11, const u32 e12_14[3], u32 w15,
                         u32 dw11, u32 r26_m, u32 r26_v,
                         u64 cd_mem_lim, u64 cd_alu_lim,
                         u32 out_a4_6[3], u32 out_e8_10[3], u32 out_w12_14[3]) {
    u32 i, b;
    u32 a8 = a8_11[0], a9 = a8_11[1], a10 = a8_11[2];
    u32 e12 = e12_14[0], e13 = e12_14[1], e14 = e12_14[2];
    u32 e11R = e11 + tr->dE[3], e12R = e12 + tr->dE[4];
    (void)w15;
    g_cd_mem_lim = cd_mem_lim; g_cd_alu_lim = cd_alu_lim;
    if (g_cd_abort || g_cd_mem >= cd_mem_lim || g_cd_alu >= cd_alu_lim) { g_cd_abort = 1u; return 0u; }
    if (!appc_mem_tick(8192u)) return 0u;
    p2_reset_state();
    p2_cnf_t c = { 1u, 1u };
    u32 e8[32], e9[32], e10[32], e8R[32], e9R[32], e10R[32];
    u32 e7[32], e6[32], w11[32], a6[32], a5[32], a4[32];
    u32 c11v[32], c11Rv[32], c12v[32], c12Rv[32], a7v[32], a8v[32];
    p2_vec(&c, e8); p2_vec(&c, e9); p2_vec(&c, e10);
    p2_vec(&c, e8R); p2_vec(&c, e9R); p2_vec(&c, e10R);
    p2_vec(&c, e7); p2_vec(&c, e6); p2_vec(&c, w11);
    p2_vec(&c, a6); p2_vec(&c, a5); p2_vec(&c, a4);
    p2_vec(&c, c11v); p2_vec(&c, c11Rv); p2_vec(&c, c12v); p2_vec(&c, c12Rv);
    p2_vec(&c, a7v); p2_vec(&c, a8v);
    p2_add_const(&c, e8, tr->dE[0], e8R);
    p2_add_const(&c, e9, tr->dE[1], e9R);
    p2_add_const(&c, e10, tr->dE[2], e10R);
    p2_fix(&c, c11v, e11); p2_fix(&c, c11Rv, e11R);
    p2_fix(&c, c12v, e12); p2_fix(&c, c12Rv, e12R);
    p2_fix(&c, a7v, a7); p2_fix(&c, a8v, a8);

    u16 s1_e8[32], s1_e8R[32], s1_e9[32], s1_e9R[32], s1_e10[32], s1_e10R[32];
    u16 ch10L[32], ch10R[32], ch11L[32], ch11R[32];
    u16 ch12L[32], ch12R[32], ch13L[32], ch13R[32], m9L[32], m8L[32];
    u16 l_e7[32], l_w11[32], l_e9[32], l_a5[32], l_e8[32], l_a4[32], r9_dch[32];
    p2_v2l(e7, l_e7); p2_v2l(w11, l_w11); p2_v2l(e9, l_e9);
    p2_v2l(a5, l_a5); p2_v2l(e8, l_e8); p2_v2l(a4, l_a4);
    p2_S1(&c, e8, s1_e8); p2_S1(&c, e8R, s1_e8R);
    p2_S1(&c, e9, s1_e9); p2_S1(&c, e9R, s1_e9R);
    p2_S1(&c, e10, s1_e10); p2_S1(&c, e10R, s1_e10R);
    /* Exact r=9 dch in {0, 0x80000000}: low 31 bits forced to 0, bit 31 free! */
    for (b = 0u; b < 31u; b++) { u32 zv = p2_newv(&c); u16 zl = p2_neg(zv); p2_cl(&c, &zl, 1u); r9_dch[b] = p2_pos(zv); }
    r9_dch[31] = p2_pos(p2_newv(&c));
    for (b = 0u; b < 32u; b++) {
        ch10L[b] = p2_ch(&c, p2_pos(e9[b]),    p2_pos(e8[b]),    p2_pos(e7[b]));
        ch10R[b] = p2_ch(&c, p2_pos(e9R[b]),   p2_pos(e8R[b]),   p2_pos(e7[b]));
        ch11L[b] = p2_ch(&c, p2_pos(e10[b]),   p2_pos(e9[b]),    p2_pos(e8[b]));
        ch11R[b] = p2_ch(&c, p2_pos(e10R[b]),  p2_pos(e9R[b]),   p2_pos(e8R[b]));
        ch12L[b] = p2_ch(&c, p2_pos(c11v[b]),  p2_pos(e10[b]),   p2_pos(e9[b]));
        ch12R[b] = p2_ch(&c, p2_pos(c11Rv[b]), p2_pos(e10R[b]),  p2_pos(e9R[b]));
        ch13L[b] = p2_ch(&c, p2_pos(c12v[b]),  p2_pos(c11v[b]),  p2_pos(e10[b]));
        ch13R[b] = p2_ch(&c, p2_pos(c12Rv[b]), p2_pos(c11Rv[b]), p2_pos(e10R[b]));
        m9L[b]   = p2_maj(&c, p2_pos(a8v[b]),  p2_pos(a7v[b]),   p2_pos(a6[b]));
        m8L[b]   = p2_maj(&c, p2_pos(a7v[b]),  p2_pos(a6[b]),    p2_pos(a5[b]));
    }
    /* Exact r=9..13 equations matching appc_chk_r8_19_full Checks 14, 15, 16, 3, 4! */
    { const u16 *lp[2]={s1_e8R,r9_dch}, *ln[1]={s1_e8};       p2_eq_sum_diff(&c,lp,2u,ln,1u,tr->dE[1]-tr->dw9); }
    { const u16 *lp[2]={s1_e9R,ch10R},  *ln[2]={s1_e9,ch10L}; p2_eq_sum_diff(&c,lp,2u,ln,2u,tr->dE[2]-tr->dw10); }
    { const u16 *lp[2]={s1_e10R,ch11R}, *ln[2]={s1_e10,ch11L};p2_eq_sum_diff(&c,lp,2u,ln,2u,tr->dE[3]-dw11); }
    { const u16 *lp[1]={ch12R},         *ln[1]={ch12L};       p2_eq_sum_diff(&c,lp,1u,ln,1u,tr->dE[4]-tr->dw12-(S1_u32(e11R)-S1_u32(e11))); }
    { const u16 *lp[1]={ch13R},         *ln[1]={ch13L};       p2_eq_sum_diff(&c,lp,1u,ln,1u,tr->dE[5]-tr->dA[1]-tr->dE[1]-(S1_u32(e12R)-S1_u32(e12))); }
    /* Also enforce e9R^e9 popcnt <= 16? Checked on solution + retry if > 16. */
    p2_add_const(&c, e10, S0_u32(a9) + maj_u32(a9, a8, a7) - a10, a6);
    { u16 msb = p2_pos(a6[31]); p2_cl(&c, &msb, 1u); }
    { const u16 *lp[4]={l_e7,l_w11,s1_e10,ch11L}; p2_eq_sum_diff(&c,lp,4u,NULL,0u,e11-a7-K18[11]); }
    for (b = 0u; b < 32u; b++) {
        if ((r26_m >> b) & 1u) {
            u16 l = ((r26_v >> b) & 1u) ? p2_pos(w11[b]) : p2_neg(w11[b]);
            p2_cl(&c, &l, 1u);
        }
    }
    p2_c2(&c, p2_neg(e7[31]), p2_pos(e6[31]));
    p2_c2(&c, p2_pos(e7[31]), p2_neg(e6[31]));
    { const u16 *lp[2]={l_e9,m9L}, *ln[1]={l_a5}; p2_eq_sum_diff(&c,lp,2u,ln,1u,a9-S0_u32(a8)); }
    { const u16 *lp[2]={l_e8,m8L}, *ln[1]={l_a4}; p2_eq_sum_diff(&c,lp,2u,ln,1u,a8-S0_u32(a7)); }
    if (!c.ok) return 0u;
    if (!bin_gc(0u) || !relink_arena_watches() || !propagate()) return 0u;

    g_rng = 0x51a7c3d9e2b4f601ULL ^ (u64)e12;
    g_conflicts = 0ULL; g_decisions = 0ULL; g_propagations = 0ULL;
    for (i = 1u; i < c.nv; i++) {
        if (!appc_mem_tick(8u)) return 0u;
        g_act[i] = (u32)(rng_next() & 1023u) + ((i <= 192u) ? 4096u : 0u);
        if (rng_next() & 1u) set_bit(g_phase, i);
        if (g_val[i] == UNDEF) heap_push(i);
    }
    u32 conf_cap = 200000u, force_c = 0u;
    for (;;) {
        if (g_cd_abort) return 0u;
        if (force_c || !propagate()) {
            if (g_cd_abort) return 0u;
            force_c = 0u;
            if (!appc_d_chg(&g_cd_alu, g_cd_alu_lim, 1ULL) || g_cd_mem >= g_cd_mem_lim || g_conflicts++ >= conf_cap || g_dec_lvl == 0u) return 0u;
            u32 bt = 0u, lbd = 0u;
            u32 clen = analyze(&bt, &lbd);
            if (clen == 0u || clen > MAX_CL_LEN) return 0u;
            backtrack(bt, 1u);
            if (clen == 1u) { if (!enqueue(g_tmp_cl[0], 0u)) return 0u; }
            else if (clen == 2u) {
                if (!add_bin(g_tmp_cl[0], g_tmp_cl[1], 0u, NULL)) return 0u;
                if (!enqueue(g_tmp_cl[0], make_bin_reason(rep_lit(g_tmp_cl[1])))) {
                    backtrack(0u, 1u); if (!enqueue(g_tmp_cl[0], 0u)) return 0u;
                }
            } else {
                if (g_arena_top + cl_words(clen) > ARENA_SZ || g_n_cl >= MAX_CLS) {
                    if (!reduce_db(1u)) return 0u;
                }
                u32 off = add_learnt(g_tmp_cl, clen, lbd);
                if (off != NO_OFF && !enqueue(g_tmp_cl[0], make_cl_reason(off))) {
                    backtrack(0u, 1u); if (!enqueue(g_tmp_cl[0], 0u)) return 0u;
                }
            }
            decay_act();
        } else {
            u16 dv = NO_VAR;
            while (dv == NO_VAR) {
                u16 cand = heap_pop();
                if (cand == NO_VAR) break;
                if (cand < c.nv && g_rep[cand] == (u16)(cand << 1u) && g_val[cand] == UNDEF) dv = cand;
            }
            if (dv == NO_VAR) {
                if (!propagate()) { force_c = 1u; continue; }
                u32 A4 = p2_rd(a4), A5 = p2_rd(a5), A6 = p2_rd(a6);
                u32 E8 = p2_rd(e8), E9 = p2_rd(e9), E10 = p2_rd(e10);
                /* Check e9R^e9 popcnt <= 16 (Check 15 bound) */
                u32 e9m = (E9 + tr->dE[1]) ^ E9, nb = 0u;
                for (b = 0u; b < 32u; b++) if ((e9m >> b) & 1u) nb++;
                if (nb > 16u) { force_c = 1u; continue; }
                out_a4_6[0] = A4; out_a4_6[1] = A5; out_a4_6[2] = A6;
                out_e8_10[0] = E8; out_e8_10[1] = E9; out_e8_10[2] = E10;
                out_w12_14[0] = e12 - a8 - E8 - S1_u32(e11) - ch_u32(e11, E10, E9) - K18[12];
                out_w12_14[1] = e13 - a9 - E9 - S1_u32(e12) - ch_u32(e12, e11, E10) - K18[13];
                out_w12_14[2] = e14 - a10 - E10 - S1_u32(e13) - ch_u32(e13, e12, e11) - K18[14];
                return 1u;
            }
            g_dec_lvl++; g_decisions++;
            u8 ph = get_bit(g_phase, dv);
            enqueue((u16)((dv << 1u) | (ph ^ 1u)), 0u);
        }
    }
}

/* ============================================================================
 * Phase 2c: Strict 16-check unconditional verifier (r=8..19 + r=9..11 T1!)
 * ============================================================================ */
static inline void appc_step_r(u32 st[8], u32 w, u32 k) {
    u32 t1 = st[7] + S1_u32(st[4]) + ch_u32(st[4], st[5], st[6]) + k + w;
    u32 t2 = S0_u32(st[0]) + maj_u32(st[0], st[1], st[2]);
    st[7] = st[6]; st[6] = st[5]; st[5] = st[4]; st[4] = st[3] + t1;
    st[3] = st[2]; st[2] = st[1]; st[1] = st[0]; st[0] = t1 + t2;
}

static inline u1 appc_chk_r8_19_full(const appc_trail_t *tr, const appc_spine_t *sp, u32 *out_fail) {
    if (tr->dw8 != 0x80000000u || tr->dw10 != 0x80000000u ||
        (tr->dw9 + 0x11002000u) != 0u || (tr->dw12 + 0x00203000u) != 0u) {
        if (out_fail) *out_fail = 8u;
        return 0u;
    }
    u32 aL[8], i;
    for (i = 0u; i < 4u; i++) aL[i] = sp->a4_7[i];
    for (i = 0u; i < 4u; i++) {
        u32 ar = sp->e8_11[i] - aL[i] + S0_u32(aL[i + 3u]) + maj_u32(aL[i + 3u], aL[i + 2u], aL[i + 1u]);
        aL[i + 4u] = ar;
        u32 aR = ar + tr->dA[i], eR = sp->e8_11[i] + tr->dE[i], dR = aL[i];
        u32 p1 = aL[i + 3u] + ((i >= 1u) ? tr->dA[i - 1u] : 0u);
        u32 p2 = aL[i + 2u] + ((i >= 2u) ? tr->dA[i - 2u] : 0u);
        u32 p3 = aL[i + 1u] + ((i >= 3u) ? tr->dA[i - 3u] : 0u);
        if ((eR - dR + S0_u32(p1) + maj_u32(p1, p2, p3)) != aR) {
            if (out_fail) *out_fail = 1u;
            return 0u;
        }
    }
    /* Check 2: DW11 */
    if (sp->dw11 != (0u - (s1_u32(sp->g16 + tr->dw9) - s1_u32(sp->g16)))) {
        if (out_fail) *out_fail = 2u;
        return 0u;
    }
    /* Check 14: r=9 dT1 (dch in {0, 0x80000000}) and a6[31] r=9 dT2 */
    u32 e8 = sp->e8_11[0], e9 = sp->e8_11[1], e10 = sp->e8_11[2];
    u32 e8R = e8 + tr->dE[0], e9R = e9 + tr->dE[1], e10R = e10 + tr->dE[2];
    u32 r9_dch = tr->dE[1] - tr->dw9 - (S1_u32(e8R) - S1_u32(e8));
    u32 a8R = aL[4] + tr->dA[0];
    u32 r9_dt2 = (S0_u32(a8R) - S0_u32(aL[4])) + (maj_u32(a8R, aL[3], aL[2]) - maj_u32(aL[4], aL[3], aL[2]));
    if ((r9_dch != 0u && r9_dch != 0x80000000u) || r9_dt2 != (tr->dA[1] - tr->dE[1])) {
        if (out_fail) *out_fail = 14u;
        return 0u;
    }
    /* Check 15: r=10 dT1 (exists e7 on E7M = e9R ^ e9) */
    {
        u32 e7m = e9R ^ e9;
        u32 req10 = tr->dE[2] - tr->dw10 - (S1_u32(e9R) - S1_u32(e9));
        u32 bpos[32], nb = 0u, found10 = 0u;
        for (i = 0u; i < 32u; i++) if ((e7m >> i) & 1u) bpos[nb++] = i;
        if (nb <= 16u) {
            u32 tot = 1u << nb, m;
            for (m = 0u; m < tot; m++) {
                u32 e7 = 0u, j;
                for (j = 0u; j < nb; j++) if ((m >> j) & 1u) e7 |= (1u << bpos[j]);
                if ((ch_u32(e9R, e8R, e7) - ch_u32(e9, e8, e7)) == req10) { found10 = 1u; break; }
            }
        }
        if (!found10) { if (out_fail) *out_fail = 15u; return 0u; }
    }
    /* Check 16: r=11 dT1 */
    {
        u32 lhs11 = (S1_u32(e10R) - S1_u32(e10)) + (ch_u32(e10R, e9R, e8R) - ch_u32(e10, e9, e8)) + sp->dw11;
        if (lhs11 != tr->dE[3]) { if (out_fail) *out_fail = 16u; return 0u; }
    }
    /* Checks 3..7: r=12..17 forward L/R simulation */
    u32 L[8] = { aL[7], aL[6], aL[5], aL[4], sp->e8_11[3], sp->e8_11[2], sp->e8_11[1], sp->e8_11[0] };
    u32 R[8] = {
        aL[7] + tr->dA[3], aL[6] + tr->dA[2], aL[5] + tr->dA[1], aL[4] + tr->dA[0],
        sp->e8_11[3] + tr->dE[3], sp->e8_11[2] + tr->dE[2],
        sp->e8_11[1] + tr->dE[1], sp->e8_11[0] + tr->dE[0]
    };
    u32 wL[6] = { sp->w12_15[0], sp->w12_15[1], sp->w12_15[2], sp->w12_15[3], sp->g16, sp->g17 };
    u32 dW[6] = { tr->dw12, 0u, 0u, 0u, tr->dw9, tr->dw10 };
    for (i = 0u; i < 6u; i++) {
        appc_step_r(L, wL[i], K18[12u + i]);
        appc_step_r(R, wL[i] + dW[i], K18[12u + i]);
        if ((R[0] - L[0]) != tr->dA[4u + i] || (R[4] - L[4]) != tr->dE[4u + i]) {
            u32 fc = 3u;
            if (i == 2u) fc = 4u;
            else if (i == 3u) fc = 5u;
            else if (i == 4u) fc = 6u;
            else if (i == 5u) fc = 7u;
            if (out_fail) *out_fail = fc;
            return 0u;
        }
        if (i == 2u && (sp->el14 != L[4] || sp->er14 != R[4])) { if (out_fail) *out_fail = 4u; return 0u; }
        if (i == 3u && (sp->al15 != L[0] || sp->ar15 != R[0] || sp->el15 != L[4] || sp->er15 != R[4])) { if (out_fail) *out_fail = 5u; return 0u; }
        if (i == 4u && (sp->al16 != L[0] || sp->ar16 != R[0] || sp->el16 != L[4] || sp->er16 != R[4])) { if (out_fail) *out_fail = 6u; return 0u; }
        if (i == 5u) {
            if (sp->a17 != L[0] || sp->el17 != L[4] || sp->er17 != R[4] ||
                sp->dx17 != (L[4] ^ R[4]) || sp->de17 != (R[4] - L[4])) {
                if (out_fail) *out_fail = 7u;
                return 0u;
            }
        }
    }
    return 1u;
}

static inline u1 appc_fill_spine(const appc_trail_t *tr, const u32 w[14], appc_spine_t *sp) {
    u32 i, aL[8];
    for (i = 0u; i < 4u; i++) { sp->a4_7[i] = w[i]; sp->e8_11[i] = w[4u + i]; sp->w12_15[i] = w[8u + i]; }
    sp->g16 = w[12]; sp->g17 = w[13];
    sp->dw11 = 0u - (s1_u32(sp->g16 + tr->dw9) - s1_u32(sp->g16));
    for (i = 0u; i < 4u; i++) aL[i] = sp->a4_7[i];
    for (i = 0u; i < 4u; i++) aL[i + 4u] = sp->e8_11[i] - aL[i] + S0_u32(aL[i + 3u]) + maj_u32(aL[i + 3u], aL[i + 2u], aL[i + 1u]);
    u32 L[8] = { aL[7], aL[6], aL[5], aL[4], sp->e8_11[3], sp->e8_11[2], sp->e8_11[1], sp->e8_11[0] };
    u32 R[8] = {
        aL[7] + tr->dA[3], aL[6] + tr->dA[2], aL[5] + tr->dA[1], aL[4] + tr->dA[0],
        sp->e8_11[3] + tr->dE[3], sp->e8_11[2] + tr->dE[2],
        sp->e8_11[1] + tr->dE[1], sp->e8_11[0] + tr->dE[0]
    };
    u32 wL[6] = { sp->w12_15[0], sp->w12_15[1], sp->w12_15[2], sp->w12_15[3], sp->g16, sp->g17 };
    u32 dW[6] = { tr->dw12, 0u, 0u, 0u, tr->dw9, tr->dw10 };
    for (i = 0u; i < 6u; i++) {
        appc_step_r(L, wL[i], K18[12u + i]);
        appc_step_r(R, wL[i] + dW[i], K18[12u + i]);
        if (i == 2u) { sp->el14 = L[4]; sp->er14 = R[4]; }
        else if (i == 3u) { sp->al15 = L[0]; sp->ar15 = R[0]; sp->el15 = L[4]; sp->er15 = R[4]; }
        else if (i == 4u) { sp->al16 = L[0]; sp->ar16 = R[0]; sp->el16 = L[4]; sp->er16 = R[4]; }
        else if (i == 5u) { sp->a17 = L[0]; sp->el17 = L[4]; sp->er17 = R[4]; sp->dx17 = L[4] ^ R[4]; sp->de17 = R[4] - L[4]; }
    }
    return 1u;
}

static inline u1 appc_chk_one_d(const appc_trail_t *tr, const appc_spine_t *sp, u32 dl) {
    u32 wl = sp->g17 + dl, wr = wl ^ tr->dw10;
    if ((s1_u32(wr) - s1_u32(wl)) != (0u - tr->dw12)) return 0u;
    if ((s0_u32(wr) - s0_u32(wl)) != (0u - tr->dw9)) return 0u;
    u32 el = sp->el17 + dl, er = sp->er17 + dl, al = sp->a17 + dl;
    if ((el ^ er) != sp->dx17 || (er - el) != sp->de17 || (al >> 31u) != 1u) return 0u;
    u32 dt1_tgt = tr->dE[10] - tr->dA[6], dt2_tgt = tr->dA[10] - dt1_tgt;
    u32 dt1 = (sp->er14 - sp->el14) + (S1_u32(er) - S1_u32(el))
            + (ch_u32(er, sp->er16, sp->er15) - ch_u32(el, sp->el16, sp->el15));
    u32 dt2 = maj_u32(al, sp->ar16, sp->ar15) - maj_u32(al, sp->al16, sp->al15);
    return (u1)((dt1 == dt1_tgt) & (dt2 == dt2_tgt));
}

u1 r39_appc_d_chg_test(u64 cd_lim, u64 step_cost, u64 n_steps, u64 *out_used) {
    u64 cd = 0ULL, i;
    u1 ok = 1u;
    for (i = 0ULL; i < n_steps; i++) {
        if (!appc_d_chg(&cd, cd_lim, step_cost)) { ok = 0u; break; }
    }
    if (out_used) *out_used = cd;
    return ok;
}

u1 r39_appc_vrf_g(const appc_trail_t *tr, const appc_spine_t *sp, const u32 o18[APPC_N_OCT],
                  u64 cd_lim, u64 *cd_used, u32 *out_fail_check) {
    u64 local_cd = 0ULL;
    u64 *cd = cd_used ? cd_used : &local_cd;
    u32 fc = 0u, i, k, j;
    if (!appc_d_chg(cd, cd_lim, 100ULL)) { if (out_fail_check) *out_fail_check = 99u; return 0u; }
    if (!appc_chk_r8_19_full(tr, sp, &fc)) { if (out_fail_check) *out_fail_check = fc; return 0u; }
    u32 dt1_tgt = tr->dE[10] - tr->dA[6], dt2_tgt = tr->dA[10] - dt1_tgt;
    if (dt1_tgt != 0x7fffffc0u || dt2_tgt != 0x00000040u) { if (out_fail_check) *out_fail_check = 9u; return 0u; }
    for (i = 1u; i < APPC_N_OCT; i++) {
        if (o18[i - 1u] >= o18[i]) { if (out_fail_check) *out_fail_check = 9u; return 0u; }
    }
    u32 all_d[APPC_N_TARGETS], all_s1[APPC_N_TARGETS], n = 0u;
    for (i = 0u; i < APPC_N_OCT; i++) {
        u32 base = o18[i];
        for (k = 0u; k < 4u; k++) {
            u32 ak = base + ((k & 1u) ? tr->ot_step : 0u) + ((k & 2u) ? tr->dt_step : 0u);
            u32 bk = ak - tr->pair_step;
            if (!appc_d_chg(cd, cd_lim, 2ULL)) { if (out_fail_check) *out_fail_check = 99u; return 0u; }
            if (!appc_chk_one_d(tr, sp, ak) || !appc_chk_one_d(tr, sp, bk)) {
                if (out_fail_check) *out_fail_check = 10u;
                return 0u;
            }
            all_d[n] = ak; all_s1[n] = s1_u32(sp->g17 + ak); n++;
            all_d[n] = bk; all_s1[n] = s1_u32(sp->g17 + bk); n++;
        }
    }
    for (i = 0u; i < n; i++) for (j = i + 1u; j < n; j++) {
        if (!appc_d_chg(cd, cd_lim, 1ULL)) { if (out_fail_check) *out_fail_check = 99u; return 0u; }
        if (all_d[i] == all_d[j]) { if (out_fail_check) *out_fail_check = 11u; return 0u; }
    }
    for (i = 0u; i < n; i++) for (j = i + 1u; j < n; j++) {
        if (!appc_d_chg(cd, cd_lim, 1ULL)) { if (out_fail_check) *out_fail_check = 99u; return 0u; }
        if (all_s1[i] == all_s1[j]) { if (out_fail_check) *out_fail_check = 12u; return 0u; }
    }
    if (tr->f9_tgt != 0x06020000u || n != APPC_N_TARGETS ||
        sp->el17 == sp->er17 || sp->dx17 != (sp->el17 ^ sp->er17)) {
        if (out_fail_check) *out_fail_check = 13u;
        return 0u;
    }
    if (out_fail_check) *out_fail_check = 0u;
    return 1u;
}

/* Phase 2b: Zero-literal iterative DFS over w17 matching (s0, s1, dx17) + O=18 check. */
static inline u1 appc_oct_ok(const appc_trail_t *tr, const appc_spine_t *sp0, u32 w17, u32 members[8]) {
    u32 k;
    for (k = 0u; k < 4u; k++) {
        u32 ak = w17 + ((k & 1u) ? tr->ot_step : 0u) + ((k & 2u) ? tr->dt_step : 0u);
        u32 bk = ak - tr->pair_step;
        if (!appc_chk_one_d(tr, sp0, ak) || !appc_chk_one_d(tr, sp0, bk)) return 0u;
        members[2u * k] = ak - w17;
        members[2u * k + 1u] = bk - w17;
    }
    return 1u;
}

static u1 appc_extend_o18(const appc_trail_t *tr, const u32 a4_6[3], u32 a7,
                          const u32 e8_10[3], u32 e11, const u32 w12_14[3], u32 w15,
                          u32 g16_seed, u32 w17_dx_tgt, u64 cd_mem_lim, u64 cd_alu_lim,
                          appc_spine_t *out_sp, u32 out_o18[APPC_N_OCT], u32 *out_octets) {
    i32 d;
    u32 neg_dw12 = 0u - tr->dw12, neg_dw9 = 0u - tr->dw9;
    u32 dw11_tgt = 0u - 0x14043658u;
    g_cd_mem_lim = cd_mem_lim; g_cd_alu_lim = cd_alu_lim;
    if (g_cd_abort || g_cd_mem >= cd_mem_lim || g_cd_alu >= cd_alu_lim) { g_cd_abort = 1u; return 0u; }
    for (d = -1024; d <= 1024; d += 64) {
        u32 g16 = g16_seed + (u32)d;
        u32 w[14] = { a4_6[0], a4_6[1], a4_6[2], a7, e8_10[0], e8_10[1], e8_10[2], e11,
                      w12_14[0], w12_14[1], w12_14[2], w15, g16, 0u };
        appc_spine_t sp0;
        u32 fc = 0u;
        if (!appc_d_chg(&g_cd_alu, g_cd_alu_lim, 1ULL)) return 0u;
        appc_fill_spine(tr, w, &sp0);
        if (sp0.dw11 != dw11_tgt) continue;
        sp0.dx17 = w17_dx_tgt;
        sp0.de17 = tr->dE[9];
        /* Check r=8..16 first (via w17 = 0 baseline) -> derive el0, er0, a17_0! */
        u32 el0 = sp0.el17, er0 = sp0.er17, a17_0 = sp0.a17;
        /* Iterative DFS over w17 bits 0..30 matching exact el17^er17 == w17_dx_tgt;
         * s0/s1 linear conditions & oct_ok are checked directly at each leaf. */
        u32 stk_b[34], stk_w[34], stk_cl[34], stk_cr[34], stk_nx[34];
        u32 w17_list[APPC_O18_CAP];
        i32 sp_i = 0;
        u32 found = 0u, i, j;
        stk_b[0] = 0u; stk_w[0] = 0u; stk_cl[0] = 0u; stk_cr[0] = 0u; stk_nx[0] = 0u;
        while (sp_i >= 0) {
            if (g_cd_abort || !appc_d_chg(&g_cd_alu, g_cd_alu_lim, 1ULL) || !appc_mem_tick(16u)) return 0u;
            u32 b = stk_b[sp_i], wv = stk_w[sp_i], cL = stk_cl[sp_i], cR = stk_cr[sp_i], wb = stk_nx[sp_i];
            if (wb >= 2u) { sp_i--; continue; }
            stk_nx[sp_i] = wb + 1u;
            u32 sL = ((el0 >> b) & 1u) + wb + cL;
            u32 sR = ((er0 >> b) & 1u) + wb + cR;
            if (((sL ^ sR) & 1u) != ((w17_dx_tgt >> b) & 1u)) continue;
            u32 nw = wv | (wb << b);
            if (b == 30u) {
                for (u32 msb = 0u; msb < 2u; msb++) {
                    u32 w17 = nw | (msb << 31u);
                    u32 wr = w17 ^ tr->dw10;
                    if (!appc_d_chg(&g_cd_alu, g_cd_alu_lim, 1ULL)) return 0u;
                    if ((s1_u32(wr) - s1_u32(w17)) != neg_dw12) continue;
                    if ((s0_u32(wr) - s0_u32(w17)) != neg_dw9) continue;
                    u32 el17 = el0 + w17, er17 = er0 + w17, a17 = a17_0 + w17;
                    if ((el17 ^ er17) != w17_dx_tgt || (a17 >> 31u) != 1u) continue;
                    if (!appc_chk_one_d(tr, &sp0, w17)) continue;
                    u32 mems[8];
                    if (appc_oct_ok(tr, &sp0, w17, mems)) {
                        if (found < APPC_O18_CAP) {
                            w17_list[found] = w17;
                            if (!appc_d_chg(&g_cd_mem, g_cd_mem_lim, 1ULL)) return 0u;
                        }
                        found++;
                    }
                }
                continue;
            }
            sp_i++;
            stk_b[sp_i] = b + 1u; stk_w[sp_i] = nw;
            stk_cl[sp_i] = sL >> 1u; stk_cr[sp_i] = sR >> 1u; stk_nx[sp_i] = 0u;
        }
        if (found == APPC_N_OCT) {
            if (!appc_mem_tick(1024u)) return 0u;
            /* Insertion sort w17_list ascending so out_o18[0]==0 and strictly ascending. */
            for (i = 1u; i < found; i++) {
                u32 key = w17_list[i];
                j = i;
                while (j > 0u && w17_list[j - 1u] > key) {
                    w17_list[j] = w17_list[j - 1u];
                    j--;
                }
                w17_list[j] = key;
            }
            u32 first_w17 = w17_list[0];
            w[13] = first_w17;
            appc_fill_spine(tr, w, out_sp);
            for (i = 0u; i < found; i++) {
                u32 mems[8];
                (void)appc_oct_ok(tr, &sp0, w17_list[i], mems);
                for (u32 q = 0u; q < 8u; q++) {
                    g_o18_tbl[i][q] = (mems[q] + w17_list[i]) - first_w17;
                    if (!appc_d_chg(&g_cd_mem, g_cd_mem_lim, 1ULL)) return 0u;
                }
                out_o18[i] = w17_list[i] - first_w17;
            }
            if (r39_appc_vrf_g(tr, out_sp, out_o18, g_cd_alu_lim, &g_cd_alu, &fc)) {
                if (out_octets) *out_octets = found;
                return 1u;
            }
        }
    }
    if (out_octets) *out_octets = 0u;
    return 0u;
}

/* Public zero-advice, zero-literal discovery entry point. */
u1 r39_appc_discover_advice_v6e(const appc_trail_t *tr,
                                u64 start_seed, u64 max_seeds, u64 conf_cap,
                                u64 seed_cd_mem_lim, u64 seed_cd_alu_lim,
                                appc_spine_t *out_sp, u32 out_o18[APPC_N_OCT],
                                u32 *out_octets, u64 *out_mem_used, u64 *out_alu_used) {
    u64 tot_mem = 0ULL, tot_alu = 0ULL, s_i;
    g_cd_mem = 0ULL; g_cd_alu = 0ULL; g_cd_abort = 0u;
    g_cd_mem_lim = seed_cd_mem_lim; g_cd_alu_lim = seed_cd_alu_lim;
    if (!build_refs() || g_cd_abort) return 0u;
    tot_mem = g_cd_mem;
    if (out_octets) *out_octets = 0u;
    for (s_i = 0ULL; s_i < max_seeds; s_i++) {
        u64 seed = start_seed + s_i;
        u32 a4_7[4] = {0}, e8_11[4] = {0}, w12_17[6] = {0};
        g_cd_mem = 0ULL; g_cd_alu = 0ULL; g_cd_abort = 0u;
        g_cd_mem_lim = seed_cd_mem_lim; g_cd_alu_lim = seed_cd_alu_lim;
        g_k_bits = 0u; g_k_val = 0u;
        int rc = solve_seed(seed, conf_cap, a4_7, e8_11, w12_17);
        if (rc == 10) {
            u32 a8_11[4], e12_14[3], a4_6[3], e8_10[3], w12_14[3], i;
            u32 aL[8];
            for (i = 0u; i < 4u; i++) aL[i] = a4_7[i];
            for (i = 0u; i < 4u; i++) {
                aL[i + 4u] = e8_11[i] - aL[i] + S0_u32(aL[i + 3u]) + maj_u32(aL[i + 3u], aL[i + 2u], aL[i + 1u]);
                a8_11[i] = aL[i + 4u];
            }
            u32 L[8] = { aL[7], aL[6], aL[5], aL[4], e8_11[3], e8_11[2], e8_11[1], e8_11[0] };
            for (i = 0u; i < 3u; i++) {
                appc_step_r(L, w12_17[i], K18[12u + i]);
                e12_14[i] = L[4];
            }
            u32 dw11 = 0u - (s1_u32(w12_17[4] + tr->dw9) - s1_u32(w12_17[4]));
            if (r39_appc_repair_r8_11(tr, a4_7[3], a8_11, e8_11[3], e12_14, w12_17[3],
                                      dw11, 0x14044aa8u, 0x14044080u,
                                      seed_cd_mem_lim, seed_cd_alu_lim,
                                      a4_6, e8_10, w12_14)) {
                appc_spine_t sp;
                u32 o18_tmp[APPC_N_OCT] = {0}, oct = 0u;
                if (appc_extend_o18(tr, a4_6, a4_7[3], e8_10, e8_11[3], w12_14, w12_17[3],
                                    w12_17[4], TR_DXE[9], seed_cd_mem_lim, seed_cd_alu_lim,
                                    &sp, o18_tmp, &oct)) {
                    if (g_cd_mem > (~0ULL) - tot_mem) tot_mem = ~0ULL; else tot_mem += g_cd_mem;
                    if (g_cd_alu > (~0ULL) - tot_alu) tot_alu = ~0ULL; else tot_alu += g_cd_alu;
                    if (out_sp) *out_sp = sp;
                    if (out_o18) for (i = 0u; i < APPC_N_OCT; i++) out_o18[i] = o18_tmp[i];
                    if (out_octets) *out_octets = oct;
                    if (out_mem_used) *out_mem_used = tot_mem;
                    if (out_alu_used) *out_alu_used = tot_alu;
                    return 1u;
                }
            }
        }
        if (g_cd_mem > (~0ULL) - tot_mem) tot_mem = ~0ULL; else tot_mem += g_cd_mem;
        if (g_cd_alu > (~0ULL) - tot_alu) tot_alu = ~0ULL; else tot_alu += g_cd_alu;
    }
    if (out_mem_used) *out_mem_used = tot_mem;
    if (out_alu_used) *out_alu_used = tot_alu;
    return 0u;
}
```
```c
/* Clean-room single-TU freestanding C99 SHA-256 r=39 Double-Claw (v6):
 *   - Stage-1: 512-pw linear prefilter + par (y0_0[5]) + F0_0 (0x76fa8983) &
 *              F0_1 (0x76fa8a03, +0x80) exact 1.000x twin pair sharing b0_w15,
 *              s1_512, and fl_buf[16] (meta <= 64 b, fl_buf_write_hi w=64!).
 *              Hoisted 16-lane u16 h7 v8 (mc=0) solver with +2 g w2_maj16_c.
 *   - Stage-2: O=18 bitsliced u8/u4/u2 DR1+DJ1+DR0+DJ0 sweep with CSE
 *              (z17_B=~z17_A, u13_B=~u13_A, shared _p12/_ca13/_p13/_ok13,
 *              constant sum14==0/2 folding, cw10 folding), r157 hoist outside
 *              u14b=0..1, optional cw113 hoist outside oi=0..17, cp0_d & u19/u12_b
 *              hoists, and straight-line w2_fa1_r/w2_fa1_r_c in w2_finish_lane.
 *   - Stage-3: Exact constant-folded 9-branch-level pure-register a3 solver
 *              with GF(2) XOR cancellation (zero st[64], zero bm/bp/c0/replay,
 *              zero msb_one_hot, zero variable shifts).
 *   - v6c fix: per-window w2_stats_t allocation & full zeroing moved INSIDE
 *     for (win = 0; win < R39_G_WIN; win++) in r39_find_sha256_r39_collision(),
 *     plus unconditional reset of all 9 runtime-touched *st fields on entry to
 *     r39_w2_run_sw_with_b0() (zero cross-window cap state leakage).
 *   - v6 fixes (incl. MINOR-1 maj=128/ch=96 & full recover/b0_verify billing): 14-bit cvi packed into w2_item16_t.meta2 (63 b <= 64 b, 40 B)
 *              for exact out_b0 on both normal & trailing flush + w2_b0_verify
 *              + m0 != m1 + bounded Maurer-Pontil EB G_WIN loop; widened caps
 *              for Cantelli+Poisson abort bound; zero switches in entire TU
 *              (cw113 binary if/else tree billed +3 dec); zero H9 LFSR-7x7.
 *
 * Target: sha256-r39-prefix-v1 (ordinary-collision, D_39=59,073, N_39=67,133).
 * Zero libc dependency in freestanding mode. Pure ASCII. plain_static=0.
 */
#include <stdint.h>

typedef uint8_t  u1;
typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u64 w0, w1, w2, w3; } u256_w;

/* External uniform RNG hook (hashsmash-gate-tm-v3: 0 g/draw; CALL_RET billed) */
extern void independent_uniform_random256(u256_w *out);

/* ---- Compile-time configuration ---- */
#ifndef R39_FID_MODE
#define R39_FID_MODE    0x0fu /* ALL4 (0x0f) strictly beats d17=0 (0x03) after s3 cut */
#endif
#ifndef R39_USE_F0_TWIN
#define R39_USE_F0_TWIN 1     /* 1 = F0_0 (0x76fa8983) + F0_1 (0x76fa8a03, +0x80) */
#endif
#ifndef R39_SW_CV_WIN
#define R39_SW_CV_WIN   16384u /* fits 14-bit cvi in w2_item16_t.meta2 */
#endif
#ifndef R39_G_WIN
#define R39_G_WIN       24987571291482206ULL
#endif
#ifndef R39_HOIST_CW113
#define R39_HOIST_CW113 1     /* hoist cw113 outside oi=0..17 (gate on clang -O2 .text) */
#endif
#ifndef R39_ENFORCE_SUBCAPS
#define R39_ENFORCE_SUBCAPS 1 /* 1 = zero H9 (every internal sub-count LFSR-capped) */
#endif

/* Final calibrated caps for W_CV=16,384 (widened for Bonferroni Cantelli bound) */
#ifndef R39_W2_CAP_PUSH
#define R39_W2_CAP_PUSH       847872u
#endif
#ifndef R39_W2_CAP_FL
#define R39_W2_CAP_FL         53248u
#endif
#ifndef R39_W2_CAP_CLAW
#define R39_W2_CAP_CLAW       598016u
#endif
#ifndef R39_W2_CAP_S3KP
#define R39_W2_CAP_S3KP       3506176u
#endif
#ifndef R39_W2_CAP_F10
#define R39_W2_CAP_F10        131072u
#endif
#ifndef R39_W2_CAP_S18
#define R39_W2_CAP_S18        32768u
#endif
#ifndef R39_W2_CAP_G1
#define R39_W2_CAP_G1         64u
#endif
/* 2-stage LFSR-7x7 block caps (x^7+x^6+1, poly=0x60, period=127*127=16,129) */
#ifndef R39_W2_CAP_S1P512_BLK
#define R39_W2_CAP_S1P512_BLK 17u
#endif
#ifndef R39_W2_CAP_S1PAR1_BLK
#define R39_W2_CAP_S1PAR1_BLK 17u
#endif
#ifndef R39_W2_CAP_S1BASE_BLK
#define R39_W2_CAP_S1BASE_BLK 34u
#endif
#ifndef R39_W2_CAP_S1MC0_BLK
#define R39_W2_CAP_S1MC0_BLK  20046u
#endif
#ifndef R39_W2_CAP_S1B17_BLK
#define R39_W2_CAP_S1B17_BLK  19582u
#endif
#ifndef R39_W2_CAP_S1D23_BLK
#define R39_W2_CAP_S1D23_BLK  155u
#endif
#ifndef R39_W2_CAP_S1F9_BLK
#define R39_W2_CAP_S1F9_BLK   51u
#endif
#ifndef R39_W2_CAP_S2DTC_BLK
#define R39_W2_CAP_S2DTC_BLK  370u
#endif
#ifndef R39_W2_CAP_S2OKAB_BLK
#define R39_W2_CAP_S2OKAB_BLK 30824u
#endif
#ifndef R39_W2_CAP_S2DOKL_BLK
#define R39_W2_CAP_S2DOKL_BLK 42326u
#endif
#ifndef R39_W2_CAP_S2FIN_BLK
#define R39_W2_CAP_S2FIN_BLK  39840u
#endif
#ifndef R39_W2_CAP_S2O19_BLK
#define R39_W2_CAP_S2O19_BLK  21176u
#endif
#ifndef R39_W2_CAP_S2O24_BLK
#define R39_W2_CAP_S2O24_BLK  4632u
#endif
#ifndef R39_W2_CAP_S2A28_BLK
#define R39_W2_CAP_S2A28_BLK  2316u
#endif
#ifndef R39_W2_CAP_S2S3P_BLK
#define R39_W2_CAP_S2S3P_BLK  291u
#endif
#ifndef R39_W2_CAP_S3L5_BLK
#define R39_W2_CAP_S3L5_BLK   1448u
#endif
#ifndef R39_W2_CAP_S3L11_BLK
#define R39_W2_CAP_S3L11_BLK  1303u
#endif
#ifndef R39_W2_CAP_S3L16_BLK
#define R39_W2_CAP_S3L16_BLK  1450u
#endif
#ifndef R39_W2_CAP_S3L17_BLK
#define R39_W2_CAP_S3L17_BLK  2200u
#endif
#ifndef R39_W2_CAP_S3L18_BLK
#define R39_W2_CAP_S3L18_BLK  2400u
#endif
#ifndef R39_W2_CAP_S3L20_BLK
#define R39_W2_CAP_S3L20_BLK  2250u
#endif
#ifndef R39_W2_CAP_S3L24_BLK
#define R39_W2_CAP_S3L24_BLK  1060u
#endif
#ifndef R39_W2_CAP_S3SOL_BLK
#define R39_W2_CAP_S3SOL_BLK  7u
#endif

/* ---- Declared 248 B (<= 1024 B, adv=10) spine constants ---- */
#define R39_DW8          0x80000000u
#define R39_DW9          0xeeffe000u
#define R39_DW10         0x80000000u
#define R39_DW11         0xebfbc9a8u
#define R39_DW12         0xffdfd000u

#define R39_CORE_A4      0x5388f6c6u
#define R39_CORE_A5      0x569d0beau
#define R39_CORE_A6      0x9835a0f0u
#define R39_CORE_A7      0x5e2db960u
#define R39_CORE_E8      0x8a4d80cbu
#define R39_CORE_E9      0x479a59f1u
#define R39_CORE_E10     0xb8105c51u
#define R39_CORE_E11     0x5b55a100u
#define R39_CORE_W12     0xfe24c323u
#define R39_CORE_W13     0x992ddd74u
#define R39_CORE_W14     0xe0f43016u
#define R39_CORE_W15     0x538d83d9u
#define R39_CORE_G16     0x7d7caaceu
#define R39_CORE_G17     0x3b283423u

#define R39_FIXED_A_10A  0x3ffe3c0fu
#define R39_F0_TWIN_0    0x76fa8983u
#define R39_F0_TWIN_1    0x76fa8a03u
#define R39_F9_TGT       0x06020000u
#define R39_PAIR_STEP    0x00200000u
#define R39_OT_STEP      0x00000080u
#define R39_DT_STEP      0x08000400u

#define R39_S18_AL14     0xfcccee0eu
#define R39_S18_AR14     0x7cccee4eu
#define R39_S18_EL14     0x907c348bu
#define R39_S18_ER14     0x907c34a3u
#define R39_S18_AL15     0x8febcbbeu
#define R39_S18_AR15     0xafffc9feu
#define R39_S18_EL15     0xb079c1a7u
#define R39_S18_ER15     0x907dc1a7u
#define R39_S18_AL16     0xc647ca46u
#define R39_S18_AR16     0xc045ca46u
#define R39_S18_EL16     0x542b7058u
#define R39_S18_ER16     0x542b5258u
#define R39_S18_A17      0xcfa71a15u
#define R39_S18_EL17     0xfbcdc570u
#define R39_S18_ER17     0xfac58d71u
#define R39_S18_E18_BASE 0x7856f806u
#define R39_S18_DE15     0xe0040000u
#define R39_S18_DA15     0x2013fe40u
#define R39_S18_DA18     0x80000000u
#define R39_S18_DE19_TGT 0x00100040u
#define R39_S18_DA19_TGT 0x00000000u

static const u32 W2_IV[8] = {
    0x6a09e667u, 0xbb67ae85u, 0x3c6ef372u, 0xa54ff53au,
    0x510e527fu, 0x9b05688cu, 0x1f83d9abu, 0x5be0cd19u
};

static const u32 W2_K[39] = {
    0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u,
    0x3956c25bu, 0x59f111f1u, 0x923f82a4u, 0xab1c5ed5u,
    0xd807aa98u, 0x12835b01u, 0x243185beu, 0x550c7dc3u,
    0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u,
    0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu,
    0x2de92c6fu, 0x4a7484aau, 0x5cb0a9dcu, 0x76f988dau,
    0x983e5152u, 0xa831c66du, 0xb00327c8u, 0xbf597fc7u,
    0xc6e00bf3u, 0xd5a79147u, 0x06ca6351u, 0x14292967u,
    0x27b70a85u, 0x2e1b2138u, 0x4d2c6dfcu, 0x53380d13u,
    0x650a7354u, 0x766a0abbu, 0x81c2c92eu
};

static const u32 W2_O18[18] = {
    0xf77ffbeeu, 0xf77ffbf2u, 0xf77ffbfeu, 0xf77ffc02u, 0xf77ffc0eu,
    0xf7800bf6u, 0xf7800bfau, 0xf7800c06u, 0xf7800c0au,
    0xf7fffbf0u, 0xf7fffbf4u, 0xf7fffc00u, 0xf7fffc04u,
    0xf8000becu, 0xf8000bf8u, 0xf8000bfcu, 0xf8000c08u, 0xf8000c0cu
};

static const u32 W2_R26_BASE16[16] = {
    0x40017cc1u, 0x3ffe8341u, 0x400184c1u, 0x400284c1u,
    0x40027cc1u, 0x3ffd8341u, 0x3ffe7b41u, 0x3ffd7b41u,
    0x3ffd8441u, 0x3ffe8441u, 0x3ffd7c41u, 0x3ffe7c41u,
    0x40017bc1u, 0x400183c1u, 0x40027bc1u, 0x400283c1u
};

/* ---- Audit counters (compiled out in freestanding binary) ---- */
typedef struct {
    u64 cvs_run;
    u64 s1_pass512, s1_par1, s1_base_items, s1_pushes, s1_flushes, s1_fl_full, s1_fl_f01;
    u64 s1_mc0_t, s1_d17_t, s1_b17_t, s1_d23_t, s1_f9_t;
    u64 claws, s2_dtc_t, s2_okab_t, s2_dokl_t, s2_fin_t, s2_o19_t, s2_o24_t, s2_a28_t, s2_s3p_t;
    u64 s3_kp_calls, s3_l5_t, s3_l11_t, s3_l16_t, s3_l17_t, s3_l18_t, s3_l20_t, s3_l24_t, s3_sol_t;
    u64 f10_hits, s17_hits, g1_hits, cap_aborts;
    u64 r26_cls[6], r26_f10_i16[16], r26_s17_i16[16];
    u64 f10_by_f0[2], s17_by_f0[2], claws_by_f0[2];
    u64 b0_g1, b0_add32;
    u64 s1_512_g1, s1_512_add32;
    u64 s1_g1, s1_g16, s1_dec, s1_add32;
    u64 s2_g1, s2_g2, s2_g4, s2_g8, s2_add32, s2_dec;
    u64 s3_g1, s3_add32, s3_dec;
    u64 s18_calls, s18_g1, s18_add32;
    u64 cap_g1;
    u64 r26_misses;
} w2_stats_t;
typedef char w2_chk_stats_sz[(sizeof(w2_stats_t) == 808u && (sizeof(w2_stats_t) % sizeof(u64)) == 0u) ? 1 : -1];

#ifdef R39_AUDIT
static _Thread_local w2_stats_t *g_aud = (w2_stats_t *)0;
#define AU_ADD(f, v) do { if (g_aud) g_aud->f += (u64)(v); } while (0)
#else
#define AU_ADD(f, v) do { } while (0)
#endif

/* ---- Constant-CAP final-borrow comparator (matches scripts/borrow_cmp_ref.py) ---- */
static inline u1 w2_lt_u32_cap(u32 v, u32 cap) {
    if (cap == 0u) return 0u;
    u32 tz = (u32)__builtin_ctz(cap);
    u32 b = (~(v >> tz)) & 1u;
    for (u32 i = tz + 1u; i < 32u; i++) {
        u32 vi = (v >> i) & 1u;
        if ((cap >> i) & 1u) b = (~(vi & ((~b) & 1u))) & 1u;
        else                 b = ((~vi) & 1u) & b;
        AU_ADD(cap_g1, 1ULL);
    }
    return (u1)b;
}

/* Exact 2-stage 7-bit Galois LFSR tick (x^7+x^6+1, poly=0x60, period=127*127=16,129).
 * Packed state: l0 in bits 0..6, l1 in bits 8..14, both initialized to 1 (0x0101u).
 * Inner step: 1 XOR + 5 OR + 1 AND = 7 g + 1 dec. Outer step fires every 127 ticks.
 * Block counter blk_f checks cap_blk every 16,129 ticks (max ticks = (cap_blk+1)*16,129). */
#if R39_ENFORCE_SUBCAPS
#define W2_LFSR_TICK(ctx, lfsr_f, blk_f, cap_blk, g_cat, d_cat, a_cat, au_t) do { \
    u32 _p = (ctx)->lfsr_f; \
    u32 _l0 = _p & 0x7fu; \
    u32 _l1 = (_p >> 8u) & 0x7fu; \
    _l0 = (_l0 >> 1u) ^ ((_l0 & 1u) ? 0x60u : 0u); \
    AU_ADD(g_cat, 7ULL); AU_ADD(d_cat, 1ULL); AU_ADD(au_t, 1ULL); \
    if (_l0 == 1u) { \
        _l1 = (_l1 >> 1u) ^ ((_l1 & 1u) ? 0x60u : 0u); \
        AU_ADD(g_cat, 7ULL); AU_ADD(d_cat, 1ULL); \
        if (_l1 == 1u) { \
            if (!w2_lt_u32_cap((ctx)->blk_f, (cap_blk))) { (ctx)->abort_sw = 1u; return; } \
            (ctx)->blk_f++; AU_ADD(a_cat, 1ULL); AU_ADD(d_cat, 1ULL); \
        } \
    } \
    (ctx)->lfsr_f = _l0 | (_l1 << 8u); \
} while (0)
#else
#define W2_LFSR_TICK(ctx, lfsr_f, blk_f, cap_blk, g_cat, d_cat, a_cat, au_t) \
    do { AU_ADD(au_t, 1ULL); } while (0)
#endif

/* ---- SHA-256 scalar primitives ---- */
static inline u32 w2_rotr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 w2_S0(u32 x) { return w2_rotr(x, 2u) ^ w2_rotr(x, 13u) ^ w2_rotr(x, 22u); }
static inline u32 w2_S1(u32 x) { return w2_rotr(x, 6u) ^ w2_rotr(x, 11u) ^ w2_rotr(x, 25u); }
static inline u32 w2_s0(u32 x) { return w2_rotr(x, 7u) ^ w2_rotr(x, 18u) ^ (x >> 3u); }
static inline u32 w2_s1(u32 x) { return w2_rotr(x, 17u) ^ w2_rotr(x, 19u) ^ (x >> 10u); }
static inline u32 w2_ch(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
static inline u32 w2_maj(u32 a, u32 b, u32 c) { return b ^ ((a ^ b) & (b ^ c)); }

static inline u1 w2_dw10_ok(u32 w) {
    u1 b31 = (u1)((w >> 31u) & 1u);
    u1 c0 = (u1)(!(((w >> 20u) ^ (w >> 16u) ^ b31) & 1u));
    u1 c1 = (u1)(!(((w >> 10u) ^ (w >> 27u) ^ b31) & 1u));
    u1 c2 = (u1)(!(((w >> 3u)  ^ (w >> 14u) ^ b31) & 1u));
    return (u1)(c0 & c1 & c2);
}

static inline u1 w2_dw9_ok(u32 w) {
    return (u1)((w2_s0(w + R39_DW9) - w2_s0(w)) == R39_F9_TGT);
}

static inline u32 w2_pw_from_idx9(u16 idx9, u8 plane) {
    u32 pw = R39_FIXED_A_10A
           | (((u32)((idx9 >> 6u) & 7u)) << 4u)
           | (((u32)(idx9 & 7u)) << 7u)
           | (((u32)((idx9 >> 3u) & 7u)) << 14u);
    u32 pmask = (((u32)(plane & 1u)) << 31u) | (((u32)((plane >> 1u) & 1u)) << 30u);
    return pw ^ pmask;
}

static inline u32 w2_f0_from_id6(u8 id6, u1 is_f01) {
    u32 f = (is_f01 ? R39_F0_TWIN_1 : R39_F0_TWIN_0) + (((u32)((id6 >> 4u) & 3u)) << 12u);
    if ((id6 >> 3u) & 1u) f += 0x00020000u;
    if ((id6 >> 2u) & 1u) f += 0x00800000u;
    if ((id6 >> 1u) & 1u) f -= 0x02000000u;
    if (id6 & 1u)         f -= 0x70000000u;
    return f & 0x7fffffffu;
}

static inline void w2_compress39(const u32 cv_in[8], const u32 msg[16], u32 cv_out[8]) {
    u32 w[16];
    for (u32 i = 0u; i < 16u; i++) w[i] = msg[i];
    u32 a = cv_in[0], b = cv_in[1], c = cv_in[2], d = cv_in[3];
    u32 e = cv_in[4], f = cv_in[5], g = cv_in[6], h = cv_in[7];
    for (u32 r = 0u; r < 39u; r++) {
        u32 wr;
        if (r < 16u) {
            wr = w[r];
        } else {
            u32 idx = r & 15u;
            wr = w[idx] + w2_s0(w[(r - 15u) & 15u]) + w[(r - 7u) & 15u] + w2_s1(w[(r - 2u) & 15u]);
            w[idx] = wr;
        }
        u32 t1 = h + w2_S1(e) + w2_ch(e, f, g) + W2_K[r] + wr;
        u32 t2 = w2_S0(a) + w2_maj(a, b, c);
        h = g; g = f; f = e; e = d + t1;
        d = c; c = b; b = a; a = t1 + t2;
    }
    cv_out[0] = cv_in[0] + a; cv_out[1] = cv_in[1] + b;
    cv_out[2] = cv_in[2] + c; cv_out[3] = cv_in[3] + d;
    cv_out[4] = cv_in[4] + e; cv_out[5] = cv_in[5] + f;
    cv_out[6] = cv_in[6] + g; cv_out[7] = cv_in[7] + h;
}

/* ---- Spine & Block-0 contexts ---- */
typedef struct {
    u32 s1_w14, s1_w15;
    u32 c_base, e7_base, c_e6_base, c_w11, ca3_base;
    u32 c_kp_base, c_g17, const_c9, k10_c;
} w2_sc_t;

typedef struct {
    u32 e15_base, a15_base, a14, a13, a12, e14, e13, dab14, def14;
    u32 w14, w16, w18, w20, hk16, hk17, hk18, k20_w20;
    u32 w17_base, w19_base, w21_base, w22_base, w23_base;
    u32 c24, c25, c26, c27, c28, c29, s0_w16, s0_w18, s0_w20;
} w2_b0_t;

static inline void w2_sc_init(w2_sc_t *sc) {
    sc->s1_w14    = w2_s1(R39_CORE_W14);
    sc->s1_w15    = w2_s1(R39_CORE_W15);
    sc->c_base    = R39_CORE_E9 - R39_CORE_A5 - R39_CORE_A5
                  + w2_S0(R39_CORE_A4) - w2_S1(R39_CORE_E8) - W2_K[9];
    sc->e7_base   = R39_CORE_A7 - w2_S0(R39_CORE_A6)
                  - w2_maj(R39_CORE_A6, R39_CORE_A5, R39_CORE_A4);
    sc->c_e6_base = R39_CORE_A6 - w2_S0(R39_CORE_A5);
    sc->c_w11     = R39_CORE_E11 - R39_CORE_A7 - w2_S1(R39_CORE_E10)
                  - w2_ch(R39_CORE_E10, R39_CORE_E9, R39_CORE_E8) - W2_K[11];
    sc->ca3_base  = sc->c_w11 - sc->e7_base;
    sc->c_kp_base = R39_CORE_E10 - R39_CORE_A6 - w2_S1(R39_CORE_E9) - W2_K[10];
    sc->c_g17     = R39_CORE_G17 - sc->s1_w15;
    sc->const_c9  = R39_CORE_G16 - sc->s1_w14 + W2_K[0];
    sc->k10_c     = sc->c_kp_base - sc->c_e6_base;
}

static inline void w2_b0_init(w2_b0_t *b0, const u32 m[16]) {
    u32 a = W2_IV[0], b = W2_IV[1], c = W2_IV[2], d = W2_IV[3];
    u32 e = W2_IV[4], f = W2_IV[5], g = W2_IV[6], h = W2_IV[7];
    for (u32 r = 0u; r < 15u; r++) {
        u32 t1 = h + w2_S1(e) + w2_ch(e, f, g) + W2_K[r] + m[r];
        u32 t2 = w2_S0(a) + w2_maj(a, b, c);
        h = g; g = f; f = e; e = d + t1;
        d = c; c = b; b = a; a = t1 + t2;
    }
    u32 t1_15b = h + w2_S1(e) + w2_ch(e, f, g) + W2_K[15];
    u32 t2_15  = w2_S0(a) + w2_maj(a, b, c);
    b0->e15_base = d + t1_15b;
    b0->a15_base = t2_15 + t1_15b;
    b0->a14 = a; b0->a13 = b; b0->a12 = c;
    b0->e14 = e; b0->e13 = f;
    b0->dab14 = a ^ b;
    b0->def14 = e ^ f;
    u32 w16 = w2_s1(m[14]) + m[9]  + w2_s0(m[1]) + m[0];
    u32 w18 = w2_s1(w16)   + m[11] + w2_s0(m[3]) + m[2];
    u32 w20 = w2_s1(w18)   + m[13] + w2_s0(m[5]) + m[4];
    b0->w14 = m[14]; b0->w16 = w16; b0->w18 = w18; b0->w20 = w20;
    b0->hk16 = g + W2_K[16] + w16;
    b0->hk17 = f + W2_K[17];
    b0->hk18 = e + W2_K[18] + w18;
    b0->k20_w20 = W2_K[20] + w20;
    b0->w17_base = m[10] + w2_s0(m[2]) + m[1];
    b0->w19_base = m[12] + w2_s0(m[4]) + m[3];
    b0->w21_base = m[14] + w2_s0(m[6]) + m[5];
    b0->w22_base = w2_s1(w20) + w2_s0(m[7]) + m[6];
    b0->w23_base = w16 + w2_s0(m[8]) + m[7];
    b0->c24 = w2_s0(m[9])  + m[8];
    b0->c25 = w18 + w2_s0(m[10]) + m[9];
    b0->c26 = w2_s0(m[11]) + m[10];
    b0->c27 = w20 + w2_s0(m[12]) + m[11];
    b0->c28 = w2_s0(m[13]) + m[12];
    b0->c29 = w2_s0(m[14]) + m[13];
    b0->s0_w16 = w2_s0(w16);
    b0->s0_w18 = w2_s0(w18);
    b0->s0_w20 = w2_s0(w20);
}

static inline void w2_b0_step(u32 *a, u32 *b, u32 *c, u32 *d,
                              u32 *e, u32 *f, u32 *g, u32 *h,
                              u32 *dab_prev, u32 t1) {
    u32 dab = (*a) ^ (*b);
    u32 mj  = (*b) ^ (dab & (*dab_prev));
    *dab_prev = dab;
    u32 t2 = w2_S0(*a) + mj;
    *h = *g; *g = *f; *f = *e; *e = (*d) + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

static inline void w2_b0_w15(const w2_b0_t *b0, u32 w15, u32 cv_out[8]) {
    u32 e = b0->e15_base + w15, a = b0->a15_base + w15;
    u32 b = b0->a14, c = b0->a13, d = b0->a12;
    u32 f = b0->e14, g = b0->e13, h = 0u;
    u32 dab_prev = b0->dab14;

    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, b0->hk16 + w2_S1(e) + (g ^ (e & b0->def14)));
    u32 w17 = w2_s1(w15) + b0->w17_base;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, b0->hk17 + w2_S1(e) + w2_ch(e,f,g) + w17);
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, b0->hk18 + w2_S1(e) + w2_ch(e,f,g));
    u32 w19 = w2_s1(w17) + b0->w19_base;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[19] + w19);
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + b0->k20_w20);
    u32 w21 = w2_s1(w19) + b0->w21_base;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[21] + w21);
    u32 w22 = b0->w22_base + w15;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[22] + w22);
    u32 w23 = w2_s1(w21) + b0->w23_base;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[23] + w23);
    u32 w24 = w2_s1(w22) + w17 + b0->c24;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[24] + w24);
    u32 w25 = w2_s1(w23) + b0->c25;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[25] + w25);
    u32 w26 = w2_s1(w24) + w19 + b0->c26;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[26] + w26);
    u32 w27 = w2_s1(w25) + b0->c27;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[27] + w27);
    u32 w28 = w2_s1(w26) + w21 + b0->c28;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[28] + w28);
    u32 w29 = w2_s1(w27) + w22 + b0->c29;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[29] + w29);
    u32 w30 = w2_s1(w28) + w23 + w2_s0(w15) + b0->w14;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[30] + w30);
    u32 w31 = w2_s1(w29) + w24 + b0->s0_w16 + w15;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[31] + w31);
    u32 w32 = w2_s1(w30) + w25 + w2_s0(w17) + b0->w16;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[32] + w32);
    u32 w33 = w2_s1(w31) + w26 + b0->s0_w18 + w17;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[33] + w33);
    u32 w34 = w2_s1(w32) + w27 + w2_s0(w19) + b0->w18;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[34] + w34);
    u32 w35 = w2_s1(w33) + w28 + b0->s0_w20 + w19;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[35] + w35);
    u32 w36 = w2_s1(w34) + w29 + w2_s0(w21) + b0->w20;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[36] + w36);
    u32 w37 = w2_s1(w35) + w30 + w2_s0(w22) + w21;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[37] + w37);
    u32 w38 = w2_s1(w36) + w31 + w2_s0(w23) + w22;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[38] + w38);

    cv_out[0] = W2_IV[0] + a; cv_out[1] = W2_IV[1] + b;
    cv_out[2] = W2_IV[2] + c; cv_out[3] = W2_IV[3] + d;
    cv_out[4] = W2_IV[4] + e; cv_out[5] = W2_IV[5] + f;
    cv_out[6] = W2_IV[6] + g; cv_out[7] = W2_IV[7] + h;
    AU_ADD(b0_g1,    22ULL * 320ULL + 288ULL + 19ULL * 64ULL + 6ULL * 64ULL);
    AU_ADD(b0_add32, 212ULL);
}

/* ---- Stage-3 helpers (exact R26 + step18 + full 39R recovery) ---- */
static inline u1 w2_r26_hit(u32 w11, u32 *out_o, int *out_cls, int *out_i16) {
    u32 o = w2_s0(w11 + R39_DW11) - w2_s0(w11);
    u32 om = o & 0x7fffffffu;
    for (u32 i = 0u; i < 16u; i++) {
        if (om == W2_R26_BASE16[i]) {
            if (out_o) *out_o = o;
            if (out_i16) *out_i16 = (int)i;
            if (out_cls) {
                *out_cls = (i == 0u || i == 2u) ? 0 : (i == 1u || i == 5u) ? 1 :
                           (i == 3u || i == 4u) ? 2 : (i == 6u || i == 7u) ? 3 :
                           (i < 12u) ? 4 : 5;
            }
            return 1u;
        }
    }
    AU_ADD(r26_misses, 1ULL);
    return 0u;
}

static inline u1 w2_step18_ok(u32 w18, u32 d) {
    u32 el17 = R39_S18_EL17 + d, er17 = R39_S18_ER17 + d, al17 = R39_S18_A17 + d;
    u32 e18b = R39_S18_E18_BASE
             + (w2_S1(el17) - w2_S1(R39_S18_EL17))
             + (w2_ch(el17, R39_S18_EL16, R39_S18_EL15) - w2_ch(R39_S18_EL17, R39_S18_EL16, R39_S18_EL15));
    u32 k18 = w2_S0(al17) + w2_maj(al17, R39_S18_AL16, R39_S18_AL15) - R39_S18_AL14;
    u32 e18 = e18b + w18, a18 = e18b + k18 + w18;
    u32 dt1 = R39_S18_DE15 + (w2_ch(e18, er17, R39_S18_ER16) - w2_ch(e18, el17, R39_S18_EL16));
    AU_ADD(s18_calls, 1ULL);
    AU_ADD(s18_g1,    64ULL * 2ULL + 96ULL * 4ULL + 32ULL);
    AU_ADD(s18_add32, 14ULL);
    if ((R39_S18_DA15 + dt1) != R39_S18_DE19_TGT) return 0u;
    u32 a18p = a18 + R39_S18_DA18;
    u32 dt2 = (w2_S0(a18p) - w2_S0(a18))
            + (w2_maj(a18p, al17, R39_S18_AR16) - w2_maj(a18, al17, R39_S18_AL16));
    AU_ADD(s18_g1,    64ULL * 3ULL + 128ULL * 3ULL + 32ULL /* 3*S0+3*maj+add */);
    AU_ADD(s18_add32, 8ULL);
    return (u1)((dt1 + dt2) == R39_S18_DA19_TGT);
}

static inline u1 w2_recover_verify(const u32 cv[8], u32 a0, u32 a1, u32 a2, u32 a3,
                                   u32 out_m0[16], u32 out_m1[16]) {
    u32 A[8] = { a0, a1, a2, a3, R39_CORE_A4, R39_CORE_A5, R39_CORE_A6, R39_CORE_A7 };
    u32 E[4] = { R39_CORE_E8, R39_CORE_E9, R39_CORE_E10, R39_CORE_E11 };
    u32 sa = cv[0], sb = cv[1], sc = cv[2], sd = cv[3];
    u32 se = cv[4], sf = cv[5], sg = cv[6], sh = cv[7];
    for (u32 r = 0u; r < 8u; r++) {
        u32 ar = A[r];
        u32 t2 = w2_S0(sa) + w2_maj(sa, sb, sc);
        u32 t1 = ar - t2;
        u32 er = sd + t1;
        out_m0[r] = t1 - sh - w2_S1(se) - w2_ch(se, sf, sg) - W2_K[r];
        sh = sg; sg = sf; sf = se; se = er;
        sd = sc; sc = sb; sb = sa; sa = ar;
    }
    for (u32 r = 0u; r < 4u; r++) {
        u32 er = E[r];
        u32 t1 = er - sd;
        u32 t2 = w2_S0(sa) + w2_maj(sa, sb, sc);
        u32 ar = t1 + t2;
        out_m0[8u + r] = t1 - sh - w2_S1(se) - w2_ch(se, sf, sg) - W2_K[8u + r];
        sh = sg; sg = sf; sf = se; se = er;
        sd = sc; sc = sb; sb = sa; sa = ar;
    }
    out_m0[12] = R39_CORE_W12; out_m0[13] = R39_CORE_W13;
    out_m0[14] = R39_CORE_W14; out_m0[15] = R39_CORE_W15;
    for (u32 i = 0u; i < 16u; i++) out_m1[i] = out_m0[i];
    out_m1[8]  += R39_DW8;  out_m1[9]  += R39_DW9;
    out_m1[10] += R39_DW10; out_m1[11] += R39_DW11;
    out_m1[12] += R39_DW12;
    u32 h0[8], h1[8];
    w2_compress39(cv, out_m0, h0);
    w2_compress39(cv, out_m1, h1);
    u32 diff = 0u;
    for (u32 i = 0u; i < 16u; i++) diff |= (out_m0[i] ^ out_m1[i]);
    if (!diff) return 0u;
    for (u32 i = 0u; i < 8u; i++) if (h0[i] != h1[i]) return 0u;
    return 1u;
}

static inline u1 w2_b0_verify(const u32 b0m[16], u32 cvi, const u32 cv[8]) {
    if (!b0m) return 0u;
    u32 cand[16], h[8];
    for (u32 i = 0u; i < 16u; i++) cand[i] = b0m[i];
    cand[15] = b0m[15] + cvi;
    w2_compress39(W2_IV, cand, h);
    for (u32 i = 0u; i < 8u; i++) if (h[i] != cv[i]) return 0u;
    return 1u;
}

/* ---- Runtime state (meta <= 64 b => w2_item16_t <= 40 B, fl_buf_write_hi w=64!) ---- */
typedef struct {
    u32 cv[8];       /* 256 b -> fl_buf_write_lo (ab=4, w=256) */
    u32 y0;          /*  31 b (bit 31 = 0) */
    u32 meta2;       /* idx9(9b,0..8)|ppys(5b,9..13)|fid(4b,14..17)|cvi(14b,18..31) = 32 b (total meta = 63 b <= 64 b!) */
} w2_item16_t;
typedef char w2_chk_item16_sz[(sizeof(w2_item16_t) == 40u) ? 1 : -1];
typedef char w2_chk_cvi14[(R39_SW_CV_WIN <= 16384u) ? 1 : -1];

static inline u32 w2_it_pack(u16 idx9, u8 ppys, u8 fm, u32 cvi) {
    return ((u32)(idx9 & 0x1ffu))
         | (((u32)(ppys & 0x1fu)) << 9u)
         | (((u32)(fm & 0x0fu)) << 14u)
         | ((cvi & 0x3fffu) << 18u);
}
static inline u16 w2_it_idx9(const w2_item16_t *it) { return (u16)(it->meta2 & 0x1ffu); }
static inline u8  w2_it_ppys(const w2_item16_t *it) { return (u8)((it->meta2 >> 9u) & 0x1fu); }
static inline u8  w2_it_fm(const w2_item16_t *it)   { return (u8)((it->meta2 >> 14u) & 0x0fu); }
static inline u32 w2_it_cvi(const w2_item16_t *it)  { return (it->meta2 >> 18u) & 0x3fffu; }

typedef struct {
    u32 cv[8];
    u32 R, a0, a1, cw2_p, cp0;
    u32 cvi;
    u16 idx9;
    u8  id6;
    u8  is_f01;
} w2_claw_t;

typedef struct {
    const w2_sc_t *sc;
    w2_stats_t *st;
    const u32 *b0m;
    w2_item16_t fl_buf[16];
    u32 fl_n;
    u32 out_m0[16], out_m1[16];
    u32 found_cv[8];
    u32 found_cvi;
    /* Independent LFSR-7 runtime guards (zero H9! d17 <= 2*mc0 deterministically) */
    u32 s1_p512_lfsr, s1_p512_blk;
    u32 s1_par1_lfsr, s1_par1_blk;
    u32 s1_base_lfsr, s1_base_blk;
    u32 s1_mc0_lfsr,  s1_mc0_blk;
    u32 s1_b17_lfsr,  s1_b17_blk;
    u32 s1_d23_lfsr,  s1_d23_blk;
    u32 s1_f9_lfsr,   s1_f9_blk;
    u32 s2_dtc_lfsr,  s2_dtc_blk;
    u32 s2_okab_lfsr, s2_okab_blk;
    u32 s2_dokl_lfsr, s2_dokl_blk;
    u32 s2_fin_lfsr,  s2_fin_blk;
    u32 s2_o19_lfsr,  s2_o19_blk;
    u32 s2_o24_lfsr,  s2_o24_blk;
    u32 s2_a28_lfsr,  s2_a28_blk;
    u32 s2_s3p_lfsr,  s2_s3p_blk;
    u32 s3_l5_lfsr,   s3_l5_blk;
    u32 s3_l11_lfsr,  s3_l11_blk;
    u32 s3_l16_lfsr,  s3_l16_blk;
    u32 s3_l17_lfsr,  s3_l17_blk;
    u32 s3_l18_lfsr,  s3_l18_blk;
    u32 s3_l20_lfsr,  s3_l20_blk;
    u32 s3_l24_lfsr,  s3_l24_blk;
    u32 s3_sol_lfsr,  s3_sol_blk;
    u1  found, abort_sw;
} w2_ctx_t;

/* ---- Stage-3 exact solution consumer + 9-level constant-folded solver ---- */
static inline void w2_s3_on_sol(w2_ctx_t *ctx, const w2_claw_t *cl, u32 d, u32 w2,
                                u32 a2, u32 a3f, u32 gp_id, u32 fam_id) {
    const w2_sc_t *sc = ctx->sc;
    const u32 E7_MASK = 0x7f106040u, E7_VAL = 0x4a106040u;
    const u32 R26_M = 0x14044aa8u, R26_V = 0x14044080u;
    (void)w2; (void)gp_id; (void)fam_id;
    W2_LFSR_TICK(ctx, s3_sol_lfsr, s3_sol_blk, R39_W2_CAP_S3SOL_BLK, s3_g1, s3_dec, s3_add32, s3_sol_t);
    u32 e7 = sc->e7_base + a3f;
    u32 e6 = sc->c_e6_base + a2 - w2_maj(R39_CORE_A5, R39_CORE_A4, a3f);
    u32 w11 = sc->ca3_base - a3f;
    AU_ADD(s3_g1, 96ULL + 65ULL /* w2_maj + 3-clause mask/msb checks */);
    AU_ADD(s3_add32, 4ULL);
    AU_ADD(s3_dec, 3ULL /* 3 short-circuit clauses */);
    if ((e7 & E7_MASK) == E7_VAL && (e7 >> 31u) == (e6 >> 31u) && (w11 & R26_M) == R26_V) {
        u32 o = 0u;
        int b6 = 0, i16 = 0;
        AU_ADD(s3_g1, 16ULL * 63ULL);
        AU_ADD(s3_add32, 2ULL);
        AU_ADD(s3_dec, 16ULL);
        if (w2_r26_hit(w11, &o, &b6, &i16)) {
            if (!w2_lt_u32_cap((u32)ctx->st->f10_hits, R39_W2_CAP_F10)) { ctx->abort_sw = 1u; return; }
            ctx->st->f10_hits++;
            AU_ADD(r26_cls[b6], 1ULL);
            AU_ADD(r26_f10_i16[i16], 1ULL);
            AU_ADD(f10_by_f0[cl->is_f01 & 1u], 1ULL);
            AU_ADD(s3_add32, 1ULL);
            u32 e4 = cl->a0 + R39_CORE_A4 - w2_S0(a3f) - w2_maj(a3f, a2, cl->a1);
            u32 e5 = cl->a1 + R39_CORE_A5 - w2_S0(R39_CORE_A4) - w2_maj(R39_CORE_A4, a3f, a2);
            u32 w8 = (R39_CORE_E8 - R39_CORE_A4 - W2_K[8]) - e4 - w2_S1(e7) - w2_ch(e7, e6, e5);
            AU_ADD(s3_g1, 64ULL * 3ULL + 128ULL * 2ULL + 96ULL + 8ULL /* 2*S0+S1+2*maj(128)+ch(96)+dw10(8)=552 */);
            AU_ADD(s3_add32, 9ULL);
            AU_ADD(s3_dec, 1ULL);
            if (w2_dw10_ok(w8)) {
                if (!w2_lt_u32_cap((u32)ctx->st->s17_hits, R39_W2_CAP_S18)) { ctx->abort_sw = 1u; return; }
                ctx->st->s17_hits++;
                AU_ADD(r26_s17_i16[i16], 1ULL);
                AU_ADD(s17_by_f0[cl->is_f01 & 1u], 1ULL);
                AU_ADD(s3_add32, 1ULL);
                u32 e0 = cl->cv[3] + cl->a0 - w2_S0(cl->cv[0]) - w2_maj(cl->cv[0], cl->cv[1], cl->cv[2]);
                u32 e1 = cl->cv[2] + cl->a1 - w2_S0(cl->a0)    - w2_maj(cl->a0, cl->cv[0], cl->cv[1]);
                u32 e2 = cl->cv[1] + a2     - w2_S0(cl->a1)    - w2_maj(cl->a1, cl->a0, cl->cv[0]);
                u32 w2r = a2 - w2_S0(cl->a1) - w2_maj(cl->a1, cl->a0, cl->cv[0]) - cl->cv[5]
                        - w2_S1(e1) - w2_ch(e1, e0, cl->cv[4]) - W2_K[2];
                u32 w3r = a3f - w2_S0(a2) - w2_maj(a2, cl->a1, cl->a0) - cl->cv[4]
                        - w2_S1(e2) - w2_ch(e2, e1, e0) - W2_K[3];
                u32 w18 = w2r + w2_s0(w3r) + w11 + w2_s1(R39_CORE_G16);
                AU_ADD(s18_g1, 64ULL * 7ULL + 96ULL * 2ULL + 128ULL * 5ULL /* 3*S0+2*S1+s0+s1+2*ch+5*maj */);
                AU_ADD(s18_add32, 24ULL);
                if (w2_step18_ok(w18, d)) {
                    if (!w2_lt_u32_cap((u32)ctx->st->g1_hits, R39_W2_CAP_G1)) { ctx->abort_sw = 1u; return; }
                    ctx->st->g1_hits++;
                    if (w2_recover_verify(cl->cv, cl->a0, cl->a1, a2, a3f, ctx->out_m0, ctx->out_m1)
                        && w2_b0_verify(ctx->b0m, cl->cvi, cl->cv)) {
                        for (u32 i = 0u; i < 8u; i++) ctx->found_cv[i] = cl->cv[i];
                        ctx->found_cvi = cl->cvi;
                        ctx->found = 1u;
                        return;
                    }
                }
            }
        }
    }
}

static inline void w2_stage3_check(w2_ctx_t *ctx, const w2_claw_t *cl, u32 d, u32 w2,
                                   u32 a2, u32 gp_id, u32 fam_id) {
    const w2_sc_t *sc = ctx->sc;
    u32 r_o = cl->cp0 + d + cl->cw2_p - sc->k10_c;
    u32 lhs = (w2_s0(w2) - w2) - r_o;
    u32 Rv = cl->R;
    AU_ADD(s3_g1, 64ULL);
    AU_ADD(s3_add32, 3ULL);
    if (!w2_lt_u32_cap((u32)ctx->st->s3_kp_calls, R39_W2_CAP_S3KP)) { ctx->abort_sw = 1u; return; }
    ctx->st->s3_kp_calls++; AU_ADD(s3_add32, 1ULL); AU_ADD(s3_dec, 1ULL);
    u1 a2_0 = (u1)((a2>>0u)&1u), R_0 = (u1)((Rv>>0u)&1u), l_0 = (u1)((lhs>>0u)&1u);
    u1 a2_1 = (u1)((a2>>1u)&1u), R_1 = (u1)((Rv>>1u)&1u), l_1 = (u1)((lhs>>1u)&1u);
    u1 a2_2 = (u1)((a2>>2u)&1u), R_2 = (u1)((Rv>>2u)&1u), l_2 = (u1)((lhs>>2u)&1u);
    u1 a2_3 = (u1)((a2>>3u)&1u), R_3 = (u1)((Rv>>3u)&1u), l_3 = (u1)((lhs>>3u)&1u);
    u1 a2_4 = (u1)((a2>>4u)&1u), R_4 = (u1)((Rv>>4u)&1u), l_4 = (u1)((lhs>>4u)&1u);
    u1 a2_5 = (u1)((a2>>5u)&1u), R_5 = (u1)((Rv>>5u)&1u), l_5 = (u1)((lhs>>5u)&1u);
    u1 a2_6 = (u1)((a2>>6u)&1u), R_6 = (u1)((Rv>>6u)&1u), l_6 = (u1)((lhs>>6u)&1u);
    u1 a2_7 = (u1)((a2>>7u)&1u), R_7 = (u1)((Rv>>7u)&1u), l_7 = (u1)((lhs>>7u)&1u);
    u1 a2_8 = (u1)((a2>>8u)&1u), R_8 = (u1)((Rv>>8u)&1u), l_8 = (u1)((lhs>>8u)&1u);
    u1 a2_9 = (u1)((a2>>9u)&1u), R_9 = (u1)((Rv>>9u)&1u), l_9 = (u1)((lhs>>9u)&1u);
    u1 a2_10 = (u1)((a2>>10u)&1u), R_10 = (u1)((Rv>>10u)&1u), l_10 = (u1)((lhs>>10u)&1u);
    u1 a2_11 = (u1)((a2>>11u)&1u), R_11 = (u1)((Rv>>11u)&1u), l_11 = (u1)((lhs>>11u)&1u);
    u1 a2_12 = (u1)((a2>>12u)&1u), R_12 = (u1)((Rv>>12u)&1u), l_12 = (u1)((lhs>>12u)&1u);
    u1 a2_13 = (u1)((a2>>13u)&1u), R_13 = (u1)((Rv>>13u)&1u), l_13 = (u1)((lhs>>13u)&1u);
    u1 a2_14 = (u1)((a2>>14u)&1u), R_14 = (u1)((Rv>>14u)&1u), l_14 = (u1)((lhs>>14u)&1u);
    u1 a2_15 = (u1)((a2>>15u)&1u), R_15 = (u1)((Rv>>15u)&1u), l_15 = (u1)((lhs>>15u)&1u);
    u1 a2_16 = (u1)((a2>>16u)&1u), R_16 = (u1)((Rv>>16u)&1u), l_16 = (u1)((lhs>>16u)&1u);
    u1 a2_17 = (u1)((a2>>17u)&1u), R_17 = (u1)((Rv>>17u)&1u), l_17 = (u1)((lhs>>17u)&1u);
    u1 a2_18 = (u1)((a2>>18u)&1u), R_18 = (u1)((Rv>>18u)&1u), l_18 = (u1)((lhs>>18u)&1u);
    u1 a2_19 = (u1)((a2>>19u)&1u), R_19 = (u1)((Rv>>19u)&1u), l_19 = (u1)((lhs>>19u)&1u);
    u1 a2_20 = (u1)((a2>>20u)&1u), R_20 = (u1)((Rv>>20u)&1u), l_20 = (u1)((lhs>>20u)&1u);
    u1 a2_21 = (u1)((a2>>21u)&1u), R_21 = (u1)((Rv>>21u)&1u), l_21 = (u1)((lhs>>21u)&1u);
    u1 a2_22 = (u1)((a2>>22u)&1u), R_22 = (u1)((Rv>>22u)&1u), l_22 = (u1)((lhs>>22u)&1u);
    u1 a2_23 = (u1)((a2>>23u)&1u), R_23 = (u1)((Rv>>23u)&1u), l_23 = (u1)((lhs>>23u)&1u);
    u1 a2_24 = (u1)((a2>>24u)&1u), R_24 = (u1)((Rv>>24u)&1u), l_24 = (u1)((lhs>>24u)&1u);
    u1 a2_25 = (u1)((a2>>25u)&1u), R_25 = (u1)((Rv>>25u)&1u), l_25 = (u1)((lhs>>25u)&1u);
    u1 a2_26 = (u1)((a2>>26u)&1u), R_26 = (u1)((Rv>>26u)&1u), l_26 = (u1)((lhs>>26u)&1u);
    u1 a2_27 = (u1)((a2>>27u)&1u), R_27 = (u1)((Rv>>27u)&1u), l_27 = (u1)((lhs>>27u)&1u);
    u1 a2_28 = (u1)((a2>>28u)&1u), R_28 = (u1)((Rv>>28u)&1u), l_28 = (u1)((lhs>>28u)&1u);
    u1 a2_29 = (u1)((a2>>29u)&1u), R_29 = (u1)((Rv>>29u)&1u), l_29 = (u1)((lhs>>29u)&1u);
    u1 a2_30 = (u1)((a2>>30u)&1u), R_30 = (u1)((Rv>>30u)&1u), l_30 = (u1)((lhs>>30u)&1u);
    u1 a2_31 = (u1)((a2>>31u)&1u), R_31 = (u1)((Rv>>31u)&1u), l_31 = (u1)((lhs>>31u)&1u);
    for (u32 a3_0 = 0u; a3_0 < 2u; a3_0++) {
      u1 va_0 = (u1)a3_0;
      u1 t0 = (u1)(va_0 & a2_0);
      u1 t1 = (u1)(t0 ^ va_0);
      u1 t2 = (u1)(t1 ^ R_0);
      u1 t3 = (u1)(((u1)(va_0^1u)) & R_0);
      u1 t4 = (u1)(t2 & l_0);
      AU_ADD(s3_g1, 5ULL); AU_ADD(s3_dec, 1ULL);
      if (!t4) continue;
      u1 t5 = (u1)(l_1 ^ va_0);
      u1 t6 = (u1)(((u1)(t5^1u)) & va_0);
      u1 t7 = (u1)(((u1)(t5^1u)) | a2_1);
      u1 t8 = (u1)(t7 ^ l_1);
      u1 t9 = (u1)(R_1 ^ t3);
      u1 t10 = (u1)(t8 ^ t9);
      u1 t11 = (u1)(l_1 ^ R_1);
      u1 t12 = (u1)(((u1)(t11^1u)) & t9);
      u1 t13 = (u1)(R_1 ^ t12);
      AU_ADD(s3_g1, 9ULL); AU_ADD(s3_dec, 1ULL);
      if (!t10) continue;
      for (u32 a3_2 = 0u; a3_2 < 2u; a3_2++) {
        u1 va_2 = (u1)a3_2;
        u1 t15 = (u1)(va_2 | t6);
        u1 t16 = (u1)(a2_2 ^ va_2);
        u1 t17 = (u1)(t16 ^ a2_1);
        u1 t18 = (u1)(a2_1 ^ va_2);
        u1 t19 = (u1)(((u1)(t18^1u)) & ((u1)(t16^1u)));
        u1 t20 = (u1)(va_2 ^ t19);
        u1 t21 = (u1)(va_2 | a2_2);
        u1 t22 = (u1)(t21 ^ t17);
        u1 t23 = (u1)(R_2 ^ t13);
        u1 t24 = (u1)(t22 ^ t23);
        u1 t25 = (u1)(t17 ^ R_2);
        u1 t26 = (u1)(((u1)(t25^1u)) & t23);
        u1 t27 = (u1)(R_2 ^ t26);
        u1 t28 = (u1)(l_2 ^ l_1);
        u1 t29 = (u1)(t6 ^ t28);
        u1 t30 = (u1)(va_2 ^ l_2);
        u1 t31 = (u1)(t30 & t28);
        u1 t32 = (u1)(l_2 ^ t31);
        u1 t33 = (u1)(t24 & t29);
        AU_ADD(s3_g1, 19ULL); AU_ADD(s3_dec, 1ULL);
        if (!t33) continue;
        u1 t35 = (u1)(((u1)(t20^1u)) | a2_3);
        u1 t36 = (u1)(a2_3 ^ t15);
        u1 t37 = (u1)(R_3 ^ t27);
        u1 t38 = (u1)(t36 ^ t37);
        u1 t39 = (u1)(t15 ^ R_3);
        u1 t40 = (u1)(t39 & t37);
        u1 t41 = (u1)(R_3 ^ t40);
        u1 t42 = (u1)(l_3 ^ t32);
        u1 t43 = (u1)(t15 ^ t42);
        u1 t44 = (u1)(l_3 | t32);
        u1 t45 = (u1)(((u1)(t38^1u)) & t43);
        AU_ADD(s3_g1, 11ULL); AU_ADD(s3_dec, 1ULL);
        if (!t45) continue;
        for (u32 a3_4 = 0u; a3_4 < 2u; a3_4++) {
          u1 va_4 = (u1)a3_4;
          u1 t46 = (u1)(a2_4 ^ t35);
          u1 t47 = (u1)(t35 | a2_4);
          u1 t48 = (u1)(va_4 & a2_4);
          u1 t49 = (u1)(t48 ^ t46);
          u1 t50 = (u1)(R_4 ^ t41);
          u1 t51 = (u1)(t49 ^ t50);
          u1 t52 = (u1)(t46 ^ R_4);
          u1 t53 = (u1)(((u1)(t52^1u)) & t50);
          u1 t54 = (u1)(R_4 ^ t53);
          u1 t55 = (u1)(l_4 ^ t44);
          u1 t56 = (u1)(l_4 & t44);
          u1 t57 = (u1)(t51 & ((u1)(t55^1u)));
          AU_ADD(s3_g1, 12ULL); AU_ADD(s3_dec, 1ULL);
          if (!t57) continue;
          W2_LFSR_TICK(ctx, s3_l5_lfsr, s3_l5_blk, R39_W2_CAP_S3L5_BLK, s3_g1, s3_dec, s3_add32, s3_l5_t);
          u1 t58 = (u1)(a2_5 ^ va_4);
          u1 t59 = (u1)(t58 ^ t47);
          u1 t60 = (u1)(t47 ^ va_4);
          u1 t61 = (u1)(t47 | ((u1)(va_4^1u)));
          u1 t62 = (u1)(t60 & a2_5);
          u1 t63 = (u1)(t61 & t62);
          u1 t64 = (u1)(((u1)(t61^1u)) & ((u1)(t62^1u)));
          u1 t65 = (u1)(va_4 & a2_5);
          u1 t66 = (u1)(t65 ^ t59);
          u1 t67 = (u1)(R_5 ^ t54);
          u1 t68 = (u1)(t66 ^ t67);
          u1 t69 = (u1)(t59 ^ R_5);
          u1 t70 = (u1)(t69 & t67);
          u1 t71 = (u1)(R_5 ^ t70);
          u1 t72 = (u1)(l_5 ^ t56);
          u1 t73 = (u1)(va_4 ^ t72);
          u1 t74 = (u1)(va_4 ^ l_5);
          u1 t75 = (u1)(t74 & t72);
          u1 t76 = (u1)(l_5 ^ t75);
          u1 t77 = (u1)(((u1)(t68^1u)) & ((u1)(t73^1u)));
          AU_ADD(s3_g1, 20ULL); AU_ADD(s3_dec, 1ULL);
          if (!t77) continue;
          u1 t78 = (u1)(t63 ^ t64);
          u1 t80 = (u1)(t63 ^ a2_6);
          u1 t81 = (u1)(((u1)(t78^1u)) & t80);
          u1 t82 = (u1)(t63 ^ t81);
          u1 t83 = (u1)(((u1)(va_4^1u)) | a2_6);
          u1 t84 = (u1)(R_6 ^ t71);
          u1 t85 = (u1)(t83 ^ t84);
          u1 t86 = (u1)(R_6 | t71);
          u1 t87 = (u1)(l_6 ^ t76);
          u1 t88 = (u1)(l_6 | t76);
          u1 t89 = (u1)(t85 & ((u1)(t87^1u)));
          AU_ADD(s3_g1, 11ULL); AU_ADD(s3_dec, 1ULL);
          if (!t89) continue;
          u1 t91 = (u1)(t82 | a2_7);
          u1 t92 = (u1)(R_7 ^ t86);
          u1 t93 = (u1)(a2_7 ^ t92);
          u1 t94 = (u1)(R_7 | t86);
          u1 t95 = (u1)(l_7 ^ t88);
          u1 t96 = (u1)(l_7 | t88);
          u1 t97 = (u1)(t93 & ((u1)(t95^1u)));
          AU_ADD(s3_g1, 7ULL); AU_ADD(s3_dec, 1ULL);
          if (!t97) continue;
          u1 t98 = (u1)(l_8 ^ t96);
          u1 t99 = (u1)(a2_8 ^ t98);
          u1 t100 = (u1)(t99 ^ t91);
          u1 t101 = (u1)(t91 ^ t98);
          u1 t102 = (u1)(t91 | ((u1)(t98^1u)));
          u1 t103 = (u1)(t101 & a2_8);
          u1 t104 = (u1)(t102 & t103);
          u1 t105 = (u1)(((u1)(t102^1u)) & ((u1)(t103^1u)));
          u1 t106 = (u1)(t98 & a2_8);
          u1 t107 = (u1)(t106 ^ t100);
          u1 t108 = (u1)(R_8 ^ t94);
          u1 t109 = (u1)(t107 ^ t108);
          u1 t110 = (u1)(t100 ^ R_8);
          u1 t111 = (u1)(t110 & t108);
          u1 t112 = (u1)(R_8 ^ t111);
          u1 t113 = (u1)(t96 & t98);
          u1 t114 = (u1)(l_8 ^ t113);
          AU_ADD(s3_g1, 17ULL); AU_ADD(s3_dec, 1ULL);
          if (!((u1)(t109^1u))) continue;
          u1 t115 = (u1)(t104 ^ t105);
          u1 t116 = (u1)(a2_9 ^ t115);
          u1 t117 = (u1)(t104 ^ a2_9);
          u1 t118 = (u1)(((u1)(t115^1u)) & t117);
          u1 t119 = (u1)(t104 ^ t118);
          u1 t120 = (u1)(((u1)(t98^1u)) | a2_9);
          u1 t121 = (u1)(t120 ^ t116);
          u1 t122 = (u1)(R_9 ^ t112);
          u1 t123 = (u1)(t121 ^ t122);
          u1 t124 = (u1)(t116 ^ R_9);
          u1 t125 = (u1)(((u1)(t124^1u)) & t122);
          u1 t126 = (u1)(R_9 ^ t125);
          u1 t127 = (u1)(l_9 ^ t114);
          u1 t128 = (u1)(t98 ^ t127);
          u1 t129 = (u1)(l_9 | t114);
          u1 t130 = (u1)(t123 & t128);
          AU_ADD(s3_g1, 16ULL); AU_ADD(s3_dec, 1ULL);
          if (!t130) continue;
          for (u32 a3_10 = 0u; a3_10 < 2u; a3_10++) {
            u1 va_10 = (u1)a3_10;
            u1 t132 = (u1)(va_10 & ((u1)(t98^1u)));
            u1 t133 = (u1)(a2_10 ^ va_10);
            u1 t134 = (u1)(t133 ^ t119);
            u1 t135 = (u1)(t119 ^ va_10);
            u1 t136 = (u1)(((u1)(t135^1u)) & ((u1)(t133^1u)));
            u1 t137 = (u1)(va_10 ^ t136);
            u1 t138 = (u1)(va_10 | a2_10);
            u1 t139 = (u1)(t138 ^ t134);
            u1 t140 = (u1)(R_10 ^ t126);
            u1 t141 = (u1)(t139 ^ t140);
            u1 t142 = (u1)(t134 ^ R_10);
            u1 t143 = (u1)(((u1)(t142^1u)) & t140);
            u1 t144 = (u1)(R_10 ^ t143);
            u1 t145 = (u1)(l_10 ^ t129);
            u1 t146 = (u1)(t98 ^ t145);
            u1 t147 = (u1)(va_10 ^ l_10);
            u1 t148 = (u1)(t147 & t145);
            u1 t149 = (u1)(l_10 ^ t148);
            u1 t150 = (u1)(t141 & t146);
            AU_ADD(s3_g1, 19ULL); AU_ADD(s3_dec, 1ULL);
            if (!t150) continue;
            W2_LFSR_TICK(ctx, s3_l11_lfsr, s3_l11_blk, R39_W2_CAP_S3L11_BLK, s3_g1, s3_dec, s3_add32, s3_l11_t);
            u1 t152 = (u1)(((u1)(va_10^1u)) | t132);
            u1 t153 = (u1)(a2_11 ^ va_10);
            u1 t154 = (u1)(t153 ^ t137);
            u1 t155 = (u1)(((u1)(t136^1u)) & t153);
            u1 t156 = (u1)(va_10 ^ t155);
            u1 t157 = (u1)(((u1)(va_10^1u)) & a2_11);
            u1 t158 = (u1)(t157 ^ t154);
            u1 t159 = (u1)(R_11 ^ t144);
            u1 t160 = (u1)(t158 ^ t159);
            u1 t161 = (u1)(t154 ^ R_11);
            u1 t162 = (u1)(((u1)(t161^1u)) & t159);
            u1 t163 = (u1)(R_11 ^ t162);
            u1 t164 = (u1)(l_11 ^ t149);
            u1 t165 = (u1)(va_10 ^ t164);
            u1 t166 = (u1)(va_10 ^ l_11);
            u1 t167 = (u1)(((u1)(t166^1u)) & t164);
            u1 t168 = (u1)(l_11 ^ t167);
            u1 t169 = (u1)(t160 & t165);
            AU_ADD(s3_g1, 18ULL); AU_ADD(s3_dec, 1ULL);
            if (!t169) continue;
            u1 t170 = (u1)(l_12 ^ t168);
            u1 t172 = (u1)(t170 & t152);
            u1 t173 = (u1)(a2_12 ^ t170);
            u1 t174 = (u1)(t173 ^ t156);
            u1 t175 = (u1)(t156 ^ t170);
            u1 t176 = (u1)(((u1)(t175^1u)) & ((u1)(t173^1u)));
            u1 t177 = (u1)(t170 ^ t176);
            u1 t178 = (u1)(t170 | a2_12);
            u1 t179 = (u1)(t178 ^ t174);
            u1 t180 = (u1)(R_12 ^ t163);
            u1 t181 = (u1)(t179 ^ t180);
            u1 t182 = (u1)(t174 ^ R_12);
            u1 t183 = (u1)(((u1)(t182^1u)) & t180);
            u1 t184 = (u1)(R_12 ^ t183);
            u1 t185 = (u1)(t168 & t170);
            u1 t186 = (u1)(l_12 ^ t185);
            AU_ADD(s3_g1, 16ULL); AU_ADD(s3_dec, 1ULL);
            if (!t181) continue;
            u1 t187 = (u1)(a2_13 ^ t172);
            u1 t188 = (u1)(t187 ^ t177);
            u1 t189 = (u1)(t177 ^ t172);
            u1 t190 = (u1)(t189 & ((u1)(t187^1u)));
            u1 t191 = (u1)(t172 ^ t190);
            u1 t192 = (u1)(t172 | a2_13);
            u1 t193 = (u1)(t192 ^ t188);
            u1 t194 = (u1)(R_13 ^ t184);
            u1 t195 = (u1)(t193 ^ t194);
            u1 t196 = (u1)(t188 ^ R_13);
            u1 t197 = (u1)(t196 & t194);
            u1 t198 = (u1)(R_13 ^ t197);
            u1 t199 = (u1)(l_13 ^ t186);
            u1 t200 = (u1)(t172 ^ t199);
            u1 t201 = (u1)(t172 ^ l_13);
            u1 t202 = (u1)(t201 & t199);
            u1 t203 = (u1)(l_13 ^ t202);
            u1 t204 = (u1)(((u1)(t195^1u)) & t200);
            AU_ADD(s3_g1, 18ULL); AU_ADD(s3_dec, 1ULL);
            if (!t204) continue;
            u1 t205 = (u1)(a2_14 ^ t191);
            u1 t206 = (u1)(((u1)(t191^1u)) & a2_14);
            u1 t207 = (u1)(R_14 ^ t198);
            u1 t208 = (u1)(t191 ^ t207);
            u1 t209 = (u1)(t205 ^ R_14);
            u1 t210 = (u1)(((u1)(t209^1u)) & t207);
            u1 t211 = (u1)(R_14 ^ t210);
            u1 t212 = (u1)(l_14 ^ t203);
            u1 t213 = (u1)(l_14 & t203);
            u1 t214 = (u1)(t172 & t208);
            u1 t215 = (u1)(t214 & ((u1)(t212^1u)));
            AU_ADD(s3_g1, 11ULL); AU_ADD(s3_dec, 1ULL);
            if (!t215) continue;
            for (u32 a3_15 = 0u; a3_15 < 2u; a3_15++) {
              u1 va_15 = (u1)a3_15;
              u1 t216 = (u1)(a2_15 ^ va_15);
              u1 t217 = (u1)(t216 ^ t206);
              u1 t218 = (u1)(t206 ^ va_15);
              u1 t219 = (u1)(((u1)(t218^1u)) & ((u1)(t216^1u)));
              u1 t220 = (u1)(va_15 ^ t219);
              u1 t221 = (u1)(((u1)(t220^1u)) & ((u1)(t217^1u)));
              u1 t222 = (u1)(t220 & t217);
              u1 t223 = (u1)(va_15 | a2_15);
              u1 t224 = (u1)(t223 ^ va_15);
              u1 t225 = (u1)(R_15 ^ t211);
              u1 t226 = (u1)(t224 ^ t225);
              u1 t227 = (u1)(va_15 ^ R_15);
              u1 t228 = (u1)(((u1)(t227^1u)) & t225);
              u1 t229 = (u1)(R_15 ^ t228);
              u1 t230 = (u1)(l_15 ^ t213);
              u1 t231 = (u1)(va_15 ^ l_15);
              u1 t232 = (u1)(t231 & t230);
              u1 t233 = (u1)(l_15 ^ t232);
              u1 t234 = (u1)(t226 & t230);
              AU_ADD(s3_g1, 19ULL); AU_ADD(s3_dec, 1ULL);
              if (!t234) continue;
              W2_LFSR_TICK(ctx, s3_l16_lfsr, s3_l16_blk, R39_W2_CAP_S3L16_BLK, s3_g1, s3_dec, s3_add32, s3_l16_t);
              for (u32 a3_16 = 0u; a3_16 < 2u; a3_16++) {
                u1 va_16 = (u1)a3_16;
                u1 t235 = (u1)(va_16 | va_15);
                u1 t236 = (u1)(va_16 ^ va_15);
                u1 t237 = (u1)(a2_16 ^ va_16);
                u1 t238 = (u1)(t221 ^ t222);
                u1 t240 = (u1)(((u1)(t222^1u)) | t221);
                u1 t241 = (u1)(t238 ^ va_16);
                u1 t242 = (u1)(((u1)(t241^1u)) & ((u1)(t237^1u)));
                u1 t243 = (u1)(va_16 ^ t242);
                u1 t244 = (u1)(t240 & ((u1)(t243^1u)));
                u1 t245 = (u1)(((u1)(t240^1u)) & t243);
                u1 t246 = (u1)(va_16 & a2_16);
                u1 t247 = (u1)(t246 ^ t236);
                u1 t248 = (u1)(R_16 ^ t229);
                u1 t249 = (u1)(t247 ^ t248);
                u1 t250 = (u1)(t236 ^ R_16);
                u1 t251 = (u1)(((u1)(t250^1u)) & t248);
                u1 t252 = (u1)(R_16 ^ t251);
                u1 t253 = (u1)(l_16 ^ t233);
                u1 t254 = (u1)(va_15 ^ t253);
                u1 t255 = (u1)(va_16 ^ l_16);
                u1 t256 = (u1)(t255 & t253);
                u1 t257 = (u1)(l_16 ^ t256);
                u1 t258 = (u1)(t249 & t254);
                AU_ADD(s3_g1, 23ULL); AU_ADD(s3_dec, 1ULL);
                if (!t258) continue;
                W2_LFSR_TICK(ctx, s3_l17_lfsr, s3_l17_blk, R39_W2_CAP_S3L17_BLK, s3_g1, s3_dec, s3_add32, s3_l17_t);
                for (u32 a3_17 = 0u; a3_17 < 2u; a3_17++) {
                  u1 va_17 = (u1)a3_17;
                  u1 t259 = (u1)(va_17 & t235);
                  u1 t261 = (u1)(t244 ^ t245);
                  u1 t262 = (u1)(a2_17 ^ t261);
                  u1 t263 = (u1)(t244 ^ a2_17);
                  u1 t264 = (u1)(((u1)(t261^1u)) & t263);
                  u1 t265 = (u1)(t244 ^ t264);
                  u1 t266 = (u1)(va_17 & a2_17);
                  u1 t267 = (u1)(t266 ^ t262);
                  u1 t268 = (u1)(R_17 ^ t252);
                  u1 t269 = (u1)(t267 ^ t268);
                  u1 t270 = (u1)(t262 ^ R_17);
                  u1 t271 = (u1)(((u1)(t270^1u)) & t268);
                  u1 t272 = (u1)(R_17 ^ t271);
                  u1 t273 = (u1)(l_17 ^ t257);
                  u1 t274 = (u1)(l_17 & t257);
                  u1 t275 = (u1)(t269 & ((u1)(t273^1u)));
                  AU_ADD(s3_g1, 16ULL); AU_ADD(s3_dec, 1ULL);
                  if (!t275) continue;
                  W2_LFSR_TICK(ctx, s3_l18_lfsr, s3_l18_blk, R39_W2_CAP_S3L18_BLK, s3_g1, s3_dec, s3_add32, s3_l18_t);
                  u1 t276 = (u1)(a2_18 ^ t259);
                  u1 t277 = (u1)(t276 ^ t265);
                  u1 t278 = (u1)(t265 ^ t259);
                  u1 t279 = (u1)(((u1)(t278^1u)) & ((u1)(t276^1u)));
                  u1 t280 = (u1)(t259 ^ t279);
                  u1 t281 = (u1)(((u1)(t280^1u)) & ((u1)(t277^1u)));
                  u1 t282 = (u1)(t280 & t277);
                  u1 t283 = (u1)(t259 & a2_18);
                  u1 t284 = (u1)(R_18 ^ t272);
                  u1 t285 = (u1)(t283 ^ t284);
                  u1 t286 = (u1)(R_18 | t272);
                  u1 t287 = (u1)(l_18 ^ t274);
                  u1 t288 = (u1)(t259 ^ t287);
                  u1 t289 = (u1)(t259 ^ l_18);
                  u1 t290 = (u1)(t289 & t287);
                  u1 t291 = (u1)(l_18 ^ t290);
                  u1 t292 = (u1)(t285 & t288);
                  AU_ADD(s3_g1, 17ULL); AU_ADD(s3_dec, 1ULL);
                  if (!t292) continue;
                  for (u32 a3_19 = 0u; a3_19 < 2u; a3_19++) {
                    u1 va_19 = (u1)a3_19;
                    u1 t293 = (u1)(va_19 & t259);
                    u1 t294 = (u1)(va_19 ^ t259);
                    u1 t295 = (u1)(t281 ^ t282);
                    u1 t297 = (u1)(((u1)(t282^1u)) | t281);
                    u1 t298 = (u1)(t295 & a2_19);
                    u1 t299 = (u1)(t297 & t298);
                    u1 t300 = (u1)(((u1)(t297^1u)) & ((u1)(t298^1u)));
                    u1 t301 = (u1)(va_19 | a2_19);
                    u1 t302 = (u1)(t301 ^ t294);
                    u1 t303 = (u1)(R_19 ^ t286);
                    u1 t304 = (u1)(t302 ^ t303);
                    u1 t305 = (u1)(t294 ^ R_19);
                    u1 t306 = (u1)(t305 & t303);
                    u1 t307 = (u1)(R_19 ^ t306);
                    u1 t308 = (u1)(l_19 ^ t291);
                    u1 t309 = (u1)(l_19 | t291);
                    u1 t310 = (u1)(((u1)(t304^1u)) & ((u1)(t308^1u)));
                    AU_ADD(s3_g1, 17ULL); AU_ADD(s3_dec, 1ULL);
                    if (!t310) continue;
                    W2_LFSR_TICK(ctx, s3_l20_lfsr, s3_l20_blk, R39_W2_CAP_S3L20_BLK, s3_g1, s3_dec, s3_add32, s3_l20_t);
                    u1 t311 = (u1)(a2_20 ^ t293);
                    u1 t312 = (u1)(t299 ^ t300);
                    u1 t313 = (u1)(t311 ^ t312);
                    u1 t314 = (u1)(((u1)(t300^1u)) | t299);
                    u1 t315 = (u1)(t312 ^ t293);
                    u1 t316 = (u1)(t315 & t311);
                    u1 t317 = (u1)(t293 ^ t316);
                    u1 t318 = (u1)(t314 & t317);
                    u1 t319 = (u1)(((u1)(t314^1u)) & ((u1)(t317^1u)));
                    u1 t320 = (u1)(((u1)(t293^1u)) & a2_20);
                    u1 t321 = (u1)(t320 ^ t313);
                    u1 t322 = (u1)(R_20 ^ t307);
                    u1 t323 = (u1)(t321 ^ t322);
                    u1 t324 = (u1)(t313 ^ R_20);
                    u1 t325 = (u1)(t324 & t322);
                    u1 t326 = (u1)(R_20 ^ t325);
                    u1 t327 = (u1)(l_20 ^ t309);
                    u1 t328 = (u1)(t293 ^ t327);
                    u1 t329 = (u1)(t293 ^ l_20);
                    u1 t330 = (u1)(((u1)(t329^1u)) & t327);
                    u1 t331 = (u1)(l_20 ^ t330);
                    u1 t332 = (u1)(((u1)(t323^1u)) & t328);
                    AU_ADD(s3_g1, 22ULL); AU_ADD(s3_dec, 1ULL);
                    if (!t332) continue;
                    u1 t333 = (u1)(l_21 ^ t331);
                    u1 t334 = (u1)(t318 ^ t319);
                    u1 t335 = (u1)(a2_21 ^ t334);
                    u1 t336 = (u1)(((u1)(t319^1u)) | t318);
                    u1 t337 = (u1)(t334 & a2_21);
                    u1 t338 = (u1)(t336 & t337);
                    u1 t339 = (u1)(((u1)(t336^1u)) & ((u1)(t337^1u)));
                    u1 t340 = (u1)(t333 & a2_21);
                    u1 t341 = (u1)(t340 ^ t335);
                    u1 t342 = (u1)(R_21 ^ t326);
                    u1 t343 = (u1)(t341 ^ t342);
                    u1 t344 = (u1)(t335 ^ R_21);
                    u1 t345 = (u1)(t344 & t342);
                    u1 t346 = (u1)(R_21 ^ t345);
                    u1 t347 = (u1)(l_21 & t331);
                    AU_ADD(s3_g1, 15ULL); AU_ADD(s3_dec, 1ULL);
                    if (!((u1)(t343^1u))) continue;
                    u1 t348 = (u1)(l_22 ^ t347);
                    u1 t349 = (u1)(t338 ^ t339);
                    u1 t351 = (u1)(t338 ^ a2_22);
                    u1 t352 = (u1)(((u1)(t349^1u)) & t351);
                    u1 t353 = (u1)(t338 ^ t352);
                    u1 t354 = (u1)(t348 & a2_22);
                    u1 t355 = (u1)(t354 ^ t348);
                    u1 t356 = (u1)(R_22 ^ t346);
                    u1 t357 = (u1)(t355 ^ t356);
                    u1 t358 = (u1)(t348 ^ R_22);
                    u1 t359 = (u1)(t358 & t356);
                    u1 t360 = (u1)(R_22 ^ t359);
                    u1 t361 = (u1)(l_22 & t347);
                    AU_ADD(s3_g1, 13ULL); AU_ADD(s3_dec, 1ULL);
                    if (!((u1)(t357^1u))) continue;
                    for (u32 a3_23 = 0u; a3_23 < 2u; a3_23++) {
                      u1 va_23 = (u1)a3_23;
                      u1 t362 = (u1)(va_23 | t348);
                      u1 t363 = (u1)(a2_23 ^ t353);
                      u1 t364 = (u1)(t353 & a2_23);
                      u1 t366 = (u1)(((u1)(t364^1u)) & ((u1)(t363^1u)));
                      u1 t367 = (u1)(va_23 | a2_23);
                      u1 t368 = (u1)(t367 ^ t363);
                      u1 t369 = (u1)(R_23 ^ t360);
                      u1 t370 = (u1)(t368 ^ t369);
                      u1 t371 = (u1)(t363 ^ R_23);
                      u1 t372 = (u1)(((u1)(t371^1u)) & t369);
                      u1 t373 = (u1)(R_23 ^ t372);
                      u1 t374 = (u1)(l_23 ^ t361);
                      u1 t376 = (u1)(t370 & t374);
                      AU_ADD(s3_g1, 13ULL); AU_ADD(s3_dec, 1ULL);
                      if (!t376) continue;
                      W2_LFSR_TICK(ctx, s3_l24_lfsr, s3_l24_blk, R39_W2_CAP_S3L24_BLK, s3_g1, s3_dec, s3_add32, s3_l24_t);
                      u1 t377 = (u1)(va_23 | t362);
                      u1 t378 = (u1)(a2_24 ^ va_23);
                      u1 t379 = (u1)(t378 ^ t366);
                      u1 t380 = (u1)(t366 ^ va_23);
                      u1 t381 = (u1)(((u1)(t366^1u)) | ((u1)(va_23^1u)));
                      u1 t382 = (u1)(((u1)(t380^1u)) & a2_24);
                      u1 t383 = (u1)(t381 & t382);
                      u1 t384 = (u1)(((u1)(t381^1u)) & ((u1)(t382^1u)));
                      u1 t385 = (u1)(va_23 | a2_24);
                      u1 t386 = (u1)(t385 ^ t379);
                      u1 t387 = (u1)(R_24 ^ t373);
                      u1 t388 = (u1)(t386 ^ t387);
                      u1 t389 = (u1)(t379 ^ R_24);
                      u1 t390 = (u1)(((u1)(t389^1u)) & t387);
                      u1 t391 = (u1)(R_24 ^ t390);
                      u1 t392 = (u1)(va_23 ^ l_24);
                      u1 t394 = (u1)(t388 & t392);
                      AU_ADD(s3_g1, 17ULL); AU_ADD(s3_dec, 1ULL);
                      if (!t394) continue;
                      u1 t395 = (u1)(((u1)(va_23^1u)) | t377);
                      u1 t396 = (u1)(t383 ^ t384);
                      u1 t398 = (u1)(t383 ^ a2_25);
                      u1 t399 = (u1)(((u1)(t396^1u)) & t398);
                      u1 t400 = (u1)(t383 ^ t399);
                      u1 t401 = (u1)(((u1)(va_23^1u)) | a2_25);
                      u1 t402 = (u1)(R_25 ^ t391);
                      u1 t403 = (u1)(t401 ^ t402);
                      u1 t404 = (u1)(R_25 | t391);
                      u1 t405 = (u1)(t403 & l_25);
                      AU_ADD(s3_g1, 10ULL); AU_ADD(s3_dec, 1ULL);
                      if (!t405) continue;
                      u1 t406 = (u1)(a2_26 ^ t395);
                      u1 t407 = (u1)(t406 ^ t400);
                      u1 t408 = (u1)(t400 ^ t395);
                      u1 t409 = (u1)(((u1)(t408^1u)) & ((u1)(t406^1u)));
                      u1 t410 = (u1)(t395 ^ t409);
                      u1 t411 = (u1)(t395 & a2_26);
                      u1 t412 = (u1)(t411 ^ t407);
                      u1 t413 = (u1)(R_26 ^ t404);
                      u1 t414 = (u1)(t412 ^ t413);
                      u1 t415 = (u1)(t407 ^ R_26);
                      u1 t416 = (u1)(((u1)(t415^1u)) & t413);
                      u1 t417 = (u1)(R_26 ^ t416);
                      u1 t418 = (u1)(t395 ^ l_26);
                      u1 t420 = (u1)(t395 & t414);
                      u1 t421 = (u1)(t420 & t418);
                      AU_ADD(s3_g1, 15ULL); AU_ADD(s3_dec, 1ULL);
                      if (!t421) continue;
                      u1 t423 = (u1)(((u1)(t410^1u)) & a2_27);
                      u1 t424 = (u1)(R_27 ^ t417);
                      u1 t425 = (u1)(R_27 | t417);
                      u1 t426 = (u1)(t424 & ((u1)(l_27^1u)));
                      AU_ADD(s3_g1, 4ULL); AU_ADD(s3_dec, 1ULL);
                      if (!t426) continue;
                      u1 t427 = (u1)(a2_28 ^ t423);
                      u1 t428 = (u1)(t423 | a2_28);
                      u1 t429 = (u1)(t428 & ((u1)(t427^1u)));
                      u1 t431 = (u1)(R_28 ^ t425);
                      u1 t432 = (u1)(t427 ^ t431);
                      u1 t433 = (u1)(t427 ^ R_28);
                      u1 t434 = (u1)(t433 & t431);
                      u1 t435 = (u1)(R_28 ^ t434);
                      u1 t436 = (u1)(l_28 ^ l_27);
                      u1 t437 = (u1)(l_28 | l_27);
                      u1 t438 = (u1)(t432 & t436);
                      AU_ADD(s3_g1, 11ULL); AU_ADD(s3_dec, 1ULL);
                      if (!t438) continue;
                      u1 t439 = (u1)(a2_29 ^ t429);
                      u1 t440 = (u1)(t429 | a2_29);
                      u1 t441 = (u1)(t440 & ((u1)(t439^1u)));
                      u1 t443 = (u1)(R_29 ^ t435);
                      u1 t444 = (u1)(t429 ^ t443);
                      u1 t445 = (u1)(t439 ^ R_29);
                      u1 t446 = (u1)(t445 & t443);
                      u1 t447 = (u1)(R_29 ^ t446);
                      u1 t448 = (u1)(l_29 ^ t437);
                      u1 t449 = (u1)(l_29 & t437);
                      u1 t450 = (u1)(((u1)(t444^1u)) & ((u1)(t448^1u)));
                      AU_ADD(s3_g1, 11ULL); AU_ADD(s3_dec, 1ULL);
                      if (!t450) continue;
                      u1 t451 = (u1)(a2_30 ^ t441);
                      u1 t452 = (u1)(t441 | a2_30);
                      u1 t453 = (u1)(t452 & ((u1)(t451^1u)));
                      u1 t455 = (u1)(R_30 ^ t447);
                      u1 t456 = (u1)(t441 ^ t455);
                      u1 t457 = (u1)(t451 ^ R_30);
                      u1 t458 = (u1)(t457 & t455);
                      u1 t459 = (u1)(R_30 ^ t458);
                      u1 t460 = (u1)(l_30 ^ t449);
                      u1 t462 = (u1)(((u1)(t456^1u)) & t460);
                      AU_ADD(s3_g1, 10ULL); AU_ADD(s3_dec, 1ULL);
                      if (!t462) continue;
                      u1 t463 = (u1)(a2_31 ^ t453);
                      u1 t466 = (u1)(l_31 ^ t463);
                      u1 t467 = (u1)(((u1)(l_31^1u)) & a2_31);
                      u1 t468 = (u1)(t467 ^ l_31);
                      u1 t469 = (u1)(R_31 ^ t459);
                      u1 t470 = (u1)(t468 ^ t469);
                      u1 t471 = (u1)(((u1)(t466^1u)) & t470);
                      AU_ADD(s3_g1, 7ULL); AU_ADD(s3_dec, 1ULL);
                      if (!t471) continue;
                      w2_s3_on_sol(ctx, cl, d, w2, a2, (((((((((((((((((((((((((((((u32)va_0) | ((u32)((u1)(t5^1u)) << 1u)) | ((u32)va_2 << 2u)) | 8u) | ((u32)va_4 << 4u)) | ((u32)va_4 << 5u)) | ((u32)((u1)(va_4^1u)) << 6u)) | ((u32)t98 << 8u)) | ((u32)((u1)(t98^1u)) << 9u)) | ((u32)va_10 << 10u)) | ((u32)((u1)(va_10^1u)) << 11u)) | ((u32)t170 << 12u)) | ((u32)t172 << 13u)) | ((u32)va_15 << 15u)) | ((u32)va_16 << 16u)) | ((u32)va_17 << 17u)) | ((u32)t259 << 18u)) | ((u32)va_19 << 19u)) | ((u32)((u1)(t293^1u)) << 20u)) | ((u32)t333 << 21u)) | ((u32)t348 << 22u)) | ((u32)va_23 << 23u)) | ((u32)va_23 << 24u)) | ((u32)((u1)(va_23^1u)) << 25u)) | ((u32)t395 << 26u)) | 268435456u) | 536870912u) | ((u32)((u1)(l_31^1u)) << 31u)), gp_id, fam_id);
                      if (ctx->found || ctx->abort_sw) return;
                    }
                  }
                }
              }
            }
          }
        }
      }
    }
}

/* ---- Stage-2 bitsliced primitives (exact u8/u4/u2 gate accounting) ---- */
static inline u8 w2_gx(u8 a, u8 b, int W) { if(W==8)AU_ADD(s2_g8,1); else if(W==4)AU_ADD(s2_g4,1); else AU_ADD(s2_g2,1); return (u8)((a^b)&((1u<<W)-1u)); }
static inline u8 w2_ga(u8 a, u8 b, int W) { if(W==8)AU_ADD(s2_g8,1); else if(W==4)AU_ADD(s2_g4,1); else AU_ADD(s2_g2,1); return (u8)((a&b)&((1u<<W)-1u)); }
static inline u8 w2_go(u8 a, u8 b, int W) { if(W==8)AU_ADD(s2_g8,1); else if(W==4)AU_ADD(s2_g4,1); else AU_ADD(s2_g2,1); return (u8)((a|b)&((1u<<W)-1u)); }
static inline u8 w2_gn(u8 a, int W)       { return (u8)((~a)&((1u<<W)-1u)); }
static inline u8 w2_gb(u1 b, int W)       { return (u8)(b?((1u<<W)-1u):0u); }
static inline u1 w2_x1(u1 a, u1 b)        { AU_ADD(s2_g1,1); return (u1)(a^b); }
static inline u1 w2_a1(u1 a, u1 b)        { AU_ADD(s2_g1,1); return (u1)(a&b); }
static inline u1 w2_o1(u1 a, u1 b)        { AU_ADD(s2_g1,1); return (u1)(a|b); }
static inline u1 w2_n1(u1 a)              { return (u1)(a^1u); }
static inline void w2_ha1(u1 a, u1 b, u1 *s, u1 *co) { *s=w2_x1(a,b); *co=w2_a1(a,b); }
static inline void w2_fa1_r(u1 a, u1 r, u1 ci, u1 *s, u1 *co) {
    u1 x = w2_x1(a, ci); *s = w2_x1(x, r); *co = w2_x1(a, w2_a1(x, w2_x1(a, r)));
}
static inline void w2_fa1_r_c(u1 a, u1 r, u1 ci, u1 *co) {
    *co = w2_x1(r, w2_a1(w2_x1(a, r), w2_x1(ci, r)));
}
static inline void w2_faW_r(u8 a, u1 r, u8 ci, u8 *s, u8 *co, int W) {
    u8 rm = w2_gb(r, W), x = w2_gx(a, ci, W);
    *s = w2_gx(x, rm, W); *co = w2_gx(a, w2_ga(x, w2_gx(a, rm, W), W), W);
}
static inline void w2_faW_r_k(u8 a, u1 rk, u8 ci, u8 *s, u8 *co, int W) {
    u8 x = w2_gx(a, ci, W);
    if (rk) { *s = w2_gn(x, W); *co = w2_go(a, ci, W); }
    else    { *s = x;           *co = w2_ga(a, ci, W); }
}
static inline void w2_faW_r_ck(u8 a, u1 rk, u8 ci, u8 *co, int W) {
    *co = rk ? w2_go(a, ci, W) : w2_ga(a, ci, W);
}
static inline void w2_faW_cr(u8 a, u1 r, u1 ci, u8 *s, u8 *co, int W) {
    u1 p = w2_x1(r, ci), q = w2_a1(r, ci);
    u8 pm = w2_gb(p, W), qm = w2_gb(q, W);
    *s = w2_gx(a, pm, W); *co = w2_go(qm, w2_ga(pm, a, W), W);
}
static inline u32 w2_step22(u32 x, u32 delta, int tz) {
    for (int i = tz + 1; i < 22; i++) AU_ADD(s2_g1, 2ULL);
    return (x + delta) & 0x3fffffu;
}

typedef struct {
    u1 cw[32];
    u1 u0, u1b, u2, u3, c4;
    u8 u4_8, u5_8, u6_8, u7_8, u8_8, c9_8;
    u8 u4_r0, u5_r0, u6_r0, u7_r0, u8_r0, c9_r0;
    u8 u4_x_u8_8, u5_x_u7_8, u6_x_u8_8;
    u8 u4_x_u8_r0, u5_x_u7_r0, u6_x_u8_r0;
    u32 cw2;
} w2_cu_t;

static inline void w2_prep_cu_all(u32 cw2, u1 is_f01, w2_cu_t *c) {
    c->cw2 = cw2;
    for (u32 i = 0u; i < 32u; i++) c->cw[i] = (u1)((cw2 >> i) & 1u);
    u1 nb[9]; for (u32 i = 0u; i < 9u; i++) nb[i] = w2_n1(c->cw[i]);
    u1 ci = 1u;
    w2_fa1_r(1u, nb[0], ci, &c->u0, &ci);
    w2_fa1_r(0u, nb[1], ci, &c->u1b, &ci);
    w2_fa1_r(0u, nb[2], ci, &c->u2, &ci);
    w2_fa1_r(1u, nb[3], ci, &c->u3, &ci);
    c->c4 = ci;
    u8 co4, co5, c6, c7, lo8, hi8, loc, hic;
    w2_faW_cr(0xau, nb[4], ci, &c->u4_8, &co4, 4);
    w2_faW_r(0xcu, nb[5], co4, &c->u5_8, &co5, 4);
    if (nb[6]) { c->u6_8 = co5; c6 = 0xfu; } else { c->u6_8 = w2_gn(co5, 4); c6 = co5; }
    /* F0_0: b7=0; F0_1 (+0x80): b7=1 (exact 1.000x lane shift by +128 mod 512!) */
    if (!is_f01) {
        if (nb[7]) { c->u7_8 = w2_gn(c6, 4); c7 = c6; } else { c->u7_8 = c6; c7 = 0u; }
    } else {
        if (nb[7]) { c->u7_8 = c6; c7 = 0xfu; } else { c->u7_8 = w2_gn(c6, 4); c7 = c6; }
    }
    if (nb[8]) { lo8 = w2_gn(c7, 4); loc = c7; hi8 = c7; hic = 0xfu; }
    else       { lo8 = c7; loc = 0u; hi8 = w2_gn(c7, 4); hic = c7; }
    c->u4_8 = (u8)(c->u4_8 | (c->u4_8 << 4));
    c->u5_8 = (u8)(c->u5_8 | (c->u5_8 << 4));
    c->u6_8 = (u8)(c->u6_8 | (c->u6_8 << 4));
    c->u7_8 = (u8)(c->u7_8 | (c->u7_8 << 4));
    c->u8_8 = (u8)(lo8 | (hi8 << 4));
    c->c9_8 = w2_gn((u8)(loc | (hic << 4)), 8);
    c->u4_x_u8_8 = w2_gx(c->u4_8, c->u8_8, 8);
    c->u5_x_u7_8 = w2_gx(c->u5_8, c->u7_8, 8);
    c->u6_x_u8_8 = w2_gx(c->u6_8, c->u8_8, 8);

    u1 u4s, c5, u5s, c6s;
    w2_ha1(nb[4], ci, &u4s, &c5);
    u1 x5 = w2_x1(nb[5], c5); u5s = w2_n1(x5); c6s = w2_o1(nb[5], c5);
    c->u4_r0 = w2_gb(u4s, 4); c->u5_r0 = w2_gb(u5s, 4);
    u8 co6, co7, rc9;
    w2_faW_cr(0xau, nb[6], c6s, &c->u6_r0, &co6, 4);
    if (!is_f01) {
        if (nb[7]) { c->u7_r0 = w2_gn(co6, 4); co7 = co6; } else { c->u7_r0 = co6; co7 = 0u; }
    } else {
        if (nb[7]) { c->u7_r0 = co6; co7 = 0xfu; } else { c->u7_r0 = w2_gn(co6, 4); co7 = co6; }
    }
    w2_faW_r(0xcu, nb[8], co7, &c->u8_r0, &rc9, 4);
    c->c9_r0 = w2_gn(rc9, 4);
    c->u4_x_u8_r0 = w2_gx(c->u4_r0, c->u8_r0, 4);
    c->u5_x_u7_r0 = w2_gx(c->u5_r0, c->u7_r0, 4);
    c->u6_x_u8_r0 = w2_gx(c->u6_r0, c->u8_r0, 4);
}

typedef struct {
    w2_ctx_t *ctx;
    const w2_claw_t *cl;
    u8 fid, m3, dtp, gp_id, fam_id;
} w2_s2c_t;

static inline void w2_finish_lane(const w2_cu_t *cu, const w2_s2c_t *s2, u32 d, u32 cp0_d, u1 is33, u1 u14b,
                                  u1 u4, u1 u5, u1 u6, u1 u7, u1 u8b, u1 u9, u1 u10,
                                  u1 u11, u1 u12, u1 u13, u1 u15, u1 u16, u1 u17,
                                  u1 u18, u1 u19, u1 u20, u1 u21,
                                  u1 z7, u1 z8, u1 z9, u1 z10, u1 z11, u1 z12, u1 z13,
                                  u1 z15, u1 z16, u1 z17) {
    w2_ctx_t *ctx = s2->ctx;
    W2_LFSR_TICK(ctx, s2_fin_lfsr, s2_fin_blk, R39_W2_CAP_S2FIN_BLK, s2_g1, s2_dec, s2_add32, s2_fin_t);
    u1 ca14 = (s2->m3 == 0u) ? (u1)(cu->cw[13] & u13) : (u1)(cu->cw[13] | u13);
    u1 c15;
    u1 d17 = (u1)((s2->fid >> 1u) & 1u), d23 = (u1)(s2->fid & 1u);
    AU_ADD(s2_g1, 1ULL);
    w2_fa1_r_c(u14b, cu->cw[14], ca14, &c15);
    u1 c16, c17, c18, c19, c20, a15, a16, a17, a18, a19;
    w2_fa1_r(u15, cu->cw[15], c15, &a15, &c16);
    w2_fa1_r(u16, cu->cw[16], c16, &a16, &c17);
    w2_fa1_r(u17, cu->cw[17], c17, &a17, &c18);
    if (!d17 && a17 && !(a15 && a16)) { AU_ADD(s2_g1, 3ULL); AU_ADD(s2_dec, 1ULL); return; }
    w2_fa1_r(u18, cu->cw[18], c18, &a18, &c19);
    w2_fa1_r(u19, cu->cw[19], c19, &a19, &c20);
    u1 ok19 = d17 ? (u1)(((u1)!(a18 & a19)) & (a17 | (a15 & a16)))
                  : (u1)(((u1)!a17) | (a15 & a16 & (u1)!(a18 & a19)));
    AU_ADD(s2_g1, 5ULL); AU_ADD(s2_dec, 1ULL);
    if (!ok19) return;
    W2_LFSR_TICK(ctx, s2_o19_lfsr, s2_o19_blk, R39_W2_CAP_S2O19_BLK, s2_g1, s2_dec, s2_add32, s2_o19_t);
    u1 u22 = w2_x1(w2_x1(cu->u1b, u18), z15);
    u1 u23 = w2_x1(w2_x1(cu->u2,  u19), z16);
    u1 u24 = w2_x1(w2_x1(cu->u3,  u20), z17);
    u1 u25 = w2_x1(w2_x1(u10, z7), u14b);
    u1 c21, c22, c23, c24, c25, a21, a22, a23, a24;
    w2_fa1_r_c(u20, cu->cw[20], c20, &c21);
    w2_fa1_r(u21, cu->cw[21], c21, &a21, &c22);
    w2_fa1_r(u22, cu->cw[22], c22, &a22, &c23);
    w2_fa1_r(u23, cu->cw[23], c23, &a23, &c24);
    w2_fa1_r(u24, cu->cw[24], c24, &a24, &c25);
    u1 a25, c26;
    w2_fa1_r(u25, cu->cw[25], c25, &a25, &c26);
    u1 ok24 = d23 ? (u1)!((a22 & (a23 | a24)) | (a23 & a24))
                  : (u1)((a22 ^ a24) & (u1)!(a23 & a24));
    AU_ADD(s2_g1, 4ULL); AU_ADD(s2_dec, 1ULL);
    if (a25 || !ok24) return;
    W2_LFSR_TICK(ctx, s2_o24_lfsr, s2_o24_blk, R39_W2_CAP_S2O24_BLK, s2_g1, s2_dec, s2_add32, s2_o24_t);
    u1 u26 = w2_x1(w2_x1(z8, u15), u11);
    u1 u27 = w2_x1(w2_x1(z9, u16), u12);
    u1 u28 = w2_x1(w2_x1(z10, u17), u13);
    u1 c27, c28, a28;
    w2_fa1_r_c(u26, cu->cw[26], c26, &c27);
    w2_fa1_r_c(u27, cu->cw[27], c27, &c28);
    a28 = w2_x1(w2_x1(u28, cu->cw[28]), c28);
    AU_ADD(s2_dec, 1ULL);
    if (a28 != (u1)(1u - s2->dtp)) return;
    W2_LFSR_TICK(ctx, s2_a28_lfsr, s2_a28_blk, R39_W2_CAP_S2A28_BLK, s2_g1, s2_dec, s2_add32, s2_a28_t);
    u1 ok_ak = (u1)(((u1)!is33) | ((u1)!a21)), ok_bk = (u1)(is33 | ((u1)!a21));
    AU_ADD(s2_g1, 2ULL /* ok_ak + ok_bk */);
    u1 u29 = w2_x1(w2_x1(z11, u18), u14b);
    u1 u30 = w2_x1(w2_x1(z12, u19), u15);
    u1 u31 = w2_x1(w2_x1(z13, u20), u16);
    u32 w2 = ((u32)cu->u0) | ((u32)cu->u1b<<1) | ((u32)cu->u2<<2) | ((u32)cu->u3<<3)
           | ((u32)u4<<4) | ((u32)u5<<5) | ((u32)u6<<6) | ((u32)u7<<7)
           | ((u32)u8b<<8) | ((u32)u9<<9) | ((u32)u10<<10)
           | ((u32)u11<<11) | ((u32)u12<<12) | ((u32)u13<<13) | ((u32)u14b<<14)
           | ((u32)u15<<15) | ((u32)u16<<16) | ((u32)u17<<17)
           | ((u32)u18<<18) | ((u32)u19<<19) | ((u32)u20<<20) | ((u32)u21<<21)
           | ((u32)u22<<22) | ((u32)u23<<23) | ((u32)u24<<24) | ((u32)u25<<25)
           | ((u32)u26<<26) | ((u32)u27<<27) | ((u32)u28<<28)
           | ((u32)u29<<29) | ((u32)u30<<30) | ((u32)u31<<31);
    u32 sy = w2_s0(w2);
    u32 w10_ak = cp0_d - sy;
    AU_ADD(s2_g1, 64ULL); AU_ADD(s2_add32, 1ULL);
    u1 p_ak = 0u, p_bk = 0u;
    AU_ADD(s2_g1, 9ULL /* dw10(8) + ok_ak(1) */); AU_ADD(s2_dec, 1ULL);
    if (ok_ak && w2_dw10_ok(w10_ak)) p_ak = 1u;
    u32 w10_bk = w10_ak - R39_PAIR_STEP;
    if (ok_bk) { AU_ADD(s2_g1, 28ULL /* tz=21 sub(22) + dw10(6) */); AU_ADD(s2_dec, 1ULL); if (w2_dw10_ok(w10_bk)) p_bk = 1u; }
    AU_ADD(s2_dec, 1ULL);
    if (p_ak || p_bk) {
        W2_LFSR_TICK(ctx, s2_s3p_lfsr, s2_s3p_blk, R39_W2_CAP_S2S3P_BLK, s2_g1, s2_dec, s2_add32, s2_s3p_t);
        u32 a2 = w2 + cu->cw2; AU_ADD(s2_add32, 1ULL);
        if (p_ak) {
            AU_ADD(s2_add32, 1ULL); AU_ADD(s2_dec, 1ULL);
            if (!(((w10_ak + a2) >> 30u) & 1u)) {
                w2_stage3_check(ctx, s2->cl, d, w2, a2, s2->gp_id, s2->fam_id);
                if (ctx->found || ctx->abort_sw) return;
            }
        }
        if (p_bk) {
            AU_ADD(s2_add32, 1ULL); AU_ADD(s2_dec, 1ULL);
            if (!(((w10_bk + a2) >> 30u) & 1u)) {
                w2_stage3_check(ctx, s2->cl, d - R39_PAIR_STEP, w2, a2, s2->gp_id, s2->fam_id);
            }
        }
    }
}

static inline void w2_drain_ok(const w2_cu_t *cu, const w2_s2c_t *s2,
                               const u1 r0[22], const u1 r1[22],
                               u32 d0, u32 d1, u32 cp0_d0, u32 cp0_d1,
                               u1 is33, u1 u14b, u1 do_dt1, u8 ok_mask,
                               u8 u4v, u8 u5v, u8 u6v, u8 u7v, u8 u8v, u8 u9v, u8 u10v,
                               u8 u11, u8 u12, u8 u13, u8 u15, u8 u16, u8 u17,
                               u8 u18, u8 u19, u8 u20, u8 u21,
                               u8 z7, u8 z8, u8 z9, u8 z10_0, u8 z10_1,
                               u8 z15x, u8 z16x, u8 z17x, u8 c11_0, u8 c11_1, u8 c14) {
    w2_ctx_t *ctx = s2->ctx;
    W2_LFSR_TICK(ctx, s2_okab_lfsr, s2_okab_blk, R39_W2_CAP_S2OKAB_BLK, s2_g1, s2_dec, s2_add32, s2_okab_t);
    u1 r10_z = w2_n1(r0[10]);
    #define W2_DOK_LANE(LN) do { \
        W2_LFSR_TICK(ctx, s2_dokl_lfsr, s2_dokl_blk, R39_W2_CAP_S2DOKL_BLK, s2_g1, s2_dec, s2_add32, s2_dokl_t); \
        u32 ln = (LN); \
        u1 bu11=(u1)((u11>>ln)&1u), bu12=(u1)((u12>>ln)&1u), bu13=(u1)((u13>>ln)&1u), bc14=(u1)((c14>>ln)&1u); \
        u1 bc11_0=(u1)((c11_0>>ln)&1u), bz11_0, bz12_0, bz13_0, cy; \
        w2_fa1_r(bu11, r0[11], bc11_0, &bz11_0, &cy); \
        w2_fa1_r(bu12, r0[12], cy,     &bz12_0, &cy); \
        w2_fa1_r(bu13, r0[13], cy,     &bz13_0, &cy); \
        u1 hit0 = (u1)(cy == bc14); AU_ADD(s2_dec, 1ULL); \
        if (hit0) { \
            w2_finish_lane(cu, s2, d0, cp0_d0, is33, u14b, \
                           (u1)((u4v>>ln)&1u),(u1)((u5v>>ln)&1u),(u1)((u6v>>ln)&1u),(u1)((u7v>>ln)&1u), \
                           (u1)((u8v>>ln)&1u),(u1)((u9v>>ln)&1u),(u1)((u10v>>ln)&1u), \
                           bu11,bu12,bu13,(u1)((u15>>ln)&1u),(u1)((u16>>ln)&1u),(u1)((u17>>ln)&1u), \
                           (u1)((u18>>ln)&1u),(u1)((u19>>ln)&1u),(u1)((u20>>ln)&1u),(u1)((u21>>ln)&1u), \
                           (u1)((z7>>ln)&1u),(u1)((z8>>ln)&1u),(u1)((z9>>ln)&1u),(u1)((z10_0>>ln)&1u), \
                           bz11_0,bz12_0,bz13_0,(u1)((z15x>>ln)&1u),(u1)((z16x>>ln)&1u),(u1)((z17x>>ln)&1u)); \
            if (ctx->found || ctx->abort_sw) return; \
        } \
        if (do_dt1) { \
            u1 bc11_1=(u1)((c11_1>>ln)&1u), bz11_1, bz12_1, bz13_1, hit1; \
            AU_ADD(s2_dec, 1ULL); \
            if (r10_z && (bc11_1 == bc11_0)) { bz11_1=bz11_0; bz12_1=bz12_0; bz13_1=bz13_0; hit1=hit0; } \
            else { \
                w2_fa1_r(bu11, r1[11], bc11_1, &bz11_1, &cy); \
                w2_fa1_r(bu12, r1[12], cy,     &bz12_1, &cy); \
                w2_fa1_r(bu13, r1[13], cy,     &bz13_1, &cy); \
                hit1 = (u1)(cy == bc14); AU_ADD(s2_dec, 1ULL); \
            } \
            if (hit1) { \
                w2_finish_lane(cu, s2, d1, cp0_d1, w2_n1(is33), u14b, \
                               (u1)((u4v>>ln)&1u),(u1)((u5v>>ln)&1u),(u1)((u6v>>ln)&1u),(u1)((u7v>>ln)&1u), \
                               (u1)((u8v>>ln)&1u),(u1)((u9v>>ln)&1u),(u1)((u10v>>ln)&1u), \
                               bu11,bu12,bu13,(u1)((u15>>ln)&1u),(u1)((u16>>ln)&1u),(u1)((u17>>ln)&1u), \
                               (u1)((u18>>ln)&1u),(u1)((u19>>ln)&1u),(u1)((u20>>ln)&1u),(u1)((u21>>ln)&1u), \
                               (u1)((z7>>ln)&1u),(u1)((z8>>ln)&1u),(u1)((z9>>ln)&1u),(u1)((z10_1>>ln)&1u), \
                               bz11_1,bz12_1,bz13_1,(u1)((z15x>>ln)&1u),(u1)((z16x>>ln)&1u),(u1)((z17x>>ln)&1u)); \
                if (ctx->found || ctx->abort_sw) return; \
            } \
        } \
    } while (0)
    AU_ADD(s2_dec, 3ULL);
    if (ok_mask & 7u) {
        AU_ADD(s2_dec, 3ULL);
        if (ok_mask & 1u) W2_DOK_LANE(0u);
        if (ok_mask & 2u) W2_DOK_LANE(1u);
        if (ok_mask & 4u) W2_DOK_LANE(2u);
    }
    if (ok_mask & 0x38u) {
        AU_ADD(s2_dec, 3ULL);
        if (ok_mask & 8u)  W2_DOK_LANE(3u);
        if (ok_mask & 16u) W2_DOK_LANE(4u);
        if (ok_mask & 32u) W2_DOK_LANE(5u);
    }
    if (ok_mask & 0xc0u) {
        AU_ADD(s2_dec, 2ULL);
        if (ok_mask & 64u)  W2_DOK_LANE(6u);
        if (ok_mask & 128u) W2_DOK_LANE(7u);
    }
    #undef W2_DOK_LANE
}

/* CSE-optimized A/B pair ok12 & ok13 (saves 4 full vector ops per pair: _p12/_ca13/_p13/_ok13 shared!) */
#define W2_OK12_13_ONE(CW12, CW13, u12, u13x, ca12, t12, t13, W, OUT) do { \
    u8 _p12 = w2_gx((u12), (ca12), (W)); \
    u8 _ok12 = ((u1)((CW12) ^ (t12))) ? _p12 : w2_gn(_p12, (W)); \
    u8 _ca13; w2_faW_r_ck((u12), (CW12), (ca12), &_ca13, (W)); \
    u8 _p13 = w2_gx((u13x), _ca13, (W)); \
    u8 _ok13 = ((u1)((CW13) ^ (t13))) ? _p13 : w2_gn(_p13, (W)); \
    (OUT) = w2_ga(_ok12, _ok13, (W)); \
} while (0)

#define W2_OK12_13_ONE_CONST(CW12, CW13, u12, u13x, ca12_is_1, t12, t13, W, OUT) do { \
    u8 _ok12 = ((u1)((CW12) ^ (t12) ^ (ca12_is_1))) ? (u12) : w2_gn((u12), (W)); \
    u8 _p13; \
    if ((CW12) == (ca12_is_1)) { \
        _p13 = (ca12_is_1) ? w2_gn((u13x), (W)) : (u13x); \
    } else { \
        _p13 = w2_gx((u13x), (u12), (W)); \
    } \
    u8 _ok13 = ((u1)((CW13) ^ (t13))) ? _p13 : w2_gn(_p13, (W)); \
    (OUT) = w2_ga(_ok12, _ok13, (W)); \
} while (0)

#define W2_OK12_13_PAIR(CW12, CW13, u12, u13a, ca12, t12, t13, W, OUT_A, OUT_B) do { \
    u8 _p12 = w2_gx((u12), (ca12), (W)); \
    u8 _ok12 = ((u1)((CW12) ^ (t12))) ? _p12 : w2_gn(_p12, (W)); \
    u8 _ca13; w2_faW_r_ck((u12), (CW12), (ca12), &_ca13, (W)); \
    u8 _p13 = w2_gx((u13a), _ca13, (W)); \
    u8 _ok13a = ((u1)((CW13) ^ (t13))) ? _p13 : w2_gn(_p13, (W)); \
    (OUT_A) = w2_ga(_ok12, _ok13a, (W)); \
    (OUT_B) = w2_ga(_ok12, w2_gn(_ok13a, (W)), (W)); \
} while (0)

#define W2_OK12_13_PAIR_CONST(CW12, CW13, u12, u13a, ca12_is_1, t12, t13, W, OUT_A, OUT_B) do { \
    u8 _ok12 = ((u1)((CW12) ^ (t12) ^ (ca12_is_1))) ? (u12) : w2_gn((u12), (W)); \
    u8 _p13, _ok13a; \
    if ((CW12) == (ca12_is_1)) { \
        _p13 = (ca12_is_1) ? w2_gn((u13a), (W)) : (u13a); \
    } else { \
        _p13 = w2_gx((u13a), (u12), (W)); \
    } \
    _ok13a = ((u1)((CW13) ^ (t13))) ? _p13 : w2_gn(_p13, (W)); \
    (OUT_A) = w2_ga(_ok12, _ok13a, (W)); \
    (OUT_B) = w2_ga(_ok12, w2_gn(_ok13a, (W)), (W)); \
} while (0)

/* CSE-optimized W2_RUN_U14B_BODY:
 *   - z17_B = ~z17_A (0 ops!), cy18_B = R17 ? (~u17_0|cy17_A) : (~u17_0&cy17_A) (1 op!)
 *   - u13_B = ~u13_A (0 ops!), shared ok12/ca13/p13/ok13 between A & B!
 *   - sum14==0/2 folds z15, cy16 (and z16, cy17 on 25%) to 0 ops!
 *   - cw10 folds c11_a0=1 (if cw10=1) or c11_a1=0 (if cw10=0) -> 0 ops ca12 & constant _ok12/_ca13! */
/* v6e: collapsed 64x W2_RUN_U14B_BODY/W2_DEF_U14B_PAIR_CW into 1x w2_run_u14b_pair() (~-382 KiB x86_64 -O2 .text!). */
static inline void w2_run_u14b_pair(const w2_cu_t *cu, const w2_s2c_t *s2, u32 cw113,
                                    const u1 r0[22], const u1 r1[22], u1 dt_valid,
                                    u32 d0, u32 d1, u32 cp0_d0, u32 cp0_d1,
                                    u8 u4v, u8 u5v, u8 u6v, u8 u7v, u8 u8v, u8 u9v,
                                    u8 u10_0, u8 u10_1, u8 c11_a0, u8 c11_a1,
                                    u8 u15_0, u8 u16_0, u8 u17_00, u8 u18, u8 u19, u8 u20,
                                    u8 u21_0, u8 u21_1, u8 c14_00, u8 c18_0,
                                    u8 p18, u8 P20, u8 P210,
                                    u8 u11_b, u8 u12_b, u8 u13_b,
                                    u8 z7, u8 z8, u8 z9,
                                    u8 z10_b0_d0, u8 z10_b0_d1, u8 z10_b1_d0, u8 z10_b1_d1,
                                    u8 c11_b0_d0, u8 c11_b0_d1, u8 c11_b1_d0, u8 c11_b1_d1, int W) {
    u1 R15 = r0[15], R16 = r0[16], R17 = r0[17];
    u1 CW11 = (u1)(cw113 & 1u), CW12 = (u1)((cw113 >> 1u) & 1u), CW13 = (u1)((cw113 >> 2u) & 1u);
    u1 cw10_k = cu->cw[10];
    AU_ADD(s2_dec, 6ULL);
    for (u1 u14b = 0u; u14b < 2u; u14b++) {
        u8 c18 = u14b ? w2_gn(c18_0, W) : c18_0;
        u8 u15 = u14b ? w2_gx(u15_0, p18, W) : u15_0;
        u8 u16 = u14b ? w2_gx(u16_0, P20, W) : u16_0;
        u8 u17_0 = u14b ? w2_gx(u17_00, P210, W) : u17_00;
        u8 c14_0 = u14b ? w2_gn(w2_gx(c14_00, P210, W), W) : c14_00;
        u1 sum14 = (u1)(u14b + r0[14]);
        u1 t12 = (u1)((2u - s2->m3) & 1u), t13 = (u1)(((2u - s2->m3) >> 1u) & 1u);
        u8 u17_1 = w2_gn(u17_0, W), c14_1 = w2_gn(c14_0, W);
        u8 z15_A, cy16_A, z16_A, cy17_A, z17_A, cy18_A, cy18_B;
        if (sum14 == 0u) {
            z15_A = R15 ? w2_gn(u15, W) : u15;
            if (!R15) { z16_A = R16 ? w2_gn(u16, W) : u16; cy17_A = R16 ? u16 : 0u; }
            else      { w2_faW_r_k(u16, R16, u15, &z16_A, &cy17_A, W); }
        } else if (sum14 == 2u) {
            z15_A = R15 ? u15 : w2_gn(u15, W);
            if (R15) { z16_A = R16 ? u16 : w2_gn(u16, W); cy17_A = R16 ? w2_gb(1u, W) : u16; }
            else     { w2_faW_r_k(u16, R16, u15, &z16_A, &cy17_A, W); }
        } else {
            w2_faW_r_k(u15, R15, c14_0, &z15_A, &cy16_A, W);
            w2_faW_r_k(u16, R16, cy16_A, &z16_A, &cy17_A, W);
        }
        if (sum14 == 0u && !R15 && !R16) {
            z17_A = R17 ? w2_gn(u17_0, W) : u17_0;
            cy18_A = R17 ? u17_0 : 0u;
            cy18_B = R17 ? u17_1 : 0u;
        } else if (sum14 == 2u && R15 && R16) {
            z17_A = R17 ? u17_0 : w2_gn(u17_0, W);
            cy18_A = R17 ? w2_gb(1u, W) : u17_0;
            cy18_B = R17 ? w2_gb(1u, W) : u17_1;
        } else {
            w2_faW_r_k(u17_0, R17, cy17_A, &z17_A, &cy18_A, W);
            cy18_B = R17 ? w2_go(u17_1, cy17_A, W) : w2_ga(u17_1, cy17_A, W);
        }
        u8 z17_B = w2_gn(z17_A, W);
        u8 u11_A = w2_gx(u11_b, z15_A, W), u12_A = w2_gx(u12_b, z16_A, W);
        u8 u13_A = w2_gx(u13_b, z17_A, W), u13_B = w2_gn(u13_A, W);
        u8 ok_c18_A = w2_gn(w2_gx(cy18_A, c18, W), W);
        u8 ok_c18_B = w2_gn(w2_gx(cy18_B, c18, W), W);
        u8 _oa0, _ob0;
        if (cw10_k) {
            if (CW11) { W2_OK12_13_PAIR_CONST(CW12, CW13, u12_A, u13_A, 1u, t12, t13, W, _oa0, _ob0); }
            else      { W2_OK12_13_PAIR(CW12, CW13, u12_A, u13_A, u11_A, t12, t13, W, _oa0, _ob0); }
        } else {
            u8 ca12_0; w2_faW_r_ck(u11_A, CW11, c11_a0, &ca12_0, W);
            W2_OK12_13_PAIR(CW12, CW13, u12_A, u13_A, ca12_0, t12, t13, W, _oa0, _ob0);
        }
        u8 ok_A_b0 = w2_ga(ok_c18_A, _oa0, W), ok_B_b0 = w2_ga(ok_c18_B, _ob0, W);
        u8 _oa1, _ob1;
        if (!cw10_k) {
            if (!CW11) { W2_OK12_13_PAIR_CONST(CW12, CW13, u12_A, u13_A, 0u, t12, t13, W, _oa1, _ob1); }
            else       { W2_OK12_13_PAIR(CW12, CW13, u12_A, u13_A, u11_A, t12, t13, W, _oa1, _ob1); }
        } else {
            u8 ca12_1; w2_faW_r_ck(u11_A, CW11, c11_a1, &ca12_1, W);
            W2_OK12_13_PAIR(CW12, CW13, u12_A, u13_A, ca12_1, t12, t13, W, _oa1, _ob1);
        }
        if (sum14 != 1u) {
            u8 ok_A_b1 = w2_ga(ok_c18_A, _oa1, W), ok_B_b1 = w2_ga(ok_c18_B, _ob1, W);
            AU_ADD(s2_dec, 4ULL);
            if (ok_A_b0) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,0u,u14b,dt_valid,ok_A_b0,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u11_A,u12_A,u13_A,u15,u16,u17_0,u18,u19,u20,u21_0,z7,z8,z9,z10_b0_d0,z10_b0_d1,z15_A,z16_A,z17_A,c11_b0_d0,c11_b0_d1,c14_0); if(s2->ctx->found||s2->ctx->abort_sw)return; }
            if (ok_B_b0) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,1u,u14b,dt_valid,ok_B_b0,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u11_A,u12_A,u13_B,u15,u16,u17_1,u18,u19,u20,u21_0,z7,z8,z9,z10_b0_d0,z10_b0_d1,z15_A,z16_A,z17_B,c11_b0_d0,c11_b0_d1,c14_1); if(s2->ctx->found||s2->ctx->abort_sw)return; }
            if (ok_A_b1) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,0u,u14b,dt_valid,ok_A_b1,u4v,u5v,u6v,u7v,u8v,u9v,u10_1,u11_A,u12_A,u13_A,u15,u16,u17_0,u18,u19,u20,u21_1,z7,z8,z9,z10_b1_d0,z10_b1_d1,z15_A,z16_A,z17_A,c11_b1_d0,c11_b1_d1,c14_1); if(s2->ctx->found||s2->ctx->abort_sw)return; }
            if (ok_B_b1) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,1u,u14b,dt_valid,ok_B_b1,u4v,u5v,u6v,u7v,u8v,u9v,u10_1,u11_A,u12_A,u13_B,u15,u16,u17_1,u18,u19,u20,u21_1,z7,z8,z9,z10_b1_d0,z10_b1_d1,z15_A,z16_A,z17_B,c11_b1_d0,c11_b1_d1,c14_0); }
        } else {
            u8 ok_B_b1 = w2_ga(ok_c18_B, _ob1, W);
            AU_ADD(s2_dec, 2ULL);
            if (ok_A_b0) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,0u,u14b,dt_valid,ok_A_b0,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u11_A,u12_A,u13_A,u15,u16,u17_0,u18,u19,u20,u21_0,z7,z8,z9,z10_b0_d0,z10_b0_d1,z15_A,z16_A,z17_A,c11_b0_d0,c11_b0_d1,c14_0); if(s2->ctx->found||s2->ctx->abort_sw)return; }
            if (ok_B_b1) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,1u,u14b,dt_valid,ok_B_b1,u4v,u5v,u6v,u7v,u8v,u9v,u10_1,u11_A,u12_A,u13_B,u15,u16,u17_1,u18,u19,u20,u21_1,z7,z8,z9,z10_b1_d0,z10_b1_d1,z15_A,z16_A,z17_B,c11_b1_d0,c11_b1_d1,c14_0); if(s2->ctx->found||s2->ctx->abort_sw)return; }
            u8 p15 = R15 ? w2_gn(u15, W) : u15, p16 = R16 ? w2_gn(u16, W) : u16, P16 = w2_ga(p15, p16, W);
            u8 z15_C = w2_gn(z15_A, W), z16_C = w2_gx(z16_A, p15, W), cy17_C = w2_gx(cy17_A, P16, W);
            u8 z17_C, cy18_C, cy18_D;
            w2_faW_r_k(u17_1, R17, cy17_C, &z17_C, &cy18_C, W);
            cy18_D = R17 ? w2_go(u17_0, cy17_C, W) : w2_ga(u17_0, cy17_C, W);
            u8 z17_D = w2_gn(z17_C, W);
            u8 u11_C = w2_gn(u11_A, W), u12_C = w2_gx(u12_b, z16_C, W);
            u8 u13_C = w2_gx(u13_b, z17_C, W), u13_D = w2_gn(u13_C, W);
            u8 ok_c18_C = w2_gn(w2_gx(cy18_C, c18, W), W);
            u8 ok_c18_D = w2_gn(w2_gx(cy18_D, c18, W), W);
            u8 _oc0, _od1;
            if (cw10_k) {
                if (CW11) { W2_OK12_13_ONE_CONST(CW12, CW13, u12_C, u13_C, 1u, t12, t13, W, _oc0); }
                else      { W2_OK12_13_ONE(CW12, CW13, u12_C, u13_C, u11_C, t12, t13, W, _oc0); }
            } else {
                u8 ca12_C0; w2_faW_r_ck(u11_C, CW11, c11_a0, &ca12_C0, W);
                W2_OK12_13_ONE(CW12, CW13, u12_C, u13_C, ca12_C0, t12, t13, W, _oc0);
            }
            if (!cw10_k) {
                if (!CW11) { W2_OK12_13_ONE_CONST(CW12, CW13, u12_C, u13_D, 0u, t12, t13, W, _od1); }
                else       { W2_OK12_13_ONE(CW12, CW13, u12_C, u13_D, u11_C, t12, t13, W, _od1); }
            } else {
                u8 ca12_C1; w2_faW_r_ck(u11_C, CW11, c11_a1, &ca12_C1, W);
                W2_OK12_13_ONE(CW12, CW13, u12_C, u13_D, ca12_C1, t12, t13, W, _od1);
            }
            u8 ok_C_b0 = w2_ga(ok_c18_C, _oc0, W), ok_D_b1 = w2_ga(ok_c18_D, _od1, W);
            AU_ADD(s2_dec, 2ULL);
            if (ok_C_b0) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,1u,u14b,dt_valid,ok_C_b0,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u11_C,u12_C,u13_C,u15,u16,u17_1,u18,u19,u20,u21_0,z7,z8,z9,z10_b0_d0,z10_b0_d1,z15_C,z16_C,z17_C,c11_b0_d0,c11_b0_d1,c14_1); if(s2->ctx->found||s2->ctx->abort_sw)return; }
            if (ok_D_b1) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,0u,u14b,dt_valid,ok_D_b1,u4v,u5v,u6v,u7v,u8v,u9v,u10_1,u11_C,u12_C,u13_D,u15,u16,u17_0,u18,u19,u20,u21_1,z7,z8,z9,z10_b1_d0,z10_b1_d1,z15_C,z16_C,z17_D,c11_b1_d0,c11_b1_d1,c14_1); }
        }
        if (s2->ctx->found || s2->ctx->abort_sw) return;
    }
}

typedef struct { u1 z0, z1, z2, z3, c4; u8 z4, z5, z6, c7, u18, u19, u12_p, u5_z2, u6_z3, z5_u68; } w2_ot_pre_t;

static inline void w2_compute_ot_pre(const w2_cu_t *cu, const u1 r0_6[7],
                                     u8 u4v, u8 u5v, u8 u6v, u8 u7v, u8 u8v,
                                     u8 u4x8, u8 u5x7, u8 u6x8, int W, w2_ot_pre_t *op) {
    (void)u5x7;
    u1 cy;
    w2_fa1_r(cu->u0,  r0_6[0], 0u, &op->z0, &cy);
    w2_fa1_r(cu->u1b, r0_6[1], cy, &op->z1, &cy);
    w2_fa1_r(cu->u2,  r0_6[2], cy, &op->z2, &cy);
    w2_fa1_r(cu->u3,  r0_6[3], cy, &op->z3, &op->c4);
    u8 c8 = w2_gb(op->c4, W);
    w2_faW_r(u4v, r0_6[4], c8, &op->z4, &c8, W);
    w2_faW_r(u5v, r0_6[5], c8, &op->z5, &c8, W);
    w2_faW_r(u6v, r0_6[6], c8, &op->z6, &op->c7, W);
    op->u18   = w2_gx(u7v, w2_gb(w2_x1(op->z0, cu->u3), W), W);
    op->u19   = w2_gx(u4x8, w2_gb(op->z1, W), W);
    op->u12_p = w2_gx(w2_gx(w2_gx(w2_gb(cu->u2, W), op->u19, W), u8v, W), op->z5, W);
    op->u5_z2 = w2_gx(u5v, w2_gb(op->z2, W), W);
    op->u6_z3 = w2_gx(u6v, w2_gb(op->z3, W), W);
    op->z5_u68 = w2_gx(op->z5, u6x8, W);
}

static inline void w2_run_dt_dr(const w2_cu_t *cu, const w2_s2c_t *s2, u32 cw113, u1 is_j,
                                u32 r_o0, u32 d0, u32 cp0_d0, u32 cp0_d1,
                                u8 u4v, u8 u5v, u8 u6v, u8 u7v, u8 u8v, u8 c9v,
                                u8 u5x7, const w2_ot_pre_t *op, u8 z7, u8 z8, u8 c9z, int W) {
    w2_ctx_t *ctx = s2->ctx;
    u32 d1 = d0 + R39_DT_STEP;
    u1 r0[22]; for (u32 i = 0u; i < 22u; i++) r0[i] = (u1)((r_o0 >> i) & 1u);
    u1 dt_car = (u1)(r0[10] & r0[11] & r0[12] & r0[13]);
    AU_ADD(s2_g1, 3ULL); AU_ADD(s2_dec, 1ULL);
    u32 r_o1 = 0u;
    u1 r1[22];
    if (dt_car) {
        W2_LFSR_TICK(ctx, s2_dtc_lfsr, s2_dtc_blk, R39_W2_CAP_S2DTC_BLK, s2_g1, s2_dec, s2_add32, s2_dtc_t);
        r_o1 = w2_step22(r_o0, R39_DT_STEP, 10);
        for (u32 i = 0u; i < 22u; i++) r1[i] = (u1)((r_o1 >> i) & 1u);
    } else {
        for (u32 i = 0u; i < 22u; i++) r1[i] = r0[i];
        r1[10] = w2_n1(r0[10]);
        r1[11] = (u1)(r0[11] ^ r0[10]);
        r1[12] = (u1)(r0[12] ^ (r0[10] & r0[11]));
        r1[13] = (u1)(r0[13] ^ (r0[10] & r0[11] & r0[12]));
        AU_ADD(s2_g1, 5ULL);
    }
    u8 u15_b = w2_gx(w2_gx(z8, op->z4, W), u5x7, W);
    u8 u11_b = w2_gx(w2_gx(w2_gx(w2_gb(cu->u1b, W), op->u18, W), u7v, W), op->z4, W);
    u8 u12_b = op->u12_p;
    u8 u19 = op->u19;
    u8 z7_u4 = w2_gx(z7, u4v, W);
    u8 u17_pre = w2_gx(op->z6, u7v, W);
    u8 u13_pre = w2_gx(w2_gb(cu->u3, W), op->z6, W);
    u1 c14_u0r14 = w2_x1(cu->u0, r0[14]);
    u32 r180 = (u32)r0[18] | ((u32)r0[19] << 1u) | ((u32)r0[20] << 2u);
    u32 nb9 = is_j ? 1u : 2u;

    #define W2_DR_RUN_R18(R18, R19, R20, R_ARR0, R_ARR1, DTC, D0V, D1V, C0V, C1V, Z10_00, Z10_01, Z10_10, Z10_11, C11_00, C11_01, C11_10, C11_11, C14R) do { \
        u8 p18 = (R18) ? w2_gn(op->u18, W) : op->u18; \
        u8 p19 = (R19) ? w2_gn(u19, W) : u19; \
        u8 p20 = (R20) ? w2_gn(u20, W) : u20; \
        u8 P20 = w2_ga(p18, p19, W), P210 = w2_ga(P20, p20, W); \
        u8 c18_0 = w2_gx(w2_gx(u10_0, u21_0, W), w2_gx(z7_u4, p18, W), W); \
        u8 _cy19, z19_0, _cy20, z20_0, cy21; \
        w2_faW_r_ck(op->u18, (R18), c18_0, &_cy19, W); \
        w2_faW_r_k(u19, (R19), _cy19, &z19_0, &_cy20, W); \
        w2_faW_r_k(u20, (R20), _cy20, &z20_0, &cy21, W); \
        u8 z21_00 = w2_gx(w2_gx(u21_0, cy21, W), w2_gb((R_ARR0)[21], W), W); \
        u8 u15_0 = w2_gx(u15_b, z19_0, W), u16_0 = w2_gx(u16_b, z20_0, W); \
        u8 u17_00 = w2_gx(w2_gx(u17_b, (Z10_00), W), z21_00, W); \
        u8 c14_00 = w2_gx(w2_gx(w2_gb((C14R), W), u21_0, W), u17_00, W); \
        w2_run_u14b_pair(cu, s2, cw113, (R_ARR0), (R_ARR1), w2_n1(DTC), (D0V), (D1V), (C0V), (C1V), \
                         u4v, u5v, u6v, u7v, u8v, u9v, u10_0, u10_1, c11_a0, c11_a1, \
                         u15_0, u16_0, u17_00, op->u18, u19, u20, u21_0, u21_1, c14_00, c18_0, \
                         p18, P20, P210, u11_b, u12_b, u13_b, z7, z8, z9, \
                         (Z10_00), (Z10_01), (Z10_10), (Z10_11), \
                         (C11_00), (C11_01), (C11_10), (C11_11), W); \
        if (ctx->found || ctx->abort_sw) return; \
    } while (0)

    for (u32 b9 = 0u; b9 < nb9; b9++) {
        u8 u9v, c10;
        if (b9 == 0u) { u9v = cu->cw[9] ? w2_gn(c9v, W) : c9v; c10 = cu->cw[9] ? w2_gb(1u, W) : c9v; }
        else          { u9v = cu->cw[9] ? c9v : w2_gn(c9v, W); c10 = cu->cw[9] ? c9v : 0u; }
        u8 z9, c10z; w2_faW_r(u9v, r0[9], c9z, &z9, &c10z, W);
        u8 u20 = w2_gx(u9v, op->u5_z2, W);
        u8 u16_b = w2_gx(z9, op->z5_u68, W);
        u8 u17_b = w2_gx(u17_pre, u9v, W);
        u8 u13_b = w2_gx(u13_pre, w2_gx(u20, u9v, W), W);
        u8 u10_0 = cu->cw[10] ? w2_gn(c10, W) : c10, c11_a0 = cu->cw[10] ? w2_gb(1u, W) : c10;
        u8 u10_1 = w2_gn(u10_0, W), c11_a1 = cu->cw[10] ? c10 : 0u;
        u8 z10_b0_d0, c11_b0_d0; w2_faW_r(u10_0, r0[10], c10z, &z10_b0_d0, &c11_b0_d0, W);
        u8 z10_b0_d1 = w2_gn(z10_b0_d0, W), c11_b0_d1 = r0[10] ? w2_ga(u10_0, c10z, W) : w2_go(u10_0, c10z, W);
        u8 z10_b1_d0 = z10_b0_d1, z10_b1_d1 = z10_b0_d0;
        u8 c11_b1_d0 = r0[10] ? w2_go(u10_1, c10z, W) : w2_ga(u10_1, c10z, W);
        u8 c11_b1_d1 = r0[10] ? w2_ga(u10_1, c10z, W) : w2_go(u10_1, c10z, W);
        u8 u21_0 = w2_gx(u10_0, op->u6_z3, W), u21_1 = w2_gn(u21_0, W);
        AU_ADD(s2_dec, 3ULL);
        if (!(r180 & 4u)) {
            if (!(r180 & 2u)) { if (!(r180 & 1u)) W2_DR_RUN_R18(0u,0u,0u,r0,r1,dt_car,d0,d1,cp0_d0,cp0_d1,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,c14_u0r14); else W2_DR_RUN_R18(1u,0u,0u,r0,r1,dt_car,d0,d1,cp0_d0,cp0_d1,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,c14_u0r14); }
            else              { if (!(r180 & 1u)) W2_DR_RUN_R18(0u,1u,0u,r0,r1,dt_car,d0,d1,cp0_d0,cp0_d1,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,c14_u0r14); else W2_DR_RUN_R18(1u,1u,0u,r0,r1,dt_car,d0,d1,cp0_d0,cp0_d1,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,c14_u0r14); }
        } else {
            if (!(r180 & 2u)) { if (!(r180 & 1u)) W2_DR_RUN_R18(0u,0u,1u,r0,r1,dt_car,d0,d1,cp0_d0,cp0_d1,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,c14_u0r14); else W2_DR_RUN_R18(1u,0u,1u,r0,r1,dt_car,d0,d1,cp0_d0,cp0_d1,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,c14_u0r14); }
            else              { if (!(r180 & 1u)) W2_DR_RUN_R18(0u,1u,1u,r0,r1,dt_car,d0,d1,cp0_d0,cp0_d1,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,c14_u0r14); else W2_DR_RUN_R18(1u,1u,1u,r0,r1,dt_car,d0,d1,cp0_d0,cp0_d1,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,c14_u0r14); }
        }
    }
    if (dt_car) {
        u1 c14_u0r14_1 = w2_x1(cu->u0, r1[14]);
        u32 r180_1 = (u32)r1[18] | ((u32)r1[19] << 1u) | ((u32)r1[20] << 2u);
        for (u32 b9 = 0u; b9 < nb9; b9++) {
            u8 u9v, c10;
            if (b9 == 0u) { u9v = cu->cw[9] ? w2_gn(c9v, W) : c9v; c10 = cu->cw[9] ? w2_gb(1u, W) : c9v; }
            else          { u9v = cu->cw[9] ? c9v : w2_gn(c9v, W); c10 = cu->cw[9] ? c9v : 0u; }
            u8 z9, c10z; w2_faW_r(u9v, r1[9], c9z, &z9, &c10z, W);
            u8 u20 = w2_gx(u9v, op->u5_z2, W);
            u8 u16_b = w2_gx(z9, op->z5_u68, W);
            u8 u17_b = w2_gx(u17_pre, u9v, W);
            u8 u13_b = w2_gx(u13_pre, w2_gx(u20, u9v, W), W);
            u8 u10_0 = cu->cw[10] ? w2_gn(c10, W) : c10, c11_a0 = cu->cw[10] ? w2_gb(1u, W) : c10;
            u8 u10_1 = w2_gn(u10_0, W), c11_a1 = cu->cw[10] ? c10 : 0u;
            u8 z10_b0, c11_b0; w2_faW_r(u10_0, r1[10], c10z, &z10_b0, &c11_b0, W);
            u8 z10_b1 = w2_gn(z10_b0, W);
            u8 c11_b1 = r1[10] ? w2_go(u10_1, c10z, W) : w2_ga(u10_1, c10z, W);
            u8 u21_0 = w2_gx(u10_0, op->u6_z3, W), u21_1 = w2_gn(u21_0, W);
            AU_ADD(s2_dec, 3ULL);
            if (!(r180_1 & 4u)) {
                if (!(r180_1 & 2u)) { if (!(r180_1 & 1u)) W2_DR_RUN_R18(0u,0u,0u,r1,r1,1u,d1,d1,cp0_d1,cp0_d1,z10_b0,z10_b0,z10_b1,z10_b1,c11_b0,c11_b0,c11_b1,c11_b1,c14_u0r14_1); else W2_DR_RUN_R18(1u,0u,0u,r1,r1,1u,d1,d1,cp0_d1,cp0_d1,z10_b0,z10_b0,z10_b1,z10_b1,c11_b0,c11_b0,c11_b1,c11_b1,c14_u0r14_1); }
                else                { if (!(r180_1 & 1u)) W2_DR_RUN_R18(0u,1u,0u,r1,r1,1u,d1,d1,cp0_d1,cp0_d1,z10_b0,z10_b0,z10_b1,z10_b1,c11_b0,c11_b0,c11_b1,c11_b1,c14_u0r14_1); else W2_DR_RUN_R18(1u,1u,0u,r1,r1,1u,d1,d1,cp0_d1,cp0_d1,z10_b0,z10_b0,z10_b1,z10_b1,c11_b0,c11_b0,c11_b1,c11_b1,c14_u0r14_1); }
            } else {
                if (!(r180_1 & 2u)) { if (!(r180_1 & 1u)) W2_DR_RUN_R18(0u,0u,1u,r1,r1,1u,d1,d1,cp0_d1,cp0_d1,z10_b0,z10_b0,z10_b1,z10_b1,c11_b0,c11_b0,c11_b1,c11_b1,c14_u0r14_1); else W2_DR_RUN_R18(1u,0u,1u,r1,r1,1u,d1,d1,cp0_d1,cp0_d1,z10_b0,z10_b0,z10_b1,z10_b1,c11_b0,c11_b0,c11_b1,c11_b1,c14_u0r14_1); }
                else                { if (!(r180_1 & 1u)) W2_DR_RUN_R18(0u,1u,1u,r1,r1,1u,d1,d1,cp0_d1,cp0_d1,z10_b0,z10_b0,z10_b1,z10_b1,c11_b0,c11_b0,c11_b1,c11_b1,c14_u0r14_1); else W2_DR_RUN_R18(1u,1u,1u,r1,r1,1u,d1,d1,cp0_d1,cp0_d1,z10_b0,z10_b0,z10_b1,z10_b1,c11_b0,c11_b0,c11_b1,c11_b1,c14_u0r14_1); }
            }
        }
    }
    #undef W2_DR_RUN_R18
}

static inline void w2_sweep_claw(w2_ctx_t *ctx, const w2_claw_t *cl) {
    if (!w2_lt_u32_cap((u32)ctx->st->claws, R39_W2_CAP_CLAW)) { ctx->abort_sw = 1u; return; }
    ctx->st->claws++; AU_ADD(s2_add32, 1ULL); AU_ADD(s2_dec, 1ULL);
    AU_ADD(claws_by_f0[cl->is_f01 & 1u], 1ULL);
    w2_cu_t cu;
    w2_prep_cu_all(cl->cw2_p, cl->is_f01, &cu);
    u32 cw113 = (u32)cu.cw[11] | ((u32)cu.cw[12] << 1u) | ((u32)cu.cw[13] << 2u);
    AU_ADD(s2_add32, 3ULL);
    u32 r_a = (cl->cp0 + cl->cw2_p - ctx->sc->k10_c) & 0x3fffffu;
    u32 r_R1 = (r_a + W2_O18[0] + 0x1366ddu) & 0x3fffffu;
    u8 id6 = cl->id6;
    w2_s2c_t s2;
    s2.ctx = ctx; s2.cl = cl;
    s2.m3  = (u8)((id6 >> 4u) & 3u);
    s2.fid = (u8)((id6 >> 2u) & 3u);
    s2.dtp = (u8)(id6 & 1u);
    s2.gp_id = 0u; s2.fam_id = 0u;
    if (R39_HOIST_CW113) AU_ADD(s2_dec, 1ULL);

    for (u32 oi = 0u; oi < 18u; oi++) {
        u32 o_val = W2_O18[oi];
        if (oi > 0u) {
            u32 delta = (o_val - W2_O18[oi - 1u]) & 0x3fffffu;
            r_R1 = w2_step22(r_R1, delta, (int)__builtin_ctz(delta));
        }
        u1 rR1_7[7]; for (u32 i = 0u; i < 7u; i++) rR1_7[i] = (u1)((r_R1 >> i) & 1u);
        w2_ot_pre_t opR1;
        w2_compute_ot_pre(&cu, rR1_7, cu.u4_8, cu.u5_8, cu.u6_8, cu.u7_8, cu.u8_8,
                          cu.u4_x_u8_8, cu.u5_x_u7_8, cu.u6_x_u8_8, 8, &opR1);
        u32 r_R0 = w2_step22(r_R1, 0x20u, 5);
        w2_ot_pre_t opR0;
        {
            opR0.z0 = opR1.z0; opR0.z1 = opR1.z1; opR0.z2 = opR1.z2; opR0.z3 = opR1.z3; opR0.c4 = opR1.c4;
            u8 c8 = w2_gb(opR0.c4, 4);
            w2_faW_r(cu.u4_r0, (u1)((r_R0 >> 4u) & 1u), c8, &opR0.z4, &c8, 4);
            w2_faW_r(cu.u5_r0, (u1)((r_R0 >> 5u) & 1u), c8, &opR0.z5, &c8, 4);
            w2_faW_r(cu.u6_r0, (u1)((r_R0 >> 6u) & 1u), c8, &opR0.z6, &opR0.c7, 4);
            opR0.u18    = w2_gx(cu.u7_r0, w2_gb(w2_x1(opR0.z0, cu.u3), 4), 4);
            opR0.u19    = w2_gx(cu.u4_x_u8_r0, w2_gb(opR0.z1, 4), 4);
            opR0.u12_p  = w2_gx(w2_gx(w2_gx(w2_gb(cu.u2, 4), opR0.u19, 4), cu.u8_r0, 4), opR0.z5, 4);
            opR0.u5_z2  = w2_gx(cu.u5_r0, w2_gb(opR0.z2, 4), 4);
            opR0.u6_z3  = w2_gx(cu.u6_r0, w2_gb(opR0.z3, 4), 4);
            opR0.z5_u68 = w2_gx(opR0.z5, cu.u6_x_u8_r0, 4);
        }
        w2_ot_pre_t opJ1, opJ0;
        opJ1.z0=opR1.z0; opJ1.z1=opR1.z1; opJ1.z2=opR1.z2; opJ1.z3=opR1.z3; opJ1.c4=opR1.c4;
        opJ1.z4=(u8)(opR1.z4>>4); opJ1.z5=(u8)(opR1.z5>>4); opJ1.z6=(u8)(opR1.z6>>4); opJ1.c7=(u8)(opR1.c7>>4);
        opJ1.u18=(u8)(opR1.u18>>4); opJ1.u19=(u8)(opR1.u19>>4); opJ1.u12_p=(u8)(opR1.u12_p>>4);
        opJ1.u5_z2=(u8)(opR1.u5_z2>>4); opJ1.u6_z3=(u8)(opR1.u6_z3>>4); opJ1.z5_u68=(u8)(opR1.z5_u68>>4);

        opJ0.z0=opR0.z0; opJ0.z1=opR0.z1; opJ0.z2=opR0.z2; opJ0.z3=opR0.z3; opJ0.c4=opR0.c4;
        opJ0.z4=(u8)(opR0.z4>>2); opJ0.z5=(u8)(opR0.z5>>2); opJ0.z6=(u8)(opR0.z6>>2); opJ0.c7=(u8)(opR0.c7>>2);
        opJ0.u18=(u8)(opR0.u18>>2); opJ0.u19=(u8)(opR0.u19>>2); opJ0.u12_p=(u8)(opR0.u12_p>>2);
        opJ0.u5_z2=(u8)(opR0.u5_z2>>2); opJ0.u6_z3=(u8)(opR0.u6_z3>>2); opJ0.z5_u68=(u8)(opR0.z5_u68>>2);

        u32 cp0_o = cl->cp0 + o_val;
        AU_ADD(s2_add32, 1ULL);
        for (u32 ot = 0u; ot < 2u; ot++) {
            u32 d0 = o_val + (ot ? R39_OT_STEP : 0u);
            u32 cp0_d0 = ot ? (cp0_o + R39_OT_STEP) : cp0_o;
            u32 cp0_d1 = cp0_d0 + R39_DT_STEP;
            if (ot) AU_ADD(s2_g1, 48ULL /* +0x80 carry tz=7: 24*2 */);
            AU_ADD(s2_add32, 1ULL);
            u32 rR1_o = ot ? w2_step22(r_R1, R39_OT_STEP, 7) : r_R1;
            u8 z7_8, z8_8, c8_8, c9z_8;
            w2_faW_r(cu.u7_8, (u1)((rR1_o >> 7u) & 1u), opR1.c7, &z7_8, &c8_8, 8);
            w2_faW_r(cu.u8_8, (u1)((rR1_o >> 8u) & 1u), c8_8,    &z8_8, &c9z_8, 8);
            s2.fam_id = 0u;
            w2_run_dt_dr(&cu, &s2, cw113, 0u, rR1_o, d0, cp0_d0, cp0_d1, cu.u4_8, cu.u5_8, cu.u6_8, cu.u7_8, cu.u8_8, cu.c9_8,
                         cu.u5_x_u7_8, &opR1, z7_8, z8_8, c9z_8, 8);
            if (ctx->found || ctx->abort_sw) return;

            u32 rJ1_o = w2_step22(rR1_o, 0x300u, 8);
            u8 z7_j1 = (u8)(z7_8 >> 4), c8_j1 = (u8)(c8_8 >> 4), z8_j1, c9z_j1;
            w2_faW_r((u8)(cu.u8_8 >> 4), (u1)((rJ1_o >> 8u) & 1u), c8_j1, &z8_j1, &c9z_j1, 4);
            s2.fam_id = 1u;
            w2_run_dt_dr(&cu, &s2, cw113, 1u, rJ1_o, d0, cp0_d0, cp0_d1, (u8)(cu.u4_8>>4), (u8)(cu.u5_8>>4), (u8)(cu.u6_8>>4),
                         (u8)(cu.u7_8>>4), (u8)(cu.u8_8>>4), (u8)(cu.c9_8>>4),
                         (u8)(cu.u5_x_u7_8>>4), &opJ1, z7_j1, z8_j1, c9z_j1, 4);
            if (ctx->found || ctx->abort_sw) return;

            u32 rR0_o = ot ? w2_step22(r_R0, R39_OT_STEP, 7) : r_R0;
            u8 z7_4, z8_4, c8_4, c9z_4;
            w2_faW_r(cu.u7_r0, (u1)((rR0_o >> 7u) & 1u), opR0.c7, &z7_4, &c8_4, 4);
            w2_faW_r(cu.u8_r0, (u1)((rR0_o >> 8u) & 1u), c8_4,    &z8_4, &c9z_4, 4);
            s2.fam_id = 4u;
            w2_run_dt_dr(&cu, &s2, cw113, 0u, rR0_o, d0, cp0_d0, cp0_d1, cu.u4_r0, cu.u5_r0, cu.u6_r0, cu.u7_r0, cu.u8_r0, cu.c9_r0,
                         cu.u5_x_u7_r0, &opR0, z7_4, z8_4, c9z_4, 4);
            if (ctx->found || ctx->abort_sw) return;

            u32 rJ0_o = w2_step22(rR0_o, 0x300u, 8);
            u8 z7_j0 = (u8)(z7_4 >> 2), c8_j0 = (u8)(c8_4 >> 2), z8_j0, c9z_j0;
            w2_faW_r((u8)(cu.u8_r0 >> 2), (u1)((rJ0_o >> 8u) & 1u), c8_j0, &z8_j0, &c9z_j0, 2);
            s2.fam_id = 5u;
            w2_run_dt_dr(&cu, &s2, cw113, 1u, rJ0_o, d0, cp0_d0, cp0_d1, (u8)(cu.u4_r0>>2), (u8)(cu.u5_r0>>2), (u8)(cu.u6_r0>>2),
                         (u8)(cu.u7_r0>>2), (u8)(cu.u8_r0>>2), (u8)(cu.c9_r0>>2),
                         (u8)(cu.u5_x_u7_r0>>2), &opJ0, z7_j0, z8_j0, c9z_j0, 2);
            if (ctx->found || ctx->abort_sw) return;
        }
    }
}

/* ---- Stage-1 h7 v8 (mc=0): hoisted O(1) 6-bit closed-form u16 solver ---- */
static inline u16 w2_x16(u16 a, u16 b) { AU_ADD(s1_g16,1); return (u16)(a^b); }
static inline u16 w2_a16(u16 a, u16 b) { AU_ADD(s1_g16,1); return (u16)(a&b); }
static inline u16 w2_o16(u16 a, u16 b) { AU_ADD(s1_g16,1); return (u16)(a|b); }
static inline u16 w2_n16(u16 a)        { return (u16)(~a); }
static inline u16 w2_maj16_ycx(u16 y, u16 c, u16 X) { u16 yc=w2_x16(y,c), cx=w2_x16(c,X); return w2_x16(y,w2_a16(yc,cx)); }
static inline u16 w2_maj16_c(u16 y, u1 b, u16 c) { AU_ADD(s1_g1, 3ULL); return b ? w2_o16(y,c) : w2_a16(y,c); }
static inline u16 w2_eq16(u16 a, u16 b) { return w2_n16(w2_x16(a,b)); }
static inline u1 w2_sx(u1 a, u1 b) { AU_ADD(s1_g1,1); return (u1)(a^b); }
static inline u1 w2_smaj(u1 a, u1 b, u1 c) { AU_ADD(s1_g1,4); return (u1)(a^((a^b)&(a^c))); }
static inline u1 w2_smaj_ycx(u1 y, u1 c, u1 X) { AU_ADD(s1_g1,3); return (u1)(y^((y^c)&(c^X))); }
static inline u1 w2_bit16(u16 w, int l) { return (u1)((w>>l)&1u); }

static inline void w2_sub_const_bp(const u16 y[31], u32 cnst, int lo_out, u16 out[31]) {
    if (!cnst) { for (int b = lo_out; b < 31; b++) out[b] = y[b]; return; }
    int lo = __builtin_ctz(cnst);
    for (int b = lo_out; b < lo; b++) out[b] = y[b];
    u16 bor = 0u;
    for (int b = lo; b < 31; b++) {
        u1 cb = (u1)((cnst >> b) & 1u);
        if (b == lo) { out[b] = w2_n16(y[b]); bor = w2_n16(y[b]); }
        else if (!cb) { out[b] = w2_x16(y[b], bor); bor = w2_a16(w2_n16(y[b]), bor); }
        else          { out[b] = w2_n16(w2_x16(y[b], bor)); bor = w2_o16(w2_n16(y[b]), bor); }
    }
}

static inline u1 w2_claw_from_u(const w2_sc_t *sc, const u32 cv[8], u16 idx9, u8 plane,
                                u8 f0_id6, u1 is_f01, u32 cvi, u32 u, w2_claw_t *out) {
    u32 pw = w2_pw_from_idx9(idx9, plane);
    u32 bv = w2_s0(u);
    AU_ADD(s1_g1, 64ULL);
    u32 t2 = w2_S0(cv[0]) + w2_maj(cv[0], cv[1], cv[2]);
    u32 t1b = cv[7] + w2_S1(cv[4]) + w2_ch(cv[4], cv[5], cv[6]);
    u32 ce0 = cv[3] - t2, ch0 = (u32)(0u - cv[6] - W2_K[1]), c9 = sc->const_c9 + t1b + t2;
    u32 a0s = c9 - pw, e0s = a0s + ce0;
    u32 sm = w2_S0(a0s) + w2_maj(a0s, cv[0], cv[1]);
    u32 t_sm = sm + w2_S1(e0s) + w2_ch(e0s, cv[4], cv[5]) - ch0;
    u32 Xv = pw + t_sm - sc->c_base;
    u32 R = Xv - (bv - u);
    AU_ADD(s1_g1, 64ULL * 2ULL + 64ULL * 2ULL + 128ULL * 2ULL + 96ULL * 2ULL + 31ULL /* 2*(S0+S1+maj+ch)+eq */); AU_ADD(s1_add32, 19ULL); AU_ADD(s1_dec, 1ULL);
    if ((R & 0x7fffffffu) != w2_f0_from_id6(f0_id6, is_f01)) return 0u;
    u32 a1 = u + t_sm, e1 = cv[2] + a1 - sm;
    u32 cw2_p = w2_S0(a1) + w2_maj(a1, a0s, cv[0]) + cv[5]
              + w2_S1(e1) + w2_ch(e1, e0s, cv[4]) + W2_K[2];
    AU_ADD(s1_g1, 64ULL * 2ULL + 128ULL + 96ULL /* S0+S1+maj+ch */); AU_ADD(s1_add32, 10ULL);
    for (u32 i = 0u; i < 8u; i++) out->cv[i] = cv[i];
    out->R = R; out->a0 = a0s; out->a1 = a1;
    out->cw2_p = cw2_p; out->cp0 = sc->c_g17 - u;
    out->cvi = cvi; out->idx9 = idx9; out->id6 = f0_id6; out->is_f01 = is_f01;
    return 1u;
}

static inline void w2_drain_mc0(w2_ctx_t *ctx, const w2_item16_t *it, u1 is_f01, int m3, int dtp,
                                u1 u6, u1 u29, u1 u27, u1 u31, u1 c27, u1 bu8,
                                u1 c12, u1 c14, u1 c15, u1 c24, u1 c25,
                                u1 u11, u1 u13, u1 u14, u1 u17, u1 u25, u1 u28, u1 u30,
                                u1 eq8, u1 eq9, u1 eq11, u1 eq15, u1 eq29, u1 u2xu30,
                                const u16 y_md_row[31], int lane) {
    W2_LFSR_TICK(ctx, s1_mc0_lfsr, s1_mc0_blk, R39_W2_CAP_S1MC0_BLK, s1_g1, s1_dec, s1_add32, s1_mc0_t);
    u8  ppys = w2_it_ppys(it);
    u16 idx9 = w2_it_idx9(it);
    u8  it_fm = w2_it_fm(it);
    u32 cvi = w2_it_cvi(it);
    u1 pl  = (u1)(ppys & 1u);
    u1 par = (u1)((ppys >> 1u) & 1u);
    u8 ys  = (u8)((ppys >> 2u) & 3u);
    u1 u7=(u1)(u29^u31), u10=(u1)(u27^u31), u9=(u1)(u31^par);
    u1 u3=(u1)(u14^u31), u21=(u1)(u3^u6^u10), u23=(u1)(u21^u31^1u);
    u1 y12=w2_bit16(y_md_row[12],lane), y14=w2_bit16(y_md_row[14],lane), y15=w2_bit16(y_md_row[15],lane);
    u1 y16=w2_bit16(y_md_row[16],lane), y25=w2_bit16(y_md_row[25],lane), y26=w2_bit16(y_md_row[26],lane);
    u1 u18 = w2_sx(w2_sx(u17, (u1)(y14 ^ c14)), (u1)((u6^u10^u7) ? (u14^1u) : u14));
    u1 y29c = (u1)(u29 ? (eq29^1u) : eq29);
    u1 u12 = w2_sx(w2_sx(y12, c12), w2_sx(w2_sx(eq15, u18), (u1)((u7 ? u11^1u : u11) ^ (bu8 ? u30^1u : u30))));
    u1 c26 = w2_smaj_ycx(y25, c25, w2_sx(u28, eq11));
    u1 bu1 = w2_sx(w2_sx(eq15, eq11), w2_sx(y29c, (u1)(u31 ? (u14^1u) : u14)));
    u1 x26 = w2_sx((u1)(u29 ? (bu1^1u) : bu1), u12);
    AU_ADD(s1_dec, 1ULL);
    if (w2_smaj_ycx(y26, c26, x26) != c27) return;
    u1 u26 = w2_sx(w2_sx(y26, c26), x26);
    u1 u15 = w2_sx((u1)(bu8 ? (eq8^1u) : eq8), w2_sx(u11, u26));
    u1 u4  = w2_sx(y29c, u15);
    u1 u19 = w2_sx(bu1, (u1)(bu8 ? (u4^1u) : u4));
    u1 u16b = w2_sx(w2_sx(eq9, u9), (u1)(u27 ? (u12^1u) : u12));
    u1 u2  = w2_sx(u30, u2xu30);
    u1 c16 = w2_smaj(y15, u15, c15);
    AU_ADD(s1_dec, 1ULL);
    if (w2_sx(w2_sx(u16b, u19), (u1)(u23 ^ u2)) != w2_sx(y16, c16)) return;
    u1 u0 = w2_sx(w2_sx(u3, u7), u18), u20 = (u1)(u16b ^ u31), u5 = (u1)(u12 ^ u23 ^ bu8);
    u1 u22 = w2_sx(u4, (u1)(u7 ^ u11)), u24 = w2_sx(w2_bit16(y_md_row[24], lane), c24);
    u1 u[32] = {u0,bu1,u2,u3,u4,u5,u6,u7,bu8,u9,u10,u11,u12,u13,u14,u15,u16b,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31};
    u1 cc0 = w2_smaj(y16, u16b, c16);
    for (int d17 = 0; d17 < 2; d17++) {
        u8 fm = (u8)(it_fm & (d17 ? 0x0cu : 0x03u));
        AU_ADD(s1_dec, 1ULL); AU_ADD(s1_d17_t, 1ULL);
        if (!fm) continue;
        u1 sub17 = (u1)(d17 && ys != 2u && ys != 3u);
        u1 br17 = sub17;
        u1 c_k = cc0, ok = 1u;
        for (int b = 17; b < 23; b++) {
            W2_LFSR_TICK(ctx, s1_b17_lfsr, s1_b17_blk, R39_W2_CAP_S1B17_BLK, s1_g1, s1_dec, s1_add32, s1_b17_t);
            u1 rawb = w2_bit16(y_md_row[b], lane);
            u1 yb = sub17 ? w2_sx(rawb, br17) : rawb;
            if (sub17) { br17 = (u1)((rawb ^ 1u) & br17); AU_ADD(s1_g1, 1ULL); }
            u1 sb = w2_sx(w2_sx(u[(b + 7) & 31], u[(b + 18) & 31]), u[b + 3]);
            AU_ADD(s1_dec, 1ULL);
            if (sb != w2_sx(w2_sx(u[b], yb), c_k)) { ok = 0u; break; }
            c_k = w2_smaj(yb, u[b], c_k);
        }
        if (!ok) continue;
        W2_LFSR_TICK(ctx, s1_d23_lfsr, s1_d23_blk, R39_W2_CAP_S1D23_BLK, s1_g1, s1_dec, s1_add32, s1_d23_t);
        u1 raw23 = w2_bit16(y_md_row[23], lane);
        u1 y23_base = sub17 ? w2_sx(raw23, br17) : raw23;
        u1 sb23 = w2_sx(w2_sx(u30, u26), u9);
        for (int d23 = 0; d23 < 2; d23++) {
            int fid = (d17 << 1) | d23;
            if (!((fm >> fid) & 1u)) continue;
            u1 d23_bit = (u1)(d23 && ys != 1u && ys != 3u);
            u1 yb23 = (u1)(y23_base ^ d23_bit);
            AU_ADD(s1_dec, 1ULL);
            if (sb23 != w2_sx(w2_sx(u23, yb23), c_k)) continue;
            AU_ADD(s1_dec, 1ULL);
            if (w2_smaj(yb23, u23, c_k) != c24) continue;
            W2_LFSR_TICK(ctx, s1_f9_lfsr, s1_f9_blk, R39_W2_CAP_S1F9_BLK, s1_g1, s1_dec, s1_add32, s1_f9_t);
            u32 uv = 0u;
            for (u32 b = 0u; b < 32u; b++) if (u[b]) uv |= (1u << b);
            u32 pw = w2_pw_from_idx9(idx9, (u8)(pl | (par << 1u)));
            u32 su = w2_s0(uv);
            AU_ADD(s1_g1, 64ULL * 3ULL + 63ULL); AU_ADD(s1_add32, 1ULL); AU_ADD(s1_dec, 1ULL);
            if (w2_dw9_ok(pw - su)) {
                u8 id6 = (u8)((m3 << 4u) | (fid << 2u) | dtp);
                w2_claw_t cl;
                if (w2_claw_from_u(ctx->sc, it->cv, idx9, (u8)(pl | (par << 1u)), id6, is_f01, cvi, uv, &cl)) {
                    w2_sweep_claw(ctx, &cl);
                    if (ctx->found || ctx->abort_sw) return;
                }
            }
        }
    }
}

/* Hoisted flush_h7 kernel (saves ~1,344 u16 ops/flush vs v2!) */
static inline void w2_flush_h7_yb(w2_ctx_t *ctx, const w2_item16_t it[16],
                                  u16 valid_m, u1 full16, u16 par, const u16 yb[31], u1 is_f01) {
    if (is_f01) AU_ADD(s1_fl_f01, 1ULL);
    u16 y_m[3][31], y_md[3][2][31];
    for (int m3 = 0; m3 < 3; m3++) {
        w2_sub_const_bp(yb, (u32)m3 << 12u, 6, y_m[m3]);
        for (int b = 6; b < 31; b++) y_md[m3][0][b] = y_m[m3][b];
        w2_sub_const_bp(y_m[m3], 0x10000000u, 6, y_md[m3][1]);
    }
    u16 c7_t[2], c8_t[4], eq7_t[2], c9_t[8], eq8_t[4], c10_t[16], eq9_t[8], c11_t[32], eq10_t[16], eq11_t[32];
    for (int u6 = 0; u6 < 2; u6++) {
        c7_t[u6] = u6 ? yb[6] : 0u; eq7_t[u6] = w2_x16(yb[7], c7_t[u6]);
        for (int u7 = 0; u7 < 2; u7++) {
            c8_t[u6*2+u7] = w2_maj16_c(yb[7], (u1)u7, c7_t[u6]); eq8_t[u6*2+u7] = w2_x16(yb[8], c8_t[u6*2+u7]);
            for (int bu8 = 0; bu8 < 2; bu8++) {
                int i3 = (u6<<2)|(u7<<1)|bu8; c9_t[i3] = w2_maj16_c(yb[8], (u1)bu8, c8_t[u6*2+u7]); eq9_t[i3] = w2_x16(yb[9], c9_t[i3]);
                for (int u31 = 0; u31 < 2; u31++) {
                    int i4 = (i3<<1)|u31; u16 u9 = u31 ? w2_n16(par) : par;
                    c10_t[i4] = w2_maj16_ycx(yb[9], c9_t[i3], w2_x16(u9, eq9_t[i3])); eq10_t[i4] = w2_x16(yb[10], c10_t[i4]);
                    for (int u27 = 0; u27 < 2; u27++) {
                        int i5 = (i4<<1)|u27; c11_t[i5] = w2_maj16_c(yb[10], (u1)(u27^u31), c10_t[i4]); eq11_t[i5] = w2_x16(yb[11], c11_t[i5]);
                    }
                }
            }
        }
    }
    u16 u24_bt[4], u9p_eq9[16];
    for (int u6 = 0; u6 < 2; u6++) for (int u31 = 0; u31 < 2; u31++) u24_bt[u6*2+u31] = w2_x16(u6 ? w2_n16(yb[6]) : yb[6], u31 ? w2_n16(par) : par);
    for (int i3 = 0; i3 < 8; i3++) for (int u31 = 0; u31 < 2; u31++) u9p_eq9[(i3<<1)|u31] = w2_x16(eq9_t[i3], u31 ? w2_n16(par) : par);
    for (int m3 = 0; m3 < 3; m3++) for (int dtp = 0; dtp < 2; dtp++) {
        const u16 *y = y_md[m3][dtp];
        u16 y14_15 = w2_x16(y[14], y[15]);
        for (int u29 = 0; u29 < 2; u29++) for (int u27 = 0; u27 < 2; u27++) for (int c27 = 0; c27 < 2; c27++) {
            u16 c28 = w2_maj16_c(y[27], (u1)u27, (u16)(c27 ? 0xffffu : 0u)), u28 = w2_x16(y[28], c28), c29 = w2_o16(y[28], c28);
            u16 c30 = w2_maj16_c(y[29], (u1)u29, c29), eq27 = c27 ? w2_n16(y[27]) : y[27], eq29 = w2_x16(y[29], c29), eq30 = w2_x16(y[30], c30);
            u16 u2xu30 = w2_x16(eq30, par), u13 = w2_x16(u27 ? w2_n16(eq27) : eq27, u2xu30), c13 = w2_x16(y[13], u13), c14 = w2_o16(y[13], c13);
            u16 y14_c14 = w2_x16(y[14], c14), u13_u28 = w2_x16(u13, u28), y12_c13 = w2_x16(y[12], c13);
            for (int u31 = 0; u31 < 2; u31++) {
                u1 u7 = (u1)(u29^u31), u10 = (u1)(u27^u31);
                for (int u6 = 0; u6 < 2; u6++) {
                    u16 u24 = w2_x16(u24_bt[u6*2+u31], u13), c24 = w2_x16(y[24], u24), c25 = w2_o16(y[24], c24);
                    /* Exact identity: u29^u7^u31 == 0 always => x25_b == u28! */
                    u16 eq7_c = (u1)(u7^u10^u31) ? w2_n16(eq7_t[u6]) : eq7_t[u6];
                    u16 eq7_c_u31 = u31 ? w2_n16(eq7_c) : eq7_c;
                    u16 u25_pre = w2_x16(w2_x16(y[25], c25), u28);
                    u16 u14_pre = w2_x16(u25_pre, eq7_c_u31);
                    u16 y14_eq7 = w2_x16(y[14], eq7_c_u31);
                    /* Exact identity: u29^u7 == u31 => u18_x_u11 hoisted outside bu8! */
                    u16 u18_x_u11 = u31 ? w2_n16(u14_pre) : u14_pre;
                    u1 c18_u29 = (u1)(u6^u27); /* u6^u10^u7^u29 == u6^u27! */
                    for (int bu8 = 0; bu8 < 2; bu8++) {
                        int i3 = (u6<<2)|(u7<<1)|bu8, i4 = (i3<<1)|u31, i5 = (i4<<1)|u27;
                        u16 c11 = c11_t[i5], eq10 = eq10_t[i4], eq11 = eq11_t[i5];
                        u16 u25_v = w2_x16(u25_pre, eq11), u14 = w2_x16(u14_pre, eq11);
                        u16 u17 = w2_x16(u10 ? w2_n16(eq10) : eq10, u13_u28);
                        u16 x11 = w2_x16(c18_u29 ? w2_n16(u17) : u17, y14_c14);
                        u16 c12 = w2_maj16_ycx(y[11], c11, x11), u11 = w2_x16(x11, eq11);
                        u16 c15_t = w2_a16(y14_c14, w2_x16(y14_eq7, u25_v));
                        u16 c15 = w2_x16(y[14], c15_t), eq15 = w2_x16(y14_15, c15_t);
                        u16 u23 = (u1)(u6^u10^1u) ? w2_n16(u14) : u14;
                        u16 u30 = w2_x16(w2_x16(u9p_eq9[i4], eq30), (u1)(u27^bu8) ? w2_n16(u23) : u23);
                        u16 x12 = w2_x16(w2_x16(eq15, u18_x_u11), bu8 ? w2_n16(u30) : u30);
                        u16 ok = w2_eq16(y12_c13, w2_a16(w2_x16(y[12], c12), w2_x16(c12, x12)));
                        if (!full16) ok = w2_a16(valid_m, ok);
                        AU_ADD(s1_dec, 1ULL);
                        for (int l = 0; l < 16; l++) {
                            AU_ADD(s1_dec, 1ULL);
                            if (!((ok >> l) & 1u)) continue;
                            w2_drain_mc0(ctx, &it[l], is_f01, m3, dtp, (u1)u6, (u1)u29, (u1)u27, (u1)u31, (u1)c27, (u1)bu8,
                                         w2_bit16(c12,l), w2_bit16(c14,l), w2_bit16(c15,l), w2_bit16(c24,l), w2_bit16(c25,l),
                                         w2_bit16(u11,l), w2_bit16(u13,l), w2_bit16(u14,l), w2_bit16(u17,l),
                                         w2_bit16(u25_v,l), w2_bit16(u28,l), w2_bit16(u30,l),
                                         w2_bit16(eq8_t[u6*2+u7],l), w2_bit16(eq9_t[i3],l), w2_bit16(eq11,l),
                                         w2_bit16(eq15,l), w2_bit16(eq29,l), w2_bit16(u2xu30,l),
                                         y, l);
                            if (ctx->found || ctx->abort_sw) return;
                        }
                    }
                }
            }
        }
    }
}

static inline void w2_flush_h7(w2_ctx_t *ctx) {
    u32 n_it = ctx->fl_n;
    if (!n_it) return;
    if (!w2_lt_u32_cap((u32)ctx->st->s1_flushes, R39_W2_CAP_FL)) { ctx->abort_sw = 1u; return; }
    ctx->st->s1_flushes++; AU_ADD(s1_add32, 1ULL); AU_ADD(s1_dec, 1ULL);
    const w2_item16_t *it = ctx->fl_buf;
    ctx->fl_n = 0u;
    u1 full16 = (u1)(n_it == 16u);
    if (full16) AU_ADD(s1_fl_full, 1ULL);
    u16 yb[31]; for (int b = 0; b < 31; b++) yb[b] = 0u;
    u16 par = 0u, valid_m = 0u, valid_f01 = 0u;
    for (u32 l = 0u; l < 16u; l++) {
        if (l < n_it) {
            valid_m |= (u16)(1u << l);
            u8 ppys = w2_it_ppys(&it[l]);
            if ((ppys >> 4u) & 1u) valid_f01 |= (u16)(1u << l);
            if ((ppys >> 1u) & 1u) par |= (u16)(1u << l);
            for (int b = 6; b < 31; b++) if ((it[l].y0 >> b) & 1u) yb[b] |= (u16)(1u << l);
        }
    }
    w2_flush_h7_yb(ctx, it, valid_m, full16, par, yb, 0u);
    if (ctx->found || ctx->abort_sw) return;
#if R39_USE_F0_TWIN
    if (valid_f01) {
        u16 yb1[31];
        w2_sub_const_bp(yb, 0x80u, 6, yb1);
        w2_flush_h7_yb(ctx, it, valid_f01, (u1)(valid_f01 == 0xffffu), par, yb1, 1u);
    }
#else
    (void)valid_f01;
#endif
}

static inline void w2_push_item(w2_ctx_t *ctx, const w2_item16_t *it) {
    if (!w2_lt_u32_cap((u32)ctx->st->s1_pushes, R39_W2_CAP_PUSH)) { ctx->abort_sw = 1u; return; }
    ctx->st->s1_pushes++; AU_ADD(s1_add32, 1ULL); AU_ADD(s1_dec, 1ULL);
    ctx->fl_buf[ctx->fl_n++] = *it;
    if (ctx->fl_n == 16u) w2_flush_h7(ctx);
}

static inline void w2_scan_cv(w2_ctx_t *ctx, const u32 cv[8], u32 cvi) {
    const w2_sc_t *sc = ctx->sc;
    ctx->st->cvs_run++;
    u32 t2 = w2_S0(cv[0]) + w2_maj(cv[0], cv[1], cv[2]);
    u32 t1b = cv[7] + w2_S1(cv[4]) + w2_ch(cv[4], cv[5], cv[6]);
    u32 ce0 = cv[3] - t2, ch0 = (u32)(0u - cv[6] - W2_K[1]), c9 = sc->const_c9 + t1b + t2;
    u32 c_off = (u32)(0u - ch0 - sc->c_base - R39_F0_TWIN_0);
    AU_ADD(s1_512_g1, 64ULL * 2ULL + 128ULL + 96ULL /* S0+S1+maj+ch */);
    AU_ADD(s1_512_add32, 9ULL);

    u32 a_base = c9 - R39_FIXED_A_10A;
    AU_ADD(s1_512_add32, 1ULL);
    u32 cv0_5 = cv[0] & 0x1fu, cv1_5 = cv[1] & 0x1fu, cv4_5 = cv[4] & 0x1fu, cv5_5 = cv[5] & 0x1fu;
    for (u32 ia = 0u; ia < 8u; ia++) {
        u32 a_ia = a_base - (ia << 4u);
        u32 e_ia = a_ia + ce0;
        u32 m5 = w2_maj(a_ia & 0x1fu, cv0_5, cv1_5) & 0x1fu;
        u32 c5 = w2_ch(e_ia & 0x1fu, cv4_5, cv5_5) & 0x1fu;
        u32 p_ia = (R39_FIXED_A_10A + (ia << 4u) + m5 + c5 + c_off) & 0x1fu;
        AU_ADD(s1_512_g1, 46ULL + 56ULL /* m5+c5+4x5b adds incl. p_ia conservative */);
        for (u32 ib = 0u; ib < 8u; ib++) {
            u32 a_ib = a_ia - (ib << 14u);
            AU_ADD(s1_512_g1, 18ULL * 2ULL + 15ULL + 10ULL);
            for (u32 ic = 0u; ic < 8u; ic++) {
                u32 a0s = a_ib - (ic << 7u);
                u32 e0s = a0s + ce0;
                u32 s0_c = ((a0s >> 2u) ^ (a0s >> 13u) ^ (a0s >> 22u)) & 0x1fu;
                u32 s1_c = ((e0s >> 6u) ^ (e0s >> 11u) ^ (e0s >> 25u)) & 0x1fu;
                AU_ADD(s1_512_g1, 156ULL /* 36 + 120 ic ripple pad */);
                if (((p_ia + s0_c + s1_c) & 0x1fu) != 0u) continue;
                W2_LFSR_TICK(ctx, s1_p512_lfsr, s1_p512_blk, R39_W2_CAP_S1P512_BLK, s1_512_g1, s1_dec, s1_512_add32, s1_pass512);
                u16 idx9 = (u16)((ia << 6u) | (ib << 3u) | ic);
                for (u8 pl = 0u; pl < 2u; pl++) {
                    u32 pw0 = w2_pw_from_idx9(idx9, pl);
                    u32 a0p = c9 - pw0, e0p = a0p + ce0;
                    u32 ts0 = w2_S0(a0p) + w2_maj(a0p, cv[0], cv[1])
                            + w2_S1(e0p) + w2_ch(e0p, cv[4], cv[5]) - ch0;
                    u32 y0_0 = (pw0 + ts0 - sc->c_base - R39_F0_TWIN_0) & 0x7fffffffu;
                    AU_ADD(s1_512_g1, 352ULL /* S0+S1+maj(128)+ch(96) */); AU_ADD(s1_512_add32, 8ULL);
                    u8 par = (u8)((y0_0 >> 5u) & 1u);
                    u32 y0 = y0_0;
                    if (par) {
                        W2_LFSR_TICK(ctx, s1_par1_lfsr, s1_par1_blk, R39_W2_CAP_S1PAR1_BLK, s1_512_g1, s1_dec, s1_512_add32, s1_par1);
                        u32 pw1 = pw0 ^ 0x40000000u;
                        u32 a0q = c9 - pw1, e0q = a0q + ce0;
                        u32 tsq = w2_S0(a0q) + w2_maj(a0q, cv[0], cv[1])
                                + w2_S1(e0q) + w2_ch(e0q, cv[4], cv[5]) - ch0;
                        y0 = (pw1 + tsq - sc->c_base - R39_F0_TWIN_0) & 0x7fffffffu;
                        AU_ADD(s1_512_g1, 352ULL /* S0+S1+maj(128)+ch(96) */); AU_ADD(s1_512_add32, 8ULL);
                    }
                    if ((y0 & 0x3fu) != 0u) continue;
                    W2_LFSR_TICK(ctx, s1_base_lfsr, s1_base_blk, R39_W2_CAP_S1BASE_BLK, s1_512_g1, s1_dec, s1_512_add32, s1_base_items);
                    AU_ADD(s1_512_g1, 24ULL);
                    /* Safe F0_1 (+0x80) guard: y0 - 0x80 must not wrap bit 31 or cross bit 24 vs any fid */
                    u1 f01_ok = (u1)((y0 >= 0x820080u)
                                  && ((y0 & 0x00ffff80u) != 0u)
                                  && (((y0 - 0x800000u) & 0x00ffff80u) != 0u)
                                  && (((y0 - 0x020000u) & 0x00ffff80u) != 0u)
                                  && (((y0 - 0x820000u) & 0x00ffff80u) != 0u));
                    u8 fm = (u8)R39_FID_MODE;
                    u8 g0 = 0u, g1 = 0u, g2 = 0u, g3 = 0u;
                    u32 p24 = y0 >> 24u;
                    for (u32 f = 0u; f < 4u; f++) if ((fm >> f) & 1u) {
                        u32 off = ((f & 1u) ? 0x800000u : 0u) + ((f & 2u) ? 0x020000u : 0u);
                        if ((((y0 - off) & 0x7fffffffu) >> 24u) == p24) {
                            g0 |= (u8)(1u << f);
                        } else if (f == 1u || f == 3u) {
                            u32 y1 = (y0 - 0x800000u) & 0x7fffffffu;
                            u32 o1 = (f == 3u) ? 0x020000u : 0u;
                            if ((((y1 - o1) & 0x7fffffffu) >> 24u) == (y1 >> 24u)) g1 |= (u8)(1u << f);
                            else g3 |= (u8)(1u << f);
                        } else {
                            g2 |= (u8)(1u << f);
                        }
                    }
                    w2_item16_t it;
                    for (u32 i = 0u; i < 8u; i++) it.cv[i] = cv[i];
                    u8 base_pp = (u8)((pl & 1u) | ((par & 1u) << 1u) | ((f01_ok & 1u) << 4u));
                    if (g0) { it.y0 = y0; it.meta2 = w2_it_pack(idx9, (u8)(base_pp | 0u), g0, cvi); w2_push_item(ctx, &it); if (ctx->found || ctx->abort_sw) return; }
                    if (g1) { it.y0 = (y0 - 0x800000u) & 0x7fffffffu; it.meta2 = w2_it_pack(idx9, (u8)(base_pp | (1u << 2u)), g1, cvi); w2_push_item(ctx, &it); if (ctx->found || ctx->abort_sw) return; }
                    if (g2) { it.y0 = (y0 - 0x020000u) & 0x7fffffffu; it.meta2 = w2_it_pack(idx9, (u8)(base_pp | (2u << 2u)), g2, cvi); w2_push_item(ctx, &it); if (ctx->found || ctx->abort_sw) return; }
                    if (g3) { it.y0 = (y0 - 0x820000u) & 0x7fffffffu; it.meta2 = w2_it_pack(idx9, (u8)(base_pp | (3u << 2u)), g3, cvi); w2_push_item(ctx, &it); if (ctx->found || ctx->abort_sw) return; }
                }
            }
        }
    }
}

/* ---- Exported online single-window & solver entrypoints ---- */
/* Single-window entry point. *st is strictly a fresh per-window output struct:
 * all 9 cap-bearing/status fields are unconditionally reset to 0 on entry
 * (no #ifdef R39_AUDIT divergence), ensuring zero cross-window cap leakage even if a
 * direct caller reuses &st across calls. (Under -DR39_AUDIT, the other 92
 * diagnostic counters accumulate unless caller zeroes st; in the shipped
 * non-audit build AU_ADD is a no-op and g_aud does not exist; and
 * r39_find_sha256_r39_collision zeroes all 101 words per window.) */
int r39_w2_run_sw_with_b0(const u32 b0m[16], w2_stats_t *st,
                          u32 out_b0[16], u32 out_m0[16], u32 out_m1[16]) {
    st->cvs_run = 0ULL;
    st->s1_pushes = 0ULL;
    st->s1_flushes = 0ULL;
    st->claws = 0ULL;
    st->s3_kp_calls = 0ULL;
    st->f10_hits = 0ULL;
    st->s17_hits = 0ULL;
    st->g1_hits = 0ULL;
    st->cap_aborts = 0ULL;
    w2_sc_t sc;
    w2_sc_init(&sc);
    w2_b0_t b0;
    w2_b0_init(&b0, b0m);
    w2_ctx_t ctx;
    ctx.sc = &sc; ctx.st = st; ctx.b0m = b0m; ctx.fl_n = 0u; ctx.found_cvi = 0u; ctx.found = 0u; ctx.abort_sw = 0u;
    ctx.s1_p512_lfsr = 0x0101u; ctx.s1_p512_blk = 0u;
    ctx.s1_par1_lfsr = 0x0101u; ctx.s1_par1_blk = 0u;
    ctx.s1_base_lfsr = 0x0101u; ctx.s1_base_blk = 0u;
    ctx.s1_mc0_lfsr  = 0x0101u; ctx.s1_mc0_blk  = 0u;
    ctx.s1_b17_lfsr  = 0x0101u; ctx.s1_b17_blk  = 0u;
    ctx.s1_d23_lfsr  = 0x0101u; ctx.s1_d23_blk  = 0u;
    ctx.s1_f9_lfsr   = 0x0101u; ctx.s1_f9_blk   = 0u;
    ctx.s2_dtc_lfsr  = 0x0101u; ctx.s2_dtc_blk  = 0u;
    ctx.s2_okab_lfsr = 0x0101u; ctx.s2_okab_blk = 0u;
    ctx.s2_dokl_lfsr = 0x0101u; ctx.s2_dokl_blk = 0u;
    ctx.s2_fin_lfsr  = 0x0101u; ctx.s2_fin_blk  = 0u;
    ctx.s2_o19_lfsr  = 0x0101u; ctx.s2_o19_blk  = 0u;
    ctx.s2_o24_lfsr  = 0x0101u; ctx.s2_o24_blk  = 0u;
    ctx.s2_a28_lfsr  = 0x0101u; ctx.s2_a28_blk  = 0u;
    ctx.s2_s3p_lfsr  = 0x0101u; ctx.s2_s3p_blk  = 0u;
    ctx.s3_l5_lfsr   = 0x0101u; ctx.s3_l5_blk   = 0u;
    ctx.s3_l11_lfsr  = 0x0101u; ctx.s3_l11_blk  = 0u;
    ctx.s3_l16_lfsr  = 0x0101u; ctx.s3_l16_blk  = 0u;
    ctx.s3_l17_lfsr  = 0x0101u; ctx.s3_l17_blk  = 0u;
    ctx.s3_l18_lfsr  = 0x0101u; ctx.s3_l18_blk  = 0u;
    ctx.s3_l20_lfsr  = 0x0101u; ctx.s3_l20_blk  = 0u;
    ctx.s3_l24_lfsr  = 0x0101u; ctx.s3_l24_blk  = 0u;
    ctx.s3_sol_lfsr  = 0x0101u; ctx.s3_sol_blk  = 0u;
#ifdef R39_AUDIT
    g_aud = st;
#endif
    for (u32 cvi = 0u; cvi < R39_SW_CV_WIN; cvi++) {
        u32 cv[8];
        w2_b0_w15(&b0, b0m[15] + cvi, cv);
        w2_scan_cv(&ctx, cv, cvi);
        if (ctx.found) {
            if (out_b0) {
                for (u32 i = 0u; i < 16u; i++) out_b0[i] = b0m[i];
                out_b0[15] = b0m[15] + ctx.found_cvi;
            }
            if (out_m0 && out_m1) {
                for (u32 i = 0u; i < 16u; i++) { out_m0[i] = ctx.out_m0[i]; out_m1[i] = ctx.out_m1[i]; }
            }
            return 1;
        }
        if (ctx.abort_sw) { st->cap_aborts++; return 0; }
    }
    if (ctx.fl_n > 0u) w2_flush_h7(&ctx);
    if (ctx.found) {
        if (out_b0) {
            for (u32 i = 0u; i < 16u; i++) out_b0[i] = b0m[i];
            out_b0[15] = b0m[15] + ctx.found_cvi;
        }
        if (out_m0 && out_m1) {
            for (u32 i = 0u; i < 16u; i++) { out_m0[i] = ctx.out_m0[i]; out_m1[i] = ctx.out_m1[i]; }
        }
        return 1;
    }
    if (ctx.abort_sw) st->cap_aborts++;
    return 0;
}

int r39_find_sha256_r39_collision(uint8_t out_m0[128], uint8_t out_m1[128]) {
    u32 wb0[16], wm0[16], wm1[16];
    int got = 0;
    for (u64 win = 0ULL; win < R39_G_WIN; win++) {
        w2_stats_t st;
        for (u32 i = 0u; i < (u32)(sizeof(st) / sizeof(u64)); i++) ((u64 *)&st)[i] = 0ULL;
        u256_w r0, r1;
        independent_uniform_random256(&r0);
        independent_uniform_random256(&r1);
        u32 b0m[16] = {
            (u32)r0.w0, (u32)(r0.w0 >> 32u), (u32)r0.w1, (u32)(r0.w1 >> 32u),
            (u32)r0.w2, (u32)(r0.w2 >> 32u), (u32)r0.w3, (u32)(r0.w3 >> 32u),
            (u32)r1.w0, (u32)(r1.w0 >> 32u), (u32)r1.w1, (u32)(r1.w1 >> 32u),
            (u32)r1.w2, (u32)(r1.w2 >> 32u), (u32)r1.w3, (u32)(r1.w3 >> 32u)
        };
        if (r39_w2_run_sw_with_b0(b0m, &st, wb0, wm0, wm1)) {
            got = 1;
            break;
        }
    }
    if (!got) return 0;
    for (u32 i = 0u; i < 16u; i++) {
        u32 vb = wb0[i], v0 = wm0[i], v1 = wm1[i];
        out_m0[i * 4u + 0u] = (uint8_t)(vb >> 24u); out_m0[i * 4u + 1u] = (uint8_t)(vb >> 16u);
        out_m0[i * 4u + 2u] = (uint8_t)(vb >> 8u);  out_m0[i * 4u + 3u] = (uint8_t)vb;
        out_m1[i * 4u + 0u] = out_m0[i * 4u + 0u];  out_m1[i * 4u + 1u] = out_m0[i * 4u + 1u];
        out_m1[i * 4u + 2u] = out_m0[i * 4u + 2u];  out_m1[i * 4u + 3u] = out_m0[i * 4u + 3u];
        out_m0[64u + i * 4u + 0u] = (uint8_t)(v0 >> 24u); out_m0[64u + i * 4u + 1u] = (uint8_t)(v0 >> 16u);
        out_m0[64u + i * 4u + 2u] = (uint8_t)(v0 >> 8u);  out_m0[64u + i * 4u + 3u] = (uint8_t)v0;
        out_m1[64u + i * 4u + 0u] = (uint8_t)(v1 >> 24u); out_m1[64u + i * 4u + 1u] = (uint8_t)(v1 >> 16u);
        out_m1[64u + i * 4u + 2u] = (uint8_t)(v1 >> 8u);  out_m1[64u + i * 4u + 3u] = (uint8_t)v1;
    }
    return 1;
}
```
