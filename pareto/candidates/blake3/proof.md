# 6-Round BLAKE3 Ordinary Collision under `collision-gates-v3`: Zero-Advice `38,626`-Gate Single-Block Round-0 Column-Bypass Circuit, `L = 16` Speculative `B = 256` Batching, and `512x128` DP Table (`memory_log2_bytes = 20`)

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `blake3-r6-prefix-v1` (6-round prefix unkeyed BLAKE3, standard IV, counter `0`, `block_len = 64`, `flags = CHUNK_START | CHUNK_END | ROOT = 11`, complete 256-bit digest `v[0..7] ^ v[8..15]`, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 41,860` canonical gates/hash; numerator compression price `N = 49,252` gates/compression; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm enhanced with exact single-block Round-0 column-half-round constant specialization, bit-30 carry-save constant folding (`add2_k`), and `L = 16, B = 256` speculative batching (no differential or collision-finding cryptanalysis across all 7 rounds), achieving a self-contained `collision-gates-v3` bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero search preprocessing and zero nonuniform advice (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "blake3-r6-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-advice 64-byte single-block injective domain:** Fix `m[0..7] = 0x40000001` and set `m[8..15] = x` (`M(x) = [0x40000001]^8 || x`). Unconditionally injective with zero startup compression.

## 2. Exact `38,626`-Gate Straight-Line Boolean Step Circuit (`M(x) = [0x40000001]^8 || x`)

Round-0 column quarter-rounds (`G0..G3`) collapse identically to constants (`0` gates); Round-0 diagonal quarter-rounds (`G4..G7`) fold initial constant additions and XORs; Rounds `1..5` replace all 8 fixed message additions with `add2_k(a, b)` using `cin = 1` and the exact bit-30 carry identity `carry_30 = (a_30 ^ c_30) | (b_30 ^ c_30)`. The deterministic builder in `experiments/blake3_r6_spec_exp.py` (SHA-256 `6a9bca4f94ef58b8af409d014ae15ee411c0fb221f5d3bfe3e63f5d09f7076e5`) verifies 16-lane bit-sliced equivalence and yields:

- **EXACT_STEP_XOR**: `31865` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `5114` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `1647` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `3511` unary NOT operations per evaluation (cap `0`).
- **EXACT_STEP_TOTAL**: `38626` two-input Boolean gates per evaluation (`31865 + 5114 + 1647`, `-3234` gates / `-7.73%` below `D = 41,860`), with exact linear-scan peak register file `PEAK_REGS = 801` bit-planes.

At parallel bit-sliced width `L = 16`, each gate executes as a 16-bit bitwise op (`integer_caps_by_width[16]`), costing `16 * 38,626 = 618,016` gates per 16-lane step (`38,626` gates/eval). In recovery, the same fixed straight-line DAG runs at scalar width `1`.

## 3. Complete Algorithm, `L = 16` Speculative `B = 256` Batching, Hard Limits, and Data Structures

### 3.1 Exact Parameters and Hard Caps

- Parallel lanes: `L = 16`, speculative batch length: `B = 256` steps/batch.
- Distinguished-point predicate `DP(y)`: lowest `d = 113` bits of `y` are zero (`theta = 2^(-113)`).
- Tier-1 prefilter `T1(y)`: lowest `k_1 = 32` bits of `y` are zero (`2^(-32)`).
- Inner batch loop per epoch: `N_batches_inner = 2^54 = 18014398509481984` batches (`= 2^62 = 4611686018427387904` parallel steps per outer epoch; fits in `uint64`).
- Outer epoch count: `N_outer = 4617768092154129408` (`< 2^64`). Total batches: `N_batches = 83186314636434813741797068580585472`, total steps: `N_steps = 21295696546927312317900049556629880832`, total evals: `E = 340731144750836997086400792906078093312`.
- Tail reserve: `R_tail = 8 * 2^113 = 83076749736557242056487941267521536`, prefix budget `M_0 = L * (N_steps - R_tail) = 339401916755052081213496985845797748736`.
- Trail cut threshold: `L_max = 20 * 2^113 = 207691874341393105141219853168803840` (`E_max_epochs = 45035996273704960`), cut checks every `2^45` outer epochs (`N_cut_epochs = 131245`), hard max length `L_cap = L_max + 2^107 = 207854133618222318504611431179091968`.
- Hard caps: `C_spec = 239187945011950457984464802661`, `C_tier1 = 239187945011950457984464802661`, `C_dp = 34979`, `C_cuts = 1024`, `C_trails = 36019` (`< 65,536`), `C_verify = 1`.
- Unified `META[0..31]` (`address_bits = 5, width = 64, 256 B`); `512x128` DP table (`address_bits = 14, width = 256, 524,288 B`).

### 3.2 Exact Speculative Batching Equivalence and Hard Halts

Each 256-step batch snapshots `S_save_0..255 <- R_out_0..255` (`256` `move256`, cap `0`), runs 256 16-lane steps with an 8-bit wrapping counter while accumulating `t1_acc |= t1_hit` (`31 + 1 = 32` `or[16]`), and only replays from `S_save` when `t1_acc != 0` (hard-capped at `C_spec = 3 * C_tier1_fresh`). Outside `F_tail_2nd U F_other_2rep`, at most 2 non-fresh lanes exist and no second repeat occurs before the colliding DP is recorded, so every distinct fresh state is evaluated at most 3 times total; hence total Tier-1 hits and total flagged batches are both unconditionally bounded by `3 * X_fresh <= C_spec = C_tier1`. Because `DP(y) => T1(y)`, execution is bit-for-bit identical to stepwise execution on every non-halting path (verified by `verify_control_flow_and_caps()`).

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

- DP table (`512x128`): `524288` B; step circuit: `154504` B; NOT encoding: `14044` B; 16-bit planes (`801 * 2`): `1602` B; snapshot `S_save` (`256 * 2`): `512` B; `META[0..31]`: `256` B; unrolled routines: `16384` B; control/scalar/outputs: `16384` B.
- **Total peak memory:** `727974` B `<= 1,048,576` B (`320602` B spare headroom; `memory_log2_bytes = 20`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`.

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

- **LINE_STEP_XOR16**: `21295696546927312317900049556629880832 * 31865` operations of `integer_caps_by_width[16].xor` (`16` gates each; `worst_case`).
- **LINE_STEP_AND16**: `21295696546927312317900049556629880832 * 5114` operations of `integer_caps_by_width[16].and` (`16` gates each; `worst_case`).
- **LINE_STEP_OR16**: `21295696546927312317900049556629880832 * 1647` operations of `integer_caps_by_width[16].or` (`16` gates each; `worst_case`).
- **LINE_STEP_NOT16**: `21295696546927312317900049556629880832 * 3511` operations of `integer_caps_by_width[16].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_OR16**: `21295696546927312317900049556629880832 * 32` operations of `integer_caps_by_width[16].or` (`16` gates each; 31 ORs for 32-bit Tier-1 tree + 1 accumulator OR, `worst_case`).
- **LINE_TIER1_NOT16**: `21295696546927312317900049556629880832 * 1` operations of `integer_caps_by_width[16].not` (`0` gates each; `worst_case`).
- **LINE_SPEC_LOOP_ADD8**: `21295696546927312317900049556629880832 * 1` operations of `integer_caps_by_width[8].add` (`34` gates each; `worst_case`).
- **LINE_SPEC_LOOP_NEQ8**: `21295696546927312317900049556629880832 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `worst_case`).
- **LINE_SPEC_LOOP_BRANCH**: `21295696546927312317900049556629880832 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
- **LINE_BATCH_SAVE_MOV**: `83186314636434813741797068580585472 * 256` operations of `old_word_ram_primitive_caps.move256` (`0` gates each; `worst_case`).
- **LINE_BATCH_INIT_IMM**: `83186314636434813741797068580585472 * 2` operations of `old_word_ram_primitive_caps.load-immediate256` (`0` gates each; `worst_case`).
- **LINE_BATCH_T1_NEQ16**: `83186314636434813741797068580585472 * 1` operations of `integer_caps_by_width[16].not_equal` (`31` gates each; `worst_case`).
- **LINE_BATCH_T1_BRANCH**: `83186314636434813741797068580585472 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
- **LINE_INNER_ADD64**: `83186314636434813741797068580585472 * 1` operations of `integer_caps_by_width[64].add` (`314` gates each; `worst_case`).
- **LINE_INNER_CMP64**: `83186314636434813741797068580585472 * 1` operations of `integer_caps_by_width[64].unsigned_compare` (`253` gates each; `worst_case`).
- **LINE_INNER_BRANCH**: `83186314636434813741797068580585472 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
- **LINE_OUTER_CTRL_K**: `(4617768092154129408 + 1) * 10` ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_SPEC_CAP_ADD128**: `239187945011950457984464802662` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_SPEC_CAP_CMP128**: `239187945011950457984464802662` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_SPEC_CAP_BRANCH**: `239187945011950457984464802662` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_SPEC_RESTORE_MOV**: `239187945011950457984464802661 * 256` operations of `old_word_ram_primitive_caps.move256` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_REPLAY_IMM**: `239187945011950457984464802661 * 1` operations of `old_word_ram_primitive_caps.load-immediate256` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_XOR16**: `61232113923059317244022989481216 * 31865` operations of `integer_caps_by_width[16].xor` (`16` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_AND16**: `61232113923059317244022989481216 * 5114` operations of `integer_caps_by_width[16].and` (`16` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_OR16**: `61232113923059317244022989481216 * 1647` operations of `integer_caps_by_width[16].or` (`16` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_NOT16**: `61232113923059317244022989481216 * 3511` operations of `integer_caps_by_width[16].not` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_OR16**: `61232113923059317244022989481216 * 31` operations of `integer_caps_by_width[16].or` (`16` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_NOT16**: `61232113923059317244022989481216 * 1` operations of `integer_caps_by_width[16].not` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_NEQ16**: `61232113923059317244022989481216 * 1` operations of `integer_caps_by_width[16].not_equal` (`31` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_BRANCH**: `61232113923059317244022989481216 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_SPEC_REPLAY_ADD8**: `61232113923059317244022989481216 * 1` operations of `integer_caps_by_width[8].add` (`34` gates each; `program_enforced_limit`).
- **LINE_SPEC_REPLAY_NEQ8**: `61232113923059317244022989481216 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `program_enforced_limit`).
- **LINE_SPEC_REPLAY_BRANCH**: `61232113923059317244022989481216 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_EPOCH_META_READ**: `131245 * 16` reads of `META[16 + l]` at `addressed_memory_caps.read(width=64, address_bits=5)` (`6,016` gates each; `worst_case`).
- **LINE_EPOCH_CTRL_K**: `131245 * 16 * 16` ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_CUT_META_WRITE**: `1024 * 2` writes at `addressed_memory_caps.write(width=64, address_bits=5)` (`6,174` gates each; `program_enforced_limit`).
- **LINE_CUT_CTRL_K**: `(1024 + 1) * 4096` ops at `neutral_caps.K` (`6,375` gates each; `1,290 <= 4,096` ops/cut + cap-halt prefix, `program_enforced_limit`).
- **LINE_T1_HANDLER_OR16**: `239187945011950457984464802661 * 81` operations of `integer_caps_by_width[16].or` (`16` gates each; remaining `81` bits, `program_enforced_limit`).
- **LINE_T1_HANDLER_NOT16**: `239187945011950457984464802661 * 1` operations of `integer_caps_by_width[16].not` (`0` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_NEQ16**: `239187945011950457984464802661 * 1` operations of `integer_caps_by_width[16].not_equal` (`31` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_ADD128**: `239187945011950457984464802662` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_CMP128**: `239187945011950457984464802662` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_BRANCH**: `478375890023900915968929605323` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_DP_TABLE_READ**: `34979 * 32` aligned bucket word reads at `addressed_memory_caps.read(width=256, address_bits=14)` (`12,582,144` gates each; `program_enforced_limit`).
- **LINE_DP_TABLE_WRITE**: `34979 * 1` aligned table word writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `program_enforced_limit`).
- **LINE_DP_META_READ**: `34979 * 2` lane metadata reads at `addressed_memory_caps.read(width=64, address_bits=5)` (`6,016` gates each; `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `34979 * 2` lane metadata writes at `addressed_memory_caps.write(width=64, address_bits=5)` (`6,174` gates each; `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(34979 + 1) * 16384` ops at `neutral_caps.K` (`6,375` gates each; exact inline Appendix A decomposition `5,302 <= 16,384` ops/DP + cap-halt prefix, `program_enforced_limit`).
- **LINE_REC_XOR1**: `831416534472889274018445724716367872 * 31865` operations of `integer_caps_by_width[1].xor` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_AND1**: `831416534472889274018445724716367872 * 5114` operations of `integer_caps_by_width[1].and` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_OR1**: `831416534472889274018445724716367872 * 1647` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_NOT1**: `831416534472889274018445724716367872 * 3511` operations of `integer_caps_by_width[1].not` (`0` gates each; `program_enforced_limit`).
- **LINE_REC_DP_OR1**: `831416534472889274018445724716367872 * 112` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_DP_EQ1**: `831416534472889274018445724716367872 * 1` operations of `integer_caps_by_width[1].equal` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_EQ256**: `831416534472889274018445724716367872 * 2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit`).
- **LINE_REC_ADD128**: `831416534472889274018445724716367872 * 2` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_REC_CMP128**: `1662833068945778548036891449432735748` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_REC_BRANCH**: `3325666137891557096073782898865471492` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_REC_SETUP_K**: `256` ops at `neutral_caps.K` (`6,375` gates each; exact 18-op inline primitive body in Appendix A, `worst_case`).
- **LINE_STARTUP_TABLE_ZERO**: `16384` aligned table zero-writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `exact`).
- **LINE_STARTUP_META_WRITE**: `32` initial lane metadata writes at `addressed_memory_caps.write(width=64, address_bits=5)` (`6,174` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `131072` ops at `neutral_caps.K` (`6,375` gates each; `263 + 49154 + 32 + 20512 + 66 + 4 = 70031 <= 131,072` ops, `worst_case`).
- **LINE_FINAL_MSG_EQ256**: `2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; comparing both 256-bit words of 64-byte `M(a)` and `M(b)`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_MSG_COMB_K**: `8` ops at `neutral_caps.K` (`6,375` gates each; combining 2 equality flags into `msg_distinct`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_BLOCK_PACK_K**: `128` ops at `neutral_caps.K` (`6,375` gates each; IV/counter/`block_len=64`/`flags=11` setup, 64-byte unpacking, and digest packing for both verified hashes = `112 <= 128` ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_DIGEST_EQ256**: `1` operation of `old_word_ram_primitive_caps.equal256` (`511` gates; final 256-bit digest equality check, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_VERIFY_BRANCH**: `2` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; branches on `msg_distinct` and digest equality, `program_enforced_limit` via `C_verify = 1`).
- **LINE_TARGET_VERIFY_H2**: `2` literal 6-round BLAKE3 compressions (`target_compressions`, priced at `N = 49,252` gates each: `BLAKE3_6(M(a))` and `BLAKE3_6(M(b))`, `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`P_F >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** Under fresh uniform random 256-bit base seed `S_0`, `f(x) = BLAKE3_6([0x40000001]^8 || x)` has total variation distance at most `delta_TV = 0.0005` from an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256` on the coarse walk summary.
- **Evidence & Scope:** Supported empirically at reduced 10-bit output width by `experiment:blake3-r6-spec-dag-and-mask10` (`256` organizer-seeded 96-step walks). Extrapolating to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Score sensitivity:** Multiplicative collision-hazard deficit `(1 - eps)` adds `-0.5 * log2(1 - eps)` bits: `+0.00725` (`eps = 0.01`), `+0.03700` (`eps = 0.05`), `+0.07600` (`eps = 0.10`), `+0.20752` (`eps = 0.25`).

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256`

Sampling `F` lazily in step-major order across `E = 16 * N_steps` evaluations with `M_0 = 16 * (N_steps - R_tail)`, `theta = 2^(-113)`, `R_tail = 8 * 2^113`, `L_max = 20 * 2^113`, `L_cap = L_max + 2^107`, and `BUCKETS = 512, WAYS = 128` gives:

1. First repeat (`tau <= M_0`): `Pr[tau <= M_0] >= 1 - exp(-M_0*(M_0 - 1)/2^257) >= 0.391900000000`.
2. Tail DP miss (`F_tail_dp`): `Pr[F_tail_dp] <= exp(-8) <= 3.354626279025e-4`.
3. Second repeat on colliding tail (`F_tail_2nd`): `Pr[F_tail_2nd] <= M_0 * R_tail / 2^256 <= 2.435089329857e-4`.
4. Two other-lane tail repeats (`F_other_2rep`): `Pr[F_other_2rep] <= ((15 * R_tail * E) / 2^256)^2 / 2 <= 6.723221216508e-6`. Outside `F_tail_2nd U F_other_2rep`, every distinct fresh state is evaluated at most 3 times total.
5. Trail cut (`F_cut`): `Pr[F_cut] <= C_trails * exp(-20) <= 7.424069232661e-5`.
6. Same-trail repeat (`F_same`): `Pr[F_same] <= M_0 * L_cap / 2^256 <= 6.092479358491e-4`.
7. Seed hit (`F_seed`): `Pr[F_seed] <= M_0 * C_trails / 2^256 <= 1.055764493077e-34`.
8. DP cap overflow (`F_dp_ovf`): `Pr[Binomial(E, theta) >= C_dp - 2] <= 4.153622632766e-31`.
9. Tier-1 & speculative-batch cap overflow (`F_tier1_ovf`, `F_spec_ovf`): `Pr[Binomial(E, 2^-32) >= C_tier1_fresh] <= 1.000000000000e-60`. Outside `F_tail_2nd U F_other_2rep`, both total Tier-1 hits and total flagged batches are deterministically `<= 3 * X_fresh <= C_spec = C_tier1`.
10. Bucket overflow (`F_bkt_ovf`): `Pr[Binomial(C_dp, 1/512) >= WAYS - 2 = 126] <= 3.428773934406e-9`.
11. False 47-bit tag match (`F_false_tag`): `Pr[F_false_tag] <= C_dp * WAYS * 2^-47 <= 3.181321517332e-8`.
- Total failure upper bound (incl. `delta_TV = 0.0005`): `p_err_ub <= 0.001769218652`.
- **Certified collision success probability:** `P_F >= 0.391900000000 - 0.001769218652 = 0.390130781348 > 0.39`.

## Appendix A. Complete Exhibited Primitive-Op Algorithm Listing and Hard-Cap Enforcement

Every operation below uses exclusively listed `old_word_ram_primitive_caps`, width-specific `integer_caps_by_width` (widths 1, 8, 16, 64, 128), or `addressed_memory_caps` (`META` at `width=64, address_bits=5`; `DP_TABLE` at `width=256, address_bits=14`). Every program-enforced limit is checked BEFORE executing the guarded body.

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
  for l = 0 .. 15: x_l <- add-mod-2^256(S_0, l); scatter_lane(l, x_l); META[l] <- write(l); META[16 + l] <- write(0)
  next_trail_id <- 16; spec_cnt <- 0; tier1_cnt <- 0; dp_cnt <- 0; cut_cnt <- 0; verify_cnt <- 0
  for outer = 0 .. N_outer - 1:
    for j = 0 .. 2^54 - 1:
      save_planes(); t1_acc <- load-immediate256(0); b <- load-immediate256(0)
      do:
        exec_step_dag_16lanes()
        t1_or <- OR_tree_32(R_out_0 .. R_out_31); t1_hit <- not[16](t1_or); t1_acc <- or[16](t1_acc, t1_hit)
        b <- add[8](b, 1)
      while not_equal[8](b, 0)
      if not_equal[16](t1_acc, 0):
        spec_cnt <- add[128](spec_cnt, 1); if unsigned_compare[128](C_spec, spec_cnt): HALT
        restore_planes(); rb <- load-immediate256(0)
        do:
          exec_step_dag_16lanes()
          t1_or <- OR_tree_32(R_out_0 .. R_out_31); t1_hit <- not[16](t1_or)
          if not_equal[16](t1_hit, 0):
            tier1_cnt <- add[128](tier1_cnt, 1); if unsigned_compare[128](C_tier1, tier1_cnt): HALT
            dp_or <- OR_tree_81(t1_or, R_out_32 .. R_out_112); dp_hit <- not[16](dp_or)
            if not_equal[16](dp_hit, 0):
              for l = 0 .. 15:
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
                  write_META(l, next_trail_id); write_META(16 + l, outer); next_trail_id <- add-mod-2^256(next_trail_id, 1)
          rb <- add[8](rb, 1)
        while not_equal[8](rb, 0)
    if ((outer + 1) & (2^45 - 1)) == 0:
      for l = 0 .. 15:
        st_ep <- read_META(16 + l)
        if unsigned-order256(E_max_epochs - 1, subtract-mod-2^256(outer + 1, st_ep)):
          cut_cnt <- add-mod-2^256(cut_cnt, 1); if unsigned-order256(C_cuts, cut_cnt): HALT
          if unsigned-order256(next_trail_id, C_trails) == 0: HALT
          x_new <- add-mod-2^256(S_0, next_trail_id); scatter_lane(l, x_new)
          write_META(l, next_trail_id); write_META(16 + l, outer + 1); next_trail_id <- add-mod-2^256(next_trail_id, 1)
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
  # Materialize M(a), M(b) (startup_and_output_K), check M(a) != M(b) (final_msg_eq256, final_msg_comb_K, final_verify_branch)
  # Unpack & IV/flags (final_block_pack_K) + 2 literal BLAKE3 compressions (target_compressions: H=2) + check digests (final_digest_eq256, final_verify_branch); output (M(a), M(b)); HALT
```
