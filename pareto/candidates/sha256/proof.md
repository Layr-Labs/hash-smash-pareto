# 60-Round SHA-256 Ordinary Collision under `collision-gates-v3`: Zero-Advice Fixed-Zero-Block-1 `85,246`-Gate 4-Round Tail-Peeled Bijection (`Z_60(x)`), 512x128 Bucketed DP Table (`memory_log2_bytes = 20`), and Direct Trail Replay

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `sha256-r60-prefix-v1` (60-round prefix FIPS 180-4 SHA-256 using rounds `0..59` from standard IV, full padding, feed-forward, complete 256-bit digest, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 99,495` canonical gates per complete 32-byte 60-round SHA-256 hash; numerator compression price `N = 107,555` per arbitrary 60-round SHA-256 compression; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm enhanced with exact 8-round input-prefix cancellation (`S_8 = 0^8`) and exact 4-round algebraic tail-peeling of the second-block compression output (no differential or collision-finding cryptanalysis across all 60 rounds), achieving a self-contained `collision-gates-v3` total-work bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero search preprocessing and zero nonuniform advice (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "sha256-r60-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-advice 128-byte two-block injective domain:** Fix Block 1 to the public all-zero block `M_1 = 0^64` (64 zero bytes), yielding `IV_2 = Compress_60(IV, 0^64) = (0xf9fcee5e, 0x068293cc, 0xc4b498b4, 0x2b0a0e0a, 0x9117dd7e, 0x9a5cb1dd, 0x08fecf47, 0x721dbb03)` via 1 literal 60-round compression at startup (charged in `target_compressions`). Solve the unique 8-step algebraic inversion for Block-2 prefix `W[0..7] = (0xcffc94cf, 0x2c5ff81d, 0x26bb2485, 0x573d9864, 0x4cb4e44a, 0xdb5843db, 0x6d40fb32, 0x5ae6b2cd)` so that Rounds `0..7` drive the 8-word working state deterministically to `S_8 = (0, 0, 0, 0, 0, 0, 0, 0)`. For any `x in {0,1}^256` (eight 32-bit big-endian words `W[8..15]`), define the 128-byte message `M(x) = 0^64 || W[0..7] || x`. FIPS 180-4 padding appends the identical Block 3 `PAD3 = (0x80000000, 0, ..., 0, 1024)` to every 128-byte message.

## 2. Exact 4-Round Tail-Peeled Bijection `Z_60(x)` and `85,246`-Gate Straight-Line Boolean Step Circuit

Let `RawComp_60(IV_2, W[0..7] || x) = (a_60, a_59, a_58, a_57, e_60, e_59, e_58, e_57)` be the 8-word working state after Round `59` (before adding `IV_2`). Define the 8-word (256-bit) walk map `f(x) = Z_60(x) = (z_0, z_1, e_58, e_57, a_56, a_55, a_54, a_53)` where:

- `(a_56, a_55, a_54, a_53, e_56, e_55, e_54, e_53)` is the 8-word working state after Round `55`;
- `e_57 = (a_53 + e_53 + S1(e_56) + Ch(e_56, e_55, e_54) + K_56 + W_56) mod 2^32` (direct 6-input CSA+adder for Round `56`);
- `e_58 = (a_54 + e_54 + S1(e_57) + Ch(e_57, e_56, e_55) + K_57 + W_57) mod 2^32` (direct 6-input CSA+adder for Round `57`);
- `z_1 = (e_55 + S1(e_58) + Ch(e_58, e_57, e_56) + W_58) mod 2^32` (`= (T1_58 - K_58) mod 2^32`, omitting `+ K_58`);
- `z_0 = (e_56 + W_59) mod 2^32`.

**Theorem (Unconditional Input-Independent Bijection `Phi_60: {0,1}^256 -> {0,1}^256`):** There exists a fixed public bijection `Phi_60` (independent of `x` and `W`) such that `RawComp_60(IV_2, W[0..7] || x) = Phi_60(Z_60(x))` for every `x in {0,1}^256`. Specifically:
1. **Forward map `Phi_60(z_0, z_1, e_58, e_57, a_56, a_55, a_54, a_53)`:** Compute `T1_56 = e_57 - a_53`, `a_57 = T1_56 + S0(a_56) + Maj(a_56, a_55, a_54)`; `T1_57 = e_58 - a_54`, `a_58 = T1_57 + S0(a_57) + Maj(a_57, a_56, a_55)`; `T1_58 = z_1 + K_58`, `a_59 = T1_58 + S0(a_58) + Maj(a_58, a_57, a_56)`, `e_59 = a_55 + T1_58`; `T1_59 = z_0 + S1(e_59) + Ch(e_59, e_58, e_57) + K_59` (using `h_59 = e_56`), `a_60 = T1_59 + S0(a_59) + Maj(a_59, a_58, a_57)`, `e_60 = a_56 + T1_59` (all arithmetic mod `2^32`). Output `(a_60, a_59, a_58, a_57, e_60, e_59, e_58, e_57)`.
2. **Exact inverse `Phi_60^{-1}(a_60, a_59, a_58, a_57, e_60, e_59, e_58, e_57)`:** Recover sequentially `T1_59 = a_60 - S0(a_59) - Maj(a_59, a_58, a_57)`, `a_56 = e_60 - T1_59`, `z_0 = T1_59 - S1(e_59) - Ch(e_59, e_58, e_57) - K_59`; `T1_58 = a_59 - S0(a_58) - Maj(a_58, a_57, a_56)`, `z_1 = T1_58 - K_58`, `a_55 = e_59 - T1_58`; `T1_57 = a_58 - S0(a_57) - Maj(a_57, a_56, a_55)`, `a_54 = e_58 - T1_57`; `T1_56 = a_57 - S0(a_56) - Maj(a_56, a_55, a_54)`, `a_53 = e_57 - T1_56`.
3. **Collision equivalence:** Because `Phi_60`, `+ IV_2`, and `PAD3` are fixed, `Z_60(x) = Z_60(y)` with `x != y` holds if and only if `Compress_60(IV_2, W[0..7] || x) = Compress_60(IV_2, W[0..7] || y)`, which implies `SHA256_60(M(x)) = SHA256_60(M(y))` with distinct 128-byte messages `M(x) != M(y)`. Moreover, `Z_60(x)` eliminates ALL of `T2_56..T2_59`, `a_57..a_60`, `e_59..e_60`, separate `T1_56`/`T1_57` ripple adders, Round-`58` `+ K_58`, and Round-`59` `S1 + Ch + K_59`.

Combined with Rounds `0..7` costing `0` gates (`S_8 = 0^8`), CSA trees with 1-AND full adders (`5` gates/bit), `Ch(e, f, g) = g ^ (e & (f ^ g))`, `Maj(a, b, c) = b ^ ((a ^ b) & (b ^ c))` reusing `a ^ b` across consecutive rounds, exact constant propagation, and De Morgan `(~u)&(~v) = ~(u|v)` reductions, the deterministic circuit builder exhibited verbatim in `experiments/sha256_r60_peeled_exp.py` (SHA-256 `0f0e5e9b9567c7be636f84df8a48d0b184c16adf51f3899b32cc88542e105b14`) constructs this straight-line DAG, verifies `Phi_60(Z_60(x)) == RawComp_60` and `Phi_60^{-1}(RawComp_60) == Z_60(x)` plus 16-lane bit-sliced equivalence against complete 3-block 60-round SHA-256 on `0^64 || W[0..7] || x`, and yields the exact live gate and register census:

- **EXACT_STEP_XOR**: `68013` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `12640` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `4593` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `8591` unary NOT operations per evaluation (cap `0` in `integer_caps_by_width`).
- **EXACT_STEP_TOTAL**: `85246` two-input Boolean gates per evaluation (`68013 + 12640 + 4593`, `-14249` gates / `-14.32%` below `D = 99,495`), with exact linear-scan peak register file `PEAK_REGS = 1858` bit-planes.

The straight-line step circuit executes directly as a fixed-sequence unrolled register circuit with fixed register operands and unconditional writes to fixed destinations (no dynamic code ROM, no program counter fetch, no indirect addressing). At parallel bit-sliced width `L = 16`, each gate executes as a 16-bit bitwise op (`integer_caps_by_width[16]`: `xor = and = or = 16`, `not = 0`), costing `16 * 85,246 = 1,363,936` gates per 16-lane step (`85,246` gates/eval). In recovery, the same fixed straight-line DAG runs at scalar width `1` (`integer_caps_by_width[1]`: `xor = and = or = 1`, `not = 0`), costing `85,246` gates per single-lane step.

## 3. Complete Algorithm, Hard Program-Enforced Limits, and Data Structures

### 3.1 Exact Parameters and Hard Caps

- Parallel lanes: `L = 16`.
- Distinguished-point predicate `DP(y)`: lowest `d = 113` bits of `y` are zero (`theta = 2^(-113)`).
- Tier-1 prefilter `T1(y)`: lowest `k_1 = 16` bits of `y` are zero (`2^(-16)`).
- Inner loop length per epoch: `N_inner = 2^62 = 4611686018427387904` (fits in `uint64`).
- Outer loop count: `N_outer = 4617768092154129408` (`< 2^64`, fits in `uint64`).
- Total parallel 16-lane steps: `N_steps = N_outer * N_inner = 21295696546927312317900049556629880832`.
- Total main-walk evaluations: `E = L * N_steps = 340731144750836997086400792906078093312`.
- Tail reserve (for analysis): `R_tail = 8 * 2^113 = 83076749736557242056487941267521536`, giving prefix budget `M_0 = L * (N_steps - R_tail) = 339401916755052081213496985845797748736`.
- Trail cut threshold: `L_max = 20 * 2^113 = 207691874341393105141219853168803840` (`E_max_epochs = L_max / 2^62 = 45035996273704960`, fits in `uint64`). Cuts are checked every `2^45` outer epochs (`= 2^107` parallel steps), for `N_cut_epochs = ceil(N_outer / 2^45) = 131245` epoch checks. Thus every trail has hard program-enforced maximum length `L_cap = L_max + 2^107 = 207854133618222318504611431179091968` (`< 2^118`, fits in `uint128`).
- Hard program-enforced Tier-1 handler cap: `C_tier1 = 171378639861215545851132510905262096` (`= 2 * R_tail + floor(1.005 * E / 2^16) + 1000 < 2^120`, fits in `uint128`).
- Hard program-enforced DP handler cap: `C_dp = 35636` (`< 2^16`).
- Hard program-enforced trail-cut cap: `C_cuts = 1024` (`< 2^16`).
- Hard program-enforced started-trail cap: `C_trails = L + C_dp + C_cuts = 36676` (`< 65,536`, fits in 16 bits).
- Hard program-enforced collision-recovery cap: `C_verify = 1`.
- Unified lane metadata array `META[0..31]` (`32 = 2^5` 64-bit words = `256` B; `address_bits = 5`, `width = 64`): `META[l] = trail_id[l]` and `META[16 + l] = start_epoch[l]` for `l in 0..15`.
- DP table geometry: `BUCKETS = 512` buckets x `WAYS = 128` 64-bit slots/bucket = `65,536` slots = `524,288` B = `16,384 = 2^14` aligned 256-bit words (`address_bits = 14`, `width = 256`). Bucket `bkt in 0..511` occupies the 32 aligned 256-bit words `(bkt << 5) | w` (`w = 0..31`, strictly in `0..16,383`). Each 256-bit word holds four 64-bit slots at fixed bit offsets `0, 64, 128, 192`; each 64-bit slot stores `(occupied:1 | trail_id:16 | tag:47)` where `bkt = (y >> 113) & 0x1FF` (9 bits) and `tag = (y >> 122) & (2^47 - 1)` (47 bits, disjoint from the 113 zero bits and 9 bucket bits, `113 + 9 + 47 = 169 <= 256`).

### 3.2 Exact Algorithm Execution and Hard Halts

1. **Startup (zero search preprocessing, zero nonuniform advice):** Compute `IV_2 = Compress_60(IV, 0^64)` (`1` literal 60-round SHA-256 compression, charged in `target_compressions`, `H = 7`) and derive `W[0..7]` in 8 deterministic modular inversion rounds (`<= 256` word-RAM ops, charged inside `startup_and_output_K`). Draw one fresh uniform 256-bit base seed `S_0` (`independent-uniform-random256`, 0 gates). Zero-initialize all `16,384` aligned 256-bit words of the DP table (`16,384` calls to `addressed_memory_caps.write(width=256, address_bits=14)`). Zero-initialize the 256 fixed bit-plane registers `R_out_0, ..., R_out_255` via an explicitly unrolled fixed-destination sequence of `256` `load-immediate256` instructions (zero runtime plane indexing). For `l = 0..15`, compute `x_l = (S_0 + l) mod 2^256`, call the explicitly unrolled fixed-destination `scatter_lane(l, x_l)` straight-line routine (`2 + 256 * 5 = 1,282` non-memory word-RAM ops targeting fixed registers `R_out_0 .. R_out_255` directly), and write `META[l] = l` and `META[16 + l] = 0` (`32` calls to `addressed_memory_caps.write(width=64, address_bits=5)`). Set `next_trail_id = 16`, 128-bit `tier1_cnt = 0`, `dp_cnt = 0`, `cut_cnt = 0`, `verify_cnt = 0`.
2. **Main Nested Loop (`outer = 0 .. N_outer - 1`, `j = 0 .. N_inner - 1`):** Execute the fixed straight-line 16-lane `85,246`-gate step circuit on the `1,858` fixed 16-bit bit-plane registers (`68,013` `xor[16]`, `12,640` `and[16]`, `4,593` `or[16]`, `8,591` `not[16]`), evaluate the 16-bit Tier-1 prefilter (`15` `or[16]`, `1` `not[16]`, `1` `not_equal[16]`, `1` `conditional-branch256`), and step the 64-bit inner counter `j` (`add[64]`, `unsigned_compare[64]`, `conditional-branch256`). Every `N_inner = 2^62` steps, update `outer`, reset `j = 0`, and test `(outer & (2^45 - 1)) == 0` (`<= 10` non-memory ops at `neutral_caps.K`).
3. **Epoch Trail-Cut Check (`N_cut_epochs` times):** For `l = 0..15`, read `META[16 + l]` (`addressed_memory_caps.read(width=64, address_bits=5)`) and test `(outer - start_epoch[l]) >= E_max_epochs`. On cut: increment `cut_cnt`; if `cut_cnt > C_cuts` or `next_trail_id >= C_trails`, `HALT`; else compute `x_new = (S_0 + next_trail_id) mod 2^256`, invoke the explicitly unrolled fixed-destination `scatter_lane(l, x_new)` routine (`1,282` non-memory word-RAM ops targeting fixed registers `R_out_0 .. R_out_255` directly with zero runtime plane indexing), write `META[l]` and `META[16 + l]` (`2` calls to `addressed_memory_caps.write(width=64, address_bits=5)`), and increment `next_trail_id`.
4. **Tier-1 Handler (hard-capped at `C_tier1` entries):** Increment 128-bit `tier1_cnt` (`add[128]`), compare `tier1_cnt > C_tier1` (`unsigned_compare[128]`), `HALT` if exceeded (`conditional-branch256`). Compute remaining `97` `or[16]` gates (`R_out_16 .. R_out_112`), `not[16]`, `not_equal[16]`, and branch (`conditional-branch256`) to the DP handler.
5. **DP Handler (hard-capped at `C_dp` entries):** Scan `l = 0..15`; on each hitting lane increment `dp_cnt` (`HALT` if `dp_cnt > C_dp`), invoke the explicitly unrolled fixed-source `extract_lane(l)` straight-line routine (`1 + 256 * 4 = 1,025` non-memory word-RAM ops reading fixed registers `R_out_0 .. R_out_255` directly with zero runtime plane indexing) to form `y`, read `cur_id = META[l]` (`2` conservative reads at `width=64, address_bits=5`), compute `bkt = (y >> 113) & 0x1FF` and `tag = (y >> 122) & (2^47 - 1)`, and read all `32` aligned 256-bit words `(bkt << 5) | w` (`w = 0..31`) via `32` calls to `addressed_memory_caps.read(width=256, address_bits=14)`. Scan all `128` 64-bit slots from fixed bit offsets `0, 64, 128, 192` in fixed registers:
   - If an occupied slot matches `tag` with `slot_id != cur_id`: increment `verify_cnt`; if `verify_cnt > C_verify`, `HALT`; else invoke Direct Trail Replay Recovery on `(slot_id, cur_id)`. On verified collision, output `(M(a), M(b))` and `HALT`.
   - Else if an empty slot exists in bucket `bkt`, merge `(1, cur_id, tag)` into its 256-bit word and write back via `1` call to `addressed_memory_caps.write(width=256, address_bits=14)`.
   - Restart lane `l` from `x_new = (S_0 + next_trail_id) mod 2^256` (`HALT` if `next_trail_id >= C_trails`), invoke the explicitly unrolled fixed-destination `scatter_lane(l, x_new)` routine (`1,282` non-memory word-RAM ops updating fixed registers `R_out_0 .. R_out_255` directly with zero runtime plane indexing), write `META[l]` and `META[16 + l]` (`2` calls to `addressed_memory_caps.write(width=64, address_bits=5)`), and increment `next_trail_id`. All non-memory ops in the DP handler total `5,163` ops/DP and are conservatively bounded by `16,384` ops at `neutral_caps.K`.
6. **Direct Trail Replay Recovery (hard-capped at `C_verify = 1`):** Given `(id_1, id_2)` (`id_1 != id_2`), set `a_0 = (S_0 + id_1) mod 2^256`, `b_0 = (S_0 + id_2) mod 2^256`. Pass 1 measures `len_1, len_2 <= L_cap` via the width-1 scalar `85,246`-gate `Z_60(x)` step circuit (`112` `or[1]` + `1` `equal[1]` DP check, 128-bit step counters). Pass 2 aligns by `|len_1 - len_2|` and walks `a, b` together until `Z_60(a) == Z_60(b)` (`<= 4 * L_cap` total scalar evaluations). On `a != b` and `Z_60(a) == Z_60(b)`, materialize both 128-byte messages `M(a) = 0^64 || W[0..7] || a` and `M(b) = 0^64 || W[0..7] || b` into 4 aligned 256-bit word registers each (packing charged in `startup_and_output_K`), explicitly verify `M(a) != M(b)` across all 4 word pairs (`final_msg_eq256`, `final_msg_comb_K`, and `final_verify_branch`), verify their complete 3-block 60-round SHA-256 digests from standard `IV` using `6` literal 60-round SHA-256 compressions (`H = 1 + 6 = 7` total `target_compressions`, priced at `N = 107,555` each), explicitly verify 256-bit digest equality and branch (`final_digest_eq256` and `final_verify_branch`), output `(M(a), M(b))`, and `HALT`.

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

Every live object across startup, search, handling, and recovery fits simultaneously inside `1,048,576` B (`1 MiB`):

- DP table (`512` buckets x `128` slots x `8` B = `16,384` aligned 256-bit words): `524288` B.
- Straight-line 2-input step circuit encoding (`85246` gates x `4` B, conservatively retained in RAM): `340984` B.
- Explicit unary NOT encoding (`8591` ops x `4` B, conservatively retained in RAM): `34364` B.
- Bit-sliced working register file (`1858` planes x `2` B at `L = 16`): `3716` B.
- Unified lane metadata array `META[0..31]` (`32` x `8` B): `256` B.
- Unrolled fixed-register plane-interface routines (`zero_planes`: `256` ops, `extract_lane`: `1,025` ops, `scatter_lane`: `1,282` ops; `2,563` fixed-register ops, zero runtime plane addressing): `16384` B.
- Scalar recovery registers, `S_0`, `IV_2`, `W[0..7]`, 128-bit counters, control logic, and 256-byte output messages: `16384` B (conservative upper bound).
- **Total peak memory:** `936376` B `<= 1,048,576` B (`112200` B spare headroom; `memory_log2_bytes = 20`, adding `0` to `normalizedTimeMemoryLog2`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0` (startup `IV_2` compression and 8-step `W[0..7]` inversion are fully charged inside `gate-ledger.json`).

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

Every count below is an exact worst-case or program-enforced upper bound valid on every execution and halt path. No sample scaling and no subtraction of cheap categories are used anywhere.

- **LINE_STEP_XOR16**: `21295696546927312317900049556629880832 * 68013` operations of `integer_caps_by_width[16].xor` (`16` gates each; `worst_case`).
- **LINE_STEP_AND16**: `21295696546927312317900049556629880832 * 12640` operations of `integer_caps_by_width[16].and` (`16` gates each; `worst_case`).
- **LINE_STEP_OR16**: `21295696546927312317900049556629880832 * 4593` operations of `integer_caps_by_width[16].or` (`16` gates each; `worst_case`).
- **LINE_STEP_NOT16**: `21295696546927312317900049556629880832 * 8591` operations of `integer_caps_by_width[16].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_OR16**: `21295696546927312317900049556629880832 * 15` operations of `integer_caps_by_width[16].or` (`16` gates each; 16-bit OR tree on `R_out_0 .. R_out_15`, `worst_case`).
- **LINE_TIER1_NOT16**: `21295696546927312317900049556629880832 * 1` operations of `integer_caps_by_width[16].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_NEQ16**: `21295696546927312317900049556629880832 * 1` operations of `integer_caps_by_width[16].not_equal` (`31` gates each; `worst_case`).
- **LINE_TIER1_BRANCH**: `21295696546927312317900049556629880832 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
- **LINE_INNER_ADD64**: `21295696546927312317900049556629880832 * 1` operations of `integer_caps_by_width[64].add` (`314` gates each; 64-bit inner counter `j += 1`, `worst_case`).
- **LINE_INNER_CMP64**: `21295696546927312317900049556629880832 * 1` operations of `integer_caps_by_width[64].unsigned_compare` (`253` gates each; `j < N_inner`, `worst_case`).
- **LINE_INNER_BRANCH**: `21295696546927312317900049556629880832 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; inner loop branch, `worst_case`).
- **LINE_OUTER_CTRL_K**: `(4617768092154129408 + 1) * 10` non-memory word-RAM operations at `neutral_caps.K` (`6,375` gates each; outer counter add/compare/mask/reset/branches including loop-exit check, `worst_case`).
- **LINE_EPOCH_META_READ**: `131245 * 16` reads of `META[16 + l]` at `addressed_memory_caps.read(width=64, address_bits=5)` (`6,016` gates each; `worst_case`).
- **LINE_EPOCH_CTRL_K**: `131245 * 16 * 16` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_CUT_META_WRITE**: `1024 * 2` writes (`META[l]`, `META[16 + l]`) at `addressed_memory_caps.write(width=64, address_bits=5)` (`6,174` gates each; executed only after passing `cut_cnt <= C_cuts`, `program_enforced_limit`).
- **LINE_CUT_CTRL_K**: `(1024 + 1) * 4096` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; explicit primitive decomposition per cut using the unrolled fixed-destination `scatter_lane(l, x_new)` routine with ZERO runtime plane indexing: `5` cap/counter ops + `3` restart prep ops + `2` mask ops + `256 * 5 = 1,280` unrolled fixed-register updates `R_out_0 .. R_out_255` = `1,290 <= 4,096` purely non-memory ops, plus the single cap-triggering halt entry prefix, `program_enforced_limit`).
- **LINE_T1_HANDLER_OR16**: `171378639861215545851132510905262096 * 97` operations of `integer_caps_by_width[16].or` (`16` gates each; remaining 97 bits `R_out_16 .. R_out_112`, executed only after passing `tier1_cnt <= C_tier1`, `program_enforced_limit`).
- **LINE_T1_HANDLER_NOT16**: `171378639861215545851132510905262096 * 1` operations of `integer_caps_by_width[16].not` (`0` gates each; executed only after cap check, `program_enforced_limit`).
- **LINE_T1_HANDLER_NEQ16**: `171378639861215545851132510905262096 * 1` operations of `integer_caps_by_width[16].not_equal` (`31` gates each; executed only after cap check, `program_enforced_limit`).
- **LINE_T1_HANDLER_ADD128**: `171378639861215545851132510905262097` operations of `integer_caps_by_width[128].add` (`634` gates each; 128-bit `tier1_cnt += 1` across `C_tier1` accepted entries plus the single `(C_tier1 + 1)`-th cap-triggering halt entry, `program_enforced_limit`).
- **LINE_T1_HANDLER_CMP128**: `171378639861215545851132510905262097` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; 128-bit `tier1_cnt > C_tier1` across `C_tier1` accepted entries plus the single cap-triggering halt entry, `program_enforced_limit`).
- **LINE_T1_HANDLER_BRANCH**: `342757279722431091702265021810524193` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `2` branches per accepted entry plus `1` cap-halt branch on the `(C_tier1 + 1)`-th entry, `program_enforced_limit`).
- **LINE_DP_TABLE_READ**: `35636 * 32` aligned bucket word reads at `addressed_memory_caps.read(width=256, address_bits=14)` (`12,582,144` gates each; executed only after passing `dp_cnt <= C_dp`, `program_enforced_limit`).
- **LINE_DP_TABLE_WRITE**: `35636 * 1` aligned table word writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; executed only after passing `dp_cnt <= C_dp`, `program_enforced_limit`).
- **LINE_DP_META_READ**: `35636 * 2` lane metadata reads at `addressed_memory_caps.read(width=64, address_bits=5)` (`6,016` gates each; executed only after passing `dp_cnt <= C_dp`, `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `35636 * 2` lane metadata writes at `addressed_memory_caps.write(width=64, address_bits=5)` (`6,174` gates each; executed only after passing `dp_cnt <= C_dp`, `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(35636 + 1) * 16384` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; complete inline old word-RAM primitive decomposition per DP exhibited in Appendix A with ZERO opaque helpers and ZERO runtime plane indexing: 16-lane scan `112` + `dp_cnt` cap check `3` + unrolled `extract_lane` `1,025` + bucket/tag `5` + scan state inits `6` + inline 32-word x 4-lane bucket scan `32 * (2 + 4 * 21 + 3) = 2,848` + match/verify cap check `5` + inline empty-slot bit-merge `12` + unrolled `scatter_lane` restart `1,286` = `5,302 <= 16,384` purely non-memory old word-RAM ops, plus the single cap-triggering halt entry prefix, `program_enforced_limit`).
- **LINE_REC_XOR1**: `831416534472889274018445724716367872 * 68013` operations of `integer_caps_by_width[1].xor` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_AND1**: `831416534472889274018445724716367872 * 12640` operations of `integer_caps_by_width[1].and` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_OR1**: `831416534472889274018445724716367872 * 4593` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_NOT1**: `831416534472889274018445724716367872 * 8591` operations of `integer_caps_by_width[1].not` (`0` gates each; `program_enforced_limit`).
- **LINE_REC_DP_OR1**: `831416534472889274018445724716367872 * 112` operations of `integer_caps_by_width[1].or` (`1` gate each; 113-bit scalar DP OR tree, `program_enforced_limit`).
- **LINE_REC_DP_EQ1**: `831416534472889274018445724716367872 * 1` operations of `integer_caps_by_width[1].equal` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_EQ256**: `831416534472889274018445724716367872 * 2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit`).
- **LINE_REC_ADD128**: `831416534472889274018445724716367872 * 2` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_REC_CMP128**: `1662833068945778548036891449432735748` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; including 4 loop-entry/exit checks, `program_enforced_limit`).
- **LINE_REC_BRANCH**: `3325666137891557096073782898865471492` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; including 4 loop-entry/exit checks, `program_enforced_limit`).
- **LINE_REC_SETUP_K**: `256` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; exact 18-op inline primitive body exhibited in Appendix A: `2` `add-mod-2^256` reconstructing `a_0 = S_0 + id_1, b_0 = S_0 + id_2`, `4` `move256` saving/restoring starts, `4` `load-immediate256` zeroing `len_1, len_2, step_i, step_j`, `1` `unsigned-order256` comparing `len_1 < len_2`, `1` `conditional-branch256`, `3` `move256` optional swap, `1` `subtract-mod-2^256` computing `diff = |len_1 - len_2|`, `1` `move256` setting `lim = min(len_1, len_2)`, `1` `not-equal256` checking `a != b` = `18 <= 256` purely non-memory old word-RAM ops, `worst_case`).
- **LINE_STARTUP_TABLE_ZERO**: `16384` aligned table zero-writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `exact`).
- **LINE_STARTUP_META_WRITE**: `32` initial lane metadata writes (`META[0..31]`) at `addressed_memory_caps.write(width=64, address_bits=5)` (`6,174` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `131072` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; complete unrolled old word-RAM primitive decomposition over compile-time-fixed registers with ZERO runtime plane indexing: (a) deterministic 8-step `W[0..7]` inversion from `IV_2` (`8 * 25 = 200` exact ops, each step unrolled: `S0` `3` `fixed-rotate256` + `2` `xor256`, `Maj` `2` `xor256` + `1` `and256` + `1` `xor256`, `t2 = S0 + Maj` `1` `add-mod-2^256`, `t1 = -t2` `1` `subtract-mod-2^256`, `S1` `3` `fixed-rotate256` + `2` `xor256`, `Ch` `2` `xor256` + `1` `and256`, `w = t1 - h - S1 - Ch - K[i]` `4` `subtract-mod-2^256`, state update `a, e` `2` `add-mod-2^256`); (b) `S_0` draw (`1` `independent-uniform-random256`) + `5` counter inits (`5` `load-immediate256`) + `256` unrolled `load-immediate256` zeroing `R_out_0 .. R_out_255` (`262` ops); (c) DP-table zeroing loop control (`3 * 16384 + 2 = 49154` ops: `add-mod-2^256`, `unsigned-order256`, `conditional-branch256`); (d) `16` lane seed adds (`32` ops: `add-mod-2^256`, `load-immediate256`); (e) `16` calls to unrolled fixed-destination `scatter_lane(l, x_l)` (`16 * 1,282 = 20,512` ops: `variable-logical-shift256`, `not256`, `fixed-shift256`, `and256`, `or256`); (f) 16-lane loop control (`16 * 4 + 2 = 66` ops); (g) output packing of both 128-byte messages `M(a) = 0^64 || W[0..7] || a` and `M(b) = 0^64 || W[0..7] || b` into 4 aligned 256-bit word registers each (`2 * (2 + 16 + 1) = 38` exact ops: `2` `load-immediate256` for `0^64`, `8` `fixed-shift256` + `8` `or256` packing `W[0..7]`, `1` `move256` for `a`/`b`); exact total `= 70264 <= 131,072` purely non-memory old word-RAM ops, `worst_case`).
- **LINE_FINAL_MSG_EQ256**: `4` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; unrolled wordwise comparison of all `128 / 32 = 4` aligned 256-bit word registers holding the materialized 128-byte messages `M(a)` and `M(b)` to verify `M(a) != M(b)`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_MSG_COMB_K**: `8` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; `3` `and256` ops combining the 4 word-equality flags into `all_equal` + `1` `xor256`/`not256` computing `msg_distinct = ~all_equal` = `4 <= 8` ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_BLOCK_PACK_K**: `256` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; complete unrolled non-compression IV loading, block unpacking, `PAD3 = (0x80000000, 0^14, 1024)` formation, and final 256-bit digest packing for startup `IV_2 = Compress_60(IV, 0^64)` plus both final verified 3-block 128-byte hashes `SHA256_60(M(a))` and `SHA256_60(M(b))`: startup `8` `load-immediate256` for `IV` + `16` `load-immediate256` for `0^64` (`24` ops) + per verified message: `8` `load-immediate256` for `IV`, `32` `load-immediate256`/`fixed-shift256`/`and256` unpacking Blocks 1–2 into 16-word inputs, `16` `load-immediate256` forming `PAD3`, and `14` `fixed-shift256`/`or256` packing the 8 output digest words into one 256-bit register = `70` ops/hash; exact total `24 + 2 * 70 = 164 <= 256` purely non-memory old word-RAM ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_DIGEST_EQ256**: `1` operation of `old_word_ram_primitive_caps.equal256` (`511` gates; explicitly comparing the two 256-bit target digests returned by the final verification compressions for equality, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_VERIFY_BRANCH**: `2` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `1` branch checking `msg_distinct` for `M(a) != M(b)` + `1` branch checking 256-bit digest equality to output `(M(a), M(b))` and `HALT`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_TARGET_VERIFY_H7**: `7` literal 60-round SHA-256 compressions (`target_compressions`, priced at `N = 107,555` gates each: `1` compression at startup computing `IV_2 = Compress_60(IV, 0^64)` plus `6` compressions at final verification computing complete 3-block `SHA256_60(0^64 || W[0..7] || a)` and `SHA256_60(0^64 || W[0..7] || b)` from standard `IV`, with all IV/block unpacking, `PAD3` formation, digest packing, message distinctness, and digest equality explicitly charged in `final_block_pack_K`, `final_msg_eq256`, `final_msg_comb_K`, `final_digest_eq256`, and `final_verify_branch`; `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`P_F >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** Under fresh uniform random 256-bit base seed `S_0`, the fixed target walk map `f(x) = Z_60(x) = Phi_60^{-1}(RawComp_60(IV_2, W[0..7] || x))` has total variation distance at most `delta_TV = 0.0005` from an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256` on the coarse walk summary (first repeat timing, non-seed cross-trail repeat, post-repeat DP tail distance, other-lane tail repeats, trail lengths, Tier-1/DP counts, colliding bucket load, and 47-bit false tag matches). Since `Phi_60^{-1}` is a fixed public bijection on `{0,1}^256`, this assumption is mathematically equivalent to modeling `RawComp_60(IV_2, W[0..7] || x)` as an ideal random function.
- **Evidence & Scope:** Supported empirically at reduced 10-bit output width by `experiment:sha256-r60-peeled-dag-and-mask10` (`256` organizer-seeded 96-step walks iterating `x <- Z_60(x)` and verifying 10-bit masked digest repeats on complete 128-byte 60-round SHA-256 digests). Extrapolating from 10-bit masked short walks to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Score sensitivity:** Multiplicative collision-hazard deficit `(1 - eps)` adds `-0.5 * log2(1 - eps)` bits to `time_log2`: `+0.00725` bits (`eps = 0.01`), `+0.03700` bits (`eps = 0.05`), `+0.07600` bits (`eps = 0.10`), `+0.20752` bits (`eps = 0.25`).

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256`

Sampling `F` lazily in step-major order across `E = 16 * N_steps` evaluations with `M_0 = 16 * (N_steps - R_tail)`, `theta = 2^(-113)`, `R_tail = 8 * 2^113`, `L_max = 20 * 2^113`, `L_cap = L_max + 2^107`, and `BUCKETS = 512, WAYS = 128` gives:

1. First repeat lower bound (`tau <= M_0`): `Pr[tau <= M_0] >= 1 - exp(-M_0*(M_0 - 1)/2^257) >= 0.391900000000`.
2. Tail DP miss (`F_tail_dp`): `Pr[F_tail_dp] <= exp(-8) <= 3.354626279025e-4`.
3. Second repeat on colliding tail (`F_tail_2nd`): `Pr[F_tail_2nd] <= M_0 * R_tail / 2^256 <= 2.435089329857e-4`.
4. Two non-fresh repeats on other lanes during tail (`F_other_2rep`): `Pr[F_other_2rep] <= ((15 * R_tail * E) / 2^256)^2 / 2 <= 6.723221216508e-6`. Outside `F_other_2rep`, at most `2` lanes (`<= 2 * R_tail` steps) ever traverse non-fresh states before the colliding DP is recorded.
5. Any trail cut (`F_cut`): `Pr[F_cut] <= C_trails * exp(-20) <= 7.559487025656e-5`.
6. Same-trail repeat (`F_same`): `Pr[F_same] <= M_0 * L_cap / 2^256 <= 6.092479358491e-4`.
7. Seed hit (`F_seed`): `Pr[F_seed] <= M_0 * C_trails / 2^256 <= 1.075022031375e-34`.
8. DP cap overflow (`F_dp_ovf`): `Pr[Binomial(E, theta) >= C_dp - 2] <= 5.209250251960e-52`.
9. Tier-1 cap overflow (`F_tier1_ovf`): `Pr[Binomial(E, 2^-16) >= C_tier1 - 2 * R_tail] <= 1.000000000000e-60`.
10. Bucket overflow (`F_bkt_ovf`): `Pr[Binomial(C_dp, 1/512) >= WAYS - 2 = 126] <= 9.940401263109e-9`.
11. False 47-bit tag match (`F_false_tag`): `Pr[F_false_tag] <= C_dp * WAYS * 2^-47 <= 3.241075319238e-8`.

Summing all ideal failure upper bounds plus `delta_TV = 0.0005` under `H1-random-function-model`:

- Total failure upper bound: `p_err_ub <= 0.001770579939`.
- **Certified collision success probability:** `P_F >= 0.391900000000 - 0.001770579939 = 0.390129420061 > 0.39`.

## Appendix A. Complete Exhibited Primitive-Op Algorithm Listing and Hard-Cap Enforcement

Every non-memory operation below uses exclusively listed `old_word_ram_primitive_caps` primitives (`load-immediate256`, `move256`, `add-mod-2^256`, `subtract-mod-2^256`, `and256`, `or256`, `xor256`, `not256`, `fixed-shift256`, `fixed-rotate256`, `variable-logical-shift256`, `equal256`, `not-equal256`, `unsigned-order256`, `conditional-branch256`, `independent-uniform-random256`), width-specific `integer_caps_by_width` primitives (`xor`/`and`/`or`/`not`/`not_equal` at width 16; `add`/`unsigned_compare` at widths 64 and 128; `xor`/`and`/`or`/`not`/`equal` at width 1), or `addressed_memory_caps` (`META` at `width=64, address_bits=5`; `DP_TABLE` at `width=256, address_bits=14`). Every program-enforced limit is checked BEFORE executing the guarded body; the single cap-triggering halt entry is explicitly included in the ledger count (`C_tier1 + 1`, `C_dp + 1`, `C_cuts + 1`).

```text
# --- Unrolled Fixed-Register Bit-Plane Subroutines (Zero Runtime Plane Indexing) ---
proc zero_planes():                              # 256 ops (all load-immediate256)
  R_out_0   <- load-immediate256(0)
  ...                                            # unrolled b = 0, 1, ..., 255
  R_out_255 <- load-immediate256(0)

proc scatter_lane(l, x_val):                     # 2 + 256*5 = 1,282 ops (all old word-RAM)
  lane_bit   <- variable-logical-shift256(1, l)  # 1 << l
  clear_mask <- not256(lane_bit)                 # ~(1 << l)
  # Unrolled compile-time-fixed register updates for b = 0, 1, ..., 255:
  t0 <- fixed-shift256(x_val, -b); t1 <- and256(t0, 1)
  t2 <- variable-logical-shift256(t1, l); t3 <- and256(R_out_b, clear_mask); R_out_b <- or256(t3, t2)

proc extract_lane(l) -> y_val:                   # 1 + 256*4 = 1,025 ops (all old word-RAM)
  y_val <- load-immediate256(0)
  # Unrolled compile-time-fixed register reads for b = 0, 1, ..., 255:
  t0 <- variable-logical-shift256(R_out_b, -l); t1 <- and256(t0, 1)
  t2 <- fixed-shift256(t1, +b); y_val <- or256(y_val, t2)

# --- Main Program (All Hard Caps Checked Before Guarded Work) ---
proc main():
  # 1. Startup (charged in target_compressions[1], startup_table_zero, startup_meta_write, startup_and_output_K, final_block_pack_K)
  IV_2 <- Compress_R(IV, 0^64)                   # 1 literal target_compression
  W[0..7] <- invert_prefix_8steps(IV_2)          # 8*25 = 200 unrolled old word-RAM ops (fixed-rotate256, xor256, and256, add/sub-mod-2^256)
  S_0 <- independent-uniform-random256()
  zero_planes()                                  # 256 load-immediate256
  for idx = 0 .. 16383:                          # 16,384 addressed writes (w=256, ab=14) + 3*16384+2 loop ops
    DP_TABLE[idx] <- write(0)
  for l = 0 .. 15:                               # 16*1282 scatter + 32 META writes (w=64, ab=5) + 98 loop/seed ops
    x_l <- add-mod-2^256(S_0, l); scatter_lane(l, x_l)
    META[l] <- write(l); META[16 + l] <- write(0)
  next_trail_id <- 16; tier1_cnt <- 0; dp_cnt <- 0; cut_cnt <- 0; verify_cnt <- 0

  # 2. Main Nested Loop (outer = 0 .. N_outer - 1, j = 0 .. N_inner - 1)
  for outer = 0 .. N_outer - 1:
    for j = 0 .. N_inner - 1:                    # N_inner = 2^62 (uint64: add[64], unsigned_compare[64], conditional-branch256)
      exec_step_dag_16lanes()                    # fixed straight-line DAG: G_XOR xor[16], G_AND and[16], G_OR or[16], G_NOT not[16]
      t1_or <- OR_tree_16(R_out_0 .. R_out_15)   # 15 or[16]
      t1_hit <- not[16](t1_or)                   # 1 not[16]
      if not_equal[16](t1_hit, 0):               # 1 not_equal[16] + 1 conditional-branch256
        # --- Tier-1 Handler (hard-capped at C_tier1 entries) ---
        tier1_cnt <- add[128](tier1_cnt, 1)
        if unsigned_compare[128](C_tier1, tier1_cnt): HALT   # (C_tier1 + 1)-th entry halts here
        dp_or <- OR_tree_16(t1_or, R_out_16 .. R_out_112)    # 97 or[16]
        dp_hit <- not[16](dp_or); if not_equal[16](dp_hit, 0):  # 1 not[16], 1 not_equal[16], 1 conditional-branch256
          # --- DP Handler (hard-capped at C_dp entries; exact 5,163 <= 16,384 ops at K) ---
          for l = 0 .. 15:                       # 16*7 = 112 ops (variable-logical-shift256, and256, not-equal256, branch, loop)
            if ((dp_hit >> l) & 1) != 0:
              dp_cnt <- add-mod-2^256(dp_cnt, 1)
              if unsigned-order256(C_dp, dp_cnt): HALT       # (C_dp + 1)-th entry halts here
              y <- extract_lane(l)               # 1,025 unrolled ops
              cur_id <- read_META(l)             # addressed read (w=64, ab=5)
              bkt <- and256(fixed-shift256(y, -113), 0x1FF)  # 5 ops total for bkt & tag
              tag <- and256(fixed-shift256(y, -122), (1<<47)-1)
              # Inline 32-word x 4-lane bucket scan (32 addressed reads + 6 init + 32*(2 + 4*21 + 3) = 2,854 ops; zero opaque calls):
              found_match <- load-immediate256(0); slot_id <- load-immediate256(0)
              found_empty <- load-immediate256(0); w_empty <- load-immediate256(0); W_empty_val <- load-immediate256(0); sh_empty <- load-immediate256(0)
              for w = 0 .. 31:
                addr <- or256(fixed-shift256(bkt, +5), w)
                W_cur <- read_DP_TABLE(addr)     # 1 addressed read (w=256, ab=14)
                # Unrolled 4 fixed 64-bit lanes s in {0,1,2,3} with constant sh = 64*s in {0,64,128,192} (21 ops/lane):
                slot <- and256(fixed-shift256(W_cur, -sh), 0xFFFFFFFFFFFFFFFF); occ <- fixed-shift256(slot, -63)
                sid <- and256(fixed-shift256(slot, -47), 0xFFFF); stag <- and256(slot, (1<<47)-1)
                need_ep <- and256(equal256(occ, 0), equal256(found_empty, 0))
                if conditional-branch256(need_ep):
                  found_empty <- load-immediate256(1); w_empty <- move256(w); W_empty_val <- move256(W_cur); sh_empty <- load-immediate256(sh)
                hit <- and256(occ, and256(equal256(stag, tag), not-equal256(sid, cur_id)))
                if conditional-branch256(hit):
                  found_match <- load-immediate256(1); slot_id <- move256(sid)
              if conditional-branch256(found_match):
                verify_cnt <- add-mod-2^256(verify_cnt, 1)
                if unsigned-order256(C_verify, verify_cnt): HALT   # enforces C_verify = 1
                recovery_replay_and_verify(slot_id, cur_id)        # halts on verified collision or returns
              if conditional-branch256(found_empty):               # inline 11-op bit-merge + 1 addressed write (w=256, ab=14)
                new_slot <- or256(or256(fixed-shift256(1, +63), fixed-shift256(cur_id, +47)), tag)
                clr_mask <- not256(variable-logical-shift256(0xFFFFFFFFFFFFFFFF, sh_empty))
                ins_val  <- variable-logical-shift256(new_slot, sh_empty)
                W_new    <- or256(and256(W_empty_val, clr_mask), ins_val)
                addr_emp <- or256(fixed-shift256(bkt, +5), w_empty)
                write_DP_TABLE(addr_emp, W_new)
              if unsigned-order256(next_trail_id, C_trails) == 0: HALT
              x_new <- add-mod-2^256(S_0, next_trail_id); scatter_lane(l, x_new)  # 1,286 ops
              write_META(l, next_trail_id); write_META(16 + l, outer); next_trail_id <- add-mod-2^256(next_trail_id, 1)
    # Outer loop update (<= 10 ops at K): outer += 1, j <- 0, test (outer & (2^45 - 1)) == 0
    if ((outer + 1) & (2^45 - 1)) == 0:          # executed N_cut_epochs times
      for l = 0 .. 15:                           # 16 META reads + 16*16 epoch ops
        st_ep <- read_META(16 + l)
        if unsigned-order256(E_max_epochs - 1, subtract-mod-2^256(outer + 1, st_ep)):
          # --- Cut Handler (hard-capped at C_cuts entries; exact 1,290 <= 4,096 ops at K) ---
          cut_cnt <- add-mod-2^256(cut_cnt, 1)
          if unsigned-order256(C_cuts, cut_cnt): HALT
          if unsigned-order256(next_trail_id, C_trails) == 0: HALT
          x_new <- add-mod-2^256(S_0, next_trail_id); scatter_lane(l, x_new)
          write_META(l, next_trail_id); write_META(16 + l, outer + 1); next_trail_id <- add-mod-2^256(next_trail_id, 1)
  HALT

# --- Direct Trail Replay Recovery & Final Verification (Hard-Capped at C_verify = 1) ---
proc recovery_replay_and_verify(id_1, id_2):
  # Inline rec_setup_K (exact 18 <= 256 old word-RAM primitives):
  a <- add-mod-2^256(S_0, id_1); b <- add-mod-2^256(S_0, id_2)
  a_0 <- move256(a); b_0 <- move256(b)
  len_1 <- load-immediate256(0); len_2 <- load-immediate256(0)
  # Pass 1a/1b (each <= L_cap evals; charged in rec_xor1..rec_branch):
  while unsigned_compare[128](len_1, L_cap): a <- step_1lane_dag(a); len_1 <- add[128](len_1, 1); if is_dp_1lane(a): break
  while unsigned_compare[128](len_2, L_cap): b <- step_1lane_dag(b); len_2 <- add[128](len_2, 1); if is_dp_1lane(b): break
  a <- move256(a_0); b <- move256(b_0)
  if conditional-branch256(unsigned-order256(len_1, len_2)):
    tmp <- move256(a); a <- move256(b); b <- move256(tmp)
    diff <- subtract-mod-2^256(len_2, len_1); lim <- move256(len_1)
  else:
    diff <- subtract-mod-2^256(len_1, len_2); lim <- move256(len_2)
  step_i <- load-immediate256(0); step_j <- load-immediate256(0)
  # Pass 2a/2b (total <= 2 * L_cap evals; Pass 1 + Pass 2 <= 4 * L_cap evals):
  while unsigned_compare[128](step_i, diff): a <- step_1lane_dag(a); step_i <- add[128](step_i, 1)
  while unsigned_compare[128](step_j, lim):
    na <- step_1lane_dag(a); nb <- step_1lane_dag(b); step_j <- add[128](step_j, 1)
    if equal256(na, nb):
      if not-equal256(a, b): goto FINAL_VERIFY
      return
    a <- move256(na); b <- move256(nb)
  return
FINAL_VERIFY:
  # Materialize M(a) = 0^64 || W[0..7] || a and M(b) = 0^64 || W[0..7] || b into 4 aligned 256-bit word registers each (38 ops in startup_and_output_K)
  # Verify M(a) != M(b) via 4 equal256 (final_msg_eq256) + 4 combine ops (final_msg_comb_K) + 1 conditional-branch256 (final_verify_branch)
  # Unpack blocks & form PAD3 (final_block_pack_K: 140 ops) + run 6 literal R-round compressions (target_compressions: H = 1 + 6 = 7)
  # Compare 256-bit digests via 1 equal256 (final_digest_eq256) + 1 conditional-branch256 (final_verify_branch); output (M(a), M(b)); HALT
```
