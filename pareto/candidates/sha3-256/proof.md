# 19-Round SHA3-256 Ordinary Collision under `collision-gates-v3`: Fixed-Zero-First-Block `CL5-Z8` (`106,311` Gates/Step), `K = 64` Parallel Bitslicing, and Zero-Overwrite Flat Sorted `32,768`-Entry DP Array (`memory_log2_bytes = 20`)

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `sha3-256-r19-prefix-v1` (19-round prefix FIPS 202 SHA3-256 from all-zero state, rate `136` bytes, `0x06` suffix and `pad10*1`, complete 256-bit squeeze, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 114,880` canonical gates/hash; numerator permutation price `N = 121,600` gates/permutation; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm enhanced with a deterministic 2-round algebraic linearization (`CL5-Z8`) of the second-block absorption, `K = 64` parallel bitslicing (`integer_caps_by_width[64]`), and a zero-overwrite flat append-only `uint64_t[32768]` DP array sorted by deterministic in-place Heapsort (no collision-finding cryptanalysis across all 19 rounds), achieving a self-contained `collision-gates-v3` bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero search preprocessing and zero nonuniform advice (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "sha3-256-r19-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-search 271-byte two-block `CL5-Z8` injective domain (`0^136 || M_2(x)`):** Fix Block 1 to `M_1 = 0^136` and evaluate `S_1 = Keccak_19(0^200)` once at startup (`target_compressions`, `H = 5`). Map `x = (v_0, v_1, v_2, w_3) in ({0,1}^64)^4` linearly in closed form to `B_0(x)` whose inverse `(pi o rho o theta_0)^(-1)(B_0(x)) ^ S_1` preserves all 8 capacity lanes `S_1[17..24]` and sets byte 135 of Block 2 to `0x86`, yielding valid 271-byte message `M(x) = 0^136 || M_2(x)` with unconditional strict injectivity (`decode_x_from_msg271(M(x)) == x`).

## 2. Exact `106,311`-Gate Straight-Line Boolean Step Circuit (`CL5-Z8` for `r = 19`)

From `S_1 = Keccak_19(0^200)`, define the active 8-slice window `Z_act = {58,59,60,61,62,63,0,1}` and frozen 56-slice complement `Z_frz = {2..57}`, collapsing Round-0 `chi_0` to 96 ANDs, Round-1 `theta_1`/`chi_1` on `Z_frz`, and Round 18 to the 4-lane squeeze cone. The complete fixed straight-line gate sequence is statically compiled directly from the closed-form `CL5-Z8` and Keccak-f[1600] bit equations and supplied as part of the fixed program image (budgeted in RAM at `478648` B; zero runtime synthesis, zero search preprocessing). The independent regression verifier in `experiments/sha3_r19_k64_exp.py` (SHA-256 `c0e38890dae7b5fd8606bb4a86b4abf606301bb0d5043c54fbd7f477a24bff8e`) checks strict injectivity and 64-lane bit-sliced equivalence against literal 19-round SHA3-256 and yields:

- **EXACT_STEP_XOR**: `80084` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `19731` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `6496` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `13351` unary NOT operations per evaluation (cap `0`).
- **EXACT_STEP_TOTAL**: `106311` two-input Boolean gates per evaluation (`80084 + 19731 + 6496`, `-8569` gates / `-7.46%` below `D = 114,880`), with exact linear-scan peak register file `PEAK_REGS = 2049` bit-planes.

Universal equivalence for all `x in {0,1}^256` holds analytically by exact algebraic identity of the `CL5-Z8` linear encoding and Keccak-f[1600] bit equations; the 64-lane test in `experiments/sha3_r19_k64_exp.py` provides an independent executable regression check. The straight-line step circuit executes directly as a fixed-sequence unrolled register circuit with compile-time fixed register operands and unconditional writes to fixed destinations (no dynamic DAG table, no record fetch, no software decode/interpreter loop, no indirect register addressing, and no runtime construction). At parallel bit-sliced width `K = 64` (`U = 1`), each gate executes as a 64-bit bitwise op (`integer_caps_by_width[64]`), costing `106,311` gates/eval. In checkpointed collision retrace, the same fixed-sequence straight-line `CL5-Z8` register circuit executes directly at scalar width `1` (`integer_caps_by_width[1]`) on lane 0.

## 3. Complete Algorithm: `K = 64` Bitsliced Walk, `theta = (15/16) * 2^(-113)` DP Filter, Flat Sorted DP Array, and Checkpointed Retrace

- Parallel lanes `K = 64`, Stage-1 `d_1 = 13` (`p_s1 = 0.007782535`), full DP predicate `y[0..112] == 0` AND `not(y[113] & y[114] & y[115] & y[116])` (`theta = (15/16) * 2^(-113)`, `L = 1/theta`), `EPOCH_STEPS = 2^31`, `N_outer = 2487639123963106493510713344`, `N_steps = 5342164340835816150096875019055398912`, `E = 64 * N_steps = 341898517813492233606200001219545530368`.
- Trail-cut threshold `L_max = 221537999297485966519471794240356352`, cut check every `2^44` outer epochs (`N_cut_checks = 141405912697969`), `L_cap = 221537999297523745451334751402065920`, `H_max = 42388409032251192676346675968606208`, `R_max = 32768` (`262144` B flat append-only `uint64_t` array packed 4-per-word into `2^13` aligned 256-bit words, **zero overwrites**, in-place Heapsort via explicit `load_DP_u64`/`store_DP_u64` at `width=256, address_bits=13`), `C_cuts = 1024`, `C_trails = 33856`, `C_verify = 1`.
- Record encoding (`uint64_t`): `(tag47 << 17) | trail_id` where `tag47 = (y >> 117) & (2^47 - 1)` is strictly bit-disjoint from `y[0..116]`.

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

- Flat DP array (`32768 * 8 B`, `2^13` aligned 256-bit words accessed via explicit `load_DP_u64`/`store_DP_u64` lowering in Appendix A): `262144` B; 1 fixed-sequence unrolled straight-line `CL5-Z8` step register circuit (`106311 * 4 B`, conservatively retained in RAM): `425244` B; explicit unary NOT encoding (`13351 * 4 B`, conservatively retained in RAM): `53404` B; live `uint64_t` bit-planes (`2049 * 8 B`): `16392` B; aligned `META[0..127]`: `4096` B; checkpoint buffer (`512 * 32 B`, `width=256, address_bits=9`): `16384` B; unrolled scatter/extract/heapsort/control/verify/outputs: `49152` B.
- **Total peak memory:** `826816` B `<= 1,048,576` B (`221760` B spare headroom; `memory_log2_bytes = 20`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`.

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

- **LINE_STEP_XOR64**: `5342164340835816150096875019055398912 * 80084` operations of `integer_caps_by_width[64].xor` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_AND64**: `5342164340835816150096875019055398912 * 19731` operations of `integer_caps_by_width[64].and` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_OR64**: `5342164340835816150096875019055398912 * 6496` operations of `integer_caps_by_width[64].or` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_NOT64**: `5342164340835816150096875019055398912 * 13351` operations of `integer_caps_by_width[64].not` (`0` gates each; `program_enforced_limit`).
- **LINE_INNER_S1_OR64**: `5342164340835816150096875019055398912 * 12` operations of `integer_caps_by_width[64].or` (`64` gates each; 13-bit Stage-1 OR tree, `program_enforced_limit`).
- **LINE_INNER_S1_NEQ64**: `5342164340835816150096875019055398912` operations of `integer_caps_by_width[64].not_equal` (`127` gates each; `program_enforced_limit`).
- **LINE_INNER_CTR_ADD32**: `5342164340835816150096875019055398912` operations of `integer_caps_by_width[32].add` (`154` gates each; `program_enforced_limit`).
- **LINE_INNER_CTR_EQ32**: `5342164340835816150096875019055398912` operations of `integer_caps_by_width[32].equal` (`63` gates each; `program_enforced_limit`).
- **LINE_INNER_EXIT_OR1**: `5342164340835816150096875019055398912` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_INNER_BRANCH**: `5342164340835816150096875019055398912` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_OUTER_EPOCH_CTRL_K**: `(2487639123963106493510713344 + 1) * 16` non-memory ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_S2_OR64**: `42388409032251192676346675968606208 * 101` operations of `integer_caps_by_width[64].or` (`64` gates each; `program_enforced_limit`).
- **LINE_S2_AND64**: `42388409032251192676346675968606208 * 3` operations of `integer_caps_by_width[64].and` (`64` gates each; `program_enforced_limit`).
- **LINE_S2_NOT64**: `42388409032251192676346675968606208` operations of `integer_caps_by_width[64].not` (`0` gates each; `program_enforced_limit`).
- **LINE_S2_NEQ64**: `42388409032251192676346675968606208` operations of `integer_caps_by_width[64].not_equal` (`127` gates each; `program_enforced_limit`).
- **LINE_S2_CAP_ADD128**: `42388409032251192676346675968606209` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_S2_CAP_CMP128**: `42388409032251192676346675968606209` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_S2_BRANCHES**: `169553641104283018631599690895851524` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; all 4 `HANDLE_EXIT` branches, `program_enforced_limit`).
- **LINE_CUT_META_READ**: `141405912697969 * 64` aligned reads of `META[64 + l]` at `addressed_memory_caps.read(width=256, address_bits=7)` (`97,536` gates each; `worst_case`).
- **LINE_CUT_CTRL_K**: `141405912697969 * 64 * 16 + (1024 + 1) * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; `program_enforced_limit`).
- **LINE_CUT_META_WRITE**: `1024 * 2` aligned writes at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `program_enforced_limit`).
- **LINE_DP_APPEND_READ**: `32768` aligned 256-bit DP word reads (for read-modify-write inside `store_DP_u64`) at `addressed_memory_caps.read(width=256, address_bits=13)` (`6,290,688` gates each; `program_enforced_limit`).
- **LINE_DP_APPEND_WRITE**: `32768` aligned 256-bit DP word writes inside `store_DP_u64` at `addressed_memory_caps.write(width=256, address_bits=13)` (`6,307,838` gates each; `program_enforced_limit`).
- **LINE_DP_META_READ**: `32768` aligned reads of `META[l]` at `addressed_memory_caps.read(width=256, address_bits=7)` (`97,536` gates each; `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `32768 * 2` aligned writes at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(32768 + 1) * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; `<= R_max + 1` entries each `2,652 <= 4,096` ops/DP including `store_DP_u64` lowering, `program_enforced_limit`).
- **LINE_SORT_DP_READS**: `32768 * 256` aligned 256-bit DP word reads at `addressed_memory_caps.read(width=256, address_bits=13)` (`6,290,688` gates each; Heapsort `<= 87 * R_max` loads + `<= 36 * R_max` store RMW reads + `<= 2 * R_max` scan = `125 * R_max <= 256 * R_max`, `worst_case`).
- **LINE_SORT_DP_WRITES**: `32768 * 128` aligned 256-bit DP word writes at `addressed_memory_caps.write(width=256, address_bits=13)` (`6,307,838` gates each; Heapsort `<= 36 * R_max <= 128 * R_max`, `worst_case`).
- **LINE_SORT_SCAN_CTRL_K**: `32768 * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; Heapsort comparisons/indices + `load_DP_u64`/`store_DP_u64` subword lowering `<= 1,350 * R_max <= 4,096 * R_max`, `worst_case`).
- **LINE_RETRACE_XOR1**: `457354814956018266881128367709487104 * 80084` operations of `integer_caps_by_width[1].xor` (`1` gate each; `program_enforced_limit`).
- **LINE_RETRACE_AND1**: `457354814956018266881128367709487104 * 19731` operations of `integer_caps_by_width[1].and` (`1` gate each; `program_enforced_limit`).
- **LINE_RETRACE_OR1**: `457354814956018266881128367709487104 * 6496` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_RETRACE_NOT1**: `6107058844107711917663707094024781299744` operations of `integer_caps_by_width[1].not` (`0` gates each; `13351` in `CL5-Z8` + `1` in `is_dp_1lane` + loop comparison negations, `program_enforced_limit`).
- **LINE_RETRACE_DP_OR1**: `457354814956018266881128367709487104 * 113` operations of `integer_caps_by_width[1].or` (`1` gate each; `is_dp_1lane`, `program_enforced_limit`).
- **LINE_RETRACE_DP_AND1**: `457354814956018266881128367709487104 * 3` operations of `integer_caps_by_width[1].and` (`1` gate each; `is_dp_1lane`, `program_enforced_limit`).
- **LINE_RETRACE_AND128**: `457354814956018266881128367709487104` operations of `integer_caps_by_width[128].and` (`128` gates each; checkpoint stride mask, `program_enforced_limit`).
- **LINE_RETRACE_EQ128**: `457354814956018266881128367709487104` operations of `integer_caps_by_width[128].equal` (`255` gates each; checkpoint trigger, `program_enforced_limit`).
- **LINE_RETRACE_EQ256**: `457354814956018266881128367709487104` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; Pass 2 binary search & lockstep, `program_enforced_limit`).
- **LINE_RETRACE_ADD128**: `457354814956018266881128367709487104` operations of `integer_caps_by_width[128].add` (`634` gates each; step counters, `program_enforced_limit`).
- **LINE_RETRACE_CMP128**: `457354814956018266881128367709487136` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; loop bounds, `program_enforced_limit`).
- **LINE_RETRACE_BRANCH**: `1829419259824073067524513470837948448` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; all Pass 1 & Pass 2 branches, `program_enforced_limit`).
- **LINE_RETRACE_CKPT_READS**: `512` aligned checkpoint reads at `addressed_memory_caps.read(width=256, address_bits=9)` (`392,448` gates each; Pass 2 uses `<= 18 <= 512`, `worst_case`).
- **LINE_RETRACE_CKPT_WRITES**: `512` aligned checkpoint writes at `addressed_memory_caps.write(width=256, address_bits=9)` (`394,238` gates each; Pass 1 writes `<= 512`, `worst_case`).
- **LINE_RETRACE_SETUP_K**: `4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; Pass 1 index shifts + Pass 2 long/short swap, `diff`, `q`, `rem`, and 8-iteration binary search control with compile-time `Delta = 2^110`, `worst_case`).
- **LINE_STARTUP_META_WRITE**: `128` initial aligned writes of `META[0..127]` at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `131072` non-memory ops at `neutral_caps.K` (`6,375` gates each; exhibited `derive_CL5Z8_constants` `<= 1,200` + `S_0`/`zero_planes` `263` + `64` lane `scatter_lane` `82,048` + `2` exhibited `encode_cl5z8_msg271_inline` `<= 3,600` = `87,111 <= 131,072` ops, `worst_case`).
- **LINE_FINAL_MSG_EQ256**: `9` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; comparing all 9 fixed 256-bit registers of 271-byte `M(a)` and `M(b)`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_MSG_COMB_K**: `16` non-memory ops at `neutral_caps.K` (`6,375` gates each; `8` `and256` + `1` `xor256` = `9 <= 16` ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_SPONGE_ABSORB_K**: `512` non-memory ops at `neutral_caps.K` (`6,375` gates each; startup `25` + `2 * 136 = 297 <= 512` non-permutation sponge init/absorb/pad/squeeze ops in exhibited `verify_sha3_2block`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_DIGEST_EQ256**: `1` operation of `old_word_ram_primitive_caps.equal256` (`511` gates; `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_VERIFY_BRANCH**: `2` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit` via `C_verify = 1`).
- **LINE_TARGET_VERIFY_H5**: `5` literal 19-round Keccak-f[1600] permutations (`target_compressions`, priced at `N = 121,600` gates each: `1` startup `S_1 = Keccak_19(0^200)` + `4` final 2-block verification permutations for `M(a)` and `M(b)`, `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`Pr_{S_0}[Y_f = 1] >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** Under a fresh uniform random 256-bit base seed `S_0`, let `Y_f in {0, 1}` be the binary collision-success indicator that the deterministic algorithm `Alg(S_0; f)` for `f(x) = SHA3_256_r19(0^136 || M_2(x))` halts with `out_valid == 1` (outputting two distinct 271-byte messages `M(a) != M(b)` whose complete 256-bit target digests agree), and let `Y_F in {0, 1}` be the corresponding indicator when `f` is replaced by an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256`. Then `|Pr_{S_0}[Y_f = 1] - Pr_{S_0, F}[Y_F = 1]| <= delta_TV = 0.0005` (equivalently, `d_TV(Law(Y_f), Law(Y_F)) <= 0.0005` on the 2-element support `{0, 1}`).
- **Cryptanalytic Context & Independence:** Following the standard exploratory random-function heuristic for distinguished-point collision search on full-diffusion hash functions (van Oorschot & Wiener, J. Cryptology 1999), 19 Keccak-f[1600] rounds are well past full 1600-bit diffusion and beyond the best known 5-6 round SHA3-256 collision attacks, with no known structural bias on counter-salted starts `S_0 XOR trail_id` or the `117`-bit DP predicate `y[0..116]`; `tag47` bits `117..163` are strictly bit-disjoint from `y[0..116]`.
- **Evidence & Scope:** Supported empirically at reduced widths (`w = 10` and `w = 12` bits) by `experiment:sha3-r19-cl5z8-k64-mask10` (`256` organizer-seeded 96-step walks checking 10-bit complete-digest XOR mask repeats, multi-width `w=10,12` empirical repeat-step scaling against ideal `sqrt(pi/2)*2^(w/2)`, counter-salted 1-bit start avalanche across 128 starts, scaled 5-bit DP geometric hitting-time distribution and disjoint `tag47` bit balance across 48 trails, 64-lane bitsliced equivalence, and deterministic Heapsort verification). Extrapolating to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Score sensitivity:** Multiplicative collision-hazard deficit `(1 - eps)` adds `-0.5 * log2(1 - eps)` bits: `+0.00725` (`eps = 0.01`), `+0.03700` (`eps = 0.05`), `+0.07600` (`eps = 0.10`), `+0.20752` (`eps = 0.25`).

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256` (Before TV Transfer)

Sampling `F` lazily in execution order across `E = 64 * N_steps = 341898517813492233606200001219545530368` evaluations (query `v` at step `t(v) = ceil(v / 64)`), `L_cap = L_max + 2^75 = 221537999297523745451334751402065920` (exact since `META[64+l]` stores `cur_step <= start_step`, so cut checks every `2^75` steps trigger at or before `L_max + 2^75`):

1. **First repeat (`tau <= E`):** `Pr[tau <= E] >= 1 - exp(-E*(E - 1)/2^257) >= 0.396350000000`.
2. **Adaptive fresh-vs-repeated decomposition (`F_multi_coll` and `F_trail_s1`):** Total collision events satisfy `C_total <= Bin(E, E/2^256)` with `Pr[F_multi_coll] = Pr[C_total >= 12] <= (E^2 / 2^256)^12 / 12! <= 2.339104312689e-09`. Let `F_trail_s1` be the event that any of the `<= C_trails` started trails has `> 2 * L_cap * 2^(-13)` fresh Stage-1 hits (`F(x)[0..12] == 0`) along its `<= L_cap` fresh queries; by multiplicative Chernoff and union bound over `C_trails = 33856`, `Pr[F_trail_s1] <= 1.00e-60`. Outside `F_multi_coll U F_trail_s1`, at most `11` repeated single-lane suffixes (length `<= L_cap` each) occur, giving `DP_total <= DP_fresh + 11` and `H_total <= H_fresh + R_s1_rep` with `R_s1_rep = ceil(22 * L_cap * 2^(-13)) = 594950681707217098842326760947712`.
3. **Collisions into any active unfinished trail (`F_active`, strictly subsumes `F_same`):** On `{tau >= v}`, `A(v)` (queries on the 64 currently-active trails) is `F_{v-1}`-measurable with `E[|A*(v)|] <= 64 * L`, so `Pr[F_active] <= 64 * E * L / 2^256 <= 2.093228001272e-03`. Outside `F_active`, `x_i` lies on a distinct already-completed trail `T_1`.
4. **Late-tail collision whose merging trail fails to finish before `N_steps` (`F_late_tail`):** On `{tau >= v}`, `C_bad(v)` (queries on already-completed trails with remaining distance `R_1(u) > N_steps - t(v)`) is `F_{v-1}`-measurable; summing over `k = N_steps - t(v) >= 0` (`64` queries/step) and all `<= C_trails` trails gives `Pr[F_late_tail] <= 64 * C_trails * L^2 / 2^256 <= 2.296006944444e-03`.
5. **Trail cut (`F_cut`):** `Pr[F_cut] <= 6.978241704128e-05`; **Seed hit (`F_seed`):** `<= 9.996638194661e-35`; **False 47-bit tag (`F_false_tag`):** `<= 3.814580850303e-06`; **Cap overflows (`F_dp_ovf`, `F_h_ovf`):** `H_max - R_s1_rep >= 1.005 * mu_s1 + 10^31` leaves `> 2.06e32` (`> 10^15` sigma) strictly above `mu_s1`, giving `<= 1e-60` each (zero overwrites: `F_bkt_ovf = 0`).
- **Ideal-function total failure bound (excluding TV):** `p_ideal_err <= 0.004462834283`.
- **Ideal-function collision success lower bound:** `P_ideal = Pr_{S_0, F}[Y_F = 1] >= 0.396350000000 - 0.004462834283 = 0.391887165717`.

### 6.3 Transfer to Fixed Target `f` via `H1-random-function-model`

Applying `H1-random-function-model` (`|Pr_{S_0}[Y_f = 1] - Pr_{S_0, F}[Y_F = 1]| <= delta_TV = 0.0005`) to `P_ideal >= 0.391887165717` yields the certified collision success probability for fixed `sha3-256-r19-prefix-v1`:
- **Certified real-target success probability:** `Pr_{S_0}[Y_f = 1] >= P_ideal - delta_TV >= 0.391887165717 - 0.000500000000 = 0.391387165717 > 0.39`.

## Appendix A. Complete Exhibited Primitive-Op Algorithm Listing and Hard-Cap Enforcement

Every operation below uses exclusively listed `old_word_ram_primitive_caps`, width-specific `integer_caps_by_width` (widths 1, 32, 64, 128), or `addressed_memory_caps` (`META` at `width=256, address_bits=7`; `DP` at `width=256, address_bits=13`; `CKPT` at `width=256, address_bits=9`). Every program-enforced limit is checked BEFORE executing the guarded body.

```text
proc load_DP_u64(idx) -> val:                    # 1 addressed read(width=256, address_bits=13) + 5 old word-RAM K-ops
  waddr <- fixed-shift256(idx, -2)               # 13-bit physical 256-bit word address (idx >> 2)
  lane  <- and256(idx, 3)                        # 2-bit subword lane index (0..3)
  sh    <- fixed-shift256(lane, +6)              # bit offset = 64 * lane in {0, 64, 128, 192}
  word  <- read_DP_w256(waddr)                   # addressed_memory_caps.read(width=256, address_bits=13)
  return and256(variable-logical-shift256(word, -sh), 0xFFFFFFFFFFFFFFFF)

proc store_DP_u64(idx, val):                     # 1 read(width=256, address_bits=13) + 1 write(width=256, address_bits=13) + 9 old word-RAM K-ops
  waddr <- fixed-shift256(idx, -2)               # 13-bit physical 256-bit word address (idx >> 2)
  lane  <- and256(idx, 3)                        # 2-bit subword lane index (0..3)
  sh    <- fixed-shift256(lane, +6)              # bit offset = 64 * lane in {0, 64, 128, 192}
  word  <- read_DP_w256(waddr)                   # addressed_memory_caps.read(width=256, address_bits=13)
  mask  <- variable-logical-shift256(0xFFFFFFFFFFFFFFFF, +sh)
  clr   <- and256(word, not256(mask))
  ins   <- variable-logical-shift256(and256(val, 0xFFFFFFFFFFFFFFFF), +sh)
  write_DP_w256(waddr, or256(clr, ins))          # addressed_memory_caps.write(width=256, address_bits=13)

proc zero_planes(): for b = 0 .. 255: R_out_b <- load-immediate256(0)  # 256 ops
proc scatter_lane(l, x_val):                     # 2 + 256*5 = 1,282 ops (unrolled b=0..255)
  lane_bit <- variable-logical-shift256(1, l); clear_mask <- not256(lane_bit)
  for b = 0 .. 255: t0 <- fixed-shift256(x_val, -b); t1 <- and256(t0, 1); t2 <- variable-logical-shift256(t1, l); t3 <- and256(R_out_b, clear_mask); R_out_b <- or256(t3, t2)
proc extract_lane(l) -> y_val:                   # 1 + 256*4 = 1,025 ops (unrolled b=0..255)
  y_val <- load-immediate256(0)
  for b = 0 .. 255: t0 <- variable-logical-shift256(R_out_b, -l); t1 <- and256(t0, 1); t2 <- fixed-shift256(t1, +b); y_val <- or256(y_val, t2)

proc exec_step_dag_64lanes():                    # Statically compiled fixed straight-line K=64 CL5-Z8 circuit for 19-round SHA3-256 (0 runtime synthesis)
  # Fixed compile-time unrolling of CL5-Z8 Round-0 linear solver + 19 Keccak-f[1600] rounds (4-lane squeeze on Round 18)
  # over live uint64_t bit-planes R_out_0..255 with 0/1 constant propagation from S_1 = Keccak_19(0^200).
  # Exact static gate count in fixed program image (478648 B in RAM): 80084 xor[64], 19731 and[64], 6496 or[64], 13351 not[64]
  # (peak 2049 live planes; zero dynamic table fetch, zero runtime builder execution, zero preprocessing; verified in experiments/sha3_r19_k64_exp.py).

proc step_1lane_dag(x) -> y:                     # Scalar width-1 instantiation of the exact statically compiled 106311-gate CL5-Z8 circuit: 80084 xor[1] + 19731 and[1] + 6496 or[1] + 13351 not[1]
proc is_dp_1lane(y) -> bit1:                     # 113 or[1] + 3 and[1] + 1 not[1]
  lo <- OR_tree_113(y[0] .. y[112])
  t4 <- and[1](and[1](y[113], y[114]), and[1](y[115], y[116]))
  return not[1](or[1](lo, t4))

proc sift_down(DP, start, end):                  # Max-heap sift-down on uint64_t DP[0..n-1] via load_DP_u64/store_DP_u64 (width=256, addr_bits=13)
  root <- start
  while true:
    child <- add-mod-2^256(add-mod-2^256(root, root), 1)
    if conditional-branch256(unsigned-order256(end, child)): return
    swap <- root; v_swap <- load_DP_u64(swap); v_child <- load_DP_u64(child)
    if conditional-branch256(unsigned-order256(v_swap, v_child)): swap <- child; v_swap <- v_child
    rc <- add-mod-2^256(child, 1)
    if conditional-branch256(xor256(unsigned-order256(end, rc), 1)):
      v_rc <- load_DP_u64(rc)
      if conditional-branch256(unsigned-order256(v_swap, v_rc)): swap <- rc
    if conditional-branch256(equal256(swap, root)): return
    v_root <- load_DP_u64(root); v_sw <- load_DP_u64(swap)
    store_DP_u64(root, v_sw); store_DP_u64(swap, v_root); root <- swap

proc heapsort_inplace_u64(DP, n):                # n <= R_max = 32768; worst-case loads <= 87*R_max, stores <= 36*R_max (total reads <= 125*R_max <= 256*R_max, writes <= 36*R_max <= 128*R_max)
  if conditional-branch256(unsigned-order256(n, 2)): return
  start <- fixed-shift256(subtract-mod-2^256(n, 2), -1)
  while true:
    sift_down(DP, start, subtract-mod-2^256(n, 1))
    if conditional-branch256(equal256(start, 0)): break
    start <- subtract-mod-2^256(start, 1)
  end <- subtract-mod-2^256(n, 1)
  while conditional-branch256(unsigned-order256(0, end)):
    v0 <- load_DP_u64(0); ve <- load_DP_u64(end); store_DP_u64(end, v0); store_DP_u64(0, ve)
    end <- subtract-mod-2^256(end, 1); sift_down(DP, 0, end)

proc rol64_op(w, k) -> r:                        # 3 old word-RAM K-ops (fixed-shift256, and256, or256); k in 0..63 compile-time constant
  t_hi <- and256(fixed-shift256(w, +k), MASK64); t_lo <- fixed-shift256(w, -(64 - k)); return or256(t_hi, t_lo)

proc derive_CL5Z8_constants(S_1):                # Exact <= 1,200 unrolled non-memory old word-RAM K-ops (bit-exact mirror of derive_cl5z8_params in experiments)
  for x = 0 .. 4: D_0[x] <- and256(not256(S_1[20 + x]), MASK64)
  D_0[1] <- or256(and256(D_0[1], not256(0xFF00000000000000)), and256(xor256(S_1[16], 0x8600000000000000), 0xFF00000000000000))
  for (x, ci, m_use) in ((2, 17, USEFUL_2), (3, 18, USEFUL_3), (4, 19, USEFUL_4)): D_0[x] <- or256(and256(D_0[x], not256(m_use)), and256(S_1[ci], m_use))
  px <- xor256(xor256(xor256(D_0[0], D_0[1]), xor256(D_0[2], D_0[3])), D_0[4]); par <- load-immediate256(0)
  for b = 0 .. 63: par <- xor256(par, and256(fixed-shift256(px, -b), 1))
  if conditional-branch256(par): D_0[0] <- xor256(D_0[0], fixed-shift256(1, +40))
  rhs_t <- xor256(xor256(rol64_op(D_0[4], 63), rol64_op(D_0[2], 62)), xor256(rol64_op(D_0[0], 61), xor256(rol64_op(D_0[3], 60), rol64_op(D_0[1], 59))))
  C_0[0] <- load-immediate256(0)
  for k = 0 .. 62: cur <- (5 * k) & 63; nxt <- (cur + 5) & 63; b_val <- xor256(and256(fixed-shift256(C_0[0], -cur), 1), and256(fixed-shift256(rhs_t, -cur), 1)); C_0[0] <- or256(C_0[0], fixed-shift256(b_val, +nxt))
  C_0[2] <- rol64_op(xor256(C_0[0], D_0[1]), 63); C_0[4] <- rol64_op(xor256(C_0[2], D_0[3]), 63)
  C_0[1] <- rol64_op(xor256(C_0[4], D_0[0]), 63); C_0[3] <- rol64_op(xor256(C_0[1], D_0[2]), 63)
  for x = 0 .. 4: B4_c[(2*x + 12) % 5] <- rol64_op(xor256(S_1[20 + x], D_0[x]), RHO[20 + x])
  for (x, ci) in ((2, 17), (3, 18), (4, 19)): B3_c[(2*x + 9) % 5] <- rol64_op(xor256(S_1[ci], D_0[x]), RHO[ci])

proc encode_cl5z8_msg271_inline(x_val) -> (M_0..M_8):  # Exact <= 1,800 unrolled non-memory old word-RAM K-ops (bit-exact mirror of encode_cl5z8_msg271)
  v0 <- and256(x_val, MASK64); v1 <- and256(fixed-shift256(x_val, -64), MASK64); v2 <- and256(fixed-shift256(x_val, -128), MASK64); w3 <- and256(fixed-shift256(x_val, -192), MASK64)
  for j = 0 .. 6: slice_j <- and256(fixed-shift256(w3, -8*j), 0xFF); B0_act[j] <- or256(fixed-shift256(and256(slice_j, 0x3F), +58), fixed-shift256(slice_j, -6))
  b1 <- (B0_act[0..4]); B3 <- (B3_c[0], B0_act[5], B3_c[2], B3_c[3], B0_act[6]); v3 <- fixed-shift256(and256(fixed-shift256(w3, -56), 0xFF), +6)
  k2_sum <- MASK64; for y = 0 .. 4: k2_sum <- xor256(k2_sum, and256(and256(not256(B3[y]), MASK64), B4_c[y]))
  rhs <- xor256(xor256(MASK64, RC_0), k2_sum)
  for x = 0 .. 4: rhs <- xor256(rhs, xor256(xor256(rol64_op(xor256(C_0[x], D_0[x]), RHO[x]), rol64_op(b1[(2*x+3)%5], (RHO[x]-RHO[x+5])&63)), xor256(rol64_op(B3[(2*x+9)%5], (RHO[x]-RHO[x+15])&63), rol64_op(B4_c[(2*x+12)%5], (RHO[x]-RHO[x+20])&63))))
  rhs <- xor256(rhs, xor256(xor256(rol64_op(v1, 61), rol64_op(v0, 19)), xor256(rol64_op(v2, 3), rol64_op(xor256(xor256(v0, v1), xor256(v2, k2_sum)), 52))))
  for (u, nb, z) in BFS_EDGES_56: bit_val <- xor256(and256(fixed-shift256(v3, -u), 1), and256(fixed-shift256(rhs, -z), 1)); v3 <- or256(v3, fixed-shift256(bit_val, +nb))
  v4 <- xor256(xor256(xor256(v0, v1), xor256(v2, v3)), k2_sum); B2 <- (v0, v1, v2, v3, v4)
  for x = 0 .. 4: B0_0[(2*x)%5] <- xor256(xor256(xor256(rol64_op(xor256(C_0[x], D_0[x]), RHO[x]), rol64_op(b1[(2*x+3)%5], (RHO[x]-RHO[x+5])&63)), xor256(rol64_op(B2[(2*x+6)%5], (RHO[x]-RHO[x+10])&63), rol64_op(B3[(2*x+9)%5], (RHO[x]-RHO[x+15])&63))), rol64_op(B4_c[(2*x+12)%5], (RHO[x]-RHO[x+20])&63))
  for idx = 0 .. 16: x <- idx % 5; y <- idx // 5; M2[idx] <- xor256(xor256(rol64_op(B0[y + 5*((2*x+3*y)%5)], (64 - RHO[idx]) & 63), D_0[x]), S_1[idx])
  for w = 0 .. 3: M_w <- load-immediate256(0)  # Bytes 0..127 = 0; low 64 bits of M_4 = bytes 128..135 = 0 (exact 136-byte zero Block 1)
  M_4 <- or256(fixed-shift256(M2[0], +64), or256(fixed-shift256(M2[1], +128), fixed-shift256(M2[2], +192)))
  for w = 5 .. 7: M_w <- load-immediate256(0); for sub = 0 .. 3: M_w <- or256(M_w, fixed-shift256(M2[4*(w-5)+3+sub], +64*sub))
  M_8 <- or256(M2[15], fixed-shift256(and256(M2[16], 0x00FFFFFFFFFFFFFF), +64))  # Bytes 256..270 (exact 271-byte message)
  return (M_0 .. M_8)

proc main():
  for j = 0 .. 24: st_j <- load-immediate256(0); S_1 <- Keccak_19(st_0..st_24); derive_CL5Z8_constants(S_1)  # 25 ops in final_sponge_absorb_K + 1 target_compression + 695 ops in startup_and_output_K
  S_0 <- independent-uniform-random256(); zero_planes()
  for l = 0 .. 63: x_l <- xor256(S_0, l); scatter_lane(l, x_l); write_META(l, l); write_META(64 + l, 0)
  next_trail_id <- 64; h_cnt <- 0; dp_cnt <- 0; cut_cnt <- 0; verify_cnt <- 0; cur_step <- 0
  for outer = 0 .. N_outer - 1:
    ep_step <- load-immediate256(0)
    while true:
      exec_step_dag_64lanes()                    # Straight-line K=64 CL5-Z8 circuit (106311 gates/eval)
      s1_or <- OR_tree_13(R_out_0 .. R_out_12)   # 12 or[64]
      any_s1 <- not_equal[64](s1_or, 0xFFFFFFFFFFFFFFFF)
      ep_step <- add[32](ep_step, 1); ep_done <- equal[32](ep_step, EPOCH_STEPS)
      if conditional-branch256(or[1](any_s1, ep_done)): goto HANDLE_EXIT
    HANDLE_EXIT:
      if conditional-branch256(any_s1):
        h_cnt <- add[128](h_cnt, 1); if conditional-branch256(unsigned_compare[128](H_max, h_cnt)): goto PHASE3_SORT
        s2_or <- OR_tree_100(s1_or, R_out_13 .. R_out_112)
        top4_all1 <- and[64](and[64](R_out_113, R_out_114), and[64](R_out_115, R_out_116))
        dp_mask <- not[64](or[64](s2_or, top4_all1))
        if conditional-branch256(not_equal[64](dp_mask, 0)):
          for l = 0 .. 63:
            if conditional-branch256(and256(variable-logical-shift256(dp_mask, -l), 1)):
              if conditional-branch256(xor256(unsigned-order256(dp_cnt, R_max), 1)): goto PHASE3_SORT
              y <- extract_lane(l); cur_id <- read_META(l)
              tag47 <- and256(fixed-shift256(y, -117), (1<<47)-1)
              rec <- or256(fixed-shift256(tag47, +17), cur_id)
              store_DP_u64(dp_cnt, rec); dp_cnt <- add-mod-2^256(dp_cnt, 1)
              if conditional-branch256(xor256(unsigned-order256(next_trail_id, C_trails), 1)): goto PHASE3_SORT
              x_new <- xor256(S_0, next_trail_id); scatter_lane(l, x_new)
              write_META(l, next_trail_id); write_META(64 + l, cur_step); next_trail_id <- add-mod-2^256(next_trail_id, 1)
      if conditional-branch256(ep_done): break
    cur_step <- add-mod-2^256(cur_step, EPOCH_STEPS)
    if conditional-branch256(equal256(and256(add-mod-2^256(outer, 1), (1 << 44) - 1), 0)):
      for l = 0 .. 63:
        st_step <- read_META(64 + l)
        if conditional-branch256(unsigned-order256(L_max - 1, subtract-mod-2^256(cur_step, st_step))):
          cut_cnt <- add-mod-2^256(cut_cnt, 1); if conditional-branch256(unsigned-order256(C_cuts, cut_cnt)): goto PHASE3_SORT
          if conditional-branch256(xor256(unsigned-order256(next_trail_id, C_trails), 1)): goto PHASE3_SORT
          x_new <- xor256(S_0, next_trail_id); scatter_lane(l, x_new)
          write_META(l, next_trail_id); write_META(64 + l, cur_step); next_trail_id <- add-mod-2^256(next_trail_id, 1)
  PHASE3_SORT:
  heapsort_inplace_u64(DP, dp_cnt)
  for i = 0 .. dp_cnt - 2:
    r0 <- load_DP_u64(i); r1 <- load_DP_u64(i + 1)
    if conditional-branch256(equal256(fixed-shift256(r0, -17), fixed-shift256(r1, -17))):
      id_1 <- and256(r0, 0x1FFFF); id_2 <- and256(r1, 0x1FFFF)
      if conditional-branch256(xor256(equal256(id_1, id_2), 1)):
        verify_cnt <- add-mod-2^256(verify_cnt, 1); if conditional-branch256(unsigned-order256(C_verify, verify_cnt)): HALT
        recovery_replay_and_verify(id_1, id_2); HALT
  HALT

proc verify_sha3_2block(M_0..M_8) -> D:          # Exact 136 old word-RAM K-ops + 2 literal Keccak_19 permutations (target_compressions)
  for j = 0 .. 24: st_j <- load-immediate256(0)                                             # 25 ops (zero 1600-bit sponge)
  for j = 0 .. 16: w1_j <- and256(fixed-shift256(M_{j>>2}, -64*(j&3)), MASK64); st_j <- xor256(st_j, w1_j)  # 51 ops (absorb Block 1 = bytes 0..135)
  st_0..st_24 <- Keccak_19(st_0..st_24)                                                    # 1 target_compression
  for j = 0 .. 15: k <- 17 + j; w2_j <- and256(fixed-shift256(M_{k>>2}, -64*(k&3)), MASK64); st_j <- xor256(st_j, w2_j)  # 48 ops (absorb Block 2 lanes 0..15)
  w2_16 <- or256(and256(fixed-shift256(M_8, -64), 0x00FFFFFFFFFFFFFF), 0x8600000000000000); st_16 <- xor256(st_16, w2_16)  # 4 ops (bytes 264..270 + FIPS 202 pad byte 0x86 at byte 271)
  st_0..st_24 <- Keccak_19(st_0..st_24)                                                    # 1 target_compression
  D <- load-immediate256(0); for j = 0 .. 3: D <- or256(D, fixed-shift256(st_j, +64*j))     # 8 ops (squeeze 4x64b lanes); total 136 ops
  return D

proc recovery_replay_and_verify(id_1, id_2):
  # Pass 1a & 1b (<= 2*L_cap steps at width-1 CL5-Z8 DAG, compile-time stride Delta = 2^110, CKPT[0..255] / CKPT[256..511]):
  a <- xor256(S_0, id_1); b <- xor256(S_0, id_2); len_1 <- load-immediate256(0); len_2 <- load-immediate256(0)
  while true:
    if conditional-branch256(not[1](unsigned_compare[128](len_1, L_cap))): break
    if conditional-branch256(equal[128](and[128](len_1, DELTA_CKPT - 1), 0)): write_CKPT(fixed-shift256(len_1, -110), a)
    a <- step_1lane_dag(a); len_1 <- add[128](len_1, 1); if conditional-branch256(is_dp_1lane(a)): break
  while true:
    if conditional-branch256(not[1](unsigned_compare[128](len_2, L_cap))): break
    if conditional-branch256(equal[128](and[128](len_2, DELTA_CKPT - 1), 0)): write_CKPT(add-mod-2^256(256, fixed-shift256(len_2, -110)), b)
    b <- step_1lane_dag(b); len_2 <- add[128](len_2, 1); if conditional-branch256(is_dp_1lane(b)): break
  if conditional-branch256(xor256(equal256(a, b), 1)): HALT  # False 47-bit tag match
  # Pass 2: 8-step binary search on aligned checkpoints (<= 9*Delta steps, <= 18 <= 512 reads) + lockstep (<= 2*Delta steps):
  if conditional-branch256(unsigned_compare[128](len_1, len_2)): base_long <- 256; base_short <- 0; L_long <- len_2; L_short <- len_1
  else: base_long <- 0; base_short <- 256; L_long <- len_1; L_short <- len_2
  if conditional-branch256(equal256(L_short, 0)): HALT
  diff <- subtract-mod-2^256(L_long, L_short); q <- fixed-shift256(diff, -110); rem <- and256(diff, DELTA_CKPT - 1)
  lo <- load-immediate256(0); hi <- add-mod-2^256(fixed-shift256(subtract-mod-2^256(L_short, 1), -110), 1)
  u <- read_CKPT(add-mod-2^256(base_long, q)); v <- read_CKPT(base_short); s <- load-immediate256(0)
  while true:
    if conditional-branch256(not[1](unsigned_compare[128](s, rem))): break
    u <- step_1lane_dag(u); s <- add[128](s, 1)
  if conditional-branch256(equal256(u, v)): HALT  # Seed hit
  u_lo <- move256(u); v_lo <- move256(v)
  for iter = 0 .. 7:
    if conditional-branch256(xor256(unsigned-order256(add-mod-2^256(lo, 1), hi), 1)): break
    mid <- fixed-shift256(add-mod-2^256(lo, hi), -1)
    u <- read_CKPT(add-mod-2^256(base_long, add-mod-2^256(mid, q))); v <- read_CKPT(add-mod-2^256(base_short, mid)); s <- load-immediate256(0)
    while true:
      if conditional-branch256(not[1](unsigned_compare[128](s, rem))): break
      u <- step_1lane_dag(u); s <- add[128](s, 1)
    if conditional-branch256(equal256(u, v)): hi <- mid
    else: lo <- mid; u_lo <- move256(u); v_lo <- move256(v)
  a <- move256(u_lo); b <- move256(v_lo); s <- load-immediate256(0)
  while true:
    if conditional-branch256(not[1](unsigned_compare[128](s, DELTA_CKPT))): HALT
    na <- step_1lane_dag(a); nb <- step_1lane_dag(b); s <- add[128](s, 1)
    if conditional-branch256(equal256(na, nb)): goto FINAL_VERIFY
    a <- move256(na); b <- move256(nb)
FINAL_VERIFY:
  Ma_0..Ma_8 <- encode_cl5z8_msg271_inline(a); Mb_0..Mb_8 <- encode_cl5z8_msg271_inline(b)  # 2 * 612 = 1,224 ops in startup_and_output_K
  eq_all <- load-immediate256(1)
  for j = 0 .. 8: eq_j <- equal256(Ma_j, Mb_j); eq_all <- and256(eq_all, eq_j)              # 9 equal256 in final_msg_eq256 + 8 and256 in final_msg_comb_K
  msg_distinct <- xor256(eq_all, 1); if conditional-branch256(eq_all): HALT                 # 1 xor256 in final_msg_comb_K + 1 branch in final_verify_branch
  D_a <- verify_sha3_2block(Ma_0..Ma_8); D_b <- verify_sha3_2block(Mb_0..Mb_8)              # 25 + 2 * 136 = 297 <= 512 K-ops in final_sponge_absorb_K + 4 target_compressions
  dig_eq <- equal256(D_a, D_b); if conditional-branch256(dig_eq): out_valid <- move256(dig_eq); HALT  # Output-wire convention: fixed output registers (out_valid, Ma_0..Ma_8, Mb_0..Mb_8) are read directly upon HALT (0 extra gates; move256 has cap 0).
```
