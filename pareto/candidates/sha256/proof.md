# 50-Round SHA-256 Ordinary Collision under `collision-gates-v3`: Zero-Advice `62,480`-Gate MDFA + Stockmeyer PFA 5-Round Tail-Peeled Bijection (`Z_50(x)`), `K = 64` Bitslicing, and Zero-Overwrite Flat Sorted `65,536`-Entry DP Array (`memory_log2_bytes = 20`)

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `sha256-r50-prefix-v1` (50-round prefix FIPS 180-4 SHA-256 (rounds 0..49) from standard IV, full padding, feed-forward, complete 256-bit digest, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 80,232` canonical gates/hash; numerator compression price `N = 88,292` gates/compression; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm enhanced with exact 8-round input-prefix cancellation (`S_8 = 0^8`), exact 5-round algebraic tail-peeling (`Z_50(x)`), MDFA + Stockmeyer PFA token-pair bit-column compression + `W[48]/W[49]` fusion, `K = 64` parallel bitslicing (`integer_caps_by_width[64]`), and a zero-overwrite flat append-only `uint64_t[65536]` DP array sorted by deterministic in-place Heapsort (no differential or collision-finding cryptanalysis across all 50 rounds), achieving a self-contained `collision-gates-v3` bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero search preprocessing and zero nonuniform advice (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "sha256-r50-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-advice 128-byte two-block injective domain:** Fix Block 1 to `M_1 = 0^64`, yielding `IV_2 = Compress_50(IV, 0^64) = (0xecfa11c3, 0x8497e207, 0xf505e3fe, 0xa593edda, 0x6eff2f33, 0xa89f4233, 0x538a97f2, 0x0f06e61b)` via 1 literal 50-round compression at startup (`target_compressions`). Solve the unique 8-step algebraic inversion for Block-2 prefix `W[0..7] = (0x9e8ecc92, 0x0207ae7d, 0xc7a477b3, 0x6f23286f, 0xc3b9a677, 0xb103280d, 0xfc2e8992, 0x67e98f68)` driving `S_8 = 0^8`. For any `x in {0,1}^256` (`W[8..15]`), define `M(x) = 0^64 || W[0..7] || x` (FIPS 180-4 appends identical Block 3 `PAD3 = (0x80000000, 0, ..., 0, 1024)`).

## 2. Exact 5-Round Tail-Peeled Bijection `Z_50(x)` and `62,480`-Gate `OptDag` Boolean Step Circuit

Let `RawComp_50(IV_2, W[0..7] || x) = (a_50, a_49, a_48, a_47, e_50, e_49, e_48, e_47)` be the 8-word working state after Round 49. Define `f(x) = Z_50(x) = (z_0, z_1, e_48, e_47, T1_45, a_45, a_44, a_43)` skipping `T2_45..T2_49` and `a_46..a_50` and fusing `W[48]/W[49]` directly into `z_1/z_0`. There exists an unconditional input-independent public bijection `Phi_50` with explicit inverse `Phi_50^(-1)` satisfying `RawComp_50(IV_2, W[0..7] || x) = Phi_50(Z_50(x))` for every `x in {0,1}^256`. The complete fixed straight-line gate sequence is statically compiled directly from the closed-form 5-round peeling equations and Appendix B Boolean adder identities (including dual-polarity constant reduction `w_1+...+w_m + K = ~((~w_1)+...+(~w_m) + (m-1-K))`) and supplied as part of the fixed program image (budgeted in RAM at `276148` B; zero runtime synthesis, zero search preprocessing). The independent regression verifier in `experiments/sha256_r50_k64_exp.py` (SHA-256 `676165a915821ff1d20daadf16eb6651243ba3bb250cc30d1312e5118c193898`) checks exact 64-lane bit-sliced equivalence and yields:

- **EXACT_STEP_XOR**: `49270` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `10268` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `2942` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `6557` unary NOT operations per evaluation (cap `0`).
- **EXACT_STEP_TOTAL**: `62480` two-input Boolean gates per evaluation (`49270 + 10268 + 2942`, `-17752` gates / `-22.13%` below `D = 80,232`), with exact linear-scan peak register file `PEAK_REGS = 1475` bit-planes.

Universal equivalence `Phi_50(Z_50(x)) = RawComp_50(IV_2, W[0..7] || x)` for all `x in {0,1}^256` holds analytically by exact algebraic identity of the 5-round peeling equations and Boolean MDFA/PFA identities (Appendix B); the 64-lane test in `experiments/sha256_r50_k64_exp.py` provides an independent executable regression check. The straight-line step circuit executes directly as a fixed-sequence unrolled register circuit with compile-time fixed register operands and unconditional writes to fixed destinations (no dynamic DAG table, no record fetch, no software decode/interpreter loop, no indirect register addressing, and no runtime construction). At parallel bit-sliced width `K = 64` (`U = 1`), each gate executes as a 64-bit bitwise op (`integer_caps_by_width[64]`), costing `62,480` gates/eval. In collision retrace, a separate straight-line width-32 routine evaluates `Z_50(x)` using `380` `add[32]`, `448` `xor[32]`, and `78` `and[32]` (`fixed_rotate[32] = fixed_shift[32] = 0`).

## 3. Complete Algorithm: `K = 64` Bitsliced Walk, `theta = (15/16) * 2^(-112)` DP Filter, Flat Sorted DP Array, and Width-32 Retrace

- Parallel lanes `K = 64`, Stage-1 `d_1 = 13` (`p_s1 = 0.007782535`), full DP predicate `theta = (15/16) * 2^(-112)` (`L = (16/15) * 2^112`), `EPOCH_STEPS = 2^31`, `N_outer = 2477025741745126295312793600`, `N_steps = 5319372276072729702879043301199052800`, `E = 64 * N_steps = 340439825668654700984258771276739379200`.
- Trail-cut threshold `L_max = 110768999648742983259735897120178176`, cut check every `2^44` outer epochs (`N_cut_checks = 140802611767022`), `L_cap = 110768999648780762191598854281887744`, `H_max = 41912666751634733688448253555638272`, `R_max = 65536` (`524,288` B flat append-only `uint64_t` array, **zero overwrites**, in-place Heapsort), `C_cuts = 1024`, `C_trails = 66624`, `C_verify = 1`.
- Record encoding (`uint64_t`): `(tag47 << 17) | trail_id` (`tag47 = (y >> 116) & (2^47 - 1)` disjoint from `y[0..115]`).

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

- Flat DP array (`65,536 * 8 B`, `2^14` aligned 256-bit words accessed via explicit `load_DP_u64`/`store_DP_u64` lowering in Appendix A): `524288` B; 1 fixed-sequence unrolled straight-line `K = 64` step register circuit (`62480 * 4 B`, conservatively retained in RAM): `249920` B; explicit unary NOT encoding (`6557 * 4 B`, conservatively retained in RAM): `26228` B; live `uint64_t` bit-planes (`1475 * 8 B`): `11800` B; aligned `META[0..127]`: `4096` B; checkpoint buffer (`512 * 32 B`, `width=256, address_bits=9`): `16384` B; straight-line width-32 retrace routine: `16384` B; control/scalar/scatter/extract/heapsort/outputs: `32768` B.
- **Total peak memory:** `881868` B `<= 1,048,576` B (`166708` B spare headroom; `memory_log2_bytes = 20`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`.

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

- **LINE_STEP_XOR64**: `5319372276072729702879043301199052800 * 49270` operations of `integer_caps_by_width[64].xor` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_AND64**: `5319372276072729702879043301199052800 * 10268` operations of `integer_caps_by_width[64].and` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_OR64**: `5319372276072729702879043301199052800 * 2942` operations of `integer_caps_by_width[64].or` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_NOT64**: `5319372276072729702879043301199052800 * 6557` operations of `integer_caps_by_width[64].not` (`0` gates each; `program_enforced_limit`).
- **LINE_INNER_S1_OR64**: `5319372276072729702879043301199052800 * 12` operations of `integer_caps_by_width[64].or` (`64` gates each; 13-bit Stage-1 OR tree, `program_enforced_limit`).
- **LINE_INNER_S1_NEQ64**: `5319372276072729702879043301199052800` operations of `integer_caps_by_width[64].not_equal` (`127` gates each; `program_enforced_limit`).
- **LINE_INNER_CTR_ADD32**: `5319372276072729702879043301199052800` operations of `integer_caps_by_width[32].add` (`154` gates each; `program_enforced_limit`).
- **LINE_INNER_CTR_EQ32**: `5319372276072729702879043301199052800` operations of `integer_caps_by_width[32].equal` (`63` gates each; `program_enforced_limit`).
- **LINE_INNER_EXIT_OR1**: `5319372276072729702879043301199052800` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_INNER_BRANCH**: `5319372276072729702879043301199052800` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_OUTER_EPOCH_CTRL_K**: `(2477025741745126295312793600 + 1) * 16` non-memory ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_S2_OR64**: `41912666751634733688448253555638272 * 100` operations of `integer_caps_by_width[64].or` (`64` gates each; `program_enforced_limit`).
- **LINE_S2_AND64**: `41912666751634733688448253555638272 * 3` operations of `integer_caps_by_width[64].and` (`64` gates each; `program_enforced_limit`).
- **LINE_S2_NOT64**: `41912666751634733688448253555638272` operations of `integer_caps_by_width[64].not` (`0` gates each; `program_enforced_limit`).
- **LINE_S2_NEQ64**: `41912666751634733688448253555638272` operations of `integer_caps_by_width[64].not_equal` (`127` gates each; `program_enforced_limit`).
- **LINE_S2_CAP_ADD128**: `41912666751634733688448253555638273` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_S2_CAP_CMP128**: `41912666751634733688448253555638273` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_S2_BRANCHES**: `167650671960590418244045604848140292` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; all 4 `HANDLE_EXIT` branches, `program_enforced_limit`).
- **LINE_CUT_META_READ**: `140802611767022 * 64` aligned reads of `META[64 + l]` at `addressed_memory_caps.read(width=256, address_bits=7)` (`97,536` gates each; `worst_case`).
- **LINE_CUT_CTRL_K**: `140802611767022 * 64 * 16 + (1024 + 1) * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; `program_enforced_limit`).
- **LINE_CUT_META_WRITE**: `1024 * 2` aligned writes at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `program_enforced_limit`).
- **LINE_DP_APPEND_READ**: `65536` aligned 256-bit DP word reads (for read-modify-write inside `store_DP_u64`) at `addressed_memory_caps.read(width=256, address_bits=14)` (`12,582,144` gates each; `program_enforced_limit`).
- **LINE_DP_APPEND_WRITE**: `65536` aligned 256-bit DP word writes inside `store_DP_u64` at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `program_enforced_limit`).
- **LINE_DP_META_READ**: `65536` aligned reads of `META[l]` at `addressed_memory_caps.read(width=256, address_bits=7)` (`97,536` gates each; `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `65536 * 2` aligned writes at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(65536 + 1) * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; `<= R_max + 1` entries each `320 + 1,025 + 16 + 9 + 1,282 = 2,652 <= 4,096` ops/DP including `store_DP_u64` lowering, `program_enforced_limit`).
- **LINE_SORT_DP_READS**: `65536 * 256` aligned 256-bit DP word reads at `addressed_memory_caps.read(width=256, address_bits=14)` (`12,582,144` gates each; Heapsort `<= 87 * R_max` loads + `<= 36 * R_max` store RMW reads + `<= 2 * R_max` adjacent scan = `125 * R_max <= 256 * R_max`, `worst_case`).
- **LINE_SORT_DP_WRITES**: `65536 * 128` aligned 256-bit DP word writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; Heapsort `<= 36 * R_max <= 128 * R_max`, `worst_case`).
- **LINE_SORT_SCAN_CTRL_K**: `65536 * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; Heapsort comparisons/indices + `load_DP_u64`/`store_DP_u64` subword alignment/mask/merge ops `<= 1,350 * R_max <= 4,096 * R_max`, `worst_case`).
- **LINE_RETRACE_ADD32**: `228677407478046912372427141016453120 * 380` operations of `integer_caps_by_width[32].add` (`154` gates each; straight-line width-32 `Z_50` retrace, `program_enforced_limit`).
- **LINE_RETRACE_XOR32**: `228677407478046912372427141016453120 * 448` operations of `integer_caps_by_width[32].xor` (`32` gates each; `program_enforced_limit`).
- **LINE_RETRACE_AND32**: `228677407478046912372427141016453120 * 80` operations of `integer_caps_by_width[32].and` (`32` gates each; `78` in `Z_50` + `2` in `is_dp_w32`, `program_enforced_limit`).
- **LINE_RETRACE_DP_OR32**: `228677407478046912372427141016453120 * 3` operations of `integer_caps_by_width[32].or` (`32` gates each; `is_dp_w32` lower 112-bit OR reduction, `program_enforced_limit`).
- **LINE_RETRACE_DP_EQ32**: `228677407478046912372427141016453120` operations of `integer_caps_by_width[32].equal` (`63` gates each; `is_dp_w32`, `program_enforced_limit`).
- **LINE_RETRACE_DP_NEQ32**: `228677407478046912372427141016453120` operations of `integer_caps_by_width[32].not_equal` (`63` gates each; `is_dp_w32`, `program_enforced_limit`).
- **LINE_RETRACE_DP_AND1**: `228677407478046912372427141016453120` operations of `integer_caps_by_width[1].and` (`1` gate each; `is_dp_w32`, `program_enforced_limit`).
- **LINE_RETRACE_AND128**: `228677407478046912372427141016453120` operations of `integer_caps_by_width[128].and` (`128` gates each; checkpoint stride mask, `program_enforced_limit`).
- **LINE_RETRACE_EQ128**: `228677407478046912372427141016453120` operations of `integer_caps_by_width[128].equal` (`255` gates each; checkpoint trigger, `program_enforced_limit`).
- **LINE_RETRACE_EQ256**: `228677407478046912372427141016453120` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; Pass 2 binary search & lockstep, `program_enforced_limit`).
- **LINE_RETRACE_ADD128**: `228677407478046912372427141016453120` operations of `integer_caps_by_width[128].add` (`634` gates each; step counters, `program_enforced_limit`).
- **LINE_RETRACE_CMP128**: `228677407478046912372427141016453152` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; loop bounds, `program_enforced_limit`).
- **LINE_RETRACE_NOT1**: `228677407478046912372427141016453152` operations of `integer_caps_by_width[1].not` (`0` gates each; negating 1-bit loop comparisons in Pass 1 and Pass 2, `program_enforced_limit`).
- **LINE_RETRACE_BRANCH**: `914709629912187649489708564065812512` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; all Pass 1 & Pass 2 branches, `program_enforced_limit`).
- **LINE_RETRACE_CKPT_READS**: `512` aligned checkpoint reads at `addressed_memory_caps.read(width=256, address_bits=9)` (`392,448` gates each; Pass 2 uses `<= 18 <= 512`, `worst_case`).
- **LINE_RETRACE_CKPT_WRITES**: `512` aligned checkpoint writes at `addressed_memory_caps.write(width=256, address_bits=9)` (`394,238` gates each; Pass 1 writes `<= 512`, `worst_case`).
- **LINE_RETRACE_SETUP_K**: `4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; Pass 1 index shifts + Pass 2 long/short swap, `diff`, `q`, `rem`, and 8-iteration binary search control with compile-time `Delta = 2^109`, `worst_case`).
- **LINE_STARTUP_META_WRITE**: `128` initial aligned writes of `META[0..127]` at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `131072` non-memory ops at `neutral_caps.K` (`6,375` gates each; startup `IV_2` packing + inline 8-step inversion `304` ops + `S_0` draw + `zero_planes` 256 + 64 lane `scatter_lane` `82,048` + `M(a), M(b)` 8 ops = `82,900 <= 131,072`, `worst_case`).
- **LINE_FINAL_MSG_EQ256**: `4` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_MSG_COMB_K**: `8` non-memory ops at `neutral_caps.K` (`6,375` gates each; `3` `and256` + `1` `xor256` = `4 <= 8` ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_BLOCK_PACK_K**: `512` non-memory ops at `neutral_caps.K` (`6,375` gates each; `2 * 103 = 206 <= 512` ops in exhibited `verify_sha256_3block`; literal `Compress_50` includes FIPS 180-4 8-word feed-forward, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_DIGEST_EQ256**: `1` operation of `old_word_ram_primitive_caps.equal256` (`511` gates; `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_VERIFY_BRANCH**: `2` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit` via `C_verify = 1`).
- **LINE_TARGET_VERIFY_H7**: `7` literal 50-round SHA-256 compressions (`target_compressions`, priced at `N = 88,292` gates each: `1` startup `Compress_50(IV, 0^64)` + `6` final 3-block SHA-256 verification compressions for `M(a)` and `M(b)`, `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`Pr_{S_0}[Y_f = 1] >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** Under a fresh uniform random 256-bit base seed `S_0`, let `Y_f in {0, 1}` be the binary collision-success indicator that the deterministic algorithm `Alg(S_0; f)` for `f(x) = Z_50(x) = Phi_50^(-1)(RawComp_50(IV_2, W[0..7] || x))` halts with `out_valid == 1` (outputting two distinct 128-byte messages `M(a) != M(b)` whose complete 256-bit target digests agree), and let `Y_F in {0, 1}` be the corresponding indicator when `f` is replaced by an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256`. Then `|Pr_{S_0}[Y_f = 1] - Pr_{S_0, F}[Y_F = 1]| <= delta_TV = 0.0005` (equivalently, `d_TV(Law(Y_f), Law(Y_F)) <= 0.0005` on the 2-element support `{0, 1}`).
- **Cryptanalytic Context & Independence:** Following the standard exploratory random-function heuristic for distinguished-point collision search on full-diffusion hash functions (van Oorschot & Wiener, J. Cryptology 1999), `42` active nonlinear SHA-256 rounds are well past full 256-bit diffusion and beyond the best known 31-39 round SHA-256 collision attacks, with no known structural bias on counter-salted starts `S_0 XOR trail_id` or the 116-bit DP predicate `y[0..115]`; `tag47 = (y >> 116) & (2^47 - 1)` is strictly bit-disjoint from `y[0..115]`.
- **Evidence & Scope:** Supported empirically at reduced widths (`w = 10` and `w = 12` bits) by `experiment:sha256-r50-mdfa-k64-mask10` (`256` organizer-seeded 96-step walks checking 10-bit complete-digest XOR mask repeats, multi-width `w=10,12` empirical repeat-step scaling against ideal `sqrt(pi/2)*2^(w/2)`, counter-salted 1-bit start avalanche across 128 starts, scaled 5-bit DP geometric hitting-time distribution and disjoint `tag47` bit balance across 48 trails, 64-lane bitsliced equivalence, and full `65,536`-entry deterministic Heapsort verification). Extrapolating to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Score sensitivity:** Multiplicative collision-hazard deficit `(1 - eps)` adds `-0.5 * log2(1 - eps)` bits: `+0.00725` (`eps = 0.01`), `+0.03700` (`eps = 0.05`), `+0.07600` (`eps = 0.10`), `+0.20752` (`eps = 0.25`).

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256` (Before TV Transfer)

Sampling `F` lazily in execution order across `E = 64 * N_steps = 340439825668654700984258771276739379200` evaluations (query `v` at step `t(v) = ceil(v / 64)`), `L_cap = L_max + 2^75 = 110768999648780762191598854281887744` (exact since `META[64+l]` stores `cur_step <= start_step`, so cut checks every `2^75` steps trigger at or before `L_max + 2^75`):

1. **First repeat (`tau <= E`):** `Pr[tau <= E] >= 1 - exp(-E*(E - 1)/2^257) >= 0.393750000000`.
2. **Adaptive fresh-vs-repeated decomposition (`F_multi_coll` and `F_trail_s1`):** Total collision events satisfy `C_total <= Bin(E, E/2^256)` with `Pr[F_multi_coll] = Pr[C_total >= 12] <= (E^2 / 2^256)^12 / 12! <= 2.110984201106e-09`. Let `F_trail_s1` be the event that any of the `<= C_trails` started trails has `> 2 * L_cap * 2^(-13)` fresh Stage-1 hits (`F(x)[0..12] == 0`) along its `<= L_cap` fresh queries; by multiplicative Chernoff and union bound over `C_trails = 66624`, `Pr[F_trail_s1] <= 1.00e-60`. Outside `F_multi_coll U F_trail_s1`, at most `11` repeated single-lane suffixes (length `<= L_cap` each) occur, giving `DP_total <= DP_fresh + 11` and `H_total <= H_fresh + R_s1_rep` with `R_s1_rep = ceil(22 * L_cap * 2^(-13)) = 297475340853659277967366081740800`.
3. **Collisions into any active unfinished trail (`F_active`, strictly subsumes `F_same`):** On `{tau >= v}`, `A(v)` (queries on the 64 currently-active trails) is `F_{v-1}`-measurable with `E[|A*(v)|] <= 64 * L`, so `Pr[F_active] <= 64 * E * L / 2^256 <= 1.042148676741e-03`. Outside `F_active`, `x_i` lies on a distinct already-completed trail `T_1`.
4. **Late-tail collision whose merging trail fails to finish before `N_steps` (`F_late_tail`):** On `{tau >= v}`, `C_bad(v)` (queries on already-completed trails with remaining distance `R_1(u) > N_steps - t(v)`) is `F_{v-1}`-measurable; summing over `k = N_steps - t(v) >= 0` (`64` queries/step) and all `<= C_trails` trails gives `Pr[F_late_tail] <= 64 * C_trails * L^2 / 2^256 <= 1.129557291667e-03`.
5. **Trail cut (`F_cut`):** `Pr[F_cut] <= 1.373222989413e-04`; **Seed hit (`F_seed`):** `<= 1.958809370722e-34`; **False 47-bit tag (`F_false_tag`):** `<= 1.525855623186e-05`; **Cap overflows (`F_dp_ovf`, `F_h_ovf`):** `H_max - R_s1_rep >= 1.005 * mu_s1 + 10^31` leaves `> 2.06e32` (`> 10^15` sigma) strictly above `mu_s1`, giving `<= 1e-60` each (zero overwrites: `F_bkt_ovf = 0`).
- **Ideal-function total failure bound (excluding TV):** `p_ideal_err <= 0.002324288935`.
- **Ideal-function collision success lower bound:** `P_ideal = Pr_{S_0, F}[Y_F = 1] >= 0.393750000000 - 0.002324288935 = 0.391425711065`.

### 6.3 Transfer to Fixed Target `f` via `H1-random-function-model`

Applying `H1-random-function-model` (`|Pr_{S_0}[Y_f = 1] - Pr_{S_0, F}[Y_F = 1]| <= delta_TV = 0.0005`) to `P_ideal >= 0.391425711065` yields the certified collision success probability for fixed `sha256-r50-prefix-v1`:
- **Certified real-target success probability:** `Pr_{S_0}[Y_f = 1] >= P_ideal - delta_TV >= 0.391425711065 - 0.000500000000 = 0.390925711065 > 0.39`.

## Appendix A. Complete Exhibited Primitive-Op Algorithm Listing and Hard-Cap Enforcement

Every operation below uses exclusively listed `old_word_ram_primitive_caps`, width-specific `integer_caps_by_width` (widths 1, 32, 64, 128), or `addressed_memory_caps` (`META` at `width=256, address_bits=7`; `DP` at `width=256, address_bits=14`; `CKPT` at `width=256, address_bits=9`). Every program-enforced limit is checked BEFORE executing the guarded body.

```text
proc load_DP_u64(idx) -> val:                    # 1 addressed read(width=256, address_bits=14) + 5 old word-RAM K-ops
  waddr <- fixed-shift256(idx, -2)               # 14-bit physical 256-bit word address (idx >> 2)
  lane  <- and256(idx, 3)                        # 2-bit subword lane index (0..3)
  sh    <- fixed-shift256(lane, +6)              # bit offset = 64 * lane in {0, 64, 128, 192}
  word  <- read_DP_w256(waddr)                   # addressed_memory_caps.read(width=256, address_bits=14)
  return and256(variable-logical-shift256(word, -sh), 0xFFFFFFFFFFFFFFFF)

proc store_DP_u64(idx, val):                     # 1 read(width=256, address_bits=14) + 1 write(width=256, address_bits=14) + 9 old word-RAM K-ops
  waddr <- fixed-shift256(idx, -2)               # 14-bit physical 256-bit word address (idx >> 2)
  lane  <- and256(idx, 3)                        # 2-bit subword lane index (0..3)
  sh    <- fixed-shift256(lane, +6)              # bit offset = 64 * lane in {0, 64, 128, 192}
  word  <- read_DP_w256(waddr)                   # addressed_memory_caps.read(width=256, address_bits=14)
  mask  <- variable-logical-shift256(0xFFFFFFFFFFFFFFFF, +sh)
  clr   <- and256(word, not256(mask))
  ins   <- variable-logical-shift256(and256(val, 0xFFFFFFFFFFFFFFFF), +sh)
  write_DP_w256(waddr, or256(clr, ins))          # addressed_memory_caps.write(width=256, address_bits=14)

proc zero_planes(): for b = 0 .. 255: R_out_b <- load-immediate256(0)  # 256 ops
proc scatter_lane(l, x_val):                     # 2 + 256*5 = 1,282 ops (unrolled b=0..255)
  lane_bit <- variable-logical-shift256(1, l); clear_mask <- not256(lane_bit)
  for b = 0 .. 255: t0 <- fixed-shift256(x_val, -b); t1 <- and256(t0, 1); t2 <- variable-logical-shift256(t1, l); t3 <- and256(R_out_b, clear_mask); R_out_b <- or256(t3, t2)
proc extract_lane(l) -> y_val:                   # 1 + 256*4 = 1,025 ops (unrolled b=0..255)
  y_val <- load-immediate256(0)
  for b = 0 .. 255: t0 <- variable-logical-shift256(R_out_b, -l); t1 <- and256(t0, 1); t2 <- fixed-shift256(t1, +b); y_val <- or256(y_val, t2)

proc exec_step_dag_64lanes():                    # Statically compiled fixed straight-line K=64 circuit for Z_50(x) (0 runtime synthesis)
  # Fixed compile-time unrolling of message schedule W[16..47] + Rounds 8..44 + 5-round peeled tail Z_50(x)
  # over live uint64_t bit-planes R_out_0..255 using the exact closed-form Appendix B adder equations (dual-polarity constant folding).
  # Exact static gate count in fixed program image (276148 B in RAM): 49270 xor[64], 10268 and[64], 2942 or[64], 6557 not[64]
  # (peak 1475 live planes; zero dynamic table fetch, zero runtime builder execution, zero preprocessing; verified in experiments/sha256_r50_k64_exp.py).

proc step_w32(x) -> y:                           # Straight-line width-32 Z_50(x): 380 add[32] + 448 xor[32] + 78 and[32] (fixed_rotate/shift[32] = 0; verified in experiments/sha256_r50_k64_exp.py)
  W[0..7] <- W07_const[0..7]; W[8..15] <- x[0..7]
  for t = 16 .. 49:  # Unrolled (34 words * (3 add[32] + 4 xor[32]))
    s0 <- xor[32](xor[32](ror32(W[t-15], 7), ror32(W[t-15], 18)), shr32(W[t-15], 3))
    s1 <- xor[32](xor[32](ror32(W[t-2], 17), ror32(W[t-2], 19)), shr32(W[t-2], 10))
    W[t] <- add[32](add[32](W[t-16], s0), add[32](W[t-7], s1))
  (a, b, c, d, e, f, g, h, prev_ab) <- (0, 0, 0, 0, 0, 0, 0, 0, 0)
  for t = 8 .. 44:  # Unrolled (37 rounds * (7 add[32] + 8 xor[32] + 2 and[32]))
    S1 <- xor[32](xor[32](ror32(e, 6), ror32(e, 11)), ror32(e, 25)); Ch <- xor[32](g, and[32](e, xor[32](f, g)))
    T1 <- add[32](add[32](add[32](h, S1), add[32](Ch, K[t])), W[t])
    S0 <- xor[32](xor[32](ror32(a, 2), ror32(a, 13)), ror32(a, 22)); cur_ab <- xor[32](a, b); Maj <- xor[32](b, and[32](cur_ab, prev_ab))
    T2 <- add[32](S0, Maj); a_n <- add[32](T1, T2); e_n <- add[32](d, T1); (a,b,c,d,e,f,g,h,prev_ab) <- (a_n,a,b,c,e_n,e,f,g,cur_ab)
  # 5-round peeled tail (19 add[32] + 16 xor[32] + 4 and[32]):
  S1 <- xor[32](xor[32](ror32(e, 6), ror32(e, 11)), ror32(e, 25)); Ch <- xor[32](g, and[32](e, xor[32](f, g))); T1_m5 <- add[32](add[32](add[32](h, S1), add[32](Ch, K[45])), W[45]); e0 <- add[32](d, T1_m5)
  S1 <- xor[32](xor[32](ror32(e0, 6), ror32(e0, 11)), ror32(e0, 25)); Ch0 <- xor[32](f, and[32](e0, xor[32](e, f))); ep1 <- add[32](add[32](add[32](c, g), add[32](S1, Ch0)), add[32](K[46], W[46]))
  S1 <- xor[32](xor[32](ror32(ep1, 6), ror32(ep1, 11)), ror32(ep1, 25)); Ch1 <- xor[32](e, and[32](ep1, xor[32](e0, e))); ep2 <- add[32](add[32](add[32](b, f), add[32](S1, Ch1)), add[32](K[47], W[47]))
  S1 <- xor[32](xor[32](ror32(ep2, 6), ror32(ep2, 11)), ror32(ep2, 25)); Ch2 <- xor[32](e0, and[32](ep2, xor[32](ep1, e0))); z1 <- add[32](add[32](e, S1), add[32](Ch2, W[48])); z0 <- add[32](e0, W[49])
  return (z0, z1, ep2, ep1, T1_m5, a, b, c)  # Grand total: 380 add[32] + 448 xor[32] + 78 and[32]
proc is_dp_w32(y) -> bit1:                       # 3 or[32] + 2 and[32] + 1 equal[32] + 1 not_equal[32] + 1 and[1]
  lo112 <- or[32](or[32](w0, w1), or[32](w2, and[32](w3, 0xFFFF)))
  z112  <- equal[32](lo112, 0); n116 <- not_equal[32](and[32](w3, 0xF0000), 0xF0000)
  return and[1](z112, n116)

proc sift_down(DP, start, end):                  # Max-heap sift-down on uint64_t DP[0..n-1] via load_DP_u64/store_DP_u64 (width=256, addr_bits=14)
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

proc heapsort_inplace_u64(DP, n):                # n <= R_max = 65536; worst-case loads <= 87*R_max, stores <= 36*R_max (total reads <= 125*R_max <= 256*R_max, writes <= 36*R_max <= 128*R_max)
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

proc exec_step_dag_64lanes():                    # Compile-time unrolled straight-line K=64 OptDag circuit for Z_50(x) (exact 49270 xor[64] + 10268 and[64] + 2942 or[64] + 6557 not[64]; deterministic builder exhibited verbatim in experiments/sha256_r50_k64_exp.py expanding Appendix B MDFA/PFA/token-adder equations over W[16..49], Rounds 8..44, and 5-round peeled tail; zero runtime DAG construction or indirect addressing)
  # Input: 256 64-bit planes R_out_0..255 (= W[8..15]); Fixed compile-time constants: W[0..7] = (0x9e8ecc92, 0x0207ae7d, 0xc7a477b3, 0x6f23286f, 0xc3b9a677, 0xb103280d, 0xfc2e8992, 0x67e98f68), K[8..49], S_8 = 0^8.
  # Executes 34 unrolled message-schedule words W[16..49] + 37 unrolled compression rounds (8..44) + 5-round peeled tail (z0,z1,e_48,e_47,T1_45,a_45,a_44,a_43) using Appendix B B_2 equations directly over 1475 fixed architectural uint64 registers, writing output bit-planes back into R_out_0..255.

proc main():
  # 1. Startup: IV_2 <- Compress_50(IV, 0^64) (1 target_compression); inline 8-step algebraic inversion (304 ops in startup_and_output_K: 8 steps * 38 old word-RAM ops computing S0, Maj, S1, Ch, T2, T1=-T2, W[i]=(T1-h-S1-Ch-K[i])&0xFFFFFFFF, state update) yields W[0..7] packed into W07_reg (14 ops).
  S_0 <- independent-uniform-random256(); zero_planes()
  for l = 0 .. 63: x_l <- xor256(S_0, l); scatter_lane(l, x_l); write_META(l, l); write_META(64 + l, 0)
  next_trail_id <- 64; h_cnt <- 0; dp_cnt <- 0; cut_cnt <- 0; verify_cnt <- 0; cur_step <- 0
  for outer = 0 .. N_outer - 1:
    ep_step <- load-immediate256(0)
    while true:
      exec_step_dag_64lanes()                    # Straight-line K=64 OptDag Z_50(x) circuit
      s1_or <- OR_tree_13(R_out_0 .. R_out_12)   # 12 or[64]
      any_s1 <- not_equal[64](s1_or, 0xFFFFFFFFFFFFFFFF)
      ep_step <- add[32](ep_step, 1); ep_done <- equal[32](ep_step, EPOCH_STEPS)
      if conditional-branch256(or[1](any_s1, ep_done)): goto HANDLE_EXIT
    HANDLE_EXIT:
      if conditional-branch256(any_s1):
        h_cnt <- add[128](h_cnt, 1); if conditional-branch256(unsigned_compare[128](H_max, h_cnt)): goto PHASE3_SORT
        s2_or <- OR_tree_99(s1_or, R_out_13 .. R_out_111)  # 99 or[64]
        top4_all1 <- and[64](and[64](R_out_112, R_out_113), and[64](R_out_114, R_out_115))  # 3 and[64]
        dp_mask <- not[64](or[64](s2_or, top4_all1))       # 1 or[64] + 1 not[64]
        if conditional-branch256(not_equal[64](dp_mask, 0)):
          for l = 0 .. 63:
            if conditional-branch256(and256(variable-logical-shift256(dp_mask, -l), 1)):
              if conditional-branch256(xor256(unsigned-order256(dp_cnt, R_max), 1)): goto PHASE3_SORT
              y <- extract_lane(l); cur_id <- read_META(l)
              tag47 <- and256(fixed-shift256(y, -116), (1<<47)-1)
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

proc verify_sha256_3block(M0, M1, M2, M3) -> D:  # Exact 103 old word-RAM K-ops + 3 literal Compress_50 (target_compressions, each includes FIPS 180-4 feed-forward)
  for j = 0 .. 7: iv_j <- load-immediate256(SHA256_IV[j])                                   # 8 ops
  for j = 0 .. 7: b1_j <- and256(fixed-shift256(M0, -32*(7-j)), 0xFFFFFFFF)                 # 16 ops (big-endian unrolled)
  for j = 0 .. 7: b1_{8+j} <- and256(fixed-shift256(M1, -32*(7-j)), 0xFFFFFFFF)             # 16 ops (big-endian unrolled)
  cv1_0..cv1_7 <- Compress_50(iv_0..iv_7, b1_0..b1_15)                                     # 1 target_compression
  for j = 0 .. 7: b2_j <- and256(fixed-shift256(M2, -32*(7-j)), 0xFFFFFFFF)                 # 16 ops (big-endian unrolled)
  for j = 0 .. 7: b2_{8+j} <- and256(fixed-shift256(M3, -32*(7-j)), 0xFFFFFFFF)             # 16 ops (big-endian unrolled)
  cv2_0..cv2_7 <- Compress_50(cv1_0..cv1_7, b2_0..b2_15)                                   # 1 target_compression
  p_0 <- load-immediate256(0x80000000); for j = 1 .. 14: p_j <- load-immediate256(0); p_15 <- load-immediate256(1024)  # 16 ops
  h_0..h_7 <- Compress_50(cv2_0..cv2_7, p_0..p_15)                                         # 1 target_compression
  D <- load-immediate256(0); for j = 0 .. 7: D <- or256(D, fixed-shift256(h_j, +32*(7-j)))  # 15 ops; total 103 ops
  return D

proc recovery_replay_and_verify(id_1, id_2):
  # Pass 1a & 1b (<= 2*L_cap steps, compile-time stride Delta = 2^109, CKPT[0..255] for Trail 1, CKPT[256..511] for Trail 2):
  a <- xor256(S_0, id_1); b <- xor256(S_0, id_2); len_1 <- load-immediate256(0); len_2 <- load-immediate256(0)
  while true:
    if conditional-branch256(not[1](unsigned_compare[128](len_1, L_cap))): break
    if conditional-branch256(equal[128](and[128](len_1, DELTA_CKPT - 1), 0)): write_CKPT(fixed-shift256(len_1, -109), a)
    a <- step_w32(a); len_1 <- add[128](len_1, 1); if conditional-branch256(is_dp_w32(a)): break
  while true:
    if conditional-branch256(not[1](unsigned_compare[128](len_2, L_cap))): break
    if conditional-branch256(equal[128](and[128](len_2, DELTA_CKPT - 1), 0)): write_CKPT(add-mod-2^256(256, fixed-shift256(len_2, -109)), b)
    b <- step_w32(b); len_2 <- add[128](len_2, 1); if conditional-branch256(is_dp_w32(b)): break
  if conditional-branch256(xor256(equal256(a, b), 1)): HALT  # False 47-bit tag match
  # Pass 2: 8-step binary search on aligned checkpoints (<= 9*Delta steps, <= 18 <= 512 reads) + lockstep (<= 2*Delta steps):
  if conditional-branch256(unsigned_compare[128](len_1, len_2)): base_long <- 256; base_short <- 0; L_long <- len_2; L_short <- len_1
  else: base_long <- 0; base_short <- 256; L_long <- len_1; L_short <- len_2
  if conditional-branch256(equal256(L_short, 0)): HALT
  diff <- subtract-mod-2^256(L_long, L_short); q <- fixed-shift256(diff, -109); rem <- and256(diff, DELTA_CKPT - 1)
  lo <- load-immediate256(0); hi <- add-mod-2^256(fixed-shift256(subtract-mod-2^256(L_short, 1), -109), 1)
  u <- read_CKPT(add-mod-2^256(base_long, q)); v <- read_CKPT(base_short); s <- load-immediate256(0)
  while true:
    if conditional-branch256(not[1](unsigned_compare[128](s, rem))): break
    u <- step_w32(u); s <- add[128](s, 1)
  if conditional-branch256(equal256(u, v)): HALT  # Seed hit
  u_lo <- move256(u); v_lo <- move256(v)
  for iter = 0 .. 7:
    if conditional-branch256(xor256(unsigned-order256(add-mod-2^256(lo, 1), hi), 1)): break
    mid <- fixed-shift256(add-mod-2^256(lo, hi), -1)
    u <- read_CKPT(add-mod-2^256(base_long, add-mod-2^256(mid, q))); v <- read_CKPT(add-mod-2^256(base_short, mid)); s <- load-immediate256(0)
    while true:
      if conditional-branch256(not[1](unsigned_compare[128](s, rem))): break
      u <- step_w32(u); s <- add[128](s, 1)
    if conditional-branch256(equal256(u, v)): hi <- mid
    else: lo <- mid; u_lo <- move256(u); v_lo <- move256(v)
  a <- move256(u_lo); b <- move256(v_lo); s <- load-immediate256(0)
  while true:
    if conditional-branch256(not[1](unsigned_compare[128](s, DELTA_CKPT))): HALT
    na <- step_w32(a); nb <- step_w32(b); s <- add[128](s, 1)
    if conditional-branch256(equal256(na, nb)): goto FINAL_VERIFY
    a <- move256(na); b <- move256(nb)
FINAL_VERIFY:
  Ma_0 <- load-immediate256(0); Ma_1 <- load-immediate256(0); Ma_2 <- move256(W07_reg); Ma_3 <- move256(a)
  Mb_0 <- load-immediate256(0); Mb_1 <- load-immediate256(0); Mb_2 <- move256(W07_reg); Mb_3 <- move256(b)
  eq0 <- equal256(Ma_0, Mb_0); eq1 <- equal256(Ma_1, Mb_1); eq2 <- equal256(Ma_2, Mb_2); eq3 <- equal256(Ma_3, Mb_3)
  eq01 <- and256(eq0, eq1); eq23 <- and256(eq2, eq3); all_eq <- and256(eq01, eq23); msg_distinct <- xor256(all_eq, 1)
  if conditional-branch256(all_eq): HALT
  D_a <- verify_sha256_3block(Ma_0, Ma_1, Ma_2, Ma_3); D_b <- verify_sha256_3block(Mb_0, Mb_1, Mb_2, Mb_3)  # 2 * 103 = 206 <= 512 K-ops in final_block_pack_K + 6 target_compressions
  dig_eq <- equal256(D_a, D_b); if conditional-branch256(dig_eq): out_valid <- move256(dig_eq); HALT  # Output-wire convention: fixed output registers (out_valid, Ma_0..Ma_3, Mb_0..Mb_3) are read directly upon HALT (0 extra gates; move256 has cap 0).
```

## Appendix B. Explicit Closed-Form `B_2` Equations for `MDFA`, `MDFA_c0`, `MDFA_c1`, `PFA`, and Token Half-Adders

1. **8-Gate `MDFA` (`6 XOR + 1 OR + 1 AND`):** `g1 = x1 ^ z`, `g2 = xy1 | g1`, `g3 = xy1 ^ z`, `a1 = g2 ^ g3`, `g5 = x2 ^ g3`, `s0 = g3 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
2. **6-Gate `MDFA_c0` (`z = 0`):** `g2 = xy1 | x1`, `a1 = g2 ^ xy1`, `g5 = x2 ^ xy1`, `s0 = xy1 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
3. **6-Gate `MDFA_c1` (`z = 1`):** `g2 = xy1 | (~x1)`, `g3 = ~xy1`, `a1 = g2 ^ g3`, `g5 = x2 ^ g3`, `s0 = g3 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
4. **4-Gate Stockmeyer `PFA`:** `s0 = z ^ x23`, `c_out = (x2 & (~x23)) ^ (z & x23)`.
5. **1-Gate Token Half-Adders:** `c = 0: s0 = xy, c_out = x & (~xy)`; `c = 1: s0 = ~xy, c_out = x | xy`.
