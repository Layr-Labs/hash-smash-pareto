# Full 24-Round SHA3-256 Ordinary Collision under `collision-gates-v3`: Fixed-Zero-First-Block `CL5-Z8` (`138,602` Gates/Step), `L = 8` Speculative `B = 256` Batching, and `256x128` DP Table (`memory_log2_bytes = 20`)

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `sha3-256-r24-prefix-v1` (full 24-round FIPS 202 SHA3-256 from all-zero state, rate `136` bytes, `0x06` suffix and `pad10*1`, complete 256-bit squeeze, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 146,880` canonical gates per complete 32-byte 24-round SHA3-256 hash; numerator permutation price `N = 153,600` per arbitrary 24-round Keccak-f[1600] permutation; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm enhanced with a deterministic 2-round algebraic linearization (`CL5-Z8`) of the second-block absorption and `L = 8, B = 256` speculative batching (no collision-finding cryptanalysis across all 24 rounds), achieving a self-contained `collision-gates-v3` bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero search preprocessing and zero nonuniform advice (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "sha3-256-r24-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-search 271-byte two-block `CL5-Z8` injective domain (`0^136 || M_2(x)`):** Fix Block 1 to `M_1 = 0^136` and evaluate `S_1 = Keccak_24(0^200)` once at startup (`target_compressions`, `H = 5`). Map `x = (v_0, v_1, v_2, w_3) in ({0,1}^64)^4` linearly in closed form to `B_0(x)` whose inverse `(pi o rho o theta_0)^(-1)(B_0(x)) ^ S_1` preserves all 8 capacity lanes `S_1[17..24]` and sets byte 135 of Block 2 to `0x86`, yielding valid 271-byte message `M(x) = 0^136 || M_2(x)` with unconditional strict injectivity (`decode_x_from_msg271(M(x)) == x`).

## 2. Exact `138,602`-Gate Straight-Line Boolean Step Circuit (`CL5-Z8` for `r = 24`)

From `S_1 = Keccak_24(0^200)`, define `Z_act = {58,59,60,61,62,63,0,1}` and `Z_frz = {2..57}`: initialize `D_0[x] = ~S_1[20 + x]`, adjust `D_0[1..4]` landing exclusively in `Z_act` to force byte 135 (`0x86`) and 22 frozen capacity bits to `0`, ensure even parity via `D_0[0][40]`, embed `v_0..v_2` into `B_0[2, 0..2]` and `w_3` into `Z_act` + `v_3[6..13]`, impose all-ones Round-1 parity targets `C_1[2] = 2^64 - 1` and `C_1[0][Z_frz] = 1` solving `v_3` on `Z_frz` in 56 XOR gates (0 ANDs), collapse Round-0 `chi_0` to 96 ANDs and Round-1 `theta_1`/`chi_1` on `Z_frz`, and keep only the 4-lane squeeze cone on Round 23. The deterministic builder in `experiments/sha3_r24_spec_exp.py` (SHA-256 `d5e1c076c33accec06ce5f4e0894e592f0f36740d42da3763379090650c51c8d`) uses exact FIPS 202 `ROUND_CONSTANTS[:24]`, verifies strict injectivity and bit-sliced equivalence, and yields:

- **EXACT_STEP_XOR**: `104319` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `25740` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `8543` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `17301` unary NOT operations per evaluation (cap `0`).
- **EXACT_STEP_TOTAL**: `138602` two-input Boolean gates per evaluation (`104319 + 25740 + 8543`, `-8278` gates / `-5.64%` below `D = 146,880`), with exact linear-scan peak register file `PEAK_REGS = 2049` bit-planes.

At parallel bit-sliced width `L = 8`, each gate executes as an 8-bit bitwise op (`integer_caps_by_width[8]`), costing `8 * 138,602 = 1,108,816` gates per 8-lane step (`138,602` gates/eval). In recovery, the same fixed straight-line DAG runs at scalar width `1`.

## 3. Complete Algorithm, `L = 8` Speculative `B = 256` Batching, Hard Limits, and Data Structures

### 3.1 Exact Parameters and Hard Caps

- Parallel lanes: `L = 8`, speculative batch length: `B = 256` steps/batch.
- Distinguished-point predicate `DP(y)`: lowest `d = 114` bits of `y` are zero (`theta = 2^(-114)`).
- Tier-1 prefilter `T1(y)`: lowest `k_1 = 32` bits of `y` are zero (`2^(-32)`).
- Inner batch loop per epoch: `N_batches_inner = 2^54 = 18014398509481984` batches (`= 2^62` parallel steps/epoch; fits in `uint64`).
- Outer epoch count: `N_outer = 9247701647053646848` (`< 2^64`). Total batches: `N_batches = 166591782766817304252277254554386432`, total steps: `N_steps = 42647496388305229888582977165922926592`, total evals: `E = 341179971106441839108663817327383412736`.
- Tail reserve: `R_tail = 8 * 2^114 = 166153499473114484112975882535043072`, prefix budget `M_0 = L * (N_steps - R_tail) = 339850743110656923235760010267103068160`.
- Trail cut threshold: `L_max = 19 * 2^114 = 394614561248646899768317721020727296` (`E_max_epochs = 85568392920039424`), cut checks every `2^45` outer epochs (`N_cut_epochs = 262836`), hard max length `L_cap = L_max + 2^107 = 394776820525476113131709299031015424`.
- Hard caps: `C_spec = C_tier1 = 3 * C_tier1_fresh = 239503014107682310257251705538`, `C_dp = 17777`, `C_cuts = 1024`, `C_trails = 18809` (`< 65,536`), `C_verify = 1`.
- Unified `META[0..15]` (`16 = 2^4` aligned 256-bit words = `512` B; `address_bits = 4, width = 256`; each aligned 256-bit word stores one 64-bit entry zero-padded in bits `0..63`: `META[l] = trail_id[l]` and `META[8 + l] = start_epoch[l]` for `l in 0..7`); `256x128` DP table (`BUCKETS = 256`, `WAYS = 128`, `32,768` 64-bit slots = `262,144 B` = `8,192 = 2^13` aligned 256-bit words, `address_bits = 13, width = 256`; `bkt = (y >> 114) & 0xFF`, `tag = (y >> 122) & (2^47 - 1)`).

### 3.2 Exact Speculative Batching Equivalence and Hard Halts

Each 256-step batch snapshots `S_save_0..255 <- R_out_0..255` (`256` `move256`, cap `0`), runs 256 8-lane steps with an 8-bit wrapping counter while accumulating `t1_acc |= t1_hit` (`31 + 1 = 32` `or[8]`), and only replays from `S_save` when `t1_acc != 0` (hard-capped at `C_spec = 3 * C_tier1_fresh`). Outside `F_tail_2nd U F_other_2rep`, at most 2 non-fresh lanes exist and no second repeat occurs before the colliding DP is recorded, so every distinct fresh state is evaluated at most 3 times total; hence both total Tier-1 hits and total flagged batches are unconditionally bounded by `3 * X_fresh <= C_spec = C_tier1`. Execution is bit-for-bit identical to stepwise execution on every non-halting path (verified by `verify_control_flow_and_caps()`).

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

- DP table (`256x128`, `8,192` aligned 256-bit words): `262144` B; step circuit: `554408` B; NOT encoding: `69204` B; 8-bit planes (`2049 * 1`): `2049` B; snapshot `S_save` (`256 * 1`): `256` B; `META[0..15]` (`16` aligned 256-bit words): `512` B; unrolled routines: `16384` B; control/scalar/outputs: `16384` B.
- **Total peak memory:** `921341` B `<= 1,048,576` B (`127235` B spare headroom; `memory_log2_bytes = 20`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`.

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

- **LINE_STEP_XOR8**: `42647496388305229888582977165922926592 * 104319` operations of `integer_caps_by_width[8].xor` (`8` gates each; `worst_case`).
- **LINE_STEP_AND8**: `42647496388305229888582977165922926592 * 25740` operations of `integer_caps_by_width[8].and` (`8` gates each; `worst_case`).
- **LINE_STEP_OR8**: `42647496388305229888582977165922926592 * 8543` operations of `integer_caps_by_width[8].or` (`8` gates each; `worst_case`).
- **LINE_STEP_NOT8**: `42647496388305229888582977165922926592 * 17301` operations of `integer_caps_by_width[8].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_OR8**: `42647496388305229888582977165922926592 * 32` operations of `integer_caps_by_width[8].or` (`8` gates each; 31 ORs + accumulator OR, `worst_case`).
- **LINE_TIER1_NOT8**: `42647496388305229888582977165922926592 * 1` operations of `integer_caps_by_width[8].not` (`0` gates each; `worst_case`).
- **LINE_SPEC_LOOP_ADD8**: `42647496388305229888582977165922926592 * 1` operations of `integer_caps_by_width[8].add` (`34` gates each; `worst_case`).
- **LINE_SPEC_LOOP_NEQ8**: `42647496388305229888582977165922926592 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `worst_case`).
- **LINE_SPEC_LOOP_BRANCH**: `42647496388305229888582977165922926592 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
- **LINE_BATCH_SAVE_MOV**: `166591782766817304252277254554386432 * 256` operations of `old_word_ram_primitive_caps.move256` (`0` gates each; `worst_case`).
- **LINE_BATCH_INIT_IMM**: `166591782766817304252277254554386432 * 2` operations of `old_word_ram_primitive_caps.load-immediate256` (`0` gates each; `worst_case`).
- **LINE_BATCH_T1_NEQ8**: `166591782766817304252277254554386432 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `worst_case`).
- **LINE_BATCH_T1_BRANCH**: `166591782766817304252277254554386432 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
- **LINE_INNER_ADD64**: `166591782766817304252277254554386432 * 1` operations of `integer_caps_by_width[64].add` (`314` gates each; `worst_case`).
- **LINE_INNER_CMP64**: `166591782766817304252277254554386432 * 1` operations of `integer_caps_by_width[64].unsigned_compare` (`253` gates each; `worst_case`).
- **LINE_INNER_BRANCH**: `166591782766817304252277254554386432 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
- **LINE_OUTER_CTRL_K**: `(9247701647053646848 + 1) * 10` ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_SPEC_CAP_ADD128**: `239503014107682310257251705539` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_SPEC_CAP_CMP128**: `239503014107682310257251705539` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_SPEC_CAP_BRANCH**: `239503014107682310257251705539` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_SPEC_RESTORE_MOV**: `239503014107682310257251705538 * 256` operations of `old_word_ram_primitive_caps.move256` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_REPLAY_IMM**: `239503014107682310257251705538 * 1` operations of `old_word_ram_primitive_caps.load-immediate256` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_XOR8**: `61312771611566671425856436617728 * 104319` operations of `integer_caps_by_width[8].xor` (`8` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_AND8**: `61312771611566671425856436617728 * 25740` operations of `integer_caps_by_width[8].and` (`8` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_OR8**: `61312771611566671425856436617728 * 8543` operations of `integer_caps_by_width[8].or` (`8` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_NOT8**: `61312771611566671425856436617728 * 17301` operations of `integer_caps_by_width[8].not` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_OR8**: `61312771611566671425856436617728 * 31` operations of `integer_caps_by_width[8].or` (`8` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_NOT8**: `61312771611566671425856436617728 * 1` operations of `integer_caps_by_width[8].not` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_NEQ8**: `61312771611566671425856436617728 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_BRANCH**: `61312771611566671425856436617728 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_SPEC_REPLAY_ADD8**: `61312771611566671425856436617728 * 1` operations of `integer_caps_by_width[8].add` (`34` gates each; `program_enforced_limit`).
- **LINE_SPEC_REPLAY_NEQ8**: `61312771611566671425856436617728 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `program_enforced_limit`).
- **LINE_SPEC_REPLAY_BRANCH**: `61312771611566671425856436617728 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_EPOCH_META_READ**: `262836 * 8` reads of aligned 256-bit words `META[8 + l]` at `addressed_memory_caps.read(width=256, address_bits=4)` (`11,520` gates each; `worst_case`).
- **LINE_EPOCH_CTRL_K**: `262836 * 8 * 16` ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_CUT_META_WRITE**: `1024 * 2` writes of aligned 256-bit words `META[l], META[8 + l]` at `addressed_memory_caps.write(width=256, address_bits=4)` (`12,318` gates each; `program_enforced_limit`).
- **LINE_CUT_CTRL_K**: `(1024 + 1) * 4096` ops at `neutral_caps.K` (`6,375` gates each; `1,290 <= 4,096` ops/cut + cap-halt prefix, `program_enforced_limit`).
- **LINE_T1_HANDLER_OR8**: `239503014107682310257251705538 * 82` operations of `integer_caps_by_width[8].or` (`8` gates each; remaining `82` bits `R_out_32..113`, `program_enforced_limit`).
- **LINE_T1_HANDLER_NOT8**: `239503014107682310257251705538 * 1` operations of `integer_caps_by_width[8].not` (`0` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_NEQ8**: `239503014107682310257251705538 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_ADD128**: `239503014107682310257251705539` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_CMP128**: `239503014107682310257251705539` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_BRANCH**: `479006028215364620514503411077` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_DP_TABLE_READ**: `17777 * 32` aligned bucket word reads at `addressed_memory_caps.read(width=256, address_bits=13)` (`6,290,944` gates each; `program_enforced_limit`).
- **LINE_DP_TABLE_WRITE**: `17777 * 1` aligned table word writes at `addressed_memory_caps.write(width=256, address_bits=13)` (`6,307,838` gates each; `program_enforced_limit`).
- **LINE_DP_META_READ**: `17777 * 2` aligned 256-bit lane metadata reads at `addressed_memory_caps.read(width=256, address_bits=4)` (`11,520` gates each; `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `17777 * 2` aligned 256-bit lane metadata writes at `addressed_memory_caps.write(width=256, address_bits=4)` (`12,318` gates each; `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(17777 + 1) * 16384` ops at `neutral_caps.K` (`6,375` gates each; exact inline Appendix A decomposition `5,246 <= 16,384` ops/DP + cap-halt prefix, `program_enforced_limit`).
- **LINE_REC_XOR1**: `1579107282101904452526837196124061696 * 104319` operations of `integer_caps_by_width[1].xor` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_AND1**: `1579107282101904452526837196124061696 * 25740` operations of `integer_caps_by_width[1].and` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_OR1**: `1579107282101904452526837196124061696 * 8543` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_NOT1**: `1579107282101904452526837196124061696 * 17301` operations of `integer_caps_by_width[1].not` (`0` gates each; `program_enforced_limit`).
- **LINE_REC_DP_OR1**: `1579107282101904452526837196124061696 * 113` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_DP_EQ1**: `1579107282101904452526837196124061696 * 1` operations of `integer_caps_by_width[1].equal` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_EQ256**: `1579107282101904452526837196124061696 * 2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit`).
- **LINE_REC_ADD128**: `1579107282101904452526837196124061696 * 2` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_REC_CMP128**: `3158214564203808905053674392248123396` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_REC_BRANCH**: `6316429128407617810107348784496246788` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_REC_SETUP_K**: `256` ops at `neutral_caps.K` (`6,375` gates each; exact 18-op inline primitive body in Appendix A, `worst_case`).
- **LINE_STARTUP_TABLE_ZERO**: `8192` aligned table zero-writes at `addressed_memory_caps.write(width=256, address_bits=13)` (`6,307,838` gates each; `exact`).
- **LINE_STARTUP_META_WRITE**: `16` initial aligned 256-bit lane metadata writes at `addressed_memory_caps.write(width=256, address_bits=4)` (`12,318` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `131072` ops at `neutral_caps.K` (`6,375` gates each; deterministic `CL5-Z8` derivation `695` + `S_0`/counters/`zero_planes` `263` + table-zero loop `24578` + 8 lane seeds/scatters/loop `10306` + output encoding of both 271-byte messages `1,224` = `37066 <= 131,072` ops, `worst_case`).
- **LINE_FINAL_MSG_EQ256**: `9` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; comparing all 9 aligned 256-bit words covering 271-byte `M(a)` and `M(b)`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_MSG_COMB_K**: `16` ops at `neutral_caps.K` (`6,375` gates each; combining 9 equality flags into `msg_distinct`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_SPONGE_ABSORB_K**: `256` ops at `neutral_caps.K` (`6,375` gates each; non-permutation sponge zero-init, Block-1/Block-2 XOR absorption, `0x06`/`0x80` padding, and 256-bit squeeze packing across startup + both verified hashes = `191 <= 256` ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_DIGEST_EQ256**: `1` operation of `old_word_ram_primitive_caps.equal256` (`511` gates; final 256-bit digest equality check, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_VERIFY_BRANCH**: `2` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; branches on `msg_distinct` and digest equality, `program_enforced_limit` via `C_verify = 1`).
- **LINE_TARGET_VERIFY_H5**: `5` literal 24-round Keccak-f[1600] permutations (`target_compressions`, priced at `N = 153,600` gates each: `1` startup `S_1 = Keccak_24(0^200)` + `4` final verification permutations for `SHA3_256(M(a))` and `SHA3_256(M(b))`, `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`P_F >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** Under fresh uniform random 256-bit base seed `S_0`, `f(x) = SHA3_256(0^136 || M_2(x))` has total variation distance at most `delta_TV = 0.0005` from an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256` on the coarse walk summary.
- **Evidence & Scope:** Supported empirically at reduced 10-bit output width by `experiment:sha3-r24-cl5z8-spec-mask10` (`256` organizer-seeded 96-step walks). Extrapolating to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Score sensitivity:** Multiplicative collision-hazard deficit `(1 - eps)` adds `-0.5 * log2(1 - eps)` bits: `+0.00725` (`eps = 0.01`), `+0.03700` (`eps = 0.05`), `+0.07600` (`eps = 0.10`), `+0.20752` (`eps = 0.25`).

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256`

1. First repeat (`tau <= M_0`): `Pr[tau <= M_0] >= 0.392700000000`.
2. Tail DP miss: `Pr[F_tail_dp] <= 3.354626279025e-4`.
3. Second repeat on colliding tail: `Pr[F_tail_2nd] <= 4.876619002067e-4`.
4. Two other-lane tail repeats: `Pr[F_other_2rep] <= 5.872112210528e-6`.
5. Trail cut (`L_max = 19 * 2^114`): `Pr[F_cut] <= 1.053829981936e-4`.
6. Same-trail repeat: `Pr[F_same] <= 1.158673245315e-3`.
7. Seed hit: `Pr[F_seed] <= 5.520457113497e-35`.
8. DP cap overflow: `Pr[F_dp_ovf] <= 4.158589947579e-24`.
9. Tier-1 & speculative-batch cap overflow: `Pr[Binomial(E, 2^-32) >= C_tier1_fresh] <= 1.000000000000e-60` (outside `F_tail_2nd U F_other_2rep`, every fresh state is visited `<= 3` times so both total Tier-1 hits and flagged batches are `<= 3 * X_fresh <= C_spec = C_tier1`).
10. Bucket overflow: `Pr[F_bkt_ovf] <= 8.337941613142e-9`.
11. False 47-bit tag match: `Pr[F_false_tag] <= 1.616808731342e-8`.
- Total failure upper bound (incl. `delta_TV = 0.0005`): `p_err_ub <= 0.002593077390`.
- **Certified collision success probability:** `P_F >= 0.392700000000 - 0.002593077390 = 0.390106922610 > 0.39`.

## Appendix A. Complete Exhibited Primitive-Op Algorithm Listing and Hard-Cap Enforcement

Every operation below uses exclusively listed `old_word_ram_primitive_caps`, width-specific `integer_caps_by_width` (widths 1, 8, 64, 128), or `addressed_memory_caps` (`META` at `width=256, address_bits=4`, 16 aligned 256-bit words; `DP_TABLE` at `width=256, address_bits=13`). Every program-enforced limit is checked BEFORE executing the guarded body.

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
  S_1 <- Keccak_24(0^200); derive_CL5Z8_constants(S_1)  # 1 target_compression + 695 old word-RAM ops
  S_0 <- independent-uniform-random256(); zero_planes()
  for idx = 0 .. 8191: DP_TABLE[idx] <- write(0)
  for l = 0 .. 7: x_l <- add-mod-2^256(S_0, l); scatter_lane(l, x_l); META[l] <- write(l); META[8 + l] <- write(0)
  next_trail_id <- 8; spec_cnt <- 0; tier1_cnt <- 0; dp_cnt <- 0; cut_cnt <- 0; verify_cnt <- 0
  for outer = 0 .. N_outer - 1:
    for j = 0 .. 2^54 - 1:
      save_planes(); t1_acc <- load-immediate256(0); b <- load-immediate256(0)
      do:
        exec_step_dag_8lanes()
        t1_or <- OR_tree_32(R_out_0 .. R_out_31); t1_hit <- not[8](t1_or); t1_acc <- or[8](t1_acc, t1_hit)
        b <- add[8](b, 1)
      while not_equal[8](b, 0)
      if not_equal[8](t1_acc, 0):
        spec_cnt <- add[128](spec_cnt, 1); if unsigned_compare[128](C_spec, spec_cnt): HALT
        restore_planes(); rb <- load-immediate256(0)
        do:
          exec_step_dag_8lanes()
          t1_or <- OR_tree_32(R_out_0 .. R_out_31); t1_hit <- not[8](t1_or)
          if not_equal[8](t1_hit, 0):
            tier1_cnt <- add[128](tier1_cnt, 1); if unsigned_compare[128](C_tier1, tier1_cnt): HALT
            dp_or <- OR_tree_82(t1_or, R_out_32 .. R_out_113); dp_hit <- not[8](dp_or)
            if not_equal[8](dp_hit, 0):
              for l = 0 .. 7:
                if ((dp_hit >> l) & 1) != 0:
                  dp_cnt <- add-mod-2^256(dp_cnt, 1); if unsigned-order256(C_dp, dp_cnt): HALT
                  y <- extract_lane(l); cur_id <- read_META(l)
                  bkt <- and256(fixed-shift256(y, -114), 0xFF); tag <- and256(fixed-shift256(y, -122), (1<<47)-1)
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
  # Encode M(a), M(b) (startup_and_output_K), check M(a) != M(b) (final_msg_eq256, final_msg_comb_K, final_verify_branch)
  # Sponge absorb/pad (final_sponge_absorb_K) + 4 literal 24-round Keccak permutations (target_compressions: H=1+4=5) + check digests (final_digest_eq256, final_verify_branch); output (M(a), M(b)); HALT
```
