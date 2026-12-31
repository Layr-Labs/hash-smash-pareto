# Clean-Room SHA-256 r=39 Double-Claw v6d (`collision-gates-v3`, `mem=20`, Zero `H9`)
## 1. Executive Summary
- Target: `sha256-r39-prefix-v1` (`ordinary-collision`, `collision-gates-v3`, `--addressed-memory`, `success_probability=0.39` conditional on statistical premises `H1`/`H4`/`H6`/`H8`; sized conservatively at `p_succ_target=0.39070`).
- Claimed `time_log2`: `77.094723818008` (`-0.447737 b` vs `470a20c0-1db8-40fe-b204-7ccd6e54176a` `77.542461172441`), `memory_log2_bytes=20`, `nonuniform_advice_log2_bytes=9` (`325 B` main raw + `64 B` unique trail = `389 B`, `413 B` all 22 trail words, `<= 512 B`), `preprocessing_log2=69.449337` (strict `ROUND_CEILING`).
- Zero `H9` online pricing: EVERY online category and `DC-1` (`cfg_1hot_online`) is `program_enforced_limit` = `sum_i (cap_i * exact_max_ops_per_cap_i)`. Zero `switch` or `goto` statements in either TU. Expanded 54-category + 8-DC `collision-gates-v3` ledger with exact `Table SC-1` source anchors and `sum(rows) - B_total = 0`.
- Named constants: `D_39=59073`, `N_39=67133`, `W_CV=16384`, `G_WIN=24987571291482206`, `TAU=67.714977568816`, `OVHI=60.7`, `M_SCORE=5500`, `LFSR_INNER=127`, `LFSR_PERIOD=16129`, `CALL_RET=1085`, `CALL_FRAME_MUX=198`, `CD_MULT=16`, `CD_LIM=2^50`, `APPC_AB=13`, `FOUND_SHIFT_G=480`, `FOUND_OUT_G=453937478165844656697568`, `STACK_UPPER_B=32768`.
- Hard caps: `CAP_PUSH=847872`, `CAP_FL=53248`, `CAP_CLAW=598016`, `CAP_S3KP=3506176`, `CAP_F10=131072`, `CAP_S18=32768`, `CAP_G1=64`.
- `B_win_cap=379571824762`, `exit_serial_carry=26094`, `found_output_serial_shift=480`, `FOUND_OUT_G=453937478165844656697568`, `B_pre_only=47612669947866824270355408`, `B_total=9532644638904498588000264522`, `row_sum=9532644638904498588000264522` (`diff=0`).
- `r39_w2_pkg_v6d.c` SHA-256: `a84bc969e072954ea3c6432020ebf277d4b4b207a8371ff41fa28c9bb607e711` (`131541 B`, `plain_static_funcs=0`, `static_inline=71`, `extern=2`, `switch=0`, `goto=0`).
- `r39_appc_v6d.c` SHA-256: `e3f985cd7dfec463262852e562feb34afbc40338f60bccd0200c484ff78b9660` (`21157 B`, `plain_static_funcs=0`, `static_inline=15`, `extern=5`, `switch=0`, `goto=0`, zero target spine/O18 literals inside search kernel).
## 2. Structural v6c Design, Per-Window Reset Fix & Scope Separation
- v6d baseline fix (from v6c) (per-window `w2_stats_t` reset, zero cross-window cap leakage): moves `w2_stats_t st;` declaration and its full 101-word zeroing loop INSIDE `for (u64 win = 0ULL; win < R39_G_WIN; win++)` in `r39_find_sha256_r39_collision()`, AND unconditionally resets all 9 runtime-touched `*st` fields (`cvs_run`, `s1_pushes`, `s1_flushes`, `claws`, `s3_kp_calls`, `f10_hits`, `s17_hits`, `g1_hits`, `cap_aborts`) to `0ULL` at entry to `r39_w2_run_sw_with_b0()` (zero `#ifdef R39_AUDIT` divergence). Every window executes fresh with zero carried cap state. Billed in `int1_outer_loop` (`102*31` cmp), `add32_init_outer_b0` (`101` inc), `st_zero_write` (`101 * write(ab=5, w=256) = 2,488,438 g/SW`), `DC-1` (`+111*3`), and `DC-4` (`+111 + 9*64`).
- v6d baseline fix (from v6c) (conditional algorithmic success vs analysis reliability): `success_probability=0.39` is stated conditional on `H1`, `H4`, `H6`, and `H8` (sized conservatively at `p_succ_target=0.39070`, `p_succ_cond = 1 - exp(-G_WIN * p_w) >= 0.39070 > 0.39`). Statistical confidence tolerances (`delta_EB = 1/1600 = 0.000625`, `delta_CI = 0.001`, actual `ci_fail_tot = 5.105e-04`) are reported separately as analysis-reliability bounds, NOT multiplied into algorithmic `success_probability`.
- v6d fix 1 (public, advice-independent 16-shard ergodic + constructive `r=8..17` search kernel): `r39_appc_v6d.c` replaces the odometer shard wrapper with `r39_appc_discover_advice_v6d()`, seeding 32-bit `xoshiro128+` from public FIPS-180-4 constants `APPC_K12_17` and shard index `s` (zero frozen zero words, zero target spine or `O18` literals), constructively deriving `e8..e11` from `a4..a11` (early-pruning `r=8..11` R-side differential checks before drawing `w12..g17`), deriving `dw11` from `g16`, stepping `r=12..17`, scanning `dl` in `[0, 2^32)` with the exact `s1`/`s0` `64x` prefilter into `table[8192][8]`, and enforcing 13-check `r39_appc_vrf_g()`. Fuel-enforced `16 * 2^50` discovery remains a declared analytic premise inside `B_pre_only` (not run to completion in the evaluation sandbox).
- Blocker 1 (`r39_appc_v6d.c` fuel-enforced discovery): exhibits verbatim C99 `r39_appc_discover_advice()` (14-word carry-propagating odometer over `(A4..A7, E8..E11, W12..W15, G16, G17)`, zero hardcoded spine or `O18` constants in search kernel), deriving `dw11 = -(s1(g16+dw9)-s1(g16))` and all `S18_*` fields from rounds `8..17`, calling fuel-enforced `r39_appc_find_octets_for_spine()` (`table[8192][8]`, `ab=13`, `262,144 B`), and enforcing 13-check `r39_appc_vrf_g()` + overflow-safe saturating `r39_appc_d_chg_test()` at `CD_LIM=2^50`. Full `16 * 2^50` discovery is bounded analytically by `preproc_disc_cd_mem + DC-8` inside `B_pre_only` (not run to completion in the evaluation sandbox).
- Blocker 2 (`collision-gates-v3` 54 categories + 8 DC + `Table SC-1` + all unbilled ops closed): replaces the 8-category summary with 54 explicit per-event/per-op categories (`int1_*`, `int2`, `int4`, `int8`, `int16`, `add32`, `fl_buf_{write,read}_{lo,hi}`, `rng`, `preproc_disc_cd_mem`) + `target_compressions` + 8 direct gate components. Bills `MINOR-1` (`w2_maj=128`, `w2_ch=96` everywhere + conservative `s18` `L539`), full `w2_recover_verify + w2_b0_verify` ALU (`6,240 g1, 114 a32, 18 dec` per `g1` hit -> `59,240/1,314/66`), `128 * N_39` extra verify compressions (`8,593,024 g/SW`), `fl_buf_read_lo/hi` (`ab=4`, `12,209,356,800 g/SW`), `we_predicated_state_online` (`24,635,238,309 g/SW` derived from `v6` caps and `DEC_PER_SW`), `found_output_serial_shift=480`, and `FOUND_OUT_G=453,937,478,165,844,656,697,568`. Also closes `MINOR-2` (exact 29-counter skew `max=0.133615 <= 0.134`), `MINOR-3` (`R39_S18_*` 21 words = `84 B`), and `MINOR-4` (`N_39=67,133` actively recomputes `B_WIN_CAP` in `verify_r39_v6d_w600_lcb.py`).
- Blocker 3 (`H9-deterministic-replay-scope` + `H5`/`H6'`/`H8` + attack-coupled `experiments/`): explicit active heuristic set `H1, H2, H3, H4, H5, H6, H7, H8` (`score-critical`) and `H9` (`supporting`: `adds_statistical_power=0, independent_panel_count=1, holdout_nonce_present=0`). All 5 `experiments/*.py` scripts run pure Python stdlib (`python3 -I`, `PYTHONHASHSEED=0==1`), use attack-coupled `DW8..DW12` 2-block 39R `digest-xor-mask` pairs, and `verify_r39_v6d_o18_spine.py` mirrors `r39_appc_v6d.c` (`d_chg_test`, `vrf_g` 1..13 + 12 neg controls, blind zero-start exhaustion, bracketed scan).
- Online correctness & zero switches: `w2_item16_t` packs `idx9(9b)|ppys(5b)|fid(4b)|cvi(14b)` alongside `y0` (`63 b <= 64 b`, `sizeof==40 B`), `out_b0` written on both normal & trailing flush exits, `w2_b0_verify` + `m0 != m1`, straight-line `w2_fa1_r`/`w2_fa1_r_c`, 3-bit `cw113` `if/else` tree, and 2-stage `LFSR-7x7` (`0x60`, inner `127`, period `16,129`).
## 3. Target, Relation, Preprocessing & Advice Disclosures
- Relation: standard-IV 39-round SHA-256 ordinary collision (`m0 != m1`, FIPS-180-4 padding, `digest_39(m0) == digest_39(m1)`). Target profile `sha256-r39-prefix-v1` specifies complete-hash denominator `D_39 = 59073` and single 39R compression numerator `N_39 = 67133`.
- Online randomness (`H1-indep-draws`): 2 calls to `independent_uniform_random256` per window (`0 g/draw`; `CALL_RET=1085` and `call_frame_mux_online=198` billed in `DC-2`). True independence is an unevidenceable model premise; deterministic trials in `experiments/` add zero statistical power (`H9-deterministic-replay-scope`).
- Panel provenance (`H6-panel-provenance-and-transfer`, `H6'` shared-tape premise): participant-produced non-holdout panel wrt organizer (`n=1024`, `W_CV=16384`, `master_seed=0x39c3d4e5f6a7b803`, `csv_sha256=2ae24917408d1f02d294c63042839f99f05565caeca0080fd4efecfed5e57093`, `aborts=0`, `r26_miss=0`, `holdout_nonce=null`; zero organizer holdout claimed). Independent-seed cross-check: `n=128`, `master_seed=0x7f6e5d4c3b2a1908`, `csv_sha256=a1ee0ca443d1bb01baedbe29f7f8827cc60e702b12ef14b86d5c0f16a742b505`, `aborts=0`, `r26_miss=0`. All 1,024 exact `w600` ints and all 29 counter `(mean, sd, limit, skew)` tuples are embedded in `experiments/verify_r39_v6d_w600_lcb.py`.
- Preprocessing (`H5-advice-construction-cost`, analytic fuel-enforced premise): `r39_appc_discover_advice_v6d()` exhibits a concrete, public, advice-independent 16-shard FIPS-seeded `xoshiro128+` full-domain ergodic + constructive `r=8..17` search kernel (`shard_cd_lim = 2^50`, `dl in [0, 2^32)`, zero frozen zero words, zero target spine or `O18` literals) calling `appc_construct_r8_11()`, `appc_fill_spine_from_words()`, `r39_appc_find_octets_for_spine()`, `r39_appc_vrf_g()` (checks 1..13), and saturating `appc_d_chg()`. Worst-case per outer fuel unit ALU: `14*314 + 7,820 + 28,096 + 496 = 40,808 g <= 50,000 g` (0 table writes on reject); per inner `dl` fuel unit ALU `<= 30,240 g <= 50,000 g` (`<= 1 <= 419` writes on hit); `r39_appc_vrf_g` ceiling `14,000,000 g` (`675x` over measured `20,737` fuel); 16-shard PRG init/warmup ceiling `APPC_SCHED_LOOP_G=80,000 g` (worst case `<= 69,888 g`). Full `16 * 2^50` discovery is a declared analytic fuel-enforced premise bounded in `B_pre_only = 47,612,669,947,866,824,270,355,408` (`preprocessing_log2 = 69.449337`, not executed to completion in the evaluation sandbox; `no_attack_cost_inference`, `adds_statistical_power=0`; trail differential template `tr` is counted in the `413 B` advice budget).
- Advice accounting (`adv=9`, `<= 512 B`): `W2_IV[8]`, `W2_K[39]`, and `APPC_K12_17[6]` are public FIPS-180-4 constants (`0 B` advice). `r39_w2_pkg_v6d.c` has 47 32-bit hex `#define`s (`188 B`) + `W2_O18[18]` (`72 B`) + `W2_R26_BASE16[16]` (`64 B`) + `R39_FID_MODE` (`1 B`) = `325 B` raw. Note (`MINOR-3` fixed): `R39_S18_*` contains `21` defines = `84 B` (derived from spine+`DW`), `R39_F0_TWIN_1` `4 B`, `R39_F9_TGT` `4 B`, `R39_FIXED_A_10A` `4 B`, `W2_R26_BASE16` `64 B`. Adding `appc_trail_t`'s `16` unique non-0/non-MSB differential words (`64 B`) gives `389 B` (`413 B` counting all `22` `dA/dE` words; `<= 512 B`, `adv=9`, `99 B` spare even at `413 B`).
- Certificate manifest: `certificates/manifest.json` contains `certificates: []` (valid for `lane=exploratory`).
## 4. First-Principles Tail Derivation, Overlap Reserve, Cantelli+Poisson Abort Bound & Maurer-Pontil EB LCB
- `W600_16 = [600, 512, 345, 345, 344, 256, 256, 256, 341, 341, 340, 340, 272, 272, 272, 272]`, `cls[0..5]` exact 32/32 mod `2^32` (`verify_r39_v6d_tail.py`).
- First-principles `TAU = 67.714977568816` (`r0 = 10,220,925 / 2^91`); full `3 x 110 = 330` `(dx19, dx20)` sweep: `off19 = 0` exact, `off20 = 4.778840e-16` (`0.0253%` of `on_sum`, conservative). `OVHI = 60.7` (`phi = 2^-60.7`): `ov_ex = 6.674e-20 < ov = 100 * 2^-70 = 8.470e-20` (`1.27x` reserve). `2^-32 * phi` is an extra conservative correlation reserve beyond triangular `w18..w26` independence (NOT a theorem for arbitrary correlated pairs).
- Truncated-score Maurer-Pontil EB LCB (`n=1024`, `delta=1/1600`, `M_SCORE=5500` > max `5399.81`): `mean(Y)=5046.355241`, `sd(Y)=120.052378`, `eps_mp<=116.320830`, strict `ROUND_FLOOR` `mu_lcb_mp=4930.034410` (informational Markov-product cross-check: `lo_m=3005226095446`, `mu_lcb_geom=5008.710159`).
- Live Bonferroni 30-counter abort bound: all 29 high-count counters have exact embedded skew with `max(|skew|) = 0.133615 <= 0.134` (`MINOR-2` closed; `sd_fac=1.103578`, `wh=839.9808`, `Z_CI=4.30`, `ci_fail_tot=5.105e-04 <= 0.001`). `g1` (`sum=892`, `var=0.9179`, `max=5`): exact Garwood Poisson `lam_hi/SW=0.998478`, `Pr[Pois>=64]=2.675e-90` vs Cantelli `2.816e-04`; `max` gives `p_abort_adj30=0.019371`.
- Conditional algorithmic success & separate analysis reliability: `mu_eff=4823.493910`, `p_succ_target=0.39070`, `G_WIN=24987571291482206`, `p_succ_cond = 1 - exp(-G_WIN * p_w) = 0.3907000000 >= 0.39070 > 0.39` (algorithmic collision probability conditional on `H1`, `H4`, `H6`, and `H8`: true `mu_Y >= 4930.034410` and true `p_abort <= 0.019371`). Reported separately (NOT multiplied into algorithmic `success_probability`): empirical-Bernstein failure tolerance `delta_EB = 1/1600 = 0.000625` and Bonferroni CI failure tolerance `delta_CI = 0.001` (actual `ci_fail_tot = 5.105e-04 <= 0.001`; combined tolerance `0.001625`). Zero double-counting of `1 - p_abort`.
## 5. Online Categories, `MINOR-1..4` Closures & Exact Zero-`H9` Formulas
- `INT1_XOR_PER_SW=170687184540` (= `g1=132653366940 + 2*g2(2691072000) + 4*g4(8162918400)`), incl. ALL `MINOR-1` closures (`w2_maj=128`, `w2_ch=96`, conservative `s18 L539 +96`) and full `w2_recover_verify + w2_b0_verify` ALU (`6,240 g1, 114 a32, 18 dec` per `g1` hit).
- `INT8_PER_SW=6799672480` (`claw=5459288064`, `dtc=1340384416`). `INT16_PER_SW=1143021568`. `ADD32_PER_SW=183370561`.
- `FL_BUF_WRITE_LO` / `FL_BUF_WRITE_HI` (`ab=4`, `CAP_PUSH=847872`): `write(w=256)=12318`, `write(w=64)=3102`.
- `FL_BUF_READ_LO` / `FL_BUF_READ_HI` (`ab=4`, `CAP_PUSH=847872`): `read(w=256)=11520`, `read(w=64)=2880` (total read muxing `12,209,356,800 g/SW`).
- `ST_ZERO_WRITE` (`ab=5`, `w=256`, `101` iterations/SW): `sizeof(w2_stats_t)=808 B = 101 u64 = 26 <= 32` aligned 256-bit words (`ab=5`), billed conservatively at full `write(ab=5, w=256) = 24638` g per iteration (`2,488,438 g/SW`), plus `102*31=3,162 g1`, `101 a32`, `111 dec`, and `576` WE bits for the 9 unconditional entry resets.
- `RNG_DRAWS`: `G_WIN * 2` (`independent_uniform_random256`, `0 g/draw`). `TARGET_COMPRESSIONS`: `G_WIN * 64` (Block-1 confirmation only, `N_39=67133`, `D_39=59073`).
- `PREPROC_DISC_CD_MEM`: `16 * 419 * CD_LIM = 7548032975472951296`, `write(ab=13, w=256) = 6307838` g each (`table[8192][8]` in `r39_appc_v6d.c`).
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
- `DC-1` `cfg_1hot_online` (`program_enforced_limit`): `G_WIN * 3 * DEC_PER_SW` (`DEC_PER_SW=19341895013`).
- `DC-2` `call_ret_online` (`program_enforced_limit`): `G_WIN * (4 * 1085 + 198 = 4538)` (`192+192+384+256+61=1,085 g`).
- `DC-3` `recover_b0_verify_compressions` (`program_enforced_limit`): `G_WIN * 128 * 67133 = 214718799809417591730944` (`2` extra compress39 calls per `CAP_G1=64`: `m1` + `b0`).
- `DC-4` `we_predicated_state_online` (`worst_case`): `G_WIN * 24635238309` = `G_WIN * (DEC_PER_SW + 1024 * (CAP_PUSH+CAP_FL+CAP_CLAW+CAP_S3KP+CAP_F10+CAP_S18) + 64 * 2048 + 576)` (self-derived predicated state write-enable mux envelope incl. 9x64b `*st` entry resets, strictly `>= 24,432,482,352 g/SW`).
- `DC-5` `exit_serial_carry` (`exact_exit_bound`): `26094` gates once (`2,048b` output mux + status + serial exit carry).
- `DC-6` `found_output_serial_shift` (`exact_exit_bound`): `480` gates once (found-collision serial output shift).
- `DC-7` `found_output_gate_envelope` (`worst_case`): `453937478165844656697568` gates once (found-collision output gating envelope).
- `DC-8` `preproc_disc_cd_alu_and_verify` (`worst_case`): `16 * 50000 * CD_LIM + 14000000 + 16 * 1085 + 80000 = 900719925474113297360` gates once (16-shard `r39_appc_discover_advice_v6d` + `r39_appc_discover_advice` + 13-check `r39_appc_vrf_g` + 16x `CALL_RET`).
## 7. Table SC-1: Source-to-Ledger Anchor Map, Stack & Peak RAM
| Ledger ID | Cap / Basis | Anchor |
|---|---|---|
| `int1_init` | `xor[1] (10,000)` | `proof:1104-1119` |
| `int1_outer_loop` | `xor[1] (3,418)` | `proof:3229-3262` |
| `int1_b0_w15` | `xor[1] (146,276,352)` | `proof:1173-1229` |
| `int1_s1_5_cv` | `xor[1] (530,841,600)` | `proof:3059-3145` |
| `int1_s1_p512` | `xor[1] (187,838,334)` | `proof:3059-3145` |
| `int1_s1_par1` | `xor[1] (104,225,598)` | `proof:3059-3145` |
| `int1_s1_base` | `xor[1] (150,725,505)` | `proof:3059-3145` |
| `int1_fl` | `xor[1] (68,689,920)` | `proof:2935-3017` |
| `int1_s1_mc0` | `xor[1] (18,106,931,528)` | `proof:2846-2932` |
| `int1_s1_b17` | `xor[1] (5,685,375,726)` | `proof:2846-2932` |
| `int1_s1_d23` | `xor[1] (70,451,472)` | `proof:2846-2932` |
| `int1_s1_f9` | `xor[1] (1,163,287,996)` | `proof:2820-2844` |
| `int1_claw` | `xor[1] (3,465,502,720)` | `proof:2820-2844` |
| `int1_s2_dtc` | `xor[1] (179,515,770)` | `proof:2578-2690` |
| `int1_s2_okab` | `xor[1] (5,966,117,100)` | `proof:2243-2315` |
| `int1_s2_dokl` | `xor[1] (27,990,379,503)` | `proof:2243-2315` |
| `int1_s2_fin` | `xor[1] (29,559,392,494)` | `proof:2149-2241` |
| `int1_s2_o19` | `xor[1] (16,395,063,984)` | `proof:2149-2241` |
| `int1_s2_o24` | `xor[1] (1,718,690,111)` | `proof:2149-2241` |
| `int1_s2_a28` | `xor[1] (4,335,023,588)` | `proof:2149-2241` |
| `int1_s2_s3p` | `xor[1] (32,967,676)` | `proof:2149-2241` |
| `int1_s3_kp` | `xor[1] (1,107,951,616)` | `proof:1451-2042` |
| `int1_s3_l5` | `xor[1] (2,804,510,520)` | `proof:1451-2042` |
| `int1_s3_l11` | `xor[1] (2,313,543,760)` | `proof:1451-2042` |
| `int1_s3_l16` | `xor[1] (1,287,174,845)` | `proof:1451-2042` |
| `int1_s3_l17` | `xor[1] (1,455,497,089)` | `proof:1451-2042` |
| `int1_s3_l18` | `xor[1] (2,323,543,740)` | `proof:1451-2042` |
| `int1_s3_l20` | `xor[1] (3,194,961,352)` | `proof:1451-2042` |
| `int1_s3_l24` | `xor[1] (1,745,512,638)` | `proof:1451-2042` |
| `int1_s3_sol` | `xor[1] (151,741,632)` | `proof:1387-1449` |
| `int1_f10` | `xor[1] (63,963,136)` | `proof:1387-1449` |
| `int1_s18` | `xor[1] (79,691,776)` | `proof:1251-1269` |
| `int1_g1_verify` | `xor[1] (3,791,360)` | `proof:1271-1309` |
| `int1_lfsr_outer_l1` | `xor[1] (172,304,202)` | `proof:1005-1020` |
| `int1_lfsr_wrap_blks` | `xor[1] (5,523,472)` | `proof:987-998` |
| `int1_hard_cap_cmp` | `xor[1] (86,345,407)` | `proof:987-998` |
| `int2_claw` | `2*xor[1] (2,691,072,000)` | `proof:2692-2792` |
| `int4_claw` | `4*xor[1] (8,162,918,400)` | `proof:2692-2792` |
| `int8_claw` | `xor[8] (5,459,288,064)` | `proof:2692-2792` |
| `int8_dtc` | `xor[8] (1,340,384,416)` | `proof:2578-2690` |
| `int16_fl` | `xor[16] (1,143,021,568)` | `proof:2935-3017` |
| `add32_init_outer_b0` | `add[32] (3,473,813)` | `proof:1173-1229` |
| `add32_s1_5_cv` | `add[32] (18,251,776)` | `proof:3059-3145` |
| `add32_s1_scan_fl_f9` | `add[32] (39,755,881)` | `proof:3052-3057` |
| `add32_s2_claw_tail` | `add[32] (96,949,113)` | `proof:2820-2844` |
| `add32_s3_kp_sol` | `add[32] (21,811,248)` | `proof:1451-2042` |
| `add32_f10_s18_g1_wrap` | `add[32] (3,128,730)` | `proof:1387-1449` |
| `fl_buf_write_lo` | `write(ab=4,w=256)` | `proof:3052-3057` |
| `fl_buf_write_hi` | `write(ab=4,w=64)` | `proof:3052-3057` |
| `fl_buf_read_lo` | `read(ab=4,w=256)` | `proof:3019-3050` |
| `fl_buf_read_hi` | `read(ab=4,w=64)` | `proof:3019-3050` |
| `st_zero_write` | `write(ab=5,w=256)` | `proof:3229-3262` |
| `independent_uniform_random256` | `rng256 (0 g)` | `proof:3229-3262` |
| `preproc_disc_cd_mem` | `write(ab=13,w=256)` | `proof:529-566` |
| `target_compressions` | `64*N_39 (67133)` | `proof:1271-1309` |
| `cfg_1hot_online` | `DC-1 (3*DEC)` | `proof:3059-3145` |
| `call_ret_online` | `DC-2 (4*1085+198)` | `proof:3229-3262` |
| `recover_b0_verify_compressions` | `DC-3 (128*N_39)` | `proof:1311-1319` |
| `we_predicated_state_online` | `DC-4 (WE)` | `proof:3155-3227` |
| `exit_serial_carry` | `DC-5 (26094)` | `proof:3229-3262` |
| `found_output_serial_shift` | `DC-6 (480)` | `proof:3229-3262` |
| `found_output_gate_envelope` | `DC-7 (FOUND_OUT_G)` | `proof:3229-3262` |
| `preproc_disc_cd_alu_and_verify` | `DC-8 (16*50k*2^50+vrf_g+16*CR+80k)` | `proof:662-719` |
- `r39_w2_pkg_v6d.c`: `total=73 | plain_static_funcs=0 | static_inline=71 | extern=2` (`r39_w2_run_sw_with_b0`, `r39_find_sha256_r39_collision`), `switch=0`, `goto=0`, zero mutable globals/statics, zero recursion.
- `r39_appc_v6d.c`: `total=20 | plain_static_funcs=0 | static_inline=15 | extern=5` (`r39_appc_d_chg_test`, `r39_appc_vrf_g`, `r39_appc_find_octets_for_spine`, `r39_appc_discover_advice`, `r39_appc_discover_advice_v6d`), `switch=0`, `goto=0`, zero mutable globals/statics, zero recursion.
- Deepest acyclic stack chains (pinned `Apple clang version 21.0.0 (clang-2100.4.1.1)`, `-ffreestanding -Wframe-larger-than=1`): main `-O2` = `8,304 B` (`8,480 B` w/ cushion; `-Os` `8,064 B` / `8,240 B`); AppC `-O2` = `1,808 B` (`1,856 B` w/ cushion; `-Os` `1,824 B` / `1,872 B`). Both `<< STACK_UPPER_B = 32,768 B`.
| Region | Logical Base / Bounds | Element / Width | Access Type | Pricing Row |
|---|---|---|---|---|
| `fl_buf[16]` | `base=ctx+fl_buf`, `idx=fl_n in [0,15]` | `w2_item16_t == 40 B` (`cv[8]` 256b + `y0,meta2` 63b) | Runtime-indexed write + fixed 16-iter read (`ab=4`) | `fl_buf_{write,read}_{lo,hi}` |
| `w2_stage3_check` | Pure registers only (`0 B` RAM) | Scalar `u1`/`u32` | Zero stack array, zero variable shifts | `int1_s3_*` / `DC-1` |
| `table[8192][8]` | `slot in [0,8191]` (`262,144 B = 2^18 B`) | `8 x u32 = 256 b` aligned | Runtime-indexed write (`ab=13`) | `preproc_disc_cd_mem` |
| `st` (`w2_stats_t`) | `i in [0,100]` (`808 B`, padded to `32` 256b words = `1,024 B`) | `u64` (billed full `w=256`) | Per-window zeroing loop (`ab=5`) | `st_zero_write` |
- Simultaneous peak RAM (pinned `Apple clang version 21.0.0 (clang-2100.4.1.1)`, incl. `+1,024 B` cross-toolchain cushion on AppC `.text`: `appc_ram_envelope_b=8329+1024=9353 B`, covering `gcc 15.2.0` variance): `262,144 + 461794 + 9353 + 32768 + 413 = 766472 B <= 1,048,576 B` (`mem=20`, `282104 B` spare; `data=0`, `bss=0`).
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
- `H2-o18-spine` (`score-critical`): `O=18` spine advice (`325 B` main + `64 B` unique trail = `389 B`, `413 B` all 22 trail words, `<= 512 B`, `adv=9`) yields 144 distinct valid `S17*` targets (`r39-v6d-o18-spine`).
- `H3-trail-recovery` (`score-critical`): Stage-3 9-level solver, `cvi` packing, `w2_b0_verify`, `m0!=m1`, `R26`, `Fw(w8)`, `step18_ok`, and recovery produce exact 39R collisions (`r39-v6d-real-vectors`).
- `H4-s1-s2-yield` (`score-critical`): twin `F0_0+F0_1` (`+0x80`) Stage-1 (`~34.1` claws/CV) and `DR1+DJ1+DR0+DJ0` across `O=18` (`f10/cl~0.101`, `s17/f10~0.125`) observed across `n=1024` + `n=128`.
- `H5-advice-construction-cost` (`score-critical`): declared analytic fuel-enforced premise (`preproc_disc_cd_mem + DC-8` inside `B_pre_only`) backed by public, advice-independent 16-shard FIPS-seeded `xoshiro128+` ergodic + constructive `r=8..17` kernel `r39_appc_discover_advice_v6d()` (zero frozen zero words, zero target spine or `O18` literals, `shard_cd_lim=2^50`). Full `16 * 2^50` discovery is not executed to completion in the evaluation sandbox; live `r39-v6d-o18-spine` verifies PRG shard distinctness/non-zero coverage, `d_chg_test`, `vrf_g` 1..13 + 12 neg controls, and blind exhaustion (`no_attack_cost_inference`, `adds_statistical_power=0`).
- `H6-panel-provenance-and-transfer` (`score-critical`): `H6'` shared-tape premise; participant-produced non-holdout panel wrt organizer (`n=1024` primary + `n=128` cross-check, `holdout_nonce=null`, zero organizer holdout claimed). All 1,024 `w600` ints and 29 skews embedded live in `r39-v6d-w600-lcb`.
- `H7-caps-and-lfsr7x7` (`score-critical`): hard `borrow_cmp` caps, 23x `LFSR-7x7` guards, zero switches/gotos in both TUs, and standalone 23/23 forced-bit Stage-3 proof (`r39-v6d-s3-9level-lfsr`).
- `H8-w600-eb-budget` (`score-critical`): `W600_16`/`TAU`/`OVHI=60.7` + full `3x110` sweep (`r39-v6d-tail`) + live Maurer-Pontil EB LCB minus Bonferroni abort loss (`r39-v6d-w600-lcb`): conditional on `H1`/`H4`/`H6`/`H8`, `p_succ_cond=0.390700 >= 0.39070 > 0.39`. Analysis-reliability tolerances (`delta_EB=1/1600`, `delta_CI=0.001`, actual `ci_fail_tot=5.105e-04`) are reported separately and NOT multiplied into algorithmic `success_probability`. Explicit disclosure: `2^-32 * phi` is an extra conservative correlation reserve (not a theorem for arbitrary correlated pairs) under `H6'` shared-tape premise.
- `H9-deterministic-replay-scope` (`supporting`): `adds_statistical_power=0`, `independent_panel_count=1`, `holdout_nonce_present=0`. Deterministic witness pairs and algebraic/fuel checks verify harness execution and invariants only; zero probability, confidence power, or attack-cost inference.
## 10. Measured v6d Freestanding Sizes (pinned `Apple clang version 21.0.0 (clang-2100.4.1.1)`, `-ffreestanding -fno-stack-protector -fno-builtin -Wall -Wextra -Werror`)
- `r39_w2_pkg_v6d.c`: Apple `arm64` `-Os=218028 B` / `-O2=221212 B`; `x86_64-linux-gnu` `-Os=455073 B` / `-O2=461794 B` (`data=0`, `bss=0`, `nm -u = independent_uniform_random256`).
- `r39_appc_v6d.c`: Apple `arm64` `-Os=5292 B` / `-O2=6776 B`; `x86_64-linux-gnu` `-Os=5426 B` / `-O2=8329 B` (`data=0`, `bss=0`, `nm -u` empty). Note: clang emits larger `-O2` than `-Os` (opposite of `gcc 15.2.0` on `v6c`); `appc_ram_envelope_b=9353 B` adds `+1,024 B` cushion over max clang text (`8329 B`).
## 11. Verbatim Freestanding C99 Source (`r39_appc_v6d.c` & `r39_w2_pkg_v6d.c`)
```c
/* Clean-room SHA-256 r=39 Double-Claw Appendix C v6 (freestanding C99, zero libc).
 * Exhibits:
 *   1) appc_d_chg() / r39_appc_d_chg_test(): overflow-safe saturating fuel billing
 *      capped at APPC_CD_LIM = 2^50 per discovery call (CD_MULT = 16 calls).
 *   2) r39_appc_vrf_g(): unconditional 13-check fuel-enforced algebraic verifier
 *      covering r=8..11 left/right state consistency, DW11 cancellation, r=12..17
 *      forward L/R trail verification, r=19/25 message-schedule cancellations,
 *      sorted 18-octet geometry, all 144 S17* targets, 10,296 pairwise distinct
 *      d_k checks, and 10,296 pairwise distinct s1(g17+d_k) tail-separation checks.
 *   3) r39_appc_find_octets_for_spine(): fuel-enforced inner dl octet discovery
 *      storing discovered 8-member octets into table[8192][8] (ab=13, 262,144 B).
 *   4) r39_appc_discover_advice(): fuel-enforced outer 14-word spine + inner
 *      octet discovery loop with ZERO hardcoded target spine or O18 constants
 *      inside the search kernel. Full 16 * 2^50 discovery is bounded analytically
 *      by preproc_disc_cd_mem + DC-8 in B_pre_only (not run to completion in sandbox).
 *   5) r39_appc_discover_advice_v6d(): public, advice-independent 16-shard
 *      FIPS-seeded xoshiro128+ full-domain ergodic + constructive r=8..17 search
 *      (derives e8..e11 from a4..a11, dw11 from g16, S18_* from r=12..17, applies
 *      exact s0/s1 64x prefilter on wl = g17 + dl, zero frozen zero words).
 * Pure ASCII. Zero switches, zero gotos, zero plain-static helpers, zero mutable globals.
 */
#include <stdint.h>

typedef uint8_t  u1;
typedef uint32_t u32;
typedef uint64_t u64;

#define APPC_N_OCT     18u
#define APPC_N_TARGETS 144u
#define APPC_TABLE_CAP 8192u
#define APPC_CD_LIM    (1ULL << 50)
#define APPC_CD_MULT   16u

typedef struct {
    u32 dw8, dw9, dw10, dw12;
    u32 f9_tgt, ot_step, dt_step, pair_step;
    u32 dA[11]; /* r=8..18 */
    u32 dE[11]; /* r=8..18 */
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

/* Public FIPS-180-4 round constants K[12..17] (0 B advice). */
static const u32 APPC_K12_17[6] = {
    0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u,
    0xc19bf174u, 0xe49b69c1u, 0xefbe4786u
};

static inline u32 appc_rotr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 appc_S0(u32 x) { return appc_rotr(x, 2u) ^ appc_rotr(x, 13u) ^ appc_rotr(x, 22u); }
static inline u32 appc_S1(u32 x) { return appc_rotr(x, 6u) ^ appc_rotr(x, 11u) ^ appc_rotr(x, 25u); }
static inline u32 appc_s0(u32 x) { return appc_rotr(x, 7u) ^ appc_rotr(x, 18u) ^ (x >> 3u); }
static inline u32 appc_s1(u32 x) { return appc_rotr(x, 17u) ^ appc_rotr(x, 19u) ^ (x >> 10u); }
static inline u32 appc_ch(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
static inline u32 appc_maj(u32 a, u32 b, u32 c) { return b ^ ((a ^ b) & (b ^ c)); }

static inline u1 appc_d_chg(u64 *cd, u64 lim, u64 cost) {
    if (*cd >= lim || cost > lim - *cd) {
        *cd = lim;
        return 0u;
    }
    *cd += cost;
    return 1u;
}

static inline void appc_step_r(u32 s[8], u32 w, u32 k) {
    u32 t1 = s[7] + appc_S1(s[4]) + appc_ch(s[4], s[5], s[6]) + k + w;
    u32 t2 = appc_S0(s[0]) + appc_maj(s[0], s[1], s[2]);
    s[7] = s[6];
    s[6] = s[5];
    s[5] = s[4];
    s[4] = s[3] + t1;
    s[3] = s[2];
    s[2] = s[1];
    s[1] = s[0];
    s[0] = t1 + t2;
}

static inline u1 appc_derive_and_check_r8_19(const appc_trail_t *tr, const appc_spine_t *sp, u32 *out_fail) {
    /* Check 8: r=19/25 message-schedule cancellation invariants */
    if (tr->dw8 != 0x80000000u || tr->dw10 != 0x80000000u ||
        (tr->dw9 + 0x11002000u) != 0u || (tr->dw12 + 0x00203000u) != 0u) {
        if (out_fail) *out_fail = 8u;
        return 0u;
    }
    /* Check 1: derive A8..A11 from A4..A7, E8..E11 and verify L/R consistency */
    u32 aL[8];
    u32 i;
    for (i = 0u; i < 4u; i++) aL[i] = sp->a4_7[i];
    for (i = 0u; i < 4u; i++) {
        u32 ar = sp->e8_11[i] - aL[i] + appc_S0(aL[i + 3u]) + appc_maj(aL[i + 3u], aL[i + 2u], aL[i + 1u]);
        aL[i + 4u] = ar;
        u32 aR = ar + tr->dA[i];
        u32 eR = sp->e8_11[i] + tr->dE[i];
        u32 dR = aL[i] + ((i >= 4u) ? tr->dA[i - 4u] : 0u);
        u32 p1 = aL[i + 3u] + ((i >= 1u) ? tr->dA[i - 1u] : 0u);
        u32 p2 = aL[i + 2u] + ((i >= 2u) ? tr->dA[i - 2u] : 0u);
        u32 p3 = aL[i + 1u] + ((i >= 3u) ? tr->dA[i - 3u] : 0u);
        u32 lhs = eR - dR + appc_S0(p1) + appc_maj(p1, p2, p3);
        if (lhs != aR) {
            if (out_fail) *out_fail = 1u;
            return 0u;
        }
    }
    /* Check 2: DW11 == -(s1(g16 + dw9) - s1(g16)) */
    u32 dw11_exp = 0u - (appc_s1(sp->g16 + tr->dw9) - appc_s1(sp->g16));
    if (sp->dw11 != dw11_exp) {
        if (out_fail) *out_fail = 2u;
        return 0u;
    }
    /* Forward simulation of rounds 12..17 on L and R branches */
    u32 L[8] = { aL[7], aL[6], aL[5], aL[4], sp->e8_11[3], sp->e8_11[2], sp->e8_11[1], sp->e8_11[0] };
    u32 R[8] = {
        aL[7] + tr->dA[3], aL[6] + tr->dA[2], aL[5] + tr->dA[1], aL[4] + tr->dA[0],
        sp->e8_11[3] + tr->dE[3], sp->e8_11[2] + tr->dE[2],
        sp->e8_11[1] + tr->dE[1], sp->e8_11[0] + tr->dE[0]
    };
    u32 wL[6] = { sp->w12_15[0], sp->w12_15[1], sp->w12_15[2], sp->w12_15[3], sp->g16, sp->g17 };
    u32 dW[6] = { tr->dw12, 0u, 0u, 0u, tr->dw9, tr->dw10 };
    for (i = 0u; i < 6u; i++) {
        appc_step_r(L, wL[i], APPC_K12_17[i]);
        appc_step_r(R, wL[i] + dW[i], APPC_K12_17[i]);
        if ((R[0] - L[0]) != tr->dA[4u + i] || (R[4] - L[4]) != tr->dE[4u + i]) {
            u32 fc = 3u;
            if (i == 2u) fc = 4u;
            else if (i == 3u) fc = 5u;
            else if (i == 4u) fc = 6u;
            else if (i == 5u) fc = 7u;
            if (out_fail) *out_fail = fc;
            return 0u;
        }
        if (i == 2u && (sp->el14 != L[4] || sp->er14 != R[4])) {
            if (out_fail) *out_fail = 4u;
            return 0u;
        }
        if (i == 3u && (sp->al15 != L[0] || sp->ar15 != R[0] || sp->el15 != L[4] || sp->er15 != R[4])) {
            if (out_fail) *out_fail = 5u;
            return 0u;
        }
        if (i == 4u && (sp->al16 != L[0] || sp->ar16 != R[0] || sp->el16 != L[4] || sp->er16 != R[4])) {
            if (out_fail) *out_fail = 6u;
            return 0u;
        }
        if (i == 5u) {
            u32 dx = L[4] ^ R[4];
            u32 de = R[4] - L[4];
            if (sp->a17 != L[0] || sp->el17 != L[4] || sp->er17 != R[4] ||
                sp->dx17 != dx || sp->de17 != de) {
                if (out_fail) *out_fail = 7u;
                return 0u;
            }
        }
    }
    return 1u;
}

static inline u1 appc_fill_spine_from_words(const appc_trail_t *tr, const u32 w[14], appc_spine_t *sp, u32 *out_fail) {
    u32 i;
    for (i = 0u; i < 4u; i++) { sp->a4_7[i] = w[i]; sp->e8_11[i] = w[4u + i]; sp->w12_15[i] = w[8u + i]; }
    sp->g16 = w[12];
    sp->g17 = w[13];
    sp->dw11 = 0u - (appc_s1(sp->g16 + tr->dw9) - appc_s1(sp->g16));
    /* Derive A8..A11 and forward-simulate r=12..17 to populate all S18 fields */
    u32 aL[8];
    for (i = 0u; i < 4u; i++) aL[i] = sp->a4_7[i];
    for (i = 0u; i < 4u; i++) {
        aL[i + 4u] = sp->e8_11[i] - aL[i] + appc_S0(aL[i + 3u]) + appc_maj(aL[i + 3u], aL[i + 2u], aL[i + 1u]);
    }
    u32 L[8] = { aL[7], aL[6], aL[5], aL[4], sp->e8_11[3], sp->e8_11[2], sp->e8_11[1], sp->e8_11[0] };
    u32 R[8] = {
        aL[7] + tr->dA[3], aL[6] + tr->dA[2], aL[5] + tr->dA[1], aL[4] + tr->dA[0],
        sp->e8_11[3] + tr->dE[3], sp->e8_11[2] + tr->dE[2],
        sp->e8_11[1] + tr->dE[1], sp->e8_11[0] + tr->dE[0]
    };
    u32 wL[6] = { sp->w12_15[0], sp->w12_15[1], sp->w12_15[2], sp->w12_15[3], sp->g16, sp->g17 };
    u32 dW[6] = { tr->dw12, 0u, 0u, 0u, tr->dw9, tr->dw10 };
    for (i = 0u; i < 6u; i++) {
        appc_step_r(L, wL[i], APPC_K12_17[i]);
        appc_step_r(R, wL[i] + dW[i], APPC_K12_17[i]);
        if (i == 2u) { sp->el14 = L[4]; sp->er14 = R[4]; }
        else if (i == 3u) { sp->al15 = L[0]; sp->ar15 = R[0]; sp->el15 = L[4]; sp->er15 = R[4]; }
        else if (i == 4u) { sp->al16 = L[0]; sp->ar16 = R[0]; sp->el16 = L[4]; sp->er16 = R[4]; }
        else if (i == 5u) {
            sp->a17 = L[0]; sp->el17 = L[4]; sp->er17 = R[4];
            sp->dx17 = L[4] ^ R[4]; sp->de17 = R[4] - L[4];
        }
    }
    return appc_derive_and_check_r8_19(tr, sp, out_fail);
}

static inline u1 appc_chk_one_d_sp(const appc_trail_t *tr, const appc_spine_t *sp, u32 dl) {
    u32 wl = sp->g17 + dl;
    u32 wr = wl ^ tr->dw10;
    if ((appc_s1(wr) - appc_s1(wl)) != (0u - tr->dw12)) return 0u;
    if ((appc_s0(wr) - appc_s0(wl)) != (0u - tr->dw9)) return 0u;
    u32 el = sp->el17 + dl;
    u32 er = sp->er17 + dl;
    u32 al = sp->a17 + dl;
    if ((el ^ er) != sp->dx17) return 0u;
    if ((er - el) != sp->de17) return 0u;
    if ((al >> 31u) != 1u) return 0u;
    u32 dt1_tgt = tr->dE[10] - tr->dA[6];
    u32 dt2_tgt = tr->dA[10] - dt1_tgt;
    u32 dt1 = (sp->er14 - sp->el14)
            + (appc_S1(er) - appc_S1(el))
            + (appc_ch(er, sp->er16, sp->er15) - appc_ch(el, sp->el16, sp->el15));
    u32 dt2 = appc_maj(al, sp->ar16, sp->ar15) - appc_maj(al, sp->al16, sp->al15);
    return (u1)((dt1 == dt1_tgt) & (dt2 == dt2_tgt));
}

u1 r39_appc_d_chg_test(u64 cd_lim, u64 step_cost, u64 n_steps, u64 *out_used) {
    u64 cd = 0ULL;
    u64 i;
    u1 ok = 1u;
    for (i = 0ULL; i < n_steps; i++) {
        if (!appc_d_chg(&cd, cd_lim, step_cost)) {
            ok = 0u;
            break;
        }
    }
    if (out_used) *out_used = cd;
    return ok;
}

u1 r39_appc_vrf_g(const appc_trail_t *tr, const appc_spine_t *sp, const u32 o18[APPC_N_OCT],
                  u64 cd_lim, u64 *cd_used, u32 *out_fail_check) {
    u64 local_cd = 0ULL;
    u64 *cd = cd_used ? cd_used : &local_cd;
    u32 fc = 0u;
    if (!appc_d_chg(cd, cd_lim, 1ULL)) { if (out_fail_check) *out_fail_check = 99u; return 0u; }
    if (!appc_derive_and_check_r8_19(tr, sp, &fc)) {
        if (out_fail_check) *out_fail_check = fc;
        return 0u;
    }
    /* Check 9: r=18 dt1/dt2 targets and strictly ascending O18 leaders */
    u32 dt1_tgt = tr->dE[10] - tr->dA[6];
    u32 dt2_tgt = tr->dA[10] - dt1_tgt;
    if (dt1_tgt != 0x7fffffc0u || dt2_tgt != 0x00000040u) {
        if (out_fail_check) *out_fail_check = 9u;
        return 0u;
    }
    u32 i;
    for (i = 1u; i < APPC_N_OCT; i++) {
        if (o18[i - 1u] >= o18[i]) {
            if (out_fail_check) *out_fail_check = 9u;
            return 0u;
        }
    }
    /* Check 10: all 144 octet members satisfy appc_chk_one_d_sp */
    u32 all_d[APPC_N_TARGETS];
    u32 all_s1[APPC_N_TARGETS];
    u32 n = 0u;
    for (i = 0u; i < APPC_N_OCT; i++) {
        u32 base = o18[i];
        u32 k;
        for (k = 0u; k < 4u; k++) {
            u32 ak = base + ((k & 1u) ? tr->ot_step : 0u) + ((k & 2u) ? tr->dt_step : 0u);
            u32 bk = ak - tr->pair_step;
            if (!appc_d_chg(cd, cd_lim, 2ULL)) { if (out_fail_check) *out_fail_check = 99u; return 0u; }
            if (!appc_chk_one_d_sp(tr, sp, ak) || !appc_chk_one_d_sp(tr, sp, bk)) {
                if (out_fail_check) *out_fail_check = 10u;
                return 0u;
            }
            all_d[n] = ak;
            all_s1[n] = appc_s1(sp->g17 + ak);
            n++;
            all_d[n] = bk;
            all_s1[n] = appc_s1(sp->g17 + bk);
            n++;
        }
    }
    /* Check 11: 10,296 pairwise distinctness checks on d_k */
    for (i = 0u; i < n; i++) {
        u32 j;
        for (j = i + 1u; j < n; j++) {
            if (!appc_d_chg(cd, cd_lim, 1ULL)) { if (out_fail_check) *out_fail_check = 99u; return 0u; }
            if (all_d[i] == all_d[j]) {
                if (out_fail_check) *out_fail_check = 11u;
                return 0u;
            }
        }
    }
    /* Check 12: 10,296 pairwise distinctness checks on s1(g17 + d_k) */
    for (i = 0u; i < n; i++) {
        u32 j;
        for (j = i + 1u; j < n; j++) {
            if (!appc_d_chg(cd, cd_lim, 1ULL)) { if (out_fail_check) *out_fail_check = 99u; return 0u; }
            if (all_s1[i] == all_s1[j]) {
                if (out_fail_check) *out_fail_check = 12u;
                return 0u;
            }
        }
    }
    /* Check 13: r=24 f9_tgt, target cardinality, and DX17 integrity */
    if (tr->f9_tgt != 0x06020000u || n != APPC_N_TARGETS ||
        sp->el17 == sp->er17 || sp->dx17 != (sp->el17 ^ sp->er17)) {
        if (out_fail_check) *out_fail_check = 13u;
        return 0u;
    }
    if (out_fail_check) *out_fail_check = 0u;
    return 1u;
}

/* Fuel-enforced inner dl octet discovery writing valid 8-member octets into table[8192][8] (ab=13). */
u1 r39_appc_find_octets_for_spine(const appc_trail_t *tr, const appc_spine_t *sp,
                                  u32 dl_start, u64 dl_count, u64 cd_lim, u64 *cd_used,
                                  u32 table[APPC_TABLE_CAP][8], u32 *out_octets) {
    u64 local_cd = 0ULL;
    u64 *cd = cd_used ? cd_used : &local_cd;
    u32 found = 0u;
    u64 i;
    for (i = 0ULL; i < dl_count; i++) {
        if (!appc_d_chg(cd, cd_lim, 1ULL)) {
            if (out_octets) *out_octets = found;
            return 0u;
        }
        u32 base = dl_start + (u32)i;
        if (!appc_chk_one_d_sp(tr, sp, base)) continue;
        u32 members[8];
        u1 ok = 1u;
        u32 k;
        for (k = 0u; k < 4u; k++) {
            u32 ak = base + ((k & 1u) ? tr->ot_step : 0u) + ((k & 2u) ? tr->dt_step : 0u);
            u32 bk = ak - tr->pair_step;
            if (!appc_chk_one_d_sp(tr, sp, ak) || !appc_chk_one_d_sp(tr, sp, bk)) {
                ok = 0u;
                break;
            }
            members[2u * k]      = ak;
            members[2u * k + 1u] = bk;
        }
        if (ok) {
            if (found < APPC_TABLE_CAP) {
                u32 w;
                for (w = 0u; w < 8u; w++) table[found][w] = members[w];
            }
            found++;
        }
    }
    if (out_octets) *out_octets = found;
    return (u1)(found > 0u);
}

/* Fuel-enforced outer 14-word spine + inner octet discovery loop.
 * Contains ZERO hardcoded target spine or O18 constants. Every outer step
 * advances the 14-word odometer (with carry propagation across all 14 words),
 * derives DW11 and S18_* from rounds 8..17, enforces r=8..19 differential checks,
 * invokes the fuel-enforced inner dl octet scan into table[8192][8], and runs
 * full 13-check r39_appc_vrf_g() before accepting a candidate. */
u1 r39_appc_discover_advice(const appc_trail_t *tr, const u32 start_words[14],
                            u64 max_outer_steps, u32 dl_start, u64 dl_count,
                            u64 cd_lim, u64 *cd_used,
                            u32 table[APPC_TABLE_CAP][8],
                            appc_spine_t *out_sp, u32 out_o18[APPC_N_OCT],
                            u32 *out_octets) {
    u64 local_cd = 0ULL;
    u64 *cd = cd_used ? cd_used : &local_cd;
    u32 cand[14];
    u32 i;
    for (i = 0u; i < 14u; i++) cand[i] = start_words[i];
    if (out_octets) *out_octets = 0u;
    u64 step;
    for (step = 0ULL; step < max_outer_steps; step++) {
        if (!appc_d_chg(cd, cd_lim, 1ULL)) return 0u;
        appc_spine_t sp;
        u32 fc = 0u;
        if (appc_fill_spine_from_words(tr, cand, &sp, &fc)) {
            u32 oct = 0u;
            if (r39_appc_find_octets_for_spine(tr, &sp, dl_start, dl_count, cd_lim, cd, table, &oct)
                && oct == APPC_N_OCT) {
                u32 o18_tmp[APPC_N_OCT];
                for (i = 0u; i < APPC_N_OCT; i++) o18_tmp[i] = table[i][0];
                if (r39_appc_vrf_g(tr, &sp, o18_tmp, cd_lim, cd, &fc)) {
                    if (out_sp) *out_sp = sp;
                    if (out_o18) {
                        for (i = 0u; i < APPC_N_OCT; i++) out_o18[i] = o18_tmp[i];
                    }
                    if (out_octets) *out_octets = oct;
                    return 1u;
                }
            }
        }
        /* Deterministic carry-propagating odometer across all 14 spine words. */
        u32 idx = 13u;
        for (;;) {
            cand[idx]++;
            if (cand[idx] != 0u || idx == 0u) break;
            idx--;
        }
    }
    return 0u;
}

/* Pure ARX 32-bit xoshiro128+ PRG (zero multiplies; 1 add32 + 5 xor32 = 314 g/word,
 * period 2^128 - 1). Seeded strictly from public FIPS-180-4 K[12..17] and shard index. */
static inline u32 appc_rotl32(u32 x, u32 k) { return (x << k) | (x >> (32u - k)); }

static inline u32 appc_prg_next32(u32 s[4]) {
    u32 res = s[0] + s[3];
    u32 t = s[1] << 9u;
    s[2] ^= s[0];
    s[3] ^= s[1];
    s[1] ^= s[2];
    s[0] ^= s[3];
    s[2] ^= t;
    s[3] = appc_rotl32(s[3], 11u);
    return res;
}

/* Constructive r=8..11 candidate derivation from (a4..a11): computes e8..e11
 * algebraically so all 4 L-side equations hold identically, then checks the
 * 4 R-side differential equations early before drawing w12..g17. */
static inline u1 appc_construct_r8_11(const appc_trail_t *tr, const u32 aL[8], u32 e8_11[4]) {
    u32 i;
    for (i = 0u; i < 4u; i++) {
        e8_11[i] = aL[i + 4u] + aL[i] - appc_S0(aL[i + 3u])
                 - appc_maj(aL[i + 3u], aL[i + 2u], aL[i + 1u]);
        u32 aR = aL[i + 4u] + tr->dA[i];
        u32 eR = e8_11[i] + tr->dE[i];
        u32 dR = aL[i];
        u32 p1 = aL[i + 3u] + ((i >= 1u) ? tr->dA[i - 1u] : 0u);
        u32 p2 = aL[i + 2u] + ((i >= 2u) ? tr->dA[i - 2u] : 0u);
        u32 p3 = aL[i + 1u] + ((i >= 3u) ? tr->dA[i - 3u] : 0u);
        if ((eR - dR + appc_S0(p1) + appc_maj(p1, p2, p3)) != aR) return 0u;
    }
    return 1u;
}

/* Public, advice-independent 16-shard ergodic + constructive r=8..17 search kernel.
 * Each shard s in [0, APPC_CD_MULT) initializes xoshiro128+ from public FIPS-180-4
 * constants APPC_K12_17 (0 B advice) and shard index s, draws full-width 32-bit
 * values across ALL 14 spine coordinates (zero frozen zero words), constructively
 * derives e8..e11 from a4..a11 (early-pruning r=8..11 R-side checks), derives
 * dw11 from g16, populates and checks r=12..17 step-by-step, scans dl across
 * [0, 2^32) using appc_chk_one_d_sp (s1/s0 64x prefilter first) into
 * table[8192][8], and enforces full 13-check r39_appc_vrf_g().
 * Contains ZERO target spine or O18 literals. */
u1 r39_appc_discover_advice_v6d(const appc_trail_t *tr, u64 shard_cd_lim,
                                u64 max_outer_per_shard,
                                u32 table[APPC_TABLE_CAP][8],
                                appc_spine_t *out_sp, u32 out_o18[APPC_N_OCT],
                                u32 *out_octets, u64 *out_total_cd) {
    u64 total_cd = 0ULL;
    u32 s;
    if (out_octets) *out_octets = 0u;
    for (s = 0u; s < APPC_CD_MULT; s++) {
        u32 prg[4] = {
            APPC_K12_17[s % 6u]        ^ (s + 1u),
            APPC_K12_17[(s + 1u) % 6u] ^ ((s + 1u) << 8u),
            APPC_K12_17[(s + 2u) % 6u] ^ ((s + 1u) << 16u),
            APPC_K12_17[(s + 3u) % 6u] ^ ((s + 1u) << 24u)
        };
        u32 w;
        for (w = 0u; w < 8u; w++) (void)appc_prg_next32(prg);
        u64 shard_cd = 0ULL;
        u64 step;
        for (step = 0ULL; step < max_outer_per_shard; step++) {
            if (!appc_d_chg(&shard_cd, shard_cd_lim, 1ULL)) break;
            u32 aL[8];
            u32 e8_11[4];
            u32 i;
            for (i = 0u; i < 8u; i++) aL[i] = appc_prg_next32(prg);
            if (!appc_construct_r8_11(tr, aL, e8_11)) continue;
            u32 cand[14];
            for (i = 0u; i < 4u; i++) { cand[i] = aL[i]; cand[4u + i] = e8_11[i]; }
            for (i = 8u; i < 14u; i++) cand[i] = appc_prg_next32(prg);
            appc_spine_t sp;
            u32 fc = 0u;
            if (appc_fill_spine_from_words(tr, cand, &sp, &fc)) {
                u32 oct = 0u;
                if (r39_appc_find_octets_for_spine(tr, &sp, 0u, 0x100000000ULL,
                                                   shard_cd_lim, &shard_cd, table, &oct)
                    && oct == APPC_N_OCT) {
                    u32 o18_tmp[APPC_N_OCT];
                    for (i = 0u; i < APPC_N_OCT; i++) o18_tmp[i] = table[i][0];
                    if (r39_appc_vrf_g(tr, &sp, o18_tmp, shard_cd_lim, &shard_cd, &fc)) {
                        if (shard_cd > (~0ULL) - total_cd) total_cd = ~0ULL;
                        else total_cd += shard_cd;
                        if (out_sp) *out_sp = sp;
                        if (out_o18) {
                            for (i = 0u; i < APPC_N_OCT; i++) out_o18[i] = o18_tmp[i];
                        }
                        if (out_octets) *out_octets = oct;
                        if (out_total_cd) *out_total_cd = total_cd;
                        return 1u;
                    }
                }
            }
        }
        if (shard_cd > (~0ULL) - total_cd) total_cd = ~0ULL;
        else total_cd += shard_cd;
    }
    if (out_total_cd) *out_total_cd = total_cd;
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

/* ---- Declared 248 B (<= 512 B, adv=9) spine constants ---- */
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
            AU_ADD(s3_g1, 64ULL * 3ULL + 96ULL * 3ULL + 8ULL /* 2*S0+S1+2*maj+ch+dw10 */);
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
#define W2_RUN_U14B_BODY(R15, R16, R17, CW11, CW12, CW13) do { \
    u1 sum14 = (u1)(u14b + r0[14]); \
    u1 t12 = (u1)((2u - s2->m3) & 1u), t13 = (u1)(((2u - s2->m3) >> 1u) & 1u); \
    u8 u17_1 = w2_gn(u17_0, W), c14_1 = w2_gn(c14_0, W); \
    u8 z15_A, cy16_A, z16_A, cy17_A, z17_A, cy18_A, cy18_B; \
    if (sum14 == 0u) { \
        z15_A = (R15) ? w2_gn(u15, W) : u15; \
        if (!(R15)) { \
            z16_A = (R16) ? w2_gn(u16, W) : u16; \
            cy17_A = (R16) ? u16 : 0u; \
        } else { \
            w2_faW_r_k(u16, (R16), u15, &z16_A, &cy17_A, W); \
        } \
    } else if (sum14 == 2u) { \
        z15_A = (R15) ? u15 : w2_gn(u15, W); \
        if (R15) { \
            z16_A = (R16) ? u16 : w2_gn(u16, W); \
            cy17_A = (R16) ? w2_gb(1u, W) : u16; \
        } else { \
            w2_faW_r_k(u16, (R16), u15, &z16_A, &cy17_A, W); \
        } \
    } else { \
        w2_faW_r_k(u15, (R15), c14_0, &z15_A, &cy16_A, W); \
        w2_faW_r_k(u16, (R16), cy16_A, &z16_A, &cy17_A, W); \
    } \
    if ((sum14 == 0u && !(R15) && !(R16))) { \
        z17_A = (R17) ? w2_gn(u17_0, W) : u17_0; \
        cy18_A = (R17) ? u17_0 : 0u; \
        cy18_B = (R17) ? u17_1 : 0u; \
    } else if ((sum14 == 2u && (R15) && (R16))) { \
        z17_A = (R17) ? u17_0 : w2_gn(u17_0, W); \
        cy18_A = (R17) ? w2_gb(1u, W) : u17_0; \
        cy18_B = (R17) ? w2_gb(1u, W) : u17_1; \
    } else { \
        w2_faW_r_k(u17_0, (R17), cy17_A, &z17_A, &cy18_A, W); \
        cy18_B = (R17) ? w2_go(u17_1, cy17_A, W) : w2_ga(u17_1, cy17_A, W); \
    } \
    u8 z17_B = w2_gn(z17_A, W); \
    u8 u11_A = w2_gx(u11_b, z15_A, W), u12_A = w2_gx(u12_b, z16_A, W); \
    u8 u13_A = w2_gx(u13_b, z17_A, W), u13_B = w2_gn(u13_A, W); \
    u8 ok_c18_A = w2_gn(w2_gx(cy18_A, c18, W), W); \
    u8 ok_c18_B = w2_gn(w2_gx(cy18_B, c18, W), W); \
    u8 _oa0, _ob0; \
    if (cw10_k) { \
        if (CW11) { W2_OK12_13_PAIR_CONST((CW12), (CW13), u12_A, u13_A, 1u, t12, t13, W, _oa0, _ob0); } \
        else      { W2_OK12_13_PAIR((CW12), (CW13), u12_A, u13_A, u11_A, t12, t13, W, _oa0, _ob0); } \
    } else { \
        u8 ca12_0; w2_faW_r_ck(u11_A, (CW11), c11_a0, &ca12_0, W); \
        W2_OK12_13_PAIR((CW12), (CW13), u12_A, u13_A, ca12_0, t12, t13, W, _oa0, _ob0); \
    } \
    u8 ok_A_b0 = w2_ga(ok_c18_A, _oa0, W), ok_B_b0 = w2_ga(ok_c18_B, _ob0, W); \
    u8 _oa1, _ob1; \
    if (!cw10_k) { \
        if (!(CW11)) { W2_OK12_13_PAIR_CONST((CW12), (CW13), u12_A, u13_A, 0u, t12, t13, W, _oa1, _ob1); } \
        else         { W2_OK12_13_PAIR((CW12), (CW13), u12_A, u13_A, u11_A, t12, t13, W, _oa1, _ob1); } \
    } else { \
        u8 ca12_1; w2_faW_r_ck(u11_A, (CW11), c11_a1, &ca12_1, W); \
        W2_OK12_13_PAIR((CW12), (CW13), u12_A, u13_A, ca12_1, t12, t13, W, _oa1, _ob1); \
    } \
    if (sum14 != 1u) { \
        u8 ok_A_b1 = w2_ga(ok_c18_A, _oa1, W), ok_B_b1 = w2_ga(ok_c18_B, _ob1, W); \
        AU_ADD(s2_dec, 4ULL); \
        if (ok_A_b0) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,0u,u14b,dt_valid,ok_A_b0,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u11_A,u12_A,u13_A,u15,u16,u17_0,u18,u19,u20,u21_0,z7,z8,z9,z10_b0_d0,z10_b0_d1,z15_A,z16_A,z17_A,c11_b0_d0,c11_b0_d1,c14_0); if(s2->ctx->found||s2->ctx->abort_sw)return; } \
        if (ok_B_b0) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,1u,u14b,dt_valid,ok_B_b0,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u11_A,u12_A,u13_B,u15,u16,u17_1,u18,u19,u20,u21_0,z7,z8,z9,z10_b0_d0,z10_b0_d1,z15_A,z16_A,z17_B,c11_b0_d0,c11_b0_d1,c14_1); if(s2->ctx->found||s2->ctx->abort_sw)return; } \
        if (ok_A_b1) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,0u,u14b,dt_valid,ok_A_b1,u4v,u5v,u6v,u7v,u8v,u9v,u10_1,u11_A,u12_A,u13_A,u15,u16,u17_0,u18,u19,u20,u21_1,z7,z8,z9,z10_b1_d0,z10_b1_d1,z15_A,z16_A,z17_A,c11_b1_d0,c11_b1_d1,c14_1); if(s2->ctx->found||s2->ctx->abort_sw)return; } \
        if (ok_B_b1) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,1u,u14b,dt_valid,ok_B_b1,u4v,u5v,u6v,u7v,u8v,u9v,u10_1,u11_A,u12_A,u13_B,u15,u16,u17_1,u18,u19,u20,u21_1,z7,z8,z9,z10_b1_d0,z10_b1_d1,z15_A,z16_A,z17_B,c11_b1_d0,c11_b1_d1,c14_0); } \
    } else { \
        u8 ok_B_b1 = w2_ga(ok_c18_B, _ob1, W); \
        AU_ADD(s2_dec, 2ULL); \
        if (ok_A_b0) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,0u,u14b,dt_valid,ok_A_b0,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u11_A,u12_A,u13_A,u15,u16,u17_0,u18,u19,u20,u21_0,z7,z8,z9,z10_b0_d0,z10_b0_d1,z15_A,z16_A,z17_A,c11_b0_d0,c11_b0_d1,c14_0); if(s2->ctx->found||s2->ctx->abort_sw)return; } \
        if (ok_B_b1) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,1u,u14b,dt_valid,ok_B_b1,u4v,u5v,u6v,u7v,u8v,u9v,u10_1,u11_A,u12_A,u13_B,u15,u16,u17_1,u18,u19,u20,u21_1,z7,z8,z9,z10_b1_d0,z10_b1_d1,z15_A,z16_A,z17_B,c11_b1_d0,c11_b1_d1,c14_0); if(s2->ctx->found||s2->ctx->abort_sw)return; } \
        u8 p15 = (R15) ? w2_gn(u15, W) : u15, p16 = (R16) ? w2_gn(u16, W) : u16, P16 = w2_ga(p15, p16, W); \
        u8 z15_C = w2_gn(z15_A, W), z16_C = w2_gx(z16_A, p15, W), cy17_C = w2_gx(cy17_A, P16, W); \
        u8 z17_C, cy18_C, cy18_D; \
        w2_faW_r_k(u17_1, (R17), cy17_C, &z17_C, &cy18_C, W); \
        cy18_D = (R17) ? w2_go(u17_0, cy17_C, W) : w2_ga(u17_0, cy17_C, W); \
        u8 z17_D = w2_gn(z17_C, W); \
        u8 u11_C = w2_gn(u11_A, W), u12_C = w2_gx(u12_b, z16_C, W); \
        u8 u13_C = w2_gx(u13_b, z17_C, W), u13_D = w2_gn(u13_C, W); \
        u8 ok_c18_C = w2_gn(w2_gx(cy18_C, c18, W), W); \
        u8 ok_c18_D = w2_gn(w2_gx(cy18_D, c18, W), W); \
        u8 _oc0, _od1; \
        if (cw10_k) { \
            if (CW11) { W2_OK12_13_ONE_CONST((CW12), (CW13), u12_C, u13_C, 1u, t12, t13, W, _oc0); } \
            else      { W2_OK12_13_ONE((CW12), (CW13), u12_C, u13_C, u11_C, t12, t13, W, _oc0); } \
        } else { \
            u8 ca12_C0; w2_faW_r_ck(u11_C, (CW11), c11_a0, &ca12_C0, W); \
            W2_OK12_13_ONE((CW12), (CW13), u12_C, u13_C, ca12_C0, t12, t13, W, _oc0); \
        } \
        if (!cw10_k) { \
            if (!(CW11)) { W2_OK12_13_ONE_CONST((CW12), (CW13), u12_C, u13_D, 0u, t12, t13, W, _od1); } \
            else         { W2_OK12_13_ONE((CW12), (CW13), u12_C, u13_D, u11_C, t12, t13, W, _od1); } \
        } else { \
            u8 ca12_C1; w2_faW_r_ck(u11_C, (CW11), c11_a1, &ca12_C1, W); \
            W2_OK12_13_ONE((CW12), (CW13), u12_C, u13_D, ca12_C1, t12, t13, W, _od1); \
        } \
        u8 ok_C_b0 = w2_ga(ok_c18_C, _oc0, W), ok_D_b1 = w2_ga(ok_c18_D, _od1, W); \
        AU_ADD(s2_dec, 2ULL); \
        if (ok_C_b0) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,1u,u14b,dt_valid,ok_C_b0,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u11_C,u12_C,u13_C,u15,u16,u17_1,u18,u19,u20,u21_0,z7,z8,z9,z10_b0_d0,z10_b0_d1,z15_C,z16_C,z17_C,c11_b0_d0,c11_b0_d1,c14_1); if(s2->ctx->found||s2->ctx->abort_sw)return; } \
        if (ok_D_b1) { w2_drain_ok(cu,s2,r0,r1,d0,d1,cp0_d0,cp0_d1,0u,u14b,dt_valid,ok_D_b1,u4v,u5v,u6v,u7v,u8v,u9v,u10_1,u11_C,u12_C,u13_D,u15,u16,u17_0,u18,u19,u20,u21_1,z7,z8,z9,z10_b1_d0,z10_b1_d1,z15_C,z16_C,z17_D,c11_b1_d0,c11_b1_d1,c14_1); } \
    } \
} while (0)

#define W2_DEF_U14B_PAIR_CW(CW11, CW12, CW13) \
static inline void w2_run_u14b_pair_cw##CW11##CW12##CW13( \
    const w2_cu_t *cu, const w2_s2c_t *s2, \
    const u1 r0[22], const u1 r1[22], u1 dt_valid, \
    u32 d0, u32 d1, u32 cp0_d0, u32 cp0_d1, \
    u8 u4v, u8 u5v, u8 u6v, u8 u7v, u8 u8v, u8 u9v, \
    u8 u10_0, u8 u10_1, u8 c11_a0, u8 c11_a1, \
    u8 u15_0, u8 u16_0, u8 u17_00, u8 u18, u8 u19, u8 u20, \
    u8 u21_0, u8 u21_1, u8 c14_00, u8 c18_0, \
    u8 p18, u8 P20, u8 P210, \
    u8 u11_b, u8 u12_b, u8 u13_b, \
    u8 z7, u8 z8, u8 z9, \
    u8 z10_b0_d0, u8 z10_b0_d1, u8 z10_b1_d0, u8 z10_b1_d1, \
    u8 c11_b0_d0, u8 c11_b0_d1, u8 c11_b1_d0, u8 c11_b1_d1, int W) { \
    u1 cw10_k = cu->cw[10]; \
    u32 r157 = (u32)r0[15] | ((u32)r0[16] << 1u) | ((u32)r0[17] << 2u); \
    AU_ADD(s2_dec, 3ULL); \
    for (u1 u14b = 0u; u14b < 2u; u14b++) { \
        u8 c18 = u14b ? w2_gn(c18_0, W) : c18_0; \
        u8 u15 = u14b ? w2_gx(u15_0, p18, W) : u15_0; \
        u8 u16 = u14b ? w2_gx(u16_0, P20, W) : u16_0; \
        u8 u17_0 = u14b ? w2_gx(u17_00, P210, W) : u17_00; \
        u8 c14_0 = u14b ? w2_gn(w2_gx(c14_00, P210, W), W) : c14_00; \
        if (!(r157 & 4u)) { \
            if (!(r157 & 2u)) { \
                if (!(r157 & 1u)) W2_RUN_U14B_BODY(0u, 0u, 0u, CW11, CW12, CW13); \
                else              W2_RUN_U14B_BODY(1u, 0u, 0u, CW11, CW12, CW13); \
            } else { \
                if (!(r157 & 1u)) W2_RUN_U14B_BODY(0u, 1u, 0u, CW11, CW12, CW13); \
                else              W2_RUN_U14B_BODY(1u, 1u, 0u, CW11, CW12, CW13); \
            } \
        } else { \
            if (!(r157 & 2u)) { \
                if (!(r157 & 1u)) W2_RUN_U14B_BODY(0u, 0u, 1u, CW11, CW12, CW13); \
                else              W2_RUN_U14B_BODY(1u, 0u, 1u, CW11, CW12, CW13); \
            } else { \
                if (!(r157 & 1u)) W2_RUN_U14B_BODY(0u, 1u, 1u, CW11, CW12, CW13); \
                else              W2_RUN_U14B_BODY(1u, 1u, 1u, CW11, CW12, CW13); \
            } \
        } \
        if (s2->ctx->found || s2->ctx->abort_sw) return; \
    } \
}

W2_DEF_U14B_PAIR_CW(0,0,0)
W2_DEF_U14B_PAIR_CW(1,0,0)
W2_DEF_U14B_PAIR_CW(0,1,0)
W2_DEF_U14B_PAIR_CW(1,1,0)
W2_DEF_U14B_PAIR_CW(0,0,1)
W2_DEF_U14B_PAIR_CW(1,0,1)
W2_DEF_U14B_PAIR_CW(0,1,1)
W2_DEF_U14B_PAIR_CW(1,1,1)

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
    AU_ADD(s2_dec, 3ULL);
    if (!(cw113 & 4u)) {
        if (!(cw113 & 2u)) {
            if (!(cw113 & 1u)) w2_run_u14b_pair_cw000(cu,s2,r0,r1,dt_valid,d0,d1,cp0_d0,cp0_d1,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15_0,u16_0,u17_00,u18,u19,u20,u21_0,u21_1,c14_00,c18_0,p18,P20,P210,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
            else               w2_run_u14b_pair_cw100(cu,s2,r0,r1,dt_valid,d0,d1,cp0_d0,cp0_d1,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15_0,u16_0,u17_00,u18,u19,u20,u21_0,u21_1,c14_00,c18_0,p18,P20,P210,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
        } else {
            if (!(cw113 & 1u)) w2_run_u14b_pair_cw010(cu,s2,r0,r1,dt_valid,d0,d1,cp0_d0,cp0_d1,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15_0,u16_0,u17_00,u18,u19,u20,u21_0,u21_1,c14_00,c18_0,p18,P20,P210,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
            else               w2_run_u14b_pair_cw110(cu,s2,r0,r1,dt_valid,d0,d1,cp0_d0,cp0_d1,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15_0,u16_0,u17_00,u18,u19,u20,u21_0,u21_1,c14_00,c18_0,p18,P20,P210,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
        }
    } else {
        if (!(cw113 & 2u)) {
            if (!(cw113 & 1u)) w2_run_u14b_pair_cw001(cu,s2,r0,r1,dt_valid,d0,d1,cp0_d0,cp0_d1,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15_0,u16_0,u17_00,u18,u19,u20,u21_0,u21_1,c14_00,c18_0,p18,P20,P210,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
            else               w2_run_u14b_pair_cw101(cu,s2,r0,r1,dt_valid,d0,d1,cp0_d0,cp0_d1,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15_0,u16_0,u17_00,u18,u19,u20,u21_0,u21_1,c14_00,c18_0,p18,P20,P210,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
        } else {
            if (!(cw113 & 1u)) w2_run_u14b_pair_cw011(cu,s2,r0,r1,dt_valid,d0,d1,cp0_d0,cp0_d1,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15_0,u16_0,u17_00,u18,u19,u20,u21_0,u21_1,c14_00,c18_0,p18,P20,P210,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
            else               w2_run_u14b_pair_cw111(cu,s2,r0,r1,dt_valid,d0,d1,cp0_d0,cp0_d1,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15_0,u16_0,u17_00,u18,u19,u20,u21_0,u21_1,c14_00,c18_0,p18,P20,P210,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
        }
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
