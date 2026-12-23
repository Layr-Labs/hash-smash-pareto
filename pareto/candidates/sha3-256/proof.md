# 7-Round SHA3-256 Ordinary Collision under `collision-gates-v3`: Zero-Advice Single-Block 135-Byte Round-0-Bypass `32,689`-Gate Bit-Sliced Circuit, 512x128 Bucketed DP Table (`memory_log2_bytes = 20`), and Direct Trail Replay

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `sha3-256-r7-prefix-v1` (prefix 7-round FIPS 202 SHA3-256, rounds 0..6, from all-zero state, rate `136` bytes, `0x06` suffix and `pad10*1`, complete 256-bit squeeze, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 38,080` canonical gates per complete 32-byte 7-round SHA3-256 hash; numerator permutation price `N = 44,800` per arbitrary 7-round Keccak-f[1600] permutation; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm (no differential or algebraic cryptanalysis of the 7 rounds) achieving a self-contained `collision-gates-v3` total-work bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero preprocessing and zero nonuniform advice (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "sha3-256-r7-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-advice 135-byte single-block injective Round-0-bypass domain:** For any `x = (x_0, x_1, x_2, x_3) in ({0,1}^64)^4` (`256` bits), define the 135-byte message `M(x)` whose 17 little-endian 64-bit rate lanes `L[0..16]` (with byte 135 automatically set to `0x06 | 0x80 = 0x86` by FIPS 202 `pad10*1` padding) are: `L[1] = L[11] = x_0` (column 1, rows `y = 0, 2`), `L[2] = L[12] = x_1` (column 2, rows `y = 0, 2`), `L[3] = L[13] = x_2` (column 3, rows `y = 0, 2`), `L[4] = L[14] = x_3` (column 4, rows `y = 0, 2`), `L[6] = 0x86 << 56` (cancelling `L[16] = 0x86 << 56` in column 1), and all remaining rate lanes `0`. Because `len(M(x)) = 135 < 136`, prefix 7-round SHA3-256 absorbs `M(x)` in a **single** 7-round Keccak-f[1600] permutation from the all-zero state and squeezes the first 4 lanes `f(x) = SHA3_256_r7(M(x))`. Distinct `x != y` yield distinct 135-byte messages `M(x) != M(y)`, and `f(x) = f(y)` is an exact ordinary collision on `sha3-256-r7-prefix-v1`.

## 2. Exact `32,689`-Gate Straight-Line Boolean Step Circuit (`SHA3_256_r7(M(x))`)

In Round 0 of `Keccak-f[1600]` on `M(x)`:
1. Every column parity `C[0..4]` is identically zero (`x_k ^ x_k = 0` in columns `1..4`, `L[6] ^ L[16] = 0` in column `1`, all zero in column `0`), so Round-0 `theta` is the exact identity (`0` gates).
2. Under `pi(x, y) = (y, (2x + 3y) mod 5)`, the 8 variable lanes map to `{(0,2),(2,3),(0,4),(2,0),(0,1),(2,2),(0,3),(2,4)}`, placing variable lanes exclusively at `x' in {0, 2}` of each row `y'`. Because no two variable lanes are adjacent (distance `1 mod 5`) in any row, Round-0 `chi` requires **0 AND gates** and propagates variable terms only linearly across 3 columns entering Round 1.
3. Rounds `1..5` execute standard Keccak-f[1600] rounds with exact constant and De Morgan `(~u)&(~v) = ~(u|v)` reductions; Round `6` retains only the 4-lane 256-bit output cone (`lanes[0..3]`).

The deterministic circuit builder exhibited verbatim in `experiments/sha3_r7_exp.py` (SHA-256 `9f5464ec4d74f48e499b045b8248349ee393cdd8222dee85904df3425849d33c`) constructs this straight-line DAG, verifies 32-lane bit-sliced equivalence against independent 7-round `sha3_256_r7_single_block(M(x))`, and yields the exact live gate and register census:

- **EXACT_STEP_XOR**: `24439` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `6523` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `1727` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `4922` unary NOT operations per evaluation (cap `0` in `integer_caps_by_width`).
- **EXACT_STEP_TOTAL**: `32689` two-input Boolean gates per evaluation (`24439 + 6523 + 1727`, `-5,391` gates / `-14.16%` below `D = 38,080`), with exact linear-scan peak register file `PEAK_REGS = 2049` bit-planes.

The straight-line step circuit executes directly as a fixed-sequence unrolled register circuit with fixed register operands and unconditional writes to fixed destinations (no dynamic code ROM, no program counter fetch, no indirect addressing). At parallel bit-sliced width `L = 32`, each gate executes as a 32-bit bitwise op (`integer_caps_by_width[32]`: `xor = and = or = 32`, `not = 0`), costing `32 * 32,689 = 1,046,048` gates per 32-lane step (`32,689` gates/eval). In recovery, the same fixed straight-line DAG runs at scalar width `1` (`integer_caps_by_width[1]`: `xor = and = or = 1`, `not = 0`), costing `32,689` gates per single-lane step.

## 3. Complete Algorithm, Hard Program-Enforced Limits, and Data Structures

### 3.1 Exact Parameters and Hard Caps

- Parallel lanes: `L = 32`.
- Distinguished-point predicate `DP(y)`: lowest `d = 113` bits of `y` are zero (`theta = 2^(-113)`).
- Tier-1 prefilter `T1(y)`: lowest `k_1 = 24` bits of `y` are zero (`2^(-24)`).
- Inner loop length per epoch: `N_inner = 2^60 = 1152921504606846976` (fits in `uint64`).
- Outer loop count: `N_outer = 9285894578262308864` (`< 2^64`, fits in `uint64`).
- Total parallel 32-lane steps: `N_steps = N_outer * N_inner = 10705907548790743886268688924896395264`.
- Total main-walk evaluations: `E = L * N_steps = 342589041561303804360598045596684648448`.
- Tail reserve (for analysis): `R_tail = 9 * 2^113 = 93461343453626897313548933925961728`, giving prefix budget `M_0 = L * (N_steps - R_tail) = 339598278570787743646564479711053873152`.
- Trail cut threshold: `L_max = 18 * 2^113 = 186922686907253794627097867851923456` (`E_max_epochs = L_max / 2^60 = 162129586585337856`, fits in `uint64`). Cuts are checked every `2^46` outer epochs (`= 2^106` parallel steps), for `N_cut_epochs = ceil(N_outer / 2^46) = 131961` epoch checks. Thus every trail has hard program-enforced maximum length `L_cap = L_max + 2^106 = 187003816545668401308793656857067520` (`< 2^118`, fits in `uint128`).
- Hard program-enforced Tier-1 handler cap: `C_tier1 = 186943208904870628690829442925871448` (`= 2 * R_tail + floor(1.005 * E / 2^24) + 1000 < 2^117`, fits in `uint128`).
- Hard program-enforced DP handler cap: `C_dp = 35169` (`< 2^16`).
- Hard program-enforced trail-cut cap: `C_cuts = 1024` (`< 2^16`).
- Hard program-enforced started-trail cap: `C_trails = L + C_dp + C_cuts = 36225` (`< 65,536`, fits in 16 bits).
- Hard program-enforced collision-recovery cap: `C_verify = 1`.
- Unified lane metadata array `META[0..63]` (`64 = 2^6` 64-bit words = `512` B; `address_bits = 6`, `width = 64`): `META[l] = trail_id[l]` and `META[32 + l] = start_epoch[l]` for `l in 0..31`.
- DP table geometry: `BUCKETS = 512` buckets x `WAYS = 128` 64-bit slots/bucket = `65,536` slots = `524,288` B = `16,384 = 2^14` aligned 256-bit words (`address_bits = 14`, `width = 256`). Bucket `bkt in 0..511` occupies the 32 aligned 256-bit words `(bkt << 5) | w` (`w = 0..31`, strictly in `0..16,383`). Each 256-bit word holds four 64-bit slots at fixed bit offsets `0, 64, 128, 192`; each 64-bit slot stores `(occupied:1 | trail_id:16 | tag:47)` where `bkt = (y >> 113) & 0x1FF` (9 bits) and `tag = (y >> 122) & (2^47 - 1)` (47 bits, disjoint from the 113 zero bits and 9 bucket bits, `113 + 9 + 47 = 169 <= 256`).

### 3.2 Exact Algorithm Execution and Hard Halts

1. **Startup (zero preprocessing, zero nonuniform advice):** Draw one fresh uniform 256-bit base seed `S_0` (`independent-uniform-random256`, 0 gates). Zero-initialize all `16,384` aligned 256-bit words of the DP table (`16,384` calls to `addressed_memory_caps.write(width=256, address_bits=14)`). For `l = 0..31`, initialize lane `l` to `(S_0 + l) mod 2^256`, scatter its 256 bits into bit `l` of the 256 fixed input planes, and write `META[l] = l` and `META[32 + l] = 0` (`64` calls to `addressed_memory_caps.write(width=64, address_bits=6)`). Set `next_trail_id = 32`, 128-bit `tier1_cnt = 0`, `dp_cnt = 0`, `cut_cnt = 0`, `verify_cnt = 0`.
2. **Main Nested Loop (`outer = 0 .. N_outer - 1`, `j = 0 .. N_inner - 1`):** Execute the fixed straight-line 32-lane `32,689`-gate step circuit on the `2,049` fixed 32-bit bit-plane registers (`24,439` `xor[32]`, `6,523` `and[32]`, `1,727` `or[32]`, `4,922` `not[32]`), evaluate the 24-bit Tier-1 prefilter (`23` `or[32]`, `1` `not[32]`, `1` `not_equal[32]`, `1` `conditional-branch256`), and step the 64-bit inner counter `j` (`add[64]`, `unsigned_compare[64]`, `conditional-branch256`). Every `N_inner = 2^60` steps, update `outer`, reset `j = 0`, and test `(outer & (2^46 - 1)) == 0` (`<= 10` non-memory ops at `neutral_caps.K`).
3. **Epoch Trail-Cut Check (`N_cut_epochs` times):** For `l = 0..31`, read `META[32 + l]` (`addressed_memory_caps.read(width=64, address_bits=6)`) and test `(outer - start_epoch[l]) >= E_max_epochs`. On cut: increment `cut_cnt`; if `cut_cnt > C_cuts` or `next_trail_id >= C_trails`, `HALT`; else restart lane `l` from `(S_0 + next_trail_id) mod 2^256`, scatter into fixed planes, write `META[l]` and `META[32 + l]` (`2` calls to `addressed_memory_caps.write(width=64, address_bits=6)`), and increment `next_trail_id`.
4. **Tier-1 Handler (hard-capped at `C_tier1` entries):** Increment 128-bit `tier1_cnt` (`add[128]`), compare `tier1_cnt > C_tier1` (`unsigned_compare[128]`), `HALT` if exceeded (`conditional-branch256`). Compute remaining `89` `or[32]` gates (`out[24..112]`), `not[32]`, `not_equal[32]`, and branch (`conditional-branch256`) to the DP handler.
5. **DP Handler (hard-capped at `C_dp` entries):** Scan `l = 0..31`; on each hitting lane increment `dp_cnt` (`HALT` if `dp_cnt > C_dp`), extract lane `l`'s 256-bit state `y` from fixed output planes via variable shifts/masks, read `cur_id = META[l]` (`2` conservative reads at `width=64, address_bits=6`), compute `bkt = (y >> 113) & 0x1FF` and `tag = (y >> 122) & (2^47 - 1)`, and read all `32` aligned 256-bit words `(bkt << 5) | w` (`w = 0..31`) via `32` calls to `addressed_memory_caps.read(width=256, address_bits=14)`. Scan all `128` 64-bit slots from fixed bit offsets `0, 64, 128, 192` in fixed registers:
   - If an occupied slot matches `tag` with `slot_id != cur_id`: increment `verify_cnt`; if `verify_cnt > C_verify`, `HALT`; else invoke Direct Trail Replay Recovery on `(slot_id, cur_id)`. On verified collision, output `(M(a), M(b))` and `HALT`.
   - Else if an empty slot exists in bucket `bkt`, merge `(1, cur_id, tag)` into its 256-bit word and write back via `1` call to `addressed_memory_caps.write(width=256, address_bits=14)`.
   - Restart lane `l` from `(S_0 + next_trail_id) mod 2^256` (`HALT` if `next_trail_id >= C_trails`), scatter into fixed planes, write `META[l]` and `META[32 + l]` (`2` calls to `addressed_memory_caps.write(width=64, address_bits=6)`), and increment `next_trail_id`. All non-memory ops in the DP handler total `6,813` ops/DP and are conservatively bounded by `16,384` ops at `neutral_caps.K`.
6. **Direct Trail Replay Recovery (hard-capped at `C_verify = 1`):** Given `(id_1, id_2)` (`id_1 != id_2`), set `a_0 = (S_0 + id_1) mod 2^256`, `b_0 = (S_0 + id_2) mod 2^256`. Pass 1 measures `len_1, len_2 <= L_cap` via the width-1 scalar `32,689`-gate step circuit (`112` `or[1]` + `1` `equal[1]` DP check, 128-bit step counters). Pass 2 aligns by `|len_1 - len_2|` and walks `a, b` together until `f(a) == f(b)` (`<= 4 * L_cap` total scalar evaluations). On `a != b` and `f(a) == f(b)`, verify the complete 135-byte single-block 7-round SHA3-256 digests of `M(a)` and `M(b)` using `H = 2` literal 7-round Keccak-f[1600] permutations (`target_compressions`, priced at `N = 44,800` each), confirm `M(a) != M(b)` and identical 256-bit digests (charged separately in `final_digest_eq256` and `final_digest_branch`), output `(M(a), M(b))`, and `HALT`.

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

Every live object across startup, search, handling, and recovery fits simultaneously inside `1,048,576` B (`1 MiB`):

- DP table (`512` buckets x `128` slots x `8` B = `16,384` aligned 256-bit words): `524288` B.
- Straight-line 2-input step circuit encoding (`32689` gates x `4` B, conservatively retained in RAM): `130756` B.
- Explicit unary NOT encoding (`4922` ops x `4` B, conservatively retained in RAM): `19688` B.
- Bit-sliced working register file (`2049` planes x `4` B at `L = 32`): `8196` B.
- Unified lane metadata array `META[0..63]` (`64` x `8` B): `512` B.
- Scalar recovery registers, base seed `S_0`, 128-bit counters, control logic, and 270-byte output messages: `16384` B (conservative upper bound).
- **Total peak memory:** `699824` B `<= 1,048,576` B (`348752` B spare headroom; `memory_log2_bytes = 20`, adding `0` to `normalizedTimeMemoryLog2`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0` (startup initialization is fully charged inside `gate-ledger.json`).

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

Every count below is an exact worst-case or program-enforced upper bound valid on every execution and halt path. No sample scaling and no subtraction of cheap categories are used anywhere.

- **LINE_STEP_XOR32**: `10705907548790743886268688924896395264 * 24439` operations of `integer_caps_by_width[32].xor` (`32` gates each; `worst_case`).
- **LINE_STEP_AND32**: `10705907548790743886268688924896395264 * 6523` operations of `integer_caps_by_width[32].and` (`32` gates each; `worst_case`).
- **LINE_STEP_OR32**: `10705907548790743886268688924896395264 * 1727` operations of `integer_caps_by_width[32].or` (`32` gates each; `worst_case`).
- **LINE_STEP_NOT32**: `10705907548790743886268688924896395264 * 4922` operations of `integer_caps_by_width[32].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_OR32**: `10705907548790743886268688924896395264 * 23` operations of `integer_caps_by_width[32].or` (`32` gates each; 24-bit OR tree on `out[0..23]`, `worst_case`).
- **LINE_TIER1_NOT32**: `10705907548790743886268688924896395264 * 1` operations of `integer_caps_by_width[32].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_NEQ32**: `10705907548790743886268688924896395264 * 1` operations of `integer_caps_by_width[32].not_equal` (`63` gates each; `worst_case`).
- **LINE_TIER1_BRANCH**: `10705907548790743886268688924896395264 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
- **LINE_INNER_ADD64**: `10705907548790743886268688924896395264 * 1` operations of `integer_caps_by_width[64].add` (`314` gates each; 64-bit inner counter `j += 1`, `worst_case`).
- **LINE_INNER_CMP64**: `10705907548790743886268688924896395264 * 1` operations of `integer_caps_by_width[64].unsigned_compare` (`253` gates each; `j < N_inner`, `worst_case`).
- **LINE_INNER_BRANCH**: `10705907548790743886268688924896395264 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; inner loop branch, `worst_case`).
- **LINE_OUTER_CTRL_K**: `(9285894578262308864 + 1) * 10` non-memory word-RAM operations at `neutral_caps.K` (`6,375` gates each; outer counter add/compare/mask/reset/branches including loop-exit check, `worst_case`).
- **LINE_EPOCH_META_READ**: `131961 * 32` reads of `META[32 + l]` at `addressed_memory_caps.read(width=64, address_bits=6)` (`12,096` gates each; `worst_case`).
- **LINE_EPOCH_CTRL_K**: `131961 * 32 * 16` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_CUT_META_WRITE**: `1024 * 2` writes (`META[l]`, `META[32 + l]`) at `addressed_memory_caps.write(width=64, address_bits=6)` (`12,414` gates each; executed only after passing `cut_cnt <= C_cuts`, `program_enforced_limit`).
- **LINE_CUT_CTRL_K**: `(1024 + 1) * 4096` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; explicit primitive decomposition per cut: `5` cap/counter ops [`cut_cnt += 1`, `cut_cnt > C_cuts` compare+branch, `next_trail_id >= C_trails` compare+branch] + `5` restart prep ops [`x_new = (S_0 + next_trail_id) mod 2^256`, `next_trail_id += 1`, `clear_mask = ~(1 << l)` via `variable-logical-shift256` + `not256`, `META` index `32 + l`] + `256 * 8 = 2,048` bit-scatter ops [for `b = 0..255`: `fixed-shift256` + `and256` to extract bit `b`, `variable-logical-shift256` + `and256` + `or256` to update `out[b]`, plus `add` + `unsigned-order256` + `conditional-branch256` loop control] = `2,058 <= 4,096` ops, plus the single cap-triggering halt entry prefix where `cut_cnt` increments to `C_cuts + 1` or `next_trail_id >= C_trails` triggers `HALT`, `program_enforced_limit`).
- **LINE_T1_HANDLER_OR32**: `186943208904870628690829442925871448 * 89` operations of `integer_caps_by_width[32].or` (`32` gates each; remaining 89 bits `out[24..112]`, executed only after passing `tier1_cnt <= C_tier1`, `program_enforced_limit`).
- **LINE_T1_HANDLER_NOT32**: `186943208904870628690829442925871448 * 1` operations of `integer_caps_by_width[32].not` (`0` gates each; executed only after cap check, `program_enforced_limit`).
- **LINE_T1_HANDLER_NEQ32**: `186943208904870628690829442925871448 * 1` operations of `integer_caps_by_width[32].not_equal` (`63` gates each; executed only after cap check, `program_enforced_limit`).
- **LINE_T1_HANDLER_ADD128**: `186943208904870628690829442925871449` operations of `integer_caps_by_width[128].add` (`634` gates each; 128-bit `tier1_cnt += 1` across `C_tier1` accepted entries plus the single `(C_tier1 + 1)`-th cap-triggering halt entry, `program_enforced_limit`).
- **LINE_T1_HANDLER_CMP128**: `186943208904870628690829442925871449` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; 128-bit `tier1_cnt > C_tier1` across `C_tier1` accepted entries plus the single cap-triggering halt entry, `program_enforced_limit`).
- **LINE_T1_HANDLER_BRANCH**: `373886417809741257381658885851742897` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `2` branches per accepted entry plus `1` cap-halt branch on the `(C_tier1 + 1)`-th entry, `program_enforced_limit`).
- **LINE_DP_TABLE_READ**: `35169 * 32` aligned bucket word reads at `addressed_memory_caps.read(width=256, address_bits=14)` (`12,582,144` gates each; executed only after passing `dp_cnt <= C_dp`, `program_enforced_limit`).
- **LINE_DP_TABLE_WRITE**: `35169 * 1` aligned table word writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; executed only after passing `dp_cnt <= C_dp`, `program_enforced_limit`).
- **LINE_DP_META_READ**: `35169 * 2` lane metadata reads at `addressed_memory_caps.read(width=64, address_bits=6)` (`12,096` gates each; executed only after passing `dp_cnt <= C_dp`, `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `35169 * 2` lane metadata writes at `addressed_memory_caps.write(width=64, address_bits=6)` (`12,414` gates each; executed only after passing `dp_cnt <= C_dp`, `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(35169 + 1) * 16384` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; explicit primitive decomposition per DP: (a) 32-lane mask scan `32 * 7 = 224` ops [`variable-logical-shift256`, `and256`, `not-equal256`, branch, loop add/cmp/branch]; (b) cap check `3` ops [`dp_cnt += 1`, `dp_cnt > C_dp`, branch]; (c) 256-bit plane extraction `256 * 7 + 2 = 1,794` ops [for `b = 0..255`: `variable-logical-shift256`, `and256`, `fixed-shift256`, `or256`, loop add/cmp/branch]; (d) bucket/tag extraction `5` ops [`2` `fixed-shift256`, `2` `and256`, `1` `load-immediate256`]; (e) 32-word address loop `32 * 5 = 160` ops [`(bkt << 5) | w`, loop add/cmp/branch]; (f) 128-slot scan `128 * 20 = 2,560` ops [per slot: `fixed-shift256` + `and256` for 64-bit slice, `occ`, `slot_id`, `slot_tag`, empty check `equal256` + branch + save, match check `equal256` + `not-equal256` + `and256` + branch, slot loop add/cmp/branch]; (g) `verify_cnt` cap check `3` ops; (h) empty-slot word merge `9` ops [`and256`, `2` `fixed-shift256`, `3` `or256`, `variable-logical-shift256`, `(bkt << 5) | w_empty`]; (i) lane restart & 256-bit scatter `2,055` ops [`next_trail_id >= C_trails` check, `S_0 + next_trail_id` add, `clear_mask = ~(1 << l)`, `256 * 8 = 2,048` bit-scatter ops, `META` index `32 + l`]; total `= 6,813 <= 16,384` ops, plus the single cap-triggering halt entry prefix where `dp_cnt` increments to `C_dp + 1`, `verify_cnt > C_verify`, or `next_trail_id >= C_trails` triggers `HALT`, `program_enforced_limit`).
- **LINE_REC_XOR1**: `748015266182673605235174627428270080 * 24439` operations of `integer_caps_by_width[1].xor` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_AND1**: `748015266182673605235174627428270080 * 6523` operations of `integer_caps_by_width[1].and` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_OR1**: `748015266182673605235174627428270080 * 1727` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_NOT1**: `748015266182673605235174627428270080 * 4922` operations of `integer_caps_by_width[1].not` (`0` gates each; `program_enforced_limit`).
- **LINE_REC_DP_OR1**: `748015266182673605235174627428270080 * 112` operations of `integer_caps_by_width[1].or` (`1` gate each; 113-bit scalar DP OR tree, `program_enforced_limit`).
- **LINE_REC_DP_EQ1**: `748015266182673605235174627428270080 * 1` operations of `integer_caps_by_width[1].equal` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_EQ256**: `748015266182673605235174627428270080 * 2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit`).
- **LINE_REC_ADD128**: `748015266182673605235174627428270080 * 2` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_REC_CMP128**: `1496030532365347210470349254856540164` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; including 4 loop-entry/exit checks, `program_enforced_limit`).
- **LINE_REC_BRANCH**: `2992061064730694420940698509713080324` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; including 4 loop-entry/exit checks, `program_enforced_limit`).
- **LINE_REC_SETUP_K**: `256` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_STARTUP_TABLE_ZERO**: `16384` aligned table zero-writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `exact`).
- **LINE_STARTUP_META_WRITE**: `64` initial lane metadata writes (`META[0..63]`) at `addressed_memory_caps.write(width=64, address_bits=6)` (`12,414` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `131072` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; explicit primitive decomposition: (a) `1` random seed draw `S_0` [`independent-uniform-random256`] + `5` counter inits + `256` plane zero-inits [`load-immediate256`]; (b) DP-table zeroing loop control `3 * 16384 + 2 = 49154` ops [`add`, `unsigned-order256`, `conditional-branch256`]; (c) `32` lane seed additions `32 * 2 = 64` ops [`add-mod-2^256`, `load-immediate256`]; (d) `32 * 256 = 8,192` bit-scatter steps x `7` ops/bit `= 57,344` ops [`fixed-shift256`, `and256`, `variable-logical-shift256`, `or256`, loop `add`/`unsigned-order256`/`conditional-branch256`]; (e) `32`-lane outer loop control `32 * 4 + 2 = 130` ops; (f) output message packing for 135-byte `M(a), M(b)` `<= 512` fixed shift/mask/OR ops; exact total `<= 107466 <= 131,072` ops, `worst_case`).
- **LINE_FINAL_DIGEST_EQ256**: `1` operation of `old_word_ram_primitive_caps.equal256` (`511` gates; explicitly comparing the two 256-bit target digests returned by the `H = 2` final verification permutations for equality, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_DIGEST_BRANCH**: `1` operation of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates; branching on the final 256-bit digest equality check to output and `HALT`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_TARGET_VERIFY_H2**: `2` literal 7-round Keccak-f[1600] permutations (`target_compressions`, priced at `N = 44,800` gates each, computing `SHA3_256_r7(M(a))` and `SHA3_256_r7(M(b))`, whose 256-bit equality is charged separately in `final_digest_eq256` and `final_digest_branch`; `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`P_F >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** Under fresh uniform random 256-bit base seed `S_0`, the fixed target map `f(x) = SHA3_256_r7(M(x))` has total variation distance at most `delta_TV = 0.0005` from an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256` on the coarse walk summary (first repeat timing, non-seed cross-trail repeat, post-repeat DP tail distance, other-lane tail repeats, trail lengths, Tier-1/DP counts, colliding bucket load, and 47-bit false tag matches).
- **Evidence & Scope:** Supported empirically at reduced 10-bit output width by `experiment:sha3-256-r7-dag-and-mask10` (`256` organizer-seeded 96-step walks on actual 135-byte `M(x)` messages under prefix 7-round SHA3-256). Extrapolating from 10-bit masked short walks to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Score sensitivity:** Multiplicative collision-hazard deficit `(1 - eps)` adds `-0.5 * log2(1 - eps)` bits to `time_log2`: `+0.00725` bits (`eps = 0.01`), `+0.03700` bits (`eps = 0.05`), `+0.07600` bits (`eps = 0.10`), `+0.20752` bits (`eps = 0.25`).

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256`

Sampling `F` lazily in step-major order across `E = 32 * N_steps` evaluations with `M_0 = 32 * (N_steps - R_tail)`, `theta = 2^(-113)`, `R_tail = 9 * 2^113`, `L_max = 18 * 2^113`, `L_cap = L_max + 2^106`, and `BUCKETS = 512, WAYS = 128` gives:

1. First repeat lower bound (`tau <= M_0`): `Pr[tau <= M_0] >= 1 - exp(-M_0*(M_0 - 1)/2^257) >= 0.392250000000`.
2. Tail DP miss (`F_tail_dp`): `Pr[F_tail_dp] <= exp(-9) <= 1.234098040867e-4`.
3. Second repeat on colliding tail (`F_tail_2nd`): `Pr[F_tail_2nd] <= M_0 * R_tail / 2^256 <= 2.741060426392e-4`.
4. Two non-fresh repeats on other lanes during tail (`F_other_2rep`): `Pr[F_other_2rep] <= ((31 * R_tail * E) / 2^256)^2 / 2 <= 3.674062881926e-5`. Outside `F_other_2rep`, at most `2` lanes (`<= 2 * R_tail` steps) ever traverse non-fresh states before the colliding DP is recorded.
5. Any trail cut (`F_cut`): `Pr[F_cut] <= C_trails * exp(-18) <= 5.517060162522e-4`.
6. Same-trail repeat (`F_same`): `Pr[F_same] <= M_0 * L_cap / 2^256 <= 5.484500245515e-4`.
7. Seed hit (`F_seed`): `Pr[F_seed] <= M_0 * C_trails / 2^256 <= 1.062416933856e-34`.
8. DP cap overflow (`F_dp_ovf`): `Pr[Binomial(E, theta) >= C_dp - 2] <= 2.969630962462e-31`.
9. Tier-1 cap overflow (`F_tier1_ovf`): `Pr[Binomial(E, 2^-24) >= C_tier1 - 2 * R_tail] <= 1.000000000000e-60`.
10. Bucket overflow (`F_bkt_ovf`): `Pr[Binomial(C_dp, 1/512) >= WAYS - 2 = 126] <= 4.685785841528e-9`.
11. False 47-bit tag match (`F_false_tag`): `Pr[F_false_tag] <= C_dp * WAYS * 2^-47 <= 3.198601916665e-8`.

Summing all ideal failure upper bounds plus `delta_TV = 0.0005` under `H1-random-function-model`:

- Total failure upper bound: `p_err_ub <= 0.002034449188`.
- **Certified collision success probability:** `P_F >= 0.392250000000 - 0.002034449188 = 0.390215550812 > 0.39`.
