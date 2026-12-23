# 52-Round SHA-256 Ordinary Collision under `collision-gates-v3`: Zero-Advice `66,034`-Gate MDFA + Stockmeyer PFA 5-Round Tail-Peeled Bijection (`Z_52(x)`), `L = 8` Speculative `B = 256` Batching, and `512x128` DP Table (`memory_log2_bytes = 20`)

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `sha256-r52-prefix-v1` (52-round prefix FIPS 180-4 SHA-256 (rounds 0..51) from standard IV, full padding, feed-forward, complete 256-bit digest, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 84,085` canonical gates per complete 32-byte 52-round SHA-256 hash; numerator compression price `N = 92,145` per arbitrary 52-round SHA-256 compression; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm enhanced with exact 8-round input-prefix cancellation (`S_8 = 0^8`), exact 5-round algebraic tail-peeling (`Z_52(x)`), MDFA + Stockmeyer PFA token-pair bit-column compression + `W[50]/W[51]` fusion, and `L = 8, B = 256` speculative batching (no differential or collision-finding cryptanalysis across all 52 rounds), achieving a self-contained `collision-gates-v3` bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero search preprocessing and zero nonuniform advice (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "sha256-r52-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-advice 128-byte two-block injective domain:** Fix Block 1 to `M_1 = 0^64`, yielding `IV_2 = Compress_52(IV, 0^64) = (0x4c704dba, 0xc5ad040a, 0xbf5f1ece, 0x6e8028bc, 0x65ac6378, 0x61e913c8, 0x3d74b65f, 0x697aa6c0)` via 1 literal 52-round compression at startup (`target_compressions`). Solve the unique 8-step algebraic inversion for Block-2 prefix `W[0..7] = (0x73e133bf, 0x10e1cb45, 0xabdc9338, 0xd2a239bc, 0x881112e9, 0x6522cf41, 0x5ba32b98, 0x08735371)` driving `S_8 = 0^8`. For any `x in {0,1}^256` (`W[8..15]`), define `M(x) = 0^64 || W[0..7] || x` (FIPS 180-4 appends identical Block 3 `PAD3 = (0x80000000, 0, ..., 0, 1024)`).

## 2. Exact 5-Round Tail-Peeled Bijection `Z_52(x)` and `66,034`-Gate `OptDag` Boolean Step Circuit

Let `RawComp_52(IV_2, W[0..7] || x) = (a_52, a_51, a_50, a_49, e_52, e_51, e_50, e_49)` be the 8-word working state after Round 51 (before `+ IV_2`). Define `f(x) = Z_52(x) = (z_0, z_1, e_50, e_49, T1_47, a_47, a_46, a_45)` where:

- `(a_47, a_46, a_45, a_44, e_47, e_46, e_45, e_44)` is the working state after Round 46;
- In Round 47, we compute `T1_47` and `e_48 = (a_44 + T1_47) mod 2^32` while skipping `T2_47` (`Sigma_0 + Maj`) and `a_48` completely (emitting `T1_47` directly);
- `e_49 = (a_45 + e_45 + S1(e_48) + Ch(e_48, e_47, e_46) + K_48 + W_48) mod 2^32`;
- `e_50 = (a_46 + e_46 + S1(e_49) + Ch(e_49, e_48, e_47) + K_49 + W_49) mod 2^32`;
- `z_1 = (e_47 + S1(e_50) + Ch(e_50, e_49, e_48) + W_34 + s0(W_35) + W_43 + s1(W_48)) mod 2^32` (`= (T1_50 - K_50) mod 2^32`, fusing `W_50`);
- `z_0 = (e_48 + W_35 + s0(W_36) + W_44 + s1(W_49)) mod 2^32` (fusing `W_51`).

**Theorem (Unconditional Public Bijection `Phi_52: {0,1}^256 -> {0,1}^256`):** There exists an input-independent bijection `Phi_52` with explicit inverse `Phi_52^-1` such that `RawComp_52(IV_2, W[0..7] || x) = Phi_52(Z_52(x))` for every `x in {0,1}^256`:
1. **Forward `Phi_52`:** `a_48 = T1_47 + S0(a_47) + Maj(a_47, a_46, a_45)`; `T1_48 = e_49 - a_45`, `a_49 = T1_48 + S0(a_48) + Maj(a_48, a_47, a_46)`; `T1_49 = e_50 - a_46`, `a_50 = T1_49 + S0(a_49) + Maj(a_49, a_48, a_47)`; `T1_50 = z_1 + K_50`, `a_51 = T1_50 + S0(a_50) + Maj(a_50, a_49, a_48)`, `e_51 = a_47 + T1_50`; `T1_51 = z_0 + S1(e_51) + Ch(e_51, e_50, e_49) + K_51`, `a_52 = T1_51 + S0(a_51) + Maj(a_51, a_50, a_49)`, `e_52 = a_48 + T1_51`.
2. **Inverse `Phi_52^-1`:** Sequentially recover `T1_51, a_48, z_0`, then `T1_50, z_1, a_47`, then `T1_49, a_46`, then `T1_48, a_45`, and finally `T1_47 = a_48 - S0(a_47) - Maj(a_47, a_46, a_45)` (all mod `2^32`).
3. **Token-pair `MDFA` + Stockmeyer `PFA` multi-operand addition (`OptDag.plus_opt`):** All multi-operand modular additions (`W_t`, `T_1`, `a_new`, and tail sums) use 8-gate Modified Double Full Adders (`MDFA`), 6-gate constant variants (`MDFA_c0`/`MDFA_c1`), 4-gate Stockmeyer `PFA` blocks, and 1-gate token half-adders over carry pairs `(x, x^y)` in `B_2` (`XOR`/`AND`/`OR` = 1, `NOT` = 0).

The deterministic builder exhibited verbatim in `experiments/sha256_r52_mdfa_exp.py` (SHA-256 `78d63857e16f38102e96b368c0634003f7be523f9e219d04718e691367ab23f5`) verifies `Phi_52(Z_52(x)) == RawComp_52`, `Phi_52^{-1}(RawComp_52) == Z_52(x)`, and 8-lane bit-sliced equivalence against complete 3-block 52-round SHA-256, yielding:

- **EXACT_STEP_XOR**: `52091` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `10928` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `3015` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `7109` unary NOT operations per evaluation (cap `0` in `integer_caps_by_width`).
- **EXACT_STEP_TOTAL**: `66034` two-input Boolean gates per evaluation (`52091 + 10928 + 3015`, `-18051` gates / `-21.47%` below `D = 84,085`), with exact linear-scan peak register file `PEAK_REGS = 1539` bit-planes.

The straight-line step circuit executes directly as a fixed-sequence unrolled register circuit with fixed register operands and unconditional writes to fixed destinations (no dynamic code ROM, no program counter fetch, no indirect addressing). At parallel bit-sliced width `L = 8`, each gate executes as an 8-bit bitwise op (`integer_caps_by_width[8]`: `xor = and = or = 8`, `not = 0`), costing `8 * 66,034 = 528,272` gates per 8-lane step (`66,034` gates/eval). In recovery, the same fixed straight-line DAG runs at scalar width `1` (`integer_caps_by_width[1]`), and all startup, recovery, and final verification primitives are exhibited inline in Appendix A.

## 3. Complete Algorithm, `L = 8` Speculative `B = 256` Batching, Hard Limits, and Data Structures

### 3.1 Exact Parameters and Hard Caps

- Parallel lanes: `L = 8`, speculative batch length: `B = 256` steps/batch.
- Distinguished-point predicate `DP(y)`: lowest `d = 113` bits of `y` are zero (`theta = 2^(-113)`).
- Tier-1 prefilter `T1(y)`: lowest `k_1 = 32` bits of `y` are zero (`2^(-32)`).
- Inner batch loop per epoch: `N_batches_inner = 2^54 = 18014398509481984` batches (`= 2^62 = 4611686018427387904` parallel steps per outer epoch; fits in `uint64`).
- Outer epoch count: `N_outer = 9216761442056774656` (`< 2^64`, fits in `uint64`).
- Total speculative batches: `N_batches = N_outer * 2^54 = 166034413584038582803283680379797504`.
- Total parallel 8-lane steps: `N_steps = N_batches * 256 = 42504809877513877197640622177228161024`.
- Total main-walk evaluations: `E = L * N_steps = 340038479020111017581124977417825288192`.
- Tail reserve (for analysis): `R_tail = 8 * 2^113 = 83076749736557242056487941267521536`, giving prefix budget `M_0 = L * (N_steps - R_tail) = 339373865022218559644673073887685115904`.
- Trail cut threshold: `L_max = 20 * 2^113 = 207691874341393105141219853168803840` (`E_max_epochs = L_max / 2^62 = 45035996273704960`, fits in `uint64`). Cuts are checked every `2^45` outer epochs (`= 2^107` parallel steps, `N_cut_epochs = 261957` checks), giving hard max trail length `L_cap = L_max + 2^107 = 207854133618222318504611431179091968` (`< 2^118`, fits in `uint128`).
- Hard program-enforced flagged-batch replay cap: `C_spec = 238701704481065906120252753559` (`< 2^128`, fits in `uint128`; each flagged batch replays `B = 256` steps from saved state `S_save[0..255]`).
- Hard program-enforced Tier-1 handler cap: `C_tier1 = 238701704481065906120252753559` (`< 2^128`, fits in `uint128`).
- Hard program-enforced DP handler cap: `C_dp = 34909` (`< 2^16`).
- Hard program-enforced trail-cut cap: `C_cuts = 1024` (`< 2^16`).
- Hard program-enforced started-trail cap: `C_trails = L + C_dp + C_cuts = 35941` (`< 65,536`, fits in 16 bits).
- Hard program-enforced collision-recovery cap: `C_verify = 1`.
- Unified lane metadata array `META[0..15]` (`16 = 2^4` aligned 256-bit words = `512` B; `address_bits = 4`, `width = 256`; each aligned 256-bit word stores one 64-bit entry zero-padded in bits `0..63`): `META[l] = trail_id[l]` and `META[8 + l] = start_epoch[l]` for `l in 0..7`.
- DP table geometry: `BUCKETS = 512` buckets x `WAYS = 128` 64-bit slots/bucket = `65,536` slots = `524,288` B = `16,384 = 2^14` aligned 256-bit words (`address_bits = 14`, `width = 256`), holding four 64-bit slots `(occupied:1 | trail_id:16 | tag:47)` per 256-bit word.

### 3.2 Exact Speculative Batching Equivalence and Hard Halts

At the start of every 256-step batch, `save_planes()` copies the 256 fixed 8-bit plane registers `R_out_0 .. R_out_255` into `S_save_0 .. S_save_255` (`256` `move256`, cap `0`), sets `t1_acc = 0` and 8-bit `b = 0`, and executes 256 steps of the 8-lane `Z_52(x)` DAG while accumulating `t1_acc |= t1_hit` (`31` `or[8]`, `1` `not[8]`, `1` `or[8]`) with an 8-bit wrapping counter (`b = add[8](b, 1); if not_equal[8](b, 0): continue`). Because `DP(y) => T1(y)` (`113 > 32`), whenever `t1_acc == 0` at batch end, zero lanes hit Tier-1 or DP during the batch and the resulting state is bit-for-bit identical to stepwise execution. Whenever `t1_acc != 0`, `spec_cnt` is incremented (`HALT` if `spec_cnt > C_spec`), `restore_planes()` restores `R_out_0 .. R_out_255 <- S_save_0 .. S_save_255`, and the 256 steps are replayed one-by-one invoking the exact Tier-1 (`C_tier1`) and DP (`C_dp`) handlers. Outside `F_tail_2nd U F_other_2rep`, at most 2 non-fresh lanes exist and no second repeat occurs before the colliding DP is recorded, so every distinct fresh state is evaluated at most 3 times total; hence total Tier-1 hits and total flagged batches are both unconditionally bounded by `3 * X_fresh <= C_spec = C_tier1`. Thus the algorithm is unconditionally bit-for-bit identical to stepwise execution on every non-halting path (verified by `verify_control_flow_and_caps()` in `experiments/sha256_r52_mdfa_exp.py`).

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

Every live object fits simultaneously inside `1,048,576` B (`1 MiB`):

- DP table (`512` buckets x `128` slots x `8` B = `16,384` aligned 256-bit words): `524288` B.
- Straight-line 2-input step circuit encoding (`66034` gates x `4` B, conservatively retained in RAM): `264136` B.
- Explicit unary NOT encoding (`7109` ops x `4` B, conservatively retained in RAM): `28436` B.
- Bit-sliced working register file (`1539` planes x `1` B at `L = 8`): `1539` B.
- Speculative batch snapshot registers `S_save_0 .. S_save_255` (`256` x `1` B): `256` B.
- Unified lane metadata array `META[0..15]` (`16` aligned 256-bit words x `32` B): `512` B.
- Unrolled fixed-register plane-interface routines (`zero_planes`, `save_planes`, `restore_planes`, `extract_lane`, `scatter_lane`; zero runtime plane addressing): `16384` B.
- Scalar recovery registers, `S_0`, `IV_2`, `W[0..7]`, 128-bit counters, control logic, and 256-byte output messages: `16384` B.
- **Total peak memory:** `851935` B `<= 1,048,576` B (`196641` B spare headroom; `memory_log2_bytes = 20`, adding `0` to `normalizedTimeMemoryLog2`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`.

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

Every count below is an exact worst-case or program-enforced upper bound valid on every execution and halt path.

- **LINE_STEP_XOR8**: `42504809877513877197640622177228161024 * 52091` operations of `integer_caps_by_width[8].xor` (`8` gates each; `worst_case`).
- **LINE_STEP_AND8**: `42504809877513877197640622177228161024 * 10928` operations of `integer_caps_by_width[8].and` (`8` gates each; `worst_case`).
- **LINE_STEP_OR8**: `42504809877513877197640622177228161024 * 3015` operations of `integer_caps_by_width[8].or` (`8` gates each; `worst_case`).
- **LINE_STEP_NOT8**: `42504809877513877197640622177228161024 * 7109` operations of `integer_caps_by_width[8].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_OR8**: `42504809877513877197640622177228161024 * 32` operations of `integer_caps_by_width[8].or` (`8` gates each; `31` ORs for the 32-bit Tier-1 tree on `R_out_0..31` + `1` OR accumulating `t1_acc |= t1_hit`, `worst_case`).
- **LINE_TIER1_NOT8**: `42504809877513877197640622177228161024 * 1` operations of `integer_caps_by_width[8].not` (`0` gates each; `worst_case`).
- **LINE_SPEC_LOOP_ADD8**: `42504809877513877197640622177228161024 * 1` operations of `integer_caps_by_width[8].add` (`34` gates each; 8-bit wrapping batch step counter `b += 1`, `worst_case`).
- **LINE_SPEC_LOOP_NEQ8**: `42504809877513877197640622177228161024 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `b != 0` batch loop test, `worst_case`).
- **LINE_SPEC_LOOP_BRANCH**: `42504809877513877197640622177228161024 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; inner 256-step speculative loop back-edge, `worst_case`).
- **LINE_BATCH_SAVE_MOV**: `166034413584038582803283680379797504 * 256` operations of `old_word_ram_primitive_caps.move256` (`0` gates each; unrolled snapshot `S_save_0..255 <- R_out_0..255`, `worst_case`).
- **LINE_BATCH_INIT_IMM**: `166034413584038582803283680379797504 * 2` operations of `old_word_ram_primitive_caps.load-immediate256` (`0` gates each; `t1_acc <- 0`, `b <- 0`, `worst_case`).
- **LINE_BATCH_T1_NEQ8**: `166034413584038582803283680379797504 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; batch-end `t1_acc != 0` check, `worst_case`).
- **LINE_BATCH_T1_BRANCH**: `166034413584038582803283680379797504 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; branch to flagged-batch replay, `worst_case`).
- **LINE_INNER_ADD64**: `166034413584038582803283680379797504 * 1` operations of `integer_caps_by_width[64].add` (`314` gates each; 64-bit inner batch counter `j += 1`, `worst_case`).
- **LINE_INNER_CMP64**: `166034413584038582803283680379797504 * 1` operations of `integer_caps_by_width[64].unsigned_compare` (`253` gates each; `j < N_batches_inner`, `worst_case`).
- **LINE_INNER_BRANCH**: `166034413584038582803283680379797504 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; inner batch loop back-edge, `worst_case`).
- **LINE_OUTER_CTRL_K**: `(9216761442056774656 + 1) * 10` non-memory word-RAM operations at `neutral_caps.K` (`6,375` gates each; outer counter add/compare/mask/reset/branches including loop-exit check, `worst_case`).
- **LINE_SPEC_CAP_ADD128**: `238701704481065906120252753560` operations of `integer_caps_by_width[128].add` (`634` gates each; 128-bit `spec_cnt += 1` across `C_spec` accepted replays plus the single `(C_spec + 1)`-th cap-triggering halt entry, `program_enforced_limit`).
- **LINE_SPEC_CAP_CMP128**: `238701704481065906120252753560` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; 128-bit `spec_cnt > C_spec` across `C_spec + 1` entries, `program_enforced_limit`).
- **LINE_SPEC_CAP_BRANCH**: `238701704481065906120252753560` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; cap-halt check on `spec_cnt > C_spec`, `program_enforced_limit`).
- **LINE_SPEC_RESTORE_MOV**: `238701704481065906120252753559 * 256` operations of `old_word_ram_primitive_caps.move256` (`0` gates each; unrolled restore `R_out_0..255 <- S_save_0..255`, executed only after passing `spec_cnt <= C_spec`, `program_enforced_limit`).
- **LINE_SPEC_REPLAY_IMM**: `238701704481065906120252753559 * 1` operations of `old_word_ram_primitive_caps.load-immediate256` (`0` gates each; `rb <- 0`, `program_enforced_limit`).
- **LINE_SPEC_STEP_XOR8**: `61107636347152871966784704911104 * 52091` operations of `integer_caps_by_width[8].xor` (`8` gates each; flagged-batch replay step XORs, `program_enforced_limit`).
- **LINE_SPEC_STEP_AND8**: `61107636347152871966784704911104 * 10928` operations of `integer_caps_by_width[8].and` (`8` gates each; flagged-batch replay step ANDs, `program_enforced_limit`).
- **LINE_SPEC_STEP_OR8**: `61107636347152871966784704911104 * 3015` operations of `integer_caps_by_width[8].or` (`8` gates each; flagged-batch replay step ORs, `program_enforced_limit`).
- **LINE_SPEC_STEP_NOT8**: `61107636347152871966784704911104 * 7109` operations of `integer_caps_by_width[8].not` (`0` gates each; flagged-batch replay step NOTs, `program_enforced_limit`).
- **LINE_SPEC_T1_OR8**: `61107636347152871966784704911104 * 31` operations of `integer_caps_by_width[8].or` (`8` gates each; replay 32-bit Tier-1 OR tree, `program_enforced_limit`).
- **LINE_SPEC_T1_NOT8**: `61107636347152871966784704911104 * 1` operations of `integer_caps_by_width[8].not` (`0` gates each; `program_enforced_limit`).
- **LINE_SPEC_T1_NEQ8**: `61107636347152871966784704911104 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; replay `t1_hit != 0` check, `program_enforced_limit`).
- **LINE_SPEC_T1_BRANCH**: `61107636347152871966784704911104 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; replay branch to Tier-1 handler, `program_enforced_limit`).
- **LINE_SPEC_REPLAY_ADD8**: `61107636347152871966784704911104 * 1` operations of `integer_caps_by_width[8].add` (`34` gates each; replay 8-bit counter `rb += 1`, `program_enforced_limit`).
- **LINE_SPEC_REPLAY_NEQ8**: `61107636347152871966784704911104 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; replay `rb != 0`, `program_enforced_limit`).
- **LINE_SPEC_REPLAY_BRANCH**: `61107636347152871966784704911104 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; replay loop back-edge, `program_enforced_limit`).
- **LINE_EPOCH_META_READ**: `261957 * 8` reads of `META[8 + l]` at `addressed_memory_caps.read(width=256, address_bits=4)` (`11,520` gates each; `worst_case`).
- **LINE_EPOCH_CTRL_K**: `261957 * 8 * 16` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_CUT_META_WRITE**: `1024 * 2` writes (`META[l]`, `META[8 + l]`) at `addressed_memory_caps.write(width=256, address_bits=4)` (`12,318` gates each; executed only after passing `cut_cnt <= C_cuts`, `program_enforced_limit`).
- **LINE_CUT_CTRL_K**: `(1024 + 1) * 4096` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; `1,290 <= 4,096` purely non-memory ops per cut via unrolled `scatter_lane(l, x_new)`, plus cap-halt prefix, `program_enforced_limit`).
- **LINE_T1_HANDLER_OR8**: `238701704481065906120252753559 * 81` operations of `integer_caps_by_width[8].or` (`8` gates each; remaining `81` bits `R_out_32 .. R_out_112`, `program_enforced_limit`).
- **LINE_T1_HANDLER_NOT8**: `238701704481065906120252753559 * 1` operations of `integer_caps_by_width[8].not` (`0` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_NEQ8**: `238701704481065906120252753559 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_ADD128**: `238701704481065906120252753560` operations of `integer_caps_by_width[128].add` (`634` gates each; `tier1_cnt += 1` incl. cap-halt entry, `program_enforced_limit`).
- **LINE_T1_HANDLER_CMP128**: `238701704481065906120252753560` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `tier1_cnt > C_tier1` incl. cap-halt entry, `program_enforced_limit`).
- **LINE_T1_HANDLER_BRANCH**: `477403408962131812240505507119` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_DP_TABLE_READ**: `34909 * 32` aligned bucket word reads at `addressed_memory_caps.read(width=256, address_bits=14)` (`12,582,144` gates each; `program_enforced_limit`).
- **LINE_DP_TABLE_WRITE**: `34909 * 1` aligned table word writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `program_enforced_limit`).
- **LINE_DP_META_READ**: `34909 * 2` lane metadata reads at `addressed_memory_caps.read(width=256, address_bits=4)` (`11,520` gates each; `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `34909 * 2` lane metadata writes at `addressed_memory_caps.write(width=256, address_bits=4)` (`12,318` gates each; `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(34909 + 1) * 16384` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; complete inline Appendix A primitive decomposition: 8-lane scan `56` + cap check `3` + unrolled `extract_lane` `1,025` + bucket/tag `5` + scan inits `6` + inline 32-word x 4-lane bucket scan `2,848` + verify cap check `5` + inline empty-slot merge `12` + unrolled `scatter_lane` restart `1,286` = `5,246 <= 16,384` ops, plus cap-halt entry prefix, `program_enforced_limit`).
- **LINE_REC_XOR1**: `831416534472889274018445724716367872 * 52091` operations of `integer_caps_by_width[1].xor` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_AND1**: `831416534472889274018445724716367872 * 10928` operations of `integer_caps_by_width[1].and` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_OR1**: `831416534472889274018445724716367872 * 3015` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_NOT1**: `831416534472889274018445724716367872 * 7109` operations of `integer_caps_by_width[1].not` (`0` gates each; `program_enforced_limit`).
- **LINE_REC_DP_OR1**: `831416534472889274018445724716367872 * 112` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_DP_EQ1**: `831416534472889274018445724716367872 * 1` operations of `integer_caps_by_width[1].equal` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_EQ256**: `831416534472889274018445724716367872 * 2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit`).
- **LINE_REC_ADD128**: `831416534472889274018445724716367872 * 2` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_REC_CMP128**: `1662833068945778548036891449432735748` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_REC_BRANCH**: `3325666137891557096073782898865471492` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_REC_SETUP_K**: `256` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; exact 18-op inline primitive body exhibited in Appendix A, `worst_case`).
- **LINE_STARTUP_TABLE_ZERO**: `16384` aligned table zero-writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `exact`).
- **LINE_STARTUP_META_WRITE**: `16` initial lane metadata writes (`META[0..15]`) at `addressed_memory_caps.write(width=256, address_bits=4)` (`12,318` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `131072` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; deterministic 8-step `W[0..7]` inversion `200` + `S_0`/counters/`zero_planes` `263` + table-zero loop `49154` + 8 lane seeds/scatters/loop `10306` + output packing `38` = `59961 <= 131,072` purely non-memory ops, `worst_case`).
- **LINE_FINAL_MSG_EQ256**: `4` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; comparing all 4 aligned 256-bit words of `M(a)` and `M(b)`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_MSG_COMB_K**: `8` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; combining the 4 equality flags into `msg_distinct`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_BLOCK_PACK_K**: `256` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; startup `IV`/`0^64` init `24` + two final 3-block hash IV/unpack/`PAD3`/digest-pack `140` = `164 <= 256` ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_DIGEST_EQ256**: `1` operation of `old_word_ram_primitive_caps.equal256` (`511` gates; final 256-bit digest equality check, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_VERIFY_BRANCH**: `2` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; branches on `msg_distinct` and digest equality, `program_enforced_limit` via `C_verify = 1`).
- **LINE_TARGET_VERIFY_H7**: `7` literal 52-round SHA-256 compressions (`target_compressions`, priced at `N = 92,145` gates each: `1` startup `IV_2 = Compress_52(IV, 0^64)` + `6` final verification compressions for complete 3-block `SHA256(M(a))` and `SHA256(M(b))`, `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`P_F >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** Under fresh uniform random 256-bit base seed `S_0`, the fixed target walk map `f(x) = Z_52(x) = Phi_52^{-1}(RawComp_52(IV_2, W[0..7] || x))` has total variation distance at most `delta_TV = 0.0005` from an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256` on the coarse walk summary (first repeat timing, non-seed cross-trail repeat, post-repeat DP tail distance, other-lane tail repeats, trail lengths, speculative-batch/Tier-1/DP counts, colliding bucket load, and 47-bit false tag matches).
- **Cryptanalytic Context & Independence:** Because `Z_52(x)` executes `44` active nonlinear SHA-256 rounds (rounds `8..51`, strictly beyond the best known 31–39 round practical/semi-free-start SHA-256 collision attacks and well past full 256-bit diffusion reached by round `12`), the induced map `x -> Z_52(x)` exhibits no known structural distinguishers on counter-salted starts `S_0 + trail_id` or 113-bit zero-suffix DP predicates; `bkt` (bits `113..121`) and `tag` (bits `122..168`) are bit-disjoint from the DP predicate (bits `0..112`).
- **Evidence & Scope:** Supported empirically at reduced 10-bit output width by `experiment:sha256-r52-peeled-optdag-spec-mask10` (`256` organizer-seeded 96-step walks iterating `x <- Z_52(x)`, verifying bit-exact `Phi_52(Z_52(x)) == RawComp_52`, `Phi_52^{-1}(RawComp_52) == Z_52(x)`, 8-lane bit-sliced equivalence, and speculative-vs-stepwise hard-cap equivalence). Extrapolating from 10-bit short walks to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Adaptive Fresh-vs-Repeated Query Decomposition:** Under lazy sampling of ideal `F`, every step evaluating a previously unqueried input draws an independent uniform 256-bit output; repeated inputs occur only after a repeat event. Outside `F_tail_2nd U F_other_2rep` (`Pr <= 2.45e-4`), at most 2 non-fresh lanes exist before the colliding DP is recorded and no second repeat occurs on those tails, so every distinct fresh input is queried at most `3` times total (deterministically bounding total Tier-1 hits, flagged speculative batches, and DP insertions by `<= 3 * X_fresh` and `DP_total <= DP_fresh + 2`).
- **Score sensitivity:** Multiplicative collision-hazard deficit `(1 - eps)` adds `-0.5 * log2(1 - eps)` bits to `time_log2`: `+0.00725` bits (`eps = 0.01`), `+0.03700` bits (`eps = 0.05`), `+0.07600` bits (`eps = 0.10`), `+0.20752` bits (`eps = 0.25`).

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256`

Sampling `F` lazily in step-major order across `E = 8 * N_steps` evaluations with `M_0 = 8 * (N_steps - R_tail)`, `theta = 2^(-113)`, `R_tail = 8 * 2^113`, `L_max = 20 * 2^113`, `L_cap = L_max + 2^107`, and `BUCKETS = 512, WAYS = 128` gives:

1. First repeat lower bound (`tau <= M_0`): `Pr[tau <= M_0] >= 1 - exp(-M_0*(M_0 - 1)/2^257) >= 0.391850000000`.
2. Tail DP miss (`F_tail_dp`): `Pr[F_tail_dp] <= exp(-8) <= 3.354626279025e-4`.
3. Second repeat on colliding tail (`F_tail_2nd`): `Pr[F_tail_2nd] <= M_0 * R_tail / 2^256 <= 2.434888068545e-4`.
4. Two non-fresh repeats on other lanes during tail (`F_other_2rep`): `Pr[F_other_2rep] <= ((7 * R_tail * E) / 2^256)^2 / 2 <= 1.458221268734e-6`.
5. Any trail cut (`F_cut`): `Pr[F_cut] <= C_trails * exp(-20) <= 7.407992234406e-5`.
6. Same-trail repeat (`F_same`): `Pr[F_same] <= M_0 * L_cap / 2^256 <= 6.091975812120e-4`.
7. Seed hit (`F_seed`): `Pr[F_seed] <= M_0 * C_trails / 2^256 <= 1.053391139507e-34`.
8. DP cap overflow (`F_dp_ovf`): `Pr[Binomial(E, theta) >= C_dp - 2] <= 4.462029908923e-31`.
9. Tier-1 & speculative-batch cap overflow (`F_tier1_ovf`): `Pr[Binomial(E, 2^-32) >= C_tier1_fresh] <= 1.000000000000e-60` (outside `F_tail_2nd U F_other_2rep`, each distinct fresh state is evaluated at most 3 times total, so both total Tier-1 hits and total flagged batches are deterministically bounded by `3 * X_fresh <= C_spec = C_tier1`).
10. Speculative flagged-batch cap overflow (`F_spec_ovf`): `0` (deterministically implied by `X_fresh <= C_tier1_fresh` outside `F_tail_2nd U F_other_2rep`).
11. Bucket overflow (`F_bkt_ovf`): `Pr[Binomial(C_dp, 1/512) >= WAYS - 2 = 126] <= 3.053214894880e-9`.
12. False 47-bit tag match (`F_false_tag`): `Pr[F_false_tag] <= C_dp * WAYS * 2^-47 <= 3.174955054419e-8`.

Summing all ideal failure upper bounds plus `delta_TV = 0.0005` under `H1-random-function-model`:

- Total failure upper bound: `p_err_ub <= 0.001763721962`.
- **Certified collision success probability:** `P_F >= 0.391850000000 - 0.001763721962 = 0.390086278038 > 0.39`.

## Appendix A. Complete Exhibited Primitive-Op Algorithm Listing and Hard-Cap Enforcement

Every operation below uses exclusively listed `old_word_ram_primitive_caps`, width-specific `integer_caps_by_width` (widths 1, 8, 64, 128), or `addressed_memory_caps` (`META` at `width=256, address_bits=4` (16 aligned 256-bit words); `DP_TABLE` at `width=256, address_bits=14`). Every program-enforced limit is checked BEFORE executing the guarded body; the single cap-triggering halt entry is explicitly included in the ledger count (`C_spec + 1`, `C_tier1 + 1`, `C_dp + 1`, `C_cuts + 1`).

```text
# --- Unrolled Fixed-Register Bit-Plane Subroutines (Zero Runtime Plane Indexing) ---
proc zero_planes():                              # 256 load-immediate256
  R_out_0 <- load-immediate256(0); ...; R_out_255 <- load-immediate256(0)
proc save_planes():                              # 256 move256 (0 gates)
  S_save_0 <- move256(R_out_0); ...; S_save_255 <- move256(R_out_255)
proc restore_planes():                           # 256 move256 (0 gates)
  R_out_0 <- move256(S_save_0); ...; R_out_255 <- move256(S_save_255)
proc scatter_lane(l, x_val):                     # 2 + 256*5 = 1,282 ops (all old word-RAM)
  lane_bit <- variable-logical-shift256(1, l); clear_mask <- not256(lane_bit)
  # Unrolled b = 0..255: t0 <- fixed-shift256(x_val, -b); t1 <- and256(t0, 1); t2 <- variable-logical-shift256(t1, l); t3 <- and256(R_out_b, clear_mask); R_out_b <- or256(t3, t2)
proc extract_lane(l) -> y_val:                   # 1 + 256*4 = 1,025 ops (all old word-RAM)
  y_val <- load-immediate256(0)
  # Unrolled b = 0..255: t0 <- variable-logical-shift256(R_out_b, -l); t1 <- and256(t0, 1); t2 <- fixed-shift256(t1, +b); y_val <- or256(y_val, t2)

proc main():
  # Startup IV/0^64 init (24 load-immediate256 in final_block_pack_K) + 1 literal target_compression:
  IV_0..IV_7 <- load-immediate256(SHA256_IV[0..7]); B1_0..B1_15 <- load-immediate256(0)
  IV_2 <- Compress_52(IV_0..IV_7, B1_0..B1_15)
  # Inline unrolled invert_prefix_8steps(IV_2) (8 * 53 = 424 old word-RAM ops in startup_and_output_K; total 60,185 <= 131,072):
  # Init working state (ra..rh) <- IV_2 (8 move256); for fixed i = 0..7 (unrolled):
  #   32-bit ROR(x, k) = or256(and256(fixed-shift256(x, -k), 0xFFFFFFFF), and256(fixed-shift256(x, +(32-k)), 0xFFFFFFFF)) (4 ops)
  #   s0 <- xor256(xor256(ROR(ra, 2), ROR(ra, 13)), ROR(ra, 22)) (14 ops); maj <- xor256(rb, and256(xor256(ra, rb), xor256(rb, rc))) (4 ops)
  #   t2 <- and256(add-mod-2^256(s0, maj), 0xFFFFFFFF) (2 ops); t1 <- and256(subtract-mod-2^256(0, rd if i>=4 else t2), 0xFFFFFFFF) (2 ops)
  #   s1 <- xor256(xor256(ROR(re, 6), ROR(re, 11)), ROR(re, 25)) (14 ops); ch <- xor256(rg, and256(re, xor256(rf, rg))) (3 ops)
  #   W_i <- and256(subtract-mod-2^256(subtract-mod-2^256(subtract-mod-2^256(subtract-mod-2^256(t1, rh), s1), ch), K_i), 0xFFFFFFFF) (6 ops)
  #   ra_n <- and256(add-mod-2^256(t1, t2), 0xFFFFFFFF); re_n <- and256(add-mod-2^256(rd, t1), 0xFFFFFFFF); shift (ra..rh) via 6 move256 (8 ops)
  S_0 <- independent-uniform-random256(); zero_planes()
  for idx = 0 .. 16383: DP_TABLE[idx] <- write(0)
  for l = 0 .. 7: x_l <- add-mod-2^256(S_0, l); scatter_lane(l, x_l); META[l] <- write(l); META[8 + l] <- write(0)
  next_trail_id <- 8; spec_cnt <- 0; tier1_cnt <- 0; dp_cnt <- 0; cut_cnt <- 0; verify_cnt <- 0

  for outer = 0 .. N_outer - 1:
    for j = 0 .. 2^54 - 1:                       # N_batches_inner = 2^54 (uint64: add[64], unsigned_compare[64], conditional-branch256)
      save_planes()                              # 256 move256 (0 gates)
      t1_acc <- load-immediate256(0); b <- load-immediate256(0)
      # Speculative 256-step inner batch (zero Tier-1 branches inside hot loop!):
      do:
        exec_step_dag_8lanes()                   # G_XOR xor[8], G_AND and[8], G_OR or[8], G_NOT not[8]
        t1_or  <- OR_tree_32(R_out_0 .. R_out_31)  # 31 or[8]
        t1_hit <- not[8](t1_or)                    # 1 not[8]
        t1_acc <- or[8](t1_acc, t1_hit)            # 1 or[8]
        b <- add[8](b, 1)
      while not_equal[8](b, 0)                   # 1 not_equal[8] + 1 conditional-branch256
      if not_equal[8](t1_acc, 0):                # 1 not_equal[8] + 1 conditional-branch256 (batch boundary)
        # --- Flagged-Batch Replay (hard-capped at C_spec batches) ---
        spec_cnt <- add[128](spec_cnt, 1)
        if unsigned_compare[128](C_spec, spec_cnt): HALT
        restore_planes(); rb <- load-immediate256(0)
        do:
          exec_step_dag_8lanes()
          t1_or <- OR_tree_32(R_out_0 .. R_out_31); t1_hit <- not[8](t1_or)
          if not_equal[8](t1_hit, 0):
            # --- Tier-1 Handler (hard-capped at C_tier1 entries) ---
            tier1_cnt <- add[128](tier1_cnt, 1)
            if unsigned_compare[128](C_tier1, tier1_cnt): HALT
            dp_or <- OR_tree_81(t1_or, R_out_32 .. R_out_112); dp_hit <- not[8](dp_or)
            if not_equal[8](dp_hit, 0):
              # --- DP Handler (hard-capped at C_dp entries; exact 5,246 <= 16,384 ops at K) ---
              for l = 0 .. 7:
                if ((dp_hit >> l) & 1) != 0:
                  dp_cnt <- add-mod-2^256(dp_cnt, 1)
                  if unsigned-order256(C_dp, dp_cnt): HALT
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
                    verify_cnt <- add-mod-2^256(verify_cnt, 1)
                    if unsigned-order256(C_verify, verify_cnt): HALT
                    recovery_replay_and_verify(slot_id, cur_id)
                  if conditional-branch256(found_empty):
                    new_slot <- or256(or256(fixed-shift256(1, +63), fixed-shift256(cur_id, +47)), tag)
                    clr_mask <- not256(variable-logical-shift256(0xFFFFFFFFFFFFFFFF, sh_empty))
                    ins_val <- variable-logical-shift256(new_slot, sh_empty)
                    W_new <- or256(and256(W_empty_val, clr_mask), ins_val)
                    write_DP_TABLE(or256(fixed-shift256(bkt, +5), w_empty), W_new)
                  if unsigned-order256(next_trail_id, C_trails) == 0: HALT
                  x_new <- add-mod-2^256(S_0, next_trail_id); scatter_lane(l, x_new)
                  write_META(l, next_trail_id); write_META(8 + l, outer); next_trail_id <- add-mod-2^256(next_trail_id, 1)
          rb <- add[8](rb, 1)
        while not_equal[8](rb, 0)
    if ((outer + 1) & (2^45 - 1)) == 0:
      for l = 0 .. 7:
        st_ep <- read_META(8 + l)
        if unsigned-order256(E_max_epochs - 1, subtract-mod-2^256(outer + 1, st_ep)):
          cut_cnt <- add-mod-2^256(cut_cnt, 1)
          if unsigned-order256(C_cuts, cut_cnt): HALT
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
  # 1. Materialize 128-byte messages M(a) = 0^64 || W[0..7] || a and M(b) = 0^64 || W[0..7] || b into 4 fixed 256-bit output registers each (8 ops in startup_and_output_K):
  Ma_0 <- load-immediate256(0); Ma_1 <- load-immediate256(0); Ma_2 <- move256(W07_reg); Ma_3 <- move256(a)
  Mb_0 <- load-immediate256(0); Mb_1 <- load-immediate256(0); Mb_2 <- move256(W07_reg); Mb_3 <- move256(b)
  # 2. Verify M(a) != M(b) (4 equal256 in final_msg_eq256 + 4 ops <= 8 in final_msg_comb_K + 1 branch in final_verify_branch):
  eq0 <- equal256(Ma_0, Mb_0); eq1 <- equal256(Ma_1, Mb_1); eq2 <- equal256(Ma_2, Mb_2); eq3 <- equal256(Ma_3, Mb_3)
  eq01 <- and256(eq0, eq1); eq23 <- and256(eq2, eq3); all_eq <- and256(eq01, eq23); msg_distinct <- xor256(all_eq, 1)
  if conditional-branch256(all_eq): HALT
  # 3. Complete 3-block 52-round SHA-256 verification from standard IV on M(a) and M(b) (204 <= 256 ops in final_block_pack_K + 6 literal Compress_52 in target_compressions):
  #    Per message m in {M(a), M(b)} (102 old word-RAM ops/hash): init 8 IV words (8 load-immediate256),
  #    unpack 16 Block-1 words from (m_0, m_1) (16 fixed-shift256 + 16 and256 = 32 ops), apply literal Compress_52 (1 target_compression, includes standard FIPS 180-4 8-word feed-forward),
  #    unpack 16 Block-2 words from (m_2, m_3) (16 fixed-shift256 + 16 and256 = 32 ops), apply literal Compress_52 (1 target_compression, includes feed-forward),
  #    form PAD3 = (0x80000000, 0..0, 1024) (16 load-immediate256), apply literal Compress_52 (1 target_compression, includes feed-forward),
  #    pack the 8 output 32-bit digest words into 256-bit register D_m (7 fixed-shift256 + 7 or256 = 14 ops).
  # 4. Compare 256-bit digests and expose verified collision pair on designated output registers (final_digest_eq256 + final_verify_branch):
  dig_eq <- equal256(D_a, D_b); if conditional-branch256(dig_eq): out_valid <- move256(dig_eq); HALT  # Output-wire convention: fixed output registers (out_valid, Ma_0..Ma_3, Mb_0..Mb_3) are already materialized in registers (charged in startup_and_output_K) and read directly as designated output wires upon HALT (0 extra gates; move256 has cap 0).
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

<!-- archive-nonce: r52-retry-2 -->

<!-- archive-nonce: r52-retry-3 -->
