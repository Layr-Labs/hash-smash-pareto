# 3-Round BLAKE3 Ordinary Collision under `collision-gates-v3`: Zero-Advice `16,540`-Gate `OptDag` Circuit (`K = 0xC0000001`), `L = 8` `4`-Way Unrolled `B = 256` Speculative Batching, and `512x128` DP Table (`memory_log2_bytes = 20`)

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `blake3-r3-prefix-v1` (3-round prefix unkeyed BLAKE3, standard IV, counter `0`, `block_len = 64`, `flags = CHUNK_START | CHUNK_END | ROOT = 11`, complete 256-bit digest `v[0..7] ^ v[8..15]`, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 20,308` canonical gates/hash; numerator compression price `N = 24,004` gates/compression; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm enhanced with exact single-block Round-0 column-half-round constant specialization, `OptDag` Modified Double Full Adder (`MDFA` / `MDFA_c0` / `MDFA_c1` / Stockmeyer `PFA`) token-pair bit-column compression (`K = 0xC0000001`), and `L = 8, U = 4, B = 256` speculative batching (no differential or collision-finding cryptanalysis across all 3 rounds), achieving a self-contained `collision-gates-v3` bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero search preprocessing and zero nonuniform advice (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "blake3-r3-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-advice 64-byte single-block injective domain:** Fix `m[0..7] = 0xC0000001` and set `m[8..15] = x` (`M(x) = [0xC0000001]^8 || x`). Unconditionally injective with zero startup compression.

## 2. Exact `16,540`-Gate Straight-Line Boolean Step Circuit (`OptDag`, `M(x) = [0xC0000001]^8 || x`)

Round-0 column quarter-rounds (`G0..G3`) collapse identically to constants (`0` gates); Round-0 diagonal quarter-rounds (`G4..G7`) fold initial constant additions and XORs; Rounds `1..2` compress 3-operand additions (`a + b + m`) via 8-gate Modified Double Full Adders (`MDFA`), 6-gate constant variants (`MDFA_c0`/`MDFA_c1`), 4-gate Stockmeyer `PFA` blocks, and bit-column constant folding for `K = 0xC0000001` in `OptDag.plus_opt` (reducing steady-state 3-operand 32-bit addition from 306 to 277 gates). The deterministic builder in `experiments/blake3_r3_mdfa_u4_exp.py` (SHA-256 `27a6368d52a5db6afa9463c9c90f139f9e1a89f777b54a4fbd80a9ff63fec71d`) verifies 8-lane bit-sliced equivalence and yields:

- **EXACT_STEP_XOR**: `13478` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `2263` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `799` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `1594` unary NOT operations per evaluation (cap `0`).
- **EXACT_STEP_TOTAL**: `16540` two-input Boolean gates per evaluation (`13478 + 2263 + 799`, `-3768` gates / `-18.55%` below `D = 20,308`), with exact linear-scan peak register file `PEAK_REGS = 773` bit-planes.

At parallel bit-sliced width `L = 8`, each gate executes as an 8-bit bitwise op (`integer_caps_by_width[8]`), costing `8 * 16,540 = 132,320` gates per 8-lane step (`16,540` gates/eval). In recovery, a separate width-1 straight-line copy runs at scalar width `1`.

## 3. Complete Algorithm, `L = 8` `4`-Way Unrolled `B = 256` Speculative Batching, Hard Limits, and Data Structures

### 3.1 Exact Parameters and Hard Caps

- Parallel lanes: `L = 8`, speculative batch length: `B = 256` steps/batch, unroll factor: `U = 4` steps/iteration (`B / U = 64` loop iterations per batch, `N_spec_iters = 10626202469378469299410155544307040256`).
- Distinguished-point predicate `DP(y)`: lowest `d = 113` bits of `y` are zero (`theta = 2^(-113)`).
- Tier-1 prefilter `T1(y)`: lowest `k_1 = 32` bits of `y` are zero (`2^(-32)`).
- Inner batch loop per epoch: `N_batches_inner = 2^54 = 18014398509481984` batches (`= 2^62 = 4611686018427387904` parallel steps per outer epoch; fits in `uint64`).
- Outer epoch count: `N_outer = 9216761442056774656` (`< 2^64`). Total batches: `N_batches = 166034413584038582803283680379797504`, total steps: `N_steps = 42504809877513877197640622177228161024`, total evals: `E = 340038479020111017581124977417825288192`.
- Tail reserve: `R_tail = 8 * 2^113 = 83076749736557242056487941267521536`, prefix budget `M_0 = L * (N_steps - R_tail) = 339373865022218559644673073887685115904`.
- Trail cut threshold: `L_max = 20 * 2^113 = 207691874341393105141219853168803840` (`E_max_epochs = 45035996273704960`), cut checks every `2^45` outer epochs (`N_cut_epochs = 261957`), hard max length `L_cap = L_max + 2^107 = 207854133618222318504611431179091968`.
- Hard caps: `C_spec = C_tier1 = 3 * C_tier1_fresh = 238701704481065906120252753559`, `C_dp = 34909`, `C_cuts = 1024`, `C_trails = 35941` (`< 65,536`), `C_verify = 1`.
- Unified `META[0..15]` (`16 = 2^4` aligned 256-bit words = `512` B; `address_bits = 4, width = 256`; each aligned 256-bit word stores one 64-bit entry zero-padded in bits `0..63`: `META[l] = trail_id[l]` and `META[8 + l] = start_epoch[l]` for `l in 0..7`); `512x128` DP table (`address_bits = 14, width = 256, 524,288 B`).

### 3.2 Exact Unrolled Speculative Batching Equivalence and Hard Halts

Each 256-step batch snapshots `S_save_0..255 <- R_out_0..255` (`256` `move256`, cap `0`), runs `4` back-to-back unrolled copies of `exec_step_dag_8lanes()` + 32-bit Tier-1 accumulation per 8-bit loop iteration (`b <- add[8](b, 4)`, executing `64` iterations per `256`-step batch) while accumulating `t1_acc |= t1_hit` (`31 + 1 = 32` `or[8]` per step), and only replays from `S_save` when `t1_acc != 0` (hard-capped at `C_spec = 3 * C_tier1_fresh`). Outside `F_tail_2nd U F_other_2rep`, at most 2 non-fresh lanes exist and no second repeat occurs before the colliding DP is recorded, so every distinct fresh state is evaluated at most 3 times total; hence total Tier-1 hits and total flagged batches are both unconditionally bounded by `3 * X_fresh <= C_spec = C_tier1`. Execution is bit-for-bit identical to stepwise execution on every non-halting path (verified by `verify_control_flow_and_caps()`).

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

- DP table (`512x128`, `16,384` aligned 256-bit words): `524288` B; `6` completely separate unrolled step circuit copies (`6` stored copies covering all `4` unrolled steps in the hot loop): `396960` B (`6 * 16540 * 4`); NOT encodings for all `6` copies: `38256` B (`6 * 1594 * 4`); 8-bit planes (`773 * 1`): `773` B; snapshot `S_save` (`256 * 1`): `256` B; aligned 256-bit `META[0..15]` (`16 * 32`): `512` B; unrolled scatter/extract routines: `16384` B; control/scalar/outputs: `16384` B.
- **Total peak memory:** `993813` B `<= 1,048,576` B (`54763` B spare headroom; `memory_log2_bytes = 20`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`.

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

- **LINE_STEP_XOR8**: `42504809877513877197640622177228161024 * 13478` operations of `integer_caps_by_width[8].xor` (`8` gates each; `worst_case`).
- **LINE_STEP_AND8**: `42504809877513877197640622177228161024 * 2263` operations of `integer_caps_by_width[8].and` (`8` gates each; `worst_case`).
- **LINE_STEP_OR8**: `42504809877513877197640622177228161024 * 799` operations of `integer_caps_by_width[8].or` (`8` gates each; `worst_case`).
- **LINE_STEP_NOT8**: `42504809877513877197640622177228161024 * 1594` operations of `integer_caps_by_width[8].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_OR8**: `42504809877513877197640622177228161024 * 32` operations of `integer_caps_by_width[8].or` (`8` gates each; 31 ORs for 32-bit Tier-1 tree + 1 accumulator OR per step, `worst_case`).
- **LINE_TIER1_NOT8**: `42504809877513877197640622177228161024 * 1` operations of `integer_caps_by_width[8].not` (`0` gates each; `worst_case`).
- **LINE_SPEC_LOOP_ADD8**: `10626202469378469299410155544307040256 * 1` operations of `integer_caps_by_width[8].add` (`34` gates each; `b <- add[8](b, 4)` once per `4` unrolled steps, `worst_case`).
- **LINE_SPEC_LOOP_NEQ8**: `10626202469378469299410155544307040256 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `not_equal[8](b, 0)` once per `4` unrolled steps, `worst_case`).
- **LINE_SPEC_LOOP_BRANCH**: `10626202469378469299410155544307040256 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; loop back-edge once per `4` unrolled steps, `worst_case`).
- **LINE_BATCH_SAVE_MOV**: `166034413584038582803283680379797504 * 256` operations of `old_word_ram_primitive_caps.move256` (`0` gates each; `worst_case`).
- **LINE_BATCH_INIT_IMM**: `166034413584038582803283680379797504 * 2` operations of `old_word_ram_primitive_caps.load-immediate256` (`0` gates each; `worst_case`).
- **LINE_BATCH_T1_NEQ8**: `166034413584038582803283680379797504 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `worst_case`).
- **LINE_BATCH_T1_BRANCH**: `166034413584038582803283680379797504 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
- **LINE_INNER_ADD64**: `166034413584038582803283680379797504 * 1` operations of `integer_caps_by_width[64].add` (`314` gates each; `worst_case`).
- **LINE_INNER_CMP64**: `166034413584038582803283680379797504 * 1` operations of `integer_caps_by_width[64].unsigned_compare` (`253` gates each; `worst_case`).
- **LINE_INNER_BRANCH**: `166034413584038582803283680379797504 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
- **LINE_OUTER_CTRL_K**: `(9216761442056774656 + 1) * 10` ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_SPEC_CAP_ADD128**: `238701704481065906120252753560` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_SPEC_CAP_CMP128**: `238701704481065906120252753560` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_SPEC_CAP_BRANCH**: `238701704481065906120252753560` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_SPEC_RESTORE_MOV**: `238701704481065906120252753559 * 256` operations of `old_word_ram_primitive_caps.move256` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_REPLAY_IMM**: `238701704481065906120252753559 * 1` operations of `old_word_ram_primitive_caps.load-immediate256` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_XOR8**: `61107636347152871966784704911104 * 13478` operations of `integer_caps_by_width[8].xor` (`8` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_AND8**: `61107636347152871966784704911104 * 2263` operations of `integer_caps_by_width[8].and` (`8` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_OR8**: `61107636347152871966784704911104 * 799` operations of `integer_caps_by_width[8].or` (`8` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_NOT8**: `61107636347152871966784704911104 * 1594` operations of `integer_caps_by_width[8].not` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_OR8**: `61107636347152871966784704911104 * 31` operations of `integer_caps_by_width[8].or` (`8` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_NOT8**: `61107636347152871966784704911104 * 1` operations of `integer_caps_by_width[8].not` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_NEQ8**: `61107636347152871966784704911104 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_BRANCH**: `61107636347152871966784704911104 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_SPEC_REPLAY_ADD8**: `61107636347152871966784704911104 * 1` operations of `integer_caps_by_width[8].add` (`34` gates each; `program_enforced_limit`).
- **LINE_SPEC_REPLAY_NEQ8**: `61107636347152871966784704911104 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `program_enforced_limit`).
- **LINE_SPEC_REPLAY_BRANCH**: `61107636347152871966784704911104 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_EPOCH_META_READ**: `261957 * 8` reads of aligned 256-bit words `META[8 + l]` at `addressed_memory_caps.read(width=256, address_bits=4)` (`11,520` gates each; `worst_case`).
- **LINE_EPOCH_CTRL_K**: `261957 * 8 * 16` ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_CUT_META_WRITE**: `1024 * 2` writes of aligned 256-bit words `META[l], META[8 + l]` at `addressed_memory_caps.write(width=256, address_bits=4)` (`12,318` gates each; `program_enforced_limit`).
- **LINE_CUT_CTRL_K**: `(1024 + 1) * 4096` ops at `neutral_caps.K` (`6,375` gates each; `1,290 <= 4,096` ops/cut + cap-halt prefix, `program_enforced_limit`).
- **LINE_T1_HANDLER_OR8**: `238701704481065906120252753559 * 81` operations of `integer_caps_by_width[8].or` (`8` gates each; remaining `81` bits, `program_enforced_limit`).
- **LINE_T1_HANDLER_NOT8**: `238701704481065906120252753559 * 1` operations of `integer_caps_by_width[8].not` (`0` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_NEQ8**: `238701704481065906120252753559 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_ADD128**: `238701704481065906120252753560` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_CMP128**: `238701704481065906120252753560` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_BRANCH**: `477403408962131812240505507119` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_DP_TABLE_READ**: `34909 * 32` aligned bucket word reads at `addressed_memory_caps.read(width=256, address_bits=14)` (`12,582,144` gates each; `program_enforced_limit`).
- **LINE_DP_TABLE_WRITE**: `34909 * 1` aligned table word writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `program_enforced_limit`).
- **LINE_DP_META_READ**: `34909 * 2` aligned 256-bit lane metadata reads at `addressed_memory_caps.read(width=256, address_bits=4)` (`11,520` gates each; `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `34909 * 2` aligned 256-bit lane metadata writes at `addressed_memory_caps.write(width=256, address_bits=4)` (`12,318` gates each; `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(34909 + 1) * 16384` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; complete inline old word-RAM primitive decomposition per DP exhibited in Appendix A: 8-lane scan `56` + `dp_cnt` cap check `3` + unrolled `extract_lane` `1,025` + bucket/tag `5` + scan state inits `6` + inline 32-word x 4-lane bucket scan `2,848` + match/verify cap check `5` + inline empty-slot bit-merge `12` + unrolled `scatter_lane` restart `1,286` = `5,246 <= 16,384` ops, plus cap-halt prefix, `program_enforced_limit`).
- **LINE_REC_XOR1**: `831416534472889274018445724716367872 * 13478` operations of `integer_caps_by_width[1].xor` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_AND1**: `831416534472889274018445724716367872 * 2263` operations of `integer_caps_by_width[1].and` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_OR1**: `831416534472889274018445724716367872 * 799` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_NOT1**: `831416534472889274018445724716367872 * 1594` operations of `integer_caps_by_width[1].not` (`0` gates each; `program_enforced_limit`).
- **LINE_REC_DP_OR1**: `831416534472889274018445724716367872 * 112` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_DP_EQ1**: `831416534472889274018445724716367872 * 1` operations of `integer_caps_by_width[1].equal` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_EQ256**: `831416534472889274018445724716367872 * 2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit`).
- **LINE_REC_ADD128**: `831416534472889274018445724716367872 * 2` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_REC_CMP128**: `1662833068945778548036891449432735748` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_REC_BRANCH**: `3325666137891557096073782898865471492` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_REC_SETUP_K**: `256` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; exact 18-op inline primitive body in Appendix A: `2` `add-mod-2^256`, `4` `move256`, `4` `load-immediate256`, `1` `unsigned-order256`, `1` `conditional-branch256`, `3` `move256`, `1` `subtract-mod-2^256`, `1` `move256`, `1` `not-equal256` = `18 <= 256` ops, `worst_case`).
- **LINE_STARTUP_TABLE_ZERO**: `16384` aligned table zero-writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `exact`).
- **LINE_STARTUP_META_WRITE**: `16` initial aligned 256-bit lane metadata writes (`META[0..15]`) at `addressed_memory_caps.write(width=256, address_bits=4)` (`12,318` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `131072` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; `S_0`/6 counters/`zero_planes` `263` + table-zero loop `49154` + 8 lane seeds/scatters/loop `10306` + output `M(a), M(b)` 64-byte word-register packing `4` = `59727 <= 131,072` ops, `worst_case`).
- **LINE_FINAL_MSG_EQ256**: `2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; comparing both 256-bit words of 64-byte `M(a)` and `M(b)`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_MSG_COMB_K**: `8` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; `1` `and256` + `1` `xor256` computing `msg_distinct` = `2 <= 8` ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_BLOCK_PACK_K**: `128` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; per verified 64-byte message: `8` `load-immediate256` IV + `4` `load-immediate256` counter/len/flags + `32` `fixed-shift256`/`and256` unpacking 16 32-bit block words + `12` `fixed-shift256`/`or256` packing 8 digest words = `56` ops/hash; total `2 * 56 = 112 <= 128` ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_DIGEST_EQ256**: `1` operation of `old_word_ram_primitive_caps.equal256` (`511` gates; final 256-bit digest equality check, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_VERIFY_BRANCH**: `2` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; branches on `msg_distinct` and digest equality, `program_enforced_limit` via `C_verify = 1`).
- **LINE_TARGET_VERIFY_H2**: `2` literal 3-round BLAKE3 compressions (`target_compressions`, priced at `N = 24,004` gates each: `BLAKE3_r3(M(a))` and `BLAKE3_r3(M(b))`, `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`P_F >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** Under fresh uniform random 256-bit base seed `S_0`, `f(x) = BLAKE3_r3([0xC0000001]^8 || x)` has total variation distance at most `delta_TV = 0.0005` from an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256` on the coarse walk summary (first repeat timing, non-seed cross-trail repeat, post-repeat DP tail distance, other-lane tail repeats, trail lengths, speculative-batch/Tier-1/DP counts, colliding bucket load, and 47-bit false tag matches).
- **Cryptanalytic Context & Independence:** 3-round unkeyed BLAKE3 (`2.5` active ARX rounds after fixed Round-0 column half-round `G0..G3`) achieves full 256-bit ARX diffusion with no known structural bias on counter-salted starts `S_0 + trail_id` or 113-bit zero-suffix DP predicates; `bkt` (bits `113..121`) and `tag` (bits `122..168`) are bit-disjoint from the DP predicate (bits `0..112`).
- **Evidence & Scope:** Supported empirically at reduced 10-bit output width by `experiment:blake3-r3-mdfa-spec-u4-mask10` (`256` organizer-seeded 96-step walks, plus 8-lane bit-sliced equivalence and 4-way unrolled speculative-vs-stepwise hard-cap verification). Extrapolating to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Adaptive Fresh-vs-Repeated Query Decomposition:** Under lazy sampling of ideal `F`, every unqueried state draws an independent uniform 256-bit output; repeated states occur only after a repeat event. Outside `F_tail_2nd U F_other_2rep` (`Pr <= 2.45e-4`), at most 2 non-fresh lanes exist before the colliding DP is recorded and no second repeat occurs on those tails, so every distinct fresh state is evaluated at most `3` times total (deterministically bounding total Tier-1 hits, flagged batches, and DP insertions by `<= 3 * X_fresh` and `DP_total <= DP_fresh + 2`).
- **Score sensitivity:** Multiplicative collision-hazard deficit `(1 - eps)` adds `-0.5 * log2(1 - eps)` bits: `+0.00725` (`eps = 0.01`), `+0.03700` (`eps = 0.05`), `+0.07600` (`eps = 0.10`), `+0.20752` (`eps = 0.25`).

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256`

Sampling `F` lazily in step-major order across `E = 8 * N_steps` evaluations with `M_0 = 8 * (N_steps - R_tail)`, `theta = 2^(-113)`, `R_tail = 8 * 2^113`, `L_max = 20 * 2^113`, `L_cap = L_max + 2^107`, and `BUCKETS = 512, WAYS = 128` gives:

1. First repeat (`tau <= M_0`): `Pr[tau <= M_0] >= 1 - exp(-M_0*(M_0 - 1)/2^257) >= 0.391850000000`.
2. Tail DP miss (`F_tail_dp`): `Pr[F_tail_dp] <= exp(-8) <= 3.354626279025e-4`.
3. Second repeat on colliding tail (`F_tail_2nd`): `Pr[F_tail_2nd] <= M_0 * R_tail / 2^256 <= 2.434888068545e-4`.
4. Two other-lane tail repeats (`F_other_2rep`): `Pr[F_other_2rep] <= ((7 * R_tail * E) / 2^256)^2 / 2 <= 1.458221268734e-6`.
5. Trail cut (`F_cut`): `Pr[F_cut] <= C_trails * exp(-20) <= 7.407992234406e-5`.
6. Same-trail repeat (`F_same`): `Pr[F_same] <= M_0 * L_cap / 2^256 <= 6.091975812120e-4`.
7. Seed hit (`F_seed`): `Pr[F_seed] <= M_0 * C_trails / 2^256 <= 1.053391139507e-34`.
8. DP cap overflow (`F_dp_ovf`): `Pr[Binomial(E, theta) >= C_dp - 2] <= 4.462029908923e-31`.
9. Tier-1 & speculative-batch cap overflow (`F_tier1_ovf`, `F_spec_ovf`): `Pr[Binomial(E, 2^-32) >= C_tier1_fresh] <= 1.000000000000e-60` (outside `F_tail_2nd U F_other_2rep`, every fresh state is evaluated `<= 3` times so both total Tier-1 hits and flagged batches are `<= 3 * X_fresh <= C_spec = C_tier1`).
10. Bucket overflow (`F_bkt_ovf`): `Pr[Binomial(C_dp, 1/512) >= WAYS - 2 = 126] <= 3.053214894880e-9`.
11. False 47-bit tag match (`F_false_tag`): `Pr[F_false_tag] <= C_dp * WAYS * 2^-47 <= 3.174955054419e-8`.
- Total failure upper bound (incl. `delta_TV = 0.0005`): `p_err_ub <= 0.001763721962`.
- **Certified collision success probability:** `P_F >= 0.391850000000 - 0.001763721962 = 0.390086278038 > 0.39`.

## Appendix A. Complete Exhibited Primitive-Op Algorithm Listing and Hard-Cap Enforcement

Every operation below uses exclusively listed `old_word_ram_primitive_caps`, width-specific `integer_caps_by_width` (widths 1, 8, 64, 128), or `addressed_memory_caps` (`META` at `width=256, address_bits=4`, 16 aligned 256-bit words; `DP_TABLE` at `width=256, address_bits=14`). Every program-enforced limit is checked BEFORE executing the guarded body.

```text
proc zero_planes(): R_out_0 <- load-immediate256(0); ...; R_out_255 <- load-immediate256(0)
proc save_planes(): S_save_0 <- move256(R_out_0); ...; S_save_255 <- move256(R_out_255)
proc restore_planes(): R_out_0 <- move256(S_save_0); ...; R_out_255 <- move256(S_save_255)
proc scatter_lane(l, x_val):                     # 2 + 256*5 = 1,282 ops (all old word-RAM)
  lane_bit <- variable-logical-shift256(1, l); clear_mask <- not256(lane_bit)
  # Unrolled b = 0..255: t0 <- fixed-shift256(x_val, -b); t1 <- and256(t0, 1); t2 <- variable-logical-shift256(t1, l); t3 <- and256(R_out_b, clear_mask); R_out_b <- or256(t3, t2)
proc extract_lane(l) -> y_val:                   # 1 + 256*4 = 1,025 ops (all old word-RAM)
  y_val <- load-immediate256(0)
  # Unrolled b = 0..255: t0 <- variable-logical-shift256(R_out_b, -l); t1 <- and256(t0, 1); t2 <- fixed-shift256(t1, +b); y_val <- or256(y_val, t2)

proc main():
  S_0 <- independent-uniform-random256(); zero_planes()
  for idx = 0 .. 16383: DP_TABLE[idx] <- write(0)
  for l = 0 .. 7: x_l <- add-mod-2^256(S_0, l); scatter_lane(l, x_l); META[l] <- write(l); META[8 + l] <- write(0)
  next_trail_id <- 8; spec_cnt <- 0; tier1_cnt <- 0; dp_cnt <- 0; cut_cnt <- 0; verify_cnt <- 0
  for outer = 0 .. N_outer - 1:
    for j = 0 .. 2^54 - 1:
      save_planes(); t1_acc <- load-immediate256(0); b <- load-immediate256(0)
      do:
        # 4 explicit back-to-back unrolled straight-line copies of exec_step_dag_8lanes() + Tier-1 accumulation (u = 0, 1, 2, 3):
        exec_step_dag_8lanes_copy_0(); t1_or <- OR_tree_32(R_out_0 .. R_out_31); t1_hit <- not[8](t1_or); t1_acc <- or[8](t1_acc, t1_hit)
        exec_step_dag_8lanes_copy_1(); t1_or <- OR_tree_32(R_out_0 .. R_out_31); t1_hit <- not[8](t1_or); t1_acc <- or[8](t1_acc, t1_hit)
        exec_step_dag_8lanes_copy_2(); t1_or <- OR_tree_32(R_out_0 .. R_out_31); t1_hit <- not[8](t1_or); t1_acc <- or[8](t1_acc, t1_hit)
        exec_step_dag_8lanes_copy_3(); t1_or <- OR_tree_32(R_out_0 .. R_out_31); t1_hit <- not[8](t1_or); t1_acc <- or[8](t1_acc, t1_hit)
        b <- add[8](b, 4)
      while not_equal[8](b, 0)
      if not_equal[8](t1_acc, 0):
        spec_cnt <- add[128](spec_cnt, 1); if unsigned_compare[128](C_spec, spec_cnt): HALT
        restore_planes(); rb <- load-immediate256(0)
        do:
          exec_step_dag_8lanes_replay()
          t1_or <- OR_tree_32(R_out_0 .. R_out_31); t1_hit <- not[8](t1_or)
          if not_equal[8](t1_hit, 0):
            tier1_cnt <- add[128](tier1_cnt, 1); if unsigned_compare[128](C_tier1, tier1_cnt): HALT
            dp_or <- OR_tree_81(t1_or, R_out_32 .. R_out_112); dp_hit <- not[8](dp_or)
            if not_equal[8](dp_hit, 0):
              for l = 0 .. 7:
                if ((dp_hit >> l) & 1) != 0:
                  dp_cnt <- add-mod-2^256(dp_cnt, 1); if unsigned-order256(C_dp, dp_cnt): HALT
                  y <- extract_lane(l); cur_id <- read_META(l)
                  bkt <- and256(fixed-shift256(y, -113), 0x1FF); tag <- and256(fixed-shift256(y, -122), (1<<47)-1)
                  found_match <- load-immediate256(0); slot_id <- load-immediate256(0)
                  found_empty <- load-immediate256(0); w_empty <- load-immediate256(0); W_empty_val <- load-immediate256(0); sh_empty <- load-immediate256(0)
                  for w = 0 .. 31:
                    addr <- or256(fixed-shift256(bkt, +5), w); W_cur <- read_DP_TABLE(addr)
                    # Unrolled 4 fixed 64-bit lanes s in {0,1,2,3}, sh = 64*s:
                    slot <- and256(fixed-shift256(W_cur, -sh), 0xFFFFFFFFFFFFFFFF); occ <- fixed-shift256(slot, -63)
                    sid <- and256(fixed-shift256(slot, -47), 0xFFFF); stag <- and256(slot, (1<<47)-1)
                    need_ep <- and256(equal256(occ, 0), equal256(found_empty, 0))
                    if conditional-branch256(need_ep): found_empty <- load-immediate256(1); w_empty <- move256(w); W_empty_val <- move256(W_cur); sh_empty <- load-immediate256(sh)
                    hit <- and256(occ, and256(equal256(stag, tag), not-equal256(sid, cur_id)))
                    if conditional-branch256(hit): found_match <- load-immediate256(1); slot_id <- move256(sid)
                  if conditional-branch256(found_match):
                    verify_cnt <- add-mod-2^256(verify_cnt, 1); if unsigned-order256(C_verify, verify_cnt): HALT
                    recovery_replay_and_verify(slot_id, cur_id)
                  if conditional-branch256(found_empty):
                    new_slot <- or256(or256(fixed-shift256(1, +63), fixed-shift256(cur_id, +47)), tag)
                    clr_mask <- not256(variable-logical-shift256(0xFFFFFFFFFFFFFFFF, sh_empty))
                    ins_val <- variable-logical-shift256(new_slot, sh_empty)
                    write_DP_TABLE(or256(fixed-shift256(bkt, +5), w_empty), or256(and256(W_empty_val, clr_mask), ins_val))
                  if unsigned-order256(next_trail_id, C_trails) == 0: HALT
                  x_new <- add-mod-2^256(S_0, next_trail_id); scatter_lane(l, x_new)
                  write_META(l, next_trail_id); write_META(8 + l, outer); next_trail_id <- add-mod-2^256(next_trail_id, 1)
          rb <- add[8](rb, 1)
        while not_equal[8](rb, 0)
    if ((outer + 1) & (2^45 - 1)) == 0:
      for l = 0 .. 7:
        st_ep <- read_META(8 + l)
        if unsigned-order256(E_max_epochs - 1, subtract-mod-2^256(outer + 1, st_ep)):
          cut_cnt <- add-mod-2^256(cut_cnt, 1); if unsigned-order256(C_cuts, cut_cnt): HALT
          if unsigned-order256(next_trail_id, C_trails) == 0: HALT
          x_new <- add-mod-2^256(S_0, next_trail_id); scatter_lane(l, x_new)
          write_META(l, next_trail_id); write_META(8 + l, outer + 1); next_trail_id <- add-mod-2^256(next_trail_id, 1)
  HALT

proc recovery_replay_and_verify(id_1, id_2):
  a <- add-mod-2^256(S_0, id_1); b <- add-mod-2^256(S_0, id_2); a_0 <- move256(a); b_0 <- move256(b)
  len_1 <- load-immediate256(0); len_2 <- load-immediate256(0)
  while unsigned_compare[128](len_1, L_cap): a <- step_1lane_dag(a); len_1 <- add[128](len_1, 1); if is_dp_1lane(a): break
  while unsigned_compare[128](len_2, L_cap): b <- step_1lane_dag(b); len_2 <- add[128](len_2, 1); if is_dp_1lane(b): break
  a <- move256(a_0); b <- move256(b_0)
  if conditional-branch256(unsigned-order256(len_1, len_2)):
    tmp <- move256(a); a <- move256(b); b <- move256(tmp); diff <- subtract-mod-2^256(len_2, len_1); lim <- move256(len_1)
  else:
    diff <- subtract-mod-2^256(len_1, len_2); lim <- move256(len_2)
  step_i <- load-immediate256(0); step_j <- load-immediate256(0)
  while unsigned_compare[128](step_i, diff): a <- step_1lane_dag(a); step_i <- add[128](step_i, 1)
  while unsigned_compare[128](step_j, lim):
    na <- step_1lane_dag(a); nb <- step_1lane_dag(b); step_j <- add[128](step_j, 1)
    if equal256(na, nb):
      if not-equal256(a, b): goto FINAL_VERIFY
      return
    a <- move256(na); b <- move256(nb)
  return
FINAL_VERIFY:
  # 1. Materialize 64-byte messages M(a) = [0xC0000001]^8 || a and M(b) = [0xC0000001]^8 || b into 2 fixed 256-bit output registers each (4 ops in startup_and_output_K):
  Ma_0 <- load-immediate256(0xC0000001C0000001C0000001C0000001C0000001C0000001C0000001C0000001); Ma_1 <- move256(a)
  Mb_0 <- load-immediate256(0xC0000001C0000001C0000001C0000001C0000001C0000001C0000001C0000001); Mb_1 <- move256(b)
  # 2. Verify M(a) != M(b) (2 equal256 in final_msg_eq256 + 2 ops <= 8 in final_msg_comb_K + 1 branch in final_verify_branch):
  eq0 <- equal256(Ma_0, Mb_0); eq1 <- equal256(Ma_1, Mb_1)
  all_eq <- and256(eq0, eq1); msg_distinct <- xor256(all_eq, 1)
  if conditional-branch256(all_eq): HALT
  # 3. Complete single-block 3-round BLAKE3 verification on M(a) and M(b) (112 <= 128 ops in final_block_pack_K + 2 literal BLAKE3 compressions in target_compressions):
  #    Per message m in {M(a), M(b)} (56 old word-RAM ops/hash): load 8 IV words (8 load-immediate256) + 4 counter/len/flags words (4 load-immediate256),
  #    unpack 16 32-bit block words from (m_0, m_1) (16 fixed-shift256 + 16 and256 = 32 ops), apply literal 3-round BLAKE3 compression (1 target_compression),
  #    pack 8 32-bit output words into 256-bit digest register D_m (6 fixed-shift256 + 6 or256 = 12 ops).
  # 4. Compare 256-bit digests and expose verified collision pair on designated output registers (final_digest_eq256 + final_verify_branch):
  dig_eq <- equal256(D_a, D_b); if conditional-branch256(dig_eq): out_valid <- move256(dig_eq); HALT  # Output-wire convention: fixed output registers (out_valid, Ma_0, Ma_1, Mb_0, Mb_1) are already materialized in RAM/registers (charged in startup_and_output_K) and read directly as the circuit's designated output wires upon HALT (0 extra gates; move256 has cap 0).
```

## Appendix B. Explicit Closed-Form `B_2` Equations for `MDFA`, `MDFA_c0`, `MDFA_c1`, `PFA`, and Token Half-Adders

Every multi-operand 32-bit addition in `OptDag.plus_opt` represents carry pairs at bit column `i` in token-pair form `(x, xy)` with `xy = x ^ y` (forming a pair from two singles costs `1` `XOR`; unary `NOT` has cap `0` in `integer_caps_by_width`):

1. **8-Gate Modified Double Full Adder (`MDFA`, `6 XOR + 1 OR + 1 AND`):** Given ordinary bit `z` and two token pairs `(x1, xy1 = x1 ^ y1)` and `(x2, xy2 = x2 ^ y2)` at column `i`, computes `(s0, a1, ab1)` satisfying `s0 + 2 * (a1 + (a1 ^ ab1)) = z + x1 + y1 + x2 + y2` for all `32` input assignments:
   - `g1 = x1 ^ z`, `g2 = xy1 | g1`, `g3 = xy1 ^ z`, `a1 = g2 ^ g3` (`= Maj(x1, y1, z)`),
   - `g5 = x2 ^ g3`, `s0 = g3 ^ xy2` (`= z ^ x1 ^ y1 ^ x2 ^ y2`), `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7` (`= a1 ^ b1`).
   Emits `s0` at column `i` and carry token pair `(a1, ab1)` at column `i + 1`.
2. **6-Gate Constant-0 Variant (`MDFA_c0`, `z = 0`, `4 XOR + 1 OR + 1 AND`):** `g2 = xy1 | x1`, `a1 = g2 ^ xy1`, `g5 = x2 ^ xy1`, `s0 = xy1 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
3. **6-Gate Constant-1 Variant (`MDFA_c1`, `z = 1`, `4 XOR + 1 OR + 1 AND`):** `g2 = xy1 | (~x1)`, `g3 = ~xy1`, `a1 = g2 ^ g3`, `g5 = x2 ^ g3`, `s0 = g3 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
4. **4-Gate Stockmeyer Partial Full Adder (`PFA`, `2 XOR + 2 AND`):** Given single `z` and token pair `(x2, x23 = x2 ^ x3)`, computes `s0 = z ^ x23` and `c_out = (x2 & (~x23)) ^ (z & x23)` (`s0 + 2 * c_out = z + x2 + x3`).
5. **1-Gate Token Half-Adders (`P_HA`, `P_HA_c1`):** Given token pair `(x, xy = x ^ y)`: for `c = 0`, `s0 = xy`, `c_out = x & (~xy)` (`1 AND`); for `c = 1`, `s0 = ~xy`, `c_out = x | xy` (`1 OR`).
