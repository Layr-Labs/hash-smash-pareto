# 8-Round SHA3-256 Ordinary Collision under `collision-gates-v3`: Fixed-Zero-First-Block `CL5-Z8` (`36,180` Gates/Step), `L = 8` Speculative `B = 256` Batching, and `512x128` DP Table (`memory_log2_bytes = 20`)

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `sha3-256-r8-prefix-v1` (8-round prefix FIPS 202 SHA3-256 from all-zero state, rate `136` bytes, `0x06` suffix and `pad10*1`, complete 256-bit squeeze, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 44,480` canonical gates per complete 32-byte 8-round SHA3-256 hash; numerator permutation price `N = 51,200` per arbitrary 8-round Keccak-f[1600] permutation; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm enhanced with a deterministic 2-round algebraic linearization (`CL5-Z8`) of the second-block absorption and `L = 8, B = 256` speculative batching (no collision-finding cryptanalysis across all 8 rounds), achieving a self-contained `collision-gates-v3` bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero search preprocessing and zero nonuniform advice (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "sha3-256-r8-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-search 271-byte two-block `CL5-Z8` injective domain (`0^136 || M_2(x)`):** Fix Block 1 to `M_1 = 0^136` and evaluate `S_1 = Keccak_8(0^200)` once at startup (`target_compressions`, `H = 5`). Map `x = (v_0, v_1, v_2, w_3) in ({0,1}^64)^4` linearly in closed form to `B_0(x)` whose inverse `(pi o rho o theta_0)^(-1)(B_0(x)) ^ S_1` preserves all 8 capacity lanes `S_1[17..24]` and sets byte 135 of Block 2 to `0x86`, yielding valid 271-byte message `M(x) = 0^136 || M_2(x)` with unconditional strict injectivity (`decode_x_from_msg271(M(x)) == x`).

## 2. Exact `36,180`-Gate Straight-Line Boolean Step Circuit (`CL5-Z8` for `r = 8`)

From `S_1 = Keccak_8(0^200)`, define the active 8-slice window `Z_act = {58,59,60,61,62,63,0,1}` and frozen 56-slice complement `Z_frz = {2..57}`:
1. **Column-4 linearization & free `D_0` flips:** Initialize `D_0[x] = ~S_1[20 + x]` so `B_0[4, y] = 1` on every slice. Using bits of `D_0[1..4]` whose `B_0[4, *]` images land exclusively inside `Z_act`, set `D_0[1][56..63] = (S_1[16] ^ (0x86 << 56))[56..63]` (forcing the `0x86` padding byte in `B_0[3, 1][37..44]` to `0` identically) and zero 22 frozen capacity bits in `B_0[3, 0/2/3]`. Flip `D_0[0][40]` (image at slice `58 in Z_act`) if `popcount(XOR_x D_0[x])` is odd, guaranteeing unique invertibility of `theta_0` for `C_0[0..4]`.
2. **Clustered 8-slice embedding & acyclic recurrence:** Place `v_0, v_1, v_2` into `B_0[2, 0..2]` (`192` bits), 56 bits of `w_3` into `B_0[1, 0..4]` and `B_0[3, 1/4]` strictly on `Z_act` (0 on `Z_frz`), and the top 8 bits of `w_3` into `v_3[6..13]`. Imposing all-ones constant Round-1 column parity targets `C_1[2] = 2^64 - 1` (all 64 slices) and `C_1[0][Z_frz] = 1` (56 frozen slices) yields `v_4` in closed form and reduces `v_3` on `Z_frz` to the acyclic 8-path recurrence `v_3[(z+9) mod 64] ^ v_3[(z+12) mod 64] = rhs[z]` (`z = 2..57`), solved in 56 XOR gates with 0 AND gates. Finally `C_0[0..4]` determines `B_0[0, 0..4]` directly in closed form.
3. **Collapsed Round 0 and Round 1:** Because `B_0[4, y] = 1` and `B_0[1, y] = 0` on `Z_frz`, Round-0 `chi_0` uses only 96 ANDs (strictly on `Z_act`), `C_1[2]` is identically constant across all 64 slices, and `C_1[0]` is identically constant across all 56 frozen slices, collapsing Round-1 `theta_1` and Round-1 `chi_1`. Rounds `2..6` execute standard Keccak-f[1600] rounds with exact constant and De Morgan `(~u)&(~v) = ~(u|v)` reductions; Round `7` retains only the 4-lane 256-bit squeeze cone (`lanes[0..3]`).

The deterministic circuit builder exhibited verbatim in `experiments/sha3_r8_spec_exp.py` (SHA-256 `f7c5d19adfd04fc183ced7e2bb7aa441310ba7fe956d6aff9d45986177183b13`) derives `(S_1, D_0, C_0)` from `M_1 = 0^136`, constructs this straight-line DAG using exact FIPS 202 `ROUND_CONSTANTS[:8]`, verifies strict injectivity (`decode_x_from_msg271(M(x)) == x`) and 8-lane bit-sliced equivalence against independent 8-round prefix SHA3-256 on `0^136 || M_2(x)`, and yields the exact live gate and register census:

- **EXACT_STEP_XOR**: `27501` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `6533` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `2146` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `4494` unary NOT operations per evaluation (cap `0`).
- **EXACT_STEP_TOTAL**: `36180` two-input Boolean gates per evaluation (`27501 + 6533 + 2146`, `-8300` gates / `-18.66%` below `D = 44,480`), with exact linear-scan peak register file `PEAK_REGS = 2049` bit-planes.

At parallel bit-sliced width `L = 8`, each gate executes as an 8-bit bitwise op (`integer_caps_by_width[8]`), costing `8 * 36,180 = 289,440` gates per 8-lane step (`36,180` gates/eval). In recovery, the same fixed straight-line DAG runs at scalar width `1`.

## 3. Complete Algorithm, `L = 8` Speculative `B = 256` Batching, Hard Limits, and Data Structures

### 3.1 Exact Parameters and Hard Caps

- Parallel lanes: `L = 8`, speculative batch length: `B = 256` steps/batch.
- Distinguished-point predicate `DP(y)`: lowest `d = 113` bits of `y` are zero (`theta = 2^(-113)`).
- Tier-1 prefilter `T1(y)`: lowest `k_1 = 32` bits of `y` are zero (`2^(-32)`).
- Inner batch loop per epoch: `N_batches_inner = 2^54 = 18014398509481984` batches (`= 2^62` parallel steps/epoch; fits in `uint64`).
- Outer epoch count: `N_outer = 9216761442056774656` (`< 2^64`). Total batches: `N_batches = 166034413584038582803283680379797504`, total steps: `N_steps = 42504809877513877197640622177228161024`, total evals: `E = 340038479020111017581124977417825288192`.
- Tail reserve: `R_tail = 8 * 2^113 = 83076749736557242056487941267521536`, prefix budget `M_0 = L * (N_steps - R_tail) = 339373865022218559644673073887685115904`.
- Trail cut threshold: `L_max = 20 * 2^113 = 207691874341393105141219853168803840` (`E_max_epochs = 45035996273704960`), cut checks every `2^45` outer epochs (`N_cut_epochs = 261957`), hard max length `L_cap = L_max + 2^107 = 207854133618222318504611431179091968`.
- Hard caps: `C_spec = C_tier1 = 3 * C_tier1_fresh = 238701704481065906120252753559`, `C_dp = 34909`, `C_cuts = 1024`, `C_trails = 35941` (`< 65,536`), `C_verify = 1`.
- Unified `META[0..15]` (`16 = 2^4` aligned 256-bit words = `512` B; `address_bits = 4, width = 256`; each aligned 256-bit word stores one 64-bit entry zero-padded in bits `0..63`: `META[l] = trail_id[l]` and `META[8 + l] = start_epoch[l]` for `l in 0..7`); `512x128` DP table (`BUCKETS = 512`, `WAYS = 128`, `65,536` 64-bit slots = `524,288 B` = `16,384 = 2^14` aligned 256-bit words, `address_bits = 14, width = 256`; `bkt = (y >> 113) & 0x1FF`, `tag = (y >> 122) & (2^47 - 1)`).

### 3.2 Exact Speculative Batching Equivalence and Hard Halts

Each 256-step batch snapshots `S_save_0..255 <- R_out_0..255` (`256` `move256`, cap `0`), runs 256 8-lane steps with an 8-bit wrapping counter while accumulating `t1_acc |= t1_hit` (`31 + 1 = 32` `or[8]`), and only replays from `S_save` when `t1_acc != 0` (hard-capped at `C_spec = 3 * C_tier1_fresh`). Outside `F_tail_2nd U F_other_2rep`, at most 2 non-fresh lanes exist and no second repeat occurs before the colliding DP is recorded, so every distinct fresh state is evaluated at most 3 times total; hence both total Tier-1 hits and total flagged batches are unconditionally bounded by `3 * X_fresh <= C_spec = C_tier1`. Execution is bit-for-bit identical to stepwise execution on every non-halting path (verified by `verify_control_flow_and_caps()`), and all startup, output encoding, and final verification primitives are exhibited inline in Appendix A.

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

- DP table (`512x128`, `16,384` aligned 256-bit words): `524288` B; step circuit: `144720` B; NOT encoding: `17976` B; 8-bit planes (`2049 * 1`): `2049` B; snapshot `S_save` (`256 * 1`): `256` B; `META[0..15]` (`16` aligned 256-bit words): `512` B; unrolled routines: `16384` B; control/scalar/outputs: `16384` B.
- **Total peak memory:** `722569` B `<= 1,048,576` B (`326007` B spare headroom; `memory_log2_bytes = 20`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`.

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

- **LINE_STEP_XOR8**: `42504809877513877197640622177228161024 * 27501` operations of `integer_caps_by_width[8].xor` (`8` gates each; `worst_case`).
- **LINE_STEP_AND8**: `42504809877513877197640622177228161024 * 6533` operations of `integer_caps_by_width[8].and` (`8` gates each; `worst_case`).
- **LINE_STEP_OR8**: `42504809877513877197640622177228161024 * 2146` operations of `integer_caps_by_width[8].or` (`8` gates each; `worst_case`).
- **LINE_STEP_NOT8**: `42504809877513877197640622177228161024 * 4494` operations of `integer_caps_by_width[8].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_OR8**: `42504809877513877197640622177228161024 * 32` operations of `integer_caps_by_width[8].or` (`8` gates each; 31 ORs + accumulator OR, `worst_case`).
- **LINE_TIER1_NOT8**: `42504809877513877197640622177228161024 * 1` operations of `integer_caps_by_width[8].not` (`0` gates each; `worst_case`).
- **LINE_SPEC_LOOP_ADD8**: `42504809877513877197640622177228161024 * 1` operations of `integer_caps_by_width[8].add` (`34` gates each; `worst_case`).
- **LINE_SPEC_LOOP_NEQ8**: `42504809877513877197640622177228161024 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `worst_case`).
- **LINE_SPEC_LOOP_BRANCH**: `42504809877513877197640622177228161024 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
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
- **LINE_SPEC_STEP_XOR8**: `61107636347152871966784704911104 * 27501` operations of `integer_caps_by_width[8].xor` (`8` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_AND8**: `61107636347152871966784704911104 * 6533` operations of `integer_caps_by_width[8].and` (`8` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_OR8**: `61107636347152871966784704911104 * 2146` operations of `integer_caps_by_width[8].or` (`8` gates each; `program_enforced_limit`).
- **LINE_SPEC_STEP_NOT8**: `61107636347152871966784704911104 * 4494` operations of `integer_caps_by_width[8].not` (`0` gates each; `program_enforced_limit`).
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
- **LINE_T1_HANDLER_OR8**: `238701704481065906120252753559 * 81` operations of `integer_caps_by_width[8].or` (`8` gates each; remaining `81` bits `R_out_32..112`, `program_enforced_limit`).
- **LINE_T1_HANDLER_NOT8**: `238701704481065906120252753559 * 1` operations of `integer_caps_by_width[8].not` (`0` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_NEQ8**: `238701704481065906120252753559 * 1` operations of `integer_caps_by_width[8].not_equal` (`15` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_ADD128**: `238701704481065906120252753560` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_CMP128**: `238701704481065906120252753560` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_T1_HANDLER_BRANCH**: `477403408962131812240505507119` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_DP_TABLE_READ**: `34909 * 32` aligned bucket word reads at `addressed_memory_caps.read(width=256, address_bits=14)` (`12,582,144` gates each; `program_enforced_limit`).
- **LINE_DP_TABLE_WRITE**: `34909 * 1` aligned table word writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `program_enforced_limit`).
- **LINE_DP_META_READ**: `34909 * 2` aligned 256-bit lane metadata reads at `addressed_memory_caps.read(width=256, address_bits=4)` (`11,520` gates each; `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `34909 * 2` aligned 256-bit lane metadata writes at `addressed_memory_caps.write(width=256, address_bits=4)` (`12,318` gates each; `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(34909 + 1) * 16384` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; complete inline old word-RAM primitive decomposition per DP exhibited in Appendix A with ZERO opaque helpers and ZERO runtime plane indexing: 8-lane scan `56` + `dp_cnt` cap check `3` + unrolled `extract_lane` `1,025` + bucket/tag `5` + scan state inits `6` + inline 32-word x 4-lane bucket scan `32 * (2 + 4 * 21 + 3) = 2,848` + match/verify cap check `5` + inline empty-slot bit-merge `12` + unrolled `scatter_lane` restart `1,286` = `5,246 <= 16,384` purely non-memory old word-RAM ops, plus the single cap-triggering halt entry prefix, `program_enforced_limit`).
- **LINE_REC_XOR1**: `831416534472889274018445724716367872 * 27501` operations of `integer_caps_by_width[1].xor` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_AND1**: `831416534472889274018445724716367872 * 6533` operations of `integer_caps_by_width[1].and` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_OR1**: `831416534472889274018445724716367872 * 2146` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_NOT1**: `831416534472889274018445724716367872 * 4494` operations of `integer_caps_by_width[1].not` (`0` gates each; `program_enforced_limit`).
- **LINE_REC_DP_OR1**: `831416534472889274018445724716367872 * 112` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_DP_EQ1**: `831416534472889274018445724716367872 * 1` operations of `integer_caps_by_width[1].equal` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_EQ256**: `831416534472889274018445724716367872 * 2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit`).
- **LINE_REC_ADD128**: `831416534472889274018445724716367872 * 2` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_REC_CMP128**: `1662833068945778548036891449432735748` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_REC_BRANCH**: `3325666137891557096073782898865471492` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_REC_SETUP_K**: `256` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; exact 18-op inline primitive body exhibited in Appendix A: `2` `add-mod-2^256` reconstructing `a_0 = S_0 + id_1, b_0 = S_0 + id_2`, `4` `move256` saving/restoring starts, `4` `load-immediate256` zeroing `len_1, len_2, step_i, step_j`, `1` `unsigned-order256` comparing `len_1 < len_2`, `1` `conditional-branch256`, `3` `move256` optional swap, `1` `subtract-mod-2^256` computing `diff = |len_1 - len_2|`, `1` `move256` setting `lim = min(len_1, len_2)`, `1` `not-equal256` checking `a != b` = `18 <= 256` purely non-memory old word-RAM ops, `worst_case`).
- **LINE_STARTUP_TABLE_ZERO**: `16384` aligned table zero-writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `exact`).
- **LINE_STARTUP_META_WRITE**: `16` initial aligned 256-bit lane metadata writes (`META[0..15]`) at `addressed_memory_caps.write(width=256, address_bits=4)` (`12,318` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `131072` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; complete unrolled old word-RAM primitive decomposition over compile-time-fixed registers with ZERO runtime plane indexing: (a) deterministic `CL5-Z8` constant derivation from `S_1` (`695` exact ops): `D_0[0..4] = ~S_1[20..24]` (`5` `not256`), `pad_mask` merge on `D_0[1]` (`1` `fixed-shift256` + `1` `xor256` + `2` `and256` + `1` `or256` = `5` ops), 3 capacity-mask merges on `D_0[2..4]` (`3 * 4 = 12` `and256`/`or256` ops), parity popcount & conditional `D_0[0]` bit-40 flip (`4` `xor256` + `64` unrolled shift/mask/xor bit reductions `64 * 4 = 256` ops + `1` `equal256` + `1` `conditional-branch256` + `1` `xor256` = `263` ops), `solve_theta_inv(D_0)` `rhs` (`4` `fixed-rotate256` + `4` `xor256` = `8` ops), `63` unrolled `+5 mod 64` recurrence steps (`63 * 6 = 378` ops: `2` `fixed-shift256`, `xor256`, `and256`, `fixed-shift256`, `or256`), `C_0[1..4]` (`4` `xor256` + `4` `fixed-rotate256` = `8` ops), `B4_c[0..4]` (`5` `xor256` + `5` `fixed-rotate256` = `10` ops), and `B3_c[0/2/3]` (`3` `xor256` + `3` `fixed-rotate256` = `6` ops); (b) `S_0` draw (`1` `independent-uniform-random256`) + `6` counter inits (`6` `load-immediate256`) + `256` unrolled `load-immediate256` zeroing `R_out_0 .. R_out_255` (`263` ops); (c) DP-table zeroing loop control (`3 * 16384 + 2 = 49154` ops: `add-mod-2^256`, `unsigned-order256`, `conditional-branch256`); (d) `8` lane seed adds (`16` ops: `add-mod-2^256`, `load-immediate256`); (e) `8` calls to unrolled fixed-destination `scatter_lane(l, x_l)` (`8 * 1,282 = 10,256` ops: `variable-logical-shift256`, `not256`, `fixed-shift256`, `and256`, `or256`); (f) 8-lane loop control (`8 * 4 + 2 = 34` ops); (g) output `CL5-Z8` encoding & packing of both 271-byte messages `M(a), M(b)` (`2 * 612 = 1,224` exact ops, each message fully unrolled over fixed registers: unpack `v_0..v_2, w_3` `8` ops [`4` `fixed-shift256`, `4` `and256`], scatter 7 active bytes + `seed8` `40` ops [`fixed-shift256`, `and256`, `or256`], `k2_sum` `15` ops [`5` `not256`, `5` `and256`, `5` `xor256`], `rhs` `53` ops [`fixed-rotate256`, `xor256`], `56` unrolled BFS edges for `v_3` `56 * 6 = 336` ops [`2` `fixed-shift256`, `xor256`, `and256`, `fixed-shift256`, `or256`], `v_4` `4` `xor256`, `B0_0[0..4]` `45` ops [`fixed-rotate256`, `xor256`], 17 rate lanes `M2_lanes[0..16]` `51` ops [`17` `fixed-rotate256`, `34` `xor256`], pack `0^136 || M_2` into 9 aligned 256-bit word registers `60` ops [`9` `load-immediate256`, `17 * 3 = 51` `fixed-shift256`/`and256`/`or256`]); exact total `= 61642 <= 131,072` purely non-memory old word-RAM ops, `worst_case`).
- **LINE_FINAL_MSG_EQ256**: `9` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; unrolled wordwise comparison of all `ceil(271 / 32) = 9` fixed 256-bit registers holding the materialized 271-byte messages `M(a)` and `M(b)` [top 17 bytes of word 8 zero-padded] to verify `M(a) != M(b)`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_MSG_COMB_K**: `16` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; `8` `and256` ops combining the 9 word-equality flags into `all_equal` + `1` `xor256` computing 1-bit `msg_distinct = xor256(all_equal, 1)` = `9 <= 16` ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_SPONGE_ABSORB_K**: `256` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; complete unrolled non-permutation sponge padding, state formation, absorption, and squeeze-packing work for both final verified 271-byte hashes `SHA3_256(M(a))` and `SHA3_256(M(b))` plus startup `S_1` zero-state init: startup `25` `load-immediate256` zeroing 25 fixed 64-bit sponge lane registers for `Keccak_8(0^200)` + per verified message: `25` `load-immediate256` zeroing the initial sponge state, `17` `xor256` absorbing Block 1 (`0^136`) before the Block-1 permutation, `3` ops (`load-immediate256`, `fixed-shift256`, `or256`) appending `pad10*1` suffix byte `0x86` at byte 135 of Block 2, `34` ops (`17` `fixed-shift256` + `17` `and256`) unpacking the 17 padded Block-2 rate lanes from the 9 fixed 256-bit message registers, `17` `xor256` absorbing the 17 padded Block-2 lanes into the post-Block-1 chaining state before the Block-2 permutation, and `6` ops (`3` `fixed-shift256` + `3` `or256`) packing the 4 squeezed 64-bit digest lanes into one 256-bit digest register = `102` ops/hash; exact total `25 + 2 * 102 = 229 <= 256` purely non-memory old word-RAM ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_DIGEST_EQ256**: `1` operation of `old_word_ram_primitive_caps.equal256` (`511` gates; explicitly comparing the two 256-bit target digests returned by the final verification permutations for equality, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_VERIFY_BRANCH**: `2` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `1` branch checking `msg_distinct` for `M(a) != M(b)` + `1` branch checking 256-bit digest equality to output `(M(a), M(b))` and `HALT`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_TARGET_VERIFY_H5**: `5` literal 8-round Keccak-f[1600] permutations (`target_compressions`, priced at `N = 51,200` gates each: `1` permutation at startup computing `S_1 = Keccak_8(0^200)` plus `4` permutations at final verification computing complete 2-block `SHA3_256(0^136 || M_2(a))` and `SHA3_256(0^136 || M_2(b))` from all-zero IV, with all non-permutation sponge initialization, padding, rate absorption, squeeze packing, message distinctness, and digest equality explicitly charged in `final_sponge_absorb_K`, `final_msg_eq256`, `final_msg_comb_K`, `final_digest_eq256`, and `final_verify_branch`; `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`P_F >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** Under fresh uniform random 256-bit base seed `S_0`, `f(x) = SHA3_256(0^136 || M_2(x))` has total variation distance at most `delta_TV = 0.0005` from an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256` on the coarse walk summary.
- **Evidence & Scope:** Supported empirically at reduced 10-bit output width by `experiment:sha3-r8-cl5z8-spec-mask10` (`256` organizer-seeded 96-step walks). Extrapolating to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Score sensitivity:** Multiplicative collision-hazard deficit `(1 - eps)` adds `-0.5 * log2(1 - eps)` bits: `+0.00725` (`eps = 0.01`), `+0.03700` (`eps = 0.05`), `+0.07600` (`eps = 0.10`), `+0.20752` (`eps = 0.25`).

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256`

Sampling `F` lazily in step-major order across `E = 8 * N_steps` evaluations with `M_0 = 8 * (N_steps - R_tail)`, `theta = 2^(-113)`, `R_tail = 8 * 2^113`, `L_max = 20 * 2^113`, `L_cap = L_max + 2^107`, and `BUCKETS = 512, WAYS = 128` gives:

1. First repeat lower bound (`tau <= M_0`): `Pr[tau <= M_0] >= 1 - exp(-M_0*(M_0 - 1)/2^257) >= 0.391850000000`.
2. Tail DP miss (`F_tail_dp`): `Pr[F_tail_dp] <= exp(-8) <= 3.354626279025e-4`.
3. Second repeat on colliding tail (`F_tail_2nd`): `Pr[F_tail_2nd] <= M_0 * R_tail / 2^256 <= 2.434888068545e-4`.
4. Two non-fresh repeats on other lanes during tail (`F_other_2rep`): `Pr[F_other_2rep] <= ((7 * R_tail * E) / 2^256)^2 / 2 <= 1.458221268734e-6`. Outside `F_tail_2nd U F_other_2rep`, at most `2` non-fresh lanes exist and no second repeat occurs before the colliding DP is recorded, so every distinct fresh state is evaluated at most `3` times total.
5. Any trail cut (`F_cut`, `L_max = 20 * 2^113`): `Pr[F_cut] <= C_trails * exp(-20) <= 7.407992234406e-5`.
6. Same-trail repeat (`F_same`): `Pr[F_same] <= M_0 * L_cap / 2^256 <= 6.091975812120e-4`.
7. Seed hit (`F_seed`): `Pr[F_seed] <= M_0 * C_trails / 2^256 <= 1.053391139507e-34`.
8. DP cap overflow (`F_dp_ovf`): `Pr[Binomial(E, theta) >= C_dp - 2] <= 4.462029908923e-31`.
9. Tier-1 & speculative-batch cap overflow (`F_tier1_ovf`, `F_spec_ovf`): `Pr[Binomial(E, 2^-32) >= C_tier1_fresh] <= 1.000000000000e-60`. Outside `F_tail_2nd U F_other_2rep`, every fresh state is evaluated `<= 3` times total and each flagged batch has `>= 1` Tier-1 hit, so both total Tier-1 hits and total flagged batches are deterministically `<= 3 * X_fresh <= C_spec = C_tier1`.
10. Bucket overflow (`F_bkt_ovf`): `Pr[Binomial(C_dp, 1/512) >= WAYS - 2 = 126] <= 3.053214894880e-9`.
11. False 47-bit tag match (`F_false_tag`): `Pr[F_false_tag] <= C_dp * WAYS * 2^-47 <= 3.174955054419e-8`.

Summing all ideal failure upper bounds plus `delta_TV = 0.0005` under `H1-random-function-model`:

- Total failure upper bound: `p_err_ub <= 0.001763721962`.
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
  # 1. Startup (target_compressions[1], final_sponge_absorb_K, startup_table_zero, startup_meta_write, startup_and_output_K)
  # Zero 25 fixed 64-bit sponge lane registers (25 load-immediate256 in final_sponge_absorb_K) and apply 1 literal Keccak_8 permutation:
  S_1 <- Keccak_8(0^200)
  # Inline derive_CL5Z8_constants(S_1) (695 unrolled old word-RAM ops in startup_and_output_K, zero runtime indexing):
  #   D_0[0..4] <- not256(S_1[20..24]) (5 ops); pad_mask merge on D_0[1] (5 ops: fixed-shift256, xor256, 2 and256, or256);
  #   3 capacity-mask merges on D_0[2..4] (12 ops: and256/or256); parity popcount over D_0[0..4] + conditional D_0[0] bit-40 flip (263 ops);
  #   solve_theta_inv(D_0) rhs (8 ops) + 63 unrolled +5 mod 64 recurrence steps for C_0[0] (378 ops) + C_0[1..4] (8 ops);
  #   B4_c[0..4] (10 ops: xor256, fixed-rotate256); B3_c[0,2,3] (6 ops: xor256, fixed-rotate256). Total = 695 ops.
  S_0 <- independent-uniform-random256(); zero_planes()
  for idx = 0 .. 16383: DP_TABLE[idx] <- write(0)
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
  # 1. Materialize 271-byte messages M(a) = 0^136 || M_2(a) and M(b) = 0^136 || M_2(b) into 9 fixed 256-bit word registers each
  #    (inline unrolled encode_cl5z8_msg271: 2 * 612 = 1,224 old word-RAM ops in startup_and_output_K:
  #     per message: unpack v0..v2, w3 [8 ops], scatter 7 active bytes + seed8 [40 ops], k2_sum [15 ops], rhs [53 ops],
  #     56 unrolled BFS edges for v3 [336 ops], v4 [4 ops], B0_0[0..4] [45 ops], 17 rate lanes M2_lanes[0..16] [51 ops],
  #     pack 0^136 || M_2 into 9 aligned 256-bit word registers with top 17 bytes of word 8 zero-padded [60 ops]).
  # 2. Verify M(a) != M(b) across all 9 256-bit word registers (9 equal256 in final_msg_eq256 + 8 and256 + 1 xor256 in final_msg_comb_K):
  all_eq <- equal256(Ma_0, Mb_0) & equal256(Ma_1, Mb_1) & ... & equal256(Ma_8, Mb_8)
  msg_distinct <- xor256(all_eq, 1); if conditional-branch256(all_eq): HALT
  # 3. Evaluate complete 2-block FIPS 202 SHA3-256 on M(a) and M(b) from all-zero IV (2 * 102 = 204 ops in final_sponge_absorb_K + 4 target_compressions):
  #    Per message m in {M(a), M(b)}: zero 25 64-bit sponge lanes (25 load-immediate256), XOR-absorb 17 zero Block-1 lanes (17 xor256),
  #    apply literal Keccak_8 permutation (1 target_compression), append pad10*1 byte 0x86 at byte 135 (3 ops), unpack 17 Block-2 lanes
  #    from the 9 message registers (34 ops: fixed-shift256/and256), XOR-absorb into rate lanes (17 xor256), apply literal Keccak_8
  #    permutation (1 target_compression), pack squeezed lanes 0..3 into 256-bit digest register (6 ops: 3 fixed-shift256 + 3 or256).
  # 4. Compare 256-bit digests and output verified collision pair (final_digest_eq256 + final_verify_branch):
  dig_eq <- equal256(D_a, D_b); if conditional-branch256(dig_eq): out_valid <- move256(dig_eq); HALT  # Output-wire convention: fixed output registers (out_valid, M(a), M(b)) are already materialized in RAM/registers (charged in startup_and_output_K) and read directly as the circuit's designated output wires upon HALT (0 extra gates; move256 has cap 0).
```

<!-- archive-nonce: r8-retry-2 -->

<!-- archive-nonce: r8-retry-2 -->

<!-- archive-nonce: r8-outwire-3 -->
